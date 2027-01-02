# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część t) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [refraction2] Pasywka wroga: Passives_Abnormality_Refraction2
- plik gry: `Passives_Abnormality_Refraction2.json`

1. [[refraction2] Pasywka wroga [853901] — nazwa] 부서진 우산
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853901].name
   limit: do 40 znaków
   EN: Broken Umbrella
   PL: Złamany Parasol
2. [[refraction2] Pasywka wroga [853901] — opis] 몸통 부위 파괴 시, 매 턴마다 몸통 부위 피해량 감소 1 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853901].desc
   limit: do 120 znaków
   EN: When the Body is broken, the Body gains 1 Damage Down every turn
   PL: Po zniszczeniu tułowia co turę tułów zyskuje Spadek Obrażeń 1
3. [[refraction2] Pasywka wroga [853902] — nazwa] 다해진 우산
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853902].name
   limit: do 40 znaków
   EN: Ragged Umbrella
   PL: Wystrzępiony Parasol
4. [[refraction2] Pasywka wroga [853902] — opis] 머리 부위 파괴 시, 매 턴마다 피해량 감소 1 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853902].desc
   limit: do 120 znaków
   EN: When the Head is broken, gain 1 Damage Down every turn
   PL: Po zniszczeniu głowy co turę zyskuje Spadek Obrażeń 1
5. [[refraction2] Pasywka wroga [853903] — nazwa] 마지막 발버둥
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853903].name
   limit: do 40 znaków
   EN: Last Struggle
   PL: Ostatnie Podrygi
6. [[refraction2] Pasywka wroga [853903] — opis] 체력이 전체 체력의 15%만큼 남았다면, 매 턴마다 속박 10, 공격 위력 감소 1 얻음\n새로 소환된 낡은 우산 체력 30% 증가. 매 턴마다 무언가를 찾는 울음소리 사용
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853903].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 15% HP, this unit gains 10 Bind and 1 Attack Power Down every turn\nNewly spawned Old Umbrellas have 30% more HP. Uses 'Cries Seeking Something' every turn.
   PL: Gdy zostaje 15% maks. HP, co turę zyskuje: Spętanie 10, Spadek Mocy Ataku 1\nNowo przywołane Stare Parasole mają HP +30%. Co turę używa umiejętności Płacz, który czegoś szuka
7. [[refraction2] Pasywka wroga [853904] — nazwa] 허영된 마음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853904].name
   limit: do 40 znaków
   EN: Vain Heart
   PL: Próżne Serce
8. [[refraction2] Pasywka wroga [853904] — opis] 1턴 시작 시 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>을 2 얻음. (최대 6)\n<sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>을 얻을 때 "순환 횟수"만큼 추가로 얻음.\n보유중인 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>만큼 <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</color></link></u>를 얻음\n기다림 스킬이 슬롯에 있다면, 낡은 우산을 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>만큼 소환
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853904].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <sprite name="WaveFoxUmbrella">, <color=#f8c200>, <u>, <link="WaveFoxUmbrella">, </color>, </link>, </u>, <sprite name="Protection">, <link="Protection">, \n
   EN: Gain 2 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u> at the start of Turn 1 (max 6)\nGain additional <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u> equal to the number of "Cycle Counts"\nGain <sprite name="Protection"><color=#f8c200><u><link="Protection">Protection</color></link></u> equal to <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u>\nIf "Waiting Skill" is slotted, summon Old Umbrella equal to <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u>
   PL: Na początku 1. tury zyskuje 2 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasole ochronne</link></u></color>. (maks. 6)\nZyskując <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasol ochronny</link></u></color>, dostaje dodatkowo tyle, ile wynosi “licznik Obiegu”.\nZyskuje <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochronę</link></u></color> o wartości równej posiadanym <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasolom ochronnym</link></u></color>\nJeśli w slocie jest umiejętność Czekanie, przywołuje Stare Parasole w liczbie równej <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasolom ochronnym</link></u></color>
9. [[refraction2] Pasywka wroga [853905] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853905].name
   limit: do 50 znaków
   EN: Refracted Rupture and Sinking
   PL: Załamane Rozerwanie i Zatonięcie
10. [[refraction2] Pasywka wroga [853905] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853905].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Burst">, <color=#e30000>, <u>, <link="Burst">, </color>, </link>, </u>, <sprite name="Sinking">, <link="Sinking">, \n
   EN: <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u> and <sprite name="Sinking"><color=#e30000><u><link="Sinking">Sinking</color></link></u> Potency maxes out at 30.\n<sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u> and <sprite name="Sinking"><color=#e30000><u><link="Sinking">Sinking</color></link></u> Count maxes out at 5.
   PL: Moc <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</color></link></u> i <sprite name="Sinking"><color=#e30000><u><link="Sinking">Zatonięcia</color></link></u> kumuluje się najwyżej do 30.\nLicznik <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</color></link></u> i <sprite name="Sinking"><color=#e30000><u><link="Sinking">Zatonięcia</color></link></u> kumuluje się najwyżej do 5.
11. [[refraction2] Pasywka wroga [853906] — nazwa] 굴절 출혈 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853906].name
   limit: do 40 znaków
   EN: Apply Refracted Bleed
   PL: Nałożenie Załamanego Krwawienia
12. [[refraction2] Pasywka wroga [853906] — opis] <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853906].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, [TabExplain]
   EN: When gaining <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</color></link></u>, dostaje dodatkowo moc i licznik +1. (nie dotyczy wzmocnienia z Obiegu[TabExplain])
13. [[refraction2] Pasywka wroga [854001] — nazwa] 버려진 낡은 우산
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854001].name
   limit: do 40 znaków
   EN: Old and Abandoned
   PL: Porzucony Stary Parasol
14. [[refraction2] Pasywka wroga [854001] — opis] 이 유닛이 인격에 의해 처치되면 다음 턴에 처치한 캐릭터 신속 2 얻음.\n떠돌이 여우 모든 부위에 속박 2 부여.\n떠돌이 여우에게 우산 파편 1 부여.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854001].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit is defeated, the unit that defeated it gains 2 Haste next turn.\nAll Drifting Fox parts are inflicted with 2 Bind.\nApply 1 Umbrella Splinters to Drifting Fox.
   PL: Gdy tę jednostkę zabije Tożsamość, w następnej turze zabójca zyskuje Przyspieszenie 2.\nNakłada na wszystkie części Włóczęgi Lisa: Spętanie 2.\nNakłada na Włóczęgę Lisa: Odłamki Parasola 1.
15. [[refraction2] Pasywka wroga [854101] — nazwa] 쇠퇴한 생명력
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854101].name
   limit: do 40 znaków
   EN: Deteriorated Persistence
   PL: Słabnąca Żywotność
16. [[refraction2] Pasywka wroga [854101] — opis] 방어 스킬 사용 후 보호막 체력이 전부 소모되었다면, 다음 턴에 공격 레벨 감소 3, 취약 3을 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854101].desc
   limit: do 150 znaków
   EN: If Shield HP is fully depleted after using a Defense Skill, gain 3 Offense Level Down and 3 Fragile next turn
   PL: Jeśli po użyciu umiejętności obronnej całe HP Tarczy zostało zużyte, w następnej turze zyskuje: Spadek Poziomu Ataku 3, Podatność 3.
17. [[refraction2] Pasywka wroga [854102] — nazwa] 단단한 갑각
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854102].name
   limit: do 40 znaków
   EN: Solid Exoskeleton
   PL: Twardy Pancerz
18. [[refraction2] Pasywka wroga [854102] — opis] 머리가 부위 파괴 상태가 아니라면\n매 턴마다 몸통이 보호 3을 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If Head is not broken, the Body gains 3 Protection every turn
   PL: Jeśli głowa nie jest zniszczona,\nco turę tułów zyskuje Ochronę 3.
19. [[refraction2] Pasywka wroga [854104] — nazwa] 굴절된 충전
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854104].name
   limit: do 40 znaków
   EN: Refracted Charge
   PL: Załamany Ładunek
20. [[refraction2] Pasywka wroga [854104] — opis] 대상에게 충전이 있다면, 공격 적중 시 대상의 충전 횟수를 1 감소시키고 자가 충전 1을 얻음. (턴 당 3번)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854104].desc
   limit: do 140 znaków
   EN: On Hit: If target has Charge, reduce target's Charge Count by 1 and gain 1 Self-charge (3 times per turn)
   PL: Jeśli cel ma Ładunek, trafienie atakiem zmniejsza jego licznik Ładunku o 1 i daje Samoładowanie 1. (3 razy na turę)
21. [[refraction2] Pasywka wroga [854103] — nazwa] 굴절된 출혈과 진동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854103].name
   limit: do 40 znaków
   EN: Refracted Bleed and Tremor
   PL: Załamane Krwawienie i Drżenie
22. [[refraction2] Pasywka wroga [854103] — opis] <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854103].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, <sprite name="Vibration">, <link="Vibration">, \n
   EN: <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> and <sprite name="Vibration"><color=#e30000><u><link="Vibration">Tremor</color></link></u> Potency maxes out at 30.\n<sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> and <sprite name="Vibration"><color=#e30000><u><link="Vibration">Tremor</color></link></u> Count maxes out at 5.
   PL: Moc <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> i <sprite name="Vibration"><color=#e30000><u><link="Vibration">Drżenia</color></link></u> kumuluje się najwyżej do 30.\nLicznik <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> i <sprite name="Vibration"><color=#e30000><u><link="Vibration">Drżenia</color></link></u> kumuluje się najwyżej do 5.
23. [[refraction2] Pasywka wroga [854105] — nazwa] 자가 충전
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854105].name
   limit: do 40 znaków
   EN: Self-charge
   PL: Samoładowanie
24. [[refraction2] Pasywka wroga [854105] — opis] 1턴 시작 시, 자가 충전 3을 얻음\n순환 횟수가 늘어날수록 얻는 자가 충전이 1씩 증가함. (최대 8)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854105].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 3 Self-charge at the start of Turn 1\nGain 1 additional Self-charge for each Cycle Count (max 8)
   PL: Na początku 1. tury zyskuje Samoładowanie 3\nIm wyższy licznik Obiegu, tym więcej zyskiwanego Samoładowania (o 1). (maks. 8)
25. [[refraction2] Pasywka wroga [854201] — nazwa] 세포 분열
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854201].name
   limit: do 40 znaków
   EN: Mitosis
   PL: Podział Komórki
26. [[refraction2] Pasywka wroga [854201] — opis] 팔 부위 파괴 시, 모든 부위 매 턴마다 공격 위력 감소 1 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854201].desc
   limit: do 120 znaków
   EN: When the arm is broken, all parts gain 1 Attack Power Down every turn.
   PL: Po zniszczeniu ramienia wszystkie części co turę zyskują Spadek Mocy Ataku 1.
27. [[refraction2] Pasywka wroga [854202] — nazwa] 눈독 들인 요정주
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854202].name
   limit: do 40 znaków
   EN: Enticing Fairy Wine
   PL: Kuszące Wróżkowe Wino
28. [[refraction2] Pasywka wroga [854202] — opis] 요정주가 있을 때, 모든 부위 <sprite name="Binding"><color=#e30000><u><link="Binding">속박</color></link></u>을 5 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Binding">, <color=#e30000>, <u>, <link="Binding">, </color>, </link>, </u>
   EN: When Fairy Wine is on the field, all Parts gain 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Bind</color></link></u>
   PL: Gdy jest Wróżkowe Wino, wszystkie części zyskują <sprite name="Binding"><color=#e30000><u><link="Binding">Spętanie</color></link></u> 5.
29. [[refraction2] Pasywka wroga [854203] — nazwa] 굴절된 출혈과 진동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854203].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [[refraction2] Pasywka wroga [854203] — opis] <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854203].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [[refraction2] Pasywka wroga [854204] — nazwa] 굴절 파열 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854204].name
   limit: do 40 znaków
   EN: Apply Refracted Rupture
   PL: Nałożenie Załamanego Rozerwania
32. [[refraction2] Pasywka wroga [854204] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854204].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <sprite name="Burst">, <color=#e30000>, <u>, <link="Burst">, </color>, </link>, </u>, [TabExplain]
   EN: When gaining <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwanie</color></link></u>, dostaje dodatkowo moc i licznik +1. (nie dotyczy wzmocnienia z Obiegu[TabExplain])
33. [[refraction2] Pasywka wroga [854301] — nazwa] 요정주
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854301].name
   limit: do 40 znaków
   EN: Fairy Wine
   PL: Wróżkowe Wino
34. [[refraction2] Pasywka wroga [854301] — opis] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5를 부여.\n죽지 않았을 때, 신사 요정에게 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 부여함.\n턴 종료 시 소멸
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854301].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When defeated by an Identity, inflict 5 Tipsy on all Identities next turn\nIf not defeated, Fairy Gentleman heals 10% HP and gains 2 Attack Power Up, 2 Haste, and 2 Protection next turn\nExpires at Turn End
   PL: Jeśli zabije go Tożsamość, nakłada na wszystkie Tożsamości na następną turę: Upojenie 5.\nJeśli przeżyje, w następnej turze Wróżkowy Dżentelmen odzyskuje 10% HP i dostaje: Wzrost Mocy Ataku 2, Przyspieszenie 2, Ochrona 2.\nZnika na koniec tury
35. [[refraction2] Pasywka wroga [854401] — nazwa] 부서진 수단
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854401].name
   limit: do 40 znaków
   EN: Broken Means
   PL: Złamane Narzędzie
36. [[refraction2] Pasywka wroga [854401] — opis] 팔 부위 파괴 시, 매 턴마다 팔 부위에 공격 위력 감소 1 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854401].desc
   limit: do 120 znaków
   EN: When the Arm is broken, the Arm gains 1 Attack Power Down every turn
   PL: Po zniszczeniu ramienia ramię co turę zyskuje Spadek Mocy Ataku 1
37. [[refraction2] Pasywka wroga [854402] — nazwa] 굴절 침잠 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854402].name
   limit: do 40 znaków
   EN: Apply Refracted Sinking
   PL: Nałożenie Załamanego Zatonięcia
38. [[refraction2] Pasywka wroga [854402] — opis] <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854402].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <sprite name="Sinking">, <color=#e30000>, <u>, <link="Sinking">, </color>, </link>, </u>, [TabExplain]
   EN: When gaining <sprite name="Sinking"><color=#e30000><u><link="Sinking">Sinking</color></link></u>, gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując <sprite name="Sinking"><color=#e30000><u><link="Sinking">Zatonięcie</color></link></u>, dostaje dodatkowo moc i licznik +1. (nie dotyczy wzmocnienia z Obiegu[TabExplain])
39. [[refraction2] Pasywka wroga [854501] — nazwa] 잃어버린 수단
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854501].name
   limit: do 40 znaków
   EN: Lost Means
   PL: Utracone Narzędzie
40. [[refraction2] Pasywka wroga [854501] — opis] 팔 부위 파괴 시, 매 턴마다 공격 위력 감소 1 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854501].desc
   limit: do 120 znaków
   EN: When the arm is broken, the unit gains 1 Attack Power Down every turn.
   PL: Po zniszczeniu ramienia co turę zyskuje Spadek Mocy Ataku 1
41. [[refraction2] Pasywka wroga [854502] — nazwa] 훼손된 그늘
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854502].name
   limit: do 40 znaków
   EN: Damaged Shade
   PL: Zniszczony Cień
42. [[refraction2] Pasywka wroga [854502] — opis] 머리 부위 파괴 시, 매 턴마다 방어 레벨 감소 2 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854502].desc
   limit: do 120 znaków
   EN: When the head is broken, the unit gains 2 Defense Level Down every turn.
   PL: Po zniszczeniu głowy co turę zyskuje Spadek Poziomu Obrony 2
43. [[refraction2] Pasywka wroga [854503] — nazwa] 굴절된 출혈과 진동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854503].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [[refraction2] Pasywka wroga [854503] — opis] <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854503].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [[refraction2] Pasywka wroga [854504] — nazwa] 굴절 파열 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854504].name
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [[refraction2] Pasywka wroga [854504] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854504].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [[refraction2] Pasywka wroga [854601] — nazwa] 오염시키는 잎사귀
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854601].name
   limit: do 40 znaków
   EN: Contaminating Leaf
   PL: Skażający Liść
48. [[refraction2] Pasywka wroga [854601] — opis] 매 턴 시작 시 키다리 요정과 신사 요정이 체력 회복 증가 3, 공격 위력 증가 1을 얻음.\n4턴 이상 클로버가 생존해 있다면, 추가로 공격 위력 증가 1, 피해량 증가 2를 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854601].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effects on Fairy-Long-Legs and Fairy Gentleman:\n- Turn Start: Gain 3 HP Healing Boost and 1 Attack Power Up\n- If the Clover survives for 4+ Turns, gain an additional 1 Attack Power Up and 2 Damage Up
   PL: Na początku każdej tury Wróżka-Długonóżka i Wróżkowy Dżentelmen zyskują: Wzmocnienie Leczenia HP 3, Wzrost Mocy Ataku 1.\nJeśli Koniczyna przetrwa co najmniej 4 tury, zyskują dodatkowo: Wzrost Mocy Ataku 1, Wzrost Obrażeń 2.
49. [[refraction2] Pasywka wroga [854701] — nazwa] 세포 분열
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854701].name
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [[refraction2] Pasywka wroga [854701] — opis] 팔 부위 파괴 시, 매 턴마다 공격 위력 감소 1 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854701].desc
   limit: do 120 znaków
   EN: When the arm is broken, the unit gains 1 Attack Power Down every turn.
   PL: Po zniszczeniu ramienia co turę zyskuje Spadek Mocy Ataku 1.
51. [[refraction2] Pasywka wroga [854702] — nazwa] 눈독 들인 요정주
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854702].name
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [[refraction2] Pasywka wroga [854702] — opis] 요정주가 있을 때, <sprite name="Binding"><color=#e30000><u><link="Binding">속박</color></link></u>을 5 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854702].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Binding">, <color=#e30000>, <u>, <link="Binding">, </color>, </link>, </u>
   EN: When Fairy Wine is on the field, all Parts gain 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Bind</color></link></u>
   PL: Gdy jest Wróżkowe Wino, zyskuje <sprite name="Binding"><color=#e30000><u><link="Binding">Spętanie</color></link></u> 5.
53. [[refraction2] Pasywka wroga [854703] — nazwa] 굴절된 출혈과 진동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854703].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [[refraction2] Pasywka wroga [854703] — opis] <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>과 <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854703].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [[refraction2] Pasywka wroga [854704] — nazwa] 굴절 파열 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854704].name
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [[refraction2] Pasywka wroga [854704] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854704].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [[refraction2] Pasywka wroga [854801] — nazwa] 요정주
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854801].name
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [[refraction2] Pasywka wroga [854801] — opis] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5를 부여.\n죽지 않았을 때, 신사 요정에게 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 부여함.\n턴 종료 시 소멸
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854801].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [[refraction2] Pasywka wroga [854901] — nazwa] 매혹
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854901].name
   limit: do 40 znaków
   EN: Charmed
   PL: Oczarowanie
60. [[refraction2] Pasywka wroga [854901] — opis] 속도가 가장 낮은 적에게 매혹 부여.\n순환 횟수에 따라 매혹 인원 증가.\n요정 부위 재생 시 매혹 인원 증가.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854901].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict Charmed to the enemy with the slowest Speed\nNumber of targets increases with every Cycle Count\nNumber of targets increases when Fairy is restored
   PL: Nakłada Oczarowanie na wroga z najniższą szybkością.\nLiczba oczarowanych rośnie wraz z licznikiem Obiegu.\nOdrodzenie części wróżki zwiększa liczbę oczarowanych.
61. [[refraction2] Pasywka wroga [854902] — nazwa] 드러난 심연
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854902].name
   limit: do 40 znaków
   EN: Uncovered Abyss
   PL: Odsłonięta Otchłań
62. [[refraction2] Pasywka wroga [854902] — opis] 요정 부위 파괴 시, 몸통이 드러남.\n몸통이 다시 숨을 때, 가지고 있는 버프 및 디버프 전부 삭제.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854902].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reveal Body when Fairy is broken\nAll Buffs and Debuffs expire when the Body hides again
   PL: Po zniszczeniu części wróżki odsłania się tułów.\nGdy tułów znów się chowa, usuwa wszystkie posiadane wzmocnienia i osłabienia.
63. [[refraction2] Pasywka wroga [854903] — nazwa] 앞선 미끼
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854903].name
   limit: do 40 znaków
   EN: Leading Lure
   PL: Wysunięta Przynęta
64. [[refraction2] Pasywka wroga [854903] — opis] 요정 부위를 공격 당해도 본체 체력이 소모되지 않음.\n<sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">매혹</color></link></u>된 인원 수에 따라 공격 슬롯이 증가함.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854903].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <sprite name="FairyCharm">, <color=#a16a3b>, <u>, <link="FairyCharm">, </color>, </link>, </u>, \n
   EN: Cannot damage Core by damaging the Fairy.\nTargets more slots based on the number of <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Charmed</color></link></u> units.
   PL: Ataki na część wróżki nie zabierają HP korpusu.\nLiczba slotów ataku rośnie wraz z liczbą osób dotkniętych <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Oczarowaniem</color></link></u>.
65. [[refraction2] Pasywka wroga [854904] — nazwa] 파괴된 밑동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854904].name
   limit: do 40 znaków
   EN: Broken Stump
   PL: Zniszczony Pień
66. [[refraction2] Pasywka wroga [854904] — opis] 몸통 부위가 파괴되면, 요정 재생 시 체력이 60%로 재생함.\n몸통 부위가 파괴되면, 스킬에 의한 본체 체력 회복 +20
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854904].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Body is broken:\n- Fairy will have 60% of its max HP upon restoration\n- Core heals +20 more HP from Skill effects
   PL: Po zniszczeniu tułowia wróżka odradza się z 60% HP.\nPo zniszczeniu tułowia leczenie HP korpusu z umiejętności +20
67. [[refraction2] Pasywka wroga [854905] — nazwa] 진화하는 미끼
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854905].name
   limit: do 40 znaków
   EN: Evolving Lure
   PL: Ewoluująca Przynęta
68. [[refraction2] Pasywka wroga [854905] — opis] 요정 부위 재생 시 최대 체력이 20% 증가.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854905].desc
   limit: do 120 znaków
   EN: Fairy gains 20% increased Max HP when restored.
   PL: Przy odrodzeniu części wróżki maks. HP +20%.
69. [[refraction2] Pasywka wroga [854906] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854906].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [[refraction2] Pasywka wroga [854906] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854906].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [[refraction2] Pasywka wroga [854907] — nazwa] 요정 가루
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854907].name
   limit: do 40 znaków
   EN: Fairy Dust
   PL: Wróżkowy Pył
72. [[refraction2] Pasywka wroga [854907] — opis] 요정이 죽었을 때, 모든 인격이 다음 턴에 호흡 5, 호흡 횟수 2 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854907].desc
   limit: do 120 znaków
   EN: When the Fairy is killed, all Identities gain 5 Poise and 2 Poise Count next turn
   PL: Po śmierci wróżki wszystkie Tożsamości w następnej turze zyskują: Oddech (moc 5, licznik 2)
73. [[refraction2] Pasywka wroga [855001] — nazwa] 차원 도주
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855001].name
   limit: do 40 znaków
   EN: Dimensional Escape
   PL: Ucieczka w Wymiar
74. [[refraction2] Pasywka wroga [855001] — opis] 2턴부터 일정 턴마다 차원으로 숨음.\n모든 부위가 흐트러짐 상태이면, 다음 턴에 숨음.\n차원으로 숨었을 때에는, 흐트러짐 상태가 되지 않음.\n본체 체력이 최대 체력의 30% 이하면, 차원으로 숨지 않음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855001].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Starting from turn 2, escape to a 'Dimensional Rift' every few turns.\nWhen all parts are Staggered, escape to a 'Dimensional Rift' next turn.\nCannot be Staggered while inside a 'Dimensional Rift'.\nWhen Core is at 30% or less HP, does not escape to a 'Dimensional Rift'.
   PL: Od 2. tury co określoną liczbę tur ukrywa się w wymiarze.\nJeśli wszystkie części są w stanie przełamania, ukrywa się w następnej turze.\nUkryty w wymiarze nie ulega przełamaniu.\nJeśli HP Korpusu wynosi 30% maks. HP lub mniej, nie ukrywa się w wymiarze.
75. [[refraction2] Pasywka wroga [855002] — nazwa] 갇혀버린 차원 탈출
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855002].name
   limit: do 40 znaków
   EN: Trapped Dimensional Escape
   PL: Ucieczka z wymiaru, który uwięził
76. [[refraction2] Pasywka wroga [855002] — opis] 모든 차원이 생성된 턴에 파괴되면, 다음 턴에 스스로 차원을 찢고 나옴.\n이후 충전 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855002].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When all 'Dimensional Rifts' are broken on the same turn they are created, voluntarily emerge from a 'Dimensional Rift' next turn.\nAfterward, lose 5 Charge Count and raise Stagger Threshold by 30 on all parts.
   PL: Po zniszczeniu wszystkich wymiarów w turze ich powstania w następnej turze sam rozdziera wymiar i wychodzi.\nNastępnie licznik Ładunku -5, a wszystkie części otrzymują 30 pkt obrażeń przełamania.
77. [[refraction2] Pasywka wroga [855003] — nazwa] 차원 굴절 칼날 수복
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855003].name
   limit: do 60 znaków
   EN: Regenerate Dimensional Refraction Blade
   PL: Odnowa Ostrza Załamania Wymiarowego
78. [[refraction2] Pasywka wroga [855003] — opis] 칼날 부위가 파괴되면, 충전 횟수 5를 잃고,\n다음 턴 종료 시 충전 횟수 2를 소모하여 칼날 부위를 회복함.\n칼날 부위가 파괴된 상태면, 매 턴 시작 시 공격 레벨 감소 2를 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855003].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the blade part is broken, lose 5 Charge Count,\nand at the end of the next turn, recover blade part by spending 2 Charge Count.\nWhen the blade part is broken, gain 2 Offense Level Down at the start of every turn.
   PL: Po zniszczeniu części Ostrze licznik Ładunku -5,\na na koniec następnej tury zużywa 2 licznika Ładunku, by przywrócić część Ostrze.\nDopóki część Ostrze jest zniszczona, na początku każdej tury zyskuje Spadek Poziomu Ataku 2.
79. [[refraction2] Pasywka wroga [855004] — nazwa] 굴절된 화상과 파열
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855004].name
   limit: do 40 znaków
   EN: Refracted Burn and Rupture
   PL: Załamane Oparzenie i Rozerwanie
80. [[refraction2] Pasywka wroga [855004] — opis] <sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>과 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>과 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855004].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Combustion">, <color=#e30000>, <u>, <link="Combustion">, </color>, </link>, </u>, <sprite name="Burst">, <link="Burst">, \n
   EN: <sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u> and <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u> Potency maxes out at 30.\n<sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u> and <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u> Count maxes out at 5.
   PL: Moc <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenia</color></link></u> i <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</color></link></u> kumuluje się najwyżej do 30.\nLicznik <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenia</color></link></u> i <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</color></link></u> kumuluje się najwyżej do 5.
81. [[refraction2] Pasywka wroga [855005] — nazwa] 굴절 진동 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855005].name
   limit: do 40 znaków
   EN: Apply Refracted Tremor
   PL: Nałożenie Załamanego Drżenia
82. [[refraction2] Pasywka wroga [855005] — opis] <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855005].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Vibration">, <color=#e30000>, <u>, <link="Vibration">, </color>, </link>, </u>, [TabExplain]
   EN: When gaining <sprite name="Vibration"><color=#e30000><u><link="Vibration">Tremor</color></link></u>, gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując <sprite name="Vibration"><color=#e30000><u><link="Vibration">Drżenie</color></link></u>, dostaje dodatkowo moc i licznik +1. (nie dotyczy wzmocnienia z Obiegu[TabExplain])
83. [[refraction2] Pasywka wroga [856001] — nazwa] 피가 흐르는 차원
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856001].name
   limit: do 40 znaków
   EN: Hemorrhaging Dimension
   PL: Krwawiący Wymiar
84. [[refraction2] Pasywka wroga [856001] — opis] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Deal +10% damage after passing through the Hemorrhaging Dimension[TabExplain]
   PL: Jeśli przejdzie przez Krwawiący Wymiar: obrażenia +10%
85. [[refraction2] Pasywka wroga [856101] — nazwa] 독이 들끓는 차원
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856101].name
   limit: do 40 znaków
   EN: Poisonous Dimension
   PL: Wymiar Wrzącej Trucizny
86. [[refraction2] Pasywka wroga [856101] — opis] 독이 들끓는 차원을 통과했다면, 본체 최대 체력 +20%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Wrzącej Trucizny: maks. HP Korpusu +20%
87. [[refraction2] Pasywka wroga [856201] — nazwa] 끊임없이 진동하는 차원
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856201].name
   limit: do 40 znaków
   EN: Tremoring Dimension
   PL: Nieustannie Drżący Wymiar
88. [[refraction2] Pasywka wroga [856201] — opis] 끊임없이 진동하는 차원을 통과했다면, 속도 최솟값 +1, 속도 최댓값 +1
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Min & Max Speed +1 after passing through the Tremoring Dimension[TabExplain]
   PL: Jeśli przejdzie przez Nieustannie Drżący Wymiar: minimalna szybkość +1, maksymalna szybkość +1
89. [[refraction2] Pasywka wroga [856301] — nazwa] 전류를 뿜어내는 차원
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856301].name
   limit: do 40 znaków
   EN: Electrifying Dimension
   PL: Wymiar Tryskający Prądem
90. [[refraction2] Pasywka wroga [856301] — opis] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Gain +1 Coin Power after passing through the Electrifying Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Tryskający Prądem: moc monety +1
91. [[refraction2] Pasywka wroga [855101] — nazwa] 황금 시간
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855101].name
   limit: do 40 znaków
   EN: Golden Time
   PL: Złota Godzina
92. [[refraction2] Pasywka wroga [855101] — opis] 턴 종료 시 체력이 6% ~ 24%사이로 남았을 때, 전체 체력의 80%만큼 본체와 부위체력 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855101].desc
   limit: do 190 znaków
   EN: At the end of the turn, if the HP is between 6% and 24%, Core parts instantly heal up to 80% of Max HP, and recover from stagger. (One-time only)
   PL: Jeśli na koniec tury HP wynosi 6%-24%, Korpus i części natychmiast odzyskują HP równe 80% całego HP. Wychodzi z przełamania. (maks. 1 raz)
93. [[refraction2] Pasywka wroga [855102] — nazwa] 시간 역행 반동
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855102].name
   limit: do 40 znaków
   EN: Time Reversion Retroaction
   PL: Odrzut Cofania Czasu
94. [[refraction2] Pasywka wroga [855102] — opis] 황금 시간 발동 이후, 턴 시작 시 취약 2 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855102].desc
   limit: do 120 znaków
   EN: After activating Golden Time, gain 2 Fragile at the start of the turn.
   PL: Po aktywacji Złotej godziny na początku tury zyskuje Podatność 2
95. [[refraction2] Pasywka wroga [855103] — nazwa] 과충전
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855103].name
   limit: do 40 znaków
   EN: Overcharge
   PL: Przeciążenie
96. [[refraction2] Pasywka wroga [855103] — opis] 턴 종료 시 충전 횟수가 5이상이면, 다음 턴에 피해량 증가 3 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855103].desc
   limit: do 120 znaków
   EN: If at 5+ Charge Count at the end of the turn, gain 3 Damage Up next turn
   PL: Jeśli na koniec tury licznik Ładunku wynosi co najmniej 5, zyskuje na następną turę Wzrost Obrażeń 3
97. [[refraction2] Pasywka wroga [855104] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855104].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [[refraction2] Pasywka wroga [855104] — opis] <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>과 <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855104].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [[refraction2] Pasywka wroga [855105] — nazwa] 굴절 화상 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855105].name
   limit: do 40 znaków
   EN: Apply Refracted Burn
   PL: Nałożenie Załamanego Oparzenia
100. [[refraction2] Pasywka wroga [855105] — opis] <sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855105].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Combustion">, <color=#e30000>, <u>, <link="Combustion">, </color>, </link>, </u>, [TabExplain]
   EN: When gaining <sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u>, gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenie</color></link></u>, dostaje dodatkowo moc i licznik +1. (nie dotyczy wzmocnienia z Obiegu[TabExplain])
101. [[refraction2] Pasywka wroga [855501] — nazwa] 돌아오는 과거
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855501].name
   limit: do 40 znaków
   EN: Returning Past
   PL: Powracająca Przeszłość
102. [[refraction2] Pasywka wroga [855501] — opis] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">축적된 과거</color></link></u>가 50 이상이면, 본체 체력이 80% 이하일 때 턴 종료 시 <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">축적된 과거</color></link></u>를 50 소모하여 본체 체력을 200 회복함.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855501].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPastMirror">, </color>, </link>, </u>
   EN: If at 50+ <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Accumulated Past</color></link></u>, and if Core's HP is less than or equal to 80%, Core gains 200 HP by spending 50 <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Accumulated Past</color></link></u>.
   PL: Jeśli <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Nagromadzona Przeszłość</color></link></u> wynosi co najmniej 50, na koniec tury przy HP Korpusu 80% lub mniej zużywa 50 <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Nagromadzonej Przeszłości</color></link></u>, by odzyskać 200 pkt HP Korpusu.
103. [[refraction2] Pasywka wroga [855502] — nazwa] 소실된 과거
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855502].name
   limit: do 40 znaków
   EN: Misplaced Past
   PL: Utracona Przeszłość
104. [[refraction2] Pasywka wroga [855502] — opis] 몸통 부위 파괴 시, <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">축적된 과거</color></link></u> 전부 소모.\n몸통 부위 파괴 시, 다음 턴부터 이번 전투동안 몸통 부위가 모든 속성과 공격 유형에 대하여 내성(0.5)이 됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855502].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPastMirror">, </color>, </link>, </u>, \n
   EN: When the body is broken, spend all <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Accumulated Past</color></link></u>.\nWhen the body is broken, all Attack Types and Affinities become ineffective(0.5) against the body starting next turn until the end of this encounter.
   PL: Po zniszczeniu części Tułów zużywa całą <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Nagromadzoną Przeszłość</color></link></u>.\nPo zniszczeniu części Tułów od następnej tury do końca walki ma ona odporność (0,5) na wszystkie typy i rodzaje ataku.
105. [[refraction2] Pasywka wroga [855503] — nazwa] 파괴된 배연 기관
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855503].name
   limit: do 40 znaków
   EN: Broken Exhaust Port
   PL: Zniszczony Wylot Spalin
106. [[refraction2] Pasywka wroga [855503] — opis] 증기총 부위 파괴 시, 모든 부위의 호흡 전부 소모.\n증기총 부위가 파괴된 이후, <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>을 얻을 때마다 <sprite name="Vulnerable"><color=#e30000><u><link="Vulnerable">취약</color></link></u>을 <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>만큼 얻음.\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 호흡 1을 잃음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855503].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <sprite name="Breath">, <color=#f8c200>, <u>, <link="Breath">, </color>, </link>, </u>, <sprite name="Vulnerable">, <color=#e30000>, <link="Vulnerable">, \n
   EN: When the Steam Blaster is broken, completely spend all parts' Poise.\nAfter the Steam Blaster is broken, gain <sprite name="Vulnerable"><color=#f8c200><u><link="Vulnerable">Fragile</color></link></u> equal to the number of <sprite name="Breath"><color=#e30000><u><link="Breath">Poise</color></link></u> every time this unit gains <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u>.\nAfter the Steam Blaster is broken, lose 1 Poise every time this unit uses an Attack Skill.
   PL: Po zniszczeniu Parowego Miotacza wszystkie części zużywają cały Oddech.\nPo zniszczeniu Parowego Miotacza przy każdym zyskaniu <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddechu</color></link></u> zyskuje <sprite name="Vulnerable"><color=#e30000><u><link="Vulnerable">Podatność</color></link></u> równą zyskanemu <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddechowi</color></link></u>.\nPo zniszczeniu Parowego Miotacza przy każdej umiejętności ataku traci 1 pkt Oddechu.
107. [[refraction2] Pasywka wroga [855504] — nazwa] 굴절된 화상과 출혈
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855504].name
   limit: do 40 znaków
   EN: Refracted Burn and Bleed
   PL: Załamane Oparzenie i Krwawienie
108. [[refraction2] Pasywka wroga [855504] — opis] <sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>과 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>의 위력이 30까지만 누적됨.\n<sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>과 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>의 횟수가 5까지만 누적됨.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855504].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Combustion">, <color=#e30000>, <u>, <link="Combustion">, </color>, </link>, </u>, <sprite name="Laceration">, <link="Laceration">, \n
   EN: <sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u> and <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> Potency maxes out at 30.\n<sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u> and <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> Count maxes out at 5.
   PL: Moc <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenia</color></link></u> i <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> kumuluje się najwyżej do 30.\nLicznik <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenia</color></link></u> i <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> kumuluje się najwyżej do 5.
109. [[refraction2] Pasywka wroga [855505] — nazwa] 굴절 침잠 부과
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855505].name
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [[refraction2] Pasywka wroga [855505] — opis] <sprite name="Sinking"><color=#e30000><u><link="Sinking">침잠</color></link></u>을 얻을 때 위력과 횟수를 1 추가로 얻음. (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855505].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [[refraction2] Pasywka wroga [855506] — nazwa] 새어나오는 증기
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855506].name
   limit: do 40 znaków
   EN: Leaking Steam
   PL: Ulatniająca się Para
112. [[refraction2] Pasywka wroga [855506] — opis] 증기총 부위 피격 시, <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>과 호흡 횟수 1 감소
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855506].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Breath">, <color=#f8c200>, <u>, <link="Breath">, </color>, </link>, </u>
   EN: When the Steam Blaster is hit, lose 1 <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u> and 1 Poise Count
   PL: Po trafieniu w Parowy Miotacz: <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</color></link></u> -1, licznik Oddechu -1
113. [[refraction2] Pasywka wroga [855507] — nazwa] 겹쳐지는 과거
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855507].name
   limit: do 40 znaków
   EN: Overlapping Past
   PL: Nakładająca się Przeszłość
114. [[refraction2] Pasywka wroga [855507] — opis] 매 턴마다 축적된 과거 80당 공격 위력 증가 1 얻음.\n<sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">축적된 과거</color></link></u>가 80을 넘었다면, 슬롯 1개 추가.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855507].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPast">, </color>, </link>, </u>, \n
   EN: Gain 1 Attack Power Up for every 80 Accumulated Past every turn.\nAt 80+ <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Accumulated Past</color></link></u>, gain +1 Slot.
   PL: Co turę za każde 80 punktów Nagromadzonej Przeszłości zyskuje Wzrost Mocy Ataku 1.\nJeśli <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Nagromadzona Przeszłość</color></link></u> przekracza 80, dodaje 1 slot.
115. [[refraction2] Pasywka wroga [855508] — nazwa] 메트로놈
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855508].name
   limit: do 40 znaków
   EN: Metronome
   PL: Metronom
116. [[refraction2] Pasywka wroga [855508] — opis] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">축적된 과거</color></link></u>가 홀수이면 [Vulnerable]과 [AttackDmgUp]를 3 얻음\n짝수이면, [Protection]와 [AttackDmgDown]를 3 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855508].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPastMirror">, </color>, </link>, </u>, \n, [Vulnerable], [AttackDmgUp], [Protection], [AttackDmgDown]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: If the <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Accumulated Past</color></link></u> is an odd number, gain 3 [Vulnerable] and [AttackDmgUp]\nIf it is an even number, gain 3 [Protection] and [AttackDmgDown]
   PL: Gdy <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPastMirror">Nagromadzona Przeszłość</color></link></u> jest nieparzysta, zyskuje: [Vulnerable] 3, [AttackDmgUp] 3\nGdy parzysta: [Protection] 3, [AttackDmgDown] 3
117. [[refraction2] Pasywka wroga [855601] — nazwa] 영원한 굴레
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855601].name
   limit: do 40 znaków
   EN: Eternal Yoke
   PL: Wieczne Jarzmo
118. [[refraction2] Pasywka wroga [855601] — opis] 최대 체력이 (순환 횟수 X 5)%만큼 증가.\n가하는 피해량이 (순환 횟수 X 5)%만큼 감소
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855601].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max HP increases by (Cycle Count X 5)%.\nDeal (Cycle Count X 5)% less damage
   PL: Maks. HP +(licznik Obiegu x 5)%.\nZadawane obrażenia -(licznik Obiegu x 5)%
119. [[refraction2] Pasywka wroga [855602] — nazwa] 부서진 표지판
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855602].name
   limit: do 40 znaków
   EN: Broken Sign
   PL: Złamany Znak
120. [[refraction2] Pasywka wroga [855602] — opis] 표지판 부위가 파괴되면 장미의 최대 체력 감소
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855602].desc
   limit: do 120 znaków
   EN: When the Sign is broken, Rose loses Max HP
   PL: Po zniszczeniu części Znak maleje maks. HP róży
121. [[refraction2] Pasywka wroga [855603] — nazwa] 흩어진 살점
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855603].name
   limit: do 40 znaków
   EN: Scattered Flesh
   PL: Rozrzucone Strzępy Ciała
122. [[refraction2] Pasywka wroga [855603] — opis] 살 부위가 파괴되면 본체의 최대 체력 감소
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855603].desc
   limit: do 120 znaków
   EN: When the flesh is broken, Core loses Max HP
   PL: Po zniszczeniu części Ciało maleje maks. HP Korpusu
123. [[refraction2] Pasywka wroga [855604] — nazwa] 하나의 덩쿨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855604].name
   limit: do 40 znaków
   EN: Singular Vine
   PL: Jedno Pnącze
124. [[refraction2] Pasywka wroga [855604] — opis] 장미를 처치하면 본체와 살 부위의 체력이 30 감소.\n이후 이번 전투 동안 해당 죄악 속성의 내성이 0.1 증가함 (중첩 가능)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855604].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When a Rose is defeated, Core and Flesh lose 30 HP\nGain 0.1 Resistance to the corresponding Sin Affinity during this encounter (Stackable)
   PL: Po pokonaniu róży HP Korpusu i części Ciało -30.\nNastępnie do końca walki odporność na odpowiadający jej grzech +0,1 (kumuluje się)
125. [[refraction2] Pasywka wroga [856401] — nazwa] 증오
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856401].name
   limit: do 40 znaków
   EN: Hatred
   PL: Nienawiść
126. [[refraction2] Pasywka wroga [856401] — opis] 피격 시 마다 다음 턴에 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856401].desc
   limit: do 120 znaków
   EN: When hit, gain 1 Offense Level Up and 1 Defense Level Down next turn
   PL: Po każdym przyjęciu ciosu zyskuje na następną turę Wzrost Poziomu Ataku 1, Spadek Poziomu Obrony 1
127. [[refraction2] Pasywka wroga [856402] — nazwa] 잔화
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856402].name
   limit: do 40 znaków
   EN: Embers
   PL: Żarzące się Resztki
128. [[refraction2] Pasywka wroga [856402] — opis] 피격으로 사망 시 대상에게 받은 피해량만큼 피해를 주고, 화상 5 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856402].desc
   limit: do 120 znaków
   EN: When defeated by a direct hit, return the damage to the attacker and inflict 5 Burn
   PL: Po śmierci od ciosu zadaje celowi obrażenia równe otrzymanym od niego i nakłada Oparzenie 5
129. [[refraction2] Pasywka wroga [856403] — nazwa] 활짝 핀 죄악
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856403].name
   limit: do 40 znaków
   EN: Blossoming Sins
   PL: Rozkwitłe Grzechy
130. [[refraction2] Pasywka wroga [856403] — opis] 피어나는 죄 가 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856403].desc
   limit: do 120 znaków
   EN: If at 4 Blooming Sin, enter Power-up state for this encounter
   PL: Gdy Kwitnący grzech osiągnie 4, do końca walki jest w stanie wzmocnienia
131. [[refraction2] Pasywka wroga [856404] — nazwa] 끓어오르는 분노
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856404].name
   limit: do 40 znaków
   EN: Boiling Wrath
   PL: Wrzący Gniew
132. [[refraction2] Pasywka wroga [856404] — opis] 강화 상태일 때 스킬의 효과로 부여하는 화상 +1.\n강화 상태에서 사망 시 모든 아군에게 화상 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856404].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Power-up state, inflict +1 more Burn with Skill effects\nIf killed during Power-up state, inflict 4 Burn Count to all allies
   PL: W stanie wzmocnienia Oparzenie nakładane umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich sojuszników licznik Oparzenia 4
133. [[refraction2] Pasywka wroga [856405] — nazwa] 덩쿨에 핀 장미
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856405].name
   limit: do 40 znaków
   EN: Rose on a Vine
   PL: Róża na Pnączu
134. [[refraction2] Pasywka wroga [856405] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856405].desc
   limit: do 120 znaków
   EN: Dies when the Core of Sign of Roses is killed
   PL: Ginie, gdy zostanie pokonany Korpus Znaku Róż
135. [[refraction2] Pasywka wroga [856501] — nazwa] 일방적 욕망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856501].name
   limit: do 40 znaków
   EN: One-sided Desire
   PL: Jednostronne Pragnienie
136. [[refraction2] Pasywka wroga [856501] — opis] 합 진행 시 최종 위력 -2, 일방 공격 시 최종 위력 +2
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856501].desc
   limit: do 120 znaków
   EN: In a clash, Final Power -2; In an unopposed attack, Final Power +2
   PL: W starciu moc końcowa -2, przy ataku jednostronnym moc końcowa +2
137. [[refraction2] Pasywka wroga [856502] — nazwa] 활짝 핀 죄악
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856502].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [[refraction2] Pasywka wroga [856502] — opis] 피어나는 죄 가 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856502].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [[refraction2] Pasywka wroga [856503] — nazwa] 일렁이는 색욕
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856503].name
   limit: do 40 znaków
   EN: Shimmering Lust
   PL: Falująca Żądza
140. [[refraction2] Pasywka wroga [856503] — opis] 강화 상태일 때 스킬의 효과로 부여하는 출혈 +1.\n강화 상태에서 사망 시 모든 아군에게 출혈 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856503].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Power-up state, inflict +1 more Bleed with Skill effects\nIf killed during Power-up state, inflict 4 Bleed Count to all allies
   PL: W stanie wzmocnienia Krwawienie nakładane umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich sojuszników licznik Krwawienia 4
141. [[refraction2] Pasywka wroga [856504] — nazwa] 덩쿨에 핀 장미
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856504].name
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [[refraction2] Pasywka wroga [856504] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856504].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [[refraction2] Pasywka wroga [856601] — nazwa] 무기력
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856601].name
   limit: do 40 znaków
   EN: Powerless
   PL: Bezsilność
144. [[refraction2] Pasywka wroga [856601] — opis] 피격 시 다음 턴에 흐트러짐 상태가 아니면 보호 5를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856601].desc
   limit: do 120 znaków
   EN: When hit, gain 5 Protection next turn unless Staggered
   PL: Po przyjęciu ciosu, jeśli nie jest w stanie przełamania, zyskuje na następną turę Ochronę 5
145. [[refraction2] Pasywka wroga [856602] — nazwa] 노란 장미 2
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856602].name
   limit: do 40 znaków
   EN: Yellow Rose 2
   PL: Żółta Róża 2
146. [[refraction2] Pasywka wroga [856602] — opis] 피어남이 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856602].desc
   limit: do 120 znaków
   EN: If at 4 Blooming Sin, enter Power-up state for this encounter
   PL: Gdy Kwitnący grzech osiągnie 4, do końca walki jest w stanie wzmocnienia
147. [[refraction2] Pasywka wroga [856603] — nazwa] 짓누르는 나태
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856603].name
   limit: do 40 znaków
   EN: Crushing Sloth
   PL: Przygniatające Lenistwo
148. [[refraction2] Pasywka wroga [856603] — opis] 강화 상태일 때 스킬의 효과로 부여하는 진동 +1.\n강화 상태에서 사망 시 모든 아군에게 진동 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856603].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Power-up state, inflict +1 more Tremor with Skill effects\nIf killed during Power-up state, inflict 4 Tremor Count to all allies
   PL: W stanie wzmocnienia Drżenie nakładane umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich sojuszników licznik Drżenia 4
149. [[refraction2] Pasywka wroga [856604] — nazwa] 노란 장미 4
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856604].name
   limit: do 40 znaków
   EN: Yellow Rose 4
   PL: Żółta Róża 4
150. [[refraction2] Pasywka wroga [856604] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856604].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [[refraction2] Pasywka wroga [856701] — nazwa] 허기
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856701].name
   limit: do 40 znaków
   EN: Hunger
   PL: Głód
152. [[refraction2] Pasywka wroga [856701] — opis] 턴 종료 시 이번 턴에 피해를 주지 못한 경우 파열 취약 2를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856701].desc
   limit: do 120 znaków
   EN: If this unit fails to deal damage in a turn, gain 2 Rupture Fragility
   PL: Jeśli na koniec tury w tej turze nie zadano obrażeń, zyskuje Podatność na Rozerwanie 2
153. [[refraction2] Pasywka wroga [856702] — nazwa] 초록 장미 2
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856702].name
   limit: do 40 znaków
   EN: Green Rose 2
   PL: Zielona Róża 2
154. [[refraction2] Pasywka wroga [856702] — opis] 피어남이 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856702].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [[refraction2] Pasywka wroga [856703] — nazwa] 자라나는 탐식
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856703].name
   limit: do 40 znaków
   EN: Growing Gluttony
   PL: Rosnące Obżarstwo
156. [[refraction2] Pasywka wroga [856703] — opis] 강화 상태일 때 스킬의 효과로 부여하는 파열 +1.\n강화 상태에서 사망 시 모든 아군에게 파열 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856703].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Power-up state, inflict +1 more Rupture with Skill effects\nIf killed during Power-up state, inflict 4 Rupture Count to all allies
   PL: W stanie wzmocnienia Rozerwanie nakładane umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich sojuszników licznik Rozerwania 4
157. [[refraction2] Pasywka wroga [856704] — nazwa] 초록 장미 4
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856704].name
   limit: do 40 znaków
   EN: Green Rose 4
   PL: Zielona Róża 4
158. [[refraction2] Pasywka wroga [856704] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856704].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [[refraction2] Pasywka wroga [856801] — nazwa] 불안
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856801].name
   limit: do 40 znaków
   EN: Anxiety
   PL: Niepokój
160. [[refraction2] Pasywka wroga [856801] — opis] 합 진행 시 최종 위력 +2, 일방 공격 시 최종 위력 -2
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856801].desc
   limit: do 120 znaków
   EN: In a clash, Final Power +2; In an unopposed attack, Final Power -2
   PL: W starciu moc końcowa +2, przy ataku jednostronnym moc końcowa -2
161. [[refraction2] Pasywka wroga [856802] — nazwa] 자기 파괴
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856802].name
   limit: do 40 znaków
   EN: Self Destruction
   PL: Samozniszczenie
162. [[refraction2] Pasywka wroga [856802] — opis] 피격 시 다음 턴에 우울 내성이 약점(1.5)으로 변경되고, 보호 5 를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856802].desc
   limit: do 120 znaków
   EN: When hit, Gloom Resist turns into Gloom Weak(1.5) and gain 5 Protection
   PL: Po przyjęciu ciosu w następnej turze odporność na Przygnębienie zmienia się w słabość (1,5); zyskuje Ochronę 5
163. [[refraction2] Pasywka wroga [856803] — nazwa] 파란 장미 3
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856803].name
   limit: do 40 znaków
   EN: Blue Rose 3
   PL: Niebieska Róża 3
164. [[refraction2] Pasywka wroga [856803] — opis] 피어남이 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856803].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [[refraction2] Pasywka wroga [856804] — nazwa] 일렁이는 우울
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856804].name
   limit: do 40 znaków
   EN: Shimmering Gloom
   PL: Falujące Przygnębienie
166. [[refraction2] Pasywka wroga [856804] — opis] 강화 상태일 때 스킬의 효과로 부여하는 침잠 +1.\n강화 상태에서 사망 시 모든 아군에게 침잠 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856804].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Power-up state, inflict +1 more Sinking with Skill effects\nIf killed during Power-up state, inflict 4 Sinking Count to all allies
   PL: W stanie wzmocnienia Zatonięcie nakładane umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich sojuszników licznik Zatonięcia 4
167. [[refraction2] Pasywka wroga [856805] — nazwa] 파란 장미 5
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856805].name
   limit: do 40 znaków
   EN: Blue Rose 5
   PL: Niebieska Róża 5
168. [[refraction2] Pasywka wroga [856805] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856805].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [[refraction2] Pasywka wroga [856901] — nazwa] 비난
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856901].name
   limit: do 40 znaków
   EN: Outlash
   PL: Potępienie
170. [[refraction2] Pasywka wroga [856901] — opis] 매 턴 시작 시 아군에게 호흡 1, 호흡 횟수 1 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856901].desc
   limit: do 120 znaków
   EN: At the start of every turn, apply 1 Poise and 1 Poise count to allies
   PL: Na początku każdej tury nakłada na sojuszników Oddech 1, licznik Oddechu 1
171. [[refraction2] Pasywka wroga [856902] — nazwa] 우월함
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856902].name
   limit: do 40 znaków
   EN: Superiority
   PL: Wyższość
172. [[refraction2] Pasywka wroga [856902] — opis] 이 유닛이 생존해있으면, 각 아군이 자신의 호흡 1 당 크리티컬 피해량 +5%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856902].desc
   limit: do 120 znaków
   EN: If this unit is alive, every ally gains +5% Critical Damage per Poise on self
   PL: Dopóki ta jednostka żyje, każdy sojusznik ma obrażenia krytyczne +5% za każdy punkt własnego Oddechu
173. [[refraction2] Pasywka wroga [856903] — nazwa] 남색 장미 3
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856903].name
   limit: do 40 znaków
   EN: Azure Rose 3
   PL: Granatowa Róża 3
174. [[refraction2] Pasywka wroga [856903] — opis] 피어남이 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856903].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [[refraction2] Pasywka wroga [856904] — nazwa] 부풀어오른 오만
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856904].name
   limit: do 40 znaków
   EN: Overinflated Pride
   PL: Wezbrana Pycha
176. [[refraction2] Pasywka wroga [856904] — opis] 강화 상태일 때 턴 시작 시, 스킬의 효과로 부여하는 호흡 +1.\n강화 상태에서 사망 시 모든 적에게 호흡 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856904].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If starting a turn in a Power-up state, gain +1 more Poise with Skill effects\nIf killed during Power-up state, apply 4 Poise Count to all enemies
   PL: Na początku tury w stanie wzmocnienia Oddech nakładany umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich wrogów licznik Oddechu 4
177. [[refraction2] Pasywka wroga [856905] — nazwa] 남색 장미 5
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856905].name
   limit: do 40 znaków
   EN: Azure Rose 5
   PL: Granatowa Róża 5
178. [[refraction2] Pasywka wroga [856905] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856905].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [[refraction2] Pasywka wroga [857001] — nazwa] 시기
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857001].name
   limit: do 40 znaków
   EN: Jealousness
   PL: Zawiść
180. [[refraction2] Pasywka wroga [857001] — opis] 매 턴 시작 시 무작위 아군 2명에게 충전 횟수 1 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857001].desc
   limit: do 120 znaków
   EN: At the start of the turn, apply 1 Charge Count to 2 random allies
   PL: Na początku każdej tury nakłada na 2 losowych sojuszników licznik Ładunku 1
181. [[refraction2] Pasywka wroga [857002] — nazwa] 열등감
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857002].name
   limit: do 40 znaków
   EN: Inferiority Complex
   PL: Kompleks Niższości
182. [[refraction2] Pasywka wroga [857002] — opis] 이 유닛이 생존해있으면, 각 아군이 자신의 충전 횟수 1 당 피해량 +5%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857002].desc
   limit: do 120 znaków
   EN: If this unit is alive, each ally gains +5% Critical Damage per Charge Count on self
   PL: Dopóki ta jednostka żyje, każdy sojusznik ma obrażenia +5% za każdy punkt własnego licznika Ładunku
183. [[refraction2] Pasywka wroga [857003] — nazwa] 보란 장미 3
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857003].name
   limit: do 40 znaków
   EN: Purple Rose 3
   PL: Fioletowa Róża 3
184. [[refraction2] Pasywka wroga [857003] — opis] 피어남이 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857003].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [[refraction2] Pasywka wroga [857004] — nazwa] 번뜩이는 질투
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857004].name
   limit: do 40 znaków
   EN: Glaring Envy
   PL: Błyskająca Zazdrość
186. [[refraction2] Pasywka wroga [857004] — opis] 강화 상태일 때 턴 시작 시, 스킬의 효과로 부여하는 충전 횟수 +1.\n강화 상태에서 사망 시 모든 적에게 충전 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857004].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If starting a turn in a Power-up state, inflict +1 more Charge Count with Skill effects\nIf killed during Power-up state, apply 4 Charge Count to all enemies
   PL: Na początku tury w stanie wzmocnienia licznik Ładunku nakładany umiejętnościami +1.\nPo śmierci w stanie wzmocnienia nakłada na wszystkich wrogów licznik Ładunku 4
187. [[refraction2] Pasywka wroga [857005] — nazwa] 보란 장미 5
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857005].name
   limit: do 40 znaków
   EN: Purple Rose 5
   PL: Fioletowa Róża 5
188. [[refraction2] Pasywka wroga [857005] — opis] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=857005].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [[refraction2] Pasywka wroga [855605] — nazwa] 활짝 핀 죄악
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855605].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [[refraction2] Pasywka wroga [855605] — opis] 피어나는 죄 가 4가 되면 이번 전투동안 강화 상태가 됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855605].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [[refraction2] Pasywka wroga [855606] — nazwa] 덩쿨에 핀 장미
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855606].name
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [[refraction2] Pasywka wroga [855606] — opis] 장미 표지판이 제압되면 함께 제압됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855606].desc
   limit: do 120 znaków
   EN: Dies when Sign of Roses is defeated
   PL: Zostaje pokonana razem ze Znakiem Róż
193. [[refraction2] Pasywka wroga [854403] — nazwa] 옮겨붙는 불씨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854403].name
   limit: do 40 znaków
   EN: Spreading Ember
   PL: Przeskakująca Iskra
194. [[refraction2] Pasywka wroga [854403] — opis] 턴 종료 시 자신에게 <sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>이 있다면, <sprite name="WrappedCurseTagRe"><color=#a16a3b><u><link="WrappedCurseTagRe">얽혀온 저주 부적</color></link></u>을 가지고 있는 모든 대상에게 가지고 있는 <sprite name="Combustion"><color=#e30000><u><link="Combustion">화상</color></link></u>만큼 다음 턴에 화상 부여
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854403].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <sprite name="Combustion">, <color=#e30000>, <u>, <link="Combustion">, </color>, </link>, </u>, <sprite name="WrappedCurseTagRe">, <color=#a16a3b>, <link="WrappedCurseTagRe">
   EN: At the end of the turn, if this unit has <sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u>, inflict the same amount of <sprite name="Combustion"><color=#e30000><u><link="Combustion">Burn</color></link></u> to all units with <sprite name="WrappedCurseTagRe"><color=#a16a3b><u><link="WrappedCurseTagRe">Entangled Curse Talisman</color></link></u> next turn
   PL: Jeśli na koniec tury ma na sobie <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzenie</color></link></u>, nakłada na wszystkie cele mające <sprite name="WrappedCurseTagRe"><color=#a16a3b><u><link="WrappedCurseTagRe">Wplątany Talizman Klątwy</color></link></u> na następną turę Oparzenie równe własnemu <sprite name="Combustion"><color=#e30000><u><link="Combustion">Oparzeniu</color></link></u>
195. [[refraction2] Pasywka wroga [855607] — nazwa] 죄를 머금은 가시 덩쿨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855607].name
   limit: do 40 znaków
   EN: Sin-drenched Brambles
   PL: Ciernie Nasiąknięte Grzechem
196. [[refraction2] Pasywka wroga [855607] — opis] 매 턴마다 모든 부위가 면류관 효과를 가진 수감자 수만큼 보호 를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855607].desc
   limit: do 130 znaków
   EN: Every turn, all parts gain Protection equal to the number of Sinners with the Crown of Thorns effect
   PL: Co turę wszystkie części zyskują Ochronę równą liczbie Grzeszników z efektem Korona

## [refraction2_bokgak] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction2_bokgak
- grupa rozdziału/trybu: `refraction2_bokgak` · plik: `Skills_Abnormality_Refraction2_bokgak.json`

197. [Umiejętność wroga [962201] (ulepszenie 1) — nazwa] 얽혀가는 부적
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962201].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Talisman
   PL: Oplatający Talizman
198. [Umiejętność wroga [962201] (ulepszenie 1) — opis] [WhenUse] 대상에게 [WrappedCurseTagRe] 3 부여\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]을 발동 시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962201].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WrappedCurseTagRe], [DefeatDuel], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WrappedCurseTagRe] = 얽혀온 저주 부적 / Entangled Curse Talisman; [DefeatDuel] = [합 패배] / [Clash Lose]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Inflict 3 [WrappedCurseTagRe] on target\n\n[DefeatDuel]\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [WhenUse] Nakłada: [WrappedCurseTagRe] 3\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektu [Burst] celu
199. [Umiejętność wroga [962201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
200. [Umiejętność wroga [962201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 2, [Burst] (licznik +2)
201. [Umiejętność wroga [962202] (ulepszenie 1) — nazwa] 쌓여가는 저주
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962202].levelList[level=1].name
   limit: do 40 znaków
   EN: Cumulating Curse
   PL: Narastająca Klątwa
202. [Umiejętność wroga [962202] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 [WrappedCurseTagRe]만큼 [WrappedCurseTagRe] 부여\n- 대상에게 [WrappedCurseTagRe]이 없으면 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962202].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WrappedCurseTagRe]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WrappedCurseTagRe] = 얽혀온 저주 부적 / Entangled Curse Talisman
   EN: [WhenUse] Inflict [WrappedCurseTagRe] equal to [WrappedCurseTagRe] on target\n- If target does not have [WrappedCurseTagRe], inflict 3 [WrappedCurseTagRe]
   PL: [WhenUse] Nakłada: [WrappedCurseTagRe] o wartości równej temu efektowi celu\n- Jeśli cel nie ma efektu [WrappedCurseTagRe], nakłada 3 pkt tego efektu
203. [Umiejętność wroga [962202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 5 (licznik +2)
204. [Umiejętność wroga [962202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [962203] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].name
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
206. [Umiejętność wroga [962203] (ulepszenie 1) — opis] [WhenUse] 가지고 있는 [ReattachedCurseTag_Re]이 10개 이상이면, 코인 위력 -1\n[WhenUse] 대상의 [WrappedCurseTagRe]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]을 발동 시키지 않음\n[EndBattle] [ReattachedCurseTag_Re] 전부 소멸
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReattachedCurseTag_Re], [WrappedCurseTagRe], [SuperCoin], [DefeatDuel], [Burst], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReattachedCurseTag_Re] = 다시 붙여진 저주 부적 / Reattached Curse Talisman; [WrappedCurseTagRe] = 얽혀온 저주 부적 / Entangled Curse Talisman; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [Burst] = 파열 / Rupture; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] At 10+ [ReattachedCurseTag_Re], Coin Power -1\n[WhenUse] If target has 3+ [WrappedCurseTagRe], convert all Coins on this Skill into [SuperCoin]s\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] on target\n[EndBattle] All [ReattachedCurseTag_Re] expires
   PL: [WhenUse] Jeśli efekt [ReattachedCurseTag_Re] na sobie wynosi co najmniej 10: moc monety -1\n[WhenUse] Jeśli [WrappedCurseTagRe] celu wynosi co najmniej 3, każda moneta zmienia się w: [SuperCoin]\n[DefeatDuel]\n- Moc końcowa -10, obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektu [Burst] celu\n[EndBattle] [ReattachedCurseTag_Re] znika w całości
207. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst] and +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 2 (licznik +1)
208. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 5 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 5
212. [Umiejętność wroga [962203] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 5
213. [Umiejętność wroga [962204] (ulepszenie 1) — nazwa] 이전하는 부적
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962204].levelList[level=1].name
   limit: do 40 znaków
   EN: Transferring Talisman
   PL: Przenoszący się Talizman
214. [Umiejętność wroga [962204] (ulepszenie 1) — opis] [StartBattle] 모든 부위에 [Protection] 3 얻음\n[WhenUse] 대상의 [WrappedCurseTagRe]을 전부 소멸\n- 소멸시킨 만큼 [ReattachedCurseTag_Re] 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962204].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Protection], [WhenUse], [WrappedCurseTagRe], [ReattachedCurseTag_Re]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [WrappedCurseTagRe] = 얽혀온 저주 부적 / Entangled Curse Talisman; [ReattachedCurseTag_Re] = 다시 붙여진 저주 부적 / Reattached Curse Talisman
   EN: [StartBattle] All Parts gain 3 [Protection]\n[WhenUse] All [WrappedCurseTagRe] on target expires\n- Gain [ReattachedCurseTag_Re] equal to the [WrappedCurseTagRe] Stack expired
   PL: [StartBattle] Wszystkie części zyskują: [Protection] 3\n[WhenUse] Usuwa celowi cały efekt [WrappedCurseTagRe]\n- Zyskuje tyle samo: [ReattachedCurseTag_Re]
215. [Umiejętność wroga [962205] (ulepszenie 1) — nazwa] 복제되는 저주
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962205].levelList[level=1].name
   limit: do 40 znaków
   EN: Proliferating Curse
   PL: Mnożąca się Klątwa
216. [Umiejętność wroga [962205] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 [WrappedCurseTagRe]만큼 [WrappedCurseTagRe] 부여\n- 대상에게 [WrappedCurseTagRe]이 없으면 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962205].levelList[level=1].desc
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [962206] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].name
   (powtórzenie elementu 205 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [962206] (ulepszenie 1) — opis] [WhenUse] 가지고 있는 [ReattachedCurseTag_Re]이 10개 이상이면, 코인 위력 -1\n[WhenUse] 대상의 [WrappedCurseTagRe]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]을 발동 시키지 않음\n[EndBattle] [ReattachedCurseTag_Re] 전부 소멸
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [962206] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962206].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [962301] (ulepszenie 1) — nazwa] 6463
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962301].levelList[level=1].name
   limit: do 40 znaków
   EN: 6463
   PL: 6463
226. [Umiejętność wroga [962301] (ulepszenie 1) — opis] [AccumulatedPast] 50당 피해량 +10%\n[WhenUse] 자신의 [AccumulatedPast]가 홀수이면, 이 스킬의 피해량 +30%\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962301].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPast], [WhenUse], [DefeatDuel]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +10% damage for every 50 [AccumulatedPast] on self\n[WhenUse] If this unit's [AccumulatedPast] is an odd number, this Skill deals +30% damage\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +10% za każde 50 punktów efektu [AccumulatedPast]\n[WhenUse] Jeśli [AccumulatedPast] na sobie jest liczbą nieparzystą: obrażenia tej umiejętności +30%\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
227. [Umiejętność wroga [962301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [962301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 3
229. [Umiejętność wroga [962302] (ulepszenie 1) — nazwa] 6753
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962302].levelList[level=1].name
   limit: do 40 znaków
   EN: 6753
   PL: 6753
230. [Umiejętność wroga [962302] (ulepszenie 1) — opis] [AccumulatedPast] 50당 피해량 +10%\n[WhenUse] 자신의 [AccumulatedPast]가 짝수이면, [Protection] 3 얻음 (턴당 1회)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962302].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPast], [WhenUse], [Protection]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: Deal +10% damage for every 50 [AccumulatedPast]\n[WhenUse] If this unit's [AccumulatedPast] is an even number, gain 3 [Protection] (once per turn)
   PL: Obrażenia +10% za każde 50 punktów efektu [AccumulatedPast]\n[WhenUse] Jeśli [AccumulatedPast] na sobie jest liczbą parzystą, zyskuje: [Protection] 3 (1 raz na turę)
231. [Umiejętność wroga [962302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
232. [Umiejętność wroga [962303] (ulepszenie 1) — nazwa] 853
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].name
   limit: do 40 znaków
   EN: 853
   PL: 853
233. [Umiejętność wroga [962303] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 5당 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Clash Power +1 for every 5 [Breath] on self (max 3)
   PL: [WhenUse] Siła starcia +1 za każde 5 punktów efektu [Breath] na sobie (maks. 3)
234. [Umiejętność wroga [962303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [962303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 50% zadanych obrażeń
236. [Umiejętność wroga [962303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AccumulatedPast]당 피해량 +1% (최대 50%)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AccumulatedPast]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AccumulatedPast] = 축적된 과거 / Accumulated Past
   EN: [OnSucceedAttack] Deal +1% damage for every [AccumulatedPast] (max 50%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [AccumulatedPast] (maks. 50%)
237. [Umiejętność wroga [962304] (ulepszenie 1) — nazwa] 5384
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].name
   limit: do 40 znaków
   EN: 5384
   PL: 5384
238. [Umiejętność wroga [962304] (ulepszenie 1) — opis] [WhenUse] 모든 부위에 [Breath] 3, [Breath] 횟수 3을 얻음\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] All Parts gain 3 [Breath] and +3 [Breath] Count\n\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Wszystkie części zyskują: [Breath] 3 (licznik +3)\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
239. [Umiejętność wroga [962304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [962304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath] on self
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe wartości efektu [Breath] na sobie
241. [Umiejętność wroga [962304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [962304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 3당 피해량 +20% (최대 100%)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Deal +20% damage for every 3 [Breath] (max 100%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +20% za każde 3 punkty efektu [Breath] (maks. 100%)
243. [Umiejętność wroga [962304] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 4를 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] All Parts gain 4 [Breath]
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 4
244. [Umiejętność wroga [962305] (ulepszenie 1) — nazwa] 6475384
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].name
   limit: do 40 znaków
   EN: 6475384
   PL: 6475384
245. [Umiejętność wroga [962305] (ulepszenie 1) — opis] 자신의 [Breath]이 7이상이면, 코인 위력 +1\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [DefeatDuel]
   znaczenie tagów: [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: At 7+ [Breath], Coin Power +1\n\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Breath] na sobie wynosi co najmniej 7: moc monety +1\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
246. [Umiejętność wroga [962305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [962305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath]이 5이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Jeśli [Breath] na sobie wynosi co najmniej 5: obrażenia przełamania równe 50% zadanych obrażeń
248. [Umiejętność wroga [962305] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 8, [Breath] 횟수 4를 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] All Parts gain 8 [Breath] and +4 [Breath] Count
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 8 (licznik +4)
249. [Umiejętność wroga [962306] (ulepszenie 1) — nazwa] 974569A
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962306].levelList[level=1].name
   limit: do 40 znaków
   EN: 974569A
   PL: 974569A
250. [Umiejętność wroga [962306] (ulepszenie 1) — opis] 자신의 [Breath]이 10 이상이면, 스킬 위력 +2
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 10+ [Breath], Skill Power +2
   PL: Jeśli [Breath] na sobie wynosi co najmniej 10: moc umiejętności +2
251. [Umiejętność wroga [962306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AccumulatedPast]당 피해량 +1% (최대 200%)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccumulatedPast]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past
   EN: Deal +1% damage for every [AccumulatedPast] (max 200%)
   PL: Obrażenia +1% za każdy punkt efektu [AccumulatedPast] (maks. 200%)
252. [Umiejętność wroga [962401] (ulepszenie 1) — nazwa] 침울한 신음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962401].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Moan
   PL: Ponury Jęk
253. [Umiejętność wroga [962401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Sinking]의 합 3당 최종 위력 +1 (최대 2)\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962401].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Sinking], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Burst] + [Sinking]) on target (max 2)\n\n[DefeatDuel]\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy efektów [Burst] i [Sinking] celu (maks. 2)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu
254. [Umiejętność wroga [962401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność wroga [962401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
256. [Umiejętność wroga [962402] (ulepszenie 1) — nazwa] 몰아치는 침잠
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962402].levelList[level=1].name
   limit: do 40 znaków
   EN: Unrelenting Sinking
   PL: Nawałnica Przygnębienia
257. [Umiejętność wroga [962402] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Sinking]의 합 3당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Final Power +1 for every 3 ([Burst] + [Sinking]) on target (max 2)
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy efektów [Burst] i [Sinking] celu (maks. 2)
258. [Umiejętność wroga [962402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
259. [Umiejętność wroga [962402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
260. [Umiejętność wroga [962403] (ulepszenie 1) — nazwa] 슬픔의 반동
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962403].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Recoil
   PL: Odrzut Smutku
261. [Umiejętność wroga [962403] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Sinking]의 합 3당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962403].levelList[level=1].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [962403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
263. [Umiejętność wroga [962403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
264. [Umiejętność wroga [962404] (ulepszenie 1) — nazwa] 슬픔의 격류
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962404].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Torrent
   PL: Rwący Nurt Smutku
265. [Umiejętność wroga [962404] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Sinking]의 합 3당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962404].levelList[level=1].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [962404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
267. [Umiejętność wroga [962404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
268. [Umiejętność wroga [962404] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Burst] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962404].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 2 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: [Burst] 2
269. [Umiejętność wroga [962405] (ulepszenie 1) — nazwa] 무언가를 찾는 울음소리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962405].levelList[level=1].name
   limit: do 40 znaków
   EN: Cries Seeking Something
   PL: Płacz, który czegoś szuka
270. [Umiejętność wroga [962405] (ulepszenie 1) — opis] 낡은 우산당 피해량 +25%\n[WhenUse] 살아있는 낡은 우산당 합 위력 +2\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]과 [Sinking]을 발동 시키지 않음\n[EndBattle] 낡은 우산 모두 소멸\n[EndBattle] 1턴에 얻은 [WaveFoxUmbrella]만큼 [WaveFoxUmbrella]을 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962405].levelList[level=1].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [Burst], [Sinking], [EndBattle], [WaveFoxUmbrella]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [EndBattle] = [턴 종료 시] / [Turn End]; [WaveFoxUmbrella] = 보호 우산 / Protection Umbrella
   EN: Deal +25% damage for every Old Umbrella\n[WhenUse] Clash Power +2 for every surviving Old Umbrella\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] and [Sinking] on target\n\n[EndBattle] All Old Umbrella expires\n[EndBattle] Gain [WaveFoxUmbrella] equal to the [WaveFoxUmbrella] Stack gained in the first turn
   PL: Obrażenia +25% za każdy Stary Parasol\n[WhenUse] Siła starcia +2 za każdy żywy Stary Parasol\n[DefeatDuel]\n- Moc końcowa -10, obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektów [Burst] i [Sinking] celu\n[EndBattle] Wszystkie Stare Parasole znikają\n[EndBattle] Zyskuje: [WaveFoxUmbrella] w liczbie zyskanej w 1. turze
271. [Umiejętność wroga [962405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność wroga [962405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
273. [Umiejętność wroga [962406] (ulepszenie 1) — nazwa] 기다림
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962406].levelList[level=1].name
   limit: do 40 znaków
   EN: Waiting
   PL: Czekanie
274. [Umiejętność wroga [962406] (ulepszenie 1) — opis] [StartBattle] 모든 적 정신력 -20
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All enemies lose 20 SP
   PL: [StartBattle] Poczytalność wszystkich wrogów -20
275. [Umiejętność wroga [962407] (ulepszenie 1) — nazwa] 날카로운 반응
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962407].levelList[level=1].name
   limit: do 40 znaków
   EN: Volatile Reaction
   PL: Nerwowa Reakcja
276. [Umiejętność wroga [962407] (ulepszenie 1) — opis] [StartBattle] [Thorn]를 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962407].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Thorn]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Thorn] = 가시 / Thorns
   EN: [StartBattle] Gain [Thorn]
   PL: [StartBattle] Zyskuje: [Thorn]
277. [Umiejętność wroga [962408] (ulepszenie 1) — nazwa] 날카로운 반응
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962408].levelList[level=1].name
   limit: do 40 znaków
   EN: Volatile Response
   PL: Nerwowa Reakcja
278. [Umiejętność wroga [962408] (ulepszenie 1) — opis] [StartBattle] [Thorn]를 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962408].levelList[level=1].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [962409] (ulepszenie 1) — nazwa] 애원하는 울음소리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962409].levelList[level=1].name
   limit: do 40 znaków
   EN: Pleading Cries
   PL: Błagalny Płacz
280. [Umiejętność wroga [962409] (ulepszenie 1) — opis] 합 진행 시 살아있는 낡은 우산당 합 위력 +2\n낡은 우산당 피해량 +25%\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]과 [Sinking]을 발동 시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962409].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [Burst], [Sinking]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: In a Clash, Clash Power +2 for every surviving Old Umbrella\nDeal +25% damage for every Old Umbrella\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] and [Sinking] on target
   PL: W starciu siła starcia +2 za każdy żywy Stary Parasol\nObrażenia +25% za każdy Stary Parasol\n[DefeatDuel]\n- Moc końcowa -10, obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektów [Burst] i [Sinking] celu
281. [Umiejętność wroga [962409] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962409].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [962409] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962409].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [962501] (ulepszenie 1) — nazwa] 흩뿌려지는 슬픔
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962501].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Sorrow
   PL: Rozsiewany Smutek
284. [Umiejętność wroga [962501] (ulepszenie 1) — opis] [EndSkill] 모든 적의 [Burst] 횟수 3, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Burst], [Sinking]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [EndSkill] Inflict +3 [Burst] Count and +3 [Sinking] Count on all enemies
   PL: [EndSkill] Wszyscy wrogowie: [Burst] (licznik +3), [Sinking] (licznik +3)
285. [Umiejętność wroga [961801] (ulepszenie 1) — nazwa] 맞물리는 순간
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961801].levelList[level=1].name
   limit: do 40 znaków
   EN: Interlocking Moment
   PL: Zazębiona Chwila
286. [Umiejętność wroga [961801] (ulepszenie 1) — opis] [Charge] 횟수 3당 기본 위력 +1\n[WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961801].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Gain Base Power +1 for every 3 [Charge] Count\n[WhenUse] Gain +3 [Charge] Count\n[DefeatDuel] Consume 2 [Charge] Count
   PL: Moc bazowa +1 za każde 3 punkty licznika [Charge]\n[WhenUse] Zyskuje: [Charge] (licznik +3)\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
287. [Umiejętność wroga [961801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [InterlockingTimeBokGak] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [InterlockingTimeBokGak]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [InterlockingTimeBokGak] = 맞물리는 시간 / Interlocking Time
   EN: [OnSucceedAttack] Inflict 1 [InterlockingTimeBokGak]
   PL: [OnSucceedAttack] Nakłada: [InterlockingTimeBokGak] 1
288. [Umiejętność wroga [961801] (ulepszenie 1) — moneta 1, efekt 2 — opis] - 대상에게 부정적인 효과가 있으면, 대신 [InterlockingTimeBokGak] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [InterlockingTimeBokGak]
   znaczenie tagów: [InterlockingTimeBokGak] = 맞물리는 시간 / Interlocking Time
   EN: - If target has a negative effect, inflict 2 [InterlockingTimeBokGak] instead
   PL: - Jeśli cel ma negatywny efekt, zamiast tego nakłada: [InterlockingTimeBokGak] 2
289. [Umiejętność wroga [961801] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961801].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [961802] (ulepszenie 1) — nazwa] 시간 흡수
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961802].levelList[level=1].name
   limit: do 40 znaków
   EN: Siphon Time
   PL: Wchłonięcie Czasu
291. [Umiejętność wroga [961802] (ulepszenie 1) — opis] [Charge] 횟수 3당 기본 위력 +1\n[WhenUse] 자신의 [Charge] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [WhenUse]
   znaczenie tagów: [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]
   EN: Base Power +1 for every 3 [Charge] Count\n[WhenUse] Gain +4 [Charge] Count
   PL: Moc bazowa +1 za każde 3 punkty licznika [Charge]\n[WhenUse] Zyskuje: [Charge] (licznik +4)
292. [Umiejętność wroga [961802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [TimeRental_Re] 3 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TimeRental_Re]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TimeRental_Re] = 시간 대여 / Borrowed Time
   EN: [OnSucceedAttack] Gain 3 [TimeRental_Re] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [TimeRental_Re] 3
293. [Umiejętność wroga [961802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
294. [Umiejętność wroga [961803] (ulepszenie 1) — nazwa] 가속되는 순간
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].name
   limit: do 40 znaków
   EN: Accelerating Moment
   PL: Przyspieszająca Chwila
295. [Umiejętność wroga [961803] (ulepszenie 1) — opis] [TimeRental_Re]당 기본 위력 +1\n[DefeatDuel]\n- 자신의 [Charge] 횟수 3 소모\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [TimeRental_Re], [DefeatDuel], [Charge]
   znaczenie tagów: [TimeRental_Re] = 시간 대여 / Borrowed Time; [DefeatDuel] = [합 패배] / [Clash Lose]; [Charge] = 충전 / Charge
   EN: Base Power +1 for every [TimeRental_Re]\n\n[DefeatDuel]\n- Consume 3 [Charge] Count\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: Moc bazowa +1 za każdy punkt efektu [TimeRental_Re]\n[DefeatDuel]\n- Zużywa: [Charge] (licznik 3)\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
296. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
298. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [InterlockingTimeBokGak] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [InterlockingTimeBokGak] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [InterlockingTimeBokGak]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [InterlockingTimeBokGak] = 맞물리는 시간 / Interlocking Time
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [InterlockingTimeBokGak]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [InterlockingTimeBokGak] 1
300. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +4 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +4)
302. [Umiejętność wroga [961803] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [TimeRental_Re]당 피해량 +20%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [TimeRental_Re]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TimeRental_Re] = 시간 대여 / Borrowed Time
   EN: [UnBrokenCoinOnSucceedAttack] Deal +20% damage for every [TimeRental_Re]
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +20% za każdy punkt efektu [TimeRental_Re]
303. [Umiejętność wroga [961804] (ulepszenie 1) — nazwa] 충전 방어
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961804].levelList[level=1].name
   limit: do 40 znaków
   EN: Charged Defense
   PL: Naładowana Obrona
304. [Umiejętność wroga [961804] (ulepszenie 1) — opis] [StartBattle] 자신의 충전 횟수 2 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Charge]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge
   EN: [StartBattle] Gain +2 [Charge] Count
   PL: [StartBattle] Zyskuje: Ładunek (licznik +2)
305. [Umiejętność wroga [962001] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962001].levelList[level=1].name
   limit: do 40 znaków
   EN: Snagged Lure
   PL: Połknięta Przynęta
306. [Umiejętność wroga [962001] (ulepszenie 1) — opis] [CantDuel]\n[FairyCharm]에 걸린 수감자를 우선으로 지정\n공격 가중치가 [FairyCharm]에 걸린 수감자 수만큼 적용됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962001].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [FairyCharm]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [FairyCharm] = 매혹 / Charmed
   EN: [CantDuel]\nPrioritizes Sinners who are [FairyCharm]\nThis Skill's Atk Weight = Number of Sinners who are [FairyCharm]
   PL: [CantDuel]\nWybiera najpierw Grzeszników z efektem [FairyCharm]\nWaga ataku równa liczbie Grzeszników z efektem [FairyCharm]
307. [Umiejętność wroga [962001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [962001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
309. [Umiejętność wroga [962001] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 15 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962001].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core and Body heal 15 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 15 pkt HP
310. [Umiejętność wroga [962002] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962002].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Roots
   PL: Wwiercające się Korzenie
311. [Umiejętność wroga [962002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [962002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
313. [Umiejętność wroga [962003] (ulepszenie 1) — nazwa] 확산하는 뿌리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962003].levelList[level=1].name
   limit: do 40 znaków
   EN: Expanding Roots
   PL: Rozrastające się Korzenie
314. [Umiejętność wroga [962003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
315. [Umiejętność wroga [962003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
316. [Umiejętność wroga [962004] (ulepszenie 1) — nazwa] 침식하는 줄기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962004].levelList[level=1].name
   limit: do 40 znaków
   EN: Infusing Stems
   PL: Przenikające Łodygi
317. [Umiejętność wroga [962004] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
318. [Umiejętność wroga [962004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [962004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst] 수치당 피해량 +5% (최대 100%)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +5% damage for every [Burst] on target (max 100%)
   PL: [OnSucceedAttack] Obrażenia +5% za każdy punkt efektu [Burst] celu (maks. 100%)
320. [Umiejętność wroga [962005] (ulepszenie 1) — nazwa] 드러난 심연
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962005].levelList[level=1].name
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [962005] (ulepszenie 1) — opis] 대상의 [Burst]이 5이상이면, 피해량 +100%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962005].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [DefeatDuel]
   znaczenie tagów: [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has 5+ [Burst], deal +100% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Burst] celu wynosi co najmniej 5: obrażenia +100%\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
322. [Umiejętność wroga [962005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Umiejętność wroga [962006] (ulepszenie 1) — nazwa] 매혹된 자아
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962006].levelList[level=1].name
   limit: do 40 znaków
   EN: Charmed Consciousness
   PL: Oczarowana Jaźń
324. [Umiejętność wroga [962006] (ulepszenie 1) — opis] 요정 초롱을 공격할 때 피해가 0으로 적용됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962006].levelList[level=1].desc
   limit: do 120 znaków
   EN: Attacking Faelantern deals 0 damage
   PL: Przy ataku na Wróżkowa Latarnia obrażenia wynoszą 0
325. [Umiejętność wroga [962007] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962007].levelList[level=1].name
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [962007] (ulepszenie 1) — opis] [CantDuel]\n[FairyCharm]에 걸린 수감자를 우선으로 지정\n공격 가중치가 [FairyCharm]에 걸린 수감자 수만큼 적용됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962007].levelList[level=1].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Umiejętność wroga [962007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +3)
328. [Umiejętność wroga [962007] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962007].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +3)
329. [Umiejętność wroga [962007] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 30 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962007].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core and Body heal 30 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 30 pkt HP
330. [Umiejętność wroga [962101] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962101].levelList[level=1].name
   limit: do 40 znaków
   EN: Bite
   PL: Rozszarpanie Zębami
331. [Umiejętność wroga [962101] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 2 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 기본 위력 +2\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962101].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 2 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Base Power +2\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 2\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Zużywa: [SelfCharge] 1
332. [Umiejętność wroga [962101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +2)
333. [Umiejętność wroga [962102] (ulepszenie 1) — nazwa] 꼬리찌르기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962102].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Poke
   PL: Dźgnięcie Ogonem
334. [Umiejętność wroga [962102] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 2 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962102].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 2 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 2\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\n[DefeatDuel] Zużywa: [SelfCharge] 1
335. [Umiejętność wroga [962102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Umiejętność wroga [962102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Umiejętność wroga [962103] (ulepszenie 1) — nazwa] 감아 조이기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962103].levelList[level=1].name
   limit: do 40 znaków
   EN: Wrapping Coil
   PL: Oplecenie i Ściśnięcie
338. [Umiejętność wroga [962103] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 3 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 기본 위력 +2\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962103].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 3 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Base Power +2\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 3\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Zużywa: [SelfCharge] 1
339. [Umiejętność wroga [962103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność wroga [962103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
341. [Umiejętność wroga [962103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 2
342. [Umiejętność wroga [962104] (ulepszenie 1) — nazwa] 전류 주입
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962104].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Load
   PL: Ładunek Elektryczny
343. [Umiejętność wroga [962104] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n대상에게 [Paralysis]가 있다면 피해량 +30%\n[DefeatDuel] [SelfCharge] 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962104].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [Paralysis], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 1 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\nIf target has [Paralysis], deal +30% damage\n[DefeatDuel] Lose 2 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%\n[DefeatDuel] Zużywa: [SelfCharge] 2
344. [Umiejętność wroga [962104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
345. [Umiejętność wroga [962104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 3
346. [Umiejętność wroga [962105] (ulepszenie 1) — nazwa] 전기 방류
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962105].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie Prądu
347. [Umiejętność wroga [962105] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n대상에게 [Paralysis]가 있다면 피해량 +30%\n[DefeatDuel] [SelfCharge] 3 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962105].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [Paralysis], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 1 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\nIf target has [Paralysis], deal +30% damage\n[DefeatDuel] Lose 3 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%\n[DefeatDuel] Zużywa: [SelfCharge] 3
348. [Umiejętność wroga [962105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [962105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [962105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Umiejętność wroga [962106] (ulepszenie 1) — nazwa] 전기 방출
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962106].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Discharge
   PL: Wyładowanie Elektryczne
352. [Umiejętność wroga [962106] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n대상에게 [Paralysis]가 있다면 피해량 +30%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962106].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [Paralysis]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [Paralysis] = 마비 / Paralyze
   EN: [StartBattle] Gain 1 [SelfCharge]\nIf target has [Paralysis], deal +30% damage
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%
353. [Umiejętność wroga [962106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [962106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 5 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 5
355. [Umiejętność wroga [962107] (ulepszenie 1) — nazwa] 초고압 전기 방출
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].name
   limit: do 50 znaków
   EN: High-voltage Electric Discharge
   PL: Wysokonapięciowe Wyładowanie
356. [Umiejętność wroga [962107] (ulepszenie 1) — opis] [WhenUse] 자신의 [SelfCharge]이 7초과라면, 초과된 [SelfCharge]마다 피해량 +10% (최대 120%)\n[WhenUse] 가지고 있는 [SelfCharge] 전부 소모하고, 소모한 [SelfCharge]이 10 이상이면, 합 위력 +5\n[DefeatDuel] 이 공격 스킬이 가하는 피해는 0이 됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SelfCharge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SelfCharge] = 자가 충전 / Self-charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At more than 7 [SelfCharge], deal +10% damage for every excess [SelfCharge] past 7 (max 120%)\n[WhenUse] Lose all [SelfCharge] on self; if this unit lost 10+ [SelfCharge], gain Clash Power +5\n[DefeatDuel] This Attack Skill deals 0 damage
   PL: [WhenUse] Jeśli [SelfCharge] na sobie przekracza 7: obrażenia +10% za każdy nadmiarowy punkt efektu [SelfCharge] (maks. 120%)\n[WhenUse] Zużywa cały efekt [SelfCharge]; jeśli zużyto co najmniej 10 [SelfCharge]: siła starcia +5\n[DefeatDuel] Obrażenia zadawane tą umiejętnością ataku wynoszą 0
357. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 메인 대상에게 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vulnerable] on the main target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na główny cel: [Vulnerable] 2
359. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ElectricStorage] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ElectricStorage]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ElectricStorage] = 축전 / Capacitor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ElectricStorage]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [ElectricStorage] 1
361. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 메인 대상에게 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis] on the main target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na główny cel: [Paralysis] 3
362. [Umiejętność wroga [962107] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] 대상이 [ElectricStorage] 상태일 때, 이 코인 최종 피해량의 40%만큼 고정 피해
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962107].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ElectricStorage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ElectricStorage] = 축전 / Capacitor
   EN: [OnSucceedAttack] If target has [ElectricStorage], deal 40% of this Coin's final damage as fixed damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [ElectricStorage]: stałe obrażenia równe 40% końcowych obrażeń tej monety
363. [Umiejętność wroga [962108] (ulepszenie 1) — nazwa] 똬리틀기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962108].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w Kłębek
364. [Umiejętność wroga [962108] (ulepszenie 1) — opis] [TurnStartBattle] 머리 부위 현재 체력만큼 보호막 얻음\n[EndBattle] 머리 부위에 보호막이 있으면, 다음 턴에 [SelfCharge] 10 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962108].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [TurnStartBattle], [EndBattle], [SelfCharge]
   znaczenie tagów: [TurnStartBattle] = [턴 시작 시] / [Turn Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [SelfCharge] = 자가 충전 / Self-charge
   EN: [TurnStartBattle] The Head Part gains Shield by its current HP\n[EndBattle] If the Head Part has Shield, gain 10 [SelfCharge] next turn
   PL: [TurnStartBattle] Zyskuje Tarczę równą obecnemu HP części Głowa\n[EndBattle] Jeśli część Głowa ma Tarczę, zyskuje na następną turę: [SelfCharge] 10
365. [Umiejętność wroga [962109] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962109].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Head
   PL: Wijąca się Głowa
366. [Umiejętność wroga [962109] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n대상이 수비 스킬을 장착했으면, 피해량 -100%\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[WhenUse] 대상이 수비 스킬을 장착했으면, [SelfCharge] 2 소모\n[DefeatDuel] [SelfCharge] 2 추가 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962109].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [Paralysis], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [Paralysis] = 마비 / Paralyze; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets that have the lowest HP\nIf target has [Paralysis], deal +50% damage\nIf target has used a Defense Skill, deal -100% damage\nBase Power +1 for every [SelfCharge]\n[WhenUse] Lose 1 [SelfCharge]\n[WhenUse] If target has equipped Defense Skills, lose 2 [SelfCharge]\n[DefeatDuel] Lose 2 additional [SelfCharge]
   PL: Atakuje najpierw wroga z najniższym HP\nJeśli cel ma efekt [Paralysis]: obrażenia +50%\nJeśli cel ma założoną umiejętność obronną: obrażenia -100%\nMoc bazowa +1 za każdy punkt efektu [SelfCharge]\n[WhenUse] Zużywa: [SelfCharge] 1\n[WhenUse] Jeśli cel ma założoną umiejętność obronną, zużywa: [SelfCharge] 2\n[DefeatDuel] Zużywa dodatkowo: [SelfCharge] 2
367. [Umiejętność wroga [962109] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962109].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Umiejętność wroga [962109] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962109].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [962110] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962110].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Tail
   PL: Wijący się Ogon
370. [Umiejętność wroga [962110] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n대상이 수비 스킬을 장착했으면, 피해량 -100%\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[WhenUse] 대상이 수비 스킬을 장착했으면, [SelfCharge] 2 소모\n[DefeatDuel] [SelfCharge] 2 추가 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962110].levelList[level=1].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [962110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
372. [Umiejętność wroga [962110] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962110].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [962110] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962110].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [960101] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960101].levelList[level=1].name
   limit: do 40 znaków
   EN: Wanna Get Drunk?
   PL: Chcesz się upić?
375. [Umiejętność wroga [960101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5 (licznik +2)
376. [Umiejętność wroga [960102] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960102].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Share the Drink!
   PL: Podzielmy się trunkiem!
377. [Umiejętność wroga [960102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [960102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 본체와 이 스킬을 사용한 부위의 체력 5% 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] The Core and the Part that used this Skill heal 5% HP
   PL: [OnSucceedAttack] Korpus i część używająca tej umiejętności odzyskują 5% HP
379. [Umiejętność wroga [960103] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960103].levelList[level=1].name
   limit: do 40 znaków
   EN: This is All I Got!
   PL: Tylko tyle mi zostało!
380. [Umiejętność wroga [960103] (ulepszenie 1) — opis] [Vibration]을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Prioritize targets that have [Vibration]
   PL: Atakuje najpierw cel z efektem [Vibration]
381. [Umiejętność wroga [960103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
382. [Umiejętność wroga [960103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수만큼 [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] equal to [Vibration] Count on target
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (tyle razy, ile wynosi licznik efektu [Vibration] celu)
383. [Umiejętność wroga [960103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Consume all [Vibration] Count on target
   PL: [OnSucceedAttack] Zużywa cały licznik efektu [Vibration] celu
384. [Umiejętność wroga [960104] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have This!
   PL: To wypiję ja!
385. [Umiejętność wroga [960104] (ulepszenie 1) — opis] [TipsinessRail]가 없는 대상 우선 공격\n대상에게 [TipsinessRail]가 없다면, 합 위력 +8\n[WhenUse] 대상이 [TipsinessRail]가 없다면, 피해량 +200%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [TipsinessRail], [WhenUse], [DefeatDuel]
   znaczenie tagów: [TipsinessRail] = 취기 / Tipsy; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets that do not have [TipsinessRail]\nIf target does not have [TipsinessRail], Clash Power +8\n[WhenUse] If target does not have [TipsinessRail], deal +200% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje najpierw cel bez efektu [TipsinessRail]\nJeśli cel nie ma efektu [TipsinessRail]: siła starcia +8\n[WhenUse] Jeśli cel nie ma efektu [TipsinessRail]: obrażenia +200%\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
386. [Umiejętność wroga [960104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność wroga [960104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [TipsinessRail]가 5 이상이라면, 가하는 피해가 0이 됨.
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TipsinessRail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TipsinessRail] = 취기 / Tipsy
   EN: [OnSucceedAttack] If target has 5+ [TipsinessRail], deal 0 damage
   PL: [OnSucceedAttack] Jeśli [TipsinessRail] celu wynosi co najmniej 5: zadawane obrażenia wynoszą 0.
388. [Umiejętność wroga [960104] (ulepszenie 1) — moneta 1, efekt 3 — opis] 신사 요정이 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: Fairy Gentleman becomes Staggered next turn
   PL: Wróżkowy Dżentelmen w następnej turze zostaje przełamany
389. [Umiejętność wroga [960104] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [TipsinessRail]를 전부 소모 시킴
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TipsinessRail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TipsinessRail] = 취기 / Tipsy
   EN: [OnSucceedAttack] Remove all [TipsinessRail] on target
   PL: [OnSucceedAttack] Zużywa cały efekt [TipsinessRail]
390. [Umiejętność wroga [960105] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960105].levelList[level=1].name
   limit: do 40 znaków
   EN: You Like This Brew?
   PL: Smakuje ci ten wróżkowy trunek?
391. [Umiejętność wroga [960105] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Binding] 3 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: [WhenUse] Gain 3 [Binding] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Binding] 3
392. [Umiejętność wroga [960106] (ulepszenie 1) — nazwa] 한 잔 할텐가?
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].name
   limit: do 40 znaków
   EN: Have a Swig!
   PL: Napijesz się?
393. [Umiejętność wroga [960106] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 굴절된 요정주 소환\n[DefeatDuel] 굴절된 요정주 체력 50%로 소환됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Summon Refracted Fairy Wine next turn\n[DefeatDuel] Refracted Fairy Wine summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] W następnej turze przywołuje: Załamane Wróżkowe Wino\n[DefeatDuel] Załamane Wróżkowe Wino zostaje przywołane z 50% HP\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
394. [Umiejętność wroga [960106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [960106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 5
396. [Umiejętność wroga [960106] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]
397. [Umiejętność wroga [960201] (ulepszenie 1) — nazwa] 달콤한 요정주
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960201].levelList[level=1].name
   limit: do 40 znaków
   EN: Sweet Fairy Wine
   PL: Słodkie Wróżkowe Wino
398. [Umiejętność wroga [960301] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960301].levelList[level=1].name
   limit: do 40 znaków
   EN: Skim Wounds
   PL: Przejechanie po Ranach
399. [Umiejętność wroga [960301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 2이상일 때, [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 2+ [Laceration] Count, inflict 5 [Laceration]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 2, nakłada: [Laceration] 5
400. [Umiejętność wroga [960301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 2이상일 때, [Paralysis] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If target has 2+ [Laceration] Count, inflict 1 [Paralysis]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 2, nakłada: [Paralysis] 1
401. [Umiejętność wroga [960301] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960301].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +4)
402. [Umiejętność wroga [960302] (ulepszenie 1) — nazwa] 옭아매인 상처
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960302].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangled Injury
   PL: Oplecione Rany
403. [Umiejętność wroga [960302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Umiejętność wroga [960303] (ulepszenie 1) — nazwa] 묻어오는 살점
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960303].levelList[level=1].name
   limit: do 40 znaków
   EN: Smeared Flesh
   PL: Przylepione Strzępy Ciała
405. [Umiejętność wroga [960303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Umiejętność wroga [960303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 [Laceration]을 가지고 있다면, 본체와 이 스킬을 사용한 부위 체력 25 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], the Core and the Part that used this Skill heal 25 HP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], Korpus i część używająca tej umiejętności odzyskują po 25 pkt HP
407. [Umiejętność wroga [960303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 2이상일 때 [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 2+ [Laceration] Count, inflict 5 [Laceration]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 2, nakłada: [Laceration] 5
408. [Umiejętność wroga [960303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 [Laceration]을 가지고 있다면, 본체와 이 스킬을 사용한 부위 체력 25 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Umiejętność wroga [960304] (ulepszenie 1) — nazwa] 드리우는 그늘
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].name
   limit: do 40 znaków
   EN: Casting Shade
   PL: Rzucany Cień
410. [Umiejętność wroga [960304] (ulepszenie 1) — opis] [Laceration] 위력이 가장 높은 대상 우선 공격\n[StartBattle] 다음 턴에 굴절된 클로버 생성\n[DefeatDuel] 굴절된 클로버의 체력이 50%인 상태로 생성됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [StartBattle], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes target that has the most [Laceration] Potency\n[StartBattle] Summon Refracted Clover next turn\n[DefeatDuel] Refracted Clover summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje najpierw cel z największą mocą efektu [Laceration]\n[StartBattle] W następnej turze tworzy: Załamana Koniczyna\n[DefeatDuel] Załamana Koniczyna zostaje utworzona z 50% HP\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
411. [Umiejętność wroga [960304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Umiejętność wroga [960304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 피해량 +(5 x 대상의 [Laceration] 위력 x [Laceration] 횟수)% (최대 200%)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Deal +(5 x [Laceration] on target x [Laceration] Count on target)% damage (max 200%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +(5 x moc efektu [Laceration] celu x licznik efektu [Laceration])% (maks. 200%)
413. [Umiejętność wroga [960304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 전부 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Consume all [Laceration] on target
   PL: [UnBrokenCoinOnSucceedAttack] Zużywa cały efekt [Laceration] celu
414. [Umiejętność wroga [960305] (ulepszenie 1) — nazwa] 소화
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960305].levelList[level=1].name
   limit: do 40 znaków
   EN: Churning
   PL: Trawienie
415. [Umiejętność wroga [960305] (ulepszenie 1) — opis] [StartBattle] 모든 부위 [Protection] 3 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] All Parts gain 3 [Protection]
   PL: [StartBattle] Wszystkie części zyskują: [Protection] 3
416. [Umiejętność wroga [960305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1당, 자신의 전체 체력의 1%만큼 본체와 이 스킬을 사용한 부위 체력 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal the Core and the Part that used this Skill by 1% of this unit's max HP for every [Laceration] on target
   PL: [OnSucceedAttack] Korpus i część używająca tej umiejętności odzyskują HP równe 1% całego HP za każdy punkt efektu [Laceration] celu
417. [Umiejętność wroga [960305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 1 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Consume 1 [Laceration] Count on target
   PL: [OnSucceedAttack] Zużywa: licznik efektu [Laceration] celu 1
418. [Umiejętność wroga [960501] (ulepszenie 1) — nazwa] 차원 베기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960501].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Slice
   PL: Przecięcie Wymiaru
419. [Umiejętność wroga [960501] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 [Charge] Count\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +3)\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
420. [Umiejętność wroga [960501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [960502] (ulepszenie 1) — nazwa] 연속 차원 베기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960502].levelList[level=1].name
   limit: do 50 znaków
   EN: Consecutive Dimensional Slice
   PL: Seria Przecięć Wymiaru
422. [Umiejętność wroga [960502] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960502].levelList[level=1].desc
   (powtórzenie elementu 419 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Umiejętność wroga [960502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 3 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 3
424. [Umiejętność wroga [960502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Umiejętność wroga [960503] (ulepszenie 1) — nazwa] 부산물 뱉기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960503].levelList[level=1].name
   limit: do 40 znaków
   EN: Discharge Byproducts
   PL: Wyplucie Produktów Ubocznych
426. [Umiejętność wroga [960503] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 4 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +4 [Charge] Count\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +4)\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
427. [Umiejętność wroga [960503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 314 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [960504] (ulepszenie 1) — nazwa] 공간 절단
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].name
   limit: do 40 znaków
   EN: Rip Space
   PL: Rozdarcie Przestrzeni
429. [Umiejętność wroga [960504] (ulepszenie 1) — opis] [Charge] 횟수가 10 이상이면, [Charge] 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n[Charge] 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80% (이 효과로 자신의 체력이 1 미만으로 감소하지 않음)\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [DefeatDuel], [Paralysis], [Burst]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [Burst] = 파열 / Rupture
   EN: At 10+ [Charge] Count, consume 10 [Charge] Count to gain Clash Power +5 and deal +100% damage\nAt less than 10 [Charge] Count, consume 100 Core HP. Deal +80% damage (This unit's HP cannot drop below 1 due to this Skill's effect)\n\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: Jeśli [Charge] ma licznik co najmniej 10, zużywa 10 licznika i: siła starcia +5, obrażenia +100%\nJeśli [Charge] ma licznik poniżej 10, Korpus traci 100 pkt HP; obrażenia +80% (ten efekt nie obniża własnego HP poniżej 1)\n[DefeatDuel] Działają poniższe efekty:\n- Zyskuje: [Paralysis] 2\n- Obrażenia -80%\n- Ta umiejętność nie przełamuje celu\n- Nie wywołuje efektu [Burst] celu
430. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Charge]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackHead] Gain +2 [Charge] Count
   PL: [OnSucceedAttackHead] Zyskuje: [Charge] (licznik +2)
432. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DimensionRift]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [DimensionRift]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [DimensionRift] 3
433. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 431 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [Umiejętność wroga [960504] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 432 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [960505] (ulepszenie 1) — nazwa] 준비된 반격
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960505].levelList[level=1].name
   limit: do 40 znaków
   EN: Prepared Retribution
   PL: Przygotowany Odwet
437. [Umiejętność wroga [960505] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +1 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +1)
438. [Umiejętność wroga [960505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Umiejętność wroga [960505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [960506] (ulepszenie 1) — nazwa] 부산물 토하기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960506].levelList[level=1].name
   limit: do 40 znaków
   EN: Vomit Byproducts
   PL: Zwymiotowanie Produktów Ubocznych
441. [Umiejętność wroga [960506] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 [DimensionRift]이 있다면, 피해량 +10%\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960506].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DimensionRift], [DefeatDuel], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift; [DefeatDuel] = [합 패배] / [Clash Lose]; [Charge] = 충전 / Charge
   EN: [WhenUse] If the main target has [DimensionRift], deal +10% damage\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Jeśli główny cel ma efekt [DimensionRift]: obrażenia +10%\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
442. [Umiejętność wroga [960506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [960506] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DimensionRift]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [DimensionRift]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [DimensionRift] 5
444. [Umiejętność wroga [960507] (ulepszenie 1) — nazwa] 고속 공간 절단
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960507].levelList[level=1].name
   limit: do 40 znaków
   EN: High-speed Rip Space
   PL: Szybkie Rozdarcie Przestrzeni
445. [Umiejętność wroga [960507] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel]\n- [Reduction] 2, [Paralysis] 1 얻음\n- 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n가장 많이 가지고 있는 포탈 효과만큼 합 위력 증가[TabExplain]\n자신이 가지고 있는 포탈 효과만큼 피해량 +10%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960507].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [Reduction], [Paralysis], [TabExplain]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Reduction] = 공격 위력 감소 / Attack Power Down; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[DefeatDuel]\n- Gain 2 [Reduction] and 1 [Paralysis]\n- Deal -90% damage and damage dealt by this Skill cannot Stagger the target\nGain Clash Power +1 for every most-owned Dimension effect on self\nDeal +10% damage for every Dimension effect on self
   PL: Można z nią podjąć starcie niezależnie od szybkości; do jej użycia nie ulega przełamaniu\n[DefeatDuel]\n- Zyskuje: [Reduction] 2, [Paralysis] 1\n- Obrażenia -90%, a obrażenia tej umiejętności nie przełamują celu\nSiła starcia rośnie o wartość najliczniejszego efektu portalu[TabExplain]\nObrażenia +10% za każdy punkt posiadanego efektu portalu
446. [Umiejętność wroga [960507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [960507] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960507].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 3
448. [Umiejętność wroga [960508] (ulepszenie 1) — nazwa] 기회 포착
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960508].levelList[level=1].name
   limit: do 40 znaków
   EN: Opportunity Spotted
   PL: Dostrzeżona Okazja
449. [Umiejętność wroga [960508] (ulepszenie 1) — opis] [WhenUse] 대상에게 [DimensionRift]이 있다면, 피해량 +20%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960508].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DimensionRift]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [WhenUse] If target has [DimensionRift], deal +20% damage
   PL: [WhenUse] Jeśli cel ma efekt [DimensionRift]: obrażenia +20%
450. [Umiejętność wroga [960508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [Umiejętność wroga [960509] (ulepszenie 1) — nazwa] 틈새 공격
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960509].levelList[level=1].name
   limit: do 40 znaków
   EN: Rift Attack
   PL: Atak Przez Szczelinę
452. [Umiejętność wroga [960509] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 [DimensionRift]이 있다면, 피해량 +10%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960509].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DimensionRift]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [WhenUse] If the main target has [DimensionRift], deal +10% damage
   PL: [WhenUse] Jeśli główny cel ma efekt [DimensionRift]: obrażenia +10%
453. [Umiejętność wroga [960509] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960509].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Umiejętność wroga [960601] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960601].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Leap
   PL: Skok Międzywymiarowy
455. [Umiejętność wroga [960601] (ulepszenie 1) — opis] 이 차원이 남아있다면, 피해량이 10% 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960601].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, deal +10% damage
   PL: Jeśli ten wymiar pozostał: obrażenia +10%
456. [Umiejętność wroga [960701] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960701].levelList[level=1].name
   (powtórzenie elementu 454 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [960701] (ulepszenie 1) — opis] 이 차원이 남아있다면, 본체 최대 체력이 20% 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960701].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, Core max HP +20%
   PL: Jeśli ten wymiar pozostał: maks. HP Korpusu +20%
458. [Umiejętność wroga [960801] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960801].levelList[level=1].name
   (powtórzenie elementu 454 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Umiejętność wroga [960801] (ulepszenie 1) — opis] 이 차원이 남아있다면, 최소 속도와 최대 속도 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960801].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, Min & Max Speed +1
   PL: Jeśli ten wymiar pozostał: minimalna i maksymalna szybkość +1
460. [Umiejętność wroga [960901] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960901].levelList[level=1].name
   (powtórzenie elementu 454 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Umiejętność wroga [960901] (ulepszenie 1) — opis] 이 차원이 남아있다면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960901].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, Coin Power +1
   PL: Jeśli ten wymiar pozostał: moc monety +1
462. [Umiejętność wroga [961001] (ulepszenie 1) — nazwa] 영겁의 정원으로
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961001].levelList[level=1].name
   limit: do 40 znaków
   EN: To the Garden of Infinity
   PL: Do Ogrodu Wieczności
463. [Umiejętność wroga [961001] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 전장에 있는 모든 수감자에게 [PrepareSinRose]을 부여\n[WhenUse] 자신의 본체 체력이 40% 미만이면, 다음 턴에 장미가 [EnhanceRose]로 생성됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961001].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [PrepareSinRose], [EnhanceRose]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [PrepareSinRose] = 면류관 / Crown of Thorns; [EnhanceRose] = 강화 상태 / Power-up State
   EN: [CantDuel]\n[WhenUse] Apply [PrepareSinRose] on all Sinners on the field\n[WhenUse] If Core has less than 40% HP, Roses will spawn in [EnhanceRose] next turn
   PL: [CantDuel]\n[WhenUse] Nakłada na wszystkich Grzeszników na polu walki: [PrepareSinRose]\n[WhenUse] Jeśli HP własnego Korpusu jest poniżej 40%, w następnej turze róże powstają z efektem [EnhanceRose]
464. [Umiejętność wroga [961002] (ulepszenie 1) — nazwa] 정지
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].name
   limit: do 40 znaków
   EN: Stop
   PL: Zatrzymanie
465. [Umiejętność wroga [961002] (ulepszenie 1) — opis] 이번 전투에서 사망한 수감자 1명당, 최종 위력 +1\n[WhenUse] 대상의 부정적인 효과 2개당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every Sinner defeated in this Encounter\n[WhenUse] Final Power +1 for every 2 types of negative effects on target (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Moc końcowa +1 za każdą śmierć Grzesznika w tej walce\n[WhenUse] Moc końcowa +1 za każde 2 negatywne efekty celu (maks. 3)\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
466. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2, [Vibration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Combustion] and 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2, [Vibration] 2
468. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
469. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2, [Vibration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [961002] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [961003] (ulepszenie 1) — nazwa] 구속
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].name
   limit: do 40 znaków
   EN: Captivity
   PL: Więzy
473. [Umiejętność wroga [961003] (ulepszenie 1) — opis] 이번 전투에서 사망한 수감자 1명당, 최종 위력 +1\n[WhenUse] 대상의 부정적인 효과 2개당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [961003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [961003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [961003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [961003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3, [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3, [Burst] 3
478. [Umiejętność wroga [961003] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 체력이 가장 낮은 장미의 체력을 최대 체력의 10%만큼 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal 10% HP for the Rose that has the lowest HP
   PL: [UnBrokenCoinOnSucceedAttack] Róża z najniższym HP odzyskuje HP równe 10% maks. HP
479. [Umiejętność wroga [961004] (ulepszenie 1) — nazwa] 끝없는 피어남
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].name
   limit: do 40 znaków
   EN: Endless Blooming
   PL: Nieskończone Kwitnienie
480. [Umiejętność wroga [961004] (ulepszenie 1) — opis] [PrepareSinRose]이 없는 대상 우선 공격\n이번 전투에서 사망한 수감자 1명당, 최종 위력 +1\n[WhenUse] 대상의 부정적인 효과 2개당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [PrepareSinRose], [WhenUse], [DefeatDuel]
   znaczenie tagów: [PrepareSinRose] = 면류관 / Crown of Thorns; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets that do not have [PrepareSinRose]\nFinal Power +1 for every Sinner defeated in this Encounter\n[WhenUse] Final Power +1 for every 2 types of negative effects on target (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje najpierw cel bez efektu [PrepareSinRose]\nMoc końcowa +1 za każdą śmierć Grzesznika w tej walce\n[WhenUse] Moc końcowa +1 za każde 2 negatywne efekty celu (maks. 3)\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
481. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 1, [Binding] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Paralysis] and 1 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 1, [Binding] 1
483. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [PrepareSinRose] 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [PrepareSinRose]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [PrepareSinRose] = 면류관 / Crown of Thorns
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [PrepareSinRose]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [PrepareSinRose]
485. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Umiejętność wroga [961004] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 본체의 체력을 본체의 최대 체력의 5%만큼 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal the Core by 5% of its max HP
   PL: [UnBrokenCoinOnSucceedAttack] Korpus odzyskuje HP równe 5% maks. HP Korpusu
487. [Umiejętność wroga [961005] (ulepszenie 1) — nazwa] 단절의 벽
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961005].levelList[level=1].name
   limit: do 40 znaków
   EN: Wall Of Separation
   PL: Mur Rozłąki
488. [Umiejętność wroga [961005] (ulepszenie 1) — opis] 생존한 장미 하나당, 기본 위력 +3\n[EndBattle] 생존한 장미가 없으면, 다음 턴에 [Vulnerable] 2를 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961005].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [Vulnerable]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [Vulnerable] = 취약 / Fragile
   EN: Base Power +3 for every surviving Rose\n[EndBattle] If there are no surviving Roses, gain 2 [Vulnerable] next turn
   PL: Moc bazowa +3 za każdą żywą różę\n[EndBattle] Gdy nie ma żywej róży, zyskuje na następną turę: [Vulnerable] 2
489. [Umiejętność wroga [961005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체의 체력을 본체의 최대 체력의 5%만큼 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal the Core by 5% of its max HP
   PL: [OnSucceedAttack] Korpus odzyskuje HP równe 5% maks. HP Korpusu
490. [Umiejętność wroga [961006] (ulepszenie 1) — nazwa] 영원을 바라며
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961006].levelList[level=1].name
   limit: do 40 znaków
   EN: Wishing for Eternity
   PL: Pragnąc Wieczności
491. [Umiejętność wroga [961006] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 무작위 장미 하나에게 [Enhancement] 1 부여\n보호막이 있는 동안 피격 시 공격자에게 [Sinking] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961006].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Enhancement], [Sinking]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Sinking] = 침잠 / Sinking
   EN: [StartBattle] Apply 1 [Enhancement] to 1 random Rose next turn\nWhen hit while this unit has Shield, inflict 1 [Sinking] on the attacker
   PL: [StartBattle] Nakłada na następną turę na 1 losową różę: [Enhancement] 1\nDopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Sinking] 1
492. [Umiejętność wroga [961007] (ulepszenie 1) — nazwa] 함께 이 곳에서
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961007].levelList[level=1].name
   limit: do 40 znaków
   EN: Here, With You
   PL: Tu, razem
493. [Umiejętność wroga [961007] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 무작위 장미 하나에게 [Endurance] 1 부여\n보호막이 있는 동안 피격 시 공격자에게 [Sinking] 1 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961007].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Endurance], [Sinking]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Endurance] = 수비 위력 증가 / Defense Power Up; [Sinking] = 침잠 / Sinking
   EN: [StartBattle] Apply 1 [Endurance] to 1 random Rose next turn\nWhen hit while this unit has Shield, inflict 1 [Sinking] on the attacker
   PL: [StartBattle] Nakłada na następną turę na 1 losową różę: [Endurance] 1\nDopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Sinking] 1
494. [Umiejętność wroga [961101] (ulepszenie 1) — nazwa] 타오르는 분노
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961101].levelList[level=1].name
   limit: do 40 znaków
   EN: Burning Wrath
   PL: Płonący Gniew
495. [Umiejętność wroga [961101] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)
   PL: [WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)
496. [Umiejętność wroga [961101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
497. [Umiejętność wroga [961101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Umiejętność wroga [961101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Umiejętność wroga [961102] (ulepszenie 1) — nazwa] 흩날리는 분노
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961102].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Wrath
   PL: Rozsiany Gniew
500. [Umiejętność wroga [961102] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961102].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Umiejętność wroga [961102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
502. [Umiejętność wroga [961102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [961201] (ulepszenie 1) — nazwa] 다가오는 색욕
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].name
   limit: do 40 znaków
   EN: Approaching Lust
   PL: Nadciągająca Żądza
504. [Umiejętność wroga [961201] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 50% zadanych obrażeń
507. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 506 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [961201] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 506 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Umiejętność wroga [961202] (ulepszenie 1) — nazwa] 파고드는 색욕
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961202].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Lust
   PL: Wdzierająca się Żądza
512. [Umiejętność wroga [961202] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961202].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Umiejętność wroga [961202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
514. [Umiejętność wroga [961202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Umiejętność wroga [961202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Umiejętność wroga [961301] (ulepszenie 1) — nazwa] 굳어진 나태
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961301].levelList[level=1].name
   limit: do 40 znaków
   EN: Petrified Sloth
   PL: Skamieniałe Lenistwo
517. [Umiejętność wroga [961301] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961301].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [961301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 8 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 8 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 8
519. [Umiejętność wroga [961302] (ulepszenie 1) — nazwa] 완고한 나태
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961302].levelList[level=1].name
   limit: do 40 znaków
   EN: Stubborn Sloth
   PL: Uparte Lenistwo
520. [Umiejętność wroga [961302] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961302].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Umiejętność wroga [961302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 8 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 518 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [961302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttackHead] Trigger [VibrationExplosion]
   PL: [OnSucceedAttackHead] Wywołuje: [VibrationExplosion]
523. [Umiejętność wroga [961303] (ulepszenie 1) — nazwa] 잠든 나태
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961303].levelList[level=1].name
   limit: do 40 znaków
   EN: Slumbering Sloth
   PL: Uśpione Lenistwo
524. [Umiejętność wroga [961303] (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시 자신과 대상에게 [VibrationExplosion]\n[WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961303].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [WhenUse]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [WhenUse] = [사용시] / [On Use]
   EN: When hit while this unit has Shield, trigger [VibrationExplosion] on self and target\n[WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)
   PL: Dopóki ma Tarczę, po przyjęciu ciosu na sobie i na celu wywołuje: [VibrationExplosion]\n[WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)
525. [Umiejętność wroga [961401] (ulepszenie 1) — nazwa] 게걸스런 탐식
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961401].levelList[level=1].name
   limit: do 40 znaków
   EN: Voracious Gluttony
   PL: Żarłoczne Obżarstwo
526. [Umiejętność wroga [961401] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961401].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Umiejętność wroga [961401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 314 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Umiejętność wroga [961402] (ulepszenie 1) — nazwa] 무성한 탐식
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961402].levelList[level=1].name
   limit: do 40 znaków
   EN: Prevalent Gluttony
   PL: Bujne Obżarstwo
529. [Umiejętność wroga [961402] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961402].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [Umiejętność wroga [961402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +4)
531. [Umiejętność wroga [961403] (ulepszenie 1) — nazwa] 쉼 없는 탐식
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].name
   limit: do 40 znaków
   EN: Restless Gluttony
   PL: Nienasycone Obżarstwo
532. [Umiejętność wroga [961403] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Umiejętność wroga [961403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 체력 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 25% of HP damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 25% zadanych obrażeń HP
534. [Umiejętność wroga [961403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność wroga [961403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 체력 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność wroga [961403] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 체력 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961403].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [961501] (ulepszenie 1) — nazwa] 넘치는 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961501].levelList[level=1].name
   limit: do 40 znaków
   EN: Overflowing Gloom
   PL: Przelewające się Przygnębienie
538. [Umiejętność wroga [961501] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961501].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [961501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 6 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 6 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 6
540. [Umiejętność wroga [961502] (ulepszenie 1) — nazwa] 차오르는 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961502].levelList[level=1].name
   limit: do 40 znaków
   EN: Rising Gloom
   PL: Wzbierające Przygnębienie
541. [Umiejętność wroga [961502] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961502].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Umiejętność wroga [961502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
543. [Umiejętność wroga [961502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Umiejętność wroga [961503] (ulepszenie 1) — nazwa] 감싼 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961503].levelList[level=1].name
   limit: do 40 znaków
   EN: Embracing Gloom
   PL: Otulające Przygnębienie
545. [Umiejętność wroga [961503] (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시 자신과 대상에게 [Sinking] 횟수 1 증가\n[WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961503].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: When hit while this unit has Shield, gain +1 [Sinking] Count and inflict +1 [Sinking] Count on target\n[WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)
   PL: Dopóki ma Tarczę, po przyjęciu ciosu na sobie i na celu: [Sinking] (licznik +1)\n[WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)
546. [Umiejętność wroga [961601] (ulepszenie 1) — nazwa] 내뱉은 오만
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961601].levelList[level=1].name
   limit: do 40 znaków
   EN: Spouting Pride
   PL: Wypluta Pycha
547. [Umiejętność wroga [961601] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)\n[WhenUse] 모든 아군에게 [Breath] 3 부여
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961601].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)\n[WhenUse] Apply 3 [Breath] on all allies
   PL: [WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)\n[WhenUse] Nakłada na wszystkich sojuszników: [Breath] 3
548. [Umiejętność wroga [961602] (ulepszenie 1) — nazwa] 치켜든 오만
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961602].levelList[level=1].name
   limit: do 40 znaków
   EN: Erect Pride
   PL: Zadarta Pycha
549. [Umiejętność wroga [961602] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)\n[WhenUse] 모든 아군의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961602].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)\n[WhenUse] Apply +2 [Breath] Count on all allies
   PL: [WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)\n[WhenUse] Wszyscy sojusznicy: [Breath] (licznik +2)
550. [Umiejętność wroga [961602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
551. [Umiejętność wroga [961602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 550 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Umiejętność wroga [961603] (ulepszenie 1) — nazwa] 날 선 오만
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961603].levelList[level=1].name
   limit: do 40 znaków
   EN: Touchy Pride
   PL: Drażliwa Pycha
553. [Umiejętność wroga [961603] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961603].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Umiejętność wroga [961701] (ulepszenie 1) — nazwa] 쌓이는 질투
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961701].levelList[level=1].name
   limit: do 40 znaków
   EN: Heaping Envy
   PL: Narastająca Zazdrość
555. [Umiejętność wroga [961701] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)\n[WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 3 감소
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961701].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)\n[WhenUse] Gain +3 [Charge] Count\n[DefeatDuel] Lose 3 [Charge] Count
   PL: [WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)\n[WhenUse] Zyskuje: [Charge] (licznik +3)\n[DefeatDuel] [Charge] na sobie: licznik -3
556. [Umiejętność wroga [961701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +1)
557. [Umiejętność wroga [961701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [961702] (ulepszenie 1) — nazwa] 뻗어가는 질투
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961702].levelList[level=1].name
   limit: do 40 znaków
   EN: Spreading Envy
   PL: Rozrastająca się Zazdrość
559. [Umiejętność wroga [961702] (ulepszenie 1) — opis] [WhenUse] 자신과 다른 죄악 속성의 장미 하나당, 기본 위력 +1 (최대 6)\n[WhenUse] [Charge] 횟수를 10 소모하여 코인 위력 +4
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961702].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Base Power +1 for every Rose that has a different Affinity from this unit (max 6)\n[WhenUse] Consume 10 [Charge] Count to gain Coin Power +4
   PL: [WhenUse] Moc bazowa +1 za każdą różę o innym typie grzechu niż własny (maks. 6)\n[WhenUse] Zużywa: [Charge] (licznik 10), by zyskać moc monety +4

## [refraction2bokgak] Pasywka wroga: Passives_Abnormality_Refraction2BokGak
- plik gry: `Passives_Abnormality_Refraction2BokGak.json`

560. [[refraction2bokgak] Pasywka wroga [962201] — nazwa] 부서진 수단
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962201].name
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [[refraction2bokgak] Pasywka wroga [962201] — opis] 팔 부위 파괴 시, 매 턴마다 팔 부위에 [Reduction] 1 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Reduction]
   znaczenie tagów: [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: When the Arm is broken, the Arm gains 1 [Reduction] every turn
   PL: Po zniszczeniu części Ramię część Ramię co turę zyskuje: [Reduction] 1
562. [[refraction2bokgak] Pasywka wroga [962202] — nazwa] 굴절 침잠 부과
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962202].name
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [[refraction2bokgak] Pasywka wroga [962202] — opis] [Sinking]을 얻을 때 위력과 횟수를 1 추가로 얻음 (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962202].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Sinking], [TabExplain]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: When gaining [Sinking], gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując [Sinking], dostaje dodatkowo moc i licznik +1 (nie dotyczy wzmocnienia z Obiegu[TabExplain])
564. [[refraction2bokgak] Pasywka wroga [962301] — nazwa] 돌아오는 과거
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962301].name
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [[refraction2bokgak] Pasywka wroga [962301] — opis] [AccumulatedPast]가 50 이상이면, 본체 체력이 80% 이하일 때 턴 종료 시 [AccumulatedPast]를 50 소모하여 본체 체력을 200 회복함
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962301].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [AccumulatedPast]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past
   EN: At 50+ [AccumulatedPast], and if Core HP is at 80%-, the Core heals 200 HP by consuming 50 [AccumulatedPast] at Turn End
   PL: Jeśli [AccumulatedPast] wynosi co najmniej 50, na koniec tury przy HP Korpusu 80% lub mniej zużywa: [AccumulatedPast] 50, by odzyskać 200 pkt HP Korpusu
566. [[refraction2bokgak] Pasywka wroga [962302] — nazwa] 소실된 과거
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962302].name
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [[refraction2bokgak] Pasywka wroga [962302] — opis] 몸통 부위 파괴 시, [AccumulatedPast] 전부 소모\n몸통 부위 파괴 시, 몸통 부위에 아래 효과가 이번 전투동안 적용됨\n- 이번 턴부터 죄악 내성이 0.5가 됨\n- 다음 턴부터 물리 내성이 0.5가 됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962302].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPast]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past
   EN: When the Body is broken, consume all [AccumulatedPast]\nWhen the Body is broken, apply the following effects on the Body for this Encounter:\n- Affinity Resist. becomes 0.5 starting from this turn\n- Attack Type Resist. becomes 0.5 starting from the next turn
   PL: Po zniszczeniu części Tułów zużywa: cały efekt [AccumulatedPast]\nPo zniszczeniu części Tułów do końca walki działają na nią poniższe efekty\n- Od tej tury odporności na grzechy wynoszą 0,5\n- Od następnej tury odporności fizyczne wynoszą 0,5
568. [[refraction2bokgak] Pasywka wroga [962303] — nazwa] 파괴된 배연 기관
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962303].name
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [[refraction2bokgak] Pasywka wroga [962303] — opis] 증기총 부위 파괴 시, 모든 부위의 [Breath] 전부 소모\n증기총 부위가 파괴된 이후, [Breath]을 얻을 때마다 [Vulnerable]을 1 얻음\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 [Breath] 1을 잃음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962303].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Vulnerable]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vulnerable] = 취약 / Fragile
   EN: When Steam Blaster is broken, completely lose [Breath] on all Parts\nOnce Steam Blaster is broken, every time this unit gains [Breath], gain 1 [Vulnerable] for every [Breath] gained\nOnce Steam Blaster is broken, lose 1 [Breath] On Use of an Attack Skill
   PL: Po zniszczeniu Parowego Miotacza zużywa cały efekt [Breath] wszystkich części\nPo zniszczeniu Parowego Miotacza przy każdym zyskaniu efektu [Breath] zyskuje: [Vulnerable] 1\nPo zniszczeniu Parowego Miotacza przy każdej umiejętności ataku traci: [Breath] 1
570. [[refraction2bokgak] Pasywka wroga [962304] — nazwa] 굴절된 화상과 출혈
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962304].name
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [[refraction2bokgak] Pasywka wroga [962304] — opis] [Combustion]과 [Laceration]의 위력이 30까지만 누적됨\n[Combustion]과 [Laceration]의 횟수가 5까지만 누적됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962304].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [Combustion] and [Laceration] Potency max out at 30\n[Combustion] and [Laceration] Count max out at 5
   PL: Moc efektów [Combustion] i [Laceration] rośnie najwyżej do 30\nLicznik efektów [Combustion] i [Laceration] rośnie najwyżej do 5
572. [[refraction2bokgak] Pasywka wroga [962305] — nazwa] 굴절 침잠 부과
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962305].name
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [[refraction2bokgak] Pasywka wroga [962305] — opis] [Sinking]을 얻을 때 위력과 횟수를 1 추가로 얻음 (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962305].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [[refraction2bokgak] Pasywka wroga [962306] — nazwa] 새어나오는 증기
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962306].name
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [[refraction2bokgak] Pasywka wroga [962306] — opis] 증기총 부위 피격 시, [Breath]과 [Breath] 횟수 1 감소
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962306].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When Steam Blaster is hit, lose 1 [Breath] and 1 [Breath] Count
   PL: Po trafieniu w Parowy Miotacz: [Breath] -1, licznik [Breath] -1
576. [[refraction2bokgak] Pasywka wroga [962307] — nazwa] 겹쳐지는 과거
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962307].name
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [[refraction2bokgak] Pasywka wroga [962307] — opis] 매 턴마다 [AccumulatedPast] 80당 [Enhancement] 1 얻음\n[AccumulatedPast]가 80을 넘었다면, 슬롯 1개 추가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962307].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPast], [Enhancement]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Gain 1 [Enhancement] for every 80 [AccumulatedPast] every turn\nAt 80+ [AccumulatedPast], gain +1 Slot
   PL: Co turę za każde 80 punktów efektu [AccumulatedPast] zyskuje: [Enhancement] 1\nJeśli [AccumulatedPast] przekracza 80, dodaje 1 slot
578. [[refraction2bokgak] Pasywka wroga [962308] — nazwa] 메트로놈
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962308].name
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [[refraction2bokgak] Pasywka wroga [962308] — opis] [AccumulatedPast]가 홀수이면 [Vulnerable]과 [AttackDmgUp]를 3 얻음\n짝수이면, [Protection]와 [AttackDmgDown]를 3 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962308].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPast], [Vulnerable], [AttackDmgUp], [Protection], [AttackDmgDown]
   znaczenie tagów: [AccumulatedPast] = 축적된 과거 / Accumulated Past; [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: If [AccumulatedPast] is an odd number, gain 3 [Vulnerable] and [AttackDmgUp]\nIf it is an even number, gain 3 [Protection] and [AttackDmgDown]
   PL: Gdy [AccumulatedPast] jest liczbą nieparzystą, zyskuje: [Vulnerable] 3, [AttackDmgUp] 3\nGdy parzystą: [Protection] 3, [AttackDmgDown] 3
580. [[refraction2bokgak] Pasywka wroga [962401] — nazwa] 부서진 우산
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962401].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [[refraction2bokgak] Pasywka wroga [962401] — opis] 몸통 부위 파괴 시, 매 턴마다 몸통 부위 [AttackDmgDown] 1 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgDown]
   znaczenie tagów: [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: When the Body is broken, the Body gains 1 [AttackDmgDown] every turn
   PL: Po zniszczeniu części Tułów część Tułów co turę zyskuje: [AttackDmgDown] 1
582. [[refraction2bokgak] Pasywka wroga [962402] — nazwa] 다해진 우산
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962402].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [[refraction2bokgak] Pasywka wroga [962402] — opis] 머리 부위 파괴 시, 매 턴마다 [AttackDmgDown] 1 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962402].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgDown]
   znaczenie tagów: [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: When the Head is broken, gain 1 [AttackDmgDown] every turn
   PL: Po zniszczeniu części Głowa co turę zyskuje: [AttackDmgDown] 1
584. [[refraction2bokgak] Pasywka wroga [962403] — nazwa] 마지막 발버둥
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962403].name
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [[refraction2bokgak] Pasywka wroga [962403] — opis] 체력이 전체 체력의 15%만큼 남았다면, \n- 매 턴마다 [Binding] 10, [Reduction] 1 얻음\n- 새로 소환된 낡은 우산 체력 30% 증가\n- 매 턴마다 ‘무언가를 찾는 울음소리’ 또는 ‘애원하는 울음소리’ 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962403].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Reduction]
   znaczenie tagów: [Binding] = 속박 / Bind; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: At 15% HP, trigger the following effects:\n- Gain 10 [Binding] and 1 [Reduction] every turn\n- Newly spawned Old Umbrellas have 30% more HP\n- Use "Cries Seeking Something" or "Pleading Cries" every turn
   PL: Gdy zostaje 15% całego HP,\n- co turę zyskuje: [Binding] 10, [Reduction] 1\n- HP nowo przywołanych Starych Parasoli +30%\n- co turę używa umiejętności ‘Płacz, który czegoś szuka’ lub ‘Błagalny Płacz’
586. [[refraction2bokgak] Pasywka wroga [962404] — nazwa] 허영된 마음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962404].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [[refraction2bokgak] Pasywka wroga [962404] — opis] 1턴 시작 시 [WaveFoxUmbrella]을 2 얻음 (최대 6)\n[WaveFoxUmbrella]을 얻을 때 순환 횟수만큼 추가로 얻음\n보유 중인 [WaveFoxUmbrella]만큼 [Protection]를 얻음\n기다림 스킬이 슬롯에 있다면, 낡은 우산을 [WaveFoxUmbrella]만큼 소환
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962404].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [WaveFoxUmbrella], [Protection]
   znaczenie tagów: [WaveFoxUmbrella] = 보호 우산 / Protection Umbrella; [Protection] = 보호 / Protection
   EN: Gain 2 [WaveFoxUmbrella] at the start of Turn 1 (max 6)\nWhen gaining [WaveFoxUmbrella], gain additional [WaveFoxUmbrella] equal to the number of "Cycle Counts"\nGain [Protection] equal to [WaveFoxUmbrella] on self\nIf "Waiting" Skill is Slotted, spawn Old Umbrella equal to [WaveFoxUmbrella]
   PL: Na początku 1. tury zyskuje: [WaveFoxUmbrella] 2 (maks. 6)\nZyskując [WaveFoxUmbrella], dostaje dodatkowo tyle, ile wynosi licznik Obiegu\nZyskuje: [Protection] o wartości równej posiadanemu efektowi [WaveFoxUmbrella]\nJeśli w slocie jest umiejętność Czekanie, przywołuje Stare Parasole w liczbie równej wartości efektu [WaveFoxUmbrella]
588. [[refraction2bokgak] Pasywka wroga [962405] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962405].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [[refraction2bokgak] Pasywka wroga [962405] — opis] [Burst]과 [Sinking]의 위력이 30까지만 누적됨\n[Burst]과 [Sinking]의 횟수가 5까지만 누적됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962405].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Sinking]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [Burst] and [Sinking] Potency max out at 30\n[Burst] and [Sinking] Count max out at 5
   PL: Moc efektów [Burst] i [Sinking] rośnie maks. do 30\nLicznik efektów [Burst] i [Sinking] rośnie maks. do 5
590. [[refraction2bokgak] Pasywka wroga [962406] — nazwa] 굴절 출혈 부과
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962406].name
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [[refraction2bokgak] Pasywka wroga [962406] — opis] [Laceration]을 얻을 때 위력과 횟수를 1 추가로 얻음 (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962406].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration], [TabExplain]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When gaining [Laceration], gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując [Laceration], dostaje dodatkowo moc i licznik +1 (nie dotyczy wzmocnienia z Obiegu[TabExplain])
592. [[refraction2bokgak] Pasywka wroga [962501] — nazwa] 버려진 낡은 우산
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].name
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [[refraction2bokgak] Pasywka wroga [962501] — opis] 이 유닛이 인격의 스킬 종료시 사망했으면, 해당 인격이 정신력 10 회복, 다음 턴에 [Agility] 2 얻음\n\n이 유닛 사망 시, 떠돌이 여우에게 모든 부위에 [ShardOfUmbrella] 1과 [Binding] 2 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [ShardOfUmbrella], [Binding]
   znaczenie tagów: [Agility] = 신속 / Haste; [ShardOfUmbrella] = 우산 파편 / Umbrella Splinters; [Binding] = 속박 / Bind
   EN: When this unit is defeated at Skill End of an Identity, the said Identity heals 10 SP and gains 2 [Agility] next turn \n\nWhen this unit is defeated, inflict 1 [ShardOfUmbrella] and 2 [Binding] on all Drifting Fox Parts
   PL: Jeśli ta jednostka ginie na zakończenie umiejętności Tożsamości, ta Tożsamość odzyskuje 10 pkt Poczytalności i zyskuje na następną turę: [Agility] 2\n\nPo śmierci tej jednostki nakłada na wszystkie części Włóczęgi Lisa: [ShardOfUmbrella] 1, [Binding] 2
594. [[refraction2bokgak] Pasywka wroga [961801] — nazwa] 황금 시간
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961801].name
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [[refraction2bokgak] Pasywka wroga [961801] — opis] 턴 종료 시 체력이 6% ~ 24% 사이로 남았을 때, 전체 체력의 80%만큼 본체와 부위 체력 즉시 회복. 흐트러짐 상태 해제 (전투당 1회)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961801].desc
   limit: do 200 znaków
   EN: Turn End: If the HP is between 6% and 24%, the Core and Parts instantly heal up to 80% of max HP, and this unit recovers from Stagger (once per Encounter)
   PL: Jeśli na koniec tury HP wynosi 6%-24%, Korpus i części natychmiast odzyskują HP równe 80% całego HP. Wychodzi z przełamania (1 raz na walkę)
596. [[refraction2bokgak] Pasywka wroga [961802] — nazwa] 시간 역행 반동
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961802].name
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [[refraction2bokgak] Pasywka wroga [961802] — opis] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: After activating Golden Time, gain 2 [Vulnerable] at the next Turn Start
   PL: Po aktywacji Złotej godziny na początku tury zyskuje: [Vulnerable] 2
598. [[refraction2bokgak] Pasywka wroga [961803] — nazwa] 과충전
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961803].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [[refraction2bokgak] Pasywka wroga [961803] — opis] 턴 종료 시 [Charge] 횟수가 5 이상이면, 다음 턴에 [AttackDmgUp] 3 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: At 5+ [Charge] Count, gain 3 [AttackDmgUp] next turn
   PL: Jeśli na koniec tury [Charge] ma licznik co najmniej 5, zyskuje na następną turę: [AttackDmgUp] 3
600. [[refraction2bokgak] Pasywka wroga [961804] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961804].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [[refraction2bokgak] Pasywka wroga [961804] — opis] [Burst]과 [Sinking]의 위력이 30까지만 누적됨\n[Burst]과 [Sinking]의 횟수가 5까지만 누적됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961804].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [[refraction2bokgak] Pasywka wroga [961805] — nazwa] 굴절 화상 부과
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961805].name
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [[refraction2bokgak] Pasywka wroga [961805] — opis] [Combustion]을 얻을 때 위력과 횟수를 1 추가로 얻음 (순환[TabExplain] 버프는 해당하지 않음)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961805].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Combustion], [TabExplain]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When gaining [Combustion], gain 1 additional Potency and Count (does not apply on Cycle[TabExplain]-related buffs)
   PL: Zyskując [Combustion], dostaje dodatkowo moc i licznik +1 (nie dotyczy wzmocnienia z Obiegu[TabExplain])
604. [[refraction2bokgak] Pasywka wroga [962001] — nazwa] 매혹
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962001].name
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [[refraction2bokgak] Pasywka wroga [962001] — opis] 속도가 가장 낮은 적에게 [FairyCharm] 부여\n순환 횟수에 따라 [FairyCharm] 인원 증가\n요정 부위 재생 시 [FairyCharm] 인원 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962001].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [FairyCharm]
   znaczenie tagów: [FairyCharm] = 매혹 / Charmed
   EN: Inflict [FairyCharm] on the enemy with the slowest Speed\nNumber of [FairyCharm] targets increases with every Cycle Count\nNumber of [FairyCharm] targets increases when Fairy is restored
   PL: Nakłada na wroga z najniższą szybkością: [FairyCharm]\nLiczba celów z efektem [FairyCharm] rośnie wraz z licznikiem Obiegu\nOdrodzenie części Wróżka zwiększa liczbę celów z efektem [FairyCharm]
606. [[refraction2bokgak] Pasywka wroga [962002] — nazwa] 드러난 심연
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962002].name
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [[refraction2bokgak] Pasywka wroga [962002] — opis] 요정 부위 파괴 시, 몸통이 드러남\n몸통이 다시 숨을 때, 가지고 있는 버프 및 디버프 전부 삭제
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reveal Body when Fairy is broken\nAll Buffs and Debuffs expire when the Body hides again
   PL: Po zniszczeniu części Wróżka odsłania się Tułów\nGdy Tułów znów się chowa, usuwa wszystkie swoje wzmocnienia i osłabienia
608. [[refraction2bokgak] Pasywka wroga [962003] — nazwa] 앞선 미끼
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962003].name
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [[refraction2bokgak] Pasywka wroga [962003] — opis] 요정 부위를 공격 당해도 본체 체력이 소모되지 않음\n[FairyCharm]된 수에 따라 공격 슬롯이 증가함
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962003].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [FairyCharm]
   znaczenie tagów: [FairyCharm] = 매혹 / Charmed
   EN: Cannot damage Core by damaging the Fairy\nTargets more Slots based on the number of [FairyCharm] enemies
   PL: Ataki na część Wróżka nie zabierają HP Korpusu\nLiczba slotów ataku rośnie wraz z liczbą celów z efektem [FairyCharm]
610. [[refraction2bokgak] Pasywka wroga [962004] — nazwa] 파괴된 밑동
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962004].name
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [[refraction2bokgak] Pasywka wroga [962004] — opis] 몸통 부위가 파괴되면,\n- 요정이 재생될 때 체력이 60%인 상태로 적용됨\n- 스킬로 본체 체력을 회복할 때, 회복량 +20
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962004].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Body is broken:\n- Fairy will have 60% of its max HP upon restoration\n- Core heals +20 more HP from Skill effects
   PL: Po zniszczeniu części Tułów\n- Wróżka odradza się z 60% HP\n- Odzyskiwanie HP Korpusu umiejętnością: +20
612. [[refraction2bokgak] Pasywka wroga [962005] — nazwa] 진화하는 미끼
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962005].name
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [[refraction2bokgak] Pasywka wroga [962005] — opis] 요정 부위가 재생될 때마다 최대 체력 30% 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962005].desc
   limit: do 120 znaków
   EN: Fairy gains 30% increased max HP with each restoration
   PL: Z każdym odrodzeniem części Wróżka maks. HP +30%
614. [[refraction2bokgak] Pasywka wroga [962006] — nazwa] 굴절된 파열과 침잠
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962006].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [[refraction2bokgak] Pasywka wroga [962006] — opis] [Burst]과 [Sinking]의 위력이 30까지만 누적됨\n[Burst]과 [Sinking]의 횟수가 5까지만 누적됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962006].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [[refraction2bokgak] Pasywka wroga [962007] — nazwa] 요정 가루
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962007].name
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [[refraction2bokgak] Pasywka wroga [962007] — opis] 요정이 죽었을 때, 모든 인격이 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962007].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When the Fairy is killed, all Identities gain 5 [Breath] and +2 [Breath] Count next turn
   PL: Po śmierci Wróżki wszystkie Tożsamości zyskują w następnej turze: [Breath] 5 (licznik +2)
618. [[refraction2bokgak] Pasywka wroga [962101] — nazwa] 쇠퇴한 생명력
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962101].name
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [[refraction2bokgak] Pasywka wroga [962101] — opis] 방어 스킬 사용 후 보호막 체력이 전부 소모되었다면, 다음 턴에 모든 부위가 [AttackDown] 3, [Vulnerable] 3을 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962101].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [AttackDown], [Vulnerable]
   znaczenie tagów: [AttackDown] = 공격 레벨 감소 / Offense Level Down; [Vulnerable] = 취약 / Fragile
   EN: If Shield HP is fully depleted after using a Defense Skill, all Parts gain 3 [AttackDown] and 3 [Vulnerable] next turn
   PL: Jeśli po użyciu umiejętności obronnej całe HP Tarczy zostało zużyte, w następnej turze wszystkie części zyskują: [AttackDown] 3, [Vulnerable] 3
620. [[refraction2bokgak] Pasywka wroga [962102] — nazwa] 단단한 갑각
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962102].name
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [[refraction2bokgak] Pasywka wroga [962102] — opis] 머리가 부위 파괴 상태가 아니라면, 매 턴마다 몸통이 [Protection] 3을 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: If Head is not broken, the Body gains 3 [Protection] every turn
   PL: Jeśli część Głowa nie jest zniszczona, Tułów co turę zyskuje: [Protection] 3
622. [[refraction2bokgak] Pasywka wroga [962103] — nazwa] 자가 충전
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962103].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [[refraction2bokgak] Pasywka wroga [962103] — opis] 1턴 시작 시, [SelfCharge] 3을 얻음\n순환 횟수가 늘어날수록 얻는 [SelfCharge]이 1씩 증가함 (최대 8)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962103].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [SelfCharge]
   znaczenie tagów: [SelfCharge] = 자가 충전 / Self-charge
   EN: Gain 3 [SelfCharge] at the start of Turn 1\nGain 1 additional [SelfCharge] for each Cycle Count (max 8)
   PL: Na początku 1. tury zyskuje: [SelfCharge] 3\nIm wyższy licznik Obiegu, tym więcej zyskiwanego efektu [SelfCharge] (o 1) (maks. 8)
624. [[refraction2bokgak] Pasywka wroga [962104] — nazwa] 살아있는 신경
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962104].name
   limit: do 40 znaków
   EN: Living Nerves
   PL: Żywe Nerwy
625. [[refraction2bokgak] Pasywka wroga [962104] — opis] 죽음을 맞이하면 해당 턴 스킬 전부 취소\n위 효과 발동 시 [SelfCharge] 10 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962104].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [SelfCharge]
   znaczenie tagów: [SelfCharge] = 자가 충전 / Self-charge
   EN: Upon death, all Skills are cancelled for the turn\nGain 10 [SelfCharge] when the effect above activates
   PL: W chwili śmierci anuluje wszystkie umiejętności z tej tury\nGdy ten efekt się aktywuje, zyskuje: [SelfCharge] 10
626. [[refraction2bokgak] Pasywka wroga [962105] — nazwa] 굴절된 출혈과 진동
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962105].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [[refraction2bokgak] Pasywka wroga [962105] — opis] [Laceration]과 [Vibration]의 위력이 30까지만 누적됨\n[Laceration]과 [Vibration]의 횟수가 5까지만 누적됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962105].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vibration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [Laceration] and [Vibration] Potency max out at 30\n[Laceration] and [Vibration] Count max out at 5
   PL: Moc efektów [Laceration] i [Vibration] rośnie maks. do 30\nLicznik efektów [Laceration] i [Vibration] rośnie maks. do 5
628. [[refraction2bokgak] Pasywka wroga [962106] — nazwa] 굴절된 충전
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962106].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [[refraction2bokgak] Pasywka wroga [962106] — opis] 대상에게 [Charge]이 있다면, 공격 적중 시 대상의 [Charge] 횟수를 1 감소시키고 [SelfCharge] 1을 얻음 (턴당 3번, 특수 충전 포함, 위력 고정인 특수 충전 제외)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962106].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [Charge], [SelfCharge]
   znaczenie tagów: [Charge] = 충전 / Charge; [SelfCharge] = 자가 충전 / Self-charge
   EN: On Hit: If target has [Charge], reduce target's [Charge] Count by 1 and gain 1 [SelfCharge] (3 times per turn, including 'Unique Charge', excluding 'Unique Charge' with fixed Potency)
   PL: Jeśli cel ma efekt [Charge], trafienie atakiem zmniejsza licznik efektu [Charge] celu o 1 i daje: [SelfCharge] 1 (3 razy na turę; obejmuje specjalne rodzaje Ładunku, z wyjątkiem tych o stałej mocy)
630. [[refraction2bokgak] Pasywka wroga [960101] — nazwa] 기억된 강화 육체
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960101].name
   limit: do 40 znaków
   EN: Reminisced Augmentation
   PL: Zapamiętane Wzmocnione Ciało
631. [[refraction2bokgak] Pasywka wroga [960101] — opis] 왼팔 부위 파괴 시, 매 턴마다 [Reduction] 4 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Reduction]
   znaczenie tagów: [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: When the Left Arm is broken, gain 4 [Reduction] every turn
   PL: Po zniszczeniu części Lewe ramię co turę zyskuje: [Reduction] 4
632. [[refraction2bokgak] Pasywka wroga [960102] — nazwa] 눈독 들인 요정주
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960102].name
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [[refraction2bokgak] Pasywka wroga [960102] — opis] 턴 시작시 요정주가 있으면, 모든 부위가 [Binding] 5 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Turn Start: When Fairy Wine is on the field, all Parts gain 5 [Binding]
   PL: Jeśli na początku tury jest Wróżkowe Wino, wszystkie części zyskują: [Binding] 5
634. [[refraction2bokgak] Pasywka wroga [960201] — nazwa] 요정주
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960201].name
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [[refraction2bokgak] Pasywka wroga [960201] — opis] 체력이 0이 되면, 무작위 인격 3명에게 다음 턴에 [TipsinessRail] 5를 부여하고, 남은 인격에게 다음 턴에 [ParryingResultDown] 5를 부여함\n\n턴 종료시 요정주가 소멸하고, 다음 턴에 신사 요정의 본체 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960201].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [TipsinessRail], [ParryingResultDown], [Enhancement], [Agility], [Protection]
   znaczenie tagów: [TipsinessRail] = 취기 / Tipsy; [ParryingResultDown] = 합 위력 감소 / Clash Power Down; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste; [Protection] = 보호 / Protection
   EN: At 0 HP, inflict 5 [TipsinessRail] on 3 random Identities next turn, and inflict 5 [ParryingResultDown] on the other Identities next turn\n\nTurn End: Fairy Wine is removed from the field; Fairy Gentleman heals 10% Core HP and gains 2 [Enhancement], 2 [Agility], and 2 [Protection] next turn
   PL: Gdy HP spadnie do 0, nakłada na 3 losowe Tożsamości na następną turę: [TipsinessRail] 5, a na pozostałe na następną turę: [ParryingResultDown] 5\n\nNa koniec tury Wróżkowe Wino znika, w następnej turze Korpus Wróżkowego Dżentelmena odzyskuje 10% HP i zostają nań nałożone: [Enhancement] 2, [Agility] 2, [Protection] 2
636. [[refraction2bokgak] Pasywka wroga [960301] — nazwa] 잃어버린 수단
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960301].name
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [[refraction2bokgak] Pasywka wroga [960301] — opis] 왼팔 부위 파괴 시, 매 턴마다 [Reduction] 4 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960301].desc
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [[refraction2bokgak] Pasywka wroga [960302] — nazwa] 훼손된 그늘
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960302].name
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [[refraction2bokgak] Pasywka wroga [960302] — opis] 머리 부위 파괴 시, 매 턴마다 [DefenseDown] 5 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960302].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When the Head is broken, gain 5 [DefenseDown] every turn
   PL: Po zniszczeniu części Głowa co turę zyskuje: [DefenseDown] 5
640. [[refraction2bokgak] Pasywka wroga [960401] — nazwa] 오염시키는 잎사귀
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960401].name
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [[refraction2bokgak] Pasywka wroga [960401] — opis] 키다리 요정과 신사 요정에게 아래 효과 부여\n- 매 턴 시작 시 [Enhancement] 1 부여\n- 턴 종료 시 다음 턴에 [Enhancement] 1, [AttackDmgUp] 1 부여 (매 턴마다 얻는 효과량 +1)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960401].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement], [AttackDmgUp]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Apply the following effects on Fairy-Long-Legs and Fairy Gentleman:\n- Turn Start: Gain 1 [Enhancement]\n- Turn End: Gain 1 [Enhancement] and 1 [AttackDmgUp] next turn (gain +1 more every turn)
   PL: Nakłada na Wróżkę-Długonóżkę i Wróżkowego Dżentelmena poniższe efekty\n- Na początku każdej tury nakłada: [Enhancement] 1\n- Na koniec tury nakłada na następną turę: [Enhancement] 1, [AttackDmgUp] 1 (ilość zyskiwana co turę +1)
642. [[refraction2bokgak] Pasywka wroga [960501] — nazwa] 차원 도주
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960501].name
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [[refraction2bokgak] Pasywka wroga [960501] — opis] 두 번째 턴부터 일정 턴마다 4개의 무작위 차원을 소환하여 몸을 숨김.\n- 모든 부위가 흐트러짐 상태이면, 다음 턴에 발동\n- 차원으로 몸을 숨긴 상태에서는 흐트러짐 상태가 되지 않음.
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960501].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Starting from Turn 2, this unit summons 4 random Dimensions and hides\n- When all Parts are Staggered, this effect activates next turn\n- Cannot be Staggered while hidden inside a "Dimensional Rift"
   PL: Od drugiej tury co określoną liczbę tur przywołuje 4 losowe wymiary i się ukrywa.\n- Jeśli wszystkie części są w stanie przełamania, aktywuje się w następnej turze\n- Ukryty w wymiarze nie ulega przełamaniu.
644. [[refraction2bokgak] Pasywka wroga [960502] — nazwa] 갇혀버린 차원 탈출
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960502].name
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [[refraction2bokgak] Pasywka wroga [960502] — opis] 차원이 모두 파괴되면, 다음 턴에 차원에서 빠져나와 자신을 드러냄\n이후 [Charge] 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960502].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: When all "Dimensional Rifts" are broken, this unit voluntarily emerges from a "Dimensional Rift" next turn\nAfterward, this unit loses 5 [Charge] Count and all of its Parts' Stagger Thresholds are raised by 30
   PL: Po zniszczeniu wszystkich wymiarów w następnej turze wychodzi z wymiaru i się ujawnia\nNastępnie traci: [Charge] (licznik 5), a wszystkie części otrzymują 30 pkt obrażeń przełamania
646. [[refraction2bokgak] Pasywka wroga [960503] — nazwa] 차원 굴절 칼날 수복
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960503].name
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [[refraction2bokgak] Pasywka wroga [960503] — opis] 칼날 부위가 파괴되면, [Charge] 횟수 5를 잃음\n다음 턴 종료 시 [Charge] 횟수 2를 소모하여 파괴된 칼날 부위를 회복함.\n\n칼날 부위가 파괴된 상태면, 매 턴 시작 시 [AttackDown] 2를 얻음.
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960503].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [AttackDown]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: When the Blade Part is broken, lose 5 [Charge] Count\nAt the next Turn End, consume 2 [Charge] Count to restore the broken Blade\n\nWhile the Blade Part is broken, gain 2 [AttackDown] at every Turn Start
   PL: Po zniszczeniu części Ostrze traci: [Charge] (licznik 5)\nNa koniec następnej tury zużywa: [Charge] (licznik 2), by przywrócić zniszczoną część Ostrze.\n\nGdy część Ostrze jest zniszczona, na początku każdej tury zyskuje: [AttackDown] 2.
648. [[refraction2bokgak] Pasywka wroga [960504] — nazwa] 차원 강제 개방 시도 - 억지력 부분해제
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960504].name
   limit: do 90 znaków
   EN: Forced Dimensional Breach Attempt - Partial Deterrence Release
   PL: Próba Wymuszonego Otwarcia Wymiaru - Częściowe Zdjęcie Blokady
649. [[refraction2bokgak] Pasywka wroga [960504] — opis] 본체 체력이 60% 이하가 되면, 턴이 종료되고 패턴이 변경됨\n- 차원 도주[TabExplain] 패시브 비활성화\n- 갇혀버린 차원 탈출 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960504].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: At 60% or less Core HP, end turn and gain a new pattern\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of the arms is broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, tura się kończy i zmienia się wzorzec\n- Pasywka ‘Ucieczka w Wymiar’[TabExplain] przestaje działać\n- Pasywka ‘Ucieczka z wymiaru, który uwięził’ przestaje działać\n- Jeśli oba ramiona nie są zniszczone, co kilka tur używa potężnej umiejętności
650. [[refraction2bokgak] Pasywka wroga [960601] — nazwa] 피가 흐르는 차원
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960601].name
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [[refraction2bokgak] Pasywka wroga [960601] — opis] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960601].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [[refraction2bokgak] Pasywka wroga [960701] — nazwa] 독이 들끓는 차원
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960701].name
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [[refraction2bokgak] Pasywka wroga [960701] — opis] 독이 들끓는 차원을 통과했다면, 본체 최대 체력이 20% 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Wrzącej Trucizny: maks. HP Korpusu +20%
654. [[refraction2bokgak] Pasywka wroga [960801] — nazwa] 끊임없이 진동하는 차원
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960801].name
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [[refraction2bokgak] Pasywka wroga [960801] — opis] 끊임없이 진동하는 차원을 통과했다면, 최소 속도와 최대 속도 1 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Min & Max Speed +1 after passing through the Tremoring Dimension[TabExplain]
   PL: Jeśli przejdzie przez Nieustannie Drżący Wymiar: minimalna i maksymalna szybkość +1
656. [[refraction2bokgak] Pasywka wroga [960901] — nazwa] 전류를 뿜어내는 차원
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960901].name
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [[refraction2bokgak] Pasywka wroga [960901] — opis] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Coin Power +1 after passing through the Electrifying Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Tryskający Prądem: moc monety +1
658. [[refraction2bokgak] Pasywka wroga [961001] — nazwa] 영원한 굴레
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961001].name
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [[refraction2bokgak] Pasywka wroga [961001] — opis] 최대 체력이 (순환 횟수 X 5)%만큼 증가\n가하는 피해량이 (순환 횟수 X 5)%만큼 감소
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max HP increases by (Cycle Count x 5)%\nDeal -(Cycle Count x 5)% damage
   PL: Maks. HP +(licznik Obiegu x 5)%\nZadawane obrażenia -(licznik Obiegu x 5)%
660. [[refraction2bokgak] Pasywka wroga [961002] — nazwa] 부서진 표지판
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961002].name
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[refraction2bokgak] Pasywka wroga [961002] — opis] 표지판 부위가 파괴되면 장미의 최대 체력이 20%만큼 감소
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961002].desc
   limit: do 120 znaków
   EN: When the Sign is broken, Rose loses 20% max HP
   PL: Po zniszczeniu części Znak maks. HP róży maleje o 20%
662. [[refraction2bokgak] Pasywka wroga [961003] — nazwa] 흩어진 살점
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961003].name
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [[refraction2bokgak] Pasywka wroga [961003] — opis] 살 부위가 파괴되면 본체의 최대 체력이 20%만큼 감소
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961003].desc
   limit: do 120 znaków
   EN: When the Flesh is broken, Core loses 20% max HP
   PL: Po zniszczeniu części Ciało maks. HP Korpusu maleje o 20%
664. [[refraction2bokgak] Pasywka wroga [961004] — nazwa] 하나의 덩쿨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961004].name
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [[refraction2bokgak] Pasywka wroga [961004] — opis] 장미 처치 시 본체와 살 부위의 체력 30 감소\n- 이후, 이번 전투 동안 해당 죄악 속성의 내성 0.1 증가 (중첩 가능)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961004].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When a Rose is defeated, Core and Flesh lose 30 HP\n- Gain 0.1 Resistance to the corresponding Sin Affinity for this Encounter (Stackable)
   PL: Po pokonaniu róży HP Korpusu i części Ciało -30\n- Następnie do końca walki odporność na odpowiadający jej grzech +0,1 (kumuluje się)
666. [[refraction2bokgak] Pasywka wroga [961007] — nazwa] 죄를 머금은 가시 덩쿨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961007].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [[refraction2bokgak] Pasywka wroga [961007] — opis] 매 턴마다 모든 부위가 [PrepareSinRose] 효과를 가진 수감자 1명당, [Protection] 1, [DefenseUp] 4 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961007].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [PrepareSinRose], [Protection], [DefenseUp]
   znaczenie tagów: [PrepareSinRose] = 면류관 / Crown of Thorns; [Protection] = 보호 / Protection; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Every turn, all Parts gain 1 [Protection] and 4 [DefenseUp] for every Sinner that has the [PrepareSinRose] effect
   PL: Co turę wszystkie części zyskują za każdego Grzesznika z efektem [PrepareSinRose]: [Protection] 1, [DefenseUp] 4
668. [[refraction2bokgak] Pasywka wroga [961005] — nazwa] 활짝 핀 죄악
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961005].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [[refraction2bokgak] Pasywka wroga [961005] — opis] [BloomingRose]가 4가 되면, 이번 전투동안 [EnhanceRose]가 됨
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961005].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloomingRose], [EnhanceRose]
   znaczenie tagów: [BloomingRose] = 피어나는 죄 / Blooming Sin; [EnhanceRose] = 강화 상태 / Power-up State
   EN: At 4 [BloomingRose], enter [EnhanceRose] for this Encounter
   PL: Gdy [BloomingRose] osiągnie 4, do końca walki zyskuje: [EnhanceRose]
670. [[refraction2bokgak] Pasywka wroga [961006] — nazwa] 덩쿨에 핀 장미
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961006].name
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [[refraction2bokgak] Pasywka wroga [961006] — opis] 장미 표지판 본체 사망 시 사망
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961006].desc
   limit: do 120 znaków
   EN: Dies when the Core of Sign of Roses is killed
   PL: Ginie, gdy zginie Korpus Znaku Róż
672. [[refraction2bokgak] Pasywka wroga [961101] — nazwa] 증오
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961101].name
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [[refraction2bokgak] Pasywka wroga [961101] — opis] 피격 시 마다 다음 턴에 [AttackUp] 1, [DefenseDown] 1을 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [DefenseDown]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When hit, gain 1 [AttackUp] and 1 [DefenseDown] next turn
   PL: Po każdym przyjęciu ciosu zyskuje na następną turę: [AttackUp] 1, [DefenseDown] 1
674. [[refraction2bokgak] Pasywka wroga [961102] — nazwa] 잔화
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961102].name
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [[refraction2bokgak] Pasywka wroga [961102] — opis] 사망 시 대상에게 받은 피해량만큼 피해를 주고, [Combustion] 5 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When defeated, return the damage to the attacker and inflict 5 [Combustion]
   PL: Po śmierci zadaje celowi obrażenia równe otrzymanym od niego i nakłada: [Combustion] 5
676. [[refraction2bokgak] Pasywka wroga [961104] — nazwa] 끓어오르는 분노
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961104].name
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[refraction2bokgak] Pasywka wroga [961104] — opis] [EnhanceRose]일 때 스킬의 효과로 부여하는 [Combustion] +1\n[EnhanceRose]에서 사망 시 모든 아군에게 [Combustion] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961104].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Combustion]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Combustion] = 화상 / Burn
   EN: If this unit is in [EnhanceRose], inflict +1 more [Combustion] using Skill effects\nIf killed while in [EnhanceRose], inflict +4 [Combustion] Count to all allies
   PL: Dopóki ma efekt [EnhanceRose], [Combustion] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich sojuszników: [Combustion] (licznik +4)
678. [[refraction2bokgak] Pasywka wroga [961203] — nazwa] 일렁이는 색욕
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961203].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [[refraction2bokgak] Pasywka wroga [961203] — opis] [EnhanceRose]일 때 스킬의 효과로 부여하는 [Laceration] +1\n[EnhanceRose]에서 사망 시 모든 아군에게 [Laceration] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961203].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Laceration]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Laceration] = 출혈 / Bleed
   EN: If this unit is in [EnhanceRose], inflict +1 more [Laceration] using Skill effects\nIf killed while in [EnhanceRose], inflict +4 [Laceration] Count to all allies
   PL: Dopóki ma efekt [EnhanceRose], [Laceration] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich sojuszników: [Laceration] (licznik +4)
680. [[refraction2bokgak] Pasywka wroga [961301] — nazwa] 무기력
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961301].name
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [[refraction2bokgak] Pasywka wroga [961301] — opis] 피격 시 다음 턴에 흐트러짐 상태가 아니면 [Protection] 5를 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: When hit, gain 5 [Protection] next turn unless Staggered
   PL: Po przyjęciu ciosu, jeśli nie jest w stanie przełamania, zyskuje na następną turę: [Protection] 5
682. [[refraction2bokgak] Pasywka wroga [961303] — nazwa] 짓누르는 나태
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961303].name
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [[refraction2bokgak] Pasywka wroga [961303] — opis] [EnhanceRose]일 때 스킬의 효과로 부여하는 [Vibration] +1\n[EnhanceRose]에서 사망 시 모든 아군에게 [Vibration] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961303].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Vibration]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Vibration] = 진동 / Tremor
   EN: If this unit is in [EnhanceRose], inflict +1 more [Vibration] using Skill effects\nIf killed while in [EnhanceRose], inflict +4 [Vibration] Count to all allies
   PL: Dopóki ma efekt [EnhanceRose], [Vibration] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich sojuszników: [Vibration] (licznik +4)
684. [[refraction2bokgak] Pasywka wroga [961401] — nazwa] 허기
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961401].name
   (powtórzenie elementu 151 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [[refraction2bokgak] Pasywka wroga [961401] — opis] 턴 종료 시 이번 턴에 피해를 주지 못한 경우 다음 턴에 [BurstVulnerable] 2를 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BurstVulnerable]
   znaczenie tagów: [BurstVulnerable] = 파열 취약 / Rupture Fragility
   EN: Turn End: If this unit failed to deal damage this turn, gain 2 [BurstVulnerable] next turn
   PL: Jeśli na koniec tury w tej turze nie zadano obrażeń, zyskuje na następną turę: [BurstVulnerable] 2
686. [[refraction2bokgak] Pasywka wroga [961403] — nazwa] 자라나는 탐식
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961403].name
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [[refraction2bokgak] Pasywka wroga [961403] — opis] [EnhanceRose]일 때 스킬의 효과로 부여하는 [Burst] +1\n[EnhanceRose]에서 사망 시 모든 아군에게 [Burst] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961403].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Burst]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Burst] = 파열 / Rupture
   EN: If this unit is in [EnhanceRose], inflict +1 more [Burst] using Skill effects\nIf killed while in [EnhanceRose], inflict +4 [Burst] Count to all allies
   PL: Dopóki ma efekt [EnhanceRose], [Burst] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich sojuszników: [Burst] (licznik +4)
688. [[refraction2bokgak] Pasywka wroga [961502] — nazwa] 자기 파괴
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961502].name
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [[refraction2bokgak] Pasywka wroga [961502] — opis] 피격 시 다음 턴에 우울 내성이 약점(1.5)으로 변경되고, [Protection] 5 를 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: When hit, change Gloom Resist. to Weak(1.5) and gain 5 [Protection] next turn
   PL: Po przyjęciu ciosu w następnej turze odporność na Przygnębienie zmienia się w słabość (1,5); zyskuje: [Protection] 5
690. [[refraction2bokgak] Pasywka wroga [961504] — nazwa] 일렁이는 우울
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961504].name
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [[refraction2bokgak] Pasywka wroga [961504] — opis] [EnhanceRose]일 때 스킬의 효과로 부여하는 [Sinking] +1\n[EnhanceRose]에서 사망 시 모든 아군에게 [Sinking] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961504].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Sinking]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Sinking] = 침잠 / Sinking
   EN: If this unit is in [EnhanceRose], inflict +1 more [Sinking] using Skill effects\nIf killed while in [EnhanceRose], inflict +4 [Sinking] Count to all allies
   PL: Dopóki ma efekt [EnhanceRose], [Sinking] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich sojuszników: [Sinking] (licznik +4)
692. [[refraction2bokgak] Pasywka wroga [961604] — nazwa] 부풀어오른 오만
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961604].name
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [[refraction2bokgak] Pasywka wroga [961604] — opis] [EnhanceRose]일 때 턴 시작 시, 스킬의 효과로 부여하는 [Breath] +1\n[EnhanceRose]에서 사망 시 모든 적에게 [Breath] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961604].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Breath]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Breath] = 호흡 / Poise
   EN: Turn Start: If this unit is in [EnhanceRose], apply +1 more [Breath] using Skill effects\nIf killed while in [EnhanceRose], apply +4 [Breath] Count on all enemies
   PL: Na początku tury z efektem [EnhanceRose] [Breath] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich wrogów: [Breath] (licznik +4)
694. [[refraction2bokgak] Pasywka wroga [961704] — nazwa] 번뜩이는 질투
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961704].name
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [[refraction2bokgak] Pasywka wroga [961704] — opis] [EnhanceRose]일 때 턴 시작 시, 스킬의 효과로 부여하는 [Charge] 횟수 +1\n[EnhanceRose]에서 사망 시 모든 적에게 [Charge] 횟수 4 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961704].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [EnhanceRose], [Charge]
   znaczenie tagów: [EnhanceRose] = 강화 상태 / Power-up State; [Charge] = 충전 / Charge
   EN: Turn Start: If this unit is in [EnhanceRose], apply +1 more [Charge] Count using Skill effects\nIf killed while in [EnhanceRose], apply +4 [Charge] Count on all enemies
   PL: Na początku tury z efektem [EnhanceRose] licznik efektu [Charge] z umiejętności +1\nPo śmierci z efektem [EnhanceRose] nakłada na wszystkich wrogów: [Charge] (licznik +4)

## [refraction3] Wróg / część: Enemies_Refraction3
- plik gry: `Enemies_Refraction3.json`

696. [[refraction3] Wróg / część [999999] — nazwa] 몸통
   źródło: Enemies_Refraction3.json :: dataList[id=999999].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
697. [[refraction3] Wróg / część [999999] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=999999].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
698. [[refraction3] Wróg / część [8577] — nazwa] 굴절된 홍염나방
   źródło: Enemies_Refraction3.json :: dataList[id=8577].name
   limit: do 40 znaków
   EN: Refracted Ardor Blossom Moth
   PL: Załamana Ćma Płomiennego Kwiatu
699. [[refraction3] Wróg / część [8577] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8577].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
700. [[refraction3] Wróg / część [857701] — nazwa] 몸통
   źródło: Enemies_Refraction3.json :: dataList[id=857701].name
   (powtórzenie elementu 696 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [[refraction3] Wróg / część [857701] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=857701].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [[refraction3] Wróg / część [857702] — nazwa] 날개
   źródło: Enemies_Refraction3.json :: dataList[id=857702].name
   limit: do 40 znaków
   EN: Wings
   PL: Skrzydła
703. [[refraction3] Wróg / część [857702] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=857702].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[refraction3] Wróg / część [8578] — nazwa] 굴절된 머금은 목화
   źródło: Enemies_Refraction3.json :: dataList[id=8578].name
   limit: do 40 znaków
   EN: Refracted Drenched Gossypium
   PL: Załamana Nasiąknięta Bawełna
705. [[refraction3] Wróg / część [8578] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8578].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [[refraction3] Wróg / część [857801] — nazwa] 몸통
   źródło: Enemies_Refraction3.json :: dataList[id=857801].name
   (powtórzenie elementu 696 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [[refraction3] Wróg / część [857801] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=857801].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [[refraction3] Wróg / część [8585] — nazwa] 굴절된 경멸의 나선
   źródło: Enemies_Refraction3.json :: dataList[id=8585].name
   limit: do 40 znaków
   EN: Refracted Spiral of Contempt
   PL: Załamana Spirala Pogardy
709. [[refraction3] Wróg / część [8585] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8585].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [[refraction3] Wróg / część [858501] — nazwa] 몸통
   źródło: Enemies_Refraction3.json :: dataList[id=858501].name
   (powtórzenie elementu 696 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [[refraction3] Wróg / część [858501] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=858501].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [[refraction3] Wróg / część [858502] — nazwa] 손
   źródło: Enemies_Refraction3.json :: dataList[id=858502].name
   limit: do 40 znaków
   EN: Hands
   PL: Dłonie
713. [[refraction3] Wróg / część [858502] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=858502].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [[refraction3] Wróg / część [8571] — nazwa] 굴절된 살갗 예언자
   źródło: Enemies_Refraction3.json :: dataList[id=8571].name
   limit: do 40 znaków
   EN: Refracted Skin Prophet
   PL: Załamany Prorok ze Skóry
715. [[refraction3] Wróg / część [8571] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8571].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [[refraction3] Wróg / część [8572] — nazwa] 굴절된 촛불
   źródło: Enemies_Refraction3.json :: dataList[id=8572].name
   limit: do 40 znaków
   EN: Refracted Candle
   PL: Załamana Świeca
717. [[refraction3] Wróg / część [8572] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8572].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [[refraction3] Wróg / część [8573] — nazwa] 굴절된 걷는 진주
   źródło: Enemies_Refraction3.json :: dataList[id=8573].name
   limit: do 40 znaków
   EN: Refracted Ambling Pearl
   PL: Załamana Wędrowna Perła
719. [[refraction3] Wróg / część [8573] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8573].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [[refraction3] Wróg / część [8574] — nazwa] 굴절된 녹색 점액
   źródło: Enemies_Refraction3.json :: dataList[id=8574].name
   limit: do 40 znaków
   EN: Refracted Green Slime
   PL: Załamany Zielony Śluz
721. [[refraction3] Wróg / część [8574] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8574].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [[refraction3] Wróg / część [8575] — nazwa] 굴절된 꿈먹는 탁류
   źródło: Enemies_Refraction3.json :: dataList[id=8575].name
   limit: do 60 znaków
   EN: Refracted Dream-Devouring Siltcurrent
   PL: Załamany Mętny Nurt Pożerający Sny
723. [[refraction3] Wróg / część [8575] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8575].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [[refraction3] Wróg / część [8576] — nazwa] 굴절된 표류물
   źródło: Enemies_Refraction3.json :: dataList[id=8576].name
   limit: do 40 znaków
   EN: Refracted Flotsam
   PL: Załamany Rozbitek
725. [[refraction3] Wróg / część [8576] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8576].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [[refraction3] Wróg / część [8579] — nazwa] 굴절된 에이해브
   źródło: Enemies_Refraction3.json :: dataList[id=8579].name
   limit: do 40 znaków
   EN: Refracted Ahab
   PL: Załamany Ahab
727. [[refraction3] Wróg / część [8579] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8579].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [[refraction3] Wróg / część [8580] — nazwa] 굴절된 퀴케그
   źródło: Enemies_Refraction3.json :: dataList[id=8580].name
   limit: do 40 znaków
   EN: Refracted Queequeg
   PL: Załamany Queequeg
729. [[refraction3] Wróg / część [8580] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8580].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [[refraction3] Wróg / część [8581] — nazwa] 굴절된 스타벅
   źródło: Enemies_Refraction3.json :: dataList[id=8581].name
   limit: do 40 znaków
   EN: Refracted Starbuck
   PL: Załamany Starbuck
731. [[refraction3] Wróg / część [8581] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8581].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [[refraction3] Wróg / część [8582] — nazwa] 굴절된 개화 E.G.O::가스하푼
   źródło: Enemies_Refraction3.json :: dataList[id=8582].name
   limit: do 60 znaków
   EN: Refracted Effloresced E.G.O::GasHarpoon
   PL: Załamane Rozkwitłe E.G.O::Harpun Gazowy
733. [[refraction3] Wróg / część [8582] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8582].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [[refraction3] Wróg / część [85822] — nazwa] 굴절된 개화 E.G.O::가스하푼
   źródło: Enemies_Refraction3.json :: dataList[id=85822].name
   (powtórzenie elementu 732 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [[refraction3] Wróg / część [85822] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=85822].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [[refraction3] Wróg / część [85823] — nazwa] 굴절된 개화 E.G.O::가스하푼
   źródło: Enemies_Refraction3.json :: dataList[id=85823].name
   (powtórzenie elementu 732 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [[refraction3] Wróg / część [85823] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=85823].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [[refraction3] Wróg / część [8583] — nazwa] 굴절된 눈이 먼 피쿼드타운 주민
   źródło: Enemies_Refraction3.json :: dataList[id=8583].name
   limit: do 60 znaków
   EN: Refracted Blinded Pequod Town Villager
   PL: Załamany Oślepiony mieszkaniec Pequod Town
739. [[refraction3] Wróg / część [8583] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8583].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [[refraction3] Wróg / część [8584] — nazwa] 굴절된 입이 막힌 피쿼드타운 주민
   źródło: Enemies_Refraction3.json :: dataList[id=8584].name
   limit: do 60 znaków
   EN: Refracted Gagged Pequod Town Villager
   PL: Załamany Zakneblowany mieszkaniec Pequod Town
741. [[refraction3] Wróg / część [8584] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8584].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [[refraction3] Wróg / część [8586] — nazwa] 굴절된 구멍 손바닥 고래 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8586].name
   limit: do 60 znaków
   EN: Refracted Whale of the Porous Hand Mermaid
   PL: Załamana Syrena Wieloryba Dziurawej Dłoni
743. [[refraction3] Wróg / część [8586] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8586].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [[refraction3] Wróg / część [8587] — nazwa] 굴절된 구멍 손바닥 고래 병정 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8587].name
   limit: do 70 znaków
   EN: Refracted Whale of the Porous Hand Soldier Mermaid
   PL: Załamana Syrena-Żołnierz Wieloryba Dziurawej Dłoni
745. [[refraction3] Wróg / część [8587] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8587].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [[refraction3] Wróg / część [8588] — nazwa] 굴절된 눈이 먼 피쿼드타운 주민
   źródło: Enemies_Refraction3.json :: dataList[id=8588].name
   (powtórzenie elementu 738 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [[refraction3] Wróg / część [8588] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8588].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [[refraction3] Wróg / część [8589] — nazwa] 굴절된 입이 막힌 피쿼드타운 주민
   źródło: Enemies_Refraction3.json :: dataList[id=8589].name
   (powtórzenie elementu 740 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [[refraction3] Wróg / część [8589] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8589].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [[refraction3] Wróg / część [8590] — nazwa] 굴절된 쌍갈고리 해적단 콧수염 조직원
   źródło: Enemies_Refraction3.json :: dataList[id=8590].name
   limit: do 60 znaków
   EN: Refracted Moustachioed Twinhooks Pirate
   PL: Załamany Wąsaty Pirat Dwóch Haków
751. [[refraction3] Wróg / część [8590] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8590].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [[refraction3] Wróg / część [8591] — nazwa] 굴절된 쌍갈고리 해적단 반다나 조직원
   źródło: Enemies_Refraction3.json :: dataList[id=8591].name
   limit: do 60 znaków
   EN: Refracted Bandana-wearing Twinhooks Pirate
   PL: Załamany Pirat Dwóch Haków w Bandanie
753. [[refraction3] Wróg / część [8591] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8591].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [[refraction3] Wróg / część [8592] — nazwa] 굴절된 쌍갈고리 해적단 날렵한 조직원
   źródło: Enemies_Refraction3.json :: dataList[id=8592].name
   limit: do 50 znaków
   EN: Refracted Agile Twinhooks Pirate
   PL: Załamany Zwinny Pirat Dwóch Haków
755. [[refraction3] Wróg / część [8592] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8592].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [[refraction3] Wróg / część [8593] — nazwa] 굴절된 쌍갈고리 해적단 든든한 조직원
   źródło: Enemies_Refraction3.json :: dataList[id=8593].name
   limit: do 50 znaków
   EN: Refracted Tough Twinhooks Pirate
   PL: Załamany Krzepki Pirat Dwóch Haków
757. [[refraction3] Wróg / część [8593] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8593].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [[refraction3] Wróg / część [8594] — nazwa] 굴절된 쌍갈고리 해적단 부선장 스미
   źródło: Enemies_Refraction3.json :: dataList[id=8594].name
   limit: do 60 znaków
   EN: Refracted Twinhook Pirates First Mate Smee
   PL: Załamany Zastępca kapitana Piratów Dwóch Haków Smee
759. [[refraction3] Wróg / część [8594] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8594].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [[refraction3] Wróg / część [8595] — nazwa] 굴절된 창백해진 것-방패
   źródło: Enemies_Refraction3.json :: dataList[id=8595].name
   limit: do 50 znaków
   EN: Refracted Pallidified Thing-Shield
   PL: Załamany Zblakły Stwór-Tarcza
761. [[refraction3] Wróg / część [8595] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8595].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [[refraction3] Wróg / część [8596] — nazwa] 굴절된 창백해진 것-곤봉
   źródło: Enemies_Refraction3.json :: dataList[id=8596].name
   limit: do 50 znaków
   EN: Refracted Pallidified Thing-Club
   PL: Załamany Zblakły Stwór-Pałka
763. [[refraction3] Wróg / część [8596] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8596].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [[refraction3] Wróg / część [8597] — nazwa] 굴절된 창백해진 것-해적
   źródło: Enemies_Refraction3.json :: dataList[id=8597].name
   limit: do 50 znaków
   EN: Refracted Pallidified Thing-Pirate
   PL: Załamany Zblakły Stwór-Pirat
765. [[refraction3] Wróg / część [8597] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8597].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [[refraction3] Wróg / część [8598] — nazwa] 굴절된 창백해진 것-갈고리
   źródło: Enemies_Refraction3.json :: dataList[id=8598].name
   limit: do 50 znaków
   EN: Refracted Pallidified Thing-Hook
   PL: Załamany Zblakły Stwór-Hak
767. [[refraction3] Wróg / część [8598] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8598].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [[refraction3] Wróg / część [8599] — nazwa] 굴절된 창백한 흰색 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8599].name
   limit: do 50 znaków
   EN: Refracted Pallid White Mermaid
   PL: Załamana Blada Biała Syrena
769. [[refraction3] Wróg / część [8599] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8599].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [[refraction3] Wróg / część [8600] — nazwa] 굴절된 창백한 푸른 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8600].name
   limit: do 50 znaków
   EN: Refracted Pallid Blue Mermaid
   PL: Załamana Blada Niebieska Syrena
771. [[refraction3] Wróg / część [8600] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8600].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [[refraction3] Wróg / część [8601] — nazwa] 굴절된 창백한 얽힌 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8601].name
   limit: do 50 znaków
   EN: Refracted Pallid Entwined Mermaid
   PL: Załamana Blada Splątana Syrena
773. [[refraction3] Wróg / część [8601] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8601].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [[refraction3] Wróg / część [8602] — nazwa] 굴절된 창백하고도 푸른 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8602].name
   limit: do 50 znaków
   EN: Refracted Pallid and Blue Mermaid
   PL: Załamana Blada i Niebieska Syrena
775. [[refraction3] Wróg / część [8602] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8602].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [[refraction3] Wróg / część [8603] — nazwa] 굴절된 천가닥 줄기 고래 인어
   źródło: Enemies_Refraction3.json :: dataList[id=8603].name
   limit: do 70 znaków
   EN: Refracted Whale of the Thousand Strands Mermaid
   PL: Załamana Syrena Wieloryba Tysiąca Pasm
777. [[refraction3] Wróg / część [8603] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8603].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
778. [[refraction3] Wróg / część [8604] — nazwa] 굴절된 손아귀
   źródło: Enemies_Refraction3.json :: dataList[id=8604].name
   limit: do 40 znaków
   EN: Refracted Grasp
   PL: Załamany Uchwyt
779. [[refraction3] Wróg / część [8604] — opis] 본체
   źródło: Enemies_Refraction3.json :: dataList[id=8604].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [[refraction3] Wróg / część [860401] — nazwa] 손아귀
   źródło: Enemies_Refraction3.json :: dataList[id=860401].name
   limit: do 40 znaków
   EN: Grasp
   PL: Uchwyt
781. [[refraction3] Wróg / część [860401] — opis] 부위
   źródło: Enemies_Refraction3.json :: dataList[id=860401].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction3] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction3
- grupa rozdziału/trybu: `refraction3` · plik: `Skills_Abnormality_Refraction3.json`

782. [Umiejętność wroga [857801] (ulepszenie 1) — nazwa] 목화 심기
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857801].levelList[level=1].name
   limit: do 40 znaków
   EN: Gossypium Planting
   PL: Sadzenie Bawełny
783. [Umiejętność wroga [857801] (ulepszenie 1) — opis] [WhenUse] 대상에게 [MRcAfBa] 3 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [MRcAfBa]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [MRcAfBa] = 목화 / Gossypium
   EN: [WhenUse] Inflict 3 [MRcAfBa]
   PL: [WhenUse] Nakłada: [MRcAfBa] 3
784. [Umiejętność wroga [857801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)
785. [Umiejętność wroga [857802] (ulepszenie 1) — nazwa] 상처 심기
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857802].levelList[level=1].name
   limit: do 40 znaków
   EN: Wound Planting
   PL: Sadzenie Ran
786. [Umiejętność wroga [857802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [857802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 4 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 4
788. [Umiejętność wroga [857803] (ulepszenie 1) — nazwa] 빨아들이는 뿌리
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857803].levelList[level=1].name
   limit: do 40 znaków
   EN: Draining Roots
   PL: Wysysające Korzenie
789. [Umiejętność wroga [857803] (ulepszenie 1) — opis] [CantDuel]\n속도가 가장 느린 [MRcAfBa]를 가진 대상 공격\n대상의 ([MRcAfBa] X 10)%만큼 피해량이 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857803].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [MRcAfBa]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MRcAfBa] = 목화 / Gossypium
   EN: [CantDuel]\nAmong targets with [MRcAfBa], attack the unit with the slowest Speed;\nDeal +([MRcAfBa] x 10)% damage
   PL: [CantDuel]\nAtakuje najwolniejszy cel z efektem [MRcAfBa]\nObrażenia +(wartość efektu [MRcAfBa] celu x 10)%
790. [Umiejętność wroga [857803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 ([MRcAfBa] X 5)%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAfBa]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAfBa] = 목화 / Gossypium
   EN: [OnSucceedAttack] Heal by ([MRcAfBa] x 5)% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe (wartość efektu [MRcAfBa] x 5)% zadanych obrażeń
791. [Umiejętność wroga [857803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 ([MRcAfBa] X 5)%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 790 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [857804] (ulepszenie 1) — nazwa] 뒤덮는 목화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857804].levelList[level=1].name
   limit: do 40 znaków
   EN: Flourishing Gossypium
   PL: Zarastająca Bawełna
793. [Umiejętność wroga [857804] (ulepszenie 1) — opis] [Laceration]이 가장 많은 대상 공격\n[WhenUse] 메인 타겟이 [Laceration]이 가장 많은 적이면, 기본 위력 +5, 부여하는 효과 2배
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857804].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: Attacks the target with the most [Laceration]\n[WhenUse] If the main target is the target with the most [Laceration], Base Power +5, inflict x2 the effects
   PL: Atakuje cel z największym efektem [Laceration]\n[WhenUse] Jeśli główny cel to wróg z największym efektem [Laceration]: moc bazowa +5, nakładane efekty x2
794. [Umiejętność wroga [857804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2, [ScarletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Inflict 2 [Binding] and 2 [ScarletTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2, [ScarletTakeDamageUp] 2
795. [Umiejętność wroga [857804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration] and +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8 (licznik +4)
796. [Umiejętność wroga [857805] (ulepszenie 1) — nazwa] 흩뿌려지는 목화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857805].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Gossypium
   PL: Rozsiewana Bawełna
797. [Umiejętność wroga [857805] (ulepszenie 1) — opis] 체력이 가장 낮은 [MRcAfBa]를 가진 대상 공격\n[WhenUse] 메인 타겟이 [Laceration]이 가장 많은 적이면, 기본 위력 +5\n[EndBattle] 다음 턴에 [MRcAfBb] 상태가 해제됨.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857805].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [MRcAfBa], [WhenUse], [Laceration], [EndBattle], [MRcAfBb]
   znaczenie tagów: [MRcAfBa] = 목화 / Gossypium; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndBattle] = [턴 종료 시] / [Turn End]; [MRcAfBb] = 붉게 물든 목화 / Red-stained Gossypium
   EN: Among targets with [MRcAfBa], attack the unit with the least HP\n[WhenUse] If the main target is the target with the most [Laceration], Base Power +5\n[EndBattle] [MRcAfBb] state expires next turn.
   PL: Atakuje cel z efektem [MRcAfBa] o najniższym HP\n[WhenUse] Jeśli główny cel to wróg z największym efektem [Laceration]: moc bazowa +5\n[EndBattle] W następnej turze znika efekt [MRcAfBb].
798. [Umiejętność wroga [857805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4 (licznik +2)
799. [Umiejętność wroga [857805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Umiejętność wroga [857806] (ulepszenie 1) — nazwa] 흩어지는 바람
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857806].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Wind
   PL: Rozwiewający Wiatr
801. [Umiejętność wroga [857806] (ulepszenie 1) — opis] [OnSucceedEvade] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857806].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Laceration]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedEvade] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedEvade] Nakłada: [Laceration] 3 (licznik +1)
802. [Umiejętność wroga [857807] (ulepszenie 1) — nazwa] 뒤덮혀오는 목화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857807].levelList[level=1].name
   limit: do 40 znaków
   EN: Encroaching Gossypium
   PL: Nadciągająca Bawełna
803. [Umiejętność wroga [857807] (ulepszenie 1) — opis] [CantDuel]\n가장 느린 대상 우선 공격\n이 공격 스킬이 가하는 피해가 0이 됨.\n[StartBattle] 다음 턴에 [MRcAfBb] 상태가 됨.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857807].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [MRcAfBb]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [MRcAfBb] = 붉게 물든 목화 / Red-stained Gossypium
   EN: [CantDuel]\nPrioritizes the unit with the slowest Speed\nDamage dealt by this Attack Skill is fixed to 0.\n[StartBattle] Enter [MRcAfBb] state next turn.
   PL: [CantDuel]\nAtakuje najpierw najwolniejszy cel\nObrażenia zadawane tą umiejętnością ataku wynoszą 0.\n[StartBattle] W następnej turze zyskuje: [MRcAfBb].
804. [Umiejętność wroga [857807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MRcAfBa] 3 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAfBa]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAfBa] = 목화 / Gossypium
   EN: [OnSucceedAttack] Inflict 3 [MRcAfBa]
   PL: [OnSucceedAttack] Nakłada: [MRcAfBa] 3
805. [Umiejętność wroga [857808] (ulepszenie 1) — nazwa] 흩뿌려지는 붉게 물든 목화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].name
   limit: do 50 znaków
   EN: Scattering Red-stained Gossypium
   PL: Rozsiewana Bawełna Zbroczona Czerwienią
806. [Umiejętność wroga [857808] (ulepszenie 1) — opis] [Laceration]이 가장 많은 대상을 우선 공격\n[WhenUse] 메인 타겟이 [Laceration]이 가장 많은 적이면, 기본 위력 +10\n대상의 [Laceration]이 10 이상이면, 피해량 +50%
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes the target with the most [Laceration]\n[WhenUse] If the main target is the target with the most [Laceration], Base Power +10\nIf target has 10+ [Laceration], deal +50% damage
   PL: Atakuje najpierw cel z największym efektem [Laceration]\n[WhenUse] Jeśli główny cel to wróg z największym efektem [Laceration]: moc bazowa +10\nJeśli [Laceration] celu wynosi co najmniej 10: obrażenia +50%
807. [Umiejętność wroga [857808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration] 5 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +4)
808. [Umiejętność wroga [857808] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 자신의 체력 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal HP equal to [Laceration] on target
   PL: [OnSucceedAttack] Odzyskuje HP równe wartości efektu [Laceration] celu
809. [Umiejętność wroga [857808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration] 5 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Umiejętność wroga [857808] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 자신의 체력 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857808].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 808 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Umiejętność wroga [857701] (ulepszenie 1) — nazwa] 화염 강타
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857701].levelList[level=1].name
   limit: do 40 znaków
   EN: Flame Strike
   PL: Płomienne Uderzenie
812. [Umiejętność wroga [857701] (ulepszenie 1) — opis] [WhenUse] [MRcAiBa] 1 얻음
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [MRcAiBa]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [MRcAiBa] = 불씨 / Ember
   EN: [WhenUse] Gain 1 [MRcAiBa]
   PL: [WhenUse] Zyskuje: [MRcAiBa] 1
813. [Umiejętność wroga [857701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3 (licznik +2)
814. [Umiejętność wroga [857702] (ulepszenie 1) — nazwa] 홍염익
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857702].levelList[level=1].name
   limit: do 40 znaków
   EN: Ardor Blossom Pinions
   PL: Skrzydła Płomiennego Kwiatu
815. [Umiejętność wroga [857702] (ulepszenie 1) — opis] [WhenUse] [MRcAiBa] 1 얻음
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857702].levelList[level=1].desc
   (powtórzenie elementu 812 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Umiejętność wroga [857702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonResistDown] 2 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CrimsonResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrimsonResistDown] = 분노 내성 약화 / Wrath Resist Down
   EN: [OnSucceedAttack] Inflict 2 [CrimsonResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [CrimsonResistDown] 2
817. [Umiejętność wroga [857703] (ulepszenie 1) — nazwa] 점화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857703].levelList[level=1].name
   limit: do 40 znaków
   EN: Spark
   PL: Podpalenie
818. [Umiejętność wroga [857703] (ulepszenie 1) — opis] [WinDuel] 대상의 [Combustion]만큼 [Combustion] 부여.\n[WhenUse] 대상의 [Combustion] 횟수 2 증가.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857703].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Combustion], [WhenUse]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn; [WhenUse] = [사용시] / [On Use]
   EN: [WinDuel] Inflict [Combustion] equal to [Combustion] on target.\n[WhenUse] Inflict +2 [Combustion] Count.
   PL: [WinDuel] Nakłada: [Combustion] o wartości równej efektowi [Combustion] celu.\n[WhenUse] Nakłada: [Combustion] (licznik +2).
819. [Umiejętność wroga [857703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [MRcAiBb]가 3 이상이면, [Combustion] 횟수 2 증가, [Combustion] 10, [MRcAiBc]를 2 부여.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAiBb], [Combustion], [MRcAiBc]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAiBb] = 아른거리는 불씨 / Shimmering Ember; [Combustion] = 화상 / Burn; [MRcAiBc] = 점화 / Spark
   EN: [OnSucceedAttack] If target has 3+ [MRcAiBb], inflict +2 [Combustion] Count, 10 [Combustion], and 2 [MRcAiBc].
   PL: [OnSucceedAttack] Jeśli [MRcAiBb] celu wynosi co najmniej 3, nakłada: [Combustion] 10 (licznik +2), [MRcAiBc] 2.
820. [Umiejętność wroga [857703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 6 부여, [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion] and +4 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6 (licznik +4)
821. [Umiejętność wroga [857703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonResistDown] 2 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 816 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Umiejętność wroga [857704] (ulepszenie 1) — nazwa] 분진 폭발
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].name
   limit: do 40 znaków
   EN: Dust Explosion
   PL: Wybuch Pyłu
823. [Umiejętność wroga [857704] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion]이 7이상이면, 이 스킬의 합 위력 +2
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] If target has 7+ [Combustion], this Skill gains Clash Power +2
   PL: [WhenUse] Jeśli [Combustion] celu wynosi co najmniej 7: siła starcia tej umiejętności +2
824. [Umiejętność wroga [857704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] Licznik efektu [Combustion] celu rośnie o liczbę umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze
825. [Umiejętność wroga [857704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] Licznik efektu [Combustion] najwolniejszego wroga rośnie o liczbę umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje
826. [Umiejętność wroga [857704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] Nakłada: [Combustion] o wartości równej liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze
827. [Umiejętność wroga [857704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] Nakłada na najwolniejszego wroga: [Combustion] o wartości równej liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje
828. [Umiejętność wroga [857705] (ulepszenie 1) — nazwa] 홍염살
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].name
   limit: do 40 znaków
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu
829. [Umiejętność wroga [857705] (ulepszenie 1) — opis] (이번 턴에 홍염나방이 사용할 분노 스킬 수 * 2)만큼 합 위력이 증가\n[WhenUse] 모든 적에게 (홍염나방이 사용할 분노 스킬 수 * 2)만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: Gain Clash Power equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2)\n[WhenUse] Inflict (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2) [Combustion] to all enemies
   PL: Siła starcia rośnie o (liczba umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze * 2)\n[WhenUse] Nakłada na wszystkich wrogów: [Combustion] równy (liczba umiejętności typu Gniew, których użyje Ćma Płomiennego Kwiatu * 2)
830. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
831. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, Inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] Nakłada na najwolniejszego wroga: [Combustion] równy liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze, i zwiększa licznik tego efektu
832. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상 입힘
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 10% zadanych obrażeń
835. [Umiejętność wroga [857705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [EndSkill] 이 피해로 흐트러짐 상태가 된 적에게 [Combustion] 10 부여.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Combustion]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Combustion] = 화상 / Burn
   EN: [EndSkill] Inflict 10 [Combustion] against targets that have been Staggered by this
   PL: [EndSkill] Nakłada na wrogów przełamanych tymi obrażeniami: [Combustion] 10.
836. [Umiejętność wroga [857706] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857706].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
837. [Umiejętność wroga [857706] (ulepszenie 1) — opis] [WhenUseEvade] 대상에게 [Combustion] 4 부여.\n[OnSucceedEvade] 다음 턴에 [MRcAiBa] 1 얻음.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUseEvade], [Combustion], [OnSucceedEvade], [MRcAiBa]
   znaczenie tagów: [WhenUseEvade] = [회피 사용시] / [On Evade Use]; [Combustion] = 화상 / Burn; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [MRcAiBa] = 불씨 / Ember
   EN: [WhenUseEvade] Inflict 4 [Combustion].\n[OnSucceedEvade] Gain 1 [MRcAiBa] next turn.
   PL: [WhenUseEvade] Nakłada: [Combustion] 4.\n[OnSucceedEvade] Zyskuje na następną turę: [MRcAiBa] 1.
838. [Umiejętność wroga [857712] (ulepszenie 1) — nazwa] 불씨 지피기
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857712].levelList[level=1].name
   limit: do 40 znaków
   EN: Stoke the Flames
   PL: Podsycanie Ognia
839. [Umiejętność wroga [857712] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n이 공격 스킬이 가하는 피해는 0이 됨.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857712].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantDuel]\n[CantChangeTarget]\nDamage dealt by this Attack Skill is fixed to 0.
   PL: [CantDuel]\n[CantChangeTarget]\nObrażenia zadawane tą umiejętnością ataku wynoszą 0.
840. [Umiejętność wroga [857712] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [MRcAiBb] 2 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857712].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAiBb]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAiBb] = 아른거리는 불씨 / Shimmering Ember
   EN: [OnSucceedAttack] Inflict 2 [MRcAiBb] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [MRcAiBb] 2
841. [Umiejętność wroga [858501] (ulepszenie 1) — nazwa] 꿰뚫을지니
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858501].levelList[level=1].name
   limit: do 40 znaków
   EN: It Shall Penetrate
   PL: Niechaj Przebije
842. [Umiejętność wroga [858501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
843. [Umiejętność wroga [858501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +2)
844. [Umiejętność wroga [858502] (ulepszenie 1) — nazwa] 천천히 스며들지니
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].name
   limit: do 40 znaków
   EN: It Shall Be Insidious
   PL: Niechaj Wolno Przenika
845. [Umiejętność wroga [858502] (ulepszenie 1) — opis] [WinDuel] 코인 효과로 부여하는 [Vulnerable]과 [Binding]이 2배가 됨.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Vulnerable], [Binding]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Vulnerable] = 취약 / Fragile; [Binding] = 속박 / Bind
   EN: [WinDuel] Double the [Vulnerable] and [Binding] inflicted by Coin effects.
   PL: [WinDuel] [Vulnerable] i [Binding] z efektów monet są nakładane podwójnie.
846. [Umiejętność wroga [858502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4 (licznik +2)
847. [Umiejętność wroga [858502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackHead] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Vulnerable] 1
848. [Umiejętność wroga [858502] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Binding] 1
849. [Umiejętność wroga [858502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 842 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [Umiejętność wroga [858502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration], [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed; [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +2)
851. [Umiejętność wroga [858503] (ulepszenie 1) — nazwa] 쥘지어다
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858503].levelList[level=1].name
   limit: do 40 znaków
   EN: It Shall Grip
   PL: Niechaj Pochwyci
852. [Umiejętność wroga [858503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 2
853. [Umiejętność wroga [858503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [DefenseDown] 3 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 3 [DefenseDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [DefenseDown] 3
854. [Umiejętność wroga [858503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
855. [Umiejętność wroga [858503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttackHead] Gain 1 [AttackDmgUp] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: [AttackDmgUp] 1
856. [Umiejętność wroga [858504] (ulepszenie 1) — nazwa] 옥죄이니
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858504].levelList[level=1].name
   limit: do 40 znaków
   EN: It Shall Constrict
   PL: Niechaj Zaciśnie
857. [Umiejętność wroga [858504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [MRcAmBb] 3 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAmBb]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAmBb] = 손아귀 / Grasp
   EN: [OnSucceedAttack] Inflict 3 [MRcAmBb]
   PL: [OnSucceedAttack] Nakłada: [MRcAmBb] 3
858. [Umiejętność wroga [858504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp] 1
859. [Umiejętność wroga [858504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [MRcAmBb] 3 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 857 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [Umiejętność wroga [858504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 858 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Umiejętność wroga [858505] (ulepszenie 1) — nazwa] 지나칠지니
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].name
   limit: do 40 znaków
   EN: It Shall Shun
   PL: Niechaj Ominie
862. [Umiejętność wroga [858505] (ulepszenie 1) — opis] 손아귀가 생존해 있다면, 최종 위력 +5
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].desc
   limit: do 120 znaków
   EN: If there is a surviving 'Grasp' unit, Final Power +5
   PL: Jeśli Uchwyt żyje: moc końcowa +5
863. [Umiejętność wroga [858505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8 (licznik +3)
864. [Umiejętność wroga [858505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 정신력 10 피해
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 SP damage
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń Poczytalności
865. [Umiejętność wroga [858505] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 20만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 20
   PL: [OnSucceedAttackHead] Zadaje 20 pkt obrażeń przełamania
866. [Umiejętność wroga [858506] (ulepszenie 1) — nazwa] 모든 것을 경멸할지어다
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].name
   limit: do 40 znaków
   EN: And it Shall Contempt All
   PL: Niechaj Wszystkim Gardzi
867. [Umiejętność wroga [858506] (ulepszenie 1) — opis] 손아귀가 생존해 있다면, 최종 위력 +5\n[EndBattle] 모든 적의 시선 제거
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [MRcAmBc]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [MRcAmBc] = 시선 / Gaze
   EN: If there is a surviving 'Grasp' unit, Final Power +5\n[EndBattle] Remove [MRcAmBc] from all enemies
   PL: Jeśli Uchwyt żyje: moc końcowa +5\n[EndBattle] Usuwa wszystkim wrogom efekt Spojrzenie
868. [Umiejętność wroga [858506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10 (licznik +2)
869. [Umiejętność wroga [858506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8 (licznik +2)
870. [Umiejętność wroga [858506] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 15 피해
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 SP damage
   PL: [OnSucceedAttack] Zadaje 15 pkt obrażeń Poczytalności
871. [Umiejętność wroga [858506] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttackHead] 30만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 30
   PL: [OnSucceedAttackHead] Zadaje 30 pkt obrażeń przełamania
872. [Umiejętność wroga [858507] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858507].levelList[level=1].name
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [Umiejętność wroga [858507] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 정신력 4 피해
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858507].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Deal 4 SP damage
   PL: [OnSucceedEvade] Zadaje celowi 4 pkt obrażeń Poczytalności
874. [Umiejętność wroga [857101] (ulepszenie 1) — nazwa] 6장 5절
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].name
   limit: do 40 znaków
   EN: 6:5
   PL: 6:5
875. [Umiejętność wroga [857101] (ulepszenie 1) — opis] [CantDuel][CantChangeTarget]\n대상의 피해를 자신이 받음. 다음 턴에 흐트러짐.\n[AaCePcBa]이 없는 무작위 적에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [AaCePcBa], [EndBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [AaCePcBa] = 표식 / Marked; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CantDuel][CantChangeTarget]\nTake damage in the target's place. Get staggered next turn.\nInflict Marked on a random enemy without [AaCePcBa].\n[EndBattle] All Candles heal to Max HP
   PL: [CantDuel][CantChangeTarget]\nPrzyjmuje na siebie obrażenia celu. W następnej turze zostaje przełamana.\nNakłada na następną turę na losowego wroga bez efektu [AaCePcBa]: Naznaczenie.\n[EndBattle] Wszystkie świece w pełni odzyskują HP
876. [Umiejętność wroga [857101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 최대 체력을 5%만큼 감소.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] This unit's max HP decreases by 5%.
   PL: [OnSucceedAttack] Obniża własne maks. HP o 5%.
877. [Umiejętność wroga [857101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Burn on self
   PL: [OnSucceedAttack] Nakłada na siebie: Oparzenie 10
878. [Umiejętność wroga [857101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 최대 체력을 5%만큼 감소.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 876 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [857101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 877 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
880. [Umiejętność wroga [857102] (ulepszenie 1) — nazwa] 예언을 멸시치 말라
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857102].levelList[level=1].name
   limit: do 40 znaków
   EN: Scorn Not the Prophecy
   PL: Nie Gardź Proroctwem
881. [Umiejętność wroga [857102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Combustion] 5 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion] and +2 [Combustion] Count on target
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5 (licznik +2)
882. [Umiejętność wroga [857102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 체력 20 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20 HP on self
   PL: [OnSucceedAttack] Odzyskuje 20 pkt HP
883. [Umiejętność wroga [858201] (ulepszenie 1) — nazwa] 퍼져나오는 백화
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858201].levelList[level=1].name
   limit: do 40 znaków
   EN: Insidious Pallidification
   PL: Szerzące się Zblaknięcie
884. [Umiejętność wroga [858201] (ulepszenie 1) — opis] [StartBattle] 최대 체력의 10%만큼 보호막을 얻음. 퀴케그의 자아 1 당 최대 체력의 0.3%만큼 보호막을 추가로 얻음.\n 보호막이 있는동안 피격 시 대상의 정신력 5 감소.\n피격 시 퀴케그의 자아 10당 스킬 1회 재사용
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858201].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 10% of Max HP as Shield. For every Queequeg's Ego, gain additional 0.3% of Max HP as additional Shield.\nWhen attacked while Shielded, attacker loses 5 SP\nWhen attacked, use this Skill once for every 10 Queequeg's Ego
   PL: [StartBattle] Zyskuje Tarczę równą 10% maks. HP. Za każdy punkt efektu Jaźń Queequeg zyskuje dodatkową Tarczę równą 0,3% maks. HP.\n Dopóki ma Tarczę, po przyjęciu ciosu Poczytalność celu -5.\nPo przyjęciu ciosu za każde 10 punktów efektu Jaźń Queequeg umiejętność jest używana ponownie 1 raz
885. [Umiejętność wroga [858201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 1
886. [Umiejętność wroga [858201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 1 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction3] Pasywka wroga: Passives_Abnormality_Refraction3
- plik gry: `Passives_Abnormality_Refraction3.json`

887. [[refraction3] Pasywka wroga [858801] — nazwa] 주입된 증오와 미움
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858801].name
   limit: do 50 znaków
   EN: Injected Hatred and Animosity
   PL: Wstrzyknięta Nienawiść i Wrogość
888. [[refraction3] Pasywka wroga [858801] — opis] 턴 종료 시 본체 체력이 50% 미만이면, 다음 턴에 [Enhancement] 1을 얻음. (전투 당 1회 발동)
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn End: At 50%- Core HP, gain 1 [Enhancement] next turn. (once per encounter)
   PL: Jeśli na koniec tury HP Korpusu jest poniżej 50%, zyskuje na następną turę: [Enhancement] 1. (1 raz na walkę)
889. [[refraction3] Pasywka wroga [857801] — nazwa] 흰 목화
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857801].name
   limit: do 40 znaków
   EN: White Gossypium
   PL: Biała Bawełna
890. [[refraction3] Pasywka wroga [857801] — opis] 턴 종료 시 흐트러짐 상태인 적이 흐트러짐 상태에서 풀려나는 대신 다음 턴에 (흐트러짐 단계 × 8)만큼 [Laceration], [Reduction] 2를 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857801].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Reduction]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: Turn End: un-Stagger enemies, and inflict (Stagger LV x 8) [Laceration] and 2 [Reduction] on them next turn.
   PL: Na koniec tury przełamany wróg zamiast wyjść z przełamania zyskuje w następnej turze [Laceration] (poziom przełamania x 8) i [Reduction] 2.
891. [[refraction3] Pasywka wroga [857802] — nazwa] 얽혀오는 뿌리
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857802].name
   limit: do 40 znaków
   EN: Binding Roots
   PL: Oplatające Korzenie
892. [[refraction3] Pasywka wroga [857802] — opis] 턴 종료 시, 목화를 보유한 모든 적에게 다음 턴에 [Binding] 1 부여
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Turn End: Apply 1 [Binding] to all enemies with Gossypium
   PL: Na koniec tury nakłada na wszystkich wrogów z Bawełną na następną turę: [Binding] 1
893. [[refraction3] Pasywka wroga [857803] — nazwa] 붉게 물든 목화
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857803].name
   limit: do 40 znaków
   EN: Red-stained Gossypium
   PL: Bawełna Zbroczona Czerwienią
894. [[refraction3] Pasywka wroga [857803] — opis] 남은 본체 체력이 20%이하일 때, 턴 종료 시 [MRcAfBb] 상태가 됨. 이후 [MRcAfBb] 상태가 해제되지 않음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAfBb]
   znaczenie tagów: [MRcAfBb] = 붉게 물든 목화 / Red-stained Gossypium
   EN: At 20%- Core HP, become [MRcAfBb] at Turn End. This [MRcAfBb] does not expire.
   PL: Jeśli na koniec tury zostało 20% HP Korpusu lub mniej, zyskuje: [MRcAfBb]. Potem efekt [MRcAfBb] już nie znika.
895. [[refraction3] Pasywka wroga [857804] — nazwa] 피를 머금을
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857804].name
   limit: do 40 znaków
   EN: To be Drenched in Blood
   PL: Nasiąknąć Krwią
896. [[refraction3] Pasywka wroga [857804] — opis] 공격 스킬로 적중 시 대상의 [Laceration]만큼 체력 회복.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857804].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When hitting a target with an Attack Skill, heal HP equal to [Laceration] on target.
   PL: Po trafieniu umiejętnością ataku odzyskuje HP równe wartości efektu [Laceration] celu.
897. [[refraction3] Pasywka wroga [857805] — nazwa] 목화 심기
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857805].name
   (powtórzenie elementu 782 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [[refraction3] Pasywka wroga [857805] — opis] 흩뿌려지는 목화로 합 패배 시, 다음 턴에 뒤덮혀오는 목화를 사용함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857805].desc
   limit: do 120 znaków
   EN: If this unit loses a Clash using Scattering Gossypium, use Encroaching Gossypium next turn.
   PL: Po przegraniu starcia umiejętnością Rozsiewana bawełna w następnej turze używa umiejętności Nadciągająca bawełna.
899. [[refraction3] Pasywka wroga [857806] — nazwa] 흐드러지는 목화
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857806].name
   limit: do 40 znaków
   EN: Flowering Gossypium
   PL: Bujna Bawełna
900. [[refraction3] Pasywka wroga [857806] — opis] 몸통 부위 파괴되면, 모든 적의 목화 절반 감소.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857806].desc
   limit: do 120 znaków
   EN: When the Body Part is broken, halve the value of Gossypium on all enemies.
   PL: Po zniszczeniu części Tułów Bawełna wszystkich wrogów maleje o połowę.
901. [[refraction3] Pasywka wroga [857701] — nazwa] 타오르는 불씨
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857701].name
   limit: do 40 znaków
   EN: Flaming Ember
   PL: Płonąca Iskra
902. [[refraction3] Pasywka wroga [857701] — opis] 불씨 수만큼 다른 속성의 스킬 분노 속성으로 변경함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857701].desc
   limit: do 130 znaków
   EN: Convert a number of non-Wrath Affinity Skills equal to the value of Ember into Wrath Affinity.
   PL: Tyle umiejętności innych typów, ile wynosi Iskra Płomienia, zmienia typ na Gniew.
903. [[refraction3] Pasywka wroga [857702] — nazwa] 맞물리는 홍염
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857702].name
   limit: do 40 znaków
   EN: Interlocking Ardor Blossom
   PL: Zazębiające się Płomienie Kwiatu
904. [[refraction3] Pasywka wroga [857702] — opis] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 적중 시 [Combustion] 부여.\n적중시 (이번 턴에 홍염나방이 사용할 분노 스킬 수 X 2)만큼 체력 회복함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857702].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On Hit, inflict [Combustion] equal to (# of Wrath Affinity Skills that the Ardor Blossom Moth will use this turn).\nOn Hit, heal HP equal to (# of Wrath Affinity Skills that the Ardor Blossom Moth will use this turn x 2).
   PL: Po trafieniu nakłada: [Combustion] o wartości równej liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze.\nPo trafieniu odzyskuje HP równe (liczba umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze X 2).
905. [[refraction3] Pasywka wroga [857703] — nazwa] 마지막 불씨
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857703].name
   limit: do 40 znaków
   EN: The Last Ember
   PL: Ostatnia Iskra
906. [[refraction3] Pasywka wroga [857703] — opis] 체력이 30%이하가 되었을 때, 얻는 [MRcAiBa] +1
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857703].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAiBa]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember
   EN: At 30%- HP, gain +1 more [MRcAiBa]
   PL: Gdy HP spadnie do 30% lub mniej, zyskiwany [MRcAiBa] +1
907. [[refraction3] Pasywka wroga [857704] — nazwa] 불씨 지피기
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857704].name
   (powtórzenie elementu 838 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [[refraction3] Pasywka wroga [857704] — opis] 홍염살을 사용할 때, 환상체의 [MRcAiBa]가 0개라면 불씨 지피기를 사용함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857704].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAiBa]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember
   EN: When using Ardor Blossom Star, if the Abnormality has 0 [MRcAiBa], use Stoke the Flames.
   PL: Jeśli przy użyciu Gwiazdy Płomiennego Kwiatu Anomalia nie ma efektu [MRcAiBa], używa Podsycania ognia.
909. [[refraction3] Pasywka wroga [858501] — nazwa] 경멸과 시선
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858501].name
   limit: do 40 znaków
   EN: Contempt and Gaze
   PL: Pogarda i Spojrzenie
910. [[refraction3] Pasywka wroga [858501] — opis] 대상에게 손 부위 피격당 [MRcAmBc]을 1 부여. (턴 당 최대 3회)\n[MRcAmBa]이 있다면, [MRcAmBc] 얻을 수 없음.\n[MRcAmBa]이 있는 손아귀가 파괴되면, 다음 턴에 환상체 모든 부위에 [Vulnerable] 3 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858501].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [MRcAmBc], [MRcAmBa], [Vulnerable]
   znaczenie tagów: [MRcAmBc] = 시선 / Gaze; [MRcAmBa] = 경멸 / Contempt; [Vulnerable] = 취약 / Fragile
   EN: Inflict 1 [MRcAmBc] against the target every time the 'Hands' Part is hit. (3 times per turn)\nUnits with [MRcAmBa] cannot gain [MRcAmBc].\nWhen 'Grasp' unit with [MRcAmBa] is broken, all Abnormality Parts gain 3 [Vulnerable] next turn.
   PL: Za każde przyjęcie ciosu przez część Dłoń nakłada na cel: [MRcAmBc] 1. (maks. 3 razy na turę)\nJeśli cel ma efekt [MRcAmBa], nie może zyskać efektu [MRcAmBc].\nPo zniszczeniu Uchwytu z efektem [MRcAmBa] w następnej turze wszystkie części Anomalii zyskują: [Vulnerable] 3.
911. [[refraction3] Pasywka wroga [858502] — nazwa] 전부를 보는 시선
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858502].name
   limit: do 40 znaków
   EN: All-beholding Gaze
   PL: Spojrzenie Widzące Wszystko
912. [[refraction3] Pasywka wroga [858502] — opis] 현재 본체 체력이 최대 체력의 30%이하가 되면, 모든 인격의 [MRcAmBa], [MRcAmBc]을 제거하고 모든 인격에게 [MRcAmBd]를 부여함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858502].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [MRcAmBa], [MRcAmBc], [MRcAmBd]
   znaczenie tagów: [MRcAmBa] = 경멸 / Contempt; [MRcAmBc] = 시선 / Gaze; [MRcAmBd] = 전부를 보는 시선 / All-beholding Gaze
   EN: When the Core HP drops below 30% of Max HP, remove [MRcAmBa] and [MRcAmBc] from all Identities; then, inflict [MRcAmBd] against all Identities.
   PL: Gdy obecne HP Korpusu spadnie do 30% maks. HP lub mniej, usuwa wszystkim Tożsamościom [MRcAmBa], [MRcAmBc] i nakłada na wszystkie Tożsamości: [MRcAmBd].
913. [[refraction3] Pasywka wroga [858503] — nazwa] 손아귀 분쇄
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858503].name
   limit: do 40 znaków
   EN: Crushing Grasp
   PL: Miażdżący Uścisk
914. [[refraction3] Pasywka wroga [858503] — opis] 특정 턴마다, [MRcAmBbDisplay]를 가지고 있는 인격이 없다면, 분쇄를 사용함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858503].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAmBbDisplay]
   znaczenie tagów: [MRcAmBbDisplay] = 손아귀 / Grasp
   EN: On certain turns, if none of the enemies have [MRcAmBbDisplay], use Crush.
   PL: Co określoną liczbę tur, jeśli żadna Tożsamość nie ma efektu [MRcAmBbDisplay], używa umiejętności Zmiażdżenie.
915. [[refraction3] Pasywka wroga [858504] — nazwa] 덧붙여진 경멸
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858504].name
   limit: do 40 znaków
   EN: Compounded Contempt
   PL: Spotęgowana Pogarda
916. [[refraction3] Pasywka wroga [858504] — opis] 턴 종료 시 [Combustion], [Laceration], [Vibration], [Burst], [Sinking]이 10 이상 부여되어있으면, 다음 턴에 부여된 수치 10 당 각 상태이상마다 [CrimsonTakeDamageUp], [ScarletTakeDamageUp], [AmberTakeDamageUp], [ShamrockTakeDamageUp], [AzureTakeDamageUp] 1을 얻음. (최대 3)
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858504].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [CrimsonTakeDamageUp], [ScarletTakeDamageUp], [AmberTakeDamageUp], [ShamrockTakeDamageUp], [AzureTakeDamageUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility …
   EN: Turn End: Gain 1 [CrimsonTakeDamageUp], [ScarletTakeDamageUp], [AmberTakeDamageUp], [ShamrockTakeDamageUp], or [AzureTakeDamageUp] (Max 3) for every 10 Potency of [Combustion], [Laceration], [Vibration], [Burst], or [Sinking] on self, respectively.
   PL: Jeśli na koniec tury nałożone efekty [Combustion], [Laceration], [Vibration], [Burst], [Sinking] wynoszą co najmniej 10, za każde 10 punktów każdego z nich zyskuje na następną turę odpowiednio: [CrimsonTakeDamageUp], [ScarletTakeDamageUp], [AmberTakeDamageUp], [ShamrockTakeDamageUp], [AzureTakeDamageUp] 1. (maks. 3)
917. [[refraction3] Pasywka wroga [858505] — nazwa] 꿰뚫린 시선
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858505].name
   limit: do 40 znaków
   EN: Penetrated Gaze
   PL: Przeszyte Spojrzenie
918. [[refraction3] Pasywka wroga [858505] — opis] 크리티컬 적중으로 피격 시 스킬당 1회 [IndigoTakeDamageUp] 1을 얻음 (최대 3)\n[Charge] 횟수를 8 이상 소모한 스킬에 피격 시 스킬당 1회 [VioletTakeDamageUp] 1을 얻음. (최대 3)
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858505].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [IndigoTakeDamageUp], [Charge], [VioletTakeDamageUp]
   znaczenie tagów: [IndigoTakeDamageUp] = 오만 취약 / Pride Fragility; [Charge] = 충전 / Charge; [VioletTakeDamageUp] = 질투 취약 / Envy Fragility
   EN: When hit with a Critical Hit, gain 1 [IndigoTakeDamageUp] once per Skill (Max 3)\nWhen hit with a Skill that consumed 8+ [Charge] Count, gain 1 [VioletTakeDamageUp] once per Skill. (Max 3)
   PL: Po trafieniu krytycznym w siebie zyskuje: [IndigoTakeDamageUp] 1 (1 raz na umiejętność, maks. 3)\nPo ciosie umiejętnością, która zużyła co najmniej 8 licznika [Charge], zyskuje: [VioletTakeDamageUp] 1 (1 raz na umiejętność). (maks. 3)
919. [[refraction3] Pasywka wroga [860401] — nazwa] 손아귀
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=860401].name
   (powtórzenie elementu 780 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [[refraction3] Pasywka wroga [860401] — opis] 턴 종료 시, [MRcAmBbDisplay] 수치가 2이하라면 대상의 최대 체력 절반만큼 피해를 줌. 경멸의 나선 모든 부위를 피해만큼 회복시킴.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=860401].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [MRcAmBbDisplay]
   znaczenie tagów: [MRcAmBbDisplay] = 손아귀 / Grasp
   EN: Turn End: at 2 or fewer [MRcAmBbDisplay] Stack, deal damage equal to half of the target's Max HP. Then, all Parts of Spiral of <noparse>Contempt</noparse> heals the same amount of HP as the damage dealt by this effect.
   PL: Jeśli na koniec tury [MRcAmBbDisplay] wynosi 2 lub mniej, zadaje celowi obrażenia równe połowie jego maks. HP. Wszystkie części Spirali Pogardy odzyskują HP równe zadanym obrażeniom.
921. [[refraction3] Pasywka wroga [860402] — nazwa] 구출
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=860402].name
   limit: do 40 znaków
   EN: Rescue
   PL: Ratunek
922. [[refraction3] Pasywka wroga [860402] — opis] 경멸을 가지고 있는 상태로 손아귀가 되었다면, 인격에 의해 손아귀가 파괴될 때, 턴 종료 시 모든 인격의 경멸 없앰.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=860402].desc
   limit: do 180 znaków
   EN: Turn End: If this unit had <noparse>Contempt</noparse> when getting Grasped, remove <noparse>Contempt</noparse> from all Identities when the Grasp is broken by an Identity.
   PL: Jeśli Uchwyt powstał z celu mającego Pogardę, to po zniszczeniu Uchwytu przez Tożsamość na koniec tury usuwa Pogardę wszystkim Tożsamościom.
923. [[refraction3] Pasywka wroga [857301] — nazwa] 노출된 진주
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857301].name
   limit: do 40 znaków
   EN: Exposed Pearl
   PL: Odsłonięta Perła
924. [[refraction3] Pasywka wroga [857301] — opis] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 부위가 흐트러짐 상태일 때, 진주 부위의 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857301].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: If at 0 Green Slime, become Staggered. When the Pearl Part is Staggered, Pearl Part loses all Affinity Resistances by 0.5.\nGain 10 Green Slime when recovering from Stagger.
   PL: Jeśli na początku tury Zielony Śluz na sobie wynosi 0, zostaje przełamana. Gdy część Perła jest przełamana, jej odporności na typy maleją o 0,5.\nPo wyjściu z przełamania zyskuje: Zielony Śluz 10.
925. [[refraction3] Pasywka wroga [857302] — nazwa] 모여드는 점액
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857302].name
   limit: do 40 znaków
   EN: Gathering Slime
   PL: Gromadzący się Śluz
926. [[refraction3] Pasywka wroga [857302] — opis] 잠식 액체를 사용하는 턴에 속도가 3이 됨.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857302].desc
   limit: do 120 znaków
   EN: Fix this Part's speed to 3 for a turn when using Devouring Fluid.
   PL: W turze, w której używa pochłaniającego płynu, ma szybkość 3.
927. [[refraction3] Pasywka wroga [857401] — nazwa] 오염시키는 점액
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857401].name
   limit: do 40 znaków
   EN: Contaminating Slime
   PL: Skażający Śluz
928. [[refraction3] Pasywka wroga [857401] — opis] 턴 종료시, 모든 적에게 (4 + 살아있는 녹색 점액)만큼 독 부여.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857401].desc
   limit: do 120 znaków
   EN: Turn End: Apply (4 + Surviving Green Slime) Poison to all enemies.
   PL: Na koniec tury nakłada na wszystkich wrogów: Trucizna (4 + żywe Zielone Śluzy).
929. [[refraction3] Pasywka wroga [857501] — nazwa] 수중 호흡
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857501].name
   limit: do 40 znaków
   EN: Underwater Breathing
   PL: Oddychanie pod Wodą
930. [[refraction3] Pasywka wroga [857501] — opis] 2턴부터 매 턴마다 형광등 부위가 파괴 상태가 아니라면, 이번 턴에 호흡 10을 얻음. 호흡 횟수 3 증가.\n2턴부터 매 턴마다 형광등 부위가 파괴 상태라면, 이번 턴에 마비 1. 피해량 감소 1 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857501].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Starting from turn 2, gain 10 Poise this turn if the Fluorescence Part isn't broken. Gain +3 Poise Count.\nStarting from turn 2, gain 1 Paralyze and 1 Damage Down this turn if the Fluorescence Part is broken.
   PL: Od 2. tury, co turę, jeśli część Jarzeniówka nie jest zniszczona, zyskuje w tej turze Oddech 10. Licznik Oddechu +3.\nOd 2. tury, co turę, jeśli część Jarzeniówka jest zniszczona, w tej turze zyskuje: Paraliż 1, Spadek Obrażeń 1.
931. [[refraction3] Pasywka wroga [858601] — nazwa] 연결된 고통
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858601].name
   limit: do 40 znaków
   EN: Connected Hurt
   PL: Połączony Ból
932. [[refraction3] Pasywka wroga [858601] — opis] 사망한다면, 연결된 인어들에게 체력 10의 피해를 주고 다음 턴에 공격 위력 증가 2를 부여.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858601].desc
   limit: do 120 znaków
   EN: Upon death, deal 10 damage to connected Mermaids. Then, apply 2 Damage Up next turn.
   PL: Po śmierci zadaje połączonym syrenom 10 pkt obrażeń HP i nakłada na następną turę Wzrost Mocy Ataku 2.

## [refraction4] Wróg / część: Enemies_Refraction4
- plik gry: `Enemies_Refraction4.json`

933. [[refraction4] Wróg / część [8605] — nazwa] 굴절된 어느 날의 초상
   źródło: Enemies_Refraction4.json :: dataList[id=8605].name
   limit: do 50 znaków
   EN: Refracted Portrait of a Certain Day
   PL: Załamany Portret Pewnego Dnia
934. [[refraction4] Wróg / część [8605] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8605].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [[refraction4] Wróg / część [8606] — nazwa] 굴절된 초상화
   źródło: Enemies_Refraction4.json :: dataList[id=8606].name
   limit: do 40 znaków
   EN: Refracted Portrait
   PL: Załamany Portret
936. [[refraction4] Wróg / część [8606] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8606].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [[refraction4] Wróg / część [8607] — nazwa] 굴절된 초상화
   źródło: Enemies_Refraction4.json :: dataList[id=8607].name
   (powtórzenie elementu 935 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [[refraction4] Wróg / część [8607] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8607].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
939. [[refraction4] Wróg / część [8608] — nazwa] 굴절된 꿈꾸는 전기양
   źródło: Enemies_Refraction4.json :: dataList[id=8608].name
   limit: do 50 znaków
   EN: Refracted Dreaming Electric Sheep
   PL: Załamana Śniąca Elektryczna Owca
940. [[refraction4] Wróg / część [8608] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8608].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [[refraction4] Wróg / część [8628] — nazwa] 굴절된 발전기
   źródło: Enemies_Refraction4.json :: dataList[id=8628].name
   limit: do 40 znaków
   EN: Refracted Generator
   PL: Załamany Generator
942. [[refraction4] Wróg / część [8628] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8628].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [[refraction4] Wróg / część [8624] — nazwa] 굴절된 심취한 약지 연구원?
   źródło: Enemies_Refraction4.json :: dataList[id=8624].name
   limit: do 60 znaków
   EN: Refracted Enamored Researcher of the Ring?
   PL: Załamany Zauroczony badacz Serdecznego Palca?
944. [[refraction4] Wróg / część [8625] — nazwa] 굴절된 광적인 약지 연구원?
   źródło: Enemies_Refraction4.json :: dataList[id=8625].name
   limit: do 60 znaków
   EN: Refracted Mad Researcher of the Ring?
   PL: Załamany Opętany badacz Serdecznego Palca?
945. [[refraction4] Wróg / część [8626] — nazwa] 굴절된 점묘파 약지 연구원?
   źródło: Enemies_Refraction4.json :: dataList[id=8626].name
   limit: do 70 znaków
   EN: Refracted Pointillist Researcher of the Ring?
   PL: Załamany Pointylista Serdecznego Palca?
946. [[refraction4] Wróg / część [8627] — nazwa] 굴절된 넬리
   źródło: Enemies_Refraction4.json :: dataList[id=8627].name
   limit: do 40 znaków
   EN: Refracted Nelly
   PL: Załamana Nelly
947. [[refraction4] Wróg / część [8618] — nazwa] 굴절된 빼앗겨 울부짖는 힌들리
   źródło: Enemies_Refraction4.json :: dataList[id=8618].name
   limit: do 60 znaków
   EN: Refracted Hindley, The Reaved Lamenter
   PL: Załamany Hindley, Lamentujący Ograbiony
948. [[refraction4] Wróg / część [8611] — nazwa] 굴절된 날렵한 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8611].name
   limit: do 50 znaków
   EN: Refracted Swift Edgar Family Butler
   PL: Załamany Zwinny Butler Rodu Edgarów
949. [[refraction4] Wróg / część [8612] — nazwa] 굴절된 재빠른 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8612].name
   limit: do 50 znaków
   EN: Refracted Fast Edgar Family Butler
   PL: Załamany Szybki Butler Rodu Edgarów
950. [[refraction4] Wróg / część [8613] — nazwa] 굴절된 노련한 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8613].name
   limit: do 60 znaków
   EN: Refracted Veteran Edgar Family Butler
   PL: Załamany Wprawny Butler Rodu Edgarów
951. [[refraction4] Wróg / część [8614] — nazwa] 굴절된 교묘한 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8614].name
   limit: do 50 znaków
   EN: Refracted Shifty Edgar Family Butler
   PL: Załamany Przebiegły Butler Rodu Edgarów
952. [[refraction4] Wróg / część [8615] — nazwa] 굴절된 숙달된 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8615].name
   limit: do 60 znaków
   EN: Refracted Trained Edgar Family Butler
   PL: Załamany Wyszkolony Butler Rodu Edgarów
953. [[refraction4] Wróg / część [8616] — nazwa] 굴절된 노련한 에드가 가문 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8616].name
   (powtórzenie elementu 950 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [[refraction4] Wróg / część [8609] — nazwa] 굴절된 험악한 워더링하이츠 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8609].name
   limit: do 60 znaków
   EN: Refracted Hostile Wuthering Heights Butler
   PL: Załamany Wrogi Butler z Wuthering Heights
955. [[refraction4] Wróg / część [8610] — nazwa] 굴절된 단련한 워더링하이츠 버틀러
   źródło: Enemies_Refraction4.json :: dataList[id=8610].name
   limit: do 60 znaków
   EN: Refracted Trained Wuthering Heights Butler
   PL: Załamany Zahartowany Butler z Wuthering Heights
956. [[refraction4] Wróg / część [8617] — nazwa] 굴절된 조세핀
   źródło: Enemies_Refraction4.json :: dataList[id=8617].name
   limit: do 40 znaków
   EN: Refracted Josephine
   PL: Załamana Josephine
957. [[refraction4] Wróg / część [8629] — nazwa] 굴절된 묶인 왕
   źródło: Enemies_Refraction4.json :: dataList[id=8629].name
   limit: do 40 znaków
   EN: The Refracted King in Binds
   PL: Załamany Spętany Król
958. [[refraction4] Wróg / część [8619] — nazwa] 굴절된 결연한 흑운회 조직원
   źródło: Enemies_Refraction4.json :: dataList[id=8619].name
   limit: do 60 znaków
   EN: Refracted Determined Kurokumo Henchman
   PL: Załamany zdeterminowany członek Klanu Kurokumo
959. [[refraction4] Wróg / część [8620] — nazwa] 굴절된 긴장한 흑운회 조직원
   źródło: Enemies_Refraction4.json :: dataList[id=8620].name
   limit: do 50 znaków
   EN: Refracted Tense Kurokumo Henchman
   PL: Załamany spięty członek Klanu Kurokumo
960. [[refraction4] Wróg / część [8621] — nazwa] 굴절된 능숙한 흑운회 조직원
   źródło: Enemies_Refraction4.json :: dataList[id=8621].name
   limit: do 50 znaków
   EN: Refracted Adept Kurokumo Henchwoman
   PL: Załamana wprawna członkini Klanu Kurokumo
961. [[refraction4] Wróg / część [8622] — nazwa] 굴절된 나른한 흑운회 조직원
   źródło: Enemies_Refraction4.json :: dataList[id=8622].name
   limit: do 50 znaków
   EN: Refracted Tired Kurokumo Henchwoman
   PL: Załamana znużona członkini Klanu Kurokumo
962. [[refraction4] Wróg / część [8623] — nazwa] 굴절된 흑운회 부조장 쥰
   źródło: Enemies_Refraction4.json :: dataList[id=8623].name
   limit: do 50 znaków
   EN: Refracted Kurokumo Clan Captain Jun
   PL: Załamany Wicedowódca Klanu Kurokumo Jun
963. [[refraction4] Wróg / część [8280] — nazwa] 굴절된 질투 죄종
   źródło: Enemies_Refraction4.json :: dataList[id=8280].name
   limit: do 50 znaków
   EN: Refracted Peccatulum Invidiae
   PL: Załamane Peccatulum Invidiae
964. [[refraction4] Wróg / część [8280] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8280].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [[refraction4] Wróg / część [8292] — nazwa] 굴절된 질투 죄종?
   źródło: Enemies_Refraction4.json :: dataList[id=8292].name
   limit: do 50 znaków
   EN: Refracted Peccatulum Invidiae?
   PL: Załamane Peccatulum Invidiae?
966. [[refraction4] Wróg / część [8292] — opis] 본체
   źródło: Enemies_Refraction4.json :: dataList[id=8292].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction4] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction4
- grupa rozdziału/trybu: `refraction4` · plik: `Skills_Abnormality_Refraction4.json`

967. [Umiejętność wroga [860501] (ulepszenie 1) — nazwa] 이곳에서 나가세요
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860501].levelList[level=1].name
   limit: do 40 znaków
   EN: Leave This Place
   PL: Proszę Opuścić to Miejsce
968. [Umiejętność wroga [860501] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking]이 4 이상이면, 합 위력 +1
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target has 4+ [Sinking], Clash Power +1
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 4: siła starcia +1
969. [Umiejętność wroga [860501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [860502] (ulepszenie 1) — nazwa] 그런 표정은 짓지 마시죠
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860502].levelList[level=1].name
   limit: do 40 znaków
   EN: Don't Make That Face
   PL: Proszę nie Robić Takiej Miny
971. [Umiejętność wroga [860502] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 횟수가 3 이상이면, 합 위력 +1
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target has 3+ [Sinking] Count, Clash Power +1
   PL: [WhenUse] Jeśli [Sinking] celu ma licznik co najmniej 3: siła starcia +1
972. [Umiejętność wroga [860502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [Umiejętność wroga [860502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Umiejętność wroga [860503] (ulepszenie 1) — nazwa] 당신은 누군가요?
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].name
   limit: do 40 znaków
   EN: Who Might You Be?
   PL: Kim pan jest?
975. [Umiejętność wroga [860503] (ulepszenie 1) — opis] [UninvitedGuest] 대상 우선 공격\n대상이 [UninvitedGuest]을 가지고 있을 경우, 이 스킬에서 부여하는 [Sinking], [Sinking] 횟수 +1
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [UninvitedGuest], [Sinking]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper; [Sinking] = 침잠 / Sinking
   EN: Prioritizes [UninvitedGuest]\nIf target has [UninvitedGuest], inflict +1 more [Sinking] Potency and Count with this Skill
   PL: Atakuje najpierw cel z efektem [UninvitedGuest]\nJeśli cel ma efekt [UninvitedGuest]: [Sinking] nakładane tą umiejętnością ma moc i licznik +1
976. [Umiejętność wroga [860503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Umiejętność wroga [860503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Umiejętność wroga [860503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Umiejętność wroga [860503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Umiejętność wroga [860503] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상에게 [UninvitedGuest]이 있다면, 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860503].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [UninvitedGuest], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [UninvitedGuest] = 불청객 / Interloper; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If target has [UninvitedGuest], Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Jeśli cel ma efekt [UninvitedGuest], nakłada na następną turę: [Paralysis] 2
981. [Umiejętność wroga [860504] (ulepszenie 1) — nazwa] 불청객인가요?
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper, Are You?
   PL: Nieproszony gość?
982. [Umiejętność wroga [860504] (ulepszenie 1) — opis] [UninvitedGuest] 대상 우선 공격\n대상이 [UninvitedGuest]을 가지고 있을 경우, 이 스킬에서 부여하는 [Sinking], [Sinking] 횟수 +1
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].desc
   (powtórzenie elementu 975 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Umiejętność wroga [860504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Umiejętność wroga [860504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Sinking]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttackHead] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttackHead] Nakłada: [Sinking] (licznik +2)
985. [Umiejętność wroga [860504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Umiejętność wroga [860504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [UninvitedGuest]이 있다면, 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Umiejętność wroga [860504] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860504].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 984 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
988. [Umiejętność wroga [860505] (ulepszenie 1) — nazwa] 불청객은 나가세요
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860505].levelList[level=1].name
   limit: do 40 znaków
   EN: Leave, Interloper
   PL: Nieproszony Gość Niech Wyjdzie
989. [Umiejętność wroga [860505] (ulepszenie 1) — opis] [UninvitedGuest] 대상 우선 공격\n[UninvitedGuest]을 가진 적만큼 가중치 증가\n[WhenUse] [UninvitedGuest]을 가진 적만큼 합 위력이 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860505].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [UninvitedGuest], [WhenUse]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper; [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes [UninvitedGuest]\nGain Atk Weight equal to number of enemies with [UninvitedGuest]\n[WhenUse] Gain Clash Power equal to the number of enemies with [UninvitedGuest]
   PL: Atakuje najpierw cel z efektem [UninvitedGuest]\nWaga ataku rośnie o liczbę wrogów z efektem [UninvitedGuest]\n[WhenUse] Siła starcia rośnie o liczbę wrogów z efektem [UninvitedGuest]
990. [Umiejętność wroga [860505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [860505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
992. [Umiejętność wroga [860505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [SinkingSurge]
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SinkingSurge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingSurge] = 침잠쇄도 / Sinking Deluge
   EN: [OnSucceedAttack] Cause [SinkingSurge]
   PL: [OnSucceedAttack] Wywołuje: [SinkingSurge]
993. [Umiejętność wroga [860506] (ulepszenie 1) — nazwa] 나의 주인님
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860506].levelList[level=1].name
   limit: do 40 znaków
   EN: My Master
   PL: Mój Pan
994. [Umiejętność wroga [860506] (ulepszenie 1) — opis] [DefeatDuel] 연결된 초상화의 모습을 보여줌
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Reveals the Portrait attached to this Skill Slot
   PL: [DefeatDuel] Ukazuje postać z połączonego portretu
995. [Umiejętność wroga [860506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
996. [Umiejętność wroga [860507] (ulepszenie 1) — nazwa] 슬픈 주인님
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860507].levelList[level=1].name
   limit: do 40 znaków
   EN: My Tragic Master
   PL: Mój Smutny Pan
997. [Umiejętność wroga [860507] (ulepszenie 1) — opis] [DefeatDuel] 연결된 초상화의 모습을 보여줌
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860507].levelList[level=1].desc
   (powtórzenie elementu 994 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Umiejętność wroga [860507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [860601] (ulepszenie 1) — nazwa] 주인님...?
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860601].levelList[level=1].name
   limit: do 40 znaków
   EN: Master...?
   PL: Panie…?
1000. [Umiejętność wroga [860701] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860701].levelList[level=1].name
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [Umiejętność wroga [860801] (ulepszenie 1) — nazwa] 뿔 들이박기
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860801].levelList[level=1].name
   limit: do 40 znaków
   EN: Horned Charge
   PL: Pchnięcie Rogiem
1002. [Umiejętność wroga [860801] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860801].levelList[level=1].desc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Umiejętność wroga [860801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 2
1004. [Umiejętność wroga [860802] (ulepszenie 1) — nazwa] 양뿔 들이박기
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860802].levelList[level=1].name
   limit: do 40 znaków
   EN: Ram Charge
   PL: Pchnięcie Baranimi Rogami
1005. [Umiejętność wroga [860802] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860802].levelList[level=1].desc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Umiejętność wroga [860802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 1 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 1
1007. [Umiejętność wroga [860802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Umiejętność wroga [860803] (ulepszenie 1) — nazwa] 양울음
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860803].levelList[level=1].name
   limit: do 40 znaków
   EN: Lamb's Cry
   PL: Owcze Beczenie
1009. [Umiejętność wroga [860803] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +2)
1010. [Umiejętność wroga [860803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
1011. [Umiejętność wroga [860804] (ulepszenie 1) — nazwa] 번개 조작
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860804].levelList[level=1].name
   limit: do 40 znaków
   EN: Lightning Manipulation
   PL: Sterowanie Piorunem
1012. [Umiejętność wroga [860804] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860804].levelList[level=1].desc
   (powtórzenie elementu 1009 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [860804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
1014. [Umiejętność wroga [860804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [860805] (ulepszenie 1) — nazwa] 전기울음
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860805].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Screaming
   PL: Elektryczny Wrzask
1016. [Umiejętność wroga [860805] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 4당 가중치 +1 (최대 5)\n[WhenUse] 자신의 [Charge] 횟수 5당 합 위력 +3 (최대 4)\n[WhenUse] 자신의 [Charge] 횟수 6당 [VioletDamageUp] 1 얻음 (최대 3)\n[EndBattle] 모든 [Charge] 횟수 소모. [ConnectedPlug] 제거
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860805].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [VioletDamageUp], [EndBattle], [ConnectedPlug]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up; [EndBattle] = [턴 종료 시] / [Turn End]; [ConnectedPlug] = 연결된 플러그 / Plugged In
   EN: [WhenUse] Atk Weight +1 for every 4 [Charge] Count on self (max 5)\n[WhenUse] Clash Power +3 for every 5 [Charge] Count on self (max 4)\n[WhenUse] Gain 1 [VioletDamageUp] for every 6 [Charge] Count on self (max 3)\n[EndBattle] All [Charge] Count on self expires. Loses [ConnectedPlug]
   PL: [WhenUse] Waga ataku +1 za każde 4 punkty licznika [Charge] na sobie (maks. 5)\n[WhenUse] Siła starcia +3 za każde 5 punktów licznika [Charge] na sobie (maks. 4)\n[WhenUse] Zyskuje: [VioletDamageUp] 1 za każde 6 punktów licznika [Charge] na sobie (maks. 3)\n[EndBattle] Zużywa cały licznik [Charge]. Usuwa efekt [ConnectedPlug]
1017. [Umiejętność wroga [860805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 4 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 4 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 4
1018. [Umiejętność wroga [860805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 4 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 4 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 4
1019. [Umiejętność wroga [860805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Umiejętność wroga [860806] (ulepszenie 1) — nazwa] 전기울음
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860806].levelList[level=1].name
   (powtórzenie elementu 1015 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [860806] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] [Protection] 10 얻음\n[WhenUse] 자신의 [Charge] 횟수 4당 가중치 +1 (최대 5)\n[WhenUse] 자신의 [Charge] 횟수 5당 합 위력 +3 (최대 4)\n[WhenUse] 자신의 [Charge] 횟수 6당 [VioletDamageUp] 1 얻음 (최대 3)
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860806].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Protection], [Charge], [VioletDamageUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Charge] = 충전 / Charge; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: [CantDuel]\n[WhenUse] Gain 10 [Protection]\n[WhenUse] Atk Weight +1 for every 4 [Charge] Count on self (max 5)\n[WhenUse] Clash Power +3 for every 5 [Charge] Count on self (max 4)\n[WhenUse] Gain 1 [VioletDamageUp] for every 6 [Charge] Count on self (max 3)
   PL: [CantDuel]\n[WhenUse] Zyskuje: [Protection] 10\n[WhenUse] Waga ataku +1 za każde 4 punkty licznika [Charge] na sobie (maks. 5)\n[WhenUse] Siła starcia +3 za każde 5 punktów licznika [Charge] na sobie (maks. 4)\n[WhenUse] Zyskuje: [VioletDamageUp] 1 za każde 6 punktów licznika [Charge] na sobie (maks. 3)
1022. [Umiejętność wroga [860807] (ulepszenie 1) — nazwa] 접지 거부
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860807].levelList[level=1].name
   limit: do 40 znaków
   EN: Grounding Refusal
   PL: Odmowa Uziemienia
1023. [Umiejętność wroga [860807] (ulepszenie 1) — opis] [AntiSheepGround]가 있는 인격 우선 공격\n[ConnectedPlug]당 합 위력 +1\n[StartBattle] (3 - [ConnectedPlug] 수) * 2만큼 [Protection]를 얻음\n[WhenUse] 자신의 [Charge] 횟수 1 증가\n[DefeatDuel] 대상에게 [AntiSheepGround]가 있다면, [ConnectedPlug] 1 얻음
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860807].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [AntiSheepGround], [ConnectedPlug], [StartBattle], [Protection], [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [AntiSheepGround] = 대양전 접지 플러그 / Anti-Ovine Grounding Plug; [ConnectedPlug] = 연결된 플러그 / Plugged In; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [AntiSheepGround]\nClash Power +1 for every [ConnectedPlug]\n[StartBattle] Gain 2(3 - [ConnectedPlug]) [Protection]\n[WhenUse] Gain +1 [Charge] Count\n[DefeatDuel] If target has [AntiSheepGround], gain 1 [ConnectedPlug]
   PL: Atakuje najpierw Tożsamość z efektem [AntiSheepGround]\nSiła starcia +1 za każdy punkt efektu [ConnectedPlug]\n[StartBattle] Zyskuje: [Protection] w ilości (3 - [ConnectedPlug]) * 2\n[WhenUse] Zyskuje: [Charge] (licznik +1)\n[DefeatDuel] Jeśli cel ma efekt [AntiSheepGround], zyskuje: [ConnectedPlug] 1
1024. [Umiejętność wroga [860807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1010 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Umiejętność wroga [860807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [862801] (ulepszenie 1) — nazwa] 과충전 방출
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862801].levelList[level=1].name
   limit: do 40 znaków
   EN: Overcharge Release
   PL: Uwolnienie Przeładowania
1027. [Umiejętność wroga [862801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Umiejętność wroga [862901] (ulepszenie 1) — nazwa] 휘감는 체념
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862901].levelList[level=1].name
   limit: do 40 znaków
   EN: Enveloping Resignation
   PL: Oplatająca Rezygnacja
1029. [Umiejętność wroga [862901] (ulepszenie 1) — opis] 대상의 [Sinking]이 6 이상이면 코인 위력 +1\n[WinDuel] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WinDuel]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If target has 6+ [Sinking], Coin Power +1\n[WinDuel] Inflict +3 [Sinking] Count
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1\n[WinDuel] Nakłada: [Sinking] (licznik +3)
1030. [Umiejętność wroga [862901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
1031. [Umiejętność wroga [862901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Umiejętność wroga [862902] (ulepszenie 1) — nazwa] 옥죄는 절망
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862902].levelList[level=1].name
   limit: do 40 znaków
   EN: Strangling Despair
   PL: Dławiąca Rozpacz
1033. [Umiejętność wroga [862902] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 코인 위력+1 (최대 2)\n[WinDuel] [Sinking] 횟수 3 증가\n[DefeatDuel] [Sinking] 횟수 1 감소
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862902].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WinDuel], [DefeatDuel]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[WinDuel] Inflict +3 [Sinking] Count\n[DefeatDuel] Reduce [Sinking] Count by 1
   PL: Moc monety +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[WinDuel] Nakłada: [Sinking] (licznik +3)\n[DefeatDuel] [Sinking]: licznik -1
1034. [Umiejętność wroga [862902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [862902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Umiejętność wroga [862902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [862903] (ulepszenie 1) — nazwa] 사슬 끊기
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].name
   limit: do 40 znaków
   EN: Chainbreaker
   PL: Zerwanie Łańcuchów
1038. [Umiejętność wroga [862903] (ulepszenie 1) — opis] 대상에게 [Binding]이 있으면 합 위력 +1\n [WinDuel] [Sinking] 횟수 4 증가\n[DefeatDuel] [Sinking] 위력 2 감소
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [WinDuel], [Sinking], [DefeatDuel]
   znaczenie tagów: [Binding] = 속박 / Bind; [WinDuel] = [합 승리시] / [Clash Win]; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [Binding], Clash Power +1\n[WinDuel] Inflict +4 [Sinking] Count\n[DefeatDuel] Reduce [Sinking] Potency by 2
   PL: Jeśli cel ma efekt [Binding]: siła starcia +1\n [WinDuel] Nakłada: [Sinking] (licznik +4)\n[DefeatDuel] [Sinking]: moc -2
1039. [Umiejętność wroga [862903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [862903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Umiejętność wroga [862903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [862903] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862903].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Umiejętność wroga [862904] (ulepszenie 1) — nazwa] 구속의 사슬
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862904].levelList[level=1].name
   limit: do 40 znaków
   EN: Chains of Binding
   PL: Łańcuchy Więzów
1044. [Umiejętność wroga [862904] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 코인 위력 +1(최대 2)\n[DefeatDuel] [Sinking] 횟수 2 감소\n[DefeatDuel] [BandageOfTheBoundKing] 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862904].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [DefeatDuel], [BandageOfTheBoundKing]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]; [BandageOfTheBoundKing] = 묶인 왕의 붕대 / Bandages of the King in Binds
   EN: Coin Power + for every 6 [Sinking] on target (max 2)\n[DefeatDuel] Reduce [Sinking] Count by 2\n[DefeatDuel] Apply [BandageOfTheBoundKing]
   PL: Moc monety +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[DefeatDuel] [Sinking]: licznik -2\n[DefeatDuel] Nakłada: [BandageOfTheBoundKing]
1045. [Umiejętność wroga [862904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여\n[OnSucceedAttack] 대상의 [Sinking] 만큼 [Vibration] 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Binding], [Sinking], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn\n[OnSucceedAttack] Inflict [Vibration] equal to [Sinking] on target
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3\n[OnSucceedAttack] Nakłada: [Vibration] o wartości równej efektowi [Sinking] celu
1046. [Umiejętność wroga [862904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]
1047. [Umiejętność wroga [862905] (ulepszenie 1) — nazwa] 가라앉으라
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862905].levelList[level=1].name
   limit: do 40 znaków
   EN: Thou Wilt Sink
   PL: Utoniesz
1048. [Umiejętność wroga [862905] (ulepszenie 1) — opis] 대상에게 [Binding]이 있으면 합 위력 +1\n[WinDuel] [Sinking] 횟수 2 증가\n[DefeatDuel] [Sinking] 위력 4 감소
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862905].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [WinDuel], [Sinking], [DefeatDuel]
   znaczenie tagów: [Binding] = 속박 / Bind; [WinDuel] = [합 승리시] / [Clash Win]; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [Binding], Clash Power +1\n[WinDuel] Inflict +2 [Sinking] Count\n[DefeatDuel] Reduce [Sinking] Potency by 4
   PL: Jeśli cel ma efekt [Binding]: siła starcia +1\n[WinDuel] Nakłada: [Sinking] (licznik +2)\n[DefeatDuel] [Sinking]: moc -4
1049. [Umiejętność wroga [862905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SinkingSurge]
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 992 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [862906] (ulepszenie 1) — nazwa] 왕의 앞으로 오라
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862906].levelList[level=1].name
   limit: do 50 znaków
   EN: Present Thyself Before the King
   PL: Stań przed Obliczem Króla
1051. [Umiejętność wroga [862906] (ulepszenie 1) — opis] [CantDuel]\n[StartBattle] 다음 턴에 [Binding] 5, [ComeForwardToTheKing] 1, [Enhancement] 2 얻음.\n[WhenUse] [BandageOfTheBoundKing]가 부여된 대상에게 보호막 300 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862906].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [Binding], [ComeForwardToTheKing], [Enhancement], [WhenUse], [BandageOfTheBoundKing]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [Binding] = 속박 / Bind; [ComeForwardToTheKing] = 알현의 시간 / Moment of Audience; [Enhancement] = 공격 위력 증가 / Attack Power Up; [WhenUse] = [사용시] / [On Use]; [BandageOfTheBoundKing] = 묶인 왕의 붕대 / Bandages of the King in Binds
   EN: [CantDuel]\n[StartBattle] Gain 5 [Binding], 1 [ComeForwardToTheKing], and 2 [Enhancement] next turn.\n[WhenUse] Apply 300 Shield to targets with [BandageOfTheBoundKing]
   PL: [CantDuel]\n[StartBattle] Zyskuje na następną turę: [Binding] 5, [ComeForwardToTheKing] 1, [Enhancement] 2.\n[WhenUse] Cel z efektem [BandageOfTheBoundKing] zyskuje 300 pkt Tarczy
1052. [Umiejętność wroga [862906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 피해를 주었으면, 대상의 [Sinking]만큼 [Vibration] 부여
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this unit dealt damage to the target, inflict [Vibration] equal to [Sinking] on target
   PL: [OnSucceedAttack] Po zadaniu celowi obrażeń nakłada: [Vibration] o wartości równej efektowi [Sinking] celu
1053. [Umiejętność wroga [862906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=862906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1046 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [860602] (ulepszenie 1) — nazwa] 주인님의 초상화
   źródło: Skills_Abnormality_Refraction4.json :: dataList[id=860602].levelList[level=1].name
   limit: do 40 znaków
   EN: Master's Portrait
   PL: Portret Pana

## [refraction4] Pasywka wroga: Passives_Abnormality_Refraction4
- plik gry: `Passives_Abnormality_Refraction4.json`

1055. [[refraction4] Pasywka wroga [860501] — nazwa] 초상화 잔상 목도
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860501].name
   limit: do 40 znaków
   EN: Portrait Afterimage Sighting
   PL: Ujrzenie Powidoku Portretu
1056. [[refraction4] Pasywka wroga [860501] — opis] 주인님의 초상화와 연결된 슬롯일 경우, 초상화의 색상과 같은 색의 파장이 일어남
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860501].desc
   limit: do 210 znaków
   EN: If a Skill Slot is attached to the Master's Portrait, a shockwave in the same color as the aura around the Master's Portrait occurs when the Portrait is revealed
   PL: Jeśli slot jest połączony z Portretem pana, rozchodzi się fala w kolorze portretu
1057. [[refraction4] Pasywka wroga [860502] — nazwa] 불청객 쫓기
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860502].name
   limit: do 40 znaków
   EN: Throwing Out the Interloper
   PL: Wyrzucenie Nieproszonego Gościa
1058. [[refraction4] Pasywka wroga [860502] — opis] 초상화가 있을 때\n- 턴 종료시 초상화가 등장한지 3턴이 지났다면,\n- [UninvitedGuest]이 없는 편성 순서가 가장 빠른 적에게 [UninvitedGuest] 부여\n- 모든 초상화를 불태움. 불태운 가짜 초상화의 2배만큼 모든 적에게 [Sinking] 부여, [Sinking] 횟수 증가. 다음 턴에 [AttackUp], [Protection]를 얻음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860502].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [UninvitedGuest], [Sinking], [AttackUp], [Protection]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper; [Sinking] = 침잠 / Sinking; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Protection] = 보호 / Protection
   EN: When the Portraits are present:\n- Turn End: Once 3 turns have passed since the Portraits have appeared...\n     - Inflict [UninvitedGuest] to the earliest-Deployed enemy without [UninvitedGuest]\n     - Incinerate all Portraits. Inflict double the amount of fake Portraits burned as [Sinking] Potency and Count against all enemies. Gain [AttackUp] and [Protection] next turn
   PL: Gdy jest portret\n- Jeśli na koniec tury od pojawienia się portretu minęły 3 tury,\n- nakłada na pierwszego w kolejności składu wroga bez efektu [UninvitedGuest]: [UninvitedGuest]\n- Pali wszystkie portrety. Nakłada na wszystkich wrogów [Sinking] w ilości dwukrotności spalonych fałszywych portretów (moc i licznik). Zyskuje na następną turę: [AttackUp], [Protection]
1059. [[refraction4] Pasywka wroga [860503] — nazwa] 불청객 사냥
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860503].name
   limit: do 40 znaków
   EN: Interloper Hunt
   PL: Polowanie na Nieproszonych Gości
1060. [[refraction4] Pasywka wroga [860503] — opis] 대상에게 [UninvitedGuest]이 있을 경우, 합 위력 +1, 피해량 +20%
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860503].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UninvitedGuest]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper
   EN: If the target has [UninvitedGuest], Clash Power +1 and deal +20% damage
   PL: Jeśli cel ma efekt [UninvitedGuest]: siła starcia +1, obrażenia +20%
1061. [[refraction4] Pasywka wroga [860507] — nazwa] 아아 주인님…
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860507].name
   limit: do 40 znaków
   EN: Ooh, Dear Master...
   PL: Ach, mój panie…
1062. [[refraction4] Pasywka wroga [860507] — opis] 초상화가 있을 때, 속성 및 공격 유형 내성이 0.5씩 감소 및 [Protection] 8을 얻음.\n적이 주인님의 초상화를 처치했다면, [UninvitedGuest]을 부여, 다음 턴동안 자신의 물리 내성이 0.5 상승하고 취약 5 얻음.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860507].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [UninvitedGuest]
   znaczenie tagów: [Protection] = 보호 / Protection; [UninvitedGuest] = 불청객 / Interloper
   EN: When the Portraits are present, reduce Affinity & Attack Type Resistances by 0.5, and gain 8 [Protection].\nIf the enemies defeated the Master's Portrait, inflict [UninvitedGuest] to the unit that defeated it; then gain 0.5 Phys. Resistances and 5 Fragile for the next turn.
   PL: Gdy jest portret, odporności na typy i rodzaje ataku maleją o 0,5, a on zyskuje: [Protection] 8.\nJeśli wróg pokonał Portret pana, otrzymuje: [UninvitedGuest]; przez następną turę własne odporności fizyczne rosną o 0,5 i zyskuje Podatność 5.
1063. [[refraction4] Pasywka wroga [860505] — nazwa] 당신도 불청객의 식구군요?
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860505].name
   limit: do 50 znaków
   EN: You Must Be the Interloper's Family?
   PL: Pan też z rodziny nieproszonego gościa?
1064. [[refraction4] Pasywka wroga [860505] — opis] [UninvitedGuest]을 소유한 적이 생기면, 자신의 체력이 10% 떨어질 때마다 [UninvitedGuest]이 없는 적에게 [UninvitedGuest] 1 부여 (최대 4명)
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860505].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [UninvitedGuest]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper
   EN: When an enemy has [UninvitedGuest], inflict [UninvitedGuest] against an enemy without [UninvitedGuest] every time this unit loses 10% of its HP (max 4 enemies)
   PL: Gdy pojawi się wróg z efektem [UninvitedGuest], co każde utracone 10% HP tej jednostki wróg bez efektu [UninvitedGuest] otrzymuje: [UninvitedGuest] 1 (maks. 4 wrogów)
1065. [[refraction4] Pasywka wroga [860601] — nazwa] 따라오는 눈길
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860601].name
   limit: do 40 znaków
   EN: Peering Gaze
   PL: Ścigające Spojrzenie
1066. [[refraction4] Pasywka wroga [860601] — opis] 존재하는 동안 모든 적에게 [Sinking] 1 부여, [Sinking] 횟수 1 증가
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860601].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: As long as this unit exists, inflict 1 [Sinking] Potency and Count every turn
   PL: Dopóki istnieje, nakłada na wszystkich wrogów: [Sinking] 1 (licznik +1)
1067. [[refraction4] Pasywka wroga [860602] — nazwa] 불청객
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860602].name
   limit: do 40 znaków
   EN: Interloper
   PL: Nieproszony Gość
1068. [[refraction4] Pasywka wroga [860602] — opis] 자신이 죽을 때, 마지막으로 자신을 공격했던 대상에게 [UninvitedGuest] 부여\n- 4명 이상의 적이 [UninvitedGuest]을 가지고 있다면 부여하지 않음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860602].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [UninvitedGuest]
   znaczenie tagów: [UninvitedGuest] = 불청객 / Interloper
   EN: When this unit is defeated, inflict [UninvitedGuest] against the enemy that attacked this unit last\n- If 4+ enemies have [UninvitedGuest], this effect does not activate
   PL: Po śmierci nakłada na ostatniego atakującego: [UninvitedGuest]\n- Nie nakłada, jeśli [UninvitedGuest] ma już co najmniej 4 wrogów
1069. [[refraction4] Pasywka wroga [860701] — nazwa] 따라오는 눈길
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860701].name
   (powtórzenie elementu 1065 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [[refraction4] Pasywka wroga [860701] — opis] 존재하는 동안 모든 적에게 [Sinking] 1 부여, [Sinking] 횟수 1 증가
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860701].desc
   (powtórzenie elementu 1066 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [[refraction4] Pasywka wroga [860702] — nazwa] 불청객
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860702].name
   (powtórzenie elementu 1067 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1072. [[refraction4] Pasywka wroga [860702] — opis] 자신이 죽을 때, 마지막으로 자신을 공격했던 대상에게 [UninvitedGuest] 부여\n- 4명 이상의 적이 [UninvitedGuest]을 가지고 있다면 부여하지 않음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860702].desc
   (powtórzenie elementu 1068 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [[refraction4] Pasywka wroga [860801] — nazwa] 낯설지 않은 플러그
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860801].name
   limit: do 40 znaków
   EN: A Familiar Connector
   PL: Znajoma Wtyczka
1074. [[refraction4] Pasywka wroga [860801] — opis] [ConnectedPlug]당 속도 최소값 1증가, [Vulnerable] 1, [AttackDmgUp] 1을 얻음\n[ConnectedPlug]가 3이 되어 다음 턴에 흐트러짐 상태가 된다면 [Vulnerable] 4를 얻음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860801].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [ConnectedPlug], [Vulnerable], [AttackDmgUp]
   znaczenie tagów: [ConnectedPlug] = 연결된 플러그 / Plugged In; [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: For every [ConnectedPlug], gain 1 Min. Speed value, 1 [Vulnerable], and 1 [AttackDmgUp]\nWhen this unit is Staggered next turn due to having 3 [ConnectedPlug], gain 4 [Vulnerable]
   PL: Za każdy punkt efektu [ConnectedPlug]: min. szybkość +1 oraz zyskuje: [Vulnerable] 1, [AttackDmgUp] 1\nJeśli [ConnectedPlug] osiągnie 3 i w następnej turze nastąpi przełamanie, zyskuje: [Vulnerable] 4
1075. [[refraction4] Pasywka wroga [860802] — nazwa] 과전류
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860802].name
   limit: do 40 znaków
   EN: Overcurrent
   PL: Przetężenie
1076. [[refraction4] Pasywka wroga [860802] — opis] 턴 종료시 자신의 [Charge] 횟수 10당 다음 턴에 [VioletDamageUp] 1 얻음 (최대 2)
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [VioletDamageUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: Turn End: For every 10 [Charge] Count on self, gain 1 [VioletDamageUp] next turn (max 2)
   PL: Na koniec tury za każde 10 licznika efektu [Charge] na sobie zyskuje na następną turę: [VioletDamageUp] 1 (maks. 2)
1077. [[refraction4] Pasywka wroga [860803] — nazwa] 벗어나고 싶은
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860803].name
   limit: do 40 znaków
   EN: Want to be Free
   PL: Chcę się Uwolnić
1078. [[refraction4] Pasywka wroga [860803] — opis] 전체 체력의 25%만큼 남았을 때, 다음 턴부터 턴이 지날때마다\n- [ParryingResultUp] 1씩 추가로 얻음\n- [AttackDmgUp] 1씩 추가로 얻음\n- [Vulnerable] 1씩 추가로 얻음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860803].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [ParryingResultUp], [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: At 25% HP, starting this turn, gain 1 of the following every turn. The values are cumulative and do not expire.\n- Gain 1 [ParryingResultUp]\n- Gain 1 [AttackDmgUp]\n- Gain 1 [Vulnerable]
   PL: Gdy zostanie 25% całego HP, od następnej tury z każdą turą:\n- Zyskuje dodatkowo: [ParryingResultUp] 1\n- Zyskuje dodatkowo: [AttackDmgUp] 1\n- Zyskuje dodatkowo: [Vulnerable] 1
1079. [[refraction4] Pasywka wroga [860804] — nazwa] 발전기
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860804].name
   limit: do 40 znaków
   EN: Generator
   PL: Generator
1080. [[refraction4] Pasywka wroga [860804] — opis] 턴 종료시 자신에게 [ConnectedPlug]와 [ThundercloudFormation]이 없다면, 다음 턴에 발전기를 한 번 소환함.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860804].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [ConnectedPlug], [ThundercloudFormation]
   znaczenie tagów: [ConnectedPlug] = 연결된 플러그 / Plugged In; [ThundercloudFormation] = 전운집 / Gathering Lightning Cloud
   EN: Turn End: If this unit does not have [ConnectedPlug] and [ThundercloudFormation], summon a Generator once next turn.
   PL: Na koniec tury, jeśli brak efektów [ConnectedPlug] i [ThundercloudFormation], w następnej turze raz przywołuje: Generator.
1081. [[refraction4] Pasywka wroga [862801] — nazwa] 전운집
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862801].name
   limit: do 40 znaków
   EN: Gathering Lightning Cloud
   PL: Gromadzenie Burzowych Chmur
1082. [[refraction4] Pasywka wroga [862801] — opis] 턴 종료 시 전기양에게 다음 턴에 [ThundercloudFormation] 4 부여.\n이미 있다면, 부여하지 않음.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862801].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [ThundercloudFormation]
   znaczenie tagów: [ThundercloudFormation] = 전운집 / Gathering Lightning Cloud
   EN: Turn End: Apply 4 [ThundercloudFormation] to the Dreaming Electric Sheep next turn.\nDoes not apply more of this effect if it already has this effect.
   PL: Na koniec tury nakłada Śniącej Elektrycznej Owcy na następną turę: [ThundercloudFormation] 4.\nNie nakłada, jeśli efekt już jest.
1083. [[refraction4] Pasywka wroga [862802] — nazwa] 떼어내진 대양전 접지 플러그
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862802].name
   limit: do 50 znaków
   EN: Detached Anti-Ovine Grounding Plug
   PL: Odłączona Antyowcza Wtyczka Uziemiająca
1084. [[refraction4] Pasywka wroga [862802] — opis] 피격 시, 공격자에게 다음 턴에 [AntiSheepGround] 1 부여 (턴 당 1회)
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AntiSheepGround]
   znaczenie tagów: [AntiSheepGround] = 대양전 접지 플러그 / Anti-Ovine Grounding Plug
   EN: When hit, inflict 1 [AntiSheepGround] to the Attacker (once per turn)
   PL: Po przyjęciu ciosu nakłada na atakującego na następną turę: [AntiSheepGround] 1 (1 raz na turę)
1085. [[refraction4] Pasywka wroga [862803] — nazwa] 안전 제일 플러그
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862803].name
   limit: do 40 znaków
   EN: Safety Plug
   PL: Wtyczka Bezpieczeństwa
1086. [[refraction4] Pasywka wroga [862803] — opis] 받는 모든 피해가 0이 됨
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862803].desc
   limit: do 120 znaków
   EN: Reduces all damage taken to 0
   PL: Wszystkie otrzymywane obrażenia wynoszą 0
1087. [[refraction4] Pasywka wroga [862901] — nazwa] 연회의 서막
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862901].name
   limit: do 40 znaków
   EN: Prelude of the Banquet
   PL: Preludium Uczty
1088. [[refraction4] Pasywka wroga [862901] — opis] 2턴 시작 시 묶인 왕의 하수인을 소환한다.\n묶인 왕의 하수인은 사망 시 또 다른 하수인으로 대체되며, 총 12명의 하수인이 소환된다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862901].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn 2 Start: Summon the retinue of the King in Binds.\nThe King has twelve retainers. Upon the death of a retainer, another will fill its place until there are none.
   PL: Na początku 2. tury przywołuje: Sługa Spętanego Króla.\nPo śmierci sługi zastępuje go następny; łącznie pojawia się 12 sług.
1089. [[refraction4] Pasywka wroga [862902] — nazwa] 연회의 끝
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862902].name
   limit: do 40 znaków
   EN: Closing of the Banquet
   PL: Koniec Uczty
1090. [[refraction4] Pasywka wroga [862902] — opis] 하수인이 모두 사망하면, 전투에 직접 참여한다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862902].desc
   limit: do 120 znaków
   EN: When all retainers are defeated, the King joins the fight.
   PL: Gdy zginą wszyscy słudzy, sam dołącza do walki.
1091. [[refraction4] Pasywka wroga [862903] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862903].name
   limit: do 40 znaków
   EN: NOTHING TO SEE HERE
   PL: Nic Tu nie Ma
1092. [[refraction4] Pasywka wroga [862903] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862903].desc
   (powtórzenie elementu 1091 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [[refraction4] Pasywka wroga [862904] — nazwa] 끊어지는 붕대
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862904].name
   limit: do 40 znaków
   EN: Snapping Bandages
   PL: Pękające Bandaże
1094. [[refraction4] Pasywka wroga [862904] — opis] 몸통 부위 파괴 시 모든 적에게 [BandageOfTheBoundKing]를 부여한다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862904].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BandageOfTheBoundKing]
   znaczenie tagów: [BandageOfTheBoundKing] = 묶인 왕의 붕대 / Bandages of the King in Binds
   EN: When the Body Part is destroyed, apply [BandageOfTheBoundKing] on all enemies.
   PL: Po zniszczeniu części Tułów nakłada na wszystkich wrogów: [BandageOfTheBoundKing].
1095. [[refraction4] Pasywka wroga [828001] — nazwa] 묶인 왕의 하수인
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828001].name
   limit: do 50 znaków
   EN: Retainer of the King in Binds
   PL: Sługa Spętanego Króla
1096. [[refraction4] Pasywka wroga [828001] — opis] 이번 전투동안 [BandageOfTheBoundKing], [BigWelcome]를 얻음.\n매 턴 시작 시 묶인 왕이 이 캐릭터에게 가호를 부여함.\n묶인 왕의 가호는 턴마다 [Enhancement]를 부여, 정신력 회복, 체력 회복 순으로 달라짐. 생존한 묶인 왕의 하수인(질투 죄종)의 수가 6명 미만이면, 부여되는 가호가 강화됨.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828001].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [BandageOfTheBoundKing], [BigWelcome], [Enhancement]
   znaczenie tagów: [BandageOfTheBoundKing] = 묶인 왕의 붕대 / Bandages of the King in Binds; [BigWelcome] = 성대한 환대 / Grand Welcome; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: - Gain [BandageOfTheBoundKing] and [BigWelcome] for this Encounter.\n- At every Turn Start, the King in Binds blesses this unit with grace.\n- The grace of the King in Binds changes every turn, in the following order: [Enhancement], SP Heal, and HP Heal. If there are less than 6 surviving Retainers(Peccatulum Invidiae), boost the grace's strength.
   PL: Na czas tej walki zyskuje: [BandageOfTheBoundKing], [BigWelcome].\nNa początku każdej tury Spętany Król obdarza tę jednostkę błogosławieństwem.\nBłogosławieństwo Spętanego Króla zmienia się co turę w kolejności: [Enhancement], leczenie Poczytalności, leczenie HP. Gdy żyje mniej niż 6 sług Spętanego Króla (Peccatulum Invidiae), błogosławieństwo jest silniejsze.
1097. [[refraction4] Pasywka wroga [828002] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828002].name
   (powtórzenie elementu 1091 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1098. [[refraction4] Pasywka wroga [828002] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828002].desc
   (powtórzenie elementu 1091 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1099. [[refraction4] Pasywka wroga [828003] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828003].name
   limit: do 40 znaków
   EN: LOOK AWAY!
   PL: Nic Tu nie Ma
1100. [[refraction4] Pasywka wroga [828003] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828003].desc
   (powtórzenie elementu 1099 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [[refraction4] Pasywka wroga [860506] — nazwa] 굴절된 힘겨루기
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860506].name
   limit: do 40 znaków
   EN: Refracted Struggle
   PL: Załamane Siłowanie
1102. [[refraction4] Pasywka wroga [860506] — opis] 동일한 대상과의 합이 10합 이상이면, 합 판정 시 합 위력이 현재 (합 횟수 / 10)만큼 랜덤하게 증가 또는 감소함. (소수점 버림)
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860506].desc
   limit: do 160 znaków
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count / 10) in a Clash. (rounded down)
   PL: Jeśli starcie z tym samym celem trwa co najmniej 10 rund, przy rozstrzyganiu siła starcia losowo rośnie lub maleje o (liczba starć / 10). (z zaokrągleniem w dół)
1103. [[refraction4] Pasywka wroga [828004] — nazwa] 질투 죄종 2형
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828004].name
   limit: do 40 znaków
   EN: Peccatulum Invidiae Class 2
   PL: Peccatulum Zazdrości 2. stadium
1104. [[refraction4] Pasywka wroga [828004] — opis] 가하는 피해량 +15%, 받는 피해량 -15%
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828004].desc
   limit: do 120 znaków
   EN: Deal +15% damage and take -15% damage
   PL: Obrażenia zadawane +15%, otrzymywane -15%
1105. [[refraction4] Pasywka wroga [828005] — nazwa] 굴절된 정신
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828005].name
   limit: do 40 znaków
   EN: Refracted Mind
   PL: Załamany Umysł
1106. [[refraction4] Pasywka wroga [828005] — opis] 시작 정신력 +30
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828005].desc
   limit: do 120 znaków
   EN: Entry SP +30
   PL: Początkowa Poczytalność +30
1107. [[refraction4] Pasywka wroga [828006] — nazwa] 굴절된 정신
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828006].name
   (powtórzenie elementu 1105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1108. [[refraction4] Pasywka wroga [828006] — opis] 시작 정신력 -20
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828006].desc
   limit: do 120 znaków
   EN: Entry SP -20
   PL: Początkowa Poczytalność -20
1109. [[refraction4] Pasywka wroga [828007] — nazwa] 굴절된 정신
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828007].name
   (powtórzenie elementu 1105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1110. [[refraction4] Pasywka wroga [828007] — opis] 시작 정신력 +45
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828007].desc
   limit: do 120 znaków
   EN: Entry SP +45
   PL: Początkowa Poczytalność +45
1111. [[refraction4] Pasywka wroga [828008] — nazwa] 굴절된 정신
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828008].name
   (powtórzenie elementu 1105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1112. [[refraction4] Pasywka wroga [828008] — opis] 시작 정신력 +20
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=828008].desc
   limit: do 120 znaków
   EN: Entry SP +20
   PL: Początkowa Poczytalność +20
