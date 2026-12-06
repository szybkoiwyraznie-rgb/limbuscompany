# Zwrotka AI K21 — tagi Tożsamości (UnitKeyword) i odwołania do nich w formach Tłumacza

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K21_tagi_tozsamosci.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 5

1. [AI · flavor] “지혜성도. 천살성도. 별이 벼려진 검을 두 개나 손에 넣었다면, 그대는 대체 어떤 별이라 할 수 있겠는가.”\n”지나친 욕심 끝에 망가지거나 베어져버린 별들이 있음을 그대의 아비 또한 말해주었을 터. 두 자루의 검 중, 오직 하나만을 고르시오.”
   źródło: Passives.json :: dataList[id=1041503].flavor
   EN: "Dihui Star's Blade, and Tiansha Star's Blade. If not merely one, but <i>two</i> star-forged blades have come to reside in your hands, then I am moved to wonder, which Star's name could possibly be ideal to represent you?"\n"Your Nursefather, too, must surely have furnished you with the tale—that there had been Stars which, at the terminus of immoderate coveting, were left broken and shorn. Thus, I suggest to you, of these two blades, appoint only one as yours."
   PL: „Miecz Gwiazdy Mądrości Ziemi i Miecz Gwiazdy Tiansha. Skoro nie jedno, lecz <i>dwa</i> ostrza wykute w gwiazdy spoczęły w Twoich dłoniach, kuszę się spytać: czyje imię Gwiazdy mogłoby Cię godnie przedstawić?”\n„Twoja Wyrocznia niechybnie też opowiedziała Ci historię — o Gwiazdach, które u kresu zaborczości zostały połamane i ścięte. Tak więc wybierz spośród tych dwóch mieczów jeden jedyny”

2. [AI · desc] 대상이 <혈귀>, <피주머니>면 피해량 +10%\n스킬 사용시 자신에게 [Laceration]이 있으면, 공격 적중 시 [Burst] 3 부여 (턴 당 1회)
   źródło: Passives.json :: dataList[id=1061001].desc
   EN: If the target is a <Bloodfiend> or a <Bloodbag>, deal +10% damage\nOn Skill Use, if this unit has [Laceration], inflict 3 [Burst] On Hit (once per turn)
   PL: Jeżeli cel jest <Krwiopijcą> albo <Bukłakiem Krwi>, zadaje +10% obrażeń\nPrzy użyciu Umiejętności, jeżeli ma [Laceration], przy trafieniu nakłada 3 [Burst] (1 raz na turę)

3. [AI · desc] 대상이 <혈귀>, <피주머니>거나, 대상의 [Burst]이 10 이상이면 피해량 +10%\n스킬 사용시 자신에게 [Laceration]이 있으면, 공격 적중 시 [Burst] 3 부여 (턴 당 2회)
   źródło: Passives.json :: dataList[id=1061011].desc
   EN: If the target is a <Bloodfiend>, <Bloodbag>, or if the target has 10+ [Burst], deal +10% damage\nOn Skill Use, if this unit has [Laceration], inflict 3 [Burst] On Hit (2 times per turn)
   PL: Jeżeli cel jest <Krwiopijcą> albo <Bukłakiem Krwi> albo ma 10+ [Burst], zadaje +10% obrażeń\nPrzy użyciu Umiejętności, jeżeli ma [Laceration], przy trafieniu nakłada 3 [Burst] (2 razy na turę)

4. [AI · desc] 자신이 이번 전투에서 소모한 [FirePunchFuel], [FirePunchFuelOverheated]당 피해량 +0.2% (최대 40%)\n- 메인 타겟이 <혈귀>, <피주머니>거나, 대상의 [Combustion]과 [Combustion] 횟수의 합이 30 이상이면, 대신 피해량 +0.3% (최대 60%)\n\n[FirePunchFuel], [FirePunchFuelOverheated]가 1 이상일 때, [Combustion]이 부여된 적을 흐트러짐 상태로 만들거나 처치하면 [Combustion]이 없거나 [Combustion] 횟수가 가장 낮은 무작위 적 2명의 [Combustion] 횟수 2 증가 (턴 당 1 회)\n- 집중 전투인 경우 부위에 부여
   źródło: Passives.json :: dataList[id=1121101].desc
   EN: Deal +0.2% damage for every [FirePunchFuel] and [FirePunchFuelOverheated] this unit consumed in this Encounter (max 40%)\n- If the main target is a <Bloodfiend>, <Bloodbag>, or if they have 30+ ([Combustion] + [Combustion] Count), deal +0.3% damage instead (max 60%)\n\nAt 1+ [FirePunchFuel] or [FirePunchFuelOverheated], if this unit Staggers or defeats enemies that have [Combustion], inflict +2 [Combustion] Count against 2 random enemies that do not have [Combustion] or has the least [Combustion] Count (once per turn)\n- For Focused Encounters, on Parts
   PL: Zadaje +0.2% obrażeń za każde [FirePunchFuel] i [FirePunchFuelOverheated] zużyte w tym spotkaniu (maks. 40%)\n- Jeżeli główny cel jest <Krwiopijcą>, <Wornikiem Krwi> albo ma 30+ (suma [Combustion] i Licznika [Combustion]), zadaje zamiast tego +0.3% obrażeń (maks. 60%)\n\nPrzy 1+ [FirePunchFuel] lub [FirePunchFuelOverheated], gdy Przełamuje albo pokonuje wrogów posiadających [Combustion], zwiększa Licznik [Combustion] o 2 u 2 losowych wrogów bez [Combustion] albo z najniższym Licznikiem [Combustion] (1 raz na turę)\n- W walkach skupionych Party nakłada na Party

5. [AI · flavor] “그때 그 혈귀가 있던 호텔에서의 일, 갑자기 생각나지 않아요? 대박이었는데.”
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001102].flavor
   EN: "Remember that case in that hotel with the Bloodfiend? Man, that was sick."
   PL: „Nie pamiętasz tej sprawy w hotelu z Krwiopijcą? To było mocne.”
