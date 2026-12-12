# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passive` · elementów: 10

1. [AI · desc] 합 승리 시 대상에게 (분노 완전 공명 수/2)만큼 화상 부여 (스킬당 1회)
   źródło: Passive_Ego.json :: dataList[id=2010211].desc
   EN: On Clash Win, inflict (Wrath A-Reson. / 2) [Combustion] (once per Skill)
   PL: Po wygranym Starciu nakłada na cel (Rezonans Absolutny Gniewu/2) Oparzenia (1 raz na Umiejętność)

2. [AI · desc] 매 턴마다 타격 보호, 나태 보호 3을 얻음
   źródło: Passive_Ego.json :: dataList[id=2010311].desc
   EN: Gain 3 [HitTakeDamageDown] and [AmberTakeDamageDown] every turn
   PL: Co turę zyskuje 3 Ochrony przed Uderzeniem i Ochrony przed Lenistwem

3. [AI · desc] 턴 시작 시 이전 턴에 피해를 받지 않았으면, 자신의 충전 횟수 4 증가\n자신보다 속도가 느린 적에게 공격 적중 시 대상의 파열 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2010411].desc
   EN: Turn Start: If this unit took no damage last turn, gain +4 [Charge] Count.\nOn Hit against an enemy that has a slower Speed, inflict +1 [Burst] Count (3 times per turn).
   PL: Na początku tury: jeżeli w poprzedniej turze nie otrzymano obrażeń, +4 do własnych Liczników Ładunku.\nPrzy trafieniu atakiem we wroga o wolniejszej Prędkości +1 do Licznika Rozerwania celu (maks. 3 razy na turę).

4. [AI · desc] 이 효과는 E.G.O 스킬 종료 후 즉시 적용\n\n자신의 [Combustion] 10 당 적에게 기본 공격 스킬 효과, 코인 효과로 부여하는 [Combustion] 위력 +1 (최대 2, 특수 <noparse>화상</noparse> 제외)\n\n‘홍염살 최대 감응 【열화침식】’ 스킬을 사용했으면, 해당 공격 종료시 사망하지 않고 전체 체력의 40%만큼 회복하고 다음 턴에 [HitDamageUp] 2, [CrimsonDamageUp] 1 얻음. (전투당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2021011].desc
   EN: This effect triggers immediately after using E.G.O Skill\n\nFor every 10 [Combustion] on self, increase [Combustion] Potency inflicted on enemies with this unit's Base Attack Skill effects and Coin effects by 1 (max 2, excluding 'Unique Burn')\n\nWhen this unit uses 'A.B.S Max Attunement 【Degraded Corrosion】'  Skill, this unit does not die at the Skill's Attack End; instead, heal 40% HP and gain 2 [HitDamageUp] and 1 [CrimsonDamageUp] next turn (once per Encounter)
   PL: Ten efekt uruchamia się natychmiast po użyciu Umiejętności E.G.O\n\nza każde 10 własnego [Combustion] Siła [Combustion] nakładana wrogom efektami Umiejętności Podstawowego Ataku i efektami Monet tej jednostki +1 (maks. 2, z wyłączeniem Szczególnego <noparse>Oparzenia</noparse>)\n\nPo użyciu Umiejętności „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Zdegradowana Korozja】” ta jednostka nie umiera na koniec ataku tej Umiejętności; zamiast tego odzyskuje 40% całkowitego HP, a następnej tury zyskuje 2 [HitDamageUp] i 1 [CrimsonDamageUp] (wywołuje 1 raz na walkę)

5. [AI · desc] 자신의 스킬 적중시 대상의 [Burst]이 15 이상이거나 크리티컬 피해를 입혔다면 [DefenseDown] 1 부여 (최대 6)\n- 이 패시브 효과가 적용되면, E.G.O 기프트 낡은 목각 인형 효과와 중첩되어 발동하지 않음.
   źródło: Passive_Ego.json :: dataList[id=2030811].desc
   EN: On Hit with this unit's Skills: if the target either has 15+ [Burst], or if this unit dealt a Critical Hit, inflict 1 [DefenseDown] (max 6)\n- When this Passive activates, its effects do not stack with the effects of E.G.O Gift "Old Wooden Doll".
   PL: Przy trafieniu Umiejętnościami tej jednostki: jeżeli cel ma 15+ [Burst] albo ta jednostka zadała Trafienie Krytyczne, nakłada 1 [DefenseDown] (maks. 6)\n- gdy ten efekt Pasywnego się uruchamia, nie kumuluje się z efektem E.G.O Gift „Stara Drewniana Lalka”.

6. [AI · desc] 자신에게 상태 이상 또는 부정적인 효과가 있을 때, 메인 공격 대상 또는 자신을 공격하는 대상에게 긍정적인 효과가 있으면, 스킬, 코인 효과로 자신과 적에게 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 +1, 스킬, 코인 효과로 자신이 얻는 호흡, 충전 횟수 +1
   źródło: Passive_Ego.json :: dataList[id=2070511].desc
   EN: When this unit has a status effect or a negative effect, and if the main target or the attacker has a positive effect:\n- Inflict +1 more [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] Potency to self and enemies with Skill effects or Coin effects\n- Gain +1 more [Breath] and [Charge] Count with Skill effects or Coin effects
   PL: gdy ta jednostka ma stan lub negatywny efekt, a główny cel ataku lub atakujący tę jednostkę ma pozytywny efekt:\n- efekty Umiejętności i Monety nakładają +1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia na tę jednostkę i wrogów\n- efekty Umiejętności i Monety dają +1 więcej Licznika [Breath] i [Charge] tej jednostce

7. [AI · desc] 자신이 [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여\n(소수점 올림, 턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2070911].desc
   EN: On Hit with Skills that apply [Combustion] Potency or 'Unique Burn[TabExplain]', or On Hit with Envy Skills: Inflict additional [Combustion] Potency on target by half of the Skill's total Coins (rounded up; max 3 times per turn)
   PL: przy trafieniu wroga Umiejętnością nakładającą Siłę [Combustion] lub Szczególne Oparzenie[TabExplain] albo Umiejętnością Grzechu Zazdrości, nakłada dodatkowo Siłę [Combustion] równą połowie liczby Monet tej Umiejętności na cel\n(zaokrąglone w górę, 3 razy na turę)

8. [AI · desc] [Combustion]이 부여된 적에게 공격 적중 시 무작위 적 3 명에게 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2080311].desc
   EN: On hit, if the target has [Combustion], inflict 1 [Combustion] on 3 random enemies
   PL: przy trafieniu, jeżeli cel ma [Combustion], nakłada 1 Oparzenia na 3 losowych wrogów

9. [AI · desc] 관통 속성 스킬로 앞면 적중 시 속박 1 부여 (턴 당 최대 2회)
   źródło: Passive_Ego.json :: dataList[id=2090411].desc
   EN: On Heads Hit with a Pierce Skill, inflict 1 [Binding] (2 times per turn)
   PL: przy trafieniu Monetą na Wierzch Umiejętnością Przebicia nakłada 1 [Binding] (maks. 2 razy na turę)

10. [AI · desc] 뒷면 적중 시 대상이 적인 경우, 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2100311].desc
   EN: On Tails Hit, inflict 1 [Combustion] if target is an enemy
   PL: przy trafieniu Reszką, jeżeli celem jest wróg, nakłada 1 Oparzenia
