# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część c) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c10p3] Pasywka wroga: Passives_Abnormality-a1c10p3
- plik gry: `Passives_Abnormality-a1c10p3.json`

1. [[a1c10p3] Pasywka wroga [148511] — nazwa] …불가능하다!
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148511].name
   limit: do 40 znaków
   EN: ... Impossible!
   PL: …Niemożliwe!
2. [[a1c10p3] Pasywka wroga [148511] — opis] 스테이지 시작 시, 뫼르소가 [MeursaultBuffWarderFirstPhase] 얻음\n\n턴 시작 시, [GoldenHideWarderFirstPhase]과 [GoldenFabricWarderFirstPhase]가 무작위 수감자에게 부여됨
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148511].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [MeursaultBuffWarderFirstPhase], [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
   znaczenie tagów: [MeursaultBuffWarderFirstPhase] = 이방인 / The Stranger; [GoldenHideWarderFirstPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderFirstPhase] = 정지 / Stillness
   EN: Encounter Start: Meursault gains [MeursaultBuffWarderFirstPhase]\n\nTurn Start: Random Sinners gain [GoldenHideWarderFirstPhase] and [GoldenFabricWarderFirstPhase]
   PL: Na początku etapu Meursault zyskuje: [MeursaultBuffWarderFirstPhase]\n\nNa początku tury losowi Grzesznicy otrzymują: [GoldenHideWarderFirstPhase] i [GoldenFabricWarderFirstPhase]
3. [[a1c10p3] Pasywka wroga [148511] — tekst klimatyczny] “그 정지와 변화의 표상은… 신의 권능일 터…!”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148511].flavor
   limit: do 120 znaków
   EN: "That which betokeneth stillness and change... is reserved for none but God...!!"
   PL: “Te uosobienia bezruchu i przemiany… to z pewnością potęga Boga…!”
4. [[a1c10p3] Pasywka wroga [148511] — podsumowanie] 뫼르소가 [MeursaultBuffWarderFirstPhase] 얻음\n매 턴 무작위 수감자에게 [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase] 부여
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148511].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [MeursaultBuffWarderFirstPhase], [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
   znaczenie tagów: [MeursaultBuffWarderFirstPhase] = 이방인 / The Stranger; [GoldenHideWarderFirstPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderFirstPhase] = 정지 / Stillness
   EN: Meursault gains [MeursaultBuffWarderFirstPhase]\nRandom Sinners gain [GoldenHideWarderFirstPhase] and [GoldenFabricWarderFirstPhase] every turn
   PL: Meursault zyskuje: [MeursaultBuffWarderFirstPhase]\nCo turę nakłada na losowych Grzeszników: [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
5. [[a1c10p3] Pasywka wroga [148501] — nazwa] 신의 대리인
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148501].name
   limit: do 40 znaków
   EN: Vicarius Dei
   PL: Namiestnik Boga
6. [[a1c10p3] Pasywka wroga [148501] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n스테이지 시작 시,\n- 체력이 50%인 상태로 시작\n- [UnstableConnection] 2 얻음\n\n세 번째 턴이 되면 강력한 스킬을 사용\n- 해당 턴 동안 수감자에게 피격 시, [ParryingResultDown] 1 얻음 (수감자별 1회)\n\n체력이 1 이하가 되거나 세 번째 턴이 종료되면, 페이즈 변경
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148501].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [UnstableConnection], [ParryingResultDown]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [UnstableConnection] = 불안정한 현현 / Precarious Theophany; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 30\n\nEncounter Start:\n- Begin with 50% HP\n- Gain 2 [UnstableConnection]\n\nOn Turn 3, use a powerful Skill\n- During that turn, when hit by a Sinner, gain 1 [ParryingResultDown] (once per Sinner)\n\nWhen this unit's HP drops to 1 or below, or at the end of the turn 3, enter a new Phase
   PL: Działa efekt [PanicChangeLock],\na jeśli na koniec tury trwa panika, Poczytalność zmienia się na 30\n\nNa początku etapu:\n- Zaczyna z 50% HP\n- Zyskuje: [UnstableConnection] 2\n\nW trzeciej turze używa potężnej umiejętności\n- W tej turze po przyjęciu ciosu od Grzesznika zyskuje: [ParryingResultDown] 1 (1 raz na Grzesznika)\n\nGdy HP wynosi 1 lub mniej albo kończy się trzecia tura, zmienia się faza
7. [[a1c10p3] Pasywka wroga [148501] — tekst klimatyczny] 길에서 벗어난 자들을 단죄하는 검은 신의 대리인.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148501].flavor
   limit: do 120 znaków
   EN: The Vicar of the Obsidian God who visits punishment upon those who have gone astray.
   PL: Namiestnik Czarnego Boga, który potępia zbłąkanych.
8. [[a1c10p3] Pasywka wroga [148501] — podsumowanie] 세 번째 턴에 강력한 스킬 사용\n세 번째 턴 종료 시 페이즈 변경
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148501].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a powerful Skill on Turn 3\nChange the phase at the end of Turn 3
   PL: W trzeciej turze używa potężnej umiejętności\nPo trzeciej turze zmienia się faza
9. [[a1c10p3] Pasywka wroga [148502] — nazwa] 신성형벌촛대
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].name
   limit: do 50 znaków
   EN: Hallowed Candles of Retribution
   PL: Święte świece kary
10. [[a1c10p3] Pasywka wroga [148502] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 둘을 소환함</u></b></mark></color>\n- 턴이 지날 때마다 턴 시작 시 소환하는 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수 +1</u></b></mark></color>\n- 형벌 촛대는 전장에 최대 4개까지 존재할 수 있음\n\n전장의 형벌 촛대가 파괴될 때마다 간수가 [Vulnerable] 1 얻음\n\n스킬 사용 시\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 해당 스킬의 <color=#ff6000><mark=#ff000040><b><u>모든 코인이\n[SuperCoin]으로 변경되고 최종 위력 +2, 피해량 +100%</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable], [SuperCoin]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Summon 2 Candle of Retribution</u></b></mark></color>\n- Summon <color=#ff6000><mark=#ff000040><b><u>+1 more Candle of Retribution</u></b></mark></color> at Turn Start with every passing turn\n- Up to 4 Candles of Retribution can exist simultaneously on the field\n\nEvery time a Candle of Retribution is destroyed, the Warden gains 1 [Vulnerable]\n\nOn Skill Use:\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has 1 Speed, convert all Coins on this unit's Skill into [SuperCoin]s, gain Final Power +2, and deal +100% damage</u></b></mark></color>\n- If there are no Candles of Retribution on the field, Clash Power -1
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>przywołuje dwa Świeczniki Kary</u></b></mark></color>\n- Z każdą turą <color=#ff6000><mark=#ff000040><b><u>liczba przywoływanych na początku tury Świeczników Kary +1</u></b></mark></color>\n- Na polu walki mogą być najwyżej 4 Świeczniki Kary\n\nZa każdym razem, gdy zostaje zniszczony Świecznik Kary na polu walki, Strażnik Więzienny zyskuje: [Vulnerable] 1\n\nPrzy użyciu umiejętności:\n- Jeśli główny cel ma <color=#ff6000><mark=#ff000040><b><u>szybkość 1</u></b></mark></color>, <color=#ff6000><mark=#ff000040><b><u>wszystkie monety tej umiejętności\nzmieniają się w: [SuperCoin], moc końcowa +2, obrażenia +100%</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -1
11. [[a1c10p3] Pasywka wroga [148502] — tekst klimatyczny] 백화점의 운명을 거스르는 죄인들의 위로 떨어지는 촛대.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].flavor
   limit: do 130 znaków
   EN: The candle that smites those sinful ones who dare defy the fate allotted by the department store.
   PL: Świece spadające na grzeszników, którzy sprzeciwiają się przeznaczeniu domu towarowego.
12. [[a1c10p3] Pasywka wroga [148502] — podsumowanie] 매 턴 형벌 촛대 소환, 파괴 시 [Vulnerable] 얻음\n메인 타겟의 속도가 1이면, 스킬 강화
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Summon Candle of Retribution every turn, gain [Vulnerable] when Candle is destroyed\nIf the main target has 1 Speed, strengthen the Skill
   PL: Co turę przywołuje Świeczniki Kary, po ich zniszczeniu zyskuje: [Vulnerable]\nJeśli główny cel ma szybkość 1, umiejętność zostaje wzmocniona
13. [[a1c10p3] Pasywka wroga [148503] — nazwa] 눈물은 천을 적시고
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148503].name
   limit: do 40 znaków
   EN: Tears shall soak the cloth
   PL: Łzy nasączą płótno
14. [[a1c10p3] Pasywka wroga [148503] — opis] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148503].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, when [Sinking] effects trigger, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 per turn per Sinner)
   PL: <color=#ff6000><mark=#ff000040><b><u>Efekt [Sinking] nie obniża Poczytalności tej jednostki, za to</u></b></mark></color>\notrzymuje ona obrażenia od Przygnębienia o tej wartości\n\nPo przyjęciu ciosu od Grzesznika nakłada na niego: [Sinking] (licznik +1)\n(maks. 2 na Grzesznika na turę)
15. [[a1c10p3] Pasywka wroga [148503] — podsumowanie] [Sinking]으로 정신력 감소 대신 우울 피해를 받음\n피격 시 공격자의 [Sinking] 횟수 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148503].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Take Gloom damage from [Sinking] instead of losing SP\nWhen hit, the attacker gains [Sinking] Count
   PL: [Sinking] zamiast obniżać Poczytalność zadaje obrażenia od Przygnębienia\nPo przyjęciu ciosu licznik efektu [Sinking] atakującego rośnie
16. [[a1c10p3] Pasywka wroga [148504] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148504].name
   limit: do 40 znaków
   EN: Perfect Conservation
   PL: Doskonałe zachowanie
17. [[a1c10p3] Pasywka wroga [148504] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeNoir] 위력이 3, [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 발동하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148504].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nTurn Start: At fewer than 3 [ChargeNoir] Potency and fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeNoir]\nna sobie zyskuje: [ChargeNoir] (moc 1)\n\nJeśli na początku tury [ChargeNoir] na sobie ma moc 3 i licznik poniżej 10,\nzyskuje: [ChargeNoir] (licznik +5)\n\nLicznik efektu [ChargeNoir] nie maleje o 1 na koniec tury
18. [[a1c10p3] Pasywka wroga [148504] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148504].flavor
   limit: do 120 znaków
   EN: Within the Sisyphe System, conservation itself is preserved perfectly.
   PL: W Systemie Sisyphe to zachowanie jest zachowane doskonale.
19. [[a1c10p3] Pasywka wroga [148504] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148504].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain [ChargeNoir] Potency when consuming [ChargeNoir] Count cumulatively\n[ChargeNoir] Count is not lost at Turn End
   PL: Łącznie zużywany licznik efektu [ChargeNoir] daje moc efektu [ChargeNoir]\nLicznik efektu [ChargeNoir] nie maleje na koniec tury
20. [[a1c10p3] Pasywka wroga [152001] — nazwa] 형벌적 구속
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152001].name
   limit: do 40 znaków
   EN: Chastening Bonds
   PL: Pokutne więzy
21. [[a1c10p3] Pasywka wroga [152001] — opis] 턴 종료 시 다음 턴에 모든 수감자에게 <color=#ff6000><mark=#ff000040><b><u>[Binding] 2</u></b></mark></color> 부여\n- 페이즈가 넘어가면 이 효과는 적용되지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152001].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Turn End: Inflict <color=#ff6000><mark=#ff000040><b><u>2 [Binding]</u></b></mark></color> next turn on all Sinners\n- This effect does not trigger after Phase change
   PL: Na koniec tury nakłada na następną turę na wszystkich Grzeszników <color=#ff6000><mark=#ff000040><b><u>[Binding] 2</u></b></mark></color>\n- Po zmianie fazy ten efekt nie działa
22. [[a1c10p3] Pasywka wroga [152001] — tekst klimatyczny] 죄인은 묶이라.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152001].flavor
   limit: do 120 znaków
   EN: Let the sinful one be bound.
   PL: Grzeszników należy spętać.
23. [[a1c10p3] Pasywka wroga [152001] — podsumowanie] 다음 턴에 모든 수감자에게 [Binding] 부여
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152001].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Inflict [Binding] on all Sinners next turn
   PL: Nakłada na następną turę na wszystkich Grzeszników: [Binding]
24. [[a1c10p3] Pasywka wroga [152002] — nazwa] 피어오르는 죄악
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152002].name
   limit: do 40 znaków
   EN: Sin Aflame
   PL: Wzbierający grzech
25. [[a1c10p3] Pasywka wroga [152002] — opis] 수감자 스킬에 의해 서브 타겟으로 지정되었을 때,\n해당 스킬로 받는 피해량 -50%\n\n사망 시,\n- 모든 속성 E.G.O 자원 +1\n- 자신을 가장 마지막에 공격한 수감자의 정신력을 5만큼 회복\n· 해당 수감자에게 [Binding]이 있으면, 대신 10만큼 회복\n· 효과 적용 대상을 판별할 수 없으면, 대신 정신력이 가장 낮은 수감자에게 효과 발동
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152002].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: When this unit is sub-targeted by a Sinner's Skill, take -50% damage from the said Skill\n\nUpon defeat:\n- Give 1 E.G.O resource for all Affinities\n- The last Sinner to attack this unit heals 5 SP\n  · If the said Sinner has [Binding], heal 10 SP instead\n  · If the "last Sinner" to attack this unit cannot be determined, above effects activate for the Sinner that has the lowest SP
   PL: Gdy umiejętność Grzesznika wskazuje tę jednostkę jako cel poboczny,\nobrażenia otrzymywane od tej umiejętności -50%\n\nPo śmierci:\n- Zasoby E.G.O wszystkich typów +1\n- Ostatni atakujący Grzesznik odzyskuje 5 pkt Poczytalności\n· Jeśli ma efekt [Binding], zamiast tego 10 pkt\n· Jeśli nie da się ustalić celu efektu, działa on na Grzesznika z najniższą Poczytalnością
26. [[a1c10p3] Pasywka wroga [152002] — podsumowanie] 서브 타겟일 때 받는 피해량 감소\n사망 시, E.G.O 자원 획득, 공격자 정신력 회복
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152002].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take less damage when sub-targeted\nOn death, give E.G.O resource; heal attacker's SP
   PL: Jako cel poboczny otrzymuje mniejsze obrażenia\nPo śmierci daje zasoby E.G.O i przywraca atakującemu Poczytalność
27. [[a1c10p3] Pasywka wroga [148611] — nazwa] …불가능하다!
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148611].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [[a1c10p3] Pasywka wroga [148611] — opis] 턴 시작 시, [GoldenHideWarderSecondPhase]과 [GoldenFabricWarderSecondPhase]가 무작위 수감자에게 부여됨
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148611].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [GoldenHideWarderSecondPhase], [GoldenFabricWarderSecondPhase]
   znaczenie tagów: [GoldenHideWarderSecondPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderSecondPhase] = 정지 / Stillness
   EN: Turn Start: Random Sinners gain [GoldenHideWarderSecondPhase] and [GoldenFabricWarderSecondPhase]
   PL: Na początku tury losowi Grzesznicy otrzymują: [GoldenHideWarderSecondPhase] i [GoldenFabricWarderSecondPhase]
29. [[a1c10p3] Pasywka wroga [148611] — tekst klimatyczny] “그 정지와 변화의 표상은… 신의 권능일 터…!”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148611].flavor
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [[a1c10p3] Pasywka wroga [148611] — podsumowanie] 매 턴 무작위 수감자에게 [GoldenHideWarderSecondPhase], [GoldenFabricWarderSecondPhase] 부여
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148611].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [GoldenHideWarderSecondPhase], [GoldenFabricWarderSecondPhase]
   znaczenie tagów: [GoldenHideWarderSecondPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderSecondPhase] = 정지 / Stillness
   EN: Random Sinners gain [GoldenHideWarderSecondPhase] and [GoldenFabricWarderSecondPhase] every turn
   PL: Co turę nakłada na losowych Grzeszników: [GoldenHideWarderSecondPhase], [GoldenFabricWarderSecondPhase]
31. [[a1c10p3] Pasywka wroga [148605] — nazwa] 고해 도구
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148605].name
   limit: do 40 znaków
   EN: Implements of Confession
   PL: Narzędzia spowiedzi
32. [[a1c10p3] Pasywka wroga [148605] — opis] 간수가 자신의 스킬 효과로 수감자에게 [ConfessionSecondPhase]를 부여할 때,\n다음의 효과가 적용됨\n- [RestrainingNailSecondPhase], [ExecutionNailSecondPhase], [CeremonialNail], [MarkingNail]를 아울러 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]로 지칭</u></b></mark></color>함\n- 간수가 수감자에게 못이나 망치 못을 부여할 때, <color=#ff6000><mark=#ff000040><b><u>제일 마지막에 부여한 효과로 적용</u></b></mark></color>시키고 수치는 합산함\n- <color=#ff6000><mark=#ff000040><b><u>망치 못은 못으로 변경되지 않음</u></b></mark></color>\n\n수감자에게 공격 적중 시, 대상 수감자가 보유한 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] 1당\n피해량 +3%</u></b></mark></color> (최대 27%, 대상별로 적용)\n\n턴 시작 시 간수의 <color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하</u></b></mark></color>면,\n스킬로 부여하는 모든 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] 부여량 +1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148605].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [RestrainingNailSecondPhase], [ExecutionNailSecondPhase], [CeremonialNail], [MarkingNail], [TabExplain]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [RestrainingNailSecondPhase] = 망치 못[단죄] / Hammernail [Condemnation]; [ExecutionNailSecondPhase] = 망치 못[심판] / Hammernail [Judgment]; [CeremonialNail] = 못[형벌] / Nail [Punishment]; [MarkingNail] = 못[속죄] / Nail [Penance]
   EN: When the Warden inflicts [ConfessionSecondPhase] on Sinners using its Skill effects, apply the following:\n- The following effects are <color=#ff6000><mark=#ff000040><b><u>collectively referred to as [ConfessionSecondPhase]:</u></b></mark></color>\n  · [RestrainingNailSecondPhase]\n  · [ExecutionNailSecondPhase]\n  · [CeremonialNail]\n  · [MarkingNail]\n- When the Warden inflicts Nail[TabExplain] or Hammernail on the Sinners, <color=#ff6000><mark=#ff000040><b><u>only the effect that is inflicted last remains</u></b></mark></color>; however, Stacks between Nail[TabExplain] and Hammernail accumulate\n- <color=#ff6000><mark=#ff000040><b><u>Hammernail does not convert into Nail[TabExplain]</u></b></mark></color>\n\nOn Hit against a Sinner, <color=#ff6000><mark=#ff000040><b><u>deal +3% damage for every [ConfessionSecondPhase] on target</u></b></mark></color> (max 27%, separately for each target)\n\nTurn Start: <color=#ff6000><mark=#ff000040><b><u>If the Warden has 50% or lower HP</u></b></mark></color>, all Skills inflict <color=#ff6000><mark=#ff000040><b><u>+1 more [ConfessionSecondPhase]</u></b></mark></color>
   PL: Gdy Strażnik Więzienny swoimi umiejętnościami nakłada na Grzeszników efekt [ConfessionSecondPhase],\ndziałają następujące zasady:\n- [RestrainingNailSecondPhase], [ExecutionNailSecondPhase], [CeremonialNail], [MarkingNail] określa się łącznie <color=#ff6000><mark=#ff000040><b><u>mianem [ConfessionSecondPhase]</u></b></mark></color>\n- Gdy Strażnik Więzienny nakłada na Grzesznika gwóźdź lub gwóźdź-młot, <color=#ff6000><mark=#ff000040><b><u>obowiązuje efekt nałożony jako ostatni</u></b></mark></color>, a wartości się sumują\n- <color=#ff6000><mark=#ff000040><b><u>Gwóźdź-młot nie zmienia się w gwóźdź</u></b></mark></color>\n\nPrzy trafieniu Grzesznika za <color=#ff6000><mark=#ff000040><b><u>każdy punkt jego efektu [ConfessionSecondPhase]\nobrażenia +3%</u></b></mark></color> (maks. 27%, liczone dla każdego celu osobno)\n\nJeśli na początku tury <color=#ff6000><mark=#ff000040><b><u>HP Strażnika Więziennego wynosi 50% lub mniej</u></b></mark></color>,\nkażde nakładanie efektu [ConfessionSecondPhase] przez umiejętności <color=#ff6000><mark=#ff000040><b><u>+1</u></b></mark></color>
33. [[a1c10p3] Pasywka wroga [148605] — podsumowanie] 대상의 [ConfessionSecondPhase]에 따라 피해량 증가\n체력 50% 이하면 [ConfessionSecondPhase] 부여량 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148605].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [ConfessionSecondPhase]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession
   EN: Deal more damage based on [ConfessionSecondPhase] on target\nAt 50%- HP, inflict more [ConfessionSecondPhase]
   PL: Obrażenia rosną zależnie od efektu [ConfessionSecondPhase] celu\nPrzy 50% HP lub mniej nakładany [ConfessionSecondPhase] jest większy
34. [[a1c10p3] Pasywka wroga [148601] — nazwa] 보존의 규율대로
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148601].name
   limit: do 60 znaków
   EN: As Ordained by the Rule of Conservation
   PL: Zgodnie z regułą zachowania
35. [[a1c10p3] Pasywka wroga [148601] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n등장 이후 첫 턴 시작 시,\n- 정신력이 45로 변경됨\n- [EncompassingVoiceSecondPhase] 0, [LeaderVoiceSecondPhase] 1 얻음\n- 직전 페이즈의 [ChargeNoir] 위력과 횟수가 그대로 유지됨
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148601].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [EncompassingVoiceSecondPhase], [LeaderVoiceSecondPhase], [ChargeNoir]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [EncompassingVoiceSecondPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceSecondPhase] = 시지프 형벌의 간수 / Warden of the Sisyphe Penalty; [ChargeNoir] = 보존 / Preservation
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 30\n\nFirst Turn Start after entry:\n- Change SP to 45\n- Gain 0 [EncompassingVoiceSecondPhase] and 1 [LeaderVoiceSecondPhase]\n- [ChargeNoir] Potency and Count carry over from the preceding Phase
   PL: Działa efekt [PanicChangeLock],\na jeśli na koniec tury trwa panika, Poczytalność zmienia się na 30\n\nNa początku pierwszej tury po pojawieniu się:\n- Poczytalność zmienia się na 45\n- Zyskuje: [EncompassingVoiceSecondPhase] 0, [LeaderVoiceSecondPhase] 1\n- Moc i licznik efektu [ChargeNoir] z poprzedniej fazy zostają zachowane
36. [[a1c10p3] Pasywka wroga [148601] — podsumowanie] [PanicChangeLock]\n직전 페이즈의 [ChargeNoir] 위력, 횟수 유지
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148601].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [ChargeNoir]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChargeNoir] = 보존 / Preservation
   EN: [PanicChangeLock]\n[ChargeNoir] Potency and Count carry over from the preceding Phase
   PL: [PanicChangeLock]\nZachowuje moc i licznik efektu [ChargeNoir] z poprzedniej fazy
37. [[a1c10p3] Pasywka wroga [148602] — nazwa] 심판의 날
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].name
   limit: do 40 znaków
   EN: Dies Irae
   PL: Dzień Sądu
38. [[a1c10p3] Pasywka wroga [148602] — opis] 턴 시작 시 [SpreadingVoiceSecondPhase]이 있으면,\n패턴이 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘심판…! 선고…! 단죄…!’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 간수가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘사형 집행’</u></b></mark></color>을 사용\n\n[SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceSecondPhase] 1 얻음</u></b></mark></color>\n\n체력이 50% 이하가 되면,\n해당 턴을 종료(특정 스킬 제외)하고 흐트러짐 상태면 흐트러짐 해제됨\n체력이 1 이하가 되면, 페이즈 변경
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SpreadingVoiceSecondPhase], [EncompassingVoiceSecondPhase], [LeaderVoiceSecondPhase]
   znaczenie tagów: [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [EncompassingVoiceSecondPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceSecondPhase] = 시지프 형벌의 간수 / Warden of the Sisyphe Penalty
   EN: Turn Start: If this unit has [SpreadingVoiceSecondPhase], gain a new pattern and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Judgment... Sentencing... Condemnation!"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Warden loses the Clash while in this pattern</u></b></mark></color>, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Death Unto the Condemned"</u></b></mark></color>\n\nEvery time [SpreadingVoiceSecondPhase] and [EncompassingVoiceSecondPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nAt 50% or lower HP, end the turn (excluding certain Skills); if Staggered, recover from Stagger\nAt 1 or lower HP, enter a new Phase
   PL: Jeśli na początku tury ma efekt [SpreadingVoiceSecondPhase],\nzmienia się schemat ataku i używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Sąd…! Wyrok…! Potępienie…!’</u></b></mark></color>\n- W tej turze min. i maks. szybkość +20\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli w tym schemacie Strażnik Więzienny przegra starcie</u></b></mark></color>,\nw następnej turze schemat zmienia się ponownie i używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Wykonanie wyroku’</u></b></mark></color>\n\nPrzy każdej zmianie [SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]\n<color=#ff6000><mark=#ff000040><b><u>odzyskuje 45 pkt Poczytalności</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [LeaderVoiceSecondPhase] 1</u></b></mark></color>\n\nGdy HP spadnie do 50% lub mniej,\nkończy tę turę (z wyjątkiem określonych umiejętności) i wychodzi z przełamania\nGdy HP wynosi 1 lub mniej, zmienia się faza
39. [[a1c10p3] Pasywka wroga [148602] — tekst klimatyczny] 형벌로도 속죄치 못한 자들은… 심판의 날에 죽으리.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].flavor
   limit: do 120 znaków
   EN: They who have failed to atone through punishment shall perish on the Day of Judgment.
   PL: Ci, których grzechów nie odkupiła nawet kara… umrą w dniu sądu.
40. [[a1c10p3] Pasywka wroga [148602] — podsumowanie] [SpreadingVoiceSecondPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '사형 집행' 사용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [SpreadingVoiceSecondPhase]
   znaczenie tagów: [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: Use a powerful Skill if this unit has [SpreadingVoiceSecondPhase]\nOn Clash Lose in this pattern, use "Death Unto the Condemned" next turn
   PL: Z efektem [SpreadingVoiceSecondPhase] używa potężnej umiejętności\nPo przegranym wtedy starciu w następnej turze używa ‘Wykonanie wyroku’
41. [[a1c10p3] Pasywka wroga [148603] — nazwa] 눈물은 천을 적시고, 천은 목을 조르며
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148603].name
   limit: do 90 znaków
   EN: Tears shall soak the cloth, cloth shall close about the throat...
   PL: Łzy nasączą płótno, płótno zaciśnie się na gardle
42. [[a1c10p3] Pasywka wroga [148603] — opis] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)\n\n[Breath] 위력을 20까지만 얻는 대신,\n<color=#ff6000><mark=#ff000040><b><u>이를 초과하여 얻는 [Breath] 위력 수치만큼 정신력 회복</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148603].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Sinking], [Breath]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 times per turn per Sinner)\n\nThis unit cannot gain [Breath] Potency past 20; <color=#ff6000><mark=#ff000040><b><u>instead, heal SP equal to excess [Breath] Potency gained</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Efekt [Sinking] nie obniża Poczytalności tej jednostki, za to</u></b></mark></color>\notrzymuje ona obrażenia od Przygnębienia o tej wartości\n\nPo przyjęciu ciosu od Grzesznika nakłada na niego: [Sinking] (licznik +1)\n(maks. 2 na Grzesznika na turę)\n\nMoc efektu [Breath] zyskuje tylko do 20,\n<color=#ff6000><mark=#ff000040><b><u>za to za nadwyżkę zyskiwanej mocy [Breath] odzyskuje tyle samo Poczytalności</u></b></mark></color>
43. [[a1c10p3] Pasywka wroga [148603] — podsumowanie] [Sinking]으로 정신력 감소 대신 우울 피해를 받음\n피격 시 공격자의 [Sinking] 횟수 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148603].summary
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [[a1c10p3] Pasywka wroga [148604] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148604].name
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [[a1c10p3] Pasywka wroga [148604] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeNoir] 위력이 5, [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 적용되지 않음\n\n자신의 [ChargeNoir] 위력이 5/10 이상이면, 자신의 [ChargeNoir] 횟수 최대치 +5/+10
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148604].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nTurn Start: At fewer than 5 [ChargeNoir] Potency and fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger\n\nAt 5+/10+ [ChargeNoir] Potency, [ChargeNoir] Count max cap +5/+10
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeNoir]\nna sobie zyskuje: [ChargeNoir] (moc 1)\n\nJeśli na początku tury [ChargeNoir] na sobie ma moc 5 i licznik poniżej 10,\nzyskuje: [ChargeNoir] (licznik +5)\n\nLicznik efektu [ChargeNoir] nie maleje o 1 na koniec tury\n\nJeśli [ChargeNoir] na sobie ma moc co najmniej 5/10, maks. licznik efektu [ChargeNoir] +5/+10
46. [[a1c10p3] Pasywka wroga [148604] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148604].flavor
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [[a1c10p3] Pasywka wroga [148604] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148604].summary
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [[a1c10p3] Pasywka wroga [148711] — nazwa] 젠장, 그런 글리치는 어떻게 찾아낸 거야.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148711].name
   limit: do 80 znaków
   EN: Goddammit. How did you manage to find a glitch like that?
   PL: Cholera, skąd wyście wytrzasnęli takiego glitcha?
49. [[a1c10p3] Pasywka wroga [148711] — opis] 턴 시작 시, [GoldenHideWarderThirdPhase]과 [GoldenFabricWarderThirdPhase]가 무작위 수감자에게 부여됨\n\n<color=#ff6000><mark=#ff000040><b><u>관리자가 특정 행동을 할 경우,\n신부가 무작위 수감자에게 최대 체력 비례 피해를 입히고 [GoldenNail]을 부여</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 50% 미만이 되면, 신부가 시스템에 간섭하여</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>자신의 체력과 정신력을 최대로 회복하고 부정적인 효과를 전부 제거</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148711].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [GoldenHideWarderThirdPhase], [GoldenFabricWarderThirdPhase], [GoldenNail]
   znaczenie tagów: [GoldenHideWarderThirdPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderThirdPhase] = 정지 / Stillness; [GoldenNail] = 못[Console] / Nail [Console]
   EN: Turn Start: Random Sinners gain [GoldenHideWarderThirdPhase] and [GoldenFabricWarderThirdPhase]\n\n<color=#ff6000><mark=#ff000040><b><u>When "the Manager" takes a certain action, the Chaplain deals damage to a random Sinner based on the said Sinner's max HP and inflicts [GoldenNail] on them</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>At lower than 50% HP, the Chaplain manipulates his status on a system level</u></b></mark></color> to <color=#ff6000><mark=#ff000040><b><u>heal both HP and SP up to max and remove all negative effects from self</u></b></mark></color>
   PL: Na początku tury losowi Grzesznicy otrzymują: [GoldenHideWarderThirdPhase] i [GoldenFabricWarderThirdPhase]\n\n<color=#ff6000><mark=#ff000040><b><u>Gdy Kierownik wykona określone działanie,\nKapelan zadaje losowemu Grzesznikowi obrażenia zależne od maks. HP i nakłada: [GoldenNail]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Gdy HP spadnie poniżej 50%, Kapelan ingeruje w system</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>i w pełni odzyskuje HP i Poczytalność oraz usuwa z siebie wszystkie negatywne efekty</u></b></mark></color>
50. [[a1c10p3] Pasywka wroga [148711] — tekst klimatyczny] “시스템이 언제나 완벽할 순 없겠다만은, 이 정도의 버그가 생길 줄은 몰랐지. 쯧, 유지보수팀을 불러야겠군.”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148711].flavor
   limit: do 160 znaków
   EN: "No system's glitch-free all the time, of course, but a bug this bad...? Tsk. Looks like I'll have to call maintenance."
   PL: “Żaden system nie jest zawsze bez zarzutu, ale nie sądziłem, że trafi się błąd tej skali. Tss, trzeba będzie wezwać ekipę serwisową.”
51. [[a1c10p3] Pasywka wroga [148711] — podsumowanie] 매 턴 무작위 수감자에게 [GoldenHideWarderThirdPhase], [GoldenFabricWarderThirdPhase] 부여\n체력 50% 미만 시 완전 회복, 부정적인 효과 제거
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148711].summary
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [GoldenHideWarderThirdPhase], [GoldenFabricWarderThirdPhase]
   znaczenie tagów: [GoldenHideWarderThirdPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderThirdPhase] = 정지 / Stillness
   EN: Random Sinners gain [GoldenHideWarderThirdPhase] and [GoldenFabricWarderThirdPhase] every turn\nWhen reaching lower than 50% HP, fully heal and remove negative effects
   PL: Co turę nakłada na losowych Grzeszników: [GoldenHideWarderThirdPhase], [GoldenFabricWarderThirdPhase]\nPoniżej 50% HP w pełni się leczy i usuwa negatywne efekty
52. [[a1c10p3] Pasywka wroga [148705] — nazwa] 시지프 시스템 유지보수 툴
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148705].name
   limit: do 50 znaków
   EN: Sisyphe System Maintenance Tool
   PL: Narzędzie serwisowe Systemu Sisyphe
53. [[a1c10p3] Pasywka wroga [148705] — opis] 신부가 자신의 스킬 효과로 수감자에게 [ConfessionThirdPhase]를 부여할 때,\n다음의 효과가 적용됨\n- [RestrainingNailThirdPhase], [ExecutionNailThirdPhase], [GoldenNail]을 아울러\n<color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]로 지칭</u></b></mark></color>함\n- 신부가 수감자에게 못을 부여할 때, <color=#ff6000><mark=#ff000040><b><u>제일 마지막에 부여한 효과로 적용</u></b></mark></color>시키고 수치는 합산함\n- <color=#ff6000><mark=#ff000040><b><u>[RestrainingNailThirdPhase], [ExecutionNailThirdPhase]는\n[GoldenNail]로 변경되지 않음</u></b></mark></color>\n\n수감자에게 공격 적중 시, 대상 수감자가 보유한 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] 1당\n피해량 +5%</u></b></mark></color> (최대 45%, 대상별로 적용)\n\n턴 시작 시 신부의 <color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하</u></b></mark></color>면,\n스킬로 부여하는 모든 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]의 부여량 +1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148705].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [RestrainingNailThirdPhase], [ExecutionNailThirdPhase], [GoldenNail], [TabExplain]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [RestrainingNailThirdPhase] = 못[Exception] / Nail [Exception]; [ExecutionNailThirdPhase] = 못[Breakpoint] / Nail [Breakpoint]; [GoldenNail] = 못[Console] / Nail [Console]
   EN: When the Chaplain inflicts [ConfessionThirdPhase] on Sinners using its Skill effects, apply the following:\n- The following effects are <color=#ff6000><mark=#ff000040><b><u>collectively referred to as [ConfessionThirdPhase]</u></b></mark></color>:\n  · [RestrainingNailThirdPhase]\n  · [ExecutionNailThirdPhase]\n  · [GoldenNail]\n- When the Chaplain inflicts Nail[TabExplain] on the Sinners, <color=#ff6000><mark=#ff000040><b><u>only the effect that is inflicted last remains</u></b></mark></color>; however, Stacks between effects accumulate\n<color=#ff6000><mark=#ff000040><b><u>- [RestrainingNailThirdPhase] and [ExecutionNailThirdPhase] do not convert into [GoldenNail]</u></b></mark></color>\n\nOn Hit against a Sinner, <color=#ff6000><mark=#ff000040><b><u>deal +5% damage for every [ConfessionThirdPhase]</u></b></mark></color> on target (max 45%, separately for each target)\n\nTurn Start: <color=#ff6000><mark=#ff000040><b><u>If the Chaplain has 50% or lower HP</u></b></mark></color>, all Skills inflict <color=#ff6000><mark=#ff000040><b><u>+1 more [ConfessionThirdPhase]</u></b></mark></color>
   PL: Gdy Kapelan swoimi umiejętnościami nakłada na Grzeszników efekt [ConfessionThirdPhase],\ndziała co następuje:\n- [RestrainingNailThirdPhase], [ExecutionNailThirdPhase] i [GoldenNail]\n<color=#ff6000><mark=#ff000040><b><u>nazywane są łącznie [ConfessionThirdPhase]</u></b></mark></color>\n- Gdy Kapelan nakłada na Grzeszników gwoździe, <color=#ff6000><mark=#ff000040><b><u>obowiązuje efekt nałożony jako ostatni</u></b></mark></color>, a wartości się sumują\n- <color=#ff6000><mark=#ff000040><b><u>[RestrainingNailThirdPhase], [ExecutionNailThirdPhase] nie zmieniają się\nw [GoldenNail]</u></b></mark></color>\n\nPrzy trafieniu Grzesznika atakiem: <color=#ff6000><mark=#ff000040><b><u>obrażenia +5% za każdy punkt\nefektu [ConfessionThirdPhase] celu</u></b></mark></color> (maks. 45%, osobno dla każdego celu)\n\nJeśli na początku tury <color=#ff6000><mark=#ff000040><b><u>HP Kapelana wynosi 50% lub mniej</u></b></mark></color>,\n<color=#ff6000><mark=#ff000040><b><u>każda wartość efektu [ConfessionThirdPhase] nakładana umiejętnościami +1</u></b></mark></color>
54. [[a1c10p3] Pasywka wroga [148705] — tekst klimatyczny] “매뉴얼에 따르면… 이럴 때는 전부 다시 조정해야 돼. 다 이미 규정된 사항이라고. 여기 매뉴얼에 적혀있는 것만 봐도… 아, 그쪽에선 볼 수가 없겠군.”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148705].flavor
   limit: do 290 znaków
   EN: "According to the manual... when this happens, everything has to be readjusted. It's all been laid out in the regulations already. You can see it right here in the manual... ah. Right. You can't see this from where you are."
   PL: “Według instrukcji… w takim razie trzeba wszystko wyregulować od nowa. To już wszystko jest ujęte w przepisach. Choćby z tego, co stoi w instrukcji… ach, no tak, stamtąd nie widzicie.”
55. [[a1c10p3] Pasywka wroga [148705] — podsumowanie] 대상의 [ConfessionThirdPhase]에 따라 피해량 증가\n체력 50% 이하면 [ConfessionThirdPhase] 부여량 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148705].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [ConfessionThirdPhase]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜
   EN: Deal more damage based on [ConfessionThirdPhase] on target\nAt 50%- HP, inflict more [ConfessionThirdPhase]
   PL: Obrażenia rosną zależnie od efektu [ConfessionThirdPhase] celu\nPrzy 50% HP lub mniej rośnie nakładana wartość efektu [ConfessionThirdPhase]
56. [[a1c10p3] Pasywka wroga [148701] — nazwa] ‘보존의 규율대로’
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148701].name
   limit: do 60 znaków
   EN: "As Ordained by the Rule of Conservation"
   PL: “Zgodnie z regułą zachowania”
57. [[a1c10p3] Pasywka wroga [148701] — opis] <color=#ff6000><mark=#ff000040><b><u>합 횟수가 10 이상</u></b></mark></color>이 되면, 해당 스킬의 <color=#ff6000><mark=#ff000040><b><u>합 위력 +(합을 진행한 횟수)</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 <color=#ff6000><mark=#ff000040><b><u>위력이 최대 50까지 누적</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>횟수는 최대 15까지 누적</u></b></mark></color>됨\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n\n[PanicChangeLock] 효과가 적용되며,\n<color=#ff6000><mark=#ff000040><b><u>정신력이 0 미만으로 내려가지 않음</u></b></mark></color>\n\n등장 이후 첫 턴 시작 시,\n- 정신력이 45로 변경됨\n- [EncompassingVoiceThirdPhase] 0 얻음, [LeaderVoiceThirdPhase] 1 얻음\n- 직전 페이즈의 [ChargeNoir] 위력과 횟수가 그대로 유지됨
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148701].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [EncompassingVoiceThirdPhase], [LeaderVoiceThirdPhase], [ChargeNoir]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [EncompassingVoiceThirdPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceThirdPhase] = 시지프 형벌의 신부 / Chaplain of the Sisyphe Penalty …
   EN: <color=#ff6000><mark=#ff000040><b><u>At 10+ Clashes</u></b></mark></color>, the said Skill <color=#ff6000><mark=#ff000040><b><u>gains Clash Power by (Clash Count)</u></b></mark></color>\n\nFor [Combustion], [Laceration], [Vibration], [Burst], [Sinking]:\n- <color=#ff6000><mark=#ff000040><b><u>Max Potency cap: 50\n- Max Count cap: 15</u></b></mark></color>\n- Take -50% damage from above effects\n\nApply the [PanicChangeLock] effect, and <color=#ff6000><mark=#ff000040><b><u>this unit's SP does not drop below 0</u></b></mark></color>\n\nFirst Turn Start after entry:\n- Change SP to 45\n- Gain 0 [EncompassingVoiceThirdPhase] and 1 [LeaderVoiceThirdPhase]\n- [ChargeNoir] Potency and Count carry over from the preceding Phase
   PL: Od <color=#ff6000><mark=#ff000040><b><u>10 starć</u></b></mark></color> ta umiejętność ma <color=#ff6000><mark=#ff000040><b><u>siłę starcia +(liczba starć)</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]: <color=#ff6000><mark=#ff000040><b><u>moc do 50</u></b></mark></color>, <color=#ff6000><mark=#ff000040><b><u>licznik do 15</u></b></mark></color>\nObrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\n\nDziała [PanicChangeLock],\n<color=#ff6000><mark=#ff000040><b><u>Poczytalność nie spada poniżej 0</u></b></mark></color>\n\nNa początku 1. tury po pojawieniu się:\n- Poczytalność 45\n- Zyskuje: [EncompassingVoiceThirdPhase] 0, [LeaderVoiceThirdPhase] 1\n- Zachowuje moc i licznik [ChargeNoir] z poprzedniej fazy
58. [[a1c10p3] Pasywka wroga [148701] — podsumowanie] 합 횟수 10 이상이면 합 위력 증가\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 감소
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148701].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At 10+ Clash Count, gain Clash Power\nTake less damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Przy co najmniej 10 starciach rośnie siła starcia\nMniejsze obrażenia od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
59. [[a1c10p3] Pasywka wroga [148702] — nazwa] ‘심판의 날’
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].name
   limit: do 40 znaków
   EN: "Dies Irae"
   PL: “Dzień Sądu”
60. [[a1c10p3] Pasywka wroga [148702] — opis] 턴 시작 시 [SpreadingVoiceThirdPhase]이 있으면, 패턴이 변경되고\n<color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘시지프 시스템을 진짜 망가트리려고?’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 신부가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘강제 퇴장’</u></b></mark></color>을 사용\n\n[SpreadingVoiceThirdPhase]/[EncompassingVoiceThirdPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceThirdPhase] 1 얻음</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SpreadingVoiceThirdPhase], [EncompassingVoiceThirdPhase], [LeaderVoiceThirdPhase]
   znaczenie tagów: [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [EncompassingVoiceThirdPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceThirdPhase] = 시지프 형벌의 신부 / Chaplain of the Sisyphe Penalty
   EN: Turn Start: If this unit has [SpreadingVoiceThirdPhase], gain a new pattern and use a <color=#ff6000><mark=#ff000040><b><u>powerful Skill, "Do you seriously mean to break the Sisyphe System?"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Chaplain loses the Clash</u></b></mark></color> while in this pattern, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Systemwide Ban"</u></b></mark></color>\n\nEvery time [SpreadingVoiceThirdPhase] and [EncompassingVoiceThirdPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceThirdPhase]</u></b></mark></color>
   PL: Jeśli na początku tury ma efekt [SpreadingVoiceThirdPhase], zmienia się schemat\ni używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Naprawdę chcesz zepsuć System Sisyphe?’</u></b></mark></color>\n- W tej turze minimalna i maksymalna szybkość +20\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>w tym schemacie Kapelan przegra starcie</u></b></mark></color>,\nw następnej turze schemat zmienia się ponownie i używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Przymusowe usunięcie’</u></b></mark></color>\n\nPrzy każdej zamianie efektu [SpreadingVoiceThirdPhase]/[EncompassingVoiceThirdPhase]\n<color=#ff6000><mark=#ff000040><b><u>odzyskuje 45 pkt Poczytalności</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [LeaderVoiceThirdPhase] 1</u></b></mark></color>
61. [[a1c10p3] Pasywka wroga [148702] — tekst klimatyczny] 벌받고도 반성을 안 했으면, 심판받아야지. 죽을 만큼 말이야.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].flavor
   limit: do 170 znaków
   EN: If getting punished still wasn't enough to make you reflect, then I guess it's time for judgment. Enough to kill you, that is.
   PL: Skoro kara nie nauczyła was skruchy, trzeba was osądzić. Na śmierć.
62. [[a1c10p3] Pasywka wroga [148702] — podsumowanie] [SpreadingVoiceThirdPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '강제 퇴장' 사용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [SpreadingVoiceThirdPhase]
   znaczenie tagów: [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: Use a powerful Skill if this unit has [SpreadingVoiceThirdPhase]\nOn Clash Lose in this pattern, use "Systemwide Ban" next turn
   PL: Z efektem [SpreadingVoiceThirdPhase] używa potężnej umiejętności\nPo przegranym starciu w następnej turze używa ‘Przymusowego usunięcia’
63. [[a1c10p3] Pasywka wroga [148703] — nazwa] 눈물은 천을 적시고, 천은 목을 조르며… 말도 안 떠오르네.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].name
   limit: do 140 znaków
   EN: Tears shall soak the cloth, cloth shall close about the throat... now I can't even remember what's next.
   PL: Łzy nasączą płótno, płótno zaciśnie się na gardle… zapomniałem, co dalej.
64. [[a1c10p3] Pasywka wroga [148703] — opis] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)\n\n[Breath] 위력을 20까지만 얻는 대신,\n<color=#ff6000><mark=#ff000040><b><u>이를 초과하여 얻는 [Breath] 위력만큼 정신력 회복</u></b></mark></color>\n\n수감자에게 [VibrationExplosion] 시 대상 수감자에게 <color=#ff6000><mark=#ff000040><b><u>흐트러짐 선이 없으면</u></b></mark></color>,\n흐트러짐 피해 대신 대상의 [Vibration] 위력 절반만큼 <color=#ff6000><mark=#ff000040><b><u>나태 피해를 입힘</u></b></mark></color> (흐트러진 대상 제외, 대상별로 적용)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Sinking], [Breath], [VibrationExplosion], [Vibration]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, when [Sinking] effects trigger, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 per turn per Sinner)\n\nThis unit cannot gain [Breath] Potency past 20; <color=#ff6000><mark=#ff000040><b><u>instead, heal SP equal to excess [Breath] Potency gained</u></b></mark></color>\n\nWhen triggering [VibrationExplosion] on Sinners, <color=#ff6000><mark=#ff000040><b><u>if the targeted Sinner does not have a Stagger Threshold</u></b></mark></color>, <color=#ff6000><mark=#ff000040><b><u>deal ([Vibration] Potency on target / 2) Sloth damage</u></b></mark></color> (except Staggered targets; calculated separately for each target)
   PL: <color=#ff6000><mark=#ff000040><b><u>Efekt [Sinking] nie obniża Poczytalności tej jednostki</u></b></mark></color>,\nlecz zadaje jej obrażenia od Przygnębienia o tej wartości\n\nPo przyjęciu ciosu od Grzesznika: [Sinking] tego Grzesznika: licznik +1\n(maks. 2 na turę na Grzesznika)\n\nMoc efektu [Breath] zyskuje tylko do 20,\nza to <color=#ff6000><mark=#ff000040><b><u>odzyskuje Poczytalność równą mocy zyskanej ponad ten limit</u></b></mark></color>\n\nPrzy wywołaniu efektu [VibrationExplosion] na Grzeszniku, jeśli <color=#ff6000><mark=#ff000040><b><u>nie ma on progu przełamania</u></b></mark></color>,\nzamiast obrażeń przełamania otrzymuje <color=#ff6000><mark=#ff000040><b><u>obrażenia od Lenistwa równe połowie mocy efektu [Vibration] celu</u></b></mark></color> (poza przełamanymi celami, osobno dla każdego)
65. [[a1c10p3] Pasywka wroga [148703] — tekst klimatyczny] “정말 ‘기도하기’라도 해야 하지 않겠어?”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].flavor
   limit: do 120 znaków
   EN: “About time you started 'praying,' don't you think?”
   PL: “Czy nie czas wreszcie zacząć się ‘modlić’?”
66. [[a1c10p3] Pasywka wroga [148703] — podsumowanie] 피격 시 공격자의 [Sinking] 횟수 증가\n[VibrationExplosion] 시 흐트러짐 선이 없으면 나태 피해
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [VibrationExplosion]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: When hit, inflict [Sinking] Count on the attacker\nOn [VibrationExplosion], deal Sloth damage if target does not have a Stagger Threshold
   PL: Po przyjęciu ciosu rośnie licznik efektu [Sinking] atakującego\nPrzy [VibrationExplosion] bez progu przełamania zadaje obrażenia od Lenistwa
67. [[a1c10p3] Pasywka wroga [148704] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148704].name
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [[a1c10p3] Pasywka wroga [148704] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeNoir] 위력이 10, [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 적용되지 않음\n\n자신의 [ChargeNoir] 위력이 5/10 이상이면, 자신의 [ChargeNoir] 횟수 최대치 +5/+10
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148704].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nTurn Start: At fewer than 10 [ChargeNoir] Potency and fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger\n\nAt 5+/10+ [ChargeNoir] Potency, [ChargeNoir] Count max cap +5/+10
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeNoir]\nna sobie zyskuje: moc efektu [ChargeNoir] 1\n\nJeśli na początku tury [ChargeNoir] na sobie ma moc 10 i licznik poniżej 10,\n[ChargeNoir] na sobie: licznik +5\n\nLicznik efektu [ChargeNoir] nie maleje o 1 na koniec tury\n\nJeśli moc efektu [ChargeNoir] na sobie wynosi co najmniej 5/10, maks. licznik tego efektu +5/+10
69. [[a1c10p3] Pasywka wroga [148704] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148704].flavor
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [[a1c10p3] Pasywka wroga [148704] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148704].summary
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [[a1c10p3] Pasywka wroga [148706] — nazwa] 자, 이제 퇴근해 볼까
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148706].name
   limit: do 50 znaków
   EN: All right. Time to clock out.
   PL: Dobra, czas na fajrant.
72. [[a1c10p3] Pasywka wroga [148706] — opis] 턴 종료 시 [ChargeNoir] 위력이 10을 초과하면,\n초과한 수치만큼 [ChargeNoir] 위력을 소모하여 소모한 수치만큼\n[Dominion] 얻음\n- 이 패시브 효과로 [Dominion]을 전부 소모한 이후에는 이 효과가 발동하지 않음\n\n자신의 체력이 처음으로 <color=#ff6000><mark=#ff000040><b><u>33% 이하가 되면, 패턴이 변경</u></b></mark></color>됨\n- 보유한 [Dominion]을 전부 소모하여 자신의 <color=#ff6000><mark=#ff000040><b><u>최대 체력의\n(25 + [Dominion] 수치)%만큼 비휘발성 보호막 얻음</u></b></mark></color>\n- 소모한 [Dominion] 수치만큼 방어 레벨이 영구적으로 감소
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148706].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ChargeNoir], [Dominion]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Dominion] = 시지프 시스템 보존 / Sisyphe System Preservation
   EN: Turn End: At more than 10 [ChargeNoir] Potency, consume excess [ChargeNoir] Potency and gain ([ChargeNoir] Potency consumed) [Dominion]\n- This effect does not trigger again after all [Dominion] has been consumed by the effects of this Passive\n\nWhen this unit's HP drops to <color=#ff6000><mark=#ff000040><b><u>33% or lower for the first time in this Encounter, gain a new pattern</u></b></mark></color>\n- Consume all [Dominion] on self and <color=#ff6000><mark=#ff000040><b><u>gain persistent Shield equal to (25 + [Dominion] Stack)% of this unit's max HP</u></b></mark></color>\n- Permanently lose Defense Level equal to [Dominion] Stack consumed
   PL: Jeśli na koniec tury moc efektu [ChargeNoir] przekracza 10,\nzużywa nadwyżkę mocy efektu [ChargeNoir] i zyskuje\n[Dominion] o zużytej wartości\n- Po zużyciu całego efektu [Dominion] przez tę pasywkę efekt ten już się nie aktywuje\n\nGdy własne HP po raz pierwszy spadnie do <color=#ff6000><mark=#ff000040><b><u>33% lub mniej, zmienia się schemat</u></b></mark></color>\n- Zużywa cały efekt [Dominion] i zyskuje nieulotną Tarczę równą <color=#ff6000><mark=#ff000040><b><u>(25 + wartość efektu [Dominion])% maks. HP</u></b></mark></color>\n- Poziom Obrony trwale maleje o zużytą wartość efektu [Dominion]
73. [[a1c10p3] Pasywka wroga [148706] — tekst klimatyczny] “이러니저러니 해도 시지프 시스템은 N사에 반드시 필요해. 이 시스템이 무너지면… 다시 야만의 시대로 돌아가야 한다고.”\n\n“그러니까 매뉴얼대로, 너희는 이 백화점에서 나갈 수 없어. 예외는 없다는 거지.”
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148706].flavor
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Say what you want, the Sisyphe System is something N Corp. absolutely needs. If this system goes down... we're back to barbarism."\n\n"So, just like the manual says, you don't get to leave this department store. No exceptions."
   PL: “Cokolwiek by mówić, System Sisyphe jest N Corp. niezbędny. Jeśli ten system runie… trzeba będzie wrócić do epoki barbarzyństwa.”\n\n“Więc zgodnie z instrukcją nie możecie opuścić tego domu towarowego. Czyli żadnych wyjątków.”
74. [[a1c10p3] Pasywka wroga [148706] — podsumowanie] [ChargeNoir] 위력 10 초과분이 [Dominion]이 됨\n체력 33% 이하 시 패턴 변경, 보호막 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148706].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [Dominion]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Dominion] = 시지프 시스템 보존 / Sisyphe System Preservation
   EN: Convert 10 surplus [ChargeNoir] Potency into [Dominion]\nAt 33% or lower HP, change the pattern and gain Shield
   PL: Nadwyżka mocy efektu [ChargeNoir] ponad 10 staje się efektem [Dominion]\nPrzy 33% HP lub mniej zmienia schemat i zyskuje Tarczę
75. [[a1c10p3] Pasywka wroga [152201] — nazwa] 모베즈 푸아(mauvaise foi)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152201].name
   limit: do 40 znaków
   EN: Mauvaise Foi
   PL: Mauvaise Foi
76. [[a1c10p3] Pasywka wroga [152201] — opis] 전투 중 누적으로 자신의 [ChargeKhaki] 횟수를 10 소모할 때마다 [ChargeKhaki] 위력 1 얻음\n- 턴 종료시 [ChargeKhaki] 횟수 감소하는 효과가 발동하지 않음\n\n자신의 [ChargeKhaki] 횟수만큼 턴 종료 시 [Breath] 위력 얻음 (최대 10)\n자신의 [ChargeKhaki] 위력만큼 턴 종료 시 [Breath] 횟수 얻음 (최대 5)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -60%\n- [Vibration]으로 받는 흐트러짐 피해량 -60%\n\n동일한 대상과의 합 진행 시 10합 당, 자신의 합 위력 +1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152201].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki], [Breath], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Gain 1 [ChargeKhaki] Potency for every 10 cumulative [ChargeKhaki] Count this unit consumes in this Encounter\n- The "Turn End: Lose 1 Count" effect on [ChargeKhaki] does not trigger\n\nTurn End: Gain [Breath] Potency equal to [ChargeKhaki] Count on self (max 10)\nTurn End: Gain [Breath] Count equal to [ChargeKhaki] Potency on self (max 5)\n\nTake -60% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n- Stagger Threshold raised from [Vibration] -60%\n\nAt 10+ Clashes against the same target, gain Clash Power by (Clash Count / 10)
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeKhaki] zyskuje: moc efektu [ChargeKhaki] 1\n- Licznik efektu [ChargeKhaki] nie maleje na koniec tury\n\nNa koniec tury zyskuje moc efektu [Breath] równą licznikowi efektu [ChargeKhaki] (maks. 10)\nNa koniec tury zyskuje licznik efektu [Breath] równy mocy efektu [ChargeKhaki] (maks. 5)\n\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -60%\n- Obrażenia przełamania od efektu [Vibration] -60%\n\nW starciu z tym samym celem: za każde 10 starć siła starcia +1
77. [[a1c10p3] Pasywka wroga [152201] — tekst klimatyczny] 자기기만.\n세계로부터 도망친다. 두려움과 불안의 세계, 그곳을 피해 도망치고, 또 도망친다.\n\n스스로 자리에 못 박음으로써 무대 위로 도망간다. 무대에 올라선 배우는 역할에 완전히 몰입한다. 자신을 속이고 기만한다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152201].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Bad faith.\n\nA flight from the world—from a world of fear and anxiety. Escape is sought again and again. \n\nOne escapes onto the stage by nailing oneself firmly into place. Like an actor upon a stage, the role is inhabited completely. Total immersion gives way to deception, and deception to self-deception.
   PL: Samooszukiwanie.\nUcieka od świata. Przed światem lęku i niepokoju ucieka, i ucieka bez końca.\n\nPrzybijając się do miejsca, ucieka na scenę. Aktor na scenie cały zanurza się w roli. Oszukuje i zwodzi samego siebie.
78. [[a1c10p3] Pasywka wroga [152202] — nazwa] 왈츠의 박자, 기억해?
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152202].name
   limit: do 50 znaków
   EN: Remember the rhythm of the waltz?
   PL: Pamiętasz rytm walca?
79. [[a1c10p3] Pasywka wroga [152202] — opis] 한번의 합에서 합 횟수가 4번 이상이면, 합 횟수 4당 3번째 합의 승리한 대상의 피해량 +15% (최대 3회)\n- 해당 합에서 승리한 스킬이 1번째 합에서도 승리했으면, 최종 위력 +1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152202].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 4+ Clashes in the same Clash:\n- From the 3rd Clash, the winner of the 3rd Clash deals +15% damage for every 4th Clash won (3 times max)\n- If the Skill that won the Clash won the first Clash, Final Power +1
   PL: Jeśli w jednym starciu liczba starć wynosi co najmniej 4: za każde 4 starcia obrażenia celu, który wygrał 3. starcie, +15% (maks. 3 razy)\n- Jeśli umiejętność, która wygrała to starcie, wygrała też 1. starcie: moc końcowa +1
80. [[a1c10p3] Pasywka wroga [152202] — tekst klimatyczny] 함께 경험했잖아.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152202].flavor
   limit: do 120 znaków
   EN: It was a shared experience, wasn't it?
   PL: Przecież przeżyliśmy to razem.
81. [[a1c10p3] Pasywka wroga [152203] — nazwa] 사르트르
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152203].name
   limit: do 40 znaków
   EN: Sartre
   PL: Sartre
82. [[a1c10p3] Pasywka wroga [152203] — opis] <color=#ff6000><mark color=#ff000040><b><u>3턴마다 시지프 백화점 설계도를 3명 소환</color></mark></b></u>하고 보호막을 자신의 최대 체력만큼 얻음\n- 해당 턴 동안 흐트러짐 상태시 흐트러짐을 해제하고 흐트러짐 상태가 되지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>시지프 백화점 설계도를 ‘포착’으로 죽였으면, [JeanneDesign]을 얻음</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 [JeanneDesign]이 3이면, [JeanneManager]으로 변경됨</color></mark></b></u>\n시지프 백화점 설계도를 <color=#ff6000><mark color=#ff000040><b><u>자신의 ‘포착’으로 한명도 죽이지 못했으면,</color></mark></b></u> 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152203].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [JeanneDesign], [JeanneManager], [Vulnerable]
   znaczenie tagów: [JeanneDesign] = 못 박힘 / Nailed; [JeanneManager] = 앙가즈망(engagement) / Engagement; [Vulnerable] = 취약 / Fragile
   EN: <color=#ff6000><mark color=#ff000040><b><u>Summon 3 "Grand Magasin Sisyphe Blueprint" every 3 turns</color></mark></b></u> and gain Shield equal to this unit's max HP\n- For that turn, when Staggered, recover from Stagger and cannot be Staggered again for the rest of the turn\n\n<color=#ff6000><mark color=#ff000040><b><u>After killing a "Grand Magasin Sisyphe Blueprint" with the "Focusing" Skill, gain [JeanneDesign]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>At 3 [JeanneDesign], convert [JeanneDesign] into [JeanneManager]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>If this unit failed to kill a single "Grand Magasin Sisyphe Blueprint" with its "Focusing" Skill</color></mark></b></u>, gain 1 [Vulnerable] next turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>Co 3 tury przywołuje 3 Plany Domu Towarowego Sisyphe</color></mark></b></u> i zyskuje Tarczę równą maks. HP\n- W tych turach, jeśli jest w stanie przełamania, usuwa go i nie może zostać przełamana\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli Plan Domu Towarowego Sisyphe ginie od ‘Uchwycenia’, zyskuje: [JeanneDesign]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy [JeanneDesign] na sobie wynosi 3, zmienia się w [JeanneManager]</color></mark></b></u>\nJeśli <color=#ff6000><mark color=#ff000040><b><u>własne ‘Uchwycenie’ nie zabije żadnego</color></mark></b></u> Planu Domu Towarowego Sisyphe, w następnej turze zyskuje: [Vulnerable] 1
83. [[a1c10p3] Pasywka wroga [152203] — tekst klimatyczny] 시지프탑 네 명의 거인 중 하나.\n\n그중 시지프 시스템의 설계를 맡은 건축가이자, 재단사. 자신의 관점대로 쌓아 올리는 역할, 직업, 혹은 그 무언가.\n\n잔느에게 구토감을 일으키지 않는, 사르토리얼적으로 재단하여 못 박고, 꿰매어 쌓아 올린 장소.\n\n시지프 백화점.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152203].flavor
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One of the four Giants of Sisyphe Tower.\n\nAmong them, she is the architect of the Sisyphe System—a tailor, a designer, the executor of the role, or a job, or something... that builds the world up according to a viewpoint of her own.\n\nCut to her measure, nailed into place, stitched together piece by piece—this is a sartorial world shaped so that she might look upon it without being nauseated.\n\nThis is Grand Magasin Sisyphe.
   PL: Jedna z czworga Olbrzymów Wieży Sisyphe.\n\nA wśród nich architektka, która zaprojektowała System Sisyphe, a zarazem krawcowa. Rola, zawód, a może jeszcze coś, co buduje wszystko warstwa po warstwie według własnego spojrzenia.\n\nMiejsce skrojone po sartorialnemu, przybite, zszyte i spiętrzone tak, by nie budziło w Jeanne mdłości.\n\nDom Towarowy Sisyphe.
84. [[a1c10p3] Pasywka wroga [152204] — nazwa] 난 말이야…
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152204].name
   limit: do 40 znaków
   EN: You know, I...
   PL: Wiesz… ja…
85. [[a1c10p3] Pasywka wroga [152204] — opis] 스테이지 시작 시 정신력 45로 시작함\n\n뫼르소가 사망하면, 수감자가 전투 패배함\n\n<color=#ff6000><mark color=#ff000040><b><u>체력이 50% 이하면,</color></mark></b></u> 피해를 받지 않고, 페이즈 변경\n- 페이즈 변경 시 보유한 부정적인 효과 중 해제 가능한 효과를 제거함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152204].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Start this Encounter with 45 SP\n\nWhen Meursault is defeated, the Sinners lose the Encounter\n\n<color=#ff6000><mark color=#ff000040><b><u>At 50%- HP</color></mark></b></u>, stop taking any damage and enter a new Phase\n- When entering a new Phase, remove all removable negative effects on self
   PL: Na początku etapu ma 45 Poczytalności\n\nJeśli Meursault zginie, Grzesznicy przegrywają walkę\n\n<color=#ff6000><mark color=#ff000040><b><u>Przy 50% HP lub mniej</color></mark></b></u> nie otrzymuje obrażeń i zmienia się faza\n- Przy zmianie fazy usuwa z siebie usuwalne negatywne efekty
86. [[a1c10p3] Pasywka wroga [152204] — tekst klimatyczny] 당신이 바깥으로 나가지 않았으면 좋겠어.\n\n마 퓌스, 나와 함께 다음 무대로 가자.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152204].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I don't want you going back outside.\n\nCome with me onto the next stage instead, ma puce.
   PL: Wolałabym, żebyś nie wychodził na zewnątrz.\n\nMa puce, chodź ze mną na następną scenę.
87. [[a1c10p3] Pasywka wroga [152301] — nazwa] 왈츠의 경험. 기억해?
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152301].name
   limit: do 60 znaków
   EN: Remember the experience of the waltz?
   PL: Doświadczenie walca. Pamiętasz?
88. [[a1c10p3] Pasywka wroga [152301] — opis] 이번 페이즈동안 피해를 받지 않음\n\n턴 시작시, 자신이 [JeannePartnerTwo] 1, [JeannePathos] 1을, 뫼르소가 [JeannePartner] 1, [JeanneLogos] 1을 얻음 (전투당 1회)\n\n일방공격을 당하거나 합 패배 시 ‘작은 다툼들도 있었지.’ 스킬 발동\n<color=#ff6000><mark color=#ff000040><b><u>뫼르소의 위 슬롯에 특정 스킬을 생성함</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152301].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [JeannePartnerTwo], [JeannePathos], [JeannePartner], [JeanneLogos]
   znaczenie tagów: [JeannePartnerTwo] = 에트르 뿌르 수아(être-pour-soi) / Être-pour-soi; [JeannePathos] = 파토스 - 데지르 데트르(désir d'être) / Pathos - Désir d'être; [JeannePartner] = 에트르 뿌르 오트뤼(être-pour-autrui) / Être-pour-autrui; [JeanneLogos] = 로고스 - 망끄 데트르(manque d'être) / Logos - Manque d'être
   EN: Does not take any damage for this Phase\n\nTurn Start (once per Encounter): \n- Jeanne gains 1 [JeannePartnerTwo] and 1 [JeannePathos]\n- Meursault gains 1 [JeannePartner] and 1 [JeanneLogos]\n\nWhen attacked by Unopposed Attacks, or when losing a Clash, activate the "We had our little quarrels, yes." Skill\n<color=#ff6000><mark color=#ff000040><b><u>Generate a unique Skill in Meursault's upper Skill Slot</color></mark></b></u>
   PL: W tej fazie nie otrzymuje obrażeń\n\nNa początku tury zyskuje: [JeannePartnerTwo] 1, [JeannePathos] 1, a Meursault zyskuje: [JeannePartner] 1, [JeanneLogos] 1 (1 raz na walkę)\n\nPo przyjęciu ataku jednostronnego lub przegranym starciu aktywuje umiejętność ‘Zdarzały się nam drobne sprzeczki.’\n<color=#ff6000><mark color=#ff000040><b><u>Tworzy określoną umiejętność w slocie nad Meursaultem</color></mark></b></u>
89. [[a1c10p3] Pasywka wroga [152301] — tekst klimatyczny] 기억 속 왈츠, 다시 경험하는 거야.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152301].flavor
   limit: do 120 znaków
   EN: That waltz in your memory—let's re-experience it.
   PL: Walc we wspomnieniach. Przeżyjmy go jeszcze raz.
90. [[a1c10p3] Pasywka wroga [152302] — nazwa] 라 노제(la nausée)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152302].name
   limit: do 40 znaków
   EN: La Nausée
   PL: La Nausée
91. [[a1c10p3] Pasywka wroga [152302] — opis] 뫼르소가 사망하면, 수감자가 전투 패배함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 [JeannePathos]가 100이면,</color></mark></b></u> 사용하고 있는 스킬 종료 시 페이즈 변경\n- 페이즈 변경 시 보유한 부정적인 효과 중 해제 가능한 효과를 제거함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152302].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [JeannePathos]
   znaczenie tagów: [JeannePathos] = 파토스 - 데지르 데트르(désir d'être) / Pathos - Désir d'être
   EN: When Meursault is defeated, the Sinners lose the Encounter\n\nCurrent Skill End: <color=#ff6000><mark color=#ff000040><b><u>At 100 [JeannePathos]</color></mark></b></u>, enter a new Phase\n- When entering a new Phase, remove all removable negative effects on self
   PL: Jeśli Meursault zginie, Grzesznicy przegrywają walkę\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy [JeannePathos] na sobie wynosi 100</color></mark></b></u>, po zakończeniu używanej umiejętności zmienia się faza\n- Przy zmianie fazy usuwa z siebie usuwalne negatywne efekty
92. [[a1c10p3] Pasywka wroga [152302] — tekst klimatyczny] 어지럽지? 하지만 절정은 이 다음이야.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152302].flavor
   limit: do 120 znaków
   EN: Feeling dizzy? But the climax comes next.
   PL: Kręci ci się w głowie? A punkt kulminacyjny dopiero przed nami.
93. [[a1c10p3] Pasywka wroga [152401] — nazwa] 랑페르 쎄 레조트르(L'enfer, c'est les autres)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152401].name
   limit: do 60 znaków
   EN: L'enfer, c'est les autres
   PL: L'enfer, c'est les autres
94. [[a1c10p3] Pasywka wroga [152401] — opis] 잔느의 체력이 10% 이하가 된다면...
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152401].desc
   limit: do 120 znaków
   EN: When Jeanne's HP drops to 10% or below...
   PL: Gdy HP Jeanne spadnie do 10% lub mniej…
95. [[a1c10p3] Pasywka wroga [152401] — tekst klimatyczny] 우리는 늘 타인의 시선에 못 박히는 지옥 속에서 살아가고 있어. 그러니… 네 감정을 모두 말해봐, 뫼르. 판단은 그다음에 내려도 되잖아?
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152401].flavor
   limit: do 240 znaków
   EN: We live in a hell where we're forever nailed beneath the gaze of others. So... tell me everything you're feeling, Meur. You can always decide what to make of it afterward, can't you?
   PL: Żyjemy w piekle, w którym cudze spojrzenia wciąż nas przybijają. Więc… opowiedz mi o wszystkich swoich uczuciach, Meur. Osądzić możesz je przecież później.
96. [[a1c10p3] Pasywka wroga [152402] — nazwa] 시선: 시지프 백화점
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152402].name
   limit: do 40 znaków
   EN: Gaze: Grand Magasin Sisyphe
   PL: Spojrzenie: Dom Towarowy Sisyphe
97. [[a1c10p3] Pasywka wroga [152402] — opis] 정신력이 45로 고정됨\n\n턴 시작 시 시지프 시스템 설계도 - 르루주와 시지프 시스템 설계도 - 르누아르가 각각 2명이 되도록 소환함\n\n페이즈 변경 후 2턴째 부터 설계도 1명을 재단사 잔느 사르트르 형태로 변경함\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, ‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’과의 합에서 뫼르소의 스킬이 승리했을 경우, 다음 턴 부터 해당 설계도가 매턴 [Vulnerable] 5 얻음\n\n재단사 잔느 사르트르 형태가 해제될 때마다, 다음 턴부터 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬을 장착함\n- 잔느의 스킬을 장착하는 설계도는 누적하여 1명씩 증가함\n\n설계도 사망 시, 아래 효과 적용\n- 잔느의 체력이 5% 감소함\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음\n- 다음 턴에 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬 대신 ‘권한: 시선’ 스킬을 장착함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152402].desc
   limit: do 1530 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable], [JeanneBlueprint]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [JeanneBlueprint] = 델레스망(délaissement) / Délaissement
   EN: This unit's SP is fixed at 45 \n\nTurn Start: Summon "Sisyphe System Blueprint - Le Rouge" and "Sisyphe System Blueprint - Le Noir" until there are 2 of each on the field\n\n2nd turn after Phase change: Convert 1 Blueprint unit into "Jeanne Sartre, the Sartorial Tailor" form\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the "At least on this stage, everything's set and fixed." Skill\n- If Meursault's Skill wins the Clash against "At least on this stage, everything's set and fixed.", the said Blueprint unit gains 5 [Vulnerable] every turn starting from the next turn\n\nEvery time "Jeanne Sartre, the Sartorial Tailor" state is disabled, 1 Blueprint unit equips Jeanne's "Rights: Ban" Skill next turn\n- The number of Blueprint units that equip Jeanne's Skills increases cumulatively by 1\n\nWhen a Blueprint unit is defeated,\n- Jeanne loses 5% HP\n- All other Blueprint units gain 1 [JeanneBlueprint]\n- 1 Blueprint unit equips Jeanne's "Rights: Gaze" Skill instead of "Rights: Ban" next turn
   PL: Poczytalność jest ustalona na 45\n\nNa początku tury przywołuje tyle, by było po 2 Plany Systemu Sisyphe - Le Rouge i Plany Systemu Sisyphe - Le Noir\n\nOd 2. tury po zmianie fazy zmienia 1 Plan w formę Krawcowej Jeanne Sartre\n- Najpierw zmieniany jest Plan bez efektu [Vulnerable]\n- Pomija Plan, który w poprzedniej turze był w stanie Krawcowej Jeanne Sartre\n- Jeśli jest przełamany, usuwa przełamanie\n\nW stanie Krawcowej Jeanne Sartre używa umiejętności ‘Przynajmniej na tej scenie wszystko jest ustalone.’\n- Jeśli umiejętność Meursaulta wygra starcie z ‘Przynajmniej na tej scenie wszystko jest ustalone.’, od następnej tury ten Plan co turę zyskuje: [Vulnerable] 5\n\nZa każdym razem, gdy forma Krawcowej Jeanne Sartre zostaje zdjęta, od następnej tury 1 z Planów wyposaża się w umiejętność Jeanne ‘Uprawnienia: Blokada’\n- Liczba Planów z umiejętnością Jeanne rośnie łącznie po 1\n\nPo śmierci Planu:\n- HP Jeanne maleje o 5%\n- Pozostałe Plany zyskują: [JeanneBlueprint] 1\n- W następnej turze 1 z Planów zamiast umiejętności Jeanne ‘Uprawnienia: Blokada’ wyposaża się w ‘Uprawnienia: Spojrzenie’
98. [[a1c10p3] Pasywka wroga [152402] — tekst klimatyczny] 잔느에게는 백화점이야말로 자신이 가장 편하게 인식할 수 있는 세계였어.\n\n중립적이어야 하는 르카키의 업무를 배정받았지만, 지금 보이는 것처럼… 사실 누구보다 화려하게 피어나서, 무대 위에서 정열적으로 뫼르, 너와 춤을 추고 싶었던 거야.\n\n하지만… 잔느는 수많은 시선과 눈치라는 사슬에 얽매여서, 화려하게 피어나지 못했어. 피어나고자 하는 마음조차 드러내지 못했지.\n\n나는 잔느의 구토감을 없애줄 수는 없지만… 내던져진 이 세상에서 누구의 눈치도 보지 않고 피어나도록, 나다울 수 있도록 도와줄 거야. 열중하는 동안, 잠시 어지러움을 잊을 수 있게 말이지.\n\n그리고 이건… 잔느뿐만 아니라, 도시의 모든 사람에게 필요한 일이야. 설령 거절하더라도, 반드시 주어져야 하는 기회라고 생각해.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152402].flavor
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To Jeanne, the department store was the world she could perceive most comfortably.\n\nShe was given the office chair of Le Kaki's Giant, a role that was supposed to remain neutral. But as you can see for yourself... She wanted to bloom in all those brilliant colors more than anybody else. She wanted to burn with passion, Meur, to stand on that stage and dance with you.\n\nIt's unfortunate that she couldn't let herself do so. There were too many gazes to mind, too many expectations to satisfy... until they wound themselves around her like chains. She couldn't blossom vibrantly as she wanted. Even the budding wish had to be hidden away.\n\nI can't make Jeanne's nausea disappear, but I can give her the chance to be herself, to bloom as herself without worrying about anyone's gaze in this world she was thrown into. Perhaps, if she's deep in that passion, she'll get to forget the nausea for a little while.\n\nAnd... I don't think Jeanne is the only one who needs that. Everyone in the City does. They might refuse, but I do believe that everyone deserves the same chance.
   PL: Dla Jeanne to właśnie dom towarowy był światem, który potrafiła postrzegać najswobodniej.\n\nPrzydzielono jej pracę w Le Kaki, gdzie trzeba być neutralną, ale jak widzisz teraz… tak naprawdę chciała rozkwitnąć wspanialej niż ktokolwiek i namiętnie tańczyć z tobą na scenie, Meur.\n\nAle… Jeanne, spętana łańcuchami niezliczonych spojrzeń i cudzych oczekiwań, nie potrafiła wspaniale rozkwitnąć. Nie zdobyła się nawet na to, by okazać, że chce rozkwitnąć.\n\nNie umiem odebrać Jeanne jej mdłości, ale… pomogę jej rozkwitnąć w tym świecie, w który została rzucona, nie oglądając się na nikogo, być sobą. Żeby zatracając się w czymś, mogła na chwilę zapomnieć o zawrotach głowy.\n\nA to… potrzebne jest nie tylko Jeanne, lecz wszystkim ludziom w Mieście. Uważam, że to szansa, którą trzeba im dać, nawet jeśli ją odrzucą.
99. [[a1c10p3] Pasywka wroga [152501] — nazwa] 의상 설계도
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152501].name
   limit: do 40 znaków
   EN: Outfit Ensemble Blueprint
   PL: Plan stroju
100. [[a1c10p3] Pasywka wroga [152501] — opis] 전투 중 <color=#ff6000><mark color=#ff000040><b><u>처음으로 피격</color></mark></b></u>받기 전, 자신의 타겟팅과 상관없이 <color=#ff6000><mark color=#ff000040><b><u>장착한 ‘백화점 설계도’를 사용함</color></mark></b></u> (턴당 1회)\n\n기본 스킬로 받는 피해량 -50%\n\n<color=#ff6000><mark color=#ff000040><b><u>E.G.O 스킬로 받는 피해량 +100%</color></mark></b></u>\n\n재단사 잔느 사르트르의 ‘포착’ 스킬 피격 시 사망함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152501].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: During the Encounter, <color=#ff6000><mark color=#ff000040><b><u>immediately before taking a hit for the first time</color></mark></b></u>, <color=#ff6000><mark color=#ff000040><b><u>use the equipped "Department Store Blueprint"</color></mark></b></u> regardless of how this unit's Skills are Chained (once per turn)\n\nTake -50% damage from Base Skills\n\n<color=#ff6000><mark color=#ff000040><b><u>Take +100% damage from E.G.O Skills</color></mark></b></u>\n\nThis unit is defeated when hit by the "Focusing" Skill of "Jeanne Sartre, the Sartorial Tailor"
   PL: Przed <color=#ff6000><mark color=#ff000040><b><u>pierwszym przyjęciem ciosu</color></mark></b></u> w walce, niezależnie od własnego celu, <color=#ff6000><mark color=#ff000040><b><u>używa posiadanego ‘Planu domu towarowego’</color></mark></b></u> (1 raz na turę)\n\nObrażenia otrzymywane od umiejętności podstawowych -50%\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia otrzymywane od umiejętności E.G.O +100%</color></mark></b></u>\n\nPo przyjęciu ciosu umiejętnością ‘Uchwycenie’ Krawcowej Jeanne Sartre ginie
101. [[a1c10p3] Pasywka wroga [152501] — tekst klimatyczny] 이것이 백화점의 설계도.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152501].flavor
   limit: do 120 znaków
   EN: This is the department store's blueprint.
   PL: Oto plan domu towarowego.
102. [[a1c10p3] Pasywka wroga [152502] — nazwa] 자아 설계도
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152502].name
   limit: do 40 znaków
   EN: Blueprint of the Self
   PL: Plan jaźni
103. [[a1c10p3] Pasywka wroga [152502] — opis] 수감자의 스킬로 사망 시 가장 수량이 적은 E.G.O 자원 속성의 자원을 1개씩, 총 5개 지급\n(가장 적은 자원이 2개 이상일 경우, 무작위로 지급)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152502].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When killed by a Sinner's Skill, give 1 E.G.O resource each from 5 of the E.G.O Affinities with the least amount of resources (if 2 or more least-owned Affinities share the resource quantity, it is distributed randomly)
   PL: Po śmierci od umiejętności Grzesznika daje po 1 zasobie E.G.O z typów o najmniejszej ilości, łącznie 5\n(jeśli najmniej jest co najmniej 2 typów, przyznaje losowo)
104. [[a1c10p3] Pasywka wroga [152502] — tekst klimatyczny] 설계되지 않은 설계.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152502].flavor
   limit: do 120 znaków
   EN: Undesigned design.
   PL: Projekt, którego nie zaprojektowano.
105. [[a1c10p3] Pasywka wroga [152601] — nazwa] 패턴: 시지프 백화점
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152601].name
   limit: do 50 znaków
   EN: Pattern: Grand Magasin Sisyphe
   PL: Wykrój: Dom Towarowy Sisyphe
106. [[a1c10p3] Pasywka wroga [152601] — opis] 동일한 대상과의 합 진행 시 10합 당, 자신의 합 위력 1 증가\n\n등장 후 1턴 뒤 부터, 설계도 중 1명이 <color=#ff6000><mark color=#ff000040><b><u>재단사 잔느 사르트르 상태로 변경됨</color></mark></b></u>\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, <color=#ff6000><mark color=#ff000040><b><u>‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬</color></mark></b></u>을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’와의 합에서 <color=#ff6000><mark color=#ff000040><b><u>뫼르소의 스킬이 승리</color></mark></b></u>했을 경우, 다음 턴 부터 해당 설계도가 <color=#ff6000><mark color=#ff000040><b><u>매턴 [Vulnerable] 5 얻음</color></mark></b></u>\n\n설계도 사망 시 아래 효과 적용\n- <color=#ff6000><mark color=#ff000040><b><u>잔느의 체력이 5% 감소함</color></mark></b></u>\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152601].desc
   limit: do 1060 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Vulnerable], [JeanneBlueprint]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [JeanneBlueprint] = 델레스망(délaissement) / Délaissement
   EN: When Clashing against the same target, Clash Power +1 for every 10 Clashes\n\nStarting from the turn after this unit enters the field, 1 Blueprint unit enters the <color=#ff6000><mark color=#ff000040><b><u>"Jeanne Sartre, the Sartorial Tailor" state</color></mark></b></u>\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the <color=#ff6000><mark color=#ff000040><b><u>"At least on this stage, everything's set and fixed." Skill</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>If Meursault's Skill wins the Clash</color></mark></b></u> against "At least on this stage, everything's set and fixed.", the said Blueprint unit <color=#ff6000><mark color=#ff000040><b><u>gains 5 [Vulnerable] every turn</color></mark></b></u> starting from the next turn\n\nWhen a Blueprint unit is defeated,\n- <color=#ff6000><mark color=#ff000040><b><u>Jeanne loses 5% HP</color></mark></b></u>\n- All other Blueprint units gain 1 [JeanneBlueprint]
   PL: W starciu z tym samym celem: za każde 10 starć siła starcia +1\n\nOd 1. tury po pojawieniu się 1 z Planów <color=#ff6000><mark color=#ff000040><b><u>przechodzi w stan Krawcowej Jeanne Sartre</color></mark></b></u>\n- Najpierw zmieniany jest Plan bez efektu [Vulnerable]\n- Pomija Plan, który w poprzedniej turze był w stanie Krawcowej Jeanne Sartre\n- Jeśli jest przełamany, usuwa przełamanie\n\nW stanie Krawcowej Jeanne Sartre używa <color=#ff6000><mark color=#ff000040><b><u>umiejętności ‘Przynajmniej na tej scenie wszystko jest ustalone.’</color></mark></b></u>\n- Jeśli w starciu z ‘Przynajmniej na tej scenie wszystko jest ustalone.’ <color=#ff6000><mark color=#ff000040><b><u>wygra umiejętność Meursaulta</color></mark></b></u>, od następnej tury ten Plan <color=#ff6000><mark color=#ff000040><b><u>co turę zyskuje: [Vulnerable] 5</color></mark></b></u>\n\nPo śmierci Planu:\n- <color=#ff6000><mark color=#ff000040><b><u>HP Jeanne maleje o 5%</color></mark></b></u>\n- Pozostałe Plany zyskują: [JeanneBlueprint] 1
107. [[a1c10p3] Pasywka wroga [152602] — nazwa] 대사작용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152602].name
   limit: do 50 znaków
   EN: Metabolic Action and Reaction
   PL: Przemiana materii
108. [[a1c10p3] Pasywka wroga [152602] — opis] 전투 중 누적으로 자신의 [ChargeRouge] 횟수를 10 소모할 때마다 [ChargeRouge] 위력 1 얻음\n\n자신의 스킬 효과로 체력이 감소할 때, 1 미만이 되지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152602].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: Gain 1 [ChargeRouge] Potency for every 10 cumulative [ChargeRouge] Count this unit consumes in this Encounter\n\nThis unit's Skill effects cannot drop this unit's HP below 1
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeRouge] zyskuje: moc efektu [ChargeRouge] 1\n\nPrzy utracie HP od własnych umiejętności HP nie spada poniżej 1
109. [[a1c10p3] Pasywka wroga [152602] — tekst klimatyczny] 섭취하고 충전하고 소모하고 다시 섭취한다. 단순한 반복은 갈망에 기인한다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152602].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Consume, replenish, deplete, then consume again.\nSimple repetitions are born of yearning.
   PL: Spożywa, ładuje, zużywa i znów spożywa. To proste powtarzanie rodzi się z pragnienia.
110. [[a1c10p3] Pasywka wroga [152701] — nazwa] 보존
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152701].name
   limit: do 40 znaków
   EN: Conservation
   PL: Zachowanie
111. [[a1c10p3] Pasywka wroga [152701] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를 10 소모할 때마다 [ChargeNoir] 위력 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152701].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeNoir] zyskuje: moc efektu [ChargeNoir] 1
112. [[a1c10p3] Pasywka wroga [152701] — tekst klimatyczny] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152701].flavor
   limit: do 160 znaków
   EN: Force is compressed, gathered, and fixed in place. Sometimes, it takes more force to prevent change than to cause it.
   PL: Skupić, zebrać siłę i unieruchomić. Czasem nie zmieniać wymaga większej siły niż zmieniać.
113. [[a1c10p3] Pasywka wroga [151701] — nazwa] 라 주이상스 오트르(la jouissance Autre)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151701].name
   limit: do 50 znaków
   EN: La Jouissance Autre
   PL: La Jouissance Autre
114. [[a1c10p3] Pasywka wroga [151701] — opis] 턴 종료 시 [ChargeRouge] 횟수가 감소하지 않음\n전투에서 [Laceration] 피해가 발동할 때마다 자신의 [ChargeRouge] 횟수 1 증가\n턴 시작 시 자신의 [ChargeRouge] 횟수 1당, 정신력 2 회복
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151701].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge], [Laceration]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: Turn End: Does not lose [ChargeRouge] Count\nGain +1 [ChargeRouge] Count every time [Laceration] damage is activated in an Encounter\nTurn Start: Heal 2 SP for every [ChargeRouge] Count on self
   PL: Licznik efektu [ChargeRouge] nie maleje na koniec tury\nZa każdym razem, gdy w walce aktywują się obrażenia od efektu [Laceration]: [ChargeRouge] na sobie: licznik +1\nNa początku tury odzyskuje 2 pkt Poczytalności za każdy punkt licznika efektu [ChargeRouge] na sobie
115. [[a1c10p3] Pasywka wroga [151701] — tekst klimatyczny] 온몸으로 느끼지만, 말로 담을 수 없는 고동, 본성. 그 모든 맥동의 총체.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151701].flavor
   limit: do 170 znaków
   EN: A throbbing felt through the whole body, yet beyond the reach of words—the totality of every pulsation born of one's very nature.
   PL: Tętnienie, natura, którą czuje się całym ciałem, lecz nie sposób ująć w słowa. Całość wszystkich tych pulsacji.
116. [[a1c10p3] Pasywka wroga [151701] — podsumowanie] 맥동 횟수 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151701].summary
   limit: do 120 znaków
   EN: Gain Pulsation Count
   PL: Rośnie licznik Pulsowania
117. [[a1c10p3] Pasywka wroga [151702] — nazwa] 렉스티미테(l'extimité)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151702].name
   limit: do 40 znaków
   EN: L'Extimité
   PL: L'Extimité
118. [[a1c10p3] Pasywka wroga [151702] — opis] 체력이 50% 감소된 채로 전투 시작\n스테이지 시작 시 모든 적에게 [BuffetScruple] 부여 (대기 인원 포함)\n\n스킬 사용 시 대상이 <color=#ff6000><mark=#ff000040><b><u>[BuffetScruple]을 보유</u></b></mark></color>했으면, 정신력 10 감소
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151702].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetScruple]
   znaczenie tagów: [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie
   EN: Start the Encounter with 50% missing HP\nEncounter Start: Apply [BuffetScruple] on all enemies (including Backup Units)\n\nOn Skill Use, <color=#ff6000><mark=#ff000040><b><u>if target has [BuffetScruple]</u></b></mark></color>, lose 10 SP
   PL: Rozpoczyna walkę z HP obniżonym o 50%\nNa początku etapu nakłada na wszystkich wrogów: [BuffetScruple] (wliczając oczekujących)\n\nJeśli przy użyciu umiejętności cel <color=#ff6000><mark=#ff000040><b><u>ma efekt [BuffetScruple]</u></b></mark></color>, traci 10 pkt Poczytalności
119. [[a1c10p3] Pasywka wroga [151702] — tekst klimatyczny] …당신들은 나의 몸 가장 바깥에 있으면서도, 나의 가장 안쪽에 자리 잡고 있어.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151702].flavor
   limit: do 150 znaków
   EN: ... You're there at the very edge of my body, and yet somehow, you are also rooted in the deepest part of me.
   PL: …Jesteście na samym zewnątrz mojego ciała, a zarazem zajmujecie miejsce w najgłębszym moim wnętrzu.
120. [[a1c10p3] Pasywka wroga [151702] — podsumowanie] 정신력 감소
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151702].summary
   limit: do 120 znaków
   EN: Lose SP
   PL: Spadek Poczytalności
121. [[a1c10p3] Pasywka wroga [151703] — nazwa] 르 무아(le moi)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151703].name
   limit: do 40 znaków
   EN: Le Moi
   PL: Le Moi
122. [[a1c10p3] Pasywka wroga [151703] — opis] [BuffetScruple]을 가진 수감자가 특정 스킬과 합 승리 시\n<color=#ff6000><mark=#ff000040><b><u>붉은 신이 [BuffetDream] 1 얻음</u></b></mark></color>\n[BuffetDream]이 5가 되면 패턴이 변경되며, 변경된 패턴의 스킬과 합 승리 시 전투 승리\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 50까지 누적되고 횟수는 최대 15까지 누적됨\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -50%\n패닉 변경 불가\n턴 종료 시 패닉 상태라면 정신력이 0이 됨
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151703].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetScruple], [BuffetDream], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: When the Sinner who has [BuffetScruple] wins a Clash against a certain Skill, <color=#ff6000><mark=#ff000040><b><u>The Crimson God gains 1 [BuffetDream]</u></b></mark></color>\nWhen The Crimson God reaches 5 [BuffetDream] Stacks, it gains a new pattern; winning the Clash against the Skill in that new pattern will win the Encounter\n\nRaise max Potency and Count cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] to 50 and 15, respectively\n\nTake -50% HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n- Fixed Panic\n- Turn End: If this unit is in Panic, SP becomes 0
   PL: Gdy Grzesznik z efektem [BuffetScruple] wygra starcie z określoną umiejętnością,\n<color=#ff6000><mark=#ff000040><b><u>Szkarłatny Bóg zyskuje: [BuffetDream] 1</u></b></mark></color>\nGdy [BuffetDream] wyniesie 5, zmienia się schemat, a wygrane starcie z umiejętnością zmienionego schematu oznacza wygraną walkę\n\nMoc efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] kumuluje się do 50, a licznik do 15\nObrażenia HP i Poczytalności otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\nStała panika\nJeśli na koniec tury trwa panika, Poczytalność wynosi 0
123. [[a1c10p3] Pasywka wroga [151703] — tekst klimatyczny] 나. 물속에 비친 나의 모습을 봤어. 난 완전한 몸을 지녔어…
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151703].flavor
   limit: do 120 znaków
   EN: I saw my reflection in the water. My body, it's been... completed...
   PL: Ja. Zobaczyłam swoje odbicie w wodzie. Mam pełne ciało…
124. [[a1c10p3] Pasywka wroga [151704] — nazwa] 푸부아르 드 라 비(Pouvoirs de la vie)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151704].name
   limit: do 50 znaków
   EN: Pouvoirs de la vie
   PL: Pouvoirs de la vie
125. [[a1c10p3] Pasywka wroga [151704] — opis] 아군이 피해로 인한 흐트러짐 상태가 되면,\n<color=#ff6000><mark=#ff000040><b><u>대상 아군의 흐트러짐을 해제하고 원호 공격</u></b></mark></color>을 시키는 '르 망카에트르' 사용 (턴당 1회)\n\n아군이 사망하면, 다음 턴 시작 시 [BuffetRevival] 3을 보유한 붉은 신의 뜯긴 살점 소환
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151704].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetRevival]
   znaczenie tagów: [BuffetRevival] = 붉은 신의 목소리 / Voice of the Crimson God
   EN: If an ally becomes Staggered due to damage, <color=#ff6000><mark=#ff000040><b><u>un-Stagger the ally, then use the "Le Manque-à-être" Skill that activates the said ally's <noparse>Assist Attack</noparse></u></b></mark></color> (once per turn)\n\nIf an ally is defeated, summon a Ripped Flesh of the Crimson God that has 3 [BuffetRevival] at the next Turn Start
   PL: Gdy sojusznik zostanie przełamany od obrażeń,\n<color=#ff6000><mark=#ff000040><b><u>usuwa jego przełamanie i każe mu wykonać Atak Wspierający</u></b></mark></color>, używając ‘Le Manque-à-être’ (1 raz na turę)\n\nPo śmierci sojusznika na początku następnej tury przywołuje Wyrwane Ciało Szkarłatnego Boga z efektem [BuffetRevival] 3
126. [[a1c10p3] Pasywka wroga [151704] — tekst klimatyczny] 태어나게 하는 폭력성. 르루주의 신은 탄생의 권능을 가진다.\n\n죽으면 의식은 어디로 가는가? 태어나기 전, 의식은 어디에서 오는가?\n\n그곳으로 내보내고, 끄집어내는 것은 모두 동일한 폭력적인 권능이다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151704].flavor
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The violence by which things are brought into being. The God of the Rouges possesses the authority of birth.\n\nWhere does consciousness go when we die? And before we are born, from where does it emerge?\n\nTo send it back to that place, or to tear it forth from there... both are workings of the same violent power.
   PL: Gwałtowność, która daje narodziny. Bóg Le Rouge włada potęgą rodzenia.\n\nDokąd idzie świadomość po śmierci? Skąd przychodzi świadomość przed narodzinami?\n\nWypychanie tam i wyrywanie stamtąd to jedna i ta sama gwałtowna potęga.
127. [[a1c10p3] Pasywka wroga [151705] — nazwa] 라 주이상스 팔리크(la jouissance phallique)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151705].name
   limit: do 50 znaków
   EN: La Jouissance phallique
   PL: La Jouissance phallique
128. [[a1c10p3] Pasywka wroga [151705] — opis] 턴 시작 시 [BuffetRouge] 상태가 아닐 때,\n자신의 [ChargeRouge] 횟수가 15 이상이면,\n[ChargeRouge] 횟수를 모두 소모하여 [BuffetRouge]를 최대로 얻음.\n소모한 [ChargeRouge] 횟수 1당 정신력 2 회복\n\n스킬 사용 시 [BuffetRouge] 상태가 아니고,\n자신의 [ChargeRouge] 횟수가 10 이상이면,\n[ChargeRouge] 횟수를 10 소모하여 코인 위력 +1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151705].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BuffetRouge], [ChargeRouge]
   znaczenie tagów: [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]; [ChargeRouge] = 맥동 / Pulsation
   EN: Turn Start: If this unit does not have [BuffetRouge] and is at 15+ [ChargeRouge] Count, consume all [ChargeRouge] Count and gain up to max [BuffetRouge] Stack; then, heal 2 SP for every [ChargeRouge] Count consumed\n\nOn Skill Use, if this unit does not have [BuffetRouge] and is at 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1
   PL: Jeśli na początku tury nie jest w stanie [BuffetRouge],\na licznik efektu [ChargeRouge] na sobie wynosi co najmniej 15,\nzużywa cały licznik efektu [ChargeRouge] i zyskuje maksimum efektu [BuffetRouge].\nOdzyskuje 2 pkt Poczytalności za każdy zużyty punkt licznika efektu [ChargeRouge]\n\nJeśli przy użyciu umiejętności nie jest w stanie [BuffetRouge],\na licznik efektu [ChargeRouge] na sobie wynosi co najmniej 10,\nzużywa 10 licznika efektu [ChargeRouge]: moc monety +1
129. [[a1c10p3] Pasywka wroga [151705] — tekst klimatyczny] 생의 향락을 누리는 것에 조건이 붙는다. 조건이 붙는 이상, 육체적 쾌락은 한계와 끝을 지니고, 필연적으로 실패한다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151705].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are conditions to tasting the pleasures of life, and as it is with all things conditional, this carnal pleasure is fated to fail.\n\nThe stipulated limits and end have deemed it so.
   PL: Na czerpanie rozkoszy z życia nałożone są warunki. A skoro są warunki, cielesna przyjemność ma granice i koniec, i z konieczności zawodzi.
130. [[a1c10p3] Pasywka wroga [151705] — podsumowanie] 맥동 횟수를 소모하여, 코인 위력 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151705].summary
   limit: do 120 znaków
   EN: Consume Pulsation Count to gain Coin Power
   PL: Zużywa licznik Pulsowania, by zwiększyć moc monety
131. [[a1c10p3] Pasywka wroga [151706] — nazwa] 라 무아송(la moisson)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151706].name
   limit: do 40 znaków
   EN: La Moisson
   PL: La Moisson
132. [[a1c10p3] Pasywka wroga [151706] — opis] 공격 종료 시 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[BoneNail]가 5 이상</u></b></mark></color>이면,\n공격한 메인 타겟에게 <color=#ff6000><mark=#ff000040><b><u>'강력한 스킬'</u></b></mark></color> 사용 (턴당 1회)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151706].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BoneNail]
   znaczenie tagów: [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: Attack End: If the main target has <color=#ff6000><mark=#ff000040><b><u>5+ [BoneNail]</u></b></mark></color>, use <color=#ff6000><mark=#ff000040><b><u>a powerful Skill</u></b></mark></color> against the main target this unit attacked (once per turn)
   PL: Jeśli po ataku <color=#ff6000><mark=#ff000040><b><u>[BoneNail] głównego celu wynosi co najmniej 5</u></b></mark></color>,\nużywa na nim <color=#ff6000><mark=#ff000040><b><u>‘potężnej umiejętności’</u></b></mark></color> (1 raz na turę)
133. [[a1c10p3] Pasywka wroga [151706] — tekst klimatyczny] 밀어내어진 부속기관은 타인에게 박혀, 경계 밖에서 계속 나를 부른다.\n\n태어난 곳으로 되돌아가고 싶은 충동은 죽음의 충동인가, 혹은 삶의 충동인가.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151706].flavor
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The jutting appendage is thrust into another, calling me from beyond the periphery.\n\nIs this compulsion to return to my birthplace an impulse for death, or impulse for life?
   PL: Wypchnięte na zewnątrz przydatki tkwią w innych i spoza granic wciąż mnie wołają.\n\nCzy pragnienie powrotu tam, skąd się narodziłam, to popęd śmierci, czy popęd życia?
134. [[a1c10p3] Pasywka wroga [151707] — nazwa] 르 브주앵(le besoin)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151707].name
   limit: do 40 znaków
   EN: Le Besoin
   PL: Le Besoin
135. [[a1c10p3] Pasywka wroga [151707] — opis] [ChargeRouge] 횟수를 누적해서 10 소모할 때마다 맥동 위력 1 증가\n\n자신의 [ChargeRouge] 위력에 따라, 다음 효과를 전부 얻음\n- 1 : 자신보다 느린 대상에게 가하는 피해량 +([ChargeRouge] 위력 x 20)%\n- 2 : 스킬의 최종 위력 +1\n- 3 : 스킬로 부여하는 [Laceration] 위력 부여량 +1\n- 4 : 스킬의 코인 위력 +1\n- 5 : 자신의 [BuffetRouge]가 감소하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151707].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge], [Laceration], [BuffetRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]
   EN: Gain 1 Pulsation Potency for every 10 cumulative [ChargeRouge] Count this unit consumes in this Encounter\n\nGain all of the following effects based on [ChargeRouge] Potency on self:\n- 1+: Deal +([ChargeRouge] Potency x 20)% damage if this unit's Speed is faster than the target's\n- 2+: Skill Final Power +1\n- 3+: Skills inflict +1 more [Laceration] Potency\n- 4+: Skill Coin Power +1\n- 5+: Do not lose [BuffetRouge] Stack on self
   PL: Za każde łącznie 10 zużytego licznika efektu [ChargeRouge] moc Pulsowania rośnie o 1\n\nZależnie od mocy efektu [ChargeRouge] na sobie zyskuje wszystkie efekty:\n- 1 : obrażenia zadawane wolniejszym celom +(moc efektu [ChargeRouge] x 20)%\n- 2 : moc końcowa umiejętności +1\n- 3 : moc efektu [Laceration] nakładanego umiejętnościami +1\n- 4 : moc monety umiejętności +1\n- 5 : [BuffetRouge] na sobie nie maleje
136. [[a1c10p3] Pasywka wroga [151707] — tekst klimatyczny] 살아있기 때문에. 태어나 버렸기 때문에.\n저주와도 같이 찾아오는 육체적인, 필연적인, 그렇기에 운명적인 욕망.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151707].flavor
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The destined and inevitable desire of those who live, those who are birthed.\nA curselike need, its inescapability threaded by fate.
   PL: Bo się żyje. Bo się narodziło.\nPragnienie cielesne, nieuchronne, a więc przeznaczone, które nawiedza jak klątwa.
137. [[a1c10p3] Pasywka wroga [151707] — podsumowanie] 맥동 위력에 따라 스킬 강화
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151707].summary
   limit: do 120 znaków
   EN: Enhance Skills based on Pulsation Potency
   PL: Wzmacnia umiejętności zależnie od mocy Pulsowania
138. [[a1c10p3] Pasywka wroga [151708] — nazwa] 답을 주어야 할 때
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151708].name
   limit: do 40 znaków
   EN: Time to Answer
   PL: Czas dać odpowiedź
139. [[a1c10p3] Pasywka wroga [151708] — opis] 다음 조건 중 1개를 만족하면 패턴이 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 3 보유</u></b></mark></color>\n- 현재 체력이 최대 체력의 25% 미만으로 내려감
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151708].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetDream]
   znaczenie tagów: [BuffetDream] = 뿌이의 기억 / Pwie's Memories
   EN: If any of the following conditions are met, change the pattern:\n- <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] is at 3 Stacks</u></b></mark></color>\n- Current HP falls below 25% of max HP
   PL: Po spełnieniu 1 z warunków zmienia się schemat:\n- <color=#ff6000><mark=#ff000040><b><u>Ma [BuffetDream] 3</u></b></mark></color>\n- Obecne HP spada poniżej 25% maks. HP
140. [[a1c10p3] Pasywka wroga [151708] — tekst klimatyczny] 내게 알려줘… 데려가 줘…
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151708].flavor
   limit: do 120 znaków
   EN: Keep teaching me things... I wanna go with you...
   PL: Powiedz mi… zabierz mnie…
141. [[a1c10p3] Pasywka wroga [152101] — nazwa] 비울수록 채워지리라
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152101].name
   limit: do 40 znaków
   EN: Emptiness Begets Satiation
   PL: Co opróżnione, zostanie napełnione
142. [[a1c10p3] Pasywka wroga [152101] — opis] 전투 중 누적으로 자신의 [ChargeRouge] 횟수를 10 소모할 때마다 [ChargeRouge] 위력 1 얻음\n스킬 사용 시 [ChargeRouge] 위력 3 이상이면, 코인 위력 +1\n\n잃은 체력 20%당, 공격 레벨 1 증가(최대 3), 가하는 피해량 +20%(최대 60%)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152101].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: Gain 1 [ChargeRouge] Potency for every 10 cumulative [ChargeRouge] Count this unit consumes in this Encounter\n\nOn Skill Use, at 3+ [ChargeRouge] Potency, Coin Power +1\n\nGain 1 Offense Level (max 3) and deal +20% damage (max 60%) for every 20% missing HP
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeRouge] zyskuje: moc efektu [ChargeRouge] 1\nJeśli przy użyciu umiejętności moc efektu [ChargeRouge] wynosi co najmniej 3: moc monety +1\n\nZa każde 20% utraconego HP poziom ataku +1 (maks. 3), zadawane obrażenia +20% (maks. 60%)
143. [[a1c10p3] Pasywka wroga [152101] — podsumowanie] 코인 위력 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152101].summary
   limit: do 120 znaków
   EN: Gain Coin Power
   PL: Wzrost mocy monety
144. [[a1c10p3] Pasywka wroga [152102] — nazwa] 느린 목을 노리는 낫
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152102].name
   limit: do 40 znaków
   EN: The Sickle Seeks the Slow
   PL: Sierp szuka powolnych szyj
145. [[a1c10p3] Pasywka wroga [152102] — opis] 자신보다 속도가 느린 대상을 우선으로 지정\n스킬 사용 시 대상보다 속도가 빠르면, 대상과 자신의 속도 차이만큼 공격 레벨 증가\n턴 시작 시 자신의 [ChargeRouge] 위력이 3 이상이면, 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152102].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: Prioritize targets with slower Speed than self\n\nOn Skill Use, if this unit's Speed is faster than the target's gain Offense Level equal to the Speed difference\n\nTurn Start: At 3+ [ChargeRouge] Potency, use a powerful Skill
   PL: W pierwszej kolejności atakuje cele wolniejsze od siebie\nJeśli przy użyciu umiejętności jest szybsza od celu, poziom ataku rośnie o różnicę szybkości między nimi\nJeśli na początku tury moc efektu [ChargeRouge] na sobie wynosi co najmniej 3, używa potężnej umiejętności
146. [[a1c10p3] Pasywka wroga [152102] — tekst klimatyczny] 맥동하는 포식자는 느린 목을 노리고, 그 차이만큼 치명적인 피해를 가한다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152102].flavor
   limit: do 180 znaków
   EN: Pulsating predators pursue the slow prey, seeking to sink their fangs into the neck. Their fatality is determined by the speed differential.
   PL: Pulsujący drapieżca celuje w powolne karki i tym dotkliwiej rani, im większa różnica.
147. [[a1c10p3] Pasywka wroga [152103] — nazwa] 그분 곁에서 식지 않는 맥동
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152103].name
   limit: do 70 znaków
   EN: Persistent Pulsation Beside The Cherished One
   PL: Niestygnący puls u Jego boku
148. [[a1c10p3] Pasywka wroga [152103] — opis] 전장에 붉은 신이 있으면, 턴 종료 시 자신의 [ChargeRouge] 횟수가 감소하지 않음\n\n피격으로 인해 흐트러짐 상태가 되었을 때, 붉은 신의 스킬로 흐트러짐 상태에서 해제되면, 자신을 공격했던 대상에게 스킬'이 낫으로 답하나이다!'로 일방공격
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152103].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: When The Crimson God is on the field, this unit does not lose [ChargeRouge] Count at Turn End\n\nWhen Staggered due to getting hit: When this unit recovers from Stagger due to The Crimson God's Skill, use "With sickles mine I answer your calling!" as Unopposed Attack against the attacker
   PL: Jeśli na polu walki jest Szkarłatny Bóg, licznik efektu [ChargeRouge] na sobie nie maleje na koniec tury\n\nGdy po przyjęciu ciosu zostanie przełamana, a umiejętność Szkarłatnego Boga usunie przełamanie, atakuje jednostronnie tego, kto ją zaatakował, umiejętnością ‘Tym sierpem odpowiadam!’
149. [[a1c10p3] Pasywka wroga [152103] — tekst klimatyczny] 숨이, 박동이 멈추지 않는다. 멈추고 싶다 해도, 멈추지 않는다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152103].flavor
   limit: do 120 znaków
   EN: Against their wishes, neither breathing nor the thumping pulse in their hearts would stop.
   PL: Oddech i tętno nie ustają. Choćby chciały ustać, nie ustaną.
150. [[a1c10p3] Pasywka wroga [152104] — nazwa] 삶의 흔적
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152104].name
   limit: do 40 znaków
   EN: Traces of Life
   PL: Ślady życia
151. [[a1c10p3] Pasywka wroga [152104] — opis] 사망 시 적 진영에 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 2개 지급
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152104].desc
   limit: do 120 znaków
   EN: Upon death, grant 2 E.G.O Resource of a random Affinity among least-owned Affinities
   PL: Po śmierci daje po stronie wroga 2 zasoby E.G.O losowego typu spośród tych o najmniejszej ilości
152. [[a1c10p3] Pasywka wroga [152104] — tekst klimatyczny] 누군가 살아가는, 살아갔던 흔적.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152104].flavor
   limit: do 120 znaków
   EN: Traces left behind by those who live, those who lived.
   PL: Ślad po kimś, kto żyje, kto żył.
153. [[a1c10p3] Pasywka wroga [152105] — nazwa] 살에 내리는 은총
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152105].name
   limit: do 40 znaków
   EN: Blessings Upon the Flesh
   PL: Łaska spływająca na ciało
154. [[a1c10p3] Pasywka wroga [152105] — opis] <color=#ff6000><mark=#ff000040><b><u>[BuffetRouge]가 있으면</u></b></mark></color> 다음 효과 발동\n- 스킬로 받는 피해량 -50%\n- 턴 시작 시 정신력이 최대치로 증가, [ChargeRouge] 1 얻음. 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152105].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetRouge], [ChargeRouge]
   znaczenie tagów: [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]; [ChargeRouge] = 맥동 / Pulsation
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [BuffetRouge]</u></b></mark></color>, apply the following effects:\n- Take -50% damage from Skills\n- Turn Start: Heal SP to max and gain 1 [ChargeRouge]; gain +5 [ChargeRouge] Count
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli ma efekt [BuffetRouge]</u></b></mark></color>, działa co następuje:\n- Obrażenia otrzymywane od umiejętności -50%\n- Na początku tury Poczytalność rośnie do maksimum, zyskuje: [ChargeRouge] 1. [ChargeRouge] na sobie: licznik +5
155. [[a1c10p3] Pasywka wroga [152105] — tekst klimatyczny] 온몸으로 그 권능을 받아낸다.
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152105].flavor
   limit: do 120 znaków
   EN: To receive that divinity whole with one's body.
   PL: Całym ciałem przyjmuje tę potęgę.
156. [[a1c10p3] Pasywka wroga [151801] — nazwa] 다시 살아지는 육체
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151801].name
   limit: do 40 znaków
   EN: Body Forced to Live Again
   PL: Ciało zmuszone, by znów żyć
157. [[a1c10p3] Pasywka wroga [151801] — opis] [BuffetRevival] 소멸 시 본래의 모습(르루주 고위 스태프)으로 돌아가며, 붉은 신의 뜯긴 살점 상태에서 남아있던 체력 10 당, 정신력 5 회복. [ChargeRouge] 횟수 2 얻음\n- 얻은 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 모두 소모하고 소모한 수치 5당, 다음 턴에 [BuffetRouge] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151801].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [BuffetRevival], [ChargeRouge], [BuffetRouge]
   znaczenie tagów: [BuffetRevival] = 붉은 신의 목소리 / Voice of the Crimson God; [ChargeRouge] = 맥동 / Pulsation; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]
   EN: When [BuffetRevival] expires, return to Le Rouge Senior Staff form; heal 5 SP for every 10 HP that remained while this unit was in Ripped Flesh of the Crimson God form; gain +2 [ChargeRouge] Count\n- If this unit gained 10+ [ChargeRouge] Count, consume all [ChargeRouge] Count; then, gain 1 [BuffetRouge] next turn for every 5 Stacks consumed
   PL: Gdy [BuffetRevival] zanika, wraca do pierwotnej postaci (Starszy personel Le Rouge) i odzyskuje 5 pkt Poczytalności za każde 10 pkt HP, które zostało w postaci Wyrwanego Ciała Szkarłatnego Boga. Zyskuje: [ChargeRouge] (licznik +2)\n- Jeśli zyskany licznik efektu [ChargeRouge] wynosi co najmniej 10, zużywa cały licznik i za każde 5 zużytego zyskuje na następną turę: [BuffetRouge] 1
158. [[a1c10p3] Pasywka wroga [151802] — nazwa] 땅에 눌어붙은 살점
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151802].name
   limit: do 40 znaków
   EN: Flesh Gummed to the Ground
   PL: Ochłapy przywarte do ziemi
159. [[a1c10p3] Pasywka wroga [151802] — opis] 수감자들이 타겟으로 지정할 수 없음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151802].desc
   limit: do 120 znaków
   EN: Sinners cannot target this unit
   PL: Grzesznicy nie mogą obrać tej jednostki za cel
160. [[a1c10p3] Pasywka wroga [151709] — nazwa] 밀어내지도, 쥐어내지도 못한 손
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151709].name
   limit: do 70 znaków
   EN: The hand they could neither push away nor hold
   PL: Ręka, której nie mogli ani odepchnąć, ani pochwycić
161. [[a1c10p3] Pasywka wroga [151709] — opis] 턴 시작 시 전장의 르루주 고위 스태프 1명당, [Protection] 2 얻음\n- 르루주 고위 스태프가 사망할 때마다 [Protection] 2 감소\n\n<color=#ff6000><mark=#ff000040><b><u>르루주 고위 스태프가 모두 사망한 상태</u></b></mark></color>이면, 다음 효과 적용\n- [Vulnerable] 2 얻음\n- 스킬 사용 시 대상이 <color=#ff6000><mark=#ff000040><b><u>[BuffetScruple]을 보유했으면, 코인 위력 -1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151709].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection], [Vulnerable], [BuffetScruple]
   znaczenie tagów: [Protection] = 보호 / Protection; [Vulnerable] = 취약 / Fragile; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie
   EN: Turn Start: Gain 2 [Protection] for every Le Rouge Senior Staff on the field\n- Lose 2 [Protection] every time a Le Rouge Senior Staff is defeated\n\n<color=#ff6000><mark=#ff000040><b><u>If all Le Rouge Senior Staff are defeated</u></b></mark></color>, apply the following effects:\n- Gain 2 [Vulnerable]\n- On Skill Use, <color=#ff6000><mark=#ff000040><b><u>if target has [BuffetScruple], Coin Power -1</u></b></mark></color>
   PL: Na początku tury za każdy Starszy personel Le Rouge na polu walki zyskuje: [Protection] 2\n- Po każdej śmierci Starszego personelu Le Rouge: [Protection] -2\n\nGdy <color=#ff6000><mark=#ff000040><b><u>cały Starszy personel Le Rouge zginie</u></b></mark></color>:\n- Zyskuje: [Vulnerable] 2\n- Jeśli przy użyciu umiejętności cel <color=#ff6000><mark=#ff000040><b><u>ma efekt [BuffetScruple]: moc monety -1</u></b></mark></color>
162. [[a1c10p3] Pasywka wroga [151709] — tekst klimatyczny] 손… 아직 잡아줄 거야…?
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151709].flavor
   limit: do 120 znaków
   EN: Will you still... hold my hand?
   PL: Potrzymasz mnie jeszcze… za rękę…?
163. [[a1c10p3] Pasywka wroga [151709] — podsumowanie] 코인 위력 감소
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151709].summary
   limit: do 120 znaków
   EN: Lose Coin Power
   PL: Spadek mocy monety

## [a1c5p1] Wróg / część: Enemies-a1c5p1
- plik gry: `Enemies-a1c5p1.json`

164. [[a1c5p1] Wróg / część [90083] — nazwa] 구멍 손바닥 고래 인어
   źródło: Enemies-a1c5p1.json :: dataList[id=90083].name
   limit: do 50 znaków
   EN: Whale of the Porous Hand Mermaid
   PL: Syrena Wieloryba Dziurawej Dłoni
165. [[a1c5p1] Wróg / część [90083] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=90083].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
166. [[a1c5p1] Wróg / część [90084] — nazwa] 쌍갈고리 해적단 콧수염 조직원
   źródło: Enemies-a1c5p1.json :: dataList[id=90084].name
   limit: do 50 znaków
   EN: Moustachioed Twinhooks Pirate
   PL: Wąsaty Pirat Dwóch Haków
167. [[a1c5p1] Wróg / część [90084] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=90084].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [[a1c5p1] Wróg / część [90085] — nazwa] 쌍갈고리 해적단 반다나 조직원
   źródło: Enemies-a1c5p1.json :: dataList[id=90085].name
   limit: do 50 znaków
   EN: Bandana-wearing Twinhooks Pirate
   PL: Pirat Dwóch Haków w Bandanie
169. [[a1c5p1] Wróg / część [90085] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=90085].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [[a1c5p1] Wróg / część [90086] — nazwa] 쌍갈고리 해적단 날렵한 조직원
   źródło: Enemies-a1c5p1.json :: dataList[id=90086].name
   limit: do 40 znaków
   EN: Agile Twinhooks Pirate
   PL: Zwinny Pirat Dwóch Haków
171. [[a1c5p1] Wróg / część [90086] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=90086].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [[a1c5p1] Wróg / część [90087] — nazwa] 쌍갈고리 해적단 든든한 조직원
   źródło: Enemies-a1c5p1.json :: dataList[id=90087].name
   limit: do 40 znaków
   EN: Tough Twinhooks Pirate
   PL: Krzepki Pirat Dwóch Haków
173. [[a1c5p1] Wróg / część [90087] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=90087].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [[a1c5p1] Wróg / część [91011] — nazwa] 구멍 손바닥 고래 병정 인어
   źródło: Enemies-a1c5p1.json :: dataList[id=91011].name
   limit: do 60 znaków
   EN: Whale of the Porous Hand Soldier Mermaid
   PL: Syrena-Żołnierz Wieloryba Dziurawej Dłoni
175. [[a1c5p1] Wróg / część [91011] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=91011].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [[a1c5p1] Wróg / część [91012] — nazwa] 쌍갈고리 해적단 부선장 스미
   źródło: Enemies-a1c5p1.json :: dataList[id=91012].name
   limit: do 50 znaków
   EN: Twinhook Pirates First Mate Smee
   PL: Zastępca kapitana Piratów Dwóch Haków Smee
177. [[a1c5p1] Wróg / część [91012] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=91012].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [[a1c5p1] Wróg / część [97401] — nazwa] 두려워하는 K사 검문소 요원
   źródło: Enemies-a1c5p1.json :: dataList[id=97401].name
   limit: do 60 znaków
   EN: Terrified K Corp. Checkpoint Security
   PL: Przerażony ochroniarz punktu kontrolnego K Corp.
179. [[a1c5p1] Wróg / część [97401] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97401].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [[a1c5p1] Wróg / część [97402] — nazwa] 굳어있는 K사 검문소 요원
   źródło: Enemies-a1c5p1.json :: dataList[id=97402].name
   limit: do 60 znaków
   EN: Stiffened K Corp. Checkpoint Security
   PL: Skamieniały ochroniarz punktu kontrolnego K Corp.
181. [[a1c5p1] Wróg / część [97402] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97402].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [[a1c5p1] Wróg / część [97403] — nazwa] 위협받는 K사 1등급 직원
   źródło: Enemies-a1c5p1.json :: dataList[id=97403].name
   limit: do 50 znaków
   EN: Threatened K Corp. Class 1 Staff
   PL: Zastraszony pracownik 1. klasy K Corp.
183. [[a1c5p1] Wróg / część [97403] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97403].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [[a1c5p1] Wróg / część [97404] — nazwa] 불안한 K사 1등급 직원
   źródło: Enemies-a1c5p1.json :: dataList[id=97404].name
   limit: do 50 znaków
   EN: Unnerved K Corp. Class 1 Staff
   PL: Zaniepokojony pracownik 1. klasy K Corp.
185. [[a1c5p1] Wróg / część [97404] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97404].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [[a1c5p1] Wróg / część [97405] — nazwa] 해킹된 K사 재생 드론
   źródło: Enemies-a1c5p1.json :: dataList[id=97405].name
   limit: do 40 znaków
   EN: Hacked K Corp. Regen Drone
   PL: Zhakowany dron regeneracyjny K Corp.
187. [[a1c5p1] Wróg / część [97405] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97405].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [[a1c5p1] Wróg / część [97406] — nazwa] 되살아난 K사 검문소 요원
   źródło: Enemies-a1c5p1.json :: dataList[id=97406].name
   limit: do 40 znaków
   EN: Revived K Corp. Security
   PL: Wskrzeszony ochroniarz K Corp.
189. [[a1c5p1] Wróg / część [97406] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97406].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [[a1c5p1] Wróg / część [97407] — nazwa] 되살아난 K사 검문소 요원
   źródło: Enemies-a1c5p1.json :: dataList[id=97407].name
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [[a1c5p1] Wróg / część [97407] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97407].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [[a1c5p1] Wróg / część [97408] — nazwa] 되살아난 K사 1등급 직원
   źródło: Enemies-a1c5p1.json :: dataList[id=97408].name
   limit: do 50 znaków
   EN: Revived K Corp. Class 1 Staff
   PL: Wskrzeszony pracownik 1. klasy K Corp.
193. [[a1c5p1] Wróg / część [97408] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97408].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [[a1c5p1] Wróg / część [97409] — nazwa] 되살아난 K사 1등급 직원
   źródło: Enemies-a1c5p1.json :: dataList[id=97409].name
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [[a1c5p1] Wróg / część [97409] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97409].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [[a1c5p1] Wróg / część [97410] — nazwa] 되살아난 K사 3등급 직원 - 강화
   źródło: Enemies-a1c5p1.json :: dataList[id=97410].name
   limit: do 60 znaków
   EN: Revived K Corp. Class 3 Empowered Staff
   PL: Wskrzeszony wzmocniony pracownik 3. klasy K Corp.
197. [[a1c5p1] Wróg / część [97410] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=97410].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [[a1c5p1] Wróg / część [8741] — nazwa] 누구도 울지 않도록
   źródło: Enemies-a1c5p1.json :: dataList[id=8741].name
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
199. [[a1c5p1] Wróg / część [8741] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8741].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [[a1c5p1] Wróg / część [874101] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874101].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
201. [[a1c5p1] Wróg / część [874101] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874101].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
202. [[a1c5p1] Wróg / część [874102] — nazwa] 오른팔
   źródło: Enemies-a1c5p1.json :: dataList[id=874102].name
   limit: do 40 znaków
   EN: Right Arm
   PL: Prawe ramię
203. [[a1c5p1] Wróg / część [874102] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874102].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [[a1c5p1] Wróg / część [8742] — nazwa] 떠돌이 여우
   źródło: Enemies-a1c5p1.json :: dataList[id=8742].name
   limit: do 40 znaków
   EN: Drifting Fox
   PL: Włóczęga Lis
205. [[a1c5p1] Wróg / część [8742] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8742].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [[a1c5p1] Wróg / część [874201] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874201].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [[a1c5p1] Wróg / część [874201] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874201].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [[a1c5p1] Wróg / część [874202] — nazwa] 머리
   źródło: Enemies-a1c5p1.json :: dataList[id=874202].name
   limit: do 40 znaków
   EN: Head
   PL: Głowa
209. [[a1c5p1] Wróg / część [874202] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874202].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [[a1c5p1] Wróg / część [8743] — nazwa] 낡은 우산
   źródło: Enemies-a1c5p1.json :: dataList[id=8743].name
   limit: do 40 znaków
   EN: Old Umbrella
   PL: Stary Parasol
211. [[a1c5p1] Wróg / część [8743] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8743].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [[a1c5p1] Wróg / część [874301] — nazwa] 우산
   źródło: Enemies-a1c5p1.json :: dataList[id=874301].name
   limit: do 40 znaków
   EN: Umbrella
   PL: Parasol
213. [[a1c5p1] Wróg / część [874301] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874301].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [[a1c5p1] Wróg / część [8744] — nazwa] 신사 요정
   źródło: Enemies-a1c5p1.json :: dataList[id=8744].name
   limit: do 40 znaków
   EN: Fairy Gentleman
   PL: Wróżkowy Dżentelmen
215. [[a1c5p1] Wróg / część [8744] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8744].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [[a1c5p1] Wróg / część [874401] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874401].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [[a1c5p1] Wróg / część [874401] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874401].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [[a1c5p1] Wróg / część [874402] — nazwa] 왼팔
   źródło: Enemies-a1c5p1.json :: dataList[id=874402].name
   limit: do 40 znaków
   EN: Left Arm
   PL: Lewe ramię
219. [[a1c5p1] Wróg / część [874402] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874402].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [[a1c5p1] Wróg / część [8745] — nazwa] 요정주
   źródło: Enemies-a1c5p1.json :: dataList[id=8745].name
   limit: do 40 znaków
   EN: Fairy Wine
   PL: Wróżkowe Wino
221. [[a1c5p1] Wróg / część [8745] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8745].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [[a1c5p1] Wróg / część [874501] — nazwa] 술통
   źródło: Enemies-a1c5p1.json :: dataList[id=874501].name
   limit: do 40 znaków
   EN: Wine Barrel
   PL: Beczka Wina
223. [[a1c5p1] Wróg / część [874501] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874501].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [[a1c5p1] Wróg / część [8746] — nazwa] 키다리 요정
   źródło: Enemies-a1c5p1.json :: dataList[id=8746].name
   limit: do 40 znaków
   EN: Fairy-Long-Legs
   PL: Wróżka-Długonóżka
225. [[a1c5p1] Wróg / część [8746] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8746].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [[a1c5p1] Wróg / część [874601] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874601].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [[a1c5p1] Wróg / część [874601] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874601].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [[a1c5p1] Wróg / część [874602] — nazwa] 왼팔
   źródło: Enemies-a1c5p1.json :: dataList[id=874602].name
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [[a1c5p1] Wróg / część [874602] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874602].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [[a1c5p1] Wróg / część [874603] — nazwa] 머리
   źródło: Enemies-a1c5p1.json :: dataList[id=874603].name
   (powtórzenie elementu 208 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [[a1c5p1] Wróg / część [874603] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874603].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [[a1c5p1] Wróg / część [8747] — nazwa] 거대한 잎사귀
   źródło: Enemies-a1c5p1.json :: dataList[id=8747].name
   limit: do 40 znaków
   EN: Giant Leaf
   PL: Olbrzymi Liść
233. [[a1c5p1] Wróg / część [8747] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8747].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [[a1c5p1] Wróg / część [874701] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874701].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [[a1c5p1] Wróg / część [874701] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874701].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [[a1c5p1] Wróg / część [8748] — nazwa] 놋쇠 황소 - 눈물 흘리는
   źródło: Enemies-a1c5p1.json :: dataList[id=8748].name
   limit: do 40 znaków
   EN: Brazen Bull - Tearful
   PL: Spiżowy Byk - Łzawiący
237. [[a1c5p1] Wróg / część [8748] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8748].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [[a1c5p1] Wróg / część [874801] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874801].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [[a1c5p1] Wróg / część [874801] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874801].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [[a1c5p1] Wróg / część [874802] — nazwa] 머리
   źródło: Enemies-a1c5p1.json :: dataList[id=874802].name
   (powtórzenie elementu 208 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [[a1c5p1] Wróg / część [874802] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874802].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [[a1c5p1] Wróg / część [8749] — nazwa] kqe-1j-23
   źródło: Enemies-a1c5p1.json :: dataList[id=8749].name
   limit: do 40 znaków
   EN: kqe-1j-23
   PL: kqe-1j-23
243. [[a1c5p1] Wróg / część [8749] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8749].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [[a1c5p1] Wróg / część [874901] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=874901].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [[a1c5p1] Wróg / część [874901] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=874901].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [[a1c5p1] Wróg / część [8750] — nazwa] 마을 주민의 심장
   źródło: Enemies-a1c5p1.json :: dataList[id=8750].name
   limit: do 40 znaków
   EN: Heart of the Townsfolk
   PL: Serce Mieszkańców Miasteczka
247. [[a1c5p1] Wróg / część [8750] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8750].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [[a1c5p1] Wróg / część [875001] — nazwa] 심장
   źródło: Enemies-a1c5p1.json :: dataList[id=875001].name
   limit: do 40 znaków
   EN: Heart
   PL: Serce
249. [[a1c5p1] Wróg / część [875001] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=875001].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [[a1c5p1] Wróg / część [8751] — nazwa] 울음 두꺼비
   źródło: Enemies-a1c5p1.json :: dataList[id=8751].name
   limit: do 40 znaków
   EN: Blubbering Toad
   PL: Zapłakana Ropucha
251. [[a1c5p1] Wróg / część [8751] — opis] 본체
   źródło: Enemies-a1c5p1.json :: dataList[id=8751].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [[a1c5p1] Wróg / część [875101] — nazwa] 몸통
   źródło: Enemies-a1c5p1.json :: dataList[id=875101].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [[a1c5p1] Wróg / część [875101] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=875101].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [[a1c5p1] Wróg / część [875102] — nazwa] 왼쪽 눈
   źródło: Enemies-a1c5p1.json :: dataList[id=875102].name
   limit: do 40 znaków
   EN: Left Eye
   PL: Lewe oko
255. [[a1c5p1] Wróg / część [875102] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=875102].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [[a1c5p1] Wróg / część [875103] — nazwa] 오른쪽 눈
   źródło: Enemies-a1c5p1.json :: dataList[id=875103].name
   limit: do 40 znaków
   EN: Right Eye
   PL: Prawe oko
257. [[a1c5p1] Wróg / część [875103] — opis] 부위
   źródło: Enemies-a1c5p1.json :: dataList[id=875103].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p1] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c5p1
- grupa rozdziału/trybu: `a1c5p1` · plik: `Skills_Enemy-a1c5p1.json`

258. [Umiejętność wroga [9008301] (ulepszenie 1) — nazwa] 물거품 토하기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008301].levelList[level=1].name
   limit: do 40 znaków
   EN: Vomit Froth
   PL: Wymiotowanie pianą
259. [Umiejętność wroga [9008301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Sinking
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie 2
260. [Umiejętność wroga [9008301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 침잠 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [9008302] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008302].levelList[level=1].name
   limit: do 40 znaków
   EN: Claw
   PL: Drapnięcie
262. [Umiejętność wroga [9008302] (ulepszenie 1) — opis] 대상의 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</link></u></color>이 5 이상이면 피해량 +20%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Sinking">, <color=#e30000>, <u>, <link="Sinking">, </link>, </u>, </color>
   EN: If target has 5+ <sprite name="Sinking"><color=#e30000><u><link="Sinking">Sinking</link></u></color>, deal +20% damage.
   PL: Jeśli <sprite name="Sinking"><color=#e30000><u><link="Sinking">Zatonięcie</link></u></color> celu wynosi co najmniej 5: obrażenia +20%
263. [Umiejętność wroga [9008302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 30% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 30% zadanych obrażeń
264. [Umiejętność wroga [9008302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność wroga [9008303] (ulepszenie 1) — nazwa] 살수
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008303].levelList[level=1].name
   limit: do 40 znaków
   EN: Water Jet
   PL: Strumień wody
266. [Umiejętność wroga [9008303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 5 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +5 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +5)
267. [Umiejętność wroga [9008304] (ulepszenie 1) — nazwa] 미끌거리는 피부
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008304].levelList[level=1].name
   limit: do 40 znaków
   EN: Mucous Skin
   PL: Śliska skóra
268. [Umiejętność wroga [9008304] (ulepszenie 1) — opis] 보호막이 있는동안 피격 시 대상에게 침잠 1 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008304].levelList[level=1].desc
   limit: do 120 znaków
   EN: If attacked while Shielded, inflict 1 Sinking on the attacker
   PL: Po przyjęciu ciosu, gdy ma Tarczę, nakłada na cel: Zatonięcie 1
269. [Umiejętność wroga [9008401] (ulepszenie 1) — nazwa] 갈고리 베기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008401].levelList[level=1].name
   limit: do 40 znaków
   EN: Hook Slice
   PL: Cięcie hakiem
270. [Umiejętność wroga [9008401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 3
271. [Umiejętność wroga [9008402] (ulepszenie 1) — nazwa] 연속 갈고리 베기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008402].levelList[level=1].name
   limit: do 40 znaków
   EN: Consecutive Hook Slice
   PL: Seria cięć hakiem
272. [Umiejętność wroga [9008402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +2)
273. [Umiejętność wroga [9008402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 5
274. [Umiejętność wroga [9008403] (ulepszenie 1) — nazwa] 전투의 함성
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008403].levelList[level=1].name
   limit: do 40 znaków
   EN: Battle Cry
   PL: Bojowy wrzask
275. [Umiejętność wroga [9008403] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 호흡 2 얻음.\n턴 종료시 보호막만큼 체력을 회복함.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 2 Poise next turn.\nTurn End: Heal HP equal to the Shield HP.
   PL: [WhenUse] Zyskuje na następną turę: Oddech 2.\nNa koniec tury odzyskuje HP równe Tarczy.
276. [Umiejętność wroga [9008404] (ulepszenie 1) — nazwa] 빈틈 후리기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008404].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear the Gap
   PL: Cios w lukę
277. [Umiejętność wroga [9008404] (ulepszenie 1) — opis] <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</link></u></color>이 있을 때 코인 효과가 발동한다.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Breath">, <color=#f8c200>, <u>, <link="Breath">, </link>, </u>, </color>
   EN: Coin effects activate when this unit has <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</link></u></color>.
   PL: Efekt monety aktywuje się, gdy ma efekt <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</link></u></color>.
278. [Umiejętność wroga [9008404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 가하는 피해량 +30%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Deal +30% damage
   PL: [OnSucceedAttackTail] Zadawane obrażenia +30%
279. [Umiejętność wroga [9008404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackTail] 가하는 피해량 +30%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 278 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [9008501] (ulepszenie 1) — nazwa] 갈고리 걸기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008501].levelList[level=1].name
   limit: do 40 znaków
   EN: Hook Snag
   PL: Zahaczenie
281. [Umiejętność wroga [9008501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +2 Bleed Count
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie (licznik +2)
282. [Umiejętność wroga [9008502] (ulepszenie 1) — nazwa] 갈고리 훅
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008502].levelList[level=1].name
   limit: do 40 znaków
   EN: Hook Punch
   PL: Cios hakiem
283. [Umiejętność wroga [9008502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2
284. [Umiejętność wroga [9008502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +3)
285. [Umiejętność wroga [9008503] (ulepszenie 1) — nazwa] 전투의 함성
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008503].levelList[level=1].name
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [9008503] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 호흡 2 얻음.\n턴 종료시 보호막만큼 체력을 회복함.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008503].levelList[level=1].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [9008504] (ulepszenie 1) — nazwa] 빈틈 후리기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008504].levelList[level=1].name
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [9008504] (ulepszenie 1) — opis] <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</link></u></color>이 있을 때 코인 효과가 발동한다.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008504].levelList[level=1].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [9008504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 가하는 피해량 +30%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 278 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [9008504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackTail] 가하는 피해량 +30%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 278 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [9008601] (ulepszenie 1) — nazwa] 피부 찢기
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008601].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear the Flesh
   PL: Rozdarcie skóry
292. [Umiejętność wroga [9008601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [9008601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [9008602] (ulepszenie 1) — nazwa] 침투한다
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008602].levelList[level=1].name
   limit: do 40 znaków
   EN: Going In
   PL: Wchodzę
295. [Umiejętność wroga [9008602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여, 출혈 횟수 3 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed and +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 4 (licznik +3)
296. [Umiejętność wroga [9008603] (ulepszenie 1) — nazwa] 더 빠르게
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008603].levelList[level=1].name
   limit: do 40 znaków
   EN: Faster
   PL: Szybciej
297. [Umiejętność wroga [9008603] (ulepszenie 1) — opis] [EndSkill] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Gain 1 Damage Up next turn
   PL: [EndSkill] Zyskuje na następną turę: Wzrost Obrażeń 1
298. [Umiejętność wroga [9008603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 4 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 4 Poise next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Oddech 4
299. [Umiejętność wroga [9008603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 2
300. [Umiejętność wroga [9008604] (ulepszenie 1) — nazwa] 전투의 함성
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008604].levelList[level=1].name
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [9008604] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 호흡 2 얻음.\n턴 종료시 보호막만큼 체력을 회복함.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008604].levelList[level=1].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [9008605] (ulepszenie 1) — nazwa] 노획
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008605].levelList[level=1].name
   limit: do 40 znaków
   EN: Looting
   PL: Łup
303. [Umiejętność wroga [9008605] (ulepszenie 1) — opis] [WinDuel] 대상의 1~3등급 스킬의 코인 위력, 갯수를 가져와 사용함
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Copies the target's 1~3 Skill Coin Power and Coin Count and uses them as its own
   PL: [WinDuel] Przejmuje i wykorzystuje moc i liczbę monet umiejętności celu rangi 1-3
304. [Umiejętność wroga [9008701] (ulepszenie 1) — nazwa] 더 때려봐
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008701].levelList[level=1].name
   limit: do 40 znaków
   EN: Hit Me Harder
   PL: Bij mocniej
305. [Umiejętność wroga [9008701] (ulepszenie 1) — opis] [WhenUse] 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 보호 1 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, gain 1 Protection
   PL: [WhenUse] Jeśli cel ma efekt <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</color></link></u>, zyskuje Ochronę 1
306. [Umiejętność wroga [9008701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
307. [Umiejętność wroga [9008701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [9008702] (ulepszenie 1) — nazwa] 여기를 때리는거다
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].name
   limit: do 40 znaków
   EN: Hit Me Right here
   PL: Tutaj bij
309. [Umiejętność wroga [9008702] (ulepszenie 1) — opis] [WhenUse] 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 보호 1 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [9008702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1
311. [Umiejętność wroga [9008702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [9008702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 감소 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Damage Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Obrażeń 2
313. [Umiejętność wroga [9008702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność wroga [9008703] (ulepszenie 1) — nazwa] 더욱 단단하게
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008703].levelList[level=1].name
   limit: do 40 znaków
   EN: Even Harder
   PL: Jeszcze twardszy
315. [Umiejętność wroga [9008703] (ulepszenie 1) — opis] [EndSkill] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008703].levelList[level=1].desc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [9008703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 보호 2 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Protection
   PL: [OnSucceedAttack] Zyskuje: Ochrona 2
317. [Umiejętność wroga [9008703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 보호 2 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Protection next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Ochrona 2
318. [Umiejętność wroga [9008703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 호흡 4 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [9008704] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008704].levelList[level=1].name
   limit: do 40 znaków
   EN: Defend
   PL: Obrona
320. [Umiejętność wroga [9008704] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 호흡 2 얻음.\n턴 종료시 보호막만큼 체력을 회복함.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008704].levelList[level=1].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [9008705] (ulepszenie 1) — nazwa] 노획
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008705].levelList[level=1].name
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [9008705] (ulepszenie 1) — opis] [WinDuel] 대상의 1~3등급 스킬의 코인 위력, 갯수를 가져와 사용함
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9008705].levelList[level=1].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Umiejętność wroga [9101101] (ulepszenie 1) — nazwa] 살수
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101101].levelList[level=1].name
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [9101101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 3
325. [Umiejętność wroga [9101101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [9101102] (ulepszenie 1) — nazwa] 축축한 일격
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101102].levelList[level=1].name
   limit: do 40 znaków
   EN: Damp Strike
   PL: Wilgotny cios
327. [Umiejętność wroga [9101102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 취약 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking Fragility
   PL: [OnSucceedAttack] Nakłada: Podatność na Zatonięcie 2
328. [Umiejętność wroga [9101102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [9101102] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 피해량의 50%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101102].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 50% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 50% zadanych obrażeń
330. [Umiejętność wroga [9101103] (ulepszenie 1) — nazwa] 파도의 손아귀
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101103].levelList[level=1].name
   limit: do 40 znaków
   EN: Clutch of the Waves
   PL: Uścisk fal
331. [Umiejętność wroga [9101103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +2)
332. [Umiejętność wroga [9101103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 2
333. [Umiejętność wroga [9101103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Umiejętność wroga [9101103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Umiejętność wroga [9101104] (ulepszenie 1) — nazwa] 울부짖는 물결
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101104].levelList[level=1].name
   limit: do 40 znaków
   EN: Shrieking Waves
   PL: Wyjące fale
336. [Umiejętność wroga [9101104] (ulepszenie 1) — opis] 대상의 침잠 위력 5당 피해량 +20%\n대상의 정신력이 0 미만이면 피해량 +10%
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Damage +20% per 5 Sinking Potency on target\nIf target's SP is below 0, deal +10% damage
   PL: Obrażenia +20% za każde 5 mocy Zatonięcia celu\nJeśli Poczytalność celu jest poniżej 0: obrażenia +10%
337. [Umiejętność wroga [9101104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠쇄도
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Sinking Deluge
   PL: [OnSucceedAttack] Potop Zatonięcia
338. [Umiejętność wroga [9101105] (ulepszenie 1) — nazwa] 미끌거리는 피부
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101105].levelList[level=1].name
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Umiejętność wroga [9101105] (ulepszenie 1) — opis] 보호막이 있는동안 피격 시 대상에게 침잠 1 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101105].levelList[level=1].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność wroga [9101201] (ulepszenie 1) — nazwa] 저기 저기봐
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101201].levelList[level=1].name
   limit: do 40 znaków
   EN: There, There They Are
   PL: Tam, patrzcie, tam
341. [Umiejętność wroga [9101201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3
342. [Umiejętność wroga [9101202] (ulepszenie 1) — nazwa] 얘들아 손님이다
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101202].levelList[level=1].name
   limit: do 40 znaków
   EN: We've Got Company, Boys
   PL: Chłopaki, mamy gości
343. [Umiejętność wroga [9101202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [9101202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [9101202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +1)
346. [Umiejętność wroga [9101202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead]  출혈 4 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Bleed
   PL: [OnSucceedAttackHead]  Nakłada: Krwawienie 4
347. [Umiejętność wroga [9101203] (ulepszenie 1) — nazwa] 전투 지휘
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101203].levelList[level=1].name
   limit: do 40 znaków
   EN: Battle Command
   PL: Dowodzenie w boju
348. [Umiejętność wroga [9101203] (ulepszenie 1) — opis] [WhenUse] 이번 턴에 호흡 5 얻음
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 5 Poise this turn
   PL: [WhenUse] Zyskuje w tej turze: Oddech 5
349. [Umiejętność wroga [9101203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신을 제외한 모든 아군에게 다음 턴에 보호 2, 공격 위력 증가 1 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply 2 Protection, 1 Attack Power Up to all other allies next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na wszystkich sojuszników poza sobą: Ochrona 2, Wzrost Mocy Ataku 1
350. [Umiejętność wroga [9101204] (ulepszenie 1) — nazwa] 헛점 발견! 격발!
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].name
   limit: do 40 znaków
   EN: Weakness Spotted! Fire!
   PL: Słaby punkt! Ognia!
351. [Umiejętność wroga [9101204] (ulepszenie 1) — opis] 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 5이상일 때, 합 위력 +2
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>
   EN: If target has 5+ <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, Clash Power +2
   PL: Jeśli <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</link></u></color> celu wynosi co najmniej 5: siła starcia +2
352. [Umiejętność wroga [9101204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 4
353. [Umiejętność wroga [9101204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 4 부여
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 4
354. [Umiejętność wroga [9101204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 부여\n대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 추가 피해
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed Count\nDeal bonus damage equal to <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik 3)\nDodatkowe obrażenia równe wartości <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> celu
355. [Umiejętność wroga [9101204] (ulepszenie 1) — moneta 2, efekt 2 — opis] 탄환 1 소모
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101204].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: Spend 1 Ammo
   PL: Zużywa: Amunicja 1
356. [Umiejętność wroga [9101205] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101205].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
357. [Umiejętność wroga [9101205] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 호흡 5 얻음.\n[OnSucceedEvade]다음 턴에 모든 아군에게 호흡 2 부여.
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101205].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Gain 5 Poise next turn.\n[OnSucceedEvade] Apply 2 Poise to all allies next turn.
   PL: [OnSucceedEvade] Zyskuje na następną turę: Oddech 5.\n[OnSucceedEvade]Nakłada na następną turę na wszystkich sojuszników: Oddech 2.
358. [Umiejętność wroga [9101206] (ulepszenie 1) — nazwa] 노획
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101206].levelList[level=1].name
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [9101206] (ulepszenie 1) — opis] [WinDuel] 대상의 3등급 스킬의 코인 위력, 갯수를 가져와 사용함
   źródło: Skills_Enemy-a1c5p1.json :: dataList[id=9101206].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Copies the target's Skill 3 Coin Power and Coin Count and uses them as its own
   PL: [WinDuel] Przejmuje i wykorzystuje moc i liczbę monet umiejętności celu rangi 3

## [a1c5p1] Pasywka wroga: Passives_Enemy-a1c5p1
- plik gry: `Passives_Enemy-a1c5p1.json`

360. [[a1c5p1] Pasywka wroga [9008301] — nazwa] 고래와의 연결
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008301].name
   limit: do 40 znaków
   EN: Cetacean Strand
   PL: Więź z wielorybem
361. [[a1c5p1] Pasywka wroga [9008301] — opis] 이 캐릭터가 사망하면 구멍 손바닥 고래에게 피해를 준다.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008301].desc
   limit: do 120 znaków
   EN: Whale of the Porous Hand takes damage when this unit is defeated.
   PL: Gdy ta postać zginie, Wieloryb Dziurawej Dłoni otrzymuje obrażenia.
362. [[a1c5p1] Pasywka wroga [9008302] — nazwa] 연결된 아픔
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008302].name
   limit: do 40 znaków
   EN: Connected Pain
   PL: Wspólny ból
363. [[a1c5p1] Pasywka wroga [9008302] — opis] 사망한다면, 연결된 인어들에게 체력 10의 피해를 주고 다음 턴에 피해량 증가 2를 부여.\n연결된 인어들은 해당 피해로 체력이 1이하로 떨어지지 않음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008302].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon death, deal 10 damage to connected Mermaids. Then, apply 2 Damage Up next turn.\nThis effect cannot drop the connected Mermaids' HP below 1.
   PL: Po śmierci zadaje 10 obrażeń HP połączonym syrenom i nakłada na następną turę: Wzrost Obrażeń 2.\nOd tych obrażeń HP połączonych syren nie spada do 1 lub niżej.
364. [[a1c5p1] Pasywka wroga [9008401] — nazwa] 여유로운 호흡
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008401].name
   limit: do 40 znaków
   EN: Easy Breathing
   PL: Swobodny oddech
365. [[a1c5p1] Pasywka wroga [9008401] — opis] <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>이 있을 때, 합 승리 시 <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>을 5 얻음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Breath">, <color=#f8c200>, <u>, <link="Breath">, </color>, </link>, </u>
   EN: If this unit has <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u>, gain 5 <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u> upon Clash Win.
   PL: Jeśli ma efekt <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</color></link></u>, po wygranym starciu zyskuje <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</color></link></u> 5.
366. [[a1c5p1] Pasywka wroga [9008402] — nazwa] 동전의 양면
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008402].name
   limit: do 40 znaków
   EN: Two Sides Of a Coin
   PL: Dwie strony monety
367. [[a1c5p1] Pasywka wroga [9008402] — opis] 매 턴마다 첫번째 코인 적중시 앞면이면 다음 턴에 피해량 증가 1을 얻음.\n첫번째 코인 적중시 뒷면이면 다음 턴에 피해량 감소 1을 얻음
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008402].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every turn, if the first Coin 'Heads Hits', gain 1 Damage Up next turn.\nIf the first Coin 'Tails Hits', gain 1 Damage Down next turn.
   PL: Co turę, jeśli pierwsza moneta trafia orłem, zyskuje na następną turę: Wzrost Obrażeń 1.\nJeśli pierwsza moneta trafia reszką, zyskuje na następną turę: Spadek Obrażeń 1
368. [[a1c5p1] Pasywka wroga [9008601] — nazwa] 거기 따끔하지 않아?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008601].name
   limit: do 40 znaków
   EN: Ain't That a Prick?
   PL: Szczypie, co?
369. [[a1c5p1] Pasywka wroga [9008601] — opis] 적중시 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 정신력 회복
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008601].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>
   EN: On Hit, if target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, regain SP equal to <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: Jeśli przy trafieniu cel ma efekt <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</color></link></u>, odzyskuje Poczytalność równą wartości <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> celu
370. [[a1c5p1] Pasywka wroga [9008701] — nazwa] 최전선으로!!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008701].name
   limit: do 40 znaków
   EN: To the Front Lines!!
   PL: Na pierwszą linię!!
371. [[a1c5p1] Pasywka wroga [9008701] — opis] 속도가 1일 때, <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</color></link></u>를 얻으면 1 추가로 얻음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Protection">, <color=#f8c200>, <u>, <link="Protection">, </color>, </link>, </u>
   EN: When gaining Protection, gain 1 additional <sprite name="Protection"><color=#f8c200><u><link="Protection">Protection</color></link></u> if this unit's Speed is at 1
   PL: Gdy przy szybkości 1 zyskuje <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochronę</color></link></u>, zyskuje o 1 więcej.
372. [[a1c5p1] Pasywka wroga [9008702] — nazwa] 거기 따끔하지 않아?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008702].name
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [[a1c5p1] Pasywka wroga [9008702] — opis] 적중시 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 정신력 회복
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008702].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [[a1c5p1] Pasywka wroga [9101201] — nazwa] 동전의 양면
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101201].name
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [[a1c5p1] Pasywka wroga [9101201] — opis] 매 턴마다 첫번째 코인이 앞면이면 다음 턴에 피해량 증가 2, 공격 위력 증가 1을 얻음.\n첫번째 코인이 뒷면이면 다음 턴에 피해량 감소 2, 공격 위력 감소 1을 얻음
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101201].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every turn, if the first Coin 'Heads Hits', gain 2 Damage Up and 1 Attack Power Up next turn.\nIf the first Coin 'Tails Hits', gain 2 Damage Down and 1 Attack Power Down next turn.
   PL: Co turę, jeśli pierwsza moneta wypadnie orłem, zyskuje na następną turę: Wzrost Obrażeń 2, Wzrost Mocy Ataku 1.\nJeśli pierwsza moneta wypadnie reszką, zyskuje na następną turę: Spadek Obrażeń 2, Spadek Mocy Ataku 1
376. [[a1c5p1] Pasywka wroga [9101202] — nazwa] 잠깐… 다가오지마!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101202].name
   limit: do 40 znaków
   EN: No... Get Away From Me!
   PL: Czekaj… nie podchodź!
377. [[a1c5p1] Pasywka wroga [9101202] — opis] 합 패배시, 호흡 4, 호흡 횟수 3 증가.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101202].desc
   limit: do 120 znaków
   EN: Upon Clash Lose, gain 4 Poise and 3 Poise Count.
   PL: Po przegranym starciu: Oddech 4, licznik Oddechu +3.
378. [[a1c5p1] Pasywka wroga [9101203] — nazwa] 환호하라!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101203].name
   limit: do 40 znaków
   EN: Huzzah, Men!
   PL: Wiwat!
379. [[a1c5p1] Pasywka wroga [9101203] — opis] 크리티컬 적중시 다음 턴에 더하기 코인 강화 1를 얻음.\n자신의 정신력 15 회복.\n자신을 제외한 모든 아군의 정신력 10 회복\n(매 턴마다 한 번 발동)
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101203].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Critical Hit, gain 1 Plus Coin Boost next turn.\nHeal 15 SP on self.\nAll other allies heal 10 SP.\n(Activates once per turn)
   PL: Po trafieniu krytycznym zyskuje na następną turę: Wzmocnienie Monet Dodatnich 1.\nOdzyskuje 15 pkt Poczytalności.\nWszyscy sojusznicy poza tą jednostką odzyskują 10 pkt Poczytalności\n(aktywuje się raz na turę)
380. [[a1c5p1] Pasywka wroga [9101204] — nazwa] 뭣들 하는 거야?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101204].name
   limit: do 40 znaków
   EN: What Are You Doing?!
   PL: Co wy wyprawiacie?
381. [[a1c5p1] Pasywka wroga [9101204] — opis] 전투에서 붙잡혔을 때, 모든 아군의 정신력 -30
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101204].desc
   limit: do 120 znaków
   EN: Being captured in this encounter causes all allies to lose 30 SP
   PL: Gdy w walce zostanie pochwycona, Poczytalność wszystkich sojuszników -30
382. [[a1c5p1] Pasywka wroga [9101205] — nazwa] 거기 따끔하지 않아?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101205].name
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [[a1c5p1] Pasywka wroga [9101205] — opis] 적중시 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 정신력 회복
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101205].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>
   EN: If target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> On Hit, regain SP equal to <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: Jeśli przy trafieniu cel ma efekt <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</color></link></u>, odzyskuje Poczytalność równą wartości <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> celu
384. [[a1c5p1] Pasywka wroga [9101101] — nazwa] 고래와의 연결
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101101].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [[a1c5p1] Pasywka wroga [9101101] — opis] 이 캐릭터가 사망하면 구멍 손바닥 고래에게 피해를 준다.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101101].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p2] Wróg / część: Enemies-a1c5p2
- plik gry: `Enemies-a1c5p2.json`

386. [[a1c5p2] Wróg / część [90088] — nazwa] 천가닥 줄기 고래 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=90088].name
   limit: do 60 znaków
   EN: Whale of the Thousand Strands Mermaid
   PL: Syrena Wieloryba Tysiąca Pasm
387. [[a1c5p2] Wróg / część [90088] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90088].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [[a1c5p2] Wróg / część [90089] — nazwa] 창백한 흰색 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=90089].name
   limit: do 40 znaków
   EN: Pallid White Mermaid
   PL: Blada Biała Syrena
389. [[a1c5p2] Wróg / część [90089] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90089].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [[a1c5p2] Wróg / część [90090] — nazwa] 창백한 푸른 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=90090].name
   limit: do 40 znaków
   EN: Pallid Blue Mermaid
   PL: Blada Niebieska Syrena
391. [[a1c5p2] Wróg / część [90090] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90090].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [[a1c5p2] Wróg / część [90091] — nazwa] 창백한 얽힌 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=90091].name
   limit: do 40 znaków
   EN: Pallid Entwined Mermaid
   PL: Blada Splątana Syrena
393. [[a1c5p2] Wróg / część [90091] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90091].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [[a1c5p2] Wróg / część [90092] — nazwa] 창백해진 것-방패
   źródło: Enemies-a1c5p2.json :: dataList[id=90092].name
   limit: do 40 znaków
   EN: Pallidified Thing-Shield
   PL: Zblakły Stwór-Tarcza
395. [[a1c5p2] Wróg / część [90092] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90092].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [[a1c5p2] Wróg / część [90093] — nazwa] 창백해진 것-곤봉
   źródło: Enemies-a1c5p2.json :: dataList[id=90093].name
   limit: do 40 znaków
   EN: Pallidified Thing-Club
   PL: Zblakły Stwór-Pałka
397. [[a1c5p2] Wróg / część [90093] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90093].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [[a1c5p2] Wróg / część [90094] — nazwa] 창백해진 것-해적
   źródło: Enemies-a1c5p2.json :: dataList[id=90094].name
   limit: do 40 znaków
   EN: Pallidified Thing-Pirate
   PL: Zblakły Stwór-Pirat
399. [[a1c5p2] Wróg / część [90094] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90094].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [[a1c5p2] Wróg / część [90095] — nazwa] 창백해진 것-갈고리
   źródło: Enemies-a1c5p2.json :: dataList[id=90095].name
   limit: do 40 znaków
   EN: Pallidified Thing-Hook
   PL: Zblakły Stwór-Hak
401. [[a1c5p2] Wróg / część [90095] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90095].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [[a1c5p2] Wróg / część [90096] — nazwa] 든든한 중지 작은 아우
   źródło: Enemies-a1c5p2.json :: dataList[id=90096].name
   limit: do 50 znaków
   EN: Sturdy Little Brother of the Middle
   PL: Krzepki Młodszy Brat Środkowego Palca
403. [[a1c5p2] Wróg / część [90096] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90096].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [[a1c5p2] Wróg / część [90097] — nazwa] 엄격한 중지 작은 아우
   źródło: Enemies-a1c5p2.json :: dataList[id=90097].name
   limit: do 50 znaków
   EN: Stern Little Brother of the Middle
   PL: Surowy Młodszy Brat Środkowego Palca
405. [[a1c5p2] Wróg / część [90097] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90097].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [[a1c5p2] Wróg / część [8097] — nazwa] 든든한 중지 작은 아우
   źródło: Enemies-a1c5p2.json :: dataList[id=8097].name
   (powtórzenie elementu 402 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [[a1c5p2] Wróg / część [8097] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=8097].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [[a1c5p2] Wróg / część [809701] — nazwa] 몸통
   źródło: Enemies-a1c5p2.json :: dataList[id=809701].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [[a1c5p2] Wróg / część [809701] — opis] 부위
   źródło: Enemies-a1c5p2.json :: dataList[id=809701].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [[a1c5p2] Wróg / część [8098] — nazwa] 엄격한 중지 작은 아우
   źródło: Enemies-a1c5p2.json :: dataList[id=8098].name
   (powtórzenie elementu 404 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [[a1c5p2] Wróg / część [8098] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=8098].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [[a1c5p2] Wróg / część [809801] — nazwa] 몸통
   źródło: Enemies-a1c5p2.json :: dataList[id=809801].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [[a1c5p2] Wróg / część [809801] — opis] 부위
   źródło: Enemies-a1c5p2.json :: dataList[id=809801].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [[a1c5p2] Wróg / część [8099] — nazwa] 리카르도
   źródło: Enemies-a1c5p2.json :: dataList[id=8099].name
   limit: do 40 znaków
   EN: Ricardo
   PL: Ricardo
415. [[a1c5p2] Wróg / część [8099] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=8099].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [[a1c5p2] Wróg / część [809901] — nazwa] 몸통
   źródło: Enemies-a1c5p2.json :: dataList[id=809901].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [[a1c5p2] Wróg / część [809901] — opis] 부위
   źródło: Enemies-a1c5p2.json :: dataList[id=809901].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [[a1c5p2] Wróg / część [90100] — nazwa] 창백하고도 푸른 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=90100].name
   limit: do 40 znaków
   EN: Pallid and Blue Mermaid
   PL: Blada i Niebieska Syrena
419. [[a1c5p2] Wróg / część [90100] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=90100].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [[a1c5p2] Wróg / część [97501] — nazwa] 창백해진 것-곤봉
   źródło: Enemies-a1c5p2.json :: dataList[id=97501].name
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [[a1c5p2] Wróg / część [97501] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97501].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [[a1c5p2] Wróg / część [97502] — nazwa] 창백해진 것-방패
   źródło: Enemies-a1c5p2.json :: dataList[id=97502].name
   (powtórzenie elementu 394 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [[a1c5p2] Wróg / część [97502] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97502].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [[a1c5p2] Wróg / część [97503] — nazwa] 창백해진 것-갈고리
   źródło: Enemies-a1c5p2.json :: dataList[id=97503].name
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [[a1c5p2] Wróg / część [97503] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97503].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [[a1c5p2] Wróg / część [97504] — nazwa] 창백해진 것-해적
   źródło: Enemies-a1c5p2.json :: dataList[id=97504].name
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [[a1c5p2] Wróg / część [97504] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97504].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [[a1c5p2] Wróg / część [97505] — nazwa] 창백한 흰색 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=97505].name
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [[a1c5p2] Wróg / część [97505] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97505].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [[a1c5p2] Wróg / część [97506] — nazwa] 창백한 푸른 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=97506].name
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [[a1c5p2] Wróg / część [97506] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97506].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [[a1c5p2] Wróg / część [97507] — nazwa] 창백한 얽힌 인어
   źródło: Enemies-a1c5p2.json :: dataList[id=97507].name
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
433. [[a1c5p2] Wróg / część [97507] — opis] 본체
   źródło: Enemies-a1c5p2.json :: dataList[id=97507].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c5p2
- grupa rozdziału/trybu: `a1c5p2` · plik: `Skills_Abnormality-a1c5p2.json`

434. [Umiejętność wroga [809901] (ulepszenie 1) — nazwa] 주먹질
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809901].levelList[level=1].name
   limit: do 40 znaków
   EN: Punching
   PL: Okładanie pięściami
435. [Umiejętność wroga [809901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
436. [Umiejętność wroga [809901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 435 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Umiejętność wroga [809901] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809901].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 3
438. [Umiejętność wroga [809902] (ulepszenie 1) — nazwa] 발길질
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809902].levelList[level=1].name
   limit: do 40 znaków
   EN: Kicking
   PL: Kopniaki
439. [Umiejętność wroga [809902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
440. [Umiejętność wroga [809902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 439 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Umiejętność wroga [809902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
442. [Umiejętność wroga [809903] (ulepszenie 1) — nazwa] 되갚기
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809903].levelList[level=1].name
   limit: do 40 znaków
   EN: Payback
   PL: Odpłata
443. [Umiejętność wroga [809903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 5 감소
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 5 SP
   PL: [OnSucceedAttack] Poczytalność celu -5
444. [Umiejętność wroga [809904] (ulepszenie 1) — nazwa] 위압
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809904].levelList[level=1].name
   limit: do 40 znaków
   EN: Domineer
   PL: Zastraszenie
445. [Umiejętność wroga [809904] (ulepszenie 1) — opis] [StartBattle] 모든 아군에게 공격 위력 증가 1 부여\n[StartBattle] 정신력이 가장 낮은 적 2명에게 공격 위력 감소 2 부여
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809904].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Apply 1 Attack Power Up to all allies\n[StartBattle] Inflict 2 Attack Power Down to 2 enemies with the least SP
   PL: [StartBattle] Nakłada na wszystkich sojuszników: Wzrost Mocy Ataku 1\n[StartBattle] Nakłada na 2 wrogów z najniższą Poczytalnością: Spadek Mocy Ataku 2
446. [Umiejętność wroga [809905] (ulepszenie 1) — nazwa] 내 몸에 새겨봐라
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809905].levelList[level=1].name
   limit: do 40 znaków
   EN: Make this Memorable
   PL: Spróbuj coś na mnie wyryć
447. [Umiejętność wroga [809905] (ulepszenie 1) — opis] [StartBattle] [AaCePbBi] 2를 얻음. 다음 턴에 속박 5를 얻음.
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [AaCePbBi]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AaCePbBi] = 형님의 시험 / Test of the Big Brother
   EN: [StartBattle] Gain 2 [AaCePbBi]. Gain 5 Bind next turn.
   PL: [StartBattle] Zyskuje: [AaCePbBi] 2. Zyskuje na następną turę: Spętanie 5.
448. [Umiejętność wroga [809906] (ulepszenie 1) — nazwa] 뒤통수 조심!
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809906].levelList[level=1].name
   limit: do 40 znaków
   EN: Watch Your Back!
   PL: Uważaj na plecy!
449. [Umiejętność wroga [809906] (ulepszenie 1) — opis] 대상의 정신력이 0 미만인 경우, 코인 위력 +3
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809906].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has less than 0 SP, Coin Power +3
   PL: Jeśli Poczytalność celu jest poniżej 0: moc monety +3
450. [Umiejętność wroga [809906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 10 회복
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 SP on self
   PL: [OnSucceedAttack] Odzyskuje 10 pkt Poczytalności
451. [Umiejętność wroga [809906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 공격 위력 감소 2 부여
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 2 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Spadek Mocy Ataku 2
452. [Umiejętność wroga [809906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 20 감소
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 20 SP
   PL: [OnSucceedAttack] Poczytalność celu -20
453. [Umiejętność wroga [809907] (ulepszenie 1) — nazwa] 다들 집합
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809907].levelList[level=1].name
   limit: do 40 znaków
   EN: Assemble
   PL: Wszyscy na zbiórkę
454. [Umiejętność wroga [809907] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 아군 2명 소환
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Summon 2 allies next turn
   PL: [StartBattle] W następnej turze przywołuje 2 sojuszników
455. [Umiejętność wroga [809908] (ulepszenie 1) — nazwa] 원한 곱씹기
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809908].levelList[level=1].name
   limit: do 40 znaków
   EN: Swear Vengeance
   PL: Przeżuwanie urazy
456. [Umiejętność wroga [809908] (ulepszenie 1) — opis] [StartBattle] [AaCePbBi] 2를 얻음. 다음 턴에 속박 5, 피해량 증가 5를 얻음.
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809908].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [AaCePbBi]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AaCePbBi] = 형님의 시험 / Test of the Big Brother
   EN: [StartBattle] Gain 2 [AaCePbBi]. Gain 5 Bind and 5 Damage Up next turn.
   PL: [StartBattle] Zyskuje: [AaCePbBi] 2. Zyskuje na następną turę: Spętanie 5, Wzrost Obrażeń 5.
457. [Umiejętność wroga [809909] (ulepszenie 1) — nazwa] 내 헤어쿠포오오오온!!!
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809909].levelList[level=1].name
   limit: do 40 znaków
   EN: MY HAIR COUPOOOOOOOOOOONS!!!
   PL: MOJE KUPONY DO FRYZJEEERA!!!
458. [Umiejętność wroga [809909] (ulepszenie 1) — opis] 메인 공격 대상의 정신력이 0 미만인 경우, 최종 위력 +5
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809909].levelList[level=1].desc
   limit: do 120 znaków
   EN: If the main target has less than 0 SP, Final Power +5
   PL: Jeśli Poczytalność głównego celu jest poniżej 0: moc końcowa +5
459. [Umiejętność wroga [809909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30
   PL: [OnSucceedAttack] Obrażenia przełamania: 30
460. [Umiejętność wroga [809909] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809909].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p2] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c5p2
- grupa rozdziału/trybu: `a1c5p2` · plik: `Skills_Enemy-a1c5p2.json`

461. [Umiejętność wroga [9008801] (ulepszenie 1) — nazwa] 두려움 심기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008801].levelList[level=1].name
   limit: do 40 znaków
   EN: Sow Fear
   PL: Zasianie strachu
462. [Umiejętność wroga [9008801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 대상의 정신력 피해 2
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Deal 2 SP damage
   PL: [OnSucceedAttackTail] Zadaje celowi 2 pkt obrażeń Poczytalności
463. [Umiejętność wroga [9008801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackTail] 대상의 정신력 피해 2
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 462 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Umiejętność wroga [9008802] (ulepszenie 1) — nazwa] 공포 새기기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008802].levelList[level=1].name
   limit: do 40 znaków
   EN: Engrave Horror
   PL: Wyrycie grozy
465. [Umiejętność wroga [9008802] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 피해 5, 자신의 체력 10만큼 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 10 SP damage to target; this unit heals 10 HP
   PL: [WinDuel] Zadaje celowi 5 pkt obrażeń Poczytalności i odzyskuje 10 pkt HP
466. [Umiejętność wroga [9008802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 1
467. [Umiejętność wroga [9008803] (ulepszenie 1) — nazwa] 공포 수확
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].name
   limit: do 40 znaków
   EN: Reap Horror
   PL: Żniwa grozy
468. [Umiejętność wroga [9008803] (ulepszenie 1) — opis] 대상의 정신력이 20미만이면, 이 공격의 체력 회복량 20% 추가 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s SP is below 20, heal 20% more HP from this attack
   PL: Jeśli Poczytalność celu jest poniżej 20, leczenie HP z tego ataku +20%
469. [Umiejętność wroga [9008803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 대상의 정신력 피해 3
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Deal 3 SP damage
   PL: [OnSucceedAttackTail] Zadaje celowi 3 pkt obrażeń Poczytalności
470. [Umiejętność wroga [9008803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [9008803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackTail] 대상의 정신력 피해 3
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [9008803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [9008804] (ulepszenie 1) — nazwa] 정신 마비
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008804].levelList[level=1].name
   limit: do 40 znaków
   EN: Paralyze Mind
   PL: Paraliż umysłu
474. [Umiejętność wroga [9008804] (ulepszenie 1) — opis] 대상의 정신력이 -15미만이면, 피해량 +50%
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008804].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target's SP is below -15, deal +50% damage
   PL: Jeśli Poczytalność celu jest poniżej -15: obrażenia +50%
475. [Umiejętność wroga [9008804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 2
476. [Umiejętność wroga [9008804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [9008901] (ulepszenie 1) — nazwa] -... - ..-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008901].levelList[level=1].name
   limit: do 40 znaków
   EN: -... - ..-
   PL: -... - ..-
478. [Umiejętność wroga [9008901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Umiejętność wroga [9008901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [9008902] (ulepszenie 1) — nazwa] -- ... -.-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008902].levelList[level=1].name
   limit: do 40 znaków
   EN: -- ... -.-
   PL: -- ... -.-
481. [Umiejętność wroga [9008902] (ulepszenie 1) — opis] [WinDuel] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Inflict 1 Pallid Noise
   PL: [WinDuel] Nakłada: Blady Szum 1
482. [Umiejętność wroga [9008902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [9008902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 침잠 횟수 3 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +3 Sinking Count
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie (licznik +3)
484. [Umiejętność wroga [9008903] (ulepszenie 1) — nazwa] ...- .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008903].levelList[level=1].name
   limit: do 40 znaków
   EN: ...- .
   PL: ...- .
485. [Umiejętność wroga [9008903] (ulepszenie 1) — opis] 자신을 제외한 살아있는 백화 상태의 아군이 있다면, 아군당 최종 위력 +1
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008903].levelList[level=1].desc
   limit: do 120 znaków
   EN: Final Power +1 for each surviving Pallidified ally (not counting this unit)
   PL: Jeśli żyją inni sojusznicy z efektem Zblaknięcie: moc końcowa +1 za każdego
486. [Umiejętność wroga [9008903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 40%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 40% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 40% zadanych obrażeń
487. [Umiejętność wroga [9008903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 가지고있는 버프 하나를 다음 턴에 자신이 얻음.\n(공격 위력 증가, 신속, 피해량 증가, <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</link></u></color>에 한함)
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <sprite name="Protection">, <color=#f8c200>, <u>, <link="Protection">, </link>, </u>, </color>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Copy one of the buffs currently applied to the target. Gain the copied buff next turn.\n(Limited to: Attack Power Up, Haste, Damage Up, and <sprite name="Protection"><color=#f8c200><u><link="Protection">Protection</link></u></color>)
   PL: [OnSucceedAttack] W następnej turze zyskuje 1 z pozytywnych efektów celu.\n(Tylko: Wzrost Mocy Ataku, Przyspieszenie, Wzrost Obrażeń, <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochrona</link></u></color>)
488. [Umiejętność wroga [9008903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 40%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9008903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [9009001] (ulepszenie 1) — nazwa] ..-. .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009001].levelList[level=1].name
   limit: do 40 znaków
   EN: ..-. .
   PL: ..-. .
490. [Umiejętność wroga [9009001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność wroga [9009001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność wroga [9009002] (ulepszenie 1) — nazwa] ..-. . --
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009002].levelList[level=1].name
   limit: do 40 znaków
   EN: ..-. . --
   PL: ..-. . --
493. [Umiejętność wroga [9009002] (ulepszenie 1) — opis] [WinDuel] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009002].levelList[level=1].desc
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność wroga [9009002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność wroga [9009002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 침잠 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [9009003] (ulepszenie 1) — nazwa] .-.. -
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009003].levelList[level=1].name
   limit: do 40 znaków
   EN: .-.. -
   PL: .-.. -
497. [Umiejętność wroga [9009003] (ulepszenie 1) — opis] [WinDuel] 자신을 제외한 살아있는 백화 상태의 아군 수당 대상의 정신력 피해 1
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009003].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 1 SP damage to target for each surviving Pallidified ally (not counting this unit)
   PL: [WinDuel] Zadaje celowi 1 pkt obrażeń Poczytalności za każdego innego żywego sojusznika z efektem Zblaknięcie
498. [Umiejętność wroga [9009003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 40%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Umiejętność wroga [9009003] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상이 가지고있는 버프 하나를 다음 턴에 자신이 얻음.\n(공격 위력 증가, 신속, 피해량 증가, <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</link></u></color>에 한함)
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <sprite name="Protection">, <color=#f8c200>, <u>, <link="Protection">, </link>, </u>, </color>, \n
   EN: Copy one of the buffs currently applied to the target. Gain the copied buff next turn.\n(Limited to: Attack Power Up, Haste, Damage Up, and <sprite name="Protection"><color=#f8c200><u><link="Protection">Protection</link></u></color>)
   PL: W następnej turze zyskuje 1 z pozytywnych efektów celu.\n(Tylko: Wzrost Mocy Ataku, Przyspieszenie, Wzrost Obrażeń, <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochrona</link></u></color>)
500. [Umiejętność wroga [9009003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 40%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Umiejętność wroga [9009101] (ulepszenie 1) — nazwa] -... .…
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].name
   limit: do 40 znaków
   EN: -... .…
   PL: -... .…
502. [Umiejętność wroga [9009101] (ulepszenie 1) — opis] 대상에게 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</link></u></color>이 있다면, 체력 회복 효과가 체력이 가장 낮은 백화 상태의 아군 1명에게 같이 적용됨
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Sinking">, <color=#e30000>, <u>, <link="Sinking">, </link>, </u>, </color>
   EN: If target has <sprite name="Sinking"><color=#e30000><u><link="Sinking">Sinking</link></u></color>, the HP heal effect also applies to 1 other Pallidified ally with the lowest SP
   PL: Jeśli cel ma efekt <sprite name="Sinking"><color=#e30000><u><link="Sinking">Zatonięcie</link></u></color>, leczenie HP działa też na 1 sojusznika z efektem Zblaknięcie z najniższym HP
503. [Umiejętność wroga [9009101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [9009101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 침잠 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Sinking
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie 1
505. [Umiejętność wroga [9009101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność wroga [9009101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 침잠 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność wroga [9009102] (ulepszenie 1) — nazwa] .--- .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009102].levelList[level=1].name
   limit: do 40 znaków
   EN: .--- .
   PL: .--- .
508. [Umiejętność wroga [9009102] (ulepszenie 1) — opis] 대상에게 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</link></u></color>이 있다면, 체력 회복 효과가 체력이 가장 낮은 백화 상태의 아군 1명에게 같이 적용됨
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009102].levelList[level=1].desc
   (powtórzenie elementu 502 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Umiejętność wroga [9009102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 체력 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [9009102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 창백한 소음 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Pallid Noise
   PL: [OnSucceedAttack] Nakłada: Blady Szum 2
511. [Umiejętność wroga [9009103] (ulepszenie 1) — nazwa] -. .…
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009103].levelList[level=1].name
   limit: do 40 znaków
   EN: -. .…
   PL: -. .…
512. [Umiejętność wroga [9009103] (ulepszenie 1) — opis] [WhenUse] 대상에게 <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">창백한 소음</link></u></color>이 있을 때, 자신을 제외한 체력이 가장 낮은 백화 상태의 아군 체력 30 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="AaCePbBa">, <color=#e30000>, <u>, <link="AaCePbBa">, </link>, </u>, </color>, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">Pallid Noise</link></u></color>, all other Pallidified allies heal 30 HP
   PL: [WhenUse] Jeśli cel ma efekt <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">Blady Szum</link></u></color>, inny sojusznik z efektem Zblaknięcie z najniższym HP odzyskuje 30 pkt HP
513. [Umiejętność wroga [9009103] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상이 가지고있는 버프 하나를 다음 턴에 자신이 얻음.\n(공격 위력 증가, 신속, 피해량 증가, <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</link></u></color>에 한함)
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Umiejętność wroga [9009103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 체력 20 회복
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20 HP on self
   PL: [OnSucceedAttack] Odzyskuje 20 pkt HP
515. [Umiejętność wroga [9009201] (ulepszenie 1) — nazwa] -- . -.-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009201].levelList[level=1].name
   limit: do 40 znaków
   EN: -- . -.-
   PL: -- . -.-
516. [Umiejętność wroga [9009201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 3
517. [Umiejętność wroga [9009201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [9009202] (ulepszenie 1) — nazwa] -... .-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009202].levelList[level=1].name
   limit: do 40 znaków
   EN: -... .-
   PL: -... .-
519. [Umiejętność wroga [9009202] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 자신을 제외한 무작위 아군 1명에게 보호 1 부여. 대상이 백화 상태면 추가로 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009202].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Protection to 1 other random ally next turn. If the ally is a Pallidified ally, apply 1 additional Protection.
   PL: [WhenUse] Nakłada na następną turę na 1 losowego innego sojusznika: Ochrona 1. Jeśli ma efekt Zblaknięcie, nakłada o 1 więcej
520. [Umiejętność wroga [9009202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 4 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +4 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +4)
521. [Umiejętność wroga [9009203] (ulepszenie 1) — nazwa] -.-. ..-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].name
   limit: do 40 znaków
   EN: -.-. ..-
   PL: -.-. ..-
522. [Umiejętność wroga [9009203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
523. [Umiejętność wroga [9009203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 횟수 2 감소
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reduce Tremor Count by 2
   PL: [OnSucceedAttack] Licznik Drżenia -2
524. [Umiejętność wroga [9009203] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Pallid Noise
   PL: [OnSucceedAttack] Nakłada: Blady Szum 1
525. [Umiejętność wroga [9009203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 10 부여, 파열 횟수 4 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture and +4 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 10 (licznik +4)
526. [Umiejętność wroga [9009204] (ulepszenie 1) — nazwa] .--. .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009204].levelList[level=1].name
   limit: do 40 znaków
   EN: .--. .
   PL: .--. .
527. [Umiejętność wroga [9009204] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 자신을 제외한 백화 상태의 아군 2명당 보호 1 얻음\n보호막이 있는 동안 피격 시 공격자에게 진동 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009204].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 1 Protection for every 2 Pallidified ally (not counting this unit)\nWhen attacked while this unit has Shield, inflict 1 Tremor to the attacker
   PL: [StartBattle] W następnej turze za każdych 2 innych sojuszników z efektem Zblaknięcie zyskuje Ochronę 1\nPo przyjęciu ciosu, gdy ma Tarczę, nakłada na atakującego: Drżenie 1
528. [Umiejętność wroga [9009301] (ulepszenie 1) — nazwa] ..-. .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009301].levelList[level=1].name
   (powtórzenie elementu 489 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Umiejętność wroga [9009301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방어 레벨 감소 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Defense Level Down
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Obrony 2
530. [Umiejętność wroga [9009302] (ulepszenie 1) — nazwa] .-.. .
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009302].levelList[level=1].name
   limit: do 40 znaków
   EN: .-.. .
   PL: .-.. .
531. [Umiejętność wroga [9009302] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 자신을 제외한 무작위 백화 상태의 아군 1명에게 피해량 증가 1을 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Damage Up to 1 other random Pallidified ally next turn
   PL: [WhenUse] Nakłada na następną turę na 1 losowego innego sojusznika z efektem Zblaknięcie: Wzrost Obrażeń 1
532. [Umiejętność wroga [9009302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 2
533. [Umiejętność wroga [9009302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Pallid Noise
   PL: [OnSucceedAttackHead] Nakłada: Blady Szum 1
534. [Umiejętność wroga [9009303] (ulepszenie 1) — nazwa] .-.. .-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009303].levelList[level=1].name
   limit: do 40 znaków
   EN: .-.. .-
   PL: .-.. .-
535. [Umiejętność wroga [9009303] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 자신을 포함한 백화 상태의 무작위 아군 1명에게 공격 위력 증가 1을 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Damage Up to 1 random Pallidified ally next turn
   PL: [WhenUse] Nakłada na następną turę na 1 losowego sojusznika z efektem Zblaknięcie (wliczając siebie): Wzrost Mocy Ataku 1
536. [Umiejętność wroga [9009303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방어 레벨 감소 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [9009303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [9009303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 방어 레벨 감소 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [9009401] (ulepszenie 1) — nazwa] --. . ...-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009401].levelList[level=1].name
   limit: do 40 znaków
   EN: --. . ...-
   PL: --. . ...-
540. [Umiejętność wroga [9009401] (ulepszenie 1) — opis] 대상에게 <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">창백한 소음</link></u></color>이 있을 때, 자신을 제외한 살아있는 아군당 대상의 정신력 피해 1
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="AaCePbBa">, <color=#e30000>, <u>, <link="AaCePbBa">, </link>, </u>, </color>
   EN: If target has <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">Pallid Noise</link></u></color>, deal 1 SP damage to target for every other surviving ally
   PL: Jeśli cel ma efekt <sprite name="AaCePbBa"><color=#e30000><u><link="AaCePbBa">Blady Szum</link></u></color>, zadaje celowi 1 pkt obrażeń Poczytalności za każdego innego żywego sojusznika
541. [Umiejętność wroga [9009401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Umiejętność wroga [9009401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Umiejętność wroga [9009402] (ulepszenie 1) — nazwa] ...- …
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009402].levelList[level=1].name
   limit: do 40 znaków
   EN: ...- …
   PL: ...- …
544. [Umiejętność wroga [9009402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Umiejętność wroga [9009402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [9009402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Umiejętność wroga [9009403] (ulepszenie 1) — nazwa] .--. .... -
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009403].levelList[level=1].name
   limit: do 40 znaków
   EN: .--. .... -
   PL: .--. .... -
548. [Umiejętność wroga [9009403] (ulepszenie 1) — opis] [WinDuel] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009403].levelList[level=1].desc
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność wroga [9009403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 4
550. [Umiejętność wroga [9009403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Umiejętność wroga [9009404] (ulepszenie 1) — nazwa] -.- -
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009404].levelList[level=1].name
   limit: do 40 znaków
   EN: -.- -
   PL: -.- -
552. [Umiejętność wroga [9009404] (ulepszenie 1) — opis] 보호막이 남았을 때 피격 시 대상에게 창백한 소음 1 부여\n[EndBattle] 보호막이 남았을 때, 다음 턴에 호흡 3을 얻음.
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009404].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: When attacked while this unit has Shield, inflict 1 Pallid Noise to the target\n[EndBattle] If this unit has Shield, gain 3 Poise next turn
   PL: Po przyjęciu ciosu, gdy została Tarcza, nakłada na cel: Blady Szum 1\n[EndBattle] Jeśli została Tarcza, zyskuje na następną turę: Oddech 3.
553. [Umiejętność wroga [9009501] (ulepszenie 1) — nazwa] .--. -
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009501].levelList[level=1].name
   limit: do 40 znaków
   EN: .--. -
   PL: .--. -
554. [Umiejętność wroga [9009501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność wroga [9009501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [9009502] (ulepszenie 1) — nazwa] .-.. - ..-
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009502].levelList[level=1].name
   limit: do 40 znaków
   EN: .-.. - ..-
   PL: .-.. - ..-
557. [Umiejętność wroga [9009502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [9009502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [9009502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 감소 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [9009502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [9009503] (ulepszenie 1) — nazwa] -- .... -
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].name
   limit: do 40 znaków
   EN: -- .... -
   PL: -- .... -
562. [Umiejętność wroga [9009503] (ulepszenie 1) — opis] [WhenUse] 아군이 살아있다면, 1명당 보호 1을 얻음. (최대 3)
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Protection for every surviving ally. (Max 3)
   PL: [WhenUse] Zyskuje Ochronę 1 za każdego żywego sojusznika. (maks. 3)
563. [Umiejętność wroga [9009503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 보호 2 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Umiejętność wroga [9009503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [9009503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 보호 2 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 317 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [9009503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 4 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Bleed next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Krwawienie 4
567. [Umiejętność wroga [9009504] (ulepszenie 1) — nazwa] -.- ..
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009504].levelList[level=1].name
   limit: do 40 znaków
   EN: -.- ..
   PL: -.- ..
568. [Umiejętność wroga [9009504] (ulepszenie 1) — opis] [WhenUse] 보호 2 얻음\n보호막이 남았을 때 피격 시 대상에게 창백한 소음 1 부여\n[EndBattle] 자신의 체력을 남은 보호막의 2배만큼 회복함.
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009504].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] Gain 2 Protection\nWhen attacked while this unit has Shield, inflict 1 Pallid Noise to the target\n[EndBattle] Heal HP by x2 of the remaining Shield HP.
   PL: [WhenUse] Zyskuje: Ochrona 2\nPo przyjęciu ciosu, gdy została Tarcza, nakłada na cel: Blady Szum 1\n[EndBattle] Odzyskuje HP równe dwukrotności pozostałej Tarczy.
569. [Umiejętność wroga [9009601] (ulepszenie 1) — nazwa] 명치 후리기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009601].levelList[level=1].name
   limit: do 40 znaków
   EN: Right in the Solar Plexus
   PL: Prosto w splot słoneczny
570. [Umiejętność wroga [9009601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 1
571. [Umiejętność wroga [9009602] (ulepszenie 1) — nazwa] 기억한다!
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009602].levelList[level=1].name
   limit: do 40 znaków
   EN: We Remember!
   PL: Pamiętamy!
572. [Umiejętność wroga [9009602] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 1 Damage Up next turn
   PL: [DefeatDuel] Zyskuje na następną turę: Wzrost Obrażeń 1
573. [Umiejętność wroga [9009602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Umiejętność wroga [9009602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 웨이브동안 죽은 중지 소속 아군 수만큼 추가 고정 피해
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal additional fixed damage equal to the number of the Middle allies killed during this wave
   PL: [OnSucceedAttack] Dodatkowe stałe obrażenia równe liczbie sojuszników Środkowego Palca poległych w tej fali
575. [Umiejętność wroga [9009603] (ulepszenie 1) — nazwa] 머리 으깨기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009603].levelList[level=1].name
   limit: do 40 znaków
   EN: Skull Crushing
   PL: Miażdżenie czaszki
576. [Umiejętność wroga [9009603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Mocy Ataku 1
577. [Umiejętność wroga [9009603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Umiejętność wroga [9009604] (ulepszenie 1) — nazwa] 새길 준비
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009604].levelList[level=1].name
   limit: do 40 znaków
   EN: Ready to Write
   PL: Gotowi do wyrycia
579. [Umiejętność wroga [9009604] (ulepszenie 1) — opis] [EndBattle] 보호막이 남아있으면 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] If this unit has Shield, gain 1 Attack Power Up next turn
   PL: [EndBattle] Jeśli została Tarcza, zyskuje na następną turę: Wzrost Mocy Ataku 1
580. [Umiejętność wroga [9009605] (ulepszenie 1) — nazwa] 앙갚음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009605].levelList[level=1].name
   limit: do 40 znaków
   EN: Vengeance
   PL: Odwet
581. [Umiejętność wroga [9009605] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009605].levelList[level=1].desc
   (powtórzenie elementu 572 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [9009605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [9009605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] 8만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Raise Stagger Threshold by 8
   PL: [OnSucceedAttackTail] Obrażenia przełamania: 8
584. [Umiejętność wroga [9009606] (ulepszenie 1) — nazwa] 배로 갚기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009606].levelList[level=1].name
   limit: do 40 znaków
   EN: Multifold Retribution
   PL: Oddać z nawiązką
585. [Umiejętność wroga [9009606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 30만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30
   PL: [OnSucceedAttack] Obrażenia przełamania: 30
586. [Umiejętność wroga [9009606] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 20만큼 고정 체력 피해
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009606].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 20 fixed HP damage
   PL: [OnSucceedAttack] Zadaje 20 pkt stałych obrażeń HP
587. [Umiejętność wroga [9009606] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 다음 턴에 마비 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009606].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 3
588. [Umiejętność wroga [9009701] (ulepszenie 1) — nazwa] 명치 후리기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009701].levelList[level=1].name
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [9009701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Umiejętność wroga [9009702] (ulepszenie 1) — nazwa] 새겨라!
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009702].levelList[level=1].name
   limit: do 40 znaków
   EN: Write Their Sins!
   PL: Wyryjcie to!
591. [Umiejętność wroga [9009702] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009702].levelList[level=1].desc
   (powtórzenie elementu 572 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [9009702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 감소 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [9009702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 웨이브동안 죽은 중지 소속 아군 수만큼 추가 고정 피해
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 574 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [9009703] (ulepszenie 1) — nazwa] 머리 터트리기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009703].levelList[level=1].name
   limit: do 40 znaków
   EN: Skull Bursting
   PL: Rozsadzenie czaszki
595. [Umiejętność wroga [9009703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 더하기 코인 약화1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Plus Coin Drop next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Osłabienie Monet Dodatnich 1
596. [Umiejętność wroga [9009703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 더하기 코인 약화1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Plus Coin Drop next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Osłabienie Monet Dodatnich 1
597. [Umiejętność wroga [9009704] (ulepszenie 1) — nazwa] 새길 준비
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009704].levelList[level=1].name
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [9009704] (ulepszenie 1) — opis] 보호막이 전부 소진되면, 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009704].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit's Shield is fully depleted, gain 1 Attack Power Up next turn
   PL: Gdy cała Tarcza się wyczerpie, zyskuje na następną turę: Wzrost Mocy Ataku 1
599. [Umiejętność wroga [9009705] (ulepszenie 1) — nazwa] 앙갚음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009705].levelList[level=1].name
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [9009705] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009705].levelList[level=1].desc
   (powtórzenie elementu 572 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [9009705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [9009705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] 8만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [9009706] (ulepszenie 1) — nazwa] 배로 갚기
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009706].levelList[level=1].name
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [9009706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 30만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [9009706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 20만큼 고정 체력 피해
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [9009706] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009706].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p2] Pasywka wroga: Passives_Enemy-a1c5p2
- plik gry: `Passives_Enemy-a1c5p2.json`

607. [[a1c5p2] Pasywka wroga [9008801] — nazwa] 형용할 수 없는 형체
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008801].name
   limit: do 40 znaków
   EN: Ineffable Shape
   PL: Nieopisany kształt
608. [[a1c5p2] Pasywka wroga [9008801] — opis] 교전 중 사망시 자신을 마지막으로 공격한 인격의 정신력 피해 10
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008801].desc
   limit: do 120 znaków
   EN: When killed in combat, deal 10 SP damage to the unit that attacked it last
   PL: Po śmierci w walce zadaje 10 pkt obrażeń Poczytalności Tożsamości, która ostatnia zaatakowała tę jednostkę
609. [[a1c5p2] Pasywka wroga [9008901] — nazwa] 백화
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008901].name
   limit: do 40 znaków
   EN: Pallidification
   PL: Zblaknięcie
610. [[a1c5p2] Pasywka wroga [9008901] — opis] 매 턴마다 자신을 제외한 살아있는 백화인 아군당 자신의 공격 레벨과 방어 레벨이 2씩 증가한다.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008901].desc
   limit: do 130 znaków
   EN: Gain 2 Offense Level and Defense Level for every living Pallidified ally (not counting this unit)
   PL: Co turę za każdego innego żywego sojusznika z efektem Zblaknięcie własny poziom ataku i poziom obrony rosną o 2.
611. [[a1c5p2] Pasywka wroga [9008902] — nazwa] 덮쳐오는 부정
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008902].name
   limit: do 40 znaków
   EN: Crashing Filth
   PL: Nadciągająca nieczystość
612. [[a1c5p2] Pasywka wroga [9008902] — opis] 전체 체력의 10%만큼 남았을 경우, 적중 시 정신력 피해 20을 입히고 다음 턴에 창백한 소음 1을 부여한 뒤, 사망함.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008902].desc
   limit: do 120 znaków
   EN: At 10% of Max HP, inflict 20 SP damage On Hit, inflict 1 Pallid Noise next turn, then dies.
   PL: Gdy zostanie 10% HP, przy trafieniu zadaje 20 pkt obrażeń Poczytalności, nakłada na następną turę: Blady Szum 1, po czym ginie.
613. [[a1c5p2] Pasywka wroga [9008903] — nazwa] 퍼져가는 불결
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008903].name
   limit: do 40 znaków
   EN: Spreading Flames
   PL: Szerzący się brud
614. [[a1c5p2] Pasywka wroga [9008903] — opis] 턴 종료 시 백화 상태의 아군이 있을 때, 자신을 제외한 백화 상태 아군 수만큼 정신력 20이상의 모든 적 정신력 감소
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008903].desc
   limit: do 210 znaków
   EN: If there are surviving Pallidified allies at Turn End, all enemies with 20 or more SP lose 1 SP for every surviving Pallidified ally (not counting this unit)
   PL: Na koniec tury, jeśli są sojusznicy z efektem Zblaknięcie, Poczytalność wszystkich wrogów z co najmniej 20 Poczytalności maleje o liczbę innych sojuszników z efektem Zblaknięcie
615. [[a1c5p2] Pasywka wroga [9009001] — nazwa] 퍼져가는 불결
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009001].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [[a1c5p2] Pasywka wroga [9009001] — opis] 턴 종료 시 백화 상태의 아군이 있을 때, 자신을 제외한 백화 상태 아군 수만큼 정신력 20이상의 모든 적 정신력 감소
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009001].desc
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [[a1c5p2] Pasywka wroga [9009101] — nazwa] 응어리 치유
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009101].name
   limit: do 40 znaków
   EN: Healing Resentment
   PL: Ukojenie zadry
618. [[a1c5p2] Pasywka wroga [9009101] — opis] 턴 종료 시 백화 상태의 아군이 있을 때, 자신을 제외한 모든 백화 상태 아군을 (자신을 제외한 백화 상태 아군 수 * 3)만큼 체력 회복
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009101].desc
   limit: do 170 znaków
   EN: If there are surviving Pallidified allies at Turn End, all other Pallidified allies heal (# of other Pallidified allies * 3) HP
   PL: Na koniec tury, jeśli są sojusznicy z efektem Zblaknięcie, wszyscy inni sojusznicy z efektem Zblaknięcie odzyskują HP równe (liczba innych sojuszników z efektem Zblaknięcie x 3)
619. [[a1c5p2] Pasywka wroga [9009201] — nazwa] 쌓여가는 유기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009201].name
   limit: do 40 znaków
   EN: Cumulating Organic Material
   PL: Nawarstwiająca się materia organiczna
620. [[a1c5p2] Pasywka wroga [9009201] — opis] 자신을 제외한 살아있는 아군당 자신의 방어 레벨이 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009201].desc
   limit: do 120 znaków
   EN: Defense Level +1 for every surviving ally (not counting this unit)
   PL: Poziom obrony +1 za każdego innego żywego sojusznika
621. [[a1c5p2] Pasywka wroga [9009202] — nazwa] 붕괴한 무기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009202].name
   limit: do 50 znaków
   EN: Disintegrating Inorganic Material
   PL: Rozpadająca się materia nieorganiczna
622. [[a1c5p2] Pasywka wroga [9009202] — opis] 아군이 죽었다면, 다음 턴에 취약 1 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009202].desc
   limit: do 120 znaków
   EN: Gain 1 Fragile next turn if an ally dies
   PL: Gdy zginie sojusznik, zyskuje na następną turę: Podatność 1
623. [[a1c5p2] Pasywka wroga [9009301] — nazwa] 얽혀있는 유기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009301].name
   limit: do 40 znaków
   EN: Intertwined Organic Material
   PL: Splątana materia organiczna
624. [[a1c5p2] Pasywka wroga [9009301] — opis] 자신을 제외한 살아있는 아군당 자신의 공격 레벨이 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009301].desc
   limit: do 120 znaków
   EN: Offense Level +1 for every surviving ally (not counting this unit)
   PL: Poziom ataku +1 za każdego innego żywego sojusznika
625. [[a1c5p2] Pasywka wroga [9009302] — nazwa] 헤쳐진 무기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009302].name
   limit: do 40 znaków
   EN: Scattered Inorganic Material
   PL: Rozproszona materia nieorganiczna
626. [[a1c5p2] Pasywka wroga [9009302] — opis] 아군이 죽었다면, 다음 턴에 공격 위력 감소 1 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009302].desc
   limit: do 120 znaków
   EN: Gain 1 Attack Power Down next turn if an ally dies
   PL: Gdy zginie sojusznik, zyskuje na następną turę: Spadek Mocy Ataku 1
627. [[a1c5p2] Pasywka wroga [9009401] — nazwa] 유기적인 호흡
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009401].name
   limit: do 40 znaków
   EN: Organic Breathing
   PL: Organiczny oddech
628. [[a1c5p2] Pasywka wroga [9009401] — opis] 자신의 공격으로 적을 처치했다면, 다음 턴에 모든 백화 상태의 아군에게 호흡 5 부여. 호흡 횟수 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009401].desc
   limit: do 130 znaków
   EN: If this unit dealt the final blow, apply 5 Poise to all Pallidified allies. Apply 1 Poise Count
   PL: Po zabiciu wroga własnym atakiem nakłada na następną turę na wszystkich sojuszników z efektem Zblaknięcie: Oddech 5 (licznik +1)
629. [[a1c5p2] Pasywka wroga [9009501] — nazwa] 유기적인 경화
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009501].name
   limit: do 40 znaków
   EN: Organic Hardening
   PL: Organiczne stwardnienie
630. [[a1c5p2] Pasywka wroga [9009501] — opis] 자신의 공격으로 적을 처치했다면, 다음 턴에 모든 아군에게 보호 1, 방어 레벨 증가 2 부여
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009501].desc
   limit: do 120 znaków
   EN: If this unit dealt the final blow, apply 1 Protection and 2 Defense Level Up to all allies.
   PL: Po zabiciu wroga własnym atakiem nakłada na następną turę na wszystkich sojuszników: Ochrona 1, Wzrost Poziomu Obrony 2
631. [[a1c5p2] Pasywka wroga [9009601] — nazwa] 원한 문신
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009601].name
   limit: do 40 znaków
   EN: Vengeance Tattoo
   PL: Tatuaż Zemsty
632. [[a1c5p2] Pasywka wroga [9009601] — opis] 이번 전투에서 중지 소속 아군이 사망할 때마다 공격 레벨 증가 1을 얻음 (최대 5)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009601].desc
   limit: do 120 znaków
   EN: Every time a Middle ally is killed in this encounter, gain 1 Offense Level Up (Max 5)
   PL: Za każdym razem, gdy w tej walce ginie sojusznik Środkowego Palca, zyskuje Wzrost Poziomu Ataku 1 (maks. 5)
633. [[a1c5p2] Pasywka wroga [9009602] — nazwa] 사소한 원한
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009602].name
   limit: do 40 znaków
   EN: Little Vengeance
   PL: Drobna uraza
634. [[a1c5p2] Pasywka wroga [9009602] — opis] 합 패배시 다음 턴에 빼기 코인 강화 1얻음 (턴 당 최대 2번)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009602].desc
   limit: do 120 znaków
   EN: Upon Clash Lose, gain 1 Minus Coin Boost next turn (2 times per turn)
   PL: Po przegranym starciu zyskuje na następną turę: Wzmocnienie Monet Ujemnych 1 (maks. 2 razy na turę)
635. [[a1c5p2] Pasywka wroga [9009603] — nazwa] 배로 갚기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009603].name
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [[a1c5p2] Pasywka wroga [9009603] — opis] 체력이 20%이하일 때, 배로 갚기를 사용한다. (웨이브당 한 번)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009603].desc
   limit: do 120 znaków
   EN: Use "Multifold Retribution' at 20% or less HP. (Once per wave)
   PL: Przy HP 20% lub mniej używa ‘Oddać z nawiązką’. (raz na falę)
637. [[a1c5p2] Pasywka wroga [9009604] — nazwa] 의리 사슬
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009604].name
   limit: do 40 znaków
   EN: Chains of Loyalty
   PL: Łańcuch lojalności
638. [[a1c5p2] Pasywka wroga [9009604] — opis] 중지 소속 아군 사망 시 다음 턴에 더하기 코인 강화 1을 얻음.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009604].desc
   limit: do 120 znaków
   EN: When a Middle ally is killed, gain 1 Plus Coin Boost next turn.
   PL: Gdy zginie sojusznik Środkowego Palca, zyskuje na następną turę: Wzmocnienie Monet Dodatnich 1.
639. [[a1c5p2] Pasywka wroga [809901] — nazwa] 작은 형님
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809901].name
   limit: do 40 znaków
   EN: The Big Brother
   PL: Starszy Brat
640. [[a1c5p2] Pasywka wroga [809901] — opis] 턴 시작 시 자신을 포함한 모든 아군의 정신력 10 회복
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809901].desc
   limit: do 120 znaków
   EN: All allies heal 10 SP at Turn Start
   PL: Na początku tury wszyscy sojusznicy (wliczając siebie) odzyskują 10 pkt Poczytalności
641. [[a1c5p2] Pasywka wroga [809902] — nazwa] 의리 사슬
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809902].name
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [[a1c5p2] Pasywka wroga [809902] — opis] 중지 소속 아군 사망 시 다음 턴에 더하기 코인 강화 1을 얻음. (최대 2)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809902].desc
   limit: do 120 znaków
   EN: When an ally from the Middle is killed, gain 1 Plus Coin Boost next turn. (Max 2)
   PL: Gdy zginie sojusznik Środkowego Palca, zyskuje na następną turę: Wzmocnienie Monet Dodatnich 1. (maks. 2)
643. [[a1c5p2] Pasywka wroga [809903] — nazwa] 위압
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809903].name
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [[a1c5p2] Pasywka wroga [809903] — opis] 자신을 공격한 대상이 스킬 피해로 자신에게 체력 피해를 12 이상 입히지 못한 경우, 대상의 정신력 10 감소
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809903].desc
   limit: do 150 znaków
   EN: If an enemy that attacked this unit fails to deal more than 12 HP damage with their Skill, the enemy loses 10 SP
   PL: Jeśli atakujący nie zada tej jednostce co najmniej 12 obrażeń HP obrażeniami umiejętności, jego Poczytalność -10
645. [[a1c5p2] Pasywka wroga [809904] — nazwa] 머리 털기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809904].name
   limit: do 40 znaków
   EN: Brush it Off
   PL: Otrząsnąć się
646. [[a1c5p2] Pasywka wroga [809904] — opis] 패닉 상태가 되면, 다음 턴 시작 시 패닉 상태를 해제하고, 정신력이 0으로 초기화 됨.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809904].desc
   limit: do 120 znaków
   EN: When in panic, recover from panic at the start of the next turn and reset SP to 0.
   PL: Gdy wpadnie w panikę, na początku następnej tury panika ustaje, a Poczytalność wraca do 0.
647. [[a1c5p2] Pasywka wroga [809905] — nazwa] 퍼석해져버린 머리
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809905].name
   limit: do 40 znaków
   EN: In the World of Bristly
   PL: Spierzchnięta czupryna
648. [[a1c5p2] Pasywka wroga [809905] — opis] 합에서 3회 패배하면, 다음 턴에 방어 레벨 감소 6를 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809905].desc
   limit: do 120 znaków
   EN: Gain 6 Defense Level Down next turn after losing a Clash 3 times
   PL: Po 3 przegranych starciach zyskuje na następną turę: Spadek Poziomu Obrony 6
649. [[a1c5p2] Pasywka wroga [9008904] — opis] 정신력이 -20인 상태로 전투에 참전함.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008904].desc
   limit: do 120 znaków
   EN: Begins encounter with -20 SP.
   PL: Przystępuje do walki z Poczytalnością -20.

## [a1c5p3] Wróg / część: Enemies-a1c5p3
- plik gry: `Enemies-a1c5p3.json`

650. [[a1c5p3] Wróg / część [8100] — nazwa] 살갗 예언자
   źródło: Enemies-a1c5p3.json :: dataList[id=8100].name
   limit: do 40 znaków
   EN: Skin Prophet
   PL: Prorok ze Skóry
651. [[a1c5p3] Wróg / część [8100] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8100].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [[a1c5p3] Wróg / część [810001] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810001].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [[a1c5p3] Wróg / część [810001] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810001].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [[a1c5p3] Wróg / część [8107] — nazwa] 촛불
   źródło: Enemies-a1c5p3.json :: dataList[id=8107].name
   limit: do 40 znaków
   EN: Candle
   PL: Świeca
655. [[a1c5p3] Wróg / część [8107] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8107].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [[a1c5p3] Wróg / część [810701] — nazwa] 촛불
   źródło: Enemies-a1c5p3.json :: dataList[id=810701].name
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [[a1c5p3] Wróg / część [810701] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810701].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [[a1c5p3] Wróg / część [8102] — nazwa] 꿈먹는 탁류
   źródło: Enemies-a1c5p3.json :: dataList[id=8102].name
   limit: do 40 znaków
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny
659. [[a1c5p3] Wróg / część [8102] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8102].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [[a1c5p3] Wróg / część [810201] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810201].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[a1c5p3] Wróg / część [810201] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810201].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [[a1c5p3] Wróg / część [810202] — nazwa] 형광등
   źródło: Enemies-a1c5p3.json :: dataList[id=810202].name
   limit: do 40 znaków
   EN: Fluorescence
   PL: Jarzeniówka
663. [[a1c5p3] Wróg / część [810202] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810202].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [[a1c5p3] Wróg / część [8108] — nazwa] 표류물
   źródło: Enemies-a1c5p3.json :: dataList[id=8108].name
   limit: do 40 znaków
   EN: Flotsam
   PL: Rozbitek
665. [[a1c5p3] Wróg / część [8108] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8108].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [[a1c5p3] Wróg / część [810801] — nazwa] 표류물
   źródło: Enemies-a1c5p3.json :: dataList[id=810801].name
   (powtórzenie elementu 664 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [[a1c5p3] Wróg / część [810801] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810801].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [[a1c5p3] Wróg / część [8101] — nazwa] 걷는 진주
   źródło: Enemies-a1c5p3.json :: dataList[id=8101].name
   limit: do 40 znaków
   EN: Ambling Pearl
   PL: Wędrowna Perła
669. [[a1c5p3] Wróg / część [8101] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8101].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [[a1c5p3] Wróg / część [810101] — nazwa] 껍질
   źródło: Enemies-a1c5p3.json :: dataList[id=810101].name
   limit: do 40 znaków
   EN: Shell
   PL: Muszla
671. [[a1c5p3] Wróg / część [810101] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810101].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [[a1c5p3] Wróg / część [810102] — nazwa] 진주
   źródło: Enemies-a1c5p3.json :: dataList[id=810102].name
   limit: do 40 znaków
   EN: Pearl
   PL: Perła
673. [[a1c5p3] Wróg / część [810102] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810102].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [[a1c5p3] Wróg / część [8109] — nazwa] 녹색 점액
   źródło: Enemies-a1c5p3.json :: dataList[id=8109].name
   limit: do 40 znaków
   EN: Green Slime
   PL: Zielony Śluz
675. [[a1c5p3] Wróg / część [8109] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8109].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [[a1c5p3] Wróg / część [810901] — nazwa] 녹색 점액
   źródło: Enemies-a1c5p3.json :: dataList[id=810901].name
   (powtórzenie elementu 674 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[a1c5p3] Wróg / część [810901] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810901].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [[a1c5p3] Wróg / część [8103] — nazwa] ???
   źródło: Enemies-a1c5p3.json :: dataList[id=8103].name
   limit: do 40 znaków
   EN: ???
   PL: ???
679. [[a1c5p3] Wróg / część [8103] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8103].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [[a1c5p3] Wróg / część [810301] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810301].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [[a1c5p3] Wróg / część [810301] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810301].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [[a1c5p3] Wróg / część [81032] — nazwa] ???
   źródło: Enemies-a1c5p3.json :: dataList[id=81032].name
   (powtórzenie elementu 678 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [[a1c5p3] Wróg / część [81032] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=81032].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [[a1c5p3] Wróg / część [8110] — nazwa] 눈이 먼 피쿼드타운 주민
   źródło: Enemies-a1c5p3.json :: dataList[id=8110].name
   limit: do 40 znaków
   EN: Blinded Pequod Town Villager
   PL: Oślepiony mieszkaniec Pequod Town
685. [[a1c5p3] Wróg / część [8110] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8110].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [[a1c5p3] Wróg / część [811001] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=811001].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [[a1c5p3] Wróg / część [811001] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=811001].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [[a1c5p3] Wróg / część [8111] — nazwa] 입이 막힌 피쿼드타운 주민
   źródło: Enemies-a1c5p3.json :: dataList[id=8111].name
   limit: do 40 znaków
   EN: Gagged Pequod Town Villager
   PL: Zakneblowany mieszkaniec Pequod Town
689. [[a1c5p3] Wróg / część [8111] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8111].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [[a1c5p3] Wróg / część [811101] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=811101].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [[a1c5p3] Wróg / część [811101] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=811101].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [[a1c5p3] Wróg / część [90098] — nazwa] 눈이 먼 피쿼드타운 주민
   źródło: Enemies-a1c5p3.json :: dataList[id=90098].name
   (powtórzenie elementu 684 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [[a1c5p3] Wróg / część [90098] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=90098].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [[a1c5p3] Wróg / część [90099] — nazwa] 입이 막힌 피쿼드타운 주민
   źródło: Enemies-a1c5p3.json :: dataList[id=90099].name
   (powtórzenie elementu 688 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [[a1c5p3] Wróg / część [90099] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=90099].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [[a1c5p3] Wróg / część [8104] — nazwa] 스타벅
   źródło: Enemies-a1c5p3.json :: dataList[id=8104].name
   limit: do 40 znaków
   EN: Starbuck
   PL: Starbuck
697. [[a1c5p3] Wróg / część [8104] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8104].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [[a1c5p3] Wróg / część [810401] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810401].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [[a1c5p3] Wróg / część [810401] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810401].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [[a1c5p3] Wróg / część [8105] — nazwa] 에이해브
   źródło: Enemies-a1c5p3.json :: dataList[id=8105].name
   limit: do 40 znaków
   EN: Ahab
   PL: Ahab
701. [[a1c5p3] Wróg / część [8105] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8105].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [[a1c5p3] Wróg / część [810501] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810501].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [[a1c5p3] Wróg / część [810501] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810501].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[a1c5p3] Wróg / część [81052] — nazwa] 에이해브
   źródło: Enemies-a1c5p3.json :: dataList[id=81052].name
   (powtórzenie elementu 700 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [[a1c5p3] Wróg / część [81052] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=81052].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [[a1c5p3] Wróg / część [8106] — nazwa] 개화 E.G.O::가스하푼
   źródło: Enemies-a1c5p3.json :: dataList[id=8106].name
   limit: do 50 znaków
   EN: Effloresced E.G.O::GasHarpoon
   PL: Rozkwitłe E.G.O::Harpun Gazowy
707. [[a1c5p3] Wróg / część [8106] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8106].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [[a1c5p3] Wróg / część [810601] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=810601].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [[a1c5p3] Wróg / część [810601] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=810601].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [[a1c5p3] Wróg / część [8112] — nazwa] 퀴케그
   źródło: Enemies-a1c5p3.json :: dataList[id=8112].name
   limit: do 40 znaków
   EN: Queequeg
   PL: Queequeg
711. [[a1c5p3] Wróg / część [8112] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=8112].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [[a1c5p3] Wróg / część [811201] — nazwa] 몸통
   źródło: Enemies-a1c5p3.json :: dataList[id=811201].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [[a1c5p3] Wróg / część [811201] — opis] 부위
   źródło: Enemies-a1c5p3.json :: dataList[id=811201].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [[a1c5p3] Wróg / część [81062] — nazwa] 개화 E.G.O::가스하푼
   źródło: Enemies-a1c5p3.json :: dataList[id=81062].name
   (powtórzenie elementu 706 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [[a1c5p3] Wróg / część [81062] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=81062].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [[a1c5p3] Wróg / część [81063] — nazwa] 개화 E.G.O::가스하푼
   źródło: Enemies-a1c5p3.json :: dataList[id=81063].name
   (powtórzenie elementu 706 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [[a1c5p3] Wróg / część [81063] — opis] 본체
   źródło: Enemies-a1c5p3.json :: dataList[id=81063].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c5p3
- grupa rozdziału/trybu: `a1c5p3` · plik: `Skills_Abnormality-a1c5p3.json`

718. [Umiejętność wroga [810001] (ulepszenie 1) — nazwa] 분열하리라
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810001].levelList[level=1].name
   limit: do 40 znaków
   EN: All Shall Scatter
   PL: Wszystko się rozproszy
719. [Umiejętność wroga [810001] (ulepszenie 1) — opis] 표식 대상 우선 공격
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810001].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes enemies with Marked
   PL: Atakuje najpierw cel z Naznaczeniem
720. [Umiejętność wroga [810001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 켜진 촛불의 수만큼 정신력 피해
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal SP damage by the number of lit Candles
   PL: [OnSucceedAttack] Obrażenia Poczytalności równe liczbie zapalonych świec
721. [Umiejętność wroga [810001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 켜진 촛불의 수만큼 정신력 피해
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 720 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność wroga [810002] (ulepszenie 1) — nazwa] 열망하며...
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].name
   limit: do 40 znaków
   EN: Longing...
   PL: Tęskniąc…
723. [Umiejętność wroga [810002] (ulepszenie 1) — opis] 표식 대상 우선 공격
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].desc
   (powtórzenie elementu 719 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność wroga [810002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 분노 취약 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Wrath Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Gniew 1
725. [Umiejętność wroga [810002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Combustion]이 있다면, 화상 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has [Combustion], inflict 4 Burn
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Combustion], nakłada: Oparzenie 4
726. [Umiejętność wroga [810002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 분노 취약 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Umiejętność wroga [810002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Combustion]이 있다면, 화상 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 725 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Umiejętność wroga [810003] (ulepszenie 1) — nazwa] 9장 2절
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].name
   limit: do 40 znaków
   EN: 9:2
   PL: 9:2
729. [Umiejętność wroga [810003] (ulepszenie 1) — opis] 다음 턴에 모든 촛불을 끔.\n[AaCePcBa]이 있는 대상에게 적중 시 최대 체력의 5%만큼 추가 감소.\n[DefeatDuel] 화상 10 부여. 대상에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBa], [DefeatDuel], [EndBattle]
   znaczenie tagów: [AaCePcBa] = 표식 / Marked; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: Snuffs out all Candles next turn.\nUpon hitting targets with [AaCePcBa], target loses additional 5% of its max HP.\n[DefeatDuel] Inflict 10 Burn. Inflict target with Marked next turn.\n[EndBattle] All Candles heal to max HP.
   PL: W następnej turze gasi wszystkie świece.\nPrzy trafieniu celu z efektem [AaCePcBa] dodatkowo obniża o 5% maks. HP.\n[DefeatDuel] Nakłada: Oparzenie 10. Nakłada na następną turę na cel: Naznaczenie.\n[EndBattle] Wszystkie świece w pełni odzyskują HP
730. [Umiejętność wroga [810003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력을 10%만큼 감소.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target's max HP decreases by 10%.
   PL: [OnSucceedAttack] Maks. HP celu -10%.
731. [Umiejętność wroga [810003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 화상 5 부여, 화상 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Burn and +2 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie 5 (licznik +2)
732. [Umiejętność wroga [810003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력을 10%만큼 감소.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 730 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Umiejętność wroga [810003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 화상 5 부여, 화상 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 731 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [Umiejętność wroga [810004] (ulepszenie 1) — nazwa] 6장 5절
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].name
   limit: do 40 znaków
   EN: 6:5
   PL: 6:5
735. [Umiejętność wroga [810004] (ulepszenie 1) — opis] [CantDuel][CantChangeTarget]\n대상의 피해를 자신이 받음. 다음 턴에 흐트러짐.\n[AaCePcBa]이 없는 무작위 적에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [AaCePcBa], [EndBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [AaCePcBa] = 표식 / Marked; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CantDuel][CantChangeTarget]\nTake damage in the target's place. Get staggered next turn.\nInflict Marked on a random enemy without [AaCePcBa].\n[EndBattle] All Candles heal to max HP
   PL: [CantDuel][CantChangeTarget]\nPrzyjmuje na siebie obrażenia celu. W następnej turze zostaje przełamana.\nNakłada na następną turę na losowego wroga bez efektu [AaCePcBa]: Naznaczenie.\n[EndBattle] Wszystkie świece w pełni odzyskują HP
736. [Umiejętność wroga [810004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 최대 체력을 10%만큼 감소.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] This unit's max HP decreases by 10%.
   PL: [OnSucceedAttack] Własne maks. HP -10%.
737. [Umiejętność wroga [810004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Burn on self
   PL: [OnSucceedAttack] Nakłada na siebie: Oparzenie 10
738. [Umiejętność wroga [810004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 최대 체력을 10%만큼 감소.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 736 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [810004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 737 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [Umiejętność wroga [810005] (ulepszenie 1) — nazwa] 드러낼지어다
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810005].levelList[level=1].name
   limit: do 40 znaków
   EN: All Shall be Revealed
   PL: Wszystko zostanie objawione
741. [Umiejętność wroga [810005] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810005].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
742. [Umiejętność wroga [810005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 분노 취약 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Wrath Fragility
   PL: [OnSucceedAttack] Nakłada: Podatność na Gniew 1
743. [Umiejętność wroga [810006] (ulepszenie 1) — nazwa] 타오를지니
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810006].levelList[level=1].name
   limit: do 40 znaków
   EN: All Shall Burn
   PL: Wszystko spłonie
744. [Umiejętność wroga [810006] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810006].levelList[level=1].desc
   (powtórzenie elementu 741 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Umiejętność wroga [810006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Combustion]이 있다면, 화상 3 부여.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has [Combustion], inflict 3 Burn.
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Combustion], nakłada: Oparzenie 3.
746. [Umiejętność wroga [810701] (ulepszenie 1) — nazwa] 피워진 불씨
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810701].levelList[level=1].name
   limit: do 40 znaków
   EN: Sparked Flame
   PL: Rozniecona iskra
747. [Umiejętność wroga [810701] (ulepszenie 1) — opis] [AaCePcBa]이 있는 대상 우선 공격
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AaCePcBa]
   znaczenie tagów: [AaCePcBa] = 표식 / Marked
   EN: Prioritizes targets with [AaCePcBa]
   PL: Atakuje najpierw cel z efektem [AaCePcBa]
748. [Umiejętność wroga [810701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 6 부여, 화상 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Burn and +2 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie 6 (licznik +2)
749. [Umiejętność wroga [810702] (ulepszenie 1) — nazwa] 꺼지지 않도록
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810702].levelList[level=1].name
   limit: do 40 znaków
   EN: So That It Will Burn
   PL: By nie zgasła
750. [Umiejętność wroga [810702] (ulepszenie 1) — opis] [StartBattle] 보호막 20을 얻음\n보호막이 모두 소진되면, 다음 턴에 불이 꺼진다.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 20 Shield\nSnuff out the lights next turn when out of Shield
   PL: [StartBattle] Zyskuje 20 pkt Tarczy\nGdy cała Tarcza się wyczerpie, w następnej turze ogień gaśnie.
751. [Umiejętność wroga [810702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 1, 화상 횟수 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Burn and +1 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie 1 (licznik 1)
752. [Umiejętność wroga [810101] (ulepszenie 1) — nazwa] 독성 점액
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810101].levelList[level=1].name
   limit: do 40 znaków
   EN: Toxic Fluid
   PL: Toksyczny śluz
753. [Umiejętność wroga [810101] (ulepszenie 1) — opis] [StartBattle] 녹색 점액 1 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Consume 1 Green Slime
   PL: [StartBattle] Zielony Śluz -1
754. [Umiejętność wroga [810101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 독 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Poison
   PL: [OnSucceedAttack] Nakłada: Trucizna 3
755. [Umiejętność wroga [810101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 독 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 754 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Umiejętność wroga [810102] (ulepszenie 1) — nazwa] 부식 점액
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].name
   limit: do 40 znaków
   EN: Corrosive Fluid
   PL: Żrący śluz
757. [Umiejętność wroga [810102] (ulepszenie 1) — opis] [StartBattle] 녹색 점액 1 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].desc
   (powtórzenie elementu 753 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Umiejętność wroga [810102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Poison]만큼 방어 레벨 감소 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Poison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Poison] = 독 / Poison
   EN: [OnSucceedAttack] Inflict Defense Level Down by [Poison] on target
   PL: [OnSucceedAttack] Nakłada Spadek Poziomu Obrony o wartości równej efektowi [Poison] celu
759. [Umiejętność wroga [810102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 유충 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Larva
   PL: [OnSucceedAttack] Nakłada: Larwa 1
760. [Umiejętność wroga [810102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Poison]만큼 방어 레벨 감소 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [Umiejętność wroga [810102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 유충 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 759 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Umiejętność wroga [810103] (ulepszenie 1) — nazwa] 마비 액체
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].name
   limit: do 40 znaków
   EN: Paralytic Fluid
   PL: Paraliżujący płyn
763. [Umiejętność wroga [810103] (ulepszenie 1) — opis] [StartBattle] 녹색 점액 1 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].desc
   (powtórzenie elementu 753 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Umiejętność wroga [810103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Poison]이 있다면, 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Poison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Poison] = 독 / Poison
   EN: [OnSucceedAttack] If target has [Poison], inflict 1 Paralyze
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Poison], nakłada: Paraliż 1
765. [Umiejętność wroga [810103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 유충 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Larva
   PL: [OnSucceedAttack] Nakłada: Larwa 2
766. [Umiejętność wroga [810103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Poison]이 있다면, 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Umiejętność wroga [810103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 유충 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [Umiejętność wroga [810104] (ulepszenie 1) — nazwa] 잠식 액체
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].name
   limit: do 40 znaków
   EN: Devouring Fluid
   PL: Pochłaniający płyn
769. [Umiejętność wroga [810104] (ulepszenie 1) — opis] [StartBattle] 녹색 점액 2 감소\n[WhenUse] 유충 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Consume 2 Green Slime\n[WhenUse] Inflict 3 Larva
   PL: [StartBattle] Zielony Śluz -2\n[WhenUse] Nakłada: Larwa 3
770. [Umiejętność wroga [810104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 독 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Poison
   PL: [OnSucceedAttack] Nakłada: Trucizna 4
771. [Umiejętność wroga [810104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Umiejętność wroga [810104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 독 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 770 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [Umiejętność wroga [810104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [Umiejętność wroga [810105] (ulepszenie 1) — nazwa] 들끓는 녹색 점액
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].name
   limit: do 40 znaków
   EN: Effervescent Green Slime
   PL: Kipiący zielony śluz
775. [Umiejętność wroga [810105] (ulepszenie 1) — opis] [StartBattle] [AaCePcBh]만큼 공격 가중치가 증가\n[StartBattle] [AaCePcBh]을 10 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AaCePcBh]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AaCePcBh] = 녹색 점액 / Green Slime
   EN: [StartBattle] Gain Atk Weight by [AaCePcBh]\n[StartBattle] Gain 10 [AaCePcBh]
   PL: [StartBattle] Waga ataku rośnie o wartość efektu [AaCePcBh]\n[StartBattle] Zyskuje: [AaCePcBh] 10.
776. [Umiejętność wroga [810105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 독 10 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Poison
   PL: [OnSucceedAttack] Nakłada: Trucizna 10
777. [Umiejętność wroga [810105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 7 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lose 7 SP
   PL: [OnSucceedAttack] Traci 7 pkt Poczytalności
778. [Umiejętność wroga [810105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 유충 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Larva
   PL: [OnSucceedAttack] Nakłada: Larwa 3
779. [Umiejętność wroga [810105] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttackHead] 다음 턴에 마비 1, 방어 레벨 감소 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810105].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Paralyze and 3 Defense Level Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 1, Spadek Poziomu Obrony 3
780. [Umiejętność wroga [810106] (ulepszenie 1) — nazwa] 포식
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810106].levelList[level=1].name
   limit: do 40 znaków
   EN: Predation
   PL: Pożeranie
781. [Umiejętność wroga [810106] (ulepszenie 1) — opis] [CantDuel][CantChangeTarget]\n녹색 점액을 우선 공격\n녹색 점액을 공격 시 처치한다.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810106].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantDuel][CantChangeTarget]\nTargets Green Slime primarily\nDefeats Green Slime upon attacking
   PL: [CantDuel][CantChangeTarget]\nAtakuje najpierw Zielony Śluz\nAtakując Zielony Śluz, zabija go.
782. [Umiejętność wroga [810106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [TargetKill] [AaCePcBh]을 3 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TargetKill], [AaCePcBh]
   znaczenie tagów: [TargetKill] = [대상 처치 시] / [On Target Kill]; [AaCePcBh] = 녹색 점액 / Green Slime
   EN: [TargetKill] Gain 3 [AaCePcBh].
   PL: [TargetKill] Zyskuje: [AaCePcBh] 3.
783. [Umiejętność wroga [810107] (ulepszenie 1) — nazwa] 흘러넘친 독
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810107].levelList[level=1].name
   limit: do 40 znaków
   EN: Overflowing Poison
   PL: Przelewająca się trucizna
784. [Umiejętność wroga [810107] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 독 5 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810107].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Inflict 5 Poison
   PL: [OnSucceedEvade] Nakłada: Trucizna 5
785. [Umiejętność wroga [810201] (ulepszenie 1) — nazwa] 박치기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810201].levelList[level=1].name
   limit: do 40 znaków
   EN: Headbutt
   PL: Uderzenie głową
786. [Umiejętność wroga [810201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 4
787. [Umiejętność wroga [810202] (ulepszenie 1) — nazwa] 들이박기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810202].levelList[level=1].name
   limit: do 40 znaków
   EN: Pound
   PL: Staranowanie
788. [Umiejętność wroga [810202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
789. [Umiejętność wroga [810202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [810203] (ulepszenie 1) — nazwa] 짓누르기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810203].levelList[level=1].name
   limit: do 40 znaków
   EN: Press
   PL: Przygniecenie
791. [Umiejętność wroga [810203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
792. [Umiejętność wroga [810203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [AaCePcBb]이 있다면, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AaCePcBb]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AaCePcBb] = 형광등 파편 / Fluorescence Shard
   EN: [OnSucceedAttack] Inflict +2 Sinking Count if target has [AaCePcBb]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [AaCePcBb], licznik Zatonięcia +2
793. [Umiejętność wroga [810203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 791 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [Umiejętność wroga [810203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [AaCePcBb]이 있다면, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 792 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Umiejętność wroga [810204] (ulepszenie 1) — nazwa] 맹목
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].name
   limit: do 40 znaków
   EN: Blind Obsession
   PL: Ślepa Obsesja
796. [Umiejętność wroga [810204] (ulepszenie 1) — opis] [DefeatDuel] 자신의 형광등 부위가 부위 전체 체력의 34%만큼 감소.\n[DefeatDuel] 맹목 1을 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] This unit's Fluorescence Part loses 34% of Max HP.\n[DefeatDuel] Gain 1 Blind Obsession
   PL: [DefeatDuel] Własna część Jarzeniówka traci 34% całego HP części.\n[DefeatDuel] Zyskuje: Ślepa Obsesja 1
797. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Sinking
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie 4
799. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Umiejętność wroga [810204] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 침잠쇄도
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 337 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Umiejętność wroga [810205] (ulepszenie 1) — nazwa] 덮쳐오는 탁류
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810205].levelList[level=1].name
   limit: do 40 znaków
   EN: Crashing Siltcurrent
   PL: Nadciągający mętny nurt
805. [Umiejętność wroga [810205] (ulepszenie 1) — opis] [CantDuel][StartBattle] 지형을 변화시킴
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel], [StartBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [CantDuel][StartBattle] Alters the environment
   PL: [CantDuel][StartBattle] Zmienia teren
806. [Umiejętność wroga [810205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Sinking and +2 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 3 (licznik +2)
807. [Umiejętność wroga [810205] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 정신력 감소 효율 -2
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Gain -2 SP Loss Efficiency next turn
   PL: [OnSucceedAttackHead] W następnej turze: Skuteczność Utraty Poczytalności -2
808. [Umiejętność wroga [810205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 806 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Umiejętność wroga [810206] (ulepszenie 1) — nazwa] 길잃은 맹목
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810206].levelList[level=1].name
   limit: do 40 znaków
   EN: Wayward Blind Obsession
   PL: Zabłąkana Ślepa Obsesja
810. [Umiejętność wroga [810206] (ulepszenie 1) — opis] [CantDuel][CantChangeTarget] 파괴된 표류물을 공격\n[EndSkill] 자신의 형광등 부위가 부위 전체 체력의 34%만큼 감소.\n[EndBattle] 맹목 1을 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810206].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [EndSkill], [EndBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndSkill] = [공격 종료시] / [Attack End]; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CantDuel][CantChangeTarget] Targets destroyed Flotsam\n[EndSkill] Fluorescence Part loses 34% of Max HP.\n[EndBattle] Gain 1 Blind Obsession.
   PL: [CantDuel][CantChangeTarget] Atakuje Zniszczone szczątki\n[EndSkill] Własna część Jarzeniówka traci 34% całego HP części.\n[EndBattle] Zyskuje: Ślepa Obsesja 1.
811. [Umiejętność wroga [810206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상을 파괴함.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Destroys target.
   PL: [OnSucceedAttack] Niszczy cel.
812. [Umiejętność wroga [810207] (ulepszenie 1) — nazwa] 휩쓸기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].name
   limit: do 40 znaków
   EN: Sweep
   PL: Zamiecenie
813. [Umiejętność wroga [810207] (ulepszenie 1) — opis] [EndBattle] 표류물을 생성함
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] Create Flotsam
   PL: [EndBattle] Tworzy Rozbitka
814. [Umiejętność wroga [810207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Umiejętność wroga [810207] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [AaCePcBb]이 있다면, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 792 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Umiejętność wroga [810207] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [Umiejętność wroga [810207] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [AaCePcBb]이 있다면, 침잠 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810207].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 792 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
818. [Umiejętność wroga [810208] (ulepszenie 1) — nazwa] 몸부림
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810208].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggle
   PL: Szamotanina
819. [Umiejętność wroga [810208] (ulepszenie 1) — opis] [StartBattle] 맹목 전부 소모\n[StartBattle] 모든 표류물과 파괴된 표류물 파괴
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810208].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Spend all Blind Obsession\n[StartBattle] Destroy all Flotsam and destroyed Flotsam
   PL: [StartBattle] Zużywa cały efekt Ślepa Obsesja\n[StartBattle] Niszczy wszystkich Rozbitków i Zniszczone szczątki
820. [Umiejętność wroga [810208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Umiejętność wroga [811001] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811001].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab
   PL: Pchnięcie
822. [Umiejętność wroga [811001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Umiejętność wroga [811002] (ulepszenie 1) — nazwa] 상처 헤집기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811002].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear Up Wound
   PL: Rozdrapanie rany
824. [Umiejętność wroga [811002] (ulepszenie 1) — opis] [WinDuel] 정신력 5 회복.\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Laceration]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuel] Heal 5 SP.\nDeal +5% damage per [Laceration] on target
   PL: [WinDuel] Odzyskuje 5 pkt Poczytalności.\nObrażenia +5% za każdy punkt efektu [Laceration] celu
825. [Umiejętność wroga [811002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Umiejętność wroga [811002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Umiejętność wroga [811002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
828. [Umiejętność wroga [811003] (ulepszenie 1) — nazwa] 마을을 지켜!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].name
   limit: do 40 znaków
   EN: Protect the Town!
   PL: Bronić miasteczka!
829. [Umiejętność wroga [811003] (ulepszenie 1) — opis] [WhenUse] 호흡 5를 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 5 Poise
   PL: [WhenUse] Zyskuje: Oddech 5
830. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +1 Poise Count
   PL: [OnSucceedAttack] Zyskuje: Oddech (licznik +1)
831. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 4 SP
   PL: [OnSucceedAttack] Odzyskuje 4 pkt Poczytalności
832. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Umiejętność wroga [811003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Umiejętność wroga [811004] (ulepszenie 1) — nazwa] 결박용 투창
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811004].levelList[level=1].name
   limit: do 40 znaków
   EN: Tangling Javelin
   PL: Oszczep do pętania
839. [Umiejętność wroga [811004] (ulepszenie 1) — opis] [WhenUse] 호흡 5, 호흡 횟수 2를 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 5 Poise and +2 Poise Count
   PL: [WhenUse] Zyskuje: Oddech (moc 5, licznik 2)
840. [Umiejętność wroga [811004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 결박 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Tangle
   PL: [OnSucceedAttack] Nakłada: Skrępowanie
841. [Umiejętność wroga [811004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Umiejętność wroga [811005] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811005].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
843. [Umiejętność wroga [811005] (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시, 다음 턴 공격 레벨 증가 1을 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811005].levelList[level=1].desc
   limit: do 120 znaków
   EN: When attacked while this unit has Shield, gain 1 Offense Level Up next turn
   PL: Po przyjęciu ciosu, gdy ma Tarczę, zyskuje na następną turę: Wzrost Poziomu Ataku 1.
844. [Umiejętność wroga [811101] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811101].levelList[level=1].name
   limit: do 40 znaków
   EN: Quick Jabs
   PL: Szybkie dźgnięcia
845. [Umiejętność wroga [811101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Umiejętność wroga [811101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +1 Bleed Count
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie (licznik +1)
847. [Umiejętność wroga [811102] (ulepszenie 1) — nazwa] 상처 파고들기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].name
   limit: do 40 znaków
   EN: Carve Wound
   PL: Wwiercanie się w ranę
848. [Umiejętność wroga [811102] (ulepszenie 1) — opis] [WinDuel] 정신력 5 회복.\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].desc
   (powtórzenie elementu 824 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Umiejętność wroga [811102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [Umiejętność wroga [811102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność wroga [811102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Umiejętność wroga [811102] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811102].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
853. [Umiejętność wroga [811103] (ulepszenie 1) — nazwa] 마을을 지켜!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].name
   (powtórzenie elementu 828 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Umiejętność wroga [811103] (ulepszenie 1) — opis] [WhenUse] 호흡 5를 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
855. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
856. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
859. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
862. [Umiejętność wroga [811103] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811103].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Umiejętność wroga [811104] (ulepszenie 1) — nazwa] 포획용 투창
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811104].levelList[level=1].name
   limit: do 40 znaków
   EN: Capturing Javelin
   PL: Oszczep do chwytania
864. [Umiejętność wroga [811104] (ulepszenie 1) — opis] [WhenUse] 호흡 5, 호흡 횟수 2를 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811104].levelList[level=1].desc
   (powtórzenie elementu 839 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [Umiejętność wroga [811104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 포획 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Capture
   PL: [OnSucceedAttack] Nakłada: Pochwycenie
866. [Umiejętność wroga [811104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
867. [Umiejętność wroga [811105] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811105].levelList[level=1].name
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
868. [Umiejętność wroga [811105] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 공격 레벨 증가 1을 얻음 (최대 3)
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=811105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Gain 1 Offense Level Up next turn (Max 3)
   PL: [OnSucceedEvade] Zyskuje na następną turę: Wzrost Poziomu Ataku 1 (maks. 3)
869. [Umiejętność wroga [810301] (ulepszenie 1) — nazwa] 사냥 시작
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810301].levelList[level=1].name
   limit: do 40 znaków
   EN: Starting Hunt
   PL: Początek polowania
870. [Umiejętność wroga [810301] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 아군 4명 소환\n[WhenUse] 다음 턴에 대상에게 사냥감의 징표 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Summon 4 allies next turn\n[WhenUse] Apply Prey Mark next turn
   PL: [StartBattle] W następnej turze przywołuje 4 sojuszników\n[WhenUse] Nakłada na następną turę na cel: Piętno Zwierzyny
871. [Umiejętność wroga [810301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: Krwawienie 4
872. [Umiejętność wroga [810302] (ulepszenie 1) — nazwa] 작살질
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810302].levelList[level=1].name
   limit: do 40 znaków
   EN: Harpooning
   PL: Harpunowanie
873. [Umiejętność wroga [810302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Umiejętność wroga [810303] (ulepszenie 1) — nazwa] 꿰뚫는 작살
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810303].levelList[level=1].name
   limit: do 40 znaków
   EN: Piercing Harpoon
   PL: Przebijający harpun
875. [Umiejętność wroga [810303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Offense Level Down
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Ataku 3
876. [Umiejętność wroga [810303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Umiejętność wroga [810303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 352 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
878. [Umiejętność wroga [810304] (ulepszenie 1) — nazwa] 심호흡
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810304].levelList[level=1].name
   limit: do 40 znaków
   EN: Deep Breath
   PL: Głęboki wdech
879. [Umiejętność wroga [810304] (ulepszenie 1) — opis] [StartBattle] 호흡 10, 호흡 횟수 5을 얻음.\n이 스킬에서 크리티컬이 발생하면 호흡 횟수가 감소하지 않음.\n턴 종료 시 자신을 제외하고 생존한 아군 수만큼 다음 턴에 [PlusCoinValueUp]를 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810304].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [PlusCoinValueUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: [StartBattle] Gain 10 Poise and +10 Poise Count.\nCritical Hits do not consume Poise Count with this Skill.\nTurn End: Gain [PlusCoinValueUp] next turn by the number of surviving other allies.
   PL: [StartBattle] Zyskuje: Oddech (moc 10, licznik 5).\nTrafienie krytyczne tą umiejętnością nie zmniejsza licznika Oddechu.\nNa koniec tury zyskuje na następną turę [PlusCoinValueUp] o wartości równej liczbie innych żywych sojuszników.
880. [Umiejętność wroga [810305] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810305].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
881. [Umiejętność wroga [810305] (ulepszenie 1) — opis] 이 스킬에서 크리티컬이 발생하면 호흡 횟수가 감소하지 않음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810305].levelList[level=1].desc
   limit: do 120 znaków
   EN: Critical Hits do not consume Poise Count with this Skill.
   PL: Trafienie krytyczne tą umiejętnością nie zmniejsza licznika Oddechu
882. [Umiejętność wroga [810305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [Umiejętność wroga [810306] (ulepszenie 1) — nazwa] 사냥감 추적
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].name
   limit: do 40 znaków
   EN: Stalk Prey
   PL: Tropienie zwierzyny
884. [Umiejętność wroga [810306] (ulepszenie 1) — opis] 크리티컬 시 피해량 +30%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].desc
   limit: do 120 znaków
   EN: +30% Damage on Critical Hit
   PL: Obrażenia przy trafieniu krytycznym +30%
885. [Umiejętność wroga [810306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 1
886. [Umiejętność wroga [810306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [810306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량의 50%만큼 대상의 첫번째 흐트러짐 구간을 손상
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Raise target's first Stagger Threshold by 50% of damage dealt
   PL: [CriticalOnSucceedAttack] Obrażenia przełamania na pierwszy próg przełamania celu równe 50% zadanych obrażeń
888. [Umiejętność wroga [810306] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Umiejętność wroga [810307] (ulepszenie 1) — nazwa] 숨통 끊기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].name
   limit: do 40 znaków
   EN: Cut Throat
   PL: Odcięcie tchu
890. [Umiejętność wroga [810307] (ulepszenie 1) — opis] 이 스킬에서 크리티컬이 발생하면 호흡 횟수가 감소하지 않음.\n대상의 [Laceration]당 피해량 +5%\n[WhenUse] 자신에게 호흡이 없는 경우, 턴 종료 시 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: This Skill does not consume Poise Count upon Critical Hit.\nDeal +5% damage for every [Laceration] on target\n[WhenUse] Staggered at Turn End if this unit does not have Poise on self.
   PL: Trafienie krytyczne tą umiejętnością nie zmniejsza licznika Oddechu.\nObrażenia +5% za każdy punkt efektu [Laceration] celu\n[WhenUse] Jeśli nie ma Oddechu, na koniec tury zostaje przełamana.
891. [Umiejętność wroga [810307] (ulepszenie 1) — moneta 1, efekt 1 — opis] 크리티컬 시 피해량 50%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: +50% Damage on Critical Hit
   PL: Obrażenia przy trafieniu krytycznym +50%
892. [Umiejętność wroga [810307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target next turn
   PL: [OnSucceedAttack] W następnej turze przełamuje cel
893. [Umiejętność wroga [810308] (ulepszenie 1) — nazwa] 깊은 호흡
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810308].levelList[level=1].name
   limit: do 40 znaków
   EN: Deep Breathing
   PL: Głębokie oddychanie
894. [Umiejętność wroga [810308] (ulepszenie 1) — opis] [StartBattle] 호흡 3, 호흡 횟수 5를 얻음.\n이번 턴동안 자신의 호흡 위력만큼 최종 위력이 증가함.\n이번 턴동안 피격 시 호흡 횟수 1 잃음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810308].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 3 Poise and +5 Poise Count.\nFor this turn, gain Final Power equal to Poise Potency on self.\nFor this turn, lose 1 Poise Count when attacked.
   PL: [StartBattle] Zyskuje: Oddech (moc 3, licznik 5).\nW tej turze moc końcowa rośnie o moc własnego Oddechu.\nW tej turze po przyjęciu ciosu traci 1 licznik Oddechu.
895. [Umiejętność wroga [810309] (ulepszenie 1) — nazwa] 생존의 오기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810309].levelList[level=1].name
   limit: do 40 znaków
   EN: To Survive
   PL: Upór, by przetrwać
896. [Umiejętność wroga [810309] (ulepszenie 1) — opis] 크리티컬 시 피해량 +30%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810309].levelList[level=1].desc
   (powtórzenie elementu 884 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
897. [Umiejętność wroga [810309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체와 부위의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal Core and Part HP by 50% of damage dealt
   PL: [OnSucceedAttack] Korpus i części odzyskują HP równe 50% zadanych obrażeń
898. [Umiejętność wroga [810309] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체와 부위의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810309].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
899. [Umiejętność wroga [810309] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 본체와 부위의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810309].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Umiejętność wroga [810310] (ulepszenie 1) — nazwa] 지켜...야해
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810310].levelList[level=1].name
   limit: do 40 znaków
   EN: Must... Protect
   PL: Muszę… chronić
901. [Umiejętność wroga [810310] (ulepszenie 1) — opis] [TurnStartBattle] 이 스킬을 사용할 때 자신의 원호 방어 보호막 수치가 0보다 크면 원호 방어가 발동함.\n[StartBattle] 최대 체력의 10%만큼 원호 방어 보호막 을 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810310].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [TurnStartBattle], [StartBattle]
   znaczenie tagów: [TurnStartBattle] = [턴 시작 시] / [Turn Start]; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [TurnStartBattle] Upon using this Skill, if this unit has more than 0 Assist Barrier, activate Assist Defense.\n[StartBattle] Gain 10% of max HP as Assist Barrier.
   PL: [TurnStartBattle] Jeśli przy użyciu tej umiejętności własna Tarcza Osłaniania jest większa od 0, aktywuje się Osłanianie.\n[StartBattle] Zyskuje Tarczę Osłaniania równą 10% maks. HP.
902. [Umiejętność wroga [810311] (ulepszenie 1) — nazwa] 근성의 작살
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810311].levelList[level=1].name
   limit: do 40 znaków
   EN: Persistent Harpoon
   PL: Wytrwały harpun
903. [Umiejętność wroga [810311] (ulepszenie 1) — opis] 스타벅과 동일한 대상 공격 시 최종 위력 +2
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810311].levelList[level=1].desc
   limit: do 120 znaków
   EN: Final Power +1 when attacking the same target as Starbuck
   PL: Przy ataku na ten sam cel co Starbuck: moc końcowa +2
904. [Umiejętność wroga [810311] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체와 부위의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
905. [Umiejętność wroga [810311] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 결박 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810311].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Umiejętność wroga [810311] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 본체와 부위의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810311].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
907. [Umiejętność wroga [810312] (ulepszenie 1) — nazwa] 사냥... 끝내야해
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810312].levelList[level=1].name
   limit: do 40 znaków
   EN: Must Finish Hunt...
   PL: Muszę… skończyć polowanie
908. [Umiejętność wroga [810312] (ulepszenie 1) — opis] 이 스킬에서 크리티컬이 발생하면 호흡 횟수가 감소하지 않음.\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810312].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Critical Hits do not consume Poise Count with this Skill.\nDeal +5% damage per [Laceration] on target
   PL: Trafienie krytyczne tą umiejętnością nie zmniejsza licznika Oddechu.\nObrażenia +5% za każdy punkt efektu [Laceration] celu
909. [Umiejętność wroga [810312] (ulepszenie 1) — moneta 1, efekt 1 — opis] 크리티컬 시 피해량 50%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810312].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 891 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Umiejętność wroga [810312] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810312].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target next turn
   PL: [OnSucceedAttack] W następnej turze przełamuje cel
911. [Umiejętność wroga [810401] (ulepszenie 1) — nazwa] 후벼파기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810401].levelList[level=1].name
   limit: do 40 znaków
   EN: Impale
   PL: Przebij
912. [Umiejętność wroga [810401] (ulepszenie 1) — opis] [WhenUse] 호흡 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain +3 Poise Count
   PL: [WhenUse] Zyskuje: Oddech (licznik +3)
913. [Umiejętność wroga [810401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Umiejętność wroga [810401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [810401] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
916. [Umiejętność wroga [810402] (ulepszenie 1) — nazwa] 뚫어내기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810402].levelList[level=1].name
   limit: do 40 znaków
   EN: Piercing Thrust
   PL: Przebijające pchnięcie
917. [Umiejętność wroga [810402] (ulepszenie 1) — opis] [WhenUse] 호흡 5를 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810402].levelList[level=1].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [Umiejętność wroga [810402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 1
919. [Umiejętność wroga [810402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 방어 레벨 감소 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Defense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Obrony 2
920. [Umiejętność wroga [810402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 이 코인 재사용 1회 (최대 3회)
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Reuse this Coin once (Max 3)
   PL: [OnSucceedAttackHead] Ta moneta jest używana ponownie 1 raz (maks. 3 razy)
921. [Umiejętność wroga [810403] (ulepszenie 1) — nazwa] 명령을 받들어...
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810403].levelList[level=1].name
   limit: do 40 znaków
   EN: I Follow Orders...
   PL: Wykonuję rozkazy…
922. [Umiejętność wroga [810403] (ulepszenie 1) — opis] [TurnStartBattle] 퀴케그의 원호 방어 보호막 수치가 0보다 크면 원호 공격 효과가 발동함
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TurnStartBattle]
   znaczenie tagów: [TurnStartBattle] = [턴 시작 시] / [Turn Start]
   EN: [TurnStartBattle] If Queequeg has more than 0 Assist Barrier, activate Assist Attack
   PL: [TurnStartBattle] Jeśli Tarcza Osłaniania Queequeg jest większa od 0, aktywuje się efekt Ataku Wspierającego
923. [Umiejętność wroga [810403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Umiejętność wroga [810404] (ulepszenie 1) — nazwa] 급습
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810404].levelList[level=1].name
   limit: do 40 znaków
   EN: Ambush
   PL: Zasadzka
925. [Umiejętność wroga [810404] (ulepszenie 1) — opis] 크리티컬 시 피해량 50%\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +50% damage with Critical Hit\nDeal +5% damage per [Laceration] on target
   PL: Obrażenia przy trafieniu krytycznym +50%\nObrażenia +5% za każdy punkt efektu [Laceration] celu
926. [Umiejętność wroga [810404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Umiejętność wroga [810404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량의 50%만큼 대상의 첫번째 흐트러짐 구간을 손상
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 887 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [Umiejętność wroga [810405] (ulepszenie 1) — nazwa] 두려움의 탄식
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810405].levelList[level=1].name
   limit: do 40 znaków
   EN: Fearful Sigh
   PL: Lękliwe westchnienie
929. [Umiejętność wroga [810405] (ulepszenie 1) — opis] [WhenUse] 호흡 횟수 6 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain +6 Poise Count
   PL: [WhenUse] Zyskuje: Oddech (licznik +6)
930. [Umiejętność wroga [810405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Umiejętność wroga [810405] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Umiejętność wroga [810405] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [810406] (ulepszenie 1) — nazwa] 투지의 작살
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].name
   limit: do 40 znaków
   EN: Determined Harpoon
   PL: Zawzięty harpun
934. [Umiejętność wroga [810406] (ulepszenie 1) — opis] 퀴케그와 동일한 대상 공격 시 최종 위력 +2
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].desc
   limit: do 120 znaków
   EN: Final Power +2 when attacking the same target as Queequeg
   PL: Przy ataku na ten sam cel co Queequeg: moc końcowa +2
935. [Umiejętność wroga [810406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 포획 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Umiejętność wroga [810406] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 방어 레벨 감소 5 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Defense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Obrony 5
937. [Umiejętność wroga [810406] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 918 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Umiejętność wroga [810406] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] 이 코인 재사용 1회 (최대 3회)
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810406].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Reuse this Coin once (Max 3)
   PL: [OnSucceedAttackTail] Ta moneta jest używana ponownie 1 raz (maks. 3 razy)
939. [Umiejętność wroga [810407] (ulepszenie 1) — nazwa] 나가기 위해서라면...
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810407].levelList[level=1].name
   limit: do 40 znaków
   EN: To Escape...
   PL: Byle się wydostać…
940. [Umiejętność wroga [810407] (ulepszenie 1) — opis] 크리티컬 시 피해량 100%\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810407].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +100% damage with Critical Hit\nDeal +5% damage per [Laceration] on target
   PL: Obrażenia przy trafieniu krytycznym +100%\nObrażenia +5% za każdy punkt efektu [Laceration] celu
941. [Umiejętność wroga [810407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Umiejętność wroga [810407] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량의 50%만큼 대상의 첫번째 흐트러짐 구간을 손상
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810407].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 887 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Umiejętność wroga [810501] (ulepszenie 1) — nazwa] 내 지시에 복종해
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810501].levelList[level=1].name
   limit: do 40 znaków
   EN: Obey My Orders
   PL: Słuchaj moich rozkazów
944. [Umiejętność wroga [810501] (ulepszenie 1) — opis] [WhenUse] 자신과 자신을 제외하고 정신력이 가장 낮은 아군 1명의 정신력 10 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 10 SP for self and 1 other ally with the least SP
   PL: [WhenUse] Ta jednostka i 1 inny sojusznik z najniższą Poczytalnością odzyskują po 10 pkt Poczytalności
945. [Umiejętność wroga [810502] (ulepszenie 1) — nazwa] 내 주위에 서라!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810502].levelList[level=1].name
   limit: do 40 znaków
   EN: To Me!
   PL: Do mnie!
946. [Umiejętność wroga [810502] (ulepszenie 1) — opis] [StartBattle] 퀴케그에게 다음 턴에 원호 방어 명령을 내림. 자신이 흐트러짐 상태가 되면 명령이 취소됨.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810502].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Order Queequeg to activate Assist Defense next turn. Order is canceled when this unit is Staggered.
   PL: [StartBattle] Wydaje Queequeg rozkaz Osłaniania na następną turę. Jeśli ta jednostka zostanie przełamana, rozkaz przepada.
947. [Umiejętność wroga [810503] (ulepszenie 1) — nazwa] 끝까지 추적해!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810503].levelList[level=1].name
   limit: do 40 znaków
   EN: Track Them to the End!
   PL: Ścigać ich do końca!
948. [Umiejętność wroga [810503] (ulepszenie 1) — opis] [StartBattle] 스타벅에게 다음 턴에 원호 공격 명령을 내림. 자신이 흐트러짐 상태가 되면 명령이 취소됨.\n[WhenUse] 다음 턴에 사냥감의 징표 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810503].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Order Starbuck to activate Assist Attack next turn. Order is canceled when this unit is Staggered.\n[WhenUse] Apply 1 Prey Mark next turn
   PL: [StartBattle] Wydaje Starbuckowi rozkaz Ataku Wspierającego na następną turę. Jeśli ta jednostka zostanie przełamana, rozkaz przepada.\n[WhenUse] Nakłada na następną turę: Piętno Zwierzyny 1
949. [Umiejętność wroga [810504] (ulepszenie 1) — nazwa] 노련한 작살질
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810504].levelList[level=1].name
   limit: do 40 znaków
   EN: Veteran's Harpoon
   PL: Harpun weterana
950. [Umiejętność wroga [810504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
951. [Umiejętność wroga [810504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Umiejętność wroga [810505] (ulepszenie 1) — nazwa] 불 같은 작살
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].name
   limit: do 40 znaków
   EN: Burning Harpoon
   PL: Ognisty harpun
953. [Umiejętność wroga [810505] (ulepszenie 1) — opis] 메인 공격 대상이 보유한 부정적인 효과 1개당 최종 위력 +1 (최대 5)\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Final Power +1 for every negative effect on main target (Max 5)\nDeal +5% damage per [Laceration] on target
   PL: Moc końcowa +1 za każdy negatywny efekt głównego celu (maks. 5)\nObrażenia +5% za każdy punkt efektu [Laceration] celu
954. [Umiejętność wroga [810505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Umiejętność wroga [810505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Umiejętność wroga [810505] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈만큼 화상 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Burn by Bleed on target
   PL: [OnSucceedAttack] Nakłada Oparzenie o wartości równej Krwawieniu celu
957. [Umiejętność wroga [810506] (ulepszenie 1) — nazwa] 바보 같으니!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810506].levelList[level=1].name
   limit: do 40 znaków
   EN: Foolishness!
   PL: Głupcy!
958. [Umiejętność wroga [810506] (ulepszenie 1) — opis] [WhenUse] 자신의 정신력 5 회복\n[OnSucceedEvade] 대상의 정신력 5 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [OnSucceedEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [WhenUse] Heal 5 SP\n[OnSucceedEvade] Target loses 5 SP
   PL: [WhenUse] Odzyskuje 5 pkt Poczytalności\n[OnSucceedEvade] Poczytalność celu -5
959. [Umiejętność wroga [810507] (ulepszenie 1) — nazwa] 숨결을 토해내라!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810507].levelList[level=1].name
   limit: do 40 znaków
   EN: Exhale!
   PL: Wydech!
960. [Umiejętność wroga [810507] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 사냥감의 징표 1 부여\n[WinDuel] 호흡 4 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810507].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Inflict 1 Prey Mark next turn\n[WinDuel] Gain 4 Poise
   PL: [WhenUse] Nakłada na następną turę: Piętno Zwierzyny 1\n[WinDuel] Zyskuje: Oddech 4
961. [Umiejętność wroga [810507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신을 제외한 아군 2명에게 호흡 4 부여.\n아군이 없는 경우, 대신 호흡 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply 4 Poise to 2 other allies.\nIf there are no other allies, gain 2 Poise Count instead.
   PL: [OnSucceedAttack] Nakłada na 2 innych sojuszników: Oddech 4.\nBez sojuszników zamiast tego licznik Oddechu +2
962. [Umiejętność wroga [810508] (ulepszenie 1) — nazwa] 마지막 공포를 날려주마!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Fearless!
   PL: Rozwieję wasz ostatni strach!
963. [Umiejętność wroga [810508] (ulepszenie 1) — opis] [WhenUse] 자신의 정신력 10 회복. 자신을 제외하고 정신력이 가장 높은 아군 1명의 정신력 10 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 10 SP on self. 1 other ally with the highest SP loses 10 SP
   PL: [WhenUse] Odzyskuje 10 pkt Poczytalności. Poczytalność 1 innego sojusznika z najwyższą Poczytalnością -10
964. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie (licznik +1)
965. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 자신을 제외한 무작위 아군 1명에게 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply 1 Paralyze to a random other ally next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na 1 losowego innego sojusznika: Paraliż 1
966. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 964 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 자신을 제외한 무작위 아군 1명에게 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 965 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 964 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Umiejętność wroga [810508] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 자신을 제외한 무작위 아군 1명에게 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 965 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [810509] (ulepszenie 1) — nazwa] 죽음의 담금질
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810509].levelList[level=1].name
   limit: do 40 znaków
   EN: Tempering of Death
   PL: Hartowanie śmiercią
971. [Umiejętność wroga [810509] (ulepszenie 1) — opis] [WhenUse] 정신력이 가장 낮은 아군 1명에게 거역할 수 없는 명령 을 내림\n[DefeatDuel] 정신력이 가장 낮은 아군 1명 흐트러짐 손상 20
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810509].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Apply Undefiable Command to 1 ally with the lowest SP\n[DefeatDuel] Raise Stagger Threshold by 20 for 1 ally with the lowest SP
   PL: [WhenUse] Nakłada na 1 sojusznika z najniższą Poczytalnością: Nieodparty Rozkaz\n[DefeatDuel] Obrażenia przełamania 20 dla 1 sojusznika z najniższą Poczytalnością
972. [Umiejętność wroga [810509] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810509].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile
   PL: [OnSucceedAttack] Nakłada: Podatność 2
973. [Umiejętność wroga [810601] (ulepszenie 1) — nazwa] 덤벼봐라!
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810601].levelList[level=1].name
   limit: do 40 znaków
   EN: Strike Me Down!
   PL: No, dawaj!
974. [Umiejętność wroga [810601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Umiejętność wroga [810601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Umiejętność wroga [810601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Umiejętność wroga [810601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Umiejętność wroga [810602] (ulepszenie 1) — nazwa] 찔러 죽이기
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810602].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab to Kill
   PL: Zakłuć na śmierć
979. [Umiejętność wroga [810602] (ulepszenie 1) — opis] 최대 체력이 가장 낮은 대상 공격
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810602].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the least Max HP
   PL: Atakuje cel z najniższym maks. HP
980. [Umiejętność wroga [810602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 6 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Offense Level Down
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Ataku 6
981. [Umiejętność wroga [810602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [Umiejętność wroga [810603] (ulepszenie 1) — nazwa] 불멸의 영혼
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810603].levelList[level=1].name
   limit: do 40 znaków
   EN: Undying Soul
   PL: Nieśmiertelna dusza
983. [Umiejętność wroga [810603] (ulepszenie 1) — opis] 회피 실패 시에도 재사용 (최대 2회)\n[OnDefeatEvade] 핍의 자아 2 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnDefeatEvade]
   znaczenie tagów: [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: Re-use Evade upon Evade failure (Up to 2 times)\n[OnDefeatEvade] Lose 2 Pip's Ego
   PL: Używana ponownie także po nieudanym uniku (maks. 2 razy)\n[OnDefeatEvade] Jaźń Pipa -2
984. [Umiejętność wroga [810604] (ulepszenie 1) — nazwa] 흐릿한 결백
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].name
   limit: do 40 znaków
   EN: Murky Innocence
   PL: Mętna niewinność
985. [Umiejętność wroga [810604] (ulepszenie 1) — opis] [DefeatDuel] 수비 위력 감소 2 얻음. 자신의 정신력 10 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 2 Defense Power Down. Lose 10 SP on self
   PL: [DefeatDuel] Zyskuje: Spadek Mocy Obrony 2. Traci 10 pkt Poczytalności
986. [Umiejętność wroga [810604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Umiejętność wroga [810604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 1
988. [Umiejętność wroga [810604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Umiejętność wroga [810604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Umiejętność wroga [810605] (ulepszenie 1) — nazwa] 죄책감의 무게
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].name
   limit: do 40 znaków
   EN: Weight of Guilt
   PL: Ciężar winy
991. [Umiejętność wroga [810605] (ulepszenie 1) — opis] 최대 체력이 가장 낮은 대상 3명 공격\n[StartBattle] 핍의 자아 5당 기본 위력 +2, 공격 가중치 +1\n[WhenUse] 핍의 자아 3 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: Targets 3 units with the least Max HP\n[StartBattle] Gain Base Power +2 and Atk Weight +1 for every 5 Pip's Ego\n[WhenUse] Lose 3 Pip's Ego
   PL: Atakuje 3 cele z najniższym maks. HP\n[StartBattle] Za każde 5 punktów efektu Jaźń Pipa: moc bazowa +2, waga ataku +1\n[WhenUse] Jaźń Pipa -3
992. [Umiejętność wroga [810605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Umiejętność wroga [810605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Umiejętność wroga [810605] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 대상의 정신력 10 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Target loses 10 SP
   PL: [OnSucceedAttackHead] Poczytalność celu -10
995. [Umiejętność wroga [810606] (ulepszenie 1) — nazwa] 사용하지않는스킬(번역x)
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810606].levelList[level=1].name
   limit: do 40 znaków
   EN: 사용하지않는스킬(번역x)
   PL: (nieużywana umiejętność)
996. [Umiejętność wroga [810607] (ulepszenie 1) — nazwa] 뒤덮힌 두려움
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810607].levelList[level=1].name
   limit: do 40 znaków
   EN: Swathed Fear
   PL: Spowijający strach
997. [Umiejętność wroga [810607] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 사냥감의 징표 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810607].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 1 Prey Mark next turn
   PL: [WhenUse] Nakłada na następną turę: Piętno Zwierzyny 1
998. [Umiejętność wroga [810607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [810607] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 3 부여, 출혈 횟수 4 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810607].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed and +4 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3 (licznik +4)
1000. [Umiejętność wroga [810608] (ulepszenie 1) — nazwa] 꿰뚫린 나약함
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810608].levelList[level=1].name
   limit: do 40 znaków
   EN: Punctured Weakness
   PL: Przebita słabość
1001. [Umiejętność wroga [810608] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 사냥감의 징표 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810608].levelList[level=1].desc
   (powtórzenie elementu 997 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Umiejętność wroga [810608] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810608].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Umiejętność wroga [810608] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 공격 레벨 감소 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810608].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Offense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Ataku 3
1004. [Umiejętność wroga [810609] (ulepszenie 1) — nazwa] 탄식의 메아리
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].name
   limit: do 40 znaków
   EN: Echoing Cry
   PL: Echo lamentu
1005. [Umiejętność wroga [810609] (ulepszenie 1) — opis] 대상의 출혈 1 당 피해량 +5%\n대상에게 사냥감의 징표 가 없으면 코인 위력 +1\n[DefeatDuel] 정신력 5 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +5% damage for every 1 Bleed on target\nIf target does not have Prey Mark, Coin Power +1\n[DefeatDuel] Lose 5 SP
   PL: Obrażenia +5% za każdy punkt Krwawienia celu\nJeśli cel nie ma Piętna Zwierzyny: moc monety +1\n[DefeatDuel] Traci 5 pkt Poczytalności
1006. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 무작위 적 3명에게 정신 피해 3
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 SP damage on 3 random enemies
   PL: [OnSucceedAttack] Zadaje 3 losowym wrogom po 3 pkt obrażeń Poczytalności
1008. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 무작위 적 3명에게 정신 피해 3
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1007 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 무작위 적 3명에게 정신 피해 3
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1007 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 무작위 적 3명에게 정신 피해 3
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 1007 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1014. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 무작위 적 3명에게 정신 피해 3
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 1007 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Umiejętność wroga [810609] (ulepszenie 1) — moneta 5, efekt 3 — opis] [OnSucceedAttack] 스타벅의 자아 10당 마지막 코인 1회 재사용
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810609].levelList[level=1].coinlist[#4].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reuse the final Coin once for every 10 Starbuck's Ego
   PL: [OnSucceedAttack] Za każde 10 punktów efektu Jaźń Starbucka: ostatnia moneta używana ponownie 1 raz
1017. [Umiejętność wroga [810610] (ulepszenie 1) — nazwa] 혼탁한 궤적
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].name
   limit: do 40 znaków
   EN: Clouded Path
   PL: Mętny szlak
1018. [Umiejętność wroga [810610] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 사냥감의 징표 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].desc
   (powtórzenie elementu 997 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1019. [Umiejętność wroga [810610] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량 감소 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Damage Down
   PL: [OnSucceedAttack] Nakłada: Spadek Obrażeń 2
1020. [Umiejętność wroga [810610] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [810610] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 창백한 소음 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [Umiejętność wroga [810610] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810610].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [Umiejętność wroga [810611] (ulepszenie 1) — nazwa] 탈색된 참회
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810611].levelList[level=1].name
   limit: do 40 znaków
   EN: Bleached Atonement
   PL: Wyblakła skrucha
1024. [Umiejętność wroga [810611] (ulepszenie 1) — opis] [WhenUse] 퀴케그의 자아 5 감소\n[WinDuel] 방어 레벨 증가 6 얻음\n[DefeatDuel] 정신력 5 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810611].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WinDuel], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Lose 5 Queequeg's Ego\n[WinDuel] Gain 6 Defense Level Up\n[DefeatDuel] Lose 5 SP
   PL: [WhenUse] Jaźń Queequeg -5\n[WinDuel] Zyskuje: Wzrost Poziomu Obrony 6\n[DefeatDuel] Traci 5 pkt Poczytalności
1025. [Umiejętność wroga [810611] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 창백한 소음 2 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [810611] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810611].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target
   PL: [OnSucceedAttack] Przełamuje cel
1027. [Umiejętność wroga [810612] (ulepszenie 1) — nazwa] 퍼져나오는 백화
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810612].levelList[level=1].name
   limit: do 40 znaków
   EN: Insidious Pallidification
   PL: Szerzące się zblaknięcie
1028. [Umiejętność wroga [810612] (ulepszenie 1) — opis] [StartBattle] 최대 체력의 10%만큼 보호막을 얻음. 퀴케그의 자아 1 당 최대 체력의 0.5%만큼 보호막을 추가로 얻음.\n 보호막이 있는동안 피격 시 대상의 정신력 5 감소.\n피격 시 퀴케그의 자아 10당 스킬 1회 재사용
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810612].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 10% of Max HP as Shield. For every Queequeg's Ego, gain additional 0.5% of Max HP as additional Shield.\nWhen attacked while Shielded, attacker loses 5 SP\nWhen attacked, use this Skill once for every 10 Queequeg's Ego
   PL: [StartBattle] Zyskuje Tarczę równą 10% maks. HP. Za każdy punkt efektu Jaźń Queequeg zyskuje dodatkową Tarczę równą 0,5% maks. HP.\n Po przyjęciu ciosu, gdy ma Tarczę, Poczytalność celu -5.\nPo przyjęciu ciosu za każde 10 punktów efektu Jaźń Queequeg umiejętność używana ponownie 1 raz
1029. [Umiejętność wroga [810612] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810612].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1030. [Umiejętność wroga [810612] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810612].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1031. [Umiejętność wroga [810007] (ulepszenie 1) — nazwa] 예언을 멸시치 말라
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810007].levelList[level=1].name
   limit: do 40 znaków
   EN: Scorn Not the Prophecy
   PL: Nie gardź proroctwem
1032. [Umiejętność wroga [810007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Combustion] 5 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion] and 2 [Combustion] Count on target
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5 (licznik +2)

## [a1c5p3] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c5p3
- grupa rozdziału/trybu: `a1c5p3` · plik: `Skills_Enemy-a1c5p3.json`

1033. [Umiejętność wroga [9009801] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009801].levelList[level=1].name
   (powtórzenie elementu 821 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Umiejętność wroga [9009801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 4 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [9009802] (ulepszenie 1) — nazwa] 상처 헤집기
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009802].levelList[level=1].name
   (powtórzenie elementu 823 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Umiejętność wroga [9009802] (ulepszenie 1) — opis] [WinDuel] 정신력 5 회복.\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009802].levelList[level=1].desc
   (powtórzenie elementu 824 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [9009802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [9009802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1039. [Umiejętność wroga [9009802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [9009803] (ulepszenie 1) — nazwa] 마을을 지켜!
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].name
   (powtórzenie elementu 828 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Umiejętność wroga [9009803] (ulepszenie 1) — opis] [WhenUse] 호흡 5를 얻음
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Umiejętność wroga [9009803] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [9009804] (ulepszenie 1) — nazwa] 투창
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009804].levelList[level=1].name
   limit: do 40 znaków
   EN: Javelin
   PL: Oszczep
1051. [Umiejętność wroga [9009804] (ulepszenie 1) — opis] [WhenUse] 호흡 5, 호흡 횟수 2를 얻음
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009804].levelList[level=1].desc
   (powtórzenie elementu 839 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Umiejętność wroga [9009804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 피해량 감소 2 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 2 Damage Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Spadek Obrażeń 2
1053. [Umiejętność wroga [9009805] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009805].levelList[level=1].name
   (powtórzenie elementu 842 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [9009805] (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시, 다음 턴 공격 레벨 증가 1을 얻음.
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009805].levelList[level=1].desc
   (powtórzenie elementu 843 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1055. [Umiejętność wroga [9009901] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009901].levelList[level=1].name
   (powtórzenie elementu 844 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Umiejętność wroga [9009901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 2 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1057. [Umiejętność wroga [9009901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 846 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [9009902] (ulepszenie 1) — nazwa] 상처 파고들기
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].name
   (powtórzenie elementu 847 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [9009902] (ulepszenie 1) — opis] [WinDuel] 정신력 5 회복.\n대상의 [Laceration]당 피해량 +5%
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].desc
   (powtórzenie elementu 824 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [9009902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Umiejętność wroga [9009902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Umiejętność wroga [9009902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [9009902] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009902].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1064. [Umiejętność wroga [9009903] (ulepszenie 1) — nazwa] 마을을 지켜!
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].name
   (powtórzenie elementu 828 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [Umiejętność wroga [9009903] (ulepszenie 1) — opis] [WhenUse] 호흡 5를 얻음
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1066. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1067. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1068. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1069. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1072. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 호흡 횟수 1 증가
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [Umiejętność wroga [9009903] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 정신력 4 회복
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009903].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1074. [Umiejętność wroga [9009904] (ulepszenie 1) — nazwa] 투창
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009904].levelList[level=1].name
   (powtórzenie elementu 1050 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1075. [Umiejętność wroga [9009904] (ulepszenie 1) — opis] [WhenUse] 호흡 5, 호흡 횟수 2를 얻음
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009904].levelList[level=1].desc
   (powtórzenie elementu 839 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1076. [Umiejętność wroga [9009904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 취약 2 부여
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Podatność 2
1077. [Umiejętność wroga [9009905] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009905].levelList[level=1].name
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1078. [Umiejętność wroga [9009905] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 공격 레벨 증가 1을 얻음 (최대 3)
   źródło: Skills_Enemy-a1c5p3.json :: dataList[id=9009905].levelList[level=1].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
