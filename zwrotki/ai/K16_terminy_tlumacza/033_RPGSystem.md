# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `RPGSystem` · elementów: 2

1. [AI · statText] 그림자계 전투 진입 시 모든 적에게 <color=#F8C200>진동</color> 위력 2, <color=#F8C200>진동</color> 횟수 2 부여\n\n그림자계 전투에서 아군 피격 시 <color=#F8C200>충전</color> 횟수 2 증가 (턴당 5회)
   źródło: RPGSystem/rpg-loc-item-common-a1c10p1.json :: dataList[key=I990309].statText
   EN: Upon entering battle in the Shadowed, inflicts 2 <color=#F8C200>Tremor</color> Potency and +2 <color=#F8C200>Tremor</color> Count on all enemies\n\nDuring battle in the Shadowed: When an ally takes a hit, the ally gains +2 <color=#F8C200>Charge</color> Count (5 times per turn)
   PL: Po wejściu do walki w Zacienionym nakłada wszystkim wrogom 2 <color=#F8C200>Moc Drżenia</color> i +2 <color=#F8C200>Licznik Drżenia</color>\n\nW walce w Zacienionym, gdy sojusznik zostanie trafiony, otrzymuje +2 <color=#F8C200>Liczba Ładunków</color> (5 razy na turę)

2. [AI · statText] 상징계에서 피격 시 20% 확률로 받는 <color=#fe4b48>피해량</color> 20% 감소 (소수점 버림)\n\n그림자계 전투 진입 시 모든 수감자의 <color=#F8C200>충전</color> 횟수 4 증가
   źródło: RPGSystem/rpg-loc-item-common-a1c10p1.json :: dataList[key=I990310].statText
   EN: In the Symbolic, 20% chance of <color=#fe4b48>Damage</color> Taken -20% when hit (rounded down)\n\nUpon entering battle in the Shadowed, all Sinners gain +4 <color=#F8C200>Charge</color> Count
   PL: W Symbolicznym przy trafieniu 20% szans na otrzymywane <color=#fe4b48>Obrażenia</color> -20% (zaokrąglone w dół)\n\nPo wejściu do walki w Zacienionym wszyscy Grzesznicy otrzymują +4 <color=#F8C200>Liczba Ładunków</color>
