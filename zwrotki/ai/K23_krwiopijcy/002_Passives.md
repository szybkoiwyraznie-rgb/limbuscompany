# Zwrotka AI K23 — Bloodfiend, Kindred i Bloodbag w formach Tłumacza (Krwiopijca, krewniak, Bukłak Krwi)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K23_krwiopijcy_z_LC_PL9.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 9

1. [AI · desc] 자신이 이번 전투에서 소모한 [FirePunchFuel], [FirePunchFuelOverheated]당 피해량 +0.2% (최대 40%)\n- 메인 타겟이 <혈귀>, <피주머니>거나, 대상의 [Combustion]과 [Combustion] 횟수의 합이 30 이상이면, 대신 피해량 +0.3% (최대 60%)\n\n[FirePunchFuel], [FirePunchFuelOverheated]가 1 이상일 때, [Combustion]이 부여된 적을 흐트러짐 상태로 만들거나 처치하면 [Combustion]이 없거나 [Combustion] 횟수가 가장 낮은 무작위 적 2명의 [Combustion] 횟수 2 증가 (턴 당 1 회)\n- 집중 전투인 경우 부위에 부여
   źródło: Passives.json :: dataList[id=1121101].desc
   EN: Deal +0.2% damage for every [FirePunchFuel] and [FirePunchFuelOverheated] this unit consumed in this Encounter (max 40%)\n- If the main target is a <Bloodfiend>, <Bloodbag>, or if they have 30+ ([Combustion] + [Combustion] Count), deal +0.3% damage instead (max 60%)\n\nAt 1+ [FirePunchFuel] or [FirePunchFuelOverheated], if this unit Staggers or defeats enemies that have [Combustion], inflict +2 [Combustion] Count against 2 random enemies that do not have [Combustion] or has the least [Combustion] Count (once per turn)\n- For Focused Encounters, on Parts
   PL: Zadaje +0.2% obrażeń za każde [FirePunchFuel] i [FirePunchFuelOverheated] zużyte w tym spotkaniu (maks. 40%)\n- Jeżeli główny cel jest <Krwiopijcą>, <Bukłakiem Krwi> albo ma 30+ (suma [Combustion] i Licznika [Combustion]), zadaje zamiast tego +0.3% obrażeń (maks. 60%)\n\nPrzy 1+ [FirePunchFuel] lub [FirePunchFuelOverheated], gdy Przełamuje albo pokonuje wrogów posiadających [Combustion], zwiększa Licznik [Combustion] o 2 u 2 losowych wrogów bez [Combustion] albo z najniższym Licznikiem [Combustion] (1 raz na turę)\n- W walkach skupionych Party nakłada na Party

2. [AI · desc] 턴 종료 시 살아있는 아군이 없고 추가로 등장할 수 있는 아군도 없는 경우, 다음 턴에 [FestivalFever], [IncompleteParade]를 전부 소모하고 흐트러짐 상태가 됨 (턴 시작 시 살아있는 아군이 없는 경우에는 즉시 발동)\n\n흐트러진 다음 턴에 권속 혈귀 2명을 소환함
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838106].desc
   EN: Turn End: If there are no surviving allies nor Backup allies, consume all [FestivalFever] and [IncompleteParade] next turn and become Staggered (activates immediately if there are no surviving allies at Turn Start)\n\nIn the turn after this unit is Staggered, summon 2 Kindred Bloodfiends
   PL: Koniec tury: jeżeli nie ma żyjących sojuszników ani sojuszników rezerwowych, w następnej turze zużywa całe [FestivalFever] i [IncompleteParade] i przechodzi w Przełamanie (uruchamia się natychmiast, jeżeli na Początku tury nie ma żyjących sojuszników)\n\nw turze po Przełamaniu przywołuje 2 Krwiopijców krewniaków

3. [AI · desc] 턴 종료시, 자신의 [Laceration]을 발동시킴 (최대 50. 자신의 [Laceration] 횟수 1 소모). 가장 체력이 낮은 아군 혈귀의 (본체와 부위의) 체력을 50 회복시킴 (피해를 입은 아군이 없으면 발동하지 않음)
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837801].desc
   EN: Turn End: activate [Laceration] on self. (max 50; consume 1 [Laceration] Count on self) Heal 50 HP to Core and Part of an allied Bloodfiend with the least HP (does not activate if all allies are at full HP)
   PL: Koniec tury: uruchamia własne [Laceration] (do 50; zużywa 1 Licznika [Laceration]). przywraca 50 HP Korpusowi i Części sojuszniczego Krwiopijcy z najniższym HP (nie uruchamia się, jeżeli żaden sojusznik nie otrzymał obrażeń)

4. [AI · desc] 턴 종료시, 자신의 정신력이 5 감소하고 가장 정신력이 낮은 아군 혈귀의 정신력 10 회복 (정신력이 있는 대상이 없으면 발동하지 않음)
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837802].desc
   EN: Turn End: lose 5 SP and heal 10 SP for an allied Bloodfiend with the least SP (does not activate if there aren't any allies with SP)
   PL: Koniec tury: traci 5 SP i przywraca 10 SP sojuszniczemu Krwiopijcy z najniższym SP (nie uruchamia się, jeżeli nie ma sojuszników z SP)

5. [AI · desc] 일정 주기로 혈귀와 피주머니가 담긴 곤돌라를 생성함. 곤돌라가 생성될 때 일정 수의 혈귀와 피주머니가 함께 등장할 수 있음.
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=839002].desc
   EN: Generates Gondolas filled with Bloodfiends and Bloodbags at a set interval. A certain number of Bloodfiends and Bloodbags may arrive at the field when a Gondola is generated.
   PL: generuje Gondole wypełnione Krwiopijcami i Bukłakami Krwi w stałych odstępach. gdy Gondola się generuje, określona liczba Krwiopijców i Bukłaków Krwi może pojawić się na polu bitwy.

6. [AI · desc] 적 중 라만차랜드 소속 혈귀가 있으면, 아래 효과 얻음\n- 라만차랜드 소속 혈귀와 합 진행 시, 합 위력 4 감소\n- 라만차랜드 소속 혈귀에게 공격 시, 정신력 5 감소 (스킬당 최대 1회. 턴당 최대 2회)\n- 라만차랜드 소속 혈귀에게 스킬로 가하는 피해량 20% 감소
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123806].desc
   EN: If there are La Manchaland Bloodfiends among the enemies, gain the following effects:\n- In a Clash against La Manchaland Bloodfiends, lose 4 Clash Power\n- When attacking La Manchaland Bloodfiends, lose 5 SP (once per Skill; 2 times per turn)\n- Deal -20% Skill damage against La Manchaland Bloodfiends
   PL: jeżeli wrogowie obejmują Krwiopijców z La Manchalandu, zyskuje następujące efekty:\n- podczas Starcia z Krwiopijcami z La Manchalandu, traci 4 Moc Starcia\n- atakując Krwiopijców z La Manchalandu, traci 5 SP (1 raz na Umiejętność; maks. 2 razy na turę)\n- zadaje o 20% mniej obrażeń Umiejętnościami Krwiopijców z La Manchalandu

7. [AI · desc] 피격 시 자신의 [Laceration] 횟수 1 증가.\n체력이 20% 감소할 때마다 [HardenedBlood] 1 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015207].desc
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30
   PL: przy otrzymaniu trafienia zyskuje 1 Licznika [Laceration].\nzyskuje 1 [HardenedBlood] za każdym razem, gdy traci 20% HP.\njeżeli na polu bitwy znajduje się Krwiopijca — sojusznik lub wróg — przy śmierci zwiększa [BloodDinner] o 30

8. [AI · desc] 대상이 <혈귀>, <피주머니>면 피해량 +10%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015601].desc
   EN: If the target is a <Bloodfiend> or a <Bloodbag>, deal +10% damage
   PL: jeżeli cel to <Krwiopijca> lub <Bukłak Krwi>, zadaje +10% obrażeń

9. [AI · desc] 피격 시 자신의 [Laceration] 횟수 1 증가\n체력이 20% 감소할 때마다 [HardenedBlood] 1, [BloomingThorns] 2 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017305].desc
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] and 2 [BloomingThorns] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30 upon death
   PL: przy otrzymaniu trafienia zyskuje 1 Licznika [Laceration].\nzyskuje 1 [HardenedBlood] i 2 [BloomingThorns] za każdym razem, gdy traci 20% HP.\njeżeli na polu bitwy znajduje się Krwiopijca — sojusznik lub wróg — przy śmierci zwiększa [BloodDinner] o 30
