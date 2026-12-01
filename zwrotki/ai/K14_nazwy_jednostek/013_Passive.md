# Zwrotka AI K14 — angielskie nazwy jednostek i Umiejętności w tekstach AI (E-104)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K14_nazwy_jednostek.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passive` · elementów: 5

1. [AI · desc] 이 효과는 E.G.O 스킬 종료 후 즉시 적용\n\n자신의 [Combustion] 10 당 적에게 기본 공격 스킬 효과, 코인 효과로 부여하는 [Combustion] 위력 +1 (최대 2, 특수 <noparse>화상</noparse> 제외)\n\n‘홍염살 최대 감응 【열화침식】’ 스킬을 사용했으면, 해당 공격 종료시 사망하지 않고 전체 체력의 40%만큼 회복하고 다음 턴에 [HitDamageUp] 2, [CrimsonDamageUp] 1 얻음. (전투당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2021011].desc
   EN: This effect triggers immediately after using E.G.O Skill\n\nFor every 10 [Combustion] on self, increase [Combustion] Potency inflicted on enemies with this unit's Base Attack Skill effects and Coin effects by 1 (max 2, excluding 'Unique Burn')\n\nWhen this unit uses 'A.B.S Max Attunement 【Degraded Corrosion】'  Skill, this unit does not die at the Skill's Attack End; instead, heal 40% HP and gain 2 [HitDamageUp] and 1 [CrimsonDamageUp] next turn (once per Encounter)
   PL: Ten efekt uruchamia się natychmiast po użyciu Umiejętności E.G.O\n\nza każde 10 własnego [Combustion] Siła [Combustion] nakładana wrogom efektami Umiejętności Podstawowego Ataku i efektami Monet tej jednostki +1 (maks. 2, z wyłączeniem Szczególnego <noparse>Podpalenia</noparse>)\n\nPo użyciu Umiejętności „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Zdegradowana Korozja】” ta jednostka nie umiera na koniec ataku tej Umiejętności; zamiast tego odzyskuje 40% całkowitego HP, a następnej tury zyskuje 2 [HitDamageUp] i 1 [CrimsonDamageUp] (wywołuje 1 raz na walkę)

2. [AI · desc] 자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n자신의 [DespairKnightEGOMind]가 999면, '눈물로 벼려낸 검' E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n자신을 포함한 아군이 받은 피해만큼 [DespairKnightEGOMind] 얻음 (보호막 피해 포함)\n아군 사망시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n[DespairKnightEGOProtect]를 보유한 아군 사망 시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n\n사망 상태인 아군 2명당 자신의 공격 레벨 +1, 방어 레벨 -1 (최대 5)
   źródło: Passive_Ego.json :: dataList[id=2061111].desc
   EN: This unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nAt 999 [DespairKnightEGOMind], does not consume E.G.O resource when using the "The Sword Sharpened with Tears" E.G.O Skill (both Awakening and Corrosion)\n\nGain [DespairKnightEGOMind] equal to damage taken by allies (including this unit; including Shield damage)\nOn Ally Death, gain 1 [DespairKnightEGOSword] (once per turn)\nWhen an ally that has [DespairKnightEGOProtect] is defeated, gain 1 [DespairKnightEGOSword] (once per turn)\n\nOffense Level +1 and Defense Level -1 for every 2 defeated allies (max 5)
   PL: Odporności tej jednostki na typy ataku wyższe niż 1,5 są korygowane do 1,5 (z wyłączeniem stanu Przełamania)\njeżeli ta jednostka jest Przełamana, otrzymuje -30% obrażeń (w tym wymuszone Przełamanie)\n\nprzy 999 [DespairKnightEGOMind] użycie Umiejętności E.G.O „Miecz Hartowany Łzami” (zarówno Przebudzenia, jak i Korozji) nie zużywa zasobów E.G.O\n\nzyskuje [DespairKnightEGOMind] równe obrażeniom otrzymanym przez sojuszników, wliczając tę jednostkę (wliczając obrażenia Tarczy)\nprzy śmierci sojusznika zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\nprzy pokonaniu sojusznika posiadającego [DespairKnightEGOProtect] zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\n\nPoziom Ataku +1 i Poziom Obrony -1 za każdych 2 pokonanych sojuszników (maks. 5)

3. [AI · name] 참선
   źródło: Passive_Ego.json :: dataList[id=2070411].name
   EN: Dhyāna
   PL: Medytacja

4. [AI · desc] (3) 모든 아군의 빼기 코인 스킬 피해량 +10%\n'눈물로 벼려낸 검' E.G.O 스킬로 메인 타겟인 적에게 공격 종료시, [DespairKnightEGOAlly] 1 부여 (턴당 1회)
   źródło: Passive_Ego.json :: dataList[id=50002].desc
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAt Attack End against the enemy main target of "The Sword Sharpened with Tears" E.G.O Skill, inflict 1 [DespairKnightEGOAlly] (once per turn)
   PL: (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku na wroga będącego celem głównym Umiejętności E.G.O „Miecz Hartowany Łzami", nakłada 1 [DespairKnightEGOAlly] (1 raz na turę)

5. [AI · summary] (3) 모든 아군 빼기 코인 스킬 피해량 +10%, '눈물로 벼려낸 검' 공격 종료시, [DespairKnightEGOAlly] 1 부여
   źródło: Passive_Ego.json :: dataList[id=50002].summary
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAttack End of "The Sword Sharpened with Tears": Inflict 1 [DespairKnightEGOAlly]
   PL: (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku „Miecz Hartowany Łzami", nakłada 1 [DespairKnightEGOAlly]
