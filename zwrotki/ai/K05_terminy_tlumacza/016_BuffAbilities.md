# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BuffAbilities` · elementów: 7

1. [AI · desc] 흐트러짐 상태가 되었을 때, 자신의 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n해당 효과로 최대 흐트러짐 단계를 초과할 수 없음
   źródło: BuffAbilities.json :: dataList[id=Crack].desc
   EN: When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\nCannot exceed maximum Stagger Level with this effect
   PL: W stanie Przełamania, przy sumie Mocy i Licznika Wstrząsu wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\nTen efekt nie może przekroczyć maksymalnego Poziomu Przełamania

2. [AI · desc] 파괴되었거나, 흐트러짐 상태인 부위에 가하는 피해량 {0}%
   źródło: BuffAbilities.json :: dataList[id=MRR509P].desc
   EN: Deal +{0}% damage against Destroyed or Staggered Parts
   PL: Zadaje +{0}% obrażeń zniszczonym lub przełamanym częściom

3. [AI · desc] 첫 번째 흐트러짐 선 제거
   źródło: BuffAbilities.json :: dataList[id=MRR521].desc
   EN: Remove the first Stagger threshold
   PL: Usuwa pierwszy Próg Przełamania

4. [AI · desc] 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제
   źródło: BuffAbilities.json :: dataList[id=RemoveFirstBreakSection].desc
   EN: Remove the first Stagger Threshold
   PL: Usuwa pierwszy Próg Przełamania

5. [AI · desc] 거미집 검지 아비 이상 : 기본 공격 스킬 사용시 마지막 코인이 파괴 불가 코인으로 변경됨. 기본 공격 스킬의 파괴 불가 코인의 피해량 +10%
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10115].desc
   EN: The House of Spiders: The Index Nursefather Yi Sang\n- On Base Attack Skill Use, convert the final Coin into Unbreakable Coin. Unbreakable Coins of Base Attack Skills deal +10% damage
   PL: Dom Pajęczyn: Ojciec Wskaziciela Yi Sang\n- Przy użyciu Umiejętności ataku bazowej zamienia ostatnią monetę w Niezniszczalną Monetę. Niezniszczalne Monety Umiejętności ataku bazowej zadają +10% obrażeń

6. [AI · desc] 검지 대행자 - 개화 E.G.O:: 대행 돈키호테 : 기본 공격 스킬 사용시 호흡 2 얻음. 기본 공격 스킬 크리티컬 적중시 침잠 1 부여
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10314].desc
   EN: The Index Proxy - Effloresced E.G.O::Procuration Don Quixote\n- On Base Attack Skill Use, gain 2 Poise. On Crit using Base Attack Skills, inflict 1 Sinking
   PL: Pełnomocnik Wskaziciela - Rozkwitłe E.G.O::Pełnomocnictwo Don Quixote\n- Przy użyciu Umiejętności ataku bazowej zyskuje 2 Oddechu; przy trafieniu krytycznym nadaje 1 Zatonięcia

7. [AI · desc] {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상
   źródło: BuffAbilities.json :: dataList[id=Vibration].desc
   EN: When hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turn(s)
   PL: Przez {1} tur przy trafieniu atakami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}
