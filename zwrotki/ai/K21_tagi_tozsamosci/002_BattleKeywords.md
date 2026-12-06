# Zwrotka AI K21 — tagi Tożsamości (UnitKeyword) i odwołania do nich w formach Tłumacza

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K21_tagi_tozsamosci.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 8

1. [AI · desc] - 최댓값 : 999\n- 해당 장소에서 발생한 출혈 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함\n- 아군 중 같은 턴에 혈찬을 소모하는 상위 권속이 있으면, 해당 캐릭터가 혈찬을 소모할 때까지 혈찬을 소모할 수 없음
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner].desc
   EN: - Max Value: 999\n- Stores all Bleed damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters\n- If there is a higher Kindred among the allies who also consumes Bloodfeast, this unit cannot consume Bloodfeast until that ally consumes it first.
   PL: - Maks. wartości: 999\n- Przechowuje obrażenia Krwawienia zadane w tym miejscu\n- Resetuje się przy zmianie miejsca walki\n- Wartość jest współdzielona przez wszystkie postacie\n- Jeżeli wśród sojuszników jest wyższy krewniak, który w tej samej turze zużywa Krwawą ucztę, ta jednostka nie może jej zużyć, dopóki nie zrobi tego tamten sojusznik

2. [AI · name] 자식을 등진 어버이를 처단하여 모든 죄악감을 짊어진 어느 혈귀에 대하여
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FragmentOfHopeTwoSancho].name
   EN: Of how a certain Bloodfiend came to bear the guilt of patricide alone.
   PL: O pewnym Krwiopijcy, który po zabiciu rodzica wziął całą winę na siebie,

3. [AI · desc] - 최댓값 : 50\n- 피주머니 사망 시, 2 얻음\n- 혈귀 사망 시, 3 얻음\n- 턴 시작 시, 누적 소모한 수치 5당 취약 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=IncompleteParade].desc
   EN: - Max Value: 50\n- Gain 2 when a Bloodbag dies\n- Gain 3 when a Bloodfiend dies\n- Turn Start: gain 1 Fragile every time this unit consumes 5 cumulative Stack
   PL: - Maks. wartości: 50\n- Zyskuje 2, gdy ginie Bukłak Krwi\n- Zyskuje 3, gdy ginie Krwiopijca\n- Na początku tury zyskuje 1 Wrażliwości za każde 5 skonsumowanych stosów

4. [AI · name] 일렁임【혈귀】
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SwirlingBlood].name
   EN: Shimmering【Bloodfiend】
   PL: Drgnięcie【Krwiopijca】

5. [AI · name] 신(心) - 지혜성
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LittleFingerBoss_Shin].name
   EN: Shin (心) - Dihui Star
   PL: Shin (心) - Gwiazda Mądrości Ziemi

6. [AI · name] 지혜성도
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PhantomIncisionTotal].name
   EN: Dihui Star's Blade
   PL: Ostrze Gwiazdy Mądrości Ziemi

7. [AI · name] 지혜성도
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionTotalID].name
   EN: Dihui Star's Blade
   PL: Ostrze Gwiazdy Mądrości Ziemi

8. [AI · desc] 새로운 적이 증원되면, 전투 시작 시 해당 적에게 출혈 5, 출혈 횟수 3 부여. 아군에 <혈귀>가 있다면, 위 조건 만족 시 모든 적의 출혈을 1회 발동시키고, 모든 적의 출혈 횟수 1 감소
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR514].desc
   EN: When backup enemies enter the battle, inflict 5 Bleed and +3 Bleed against them at Combat Start. If there is a <Bloodfiend> among allies: when above conditions are met: activate Bleed on all enemies once and reduce their Bleed Count by 1
   PL: Gdy wzmocnienia wprowadzą nowych wrogów, na początku ich walki nakłada na nich 5 Krwawienia i 3 Licznika Krwawienia. Jeśli wśród sojuszników jest <Krwiopijca>, po spełnieniu powyższego warunku wywołuje Krwawienie wszystkich wrogów i maleje Licznik Krwawienia wszystkich wrogów o 1
