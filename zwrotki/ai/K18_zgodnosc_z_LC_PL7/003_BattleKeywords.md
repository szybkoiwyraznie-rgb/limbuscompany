# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 47

1. [AI · name] 버틀러의 표식
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBb].name
   EN: Butler's Mark
   PL: Znak Butlera

2. [AI · desc] - 최댓값: 4\n- 턴 시작 시 출혈 위력을 수치만큼 획득\n- 방어 레벨이 수치만큼 감소\n- 턴 종료 시 수치가 2 이상이면 다음 턴에 취약 1 얻음 (턴당 1회)\n- 사망, 퇴각, 효과 해제 및 소멸 시 이 효과가 소멸하고, 동부 시 협회 3과 파우스트에 화살 - 시를 수치만큼 부여
   źródło: BattleKeywords.json :: dataList[id=ArrowInTheEyeFau].desc
   EN: - Max Stack: 4\n- Turn Start: gain Bleed Potency by Stack\n- Lose Defense Level by Stack\n- Turn End: at 2+ Stack, gain 1 Fragile next turn (once per turn)\n- Expires on: Death, Retreat, buff removal/expiration. When it expires, apply Arrow - Shi to Shi East Section 3 Faust by Stack
   PL: - Maks.: 4\n- Na początku tury zyskuje Moc Krwawienia równą wartości\n- Poziom Obrony maleje o wartość\n- Na koniec tury, przy wartości 2 lub wyższej, zyskuje 1 Wrażliwości w następnej turze (raz na turę)\n- Po śmierci, Odwrócie lub usunięciu efektu nadaje tyle Strzał - Shi, ile wynosiła wartość, Tożsamości Wschodnia Sekcja 3 Stowarzyszenia Shi Faust

3. [AI · desc] - 최댓값: 3\n- 수치만큼 공격 레벨 증가\n- 참격 스킬로 공격 적중시 호흡 1 얻음 (턴당 2회)\n- 검계 소속 아군 인격 사망 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BladelineagePride].desc
   EN: - Max Stack: 3\n- Gain Offense Level for every Stack\n- On Attack Hit using Slash Skills, gain 1 Poise (2 times per turn) \n- Lose 1 Stack when an allied Blade Lineage Identity is defeated
   PL: - Maks.: 3\n- Zyskuje Poziom Ataku równy wartości\n- Przy trafieniu Umiejętnością typu Cięcie zyskuje 1 Oddechu (2 razy na turę)\n- Maleje o 1, gdy polegnie sojusznicza Tożsamość Rodu Ostrza

4. [AI · desc] - 최댓값 : 10\n- 피어나는 가시 1단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionFirst].desc
   EN: - Max Value: 10\n- Stage 1 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture Potency using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 10\n- Kwitnące Ciernie, etap 1\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla Tożsamości Księżniczki La Manchalandu Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Mocy Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

5. [AI · desc] - 최댓값 : 20\n- 피어나는 가시 2단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionSecond].desc
   EN: - Max Value: 20\n- Stage 2 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 20\n- Kwitnące Ciernie, etap 2\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla Tożsamości Księżniczki La Manchalandu Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

6. [AI · desc] - 최댓값 : 30\n- 피어나는 가시 3단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionThird].desc
   EN: - Max Value: 30\n- Stage 3 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 30\n- Kwitnące Ciernie, etap 3\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla Tożsamości Księżniczki La Manchalandu Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

7. [AI · desc] - 특수 출혈\n- 최댓값: 5\n- 수치 1당 르루주 소속 인격에게 받는 피해량 +2% (최대 10%)\n- 턴 시작 시 자신의 출혈 횟수 1 증가\n- 턴 종료 시 다음 턴에 (수치/2)만큼 속박 얻음 (소수점 버림)\n- 턴 시작 시 전장에 오트쿠튀르::르루주 붉은 신 싱클레어가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=BoneNailSinclair].desc
   EN: - Unique Bleed\n- Max Stack: 5\n- Take +2% damage from "Le Rouge" Identities for every Stack (max 10%)\n- Turn Start: Gain +1 Bleed Count\n- Turn End: Gain (Stack / 2) Bind next turn (rounded down)\n- Turn Start: If Haute Couture::The Crimson God of Le Rouge Sinclair is not on the field, this effect expires
   PL: - Szczególne Krwawienie\n- Maks.: 5\n- Otrzymuje +2% obrażeń od Tożsamości Le Rouge za każdą wartość (maks. 10%)\n- Na początku tury zyskuje 1 Licznik Krwawienia\n- Na koniec tury zyskuje w następnej turze (wartość / 2) Spętania (zaokrąglona w dół)\n- Na początku tury znika, jeśli na polu nie ma Haute Couture::Czerwony Bóg Le Rouge Sinclair

8. [AI · desc] - 최대값 : 100\n- 자신이 충전 횟수를 소모할 때, 소모값만큼 이 버프 수치 증가\n- 충전 횟수 최대치 +10\n- 아군이 충전 위력이나 횟수를 얻을 때, 자신의 충전 횟수 1 증가\n- 자신의 스킬로 충전 횟수를 소모할 때, 소모량만큼 추가 1회 소모 (횟수가 부족하면, 부족한 만큼 최대로 소모)\n- 수치 10 당 자신의 스킬 피해량 +10%\n- 수치 20 당, 자신의 공격에 한해 적의 모든 내성 +0.1 . (최대 +0.5. 흐트러짐 상태 제외)\n- 이 버프를 보유한 인격 사망 시, 현재 출전 인원 중 편성 순서가 다음으로 빠른 아군에게 이 버프가 계승되며, 버프 수치가 유지됨\n- 이 버프의 효과는 특수 충전에도 적용됨
   źródło: BattleKeywords.json :: dataList[id=ChoSuperCharge].desc
   EN: - Max Stack: 100\n- When consuming Charge Count, add the amount consumed to this buff's Stack\n- Max Charge Count Cap +10\n- Gain 1 Charge Count when allies gain Charge Potency or Count\n- When this unit consumes Charge Count with its Skills, consume the same amount of Charge Count 1 more time (when there isn't enough Charge Count, consume as much as available)\n- Deal +10% damage for every 10 Stack\n- Enemies gain +0.1 Resistance against this unit's attacks for every 20 Stack (max +0.5 Resist; does not activate against Staggered enemies)\n- When the Identity with this effect dies, the buff transfers to the ally who is second earliest to this unit in the Deployment order. The Stack carries over as well.\n- This effect works on 'Unique Charge' as well.
   PL: - Maks.: 100\n- Zużywając Licznik Ładunku, dodaje zużytą ilość do stosów wzmocnienia\n- Limit Liczników Ładunku +10\n- Zyskuje 1 Licznika Ładunku, gdy sojusznicy zyskują Moc lub Licznik Ładunku\n- Zużywając Licznik Ładunku Umiejętnościami, zużywa tę samą ilość jeszcze raz (przy niedoborze zużywa maksymalnie tyle, ile jest dostępne)\n- Zadaje +10% obrażeń za każde 10 stosów\n- Wrogowie zyskują +0,1 Odporności na ataki tej jednostki za każde 20 stosów (maks. +0,5; nie działa na przełamanych)\n- Po śmierci Tożsamości z tym wzmocnieniem przechodzi na sojusznika następnego w kolejce składu, zachowując stosy\n- Działa także na Szczególny Ładunek

9. [AI · desc] 전투 시작 시 분노 속성 공격 스킬을 보유하지 않은 인격이 분노 피해 5를 입음
   źródło: BattleKeywords.json :: dataList[id=Choice_901001].desc
   EN: Combat Start: Allies without Wrath Affinity Attack Skill take 5 Wrath damage
   PL: Na początku walki Tożsamości bez podstawowego ataku atrybutu Gniewu otrzymują 5 obrażeń Gniewem

10. [AI · desc] 전투 시작 시 색욕 속성 공격 스킬을 보유하지 않은 인격이 흐트러짐 상태로 시작함
   źródło: BattleKeywords.json :: dataList[id=Choice_901010].desc
   EN: Combat Start: Allies without Lust Affinity Attack Skill are Staggered.
   PL: Na początku walki Tożsamości bez podstawowego ataku atrybutu Żądzy rozpoczynają walkę przełamane

11. [AI · desc] 이번 전투 동안 모든 인격이 최종 스킬 위력 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_9010400101].desc
   EN: All Ally Units gain +2 Skill Final Power for this battle
   PL: W tej walce wszystkie Tożsamości zyskują Moc Końcową Umiejętności +2

12. [AI · desc] 이번 전투 동안 모든 인격이 스킬 위력 +1
   źródło: BattleKeywords.json :: dataList[id=Choice_90104002].desc
   EN: All Ally Units gain +1 Skill Power for this battle
   PL: W tej walce wszystkie Tożsamości zyskują Moc Umiejętności +1

13. [AI · desc] 해당하는 인격이 전장에 행동 가능한 상태로 생존해 있으면, 추가 효과 발동 (해당하는 인격이 모든 종류의 행동 불가 상태, E.G.O 침식, 흐트러짐 상태인 경우, 발동하지 않음)
   źródło: BattleKeywords.json :: dataList[id=ComboSkill].desc
   EN: If the pertinent Identity is on the field, alive, and isn't immobilized, activate the linked effects (does not activate if the pertinent Identity is in any of the following states: all types of immobilized states, E.G.O Corrosions, and Staggers)
   PL: Jeśli odpowiednia Tożsamość jest na polu, żyje i może działać, aktywują się powiązane efekty (nie aktywują się, gdy odpowiednia Tożsamość jest w dowolnym stanie unieruchomienia, w Korozji E.G.O lub Przełamana)

14. [AI · desc] - 최댓값 : 1\n- 료슈에게 받는 피해량과 료슈에게 가하는 피해량 -50%\n- 경멸이 있는 대상은 시선을 얻을 수 없음\n- 사망시, 이 유닛 아군 중 시선 또는 경멸이 없거나 가장 적은 대상(집중 전투일 경우, 부위로 판정)에게 옮겨감 ('경멸 밑으로 쏟아지는 경외의 시선' 공격 도중 사망한 경우 해당 효과가 발동하지 않음)\n- 턴 종료 시, 소멸하면서 다음 턴에 시선 7 얻음
   źródło: BattleKeywords.json :: dataList[id=ContemptRyoshu].desc
   EN: - Max Stack: 1\n- Take and deal -50% damage from and against Ryōshū\n- Targets that have Contempt cannot gain Gaze\n- On death, transfers to this unit's ally (for Focused Encounters, a different Part) that has no Contempt or Gaze, or has the least Contempt or Gaze (this effect does not activate if this unit was killed during the Skill attack 'Cascading Gaze of Awe Underneath Contempt')\n- Turn End: Expires; then, this unit gains 7 Gaze next turn
   PL: - Maks.: 1\n- Otrzymuje i zadaje -50% obrażeń od i przeciwko Ryōshū\n- Cele z Pogardą nie mogą zyskać Spojrzenia\n- Po śmierci przenosi się na sojusznika (w walkach skupionych: na inną część) bez Pogardy lub Spojrzenia albo z ich najmniejszą liczbą (nie aktywuje się, gdy śmierć nastąpiła podczas ataku „Kaskadowe Spojrzenie Grozy pod Pogardą”)\n- Na koniec tury znika, a w następnej turze jednostka zyskuje 7 Spojrzeń

15. [AI · name] 지휘팀 팀장
   źródło: BattleKeywords.json :: dataList[id=CtrlTeamCaptain].name
   EN: Control Team Captain
   PL: Szef Zespołu Kontroli

16. [AI · desc] - 최댓값: 3\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬로 가하는 피해량 +10%\n· 해당 스킬이 분노 속성 스킬일 경우 대신 피해량 +15%\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬의 합 위력 +1\n· 새벽 사무소 소속 인격이면, 대신 기본 위력 +1 \n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=DawnLight].desc
   EN: - Max Stack: 3\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn' deal +10% damage\n· If the said Skill is a Wrath Skill, deal +15% damage instead\n\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn', gain Clash Power +1\n· If this unit is a Dawn Office Identity, gain Base Power +1 instead\n- Turn End: Lose 1 Stack
   PL: - Maks.: 3\n- Zadaje +10% obrażeń bazowymi Umiejętnościami nadającymi Moc, Licznik lub Szczególne Oparzenie\n· Jeśli ta Umiejętność jest atrybutu Gniewu, zamiast tego zadaje +15% obrażeń\n- Bazowe Umiejętności nadające Moc, Licznik lub Szczególne Oparzenie zyskują Moc Starcia +1\n· Jeśli ta jednostka to Tożsamość Biura Jutrzenka, zamiast tego zyskuje Moc Bazową +1\n- Na koniec tury maleje o 1

17. [AI · desc] - 최댓값: 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 정신력 5 회복\n- 턴 시작 시 자신을 제외하고 '새벽 사무소'를 보유한 아군 인격이 모두 사망했으면 소멸
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].desc
   EN: - Max Stack: 3\n- Gain 1 Offense Level for every Stack\n- Turn Start: At 3 Stack, heal 5 SP\n- Turn Start: If all other allied Identities that have "Dawn Office" are defeated, expires
   PL: - Maks.: 3\n- Poziom Ataku +1 za każdą wartość\n- Przy 3 wartości na początku tury regeneruje 5 Poczytalności\n- Na początku tury znika, jeśli wszystkie inne sojusznicze Tożsamości z „Biurem Jutrzenka” poległy

18. [AI · desc] - 최댓값: 3\n- <라만차랜드> 소속 인격 전용, 강화 스킬 포함\n- 스킬 1, 스킬 2 최종 위력 +1, 수치당 피해량 +5% (최대 15%)\n- 스킬 3 최종 위력 +2, 수치당 피해량 +10% (최대 30%)\n- 스킬 3 공격 종료 시 또는 턴 시작 시 경혈 갑주가 없으면 1 감소
   źródło: BattleKeywords.json :: dataList[id=FocusOnActing].desc
   EN: - Max Stack: 3\n- <La Manchaland> Identities only; includes Empowered Skills\n- Skill 1 and Skill 2 gain Final Power +1; deal +5% damage for every Stack (max 15%)\n- Skill 3 gains Final Power +2; deals +10% damage for every Stack (max 30%)\n- Lose 1 Stack when:\n  1) Skill 3 Attack End\n  2) If this unit does not have Hardblood Armor at Turn Start
   PL: - Maks.: 3\n- Tylko dla Tożsamości <La Manchaland>, łącznie z Umiejętnościami Wzmocnionymi\n- Umiejętności 1 i 2: Moc Końcowa +1 oraz +5% obrażeń za stos (maks. 15%)\n- Umiejętność 3: Moc Końcowa +2 oraz +10% obrażeń za stos (maks. 30%)\n- Maleje o 1 po zakończeniu ataku Umiejętnością 3 albo na początku tury bez Pancerza Skondensowanej Krwi

19. [AI · desc] - 최댓값: 7\n- 특정 스킬 효과에 따라 수치가 변경됨.\n- [로보토미 E.G.O::마탄 오티스 인격 전용 효과]\n· 수치가 증가할수록 스킬 3의 기본 위력, 코인 위력 증가
   źródło: BattleKeywords.json :: dataList[id=FreischutzShotCount].desc
   EN: - Max: 7\n- Value changes depending on certain Skill effects.\n- [Lobotomy E.G.O::Magic Bullet Outis Only]\n· The higher the value, the higher the Base Power and Coin Power of Skill 3
   PL: - Maks.: 7\n- Wartość zmienia się pod wpływem określonych efektów Umiejętności.\n- [Lobotomy E.G.O::Zaczarowana Kula — tylko dla Tożsamości Outis]\n· Im wyższa wartość, tym wyższe Moc Bazowa i moc monet Umiejętności 3

20. [AI · desc] - 최댓값 : 7\n- 시선 1당 료슈에게 받는 피해량과 료슈에게 가하는 피해량 +10%\n- 사망시, 이 유닛 아군 중 시선 또는 경멸이 없거나 가장 적은 대상(집중 전투일 경우, 부위로 판정)에게 옮겨감 ('경멸 밑으로 쏟아지는 경외의 시선' 공격 도중 사망한 경우 해당 효과가 발동하지 않음)\n- 턴 종료시 수치가 7이면, 다음 턴에 경멸로 변환됨
   źródło: BattleKeywords.json :: dataList[id=GazeRyoshu].desc
   EN: - Max Stack: 7\n- Take and deal +10% damage from and against Ryōshū for every 1 Stack of Gaze\n- On death, transfers to this unit's ally (for Focused Encounters, a different Part) that has no Contempt or Gaze, or has the least Contempt or Gaze (this effect does not activate if this unit was killed during the Skill attack 'Cascading Gaze of Awe Underneath Contempt')\n- Turn End: At 7 Stacks, convert this effect into Contempt next turn
   PL: - Maks.: 7\n- Otrzymuje i zadaje +10% obrażeń od i przeciwko Ryōshū za każdą wartość Spojrzenia\n- Po śmierci przenosi się na sojusznika (w walkach skupionych: na inną część) bez Pogardy lub Spojrzenia albo z ich najmniejszą liczbą (nie aktywuje się, gdy śmierć nastąpiła podczas ataku „Kaskadowe Spojrzenie Grozy pod Pogardą”)\n- Na koniec tury, przy wartości 7, w następnej turze zamienia się w Pogardę

21. [AI · desc] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화됨\n- 강화 효과는 중첩됨\n\n· 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%\n· 흑수 - 묘 료슈 : 자신의 속도가 대상보다 빠르면, 피해량 +5%\n· 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)\n· 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)\n· 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCountHonglu].desc
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with\n- The Heishou Bolus Contamination effects can stack with each other\n\n· Heishou - Mao Adept Faust: take -5% damage from Skills\n· Heishou - Mao Ryōshū: if this unit's Speed is faster than the target's, deal +5% damage\n· Heishou - Mao Outis: inflict +1 Rupture Count On Hit with Unopposed Attacks (once per turn)\n· Heishou - Si Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)\n· Heishou - Si Gregor: Gain +1 Poise Count when dealing Rupture damage (once per turn)
   PL: - Maks.: 11\n- Władca Hongyuan Hong Lu zyskuje wzmocnienia zależnie od Heishou, z którym wykonał połączenie\n- Efekty się kumulują\n\n· Wataha Heishou - Przodownik Gałęzi Mao Faust: otrzymywane obrażenia od Umiejętności -5%\n· Wataha Heishou - Gałąź Mao Ryōshū: jeśli Szybkość przewyższa cel, zadawane obrażenia +5%\n· Wataha Heishou - Gałąź Mao Outis: trafienie atakiem niekwestionowanym zwiększa Licznik Rozerwania o 1 (raz na turę)\n· Wataha Heishou - Gałąź Si Rodion: trafienie krytyczne nadaje 1 Rozerwania (do 3 razy na turę)\n· Wataha Heishou - Gałąź Si Gregor: zadanie obrażeń Rozerwaniem zyskuje 1 Licznik Oddechu (raz na turę)

22. [AI · desc] - 홍원 군주 홍루 인격과 연계를 진행한 횟수\n- 최댓값 : 2\n- 턴 시작시 수치 1 당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCount].desc
   EN: - Number of times this unit activated combo with The Lord of Hongyuan Hong Lu Identity\n- Max Stack: 2\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Up for every Stack
   PL: - Liczba wykonanych połączeń z Tożsamością Władcy Hongyuan Hong Lu\n- Maks.: 2\n- Na początku tury za każdą wartość: 1 Wzrost Poziomu Ataku i 1 Wzrost Poziomu Obrony

23. [AI · desc] - 특수 원호 방어\n- 최댓값 : 1\n- 홍원 군주 홍루가 적에게 일방공격 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고, 홍원 군주 홍루 인격의 '호위' 스킬을 복사하여 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=HeishouSupportProtect].desc
   EN: - Unique Assist Defense\n- Max Stack: 1\n- When The Lord of Hongyuan Hong Lu is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then, copy and use The Lord of Hongyuan Hong Lu's 'Lordsguard' Skill\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n- Expires at Turn End
   PL: - Specjalna Obrona Wsparcia\n- Maks.: 1\n- Gdy Władca Hongyuan Hong Lu ma zostać zaatakowany atakiem niekwestionowanym wroga, zużywa 1 wartości, by przekierować cel ataku na siebie, i kopiuje Umiejętność „Straż” tej Tożsamości\n- Gdy Obrona Wsparcia jest u wielu sojuszników, pierwszeństwo ma ten z najwyższą wartością\n- Liczy się jako Obrona Wsparcia i jest wliczana do jej wartości\n- Znika na koniec tury

24. [AI · desc] - 최댓값 : 11\n- 수치 당, 매 턴 시작시 아래 효과 얻음\n· 1 당 속도 최댓값 1 증가 (최대 5), 자신의 스킬 피해량 +1%\n· 2 당 속도 최솟값 1 증가 (최대 2), 방어 레벨 증가 1 얻음 (최대 5)\n· 3 당 공격 레벨 증가 1 얻음 (최대 3)\n· 5 이상이면, 피해량 증가 1 얻고, 모든 흑수 인격에게 공격 레벨 증가 1 부여
   źródło: BattleKeywords.json :: dataList[id=HeishouSynergy].desc
   EN: - Max Stack: 11\n- Gain the following effects based on Stack:\n· For every 1 Stack, gain 1 Max Speed (max 5) and deal +1% damage with Skills\n· For every 2 Stack, gain 1 Min Speed (max 2) and 1 Defense Level Up (max 5)\n· For every 3 Stack, gain 1 Offense Level Up (max 3)\n· At 5+ Stack, gain 1 Damage Up and apply 1 Offense Level Up to all Heishou Pack Identities
   PL: - Maks.: 11\n- Na początku każdej tury zyskuje efekty zależnie od wartości:\n· Za każdą wartość: maksymalna Szybkość +1 (maks. 5) i zadawane obrażenia Umiejętnościami +1%\n· Za każde 2 wartości: minimalna Szybkość +1 (maks. 2) i 1 Wzrost Poziomu Obrony (maks. 5)\n· Za każde 3 wartości: 1 Wzrost Poziomu Ataku (maks. 3)\n· Przy 5 lub więcej: 1 Wzrost Obrażeń i 1 Wzrost Poziomu Ataku dla wszystkich Tożsamości Heishou

25. [AI · desc] - 최댓값 : 4\n- 약지 소속 인격에게 받는 피해량 +(수치 x 2.5)% \n· 공격자가 약지 소속이면서 야수파 소속이면, 대신 받는 피해량 +(수치×5)%\n- 전투 시작 시 수치만큼 출혈, 침잠, 출혈 횟수, 침잠 횟수 중 무작위로 1씩 얻음\n- 전투 종료 시 이 효과가 소멸되고 찢긴 색채 [루주], 찢긴 색채 [블뢰] 수치가 절반으로 감소 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=IntenseColorsRodion].desc
   EN: - Max Stack: 4\n- Take +(Stack x 2.5)% damage from The Ring-faction Identities\n· If the attacker is in both The Ring faction and School of Fauvism faction, take +(Stack x 5)% damage instead\n- Combat Start: Randomly gain 1 Bleed, 1 Sinking, 1 Bleed Count, or 1 Sinking Count (Stack) times\n- Combat End: This effect expires. Halve Mauled Color [Rouge] and Mauled Color [Bleu] Stacks on this unit (rounded down)
   PL: - Maks.: 4\n- Otrzymuje +(wartość x 2,5)% obrażeń od Tożsamości Stronnictwa Serdecznego\n· Jeśli atakujący należy zarówno do Stronnictwa Serdecznego, jak i do Szkoły Fowizmu, otrzymuje zamiast tego +(wartość x 5)% obrażeń\n- Na początku walki losowo zyskuje po 1 Krwawienia, Zatonięcia, Licznika Krwawienia lub Licznika Zatonięcia (tyle razy, ile wynosi wartość)\n- Po zakończeniu walki efekt znika, a stosy Rwanej Barwy [Rouge] i Rwanej Barwy [Bleu] maleją o połowę (zaokrąglona w dół)

26. [AI · desc] 이 효과가 있는 대상에게 에드가 가문 치프 버틀러 료슈의 스킬이 강화됨.\n턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=MarkOfButler].desc
   EN: Enhances Edgar Family Chief Butler Ryōshū Skills against targets with this effect.\nTurn End: reduce the Count by 1
   PL: Wzmacnia Umiejętności Ryōshū, Chief Butler Rodu Edgarów, przeciwko celom z tym efektem.\nNa koniec tury maleje o 1

27. [AI · name] 버.표
   źródło: BattleKeywords.json :: dataList[id=MarkOfButler].name
   EN: B.M.
   PL: Oznaczenie Butlera

28. [AI · desc] 인격의 기본 정신력 감소 조건에 의한 정신력 감소량
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultDecrease_Typo].desc
   EN: Amount of SP lost due to the Identity's 'Base factors decreasing Sanity(SP)'
   PL: Ilość traconej Poczytalności z warunków bazowych zmniejszających Poczytalność Tożsamości

29. [AI · desc] 인격의 기본 정신력 증가 조건에 의한 정신력 회복량
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultIncrease_Typo].desc
   EN: Amount of SP healed due to the Identity's 'Base factors increasing Sanity(SP)'
   PL: Ilość regenerowanej Poczytalności z warunków bazowych zwiększających Poczytalność Tożsamości

30. [AI · desc] - 특수 출혈\n- 최댓값 : 10\n- 턴 종료시 수치 1 감소\n\n- 이 효과의 수치가 감소할 때, 감소량 1당 효과 보유자의 출혈 위력이 1 증가하고 색욕 피해 3 받음\n\n- 전장에 적 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 있으면, 턴 종료시 이 효과 보유자가 라브젝트(l'abject) 1 얻음
   źródło: BattleKeywords.json :: dataList[id=NiddlePinAlly].desc
   EN: - Unique Bleed\n- Max Stack: 10\n- Turn End: Lose 1 Stack\n\n- When losing this effect's Stack, gain 1 Bleed Potency and take 3 Lust damage for every Stack lost\n\n- Turn End: If enemy Haute Couture::The Crimson God of Le Rouge Sinclair is on the field and this unit has this effect, this unit gains 1 L'Abject
   PL: - Szczególne Krwawienie\n- Maks.: 10\n- Na koniec tury maleje o 1\n\n- Przy utracie wartości tego efektu zyskuje 1 Mocy Krwawienia za każdą utraconą wartość i otrzymuje 3 obrażeń Żądzy\n\n- Jeśli na polu jest wroga Tożsamość Haute Couture::Czerwony Bóg Le Rouge Sinclair, na koniec tury posiadacz tego efektu zyskuje 1 L'Abject

31. [AI · desc] - 최댓값: 5\n- 모든 아군 인격에게 아래 효과 부여\n· 스킬 사용 시 각 아군의 최대 체력의 (돈키호테의 보존 위력 x 2)%만큼 보호막 얻음 (턴당 1회, 최대 10%)\n\n- 모든 르누아르 소속 아군 인격에게 아래 효과 부여\n· 공격 레벨 +(돈키호테의 보존 위력/3) (소수점 버림, 최대 2)\n· 방어 레벨 +(돈키호테의 보존 위력/2) (소수점 버림, 최대 3)\n\n- 모든 적에게 아래 효과 부여\n· 속도 최솟값, 최댓값 -1 (이 효과로 속도 최솟값, 최댓값이 1 미만이 되지 않음)\n· 진동 폭발 시 받는 흐트러짐 피해량 +10%\n· 충전 횟수 또는 특수 충전을 소모하는 스킬로 받는 피해량 +10% (르누아르 소속 아군 인격의 스킬이면, 대신 2배로 적용)\n\n- 턴 종료 시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=OathFieldDonQuixote].desc
   EN: - Max Stack: 5\n- Apply the following effect on all allied Identities:\n  · On Skill Use, each ally gains Shield equal to (Preservation Potency on Don Quixote x 2)% of their respective max HP (once per turn, max 10%)\n\n- Apply the following effects on all "Le Noir" allied Identities:\n  · Offense Level +(Preservation Potency on Don Quixote / 3) (rounded down; max 2)\n  · Defense Level +(Preservation Potency on Don Quixote / 2) (rounded down; max 3)\n\n- Apply the following effects on all enemies:\n  · Min & Max Speed -1 (this effect cannot reduce Min & Max Speed below 1)\n  · Stagger Threshold raised by Tremor Burst +10%\n  · Take +10% damage from Skills that consume Charge Count or Unique Charge (from "Le Noir" allied Identities' Skills, take +20% damage instead)\n\n- Turn End: Lose 1 Stack
   PL: - Maks.: 5\n- Nadaje następujący efekt wszystkim sojuszniczym Tożsamościom:\n· Przy użyciu Umiejętności każdy sojusznik zyskuje Tarczę równą (Moc Zachowania Don Quixote x 2)% swojego maks. HP (raz na turę, maks. 10%)\n\n- Nadaje następujące efekty wszystkim sojuszniczym Tożsamościom Le Noir:\n· Poziom Ataku +(Moc Zachowania Don Quixote / 3) (zaokrąglona w dół, maks. 2)\n· Poziom Obrony +(Moc Zachowania Don Quixote / 2) (zaokrąglona w dół, maks. 3)\n\n- Nadaje następujące efekty wszystkim wrogom:\n· Minimalna i maksymalna Szybkość -1 (ten efekt nie obniża Minimalnej i maksymalnej Szybkości poniżej 1)\n· Przy Wybuchu Drżenia otrzymuje +10% obrażeń Przełamaniem\n· Otrzymuje +10% obrażeń od Umiejętności zużywających Liczniki Ładunku lub Szczególny Ładunek (z Umiejętności sojuszniczych Tożsamości Le Noir zamiast tego otrzymuje +20%)\n\n- Na koniec tury maleje o 1

32. [AI · desc] - 최댓값: 4\n- 색욕 속성 스킬로 받는 피해량 +10%\n• 공격 대상이 <라만차랜드> 소속 인격이면 스킬 속성에 상관없이 받는 피해량 +20%\n• 수치가 최댓값이면 <라만차랜드> 소속 인격에게 가하는 피해량 -20%\n- 적중 혹은 피격한 스킬 종료 후 1 감소
   źródło: BattleKeywords.json :: dataList[id=ParadeConcentration].desc
   EN: - Max Stack: 4\n- Take +10% damage from Lust Skills\n• If the target is a <La Manchaland> Identity, take +20% damage regardless of the Skill's Affinity\n• At max Stack, deal -20% damage against <La Manchaland> Identities\n- Lose 1 Stack either after this unit's Skill hits and ends or after the Skill that attacked this unit hits and ends
   PL: - Maks.: 4\n- Otrzymuje +10% obrażeń od Umiejętności Żądzy\n• Jeśli atakującym jest Tożsamość <La Manchaland>, otrzymuje +20% obrażeń niezależnie od atrybutu Umiejętności\n• Przy maksymalnej wartości zadaje -20% obrażeń Tożsamościom <La Manchaland>\n- Maleje o 1 po trafieniu i zakończeniu własnej Umiejętności lub Umiejętności, która zaatakowała jednostkę

33. [AI · desc] - 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘이 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 5 (스킬당 1회, 턴당 2회)\n- 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘에게 스킬 적중시 대상이 중지 - 원한 1 추가로 얻음 (스킬당 1회, 턴당 2회,각 인격 별로 적용)\n- 턴 종료 시 사라짐
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookSpiderOutis].desc
   EN: - Against units that have this effect, The House of Spiders: The Middle Nursefather Outis and The House of Spiders: The Middle Apprentice Ishmael heal 5 SP On Hit using a Skill (once per Skill, 2 times per turn)\n- On Hit using a Skill against The House of Spiders: The Middle Nursefather Outis, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- On Hit using a Skill against The House of Spiders: The Middle Apprentice Ishmael, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- Expires at Turn End
   PL: - Gdy Dom Pająków: Piastun ze Środkowego Palca Outis lub Dom Pająków: Uczeń ze Środkowego Palca Ishmael trafi Umiejętnością jednostkę z tym efektem, regeneruje 5 Poczytalności (raz na Umiejętność, 2 razy na turę)\n- Gdy ta jednostka trafi Umiejętnością Dom Pająków: Piastun ze Środkowego Palca Outis, zyskuje ona dodatkowo 1 wartości Środkowy - Uraza (raz na Umiejętność, 2 razy na turę, osobno dla każdej Tożsamości)\n- Gdy ta jednostka trafi Umiejętnością Dom Pająków: Uczeń ze Środkowego Palca Ishmael, zyskuje ona dodatkowo 1 wartości Środkowy - Uraza (raz na Umiejętność, 2 razy na turę, osobno dla każdej Tożsamości)\n- Znika na koniec tury

34. [AI · desc] - 자신을 포함한 아군이 체력 피해를 받으면, 피해량만큼 맺혀가는 응어리 얻음\n- 추모 패시브가 조건을 무시하고 최대 효과로 발동함\n- 오만 공명 시 자신을 제외한 모든 검계 소속 아군에게 본국검 - 진전 전수를 부여함\n- ‘육참’ 사용 시 이 스킬 종료 시까지\n· 자신의 체력이 10 미만으로 내려가지 않음 (턴당 1회)\n· 합 위력이 (자신의 호흡 위력 / 2)만큼 감소 (소수점 버림)\n- '골단' 사용 시 호흡 4 얻음\n\n※ 본국검 - 진전 전수 효과\n- 기본 공격 스킬의 최종 위력이 (전장의 검계 소속 아군 수 / 3)만큼 증가 (최대 2, 소수점 버림)\n- 자신이 검계 살수면, 기본 스킬의 최종 위력 +1, 피해량 +(120 / 코인 수)%\n- 턴 종료 시 다음 턴에 신속 1 얻고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimPersonal].desc
   EN: - When an ally, including this unit, takes HP damage, gain Growing Resentment equal to damage taken\n- In Memoriam Passive now ignores conditionals and activates at max potential\n- When activating Pride Reson., apply Swordplay of the Homeland - The True Essence on all Blade Lineage allies other than this unit\n\n- On Using "Yield My Flesh", until Skill End:\n· This unit's HP does not drop below 10 (once per turn)\n· Lose (Poise on self / 2) Clash Power (rounded down)\n- On Using "To Claim Their Bones", gain 4 Poise\n\n※ Sword of the Homeland - The True Essence effects:\n- Base Attack Skills gain Final Power +(# of Blade Lineage allies on the field / 3) (max 2, rounded down)\n- If this unit is a Blade Lineage Salsu, Base Skills gain Final Power +1 and deal +(120 / # of Coins)% damage\n- Turn End: Gain 1 Haste next turn and this effect expires
   PL: - Gdy sojusznik, łącznie z tą jednostką, otrzyma obrażenia HP, zyskuje Narastający Żal równy otrzymanym obrażeniom\n- Pasyw Pamięci aktywuje się z pominięciem warunków, z pełnym efektem\n- Przy Rezonansie Pychy nadaje Szermierkę Ojczyzny - Prawdziwy Przekaz wszystkim sojusznikom Rodu Ostrza poza tą jednostką\n- Przy użyciu Umiejętności „Rzeź Ciała”, do końca tej Umiejętności:\n· HP tej jednostki nie spada poniżej 10 (raz na turę)\n· Traci Mocy Starcia równe (Moc Oddechu / 2) (zaokrąglona w dół)\n- Przy użyciu Umiejętności „Zmiażdżyć kości” zyskuje 4 Oddechu\n\n※ Efekty Szermierki Ojczyzny - Prawdziwego Przekazu\n- Moc Końcowa bazowych Umiejętności ataku rośnie o (liczba sojuszników Rodu Ostrza na polu / 3) (maks. 2, zaokrąglona w dół)\n- Jeśli ta jednostka to Zabójca Rodu Ostrza, bazowe Umiejętności zyskują Moc Końcową +1 i zadają +(120 / liczba monet)% obrażeń\n- Na koniec tury zyskuje w następnej turze 1 Pośpiechu, po czym ten efekt znika

35. [AI · desc] - 기본 공격 스킬의 최종 위력이 (전장의 검계 소속 아군 수 / 3)만큼 증가 (최대 2, 소수점 버림)\n- 자신이 검계 살수면, 기본 스킬의 최종 위력 +1, 피해량 +(120 / 코인 수)%\n- 턴 종료 시 다음 턴에 신속 1 얻고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimSatgat].desc
   EN: - Base Attack Skills gain Final Power +(# of Blade Lineage allies on the field / 3) (max 2, rounded down)\n- If this unit is a Blade Lineage Salsu, Base Skills gain Final Power +1 and deal +(120 / # of Coins)% damage\n- Turn End: Gain 1 Haste next turn and this effect expires
   PL: - Moc Końcowa bazowych Umiejętności ataku rośnie o (liczba sojuszników Rodu Ostrza na polu / 3) (maks. 2, zaokrąglona w dół)\n- Jeśli ta jednostka to Zabójca Rodu Ostrza, bazowe Umiejętności zyskują Moc Końcową +1 i zadają +(120 / liczba monet)% obrażeń\n- Na koniec tury zyskuje w następnej turze 1 Pośpiechu, po czym ten efekt znika

36. [AI · desc] - 최댓값: 1\n- 시지프 소속 인격에게 스킬로 받는 피해량 +20%\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 이번 턴에 수감자의 스킬로 받은 체력 피해(보호막 피해 포함)의 5%만큼 고정 피해를 받음\n- 사망 시 자신의 최대 체력의 10%만큼 무작위 아군 1명에게 고정 피해를 줌 (집중 전투인 경우, 부위로 판정)
   źródło: BattleKeywords.json :: dataList[id=SewingKingMark].desc
   EN: - Max Stack: 1\n- Take +20% damage from "Sisyphe" Identities\n- Turn End: Gain 1 Bind next turn\n- Turn End: Take fixed damage equal to 5% of HP damage (including Shield damage) taken from the Sinners' Skills\n- On death, deal fixed damage equal to 10% of this unit's max HP on 1 random ally (in Focused Encounters, a Part)
   PL: - Maks.: 1\n- Otrzymuje +20% obrażeń od Tożsamości Sisyphe\n- Na koniec tury zyskuje w następnej turze 1 Spętania\n- Na koniec tury otrzymuje obrażenia stałe równe 5% obrażeń HP (łącznie z obrażeniami Tarczy) otrzymanych od Umiejętności więźniów\n- Po śmierci zadaje obrażenia stałe równe 10% własnego maks. HP 1 losowemu sojusznikowi (w walkach skupionych: części)

37. [AI · desc] - 특수 침잠\n- 최댓값: 10\n- 수치 1당, 나태 속성, 우울 속성 스킬로 피격 시 받는 피해량 +1%\n- 수치가 최댓값에 도달하면 우울 취약 1 얻음(턴당 1회). 자신의 침잠 위력만큼 우울 피해를 받은 후 소멸 (침잠 횟수 1 감소)\n- 효과를 가진 채 사망하면 정신력이 가장 높은 아군 1명에게 수치의 절반만큼 부여 (소수점 버림)\n- 턴 시작 시 출전 인원 중 LCA 소속 인격이 없으면 소멸
   źródło: BattleKeywords.json :: dataList[id=SheutFracture].desc
   EN: - Unique Sinking\n- Max Stack: 10\n- For every Stack, take +1% more damage from Sloth and Gloom Skills\n- At max Stack, gain 1 Gloom Fragility (once per turn), take Gloom damage equal to Sinking Potency on self (lose 1 Sinking Count), then expires\n- If the unit that has this effect dies, transfer half of its Stack to its ally that has the highest SP (rounded down)\n- Turn Start: If there are no LCA Identities on the field, expires
   PL: - Szczególne Zatonięcie\n- Maks.: 10\n- Za każdą wartość: +1% otrzymywanych obrażeń od Umiejętności Lenistwa i Przygnębienia\n- Przy maksymalnej wartości zyskuje 1 Wrażliwości na Przygnębienie (raz na turę), otrzymuje obrażenia Przygnębieniem równe własnej Mocy Zatonięcia (traci 1 Licznik Zatonięcia), po czym znika\n- Po śmierci nosiciela przenosi połowę stosów (zaokrąglona w dół) na sojusznika z najwyższą Poczytalnością\n- Na początku tury znika, jeśli w składzie nie ma Tożsamości LCA

38. [AI · desc] - 최댓값 : 1\n- 거미집의 검 료슈의 기본 공격 스킬로 받는 피해 +5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoFuture].desc
   EN: - Max Stack: 1\n- Take +5% damage from Blade of the House of Spiders Ryōshū's Base Attack Skills
   PL: - Maks.: 1\n- Otrzymuje +5% obrażeń od bazowych Umiejętności ataku Ostrza Domu Pająków Ryōshū

39. [AI · desc] - 최댓값 : 4\n- 사망한 아군 거미집 아비 인격 1명당 수치 1 증가\n- 사망한 아군 거미집 인격에 따라 고유 효과 얻음\n- 수치당 받는 피해 -7.5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEntangle].desc
   EN: - Max Stack: 4\n- Gain 1 Stack for every defeated The House of Spiders Nursefather Identity\n- Gain a different unique effect based on which of The House of Spiders ally was defeated\n- Take -7.5% damage for every Stack
   PL: - Maks.: 4\n- Zyskuje 1 wartości za każdą pokonaną Tożsamość sojuszniczego Ojca Domu Pająków\n- Zyskuje unikalny efekt zależnie od tego, która sojusznicza Tożsamość Domu Pająków poległa\n- Otrzymuje -7,5% obrażeń za każdą wartość

40. [AI · desc] 아군 인격을 스킬 대상으로 지정할 수 있음\n스킬 자동 지정 시 또는 일반 전투인 경우, 편성 순서가 가장 빠른 아군을 우선 지정\n- 대상이 아군이면, 공격이 적중하지 않고 수비 스킬을 발동시키지 않음 (합가능 수비 포함)\n아군을 지정했으면, 전투 시작시 스킬 발동
   źródło: BattleKeywords.json :: dataList[id=SupportAlly].desc
   EN: Skills can target allied Identities\nUpon auto-targeting Skills, or in Regular Encounters, prioritize the ally with the earliest Deployment Order\n- If target is an ally, the attack does not hit, and does not trigger Defense Skills (including Clashable Defense Skills)\nIf target is an ally, activate this Skill at Combat Start
   PL: Umiejętności mogą namierzać sojusznicze Tożsamości\nPrzy automatycznym namierzaniu Umiejętności lub w zwykłych walkach priorytet ma sojusznik z najwcześniejszą kolejnością rozmieszczenia\n- Jeśli celem jest sojusznik, atak nie trafia i nie wywołuje Umiejętności Obrony (łącznie z obroną zdatną do Starcia)\nJeśli namierzono sojusznika, Umiejętność aktywuje się na początku walki

41. [AI · desc] - 최댓값: 2\n- 이 효과가 있는 턴 동안 ‘크리틱’을 사용할 수 없음\n- 턴 시작시 정신력 5 회복\n- 턴 종료시 1 감소\n- 이 버프 소멸 시 (전장에 있는 스튜던트 인격 수)만큼 다음 턴에 경의를 얻음
   źródło: BattleKeywords.json :: dataList[id=TestWaitDocentRodion].desc
   EN: - Max Stack: 2\n- Cannot use "Critique" during the turn this unit has this effect\n- Turn Start: Heal 5 SP\n- Turn End: Lose 1 Stack\n- When this effect expires, gain L'Hommage next turn equal to the number of The Ring Student Identities on the field
   PL: - Maks.: 2\n- W turze posiadania tego efektu nie można użyć „Krytyki”\n- Na początku tury regeneruje 5 Poczytalności\n- Na koniec tury maleje o 1\n- Po zniknięciu wzmocnienia zyskuje w następnej turze tyle L'Hommage, ile Tożsamości Studentów Serdecznego jest na polu

42. [AI · desc] - 가하는 피해량 +10%\n- 약지 야수파 도슨트 로쟈의 ‘크리틱’ 스킬 코인 재사용 시 정신력 3 회복 (턴당 1회)\n- 턴 시작 시 약지 야수파 도슨트 로쟈에게 레플렉시옹이 없으면 소멸
   źródło: BattleKeywords.json :: dataList[id=TestWaitingMeursault].desc
   EN: - Deal +10% damage\n- On Reuse of a Coin in The Ring Fauvist Docent Rodion's "Critique" Skill, heal 3 SP (once per turn)\n- Turn Start: If The Ring Fauvist Docent Rodion does not have Réflexion, this effect expires
   PL: - Zadawane obrażenia +10%\n- Przy ponownym użyciu monety Umiejętności „Krytyka” Docentki Fowizmu Serdecznego Palca Rodion regeneruje 3 Poczytalności (raz na turę)\n- Na początku tury znika, jeśli Docentka Fowizmu Serdecznego Palca Rodion nie ma Réflexion

43. [AI · desc] - 최댓값 : 2\n- 자신의 기본 스킬의 기본 위력 +1\n- 전투 시작시 가장 왼쪽 슬롯에 더하기 코인 스킬을 장착한 인격의 정신력 4 회복, 빼기 코인 스킬을 장착한 인격의 정신력 4 감소 (수감자 별 턴당 1회)\n· 해당 효과로 대상의 정신력이 -40 미만으로 내려가지 않음\n- 전투 시작시 더하기 코인 스킬을 장착한 인격의 정신력이 40 이상이거나 빼기 코인 스킬을 장착한 인격의 정신력이 -40 이하이면, 해당 인격에게 나태 피해량 증가 1 부여 (수감자 별 턴당 1회)\n· 해당 인격이 르누아르 소속이면, 추가로 기본 위력 증가 1 부여\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=TimeToListenHonglu].desc
   EN: - Max Stack: 2\n- Base Skill Base Power +1\n- Combat Start (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills in their leftmost Slots heal 4 SP\n  · Identities that equipped Minus Coin Skills in their leftmost Slots lose 4 SP (this effect cannot reduce the unit's SP below -40)\n- Combat Start: Apply 1 Sloth DMG Up on the following Identities (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills and have 40 or higher SP; Le Noir Identities additionally gain 1 Base Power Up\n  · Identities that equipped Minus Coin Skills and have -40 or lower SP; Le Noir Identities additionally gain 1 Base Power Up\n- Turn End: Lose 1 Stack
   PL: - Maks.: 2\n- Moc Bazowa własnych bazowych Umiejętności +1\n- Na początku walki regeneruje 4 Poczytalności Tożsamości z Umiejętnościami Monet Plus w skrajnie lewych slotach i odbiera 4 Poczytalności Tożsamości z Umiejętnościami Monet Minus (raz na turę na więźnia)\n· Ten efekt nie obniża Poczytalności celu poniżej -40\n- Na początku walki nadaje 1 Wzrostu Obrażeń Lenistwa następującym Tożsamościom (raz na turę na więźnia):\n· Tożsamości z Umiejętnościami Monet Plus, których Poczytalność wynosi 40 lub więcej; Tożsamości Le Noir zyskują dodatkowo 1 Wzrost Mocy Bazowej\n· Tożsamości z Umiejętnościami Monet Minus, których Poczytalność wynosi -40 lub mniej; Tożsamości Le Noir zyskują dodatkowo 1 Wzrost Mocy Bazowej\n- Na koniec tury maleje o 1

44. [AI · desc] 자신의 맥동 위력에 따라 아래 효과 얻음\n- 2 ~ : 출혈로 받는 피해량 -25%\n- 3 ~ : 기본 스킬의 출혈 위력 및 횟수 부여량 +1\n- 4 ~ : 기본 스킬의 기본 위력 +1\n\n- 속도 최솟값, 최댓값 +1\n- 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n- 르루주 소속 아군 인격(자신 포함)에게 다음 효과 적용\n· 속도 최솟값, 최댓값 +1\n· 충전 횟수를 소모하는 스킬의 효과 발동에 필요한 횟수가 부족하면, 부족한 횟수 1당 뷔페 1을 소모하여 자신의 충전 횟수 1 증가
   źródło: BattleKeywords.json :: dataList[id=TransformSinclair].desc
   EN: Gain all of the following effects based on Pulsation Potency on self:\n- 2+: Take -25% damage from Bleed\n- 3+: Base Skills inflict +1 more Bleed Potency and Count\n- 4+: Base Skill Base Power +1\n\n- Min & Max Speed +1\n- When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\n- Apply the following effects to "Le Rouge" allied Identities (including this unit):\n  · Min & Max Speed +1\n  · If there is not enough Charge Count to activate the effects of Skills that consume Charge Count, consume 1 Buffet to gain 1 Charge Count for every missing Charge Count required for activation
   PL: Zyskuje następujące efekty zależnie od własnej Mocy Pulsacji:\n- 2 lub więcej: otrzymuje -25% obrażeń od Krwawienia\n- 3 lub więcej: bazowe Umiejętności nadają o 1 więcej Mocy i Liczników Krwawienia\n- 4 lub więcej: Moc Bazowa bazowych Umiejętności +1\n\n- Minimalna i maksymalna Szybkość +1\n- Po otrzymaniu obrażeń, które obniżają HP do 0, HP nie spada poniżej 1 w tej turze (raz na walkę)\n\n- Stosuje następujące efekty u sojuszniczych Tożsamości Le Rouge (łącznie z tą jednostką):\n· Minimalna i maksymalna Szybkość +1\n· Jeśli Liczników Ładunku jest za mało, by aktywować efekty Umiejętności je zużywających, zużywa 1 Bufetu za każdy brakujący Licznik Ładunku, zyskując 1 Licznik Ładunku

45. [AI · desc] - 최댓값 : 2\n- 수치만큼 공격 레벨 -1\n- 경청의 시간을 보유한 인격이 있을 때, 르누아르 소속 인격에게 받는 피해량 +(수치 x 10)%\n- 경청의 시간을 보유한 인격이 있을 때, 턴 종료시 1 감소 (이 효과를 부여한 인격이 퇴각 및 사망했으면, 소멸)
   źródło: BattleKeywords.json :: dataList[id=WarinessHonglu].desc
   EN: - Max Stack: 2\n- Lose Offense Level equal to Stack\n- If there is an Identity that has Time to Listen, take +(Stack x 10)% damage from "Le Noir" Identities\n- Turn End: If there is an Identity that has Time to Listen, lose 1 Stack (if the Identity that inflicted this effect has been defeated or Retreated, expires)
   PL: - Maks.: 2\n- Poziom Ataku -1 za wartość\n- Gdy istnieje Tożsamość posiadająca Czas Uważnego Słuchu, otrzymuje +(wartość x 10)% obrażeń od Tożsamości Le Noir\n- Gdy istnieje Tożsamość posiadająca Czas Uważnego Słuchu, na koniec tury maleje o 1 (znika, jeśli nadająca Tożsamość poległa lub się wycofała)

46. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 돈키호테의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkGreen].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Don Quixote\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Fiksera Biura Klin Don Quixote\n- Na koniec tury zyskuje 1 Licznik Drżenia\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin

47. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 싱클레어의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkYellow].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Sinclair\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Fiksera Biura Klin Sinclaira\n- Na koniec tury zyskuje 1 Licznik Drżenia\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin
