# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część e) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c6p3] Pasywka wroga: Passives_Abnormality-a1c6p3
- plik gry: `Passives_Abnormality-a1c6p3.json`

1. [[a1c6p3] Pasywka wroga [816101] — nazwa] 죄악 내성
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816101].name
   limit: do 40 znaków
   EN: Sin Nullification
   PL: Niewrażliwość na grzechy
2. [[a1c6p3] Pasywka wroga [816101] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Combustion] 피해 80% 감소.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Combustion] damage.
   PL: Jeśli nie ma przełamania ani zniszczonej części: otrzymywane obrażenia od efektu [Combustion] -80%
3. [[a1c6p3] Pasywka wroga [816102] — nazwa] 화염 전이
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816102].name
   limit: do 40 znaków
   EN: Proliferating Flame
   PL: Rozprzestrzeniający się płomień
4. [[a1c6p3] Pasywka wroga [816102] — opis] 대상에게 [Combustion]이 있을 때, 적중시 대상의 [Combustion] 절반만큼 [Combustion]을 조작 패널 양옆 인격에게 부여함.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816102].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: If the target has [Combustion]: On Hit, spread half of [Combustion] on target to 2 units adjacent to the target on the Dashboard.
   PL: Jeśli cel ma efekt [Combustion]: po trafieniu nakłada połowę efektu [Combustion] celu na Tożsamości po obu stronach celu na panelu sterowania.
5. [[a1c6p3] Pasywka wroga [816601] — nazwa] 뒤엉킨 사냥
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816601].name
   limit: do 40 znaków
   EN: Chaotic Hunt
   PL: Chaotyczne łowy
6. [[a1c6p3] Pasywka wroga [816601] — opis] 합 승리시, 다음 합에서 합 위력 -1 (최대 2)\n합 패배시, 다음 합에서 합 위력 +1 (최대 2)
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816601].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Win: Clash Power -1 for the next Clash (max 2)\nClash Lose: Clash Power +1 for the next Clash (max 2)
   PL: Po wygranym starciu: siła starcia -1 w następnym starciu (maks. 2)\nPo przegranym: siła starcia +1 w następnym starciu (maks. 2)
7. [[a1c6p3] Pasywka wroga [816602] — nazwa] 포기한 인간성
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816602].name
   limit: do 40 znaków
   EN: Humanity Abandoned
   PL: Porzucone człowieczeństwo
8. [[a1c6p3] Pasywka wroga [816602] — opis] 턴 시작시, [AttackDmgUp] 2 얻음.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816602].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: gain 2 [AttackDmgUp].
   PL: Na początku tury zyskuje: [AttackDmgUp] 2.
9. [[a1c6p3] Pasywka wroga [816603] — nazwa] 자루
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816603].name
   limit: do 40 znaków
   EN: Sack
   PL: Worek
10. [[a1c6p3] Pasywka wroga [816603] — opis] - 사슬이 있는 동안에는 모든 부위가 [Enhancement]를 1, [AttackDmgUp]를 2 얻음\n- 사슬이 파괴시 이번 스테이지동안 턴 종료시 다음 턴에 [Binding]을 2 얻고 물리 내성이 0.7 증가함
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816603].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement], [AttackDmgUp], [Binding]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [Binding] = 속박 / Bind
   EN: - When this unit has the Chain, all Parts gain 1 [Enhancement] and 2 [AttackDmgUp]\n- When the Chain is broken, starting next turn, gain 2 [Binding] and +0.7 to all physical resistances until the end of this Encounter
   PL: - Dopóki ma Łańcuch, wszystkie części zyskują: [Enhancement] 1, [AttackDmgUp] 2\n- Po zerwaniu Łańcucha do końca etapu na koniec tury zyskuje na następną turę: [Binding] 2, a odporności fizyczne rosną o 0,7
11. [[a1c6p3] Pasywka wroga [816604] — nazwa] 르쌍티망
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816604].name
   limit: do 40 znaków
   EN: Ressentiment
   PL: Ressentiment
12. [[a1c6p3] Pasywka wroga [816604] — opis] 자신의 체력이 35%이하일 때, 대상이 자신보다 현재 체력 비율이 높으면 합 위력 +2
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816604].desc
   limit: do 140 znaków
   EN: When this unit has 35% or less HP: If the target has a higher HP percentage than this unit, Clash Power +2
   PL: Przy HP 35% lub mniej: jeśli procent HP celu jest wyższy, siła starcia +2
13. [[a1c6p3] Pasywka wroga [816605] — nazwa] 악에 받친
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816605].name
   limit: do 40 znaków
   EN: Spite-driven
   PL: Z czystej złości
14. [[a1c6p3] Pasywka wroga [816605] — opis] 자신의 현재 체력 비율이 30%이하가 되었다면\n- 타격 스킬의 피해량 +20%\n- 턴이 지남에 따라 [Enhancement] 1, [Vulnerable] 2씩 추가로 얻음. (최대 3회)
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816605].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement], [Vulnerable]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Vulnerable] = 취약 / Fragile
   EN: If this Unit's current HP percentage is 30% or less:\n- Blunt Skills Deal +20% damage\n- Gain 1 [Enhancement] and 2 [Vulnerable] with every turn that passes. (3 times max)
   PL: Gdy aktualne HP spadnie do 30% lub mniej:\n- Obrażenia umiejętności typu Uderzenie +20%\n- Z każdą turą dodatkowo: [Enhancement] 1, [Vulnerable] 2 (maks. 3 razy)
15. [[a1c6p3] Pasywka wroga [816606] — nazwa] 지옥의 사냥개
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816606].name
   limit: do 40 znaków
   EN: Infernal Hound
   PL: Piekielny ogar
16. [[a1c6p3] Pasywka wroga [816606] — opis] 사슬 파괴시, 무작위 적에게 [AaCfPcBg] 부여.\n다음 턴부터 [AaCfPcBg]을 지닌 인격 우선 공격함.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816606].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPcBg]
   znaczenie tagów: [AaCfPcBg] = 분노의 대상 / Subject of Wrath
   EN: When the Chain is broken, inflict [AaCfPcBg] to a random enemy.\nStarting next turn, prioritize target with [AaCfPcBg].
   PL: Po zerwaniu łańcucha nakłada na losowego wroga: [AaCfPcBg].\nOd następnej tury atakuje najpierw Tożsamości z efektem [AaCfPcBg].
17. [[a1c6p3] Pasywka wroga [817101] — nazwa] 우위
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817101].name
   limit: do 40 znaków
   EN: Superiority
   PL: Wyższość
18. [[a1c6p3] Pasywka wroga [817101] — opis] 합 승리시 대상보다 속도가 빠르다면, 정신력 3 회복
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817101].desc
   limit: do 120 znaków
   EN: Clash Win: If this unit's Speed is faster than the target's, heal 3 SP
   PL: Po wygranym starciu, przy szybkości większej niż celu: odzyskuje 3 pkt Poczytalności
19. [[a1c6p3] Pasywka wroga [817102] — nazwa] 불속지객
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817102].name
   limit: do 40 znaków
   EN: The Uninvited
   PL: Nieproszony Gość
20. [[a1c6p3] Pasywka wroga [817102] — opis] 흐트러짐 상태의 적이 있다면, 공격 스킬로 대상을 우선 지정함.\n흐트러짐 상태의 적 적중시, 피해량 +20%
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817102].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If there are Staggered enemies, this unit prioritizes Staggered targets with its Attack Skills\nDeal +20% damage to Staggered enemies On Hit
   PL: Jeśli jest wróg w przełamaniu, umiejętności ataku celują najpierw w niego.\nPo trafieniu wroga w przełamaniu obrażenia +20%
21. [[a1c6p3] Pasywka wroga [817103] — nazwa] 응접도 제 9식 결박
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817103].name
   limit: do 40 znaków
   EN: Receiving Arts 9: Binding
   PL: Przyjmowanie, forma 9: Skrępowanie
22. [[a1c6p3] Pasywka wroga [817103] — opis] 패턴이 변경되고부터 전투 종료시 다음 턴에 [AaCfPcBc]이 없는 무작위 인격 한명에게 다음 턴에 [AaCfPcBc] 부여
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817103].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [AaCfPcBc]
   znaczenie tagów: [AaCfPcBc] = 포박술 / Binding Technique
   EN: After this unit gains a new pattern, and after Combat End, inflict [AaCfPcBc] to a random Identity without [AaCfPcBc] next turn
   PL: Od zmiany schematu po walce nakłada na następną turę na 1 losową Tożsamość bez efektu [AaCfPcBc]: [AaCfPcBc]
23. [[a1c6p3] Pasywka wroga [817104] — nazwa] 포박 해제
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817104].name
   limit: do 40 znaków
   EN: Release From Binds
   PL: Uwolnienie z więzów
24. [[a1c6p3] Pasywka wroga [817104] — opis] 흐트러짐 상태가 되면, 수치가 2 이하인 모든 [AaCfPcBc] 제거
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817104].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AaCfPcBc]
   znaczenie tagów: [AaCfPcBc] = 포박술 / Binding Technique
   EN: All [AaCfPcBc] less than or equal to 2 expires when this unit is Staggered
   PL: Po przełamaniu usuwa wszystkie [AaCfPcBc] o wartości 2 lub mniejszej
25. [[a1c6p3] Pasywka wroga [817201] — nazwa] 번지는 감정
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817201].name
   limit: do 40 znaków
   EN: Spreading Emotions
   PL: Szerzące się emocje
26. [[a1c6p3] Pasywka wroga [817201] — opis] 자신과 동일한 속성의 폭발하는 감정 효과를 가진 아군이 사망하면, 자신의 폭발하는 감정 효과가 제거되며, 나머지 아군을 모두 사망시키고, 다음 턴에 [AaCfPbBd]을 얻음.\n해당 속성의 폭발하는 감정 효과, 해당 속성의 보호가 모든 수감자에게 부여됨.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817201].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPbBd]
   znaczenie tagów: [AaCfPbBd] = 깊은 상실 / Deep Bereavement
   EN: When an ally with the same Affinity to this unit's Explosive Emotions effect is defeated: lose Explosive Emotions effect on self, kill all other allies, and gain [AaCfPbBd] next turn.\nAll Sinners gain the effects of the corresponding Explosive Emotions effect, and protection against the corresponding Affinity.
   PL: Gdy zginie sojusznik z efektem wybuchowych emocji tego samego typu: traci własny, zabija resztę sojuszników i na następną turę zyskuje [AaCfPbBd].\nWszyscy Grzesznicy zyskują ten efekt wybuchowych emocji i Ochronę przed tym typem.
27. [[a1c6p3] Pasywka wroga [817202] — nazwa] 맺힌 원한
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817202].name
   limit: do 40 znaków
   EN: Amalgamated Resentment
   PL: Nagromadzona uraza
28. [[a1c6p3] Pasywka wroga [817202] — opis] 폭발하는 감정 효과가 있는 동안 모든 스킬의 속성이 해당 속성으로 변경됨.\n폭발하는 감정 효과가 제거된 후에도 해당 페이즈동안 변경된 스킬 속성이 유지됨.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817202].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit has an Explosive Emotions effect, all Skill Affinities are replaced with the corresponding Affinity.\nEven after the Explosive Emotions effect expires, the changed Skill Affinities remain changed for the rest of the Phase.
   PL: Pod efektem wybuchowych emocji wszystkie umiejętności mają ich typ.\nPo jego zniknięciu zmieniony typ trwa do końca tej fazy.
29. [[a1c6p3] Pasywka wroga [817203] — nazwa] 끝나지 않은 복수
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817203].name
   limit: do 40 znaków
   EN: Continuing Revenge
   PL: Niedokończona zemsta
30. [[a1c6p3] Pasywka wroga [817203] — opis] 체력이 최대 체력의 75%, 35%가 될 때마다 패턴이 변경됨.\n패턴 변경 시 자신에게 부여된 부정적인 효과의 위력, 횟수를 절반으로 감소
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817203].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gains a new pattern at 75% and 35% of max HP.\nWhen this unit gains a new pattern, halve the Potency and Count of every negative effect on self
   PL: Przy 75% i 35% maks. HP zmienia schemat.\nPrzy zmianie o połowę zmniejsza moc i licznik negatywnych efektów na sobie
31. [[a1c6p3] Pasywka wroga [9101602] — nazwa] 적의
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101602].name
   limit: do 40 znaków
   EN: Antagonism
   PL: Wrogość
32. [[a1c6p3] Pasywka wroga [9101602] — opis] 대상이 자신보다 현재 체력이 높으면 합 위력 +2, 피해량 +20%
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101602].desc
   limit: do 120 znaków
   EN: If the target's current HP is higher than this unit's, Clash Power +2 and deal +20% damage
   PL: Jeśli aktualne HP celu jest wyższe: siła starcia +2, obrażenia +20%
33. [[a1c6p3] Pasywka wroga [9101603] — nazwa] 기다린 순간
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101603].name
   limit: do 40 znaków
   EN: Long-awaited Moment
   PL: Wyczekiwana chwila
34. [[a1c6p3] Pasywka wroga [9101603] — opis] 합 승리 시 자신의 정신력 5 회복\n히스클리프에게 합 패배 시 정신력 감소 10, 다음 턴에 [Binding] 2를 얻음. (턴 당 1회)\n한 턴 동안 히스클리프에게 공격을 적중하지 못했으면, 턴 종료 시 정신력 감소 5
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101603].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Clash Win: Heal 5 SP on self\nClash Lose against Heathcliff: Lose 5 SP and gain 2 [Binding] next turn. (Once per turn)\nIf this unit did not land a single hit against Heathcliff this turn, lose 5 SP at Turn End
   PL: Po wygranym starciu odzyskuje 5 pkt Poczytalności\nPrzegrana z Heathcliffem: -10 pkt Poczytalności, na następną turę [Binding] 2. (1 raz na turę)\nTura bez trafienia Heathcliffa: na koniec -5 pkt Poczytalności
35. [[a1c6p3] Pasywka wroga [9101606] — nazwa] 오기
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101606].name
   limit: do 40 znaków
   EN: Vying Spirit
   PL: Przekora
36. [[a1c6p3] Pasywka wroga [9101606] — opis] 자신의 체력이 낮아질수록 방어 레벨 증가\n(자신의 잃은 체력 10% 당 방어 레벨 +1. 소수점 버림)
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101606].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The lower this unit's HP gets, the higher this unit's Defense Level gets\nDefense Level +1 for every 10% missing HP on self (rounded down)
   PL: Im mniej HP, tym wyższy poziom obrony\n(+1 za każde 10% utraconego HP, z zaokrągleniem w dół)
37. [[a1c6p3] Pasywka wroga [821601] — nazwa] 파탄의 와일드헌트
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=821601].name
   limit: do 40 znaków
   EN: Wild Hunt of Desolation
   PL: Wild Hunt zagłady
38. [[a1c6p3] Pasywka wroga [821601] — opis] 체력이 1이 되면, 사망하지 않고 체력이 1로 유지된다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=821601].desc
   limit: do 120 znaków
   EN: Cannot be defeated at 0 HP. HP does not drop below 1.
   PL: Nie ginie: gdy HP spada do 1, zostaje na 1.
39. [[a1c6p3] Pasywka wroga [817401] — nazwa] 또 다른 인격
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817401].name
   limit: do 40 znaków
   EN: A Distant Identity
   PL: Inna Tożsamość
40. [[a1c6p3] Pasywka wroga [817401] — opis] 턴 종료 시 양손의 체력이 1이 되면, 행동 불가 상태가 된다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817401].desc
   limit: do 120 znaków
   EN: Turn End: If both Hands are at 1 HP, become Immobilized.
   PL: Jeśli na koniec tury obie ręce mają 1 HP, zostaje unieruchomiony.
41. [[a1c6p3] Pasywka wroga [817402] — nazwa] 싸늘한 몸
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817402].name
   limit: do 40 znaków
   EN: Cold Body
   PL: Zimne ciało
42. [[a1c6p3] Pasywka wroga [817402] — opis] 체력이 1 미만으로 감소하지 않는다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817402].desc
   limit: do 120 znaków
   EN: HP does not drop below 1.
   PL: HP nie spada poniżej 1.
43. [[a1c6p3] Pasywka wroga [817403] — nazwa] 흔들리는 자아
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817403].name
   limit: do 40 znaków
   EN: A Shaky Ego
   PL: Chwiejna jaźń
44. [[a1c6p3] Pasywka wroga [817403] — opis] 턴 종료 시 양손의 체력이 1이 되면, 다음 턴에 보호막을 얻는다.\n보호막을 전부 제거하면, 행동 불가 상태가 된다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817403].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: If both Hands are at 1 HP, gain Shield next turn.\nOnce the Shield is fully depleted, become Immobilized.
   PL: Jeśli na koniec tury obie ręce mają 1 HP, zyskuje na następną turę Tarczę.\nPo zniszczeniu całej Tarczy zostaje unieruchomiony.
45. [[a1c6p3] Pasywka wroga [819201] — nazwa] 불행을 끊는 손
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=819201].name
   limit: do 40 znaków
   EN: Misery-severing Hand
   PL: Ręka, która przecina nieszczęście
46. [[a1c6p3] Pasywka wroga [819201] — opis] 체력이 1이 된 턴의 다음 턴 종료 시 다른 손의 체력이 2 이상이면, 해당 손의 현재 체력의 50%만큼 자신의 체력을 회복한다. (소수점 버림)
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=819201].desc
   limit: do 220 znaków
   EN: If the other Hand is at 2+ HP at the next Turn End after the turn in which this Hand reaches 1 HP, this unit heals HP equal to 50% of the other Hand's HP. (rounded down)
   PL: Jeśli na koniec tury po tej, w której HP spadło do 1, druga ręka ma co najmniej 2 HP, odzyskuje 50% jej aktualnego HP. (z zaokrągleniem w dół)
47. [[a1c6p3] Pasywka wroga [821401] — nazwa] 깊은 상실
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=821401].name
   limit: do 40 znaków
   EN: Deep Bereavement
   PL: Głęboka strata
48. [[a1c6p3] Pasywka wroga [821401] — opis] 체력이 1인 동안 흐트러짐 상태가 되고, 체력이 1 미만으로 감소하지 않는다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=821401].desc
   limit: do 120 znaków
   EN: Become Staggered as long as this unit's HP is at 1. The HP does not drop below 1.
   PL: Dopóki HP wynosi 1, jest przełamany, a HP nie spada poniżej 1.
49. [[a1c6p3] Pasywka wroga [817404] — nazwa] 찢긴 마음
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817404].name
   limit: do 40 znaków
   EN: Broken Heart
   PL: Rozdarte serce
50. [[a1c6p3] Pasywka wroga [817404] — opis] 턴 시작 시 체력이 2 이상인 손이 있으면, [Protection] 10을 얻고, 모든 내성이 0.2로 변경된다.\n턴 시작 시 양손의 체력이 1이면, [Protection]가 해제되고, 내성이 원래 값으로 돌아온다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817404].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Turn Start: If there is a Hand with 2+ HP, gain 10 [Protection], and all Resistance values become 0.2.\nTurn Start: If both Hands are at 1 HP, [Protection] expires, and all Resistance values revert to default values.
   PL: Jeśli na początku tury któraś ręka ma co najmniej 2 HP: [Protection] 10, a wszystkie odporności to 0,2.\nJeśli obie ręce mają 1 HP: [Protection] znika, a odporności wracają.
51. [[a1c6p3] Pasywka wroga [817405] — nazwa] 모든 히스클리프를 위하여
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817405].name
   limit: do 40 znaków
   EN: For Every Heathcliff
   PL: Za każdego Heathcliffa
52. [[a1c6p3] Pasywka wroga [817405] — opis] 히스클리프와 합 진행 시 합 위력 -3, 히스클리프에게 가하는 피해량 -50%\n히스클리프가 사망하면 전투 패배
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817405].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When Clashing against Heathcliff, Clash Power -3 and deal -50% damage against Heathcliff\nWins Encounter if Heathcliff dies
   PL: W starciu z Heathcliffem siła starcia -3, obrażenia zadawane Heathcliffowi -50%\nŚmierć Heathcliffa to przegrana walka
53. [[a1c6p3] Pasywka wroga [816408] — nazwa] 복수의 시간
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816408].name
   limit: do 40 znaków
   EN: Moment of Vengeance
   PL: Chwila zemsty
54. [[a1c6p3] Pasywka wroga [816408] — opis] 합 승리 시 자신의 정신력 5 회복\n합 패배 시 정신력 감소 10, 다음 턴에 [Binding] 2를 얻음. (턴 당 1회)\n한 턴 동안 공격을 적중하지 못했으면, 턴 종료 시 정신력 감소 5
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816408].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Clash Win: Heal 5 SP on self\nClash Lose: Lose 5 SP and gain 2 [Binding] next turn. (Once per turn)\nIf this unit did not land a single hit this turn, lose 5 SP at Turn End
   PL: Po wygranym starciu odzyskuje 5 pkt Poczytalności\nPo przegranym: -10 pkt Poczytalności, na następną turę [Binding] 2. (1 raz na turę)\nTura bez trafienia: na koniec -5 pkt Poczytalności
55. [[a1c6p3] Pasywka wroga [9101607] — nazwa] 퇴각 불가
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101607].name
   limit: do 40 znaków
   EN: Cannot Retreat
   PL: Odwrót niemożliwy
56. [[a1c6p3] Pasywka wroga [9101607] — opis] 이번 전투동안 히스클리프 인격의 퇴각 관련 기능이 작동하지 않음.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=9101607].desc
   limit: do 130 znaków
   EN: For the duration of this Encounter, Retreat functions will not activate for Heathcliff Identities.
   PL: W tej walce nie działają funkcje wycofania Tożsamości Heathcliffa.
57. [[a1c6p3] Pasywka wroga [816103] — nazwa] 분노 폭발
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816103].name
   limit: do 40 znaków
   EN: Erupting Wrath
   PL: Eksplozja gniewu
58. [[a1c6p3] Pasywka wroga [816103] — opis] 사망 시, 모든 적에게 [Combustion] 12 부여, [Combustion] 횟수 8 증가
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816103].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On death, inflict 12 [Combustion] and +8 [Combustion] Count on all enemies
   PL: Po śmierci nakłada na wszystkich wrogów: [Combustion] 12 (licznik +8)
59. [[a1c6p3] Pasywka wroga [816104] — nazwa] 악몽
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816104].name
   limit: do 40 znaków
   EN: Nightmare
   PL: Koszmar
60. [[a1c6p3] Pasywka wroga [816104] — opis] 이번 턴 자신을 포함한 아군이 합에서 패배하거나 적의 공격으로 피해를 받으면, [AttackUp] 1 얻고 정신력 1 회복 (최대 12회)
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816104].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: In a turn, if an allied unit(including this unit) loses a Clash or takes damage from enemy attacks, gain 1 [AttackUp] and heal 1 SP (max 12 times)
   PL: Gdy w tej turze sojusznik (lub ta jednostka) przegra starcie albo oberwie od wroga: [AttackUp] 1 i +1 pkt Poczytalności (maks. 12 razy)

## [a1c6p3] Pasywka wroga: Passives_Enemy-a1c6p3
- plik gry: `Passives_Enemy-a1c6p3.json`

61. [[a1c6p3] Pasywka wroga [9013601] — nazwa] 다...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013601].name
   limit: do 40 znaków
   EN: ies...
   PL: Porządnie…
62. [[a1c6p3] Pasywka wroga [9013601] — opis] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013601].desc
   limit: do 160 znaków
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (one time max)
   PL: Jeśli na koniec tury jest przełamanie: kończy je i odzyskuje 20 pkt Poczytalności. Na następną turę Wzrost Poziomu Ataku 1. (maks. 1)
63. [[a1c6p3] Pasywka wroga [9013602] — nazwa] 치...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013602].name
   limit: do 40 znaków
   EN: Yo...
   PL: Prze…
64. [[a1c6p3] Pasywka wroga [9013602] — opis] 턴 종료 시 패닉 상태에서 벗어났다면, 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013602].desc
   limit: do 120 znaków
   EN: Turn End: if this unit recovered from Panic, gain 1 Attack Power Up next turn
   PL: Jeśli na koniec tury panika ustała, zyskuje na następną turę Wzrost Mocy Ataku 1
65. [[a1c6p3] Pasywka wroga [9013603] — nazwa] 것...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013603].name
   limit: do 40 znaków
   EN: ool...
   PL: …czelny…
66. [[a1c6p3] Pasywka wroga [9013603] — opis] 대상이 자신보다 속도가 낮다면, 합 위력 +2
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013603].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Clash Power +2
   PL: Jeśli szybkość celu jest niższa: siła starcia +2
67. [[a1c6p3] Pasywka wroga [9013604] — nazwa] 가...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013604].name
   limit: do 40 znaków
   EN: oice...!
   PL: G…
68. [[a1c6p3] Pasywka wroga [9013604] — opis] 한 공격 스킬의 모든 코인이 적중했을 때, 코인이 모두 앞면이라면, 정신력 10 회복
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013604].desc
   limit: do 120 znaków
   EN: Heal 10 SP when every Coin of an Attack Skill hits heads
   PL: Gdy trafią wszystkie monety jednej umiejętności ataku i wszystkie to orły: odzyskuje 10 pkt Poczytalności
69. [[a1c6p3] Pasywka wroga [9013606] — nazwa] 위…
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013606].name
   limit: do 40 znaków
   EN: Threa...
   PL: Zagro…
70. [[a1c6p3] Pasywka wroga [9013606] — opis] 합 진행 시, 합 위력 -1, 자신의 체력 10 피해 (이 피해로 체력이 0이 되지않음)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013606].desc
   limit: do 160 znaków
   EN: In a Clash, Clash Power -1; take 10 HP damage on self with each Clash (this effect does not reduce this unit's HP to 0)
   PL: W starciu siła starcia -1 i 10 obrażeń HP na sobie (HP nie spada przez to do 0)
71. [[a1c6p3] Pasywka wroga [9013607] — nazwa] 기...리
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013607].name
   limit: do 40 znaków
   EN: Opp... tta
   PL: Oka…ja
72. [[a1c6p3] Pasywka wroga [9013607] — opis] 합 패배시, 공격 레벨 증가 3 얻음. (턴 당 1회)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013607].desc
   limit: do 120 znaków
   EN: Upon Clash Lose, gain 3 Offense Level Up. (Once per turn)
   PL: Po przegranym starciu zyskuje Wzrost Poziomu Ataku 3. (1 raz na turę)
73. [[a1c6p3] Pasywka wroga [9013701] — nazwa] 육체...증폭
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013701].name
   limit: do 40 znaków
   EN: Bod... ...st
   PL: Augm… …fizyczne
74. [[a1c6p3] Pasywka wroga [9013701] — opis] 턴 종료 시 자신의 정신력이 -10 이하일 때, 다음 턴에 공격 레벨 증가 3 얻음.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013701].desc
   limit: do 120 znaków
   EN: Turn End: if this unit's SP is at -10 or less, gain 3 Offense Level Up next turn.
   PL: Jeśli na koniec tury Poczytalność wynosi -10 lub mniej, zyskuje na następną turę Wzrost Poziomu Ataku 3.
75. [[a1c6p3] Pasywka wroga [9013804] — nazwa] 뚜...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013804].name
   limit: do 40 znaków
   EN: Tou...
   PL: Twa…
76. [[a1c6p3] Pasywka wroga [9013804] — opis] 한 공격 스킬의 모든 코인이 적중했을 때, 코인이 모두 앞면이라면, 정신력 10 회복
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013804].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [[a1c6p3] Pasywka wroga [9013801] — nazwa] 정...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013801].name
   limit: do 40 znaków
   EN: Hou...
   PL: Po…
78. [[a1c6p3] Pasywka wroga [9013801] — opis] 공격 스킬 사용 시 대상의 체력이 70이하일 때, 기본 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013801].desc
   limit: do 130 znaków
   EN: When using an Attack Skill, if target's HP is below 70, gain Base Power +1 and deal +20% damage
   PL: Gdy przy użyciu umiejętności ataku HP celu to 70 lub mniej: moc bazowa +1, obrażenia +20%
79. [[a1c6p3] Pasywka wroga [9013802] — nazwa] ...몰이
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013802].name
   limit: do 40 znaków
   EN: ...erding
   PL: …ganianie
80. [[a1c6p3] Pasywka wroga [9013802] — opis] 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +2, 피해량 +20%
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013802].desc
   limit: do 150 znaków
   EN: When using a Skill, if this unit's Speed is faster than the target's, gain Clash Power +2 and deal +20% damage
   PL: Gdy przy użyciu szybkość jest większa niż celu: siła starcia +2, obrażenia +20%
81. [[a1c6p3] Pasywka wroga [817001] — nazwa] ...감
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817001].name
   limit: do 40 znaków
   EN: ...rity
   PL: …niższości
82. [[a1c6p3] Pasywka wroga [817001] — opis] 자신의 체력이 65% 이하가 되면, 합 승리시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n자신의 체력이 40% 이하가 되면, 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n한 번이라도 조건이 만족되면, 해당 조건으로 계속 발동됨.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817001].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [TakeHpHealIncrease]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [TakeHpHealIncrease] = 체력 회복 증가 / HP Healing Boost
   EN: At less than 65% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win\nAt less than 40% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] On Use\nThe effects linger even after the conditions no longer apply, as long as they have been activated at least once.
   PL: HP do 65%: po wygranym starciu [AttackUp] 1, [TakeHpHealIncrease] 1\nHP do 40%: przy użyciu [AttackUp] 1, [TakeHpHealIncrease] 1\nRaz spełniony warunek działa dalej.
83. [[a1c6p3] Pasywka wroga [817002] — nazwa] 향...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817002].name
   limit: do 40 znaków
   EN: Dir...
   PL: Ukie…
84. [[a1c6p3] Pasywka wroga [817002] — opis] 첫 흐트러짐 해제 이후 합 승리 시 공격 스킬 적중시 피해량의 10%만큼 추가 분노 피해를 입힘.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817002].desc
   limit: do 160 znaków
   EN: After the first recovery from Stagger, and after Clash Win, deal 10% of the damage dealt On Hit as Wrath bonus damage.
   PL: Po 1. ustaniu przełamania i wygranym starciu trafienia umiejętności ataku zadają +10% obrażeń od Gniewu.
85. [[a1c6p3] Pasywka wroga [817003] — nazwa] 포...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817003].name
   limit: do 40 znaków
   EN: Pred...
   PL: Poże…
86. [[a1c6p3] Pasywka wroga [817003] — opis] 적 처치 시, 본체 및 부위 체력을 200 회복.\n다음 턴에 [Agility] 1, [DefenseUp] 3, [AttackUp] 2 얻음.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817003].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [DefenseUp], [AttackUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: On Kill, heal 200 HP for Core and Part.\nGain 1 [Agility], 3 [DefenseUp], and 2 [AttackUp] next turn.
   PL: Po zabiciu wroga Korpus i części odzyskują 200 HP.\nNa następną turę: [Agility] 1, [DefenseUp] 3, [AttackUp] 2.
87. [[a1c6p3] Pasywka wroga [817004] — nazwa] ...식
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817004].name
   limit: do 40 znaków
   EN: ...ked
   PL: …czenie
88. [[a1c6p3] Pasywka wroga [817004] — opis] [AaCfPbBe]을 가지고 있는 대상 우선 공격
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817004].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AaCfPbBe]
   znaczenie tagów: [AaCfPbBe] = 사냥감 표시 / Marked Prey
   EN: Prioritizes targets with [AaCfPbBe]
   PL: Atakuje najpierw cel z efektem [AaCfPbBe]

## [a1c7p1] Wróg / część: Enemies-a1c7p1
- plik gry: `Enemies-a1c7p1.json`

89. [[a1c7p1] Wróg / część [90152] — nazwa] 차려입은 피주머니
   źródło: Enemies-a1c7p1.json :: dataList[id=90152].name
   limit: do 40 znaków
   EN: Well-dressed Bloodbag
   PL: Wystrojony Bukłak Krwi
90. [[a1c7p1] Wróg / część [90152] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90152].desc
   limit: do 120 znaków
   EN: Unit
   PL: Pachołek
91. [[a1c7p1] Wróg / część [90153] — nazwa] 꾸며진 피주머니
   źródło: Enemies-a1c7p1.json :: dataList[id=90153].name
   limit: do 40 znaków
   EN: Embellished Bloodbag
   PL: Przyozdobiony Bukłak Krwi
92. [[a1c7p1] Wróg / część [90153] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90153].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [[a1c7p1] Wróg / część [90154] — nazwa] 미쳐버린 멋장이 혈귀
   źródło: Enemies-a1c7p1.json :: dataList[id=90154].name
   limit: do 50 znaków
   EN: Insane Fashionista Bloodfiend
   PL: Oszalały Krwiopijca Elegant
94. [[a1c7p1] Wróg / część [90154] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90154].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [[a1c7p1] Wróg / część [90155] — nazwa] 실성한 멋장이 혈귀
   źródło: Enemies-a1c7p1.json :: dataList[id=90155].name
   limit: do 40 znaków
   EN: Mad Fashionista Bloodfiend
   PL: Obłąkany Krwiopijca Elegant
96. [[a1c7p1] Wróg / część [90155] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90155].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [[a1c7p1] Wróg / część [90156] — nazwa] 도전적인 송곳니 사냥 사무소 해결사
   źródło: Enemies-a1c7p1.json :: dataList[id=90156].name
   limit: do 50 znaków
   EN: Combative Fanghunt Office Fixer
   PL: Zadziorny Fikser z Biura Łowców Kłów
98. [[a1c7p1] Wróg / część [90156] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90156].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [[a1c7p1] Wróg / część [90157] — nazwa] 자존심 강한 송곳니 사냥 사무소 해결사
   źródło: Enemies-a1c7p1.json :: dataList[id=90157].name
   limit: do 50 znaków
   EN: Prideful Fanghunt Office Fixer
   PL: Dumny Fikser z Biura Łowców Kłów
100. [[a1c7p1] Wróg / część [90157] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90157].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [[a1c7p1] Wróg / część [90160] — nazwa] 나쁜 도적
   źródło: Enemies-a1c7p1.json :: dataList[id=90160].name
   limit: do 40 znaków
   EN: No-good Bandit
   PL: Niecny Zbój
102. [[a1c7p1] Wróg / część [90160] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90160].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [[a1c7p1] Wróg / część [90161] — nazwa] 무시무시한 곰
   źródło: Enemies-a1c7p1.json :: dataList[id=90161].name
   limit: do 40 znaków
   EN: Big, Scary Bear
   PL: Wielki, Straszny Niedźwiedź
104. [[a1c7p1] Wróg / część [90161] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=90161].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [[a1c7p1] Wróg / część [8371] — nazwa] 서부 섕크 3과 까미유
   źródło: Enemies-a1c7p1.json :: dataList[id=8371].name
   limit: do 40 znaków
   EN: Cinq West Section 3 Camille
   PL: Camille z Sekcji 3 Cinq Zachód
106. [[a1c7p1] Wróg / część [8371] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=8371].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [[a1c7p1] Wróg / część [8372] — nazwa] ???
   źródło: Enemies-a1c7p1.json :: dataList[id=8372].name
   limit: do 40 znaków
   EN: ???
   PL: ???
108. [[a1c7p1] Wróg / część [8372] — opis] 잡몹
   źródło: Enemies-a1c7p1.json :: dataList[id=8372].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c7p1] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c7p1
- grupa rozdziału/trybu: `a1c7p1` · plik: `Skills_Abnormality-a1c7p1.json`

109. [Umiejętność wroga [837101] (ulepszenie 1) — nazwa] 알레
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837101].levelList[level=1].name
   limit: do 40 znaków
   EN: Allez
   PL: Allez
110. [Umiejętność wroga [837101] (ulepszenie 1) — opis] [WhenUse] [DuelDeclaration_Camille] 부여\n[WhenUse] 자신의 [Breath] 5 얻음\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837101].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DuelDeclaration_Camille], [Breath], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DuelDeclaration_Camille] = 결투 선포 - 까미유 / Declared Duel - Camille; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Inflict [DuelDeclaration_Camille]\n[WhenUse] Gain 5 [Breath]\n[WinDuel] Gain +2 [Breath] Count
   PL: [WhenUse] Nakłada: [DuelDeclaration_Camille]\n[WhenUse] Zyskuje: [Breath] 5\n[WinDuel] Zyskuje: [Breath] (licznik +2)
111. [Umiejętność wroga [837102] (ulepszenie 1) — nazwa] 꾸드르와
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].name
   limit: do 40 znaków
   EN: Coup Droit
   PL: Coup Droit
112. [Umiejętność wroga [837102] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 2 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 2
113. [Umiejętność wroga [837102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +2)
114. [Umiejętność wroga [837102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] At 7+ Speed, inflict 3 [Burst]
   PL: [OnSucceedAttack] Jeśli własna szybkość wynosi co najmniej 7: nakłada: [Burst] 3
115. [Umiejętność wroga [837102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
116. [Umiejętność wroga [837102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność wroga [837103] (ulepszenie 1) — nazwa] 팡트
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837103].levelList[level=1].name
   limit: do 40 znaków
   EN: Fente
   PL: Fente
118. [Umiejętność wroga [837103] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 7 이상이면, 코인 위력 +2\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] At 7+ [Breath], Coin Power +2\n[WinDuel] Gain +2 [Breath] Count
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 7: moc monety +2\n[WinDuel] Zyskuje: [Breath] (licznik +2)
119. [Umiejętność wroga [837103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [837103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] At 7+ Speed, inflict 3 [Burst] Count
   PL: [OnSucceedAttack] Jeśli własna szybkość wynosi co najmniej 7: nakłada: [Burst] (licznik +3)
121. [Umiejętność wroga [837103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] +50% Damage on Critical Hit
   PL: [CriticalOnSucceedAttack] Obrażenia krytyczne +50%
122. [Umiejętność wroga [837104] (ulepszenie 1) — nazwa] 살뤼
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].name
   limit: do 40 znaków
   EN: Salut
   PL: Salut
123. [Umiejętność wroga [837104] (ulepszenie 1) — opis] [WhenUse] 자신의 속도가 공격자보다 높을수록 코인 위력 +1 (속도 차이 2 당 코인 위력 +1. 최대 3)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, Coin Power +1 (Coin Power +1 for every 2 Speed difference; max 3)
   PL: [WhenUse] Moc monety +1 za każde 2 punkty przewagi szybkości nad atakującym (maks. 3)
124. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 4 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +4 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +4)
125. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] At 7+ Speed, inflict 3 [Burst] and +1 [Burst] Count
   PL: [OnSucceedAttack] Jeśli własna szybkość wynosi co najmniej 7: nakłada: [Burst] 3 (licznik +1)
126. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 5 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 5 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 5
127. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 5 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 4, efekt 1 — opis] [CriticalOnSucceedAttack] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] +100% Damage on Critical Hit
   PL: [CriticalOnSucceedAttack] Obrażenia krytyczne +100%
131. [Umiejętność wroga [837104] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]당 피해량 +5% (최대 50%)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837104].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +5% damage for every [Burst] on the target (Max 50%)
   PL: [OnSucceedAttack] Obrażenia +5% za każdy punkt efektu [Burst] celu (maks. 50%)
132. [Umiejętność wroga [837105] (ulepszenie 1) — nazwa] 응수
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837105].levelList[level=1].name
   limit: do 40 znaków
   EN: Parry
   PL: Odparowanie
133. [Umiejętność wroga [837105] (ulepszenie 1) — opis] [WinDuel] 합 횟수에 비례하여 피해량이 증가 (합 횟수 1당 +10%. 최대 50%)\n[WinDuel] 다음 턴에 [Agility] 2 얻음\n[DefeatDuel] 다음 턴에 [Binding] 2 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837105].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Agility], [DefeatDuel], [Binding]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste; [DefeatDuel] = [합 패배] / [Clash Lose]; [Binding] = 속박 / Bind
   EN: [WinDuel] Deal more damage based on number of Clashes (+10% damage for every Clash, max 50%)\n[WinDuel] Gain 2 [Agility] next turn\n[DefeatDuel] Gain 2 [Binding] next turn
   PL: [WinDuel] Obrażenia rosną z liczbą starć (+10% za każde, maks. 50%)\n[WinDuel] Zyskuje na następną turę: [Agility] 2\n[DefeatDuel] Zyskuje na następną turę: [Binding] 2
134. [Umiejętność wroga [837105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
135. [Umiejętność wroga [837106] (ulepszenie 1) — nazwa] 데팡시브
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837106].levelList[level=1].name
   limit: do 40 znaków
   EN: Défensive
   PL: Défensive
136. [Umiejętność wroga [837106] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837106].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Agility]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste
   EN: [OnSucceedEvade] Gain 1 [Agility] next turn
   PL: [OnSucceedEvade] Zyskuje na następną turę: [Agility] 1
137. [Umiejętność wroga [837201] (ulepszenie 1) — nazwa] 예쁘게 오려줄게!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837201].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Cut You Up All Pretty!
   PL: Ładnie cię wytnę!
138. [Umiejętność wroga [837201] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 합 위력 +1\n[WhenUse] 자신의 [Laceration] 5 당, 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837201].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], Clash Power +1\n[WhenUse] Coin Power +1 for every 5 [Laceration] on self (max 3)
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: siła starcia +1\n[WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] na sobie (maks. 3)
139. [Umiejętność wroga [837201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
140. [Umiejętność wroga [837201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] ([BloodScissor] 단계 - 1)에 비례하여, 코인 재사용 1회 (최대 2)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodScissor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [OnSucceedAttack] Reuse Coin ([BloodScissor] Stage - 1) times (max 2)
   PL: [OnSucceedAttack] Ponowne użycie monety: (etap [BloodScissor] - 1) razy (maks. 2)
141. [Umiejętność wroga [837202] (ulepszenie 1) — nazwa] 더욱 날카롭게
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837202].levelList[level=1].name
   limit: do 40 znaków
   EN: Even Sharper
   PL: Jeszcze ostrzej
142. [Umiejętność wroga [837202] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 20 소모하여, 소모한 [BloodDinner] 10당 [BloodScissor] 1 얻고 정신력 3 회복.\n- 이 스킬에서 [BloodDinner]을 소모하지 못했으면, [Laceration] 30을 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 합 위력 +1\n[WhenUse] 자신의 [Laceration] 5 당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837202].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodScissor], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume up to 20 [BloodDinner]; gain 1 [BloodScissor] and heal 3 SP for every 10 [BloodDinner] consumed\n- If this unit failed to consume [BloodDinner] with this Skill, gain 30 [Laceration]\n[WhenUse] If target has 6+ [Laceration], Clash Power +1\n[WhenUse] Coin Power +1 for every 5 [Laceration] on self (max 2)
   PL: [WhenUse] Zużywa do 20: [BloodDinner]; za każde 10: [BloodScissor] 1 i +3 pkt Poczytalności.\n- Jeśli nic nie zużyje, zyskuje: [Laceration] 30\n[WhenUse] Jeśli [Laceration] celu co najmniej 6: siła starcia +1\n[WhenUse] Moc monety +1 za każde 5 [Laceration] na sobie (maks. 2)
143. [Umiejętność wroga [837202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
144. [Umiejętność wroga [837202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność wroga [837203] (ulepszenie 1) — nazwa] 싹둑!!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837203].levelList[level=1].name
   limit: do 40 znaków
   EN: SNIP!!
   PL: Ciach!!
146. [Umiejętność wroga [837203] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 30 소모하여, 소모한 [BloodDinner] 10당 [BloodScissor] 1 얻고 정신력 3 회복\n[WhenUse] 대상에게 [LineCutting]이 있으면, 합 위력 +5\n[LineCutting]에게 적중 시마다 정신력 5 회복
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837203].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodScissor], [LineCutting]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [LineCutting] = 재봉 대상 / Sewing Target
   EN: [WhenUse] Consume up to 30 [BloodDinner]; gain 1 [BloodScissor] and heal 3 SP for every 10 [BloodDinner] consumed\n[WhenUse] If target has [LineCutting], Clash Power +5\nHeal 5 SP on every hit against [LineCutting]
   PL: [WhenUse] Zużywa do 30: [BloodDinner]; za każde 10: [BloodScissor] 1 i +3 pkt Poczytalności\n[WhenUse] Jeśli cel ma efekt [LineCutting]: siła starcia +5\nPo każdym trafieniu celu z efektem [LineCutting] odzyskuje 5 pkt Poczytalności
147. [Umiejętność wroga [837203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
148. [Umiejętność wroga [837203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [837203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
150. [Umiejętność wroga [837204] (ulepszenie 1) — nazwa] 너도 같이 오려줄게!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837204].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Cut You Up Too!
   PL: Ciebie też wytnę!
151. [Umiejętność wroga [837204] (ulepszenie 1) — opis] [BeforeAttack] [BloodScissor] 단계에 비례하여 공격 가중치 +1 (최대 2)\n[WhenUse] [BloodDinner]을 최대 30 소모하여, 소모한 [BloodDinner] 10당 [BloodScissor] 1 얻고 정신력 3 회복\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 합 위력 +2
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837204].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [BloodScissor], [WhenUse], [BloodDinner], [Laceration]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed
   EN: [BeforeAttack] Atk Weight +1 for every Stage of [BloodScissor] (max 2)\n[WhenUse] Consume up to 30 [BloodDinner]; gain 1 [BloodScissor] and heal 3 SP for every 10 [BloodDinner] consumed\n[WhenUse] If target has 6+ [Laceration], Clash Power +2
   PL: [BeforeAttack] Waga ataku +1 za etap [BloodScissor] (maks. 2)\n[WhenUse] Zużywa do 30: [BloodDinner]; za każde 10: [BloodScissor] 1 i +3 pkt Poczytalności\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: siła starcia +2
152. [Umiejętność wroga [837204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
153. [Umiejętność wroga [837204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BloodScissorScars] 1 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodScissorScars]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodScissorScars] = 깊게 베인 상처 / Deep Laceration
   EN: [OnSucceedAttack] Inflict 1 [BloodScissorScars] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [BloodScissorScars] 1
154. [Umiejętność wroga [837204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 5 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 5 (licznik +2)
155. [Umiejętność wroga [837205] (ulepszenie 1) — nazwa] 이번에는 네 차례야
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837205].levelList[level=1].name
   limit: do 40 znaków
   EN: Now, It's Your Turn
   PL: Teraz twoja kolej
156. [Umiejętność wroga [837205] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
157. [Umiejętność wroga [837205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność wroga [837205] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BloodScissorScars] 1 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837205].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [837205] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [LineCutting]이 됨
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837205].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [LineCutting]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LineCutting] = 재봉 대상 / Sewing Target
   EN: [OnSucceedAttack] Inflict [LineCutting] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [LineCutting]
160. [Umiejętność wroga [837206] (ulepszenie 1) — nazwa] 사이좋게 오려줄게!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Cut You Together!
   PL: Wytnę was razem!
161. [Umiejętność wroga [837206] (ulepszenie 1) — opis] [BeforeAttack] [BloodScissor] 단계에 비례하여 공격 가중치 +1\n[WhenUse] [BloodDinner]을 최대 100 소모하여, 소모한 [BloodDinner] 10당 [BloodScissor] 1 얻고 정신력 3 회복\n[EndSkill] [BloodScissor] 10 소모
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [BloodScissor], [WhenUse], [BloodDinner], [EndSkill], [Laceration]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [EndSkill] = [공격 종료시] / [Attack End]; [Laceration] = 출혈 / Bleed
   EN: [BeforeAttack] Atk Weight +1 for every Stage of [BloodScissor]\n[WhenUse] Consume up to 100 [BloodDinner]; gain 1 [BloodScissor] and heal 3 SP for every 10 [BloodDinner] consumed\n[WhenUse] If target has 6+ [Laceration], Clash Power +2\n[EndSkill] Consume 10 [BloodScissor]
   PL: [BeforeAttack] Waga ataku +1 za etap [BloodScissor]\n[WhenUse] Zużywa do 100: [BloodDinner]; za każde 10: [BloodScissor] 1 i +3 pkt Poczytalności\n[EndSkill] Zużywa: [BloodScissor] 10
162. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 1, efekt 3 — opis] [WinDuelAttack] 대상의 [Laceration]을 발동시킴 (최대 10). 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate the target's [Laceration] (max 10). The target loses 1 [Laceration] Count
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu (maks. 10). [Laceration] celu: licznik -1
165. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
167. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 2, efekt 3 — opis] [WinDuelAttack] 대상의 [Laceration]을 발동시킴 (최대 10). 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 3, efekt 3 — opis] [WinDuelAttack] 대상의 [Laceration]을 발동시킴 (최대 10). 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [BloodScissor] 단계에 비례하여, 피해량 +40% (최대 120%)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodScissor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [OnSucceedAttack] Deal +40% damage for every [BloodScissor] Stage (max 120%)
   PL: [OnSucceedAttack] Obrażenia +40% za etap [BloodScissor] (maks. 120%)
172. [Umiejętność wroga [837206] (ulepszenie 1) — moneta 4, efekt 2 — opis] [EnemyKill] 이 코인 효과로 처치했다면, 처치한 대상에게 가한 피해량의 50%만큼 회복함.
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837206].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] If this Coin effect killed the target, heal by 50% of the damage dealt against the killed target.
   PL: [EnemyKill] Jeśli zabije efekt tej monety: odzyskuje HP równe 50% obrażeń zadanych zabitemu.
173. [Umiejętność wroga [837207] (ulepszenie 1) — nazwa] 예의에 어긋나잖아!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837207].levelList[level=1].name
   limit: do 40 znaków
   EN: How Discourteous!
   PL: Co za brak manier!
174. [Umiejętność wroga [837207] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] [BloodScissor] 단계에 비례하여, 합 위력 +1 (최대 3)\n[WhenUse] 자신의 [Laceration] 5 당, 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837207].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [BloodScissor], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[WhenUse] Clash Power +1 for every [BloodScissor] Stage (max 3)\n[WhenUse] Coin Power +1 for every 5 [Laceration] on self (max 3)
   PL: [DuelCounter]\n[WhenUse] Siła starcia +1 za etap [BloodScissor] (maks. 3)\n[WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] na sobie (maks. 3)
175. [Umiejętność wroga [837207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4, [Laceration] (licznik +4)
176. [Umiejętność wroga [837208] (ulepszenie 1) — nazwa] 아름답지 않은건 필요없어!!
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837208].levelList[level=1].name
   limit: do 40 znaków
   EN: I Don't Need Ugly Things!!
   PL: Nie potrzebuję brzydkich rzeczy!!
177. [Umiejętność wroga [837208] (ulepszenie 1) — opis] [CantChangeTarget]\n현재 체력 비율이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837208].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantChangeTarget]\nPrioritizes targets with the least HP percentage
   PL: [CantChangeTarget]\nAtakuje najpierw cel z najniższym procentem HP
178. [Umiejętność wroga [837208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 체력이 30%이하면 처치
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If the target is at 30%- HP, kill the target
   PL: [OnSucceedAttack] Jeśli HP celu to 30% lub mniej: zabija go
179. [Umiejętność wroga [837208] (ulepszenie 1) — moneta 1, efekt 2 — opis] [EnemyKill] 처치한 대상의 최대 체력 30%만큼 [BloodDinner] 증가
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837208].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [BloodDinner]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [EnemyKill] Increase [BloodDinner] by 30% of the defeated enemy's max HP
   PL: [EnemyKill] [BloodDinner] rośnie o 30% maks. HP zabitego
180. [Umiejętność wroga [837208] (ulepszenie 1) — moneta 1, efekt 3 — opis] [EnemyKill] 다음 턴에 [Vulnerable] 4 얻음
   źródło: Skills_Abnormality-a1c7p1.json :: dataList[id=837208].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Vulnerable]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Vulnerable] = 취약 / Fragile
   EN: [EnemyKill] gain 4 [Vulnerable] next turn
   PL: [EnemyKill] Zyskuje na następną turę: [Vulnerable] 4

## [a1c7p1] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c7p1
- grupa rozdziału/trybu: `a1c7p1` · plik: `Skills_Enemy-a1c7p1.json`

181. [Umiejętność wroga [9015201] (ulepszenie 1) — nazwa] 경혈식 찌르기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015201].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Stab
   PL: Pchnięcie Twardej Krwi
182. [Umiejętność wroga [9015201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [9015202] (ulepszenie 1) — nazwa] 경혈식 베어내기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Cleave
   PL: Cięcie Twardej Krwi
184. [Umiejętność wroga [9015202] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 8 이상이면, 피해량 +20%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 8+ [Laceration], deal +20% damage
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 8: obrażenia +20%
185. [Umiejętność wroga [9015202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
186. [Umiejętność wroga [9015202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [9015202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration]이 6 이상이면 [HardenedBlood]을 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [HardenedBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [OnSucceedAttack] At 6+ [Laceration], gain 1 [HardenedBlood]
   PL: [OnSucceedAttack] Jeśli [Laceration] wynosi co najmniej 6, zyskuje: [HardenedBlood] 1
188. [Umiejętność wroga [9015202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność wroga [9015202] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8, [BloodScissor] 1 얻음.
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015202].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodScissor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [OnSucceedAttack] Gain 8 [Laceration] and 1 [BloodScissor]
   PL: [OnSucceedAttack] Zyskuje: [Laceration] 8, [BloodScissor] 1.
190. [Umiejętność wroga [9015203] (ulepszenie 1) — nazwa] 경혈식 강화 베어내기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015203].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Powercleave
   PL: Wzmocnione cięcie Twardej Krwi
191. [Umiejętność wroga [9015203] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 기본 위력 +1\n[HardenedBlood]당 피해량 +5% (최대 25%)\n[EndSkill] [HardenedBlood], [BloodScissor] 전부 소모
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015203].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [EndSkill], [BloodScissor]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [EndSkill] = [공격 종료시] / [Attack End]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [WhenUse] If target has 6+ [Laceration], Base Power +1\nDeal +5% damage for every [HardenedBlood] (max 25%)\n[EndSkill] Consume all [HardenedBlood] and [BloodScissor]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc bazowa +1\nObrażenia +5% za każdy punkt efektu [HardenedBlood] (maks. 25%)\n[EndSkill] Zużywa całość: [HardenedBlood], [BloodScissor]
192. [Umiejętność wroga [9015203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +2)
193. [Umiejętność wroga [9015203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])%만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal ([Laceration] on target)% HP (max 20%)
   PL: [OnSucceedAttack] Odzyskuje ([Laceration] celu)% maks. HP (maks. 20%)
194. [Umiejętność wroga [9015204] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015204].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
195. [Umiejętność wroga [9015204] (ulepszenie 1) — opis] [WhenUse] 자신의 [HardenedBlood] 1당, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] Base Power +1 for every [HardenedBlood] on self
   PL: [WhenUse] Moc bazowa +1 za każdy punkt efektu [HardenedBlood] na sobie
196. [Umiejętność wroga [9015204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 2 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 2
197. [Umiejętność wroga [9015301] (ulepszenie 1) — nazwa] 경혈식 쐐기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015301].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Wedge
   PL: Klin Twardej Krwi
198. [Umiejętność wroga [9015301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Umiejętność wroga [9015302] (ulepszenie 1) — nazwa] 경혈식 가르기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Chop
   PL: Rozpłatanie Twardej Krwi
200. [Umiejętność wroga [9015302] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], deal +10% damage
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: obrażenia +10%
201. [Umiejętność wroga [9015302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Umiejętność wroga [9015302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Umiejętność wroga [9015302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration]이 6 이상이면 [HardenedBlood]을 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 187 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [9015302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [9015302] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8, [BloodScissor] 1 얻음.
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [9015303] (ulepszenie 1) — nazwa] 경혈식 강화 가르기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015303].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Powerchop
   PL: Wzmocnione rozpłatanie Twardej Krwi
207. [Umiejętność wroga [9015303] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 횟수가 6 이상이면, 기본 위력 +1\n[HardenedBlood]당 피해량 +5% (최대 25%)\n[EndSkill] [HardenedBlood], [BloodScissor] 전부 소모
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015303].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [EndSkill], [BloodScissor]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [EndSkill] = [공격 종료시] / [Attack End]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [WhenUse] If target has 6+ [Laceration] Count, Base Power +1\nDeal +5% damage for every [HardenedBlood] (max 25%)\n[EndSkill] Consume all [HardenedBlood] and [BloodScissor]
   PL: [WhenUse] Jeśli [Laceration] celu ma licznik co najmniej 6: moc bazowa +1\nObrażenia +5% za każdy punkt efektu [HardenedBlood] (maks. 25%)\n[EndSkill] Zużywa całość: [HardenedBlood], [BloodScissor]
208. [Umiejętność wroga [9015303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [9015303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])%만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [9015304] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015304].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [9015304] (ulepszenie 1) — opis] [WhenUse] 자신의 [HardenedBlood] 1당, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015304].levelList[level=1].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [9015304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Umiejętność wroga [9015401] (ulepszenie 1) — nazwa] 축제야 축제!
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015401].levelList[level=1].name
   limit: do 40 znaków
   EN: It's a Festival, a Festival!
   PL: Festyn, festyn!
214. [Umiejętność wroga [9015401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [9015401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [9015402] (ulepszenie 1) — nazwa] 옷 입혀줄게
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015402].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Dress Up
   PL: Przebierzemy cię
217. [Umiejętność wroga [9015402] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 피해량 +20%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], deal +20% damage
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: obrażenia +20%
218. [Umiejętność wroga [9015402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
219. [Umiejętność wroga [9015402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, [HardenedBlood]을 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [HardenedBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [OnSucceedAttack] If target has 5+ [Laceration], gain 1 [HardenedBlood]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5, zyskuje: [HardenedBlood] 1
220. [Umiejętność wroga [9015403] (ulepszenie 1) — nazwa] 이벤트가 남아있어!
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015403].levelList[level=1].name
   limit: do 40 znaków
   EN: We've an Event for You!
   PL: Jeszcze jedna atrakcja!
221. [Umiejętność wroga [9015403] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 50 소모하여, 소모한 [BloodDinner] 10당 [BloodScissor] 1 얻음\n[WhenUse] 이 스킬에서 [BloodDinner]을 소모하지 못했으면, [Laceration] 5, [HardenedBlood]을 1 얻음.\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015403].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodScissor], [Laceration], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] Consume up to 50 [BloodDinner]; gain 1 [BloodScissor] for every 10 [BloodDinner] consumed\n[WhenUse] If this unit failed to consume [BloodDinner] with this Skill, gain 5 [Laceration] and 1 [HardenedBlood].\n[WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Zużywa do 50: [BloodDinner]; za każde 10: [BloodScissor] 1\n[WhenUse] Jeśli nic nie zużyje, zyskuje: [Laceration] 5, [HardenedBlood] 1.\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
222. [Umiejętność wroga [9015403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [9015403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [9015404] (ulepszenie 1) — nazwa] 재촉하지마
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].name
   limit: do 40 znaków
   EN: Don't Rush Me
   PL: Nie poganiaj mnie
225. [Umiejętność wroga [9015404] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] [BloodScissor]에 비례해서, 합 위력 +1 (최대 3)\n[HardenedBlood]당 피해량 +7% (최대 35%)\n[EndSkill] [HardenedBlood] 전부 소모
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodScissor], [HardenedBlood], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] Clash Power +1 for every [BloodScissor] (max 3)\nDeal +7% damage for every [HardenedBlood] (max 35%)\n[EndSkill] Consume all [HardenedBlood]
   PL: [WhenUse] Jeśli [Laceration] celu co najmniej 5: moc monety +1\n[WhenUse] Siła starcia +1 za każdy punkt efektu [BloodScissor] (maks. 3)\nObrażenia +7% za każdy punkt efektu [HardenedBlood] (maks. 35%)\n[EndSkill] Zużywa całość: [HardenedBlood]
226. [Umiejętność wroga [9015404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Umiejętność wroga [9015404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 8 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 8 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 8
228. [Umiejętność wroga [9015404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [BloodScissor]를 최대 5 소모하여 피해량 (20 * 소모한 [BloodScissor])% 증가 (최대 100%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodScissor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: [OnSucceedAttack] Consume up to 5 [BloodScissor] and deal +(20 * consumed [BloodScissor])% damage (max 100%)
   PL: [OnSucceedAttack] Zużywa do 5: [BloodScissor]; obrażenia +(20 x zużyte)% (maks. 100%)
229. [Umiejętność wroga [9015404] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration] 위력)%만큼 체력 회복 (최대 30%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015404].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal ([Laceration] Potency on target)% HP (max 30%)
   PL: [OnSucceedAttack] Odzyskuje ([Laceration] celu)% maks. HP (maks. 30%)
230. [Umiejętność wroga [9015405] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015405].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [9015405] (ulepszenie 1) — opis] [WhenUse] [BloodScissor] 1 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [HardenedBlood] 3 이상이면 코인 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodScissor], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] At 1+ [BloodScissor], Base Power +1\n[WhenUse] At 3+ [HardenedBlood], Coin Power +1
   PL: [WhenUse] Jeśli [BloodScissor] to 1+: moc bazowa +1\n[WhenUse] Jeśli [HardenedBlood] to 3+: moc monety +1
232. [Umiejętność wroga [9015405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Umiejętność wroga [9015501] (ulepszenie 1) — nazwa] 더 많이 와줘
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015501].levelList[level=1].name
   limit: do 40 znaków
   EN: More, More!
   PL: Więcej, przychodźcie!
234. [Umiejętność wroga [9015501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [9015501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [9015502] (ulepszenie 1) — nazwa] 조금 더 먹을래
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015502].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have Some More
   PL: Zjem jeszcze trochę
237. [Umiejętność wroga [9015502] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015502].levelList[level=1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [9015502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Umiejętność wroga [9015502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, [HardenedBlood]을 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [9015503] (ulepszenie 1) — nazwa] 맛이 기가 막힐거야!
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015503].levelList[level=1].name
   limit: do 40 znaków
   EN: What Heavenly Taste!
   PL: Smak będzie niebiański!
241. [Umiejętność wroga [9015503] (ulepszenie 1) — opis] [WhenUse] 혈찬을 최대 50 소모하여 소모한 혈찬 10당 [BloodScissor] 1 얻음.\n[WhenUse] 이 스킬에서 [BloodDinner]을 소모하지 못했으면, [Laceration] 5, [HardenedBlood]을 1 얻음.\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015503].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodScissor], [BloodDinner], [Laceration], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] Consume up to 50 [BloodDinner]; gain 1 [BloodScissor] for every 10 [BloodDinner] consumed\n[WhenUse] If this unit failed to consume [BloodDinner] with this Skill, gain 5 [Laceration] and 1 [HardenedBlood].\n[WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Zużywa do 50 Krwawej Uczty; za każde 10: [BloodScissor] 1.\n[WhenUse] Jeśli nie zużyje: [BloodDinner], zyskuje: [Laceration] 5, [HardenedBlood] 1.\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
242. [Umiejętność wroga [9015503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność wroga [9015503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [9015504] (ulepszenie 1) — nazwa] 쥐새끼 같은 꼴이구나!
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].name
   limit: do 40 znaków
   EN: You Rat Bastard!
   PL: Wyglądasz jak szczur!
245. [Umiejętność wroga [9015504] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] [BloodScissor]에 비례해서, 합 위력 +1 (최대 3)\n[HardenedBlood]당 피해량 +7% (최대 35%)\n[EndSkill] [HardenedBlood] 전부 소모
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [9015504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [9015504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8
248. [Umiejętność wroga [9015504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [BloodScissor]를 최대 5 소모하여 피해량 (20 * 소모한 [BloodScissor])% 증가 (최대 100%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność wroga [9015504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration] 위력)%만큼 체력 회복 (최대 30%)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Umiejętność wroga [9015505] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015505].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [9015505] (ulepszenie 1) — opis] [WhenUse] [BloodScissor] 1 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [HardenedBlood] 3 이상이면 코인 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015505].levelList[level=1].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność wroga [9015505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność wroga [9015601] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015601].levelList[level=1].name
   limit: do 40 znaków
   EN: Slam
   PL: Grzmotnięcie
254. [Umiejętność wroga [9015601] (ulepszenie 1) — opis] 대상의 [Burst]이 5 이상이면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has 5+ [Burst], deal +10% damage
   PL: Jeśli [Burst] celu wynosi co najmniej 5: obrażenia +10%
255. [Umiejętność wroga [9015601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
256. [Umiejętność wroga [9015601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 1
257. [Umiejętność wroga [9015602] (ulepszenie 1) — nazwa] 상처 짓이기기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015602].levelList[level=1].name
   limit: do 40 znaków
   EN: Crush Wounds
   PL: Miażdżenie ran
258. [Umiejętność wroga [9015602] (ulepszenie 1) — opis] 대상의 [Burst]이 5 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has 5+ [Burst], Base Power +1
   PL: Jeśli [Burst] celu wynosi co najmniej 5: moc bazowa +1
259. [Umiejętność wroga [9015602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
260. [Umiejętność wroga [9015602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [TakeHpHealReduce] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TakeHpHealReduce]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TakeHpHealReduce] = 체력 회복 감소 / HP Healing Down
   EN: [OnSucceedAttack] Inflict 1 [TakeHpHealReduce]
   PL: [OnSucceedAttack] Nakłada: [TakeHpHealReduce] 1
261. [Umiejętność wroga [9015602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]이 5 이상이면, 추가로 [TakeHpHealReduce] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst], [TakeHpHealReduce]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture; [TakeHpHealReduce] = 체력 회복 감소 / HP Healing Down
   EN: [OnSucceedAttack] If target has 5+ [Burst], inflict 1 [TakeHpHealReduce] as well
   PL: [OnSucceedAttack] Jeśli [Burst] celu co najmniej 5, nakłada dodatkowo: [TakeHpHealReduce] 1
262. [Umiejętność wroga [9015603] (ulepszenie 1) — nazwa] 과격한 내려찍기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].name
   limit: do 40 znaków
   EN: Wild Swinging
   PL: Dzikie uderzenie z góry
263. [Umiejętność wroga [9015603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 10 이상이면, 이 스킬로 적중 시 [Burst] 횟수를 소모하지 않음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 10+ [Burst] Count: this Skill does not consume target's [Burst] Count On Hit
   PL: [WhenUse] Jeśli [Burst] celu co najmniej 10: trafienia tej umiejętności nie zużywają licznika [Burst]
264. [Umiejętność wroga [9015603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
265. [Umiejętność wroga [9015603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 1
266. [Umiejętność wroga [9015603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 4
267. [Umiejętność wroga [9015603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]이 10 이상이면, 피해량 +30%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has 10+ [Burst], deal +30% damage
   PL: [OnSucceedAttack] Jeśli [Burst] celu wynosi co najmniej 10: obrażenia +30%
268. [Umiejętność wroga [9015604] (ulepszenie 1) — nazwa] 지혈
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015604].levelList[level=1].name
   limit: do 40 znaków
   EN: Hemostasis
   PL: Tamowanie krwi
269. [Umiejętność wroga [9015604] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration]이 있다면, 자신의 [Laceration] 2 감소 (1 미만으로는 감소하지 않음)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If this unit has [Laceration], lose 2 [Laceration] (does not drop below 1)
   PL: [WhenUse] Jeśli ma efekt [Laceration]: [Laceration] na sobie -2 (nie spada poniżej 1)
270. [Umiejętność wroga [9015701] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015701].levelList[level=1].name
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [9015701] (ulepszenie 1) — opis] 대상의 [Burst] 횟수가 3 이상이면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has 3+ [Burst] Count, deal +10% damage
   PL: Jeśli [Burst] celu ma licznik co najmniej 3: obrażenia +10%
272. [Umiejętność wroga [9015701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
273. [Umiejętność wroga [9015701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [9015702] (ulepszenie 1) — nazwa] 상처 짓이기기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015702].levelList[level=1].name
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [9015702] (ulepszenie 1) — opis] 대상의 [Burst] 횟수가 3 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has 3+ [Burst] Count, Base Power +1
   PL: Jeśli [Burst] celu ma licznik co najmniej 3: moc bazowa +1
276. [Umiejętność wroga [9015702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [9015702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [TakeHpHealReduce] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [9015702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]이 5 이상이면, 추가로 [TakeHpHealReduce] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [9015703] (ulepszenie 1) — nazwa] 과격한 내려찍기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].name
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [9015703] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 10 이상이면, 이 스킬로 적중 시 [Burst] 횟수를 소모하지 않음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [9015703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [9015703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [9015703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [9015703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]이 10 이상이면, 피해량 +30%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [9015704] (ulepszenie 1) — nazwa] 지혈
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015704].levelList[level=1].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [9015704] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration]이 있다면, 자신의 [Laceration] 2 감소(1 미만으로는 감소하지 않음)
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9015704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If this unit has [Laceration], lose 2 [Laceration] (does not drop below 1)
   PL: [WhenUse] Jeśli ma efekt [Laceration]: [Laceration] na sobie -2 (nie spada poniżej 1)
287. [Umiejętność wroga [9016001] (ulepszenie 1) — nazwa] 행패부리기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016001].levelList[level=1].name
   limit: do 40 znaków
   EN: Plain Villainy
   PL: Zwykłe łajdactwo
288. [Umiejętność wroga [9016001] (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 2 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 2
289. [Umiejętność wroga [9016001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
290. [Umiejętność wroga [9016001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 1
291. [Umiejętność wroga [9016001] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량 20% 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016001].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal +20% damage
   PL: [CriticalOnSucceedAttack] Obrażenia +20%
292. [Umiejętność wroga [9016002] (ulepszenie 1) — nazwa] 핍박하기
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016002].levelList[level=1].name
   limit: do 40 znaków
   EN: Bullying
   PL: Gnębienie
293. [Umiejętność wroga [9016002] (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016002].levelList[level=1].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [9016002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [9016002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [9016002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 대상이 [TrulyWeak] 디버프를 가지고 있으면, 피해량 30% 증가
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [TrulyWeak]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [TrulyWeak] = 약자 / The Weak
   EN: [CriticalOnSucceedAttack] If target has [TrulyWeak], deal +30% damage
   PL: [CriticalOnSucceedAttack] Jeśli cel ma efekt [TrulyWeak]: obrażenia +30%
297. [Umiejętność wroga [9016101] (ulepszenie 1) — nazwa] "으르렁.."
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016101].levelList[level=1].name
   limit: do 40 znaków
   EN: "Grrr..."
   PL: “Grrr…”
298. [Umiejętność wroga [9016101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
299. [Umiejętność wroga [9016102] (ulepszenie 1) — nazwa] "크르렁.."
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016102].levelList[level=1].name
   limit: do 40 znaków
   EN: "Krrr..."
   PL: “Wrrr…”
300. [Umiejętność wroga [9016102] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상 있으면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], deal +10% damage
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: obrażenia +10%
301. [Umiejętność wroga [9016102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [9016102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [9016103] (ulepszenie 1) — nazwa] 아니, 그러니까.."으르렁"
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016103].levelList[level=1].name
   limit: do 50 znaków
   EN: Listen, you sod. It's— "Grrrr."
   PL: Nie, znaczy… “Grrr”
304. [Umiejętność wroga [9016103] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Coin Power +1
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
305. [Umiejętność wroga [9016103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [9016103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność wroga [9016103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [9016104] (ulepszenie 1) — nazwa] ...
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016104].levelList[level=1].name
   limit: do 40 znaków
   EN: ...
   PL: …
309. [Umiejętność wroga [9016104] (ulepszenie 1) — opis] [WhenUse] [Protection] 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 1 [Protection]
   PL: [WhenUse] Zyskuje: [Protection] 1
310. [Umiejętność wroga [9016105] (ulepszenie 1) — nazwa] 야, 나 이거 계속 해야돼?
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016105].levelList[level=1].name
   limit: do 40 znaków
   EN: Oi, can we stop now?
   PL: Ej, muszę to dalej robić?
311. [Umiejętność wroga [9016105] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Enemy-a1c7p1.json :: dataList[id=9016105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Enhancement]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WhenUse] Gain 1 [Enhancement] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Enhancement] 1

## [a1c7p1] Pasywka wroga: Passives_Abnormality-a1c7p1
- plik gry: `Passives_Abnormality-a1c7p1.json`

312. [[a1c7p1] Pasywka wroga [837101] — nazwa] 여유로운 기회
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837101].name
   limit: do 40 znaków
   EN: Casual Opportunity
   PL: Swobodna okazja
313. [[a1c7p1] Pasywka wroga [837101] — opis] 턴 시작 시 자신의 속도가 적보다 높으면, [PenetrateDamageUp] 1 얻음
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Turn Start: if this unit's Speed is faster than the target's, gain 1 [PenetrateDamageUp]
   PL: Jeśli na początku tury szybkość jest większa niż wroga, zyskuje: [PenetrateDamageUp] 1
314. [[a1c7p1] Pasywka wroga [837102] — nazwa] 느긋한 숨고르기
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837102].name
   limit: do 40 znaków
   EN: Leisurely Breathing
   PL: Niespieszny oddech
315. [[a1c7p1] Pasywka wroga [837102] — opis] 턴 종료 시 정신력 7 회복\n턴 종료 시 (자신의 [Breath] / 4)만큼 다음 턴에 [Agility] 얻음 (최대 3)
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Turn End: Heal 7 SP\nTurn End: Gain [Agility] equal to ([Breath] on self/4) next turn (max 3)
   PL: Na koniec tury +7 pkt Poczytalności\nNa koniec tury zyskuje na następną: [Agility] ([Breath] / 4, maks. 3)
316. [[a1c7p1] Pasywka wroga [837103] — nazwa] 1:1 대결
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837103].name
   limit: do 40 znaków
   EN: Single Combat
   PL: Pojedynek 1:1
317. [[a1c7p1] Pasywka wroga [837103] — opis] 대상이 흐트러짐 상태일 때, '살뤼'를 사용함
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837103].desc
   limit: do 120 znaków
   EN: Use Salut if the target is Staggered
   PL: Gdy cel jest w przełamaniu, używa umiejętności ‘Salut’
318. [[a1c7p1] Pasywka wroga [837104] — nazwa] 집중 공격
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837104].name
   limit: do 40 znaków
   EN: Focused Attack
   PL: Skupiony Atak
319. [[a1c7p1] Pasywka wroga [837104] — opis] 이전 턴에 공격 성공한 슬롯에 스킬 사용시 누적된 공격 성공 턴 수에 따라 다음과 같은 효과를 얻음.\n이전 턴에 공격하지 못했을 때, 초기화됨.\n- 공격 성공 누적 1턴: 합 위력 +1\n- 공격 성공 누적 2턴: 기본 위력 + 1\n- 공격 성공 누적 3턴: 기본 위력 + 1, 코인 위력 + 1
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837104].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When using a Skill against the same Slot this unit successfully hit last turn, gain the following effects based on the number of consecutive turns it successfully hit the Slot\nResets if this unit failed to attack last turn.\n- 1 Consecutive hit: Clash Power +1\n- 2 Consecutive hits: Base Power +1\n- 3 Consecutive hits: Base Power +1, Coin Power +1
   PL: Przy umiejętności na slot trafiony w poprzedniej turze: efekt wg liczby kolejnych tur z trafieniem.\nBez trafienia w poprzedniej turze reset.\n- 1 tura: siła starcia +1\n- 2 tury: moc bazowa +1\n- 3 tury: moc bazowa +1, moc monety +1
320. [[a1c7p1] Pasywka wroga [837201] — nazwa] 너부터 오려줄게!
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837201].name
   limit: do 40 znaków
   EN: I'll Cut You First!
   PL: Ciebie wytnę pierwszego!
321. [[a1c7p1] Pasywka wroga [837201] — opis] [LineCutting]을 우선 공격함.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LineCutting]
   znaczenie tagów: [LineCutting] = 재봉 대상 / Sewing Target
   EN: Prioritizes [LineCutting].
   PL: Atakuje najpierw cel z efektem [LineCutting].
322. [[a1c7p1] Pasywka wroga [837202] — nazwa] 경혈식 가위
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837202].name
   limit: do 40 znaków
   EN: Hardblood Scissor
   PL: Nożyce Twardej Krwi
323. [[a1c7p1] Pasywka wroga [837202] — opis] 합 승리 시 대상에게 [Laceration]이 있으면, 입힌 체력 피해량의 40%만큼 부위와 본체 체력 회복\n공격 종료 시 체력을 100만큼 회복한 경우, 정신력 10 회복\n파괴 불가 코인의 경우 합 패배 후 적중 시 이 효과는 발동되지 않음.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837202].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Clash Win, if the target has [Laceration], heal this unit's Part & Core by 40% of the HP damage dealt.\nAttack End: If this unit healed at least 100 HP, heal 10 SP\nThis effect does not activate On Hit with an Unbreakable Coin Skill if it loses the Clash.
   PL: Po wygranym starciu z celem z efektem [Laceration] część i Korpus odzyskują 40% zadanych obrażeń HP\nPo ataku przy odzyskanych 100 HP: +10 pkt Poczytalności\nNie działa przy trafieniu Niezniszczalną Monetą po przegranym starciu.
324. [[a1c7p1] Pasywka wroga [837202] — podsumowanie] 출혈 상태인 적 공격시 체력 회복. 체력을 100 회복했으면 정신력도 회복.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837202].summary
   limit: do 120 znaków
   EN: Heal when attacking enemies with Bleed. When this unit heals 100 HP, heal SP as well.
   PL: Atakując wroga z Krwawieniem, leczy HP. Po 100 wyleczonych HP leczy też Poczytalność.
325. [[a1c7p1] Pasywka wroga [837203] — nazwa] 아름답지 않은 건 필요없어!!
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837203].name
   limit: do 40 znaków
   EN: I Don't Need Ugly Things!!
   PL: Nie potrzebuję brzydkich rzeczy!!
326. [[a1c7p1] Pasywka wroga [837203] — opis] 적 중에서 전체 체력의 30%만큼 남은 적이 있다면, '아름답지 않은 건 필요없어!!'스킬을 사용함.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837203].desc
   limit: do 120 znaków
   EN: If there are any enemies with 30% or less HP, use 'I Don't Need Ugly Things!!' Skill.
   PL: Jeśli jest wróg z HP 30% lub mniej, używa umiejętności ‘Nie potrzebuję brzydkich rzeczy!!’.
327. [[a1c7p1] Pasywka wroga [837204] — nazwa] 아직 끝나지 않았어
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837204].name
   limit: do 40 znaków
   EN: It's Not Over Yet
   PL: To jeszcze nie koniec
328. [[a1c7p1] Pasywka wroga [837204] — opis] 자신의 전체 체력의 40%가 남았을 때, 패턴 변경\n패턴 변경 시, 매 턴마다 [Laceration] 10, [BloodScissor] 2를 얻음.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837204].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodScissor]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: Gains a new pattern at 40% of this unit's max HP\nUpon pattern change, gain 10 [Laceration] and 2 [BloodScissor].
   PL: Przy 40% maks. HP zmienia schemat\nPo zmianie co turę zyskuje: [Laceration] 10, [BloodScissor] 2.
329. [[a1c7p1] Pasywka wroga [837205] — nazwa] 혈찬
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837205].name
   limit: do 40 znaków
   EN: Bloodfeast
   PL: Krwawa uczta
330. [[a1c7p1] Pasywka wroga [837205] — opis] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피가 더욱 드러난다.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837205].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will rise above the surface.
   PL: Gdy jest w walce lub na liście wrogów, od 1. tury [BloodDinner] rośnie o obrażenia od efektu [Laceration] wszystkich postaci.\nGdy wejdzie do walki, mocniej ujawnia się uśpiona krew rozlana po polu bitwy.
331. [[a1c7p1] Pasywka wroga [837206] — nazwa] 피를 머금은 가위
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837206].name
   limit: do 40 znaków
   EN: Bloodsteeped Scissors
   PL: Nożyce nasiąknięte krwią
332. [[a1c7p1] Pasywka wroga [837206] — opis] 전투 시작 시, [BloodScissor]을 10 얻음\n- [BloodScissor]이 1 미만으로 감소하지 않음\n- [BloodScissor]이 10 이상이면, [BloodScissorTwo] 로 전환됨.\n- [BloodScissor]이 20 이상이면, [BloodScissorThree] 로 전환됨\n[BloodScissor]이 소모되어, 부족해지면 이전 단계가 됨
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837206].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [BloodScissor], [BloodScissorTwo], [BloodScissorThree]
   znaczenie tagów: [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [BloodScissorTwo] = 핏빛 가위날 II / Blood-tinged Scissorblades II; [BloodScissorThree] = 핏빛 가위날 III / Blood-tinged Scissorblades III
   EN: Combat Start: gain 10 [BloodScissor]\n- [BloodScissor] cannot drop below 1\n- At 10+ [BloodScissor], convert them to [BloodScissorTwo].\n- At 20+ [BloodScissor], convert them to [BloodScissorThree].\nIf this unit consumes [BloodScissor] and drops below the above thresholds, convert them accordingly.
   PL: Na początku walki zyskuje: [BloodScissor] 10\n- [BloodScissor] nie spada poniżej 1\n- Przy 10+ przechodzi w: [BloodScissorTwo]\n- Przy 20+ przechodzi w: [BloodScissorThree]\nPo zużyciu [BloodScissor] przy niedoborze wraca poprzedni etap
333. [[a1c7p1] Pasywka wroga [837207] — nazwa] 굶주림과 노쇠
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837207].name
   limit: do 40 znaków
   EN: Starved and Withered
   PL: Głód i Zgrzybiałość
334. [[a1c7p1] Pasywka wroga [837207] — opis] 전투 시작 시, [StarvingBarberTwo] 얻음
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837207].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StarvingBarberTwo]
   znaczenie tagów: [StarvingBarberTwo] = 노쇠 / Withered
   EN: Combat Start: gain [StarvingBarberTwo]
   PL: Na początku walki zyskuje: [StarvingBarberTwo]
335. [[a1c7p1] Pasywka wroga [837208] — nazwa] 피... 피... 피...!
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837208].name
   limit: do 40 znaków
   EN: Blood... Blood... Blood...!
   PL: Krew… krew… krew…!
336. [[a1c7p1] Pasywka wroga [837208] — opis] 턴 종료 시 패닉 상태면, 다음 턴 시작 시 패닉 상태를 해제하고, 정신력이 0으로 초기화 됨.\n패닉 상태가 해제될 때\n- [BloodDinner]을 30 소모하여 다음 턴에 [Enhancement] 2,  [BloodScissor]을 1 얻고, 정신력 20 회복.\n- [BloodDinner]을 소모하지 못했으면, [Laceration]을 30 얻고, [Laceration]로 인한 피해를 즉시 발동시킨 후, [Laceration] 횟수가 3 감소함. 이후 다음 턴에 [Enhancement] 2, [AttackDmgUp] 2를 얻고, 정신력 20 회복.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837208].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [Enhancement], [BloodScissor], [Laceration], [AttackDmgUp]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Enhancement] = 공격 위력 증가 / Attack Power Up; [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades; [Laceration] = 출혈 / Bleed; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If Panicked, recover from Panic at the next Turn Start and reset SP to 0.\nWhen recovering from Panic:\n- Consume 30 [BloodDinner] to gain 2 [Enhancement] and 1 [BloodScissor] next turn, and heal 20 SP.\n- If this unit failed to consume [BloodDinner], gain 30 [Laceration], immediately take the damage from [Laceration], then lose 3 [Laceration] Count. Then, gain 2 [Enhancement], 2 [AttackDmgUp], and heal 20 SP next turn.
   PL: Panika na koniec tury ustaje na początku następnej, a Poczytalność wraca do 0.\nGdy panika ustaje:\n- Zużywa 30: [BloodDinner]; na następną turę [Enhancement] 2, [BloodScissor] 1; +20 pkt Poczytalności.\n- Jeśli nie zużyje: [Laceration] 30, obrażenia od [Laceration] od razu, licznik -3, na następną turę [Enhancement] 2, [AttackDmgUp] 2; +20 pkt Poczytalności.
337. [[a1c7p1] Pasywka wroga [9999997] — nazwa] 패닉 회복
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=9999997].name
   limit: do 40 znaków
   EN: Panic Recovery
   PL: Wyjście z paniki
338. [[a1c7p1] Pasywka wroga [9999997] — opis] 턴 종료 시 패닉 상태라면 정신력이 0이됨.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=9999997].desc
   limit: do 120 znaków
   EN: Turn End: if in Panic, reset SP to 0.
   PL: Jeśli na koniec tury trwa panika, Poczytalność wraca do 0.
339. [[a1c7p1] Pasywka wroga [9999996] — nazwa] 패닉 변경 불가
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=9999996].name
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała Panika
340. [[a1c7p1] Pasywka wroga [9999996] — opis] 패닉 유형을 변경하는 버프 획득 시, 패닉 유형이 변경되지 않음. 대신 정신력이 없는 대상에게 부여되는 효과가 부여됨
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=9999996].desc
   limit: do 240 znaków
   EN: This unit's Panic Type does not change when inflicted with an effect that changes Panic Types. Instead, this unit is inflicted with an effect that is inflicted against Non-SP Units.
   PL: Przy zyskaniu wzmocnienia zmieniającego typ paniki typ się nie zmienia, lecz nakładany jest efekt przeznaczony dla celów bez Poczytalności

## [a1c7p1] Pasywka wroga: Passives_Enemy-a1c7p1
- plik gry: `Passives_Enemy-a1c7p1.json`

341. [[a1c7p1] Pasywka wroga [9015206] — nazwa] 굶주림과 노쇠
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015206].name
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [[a1c7p1] Pasywka wroga [9015206] — opis] 전투 시작 시, [StarvingBarberOne] 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015206].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StarvingBarberOne]
   znaczenie tagów: [StarvingBarberOne] = 노쇠 / Withered
   EN: Gain [StarvingBarberOne] at the start of the Encounter
   PL: Na początku walki zyskuje: [StarvingBarberOne]
343. [[a1c7p1] Pasywka wroga [9015202] — nazwa] 노쇠
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015202].name
   limit: do 40 znaków
   EN: Withered
   PL: Zgrzybiałość
344. [[a1c7p1] Pasywka wroga [9015202] — opis] 턴 시작 시 [Laceration]이 있는 대상이 없으면, 속도 최댓값 -2 (아군, 적군 전부 포함)
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Turn Start: if no one has [Laceration], Min Speed -2 (checks both allies & enemies)
   PL: Jeśli na początku tury nikt nie ma efektu [Laceration], minimalna szybkość -2 (dotyczy sojuszników i wrogów)
345. [[a1c7p1] Pasywka wroga [9015203] — nazwa] 흡혈
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015203].name
   limit: do 40 znaków
   EN: Bloodsucking
   PL: Wysysanie krwi
346. [[a1c7p1] Pasywka wroga [9015203] — opis] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015203].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Hit, if the target has [Laceration], heal by 15% of damage dealt
   PL: Jeśli przy trafieniu atakiem cel ma efekt [Laceration], odzyskuje HP równe 15% zadanych obrażeń
347. [[a1c7p1] Pasywka wroga [9015204] — nazwa] 혈액 경화
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015204].name
   limit: do 40 znaków
   EN: Blood Coagulation
   PL: Krzepnięcie krwi
348. [[a1c7p1] Pasywka wroga [9015204] — opis] 공격 종료시 대상의 [Laceration]이 8 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [HardenedBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: Attack End: If the target has 8+ [Laceration], gain 1 [HardenedBlood]
   PL: Po ataku, jeśli [Laceration] celu wynosi co najmniej 8, zyskuje: [HardenedBlood] 1
349. [[a1c7p1] Pasywka wroga [9015205] — nazwa] 핏빛 가위날
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015205].name
   limit: do 40 znaków
   EN: Blood-tinged Scissorblades
   PL: Krwawe ostrza nożyc
350. [[a1c7p1] Pasywka wroga [9015205] — opis] [BloodScissor]이 1 이상이면, 가위의 날이 강화됨.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015205].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloodScissor]
   znaczenie tagów: [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: At 1+ [BloodScissor], enhance the blades of the scissor.
   PL: Jeśli [BloodScissor] wynosi co najmniej 1, ostrza nożyc zostają wzmocnione.
351. [[a1c7p1] Pasywka wroga [9015207] — nazwa] 피주머니
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015207].name
   limit: do 40 znaków
   EN: Bloodbag
   PL: Bukłak Krwi
352. [[a1c7p1] Pasywka wroga [9015207] — opis] 피격 시 자신의 [Laceration] 횟수 1 증가.\n체력이 20% 감소할 때마다 [HardenedBlood] 1 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015207].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [HardenedBlood], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [BloodDinner] = 혈찬 / Bloodfeast
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30
   PL: Po przyjęciu ciosu [Laceration] na sobie: licznik +1.\nZa każde 20% utraconego HP zyskuje: [HardenedBlood] 1.\nJeśli wśród sojuszników lub wrogów jest Krwiopijca, po śmierci [BloodDinner] rośnie o 30
353. [[a1c7p1] Pasywka wroga [9015401] — nazwa] 흡혈
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015401].name
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [[a1c7p1] Pasywka wroga [9015401] — opis] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 20%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Hit, if the target has [Laceration], heal by 20% of damage dealt
   PL: Jeśli przy trafieniu atakiem cel ma efekt [Laceration], odzyskuje HP równe 20% zadanych obrażeń
355. [[a1c7p1] Pasywka wroga [9015402] — nazwa] 혈액 경화
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015402].name
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [[a1c7p1] Pasywka wroga [9015402] — opis] 공격 종료시 대상의 [Laceration]이 5 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015402].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [HardenedBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: Attack End: If the target has 5+ [Laceration], gain 1 [HardenedBlood]
   PL: Po ataku, jeśli [Laceration] celu wynosi co najmniej 5, zyskuje: [HardenedBlood] 1
357. [[a1c7p1] Pasywka wroga [9015403] — nazwa] 피의 갈증
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015403].name
   limit: do 40 znaków
   EN: Thirst for Blood
   PL: Pragnienie krwi
358. [[a1c7p1] Pasywka wroga [9015403] — opis] - [Laceration]이 부여된 대상을 우선적으로 공격\n- 턴 종료 시 이번 턴에 피해를 주지 못한 경우, 다음 턴에 취약 2, 공격 레벨 증가 2를 얻음\n- 턴 종료 시 이번 턴에 피해를 줬다면,정신력 5 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015403].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vulnerable]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile
   EN: - Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 Offense Level Up next turn\n- Turn End: if this unit dealt damage this turn, heal 5 SP
   PL: - Atakuje najpierw cele z efektem [Laceration]\n- Jeśli na koniec tury nie zadaje w niej obrażeń, zyskuje na następną turę: Podatność 2, Wzrost Poziomu Ataku 2\n- Jeśli na koniec tury zadaje w niej obrażenia, odzyskuje 5 pkt Poczytalności
359. [[a1c7p1] Pasywka wroga [9015404] — nazwa] 혈찬
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015404].name
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [[a1c7p1] Pasywka wroga [9015404] — opis] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피를 드러낸다.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015404].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will surface.
   PL: Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [BloodDinner] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Laceration].\nGdy ta postać pojawia się w walce, odsłania utajoną krew rozproszoną po polu bitwy.
361. [[a1c7p1] Pasywka wroga [9015405] — nazwa] 핏빛 가위날
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015405].name
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [[a1c7p1] Pasywka wroga [9015405] — opis] [BloodScissor]이 2 이상이면, 가위의 날이 강화됨.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015405].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloodScissor]
   znaczenie tagów: [BloodScissor] = 핏빛 가위날 / Blood-tinged Scissorblades
   EN: At 2+ [BloodScissor], enhance the blades of the scissor.
   PL: Jeśli [BloodScissor] wynosi co najmniej 2, ostrza nożyc zostają wzmocnione.
363. [[a1c7p1] Pasywka wroga [9015601] — nazwa] 혈귀 사냥꾼
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015601].name
   limit: do 40 znaków
   EN: Bloodfiend Hunter
   PL: Łowca Krwiopijców
364. [[a1c7p1] Pasywka wroga [9015601] — opis] 대상이 <혈귀>, <피주머니>면 피해량 +10%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015601].desc
   limit: do 120 znaków
   EN: If the target is a <Bloodfiend> or a <Bloodbag>, deal +10% damage
   PL: Jeśli cel to <Krwiopijca> lub <Bukłak Krwi>, obrażenia +10%
365. [[a1c7p1] Pasywka wroga [9015602] — nazwa] 과격한 사냥법
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015602].name
   limit: do 50 znaków
   EN: Aggressive Hunting Techniques
   PL: Agresywne techniki łowieckie
366. [[a1c7p1] Pasywka wroga [9015602] — opis] 적에게 공격 스킬 적중 시 10% 확률로 [Burst] 횟수 2 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015602].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: When hitting an enemy with an Attack Skill, 10% chance to inflict +2 [Burst] Count
   PL: Przy trafieniu wroga umiejętnością ataku 10% szans: [Burst] (licznik +2)
367. [[a1c7p1] Pasywka wroga [9015603] — nazwa] 대 혈귀전용 망치
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015603].name
   limit: do 40 znaków
   EN: Anti-Bloodfiend Hammer
   PL: Młot na Krwiopijców
368. [[a1c7p1] Pasywka wroga [9015603] — opis] 스킬 사용 시, 대상의 [Burst]이 10 이상이면, 스킬에서 [Burst]을 부여하는 대신 피해량이 30% 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015603].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: On Skill use, if the target has 10+ [Burst], deal +30% damage instead of inflicting [Burst] with this unit's Skills
   PL: Jeśli przy użyciu umiejętności [Burst] celu wynosi co najmniej 10, umiejętność zamiast nakładać [Burst] zadaje o 30% większe obrażenia
369. [[a1c7p1] Pasywka wroga [9015604] — nazwa] 지혈제
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015604].name
   limit: do 40 znaków
   EN: Styptics
   PL: Środki hemostatyczne
370. [[a1c7p1] Pasywka wroga [9015604] — opis] 턴 종료시, 자신에게 [Laceration]이 있으면 [Laceration] 횟수 1 감소
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015604].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Turn End: if this unit has [Laceration], lose 1 [Laceration] Count
   PL: Jeśli na koniec tury ma na sobie efekt [Laceration]: [Laceration] licznik -1
371. [[a1c7p1] Pasywka wroga [9016001] — nazwa] 약자 표식
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016001].name
   limit: do 40 znaków
   EN: Weakling Mark
   PL: Piętno słabeusza
372. [[a1c7p1] Pasywka wroga [9016001] — opis] 합 승리시, 대상에게 [TrulyWeak] 디버프를 부여함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TrulyWeak]
   znaczenie tagów: [TrulyWeak] = 약자 / The Weak
   EN: On Clash Win, inflict [TrulyWeak]
   PL: Po wygranym starciu nakłada na cel negatywny efekt [TrulyWeak]
373. [[a1c7p1] Pasywka wroga [9016002] — nazwa] 악의 무리
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016002].name
   limit: do 40 znaków
   EN: The Wicked Caitiffs
   PL: Banda nikczemników
374. [[a1c7p1] Pasywka wroga [9016002] — opis] 약자를 괴롭히는 것을 좋아함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016002].desc
   limit: do 120 znaków
   EN: Loves bullying the weak
   PL: Lubi znęcać się nad słabymi
375. [[a1c7p1] Pasywka wroga [9016003] — nazwa] 비열함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016003].name
   limit: do 40 znaków
   EN: Bullies
   PL: Podłość
376. [[a1c7p1] Pasywka wroga [9016003] — opis] [TrulyWeak] 디버프를 가진 적을 공격할 때, 합 위력 1 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TrulyWeak]
   znaczenie tagów: [TrulyWeak] = 약자 / The Weak
   EN: Clash Power +1 when attacking an enemy with [TrulyWeak]
   PL: Przy ataku wroga z negatywnym efektem [TrulyWeak] siła starcia +1
377. [[a1c7p1] Pasywka wroga [9016101] — nazwa] 시시하지 않은 전투
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016101].name
   limit: do 50 znaków
   EN: An Encounter of Moderate Difficulty
   PL: Niebanalna walka
378. [[a1c7p1] Pasywka wroga [9016101] — opis] 이 캐릭터가 가하는 피해량 +15%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016101].desc
   limit: do 120 znaków
   EN: Deals +15% damage
   PL: Obrażenia zadawane przez tę postać +15%
379. [[a1c7p1] Pasywka wroga [9016102] — nazwa] 사람까지 잡아먹는 곰
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016102].name
   limit: do 40 znaków
   EN: The Man-eating Bear
   PL: Niedźwiedź ludojad
380. [[a1c7p1] Pasywka wroga [9016102] — opis] 현재 체력이 최대 체력의 50% 이하인 대상에게 가하는 피해량 +25%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016102].desc
   limit: do 120 znaków
   EN: Deal +25% damage against targets with 50%- HP
   PL: Obrażenia zadawane celom z najwyżej 50% maks. HP +25%
381. [[a1c7p1] Pasywka wroga [9016103] — nazwa] 무시무시함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016103].name
   limit: do 40 znaków
   EN: Big & Scary
   PL: Straszliwość
382. [[a1c7p1] Pasywka wroga [9016103] — opis] 합 진행 시 대상의 정신력이 1 감소할 수도 있음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016103].desc
   limit: do 120 znaków
   EN: In a Clash, the opponent just might lose 1 SP, maybe
   PL: W starciu Poczytalność celu może zmaleć o 1

## [a1c7p2] Wróg / część: Enemies-a1c7p2
- plik gry: `Enemies-a1c7p2.json`

383. [[a1c7p2] Wróg / część [90173] — nazwa] 괴로운 행렬의 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90173].name
   limit: do 50 znaków
   EN: Bloodbag of the Painful Parade
   PL: Bukłak Krwi z Bolesnego Pochodu
384. [[a1c7p2] Wróg / część [90173] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90173].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [[a1c7p2] Wróg / część [90174] — nazwa] 뒤따르는 행렬의 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90174].name
   limit: do 40 znaków
   EN: Bloodbag of the Rear Parade
   PL: Bukłak Krwi z Ogona Pochodu
386. [[a1c7p2] Wróg / część [90174] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90174].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [[a1c7p2] Wróg / część [90175] — nazwa] 행복한 행렬의 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=90175].name
   limit: do 50 znaków
   EN: Bloodfiend of the Happy Parade
   PL: Krwiopijca ze Szczęśliwego Pochodu
388. [[a1c7p2] Wróg / część [90175] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90175].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [[a1c7p2] Wróg / część [90176] — nazwa] 즐거운 행렬의 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=90176].name
   limit: do 50 znaków
   EN: Bloodfiend of the Joyful Parade
   PL: Krwiopijca z Radosnego Pochodu
390. [[a1c7p2] Wróg / część [90176] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90176].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [[a1c7p2] Wróg / część [8381] — nazwa] 돌시네아
   źródło: Enemies-a1c7p2.json :: dataList[id=8381].name
   limit: do 40 znaków
   EN: Dulcinea
   PL: Dulcynea
392. [[a1c7p2] Wróg / część [8381] — opis] 보스
   źródło: Enemies-a1c7p2.json :: dataList[id=8381].desc
   limit: do 120 znaków
   EN: Boss
   PL: Boss
393. [[a1c7p2] Wróg / część [90158] — nazwa] 전락한 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90158].name
   limit: do 40 znaków
   EN: Disgraced Bloodbag
   PL: Upadły Bukłak Krwi
394. [[a1c7p2] Wróg / część [90158] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90158].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [[a1c7p2] Wróg / część [90159] — nazwa] 절망하는 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90159].name
   limit: do 40 znaków
   EN: Despairing Bloodbag
   PL: Zrozpaczony Bukłak Krwi
396. [[a1c7p2] Wróg / część [90159] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90159].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [[a1c7p2] Wróg / część [8384] — nazwa] 괴로운 행렬의 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=8384].name
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [[a1c7p2] Wróg / część [8384] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8384].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [[a1c7p2] Wróg / część [8385] — nazwa] 뒤따르는 행렬의 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=8385].name
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [[a1c7p2] Wróg / część [8385] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8385].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
401. [[a1c7p2] Wróg / część [8386] — nazwa] 행복한 행렬의 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=8386].name
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [[a1c7p2] Wróg / część [8386] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8386].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [[a1c7p2] Wróg / część [8387] — nazwa] 즐거운 행렬의 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=8387].name
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [[a1c7p2] Wróg / część [8387] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8387].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [[a1c7p2] Wróg / część [8382] — nazwa] 전락한 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=8382].name
   (powtórzenie elementu 393 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [[a1c7p2] Wróg / część [8382] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8382].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [[a1c7p2] Wróg / część [8383] — nazwa] 절망하는 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=8383].name
   (powtórzenie elementu 395 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [[a1c7p2] Wróg / część [8383] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8383].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [[a1c7p2] Wróg / część [90169] — nazwa] 으스스한 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90169].name
   limit: do 40 znaków
   EN: Eerie Bloodbag
   PL: Upiorny Bukłak Krwi
410. [[a1c7p2] Wróg / część [90169] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90169].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [[a1c7p2] Wróg / część [90170] — nazwa] 섬뜩한 피주머니
   źródło: Enemies-a1c7p2.json :: dataList[id=90170].name
   limit: do 40 znaków
   EN: Sinister Bloodbag
   PL: Złowrogi Bukłak Krwi
412. [[a1c7p2] Wróg / część [90170] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90170].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [[a1c7p2] Wróg / część [90171] — nazwa] 회개 못한 유령 역할 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=90171].name
   limit: do 60 znaków
   EN: "Ghost" Bloodfiend of Failed Penitence
   PL: Krwiopijca “Duch” Bez Skruchy
414. [[a1c7p2] Wróg / część [90171] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90171].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [[a1c7p2] Wróg / część [90172] — nazwa] 기도하는 유령 역할 혈귀
   źródło: Enemies-a1c7p2.json :: dataList[id=90172].name
   limit: do 50 znaków
   EN: "Ghost" Bloodfiend of Prayers
   PL: Krwiopijca “Duch” Modlitwy
416. [[a1c7p2] Wróg / część [90172] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=90172].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [[a1c7p2] Wróg / część [8389] — nazwa] 하얀 달의 기사
   źródło: Enemies-a1c7p2.json :: dataList[id=8389].name
   limit: do 40 znaków
   EN: The Knight of the White Moon
   PL: Rycerz Białego Księżyca
418. [[a1c7p2] Wróg / część [8389] — opis] 잡몹
   źródło: Enemies-a1c7p2.json :: dataList[id=8389].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c7p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c7p2
- grupa rozdziału/trybu: `a1c7p2` · plik: `Skills_Abnormality-a1c7p2.json`

419. [Umiejętność wroga [838101] (ulepszenie 1) — nazwa] 걸음은 우아하게...
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838101].levelList[level=1].name
   limit: do 40 znaków
   EN: Walk With Grace...
   PL: Krok pełen gracji…
420. [Umiejętność wroga [838101] (ulepszenie 1) — opis] 흐트러지지 않은 아군을 우선으로 지정하며, 대상이 아군이면 합 위력 +10, 피해량이 항상 0으로 고정\n대상의 [Laceration] 3당 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838101].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Prioritize an unstaggered ally. If the target is an ally, gain Clash Power +10, and fix the damage to 0 at all times\nClash Power +1 for every 3 [Laceration] on the target (max 3)
   PL: Najpierw wyznacza sojuszników bez przełamania; wobec sojusznika siła starcia +10, a obrażenia zawsze wynoszą 0\nZa każde 3 pkt efektu [Laceration] celu: siła starcia +1 (maks. 3)
421. [Umiejętność wroga [838101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여\n- 대상이 아군이면 이 효과를 대신하여 다음 턴까지 [AttackUp] 3 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] Inflict 3 [Laceration]\n- If the target is an ally, replace this effect with 3 [AttackUp] until next turn
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3\n- Jeśli celem jest sojusznik, zamiast tego do następnej tury nakłada: [AttackUp] 3
422. [Umiejętność wroga [838102] (ulepszenie 1) — nazwa] 몸짓은 아름답게...
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838102].levelList[level=1].name
   limit: do 40 znaków
   EN: Move With Beauty...
   PL: Ruchy pełne piękna…
423. [Umiejętność wroga [838102] (ulepszenie 1) — opis] 흐트러지지 않은 아군을 우선으로 지정하며, 대상이 아군이면 합 위력 +10, 피해량이 항상 0으로 고정\n대상의 [Laceration] 3당 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838102].levelList[level=1].desc
   (powtórzenie elementu 420 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność wroga [838102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가\n- 대상이 아군이면 이 효과를 대신하여 다음 턴까지 [DefenseUp] 3 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count\n- If the target is an ally, replace this effect with 3 [DefenseUp] until next turn
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)\n- Jeśli celem jest sojusznik, zamiast tego do następnej tury nakłada: [DefenseUp] 3
425. [Umiejętność wroga [838103] (ulepszenie 1) — nazwa] 관객을 향해 손짓해...
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].name
   limit: do 50 znaków
   EN: Beckon the Audience Hither...
   PL: Skiń na widownię…
426. [Umiejętność wroga [838103] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever] 5 또는 대상의 [Laceration] 6당 최종 위력 +1 (최대 4)\n[WhenUse] [BloodDinner]이 15 미만이면, [Laceration] 15를 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소 (체력이 10% 미만이면 [Laceration], [Laceration] 횟수를 얻는 효과만 발동)\n[EndSkill] [BloodDinner] 15 소모
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [Laceration], [BloodDinner], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Final Power +1 for every 5 [FestivalFever] on self or every 6 [Laceration] on the target (max 4)\n[WhenUse] At less than 15 [BloodDinner], gain 15 [Laceration] and immediately trigger it once, then reduce [Laceration] Count by 1 (at less than 10% HP, activate only the part of this effect where this unit gains [Laceration] Potency and Count)\n[EndSkill] Consume 15 [BloodDinner]
   PL: [WhenUse] Za każde 5 pkt efektu [FestivalFever] na sobie lub 6 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 4)\n[WhenUse] Jeśli [BloodDinner] jest poniżej 15, zyskuje: [Laceration] 15, od razu wywołuje ten efekt (1 raz), po czym licznik -1 (przy HP poniżej 10% tylko zyskuje [Laceration] i licznik)\n[EndSkill] Zużywa: [BloodDinner] 15
427. [Umiejętność wroga [838103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 6당 [AttackUp] 1, [DefenseUp] 1 얻음 (각각 최대 3)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [AttackUp], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 1 [AttackUp] and 1 [DefenseUp] for every 6 [Laceration] on the target (max 3 of each)
   PL: [OnSucceedAttack] Za każde 6 pkt efektu [Laceration] celu zyskuje: [AttackUp] 1, [DefenseUp] 1 (maks. 3 każdego)
428. [Umiejętność wroga [838103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [Umiejętność wroga [838103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [WinDuelAttack] [Laceration] 횟수 5 증가
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Inflict +5 [Laceration] Count
   PL: [WinDuelAttack] [Laceration]: licznik +5
430. [Umiejętność wroga [838103] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BloomingThorns] 3 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838103].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloomingThorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [OnSucceedAttack] Gain 3 [BloomingThorns]
   PL: [OnSucceedAttack] Zyskuje: [BloomingThorns] 3
431. [Umiejętność wroga [838104] (ulepszenie 1) — nazwa] 환상의 퍼레이드
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838104].levelList[level=1].name
   limit: do 40 znaków
   EN: Parade of Wonders
   PL: Parada cudów
432. [Umiejętność wroga [838104] (ulepszenie 1) — opis] [CantIdentify]\n메인 타겟은 적, 서브 타겟은 아군을 우선으로 지정하며, 대상이 아군이면 합 위력 +10, 피해량이 항상 0으로 고정\n[WhenUse] 자신의 [BloodDinner_Accumulation] 20당 합 위력 +1 (최대 10)\n[WhenUse] [BloodDinner]이 25 미만이면, [Laceration] 25를 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소 (체력이 10% 미만이면 [Laceration], [Laceration] 횟수를 얻는 효과만 발동)\n[EndSkill] [BloodDinner] 25 소모\n[EndBattle] [FestivalFever]를 전부 소모
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838104].levelList[level=1].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [BloodDinner_Accumulation], [BloodDinner], [Laceration], [EndSkill], [EndBattle], [FestivalFever]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [BloodDinner_Accumulation] = 누적 소모 혈찬 / Bloodfeast Consumed; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [EndBattle] = [턴 종료 시] / [Turn End]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [CantIdentify]\nPrioritizes enemies for its main target, and prioritizes allies for its sub-targets. If the target is an ally, Clash Power +10 and always fix the damage to 0.\n[WhenUse] Clash Power +1 for every 20 [BloodDinner_Accumulation] by this unit (max 10)\n[WhenUse] At less than 25 [BloodDinner], gain 25 [Laceration], immediately trigger it once, then lose 1 [Laceration] Count (at less than 10% HP, activate only the part of this effect where this unit gains [Laceration] Potency and Count)\n[EndSkill] Consume 25 [BloodDinner]\n[EndBattle] Consume all [FestivalFever]
   PL: [CantIdentify]\nGłówny cel to najpierw wróg, poboczne to najpierw sojusznicy; wobec sojusznika siła starcia +10, a obrażenia zawsze wynoszą 0\n[WhenUse] Za każde 20 pkt efektu [BloodDinner_Accumulation] na sobie: siła starcia +1 (maks. 10)\n[WhenUse] Jeśli [BloodDinner] jest poniżej 25, zyskuje: [Laceration] 25, od razu wywołuje ten efekt (1 raz), po czym licznik -1 (przy HP poniżej 10% tylko zyskuje [Laceration] i licznik)\n[EndSkill] Zużywa: [BloodDinner] 25\n[EndBattle] Zużywa całość: [FestivalFever]
433. [Umiejętność wroga [838104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [FestivalFever]에 비례하여 다음 턴까지 [AttackUp] 1, [DefenseUp] 1 부여 ([FestivalFever] 3당 1 부여, 각각 최대 3)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FestivalFever], [AttackUp], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FestivalFever] = 축제의 열기 / Festive Fever; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Inflict 1 [AttackUp] and [DefenseUp] until next turn based on [FestivalFever] (1 per 3 [FestivalFever], max 3 of each)
   PL: [OnSucceedAttack] Do następnej tury nakłada: [AttackUp] 1, [DefenseUp] 1 za każde 3 pkt efektu [FestivalFever] celu (maks. 3 każdego)
434. [Umiejętność wroga [838104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [Umiejętność wroga [838104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가\n- 대상이 아군이면 이 효과를 대신하여 [BloomingThorns] 5 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration], [BloomingThorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count\n- If the target is an ally, replace this effect with 5 [BloomingThorns]
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)\n- Jeśli celem jest sojusznik, zamiast tego nakłada: [BloomingThorns] 5
436. [Umiejętność wroga [838105] (ulepszenie 1) — nazwa] 퍼레이드는 영원히 반복될거야
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].name
   limit: do 50 znaków
   EN: The Parade Repeats for Eternity
   PL: Parada będzie trwać w nieskończoność
437. [Umiejętność wroga [838105] (ulepszenie 1) — opis] [WhenUse] 자신의 [BloodDinner_Accumulation] 20당 합 위력 +1 (최대 10)\n[WhenUse] [BloodDinner]이 50 미만이면, [Laceration] 25, [Laceration] 횟수 2를 얻은 다음 즉시 2회 발동시키고 [Laceration] 횟수 2 감소 (체력이 10% 미만이면 [Laceration], [Laceration] 횟수를 얻는 효과만 발동)\n[WhenUse] [BloodDinner]을 절반만큼 소모\n[EndBattle] [IncompleteParade]를 전부 소모\n[EndBattle] [FestivalFever] 10 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner_Accumulation], [BloodDinner], [Laceration], [EndBattle], [IncompleteParade], [FestivalFever]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner_Accumulation] = 누적 소모 혈찬 / Bloodfeast Consumed; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [EndBattle] = [턴 종료 시] / [Turn End]; [IncompleteParade] = 불완전한 퍼레이드 / Imperfect Parade; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WhenUse] Clash Power +1 for every 20 [BloodDinner_Accumulation] by this unit (max 10)\n[WhenUse] At less than 50 [BloodDinner], gain 25 [Laceration], +2 [Laceration] Count, immediately trigger it twice, then reduce [Laceration] Count by 2 (at less than 10% HP, activate only the part of this effect where this unit gains [Laceration] Potency and Count)\n[WhenUse] Consume half of [BloodDinner]\n[EndBattle] Consume all [IncompleteParade]\n[EndBattle] Gain 10 [FestivalFever]
   PL: [WhenUse] Za każde 20 pkt efektu [BloodDinner_Accumulation] na sobie: siła starcia +1 (maks. 10)\n[WhenUse] Jeśli [BloodDinner] jest poniżej 50, zyskuje: [Laceration] (moc 25, licznik 2), od razu wywołuje ten efekt (2 razy), po czym licznik -2 (przy HP poniżej 10% tylko zyskuje [Laceration] i licznik)\n[WhenUse] Zużywa połowę: [BloodDinner]\n[EndBattle] Zużywa całość: [IncompleteParade]\n[EndBattle] Zyskuje: [FestivalFever] 10
438. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 입힌 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 25% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 25% zadanych obrażeń
439. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 입힌 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 입힌 피해량의 50%만큼 체력 회복
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 50% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 50% zadanych obrażeń
442. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 5, [Burst] 5 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5, [Burst] 5
443. [Umiejętność wroga [838105] (ulepszenie 1) — moneta 3, efekt 4 — opis] [EndCoin] 이 스킬로 소모한 [BloodDinner] 10당 [BloomingThorns] 1 얻음 (최대 10)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838105].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [BloodDinner], [BloomingThorns]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BloodDinner] = 혈찬 / Bloodfeast; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [EndCoin] Gain 1 [BloomingThorns] for every 10 [BloodDinner] consumed by this Skill (max 10)
   PL: [EndCoin] Zyskuje: [BloomingThorns] 1 za każde 10 pkt efektu [BloodDinner] zużytych tą umiejętnością (maks. 10)
444. [Umiejętność wroga [838106] (ulepszenie 1) — nazwa] 그걸 반복할 뿐...
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838106].levelList[level=1].name
   limit: do 40 znaków
   EN: And that's all it does...
   PL: Tylko to w kółko powtarza…
445. [Umiejętność wroga [838106] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [FestivalFever]가 5 이상이면 합 위력 +3\n[StartBattle] [BloomingThorns] 5 얻음\n[DefeatDuel] [BloomingThorns] 5 잃음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838106].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [FestivalFever], [StartBattle], [BloomingThorns], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [StartBattle] = [전투 시작시] / [Combat Start]; [BloomingThorns] = 피어나는 가시 / Blooming Thorn; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] At 5+ [FestivalFever], Clash Power +3\n[StartBattle] Gain 5 [BloomingThorns]\n[DefeatDuel] Lose 5 [BloomingThorns]
   PL: [DuelCounter]\n[WhenUse] Jeśli [FestivalFever] na sobie wynosi co najmniej 5: siła starcia +3\n[StartBattle] Zyskuje: [BloomingThorns] 5\n[DefeatDuel] Traci: [BloomingThorns] 5
446. [Umiejętność wroga [838106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [838106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Umiejętność wroga [838107] (ulepszenie 1) — nazwa] 피날레
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].name
   limit: do 40 znaków
   EN: The Finale
   PL: Finał
449. [Umiejętność wroga [838107] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 절반만큼 소모\n[WinDuel] 피해량이 (이 스킬로 소모한 [BloodDinner])%만큼 증가 (최대 150%)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 정신력 -45로 감소
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [WinDuel], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Consume half of [BloodDinner]\n[WinDuel] Deal +([BloodDinner] consumed by this Skill)% damage (max 150%)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target\n[EndSkill] This unit's SP drops to -45
   PL: [WhenUse] Zużywa połowę: [BloodDinner]\n[WinDuel] Obrażenia rosną o tyle %, ile pkt efektu [BloodDinner] zużywa ta umiejętność (maks. 150%)\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Poczytalność spada do -45
450. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
452. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 6 증가
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +6 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +6)
453. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [WinDuelAttack] [Burst] 6 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Burst]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Burst] = 파열 / Rupture
   EN: [WinDuelAttack] Inflict 6 [Burst]
   PL: [WinDuelAttack] Nakłada: [Burst] 6
455. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 2, efekt 3 — opis] [WinDuelAttack] [Burst] 횟수 6 증가
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Burst]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Burst] = 파열 / Rupture
   EN: [WinDuelAttack] Inflict +6 [Burst] Count
   PL: [WinDuelAttack] Nakłada: [Burst] (licznik +6)
456. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [838107] (ulepszenie 1) — moneta 3, efekt 2 — opis] [EndCoin] 이 스킬로 소모한 [BloodDinner] 10당 [BloomingThorns] 1 얻음 (최대 10)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 443 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [838901] (ulepszenie 1) — nazwa] 샘의 용
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838901].levelList[level=1].name
   limit: do 40 znaków
   EN: Dragon of the Spring
   PL: Smok ze źródła
459. [Umiejętność wroga [838901] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste
   EN: [WhenUse] Gain 2 [Agility] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Agility] 2
460. [Umiejętność wroga [838901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1
461. [Umiejętność wroga [838901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
462. [Umiejętność wroga [838902] (ulepszenie 1) — nazwa] 가을 연꽃
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838902].levelList[level=1].name
   limit: do 40 znaków
   EN: Lotus in Autumn
   PL: Lotos jesienią
463. [Umiejętność wroga [838902] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838902].levelList[level=1].desc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Umiejętność wroga [838902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 460 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Umiejętność wroga [838902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Umiejętność wroga [838903] (ulepszenie 1) — nazwa] 흐릿한 궤적
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838903].levelList[level=1].name
   limit: do 40 znaków
   EN: Faint Trace
   PL: Mglisty ślad
467. [Umiejętność wroga [838903] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 3 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste
   EN: [WhenUse] Gain 3 [Agility] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Agility] 3
468. [Umiejętność wroga [838903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Umiejętność wroga [838903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [SlashTakeDamageUp] 3 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [OnSucceedAttack] Inflict 3 [SlashTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [SlashTakeDamageUp] 3
470. [Umiejętność wroga [838904] (ulepszenie 1) — nazwa] 창백한 궤적
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838904].levelList[level=1].name
   limit: do 40 znaków
   EN: Pallid Trace
   PL: Blady ślad
471. [Umiejętność wroga [838904] (ulepszenie 1) — opis] 대상보다 속도가 5 이상 빠르면, 합 위력 +5
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838904].levelList[level=1].desc
   limit: do 120 znaków
   EN: If user's Speed is faster than target's by 5+, Clash Power +5
   PL: Przy szybkości o co najmniej 5 wyższej niż u celu: siła starcia +5
472. [Umiejętność wroga [838904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [838904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 피해 100
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 100 Bonus Damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia: 100
474. [Umiejętność wroga [838905] (ulepszenie 1) — nazwa] 붉은살
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838905].levelList[level=1].name
   limit: do 40 znaków
   EN: Red Arwe
   PL: Czerwona strzała
475. [Umiejętność wroga [838905] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838905].levelList[level=1].desc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [838905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 추가 피해 50
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 50 Bonus Damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia: 50
477. [Umiejętność wroga [838905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 피해 50
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Umiejętność wroga [838906] (ulepszenie 1) — nazwa] 검은살
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838906].levelList[level=1].name
   limit: do 40 znaków
   EN: Blak Arwe
   PL: Czarna strzała
479. [Umiejętność wroga [838906] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838906].levelList[level=1].desc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [838906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 2 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MentalCrack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MentalCrack] = 정신 균열 / Mental Fracture
   EN: [OnSucceedAttack] Inflict 2 [MentalCrack]
   PL: [OnSucceedAttack] Nakłada: [MentalCrack] 2
481. [Umiejętność wroga [838906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 2 부여
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [838907] (ulepszenie 1) — nazwa] 물의 거울
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838907].levelList[level=1].name
   limit: do 40 znaków
   EN: Mirror of Water
   PL: Wodne lustro
483. [Umiejętność wroga [838907] (ulepszenie 1) — opis] [CanDuelGuard]\n[WhenUse] [Protection] 3 얻음\n[WinDuel] 이 스킬의 마지막 합 위력만큼 체력 피해를 입힘
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838907].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WhenUse], [Protection], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[WhenUse] Gain 3 [Protection]\n[WinDuel] Deal HP damage equal to the final Clash Power of this Skill
   PL: [CanDuelGuard]\n[WhenUse] Zyskuje: [Protection] 3\n[WinDuel] Zadaje obrażenia HP równe ostatniej sile starcia tej umiejętności
484. [Umiejętność wroga [838907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Umiejętność wroga [838908] (ulepszenie 1) — nazwa] 전자가속 레일 활성화
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838908].levelList[level=1].name
   limit: do 50 znaków
   EN: Electron Accelerator Rail Activation
   PL: Aktywacja szyny akceleratora elektronów
486. [Umiejętność wroga [838908] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 [Enhancement] 10, [Agility] 10 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838908].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Enhancement], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste
   EN: [StartBattle] Gain 10 [Enhancement] and [Agility] next turn
   PL: [StartBattle] Zyskuje na następną turę: [Enhancement] 10, [Agility] 10
487. [Umiejętność wroga [838909] (ulepszenie 1) — nazwa] 살
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838909].levelList[level=1].name
   limit: do 40 znaków
   EN: Arwe
   PL: Strzała
488. [Umiejętność wroga [838909] (ulepszenie 1) — opis] [WhenUse] [PenetrateDamageUp] 5 얻음
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838909].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [PenetrateDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [WhenUse] Gain 5 [PenetrateDamageUp]
   PL: [WhenUse] Zyskuje: [PenetrateDamageUp] 5

## [a1c7p2] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c7p2
- grupa rozdziału/trybu: `a1c7p2` · plik: `Skills_Enemy-a1c7p2.json`

489. [Umiejętność wroga [9015801] (ulepszenie 1) — nazwa] 경혈식 내려치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015801].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Slam
   PL: Grzmotnięcie Twardej Krwi
490. [Umiejętność wroga [9015801] (ulepszenie 1) — opis] [WhenUse] 자신에게 [HardenedBlood]이 있고 이 스킬의 코인에 [Burst]을 부여하는 효과가 있으면, 추가로 [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015801].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [HardenedBlood], [Burst], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [Burst] = 파열 / Rupture; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If this unit has [HardenedBlood], and if this Skill's Coin effect inflicts [Burst], inflict +1 [Laceration] Count as well
   PL: [WhenUse] Jeśli ma na sobie [HardenedBlood] i moneta tej umiejętności nakłada [Burst], dodatkowo: [Laceration] (licznik +1)
491. [Umiejętność wroga [9015801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność wroga [9015801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność wroga [9015802] (ulepszenie 1) — nazwa] 목적 잃은 분노
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].name
   limit: do 40 znaków
   EN: Aimless Wrath
   PL: Bezcelowy gniew
494. [Umiejętność wroga [9015802] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 자신에게 [HardenedBlood]이 3 이상 있고 이 스킬의 코인에 [Burst]을 부여하는 효과가 있으면, 추가로 [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] If this unit has 3+ [HardenedBlood], and if this Skill's Coin effect inflicts [Burst], inflict 2 [Laceration] as well
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Jeśli [HardenedBlood] na sobie wynosi co najmniej 3 i moneta tej umiejętności nakłada [Burst], dodatkowo nakłada: [Laceration] 2
495. [Umiejętność wroga [9015802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [9015802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Umiejętność wroga [9015802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Umiejętność wroga [9015802] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015802].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [HardenedBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [OnSucceedAttack] If target has [Laceration], gain 1 [HardenedBlood]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], zyskuje: [HardenedBlood] 1
499. [Umiejętność wroga [9015803] (ulepszenie 1) — nazwa] 무절제한 내려찍기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].name
   limit: do 40 znaków
   EN: Unbridled Smite
   PL: Niepohamowane uderzenie z góry
500. [Umiejętność wroga [9015803] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
501. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność wroga [9015803] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10 이상이면, 피해량 +20%
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 10+ [Laceration], deal +20% damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 10: obrażenia +20%
507. [Umiejętność wroga [9015804] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015804].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
508. [Umiejętność wroga [9015804] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Laceration]이 있다면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] If target has [Laceration], gain 1 [HardenedBlood]
   PL: [WhenUse] Jeśli cel ma efekt [Laceration], zyskuje: [HardenedBlood] 1
509. [Umiejętność wroga [9015901] (ulepszenie 1) — nazwa] 경혈식 내려치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015901].levelList[level=1].name
   (powtórzenie elementu 489 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [9015901] (ulepszenie 1) — opis] [WhenUse] 자신에게 [HardenedBlood]이 있고 이 스킬의 코인에 [Burst]을 부여하는 효과가 있으면, 추가로 [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015901].levelList[level=1].desc
   (powtórzenie elementu 490 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Umiejętność wroga [9015901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [9015901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
513. [Umiejętność wroga [9015902] (ulepszenie 1) — nazwa] 목적 잃은 분노
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].name
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Umiejętność wroga [9015902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 자신에게 [HardenedBlood]이 3 이상 있고 이 스킬의 코인에 [Burst]을 부여하는 효과가 있으면, 추가로 [Laceration] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] If this unit has 3+ [HardenedBlood], and if this Skill's Coin effect inflicts [Burst], inflict +1 [Laceration] Count as well
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Jeśli [HardenedBlood] na sobie wynosi co najmniej 3 i moneta tej umiejętności nakłada [Burst], dodatkowo nakłada: [Laceration] 1
515. [Umiejętność wroga [9015902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Umiejętność wroga [9015902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Umiejętność wroga [9015902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [9015902] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015902].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 498 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Umiejętność wroga [9015903] (ulepszenie 1) — nazwa] 무절제한 내려찍기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].name
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Umiejętność wroga [9015903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].desc
   (powtórzenie elementu 500 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
523. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [Umiejętność wroga [9015903] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10 이상이면, 피해량 +20%
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015903].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 506 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Umiejętność wroga [9015904] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015904].levelList[level=1].name
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Umiejętność wroga [9015904] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Laceration]이 있다면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9015904].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Umiejętność wroga [9016901] (ulepszenie 1) — nazwa] 경혈식 후려치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016901].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Thrash
   PL: Smagnięcie Twardej Krwi
530. [Umiejętność wroga [9016901] (ulepszenie 1) — opis] [DefeatDuel] [Laceration] 10, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [Laceration]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Laceration] = 출혈 / Bleed
   EN: [DefeatDuel] Gain 10 [Laceration] and +1 [Laceration] Count
   PL: [DefeatDuel] Zyskuje: [Laceration] (moc 10, licznik 1)
531. [Umiejętność wroga [9016901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Umiejętność wroga [9016901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 10 과 [BloodyHand] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 10 [Laceration] and 1 [BloodyHand]
   PL: [OnSucceedAttack] Zyskuje: [Laceration] 10, [BloodyHand] 1
533. [Umiejętność wroga [9016902] (ulepszenie 1) — nazwa] 경혈식 휘두르기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Lash
   PL: Zamach Twardej Krwi
534. [Umiejętność wroga [9016902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 8 이상이면, 피해량 +20%
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].desc
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność wroga [9016902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność wroga [9016902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [9016902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [HardenedBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [OnSucceedAttack] If target has 6+ [Laceration], gain 1 [HardenedBlood]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 6, zyskuje: [HardenedBlood] 1
538. [Umiejętność wroga [9016902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [9016902] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 20과 [BloodyHand] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016902].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 20 [Laceration] and 2 [BloodyHand]
   PL: [OnSucceedAttack] Zyskuje: [Laceration] 20, [BloodyHand] 2
540. [Umiejętność wroga [9016903] (ulepszenie 1) — nazwa] 경혈식 강화 타격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016903].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Strike
   PL: Wzmocnione uderzenie Twardej Krwi
541. [Umiejętność wroga [9016903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 기본 위력 +1\n[WhenUse] 이 스킬로 대상에게 [Laceration]을 부여할 때, 자신의 [HardenedBlood] 만큼 [Burst]을 추가로 부여\n[EndSkill] [HardenedBlood], [BloodyHand] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016903].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [Burst], [EndSkill], [BloodyHand]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [WhenUse] If target has 6+ [Laceration], Base Power +1\n[WhenUse] When inflicting [Laceration] with this Skill, inflict [Burst] equal to [HardenedBlood] on self as well\n[EndSkill] Consume all [HardenedBlood] and [BloodyHand]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc bazowa +1\n[WhenUse] Gdy ta umiejętność nakłada [Laceration], dodatkowo nakłada: [Burst] o wartości efektu [HardenedBlood] na sobie\n[EndSkill] Zużywa całość: [HardenedBlood], [BloodyHand]
542. [Umiejętność wroga [9016903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Umiejętność wroga [9016903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Umiejętność wroga [9016903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])% 만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal ([Laceration] on target)% HP (max 20%)
   PL: [OnSucceedAttack] Odzyskuje ([Laceration] celu)% maks. HP (maks. 20%)
545. [Umiejętność wroga [9016904] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016904].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [9016904] (ulepszenie 1) — opis] [WhenUse] 자신의 [HardenedBlood] 1 당, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] Base Power +1 for every [HardenedBlood] on self
   PL: [WhenUse] Moc bazowa +1 za każdy punkt efektu [HardenedBlood] na sobie
547. [Umiejętność wroga [9016904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9016904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [9017001] (ulepszenie 1) — nazwa] 경혈식 후려치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017001].levelList[level=1].name
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność wroga [9017001] (ulepszenie 1) — opis] [DefeatDuel] [Laceration] 10, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017001].levelList[level=1].desc
   (powtórzenie elementu 530 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Umiejętność wroga [9017001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Umiejętność wroga [9017001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 10과 [BloodyHand] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 10 [Laceration] and 1 [BloodyHand]
   PL: [OnSucceedAttack] Zyskuje: [Laceration] 10, [BloodyHand] 1
552. [Umiejętność wroga [9017002] (ulepszenie 1) — nazwa] 경혈식 휘두르기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].name
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Umiejętność wroga [9017002] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 피해량 +10%
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Umiejętność wroga [9017002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność wroga [9017002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [9017002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
557. [Umiejętność wroga [9017002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [9017002] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 20과 [BloodyHand] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017002].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [9017003] (ulepszenie 1) — nazwa] 경혈식 강화 타격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017003].levelList[level=1].name
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [9017003] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 기본 위력 +1\n[WhenUse] 이 스킬로 대상에게 [Laceration]을 부여할 때, 자신의 [HardenedBlood] 만큼 [Burst]을 추가로 부여\n[EndSkill] [HardenedBlood], [BloodyHand] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017003].levelList[level=1].desc
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [9017003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [9017003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [9017003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])% 만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Umiejętność wroga [9017004] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017004].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [9017004] (ulepszenie 1) — opis] [WhenUse] 자신의 [HardenedBlood] 1 당, 기본 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017004].levelList[level=1].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [9017004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Umiejętność wroga [9017101] (ulepszenie 1) — nazwa] 질문에 답을 해 주세요.
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017101].levelList[level=1].name
   limit: do 40 znaków
   EN: Please answer the survey.
   PL: Proszę odpowiedzieć na pytania.
568. [Umiejętność wroga [9017101] (ulepszenie 1) — opis] [WhenUse] [Laceration] 5, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain 5 [Laceration] and +1 [Laceration] Count
   PL: [WhenUse] Zyskuje: [Laceration] (moc 5, licznik 1)
569. [Umiejętność wroga [9017101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [Umiejętność wroga [9017101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Umiejętność wroga [9017102] (ulepszenie 1) — nazwa] 말 끊지 마세요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017102].levelList[level=1].name
   limit: do 40 znaków
   EN: Don't! Don't Cut Me Off!
   PL: Proszę mi nie przerywać!
572. [Umiejętność wroga [9017102] (ulepszenie 1) — opis] [WhenUse] [Laceration] 5, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017102].levelList[level=1].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [9017102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Umiejętność wroga [9017102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 5 이상이면, [BloodyHand] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] If target has 5+ [Laceration], gain 1 [BloodyHand]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5, zyskuje: [BloodyHand] 1
575. [Umiejętność wroga [9017103] (ulepszenie 1) — nazwa] 빛바랜 인내
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017103].levelList[level=1].name
   limit: do 40 znaków
   EN: Faded Patience
   PL: Wyblakła cierpliwość
576. [Umiejętność wroga [9017103] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 50 소모하여, 소모한 [BloodDinner] 10 당 [BloodyHand] 1 얻음\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017103].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodyHand], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodyHand] = 피로 물든 손 / Bloodied Hand; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume up to 50 [BloodDinner]; gain 1 [BloodyHand] for every 10 [BloodDinner] consumed\n[WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Zużywa do 50: [BloodDinner]; za każde 10: [BloodyHand] 1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
577. [Umiejętność wroga [9017103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Umiejętność wroga [9017103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [EndSkill] 이 스킬에서 [BloodDinner]을 소모하지 못했으면, [Laceration] 10, [BloodyHand] 1 얻음.
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [BloodDinner], [Laceration], [BloodyHand]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [EndSkill] If this unit failed to consume [BloodDinner] with this Skill, gain 10 [Laceration] and 1 [BloodyHand].
   PL: [EndSkill] Jeśli ta umiejętność nie zużywa efektu [BloodDinner], zyskuje: [Laceration] 10, [BloodyHand] 1.
579. [Umiejętność wroga [9017104] (ulepszenie 1) — nazwa] 끝없는 고해
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].name
   limit: do 40 znaków
   EN: Endless Atonement
   PL: Niekończąca się spowiedź
580. [Umiejętność wroga [9017104] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [HardenedBlood] 1 당, 합 위력 +1\n[DefeatDuel] [BloodyHand] 2 감소
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [HardenedBlood], [DefeatDuel], [BloodyHand]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [DefeatDuel] = [합 패배] / [Clash Lose]; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] Clash Power +1 for every [HardenedBlood] on self\n[DefeatDuel] Lose 2 [BloodyHand]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Siła starcia +1 za każdy punkt efektu [HardenedBlood] na sobie\n[DefeatDuel] [BloodyHand] -2
581. [Umiejętność wroga [9017104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [9017104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [9017104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [BloodyHand]을 전부 소모하여, 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodyHand], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodyHand] = 피로 물든 손 / Bloodied Hand; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Consume all [BloodyHand] to inflict +3 [Laceration]
   PL: [OnSucceedAttack] Zużywa całość: [BloodyHand]; [Laceration] celu: licznik +3
584. [Umiejętność wroga [9017104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]을 모두 소모하여, (소모한 [HardenedBlood] x 3) 만큼 [BloodDinner]이 증가하고, [Laceration] 5 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HardenedBlood], [BloodDinner], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Consume all [HardenedBlood] on self to increase [BloodDinner] by (consumed [HardenedBlood] x 3) and gain 5 [Laceration]
   PL: [OnSucceedAttack] Zużywa cały efekt [HardenedBlood] na sobie; [BloodDinner] rośnie o (zużyta wartość x 3) i zyskuje: [Laceration] 5
585. [Umiejętność wroga [9017104] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])% 만큼 체력 회복 (최대 30%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal ([Laceration] on target)% HP (max 30%)
   PL: [OnSucceedAttack] Odzyskuje ([Laceration] celu)% maks. HP (maks. 30%)
586. [Umiejętność wroga [9017105] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017105].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Umiejętność wroga [9017105] (ulepszenie 1) — opis] [WhenUse] [BloodyHand]이 1 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [HardenedBlood]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodyHand], [HardenedBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodyHand] = 피로 물든 손 / Bloodied Hand; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [WhenUse] At 1+ [BloodyHand], Base Power +1\n[WhenUse] At 3+ [HardenedBlood], Coin Power +1
   PL: [WhenUse] Jeśli [BloodyHand] wynosi co najmniej 1: moc bazowa +1\n[WhenUse] Jeśli [HardenedBlood] na sobie wynosi co najmniej 3: moc monety +1
588. [Umiejętność wroga [9017105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [9017201] (ulepszenie 1) — nazwa] 질문에 답을 해 주세요.
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017201].levelList[level=1].name
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Umiejętność wroga [9017201] (ulepszenie 1) — opis] [WhenUse] [Laceration] 5, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017201].levelList[level=1].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Umiejętność wroga [9017201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [9017201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [9017202] (ulepszenie 1) — nazwa] 말 끊지 마세요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017202].levelList[level=1].name
   (powtórzenie elementu 571 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [9017202] (ulepszenie 1) — opis] [WhenUse] [Laceration] 5, [Laceration] 횟수 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017202].levelList[level=1].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [9017202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Umiejętność wroga [9017202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 5 이상이면, [BloodyHand] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 574 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Umiejętność wroga [9017203] (ulepszenie 1) — nazwa] 빛바랜 인내
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017203].levelList[level=1].name
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [9017203] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 50 소모하여, 소모한 [BloodDinner] 10 당 [BloodyHand] 1 얻음\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017203].levelList[level=1].desc
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Umiejętność wroga [9017203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [9017203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [EndSkill] 이 스킬에서 [BloodDinner]을 소모하지 못했으면, [Laceration] 10, [BloodyHand] 1 얻음.
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [9017204] (ulepszenie 1) — nazwa] 끝없는 고해
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].name
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [9017204] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [HardenedBlood] 1 당, 합 위력 +1\n[DefeatDuel] [BloodyHand] 2 감소
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].desc
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [9017204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [9017204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [9017204] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [BloodyHand]을 전부 소모하여, 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [9017204] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]을 모두 소모하여, (소모한 [HardenedBlood] x 3) 만큼 [BloodDinner]이 증가하고, [Laceration] 5 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [Umiejętność wroga [9017204] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 최대 체력의 (대상의 [Laceration])% 만큼 체력 회복 (최대 30%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017204].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
608. [Umiejętność wroga [9017205] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017205].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [9017205] (ulepszenie 1) — opis] [WhenUse] [BloodyHand]이 1 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [HardenedBlood]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017205].levelList[level=1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Umiejętność wroga [9017205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [Umiejętność wroga [9017301] (ulepszenie 1) — nazwa] 경혈식 내려베기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017301].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Downward Cut
   PL: Cięcie w dół Twardej Krwi
612. [Umiejętność wroga [9017301] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [FestivalFever]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WhenUse] At 5+ [FestivalFever], Final Power +1
   PL: [WhenUse] Jeśli [FestivalFever] na sobie wynosi co najmniej 5: moc końcowa +1
613. [Umiejętność wroga [9017301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +2)
614. [Umiejętność wroga [9017301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Burst] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 2 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: [Burst] 2
615. [Umiejętność wroga [9017302] (ulepszenie 1) — nazwa] 경혈식 깎아내기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017302].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Carve
   PL: Strugnięcie Twardej Krwi
616. [Umiejętność wroga [9017302] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever] 5 또는 대상의 [Laceration] 6당 최종 위력 +1 (최대 2)\n[WhenUse] [Laceration] 15를 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017302].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Final Power +1 for every 5 [FestivalFever] on self or every 6 [Laceration] on the target (max 2)\n[WhenUse] Gain 15 [Laceration], immediately trigger it once, and reduce [Laceration] Count by 1
   PL: [WhenUse] Za każde 5 pkt efektu [FestivalFever] na sobie lub 6 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Zyskuje: [Laceration] 15, od razu wywołuje ten efekt (1 raz), po czym licznik -1
617. [Umiejętność wroga [9017302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [9017302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Umiejętność wroga [9017302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BloomingThorns] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloomingThorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [OnSucceedAttack] Gain 1 [BloomingThorns]
   PL: [OnSucceedAttack] Zyskuje: [BloomingThorns] 1
620. [Umiejętność wroga [9017303] (ulepszenie 1) — nazwa] 경혈식 강화 펼치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017303].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Power Unfurling
   PL: Wzmocnione rozwinięcie Twardej Krwi
621. [Umiejętność wroga [9017303] (ulepszenie 1) — opis] [WhenUse] [Laceration] 15, [Laceration] 횟수 2를 얻음 다음 즉시 2회 발동시키고 [Laceration] 횟수 2 감소\n[EndBattle] [HardenedBlood], [FestivalFever] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017303].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [EndBattle], [HardenedBlood], [FestivalFever]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndBattle] = [턴 종료 시] / [Turn End]; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WhenUse] Gain 15 [Laceration] and +2 [Laceration] Count, immediately trigger it twice, then reduce [Laceration] Count by 2\n[EndBattle] Consume all [HardenedBlood] and [FestivalFever]
   PL: [WhenUse] Zyskuje: [Laceration] (moc 15, licznik 2), od razu wywołuje ten efekt (2 razy), po czym licznik -2\n[EndBattle] Zużywa całość: [HardenedBlood], [FestivalFever]
622. [Umiejętność wroga [9017303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]만큼 [Laceration], [Burst] 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HardenedBlood], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict [Laceration] and [Burst] equal to [HardenedBlood] on self
   PL: [OnSucceedAttack] Nakłada: [Laceration], [Burst] o wartości efektu [HardenedBlood] na sobie
623. [Umiejętność wroga [9017303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 ([FestivalFever] x 2.5)%만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FestivalFever]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [OnSucceedAttack] Heal ([FestivalFever] x 2.5)% HP (max 20%)
   PL: [OnSucceedAttack] Odzyskuje ([FestivalFever] x 2,5)% maks. HP (maks. 20%)
624. [Umiejętność wroga [9017303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [FestivalFever] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FestivalFever]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [OnSucceedAttack] Gain 2 [FestivalFever]
   PL: [OnSucceedAttack] Zyskuje: [FestivalFever] 2
625. [Umiejętność wroga [9017304] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017304].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
626. [Umiejętność wroga [9017304] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +1\n[StartBattle] [FestivalFever] 2 얻음\n[OnDefeatEvade] [FestivalFever] 2 잃음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017304].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [StartBattle], [OnDefeatEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [StartBattle] = [전투 시작시] / [Combat Start]; [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: [WhenUse] At 5+ [FestivalFever], Final Power +1\n[StartBattle] Gain 2 [FestivalFever]\n[OnDefeatEvade] Lose 2 [FestivalFever]
   PL: [WhenUse] Jeśli [FestivalFever] na sobie wynosi co najmniej 5: moc końcowa +1\n[StartBattle] Zyskuje: [FestivalFever] 2\n[OnDefeatEvade] Traci: [FestivalFever] 2
627. [Umiejętność wroga [9017401] (ulepszenie 1) — nazwa] 경혈식 휘두르기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017401].levelList[level=1].name
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Umiejętność wroga [9017401] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017401].levelList[level=1].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Umiejętność wroga [9017401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Umiejętność wroga [9017401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Burst] 2 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Umiejętność wroga [9017402] (ulepszenie 1) — nazwa] 경혈식 마구 찌르기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017402].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Wild Jag
   PL: Dzikie dźgnięcia Twardej Krwi
632. [Umiejętność wroga [9017402] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever] 5 또는 대상의 [Laceration] 6당 최종 위력 +1 (최대 2)\n[WhenUse] [Laceration] 15를 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017402].levelList[level=1].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Umiejętność wroga [9017402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, [HardenedBlood] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Umiejętność wroga [9017402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Umiejętność wroga [9017402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BloomingThorns] 1 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 619 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Umiejętność wroga [9017403] (ulepszenie 1) — nazwa] 경혈식 강화 펼치기
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017403].levelList[level=1].name
   (powtórzenie elementu 620 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [9017403] (ulepszenie 1) — opis] [WhenUse] [Laceration] 15, [Laceration] 횟수 2를 얻음 다음 즉시 2회 발동시키고 [Laceration] 횟수 2 감소\n[EndBattle] [HardenedBlood], [FestivalFever] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017403].levelList[level=1].desc
   (powtórzenie elementu 621 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Umiejętność wroga [9017403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]만큼 [Laceration], [Burst] 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [9017403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 ([FestivalFever] x 2.5)%만큼 체력 회복 (최대 20%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [9017403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [FestivalFever] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 624 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [9017404] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017404].levelList[level=1].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [9017404] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +1\n[StartBattle] [FestivalFever] 2 얻음\n[OnDefeatEvade] [FestivalFever] 2 잃음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017404].levelList[level=1].desc
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Umiejętność wroga [9017501] (ulepszenie 1) — nazwa] 환상의 축제로 오세요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017501].levelList[level=1].name
   limit: do 50 znaków
   EN: Welcome to the Festival of Wonders!
   PL: Zapraszamy na Festyn Cudów!
644. [Umiejętność wroga [9017501] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +2
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [FestivalFever]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WhenUse] At 5+ [FestivalFever], Final Power +2
   PL: [WhenUse] Jeśli [FestivalFever] na sobie wynosi co najmniej 5: moc końcowa +2
645. [Umiejętność wroga [9017501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Umiejętność wroga [9017501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: [Burst] 3
647. [Umiejętność wroga [9017502] (ulepszenie 1) — nazwa] 즐거운 행렬에 함께 해요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].name
   limit: do 40 znaków
   EN: Join the Joyful Parade!
   PL: Dołącz do radosnego pochodu!
648. [Umiejętność wroga [9017502] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever] 5 또는 대상의 [Laceration] 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BloodDinner]이 20 미만이면, [Laceration] 20을 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소\n[EndSkill] [BloodDinner] 20 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [Laceration], [BloodDinner], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Final Power +1 for every 5 [FestivalFever] on self or every 6 [Laceration] on the target (max 3)\n[WhenUse] At less than 20 [BloodDinner], gain 20 [Laceration] and immediately trigger it once, then reduce [Laceration] Count by 1\n[EndSkill] Consume 20 [BloodDinner]
   PL: [WhenUse] Za każde 5 pkt efektu [FestivalFever] na sobie lub 6 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli [BloodDinner] jest poniżej 20, zyskuje: [Laceration] 20, od razu wywołuje ten efekt (1 raz), po czym licznik -1\n[EndSkill] Zużywa: [BloodDinner] 20
649. [Umiejętność wroga [9017502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 6당 [HardenedBlood] 1 얻음 (최대 2)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [HardenedBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: [OnSucceedAttack] Gain 1 [HardenedBlood] for every 6 [Laceration] on the target (max 2)
   PL: [OnSucceedAttack] Za każde 6 pkt efektu [Laceration] celu zyskuje: [HardenedBlood] 1 (maks. 2)
650. [Umiejętność wroga [9017502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Umiejętność wroga [9017502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [WinDuelAttack] [Laceration] 4 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Inflict 4 [Laceration] and +3 [Laceration] Count
   PL: [WinDuelAttack] Nakłada: [Laceration] 4 (licznik +3)
652. [Umiejętność wroga [9017502] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BloomingThorns] 2 ~ 3 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017502].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloomingThorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [OnSucceedAttack] Gain 2~3 [BloomingThorns]
   PL: [OnSucceedAttack] Zyskuje: [BloomingThorns] 2 ~ 3
653. [Umiejętność wroga [9017503] (ulepszenie 1) — nazwa] 기쁨의 미소를 꽃피워요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017503].levelList[level=1].name
   limit: do 40 znaków
   EN: Blossom your Smiles of Joy!
   PL: Niech zakwitną uśmiechy radości!
654. [Umiejętność wroga [9017503] (ulepszenie 1) — opis] [WhenUse] [FestivalFever]가 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 합 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017503].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] At 5+ [FestivalFever], Coin Power +1\n[WhenUse] If target has 6+ [Laceration], Clash Power +1
   PL: [WhenUse] Jeśli [FestivalFever] wynosi co najmniej 5: moc monety +1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: siła starcia +1
655. [Umiejętność wroga [9017503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [9017503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [WinDuelAttack] [FestivalFever] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [FestivalFever]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WinDuelAttack] Gain 2 [FestivalFever]
   PL: [WinDuelAttack] Zyskuje: [FestivalFever] 2
657. [Umiejętność wroga [9017504] (ulepszenie 1) — nazwa] 영원한 행복의 왕국 라만차랜드!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].name
   limit: do 60 znaków
   EN: Eternal Kingdom of Happiness, La Manchaland!
   PL: Wieczne Królestwo Szczęścia, La Manchaland!
658. [Umiejętność wroga [9017504] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]이 40 미만이면, [Laceration] 20, [Laceration] 횟수 2를 얻은 다음 즉시 2회 발동시키고 [Laceration] 횟수 2 감소\n[EndSkill] [BloodDinner] 40 소모\n[EndBattle] [HardenedBlood], [FestivalFever] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [Laceration], [EndSkill], [EndBattle], [HardenedBlood], [FestivalFever]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [EndBattle] = [턴 종료 시] / [Turn End]; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [WhenUse] At less than 40 [BloodDinner], gain 20 [Laceration] and +2 [Laceration] Count, immediately trigger it twice, then reduce [Laceration] Count by 2\n[EndSkill] Consume 40 [BloodDinner]\n[EndBattle] Consume all [HardenedBlood] and [FestivalFever]
   PL: [WhenUse] Jeśli [BloodDinner] jest poniżej 40, zyskuje: [Laceration] (moc 20, licznik 2), od razu wywołuje ten efekt (2 razy), po czym licznik -2\n[EndSkill] Zużywa: [BloodDinner] 40\n[EndBattle] Zużywa całość: [HardenedBlood], [FestivalFever]
659. [Umiejętność wroga [9017504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]만큼 [Laceration], [Burst] 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [9017504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 최대 체력의 ([FestivalFever] x 4)%만큼 체력 회복 (최대 40%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FestivalFever]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: [OnSucceedAttack] Heal ([FestivalFever] x 4)% HP (max 40%)
   PL: [OnSucceedAttack] Odzyskuje ([FestivalFever] x 4)% maks. HP (maks. 40%)
661. [Umiejętność wroga [9017504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Umiejętność wroga [9017504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BloomingThorns] 5 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloomingThorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloomingThorns] = 피어나는 가시 / Blooming Thorn
   EN: [OnSucceedAttack] Gain 5 [BloomingThorns]
   PL: [OnSucceedAttack] Zyskuje: [BloomingThorns] 5
663. [Umiejętność wroga [9017505] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017505].levelList[level=1].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Umiejętność wroga [9017505] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면 최종 위력 +2\n[StartBattle] [FestivalFever] 3 얻음\n[OnDefeatEvade] [FestivalFever] 3 잃음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017505].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FestivalFever], [StartBattle], [OnDefeatEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FestivalFever] = 축제의 열기 / Festive Fever; [StartBattle] = [전투 시작시] / [Combat Start]; [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: [WhenUse] At 5+ [FestivalFever], Final Power +2\n[StartBattle] Gain 3 [FestivalFever]\n[OnDefeatEvade] Lose 3 [FestivalFever]
   PL: [WhenUse] Jeśli [FestivalFever] na sobie wynosi co najmniej 5: moc końcowa +2\n[StartBattle] Zyskuje: [FestivalFever] 3\n[OnDefeatEvade] Traci: [FestivalFever] 3
665. [Umiejętność wroga [9017601] (ulepszenie 1) — nazwa] 환상의 축제로 오세요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017601].levelList[level=1].name
   (powtórzenie elementu 643 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Umiejętność wroga [9017601] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면, 최종 위력 +2
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017601].levelList[level=1].desc
   (powtórzenie elementu 644 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [9017601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +3)
668. [Umiejętność wroga [9017601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Burst] 3 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 646 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Umiejętność wroga [9017602] (ulepszenie 1) — nazwa] 모두 발 맞추어 춤을 춰요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].name
   limit: do 50 znaków
   EN: Let's All Match Our Steps, Dance!
   PL: Tańczmy wszyscy krok w krok!
670. [Umiejętność wroga [9017602] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever] 5 또는 대상의 [Laceration] 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BloodDinner]이 20 미만이면, [Laceration] 20을 얻은 다음 즉시 1회 발동시키고 [Laceration] 횟수 1 감소\n[EndSkill] [BloodDinner] 20 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].desc
   (powtórzenie elementu 648 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Umiejętność wroga [9017602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 6당 [HardenedBlood] 1 얻음 (최대 2)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 649 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Umiejętność wroga [9017602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Umiejętność wroga [9017602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [WinDuelAttack] [Laceration] 4 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 651 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Umiejętność wroga [9017602] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BloomingThorns] 2 ~ 3 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 652 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Umiejętność wroga [9017603] (ulepszenie 1) — nazwa] 신나게 노래를 불러봐요!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017603].levelList[level=1].name
   limit: do 50 znaków
   EN: Lose Yourself in the Singing!
   PL: Śpiewajmy radośnie!
676. [Umiejętność wroga [9017603] (ulepszenie 1) — opis] [WhenUse] [FestivalFever]가 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 합 위력 +1
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017603].levelList[level=1].desc
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Umiejętność wroga [9017603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Umiejętność wroga [9017603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [WinDuelAttack] [FestivalFever] 2 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [9017604] (ulepszenie 1) — nazwa] 영원한 행복의 왕국 라만차랜드!
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].name
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [9017604] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]이 40 미만이면, [Laceration] 20, [Laceration] 횟수 2를 얻은 다음 즉시 2회 발동시키고 [Laceration] 횟수 2 감소\n[EndSkill] [BloodDinner] 40 소모\n[EndBattle] [HardenedBlood], [FestivalFever] 전부 소모
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Umiejętność wroga [9017604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [HardenedBlood]만큼 [Laceration], [Burst] 부여
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Umiejętność wroga [9017604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 최대 체력의 ([FestivalFever] x 4)%만큼 체력 회복 (최대 40%)
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Umiejętność wroga [9017604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [9017604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BloomingThorns] 5 얻음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 662 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Umiejętność wroga [9017605] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017605].levelList[level=1].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Umiejętność wroga [9017605] (ulepszenie 1) — opis] [WhenUse] 자신의 [FestivalFever]가 5 이상이면 최종 위력 +2\n[StartBattle] [FestivalFever] 3 얻음\n[OnDefeatEvade] [FestivalFever] 3 잃음
   źródło: Skills_Enemy-a1c7p2.json :: dataList[id=9017605].levelList[level=1].desc
   (powtórzenie elementu 664 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c7p2] Pasywka wroga: Passives_Abnormality-a1c7p2
- plik gry: `Passives_Abnormality-a1c7p2.json`

687. [[a1c7p2] Pasywka wroga [838101] — nazwa] 환상의 축제
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838101].name
   limit: do 40 znaków
   EN: Festival of Wonders
   PL: Festyn Cudów
688. [[a1c7p2] Pasywka wroga [838101] — opis] 다른 아군에게 스킬 효과로 긍정적 버프를 부여할 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 자신의 [FestivalFever]만큼 정신력을 회복 (정신력이 -45일 때는 발동하지 않음)\n\n턴 종료 시 [FestivalFever]가 10이면 다음 턴에 강력한 스킬을 사용 (단, '퍼레이드는 영원히 반복될거야' 효과가 활성화되면 발동하지 않음)
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838101].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [FestivalFever]
   znaczenie tagów: [FestivalFever] = 축제의 열기 / Festive Fever
   EN: Gain 1 [FestivalFever] every time this unit applies a positive buff to other allies with its Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: heal SP equal to [FestivalFever] on self (does not activate at -45 SP)\n\nTurn End: at 10+ [FestivalFever], use a powerful Skill next turn (however, if 'The Parade Repeats for Eternity' is active, this effect does not activate)
   PL: Za każde nałożenie umiejętnością pozytywnego wzmocnienia na innego sojusznika zyskuje: [FestivalFever] 1 (1 raz na rodzaj)\n\nNa początku tury zyskuje: [FestivalFever] za każdego innego sojusznika (maks. 3)\nNa koniec tury odzyskuje Poczytalność o wartości efektu [FestivalFever] na sobie (nie aktywuje się przy Poczytalności -45)\n\nJeśli na koniec tury [FestivalFever] wynosi 10, w następnej turze używa potężnej umiejętności (chyba że działa już efekt ‘Parada będzie trwać w nieskończoność’)
689. [[a1c7p2] Pasywka wroga [838102] — nazwa] 퍼레이드의 주인공
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838102].name
   limit: do 40 znaków
   EN: The Parade's Lady
   PL: Bohaterka parady
690. [[a1c7p2] Pasywka wroga [838102] — opis] 턴 시작 시, [Protection] 8 얻음\n- 아군이 사망할 때마다 턴 시작 시 획득하는 수치가 1씩 감소\n턴 종료 시 이번 턴에 체력 피해를 받지 않았다면 다음 턴에 [Agility] 2 얻음
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838102].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [Agility]
   znaczenie tagów: [Protection] = 보호 / Protection; [Agility] = 신속 / Haste
   EN: Turn Start: gain 8 [Protection]\n- With every ally death, gain 1 less [Protection] at Turn Start\nTurn End: If this unit did not take any HP damage this turn, gain 2 [Agility] next turn
   PL: Na początku tury zyskuje: [Protection] 8\n- Po każdej śmierci sojusznika wartość zyskiwana na początku tury maleje o 1\nJeśli na koniec tury nie ma obrażeń HP otrzymanych w tej turze, zyskuje na następną turę: [Agility] 2
691. [[a1c7p2] Pasywka wroga [838103] — nazwa] 퍼레이드는 영원히 반복될거야
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838103].name
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [[a1c7p2] Pasywka wroga [838103] — opis] 턴 종료 시 [IncompleteParade]의 수치가 5 이상이면, 다음 턴에 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838103].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IncompleteParade]
   znaczenie tagów: [IncompleteParade] = 불완전한 퍼레이드 / Imperfect Parade
   EN: Turn End: if at 5+ [IncompleteParade], use a powerful Skill next turn
   PL: Jeśli na koniec tury [IncompleteParade] wynosi co najmniej 5, w następnej turze używa potężnej umiejętności
693. [[a1c7p2] Pasywka wroga [838104] — nazwa] 행복의 퍼레이드
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838104].name
   limit: do 40 znaków
   EN: Parade of Happiness
   PL: Parada szczęścia
694. [[a1c7p2] Pasywka wroga [838104] — opis] 자신의 체력이 처음으로 최대 체력의 66% 이하가 되었을 때 패턴이 강화됨\n\n패턴 변경 시\n- 속도 최솟값, 최댓값 1 증가\n- 자신의 [BloomingThorns] 효과가 [BloomingThorns_2nd]로 변경됨\n- 매 턴마다 모든 아군이 [FestivalFever] 3, [BloomingThorns] 3 얻음
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838104].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [BloomingThorns], [BloomingThorns_2nd], [FestivalFever]
   znaczenie tagów: [BloomingThorns] = 피어나는 가시 / Blooming Thorn; [BloomingThorns_2nd] = 피를 엮은 가시 / Bloodwoven Thorn; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: Gains a new pattern when this unit's HP drops to 66% or less for the first time\n\nUpon pattern change,\n- Raise Min & Max Speed values by 1\n- Convert [BloomingThorns] on self to [BloomingThorns_2nd]\n- All allies gain 3 [FestivalFever] and 3 [BloomingThorns] at every turn
   PL: Gdy HP po raz pierwszy spadnie do 66% maks. HP lub niżej, wzorzec się nasila\n\nPo zmianie wzorca\n- Minimalna i maks. szybkość +1\n- Efekt [BloomingThorns] na sobie zmienia się w: [BloomingThorns_2nd]\n- Co turę wszyscy sojusznicy zyskują: [FestivalFever] 3, [BloomingThorns] 3
695. [[a1c7p2] Pasywka wroga [838105] — nazwa] 영원한 행복의 퍼레이드
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838105].name
   limit: do 40 znaków
   EN: Eternal Parade of Happiness
   PL: Wieczna parada szczęścia
696. [[a1c7p2] Pasywka wroga [838105] — opis] 자신의 체력이 처음으로 최대 체력의 33% 이하가 되었을 때 패턴이 강화됨\n\n패턴 변경 시\n- 속도 최솟값, 최댓값 2 증가\n- 강력한 스킬을 사용하며, 그 후 참격, 관통, 타격의 내성이 약화(+0.5)됨\n- 자신의 [BloomingThorns], [BloomingThorns_2nd] 효과가 [BloomingThorns_3rd]로 변경됨\n- 매 턴마다 모든 아군이 [FestivalFever] 5, [BloomingThorns] 5 얻음
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838105].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [BloomingThorns], [BloomingThorns_2nd], [BloomingThorns_3rd], [FestivalFever]
   znaczenie tagów: [BloomingThorns] = 피어나는 가시 / Blooming Thorn; [BloomingThorns_2nd] = 피를 엮은 가시 / Bloodwoven Thorn; [BloomingThorns_3rd] = 피로 빚은 가시 / Bloodmolded Thorn; [FestivalFever] = 축제의 열기 / Festive Fever
   EN: Gains a new pattern when this unit's HP drops to 33% or less for the first time\n\nUpon pattern change,\n- Raise Min & Max Speed values by 2\n- Uses a powerful Skill; then weakens Resistances against Slash, Pierce, and Blunt (+0.5)\n- Convert [BloomingThorns] and [BloomingThorns_2nd] on self to [BloomingThorns_3rd]\n- All allies gain 5 [FestivalFever] and 5 [BloomingThorns] at every turn
   PL: Gdy HP po raz pierwszy spadnie do 33% maks. HP lub niżej, wzorzec się nasila\n\nPo zmianie wzorca\n- Minimalna i maks. szybkość +2\n- Używa potężnej umiejętności, po czym odporności na Cięcie, Przebicie i Uderzenie słabną (+0,5)\n- Efekty [BloomingThorns], [BloomingThorns_2nd] na sobie zmieniają się w: [BloomingThorns_3rd]\n- Co turę wszyscy sojusznicy zyskują: [FestivalFever] 5, [BloomingThorns] 5
697. [[a1c7p2] Pasywka wroga [838106] — nazwa] 이렇게 끝나서는 안 돼
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838106].name
   limit: do 40 znaków
   EN: This isn't how it ends
   PL: Tak to się nie może skończyć
698. [[a1c7p2] Pasywka wroga [838106] — opis] 턴 종료 시 살아있는 아군이 없고 추가로 등장할 수 있는 아군도 없는 경우, 다음 턴에 [FestivalFever], [IncompleteParade]를 전부 소모하고 흐트러짐 상태가 됨 (턴 시작 시 살아있는 아군이 없는 경우에는 즉시 발동)\n\n흐트러진 다음 턴에 권속 혈귀 2명을 소환함
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838106].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [FestivalFever], [IncompleteParade]
   znaczenie tagów: [FestivalFever] = 축제의 열기 / Festive Fever; [IncompleteParade] = 불완전한 퍼레이드 / Imperfect Parade
   EN: Turn End: If there are no surviving allies nor Backup allies, consume all [FestivalFever] and [IncompleteParade] next turn and become Staggered (activates immediately if there are no surviving allies at Turn Start)\n\nIn the turn after this unit is Staggered, summon 2 Kindred Bloodfiends
   PL: Jeśli na koniec tury nie ma żywych sojuszników ani sojuszników mogących jeszcze dołączyć, w następnej turze zużywa całość: [FestivalFever], [IncompleteParade] i wpada w stan przełamania (jeśli brak żywych sojuszników na początku tury, aktywuje się od razu)\n\nW turze po przełamaniu przywołuje 2 Krwiopijców-krewniaków
699. [[a1c7p2] Pasywka wroga [838107] — nazwa] 혈찬
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838107].name
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [[a1c7p2] Pasywka wroga [838107] — opis] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함. 이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피가 더욱 크게 드러난다.
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838107].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will fill the surface.
   PL: Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [BloodDinner] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Laceration].\nGdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.
701. [[a1c7p2] Pasywka wroga [838108] — nazwa] 굶주림과 노쇠
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838108].name
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [[a1c7p2] Pasywka wroga [838108] — opis] 전투 시작 시, [StarvingDolcineaOne] 얻음
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838108].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StarvingDolcineaOne]
   znaczenie tagów: [StarvingDolcineaOne] = 노쇠 / Withered
   EN: Gain [StarvingDolcineaOne] at the start of the Encounter
   PL: Na początku walki zyskuje: [StarvingDolcineaOne]
703. [[a1c7p2] Pasywka wroga [838901] — nazwa] 하얀 달의 기사
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838901].name
   (powtórzenie elementu 417 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[a1c7p2] Pasywka wroga [838901] — opis] 받는 피해량 -20%\n합 패배시 [Enhancement] 3 얻음
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Damage Taken -20%\nGain 3 [Enhancement] on Clash Lose
   PL: Otrzymywane obrażenia -20%\nPo przegranym starciu zyskuje: [Enhancement] 3
705. [[a1c7p2] Pasywka wroga [838902] — nazwa] 아슬아슬한 승부
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838902].name
   limit: do 40 znaków
   EN: A Close Match
   PL: Wyrównany pojedynek
706. [[a1c7p2] Pasywka wroga [838902] — opis] 동일한 대상과의 합이 10합 이상이면, 합 판정 시 합 위력이 현재 (합 횟수 / 10)만큼 랜덤하게 증가 또는 감소함. (소수점 버림)
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838902].desc
   limit: do 160 znaków
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count / 10) in a Clash. (rounded down)
   PL: Jeśli starcie z tym samym celem trwa co najmniej 10 rund, przy rozstrzyganiu siła starcia losowo rośnie lub maleje o (liczba starć / 10). (z zaokrągleniem w dół)

## [a1c7p2] Pasywka wroga: Passives_Enemy-a1c7p2
- plik gry: `Passives_Enemy-a1c7p2.json`

707. [[a1c7p2] Pasywka wroga [9015801] — nazwa] 어설픈 흡혈
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9015801].name
   limit: do 40 znaków
   EN: Clumsy Bloodsucking
   PL: Niezdarne wysysanie krwi
708. [[a1c7p2] Pasywka wroga [9015801] — opis] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 5 ~ 10% 만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9015801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Hit, if the target has [Laceration], heal by 5~10% of damage dealt
   PL: Jeśli przy trafieniu atakiem cel ma efekt [Laceration], odzyskuje HP równe 5 ~ 10% zadanych obrażeń
709. [[a1c7p2] Pasywka wroga [9017501] — nazwa] 축제 분위기
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017501].name
   limit: do 40 znaków
   EN: Festive Mood
   PL: Festynowy nastrój
710. [[a1c7p2] Pasywka wroga [9017501] — opis] 스킬 효과로 긍정적 버프 효과를 얻을 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 이번 턴에 사망한 아군의 수만큼 [FestivalFever]를 잃음\n턴 종료 시, 자신의 [FestivalFever]만큼 정신력을 회복 (정신력이 -45일 때는 발동하지 않음)\n\n턴 종료 시 [FestivalFever]가 8 이상이면 다음 턴에 강력한 스킬을 사용
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017501].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [FestivalFever]
   znaczenie tagów: [FestivalFever] = 축제의 열기 / Festive Fever
   EN: Gain 1 [FestivalFever] every time this unit gains positive buff with Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: lose [FestivalFever] equal to the number of allies that were killed this turn\nTurn End: heal SP equal to [FestivalFever] on self (does not activate at -45 SP)\n\nTurn End: at 8+ [FestivalFever], use a powerful Skill next turn
   PL: Za każde zyskanie z umiejętności pozytywnego wzmocnienia zyskuje: [FestivalFever] 1 (1 raz na rodzaj)\n\nNa początku tury zyskuje: [FestivalFever] za każdego innego sojusznika (maks. 3)\nNa koniec tury traci: [FestivalFever] za każdego sojusznika, który ginie w tej turze\nNa koniec tury odzyskuje Poczytalność o wartości efektu [FestivalFever] na sobie (nie aktywuje się przy Poczytalności -45)\n\nJeśli na koniec tury [FestivalFever] wynosi co najmniej 8, w następnej turze używa potężnej umiejętności
711. [[a1c7p2] Pasywka wroga [9017502] — nazwa] 흡혈
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017502].name
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [[a1c7p2] Pasywka wroga [9017502] — opis] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 20%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017502].desc
   (powtórzenie elementu 354 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [[a1c7p2] Pasywka wroga [9017503] — nazwa] 혈액 경화
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017503].name
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [[a1c7p2] Pasywka wroga [9017503] — opis] 공격 종료시 대상의 [Laceration]이 5 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017503].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [[a1c7p2] Pasywka wroga [9017504] — nazwa] 피의 갈증
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017504].name
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [[a1c7p2] Pasywka wroga [9017504] — opis] - [Laceration]이 부여된 대상을 우선적으로 공격\n- 턴 종료 시 이번 턴에 피해를 입히지 못한 경우, 다음 턴에 취약 2, 공격 레벨 증가 2를 얻음\n- 턴 종료 시 이번 턴에 피해를 입혔다면, 정신력 5 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017504].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vulnerable]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile
   EN: - Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 Offense Level Up next turn\n- Turn End: if this unit dealt damage this turn, heal 5 SP
   PL: - Atakuje najpierw cele z efektem [Laceration]\n- Jeśli na koniec tury nie zadaje w niej obrażeń, zyskuje na następną turę: Podatność 2, Wzrost Poziomu Ataku 2\n- Jeśli na koniec tury zadaje w niej obrażenia, odzyskuje 5 pkt Poczytalności
717. [[a1c7p2] Pasywka wroga [9017505] — nazwa] 혈찬
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017505].name
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [[a1c7p2] Pasywka wroga [9017505] — opis] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피를 드러낸다.
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017505].desc
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [[a1c7p2] Pasywka wroga [9017506] — nazwa] 굶주림과 노쇠
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017506].name
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [[a1c7p2] Pasywka wroga [9017506] — opis] 전투 시작 시, [StarvingDolcineaServant] 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017506].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StarvingDolcineaServant]
   znaczenie tagów: [StarvingDolcineaServant] = 노쇠 / Withered
   EN: Gain [StarvingDolcineaServant] at the start of the Encounter
   PL: Na początku walki zyskuje: [StarvingDolcineaServant]
721. [[a1c7p2] Pasywka wroga [9017301] — nazwa] 축제 소리
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017301].name
   limit: do 40 znaków
   EN: Festive Sounds
   PL: Odgłosy festynu
722. [[a1c7p2] Pasywka wroga [9017301] — opis] 스킬 효과로 긍정적 버프 효과를 얻을 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 이번 턴에 사망한 아군의 수만큼 [FestivalFever]를 잃음\n\n[FestivalFever]가 8 이상이면 강력한 스킬을 사용
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017301].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [FestivalFever]
   znaczenie tagów: [FestivalFever] = 축제의 열기 / Festive Fever
   EN: Gain 1 [FestivalFever] every time this unit gains positive buff with Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: lose [FestivalFever] equal to the number of allies that were killed this turn\n\nTurn End: at 8+ [FestivalFever], use a powerful Skill next turn
   PL: Za każde zyskanie z umiejętności pozytywnego wzmocnienia zyskuje: [FestivalFever] 1 (1 raz na rodzaj)\n\nNa początku tury zyskuje: [FestivalFever] za każdego innego sojusznika (maks. 3)\nNa koniec tury traci: [FestivalFever] za każdego sojusznika, który ginie w tej turze\n\nJeśli [FestivalFever] wynosi co najmniej 8, używa potężnej umiejętności
723. [[a1c7p2] Pasywka wroga [9017302] — nazwa] 흡혈
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017302].name
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [[a1c7p2] Pasywka wroga [9017302] — opis] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017302].desc
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [[a1c7p2] Pasywka wroga [9017303] — nazwa] 혈액 경화
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017303].name
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [[a1c7p2] Pasywka wroga [9017303] — opis] 공격 종료시 대상의 [Laceration]이 8 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017303].desc
   (powtórzenie elementu 348 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [[a1c7p2] Pasywka wroga [9017304] — nazwa] 피의 갈증
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017304].name
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [[a1c7p2] Pasywka wroga [9017304] — opis] [Laceration]이 부여된 대상을 우선적으로 공격\n턴 종료 시 이번 턴에 피해를 입히지 못한 경우, 다음 턴에 [Vulnerable] 2, [AttackUp] 2를 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017304].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vulnerable], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 [AttackUp] next turn
   PL: Atakuje najpierw cele z efektem [Laceration]\nJeśli na koniec tury nie zadaje w niej obrażeń, zyskuje na następną turę: [Vulnerable] 2, [AttackUp] 2
729. [[a1c7p2] Pasywka wroga [9017305] — nazwa] 피주머니
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017305].name
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [[a1c7p2] Pasywka wroga [9017305] — opis] 피격 시 자신의 [Laceration] 횟수 1 증가\n체력이 20% 감소할 때마다 [HardenedBlood] 1, [BloomingThorns] 2 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017305].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [HardenedBlood], [BloomingThorns], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood; [BloomingThorns] = 피어나는 가시 / Blooming Thorn; [BloodDinner] = 혈찬 / Bloodfeast
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] and 2 [BloomingThorns] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30 upon death
   PL: Po przyjęciu ciosu [Laceration] na sobie: licznik +1\nZa każde 20% utraconego HP zyskuje: [HardenedBlood] 1, [BloomingThorns] 2.\nJeśli wśród sojuszników lub wrogów jest Krwiopijca, po śmierci [BloodDinner] rośnie o 30
731. [[a1c7p2] Pasywka wroga [9017101] — nazwa] 굶주림과 노쇠
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017101].name
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [[a1c7p2] Pasywka wroga [9017101] — opis] 전투 시작 시, [StarvingPriestOne] 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StarvingPriestOne]
   znaczenie tagów: [StarvingPriestOne] = 노쇠 / Withered
   EN: Gain [StarvingPriestOne] at the start of the Encounter
   PL: Na początku walki zyskuje: [StarvingPriestOne]

## [a1c7p3] Wróg / część: Enemies-a1c7p3
- plik gry: `Enemies-a1c7p3.json`

733. [[a1c7p3] Wróg / część [90162] — nazwa] 움튼 피주머니
   źródło: Enemies-a1c7p3.json :: dataList[id=90162].name
   limit: do 40 znaków
   EN: Budding Bloodbag
   PL: Pączkujący Bukłak Krwi
734. [[a1c7p3] Wróg / część [90162] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=90162].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [[a1c7p3] Wróg / część [8394] — nazwa] 움튼 츠바이 해결사
   źródło: Enemies-a1c7p3.json :: dataList[id=8394].name
   limit: do 40 znaków
   EN: Budding Zwei Fixer
   PL: Pączkujący Fikser Zwei
736. [[a1c7p3] Wróg / część [8394] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8394].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [[a1c7p3] Wróg / część [90166] — nazwa] 피어난 혈귀
   źródło: Enemies-a1c7p3.json :: dataList[id=90166].name
   limit: do 40 znaków
   EN: Budding Bloodfiend
   PL: Rozkwitający Krwiopijca
738. [[a1c7p3] Wróg / część [90166] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=90166].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [[a1c7p3] Wróg / część [90167] — nazwa] 만발한 혈귀
   źródło: Enemies-a1c7p3.json :: dataList[id=90167].name
   limit: do 40 znaków
   EN: Blossomed Bloodfiend
   PL: Rozkwitły Krwiopijca
740. [[a1c7p3] Wróg / część [90167] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=90167].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [[a1c7p3] Wróg / część [90168] — nazwa] 만개한 혈귀
   źródło: Enemies-a1c7p3.json :: dataList[id=90168].name
   limit: do 40 znaków
   EN: Bloomed Bloodfiend
   PL: W pełni rozkwitły Krwiopijca
742. [[a1c7p3] Wróg / część [90168] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=90168].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [[a1c7p3] Wróg / część [8373] — nazwa] 색욕 죄종?
   źródło: Enemies-a1c7p3.json :: dataList[id=8373].name
   limit: do 40 znaków
   EN: Peccatulum Luxuriae?
   PL: Peccatulum Luxuriae?
744. [[a1c7p3] Wróg / część [8373] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8373].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [[a1c7p3] Wróg / część [8374] — nazwa] 오만 죄종?
   źródło: Enemies-a1c7p3.json :: dataList[id=8374].name
   limit: do 40 znaków
   EN: Peccatulum Superbiae?
   PL: Peccatulum Superbiae?
746. [[a1c7p3] Wróg / część [8374] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8374].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [[a1c7p3] Wróg / część [8375] — nazwa] 움튼 서부 섕크 해결사
   źródło: Enemies-a1c7p3.json :: dataList[id=8375].name
   limit: do 40 znaków
   EN: Budding Cinq West Fixer
   PL: Pączkujący Fikser Cinq Zachód
748. [[a1c7p3] Wróg / część [8375] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8375].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [[a1c7p3] Wróg / część [8376] — nazwa] 장미 사냥꾼
   źródło: Enemies-a1c7p3.json :: dataList[id=8376].name
   limit: do 40 znaków
   EN: Rose Hunter
   PL: Łowczyni Róż
750. [[a1c7p3] Wróg / część [8376] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8376].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [[a1c7p3] Wróg / część [8377] — nazwa] 가시 올가미
   źródło: Enemies-a1c7p3.json :: dataList[id=8377].name
   limit: do 40 znaków
   EN: Barbed Lasso
   PL: Kolczasta Pętla
752. [[a1c7p3] Wróg / część [8377] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8377].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [[a1c7p3] Wróg / część [8378] — nazwa] 신부
   źródło: Enemies-a1c7p3.json :: dataList[id=8378].name
   limit: do 40 znaków
   EN: The Priest
   PL: Proboszcz
754. [[a1c7p3] Wróg / część [8378] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8378].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [[a1c7p3] Wróg / część [8379] — nazwa] 아파하는 테디
   źródło: Enemies-a1c7p3.json :: dataList[id=8379].name
   limit: do 40 znaków
   EN: Hurting Teddy Bear
   PL: Obolały Miś
756. [[a1c7p3] Wróg / część [8379] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8379].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [[a1c7p3] Wróg / część [8380] — nazwa] 산초
   źródło: Enemies-a1c7p3.json :: dataList[id=8380].name
   limit: do 40 znaków
   EN: Sancho
   PL: Sancho
758. [[a1c7p3] Wróg / część [8380] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8380].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
759. [[a1c7p3] Wróg / część [8395] — nazwa] 이발사
   źródło: Enemies-a1c7p3.json :: dataList[id=8395].name
   limit: do 40 znaków
   EN: The Barber
   PL: Balwierz
760. [[a1c7p3] Wróg / część [8395] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8395].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [[a1c7p3] Wróg / część [8396] — nazwa] 돌시네아
   źródło: Enemies-a1c7p3.json :: dataList[id=8396].name
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [[a1c7p3] Wróg / część [8396] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8396].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [[a1c7p3] Wróg / część [8403] — nazwa] 곤돌라
   źródło: Enemies-a1c7p3.json :: dataList[id=8403].name
   limit: do 40 znaków
   EN: Gondola
   PL: Gondola
764. [[a1c7p3] Wróg / część [8403] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8403].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [[a1c7p3] Wróg / część [8411] — nazwa] 굳어진 꿈
   źródło: Enemies-a1c7p3.json :: dataList[id=8411].name
   limit: do 40 znaków
   EN: Coagulated Dream
   PL: Skrzepły Sen
766. [[a1c7p3] Wróg / część [8411] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8411].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [[a1c7p3] Wróg / część [8412] — nazwa] 꿰뚫은 창
   źródło: Enemies-a1c7p3.json :: dataList[id=8412].name
   limit: do 40 znaków
   EN: Impaling Spear
   PL: Przebijająca Włócznia
768. [[a1c7p3] Wróg / część [8412] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8412].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [[a1c7p3] Wróg / część [90165] — nazwa] 움튼 서부 츠바이 해결사
   źródło: Enemies-a1c7p3.json :: dataList[id=90165].name
   limit: do 40 znaków
   EN: Budding Zwei West Fixer
   PL: Pączkujący Fikser Zwei Zachód
770. [[a1c7p3] Wróg / część [90165] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=90165].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [[a1c7p3] Wróg / część [8410] — nazwa] 돈키호테
   źródło: Enemies-a1c7p3.json :: dataList[id=8410].name
   limit: do 40 znaków
   EN: Don Quixote
   PL: Don Quixote
772. [[a1c7p3] Wróg / część [8410] — opis] 보스
   źródło: Enemies-a1c7p3.json :: dataList[id=8410].desc
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [[a1c7p3] Wróg / część [8413] — nazwa] 꿈꾸는 모험의 기억
   źródło: Enemies-a1c7p3.json :: dataList[id=8413].name
   limit: do 50 znaków
   EN: Memories of the Dreaming Adventure
   PL: Wspomnienia Wyśnionej Przygody
774. [[a1c7p3] Wróg / część [8413] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=8413].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [[a1c7p3] Wróg / część [8390] — nazwa] 돈키호테
   źródło: Enemies-a1c7p3.json :: dataList[id=8390].name
   (powtórzenie elementu 771 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [[a1c7p3] Wróg / część [8390] — opis] 보스
   źródło: Enemies-a1c7p3.json :: dataList[id=8390].desc
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [[a1c7p3] Wróg / część [839001] — nazwa] 대관람차
   źródło: Enemies-a1c7p3.json :: dataList[id=839001].name
   limit: do 40 znaków
   EN: The Wheel of La Manchaland
   PL: Diabelski Młyn La Manchalandu
778. [[a1c7p3] Wróg / część [839001] — opis] 보스
   źródło: Enemies-a1c7p3.json :: dataList[id=839001].desc
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
779. [[a1c7p3] Wróg / część [840301] — nazwa] 곤돌라
   źródło: Enemies-a1c7p3.json :: dataList[id=840301].name
   (powtórzenie elementu 763 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [[a1c7p3] Wróg / część [840301] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=840301].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [[a1c7p3] Wróg / część [841101] — nazwa] 꿈 조각
   źródło: Enemies-a1c7p3.json :: dataList[id=841101].name
   limit: do 40 znaków
   EN: Dreamshard
   PL: Odłamek Snu
782. [[a1c7p3] Wróg / część [841101] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=841101].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [[a1c7p3] Wróg / część [841201] — nazwa] 경혈 조각
   źródło: Enemies-a1c7p3.json :: dataList[id=841201].name
   limit: do 40 znaków
   EN: Hardblood Fragment
   PL: Odłamek Twardej Krwi
784. [[a1c7p3] Wróg / część [841201] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=841201].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [[a1c7p3] Wróg / część [841301] — nazwa] 모험의 기억
   źródło: Enemies-a1c7p3.json :: dataList[id=841301].name
   limit: do 40 znaków
   EN: Memories of the Adventure
   PL: Wspomnienia Przygody
786. [[a1c7p3] Wróg / część [841301] — opis] 잡몹
   źródło: Enemies-a1c7p3.json :: dataList[id=841301].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c7p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c7p3
- grupa rozdziału/trybu: `a1c7p3` · plik: `Skills_Abnormality-a1c7p3.json`

787. [Umiejętność wroga [837801] (ulepszenie 1) — nazwa] 씻을 수 없는 죄를...
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837801].levelList[level=1].name
   limit: do 40 znaków
   EN: This Unforgivable Sin...
   PL: Niezmywalny grzech…
788. [Umiejętność wroga [837801] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration] 20 부여, 자신의 [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain 20 [Laceration] and +1 [Laceration] Count
   PL: [WhenUse] Nakłada na siebie: [Laceration] 20; [Laceration] na sobie: licznik +1
789. [Umiejętność wroga [837801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [837802] (ulepszenie 1) — nazwa] 마땅한 벌을...
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837802].levelList[level=1].name
   limit: do 40 znaków
   EN: The Deserved Penance...
   PL: Zasłużona kara…
791. [Umiejętność wroga [837802] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration] 20 부여, 자신의 [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837802].levelList[level=1].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [837802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [Umiejętność wroga [837802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [Umiejętność wroga [837803] (ulepszenie 1) — nazwa] 오늘 피에 대한 생각을 했나?
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837803].levelList[level=1].name
   limit: do 50 znaków
   EN: Did you think about blood today?
   PL: Myślałeś dziś o krwi?
795. [Umiejętność wroga [837803] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration] 10 부여\n[WhenUse] [BloodDinner]을 최대 30까지 소모하여 체력이 가장 낮은 아군의 (본체와 부위의) 체력을 (소모한 [BloodDinner]x2) 만큼 회복 (본인 제외. 소수점 버림)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837803].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodDinner]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [WhenUse] Gain 10 [Laceration]\n[WhenUse] Consume up to 30 [BloodDinner]: heal the Core and the Part of the ally with the least HP by ([BloodDinner] consumed x 2). (excludes self; rounded down)
   PL: [WhenUse] Nakłada na siebie: [Laceration] 10\n[WhenUse] Zużywa do 30: [BloodDinner]; sojusznik z najniższym HP odzyskuje (w Korpusie i częściach) HP równe (zużyta wartość x2) (poza tą jednostką, z zaokrągleniem w dół)
796. [Umiejętność wroga [837803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
797. [Umiejętność wroga [837803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [WornHeart]과 [BloodyHand] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WornHeart], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WornHeart] = 닳아버린 마음 / Ailing Heart; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 2 [WornHeart] and [BloodyHand]
   PL: [OnSucceedAttack] Zyskuje: [WornHeart], [BloodyHand] 2
798. [Umiejętność wroga [837804] (ulepszenie 1) — nazwa] 여전히 피가 생각 나나?
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].name
   limit: do 50 znaków
   EN: Are you still thinking about blood?
   PL: Wciąż myślisz o krwi?
799. [Umiejętność wroga [837804] (ulepszenie 1) — opis] [WhenUse] 자신에게 [Laceration] 10 부여\n[WhenUse] [BloodDinner]을 최대 20까지 소모하여 자신과 체력이 가장 낮은 아군의 (본체와 부위의) 체력을 (소모한 [BloodDinner] x2) 만큼 회복\n- 아군이 존재하지 않으면, 대신 자신의 체력을 회복량만큼 추가로 회복
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodDinner]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [WhenUse] Gain 10 [Laceration]\n[WhenUse] Consume up to 20 [BloodDinner]: heal self and the ally(the Core and the Part) with the least HP by ([BloodDinner] consumed x 2).\n- If there are no remaining allies, double the healing on self
   PL: [WhenUse] Nakłada na siebie: [Laceration] 10\n[WhenUse] Zużywa do 20: [BloodDinner]; ta jednostka i sojusznik z najniższym HP odzyskują (w Korpusie i częściach) HP równe (zużyta wartość x2)\n- Bez sojuszników: zamiast tego dodatkowo odzyskuje HP o wartości leczenia
800. [Umiejętność wroga [837804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Umiejętność wroga [837804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [837804] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 50% 이상이면, 자신의 [Laceration]을 발동시킴. 자신의 [Laceration] 횟수 1 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] At 50%+ HP, activate [Laceration] on self. Lose 1 [Laceration] Count on self
   PL: [OnSucceedAttack] Przy co najmniej 50% maks. HP wywołuje efekt [Laceration] na sobie; [Laceration]: licznik -1
803. [Umiejętność wroga [837804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [WornHeart]과 [BloodyHand] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WornHeart], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WornHeart] = 닳아버린 마음 / Ailing Heart; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 3 [WornHeart] and [BloodyHand]
   PL: [OnSucceedAttack] Zyskuje: [WornHeart], [BloodyHand] 3
804. [Umiejętność wroga [837804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [WornHeart]이 10이면, [BloodyHand]을 추가로 3 얻고 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WornHeart], [BloodyHand], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WornHeart] = 닳아버린 마음 / Ailing Heart; [BloodyHand] = 피로 물든 손 / Bloodied Hand; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] At 10 [WornHeart], gain 3 additional [BloodyHand] and gain 1 [AttackUp] next turn
   PL: [OnSucceedAttack] Jeśli [WornHeart] wynosi 10, zyskuje dodatkowo: [BloodyHand] 3 oraz na następną turę: [AttackUp] 1
805. [Umiejętność wroga [837805] (ulepszenie 1) — nazwa] 더 많은 피를...!
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837805].levelList[level=1].name
   limit: do 40 znaków
   EN: More, more blood...!
   PL: Więcej krwi…!
806. [Umiejętność wroga [837805] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 50 소모하여, 소모한 [BloodDinner] 10당 [BloodyHand] 1 얻음\n[WhenUse] 자신에게 [Laceration]을 10 부여\n[WhenUse] [BloodyHand] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837805].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodyHand], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodyHand] = 피로 물든 손 / Bloodied Hand; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume up to 50 [BloodDinner] and gain 1 [BloodyHand] for every 10 [BloodDinner] consumed\n[WhenUse] Gain 10 [Laceration]\n[WhenUse] Gain 3 [BloodyHand]
   PL: [WhenUse] Zużywa do 50: [BloodDinner]; za każde 10: [BloodyHand] 1\n[WhenUse] Nakłada na siebie: [Laceration] 10\n[WhenUse] Zyskuje: [BloodyHand] 3
807. [Umiejętność wroga [837805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 5 당, [BloodyHand] 1 얻음 (최대 5)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodyHand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodyHand] = 피로 물든 손 / Bloodied Hand
   EN: [OnSucceedAttack] Gain 1 [BloodyHand] for every 5 [Laceration] on the target (max 5)
   PL: [OnSucceedAttack] Za każde 5 pkt efektu [Laceration] celu zyskuje: [BloodyHand] 1 (maks. 5)
808. [Umiejętność wroga [837806] (ulepszenie 1) — nazwa] 이토록 풍요로울 수가...
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].name
   limit: do 40 znaków
   EN: How Bountiful...
   PL: Jakaż obfitość…
809. [Umiejętność wroga [837806] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] [BloodDinner]을 최대 30 소모하여, 소모한 [BloodDinner] 10당 코인 위력 +1 (첫번째 코인의 공격 종료시 효과 소멸)\n[DefeatDuel] 다음 턴에 [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodDinner], [DefeatDuel], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] Consume up to 30 [BloodDinner]: gain Coin Power +1 for every 10 [BloodDinner] consumed (effect expires after the first Coin attack)\n[DefeatDuel] Gain 1 [Vulnerable] next turn
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zużywa do 30: [BloodDinner]; za każde 10: moc monety +1 (efekt znika po ataku pierwszą monetą)\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 1
810. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 피해량만큼 체력 회복 (최대 30)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal HP equal to damage dealt (Max 30)
   PL: [OnSucceedAttack] Odzyskuje HP równe zadanym obrażeniom (maks. 30)
814. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 이 스킬에서 [BloodDinner]을 30 소모했고, [BloodyHand_3rd]이 30이면 이 코인 1회 재사용
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodDinner], [BloodyHand_3rd]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodyHand_3rd] = 피로 물든 손 III / Bloodied Hand III
   EN: [OnSucceedAttack] If this Skill consumed 30 [BloodDinner], and if this unit is at 30+ [BloodyHand_3rd], Reuse this Coin once
   PL: [OnSucceedAttack] Jeśli ta umiejętność zużywa 30 pkt efektu [BloodDinner], a [BloodyHand_3rd] wynosi 30, ponownie używa tej monety (1 raz)
815. [Umiejętność wroga [837806] (ulepszenie 1) — moneta 3, efekt 3 — opis] - 이 스킬에서 [BloodDinner]을 소모하지 못했으면, 자신에게 [Laceration] 20 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837806].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloodDinner], [Laceration]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed
   EN: - If this unit failed to consume [BloodDinner] with this Skill, gain 20 [Laceration]
   PL: - Jeśli ta umiejętność nie zużywa efektu [BloodDinner], nakłada na siebie: [Laceration] 20
816. [Umiejętność wroga [837807] (ulepszenie 1) — nazwa] 가족을 위한 헌신
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837807].levelList[level=1].name
   limit: do 40 znaków
   EN: Sacrifice for the Family
   PL: Poświęcenie dla rodziny
817. [Umiejętność wroga [837807] (ulepszenie 1) — opis] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 이상이면, 자신의 [Laceration]을 발동시킴 (최대 3회. 발동된 횟수만큼 출혈 횟수 감소. 이 피해로 흐트러지지 않음)\n[StartBattle] 모든 아군의 정신력 5 회복 (자신 포함)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837807].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] At 50%+ HP, activate [Laceration] on self (max 3 times; reduce Bleed Count every time it is activated; cannot be Staggered from this damage)\n[StartBattle] All allies heal 5 SP (including self)
   PL: [StartBattle] Jeśli własne HP wynosi co najmniej 50% maks. HP, wywołuje efekt [Laceration] na sobie (maks. 3 razy. Licznik Krwawienia maleje o liczbę wywołań. Te obrażenia nie przełamują)\n[StartBattle] Wszyscy sojusznicy odzyskują 5 pkt Poczytalności (także ta jednostka)
818. [Umiejętność wroga [837808] (ulepszenie 1) — nazwa] 피를...
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837808].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood...
   PL: Krwi…
819. [Umiejętność wroga [837808] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Laceration]이 6 이상 있으면 피해량 +20%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837808].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], deal +20% damage
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: obrażenia +20%
820. [Umiejętność wroga [837808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Umiejętność wroga [837808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Umiejętność wroga [837901] (ulepszenie 1) — nazwa] 애정표현
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].name
   limit: do 40 znaków
   EN: Expression of Love
   PL: Okazywanie czułości
823. [Umiejętność wroga [837901] (ulepszenie 1) — opis] 부정적인 효과가 적은 대상을 우선으로 지정\n[WhenUse] 대상에게 부정적인 효과가 없으면, 다음 턴에 '거친 애정표현'을 사용\n\n[WhenUse] 대상이 보유한 부정적 효과의 종류 수가 자신의 [FaintMemory] 보다 많으면, 다음 턴에 '서글픈 포옹'을 사용
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FaintMemory]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FaintMemory] = 아련한 기억 / Faint Memories
   EN: Prioritizes targets with the least number of negative effects\n[WhenUse] If the target does not have any negative effects, use 'Rough Expression of Love' next turn\n\n[WhenUse] If target has more negative effects than [FaintMemory] on self, use 'A Sad Embrace' next turn
   PL: Najpierw wyznacza cel z małą liczbą negatywnych efektów\n[WhenUse] Jeśli cel nie ma negatywnych efektów, w następnej turze używa ‘Szorstkiej czułości’\n\n[WhenUse] Jeśli liczba rodzajów negatywnych efektów celu jest większa niż własny [FaintMemory], w następnej turze używa ‘Smutnego uścisku’
824. [Umiejętność wroga [837901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Umiejętność wroga [837901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AffectionTeddy] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AffectionTeddy]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AffectionTeddy] = 애착 / Attachment
   EN: [OnSucceedAttack] Inflict 4 [AffectionTeddy]
   PL: [OnSucceedAttack] Nakłada: [AffectionTeddy] 4
826. [Umiejętność wroga [837901] (ulepszenie 1) — moneta 1, efekt 3 — opis] [WinDuelAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Vulnerable]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Vulnerable] = 취약 / Fragile
   EN: [WinDuelAttack] Inflict 2 [Vulnerable] next turn
   PL: [WinDuelAttack] Nakłada na następną turę: [Vulnerable] 2
827. [Umiejętność wroga [837902] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837902].levelList[level=1].name
   limit: do 40 znaków
   EN: Clawing
   PL: Drapnięcie
828. [Umiejętność wroga [837902] (ulepszenie 1) — opis] 부정적인 효과가 적은 대상을 우선으로 지정\n[WinDuel] 다음 턴에 [AffectionTeddy] 3 부여\n[DefeatDuel] 다음 턴에 [AffectionTeddy] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837902].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [AffectionTeddy], [DefeatDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [AffectionTeddy] = 애착 / Attachment; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with the least number of negative effects\n[WinDuel] Inflict 3 [AffectionTeddy] next turn\n[DefeatDuel] Inflict 1 [AffectionTeddy] next turn
   PL: Najpierw wyznacza cel z małą liczbą negatywnych efektów\n[WinDuel] Nakłada na następną turę: [AffectionTeddy] 3\n[DefeatDuel] Nakłada na następną turę: [AffectionTeddy] 1
829. [Umiejętność wroga [837902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
830. [Umiejętność wroga [837902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 2 [NailPersonality]
   PL: [OnSucceedAttack] Nakłada: [NailPersonality] 2
831. [Umiejętność wroga [837903] (ulepszenie 1) — nazwa] 마구 할퀴기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837903].levelList[level=1].name
   limit: do 40 znaków
   EN: Violent Clawing
   PL: Dzikie drapanie
832. [Umiejętność wroga [837903] (ulepszenie 1) — opis] 부정적인 효과가 적은 대상을 우선으로 지정\n[WinDuel] 다음 턴에 [AffectionTeddy] 3 부여\n[DefeatDuel] 다음 턴에 [AffectionTeddy] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837903].levelList[level=1].desc
   (powtórzenie elementu 828 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Umiejętność wroga [837903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Umiejętność wroga [837903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 3 [Curse]
   PL: [OnSucceedAttack] Nakłada: [Curse] 3
835. [Umiejętność wroga [837904] (ulepszenie 1) — nazwa] 소심한 애정 표현
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837904].levelList[level=1].name
   limit: do 40 znaków
   EN: Timid Expression of Love
   PL: Nieśmiała czułość
836. [Umiejętność wroga [837904] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [Disarming] 2 부여\n[WhenUse] [Curse] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Disarming], [Curse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Disarming] = 수비 위력 감소 / Defense Power Down; [Curse] = 저주 / Curse
   EN: [DuelCounter]\n[WhenUse] Inflict 2 [Disarming] next turn\n[WhenUse] Inflict 1 [Curse]
   PL: [DuelCounter]\n[WhenUse] Nakłada na następną turę: [Disarming] 2\n[WhenUse] Nakłada: [Curse] 1
837. [Umiejętność wroga [837904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Umiejętność wroga [837904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [AffectionTeddy]이 있으면, [AffectionTeddy]을 소모하여 그 수치만큼 [Curse]와 [NailPersonality] 부여 (최대 4 소모)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AffectionTeddy], [Curse], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AffectionTeddy] = 애착 / Attachment; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] If target has [AffectionTeddy], consume [AffectionTeddy] and inflict [Curse] and [NailPersonality] equal to the value of [AffectionTeddy] consumed (consumes up to 4)
   PL: [OnSucceedAttack] Jeśli cel ma efekt [AffectionTeddy], zużywa go i nakłada: [Curse] i [NailPersonality] o zużytej wartości (zużywa maks. 4)
839. [Umiejętność wroga [837904] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Curse]가 4 이상이면, 대상의 [Curse] 4를 소모하여 [CursePackage] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837904].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse], [CursePackage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse; [CursePackage] = 저주 꾸러미 / Box of Curses
   EN: [OnSucceedAttack] If target has 4+ [Curse], consume 4 [Curse] on the target and inflict 1 [CursePackage]
   PL: [OnSucceedAttack] Jeśli [Curse] celu wynosi co najmniej 4, zużywa 4 pkt tego efektu i nakłada: [CursePackage] 1
840. [Umiejętność wroga [837905] (ulepszenie 1) — nazwa] 거친 애정표현
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].name
   limit: do 40 znaków
   EN: Rough Expression of Love
   PL: Szorstka czułość
841. [Umiejętność wroga [837905] (ulepszenie 1) — opis] [CantChangeTarget]\n직전 턴에 '애정 표현'으로 합을 한 대상을 지정
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantChangeTarget]\nTargets the target this unit Clashed with 'Expression of Love' last turn
   PL: [CantChangeTarget]\nWyznacza cel, z którym w poprzedniej turze było starcie przy ‘Nieśmiałej czułości’
842. [Umiejętność wroga [837905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [837905] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상에게 부정적인 효과가 없으면 피해량 +100%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If the target does not have any negative effects, deal +100% damage
   PL: Jeśli cel nie ma negatywnych efektów: obrażenia +100%
844. [Umiejętność wroga [837905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Curse] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 834 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Umiejętność wroga [837905] (ulepszenie 1) — moneta 1, efekt 4 — opis] [WinDuelAttack] [NailPersonality] 6 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [NailPersonality]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [NailPersonality] = 못 / Nails
   EN: [WinDuelAttack] Inflict 6 [NailPersonality]
   PL: [WinDuelAttack] Nakłada: [NailPersonality] 6
846. [Umiejętność wroga [837906] (ulepszenie 1) — nazwa] 서글픈 포옹
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].name
   limit: do 40 znaków
   EN: A Sad Embrace
   PL: Smutny uścisk
847. [Umiejętność wroga [837906] (ulepszenie 1) — opis] [CantChangeTarget]\n직전 턴에 '애정 표현'으로 합을 한 대상을 지정\n대상에게 입히는 피해량이 0으로 고정\n[StartBattle] 다음 턴까지 [Vulnerable] 2 얻음\n[EndBattle] 흐트러짐
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [StartBattle], [Vulnerable], [EndBattle]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [StartBattle] = [전투 시작시] / [Combat Start]; [Vulnerable] = 취약 / Fragile; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CantChangeTarget]\nTargets the target this unit Clashed with 'Expression of Love' last turn\nFix the damage dealt against that target to 0\n[StartBattle] Gain 2 [Vulnerable] until next turn\n[EndBattle] Enter Staggered state
   PL: [CantChangeTarget]\nWyznacza cel, z którym w poprzedniej turze było starcie przy ‘Nieśmiałej czułości’\nObrażenia zadawane celowi zawsze wynoszą 0\n[StartBattle] Do następnej tury zyskuje: [Vulnerable] 2\n[EndBattle] Przełamanie
848. [Umiejętność wroga [837906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Umiejętność wroga [837906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 정신력을 최대로 회복
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Fully heals the target's SP
   PL: [OnSucceedAttack] Cel odzyskuje Poczytalność do maksimum
850. [Umiejętność wroga [837907] (ulepszenie 1) — nazwa] 그리웠던 옛날의 포옹
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].name
   limit: do 40 znaków
   EN: An Old, Nostalgic Embrace
   PL: Tęskny uścisk z dawnych lat
851. [Umiejętność wroga [837907] (ulepszenie 1) — opis] [DefeatDuel] 이 스킬로 적에게 입히는 피해량이 절반으로 감소
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal only half damage against the enemy with this Skill
   PL: [DefeatDuel] Obrażenia zadawane wrogom tą umiejętnością spadają o połowę
852. [Umiejętność wroga [837907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Curse] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 4 [Curse]
   PL: [OnSucceedAttack] Nakłada: [Curse] 4
853. [Umiejętność wroga [837907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Umiejętność wroga [837907] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 4 [NailPersonality]
   PL: [OnSucceedAttack] Nakłada: [NailPersonality] 4
855. [Umiejętność wroga [837907] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 [AffectionTeddy]을 전부 소모\n- 합에서 승리하였다면 (소모한 [AffectionTeddy] x 10)만큼 흐트러짐 피해를 입힘
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [AffectionTeddy]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AffectionTeddy] = 애착 / Attachment
   EN: [OnSucceedAttack] Consume all [AffectionTeddy] on the target\n- If this unit won the Clash, raise the target's Stagger Threshold by ([AffectionTeddy] consumed x 10)
   PL: [OnSucceedAttack] Zużywa cały efekt [AffectionTeddy] celu\n- Po wygranym starciu zadaje obrażenia przełamania równe (zużyta wartość x 10)
856. [Umiejętność wroga [837301] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837301].levelList[level=1].name
   limit: do 40 znaków
   EN: Pin Down
   PL: Przyszpilenie
857. [Umiejętność wroga [837301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4 (licznik +2)
858. [Umiejętność wroga [837302] (ulepszenie 1) — nazwa] 꿰뚫린 욕망
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837302].levelList[level=1].name
   limit: do 40 znaków
   EN: Impaled Desire
   PL: Przebite pożądanie
859. [Umiejętność wroga [837302] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1
860. [Umiejętność wroga [837302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Umiejętność wroga [837302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 451 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
862. [Umiejętność wroga [837303] (ulepszenie 1) — nazwa] 억누른 욕망
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837303].levelList[level=1].name
   limit: do 40 znaków
   EN: Repressed Desire
   PL: Stłumione pożądanie
863. [Umiejętność wroga [837303] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 기본 위력 +2
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Base Power +2
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc bazowa +2
864. [Umiejętność wroga [837303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [WinDuelAttack] 대상이 합동안 잃은 [Laceration] 횟수만큼 [Laceration] 횟수 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Inflict [Laceration] Count equal to the [Laceration] Count the target lost during the Clash
   PL: [WinDuelAttack] [Laceration]: licznik o tyle, ile licznika efektu [Laceration] cel traci w trakcie starcia
865. [Umiejętność wroga [837303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10
866. [Umiejętność wroga [837303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ScarletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Inflict 2 [ScarletTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ScarletTakeDamageUp] 2
867. [Umiejętność wroga [837304] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837304].levelList[level=1].name
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
868. [Umiejętność wroga [837304] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당 보호막 체력 +10 (최대 30)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Shield HP +10 for every 4 [Laceration] on the target (max 30)
   PL: [WhenUse] Za każde 4 pkt efektu [Laceration] celu: +10 pkt Tarczy (maks. 30)
869. [Umiejętność wroga [837401] (ulepszenie 1) — nazwa] 갈아내기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837401].levelList[level=1].name
   limit: do 40 znaków
   EN: Grinding
   PL: Mielenie
870. [Umiejętność wroga [837401] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
871. [Umiejętność wroga [837401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
872. [Umiejętność wroga [837401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [Umiejętność wroga [837401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Vulnerable] = 취약 / Fragile
   EN: [CriticalOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [CriticalOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
874. [Umiejętność wroga [837402] (ulepszenie 1) — nazwa] 분쇄
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837402].levelList[level=1].name
   limit: do 40 znaków
   EN: Crush
   PL: Zmiażdżenie
875. [Umiejętność wroga [837402] (ulepszenie 1) — opis] [WhenUse] [Breath] 5 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 5 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 5
876. [Umiejętność wroga [837402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Umiejętność wroga [837402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [IndigoTakeDamageUp] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [IndigoTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IndigoTakeDamageUp] = 오만 취약 / Pride Fragility
   EN: [OnSucceedAttack] Inflict 2 [IndigoTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [IndigoTakeDamageUp] 2
878. [Umiejętność wroga [837402] (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837402].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 873 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [837403] (ulepszenie 1) — nazwa] 오만한 분쇄
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837403].levelList[level=1].name
   limit: do 40 znaków
   EN: Prideful Crush
   PL: Zmiażdżenie pychą
880. [Umiejętność wroga [837403] (ulepszenie 1) — opis] [WhenUse] [Breath]이 5 이상이면, 코인 위력 +2
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] At 5+ [Breath], Coin Power +2
   PL: [WhenUse] Jeśli [Breath] wynosi co najmniej 5: moc monety +2
881. [Umiejętność wroga [837403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음, [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath] and +3 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] 4 (licznik +3)
882. [Umiejętność wroga [837403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량 +100%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal +100% damage
   PL: [CriticalOnSucceedAttack] Obrażenia +100%
883. [Umiejętność wroga [837404] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837404].levelList[level=1].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [837404] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +2
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] At 6+ [Breath], Coin Power +2
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +2
885. [Umiejętność wroga [837404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Breath] (licznik +2)
886. [Umiejętność wroga [838001] (ulepszenie 1) — nazwa] 무너뜨리기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838001].levelList[level=1].name
   limit: do 40 znaków
   EN: Topple
   PL: Powalenie
887. [Umiejętność wroga [838001] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 10 소모하여, [BloodArmor] 1 얻음\n[WhenUse] [BloodArmor] 10 당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [Laceration] 15 당, 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838001].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodArmor], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume 10 [BloodDinner]: gain 1 [BloodArmor]\n[WhenUse] Coin Power +1 for every 10 [BloodArmor] (max 2)\n[WhenUse] Coin Power +1 for every 15 [Laceration] on self (max 3)
   PL: [WhenUse] Zużywa: [BloodDinner] 10; zyskuje: [BloodArmor] 1\n[WhenUse] Za każde 10 pkt efektu [BloodArmor]: moc monety +1 (maks. 2)\n[WhenUse] Za każde 15 pkt efektu [Laceration] na sobie: moc monety +1 (maks. 3)
888. [Umiejętność wroga [838001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Umiejętność wroga [838001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
890. [Umiejętność wroga [838002] (ulepszenie 1) — nazwa] 상처내기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838002].levelList[level=1].name
   limit: do 40 znaków
   EN: Wound
   PL: Zranienie
891. [Umiejętność wroga [838002] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 20 소모하여, 소모한 [BloodDinner] 10당 [BloodArmor] 1 얻음\n[WhenUse] [BloodArmor] 10 당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [Laceration] 15 당, 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838002].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodArmor], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume up to 20 [BloodDinner]: gain 1 [BloodArmor] for every 10 [BloodDinner] consumed\n[WhenUse] Coin Power +1 for every 10 [BloodArmor] (max 2)\n[WhenUse] Coin Power +1 for every 15 [Laceration] on self (max 3)
   PL: [WhenUse] Zużywa do 20: [BloodDinner]; za każde 10: [BloodArmor] 1\n[WhenUse] Za każde 10 pkt efektu [BloodArmor]: moc monety +1 (maks. 2)\n[WhenUse] Za każde 15 pkt efektu [Laceration] na sobie: moc monety +1 (maks. 3)
892. [Umiejętność wroga [838002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
893. [Umiejętność wroga [838002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
894. [Umiejętność wroga [838003] (ulepszenie 1) — nazwa] 혈희
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838003].levelList[level=1].name
   limit: do 40 znaków
   EN: Sanguine Joy
   PL: Krwawa radość
895. [Umiejętność wroga [838003] (ulepszenie 1) — opis] [WhenUse] [BloodArmor] 4 소모하여, 정신력 10 회복\n[WhenUse] [BloodDinner]을 10 소모하여, [BloodArmor] 1 얻음, 정신력 10 회복\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 3 얻음.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838003].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodArmor], [BloodDinner], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodArmor] = 경혈 / Hardblood; [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Consume 4 [BloodArmor] to heal 10 SP\n[WhenUse] Consume 10 [BloodDinner] to gain 1 [BloodArmor] and heal 10 SP\n- If this unit failed to consume [BloodDinner], gain 3 [Laceration].
   PL: [WhenUse] Zużywa: [BloodArmor] 4; odzyskuje 10 pkt Poczytalności\n[WhenUse] Zużywa: [BloodDinner] 10; zyskuje: [BloodArmor] 1 i odzyskuje 10 pkt Poczytalności\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 3.
896. [Umiejętność wroga [838003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]당, 피해량 +10% (최대 100%)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal +10% damage for every [Laceration] on the target (max 100%)
   PL: [OnSucceedAttack] Obrażenia +10% za każdy punkt efektu [Laceration] celu (maks. 100%)
897. [Umiejętność wroga [838003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Umiejętność wroga [838004] (ulepszenie 1) — nazwa] 피의 환희
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].name
   limit: do 40 znaków
   EN: Ecstasy of Blood
   PL: Ekstaza krwi
899. [Umiejętność wroga [838004] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] 적 중 [Laceration]을 가진 적이 있다면, 모든 적의 [Laceration]을 발동시킴. [Laceration] 횟수 2 감소\n[WhenUse] 전투 시작 시 효과가 발동하지 않았다면, [Laceration] 30 얻음.\n[WinDuel] [BloodDinner]을 최대 40 소모하여, 소모한 [BloodDinner] 10당, [BloodArmor] 1 얻고 피해량 +25% (최대 100%)\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 5 얻고 발동시킴. [Laceration] 횟수 2 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration], [WhenUse], [WinDuel], [BloodDinner], [BloodArmor], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed\n[StartBattle] If there are enemies with [Laceration], activate [Laceration] on all enemies. All enemies lose 2 [Laceration] Count\n[WhenUse] If this effect did not activate at Combat Start, gain 30 [Laceration].\n[WinDuel] Consume up to 40 [BloodDinner]: for every 10 [BloodDinner] consumed, gain 1 [BloodArmor] and deal +25% damage (max 100%)\n- If this unit failed to consume [BloodDinner], gain 5 [Laceration], and activate [Laceration] immediately. Lose 2 [Laceration] Count\n[EndSkill] Ends this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[StartBattle] Jeśli jacyś wrogowie mają efekt [Laceration], wywołuje go u wszystkich wrogów. [Laceration]: licznik -2\n[WhenUse] Jeśli efekt z początku walki się nie aktywuje, zyskuje: [Laceration] 30.\n[WinDuel] Zużywa do 40: [BloodDinner]; za każde 10: [BloodArmor] 1 i obrażenia +25% (maks. 100%)\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 5 i wywołuje ten efekt. [Laceration]: licznik -2\n[EndSkill] Kończy tę turę
900. [Umiejętność wroga [838004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
901. [Umiejętność wroga [838004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +2)
902. [Umiejętność wroga [838004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
903. [Umiejętność wroga [838004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 901 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
904. [Umiejętność wroga [838004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
905. [Umiejętność wroga [838005] (ulepszenie 1) — nazwa] 돈키호테류 경혈 4식 - 도려내기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838005].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 4 - Sundering
   PL: Twarda Krew Don Quixote, forma 4 - Wycięcie
906. [Umiejętność wroga [838005] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WinDuel] [BloodArmor] 단계에 따라, 이 스킬의 피해량 +20% (최대 60%)\n[DefeatDuel] [BloodArmor] 4 소모하여, 보호막 체력 20 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838005].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [WinDuel], [BloodArmor], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [BloodArmor] = 경혈 / Hardblood; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WinDuel] With this Skill, deal +20% damage with every Stage of [BloodArmor] (max 60%)\n[DefeatDuel] Consume 4 [BloodArmor] to gain 20 Shield HP
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WinDuel] Zależnie od etapu efektu [BloodArmor] obrażenia tej umiejętności +20% (maks. 60%)\n[DefeatDuel] Zużywa: [BloodArmor] 4; zyskuje 20 pkt Tarczy
907. [Umiejętność wroga [838005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Umiejętność wroga [838005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
909. [Umiejętność wroga [838006] (ulepszenie 1) — nazwa] 돈키호테류 경혈11식 - 후벼파기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838006].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 11 - Impaling
   PL: Twarda Krew Don Quixote, forma 11 - Przebicie
910. [Umiejętność wroga [838006] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 3당, 기본 위력 +1 (최대 3)\n[WinDuel] [BloodArmor] 단계에 따라, 이 스킬의 피해량 +20% (최대 60%)\n[DefeatDuel] [BloodArmor] 4 소모하여, 보호막 체력 20 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838006].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [WinDuel], [BloodArmor], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [BloodArmor] = 경혈 / Hardblood; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +1 for every 3 [Laceration] on the target (max 3)\n[WinDuel] With this Skill, deal +20% damage with every Stage of [BloodArmor] (max 60%)\n[DefeatDuel] Consume 4 [BloodArmor] to gain 20 Shield HP
   PL: [WhenUse] Za każde 3 pkt efektu [Laceration] celu: moc bazowa +1 (maks. 3)\n[WinDuel] Zależnie od etapu efektu [BloodArmor] obrażenia tej umiejętności +20% (maks. 60%)\n[DefeatDuel] Zużywa: [BloodArmor] 4; zyskuje 20 pkt Tarczy
911. [Umiejętność wroga [838006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
912. [Umiejętność wroga [838006] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838006].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
913. [Umiejętność wroga [838006] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]을 횟수만큼 발동시킴. 대상의 [Laceration] 횟수를 1까지 소모시킴
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838006].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on the target equal to its Count. Use up the target's [Laceration] Count down to 1
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu tyle razy, ile wynosi jego licznik. Zużywa licznik efektu [Laceration] celu do 1
914. [Umiejętność wroga [838007] (ulepszenie 1) — nazwa] 돈키호테류 경혈 2식 - 경혈
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 2 - Hardblood
   PL: Twarda Krew Don Quixote, forma 2 - Twarda Krew
915. [Umiejętność wroga [838007] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] [BloodDinner]을 200 소모하여, 500만큼 보호막 체력 얻고 [BloodArmor] 5, [SwirlingBlood] 1 얻음\n- [BloodDinner]이 부족할 경우, [Laceration] 50을 얻고 발동시킴. [Laceration] 횟수 2 감소. 500만큼 보호막 체력을 얻고 [BloodArmor] 5, [SwirlingBlood] 1 얻음 (이 피해로 체력이 1미만이 되지 않음)\n[WinDuel] 200만큼 보호막 체력을 얻음\n[DefeatDuel] 이 스킬로 얻은 보호막 효과가 있는 동안 [Vulnerable]을 3 얻음\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [BloodDinner], [BloodArmor], [SwirlingBlood], [Laceration], [WinDuel], [DefeatDuel], [Vulnerable], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [SwirlingBlood] = 일렁임【혈귀】 / Shimmering【Bloodfiend】; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile …
   EN: Can Clash with this Skill regardless of Speed\n[StartBattle] Consume 200 [BloodDinner], gain 500 Shield HP, 5 [BloodArmor], and 1 [SwirlingBlood]\n- If this unit doesn't have enough [BloodDinner], gain 50 [Laceration], and activate [Laceration] immediately. Lose 2 [Laceration] Count. Gain 500 Shield HP and 1 [SwirlingBlood] (this damage does not reduce this unit's HP to 1)\n[WinDuel] Gain 200 Shield HP\n[DefeatDuel] Gain 3 [Vulnerable] as long as the Shield gained due to this Skill is active\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target\n[EndSkill] Ends this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[StartBattle] Zużywa: [BloodDinner] 200; zyskuje 500 pkt Tarczy oraz: [BloodArmor] 5, [SwirlingBlood] 1\n- Gdy brakuje efektu [BloodDinner]: zyskuje: [Laceration] 50 i wywołuje go. [Laceration]: licznik -2. Zyskuje 500 pkt Tarczy oraz: [BloodArmor] 5, [SwirlingBlood] 1 (te obrażenia nie zbijają HP poniżej 1)\n[WinDuel] Zyskuje 200 pkt Tarczy\n[DefeatDuel] Dopóki trwa Tarcza z tej umiejętności, zyskuje: [Vulnerable] 3\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Kończy tę turę
916. [Umiejętność wroga [838007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Umiejętność wroga [838007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [Umiejętność wroga [838007] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Umiejętność wroga [838007] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Umiejętność wroga [838007] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +3)
921. [Umiejętność wroga [838008] (ulepszenie 1) — nazwa] 돈키호테 아류 산초 4식 - 추적
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838008].levelList[level=1].name
   limit: do 70 znaków
   EN: Variant Don Quixote Style: Sancho Arts 4 - Track
   PL: Wariant Don Quixote: Sancho, forma 4 - Tropienie
922. [Umiejętność wroga [838008] (ulepszenie 1) — opis] [Laceration]이 가장 많은 대상 우선 공격\n[BeforeAttack] [Laceration]이 가장 많은 대상이면, 공격 가중치 +2, 합 위력 +3\n[WhenUse] [BloodDinner]을 최대 30 소모하여, 소모한 [BloodDinner] 15당 [BloodArmor] 1 얻음. 코인 위력 +1 (최대 2)\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻고 발동시킴. [Laceration] 횟수 1 감소\n[EndSkill] 이 스킬로 입히는 피해량만큼 [BloodDinner] 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838008].levelList[level=1].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BeforeAttack], [WhenUse], [BloodDinner], [BloodArmor], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Prioritizes targets with the most [Laceration]\n[BeforeAttack] If the target is the one with the most [Laceration], gain Atk Weight +2 and Clash Power +3\n[WhenUse] Consume up to 30 [BloodDinner]: gain 1 [BloodArmor] and Coin Power +1 for every 15 [BloodDinner] consumed (max 2)\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration], and activate [Laceration] immediately. Lose 2 [Laceration] Count\n[EndSkill] Increase [BloodDinner] equal to the damage this Skill dealt
   PL: Atakuje najpierw cel z najwyższym efektem [Laceration]\n[BeforeAttack] Jeśli cel ma najwyższy [Laceration], waga ataku +2, siła starcia +3\n[WhenUse] Zużywa do 30: [BloodDinner]; za każde 15: [BloodArmor] 1. Moc monety +1 (maks. 2)\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10 i wywołuje ten efekt. [Laceration]: licznik -1\n[EndSkill] [BloodDinner] rośnie o obrażenia zadane tą umiejętnością
923. [Umiejętność wroga [838008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Umiejętność wroga [838008] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여\n- 이 스킬에서 [BloodDinner]을 30 소모했다면, [Binding] 2 추가 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838008].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Binding], [BloodDinner]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn\n- If this Skill consumed 30 [BloodDinner], inflict 2 additional [Binding]
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1\n- Jeśli ta umiejętność zużywa 30 pkt efektu [BloodDinner], dodatkowo nakłada: [Binding] 2
925. [Umiejętność wroga [838009] (ulepszenie 1) — nazwa] 돈키호테 아류 산초 3식 - 기습
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838009].levelList[level=1].name
   limit: do 70 znaków
   EN: Variant Don Quixote Style: Sancho Arts 3 - Ambush
   PL: Wariant Don Quixote: Sancho, forma 3 - Zasadzka
926. [Umiejętność wroga [838009] (ulepszenie 1) — opis] [Laceration]이 가장 많은 대상 우선 공격\n[BeforeAttack] [Laceration]이 가장 많은 대상이면, 공격 가중치 +2, 합 위력 +3\n[WhenUse] [BloodDinner]을 최대 50 소모하여, 소모한 [BloodDinner] 10당 [BloodArmor] 1 얻음. 기본 위력 +1 (최대 5)\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻고 발동시킴. [Laceration] 횟수 1 감소\n[EndSkill] 이 스킬로 입히는 피해량만큼 [BloodDinner] 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838009].levelList[level=1].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BeforeAttack], [WhenUse], [BloodDinner], [BloodArmor], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmor] = 경혈 / Hardblood; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Prioritizes targets with the most [Laceration]\n[BeforeAttack] If the target is the one with the most [Laceration], gain Atk Weight +2 and Clash Power +3\n[WhenUse] Consume up to 50 [BloodDinner]: gain 1 [BloodArmor] and Base Power +1 for every 10 [BloodDinner] consumed (max 5)\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration], and activate [Laceration] immediately. Lose 1 [Laceration] Count\n[EndSkill] Increase [BloodDinner] equal to the damage this Skill dealt
   PL: Atakuje najpierw cel z najwyższym efektem [Laceration]\n[BeforeAttack] Jeśli cel ma najwyższy [Laceration], waga ataku +2, siła starcia +3\n[WhenUse] Zużywa do 50: [BloodDinner]; za każde 10: [BloodArmor] 1. Moc bazowa +1 (maks. 5)\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10 i wywołuje ten efekt. [Laceration]: licznik -1\n[EndSkill] [BloodDinner] rośnie o obrażenia zadane tą umiejętnością
927. [Umiejętność wroga [838009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [Umiejętność wroga [838009] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838009].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
929. [Umiejętność wroga [838009] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여\n- 이 스킬에서 [BloodDinner]을 50 소모했다면, [Paralysis] 2 추가 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838009].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Paralysis], [BloodDinner]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] next turn\n- If this Skill consumed 50 [BloodDinner], inflict 2 additional [Paralysis]
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1\n- Jeśli ta umiejętność zużywa 50 pkt efektu [BloodDinner], dodatkowo nakłada: [Paralysis] 2
930. [Umiejętność wroga [838010] (ulepszenie 1) — nazwa] 돈키호테 아류 산초 2식 - 라 샹그레
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838010].levelList[level=1].name
   limit: do 70 znaków
   EN: Variant Don Quixote Style: Sancho Arts 2 - La Sangre
   PL: Wariant Don Quixote: Sancho, forma 2 - La Sangre
931. [Umiejętność wroga [838010] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [BloodDinner]을 50 소모하여, 대상과 자신에게 [Paralysis] 1 부여\n[WhenUse] [BloodDinner]을 100 소모하여, 합 위력 +5\n- [BloodDinner]이 부족할 경우, 자신의 체력을 100 소모하여 합 위력 +5\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838010].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [Paralysis], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] Consume 50 [BloodDinner] to inflict 1 [Paralysis] against the target and self\n[WhenUse] Consume 100 [BloodDinner] to gain Clash Power +5\n- If there isn't enough [BloodDinner], consume 100 HP from this unit to gain Clash Power +5\n[EndSkill] Ends this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[WhenUse] Zużywa: [BloodDinner] 50; nakłada na cel i na siebie: [Paralysis] 1\n[WhenUse] Zużywa: [BloodDinner] 100; siła starcia +5\n- Gdy brakuje efektu [BloodDinner]: zużywa 100 pkt własnego HP; siła starcia +5\n[EndSkill] Kończy tę turę
932. [Umiejętność wroga [838010] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838010].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [838010] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838010].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
934. [Umiejętność wroga [838010] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 피해량만큼 체력 회복
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838010].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Heal by damage dealt
   PL: [OnSucceedAttackHead] Odzyskuje HP równe zadanym obrażeniom
935. [Umiejętność wroga [838011] (ulepszenie 1) — nazwa] 라 어벤투라 아 테르미나도
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].name
   limit: do 40 znaków
   EN: La Aventura Ha Terminado
   PL: La Aventura Ha Terminado
936. [Umiejętność wroga [838011] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 (45 - 현재 정신력)만큼 소모하여 정신력을 45까지 회복\n- [BloodDinner]이 부족할 경우, 자신의 체력을 (45 - 현재 정신력)만큼 소모하여 정신력을 45까지 회복 (이 피해로 체력이 1미만이 되지 않음)\n- 남은 [BloodDinner]만큼 보호막 체력을 얻음 (최대 100)\n[WinDuel] 대상에게 [Laceration] 10 부여\n[DefeatDuel] [BloodDinner] 100 소모\n[EndSkill] 피해량만큼 [BloodDinner] 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [WinDuel], [Laceration], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Consume (45 - current SP) [BloodDinner] to heal up to 45 SP\n- If there isn't enough [BloodDinner], consume up to (45 - current SP) HP to heal up to 45 SP (this damage does not lower this unit's HP below 1)\n- Gain Shield HP equal to the remaining [BloodDinner] (max 100)\n[WinDuel] Inflict 10 [Laceration]\n[DefeatDuel] Consume 100 [BloodDinner]\n[EndSkill] Increase [BloodDinner] equal to the damage dealt
   PL: [WhenUse] Zużywa: [BloodDinner] (45 - obecna Poczytalność) i odzyskuje Poczytalność do 45\n- Gdy brakuje efektu [BloodDinner]: zużywa (45 - obecna Poczytalność) pkt własnego HP i odzyskuje Poczytalność do 45 (te obrażenia nie zbijają HP poniżej 1)\n- Zyskuje Tarczę równą pozostałej wartości efektu [BloodDinner] (maks. 100)\n[WinDuel] Nakłada: [Laceration] 10\n[DefeatDuel] Zużywa: [BloodDinner] 100\n[EndSkill] [BloodDinner] rośnie o zadane obrażenia
937. [Umiejętność wroga [838011] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Umiejętność wroga [838011] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]당, 피해량 +10% (최대 200%)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal +10% damage for every [Laceration] on the target (max 200%)
   PL: [OnSucceedAttack] Obrażenia +10% za każdy punkt efektu [Laceration] celu (maks. 200%)
939. [Umiejętność wroga [838011] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [BloodDinner]당 피해량 +10% (최대 100%)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BloodDinner]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [OnSucceedAttack] Deal +10% damage for every [BloodDinner] (max 100%)
   PL: [OnSucceedAttack] Obrażenia +10% za każdy punkt efektu [BloodDinner] (maks. 100%)
940. [Umiejętność wroga [838011] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838011].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Umiejętność wroga [839401] (ulepszenie 1) — nazwa] 키기기이긱
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839401].levelList[level=1].name
   limit: do 40 znaków
   EN: Keeehhhhnnhhh
   PL: Kiiiiiiik
942. [Umiejętność wroga [839401] (ulepszenie 1) — opis] [WhenUse] [DefenseUp] 3을 얻음\n[DefeatDuel] [DefenseUp] 3을 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefenseUp], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain 3 [DefenseUp]\n[DefeatDuel] Gain 3 [DefenseUp]
   PL: [WhenUse] Zyskuje: [DefenseUp] 3\n[DefeatDuel] Zyskuje: [DefenseUp] 3
943. [Umiejętność wroga [839401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2를 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [DefenseUp] 2
944. [Umiejętność wroga [839401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2를 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Umiejętność wroga [839402] (ulepszenie 1) — nazwa] 키이 이익
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839402].levelList[level=1].name
   limit: do 40 znaków
   EN: Knnhgh nhhnnh
   PL: Kii iik
946. [Umiejętność wroga [839402] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Binding] 1 부여\n[WhenUse] 자신의 [DefenseUp] 4 당, 기본 위력 +1 (최대 2)\n[WhenUse] [DefenseUp] 3을 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839402].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Binding], [WhenUse], [DefenseUp]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Binding] = 속박 / Bind; [WhenUse] = [사용시] / [On Use]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [WinDuel] Inflict 1 [Binding] next turn\n[WhenUse] Base Power +1 for every 4 [DefenseUp] on self (max 2)\n[WhenUse] Gain 3 [DefenseUp]
   PL: [WinDuel] Nakłada na następną turę: [Binding] 1\n[WhenUse] Za każde 4 pkt efektu [DefenseUp] na sobie: moc bazowa +1 (maks. 2)\n[WhenUse] Zyskuje: [DefenseUp] 3
947. [Umiejętność wroga [839402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [DefenseUp] 2
948. [Umiejętność wroga [839402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 947 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
949. [Umiejętność wroga [839402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 947 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Umiejętność wroga [839403] (ulepszenie 1) — nazwa] 키이익
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839403].levelList[level=1].name
   limit: do 40 znaków
   EN: Knngghh
   PL: Kiiik
951. [Umiejętność wroga [839403] (ulepszenie 1) — opis] [StartBattle] 자신을 포함한 체력 비율이 가장 적은 아군 1명 [DefenseUp] 3 부여\n[WhenUse] 자신의 [DefenseUp] 5 당 기본 위력 +1 (최대 4)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839403].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefenseUp], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Apply 3 [DefenseUp] to 1 ally, including this unit, with the least HP percentage\n[WhenUse] Base Power +1 for every 5 [DefenseUp] on self (max 4)
   PL: [StartBattle] Nakłada na 1 sojusznika (także tę jednostkę) z najniższym odsetkiem HP: [DefenseUp] 3\n[WhenUse] Za każde 5 pkt efektu [DefenseUp] na sobie: moc bazowa +1 (maks. 4)
952. [Umiejętność wroga [839403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp]만큼 공격 레벨 증가 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain Offense Level Up equal to [DefenseUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę Wzrost Poziomu Ataku o wartości efektu [DefenseUp]
953. [Umiejętność wroga [839404] (ulepszenie 1) — nazwa] 키긱
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839404].levelList[level=1].name
   limit: do 40 znaków
   EN: Knnh
   PL: Kik
954. [Umiejętność wroga [839404] (ulepszenie 1) — opis] [StartBattle] (자신의 [DefenseUp] X 2)만큼 보호막을 얻음 (최대 20, 턴 당 2회)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [DefenseUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [StartBattle] Gain 2 x ([DefenseUp] on self) Shield HP (max 20, 2 times per turn)
   PL: [StartBattle] Zyskuje Tarczę równą ([DefenseUp] na sobie x 2) (maks. 20, 2 razy na turę)
955. [Umiejętność wroga [837601] (ulepszenie 1) — nazwa] 가시 채찍
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837601].levelList[level=1].name
   limit: do 40 znaków
   EN: Spiked Whip
   PL: Kolczasty bicz
956. [Umiejętność wroga [837601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 6 이상이면, 합 위력 +1
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 6+ [Burst], Clash Power +1
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 6: siła starcia +1
957. [Umiejętność wroga [837601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Umiejętność wroga [837602] (ulepszenie 1) — nazwa] 채찍 휘두르기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837602].levelList[level=1].name
   limit: do 40 znaków
   EN: Whip Crack
   PL: Trzask bicza
959. [Umiejętność wroga [837602] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 6 이상이면, 코인 위력 +1\n[WinDuel] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] If target has 6+ [Burst], Coin Power +1\n[WinDuel] Inflict +2 [Burst] Count
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 6: moc monety +1\n[WinDuel] [Burst]: licznik +2
960. [Umiejętność wroga [837602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Burst] 횟수가 5 미만이면, [Burst] 횟수 2 증가\n- 5 이상이면, 대신하여 [Burst] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has less than 5 [Burst] Count, inflict +2 [Burst] Count\n- At 5+ [Burst] Count, inflict 2 [Burst] instead
   PL: [OnSucceedAttack] Jeśli licznik efektu [Burst] celu jest poniżej 5: [Burst] (licznik +2)\n- Przy 5 lub więcej zamiast tego nakłada: [Burst] 2
961. [Umiejętność wroga [837602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Burst] 횟수가 5 미만이면, [Burst] 횟수 2 증가\n- 5 이상이면, 대신하여 [Burst] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 960 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Umiejętność wroga [837603] (ulepszenie 1) — nazwa] 옭아매는 가시관
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837603].levelList[level=1].name
   limit: do 40 znaków
   EN: Strangling Crown of Thorns
   PL: Dusząca korona cierniowa
963. [Umiejętność wroga [837603] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격\n[WhenUse] 대상의 정신력이 0 이하라면, 합 위력 +3\n[WhenUse] 대상의 [Burst] 4당, 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837603].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: Prioritizes targets with the lowest SP\n[WhenUse] If target has 0- SP, Clash Power +3\n[WhenUse] Coin Power +1 for every 4 [Burst] on the target (max 3)
   PL: Atakuje najpierw cel z najniższą Poczytalnością\n[WhenUse] Jeśli Poczytalność celu wynosi 0 lub mniej: siła starcia +3\n[WhenUse] Za każde 4 pkt efektu [Burst] celu: moc monety +1 (maks. 3)
964. [Umiejętność wroga [837603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 10 피해\n- 대상의 정신력이 0 이하라면, 대신하여 정신력 20 피해
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 SP damage\n- If target has 0- SP, deal 20 SP damage instead
   PL: [OnSucceedAttack] Zadaje celowi 10 pkt obrażeń Poczytalności\n- Przy Poczytalności celu 0 lub mniej: 20 pkt
965. [Umiejętność wroga [837604] (ulepszenie 1) — nazwa] 채찍 거두기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].name
   limit: do 40 znaków
   EN: Withdraw Whip
   PL: Zwinięcie bicza
966. [Umiejętność wroga [837604] (ulepszenie 1) — opis] [ThornNoose]를 가진 대상 우선 공격\n[ThornNoose]가 없는 대상일 경우, 피해량이 50% 감소
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [ThornNoose]
   znaczenie tagów: [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: Prioritizes targets with [ThornNoose]\nIf the target does not have [ThornNoose], deal -50% damage
   PL: Atakuje najpierw cel z efektem [ThornNoose]\nWobec celu bez efektu [ThornNoose] obrażenia -50%
967. [Umiejętność wroga [837604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [ThornNoose]가 있으면, [Burst] 2 부여\n- 대상의 [Burst]이 10이상이면, 대신하여 [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [ThornNoose], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThornNoose] = 가시 올가미 / Barbed Lasso; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If the target has [ThornNoose], inflict 2 [Burst]\n- If the target has 10+ [Burst], inflict +2 [Burst] Count instead
   PL: [OnSucceedAttack] Jeśli cel ma efekt [ThornNoose], nakłada: [Burst] 2\n- Jeśli [Burst] celu wynosi co najmniej 10, zamiast tego: [Burst] (licznik +2)
968. [Umiejętność wroga [837604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [ThornNoose]가 있으면, [Burst] 2 부여\n- 대상의 [Burst]이 10이상이면, 대신하여 [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 967 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Umiejętność wroga [837604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [ThornNoose]가 있으면, [Burst] 2 부여\n- 대상의 [Burst]이 10이상이면, 대신하여 [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 967 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [837604] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Umiejętność wroga [837604] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ThornNoose]가 있으면, 피해량 +50%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837604].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ThornNoose]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: [OnSucceedAttack] If target has [ThornNoose], deal +50% damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [ThornNoose]: obrażenia +50%
972. [Umiejętność wroga [837605] (ulepszenie 1) — nazwa] 가시 올가미
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].name
   (powtórzenie elementu 751 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [Umiejętność wroga [837605] (ulepszenie 1) — opis] [WhenUse] 대상의 속도보다 자신의 속도가 빠르다면, 합 위력 +5\n[WhenUse] 대상의 [Burst] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] [ThornNoose]를 가지고 있는 대상만큼 기본 위력이 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [ThornNoose]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: [WhenUse] If this unit's Speed is faster than the target's, Clash Power +5\n[WhenUse] Coin Power +1 for every 4 [Burst] on the target (max 2)\n[WhenUse] Gain Base Power by the number of targets with [ThornNoose]
   PL: [WhenUse] Przy szybkości wyższej niż u celu: siła starcia +5\n[WhenUse] Za każde 4 pkt efektu [Burst] celu: moc monety +1 (maks. 2)\n[WhenUse] Moc bazowa rośnie o liczbę celów z efektem [ThornNoose]
974. [Umiejętność wroga [837605] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Umiejętność wroga [837605] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 4, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 4 (licznik +2)
976. [Umiejętność wroga [837605] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐 상태이거나 [ThornNoose]가 있으면, 피해량 +30%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ThornNoose]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: [OnSucceedAttack] If target is Staggered or has [ThornNoose], deal +30% damage
   PL: [OnSucceedAttack] Jeśli cel ma stan przełamania lub efekt [ThornNoose]: obrażenia +30%
977. [Umiejętność wroga [837605] (ulepszenie 1) — moneta 4, efekt 4 — opis] [EnemyKill] (대상의 [Burst] 횟수 * 2)만큼 모든 적에게 [Burst] 부여 (최대 10)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Burst]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Burst] = 파열 / Rupture
   EN: [EnemyKill] Inflict ([Burst] Count on the target x 2) [Burst] against all enemies (max 10)
   PL: [EnemyKill] Nakłada na wszystkich wrogów: [Burst] o wartości (licznik efektu [Burst] celu * 2) (maks. 10)
978. [Umiejętność wroga [837606] (ulepszenie 1) — nazwa] 채찍 두르기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837606].levelList[level=1].name
   limit: do 40 znaków
   EN: Whip Wreath
   PL: Owinięcie biczem
979. [Umiejętność wroga [837606] (ulepszenie 1) — opis] [StartBattle] 현재 체력의 ([ThornNoose]를 가진 적 수)%만큼 보호막을 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837606].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [ThornNoose]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: [StartBattle] Gain (number of enemies with [ThornNoose])% of HP as Shield
   PL: [StartBattle] Zyskuje Tarczę równą tylu % obecnego HP, ilu wrogów ma efekt [ThornNoose]
980. [Umiejętność wroga [837607] (ulepszenie 1) — nazwa] 부여잡는 올가미
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837607].levelList[level=1].name
   limit: do 40 znaków
   EN: Snaring Lasso
   PL: Chwytająca pętla
981. [Umiejętność wroga [837607] (ulepszenie 1) — opis] [StartBattle] [ThornNoose]를 가진 적이 3명 이하라면, [ThornNoose] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837607].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [ThornNoose]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ThornNoose] = 가시 올가미 / Barbed Lasso
   EN: [StartBattle] If there are 3- enemies with [ThornNoose], inflict 1 [ThornNoose]
   PL: [StartBattle] Jeśli efekt [ThornNoose] ma najwyżej 3 wrogów, nakłada: [ThornNoose] 1
982. [Umiejętność wroga [837607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Umiejętność wroga [837607] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837607].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Umiejętność wroga [837701] (ulepszenie 1) — nazwa] 가시
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837701].levelList[level=1].name
   limit: do 40 znaków
   EN: Thorns
   PL: Ciernie
985. [Umiejętność wroga [837701] (ulepszenie 1) — opis] [CantChangeTarget]\n가시 올가미를 가진 대상 우선 공격
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantChangeTarget]\nPrioritizes targets with Barbed Lasso
   PL: [CantChangeTarget]\nAtakuje najpierw cel z Kolczastą Pętlą
986. [Umiejętność wroga [837701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 4 (licznik +2)
987. [Umiejętność wroga [839601] (ulepszenie 1) — nazwa] 고귀하게...
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839601].levelList[level=1].name
   limit: do 40 znaków
   EN: Gracefully...
   PL: Szlachetnie…
988. [Umiejętność wroga [839601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839601].levelList[level=1].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Umiejętność wroga [839601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Umiejętność wroga [839601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [839001] (ulepszenie 1) — nazwa] 끝나지 않는 축제
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839001].levelList[level=1].name
   limit: do 40 znaków
   EN: The Infinite Parade
   PL: Niekończący się festyn
992. [Umiejętność wroga [839001] (ulepszenie 1) — opis] [CantDuel]\n대상이 수비 스킬을 사용했으면 피해량 -100%\n[WhenUse] 다음 턴에 곤돌라 1개를 생성
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839001].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\nIf the target used a Defense Skill, deal -100% damage\n[WhenUse] Generate 1 Gondola next turn
   PL: [CantDuel]\nJeśli cel używa umiejętności obronnej: obrażenia -100%\n[WhenUse] W następnej turze powstaje 1 gondola
993. [Umiejętność wroga [839002] (ulepszenie 1) — nazwa] 영원한 축제
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839002].levelList[level=1].name
   limit: do 40 znaków
   EN: The Eternal Festival
   PL: Wieczny festyn
994. [Umiejętność wroga [839002] (ulepszenie 1) — opis] [CantDuel]\n대상이 수비 스킬을 사용했으면 피해량 -100%\n[WhenUse] 다음 턴에 곤돌라 4개를 생성
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=839002].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\nIf the target used a Defense Skill, deal -100% damage\n[WhenUse] Generate 4 Gondola next turn
   PL: [CantDuel]\nJeśli cel używa umiejętności obronnej: obrażenia -100%\n[WhenUse] W następnej turze powstają 4 gondole
995. [Umiejętność wroga [840301] (ulepszenie 1) — nazwa] 내보내주세요!!! 내보내주세요!!!
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840301].levelList[level=1].name
   limit: do 40 znaków
   EN: LETMEOUT!!!LETMEOUT!!!
   PL: Wypuśćcie mnie!!! Wypuśćcie mnie!!!
996. [Umiejętność wroga [840301] (ulepszenie 1) — opis] 다음 턴에 폭발하는 스킬을 사용함.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840301].levelList[level=1].desc
   limit: do 120 znaków
   EN: Uses a self-detonating Skill next turn.
   PL: W następnej turze używa umiejętności z wybuchem.
997. [Umiejętność wroga [840302] (ulepszenie 1) — nazwa] 터진다!! 터진다!!!!
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840302].levelList[level=1].name
   limit: do 40 znaków
   EN: IT'S ABOUT TO BLOW!!!!!
   PL: Wybuchnie!! Wybuchnie!!!!
998. [Umiejętność wroga [840302] (ulepszenie 1) — opis] [CantDuel]\n[StartBattle] 취약 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [CantDuel]\n[StartBattle] Gain 3 Fragile
   PL: [CantDuel]\n[StartBattle] Zyskuje: Podatność 3
999. [Umiejętność wroga [840302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndCoin] 대상에게 10의 색욕 피해를 주고 제거됨.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Deal 10 Lust damage against the target, then expires
   PL: [EndCoin] Zadaje celowi 10 pkt obrażeń od Żądzy, po czym znika.
1000. [Umiejętność wroga [840303] (ulepszenie 1) — nazwa] 팡파레!
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840303].levelList[level=1].name
   limit: do 40 znaków
   EN: The Fanfare!
   PL: Fanfary!
1001. [Umiejętność wroga [840303] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
1002. [Umiejętność wroga [840303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndCoin] 대상에게 10의 색욕 피해를 주고 사망함.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=840303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Deal 10 Lust damage against the target, then dies.
   PL: [EndCoin] Zadaje celowi 10 pkt obrażeń od Żądzy, po czym ginie.
1003. [Umiejętność wroga [841001] (ulepszenie 1) — nazwa] 타는 갈증
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841001].levelList[level=1].name
   limit: do 40 znaków
   EN: Burning Thirst
   PL: Palące pragnienie
1004. [Umiejętność wroga [841001] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5당 기본 위력 +1 (최대 3)\n[WhenUse] [BloodDinner]을 최대 30 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻음\n[DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841001].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodDinner], [RegainedStrength], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +1 for every 5 [Laceration] on the target (max 3)\n[WhenUse] Consume up to 30 [BloodDinner]: gain 1 [RegainedStrength] for every 10 [BloodDinner] consumed\n[DefeatDuel] Lose 3 SP
   PL: [WhenUse] Za każde 5 pkt efektu [Laceration] celu: moc bazowa +1 (maks. 3)\n[WhenUse] Zużywa do 30: [BloodDinner]; za każde 10: [RegainedStrength] 1\n[DefeatDuel] Poczytalność -3
1005. [Umiejętność wroga [841001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Umiejętność wroga [841001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [841002] (ulepszenie 1) — nazwa] 꿰뚫려라
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841002].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Impaled
   PL: Daj się przebić
1008. [Umiejętność wroga [841002] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 40 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 3 회복\n\n[DefeatDuel] 정신력 3 감소\n[DefeatDuel] [RegainedStrength] 3 소모. 다음 턴에 [DefenseDown] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841002].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [RegainedStrength], [DefeatDuel], [DefenseDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [DefeatDuel] = [합 패배] / [Clash Lose]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [WhenUse] Consume up to 40 [BloodDinner]: gain 1 [RegainedStrength] and heal 3 SP for every 10 [BloodDinner] consumed\n\n[DefeatDuel] Lose 3 SP\n[DefeatDuel] Consume 3 [RegainedStrength]. Gain 3 [DefenseDown] next turn
   PL: [WhenUse] Zużywa do 40: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +3 pkt Poczytalności\n\n[DefeatDuel] Poczytalność -3\n[DefeatDuel] Zużywa: [RegainedStrength] 3. Zyskuje na następną turę: [DefenseDown] 3
1009. [Umiejętność wroga [841002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력의 20%만큼 색욕 피해를 줌
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Lust damage equal to 20% of the target's max HP
   PL: [OnSucceedAttack] Zadaje obrażenia od Żądzy równe 20% maks. HP celu
1010. [Umiejętność wroga [841002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력의 20%만큼 색욕 피해를 줌
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1009 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [Umiejętność wroga [841003] (ulepszenie 1) — nazwa] 돈키호테류 경혈 2식 - 말뚝
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].name
   limit: do 50 znaków
   EN: Don Quixote Hardblood Arts 2 - Stake
   PL: Twarda Krew Don Quixote, forma 2 - Pal
1012. [Umiejętność wroga [841003] (ulepszenie 1) — opis] [Laceration]이 가장 많이 부여된 대상 공격\n[WhenUse] 대상의 [Laceration] 5당 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: Attacks the target with the most [Laceration]\n[WhenUse] Coin Power +1 for every 5 [Laceration] on the target (max 2)
   PL: Atakuje cel z najwyższym efektem [Laceration]\n[WhenUse] Za każde 5 pkt efektu [Laceration] celu: moc monety +1 (maks. 2)
1013. [Umiejętność wroga [841003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1014. [Umiejętność wroga [841003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [841003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Umiejętność wroga [841003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1017. [Umiejętność wroga [841003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] (대상의 [Laceration] 위력 X 횟수)만큼 색욕 피해를 줌
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal Lust damage equal to ([Laceration] Potency x Count)
   PL: [OnSucceedAttack] Zadaje obrażenia od Żądzy równe (moc efektu [Laceration] celu X licznik)
1018. [Umiejętność wroga [841004] (ulepszenie 1) — nazwa] 경혈식 쐐기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].name
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1019. [Umiejętność wroga [841004] (ulepszenie 1) — opis] [StartBattle] 자신의 [RegainedStrength] 3당 가중치 +1 (최대 2)\n[EndSkill] [RegainedStrength] 3 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [RegainedStrength], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [StartBattle] Gain Atk Weight +1 for every 3 [RegainedStrength] on self (max 2)\n[EndSkill] Consume 3 [RegainedStrength]
   PL: [StartBattle] Za każde 3 pkt efektu [RegainedStrength] na sobie: waga ataku +1 (maks. 2)\n[EndSkill] Zużywa: [RegainedStrength] 3
1020. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 1, efekt 3 — opis] [WinDuelAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Burst]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Burst] = 파열 / Rupture
   EN: [WinDuelAttack] Inflict 3 [Burst]
   PL: [WinDuelAttack] Nakłada: [Burst] 3
1023. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 1, efekt 4 — opis] [DefeatDuelAttack] [RegainedStrength] 1 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuelAttack], [RegainedStrength]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [DefeatDuelAttack] Consume 1 [RegainedStrength]
   PL: [DefeatDuelAttack] Zużywa: [RegainedStrength] 1
1024. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 2, efekt 3 — opis] [WinDuelAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 2, efekt 4 — opis] [DefeatDuelAttack] [RegainedStrength] 1 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 1023 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Umiejętność wroga [841004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Umiejętność wroga [841005] (ulepszenie 1) — nazwa] 피의 욕망
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].name
   limit: do 40 znaków
   EN: Desire for Blood
   PL: Żądza krwi
1030. [Umiejętność wroga [841005] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 40 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 5 회복
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [BloodDinner], [RegainedStrength]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [WhenUse] Consume up to 40 [BloodDinner]: gain 1 [RegainedStrength] for every 10 [BloodDinner] consumed
   PL: [WhenUse] Zużywa do 40: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +5 pkt Poczytalności
1031. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [841005] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841005].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1039. [Umiejętność wroga [841006] (ulepszenie 1) — nazwa] 혈찬의 시간
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841006].levelList[level=1].name
   limit: do 40 znaków
   EN: Moment of Bloodfeast
   PL: Pora krwawej uczty
1040. [Umiejętność wroga [841006] (ulepszenie 1) — opis] [CantIdentify]\n[WhenUse] [BloodDinner]을 최대 300 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 3 회복\n[WhenUse] [BloodDinner]을 소모했으면 정신력 30 회복
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841006].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [BloodDinner], [RegainedStrength]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [CantIdentify]\n[WhenUse] Consume up to 300 [BloodDinner]: gain 1 [RegainedStrength] and heal 3 SP for every 10 [BloodDinner] consumed\n[WhenUse] If this unit consumed [BloodDinner], heal 30 SP
   PL: [CantIdentify]\n[WhenUse] Zużywa do 300: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +3 pkt Poczytalności\n[WhenUse] Jeśli zużywa efekt [BloodDinner], odzyskuje 30 pkt Poczytalności
1041. [Umiejętność wroga [841006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [841007] (ulepszenie 1) — nazwa] 돈키호테류 경혈 4식 - 도려내기
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].name
   (powtórzenie elementu 905 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Umiejętność wroga [841007] (ulepszenie 1) — opis] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[WhenUse] [BloodDinner]을 최대 100 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 15 회복\n[WhenUse] 자신의 [BloodDinner_Accumulation] 수치 30당 합 위력 +1 (최대 15)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음.\n[EndSkill] 증가한 합 위력만큼 이번 턴과 다음 턴에 [AttackDown], [DefenseDown]를 얻음. (최대 15)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [RegainedStrength], [BloodDinner_Accumulation], [DefeatDuel], [EndSkill], [AttackDown], [DefenseDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [BloodDinner_Accumulation] = 누적 소모 혈찬 / Bloodfeast Consumed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Cannot be Staggered until he uses this Skill.\n[WhenUse] Consume up to 100 [BloodDinner]: gain 1 [RegainedStrength] and heal 15 SP for every 10 [BloodDinner] consumed\n[WhenUse] Clash Power +1 for every [BloodDinner_Accumulation] by this unit (max 15)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target.\n[EndSkill] For this turn and next turn, gain [AttackDown] and [DefenseDown] equal to the Clash Power gained with this Skill. (max 15)
   PL: Do użycia tej umiejętności nie wpada w stan przełamania.\n[WhenUse] Zużywa do 100: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +15 pkt Poczytalności\n[WhenUse] Za każde 30 pkt efektu [BloodDinner_Accumulation] na sobie: siła starcia +1 (maks. 15)\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu.\n[EndSkill] W tej i następnej turze zyskuje: [AttackDown], [DefenseDown] o wartości dodatkowej siły starcia. (maks. 15)
1044. [Umiejętność wroga [841007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [841007] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [841007] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [RegainedStrength] 2 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RegainedStrength]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [OnSucceedAttack] Consume 2 [RegainedStrength]
   PL: [OnSucceedAttack] Zużywa: [RegainedStrength] 2
1047. [Umiejętność wroga [841008] (ulepszenie 1) — nazwa] 돈키호테류 경혈 14식 망토
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841008].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 14: Mantle
   PL: Twarda Krew Don Quixote, forma 14 - Płaszcz
1048. [Umiejętność wroga [841008] (ulepszenie 1) — opis] [DuelGuard]\n[WinDuel] 대상에게 [Laceration] 4, [Burst] 4 부여\n[DefeatDuel] [RegainedStrength] 2 소모
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841008].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [DuelGuard], [WinDuel], [Laceration], [Burst], [DefeatDuel], [RegainedStrength]
   znaczenie tagów: [DuelGuard] = [합 가능 가드] / [Clashable Guard]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [DuelGuard]\n[WinDuel] Inflict 4 [Laceration] and [Burst]\n[DefeatDuel] Consume 2 [RegainedStrength]
   PL: [DuelGuard]\n[WinDuel] Nakłada: [Laceration] 4, [Burst] 4\n[DefeatDuel] Zużywa: [RegainedStrength] 2
1049. [Umiejętność wroga [841008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [841009] (ulepszenie 1) — nazwa] 약하디 약하구나
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841009].levelList[level=1].name
   limit: do 40 znaków
   EN: Frail, So Frail
   PL: Słabi, jakże słabi
1051. [Umiejętność wroga [841009] (ulepszenie 1) — opis] [DuelCounter]\n[RegainedStrength] 10당 기본 위력 +1\n대상의 [Laceration] 5당 코인 위력 +1 (최대 2)\n[DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841009].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [RegainedStrength], [Laceration], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\nBase Power +1 for every 10 [RegainedStrength]\nCoin Power +1 for every 5 [Laceration] on the target (max 2)\n[DefeatDuel] Lose 3 SP
   PL: [DuelCounter]\nZa każde 10 pkt efektu [RegainedStrength]: moc bazowa +1\nZa każde 5 pkt efektu [Laceration] celu: moc monety +1 (maks. 2)\n[DefeatDuel] Poczytalność -3
1052. [Umiejętność wroga [841009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1053. [Umiejętność wroga [841009] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841009].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [841010] (ulepszenie 1) — nazwa] 블러디 메리 고 라운드
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].name
   limit: do 40 znaków
   EN: Bloody-Merry-Go-Round
   PL: Bloody-Merry-Go-Round
1055. [Umiejętność wroga [841010] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 다음 턴에 굳어진 꿈을 생성함
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\n[WhenUse] Generate Coagulated Dream next turn
   PL: [CantDuel]\n[WhenUse] W następnej turze powstaje Skrzepły Sen
1056. [Umiejętność wroga [841010] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1057. [Umiejętność wroga [841010] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [841010] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [841010] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [841011] (ulepszenie 1) — nazwa] 꿰어져라
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Impaled
   PL: Daj się nabić
1061. [Umiejętność wroga [841011] (ulepszenie 1) — opis] [DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 3 SP
   PL: [DefeatDuel] Poczytalność -3
1062. [Umiejętność wroga [841011] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [841011] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 상태가 되고, 다음 턴에 [Penetration] 상태가 됨
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Penetration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Penetration] = 굳어가는 피 / Congealing Blood
   EN: [OnSucceedAttack] The target becomes staggered, then becomes [Penetration] next turn
   PL: [OnSucceedAttack] Wpada w stan przełamania, a w następnej turze przyjmuje stan [Penetration]
1064. [Umiejętność wroga [841011] (ulepszenie 1) — moneta 2, efekt 3 — opis] [EndCoin] 대상의 [Laceration] 위력 25 감소. 해당 수치만큼 [Laceration]을 얻고, [BloodDinner] 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [Laceration], [BloodDinner]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [EndCoin] The target loses 25 [Laceration] Potency. Gain [Laceration] and increase [BloodDinner] equal to that value
   PL: [EndCoin] [Laceration] celu: moc -25. Zyskuje: [Laceration] o tej wartości, [BloodDinner] rośnie o nią
1065. [Umiejętność wroga [841012] (ulepszenie 1) — nazwa] 돈키호테류 경혈 오의 - 구
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841012].levelList[level=1].name
   limit: do 70 znaków
   EN: Ascendant Don Quixote Hardblood Arts - The Sphere
   PL: Sekretna technika Twardej Krwi Don Quixote - Kula
1066. [Umiejętność wroga [841012] (ulepszenie 1) — opis] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[BloodDinner_Common_Accumulation]만큼 피해량이 증가함.(최대 300%)\n[WhenUse] 정신력 30 회복\n[WhenUse] [RegainedStrength] 10당 합 위력 +1\n[EndSkill] [RegainedStrength] 모두 소모. 이번 턴과 다음 턴에 [Vulnerable] 5 얻음. 다음 턴에 [Binding] 2 얻음.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841012].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner_Common_Accumulation], [WhenUse], [RegainedStrength], [EndSkill], [Vulnerable], [Binding]
   znaczenie tagów: [BloodDinner_Common_Accumulation] = 공용 누적 소모 혈찬 / Bloodfeast Consumed (shared); [WhenUse] = [사용시] / [On Use]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile; [Binding] = 속박 / Bind
   EN: Cannot be Staggered until he uses this Skill.\nDeal more damage equal to [BloodDinner_Common_Accumulation]. (max 300%)\n[WhenUse] Heal 30 SP\n[WhenUse] Clash Power +1 for every 10 [RegainedStrength]\n[EndSkill] Consume all [RegainedStrength]. Gain 5 [Vulnerable] this turn and next turn. Gain 2 [Binding] next turn.
   PL: Do użycia tej umiejętności nie wpada w stan przełamania.\nObrażenia rosną o wartość efektu [BloodDinner_Common_Accumulation].(maks. 300%)\n[WhenUse] Odzyskuje 30 pkt Poczytalności\n[WhenUse] Za każde 10 pkt efektu [RegainedStrength]: siła starcia +1\n[EndSkill] Zużywa całość: [RegainedStrength]. W tej i następnej turze zyskuje: [Vulnerable] 5. Na następną turę zyskuje: [Binding] 2.
1067. [Umiejętność wroga [841012] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841012].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1068. [Umiejętność wroga [841012] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841012].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1069. [Umiejętność wroga [837501] (ulepszenie 1) — nazwa] 키익
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837501].levelList[level=1].name
   limit: do 40 znaków
   EN: Ksssh
   PL: Ksss
1070. [Umiejętność wroga [837501] (ulepszenie 1) — opis] [WhenUse] [DuelDeclaration_Camille] 부여\n[WhenUse] 자신의 [Breath] 5 얻음\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837501].levelList[level=1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [Umiejętność wroga [837502] (ulepszenie 1) — nazwa] 키이이익
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].name
   limit: do 40 znaków
   EN: Hnnnhhhhhh
   PL: Hnnnhhh
1072. [Umiejętność wroga [837502] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [Umiejętność wroga [837502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1074. [Umiejętność wroga [837502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1075. [Umiejętność wroga [837502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1076. [Umiejętność wroga [837502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1077. [Umiejętność wroga [837503] (ulepszenie 1) — nazwa] 키이
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837503].levelList[level=1].name
   limit: do 40 znaków
   EN: Kihh
   PL: Kihh
1078. [Umiejętność wroga [837503] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 7 이상이면, 코인 위력 +2\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837503].levelList[level=1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1079. [Umiejętność wroga [837503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1080. [Umiejętność wroga [837503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1081. [Umiejętność wroga [837503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1082. [Umiejętność wroga [837504] (ulepszenie 1) — nazwa] 키익
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].name
   (powtórzenie elementu 1069 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Umiejętność wroga [837504] (ulepszenie 1) — opis] [WhenUse] 자신의 속도가 공격자보다 높을수록 코인 위력 +1 (속도 차이 2 당 코인 위력 +1. 최대 3)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].desc
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1084. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 4 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1086. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 5 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1087. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1088. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 5 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1089. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 속도가 7 이상이면, [Burst] 3 부여, [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1090. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [CriticalOnSucceedAttack] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1091. [Umiejętność wroga [837504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]당 피해량 +5% (최대 50%)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1092. [Umiejętność wroga [837505] (ulepszenie 1) — nazwa] 키긱
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837505].levelList[level=1].name
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Umiejętność wroga [837505] (ulepszenie 1) — opis] [WinDuel] 합 횟수에 비례하여 피해량이 증가 (합 횟수 1당 +10%. 최대 50%)\n[WinDuel] 다음 턴에 [Agility] 2 얻음\n[DefeatDuel] 다음 턴에 [Binding] 2 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837505].levelList[level=1].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1094. [Umiejętność wroga [837505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1095. [Umiejętność wroga [837506] (ulepszenie 1) — nazwa] 키기기긱
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837506].levelList[level=1].name
   limit: do 40 znaków
   EN: Knhhh
   PL: Kiiiik
1096. [Umiejętność wroga [837506] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837506].levelList[level=1].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1097. [Umiejętność wroga [841013] (ulepszenie 1) — nazwa] 돈키호테류 경혈 오의 - 라 샹그레
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841013].levelList[level=1].name
   limit: do 70 znaków
   EN: Ascendant Don Quixote Hardblood Arts - La Sangre
   PL: Sekretna technika Twardej Krwi Don Quixote - La Sangre
1098. [Umiejętność wroga [841301] (ulepszenie 1) — nazwa] 빛나는 모험의 기억
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841301].levelList[level=1].name
   limit: do 50 znaków
   EN: Shining Memories of the Adventure
   PL: Lśniące wspomnienia przygody
1099. [Umiejętność wroga [841301] (ulepszenie 1) — opis] [StartBattle] 무작위 수감자 1명에게 [ParryingResultUp] 1, [AttackDmgUp] 1 부여\n[StartBattle] 돈키호테와 굳어진 꿈에게 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841301].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [ParryingResultUp], [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: [StartBattle] Apply 1 [ParryingResultUp] and 1 [AttackDmgUp] to a random Sinner\n[StartBattle] Inflict 1 [Vulnerable] against both Don Quixote and his Coagulated Dream
   PL: [StartBattle] Nakłada na 1 losowego Grzesznika: [ParryingResultUp] 1, [AttackDmgUp] 1\n[StartBattle] Nakłada na Don Quixote i Skrzepły Sen: [Vulnerable] 1
