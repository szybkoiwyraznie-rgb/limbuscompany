# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 265

1. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: BattleKeywords-BossRaid.json :: dataList[id=HugeIrritationReflectrial].desc
   EN: - Turn Start: Gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Convert the final Coins of "Double Slash - Blast" and "Triple Slash - Blast" to Unbreakable Coins
   PL: - Na początku tury zyskuje 1 Wzrost Obrażeń i 1 Wzrost Mocy za każde 15% utraconego HP (każdy maks. 5)\n- Umiejętności nakładają o 3 więcej Siły Wstrząsu i o 1 więcej Licznika Wstrząsu\n- Jeżeli Szybkość tej jednostki jest wyższa od Szybkości celu o 3 lub więcej, zadaje obrażenia +(różnica Szybkości względem celu x 5)% (maks. 40%)\n- Ostatnie Monety Umiejętności „Podwójne cięcie – Wybuch” i „Potrójny cios – Wybuch” zamieniają się w Niezniszczalne Monety

2. [AI · name] 반복 재생 반복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleEat].name
   EN: Repeat on Repeat
   PL: Powtórka w pętli

3. [AI · name] 끔찍한 반복 재생
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleTerror].name
   EN: Horribly Infinite Replay
   PL: Straszliwa nieskończona powtórka

4. [AI · name] 르누아르 우스티드 원단
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirBindArmor].name
   EN: Le Noir: Worsted
   PL: Le Noir: wełna czesankowa

5. [AI · desc] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 가하는 피해량 +50%\n- 수셰프가 스킬 '앗! 제 식사시간인거예요' 사용 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeHungry].desc
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- At 3 Stacks, deal +50% damage\n- Expires when Sous Chef uses the "Aah! I'm on lunch break, you hear?" Skill
   PL: - Maks. ładunków: 3\n- Poziom Ataku +1 za każdy ładunek\n- Przy 3 ładunkach zadaje obrażenia +50%\n- Znika, gdy Zastępca szefa kuchni użyje Umiejętności „Ach! To czas mojego posiłku, jasne?”

6. [AI · desc] - 수셰프가 적에게 일방 공격을 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고 원호 방어 전용 스킬 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n- 턴 종료 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeShield].desc
   EN: - When Sous Chef is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then use Assist Defense-exclusive Skill\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n- Expires at Turn End
   PL: - Gdy Zastępca szefa kuchni ma otrzymać Atak Jednostronny od wroga, zużywa 1 ładunek, aby przekierować celowanie wroga na siebie, i używa Umiejętności zarezerwowanej dla Obrony Wsparcia\n- Jeżeli kilku sojuszników posiada Obronę Wsparcia, pierwszeństwo ma ten z najwyższą liczbą ładunków\n- Ten efekt liczy się jako Obrona Wsparcia i jest uwzględniany przy obliczaniu ładunków Obrony Wsparcia\n- Znika na koniec tury

7. [AI · desc] - 최댓값 : 30\n- 수치만큼 방어 레벨 증가\n- 경청에 대한 감사를 보유한 대상에게 피격 시 경청에 대한 감사 수치만큼 감소 (인격 별로 턴당 2회)\n- '들어줘서… 고맙다…' 스킬 합 패배 시 5 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=UnresolvedFeelings].desc
   EN: - Max Stack: 30\n- Gain Defense Level equal to Stack\n- When hit by target that has "Gratitude for Listening", lose Stack equal to "Gratitude for Listening" (2 times per turn per Identity)\n- On Clash Lose using the "Thank you... for listening..." Skill, lose 5 Stacks
   PL: - Maks. ładunków: 30\n- Zyskuje Poziom Obrony równy liczbie ładunków\n- Przy trafieniu przez cel posiadający „Wdzięczność za Wysłuchanie” traci ładunki w liczbie jego ładunków (2 razy na turę na Tożsamość)\n- Po przegranej w Starciu Umiejętnością „Dziękuję… że słuchaliście…” traci 5 ładunków

8. [AI · name] 표류 관성
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ChargeKhaki].name
   EN: Inertia of Drifting
   PL: Bezwładność dryfu

9. [AI · desc] 통제자에게 공격 스킬을 지정하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictBoss].desc
   EN: - Combat Start: When the Overseer is targeted with an Attack Skill, this effect expires, and the attacker gains 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Gdy na początku walki Umiejętność ataku celuje w Nadzorcę, ten efekt znika, a atakujący zyskuje 1 Naruszenia Zasad garbarni\nNa koniec tury ten efekt znika

10. [AI · desc] 수비 스킬을 장착하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDef].desc
   EN: - Combat Start: When a Defense Skill is equipped, this effect expires and gain 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Jeżeli na początku walki wyposażono Umiejętności obrony, ten efekt znika, a jednostka zyskuje 1 Naruszenia Zasad garbarni\nNa koniec tury ten efekt znika

11. [AI · name] 태너리 규칙 위반
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDenied].name
   EN: Tannery Rule Violation
   PL: Naruszenie Zasad garbarni

12. [AI · desc] 무두질된 죄수에게 공격 스킬을 지정하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictMob].desc
   EN: - Combat Start: When Tanned Prisoner is targeted with an Attack Skill, this effect expires, and the attacker gains 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Gdy na początku walki Umiejętność ataku celuje w Wygarbowanego Więźnia, ten efekt znika, a atakujący zyskuje 1 Naruszenia Zasad garbarni\nNa koniec tury ten efekt znika

13. [AI · desc] 공격 스킬을 장착하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음 (EGO 스킬 제외)\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictTier1].desc
   EN: - Combat Start: When an Attack Skill is equipped, this effect expires and gain 1 Tannery Rule Violation (excluding E.G.O Skills)\n- Turn End: This effect expires
   PL: Jeżeli na początku walki wyposażono Umiejętność ataku, ten efekt znika, a jednostka zyskuje 1 Naruszenia Zasad garbarni (z wyłączeniem Umiejętności E.G.O)\nNa koniec tury ten efekt znika

14. [AI · flavor] ‘수셰프는 마음이 뜨끈한거예요. 자신감이 배부른 거예요!’
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SapsareeGold].flavor
   EN: "Sous-chef has a warm, hearty heart, you hear? Sous-chef is stuffed full of confidence, you hear?!"
   PL: „Zastępca szefa kuchni ma serce gorące, jasne? Zastępca szefa kuchni jest nabity pewnością siebie, jasne?!”

15. [AI · name] 따갑게 내리쬐는 햇살[수셰프]
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SapsareeGold].name
   EN: Shower of Stinging Sunshine [Sous Chef]
   PL: Parzące Promienie Słońca [Zastępca szefa kuchni]

16. [AI · desc] - 대상에게 속박이 있으면, 출혈 위력 및 횟수 부여량 +1\n- 스킬 사용시 메인 타겟이 염색실이나 타르 염료를 보유했으면, 해당 스킬의 최종 위력 +1, 가하는 피해량 +20%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SpreadingDye].desc
   EN: - If target has Bind, inflict 1 more Bleed Potency and Bleed Count\n- On Skill Use, if the main target has Dyed Thread or Tar Dye, the said Skill gains Final Power +1 and deals +20% damage
   PL: - Jeżeli cel posiada Spętanie, nakłada o 1 więcej Siły Krwawienia i Licznika Krwawienia\n- Przy użyciu Umiejętności, jeżeli główny cel posiada Farbiarnię lub Barwnik Smołowy, ta Umiejętność zyskuje Moc Końcową +1 i zadaje obrażenia +20%

17. [AI · name] 염색실
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThreadDye].name
   EN: Dyed Thread
   PL: Farbiarnia

18. [AI · name] 정지
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].name ; dataList[id=GoldenFabricWarderSecondPhase].name ; dataList[id=GoldenFabricWarderThirdPhase].name
   EN: Stillness
   PL: Zatrzymanie

19. [AI · flavor] 그 무엇도 보장해 주지 않는 절망적 자유 속에서도, 시지프 백화점 안에서만큼은 설계와 시선에 따라 재단되고, 유지되는 축복을 누릴 수 있다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneBlueprint].flavor
   EN: Amid the freedom of despair that promises nothing, Grand Magasin Sisyphe alone offers a blessing: to be cut to measure by design and gaze, and in doing so, be given certainty and continuity.
   PL: Nawet w rozpaczliwej wolności, która niczego nie gwarantuje, wewnątrz Dom Towarowy Sisyphe można cieszyć się błogosławieństwem bycia skrojonym wedle projektu i spojrzenia — i utrwalonym.

20. [AI · name] 강박
   źródło: BattleKeywords-a1c5p1.json :: dataList[id=AaCePaBa].name
   EN: Compulsion
   PL: Przymus

21. [AI · name] 앙갚음
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBe].name ; dataList[id=AaCePbBf].name
   EN: Vengeance
   PL: Odwet

22. [AI · name] 표식
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBa].name
   EN: Marked
   PL: Naznaczenie

23. [AI · name] 포획
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBl].name
   EN: Capture
   PL: Pochwycenie

24. [AI · desc] 턴 시작 시 수치 1당 정신력 3 회복.\n회피 실패 시, 죄책감의 무게 스킬 사용 시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBo].desc
   EN: Turn Start: Heal 3 SP per value.\nDecreases when using Weight of Guilt after failing Evade.\nTurn End: If at 0, get Staggered.
   PL: Na początku tury odzyskuje 3 Poczytalności za wartość.\nMaleje przy nieudanym Uniku i użyciu „Ciężaru winy”.\nNa koniec tury przy 0 — Przełamanie.

25. [AI · name] 폭발하는 분노
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBc].name
   EN: Explosive Wrath
   PL: Wybuchowy gniew

26. [AI · name] 깊은 상실
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBd].name
   EN: Deep Bereavement
   PL: Głęboka strata

27. [AI · desc] - 이번 턴동안 피해 받지 않고 공격 종료시, 열등감 1 부여 이후 소멸\n- 최대 1
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBe].desc
   EN: - If this unit does not take damage during this turn, inflict 1 Inferiority Complex at Attack End then expires\n- Max Stack: 1
   PL: - Przez tę turę nie otrzymuje obrażeń, a po zakończeniu ataku nakłada 1 Kompleksu niższości, po czym znika\n- Maks. 1

28. [AI · name] 열등감
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBf].name
   EN: Inferiority Complex
   PL: Kompleks niższości

29. [AI · name] 깊은 상실
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBe].name
   EN: Deep Bereavement
   PL: Głęboka strata

30. [AI · desc] 공격자에게 폭발하는 분노가 있으면 받는 피해 +100%
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBh].desc
   EN: If the attacker has Explosive Wrath, take +100% damage
   PL: Jeżeli atakujący posiada Wybuchowy gniew, otrzymuje +100% obrażeń

31. [AI · name] 찢어지는 마음
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBn].name
   EN: Breaking Heart
   PL: Pękające serce

32. [AI · name] 각오
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBo].name
   EN: Determination
   PL: Determinacja

33. [AI · name] 찢긴 마음
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBq].name
   EN: Broken Heart
   PL: Rozdarte serce

34. [AI · name] 방해하지마
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBs].name
   EN: Away With You
   PL: Nie przeszkadzaj

35. [AI · desc] - 최댓값 : 999\n- 해당 장소에서 발생한 출혈 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함\n- 아군 중 같은 턴에 혈찬을 소모하는 상위 권속이 있으면, 해당 캐릭터가 혈찬을 소모할 때까지 혈찬을 소모할 수 없음
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner].desc
   EN: - Max Value: 999\n- Stores all Bleed damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters\n- If there is a higher Kindred among the allies who also consumes Bloodfeast, this unit cannot consume Bloodfeast until that ally consumes it first.
   PL: - Maks. wartości: 999\n- Przechowuje obrażenia Krwawienia zadane w tym miejscu\n- Resetuje się przy zmianie miejsca walki\n- Wartość jest współdzielona przez wszystkie postacie\n- Jeżeli wśród sojuszników jest wyższy Pokrewny, który w tej samej turze zużywa Krwawą ucztę, ta jednostka nie może jej zużyć, dopóki nie zrobi tego tamten sojusznik

36. [AI · name] 혈찬
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner].name
   EN: Bloodfeast
   PL: Krwawa uczta

37. [AI · desc] - 최댓값 : 999\n- 이번 전투 동안 누적 소모한 혈찬이 표시됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].desc
   EN: - Max Value: 999\n- Displays the total amount of Bloodfeast consumed in this Encounter
   PL: - Maks. wartości: 999\n- Wyświetla łączną liczbę Krwawej uczty skonsumowanej w tej walce

38. [AI · name] 누적 소모 혈찬
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].name
   EN: Bloodfeast Consumed
   PL: Skonsumowana Krwawa uczta

39. [AI · desc] - 최댓값 : 30\n- 핏빛 가위날 3단계\n- 턴 시작시 수치 5당 공격 레벨 증가 2, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorThree].desc
   EN: - Max Value: 30\n- Stage 3 Blood-tinged Scissorblades\n- Turn Start: gain 2 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartości: 30\n- Krwawe ostrza nożyc 3. stopnia\n- Na początku tury zyskuje 2 Wzrostu Poziomu Ataku i 1 Spadek Poziomu Obrony za każde 5 wartości\n- Służy Umiejętnościom specjalnym

40. [AI · name] 핏빛 가위날 III
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorThree].name
   EN: Blood-tinged Scissorblades III
   PL: Krwawe ostrza nożyc III

41. [AI · desc] - 최댓값 : 20\n- 핏빛 가위날 2단계\n- 턴 시작시 수치 5당 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorTwo].desc
   EN: - Max Value: 20\n- Stage 2 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartości: 20\n- Krwawe ostrza nożyc 2. stopnia\n- Na początku tury zyskuje 1 Wzrost Poziomu Ataku i 1 Spadek Poziomu Obrony za każde 5 wartości\n- Służy Umiejętnościom specjalnym

42. [AI · name] 핏빛 가위날 II
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorTwo].name
   EN: Blood-tinged Scissorblades II
   PL: Krwawe ostrza nożyc II

43. [AI · desc] - 최댓값 : 10\n- 핏빛 가위날 1단계\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissor].desc
   EN: - Max Value: 10\n- Stage 1 Blood-tinged Scissorblades\n- Used for special skills
   PL: - Maks. wartości: 10\n- Krwawe ostrza nożyc 1. stopnia\n- Służy Umiejętnościom specjalnym

44. [AI · name] 핏빛 가위날
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissor].name
   EN: Blood-tinged Scissorblades
   PL: Krwawe ostrza nożyc

45. [AI · desc] 사망 시\n- 혈찬 30 증가\n- 가장 수량이 적은 E.G.O 자원 2 증가\n- 다음 턴에 자신과 같은 팀의 캐릭터의 모든 물리 내성이 0.1 증가. 이 효과는 중첩됨. (최대 5)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodShooting].desc
   EN: On Death:\n- Bloodfeast +30\n- gain 2 E.G.O resource for the least-owned E.G.O resource\n- Next turn: all allies gain 0.1 to all Phys. Resistances. This effect can stack. (max 5)
   PL: Po śmierci\n- Krwawa uczta +30\n- Zyskuje 2 Zasoby E.G.O najmniej posiadanego Grzechu\n- W następnej turze wszystkie odporności fizyczne postaci z jego drużyny rosną o 0,1. Ten efekt się kumuluje. (maks. 5)

46. [AI · desc] <집중 전투 전용>\n집중 공격을 부여한 캐릭터가 대상 슬롯의 집중 공격 수치에 따라 다음 효과를 얻음\n1스택: 합 위력 +1\n2스택: 기본 위력 + 1\n3스택: 기본 위력 + 1, 코인 위력 + 1\n- 부여한 캐릭터가 한 턴 동안 집중 공격이 부여된 슬롯에 공격을 성공하지 못하면, 소멸.\n- 부여한 캐릭터가 다른 슬롯에 이 효과를 부여하면 소멸.\n- 부여된 슬롯에 다른 캐릭터의 집중 공격이 부여될 경우, 교체됨.\n- 다음 턴 시작시 제거된 슬롯에 집중 공격이 있었다면, 해당 부위의 모든 슬롯에 부여된 집중 공격을 편성 순서 순으로 재배치함.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].desc
   EN: <Focused Encounters Only>\nThe unit that inflicted this Focused Attack gains the following effects based on the target Slot's Focused Attack Stack.\n  · 1x Stack: Gain Clash Power +1\n  · 2x Stack: Gain Base Power +1\n  · 3x Stack: Gain Base Power +1 and Coin Power +1\n- Expires if, for a turn, the unit that inflicted it fails to hit the Slot inflicted with their Focused Attack.\n- Expires if the unit that inflicted Focused Attack inflicts it on a different Slot.\n- Replaced if a different unit inflicts Focused Attack on a Slot already inflicted with Focused Attack.\n- At the start of the next turn, if a Slot inflicted with Focused Attack is no longer present, rearrange all Focused Attacks inflicted against the Slots of that Part in the order of Deployment
   PL: <Wyłącznie walki skupione>\nJednostka, która nałożyła Skupiony atak, zyskuje następujące efekty zależnie od liczby stosów Skupionego ataku na celu slocie\n1 stos: Moc Starcia +1\n2 stosy: Moc Bazowa +1\n3 stosy: Moc Bazowa +1, Moc Monety +1\n- Znika, jeżeli przez turę nakładająca jednostka nie trafi slotu z nałożonym swoim Skupionym atakiem.\n- Znika, gdy jednostka, która nałożyła Skupiony atak, nałoży go na inny slot.\n- Zastępowany, gdy inna postać nałoży Skupiony atak na slot, który go już ma.\n- Na początku następnej tury, jeżeli slot z Skupionym atakiem już nie istnieje, Ataki Skupione nałożone na wszystkie sloty tej części są przearanżowane według kolejności rozmieszczenia

47. [AI · name] 집중 공격 - 뫼르소
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].name
   EN: Focused Attack - Meursault
   PL: Skupiony atak - Meursault

48. [AI · name] 집중 공격
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttack].name
   EN: Focused Attack
   PL: Skupiony atak

49. [AI · name] 노쇠
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=StarvingBarberOne].name ; dataList[id=StarvingBarberTwo].name
   EN: Withered
   PL: Zgrzybiałość

50. [AI · name] 피로 물든 손
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloodyHand].name
   EN: Bloodied Hand
   PL: Ręka zbroczona krwią

51. [AI · desc] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 3당 공격 레벨 증가 1 얻음 (최대 3)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +1\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 1을 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +1
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_2nd].desc
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 3 Stack (max 3)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +1 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 1 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +1
   PL: - Efekty zdobywające Kwitnący Cierń zdobywają zamiast tego ten efekt\n- Maks. wartości: 10\n- Na początku tury zyskuje 1 Wzrost Poziomu Ataku za każde 3 stosy (maks. 3)\n- Gdy otrzymuje obrażenia od Umiejętności, nakłada na atakującego Krwawienie równe stosom i traci 1 stos (zaokrąglone w górę)\n- Umiejętności tej jednostki nakładają przy trafieniu o 1 więcej Siły Krwawienia i Licznika Krwawienia\n- Gdy sojusznik (poza sobą) nakłada Monetą Umiejętności Wzrost Poziomu Ataku lub Wzrost Poziomu Obrony, nakłada dodatkowo 1 Wzrost Mocy Starcia na następną turę\n- Umiejętności zużywające Krwawą ucztę zyskują Moc Monety +1

52. [AI · summary] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +1\n아군일 경우 합 위력 증가 1 부여\n혈찬 소모 스킬일 경우 코인 위력 +1
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_2nd].summary
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +1 more Bleed Potency & Count\nApply 1 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +1
   PL: Nakłada na atakującego Krwawienie równe stosom\nNakłada o 1 więcej Siły Krwawienia i Licznika Krwawienia\nSojusznikom nakłada 1 Wzrost Mocy Starcia\nJeżeli Umiejętność zużywa Krwawą ucztę, Moc Monety +1

53. [AI · desc] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 2당 공격 레벨 증가 1 얻음 (최대 5)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +2\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 2를 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +2, 피해량 +50%\n- '퍼레이드는 영원히 반복될거야' 스킬 사용 시, 체력을 회복하는 대신 그 수치만큼 정신력을 회복
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_3rd].desc
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 2 Stack (max 5)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +2 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 2 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +2 and deal +50% damage\n- When using 'The Parade Repeats for Eternity' Skill, instead of healing HP, heal the same value as SP
   PL: - Efekty zdobywające Kwitnący Cierń zdobywają zamiast tego ten efekt\n- Maks. wartości: 10\n- Na początku tury zyskuje 1 Wzrost Poziomu Ataku za każde 2 stosy (maks. 5)\n- Gdy otrzymuje obrażenia od Umiejętności, nakłada na atakującego Krwawienie równe stosom i traci 1 stos (zaokrąglone w górę)\n- Umiejętności tej jednostki nakładają przy trafieniu o 2 więcej Siły Krwawienia i Licznika Krwawienia\n- Gdy sojusznik (poza sobą) nakłada Monetą Umiejętności Wzrost Poziomu Ataku lub Wzrost Poziomu Obrony, nakłada dodatkowo 2 Wzrostu Mocy Starcia na następną turę\n- Umiejętności zużywające Krwawą ucztę zyskują Moc Monety +2 i zadają +50% obrażeń\n- Przy użyciu Umiejętności „Parada powtarza się wiecznie” zamiast leczyć HP, leczy tę samą liczbę Poczytalności

54. [AI · summary] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +2\n아군일 경우 합 위력 증가 2 부여\n혈찬 소모 스킬일 경우 코인 위력 +2, 피해량 +50%
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_3rd].summary
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +2 more Bleed Potency & Count\nApply 2 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +2 and deal +50% damage
   PL: Nakłada na atakującego Krwawienie równe stosom\nNakłada o 2 więcej Siły Krwawienia i Licznika Krwawienia\nSojusznikom nakłada 2 Wzrostu Mocy Starcia\nJeżeli Umiejętność zużywa Krwawą ucztę, Moc Monety +2 i +50% obrażeń

55. [AI · desc] - 최댓값 : 50\n- 피주머니 사망 시, 2 얻음\n- 혈귀 사망 시, 3 얻음\n- 턴 시작 시, 누적 소모한 수치 5당 취약 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=IncompleteParade].desc
   EN: - Max Value: 50\n- Gain 2 when a Bloodbag dies\n- Gain 3 when a Bloodfiend dies\n- Turn Start: gain 1 Fragile every time this unit consumes 5 cumulative Stack
   PL: - Maks. wartości: 50\n- Zyskuje 2, gdy ginie Bukłak Krwi\n- Zyskuje 3, gdy ginie Krwiożerca\n- Na początku tury zyskuje 1 Wrażliwości za każde 5 skonsumowanych stosów

56. [AI · name] 노쇠
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingDolcineaOne].name ; dataList[id=StarvingDolcineaServant].name ; dataList[id=StarvingPriestOne].name
   EN: Withered
   PL: Zgrzybiałość

57. [AI · desc] 이번 전투 동안 누적 소모한 혈찬
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].desc
   EN: Total Bloodfeast consumed in this Encounter
   PL: Łączna liczba Krwawej uczty skonsumowanej w tej walce

58. [AI · name] 공용 누적 소모 혈찬
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].name
   EN: Bloodfeast Consumed (shared)
   PL: Krwawa uczta (wspólna)

59. [AI · desc] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 20\n- 기본값 : 10\n- 수치 6당 공격 레벨 1 증가
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_2nd].desc
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 20\n- Base Value: 10\n- Gain 1 Offense Level for every 6 Stack
   PL: - Efekty zdobywające Rękę zbroczoną krwią zdobywają zamiast tego ten efekt\n- Maks. wartości: 20\n- Wartość bazowa: 10\n- Zyskuje 1 Poziomu Ataku za każde 6 stosów

60. [AI · name] 피로 물든 손 II
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_2nd].name
   EN: Bloodied Hand II
   PL: Ręka zbroczona krwią II

61. [AI · desc] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 30\n- 기본값 : 20\n- 공격 위력 1 증가\n- 수치가 30이면, 자신의 스킬 적중시 파열 2, 파열 횟수 1 추가로 부여\n- 수치가 30이면, 자신의 스킬 적중시 자신과 공격 대상에게 서로 출혈 3 부여
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_3rd].desc
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 30\n- Base Value: 20\n- Gain 1 Attack Power\n- At 30 Stack: On Hit with this unit's Skill, inflict additional 2 Rupture and +1 Rupture Count\n- At 30 Stack: On Hit with this unit's Skill, inflict 3 Bleed both on self and against the target
   PL: - Efekty zdobywające Rękę zbroczoną krwią zdobywają zamiast tego ten efekt\n- Maks. wartości: 30\n- Wartość bazowa: 20\n- Zyskuje 1 Mocy Ataku\n- Przy 30 stosach Umiejętności tej jednostki nakładają przy trafieniu dodatkowe 2 Rozdarcia i +1 Licznika Rozdarcia\n- Przy 30 stosach Umiejętności tej jednostki nakładają przy trafieniu po 3 Siły Krwawienia na sobie i na celu

62. [AI · name] 피로 물든 손 III
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_3rd].name
   EN: Bloodied Hand III
   PL: Ręka zbroczona krwią III

63. [AI · name] 황금가지의 강제 조율
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ConfinementOfGoldenBranch].name
   EN: The Golden Bough's Forced Arbitration
   PL: Wymuszony arbitraż Złotej Gałęzi

64. [AI · name] 한 방울의 양분
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=OneDropNutrition].name
   EN: A Drop of Nourishment
   PL: Kropla pożywienia

65. [AI · name] 다시 도는 피의 충동
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength].name
   EN: Returning Bloodlust
   PL: Powracająca żądza krwi

66. [AI · desc] - 위력 최댓값 : 10\n- 횟수 최댓값 : 4\n- 출혈 피해를 10 받을 때마다, 위력 1 증가.\n- 피격시 자신에게 스킬 효과로 출혈, 특수 출혈이 부여될 때마다 출혈 2를 얻고, 공격자에게 출혈 1을 부여함. (턴 당 최대 5회)\n· 이 효과의 위력이 10이면, 위 효과 발동 시 추가로 출혈 횟수가 1 증가함.\n- 턴 종료 시 횟수 1 감소\n- 전투 종료 시 위력 10 또는 횟수 1이면, 버프가 소멸하고 (위력 x 10)만큼 색욕 피해를 받음.\n- 부여 대상이 사망하거나 버프 소멸 시 (위력 x 10)만큼 혈찬 증가, 부여 대상의 모든 아군 유닛에게 (위력 x 2)만큼 색욕 피해를 입힘 (최소 1)
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RoseWedge].desc
   EN: - Max Potency: 10\n- Max Count: 4\n- Gain 1 Potency every time this unit takes 10 Bleed damage\n- When gaining Bleed or 'Unique Bleed' from getting hit, gain 2 Bleed and inflict 1 Bleed against the Attacker. (5 times per turn)\n· At 10 Potency, gain +1 Bleed Count as well when triggering the above effect.\n- Turn End: lose 1 Count\n- Combat End: at 10 Potency or 1 Count, this effect expires, and this unit takes (Potency x 10) Lust damage.\n- If the unit inflicted with this effect dies, or when this effect expires: increase Bloodfeast by (Potency x 10), and deal (Potency x 2) Lust damage against all of its allies (min 1)
   PL: - Maks. Siły: 10\n- Maks. Licznika: 4\n- Zyskuje 1 Siły za każde otrzymanie 10 obrażeń Krwawienia\n- Przy otrzymaniu od trafienia Krwawienia lub Specjalnego Krwawienia z efektu Umiejętności zyskuje 2 Krwawienia i nakłada 1 Krwawienie na atakującego. (maks. 5 razy na turę)\n· Przy 10 Siły, podczas wywołania powyższego efektu, zyskuje dodatkowo +1 Licznika Krwawienia.\n- Na koniec tury traci 1 Licznika\n- Po zakończeniu walki, przy 10 Siły lub 1 Liczniku, efekt znika, a jednostka otrzymuje (Siła x 10) obrażeń Żądzy.\n- Przy śmierci jednostki z tym efektem lub zniknięciu efektu: Krwawa uczta rośnie o (Siła x 10), a wszyscy sojusznicy jednostki otrzymują (Siła x 2) obrażeń Żądzy (min. 1)

67. [AI · name] 굶주림과 노쇠
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingDonqui].name
   EN: Starved and Withered
   PL: Głód i zgrzybiałość

68. [AI · name] 노쇠
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingPriestTwo].name
   EN: Withered
   PL: Zgrzybiałość

69. [AI · desc] - 사기 저하\n- 공격 위력 증가 2, 취약  1 얻음, 속도 최댓값 2 증가\n- 체력 회복량 30% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 2, 방어 레벨 감소 2 얻음.
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_LowMorale].desc
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Fragile; raise max Speed value by 2\n- Heal +30% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 2 Offense Level Up and 2 Defense Level Down
   PL: - Niskie Morale\n- Zyskuje 2 Wzrostu Mocy Ataku i 1 Wrażliwości; Maks. Szybkość +2\n- Leczenie HP +30%\n- Na koniec tury, jeżeli wartość Powracającej żądzy krwi jest niższa niż na początku tury, w następnej turze zyskuje 2 Wzrostu Poziomu Ataku i 2 Spadek Poziomu Obrony.

70. [AI · desc] - 패닉\n- 공격 위력 증가 2, 신속 2, 취약 2 얻음\n- 체력 회복량 50% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 3, 방어 레벨 감소 5 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_Panic].desc
   EN: - Panic\n- Gain 2 Attack Power Up, 2 Haste, and 2 Fragile\n- Heal +50% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 3 Offense Level Up and 5 Defense Level Down
   PL: - Panika\n- Zyskuje 2 Wzrostu Mocy Ataku, 2 Pośpiechu i 2 Wrażliwości\n- Leczenie HP +50%\n- Na koniec tury, jeżeli wartość Powracającej żądzy krwi jest niższa niż na początku tury, w następnej turze zyskuje 3 Wzrostu Poziomu Ataku i 5 Spadek Poziomu Obrony.

71. [AI · name] 닳아버린 마음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WornHeart].name
   EN: Ailing Heart
   PL: Zużyte serce

72. [AI · name] E.G.O 침식 - N사
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeReplica].name
   EN: E.G.O Corrosion - N Corp.
   PL: Korozja E.G.O - N Corp.

73. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=HugeIrritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Blast' to Unbreakable Coins
   PL: - Na początku tury zyskuje 1 Wzrost Obrażeń i 1 Wzrost Mocy za każde 15% brakującego HP (każdy maks. 5)\n- Umiejętności nakładają na wrogów o 3 więcej Siły Wstrząsu i +1 Licznika Wstrząsu\n- Jeżeli Szybkość tej jednostki jest o 3 lub więcej większa od Szybkości celu, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 20%)\n- Ostatnie Monety „Podwójnego cięcia - Wybuch” i „Potrójnego ciosu - Wybuch” stają się Niezniszczalnymi Monetami

74. [AI · desc] - 턴 시작 시, 잃은 체력 20%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 3)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +2\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경\n- 특정 패턴 시, 이 버프가 신(心) - 천퇴성[天退星]으로 변경
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Irritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 20% missing HP on self (max 3 each)\n- Inflict +2 more Tremor Potency with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coin of 'Triple Slash - Blast' to an Unbreakable Coin\n- This buff changes into Shin (心) - Tiantui Star [天退星] when using a specific pattern
   PL: - Na początku tury zyskuje 1 Wzrost Obrażeń i 1 Wzrost Mocy za każde 20% brakującego HP (każdy maks. 3)\n- Umiejętności nakładają na wrogów o 2 więcej Siły Wstrząsu\n- Jeżeli Szybkość tej jednostki jest o 3 lub więcej większa od Szybkości celu, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 20%)\n- Ostatnia Moneta „Potrójnego ciosu - Wybuch” staje się Niezniszczalną Monetą\n- Przy określonym wzorcu ten buff zmienia się w Shin (心) - Gwiazdę Tiantui [天退星]

75. [AI · name] 발악
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=OutpouringAnger].name
   EN: Rampage
   PL: Ostatni zryw

76. [AI · name] 끓어오르는 분노
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971a].name
   EN: Boiling Wrath
   PL: Wrzący gniew

77. [AI · name] 끈질김
   źródło: BattleKeywords-a1c9116.json :: dataList[id=Persistent].name
   EN: Persistence
   PL: Nieustępliwość

78. [AI · desc] - 최댓값: 20\n- '엄지 제자 - 루치오'와 합을 진행할 시 '엄지 제자 - 루치오'의 스킬 위력과 피해량 증가\n- 매 턴마다 '엄지 제자 - 루치오'와 합을 하지 않으면 턴 종료 시 소멸
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DuelEdge].desc
   EN: - Max Stack: 20\n- 'The Thumb Apprentice - Lucio' gains Skill Power and deals more damage with every Clash with this unit\n- Expires at Turn End if this unit did not Clash with 'The Thumb Apprentice - Lucio' this turn
   PL: - Maks. wartości: 20\n- W Starciu z „Uczniem Kciuka - Lucio” Umiejętności tego wroga zyskują Siłę i zadają więcej obrażeń\n- Znika na koniec tury, jeżeli w tej turze nie odbyło się Starcie z „Uczniem Kciuka - Lucio"

79. [AI · desc] - '엄지 제자 - 루치오'와 합을 진행할 시 합 위력 -1\n- '엄지 제자 - 루치오'에게 가하는 피해량 -20%
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HostageCharon].desc
   EN: - When Clashing with 'The Thumb Apprentice - Lucio', Clash Power -1\n- Deal -20% damage to 'The Thumb Apprentice - Lucio'
   PL: - W Starciu z „Uczniem Kciuka - Lucio” Moc Starcia -1\n- Zadaje -20% obrażeń „Uczniowi Kciuka - Lucio"

80. [AI · name] 엄지 아비의 명령
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=TeachersCommand].name
   EN: The Thumb Nursefather's Command
   PL: Rozkaz Ojca Kciuka

81. [AI · name] 관망
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LvDownLittleFingerBoss].name
   EN: Silent Regard
   PL: Obserwacja z dystansu

82. [AI · desc] - 스킬 슬롯 수 +1\n- 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuParrySoji].desc
   EN: - Skill Slot +1\n- Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (1 raz na turę)\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

83. [AI · desc] - 최댓값: 30\n- 공격 스킬로 가하는 피해량 -20%\n- 가속탄을 소모하는 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 턴 시작 시 10 증가\n- 수치가 30이면, ‘예지안’으로 변환
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOff].desc
   EN: - Max Stack: 30\n- Attack Skills deal -20% damage\n- Convert all Coins on Skills that spend Acceleration Round to Unbreakable Coins\n- Turn Start: Gain 10 Stack\n- At 30 Stack, convert into "Eye of Precognition"
   PL: - Maks. stosów: 30\n- Umiejętności ataku zadają -20% obrażeń\n- Wszystkie Monety Umiejętności zużywających Pocisk Przyspieszenia stają się Niezniszczalnymi Monetami\n- Na początku tury rośnie o 10\n- Przy 30 stosach zamienia się w „Oko przewidywania”

84. [AI · name] 예지안 과열
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOff].name
   EN: Eye of Precognition - Overheat
   PL: Oko przewidywania - Przegrzanie

85. [AI · name] 예지안
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOn].name
   EN: Eye of Precognition
   PL: Oko przewidywania

86. [AI · desc] - 버프, 체력, 정신력이 갱신되지 않는 행동 불가능 상태가 되고, 이 캐릭터와 연결된 신체관극이 생성됨
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].desc
   EN: - Enter an 'immobilized' state where this unit's buffs, HP, and SP cannot be changed. Forms a Corpus Theater connected to this unit
   PL: - Przechodzi w stan „Unieruchomienia”, w którym buffy, HP i Poczytalność nie mogą się zmieniać. Tworzy Teatr Ciał połączony z tą postacią

87. [AI · name] 신체관극
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].name
   EN: Corpus Theater
   PL: Teatr Ciał

88. [AI · name] 가속하는 미래
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LookingFuture].name
   EN: Accelerating Future
   PL: Przyspieszająca przyszłość

89. [AI · name] 천살성상[天殺星傷]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].name
   EN: Tiansha Star's Bladewound [天殺星傷]
   PL: Rana gwiazdy niebobójczej

90. [AI · name] E.G.O 감응도 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly].name ; dataList[id=LvUpHohenheimBigBird].name
   EN: E.G.O Attunement Boost
   PL: Wzrost dostrojenia E.G.O

91. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 수감자 및 조력자의 퇴각 관련 기능이 작동하지 않음\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObservationTheRings].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- The Sinners & Assist Units' Retreat-related abilities do not activate\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Podstawowy Poziom Ataku -20\n- Podstawowy Poziom Obrony -20\n- Funkcje wycofania Grzeszników i jednostek wsparcia nie działają\n- Jeżeli Uczennica Serdecznego Palca jest gotów do walki, na początku tury zyskuje 7 Ochrony

92. [AI · name] 신(心) - 발렌치나
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessionAndGreed].name
   EN: Shin (心) - Valencina
   PL: Shin - Valencina

93. [AI · name] 중지 - 원한 문신 [<s>큰 형님</s>]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].name
   EN: The Middle - Vengeance Tattoo [<s>Great Brother</s>]
   PL: Środkowy - Tatuaż urazy [<s>Wielki brat</s>]

94. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능 (아군 포함)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat (including allies)
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe (w tym sojuszników)

95. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- Cannot Retreat
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- Wycofanie niemożliwe

96. [AI · desc] - 스킬 슬롯 수 +3\n소지 아비에게 가하는 피해량 +50%\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].desc
   EN: - Skill Slot +3\n- Deal +50% damage to The Pinky Nursefather\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +3\nZadaje +50% obrażeń Ojcu Małego Palca\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

97. [AI · name] 표지 - 미래현현
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SignAwakenSinclair].name
   EN: Sign - Manifestation of the Future
   PL: Znak - Objawienie Przyszłości

98. [AI · desc] 모든 수감자 및 조력자가 신체관극이 되면 전투에서 패배함
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SpecimenTheRings].desc
   EN: Lose the Encounter when all Sinners and Assist Units fall under the effect of Corpus Theater
   PL: Walka kończy się porażką, gdy wszyscy Grzesznicy i jednostki wsparcia przechodzą w Teatr Ciał

99. [AI · desc] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’ 모든 공격 스킬의 타겟으로 지정됨
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TeachersPrey].desc
   EN: Fix this unit's Speed to 1; all Attack Skills of "The Thumb Nursefather - Valencina" targets this unit
   PL: Szybkość zostaje zablokowana na 1; wszystkie Umiejętności ataku „Ojca Kciuka - Valenciny” celują w tę jednostkę

100. [AI · desc] 중지 아비 - 마티아스나 중지 제자 - 키라가 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 7 (스킬당 1회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VengeanceBookSpider].desc
   EN: When The Middle Nursefather - Matthias or The Middle Apprentice - Kira uses a Skill to hit a target who has this effect, they heal 7 SP (once per Skill)
   PL: Gdy Ojciec Środkowego Palca - Matthias albo Uczeń Środkowego Palca - Kira trafi Umiejętnością cel z tym efektem, odzyskuje 7 Poczytalności (1 raz na Umiejętność)

101. [AI · name] 신(心) - 어느 싱클레어
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=WillAwakenSinclair].name
   EN: Shin (心) - A Certain Sinclair
   PL: Shin - Pewien Sinclair

102. [AI · name] 취수야객
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkDrifter_LowMorale].name ; dataList[id=DrunkDrifter_Panic].name
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni

103. [AI · name] 본국태세 - 범 사냥
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipMany].name
   EN: Battleform of the Homeland - Tigerhunt
   PL: Rodzima Postawa Bojowa - Polowanie na tygrysa

104. [AI · desc] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 소멸하고 맵이 변경됨</color></mark></b></u>\n- 임경업이 퇴각한 턴 만큼 복귀 시 임경업의 본국태세에 따라 임경업이 본국검술[살]을 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoiCamera].desc
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, remove this unit and transition to a different location</color></mark></b></u>\n- When Returning to the field, based on Im Gyeong-eop's current Battleform of the Homeland, Im Gyeong-eop gains or loses (# of turns Im Gyeong-eop spent in Retreat) Swordplay of the Homeland [Sal] Stack \n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury maleje o 1\n- <color=#ff6000><mark color=#ff000040><b><u>Na początku tury przy 0 stosów znika, a mapa się zmienia</u></b></mark></color>\n- Przy powrocie Im Gyeong-eopa, zależnie od jego aktualnej Rodzimej Postawy Bojowej, zyskuje lub traci Rodzimą Szermierkę [Sal] w liczbie tur spędzonych w odwrocie\n· Rodzima Postawa Bojowa - Polowanie na Niedźwiedzia: zyskuje\n· Rodzima Postawa Bojowa - Polowanie na tygrysa: traci

105. [AI · desc] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n- 복귀 시 퇴각해있던 턴 만큼 본국태세에 따라 본국검술[살]을 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoi].desc
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, Retreat and transition into a different location</color></mark></b></u>\n- When Returning to the field, based on current Battleform of the Homeland, gain or lose (# of turns spent in Retreat) Swordplay of the Homeland [Sal] Stack\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury maleje o 1\n- <color=#ff6000><mark color=#ff000040><b><u>Na początku tury przy 0 stosów wycofuje się, a mapa się zmienia</u></b></mark></color>\n- Przy powrocie na pole, zależnie od aktualnej Rodzimej Postawy Bojowej, zyskuje lub traci Rodzimą Szermierkę [Sal] w liczbie tur spędzonych w odwrocie\n· Rodzima Postawa Bojowa - Polowanie na Niedźwiedzia: zyskuje\n· Rodzima Postawa Bojowa - Polowanie na tygrysa: traci

106. [AI · desc] - 합 위력 증가 1 , 피해량 증가 1 얻음\n- 적중 시, 머금은 피를  1 얻음\n- 이번 턴에 머금은 피를 얻지 못했다면,  매 턴 얻는 효과 대신 다음 턴에 취약 2, 신속 1, 공격 레벨 증가 4 얻음
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodyCrave].desc
   EN: - Gain 1 Clash Power Up and 1 Damage Up\n- On Hit, gain 1 Stored Blood\n- If this unit did not gain Stored Blood this turn, gain 2 Fragile, 1 Haste, and 4 Offense Level Up next turn instead of the above effect
   PL: - Zyskuje 1 Wzrost Mocy Starcia i 1 Wzrost Obrażeń\n- Przy trafieniu zyskuje 1 Zatrzymanej krwi\n- Jeżeli w tej turze nie zdobył Zatrzymanej krwi, zamiast powyższych efektów zyskuje w następnej turze 2 Wrażliwości, 1 Pośpiech i 4 Wzrostu Poziomu Ataku

107. [AI · name] 머금은 피
   źródło: BattleKeywords-mowe.json :: dataList[id=KeptBlood].name
   EN: Stored Blood
   PL: Zatrzymana krew

108. [AI · desc] - 가하는 피해량이 (대상이 보유한 신경 손상/2)%만큼 증가 (최대 15%)\n턴 시작 시, 피해량 증가 1, 취약 2 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].desc
   EN: - Deal +(Nervous Impairment on target / 2)% damage (max 15%)\n- Turn Start: gain 1 Damage Up and 2 Fragile
   PL: - Zadaje +(Uszkodzenia nerwów celu / 2)% obrażeń (maks. 15%)\nNa początku tury zyskuje 1 Wzrost Obrażeń i 2 Wrażliwości

109. [AI · desc] - 가하는 피해량이 (대상이 보유한 신경 손상)%만큼 증가 (최대 30%)\n- 턴 시작 시, 피해량 증가 2, 취약 3 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_Panic].desc
   EN: - Deal +(Nervous Impairment on target)% damage (max 30%)\n- Turn Start: gain 2 Damage Up and 3 Fragile
   PL: - Zadaje +(Uszkodzenia nerwów celu)% obrażeń (maks. 30%)\n- Na początku tury zyskuje 2 Wzrostu Obrażeń i 3 Wrażliwości

110. [AI · name] 신경 손상
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NervousImpairment].name
   EN: Nervous Impairment
   PL: Uszkodzenie nerwów

111. [AI · desc] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy na Piętnie Morza Otchłani na koniec tury otrzymują obrażenia stałe równe 5% HP i zyskują 3 Uszkodzenia nerwów\n- Morskie Postrachy na Piętnie Morza Otchłani znacznie zwiększają nakładane na Grzeszników Uszkodzenia nerwów\n- Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników\n· 1. stopień: terytorium Morskich Postrachów\n· 2. stopień: 2 Grzeszników z przodu\n· 3. stopień: 5 Grzeszników z przodu\n· 4. stopień: wszyscy Grzesznicy

112. [AI · summary] 명흔 위의 아군이 고정 피해와 신경 손상 얻음.\n명흔 위의 적이 아군에게 가하는 신경 손상 크게 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].summary
   EN: Allies on top of Nethersea Brand takes fixed damage and gain Nervous Impairment.\nGreatly increase the amount of Nervous Impairment inflicted against allies by enemies on top of Nethersea Brand
   PL: Sojusznicy na Piętnie Morza Otchłani otrzymują obrażenia stałe i zyskują Uszkodzenia nerwów.\nWrogowie na Piętnie Morza Otchłani znacznie zwiększają nakładane na sojuszników Uszkodzenia nerwów

113. [AI · desc] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników.\n- 1. stopień: terytorium Morskich Postrachów\n- 2. stopień: 2 Grzeszników z przodu\n- 3. stopień: 5 Grzeszników z przodu\n- 4. stopień: wszyscy Grzesznicy

114. [AI · desc] - 피해를 받아 공격 스킬을 사용하는 상태로 돌입\n- 참전 상태에서 턴 시작 시,\n· 모든 적에게 신경 손상 3 부여\n· 속도 최솟값, 최댓값 3 증가\n· 잃은 체력 10%당 공격 레벨 증가 1 얻음 (최대 8)\n- 참전 상태에서 턴 종료 시, 최대 체력의 10%만큼 고정 체력 피해를 입음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ParticipationMod].desc
   EN: - After taking damage, this unit has begun to use its Attack Skills.\n- Turn Start while in Combat-Ready State:\n· Inflict 3 Nervous Impairment to all enemies\n· Min & Max Speed +3\n· Gain 1 Offense Level Up for every 10% missing HP (max 8)\n- Turn End while in Combat-Ready State: take fixed damage equal to 10% HP
   PL: - Po otrzymaniu obrażeń jednostka przystępuje do używania Umiejętności ataku.\n- Na początku tury w stanie Bojowym:\n· Nakłada 3 Uszkodzenia nerwów wszystkim wrogom\n· Min. i Maks. Szybkość +3\n· Zyskuje 1 Wzrost Poziomu Ataku za każde 10% brakującego HP (maks. 8)\n- Na koniec tury w stanie Bojowym otrzymuje obrażenia stałe równe 10% HP

115. [AI · name] 참전
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ParticipationMod].name
   EN: Combat-Ready State
   PL: Wejście do walki

116. [AI · name] 시테러 동화
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   EN: Sea Terror Assimilation
   PL: Asymilacja Morskiego Postrachu

117. [AI · name] 명령 대기
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WaitingforCommandMod].name
   EN: Standby State
   PL: Oczekiwanie na rozkaz

118. [AI · name] 임전
   źródło: BattleKeywords-schema.json :: dataList[id=EngageToBattleEnemy].name
   EN: Battle Ready
   PL: Gotów do boju

119. [AI · desc] 턴 종료시\n-다음 턴에 신속, 합 위력 증가, 취약을 (시간 대여 횟수 - 1)만큼 얻음.\n- 횟수가 1이면, 턴 종료시 효과를 대신하여 다음 턴에 속박을 (시간 대여 위력-1) X 2만큼 얻음\n- 위력 1 증가, 횟수 1 감소\n- 가지고 있는 신속보다 속박이 많을 경우 시간 대여 해제, 흐트러짐 상태가 됨.
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeRentalTwo].desc
   EN: Turn End:\n- Gain (Borrowed Time Count - 1) Haste, Clash Power Up, and Fragile next turn.\n- At 1 Count, gain (2 x (Borrowed Time Stack - 1) Bind next turn instead.\n- Gain 1 Stack and lose 1 Count\n- If this unit has more Bind than it has Haste, the Borrowed Time effect expires and this unit gets Staggered.
   PL: Na koniec tury\n- Zyskuje (Licznik Pożyczonego czasu - 1) Pośpiechu, Wzrostu Mocy Starcia i Wrażliwości w następnej turze.\n- Przy 1 Liczniku zamiast powyższego efektu zyskuje (2 x (Siła Pożyczonego czasu - 1)) Spętań w następnej turze\n- Zyskuje 1 Siły i traci 1 Licznika\n- Jeżeli ma więcej Spętań niż Pośpiechu, efekt Pożyczonego czasu znika, a jednostka zostaje przełamana.

120. [AI · name] T사의 시간 대여
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeRentalTwo].name
   EN: T Corp. Borrowed Time
   PL: Pożyczony czas Korporacji T

121. [AI · name] 패닉 변경 불가
   źródło: BattleKeywords-twth.json :: dataList[id=PanicChangeLock].name
   EN: Fixed Panic
   PL: Stała panika

122. [AI · desc] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].desc ; dataList[id=DawnOfficeStigmaYThree].desc ; dataList[id=DawnOfficeStigmaYTwo].desc
   EN: - Max Stack: 30\n- On Hit using Base Skills, gain 3 Stacks\n · If the said Skill is Skill 1 used via the "Dawn Office - Seonbae" Passive, gain 1 more Stack\n · If target has Burn, gain 1 more Stack\n- Turn End: At more than 20 Stacks, gain (excess Stack / 2) Burn next turn (rounded down)\n · At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks. stosów: 30\n- Przy trafieniu podstawową Umiejętnością zyskuje 3 stosy\n · Jeśli to Umiejętność 1 użyta przez pasyw „Biuro Jutrzenka - Starszy kolega”, dodatkowo +1 stos\n · Jeśli cel ma Podpalenie, dodatkowo +1 stos\n- Na koniec tury, powyżej 20 stosów, w następnej turze otrzymuje Podpalenie równe połowie nadwyżki (zaokrąglone w dół)\n · Przy 30 stosach zamiast tego otrzymuje 5 Podpalenia i +2 Licznika Podpalenia

123. [AI · name] 새벽 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOffice_LowMorale].name ; dataList[id=DawnOffice_Panic].name
   EN: Dawn Office
   PL: Biuro Jutrzenka

124. [AI · name] 고독한 해결사
   źródło: BattleKeywords-walpu10.json :: dataList[id=LoneFixer].name
   EN: The Lone Fixer
   PL: Samotny Fikser

125. [AI · desc] 일정 턴 후에 타오르는 일격 사용
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipReady].desc
   EN: Use "Blazing Strike" after a certain number of turns
   PL: Po upływie określonej liczby tur używa „Płonącego ciosu”

126. [AI · name] 타오르는 일격 준비
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipReady].name
   EN: Readying Blazing Strike
   PL: Przygotowanie Płonącego ciosu

127. [AI · name] 깃털 방패
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipShield].name
   EN: Feather Shield
   PL: Tarcza z piór

128. [AI · name] 이글거리는 검
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipSword].name
   EN: Searing Sword
   PL: Rozżarzone ostrze

129. [AI · desc] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].desc ; dataList[id=WalpuTenWedgeMarkSilver].desc
   EN: - Max Stack: 5\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no "Wedge Office" enemies on the field, this effect expires
   PL: - Maks. stosów: 5\n- Na koniec tury zyskuje +1 Licznika Wstrząsu\n- Na początku tury, jeśli na polu nie ma wrogów z „Biura Klin”, efekt znika

130. [AI · desc] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 관통 피해량 증가 1 얻음\n- 턴 시작 시 자신을 제외하고 ‘쐐기 사무소’를 보유한 아군이 모두 사망했으면 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeOffice].desc
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- Turn Start: At 3 Stacks, gain 1 Pierce DMG Up\n- Turn Start: If all other allies that have "Wedge Office" are defeated, this effect expires
   PL: - Maks. stosów: 3\n- Poziom Ataku +1 za każdy stos\n- Od 3 stosów: na początku tury zyskuje 1 Wzrost Obrażeń Przebicia\n- Na początku tury, jeśli wszyscy inni sojusznicy z „Biurem Klin” nie żyją, efekt znika

131. [AI · name] 쐐기 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeOffice].name ; dataList[id=WedgeOffice_LowMorale].name ; dataList[id=WedgeOffice_Panic].name
   EN: Wedge Office
   PL: Biuro Klin

132. [AI · name] 붕괴 임박
   źródło: BattleKeywords-walpu4.json :: dataList[id=ImpendingCollapse].name
   EN: Imminent Decay
   PL: Nieuchronny rozpad

133. [AI · desc] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속도 20을 얻고 아르카나 슬레이브를 사용함
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcana].desc
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack, gains 20 Speed and uses ARCANA SLAVE next turn
   PL: - Maks. stosów: 3\n- +1 na początku tury\n- Przy 3 stosach w następnej turze zyskuje 20 Szybkości i używa Arcana Slave

134. [AI · desc] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속박을 20 얻고 아르카나 슬레이브를 사용함
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcanahard].desc
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack: next turn, gain 20 Bind and use ARCANA SLAVE
   PL: - Maks. stosów: 3\n- +1 na początku tury\n- Przy 3 stosach w następnej turze zyskuje 20 Spętań i używa Arcana Slave

135. [AI · desc] 닳디 닳은 기사 패시브에서 사용됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=CollapsedPride].desc
   EN: Used for "Weathered Knight" Passive
   PL: Używana przez pasyw „Wysłużony rycerz”

136. [AI · name] 닳디 닳은 기사
   źródło: BattleKeywords-walpu6.json :: dataList[id=WornOutKnight].name
   EN: Weathered Knight
   PL: Wysłużony rycerz

137. [AI · name] 맺혀가는 응어리
   źródło: BattleKeywords-ycgd.json :: dataList[id=Grudge].name
   EN: Growing Resentment
   PL: Narastająca uraza

138. [AI · desc] - 최댓값: 4\n- 턴 시작 시 수치 1당, 호흡 1 얻음\n· 검계 우두머리 뫼르소면, 대신 호흡 2 얻음 \n- 기본 스킬의 크리티컬 피해량 +(자신의 호흡 위력 x 1.5)% (최대 15%)\n- 호흡 위력, 횟수를 얻는 기본 스킬의 합 위력 +1\n- 턴 종료 시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=AlcoholKimPersonal].desc
   EN: - Max Stack: 4\n- Turn Start: Gain 1 Poise for every Stack\n· Blade Lineage Mentor Meursault gains 2 Poise for every Stack instead\n- Base Skills deal +(Poise on self x 1.5)% damage on Critical Hit (max 15%)\n- Base Skills that gain Poise and Poise Count gain Clash Power +1\n- Turn End: Lose 1 Stack
   PL: - Maks.: 4\n- Na początku tury zyskuje 1 Oddechu za każdą wartość\n· Jeśli to Przywódca Rodu Ostrza Meursault, zamiast tego zyskuje 2 Oddechu za każdą wartość\n- Zadaje +(Moc Oddechu x 1,5)% obrażeń krytycznych bazowymi Umiejętnościami (maks. 15%)\n- Bazowe Umiejętności zyskujące Moc i Licznik Oddechu zyskują Moc Starcia +1\n- Na koniec tury maleje o 1

139. [AI · name] 살수본위
   źródło: BattleKeywords.json :: dataList[id=BladelineagePride].name
   EN: Bearing of a Salsu
   PL: Postawa zabójcy

140. [AI · name] 비난
   źródło: BattleKeywords.json :: dataList[id=Blame_LowMorale].name ; dataList[id=Blame_Panic].name
   EN: Outlash
   PL: Potępienie

141. [AI · name] 피주머니
   źródło: BattleKeywords.json :: dataList[id=BloodPocket].name
   EN: Blood Sac
   PL: Bukłak Krwi

142. [AI · desc] - 최댓값: 10\n- 핏빛 가위날 1단계\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityFirst].desc
   EN: - Max Value: 10\n- Stage 1 Blood-tinged Scissorblades\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks.: 10\n- Krwawe ostrza nożyc, etap 1\n- Przy 10 lub więcej zamienia się w Krwawe ostrza nożyc II\n- Przy 20 lub więcej zamienia się w Krwawe ostrza nożyc III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Nie spada poniżej 1\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku i 1 Spadek Poziomu Obrony\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku

143. [AI · name] 핏빛 가위날
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityFirst].name
   EN: Blood-tinged Scissorblades
   PL: Krwawe ostrza nożyc

144. [AI · desc] - 최댓값: 20\n- 핏빛 가위날 2단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalitySecond].desc
   EN: - Max Value: 20\n- Stage 2 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks.: 20\n- Krwawe ostrza nożyc, etap 2\n- Na początku tury za każde 5 stosów: 1 Wzrost Poziomu Ataku i 1 Spadek Poziomu Obrony\n- Przy 10 lub więcej zamienia się w Krwawe ostrza nożyc II\n- Przy 20 lub więcej zamienia się w Krwawe ostrza nożyc III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Nie spada poniżej 1\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku i 1 Spadek Poziomu Obrony\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku

145. [AI · name] 핏빛 가위날 II
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalitySecond].name
   EN: Blood-tinged Scissorblades II
   PL: Krwawe ostrza nożyc II

146. [AI · desc] - 최댓값: 30\n- 핏빛 가위날 3단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1 얻음\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityThird].desc
   EN: - Max Value: 30\n- Stage 3 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up for every 5 Stack\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks.: 30\n- Krwawe ostrza nożyc, etap 3\n- Na początku tury za każde 5 stosów: 1 Wzrost Poziomu Ataku\n- Przy 10 lub więcej zamienia się w Krwawe ostrza nożyc II\n- Przy 20 lub więcej zamienia się w Krwawe ostrza nożyc III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Nie spada poniżej 1\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku i 1 Spadek Poziomu Obrony\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku

147. [AI · name] 핏빛 가위날 III
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityThird].name
   EN: Blood-tinged Scissorblades III
   PL: Krwawe ostrza nożyc III

148. [AI · desc] - 최댓값 : 10\n- 피로 물든 손 1단계\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregFirst].desc
   EN: - Max Value: 10\n- Stage 1 Bloodied Hand\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 10\n- Ręka zbroczona krwią, etap 1\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozdarcia i 1 Krwawienia

149. [AI · name] 피로 물든 손
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregFirst].name
   EN: Bloodied Hand
   PL: Ręka zbroczona krwią

150. [AI · desc] - 최댓값 : 20\n- 피로 물든 손 2단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregSecond].desc
   EN: - Max Value: 20\n- Stage 2 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 20\n- Ręka zbroczona krwią, etap 2\n- Na początku tury za każde 10 stosów: 1 Wzrost Poziomu Ataku\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozdarcia i 1 Krwawienia

151. [AI · name] 피로 물든 손 II
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregSecond].name
   EN: Bloodied Hand II
   PL: Ręka zbroczona krwią II

152. [AI · desc] - 최댓값 : 30\n- 피로 물든 손 3단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregThird].desc
   EN: - Max Value: 30\n- Stage 3 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- On Hit with Base Skills: additionally inflict 1 Rupture and 1 Bleed\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 30\n- Ręka zbroczona krwią, etap 3\n- Na początku tury za każde 10 stosów: 1 Wzrost Poziomu Ataku\n- Każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozdarcia i 1 Krwawienia\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozdarcia i 1 Krwawienia

153. [AI · name] 피로 물든 손 III
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregThird].name
   EN: Bloodied Hand III
   PL: Ręka zbroczona krwią III

154. [AI · name] 팽창하는 슬픔
   źródło: BattleKeywords.json :: dataList[id=Bull_ReinforcedSadness].name
   EN: Expanding Sorrow
   PL: Wzbierający smutek

155. [AI · desc] 턴 시작 시 수치만큼 공격 위력 감소를 얻음\n턴 종료 시 수치가 3 이상이면, 팽창하는 슬픔 으로 교체됨
   źródło: BattleKeywords.json :: dataList[id=Bull_Sadness].desc
   EN: At the start of the turn, gain Attack Power Down by the Count.\nAt the end of the turn, if this effect is at 3+ Count, changes to Expanding Sorrow
   PL: Na początku tury zyskuje tyle Spadków Mocy Ataku, ile wynosi wartość\nNa koniec tury, przy 3 lub więcej wartości, zmienia się w „Wzbierający smutek”

156. [AI · name] 오래된 게딱지 탄
   źródło: BattleKeywords.json :: dataList[id=Bullet_Crab].name
   EN: Molted Shell Shot
   PL: Pocisk ze starej skorupy

157. [AI · name] 표류 관성
   źródło: BattleKeywords.json :: dataList[id=ChargeKhakiAlly].name
   EN: Inertia of Drifting
   PL: Bezwładność dryfu

158. [AI · name] 각오
   źródło: BattleKeywords.json :: dataList[id=Choice_9010400101].name
   EN: Determined
   PL: Determinacja

159. [AI · name] 순환하는 업보
   źródło: BattleKeywords.json :: dataList[id=CyclingKarma].name
   EN: Cyclical Karma
   PL: Krążąca karma

160. [AI · desc] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +3, 피해량 +(90/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +150%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 사용 시 작열지대를 최대 100 소모하고 소모한 수치 1당, 피해량 +1.5% (최대 150%)\n\n- 이번 턴에 체력이 0이 되는 피해를 받았을 때, 피해로 인한 흐트러짐 상태를 해제하고 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnFaustDying].desc
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +3 and deal +(90 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +150% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: Consume up to 100 Scorchfield and deal +1.5% damage for every Scorchfield consumed (max 150%)\n\n- When this unit takes damage that brings its HP down to 0 this turn, this unit's HP cannot drop below 1 for the turn, and recovers from Stagger when Staggered due to damage (once per Encounter)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna Szybkość +2\n- Przy użyciu bazowej Umiejętności ataku zyskuje Moc Bazową +3 i zadaje +(90 / liczba monet)% obrażeń\n\n- Dodaje następujące efekty do „Ostrza Zachodu Słońca”:\n· Przy trafieniu ostatnią monetą, jeśli cel ma 15 lub więcej Podpalenia, aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n\n- Dodaje następujące efekty do „Płonącego ciosu”:\n· Zadaje +150% obrażeń\n· Przy użyciu wszystkie monety stają się Niezniszczalnymi Monetami\n· Przy trafieniu wroga aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n· Przy użyciu zużywa do 100 Strefy Żaru i zadaje +1,5% obrażeń za każdą zużytą wartość (maks. 150%)\n\n- Gdy w tej turze otrzyma obrażenia, które obniżają HP do 0, dochodzi do siebie z Przełamania spowodowanego tymi obrażeniami, a HP nie spada poniżej 1 w tej turze (raz na walkę)\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Podpaleniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

161. [AI · desc] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +2, 피해량 +(45/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +100%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 불안정한 격정이 3 이상이면, 사용 시 작열지대를 최대 100 소모\n· 소모한 수치 1당, 피해량 +1% (최대 100%)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnFaust].desc
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +2 and deal +(45 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +100% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: At 3+ Volatile Passion, consume up to 100 Scorchfield\n· Deal +1% damage for every Scorchfield consumed (max 100%)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna Szybkość +2\n- Przy użyciu bazowej Umiejętności ataku zyskuje Moc Bazową +2 i zadaje +(45 / liczba monet)% obrażeń\n\n- Dodaje następujące efekty do „Ostrza Zachodu Słońca”:\n· Przy trafieniu ostatnią monetą, jeśli cel ma 15 lub więcej Podpalenia, aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n\n- Dodaje następujące efekty do „Płonącego ciosu”:\n· Zadaje +100% obrażeń\n· Przy użyciu wszystkie monety stają się Niezniszczalnymi Monetami\n· Przy trafieniu wroga aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n· Przy 3 lub więcej Niestabilnej Żarliwości zużywa przy użyciu do 100 Strefy Żaru\n· Zadaje +1% obrażeń za każdą zużytą wartość (maks. 100%)\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Podpaleniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

162. [AI · desc] - 최댓값: 3\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬로 가하는 피해량 +10%\n· 해당 스킬이 분노 속성 스킬일 경우 대신 피해량 +15%\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬의 합 위력 +1\n· 새벽 사무소 소속 인격이면, 대신 기본 위력 +1 \n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=DawnLight].desc
   EN: - Max Stack: 3\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn' deal +10% damage\n· If the said Skill is a Wrath Skill, deal +15% damage instead\n\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn', gain Clash Power +1\n· If this unit is a Dawn Office Identity, gain Base Power +1 instead\n- Turn End: Lose 1 Stack
   PL: - Maks.: 3\n- Zadaje +10% obrażeń bazowymi Umiejętnościami nadającymi Moc, Licznik lub Szczególne Podpalenie\n· Jeśli ta Umiejętność jest atrybutu Gniewu, zamiast tego zadaje +15% obrażeń\n- Bazowe Umiejętności nadające Moc, Licznik lub Szczególne Podpalenie zyskują Moc Starcia +1\n· Jeśli ta jednostka to osobowość Biura Jutrzenka, zamiast tego zyskuje Moc Bazową +1\n- Na koniec tury maleje o 1

163. [AI · desc] - 최댓값: 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 정신력 5 회복\n- 턴 시작 시 자신을 제외하고 '새벽 사무소'를 보유한 아군 인격이 모두 사망했으면 소멸
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].desc
   EN: - Max Stack: 3\n- Gain 1 Offense Level for every Stack\n- Turn Start: At 3 Stack, heal 5 SP\n- Turn Start: If all other allied Identities that have "Dawn Office" are defeated, expires
   PL: - Maks.: 3\n- Poziom Ataku +1 za każdą wartość\n- Przy 3 wartości na początku tury regeneruje 5 Poczytalności\n- Na początku tury znika, jeśli wszystkie inne sojusznicze osobowości z „Biurem Jutrzenka” poległy

164. [AI · flavor] 이 거울세계의 새벽 사무소는 다른 거울세계에 비해 아직 열기가 완전히 식지 않았다. 그렇기에 사무소를 책임지는 두 사람의 전투력은 1급 해결사로 일하기에 부족함이 없는 수준으로 관측된다.\n\n그러나 사무소나 해결사의 등급까지 다른 거울세계와 달라진 것은 아니다. 사무소와 해결사의 등급은 전투력만으로 결정되지 않는다. 의뢰마다 요구되는 기준에 맞춰 일을 제대로 처리하지 못하거나, 등급 상승에 유의미한 영향을 주는 고위험 의뢰를 의도적으로 피한다면, 해결사 등급은 높아질래야 높아질 수 없다.
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].flavor
   EN: The Dawn Office of this Mirror World, unlike that of others, has yet to completely lose its fervor. One can reasonably conjecture that the two leading Fixers of this Office have sufficient competence to find work as Grade 1 of the vocation.\n\nHowever, it must be stated that the Office and its Fixers' grades do not vary from those of other observed Mirror Worlds, as combat capability is hardly the sole criterion by which the Grades are assigned. Failure to meet the conditions stipulated by the contract clauses to the client's satisfaction, eschewal of high-risk contracts that contribute to the advancement of Fixer Grades—these are all conditions that limit one's mobility along the ladder of Fixer Grades.
   PL: Biuro Jutrzenka tego Świata Zwierciadlanego, w przeciwieństwie do innych, wciąż nie straciło całkiem swojego żaru. Można śmiało przypuszczać, że dwie wiodące postaci tego Biura mają kompetencje wystarczające do pracy na stanowisku Rozwiązującego 1. klasy.\n\nTrzeba jednak zaznaczyć, że klasy Biura i jego Rozwiązujących nie odbiegają od innych obserwowanych Światów Zwierciadlanych, gdyż zdolności bojowe to daleko nie jedyne kryterium nadawania klas. Nieoddanie sprawy zgodnie z warunkami klauzul kontraktu do satysfakcji zleceniodawcy czy umyślne omijanie wysokiego ryzyka, które wpływa na awans klas, uniemożliwiają Rozwiązującym wspinaczkę po drabinie klas.

165. [AI · name] 새벽 사무소
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].name
   EN: Dawn Office
   PL: Biuro Jutrzenka

166. [AI · name] 잊혀진 기사의 검
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOAlly].name
   EN: Sword of a Forgotten Knight
   PL: Miecz Zapomnianego Rycerza

167. [AI · name] 닳아버린 긍지
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOMind].name
   EN: Weathered Pride
   PL: Wytarta duma

168. [AI · name] 간절한 성과
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEarnestAchievement].name
   EN: Earnest Accomplishment
   PL: Upragnione osiągnięcie

169. [AI · name] 공허한 영예
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptyHonor].name
   EN: Empty Honor
   PL: Pusty zaszczyt

170. [AI · name] 맺힌 결실
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangFruition].name
   EN: Borne Fruition
   PL: Zawiązany owoc

171. [AI · name] 빛나는 허영
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangRadiantVanity].name
   EN: Radiant Vanity
   PL: Lśniąca próżność

172. [AI · name] 번개
   źródło: BattleKeywords.json :: dataList[id=DogThunder].name
   EN: Lightning
   PL: Błyskawica

173. [AI · name] 만개
   źródło: BattleKeywords.json :: dataList[id=DongbaekFullBloomDisplay].name ; dataList[id=DongbaekFullBloom].name
   EN: Fully Bloomed
   PL: Pełen rozkwit

174. [AI · name] 대결
   źródło: BattleKeywords.json :: dataList[id=DongbaekShowdown].name
   EN: Dueling
   PL: Pojedynek

175. [AI · name] 빛나는 욕망
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangRadiantDesire].name
   EN: Radiant Desire
   PL: Lśniące pragnienie

176. [AI · desc] 턴 종료 시 수치가 5 이상이면, 2턴 동안 양분 흡수 상태가 됨. 수치가 5 미만이면 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangSeed].desc
   EN: Turn End: At 5+ Count, gain Nutrient Drain for 2 turns; at less than 5 Count, reduce Count by 1
   PL: Na koniec tury, przy wartości 5+, przechodzi w stan Wchłaniania składników odżywczych na 2 tury; poniżej 5 wartość maleje o 1

177. [AI · name] 양분 흡수
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangTreeDisplay].name ; dataList[id=EgoAwakenDongrangTree].name
   EN: Nutrient Drain
   PL: Wchłanianie składników odżywczych

178. [AI · name] 긴급 영양 보급
   źródło: BattleKeywords.json :: dataList[id=EmergencyFeed].name
   EN: Emergency Nutrient Supply
   PL: Awaryjne uzupełnienie składników

179. [AI · name] 임전
   źródło: BattleKeywords.json :: dataList[id=EngageToBattle].name
   EN: Battle Ready
   PL: Gotów do boju

180. [AI · name] 천구성도
   źródło: BattleKeywords.json :: dataList[id=EnhanceZilu].name
   EN: Tianjiu Star's Blade
   PL: Ostrze Gwiazdy Dociekań Niebios

181. [AI · name] 광란
   źródło: BattleKeywords.json :: dataList[id=Enrage].name
   EN: Frenzy
   PL: Szał

182. [AI · name] 고양
   źródło: BattleKeywords.json :: dataList[id=Exalted].name
   EN: Morale Boost
   PL: Podniesienie morale

183. [AI · name] 야수파 - 마스크 드 시앵
   źródło: BattleKeywords.json :: dataList[id=FaubismMaskMeursault].name
   EN: Le Fauvisme - Masque de Chien
   PL: Fowizm - Masque de Chien

184. [AI · name] 묶인 왕의 앞으로
   źródło: BattleKeywords.json :: dataList[id=ForwardToTheBoundKing].name
   EN: Before the King in Binds
   PL: Przed Spętanym Królem

185. [AI · name] 위태로운 마음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_LowMorale].name
   EN: Perilous Heart
   PL: Chwiejne serce

186. [AI · name] 흐트러진 마음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_Panic].name
   EN: Faltering Heart
   PL: Rozchwiane serce

187. [AI · desc] - 최댓값: 30\n- 공격 레벨 +3, 방어 레벨 -3\n- 턴 시작 시 10 증가\n- 수치가 30이면, '예지안'으로 변환
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOffRodion].desc
   EN: - Max Stack: 30\n- Offense Level +3, Defense Level -3\n- Turn Start: Gain 10 Stacks\n- At 30 Stacks, convert into "Eye of Precognition"
   PL: - Maks.: 30\n- Poziom Ataku +3, Poziom Obrony -3\n- Na początku tury zyskuje 10 wartości\n- Przy 30 wartości przekształca się w „Oko przewidywania”

188. [AI · name] 예지안 과열
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOffRodion].name
   EN: Eye of Precognition - Overheat
   PL: Oko przewidywania - Przegrzanie

189. [AI · name] 예지안
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOnRodion].name
   EN: Eye of Precognition
   PL: Oko przewidywania

190. [AI · name] 미끼 요정
   źródło: BattleKeywords.json :: dataList[id=GlowingLantern].name
   EN: Fairy Lure
   PL: Wróżkowa przynęta

191. [AI · desc] - 최댓값: 999\n- ‘골단’의 최종 위력이 (수치 / 100)만큼 증가 (최대 6, 소수점 버림)\n- ‘육참’, ‘골단’의 마지막 코인 적중 시 (수치 / 10)%만큼 피해량이 증가하고, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=GrudgePersonal].desc
   EN: - Max Stack: 999\n- "To Claim Their Bones" gains (Stack / 100) Final Power (max 6; rounded down)\n- On Hit using the final Coins of either "Yield My Flesh" or "To Claim Their Bones", deal +(Stack / 10)% damage; then, this effect expires
   PL: - Maks.: 999\n- Moc Końcowa Umiejętności „Zmiażdżyć kości” rośnie o (wartość / 100) (maks. 6, zaokrąglona w dół)\n- Przy trafieniu ostatnią monetą Umiejętności „Rzeź Ciała” lub „Zmiażdżyć kości” zadaje +(wartość / 10)% obrażeń, po czym ten efekt znika

192. [AI · name] 맺혀가는 응어리
   źródło: BattleKeywords.json :: dataList[id=GrudgePersonal].name
   EN: Growing Resentment
   PL: Narastająca uraza

193. [AI · desc] - 특수 원호 방어\n- 최댓값 : 1\n- 홍원 군주 홍루가 적에게 일방공격 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고, 홍원 군주 홍루 인격의 '호위' 스킬을 복사하여 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=HeishouSupportProtect].desc
   EN: - Unique Assist Defense\n- Max Stack: 1\n- When The Lord of Hongyuan Hong Lu is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then, copy and use The Lord of Hongyuan Hong Lu's 'Lordsguard' Skill\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n- Expires at Turn End
   PL: - Specjalna Obrona Wsparcia\n- Maks.: 1\n- Gdy Władca Hongyuan Hong Lu ma zostać zaatakowany atakiem niekwestionowanym wroga, zużywa 1 wartości, by przekierować cel ataku na siebie, i kopiuje Umiejętność „Straż” tej osobowości\n- Gdy Obrona Wsparcia jest u wielu sojuszników, pierwszeństwo ma ten z najwyższą wartością\n- Liczy się jako Obrona Wsparcia i jest wliczana do jej wartości\n- Znika na koniec tury

194. [AI · name] 호위
   źródło: BattleKeywords.json :: dataList[id=HeishouSupportProtect].name
   EN: Lordsguard
   PL: Straż

195. [AI · name] 깊은 들숨
   źródło: BattleKeywords.json :: dataList[id=HoldingBreath].name
   EN: Deep Inhale
   PL: Głęboki wdech

196. [AI · name] 태산
   źródło: BattleKeywords.json :: dataList[id=Liu_Meursault_Guard_Buff].name
   EN: Great Mountain
   PL: Góra Tai

197. [AI · name] 신체관극
   źródło: BattleKeywords.json :: dataList[id=LivingSpecimenPersonality].name
   EN: Corpus Theater
   PL: Teatr Ciał

198. [AI · name] 가속하는 미래
   źródło: BattleKeywords.json :: dataList[id=LookingFutureRodion].name
   EN: Accelerating Future
   PL: Przyspieszająca przyszłość

199. [AI · desc] - 이 효과를 부여한 대상의 스킬 종료시, 해당 아군을 공격한 적을 ‘근접 지원’ 스킬로 일방 공격함.\n- 근접 지원 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음
   źródło: BattleKeywords.json :: dataList[id=MeleeCover].desc
   EN: - If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with the 'Melee Support' Skill against the same enemy that attacked Unit A. Activates at Unit A's Skill End.\n- The Skill used due to the 'Melee Support' effect does not affect Unit B's upcoming Skills list.
   PL: - Gdy jednostka A nadaje ten efekt jednostce B: B wykonuje atak niekwestionowany Umiejętnością „Wsparcie w zwarciu” przeciwko temu samemu wrogowi, który zaatakował A. Aktywuje się po zakończeniu Umiejętności A.\n- Umiejętność użyta dzięki efektowi „Wsparcie w zwarciu” nie wpływa na nadchodzącą listę Umiejętności B

200. [AI · name] 근접 지원
   źródło: BattleKeywords.json :: dataList[id=MeleeCover].name
   EN: Melee Support
   PL: Wsparcie w zwarciu

201. [AI · name] 마지막 개조
   źródło: BattleKeywords.json :: dataList[id=Meursault_Last_Remodeling].name
   EN: Final Augment
   PL: Ostatnia modyfikacja

202. [AI · name] 작고 뾰족한 못
   źródło: BattleKeywords.json :: dataList[id=NiddlePinGather].name
   EN: Tiny and Sharp Nails
   PL: Drobne, ostre gwoździe

203. [AI · name] 분홍 리본
   źródło: BattleKeywords.json :: dataList[id=PinkRibbon].name ; dataList[id=PinkRibbon_Ishmael].name
   EN: Pink Ribbons
   PL: Różowe wstążki

204. [AI · name] 포식
   źródło: BattleKeywords.json :: dataList[id=Predation].name
   EN: Predation
   PL: Pożeranie

205. [AI · desc] 조건이 만족되면 턴 종료 시 여왕 요정이 이 캐릭터를 처치함
   źródło: BattleKeywords.json :: dataList[id=PreparedMeat].desc
   EN: If conditions are met, Fairy Queen kills this unit at Turn End
   PL: Jeśli warunki zostaną spełnione, Wróżkowa Królowa zabija tę jednostkę na koniec tury

206. [AI · desc] - 자신을 포함한 아군이 체력 피해를 받으면, 피해량만큼 맺혀가는 응어리 얻음\n- 추모 패시브가 조건을 무시하고 최대 효과로 발동함\n- 오만 공명 시 자신을 제외한 모든 검계 소속 아군에게 본국검 - 진전 전수를 부여함\n- ‘육참’ 사용 시 이 스킬 종료 시까지\n· 자신의 체력이 10 미만으로 내려가지 않음 (턴당 1회)\n· 합 위력이 (자신의 호흡 위력 / 2)만큼 감소 (소수점 버림)\n- '골단' 사용 시 호흡 4 얻음\n\n※ 본국검 - 진전 전수 효과\n- 기본 공격 스킬의 최종 위력이 (전장의 검계 소속 아군 수 / 3)만큼 증가 (최대 2, 소수점 버림)\n- 자신이 검계 살수면, 기본 스킬의 최종 위력 +1, 피해량 +(120 / 코인 수)%\n- 턴 종료 시 다음 턴에 신속 1 얻고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimPersonal].desc
   EN: - When an ally, including this unit, takes HP damage, gain Growing Resentment equal to damage taken\n- In Memoriam Passive now ignores conditionals and activates at max potential\n- When activating Pride Reson., apply Swordplay of the Homeland - The True Essence on all Blade Lineage allies other than this unit\n\n- On Using "Yield My Flesh", until Skill End:\n· This unit's HP does not drop below 10 (once per turn)\n· Lose (Poise on self / 2) Clash Power (rounded down)\n- On Using "To Claim Their Bones", gain 4 Poise\n\n※ Sword of the Homeland - The True Essence effects:\n- Base Attack Skills gain Final Power +(# of Blade Lineage allies on the field / 3) (max 2, rounded down)\n- If this unit is a Blade Lineage Salsu, Base Skills gain Final Power +1 and deal +(120 / # of Coins)% damage\n- Turn End: Gain 1 Haste next turn and this effect expires
   PL: - Gdy sojusznik, łącznie z tą jednostką, otrzyma obrażenia HP, zyskuje Narastający Żal równy otrzymanym obrażeniom\n- Pasyw Pamięci aktywuje się z pominięciem warunków, z pełnym efektem\n- Przy Rezonansie Pychy nadaje Szermierkę Ojczyzny - Prawdziwy Przekaz wszystkim sojusznikom Rodu Ostrza poza tą jednostką\n- Przy użyciu Umiejętności „Rzeź Ciała”, do końca tej Umiejętności:\n· HP tej jednostki nie spada poniżej 10 (raz na turę)\n· Traci Mocy Starcia równe (Moc Oddechu / 2) (zaokrąglona w dół)\n- Przy użyciu Umiejętności „Zmiażdżyć kości” zyskuje 4 Oddechu\n\n※ Efekty Szermierki Ojczyzny - Prawdziwego Przekazu\n- Moc Końcowa bazowych Umiejętności ataku rośnie o (liczba sojuszników Rodu Ostrza na polu / 3) (maks. 2, zaokrąglona w dół)\n- Jeśli ta jednostka to Salsu Rodu Ostrza, bazowe Umiejętności zyskują Moc Końcową +1 i zadają +(120 / liczba monet)% obrażeń\n- Na koniec tury zyskuje w następnej turze 1 Pośpiechu, po czym ten efekt znika

207. [AI · name] 한 서린 검집
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimPersonal].name
   EN: Resentful Scabbard
   PL: Pochwa przesiąknięta żalem

208. [AI · desc] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적이 르누아르 소속</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontA].desc
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is a "Le Noir" enemy,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color> jeśli główny cel skrajnie lewej <color=#ff0000>Umiejętności Ataku na slotach Umiejętności tej jednostki jest wrogiem Le Noir</color>, aktywują się następujące efekty (wliczając jednostki wsparcia)\n· Zyskuje 1 Naruszenia Zasad garbarni\n· Ten efekt znika\n- Na koniec tury ten efekt znika

209. [AI · desc] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 공격 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontB].desc
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is an enemy Attack Skill,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color> jeśli Umiejętność wroga namierzanego przez skrajnie lewą <color=#ff0000>Umiejętność Ataku na slotach Umiejętności tej jednostki jest Umiejętnością Ataku</color>, aktywują się następujące efekty (wliczając jednostki wsparcia)\n· Zyskuje 1 Naruszenia Zasad garbarni\n· Ten efekt znika\n- Na koniec tury ten efekt znika

210. [AI · desc] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 수비 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontC].desc
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is an enemy Defense Skill,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color> jeśli Umiejętność wroga namierzanego przez skrajnie lewą <color=#ff0000>Umiejętność Ataku na slotach Umiejętności tej jednostki jest Umiejętnością Obrony</color>, aktywują się następujące efekty (wliczając jednostki wsparcia)\n· Zyskuje 1 Naruszenia Zasad garbarni\n· Ten efekt znika\n- Na koniec tury ten efekt znika

211. [AI · name] 태너리 규칙 위반
   źródło: BattleKeywords.json :: dataList[id=RuleViolation].name
   EN: Tannery Rule Violation
   PL: Naruszenie Zasad garbarni

212. [AI · name] 압도
   źródło: BattleKeywords.json :: dataList[id=Run_Panic].name
   EN: Oppression
   PL: Zdominowanie

213. [AI · name] 신(心) - 지혜성[地慧星]
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuShin].name
   EN: Shin (心) - Dihui Star [地慧星]
   PL: Serce (心) - Gwiazda Mądrości Ziemi

214. [AI · name] 본국검술
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheHomeland].name
   EN: Swordplay of the Homeland
   PL: Ojczysta szermierka

215. [AI · name] 추모
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheMemorial].name
   EN: Remembrance
   PL: Ku pamięci

216. [AI · desc] 턴 종료 시 횟수가 2 이상이면,\n- 다음 턴에 신속, 합 위력 증가, 취약을 (시간 대여 횟수 - 1)만큼 얻음.\n- 다음 턴에 얻을 신속보다 속박이 많을 경우, 다음 턴 시작 시 시간 대여 해제, 흐트러짐 상태가 됨\n턴 종료 시 횟수가 1이면, 다음 턴에 속박을 (시간 대여 위력 - 1) X 2만큼 얻음\n턴 종료 시 위력 1 증가, 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=TimeRentalTwoPersonality].desc
   EN: Turn End at 2+ Count:\n- Gain (Borrowed Time Count - 1) Haste, Clash Power Up, and Fragile next turn\n- If this unit is set to gain more Bind than Haste next turn, the Borrowed Time effect expires at the next Turn Start, and this unit gets Staggered\n\nTurn End: At 1 Count, gain 2(Borrowed Time Stack - 1) Bind next turn\nTurn End: Gain 1 Stack, lose 1 Count
   PL: Na koniec tury, przy Liczniku 2+:\n- W następnej turze zyskuje (Licznik Pożyczonego czasu - 1) Pośpiechu, Wzrostów Mocy Starcia i Wrażliwości\n- Jeśli w następnej turze ma otrzymać więcej Spętań niż Pośpiechu, efekt znika na początku następnej tury, a jednostka zostaje przełamana\nNa koniec tury, przy Liczniku 1, w następnej turze zyskuje (wartość Pożyczonego czasu - 1) x 2 Spętań\nNa koniec tury wartość rośnie o 1, a Licznik maleje o 1

217. [AI · name] 시간 대여
   źródło: BattleKeywords.json :: dataList[id=TimeRentalTwoPersonality].name
   EN: Borrowed Time
   PL: Pożyczony czas

218. [AI · name] 심상 속 시간 대여
   źródło: BattleKeywords.json :: dataList[id=TimeRental].name
   EN: Borrowed Time of the Fathoms
   PL: Pożyczony czas Wyobraźni

219. [AI · name] 취기
   źródło: BattleKeywords.json :: dataList[id=Tipsiness].name
   EN: Tipsy
   PL: Upojenie

220. [AI · name] 과충전
   źródło: BattleKeywords.json :: dataList[id=WOverCharge].name
   EN: Overcharge
   PL: Przeciążenie

221. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 돈키호테의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkGreen].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Don Quixote\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Rozwiązującego Biura Klin Don Quixote\n- Na koniec tury zyskuje 1 Licznik Wstrząsu\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin

222. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 싱클레어의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkYellow].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Sinclair\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Rozwiązującego Biura Klin Sinclaira\n- Na koniec tury zyskuje 1 Licznik Wstrząsu\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin

223. [AI · name] 쐐기 사무소
   źródło: BattleKeywords.json :: dataList[id=WedgeOffice].name
   EN: Wedge Office
   PL: Biuro Klin

224. [AI · name] 와일드헌트
   źródło: BattleKeywords.json :: dataList[id=WildHunt].name
   EN: Wild Hunt
   PL: Wild Hunt

225. [AI · name] 닳아버린 마음
   źródło: BattleKeywords.json :: dataList[id=WornHeartGreg].name
   EN: Ailing Heart
   PL: Zużyte serce

226. [AI · name] 참선
   źródło: BattleKeywords.json :: dataList[id=Zazen].name
   EN: Dhyāna
   PL: Medytacja zen

227. [AI · name] 단단함
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMab].name
   EN: Durable
   PL: Twardość

228. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: BattleKeywords_Mirror6.json :: dataList[id=DerivativeHugeIrritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Burst' to Unbreakable Coins
   PL: - Na początek tury: zyskuje 1 Wzrostu Obrażeń i 1 Wzrostu Mocy za każde 15% brakującego HP (każde maks. 5)\n- Wartość Siły Wstrząsu nadawanej Umiejętnościami wrogom +3, wartość nadawanego Licznika Wstrząsu +1\n- Jeśli Szybkość tej jednostki przewyższa Szybkość celu o 3 lub więcej, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 40%)\n- Ostatnie monety umiejętności 'Podwójne cięcie - Wybuch' i 'Potrójny cios - Seria' zmieniają się w Niezniszczalne Monety

229. [AI · desc] - 최댓값: 30\n- 공격 스킬로 가하는 피해량 -20%\n- 가속탄을 소모하는 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 턴 시작 시 10 증가\n- 수치가 30이면, ‘예지안’으로 변환
   źródło: BattleKeywords_Mirror7.json :: dataList[id=FutureEyeOffMirror].desc
   EN: - Max Stack: 30\n- Attack Skills deal -20% damage\n- Convert all Coins on Skills that spend Acceleration Round to Unbreakable Coins\n- Turn Start: Gain 10 Stack\n- At 30 Stack, convert into "Eye of Precognition"
   PL: - Maks.: 30\n- Umiejętności ataku zadają -20% obrażeń\n- Wszystkie monety Umiejętności zużywających Pocisk Przyspieszenia stają się Niezniszczalnymi Monetami\n- Na początek tury rośnie o 10\n- Przy wartości 30 zamienia się w 'Oko przewidywania'

230. [AI · name] 예지안 과열
   źródło: BattleKeywords_Mirror7.json :: dataList[id=FutureEyeOffMirror].name
   EN: Eye of Precognition - Overheat
   PL: Oko przewidywania - Przegrzanie

231. [AI · name] 예지안
   źródło: BattleKeywords_Mirror7.json :: dataList[id=FutureEyeOnMirror].name
   EN: Eye of Precognition
   PL: Oko przewidywania

232. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 약지 제자가 전투 가능 상태면, 받는 최종 피해량 -70% (소수점 버림, 최솟값 없음)
   źródło: BattleKeywords_Mirror7.json :: dataList[id=ObservationTheRingsHidden].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- Turn Start: Take -70% final damage if The Ring Apprentice has not retreated from this Encounter (rounded down; no min. value)
   PL: - Bazowy Poziom Ataku -20\n- Bazowy Poziom Obrony -20\n- Jeśli Uczennica Serdecznego Palca może walczyć, otrzymuje -70% obrażeń końcowych (bez części dziesiętnych, bez minimum)

233. [AI · desc] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’의 공격 스킬 '처분'의 메인 타겟으로 지정됨
   źródło: BattleKeywords_Mirror7.json :: dataList[id=TeachersPreyMirror].desc
   EN: Fix this unit's Speed to 1; become the main target of the Attack Skill "Disposal" used by "The Thumb Nursefather - Valencina"
   PL: Szybkość zostaje zablokowana na wartości 1; jednostka zostaje głównym celem Umiejętności ataku 'Likwidacja' używanej przez 'Ojca Kciuka - Valencinę'

234. [AI · desc] 최댓값: 3\n- 수치 1당 코인 위력 +1, 적에게 가하는 기본 스킬 피해량 +15%\n- 와일드헌트 히스클리프가 퇴각 및 사망했으면, 소멸
   źródło: BattleKeywords_Mirror8.json :: dataList[id=SoundOfStorm].desc
   EN: - Max Stack: 3\n- For every Stack:\n  · Coin Power +1\n  · Base Skills deal +15% damage against enemies\n- If Wild Hunt Heathcliff has been defeated or Retreated, expires
   PL: Maks.: 3\n- Za każdą wartość Moc Monet +1, Umiejętności podstawowe zadają wrogom +15% obrażeń\n- Znika, gdy Heathcliff Wild Hunt wycofa się lub zginie

235. [AI · name] 전류를 뿜어내는 차원
   źródło: BattleKeywords_Refraction2.json :: dataList[id=PassedPortal_Blue].name
   EN: Electrifying Dimension
   PL: Wymiar Tryskający Prądem

236. [AI · name] 끊임없이 진동하는 차원
   źródło: BattleKeywords_Refraction2.json :: dataList[id=PassedPortal_Yellow].name
   EN: Tremoring Dimension
   PL: Nieustannie Drżący Wymiar

237. [AI · name] 시간 대여
   źródło: BattleKeywords_Refraction2.json :: dataList[id=TimeRental_Re].name
   EN: Borrowed Time
   PL: Pożyczony czas

238. [AI · desc] 모든 부위에 수치만큼 보호 얻음\n기다림 스킬을 사용할 때, 낡은 우산을 수치만큼 소환\n우산 파괴 시 1씩 소모됨.
   źródło: BattleKeywords_Refraction2.json :: dataList[id=WaveFoxUmbrella].desc
   EN: All parts gain Protection equal to Stack\nWhen using the "Waiting" Skill, spawn Old Umbrella equal to Stack\n1 Spent every time an Umbrella is broken
   PL: Wszystkie części zyskują Ochronę równą wartości\nPrzy użyciu Umiejętności 'Czekanie' przywołuje Stary Parasol w liczbie równej wartości\nPrzy zniszczeniu parasola zużywa 1

239. [AI · name] 붉게 물든 목화
   źródło: BattleKeywords_Refraction3.json :: dataList[id=MRcAfBb].name
   EN: Red-stained Gossypium
   PL: Bawełna zbroczona czerwienią

240. [AI · name] 불씨
   źródło: BattleKeywords_Refraction3.json :: dataList[id=MRcAiBa].name
   EN: Ember
   PL: Iskra płomienia

241. [AI · name] 점화
   źródło: BattleKeywords_Refraction3.json :: dataList[id=MRcAiBc].name
   EN: Spark
   PL: Podpalenie

242. [AI · name] 전부를 보는 시선
   źródło: BattleKeywords_Refraction3.json :: dataList[id=MRcAmBd].name
   EN: All-beholding Gaze
   PL: Spojrzenie widzące wszystko

243. [AI · desc] - 최대 1\n- 해당 버프를 소유한 채, 접지 거부 스킬에 합 승리시 대상에게 연결된 플러그 1 부여\n- 대상의 충전 횟수 절반 감소\n-다음 턴에 소멸됨
   źródło: BattleKeywords_Refraction4.json :: dataList[id=AntiSheepGround].desc
   EN: - Max 1\n- When a unit under this effect wins a Clash against the 'Grounding Refusal' Skill, inflict 1 Plugged In against the target\n- Halve the Charge Count on the target\n- Expires next turn
   PL: - Maks. 1\n- Posiadając ten efekt, przy wygranej w Starciu z Umiejętnością 'Odmowa uziemienia' nakłada na cel 1 Podłączenia\n- Zmalekuje Licznik Ładowania celu o połowę\n- Znika w następnej turze

244. [AI · desc] 사망 시 모든 적에게 침잠 위력 2, 횟수 1 부여\n자신을 처치한 대상에게 묶인 왕의 붕대 부여. 대상에게 이미 해당 효과가 있거나 자신을 처치한 대상이 없으면, 해당 효과가 없는 무작위 적에게 부여
   źródło: BattleKeywords_Refraction4.json :: dataList[id=BandageOfTheBoundKing].desc
   EN: When defeated, inflict 2 Sinking Potency and 1 Count against all enemies.\nApply Bandages of the King in Binds against the target that defeated this unit. If the said target already has that effect, or if the said target does not exist, apply it to a random enemy without that effect
   PL: Po śmierci nakłada na wszystkich wrogów Moc Zatonięcia 2 i Licznik 1\nNakłada Bandaże Spętanego Króla na jednostkę, która go pokonała. Jeśli cel już posiada ten efekt albo pokonująca jednostka nie istnieje, nakłada go na losowego wroga bez tego efektu

245. [AI · name] 묶인 왕의 붕대
   źródło: BattleKeywords_Refraction4.json :: dataList[id=BandageOfTheBoundKing].name
   EN: Bandages of the King in Binds
   PL: Bandaże Spętanego Króla

246. [AI · name] 성대한 환대
   źródło: BattleKeywords_Refraction4.json :: dataList[id=BigWelcome].name
   EN: Grand Welcome
   PL: Wystawne powitanie

247. [AI · name] 전운집
   źródło: BattleKeywords_Refraction4.json :: dataList[id=ThundercloudFormation].name
   EN: Gathering Lightning Cloud
   PL: Gromadzenie burzowych chmur

248. [AI · name] 불청객
   źródło: BattleKeywords_Refraction4.json :: dataList[id=UninvitedGuest].name
   EN: Interloper
   PL: Nieproszony gość

249. [AI · desc] - 해제 불가능\n- 턴 종료 시 0이 되면, 다음 턴에 흐트러짐 상태가 됨\n- 대상 지정 사격 스킬 사용시 타겟에게 징표가 없으면 1 감소\n- 대상 조정 사격 스킬이 합에서 패배하면 1 감소\n- 대상 조정 사격 스킬 사용 전 타겟으로 삼은 아군이 사망한 경우 1 감소
   źródło: BattleKeywords_Refraction5.json :: dataList[id=FellBulletGroggy].desc
   EN: - Cannot be removed\n- If at 0 at Turn End, become Staggered next turn\n- When using 'Designated Target Fire' Skill, if the target isn't Stigmatized, lose 1 Stack\n- If the 'Designated Target Fire' Skill loses the Clash, lose 1 Stack\n- If the ally this unit targeted before using the 'Designated Target Fire' Skill is killed, lose 1 Stack
   PL: - Nie można go usunąć\n- Jeśli na koniec tury osiąga 0, w następnej turze popada w stan Przełamania\n- Przy użyciu Umiejętności 'Ostrzał wskazanego celu', jeśli cel nie posiada Napiętnowania, maleje o 1\n- Jeśli Umiejętność 'Ostrzał wskazanego celu' przegra Starcie, maleje o 1\n- Jeśli sojusznik wskazany jako cel przed użyciem Umiejętności 'Ostrzał wskazanego celu' zginie, maleje o 1

250. [AI · desc] - 흉탄의 사수 표적이 됨\n- 턴 종료시 제거됨
   źródło: BattleKeywords_Refraction5.json :: dataList[id=FellBulletMark].desc
   EN: - Targeted by Der Fluchschütze\n- Expires at Turn End
   PL: - Staje się celem Strzelca Złowieszczej Kuli\n- Znika na koniec tury

251. [AI · name] 굴절된 정신
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR503].name
   EN: Refracted Mind
   PL: Załamany umysł

252. [AI · name] 굴절된 충전
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR505].name
   EN: Refracted Charge
   PL: Załamany Ładunek

253. [AI · desc] 각 아군이 자신의 누적 소모 혈찬 10 당 모든 스킬 피해량 +1% (최대 30%)
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR524].desc
   EN: Each ally deals +1% damage for every 10 Bloodfeast they Consumed (max 30%)
   PL: Każdy sojusznik zadaje +1% obrażeń za każde 10 skumulowanej zużytej Krwawej uczty (maks. 30%)

254. [AI · desc] 적의 혈찬을 소모하는 스킬의 최종 위력 +1, 가하는 피해량 10% 증가
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR540].desc
   EN: Enemy Skills that consume Bloodfeast gain the following: Final Power +1, deal +10% damage
   PL: Umiejętności wrogów zużywające Krwawą ucztę zyskują Moc Końcową +1 i zadają +10% obrażeń

255. [AI · desc] - 나생접::고치의 스킬 ‘나생 - 회귀’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=HeatedWingScalesExplain].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Regression" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z Umiejętnością 'Splątane żywoty - Powrót' Motyla Splątanych Żywotów::Kokonu

256. [AI · desc] - 나생접::고치의 ‘나생 - 회귀’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=HeatedWingScales].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Regression" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z 'Splątane żywoty - Powrót' Motyla Splątanych Żywotów::Kokonu

257. [AI · name] 억제된 힘
   źródło: BattleKeywords_Refraction6.json :: dataList[id=MiddleFingerLeashBuff].name
   EN: Suppressed Might
   PL: Stłumiona moc

258. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: BattleKeywords_Refraction6.json :: dataList[id=ObservationTheRingsRail].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Bazowy Poziom Ataku -20\n- Bazowy Poziom Obrony -20\n- Jeśli Uczennica Serdecznego Palca może walczyć, na początek tury zyskuje 7 Ochrony

259. [AI · desc] - 나생접::고치의 스킬 ‘나생 - 도래’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=RustedWingScalesExplain].desc ; dataList[id=RustedWingScales].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Advent" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z Umiejętnością 'Splątane żywoty - Nadejście' Motyla Splątanych Żywotów::Kokonu

260. [AI · desc] - 패시브 ‘미래 [未來]’ 활성화\n- 수치에 따라 효과 적용\n· 0~10 : 스킬로 부여하는 출혈 위력, 횟수 +1\n· 11~20 : 합 위력 +1, 스킬로 부여하는 출혈 위력 +2, 출혈 횟수 +1\n· 21~30 : 최종 위력 +2, 스킬로 부여하는 출혈 위력 +3, 출혈 횟수 +2\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackFutureActivate].desc
   EN: - Passive "Future [未來]" activated\n- Gain different effects based on Stack:\n· 0~10: Skills inflict +1 more Bleed Potency and Count\n· 11~20: Clash Power +1; Skills inflict +2 more Bleed Potency and +1 more Bleed Count\n· 21~30: Final Power +2; Skills inflict +3 more Bleed Potency and +2 more Bleed Count\n- Max Stack: 30
   PL: - Pasyw 'Przyszłość' aktywny\n- Efekty zależne od wartości\n· 0~10: Umiejętności nadają Moc Krwawienia i Licznik Krwawienia +1\n· 11~20: Moc Starcia +1, Umiejętności nadają Moc Krwawienia +2 i Licznik Krwawienia +1\n· 21~30: Moc Końcowa +2, Umiejętności nadają Moc Krwawienia +3 i Licznik Krwawienia +2\n- Maks. 30

261. [AI · desc] - 패시브 ‘미래 [未來]’ 비활성화\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackFuture].desc
   EN: - Passive "Future [未來]" Deactivated\n- Max Stack: 30
   PL: - Pasyw 'Przyszłość' nieaktywny\n- Maks. 30

262. [AI · desc] - 패시브 ‘과거 [過去]’ 활성화\n- 수치에 따라 효과 적용\n· 0~10 : 스킬로 부여하는 화상 위력, 횟수 +1\n· 11~20 : 합 위력 +1, 스킬로 부여하는 화상 위력 +2, 화상 횟수 +1\n· 21~30 : 최종 위력 +2, 스킬로 부여하는 화상 위력 +3, 화상 횟수 +2\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackPastActivate].desc
   EN: - Passive "Past [過去]" activated\n- Gain different effects based on Stack:\n· 0~10: Skills inflict +1 more Burn Potency and Count\n· 11~20: Clash Power +1; Skills inflict +2 more Burn Potency and +1 more Burn Count\n· 21~30: Final Power +2; Skills inflict +3 more Burn Potency and +2 more Burn Count\n- Max Stack: 30
   PL: - Pasyw 'Przeszłość' aktywny\n- Efekty zależne od wartości\n· 0~10: Umiejętności nadają Moc Podpalenia i Licznik Podpalenia +1\n· 11~20: Moc Starcia +1, Umiejętności nadają Moc Podpalenia +2 i Licznik Podpalenia +1\n· 21~30: Moc Końcowa +2, Umiejętności nadają Moc Podpalenia +3 i Licznik Podpalenia +2\n- Maks. 30

263. [AI · desc] - 패시브 ‘과거 [過去]’ 비활성화\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackPast].desc
   EN: - Passive "Past [過去]" Deactivated\n- Max Stack: 30
   PL: - Pasyw 'Przeszłość' nieaktywny\n- Maks. 30

264. [AI · desc] - 패시브 ‘현재 [現在]’ 활성화\n- 수치에 따라 효과 적용\n· 0~10 : 스킬로 획득하는 호흡 위력, 횟수 +1\n· 11~20 : 합 위력 +1, 스킬로 획득하는 호흡 위력 +2, 호흡 횟수 +1\n· 21~30 : 최종 위력 +2, 스킬로 획득하는 호흡 위력 +3, 호흡 횟수 +2\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackPresentActivate].desc
   EN: - Passive "Present [現在]" activated\n- Gain different effects based on Stack:\n· 0~10: Skills gain +1 more Poise Potency and Count\n· 11~20: Clash Power +1; Skills gain +2 more Poise Potency and +1 more Poise Count\n· 21~30: Final Power +2; Skills gain +3 more Poise Potency and +2 more Poise Count\n- Max Stack: 30
   PL: - Pasyw 'Teraźniejszość' aktywny\n- Efekty zależne od wartości\n· 0~10: Umiejętności zyskują Moc Oddechu i Licznik Oddechu +1\n· 11~20: Moc Starcia +1, Umiejętności zyskują Moc Oddechu +2 i Licznik Oddechu +1\n· 21~30: Moc Końcowa +2, Umiejętności zyskują Moc Oddechu +3 i Licznik Oddechu +2\n- Maks. 30

265. [AI · desc] - 패시브 ‘현재 [現在]’ 비활성화\n- 최대 30
   źródło: BattleKeywords_Refraction6.json :: dataList[id=StackPresent].desc
   EN: - Passive "Present [現在]" Deactivated\n- Max Stack: 30
   PL: - Pasyw 'Teraźniejszość' nieaktywny\n- Maks. 30
