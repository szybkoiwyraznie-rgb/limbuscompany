# Tożsamości, umiejętności i pasywki — wpisy wspólne oraz wydarzeniowe — Limbus Company

Pozostałe karty, umiejętności przemian, pasywki oraz kwestie głosowe nieprzypisane bezpośrednio do pojedynczej karty w StaticData.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tożsamość specjalna [9999] (Personalities)
- plik gry: `Personalities.json`

1. [Tożsamość [9999] — tytuł] 붉은시선
   źródło: Personalities.json :: dataList[id=9999].title
   limit: do 40 znaków
   EN: The Red Gaze
   PL: Szkarłatne Spojrzenie
2. [Tożsamość [9999] — nazwa] 베르길리우스
   źródło: Personalities.json :: dataList[id=9999].name
   limit: do 40 znaków
   EN: Vergilius
   PL: Vergilius

## Tożsamości i pasywki (wspólne / dodatkowe): AbDlg_Merusault
- plik gry: `AbDlg_Merusault.json`

3. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 문제 없다.
   źródło: AbDlg_Merusault.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Not a problem.
   PL: Bez problemu.
4. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 할 수 있다.
   źródło: AbDlg_Merusault.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: It’s doable.
   PL: Wykonalne.
5. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 해보도록 하지.
   źródło: AbDlg_Merusault.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: I will try.
   PL: Spróbuję.
6. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 다른 자가 낫다.
   źródło: AbDlg_Merusault.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: There are better options.
   PL: Lepszy byłby ktoś inny.
7. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 미쳤나 보군.
   źródło: AbDlg_Merusault.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: You must be mad.
   PL: Kierownik chyba oszalał.
8. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 해냈다.
   źródło: AbDlg_Merusault.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: I made it.
   PL: Wykonano.
9. [Test Anomalii — 뫼르소 (Meursault) — kwestia] 실패했군.
   źródło: AbDlg_Merusault.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: I failed.
   PL: Porażka.

## Tożsamości i pasywki (wspólne / dodatkowe): Characters
- plik gry: `Characters.json`

10. [Tożsamości i pasywki (wspólne / dodatkowe) [400005] — nazwa] 가시춘
   źródło: Characters.json :: dataList[id=400005].name
   limit: do 40 znaków
   EN: Jia Xichun
   PL: Jia Xichun

## Tożsamości i pasywki (wspólne / dodatkowe): Passive-a1c971
- plik gry: `Passive-a1c971.json`

11. [Tożsamości i pasywki (wspólne / dodatkowe) [108001] — nazwa] 죄악 저항
   źródło: Passive-a1c971.json :: dataList[id=108001].name
   limit: do 40 znaków
   EN: Sin Resistance
   PL: Odporność na Grzechy
12. [Tożsamości i pasywki (wspólne / dodatkowe) [108001] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 피해 50% 감소
   źródło: Passive-a1c971.json :: dataList[id=108001].desc
   limit: do 120 znaków
   EN: Unless this unit is Staggered or Part Broken, take -50% damage
   PL: Jeśli nie ma przełamania ani zniszczonej części: otrzymywane obrażenia -50%
13. [Tożsamości i pasywki (wspólne / dodatkowe) [108002] — nazwa] 울려퍼지는 진동
   źródło: Passive-a1c971.json :: dataList[id=108002].name
   limit: do 40 znaków
   EN: Resonating Tremor
   PL: Rozbrzmiewające Drżenie
14. [Tożsamości i pasywki (wspólne / dodatkowe) [108002] — opis] 피격 시 대상에게 [Vibration] 횟수 2 증가\n대상에게 [Vibration]이 있으면, 적중 시 모든 적에게 [Vibration] 2 부여.\n공격 종료 시 적이 사망하면, 모든 적 [Vibration] 횟수 4 증가.
   źródło: Passive-a1c971.json :: dataList[id=108002].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When hit, inflict +2 [Vibration] against the Attacker\nIf the target has [Vibration], inflict 2 [Vibration] against all enemies On Hit.\nAttack End: If the target is defeated, inflict +4 [Vibration] against all enemies
   PL: Po przyjęciu ciosu nakłada na cel: [Vibration] (licznik +2)\nJeśli cel ma efekt [Vibration], przy trafieniu nakłada na wszystkich wrogów: [Vibration] 2.\nJeśli po ataku wróg ginie, [Vibration] u wszystkich wrogów: licznik +4.
15. [Tożsamości i pasywki (wspólne / dodatkowe) [108101] — nazwa] 죄악 저항
   źródło: Passive-a1c971.json :: dataList[id=108101].name
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Tożsamości i pasywki (wspólne / dodatkowe) [108101] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 80% 감소
   źródło: Passive-a1c971.json :: dataList[id=108101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Sinking] damage
   PL: Jeśli nie ma przełamania ani zniszczonej części: otrzymywane obrażenia od efektu [Sinking] -80%
17. [Tożsamości i pasywki (wspólne / dodatkowe) [108102] — nazwa] 전염되는 우울
   źródło: Passive-a1c971.json :: dataList[id=108102].name
   limit: do 40 znaków
   EN: Infectious Gloom
   PL: Zaraźliwe Przygnębienie
18. [Tożsamości i pasywki (wspólne / dodatkowe) [108102] — opis] 턴 시작 시 정신력이 가장 높은 적을 제외한 모든 적에게 [Sinking]을 5 부여\n공격 종료 시 적이 사망하면, 모든 적 정신력 10 감소, 모든 적들에게 [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Passive-a1c971.json :: dataList[id=108102].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Turn Start: Inflict 5 [Sinking] against all enemies except for the one with the most SP\nAttack End: If the enemy is defeated, all enemies lose 10 SP; then, inflict 3 [Sinking] and +2 [Sinking] Count against all enemies
   PL: Na początku tury nakłada na wszystkich wrogów (oprócz tego z najwyższą Poczytalnością): [Sinking] 5\nJeśli po ataku wróg ginie, Poczytalność wszystkich wrogów -10, nakłada na wszystkich wrogów: [Sinking] 3, [Sinking] (licznik +2)
19. [Tożsamości i pasywki (wspólne / dodatkowe) [9018101] — nazwa] 이빨
   źródło: Passive-a1c971.json :: dataList[id=9018101].name
   limit: do 40 znaków
   EN: Teeth
   PL: Zęby
20. [Tożsamości i pasywki (wspólne / dodatkowe) [9018101] — opis] 공격 적중 시, 자신의 체력 5 회복. 50% 확률로 [Laceration]을 1 부여
   źródło: Passive-a1c971.json :: dataList[id=9018101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Hit, heal 5 HP. 50% chance to inflict 1 [Laceration]
   PL: Przy trafieniu atakiem odzyskuje 5 pkt HP. 50% szans na nałożenie: [Laceration] 1
21. [Tożsamości i pasywki (wspólne / dodatkowe) [9018102] — nazwa] 초롱
   źródło: Passive-a1c971.json :: dataList[id=9018102].name
   limit: do 40 znaków
   EN: Lantern
   PL: Latarnia
22. [Tożsamości i pasywki (wspólne / dodatkowe) [9018102] — opis] 전투 시작 시 두명 이상의 타겟이 되었다면, [Protection] 1, [ParryingResultUp] 1. [PlusCoinValueUp] 1 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018102].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Protection], [ParryingResultUp], [PlusCoinValueUp]
   znaczenie tagów: [Protection] = 보호 / Protection; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: Combat Start: if this unit is targeted by 2+ units, gain 1 [Protection], 1 [ParryingResultUp], and 1 [PlusCoinValueUp]
   PL: Jeśli na początku walki stanie się celem co najmniej dwóch, zyskuje: [Protection] 1, [ParryingResultUp] 1, [PlusCoinValueUp] 1
23. [Tożsamości i pasywki (wspólne / dodatkowe) [9018103] — nazwa] 검열된 용기
   źródło: Passive-a1c971.json :: dataList[id=9018103].name
   limit: do 40 znaków
   EN: Censored Courage
   PL: Ocenzurowana Odwaga
24. [Tożsamości i pasywki (wspólne / dodatkowe) [9018103] — opis] 공격 종료시 대상을 흐트러짐 상태로 만들거나 처치했다면, 스테이지 시작시 최대 체력의 20%만큼 최대 체력 증가[TabExplain] (최대 100% 증가)
   źródło: Passive-a1c971.json :: dataList[id=9018103].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Attack End: If the target is either Staggered or defeated, raise this unit's max HP by 20% of the max HP at Encounter Start (max +100%)
   PL: Jeśli po ataku cel zostaje przełamany lub zabity, na początku etapu maks. HP rośnie[TabExplain] o 20% maks. HP (maks. wzrost 100%)
25. [Tożsamości i pasywki (wspólne / dodatkowe) [9018104] — nazwa] 검열된 정의
   źródło: Passive-a1c971.json :: dataList[id=9018104].name
   limit: do 40 znaków
   EN: Censored Justice
   PL: Ocenzurowana Sprawiedliwość
26. [Tożsamości i pasywki (wspólne / dodatkowe) [9018104] — opis] 턴 종료시 자신의 공격 스킬을 적중 시키지 못했다면, 다음 턴에 속도 최솟값, 최댓값 1 증가, [AttackDmgUp] 3 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018104].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If this unit failed to hit with its Attack Skills, raise Min & Max Speed values by 1 and gain 3 [AttackDmgUp] next turn
   PL: Jeśli do końca tury umiejętność ataku nie trafiła, w następnej turze minimalna i maksymalna szybkość +1, zyskuje: [AttackDmgUp] 3
27. [Tożsamości i pasywki (wspólne / dodatkowe) [9018105] — nazwa] 어딘가 다른 초롱
   źródło: Passive-a1c971.json :: dataList[id=9018105].name
   limit: do 40 znaków
   EN: Oddly Uncanny Lantern
   PL: Dziwnie Inna Latarnia
28. [Tożsamości i pasywki (wspólne / dodatkowe) [9018105] — opis] 전투 시작 시, 자신을 타겟한 인격 수당 [Vulnerable] 1 얻음 (최대 5)\n전투 시작 시, 모든 적이 자신을 공격한다면, 공격 가중치 +1\n- 적 수만큼 공격 레벨 증가 1, 체력을 회복할 때, 5 추가로 회복
   źródło: Passive-a1c971.json :: dataList[id=9018105].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Combat Start: Gain 1 [Vulnerable] for every Identity that targeted this unit (max 5)\nCombat Start: If all enemies attack this unit, Atk Weight +1\n- Gain Offense Level equal to the number of enemies; when this unit heals, heal 5 additional HP
   PL: Na początku walki za każdą Tożsamość mającą tę jednostkę za cel zyskuje: [Vulnerable] 1 (maks. 5)\nJeśli na początku walki wszyscy wrogowie ją atakują: waga ataku +1\n- Wzrost Poziomu Ataku o 1 za każdego wroga, przy odzyskiwaniu HP odzyskuje o 5 więcej
29. [Tożsamości i pasywki (wspólne / dodatkowe) [9018106] — nazwa] BLACK 속성 무기
   źródło: Passive-a1c971.json :: dataList[id=9018106].name
   limit: do 40 znaków
   EN: BLACK Type Weapon
   PL: Broń Typu BLACK
30. [Tożsamości i pasywki (wspólne / dodatkowe) [9018106] — opis] 공격 적중 시 체력과 정신 피해를 같이 입힘
   źródło: Passive-a1c971.json :: dataList[id=9018106].desc
   limit: do 120 znaków
   EN: On Hit, inflict both HP and SP damage
   PL: Trafienie atakiem zadaje jednocześnie obrażenia HP i Poczytalności
31. [Tożsamości i pasywki (wspólne / dodatkowe) [9018201] — nazwa] 검열된 지혜
   źródło: Passive-a1c971.json :: dataList[id=9018201].name
   limit: do 40 znaków
   EN: Censored Wisdom
   PL: Ocenzurowana Mądrość
32. [Tożsamości i pasywki (wspólne / dodatkowe) [9018201] — opis] 턴 시작 시, 정신력이 0 미만이면 5 ~ 20만큼 회복함
   źródło: Passive-a1c971.json :: dataList[id=9018201].desc
   limit: do 120 znaków
   EN: Turn Start: at less than 0 SP, heal 5~20 SP
   PL: Jeśli na początku tury Poczytalność jest poniżej 0, odzyskuje od 5 do 20 pkt
33. [Tożsamości i pasywki (wspólne / dodatkowe) [9018202] — nazwa] 검열된 절제
   źródło: Passive-a1c971.json :: dataList[id=9018202].name
   limit: do 40 znaków
   EN: Censored Temperance
   PL: Ocenzurowane Umiarkowanie
34. [Tożsamości i pasywki (wspólne / dodatkowe) [9018202] — opis] 피격 시 다음 턴에 [ParryingResultUp] 1, [Agility] 1 얻음 (최대 2)
   źródło: Passive-a1c971.json :: dataList[id=9018202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ParryingResultUp], [Agility]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Agility] = 신속 / Haste
   EN: When hit, gain 1 [ParryingResultUp] and 1 [Agility] next turn (max 2)
   PL: Po przyjęciu ciosu zyskuje na następną turę: [ParryingResultUp] 1, [Agility] 1 (maks. 2)
35. [Tożsamości i pasywki (wspólne / dodatkowe) [107901] — nazwa] 형제들이 부르고 있으며,
   źródło: Passive-a1c971.json :: dataList[id=107901].name
   limit: do 40 znaków
   EN: My Siblings Call to Me
   PL: Rodzeństwo mnie woła,
36. [Tożsamości i pasywki (wspólne / dodatkowe) [107901] — opis] 턴 종료 시 (최대 체력 - 현재 체력) 3%당 공격 레벨 증가 1 얻음. (최대 5)\n턴 종료 시 [BloodDinner] 300당 다음 턴에 속도 최솟값, 최댓값 +1\n전체 체력의 60% 이하로 감소하지 않음.
   źródło: Passive-a1c971.json :: dataList[id=107901].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast
   EN: Turn End: For every 3% missing HP on self, gain 1 Offense Level Up. (max 5)\nTurn End: Gain +1 Min & Max Speed next turn for every 300 [BloodDinner]\nThis unit's HP cannot be reduced below 60%.
   PL: Na koniec tury za każde 3% (maks. HP - obecne HP) zyskuje Wzrost Poziomu Ataku 1. (maks. 5)\nNa koniec tury za każde 300 efektu [BloodDinner] w następnej turze minimalna i maksymalna szybkość +1\nHP nie spada do 60% całości ani niżej.
37. [Tożsamości i pasywki (wspólne / dodatkowe) [107902] — nazwa] 경혈
   źródło: Passive-a1c971.json :: dataList[id=107902].name
   limit: do 40 znaków
   EN: Hardblood
   PL: Twarda Krew
38. [Tożsamości i pasywki (wspólne / dodatkowe) [107902] — opis] 전투 시작 시, [BloodArmor]을 1 얻음\n[BloodArmor]이 1 미만으로 감소하지 않음.\n[BloodArmor]이 10 이상이면, [BloodArmor_2nd]로 전환됨.\n[BloodArmor_2nd]이 20 이상이면, [BloodArmor_3rd]로 전환됨.\n단계에 따라 속도 최솟값, 최댓값 1 증가 (최대 2)\n[BloodArmor]이 소모되어, 부족해지면 이전 단계가 됨
   źródło: Passive-a1c971.json :: dataList[id=107902].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BloodArmor], [BloodArmor_2nd], [BloodArmor_3rd]
   znaczenie tagów: [BloodArmor] = 경혈 / Hardblood; [BloodArmor_2nd] = 경혈 II / Hardblood II; [BloodArmor_3rd] = 경혈 III / Hardblood III
   EN: Combat Start: Gain 1 [BloodArmor]\n- [BloodArmor] cannot drop below 1\n- At 10+ [BloodArmor], convert them to [BloodArmor_2nd].\n- At 20+ [BloodArmor_2nd], convert them to [BloodArmor_3rd].\nGain Min & Max Speed based on the Stage of this effect (max 2)\nIf this unit consumes [BloodArmor] and drops below the above thresholds, revert to previous Stages accordingly
   PL: Na początku walki zyskuje: [BloodArmor] 1\n[BloodArmor] nie spada poniżej 1.\nJeśli [BloodArmor] wynosi co najmniej 10, przechodzi w nowy efekt: [BloodArmor_2nd].\nJeśli [BloodArmor_2nd] wynosi co najmniej 20, przechodzi w nowy efekt: [BloodArmor_3rd].\nZależnie od stopnia minimalna i maksymalna szybkość +1 (maks. 2)\nGdy [BloodArmor] zostaje zużyte i przestaje wystarczać, wraca poprzedni stopień
39. [Tożsamości i pasywki (wspólne / dodatkowe) [107903] — nazwa] 피를 원하고 있어
   źródło: Passive-a1c971.json :: dataList[id=107903].name
   limit: do 40 znaków
   EN: They Crave Blood
   PL: Łakną Krwi
40. [Tożsamości i pasywki (wspólne / dodatkowe) [107903] — opis] 턴 종료 시 패닉이면 패닉을 해제하고, [BloodDinner]을 50 소모해서 [Enhancement] 3을 얻음\n- [BloodDinner]을 소모하지 못했으면 [Laceration]을 30 얻고 [Enhancement] 3, [AttackDmgUp] 2를 얻음
   źródło: Passive-a1c971.json :: dataList[id=107903].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [Enhancement], [Laceration], [AttackDmgUp]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Laceration] = 출혈 / Bleed; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If Panicked, recover from Panic, and consume 50 [BloodDinner] to gain 3 [Enhancement]\n- If this unit failed to consume [BloodDinner], gain 30 [Laceration], 3 [Enhancement], and 2 [AttackDmgUp]
   PL: Jeśli na koniec tury trwa panika, przerywa ją i zużywa: [BloodDinner] 50, by zyskać: [Enhancement] 3\n- Jeśli zużycie [BloodDinner] się nie uda, zyskuje: [Laceration] 30, [Enhancement] 3, [AttackDmgUp] 2
41. [Tożsamości i pasywki (wspólne / dodatkowe) [107904] — nazwa] 피갈망
   źródło: Passive-a1c971.json :: dataList[id=107904].name
   limit: do 40 znaków
   EN: Yearning for Blood
   PL: Głód Krwi
42. [Tożsamości i pasywki (wspólne / dodatkowe) [107904] — opis] 전투 시작 시, [Bloodthirst]을 얻음
   źródło: Passive-a1c971.json :: dataList[id=107904].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Bloodthirst]
   znaczenie tagów: [Bloodthirst] = 피갈망 / Yearning for Blood
   EN: Encounter Start: gain [Bloodthirst]
   PL: Na początku walki zyskuje: [Bloodthirst]
43. [Tożsamości i pasywki (wspólne / dodatkowe) [107905] — nazwa] 더 많은 혈찬을
   źródło: Passive-a1c971.json :: dataList[id=107905].name
   limit: do 40 znaków
   EN: More Bloodfeast
   PL: Więcej Krwawej Uczty
44. [Tożsamości i pasywki (wspólne / dodatkowe) [107905] — opis] 전투 중 자신의 공격 스킬 종료시 적이 사망했으면, 대상의 최대 체력만큼 [BloodDinner] 증가
   źródło: Passive-a1c971.json :: dataList[id=107905].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [BloodDinner]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast
   EN: If the target is defeated at the end of this unit's Attack Skill, increase [BloodDinner] by the target's max HP
   PL: Jeśli w walce po umiejętności ataku tej jednostki wróg ginie, [BloodDinner] rośnie o maks. HP celu
45. [Tożsamości i pasywki (wspólne / dodatkowe) [108201] — nazwa] 관찰
   źródło: Passive-a1c971.json :: dataList[id=108201].name
   limit: do 40 znaków
   EN: Observation
   PL: Obserwacja
46. [Tożsamości i pasywki (wspólne / dodatkowe) [108201] — opis] 스테이지 시작 시, 모든 적에게 [ObservedPerson] 1을 부여하고 [ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passive-a1c971.json :: dataList[id=108201].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [ObservedPerson], [Breath], [Vibration]
   znaczenie tagów: [ObservedPerson] = 피관찰자 / Subject of Observation; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: Encounter Start: Apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Na początku etapu nakłada na wszystkich wrogów: [ObservedPerson] 1, zyskuje: [Breath] (moc równa liczbie jednostek z efektem [ObservedPerson]), [Breath] (licznik rośnie)\n\nNa początku tury nakłada na cele bez efektu [ObservedPerson]: [ObservedPerson] 1\n\nZa każde 10 punktów efektu [ObservedPerson] celu: nakładane umiejętnościami [Vibration] (moc) +1, [Vibration] (licznik) +1 (maks. 3)
47. [Tożsamości i pasywki (wspólne / dodatkowe) [108202] — nazwa] 적응
   źródło: Passive-a1c971.json :: dataList[id=108202].name
   limit: do 40 znaków
   EN: Adaptation
   PL: Adaptacja
48. [Tożsamości i pasywki (wspólne / dodatkowe) [108202] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음
   źródło: Passive-a1c971.json :: dataList[id=108202].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [ObservedPerson]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken
   PL: Za każdym razem, gdy efekt umiejętności ataku tej jednostki zadaje obrażenia, zyskuje: [Breath] 1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, zyskuje dodatkowo: [Breath] 1\n\nZa każdym razem, gdy efekt umiejętności ataku wroga zadaje jej obrażenia, [Breath]: licznik +1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, [Breath]: dodatkowo licznik +1
49. [Tożsamości i pasywki (wspólne / dodatkowe) [108203] — nazwa] 방어기제
   źródło: Passive-a1c971.json :: dataList[id=108203].name
   limit: do 40 znaków
   EN: Defense Mechanism
   PL: Mechanizm Obronny
50. [Tożsamości i pasywki (wspólne / dodatkowe) [108203] — opis] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108203].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury zyskuje Tarczę równą 30% utraconego HP (nie więcej niż 15% maks. HP)\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 1,5)%\n- Tarcza otrzymuje dodatkowe 100% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 1, proporcjonalnie do liczby zniszczeń (maks. 5)
51. [Tożsamości i pasywki (wspólne / dodatkowe) [108204] — nazwa] 확증편향
   źródło: Passive-a1c971.json :: dataList[id=108204].name
   limit: do 40 znaków
   EN: Confirmation Bias
   PL: Efekt Potwierdzenia
52. [Tożsamości i pasywki (wspólne / dodatkowe) [108204] — opis] 턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 10만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108204].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Siphon 10 SP from targets with higher SP than this unit (max 3 targets in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Na koniec tury kradnie po 10 pkt Poczytalności celom o wyższej Poczytalności niż własna (maks. 3, od najwyższej Poczytalności, nie kumuluje się na tym samym celu\n(nie aktywuje się, gdy Hohenheim jest w panice)
53. [Tożsamości i pasywki (wspólne / dodatkowe) [108205] — nazwa] 가설 정립
   źródło: Passive-a1c971.json :: dataList[id=108205].name
   limit: do 40 znaków
   EN: Establish Hypothesis
   PL: Postawienie Hipotezy
54. [Tożsamości i pasywki (wspólne / dodatkowe) [108205] — opis] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108205].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: W trzeciej turze wzorzec się zmienia i zaczynają się przygotowania do potężnej umiejętności.\nPotem powyższy efekt aktywuje się, gdy na koniec tury [Breath] ma licznik co najmniej 30\n\nJeśli w fazie przygotowań do potężnej umiejętności nie otrzyma obrażeń HP, niszczycielska siła tej umiejętności mocno rośnie (obrażenia Tarczy się nie liczą)
55. [Tożsamości i pasywki (wspólne / dodatkowe) [108206] — nazwa] 부적응
   źródło: Passive-a1c971.json :: dataList[id=108206].name
   limit: do 40 znaków
   EN: Maladaptation
   PL: Nieprzystosowanie
56. [Tożsamości i pasywki (wspólne / dodatkowe) [108206] — opis] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108206].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [ObservedPerson]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: Przy osłabieniu przez wybór pasywka ‘Adaptacja’ działa w zmienionej postaci:\n\nZa każdym razem, gdy efekt umiejętności ataku tej jednostki zadaje obrażenia, zyskuje: [Breath] 1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15: [ObservedPerson] celu -3, a za to zyskuje dodatkowo: [Breath] 1\n\nZa każdym razem, gdy efekt umiejętności ataku wroga zadaje jej obrażenia, [Breath]: licznik +1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15: [ObservedPerson] celu -3, a za to [Breath]: dodatkowo licznik +1\n\nObrażenia krytyczne nie rosną ani nie maleją
57. [Tożsamości i pasywki (wspólne / dodatkowe) [108207] — nazwa] 엉성한 방어기제
   źródło: Passive-a1c971.json :: dataList[id=108207].name
   limit: do 40 znaków
   EN: Inadequate Defense Mechanism
   PL: Nieudolny Mechanizm Obronny
58. [Tożsamości i pasywki (wspólne / dodatkowe) [108207] — opis] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passive-a1c971.json :: dataList[id=108207].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: Przy osłabieniu przez wybór pasywka ‘Mechanizm Obronny’ działa w zmienionej postaci:\n\nNa początku tury zyskuje Tarczę równą 15% utraconego HP (nie więcej niż 5% maks. HP)\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 2)%\n- Tarcza otrzymuje dodatkowe 150% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 2, proporcjonalnie do liczby zniszczeń (maks. 10)
59. [Tożsamości i pasywki (wspólne / dodatkowe) [108208] — nazwa] 자기 의심
   źródło: Passive-a1c971.json :: dataList[id=108208].name
   limit: do 40 znaków
   EN: Self-doubt
   PL: Zwątpienie w Siebie
60. [Tożsamości i pasywki (wspólne / dodatkowe) [108208] — opis] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108208].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: Lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Przy osłabieniu przez wybór pasywka ‘Efekt Potwierdzenia’ działa w zmienionej postaci:\n\nNa początku tury własna Poczytalność -15\nNa koniec tury kradnie po 5 pkt Poczytalności celom o wyższej Poczytalności niż własna (maks. 3, od najwyższej Poczytalności, nie kumuluje się na tym samym celu)\n(nie aktywuje się, gdy Hohenheim jest w panice)
61. [Tożsamości i pasywki (wspólne / dodatkowe) [108209] — nazwa] 적응
   źródło: Passive-a1c971.json :: dataList[id=108209].name
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Tożsamości i pasywki (wspólne / dodatkowe) [108209] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음
   źródło: Passive-a1c971.json :: dataList[id=108209].desc
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Tożsamości i pasywki (wspólne / dodatkowe) [108210] — nazwa] 방어기제
   źródło: Passive-a1c971.json :: dataList[id=108210].name
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Tożsamości i pasywki (wspólne / dodatkowe) [108210] — opis] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108210].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury zyskuje Tarczę równą 30% utraconego HP (nie więcej niż 15% maks. HP)\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 1,5)%\n- Tarcza otrzymuje dodatkowe 100% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 1, proporcjonalnie do liczby zniszczeń (maks. 5)
65. [Tożsamości i pasywki (wspólne / dodatkowe) [108211] — nazwa] 부적응
   źródło: Passive-a1c971.json :: dataList[id=108211].name
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Tożsamości i pasywki (wspólne / dodatkowe) [108211] — opis] 선택지에 의하여 적응 패시브가 약화되어 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108211].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [ObservedPerson]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: Pasywka ‘Adaptacja’ zostaje osłabiona przez wybór i działa w zmienionej postaci:\n\nZa każdym razem, gdy efekt umiejętności ataku tej jednostki zadaje obrażenia, zyskuje: [Breath] 1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15: [ObservedPerson] celu -3, a za to zyskuje dodatkowo: [Breath] 1\n\nZa każdym razem, gdy efekt umiejętności ataku wroga zadaje jej obrażenia, [Breath]: licznik +1 (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15: [ObservedPerson] celu -3, a za to [Breath]: dodatkowo licznik +1\n\nObrażenia krytyczne nie rosną ani nie maleją
67. [Tożsamości i pasywki (wspólne / dodatkowe) [138904] — nazwa] 피갈망
   źródło: Passive-a1c971.json :: dataList[id=138904].name
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Tożsamości i pasywki (wspólne / dodatkowe) [138904] — opis] 전투 시작 시, [BloodthirstHard]을 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>스테이지 시작 시, 모든 수감자에게 [Laceration] 3 부여, [Laceration] 횟수 3 증가\n- 대기 해제된 수감자의 경우, 등장 턴에 효과 적용\n턴 시작 시, [Laceration]이 없는 수감자의 [Laceration] 횟수 3 증가</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>전투 시작 시 자신의 정신력이\n- 0 이상이면, 이번 턴 동안 [Laceration] 위력과 횟수 부여량 +2\n- 0 미만이면, 이번 턴 동안 모든 스킬의 코인이 [SuperCoin]으로 변경되고 피해량 +50%</u></b></mark></color>
   źródło: Passive-a1c971.json :: dataList[id=138904].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BloodthirstHard], [Laceration], [SuperCoin]
   znaczenie tagów: [BloodthirstHard] = 피갈망 / Yearning for Blood; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Encounter Start: Gain [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Encounter Start: Inflict 3 [Laceration] and +3 [Laceration] Count on all Sinners\n- For Sinners who Substitute in, this effect triggers in the turn said Sinners enter the battlefield\nTurn Start: Inflict +3 [Laceration] Count on Sinners without [Laceration]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Combat Start:\n- At 0+ SP, this unit inflicts an additional 2 [Laceration] Potency and Count\n- At less than 0 SP, converts Coins of all Skills into [SuperCoin]s and deal +50% damage</u></b></mark></color>
   PL: Na początku walki zyskuje: [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku etapu nakłada na wszystkich Grzeszników: [Laceration] 3, [Laceration] (licznik +3)\n- U Grzeszników wchodzących z rezerwy efekt działa w turze wejścia\nNa początku tury [Laceration] u Grzeszników bez tego efektu: licznik +3</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Jeśli na początku walki własna Poczytalność\n- wynosi co najmniej 0, w tej turze nakładane [Laceration] (moc) +2, [Laceration] (licznik) +2\n- jest poniżej 0, w tej turze monety wszystkich umiejętności to teraz [SuperCoin], obrażenia +50%</u></b></mark></color>

## Tożsamości i pasywki (wspólne / dodatkowe): Passive-walpu2
- plik gry: `Passive-walpu2.json`

69. [Tożsamości i pasywki (wspólne / dodatkowe) [814702] — nazwa] 의문
   źródło: Passive-walpu2.json :: dataList[id=814702].name
   limit: do 40 znaków
   EN: Doubt
   PL: Wątpliwość
70. [Tożsamości i pasywki (wspólne / dodatkowe) [814702] — opis] 공격 스킬로 적 처치 시, 모든 적에게 정신력 10 피해.
   źródło: Passive-walpu2.json :: dataList[id=814702].desc
   limit: do 120 znaków
   EN: When this unit defeats an enemy with an Attack Skill, deal 10 SP damage to all enemies.
   PL: Po zabiciu wroga umiejętnością ataku: 10 pkt obrażeń Poczytalności wszystkim wrogom.
71. [Tożsamości i pasywki (wspólne / dodatkowe) [814801] — nazwa] 생명
   źródło: Passive-walpu2.json :: dataList[id=814801].name
   limit: do 40 znaków
   EN: Life
   PL: Życie
72. [Tożsamości i pasywki (wspólne / dodatkowe) [814801] — opis] 공격 스킬로 적을 흐트러짐 혹은 처치 시, 자신의 체력 50 회복 (본체, 부위 둘 다 회복)
   źródło: Passive-walpu2.json :: dataList[id=814801].desc
   limit: do 140 znaków
   EN: When Staggering or Defeating an enemy with an Attack Skill, this unit heals 50 HP (Both Core and Part)
   PL: Po przełamaniu lub zabiciu wroga umiejętnością ataku odzyskuje 50 pkt HP (zarówno Korpus, jak i części)
73. [Tożsamości i pasywki (wspólne / dodatkowe) [814901] — nazwa] 고통
   źródło: Passive-walpu2.json :: dataList[id=814901].name
   limit: do 40 znaków
   EN: Pain
   PL: Ból
74. [Tożsamości i pasywki (wspólne / dodatkowe) [814901] — opis] 전투 중 아군이 죽었다면, 다음 턴에 속박 1, 공격 위력 증가 1, 피해량 증가 3을 얻음.
   źródło: Passive-walpu2.json :: dataList[id=814901].desc
   limit: do 120 znaków
   EN: If an ally is defeated in Combat, gain 1 Bind, 1 Attack Power Up, and 3 Damage Up next turn.
   PL: Jeśli w walce zginął sojusznik, w następnej turze zyskuje Spętanie 1, Wzrost Mocy Ataku 1, Wzrost Obrażeń 3.
75. [Tożsamości i pasywki (wspólne / dodatkowe) [814902] — nazwa] 약점
   źródło: Passive-walpu2.json :: dataList[id=814902].name
   limit: do 40 znaków
   EN: Weakness
   PL: Słabość
76. [Tożsamości i pasywki (wspólne / dodatkowe) [814902] — opis] 이 캐릭터가 사망하면 모든 적에게 다음 턴에 피해량 증가 5를 부여. 이 효과는 중첩되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=814902].desc
   limit: do 120 znaków
   EN: If this unit dies, apply 5 Damage Up next turn to all enemies. This effect does not stack.
   PL: Gdy ta postać ginie, nakłada na wszystkich wrogów na następną turę Wzrost Obrażeń 5. Efekt nie kumuluje się.
77. [Tożsamości i pasywki (wspólne / dodatkowe) [815001] — nazwa] 무책임
   źródło: Passive-walpu2.json :: dataList[id=815001].name
   limit: do 40 znaków
   EN: Irresponsible
   PL: Nieodpowiedzialność
78. [Tożsamości i pasywki (wspólne / dodatkowe) [815001] — opis] 녹빛여명 - 의문 - δ를 제외한 아군이 없다면, 의문과 생명의 효과가 2배로 적용됨.
   źródło: Passive-walpu2.json :: dataList[id=815001].desc
   limit: do 140 znaków
   EN: If there are no other allies than Dawn of Green - Doubt - δ, double the effects of 'Doubt' and 'Life'.
   PL: Jeśli nie ma sojuszników poza jednostką Zielony Świt - Zwątpienie - δ, efekty ‘Wątpliwość’ i ‘Życie’ działają podwójnie.
79. [Tożsamości i pasywki (wspólne / dodatkowe) [815002] — nazwa] 시작
   źródło: Passive-walpu2.json :: dataList[id=815002].name
   limit: do 40 znaków
   EN: Beginning
   PL: Początek
80. [Tożsamości i pasywki (wspólne / dodatkowe) [815002] — opis] 이 캐릭터가 살아있으면 턴 종료 시 적이 생성되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=815002].desc
   limit: do 120 znaków
   EN: If this unit is alive, no enemies are generated at Turn End.
   PL: Dopóki ta postać żyje, na koniec tury nie pojawiają się nowi wrogowie.

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-BossRaid
- plik gry: `Passives-BossRaid.json`

81. [Tożsamości i pasywki (wspólne / dodatkowe) [500101] — nazwa] 장난이 길었군
   źródło: Passives-BossRaid.json :: dataList[id=500101].name
   limit: do 40 znaków
   EN: Enough Games
   PL: Dość Tych Zabaw
82. [Tożsamości i pasywki (wspólne / dodatkowe) [500101] — opis] 턴 시작시마다 현재 턴 수만큼 [AttackUp] 얻음
   źródło: Passives-BossRaid.json :: dataList[id=500101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start: Gain [AttackUp] equal to current turn count
   PL: Na początku każdej tury zyskuje: [AttackUp] w wartości równej numerowi tury
83. [Tożsamości i pasywki (wspólne / dodatkowe) [500102] — nazwa] 장부에 적어두지
   źródło: Passives-BossRaid.json :: dataList[id=500102].name
   limit: do 40 znaków
   EN: That's Goin' in the Book
   PL: Zapiszę to w Księdze
84. [Tożsamości i pasywki (wspólne / dodatkowe) [500102] — opis] 턴 시작시, 모든 적에게 [RicardoBookRaid] 1 부여\n\n피격시 공격자에게 [RicardoBookRaid] 2 부여\n공격 적중시 대상의 [RicardoBookRaid] 1 감소\n\n이번 전투 동안 자신이 감소시킨 [RicardoBookRaid]만큼 [RicardoTattooRaid] 얻음
   źródło: Passives-BossRaid.json :: dataList[id=500102].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [RicardoBookRaid], [RicardoTattooRaid]
   znaczenie tagów: [RicardoBookRaid] = 장부에 적힘 / Written in the Book; [RicardoTattooRaid] = 원한 문신 / Vengeance Tattoo
   EN: Turn Start: Inflict 1 [RicardoBookRaid] on all enemies\n\nWhen hit, inflict 2 [RicardoBookRaid] on the attacker\nOn Hit, reduce [RicardoBookRaid] on target by 1\n\nGain [RicardoTattooRaid] equal to the cumulative Stack of [RicardoBookRaid] reduced by this unit in this Encounter
   PL: Na początku tury nakłada na wszystkich wrogów: [RicardoBookRaid] 1\n\nPo przyjęciu ciosu nakłada na atakującego: [RicardoBookRaid] 2\nPrzy trafieniu atakiem [RicardoBookRaid] celu -1\n\nZyskuje: [RicardoTattooRaid] w wartości równej temu, o ile w tej walce spadł dzięki tej jednostce efekt [RicardoBookRaid]
85. [Tożsamości i pasywki (wspólne / dodatkowe) [500103] — nazwa] 그 죄가 너무 크군
   źródło: Passives-BossRaid.json :: dataList[id=500103].name
   limit: do 40 znaków
   EN: Too Grave a Sin
   PL: Zbyt Wielki to Grzech
86. [Tożsamości i pasywki (wspólne / dodatkowe) [500103] — opis] 스킬 사용시 대상의 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 20 이상이면,</u></b></mark></color>\n해당 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 최대인 대상을 리카르도가 스킬로 지정</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>타겟 변경 불가</u></b></mark></color> 상태가 됨
   źródło: Passives-BossRaid.json :: dataList[id=500103].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RicardoBookRaid], [SuperCoin]
   znaczenie tagów: [RicardoBookRaid] = 장부에 적힘 / Written in the Book; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: On Use of a Skill, if target has <color=#ff6000><mark=#ff000040><b><u>20+ [RicardoBookRaid]</u></b></mark></color>, convert all Coins on that Skill to [SuperCoin]s\n\n<color=#ff6000><mark=#ff000040><b><u>If Ricardo's Skill targets a unit that has max [RicardoBookRaid] Stack, the said Skill gains the 'Cannot change target' attribute</u></b></mark></color>
   PL: Przy użyciu umiejętności, jeśli <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid] celu wynosi co najmniej 20,</u></b></mark></color>\nwszystkie monety tej umiejętności to teraz [SuperCoin]\n\nJeśli Ricardo <color=#ff6000><mark=#ff000040><b><u>obrał umiejętnością cel o najwyższym efekcie [RicardoBookRaid]</u></b></mark></color>, przechodzi w stan <color=#ff6000><mark=#ff000040><b><u>braku możliwości zmiany celu</u></b></mark></color>
87. [Tożsamości i pasywki (wspólne / dodatkowe) [500104] — nazwa] 얌전히 집행당해라
   źródło: Passives-BossRaid.json :: dataList[id=500104].name
   limit: do 60 znaków
   EN: Don't Resist and Accept Your Punishments
   PL: Grzecznie Poddaj się Egzekucji
88. [Tożsamości i pasywki (wspólne / dodatkowe) [500104] — opis] 전투 시작시 대상이 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color>\n해당 대상에게 가하는 피해량 -30%
   źródło: Passives-BossRaid.json :: dataList[id=500104].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: Combat Start: <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color>, deal -30% damage against those targets
   PL: Jeśli na początku walki cel <color=#ff6000><mark=#ff000040><b><u>ma wyposażoną umiejętność obronną,</u></b></mark></color>\nobrażenia zadawane temu celowi -30%
89. [Tożsamości i pasywki (wspólne / dodatkowe) [500105] — nazwa] 가족애
   źródło: Passives-BossRaid.json :: dataList[id=500105].name
   limit: do 40 znaków
   EN: Familial Love
   PL: Miłość Rodzinna
90. [Tożsamości i pasywki (wspólne / dodatkowe) [500105] — opis] <color=#ff6000><mark=#ff000040><b><u>체력이 60% 이하면, 페이즈 변경</u></b></mark></color>\n- 자신의 고유 효과 외 나머지 효과 전부 소멸
   źródło: Passives-BossRaid.json :: dataList[id=500105].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: <color=#ff6000><mark=#ff000040><b><u>At 60%- HP, enter a new phase</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit
   PL: <color=#ff6000><mark=#ff000040><b><u>Gdy HP wynosi 60% lub mniej, zmienia się faza</u></b></mark></color>\n- Znikają wszystkie efekty poza własnymi unikalnymi
91. [Tożsamości i pasywki (wspólne / dodatkowe) [500106] — nazwa] 흑수놈이 남긴 상처가 쑤시는군
   źródło: Passives-BossRaid.json :: dataList[id=500106].name
   limit: do 60 znaków
   EN: That Heishou's Left Me a Smarting Ache
   PL: Rana od Tego Heishou Wciąż Mnie Rwie
92. [Tożsamości i pasywki (wspólne / dodatkowe) [500106] — opis] 2페이즈 전용 패시브\n2페이즈 시작시 리카르도에게 [BurstAgility], [BurstZilu]를 부여함\n리카르도가 받는 탐식 피해 +50%
   źródło: Passives-BossRaid.json :: dataList[id=500106].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [BurstAgility], [BurstZilu]
   znaczenie tagów: [BurstAgility] = 주살【신속】 / Deathrite【Haste】; [BurstZilu] = 주살【파】 / Deathrite 【Fissure】
   EN: Phase 2 exclusive Passive\nAt the start of Phase 2, inflict [BurstAgility] and [BurstZilu] on Ricardo\nRicardo takes +50% Gluttony damage
   PL: Pasywka tylko w 2. fazie\nNa początku 2. fazy nakłada na Ricardo: [BurstAgility], [BurstZilu]\nObrażenia od Obżarstwa otrzymywane przez Ricardo +50%
93. [Tożsamości i pasywki (wspólne / dodatkowe) [500107] — nazwa] 중지의 우선 복수 대상이다
   źródło: Passives-BossRaid.json :: dataList[id=500107].name
   limit: do 60 znaków
   EN: You're The Middle's Priority Revenge Target
   PL: Jesteś Pierwszy na Liście Zemsty Środkowego Palca
94. [Tożsamości i pasywki (wspólne / dodatkowe) [500107] — opis] 턴 시작시 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 30인 대상이 있으면,</u></b></mark></color>\n추가 스킬 슬롯을 생성하여 '즉결 처형이다!' 사용
   źródło: Passives-BossRaid.json :: dataList[id=500107].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RicardoBookRaid]
   znaczenie tagów: [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>If there is a unit that has 30 [RicardoBookRaid]</u></b></mark></color>, gain an additional Skill Slot and use "IMMEDIATE, COMPLETE, AND TOTAL EXTERMINATION!" Skill with it
   PL: Jeśli na początku tury <color=#ff6000><mark=#ff000040><b><u>istnieje cel, którego [RicardoBookRaid] wynosi 30,</u></b></mark></color>\ntworzy dodatkowy slot umiejętności i używa ‘Doraźna egzekucja!’
95. [Tożsamości i pasywki (wspólne / dodatkowe) [500108] — nazwa] 작은 형님
   źródło: Passives-BossRaid.json :: dataList[id=500108].name
   limit: do 40 znaków
   EN: The Big Brother
   PL: Starszy Brat
96. [Tożsamości i pasywki (wspólne / dodatkowe) [500108] — opis] 2턴부터 매 턴 시작 시 자신을 포함한 <color=#ff6000><mark=#ff000040><b><u>모든 아군의 정신력 10 회복</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -20%
   źródło: Passives-BossRaid.json :: dataList[id=500108].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Starting from turn 2, <color=#ff6000><mark=#ff000040><b><u>all allies, including this unit, heal 10 SP at Turn Start</u></b></mark></color>\nTake -20% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Od 2. tury na początku każdej tury <color=#ff6000><mark=#ff000040><b><u>wszyscy sojusznicy (wliczając tę jednostkę) odzyskują 10 pkt Poczytalności</u></b></mark></color>\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -20%
97. [Tożsamości i pasywki (wspólne / dodatkowe) [500109] — nazwa] 머리 털기
   źródło: Passives-BossRaid.json :: dataList[id=500109].name
   limit: do 40 znaków
   EN: Brush it Off
   PL: Otrząsnąć się
98. [Tożsamości i pasywki (wspólne / dodatkowe) [500109] — opis] 패닉 변경 불가 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 0으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하면, 페이즈 변경</u></b></mark></color>\n-자신의 고유 효과 외 나머지 효과 전부 소멸
   źródło: Passives-BossRaid.json :: dataList[id=500109].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: Gain the Fixed Panic attribute\nTurn End: If this unit is in Panic, reset SP to 0\n\n<color=#ff6000><mark=#ff000040><b><u>At 50%- HP, enter a new phase</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit
   PL: Działa efekt braku możliwości zmiany paniki,\na jeśli na koniec tury trwa panika, Poczytalność zmienia się na 0\n\n<color=#ff6000><mark=#ff000040><b><u>Gdy HP wynosi 50% lub mniej, zmienia się faza</u></b></mark></color>\n-Znikają wszystkie efekty poza własnymi unikalnymi
99. [Tożsamości i pasywki (wspólne / dodatkowe) [500110] — nazwa] 머리 털기
   źródło: Passives-BossRaid.json :: dataList[id=500110].name
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Tożsamości i pasywki (wspólne / dodatkowe) [500110] — opis] 패닉 변경 불가 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 0으로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=500110].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain the Fixed Panic attribute\nTurn End: If this unit is in Panic, reset SP to 0
   PL: Działa efekt braku możliwości zmiany paniki,\na jeśli na koniec tury trwa panika, Poczytalność zmienia się na 0
101. [Tożsamości i pasywki (wspólne / dodatkowe) [501401] — nazwa] 장소형 뒤틀림: 현상소
   źródło: Passives-BossRaid.json :: dataList[id=501401].name
   limit: do 50 znaków
   EN: Location-type Distortion: Photo Lab
   PL: Zniekształcenie Miejsca: Ciemnia
102. [Tożsamości i pasywki (wspólne / dodatkowe) [501401] — opis] 이 유닛은 사망하지 않고, 자신을 메인 타겟 대상으로 한 스킬 피해만 적용되며, 그 외의 피해를 받지 않음 \n\n속도가 1로 고정됨\n\n스테이지 등장 후 턴 시작시, [PhotoTransitionChoiCamera]을 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 체력이 1이 되거나 턴 시작시 [PhotoTransitionChoiCamera]이 0이면</color></mark></b></u>, 아래 효과 적용\n- N사 2등급 직원과 자신을 소멸 시킴\n- 임경업을 복귀시킴\n- 맵을 변경함</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=501401].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [PhotoTransitionChoiCamera]
   znaczenie tagów: [PhotoTransitionChoiCamera] = 기억 전환 / Memory Transition
   EN: This unit cannot be killed, and does not take any damage from sources other than Skill damage from Skills attacking this unit as the main target\n\nThis unit's Speed is fixed to 1\n\nTurn Start after entering the Encounter: Gain 3 [PhotoTransitionChoiCamera]\n\n<color=#ff6000><mark color=#ff000040><b><u>If this unit's HP reaches 1, or if [PhotoTransitionChoiCamera] reaches 0 Stack at Turn Start</color></mark></b></u>, activate the following:\n- Remove self and N Corp. Class 2 Staff from the Encounter\n- Return Im Gyeong-eop to the Encounter\n- Move the battle to a different location
   PL: Ta jednostka nie ginie, działają na nią tylko obrażenia umiejętności, które mają ją za główny cel, a innych obrażeń nie otrzymuje \n\nSzybkość stała: 1\n\nPo pojawieniu się na etapie, na początku tury zyskuje: [PhotoTransitionChoiCamera] 3\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy własne HP spadnie do 1 lub na początku tury [PhotoTransitionChoiCamera] wynosi 0</color></mark></b></u>, działają poniższe efekty\n- Pracownik 2. klasy N Corp. i ta jednostka znikają\n- Im Gyeong-eop wraca\n- Mapa się zmienia</color></mark></b></u>
103. [Tożsamości i pasywki (wspólne / dodatkowe) [501201] — nazwa] 본국검술[살] - 대환도
   źródło: Passives-BossRaid.json :: dataList[id=501201].name
   limit: do 70 znaków
   EN: Swordplay of the Homeland [Sal] - Great Hwando
   PL: Ojczysta szermierka [Sal] - Wielka szabla
104. [Tożsamości i pasywki (wspólne / dodatkowe) [501201] — opis] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>3턴 마다 자신의 본국태세를 변경함</color></mark></b></u>\n\n턴 종료시 보호막을 보유한 상태면, 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음\n\n임경업이 아래 조건을 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시
   źródło: Passives-BossRaid.json :: dataList[id=501201].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [Breath]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Breath] = 호흡 / Poise
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Assume a different Battleform of the Homeland every 3 turns</color></mark></b></u>\n\nTurn End: If this unit has Shield, gain 5 [Breath] and +2 [Breath] Count next turn\n\nWhen Im Gyeong-eop meets the following conditions, she uses a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- In the turn after the turn in which this unit spent in Stagger\n- When in Low Morale or Panic
   PL: Na początku etapu zyskuje: [ChoiSwordsmanship] 5\n\n<color=#ff6000><mark color=#ff000040><b><u>Co 3 tury zmienia swoją ojczystą postawę</color></mark></b></u>\n\nJeśli na koniec tury ma Tarczę, zyskuje na następną turę: [Breath] 5, [Breath] (licznik +2)\n\nIm Gyeong-eop używa wzorca z ‘Ojczysty łuk [Sal] - Wypuszczenie strzały’, gdy spełni się któryś z warunków\n- Przegrane wszystkie starcia przez 2 kolejne tury (ataki jednostronne się nie liczą) \n- Tura po przełamaniu\n- Niskie morale lub panika
105. [Tożsamości i pasywki (wspólne / dodatkowe) [501201] — tekst klimatyczny] S사에서 전승되는 본국검 또한 살·피·뼈, 세 갈래로 나뉜다.\n그중에는 산군과 같은 거대한 존재를 베어내기 위한 검술도 전해진다.\n그러한 검술을 온전히 펼치기 위해서는, 그에 걸맞은 거대한 환도가 필요하다.
   źródło: Passives-BossRaid.json :: dataList[id=501201].flavor
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sword of the Homeland, S Corp.'s traditional art of swordsmanship, is also divided into three branches: Sal, Pi, and Ppyeo.\nWithin their teachings exist techniques to hew and cleave through creatures of colossal stature such as Sanguns.\nTo perform them in full, a swordsman must wield a great hwando capable of bearing the strain of the techniques.
   PL: Ojczysty miecz przekazywany w S Corp. także dzieli się na trzy odnogi: Ciało, Krew i Kość.\nIstnieje wśród nich sztuka miecza służąca do cięcia istot tak olbrzymich jak władca gór.\nBy rozwinąć ją w pełni, potrzeba równie olbrzymiej szabli.
106. [Tożsamości i pasywki (wspólne / dodatkowe) [501202] — nazwa] 두정갑[살] - 철벽
   źródło: Passives-BossRaid.json :: dataList[id=501202].name
   limit: do 60 znaków
   EN: Dujeong Brigandine [Sal] - Iron Bulwark
   PL: Brygantyna dujeong [Sal] - Żelazny mur
107. [Tożsamości i pasywki (wspólne / dodatkowe) [501202] — opis] [Laceration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n스테이지 첫 등장 시 [ChoiSwordsmanshipShield] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanshipShield]이 소멸되었으면 다음 턴 흐트러짐 상태가 됨\n위 효과로 흐트러진 턴 종료 시 페이즈 변경</color></mark></b></u>\n- 1페이즈 중에는 체력이 <color=#ff6000><mark color=#ff000040><b><u>70% 미만</color></mark></b></u>으로 감소하지 않음\n- 체력이 70% 미만이면, 턴을 <color=#ff6000><mark color=#ff000040><b><u>즉시 종료</color></mark></b></u>하고 페이즈 변경\n- 페이즈 변경된 턴 시작시, 정신력 45까지 회복
   źródło: Passives-BossRaid.json :: dataList[id=501202].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [Burst], [Sinking], [PanicChangeLock], [ChoiSwordsmanshipShield]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChoiSwordsmanshipShield] = 두정갑[살] / Dujeong Brigandine [Sal]
   EN: Take -30% damage from [Laceration], [Burst], and [Sinking] (rounded down)\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nUpon entering the Encounter for the first time, gain 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>When [ChoiSwordsmanshipShield] expires, become Staggered next turn\nAt the end of the turn this unit was Staggered, enter a new phase</color></mark></b></u>\n- Phase 1: This unit's HP cannot drop <color=#ff6000><mark color=#ff000040><b><u>below 70%</color></mark></b></u>\n- At less than 70% HP, end the turn <color=#ff6000><mark color=#ff000040><b><u>immediately</color></mark></b></u> and enter a new phase\n- At the start of the turn the phase changed, heal up to 45 SP
   PL: Obrażenia otrzymywane od efektów [Laceration], [Burst], [Sinking] -30% (z zaokrągleniem w dół)\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45\n\nPrzy pierwszym pojawieniu się na etapie zyskuje: [ChoiSwordsmanshipShield] 5\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanshipShield] zniknie, w następnej turze następuje przełamanie\nNa koniec tury z przełamaniem od powyższego efektu zmienia się faza</color></mark></b></u>\n- W 1. fazie HP nie spada <color=#ff6000><mark color=#ff000040><b><u>poniżej 70%</color></mark></b></u>\n- Jeśli HP wynosi poniżej 70%, tura <color=#ff6000><mark color=#ff000040><b><u>kończy się natychmiast</color></mark></b></u> i zmienia się faza\n- Na początku tury po zmianie fazy odzyskuje Poczytalność do 45 pkt
108. [Tożsamości i pasywki (wspólne / dodatkowe) [501202] — tekst klimatyczny] 동부의 기승갑은 ‘장착’한다기보다 ‘탑승’하는 개념에 가까운 무구이며, S사의 두정갑 또한 그러한 기승갑의 일종이다.\nR사의 파워드 아머 슈트나 서부 기사들의 풀 플레이트 아머와 같이 두정갑은 사용자의 공방 능력을 비약적으로 끌어올린다.\n다만, 이처럼 뛰어난 성능을 지닌 갑주는 쉽게 보급되지 않는다. 또한 저마다 조작법이 다르고, 작동에는 별도의 연료가 필요하다는 제약 또한 따른다.\n그럼에도 확실한 것은 파워드 아머 슈트와 풀 플레이트 아머, 그리고 여타 기승갑들이 그러했듯, 두정갑이 제공하는 확장된 사거리와 강화된 출력에 탑승자가 익숙해지는 순간, 전장에서의 살상력이 비약적으로 상승한다는 점이다.
   źródło: Passives-BossRaid.json :: dataList[id=501202].flavor
   limit: do 1030 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Eastern Warstride Armors are not so much "equipped" as they are "piloted." S Corp.'s Dujeong Brigandine is one example of such armor.\nMuch like R Corp.'s Powered Armor Suit and the Full Plate Armor used by the Knights of the West, the Dujeong Brigandine greatly augments the user's offensive and defensive combat capabilities.\nYet these advantages do not mean that armors of such potency are readily supplied for combat personnel. Each unit has its own unique controls and comes with the limitation of requiring separate fuels.\nWhat remains certain, however, is that, as with all the aforementioned armors, once a rider has familiarized himself with the Dujeong Brigandine's extended reach and heightened power output, he becomes a machine of war that strides across battlefields with the promise of slaughter.
   PL: Zbroja wierzchowa ze Wschodu to oręż, którego się nie tyle ‘zakłada’, ile ‘dosiada’, a brygantyna dujeong z S Corp. to jedna z takich zbroi.\nJak pancerz wspomagany z R Corp. czy pełna zbroja płytowa rycerzy Zachodu, brygantyna dujeong niebywale podnosi bojowe możliwości użytkownika.\nZbroje o tak znakomitych parametrach nie trafiają jednak łatwo do powszechnego użytku. Każdą obsługuje się inaczej, a na dodatek do działania potrzebują osobnego paliwa.\nJedno jest wszakże pewne: tak jak z pancerzem wspomaganym, pełną zbroją płytową i innymi zbrojami wierzchowymi, gdy tylko jeździec przywyknie do większego zasięgu i wzmocnionej mocy, jakie daje brygantyna dujeong, jego zabójczość na polu walki rośnie niebotycznie.
109. [Tożsamości i pasywki (wspólne / dodatkowe) [501203] — nazwa] 단련하는 무예
   źródło: Passives-BossRaid.json :: dataList[id=501203].name
   limit: do 40 znaków
   EN: Martial Arts of Perseverance
   PL: Szlifowanie Sztuk Walki
110. [Tożsamości i pasywki (wspólne / dodatkowe) [501203] — opis] 합 승리시 [Breath] 횟수 2 증가 (턴당 2회)\n\n자신의 스킬이 적중한 대상의 [Laceration] 위력이 5 미만이면, 공격 종료시 대상에게 [Laceration] 1 부여, [Laceration] 횟수 2 증가 (스킬당 1회, 턴당 2회, 메인 타겟 우선 적용)
   źródło: Passives-BossRaid.json :: dataList[id=501203].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Laceration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: On Clash Win, gain +2 [Breath] Count (2 times per turn)\n\nIf the target this unit's Skill hit has less than 5 [Laceration] Potency, inflict 1 [Laceration] and +2 [Laceration] Count at Attack End (once per Skill, 2 times per turn, prioritize the main target)
   PL: Po wygranym starciu [Breath]: licznik +2 (2 razy na turę)\n\nJeśli [Laceration] celu trafionego umiejętnością tej jednostki wynosi poniżej 5, po ataku nakłada na cel: [Laceration] 1, [Laceration] (licznik +2) (1 raz na umiejętność, 2 razy na turę, najpierw główny cel)
111. [Tożsamości i pasywki (wspólne / dodatkowe) [501203] — tekst klimatyczny] ‘누군가는 재능이 없어 노력한다. 다른 누군가는 재능이 있으면서도 노력하지 않는다.’\n‘결국 제일검의 이름을 받는 것은 재능을 타고난 자라고, 모두가 말했다.’\n‘하지만 상관없다. 언젠가 이 검이 구름과 맞닿을 때까지, 나는 그저 단련할 뿐.’
   źródło: Passives-BossRaid.json :: dataList[id=501203].flavor
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'There are those who persevere in training for lack of talent. Then there are those blessed with talent, only to let it rust.'\n'All men say that the title of Apex Blade can only be seized by the gifted.'\n'It matters not. Until the day comes for this blade of mine to rise high enough to meet the clouds, I shall persevere in honing my prowess.'
   PL: ‘Ktoś się trudzi, bo brak mu talentu. Ktoś inny talent ma, a się nie trudzi.’\n‘I wszyscy mówili, że imię pierwszego miecza i tak przypadnie temu, kto urodził się z talentem.’\n‘Ale to nic. Aż ten miecz któregoś dnia sięgnie chmur, będę go po prostu hartować.’
112. [Tożsamości i pasywki (wspólne / dodatkowe) [501204] — nazwa] 지끈거리는 기억
   źródło: Passives-BossRaid.json :: dataList[id=501204].name
   limit: do 40 znaków
   EN: Headsplitting Memory
   PL: Rozsadzające Głowę Wspomnienie
113. [Tożsamości i pasywki (wspólne / dodatkowe) [501204] — opis] 합 패배 시 [RegretSCorp] 1 얻음 (턴당 1회)
   źródło: Passives-BossRaid.json :: dataList[id=501204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RegretSCorp]
   znaczenie tagów: [RegretSCorp] = 지끈거리는 기억 / Headsplitting Memory
   EN: On Clash Lose, gain 1 [RegretSCorp] (once per turn)
   PL: Po przegranym starciu zyskuje: [RegretSCorp] 1 (1 raz na turę)
114. [Tożsamości i pasywki (wspólne / dodatkowe) [501205] — nazwa] 현상된 기억
   źródło: Passives-BossRaid.json :: dataList[id=501205].name
   limit: do 40 znaków
   EN: Developed Memories
   PL: Wywołane Wspomnienia
115. [Tożsamości i pasywki (wspólne / dodatkowe) [501205] — opis] 스테이지 등장시, [PhotoTransitionChoi] 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 [PhotoTransitionChoi]이 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n\n복귀 시 퇴각한 턴 만큼 본국태세에 따라 [ChoiSwordsmanship]을 얻거나 잃음\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n[ChoiSwordsmanshipShield]이 소멸되었으면, [PhotoTransitionChoi]를 소멸시킴
   źródło: Passives-BossRaid.json :: dataList[id=501205].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [PhotoTransitionChoi], [ChoiSwordsmanship], [ChoiSwordsmanshipOne], [ChoiSwordsmanshipMany], [ChoiSwordsmanshipShield]
   znaczenie tagów: [PhotoTransitionChoi] = 기억 전환 / Memory Transition; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt; [ChoiSwordsmanshipShield] = 두정갑[살] / Dujeong Brigandine [Sal]
   EN: Upon entering the Encounter, gain 3 [PhotoTransitionChoi]\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 [PhotoTransitionChoi] Stack, Retreat and transition into a different location</color></mark></b></u>\n\nWhen Returning to the field, based on current Battleform of the Homeland, gain or lose [ChoiSwordsmanship]\n- When in [ChoiSwordsmanshipOne]: Gain Stack\n- When in [ChoiSwordsmanshipMany]: Lose Stack\n\nIf [ChoiSwordsmanshipShield] expires, [PhotoTransitionChoi] expires
   PL: Po pojawieniu się na etapie zyskuje: [PhotoTransitionChoi] 3\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury [PhotoTransitionChoi] wynosi 0, wycofuje się, a mapa się zmienia</color></mark></b></u>\n\nPo powrocie zyskuje lub traci [ChoiSwordsmanship] zależnie od liczby tur nieobecności i ojczystej postawy\n- [ChoiSwordsmanshipOne]: zyskuje\n- [ChoiSwordsmanshipMany]: traci\n\nJeśli [ChoiSwordsmanshipShield] zniknie, znika też: [PhotoTransitionChoi]
116. [Tożsamości i pasywki (wspólne / dodatkowe) [501206] — nazwa] 사영전투
   źródło: Passives-BossRaid.json :: dataList[id=501206].name
   limit: do 40 znaków
   EN: Reflectrial
   PL: Bój Odbić
117. [Tożsamości i pasywki (wspólne / dodatkowe) [501206] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Laceration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n\n[Combustion], [Vibration]은 위력이 <color=#ff6000><mark color=#ff000040><b><u>최대 50까지 누적되고 횟수는 최대 30까지</color></mark></b></u> 누적됨
   źródło: Passives-BossRaid.json :: dataList[id=501206].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [Burst], [Sinking], [Combustion], [Vibration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Laceration], [Burst], and [Sinking]: 30\nMax Count cap for [Laceration], [Burst], and [Sinking]: 10\n\n<color=#ff6000><mark color=#ff000040><b><u>Max Potency cap for [Combustion] and [Vibration]: 50\nMax Count cap for [Combustion] and [Vibration]: 30</color></mark></b></u>
   PL: Gdy liczba starć z tym samym celem osiągnie co najmniej 10, siła starcia losowo rośnie lub maleje o (liczba starć/10) (z zaokrągleniem w dół)\n\n[Laceration], [Burst], [Sinking]: moc kumuluje się do 30, a licznik do 10\n\n[Combustion], [Vibration]: moc kumuluje się <color=#ff6000><mark color=#ff000040><b><u>do 50, a licznik do 30</color></mark></b></u>
118. [Tożsamości i pasywki (wspólne / dodatkowe) [501207] — nazwa] 어긋난 기억
   źródło: Passives-BossRaid.json :: dataList[id=501207].name
   limit: do 40 znaków
   EN: Mismatched Memories
   PL: Rozbieżne Wspomnienia
119. [Tożsamości i pasywki (wspólne / dodatkowe) [501207] — opis] 턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면,\n(5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면,\n초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives-BossRaid.json :: dataList[id=501207].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanshipOne], [ChoiSwordsmanship], [Vulnerable], [ChoiSwordsmanshipMany]
   znaczenie tagów: [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Vulnerable] = 취약 / Fragile; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt
   EN: Turn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Na początku tury działają poniższe efekty\n- Jeśli to [ChoiSwordsmanshipOne] i wartość [ChoiSwordsmanship] jest mniejsza niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości (5 - wartość [ChoiSwordsmanship])\n- Jeśli to [ChoiSwordsmanshipMany] i wartość [ChoiSwordsmanship] jest większa niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości nadwyżki
120. [Tożsamości i pasywki (wspólne / dodatkowe) [501301] — nazwa] 본국검술[살] - 살과 살 가르기
   źródło: Passives-BossRaid.json :: dataList[id=501301].name
   limit: do 80 znaków
   EN: Swordplay of the Homeland [Sal] - Rend Flesh from Flesh
   PL: Ojczysta szermierka [Sal] - Oddzielić ciało od ciała
121. [Tożsamości i pasywki (wspólne / dodatkowe) [501301] — opis] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n3턴 마다 자신의 본국태세를 변경함\n\n참격 속성 스킬이 적중했으면, [Breath] 위력 1 얻음 (스킬당 1회)\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시\n\n턴 시작시 자신의 [ChoiSwordsmanship] 수치가 최솟값이거나 최댓값일 때 강력한 스킬을 사용함\n전 턴에 ‘본국궁 - 살 날리기’를 사용했으면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함\n자신의 체력이 60% 이하면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives-BossRaid.json :: dataList[id=501301].desc
   limit: do 940 znaków
   tokeny: zachowaj dokładnie: \n, [ChoiSwordsmanship], [Breath]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Breath] = 호흡 / Poise
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\nAssume a different Battleform of the Homeland every 3 turns\n\nOn Hit using a Slash Skill, gain 1 [Breath] Potency (once per Skill)\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- Turn after Stagger\n- When in Low Morale or Panic\n\nTurn Start: At Min or Max [ChoiSwordsmanship] Stacks, use a powerful Skill\nIf this unit used the "Bow of the Homeland - Arrowloose" Skill in the last turn, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self\nAt 60% or lower HP, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self
   PL: Na początku etapu zyskuje: [ChoiSwordsmanship] 5\n\nCo 3 tury zmienia swoją ojczystą postawę\n\nJeśli trafi umiejętność typu Cięcie, zyskuje: [Breath] 1 (1 raz na umiejętność)\n\nUżywa wzorca z ‘Ojczysty łuk [Sal] - Wypuszczenie strzały’, gdy spełni się któryś z warunków\n- Przegrane wszystkie starcia przez 2 kolejne tury (ataki jednostronne się nie liczą) \n- Tura po przełamaniu\n- Niskie morale lub panika\n\nJeśli na początku tury wartość [ChoiSwordsmanship] na sobie jest minimalna lub maksymalna, używa potężnej umiejętności\nJeśli w poprzedniej turze padło ‘Ojczysty łuk [Sal] - Wypuszczenie strzały’, używa potężnej umiejętności niezależnie od wartości [ChoiSwordsmanship]\nJeśli własne HP wynosi 60% lub mniej, używa potężnej umiejętności niezależnie od wartości [ChoiSwordsmanship] (1 raz na walkę)
122. [Tożsamości i pasywki (wspólne / dodatkowe) [501301] — tekst klimatyczny] 살 당파에서 사용하는 본국검은 죽이는 것에 그 본질을 두지 않는다.\n피가 흐르고 뼈가 드러나도록, 베고 또 베어 대적자의 살점을 떨구는 것. 그것이 '살'의 본국검이다.
   źródło: Passives-BossRaid.json :: dataList[id=501301].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sword of the Homeland passed down in the Sal Court Circle is not, at its heart, an art of killing.\nTo cut and cut again until blood runs dry and the bone is laid bare—that is the essence of this art that strips the opponent's flesh into ribbons.\nThat is the Sword of the Homeland practiced by "Sal."
   PL: Ojczysty miecz, którym włada stronnictwo Ciała, nie upatruje swej istoty w zabijaniu.\nCiąć i ciąć, aż popłynie krew i błyśnie kość, aż z przeciwnika zaczną odpadać strzępy ciała. Oto ojczysty miecz ‘Ciała’.
123. [Tożsamości i pasywki (wspólne / dodatkowe) [501304] — nazwa] 본국검술[살] - 태세 변경
   źródło: Passives-BossRaid.json :: dataList[id=501304].name
   limit: do 70 znaków
   EN: Swordplay of the Homeland [Sal] - Shift Battleform
   PL: Ojczysta szermierka [Sal] - Zmiana postawy
124. [Tożsamości i pasywki (wspólne / dodatkowe) [501304] — opis] <color=#ff6000><mark color=#ff000040><b><u>턴 시작시 자신의 본국태세에 따라 [ChoiSwordsmanship] 2를 얻거나 잃음 (1턴은 발동하지 않음)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n질투 속성 스킬을 장착한 턴에는 [ChoiSwordsmanship] 수치 조정 효과에 영향을 받지 않고 <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [ChoiSwordsmanship]을 5로 초기화함</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=501304].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [ChoiSwordsmanshipOne], [ChoiSwordsmanshipMany]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt
   EN: <color=#ff6000><mark color=#ff000040><b><u>Turn Start: Gain or lose 2 [ChoiSwordsmanship] Stack based on Battleform of the Homeland on self (does not activate in the first turn of the Encounter)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: Gain Stack\n- [ChoiSwordsmanshipMany]: Lose Stack\n\nIn the turn where this unit equipped Envy Skills, this unit will not be affected by [ChoiSwordsmanship] Stack adjustment effects, and will <color=#ff6000><mark color=#ff000040><b><u>reset [ChoiSwordsmanship] Stack to 5 next turn</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Na początku tury zależnie od ojczystej postawy zyskuje lub traci [ChoiSwordsmanship] 2 (nie działa w 1. turze)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: zyskuje\n- [ChoiSwordsmanshipMany]: traci\n\nW turze z wyposażoną umiejętnością typu Zazdrość zmiany wartości [ChoiSwordsmanship] nie działają, a <color=#ff6000><mark color=#ff000040><b><u>w następnej turze [ChoiSwordsmanship] wraca do 5</color></mark></b></u>
125. [Tożsamości i pasywki (wspólne / dodatkowe) [501305] — nazwa] 두정갑[살] - 태산
   źródło: Passives-BossRaid.json :: dataList[id=501305].name
   limit: do 60 znaków
   EN: Dujeong Brigandine [Sal] - Great Mountain
   PL: Brygantyna dujeong [Sal] - Wielka góra
126. [Tożsamości i pasywki (wspólne / dodatkowe) [501305] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림[TabExplain], [VibrationExplosion]로 인한 흐트러짐 손상은 제외)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면, (5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면, 초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives-BossRaid.json :: dataList[id=501305].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [TabExplain], [VibrationExplosion], [PanicChangeLock], [ChoiSwordsmanshipOne], [ChoiSwordsmanship], [Vulnerable], [ChoiSwordsmanshipMany]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt …
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (rounded down, excluding Stagger Threshold raised by [VibrationExplosion])\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nTurn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30% (z zaokrągleniem w dół[TabExplain], bez obrażeń przełamania od [VibrationExplosion])\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45\n\nNa początku tury działają poniższe efekty\n- Jeśli to [ChoiSwordsmanshipOne] i wartość [ChoiSwordsmanship] jest mniejsza niż 5, zyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości (5 - wartość [ChoiSwordsmanship])\n- Jeśli to [ChoiSwordsmanshipMany] i wartość [ChoiSwordsmanship] jest większa niż 5, zyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości nadwyżki
127. [Tożsamości i pasywki (wspólne / dodatkowe) [501305] — tekst klimatyczny] S사의 기본적인 두정갑을 기반으로, 살·피·뼈, 세 당파는 저마다의 사상에 맞춘 두정갑을 만들어냈다.\n옛이야기에 따르면 ‘살’은 언제나 살생의 첫 시작을 열어왔다. 그들은 누구보다 앞서 적의 살을 가른다.\n‘피’는 살이 갈라질 때마다 흘러나오는 피를 받아 내고, 그 피를 이용해 전투의 지속성을 보완한다.\n‘뼈’는 살생의 마무리를 맡는다. 마디와 마디를 끊어 무릎을 꿇리고, 끝내 적의 목뼈를 베어 삶을 끝낸다.
   źródło: Passives-BossRaid.json :: dataList[id=501305].flavor
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The three Court Circles of Sal, Pi, and Ppyeo each remade the standard Dujeong Brigandine of S Corp. into forms suited to their own doctrines.\nThe olden tales say that the "Sal" has ever been the first to spearhead a slaughter, eager to cleave the enemy's flesh before any other.\nThe "Pi" harvests the blood that spills forth from each opened flesh wound and turns it into endurance on the battlefield.\nThe "Ppyeo" takes the close of a slaughter. They part one joint from the other, bringing the enemy to their knees. Then, a blade through the neckbone finishes the collective act of killing.
   PL: Na podstawie zwykłej brygantyny dujeong z S Corp. trzy stronnictwa: Ciała, Krwi i Kości, stworzyły brygantyny odpowiadające ich własnym ideom.\nWedle dawnych opowieści ‘Ciało’ zawsze dawało początek zabijaniu. Oni pierwsi rozcinają ciało wroga.\n‘Krew’ zbiera krew płynącą z każdego rozcięcia i dzięki niej podtrzymuje walkę.\n‘Kość’ dopełnia dzieła. Przecina staw za stawem, rzuca na kolana, aż wreszcie przecina wrogowi kark i kończy życie.
128. [Tożsamości i pasywki (wspólne / dodatkowe) [501501] — nazwa] 흩어지는 기억
   źródło: Passives-BossRaid.json :: dataList[id=501501].name
   limit: do 40 znaków
   EN: Scattering Memories
   PL: Rozwiewające się Wspomnienia
129. [Tożsamości i pasywki (wspólne / dodatkowe) [501501] — opis] 사망 시, 가장 적은 수량의 E.G.O 자원 +1
   źródło: Passives-BossRaid.json :: dataList[id=501501].desc
   limit: do 120 znaków
   EN: On death, give +1 E.G.O resource of the least-owned Affinity
   PL: Po śmierci: +1 do najmniej licznych zasobów E.G.O
130. [Tożsamości i pasywki (wspólne / dodatkowe) [501501] — podsumowanie] 사망 시, E.G.O 자원 획득
   źródło: Passives-BossRaid.json :: dataList[id=501501].summary
   limit: do 120 znaków
   EN: Give E.G.O resource on death
   PL: Po śmierci: zdobywa zasoby E.G.O
131. [Tożsamości i pasywki (wspólne / dodatkowe) [501911] — nazwa] 사영전투
   źródło: Passives-BossRaid.json :: dataList[id=501911].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Tożsamości i pasywki (wspólne / dodatkowe) [501911] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면,\n합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (최대 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고\n횟수는 최대 10까지 누적됨\n\n첫 번째 편성으로 입장할 때 스테이지 시작 시,\n- 자신과 전장에 있는 모든 수감자의 정신력을 30으로 변경\n(빼기 코인 인격이면, -30으로 적용)\n- 모든 속성 E.G.O 자원 +3\n\n패시브 천퇴성 효과 발동 시,\n턴이 종료되고 다음 턴에 2페이즈로 변경됨\n- 보유 효과가 페이즈 전환으로 인해 초기화되지 않음\n\n두 번째, 세 번째 편성으로 입장할 때 스테이지 시작 시,\n현재 체력 비율에 따라 아래의 패시브가 순서대로 이미 발동했던 것으로 취급함\n- 85% 초과 : <noparse>호표탄</noparse> 장전\n- 85% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡\n- 66% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성\n- 50% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성, 소지 천퇴성 뇌횡
   źródło: Passives-BossRaid.json :: dataList[id=501911].desc
   limit: do 1340 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [TabExplain]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (max 10)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for the above effects: 10\n\nTeam 1 Encounter Start:\n- This unit and all Sinners on the field: Change SP to 30 (for Minus Coin Identities, -30)\n- Gain +3 E.G.O Resource for all Affinities\n\nUpon activating the Passive effects of "Tiantui Star",\nEnd the turn and enter Phase 2 next turn\n- Entering the new phase does not reset effects on this unit\n\nTeam 2 & 3 Encounter Start:\nBased on this unit's current HP percentage, the Passive effects below are considered to have activated in the order listed\n- More than 85% HP: Tigermark Round[TabExplain] Reload[TabExplain]\n- 85% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng\n- 66% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star\n- 50% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star; Lei Heng, The Pinky's Tiantui Star
   PL: Gdy liczba starć z tym samym celem osiągnie co najmniej 10,\nsiła starcia losowo rośnie lub maleje o (liczba starć/10) (maks. 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]: moc kumuluje się do 30,\na licznik do 10\n\nPrzy wejściu jako pierwsza pozycja składu, na początku etapu\n- Poczytalność tej jednostki i wszystkich Grzeszników na polu walki zmienia się na 30\n(u Tożsamości z monetami ujemnymi na -30)\n- Zasoby E.G.O wszystkich typów +3\n\nGdy aktywuje się efekt pasywki ‘Gwiazda Odwrotu Niebios’,\ntura się kończy, a w następnej rozpoczyna się 2. faza\n- Posiadane efekty nie resetują się przy zmianie fazy\n\nPrzy wejściu jako druga lub trzecia pozycja składu, na początku etapu\nzależnie od obecnego odsetka HP poniższe pasywki uznaje się za już kolejno aktywowane\n- powyżej 85%: <noparse>Ładowanie tygrysiego pocisku</noparse>\n- 85% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng\n- 66% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng, Gwiazda Odwrotu Niebios\n- 50% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng, Gwiazda Odwrotu Niebios, Lei Heng, Gwiazda Odwrotu Niebios Małego Palca
133. [Tożsamości i pasywki (wspólne / dodatkowe) [501901] — nazwa] 엄지 간부 카포 IIII
   źródło: Passives-BossRaid.json :: dataList[id=501901].name
   limit: do 50 znaków
   EN: The Thumb's Officer, Capo IIII
   PL: Oficer Kciuka, Capo IIII
134. [Tożsamości i pasywki (wspólne / dodatkowe) [501901] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30%\n\n[BulletPropellant]을 소모하는 코인을 굴릴 때, [BulletPropellant]이 없는 경우에도 공격을 취소하지 않는 대신 해당 코인의 적중 시 [Combustion] 부여, [Combustion] 횟수 증가 효과가 발동하지 않음\n\n합 진행 시, (1 + 합을 진행한 횟수/3)만큼 대상의 [Vibration] 횟수 증가\n(최대 3, 하나의 대상에게 턴당 최대 3회 적용)
   źródło: Passives-BossRaid.json :: dataList[id=501901].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [BulletPropellant]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n\nWhen flipping a Coin that consumes [BulletPropellant]: While not having [BulletPropellant] does not cancel this unit's attacks, the Coin's "inflict [Combustion]" and "inflict [Combustion] Count" effects do not activate\n\nIn a Clash, inflict +(1 + (# of Clashes / 3)) [Vibration] Count\n(max 3; 3 times per turn against the same target)
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30%\n\nPrzy rzucie monetą zużywającą [BulletPropellant] brak efektu [BulletPropellant] nie przerywa ataku, ale przy trafieniu tą monetą nie działa nakładanie [Combustion] ani zwiększanie [Combustion] (licznik)\n\nW starciu [Vibration] celu: licznik +(1 + liczba starć/3)\n(maks. 3, na ten sam cel najwyżej 3 razy na turę)
135. [Tożsamości i pasywki (wspólne / dodatkowe) [501902] — nazwa] 동부십검
   źródło: Passives-BossRaid.json :: dataList[id=501902].name
   limit: do 40 znaków
   EN: Ten Blades of the East
   PL: Dziesięć Ostrzy Wschodu
136. [Tożsamości i pasywki (wspólne / dodatkowe) [501902] — opis] 스테이지 시작 시와 패턴이 변경되는 턴 시작 시,\n- [Bothersome] 1 얻음\n- 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=501902].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Bothersome], [PanicChangeLock]
   znaczenie tagów: [Bothersome] = 절참 [切斬] / Severing Slash [切斬]; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: At Encounter Start, and at Turn Start upon gaining a new pattern:\n- Gain 1 [Bothersome]\n- Heal 5 SP for every 10% missing HP on self (max 40)\n\nGain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 45
   PL: Na początku etapu i na początku tury, w której zmienia się wzorzec,\n- zyskuje: [Bothersome] 1\n- za każde 10% utraconego HP odzyskuje 5 pkt Poczytalności (maks. 40)\n\nDziała efekt [PanicChangeLock],\na jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45
137. [Tożsamości i pasywki (wspólne / dodatkowe) [501903] — nazwa] 사냥감 선정
   źródło: Passives-BossRaid.json :: dataList[id=501903].name
   limit: do 40 znaków
   EN: Chosen Prey
   PL: Wybór Zwierzyny
138. [Tożsamości i pasywki (wspólne / dodatkowe) [501903] — opis] 턴 시작 시, 이전 턴에 <color=#ff6000><mark=#ff000040><b><u>자신에게 가장 많은 피해를 입힌 수감자에게 [Prey_leiheng] 1 부여</u></b></mark></color>\n\n뇌횡이 [Prey_leiheng]을 보유한 수감자를 공격하여 공격 종료 시 대상이\n- 흐트러진 경우, 모든 수감자들이 정신력 10 감소하고 이번 턴과 다음 턴에 [ParryingResultDown] 1 얻음 (턴당 1회)\n- 사망한 경우, 위의 효과가 1회 추가로 발동
   źródło: Passives-BossRaid.json :: dataList[id=501903].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Prey_leiheng], [ParryingResultDown]
   znaczenie tagów: [Prey_leiheng] = 사냥감 / Prey; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Prey_leiheng] against the Sinner that dealt the most damage to this unit</u></b></mark></color> last turn\n\nAfter Lei Heng attacks the Sinner that has [Prey_leiheng]:\n- If target is Staggered, all Sinners lose 10 SP and gain 1 [ParryingResultDown] for this turn and next turn (once per turn)\n- If target is defeated, activate the above effect once more
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>nakłada na Grzesznika, który w poprzedniej turze zadał tej jednostce najwięcej obrażeń: [Prey_leiheng] 1</u></b></mark></color>\n\nGdy Lei Heng atakuje Grzesznika z efektem [Prey_leiheng] i po ataku cel\n- zostaje przełamany: wszyscy Grzesznicy tracą 10 pkt Poczytalności i zyskują w tej i następnej turze: [ParryingResultDown] 1 (1 raz na turę)\n- ginie: powyższy efekt aktywuje się jeszcze 1 raz
139. [Tożsamości i pasywki (wspólne / dodatkowe) [501904] — nazwa] 천퇴성도 [天退星刀]
   źródło: Passives-BossRaid.json :: dataList[id=501904].name
   limit: do 40 znaków
   EN: Tiantui Star's Blade [天退星刀]
   PL: Ostrze Gwiazdy Odwrotu Niebios
140. [Tożsamości i pasywki (wspólne / dodatkowe) [501904] — opis] <color=#ff6000><mark=#ff000040><b><u>일방 공격 적중 시</u></b></mark></color> 피해량이 30%만큼 증가하고, 다음 턴에 [Vulnerable] 1 부여\n\n[BulletPropellant]을 소모하여 적중한 스킬 코인의 피해량이 20%만큼 증가하고, 다음 턴에 [DefenseDown] 2 부여\n\n<color=#ff6000><mark=#ff000040><b><u>대상이 수비 스킬을 장착한 경우에는 위의 효과가 적용되지 않음</u></b></mark></color>
   źródło: Passives-BossRaid.json :: dataList[id=501904].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable], [BulletPropellant], [DefenseDown]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [BulletPropellant] = 호표탄 / Tigermark Round; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: <color=#ff6000><mark=#ff000040><b><u>On Hit, Unopposed Attacks</u></b></mark></color> deal +30% damage and inflict 1 [Vulnerable] next turn\n\nSkill Coins that spent [BulletPropellant] deal +20% damage On Hit and inflict 2 [DefenseDown] next turn\n\n<color=#ff6000><mark=#ff000040><b><u>The above effects do not activate if the target equipped a Defense Skill</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Przy trafieniu atakiem jednostronnym</u></b></mark></color> obrażenia rosną o 30% i nakłada na następną turę: [Vulnerable] 1\n\nObrażenia trafiających monet umiejętności zużywających [BulletPropellant] rosną o 20% i nakłada na następną turę: [DefenseDown] 2\n\n<color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma wyposażoną umiejętność obronną, powyższe efekty nie działają</u></b></mark></color>
141. [Tożsamości i pasywki (wspólne / dodatkowe) [501912] — nazwa] 천퇴성도 오버히트
   źródło: Passives-BossRaid.json :: dataList[id=501912].name
   limit: do 50 znaków
   EN: Tiantui Star's Blade - Overheat
   PL: Ostrze Gwiazdy Odwrotu Niebios - Przegrzanie
142. [Tożsamości i pasywki (wspólne / dodatkowe) [501912] — opis] 강력한 공격('쾌도난마', '초절맹호살격난참')을 사용하였다면, 이번 전투 동안 강력한 공격을 사용한 횟수만큼 다음 턴에 [Complacency] 얻음 (최대 5)
   źródło: Passives-BossRaid.json :: dataList[id=501912].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [Complacency]
   znaczenie tagów: [Complacency] = 오버히트 / Overheat
   EN: If this unit used a powerful attack ("Tanglecleaver" or "Savage Tigerslayer's Perfected Flurry of Blades"), gain [Complacency] next turn equal to the number of times those skills were used (max 5)
   PL: Po użyciu potężnego ataku (‘Przecięcie Węzła Gordyjskiego’, ‘Doskonała Nawała Ostrzy Pogromcy Tygrysów’) zyskuje na następną turę: [Complacency] w wartości równej liczbie użyć potężnych ataków w tej walce (maks. 5)
143. [Tożsamości i pasywki (wspólne / dodatkowe) [501910] — nazwa] 삽시호 [揷翅虎]
   źródło: Passives-BossRaid.json :: dataList[id=501910].name
   limit: do 40 znaków
   EN: Chachihu [揷翅虎]
   PL: Chachihu
144. [Tożsamości i pasywki (wspólne / dodatkowe) [501910] — opis] 전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>자신의 속도에 비례</u></b></mark></color>하여,\n- 수치만큼 정신력을 회복. 정신력이 0 미만이면 회복 수치가 2배로 적용됨\n- (수치/3)만큼 [SlashDamageUp] 얻음 (최대 5)\n\n전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>자신이 [Binding]을 3 이상 보유하였다면 위의 효과가 발동하지 않고,</u></b></mark></color> 보유한 [Binding] 수치만큼 [DefenseDown] 얻음 (최대 9)
   źródło: Passives-BossRaid.json :: dataList[id=501910].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SlashDamageUp], [Binding], [DefenseDown]
   znaczenie tagów: [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Combat Start: <color=#ff6000><mark=#ff000040><b><u>Based on this unit's Speed value</u></b></mark></color>,\n- Heal SP equal to Speed value. At less than 0 SP, double the heal amount\n- Gain (Speed Value / 3) [SlashDamageUp] (max 5)\n\nCombat Start: <color=#ff6000><mark=#ff000040><b><u>If this unit has 3+ [Binding], the above effect does not activate;</u></b></mark></color> gain [DefenseDown] equal to [Binding] on self (max 9)
   PL: Na początku walki <color=#ff6000><mark=#ff000040><b><u>proporcjonalnie do własnej szybkości</u></b></mark></color>\n- odzyskuje Poczytalność o tę wartość. Jeśli Poczytalność jest poniżej 0, odzyskiwana wartość liczy się podwójnie\n- zyskuje: [SlashDamageUp] w wartości (wartość/3) (maks. 5)\n\nJeśli na początku walki <color=#ff6000><mark=#ff000040><b><u>[Binding] na sobie wynosi co najmniej 3, powyższy efekt się nie aktywuje,</u></b></mark></color> a zyskuje: [DefenseDown] w wartości efektu [Binding] (maks. 9)
145. [Tożsamości i pasywki (wspólne / dodatkowe) [501905] — nazwa] 호표탄 장전
   źródło: Passives-BossRaid.json :: dataList[id=501905].name
   limit: do 40 znaków
   EN: Tigermark Round Reload
   PL: Ładowanie Tygrysiego Pocisku
146. [Tożsamości i pasywki (wspólne / dodatkowe) [501905] — opis] 첫 번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501905].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: At the end of Turn 1, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec pierwszej tury ładuje: [BulletPropellant], a w następnej turze zmienia się wzorzec\n- Jeśli trwa przełamanie, zostaje przerwane
147. [Tożsamości i pasywki (wspólne / dodatkowe) [501906] — nazwa] 뇌횡 [雷橫]
   źródło: Passives-BossRaid.json :: dataList[id=501906].name
   limit: do 40 znaków
   EN: Lei Heng [雷橫]
   PL: Lei Heng
148. [Tożsamości i pasywki (wspólne / dodatkowe) [501906] — opis] 턴 종료 시점에 체력이 85% 이하가 되었거나 두 번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501906].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [BattleSense]
   znaczenie tagów: [BattleSense] = 저력 [底力] / Inner Strength [底力]
   EN: Turn End: At 85% or less HP, or at the end of Turn 2, gain a new pattern next turn\n- Use a powerful attack ("Tanglecleaver"), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: Gdy na koniec tury HP spadnie do 85% lub mniej albo na koniec drugiej tury, w następnej turze zmienia się wzorzec\n- Używa potężnego ataku (‘Przecięcie Węzła Gordyjskiego’) i powtarza go co 3. turę. W turze z tą umiejętnością minimalna i maksymalna szybkość +10\n- Na początku tej tury zyskuje: [BattleSense] 25\n- Jeśli trwa przełamanie, zostaje przerwane
149. [Tożsamości i pasywki (wspólne / dodatkowe) [501907] — nazwa] 천퇴성 [天退星]
   źródło: Passives-BossRaid.json :: dataList[id=501907].name
   limit: do 40 znaków
   EN: Tiantui Star [天退星]
   PL: Gwiazda Odwrotu Niebios
150. [Tożsamości i pasywki (wspólne / dodatkowe) [501907] — opis] 전투 진행 중 체력이 66% 이하가 되었으면, 다음 턴에 페이즈가 전환되고 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501907].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [Irritation], [BulletPropellantSpecial], [BulletPropellant]
   znaczenie tagów: [Irritation] = 천퇴성[天退星] / Tiantui Star [天退星]; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round; [BulletPropellant] = 호표탄 / Tigermark Round
   EN: If this unit's HP dropped to 66% or below during combat, enter a new phase next turn and gain a new pattern\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: Gdy w walce HP spadnie do 66% lub mniej, w następnej turze zmienia się faza i wzorzec\n- Na początku tej tury zyskuje: [Irritation] 1\n- Na początku tej tury zyskuje: [BulletPropellantSpecial] 18 i od razu ładuje\n· Po zużyciu całego efektu [BulletPropellantSpecial] przechodzi on w nowy efekt: [BulletPropellant], a w następnej turze przywołuje 2 jednostki ‘Surowy Soldato Kciuka’, by uzupełniły [BulletPropellantSpecial]\n- Jeśli trwa przełamanie, zostaje przerwane
151. [Tożsamości i pasywki (wspólne / dodatkowe) [501908] — nazwa] 소지 천퇴성 뇌횡
   źródło: Passives-BossRaid.json :: dataList[id=501908].name
   limit: do 50 znaków
   EN: Lei Heng, The Pinky's Tiantui Star
   PL: Lei Heng, Gwiazda Odwrotu Niebios Małego Palca
152. [Tożsamości i pasywki (wspólne / dodatkowe) [501908] — opis] 턴 종료 시점에 체력이 50% 이하가 되었으면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [HugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501908].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [BattleSense], [RestoredBattleSense], [Irritation], [HugeIrritation]
   znaczenie tagów: [BattleSense] = 저력 [底力] / Inner Strength [底力]; [RestoredBattleSense] = 극력 [極力] / Extreme Strength [極力]; [Irritation] = 천퇴성[天退星] / Tiantui Star [天退星]; [HugeIrritation] = 신(心) - 천퇴성[天退星] / Shin (心) - Tiantui Star [天退星]
   EN: Turn End: At 50% or lower HP, gain a new pattern next turn\n- Replace the powerful attack "Tanglecleaver" with "Savage Tigerslayer's Perfected Flurry of Blades"; Min & Max Speed +15 for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [HugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: Gdy na koniec tury HP spadnie do 50% lub mniej, w następnej turze zmienia się wzorzec\n- Potężny atak ‘Przecięcie Węzła Gordyjskiego’ zmienia się w ‘Doskonała Nawała Ostrzy Pogromcy Tygrysów’. W turze z tą umiejętnością minimalna i maksymalna szybkość +15\n- [BattleSense] przechodzi w nowy efekt: [RestoredBattleSense]\n- [Irritation] przechodzi w nowy efekt: [HugeIrritation]\n- Jeśli trwa przełamanie, zostaje przerwane
153. [Tożsamości i pasywki (wspólne / dodatkowe) [502001] — nazwa] 맹호표탄 지원
   źródło: Passives-BossRaid.json :: dataList[id=502001].name
   limit: do 40 znaków
   EN: Savage Tigermark Support
   PL: Wsparcie Dzikim Tygrysim Pociskiem
154. [Tożsamości i pasywki (wspólne / dodatkowe) [502001] — opis] 턴 시작 시, [Vulnerable] 3 얻음\n턴 종료 시, 뇌횡에게 [BulletPropellantSpecial]을 지원함.\n\n사망 시, 다음 턴에 뇌횡이 [Vulnerable] 1 얻음
   źródło: Passives-BossRaid.json :: dataList[id=502001].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable], [BulletPropellantSpecial]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round
   EN: Turn Start: Gain 3 [Vulnerable]\nTurn End: Supply [BulletPropellantSpecial] to Lei Heng\n\nIf this unit is killed, Lei Heng gains 1 [Vulnerable] next turn
   PL: Na początku tury zyskuje: [Vulnerable] 3\nNa koniec tury wspiera: [BulletPropellantSpecial] dla Lei Henga.\n\nPo śmierci Lei Heng zyskuje w następnej turze: [Vulnerable] 1

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-a1c9116
- plik gry: `Passives-a1c9116.json`

155. [Tożsamości i pasywki (wspólne / dodatkowe) [9018301] — nazwa] 맞춰진 합
   źródło: Passives-a1c9116.json :: dataList[id=9018301].name
   limit: do 40 znaków
   EN: Measured Clashes
   PL: Wyważone Starcia
156. [Tożsamości i pasywki (wspólne / dodatkowe) [9018301] — opis] 합 승리시, 다음 턴에 [Agility] 2 얻음 (턴 당 1회)
   źródło: Passives-a1c9116.json :: dataList[id=9018301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: On Clash Win, gain 2 [Agility] next turn (once per turn)
   PL: Po wygranym starciu zyskuje na następną turę: [Agility] 2 (1 raz na turę)
157. [Tożsamości i pasywki (wspólne / dodatkowe) [9019301] — nazwa] 억제된 움직임
   źródło: Passives-a1c9116.json :: dataList[id=9019301].name
   limit: do 40 znaków
   EN: Suppressed Movements
   PL: Stłumione Ruchy
158. [Tożsamości i pasywki (wspólne / dodatkowe) [9019301] — opis] 합 승리시, 다음 턴에 대상에게 [Binding] 2 부여  (턴 당 1회)
   źródło: Passives-a1c9116.json :: dataList[id=9019301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: On Clash Win, inflict 2 [Binding] on the target next turn (once per turn)
   PL: Po wygranym starciu nakłada na cel na następną turę: [Binding] 2  (1 raz na turę)
159. [Tożsamości i pasywki (wspólne / dodatkowe) [9018501] — nazwa] 하달받은 명령
   źródło: Passives-a1c9116.json :: dataList[id=9018501].name
   limit: do 40 znaków
   EN: Received Mission
   PL: Otrzymany Rozkaz
160. [Tożsamości i pasywki (wspólne / dodatkowe) [9018501] — opis] 스테이지 시작 시, [RepressedMurderousIntend]를 얻음
   źródło: Passives-a1c9116.json :: dataList[id=9018501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RepressedMurderousIntend]
   znaczenie tagów: [RepressedMurderousIntend] = 억눌린 살기 / Repressed Bloodthirst
   EN: Encounter Start: gain [RepressedMurderousIntend]
   PL: Na początku etapu zyskuje: [RepressedMurderousIntend]
161. [Tożsamości i pasywki (wspólne / dodatkowe) [9018502] — nazwa] 각력[묘]
   źródło: Passives-a1c9116.json :: dataList[id=9018502].name
   limit: do 40 znaków
   EN: Strider [Mao]
   PL: Siła nóg [Mao]
162. [Tożsamości i pasywki (wspólne / dodatkowe) [9018502] — opis] [BurstAgility]을 가지고 있는 적 적중시, 대상의 [Burst] 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passives-a1c9116.json :: dataList[id=9018502].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [BurstAgility], [Burst]
   znaczenie tagów: [BurstAgility] = 주살【신속】 / Deathrite【Haste】; [Burst] = 파열 / Rupture
   EN: On Hit against enemy with [BurstAgility]: inflict +1 [Burst] Count on the target (3 times per turn)
   PL: Przy trafieniu wroga z efektem [BurstAgility] [Burst] celu: licznik +1 (maks. 3 razy na turę)
163. [Tożsamości i pasywki (wspólne / dodatkowe) [9018503] — nazwa] 기세[묘]
   źródło: Passives-a1c9116.json :: dataList[id=9018503].name
   limit: do 40 znaków
   EN: Vigor [Mao]
   PL: Impet [Mao]
164. [Tożsamości i pasywki (wspólne / dodatkowe) [9018503] — opis] 자신보다 속도가 낮은 대상 공격 시, 부여하는 [Burst] 혹은 [Burst] 횟수 +1
   źródło: Passives-a1c9116.json :: dataList[id=9018503].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: When attacking targets with slower Speed than this unit's, inflict +1 more [Burst] or [Burst] Count
   PL: Przy ataku na cel o niższej szybkości: nakładane [Burst] lub [Burst] (licznik) +1
165. [Tożsamości i pasywki (wspólne / dodatkowe) [9018504] — nazwa] 압도[묘]
   źródło: Passives-a1c9116.json :: dataList[id=9018504].name
   limit: do 40 znaków
   EN: Dominator [Mao]
   PL: Przytłoczenie [Mao]
166. [Tożsamości i pasywki (wspólne / dodatkowe) [9018504] — opis] 자신의 속도가 대상보다 3 이상 높으면 코인 위력 +1
   źródło: Passives-a1c9116.json :: dataList[id=9018504].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's by 3 or more, Coin Power +1
   PL: Jeśli własna szybkość jest wyższa od szybkości celu o co najmniej 3: moc monety +1
167. [Tożsamości i pasywki (wspólne / dodatkowe) [9102001] — nazwa] 앙갚음 장부
   źródło: Passives-a1c9116.json :: dataList[id=9102001].name
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
168. [Tożsamości i pasywki (wspólne / dodatkowe) [9102001] — opis] 피격 시, 대상에게 [MiddleFingerBook] 1 부여 (턴 당 1명의 대상에게 최대 1)\n스킬 사용시 대상이 [MiddleFingerBook]이면, ([MiddleFingerBook] 수치 / 4)만큼 합 위력이 증가 (최대 2)\n- 대상의 [MiddleFingerBook] 수치가 8 이상이면, ([MiddleFingerBook] 수치 / 3)만큼 기본 위력이 증가 (최대 3)
   źródło: Passives-a1c9116.json :: dataList[id=9102001].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFingerBook]
   znaczenie tagów: [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark
   EN: When hit, inflict 1 [MiddleFingerBook] against the attacker (1 target per turn; max 1)\nOn Skill Use, if the target has [MiddleFingerBook], gain ([MiddleFingerBook] / 4) Clash Power (max 2)\n- If the target has 8+ [MiddleFingerBook], gain ([MiddleFingerBook] / 3) Base Power (max 3)
   PL: Po przyjęciu ciosu nakłada na cel: [MiddleFingerBook] 1 (maks. 1 na turę na 1 cel)\nJeśli przy użyciu umiejętności cel ma efekt [MiddleFingerBook], siła starcia rośnie o ([MiddleFingerBook] / 4) (maks. 2)\n- Jeśli [MiddleFingerBook] celu wynosi co najmniej 8, moc bazowa rośnie o ([MiddleFingerBook] / 3) (maks. 3)
169. [Tożsamości i pasywki (wspólne / dodatkowe) [9102002] — nazwa] 원한 문신
   źródło: Passives-a1c9116.json :: dataList[id=9102002].name
   limit: do 40 znaków
   EN: Vengeance Tattoo
   PL: Tatuaż Zemsty
170. [Tożsamości i pasywki (wspólne / dodatkowe) [9102002] — opis] 이번 전투에서 중지 소속 아군이 사망할 때마다 [AttackUp] 1 얻음 (최대 5)
   źródło: Passives-a1c9116.json :: dataList[id=9102002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Every time a Middle ally is killed in this encounter, gain 1 [AttackUp] (max 5)
   PL: Za każdym razem, gdy w tej walce ginie sojusznik Środkowego Palca, zyskuje: [AttackUp] 1 (maks. 5)
171. [Tożsamości i pasywki (wspólne / dodatkowe) [9102003] — nazwa] 의리 사슬
   źródło: Passives-a1c9116.json :: dataList[id=9102003].name
   limit: do 40 znaków
   EN: Chains of Loyalty
   PL: Łańcuch Lojalności
172. [Tożsamości i pasywki (wspólne / dodatkowe) [9102003] — opis] 중지 소속 아군 사망 시 다음 턴에 [PlusCoinValueUp] 1 얻음. (최대 2)
   źródło: Passives-a1c9116.json :: dataList[id=9102003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PlusCoinValueUp]
   znaczenie tagów: [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: When an ally from the Middle is killed, gain 1 [PlusCoinValueUp] next turn. (max 2)
   PL: Gdy ginie sojusznik Środkowego Palca, zyskuje na następną turę: [PlusCoinValueUp] 1. (maks. 2)
173. [Tożsamości i pasywki (wspólne / dodatkowe) [9018701] — nazwa] 액화 육체
   źródło: Passives-a1c9116.json :: dataList[id=9018701].name
   limit: do 40 znaków
   EN: Liquified Body
   PL: Upłynnione Ciało
174. [Tożsamości i pasywki (wspólne / dodatkowe) [9018701] — opis] 받는 피해량 -10%
   źródło: Passives-a1c9116.json :: dataList[id=9018701].desc
   limit: do 120 znaków
   EN: Damage Taken -10%
   PL: Otrzymywane obrażenia -10%
175. [Tożsamości i pasywki (wspólne / dodatkowe) [9018702] — nazwa] 시체 청소
   źródło: Passives-a1c9116.json :: dataList[id=9018702].name
   limit: do 40 znaków
   EN: Corpse Cleanup
   PL: Sprzątanie Zwłok
176. [Tożsamości i pasywki (wspólne / dodatkowe) [9018702] — opis] 턴 종료 시 이번 턴에 사망한 캐릭터가 있으면, 최대 체력의 5% 회복\n적 처치 시 최대 체력의 2~5% 회복
   źródło: Passives-a1c9116.json :: dataList[id=9018702].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: if anyone died this turn, heal 5% HP\nOn Kill, heal 2~5% HP
   PL: Jeśli na koniec tury w tej turze zginęła jakaś postać, odzyskuje HP równe 5% maks. HP\nPo zabiciu wroga odzyskuje 2-5% maks. HP
177. [Tożsamości i pasywki (wspólne / dodatkowe) [9018703] — nazwa] 가족을 위하여
   źródło: Passives-a1c9116.json :: dataList[id=9018703].name
   limit: do 40 znaków
   EN: For the Family
   PL: Dla Rodziny
178. [Tożsamości i pasywki (wspólne / dodatkowe) [9018703] — opis] 턴 종료시 생존한 청소부의 수만큼 정신력 회복
   źródło: Passives-a1c9116.json :: dataList[id=9018703].desc
   limit: do 120 znaków
   EN: Turn End: heal SP equal to the number of surviving Sweepers
   PL: Na koniec tury odzyskuje Poczytalność równą liczbie żywych Zamiataczy
179. [Tożsamości i pasywki (wspólne / dodatkowe) [9018704] — nazwa] 뒷골목의 밤
   źródło: Passives-a1c9116.json :: dataList[id=9018704].name
   limit: do 40 znaków
   EN: Night in the Backstreets
   PL: Noc w Zaułkach
180. [Tożsamości i pasywki (wspólne / dodatkowe) [9018704] — opis] 2웨이브 이후로 등장할 경우, 정신력 30으로 등장함.
   źródło: Passives-a1c9116.json :: dataList[id=9018704].desc
   limit: do 120 znaków
   EN: When joining after Wave 2, enter with 30 SP.
   PL: Jeśli pojawia się po 2. fali, wchodzi z Poczytalnością 30.
181. [Tożsamości i pasywki (wspólne / dodatkowe) [9102004] — nazwa] 기회 잡기
   źródło: Passives-a1c9116.json :: dataList[id=9102004].name
   limit: do 40 znaków
   EN: Seize ya Chance
   PL: Łap Okazję
182. [Tożsamości i pasywki (wspólne / dodatkowe) [9102004] — opis] 사용할 수 있는 반격 스킬이 있는 동안 흐트러짐 상태가 되지 않음.
   źródło: Passives-a1c9116.json :: dataList[id=9102004].desc
   limit: do 120 znaków
   EN: Cannot be Staggered while a usable Counter Skill is in this unit's Skill Slot.
   PL: Dopóki ma dostępną umiejętność kontry, nie zostaje przełamana.

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-x1p1c1
- plik gry: `Passives-x1p1c1.json`

183. [Tożsamości i pasywki (wspólne / dodatkowe) [40002501] — nazwa] 정보쩐달
   źródło: Passives-x1p1c1.json :: dataList[id=40002501].name
   limit: do 40 znaków
   EN: Infowmashun Weway
   PL: Psekazywanie Infolmacji
184. [Tożsamości i pasywki (wspólne / dodatkowe) [40002501] — opis] 조작 패널에서 자신의 뒤에 있는 아군 2명에게 피해량 증가 1 부여
   źródło: Passives-x1p1c1.json :: dataList[id=40002501].desc
   limit: do 120 znaków
   EN: Apply 1 Damage Up to 2 allies placed after this unit on the Dashboard.
   PL: Nakłada na 2 sojuszników za tą jednostką na panelu sterowania: Wzrost Obrażeń 1
185. [Tożsamości i pasywki (wspólne / dodatkowe) [40002502] — nazwa] 정보쭝화
   źródło: Passives-x1p1c1.json :: dataList[id=40002502].name
   limit: do 40 znaków
   EN: Infowmashun Newtwawiwashun
   PL: Neutlalizacja Infolmacji
186. [Tożsamości i pasywki (wspólne / dodatkowe) [40002502] — opis] 정신력이 가장 낮은 아군 1명 이번 턴에 정신력이 감소한 경우 턴 종료 시 정신력 10 회복
   źródło: Passives-x1p1c1.json :: dataList[id=40002502].desc
   limit: do 120 znaków
   EN: At the end of the turn, Heal 10 SP for 1 ally with the least SP if they lost SP.
   PL: Jeśli 1 sojusznik z najniższą Poczytalnością stracił ją w tej turze, na koniec tury odzyskuje 10 pkt Poczytalności
187. [Tożsamości i pasywki (wspólne / dodatkowe) [40002601] — nazwa] 뿐석
   źródło: Passives-x1p1c1.json :: dataList[id=40002601].name
   limit: do 40 znaków
   EN: Anawytic Ewe
   PL: Anaiza
188. [Tożsamości i pasywki (wspólne / dodatkowe) [40002601] — opis] 부정적인 효과가 걸려있는 대상에게 가하는 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40002601].desc
   limit: do 120 znaków
   EN: Deal +10% damage to units with negative status effects.
   PL: Obrażenia zadawane celowi z negatywnym efektem +10%
189. [Tożsamości i pasywki (wspólne / dodatkowe) [40002602] — nazwa] 관짤
   źródło: Passives-x1p1c1.json :: dataList[id=40002602].name
   limit: do 40 znaków
   EN: Keen Obsewashun
   PL: Obselwacja
190. [Tożsamości i pasywki (wspólne / dodatkowe) [40002602] — opis] 최대 체력이 가장 높은 아군 1명 공격 적중 시 25% 확률로 공격 레벨 감소 2 부여
   źródło: Passives-x1p1c1.json :: dataList[id=40002602].desc
   limit: do 120 znaków
   EN: 1 ally with the highest Max HP inflicts 2 Offense Level Down with attacks at a 25% chance.
   PL: Gdy 1 sojusznik z najwyższym maks. HP trafia atakiem: 25% szans, że nakłada: Spadek Poziomu Ataku 2
191. [Tożsamości i pasywki (wspólne / dodatkowe) [40002701] — nazwa] 쩡이의 응징
   źródło: Passives-x1p1c1.json :: dataList[id=40002701].name
   limit: do 40 znaków
   EN: Wicheous Retwibyushun
   PL: Kala Spławiedliwości
192. [Tożsamości i pasywki (wspólne / dodatkowe) [40002701] — opis] 합 승리 시 해당 스킬의 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40002701].desc
   limit: do 120 znaków
   EN: On Clash Win, deal +10% damage with the Skill
   PL: Po wygranym starciu obrażenia tej umiejętności +10%
193. [Tożsamości i pasywki (wspólne / dodatkowe) [40002702] — nazwa] 응원
   źródło: Passives-x1p1c1.json :: dataList[id=40002702].name
   limit: do 40 znaków
   EN: Support
   PL: Kibicowanie
194. [Tożsamości i pasywki (wspólne / dodatkowe) [40002702] — opis] 정신력이 가장 높은 아군 1명 관통 스킬의 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40002702].desc
   limit: do 120 znaków
   EN: 1 ally with the most SP deals +10% Pierce damage.
   PL: 1 sojusznik z najwyższą Poczytalnością: obrażenia umiejętności typu Przebicie +10%
195. [Tożsamości i pasywki (wspólne / dodatkowe) [40002801] — nazwa] 무짜별적 예쑬
   źródło: Passives-x1p1c1.json :: dataList[id=40002801].name
   limit: do 40 znaków
   EN: Indiscwiminate Awt
   PL: Stuka na Oślep
196. [Tożsamości i pasywki (wspólne / dodatkowe) [40002801] — opis] 자신이 받는 피해량 +25%. 가하는 피해량 +25%
   źródło: Passives-x1p1c1.json :: dataList[id=40002801].desc
   limit: do 120 znaków
   EN: Deal and take +25% damage.
   PL: Obrażenia otrzymywane +25%. Obrażenia zadawane +25%
197. [Tożsamości i pasywki (wspólne / dodatkowe) [40002802] — nazwa] 등떠밀기
   źródło: Passives-x1p1c1.json :: dataList[id=40002802].name
   limit: do 40 znaków
   EN: Hustlwe
   PL: Popychanie
198. [Tożsamości i pasywki (wspólne / dodatkowe) [40002802] — opis] 최대 체력이 가장 낮은 아군 1명 가하는 피해량 +20%, 받는 피해량 +20%
   źródło: Passives-x1p1c1.json :: dataList[id=40002802].desc
   limit: do 120 znaków
   EN: 1 ally with the lowest Max HP deals and takes +20% damage.
   PL: 1 sojusznik z najniższym maks. HP: obrażenia zadawane +20%, obrażenia otrzymywane +20%
199. [Tożsamości i pasywki (wspólne / dodatkowe) [40002901] — nazwa] 깍오
   źródło: Passives-x1p1c1.json :: dataList[id=40002901].name
   limit: do 40 znaków
   EN: Stawchnesh
   PL: Halt Ducha
200. [Tożsamości i pasywki (wspólne / dodatkowe) [40002901] — opis] 전투 시작 시 자신의 체력이 50% 미만이면 보호 1을 얻음
   źródło: Passives-x1p1c1.json :: dataList[id=40002901].desc
   limit: do 120 znaków
   EN: At less than 50% HP, gain 1 Protection at the start of the combat phase.
   PL: Jeśli na początku walki HP wynosi poniżej 50%, zyskuje Ochronę 1
201. [Tożsamości i pasywki (wspólne / dodatkowe) [40002902] — nazwa] 등뒤 받쪄주기
   źródło: Passives-x1p1c1.json :: dataList[id=40002902].name
   limit: do 40 znaków
   EN: Backap
   PL: Wspielanie od Tyłu
202. [Tożsamości i pasywki (wspólne / dodatkowe) [40002902] — opis] 최대 체력이 가장 높은 아군 1명 공격 스킬로 받는 피해량 -10%
   źródło: Passives-x1p1c1.json :: dataList[id=40002902].desc
   limit: do 120 znaków
   EN: 1 ally with the highest Max HP takes -10% damage from attack skills.
   PL: 1 sojusznik z najwyższym maks. HP: obrażenia otrzymywane od umiejętności ataku -10%
203. [Tożsamości i pasywki (wspólne / dodatkowe) [40003001] — nazwa] 유희
   źródło: Passives-x1p1c1.json :: dataList[id=40003001].name
   limit: do 40 znaków
   EN: Entewtainment
   PL: Lozlywka
204. [Tożsamości i pasywki (wspólne / dodatkowe) [40003001] — opis] 다음 턴 시작 시 정신력 6 회복
   źródło: Passives-x1p1c1.json :: dataList[id=40003001].desc
   limit: do 120 znaków
   EN: Heal 6 SP next turn.
   PL: Na początku następnej tury odzyskuje 6 pkt Poczytalności
205. [Tożsamości i pasywki (wspólne / dodatkowe) [40003002] — nazwa] 씰없는 농담
   źródło: Passives-x1p1c1.json :: dataList[id=40003002].name
   limit: do 40 znaków
   EN: Fwivowous Jokes
   PL: Głupie Zalty
206. [Tożsamości i pasywki (wspólne / dodatkowe) [40003002] — opis] 정신력이 가장 낮은 아군 1명 전투 시작 시 정신력 6 회복
   źródło: Passives-x1p1c1.json :: dataList[id=40003002].desc
   limit: do 120 znaków
   EN: At the start of the combat phase, the ally with the least SP heals 6 SP.
   PL: 1 sojusznik z najniższą Poczytalnością na początku walki odzyskuje 6 pkt Poczytalności
207. [Tożsamości i pasywki (wspólne / dodatkowe) [40003101] — nazwa] 르쌍띠망
   źródło: Passives-x1p1c1.json :: dataList[id=40003101].name
   limit: do 40 znaków
   EN: Reshenshimen
   PL: Lesentyment
208. [Tożsamości i pasywki (wspólne / dodatkowe) [40003101] — opis] 대상이 자신보다 최대 체력이 높으면 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40003101].desc
   limit: do 120 znaków
   EN: Deal +10% damage to targets with higher Max HP.
   PL: Jeśli maks. HP celu jest wyższe niż własne: obrażenia +10%
209. [Tożsamości i pasywki (wspólne / dodatkowe) [40003102] — nazwa] 악에 받찐
   źródło: Passives-x1p1c1.json :: dataList[id=40003102].name
   limit: do 40 znaków
   EN: Spite-dwiven
   PL: Z Wsiekłości
210. [Tożsamości i pasywki (wspólne / dodatkowe) [40003102] — opis] 최대 체력이 가장 낮은 아군 1명 타격 스킬의 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40003102].desc
   limit: do 120 znaków
   EN: 1 ally with the lowest Max HP deals +10% Blunt damage.
   PL: 1 sojusznik z najniższym maks. HP: obrażenia umiejętności typu Uderzenie +10%
211. [Tożsamości i pasywki (wspólne / dodatkowe) [40003201] — nazwa] 빨악
   źródło: Passives-x1p1c1.json :: dataList[id=40003201].name
   limit: do 40 znaków
   EN: Las-ditch Stwuggle
   PL: Lozpaczliwa Walka
212. [Tożsamości i pasywki (wspólne / dodatkowe) [40003201] — opis] 합 진행 시 자신의 체력이 25% 미만이면 합 위력 +1
   źródło: Passives-x1p1c1.json :: dataList[id=40003201].desc
   limit: do 120 znaków
   EN: At less than 25% HP, gain +1 clash Power in a clash.
   PL: W starciu przy własnym HP poniżej 25%: siła starcia +1
213. [Tożsamości i pasywki (wspólne / dodatkowe) [40003202] — nazwa] 쌀아남고 말껏이라는 마음
   źródło: Passives-x1p1c1.json :: dataList[id=40003202].name
   limit: do 40 znaków
   EN: Detewminashun to Suwiwe
   PL: Wola Psetlwania
214. [Tożsamości i pasywki (wspólne / dodatkowe) [40003202] — opis] 현재 체력이 가장 낮은 아군 1명 체력이 50% 미만이면 합 진행 시 합 위력 +1
   źródło: Passives-x1p1c1.json :: dataList[id=40003202].desc
   limit: do 120 znaków
   EN: 1 ally with the least HP and less than 50% of Max HP gains +1 Clash Power in a clash.
   PL: Jeśli 1 sojusznik z najniższym obecnie HP ma HP poniżej 50%: w starciu siła starcia +1
215. [Tożsamości i pasywki (wspólne / dodatkowe) [40003301] — nazwa] 딴악
   źródło: Passives-x1p1c1.json :: dataList[id=40003301].name
   limit: do 40 znaków
   EN: Spwit Ewil
   PL: Kles Zła
216. [Tożsamości i pasywki (wspólne / dodatkowe) [40003301] — opis] 공격 적중 시 50% 확률로 출혈 1 부여
   źródło: Passives-x1p1c1.json :: dataList[id=40003301].desc
   limit: do 120 znaków
   EN: On hit, inflict 1 Bleed at a 50% chance.
   PL: Przy trafieniu atakiem 50% szans na nałożenie: Krwawienie 1
217. [Tożsamości i pasywki (wspólne / dodatkowe) [40003302] — nazwa] 또박사
   źródło: Passives-x1p1c1.json :: dataList[id=40003302].name
   limit: do 40 znaków
   EN: Gamblwr
   PL: Hazaldzista
218. [Tożsamości i pasywki (wspólne / dodatkowe) [40003302] — opis] 현재 체력이 가장 높은 아군 1명 앞면이 나온 코인의 피해량 +20%
   źródło: Passives-x1p1c1.json :: dataList[id=40003302].desc
   limit: do 120 znaków
   EN: 1 ally with the most HP deals +20% damage with Heads Coins.
   PL: Obrażenia monet z orłem 1 sojusznika z najwyższym aktualnym HP +20%
219. [Tożsamości i pasywki (wspólne / dodatkowe) [40003401] — nazwa] 깍오
   źródło: Passives-x1p1c1.json :: dataList[id=40003401].name
   limit: do 40 znaków
   EN: Pwuckinesh
   PL: Gotowość na Wsystko
220. [Tożsamości i pasywki (wspólne / dodatkowe) [40003401] — opis] 이번 턴에 아군이 사망하면 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Passives-x1p1c1.json :: dataList[id=40003401].desc
   limit: do 120 znaków
   EN: When an ally is defeated, gain 1 Attack Power Up next turn.
   PL: Jeśli w tej turze zginie sojusznik, w następnej turze zyskuje: Wzrost Mocy Ataku 1
221. [Tożsamości i pasywki (wspólne / dodatkowe) [40003402] — nazwa] 앙씸
   źródło: Passives-x1p1c1.json :: dataList[id=40003402].name
   limit: do 40 znaków
   EN: Gwudge
   PL: Ulaza
222. [Tożsamości i pasywki (wspólne / dodatkowe) [40003402] — opis] 정신력이 가장 낮은 아군 1명 다른 아군이 사망하면 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Passives-x1p1c1.json :: dataList[id=40003402].desc
   limit: do 120 znaków
   EN: 1 ally with the least SP gains 1 Attack Power Up the turn after an ally is defeated.
   PL: 1 sojusznik z najniższą Poczytalnością: gdy zginie inny sojusznik, w następnej turze zyskuje Wzrost Mocy Ataku 1
223. [Tożsamości i pasywki (wspólne / dodatkowe) [40003501] — nazwa] 쩌형
   źródło: Passives-x1p1c1.json :: dataList[id=40003501].name
   limit: do 40 znaków
   EN: Executewor
   PL: Stlacenie
224. [Tożsamości i pasywki (wspólne / dodatkowe) [40003501] — opis] 대상의 정신력이 0 미만일 때 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40003501].desc
   limit: do 120 znaków
   EN: If target’s SP is below 0, deal +10% damage.
   PL: Gdy Poczytalność celu jest poniżej 0: obrażenia +10%
225. [Tożsamości i pasywki (wspólne / dodatkowe) [40003502] — nazwa] 꾼인정씬
   źródło: Passives-x1p1c1.json :: dataList[id=40003502].name
   limit: do 40 znaków
   EN: Miwitawy Minset
   PL: Zołnieski Duch
226. [Tożsamości i pasywki (wspólne / dodatkowe) [40003502] — opis] 현재 체력이 가장 높은 아군 1명 정신력이 0 미만인 적 공격 시 피해량 +30%
   źródło: Passives-x1p1c1.json :: dataList[id=40003502].desc
   limit: do 120 znaków
   EN: 1 ally with the most HP deals +30% damage to enemies below 0 SP.
   PL: 1 sojusznik o najwyższym aktualnym HP zadaje +30% obrażeń przy atakach na wrogów z Poczytalnością poniżej 0
227. [Tożsamości i pasywki (wspólne / dodatkowe) [40003601] — nazwa] 강제쌩쫀
   źródło: Passives-x1p1c1.json :: dataList[id=40003601].name
   limit: do 40 znaków
   EN: Fowced Suwival
   PL: Psymusowe Psetlwanie
228. [Tożsamości i pasywki (wspólne / dodatkowe) [40003601] — opis] 전투 시작 자신의 체력 5 회복
   źródło: Passives-x1p1c1.json :: dataList[id=40003601].desc
   limit: do 120 znaków
   EN: Heal 5 HP at the start of the combat phase.
   PL: Na początku walki odzyskuje 5 pkt HP
229. [Tożsamości i pasywki (wspólne / dodatkowe) [40003602] — nazwa] 인자 꼬드 G-0
   źródło: Passives-x1p1c1.json :: dataList[id=40003602].name
   limit: do 40 znaków
   EN: Jean Cod G-0
   PL: Kod Genetycny G-0
230. [Tożsamości i pasywki (wspólne / dodatkowe) [40003602] — opis] 현재 체력이 가장 낮은 아군 1명 전투 시작 시 체력 5 회복
   źródło: Passives-x1p1c1.json :: dataList[id=40003602].desc
   limit: do 120 znaków
   EN: At the start of the combat phase, the ally with the least HP heals 5 HP.
   PL: 1 sojusznik z najniższym obecnym HP na początku walki odzyskuje 5 pkt HP

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-ycgd
- plik gry: `Passives-ycgd.json`

231. [Tożsamości i pasywki (wspólne / dodatkowe) [9011001] — nazwa] 예리한 일격
   źródło: Passives-ycgd.json :: dataList[id=9011001].name
   limit: do 40 znaków
   EN: Keen Strike
   PL: Precyzyjny Cios
232. [Tożsamości i pasywki (wspólne / dodatkowe) [9011001] — opis] 적중 시 출혈 1 부여 (턴 당 3회)
   źródło: Passives-ycgd.json :: dataList[id=9011001].desc
   limit: do 120 znaków
   EN: On Hit, inflict 1 Bleed (3 times per turn)
   PL: Przy trafieniu nakłada Krwawienie 1 (3 razy na turę)
233. [Tożsamości i pasywki (wspólne / dodatkowe) [9011002] — nazwa] 깊은 베기
   źródło: Passives-ycgd.json :: dataList[id=9011002].name
   limit: do 40 znaków
   EN: Deep Slash
   PL: Głębokie Cięcie
234. [Tożsamości i pasywki (wspólne / dodatkowe) [9011002] — opis] 합 승리 시 출혈 횟수 1 증가
   źródło: Passives-ycgd.json :: dataList[id=9011002].desc
   limit: do 120 znaków
   EN: Clash Win: inflict +1 Bleed Count
   PL: Po wygranym starciu licznik Krwawienia +1
235. [Tożsamości i pasywki (wspólne / dodatkowe) [9011301] — nazwa] 후벼 파기
   źródło: Passives-ycgd.json :: dataList[id=9011301].name
   limit: do 40 znaków
   EN: Brutal Stab
   PL: Rozgrzebanie Rany
236. [Tożsamości i pasywki (wspólne / dodatkowe) [9011301] — opis] 공격 스킬이 출혈을 부여할 때, 부여하는 출혈 수치 +1
   źródło: Passives-ycgd.json :: dataList[id=9011301].desc
   limit: do 120 znaków
   EN: Inflict +1 more Bleed when an Attack Skill inflicts Bleed
   PL: Gdy umiejętność ataku nakłada Krwawienie, nakładana wartość Krwawienia +1
237. [Tożsamości i pasywki (wspólne / dodatkowe) [9101301] — nazwa] 흑운도
   źródło: Passives-ycgd.json :: dataList[id=9101301].name
   limit: do 40 znaków
   EN: Kokuuntō
   PL: Kokuuntō
238. [Tożsamości i pasywki (wspólne / dodatkowe) [9101301] — opis] 참격 스킬의 최종 위력 +1
   źródło: Passives-ycgd.json :: dataList[id=9101301].desc
   limit: do 120 znaków
   EN: Slash Skill Final Power +1
   PL: Moc końcowa umiejętności typu Cięcie +1
239. [Tożsamości i pasywki (wspólne / dodatkowe) [9101302] — nazwa] 뒷처리
   źródło: Passives-ycgd.json :: dataList[id=9101302].name
   limit: do 40 znaków
   EN: Clean Up
   PL: Sprzątanie
240. [Tożsamości i pasywki (wspólne / dodatkowe) [9101302] — opis] 아군 사망 시 다음 턴에 행동 슬롯 1 증가. (슬롯은 총 5개까지 증가)
   źródło: Passives-ycgd.json :: dataList[id=9101302].desc
   limit: do 120 znaków
   EN: When an ally is defeated, gain 1 Skill Slot next turn (Can have up to 5 Slots max)
   PL: Gdy zginie sojusznik, w następnej turze sloty akcji +1. (Slotów może być łącznie najwyżej 5)

## Tożsamości i pasywki (wspólne / dodatkowe): Passives
- plik gry: `Passives.json`

241. [Tożsamości i pasywki (wspólne / dodatkowe) [1000101] — nazwa] 분노
   źródło: Passives.json :: dataList[id=1000101].name
   limit: do 40 znaków
   EN: Wrath
   PL: Gniew
242. [Tożsamości i pasywki (wspólne / dodatkowe) [1000101] — opis] 이번 턴 동안 자신의 공격 적중 시 피해량 +1
   źródło: Passives.json :: dataList[id=1000101].desc
   limit: do 120 znaków
   EN: Deal +1 damage with attacks after every successful hit this turn.
   PL: W tej turze przy trafieniu atakiem tej jednostki obrażenia +1
243. [Tożsamości i pasywki (wspólne / dodatkowe) [1000121] — nazwa] 분노
   źródło: Passives.json :: dataList[id=1000121].name
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Tożsamości i pasywki (wspólne / dodatkowe) [1000121] — opis] 이번 턴 동안 무작위 아군 1명의 공격 적중 시 피해량 +1
   źródło: Passives.json :: dataList[id=1000121].desc
   limit: do 140 znaków
   EN: Give a random ally the following effect: Deal +1 damage with attacks after every successful hit this turn.
   PL: W tej turze przy trafieniu atakiem 1 losowego sojusznika obrażenia +1
245. [Tożsamości i pasywki (wspólne / dodatkowe) [1000201] — nazwa] 색욕
   źródło: Passives.json :: dataList[id=1000201].name
   limit: do 40 znaków
   EN: Lust
   PL: Żądza
246. [Tożsamości i pasywki (wspólne / dodatkowe) [1000201] — opis] 이번 턴 동안 피격 시 50% 확률로 체력 3 회복
   źródło: Passives.json :: dataList[id=1000201].desc
   limit: do 120 znaków
   EN: When hit by an attack this turn, heal 3 HP at a 50% chance.
   PL: W tej turze po przyjęciu ciosu 50% szans na odzyskanie 3 pkt HP
247. [Tożsamości i pasywki (wspólne / dodatkowe) [1000221] — nazwa] 색욕
   źródło: Passives.json :: dataList[id=1000221].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Tożsamości i pasywki (wspólne / dodatkowe) [1000221] — opis] 이번 턴 동안 무작위 아군 1명 피격 시 50% 확률로 체력 3 회복
   źródło: Passives.json :: dataList[id=1000221].desc
   limit: do 130 znaków
   EN: Give a random ally the following effect: When hit by an attack this turn, heal 3 HP at a 50% chance.
   PL: W tej turze 1 losowy sojusznik po przyjęciu ciosu ma 50% szans na odzyskanie 3 pkt HP
249. [Tożsamości i pasywki (wspólne / dodatkowe) [1000301] — nazwa] 나태
   źródło: Passives.json :: dataList[id=1000301].name
   limit: do 40 znaków
   EN: Sloth
   PL: Lenistwo
250. [Tożsamości i pasywki (wspólne / dodatkowe) [1000301] — opis] 이번 턴 동안 자신이 받는 피해량 -1
   źródło: Passives.json :: dataList[id=1000301].desc
   limit: do 120 znaków
   EN: Take 1 less damage this turn.
   PL: W tej turze otrzymywane obrażenia -1
251. [Tożsamości i pasywki (wspólne / dodatkowe) [1000321] — nazwa] 나태
   źródło: Passives.json :: dataList[id=1000321].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Tożsamości i pasywki (wspólne / dodatkowe) [1000321] — opis] 이번 턴 동안 무작위 아군 1명의 받는 피해량 -1
   źródło: Passives.json :: dataList[id=1000321].desc
   limit: do 120 znaków
   EN: Give a random ally the following effect: Take 1 less damage this turn.
   PL: W tej turze obrażenia otrzymywane przez 1 losowego sojusznika -1
253. [Tożsamości i pasywki (wspólne / dodatkowe) [1000401] — nazwa] 탐식
   źródło: Passives.json :: dataList[id=1000401].name
   limit: do 40 znaków
   EN: Gluttony
   PL: Obżarstwo
254. [Tożsamości i pasywki (wspólne / dodatkowe) [1000401] — opis] 전투 시작 시 자신의 체력 5 회복
   źródło: Passives.json :: dataList[id=1000401].desc
   limit: do 120 znaków
   EN: Heal 5 HP at the start of the combat phase.
   PL: Na początku walki odzyskuje 5 pkt HP
255. [Tożsamości i pasywki (wspólne / dodatkowe) [1000421] — nazwa] 탐식
   źródło: Passives.json :: dataList[id=1000421].name
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Tożsamości i pasywki (wspólne / dodatkowe) [1000421] — opis] 전투 시작 시 무작위 아군 1명의 체력 5 회복
   źródło: Passives.json :: dataList[id=1000421].desc
   limit: do 120 znaków
   EN: Give a random ally the following effect: Heal 5 HP at the start of the combat phase.
   PL: Na początku walki 1 losowy sojusznik odzyskuje 5 pkt HP
257. [Tożsamości i pasywki (wspólne / dodatkowe) [1000501] — nazwa] 우울
   źródło: Passives.json :: dataList[id=1000501].name
   limit: do 40 znaków
   EN: Gloom
   PL: Przygnębienie
258. [Tożsamości i pasywki (wspólne / dodatkowe) [1000501] — opis] 전투 시작 시 자신의 정신력 5 회복
   źródło: Passives.json :: dataList[id=1000501].desc
   limit: do 120 znaków
   EN: Heal 5 SP at the start of the combat phase.
   PL: Na początku walki odzyskuje 5 pkt Poczytalności
259. [Tożsamości i pasywki (wspólne / dodatkowe) [1000521] — nazwa] 우울
   źródło: Passives.json :: dataList[id=1000521].name
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Tożsamości i pasywki (wspólne / dodatkowe) [1000521] — opis] 전투 시작 시 무작위 아군 1명의 정신력 5 회복
   źródło: Passives.json :: dataList[id=1000521].desc
   limit: do 120 znaków
   EN: Give a random ally the following effect: Heal 5 SP at the start of the combat phase.
   PL: Na początku walki 1 losowy sojusznik odzyskuje 5 pkt Poczytalności
261. [Tożsamości i pasywki (wspólne / dodatkowe) [1000601] — nazwa] 오만
   źródło: Passives.json :: dataList[id=1000601].name
   limit: do 40 znaków
   EN: Pride
   PL: Pycha
262. [Tożsamości i pasywki (wspólne / dodatkowe) [1000601] — opis] 자신의 겨루기 승리 시 피해량 +2
   źródło: Passives.json :: dataList[id=1000601].desc
   limit: do 120 znaków
   EN: Deal +2 damage after winning a clash.
   PL: Po wygranym starciu tej jednostki obrażenia +2
263. [Tożsamości i pasywki (wspólne / dodatkowe) [1000621] — nazwa] 오만
   źródło: Passives.json :: dataList[id=1000621].name
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Tożsamości i pasywki (wspólne / dodatkowe) [1000621] — opis] 무작위 아군 1명의 겨루기 승리 시 피해량 +2
   źródło: Passives.json :: dataList[id=1000621].desc
   limit: do 120 znaków
   EN: Give a random ally the following effect: Deal +2 damage after winning a clash.
   PL: Po wygranym starciu 1 losowego sojusznika obrażenia +2
265. [Tożsamości i pasywki (wspólne / dodatkowe) [1000701] — nazwa] 질투
   źródło: Passives.json :: dataList[id=1000701].name
   limit: do 40 znaków
   EN: Envy
   PL: Zazdrość
266. [Tożsamości i pasywki (wspólne / dodatkowe) [1000701] — opis] 이번 턴 동안 피격 시 25% 확률로 공격자에게 피해 1
   źródło: Passives.json :: dataList[id=1000701].desc
   limit: do 120 znaków
   EN: When hit by an attack this turn, deal 1 damage to the attacker at a 25% chance.
   PL: W tej turze po przyjęciu ciosu 25% szans na zadanie atakującemu 1 obrażeń
267. [Tożsamości i pasywki (wspólne / dodatkowe) [1000721] — nazwa] 질투
   źródło: Passives.json :: dataList[id=1000721].name
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Tożsamości i pasywki (wspólne / dodatkowe) [1000721] — opis] 이번 턴 동안 무작위 아군 1명 피격 시 25% 확률로 공격자에게 피해 1
   źródło: Passives.json :: dataList[id=1000721].desc
   limit: do 160 znaków
   EN: Give a random ally the following effect: When hit by an attack this turn, deal 1 damage to the attacker at a 25% chance.
   PL: W tej turze po przyjęciu ciosu przez 1 losowego sojusznika 25% szans na zadanie atakującemu 1 obrażeń
269. [Tożsamości i pasywki (wspólne / dodatkowe) [1110831] — nazwa] 버틀러 교육
   źródło: Passives.json :: dataList[id=1110831].name
   limit: do 40 znaków
   EN: Butler Training
   PL: Szkolenie Butlerów
270. [Tożsamości i pasywki (wspólne / dodatkowe) [1110831] — opis] 정신력이 가장 높은 아군 1명이 정신력이 -25 미만인 대상과 합 진행 시 합 위력 +1
   źródło: Passives.json :: dataList[id=1110831].desc
   limit: do 140 znaków
   EN: Clash Power +1 to 1 ally that has the most SP when Clashing against targets that have less than -25 SP
   PL: Gdy 1 sojusznik o najwyższej Poczytalności prowadzi starcie z celem o Poczytalności poniżej -25: siła starcia +1
271. [Tożsamości i pasywki (wspólne / dodatkowe) [1110831] — podsumowanie] 정신력이 -25 미만인 대상과 합 진행 시 합 위력 +1
   źródło: Passives.json :: dataList[id=1110831].summary
   limit: do 120 znaków
   EN: Clash Power +1 when Clashing against targets that have less than -25 SP
   PL: W starciu z celem o Poczytalności poniżej -25: siła starcia +1
272. [Tożsamości i pasywki (wspólne / dodatkowe) [999901] — nazwa] 붉은시선
   źródło: Passives.json :: dataList[id=999901].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Tożsamości i pasywki (wspólne / dodatkowe) [999901] — opis] 턴 종료 시 체력이 최대 체력의 50% 이상인 적에게 다음 턴에 [Binding] 3 부여.\n자신에게 스킬을 사용하려는 적이 체력이 감소된 상태면, 해당 캐릭터의 남은 체력 20%당 [Reduction] 1 얻음.
   źródło: Passives.json :: dataList[id=999901].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Reduction]
   znaczenie tagów: [Binding] = 속박 / Bind; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: Inflict 3 [Binding] next turn against enemies with 50% or more HP at Turn End\nIf the enemy that's about to use a Skill against this unit is not at full HP, that unit gains 1 [Reduction] for every 20% remaining HP
   PL: Na koniec tury nakłada na następną turę na wrogów z HP co najmniej 50% maks. HP: [Binding] 3.\nJeśli wróg chcący użyć umiejętności na tej jednostce ma uszczuplone HP, zyskuje: [Reduction] 1 za każde 20% pozostałego HP tej postaci.
274. [Tożsamości i pasywki (wspólne / dodatkowe) [999902] — nazwa] 초고열 글라디우스
   źródło: Passives.json :: dataList[id=999902].name
   limit: do 40 znaków
   EN: White-hot Gladius
   PL: Rozżarzony Gladius
275. [Tożsamości i pasywki (wspólne / dodatkowe) [999902] — opis] 글라디우스 스킬 적중시 [AaCfPcBi] 1 부여
   źródło: Passives.json :: dataList[id=999902].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AaCfPcBi]
   znaczenie tagów: [AaCfPcBi] = 고열기전 / Superthermogenesis
   EN: Inflict 1 [AaCfPcBi] On Hit with a Gladius Skill
   PL: Przy trafieniu umiejętnością gladiusa nakłada: [AaCfPcBi] 1
276. [Tożsamości i pasywki (wspólne / dodatkowe) [999903] — nazwa] 피눈물
   źródło: Passives.json :: dataList[id=999903].name
   limit: do 40 znaków
   EN: Bloody Tears
   PL: Krwawe Łzy
277. [Tożsamości i pasywki (wspólne / dodatkowe) [999903] — opis] 스킬 사용시 최대 체력의 3%만큼 고정 피해를 받음(해당 효과로 사망하지 않음).\n공격 종료 시 사망한 유닛 당 최대 체력의 15% 회복
   źródło: Passives.json :: dataList[id=999903].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Skill Use: Take 3% of max HP as fixed damage (this damage cannot kill this unit).\nAttack End: heal 15% of max HP for every unit killed
   PL: Przy użyciu umiejętności otrzymuje stałe obrażenia równe 3% maks. HP (ten efekt nie może zabić).\nPo ataku za każdą martwą jednostkę odzyskuje 15% maks. HP
278. [Tożsamości i pasywki (wspólne / dodatkowe) [999904] — nazwa] 피의 장막
   źródło: Passives.json :: dataList[id=999904].name
   limit: do 40 znaków
   EN: Blood Barrier
   PL: Krwawa Zasłona
279. [Tożsamości i pasywki (wspólne / dodatkowe) [999904] — opis] 매 턴마다 자신을 포함한 모든 아군이 보호막을 얻음.\n이번 전투에서 자신을 포함한 모든 아군의 체력이 1 미만으로 감소하지 않음.
   źródło: Passives.json :: dataList[id=999904].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All allies, including this unit, gain Shield every turn.\nAll allies, including this unit, does not drop below 1 HP for this Encounter.
   PL: W każdej turze wszyscy sojusznicy (wliczając tę jednostkę) zyskują Tarczę.\nW tej walce HP żadnego sojusznika (wliczając tę jednostkę) nie spada poniżej 1.
280. [Tożsamości i pasywki (wspólne / dodatkowe) [999905] — nazwa] ████했던 친구의 눈
   źródło: Passives.json :: dataList[id=999905].name
   limit: do 40 znaków
   EN: Eyes of a Friend Who ████
   PL: Oczy przyjaciela, który ████
281. [Tożsamości i pasywki (wspólne / dodatkowe) [999905] — opis] '붉은시선' 능력 사용 가능
   źródło: Passives.json :: dataList[id=999905].desc
   limit: do 120 znaków
   EN: 'The Red Gaze' becomes available
   PL: Można używać zdolności ‘Szkarłatne Spojrzenie’
282. [Tożsamości i pasywki (wspólne / dodatkowe) [999906] — nazwa] 신(心) - 붉은시선
   źródło: Passives.json :: dataList[id=999906].name
   limit: do 40 znaków
   EN: Shin (心) - The Red Gaze
   PL: Shin - Szkarłatne Spojrzenie
283. [Tożsamości i pasywki (wspólne / dodatkowe) [999906] — opis] 정신력에 비례하여 망을 생성할 수 있음
   źródło: Passives.json :: dataList[id=999906].desc
   limit: do 120 znaków
   EN: Generates Mang based on SP
   PL: Może tworzyć Mang proporcjonalnie do Poczytalności
284. [Tożsamości i pasywki (wspólne / dodatkowe) [999907] — nazwa] 망(望)
   źródło: Passives.json :: dataList[id=999907].name
   limit: do 40 znaków
   EN: Mang (望)
   PL: Mang
285. [Tożsamości i pasywki (wspólne / dodatkowe) [999907] — opis] 정신력을 소모하여 망을 생성. 망의 수에 따라 피해량이 증가
   źródło: Passives.json :: dataList[id=999907].desc
   limit: do 120 znaków
   EN: Consume SP to generate Mang. Deal more damage based on the number of Mang
   PL: Zużywa Poczytalność, by tworzyć Mang. Obrażenia rosną wraz z liczbą Mang
286. [Tożsamości i pasywki (wspólne / dodatkowe) [1111507] — nazwa] 봉인된 검 [레바테인]
   źródło: Passives.json :: dataList[id=1111507].name
   limit: do 40 znaków
   EN: Sealed Sword [Lævateinn]
   PL: Zapieczętowany miecz [Lævateinn]
287. [Tożsamości i pasywki (wspólne / dodatkowe) [1111507] — opis] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n<style="highlight">턴 시작시 [CountSkillMidOutis]가 0이면, [CountSkillMidOutis]를 아래 수치에 맞게 얻음\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n아래 조건 만족 시 [CountSkillMidOutis] 1 감소 (턴당 1회)\n- ‘<noparse>원한</noparse> 스탬핑’ 스킬 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수의 합이 6 이상이면, 해당 턴 종료 시\n\n[CountSkillMidOutis]가 0이면, 자신의 스킬 종료 시 ‘포장을 뜯어볼까’로 일방 공격함\n- 턴 종료 시 [CountSkillMidOutis]가 0이고, 해당 턴에 ‘포장을 뜯어볼까’를 사용하지 못했으면, 다음 턴 전투 시작 시 해당 스킬 사용\n- 자신의 검이 [MiddleFatherSwordOneOutis] 상태일 때, 자신의 체력이 80% 미만이면, [CountSkillMidOutis]와 상<noparse>관</noparse> 없이 해당 스킬 사용\n\n자신의 체력이 50% 이하면, [MiddleFatherGutsOutis] 3 얻음 (전투당 1회)\n\n전투에서 처음으로 흐트러지면, 턴 종료 시 흐트러짐을 해제하고 [ResentmentSpiderOutis]을 15 얻음 (강제 흐트러짐 제외)\n\n턴 시작 시 자신의 [ResentmentSpiderOutis]이 15면, 자신의 조작 슬롯의 기본 스킬 하나를 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’으로 변경 (전투당 3회)\n- 가장 왼쪽 슬롯의 아래 스킬만 적용\n- 해당 슬롯에 이미 해당 스킬이 있는 경우, 발동하지 않음</style>
   źródło: Passives.json :: dataList[id=1111507].desc
   limit: do 2030 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, <noparse>, </noparse>, </style>, \n, [MiddleFatherSwordOneOutis], [CountSkillMidOutis], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [MiddleFatherGutsOutis], [ResentmentSpiderOutis]
   znaczenie tagów: [MiddleFatherSwordOneOutis] = 봉인된 검 / Sealed Sword; [CountSkillMidOutis] = 달아오르는 재미 / Rising Fever; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThreeOutis] = 2단계 봉인 해제 / Second Seal Removed; [MiddleFatherGutsOutis] = 초근성 / Ridiculous Grit; [ResentmentSpiderOutis] = 중지 - 원한 / The Middle - Grudge
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\n<style="highlight">Turn Start: At 0 [CountSkillMidOutis], gain [CountSkillMidOutis] corresponding to the unsealing stage\n- [MiddleFatherSwordOneOutis]: Gain 1 [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: Gain 2 [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: Gain 2 [CountSkillMidOutis]\n\nWhen the following conditions are met, lose 1 [CountSkillMidOutis] (once per turn)\n- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)\n- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End\n\nAt 0 [CountSkillMidOutis] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End\n- Turn End: At 0 [CountSkillMidOutis] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start\n- While this unit's sword has [MiddleFatherSwordOneOutis], at less than 80% HP, use "Time to Unpack!" regardless of [CountSkillMidOutis] Stack\n\nAt 50%- HP, gain 3 [MiddleFatherGutsOutis] (once per Encounter)\n\nWhen Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [ResentmentSpiderOutis] (excluding forced Staggers)\n\nTurn Start: At 15 [ResentmentSpiderOutis], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)\n- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard\n- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot</style>
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [MiddleFatherSwordOneOutis]\n\n<style="highlight">Jeśli na początku tury [CountSkillMidOutis] wynosi 0, zyskuje: [CountSkillMidOutis] w wartości zależnej od efektu\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\nPo spełnieniu poniższego warunku [CountSkillMidOutis] -1 (1 raz na turę)\n- Przy użyciu umiejętności ‘Stempel <noparse>zemsty</noparse>’ (także jako kontry)\n- Jeśli suma pełnych rezonansów Zazdrości wynosi co najmniej 6: na koniec tej tury\n\nJeśli [CountSkillMidOutis] wynosi 0, po umiejętności tej jednostki wykonuje atak jednostronny ‘Pora rozpakować!’\n- Jeśli na koniec tury [CountSkillMidOutis] wynosi 0, a w tej turze ‘Pora rozpakować!’ nie padło, używa tej umiejętności na początku walki w następnej turze\n- Gdy miecz jest w stanie [MiddleFatherSwordOneOutis], a własne HP wynosi poniżej 80%, używa tej umiejętności niezale<noparse>żnie</noparse> od [CountSkillMidOutis]\n\nJeśli własne HP wynosi 50% lub mniej, zyskuje: [MiddleFatherGutsOutis] 3 (1 raz na walkę)\n\nPrzy pierwszym przełamaniu w walce na koniec tury przerywa przełamanie i zyskuje: [ResentmentSpiderOutis] 15 (nie dotyczy wymuszonego przełamania)\n\nJeśli na początku tury [ResentmentSpiderOutis] na sobie wynosi 15, jedna podstawowa umiejętność w slocie sterowania tej jednostki zmienia się w ‘Stempel <noparse>zemsty</noparse>’ lub ‘Doraźna egzekucja’ (3 razy na walkę)\n- Dotyczy tylko dolnej umiejętności w slocie najbardziej na lewo\n- Nie aktywuje się, jeśli w tym slocie już jest ta umiejętność</style>
288. [Tożsamości i pasywki (wspólne / dodatkowe) [1111507] — tekst klimatyczny] “도시 깊은 곳에 있는 유적. 어느 깊이를 지나고 나면, 그 아래는 도시에 속하지 않는다. 이것은 그러한 유적에서 종말을 기다리던 존재들 중 하나가 휘둘렀다는 검의 편린이자, 그 힘 전부가 잠들어 있는 잔재다.\n…라고 말씀해주셨죠. 그 전설대로, 정말 멋진 검입니다. 형님, 누님.”
   źródło: Passives.json :: dataList[id=1111507].flavor
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Buried in the deepest reaches of the City are the Ruins. Delve past a certain depth, and you are no longer in the City. This is a shard of a sword once wielded by one of the endwatchers who inhabited the Ruins, awaiting the coming apocalypse. Only a fragment, but within it their immense power lies slumbering—untouched, unmarred.\n... So you once told me. Yes, my elder Siblings. This legendary sword is indeed quite badass."
   PL: “W głębi Miasta spoczywają Ruiny. Po przekroczeniu pewnej głębokości to, co leży niżej, nie należy już do Miasta. Oto odprysk miecza, którym ponoć władał jeden z bytów czekających w takich Ruinach na koniec świata, a zarazem pozostałość, w której drzemie cała jego moc.\n…Tak mi mówiliście. I rzeczywiście, jak w tej legendzie: wspaniały miecz. Wielki Bracie, Wielka Siostro.”

## Tożsamości i pasywki (wspólne / dodatkowe): PersonalityCompanion
- plik gry: `PersonalityCompanion.json`

289. [Tożsamości i pasywki (wspólne / dodatkowe) [1] — tytuł] 쐐기 사무소\n해결사
   źródło: PersonalityCompanion.json :: dataList[id=1].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Wedge Office\nFixer
   PL: Fikser\nBiura Klin
290. [Tożsamości i pasywki (wspólne / dodatkowe) [1] — nazwa] 돈키호테·싱클레어
   źródło: PersonalityCompanion.json :: dataList[id=1].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Don Quixote\n& Sinclair
   PL: Don Quixote\ni Sinclair

## Tożsamości i pasywki (wspólne / dodatkowe): PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A
- plik gry: `PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json`

291. [Tożsamości i pasywki (wspólne / dodatkowe) [get_10710_1_A] — opis] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=get_10710_1_A].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
292. [Tożsamości i pasywki (wspólne / dodatkowe) [get_10710_1_A] — kwestia] 이 분노가 언제부터 시작됐는지, 이유는 뭐였는지…\n그래, 알 필요는 없지. 그저 그 놈들을 찢어갈기면 될 뿐이니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=get_10710_1_A].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What kindled this flame of wrath that burns within me…? \n…No. It doesn’t matter why it burns—what matters is that I am the ripping and tearing tempest that will bring about their ruin.
   PL: Kiedy zrodził się ten gniew i dlaczego…\nNie, nie muszę tego wiedzieć. Wystarczy, że rozszarpię tamtych na strzępy.
293. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_morning_10710_1_A] — opis] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_morning_10710_1_A].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
294. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_morning_10710_1_A] — kwestia] 숲의 아침은 일찍 시작된다. 저택의 아침도 마찬가지지. 복수를 이루기 위한 연습터로 이만한 곳은 또 없다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_morning_10710_1_A].dlg
   limit: do 180 znaków
   EN: I stir awake early to the morning of the forest, as early as the sun rises in the manor. There is no better place to hone my vengeance.
   PL: W lesie ranek zaczyna się wcześnie. W rezydencji również. Nie ma lepszego miejsca, by szlifować zemstę.
295. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_noon_10710_1] — opis] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_noon_10710_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
296. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_noon_10710_1] — kwestia] 지금쯤인가… 그 연약한 도련님이 점심 홍차를 대접받고 있겠군. 큭큭… 물어뜯긴 한쪽 팔이 제법 불편할테지?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_noon_10710_1].dlg
   limit: do 220 znaków
   EN: They must be serving that milksop 'Young Master' a cup of luncheon black tea by now. Heh heh... I'm sure the wound, the stump of his arm I mauled off his torso... aches.
   PL: Pewnie właśnie podają temu wątłemu paniczowi popołudniową herbatę. Che, che… Odgryzione ramię musi mu nieźle doskwierać, co?
297. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_night_10710_1_A] — opis] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_night_10710_1_A].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
298. [Tożsamości i pasywki (wspólne / dodatkowe) [lobby_night_10710_1_A] — kwestia] 저녁 만찬에 초대되어본 적은 없다. 바란 적도 없지. 하지만… 썩 즐거워 보였던 것 같기도 하군.\n어디… 내가 돌아와도 그 웃음을 이어갈 수 있을까?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=lobby_night_10710_1_A].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They have never once invited me to their dinner banquets, nor have I ever wished to be. Yet... I suppose they appeared rather merry.\n... Let's see if they can continue to smile upon my return.
   PL: Nigdy nie zaproszono mnie na wieczorną ucztę. Nigdy też tego nie pragnąłem. A jednak… wyglądali na całkiem radosnych.\nCiekawe… czy będą się dalej śmiać, kiedy wrócę?
299. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_1_A] — opis] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_1_A].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
300. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_1_A] — kwestia] 흠… 시계를 봐도, 딱히 쓸모가 있진 않다. 시간을 잊은지 꽤 오래 되었으니까.\n다만… 왠지 모르게 곧 '약속'시간이 다가오는 것만 같군.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_1_A].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hm... what use would I have for a timepiece when I have long forgotten the meaning of time itself?\nYet... I sense that the hour of a certain 'promise' is swift approaching.
   PL: Hm… Zegar na nic mi się nie zda. Dawno zapomniałem o czasie.\nA jednak… coś mi mówi, że zbliża się pora “umówionego” spotkania.
301. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_2_A] — opis] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_2_A].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
302. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_2_A] — kwestia] 이 곳은 숲치곤 고요하지… 근방의 것들은 모조리 먹어치웠으니까.\n그런 고요함 안에 있으면, 불현듯… 무언가 떠오르려다 사라져. 굉장히… 기분 나쁜 감각이지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_2_A].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This place is rather silent for a forest, isn't it...? That is because I have made all living things here mine.\nIn that silence, memories of... something... rises before fading away. How... disconcerting.
   PL: Jak na las panuje tu cisza… bo pożarłem wszystko w okolicy.\nW takiej ciszy coś nagle… próbuje wypłynąć z pamięci i znika. Bardzo… paskudne uczucie.
303. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_3] — opis] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
304. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_3] — kwestia] 어릴 적엔 나를 돌보던 녀석이 있었지… 언제나 이렇게 마주하게 되는군.\n하지만 마지막에는 처음과 반대로 내가 거둬들여주지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_3].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There once was a woman who cared for me in my youth. Yet here I stand, soon to test my blade against her own.\nBut this time, I shall take her under my fold as she had done for me.
   PL: W dzieciństwie ktoś się mną opiekował… I zawsze kończymy tak, twarzą w twarz.\nAle na koniec, odwrotnie niż na początku, to ja ją przygarnę.
305. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_4] — opis] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
306. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_4] — kwestia] 핫, 거의 쾌락에 맞닿아 있지 않은가! 이 분노에 몸을 맡기는 시간이!\n너도, 나도 아무런 생각을 할 필요가 없지. 그저 폭풍우가 치는 이 언덕 위에서 결판을 내는 거다!\n마지막에 누가 절벽 위에 서 있을지 궁금하군.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_4].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hah, do you feel the intense rapture of letting the fury take hold?!\nRuminations of all kinds have no purpose here; not for you, not for me. All that remains is to settle this once and for all here, atop the storm-broken heights!\nWho shall remain standing here once it passes, I wonder.
   PL: Ha! Czyż to nie graniczy z rozkoszą? Oddać się temu gniewowi!\nAni ty, ani ja nie musimy o niczym myśleć. Rozstrzygnijmy to na tym wichrowym wzgórzu!\nCiekawe, kto na koniec ostoi się na krawędzi urwiska.
307. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_5_A] — opis] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_5_A].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
308. [Tożsamości i pasywki (wspólne / dodatkowe) [smalltalk_10710_5_A] — kwestia] 궁금할 때가 있다, 나는 이 저택에 왜 이토록 매여있는지… 네놈은 확실히 알고 있는 것 같은 눈이야.\n목을 잘라서 눈을 뜯어 들여다보면, 나도 그 이유를 좀 알 수 있겠지. 이유를 안다 해도 달라질 것은 없겠지만.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=smalltalk_10710_5_A].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are times when I find myself snared by a question: what binds me so to this manor? ... I see the flicker of the answer behind your eyes.\nPerhaps, should I cut off your head and gouge out your eyes, I may find that knowledge resting in the hollows of your sockets. But that revelation will change nothing.
   PL: Czasem się zastanawiam, czemu tak przykuło mnie do tej rezydencji… Ty masz oczy kogoś, kto to wie.\nGdybym ściął ci głowę i wydłubał oczy, by w nie zajrzeć, może i ja bym zrozumiał. Choć nawet znając powód, niczego bym nie zmienił.
309. [Tożsamości i pasywki (wspólne / dodatkowe) [neglect_10710_1_A] — opis] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=neglect_10710_1_A].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
310. [Tożsamości i pasywki (wspólne / dodatkowe) [neglect_10710_1_A] — kwestia] 검의 유리조각이 흐릿하다. 안에 그 무엇도 보이지 않아. 나는 무엇을 위해 칼을 갈고 있는거지…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=neglect_10710_1_A].dlg
   limit: do 160 znaków
   EN: The glass shards of my sword are opaque and shrouded in mist. I see... nothing past them. For what do I sharpen my blade...?
   PL: Szkło w moim mieczu zmętniało. Nic w nim nie widzę. Po co ja właściwie ostrzę to ostrze…
311. [Tożsamości i pasywki (wspólne / dodatkowe) [gacksung_10710_1] — opis] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=gacksung_10710_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
312. [Tożsamości i pasywki (wspólne / dodatkowe) [gacksung_10710_1] — kwestia] 약속한 만찬의 날이자 사냥의 날이 왔다. 털끝의 감각만으로도 알 수 있지. 오늘… 워더링하이츠가 갈기갈기 찢어지게 될 것이라는 걸.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=gacksung_10710_1].dlg
   limit: do 200 znaków
   EN: The dawn of the promised banquet, the day of the hunt rises. I can feel it even at the tip of my hair... that the destruction of Wuthering Heights is nigh.
   PL: Nadszedł obiecany dzień uczty i dzień łowów. Czuję to w każdym włosie. Że dziś… Wuthering Heights pójdzie w strzępy.
313. [Tożsamości i pasywki (wspólne / dodatkowe) [formation_10710_1_A] — opis] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=formation_10710_1_A].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
314. [Tożsamości i pasywki (wspólne / dodatkowe) [formation_10710_1_A] — kwestia] 이 소리는… 폭풍인가…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=formation_10710_1_A].dlg
   limit: do 120 znaków
   EN: This howling noise... must be the tempest.
   PL: Ten dźwięk… To burza…?
315. [Tożsamości i pasywki (wspólne / dodatkowe) [battleentry_10710_1] — opis] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battleentry_10710_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
316. [Tożsamości i pasywki (wspólne / dodatkowe) [battleentry_10710_1] — kwestia] 와일드헌트여…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battleentry_10710_1].dlg
   limit: do 120 znaków
   EN: O Wild Hunt...
   PL: O, Wild Hunt…
317. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_1] — opis] 전투 중 인격 선택 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle 1
   PL: Wybór w walce 1
318. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_1] — kwestia] (광기에 찬 웃음소리)
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_1].dlg
   limit: do 120 znaków
   EN: (Mad Laughter)
   PL: (obłąkany śmiech)
319. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_2] — opis] 전투 중 인격 선택 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_2].desc
   limit: do 120 znaków
   EN: Viewed in Battle 2
   PL: Wybór w walce 2
320. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_2] — kwestia] (광기에 찬 웃음소리)
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_2].dlg
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_3] — opis] 전투 중 인격 선택 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_3].desc
   limit: do 120 znaków
   EN: Viewed in Battle 3
   PL: Wybór w walce 3
322. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_select_10710_3] — kwestia] (광기에 찬 웃음소리)
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_select_10710_3].dlg
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_endcommand_10710_1] — opis] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_endcommand_10710_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
324. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_endcommand_10710_1] — kwestia] 목을 내놓고 있도록…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_endcommand_10710_1].dlg
   limit: do 120 znaków
   EN: ... Prepare for your execution...!
   PL: Nadstawcie karki…!
325. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_enemy_break_10710_1] — opis] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_enemy_break_10710_1].desc
   limit: do 120 znaków
   EN: Enemy Staggered
   PL: Przełamanie wroga
326. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_enemy_break_10710_1] — kwestia] 폭풍 속에서…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_enemy_break_10710_1].dlg
   limit: do 120 znaków
   EN: In the tempest...
   PL: W sercu burzy…
327. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_break_10710_1] — opis] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_break_10710_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
328. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_break_10710_1] — kwestia] 계속 해봐라! 이 폭풍이 잦아들 때까지!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_break_10710_1].dlg
   limit: do 120 znaków
   EN: Again! Again and again, until the storm sleeps!
   PL: Dalej! Aż ta burza ucichnie!
329. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_1] — opis] 적 처치 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_1].desc
   limit: do 120 znaków
   EN: On Kill 1
   PL: Pokonanie wroga 1
330. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_1] — kwestia] 파묻혀 잠들어라.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_1].dlg
   limit: do 120 znaków
   EN: ... You shall slumber in burial.
   PL: Śpij w ziemi.
331. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_2] — opis] 적 처치 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_2].desc
   limit: do 120 znaków
   EN: On Kill 2
   PL: Pokonanie wroga 2
332. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_2] — kwestia] 비명을 질러라.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_2].dlg
   limit: do 120 znaków
   EN: ... You shall scream.
   PL: Krzycz.
333. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_3] — opis] 적 처치 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_3].desc
   limit: do 120 znaków
   EN: On Kill 3
   PL: Pokonanie wroga 3
334. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_kill_10710_3] — kwestia] 찢어놓아주마.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_kill_10710_3].dlg
   limit: do 120 znaków
   EN: ... You shall be torn apart.
   PL: Rozszarpię cię.
335. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_dead_10710_1] — opis] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_dead_10710_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
336. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_dead_10710_1] — kwestia] 죽어도… 나는… 다시…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_dead_10710_1].dlg
   limit: do 120 znaków
   EN: Even in death... I... shall...
   PL: Choćbym zginął… ja… wrócę…
337. [Tożsamości i pasywki (wspólne / dodatkowe) [choice_success_p_10710_2] — opis] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=choice_success_p_10710_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
338. [Tożsamości i pasywki (wspólne / dodatkowe) [choice_success_p_10710_2] — kwestia] 사냥을 위해서라면…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=choice_success_p_10710_2].dlg
   limit: do 120 znaków
   EN: For the hunt...
   PL: Jeśli to dla łowów…
339. [Tożsamości i pasywki (wspólne / dodatkowe) [choice_fail_n_10710_1] — opis] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=choice_fail_n_10710_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
340. [Tożsamości i pasywki (wspólne / dodatkowe) [choice_fail_n_10710_1] — kwestia] 사냥이 실패했군… 또 다시 발톱을 날카롭게 갈아낼 뿐이다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=choice_fail_n_10710_1].dlg
   limit: do 120 znaków
   EN: The hunt has failed... no matter. This pain will only hone my claws.
   PL: Łowy się nie powiodły… Nic to. Naostrzę tylko pazury.
341. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_10710_1_A] — opis] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_clear_10710_1_A].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
342. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_10710_1_A] — kwestia] 와일드헌트여. 더 앞으로. 막아서는 것들도 이 행렬에 녹여낸다. 이 뜻 모를 분노의 끝에 닿을 때까지…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_clear_10710_1_A].dlg
   limit: do 200 znaków
   EN: March forth, my Wild Hunt. Those who dare to stand in our way shall only join us in this procession, this march to the end of this fathomless wrath...!
   PL: Wild Hunt. Naprzód. Kto stanie na drodze, rozpłynie się w tym orszaku. Aż dotrę do kresu tego niepojętego gniewu…!
343. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_ex_10710_1_A] — opis] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_clear_ex_10710_1_A].desc
   limit: do 120 znaków
   EN: Extra Condition Fulfilled
   PL: Zwycięstwo EX CLEAR
344. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_ex_10710_1_A] — kwestia] …끝인가? 정말, 한 톨도 남지 않았나? 그렇다면 어째서… 이 분노가 끝나지 않는… 거지?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_clear_ex_10710_1_A].dlg
   limit: do 120 znaków
   EN: ... Is it over? Have I truly slain them all? Then why... why won't this rage end...?
   PL: …Koniec? Naprawdę nie został ani jeden? To dlaczego… ten gniew nie… mija?
345. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_defeat_10710_1] — opis] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_defeat_10710_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
346. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_defeat_10710_1] — kwestia] 우스운 꼬락서니군… 상관 없다. 나는 다시 돌아온다. 워더링하이츠를 통째로 씹어먹을 그 순간까지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Erlking_10710A.json :: dataList[id=battle_defeat_10710_1].dlg
   limit: do 190 znaków
   EN: What a sorry mess this is... no matter. I will return. I will return again and again until the day I crush Wuthering Heights between my teeth.
   PL: Żałosny widok… Nieważne. Wrócę. Aż do chwili, gdy przeżuję całe Wuthering Heights.

## Tożsamości i pasywki (wspólne / dodatkowe): PersonalityVoiceDlg/Voice_Special_999
- plik gry: `PersonalityVoiceDlg/Voice_Special_999.json`

347. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_10301_2] — opis] 전투 승리_돈키호테vs까미유
   źródło: PersonalityVoiceDlg/Voice_Special_999.json :: dataList[id=battle_clear_10301_2].desc
   limit: do 120 znaków
   EN: 전투 승리_돈키호테vs까미유
   PL: Zwycięstwo_Don Quixote vs Camille
348. [Tożsamości i pasywki (wspólne / dodatkowe) [battle_clear_10301_2] — kwestia] 아직… 끝나지 않았다네…
   źródło: PersonalityVoiceDlg/Voice_Special_999.json :: dataList[id=battle_clear_10301_2].dlg
   limit: do 120 znaków
   EN: 'Tis... not... the end...
   PL: To jeszcze… nie koniec…

## Tożsamości i pasywki (wspólne / dodatkowe): Personality_Get_Condition
- plik gry: `Personality_Get_Condition.json`

349. [Tożsamości i pasywki (wspólne / dodatkowe) [10102_getCondition_normal] — tekst] 남부 세븐 협회 6과 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10102_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Seven South Section 6 Yi Sang
   PL: Pozyskaj: Yi Sang (Południowa Sekcja 6 Stowarzyszenia Seven)
350. [Tożsamości i pasywki (wspólne / dodatkowe) [10102_getCondition_gacksung] — tekst] 남부 세븐 협회 6과 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10102_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Seven South Section 6 Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Południowa Sekcja 6 Stowarzyszenia Seven)
351. [Tożsamości i pasywki (wspólne / dodatkowe) [10103_getCondition_normal] — tekst] 검계 살수 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10103_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Salsu Yi Sang
   PL: Pozyskaj: Yi Sang (Zabójca Rodu Ostrza)
352. [Tożsamości i pasywki (wspólne / dodatkowe) [10103_getCondition_gacksung] — tekst] 검계 살수 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10103_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Salsu Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Zabójca Rodu Ostrza)
353. [Tożsamości i pasywki (wspólne / dodatkowe) [10202_getCondition_normal] — tekst] W사 2등급 정리 요원 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10202_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L2 Cleanup Agent Faust
   PL: Pozyskaj: Faust (Agent porządkowy 2. poziomu W Corp.)
354. [Tożsamości i pasywki (wspólne / dodatkowe) [10202_getCondition_gacksung] — tekst] W사 2등급 정리 요원 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10202_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L2 Cleanup Agent Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Agent porządkowy 2. poziomu W Corp.)
355. [Tożsamości i pasywki (wspólne / dodatkowe) [10203_getCondition_normal] — tekst] 살아남은 로보토미 직원 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10203_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy Corp. Remnant Faust
   PL: Pozyskaj: Faust (Ocalała pracownica Lobotomy Corporation)
356. [Tożsamości i pasywki (wspólne / dodatkowe) [10203_getCondition_gacksung] — tekst] 살아남은 로보토미 직원 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10203_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy Corp. Remnant Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Ocalała pracownica Lobotomy Corporation)
357. [Tożsamości i pasywki (wspólne / dodatkowe) [10302_getCondition_normal] — tekst] W사 3등급 정리 요원 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10302_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L3 Cleanup Agent Don Quixote
   PL: Pozyskaj: Don Quixote (Agent porządkowy 3. poziomu W Corp.)
358. [Tożsamości i pasywki (wspólne / dodatkowe) [10302_getCondition_gacksung] — tekst] W사 3등급 정리 요원 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10302_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L3 Cleanup Agent Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Agent porządkowy 3. poziomu W Corp.)
359. [Tożsamości i pasywki (wspólne / dodatkowe) [10303_getCondition_normal] — tekst] 남부 시 협회 5과 부장 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10303_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Shi South Section 5 Director Don Quixote
   PL: Pozyskaj: Don Quixote (Dyrektor Południowej Sekcji 5 Stowarzyszenia Shi)
360. [Tożsamości i pasywki (wspólne / dodatkowe) [10303_getCondition_gacksung] — tekst] 남부 시 협회 5과 부장 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10303_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Shi South Section 5 Director Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Dyrektor Południowej Sekcji 5 Stowarzyszenia Shi)
361. [Tożsamości i pasywki (wspólne / dodatkowe) [10402_getCondition_normal] — tekst] 남부 세븐 협회 6과 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10402_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Seven South Section 6 Ryōshū
   PL: Pozyskaj: Ryōshū (Południowa Sekcja 6 Stowarzyszenia Seven)
362. [Tożsamości i pasywki (wspólne / dodatkowe) [10402_getCondition_gacksung] — tekst] 남부 세븐 협회 6과 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10402_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Seven South Section 6 Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Południowa Sekcja 6 Stowarzyszenia Seven)
363. [Tożsamości i pasywki (wspólne / dodatkowe) [10403_getCondition_normal] — tekst] 흑운회 와카슈 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10403_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Wakashu Ryōshū
   PL: Pozyskaj: Ryōshū (Wakashu Klanu Kurokumo)
364. [Tożsamości i pasywki (wspólne / dodatkowe) [10403_getCondition_gacksung] — tekst] 흑운회 와카슈 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10403_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Wakashu Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Wakashu Klanu Kurokumo)
365. [Tożsamości i pasywki (wspólne / dodatkowe) [10502_getCondition_normal] — tekst] 남부 리우 협회 6과 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10502_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 6 Meursault
   PL: Pozyskaj: Meursault (Południowa Sekcja 6 Stowarzyszenia Liu)
366. [Tożsamości i pasywki (wspólne / dodatkowe) [10502_getCondition_gacksung] — tekst] 남부 리우 협회 6과 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10502_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 6 Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Południowa Sekcja 6 Stowarzyszenia Liu)
367. [Tożsamości i pasywki (wspólne / dodatkowe) [10503_getCondition_normal] — tekst] W사 2등급 정리 요원 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10503_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L2 Cleanup Agent Meursault
   PL: Pozyskaj: Meursault (Agent porządkowy 2. poziomu W Corp.)
368. [Tożsamości i pasywki (wspólne / dodatkowe) [10503_getCondition_gacksung] — tekst] W사 2등급 정리 요원 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10503_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L2 Cleanup Agent Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Agent porządkowy 2. poziomu W Corp.)
369. [Tożsamości i pasywki (wspólne / dodatkowe) [10602_getCondition_normal] — tekst] 흑운회 와캬슈 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10602_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Wakashu Hong Lu
   PL: Pozyskaj: Hong Lu (Wakashu Klanu Kurokumo)
370. [Tożsamości i pasywki (wspólne / dodatkowe) [10602_getCondition_gacksung] — tekst] 흑운회 와카슈 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10602_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Wakashu Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Wakashu Klanu Kurokumo)
371. [Tożsamości i pasywki (wspólne / dodatkowe) [10603_getCondition_normal] — tekst] 콩콩이파 두목 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10603_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Tingtang Gangleader Hong Lu
   PL: Pozyskaj: Hong Lu (Szef gangu Tingtang)
372. [Tożsamości i pasywki (wspólne / dodatkowe) [10603_getCondition_gacksung] — tekst] 콩콩이파 두목 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10603_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Tingtang Gangleader Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Szef gangu Tingtang)
373. [Tożsamości i pasywki (wspólne / dodatkowe) [10702_getCondition_normal] — tekst] 남부 시 협회 5과 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10702_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Shi South Section 5 Heathcliff
   PL: Pozyskaj: Heathcliff (Południowa Sekcja 5 Stowarzyszenia Shi)
374. [Tożsamości i pasywki (wspólne / dodatkowe) [10702_getCondition_gacksung] — tekst] 남부 시 협회 5과 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10702_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Shi South Section 5 Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Południowa Sekcja 5 Stowarzyszenia Shi)
375. [Tożsamości i pasywki (wspólne / dodatkowe) [10703_getCondition_normal] — tekst] R사 제 4무리 토끼팀 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10703_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R Corp. 4th Pack Rabbit Heathcliff
   PL: Pozyskaj: Heathcliff (Zespół Królików 4. Stada R Corp.)
376. [Tożsamości i pasywki (wspólne / dodatkowe) [10703_getCondition_gacksung] — tekst] R사 제 4무리 토끼팀 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10703_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R Corp. 4th Pack Rabbit Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Zespół Królików 4. Stada R Corp.)
377. [Tożsamości i pasywki (wspólne / dodatkowe) [10802_getCondition_normal] — tekst] R사 제 4무리 순록팀 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10802_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R Corp. 4th Pack Reindeer Ishmael
   PL: Pozyskaj: Ishmael (Zespół Reniferów 4. Stada R Corp.)
378. [Tożsamości i pasywki (wspólne / dodatkowe) [10802_getCondition_gacksung] — tekst] R사 제 4무리 순록팀 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10802_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R Corp. 4th Pack Reindeer Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Zespół Reniferów 4. Stada R Corp.)
379. [Tożsamości i pasywki (wspólne / dodatkowe) [10803_getCondition_normal] — tekst] 남부 시 협회 5과 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10803_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Shi South Section 5 Ishmael
   PL: Pozyskaj: Ishmael (Południowa Sekcja 5 Stowarzyszenia Shi)
380. [Tożsamości i pasywki (wspólne / dodatkowe) [10803_getCondition_gacksung] — tekst] 남부 시 협회 5과 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10803_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Shi South Section 5 Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Południowa Sekcja 5 Stowarzyszenia Shi)
381. [Tożsamości i pasywki (wspólne / dodatkowe) [10804_getCondition_normal] — tekst] LCCB 대리 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10804_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCCB Assistant Manager Ishmael
   PL: Pozyskaj: Ishmael (Zastępca kierownika LCCB)
382. [Tożsamości i pasywki (wspólne / dodatkowe) [10804_getCondition_gacksung] — tekst] LCCB 대리 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10804_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCCB Assistant Manager Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Zastępca kierownika LCCB)
383. [Tożsamości i pasywki (wspólne / dodatkowe) [10902_getCondition_normal] — tekst] 흑운회 와카슈 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10902_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Wakashu Rodya
   PL: Pozyskaj: Rodion (Wakashu Klanu Kurokumo)
384. [Tożsamości i pasywki (wspólne / dodatkowe) [10902_getCondition_gacksung] — tekst] 흑운회 와카슈 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10902_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Wakashu Rodya to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Wakashu Klanu Kurokumo)
385. [Tożsamości i pasywki (wspólne / dodatkowe) [10903_getCondition_normal] — tekst] LCCB 대리 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10903_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCCB Assistant Manager Rodya
   PL: Pozyskaj: Rodion (Zastępca kierownika LCCB)
386. [Tożsamości i pasywki (wspólne / dodatkowe) [10903_getCondition_gacksung] — tekst] LCCB 대리 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10903_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCCB Assistant Manager Rodya to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Zastępca kierownika LCCB)
387. [Tożsamości i pasywki (wspólne / dodatkowe) [11002_getCondition_normal] — tekst] 검계 살수 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11002_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Salsu Sinclair
   PL: Pozyskaj: Sinclair (Zabójca Rodu Ostrza)
388. [Tożsamości i pasywki (wspólne / dodatkowe) [11002_getCondition_gacksung] — tekst] 검계 살수 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11002_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Salsu Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Zabójca Rodu Ostrza)
389. [Tożsamości i pasywki (wspólne / dodatkowe) [11003_getCondition_normal] — tekst] 남부 츠바이 협회 6과 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11003_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei South Section 6 Sinclair
   PL: Pozyskaj: Sinclair (Południowa Sekcja 6 Stowarzyszenia Zwei)
390. [Tożsamości i pasywki (wspólne / dodatkowe) [11003_getCondition_gacksung] — tekst] 남부 츠바이 협회 6과 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11003_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei South Section 6 Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Południowa Sekcja 6 Stowarzyszenia Zwei)
391. [Tożsamości i pasywki (wspólne / dodatkowe) [11004_getCondition_normal] — tekst] 마리아치 보스 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11004_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Jefe de Los Mariachis Sinclair
   PL: Pozyskaj: Sinclair (Szef Los Mariachis)
392. [Tożsamości i pasywki (wspólne / dodatkowe) [11004_getCondition_gacksung] — tekst] 마리아치 보스 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11004_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Jefe de Los Mariachis Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Szef Los Mariachis)
393. [Tożsamości i pasywki (wspólne / dodatkowe) [11102_getCondition_normal] — tekst] 검계 살수 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11102_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Salsu Outis
   PL: Pozyskaj: Outis (Zabójca Rodu Ostrza)
394. [Tożsamości i pasywki (wspólne / dodatkowe) [11102_getCondition_gacksung] — tekst] 검계 살수 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11102_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Salsu Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Zabójca Rodu Ostrza)
395. [Tożsamości i pasywki (wspólne / dodatkowe) [11103_getCondition_normal] — tekst] G사 부장 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11103_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire G Corp. Head Manager Outis
   PL: Pozyskaj: Outis (Dyrektor G Corp.)
396. [Tożsamości i pasywki (wspólne / dodatkowe) [11103_getCondition_gacksung] — tekst] G사 부장 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11103_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie G Corp. Head Manager Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Dyrektor G Corp.)
397. [Tożsamości i pasywki (wspólne / dodatkowe) [11202_getCondition_normal] — tekst] 남부 리우 협회 6과 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11202_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 6 Gregor
   PL: Pozyskaj: Gregor (Południowa Sekcja 6 Stowarzyszenia Liu)
398. [Tożsamości i pasywki (wspólne / dodatkowe) [11202_getCondition_gacksung] — tekst] 남부 리우 협회 6과 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11202_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 6 Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Południowa Sekcja 6 Stowarzyszenia Liu)
399. [Tożsamości i pasywki (wspólne / dodatkowe) [11203_getCondition_normal] — tekst] G사 일등대리 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11203_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire G Corp. Manager Corporal Gregor
   PL: Pozyskaj: Gregor (Zastępca kierownika pierwszej klasy G Corp.)
400. [Tożsamości i pasywki (wspólne / dodatkowe) [11203_getCondition_gacksung] — tekst] G사 일등대리 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11203_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie G Corp. Manager Corporal Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Zastępca kierownika pierwszej klasy G Corp.)
401. [Tożsamości i pasywki (wspólne / dodatkowe) [10504_getCondition_normal] — tekst] N사 큰 망치 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10504_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. Großhammer Meursault
   PL: Pozyskaj: Meursault (Wielki Młot N Corp.)
402. [Tożsamości i pasywki (wspólne / dodatkowe) [10504_getCondition_gacksung] — tekst] N사 큰 망치 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10504_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. Großhammer Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Wielki Młot N Corp.)
403. [Tożsamości i pasywki (wspólne / dodatkowe) [10904_getCondition_normal] — tekst] N사 중간 망치 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10904_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. Mittelhammer Rodion
   PL: Pozyskaj: Rodion (Średni Młot N Corp.)
404. [Tożsamości i pasywki (wspólne / dodatkowe) [10904_getCondition_gacksung] — tekst] N사 중간 망치 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10904_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. Mittelhammer Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Średni Młot N Corp.)
405. [Tożsamości i pasywki (wspólne / dodatkowe) [10204_getCondition_normal] — tekst] 쥐는 자 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10204_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The One Who Grips Faust
   PL: Pozyskaj: Faust (Dzierżąca)
406. [Tożsamości i pasywki (wspólne / dodatkowe) [10204_getCondition_gacksung] — tekst] 쥐는 자 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10204_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The One Who Grips Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Dzierżąca)
407. [Tożsamości i pasywki (wspólne / dodatkowe) [10704_getCondition_normal] — tekst] N사 작은 망치 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10704_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. Kleinhammer Heathcliff
   PL: Pozyskaj: Heathcliff (Mały Młot N Corp.)
408. [Tożsamości i pasywki (wspólne / dodatkowe) [10704_getCondition_gacksung] — tekst] N사 작은 망치 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10704_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. Kleinhammer Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Mały Młot N Corp.)
409. [Tożsamości i pasywki (wspólne / dodatkowe) [11104_getCondition_normal] — tekst] 남부 세븐 협회 6과 부장 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11104_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Seven South Section 6 Director Outis
   PL: Pozyskaj: Outis (Dyrektor Południowej Sekcji 6 Stowarzyszenia Seven)
410. [Tożsamości i pasywki (wspólne / dodatkowe) [11104_getCondition_gacksung] — tekst] 남부 세븐 협회 6과 부장 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11104_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Seven South Section 6 Director Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Dyrektor Południowej Sekcji 6 Stowarzyszenia Seven)
411. [Tożsamości i pasywki (wspólne / dodatkowe) [10604_getCondition_normal] — tekst] 남부 리우 협회 5과 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10604_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 5 Hong Lu
   PL: Pozyskaj: Hong Lu (Południowa Sekcja 5 Stowarzyszenia Liu)
412. [Tożsamości i pasywki (wspólne / dodatkowe) [10604_getCondition_gacksung] — tekst] 남부 리우 협회 5과 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10604_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 5 Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Południowa Sekcja 5 Stowarzyszenia Liu)
413. [Tożsamości i pasywki (wspólne / dodatkowe) [10404_getCondition_normal] — tekst] 료. 고. 파. 주방장 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10404_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R.B. Chef de Cuisine Ryōshū
   PL: Pozyskaj: Ryōshū (Szef kuchni R.P.M.)
414. [Tożsamości i pasywki (wspólne / dodatkowe) [10404_getCondition_gacksung] — tekst] 료. 고. 파. 주방장 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10404_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R.B. Chef de Cuisine Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Szef kuchni R.P.M.)
415. [Tożsamości i pasywki (wspólne / dodatkowe) [11204_getCondition_normal] — tekst] 료. 고. 파. 조수 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11204_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R.B. Sous-chef Gregor
   PL: Pozyskaj: Gregor (Pomoc kuchenna R.P.M.)
416. [Tożsamości i pasywki (wspólne / dodatkowe) [11204_getCondition_gacksung] — tekst] 료. 고. 파. 조수 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11204_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R.B. Sous-chef Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Pomoc kuchenna R.P.M.)
417. [Tożsamości i pasywki (wspólne / dodatkowe) [10304_getCondition_normal] — tekst] N사 중간 망치 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10304_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. Mittelhammer Don Quixote
   PL: Pozyskaj: Don Quixote (Średni Młot N Corp.)
418. [Tożsamości i pasywki (wspólne / dodatkowe) [10304_getCondition_gacksung] — tekst] N사 중간 망치 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10304_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. Mittelhammer Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Średni Młot N Corp.)
419. [Tożsamości i pasywki (wspólne / dodatkowe) [11005_getCondition_normal] — tekst] 쥐어들 자 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11005_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The One Who Shall Grip Sinclair
   PL: Pozyskaj: Sinclair (Ten, który będzie dzierżył)
420. [Tożsamości i pasywki (wspólne / dodatkowe) [11005_getCondition_gacksung] — tekst] 쥐어들 자 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11005_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The One Who Shall Grip Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Ten, który będzie dzierżył)
421. [Tożsamości i pasywki (wspólne / dodatkowe) [10905_getCondition_normal] — tekst] 장미스패너 공방 대표 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10905_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Rosespanner Workshop Rep Rodion
   PL: Pozyskaj: Rodion (Szef Warsztatu Różany Klucz)
422. [Tożsamości i pasywki (wspólne / dodatkowe) [10905_getCondition_gacksung] — tekst] 장미스패너 공방 대표 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10905_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Rosespanner Workshop Rep Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Szef Warsztatu Różany Klucz)
423. [Tożsamości i pasywki (wspólne / dodatkowe) [10505_getCondition_normal] — tekst] 장미스패너 공방 해결사 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10505_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Rosespanner Workshop Fixer Meursault
   PL: Pozyskaj: Meursault (Fikser Warsztatu Różany Klucz)
424. [Tożsamości i pasywki (wspólne / dodatkowe) [10505_getCondition_gacksung] — tekst] 장미스패너 공방 해결사 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10505_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Rosespanner Workshop Fixer Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Fikser Warsztatu Różany Klucz)
425. [Tożsamości i pasywki (wspólne / dodatkowe) [10705_getCondition_normal] — tekst] 로보토미 E.G.O::여우비 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10705_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Sunshower Heathcliff
   PL: Pozyskaj: Heathcliff (Lobotomy E.G.O::Ślepy Deszcz)
426. [Tożsamości i pasywki (wspólne / dodatkowe) [10705_getCondition_gacksung] — tekst] 로보토미 E.G.O::여우비 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10705_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Sunshower Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Lobotomy E.G.O::Ślepy Deszcz)
427. [Tożsamości i pasywki (wspólne / dodatkowe) [11205_getCondition_normal] — tekst] 장미스패너 공방 해결사 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11205_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Rosespanner Workshop Fixer Gregor
   PL: Pozyskaj: Gregor (Fikser Warsztatu Różany Klucz)
428. [Tożsamości i pasywki (wspólne / dodatkowe) [11205_getCondition_gacksung] — tekst] 장미스패너 공방 해결사 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11205_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Rosespanner Workshop Fixer Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Fikser Warsztatu Różany Klucz)
429. [Tożsamości i pasywki (wspólne / dodatkowe) [10104_getCondition_normal] — tekst] 개화 E.G.O::동백 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10104_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Effloresced E.G.O::Spicebush Yi Sang
   PL: Pozyskaj: Yi Sang (Rozkwitłe E.G.O:: Kamelia)
430. [Tożsamości i pasywki (wspólne / dodatkowe) [10104_getCondition_gacksung] — tekst] 개화 E.G.O::동백 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10104_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Effloresced E.G.O::Spicebush Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Rozkwitłe E.G.O:: Kamelia)
431. [Tożsamości i pasywki (wspólne / dodatkowe) [10805_getCondition_normal] — tekst] 로보토미 E.G.O::출렁임 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10805_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Sloshing Ishmael
   PL: Pozyskaj: Ishmael (Lobotomy E.G.O:: Chlupot)
432. [Tożsamości i pasywki (wspólne / dodatkowe) [10805_getCondition_gacksung] — tekst] 로보토미 E.G.O::출렁임 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10805_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Sloshing Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Lobotomy E.G.O:: Chlupot)
433. [Tożsamości i pasywki (wspólne / dodatkowe) [10605_getCondition_normal] — tekst] K사 3등급 적출직 직원 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10605_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire K Corp. Class 3 Excision Staff Hong Lu
   PL: Pozyskaj: Hong Lu (Pracownik ekscyzji 3. klasy K Corp.)
434. [Tożsamości i pasywki (wspólne / dodatkowe) [10605_getCondition_gacksung] — tekst] K사 3등급 적출직 직원 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10605_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie K Corp. Class 3 Excision Staff Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Pracownik ekscyzji 3. klasy K Corp.)
435. [Tożsamości i pasywki (wspólne / dodatkowe) [11006_getCondition_normal] — tekst] 로보토미 E.G.O::홍적 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11006_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Red Sheet Sinclair
   PL: Pozyskaj: Sinclair (Lobotomy E.G.O:: Czerwony Arkusz)
436. [Tożsamości i pasywki (wspólne / dodatkowe) [11006_getCondition_gacksung] — tekst] 로보토미 E.G.O::홍적 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11006_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Red Sheet Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Lobotomy E.G.O:: Czerwony Arkusz)
437. [Tożsamości i pasywki (wspólne / dodatkowe) [10806_getCondition_normal] — tekst] 남부 리우 협회 4과 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10806_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 4 Ishmael
   PL: Pozyskaj: Ishmael (Południowa Sekcja 4 Stowarzyszenia Liu)
438. [Tożsamości i pasywki (wspólne / dodatkowe) [10806_getCondition_gacksung] — tekst] 남부 리우 협회 4과 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10806_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 4 Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Południowa Sekcja 4 Stowarzyszenia Liu)
439. [Tożsamości i pasywki (wspólne / dodatkowe) [10506_getCondition_normal] — tekst] R사 제 4무리 코뿔소팀 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10506_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R Corp. 4th Pack Rhino Meursault
   PL: Pozyskaj: Meursault (Zespół Nosorożców 4. Stada R Corp.)
440. [Tożsamości i pasywki (wspólne / dodatkowe) [10506_getCondition_gacksung] — tekst] R사 제 4무리 코뿔소팀 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10506_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R Corp. 4th Pack Rhino Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Zespół Nosorożców 4. Stada R Corp.)
441. [Tożsamości i pasywki (wspólne / dodatkowe) [10906_getCondition_normal] — tekst] 남부 츠바이 협회 5과 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10906_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei South Section 5 Rodion
   PL: Pozyskaj: Rodion (Południowa Sekcja 5 Stowarzyszenia Zwei)
442. [Tożsamości i pasywki (wspólne / dodatkowe) [10906_getCondition_gacksung] — tekst] 남부 츠바이 협회 5과 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10906_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei South Section 5 Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Południowa Sekcja 5 Stowarzyszenia Zwei)
443. [Tożsamości i pasywki (wspólne / dodatkowe) [10305_getCondition_normal] — tekst] 남부 섕크 협회 5과 부장 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10305_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq South Section 5 Director Don Quixote
   PL: Pozyskaj: Don Quixote (Dyrektor Południowej Sekcji 5 Stowarzyszenia Cinq)
444. [Tożsamości i pasywki (wspólne / dodatkowe) [10305_getCondition_gacksung] — tekst] 남부 섕크 협회 5과 부장 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10305_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq South Section 5 Director Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Dyrektor Południowej Sekcji 5 Stowarzyszenia Cinq)
445. [Tożsamości i pasywki (wspólne / dodatkowe) [10807_getCondition_normal] — tekst] 어금니 보트 센터 해결사 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10807_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Molar Boatworks Fixer Ishmael
   PL: Pozyskaj: Ishmael (Fikser Stoczni Trzonowiec)
446. [Tożsamości i pasywki (wspólne / dodatkowe) [10807_getCondition_gacksung] — tekst] 어금니 보트 센터 해결사 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10807_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Molar Boatworks Fixer Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Fikser Stoczni Trzonowiec)
447. [Tożsamości i pasywki (wspólne / dodatkowe) [11007_getCondition_normal] — tekst] 어금니 보트 센터 해결사 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11007_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Molar Boatworks Fixer Sinclair
   PL: Pozyskaj: Sinclair (Fikser Stoczni Trzonowiec)
448. [Tożsamości i pasywki (wspólne / dodatkowe) [11007_getCondition_gacksung] — tekst] 어금니 보트 센터 해결사 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11007_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Molar Boatworks Fixer Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Fikser Stoczni Trzonowiec)
449. [Tożsamości i pasywki (wspólne / dodatkowe) [11206_getCondition_normal] — tekst] 남부 츠바이 협회 4과 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11206_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei South Section 4 Gregor
   PL: Pozyskaj: Gregor (Południowa Sekcja 4 Stowarzyszenia Zwei)
450. [Tożsamości i pasywki (wspólne / dodatkowe) [11206_getCondition_gacksung] — tekst] 남부 츠바이 협회 4과 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11206_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei South Section 4 Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Południowa Sekcja 4 Stowarzyszenia Zwei)
451. [Tożsamości i pasywki (wspólne / dodatkowe) [10205_getCondition_normal] — tekst] 남부 츠바이 협회 4과 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10205_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei South Section 4 Faust
   PL: Pozyskaj: Faust (Południowa Sekcja 4 Stowarzyszenia Zwei)
452. [Tożsamości i pasywki (wspólne / dodatkowe) [10205_getCondition_gacksung] — tekst] 남부 츠바이 협회 4과 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10205_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei South Section 4 Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Południowa Sekcja 4 Stowarzyszenia Zwei)
453. [Tożsamości i pasywki (wspólne / dodatkowe) [10405_getCondition_normal] — tekst] W사 3등급 정리 요원 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10405_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L3 Cleanup Agent Ryōshū
   PL: Pozyskaj: Ryōshū (Agent porządkowy 3. poziomu W Corp.)
454. [Tożsamości i pasywki (wspólne / dodatkowe) [10405_getCondition_gacksung] — tekst] W사 3등급 정리 요원 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10405_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L3 Cleanup Agent Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Agent porządkowy 3. poziomu W Corp.)
455. [Tożsamości i pasywki (wspólne / dodatkowe) [10606_getCondition_normal] — tekst] W사 2등급 정리 요원 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10606_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L2 Cleanup Agent Hong Lu
   PL: Pozyskaj: Hong Lu (Agent porządkowy 2. poziomu W Corp.)
456. [Tożsamości i pasywki (wspólne / dodatkowe) [10606_getCondition_gacksung] — tekst] W사 2등급 정리 요원 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10606_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L2 Cleanup Agent Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Agent porządkowy 2. poziomu W Corp.)
457. [Tożsamości i pasywki (wspólne / dodatkowe) [10206_getCondition_normal] — tekst] 남부 세븐 협회 4과 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10206_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Seven South Section 4 Faust
   PL: Pozyskaj: Faust (Południowa Sekcja 4 Stowarzyszenia Seven)
458. [Tożsamości i pasywki (wspólne / dodatkowe) [10206_getCondition_gacksung] — tekst] 남부 세븐 협회 4과 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10206_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Seven South Section 4 Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Południowa Sekcja 4 Stowarzyszenia Seven)
459. [Tożsamości i pasywki (wspólne / dodatkowe) [10706_getCondition_normal] — tekst] 남부 세븐 협회 4과 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10706_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Seven South Section 4 Heathcliff
   PL: Pozyskaj: Heathcliff (Południowa Sekcja 4 Stowarzyszenia Seven)
460. [Tożsamości i pasywki (wspólne / dodatkowe) [10706_getCondition_gacksung] — tekst] 남부 세븐 협회 4과 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10706_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Seven South Section 4 Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Południowa Sekcja 4 Stowarzyszenia Seven)
461. [Tożsamości i pasywki (wspólne / dodatkowe) [10105_getCondition_normal] — tekst] 어금니 사무소 해결사 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10105_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Molar Office Fixer Yi Sang
   PL: Pozyskaj: Yi Sang (Fikser Biura Trzonowiec)
462. [Tożsamości i pasywki (wspólne / dodatkowe) [10105_getCondition_gacksung] — tekst] 어금니 사무소 해결사 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10105_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Molar Office Fixer Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Fikser Biura Trzonowiec)
463. [Tożsamości i pasywki (wspólne / dodatkowe) [11105_getCondition_normal] — tekst] 어금니 사무소 해결사 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11105_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Molar Office Fixer Outis
   PL: Pozyskaj: Outis (Fikser Biura Trzonowiec)
464. [Tożsamości i pasywki (wspólne / dodatkowe) [11105_getCondition_gacksung] — tekst] 어금니 사무소 해결사 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11105_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Molar Office Fixer Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Fikser Biura Trzonowiec)
465. [Tożsamości i pasywki (wspólne / dodatkowe) [10907_getCondition_normal] — tekst] 남부 디에치 협회 4과 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10907_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dieci South Section 4 Rodion
   PL: Pozyskaj: Rodion (Południowa Sekcja 4 Stowarzyszenia Dieci)
466. [Tożsamości i pasywki (wspólne / dodatkowe) [10907_getCondition_gacksung] — tekst] 남부 디에치 협회 4과 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10907_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dieci South Section 4 Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Południowa Sekcja 4 Stowarzyszenia Dieci)
467. [Tożsamości i pasywki (wspólne / dodatkowe) [10207_getCondition_normal] — tekst] 로보토미 E.G.O::후회 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10207_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Regret Faust
   PL: Pozyskaj: Faust (Lobotomy E.G.O::Żal)
468. [Tożsamości i pasywki (wspólne / dodatkowe) [10207_getCondition_gacksung] — tekst] 로보토미 E.G.O::후회 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10207_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Regret Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Lobotomy E.G.O::Żal)
469. [Tożsamości i pasywki (wspólne / dodatkowe) [10607_getCondition_normal] — tekst] 갈고리 사무소 해결사 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10607_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Hook Office Fixer Hong Lu
   PL: Pozyskaj: Hong Lu (Fikser Biura Hak)
470. [Tożsamości i pasywki (wspólne / dodatkowe) [10607_getCondition_gacksung] — tekst] 갈고리 사무소 해결사 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10607_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Hook Office Fixer Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Fikser Biura Hak)
471. [Tożsamości i pasywki (wspólne / dodatkowe) [10106_getCondition_normal] — tekst] W사 3등급 정리 요원 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10106_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L3 Cleanup Agent Yi Sang
   PL: Pozyskaj: Yi Sang (Agent porządkowy 3. poziomu W Corp.)
472. [Tożsamości i pasywki (wspólne / dodatkowe) [10106_getCondition_gacksung] — tekst] W사 3등급 정리 요원 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10106_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L3 Cleanup Agent Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Agent porządkowy 3. poziomu W Corp.)
473. [Tożsamości i pasywki (wspólne / dodatkowe) [11207_getCondition_normal] — tekst] 쌍갈고리 해적단 부선장 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11207_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Twinhook Pirates First Mate Gregor
   PL: Pozyskaj: Gregor (Zastępca kapitana Piratów Dwóch Haków)
474. [Tożsamości i pasywki (wspólne / dodatkowe) [11207_getCondition_gacksung] — tekst] 쌍갈고리 해적단 부선장 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11207_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Twinhook Pirates First Mate Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Zastępca kapitana Piratów Dwóch Haków)
475. [Tożsamości i pasywki (wspólne / dodatkowe) [10406_getCondition_normal] — tekst] LCCB 대리 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10406_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCCB Assistant Manager Ryōshū
   PL: Pozyskaj: Ryōshū (Zastępca kierownika LCCB)
476. [Tożsamości i pasywki (wspólne / dodatkowe) [10406_getCondition_gacksung] — tekst] LCCB 대리 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10406_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCCB Assistant Manager Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Zastępca kierownika LCCB)
477. [Tożsamości i pasywki (wspólne / dodatkowe) [10306_getCondition_normal] — tekst] 중지 작은 아우 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10306_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Middle Little Sister Don Quixote
   PL: Pozyskaj: Don Quixote (Młodsza Siostra Środkowego Palca)
478. [Tożsamości i pasywki (wspólne / dodatkowe) [10306_getCondition_gacksung] — tekst] 중지 작은 아우 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10306_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Middle Little Sister Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Młodsza Siostra Środkowego Palca)
479. [Tożsamości i pasywki (wspólne / dodatkowe) [10507_getCondition_normal] — tekst] 중지 작은 아우 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10507_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Middle Little Brother Meursault
   PL: Pozyskaj: Meursault (Młodszy Brat Środkowego Palca)
480. [Tożsamości i pasywki (wspólne / dodatkowe) [10507_getCondition_gacksung] — tekst] 중지 작은 아우 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10507_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Middle Little Brother Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Młodszy Brat Środkowego Palca)
481. [Tożsamości i pasywki (wspólne / dodatkowe) [10707_getCondition_normal] — tekst] 피쿼드호 작살잡이 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10707_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Pequod Harpooneer Heathcliff
   PL: Pozyskaj: Heathcliff (Harpunnik Pequoda)
482. [Tożsamości i pasywki (wspólne / dodatkowe) [10707_getCondition_gacksung] — tekst] 피쿼드호 작살잡이 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10707_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Pequod Harpooneer Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Harpunnik Pequoda)
483. [Tożsamości i pasywki (wspólne / dodatkowe) [10107_getCondition_normal] — tekst] 피쿼드호 일등 항해사 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10107_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Pequod First Mate Yi Sang
   PL: Pozyskaj: Yi Sang (Pierwszy oficer Pequoda)
484. [Tożsamości i pasywki (wspólne / dodatkowe) [10107_getCondition_gacksung] — tekst] 피쿼드호 일등 항해사 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10107_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Pequod First Mate Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Pierwszy oficer Pequoda)
485. [Tożsamości i pasywki (wspólne / dodatkowe) [11008_getCondition_normal] — tekst] 남부 섕크 협회 4과 부장 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11008_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq South Section 4 Director Sinclair
   PL: Pozyskaj: Sinclair (Dyrektor Południowej Sekcji 4 Stowarzyszenia Cinq)
486. [Tożsamości i pasywki (wspólne / dodatkowe) [11008_getCondition_gacksung] — tekst] 남부 섕크 협회 4과 부장 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11008_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq South Section 4 Director Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Dyrektor Południowej Sekcji 4 Stowarzyszenia Cinq)
487. [Tożsamości i pasywki (wspólne / dodatkowe) [11106_getCondition_normal] — tekst] 남부 섕크 협회 4과 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11106_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq South Section 4 Outis
   PL: Pozyskaj: Outis (Południowa Sekcja 4 Stowarzyszenia Cinq)
488. [Tożsamości i pasywki (wspólne / dodatkowe) [11106_getCondition_gacksung] — tekst] 남부 섕크 협회 4과 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11106_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq South Section 4 Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Południowa Sekcja 4 Stowarzyszenia Cinq)
489. [Tożsamości i pasywki (wspólne / dodatkowe) [11107_getCondition_normal] — tekst] 로보토미 E.G.O::마탄 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11107_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Magic Bullet Outis
   PL: Pozyskaj: Outis (Lobotomy E.G.O::Zaczarowana Kula)
490. [Tożsamości i pasywki (wspólne / dodatkowe) [11107_getCondition_gacksung] — tekst] 로보토미 E.G.O::마탄 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11107_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Magic Bullet Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Lobotomy E.G.O::Zaczarowana Kula)
491. [Tożsamości i pasywki (wspólne / dodatkowe) [10307_getCondition_normal] — tekst] 로보토미 E.G.O::초롱 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10307_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Lantern Don Quixote
   PL: Pozyskaj: Don Quixote (Lobotomy E.G.O::Latarnia)
492. [Tożsamości i pasywki (wspólne / dodatkowe) [10307_getCondition_gacksung] — tekst] 로보토미 E.G.O::초롱 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10307_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Lantern Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Lobotomy E.G.O::Latarnia)
493. [Tożsamości i pasywki (wspólne / dodatkowe) [10608_getCondition_normal] — tekst] 남부 디에치 협회 4과 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10608_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dieci South Section 4 Hong Lu
   PL: Pozyskaj: Hong Lu (Południowa Sekcja 4 Stowarzyszenia Dieci)
494. [Tożsamości i pasywki (wspólne / dodatkowe) [10608_getCondition_gacksung] — tekst] 남부 디에치 협회 4과 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10608_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dieci South Section 4 Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Południowa Sekcja 4 Stowarzyszenia Dieci)
495. [Tożsamości i pasywki (wspólne / dodatkowe) [10108_getCondition_normal] — tekst] 남부 디에치 협회 4과 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10108_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dieci South Section 4 Yi Sang
   PL: Pozyskaj: Yi Sang (Południowa Sekcja 4 Stowarzyszenia Dieci)
496. [Tożsamości i pasywki (wspólne / dodatkowe) [10108_getCondition_gacksung] — tekst] 남부 디에치 협회 4과 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10108_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dieci South Section 4 Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Południowa Sekcja 4 Stowarzyszenia Dieci)
497. [Tożsamości i pasywki (wspólne / dodatkowe) [10808_getCondition_normal] — tekst] 피쿼드호 선장 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10808_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Pequod Captain Ishmael
   PL: Pozyskaj: Ishmael (Kapitan Pequoda)
498. [Tożsamości i pasywki (wspólne / dodatkowe) [10808_getCondition_gacksung] — tekst] 피쿼드호 선장 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10808_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Pequod Captain Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Kapitan Pequoda)
499. [Tożsamości i pasywki (wspólne / dodatkowe) [10508_getCondition_normal] — tekst] 검계 우두머리 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10508_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Mentor Meursault
   PL: Pozyskaj: Meursault (Przywódca Rodu Ostrza)
500. [Tożsamości i pasywki (wspólne / dodatkowe) [10508_getCondition_gacksung] — tekst] 검계 우두머리 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10508_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Mentor Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Przywódca Rodu Ostrza)
501. [Tożsamości i pasywki (wspólne / dodatkowe) [10208_getCondition_normal] — tekst] 검계 살수 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10208_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Salsu Faust
   PL: Pozyskaj: Faust (Zabójca Rodu Ostrza)
502. [Tożsamości i pasywki (wspólne / dodatkowe) [10208_getCondition_gacksung] — tekst] 검계 살수 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10208_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Salsu Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Zabójca Rodu Ostrza)
503. [Tożsamości i pasywki (wspólne / dodatkowe) [11208_getCondition_normal] — tekst] 흑운회 부조장 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11208_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Clan Captain Gregor
   PL: Pozyskaj: Gregor (Wicedowódca Klanu Kurokumo)
504. [Tożsamości i pasywki (wspólne / dodatkowe) [11208_getCondition_gacksung] — tekst] 흑운회 부조장 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11208_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Clan Captain Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Wicedowódca Klanu Kurokumo)
505. [Tożsamości i pasywki (wspólne / dodatkowe) [10308_getCondition_normal] — tekst] 검계 살수 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10308_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade Lineage Salsu Don Quixote
   PL: Pozyskaj: Don Quixote (Zabójca Rodu Ostrza)
506. [Tożsamości i pasywki (wspólne / dodatkowe) [10308_getCondition_gacksung] — tekst] 검계 살수 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10308_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade Lineage Salsu Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Zabójca Rodu Ostrza)
507. [Tożsamości i pasywki (wspólne / dodatkowe) [10908_getCondition_normal] — tekst] 남부 리우 협회 4과 부장 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10908_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 4 Director Rodion
   PL: Pozyskaj: Rodion (Dyrektor Południowej Sekcji 4 Stowarzyszenia Liu)
508. [Tożsamości i pasywki (wspólne / dodatkowe) [10908_getCondition_gacksung] — tekst] 남부 리우 협회 4과 부장 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10908_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 4 Director Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Dyrektor Południowej Sekcji 4 Stowarzyszenia Liu)
509. [Tożsamości i pasywki (wspólne / dodatkowe) [10407_getCondition_normal] — tekst] 남부 리우 협회 4과 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10407_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 4 Ryōshū
   PL: Pozyskaj: Ryōshū (Południowa Sekcja 4 Stowarzyszenia Liu)
510. [Tożsamości i pasywki (wspólne / dodatkowe) [10407_getCondition_gacksung] — tekst] 남부 리우 협회 4과 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10407_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 4 Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Południowa Sekcja 4 Stowarzyszenia Liu)
511. [Tożsamości i pasywki (wspólne / dodatkowe) [10708_getCondition_normal] — tekst] 남부 외우피 협회 3과 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10708_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Öufi South Section 3 Heathcliff
   PL: Pozyskaj: Heathcliff (Południowa Sekcja 3 Stowarzyszenia Öufi)
512. [Tożsamości i pasywki (wspólne / dodatkowe) [10708_getCondition_gacksung] — tekst] 남부 외우피 협회 3과 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10708_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Öufi South Section 3 Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Południowa Sekcja 3 Stowarzyszenia Öufi)
513. [Tożsamości i pasywki (wspólne / dodatkowe) [11108_getCondition_normal] — tekst] 워더링하이츠 치프 버틀러 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11108_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Wuthering Heights Chief Butler Outis
   PL: Pozyskaj: Outis (Chief Butler Wuthering Heights)
514. [Tożsamości i pasywki (wspólne / dodatkowe) [11108_getCondition_gacksung] — tekst] 워더링하이츠 치프 버틀러 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11108_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wuthering Heights Chief Butler Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Chief Butler Wuthering Heights)
515. [Tożsamości i pasywki (wspólne / dodatkowe) [10509_getCondition_normal] — tekst] 데드레빗츠 보스 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10509_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dead Rabbits Boss Meursault
   PL: Pozyskaj: Meursault (Szef Dead Rabbits)
516. [Tożsamości i pasywki (wspólne / dodatkowe) [10509_getCondition_gacksung] — tekst] 데드레빗츠 보스 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10509_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dead Rabbits Boss Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Szef Dead Rabbits)
517. [Tożsamości i pasywki (wspólne / dodatkowe) [11209_getCondition_normal] — tekst] 에드가 가문 승계자 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11209_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Edgar Family Heir Gregor
   PL: Pozyskaj: Gregor (Dziedzic Rodu Edgarów)
518. [Tożsamości i pasywki (wspólne / dodatkowe) [11209_getCondition_gacksung] — tekst] 에드가 가문 승계자 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11209_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Edgar Family Heir Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Dziedzic Rodu Edgarów)
519. [Tożsamości i pasywki (wspólne / dodatkowe) [10209_getCondition_normal] — tekst] 워더링하이츠 버틀러 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10209_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Wuthering Heights Butler Faust
   PL: Pozyskaj: Faust (Butler Wuthering Heights)
520. [Tożsamości i pasywki (wspólne / dodatkowe) [10209_getCondition_gacksung] — tekst] 워더링하이츠 버틀러 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10209_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wuthering Heights Butler Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Butler Wuthering Heights)
521. [Tożsamości i pasywki (wspólne / dodatkowe) [10408_getCondition_normal] — tekst] 에드가 가문 치프 버틀러 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10408_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Edgar Family Chief Butler Ryōshū
   PL: Pozyskaj: Ryōshū (Chief Butler Rodu Edgarów)
522. [Tożsamości i pasywki (wspólne / dodatkowe) [10408_getCondition_gacksung] — tekst] 에드가 가문 치프 버틀러 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10408_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Edgar Family Chief Butler Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Chief Butler Rodu Edgarów)
523. [Tożsamości i pasywki (wspólne / dodatkowe) [10809_getCondition_normal] — tekst] 에드가 가문 버틀러 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10809_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Edgar Family Butler Ishmael
   PL: Pozyskaj: Ishmael (Butler Rodu Edgarów)
524. [Tożsamości i pasywki (wspólne / dodatkowe) [10809_getCondition_gacksung] — tekst] 에드가 가문 버틀러 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10809_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Edgar Family Butler Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Butler Rodu Edgarów)
525. [Tożsamości i pasywki (wspólne / dodatkowe) [11009_getCondition_normal] — tekst] 새벽 사무소 해결사 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11009_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dawn Office Fixer Sinclair
   PL: Pozyskaj: Sinclair (Fikser Biura Jutrzenka)
526. [Tożsamości i pasywki (wspólne / dodatkowe) [11009_getCondition_gacksung] — tekst] 새벽 사무소 해결사 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11009_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dawn Office Fixer Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Fikser Biura Jutrzenka)
527. [Tożsamości i pasywki (wspólne / dodatkowe) [10109_getCondition_normal] — tekst] 약지 점묘파 스튜던트 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10109_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Ring Pointillist Student Yi Sang
   PL: Pozyskaj: Yi Sang (Student pointylizmu Serdecznego Palca)
528. [Tożsamości i pasywki (wspólne / dodatkowe) [10109_getCondition_gacksung] — tekst] 약지 점묘파 스튜던트 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10109_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Ring Pointillist Student Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Student pointylizmu Serdecznego Palca)
529. [Tożsamości i pasywki (wspólne / dodatkowe) [11109_getCondition_normal] — tekst] 약지 점묘파 스튜던트 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11109_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Ring Pointillist Student Outis
   PL: Pozyskaj: Outis (Student pointylizmu Serdecznego Palca)
530. [Tożsamości i pasywki (wspólne / dodatkowe) [11109_getCondition_gacksung] — tekst] 약지 점묘파 스튜던트 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11109_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Ring Pointillist Student Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Student pointylizmu Serdecznego Palca)
531. [Tożsamości i pasywki (wspólne / dodatkowe) [10609_getCondition_normal] — tekst] 20구 유로지비 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10609_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire District 20 Yurodivy Hong Lu
   PL: Pozyskaj: Hong Lu (Jurodiwy z Dystryktu 20)
532. [Tożsamości i pasywki (wspólne / dodatkowe) [10609_getCondition_gacksung] — tekst] 20구 유로지비 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10609_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie District 20 Yurodivy Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Jurodiwy z Dystryktu 20)
533. [Tożsamości i pasywki (wspólne / dodatkowe) [10409_getCondition_normal] — tekst] 20구 유로지비 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10409_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire District 20 Yurodivy Ryōshū
   PL: Pozyskaj: Ryōshū (Jurodiwy z Dystryktu 20)
534. [Tożsamości i pasywki (wspólne / dodatkowe) [10409_getCondition_gacksung] — tekst] 20구 유로지비 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10409_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie District 20 Yurodivy Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Jurodiwy z Dystryktu 20)
535. [Tożsamości i pasywki (wspólne / dodatkowe) [10309_getCondition_normal] — tekst] T사 3등급 징수직 직원 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10309_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire T Corp. Class 3 Collection Staff Don Quixote
   PL: Pozyskaj: Don Quixote (Poborca 3. klasy T Corp.)
536. [Tożsamości i pasywki (wspólne / dodatkowe) [10309_getCondition_gacksung] — tekst] T사 3등급 징수직 직원 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10309_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie T Corp. Class 3 Collection Staff Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Poborca 3. klasy T Corp.)
537. [Tożsamości i pasywki (wspólne / dodatkowe) [10909_getCondition_normal] — tekst] T사 2등급 징수직 직원 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10909_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire T Corp. Class 2 Collection Staff Rodion
   PL: Pozyskaj: Rodion (Poborca 2. klasy T Corp.)
538. [Tożsamości i pasywki (wspólne / dodatkowe) [10909_getCondition_gacksung] — tekst] T사 2등급 징수직 직원 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10909_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie T Corp. Class 2 Collection Staff Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Poborca 2. klasy T Corp.)
539. [Tożsamości i pasywki (wspólne / dodatkowe) [10510_getCondition_normal] — tekst] 남부 디에치 협회 4과 부장 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10510_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dieci South Section 4 Director Meursault
   PL: Pozyskaj: Meursault (Dyrektor Południowej Sekcji 4 Stowarzyszenia Dieci)
540. [Tożsamości i pasywki (wspólne / dodatkowe) [10510_getCondition_gacksung] — tekst] 남부 디에치 협회 4과 부장 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10510_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dieci South Section 4 Director Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Dyrektor Południowej Sekcji 4 Stowarzyszenia Dieci)
541. [Tożsamości i pasywki (wspólne / dodatkowe) [11110_getCondition_normal] — tekst] W사 3등급 정리 요원 팀장 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11110_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. Cleanup Captain Outis
   PL: Pozyskaj: Outis (Szef porządkowych 3. poziomu W Corp.)
542. [Tożsamości i pasywki (wspólne / dodatkowe) [11110_getCondition_gacksung] — tekst] W사 3등급 정리 요원 팀장 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11110_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L3 Cleanup Captain Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Szef porządkowych 3. poziomu W Corp.)
543. [Tożsamości i pasywki (wspólne / dodatkowe) [10210_getCondition_normal] — tekst] 멀티크랙 사무소 대표 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10210_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire MultiCrack Office Rep Faust
   PL: Pozyskaj: Faust (Szef Biura MultiCrack)
544. [Tożsamości i pasywki (wspólne / dodatkowe) [10210_getCondition_gacksung] — tekst] 멀티크랙 사무소 대표 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10210_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie MultiCrack Office Rep Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Szef Biura MultiCrack)
545. [Tożsamości i pasywki (wspólne / dodatkowe) [10709_getCondition_normal] — tekst] 멀티크랙 사무소 해결사 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10709_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire MultiCrack Office Fixer Heathcliff
   PL: Pozyskaj: Heathcliff (Fikser Biura MultiCrack)
546. [Tożsamości i pasywki (wspólne / dodatkowe) [10709_getCondition_gacksung] — tekst] 멀티크랙 사무소 해결사 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10709_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie MultiCrack Office Fixer Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Fikser Biura MultiCrack)
547. [Tożsamości i pasywki (wspólne / dodatkowe) [10710_getCondition_normal] — tekst] 와일드헌트 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10710_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Wild Hunt Heathcliff
   PL: Pozyskaj: Heathcliff (Wild Hunt)
548. [Tożsamości i pasywki (wspólne / dodatkowe) [10710_getCondition_gacksung] — tekst] 와일드헌트 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10710_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wild Hunt Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Wild Hunt)
549. [Tożsamości i pasywki (wspólne / dodatkowe) [10110_getCondition_normal] — tekst] 로보토미 E.G.O::엄숙한 애도 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10110_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Solemn Lament Yi Sang
   PL: Pozyskaj: Yi Sang (Lobotomy E.G.O::Uroczysta Żałoba)
550. [Tożsamości i pasywki (wspólne / dodatkowe) [10110_getCondition_gacksung] — tekst] 로보토미 E.G.O::엄숙한 애도 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10110_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Solemn Lament Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Lobotomy E.G.O::Uroczysta Żałoba)
551. [Tożsamości i pasywki (wspólne / dodatkowe) [10410_getCondition_normal] — tekst] 로보토미 E.G.O::적안・참회 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10410_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Red Eyes & Penitence Ryōshū
   PL: Pozyskaj: Ryōshū (Lobotomy E.G.O::Czerwone Oczy i Skrucha)
552. [Tożsamości i pasywki (wspólne / dodatkowe) [10410_getCondition_gacksung] — tekst] 로보토미 E.G.O::적안・참회 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10410_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Red Eyes & Penitence Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Lobotomy E.G.O::Czerwone Oczy i Skrucha)
553. [Tożsamości i pasywki (wspólne / dodatkowe) [10910_getCondition_normal] — tekst] 북부 제뱌찌 협회 3과 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10910_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Devyat' North Section 3 Rodion
   PL: Pozyskaj: Rodion (Północna Sekcja 3 Stowarzyszenia Devyat')
554. [Tożsamości i pasywki (wspólne / dodatkowe) [10910_getCondition_gacksung] — tekst] 북부 제뱌찌 협회 3과 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10910_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Devyat' North Section 3 Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Północna Sekcja 3 Stowarzyszenia Devyat')
555. [Tożsamości i pasywki (wspólne / dodatkowe) [10810_getCondition_normal] — tekst] 서부 츠바이 협회 3과 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10810_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei West Section 3 Ishmael
   PL: Pozyskaj: Ishmael (Zachodnia Sekcja 3 Stowarzyszenia Zwei)
556. [Tożsamości i pasywki (wspólne / dodatkowe) [10810_getCondition_gacksung] — tekst] 서부 츠바이 협회 3과 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10810_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei West Section 3 Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Zachodnia Sekcja 3 Stowarzyszenia Zwei)
557. [Tożsamości i pasywki (wspólne / dodatkowe) [10511_getCondition_normal] — tekst] 서부 섕크 협회 3과 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10511_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq West Section 3 Meursault
   PL: Pozyskaj: Meursault (Zachodnia Sekcja 3 Stowarzyszenia Cinq)
558. [Tożsamości i pasywki (wspólne / dodatkowe) [10511_getCondition_gacksung] — tekst] 서부 섕크 협회 3과 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10511_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq West Section 3 Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Zachodnia Sekcja 3 Stowarzyszenia Cinq)
559. [Tożsamości i pasywki (wspólne / dodatkowe) [11010_getCondition_normal] — tekst] 서부 츠바이 협회 3과 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11010_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Zwei West Section 3 Sinclair
   PL: Pozyskaj: Sinclair (Zachodnia Sekcja 3 Stowarzyszenia Zwei)
560. [Tożsamości i pasywki (wspólne / dodatkowe) [11010_getCondition_gacksung] — tekst] 서부 츠바이 협회 3과 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11010_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Zwei West Section 3 Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Zachodnia Sekcja 3 Stowarzyszenia Zwei)
561. [Tożsamości i pasywki (wspólne / dodatkowe) [11111_getCondition_normal] — tekst] 라만차랜드 이발사 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11111_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Barber of La Manchaland Outis
   PL: Pozyskaj: Outis (Balwierz La Manchalandu)
562. [Tożsamości i pasywki (wspólne / dodatkowe) [11111_getCondition_gacksung] — tekst] 라만차랜드 이발사 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11111_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Barber of La Manchaland Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Balwierz La Manchalandu)
563. [Tożsamości i pasywki (wspólne / dodatkowe) [10610_getCondition_normal] — tekst] 송곳니 사냥 사무소 해결사 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10610_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Fanghunt Office Fixer Hong Lu
   PL: Pozyskaj: Hong Lu (Fikser Biura Łowców Kłów)
564. [Tożsamości i pasywki (wspólne / dodatkowe) [10610_getCondition_gacksung] — tekst] 송곳니 사냥 사무소 해결사 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10610_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Fanghunt Office Fixer Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Fikser Biura Łowców Kłów)
565. [Tożsamości i pasywki (wspólne / dodatkowe) [11210_getCondition_normal] — tekst] 라만차랜드 신부 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11210_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Priest of La Manchaland Gregor
   PL: Pozyskaj: Gregor (Proboszcz La Manchalandu)
566. [Tożsamości i pasywki (wspólne / dodatkowe) [11210_getCondition_gacksung] — tekst] 라만차랜드 신부 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11210_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Priest of La Manchaland Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Proboszcz La Manchalandu)
567. [Tożsamości i pasywki (wspólne / dodatkowe) [10911_getCondition_normal] — tekst] 라만차랜드 공주 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10911_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Princess of La Manchaland Rodion
   PL: Pozyskaj: Rodion (Księżniczka La Manchalandu)
568. [Tożsamości i pasywki (wspólne / dodatkowe) [10911_getCondition_gacksung] — tekst] 라만차랜드 공주 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10911_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Princess of La Manchaland Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Księżniczka La Manchalandu)
569. [Tożsamości i pasywki (wspólne / dodatkowe) [11011_getCondition_normal] — tekst] 북부 제뱌찌 협회 3과 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11011_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Devyat' North Section 3 Sinclair
   PL: Pozyskaj: Sinclair (Północna Sekcja 3 Stowarzyszenia Devyat')
570. [Tożsamości i pasywki (wspólne / dodatkowe) [11011_getCondition_gacksung] — tekst] 북부 제뱌찌 협회 3과 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11011_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Devyat' North Section 3 Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Północna Sekcja 3 Stowarzyszenia Devyat')
571. [Tożsamości i pasywki (wspólne / dodatkowe) [10310_getCondition_normal] — tekst] 라만차랜드 실장 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10310_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire the Manager of La Manchaland Don Quixote
   PL: Pozyskaj: Don Quixote (Zarządca La Manchalandu)
572. [Tożsamości i pasywki (wspólne / dodatkowe) [10310_getCondition_gacksung] — tekst] 라만차랜드 실장 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10310_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Manager of La Manchaland Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Zarządca La Manchalandu)
573. [Tożsamości i pasywki (wspólne / dodatkowe) [10611_getCondition_normal] — tekst] 마침표 사무소 대표 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10611_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Full-Stop Office Rep Hong Lu
   PL: Pozyskaj: Hong Lu (Szef Biura Kropka)
574. [Tożsamości i pasywki (wspólne / dodatkowe) [10611_getCondition_gacksung] — tekst] 마침표 사무소 대표 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10611_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Full-Stop Office Rep Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Szef Biura Kropka)
575. [Tożsamości i pasywki (wspólne / dodatkowe) [10711_getCondition_normal] — tekst] 마침표 사무소 해결사 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10711_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Full-Stop Office Fixer Heathcliff
   PL: Pozyskaj: Heathcliff (Fikser Biura Kropka)
576. [Tożsamości i pasywki (wspólne / dodatkowe) [10711_getCondition_gacksung] — tekst] 마침표 사무소 해결사 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10711_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Full-Stop Office Fixer Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Fikser Biura Kropka)
577. [Tożsamości i pasywki (wspólne / dodatkowe) [10211_getCondition_normal] — tekst] LCE E.G.O::홍염살 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10211_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCE E.G.O::Ardor Blossom Star Faust
   PL: Pozyskaj: Faust (LCE E.G.O::Gwiazda Płomiennego Kwiatu)
578. [Tożsamości i pasywki (wspólne / dodatkowe) [10211_getCondition_gacksung] — tekst] LCE E.G.O::홍염살 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10211_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCE E.G.O::Ardor Blossom Star Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (LCE E.G.O::Gwiazda Płomiennego Kwiatu)
579. [Tożsamości i pasywki (wspólne / dodatkowe) [10111_getCondition_normal] — tekst] LCE E.G.O::초롱 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10111_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCE E.G.O::Lantern Yi Sang
   PL: Pozyskaj: Yi Sang (LCE E.G.O::Latarnia)
580. [Tożsamości i pasywki (wspólne / dodatkowe) [10111_getCondition_gacksung] — tekst] LCE E.G.O::초롱 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10111_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCE E.G.O::Lantern Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (LCE E.G.O::Latarnia)
581. [Tożsamości i pasywki (wspólne / dodatkowe) [10811_getCondition_normal] — tekst] 흑운회 부조장 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10811_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Clan Captain Ishmael
   PL: Pozyskaj: Ishmael (Wicedowódca Klanu Kurokumo)
582. [Tożsamości i pasywki (wspólne / dodatkowe) [10811_getCondition_gacksung] — tekst] 흑운회 부조장 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10811_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Clan Captain Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Wicedowódca Klanu Kurokumo)
583. [Tożsamości i pasywki (wspólne / dodatkowe) [10712_getCondition_normal] — tekst] 흑운회 와카슈 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10712_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Kurokumo Clan Wakashu Heathcliff
   PL: Pozyskaj: Heathcliff (Wakashu Klanu Kurokumo)
584. [Tożsamości i pasywki (wspólne / dodatkowe) [10712_getCondition_gacksung] — tekst] 흑운회 와카슈 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10712_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Kurokumo Clan Wakashu Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Wakashu Klanu Kurokumo)
585. [Tożsamości i pasywki (wspólne / dodatkowe) [10112_getCondition_normal] — tekst] 남부 리우 협회 3과 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10112_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Liu South Section 3 Yi Sang
   PL: Pozyskaj: Yi Sang (Południowa Sekcja 3 Stowarzyszenia Liu)
586. [Tożsamości i pasywki (wspólne / dodatkowe) [10112_getCondition_gacksung] — tekst] 남부 리우 협회 3과 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10112_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Liu South Section 3 Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Południowa Sekcja 3 Stowarzyszenia Liu)
587. [Tożsamości i pasywki (wspólne / dodatkowe) [10311_getCondition_normal] — tekst] 동부 섕크 협회 3과 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10311_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq East Section 3 Don Quixote
   PL: Pozyskaj: Don Quixote (Wschodnia Sekcja 3 Stowarzyszenia Cinq)
588. [Tożsamości i pasywki (wspólne / dodatkowe) [10311_getCondition_gacksung] — tekst] 동부 섕크 협회 3과 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10311_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq East Section 3 Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Wschodnia Sekcja 3 Stowarzyszenia Cinq)
589. [Tożsamości i pasywki (wspólne / dodatkowe) [11211_getCondition_normal] — tekst] 불주먹 사무소 생존자 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11211_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Firefist Office Survivor Gregor
   PL: Pozyskaj: Gregor (Ocalały z Biura Ognista Pięść)
590. [Tożsamości i pasywki (wspólne / dodatkowe) [11211_getCondition_gacksung] — tekst] 불주먹 사무소 생존자 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11211_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Firefist Office Survivor Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Ocalały z Biura Ognista Pięść)
591. [Tożsamości i pasywki (wspólne / dodatkowe) [11112_getCondition_normal] — tekst] 흑수 - 묘 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11112_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Mao Branch Outis
   PL: Pozyskaj: Outis (Wataha Heishou - Gałąź Mao)
592. [Tożsamości i pasywki (wspólne / dodatkowe) [11112_getCondition_gacksung] — tekst] 흑수 - 묘 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11112_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Mao Branch Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Wataha Heishou - Gałąź Mao)
593. [Tożsamości i pasywki (wspólne / dodatkowe) [10411_getCondition_normal] — tekst] 흑수 - 묘 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10411_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Mao Branch Ryōshū
   PL: Pozyskaj: Ryōshū (Wataha Heishou - Gałąź Mao)
594. [Tożsamości i pasywki (wspólne / dodatkowe) [10411_getCondition_gacksung] — tekst] 흑수 - 묘 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10411_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Mao Branch Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Wataha Heishou - Gałąź Mao)
595. [Tożsamości i pasywki (wspólne / dodatkowe) [11012_getCondition_normal] — tekst] 중지 작은 아우 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11012_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Middle Little Brother Sinclair
   PL: Pozyskaj: Sinclair (Młodszy Brat Środkowego Palca)
596. [Tożsamości i pasywki (wspólne / dodatkowe) [11012_getCondition_gacksung] — tekst] 중지 작은 아우 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11012_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Middle Little Brother Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Młodszy Brat Środkowego Palca)
597. [Tożsamości i pasywki (wspólne / dodatkowe) [10612_getCondition_normal] — tekst] R사 제 4무리 순록팀 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10612_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R Corp. 4th Pack Reindeer Hong Lu
   PL: Pozyskaj: Hong Lu (Zespół Reniferów 4. Stada R Corp.)
598. [Tożsamości i pasywki (wspólne / dodatkowe) [10612_getCondition_gacksung] — tekst] R사 제 4무리 순록팀 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10612_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R Corp. 4th Pack Reindeer Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Zespół Reniferów 4. Stada R Corp.)
599. [Tożsamości i pasywki (wspólne / dodatkowe) [11212_getCondition_normal] — tekst] 흑수 - 사 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11212_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Si Branch Gregor
   PL: Pozyskaj: Gregor (Wataha Heishou - Gałąź Si)
600. [Tożsamości i pasywki (wspólne / dodatkowe) [11212_getCondition_gacksung] — tekst] 흑수 - 사 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11212_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Si Branch Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Wataha Heishou - Gałąź Si)
601. [Tożsamości i pasywki (wspólne / dodatkowe) [10912_getCondition_normal] — tekst] 흑수 - 사 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10912_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Si Branch Rodion
   PL: Pozyskaj: Rodion (Wataha Heishou - Gałąź Si)
602. [Tożsamości i pasywki (wspólne / dodatkowe) [10912_getCondition_gacksung] — tekst] 흑수 - 사 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10912_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Si Branch Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Wataha Heishou - Gałąź Si)
603. [Tożsamości i pasywki (wspólne / dodatkowe) [10212_getCondition_normal] — tekst] 흑수 - 묘 필두 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10212_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Mao Branch Adept Faust
   PL: Pozyskaj: Faust (Wataha Heishou - Przodownik Gałęzi Mao)
604. [Tożsamości i pasywki (wspólne / dodatkowe) [10212_getCondition_gacksung] — tekst] 흑수 - 묘 필두 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10212_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Mao Branch Adept Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Wataha Heishou - Przodownik Gałęzi Mao)
605. [Tożsamości i pasywki (wspólne / dodatkowe) [10812_getCondition_normal] — tekst] 가주 후보 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10812_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Family Hierarch Candidate Ishmael
   PL: Pozyskaj: Ishmael (Kandydat na głowę rodu)
606. [Tożsamości i pasywki (wspólne / dodatkowe) [10812_getCondition_gacksung] — tekst] 가주 후보 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10812_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Family Hierarch Candidate Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Kandydat na głowę rodu)
607. [Tożsamości i pasywki (wspólne / dodatkowe) [10512_getCondition_normal] — tekst] 동부 엄지 카포IIII 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10512_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Thumb East Capo IIII Meursault
   PL: Pozyskaj: Meursault (Capo IIII Wschodniego Kciuka)
608. [Tożsamości i pasywki (wspólne / dodatkowe) [10512_getCondition_gacksung] — tekst] 동부 엄지 카포IIII 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10512_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Thumb East Capo IIII Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Capo IIII Wschodniego Kciuka)
609. [Tożsamości i pasywki (wspólne / dodatkowe) [11013_getCondition_normal] — tekst] 동부 엄지 솔다토II 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11013_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Thumb East Soldato II Sinclair
   PL: Pozyskaj: Sinclair (Soldato II Wschodniego Kciuka)
610. [Tożsamości i pasywki (wspólne / dodatkowe) [11013_getCondition_gacksung] — tekst] 동부 엄지 솔다토II 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11013_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Thumb East Soldato II Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Soldato II Wschodniego Kciuka)
611. [Tożsamości i pasywki (wspólne / dodatkowe) [10113_getCondition_normal] — tekst] N사 E.G.O::흉탄 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10113_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. E.G.O::Fell Bullet Yi Sang
   PL: Pozyskaj: Yi Sang (N Corp. E.G.O::Złowieszcza Kula)
612. [Tożsamości i pasywki (wspólne / dodatkowe) [10113_getCondition_gacksung] — tekst] N사 E.G.O::흉탄 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10113_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. E.G.O::Fell Bullet Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (N Corp. E.G.O::Złowieszcza Kula)
613. [Tożsamości i pasywki (wspólne / dodatkowe) [10312_getCondition_normal] — tekst] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10312_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::In the Name of Love and Hate Don Quixote
   PL: Pozyskaj: Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści)
614. [Tożsamości i pasywki (wspólne / dodatkowe) [10312_getCondition_gacksung] — tekst] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10312_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::In the Name of Love and Hate Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści)
615. [Tożsamości i pasywki (wspólne / dodatkowe) [10913_getCondition_normal] — tekst] 로보토미 E.G.O::눈물로 벼려낸 검 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10913_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::The Sword Sharpened with Tears Rodion
   PL: Pozyskaj: Rodion (Lobotomy E.G.O::Miecz Hartowany Łzami)
616. [Tożsamości i pasywki (wspólne / dodatkowe) [10913_getCondition_gacksung] — tekst] 로보토미 E.G.O::눈물로 벼려낸 검 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10913_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::The Sword Sharpened with Tears Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Lobotomy E.G.O::Miecz Hartowany Łzami)
617. [Tożsamości i pasywki (wspólne / dodatkowe) [11113_getCondition_normal] — tekst] T사 3등급 강력징수직 직원 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11113_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire T Corp. Class 3 VDCU Staff Outis
   PL: Pozyskaj: Outis (Poborca siłowy 3. klasy T Corp.)
618. [Tożsamości i pasywki (wspólne / dodatkowe) [11113_getCondition_gacksung] — tekst] T사 3등급 강력징수직 직원 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11113_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie T Corp. Class 3 VDCU Staff Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Poborca siłowy 3. klasy T Corp.)
619. [Tożsamości i pasywki (wspólne / dodatkowe) [10613_getCondition_normal] — tekst] 홍원 군주 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10613_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Lord of Hongyuan Hong Lu
   PL: Pozyskaj: Hong Lu (Władca Hongyuan)
620. [Tożsamości i pasywki (wspólne / dodatkowe) [10613_getCondition_gacksung] — tekst] 홍원 군주 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10613_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Lord of Hongyuan Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Władca Hongyuan)
621. [Tożsamości i pasywki (wspólne / dodatkowe) [10114_getCondition_normal] — tekst] 흑수 - 오 필두 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10114_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Wu Branch Adept Yi Sang
   PL: Pozyskaj: Yi Sang (Wataha Heishou - Przodownik Gałęzi Wu)
622. [Tożsamości i pasywki (wspólne / dodatkowe) [10114_getCondition_gacksung] — tekst] 흑수 - 오 필두 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10114_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Wu Branch Adept Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Wataha Heishou - Przodownik Gałęzi Wu)
623. [Tożsamości i pasywki (wspólne / dodatkowe) [11014_getCondition_normal] — tekst] 흑수 - 유 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11014_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - You Branch Sinclair
   PL: Pozyskaj: Sinclair (Wataha Heishou - Gałąź You)
624. [Tożsamości i pasywki (wspólne / dodatkowe) [11014_getCondition_gacksung] — tekst] 흑수 - 유 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11014_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - You Branch Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Wataha Heishou - Gałąź You)
625. [Tożsamości i pasywki (wspólne / dodatkowe) [10412_getCondition_normal] — tekst] N사 E.G.O::경멸, 경외 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10412_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire N Corp. E.G.O::Contempt, Awe Ryōshū
   PL: Pozyskaj: Ryōshū (N Corp. E.G.O::Pogarda, Bojaźń)
626. [Tożsamości i pasywki (wspólne / dodatkowe) [10412_getCondition_gacksung] — tekst] N사 E.G.O::경멸, 경외 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10412_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie N Corp. E.G.O::Contempt, Awe Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (N Corp. E.G.O::Pogarda, Bojaźń)
627. [Tożsamości i pasywki (wspólne / dodatkowe) [10213_getCondition_normal] — tekst] 동부 시 협회 3과 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10213_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Shi East Section 3 Faust
   PL: Pozyskaj: Faust (Wschodnia Sekcja 3 Stowarzyszenia Shi)
628. [Tożsamości i pasywki (wspólne / dodatkowe) [10213_getCondition_gacksung] — tekst] 동부 시 협회 3과 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10213_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Shi East Section 3 Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Wschodnia Sekcja 3 Stowarzyszenia Shi)
629. [Tożsamości i pasywki (wspólne / dodatkowe) [10513_getCondition_normal] — tekst] 라만차랜드 왕자 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10513_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Prince of La Manchaland Meursault
   PL: Pozyskaj: Meursault (Książę La Manchalandu)
630. [Tożsamości i pasywki (wspólne / dodatkowe) [10513_getCondition_gacksung] — tekst] 라만차랜드 왕자 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10513_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Prince of La Manchaland Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Książę La Manchalandu)
631. [Tożsamości i pasywki (wspólne / dodatkowe) [10713_getCondition_normal] — tekst] W사 4등급 정리 요원 - CCA 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10713_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire W Corp. L4 Cleanup Agent - CCA Heathcliff
   PL: Pozyskaj: Heathcliff (Agent porządkowy 4. poziomu W Corp. - CCA)
632. [Tożsamości i pasywki (wspólne / dodatkowe) [10713_getCondition_gacksung] — tekst] W사 4등급 정리 요원 - CCA 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10713_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie W Corp. L4 Cleanup Agent - CCA Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Agent porządkowy 4. poziomu W Corp. - CCA)
633. [Tożsamości i pasywki (wspólne / dodatkowe) [10813_getCondition_normal] — tekst] 정 사무소 대표 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10813_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Jeong's Office Rep Ishmael
   PL: Pozyskaj: Ishmael (Szef Biura Jeonga)
634. [Tożsamości i pasywki (wspólne / dodatkowe) [10813_getCondition_gacksung] — tekst] 정 사무소 대표 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10813_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Jeong's Office Rep Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Szef Biura Jeonga)
635. [Tożsamości i pasywki (wspólne / dodatkowe) [11213_getCondition_normal] — tekst] 밤의 송곳 카피타노 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11213_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Night Awls Capitano Gregor
   PL: Pozyskaj: Gregor (Capitano Nocnych Szydeł)
636. [Tożsamości i pasywki (wspólne / dodatkowe) [11213_getCondition_gacksung] — tekst] 밤의 송곳 카피타노 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11213_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Night Awls Capitano Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Capitano Nocnych Szydeł)
637. [Tożsamości i pasywki (wspólne / dodatkowe) [10313_getCondition_normal] — tekst] 흑수 - 미 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10313_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Wei Branch Don Quixote
   PL: Pozyskaj: Don Quixote (Wataha Heishou - Gałąź Wei)
638. [Tożsamości i pasywki (wspólne / dodatkowe) [10313_getCondition_gacksung] — tekst] 흑수 - 미 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10313_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Wei Branch Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Wataha Heishou - Gałąź Wei)
639. [Tożsamości i pasywki (wspólne / dodatkowe) [10714_getCondition_normal] — tekst] 흑수 - 유 필두 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10714_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Wei Branch Adept Heathcliff
   PL: Pozyskaj: Heathcliff (Wataha Heishou - Przodownik Gałęzi You)
640. [Tożsamości i pasywki (wspólne / dodatkowe) [10714_getCondition_gacksung] — tekst] 흑수 - 유 필두 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10714_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Wei Branch Adept Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Wataha Heishou - Przodownik Gałęzi You)
641. [Tożsamości i pasywki (wspólne / dodatkowe) [10413_getCondition_normal] — tekst] 홍원 방랑무사 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10413_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Drifting Blade of Hongyuan Ryōshū
   PL: Pozyskaj: Ryōshū (Wędrowny szermierz z Hongyuan)
642. [Tożsamości i pasywki (wspólne / dodatkowe) [10413_getCondition_gacksung] — tekst] 홍원 방랑무사 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10413_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Drifting Blade of Hongyuan Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Wędrowny szermierz z Hongyuan)
643. [Tożsamości i pasywki (wspólne / dodatkowe) [10914_getCondition_normal] — tekst] R사 제 4무리 순록팀 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10914_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire R Corp. 4th Pack Reindeer Rodion
   PL: Pozyskaj: Rodion (Zespół Reniferów 4. Stada R Corp.)
644. [Tożsamości i pasywki (wspólne / dodatkowe) [10914_getCondition_gacksung] — tekst] R사 제 4무리 순록팀 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10914_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie R Corp. 4th Pack Reindeer Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Zespół Reniferów 4. Stada R Corp.)
645. [Tożsamości i pasywki (wspólne / dodatkowe) [10214_getCondition_normal] — tekst] 검지 수행자:【쪽지】 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10214_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Index Proselyte: 【Paper Slip】 Faust
   PL: Pozyskaj: Faust (Prozelita Wskaziciela: [Karteczka])
646. [Tożsamości i pasywki (wspólne / dodatkowe) [10214_getCondition_gacksung] — tekst] 검지 수행자:【쪽지】 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10214_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Index Proselyte: 【Paper Slip】 Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Prozelita Wskaziciela: [Karteczka])
647. [Tożsamości i pasywki (wspólne / dodatkowe) [11114_getCondition_normal] — tekst] LCA 우제트 선봉3팀 팀장 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11114_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCA Udjat Vanguard Team 3 Leader Outis
   PL: Pozyskaj: Outis (Dowódca Zespołu 3 Awangardy Udjat LCA)
648. [Tożsamości i pasywki (wspólne / dodatkowe) [11114_getCondition_gacksung] — tekst] LCA 우제트 선봉3팀 팀장 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11114_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCA Udjat Vanguard Team 3 Leader Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Dowódca Zespołu 3 Awangardy Udjat LCA)
649. [Tożsamości i pasywki (wspólne / dodatkowe) [10314_getCondition_normal] — tekst] 검지 대행자 - 개화 E.G.O::대행 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10314_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Index Proxy - Effloresced E.G.O::Procuration Don Quixote
   PL: Pozyskaj: Don Quixote (Pełnomocnik Wskaziciela - Rozkwitłe E.G.O::Pełnomocnictwo)
650. [Tożsamości i pasywki (wspólne / dodatkowe) [10314_getCondition_gacksung] — tekst] 검지 대행자 - 개화 E.G.O::대행 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10314_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Index Proxy - Effloresced E.G.O::Procuration Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Pełnomocnik Wskaziciela - Rozkwitłe E.G.O::Pełnomocnictwo)
651. [Tożsamości i pasywki (wspólne / dodatkowe) [10814_getCondition_normal] — tekst] 거미집 중지 제자 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10814_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Middle Apprentice Ishmael
   PL: Pozyskaj: Ishmael (Dom Pająków: Uczeń Środkowego Palca)
652. [Tożsamości i pasywki (wspólne / dodatkowe) [10814_getCondition_gacksung] — tekst] 거미집 중지 제자 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10814_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Middle Apprentice Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Dom Pająków: Uczeń Środkowego Palca)
653. [Tożsamości i pasywki (wspólne / dodatkowe) [11015_getCondition_normal] — tekst] 거미집 소지 제자 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11015_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Pinky Apprentice Sinclair
   PL: Pozyskaj: Sinclair (Dom Pająków: Uczeń Małego Palca)
654. [Tożsamości i pasywki (wspólne / dodatkowe) [11015_getCondition_gacksung] — tekst] 거미집 소지 제자 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11015_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Pinky Apprentice Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Dom Pająków: Uczeń Małego Palca)
655. [Tożsamości i pasywki (wspólne / dodatkowe) [11214_getCondition_normal] — tekst] 로보토미 E.G.O::램프 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11214_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Lamp Gregor
   PL: Pozyskaj: Gregor (Lobotomy E.G.O::Lamp)
656. [Tożsamości i pasywki (wspólne / dodatkowe) [11214_getCondition_gacksung] — tekst] 로보토미 E.G.O::램프 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11214_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Lamp Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Lobotomy E.G.O::Lamp)
657. [Tożsamości i pasywki (wspólne / dodatkowe) [10115_getCondition_normal] — tekst] 거미집 검지 아비 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10115_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Index Nursefather Yi Sang
   PL: Pozyskaj: Yi Sang (Dom Pająków: Ojciec Wskaziciela)
658. [Tożsamości i pasywki (wspólne / dodatkowe) [10115_getCondition_gacksung] — tekst] 거미집 검지 아비 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10115_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Index Nursefather Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (Dom Pająków: Ojciec Wskaziciela)
659. [Tożsamości i pasywki (wspólne / dodatkowe) [10414_getCondition_normal] — tekst] 로보토미 E.G.O::잔향・외로움 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10414_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Faint Aroma & Solitude Ryōshū
   PL: Pozyskaj: Ryōshū (Lobotomy E.G.O::Ulotna Woń i Samotność)
660. [Tożsamości i pasywki (wspólne / dodatkowe) [10414_getCondition_gacksung] — tekst] 로보토미 E.G.O::잔향・외로움 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10414_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Faint Aroma & Solitude Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Lobotomy E.G.O::Ulotna Woń i Samotność)
661. [Tożsamości i pasywki (wspólne / dodatkowe) [10514_getCondition_normal] — tekst] 로보토미 E.G.O::호넷【변조】 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10514_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Lobotomy E.G.O::Hornet 【Alteration】 Meursault
   PL: Pozyskaj: Meursault (Lobotomy E.G.O::Hornet [Modyfikacja])
662. [Tożsamości i pasywki (wspólne / dodatkowe) [10514_getCondition_gacksung] — tekst] 로보토미 E.G.O::호넷【변조】 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10514_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Lobotomy E.G.O::Hornet 【Alteration】 Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Lobotomy E.G.O::Hornet [Modyfikacja])
663. [Tożsamości i pasywki (wspólne / dodatkowe) [11215_getCondition_normal] — tekst] LCE E.G.O::AEDD 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11215_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCE E.G.O::AEDD Gregor
   PL: Pozyskaj: Gregor (LCE E.G.O::AEDD)
664. [Tożsamości i pasywki (wspólne / dodatkowe) [11215_getCondition_gacksung] — tekst] LCE E.G.O::AEDD 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11215_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCE E.G.O::AEDD Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (LCE E.G.O::AEDD)
665. [Tożsamości i pasywki (wspólne / dodatkowe) [10614_getCondition_normal] — tekst] 거미집 약지 아비 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10614_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Ring Nursefather Hong Lu
   PL: Pozyskaj: Hong Lu (Dom Pająków: Ojciec Serdecznego Palca)
666. [Tożsamości i pasywki (wspólne / dodatkowe) [10614_getCondition_gacksung] — tekst] 거미집 약지 아비 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10614_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Ring Nursefather Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Dom Pająków: Ojciec Serdecznego Palca)
667. [Tożsamości i pasywki (wspólne / dodatkowe) [10215_getCondition_normal] — tekst] 거미집 약지 제자 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10215_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Ring Apprentice Faust
   PL: Pozyskaj: Faust (Dom Pająków: Uczeń Serdecznego Palca)
668. [Tożsamości i pasywki (wspólne / dodatkowe) [10215_getCondition_gacksung] — tekst] 거미집 약지 제자 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10215_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Ring Apprentice Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Dom Pająków: Uczeń Serdecznego Palca)
669. [Tożsamości i pasywki (wspólne / dodatkowe) [10915_getCondition_normal] — tekst] 약지 야수파 도슨트 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10915_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Ring Fauvist Docent Rodion
   PL: Pozyskaj: Rodion (Docent fowizmu Serdecznego Palca)
670. [Tożsamości i pasywki (wspólne / dodatkowe) [10915_getCondition_gacksung] — tekst] 약지 야수파 도슨트 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10915_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Ring Fauvist Docent Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Docent fowizmu Serdecznego Palca)
671. [Tożsamości i pasywki (wspólne / dodatkowe) [10515_getCondition_normal] — tekst] 약지 야수파 스튜던트 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10515_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Ring Fauvist Student Meursault
   PL: Pozyskaj: Meursault (Student fowizmu Serdecznego Palca)
672. [Tożsamości i pasywki (wspólne / dodatkowe) [10515_getCondition_gacksung] — tekst] 약지 야수파 스튜던트 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10515_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Ring Fauvist Student Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Student fowizmu Serdecznego Palca)
673. [Tożsamości i pasywki (wspólne / dodatkowe) [10715_getCondition_normal] — tekst] 중지 작은 형님 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10715_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The Middle Big Brother Heathcliff
   PL: Pozyskaj: Heathcliff (Starszy Brat Środkowego Palca)
674. [Tożsamości i pasywki (wspólne / dodatkowe) [10715_getCondition_gacksung] — tekst] 중지 작은 형님 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10715_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The Middle Big Brother Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Starszy Brat Środkowego Palca)
675. [Tożsamości i pasywki (wspólne / dodatkowe) [10415_getCondition_normal] — tekst] 거미집의 검 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10415_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Blade of the House of Spiders Ryōshū
   PL: Pozyskaj: Ryōshū (Ostrze Domu Pająków)
676. [Tożsamości i pasywki (wspólne / dodatkowe) [10415_getCondition_gacksung] — tekst] 거미집의 검 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10415_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Blade of the House of Spiders Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Ostrze Domu Pająków)
677. [Tożsamości i pasywki (wspólne / dodatkowe) [11115_getCondition_normal] — tekst] 거미집 중지 아비 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11115_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Middle Nursefather Outis
   PL: Pozyskaj: Outis (Dom Pająków: Ojciec Środkowego Palca)
678. [Tożsamości i pasywki (wspólne / dodatkowe) [11115_getCondition_gacksung] — tekst] 거미집 중지 아비 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11115_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Middle Nursefather Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Dom Pająków: Ojciec Środkowego Palca)
679. [Tożsamości i pasywki (wspólne / dodatkowe) [10815_getCondition_normal] — tekst] LCD 현장추리팀 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10815_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCD OSIR Team Ishmael
   PL: Pozyskaj: Ishmael (Zespół Dedukcji Terenowej LCD)
680. [Tożsamości i pasywki (wspólne / dodatkowe) [10815_getCondition_gacksung] — tekst] LCD 현장추리팀 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10815_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCE OSIR Team Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Zespół Dedukcji Terenowej LCD)
681. [Tożsamości i pasywki (wspólne / dodatkowe) [10615_getCondition_normal] — tekst] S사 추노꾼 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10615_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire S Corp. Ch'unokkun Hong Lu
   PL: Pozyskaj: Hong Lu (Łowca zbiegów S Corp.)
682. [Tożsamości i pasywki (wspólne / dodatkowe) [10615_getCondition_gacksung] — tekst] S사 추노꾼 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10615_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie S Corp. Ch'unokkun Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Łowca zbiegów S Corp.)
683. [Tożsamości i pasywki (wspólne / dodatkowe) [10716_getCondition_normal] — tekst] 거미집 엄지 제자 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10716_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Thumb Apprentice Heathcliff
   PL: Pozyskaj: Heathcliff (Dom Pająków: Uczeń Kciuka)
684. [Tożsamości i pasywki (wspólne / dodatkowe) [10716_getCondition_gacksung] — tekst] 거미집 엄지 제자 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10716_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Thumb Apprentice Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Dom Pająków: Uczeń Kciuka)
685. [Tożsamości i pasywki (wspólne / dodatkowe) [10916_getCondition_normal] — tekst] 거미집 엄지 아비 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10916_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire The House of Spiders: The Thumb Nursefather Rodion
   PL: Pozyskaj: Rodion (Dom Pająków: Ojciec Kciuka)
686. [Tożsamości i pasywki (wspólne / dodatkowe) [10916_getCondition_gacksung] — tekst] 거미집 엄지 아비 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10916_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie The House of Spiders: The Thumb Nursefather Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Dom Pająków: Ojciec Kciuka)
687. [Tożsamości i pasywki (wspólne / dodatkowe) [10216_getCondition_normal] — tekst] 새벽 사무소 해결사 파우스트 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10216_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dawn Office Fixer Faust
   PL: Pozyskaj: Faust (Fikser Biura Jutrzenka)
688. [Tożsamości i pasywki (wspólne / dodatkowe) [10216_getCondition_gacksung] — tekst] 새벽 사무소 해결사 파우스트 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10216_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dawn Office Fixer Faust to Tier 3
   PL: Synchronizacja 3. stopnia: Faust (Fikser Biura Jutrzenka)
689. [Tożsamości i pasywki (wspólne / dodatkowe) [11216_getCondition_normal] — tekst] 새벽 사무소 대표 그레고르 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11216_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Dawn Office Rep Gregor
   PL: Pozyskaj: Gregor (Szef Biura Jutrzenka)
690. [Tożsamości i pasywki (wspólne / dodatkowe) [11216_getCondition_gacksung] — tekst] 새벽 사무소 대표 그레고르 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11216_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Dawn Office Rep Gregor to Tier 3
   PL: Synchronizacja 3. stopnia: Gregor (Szef Biura Jutrzenka)
691. [Tożsamości i pasywki (wspólne / dodatkowe) [10116_getCondition_normal] — tekst] LCE E.G.O::차원찢개 이상 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10116_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire LCE E.G.O::Dimension Shredder Yi Sang
   PL: Pozyskaj: Yi Sang (LCE E.G.O::Rozdzieracz Wymiarów)
692. [Tożsamości i pasywki (wspólne / dodatkowe) [10116_getCondition_gacksung] — tekst] LCE E.G.O::차원찢개 이상 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10116_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie LCE E.G.O::Dimension Shredder Yi Sang to Tier 3
   PL: Synchronizacja 3. stopnia: Yi Sang (LCE E.G.O::Rozdzieracz Wymiarów)
693. [Tożsamości i pasywki (wspólne / dodatkowe) [10616_getCondition_normal] — tekst] 동부 섕크 협회 3과 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10616_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Cinq East Section 3 Hong Lu
   PL: Pozyskaj: Hong Lu (Wschodnia Sekcja 3 Stowarzyszenia Cinq)
694. [Tożsamości i pasywki (wspólne / dodatkowe) [10616_getCondition_gacksung] — tekst] 동부 섕크 협회 3과 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10616_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Cinq East Section 3 Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Wschodnia Sekcja 3 Stowarzyszenia Cinq)
695. [Tożsamości i pasywki (wspólne / dodatkowe) [10416_getCondition_normal] — tekst] 오트쿠튀르::르누아르 신발관 료슈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10416_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Le Noir Footwear Hall Ryōshū
   PL: Pozyskaj: Ryōshū (Haute Couture:: Dział obuwia Le Noir)
696. [Tożsamości i pasywki (wspólne / dodatkowe) [10416_getCondition_gacksung] — tekst] 오트쿠튀르::르누아르 신발관 료슈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10416_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Le Noir Footwear Hall Ryōshū to Tier 3
   PL: Synchronizacja 3. stopnia: Ryōshū (Haute Couture:: Dział obuwia Le Noir)
697. [Tożsamości i pasywki (wspólne / dodatkowe) [10816_getCondition_normal] — tekst] 오트쿠튀르::르루주 부티크 이스마엘 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10816_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Boutique du Rouge Ishmael
   PL: Pozyskaj: Ishmael (Haute Couture:: Boutique du Rouge)
698. [Tożsamości i pasywki (wspólne / dodatkowe) [10816_getCondition_gacksung] — tekst] 오트쿠튀르::르루주 부티크 이스마엘 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10816_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Boutique du Rouge Ishmael to Tier 3
   PL: Synchronizacja 3. stopnia: Ishmael (Haute Couture:: Boutique du Rouge)
699. [Tożsamości i pasywki (wspólne / dodatkowe) [10917_getCondition_normal] — tekst] 오트쿠튀르::수선실 로쟈 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10917_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Alteration Shop Rodion
   PL: Pozyskaj: Rodion (Haute Couture:: Pracownia przeróbek)
700. [Tożsamości i pasywki (wspólne / dodatkowe) [10917_getCondition_gacksung] — tekst] 오트쿠튀르::수선실 로쟈 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10917_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Alteration Shop Rodion to Tier 3
   PL: Synchronizacja 3. stopnia: Rodion (Haute Couture:: Pracownia przeróbek)
701. [Tożsamości i pasywki (wspólne / dodatkowe) [10315_getCondition_normal] — tekst] 오트쿠튀르::르누아르 브랜드 매니저 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10315_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Le Noir Brand Manager Don Quixote
   PL: Pozyskaj: Don Quixote (Haute Couture:: Le Noir Menedżer marki)
702. [Tożsamości i pasywki (wspólne / dodatkowe) [10315_getCondition_gacksung] — tekst] 오트쿠튀르::르누아르 브랜드 매니저 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10315_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Le Noir Brand Manager Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Haute Couture:: Le Noir Menedżer marki)
703. [Tożsamości i pasywki (wspólne / dodatkowe) [11016_getCondition_normal] — tekst] 오트쿠튀르::르루주 붉은 신 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11016_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::The Crimson God of Le Rouge Sinclair
   PL: Pozyskaj: Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)
704. [Tożsamości i pasywki (wspólne / dodatkowe) [11016_getCondition_gacksung] — tekst] 오트쿠튀르::르루주 붉은 신 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11016_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::The Crimson God of Le Rouge Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)
705. [Tożsamości i pasywki (wspólne / dodatkowe) [10717_getCondition_normal] — tekst] 오트쿠튀르::르루주 바느질의 왕 히스클리프 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10717_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Le Rouge King of Needleworks Heathcliff
   PL: Pozyskaj: Heathcliff (Haute Couture:: Król Szycia Le Rouge)
706. [Tożsamości i pasywki (wspólne / dodatkowe) [10717_getCondition_gacksung] — tekst] 오트쿠튀르::르루주 바느질의 왕 히스클리프 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10717_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Le Rouge King of Needleworks Heathcliff to Tier 3
   PL: Synchronizacja 3. stopnia: Heathcliff (Haute Couture:: Król Szycia Le Rouge)
707. [Tożsamości i pasywki (wspólne / dodatkowe) [10617_getCondition_normal] — tekst] 오트쿠튀르::르누아르 3F 방송실 홍루 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10617_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Haute Couture::Le Noir 3F Public Address Room Hong Lu
   PL: Pozyskaj: Hong Lu (Haute Couture:: Radiowęzeł Le Noir, 3. piętro)
708. [Tożsamości i pasywki (wspólne / dodatkowe) [10617_getCondition_gacksung] — tekst] 오트쿠튀르::르누아르 3F 방송실 홍루 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10617_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Haute Couture::Le Noir 3F Public Address Room Hong Lu to Tier 3
   PL: Synchronizacja 3. stopnia: Hong Lu (Haute Couture:: Radiowęzeł Le Noir, 3. piętro)
709. [Tożsamości i pasywki (wspólne / dodatkowe) [11116_getCondition_normal] — tekst] 쐐기 사무소 대표 오티스 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11116_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Wedge Office Rep Outis
   PL: Pozyskaj: Outis (Szef Biura Klin)
710. [Tożsamości i pasywki (wspólne / dodatkowe) [11116_getCondition_gacksung] — tekst] 쐐기 사무소 대표 오티스 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11116_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wedge Office Rep Outis to Tier 3
   PL: Synchronizacja 3. stopnia: Outis (Szef Biura Klin)
711. [Tożsamości i pasywki (wspólne / dodatkowe) [10316_getCondition_normal] — tekst] 쐐기 사무소 해결사 돈키호테 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10316_getCondition_normal].content
   limit: do 120 znaków
   EN: Obtain Wedge Office Fixer Don Quixote
   PL: Pozyskaj: Don Quixote (Fikser Biura Klin)
712. [Tożsamości i pasywki (wspólne / dodatkowe) [10316_getCondition_gacksung] — tekst] 쐐기 사무소 해결사 돈키호테 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10316_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wedge Office Fixer Don Quixote to Tier 3
   PL: Synchronizacja 3. stopnia: Don Quixote (Fikser Biura Klin)
713. [Tożsamości i pasywki (wspólne / dodatkowe) [11017_getCondition_normal] — tekst] 쐐기 사무소 해결사 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11017_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Wedge Office Fixer Sinclair
   PL: Pozyskaj: Sinclair (Fikser Biura Klin)
714. [Tożsamości i pasywki (wspólne / dodatkowe) [11017_getCondition_gacksung] — tekst] 쐐기 사무소 해결사 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11017_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Wedge Office Fixer Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Fikser Biura Klin)

## Pozostałe umiejętności graczy — Skills
- plik gry: `Skills.json`

715. [Umiejętność [0] (ulepszenie 1) — nazwa] 방어
   źródło: Skills.json :: dataList[id=0].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Obrona
716. [Umiejętność [0] (ulepszenie 1) — opis] 합 승리 시 상대의 흐트러짐 구간 상승
   źródło: Skills.json :: dataList[id=0].levelList[level=1].desc
   limit: do 120 znaków
   EN: On clash win, raise opponent’s Stagger Threshold
   PL: Po wygranym starciu próg przełamania przeciwnika rośnie
717. [Umiejętność [1] (ulepszenie 1) — nazwa] 회피
   źródło: Skills.json :: dataList[id=1].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
718. [Umiejętność [1] (ulepszenie 1) — opis] 합 승리 시 자신의 흐트러짐 구간 하락
   źródło: Skills.json :: dataList[id=1].levelList[level=1].desc
   limit: do 120 znaków
   EN: On clash win, lower user’s Stagger Threshold
   PL: Po wygranym starciu własny próg przełamania się obniża
719. [Umiejętność [2] (ulepszenie 1) — nazwa] 반격
   źródło: Skills.json :: dataList[id=2].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
720. [Umiejętność [2] (ulepszenie 1) — opis] 일방공격 당할 때 반격
   źródło: Skills.json :: dataList[id=2].levelList[level=1].desc
   limit: do 120 znaków
   EN: Launched against an unopposed attack
   PL: Kontra po przyjęciu ataku jednostronnego
721. [Umiejętność [1000101] (ulepszenie 1) — nazwa] 방어
   źródło: Skills.json :: dataList[id=1000101].levelList[level=1].name
   (powtórzenie elementu 715 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność [1000102] (ulepszenie 1) — nazwa] 회피
   źródło: Skills.json :: dataList[id=1000102].levelList[level=1].name
   (powtórzenie elementu 717 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność [1000103] (ulepszenie 1) — nazwa] 반격
   źródło: Skills.json :: dataList[id=1000103].levelList[level=1].name
   (powtórzenie elementu 719 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność [1000104] (ulepszenie 1) — nazwa] E.G.O 침식
   źródło: Skills.json :: dataList[id=1000104].levelList[level=1].name
   limit: do 40 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
725. [Umiejętność [999901] (ulepszenie 1) — nazwa] 달구어 꿰뚫기
   źródło: Skills.json :: dataList[id=999901].levelList[level=1].name
   limit: do 40 znaków
   EN: Heated Puncture
   PL: Rozgrzane Przebicie
726. [Umiejętność [999901] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999901].levelList[level=1].desc
   limit: do 120 znaków
   EN: Unobservable
   PL: Niemożliwe do Zaobserwowania
727. [Umiejętność [999902] (ulepszenie 1) — nazwa] 작열절삭
   źródło: Skills.json :: dataList[id=999902].levelList[level=1].name
   limit: do 40 znaków
   EN: Scorching Incision
   PL: Palące Nacięcie
728. [Umiejętność [999902] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999902].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [Umiejętność [999903] (ulepszenie 1) — nazwa] 흐름을 따라
   źródło: Skills.json :: dataList[id=999903].levelList[level=1].name
   limit: do 40 znaków
   EN: Following the Flow
   PL: Za Nurtem
730. [Umiejętność [999903] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999903].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Umiejętność [999904] (ulepszenie 1) — nazwa] 길을 열도록 하지
   źródło: Skills.json :: dataList[id=999904].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shall Open the Path
   PL: Otworzę Drogę
732. [Umiejętność [999904] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999904].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Umiejętność [999905] (ulepszenie 1) — nazwa] 닥치도록
   źródło: Skills.json :: dataList[id=999905].levelList[level=1].name
   limit: do 40 znaków
   EN: Silence
   PL: Milcz
734. [Umiejętność [999905] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999905].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Umiejętność [999906] (ulepszenie 1) — nazwa] ?
   źródło: Skills.json :: dataList[id=999906].levelList[level=1].name
   limit: do 40 znaków
   EN: ?
   PL: ?
736. [Umiejętność [999906] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999906].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [Umiejętność [999907] (ulepszenie 1) — nazwa] ?
   źródło: Skills.json :: dataList[id=999907].levelList[level=1].name
   (powtórzenie elementu 735 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność [999907] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999907].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność [999908] (ulepszenie 1) — nazwa] ?
   źródło: Skills.json :: dataList[id=999908].levelList[level=1].name
   (powtórzenie elementu 735 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [Umiejętność [999908] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999908].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Umiejętność [999909] (ulepszenie 1) — nazwa] ?
   źródło: Skills.json :: dataList[id=999909].levelList[level=1].name
   (powtórzenie elementu 735 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [Umiejętność [999909] (ulepszenie 1) — opis] 관측 불가
   źródło: Skills.json :: dataList[id=999909].levelList[level=1].desc
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Pozostałe umiejętności graczy — Skills_personality-x1p1c1
- plik gry: `Skills_personality-x1p1c1.json`

743. [Umiejętność [40002501] (ulepszenie 1) — nazwa] 다듬겠쏘
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002501].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shell Trim
   PL: Pzytnę.
744. [Umiejętność [40002501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 2
745. [Umiejętność [40002502] (ulepszenie 1) — nazwa] 내가 하게쏘!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002502].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shell Do It!
   PL: Ja to zlobię!
746. [Umiejętność [40002502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 2 부여, 침잠 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking; Inflict +1 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 2 (licznik +1)
747. [Umiejętność [40002503] (ulepszenie 3) — nazwa] 이상쩍이구료..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].name
   limit: do 40 znaków
   EN: Is Ideal...
   PL: Dziwnie to wygląda…
748. [Umiejętność [40002503] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 744 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [Umiejętność [40002503] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 1
750. [Umiejętność [40002503] (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력이 0미만이면 다음 턴에 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target’s SP is below 0, inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Jeśli Poczytalność celu jest poniżej 0, nakłada na następną turę: Podatność 1
751. [Umiejętność [40002504] (ulepszenie 1) — nazwa] 이상은 없쏘
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002504].levelList[level=1].name
   limit: do 40 znaków
   EN: Is Nuthin' Unideal
   PL: Nic dziwnego, ot co
752. [Umiejętność [40002601] (ulepszenie 1) — nazwa] 흠.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002601].levelList[level=1].name
   limit: do 40 znaków
   EN: Hm.
   PL: Hm.
753. [Umiejętność [40002601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 마비 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 1
754. [Umiejętność [40002602] (ulepszenie 1) — nazwa] 빠우스트가 나서죠.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002602].levelList[level=1].name
   limit: do 40 znaków
   EN: Paus will do dis.
   PL: Paust się tym zajmie.
755. [Umiejętność [40002602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 레벨 감소 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Offense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Ataku 3
756. [Umiejętność [40002603] (ulepszenie 3) — nazwa] 무게쭝심을 개선해야게써요.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].name
   limit: do 40 znaków
   EN: I Muss Impwove My Balance.
   PL: Musę popławić lównowagę.
757. [Umiejętność [40002603] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Mocy Ataku 1
758. [Umiejętność [40002603] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 1
759. [Umiejętność [40002604] (ulepszenie 1) — nazwa] 무럭.. 무럭..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002604].levelList[level=1].name
   limit: do 40 znaków
   EN: Bigger and Bigger...
   PL: Lośnie… lośnie…
760. [Umiejętność [40002701] (ulepszenie 1) — nazwa] 쩡이!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002701].levelList[level=1].name
   limit: do 40 znaków
   EN: Jussis!
   PL: Spławiedliwość!
761. [Umiejętność [40002701] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 신속 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Gain 2 Haste next turn
   PL: [WinDuel] Zyskuje na następną turę: Przyspieszenie 2
762. [Umiejętność [40002702] (ulepszenie 1) — nazwa] 쩡이!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].name
   limit: do 40 znaków
   EN: Jussis!!
   PL: Spławiedliwość!!
763. [Umiejętność [40002702] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 공격 위력 증가 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Gain 2 Attack Power Up next turn
   PL: [WinDuel] Zyskuje na następną turę: Wzrost Mocy Ataku 2
764. [Umiejętność [40002702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 2
765. [Umiejętność [40002703] (ulepszenie 3) — nazwa] 쩡이!!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].name
   limit: do 40 znaków
   EN: Jussis!!!
   PL: Spławiedliwość!!!
766. [Umiejętność [40002703] (ulepszenie 3) — opis] 속도가 10 이상일 때 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].desc
   limit: do 120 znaków
   EN: At 10+ Speed, Coin Power +2
   PL: Przy szybkości co najmniej 10: moc monety +2
767. [Umiejętność [40002703] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 1
768. [Umiejętność [40002703] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 출혈 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 767 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [Umiejętność [40002703] (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Bleed count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +2)
770. [Umiejętność [40002704] (ulepszenie 1) — nazwa] 쩡이?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002704].levelList[level=1].name
   limit: do 40 znaków
   EN: Jussis?
   PL: Spławiedliwość?
771. [Umiejętność [40002801] (ulepszenie 1) — nazwa] 훗.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002801].levelList[level=1].name
   limit: do 40 znaków
   EN: Heh.
   PL: Heh.
772. [Umiejętność [40002801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Poise next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Oddech 2
773. [Umiejętność [40002802] (ulepszenie 1) — nazwa] 단쭉.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002802].levelList[level=1].name
   limit: do 40 znaków
   EN: Shotening.
   PL: Skłót.
774. [Umiejętność [40002802] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상이 이번 턴에 피해를 받은 상태면 피해량 +30%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: If target took damage this turn, deal +30% damage
   PL: Obrażenia +30% przeciw celowi z obrażeniami otrzymanymi w tej turze
775. [Umiejętność [40002802] (ulepszenie 1) — moneta 2, efekt 1 — opis] 대상이 이번 턴에 피해를 받은 상태면 피해량 +30%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 774 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [Umiejętność [40002803] (ulepszenie 3) — nazwa] 닭. 모. 분.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002803].levelList[level=3].name
   limit: do 40 znaków
   EN: S.C.N.C.
   PL: K. U. K.
777. [Umiejętność [40002803] (ulepszenie 3) — opis] [StartBattle] [SlashDamageUp] 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002803].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [SlashDamageUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [StartBattle] Gain 2 [SlashDamageUp]
   PL: [StartBattle] Zyskuje: [SlashDamageUp] 2
778. [Umiejętność [40002803] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002803].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 772 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
779. [Umiejętność [40002804] (ulepszenie 1) — nazwa] 개. 판.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002804].levelList[level=1].name
   limit: do 40 znaków
   EN: F.U.
   PL: K. B.
780. [Umiejętność [40002901] (ulepszenie 1) — nazwa] 맡겨주십쇼.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].name
   limit: do 40 znaków
   EN: Leave this to me.
   PL: Plose mi to zostawić.
781. [Umiejętność [40002901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 1
782. [Umiejętność [40002901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Umiejętność [40002902] (ulepszenie 1) — nazwa] 메잉 요리 준비.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].name
   limit: do 40 znaków
   EN: Prepare le Plat-doo-joor.
   PL: Psygotowanie dania głównego.
784. [Umiejętność [40002902] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 수비 위력 증가 3 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 3 Defense Power Up next turn
   PL: [WhenUse] Zyskuje na następną turę Wzrost Mocy Obrony 3
785. [Umiejętność [40002902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
786. [Umiejętność [40002903] (ulepszenie 3) — nazwa] 미장쁠라쓰.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].name
   limit: do 40 znaków
   EN: Mizanplas.
   PL: Mizanplas.
787. [Umiejętność [40002903] (ulepszenie 3) — opis] 다음 턴에 [Protection] 3 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Gain 3 [Protection] next turn
   PL: Zyskuje na następną turę: [Protection] 3
788. [Umiejętność [40002903] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Vibration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 1 [Vibration]
   PL: [OnSucceedAttackHead] Nakłada: [Vibration] 1
789. [Umiejętność [40002903] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [Vibration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność [40002903] (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] [Vibration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 788 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [Umiejętność [40002903] (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +2)
792. [Umiejętność [40002904] (ulepszenie 1) — nazwa] 음.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002904].levelList[level=1].name
   limit: do 40 znaków
   EN: Mm.
   PL: Mm.
793. [Umiejętność [40003001] (ulepszenie 1) — nazwa] 잘해보짜꾸요~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003001].levelList[level=1].name
   limit: do 40 znaków
   EN: Lets Get Dis~
   PL: Dajmy Cadu~
794. [Umiejętność [40003001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 744 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Umiejętność [40003002] (ulepszenie 1) — nazwa] 싱기하네요~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].name
   limit: do 40 znaków
   EN: That's Weally Cool~
   PL: Ale Supel~
796. [Umiejętność [40003002] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +1
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit did not take damage in the previous turn, Coin Power +1
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +1
797. [Umiejętność [40003002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 744 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [Umiejętność [40003002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 2
799. [Umiejętność [40003003] (ulepszenie 3) — nazwa] 쩨 취향은 아니네요!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].name
   limit: do 40 znaków
   EN: Not My Taste!
   PL: To nie w moim guście!
800. [Umiejętność [40003003] (ulepszenie 3) — opis] 이전 턴에 피해를 받지 않았다면 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].desc
   limit: do 120 znaków
   EN: If this unit did not take damage in the previous turn, Coin Power +2
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +2
801. [Umiejętność [40003003] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 공격 위력 감소 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Attack Power Down
   PL: [OnSucceedAttackHead] Nakłada: Spadek Mocy Ataku 2
802. [Umiejętność [40003003] (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 744 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Umiejętność [40003003] (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Umiejętność [40003004] (ulepszenie 1) — nazwa] 맛있쓸까요?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003004].levelList[level=1].name
   limit: do 40 znaków
   EN: Is Yummy?
   PL: Smacne?
805. [Umiejętność [40003101] (ulepszenie 1) — nazwa] 히히히!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003101].levelList[level=1].name
   limit: do 40 znaków
   EN: Hehehe!
   PL: Hihihi!
806. [Umiejętność [40003101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 3
807. [Umiejętność [40003102] (ulepszenie 1) — nazwa] 따리 몽뚱이!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].name
   limit: do 40 znaków
   EN: Brek Your Leg Wib Leg!
   PL: Nogą ci nogę złamię!
808. [Umiejętność [40003102] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 공격 위력 증가, 피해량 증가 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain Attack Power Up and Damage Up next turn
   PL: [WhenUse] Zyskuje na następną turę: Wzrost Mocy Ataku, Wzrost Obrażeń
809. [Umiejętność [40003102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Drżenie 2
810. [Umiejętność [40003103] (ulepszenie 3) — nazwa] 쭉어!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003103].levelList[level=3].name
   limit: do 40 znaków
   EN: Dye!!
   PL: Zdychaj!!
811. [Umiejętność [40003103] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003103].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Next Coin has +2 Power
   PL: [OnSucceedAttackHead] Moc następnej monety +2
812. [Umiejętność [40003103] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003103].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 785 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [Umiejętność [40003104] (ulepszenie 1) — nazwa] 멀빠!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003104].levelList[level=1].name
   limit: do 40 znaków
   EN: ... Wacha Lookin' at?!
   PL: Cego się gapis?!
814. [Umiejętność [40003201] (ulepszenie 1) — nazwa] 야아!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003201].levelList[level=1].name
   limit: do 40 znaków
   EN: Heeey!
   PL: Heeej!
815. [Umiejętność [40003201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +1)
816. [Umiejętność [40003202] (ulepszenie 1) — nazwa] 잘했쪼?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003202].levelList[level=1].name
   limit: do 40 znaków
   EN: Did I Do Good?
   PL: Dobze zlobiłam?
817. [Umiejętność [40003202] (ulepszenie 1) — opis] [WinDuel] 수비 위력 감소 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Inflict 3 Defense Power Down
   PL: [WinDuel] Nakłada: Spadek Mocy Obrony 3
818. [Umiejętność [40003202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 806 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Umiejętność [40003203] (ulepszenie 3) — nazwa] 째료 내놔!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003203].levelList[level=3].name
   limit: do 40 znaków
   EN: Gimme Yer Meats!
   PL: Dawaj mięsko!
820. [Umiejętność [40003203] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발. 타격 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003203].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst; inflict 1 Blunt Fragility
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia. Nakłada: Podatność na Uderzenie 1
821. [Umiejętność [40003204] (ulepszenie 1) — nazwa] 혼내쭈세요!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003204].levelList[level=1].name
   limit: do 40 znaków
   EN: Kick Its Butt, Plis!
   PL: Daj mu popalić, plose!
822. [Umiejętność [40003301] (ulepszenie 1) — nazwa] 응흥흥~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003301].levelList[level=1].name
   limit: do 40 znaków
   EN: Hm Hm Hm~
   PL: Hm Hm Hm~
823. [Umiejętność [40003301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2
824. [Umiejętność [40003302] (ulepszenie 1) — nazwa] 마시께따.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].name
   limit: do 40 znaków
   EN: Sho Tashty!
   PL: Pysne.
825. [Umiejętność [40003302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 823 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Umiejętność [40003302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 823 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Umiejętność [40003302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +1 Bleed Count
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie (licznik +1)
828. [Umiejętność [40003303] (ulepszenie 3) — nazwa] 먹을 꺼가 생겼따!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].name
   limit: do 40 znaków
   EN: Sumthing to Eat!
   PL: Jest co zjeść!
829. [Umiejętność [40003303] (ulepszenie 3) — opis] 자신의 정신력이 0 미만이면 스킬 위력 +1
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].desc
   limit: do 120 znaków
   EN: At 0- SP, Skill Power +1
   PL: Jeśli własna Poczytalność jest poniżej 0: moc umiejętności +1
830. [Umiejętność [40003303] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 1 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 1
831. [Umiejętność [40003303] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
832. [Umiejętność [40003303] (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Umiejętność [40003303] (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 6+ [Laceration], deal +20% damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 6: obrażenia +20%
834. [Umiejętność [40003304] (ulepszenie 1) — nazwa] 먹을 꺼 줄까?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003304].levelList[level=1].name
   limit: do 40 znaków
   EN: Wan Tasty Food?
   PL: Chces cos smacnego?
835. [Umiejętność [40003401] (ulepszenie 1) — nazwa] 이리 와!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003401].levelList[level=1].name
   limit: do 40 znaków
   EN: C'mere!
   PL: Chodź tu!
836. [Umiejętność [40003401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Umiejętność [40003402] (ulepszenie 1) — nazwa] 용기내써!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003402].levelList[level=1].name
   limit: do 40 znaków
   EN: I'm Gonna be Bwave, too...!
   PL: Ja tez będę dzielny…!
838. [Umiejętność [40003402] (ulepszenie 1) — opis] [WinDuel] 피해량 +30%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal +30% damage
   PL: [WinDuel] Obrażenia +30%
839. [Umiejętność [40003403] (ulepszenie 3) — nazwa] 그... 양념을..!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].name
   limit: do 50 znaków
   EN: Your Marinade...! I'll Puwge—
   PL: Ta… malynata…!
840. [Umiejętność [40003403] (ulepszenie 3) — opis] [WinDuel] 공격 위력 증가 1 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Gain 1 Attack Power Up
   PL: [WinDuel] Zyskuje: Wzrost Mocy Ataku 1
841. [Umiejętność [40003403] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 1
842. [Umiejętność [40003403] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 841 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność [40003403] (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 841 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [Umiejętność [40003404] (ulepszenie 1) — nazwa] 엉님! 엉님!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003404].levelList[level=1].name
   limit: do 40 znaków
   EN: Bwo! Bwo!
   PL: Blacie! Blacie!
845. [Umiejętność [40003501] (ulepszenie 1) — nazwa] 째료 조달!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003501].levelList[level=1].name
   limit: do 40 znaków
   EN: Pwocure Ingwedient!
   PL: Zdobyć składniki!
846. [Umiejętność [40003501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Umiejętność [40003501] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 841 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Umiejętność [40003502] (ulepszenie 1) — nazwa] 짝쩐 개시!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003502].levelList[level=1].name
   limit: do 40 znaków
   EN: Commewce Opewation!
   PL: Zacynamy opelację!
849. [Umiejętność [40003502] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상보다 속도가 빠르면 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than target’s, deal +20% damage
   PL: Jeśli własna szybkość jest wyższa niż celu: obrażenia +20%
850. [Umiejętność [40003502] (ulepszenie 1) — moneta 2, efekt 1 — opis] 대상보다 속도가 빠르면 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 849 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność [40003503] (ulepszenie 3) — nazwa] 꼬스 요리 준비!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].name
   limit: do 40 znaków
   EN: Gaswonomical Experrance!
   PL: Gastlonomiczne doświadcenie!
852. [Umiejętność [40003503] (ulepszenie 3) — opis] 대상의 체력이 50% 이상이면, 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].desc
   limit: do 120 znaków
   EN: If target is at 50%+ HP, deal +20% damage
   PL: Jeśli HP celu wynosi co najmniej 50%: obrażenia +20%
853. [Umiejętność [40003503] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +1)
854. [Umiejętność [40003504] (ulepszenie 1) — nazwa] 혼내쭈십쇼!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003504].levelList[level=1].name
   limit: do 50 znaków
   EN: Teach Dem a Lesson, Executive Teach!
   PL: Daj im naucke, Kielowniku!
855. [Umiejętność [40003601] (ulepszenie 1) — nazwa] 찝게!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003601].levelList[level=1].name
   limit: do 40 znaków
   EN: Clo Grabber!
   PL: Scypce!
856. [Umiejętność [40003601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 4 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 4
857. [Umiejętność [40003602] (ulepszenie 1) — nazwa] 싸울 쑤 바께..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].name
   limit: do 40 znaków
   EN: Havta Faight...
   PL: Tseba walcyć…
858. [Umiejętność [40003602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 853 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
859. [Umiejętność [40003602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 관통 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Pierce Fragility
   PL: [OnSucceedAttackHead] Nakłada: Podatność na Przebicie 1
860. [Umiejętność [40003602] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 2
861. [Umiejętność [40003603] (ulepszenie 3) — nazwa] 이야아!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].name
   limit: do 40 znaków
   EN: Hiyah!!
   PL: Hijaaa!!
862. [Umiejętność [40003603] (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Burst]이 있을 때 피해량 +10%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [Burst], deal +10% damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Burst]: obrażenia +10%
863. [Umiejętność [40003603] (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Burst]이 있을 때 피해량 +10%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 862 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [Umiejętność [40003603] (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 피해량의 30%만큼 체력 회복
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Heal HP equal to 30% damage dealt
   PL: [OnSucceedAttackHead] Odzyskuje HP równe 30% zadanych obrażeń
865. [Umiejętność [40003604] (ulepszenie 1) — nazwa] 벌레, 아냐!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003604].levelList[level=1].name
   limit: do 40 znaków
   EN: Am Not Buggy!
   PL: Nie jestem lobakiem!
