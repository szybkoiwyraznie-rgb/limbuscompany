# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część d) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Słowa kluczowe bitwy — BattleKeywords (część 2/3)
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1. [Słowo kluczowe [CoveringFire] — nazwa] 타겟 포착
   źródło: BattleKeywords.json :: dataList[id=CoveringFire].name
   kontekst: identyfikator tagu w tekstach: `[CoveringFire]`
   limit: do 40 znaków
   EN: Target Spotted
   PL: Namierzony Cel
2. [Słowo kluczowe [CoveringFire] — opis] 이 효과를 부여한 대상의 공격 스킬 종료시, 부여 대상이 공격한 적을 스킬 2로 일방 공격함\n- 부여 대상이 이 효과로 공격 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음.
   źródło: BattleKeywords.json :: dataList[id=CoveringFire].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with its Skill 2 against the same enemy Unit A attacked with its Skill. Activates at Unit A's Attack End.\n- The Skill used due to this effect does not affect Unit B's upcoming Skills list.
   PL: Po zakończeniu umiejętności ataku celu, który nałożył ten efekt, wykonuje atak jednostronny Umiejętnością 2 na wroga, którego tamten zaatakował\n- Atak z tego efektu nie wpływa na listę umiejętności tej postaci do użycia.
3. [Słowo kluczowe [FullReload] — nazwa] 재장전
   źródło: BattleKeywords.json :: dataList[id=FullReload].name
   kontekst: identyfikator tagu w tekstach: `[FullReload]`
   limit: do 40 znaków
   EN: Reload
   PL: Przeładowanie
4. [Słowo kluczowe [FullReload] — opis] 보유한 탄환을 모두 버리고, 최대치만큼 다시 얻음
   źródło: BattleKeywords.json :: dataList[id=FullReload].desc
   limit: do 120 znaków
   EN: Lose all currently owned Ammo, and reload it back to full
   PL: Porzuca całą posiadaną Amunicję i uzupełnia ją ponownie do maksimum
5. [Słowo kluczowe [Bullet_LogicAtelier] — nazwa] 탄환 - 로직 아틀리에
   źródło: BattleKeywords.json :: dataList[id=Bullet_LogicAtelier].name
   kontekst: identyfikator tagu w tekstach: `[Bullet_LogicAtelier]`
   limit: do 40 znaków
   EN: Ammo - Atelier Logic
   PL: Amunicja - Logic Atelier
6. [Słowo kluczowe [Bullet_LogicAtelier] — opis] 특수 탄환\n로직 아틀리에 공방제 특수탄\n- 이 탄환은 외부 효과로 얻거나 값이 증가할 수 없음
   źródło: BattleKeywords.json :: dataList[id=Bullet_LogicAtelier].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unique Ammo\nAtelier Logic Workshop Special Ammo\n- This Ammo's count cannot be gained or lost due to external effects
   PL: Specjalna Amunicja\nSpecjalne pociski warsztatu Logic Atelier\n- Tej Amunicji nie można zyskać ani zwiększyć jej wartości efektami z zewnątrz
7. [Słowo kluczowe [Retreat_FullStop] — nazwa] 후방 지원 배치
   źródło: BattleKeywords.json :: dataList[id=Retreat_FullStop].name
   kontekst: identyfikator tagu w tekstach: `[Retreat_FullStop]`
   limit: do 40 znaków
   EN: Overwatch Assignment
   PL: Przydział do Wsparcia z Tyłu
8. [Słowo kluczowe [Retreat_FullStop] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n· 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n· 전투 복귀 시 자신의 슬롯 수가 1로 초기화, 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: BattleKeywords.json :: dataList[id=Retreat_FullStop].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)\n· W walkach łańcuchowych przy odwrocie przekazuje swoją liczbę slotów oczekującej jednostce, zostaje zastąpiona i przechodzi na koniec listy oczekujących (jeśli w następnej turze nie ma kto zastąpić, opuszcza walkę. Powroty w kolejności odwrotów)\n· Po powrocie do walki liczba slotów wraca do 1, znikają wszystkie nałożone efekty poza niektórymi, a HP i Poczytalność zostają takie jak przy odwrocie (Poczytalność poniżej 0 wraca do 0)
9. [Słowo kluczowe [LogicAtelierAM] — nazwa] 집중【저격】
   źródło: BattleKeywords.json :: dataList[id=LogicAtelierAM].name
   kontekst: identyfikator tagu w tekstach: `[LogicAtelierAM]`
   limit: do 40 znaków
   EN: Concentration【Sniper】
   PL: Skupienie [Snajper]
10. [Słowo kluczowe [LogicAtelierAM] — opis] - 최댓값 : 4\n- 턴 종료시 수치 1 증가
   źródło: BattleKeywords.json :: dataList[id=LogicAtelierAM].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn End: gain 1 Stack
   PL: - Maks. wartość: 4\n- Na koniec tury wartość rośnie o 1
11. [Słowo kluczowe [MeleeCover] — nazwa] 근접 지원
   źródło: BattleKeywords.json :: dataList[id=MeleeCover].name
   kontekst: identyfikator tagu w tekstach: `[MeleeCover]`
   limit: do 40 znaków
   EN: Melee Support
   PL: Wsparcie w Zwarciu
12. [Słowo kluczowe [MeleeCover] — opis] - 이 효과를 부여한 대상의 스킬 종료시, 해당 아군을 공격한 적을 ‘근접 지원’ 스킬로 일방 공격함.\n- 근접 지원 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음
   źródło: BattleKeywords.json :: dataList[id=MeleeCover].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with the 'Melee Support' Skill against the same enemy that attacked Unit A. Activates at Unit A's Skill End.\n- The Skill used due to the 'Melee Support' effect does not affect Unit B's upcoming Skills list.
   PL: - Na koniec umiejętności celu, któremu nadano ten efekt, atakuje jednostronnie umiejętnością ‘Wsparcie w Zwarciu’ wroga, który zaatakował tego sojusznika.\n- Wsparcie w zwarciu nie wpływa na listę umiejętności do użycia danej postaci
13. [Słowo kluczowe [RequestedTarget] — nazwa] 의뢰 대상
   źródło: BattleKeywords.json :: dataList[id=RequestedTarget].name
   kontekst: identyfikator tagu w tekstach: `[RequestedTarget]`
   limit: do 40 znaków
   EN: Requested Target
   PL: Cel Zlecenia
14. [Słowo kluczowe [RequestedTarget] — opis] 참격, 관통, 타격 중 1.5 이하인 내성 +0.2. 이 버프가 부여된 대상을 처치하면, 모든 E.G.O 자원을 1 얻고 처치한 대상의 정신력을 10 회복시킴
   źródło: BattleKeywords.json :: dataList[id=RequestedTarget].desc
   limit: do 250 znaków
   EN: +0.2 Resistance to Attack Types with 1.5 or less Resistance. If the target with this effect is defeated, gain 1 E.G.O resource for all Affinities, and the unit that defeated the target heals 10 SP
   PL: +0,2 do odporności 1,5 lub niższych na Cięcie, Przebicie i Uderzenie. Po zabiciu celu z tym efektem zyskuje po 1 ze wszystkich zasobów E.G.O, a zabójca celu odzyskuje 10 pkt Poczytalności
15. [Słowo kluczowe [GlowingLantern] — nazwa] 미끼 요정
   źródło: BattleKeywords.json :: dataList[id=GlowingLantern].name
   kontekst: identyfikator tagu w tekstach: `[GlowingLantern]`
   limit: do 40 znaków
   EN: Fairy Lure
   PL: Wróżkowa Przynęta
16. [Słowo kluczowe [GlowingLantern] — opis] - 최댓값 5\n- 턴 시작 시 조작 패널에서 가장 왼쪽 슬롯이 도발치 10 얻음\n- 자신의 받는 피해량 + 50%\n- 피격 시 대상에게 파열 1 부여 (대상의 스킬당 최대 3회)\n· 자신의 체력이 최대 체력의 50% 미만이면, 파열 1 추가 부여\n· 대상의 파열 위력이 15 이상이면, 이 효과로 파열을 부여하지 않음\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=GlowingLantern].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: leftmost Slot on the Dashboard gains +10 Aggro\n- Take +50% damage\n- When hit, inflict 1 Rupture against the Attacker (3 times per target's Skill)\n· At less than 50% HP, inflict 1 additional Rupture\n· If the target has 15+ Rupture, this effect does not inflict Rupture\n- Reduced by 1 at Turn End
   PL: - Maks. wartość 5\n- Na początku tury pierwszy od lewej slot na panelu sterowania zyskuje Prowokację 10\n- Otrzymywane obrażenia +50%\n- Po ciosie nakłada na atakującego Rozerwanie 1 (maks. 3 razy na umiejętność celu)\n· Jeśli własne HP jest poniżej 50% maks. HP, nakłada dodatkowo Rozerwanie 1\n· Jeśli moc Rozerwania celu wynosi co najmniej 15, ten efekt nie nakłada Rozerwania\n- Na koniec tury maleje o 1
17. [Słowo kluczowe [HoldingBreath] — nazwa] 깊은 들숨
   źródło: BattleKeywords.json :: dataList[id=HoldingBreath].name
   kontekst: identyfikator tagu w tekstach: `[HoldingBreath]`
   limit: do 40 znaków
   EN: Deep Inhale
   PL: Głęboki Wdech
18. [Słowo kluczowe [HoldingBreath] — opis] - 최댓값 : 20\n- 크리티컬 발동 시 호흡 위력이 15, 호흡 횟수가 5 이상이면, 호흡 위력을 (보유한 호흡 위력/5)만큼 소모하여 크리티컬 피해량이 (소모한 값 x 4)%만큼 증가하고 수치 1 소모
   źródło: BattleKeywords.json :: dataList[id=HoldingBreath].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- On Crit, at 15+ Poise Potency and 5+ Poise Count, consume (Poise Potency on self / 5) Poise Potency to deal +(Poise Potency consumed x 4)% damage on Critical Hit and lose 1 Stack
   PL: - Maks. wartość: 20\n- Gdy nastąpi trafienie krytyczne, a moc Oddechu wynosi co najmniej 15 i licznik co najmniej 5: zużywa moc Oddechu równą (posiadana moc Oddechu/5), obrażenia krytyczne rosną o (zużyta wartość x 4)% i zużywa 1 wartość efektu
19. [Słowo kluczowe [HoldingBreath] — podsumowanie] 크리티컬 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=HoldingBreath].summary
   limit: do 120 znaków
   EN: Deal more Damage on Critical Hit
   PL: Wzrost Obrażeń Krytycznych
20. [Słowo kluczowe [NebulizerInhale] — nazwa] 네뷸라이저 β
   źródło: BattleKeywords.json :: dataList[id=NebulizerInhale].name
   kontekst: identyfikator tagu w tekstach: `[NebulizerInhale]`
   limit: do 40 znaków
   EN: Nebulizer β
   PL: Nebulizer β
21. [Słowo kluczowe [NebulizerInhale] — opis] - 최댓값 : 5\n- 이 효과는 이번 전투 동안 유지됨\n- 오만 완전 공명을 발동하였다면 전투 시작 시, 자신과 무작위 아군 (스택)명이 호흡 3 얻고 호흡 횟수 3 증가 (호흡 또는 호흡 횟수를 스스로 사용하거나 획득하는 스킬을 보유한 아군 중 호흡 위력이 낮은 대상에게 우선 적용)
   źródło: BattleKeywords.json :: dataList[id=NebulizerInhale].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- This effect persists throughout the Encounter\n- When activating Pride A-Reson.: on Combat Start, apply 3 Poise and +3 Poise Count on self and (Stack) allies (prioritizes allies that gain or use Poise or Poise Count; among them, prioritize allies with the least Poise Potency)
   PL: - Maks. wartość: 5\n- Trwa do końca tej walki\n- Jeśli aktywowano pełny rezonans Pychy, na początku walki ta jednostka i losowi sojusznicy w liczbie (wartość) zyskują Oddech 3, a licznik Oddechu rośnie o 3 (pierwszeństwo mają sojusznicy z umiejętnościami, które same zużywają lub zyskują Oddech albo licznik Oddechu, spośród nich ci z niską mocą Oddechu)
22. [Słowo kluczowe [NebulizerInhale] — podsumowanie] 호흡 위력 얻음, 호흡 횟수 증가
   źródło: BattleKeywords.json :: dataList[id=NebulizerInhale].summary
   limit: do 120 znaków
   EN: Gain Poise and Poise Count
   PL: Zyskuje moc Oddechu, licznik Oddechu rośnie
23. [Słowo kluczowe [Hohenheim_LowMorale] — nazwa] 고뇌
   źródło: BattleKeywords.json :: dataList[id=Hohenheim_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Hohenheim_LowMorale]`
   limit: do 40 znaków
   EN: Anguish
   PL: Udręka
24. [Słowo kluczowe [Hohenheim_LowMorale] — opis] 턴 시작 시, 취약 1, 정신력 회복 효율 감소 2 얻음
   źródło: BattleKeywords.json :: dataList[id=Hohenheim_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: gain 1 Fragile and 2 SP Heal Efficiency Down
   PL: Na początku tury zyskuje Podatność 1 i Osłabienie Leczenia Poczytalności 2
25. [Słowo kluczowe [Hohenheim_Panic] — nazwa] 고뇌
   źródło: BattleKeywords.json :: dataList[id=Hohenheim_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Hohenheim_Panic]`
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Słowo kluczowe [Hohenheim_Panic] — opis] 턴 시작 시, 취약 2 정신력 회복 효율 감소 3 얻음
   źródło: BattleKeywords.json :: dataList[id=Hohenheim_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: gain 2 Fragile and 3 SP Heal Efficiency Down
   PL: Na początku tury zyskuje Podatność 2 i Osłabienie Leczenia Poczytalności 3
27. [Słowo kluczowe [BlackCloud] — nazwa] 검은 구름
   źródło: BattleKeywords.json :: dataList[id=BlackCloud].name
   kontekst: identyfikator tagu w tekstach: `[BlackCloud]`
   limit: do 40 znaków
   EN: Dark Cloud
   PL: Czarna Chmura
28. [Słowo kluczowe [BlackCloud] — opis] 최댓값 : 1\n이번 턴에 자신이 사용하는 기본 공격 스킬의 코인이 파괴 불가 코인으로 변경되며, 해당 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고, 코인에서 적에게 부여하는 출혈 효과의 값 +1\n합 패배시 최종 위력 3 증가\n턴 종료시 버프 소멸
   źródło: BattleKeywords.json :: dataList[id=BlackCloud].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 1\nConverts all of this unit's Base Attack Skill Coins used this turn to Unbreakable Coins, prevents damage from Staggering this unit until Skill End, and inflict +1 more of Bleed effects\nOn Clash Lose: gain Final Power +3\nTurn End: this effect expires
   PL: Maks. wartość: 1\nMonety podstawowych umiejętności ataku używanych w tej turze zmieniają się w Niezniszczalne Monety, do końca tej umiejętności obrażenia nie wprawiają w stan przełamania, a efekty Krwawienia nakładane monetami na wrogów mają wartość +1\nPrzy przegranym starciu moc końcowa rośnie o 3\nEfekt znika na koniec tury
29. [Słowo kluczowe [BlackCloud] — podsumowanie] 공격 스킬이 [파괴 불가 코인]으로 변경되고 효과가 강화됨.
   źródło: BattleKeywords.json :: dataList[id=BlackCloud].summary
   limit: do 120 znaków
   EN: Converts Attack Skill to Unbreakable Coin and gains a new effect
   PL: Umiejętności ataku zmieniają się w [Niezniszczalne Monety], a ich efekty zostają wzmocnione.
30. [Słowo kluczowe [BlackCloudBlade] — nazwa] 흑운도
   źródło: BattleKeywords.json :: dataList[id=BlackCloudBlade].name
   kontekst: identyfikator tagu w tekstach: `[BlackCloudBlade]`
   limit: do 40 znaków
   EN: Dark Cloud Blade
   PL: Kokuuntō
31. [Słowo kluczowe [BlackCloudBlade] — opis] 최댓값 : 1\n참격 위력 1 증가 \n참격 스킬로 공격 적중시 출혈 1 부여
   źródło: BattleKeywords.json :: dataList[id=BlackCloudBlade].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 1\nGain 1 Slash Power\nInflict 1 Bleed On Hit with Slash Skills
   PL: Maks. wartość: 1\nMoc Cięcia rośnie o 1 \nPrzy trafieniu umiejętnością typu Cięcie nakłada Krwawienie 1
32. [Słowo kluczowe [BlackCloudBlade] — podsumowanie] 참격 스킬 강화
   źródło: BattleKeywords.json :: dataList[id=BlackCloudBlade].summary
   limit: do 120 znaków
   EN: Enhance Slash Skills
   PL: Wzmocnienie umiejętności typu Cięcie
33. [Słowo kluczowe [EngageToBattle] — nazwa] 임전
   źródło: BattleKeywords.json :: dataList[id=EngageToBattle].name
   kontekst: identyfikator tagu w tekstach: `[EngageToBattle]`
   limit: do 40 znaków
   EN: Battle Ready
   PL: Gotów do Boju
34. [Słowo kluczowe [EngageToBattle] — opis] 최댓값 : 1\n자신의 스킬, 코인 효과로 출혈 위력, 횟수를 부여할 때 부여하는 값 +1\n이번 전투 동안 참격 위력 증가 1, 참격 피해량 증가 3 얻음
   źródło: BattleKeywords.json :: dataList[id=EngageToBattle].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Value: 1\nBleed Potency and Count inflicted using this unit's Skill or Coin effects: +1\nGain 1 Slash Power Up and 3 Slash DMG Up for the duration of this Encounter
   PL: Maks. wartość: 1\nGdy efektami własnych umiejętności i monet nakłada moc lub licznik Krwawienia, nakładana wartość +1\nZyskuje na tę walkę Wzrost Mocy Cięcia 1 i Wzrost Obrażeń od Cięcia 3
35. [Słowo kluczowe [EngageToBattle] — podsumowanie] 참격 스킬 강화, 출혈 부여량 증가.
   źródło: BattleKeywords.json :: dataList[id=EngageToBattle].summary
   limit: do 120 znaków
   EN: Enhance Slash Skills and inflict more Bleed
   PL: Wzmocnienie umiejętności typu Cięcie, więcej nakładanego Krwawienia.
36. [Słowo kluczowe [CloudWall] — nazwa] 구름 장벽
   źródło: BattleKeywords.json :: dataList[id=CloudWall].name
   kontekst: identyfikator tagu w tekstach: `[CloudWall]`
   limit: do 40 znaków
   EN: Cumulus Wall
   PL: Bariera z Chmur
37. [Słowo kluczowe [CloudWall] — opis] 최댓값 : 1\n수비 스킬 최종 위력 +1\n‘뒷골목의 규칙’으로 공격 종료시 또는 턴 종료시 버프 소멸
   źródło: BattleKeywords.json :: dataList[id=CloudWall].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 1\nDefense Skill Final Power +1\nThis effect expires at Turn End or Attack End of the following: 'Rules of the Backstreets'
   PL: Maks. wartość: 1\nMoc końcowa umiejętności obronnych +1\nEfekt znika po ataku umiejętnością ‘Zasady Zaułków’ lub na koniec tury
38. [Słowo kluczowe [CloudWall] — podsumowanie] 수비 스킬 강화
   źródło: BattleKeywords.json :: dataList[id=CloudWall].summary
   limit: do 120 znaków
   EN: Enhance Defense Skill
   PL: Wzmocnienie Umiejętności Obronnych
39. [Słowo kluczowe [ScarletResultUp] — nazwa] 색욕 위력 증가
   źródło: BattleKeywords.json :: dataList[id=ScarletResultUp].name
   kontekst: identyfikator tagu w tekstach: `[ScarletResultUp]`
   limit: do 40 znaków
   EN: Lust Power Up
   PL: Wzrost Mocy Żądzy
40. [Słowo kluczowe [ScarletResultUp] — opis] 이번 턴 동안 색욕 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=ScarletResultUp].desc
   limit: do 120 znaków
   EN: Lust Skills gain Final Power by the effect’s Count for one turn.
   PL: W tej turze moc końcowa umiejętności typu Żądza rośnie o wartość efektu
41. [Słowo kluczowe [NebulizerExhale] — nazwa] 네뷸라이저 α
   źródło: BattleKeywords.json :: dataList[id=NebulizerExhale].name
   kontekst: identyfikator tagu w tekstach: `[NebulizerExhale]`
   limit: do 40 znaków
   EN: Nebulizer α
   PL: Nebulizer α
42. [Słowo kluczowe [NebulizerExhale] — opis] - 최댓값 : 5\n- 이 효과는 이번 전투 동안 유지됨\n- 전투 시작시 자신을 포함한 모든 아군이 호흡 위력 1 얻고, 호흡 횟수 1 증가
   źródło: BattleKeywords.json :: dataList[id=NebulizerExhale].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- This effect persists throughout the Encounter\n- Combat Start: on all allies, including this unit, apply 1 Poise Potency and +1 Poise Count
   PL: - Maks. wartość: 5\n- Ten efekt utrzymuje się do końca tej walki\n- Na początku walki wszyscy sojusznicy, także ta jednostka, zyskują moc Oddechu 1, a licznik Oddechu rośnie o 1
43. [Słowo kluczowe [ReleaseBreath] — nazwa] 가쁜 날숨
   źródło: BattleKeywords.json :: dataList[id=ReleaseBreath].name
   kontekst: identyfikator tagu w tekstach: `[ReleaseBreath]`
   limit: do 40 znaków
   EN: Shallow Exhale
   PL: Urywany Wydech
44. [Słowo kluczowe [ReleaseBreath] — opis] - 최댓값 : 1\n- 자신의 호흡 위력이 20 이상이면, 자신의 스킬, 코인 효과로 호흡 위력을 얻을 때, 횟수 1 증가.\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=ReleaseBreath].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- At 20+ Poise Potency, gain +1 Count as well whenever this unit gains Poise Potency with Skill and Coin effects\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Jeśli moc Oddechu na sobie wynosi co najmniej 20, przy zyskiwaniu mocy Oddechu z efektów własnych umiejętności i monet licznik rośnie o 1.\n- Znika na koniec tury
45. [Słowo kluczowe [FirePunchFuel] — nazwa] 12구산 연료
   źródło: BattleKeywords.json :: dataList[id=FirePunchFuel].name
   kontekst: identyfikator tagu w tekstach: `[FirePunchFuel]`
   limit: do 40 znaków
   EN: District 12 Fuel
   PL: Paliwo z 12. Dzielnicy
46. [Słowo kluczowe [FirePunchFuel] — opis] 최댓값: 100\n특정 스킬 사용 시 연료가 소모됨.\n수치가 50 이하가 되면, 과열 연료가 됨
   źródło: BattleKeywords.json :: dataList[id=FirePunchFuel].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 100\nConsumed by certain Skills.\nAt 50- Stack, become Overheated Fuel
   PL: Maks. wartość: 100\nZużywane przez część umiejętności.\nPrzy 50 lub mniej staje się Przegrzanym Paliwem
47. [Słowo kluczowe [FirePunchFuelOverheated] — nazwa] 과열 연료
   źródło: BattleKeywords.json :: dataList[id=FirePunchFuelOverheated].name
   kontekst: identyfikator tagu w tekstach: `[FirePunchFuelOverheated]`
   limit: do 40 znaków
   EN: Overheated Fuel
   PL: Przegrzane Paliwo
48. [Słowo kluczowe [FirePunchFuelOverheated] — opis] 최댓값: 100\n과열 연료 상태에서 12구산 연료를 소모 시, 대신 과열 연료가 소모됨\n이 연료를 소모 시, 12구산 연료가 소모된 것으로 판정됨\n수치가 50 초과시, 12구산 연료가 됨
   źródło: BattleKeywords.json :: dataList[id=FirePunchFuelOverheated].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 100\nConsuming District 12 Fuel in Overheated Fuel State consumes Overheated Fuel instead\nConsuming Overheated Fuel counts as consuming District 12 Fuel\nAt over 50 Stack, become District 12 Fuel
   PL: Maks. wartość: 100\nW stanie przegrzanego paliwa zamiast Paliwa z 12. Dzielnicy zużywane jest przegrzane paliwo\nJego zużycie liczy się jako zużycie Paliwa z 12. Dzielnicy\nGdy wartość przekroczy 50, zmienia się w Paliwo z 12. Dzielnicy
49. [Słowo kluczowe [DianxueDonQuixote] — nazwa] 점혈 - 돈키호테
   źródło: BattleKeywords.json :: dataList[id=DianxueDonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[DianxueDonQuixote]`
   limit: do 40 znaków
   EN: Nerve Strike - Don Quixote
   PL: Cios w Punkt Witalny - Don Quixote
50. [Słowo kluczowe [DianxueDonQuixote] — opis] - 최댓값 : 3\n- 점혈을 부여한 캐릭터가 대상(또는 부위)의 점혈 수치에 따라 다음 효과를 얻음\n· 1스택 : 합 위력 +1\n· 2스택 : 기본 위력 +1\n· 3스택 : 합 위력 +1, 기본 위력 +1\n- 부여한 캐릭터가 다른 대상(또는 부위)에게 이 효과를 부여하면 소멸\n- 다른 캐릭터의 점혈이 부여될 경우, 교체됨 (수치 유지)
   źródło: BattleKeywords.json :: dataList[id=DianxueDonQuixote].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- The unit that inflicted this Nerve Strike gains the following effects based on target's (or targeted Part's) Nerve Strike Stack\n· 1x Stack: Gain Clash Power +1\n· 2x Stack: Gain Base Power +1\n· 3x Stack: Gain Clash Power +1 and Base Power +1\n- Expires if the unit that inflicted it inflicts this effect against a different target (or a different Part)\n- Replaced when another unit inflicts Nerve Strike (Stacks are preserved)
   PL: - Maks. wartość: 3\n- Postać, która nałożyła Cios w Punkt Witalny, zyskuje następujące efekty zależnie od wartości tego efektu na celu (lub części):\n· 1: siła starcia +1\n· 2: moc bazowa +1\n· 3: siła starcia +1, moc bazowa +1\n- Znika, gdy nakładająca postać nałoży ten efekt na inny cel (lub część)\n- Gdy inna postać nałoży swój Cios w Punkt Witalny, efekt zostaje zastąpiony (wartość zostaje)
51. [Słowo kluczowe [VengeanceBookSinclair] — nazwa] 앙갚음 장부 [싱클레어]
   źródło: BattleKeywords.json :: dataList[id=VengeanceBookSinclair].name
   kontekst: identyfikator tagu w tekstach: `[VengeanceBookSinclair]`
   limit: do 40 znaków
   EN: Book of Vengeance [Sinclair]
   PL: Księga Zemsty [Sinclair]
52. [Słowo kluczowe [VengeanceBookSinclair] — opis] - 최댓값 : 30\n- 피해량이 (수치)%만큼 증가 (최대 30%)\n- 수치에 따라 다음 턴에 효과 얻음\n· 10 ~ : 타격 피해량 증가 1 얻음\n· 20 ~ : 속도 최댓값 1 증가, 위력 증가 1 얻음\n· 30 : 타격 피해량 증가 2 얻음
   źródło: BattleKeywords.json :: dataList[id=VengeanceBookSinclair].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Deal more damage equal to (Stack)% (max 30%)\n- Gain the following effects next turn based on Stack:\n· At 10+ Stack: gain 1 Blunt DMG Up\n· At 20+ Stack: Max Speed +1, gain 1 Power Up\n· At 30 Stack: gain 2 Blunt DMG Up
   PL: - Maks. wartość: 30\n- Obrażenia rosną o (wartość)% (maks. 30%)\n- Zależnie od wartości zyskuje efekty na następną turę\n· 10 ~ : zyskuje Wzrost Obrażeń od Uderzenia 1\n· 20 ~ : maks. szybkość +1, zyskuje Wzrost Mocy 1\n· 30: zyskuje Wzrost Obrażeń od Uderzenia 2
53. [Słowo kluczowe [VendettaMark] — nazwa] 복수 대상
   źródło: BattleKeywords.json :: dataList[id=VendettaMark].name
   kontekst: identyfikator tagu w tekstach: `[VendettaMark]`
   limit: do 40 znaków
   EN: Vendetta Mark
   PL: Cel Odwetu
54. [Słowo kluczowe [VendettaMark] — opis] - 최댓값 : 10 \n- 특정 스킬 또는 패시브에 의해 소모됨\n- 수치 1당 중지 소속 적에게 받는 피해 +2% (최대 20%)\n- 턴 종료 시 이 수치가 가장 높으면, 다음 턴에 형제자매의 앙갚음 대상 1 얻음\n(앙갚음 대상 보유 여부와 별개로 적용되며, 수치가 동일한 경우에는 남은 체력 비율이 더 높은 쪽을 대상으로 함)
   źródło: BattleKeywords.json :: dataList[id=VendettaMark].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Consumed by certain Skills or Passives\n- Take +2% damage from The Middle enemies for every Stack (max 20%)\n- Turn End: The unit that has the highest Stack of this effect gains 1 Sibling Vengeance Mark next turn\n(Counted separately from Vengeance Mark; if more than a single unit has the highest Stack of this effect, this effect targets the one that has a higher HP percentage)
   PL: - Maks. wartość: 10 \n- Zużywana przez określone umiejętności lub pasywki\n- Za każdy punkt wartości obrażenia otrzymywane od wrogów ze Środkowego Palca +2% (maks. 20%)\n- Jeśli na koniec tury ta wartość jest najwyższa, zyskuje na następną turę Cel Zemsty Rodzeństwa 1\n(działa niezależnie od posiadania Celu Zemsty; przy równych wartościach wybierany jest ten, kto ma wyższy procent pozostałego HP)
55. [Słowo kluczowe [RetaliationBookFamily] — nazwa] 형제자매의 앙갚음 대상
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookFamily].name
   kontekst: identyfikator tagu w tekstach: `[RetaliationBookFamily]`
   limit: do 40 znaków
   EN: Sibling Vengeance Mark
   PL: Cel Zemsty Rodzeństwa
56. [Słowo kluczowe [RetaliationBookFamily] — opis] - 최댓값 : 1\n- 턴 종료 시, 사라짐\n- 모든 인격의 앙갚음 대상으로 취급됨
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookFamily].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Expires at Turn End\n- Every Identity treats this unit as having their Vengeance Mark
   PL: - Maks. wartość: 1\n- Znika na koniec tury\n- Wszystkie Tożsamości traktują ten cel jako Cel Zemsty
57. [Słowo kluczowe [BirdCage] — nazwa] 달궈진 새장
   źródło: BattleKeywords.json :: dataList[id=BirdCage].name
   kontekst: identyfikator tagu w tekstach: `[BirdCage]`
   limit: do 40 znaków
   EN: Searing Birdcage
   PL: Rozżarzona Klatka
58. [Słowo kluczowe [BirdCage] — opis] - 최댓값: 5\n- 대상에게 화상이 있으면, 수치당 분노 내성 +0.1 (이 효과로 분노 내성은 2.0 초과가 될 수 없음)\n- 턴 종료 시, 다음 턴에 속박을 수치만큼 얻음\n- 턴 종료 시 수치 반으로 감소 (소수점 버림)\n※ 이 효과는 갱신되지 않음
   źródło: BattleKeywords.json :: dataList[id=BirdCage].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 5\nIf this unit has Burn, Wrath Resistance +0.1 for every Stack (cannot exceed 2.0 Wrath Resistance with this effect)\nTurn End: gain Bind equal to Stack next turn\nTurn End: halve Stack (rounded down)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Maks. wartość: 5\n- Jeśli jednostka ma Oparzenie, za każdy punkt wartości odporność na Gniew +0,1 (ten efekt nie podniesie odporności na Gniew powyżej 2,0)\n- Na koniec tury zyskuje na następną turę Spętanie równe wartości\n- Na koniec tury wartość maleje o połowę (z zaokrągleniem w dół)\n※ Tego efektu nie można odnowić
59. [Słowo kluczowe [BirdCage] — podsumowanie] 수치당 분노 내성 +0.1
   źródło: BattleKeywords.json :: dataList[id=BirdCage].summary
   limit: do 120 znaków
   EN: Wrath Resistance +0.1 for every Stack
   PL: Za każdy punkt wartości odporność na Gniew +0,1
60. [Słowo kluczowe [WideAreaRampage] — nazwa] 광역 난사
   źródło: BattleKeywords.json :: dataList[id=WideAreaRampage].name
   kontekst: identyfikator tagu w tekstach: `[WideAreaRampage]`
   limit: do 40 znaków
   EN: Unfocused Volley
   PL: Rozproszony Ostrzał
61. [Słowo kluczowe [WideAreaRampage] — opis] - 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격\n· 첫 코인은 반드시 메인 공격 대상에게 적중함\n· 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨
   źródło: BattleKeywords.json :: dataList[id=WideAreaRampage].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When this Skill flips Coins, each Coin flips against a random enemy among its targets\n· The first Coin always targets the main target\n· All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected
   PL: - Przy rzucie każdą monetą tej umiejętności losowo wybiera jeden z celów ataku\n· Pierwsza moneta zawsze trafia w główny cel\n· Wszystkie efekty przy trafieniu i obrażenia danej monety dotyczą tylko celu wybranego w ten sposób
62. [Słowo kluczowe [WideAreaRampage] — podsumowanie] 공격 대상 중 하나를 무작위로 선택해 공격
   źródło: BattleKeywords.json :: dataList[id=WideAreaRampage].summary
   limit: do 120 znaków
   EN: Attack indiscriminately among selected targets
   PL: Losowo wybiera jeden z celów ataku
63. [Słowo kluczowe [ActivatedEgoPassive] — nazwa] E.G.O 패시브
   źródło: BattleKeywords.json :: dataList[id=ActivatedEgoPassive].name
   kontekst: identyfikator tagu w tekstach: `[ActivatedEgoPassive]`
   limit: do 40 znaków
   EN: E.G.O Passives
   PL: Pasywki E.G.O
64. [Słowo kluczowe [ActivatedEgoPassive] — opis] 현재 적용 중인 E.G.O 패시브
   źródło: BattleKeywords.json :: dataList[id=ActivatedEgoPassive].desc
   limit: do 120 znaków
   EN: Active E.G.O Passives
   PL: Obecnie działające pasywki E.G.O
65. [Słowo kluczowe [BurstPoison] — nazwa] 주살【독】
   źródło: BattleKeywords.json :: dataList[id=BurstPoison].name
   kontekst: identyfikator tagu w tekstach: `[BurstPoison]`
   limit: do 40 znaków
   EN: Deathrite【Venom】
   PL: Wyrok [Jad]
66. [Słowo kluczowe [BurstPoison] — opis] 기본값: 5\n- 주살\n- 대상에게 크리티컬 피해를 받아 파열이 발동될 때, 1 감소\n- 버프 효과에 의해 감소할 때, 공격 레벨 감소 1 또는 방어 레벨 감소 1 얻음 (턴 당 3회 발동)\n버프 효과에 의해 감소할 때, 수치가 0이면, (파열 위력)만큼 탐식 피해를 받음\n- ※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords.json :: dataList[id=BurstPoison].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 5\n- Deathrite\n- When getting Rupture triggered by a Critical Hit from the target, lose 1 Stack\n- When losing Stacks due to this effect, gain 1 Offense Level Down or 1 Defense Level Down (3 times per turn)\n- When losing Stacks due to this effect, if the Stack drops to 0, take Gluttony damage equal to Rupture Potency on self\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 5\n- Wyrok\n- Gdy trafienie krytyczne celu wywołuje Rozerwanie, maleje o 1\n- Gdy maleje przez ten efekt, zyskuje Spadek Poziomu Ataku 1 lub Spadek Poziomu Obrony 1 (maks. 3 razy na turę)\nJeśli po spadku przez ten efekt wartość wynosi 0, otrzymuje obrażenia od Obżarstwa równe (moc Rozerwania)\n- ※ Tego efektu nie można odnowić.
67. [Słowo kluczowe [SnakeStance] — nazwa] 사완
   źródło: BattleKeywords.json :: dataList[id=SnakeStance].name
   kontekst: identyfikator tagu w tekstach: `[SnakeStance]`
   limit: do 40 znaków
   EN: Serpent Arm
   PL: Wężowe Ramię
68. [Słowo kluczowe [SnakeStance] — opis] 최댓값: 3\n턴 종료 시, 다음 턴에 호흡 3 얻음, 호흡 횟수 2 증가\n기본 공격 스킬 사용시 대상에게 파열이 있으면, 호흡 5 얻음\n턴 종료 시, 1 감소
   źródło: BattleKeywords.json :: dataList[id=SnakeStance].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\nTurn End: gain 3 Poise and +2 Poise Count next turn\nOn Base Attack Skill use, if target has Rupture, gain 5 Poise\nTurn End: lose 1 Stack
   PL: Maks. wartość: 3\nKoniec tury: w następnej Oddech 3 i licznik Oddechu +2\nPodst. umiejętność ataku na cel z Rozerwaniem: Oddech 5\nNa koniec tury maleje o 1
69. [Słowo kluczowe [BurstZilu] — nazwa] 주살【파】
   źródło: BattleKeywords.json :: dataList[id=BurstZilu].name
   kontekst: identyfikator tagu w tekstach: `[BurstZilu]`
   limit: do 40 znaków
   EN: Deathrite 【Fissure】
   PL: Wyrok [Rozłam]
70. [Słowo kluczowe [BurstZilu] — opis] - 기본값 : 3\n- 자신에게 주살이 있는 상태에서 파열이 발동될 때, 수치가 1 감소하고, 다음 턴에 속박 1 부여\n· 해당 효과가 발동할 때 자신에게 다음 턴에 부여되는 속박이 3 이상이면, 속박 부여 대신 수치 2 감소\n- 수치가 0이 될 때, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords.json :: dataList[id=BurstZilu].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- When getting Rupture triggered while this unit has Deathrite, lose 1 Stack, and gain 1 Bind next turn\n· When this effect activates, if this unit is to gain 3 or more Bind next turn, lose 2 Stacks instead of gaining Bind\n- At 0 Stack, take Gluttony damage equal to Rupture Potency on self\n※ Cannot gain additional Stacks of this effect while it is already active.
   PL: - Wartość bazowa: 3\n- Gdy u jednostki z Wyrokiem zostanie wywołane Rozerwanie, wartość maleje o 1 i nakłada na następną turę Spętanie 1\n· Jeśli przy tym Spętanie nakładane na następną turę wynosi już co najmniej 3, zamiast nakładać Spętanie wartość maleje o 2\n- Gdy wartość spadnie do 0, otrzymuje obrażenia od Obżarstwa równe (moc Rozerwania)\n※ Tego efektu nie można odnowić.
71. [Słowo kluczowe [SupportProtect] — nazwa] 원호 방어
   źródło: BattleKeywords.json :: dataList[id=SupportProtect].name
   kontekst: identyfikator tagu w tekstach: `[SupportProtect]`
   limit: do 40 znaków
   EN: Assist Defense
   PL: Osłanianie
72. [Słowo kluczowe [SupportProtect] — opis] - 최댓값 : 3\n- 아군이 적에게 일방공격 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고, 원호 방어 전용 스킬 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 발동\n- 수비 스킬을 장착한 아군에게는 발동하지 않음\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=SupportProtect].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When an ally is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then, use the unique Skill that activates for Assist Defense\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- Does not activate for allies who equipped Defense Skills\n- Expires at Turn End
   PL: - Maks. wartość: 3\n- Gdy sojusznik ma otrzymać atak jednostronny od wroga, zużywa 1 punkt wartości, przekierowuje atak na siebie i używa specjalnej umiejętności Osłaniania\n- Jeśli Osłanianie ma kilku sojuszników, pierwszeństwo ma ten z najwyższą wartością\n- Nie działa w obronie sojuszników z umiejętnością obronną\n- Znika na koniec tury
73. [Słowo kluczowe [EnhanceZilu] — nazwa] 천구성도
   źródło: BattleKeywords.json :: dataList[id=EnhanceZilu].name
   kontekst: identyfikator tagu w tekstach: `[EnhanceZilu]`
   limit: do 40 znaków
   EN: Tianjiu Star's Blade
   PL: Ostrze Gwiazdy Dociekań Niebios
74. [Słowo kluczowe [EnhanceZilu] — opis] - 최대값 : 20\n- 수치가 10 이상이면, 턴 종료 시 다음 턴에 신속 1 얻음\n- 특정 스킬에 사용됨
   źródło: BattleKeywords.json :: dataList[id=EnhanceZilu].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- At 10+ Stack: at Turn End, gain 1 Haste next turn\n- Used for certain Skills
   PL: - Maks. wartość: 20\n- Przy wartości co najmniej 10 na koniec tury: Przyspieszenie 1 w nast. turze\n- Dla części umiejętności
75. [Słowo kluczowe [BurstVulnerableZilu] — nazwa] 붕괴 표식
   źródło: BattleKeywords.json :: dataList[id=BurstVulnerableZilu].name
   kontekst: identyfikator tagu w tekstach: `[BurstVulnerableZilu]`
   limit: do 40 znaków
   EN: Mark of Decay
   PL: Znak Rozpadu
76. [Słowo kluczowe [BurstVulnerableZilu] — opis] - 최대값 : 1\n- 탐식 속성 스킬로 받는 피해량 +10%\n- 주살로 받는 피해량 +10%\n- 턴 종료 시 제거
   źródło: BattleKeywords.json :: dataList[id=BurstVulnerableZilu].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take +10% damage from Gluttony Skills\n- Take +10% damage from Deathrite\n- Removed at Turn End
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od umiejętności typu Obżarstwo +10%\n- Obrażenia otrzymywane od Wyroku +10%\n- Znika na koniec tury
77. [Słowo kluczowe [SupportProtectTypo] — nazwa] 원호 방어
   źródło: BattleKeywords.json :: dataList[id=SupportProtectTypo].name
   kontekst: identyfikator tagu w tekstach: `[SupportProtectTypo]`
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Słowo kluczowe [EntangledCurseTalisman] — nazwa] 얽혀버린 저주 부적
   źródło: BattleKeywords.json :: dataList[id=EntangledCurseTalisman].name
   kontekst: identyfikator tagu w tekstach: `[EntangledCurseTalisman]`
   limit: do 40 znaków
   EN: Twisted Curse Talisman
   PL: Splątany Talizman Klątwy
79. [Słowo kluczowe [EntangledCurseTalisman] — opis] - 최댓값 : 10\n- 턴 종료 시 제거\n- 수치가 10 이상이면, 스킬 피해로 30 이상의 피해를 받았을 때 파열 횟수 1 증가, 파열 위력만큼 탐식 피해받음 (턴 당 1회)\n- 이 효과가 제거될 때 다음 턴에 (수치/4)만큼 공격 위력 감소 부여 (최대 2)\n※ 이 효과는 갱신되지 않음
   źródło: BattleKeywords.json :: dataList[id=EntangledCurseTalisman].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Expires at Turn End\n- At 10+ Stack, when taking 30+ damage from a Skill: gain +1 Rupture Count; take Gluttony damage equal to Rupture Potency on self (once per turn)\n- When this effect expires, gain (Stack / 4) Attack Power Down next turn (max 2)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Maks. wartość: 10\n- Znika na koniec tury\n- Jeśli wartość wynosi co najmniej 10, po otrzymaniu co najmniej 30 obrażeń od umiejętności licznik Rozerwania rośnie o 1 i otrzymuje obrażenia od Obżarstwa równe mocy Rozerwania (1 raz na turę)\n- Gdy ten efekt znika, nakłada na następną turę Spadek Mocy Ataku równy (wartość/4) (maks. 2)\n※ Tego efektu nie można odnowić
80. [Słowo kluczowe [CentipedePoison] — nazwa] 지네 독
   źródło: BattleKeywords.json :: dataList[id=CentipedePoison].name
   kontekst: identyfikator tagu w tekstach: `[CentipedePoison]`
   limit: do 40 znaków
   EN: Centipede Venom
   PL: Jad Skolopendry
81. [Słowo kluczowe [CentipedePoison] — opis] - 최댓값: 20\n- 턴 종료 시 (수치/4)만큼 다음 턴에 방어 레벨 감소 얻음 (소수점 버림)\n- 턴 종료 시 수치만큼 탐식 피해를 받고, 수치가 반으로 감소 (소수점 버림)\n사망시, 이 유닛 아군 중 지네 독이 없거나 가장 적은 대상(집중 전투일 경우, 부위로 판정)에게 위력만큼 옮겨감
   źródło: BattleKeywords.json :: dataList[id=CentipedePoison].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Turn End: Gain (Stack / 4) Defense Level Down next turn (rounded down)\n- Turn End: Take Gluttony damage equal to Stack, and halve the Stack (rounded down)\nUpon death, transfers to this unit's ally (for Focused Encounters, a different Part) that has none or the least Centipede Venom Stacks.
   PL: - Maks. wartość: 20\n- Na koniec tury zyskuje na następną turę Spadek Poziomu Obrony równy (wartość/4) (z zaokrągleniem w dół)\n- Na koniec tury otrzymuje obrażenia od Obżarstwa równe wartości, a wartość maleje o połowę (z zaokrągleniem w dół)\nPo śmierci przechodzi w wartości równej mocy na sojusznika bez Jadu skolopendry lub z najmniejszym (w skupionej walce liczone według części)
82. [Słowo kluczowe [DragonLance] — nazwa] 매화첨[埋花櫼]
   źródło: BattleKeywords.json :: dataList[id=DragonLance].name
   kontekst: identyfikator tagu w tekstach: `[DragonLance]`
   limit: do 40 znaków
   EN: Flower-burying Wedge [埋花櫼]
   PL: Klin Grzebiący Kwiaty
83. [Słowo kluczowe [DragonLance] — opis] 기본값: 0\n최댓값: 3\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 수치당 공격 레벨 증가 2, 방어 레벨 감소 2 얻음\n- 턴 시작 시 수치가 3 이상이면, 오혈 1 얻음 (전투당 1회)\n- 턴 종료 시 1 증가\n※ 위 효과만으로 증가할 수 있음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루 - 종'스킬을 사용함. 해당 스킬 종료 시 매화첨 제거.\n턴 종료시 체력이 1이 되는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루 - 종'스킬 사용.
   źródło: BattleKeywords.json :: dataList[id=DragonLance].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 0\nMax Stack: 3\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: gain 2 Offense Level Up and 2 Defense Level Down for every Stack\n- Turn Start: at 3+ Stack, gain 1 Tarnished Blood (once per Encounter)\n- Turn End: gain 1 Stack\n※ Cannot raise the effect's Stack by any other means than the ones above\n- Expires upon death or Retreat\n\n- When this unit takes damage that brings their HP down to 0: instead of letting this unit's HP drop below 1, or becoming Staggered or Defeated, use the 'Tears of the Tarnished Blood - The End' Skill at the very end of that turn. Remove the Flower-burying Wedge when the Skill ends.\nWhen this unit takes damage that brings their HP down to 1 at Turn End, use 'Tears of the Tarnished Blood - The End' Skill based on this unit's Speed next turn
   PL: Wartość bazowa: 0\nMaks. wartość: 3\n- Pierwsza od lewej podstawowa umiejętność ataku na panelu sterowania staje się Niezniszczalną Monetą\n- Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Ataku 2 i Spadek Poziomu Obrony 2\n- Jeśli na początku tury wartość wynosi co najmniej 3, zyskuje Skażoną Krew 1 (1 raz na walkę)\n- Na koniec tury rośnie o 1\n※ Może rosnąć tylko dzięki powyższemu efektowi\n- Znika po śmierci lub odwrocie\n\n- Po otrzymaniu w tej turze obrażeń, które sprowadziłyby HP do 0, HP do końca tury nie spada poniżej 1, a stan przełamania wywołany obrażeniami zostaje usunięty.\nDo końca tej tury obrażenia nie przełamują ani nie zabijają tej jednostki, a na końcu kolejności tej tury używa umiejętności ‘Łzy Skażonej Krwi - Koniec’. Po jej zakończeniu Klin Grzebiący Kwiaty znika.\nJeśli na koniec tury otrzyma obrażenia sprowadzające HP do 1, w następnej turze używa ‘Łzy Skażonej Krwi - Koniec’ w kolejności według szybkości.
84. [Słowo kluczowe [CondensedBlood] — nazwa] 오혈
   źródło: BattleKeywords.json :: dataList[id=CondensedBlood].name
   kontekst: identyfikator tagu w tekstach: `[CondensedBlood]`
   limit: do 40 znaków
   EN: Tarnished Blood
   PL: Skażona Krew
85. [Słowo kluczowe [CondensedBlood] — opis] 최댓값: 5\n- 턴 종료 시 수치당 최대 체력의 20%만큼 체력 피해를 받음 (해당 피해로 인해 흐트러지지 않음)\n- 턴 종료 시 1 증가\n- 사망, 퇴각 시 제거됨
   źródło: BattleKeywords.json :: dataList[id=CondensedBlood].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 5\n- Turn End: take 20% HP damage per Stack (cannot be Staggered by this effect)\n- Gain 1 Stack at Turn End\n- Expires upon death or Retreat
   PL: Maks. wartość: 5\n- Na koniec tury za każdy punkt wartości otrzymuje obrażenia HP równe 20% maks. HP (te obrażenia nie przełamują)\n- Na koniec tury rośnie o 1\n- Znika po śmierci lub odwrocie
86. [Słowo kluczowe [YesdragonSelf] — nazwa] 매화침[埋花針]
   źródło: BattleKeywords.json :: dataList[id=YesdragonSelf].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonSelf]`
   limit: do 40 znaków
   EN: Flower-burying Pin [埋花針]
   PL: Szpila Grzebiąca Kwiaty
87. [Słowo kluczowe [YesdragonSelf] — opis] 최댓값 : 20\n- 턴 종료시 또는 피격 시 수치 1 증가\n- 수치 5당 공격 레벨 1 증가\n- 이 버프를 보유한 캐릭터가 사망 시, 모든 적에게 수치만큼 탐식 피해를 입히고 파열 5 부여\n- 사망 시 또는 퇴각 시 버프 소멸
   źródło: BattleKeywords.json :: dataList[id=YesdragonSelf].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 20\n- Gain 1 Stack at Turn End or when hit\n- Gain 1 Offense Level per 5 Stack\n- If the unit that has this effect dies, inflict Gluttony damage equal to Stack and inflict 5 Rupture\n- Expires upon death or Retreat
   PL: Maks. wartość: 20\n- Na koniec tury lub po przyjęciu ciosu wartość rośnie o 1\n- Za każde 5 punktów wartości poziom ataku rośnie o 1\n- Po śmierci postaci z efektem: zadaje wszystkim wrogom obrażenia od Obżarstwa równe wartości i nakłada Rozerwanie 5\n- Efekt znika po śmierci lub odwrocie
88. [Słowo kluczowe [YesdragonNodie] — nazwa] 불허[不許]
   źródło: BattleKeywords.json :: dataList[id=YesdragonNodie].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonNodie]`
   limit: do 40 znaków
   EN: Denial [不許]
   PL: Odmowa
89. [Słowo kluczowe [YesdragonNodie] — opis] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n위 효과가 발동한 경우, 턴 종료 시 사망함.\n사망 시, 퇴각 시 또는 턴 종료시 버프 소멸
   źródło: BattleKeywords.json :: dataList[id=YesdragonNodie].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit takes damage that brings their HP down to 0: this unit's HP does not drop below 1; recover from Stagger due to damage.\nIf the above effect activated, dies at Turn End.\nExpires upon death, Retreat, or Turn End
   PL: Po otrzymaniu w tej turze obrażeń, które sprowadziłyby HP do 0, HP do końca tury nie spada poniżej 1, a stan przełamania wywołany obrażeniami zostaje usunięty.\nJeśli powyższy efekt zadziałał, na koniec tury jednostka ginie.\nEfekt znika po śmierci, odwrocie lub na koniec tury
90. [Słowo kluczowe [YesdragonBurst] — nazwa] 칼날 가시
   źródło: BattleKeywords.json :: dataList[id=YesdragonBurst].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonBurst]`
   limit: do 40 znaków
   EN: Razor Thorn
   PL: Brzytwiasty Cierń
91. [Słowo kluczowe [WaitingXichun] — nazwa] 대[待]
   źródło: BattleKeywords.json :: dataList[id=WaitingXichun].name
   kontekst: identyfikator tagu w tekstach: `[WaitingXichun]`
   limit: do 40 znaków
   EN: Ready [待]
   PL: Gotowość
92. [Słowo kluczowe [WaitingXichun] — opis] - 최댓값: 3\n- 대기 해제 또는 복귀할 때까지 자신이 대기, 퇴각 상태였던 턴 수
   źródło: BattleKeywords.json :: dataList[id=WaitingXichun].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Number of turns this unit spent in Retreat or as a Backup unit
   PL: - Maks. wartość: 3\n- Liczba tur spędzonych w oczekiwaniu lub odwrocie do chwili zakończenia oczekiwania lub powrotu
93. [Słowo kluczowe [StartXichun] — nazwa] 시[始]
   źródło: BattleKeywords.json :: dataList[id=StartXichun].name
   kontekst: identyfikator tagu w tekstach: `[StartXichun]`
   limit: do 40 znaków
   EN: Launcher [始]
   PL: Początek
94. [Słowo kluczowe [StartXichun] — opis] - 최댓값: 6\n- 자신이 전투에 참여한 턴 수\n- 퇴각 시 제거됨\n- 턴 종료 시 1 증가
   źródło: BattleKeywords.json :: dataList[id=StartXichun].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 6\n- Number of turns this unit spent active in the Encounter\n- Expires upon Retreat\n- Gain 1 Stack at Turn End
   PL: - Maks. wartość: 6\n- Liczba tur udziału w walce\n- Znika po odwrocie\n- Na koniec tury rośnie o 1
95. [Słowo kluczowe [CheerUpXichun] — nazwa] 원[援]
   źródło: BattleKeywords.json :: dataList[id=CheerUpXichun].name
   kontekst: identyfikator tagu w tekstach: `[CheerUpXichun]`
   limit: do 40 znaków
   EN: Assist [援]
   PL: Wsparcie
96. [Słowo kluczowe [CheerUpXichun] — opis] - 최댓값: 1\n- 대상의 부정적인 효과가 5개 이상이면, 합 위력 +1, 피해량 +10%
   źródło: BattleKeywords.json :: dataList[id=CheerUpXichun].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- If target has 5+ types of negative effects, Clash Power +1, deal +10% damage
   PL: - Maks. wartość: 1\n- Jeśli cel ma co najmniej 5 negatywnych efektów: siła starcia +1, obrażenia +10%
97. [Słowo kluczowe [RetreatForCommon] — nazwa] 전장 퇴각
   źródło: BattleKeywords.json :: dataList[id=RetreatForCommon].name
   kontekst: identyfikator tagu w tekstach: `[RetreatForCommon]`
   limit: do 40 znaków
   EN: Battlefield Retreat
   PL: Odwrót z Pola Bitwy
98. [Słowo kluczowe [RetreatForCommon] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n- 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n- 전투 복귀 시 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: BattleKeywords.json :: dataList[id=RetreatForCommon].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)\n- W walkach łańcuchowych przy odwrocie przekazuje swoją liczbę slotów oczekującej jednostce, zostaje zastąpiona i przechodzi na koniec listy oczekujących (jeśli w następnej turze nie ma kto zastąpić, opuszcza walkę. Powroty w kolejności odwrotów)\n- Po powrocie do walki znikają wszystkie nałożone efekty poza niektórymi, a HP i Poczytalność zostają takie jak przy odwrocie (Poczytalność poniżej 0 wraca do 0)
99. [Słowo kluczowe [FireBulletPropellant] — nazwa] 작열 추진탄
   źródło: BattleKeywords.json :: dataList[id=FireBulletPropellant].name
   kontekst: identyfikator tagu w tekstach: `[FireBulletPropellant]`
   limit: do 40 znaków
   EN: Scorch Propellant Ammo
   PL: Żarzący Nabój Miotający
100. [Słowo kluczowe [FireBulletPropellant] — opis] - 특수 탄환\n- 최댓값 : 15\n- 특정 스킬 사용 시 소모
   źródło: BattleKeywords.json :: dataList[id=FireBulletPropellant].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Stack : 15\n- Consumed when using certain Skills
   PL: - Specjalna Amunicja\n- Maks. wartość: 15\n- Zużywana przy użyciu określonych umiejętności
101. [Słowo kluczowe [SingBulletSupport] — nazwa] (엄지 싱클 탄환 보급 받는 대상 이펙트)
   źródło: BattleKeywords.json :: dataList[id=SingBulletSupport].name
   kontekst: identyfikator tagu w tekstach: `[SingBulletSupport]`
   limit: do 40 znaków
   EN: (엄지 싱클 탄환 보급 받는 대상 이펙트)
   PL: (Efekt celu dostawy amunicji Sinclaira)
102. [Słowo kluczowe [BulletPropellantAlly] — nazwa] 호표탄
   źródło: BattleKeywords.json :: dataList[id=BulletPropellantAlly].name
   kontekst: identyfikator tagu w tekstach: `[BulletPropellantAlly]`
   limit: do 40 znaków
   EN: Tigermark Round
   PL: Nabój Tygrysiego Znaku
103. [Słowo kluczowe [BulletPropellantAlly] — opis] - 특수 탄환\n- 호표탄, 맹호표탄의 누적 소모 합이 8 이상이면, 패시브로 얻는 천퇴성[天退星]이 신(心) - 천퇴성[天退星]으로 변경\n- 최댓값 : 12
   źródło: BattleKeywords.json :: dataList[id=BulletPropellantAlly].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- At 8+ (cumulative sum of Tigermark Rounds and Savage Tigermark Rounds spent), gain Shin (心) - Tiantui Star [天退星] instead of Tiantui Star [天退星] from this unit's Passive\n- Max Capacity: 12
   PL: - Specjalna Amunicja\n- Gdy łączne zużycie nabojów Tygrysiego Znaku i Srogiego Tygrysiego Znaku wyniesie co najmniej 8, Gwiazda Odwrotu Niebios z pasywki zmienia się w Shin - Gwiazdę Odwrotu Niebios\n- Maks. wartość: 12
104. [Słowo kluczowe [BulletPropellantSpecialAlly] — nazwa] 맹호표탄
   źródło: BattleKeywords.json :: dataList[id=BulletPropellantSpecialAlly].name
   kontekst: identyfikator tagu w tekstach: `[BulletPropellantSpecialAlly]`
   limit: do 40 znaków
   EN: Savage Tigermark Round
   PL: Nabój Srogiego Tygrysiego Znaku
105. [Słowo kluczowe [BulletPropellantSpecialAlly] — opis] - 특수 탄환\n- 호표탄, 맹호표탄의 누적 소모 합이 8 이상이면, 패시브로 얻는 천퇴성[天退星]이 신(心) - 천퇴성[天退星]으로 변경\n- 호표탄의 효과가 적용됨\n- 최댓값 : 8
   źródło: BattleKeywords.json :: dataList[id=BulletPropellantSpecialAlly].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- At 8+ (cumulative sum of Tigermark Rounds and Savage Tigermark Rounds spent), gain Shin (心) - Tiantui Star [天退星] instead of Tiantui Star [天退星] from this unit's Passive\n- Activates the same way as Tigermark Round does\n- Max Capacity: 8
   PL: - Specjalna Amunicja\n- Gdy łączne zużycie nabojów Tygrysiego Znaku i Srogiego Tygrysiego Znaku wyniesie co najmniej 8, Gwiazda Odwrotu Niebios z pasywki zmienia się w Shin - Gwiazdę Odwrotu Niebios\n- Stosuje się efekt naboju Tygrysiego Znaku\n- Maks. wartość: 8
106. [Słowo kluczowe [IrritationAlly] — nazwa] 천퇴성[天退星]
   źródło: BattleKeywords.json :: dataList[id=IrritationAlly].name
   kontekst: identyfikator tagu w tekstach: `[IrritationAlly]`
   limit: do 40 znaków
   EN: Tiantui Star [天退星]
   PL: Gwiazda Odwrotu Niebios
107. [Słowo kluczowe [IrritationAlly] — opis] - 속도 최솟값, 최댓값 1 증가\n- 자신의 속도가 대상보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 2.5)% (최대 20%)\n- 적에게 스킬로 부여하는 진동 위력과 진동 횟수 부여값 +1\n- 소모한 호표탄, 맹호표탄 합이 8 이상이면, 턴 종료 시 다음 턴에 이 버프가 신(心) - 천퇴성[天退星]으로 변경\n- 최댓값 : 1
   źródło: BattleKeywords.json :: dataList[id=IrritationAlly].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 2.5)% damage (max 20%)\n- Inflict +1 more Tremor Potency and Tremor Count with this unit's Skills\n- If this unit has spent 8+ (sum of Tigermark Round and Savage Tigermark Round): at Turn End, convert this buff to Shin (心) - Tiantui Star [天退星] next turn\n- Max Stack: 1
   PL: - Min. i maks. szybkość +1\n- Jeśli własna szybkość jest wyższa niż celu o co najmniej 3, obrażenia +(różnica szybkości x 2,5)% (maks. 20%)\n- Moc i licznik Drżenia nakładane na wrogów umiejętnościami +1\n- Jeśli łączne zużycie nabojów Tygrysiego Znaku i Srogiego Tygrysiego Znaku wynosi co najmniej 8, na koniec tury ten efekt zmienia się na następną turę w Shin - Gwiazdę Odwrotu Niebios\n- Maks. wartość: 1
108. [Słowo kluczowe [HugeIrritationAlly] — nazwa] 신(心) - 천퇴성[天退星]
   źródło: BattleKeywords.json :: dataList[id=HugeIrritationAlly].name
   kontekst: identyfikator tagu w tekstach: `[HugeIrritationAlly]`
   limit: do 50 znaków
   EN: Shin (心) - Tiantui Star [天退星]
   PL: Shin - Gwiazda Odwrotu Niebios
109. [Słowo kluczowe [HugeIrritationAlly] — opis] - 속도 최솟값, 최댓값 3 증가\n- 자신의 속도가 대상보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- 적에게 스킬로 부여하는 진동 위력과 진동 횟수 부여값 +2\n- 최댓값 : 1
   źródło: BattleKeywords.json :: dataList[id=HugeIrritationAlly].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Inflict +2 more Tremor Potency and Tremor Count with this unit's Skills\n- Max Stack: 1
   PL: - Min. i maks. szybkość +3\n- Jeśli własna szybkość jest wyższa niż celu o co najmniej 3, obrażenia +(różnica szybkości x 5)% (maks. 40%)\n- Moc i licznik Drżenia nakładane na wrogów umiejętnościami +2\n- Maks. wartość: 1
110. [Słowo kluczowe [BeastEyesAlly] — nazwa] 오버히트
   źródło: BattleKeywords.json :: dataList[id=BeastEyesAlly].name
   kontekst: identyfikator tagu w tekstach: `[BeastEyesAlly]`
   limit: do 40 znaków
   EN: Overheat
   PL: Przegrzanie
111. [Słowo kluczowe [BeastEyesAlly] — opis] - 맹호표탄을 얻으면, 이 효과가 사라짐\n- 속도 최솟값, 최댓값 2 증가\n- 기본 공격 스킬의 합 위력이 (호표탄, 맹호표탄의 누적 소모 합/2)만큼 감소(최대 10)하는 대신 다음 효과 얻음 (전부 획득)\n· 8 ~ : 턴 시작 시 잃은 체력 10%당 보호 1 얻음 (최대 5)\n· 14 ~ : 합 패배 시, 기본 공격 스킬의 파괴 불가 코인 피해량 +(75 + 잃은 체력 비율)% (최대 150%)\n· 20 ~ : 자신보다 남은 체력 비율이 더 높은 대상에게 입히는 피해량이 (체력 비율 차이)%만큼 증가 (최대 50%, E.G.O 스킬 제외)
   źródło: BattleKeywords.json :: dataList[id=BeastEyesAlly].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Loses this effect when this unit gains Savage Tigermark Round\n- Min & Max Speed +2\n- Base Attack Skills Lose (cumulative number of Tigermark & Savage Tigermark Rounds spent / 2) Clash Power (max 10); however, gain the following effects(cumulative):\n· 8+ Rounds spent: Gain 1 Protection for every 10% missing HP on self at Turn Start (max 5)\n· 14+ Rounds spent: On Clash Lose, Unbreakable Coins of this unit's Base Attack Skills deal +(75 + missing HP percentage on self)% damage (max 150%)\n· 20+ Rounds Spent: Deal +(HP percentage difference)% damage against targets with higher remaining HP percentage than this unit (max 50%; except E.G.O Skills)
   PL: - Po zyskaniu nabojów Srogiego Tygrysiego Znaku ten efekt znika\n- Min. i maks. szybkość +2\n- Siła starcia podstawowych umiejętności ataku maleje o (łączne zużycie nabojów Tygrysiego Znaku i Srogiego Tygrysiego Znaku/2) (maks. 10), w zamian zyskuje poniższe efekty (wszystkie spełnione)\n· 8 ~ : na początku tury zyskuje Ochronę 1 za każde 10% utraconego HP (maks. 5)\n· 14 ~ : przy przegranym starciu obrażenia Niezniszczalnych Monet podstawowych umiejętności ataku +(75 + procent utraconego HP)% (maks. 150%)\n· 20 ~ : obrażenia zadawane celom z wyższym procentem pozostałego HP rosną o (różnica procentów HP)% (maks. 50%, z wyjątkiem umiejętności E.G.O)
112. [Słowo kluczowe [RoseThorn] — nazwa] 탐식극(貪食棘)
   źródło: BattleKeywords.json :: dataList[id=RoseThorn].name
   kontekst: identyfikator tagu w tekstach: `[RoseThorn]`
   limit: do 40 znaków
   EN: Gluttonous Thorn (貪食棘)
   PL: Żarłoczny Cierń
113. [Słowo kluczowe [RoseThorn] — opis] 최댓값: 9\n\n턴 종료 시, 색욕 공명 수만큼 출혈 횟수를 증가 시키고, 탐식극(貪食棘) 1 감소. (최대 출혈 횟수 증가 값 5)\n\n이 효과를 지닌 채로 출혈 위력을 99 이상으로 부여 되었을 때 초과된 출혈 위력 수치만큼 혈찬을 획득하고, 다음 턴에 획득한 혈찬 수치만큼 방어 레벨 감소를 얻음 (최대 방어 레벨 감소 획득 값 5)
   źródło: BattleKeywords.json :: dataList[id=RoseThorn].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 9\n\nTurn End: gain Bleed Count equal to Lust Reson., then lose 1 Gluttonous Thorn (貪食棘). (max Bleed Count gain: 5)\n\nWhile this unit has this effect, if it gains Bleed Potency beyond 99, increase Bloodfeast equal to the excess Bleed Potency; then, gain Defense Level Down next turn equal to Bloodfeast increased (max Defense Level Down gain: 5)
   PL: Maks. wartość: 9\n\nNa koniec tury licznik Krwawienia rośnie o rezonans Żądzy, a Żarłoczny cierń maleje o 1. (maks. wzrost licznika Krwawienia: 5)\n\nGdy przy tym efekcie zostanie nałożona moc Krwawienia ponad 99, zyskuje Krwawą Ucztę równą nadwyżce, a na następną turę Spadek Poziomu Obrony równy zyskanej Krwawej Uczcie (maks. 5)
114. [Słowo kluczowe [ChoSuperCharge] — nazwa] 초아광축전
   źródło: BattleKeywords.json :: dataList[id=ChoSuperCharge].name
   kontekst: identyfikator tagu w tekstach: `[ChoSuperCharge]`
   limit: do 40 znaków
   EN: Near-light Superbattery
   PL: Superbateria Przyświetlna
115. [Słowo kluczowe [ChoSuperCharge] — opis] - 최대값 : 100\n- 자신이 충전 횟수를 소모할 때, 소모값만큼 이 버프 수치 증가\n- 충전 횟수 최대치 +10\n- 아군이 충전 위력이나 횟수를 얻을 때, 자신의 충전 횟수 1 증가\n- 자신의 스킬로 충전 횟수를 소모할 때, 소모량만큼 추가 1회 소모 (횟수가 부족하면, 부족한 만큼 최대로 소모)\n- 수치 10 당 자신의 스킬 피해량 +10%\n- 수치 20 당, 자신의 공격에 한해 적의 모든 내성 +0.1 . (최대 +0.5. 흐트러짐 상태 제외)\n- 이 버프를 보유한 인격 사망 시, 현재 출전 인원 중 편성 순서가 다음으로 빠른 아군에게 이 버프가 계승되며, 버프 수치가 유지됨\n- 이 버프의 효과는 특수 충전에도 적용됨
   źródło: BattleKeywords.json :: dataList[id=ChoSuperCharge].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- When consuming Charge Count, add the amount consumed to this buff's Stack\n- Max Charge Count Cap +10\n- Gain 1 Charge Count when allies gain Charge Potency or Count\n- When this unit consumes Charge Count with its Skills, consume the same amount of Charge Count 1 more time (when there isn't enough Charge Count, consume as much as available)\n- Deal +10% damage for every 10 Stack\n- Enemies gain +0.1 Resistance against this unit's attacks for every 20 Stack (max +0.5 Resist; does not activate against Staggered enemies)\n- When the Identity with this effect dies, the buff transfers to the ally who is second earliest to this unit in the Deployment order. The Stack carries over as well.\n- This effect works on 'Unique Charge' as well.
   PL: - Maks. wartość: 100\n- Gdy zużywa licznik Ładunku, wartość tego efektu rośnie o zużytą ilość\n- Maks. licznik Ładunku +10\n- Gdy sojusznik zyskuje moc lub licznik Ładunku, własny licznik Ładunku rośnie o 1\n- Gdy własna umiejętność zużywa licznik Ładunku, zużywa dodatkowo 1 raz tyle samo (przy zbyt niskim liczniku tyle, ile się da)\n- Za każde 10 punktów wartości obrażenia własnych umiejętności +10%\n- Za każde 20 punktów wartości wszystkie odporności wroga +0,1 wobec własnych ataków. (maks. +0,5. Nie dotyczy stanu przełamania)\n- Gdy Tożsamość z tym efektem zginie, przejmuje go sojusznik z wystawionego składu o następnym miejscu w kolejności, z zachowaniem wartości\n- Efekty tego statusu dotyczą także specjalnego Ładunku
116. [Słowo kluczowe [ShareCharge] — nazwa] 자가 공진 회로
   źródło: BattleKeywords.json :: dataList[id=ShareCharge].name
   kontekst: identyfikator tagu w tekstach: `[ShareCharge]`
   limit: do 40 znaków
   EN: Self Resonance Circuitry
   PL: Układ Samorezonansu
117. [Słowo kluczowe [ShareCharge] — opis] 현재 모든 아군이 보유한 충전 횟수의 총합\n\n스킬 적중 시 피해량 +(현재 아군 충전 횟수 총합 / 3)%\n아군 충전 횟수 누적 소모량 100 당, 모든 아군이 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=ShareCharge].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Total sum of Charge Count currently owned by all allies\n\nOn Hit with a Skill: deal +(sum of charge count on all allies / 3)% damage\nAll allies gain 1 Offense Level Up for every 100 cumulative Charge Count consumed by allies
   PL: Suma liczników Ładunku posiadanych obecnie przez wszystkich sojuszników\n\nPrzy trafieniu umiejętnością obrażenia +(obecna suma liczników Ładunku sojuszników / 3)%\nZa każde 100 łącznie zużytych liczników Ładunku sojuszników wszyscy sojusznicy zyskują Wzrost Poziomu Ataku 1
118. [Słowo kluczowe [WaveSinking] — nazwa] 역류
   źródło: BattleKeywords.json :: dataList[id=WaveSinking].name
   kontekst: identyfikator tagu w tekstach: `[WaveSinking]`
   limit: do 40 znaków
   EN: Reflux
   PL: Cofka
119. [Słowo kluczowe [WaveSinking] — opis] - 최대값 : 3\n피격 시, 수치만큼 침잠 위력 얻음\n\n턴 종료시 자신의 정신력이 -30 이하면 아래 효과 적용 (정신력이 없는 적은 침잠 위력 60 이상 보유시 발동)\n- 자신의 (침잠 위력 x 수치)만큼 우울 피해를 받음\n- 자신을 제외한 정신력이 가장 낮은 대상 둘 (환상체의 경우, 부위)에게 역류 1 부여하고, 각 대상의 (침잠 위력 x 수치) 만큼 우울 피해\n- 역류를 보유한 상태로 사망 시, 역류 수치가 가장 높은 아군에게 자신의 역류 수치만큼 역류 부여
   źródło: BattleKeywords.json :: dataList[id=WaveSinking].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\nWhen hit, gain Sinking Potency equal to Stack\n\nTurn End: if this unit has -30 or less SP, activate the following effects (for Non-SP Units, activates at 60+ Sinking Potency)\n- Take (Sinking Potency on self x Stack) Gloom damage\n- Inflict 1 Reflux against 2 other targets with the least SP (for Abnormalities, Parts); then, deal (Sinking Potency x Stack) Gloom damage to both targets, respectively\nIf the unit with Reflux dies, transfer its Reflux Stack to its ally with the highest Reflux Stack
   PL: - Maks. wartość: 3\nPo przyjęciu ciosu zyskuje moc Zatonięcia równą wartości\n\nJeśli na koniec tury Poczytalność na sobie wynosi -30 lub mniej, działa poniższy efekt (u wrogów bez Poczytalności przy mocy Zatonięcia co najmniej 60)\n- Otrzymuje obrażenia od Przygnębienia równe (własna moc Zatonięcia x wartość)\n- Nakłada Cofkę 1 na dwa cele poza sobą z najniższą Poczytalnością (u Anomalii: części) i zadaje każdemu obrażenia od Przygnębienia równe (jego moc Zatonięcia x wartość)\n- Po śmierci z Cofką nakłada Cofkę w wartości równej własnej na sojusznika z najwyższą wartością Cofki
120. [Słowo kluczowe [FellBulletPersonality] — nazwa] 흉탄
   źródło: BattleKeywords.json :: dataList[id=FellBulletPersonality].name
   kontekst: identyfikator tagu w tekstach: `[FellBulletPersonality]`
   limit: do 40 znaków
   EN: Fell Bullet
   PL: Złowieszcza Kula
121. [Słowo kluczowe [FellBulletPersonality] — opis] 최댓값: 1\n찢어진 추억당 크리티컬 피해량 +3% (최대 18%)\n적중 시 출혈 1 부여 (턴 당 최대 3)\n대상 처치 시 호흡 3 얻음, 자신의 호흡 횟수 2 증가 (턴 당 최대 2회)\n턴 종료 시 제거됨
   źródło: BattleKeywords.json :: dataList[id=FellBulletPersonality].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 1\n+3% damage on Critical Hit for every Torn Memory (max 18%)\nOn Hit, inflict 1 Bleed (3 per turn)\nOn Kill, gain 3 Poise and +2 Poise Count (2 times per turn)\nExpires at Turn End
   PL: Maks. wartość: 1\nNa każde Rozdarte wspomnienie obrażenia krytyczne +3% (maks. 18%)\nPrzy trafieniu nakłada Krwawienie 1 (maks. 3 na turę)\nPo zabiciu celu zyskuje Oddech 3, licznik Oddechu +2 (maks. 2 razy na turę)\nZnika na koniec tury
122. [Słowo kluczowe [FellBulletPersonality] — podsumowanie] 크리티컬 피해량 증가, 추가 출혈 부여
   źródło: BattleKeywords.json :: dataList[id=FellBulletPersonality].summary
   limit: do 120 znaków
   EN: Deal more Crit damage, inflict more Bleed
   PL: Wzrost obrażeń krytycznych, dodatkowe Krwawienie
123. [Słowo kluczowe [HeishouDeathCount] — nazwa] 사중구활[死中求活]
   źródło: BattleKeywords.json :: dataList[id=HeishouDeathCount].name
   kontekst: identyfikator tagu w tekstach: `[HeishouDeathCount]`
   limit: do 40 znaków
   EN: Life from Death [死中求活]
   PL: Życie Pośród Śmierci
124. [Słowo kluczowe [HeishouDeathCount] — opis] - 최댓값 : 5\n- 턴 시작시 아래 효과 적용\n· 수치 1 당 공격 레벨 증가 1 얻음 (최대 5)\n· 수치 2 당 피해량 증가 1 얻음 (최대 2)\n· 수치 3 이상이면 공격 위력 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=HeishouDeathCount].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: activate the following\n· Gain 1 Offense Level Up for every 1 Stack (max 5)\n· Gain 1 Damage Up for every 2 Stack (max 2)\n· Gain 1 Attack Power Up at 3+ Stack
   PL: - Maks. wartość: 5\n- Na początku tury działają poniższe efekty\n· na 1 wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 5)\n· na 2 wartości zyskuje Wzrost Obrażeń 1 (maks. 2)\n· przy wartości co najmniej 3 zyskuje Wzrost Mocy Ataku 1
125. [Słowo kluczowe [HeishouCombo] — nazwa] 존명
   źródło: BattleKeywords.json :: dataList[id=HeishouCombo].name
   kontekst: identyfikator tagu w tekstach: `[HeishouCombo]`
   limit: do 40 znaków
   EN: Exalted Command
   PL: Wedle Rozkazu
126. [Słowo kluczowe [HeishouCombo] — opis] - 이 효과를 부여한 대상의 스킬 종료시, 부여 대상이 공격한 적을 기본 스킬 3으로 일방 공격함 (강화 스킬로 발동되지 않음)\n- 부여 대상이 이 효과로 공격 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음\n- 3스킬을 사용할 수 있는 아군이 없으면, 발동되지 않음
   źródło: BattleKeywords.json :: dataList[id=HeishouCombo].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with its Base Skill 3 against the same enemy unit A attacked with its Skill. Activates at unit A's Attack End. (Does not activate as Empowered Skills)\n- The Skill used as an Assist Attack does not affect Unit B's upcoming Skills list.\n- Does not activate if affected ally's Skill 3 is not unlocked.
   PL: - Na koniec umiejętności celu, któremu nadano ten efekt, atakuje jednostronnie wroga zaatakowanego przez ten cel podstawową umiejętnością 3 (nie aktywuje się jako umiejętność wzmocniona)\n- Atak z tego efektu nie wpływa na listę umiejętności do użycia danej postaci\n- Jeśli żaden sojusznik nie może użyć umiejętności 3, efekt się nie aktywuje
127. [Słowo kluczowe [HeishouComboCount] — nazwa] 몰아침
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCount].name
   kontekst: identyfikator tagu w tekstach: `[HeishouComboCount]`
   limit: do 40 znaków
   EN: Unrelenting Storm
   PL: Nawałnica
128. [Słowo kluczowe [HeishouComboCount] — opis] - 홍원 군주 홍루 인격과 연계를 진행한 횟수\n- 최댓값 : 2\n- 턴 시작시 수치 1 당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCount].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Number of times this unit activated combo with The Lord of Hongyuan Hong Lu Identity\n- Max Stack: 2\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Up for every Stack
   PL: - Liczba połączonych akcji z Tożsamością Władcy Hongyuan Hong Lu\n- Maks. wartość: 2\n- Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1
129. [Słowo kluczowe [HeishouAttack] — nazwa] 뜻에 따라, 베겠습니다.
   źródło: BattleKeywords.json :: dataList[id=HeishouAttack].name
   kontekst: identyfikator tagu w tekstach: `[HeishouAttack]`
   limit: do 40 znaków
   EN: Your Will Guides My Blade.
   PL: Zetnę, zgodnie z twą wolą.
130. [Słowo kluczowe [HeishouAttack] — opis] - 이 효과를 부여한 대상의 공격 스킬 종료 시, 부여 대상이 공격한 적을 스킬 1로 일방 공격 함.\n- 부여 대상이 이 효과로 공격 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음.
   źródło: BattleKeywords.json :: dataList[id=HeishouAttack].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with its Skill 1 against the same enemy unit A attacked with its Skill. Activates at unit A's Skill Attack End.\n- The Skill used as an Assist Attack does not affect Unit B's upcoming Skills list.
   PL: - Na koniec umiejętności ataku celu, któremu nadano ten efekt, atakuje jednostronnie wroga zaatakowanego przez ten cel umiejętnością 1.\n- Atak z tego efektu nie wpływa na listę umiejętności do użycia danej postaci.
131. [Słowo kluczowe [HeishouSupportProtect] — nazwa] 호위
   źródło: BattleKeywords.json :: dataList[id=HeishouSupportProtect].name
   kontekst: identyfikator tagu w tekstach: `[HeishouSupportProtect]`
   limit: do 40 znaków
   EN: Lordsguard
   PL: Straż
132. [Słowo kluczowe [HeishouSupportProtect] — opis] - 특수 원호 방어\n- 최댓값 : 1\n- 홍원 군주 홍루가 적에게 일방공격 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고, 홍원 군주 홍루 인격의 '호위' 스킬을 복사하여 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=HeishouSupportProtect].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Assist Defense\n- Max Stack: 1\n- When The Lord of Hongyuan Hong Lu is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then, copy and use The Lord of Hongyuan Hong Lu's 'Lordsguard' Skill\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n- Expires at Turn End
   PL: - Specjalne Osłanianie\n- Maks. wartość: 1\n- Gdy Władca Hongyuan Hong Lu przyjmuje od wroga atak jednostronny, zużywa 1 wartość, zmienia cel ataku wroga na siebie, kopiuje umiejętność ‘Straż’ Tożsamości Władcy Hongyuan Hong Lu i jej używa\n- Jeśli kilku sojuszników ma Osłanianie, najpierw korzysta z niego ten z najwyższą wartością\n- Ten efekt liczy się jako Osłanianie i jest wliczany do jego wartości\n- Znika na koniec tury
133. [Słowo kluczowe [HeishouSynergy] — nazwa] 모든 흑수의 주인
   źródło: BattleKeywords.json :: dataList[id=HeishouSynergy].name
   kontekst: identyfikator tagu w tekstach: `[HeishouSynergy]`
   limit: do 40 znaków
   EN: Leash-holder of All Heishou
   PL: Pan Wszystkich Heishou
134. [Słowo kluczowe [HeishouSynergy] — opis] - 최댓값 : 11\n- 수치 당, 매 턴 시작시 아래 효과 얻음\n· 1 당 속도 최댓값 1 증가 (최대 5), 자신의 스킬 피해량 +1%\n· 2 당 속도 최솟값 1 증가 (최대 2), 방어 레벨 증가 1 얻음 (최대 5)\n· 3 당 공격 레벨 증가 1 얻음 (최대 3)\n· 5 이상이면, 피해량 증가 1 얻고, 모든 흑수 인격에게 공격 레벨 증가 1 부여
   źródło: BattleKeywords.json :: dataList[id=HeishouSynergy].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 11\n- Gain the following effects based on Stack:\n· For every 1 Stack, gain 1 Max Speed (max 5) and deal +1% damage with Skills\n· For every 2 Stack, gain 1 Min Speed (max 2) and 1 Defense Level Up (max 5)\n· For every 3 Stack, gain 1 Offense Level Up (max 3)\n· At 5+ Stack, gain 1 Damage Up and apply 1 Offense Level Up to all Heishou Pack Identities
   PL: - Maks. wartość: 11\n- Na początku każdej tury za wartość zyskuje poniższe efekty\n· za każdy 1: maks. szybkość +1 (maks. 5), obrażenia własnych umiejętności +1%\n· za każde 2: min. szybkość +1 (maks. 2), zyskuje Wzrost Poziomu Obrony 1 (maks. 5)\n· za każde 3: zyskuje Wzrost Poziomu Ataku 1 (maks. 3)\n· przy co najmniej 5 zyskuje Wzrost Obrażeń 1 i nakłada Wzrost Poziomu Ataku 1 na wszystkie Tożsamości Heishou
135. [Słowo kluczowe [HeishouComboCountHonglu] — nazwa] 흑수환염[黑獣丸染]
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCountHonglu].name
   kontekst: identyfikator tagu w tekstach: `[HeishouComboCountHonglu]`
   limit: do 50 znaków
   EN: Heishou Bolus Contamination [黑獣丸染]
   PL: Skażenie Pigułkami Heishou
136. [Słowo kluczowe [HeishouComboCountHonglu] — opis] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화됨\n- 강화 효과는 중첩됨\n\n· 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%\n· 흑수 - 묘 료슈 : 자신의 속도가 대상보다 빠르면, 피해량 +5%\n· 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)\n· 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)\n· 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCountHonglu].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with\n- The Heishou Bolus Contamination effects can stack with each other\n\n· Heishou - Mao Adept Faust: take -5% damage from Skills\n· Heishou - Mao Ryōshū: if this unit's Speed is faster than the target's, deal +5% damage\n· Heishou - Mao Outis: inflict +1 Rupture Count On Hit with Unopposed Attacks (once per turn)\n· Heishou - Si Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)\n· Heishou - Si Gregor: Gain +1 Poise Count when dealing Rupture damage (once per turn)
   PL: - Maks. wartość: 11\n- Władca Hongyuan Hong Lu wzmacnia się zależnie od Heishou, z którymi przeprowadzono połączoną akcję\n- Wzmocnienia się kumulują\n\n· Przodownik Gałęzi Mao Heishou - Faust: obrażenia otrzymywane od umiejętności -5%\n· Heishou z Gałęzi Mao - Ryōshū: jeśli własna szybkość jest wyższa niż celu, obrażenia +5%\n· Heishou z Gałęzi Mao - Outis: przy trafieniu atakiem jednostronnym licznik Rozerwania rośnie o 1 (1 raz na turę)\n· Heishou z Gałęzi Si - Rodion: przy trafieniu krytycznym nakłada Rozerwanie 1 (maks. 3 razy na turę)\n· Heishou z Gałęzi Si - Gregor: po zadaniu obrażeń od Rozerwania zyskuje licznik Oddechu 1 (1 raz na turę)
137. [Słowo kluczowe [DarkHongluQiuAndHonglu] — nazwa] 패도를 걷는 자
   źródło: BattleKeywords.json :: dataList[id=DarkHongluQiuAndHonglu].name
   kontekst: identyfikator tagu w tekstach: `[DarkHongluQiuAndHonglu]`
   limit: do 50 znaków
   EN: One Who Walks The Way of the Hegemon
   PL: Kroczący Drogą Hegemona
138. [Słowo kluczowe [DarkHongluQiuAndHonglu] — opis] - 홍루의 모든 스킬의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 다음 턴에 자신이 공격 위력 증가 2, 남은 아군이 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: BattleKeywords.json :: dataList[id=DarkHongluQiuAndHonglu].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Skills gain +1 Final Power\n- On Clash Win, 1 ally(including this unit) with the least SP heals 5 SP\n- When an ally dies, next turn, this unit gains 2 Attack Power Up and remaining allies gain 1 Attack Power Up (once per turn)
   PL: - Moc końcowa wszystkich umiejętności Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury zyskuje na następną turę Wzrost Mocy Ataku 2, a pozostali sojusznicy Wzrost Mocy Ataku 1 (1 raz na turę)
139. [Słowo kluczowe [DarkHongluTeaching] — nazwa] 관철
   źródło: BattleKeywords.json :: dataList[id=DarkHongluTeaching].name
   kontekst: identyfikator tagu w tekstach: `[DarkHongluTeaching]`
   limit: do 40 znaków
   EN: Uncompromising Imposition
   PL: Nieugięta Wola
140. [Słowo kluczowe [DarkHongluTeaching] — opis] 최댓값: 3\n-  턴 종료시, 정신력 5 회복\n- 전투 중 체력이 0이 될 때 체력을 최대 체력만큼 회복함 (수치만큼 발동)\n- 이 버프로 체력을 회복했을 시, 다음 턴에 위력 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=DarkHongluTeaching].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\n- Turn End: heal 5 SP\n- When HP drops to 0 during the Encounter, heal up to max HP (activates as many times as this unit has Stacks)\n- When healed by this effect, gain 1 Power Up next turn
   PL: Maks. wartość: 3\n- Na koniec tury odzyskuje 5 pkt Poczytalności\n- Gdy w walce HP spadnie do 0, odzyskuje HP równe maks. HP (aktywuje się tyle razy, ile wynosi wartość)\n- Po odzyskaniu HP dzięki temu efektowi zyskuje na następną turę Wzrost Mocy 1
141. [Słowo kluczowe [DarkHongluParryGahwan] — nazwa] 가증스럽군요, 형님.
   źródło: BattleKeywords.json :: dataList[id=DarkHongluParryGahwan].name
   kontekst: identyfikator tagu w tekstach: `[DarkHongluParryGahwan]`
   limit: do 50 znaków
   EN: You're Ridiculous, Big Brother.
   PL: Jesteś odrażający, bracie.
142. [Słowo kluczowe [DarkHongluParryGahwan] — opis] 가환과 합을 진행할 때, 합 위력 +2
   źródło: BattleKeywords.json :: dataList[id=DarkHongluParryGahwan].desc
   limit: do 120 znaków
   EN: In Clashes against Jia Huan, Clash Power +2
   PL: W starciu z Jia Huanem siła starcia +2
143. [Słowo kluczowe [DarkHonglu_EGOResourceup] — nazwa] 수없이 많은 자들의 피를 흘리게 될지라도…
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_EGOResourceup].name
   kontekst: identyfikator tagu w tekstach: `[DarkHonglu_EGOResourceup]`
   limit: do 50 znaków
   EN: No Matter How Many Must Bleed...
   PL: Choćby miała się przelać krew niezliczonych…
144. [Słowo kluczowe [DarkHonglu_EGOResourceup] — opis] [홍루 특수 효과]\n- 이번 전투에서 자신의 스킬 공격 종료 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 1회)\n- 피해를 받았을 때, 다음 턴에 참격 피해량 증가 2를 얻음(턴당 1회)
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_EGOResourceup].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Hong Lu Exclusive Effect]\n- For this Encounter: after using a Skill Attack, gain 2 additional E.G.O resources of the Skill's Affinity (once per turn)\n- When this unit takes damage, it gains 2 Slash DMG Up next turn (once per turn)
   PL: [Efekt specjalny Hong Lu]\n- W tej walce po ataku własną umiejętnością zyskuje dodatkowo 2 zasoby E.G.O jej typu (1 raz na turę)\n- Po otrzymaniu obrażeń zyskuje na następną turę Wzrost Obrażeń od Cięcia 2 (1 raz na turę)
145. [Słowo kluczowe [DarkHonglu_Xi] — nazwa] 기쁨
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Xi].name
   kontekst: identyfikator tagu w tekstach: `[DarkHonglu_Xi]`
   limit: do 40 znaków
   EN: Happiness
   PL: Radość
146. [Słowo kluczowe [DarkHonglu_Xi] — opis] - 홍루의 합 위력 +1\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Xi].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Clash Power +1\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Siła starcia Hong Lu +1\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- W tej fazie 1 raz nie wpada w stan Baoyu. W starciu z umiejętnością wprawiającą w stan Baoyu siła starcia +5; po wygraniu z nią starcia nie wpada w stan Baoyu, wychodzi z przełamania, Poczytalność Jia Mu -10, nakłada na Jia Mu Podatność 2\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
147. [Słowo kluczowe [DarkHonglu_Le] — nazwa] 기쁨, 즐거움
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Le].name
   kontekst: identyfikator tagu w tekstach: `[DarkHonglu_Le]`
   limit: do 40 znaków
   EN: Happiness, Joy
   PL: Radość, Uciecha
148. [Słowo kluczowe [DarkHonglu_Le] — opis] - 홍루의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Le].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
149. [Słowo kluczowe [DarkHonglu_Ai] — nazwa] 기쁨, 즐거움, 슬픔
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Ai].name
   kontekst: identyfikator tagu w tekstach: `[DarkHonglu_Ai]`
   limit: do 40 znaków
   EN: Happiness, Joy, Sorrow
   PL: Radość, Uciecha, Żal
150. [Słowo kluczowe [DarkHonglu_Ai] — opis] - 홍루의 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Ai].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +3\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
151. [Słowo kluczowe [DarkHonglu_Nu] — nazwa] 기쁨, 즐거움, 슬픔, 분노
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Nu].name
   kontekst: identyfikator tagu w tekstach: `[DarkHonglu_Nu]`
   limit: do 50 znaków
   EN: Happiness, Joy, Sorrow, Wrath
   PL: Radość, Uciecha, Żal, Gniew
152. [Słowo kluczowe [DarkHonglu_Nu] — opis] - 홍루의 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords.json :: dataList[id=DarkHonglu_Nu].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +5\n- Na początku każdej tury wszyscy sojusznicy (wliczając siebie) odzyskują 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- Obrażenia rosną o 30% procentu HP utraconego łącznie w tej walce (maks. 100%)\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
153. [Słowo kluczowe [ChickenStance] — nazwa] 혈염 [血炎]
   źródło: BattleKeywords.json :: dataList[id=ChickenStance].name
   kontekst: identyfikator tagu w tekstach: `[ChickenStance]`
   limit: do 40 znaków
   EN: Bloodflame [血炎]
   PL: Krwawy Płomień
154. [Słowo kluczowe [ChickenStance] — opis] - 최댓값: 3\n- 자신의 기본 스킬로 적에게 부여하는 화상, 파열 위력 +1\n- 이 버프를 보유한 상태로 적을 흐트러뜨리거나 처치하면, 정신력 3 회복 (턴 당 3회)\n· 위 효과가 발동했을 때 자신의 정신력이 최대치면, 다음 턴에 공격 레벨 증가 1, 신속 1 얻음\n- 턴 종료시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=ChickenStance].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- This unit inflicts +1 more Burn and Rupture Potency with its Base Skills\n- While this unit has this effect, heal 3 SP upon Staggering or killing an enemy (3 times per turn)\n· If this unit's SP is at max when the above effect activates, gain 1 Offense Level Up and 1 Haste next turn\n- Lose 1 Stack at Turn End
   PL: - Maks. wartość: 3\n- Moc Oparzenia i Rozerwania nakładanych na wrogów własnymi podstawowymi umiejętnościami +1\n- Gdy mając ten efekt przełamie lub zabije wroga, odzyskuje 3 pkt Poczytalności (maks. 3 razy na turę)\n· Jeśli przy zadziałaniu powyższego efektu Poczytalność jest maksymalna, zyskuje na następną turę Wzrost Poziomu Ataku 1 i Przyspieszenie 1\n- Na koniec tury wartość maleje o 1
155. [Słowo kluczowe [ChickenStance] — podsumowanie] 부여하는 화상, 파열 +1
   źródło: BattleKeywords.json :: dataList[id=ChickenStance].summary
   limit: do 120 znaków
   EN: Inflict +1 more Burn or Rupture
   PL: Nakładane Oparzenie i Rozerwanie +1
156. [Słowo kluczowe [LegStrengthHorseYisang] — nazwa] 각력【오】
   źródło: BattleKeywords.json :: dataList[id=LegStrengthHorseYisang].name
   kontekst: identyfikator tagu w tekstach: `[LegStrengthHorseYisang]`
   limit: do 40 znaków
   EN: Strider【Wu】
   PL: Siła Nóg [Wu]
157. [Słowo kluczowe [LegStrengthHorseYisang] — opis] - 최댓값: 3\n- 턴 종료 시 다음 턴에 신속 2, 도발치를 (수치 x 2)만큼 얻음\n- 공격 시작 전 진동 위력을 수치만큼 메인 타겟에게 부여 (턴 당 최대 6)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=LegStrengthHorseYisang].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: gain 2 Haste and (Stack x 2) Aggro next turn\n- Before Attack: inflict (Stack) Tremor Potency against the main target (max 6 per turn)\n- Lose 1 Stack at Turn End
   PL: - Maks. wartość: 3\n- Na koniec tury zyskuje na następną turę Przyspieszenie 2 i Prowokację równą (wartość x 2)\n- Przed atakiem nakłada na główny cel moc Drżenia równą wartości (maks. 6 na turę)\n- Na koniec tury maleje o 1
158. [Słowo kluczowe [ConcussionYisang] — nazwa] 뇌진탕
   źródło: BattleKeywords.json :: dataList[id=ConcussionYisang].name
   kontekst: identyfikator tagu w tekstach: `[ConcussionYisang]`
   limit: do 40 znaków
   EN: Concussion
   PL: Wstrząs Mózgu
159. [Słowo kluczowe [ConcussionYisang] — opis] - 최댓값: 2\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.2배로 받음. (소수점 버림)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=ConcussionYisang].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.2 (rounded down)\n- Lose 1 Stack at Turn End
   PL: - Maks. wartość: 2\n- Dopóki działa ten efekt, obrażenia od Rozerwania i obrażenia przełamania od Wybuchu Drżenia są mnożone x 1,2. (z zaokrągleniem w dół)\n- Na koniec tury maleje o 1
160. [Słowo kluczowe [BreakthroughHorse] — nazwa] 적진 주파
   źródło: BattleKeywords.json :: dataList[id=BreakthroughHorse].name
   kontekst: identyfikator tagu w tekstach: `[BreakthroughHorse]`
   limit: do 40 znaków
   EN: Linebreaker
   PL: Przełamujący Szyki
161. [Słowo kluczowe [BreakthroughHorse] — opis] - 최댓값: 5\n- 턴 시작 시 해당 턴 동안 보호막 (수치 x 10)을 얻음\n- 최댓값일 시, 자신의 최종 위력이 2 증가함\n- 피격 시 한 스킬로 100 이상의 피해를 입었다면 해당 스킬 종료 시 보호 1 획득 (턴 당 2회, 보호막 피해 포함, 키워드로 인한 피해는 판정하지 않음)
   źródło: BattleKeywords.json :: dataList[id=BreakthroughHorse].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: gain (Stack x 10) Shield for the turn\n- At max Stack, gain 2 Final Power\n- When hit: if this unit took 100+ damage from a single Skill, gain 1 Protection after that Skill ends (2 times per turn; includes damage against Shield HP; does not count damage from Keywords)
   PL: - Maks. wartość: 5\n- Na początku tury zyskuje na tę turę Tarczę równą (wartość x 10)\n- Przy maks. wartości moc końcowa +2\n- Jeśli po przyjęciu ciosu jedna umiejętność zadała co najmniej 100 obrażeń, po jej zakończeniu zyskuje Ochronę 1 (maks. 2 razy na turę; obrażenia w Tarczę się liczą, obrażenia od słów kluczowych nie)
162. [Słowo kluczowe [BattlefieldHorse] — nazwa] 호령
   źródło: BattleKeywords.json :: dataList[id=BattlefieldHorse].name
   kontekst: identyfikator tagu w tekstach: `[BattlefieldHorse]`
   limit: do 40 znaków
   EN: Commanding Cry
   PL: Okrzyk Rozkazu
163. [Słowo kluczowe [BattlefieldHorse] — opis] - 합 위력 1 증가, 방어 레벨 2 증가\n- 턴 종료 시 제거
   źródło: BattleKeywords.json :: dataList[id=BattlefieldHorse].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 Clash Power and 2 Defense Level\n- Expires at Turn End
   PL: - Siła starcia +1, poziom obrony +2\n- Znika na koniec tury
164. [Słowo kluczowe [VibrationBleeding] — nazwa] 진동 - 과다출혈
   źródło: BattleKeywords.json :: dataList[id=VibrationBleeding].name
   kontekst: identyfikator tagu w tekstach: `[VibrationBleeding]`
   limit: do 40 znaków
   EN: Tremor - Hemorrhage
   PL: Drżenie - Krwotok
165. [Słowo kluczowe [VibrationBleeding] — opis] - 진동 폭발 시 (진동 위력과 출혈 위력의 합/2)만큼 색욕 속성 피해를 입고 출혈 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationBleeding].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Lust Damage equal to (sum of Tremor Potency and Bleed Potency / 2), and lose 1 Bleed Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Żądzy równe (suma mocy Drżenia i mocy Krwawienia/2), a licznik Krwawienia maleje o 1\n- Po przyjęciu ciosu umiejętnością wywołującą Wybuch Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Po zakończeniu tury licznik maleje o 1\n(działają na niego tak samo efekty zwiększające i zmniejszające moc i licznik Drżenia)
166. [Słowo kluczowe [GazeRyoshu] — nazwa] 시선
   źródło: BattleKeywords.json :: dataList[id=GazeRyoshu].name
   kontekst: identyfikator tagu w tekstach: `[GazeRyoshu]`
   limit: do 40 znaków
   EN: Gaze
   PL: Spojrzenie
167. [Słowo kluczowe [GazeRyoshu] — opis] - 최댓값 : 7\n- 시선 1당 료슈에게 받는 피해량과 료슈에게 가하는 피해량 +10%\n- 사망시, 이 유닛 아군 중 시선 또는 경멸이 없거나 가장 적은 대상(집중 전투일 경우, 부위로 판정)에게 옮겨감 ('경멸 밑으로 쏟아지는 경외의 시선' 공격 도중 사망한 경우 해당 효과가 발동하지 않음)\n- 턴 종료시 수치가 7이면, 다음 턴에 경멸로 변환됨
   źródło: BattleKeywords.json :: dataList[id=GazeRyoshu].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 7\n- Take and deal +10% damage from and against Ryōshū for every 1 Stack of Gaze\n- On death, transfers to this unit's ally (for Focused Encounters, a different Part) that has no Contempt or Gaze, or has the least Contempt or Gaze (this effect does not activate if this unit was killed during the Skill attack 'Cascading Gaze of Awe Underneath Contempt')\n- Turn End: At 7 Stacks, convert this effect into Contempt next turn
   PL: - Maks. wartość: 7\n- Za każdy punkt Spojrzenia obrażenia otrzymywane od Ryōshū i zadawane Ryōshū +10%\n- Po śmierci przechodzi na sojusznika tej jednostki, który nie ma Spojrzenia ani Pogardy lub ma ich najmniej (w skupionej walce liczone według części) (nie działa, gdy śmierć następuje w trakcie ataku ‘Spojrzenie Bojaźni Spływające Spod Pogardy’)\n- Jeśli na koniec tury wartość wynosi 7, w następnej turze zmienia się w Pogardę
168. [Słowo kluczowe [ContemptRyoshu] — nazwa] 경멸
   źródło: BattleKeywords.json :: dataList[id=ContemptRyoshu].name
   kontekst: identyfikator tagu w tekstach: `[ContemptRyoshu]`
   limit: do 40 znaków
   EN: Contempt
   PL: Pogarda
169. [Słowo kluczowe [ContemptRyoshu] — opis] - 최댓값 : 1\n- 료슈에게 받는 피해량과 료슈에게 가하는 피해량 -50%\n- 경멸이 있는 대상은 시선을 얻을 수 없음\n- 사망시, 이 유닛 아군 중 시선 또는 경멸이 없거나 가장 적은 대상(집중 전투일 경우, 부위로 판정)에게 옮겨감 ('경멸 밑으로 쏟아지는 경외의 시선' 공격 도중 사망한 경우 해당 효과가 발동하지 않음)\n- 턴 종료 시, 소멸하면서 다음 턴에 시선 7 얻음
   źródło: BattleKeywords.json :: dataList[id=ContemptRyoshu].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take and deal -50% damage from and against Ryōshū\n- Targets that have Contempt cannot gain Gaze\n- On death, transfers to this unit's ally (for Focused Encounters, a different Part) that has no Contempt or Gaze, or has the least Contempt or Gaze (this effect does not activate if this unit was killed during the Skill attack 'Cascading Gaze of Awe Underneath Contempt')\n- Turn End: Expires; then, this unit gains 7 Gaze next turn
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od Ryōshū i zadawane Ryōshū -50%\n- Cel z Pogardą nie może zyskać Spojrzenia\n- Po śmierci przechodzi na sojusznika tej jednostki, który nie ma Spojrzenia ani Pogardy lub ma ich najmniej (w skupionej walce liczone według części) (nie działa, gdy śmierć następuje w trakcie ataku ‘Spojrzenie Bojaźni Spływające Spod Pogardy’)\n- Na koniec tury znika, a w następnej turze zyskuje Spojrzenie 7
170. [Słowo kluczowe [CommonExit] — nazwa] 전장 이탈
   źródło: BattleKeywords.json :: dataList[id=CommonExit].name
   kontekst: identyfikator tagu w tekstach: `[CommonExit]`
   limit: do 40 znaków
   EN: Escape Battlefield
   PL: Ucieczka z Pola Bitwy
171. [Słowo kluczowe [CommonExit] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)
   źródło: BattleKeywords.json :: dataList[id=CommonExit].desc
   limit: do 150 znaków
   EN: - Turn End: recover from Stagger and escape from the Encounter (excluding forced Staggers; does not count as death)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)
172. [Słowo kluczowe [CuredFilm] — nazwa] 경화막
   źródło: BattleKeywords.json :: dataList[id=CuredFilm].name
   kontekst: identyfikator tagu w tekstach: `[CuredFilm]`
   limit: do 40 znaków
   EN: Hardened Shell-Barrier
   PL: Utwardzona Błona
173. [Słowo kluczowe [CuredFilm] — opis] - 턴 시작 시, (수치/3)만큼 방어 레벨 증가 얻음 (최대 3, 소수점 버림)\n- 적에게 피격 직전, 경화막을 절반만큼 소모하여 소모한 수치만큼 보호 얻음 (턴당 1회, 소수점 올림)\n- 턴 종료 시, 3 감소\n- 최대 10
   źródło: BattleKeywords.json :: dataList[id=CuredFilm].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain (Stack / 3) Defense Level Up (max 3; rounded down)\n- Immediately before getting hit by an enemy, consume half of Hardened Shell-Barrier and gain Protection equal to the Stack consumed (once per turn, rounded up)\n- Turn End: lose 3 Stack\n- Max Stack: 10
   PL: - Na początku tury zyskuje Wzrost Poziomu Obrony równy (wartość/3) (maks. 3, z zaokrągleniem w dół)\n- Tuż przed przyjęciem ciosu od wroga zużywa połowę Utwardzonej błony i zyskuje Ochronę równą zużytej wartości (1 raz na turę, z zaokrągleniem w górę)\n- Na koniec tury maleje o 3\n- Maks. 10
174. [Słowo kluczowe [CuredFilm] — podsumowanie] 방어 레벨 증가 얻음\n스킬로 체력 피해 받기 전, 수치를 소모하여 보호 얻음
   źródło: BattleKeywords.json :: dataList[id=CuredFilm].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Defense Level Up\nImmediately before taking damage from Skills, consume Stack to gain Protection
   PL: Zyskuje Wzrost Poziomu Obrony\nPrzed otrzymaniem obrażeń HP od umiejętności zużywa wartość i zyskuje Ochronę
175. [Słowo kluczowe [Cianjing] — nazwa] 시엔징
   źródło: BattleKeywords.json :: dataList[id=Cianjing].name
   kontekst: identyfikator tagu w tekstach: `[Cianjing]`
   limit: do 40 znaków
   EN: Thunderer
   PL: Thunderer
176. [Słowo kluczowe [Cianjing] — opis] - 턴 시작 시, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 턴 종료 시, 1 감소\n- 최대 5
   źródło: BattleKeywords.json :: dataList[id=Cianjing].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Offense Level Up and 1 Defense Level Up\n- Turn End: lose 1 Stack\n- Max Stack: 5
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Na koniec tury maleje o 1\n- Maks. 5
177. [Słowo kluczowe [Cianjing] — podsumowanie] 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: BattleKeywords.json :: dataList[id=Cianjing].summary
   limit: do 120 znaków
   EN: Gain Offense Level Up & Defense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku i Wzrost Poziomu Obrony
178. [Słowo kluczowe [SeniorCianjing] — nazwa] 상급 시엔징
   źródło: BattleKeywords.json :: dataList[id=SeniorCianjing].name
   kontekst: identyfikator tagu w tekstach: `[SeniorCianjing]`
   limit: do 40 znaków
   EN: Higher Thunderer
   PL: Wyższy Thunderer
179. [Słowo kluczowe [SeniorCianjing] — opis] - 턴 시작 시, 공격 레벨 증가 2, 방어 레벨 증가 2 얻음\n- 턴 종료 시, 1 감소\n- 최대 5
   źródło: BattleKeywords.json :: dataList[id=SeniorCianjing].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 2 Offense Level Up and 2 Defense Level Up\n- Turn End: lose 1 Stack\n- Max Stack: 5
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 2 i Wzrost Poziomu Obrony 2\n- Na koniec tury maleje o 1\n- Maks. 5
180. [Słowo kluczowe [SeniorCianjing] — podsumowanie] 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: BattleKeywords.json :: dataList[id=SeniorCianjing].summary
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Słowo kluczowe [MlynarWaiting] — nazwa] 칼집 속 사람
   źródło: BattleKeywords.json :: dataList[id=MlynarWaiting].name
   kontekst: identyfikator tagu w tekstach: `[MlynarWaiting]`
   limit: do 40 znaków
   EN: Man in Scabbard
   PL: Człowiek w Pochwie
182. [Słowo kluczowe [MlynarWaiting] — opis] - 최댓값: 40\n- (수치 / 8) 당 도발치 1 얻음 (최대 5, 소수점 버림, 조작 패널에서 가장 왼쪽의 스킬 슬롯에 적용)\n- (수치 / 20) 당 보호 1 얻음 (최대 2, 소수점 버림)\n- 턴 종료 시 10 증가\n※ 턴당 최대 20 획득 가능
   źródło: BattleKeywords.json :: dataList[id=MlynarWaiting].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 40\n- For every (Stack / 8), gain 1 Aggro (max 5; rounded down; affects the leftmost Skill Slot on the Dashboard)\n- For every (Stack / 20), gain 1 Protection (max 2; rounded down)\n- Gain 10 Stacks at Turn End\n※ Can gain up to 20 per turn
   PL: - Maks. wartość: 40\n- Za każde (wartość / 8) zyskuje Prowokację 1 (maks. 5, z zaokrągleniem w dół, dotyczy pierwszego od lewej slotu umiejętności na panelu sterowania)\n- Za każde (wartość / 20) zyskuje Ochronę 1 (maks. 2, z zaokrągleniem w dół)\n- Na koniec tury rośnie o 10\n※ Maks. 20 na turę
183. [Słowo kluczowe [ArrowShiFau] — nazwa] 화살 - 시
   źródło: BattleKeywords.json :: dataList[id=ArrowShiFau].name
   kontekst: identyfikator tagu w tekstach: `[ArrowShiFau]`
   limit: do 40 znaków
   EN: Arrow - Shi
   PL: Strzała - Shi
184. [Słowo kluczowe [ArrowShiFau] — opis] - 최솟값: 0\n- 최댓값: 4\n- 특정 스킬 사용 시 화살이 소모됨
   źródło: BattleKeywords.json :: dataList[id=ArrowShiFau].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min Capacity: 0\n- Max Capacity: 4\n- Arrows spent by certain Skills
   PL: - Min. wartość: 0\n- Maks. wartość: 4\n- Strzały są zużywane przy użyciu określonych umiejętności
185. [Słowo kluczowe [ArrowInTheEyeFau] — nazwa] 박힌 화살
   źródło: BattleKeywords.json :: dataList[id=ArrowInTheEyeFau].name
   kontekst: identyfikator tagu w tekstach: `[ArrowInTheEyeFau]`
   limit: do 40 znaków
   EN: Lodged Arrow
   PL: Utkwiona Strzała
186. [Słowo kluczowe [ArrowInTheEyeFau] — opis] - 최댓값: 4\n- 턴 시작 시 출혈 위력을 수치만큼 획득\n- 방어 레벨이 수치만큼 감소\n- 턴 종료 시 수치가 2 이상이면 다음 턴에 취약 1 얻음 (턴당 1회)\n- 사망, 퇴각, 효과 해제 및 소멸 시 이 효과가 소멸하고, 동부 시 협회 3과 파우스트에 화살 - 시를 수치만큼 부여
   źródło: BattleKeywords.json :: dataList[id=ArrowInTheEyeFau].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn Start: gain Bleed Potency by Stack\n- Lose Defense Level by Stack\n- Turn End: at 2+ Stack, gain 1 Fragile next turn (once per turn)\n- Expires on: Death, Retreat, buff removal/expiration. When it expires, apply Arrow - Shi to Shi East Section 3 Faust by Stack
   PL: - Maks. wartość: 4\n- Na początku tury zyskuje moc Krwawienia równą wartości\n- Poziom obrony maleje o wartość\n- Jeśli na koniec tury wartość wynosi co najmniej 2, zyskuje na następną turę Podatność 1 (1 raz na turę)\n- Po śmierci, odwrocie, usunięciu lub wygaśnięciu znika i daje Faust ze Wsch. Stow. Shi, Sekcja 3, Strzałę - Shi w tej wartości
187. [Słowo kluczowe [AimForTheGoal] — nazwa] 목표 조준
   źródło: BattleKeywords.json :: dataList[id=AimForTheGoal].name
   kontekst: identyfikator tagu w tekstach: `[AimForTheGoal]`
   limit: do 40 znaków
   EN: Target Aim
   PL: Namierzanie Celu
188. [Słowo kluczowe [AimForTheGoal] — opis] - 최댓값: 4\n- 저격 자세가 없다면 소멸
   źródło: BattleKeywords.json :: dataList[id=AimForTheGoal].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Expires if this unit does not have "Ready to Loose"
   PL: - Maks. wartość: 4\n- Znika bez Postawy snajperskiej
189. [Słowo kluczowe [SnipingArrowMode] — nazwa] 저격 자세
   źródło: BattleKeywords.json :: dataList[id=SnipingArrowMode].name
   kontekst: identyfikator tagu w tekstach: `[SnipingArrowMode]`
   limit: do 40 znaków
   EN: Ready to Loose
   PL: Postawa Snajperska
190. [Słowo kluczowe [SnipingArrowMode] — opis] - 이 효과 보유 시 아래 효과 적용\n· 가장 왼쪽에 장착한 기본 공격 스킬을 '섬궁'으로 변경하여 전투 시작 시 사용함.\n· 피해, 흐트러짐 손상 효과로 받는 흐트러짐 피해로 인해 흐트러짐 상태가 되지 않음\n· 원호 공격을 사용하지 않음\n- E.G.O 스킬 장착하여 전투를 시작한 경우, 해제됨
   źródło: BattleKeywords.json :: dataList[id=SnipingArrowMode].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When this unit has this effect, activate the following:\n· Converts the leftmost Base Attack Skill on the Dashboard to "Bow's Glimmer", then uses it at Combat Start\n· This unit cannot be Staggered from taking damage, Tremor Burst, or raised Stagger Threshold\n· Does not trigger <noparse>Assist Attack</noparse>\n· Removed if an E.G.O Skill was equipped at Combat Start
   PL: - Z tym efektem działa, co następuje\n· Pierwsza od lewej wyposażona podstawowa umiejętność ataku zmienia się w ‘Lśnienie Łuku’ i zostaje użyta na początku walki.\n· Obrażenia przełamania od obrażeń i efektów przełamania nie wprawiają w stan przełamania\n· Nie używa Ataku Wspierającego\n- Znika, jeśli walkę rozpoczęto z wyposażoną umiejętnością E.G.O
191. [Słowo kluczowe [AStrokeOfDeath] — nazwa] 절명
   źródło: BattleKeywords.json :: dataList[id=AStrokeOfDeath].name
   kontekst: identyfikator tagu w tekstach: `[AStrokeOfDeath]`
   limit: do 40 znaków
   EN: Liferender
   PL: Kres Życia
192. [Słowo kluczowe [AStrokeOfDeath] — opis] - 공격 레벨 2 증가\n- 최종 위력 1 증가\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=AStrokeOfDeath].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2\n- Final Power +1\n- Expires at Turn End
   PL: - Poziom ataku +2\n- Moc końcowa +1\n- Znika na koniec tury
193. [Słowo kluczowe [WOverCharge] — nazwa] 과충전
   źródło: BattleKeywords.json :: dataList[id=WOverCharge].name
   kontekst: identyfikator tagu w tekstach: `[WOverCharge]`
   limit: do 40 znaków
   EN: Overcharge
   PL: Przeciążenie
194. [Słowo kluczowe [WOverCharge] — opis] - 최댓값 : 1\n- 행동 불가 상태가 됨 \n- 받는 피해량 10 + (자신의 충전 위력x5)% 만큼 감소 (최대 25%)\n- 턴 시작 시 자신의 충전 위력만큼 충전 역장을 얻음 (최대 5)\n- 턴 종료 시 다음 턴에 충전 횟수 10, 공격 위력 증가 2 얻고 이 버프 소멸\n- 자신의 충전 위력만큼 자신의 가장 왼쪽 슬롯이 도발치를 얻음 (최대 5)\n- 피격 시 다음 턴에 충전 횟수 1, 부하 1 얻음 (턴 당 최대 5)\n- 자신이 흐트러졌거나, 턴 시작 시 패닉 또는 E.G.O 침식 상태면, 이 버프 소멸
   źródło: BattleKeywords.json :: dataList[id=WOverCharge].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value : 1\n- Become Immobilized\n- Take 10 + (Charge Potency on self x 5)% less damage (max 25%)\n- Turn Start: Gain Charge Barrier based on Charge Potency on self (max 5)\n- Turn End: Gain +10 Charge Count and 2 Attack Power Up next turn, and lose this effect\n- Gain Aggro to this unit's leftmost Slot based on Charge Potency on self (max 5)\n- When hit, gain +1 Charge Count and 1 Load next turn (max 5 per turn)\n- If this unit is in Panic or in E.G.O Corrosion at Turn Start, or if this unit is Staggered, lose this effect
   PL: - Maks. wartość: 1\n- Jednostka zostaje unieruchomiona \n- Otrzymywane obrażenia maleją o 10 + (własna moc Ładunku x5)% (maks. 25%)\n- Na początku tury zyskuje Pole Siłowe Ładunku w wartości równej własnej mocy Ładunku (maks. 5)\n- Na koniec tury zyskuje na następną turę licznik Ładunku 10 i Wzrost Mocy Ataku 2, a ten efekt znika\n- Pierwszy od lewej slot zyskuje Prowokację w wartości równej własnej mocy Ładunku (maks. 5)\n- Po przyjęciu ciosu zyskuje na następną turę licznik Ładunku 1 i Obciążenie 1 (maks. 5 na turę)\n- Efekt znika po przełamaniu albo gdy na początku tury trwa Panika lub Korozja E.G.O
195. [Słowo kluczowe [WOverCharge] — podsumowanie] 행동 불가. 받는 피해량 감소. 도발치, 충전 역장 얻음. 다음 턴에 충전 횟수 얻음. 피격 시 부하, 충전 횟수 얻음
   źródło: BattleKeywords.json :: dataList[id=WOverCharge].summary
   limit: do 170 znaków
   EN: Immobilized. Take less damage. Gain Aggro and Charge Barrier. Gain Charge Count next turn. When hit, gain Load and Charge Count
   PL: Unieruchomienie. Mniej obrażeń. Zyskuje Prowokację i Pole Siłowe Ładunku. W nast. turze licznik Ładunku. Po ciosie zyskuje Obciążenie i licznik Ładunku
196. [Słowo kluczowe [BloodArmorMeursault] — nazwa] 경혈 갑주
   źródło: BattleKeywords.json :: dataList[id=BloodArmorMeursault].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmorMeursault]`
   limit: do 40 znaków
   EN: Hardblood Armor
   PL: Zbroja Twardej Krwi
197. [Słowo kluczowe [BloodArmorMeursault] — opis] - 최댓값: 5\n- 자신의 체력이 감소한 상태라면, 공격 스킬 종료 시 가한 체력 피해량의 10%만큼 체력을 회복 (턴당 1회, 최대 40회복)\n- 공격 종료 시 체력 피해를 입혔으면 1 감소 (턴당 1회)\n• 색욕 공명 했으면 회복량이 절반으로 감소하는 대신 경혈 갑주 수치가 감소하지 않음
   źródło: BattleKeywords.json :: dataList[id=BloodArmorMeursault].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- If this unit isn't at max HP: after its Skill attack, heal 10% of HP damage dealt (once per turn; max 40 healing)\n- Attack End: If this unit dealt HP damage, lose 1 Stack (once per turn)\n• If Lust Reson. was activated, halve the amount of HP healed, but do not lose any Hardblood Armor Stack
   PL: - Maks. wartość: 5\n- Jeśli HP jest niepełne, po zakończeniu umiejętności ataku odzyskuje HP równe 10% zadanych obrażeń HP (1 raz na turę, maks. 40)\n- Po ataku, który zadał obrażenia HP, maleje o 1 (1 raz na turę)\n· Przy rezonansie Żądzy leczenie maleje o połowę, ale wartość Zbroi Twardej Krwi nie maleje
198. [Słowo kluczowe [FocusOnActing] — nazwa] 연기 집중
   źródło: BattleKeywords.json :: dataList[id=FocusOnActing].name
   kontekst: identyfikator tagu w tekstach: `[FocusOnActing]`
   limit: do 40 znaków
   EN: Focused Performance
   PL: Skupienie na Występie
199. [Słowo kluczowe [FocusOnActing] — opis] - 최댓값: 3\n- <라만차랜드> 소속 인격 전용, 강화 스킬 포함\n- 스킬 1, 스킬 2 최종 위력 +1, 수치당 피해량 +5% (최대 15%)\n- 스킬 3 최종 위력 +2, 수치당 피해량 +10% (최대 30%)\n- 스킬 3 공격 종료 시 또는 턴 시작 시 경혈 갑주가 없으면 1 감소
   źródło: BattleKeywords.json :: dataList[id=FocusOnActing].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- <La Manchaland> Identities only; includes Empowered Skills\n- Skill 1 and Skill 2 gain Final Power +1; deal +5% damage for every Stack (max 15%)\n- Skill 3 gains Final Power +2; deals +10% damage for every Stack (max 30%)\n- Lose 1 Stack when:\n  1) Skill 3 Attack End\n  2) If this unit does not have Hardblood Armor at Turn Start
   PL: - Maks. wartość: 3\n- Tylko dla Tożsamości należących do <La Manchalandu>, także dla umiejętności wzmocnionych\n- Umiejętność 1 i Umiejętność 2: moc końcowa +1, za każdy punkt wartości obrażenia +5% (maks. 15%)\n- Umiejętność 3: moc końcowa +2, za każdy punkt wartości obrażenia +10% (maks. 30%)\n- Jeśli brak Zbroi Twardej Krwi, maleje o 1 po ataku Umiejętnością 3 lub na początku tury
200. [Słowo kluczowe [FocusOnActing] — podsumowanie] 적중시 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=FocusOnActing].summary
   limit: do 120 znaków
   EN: On Hit, deal more damage
   PL: Większe obrażenia przy trafieniu
201. [Słowo kluczowe [ParadeConcentration] — nazwa] 라만차 퍼레이드
   źródło: BattleKeywords.json :: dataList[id=ParadeConcentration].name
   kontekst: identyfikator tagu w tekstach: `[ParadeConcentration]`
   limit: do 40 znaków
   EN: La Mancha Parade
   PL: Parada z La Manchy
202. [Słowo kluczowe [ParadeConcentration] — opis] - 최댓값: 4\n- 색욕 속성 스킬로 받는 피해량 +10%\n• 공격 대상이 <라만차랜드> 소속 인격이면 스킬 속성에 상관없이 받는 피해량 +20%\n• 수치가 최댓값이면 <라만차랜드> 소속 인격에게 가하는 피해량 -20%\n- 적중 혹은 피격한 스킬 종료 후 1 감소
   źródło: BattleKeywords.json :: dataList[id=ParadeConcentration].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Take +10% damage from Lust Skills\n• If the target is a <La Manchaland> Identity, take +20% damage regardless of the Skill's Affinity\n• At max Stack, deal -20% damage against <La Manchaland> Identities\n- Lose 1 Stack either after this unit's Skill hits and ends or after the Skill that attacked this unit hits and ends
   PL: - Maks. wartość: 4\n- Obrażenia otrzymywane od umiejętności typu Żądza +10%\n· Jeśli celem ataku jest Tożsamość należąca do <La Manchalandu>, otrzymywane obrażenia +20% niezależnie od typu umiejętności\n· Przy maks. wartości obrażenia zadawane Tożsamościom <La Manchalandu> -20%\n- Po zakończeniu umiejętności, która trafiła lub została przyjęta, maleje o 1
203. [Słowo kluczowe [ParadeConcentration] — podsumowanie] <라만차랜드>소속이면, 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=ParadeConcentration].summary
   limit: do 120 znaków
   EN: <La Manchaland> Identities take less damage
   PL: Jeśli należy do <La Manchalandu>, mniejsze obrażenia
204. [Słowo kluczowe [EmergencyChargeForceField] — nazwa] 비상용 역장 배터리
   źródło: BattleKeywords.json :: dataList[id=EmergencyChargeForceField].name
   kontekst: identyfikator tagu w tekstach: `[EmergencyChargeForceField]`
   limit: do 40 znaków
   EN: Emergency Barrier Battery
   PL: Awaryjna Bateria Pola Siłowego
205. [Słowo kluczowe [EmergencyChargeForceField] — opis] - 최댓값: 7\n- 흐트러짐 상태가 되면, 비상용 역장 배터리를 전부 소모하고, 소모된 수치만큼 충전 역장 얻음
   źródło: BattleKeywords.json :: dataList[id=EmergencyChargeForceField].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 7\n- When Staggered, consume all Emergency Barrier Battery Stack and gain Charge Barrier by the Stack consumed
   PL: - Maks. wartość: 7\n- Po wpadnięciu w stan przełamania zużywa całą Awaryjną baterię pola siłowego i zyskuje Pole Siłowe Ładunku w wartości równej zużytej
206. [Słowo kluczowe [BloodArmorCasting] — nazwa] 주조된 경혈
   źródło: BattleKeywords.json :: dataList[id=BloodArmorCasting].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmorCasting]`
   limit: do 40 znaków
   EN: Hardblood Cast
   PL: Odlana Twarda Krew
207. [Słowo kluczowe [BloodArmorCasting] — opis] - 최댓값: 3\n- 출혈 또는 특수 출혈을 보유한 적과 합을 진행할 때, 합 위력 +1\n- 공격 스킬에서 혈찬을 소모 시 혈찬이 부족하면, 대신 부족한 혈찬 1당 체력 1 소모하여 혈찬을 생성한 후 혈찬 소모 (이 효과로 인해 받는 피해로 흐트러짐이 되지 않고, 체력이 1 미만으로 감소하지 않음)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BloodArmorCasting].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When clashing against enemies with Bleed or Unique Bleed, Clash Power +1\n- When consuming Bloodfeast with an Attack Skill, if there isn't enough Bloodfeast, consume 1 HP for every 1 missing Bloodfeast to generate it before consuming it (the damage from this effect does not Stagger or reduce this unit's HP below 1)\n- Reduced by 1 at Turn End
   PL: - Maks. wartość: 3\n- W starciu z wrogiem mającym Krwawienie lub specjalne Krwawienie siła starcia +1\n- Jeśli przy zużyciu Krwawej Uczty umiejętnością ataku jej brakuje, za każdy brakujący 1 zużywa 1 pkt HP, wytwarza Krwawą Ucztę i ją zużywa (obrażenia z tego efektu nie przełamują, a HP nie spada poniżej 1)\n- Na koniec tury maleje o 1
208. [Słowo kluczowe [HanafudaOne] — nazwa] 짝패 - 송학
   źródło: BattleKeywords.json :: dataList[id=HanafudaOne].name
   kontekst: identyfikator tagu w tekstach: `[HanafudaOne]`
   limit: do 40 znaków
   EN: Hand - Pine Crane Suit
   PL: Para - Sosna i Żuraw
209. [Słowo kluczowe [HanafudaOne] — opis] - 스킬 1 기본 위력 +2\n- 자신의 가장 왼쪽 슬롯에 <color=#ff0000>분노</color> 속성인 기본 공격 스킬 또는 E.G.O 스킬을 장착하고 사용 시 ‘코이코이’의 ‘짝패’ 관련 효과 발동
   źródło: BattleKeywords.json :: dataList[id=HanafudaOne].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - Skill 1 Base Power +2\n- When this unit equips and uses a <color=#ff0000>Wrath</color> Base Attack Skill or E.G.O Skill on its leftmost Skill Slot, activate the "forming a Hand" effects on the "Koi-Koi" Passive
   PL: - Moc bazowa Umiejętności 1 +2\n- Gdy w pierwszym od lewej slocie znajduje się i zostaje użyta podstawowa umiejętność ataku lub umiejętność E.G.O typu <color=#ff0000>Gniew</color>, aktywuje się efekt ‘Koi-Koi’ związany z ‘Parą’
210. [Słowo kluczowe [HanafudaOne] — podsumowanie] 기본 위력 증가
   źródło: BattleKeywords.json :: dataList[id=HanafudaOne].summary
   limit: do 120 znaków
   EN: Gain Base Power
   PL: Wzrost mocy bazowej
211. [Słowo kluczowe [HanafudaTwo] — nazwa] 짝패 - 억새
   źródło: BattleKeywords.json :: dataList[id=HanafudaTwo].name
   kontekst: identyfikator tagu w tekstach: `[HanafudaTwo]`
   limit: do 40 znaków
   EN: Hand - Susuki Grass Suit
   PL: Para - Miskant
212. [Słowo kluczowe [HanafudaTwo] — opis] - 스킬 2 기본 위력 +1\n- 자신의 가장 왼쪽 슬롯에 <color=#fbc82b>나태</color> 속성인 기본 공격 스킬 또는 E.G.O 스킬을 장착하고 사용 시 ‘코이코이’의 ‘짝패’ 관련 효과 발동
   źródło: BattleKeywords.json :: dataList[id=HanafudaTwo].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#fbc82b>, </color>, \n
   EN: - Skill 2 Base Power +1\n- When this unit equips and uses a <color=#fbc82b>Sloth</color> Base Attack Skill or E.G.O Skill on its leftmost Skill Slot, activate the "forming a Hand" effects on the "Koi-Koi" Passive
   PL: - Moc bazowa Umiejętności 2 +1\n- Gdy w pierwszym od lewej slocie znajduje się i zostaje użyta podstawowa umiejętność ataku lub umiejętność E.G.O typu <color=#fbc82b>Lenistwo</color>, aktywuje się efekt ‘Koi-Koi’ związany z ‘Parą’
213. [Słowo kluczowe [HanafudaTwo] — podsumowanie] 기본 위력 증가
   źródło: BattleKeywords.json :: dataList[id=HanafudaTwo].summary
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Słowo kluczowe [HanafudaThree] — nazwa] 짝패 - 청벚꽃
   źródło: BattleKeywords.json :: dataList[id=HanafudaThree].name
   kontekst: identyfikator tagu w tekstach: `[HanafudaThree]`
   limit: do 40 znaków
   EN: Hand - Blue Sakura Suit
   PL: Para - Błękitna Wiśnia
215. [Słowo kluczowe [HanafudaThree] — opis] - 스킬 3 기본 위력 +1\n- 자신의 가장 왼쪽 슬롯에 <color=#15c3ee>우울</color> 속성인 기본 공격 스킬 또는 E.G.O 스킬을 장착하고 사용 시 ‘코이코이’의 ‘짝패’ 관련 효과 발동
   źródło: BattleKeywords.json :: dataList[id=HanafudaThree].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#15c3ee>, </color>, \n
   EN: - Skill 3 Base Power +1\n- When this unit equips and uses a <color=#15c3ee>Gloom</color> Base Attack Skill or E.G.O Skill on its leftmost Skill Slot, activate the "forming a Hand" effects on the "Koi-Koi" Passive
   PL: - Moc bazowa Umiejętności 3 +1\n- Gdy w pierwszym od lewej slocie znajduje się i zostaje użyta podstawowa umiejętność ataku lub umiejętność E.G.O typu <color=#15c3ee>Przygnębienie</color>, aktywuje się efekt ‘Koi-Koi’ związany z ‘Parą’
216. [Słowo kluczowe [HanafudaThree] — podsumowanie] 기본 위력 증가
   źródło: BattleKeywords.json :: dataList[id=HanafudaThree].summary
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Słowo kluczowe [HanafudaCombo] — nazwa] 광【光】
   źródło: BattleKeywords.json :: dataList[id=HanafudaCombo].name
   kontekst: identyfikator tagu w tekstach: `[HanafudaCombo]`
   limit: do 40 znaków
   EN: Bright【光】
   PL: Blask
218. [Słowo kluczowe [HanafudaCombo] — opis] - 위력 : 기본값 0, 최댓값 5\n- 횟수 : 기본값 3, 최댓값 3\n\n- 턴 시작 시 위력당 공격 레벨 증가 1 얻음\n- 턴 시작 시 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=HanafudaCombo].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Potency : Base 0, Max 5\n- Count : Base 3, Max 3\n\n- Turn Start: gain 1 Offense Level Up for every Potency\n- Turn Start: lose 1 Stack
   PL: - Moc: wartość bazowa 0, maks. 5\n- Licznik: wartość bazowa 3, maks. 3\n\n- Na początku tury na punkt mocy zyskuje Wzrost Poziomu Ataku 1\n- Na początku tury licznik maleje o 1
219. [Słowo kluczowe [HurtNightStiletto] — nazwa] 상처
   źródło: BattleKeywords.json :: dataList[id=HurtNightStiletto].name
   kontekst: identyfikator tagu w tekstach: `[HurtNightStiletto]`
   limit: do 40 znaków
   EN: Open Wound
   PL: Rana
220. [Słowo kluczowe [HurtNightStiletto] — opis] - 최댓값: 2\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 수치가 2면 다음 턴에 깊은 상처로 변환됨
   źródło: BattleKeywords.json :: dataList[id=HurtNightStiletto].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn End: Gain 1 Bind next turn\n- Turn End: At 2 Stack, replace this effect with Deep Wound next turn
   PL: - Maks. wartość: 2\n- Na koniec tury zyskuje na następną turę Spętanie 1\n- Jeśli na koniec tury wartość wynosi 2, w następnej turze zmienia się w Głęboką ranę
221. [Słowo kluczowe [HurtNightStiletto] — podsumowanie] 다음 턴에 속박 얻음
   źródło: BattleKeywords.json :: dataList[id=HurtNightStiletto].summary
   limit: do 120 znaków
   EN: Gain Bind next turn
   PL: W następnej turze zyskuje Spętanie
222. [Słowo kluczowe [CriHurtNightStiletto] — nazwa] 깊은 상처
   źródło: BattleKeywords.json :: dataList[id=CriHurtNightStiletto].name
   kontekst: identyfikator tagu w tekstach: `[CriHurtNightStiletto]`
   limit: do 40 znaków
   EN: Deep Wound
   PL: Głęboka Rana
223. [Słowo kluczowe [CriHurtNightStiletto] — opis] - 기본값: 3\n- 진동 폭발 시 출혈 횟수 1 증가 (턴당 2회)\n- 상처를 얻을 수 없음 (집중 전투일 경우, 부위로 판정)\n- 턴 종료 시 다음 턴에 (수치 - 1)만큼 속박 얻음\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=CriHurtNightStiletto].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- On Tremor Burst, gain +1 Bleed Count (2 times per turn)\n- Cannot gain Open Wound (in Focused Encounters, the Part)\n- Turn End: Gain (Stack - 1) Bind next turn\n- Turn End: Reduce Stack by 1
   PL: - Wartość bazowa: 3\n- Przy Wybuchu Drżenia licznik Krwawienia rośnie o 1 (maks. 2 razy na turę)\n- Nie można zyskać Rany (w skupionej walce liczone według części)\n- Na koniec tury zyskuje na następną turę Spętanie równe (wartość - 1)\n- Na koniec tury maleje o 1
224. [Słowo kluczowe [CriHurtNightStiletto] — podsumowanie] 출혈 횟수 증가\n다음 턴에 속박 얻음
   źródło: BattleKeywords.json :: dataList[id=CriHurtNightStiletto].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Bleed Count\nGain Bind next turn
   PL: Wzrost licznika Krwawienia\nW następnej turze zyskuje Spętanie
225. [Słowo kluczowe [HorrHurtNightStiletto] — nazwa] 치명적인 상처
   źródło: BattleKeywords.json :: dataList[id=HorrHurtNightStiletto].name
   kontekst: identyfikator tagu w tekstach: `[HorrHurtNightStiletto]`
   limit: do 40 znaków
   EN: Fatal Wound
   PL: Śmiertelna Rana
226. [Słowo kluczowe [HorrHurtNightStiletto] — opis] - 기본값: 3\n- 진동 폭발 시 출혈 횟수 3 증가 (턴당 2회)\n- 상처를 얻을 수 없음 (집중 전투일 경우, 부위로 판정)\n- 턴 종료 시 다음 턴에 수치만큼 속박 얻음\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=HorrHurtNightStiletto].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- On Tremor Burst, gain +3 Bleed Count (2 times per turn)\n- Cannot gain Open Wound (in Focused Encounters, the Part)\n- Turn End: Gain Bind equal to Stack next turn\n- Turn End: Reduce Stack by 1
   PL: - Wartość bazowa: 3\n- Przy Wybuchu Drżenia licznik Krwawienia rośnie o 3 (maks. 2 razy na turę)\n- Nie można zyskać Rany (w skupionej walce liczone według części)\n- Na koniec tury zyskuje na następną turę Spętanie równe wartości\n- Na koniec tury maleje o 1
227. [Słowo kluczowe [HorrHurtNightStiletto] — podsumowanie] 출혈 횟수 증가\n다음 턴에 속박 얻음
   źródło: BattleKeywords.json :: dataList[id=HorrHurtNightStiletto].summary
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Słowo kluczowe [GrownHorns] — nazwa] 발각[發角]
   źródło: BattleKeywords.json :: dataList[id=GrownHorns].name
   kontekst: identyfikator tagu w tekstach: `[GrownHorns]`
   limit: do 40 znaków
   EN: Burgeoning of Horns [發角]
   PL: Wyrzynające się Rogi
229. [Słowo kluczowe [GrownHorns] — opis] - 최댓값 : 3\n- 자신의 기본 스킬로 적에게 부여하는 파열, 침잠 위력 +1 \n- 턴 종료 시, 1 감소
   źródło: BattleKeywords.json :: dataList[id=GrownHorns].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max value: 3\n- This unit's Base Skills inflict +1 more of Rupture and Sinking Potency\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Moc Rozerwania i Zatonięcia nakładanych na wrogów własnymi podstawowymi umiejętnościami +1 \n- Na koniec tury maleje o 1
230. [Słowo kluczowe [GrownHorns] — podsumowanie] 부여하는 파열, 침잠 위력 +1
   źródło: BattleKeywords.json :: dataList[id=GrownHorns].summary
   limit: do 120 znaków
   EN: Inflict +1 more of Rupture and Sinking Potency
   PL: Nakładana moc Rozerwania i Zatonięcia +1
231. [Słowo kluczowe [CrushMarks] — nazwa] 파쇄흔
   źródło: BattleKeywords.json :: dataList[id=CrushMarks].name
   kontekst: identyfikator tagu w tekstach: `[CrushMarks]`
   limit: do 40 znaków
   EN: Shattermark
   PL: Ślad Strzaskania
232. [Słowo kluczowe [CrushMarks] — opis] - 탐식 속성, 우울 속성 스킬로 피격 시 받는 피해량 +10%\n- 정신력이 있는 대상이면, 패닉 유형이 '파쇄흔'으로 변경됨\n- 정신력이 없는 대상이면, 합 위력 -1\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 파쇄흔 패닉 효과\n- 사기 저하 : 자신의 합 위력 -1, 방어 레벨 -2\n- 패닉 : 자신의 합 위력 -2, 방어 레벨 -3
   źródło: BattleKeywords.json :: dataList[id=CrushMarks].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Gluttony and Gloom Skills\n- SP Units: change their Panic Type to "Shattermark"\n- Non-SP Units: Clash Power -1\n- Turn End: Reduce 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types\n\n※ Shattermark Panic-type Effects\n- Low Morale: Clash Power -1, Defense Level -2 on self\n- Panic: Clash Power -2, Defense Level -3 on self
   PL: - Obrażenia otrzymywane od umiejętności typu Obżarstwo i Przygnębienie +10%\n- Jeśli cel ma Poczytalność, rodzaj paniki zmienia się na ‘Ślad strzaskania’\n- Jeśli cel nie ma Poczytalności, siła starcia -1\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić rodzaju paniki, działa efekt dla celów bez Poczytalności\n\n※ Panika od Śladu strzaskania\n- Niskie morale: własna siła starcia -1, poziom obrony -2\n- Panika: własna siła starcia -2, poziom obrony -3
233. [Słowo kluczowe [CrushMarks] — podsumowanie] 탐식 속성, 우울 속성 스킬 피격 시 받는 피해량 +10%\n- 정신력이 있으면, 패닉 유형이 '파쇄흔'으로 변경\n- 정신력이 없으면, 합 위력 -1
   źródło: BattleKeywords.json :: dataList[id=CrushMarks].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take +10% damage from Gluttony and Gloom Skills\n- SP Units: change their Panic Type to "Shattermark"\n- Non-SP Units: Clash Power -1
   PL: Od umiejętności typu Obżarstwo i Przygnębienie obrażenia +10%\n- Z Poczytalnością: panika zmienia się na ‘Ślad strzaskania’\n- Bez Poczytalności: siła starcia -1
234. [Słowo kluczowe [ChickenFightlust] — nazwa] 혈투본능
   źródło: BattleKeywords.json :: dataList[id=ChickenFightlust].name
   kontekst: identyfikator tagu w tekstach: `[ChickenFightlust]`
   limit: do 40 znaków
   EN: Battleblood Instinct
   PL: Instynkt Krwawego Boju
235. [Słowo kluczowe [ChickenFightlust] — opis] - 최댓값: 20\n- 수치 1당 가하는 피해량 +0.75%\n- 수치 10당 턴 종료 시 다음 턴에 신속 1 얻음
   źródło: BattleKeywords.json :: dataList[id=ChickenFightlust].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- For every Stack, deal +0.75% damage\n- For every 10 Stack, gain 1 Haste next turn
   PL: - Maks. wartość: 20\n- Na punkt wartości obrażenia +0,75%\n- Na 10 punktów: na koniec tury Przyspieszenie 1 na następną turę
236. [Słowo kluczowe [ProtectStanceRyoshu] — nazwa] 호위태세
   źródło: BattleKeywords.json :: dataList[id=ProtectStanceRyoshu].name
   kontekst: identyfikator tagu w tekstach: `[ProtectStanceRyoshu]`
   limit: do 40 znaków
   EN: Protector's Stance
   PL: Postawa Strażnika
237. [Słowo kluczowe [ProtectStanceRyoshu] — opis] - 최댓값 : 2\n- 받는 피해 (수치 x 10)% 감소\n- 턴 시작 시, 자신의 호흡만큼 보호막 얻음 (최대 20)\n- 턴 종료 시, 호흡 위력 3, 호흡 횟수 1 얻고 다음 턴에 자신의 가장 왼쪽 슬롯 도발치 5 증가\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=ProtectStanceRyoshu].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take (Stack x 10)% less damage\n- Turn Start: Gain Shield by Poise on self (max 20)\n- Turn End: Gain 3 Poise Potency and +1 Poise Count; this unit's leftmost Skill Slot gains +5 Aggro next turn\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 2\n- Otrzymywane obrażenia maleją o (wartość x 10)%\n- Na początku tury zyskuje Tarczę równą własnemu Oddechowi (maks. 20)\n- Na koniec tury zyskuje moc Oddechu 3 i licznik Oddechu 1, a w następnej turze Prowokacja pierwszego od lewej slotu rośnie o 5\n- Na koniec tury maleje o 1
238. [Słowo kluczowe [ProtectStanceRyoshu] — podsumowanie] 받는 피해 감소
   źródło: BattleKeywords.json :: dataList[id=ProtectStanceRyoshu].summary
   limit: do 120 znaków
   EN: Take less damage
   PL: Mniejsze otrzymywane obrażenia
239. [Słowo kluczowe [TheUdjatOutis] — nazwa] 우제트의 눈 [선봉]
   źródło: BattleKeywords.json :: dataList[id=TheUdjatOutis].name
   kontekst: identyfikator tagu w tekstach: `[TheUdjatOutis]`
   limit: do 40 znaków
   EN: The Udjat [Vanguard]
   PL: Oko Udjat [Awangarda]
240. [Słowo kluczowe [TheUdjatOutis] — opis] - 최댓값: 2\n- 속도 최솟값, 최댓값 +3\n- 전투 시작 시 보호 1 얻음\n- 전투 중 아래의 효과 적용 (스킬당 1회, 턴당 3회)\n· 자신이 메인 타겟인 일방 공격 스킬의 첫번째 코인이 앞면으로 나올 확률 절반 감소\n· 합 시작 시 첫 합에서 대상의 모든 코인이 앞면으로 나올 확률 절반 감소\n· 위 효과에서 대상 코인이 마이너스 코인인 경우, 뒷면이 나올 확률로 적용됨\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=TheUdjatOutis].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Min & Max Speed +3\n- Combat Start: gain 1 Protection\n- Gain the following effects during the Combat Phase (once per Skill, 3 times per turn)\n· When this unit is the main target of an Unopposed Attack Skill, halve the chance for the Skill's first Coin to flip Heads\n· Clash Start: In the first Clash, halve the target's chance to flip Heads for all of its Coins\n· For both of the above effects, if the target uses Minus Coins, halve their chance to flip Tails instead\n- Turn End: Reduce 1 Stack
   PL: - Maks. wartość: 2\n- Min. i maks. szybkość +3\n- Na początku walki zyskuje Ochronę 1\n- W walce działają poniższe efekty (1 raz na umiejętność, maks. 3 razy na turę)\n· szansa na orła pierwszej monety umiejętności ataku jednostronnego, której jednostka jest głównym celem, maleje o połowę\n· na początku starcia szansa na orła wszystkich monet celu w pierwszym starciu maleje o połowę\n· jeśli w powyższych efektach moneta celu jest ujemna, dotyczy to szansy na reszkę\n- Na koniec tury maleje o 1
241. [Słowo kluczowe [BlueSand] — nazwa] 푸른 모래
   źródło: BattleKeywords.json :: dataList[id=BlueSand].name
   kontekst: identyfikator tagu w tekstach: `[BlueSand]`
   limit: do 40 znaków
   EN: Blue Sand
   PL: Błękitny Piasek
242. [Słowo kluczowe [BlueSand] — opis] - 합 패배 시, 자신의 침잠 횟수 1 증가 (턴당 3회)\n- 정신력이 있는 대상이면, 패닉 유형이 '푸른 모래'로 변경됨\n- 정신력이 없는 대상이면, 속도 최솟값, 최댓값 -1\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 푸른 모래 패닉 효과\n- 사기 저하 : 자신의 합 위력 -1, 속도 최솟값, 최댓값 -1\n- 패닉 : 자신의 합 위력 -2, 속도 최솟값, 최댓값 -1
   źródło: BattleKeywords.json :: dataList[id=BlueSand].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Clash Lose, gain +1 Sinking Count (3 times per turn)\n- SP Units: change their Panic Type to "Blue Sand"\n- Non-SP Units: Min & Max Speed -1\n- Turn End: Reduce 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types\n\n※ Blue Sand Panic Effects\n- Low Morale: Clash Power -1, Min & Max Speed -1\n- Panic: Clash Power -2, Min & Max Speed -1
   PL: - Przy przegranym starciu licznik Zatonięcia na sobie rośnie o 1 (maks. 3 razy na turę)\n- Jeśli cel ma Poczytalność, rodzaj paniki zmienia się na ‘Błękitny piasek’\n- Jeśli cel nie ma Poczytalności, min. i maks. szybkość -1\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić rodzaju paniki, działa efekt dla celów bez Poczytalności\n\n※ Panika od Błękitnego piasku\n- Niskie morale: własna siła starcia -1, min. i maks. szybkość -1\n- Panika: własna siła starcia -2, min. i maks. szybkość -1
243. [Słowo kluczowe [SheutFracture] — nazwa] 셰우트의 균열
   źródło: BattleKeywords.json :: dataList[id=SheutFracture].name
   kontekst: identyfikator tagu w tekstach: `[SheutFracture]`
   limit: do 40 znaków
   EN: Sheut Fracture
   PL: Pęknięcie Sheut
244. [Słowo kluczowe [SheutFracture] — opis] - 특수 침잠\n- 최댓값: 10\n- 수치 1당, 나태 속성, 우울 속성 스킬로 피격 시 받는 피해량 +1%\n- 수치가 최댓값에 도달하면 우울 취약 1 얻음(턴당 1회). 자신의 침잠 위력만큼 우울 피해를 받은 후 소멸 (침잠 횟수 1 감소)\n- 효과를 가진 채 사망하면 정신력이 가장 높은 아군 1명에게 수치의 절반만큼 부여 (소수점 버림)\n- 턴 시작 시 출전 인원 중 LCA 소속 인격이 없으면 소멸
   źródło: BattleKeywords.json :: dataList[id=SheutFracture].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Sinking\n- Max Stack: 10\n- For every Stack, take +1% more damage from Sloth and Gloom Skills\n- At max Stack, gain 1 Gloom Fragility (once per turn), take Gloom damage equal to Sinking Potency on self (lose 1 Sinking Count), then expires\n- If the unit that has this effect dies, transfer half of its Stack to its ally that has the highest SP (rounded down)\n- Turn Start: If there are no LCA Identities on the field, expires
   PL: - Specjalne Zatonięcie\n- Maks. wartość: 10\n- Za każdy punkt wartości obrażenia otrzymywane od umiejętności typu Lenistwo i Przygnębienie +1%\n- Po osiągnięciu maks. wartości zyskuje Podatność na Przygnębienie 1 (1 raz na turę). Otrzymuje obrażenia od Przygnębienia równe własnej mocy Zatonięcia, po czym efekt znika (licznik Zatonięcia -1)\n- Po śmierci z tym efektem nakłada połowę wartości na 1 sojusznika z najwyższą Poczytalnością (z zaokrągleniem w dół)\n- Znika, jeśli na początku tury w wystawionym składzie nie ma Tożsamości z LCA
245. [Słowo kluczowe [LCA_Bullet] — nazwa] LCA 균열탄
   źródło: BattleKeywords.json :: dataList[id=LCA_Bullet].name
   kontekst: identyfikator tagu w tekstach: `[LCA_Bullet]`
   limit: do 40 znaków
   EN: LCA Fracture Round
   PL: Nabój Pęknięcia LCA
246. [Słowo kluczowe [LCA_Bullet] — opis] - 특수 탄환\n- 최댓값 : 16\n- 특정 스킬 사용 시 소모\n- 탄환이 없을 때 공격이 취소됨
   źródło: BattleKeywords.json :: dataList[id=LCA_Bullet].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Capacity: 16\n- Spent by certain Skills\n- Some attacks cancel if lacking Ammo
   PL: - Specjalna Amunicja\n- Maks. wartość: 16\n- Zużywana przy użyciu określonych umiejętności\n- Bez Amunicji atak zostaje anulowany
247. [Słowo kluczowe [NiddleEGO] — nazwa] 바늘
   źródło: BattleKeywords.json :: dataList[id=NiddleEGO].name
   kontekst: identyfikator tagu w tekstach: `[NiddleEGO]`
   limit: do 40 znaków
   EN: Needle
   PL: Igła
248. [Słowo kluczowe [NiddleEGO] — opis] - 특수 출혈\n- 질투 피해를 받으면, 출혈 횟수 1 증가하고 이 효과 수치 1 감소\n- 턴 종료 시 출혈 1 얻고 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=NiddleEGO].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Bleed\n- When taking Envy damage, gain +1 Bleed Count and reduce this effect's Stack by 1\n- Turn End: Gain 1 Bleed and reduce this effect's Stack by 1
   PL: - Specjalne Krwawienie\n- Po otrzymaniu obrażeń od Zazdrości licznik Krwawienia rośnie o 1, a wartość tego efektu maleje o 1\n- Na koniec tury zyskuje Krwawienie 1, a wartość maleje o 1
249. [Słowo kluczowe [NiddleEGO] — podsumowanie] 출혈 횟수 증가
   źródło: BattleKeywords.json :: dataList[id=NiddleEGO].summary
   limit: do 120 znaków
   EN: Gain Bleed Count
   PL: Wzrost licznika Krwawienia
250. [Słowo kluczowe [IDMicroChip] — nazwa] 주민등록 마이크로칩
   źródło: BattleKeywords.json :: dataList[id=IDMicroChip].name
   kontekst: identyfikator tagu w tekstach: `[IDMicroChip]`
   limit: do 40 znaków
   EN: Resident Reg. Microchip
   PL: Mikroczip Meldunkowy
251. [Słowo kluczowe [IDMicroChip] — opis] - 최댓값: 2\n- 분노 속성, 질투 속성으로 피격 시 받는 피해량 +10%\n- 합 패배 시 화상 1 얻음 (턴당 최대 3회)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=IDMicroChip].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take +10% damage from Wrath and Envy Skills\n- On Clash Lose, gain 1 Burn (3 times per turn)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 2\n- Po ciosie typu Gniew lub Zazdrość otrzymywane obrażenia +10%\n- Przy przegranym starciu zyskuje Oparzenie 1 (maks. 3 razy na turę)\n- Na koniec tury -1
252. [Słowo kluczowe [ExtractCoin] — nazwa] 적출 코인
   źródło: BattleKeywords.json :: dataList[id=ExtractCoin].name
   kontekst: identyfikator tagu w tekstach: `[ExtractCoin]`
   limit: do 40 znaków
   EN: Excision Coin
   PL: Moneta Ekscyzji
253. [Słowo kluczowe [ExtractCoin] — opis] - 합 진행 시 파괴 불가 코인도 파괴 가능.\n- 합 패배 시 코인이 파괴되지 않음.\n- 공격 스킬에 해당 코인이 있으면, 피격 후 해당 코인으로 공격함.\n- 합 패배 시 파괴되지 않은 코인은 코인 위력이 1이 됨.
   źródło: BattleKeywords.json :: dataList[id=ExtractCoin].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin can destroy Unbreakable Coins in a Clash.\n- This coin does not break upon Clash Lose.\n- If an Attack Skill has this Coin, attack with this Coin after getting hit.\n- Upon Clash Lose, fix the Coin Power of the unbroken Coin to 1
   PL: - W starciu można zniszczyć także Niezniszczalną Monetę.\n- Przy przegranym starciu moneta nie zostaje zniszczona.\n- Jeśli umiejętność ataku ma tę monetę, po przyjęciu ciosu atakuje tą monetą.\n- Przy przegranym starciu moc monety niezniszczonych monet wynosi 1.
254. [Słowo kluczowe [ReinforcedTattooIshmael] — nazwa] 중지식 강화 문신
   źródło: BattleKeywords.json :: dataList[id=ReinforcedTattooIshmael].name
   kontekst: identyfikator tagu w tekstach: `[ReinforcedTattooIshmael]`
   limit: do 60 znaków
   EN: The Middle Styled Augmentation Tattoos
   PL: Wzmacniające Tatuaże Środkowego Palca
255. [Słowo kluczowe [ReinforcedTattooIshmael] — opis] - 최댓값: 10\n- 수치 5당 기본 스킬의 최종 위력 +1 (최대 2)\n- 수치 1당 질투 속성 스킬이나 타격 속성 스킬 피해량 +5% (최대 50%)
   źródło: BattleKeywords.json :: dataList[id=ReinforcedTattooIshmael].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Final Power +1 for Base Skills for every 5 Stack (max 2)\n- Envy Skills and Blunt Skills deal +5% damage for every Stack (max 50%)
   PL: - Maks. wartość: 10\n- Na 5 punktów wartości moc końcowa podstawowych umiejętności +1 (maks. 2)\n- Na punkt wartości obrażenia umiejętności typu Zazdrość lub Uderzenie +5% (maks. 50%)
256. [Słowo kluczowe [ResentmentIshmael] — nazwa] 중지 - 원한
   źródło: BattleKeywords.json :: dataList[id=ResentmentIshmael].name
   kontekst: identyfikator tagu w tekstach: `[ResentmentIshmael]`
   limit: do 40 znaków
   EN: The Middle - Grudge
   PL: Środkowy Palec - Uraza
257. [Słowo kluczowe [ResentmentIshmael] — opis] - 최댓값: 15\n- 앙갚음 대상에게 주는 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=ResentmentIshmael].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- If target has Vengeance Mark, deal +20% damage
   PL: - Maks. wartość: 15\n- Obrażenia zadawane Celowi Zemsty +20%
258. [Słowo kluczowe [HeatingWireIshmael] — nazwa] 열선
   źródło: BattleKeywords.json :: dataList[id=HeatingWireIshmael].name
   kontekst: identyfikator tagu w tekstach: `[HeatingWireIshmael]`
   limit: do 40 znaków
   EN: Thermal Blades
   PL: Rozgrzane Ostrza
259. [Słowo kluczowe [HeatingWireIshmael] — opis] - 최댓값: 2\n- 기본 스킬을 적중한 대상이 화상을 보유 중이면, 자신의 정신력 3 회복 (턴당 2회)\n- 특정 스킬 코인으로 출혈 부여 시 화상 부여\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=HeatingWireIshmael].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- If target hit by Base Skills has Burn, heal 3 SP (2 times per turn)\n- Inflict Burn when inflicting Bleed with certain Skill Coins\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 2\n- Trafiając podst. umiejętnością cel z Oparzeniem, odzyskuje 3 pkt Poczytalności (maks. 2 razy na turę)\n- Monety określonych umiejętności z Krwawieniem nakładają też Oparzenie\n- Na koniec tury -1
260. [Słowo kluczowe [LanternGregBigBird] — nazwa] 램프
   źródło: BattleKeywords.json :: dataList[id=LanternGregBigBird].name
   kontekst: identyfikator tagu w tekstach: `[LanternGregBigBird]`
   limit: do 40 znaków
   EN: Lamp
   PL: Lampa
261. [Słowo kluczowe [LanternGregBigBird] — opis] - 최댓값: 8\n- 턴 종료 시 다음 턴에 수치 2당 속박 1 얻음 (최대 4)\n- 턴 종료 시 수치가 최대고 적이 있으면, 수치를 전부 소모하고 다음 턴에 아래 효과 발동\n• 가장 왼쪽 슬롯이 도발치를 10만큼 얻음\n• 현재 체력이 가장 높은 적(본체)에게 현혹 3 부여
   źródło: BattleKeywords.json :: dataList[id=LanternGregBigBird].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 8\n- Turn End: Gain 1 Bind next turn for every 2 Stack (max 4)\n- Turn End: At max Stack, if there are enemies on the field, consume all Stack to activate the following effects next turn:\n• Gain +10 Aggro to the leftmost Slot\n• Inflict 3 Dazzle to the enemy(Core) with the most current HP
   PL: - Maks. wartość: 8\n- Na koniec tury za każde 2 punkty wartości zyskuje na następną turę Spętanie 1 (maks. 4)\n- Jeśli na koniec tury wartość jest maksymalna i są wrogowie, zużywa całą wartość, a w następnej turze działa, co następuje\n· Pierwszy od lewej slot zyskuje Prowokację 10\n· Nakłada Oczarowanie 3 na wroga (Korpus) z najwyższym obecnym HP
262. [Słowo kluczowe [LanternGregBigBird] — podsumowanie] 다음 턴에 속박 얻음
   źródło: BattleKeywords.json :: dataList[id=LanternGregBigBird].summary
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Słowo kluczowe [ObedienceGregBigBird] — nazwa] 숲의 파수꾼
   źródło: BattleKeywords.json :: dataList[id=ObedienceGregBigBird].name
   kontekst: identyfikator tagu w tekstach: `[ObedienceGregBigBird]`
   limit: do 40 znaków
   EN: Guardians of the Forest
   PL: Strażnicy Lasu
264. [Słowo kluczowe [ObedienceGregBigBird] — opis] 공격 시작 전 아래 효과 발동\n- 더하기 코인을 사용하는 스킬이면, 정신력 4 회복 (이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 공격 레벨 증가 2 얻음)\n- 빼기 코인을 사용하는 스킬이면, 정신력 8 감소 (이 효과로 정신력이 -40 미만이 되지 않음)\n- 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=ObedienceGregBigBird].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Before Attack, activate the following effects:\n- Plus Coin Skills heal 4 SP (if already at max SP, gain 2 Offense Level Up next turn)\n- Minus Coin Skills lose 8 SP (this effect cannot reduce the unit's SP below -40)\n- Lose this effect
   PL: Przed atakiem:\n- Umiejętność z monetami dodatnimi: odzyskuje 4 pkt Poczytalności (przy maks. Poczytalności zyskuje na następną turę Wzrost Poziomu Ataku 2)\n- Z monetami ujemnymi: traci 8 pkt Poczytalności (nie poniżej -40)\n- Efekt znika
265. [Słowo kluczowe [DelusionGregBigBird] — nazwa] 현혹
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird].name
   kontekst: identyfikator tagu w tekstach: `[DelusionGregBigBird]`
   limit: do 40 znaków
   EN: Dazzle
   PL: Oczarowanie
266. [Słowo kluczowe [DelusionGregBigBird] — opis] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n- 정신력이 없는 대상이면, 방어 레벨 -2\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 현혹 패닉 효과\n- 사기 저하 : 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 2 얻음\n- 패닉 : 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 4 얻음
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- SP Units: Change their Panic Type to "Dazzle"\n- Non-SP Units: Defense Level -2\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types\n\n※ Dazzle Panic-type Effects\n- Low Morale: Turn End: Gain 1 Bind and 2 Offense Level Down next turn\n- Panic: Turn End: Gain 1 Bind and 4 Offense Level Down next turn
   PL: - Za każdy punkt sumy Zatonięcia i Oparzenia obrażenia otrzymywane od podstawowych umiejętności ataku +0,5% (maks. 10%)\n- Jeśli cel ma Poczytalność, rodzaj paniki zmienia się na Oczarowanie\n- Jeśli cel nie ma Poczytalności, poziom obrony -2\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić rodzaju paniki, działa efekt dla celów bez Poczytalności\n\n※ Panika od Oczarowania\n- Niskie morale: na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 2\n- Panika: na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 4
267. [Słowo kluczowe [DelusionGregBigBird] — podsumowanie] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n정신력이 없는 대상이면, 방어 레벨 -2
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nSP Units: Change their Panic Type to "Dazzle"\nNon-SP Units: Defense Level -2
   PL: Na 1 Zatonięcia i Oparzenia razem: obrażenia od podst. umiejętności ataku +0,5% (maks. 10%)\nZ Poczytalnością: panika zmienia się na Oczarowanie\nBez Poczytalności: poziom obrony -2
268. [Słowo kluczowe [DelusionGregBigBird_Main] — nazwa] 현혹
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Main].name
   kontekst: identyfikator tagu w tekstach: `[DelusionGregBigBird_Main]`
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Słowo kluczowe [DelusionGregBigBird_Main] — opis] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Main].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- SP Units: Change their Panic Type to "Dazzle"\n- Turn End: Lose 1 Stack
   PL: - Na 1 Zatonięcia i Oparzenia razem: obrażenia od podst. umiejętności ataku +0,5% (maks. 10%)\n- Z Poczytalnością: panika zmienia się na Oczarowanie\n- Na koniec tury maleje o 1
270. [Słowo kluczowe [DelusionGregBigBird_Main] — podsumowanie] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n패닉 유형이 현혹으로 변경됨
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Main].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nChange Panic Type to "Dazzle"
   PL: Na 1 Zatonięcia i Oparzenia razem: obrażenia od podst. umiejętności ataku +0,5% (maks. 10%)\nPanika zmienia się na Oczarowanie
271. [Słowo kluczowe [DelusionGregBigBird_Sub] — nazwa] 현혹
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Sub].name
   kontekst: identyfikator tagu w tekstach: `[DelusionGregBigBird_Sub]`
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Słowo kluczowe [DelusionGregBigBird_Sub] — opis] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 없는 대상이면, 방어 레벨 -2\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Sub].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- Non-SP Units: Defense Level -2\n- Turn End: Lose 1 Stack
   PL: - Na 1 Zatonięcia i Oparzenia razem: obrażenia od podst. umiejętności ataku +0,5% (maks. 10%)\n- Jeśli cel nie ma Poczytalności, poziom obrony -2\n- Na koniec tury maleje o 1
273. [Słowo kluczowe [DelusionGregBigBird_Sub] — podsumowanie] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n방어 레벨 -2
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Sub].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nDefense Level -2
   PL: Na 1 Zatonięcia i Oparzenia razem: obrażenia od podst. umiejętności ataku +0,5% (maks. 10%)\nPoziom obrony -2
274. [Słowo kluczowe [DelusionGregBigBird_LowMorale] — nazwa] 현혹
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DelusionGregBigBird_LowMorale]`
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Słowo kluczowe [DelusionGregBigBird_LowMorale] — opis] - 사기 저하\n- 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 2 얻음
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn End: Gain 1 Bind and 2 Offense Level Down next turn
   PL: - Niskie morale\n- Na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 2
276. [Słowo kluczowe [DelusionGregBigBird_LowMorale] — podsumowanie] 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 2 얻음
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_LowMorale].summary
   limit: do 120 znaków
   EN: Turn End: Gain 1 Bind and 2 Offense Level Down next turn
   PL: Na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 2
277. [Słowo kluczowe [DelusionGregBigBird_Panic] — nazwa] 현혹
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DelusionGregBigBird_Panic]`
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Słowo kluczowe [DelusionGregBigBird_Panic] — opis] - 패닉\n- 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 4 얻음
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn End: Gain 1 Bind and 4 Offense Level Down next turn
   PL: - Panika\n- Na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 4
279. [Słowo kluczowe [DelusionGregBigBird_Panic] — podsumowanie] 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 4 얻음
   źródło: BattleKeywords.json :: dataList[id=DelusionGregBigBird_Panic].summary
   limit: do 120 znaków
   EN: Turn End: Gain 1 Bind and 4 Offense Level Down next turn
   PL: Na koniec tury zyskuje na następną turę Spętanie 1 i Spadek Poziomu Ataku 4
280. [Słowo kluczowe [LittleFingerID] — nazwa] 월하청도
   źródło: BattleKeywords.json :: dataList[id=LittleFingerID].name
   kontekst: identyfikator tagu w tekstach: `[LittleFingerID]`
   limit: do 40 znaków
   EN: Moonlit Azure Blade
   PL: Lazurowe Ostrze w Blasku Księżyca
281. [Słowo kluczowe [LittleFingerID] — opis] - 최댓값 : 20\n- 턴 시작시 수치 1당 보호막 2 얻음\n- 수치 1당 크리티컬 피해량 +1%
   źródło: BattleKeywords.json :: dataList[id=LittleFingerID].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Turn Start: Gain 2 Shield for every Stack\n- Deal +1% damage on Critical Hit for every Stack
   PL: - Maks. wartość: 20\n- Na początku tury za każdy punkt wartości zyskuje 2 pkt Tarczy\n- Za każdy punkt wartości obrażenia krytyczne +1%
282. [Słowo kluczowe [IndexPrescriptYi_0] — nazwa] 지령[단말기] I
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptYi_0]`
   limit: do 40 znaków
   EN: Prescript: [Device] I
   PL: Nakaz [Urządzenie] I
283. [Słowo kluczowe [IndexPrescriptYi_0] — opis] 지령 표식이 새겨진 스킬을 사용하거나 적중한다.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_0].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a Skill marked with Mark of the Prescript or hit a target with a marked Skill.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Użyj umiejętności ze Znakiem Nakazu lub traf nią.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
284. [Słowo kluczowe [IndexPrescriptYi_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_0].flavor
   limit: do 220 znaków
   EN: The Prescripts are delivered by many means, their medium determined with finality akin to divine prophecy. Those who receive them hold no power over how they arrive.
   PL: Nakazy docierają w rozmaitej postaci. W jakiej przyjdzie ci otrzymać Nakaz, nie wybierasz: zostaje to rozstrzygnięte za ciebie, jednostronnie, niczym w wyroczni.
285. [Słowo kluczowe [IndexPrescriptYi_1] — nazwa] 지령[단말기] II
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptYi_1]`
   limit: do 40 znaków
   EN: Prescript: [Device] II
   PL: Nakaz [Urządzenie] II
286. [Słowo kluczowe [IndexPrescriptYi_1] — opis] 지령 표식이 새겨진 스킬이 적중한다.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with a Skill marked with Mark of the Prescript.\n\n- Turn Start: Gain this effect if this unit has Unlock - I\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf umiejętnością ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
287. [Słowo kluczowe [IndexPrescriptYi_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_1].flavor
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Słowo kluczowe [IndexPrescriptYi_2] — nazwa] 지령[단말기] III
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptYi_2]`
   limit: do 40 znaków
   EN: Prescript: [Device] III
   PL: Nakaz [Urządzenie] III
289. [Słowo kluczowe [IndexPrescriptYi_2] — opis] 대행 [헤르메스]를 얻는다. 대행 [헤르메스]가 9가 될 때까지 이 지령을 반복한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Procuration [Hermes]. Repeat this Prescript until Procuration [Hermes] reaches 9 Stacks.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Zdobądź Pełnomocnictwo [Hermes]. Powtarzaj ten Nakaz, aż Pełnomocnictwo [Hermes] osiągnie 9.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
290. [Słowo kluczowe [IndexPrescriptYi_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_2].flavor
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Słowo kluczowe [IndexPrescriptYi_3] — nazwa] 지령[단말기] IV
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptYi_3]`
   limit: do 40 znaków
   EN: Prescript: [Device] IV
   PL: Nakaz [Urządzenie] IV
292. [Słowo kluczowe [IndexPrescriptYi_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
293. [Słowo kluczowe [IndexPrescriptYi_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords.json :: dataList[id=IndexPrescriptYi_3].flavor
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Słowo kluczowe [StackYisangSpecialSkill] — nazwa] 대행 [헤르메스]
   źródło: BattleKeywords.json :: dataList[id=StackYisangSpecialSkill].name
   kontekst: identyfikator tagu w tekstach: `[StackYisangSpecialSkill]`
   limit: do 40 znaków
   EN: Procuration [Hermes]
   PL: Pełnomocnictwo [Hermes]
295. [Słowo kluczowe [StackYisangSpecialSkill] — opis] - 턴 시작 시 수치가 9면 강력한 스킬을 사용 가능\n- 한 턴에 (해금 단계+2)만큼 획득 가능\n- 최댓값 : 9\n· 해금 - II 미만이면 최대 8까지만 획득 가능
   źródło: BattleKeywords.json :: dataList[id=StackYisangSpecialSkill].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: At 9 Stack, a powerful Skill becomes available\n- Can be gained up to (Unlock stage + 2) Stack per turn\n- Max Stack: 9\n· At below Unlock - II, this effect's maximum Stack is limited to 8
   PL: - Jeśli na początku tury wartość wynosi 9, można użyć potężnej umiejętności\n- W jednej turze można zyskać tyle, ile wynosi (stadium Odblokowania+2)\n- Maks. wartość: 9\n· Poniżej Odblokowania - II można zyskać najwyżej do 8
296. [Słowo kluczowe [Shin_IndexFingerYisang] — nazwa] 신(心) - 운명
   źródło: BattleKeywords.json :: dataList[id=Shin_IndexFingerYisang].name
   kontekst: identyfikator tagu w tekstach: `[Shin_IndexFingerYisang]`
   limit: do 40 znaków
   EN: Shin (心) - Fate
   PL: Shin - Przeznaczenie
297. [Słowo kluczowe [Shin_IndexFingerYisang] — opis] - 속도 최솟값, 최댓값 1 증가\n- 기본 스킬로 획득하는 호흡 위력과 횟수 +1\n- 자신의 정신력이 대상보다 높으면, 정신력 차이 3당 피해량 +1%\n(최대 15%, 정신력이 없으면 정신력 0으로 계산)
   źródło: BattleKeywords.json :: dataList[id=Shin_IndexFingerYisang].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Gain +1 more Poise Potency and Count from Base Skills\n- If this unit's SP is higher than the target's, deal +1% damage for every 3 SP difference (max 15%; Non-SP Units are considered to be at 0 SP)
   PL: - Min. i maks. szybkość +1\n- Moc i licznik Oddechu zyskiwane z podstawowych umiejętności +1\n- Jeśli własna Poczytalność jest wyższa niż celu, za każde 3 pkt różnicy Poczytalności obrażenia +1%\n(maks. 15%, brak Poczytalności liczy się jako 0)
298. [Słowo kluczowe [BurningWoundYisangMask] — nazwa] 상처를 가린 가면
   źródło: BattleKeywords.json :: dataList[id=BurningWoundYisangMask].name
   kontekst: identyfikator tagu w tekstach: `[BurningWoundYisangMask]`
   limit: do 40 znaków
   EN: Wound-casing Mask
   PL: Maska Kryjąca Rany
299. [Słowo kluczowe [BurningWoundYisangMask] — opis] - 공격 레벨 +2, 방어 레벨 -2\n- 일방 공격으로 받는 피해량 -10%
   źródło: BattleKeywords.json :: dataList[id=BurningWoundYisangMask].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2, Defense Level -2\n- Take -10% damage from Unopposed Attacks
   PL: - Poziom ataku +2, poziom obrony -2\n- Obrażenia otrzymywane z ataków jednostronnych -10%
300. [Słowo kluczowe [BurningWoundYisang] — nazwa] 이글거리는 상처
   źródło: BattleKeywords.json :: dataList[id=BurningWoundYisang].name
   kontekst: identyfikator tagu w tekstach: `[BurningWoundYisang]`
   limit: do 40 znaków
   EN: Sizzling Wound
   PL: Skwiercząca Rana
301. [Słowo kluczowe [BurningWoundYisang] — opis] - 공격 레벨 +3, 방어 레벨 -3\n- 일방 공격으로 받는 피해량 -25%\n- 턴 시작 시 화상 1, 출혈 1 얻음\n- 기본 공격 스킬의 파괴 불가 코인 피해량 +15%
   źródło: BattleKeywords.json :: dataList[id=BurningWoundYisang].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3, Defense Level -3\n- Take -25% damage from Unopposed Attacks\n- Turn Start: Gain 1 Burn and 1 Bleed\n- Deal +15% damage with Base Attack Skill's Unbreakable Coins
   PL: - Poziom ataku +3, poziom obrony -3\n- Obrażenia otrzymywane z ataków jednostronnych -25%\n- Na początku tury zyskuje Oparzenie 1 i Krwawienie 1\n- Obrażenia Niezniszczalnych Monet podstawowych umiejętności ataku +15%
302. [Słowo kluczowe [BlackNightmareYisang] — nazwa] 지령 탐닉
   źródło: BattleKeywords.json :: dataList[id=BlackNightmareYisang].name
   kontekst: identyfikator tagu w tekstach: `[BlackNightmareYisang]`
   limit: do 40 znaków
   EN: Indulgence in Prescripts
   PL: Pogrążenie w Nakazach
303. [Słowo kluczowe [BlackNightmareYisang] — opis] - 속도 최솟값, 최댓값 5 증가\n- ‘Furioso-Replica’에 다음 효과 적용\n· 적중 시 부여하는 침잠 위력 +1, 획득하는 호흡 위력 +1\n· 적중 시 침잠 횟수 3 증가 (대상별 1회)\n· 피해량 +30%\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=BlackNightmareYisang].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +5\n- Apply the following effects to 'Furioso-Replica':\n· On Hit, inflict +1 more Sinking Potency and gain +1 more Poise Potency\n· On Hit, inflict +3 Sinking Count (once per target)\n· Deal +30% damage\n- Expires at Turn End
   PL: - Min. i maks. szybkość +5\n- ‘Furioso-Replica’ otrzymuje następujące efekty\n· Nakładana przy trafieniu moc Zatonięcia +1, zyskiwana moc Oddechu +1\n· Przy trafieniu licznik Zatonięcia rośnie o 3 (1 raz na cel)\n· Obrażenia +30%\n- Znika na koniec tury
304. [Słowo kluczowe [YisangWeapon01Hatchet] — nazwa] 손도끼로 갈비뼈를 찍어 내릴 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon01Hatchet].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon01Hatchet]`
   limit: do 70 znaków
   EN: When hacking through the ribs with a hatchet...
   PL: Gdy toporkiem trzeba rąbać żebra…
305. [Słowo kluczowe [YisangWeapon01Hatchet] — opis] - 이 코인의 피해는 타격 속성 피해로 적용됨\n- 파괴되지 않고 적중 시 호흡 2 얻음
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon01Hatchet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Blunt damage\n- On Hit without Cracking, gain 2 Poise
   PL: - Obrażenia tej monety liczą się jako obrażenia od Uderzenia\n- Przy trafieniu całą monetą zyskuje Oddech 2
306. [Słowo kluczowe [YisangWeapon02Stiletto] — nazwa] 스틸레토로 허파를 꿰뚫을 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon02Stiletto].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon02Stiletto]`
   limit: do 70 znaków
   EN: When penetrating the lungs with a stiletto...
   PL: Gdy sztyletem trzeba przebić płuco…
307. [Słowo kluczowe [YisangWeapon02Stiletto] — opis] - 이 코인의 피해는 관통 속성 피해로 적용됨\n- 파괴되지 않고 적중 시 침잠 2 부여
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon02Stiletto].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Pierce damage\n- On Hit without Cracking, inflict 2 Sinking
   PL: - Obrażenia tej monety liczą się jako obrażenia od Przebicia\n- Przy trafieniu całą monetą nakłada Zatonięcie 2
308. [Słowo kluczowe [YisangWeapon03Greatsword] — nazwa] 바스타드 소드로 어깨와 머리를 짓이길 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon03Greatsword].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon03Greatsword]`
   limit: do 100 znaków
   EN: When cleaving through the shoulder and the skull with a bastard sword...
   PL: Gdy półtorakiem trzeba zmiażdżyć bark i głowę…
309. [Słowo kluczowe [YisangWeapon03Greatsword] — opis] - 이 코인의 피해는 참격 속성 피해로 적용됨\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시 다음 턴에 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon03Greatsword].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Slash damage\n- This Coin deals +5% damage\n- On Hit without Cracking, gain 1 Offense Level Up next turn (2 times per turn)
   PL: - Obrażenia tej monety to obrażenia od Cięcia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą w następnej turze zyskuje Wzrost Poziomu Ataku 1 (maks. 2 razy na turę)
310. [Słowo kluczowe [YisangWeapon04Rapier] — nazwa] 레이피어로 몸에 10개 이상의 구멍을 내야할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon04Rapier].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon04Rapier]`
   limit: do 80 znaków
   EN: When punching 10 or more holes in the torso with a rapier...
   PL: Gdy rapierem trzeba zrobić w ciele co najmniej 10 dziur…
311. [Słowo kluczowe [YisangWeapon04Rapier] — opis] - 이 코인의 피해는 관통 속성 피해로 적용됨\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시 다음 턴에 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon04Rapier].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Pierce damage\n- This Coin deals +5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down next turn (2 times per turn)
   PL: - Obrażenia tej monety liczą się jako obrażenia od Przebicia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą nakłada na następną turę Spadek Poziomu Obrony 1 (maks. 2 razy na turę)
312. [Słowo kluczowe [YisangWeapon05Sledgehammer] — nazwa] 망치로 뒤통수를 으깨야 할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon05Sledgehammer].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon05Sledgehammer]`
   limit: do 80 znaków
   EN: When caving in the back of the skull with a hammer...
   PL: Gdy młotem trzeba rozbić potylicę…
313. [Słowo kluczowe [YisangWeapon05Sledgehammer] — opis] - 이 코인의 피해는 타격 속성 피해로 적용됨\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시 3만큼 흐트러짐 손상
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon05Sledgehammer].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Obrażenia tej monety liczą się jako obrażenia od Uderzenia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą zadaje 3 pkt obrażeń przełamania
314. [Słowo kluczowe [YisangWeapon06Ultragreatsword] — nazwa] 커다란 검으로 몸통을 갈라야 할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon06Ultragreatsword].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon06Ultragreatsword]`
   limit: do 60 znaków
   EN: When rending the body with a great sword...
   PL: Gdy wielkim mieczem trzeba rozpłatać tułów…
315. [Słowo kluczowe [YisangWeapon06Ultragreatsword] — opis] - 이 코인의 피해는 참격 속성 피해로 적용됨\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시 다음 턴까지 참격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon06Ultragreatsword].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Slash damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Slash Fragility until next turn (2 times per turn)
   PL: - Obrażenia tej monety liczą się jako obrażenia od Cięcia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Cięcie 1 (maks. 2 razy na turę)
316. [Słowo kluczowe [YisangWeapon07Lance] — nazwa] 랜스로 20인치의 구멍을 내야 할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon07Lance].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon07Lance]`
   limit: do 60 znaków
   EN: When boring a 20-inch hole with a lance...
   PL: Gdy lancą trzeba wybić 20-calową dziurę…
317. [Słowo kluczowe [YisangWeapon07Lance] — opis] - 이 코인의 피해는 관통 속성 피해로 적용됨\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시 다음 턴까지 관통 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon07Lance].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Pierce damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility until next turn (2 times per turn)
   PL: - Obrażenia tej monety liczą się jako obrażenia od Przebicia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Przebicie 1 (maks. 2 razy na turę)
318. [Słowo kluczowe [YisangWeapon08Chain] — nazwa] 채찍으로 살점을 만 갈래 떼어내야 할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon08Chain].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon08Chain]`
   limit: do 80 znaków
   EN: When ripping the flesh to ten thousand strips with a whip...
   PL: Gdy biczem trzeba poszarpać ciało na dziesięć tysięcy strzępów…
319. [Słowo kluczowe [YisangWeapon08Chain] — opis] - 이 코인의 피해는 타격 속성 피해로 적용됨\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시 다음 턴까지 타격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon08Chain].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Blunt damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility until next turn (2 times per turn)
   PL: - Obrażenia tej monety to obrażenia od Uderzenia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Uderzenie 1 (maks. 2 razy na turę)
320. [Słowo kluczowe [YisangWeapon09Scythe] — nazwa] 낫으로… 누군가처럼 공간을 따라 베어내야 할 때는…
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon09Scythe].name
   kontekst: identyfikator tagu w tekstach: `[YisangWeapon09Scythe]`
   limit: do 110 znaków
   EN: When lacerating through space itself with a scythe, like a certain someone...
   PL: Gdy kosą… trzeba ciąć wzdłuż samej przestrzeni, jak pewna osoba…
321. [Słowo kluczowe [YisangWeapon09Scythe] — opis] - 이 코인의 피해는 참격 속성 피해로 적용됨\n- 해당 코인의 피해량 +30%\n- 파괴되지 않고 적중 시 반드시 크리티컬로 적중
   źródło: BattleKeywords.json :: dataList[id=YisangWeapon09Scythe].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This Coin deals Slash damage\n- This Coin deals +30% damage\n- On Hit without Cracking, it hits a guaranteed Crit
   PL: - Obrażenia tej monety liczą się jako obrażenia od Cięcia\n- Obrażenia tej monety +30%\n- Przy trafieniu całą monetą zawsze trafia krytycznie
322. [Słowo kluczowe [SatisfyingEsteemNeeds] — nazwa] 인정 욕구 충족
   źródło: BattleKeywords.json :: dataList[id=SatisfyingEsteemNeeds].name
   kontekst: identyfikator tagu w tekstach: `[SatisfyingEsteemNeeds]`
   limit: do 50 znaków
   EN: Desire for Acknowledgement Sated
   PL: Zaspokojona Potrzeba Uznania
323. [Słowo kluczowe [SatisfyingEsteemNeeds] — opis] - 지령 표식 스킬의 피해량 +7.5%\n- 지령 대상에게 가하는 피해량 +7.5%
   źródło: BattleKeywords.json :: dataList[id=SatisfyingEsteemNeeds].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +7.5% damage with Skills marked with Mark of the Prescript\n- Deal +7.5% damage against The Prescript's Targets
   PL: - Obrażenia umiejętności ze Znakiem Nakazu +7,5%\n- Obrażenia zadawane celowi Nakazu +7,5%
324. [Słowo kluczowe [ThatIsRhythm] — nazwa] 리듬
   źródło: BattleKeywords.json :: dataList[id=ThatIsRhythm].name
   kontekst: identyfikator tagu w tekstach: `[ThatIsRhythm]`
   limit: do 40 znaków
   EN: Rhythm
   PL: Rytm
325. [Słowo kluczowe [ThatIsRhythm] — opis] - 최댓값: 5\n- 수치 1당, 가하는 피해량 +2% (최대 10%)\n- 수치 1당, 공격 레벨 +1 (최대 5)\n- 수치 1당, 방어 레벨 -1 (최대 -5)\n- 턴 종료 시 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=ThatIsRhythm].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Deal +2% damage for every Stack (max 10%)\n- Offense Level +1 for every Stack (max 5)\n- Defense Level -1 for every Stack (max -5)\n- Turn End: This effect expires
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości zadawane obrażenia +2% (maks. 10%)\n- Za każdy punkt wartości poziom ataku +1 (maks. 5)\n- Za każdy punkt wartości poziom obrony -1 (maks. -5)\n- Efekt znika na koniec tury
326. [Słowo kluczowe [MeursaultBeeSpore] — nazwa] 포자
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeSpore].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBeeSpore]`
   limit: do 40 znaków
   EN: Spore
   PL: Zarodniki
327. [Słowo kluczowe [MeursaultBeeSpore] — opis] - 최댓값: 15\n- 턴 종료 시 수치 5당 화상 횟수 1 증가\n- 다음 턴에 속박 1 얻음
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeSpore].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- Turn End: Gain +1 Burn Count for every 5 Stack\n- Gain 1 Bind next turn
   PL: - Maks. wartość: 15\n- Na koniec tury na 5 wartości licznik Oparzenia +1\n- W następnej turze zyskuje Spętanie 1
328. [Słowo kluczowe [MeursaultWorkerBee] — nazwa] 충성 페로몬
   źródło: BattleKeywords.json :: dataList[id=MeursaultWorkerBee].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultWorkerBee]`
   limit: do 40 znaków
   EN: Loyalty Pheromone
   PL: Feromon Lojalności
329. [Słowo kluczowe [MeursaultWorkerBee] — opis] - 최댓값: 3\n- 수치에 따라 턴 종료시 다음 턴에 아래 효과를 얻음\n1 ~ : 보호 1\n2 ~ : 신속 1\n3: 합 위력 증가 1
   źródło: BattleKeywords.json :: dataList[id=MeursaultWorkerBee].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain the following effects next turn based on Stack at Turn End:\n1+ Stack: 1 Protection\n2+ Stack: 1 Haste\n3 Stack: 1 Clash Power Up
   PL: - Maks. wartość: 3\n- Zależnie od wartości na koniec tury zyskuje na następną turę poniższe efekty\n1 ~ : Ochrona 1\n2 ~ : Przyspieszenie 1\n3: Wzrost Siły Starcia 1
330. [Słowo kluczowe [MeursaultSporeBulletLong] — nazwa] 포자탄[기본]
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletLong].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultSporeBulletLong]`
   limit: do 40 znaków
   EN: Spore Round [Base]
   PL: Nabój z Zarodnikami [Zwykły]
331. [Słowo kluczowe [MeursaultSporeBulletLong] — opis] - 특수 탄환\n- 최댓값: 10\n- 특정 스킬 사용 시 소모\n- 소모 시 수치가 부족한 경우, 공격이 취소됨\n- 소모하여 적중시 대상에게 포자 2 부여
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletLong].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Stack: 10\n- Spent when using certain Skills\n- Some attacks cancel if lacking Ammo\n- When spent, inflict 2 Spore on target On Hit
   PL: - Specjalna Amunicja\n- Maks. wartość: 10\n- Zużywana przez określone umiejętności\n- Przy braku wartości atak zostaje anulowany\n- Zużyta przy trafieniu nakłada Zarodniki 2
332. [Słowo kluczowe [MeursaultSporeBulletShort] — nazwa] 포자탄[산탄]
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletShort].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultSporeBulletShort]`
   limit: do 40 znaków
   EN: Spore Round [Buckshot]
   PL: Nabój z Zarodnikami [Śrut]
333. [Słowo kluczowe [MeursaultSporeBulletShort] — opis] - 특수 탄환\n- 최댓값: 6\n- 특정 스킬 사용 시 소모\n- 소모 시 수치가 부족한 경우, 공격이 취소됨\n- 소모하여 적중시 대상에게 포자 3 부여
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletShort].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Stack: 6\n- Spent when using certain Skills\n- Some attacks cancel if lacking Ammo\n- When spent, inflict 3 Spore on target On Hit
   PL: - Specjalna Amunicja\n- Maks. wartość: 6\n- Zużywana przez określone umiejętności\n- Przy braku wartości atak zostaje anulowany\n- Zużyta przy trafieniu nakłada Zarodniki 3
334. [Słowo kluczowe [MeursaultSporeBulletReloading] — nazwa] 재장전[포자보충]
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletReloading].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultSporeBulletReloading]`
   limit: do 40 znaków
   EN: Reload [Germination]
   PL: Przeładowanie [Uzupełnienie Zarodników]
335. [Słowo kluczowe [MeursaultSporeBulletReloading] — opis] - 포자탄(특수 탄환)에 적용되는 효과\n- 정신력을 ((16 - 보유한 포자탄의 합) / 2)만큼 소모하여, 보유한 포자탄[기본], 포자탄[산탄]을 각각 0으로 만들고, 최댓값만큼 얻음 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=MeursaultSporeBulletReloading].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Effect applied to Spore Round (Unique Ammo)\n- Consume ((16 - sum of Spore Round) / 2) SP(rounded down), reset both Spore Round [Base] and Spore Round [Buckshot] to 0 Stacks, and gain them up to max Stacks
   PL: - Efekt dotyczący nabojów z zarodnikami (specjalnej Amunicji)\n- Traci ((16 - suma posiadanych nabojów z zarodnikami) / 2) pkt Poczytalności, sprowadza posiadane naboje z zarodnikami [Zwykłe] i [Śrut] do 0 i zyskuje ich maks. wartość (z zaokrągleniem w dół)
336. [Słowo kluczowe [MeursaultBeeGunLong] — nazwa] 호넷[라이플]
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeGunLong].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBeeGunLong]`
   limit: do 40 znaków
   EN: Hornet [Rifle]
   PL: Hornet [Karabin]
337. [Słowo kluczowe [MeursaultBeeGunLong] — opis] 현재 모드: 호넷[라이플]
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeGunLong].desc
   limit: do 120 znaków
   EN: Current Mode: Hornet [Rifle]
   PL: Obecny tryb: Hornet [Karabin]
338. [Słowo kluczowe [MeursaultBeeGunShort] — nazwa] 호넷[샷건]
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeGunShort].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBeeGunShort]`
   limit: do 40 znaków
   EN: Hornet [Shotgun]
   PL: Hornet [Strzelba]
339. [Słowo kluczowe [MeursaultBeeGunShort] — opis] 현재 모드: 호넷[샷건]
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeGunShort].desc
   limit: do 120 znaków
   EN: Current Mode: Hornet [Shotgun]
   PL: Obecny tryb: Hornet [Strzelba]
340. [Słowo kluczowe [MeursaultBeeGunShort] — tekst klimatyczny] 라이플이라는 형태에 얽매이지 않고, 호넷이 가지는 본질 그 자체를 들여다본다. \nepoché
   źródło: BattleKeywords.json :: dataList[id=MeursaultBeeGunShort].flavor
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Instead of deferring the definition to its rifle-form, gaze into the core essence of "Hornet."\nepoché
   PL: Nie dać się spętać formie karabinu i wejrzeć w samą istotę tego, czym jest Hornet. \nepoché
341. [Słowo kluczowe [BulletGodok] — nazwa] 탄환 - 고독
   źródło: BattleKeywords.json :: dataList[id=BulletGodok].name
   kontekst: identyfikator tagu w tekstach: `[BulletGodok]`
   limit: do 40 znaków
   EN: Bullet - Solitude
   PL: Nabój - Samotność
342. [Słowo kluczowe [BulletGodok] — opis] - 특수 탄환\n- 최댓값 : 6\n특정 스킬 사용시 탄환이 소모됨\n\n- 이 탄환은 외부 효과로 얻거나 값이 증가할 수 없음
   źródło: BattleKeywords.json :: dataList[id=BulletGodok].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Capacity: 6\nSpent when using certain Skills\n\n- This Ammo's count cannot be gained or lost due to external effects
   PL: - Specjalna Amunicja\n- Maks. wartość: 6\nZużywana przez określone umiejętności\n\n- Tej Amunicji nie można zyskać ani zwiększyć jej wartości efektami z zewnątrz
343. [Słowo kluczowe [AlriuneEGOThey] — nazwa] 잔향
   źródło: BattleKeywords.json :: dataList[id=AlriuneEGOThey].name
   kontekst: identyfikator tagu w tekstach: `[AlriuneEGOThey]`
   limit: do 40 znaków
   EN: Faint Aroma
   PL: Ulotna Woń
344. [Słowo kluczowe [AlriuneEGOThey] — opis] - 최댓값 : 30\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여  (환상체의 경우, 부위로 판정)\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=AlriuneEGOThey].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Gain 1 Stack if this unit takes Sinking damage\n- Upon Tremor Burst, apply 1~2 Faint Aroma on 3 other random allies (for Abnormalities, the Part)\n- At max Stack, gain 2 Tremor and trigger Tremor Burst on self; then, take Gloom damage equal to Sinking on self and lose all Faint Aroma. Cannot gain Faint Aroma for the rest of the turn.\n- If this unit is killed, inflict (remaining Faint Aroma on this unit / 2) Faint Aroma randomly between this unit's allies (rounded down)
   PL: - Maks. wartość: 30\n- Po otrzymaniu obrażeń od Zatonięcia wartość rośnie o 1\n- Przy Wybuchu Drżenia nakłada Ulotną woń 1 ~ 2 na 3 losowych sojuszników poza sobą (u Anomalii: liczone według części)\n- Przy maks. wartości zyskuje Drżenie 2 i następuje Wybuch Drżenia, otrzymuje obrażenia od Przygnębienia równe własnemu Zatonięciu, a Ulotna woń znika. Przez tę turę nie można zyskać Ulotnej woni\n- Po śmierci rozdziela losowo między sojuszników połowę wartości własnej Ulotnej woni (z zaokrągleniem w dół)
345. [Słowo kluczowe [AlriuneEGOWe] — nazwa] 꽃잎
   źródło: BattleKeywords.json :: dataList[id=AlriuneEGOWe].name
   kontekst: identyfikator tagu w tekstach: `[AlriuneEGOWe]`
   limit: do 40 znaków
   EN: Petals
   PL: Płatki
346. [Słowo kluczowe [AlriuneEGOWe] — opis] - 최댓값 : 30\n- 수치 10당 공격 레벨 +1\n- 턴당 최대 15까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=AlriuneEGOWe].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Offense Level +1 for every 10 Stack\n- Can be gained up to 15 Stacks per turn
   PL: - Maks. wartość: 30\n- Za każde 10 punktów wartości poziom ataku +1\n- Na turę można zyskać maks. 15
347. [Słowo kluczowe [GodokPanicType] — nazwa] 고독
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType].name
   kontekst: identyfikator tagu w tekstach: `[GodokPanicType]`
   limit: do 40 znaków
   EN: Solitude
   PL: Samotność
348. [Słowo kluczowe [GodokPanicType] — opis] - 우울 속성 스킬로 받는 피해 +10%\n- 정신력이 있는 대상이면, 패닉 유형이 ‘고독’으로 변경됨\n- 정신력이 없는 대상이면, 턴 종료시 침잠 횟수 2 증가\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n※ 고독 패닉 효과\n- 사기 저하 : 턴 종료시 침잠 횟수 2 증가\n- 패닉 : 턴 종료시 침잠 횟수 3 증가
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Gloom Skills\n- SP Units: Change their Panic Type to 'Solitude'\n- Non-SP Units: Gain +2 Sinking Count at Turn End\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but cannot change their Panic Types\n\n※ Solitude Panic Effect:\n- Low Morale: Gain +2 Sinking Count at Turn End\n- Panic: Gain +3 Sinking Count at Turn End
   PL: - Obrażenia otrzymywane od umiejętności typu Przygnębienie +10%\n- Jeśli cel ma Poczytalność, rodzaj paniki zmienia się na ‘Samotność’\n- Jeśli cel nie ma Poczytalności, na koniec tury licznik Zatonięcia rośnie o 2\n\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić rodzaju paniki, działa efekt dla celów bez Poczytalności\n※ Panika od Samotności\n- Niskie morale: na koniec tury licznik Zatonięcia rośnie o 2\n- Panika: na koniec tury licznik Zatonięcia rośnie o 3
349. [Słowo kluczowe [Godok_Lowmorale] — nazwa] 고독
   źródło: BattleKeywords.json :: dataList[id=Godok_Lowmorale].name
   kontekst: identyfikator tagu w tekstach: `[Godok_Lowmorale]`
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Słowo kluczowe [Godok_Lowmorale] — opis] - 사기저하\n- 턴 종료시 침잠 횟수 2 증가
   źródło: BattleKeywords.json :: dataList[id=Godok_Lowmorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn End: Gain +2 Sinking Count
   PL: - Niskie morale\n- Na koniec tury licznik Zatonięcia rośnie o 2
351. [Słowo kluczowe [Godok_Panic] — nazwa] 고독
   źródło: BattleKeywords.json :: dataList[id=Godok_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Godok_Panic]`
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Słowo kluczowe [Godok_Panic] — opis] - 패닉\n- 턴 종료시 침잠 횟수 3 증가
   źródło: BattleKeywords.json :: dataList[id=Godok_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn End: Gain +3 Sinking Count
   PL: - Panika\n- Na koniec tury licznik Zatonięcia rośnie o 3
353. [Słowo kluczowe [GodokPanicType_Sub] — nazwa] 고독
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType_Sub].name
   kontekst: identyfikator tagu w tekstach: `[GodokPanicType_Sub]`
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Słowo kluczowe [GodokPanicType_Sub] — opis] - 우울 속성 스킬로 받는 피해 +10%\n- 턴 종료시 침잠 횟수 2 증가\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType_Sub].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Gloom Skills\n- Turn End: Gain +2 Sinking Count\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value
   PL: - Obrażenia otrzymywane od umiejętności typu Przygnębienie +10%\n- Na koniec tury licznik Zatonięcia rośnie o 2\n\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia
355. [Słowo kluczowe [GodokPanicType_Main] — nazwa] 고독
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType_Main].name
   kontekst: identyfikator tagu w tekstach: `[GodokPanicType_Main]`
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Słowo kluczowe [GodokPanicType_Main] — opis] - 우울 속성 스킬로 받는 피해 +10%\n- 패닉 유형이 ‘고독’으로 변경됨\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨
   źródło: BattleKeywords.json :: dataList[id=GodokPanicType_Main].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Gloom Skills\n- Change Panic Type to 'Solitude'\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value
   PL: - Obrażenia otrzymywane od umiejętności typu Przygnębienie +10%\n- Rodzaj paniki zmienia się na ‘Samotność’\n\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz odnawia
357. [Słowo kluczowe [SelfChargeAlly] — nazwa] 자가 충전
   źródło: BattleKeywords.json :: dataList[id=SelfChargeAlly].name
   kontekst: identyfikator tagu w tekstach: `[SelfChargeAlly]`
   limit: do 40 znaków
   EN: Self-charge
   PL: Samoładowanie
358. [Słowo kluczowe [SelfChargeAlly] — opis] - 최종 위력 +2\n- 수치가 감소할 때마다 그 수치만큼 자신의 충전 횟수 증가\n- 다음 조건 만족 시, 감소\n· 자신이 피격당한 스킬의 공격 종료 시, 1 감소\n· 공격 종료 시, 3 감소\n· 턴 종료 시, 5 감소\n- 최댓값 : 20\n- 이 효과가 소멸되기 전까지 체력이 1 미만으로 내려가지 않음
   źródło: BattleKeywords.json :: dataList[id=SelfChargeAlly].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +2\n- Gain Charge Count equal to Stack lost\n- Lose Stack at:\n· Attack End of Skills that hit this unit (lose 1 Stack)\n· Attack End (lose 3 Stack)\n· Turn End (lose 5 Stack)\n- Max Stack: 20\n- This unit's HP cannot drop below 1 before this effect expires
   PL: - Moc końcowa +2\n- Gdy wartość maleje, licznik Ładunku rośnie o tyle samo\n- Maleje po spełnieniu poniższych warunków\n· po ataku umiejętnością, której cios przyjęto, o 1\n· po własnym ataku o 3\n· na koniec tury o 5\n- Maks. wartość: 20\n- Dopóki ten efekt nie zniknie, HP nie spada poniżej 1
359. [Słowo kluczowe [HighVoltageExoshell] — nazwa] 고전압 외피
   źródło: BattleKeywords.json :: dataList[id=HighVoltageExoshell].name
   kontekst: identyfikator tagu w tekstach: `[HighVoltageExoshell]`
   limit: do 40 znaków
   EN: High-voltage Exoskeleton
   PL: Pancerz Wysokiego Napięcia
360. [Słowo kluczowe [HighVoltageExoshell] — opis] - (수치 x 5)만큼 보호막을 얻음\n- (수치 x 5)만큼 보호막을 잃으면, 고전압 외피 1 감소\n- 턴 종료 시 충전 횟수를 고전압 외피 수치만큼 얻고, 고전압 외피와 고전압 외피 효과로 얻는 보호막 소멸\n- 최댓값 : 20
   źródło: BattleKeywords.json :: dataList[id=HighVoltageExoshell].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain (Stack x 5) Shield\n- If this unit loses (Stack x 5) Shield, lose 1 Stack\n- Turn End: Gain Charge Count equal to Stack; both High-voltage Exoskeleton and Shield gained from its effect expire\n- Max Stack: 20
   PL: - Zyskuje Tarczę równą (wartość x 5)\n- Po utracie (wartość x 5) pkt Tarczy Pancerz wysokiego napięcia maleje o 1\n- Na koniec tury zyskuje licznik Ładunku równy wartości Pancerza wysokiego napięcia, a pancerz i Tarcza z jego efektu znikają\n- Maks. wartość: 20
361. [Słowo kluczowe [ChargedSting] — nazwa] 전하침
   źródło: BattleKeywords.json :: dataList[id=ChargedSting].name
   kontekst: identyfikator tagu w tekstach: `[ChargedSting]`
   limit: do 40 znaków
   EN: Charged Sting
   PL: Żądło Ładunku
362. [Słowo kluczowe [ChargedSting] — opis] - 충전 횟수(특수 충전 포함)를 획득하거나 소모하는 스킬로 받는 피해량이 수치당 4% 증가 (최대 20%)\n· 해당 스킬이 질투 속성이면, 효과가 강화되어 수치당 8% 증가 (최대 40%)\n- 최댓값 : 5\n- 효과 발동 조건에 맞는 스킬로 피격 후 해당 스킬 공격 종료 시 또는 턴 종료 시, 1 감소\n(단, 전하침을 부여하는 기본 공격 스킬로 피격받은 경우에는 수치가 감소하지 않음)
   źródło: BattleKeywords.json :: dataList[id=ChargedSting].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every Stack, take +4% damage from Skills that gain or consume Charge Count (including 'Unique Charge') (max 20%)\n· For Envy Skills, strengthen this effect and take +8% damage for every Stack instead (max 40%)\n- Max Stack: 5\n- Lose 1 Stack at Attack End or Turn End after being hit by Skills that fulfill the effect-triggering conditions above (excluding Base Attack Skills that inflict Charged Sting)
   PL: - Obrażenia otrzymywane od umiejętności, które zyskują lub zużywają licznik Ładunku (także specjalnego), rosną o 4% za każdy punkt wartości (maks. 20%)\n· Jeśli to umiejętność typu Zazdrość, efekt jest silniejszy: 8% za każdy punkt wartości (maks. 40%)\n- Maks. wartość: 5\n- Po przyjęciu ciosu umiejętnością spełniającą warunek, po zakończeniu jej ataku lub na koniec tury maleje o 1\n(wartość nie maleje po ciosie podstawową umiejętnością ataku, która nakłada Żądło ładunku)
363. [Słowo kluczowe [FaustFlameMothEmber] — nazwa] 잔불
   źródło: BattleKeywords.json :: dataList[id=FaustFlameMothEmber].name
   kontekst: identyfikator tagu w tekstach: `[FaustFlameMothEmber]`
   limit: do 40 znaków
   EN: Embers
   PL: Żarzące się Zgliszcza
364. [Słowo kluczowe [FaustFlameMothEmber] — opis] - 최대 위력: 3\n- 최대 횟수: 6\n- 자신이 화상을 보유 중이면, 적으로부터 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 스킬로 피격 시 횟수 1 감소 (E.G.O 스킬 포함)\n\n- 자신에게 화상이 없는 상태로 피격 시 횟수 6으로 초기화\n\n- 횟수가 0이면, 아래 효과 적용\n· 자신의 화상 1회 발동. 화상 횟수 1 감소\n· 잔불 위력 1 감소\n· 남은 잔불 위력이 1 이상이면, 횟수 6으로 초기화
   źródło: BattleKeywords.json :: dataList[id=FaustFlameMothEmber].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 3\n- Max Count: 6\n- If this unit has Burn, lose 1 Embers Count when hit by a Skill that inflicts Burn Potency, Count, or 'Unique Burn' (including E.G.O Skills)\n\n- If this unit does not have Burn, reset Embers Count to 6 when hit (independent of Skills that inflict Burn)\n\n- At 0 Embers Count, activate the following effects:\n· Activate Burn on self once and lose 1 Burn Count\n· Lose 1 Embers Potency\n· If this unit has 1+ remaining Embers Potency, reset Embers Count to 6
   PL: - Maks. moc: 3\n- Maks. licznik: 6\n- Jeśli jednostka ma Oparzenie, po przyjęciu od wroga ciosu umiejętnością nakładającą moc Oparzenia, licznik Oparzenia lub specjalne Oparzenie licznik maleje o 1 (także umiejętności E.G.O)\n\n- Po przyjęciu ciosu bez Oparzenia na sobie licznik wraca do 6\n\n- Przy liczniku 0 działa poniższy efekt\n· Wywołuje efekt własnego Oparzenia 1 raz. Licznik Oparzenia -1\n· Moc Żarzących się zgliszczy -1\n· Jeśli pozostała moc wynosi co najmniej 1, licznik wraca do 6
365. [Słowo kluczowe [ChargeBodyArt] — nazwa] 생체 재료
   źródło: BattleKeywords.json :: dataList[id=ChargeBodyArt].name
   kontekst: identyfikator tagu w tekstach: `[ChargeBodyArt]`
   limit: do 40 znaków
   EN: Corpus Ingredient
   PL: Materiał z Ciała
366. [Słowo kluczowe [ChargeBodyArt] — opis] - 횟수 최댓값: 20\n- 특수 충전\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용 받음\n- 턴 종료 시 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=ChargeBodyArt].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Count: 20\n- Unique Charge\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Maks. licznik: 20\n- Specjalny Ładunek\n- Działają na niego tak samo efekty zwiększające i zmniejszające moc i licznik Ładunku\n- Na koniec tury licznik maleje o 1
367. [Słowo kluczowe [ChargeBodyArt] — podsumowanie] 특정 스킬 사용 시 증가 또는 소모
   źródło: BattleKeywords.json :: dataList[id=ChargeBodyArt].summary
   limit: do 120 znaków
   EN: Consumed or gained when using certain Skills
   PL: Rośnie lub jest zużywany przy użyciu określonych umiejętności
368. [Słowo kluczowe [TibiaPersonality] — nazwa] 작품명: 티비아
   źródło: BattleKeywords.json :: dataList[id=TibiaPersonality].name
   kontekst: identyfikator tagu w tekstach: `[TibiaPersonality]`
   limit: do 40 znaków
   EN: Artwork: Tibia
   PL: Tytuł Dzieła: Tibia
369. [Słowo kluczowe [TibiaPersonality] — opis] 생체 재료 위력에 따라 기본 공격 스킬과 합 가능 반격 스킬이 아래 효과 얻음\n- 1 ~ : 기본 위력 +1\n- 2 ~ : 적에게 출혈 또는 특수 출혈이 있으면, 피해량 +10%\n- 3 ~ : 출혈 위력, 횟수 부여 값 +1\n- 4 ~ : 기본 위력 +1\n- 5 ~ : 기본 위력 +1
   źródło: BattleKeywords.json :: dataList[id=TibiaPersonality].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effects to this unit's Base Attack Skills and Clashable Counter Skill based on Corpus Ingredient Potency:\n- 1+ : Base Power +1\n- 2+ : If the enemy has Bleed or 'Unique Bleed', deal +10% damage\n- 3+ : Inflict +1 more Bleed Potency and Count\n- 4+ : Base Power +1\n- 5+ : Base Power +1
   PL: Zależnie od mocy Materiału z ciała podstawowe umiejętności ataku i Kontry podejmujące starcie zyskują\n- 1 ~ : moc bazowa +1\n- 2 ~ : jeśli wróg ma Krwawienie lub specjalne Krwawienie, obrażenia +10%\n- 3 ~ : nakładana moc i licznik Krwawienia +1\n- 4 ~ : moc bazowa +1\n- 5 ~ : moc bazowa +1
370. [Słowo kluczowe [TibiaPersonality] — podsumowanie] 생체 재료 위력에 따라 다양한 효과를 얻음
   źródło: BattleKeywords.json :: dataList[id=TibiaPersonality].summary
   limit: do 120 znaków
   EN: Gain various effects based on Corpus Ingredient Potency
   PL: Różne efekty zależnie od mocy Materiału z ciała
371. [Słowo kluczowe [MelodyBodyArt] — nazwa] 신체가 울리는 선율
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArt].name
   kontekst: identyfikator tagu w tekstach: `[MelodyBodyArt]`
   limit: do 50 znaków
   EN: Somatic Frisson-inspiring Melody
   PL: Melodia Rozbrzmiewająca w Ciele
372. [Słowo kluczowe [MelodyBodyArt] — opis] - 속도 최솟값, 최댓값 +1\n- 기본 공격 스킬의 합 위력 +1, 피해량 +10%
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArt].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Base Attack Skills gain Clash Power +1 and deal +10% damage
   PL: - Min. i maks. szybkość +1\n- Siła starcia podstawowych umiejętności ataku +1, obrażenia +10%
373. [Słowo kluczowe [MelodyBodyArt] — podsumowanie] 속도 최솟값, 최댓값 증가\n기본 공격 스킬의 합 위력, 피해량 증가함
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArt].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain Min & Max Speed\n- Base Attack Skills gain Clash Power and deal more damage
   PL: Wzrost min. i maks. szybkości\nWzrost siły starcia i obrażeń podstawowych umiejętności ataku
374. [Słowo kluczowe [MelodyBodyArtChebello] — nazwa] 신체가 울리는 선율[강화됨]
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArtChebello].name
   kontekst: identyfikator tagu w tekstach: `[MelodyBodyArtChebello]`
   limit: do 60 znaków
   EN: Somatic Frisson-inspiring Melody [Empowered]
   PL: Melodia Rozbrzmiewająca w Ciele [Wzmocniona]
375. [Słowo kluczowe [MelodyBodyArtChebello] — opis] - 속도 최솟값, 최댓값 +2\n- 기본 공격 스킬의 합 위력 +2, 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArtChebello].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- Base Attack Skills gain Clash Power +2 and deal +20% damage
   PL: - Min. i maks. szybkość +2\n- Siła starcia podstawowych umiejętności ataku +2, obrażenia +20%
376. [Słowo kluczowe [MelodyBodyArtChebello] — podsumowanie] 속도 최솟값, 최댓값 증가\n기본 공격 스킬의 합 위력, 피해량 증가함
   źródło: BattleKeywords.json :: dataList[id=MelodyBodyArtChebello].summary
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Słowo kluczowe [LivingSpecimenPersonality] — nazwa] 신체관극
   źródło: BattleKeywords.json :: dataList[id=LivingSpecimenPersonality].name
   kontekst: identyfikator tagu w tekstach: `[LivingSpecimenPersonality]`
   limit: do 40 znaków
   EN: Corpus Theater
   PL: Teatr Ciał
378. [Słowo kluczowe [LivingSpecimenPersonality] — opis] - 기본값: 3\n- 적의 공격 스킬로 자신에게 출혈이 부여되면, 다음 턴에 아래의 무작위 효과 1개를 얻고, 이 효과 수치 1 감소 (스킬당 1회)\n· 출혈 위력 3\n· 속박 1\n· 수비 위력 감소 1
   źródło: BattleKeywords.json :: dataList[id=LivingSpecimenPersonality].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- When this unit gains Bleed from enemy Attack Skills, randomly gain 1 of the following effects next turn and lose 1 Stack of this effect (once per Skill)\n  · 3 Bleed Potency\n  · 1 Bind\n  · 1 Defense Power Down
   PL: - Wartość bazowa: 3\n- Gdy wroga umiejętność ataku nałoży na jednostkę Krwawienie, zyskuje na następną turę 1 z poniższych losowych efektów, a wartość tego efektu maleje o 1 (1 raz na umiejętność)\n· moc Krwawienia 3\n· Spętanie 1\n· Spadek Mocy Obrony 1
379. [Słowo kluczowe [LivingSpecimenPersonality] — podsumowanie] 출혈 위력, 속박, 수비 위력 감소 중 무작위 1개의 효과를 얻음
   źródło: BattleKeywords.json :: dataList[id=LivingSpecimenPersonality].summary
   limit: do 120 znaków
   EN: Randomly gain 1 of the following: Bleed Potency, Bind, or Defense Power Down
   PL: Zyskuje 1 losowy efekt: moc Krwawienia, Spętanie lub Spadek Mocy Obrony
380. [Słowo kluczowe [GoldenOpportunity] — nazwa] 조망
   źródło: BattleKeywords.json :: dataList[id=GoldenOpportunity].name
   kontekst: identyfikator tagu w tekstach: `[GoldenOpportunity]`
   limit: do 40 znaków
   EN: Viewing the Tableau
   PL: Oglądanie Obrazu
381. [Słowo kluczowe [GoldenOpportunity] — opis] - 전장에 거미집 약지 제자 파우스트가 있으면, 턴 시작 시 보호 2 얻음\n- 턴 종료 시 수치 2 감소
   źródło: BattleKeywords.json :: dataList[id=GoldenOpportunity].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If The House of Spiders: The Ring Apprentice Faust is on the field, gain 2 Protection at Turn Start\n- Turn End: Lose 2 Stack
   PL: - Jeśli na polu bitwy jest Uczeń Serdecznego Palca z Domu Pająków Faust, na początku tury zyskuje Ochronę 2\n- Na koniec tury wartość maleje o 2
382. [Słowo kluczowe [GoldenOpportunity] — podsumowanie] 조건 만족 시 보호 얻음
   źródło: BattleKeywords.json :: dataList[id=GoldenOpportunity].summary
   limit: do 120 znaków
   EN: Gain Protection when conditions are met
   PL: Po spełnieniu warunku zyskuje Ochronę
383. [Słowo kluczowe [IronMaidenPersonality] — nazwa] 아이언 메이든
   źródło: BattleKeywords.json :: dataList[id=IronMaidenPersonality].name
   kontekst: identyfikator tagu w tekstach: `[IronMaidenPersonality]`
   limit: do 40 znaków
   EN: Iron Maiden
   PL: Iron Maiden
384. [Słowo kluczowe [IronMaidenPersonality] — opis] - 가장 왼쪽 슬롯의 도발치 +4\n- 턴 시작 시 보호 1, 방어 레벨 증가 5 얻고 보호막을 현재 체력의 5%만큼 얻음\n- 공격자의 마지막 코인으로 피격 시 공격자에게 해당 코인으로 받은 피해량의 20%만큼 관통 피해를 입히고 출혈 횟수 2 증가 (스킬당 1회, 턴당 최대 3회, 턴당 최대 피해 60)
   źródło: BattleKeywords.json :: dataList[id=IronMaidenPersonality].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +4 Aggro to the leftmost Slot\n- Turn Start: Gain 1 Protection, 5 Defense Level Up, and Shield HP equal to 5% of this unit's current HP\n- When hit by the last Coin of an attacker, deal Pierce damage equal to 20% of the said Coin's damage and inflict +2 Bleed Count (max once per Skill, 3 times per turn. Max damage per turn: 60)
   PL: - Prowokacja pierwszego od lewej slotu +4\n- Na początku tury zyskuje Ochronę 1, Wzrost Poziomu Obrony 5 oraz Tarczę równą 5% obecnego HP\n- Po przyjęciu ciosu ostatnią monetą atakującego zadaje mu obrażenia od Przebicia równe 20% obrażeń otrzymanych od tej monety i zwiększa licznik Krwawienia o 2 (1 raz na umiejętność, maks. 3 razy na turę, maks. 60 obrażeń na turę)
385. [Słowo kluczowe [IronMaidenPersonality] — podsumowanie] 가장 왼쪽 슬롯의 도발치 증가\n보호, 방어 레벨 증가, 보호막 얻음\n조건 만족 시 공격자에게 관통 피해 입히고 출혈 횟수 증가
   źródło: BattleKeywords.json :: dataList[id=IronMaidenPersonality].summary
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain Aggro to the leftmost Slot\n- Gain Protection, Defense Level Up, and Shield\n- When conditions are met, deal Pierce damage and inflict Bleed count on the attacker
   PL: Wzrost Prowokacji pierwszego od lewej slotu\nZyskuje Ochronę, Wzrost Poziomu Obrony i Tarczę\nPo spełnieniu warunku zadaje atakującemu obrażenia od Przebicia i zwiększa licznik Krwawienia
386. [Słowo kluczowe [SilverOpportunity] — nazwa] 구속 해제 - 창작 몰입
   źródło: BattleKeywords.json :: dataList[id=SilverOpportunity].name
   kontekst: identyfikator tagu w tekstach: `[SilverOpportunity]`
   limit: do 50 znaków
   EN: The Self Unbound - Flow State
   PL: Zrzucone Więzy - Twórczy Trans
387. [Słowo kluczowe [SilverOpportunity] — opis] - 속도 최솟값, 최댓값 +2\n- 기본 스킬이 교체됨\n- 자신보다 속도가 낮은 적에게 기본 공격 스킬로 가하는 피해량 +10%
   źródło: BattleKeywords.json :: dataList[id=SilverOpportunity].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- Gain a new set of Base Skills\n- Deal +20% damage with Base Attack Skills to enemies whose Speed is slower than this unit
   PL: - Min. i maks. szybkość +2\n- Podstawowe umiejętności zostają zastąpione\n- Obrażenia zadawane podstawowymi umiejętnościami ataku wrogom o niższej szybkości +10%
388. [Słowo kluczowe [SilverOpportunity] — podsumowanie] 속도 최솟값, 최댓값 증가\n기본 스킬 교체됨\n조건 만족 시 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=SilverOpportunity].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Min & Max Speed\nGain a new set of Base Skills\nWhen conditions are met, deal more damage
   PL: Wzrost min. i maks. szybkości\nPodstawowe umiejętności zastąpione\nPo spełnieniu warunku większe obrażenia
389. [Słowo kluczowe [FasciaPersonality] — nazwa] 작품명: 파시아
   źródło: BattleKeywords.json :: dataList[id=FasciaPersonality].name
   kontekst: identyfikator tagu w tekstach: `[FasciaPersonality]`
   limit: do 40 znaków
   EN: Artwork: Fascia
   PL: Tytuł Dzieła: Fascia
390. [Słowo kluczowe [FasciaPersonality] — opis] 생체 재료 위력에 따라 기본 공격 스킬과 합 가능 반격 스킬이 아래 효과 얻음\n- 1 ~ : 기본 위력 +1\n- 2 ~ : 적에게 출혈 또는 특수 출혈이 있으면, 피해량 +10%\n- 3 ~ : 출혈 위력, 횟수 부여 값 +1\n- 4 ~ : 기본 위력 +1
   źródło: BattleKeywords.json :: dataList[id=FasciaPersonality].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effects to this unit's Base Attack Skills and Clashable Counter Skill based on Corpus Ingredient Potency:\n- 1+ : Base Power +1\n- 2+ : If the enemy has Bleed or 'Unique Bleed', deal +10% damage\n- 3+ : Inflict +1 more Bleed Potency and Count\n- 4+ : Base Power +1
   PL: Zależnie od mocy Materiału z ciała podstawowe umiejętności ataku i Kontry podejmujące starcie zyskują\n- 1 ~ : moc bazowa +1\n- 2 ~ : jeśli wróg ma Krwawienie lub specjalne Krwawienie, obrażenia +10%\n- 3 ~ : nakładana moc i licznik Krwawienia +1\n- 4 ~ : moc bazowa +1
391. [Słowo kluczowe [FasciaPersonality] — podsumowanie] 생체 재료 위력에 따라 다양한 효과를 얻음
   źródło: BattleKeywords.json :: dataList[id=FasciaPersonality].summary
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Słowo kluczowe [FaubismMaskMeursault] — nazwa] 야수파 - 마스크 드 시앵
   źródło: BattleKeywords.json :: dataList[id=FaubismMaskMeursault].name
   kontekst: identyfikator tagu w tekstach: `[FaubismMaskMeursault]`
   limit: do 50 znaków
   EN: Le Fauvisme - Masque de Chien
   PL: Fowizm - Masque De Chien
393. [Słowo kluczowe [FaubismMaskMeursault] — opis] - 대상의 찢긴 색채 3당, 가하는 피해량 +5% (최대 15%)\n- 기본 스킬로 부여하는 출혈, 침잠 위력 부여량 +1\n- 기본 스킬 적중 전 대상에게 출혈이 없으면, 대상의 출혈 횟수 2 증가 (턴당 1회)
   źródło: BattleKeywords.json :: dataList[id=FaubismMaskMeursault].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +5% damage for every 3 Mauled Color on target (max 15%)\n- Inflict +1 more Bleed and Sinking Potency with Base Skills\n- Before hitting with a Base Skill, if target does not have Bleed, inflict +2 Bleed Count on target (once per turn)
   PL: - Za każde 3 punkty Rozdartych Barw celu zadawane obrażenia +5% (maks. 15%)\n- Moc Krwawienia i Zatonięcia nakładanych podstawowymi umiejętnościami +1\n- Jeśli przed trafieniem podstawową umiejętnością cel nie ma Krwawienia, licznik Krwawienia celu rośnie o 2 (1 raz na turę)
394. [Słowo kluczowe [TestWaitingMeursault] — nazwa] 결점 보완
   źródło: BattleKeywords.json :: dataList[id=TestWaitingMeursault].name
   kontekst: identyfikator tagu w tekstach: `[TestWaitingMeursault]`
   limit: do 40 znaków
   EN: Imperfections Addressed
   PL: Uzupełnienie Braków
395. [Słowo kluczowe [TestWaitingMeursault] — opis] - 가하는 피해량 +10%\n- 약지 야수파 도슨트 로쟈의 ‘크리틱’ 스킬 코인 재사용 시 정신력 3 회복 (턴당 1회)\n- 턴 시작 시 약지 야수파 도슨트 로쟈에게 레플렉시옹이 없으면 소멸
   źródło: BattleKeywords.json :: dataList[id=TestWaitingMeursault].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage\n- On Reuse of a Coin in The Ring Fauvist Docent Rodion's "Critique" Skill, heal 3 SP (once per turn)\n- Turn Start: If The Ring Fauvist Docent Rodion does not have Réflexion, this effect expires
   PL: - Zadawane obrażenia +10%\n- Przy ponownym użyciu monety umiejętności ‘Krytyka’ Docenta fowizmu Serdecznego Palca Rodion odzyskuje 3 pkt Poczytalności (1 raz na turę)\n- Znika, jeśli na początku tury Docent fowizmu Serdecznego Palca Rodion nie ma Réflexion
396. [Słowo kluczowe [FaubismWolfMaskRodion] — nazwa] 야수파 - 마스크 드 루
   źródło: BattleKeywords.json :: dataList[id=FaubismWolfMaskRodion].name
   kontekst: identyfikator tagu w tekstach: `[FaubismWolfMaskRodion]`
   limit: do 40 znaków
   EN: Le Fauvisme - Masque de Loup
   PL: Fowizm - Masque De Loup
397. [Słowo kluczowe [FaubismWolfMaskRodion] — opis] - 속도 최솟값, 최댓값 +1\n- 기본 스킬로 부여하는 출혈, 침잠 위력 부여량 +1\n- 공격 적중시 대상의 찢긴 색채 [블뢰]가 3 이상이면 침잠 횟수 1 증가 (턴당 1회)\n- 공격 적중시 대상의 찢긴 색채 [루주]가 3 이상이면 출혈 횟수 1 증가 (턴당 1회)
   źródło: BattleKeywords.json :: dataList[id=FaubismWolfMaskRodion].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Inflict +1 more Bleed and Sinking Potency with Base Skills\n- On Hit, if target has 3+ Mauled Color [Bleu], inflict +1 Sinking Count (once per turn)\n- On Hit, if target has 3+ Mauled Color [Rouge], inflict +1 Bleed Count (once per turn)
   PL: - Min. i maks. szybkość +1\n- Nakładana podst. umiejętnościami moc Krwawienia i Zatonięcia +1\n- Przy trafieniu, gdy Rozdarta Barwa [Bleu] celu to co najmniej 3, licznik Zatonięcia rośnie o 1 (1 raz na turę)\n- Przy trafieniu, gdy Rozdarta Barwa [Rouge] celu to co najmniej 3, licznik Krwawienia rośnie o 1 (1 raz na turę)
398. [Słowo kluczowe [BoldBrushstrokesRodion] — nazwa] 과감한 터치
   źródło: BattleKeywords.json :: dataList[id=BoldBrushstrokesRodion].name
   kontekst: identyfikator tagu w tekstach: `[BoldBrushstrokesRodion]`
   limit: do 40 znaków
   EN: Touche Hardie
   PL: Touche Hardie
399. [Słowo kluczowe [BoldBrushstrokesRodion] — opis] - 최댓값 : 2\n- 수치 1당 출혈 효과와 침잠 효과로 받는 체력, 정신력 피해량 +10% (최대 20%, 소수점 버림)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BoldBrushstrokesRodion].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take +10% HP and SP damage from Bleed and Sinking effects for every Stack (max 20%, rounded down)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 2\n- Za każdy punkt wartości obrażenia HP i Poczytalności od efektów Krwawienia i Zatonięcia +10% (maks. 20%, z zaokrągleniem w dół)\n- Na koniec tury maleje o 1
400. [Słowo kluczowe [IntenseColorsRodion] — nazwa] 강렬한 색채
   źródło: BattleKeywords.json :: dataList[id=IntenseColorsRodion].name
   kontekst: identyfikator tagu w tekstach: `[IntenseColorsRodion]`
   limit: do 40 znaków
   EN: Palette Vibrante
   PL: Palette Vibrante
401. [Słowo kluczowe [IntenseColorsRodion] — opis] - 최댓값 : 4\n- 약지 소속 인격에게 받는 피해량 +(수치 x 2.5)% \n· 공격자가 약지 소속이면서 야수파 소속이면, 대신 받는 피해량 +(수치×5)%\n- 전투 시작 시 수치만큼 출혈, 침잠, 출혈 횟수, 침잠 횟수 중 무작위로 1씩 얻음\n- 전투 종료 시 이 효과가 소멸되고 찢긴 색채 [루주], 찢긴 색채 [블뢰] 수치가 절반으로 감소 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=IntenseColorsRodion].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Take +(Stack x 2.5)% damage from The Ring-faction Identities\n· If the attacker is in both The Ring faction and School of Fauvism faction, take +(Stack x 5)% damage instead\n- Combat Start: Randomly gain 1 Bleed, 1 Sinking, 1 Bleed Count, or 1 Sinking Count (Stack) times\n- Combat End: This effect expires. Halve Mauled Color [Rouge] and Mauled Color [Bleu] Stacks on this unit (rounded down)
   PL: - Maks. wartość: 4\n- Obrażenia otrzymywane od Tożsamości Serdecznego Palca +(wartość x 2,5)% \n· Jeśli atakujący należy do Serdecznego Palca i do fowizmu, zamiast tego otrzymywane obrażenia +(wartość x 5)%\n- Na początku walki zyskuje losowo po 1 z Krwawienia, Zatonięcia, licznika Krwawienia i licznika Zatonięcia tyle razy, ile wynosi wartość\n- Na koniec walki efekt znika, a wartości Rozdartej Barwy [Rouge] i Rozdartej Barwy [Bleu] maleją o połowę (z zaokrągleniem w dół)
402. [Słowo kluczowe [ThankyouDocentRodion] — nazwa] 경의
   źródło: BattleKeywords.json :: dataList[id=ThankyouDocentRodion].name
   kontekst: identyfikator tagu w tekstach: `[ThankyouDocentRodion]`
   limit: do 40 znaków
   EN: L'Hommage
   PL: L'Hommage
403. [Słowo kluczowe [ThankyouDocentRodion] — opis] - 최댓값: 3\n- 턴 시작 시 수치당 공격 레벨 증가나 방어 레벨 증가 중 무작위로 1 얻음 (최대 3회)\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=ThankyouDocentRodion].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Randomly gain 1 Offense Level Up or 1 Defense Level Up for every Stack (max 3 times)\n- Turn End: This effect expires
   PL: - Maks. wartość: 3\n- Na początku tury za każdy punkt wartości zyskuje losowo Wzrost Poziomu Ataku 1 lub Wzrost Poziomu Obrony 1 (maks. 3 razy)\n- Znika na koniec tury
404. [Słowo kluczowe [TestWaitDocentRodion] — nazwa] 레플렉시옹
   źródło: BattleKeywords.json :: dataList[id=TestWaitDocentRodion].name
   kontekst: identyfikator tagu w tekstach: `[TestWaitDocentRodion]`
   limit: do 40 znaków
   EN: Réflexion
   PL: Réflexion
405. [Słowo kluczowe [TestWaitDocentRodion] — opis] - 최댓값: 2\n- 이 효과가 있는 턴 동안 ‘크리틱’을 사용할 수 없음\n- 턴 시작시 정신력 5 회복\n- 턴 종료시 1 감소\n- 이 버프 소멸 시 (전장에 있는 스튜던트 인격 수)만큼 다음 턴에 경의를 얻음
   źródło: BattleKeywords.json :: dataList[id=TestWaitDocentRodion].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Cannot use "Critique" during the turn this unit has this effect\n- Turn Start: Heal 5 SP\n- Turn End: Lose 1 Stack\n- When this effect expires, gain L'Hommage next turn equal to the number of The Ring Student Identities on the field
   PL: - Maks. wartość: 2\n- W turach z tym efektem nie można użyć ‘Krytyki’\n- Na początku tury odzyskuje 5 pkt Poczytalności\n- Na koniec tury maleje o 1\n- Gdy ten efekt znika, zyskuje na następną turę L'Hommage w wartości równej (liczba Tożsamości Studentów na polu bitwy)
406. [Słowo kluczowe [BearClawWoundAlly] — nazwa] 찢긴 색채 [루주]
   źródło: BattleKeywords.json :: dataList[id=BearClawWoundAlly].name
   kontekst: identyfikator tagu w tekstach: `[BearClawWoundAlly]`
   limit: do 40 znaków
   EN: Mauled Color [Rouge]
   PL: Rozdarta Barwa [Rouge]
407. [Słowo kluczowe [BearClawWoundAlly] — opis] - 최댓값 : 9\n- 피격 시 수치 3당 출혈 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 다음 턴에 수치 4당 방어 레벨 감소 1 얻음 (최대 2)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BearClawWoundAlly].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Bleed Potency for every 3 Stack (once per turn)\n- Turn End: Gain 1 Defense Level Down next turn for every 4 Stack (max 2)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po przyjęciu ciosu na 3 wartości zyskuje moc Krwawienia 1 (1 raz na turę)\n- Na koniec tury na 4 wartości zyskuje na następną turę Spadek Poziomu Obrony 1 (maks. 2)\n- Na koniec tury maleje o 1
408. [Słowo kluczowe [EagleClawWoundAlly] — nazwa] 찢긴 색채 [블뢰]
   źródło: BattleKeywords.json :: dataList[id=EagleClawWoundAlly].name
   kontekst: identyfikator tagu w tekstach: `[EagleClawWoundAlly]`
   limit: do 40 znaków
   EN: Mauled Color [Bleu]
   PL: Rozdarta Barwa [Bleu]
409. [Słowo kluczowe [EagleClawWoundAlly] — opis] - 최댓값 : 9\n- 피격 시 수치 3당 침잠 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 수치가 5 이상이면, 정신력 5 감소\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=EagleClawWoundAlly].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Sinking Potency for every 3 Stack (once per turn)\n- Turn End: At 5+ Stack, lose 5 SP\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po ciosie na 3 wartości zyskuje moc Zatonięcia 1 (1 raz na turę)\n- Na koniec tury przy wartości co najmniej 5 traci 5 pkt Poczytalności\n- Na koniec tury -1
410. [Słowo kluczowe [VengeanceBookHeathcliff] — nazwa] 앙갚음 장부 [히스클리프]
   źródło: BattleKeywords.json :: dataList[id=VengeanceBookHeathcliff].name
   kontekst: identyfikator tagu w tekstach: `[VengeanceBookHeathcliff]`
   limit: do 50 znaków
   EN: Book of Vengeance [Heathcliff]
   PL: Księga Zemsty [Heathcliff]
411. [Słowo kluczowe [VengeanceBookHeathcliff] — opis] - 최댓값 : 30\n- 수치 5당 공격 레벨 +1, 방어 레벨 +1
   źródło: BattleKeywords.json :: dataList[id=VengeanceBookHeathcliff].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Offense Level +1, Defense Level +1 for every 5 Stack
   PL: - Maks. wartość: 30\n- Za każde 5 punktów wartości poziom ataku +1, poziom obrony +1
412. [Słowo kluczowe [MiddleFingerTattooID] — nazwa] 원한 문신
   źródło: BattleKeywords.json :: dataList[id=MiddleFingerTattooID].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerTattooID]`
   limit: do 40 znaków
   EN: Vengeance Tattoo
   PL: Tatuaż Zemsty
413. [Słowo kluczowe [MiddleFingerTattooID] — opis] - 최댓값 : 20\n- 수치 1당 자신의 기본 스킬 피해량 +1%
   źródło: BattleKeywords.json :: dataList[id=MiddleFingerTattooID].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Base Skills deal +1% damage for every Stack
   PL: - Maks. wartość: 20\n- Za każdy punkt wartości obrażenia własnych podstawowych umiejętności +1%
414. [Słowo kluczowe [ScarletMothRodion] — nazwa] 주홍 나방
   źródło: BattleKeywords.json :: dataList[id=ScarletMothRodion].name
   kontekst: identyfikator tagu w tekstach: `[ScarletMothRodion]`
   limit: do 40 znaków
   EN: Scarlet Moth
   PL: Szkarłatna Ćma
415. [Słowo kluczowe [ScarletMothRodion] — opis] - 최댓값: 3\n- 턴 종료시 최대 체력의 수치% 만큼 체력 회복 (최소 체력 회복량: 1)\n- 턴 종료시 정신력을 수치만큼 회복\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=ScarletMothRodion].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: Heal (Stack)% HP (minimum HP healed: 1)\n- Turn End: Heal SP equal to Stack\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Na koniec tury odzyskuje HP równe (wartość)% maks. HP (min. 1)\n- Na koniec tury odzyskuje Poczytalność równą wartości\n- Na koniec tury maleje o 1
416. [Słowo kluczowe [SojiRyoshuEchoPast] — nazwa] 얽힘
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoPast].name
   kontekst: identyfikator tagu w tekstach: `[SojiRyoshuEchoPast]`
   limit: do 40 znaków
   EN: Entanglement
   PL: Splątanie
417. [Słowo kluczowe [SojiRyoshuEchoPast] — opis] - 최댓값 : 4\n- 스킬 및 패시브 효과로 최솟값 5, 최댓값 9까지 증가 가능
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoPast].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Skill and Passive effects can increase Min & Max Stack of this effect to 5 and 9, respectively
   PL: - Maks. wartość: 4\n- Efekty umiejętności i pasywek mogą ją zwiększyć od min. 5 do maks. 9
418. [Słowo kluczowe [SojiRyoshuEchoPast] — tekst klimatyczny] 누군가와 만나 시간을 얼마나 보냈는지에 따라 인연이 얽힌다.\n너의 시간과 나의 시간이 겹쳐졌던 그 순간들이 좋았든 끔찍했든, 인연은 잔인하리만치 얽혀 버린다.\n이미 함께 보내 버린 시간은 어쩔 도리가 없다.
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoPast].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The threads of fate are entwined by encounter, and by the length of time surrendered unto another.\nThe myriad moments wherein one's time and another's overlap, be they fair or foul, will bind their strings in pitiless entanglement.\nThe time that has already been shared cannot be undone.
   PL: Więź plącze się zależnie od tego, ile czasu spędziło się z kimś po spotkaniu.\nTe chwile, w których twój czas nakładał się na mój, mogły być piękne albo potworne: więź i tak splata się z okrutną bezwzględnością.\nNa czas przeżyty już razem nie ma żadnej rady.
419. [Słowo kluczowe [SojiRyoshuEchoFuture] — nazwa] 잔영
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoFuture].name
   kontekst: identyfikator tagu w tekstach: `[SojiRyoshuEchoFuture]`
   limit: do 40 znaków
   EN: Phantom Trace
   PL: Powidok
420. [Słowo kluczowe [SojiRyoshuEchoFuture] — opis] - 최댓값 : 1\n- 거미집의 검 료슈의 기본 공격 스킬로 받는 피해 +5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoFuture].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take +5% damage from Blade of the House of Spiders Ryōshū's Base Attack Skills
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od podstawowych umiejętności ataku Ryōshū, Miecza Domu Pająków, +5%
421. [Słowo kluczowe [SojiRyoshuEchoFuture] — tekst klimatyczny] 잔영(殘影)은 희미하게 남은 그림자가 아니다. 그것은 지난날 잔인하게 드리워졌던 옛 그림자다.
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoFuture].flavor
   limit: do 170 znaków
   EN: A phantom trace (殘影) is not simply a faint shade left in passing. It is the shadow of times past, cruelly drawn across bygone days.
   PL: Powidok to nie blady cień, który ledwie pozostał. To dawny cień, który niegdyś padł z całym okrucieństwem.
422. [Słowo kluczowe [SojiRyoshuEntangle] — nazwa] 절연[絕緣]
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEntangle].name
   kontekst: identyfikator tagu w tekstach: `[SojiRyoshuEntangle]`
   limit: do 40 znaków
   EN: String Severance [絕緣]
   PL: Zerwanie Więzów
423. [Słowo kluczowe [SojiRyoshuEntangle] — opis] - 최댓값 : 4\n- 사망한 아군 거미집 아비 인격 1명당 수치 1 증가\n- 사망한 아군 거미집 인격에 따라 고유 효과 얻음\n- 수치당 받는 피해 -7.5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEntangle].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Gain 1 Stack for every defeated The House of Spiders Nursefather Identity\n- Gain a different unique effect based on which of The House of Spiders ally was defeated\n- Take -7.5% damage for every Stack
   PL: - Maks. wartość: 4\n- Rośnie o 1 za każdą poległą sojuszniczą Tożsamość Ojca Domu Pająków\n- Zależnie od poległych sojuszniczych Tożsamości Domu Pająków zyskuje unikatowe efekty\n- Za każdy punkt wartości otrzymywane obrażenia -7,5%
424. [Słowo kluczowe [SojiRyoshuEntangle] — tekst klimatyczny] 그렇기에 끊어낸다. 도리에 어긋난다 하더라도.
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEntangle].flavor
   limit: do 120 znaków
   EN: And so, let it be cut and severed. Even if it strays from what must be.
   PL: Dlatego je przecina. Choćby było to wbrew wszelkiej powinności.
425. [Słowo kluczowe [SojiRyoshuShin] — nazwa] 신(心) - 지혜성[地慧星]
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuShin].name
   kontekst: identyfikator tagu w tekstach: `[SojiRyoshuShin]`
   limit: do 40 znaków
   EN: Shin (心) - Dihui Star [地慧星]
   PL: Shin - Gwiazda Mądrości Ziemi
426. [Słowo kluczowe [SojiRyoshuShin] — opis] - 속도 최솟값, 최댓값 2 증가\n- 기본 공격 스킬 사용시 호흡 2, 호흡 횟수 1 얻음\n- 자신의 기본 공격 스킬 크리티컬 피해량 +10%\n- 일방 공격 또는 파괴 불가 코인으로 받는 피해량 -20%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuShin].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- Upon using a Base Attack Skill, gain 2 Poise Potency and +1 Poise Count\n- This unit's Base Attack Skills deal +10% damage on Critical Hit\n- Take -20% damage from Unopposed Attacks and Unbreakable Coins
   PL: - Min. i maks. szybkość +2\n- Przy użyciu podstawowej umiejętności ataku zyskuje Oddech 2 i licznik Oddechu 1\n- Obrażenia krytyczne własnych podstawowych umiejętności ataku +10%\n- Obrażenia otrzymywane z ataków jednostronnych lub Niezniszczalnych Monet -20%
427. [Słowo kluczowe [PhantomIncisionID] — nazwa] 검흔[잔상]
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionID].name
   kontekst: identyfikator tagu w tekstach: `[PhantomIncisionID]`
   limit: do 40 znaków
   EN: Bladetrail [Afterimage]
   PL: Ślad Ostrza [Powidok]
428. [Słowo kluczowe [PhantomIncisionID] — opis] - 최댓값 : 100\n- 수치 10당 참격 속성으로 받는 피해량 +1%
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionID].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Take +1% damage from Slash Skills for every 10 Stacks
   PL: - Maks. wartość: 100\n- Za każde 10 punktów wartości obrażenia otrzymywane od typu Cięcie +1%
429. [Słowo kluczowe [PhantomIncisionTotalID] — nazwa] 지혜성도
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionTotalID].name
   kontekst: identyfikator tagu w tekstach: `[PhantomIncisionTotalID]`
   limit: do 40 znaków
   EN: Dihui Star's Blade
   PL: Miecz Gwiazdy Mądrości Ziemi
430. [Słowo kluczowe [PhantomIncisionTotalID] — opis] - 최댓값 : 70\n- 자신이 부여한 검흔 수치 총합\n- 턴당 최대 25까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionTotalID].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 70\n- Total sum of Bladetrail Stacks inflicted by this unit\n- Can gain up to 25 Stacks per turn
   PL: - Maks. wartość: 70\n- Łączna wartość Śladów ostrza nałożonych przez jednostkę\n- Na turę można zyskać maks. 25
431. [Słowo kluczowe [PhantomIncisionTotalID] — tekst klimatyczny] 대지에 흔적을 남긴다. 이 검은 그러기 위한 검이다.\n이 땅에 무언가를 남기기 위한 별의 빛이 이 검에 녹여졌다.
   źródło: BattleKeywords.json :: dataList[id=PhantomIncisionTotalID].flavor
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Etch a mark into the earth. Such is the purpose this blade was made to serve.\nInto this sword was poured the light of a star, so that something may be left behind in this land.
   PL: Zostawić ślad na ziemi. Po to jest ten miecz.\nW to ostrze wtopiono światło gwiazdy, by coś na tej ziemi po sobie zostawiło.
432. [Słowo kluczowe [RetaliationBookSpiderOutis] — nazwa] 앙갚음 장부 [거미집]
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookSpiderOutis].name
   kontekst: identyfikator tagu w tekstach: `[RetaliationBookSpiderOutis]`
   limit: do 60 znaków
   EN: Book of Vengeance [The House of Spiders]
   PL: Księga Zemsty [Dom Pająków]
433. [Słowo kluczowe [RetaliationBookSpiderOutis] — opis] - 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘이 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 5 (스킬당 1회, 턴당 2회)\n- 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘에게 스킬 적중시 대상이 중지 - 원한 1 추가로 얻음 (스킬당 1회, 턴당 2회,각 인격 별로 적용)\n- 턴 종료 시 사라짐
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookSpiderOutis].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Against units that have this effect, The House of Spiders: The Middle Nursefather Outis and The House of Spiders: The Middle Apprentice Ishmael heal 5 SP On Hit using a Skill (once per Skill, 2 times per turn)\n- On Hit using a Skill against The House of Spiders: The Middle Nursefather Outis, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- On Hit using a Skill against The House of Spiders: The Middle Apprentice Ishmael, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- Expires at Turn End
   PL: - Gdy Ojciec Środkowego Palca z Domu Pająków Outis lub Uczeń Środkowego Palca z Domu Pająków Ishmael trafią umiejętnością cel z tym efektem, odzyskują 5 pkt Poczytalności (1 raz na umiejętność, maks. 2 razy na turę)\n- Po trafieniu umiejętnością Ojca Outis lub Ucznia Ishmael cel dodatkowo zyskuje Środkowy Palec - Urazę 1 (1 raz na umiejętność, maks. 2 razy na turę, liczone osobno dla każdej Tożsamości)\n- Znika na koniec tury
434. [Słowo kluczowe [ResentmentSpiderOutis] — nazwa] 중지 - 원한
   źródło: BattleKeywords.json :: dataList[id=ResentmentSpiderOutis].name
   kontekst: identyfikator tagu w tekstach: `[ResentmentSpiderOutis]`
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [Słowo kluczowe [ResentmentSpiderOutis] — opis] - 최댓값: 15\n- 앙갚음 대상에게 주는 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=ResentmentSpiderOutis].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Słowo kluczowe [ReinforcedTattooSpiderOutis] — nazwa] 중지 - 원한 문신 [<s>큰 누님</s>]
   źródło: BattleKeywords.json :: dataList[id=ReinforcedTattooSpiderOutis].name
   kontekst: identyfikator tagu w tekstach: `[ReinforcedTattooSpiderOutis]`
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: The Middle - Vengeance Tattoo [<s>Great Sister</s>]
   PL: Środkowy Palec - Tatuaż Zemsty [<s>Wielka Siostra</s>]
437. [Słowo kluczowe [ReinforcedTattooSpiderOutis] — opis] - 최댓값: 10\n- 수치 5당 기본 스킬의 최종 위력 +1 (최대 2)\n- 수치 1당 질투 속성이나 타격 속성 스킬 피해량 +5% (최대 50%)
   źródło: BattleKeywords.json :: dataList[id=ReinforcedTattooSpiderOutis].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Final Power +1 for Base Skills for every 5 Stack (max 2)\n- Envy Skills and Blunt Skills deal +5% damage for every Stack (max 50%)
   PL: - Maks. wartość: 10\n- Za każde 5 punktów wartości moc końcowa podstawowych umiejętności +1 (maks. 2)\n- Na punkt wartości obrażenia umiejętności typu Zazdrość lub Uderzenie +5% (maks. 50%)
438. [Słowo kluczowe [DaughterEducationSpiderOutis] — nazwa] 잘 봐둬라 딸!
   źródło: BattleKeywords.json :: dataList[id=DaughterEducationSpiderOutis].name
   kontekst: identyfikator tagu w tekstach: `[DaughterEducationSpiderOutis]`
   limit: do 40 znaków
   EN: Check This Out, Kiddo!
   PL: Patrz uważnie, córcia!
439. [Słowo kluczowe [DaughterEducationSpiderOutis] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치가 5 이상이면, 기본 스킬의 최종 위력 +1\n- 수치당 타격 스킬의 피해량 +1% (최대 10%)
   źródło: BattleKeywords.json :: dataList[id=DaughterEducationSpiderOutis].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- At 5+ Stack, Base Skills gain Final Power +1\n- Blunt Skills deal +1% damage for every Stack (max 10%)
   PL: - Maks. wartość: 10\n- Po przyjęciu ciosu 2 umiejętnościami maleje o 1\n- Przy wartości co najmniej 5 moc końcowa podstawowych umiejętności +1\n- Na punkt wartości obrażenia umiejętności typu Uderzenie +1% (maks. 10%)
440. [Słowo kluczowe [GotAComplimentIshmael] — nazwa] 칭찬 받았다!
   źródło: BattleKeywords.json :: dataList[id=GotAComplimentIshmael].name
   kontekst: identyfikator tagu w tekstach: `[GotAComplimentIshmael]`
   limit: do 40 znaków
   EN: I Got Praised!
   PL: Pochwała!
441. [Słowo kluczowe [GotAComplimentIshmael] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치가 5 이상이면, 기본 스킬의 최종 위력 +1\n- 수치당 타격 스킬의 피해량 +1% (최대 10%)
   źródło: BattleKeywords.json :: dataList[id=GotAComplimentIshmael].desc
   (powtórzenie elementu 439 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Słowo kluczowe [MiddleFatherGutsOutis] — nazwa] 초근성
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherGutsOutis].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherGutsOutis]`
   limit: do 40 znaków
   EN: Ridiculous Grit
   PL: Niedorzeczny Hart Ducha
443. [Słowo kluczowe [MiddleFatherGutsOutis] — opis] - 최댓값: 3\n- 자신의 보통(1.0)을 초과하는 물리 내성을 보통(1.0)으로 변경 (흐트러진 경우 제외)\n- 스킬로 받는 피해량 30 + (중지 - 원한 문신 [<s>큰 누님</s>] 수치 x 4)%만큼 감소 (최대 50%, 소수점 버림)\n- 합 승리시 (합 횟수 x 5)만큼 정신력 추가로 오름 (최대 15)\n- 턴 종료시 자신의 스킬 효과로 이번 턴 정신력이 감소했으면, 다음 턴에 기본 스킬로 가하는 피해량 +10% (턴당 1회)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherGutsOutis].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <s>, </s>, \n
   EN: - Max Stack: 3\n- Fix any Attack Type Resistances that exceed Normal (1.0) to Normal (unless Staggered)\n- Take -(30 + (The Middle - Vengeance Tattoo [<s>Great Sister</s>] Stack x 4))% damage from Skills (max 50%; rounded down)\n- On Clash Win, heal an additional (Clash count x 5) SP (max 15)\n- Turn End: If this unit lost SP this turn due to its Skill effects, deal +10% damage next turn using Base Skills (once per turn)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Odporności fizyczne powyżej Normy (1,0) zmieniają się na Normę (1,0) (nie w przełamaniu)\n- Obrażenia od umiejętności -(30 + wartość efektu Środkowy Palec - Tatuaż Zemsty [<s>Wielka Siostra</s>] x 4)% (maks. 50%, z zaokrągleniem w dół)\n- Po wygranym starciu Poczytalność dodatkowo + (liczba starć x 5) (maks. 15)\n- Jeśli na koniec tury Poczytalność spadła w tej turze przez własną umiejętność, w następnej turze obrażenia podstawowych umiejętności +10% (1 raz na turę)\n- Na koniec tury -1
444. [Słowo kluczowe [MiddleFatherSwordOneOutis] — nazwa] 봉인된 검
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordOneOutis].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordOneOutis]`
   limit: do 40 znaków
   EN: Sealed Sword
   PL: Zapieczętowany Miecz
445. [Słowo kluczowe [MiddleFatherSwordOneOutis] — opis] - 턴 종료시 다음 턴에 신속 2 얻음\n- 적의 출혈 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 출혈이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 타격 피해 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordOneOutis].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain 2 Haste next turn\n- Blunt Base Skills deal +2% damage for every 4 Bleed on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ Bleed, deal (10% of the Coin's final damage) Blunt damage (rounded down)
   PL: - Na koniec tury Przyspieszenie 2 na następną turę\n- Na 4 Krwawienia wroga obrażenia podst. umiejętności typu Uderzenie +2% (maks. 10%)\n- Trafienie ostatnią monetą podst. umiejętności przy Krwawieniu wroga co najmniej 20: obrażenia od Uderzenia równe 10% końcowych obrażeń monety (zaokr. w dół)
446. [Słowo kluczowe [MiddleFatherSwordTwoOutis] — nazwa] 1단계 봉인 해제
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordTwoOutis].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordTwoOutis]`
   limit: do 40 znaków
   EN: First Seal Removed
   PL: Zdjęta Pierwsza Pieczęć
447. [Słowo kluczowe [MiddleFatherSwordTwoOutis] — opis] - 턴 종료시 다음 턴에 신속 1 얻음\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 타격 피해 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordTwoOutis].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain 1 Haste next turn\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Blunt damage (rounded down)
   PL: - Na koniec tury Przyspieszenie 1 na następną turę\n- Na 4 sumy Oparzenia i Krwawienia wroga obrażenia podst. umiejętności Uderzenia +2% (maks. 10%)\n- Trafienie ostatnią monetą podst. umiejętności przy sumie Oparzenia i Krwawienia wroga co najmniej 20: obrażenia od Uderzenia równe 10% końcowych obrażeń monety (zaokr. w dół)
448. [Słowo kluczowe [MiddleFatherSwordThreeOutis] — nazwa] 2단계 봉인 해제
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordThreeOutis].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordThreeOutis]`
   limit: do 40 znaków
   EN: Second Seal Removed
   PL: Zdjęta Druga Pieczęć
449. [Słowo kluczowe [MiddleFatherSwordThreeOutis] — opis] - 턴 종료시 다음 턴에 신속 1 얻음\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 참격 피해 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordThreeOutis].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain 1 Haste next turn\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Slash damage (rounded down)
   PL: - Na koniec tury Przyspieszenie 1 na następną turę\n- Na 4 sumy Oparzenia i Krwawienia wroga obrażenia podst. umiejętności typu Uderzenie +2% (maks. 10%)\n- Trafienie ostatnią monetą podst. umiejętności przy sumie Oparzenia i Krwawienia wroga co najmniej 20: obrażenia od Cięcia równe 10% końcowych obrażeń monety (zaokr. w dół)
450. [Słowo kluczowe [MiddleFatherSwordFourOutis] — nazwa] 레바테인
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordFourOutis].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordFourOutis]`
   limit: do 40 znaków
   EN: Lævateinn
   PL: Lævateinn
451. [Słowo kluczowe [MiddleFatherSwordFourOutis] — opis] - 턴 시작 시 전장에 있는 모든 캐릭터에게 화상 3 부여\n- 자신의 기본 스킬이 해당 스킬 등급에 해당하는 레바테인 전용 스킬로 변경됨\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 관통 피해 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherSwordFourOutis].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Inflict 3 Burn on all units on the field\n- Replace this unit's Base Skills with Lævateinn-exclusive Skills corresponding to each Skill's rank\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Pierce damage (rounded down)
   PL: - Na początku tury nakłada Oparzenie 3 na wszystkich na polu bitwy\n- Podst. umiejętności zmieniają się w Lævateinn tej samej rangi\n- Na 4 sumy Oparzenia i Krwawienia wroga obrażenia podst. umiejętności typu Uderzenie +2% (maks. 10%)\n- Trafienie ostatnią monetą podst. umiejętności przy sumie Oparzenia i Krwawienia wroga co najmniej 20: obrażenia od Przebicia równe 10% końcowych obrażeń monety (zaokr. w dół)
452. [Słowo kluczowe [MidFamilyOutis] — nazwa] 가족의 복수
   źródło: BattleKeywords.json :: dataList[id=MidFamilyOutis].name
   kontekst: identyfikator tagu w tekstach: `[MidFamilyOutis]`
   limit: do 40 znaków
   EN: Avenging My Family
   PL: Zemsta za Rodzinę
453. [Słowo kluczowe [MidFamilyOutis] — opis] - 질투 속성의 기본 스킬 피해량 +20%\n- 기본 스킬의 최종 위력 +1
   źródło: BattleKeywords.json :: dataList[id=MidFamilyOutis].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Envy Base Skills deal +20% damage\n- Base Skills gain Final Power +1
   PL: - Obrażenia podstawowych umiejętności typu Zazdrość +20%\n- Moc końcowa podstawowych umiejętności +1
454. [Słowo kluczowe [CountSkillMidOutis] — nazwa] 달아오르는 재미
   źródło: BattleKeywords.json :: dataList[id=CountSkillMidOutis].name
   kontekst: identyfikator tagu w tekstach: `[CountSkillMidOutis]`
   limit: do 40 znaków
   EN: Rising Fever
   PL: Rosnący Zapał
455. [Słowo kluczowe [CountSkillMidOutis] — opis] 아래 조건으로 수치 1 감소 (턴당 1회)\n- ‘원한 스탬핑’ 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수가 6 이상인 턴 종료시\n\n수치가 0이면, ‘포장을 뜯어볼까’를 사용함
   źródło: BattleKeywords.json :: dataList[id=CountSkillMidOutis].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 1 Stack when meeting one of the following conditions (once per turn):\n- Using the "Stamp of Vengeance" Skill (including activation via Counter)\n- At Turn End after activating 6+ Envy A-Reson.\n\nAt 0 Stack, use the "Time to Unpack!" Skill
   PL: Wartość maleje o 1 pod poniższymi warunkami (1 raz na turę)\n- Przy użyciu ‘Stempla zemsty’ (także uruchomionego jako Kontra)\n- Na koniec tury z pełnym rezonansem Zazdrości co najmniej 6\n\nGdy wartość wynosi 0, używa ‘Pora rozpakować!’
456. [Słowo kluczowe [MatchesPersonality] — nazwa] 타오름
   źródło: BattleKeywords.json :: dataList[id=MatchesPersonality].name
   kontekst: identyfikator tagu w tekstach: `[MatchesPersonality]`
   limit: do 40 znaków
   EN: Blazing
   PL: Płomienny Zryw
457. [Słowo kluczowe [MatchesPersonality] — opis] - 속도 최솟값, 최댓값 +1\n- 이번 턴에 처음으로 사용하는 기본 공격 스킬의 최종 위력 +2\n- 해당 스킬 적중시마다 최대 체력의 2%만큼 체력 피해를 입음 (최대 10%, 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음)\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=MatchesPersonality].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- This turn's first-used Base Attack Skill gains Final Power +2\n- Take 2% HP damage On Hit with the affected Skill (max 10%; this damage does not Stagger or reduce this unit's HP below 1)\n- Expires at Turn End
   PL: - Min. i maks. szybkość +1\n- Moc końcowa pierwszej w tej turze podstawowej umiejętności ataku +2\n- Przy każdym trafieniu tą umiejętnością otrzymuje obrażenia HP równe 2% maks. HP (maks. 10%; te obrażenia nie przełamują, a HP nie spada poniżej 1)\n- Znika na koniec tury
458. [Słowo kluczowe [ScratchesHurtID] — nazwa] 찢긴 상처
   źródło: BattleKeywords.json :: dataList[id=ScratchesHurtID].name
   kontekst: identyfikator tagu w tekstach: `[ScratchesHurtID]`
   limit: do 40 znaków
   EN: Avulsion Wound
   PL: Rana Szarpana
459. [Słowo kluczowe [ScratchesHurtID] — opis] - 최댓값 : 3\n- 턴 시작 시, 출혈 2 얻음\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=ScratchesHurtID].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Gain 2 Bleed\n- Turn End: Gain 1 Bind next turn\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Na początku tury zyskuje Krwawienie 2\n- Na koniec tury w następnej turze Spętanie 1\n- Na koniec tury -1
460. [Słowo kluczowe [TiedRopeHonglu] — nazwa] 포박 [홍루]
   źródło: BattleKeywords.json :: dataList[id=TiedRopeHonglu].name
   kontekst: identyfikator tagu w tekstach: `[TiedRopeHonglu]`
   limit: do 40 znaków
   EN: Trussed [Hong Lu]
   PL: Skrępowanie [Hong Lu]
461. [Słowo kluczowe [TiedRopeHonglu] — opis] - 기본값 : 3\n- 속도 최솟값, 최댓값 -2\n- 오만 속성으로 받는 피해량 +10%\n- 부여한 캐릭터가 퇴각 또는 사망하거나, 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 포박이 부여될 경우 교체됨.\n- 버프가 부여된 후, 부여자에게 공격받지 않았다면 턴 종료시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=TiedRopeHonglu].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Min & Max Speed -2\n- Take +10% Pride damage\n- Expires when the inflicter Retreats, is killed, or inflicts it on a different target. Replaced when Trussed by another unit\n- Turn End: Lose 1 Stack if the inflicter did not hit this unit this turn
   PL: - Wartość bazowa: 3\n- Min. i maks. szybkość -2\n- Obrażenia otrzymywane od typu Pycha +10%\n- Znika, gdy nakładający odejdzie, zginie lub nałoży ten efekt na inny cel. Gdy inna postać nałoży swoje Skrępowanie, efekt zostaje zastąpiony.\n- Jeśli po nałożeniu efektu nakładający nie zaatakował celu, na koniec tury wartość maleje o 1
462. [Słowo kluczowe [TiedWithRopeID] — nazwa] 압송 채비
   źródło: BattleKeywords.json :: dataList[id=TiedWithRopeID].name
   kontekst: identyfikator tagu w tekstach: `[TiedWithRopeID]`
   limit: do 50 znaków
   EN: Prisoner Transport Arrangements
   PL: Przygotowania do Eskorty Więźnia
463. [Słowo kluczowe [TiedWithRopeID] — opis] - 기본값 : 1\n- 포박 [홍루]가 부여된 적과 합 진행 시 합 위력 +1\n- 포박 [홍루]가 부여된 적에게 적중시 출혈 1 부여, 호흡 1 얻음 (턴 당 스킬 2개에 발동 가능)\n- 포박이 부여된 대상이 없으면 소멸
   źródło: BattleKeywords.json :: dataList[id=TiedWithRopeID].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 1\n- In a Clash against enemies that have Trussed [Hong Lu], Clash Power +1\n- On Hit against enemies that have Trussed [Hong Lu], inflict 1 Bleed and gain 1 Poise (2 Skills per turn)\n- If there are no Trussed targets, expires
   PL: - Wartość bazowa: 1\n- W starciu z wrogiem z efektem Skrępowanie [Hong Lu] siła starcia +1\n- Przy trafieniu wroga z efektem Skrępowanie [Hong Lu] nakłada Krwawienie 1 i zyskuje Oddech 1 (działa dla 2 umiejętności na turę)\n- Znika, jeśli nikt nie ma Skrępowania
464. [Słowo kluczowe [AengduNewArmIshmael] — nazwa] 도깨비팔
   źródło: BattleKeywords.json :: dataList[id=AengduNewArmIshmael].name
   kontekst: identyfikator tagu w tekstach: `[AengduNewArmIshmael]`
   limit: do 40 znaków
   EN: Dokkaebi Arms
   PL: Ramiona Dokkaebi
465. [Słowo kluczowe [AengduNewArmIshmael] — opis] - 받는 피해 15% 감소\n- 스킬 사용 시 다음 턴에 신속 1 얻음 (턴당 2회)\n- 전투 종료 시 소멸하며, 호흡 횟수 2 얻음
   źródło: BattleKeywords.json :: dataList[id=AengduNewArmIshmael].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take -15% damage\n- On Skill Use, gain 1 Haste next turn (2 times per turn)\n- Combat End: This effect expires, and gain +2 Poise Count
   PL: - Otrzymywane obrażenia -15%\n- Przy użyciu umiejętności zyskuje na następną turę Przyspieszenie 1 (maks. 2 razy na turę)\n- Znika na koniec walki, dając licznik Oddechu 2
466. [Słowo kluczowe [BladelineagePride] — nazwa] 살수본위
   źródło: BattleKeywords.json :: dataList[id=BladelineagePride].name
   kontekst: identyfikator tagu w tekstach: `[BladelineagePride]`
   limit: do 40 znaków
   EN: Bearing of a Salsu
   PL: Postawa Zabójcy
467. [Słowo kluczowe [BladelineagePride] — opis] - 최댓값: 3\n- 수치만큼 공격 레벨 증가\n- 참격 스킬로 공격 적중시 호흡 1 얻음 (턴당 2회)\n- 검계 소속 아군 인격 사망 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BladelineagePride].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain Offense Level for every Stack\n- On Attack Hit using Slash Skills, gain 1 Poise (2 times per turn) \n- Lose 1 Stack when an allied Blade Lineage Identity is defeated
   PL: - Maks. wartość: 3\n- Poziom ataku rośnie o wartość\n- Przy trafieniu umiejętnością typu Cięcie zyskuje Oddech 1 (maks. 2 razy na turę)\n- Po śmierci sojuszniczej Tożsamości z Rodu Ostrza maleje o 1
468. [Słowo kluczowe [WindBladeIshmael] — nazwa] 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불
   źródło: BattleKeywords.json :: dataList[id=WindBladeIshmael].name
   kontekst: identyfikator tagu w tekstach: `[WindBladeIshmael]`
   limit: do 100 znaków
   EN: Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   PL: Warsztat Mook - Ye wz. 2: Dobycie Ostrza / Ciąg: Ogień Dokkaebi
469. [Słowo kluczowe [WindBladeIshmael] — opis] - 최댓값: 20\n- 턴당 최대 10까지 얻을 수 있음\n- 수치 1당, 참격 속성인 기본 공격 스킬의 피해량 +1% (최대 10%)\n- 수치 2당, 수비 스킬의 합 위력 -1 (최대 5)\n- 턴 종료 시 다음 턴에 수치 5당, 신속 1 얻음 (최대 3)
   źródło: BattleKeywords.json :: dataList[id=WindBladeIshmael].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Can gain up to 10 Stacks per turn\n- Slash Base Attack Skills deal +1% damage for every Stack (max 10%)\n- Defense Skills lose 1 Clash Power for every 2 Stacks (max 5)\n- Turn End: Gain 1 Haste next turn for every 5 Stacks (max 3)
   PL: - Maks. wartość: 20\n- Na turę można zyskać maks. 10\n- Za każdy punkt wartości obrażenia podstawowych umiejętności ataku typu Cięcie +1% (maks. 10%)\n- Za każde 2 punkty wartości siła starcia umiejętności obronnych -1 (maks. 5)\n- Na koniec tury na 5 wartości zyskuje na następną turę Przyspieszenie 1 (maks. 3)
470. [Słowo kluczowe [AlcoholKimPersonal] — nazwa] 추모주
   źródło: BattleKeywords.json :: dataList[id=AlcoholKimPersonal].name
   kontekst: identyfikator tagu w tekstach: `[AlcoholKimPersonal]`
   limit: do 40 znaków
   EN: Drink to the Fallen
   PL: Toast za Poległych
471. [Słowo kluczowe [AlcoholKimPersonal] — opis] - 최댓값: 4\n- 턴 시작 시 수치 1당, 호흡 1 얻음\n· 검계 우두머리 뫼르소면, 대신 호흡 2 얻음 \n- 기본 스킬의 크리티컬 피해량 +(자신의 호흡 위력 x 1.5)% (최대 15%)\n- 호흡 위력, 횟수를 얻는 기본 스킬의 합 위력 +1\n- 턴 종료 시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=AlcoholKimPersonal].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn Start: Gain 1 Poise for every Stack\n· Blade Lineage Mentor Meursault gains 2 Poise for every Stack instead\n- Base Skills deal +(Poise on self x 1.5)% damage on Critical Hit (max 15%)\n- Base Skills that gain Poise and Poise Count gain Clash Power +1\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 4\n- Na początku tury za każdy punkt wartości zyskuje Oddech 1\n· Przywódca Rodu Ostrza Meursault zyskuje zamiast tego Oddech 2 \n- Obrażenia krytyczne podstawowych umiejętności +(własna moc Oddechu x 1,5)% (maks. 15%)\n- Siła starcia podstawowych umiejętności dających moc lub licznik Oddechu +1\n- Na koniec tury wartość maleje o 1
472. [Słowo kluczowe [GrudgePersonal] — nazwa] 맺혀가는 응어리
   źródło: BattleKeywords.json :: dataList[id=GrudgePersonal].name
   kontekst: identyfikator tagu w tekstach: `[GrudgePersonal]`
   limit: do 40 znaków
   EN: Growing Resentment
   PL: Narastająca Uraza
473. [Słowo kluczowe [GrudgePersonal] — opis] - 최댓값: 999\n- ‘골단’의 최종 위력이 (수치 / 100)만큼 증가 (최대 6, 소수점 버림)\n- ‘육참’, ‘골단’의 마지막 코인 적중 시 (수치 / 10)%만큼 피해량이 증가하고, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=GrudgePersonal].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 999\n- "To Claim Their Bones" gains (Stack / 100) Final Power (max 6; rounded down)\n- On Hit using the final Coins of either "Yield My Flesh" or "To Claim Their Bones", deal +(Stack / 10)% damage; then, this effect expires
   PL: - Maks. wartość: 999\n- Moc końcowa ‘Zmiażdżyć Kości’ rośnie o (wartość / 100) (maks. 6, z zaokrągleniem w dół)\n- Przy trafieniu ostatnią monetą ‘Poświęcić Ciało’ i ‘Zmiażdżyć Kości’ obrażenia rosną o (wartość / 10)%, a ten efekt znika
474. [Słowo kluczowe [GhostKimPersonal] — nazwa] 원한
   źródło: BattleKeywords.json :: dataList[id=GhostKimPersonal].name
   kontekst: identyfikator tagu w tekstach: `[GhostKimPersonal]`
   limit: do 40 znaków
   EN: Resentment
   PL: Uraza
475. [Słowo kluczowe [GhostKimPersonal] — opis] - 속도 최솟값, 최댓값 +2\n- 공격 적중 시 스킬로 입힌 피해량의 10%만큼 자신의 체력 회복 (스킬당 최대 회복량: 자신의 최대 체력의 50%)
   źródło: BattleKeywords.json :: dataList[id=GhostKimPersonal].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- On Hit, heal HP by 10% of damage dealt using the Skill (can heal up to 50% of this unit's max HP per Skill)
   PL: - Minimalna i maksymalna szybkość +2\n- Po trafieniu odzyskuje HP równe 10% obrażeń zadanych umiejętnością (maks. na umiejętność: 50% własnych maks. HP)
476. [Słowo kluczowe [RootSoupKimPersonal] — nazwa] 한 서린 검집
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimPersonal].name
   kontekst: identyfikator tagu w tekstach: `[RootSoupKimPersonal]`
   limit: do 40 znaków
   EN: Resentful Scabbard
   PL: Pochwa Pełna Żalu
477. [Słowo kluczowe [RootSoupKimPersonal] — opis] - 자신을 포함한 아군이 체력 피해를 받으면, 피해량만큼 맺혀가는 응어리 얻음\n- 추모 패시브가 조건을 무시하고 최대 효과로 발동함\n- 오만 공명 시 자신을 제외한 모든 검계 소속 아군에게 본국검 - 진전 전수를 부여함\n- ‘육참’ 사용 시 이 스킬 종료 시까지\n· 자신의 체력이 10 미만으로 내려가지 않음 (턴당 1회)\n· 합 위력이 (자신의 호흡 위력 / 2)만큼 감소 (소수점 버림)\n- '골단' 사용 시 호흡 4 얻음\n\n※ 본국검 - 진전 전수 효과\n- 기본 공격 스킬의 최종 위력이 (전장의 검계 소속 아군 수 / 3)만큼 증가 (최대 2, 소수점 버림)\n- 자신이 검계 살수면, 기본 스킬의 최종 위력 +1, 피해량 +(120 / 코인 수)%\n- 턴 종료 시 다음 턴에 신속 1 얻고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimPersonal].desc
   limit: do 1060 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When an ally, including this unit, takes HP damage, gain Growing Resentment equal to damage taken\n- In Memoriam Passive now ignores conditionals and activates at max potential\n- When activating Pride Reson., apply Swordplay of the Homeland - The True Essence on all Blade Lineage allies other than this unit\n\n- On Using "Yield My Flesh", until Skill End:\n· This unit's HP does not drop below 10 (once per turn)\n· Lose (Poise on self / 2) Clash Power (rounded down)\n- On Using "To Claim Their Bones", gain 4 Poise\n\n※ Sword of the Homeland - The True Essence effects:\n- Base Attack Skills gain Final Power +(# of Blade Lineage allies on the field / 3) (max 2, rounded down)\n- If this unit is a Blade Lineage Salsu, Base Skills gain Final Power +1 and deal +(120 / # of Coins)% damage\n- Turn End: Gain 1 Haste next turn and this effect expires
   PL: - Gdy jednostka lub sojusznik otrzyma obrażenia HP, zyskuje Narastającą Urazę równą tym obrażeniom\n- Pasywka ‘Ku Pamięci’ aktywuje się z maksymalnym efektem, ignorując warunki\n- Przy rezonansie Pychy nakłada na wszystkich innych sojuszników z Rodu Ostrza efekt Ojczysta szermierka - Przekaz: Natarcie\n- Przy użyciu ‘Poświęcić Ciało’ do końca tej umiejętności\n· Własne HP nie spada poniżej 10 (1 raz na turę)\n· Siła starcia maleje o (własna moc Oddechu / 2) (z zaokrągleniem w dół)\n- Przy użyciu ‘Zmiażdżyć Kości’ zyskuje Oddech 4\n\n※ Efekt Ojczysta szermierka - Przekaz: Natarcie\n- Moc końcowa podstawowych umiejętności ataku rośnie o (liczba sojuszników z Rodu Ostrza na polu walki / 3) (maks. 2, z zaokrągleniem w dół)\n- Jeśli jednostka to Salsu Rodu Ostrza, moc końcowa podstawowych umiejętności +1, obrażenia +(120 / liczba monet)%\n- Na koniec tury zyskuje na następną turę Przyspieszenie 1, po czym ten efekt znika
478. [Słowo kluczowe [RootSoupKimSatgat] — nazwa] 본국검 - 진전 전수
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimSatgat].name
   kontekst: identyfikator tagu w tekstach: `[RootSoupKimSatgat]`
   limit: do 60 znaków
   EN: Sword of the Homeland - The True Essence
   PL: Ojczysta szermierka - Przekaz: Natarcie
479. [Słowo kluczowe [RootSoupKimSatgat] — opis] - 기본 공격 스킬의 최종 위력이 (전장의 검계 소속 아군 수 / 3)만큼 증가 (최대 2, 소수점 버림)\n- 자신이 검계 살수면, 기본 스킬의 최종 위력 +1, 피해량 +(120 / 코인 수)%\n- 턴 종료 시 다음 턴에 신속 1 얻고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RootSoupKimSatgat].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Attack Skills gain Final Power +(# of Blade Lineage allies on the field / 3) (max 2, rounded down)\n- If this unit is a Blade Lineage Salsu, Base Skills gain Final Power +1 and deal +(120 / # of Coins)% damage\n- Turn End: Gain 1 Haste next turn and this effect expires
   PL: - Moc końcowa podstawowych umiejętności ataku rośnie o (liczba sojuszników z Rodu Ostrza na polu walki / 3) (maks. 2, z zaokrągleniem w dół)\n- Jeśli jednostka to Salsu Rodu Ostrza, moc końcowa podstawowych umiejętności +1, obrażenia +(120 / liczba monet)%\n- Na koniec tury zyskuje na następną turę Przyspieszenie 1, po czym ten efekt znika
480. [Słowo kluczowe [BongukGiftEnhance] — nazwa] 본국검 - 격법 전수
   źródło: BattleKeywords.json :: dataList[id=BongukGiftEnhance].name
   kontekst: identyfikator tagu w tekstach: `[BongukGiftEnhance]`
   limit: do 50 znaków
   EN: Sword of the Homeland - Striking
   PL: Ojczysta szermierka - Przekaz: Cios
481. [Słowo kluczowe [BongukGiftEnhance] — opis] - 최댓값: 1\n- 더하기 코인 위력 +1, 크리티컬 피해량 +15%\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=BongukGiftEnhance].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Plus Coin Power +1, deal +15% damage on Critical Hit\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Moc monety dodatniej +1, obrażenia krytyczne +15%\n- Znika na koniec tury
482. [Słowo kluczowe [DuelEdgeAlly] — nazwa] 결투 고조
   źródło: BattleKeywords.json :: dataList[id=DuelEdgeAlly].name
   kontekst: identyfikator tagu w tekstach: `[DuelEdgeAlly]`
   limit: do 40 znaków
   EN: The Duel Escalates
   PL: Wzmagający się Pojedynek
483. [Słowo kluczowe [DuelEdgeAlly] — opis] - 거미집 엄지 제자 히스클리프의 스킬, 패시브 효과에 영향을 끼침\n- 턴당 최대 3까지 얻을 수 있음\n- 최댓값 : 5
   źródło: BattleKeywords.json :: dataList[id=DuelEdgeAlly].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Affects The House of Spiders: The Thumb Apprentice Heathcliff's Skills and Passive effects\n- Can gain up to 3 Stacks per turn\n- Max Stack: 5
   PL: - Wpływa na efekty umiejętności i pasywek Ucznia Kciuka Heathcliffa (Dom Pająków)\n- Można zyskać maks. 3 na turę\n- Maks. wartość: 5
484. [Słowo kluczowe [DuelEdgeAlly] — podsumowanie] 거미집 엄지 제자 히스클리프의 스킬, 패시브 효과에 영향을 끼침
   źródło: BattleKeywords.json :: dataList[id=DuelEdgeAlly].summary
   limit: do 120 znaków
   EN: Affects The House of Spiders: The Thumb Apprentice Heathcliff's Skills and Passive effects
   PL: Wpływa na umiejętności i pasywki Ucznia Kciuka Heathcliffa (Dom Pająków)
485. [Słowo kluczowe [SeveredTendonAlly] — nazwa] 힘줄 절단
   źródło: BattleKeywords.json :: dataList[id=SeveredTendonAlly].name
   kontekst: identyfikator tagu w tekstach: `[SeveredTendonAlly]`
   limit: do 40 znaków
   EN: Severed Tendon
   PL: Przecięte Ścięgno
486. [Słowo kluczowe [SeveredTendonAlly] — opis] - 기본 위력 -1\n- 턴 종료 시, 사라짐\n- 최댓값 : 1
   źródło: BattleKeywords.json :: dataList[id=SeveredTendonAlly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Power -1\n- Expires at Turn End\n- Max Stack: 1
   PL: - Moc bazowa -1\n- Znika na koniec tury\n- Maks. wartość: 1
487. [Słowo kluczowe [SeveredTendonAlly] — podsumowanie] 기본 위력 -1
   źródło: BattleKeywords.json :: dataList[id=SeveredTendonAlly].summary
   limit: do 120 znaków
   EN: Base Power -1
   PL: Moc bazowa -1
488. [Słowo kluczowe [EvolvingManual] — nazwa] 완성되어가는 교본
   źródło: BattleKeywords.json :: dataList[id=EvolvingManual].name
   kontekst: identyfikator tagu w tekstach: `[EvolvingManual]`
   limit: do 40 znaków
   EN: Maturing Textbook
   PL: Dopełniający się Podręcznik
489. [Słowo kluczowe [EvolvingManual] — opis] - 기본 스킬의 피해량 +(10 + (수치 x 5))%\n- 턴당 최대 2까지 얻을 수 있음\n- 최댓값 : 3
   źródło: BattleKeywords.json :: dataList[id=EvolvingManual].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skills deal +(10 + (Stack x 5))% damage\n- Can gain up to 2 Stacks per turn\n- Max Stack: 3
   PL: - Obrażenia podstawowych umiejętności +(10 + (wartość x 5))%\n- Można zyskać maks. 2 na turę\n- Maks. wartość: 3
490. [Słowo kluczowe [EvolvingManual] — podsumowanie] 기본 스킬의 피해량이 증가
   źródło: BattleKeywords.json :: dataList[id=EvolvingManual].summary
   limit: do 120 znaków
   EN: Base Skills deal more damage
   PL: Obrażenia podstawowych umiejętności rosną
491. [Słowo kluczowe [ObsessionAndGreedRodion] — nazwa] 신(心) - 불명예
   źródło: BattleKeywords.json :: dataList[id=ObsessionAndGreedRodion].name
   kontekst: identyfikator tagu w tekstach: `[ObsessionAndGreedRodion]`
   limit: do 40 znaków
   EN: Shin (心) - Disgrace
   PL: Shin - Hańba
492. [Słowo kluczowe [ObsessionAndGreedRodion] — opis] - 속도 최솟값, 최댓값 1 증가\n- 기본 스킬로 부여하는 진동, 화상 위력과 횟수 부여량 +1\n- 자신의 호흡 위력 3당, 가하는 피해량 +3% (최대 15%)
   źródło: BattleKeywords.json :: dataList[id=ObsessionAndGreedRodion].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Base Skills inflict +1 more Tremor and Burn Potency and Count\n- Deal +3% damage for every 3 Poise Potency on self (max 15%)
   PL: - Minimalna i maksymalna szybkość +1\n- Nakładana podstawowymi umiejętnościami moc i licznik Drżenia oraz Oparzenia +1\n- Zadawane obrażenia +3% za każde 3 punkty własnej mocy Oddechu (maks. 15%)
493. [Słowo kluczowe [FutureEyeOnRodion] — nazwa] 예지안
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOnRodion].name
   kontekst: identyfikator tagu w tekstach: `[FutureEyeOnRodion]`
   limit: do 40 znaków
   EN: Eye of Precognition
   PL: Oko Przewidywania
494. [Słowo kluczowe [FutureEyeOnRodion] — opis] - 최댓값: 30\n- 턴당 최대 10까지 감소할 수 있음
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOnRodion].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Can lose up to 10 Stacks per turn
   PL: - Maks. wartość: 30\n- W turze może zmaleć maks. o 10
495. [Słowo kluczowe [FutureEyeOffRodion] — nazwa] 예지안 과열
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOffRodion].name
   kontekst: identyfikator tagu w tekstach: `[FutureEyeOffRodion]`
   limit: do 50 znaków
   EN: Eye of Precognition - Overheat
   PL: Przegrzane Oko Przewidywania
496. [Słowo kluczowe [FutureEyeOffRodion] — opis] - 최댓값: 30\n- 공격 레벨 +3, 방어 레벨 -3\n- 턴 시작 시 10 증가\n- 수치가 30이면, '예지안'으로 변환
   źródło: BattleKeywords.json :: dataList[id=FutureEyeOffRodion].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Offense Level +3, Defense Level -3\n- Turn Start: Gain 10 Stacks\n- At 30 Stacks, convert into "Eye of Precognition"
   PL: - Maks. wartość: 30\n- Poziom ataku +3, poziom obrony -3\n- Na początku tury rośnie o 10\n- Przy wartości 30 przekształca się w ‘Oko Przewidywania’
497. [Słowo kluczowe [LookingFutureRodion] — nazwa] 가속하는 미래
   źródło: BattleKeywords.json :: dataList[id=LookingFutureRodion].name
   kontekst: identyfikator tagu w tekstach: `[LookingFutureRodion]`
   limit: do 40 znaków
   EN: Accelerating Future
   PL: Przyspieszająca Przyszłość
498. [Słowo kluczowe [LookingFutureRodion] — opis] - 최댓값: 5\n- 수치 1당, 기본 스킬로 가하는 피해량 +3% (최대 15%)\n- 수치 2당, 기본 스킬의 합 위력 +1\n- 수치가 5면, 기본 스킬의 코인 위력 +1\n- 스킬 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=LookingFutureRodion].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Base Skills deal +3% damage for every Stack (max 15%)\n- Base Skill Clash Power +1 for every 2 Stacks\n- At 5 Stacks, Base Skill Coin Power +1\n- Expires at Skill End
   PL: - Maks. wartość: 5\n- Obrażenia zadawane podstawowymi umiejętnościami +3% za każdy punkt wartości (maks. 15%)\n- Za każde 2 punkty wartości siła starcia podstawowych umiejętności +1\n- Przy wartości 5 moc monety podstawowych umiejętności +1\n- Znika na koniec umiejętności
499. [Słowo kluczowe [TeachersPreyRodion] — nazwa] 사냥 표적
   źródło: BattleKeywords.json :: dataList[id=TeachersPreyRodion].name
   kontekst: identyfikator tagu w tekstach: `[TeachersPreyRodion]`
   limit: do 40 znaków
   EN: Game Target
   PL: Cel Polowania
500. [Słowo kluczowe [TeachersPreyRodion] — opis] - 거미집 엄지 아비 로쟈에게 기본 스킬로 받는 피해량 +15%
   źródło: BattleKeywords.json :: dataList[id=TeachersPreyRodion].desc
   limit: do 130 znaków
   EN: - Take +15% damage from Base Skills used by The House of Spiders: The Thumb Nursefather Rodion
   PL: - Obrażenia otrzymywane od podstawowych umiejętności Ojca Kciuka Rodion (Dom Pająków) +15%
501. [Słowo kluczowe [StigmaWorkshopHandStep1] — nazwa] 새벽불
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep1].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopHandStep1]`
   limit: do 40 znaków
   EN: Light of Daybreak
   PL: Ogień Jutrzenki
502. [Słowo kluczowe [StigmaWorkshopHandStep1] — opis] - 최댓값: 30\n- 턴당 최대 20까지 얻을 수 있음\n- 턴 시작 시 수치 5당, 화상 1 얻은 뒤 수치 10당, 자신의 화상 횟수 1 증가\n- 기본 공격 스킬 적중 시 (1 + 대상의 화상 위력 / 3)만큼 수치 증가 (최대 3)\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Can gain up to 20 Stack per turn\n- Turn Start: Gain 1 Burn for every 5 Stack; then, gain +1 Burn Count for every 10 Stack\n- On Hit using a Base Attack Skill, gain (1 + (Burn on target / 3)) Stack (max 3)\n- At 10+ Stack, Base Skills inflict +1 more Burn Potency on enemies\n- At 20+ Stack, Base Skills inflict +1 more Burn Count on enemies
   PL: - Maks. wartość: 30\n- Można zyskać maks. 20 na turę\n- Na początku tury za każde 5 punktów wartości zyskuje Oparzenie 1, a potem za każde 10 punktów wartości licznik własnego Oparzenia rośnie o 1\n- Po trafieniu podstawową umiejętnością ataku wartość rośnie o (1 + moc Oparzenia celu / 3) (maks. 3)\n- Przy wartości co najmniej 10 moc Oparzenia nakładana na wrogów podstawowymi umiejętnościami +1\n- Przy wartości co najmniej 20 licznik Oparzenia nakładany na wrogów podstawowymi umiejętnościami +1
503. [Słowo kluczowe [StigmaWorkshopHandStep1] — podsumowanie] 적중 시 수치 증가\n조건 만족 시 화상 위력, 횟수 부여량 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Stack On Hit\nWhen conditions are met, inflict more Burn Potency and Count
   PL: Po trafieniu wartość rośnie\nPo spełnieniu warunku rośnie nakładana moc i licznik Oparzenia
504. [Słowo kluczowe [StigmaWorkshopHandStep1] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep1].flavor
   limit: do 120 znaków
   EN: The first flare of dawn is not a fire that scorches, but one that casts its glow on people.
   PL: Ogień rozjaśniający świt nie jest ogniem, który coś spala, lecz ogniem, który kogoś oświetla.
505. [Słowo kluczowe [StigmaWorkshopHandStep2] — nazwa] 새벽불
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep2].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopHandStep2]`
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Słowo kluczowe [StigmaWorkshopHandStep2] — opis] - 최댓값: 30\n- 턴당 최대 20까지 얻을 수 있음\n- 턴 시작 시 수치 5당, 화상 1 얻은 뒤 수치 10당, 자신의 화상 횟수 1 증가\n- 기본 공격 스킬 적중 시 (1 + 대상의 화상 위력 / 3)만큼 수치 증가 (최대 3)\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep2].desc
   (powtórzenie elementu 502 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Słowo kluczowe [StigmaWorkshopHandStep2] — podsumowanie] 적중 시 수치 증가\n조건 만족 시 화상 위력, 횟수 부여량 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep2].summary
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Słowo kluczowe [StigmaWorkshopHandStep2] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep2].flavor
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Słowo kluczowe [StigmaWorkshopHandStep3] — nazwa] 새벽불
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep3].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopHandStep3]`
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Słowo kluczowe [StigmaWorkshopHandStep3] — opis] - 최댓값: 30\n- 턴당 최대 20까지 얻을 수 있음\n- 턴 시작 시 수치 5당, 화상 1 얻은 뒤 수치 10당, 자신의 화상 횟수 1 증가\n- 기본 공격 스킬 적중 시 (1 + 대상의 화상 위력 / 3)만큼 수치 증가 (최대 3)\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep3].desc
   (powtórzenie elementu 502 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Słowo kluczowe [StigmaWorkshopHandStep3] — podsumowanie] 적중 시 수치 증가\n조건 만족 시 화상 위력, 횟수 부여량 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep3].summary
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Słowo kluczowe [StigmaWorkshopHandStep3] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopHandStep3].flavor
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Słowo kluczowe [DawnLight] — nazwa] 새벽맞이
   źródło: BattleKeywords.json :: dataList[id=DawnLight].name
   kontekst: identyfikator tagu w tekstach: `[DawnLight]`
   limit: do 40 znaków
   EN: Dawnherald
   PL: Witanie Brzasku
514. [Słowo kluczowe [DawnLight] — opis] - 최댓값: 3\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬로 가하는 피해량 +10%\n· 해당 스킬이 분노 속성 스킬일 경우 대신 피해량 +15%\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬의 합 위력 +1\n· 새벽 사무소 소속 인격이면, 대신 기본 위력 +1 \n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=DawnLight].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn' deal +10% damage\n· If the said Skill is a Wrath Skill, deal +15% damage instead\n\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn', gain Clash Power +1\n· If this unit is a Dawn Office Identity, gain Base Power +1 instead\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Obrażenia zadawane podstawowymi umiejętnościami nakładającymi moc Oparzenia, licznik Oparzenia lub specjalne Oparzenie +10%\n· Jeśli to umiejętność typu Gniew, zamiast tego obrażenia +15%\n- Siła starcia podstawowych umiejętności nakładających moc Oparzenia, licznik Oparzenia lub specjalne Oparzenie +1\n· U Tożsamości Biura Jutrzenka zamiast tego moc bazowa +1 \n- Na koniec tury maleje o 1
515. [Słowo kluczowe [DawnLight] — tekst klimatyczny] “무작정 불태우기만 하는 불길이 만사는 아니야. 이런 열을 다루는 무기를 휘두를 때는 상황에 따라 열을 언제, 얼마나 올리는지가 중요하거든.”\n”내가 타이밍이 중요하다고 매번 말하는 이유가 그거야. 열을 다루는 무기만의 절묘하고 섬세한 감각이 있어. 하지만 모든 열을 다해 불사를 때에는 온 힘을 다하도록… 뭐? 가장 그 감각을 잘 다루는 해결사가 누구냐고?”\n”흐음… 이 분야에서 최고는 주홍십자겠지?”
   źródło: BattleKeywords.json :: dataList[id=DawnLight].flavor
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Burn, burn, burn—y'see, Kid, fire's not the be-all, end-all solution to every problem you've got. When it comes to using heat-modulating weapons like these, the deciding factors often come down to <i>when</i> to spark the flame, and <i>how hot</i> you let it burn.\n"Yeah, that's why I'm always chewing your ear off about how important it is to feel the 'moment' that comes with the territory of using heat-modulating weapons. But on the other hand... when that 'moment' tells you to burn it all down, don't hold back and just let it rip. ... Hm? Oh, you want to know who's the best in the field?"\n"Hmm, let's see... Well, the best of the best's got to be the Vermilion Cross, I'd wager."
   PL: “Płomień, który tylko pali na oślep, to nie wszystko. Kiedy wymachujesz bronią panującą nad takim żarem, ważne jest, kiedy i jak bardzo go podkręcisz.”\n”Właśnie dlatego ciągle ci powtarzam, że liczy się wyczucie chwili. Broń władająca żarem ma swój subtelny, niezrównany smak. Ale kiedy palisz całym żarem, to całym sobą… co? Który Fikser najlepiej nim włada?”\n”Hmm… W tej dziedzinie najlepszy jest chyba Cynobrowy Krzyż.”
516. [Słowo kluczowe [RunSinclair] — nazwa] 도주 장치
   źródło: BattleKeywords.json :: dataList[id=RunSinclair].name
   kontekst: identyfikator tagu w tekstach: `[RunSinclair]`
   limit: do 40 znaków
   EN: Escape Apparatus
   PL: Mechanizm Ucieczki
517. [Słowo kluczowe [RunSinclair] — opis] - 체력이 10이 되는 피해를 받으면, 해당 턴 동안 체력이 10 미만으로 감소하지 않음\n- 위 효과가 발동한 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음, 이탈이 불가능한 전투에서는 이탈 효과가 발동되지 않으며 턴 종료 시 소멸)\n\n- 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동\n  (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n- 전투 복귀 시 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨\n  (정신력이 0 미만이면, 0으로 초기화)
   źródło: BattleKeywords.json :: dataList[id=RunSinclair].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When this unit takes damage that brings its HP down to 10, this unit's HP does not drop below 10 for the turn\n- Turn End after the above effect activates: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death; in Encounters where Retreat is disabled, the Retreat effect does not activate and expires at Turn End)\n  · In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n  · When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Po otrzymaniu obrażeń sprowadzających HP do 10 przez całą tę turę HP nie spada poniżej 10\n- Na koniec tury, w której zadziałał powyższy efekt, wychodzi z przełamania i opuszcza walkę (nie dotyczy przełamania wymuszonego, nie liczy się jako śmierć; w walkach bez możliwości odwrotu opuszczenie walki nie następuje, a efekt znika na koniec tury)\n\n- W walce ciągłej przy wycofaniu przekazuje liczbę swoich slotów rezerwowemu, zostaje zastąpiony i trafia na koniec listy rezerwy\n  (bez dostępnego rezerwowego w następnej turze opuszcza walkę. Powroty następują w kolejności wycofań)\n- Po powrocie do walki usuwa wszystkie nałożone efekty poza częścią z nich, zachowując HP i Poczytalność z chwili wycofania\n  (Poczytalność poniżej 0 zostaje wyzerowana)
518. [Słowo kluczowe [RunSinclair] — tekst klimatyczny] ‘…살아남아라.’
   źródło: BattleKeywords.json :: dataList[id=RunSinclair].flavor
   limit: do 120 znaków
   EN: '... Live.'
   PL: ‘…Przeżyj.’
519. [Słowo kluczowe [FireField] — nazwa] 작열지대
   źródło: BattleKeywords.json :: dataList[id=FireField].name
   kontekst: identyfikator tagu w tekstach: `[FireField]`
   limit: do 40 znaków
   EN: Scorchfield
   PL: Strefa Żaru
520. [Słowo kluczowe [FireField] — opis] - 최댓값: 999\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=FireField].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 999\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Maks. wartość: 999\n- Gromadzi obrażenia od Oparzenia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci
521. [Słowo kluczowe [FireField] — tekst klimatyczny] 뜨거운 열기로 격해진 불의 바람은, 거리낌 없이 숲을 태우고 그곳의 인간과 짐승들을 떠나게 만들지니.
   źródło: BattleKeywords.json :: dataList[id=FireField].flavor
   limit: do 150 znaków
   EN: Heat turns air into a breeze, a gust, a firestorm, scorching the forest with abandon as men and beasts alike depart.
   PL: Ognisty wiatr, rozjątrzony palącym żarem, bez wahania spali las i przepędzi z niego ludzi i zwierzęta.
522. [Słowo kluczowe [DawnGregor] — nazwa] 새벽에서 노을로
   źródło: BattleKeywords.json :: dataList[id=DawnGregor].name
   kontekst: identyfikator tagu w tekstach: `[DawnGregor]`
   limit: do 40 znaków
   EN: From Dawnbreak to Sunset
   PL: Od Brzasku po Zachód
523. [Słowo kluczowe [DawnGregor] — opis] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 5 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 25 미만으로 감소하지 않음\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 15% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 1 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnGregor].desc
   limit: do 1100 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 5 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 25\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 15% of max HP\n  · When hit while this unit has Shield, inflict 1 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Jeśli są co najmniej 3 progi przełamania, usuwa pierwszy z nich\n- Na koniec tury w stanie przełamania wychodzi z niego, a przy stopniu synchronizacji Tożsamości co najmniej 3 zmienia 1 podstawową umiejętność w Umiejętność 3\n(nie dotyczy przełamania wymuszonego, 1 raz na walkę, najpierw umiejętność najniższej rangi)\n\n- Na początku tury odzyskuje 5 pkt Poczytalności\n- Dzięki pasywce ‘Niestabilna Skorupa Ego’, efektom podstawowych umiejętności ataku i efektowi Niestabilna Namiętność Poczytalność nie spada poniżej 25\n\n- W stanie niestabilnego E.G.O::Woskowe Skrzydła dodatkowo:\n· Na początku tury zyskuje Tarczę równą 15% maks. HP\n· Po przyjęciu ciosu, dopóki trwa Tarcza, nakłada na atakującego Oparzenie 1 (2 razy na turę)\n· Aktywuje w tym miejscu Strefę Żaru\n\n※ Efekt Strefy Żaru\n- Gromadzi obrażenia od Oparzenia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci
524. [Słowo kluczowe [DawnGregor] — tekst klimatyczny] “허. 역시 향이 좋군. 쌍화차 타는 실력만큼은 특색이야. 특색 노란쌍화….”\n”내가 옆에 붙어서 가르쳐줄 테니, 잘 따라만 오면 좋겠군. 결국 모든 건 타이밍인데… 쌍화차에서 느껴지는 이 절묘한 타이밍이 심상치가 않아.”
   źródło: BattleKeywords.json :: dataList[id=DawnGregor].flavor
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah... What a pleasant aroma. You're practically a Color Fixer when it comes to brewing ssanghwa-cha, you know that? I hereby anoint you Color Fixer "The Yellow Ssanghwa..."\n"That's settled, then. I'll be tutoring you myself, so you'd better keep up. I see real potential in you, Kid—your ssanghwa-cha brewing skills have this instinctive grasp of the 'moment'... And being able to recognize that 'moment' is the key to just about everything."
   PL: “Ha. Jak zwykle pięknie pachnie. Parzysz ziołową herbatę jak Barwny Fikser. Barwny Żółtek…”\n”Stanę obok i cię nauczę, tylko uważnie słuchaj. Ostatecznie wszystko to kwestia wyczucia chwili… a to niesamowite wyczucie, jakie czuć w tej herbacie, to nie byle co.”
525. [Słowo kluczowe [DawnFaust] — nazwa] 정오
   źródło: BattleKeywords.json :: dataList[id=DawnFaust].name
   kontekst: identyfikator tagu w tekstach: `[DawnFaust]`
   limit: do 40 znaków
   EN: High Noon
   PL: Samo Południe
526. [Słowo kluczowe [DawnFaust] — opis] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +2, 피해량 +(45/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +100%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 불안정한 격정이 3 이상이면, 사용 시 작열지대를 최대 100 소모\n· 소모한 수치 1당, 피해량 +1% (최대 100%)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnFaust].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +2 and deal +(45 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +100% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: At 3+ Volatile Passion, consume up to 100 Scorchfield\n· Deal +1% damage for every Scorchfield consumed (max 100%)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna szybkość +2\n- Przy użyciu podstawowej umiejętności ataku moc bazowa +2, obrażenia +(45/liczba monet)%\n\n- ‘Ostrze Barwy Zachodu’ zyskuje efekt:\n· Po trafieniu ostatnią monetą, jeśli Oparzenie celu wynosi co najmniej 15, wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1\n\n- ‘Płonący Cios’ zyskuje efekty:\n· Obrażenia +100%\n· Przy użyciu wszystkie monety zmieniają się w Niezniszczalne Monety\n· Po trafieniu wroga wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1\n· Przy Niestabilnej Namiętności co najmniej 3 przy użyciu zużywa maks. 100 wartości Strefy Żaru\n· Obrażenia +1% za każdy zużyty punkt (maks. 100%)\n\n※ Efekt Strefy Żaru\n- Gromadzi obrażenia od Oparzenia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci
527. [Słowo kluczowe [DawnFaust] — podsumowanie] 기본 공격 스킬 강화
   źródło: BattleKeywords.json :: dataList[id=DawnFaust].summary
   limit: do 120 znaków
   EN: Strengthen Base Attack Skills
   PL: Wzmocnienie podstawowych umiejętności ataku
528. [Słowo kluczowe [DawnFaust] — tekst klimatyczny] “의뢰가 일찍 끝났군요. 그리고 날이 좋습니다. 다 같이 점심을 먹으러 가죠.”
   źródło: BattleKeywords.json :: dataList[id=DawnFaust].flavor
   limit: do 180 znaków
   EN: "The request has been resolved ahead of schedule, and the weather conditions are optimal today for a team lunch. Shall we all proceed?"
   PL: “Zlecenie skończyło się wcześniej. I pogoda dopisuje. Chodźmy wszyscy razem na obiad.”
529. [Słowo kluczowe [DawnGregorDying] — nazwa] 타오르는 노을
   źródło: BattleKeywords.json :: dataList[id=DawnGregorDying].name
   kontekst: identyfikator tagu w tekstach: `[DawnGregorDying]`
   limit: do 40 znaków
   EN: Blazing Sunset
   PL: Płonący Zachód
530. [Słowo kluczowe [DawnGregorDying] — opis] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 8 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 45 미만으로 감소하지 않음\n\n- 턴 시작 시 불안정 E.G.O::밀랍날개 상태가 되며, 최대 체력의 50%만큼 체력 회복, 정신력 최대치로 회복 (전투당 1회)\n- 턴 시작 시 정신력이 0 이하여도 불안정 E.G.O::밀랍날개 상태가 유지됨\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 20% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 2 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnGregorDying].desc
   limit: do 1370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 8 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 45\n\n- Turn Start: enter the Volatile E.G.O::Waxen Pinion State, heal 50% HP, and heal SP to max (once per Encounter)\n- Volatile E.G.O::Waxen Pinion State is maintained even when this unit has 0 or lower SP at Turn Start\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 20% of max HP\n  · When hit while this unit has Shield, inflict 2 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Jeśli są co najmniej 3 progi przełamania, usuwa pierwszy z nich\n- Na koniec tury w stanie przełamania wychodzi z niego, a przy stopniu synchronizacji Tożsamości co najmniej 3 zmienia 1 podstawową umiejętność w Umiejętność 3\n(nie dotyczy przełamania wymuszonego, 1 raz na walkę, najpierw umiejętność najniższej rangi)\n\n- Na początku tury odzyskuje 8 pkt Poczytalności\n- Dzięki pasywce ‘Niestabilna Skorupa Ego’, efektom podstawowych umiejętności ataku i efektowi Niestabilna Namiętność Poczytalność nie spada poniżej 45\n\n- Na początku tury wchodzi w stan niestabilnego E.G.O::Woskowe Skrzydła, odzyskuje HP równe 50% maks. HP, a Poczytalność do maksimum (1 raz na walkę)\n- Stan niestabilnego E.G.O::Woskowe Skrzydła utrzymuje się, nawet jeśli na początku tury Poczytalność wynosi 0 lub mniej\n\n- W stanie niestabilnego E.G.O::Woskowe Skrzydła dodatkowo:\n· Na początku tury zyskuje Tarczę równą 20% maks. HP\n· Po przyjęciu ciosu, dopóki trwa Tarcza, nakłada na atakującego Oparzenie 2 (2 razy na turę)\n· Aktywuje w tym miejscu Strefę Żaru\n\n※ Efekt Strefy Żaru\n- Gromadzi obrażenia od Oparzenia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci
531. [Słowo kluczowe [DawnGregorDying] — tekst klimatyczny] “아직 가르쳐주실 게 많이 남았다고 말씀하셨잖아요…”\n아침을 열던 새벽은 언제까지 그 자리에 있지 않고, 저녁을 여는 노을을 남기고 사라진다.
   źródło: BattleKeywords.json :: dataList[id=DawnGregorDying].flavor
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Master, please... I still have so much to learn... You said it yourself..."\nDawn is a fleeting thing; it soon gives way to morning and fades into daylight, with a promise of sunset that will bring about the evening.
   PL: “Przecież mówił mistrz, że jeszcze tyle zostało do nauczenia…”\nBrzask, który otwierał poranek, nie zostaje na swoim miejscu na zawsze. Znika, zostawiając po sobie zachód otwierający wieczór.
532. [Słowo kluczowe [DawnFaustDying] — nazwa] 고독한 정오
   źródło: BattleKeywords.json :: dataList[id=DawnFaustDying].name
   kontekst: identyfikator tagu w tekstach: `[DawnFaustDying]`
   limit: do 40 znaków
   EN: Loneliness at High Noon
   PL: Samotne Południe
533. [Słowo kluczowe [DawnFaustDying] — opis] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +3, 피해량 +(90/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +150%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 사용 시 작열지대를 최대 100 소모하고 소모한 수치 1당, 피해량 +1.5% (최대 150%)\n\n- 이번 턴에 체력이 0이 되는 피해를 받았을 때, 피해로 인한 흐트러짐 상태를 해제하고 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: BattleKeywords.json :: dataList[id=DawnFaustDying].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +3 and deal +(90 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +150% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: Consume up to 100 Scorchfield and deal +1.5% damage for every Scorchfield consumed (max 150%)\n\n- When this unit takes damage that brings its HP down to 0 this turn, this unit's HP cannot drop below 1 for the turn, and recovers from Stagger when Staggered due to damage (once per Encounter)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna szybkość +2\n- Przy użyciu podstawowej umiejętności ataku moc bazowa +3, obrażenia +(90/liczba monet)%\n\n- ‘Ostrze Barwy Zachodu’ zyskuje efekt:\n· Po trafieniu ostatnią monetą, jeśli Oparzenie celu wynosi co najmniej 15, wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1\n\n- ‘Płonący Cios’ zyskuje efekty:\n· Obrażenia +150%\n· Przy użyciu wszystkie monety zmieniają się w Niezniszczalne Monety\n· Po trafieniu wroga wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1\n· Przy użyciu zużywa maks. 100 wartości Strefy Żaru; obrażenia +1,5% za każdy zużyty punkt (maks. 150%)\n\n- Po otrzymaniu w tej turze obrażeń sprowadzających HP do 0 wychodzi ze spowodowanego nimi przełamania i przez całą tę turę HP nie spada poniżej 1 (1 raz na walkę)\n\n※ Efekt Strefy Żaru\n- Gromadzi obrażenia od Oparzenia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci
534. [Słowo kluczowe [DawnFaustDying] — podsumowanie] 기본 공격 스킬 강화
   źródło: BattleKeywords.json :: dataList[id=DawnFaustDying].summary
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Słowo kluczowe [DawnFaustDying] — tekst klimatyczny] “고독이 무엇인지 아시나요? 떠나버린 사람과는 해가 가장 높이 떴을 때, 더 이상 함께 식사를 할 수 없다는 것… 제게는 그것이 고독이더군요. 되도록… 싱클레어, 당신만큼은 고독이라는 것을 이해할 일이 없길 바라죠.”
   źródło: BattleKeywords.json :: dataList[id=DawnFaustDying].flavor
   limit: do 470 znaków
   EN: "Do you understand what 'loneliness' means, Sinclair? Loneliness is being bathed in the light of the sun at high noon, only to realize that the ones you would have shared a luncheon with have departed you. That is how I would put into words the concept of 'loneliness'—for me, at least. I do hope, Sinclair, that you will never have cause to understand that concept."
   PL: “Czy wiesz, czym jest samotność? Z kimś, kto odszedł, nie można już zjeść posiłku, gdy słońce stoi najwyżej… Dla mnie to właśnie jest samotność. Obyś… ty, Sinclair, nigdy nie musiał zrozumieć, czym jest samotność.”
536. [Słowo kluczowe [DawnTeam] — nazwa] 새벽 사무소
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].name
   kontekst: identyfikator tagu w tekstach: `[DawnTeam]`
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
537. [Słowo kluczowe [DawnTeam] — opis] - 최댓값: 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 정신력 5 회복\n- 턴 시작 시 자신을 제외하고 '새벽 사무소'를 보유한 아군 인격이 모두 사망했으면 소멸
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 1 Offense Level for every Stack\n- Turn Start: At 3 Stack, heal 5 SP\n- Turn Start: If all other allied Identities that have "Dawn Office" are defeated, expires
   PL: - Maks. wartość: 3\n- Poziom ataku +1 za każdy punkt wartości\n- Przy wartości 3 na początku tury odzyskuje 5 pkt Poczytalności\n- Znika, jeśli na początku tury zginęły wszystkie inne sojusznicze Tożsamości z efektem ‘Biuro Jutrzenka’
538. [Słowo kluczowe [DawnTeam] — tekst klimatyczny] 이 거울세계의 새벽 사무소는 다른 거울세계에 비해 아직 열기가 완전히 식지 않았다. 그렇기에 사무소를 책임지는 두 사람의 전투력은 1급 해결사로 일하기에 부족함이 없는 수준으로 관측된다.\n\n그러나 사무소나 해결사의 등급까지 다른 거울세계와 달라진 것은 아니다. 사무소와 해결사의 등급은 전투력만으로 결정되지 않는다. 의뢰마다 요구되는 기준에 맞춰 일을 제대로 처리하지 못하거나, 등급 상승에 유의미한 영향을 주는 고위험 의뢰를 의도적으로 피한다면, 해결사 등급은 높아질래야 높아질 수 없다.
   źródło: BattleKeywords.json :: dataList[id=DawnTeam].flavor
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Dawn Office of this Mirror World, unlike that of others, has yet to completely lose its fervor. One can reasonably conjecture that the two leading Fixers of this Office have sufficient competence to find work as Grade 1 of the vocation.\n\nHowever, it must be stated that the Office and its Fixers' grades do not vary from those of other observed Mirror Worlds, as combat capability is hardly the sole criterion by which the Grades are assigned. Failure to meet the conditions stipulated by the contract clauses to the client's satisfaction, eschewal of high-risk contracts that contribute to the advancement of Fixer Grades—these are all conditions that limit one's mobility along the ladder of Fixer Grades.
   PL: W tym świecie luster Biuro Jutrzenka, inaczej niż w pozostałych, nie zdążyło jeszcze do końca wystygnąć. Siłę bojową dwojga ludzi kierujących biurem ocenia się więc jako w pełni wystarczającą dla Fiksera 1. stopnia.\n\nNie znaczy to jednak, że stopień biura czy Fiksera odbiega od tego, co w innych światach. O stopniu nie decyduje sama siła bojowa. Kto nie potrafi załatwić sprawy zgodnie z wymogami zlecenia albo celowo unika zleceń wysokiego ryzyka, które realnie wpływają na awans, ten nie ma jak podnieść swojego stopnia.
539. [Słowo kluczowe [StigmaWorkshopCelloCaseOne] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseOne].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopCelloCaseOne]`
   limit: do 40 znaków
   EN: Fire Butterfly Coffin
   PL: Trumna Ognistych Motyli
540. [Słowo kluczowe [StigmaWorkshopCelloCaseOne] — opis] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n- 기본 스킬 적중 시, 수치 2 증가\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseOne].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Can gain up to 20 Stacks per turn\n- On Hit using a Base Skill, gain 2 Stacks\n- Turn End: At 20+ Stacks, gain Burn next turn equal to half of surplus Stacks past 20 (rounded down)\n· At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks. wartość : 30\n- Można zyskać maks. 20 na turę\n- Po trafieniu podstawową umiejętnością wartość rośnie o 2\n- Jeśli na koniec tury wartość przekracza 20, zyskuje na następną turę Oparzenie równe połowie nadwyżki (z zaokrągleniem w dół)\n· Przy wartości 30 zamiast tego zyskuje Oparzenie 5, a licznik Oparzenia rośnie o 2
541. [Słowo kluczowe [StigmaWorkshopCelloCaseOne] — podsumowanie] 적중 시, 수치 증가\n수치에 비례하여 다음 턴에 화상 얻음
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseOne].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Stack On Hit, gain Burn next turn based on Stack
   PL: Po trafieniu wartość rośnie\nZyskuje na następną turę Oparzenie proporcjonalnie do wartości
542. [Słowo kluczowe [StigmaWorkshopCelloCaseOne] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n“싱클레어에겐 아직 이른 무기지만, 특성은 알아두는 게 좋겠죠.”\n“관 속의 여러 칼날은 통상적으로는 단독 수행이 불가능한 순간을 다투는 상황, 혹은 다수를 상대하는 전투에서 높은 편리성을 제공합니다.”
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseOne].flavor
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heated to a smoldering temperature within the coffin are butterflies, the kaleidoscope spilling forth to melt and tear the target apart.\n\n"This type of weapon is still too premature for you to wield, Sinclair, but it is advisable that you familiarize yourself with its properties."\n\n"The array of blades within the coffin affords considerable convenience in circumstances where time constraints prove solitary handling of requests impossible, or in combat against multiple adversaries."
   PL: Rozżarzone w trumnie motyle wypadają z niej niczym nawała, topiąc i rozdzierając cel.\n“To broń, na którą Sinclair ma jeszcze za wcześnie, ale warto znać jej właściwości.”\n“Liczne ostrza w trumnie dają ogromną wygodę w sytuacjach liczonych w sekundach, których w pojedynkę zwykle nie da się obsłużyć, oraz w walce z wieloma przeciwnikami.”
543. [Słowo kluczowe [StigmaWorkshopCelloCaseTwo] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseTwo].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopCelloCaseTwo]`
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Słowo kluczowe [StigmaWorkshopCelloCaseTwo] — opis] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n- 기본 스킬 적중 시, 수치 2 증가\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseTwo].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Słowo kluczowe [StigmaWorkshopCelloCaseTwo] — podsumowanie] 적중 시, 수치 증가\n수치에 비례하여 다음 턴에 화상 얻음
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseTwo].summary
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Słowo kluczowe [StigmaWorkshopCelloCaseTwo] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n“싱클레어에겐 아직 이른 무기지만, 특성은 알아두는 게 좋겠죠.”\n“관 속의 여러 칼날은 통상적으로는 단독 수행이 불가능한 순간을 다투는 상황, 혹은 다수를 상대하는 전투에서 높은 편리성을 제공합니다.”
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseTwo].flavor
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Słowo kluczowe [StigmaWorkshopCelloCaseThree] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseThree].name
   kontekst: identyfikator tagu w tekstach: `[StigmaWorkshopCelloCaseThree]`
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Słowo kluczowe [StigmaWorkshopCelloCaseThree] — opis] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n- 기본 스킬 적중 시, 수치 2 증가\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseThree].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Słowo kluczowe [StigmaWorkshopCelloCaseThree] — podsumowanie] 적중 시, 수치 증가\n수치에 비례하여 다음 턴에 화상 얻음
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseThree].summary
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Słowo kluczowe [StigmaWorkshopCelloCaseThree] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n“싱클레어에겐 아직 이른 무기지만, 특성은 알아두는 게 좋겠죠.”\n“관 속의 여러 칼날은 통상적으로는 단독 수행이 불가능한 순간을 다투는 상황, 혹은 다수를 상대하는 전투에서 높은 편리성을 제공합니다.”
   źródło: BattleKeywords.json :: dataList[id=StigmaWorkshopCelloCaseThree].flavor
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Słowo kluczowe [Firstlight] — nazwa] 전투 감각
   źródło: BattleKeywords.json :: dataList[id=Firstlight].name
   kontekst: identyfikator tagu w tekstach: `[Firstlight]`
   limit: do 40 znaków
   EN: Battle Instinct
   PL: Zmysł Walki
552. [Słowo kluczowe [Firstlight] — opis] - 최댓값 : 3\n- 속도 최솟값, 최댓값 +2\n- 적에게 기본 스킬로 부여하는 화상 위력과 화상 횟수 부여값 +1\n- 스킬 ‘사출’ 피해량 +(수치 x 5)%\n- 스킬 ‘사출-정오‘, ‘정오의 해체’ 피해량 +(수치 x 10)%
   źródło: BattleKeywords.json :: dataList[id=Firstlight].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Min & Max Speed +2\n- Base Skills inflict +1 more Burn Potency and Burn Count on enemies\n- Skill "Eject" deals +(Stack x 5)% damage\n- Skills "Eject - High Noon" and "Dismemberment at High Noon" deal +(Stack x 10)% damage
   PL: - Maks. wartość : 3\n- Minimalna i maksymalna szybkość +2\n- Moc i licznik Oparzenia nakładane na wrogów podstawowymi umiejętnościami +1\n- Obrażenia umiejętności ‘Wyrzut’ +(wartość x 5)%\n- Obrażenia umiejętności ‘Wyrzut - samo południe‘, ‘Rozczłonkowanie w samo południe’ +(wartość x 10)%
553. [Słowo kluczowe [Firstlight] — podsumowanie] 사출, 사출-정오, 정오의 해체 스킬 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=Firstlight].summary
   limit: do 120 znaków
   EN: Deal more damage using "Eject", "Eject - High Noon", "Dismemberment at High Noon"
   PL: Obrażenia umiejętności Wyrzut, Wyrzut - samo południe, Rozczłonkowanie w samo południe rosną
554. [Słowo kluczowe [Firstlight] — tekst klimatyczny] “본론으로 돌아가자면, 특이점을 제외하고도 장비로 인해 발생하는 페널티를 극복할 수 있는 확실한 방법이 하나 있답니다. 그게 바로 노력이죠.”\n“진부한 이야기처럼 들릴 순 있지만, 쉬는 시간에도 의뢰를 해결할 때도 기초적인 체력 단련과 전투에 대한 센스를 갈고 닦는 걸 추천드립니다.”\n“물론 전투에 대한 감각은 대부분 전투가 무르익어서야 온전히 그 능력을 발휘합니다. 소위 말하는 예열이 필요하죠. 그렇게 고조된 전투 감각은 장비와 기술이 가진 구조적인 허점을 보완해 줍니다. 싱클레어, 당신의 저점을 높일 방법이죠. 이해가 되시나요?”
   źródło: BattleKeywords.json :: dataList[id=Firstlight].flavor
   limit: do 990 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "To resume the subject at hand: aside from Singularities, there exists a means of overcoming the penalties incurred by using this type of weaponry. Namely, effort."\n\n"This may go without saying, but it is recommended that you focus on honing your body and battle instinct whenever time permits—both during downtime and when handling requests."\n\n"Granted, battle instinct, in most cases, can only be properly demonstrated in the heat of battle. One might refer to this process as a "warm up," although that term is perhaps <i>too</i> simple. In any case, a heightened natural battle instinct will help you offset the gear's structural and technical vulnerabilities. This is how you may raise the baseline of your performance threshold. Are you able to comprehend this explanation, Sinclair?"
   PL: “Wracając do rzeczy: poza osobliwością jest jeszcze jeden pewny sposób na pokonanie kar wynikających ze sprzętu. To wysiłek.”\n“Może brzmi to jak oklepana historia, ale radzę szlifować podstawową kondycję i wyczucie walki zarówno w czasie wolnym, jak i podczas zleceń.”\n“Oczywiście wyczucie walki zazwyczaj w pełni pokazuje, co potrafi, dopiero gdy starcie dojrzeje. Potrzebna jest, jak to mówią, rozgrzewka. Tak rozbudzony zmysł walki łata konstrukcyjne luki sprzętu i techniki. To sposób na podniesienie twojego dolnego pułapu, Sinclair. Czy rozumiesz?”
555. [Słowo kluczowe [CaseOverheating] — nazwa] 과열된 관
   źródło: BattleKeywords.json :: dataList[id=CaseOverheating].name
   kontekst: identyfikator tagu w tekstach: `[CaseOverheating]`
   limit: do 40 znaków
   EN: Overheated Coffin
   PL: Przegrzana Trumna
556. [Słowo kluczowe [CaseOverheating] — opis] - 최댓값 : 1\n- 턴 종료 시, 다음 턴에 화상 3 얻고 사라짐
   źródło: BattleKeywords.json :: dataList[id=CaseOverheating].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End:\n· Gain 3 Burn next turn\n· This effect expires
   PL: - Maks. wartość : 1\n- Na koniec tury zyskuje na następną turę Oparzenie 3 i znika
557. [Słowo kluczowe [CaseOverheating] — tekst klimatyczny] “하지만 편리함에는 늘 대가가 따르기 마련입니다. 통상적인 형태의 스티그마 공방 무기에는 없을 구조적인 페널티가 생기고 말죠. 이 필연적인 페널티를 극복할 수 있도록 하는 것이 도시 기술의 정점에 있는 특이점입니다.”\n“특이점이 얼마나 대단한지 아시겠… 크흠. 이야기가 샜군요.”
   źródło: BattleKeywords.json :: dataList[id=CaseOverheating].flavor
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Keep in mind, however, that convenience is always accompanied by a trade-off. A weapon of this structure comes with drawbacks that standard Stigma Workshop weapons would not possess—inevitable penalties that can only be mitigated by Singularities, the pinnacle of the myriad technological innovations of the City."\n\n"It would do justice to properly acknowledge the extraordinary qualities of Singulari—ahem. That was tangential to the subject. Let us return to the subject, Sinclair."
   PL: “Ale wygoda zawsze ma swoją cenę. Pojawiają się konstrukcyjne kary, których zwykła broń Warsztatu Stigma nie ma. To osobliwość, szczyt technologii Miasta, pozwala przezwyciężyć te nieuniknione kary.”\n“Czy widzisz, jak wspaniała jest osobliwo… ekhm. Zboczyłam z tematu.”
558. [Słowo kluczowe [DriftingDimensionYisang] — nazwa] 차원 표류
   źródło: BattleKeywords.json :: dataList[id=DriftingDimensionYisang].name
   kontekst: identyfikator tagu w tekstach: `[DriftingDimensionYisang]`
   limit: do 40 znaków
   EN: Dimensional Castaway
   PL: Dryf Wymiarowy
559. [Słowo kluczowe [DriftingDimensionYisang] — opis] 최댓값 : 3\n피격 직전, 최대 체력의 (수치)%만큼 보호막 얻음 (턴당 최대 3회)
   źródło: BattleKeywords.json :: dataList[id=DriftingDimensionYisang].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\nBefore Getting Hit, gain Shield equal to (Stack)% HP (3 times per turn)
   PL: Maks. wartość : 3\nTuż przed przyjęciem ciosu zyskuje Tarczę równą (wartość)% maks. HP (maks. 3 razy na turę)
560. [Słowo kluczowe [FourDimensionYisang] — nazwa] 사색 차원
   źródło: BattleKeywords.json :: dataList[id=FourDimensionYisang].name
   kontekst: identyfikator tagu w tekstach: `[FourDimensionYisang]`
   limit: do 40 znaków
   EN: Quadricolor Dimensions
   PL: Wymiar Kontemplacji
561. [Słowo kluczowe [FourDimensionYisang] — opis] - 최댓값 : 4\n- 수치당 아래 효과 얻음\n· 1 ~ : 공격 레벨 +1\n· 2 ~ : 방어 레벨 +2\n· 3 ~ : 자신의 스킬로 얻는 충전 횟수 +1\n· 4 ~ : 자신의 스킬 피해량 +(충전 위력 x 4)% (최대 20%)\n\n- 이 효과의 최대치를 초과하여 얻으면, 초과값만큼 다음 턴에 얻음\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=FourDimensionYisang].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Gain the following effects based on Stack:\n· 1+: Offense Level +1\n· 2+: Defense Level +2\n· 3+: Gain +1 more Charge Count from this unit's Skills\n· 4+: This unit's Skills deal +(Charge Potency x 4)% damage (max 20%)\n\n- If this unit gains this effect past its max cap, this unit gains the surplus Stack next turn\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 4\n- W zależności od wartości zyskuje:\n· 1 ~ : Poziom ataku +1\n· 2 ~ : Poziom obrony +2\n· 3 ~ : Licznik Ładunku zyskiwany własnymi umiejętnościami +1\n· 4 ~ : Obrażenia własnych umiejętności +(moc Ładunku x 4)% (maks. 20%)\n\n- Nadwyżkę ponad maksimum tego efektu zyskuje w następnej turze\n- Na koniec tury maleje o 1
562. [Słowo kluczowe [DianxueHongLu] — nazwa] 점혈 - 홍루
   źródło: BattleKeywords.json :: dataList[id=DianxueHongLu].name
   kontekst: identyfikator tagu w tekstach: `[DianxueHongLu]`
   limit: do 40 znaków
   EN: Nerve Strike - Hong Lu
   PL: Cios w Punkt Witalny - Hong Lu
563. [Słowo kluczowe [DianxueHongLu] — opis] - 최댓값 : 3\n- 점혈을 부여한 캐릭터가 대상(또는 부위)의 점혈 수치에 따라 다음 효과를 얻음\n· 1스택 : 합 위력 +1\n· 2스택 : 기본 위력 +1\n· 3스택 : 합 위력 +1, 기본 위력 +1\n- 부여한 캐릭터가 다른 대상(또는 부위)에게 이 효과를 부여하면 소멸\n- 다른 캐릭터의 점혈이 부여될 경우, 교체됨 (수치 유지)
   źródło: BattleKeywords.json :: dataList[id=DianxueHongLu].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Słowo kluczowe [DuelSousTemoinsEast] — nazwa] 입회 - 동부 섕크
   źródło: BattleKeywords.json :: dataList[id=DuelSousTemoinsEast].name
   kontekst: identyfikator tagu w tekstach: `[DuelSousTemoinsEast]`
   limit: do 40 znaków
   EN: Witnessed - Eastern Cinq
   PL: Sekundowanie - Wschodnie Cinq
565. [Słowo kluczowe [DuelSousTemoinsEast] — opis] - 최댓값: 3\n- 공격 레벨 +(수치)\n- 수치가 2 이상이면, 기본 스킬의 호흡 위력 획득값 +1\n- 수치가 3 이상이면, 기본 스킬의 호흡 횟수 획득값 +1
   źródło: BattleKeywords.json :: dataList[id=DuelSousTemoinsEast].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +(Stack)\n- At 2+ Stack, Base Skills gain +1 more Poise Potency\n- At 3+ Stack, Base Skills gain +1 more Poise Count
   PL: - Maks. wartość: 3\n- Poziom ataku +(wartość)\n- Przy wartości co najmniej 2 moc Oddechu zyskiwana podstawowymi umiejętnościami +1\n- Przy wartości co najmniej 3 licznik Oddechu zyskiwany podstawowymi umiejętnościami +1
566. [Słowo kluczowe [NoirSuitAlly] — nazwa] 르누아르 개버딘 원단 코트
   źródło: BattleKeywords.json :: dataList[id=NoirSuitAlly].name
   kontekst: identyfikator tagu w tekstach: `[NoirSuitAlly]`
   limit: do 40 znaków
   EN: Le Noir: Gabardine Overcoat
   PL: Płaszcz z Gabardyny Le Noir
567. [Słowo kluczowe [NoirSuitAlly] — opis] - 최댓값 : 100\n- 수치 25당, 방어 레벨 +1\n- 가장 왼쪽 슬롯의 도발치 +5\n- 보호막이 있는 상태에서 피격 시, 5 증가 (턴당 최대 10)\n- 턴 종료 시 보호막이 남아있으면, 10 증가\n- 자신의 스킬, 패시브 효과로 보존 횟수를\n· 획득 시, 획득한 수치만큼 증가 (보존 횟수 최대치를 초과하여 얻는 수치 포함)\n· 소모 시, (소모한 수치 x 2)만큼 증가\n· 이 효과로 턴당 최대 30 획득 가능\n- 수치가 100이 되면, 다음 턴에 아르뮈르 에비이예로 변경됨
   źródło: BattleKeywords.json :: dataList[id=NoirSuitAlly].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Defense Level +1 for every 25 Stacks\n- Gain +5 Aggro to the leftmost Slot\n- When hit while this unit has Shield, gain 5 Stacks (10 per turn)\n- Turn End: If this unit has remaining Shield, gain 10 Stacks\n- Apply the following when this unit gains or consumes Preservation Count due to its Skill or Passive effects:\n · Gain Stack equal to Preservation Count gained (this effect's Stack is gained regardless of Preservation's max Count)\n · Gain Stack equal to (Preservation Count consumed x 2)\n · Can gain up to 30 Stacks per turn via this effect\n- At 100 Stacks, convert this effect into Armure Éveillée next turn
   PL: - Maks. wartość : 100\n- Poziom obrony +1 za każde 25 punktów wartości\n- Prowokacja slotu najbardziej po lewej +5\n- Po przyjęciu ciosu z aktywną Tarczą rośnie o 5 (maks. 10 na turę)\n- Jeśli na koniec tury Tarcza się utrzymuje, rośnie o 10\n- Gdy własne umiejętności lub pasywki zmieniają licznik Zachowania:\n· przy zyskaniu rośnie o zyskaną wartość (także o nadwyżkę ponad maks. licznik Zachowania)\n· przy zużyciu rośnie o (zużyta wartość x 2)\n· W ten sposób można zyskać maks. 30 na turę\n- Przy wartości 100 w następnej turze zmienia się w Armure Éveillée
568. [Słowo kluczowe [NoirSuitAlly] — podsumowanie] 방어 레벨과 도발치 증가
   źródło: BattleKeywords.json :: dataList[id=NoirSuitAlly].summary
   limit: do 120 znaków
   EN: Gain Defense Level and Aggro
   PL: Poziom obrony i Prowokacja rosną
569. [Słowo kluczowe [NoirSuitAlly] — tekst klimatyczny] 경사가 위사보다 훨씬 많도록 트윌하여 만든 코트.\n특유의 높은 밀도로 착용자를 외부로부터 보호한다.
   źródło: BattleKeywords.json :: dataList[id=NoirSuitAlly].flavor
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An overcoat made from twill fabric, a type of weave made by threading several weft threads over fewer warp threads.\nIts characteristic high-density weave protects its wearer from external trauma.
   PL: Płaszcz z tkaniny skośnej, w której osnowy jest znacznie więcej niż wątku.\nDzięki wyjątkowej gęstości chroni noszącego przed światem zewnętrznym.
570. [Słowo kluczowe [ChargeNoirAlly] — nazwa] 보존
   źródło: BattleKeywords.json :: dataList[id=ChargeNoirAlly].name
   kontekst: identyfikator tagu w tekstach: `[ChargeNoirAlly]`
   limit: do 40 znaków
   EN: Preservation
   PL: Zachowanie
571. [Słowo kluczowe [ChargeNoirAlly] — opis] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료 시 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=ChargeNoirAlly].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Specjalny Ładunek\n- Maks. licznik : 20\n- Działają na niego tak samo efekty zwiększające i zmniejszające moc oraz licznik Ładunku\n- Na koniec tury licznik maleje o 1
572. [Słowo kluczowe [ChargeNoirAlly] — podsumowanie] 특수 충전
   źródło: BattleKeywords.json :: dataList[id=ChargeNoirAlly].summary
   limit: do 120 znaków
   EN: Unique Charge
   PL: Specjalny Ładunek
573. [Słowo kluczowe [ChargeNoirAlly] — tekst klimatyczny] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: BattleKeywords.json :: dataList[id=ChargeNoirAlly].flavor
   limit: do 160 znaków
   EN: Force is compressed, gathered, and fixed in place. Sometimes, it takes more force to prevent change than to cause it.
   PL: Skupić, zebrać siłę i unieruchomić. Czasem nie zmieniać wymaga większej siły niż zmieniać.
574. [Słowo kluczowe [RealisationAlly] — nazwa] 아르뮈르 에비이예
   źródło: BattleKeywords.json :: dataList[id=RealisationAlly].name
   kontekst: identyfikator tagu w tekstach: `[RealisationAlly]`
   limit: do 40 znaków
   EN: Armure Éveillée
   PL: Armure Éveillée
575. [Słowo kluczowe [RealisationAlly] — opis] - 최댓값 : 100\n- 속도 최솟값 +2, 최댓값 +2\n- 수치 25당, 공격 레벨 +1, 방어 레벨 +1\n- 모든 기본 공격 스킬이 파괴 불가 코인으로 변경됨\n- 턴 시작 시, 정신력 8 회복\n- 수치가 0이 되면, 르누아르 개버딘 원단 코트로 변경됨
   źródło: BattleKeywords.json :: dataList[id=RealisationAlly].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Min & Max Speed +2\n- Offense Level +1 and Defense Level +1 for every 25 Stacks\n- Convert all Base Attack Skill Coins into Unbreakable Coins\n- Turn Start: Heal 8 SP\n- At 0 Stacks, convert this effect into "Le Noir: Gabardine Overcoat"
   PL: - Maks. wartość : 100\n- Minimalna szybkość +2, maksymalna +2\n- Poziom ataku +1, poziom obrony +1 za każde 25 punktów wartości\n- Wszystkie podstawowe umiejętności ataku zmieniają monety w Niezniszczalne Monety\n- Na początku tury odzyskuje 8 pkt Poczytalności\n- Przy wartości 0 zmienia się w Płaszcz z gabardyny Le Noir
576. [Słowo kluczowe [RealisationAlly] — podsumowanie] 공격 레벨, 방어 레벨, 속도 증가\n기본 공격 스킬이 파괴 불가 코인으로 변경
   źródło: BattleKeywords.json :: dataList[id=RealisationAlly].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level, Defense Level, and Speed\nConvert Base Attack Skill Coins into Unbreakable Coins
   PL: Poziom ataku, poziom obrony i szybkość rosną\nPodstawowe umiejętności ataku zyskują Niezniszczalne Monety
577. [Słowo kluczowe [RealisationAlly] — tekst klimatyczny] 외부에서 가해진 힘이 착용자에게 도달하지 못하게 한 르누아르의 원단은, 최종적으로 외부로부터의 변화를 제거하기 위해 깨어난다.\n축적한 에너지를 방출하여 외부 요인을 제거하는 방향으로 작동한다.
   źródło: BattleKeywords.json :: dataList[id=RealisationAlly].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Le Noir's fabric weave prevents external force from reaching its wearer. The purpose for which it awakens is to eliminate change imposed from the outside.\nThe fabric stores energy from attacks it absorbs, then expels all that force in a single burst to remove the external source of change.
   PL: Tkanina Le Noir, która nie dopuszczała zewnętrznych sił do noszącego, budzi się w końcu, by usunąć wszelką zmianę płynącą z zewnątrz.\nUwalnia zgromadzoną energię, działając tak, by wyeliminować czynniki zewnętrzne.
578. [Słowo kluczowe [ChargeRougeAlly] — nazwa] 맥동
   źródło: BattleKeywords.json :: dataList[id=ChargeRougeAlly].name
   kontekst: identyfikator tagu w tekstach: `[ChargeRougeAlly]`
   limit: do 40 znaków
   EN: Pulsation
   PL: Pulsowanie
579. [Słowo kluczowe [ChargeRougeAlly] — opis] - 특수 충전\n- 횟수 최댓값: 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=ChargeRougeAlly].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Specjalny Ładunek\n- Maks. licznik: 20\n- Działają na niego tak samo efekty zwiększające i zmniejszające moc oraz licznik Ładunku\n- Na koniec tury licznik maleje o 1
580. [Słowo kluczowe [RougeIshmaelCocoon] — nazwa] 탈의실
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelCocoon].name
   kontekst: identyfikator tagu w tekstach: `[RougeIshmaelCocoon]`
   limit: do 40 znaków
   EN: Changing Room
   PL: Przymierzalnia
581. [Słowo kluczowe [RougeIshmaelCocoon] — opis] - 최댓값 : 2\n- 속도가 1로 고정됨 \n- 스킬로 받는 피해량 -50%\n- 획득 즉시 흐트러짐 선을 제거 및 흐트러짐 상태일 때 흐트러짐을 해제함\n- 턴 시작시, 도발치 10 얻음\n- 피격 시, 맥동 횟수 1 얻음 (턴당 최대 20회)\n- 턴 종료시 1 감소\n- 퇴각 불가\n- E.G.O 침식 상태가 되지 않고 기본 패닉 상태가 됨 (패닉 변경 효과는 적용 받을 수 있음)\n- 이 상태일 때 ‘목소리에 따라 기꺼이 나의 안으로’가 아닌 수비 스킬을 장착하거나 E.G.O 스킬을 장착할 수 없음
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelCocoon].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Fix this unit's Speed to 1\n- Take -50% damage from Skills\n- Immediately after gaining this effect, remove Stagger Thresholds; when Staggered, recover from Stagger\n- Turn Start: Gain 10 Aggro\n- When hit, gain +1 Pulsation Count (20 times per turn)\n- Turn End: Lose 1 Stack\n- Cannot Retreat\n- Cannot enter E.G.O Corrosion; instead, enters default Panic state (is affected by Panic-changing effects)\n- While in this state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills
   PL: - Maks. wartość : 2\n- Szybkość stale wynosi 1 \n- Obrażenia otrzymywane od umiejętności -50%\n- Po uzyskaniu natychmiast usuwa progi przełamania, a w stanie przełamania z niego wychodzi\n- Na początku tury zyskuje Prowokację 10\n- Po przyjęciu ciosu zyskuje 1 licznik Pulsowania (maks. 20 razy na turę)\n- Na koniec tury maleje o 1\n- Nie można się wycofać\n- Nie wchodzi w Korozję E.G.O, lecz w zwykły stan Paniki (mogą ją objąć efekty zmieniające Panikę)\n- W tym stanie nie można wybrać umiejętności obronnej innej niż ‘Jak każe głos, chętnie zamykam się w sobie’ ani umiejętności E.G.O
582. [Słowo kluczowe [RougeIshmaelCocoon] — tekst klimatyczny] 단단해지더라도 수동적이다. 수동적인 것은 아무리 단단하더라도, 르루주적인 관점에선 취약한 것이다.\n하지만 변화를 위해선 잠시 멈춰야할 필요가 있다. 그래서 이 과정은 괴롭다.
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelCocoon].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though it has become hardier, it has now become passive. When viewed through the lens of Le Rouge, however durable something might have become, what is passive is always fragile.\n\nBut one must first come to a halt in order to usher in change. And that is what makes this process painful.
   PL: Choćby stwardniało, pozostaje bierne. To, co bierne, choćby najtwardsze, w oczach Le Rouge jest kruche.\nAle żeby się zmienić, trzeba na chwilę się zatrzymać. Dlatego ten proces boli.
583. [Słowo kluczowe [RougeIshmaelEclose] — nazwa] 새단장
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelEclose].name
   kontekst: identyfikator tagu w tekstach: `[RougeIshmaelEclose]`
   limit: do 40 znaków
   EN: Full Makeover
   PL: Nowa Odsłona
584. [Słowo kluczowe [RougeIshmaelEclose] — opis] - 속도 최솟값, 최댓값 +1\n- 최대 체력의 25%만큼 체력 증가\n- 스킬로 받는 피해량 -10%\n- 기본 스킬로 적에게 부여하는 출혈 위력 부여량 +1
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelEclose].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Max HP increased by 25%\n- Take -10% damage from Skills\n- Base Skills inflict +1 more Bleed Potency on enemies
   PL: - Minimalna i maksymalna szybkość +1\n- HP rośnie o 25% maks. HP\n- Obrażenia otrzymywane od umiejętności -10%\n- Moc Krwawienia nakładana na wrogów podstawowymi umiejętnościami +1
585. [Słowo kluczowe [RougeIshmaelEclose] — tekst klimatyczny] 고치에서 나왔지만, 그 속에서 진정으로 자신을 녹이고 재구성하지 못하여, 진실된 변화를 이루어내진 못했다. 그래도 기존의 옷이 강화되어 신체적인 능력은 향상되었다.
   źródło: BattleKeywords.json :: dataList[id=RougeIshmaelEclose].flavor
   limit: do 260 znaków
   EN: Though she has emerged from the cocoon, she has failed to truly metamorphose—as that process involves the disintegration of the self. Still, the process has managed to boost her physical abilities.
   PL: Wyszła z kokonu, ale nie zdołała się w nim naprawdę rozpuścić i złożyć na nowo, więc prawdziwej przemiany nie osiągnęła. Mimo to dawny strój się wzmocnił, a sprawność ciała wzrosła.
586. [Słowo kluczowe [EmpathicDistressAlly] — nazwa] 감각 균열
   źródło: BattleKeywords.json :: dataList[id=EmpathicDistressAlly].name
   kontekst: identyfikator tagu w tekstach: `[EmpathicDistressAlly]`
   limit: do 40 znaków
   EN: Fracturing of the Senses
   PL: Pęknięcie Zmysłów
587. [Słowo kluczowe [EmpathicDistressAlly] — opis] - 최댓값: 5\n- 자신을 제외한 아군 피격 시 자신의 진동 횟수가 1 증가하고, 이 효과 수치 1 감소 (스킬당 1회)\n- 자신을 제외한 아군이 없으면, 피격 시 자신이 진동 위력을 2 얻고, 이 효과 수치 1 감소 (스킬당 1회)\n- 크리티컬 공격으로 피격 시, 받는 피해량 +(자신의 진동 위력)% (최대 15%)
   źródło: BattleKeywords.json :: dataList[id=EmpathicDistressAlly].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- When other allies are hit, gain +1 Tremor Count, and lose 1 Stack (once per Skill)\n- If there are no other allies on the field, gain 2 Tremor Potency when hit, and lose 1 Stack (once per Skill)\n- When hit by Crit Attack, take +(Tremor Potency on self)% damage (max 15%)
   PL: - Maks. wartość: 5\n- Gdy inny sojusznik przyjmuje cios, własny licznik Drżenia rośnie o 1, a wartość tego efektu maleje o 1 (1 raz na umiejętność)\n- Bez innych sojuszników: po przyjęciu ciosu zyskuje 2 mocy Drżenia, a wartość tego efektu maleje o 1 (1 raz na umiejętność)\n- Po przyjęciu trafienia krytycznego otrzymywane obrażenia +(własna moc Drżenia)% (maks. 15%)
588. [Słowo kluczowe [EmpathicDistressAlly] — tekst klimatyczny] 마음의 모습과 육체의 모습의 다름을 알 때 균열이 생긴다.
   źródło: BattleKeywords.json :: dataList[id=EmpathicDistressAlly].flavor
   limit: do 140 znaków
   EN: The fracturing occurs when one first recognizes the incongruity between the forms of the body and the heart.
   PL: Pęknięcie powstaje, gdy poznaje się różnicę między kształtem serca a kształtem ciała.
589. [Słowo kluczowe [PersonalityVibration] — nazwa] 진동 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityVibration].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityVibration]`
   limit: do 40 znaków
   EN: Tremor Identity
   PL: Tożsamość Drżenia
590. [Słowo kluczowe [PersonalityVibration] — opis] 진동 위력, 진동 횟수 또는 특수 진동을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityVibration].desc
   limit: do 130 znaków
   EN: Identities that have Base Attack Skills that inflict Tremor Potency, Tremor Count, or Unique Tremor
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą moc Drżenia, licznik Drżenia lub specjalne Drżenie
591. [Słowo kluczowe [PersonalityBreath] — nazwa] 호흡 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBreath].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityBreath]`
   limit: do 40 znaków
   EN: Poise Identity
   PL: Tożsamość Oddechu
592. [Słowo kluczowe [PersonalityBreath] — opis] 호흡 위력, 호흡 횟수를 부여하거나 얻는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBreath].desc
   limit: do 120 znaków
   EN: Identities that have Base Attack Skills that apply or gain Poise Potency or Poise Count
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą lub zyskującą moc albo licznik Oddechu
593. [Słowo kluczowe [PersonalityCharge] — nazwa] 충전 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCharge].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityCharge]`
   limit: do 40 znaków
   EN: Charge Identity
   PL: Tożsamość Ładunku
594. [Słowo kluczowe [PersonalityCharge] — opis] 충전 또는 특수 충전을 부여하거나 얻거나 소모하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCharge].desc
   limit: do 120 znaków
   EN: Identities that have Base Attack Skills that apply, gain, or consume Charge or Unique Charge
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą, zyskującą lub zużywającą Ładunek albo specjalny Ładunek
595. [Słowo kluczowe [ChargeKhakiAlly] — nazwa] 표류 관성
   źródło: BattleKeywords.json :: dataList[id=ChargeKhakiAlly].name
   kontekst: identyfikator tagu w tekstach: `[ChargeKhakiAlly]`
   limit: do 40 znaków
   EN: Inertia of Drifting
   PL: Bezwład Dryfu
596. [Słowo kluczowe [ChargeKhakiAlly] — opis] - 횟수 최댓값 : 20\n- 특수 충전\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=ChargeKhakiAlly].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Count: 20\n- Unique Charge\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Maks. licznik : 20\n- Specjalny Ładunek\n- Działają na niego tak samo efekty zwiększające i zmniejszające moc oraz licznik Ładunku\n- Na koniec tury licznik maleje o 1
597. [Słowo kluczowe [ChargeKhakiAlly] — tekst klimatyczny] 표류하는 자들은 흐름을 바꿀 수는 없어도 흐름을 공고히 하고 흐름 속에서 자신의 일을 한다.
   źródło: BattleKeywords.json :: dataList[id=ChargeKhakiAlly].flavor
   limit: do 210 znaków
   EN: Those who are carried by the tide like buoys may not be able to change the flow of things, but they can still bolster the tide and commit to their acts within.
   PL: Dryfujący nie mogą zmienić prądu, ale umacniają go i robią w nim swoje.
598. [Słowo kluczowe [NoirScissorAlly] — nazwa] 마름질 표식
   źródło: BattleKeywords.json :: dataList[id=NoirScissorAlly].name
   kontekst: identyfikator tagu w tekstach: `[NoirScissorAlly]`
   limit: do 40 znaków
   EN: Mark of Shearing
   PL: Znak Kroju
599. [Słowo kluczowe [NoirScissorAlly] — opis] - 최댓값 : 4\n- 이 효과를 보유한 대상이 사망 시, 이 효과 부여자가 정신력을 5 회복하고 다음 턴에 공격 레벨 증가 1 얻음 (턴당 3회)
   źródło: BattleKeywords.json :: dataList[id=NoirScissorAlly].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- When a target that has this effect is defeated, the unit that inflicted this effect heals 5 SP and gains 1 Offense Level Up next turn (3 times per turn)
   PL: - Maks. wartość : 4\n- Gdy zginie cel z tym efektem, nakładający odzyskuje 5 pkt Poczytalności i zyskuje na następną turę Wzrost Poziomu Ataku 1 (3 razy na turę)
600. [Słowo kluczowe [NoirScissorAlly] — tekst klimatyczny] 옷감이나 재목 따위를 치수에 맞게 베어 내기 위한 표식
   źródło: BattleKeywords.json :: dataList[id=NoirScissorAlly].flavor
   limit: do 120 znaków
   EN: A cutting mark used to trim fabric and other materials to the required measurements.
   PL: Znak do przycinania tkaniny czy budulca na wymiar
601. [Słowo kluczowe [NoirScissorCut] — nazwa] 꽃가위
   źródło: BattleKeywords.json :: dataList[id=NoirScissorCut].name
   kontekst: identyfikator tagu w tekstach: `[NoirScissorCut]`
   limit: do 40 znaków
   EN: Blossom Scissors
   PL: Nożyce do Kwiatów
602. [Słowo kluczowe [NoirScissorCut] — opis] - 최댓값 : 2\n- 수치당 가하는 피해량 +7%
   źródło: BattleKeywords.json :: dataList[id=NoirScissorCut].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Deal +7% damage for every Stack
   PL: - Maks. wartość : 2\n- Zadawane obrażenia +7% za każdy punkt wartości
603. [Słowo kluczowe [NoirScissorCut] — tekst klimatyczny] 지하에서 만들어진 원초의 재료를 끊어 내기 위한 가위는 더욱 특별하고 거대하다. 처음으로 직조된 천을 자르고 잘라 왔던 이 가위에서 꽃이 피어나는 건 근원을 잘라 왔기 때문이며, 자연스러운 현상이다.
   źródło: BattleKeywords.json :: dataList[id=NoirScissorCut].flavor
   limit: do 370 znaków
   EN: The scissors used to sever the primordial materials produced underground are larger and more extraordinary still. These scissors have cut and recut the very first cloth ever woven. That flowers should bloom from them is only natural, for they have always cut things at their very roots.
   PL: Nożyce do przecinania pierwotnego materiału, który powstał w podziemiu, są szczególne i ogromne. Kwiat rozkwitający na tych nożycach, które tyle razy cięły pierwszą utkaną tkaninę, to zjawisko naturalne, bo cięły u samego źródła.
604. [Słowo kluczowe [SupportAlly] — nazwa] 양극성
   źródło: BattleKeywords.json :: dataList[id=SupportAlly].name
   kontekst: identyfikator tagu w tekstach: `[SupportAlly]`
   limit: do 40 znaków
   EN: Duality
   PL: Biegunowość
605. [Słowo kluczowe [SupportAlly] — opis] 아군 인격을 스킬 대상으로 지정할 수 있음\n스킬 자동 지정 시 또는 일반 전투인 경우, 편성 순서가 가장 빠른 아군을 우선 지정\n- 대상이 아군이면, 공격이 적중하지 않고 수비 스킬을 발동시키지 않음 (합가능 수비 포함)\n아군을 지정했으면, 전투 시작시 스킬 발동
   źródło: BattleKeywords.json :: dataList[id=SupportAlly].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skills can target allied Identities\nUpon auto-targeting Skills, or in Regular Encounters, prioritize the ally with the earliest Deployment Order\n- If target is an ally, the attack does not hit, and does not trigger Defense Skills (including Clashable Defense Skills)\nIf target is an ally, activate this Skill at Combat Start
   PL: Celem umiejętności może być sojusznicza Tożsamość\nPrzy automatycznym wyborze lub w zwykłej walce w pierwszej kolejności wybierany jest sojusznik najwcześniejszy w składzie\n- Gdy celem jest sojusznik, atak nie trafia i nie uruchamia umiejętności obronnych (w tym podejmujących starcie)\nPo wskazaniu sojusznika umiejętność uruchamia się na początku walki
606. [Słowo kluczowe [SupportEnemy] — nazwa] 양극성
   źródło: BattleKeywords.json :: dataList[id=SupportEnemy].name
   kontekst: identyfikator tagu w tekstach: `[SupportEnemy]`
   (powtórzenie elementu 604 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [Słowo kluczowe [SupportEnemy] — opis] 아군을 스킬 대상으로 지정할 수 있음\n스킬 자동 지정 시 또는 일반 전투인 경우, 무작위 아군을 지정\n- 대상이 아군이면, 공격이 적중하지 않고 수비 스킬을 발동시키지 않음 (합가능 수비 포함)\n아군을 지정했으면, 전투 시작시 스킬 발동
   źródło: BattleKeywords.json :: dataList[id=SupportEnemy].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skills can target allies\nUpon auto-targeting Skills, or in Regular Encounters, target random allies\n- If target is an ally, the attack does not hit, and does not trigger Defense Skills (including Clashable Defense Skills)\nIf target is an ally, activate this Skill at Combat Start
   PL: Celem umiejętności może być sojusznik\nPrzy automatycznym wyborze lub w zwykłej walce wybierany jest losowy sojusznik\n- Gdy celem jest sojusznik, atak nie trafia i nie uruchamia umiejętności obronnych (w tym podejmujących starcie)\nPo wskazaniu sojusznika umiejętność uruchamia się na początku walki
608. [Słowo kluczowe [NoirScissorShield] — nazwa] 두 가위
   źródło: BattleKeywords.json :: dataList[id=NoirScissorShield].name
   kontekst: identyfikator tagu w tekstach: `[NoirScissorShield]`
   limit: do 40 znaków
   EN: Second is Welcome-snipping
   PL: Dwie Połówki Nożyc
609. [Słowo kluczowe [NoirScissorShield] — opis] - 최댓값 : 1\n- 공격 레벨 +3, 방어 레벨 +3\n- 충전 인격이면, 스킬 사용시 정신력 5 회복 (턴당 1회)\n- 기본 스킬 적중시, 해당 코인 최종 피해량의 5%만큼 참격 피해\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=NoirScissorShield].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Offense Level +3, Defense Level +3\n- On Skill Use, heal 5 SP if this unit is a Charge Identity (once per turn)\n- On Base Skill Hit, deal Slash damage equal to 5% of each Coin's final damage\n- Expires at Turn End
   PL: - Maks. wartość : 1\n- Poziom ataku +3, poziom obrony +3\n- Tożsamość Ładunku: przy użyciu umiejętności odzyskuje 5 pkt Poczytalności (1 raz na turę)\n- Po trafieniu podstawową umiejętnością zadaje obrażenia od Cięcia równe 5% końcowych obrażeń danej monety\n- Znika na koniec tury
610. [Słowo kluczowe [NoirScissorShield] — tekst klimatyczny] 가위는 둘로써 하나가되고, 하나인것을 둘로 나눈다.
   źródło: BattleKeywords.json :: dataList[id=NoirScissorShield].flavor
   limit: do 120 znaków
   EN: A pair of scissors becomes one through two, and makes two of what was one.
   PL: Nożyce z dwojga stają się jednym, a to, co jedno, dzielą na dwoje.
611. [Słowo kluczowe [BlackWingHoleFaust] — nazwa] 검은 우산
   źródło: BattleKeywords.json :: dataList[id=BlackWingHoleFaust].name
   kontekst: identyfikator tagu w tekstach: `[BlackWingHoleFaust]`
   limit: do 40 znaków
   EN: Black Umbrella
   PL: Czarna Parasolka
612. [Słowo kluczowe [BlackWingHoleFaust] — opis] - 최댓값 : 5
   źródło: BattleKeywords.json :: dataList[id=BlackWingHoleFaust].desc
   limit: do 120 znaków
   EN: - Max Stack: 5
   PL: - Maks. wartość : 5
613. [Słowo kluczowe [BulletWoundHole] — nazwa] 총상
   źródło: BattleKeywords.json :: dataList[id=BulletWoundHole].name
   kontekst: identyfikator tagu w tekstach: `[BulletWoundHole]`
   limit: do 40 znaków
   EN: Gunshot Wound
   PL: Rana Postrzałowa
614. [Słowo kluczowe [BulletHole] — nazwa] 잿빛 탄환
   źródło: BattleKeywords.json :: dataList[id=BulletHole].name
   kontekst: identyfikator tagu w tekstach: `[BulletHole]`
   limit: do 40 znaków
   EN: Ashen Bullet
   PL: Popielaty Nabój
615. [Słowo kluczowe [BulletHole] — opis] - 특수 탄환\n- 최댓값 : 5\n- 이 탄환은 ‘구멍’ E.G.O를 제외한 외부 효과로 얻거나, 값이 증가할 수 없음
   źródło: BattleKeywords.json :: dataList[id=BulletHole].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Capacity: 5\n- This Ammo cannot be gained or raised due to external effects, excluding the "Hollow" E.G.O Skill
   PL: - Specjalna Amunicja\n- Maks. wartość : 5\n- Tego naboju nie można zyskać ani zwiększyć efektami zewnętrznymi innymi niż E.G.O ‘Dziura’
616. [Słowo kluczowe [BlackWingHole] — nazwa] 검은 날개
   źródło: BattleKeywords.json :: dataList[id=BlackWingHole].name
   kontekst: identyfikator tagu w tekstach: `[BlackWingHole]`
   limit: do 40 znaków
   EN: Black Wings
   PL: Czarne Skrzydło
617. [Słowo kluczowe [BlackWingHole] — opis] - 최댓값 : 12\n- 턴 시작 시 (수치 / 4)만큼 자신의 충전 횟수 증가 (소수점 버림)\n- 턴 시작 시 수치 4당 공격 레벨 증가 1 얻음\n- 자신의 충전, 호흡을 얻거나 소모하는 스킬 피해량 +(수치)%
   źródło: BattleKeywords.json :: dataList[id=BlackWingHole].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 12\n- Turn Start: Gain (Stack / 4) Charge Count (rounded down)\n- Turn Start: Gain 1 Offense Level Up for every 4 Stacks\n- This unit's Skills that gain or consume Charge or Poise deal +(Stack)% damage
   PL: - Maks. wartość : 12\n- Na początku tury własny licznik Ładunku rośnie o (wartość / 4) (z zaokrągleniem w dół)\n- Na początku tury za każde 4 punkty wartości zyskuje Wzrost Poziomu Ataku 1\n- Obrażenia własnych umiejętności zyskujących lub zużywających Ładunek albo Oddech +(wartość)%
618. [Słowo kluczowe [OathFieldDonQuixote] — nazwa] 보존 신역
   źródło: BattleKeywords.json :: dataList[id=OathFieldDonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[OathFieldDonQuixote]`
   limit: do 40 znaków
   EN: Sanctum of Conservation
   PL: Święta Domena Zachowania
619. [Słowo kluczowe [OathFieldDonQuixote] — opis] - 최댓값: 5\n- 모든 아군 인격에게 아래 효과 부여\n· 스킬 사용 시 각 아군의 최대 체력의 (돈키호테의 보존 위력 x 2)%만큼 보호막 얻음 (턴당 1회, 최대 10%)\n\n- 모든 르누아르 소속 아군 인격에게 아래 효과 부여\n· 공격 레벨 +(돈키호테의 보존 위력/3) (소수점 버림, 최대 2)\n· 방어 레벨 +(돈키호테의 보존 위력/2) (소수점 버림, 최대 3)\n\n- 모든 적에게 아래 효과 부여\n· 속도 최솟값, 최댓값 -1 (이 효과로 속도 최솟값, 최댓값이 1 미만이 되지 않음)\n· 진동 폭발 시 받는 흐트러짐 피해량 +10%\n· 충전 횟수 또는 특수 충전을 소모하는 스킬로 받는 피해량 +10% (르누아르 소속 아군 인격의 스킬이면, 대신 2배로 적용)\n\n- 턴 종료 시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=OathFieldDonQuixote].desc
   limit: do 1000 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Apply the following effect on all allied Identities:\n  · On Skill Use, each ally gains Shield equal to (Preservation Potency on Don Quixote x 2)% of their respective max HP (once per turn, max 10%)\n\n- Apply the following effects on all "Le Noir" allied Identities:\n  · Offense Level +(Preservation Potency on Don Quixote / 3) (rounded down; max 2)\n  · Defense Level +(Preservation Potency on Don Quixote / 2) (rounded down; max 3)\n\n- Apply the following effects on all enemies:\n  · Min & Max Speed -1 (this effect cannot reduce Min & Max Speed below 1)\n  · Stagger Threshold raised by Tremor Burst +10%\n  · Take +10% damage from Skills that consume Charge Count or Unique Charge (from "Le Noir" allied Identities' Skills, take +20% damage instead)\n\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 5\n- Nakłada na wszystkie sojusznicze Tożsamości:\n· Przy użyciu umiejętności dany sojusznik zyskuje Tarczę równą (moc Zachowania Don Quixote x 2)% maks. HP (1 raz na turę, maks. 10%)\n\n- Nakłada na wszystkie sojusznicze Tożsamości Le Noir:\n· Poziom ataku +(moc Zachowania Don Quixote/3) (z zaokrągleniem w dół, maks. 2)\n· Poziom obrony +(moc Zachowania Don Quixote/2) (z zaokrągleniem w dół, maks. 3)\n\n- Nakłada na wszystkich wrogów:\n· Minimalna i maksymalna szybkość -1 (ten efekt nie obniża ich poniżej 1)\n· Obrażenia przełamania otrzymywane przy Wybuchu Drżenia +10%\n· Obrażenia otrzymywane od umiejętności zużywających licznik Ładunku lub specjalny Ładunek +10% (od umiejętności sojuszniczych Tożsamości Le Noir: działa podwójnie)\n\n- Na koniec tury wartość maleje o 1
620. [Słowo kluczowe [OathFieldDonQuixote] — tekst klimatyczny] 르누아르가 추구하는 보존의 가치가 보존되는 영역. 보존하는것을 보존하기위한 모든 르누아르적 행동이 이 영역안에서 이롭게 보존된다.이 영역은 영원한 보존의 영역이자 죽음에 한없이 가까워지고자하는 충동이 자극되는 영역이다.
   źródło: BattleKeywords.json :: dataList[id=OathFieldDonQuixote].flavor
   limit: do 320 znaków
   EN: A sanctuary in which the value of conservation pursued by Le Noir is preserved. Within it, the Noirs' preservative actions are retained to their benefit. It is a realm of eternal conservation—a place that stirs the drive to infinitely approach death.
   PL: Domena, w której zachowana zostaje wartość zachowania, ku której dąży Le Noir. Każde lenoirowskie działanie służące zachowaniu zachowywanego zostaje w niej korzystnie zachowane. To domena wiecznego zachowania i zarazem miejsce, w którym budzi się pragnienie, by bez końca zbliżać się do śmierci.
621. [Słowo kluczowe [NoirShieldUpDonQuixote] — nazwa] 검은 신의 가호
   źródło: BattleKeywords.json :: dataList[id=NoirShieldUpDonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[NoirShieldUpDonQuixote]`
   limit: do 40 znaków
   EN: Blessing of the Obsidian God
   PL: Błogosławieństwo Czarnego Boga
622. [Słowo kluczowe [NoirShieldUpDonQuixote] — opis] - 최댓값: 100\n- 턴 시작 시 자신의 최대 체력의 (수치/5)%만큼 보호막 얻음 (소수점 버림)\n- 수치가 25 이상이면, 기본 공격 스킬 사용 시 모든 코인이 파괴 불가 코인이 됨\n- 수치가 40 이상이면, 자신은 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)
   źródło: BattleKeywords.json :: dataList[id=NoirShieldUpDonQuixote].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain Shield equal to (Stack / 5)% of this unit's max HP (rounded down)\n- At 25+ Stack, On Base Attack Skill Use, convert all Coins into Unbreakable Coins\n- At 40+ Stack, this unit cannot be Staggered (excluding forced Staggers)
   PL: - Maks. wartość: 100\n- Na początku tury zyskuje Tarczę równą (wartość/5)% własnych maks. HP (z zaokrągleniem w dół)\n- Przy wartości co najmniej 25 przy użyciu podstawowej umiejętności ataku wszystkie monety stają się Niezniszczalnymi Monetami\n- Przy wartości co najmniej 40 nie wpada w stan przełamania (nie dotyczy przełamania wymuszonego)
623. [Słowo kluczowe [NoirShieldUpDonQuixote] — tekst klimatyczny] 검은 신. 검은 거인. 망치의 신부. 보존의 권능을 담당하는 백화점의 검은 신이 가장 직접적인 접촉적 가호. 망치는 단단하며 검은색은 모든것을 흡수하여 정지시킨다. 마치 죽음의 속성처럼.
   źródło: BattleKeywords.json :: dataList[id=NoirShieldUpDonQuixote].flavor
   limit: do 390 znaków
   EN: The Obsidian God. The Obsidian Giant. The Chaplain of the Hammer. The Obsidian God of the Grand Magasin, whose domain is the power of preservation, grants his blessing through direct contact. The hammer is hard, and its black hue absorbs all things and brings them to a halt... much like death itself.
   PL: Czarny bóg. Czarny olbrzym. Oblubienica młota. Najbardziej bezpośrednie, dotykalne błogosławieństwo czarnego boga domu towarowego, władającego mocą zachowania. Młot jest twardy, a czerń wszystko wchłania i zatrzymuje. Niczym przymiot śmierci.
624. [Słowo kluczowe [NoirNailDonQuixote] — nazwa] 약속된 못
   źródło: BattleKeywords.json :: dataList[id=NoirNailDonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[NoirNailDonQuixote]`
   limit: do 40 znaków
   EN: Promised Nail
   PL: Obiecany Gwóźdź
625. [Słowo kluczowe [NoirNailDonQuixote] — opis] - 최댓값: 30\n- 스킬 효과로 진동 폭발 시 이 효과 수치 1당, 나태 피해 1 입음 (최대 10, 스킬당 1회)\n- 턴 종료 시 수치가 4 이상이면, 다음 턴에 속박 1 얻음\n- 턴 시작 시 전장에 오트쿠튀르::르누아르 브랜드 매니저 돈키호테가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=NoirNailDonQuixote].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Upon Tremor Burst due to Skill effects, take 1 Sloth damage for every Stack (max 10; once per Skill)\n- Turn End: At 4+ Stack, gain 1 Bind next turn\n- Turn Start: If Haute Couture::Le Noir Brand Manager Don Quixote is not on the field, expires
   PL: - Maks. wartość: 30\n- Gdy efekt umiejętności wywołuje Wybuch Drżenia, otrzymuje 1 obrażenie od Lenistwa za każdy punkt wartości (maks. 10, 1 raz na umiejętność)\n- Przy wartości co najmniej 4 na koniec tury zyskuje na następną turę Spętanie 1\n- Znika, jeśli na początku tury na polu walki nie ma Menedżera marki Le Noir Don Quixote (Haute Couture)
626. [Słowo kluczowe [NoirNailDonQuixote] — tekst klimatyczny] 약속의 망치는 반드시 못을 박기로 약속됐다. 그렇기에 망치가 휘둘러진다면 그곳에 못이 없더라도 못이 있어야한다.
   źródło: BattleKeywords.json :: dataList[id=NoirNailDonQuixote].flavor
   limit: do 190 znaków
   EN: The promised hammer is bound by promise to drive in a nail. Therefore, whenever the hammer falls, a nail must exist there... even if there is none.
   PL: Młot obietnicy przyrzekł, że wbije gwóźdź bez wyjątku. Kiedy więc opada, gwóźdź musi tam być, nawet jeśli go nie ma.
627. [Słowo kluczowe [PersonalityCombustion] — nazwa] 화상 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCombustion].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityCombustion]`
   limit: do 40 znaków
   EN: Burn Identity
   PL: Tożsamość Oparzenia
628. [Słowo kluczowe [PersonalityCombustion] — opis] 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCombustion].desc
   limit: do 130 znaków
   EN: Identities that have Base Attack Skills that inflict Burn Potency, Burn Count, or Unique Burn
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą moc Oparzenia, licznik Oparzenia lub specjalne Oparzenie
629. [Słowo kluczowe [PersonalityLaceration] — nazwa] 출혈 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityLaceration].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityLaceration]`
   limit: do 40 znaków
   EN: Bleed Identity
   PL: Tożsamość Krwawienia
630. [Słowo kluczowe [PersonalityLaceration] — opis] 출혈 위력, 출혈 횟수 또는 특수 출혈을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityLaceration].desc
   limit: do 130 znaków
   EN: Identities that have Base Attack Skills that inflict Bleed Potency, Bleed Count, or Unique Bleed
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą moc Krwawienia, licznik Krwawienia lub specjalne Krwawienie
631. [Słowo kluczowe [PersonalityBurst] — nazwa] 파열 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBurst].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityBurst]`
   limit: do 40 znaków
   EN: Rupture Identity
   PL: Tożsamość Rozerwania
632. [Słowo kluczowe [PersonalityBurst] — opis] 파열 위력, 파열 횟수 또는 특수 파열을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBurst].desc
   limit: do 140 znaków
   EN: Identities that have Base Attack Skills that inflict Rupture Potency, Rupture Count, or Unique Rupture
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą moc Rozerwania, licznik Rozerwania lub specjalne Rozerwanie
633. [Słowo kluczowe [PersonalitySinking] — nazwa] 침잠 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalitySinking].name
   kontekst: identyfikator tagu w tekstach: `[PersonalitySinking]`
   limit: do 40 znaków
   EN: Sinking Identity
   PL: Tożsamość Zatonięcia
634. [Słowo kluczowe [PersonalitySinking] — opis] 침잠 위력, 침잠 횟수 또는 특수 침잠을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalitySinking].desc
   limit: do 140 znaków
   EN: Identities that have Base Attack Skills that inflict Sinking Potency, Sinking Count, or Unique Sinking
   PL: Tożsamość z podstawową umiejętnością ataku nakładającą moc Zatonięcia, licznik Zatonięcia lub specjalne Zatonięcie
635. [Słowo kluczowe [Tiphereth_Heads] — nazwa] 티페리트의 기대
   źródło: BattleKeywords.json :: dataList[id=Tiphereth_Heads].name
   kontekst: identyfikator tagu w tekstach: `[Tiphereth_Heads]`
   limit: do 40 znaków
   EN: Tiphereth's Expectation
   PL: Oczekiwanie Tiphereth
636. [Słowo kluczowe [Tiphereth_Heads] — opis] - 모든 스킬 코인이 앞면으로 나올 확률 100% 고정 (이 효과는 자신의 스킬, 패시브, 다른 효과보다 우선 적용됨)\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=Tiphereth_Heads].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All of this unit's Skill Coins have a 100% chance to flip Heads (this effect takes precedence over the Skills, Passives, and other effects of this unit)\n- Expires at Turn End
   PL: - Szansa na orła dla wszystkich monet umiejętności wynosi 100% (ten efekt ma pierwszeństwo przed własnymi umiejętnościami, pasywkami i innymi efektami)\n- Znika na koniec tury
637. [Słowo kluczowe [Tiphereth_Tails] — nazwa] 티페리트의 기대[거울]
   źródło: BattleKeywords.json :: dataList[id=Tiphereth_Tails].name
   kontekst: identyfikator tagu w tekstach: `[Tiphereth_Tails]`
   limit: do 50 znaków
   EN: Tiphereth's Expectation [Mirrored]
   PL: Oczekiwanie Tiphereth[Lustro]
638. [Słowo kluczowe [Tiphereth_Tails] — opis] - 모든 스킬 코인이 뒷면으로 나올 확률 100% 고정 (이 효과는 자신의 스킬, 패시브, 다른 효과보다 우선 적용됨)\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=Tiphereth_Tails].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All of this unit's Skill Coins have a 100% chance to flip Tails (this effect takes precedence over the Skills, Passives, and other effects of this unit)\n- Expires at Turn End
   PL: - Szansa na reszkę dla wszystkich monet umiejętności wynosi 100% (ten efekt ma pierwszeństwo przed własnymi umiejętnościami, pasywkami i innymi efektami)\n- Znika na koniec tury
639. [Słowo kluczowe [SewingKingMark] — nazwa] 바느질의 왕 표식
   źródło: BattleKeywords.json :: dataList[id=SewingKingMark].name
   kontekst: identyfikator tagu w tekstach: `[SewingKingMark]`
   limit: do 50 znaków
   EN: Mark of the King of Needleworks
   PL: Znak Króla Szycia
640. [Słowo kluczowe [SewingKingMark] — opis] - 최댓값: 1\n- 시지프 소속 인격에게 스킬로 받는 피해량 +20%\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 이번 턴에 수감자의 스킬로 받은 체력 피해(보호막 피해 포함)의 5%만큼 고정 피해를 받음\n- 사망 시 자신의 최대 체력의 10%만큼 무작위 아군 1명에게 고정 피해를 줌 (집중 전투인 경우, 부위로 판정)
   źródło: BattleKeywords.json :: dataList[id=SewingKingMark].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take +20% damage from "Sisyphe" Identities\n- Turn End: Gain 1 Bind next turn\n- Turn End: Take fixed damage equal to 5% of HP damage (including Shield damage) taken from the Sinners' Skills\n- On death, deal fixed damage equal to 10% of this unit's max HP on 1 random ally (in Focused Encounters, a Part)
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od umiejętności Tożsamości z Sisyphe +20%\n- Na koniec tury zyskuje na następną turę Spętanie 1\n- Na koniec tury otrzymuje stałe obrażenia równe 5% obrażeń HP (wraz z obrażeniami Tarczy) otrzymanych w tej turze od umiejętności Grzeszników\n- Po śmierci zadaje losowemu 1 sojusznikowi stałe obrażenia równe 10% własnych maks. HP (w skupionej walce liczy się część)
641. [Słowo kluczowe [HungrySinclair] — nazwa] 끊임없는 허기
   źródło: BattleKeywords.json :: dataList[id=HungrySinclair].name
   kontekst: identyfikator tagu w tekstach: `[HungrySinclair]`
   limit: do 40 znaków
   EN: Relentless Hunger
   PL: Nieustanny Głód
642. [Słowo kluczowe [HungrySinclair] — opis] - 최댓값: 150\n- 턴당 최대 50까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=HungrySinclair].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 150\n- Can gain up to 50 Stacks per turn
   PL: - Maks. wartość: 150\n- Można zyskać maks. 50 na turę
643. [Słowo kluczowe [TransformSinclair] — nazwa] 고귀한 품격
   źródło: BattleKeywords.json :: dataList[id=TransformSinclair].name
   kontekst: identyfikator tagu w tekstach: `[TransformSinclair]`
   limit: do 40 znaków
   EN: Noble Dignity
   PL: Szlachetna Godność
644. [Słowo kluczowe [TransformSinclair] — opis] 자신의 맥동 위력에 따라 아래 효과 얻음\n- 2 ~ : 출혈로 받는 피해량 -25%\n- 3 ~ : 기본 스킬의 출혈 위력 및 횟수 부여량 +1\n- 4 ~ : 기본 스킬의 기본 위력 +1\n\n- 속도 최솟값, 최댓값 +1\n- 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n- 르루주 소속 아군 인격(자신 포함)에게 다음 효과 적용\n· 속도 최솟값, 최댓값 +1\n· 충전 횟수를 소모하는 스킬의 효과 발동에 필요한 횟수가 부족하면, 부족한 횟수 1당 뷔페 1을 소모하여 자신의 충전 횟수 1 증가
   źródło: BattleKeywords.json :: dataList[id=TransformSinclair].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain all of the following effects based on Pulsation Potency on self:\n- 2+: Take -25% damage from Bleed\n- 3+: Base Skills inflict +1 more Bleed Potency and Count\n- 4+: Base Skill Base Power +1\n\n- Min & Max Speed +1\n- When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\n- Apply the following effects to "Le Rouge" allied Identities (including this unit):\n  · Min & Max Speed +1\n  · If there is not enough Charge Count to activate the effects of Skills that consume Charge Count, consume 1 Buffet to gain 1 Charge Count for every missing Charge Count required for activation
   PL: Zyskuje efekty zależne od własnej mocy Pulsowania:\n- 2 ~ : Obrażenia otrzymywane od Krwawienia -25%\n- 3 ~ : Moc i licznik Krwawienia nakładane podstawowymi umiejętnościami +1\n- 4 ~ : Moc bazowa podstawowych umiejętności +1\n\n- Minimalna i maksymalna szybkość +1\n- Po otrzymaniu obrażeń sprowadzających HP do 0 przez całą tę turę HP nie spada poniżej 1 (1 raz na walkę)\n\n- Na sojusznicze Tożsamości Le Rouge (wliczając tę jednostkę) działa:\n· Minimalna i maksymalna szybkość +1\n· Gdy do efektu umiejętności zużywającej licznik Ładunku brakuje licznika, za każdy brakujący punkt zużywa 1 punkt efektu Buffet i zwiększa własny licznik Ładunku o 1
645. [Słowo kluczowe [TransformSinclair] — podsumowanie] 조건에 따라 기본 스킬 강화
   źródło: BattleKeywords.json :: dataList[id=TransformSinclair].summary
   limit: do 120 znaków
   EN: Strengthen Base Skills under certain conditions
   PL: Po spełnieniu warunków wzmocnienie podstawowych umiejętności
646. [Słowo kluczowe [BoneNailSinclair] — nazwa] 라브젝트(l'abject)
   źródło: BattleKeywords.json :: dataList[id=BoneNailSinclair].name
   kontekst: identyfikator tagu w tekstach: `[BoneNailSinclair]`
   limit: do 40 znaków
   EN: L'Abject
   PL: L'Abject
647. [Słowo kluczowe [BoneNailSinclair] — opis] - 특수 출혈\n- 최댓값: 5\n- 수치 1당 르루주 소속 인격에게 받는 피해량 +2% (최대 10%)\n- 턴 시작 시 자신의 출혈 횟수 1 증가\n- 턴 종료 시 다음 턴에 (수치/2)만큼 속박 얻음 (소수점 버림)\n- 턴 시작 시 전장에 오트쿠튀르::르루주 붉은 신 싱클레어가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=BoneNailSinclair].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Bleed\n- Max Stack: 5\n- Take +2% damage from "Le Rouge" Identities for every Stack (max 10%)\n- Turn Start: Gain +1 Bleed Count\n- Turn End: Gain (Stack / 2) Bind next turn (rounded down)\n- Turn Start: If Haute Couture::The Crimson God of Le Rouge Sinclair is not on the field, this effect expires
   PL: - Specjalne Krwawienie\n- Maks. wartość: 5\n- Obrażenia otrzymywane od Tożsamości Le Rouge +2% za każdy punkt wartości (maks. 10%)\n- Na początku tury własny licznik Krwawienia rośnie o 1\n- Na koniec tury zyskuje na następną turę Spętanie równe (wartość/2) (z zaokrągleniem w dół)\n- Znika, jeśli na początku tury na polu walki nie ma Sinclaira (Haute Couture::Szkarłatny Bóg Le Rouge)
648. [Słowo kluczowe [BuffetSinclair] — nazwa] 폭주
   źródło: BattleKeywords.json :: dataList[id=BuffetSinclair].name
   kontekst: identyfikator tagu w tekstach: `[BuffetSinclair]`
   limit: do 40 znaków
   EN: Uncontrollable Rampage
   PL: Szał
649. [Słowo kluczowe [BuffetSinclair] — opis] - 최댓값: 3\n- 수치 1당 공격 레벨 +1 (최대 3)\n- 속도 최솟값, 최댓값 +1\n- 자신의 출혈 1당, 피해량 +1% (최대 15%)\n\n- 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)\n- 출혈로 받는 피해량 -50%\n- 출혈 피해로 사망하지 않음\n\n- 기본 공격 스킬 사용 시 자신의 출혈 횟수 3 증가\n- 기본 공격 스킬 적중 시 폭주 수치만큼 출혈 얻음\n\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=BuffetSinclair].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack (max 3)\n- Min & Max Speed +1\n- Deal +1% damage for every Bleed on self (max 15%)\n\n- Cannot become Staggered (excluding forced Stagger)\n- Take -50% damage from Bleed\n- Cannot be defeated by Bleed damage\n\n- On Base Attack Skill Use, gain +3 Bleed Count\n- On Base Attack Skill Hit, gain Bleed equal to Uncontrollable Rampage Stack\n\n- Turn End: Lose 1 Count
   PL: - Maks. wartość: 3\n- Poziom ataku +1 za każdy punkt wartości (maks. 3)\n- Minimalna i maksymalna szybkość +1\n- Obrażenia +1% za każdy punkt własnego Krwawienia (maks. 15%)\n\n- Nie wpada w stan przełamania (nie dotyczy przełamania wymuszonego)\n- Obrażenia otrzymywane od Krwawienia -50%\n- Nie ginie od obrażeń od Krwawienia\n\n- Przy użyciu podstawowej umiejętności ataku własny licznik Krwawienia rośnie o 3\n- Po trafieniu podstawową umiejętnością ataku zyskuje Krwawienie równe wartości Szału\n\n- Na koniec tury maleje o 1
650. [Słowo kluczowe [BuffetSinclair] — podsumowanie] 기본 공격 스킬 사용 시 자신의 출혈 횟수 증가\n 기본 공격 스킬 적중 시 폭주 수치만큼 출혈 얻음
   źródło: BattleKeywords.json :: dataList[id=BuffetSinclair].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Base Attack Skill Use, gain Bleed Count\nOn Base Attack Skill Hit, gain Bleed equal to Uncontrollable Rampage Stack
   PL: Przy użyciu podstawowej umiejętności ataku rośnie własny licznik Krwawienia\n Po trafieniu nią zyskuje Krwawienie równe wartości Szału
651. [Słowo kluczowe [DinnerField] — nazwa] 뷔페【Buffet】
   źródło: BattleKeywords.json :: dataList[id=DinnerField].name
   kontekst: identyfikator tagu w tekstach: `[DinnerField]`
   limit: do 40 znaków
   EN: Buffet
   PL: Buffet [Buffet]
652. [Słowo kluczowe [DinnerField] — opis] - 최댓값: 999\n- 전장에서 체력을 회복할 때마다 (실제로 회복한 체력 / 10)만큼 수치 증가\n(최대 100, 회복 건별 소수점 올림, E.G.O 기프트로 인한 회복 제외)\n\n- 모든 캐릭터가 수치를 공유함\n- 전투 장소 변경 시 초기화
   źródło: BattleKeywords.json :: dataList[id=DinnerField].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 999\n- This value is increased by (actual HP healed / 10) whenever allies' or enemies' HP is healed on the field\n · Max 100 per instance of healing\n · Rounded up for each instance\n · Healing from E.G.O Gifts does not count\n\n- This value is shared by all characters\n- Resets when moving to a different zone
   PL: - Maks. wartość: 999\n- Za każde leczenie HP na polu walki wartość rośnie o (faktycznie odzyskane HP / 10)\n(maks. 100, zaokrąglenie w górę osobno dla każdego leczenia, z wyłączeniem leczenia z E.G.O Giftów)\n\n- Wartość jest wspólna dla wszystkich postaci\n- Zeruje się po zmianie miejsca walki
653. [Słowo kluczowe [DinnerField] — tekst klimatyczny] 살과 고기의 뷔페가 차려졌으니, 모두 여기서 만찬을.
   źródło: BattleKeywords.json :: dataList[id=DinnerField].flavor
   limit: do 120 znaków
   EN: The Buffet of flesh and meat is served. Let this be a feasting hall for all.
   PL: Buffet z mięsa i ciała już zastawiony, niech więc wszyscy tu ucztują.
654. [Słowo kluczowe [BuffetFriendShield] — nazwa] 보좌
   źródło: BattleKeywords.json :: dataList[id=BuffetFriendShield].name
   kontekst: identyfikator tagu w tekstach: `[BuffetFriendShield]`
   limit: do 40 znaków
   EN: Attending the Divine
   PL: Asysta
655. [Słowo kluczowe [BuffetFriendShield] — opis] - 특수 원호 방어\n- 최댓값: 1\n\n- 오트쿠튀르::르루주 붉은 신 싱클레어가 적에게 일방 공격을 받으면, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경\n· 오트쿠튀르::르루주 붉은 신 싱클레어의 ‘라 가르드(la garde)’를 복사하여 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=BuffetFriendShield].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Assist Defense\n- Max Stack: 1\n\n- When Haute Couture::The Crimson God of Le Rouge Sinclair is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self\n · Then, copy and use Haute Couture::The Crimson God of Le Rouge Sinclair's "La Garde"\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n\n- Turn End: This effect expires
   PL: - Specjalne Osłanianie\n- Maks. wartość: 1\n\n- Gdy Sinclair (Haute Couture::Szkarłatny Bóg Le Rouge) przyjmuje atak jednostronny wroga, zużywa 1 punkt wartości i przekierowuje cel ataku na siebie\n· Kopiuje i używa ‘La Garde’ tego Sinclaira\n- Gdy Osłanianie ma kilku sojuszników, pierwszeństwo ma ten z najwyższą wartością\n- Ten efekt liczy się jako Osłanianie i sumuje się przy obliczaniu jego wartości\n\n- Znika na koniec tury
656. [Słowo kluczowe [BuffetFriendShield] — tekst klimatyczny] 우리의 새로운 신을 위하여.
   źródło: BattleKeywords.json :: dataList[id=BuffetFriendShield].flavor
   limit: do 120 znaków
   EN: Let us attend to our new God.
   PL: Dla naszego nowego boga.
657. [Słowo kluczowe [BuffetThirst] — nazwa] 절박한 허기
   źródło: BattleKeywords.json :: dataList[id=BuffetThirst].name
   kontekst: identyfikator tagu w tekstach: `[BuffetThirst]`
   limit: do 40 znaków
   EN: Desperate Hunger
   PL: Rozpaczliwy Głód
658. [Słowo kluczowe [BuffetThirst] — opis] - 공격 레벨 +2\n\n- 적에게 사용하는 기본 공격 스킬의 코인 시작 시, 자신의 충전 횟수 1을 소모하여 가하는 피해량 +5%\n· 출혈 위력 또는 횟수를 부여하는 스킬이면, 대신 가하는 피해량 +10% (특수 출혈 포함)\n· 전장에 뷔페가 1 이상이며, 자신의 충전 횟수가 최대가 아니면, 뷔페를 1 소모하여 자신의 충전 횟수 1 증가\n· 충전 횟수와 뷔페가 모두 없으면, 대신 자신의 최대 체력의 1%만큼 체력을 소모하여 효과 발동 (소수점 버림)\n(해당 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음. 체력이 1이어도 발동)\n\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=BuffetThirst].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2\n\n- At Coin Start of a Base Attack Skill used against an enemy, consume 1 Charge Count to deal +5% damage\n · Skills that inflict Bleed Potency or Count deal +10% damage instead (including Unique Bleed)\n · At 1+ Buffet Value on the field, if this unit is not at max Charge Count, consume 1 Buffet to gain +1 Charge Count\n · If both Charge Count and Buffet are at 0, consume 1% HP on self instead to activate the effect (rounded down; damage dealt by this effect does not Stagger or reduce this unit's HP below 1; activates even at 1 HP)\n\n- Turn End: This effect expires
   PL: - Poziom ataku +2\n\n- Przy rzucie monetą podstawowej umiejętności ataku użytej na wroga zużywa 1 licznik Ładunku: zadawane obrażenia +5%\n· Jeśli umiejętność nakłada moc lub licznik Krwawienia, zamiast tego zadawane obrażenia +10% (w tym specjalne Krwawienie)\n· Jeśli na polu walki jest co najmniej 1 punkt efektu Buffet, a własny licznik Ładunku nie jest maksymalny, zużywa 1 punkt efektu Buffet i zwiększa własny licznik Ładunku o 1\n· Gdy brak licznika Ładunku i efektu Buffet, zamiast tego zużywa 1% własnych maks. HP, by aktywować efekt (z zaokrągleniem w dół)\n(efekt ten nie powoduje przełamania ani nie obniża HP poniżej 1. Działa także przy HP równym 1)\n\n- Znika na koniec tury
659. [Słowo kluczowe [BuffetThirst] — podsumowanie] 충전 횟수를 사용하여 가하는 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=BuffetThirst].summary
   limit: do 120 znaków
   EN: Consume Charge Count to deal more damage
   PL: Zużywa licznik Ładunku i zwiększa zadawane obrażenia
660. [Słowo kluczowe [BuffetThirst] — tekst klimatyczny] 굶주릴수록 절박해지고, 내몰릴수록 절실해진다.
   źródło: BattleKeywords.json :: dataList[id=BuffetThirst].flavor
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The sharper one hungers, the fiercer the desperation.\nThe further one is driven, the deeper the longing.
   PL: Im większy głód, tym większa rozpacz, a im bardziej przyparty do muru, tym goręcej pragnie.
661. [Słowo kluczowe [RougeFamilySinclair] — nazwa] 붉은 요람
   źródło: BattleKeywords.json :: dataList[id=RougeFamilySinclair].name
   kontekst: identyfikator tagu w tekstach: `[RougeFamilySinclair]`
   limit: do 40 znaków
   EN: Crimson Cradle
   PL: Szkarłatna Kołyska
662. [Słowo kluczowe [RougeFamilySinclair] — opis] 자신을 제외한 르루주 소속 아군이 조건 만족 시 다음 효과 발동\n- 해당 캐릭터가 사망한 상태여도 효과 유지\n\n오트쿠튀르::르루주 부티크 이스마엘\n- 해당 캐릭터가 새단장 상태이면, 자신의 최대 체력 10% 증가. 기본 공격 적중 시 자신의 최대 체력의 5%만큼 체력 회복 (소수점 올림, 턴당 5회)\n\n오트쿠튀르::르루주 바느질의 왕 히스클리프\n- '라 드망드(la demande)'스킬 코인 적중 시 맥동 횟수를 1 얻고, 자신의 최대 체력의 5%만큼 회복
   źródło: BattleKeywords.json :: dataList[id=RougeFamilySinclair].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When conditions are met by other "Le Rouge" allies, activate corresponding effects for Haute Couture::The Crimson God of Le Rouge Sinclair\n- Effects remain active even if the corresponding ally is defeated\n\nHaute Couture::Boutique du Rouge Ishmael\n- If Ishmael is in "Full Makeover" state, Sinclair's max HP +10%; Sinclair heals 5% max HP On Base Attack Hit (rounded up, 5 times per turn)\n\nHaute Couture::Le Rouge King of Needleworks Heathcliff\n- On Hit using the "La Demande" Skill's Coins, gain +1 Pulsation Count and heal 5% HP
   PL: Gdy inny sojusznik Le Rouge spełni warunek, aktywują się efekty:\n- Efekt trwa nawet po śmierci tej postaci\n\nHaute Couture::Boutique du Rouge Ishmael\n- Jeśli ma stan Nowa Odsłona, własne maks. HP +10%. Po trafieniu podstawowym atakiem odzyskuje HP równe 5% maks. HP (z zaokrągleniem w górę, 5 razy na turę)\n\nHaute Couture::Król Szycia Le Rouge Heathcliff\n- Po trafieniu monetą umiejętności ‘La Demande’ zyskuje 1 licznik Pulsowania i odzyskuje HP równe 5% maks. HP
663. [Słowo kluczowe [NiddlePinGather] — nazwa] 작고 뾰족한 못
   źródło: BattleKeywords.json :: dataList[id=NiddlePinGather].name
   kontekst: identyfikator tagu w tekstach: `[NiddlePinGather]`
   limit: do 40 znaków
   EN: Tiny and Sharp Nails
   PL: Drobne, ostre gwoździe
664. [Słowo kluczowe [NiddlePinGather] — opis] - 최댓값 : 30
   źródło: BattleKeywords.json :: dataList[id=NiddlePinGather].desc
   limit: do 120 znaków
   EN: - Max Stack: 30
   PL: - Maks. wartość : 30
665. [Słowo kluczowe [NiddlePinAlly] — nazwa] 바늘못
   źródło: BattleKeywords.json :: dataList[id=NiddlePinAlly].name
   kontekst: identyfikator tagu w tekstach: `[NiddlePinAlly]`
   limit: do 40 znaków
   EN: Naildle
   PL: Igłogwóźdź
666. [Słowo kluczowe [NiddlePinAlly] — opis] - 특수 출혈\n- 최댓값 : 10\n- 턴 종료시 수치 1 감소\n\n- 이 효과의 수치가 감소할 때, 감소량 1당 효과 보유자의 출혈 위력이 1 증가하고 색욕 피해 3 받음\n\n- 전장에 적 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 있으면, 턴 종료시 이 효과 보유자가 라브젝트(l'abject) 1 얻음
   źródło: BattleKeywords.json :: dataList[id=NiddlePinAlly].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Bleed\n- Max Stack: 10\n- Turn End: Lose 1 Stack\n\n- When losing this effect's Stack, gain 1 Bleed Potency and take 3 Lust damage for every Stack lost\n\n- Turn End: If enemy Haute Couture::The Crimson God of Le Rouge Sinclair is on the field and this unit has this effect, this unit gains 1 L'Abject
   PL: - Specjalne Krwawienie\n- Maks. wartość : 10\n- Na koniec tury wartość maleje o 1\n\n- Za każdy punkt, o który maleje wartość tego efektu, moc Krwawienia posiadacza rośnie o 1 i otrzymuje on 3 obrażenia od Żądzy\n\n- Jeśli na polu walki jest wroga Tożsamość Sinclaira (Haute Couture::Szkarłatny Bóg Le Rouge), na koniec tury posiadacz tego efektu zyskuje L'Abject 1
667. [Słowo kluczowe [NiddlePinnedAlly] — nazwa] 박제 상태
   źródło: BattleKeywords.json :: dataList[id=NiddlePinnedAlly].name
   kontekst: identyfikator tagu w tekstach: `[NiddlePinnedAlly]`
   limit: do 40 znaków
   EN: Taxidermized
   PL: Wypreparowanie
668. [Słowo kluczowe [NiddlePinnedAlly] — opis] - 최댓값 : 1\n- 스킬 최종 위력 -1\n- 자신이 공격 스킬 사용 시, 자신의 출혈 발동, 출혈 횟수 1 감소 (스킬당 1회) \n- 턴 종료시 다음 턴에 출혈 횟수 2, 위력 감소 1, 속박 2 얻음\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=NiddlePinnedAlly].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Skill Final Power -1\n- On Attack Skill Use, activate Bleed on self and lose 1 Bleed Count (once per Skill)\n- Turn End: Gain +2 Bleed Count, 1 Power Down, and 2 Bind next turn\n- Turn End: This effect expires
   PL: - Maks. wartość : 1\n- Moc końcowa umiejętności -1\n- Przy użyciu umiejętności ataku wywołuje efekt Krwawienia na sobie, licznik Krwawienia -1 (1 raz na umiejętność) \n- Na koniec tury zyskuje na następną turę licznik Krwawienia 2, Spadek Mocy 1, Spętanie 2\n- Znika na koniec tury
669. [Słowo kluczowe [NeedlekinAlly] — nazwa] 바늘이
   źródło: BattleKeywords.json :: dataList[id=NeedlekinAlly].name
   kontekst: identyfikator tagu w tekstach: `[NeedlekinAlly]`
   limit: do 40 znaków
   EN: Needlekin
   PL: Igiełek
670. [Słowo kluczowe [NeedlekinAlly] — opis] - 최댓값 : 3\n- 수치 1당 공격 레벨 +1
   źródło: BattleKeywords.json :: dataList[id=NeedlekinAlly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack
   PL: - Maks. wartość : 3\n- Poziom ataku +1 za każdy punkt wartości
671. [Słowo kluczowe [NeedlekinAlly] — tekst klimatyczny] 쪼용! 쪼용!
   źródło: BattleKeywords.json :: dataList[id=NeedlekinAlly].flavor
   limit: do 120 znaków
   EN: Shaddap! Shaddap!
   PL: Cisio! Cisio!
672. [Słowo kluczowe [HowlingCocoonAlly] — nazwa] 고치의 울음소리 - 미약
   źródło: BattleKeywords.json :: dataList[id=HowlingCocoonAlly].name
   kontekst: identyfikator tagu w tekstach: `[HowlingCocoonAlly]`
   limit: do 40 znaków
   EN: Cry of the Cocoon - Frail
   PL: Płacz Kokonu - Nikły
673. [Słowo kluczowe [HowlingCocoonAlly] — opis] - 최댓값 : 5\n- 기본 스킬 최종 위력 +1\n- 기본 스킬 적중시 최대 체력의 3%만큼 체력 회복 (턴당 5회)\n\n- 턴 시작시 아군 오트쿠튀르::르루주 붉은 신 싱클레어가 전장에 없으면 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=HowlingCocoonAlly].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Base Skill Final Power +1\n- On Hit using Base Skills, heal 3% HP (5 times per turn)\n\n- Turn Start: If allied Haute Couture::The Crimson God of Le Rouge Sinclair is not on the field, this effect expires
   PL: - Maks. wartość : 5\n- Moc końcowa podstawowych umiejętności +1\n- Po trafieniu podstawową umiejętnością odzyskuje HP równe 3% maks. HP (5 razy na turę)\n\n- Znika, jeśli na początku tury na polu walki nie ma sojuszniczego Sinclaira (Haute Couture::Szkarłatny Bóg Le Rouge)
674. [Słowo kluczowe [HowlingCocoonTwoAlly] — nazwa] 고치의 울음소리 - 악성
   źródło: BattleKeywords.json :: dataList[id=HowlingCocoonTwoAlly].name
   kontekst: identyfikator tagu w tekstach: `[HowlingCocoonTwoAlly]`
   limit: do 40 znaków
   EN: Cry of the Cocoon - Vicious
   PL: Płacz Kokonu - Złośliwy
675. [Słowo kluczowe [HowlingCocoonTwoAlly] — opis] - 최댓값 : 1\n- 기본 스킬 최종 위력 +1\n- 기본 스킬 피해량 +10%\n- 기본 스킬 적중시 최대 체력의 6%만큼 체력 회복 (턴당 5회)\n\n- 턴 시작시 아군 오트쿠튀르::르루주 붉은 신 싱클레어가 전장에 없으면 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=HowlingCocoonTwoAlly].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Base Skill Final Power +1\n- Deal +10% damage using Base Skills\n- On Hit using Base Skills, heal 6% HP (5 times per turn)\n\n- Turn Start: If allied Haute Couture::The Crimson God of Le Rouge Sinclair is not on the field, this effect expires
   PL: - Maks. wartość : 1\n- Moc końcowa podstawowych umiejętności +1\n- Obrażenia podstawowych umiejętności +10%\n- Po trafieniu podstawową umiejętnością odzyskuje HP równe 6% maks. HP (5 razy na turę)\n\n- Znika, jeśli na początku tury na polu walki nie ma sojuszniczego Sinclaira (Haute Couture::Szkarłatny Bóg Le Rouge)
676. [Słowo kluczowe [NoirBindArmorAlly] — nazwa] 르누아르 우스티드 원단 코트
   źródło: BattleKeywords.json :: dataList[id=NoirBindArmorAlly].name
   kontekst: identyfikator tagu w tekstach: `[NoirBindArmorAlly]`
   limit: do 40 znaków
   EN: Le Noir: Worsted Overcoat
   PL: Płaszcz z Czesanki Le Noir
677. [Słowo kluczowe [NoirBindArmorAlly] — opis] - 최댓값 : 15\n- 수치 5당, 공격 레벨 +1, 방어 레벨 +1\n- 보호막이 있는 상태에서 피격 시, 1 증가 (턴당 최대 5)\n- 턴 종료 시 다음 턴에 (수치 x 5)만큼 보호막 얻고 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=NoirBindArmorAlly].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- Offense Level +1, Defense Level +1 for every 5 Stack\n- When hit while this unit has Shield, gain 1 Stack (5 Stacks per turn)\n- Turn End: Next turn, gain (Stack x 5) Shield and lose 1 Stack
   PL: - Maks. wartość : 15\n- Poziom ataku +1, poziom obrony +1 za każde 5 punktów wartości\n- Po przyjęciu ciosu z aktywną Tarczą rośnie o 1 (maks. 5 na turę)\n- Na koniec tury zyskuje na następną turę Tarczę równą (wartość x 5), a wartość maleje o 1
678. [Słowo kluczowe [ReadyToListenHonglu] — nazwa] 낭독 준비
   źródło: BattleKeywords.json :: dataList[id=ReadyToListenHonglu].name
   kontekst: identyfikator tagu w tekstach: `[ReadyToListenHonglu]`
   limit: do 40 znaków
   EN: Ready to Narrate
   PL: Gotowość do Czytania
679. [Słowo kluczowe [ReadyToListenHonglu] — opis] - 최댓값 : 2\n- 턴 종료시 다음 턴에 수치만큼 보호 얻음\n- 턴 종료시 최댓값이면, 전부 소모하여 다음 턴에 경청의 시간을 2 얻음\n- 턴당 최대 1만 획득 가능\n- 경청의 시간이 있으면, 낭독 준비는 얻을 수 없음
   źródło: BattleKeywords.json :: dataList[id=ReadyToListenHonglu].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn End: Gain (Stack) Protection next turn\n- Turn End: At max Stack, consume all Stacks to gain 2 Time to Listen next turn\n- Can gain up to 1 Stack per turn\n- If this unit has Time to Listen, it cannot gain Ready to Narrate
   PL: - Maks. wartość : 2\n- Na koniec tury zyskuje na następną turę Ochronę równą wartości\n- Jeśli na koniec tury wartość jest maksymalna, zużywa całość i zyskuje na następną turę Czas Słuchania 2\n- Można zyskać maks. 1 na turę\n- Mając Czas Słuchania, nie można zyskać Gotowości do Czytania
680. [Słowo kluczowe [TimeToListenHonglu] — nazwa] 경청의 시간
   źródło: BattleKeywords.json :: dataList[id=TimeToListenHonglu].name
   kontekst: identyfikator tagu w tekstach: `[TimeToListenHonglu]`
   limit: do 40 znaków
   EN: Time to Listen
   PL: Czas Słuchania
681. [Słowo kluczowe [TimeToListenHonglu] — opis] - 최댓값 : 2\n- 자신의 기본 스킬의 기본 위력 +1\n- 전투 시작시 가장 왼쪽 슬롯에 더하기 코인 스킬을 장착한 인격의 정신력 4 회복, 빼기 코인 스킬을 장착한 인격의 정신력 4 감소 (수감자 별 턴당 1회)\n· 해당 효과로 대상의 정신력이 -40 미만으로 내려가지 않음\n- 전투 시작시 더하기 코인 스킬을 장착한 인격의 정신력이 40 이상이거나 빼기 코인 스킬을 장착한 인격의 정신력이 -40 이하이면, 해당 인격에게 나태 피해량 증가 1 부여 (수감자 별 턴당 1회)\n· 해당 인격이 르누아르 소속이면, 추가로 기본 위력 증가 1 부여\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=TimeToListenHonglu].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Base Skill Base Power +1\n- Combat Start (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills in their leftmost Slots heal 4 SP\n  · Identities that equipped Minus Coin Skills in their leftmost Slots lose 4 SP (this effect cannot reduce the unit's SP below -40)\n- Combat Start: Apply 1 Sloth DMG Up on the following Identities (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills and have 40 or higher SP; Le Noir Identities additionally gain 1 Base Power Up\n  · Identities that equipped Minus Coin Skills and have -40 or lower SP; Le Noir Identities additionally gain 1 Base Power Up\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 2\n- Moc bazowa własnych podstawowych umiejętności +1\n- Na początku walki Tożsamość z umiejętnością z monetą dodatnią w slocie najbardziej po lewej odzyskuje 4 pkt Poczytalności, a z monetą ujemną traci 4 pkt Poczytalności (1 raz na turę na Grzesznika)\n· Ten efekt nie obniża Poczytalności celu poniżej -40\n- Jeśli na początku walki Tożsamość z monetą dodatnią ma Poczytalność co najmniej 40 albo z monetą ujemną Poczytalność -40 lub mniej, nakłada na nią Wzrost Obrażeń od Lenistwa 1 (1 raz na turę na Grzesznika)\n· Tożsamości z Le Noir nakłada dodatkowo Wzrost Mocy Bazowej 1\n- Na koniec tury maleje o 1
682. [Słowo kluczowe [WarinessHonglu] — nazwa] 경청 형벌
   źródło: BattleKeywords.json :: dataList[id=WarinessHonglu].name
   kontekst: identyfikator tagu w tekstach: `[WarinessHonglu]`
   limit: do 40 znaków
   EN: Auditive Punishment
   PL: Kara za Niesłuchanie
683. [Słowo kluczowe [WarinessHonglu] — opis] - 최댓값 : 2\n- 수치만큼 공격 레벨 -1\n- 경청의 시간을 보유한 인격이 있을 때, 르누아르 소속 인격에게 받는 피해량 +(수치 x 10)%\n- 경청의 시간을 보유한 인격이 있을 때, 턴 종료시 1 감소 (이 효과를 부여한 인격이 퇴각 및 사망했으면, 소멸)
   źródło: BattleKeywords.json :: dataList[id=WarinessHonglu].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Lose Offense Level equal to Stack\n- If there is an Identity that has Time to Listen, take +(Stack x 10)% damage from "Le Noir" Identities\n- Turn End: If there is an Identity that has Time to Listen, lose 1 Stack (if the Identity that inflicted this effect has been defeated or Retreated, expires)
   PL: - Maks. wartość : 2\n- Poziom ataku -(wartość)\n- Gdy jest Tożsamość z efektem Czas Słuchania, obrażenia otrzymywane od Tożsamości Le Noir +(wartość x 10)%\n- Gdy jest Tożsamość z efektem Czas Słuchania, na koniec tury maleje o 1 (znika, jeśli nakładająca go Tożsamość się wycofała lub zginęła)
684. [Słowo kluczowe [ComboWedge] — nazwa] 승기
   źródło: BattleKeywords.json :: dataList[id=ComboWedge].name
   kontekst: identyfikator tagu w tekstach: `[ComboWedge]`
   limit: do 40 znaków
   EN: Momentum
   PL: Zwycięski Impet
685. [Słowo kluczowe [ComboWedge] — opis] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n턴 시작 시 자신이 흐트러짐 상태면, 흐트러짐 해제 (전투당 1회, 강제 흐트러짐 제외)
   źródło: BattleKeywords.json :: dataList[id=ComboWedge].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Can gain up to 20 Stacks per turn\nTurn Start: If this unit is Staggered, recover from Stagger (once per Encounter; excluding forced Staggers)
   PL: - Maks. wartość : 30\n- Można zyskać maks. 20 na turę\nJeśli na początku tury jest w stanie przełamania, wychodzi z niego (1 raz na walkę, nie dotyczy przełamania wymuszonego)
686. [Słowo kluczowe [ComboWedgeDawn] — nazwa] 새벽의 유대
   źródło: BattleKeywords.json :: dataList[id=ComboWedgeDawn].name
   kontekst: identyfikator tagu w tekstach: `[ComboWedgeDawn]`
   limit: do 40 znaków
   EN: Dawn's Camaraderie
   PL: Więź Brzasku
687. [Słowo kluczowe [ComboWedgeDawn] — opis] - 최댓값 : 5
   źródło: BattleKeywords.json :: dataList[id=ComboWedgeDawn].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Słowo kluczowe [WedgeOffice] — nazwa] 쐐기 사무소
   źródło: BattleKeywords.json :: dataList[id=WedgeOffice].name
   kontekst: identyfikator tagu w tekstach: `[WedgeOffice]`
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
689. [Słowo kluczowe [WedgeOffice] — opis] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 전투 시작 시 관통 피해량 증가 1 얻음\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeOffice].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- Combat Start: At 3 Stacks, gain 1 Pierce DMG Up\n- Expires at Turn End
   PL: - Maks. wartość : 3\n- Poziom ataku +1 za każdy punkt wartości\n- Przy wartości 3 na początku walki zyskuje Wzrost Obrażeń od Przebicia 1\n- Znika na koniec tury
690. [Słowo kluczowe [DespairKnightEGOProtect] — nazwa] 기사의 수호
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOProtect].name
   kontekst: identyfikator tagu w tekstach: `[DespairKnightEGOProtect]`
   limit: do 50 znaków
   EN: The Knight's Loyal Protection
   PL: Opieka Rycerza
691. [Słowo kluczowe [DespairKnightEGOProtect] — opis] 기본값 : 3\n자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n턴 종료시 1 감소\n부여한 캐릭터가 퇴각 또는 사망하거나, 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 동일한 효과가 부여될 경우 교체됨.\n\n적에게 사망 시, 공격자에게 다음 턴에 취약 2를 부여하고, 이 효과 부여자가 다음 턴에 공격 위력 증가 2, 피해량 증가 3 얻음 (턴당 1회)
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOProtect].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 3\nThis unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nTurn End: Lose 1 Stack\nExpires when the character that applied this effect retreats, is defeated, or applies this effect to a different target; replaced when another character applies an equivalent effect\n\nIf this unit is defeated by an enemy, inflict 2 Fragile against the attacker next turn, and the unit that applied this effect gains 2 Attack Power Up and 3 Damage Up next turn (once per turn)
   PL: Wartość bazowa : 3\nWłasne odporności fizyczne powyżej 1,5 zostają obniżone do 1,5 (nie dotyczy stanu przełamania)\nW stanie przełamania otrzymywane obrażenia -30% (w tym przy przełamaniu wymuszonym)\n\nNa koniec tury maleje o 1\nZnika, gdy nakładający się wycofa, zginie lub nałoży ten efekt na inny cel. Ten sam efekt od innej postaci zastępuje poprzedni.\n\nPo śmierci z rąk wroga nakłada na atakującego na następną turę Podatność 2, a nakładający zyskuje na następną turę Wzrost Mocy Ataku 2, Wzrost Obrażeń 3 (1 raz na turę)
692. [Słowo kluczowe [DespairKnightEGOSword] — nazwa] 눈물로 벼려낸 검
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOSword].name
   kontekst: identyfikator tagu w tekstach: `[DespairKnightEGOSword]`
   limit: do 40 znaków
   EN: Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami
693. [Słowo kluczowe [DespairKnightEGOSword] — opis] - 최댓값 : 3\n- 충전을 얻거나 소모하는 스킬 피해량 +(충전 위력 x 2)% (최대 10%)\n- 관통 또는 오만 스킬 피해량 +(수치 x 5)%\n- 자신의 관통 또는 오만 스킬 적중시, (이 효과 수치 x 2) + (해당 코인 최종 피해량의 5%)만큼 오만 피해\n- 공격 종료시, 메인 타겟이 적이면 수치만큼 침잠 위력 부여
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOSword].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Skills that gain or consume Charge deal +(Charge Potency x 2)% damage (max 10%)\n- Pierce Skills and Pride Skills deal +(Stack x 5)% damage\n- On Hit using this unit's Pierce or Pride Skills, deal Pride damage equal to ((Stack x 2) + (5% of the Coin's final damage))\n- Attack End: If the main target is an enemy, inflict Sinking Potency equal to Stack
   PL: - Maks. wartość : 3\n- Obrażenia umiejętności zyskujących lub zużywających Ładunek +(moc Ładunku x 2)% (maks. 10%)\n- Obrażenia umiejętności typu Przebicie lub Pycha +(wartość x 5)%\n- Po trafieniu własną umiejętnością typu Przebicie lub Pycha zadaje obrażenia od Pychy: (wartość efektu x 2) + (5% końcowych obrażeń danej monety)\n- Po ataku, jeśli główny cel to wróg, nakłada mu moc Zatonięcia równą wartości
694. [Słowo kluczowe [DespairKnightEGOMind] — nazwa] 닳아버린 긍지
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOMind].name
   kontekst: identyfikator tagu w tekstach: `[DespairKnightEGOMind]`
   limit: do 40 znaków
   EN: Weathered Pride
   PL: Wytarta Duma
695. [Słowo kluczowe [DespairKnightEGOMind] — opis] - 최댓값 : 999\n- 턴당 최대 500까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOMind].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 999\n- Can gain up to 500 Stacks per turn
   PL: - Maks. wartość : 999\n- Można zyskać maks. 500 na turę
696. [Słowo kluczowe [DespairKnightEGOAlly] — nazwa] 잊혀진 기사의 검
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOAlly].name
   kontekst: identyfikator tagu w tekstach: `[DespairKnightEGOAlly]`
   limit: do 40 znaków
   EN: Sword of a Forgotten Knight
   PL: Miecz Zapomnianego Rycerza
697. [Słowo kluczowe [DespairKnightEGOAlly] — opis] - 최댓값 : 3\n- 관통 또는 오만 스킬에 피격 시 수치 1 증가 (스킬당 1회)\n· 수치가 최대치면, 오만 피해를 50 받고 이 효과 소멸. 이번 턴과 다음 턴에 관통 취약 1 얻음\n- 이 효과는 동시에 하나의 캐릭터만 보유할 수 있음 (다른 대상에게 부여 시 기존의 효과 소멸)
   źródło: BattleKeywords.json :: dataList[id=DespairKnightEGOAlly].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When hit by Pierce or Pride Skills, gain 1 Stack (once per Skill)\n · At max Stack, take 50 Pride damage; then, this effect expires. Gain 1 Pierce Fragility this turn and next turn\n- Only 1 character can have this effect at any given time (existing effect expires when this effect is inflicted on another target)
   PL: - Maks. wartość : 3\n- Po przyjęciu ciosu umiejętnością typu Przebicie lub Pycha wartość rośnie o 1 (1 raz na umiejętność)\n· Przy maksymalnej wartości otrzymuje 50 obrażeń od Pychy i efekt znika. W tej i następnej turze zyskuje Podatność na Przebicie 1\n- Ten efekt może mieć naraz tylko jedna postać (nałożenie na inny cel usuwa poprzedni)
698. [Słowo kluczowe [BattleFieldKnow] — nazwa] 전장 파악
   źródło: BattleKeywords.json :: dataList[id=BattleFieldKnow].name
   kontekst: identyfikator tagu w tekstach: `[BattleFieldKnow]`
   limit: do 40 znaków
   EN: Field Analysis
   PL: Rozeznanie w Polu Walki
699. [Słowo kluczowe [BattleFieldKnow] — opis] - 최댓값: 5\n- 이 효과의 수치가 증가할 때, 자신의 호흡 횟수 1 증가\n- 턴 종료 시 수치만큼 자신의 호흡 횟수 증가\n- 턴 시작 시 자신이 흐트러짐 상태면, 흐트러짐 해제 (전투당 2회, 강제 흐트러짐 제외)\n- 이 효과 수치에 따라 기본 공격 스킬이 아래 효과 얻음\n· 2 ~ : 스킬 사용 시 적에게 가하는 피해량 +(30/코인 수)% (소수점 버림)\n· 3 ~ : 코인 위력 +1, 스킬 사용 시 마지막 코인이 파괴 불가 코인이 됨\n· 4 ~ : 스킬 사용 시 적에게 가하는 피해량 +(30/코인 수)% (소수점 버림)\n· 5 ~ : 공격 시작 시부터 공격 종료 시까지 공격 대상의 관통 내성 +0.1\n- 피해량 증가와 파괴 불가 코인 변경은 스킬 사용 직전의 수치로 판정
   źródło: BattleKeywords.json :: dataList[id=BattleFieldKnow].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Gain +1 Poise Count when gaining Stacks of this effect\n- Turn End: Gain +(Stack) Poise Count\n- Turn Start: If this unit is Staggered at Turn Start, recover from Stagger (2 times per Encounter; excluding forced Staggers)\n- Base Attack Skills gain the following effects based on Stack:\n  · 2+: On Skill Use, deal +(30 / # of Coins)% damage on enemies (rounded down)\n  · 3+: Coin Power +1; On Skill Use, convert the final Coin to Unbreakable Coin\n  · 4+: On Skill Use, deal +(30 / # of Coins)% damage on enemies (rounded down)\n  · 5+: Target's Pierce Resist. +0.1 from Attack Start to Attack End\n- The Stack immediately before Skill Use is used to determine whether the damage-boosting and Unbreakable Coin conversion effects are activated
   PL: - Maks. wartość: 5\n- Gdy wartość tego efektu rośnie, własny licznik Oddechu rośnie o 1\n- Na koniec tury własny licznik Oddechu rośnie o wartość efektu\n- Jeśli na początku tury jest w stanie przełamania, wychodzi z niego (2 razy na walkę, nie dotyczy przełamania wymuszonego)\n- Zależnie od wartości podstawowe umiejętności ataku zyskują:\n· 2 ~ : Przy użyciu obrażenia zadawane wrogom +(30/liczba monet)% (z zaokrągleniem w dół)\n· 3 ~ : Moc monety +1, przy użyciu ostatnia moneta staje się Niezniszczalną Monetą\n· 4 ~ : Przy użyciu obrażenia zadawane wrogom +(30/liczba monet)% (z zaokrągleniem w dół)\n· 5 ~ : Od początku do końca ataku odporność celu na Przebicie +0,1\n- Wzrost obrażeń i zmianę w Niezniszczalną Monetę określa wartość tuż przed użyciem umiejętności
700. [Słowo kluczowe [WedgeMarkYellow] — nazwa] 쐐기 - 돈키호테
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkYellow].name
   kontekst: identyfikator tagu w tekstach: `[WedgeMarkYellow]`
   limit: do 40 znaków
   EN: Wedge - Don Quixote
   PL: Klin - Don Quixote

## Słowa kluczowe bitwy — BattleKeywords (część 3/3)
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

701. [Słowo kluczowe [WedgeMarkYellow] — opis] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 싱클레어의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkYellow].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Sinclair\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks. wartość: 8\n- Po osiągnięciu odpowiedniej wartości wzmacnia się określona umiejętność Sinclaira, Fiksera z Biura Klin\n- Na koniec tury własny licznik Drżenia rośnie o 1\n- Znika, jeśli na początku tury na polu walki nie ma wrogiej postaci z Biura Klin
702. [Słowo kluczowe [WedgeMarkGreen] — nazwa] 쐐기 - 싱클레어
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkGreen].name
   kontekst: identyfikator tagu w tekstach: `[WedgeMarkGreen]`
   limit: do 40 znaków
   EN: Wedge - Sinclair
   PL: Klin - Sinclair
703. [Słowo kluczowe [WedgeMarkGreen] — opis] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 돈키호테의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=WedgeMarkGreen].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Don Quixote\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks. wartość: 8\n- Po osiągnięciu odpowiedniej wartości wzmacnia się określona umiejętność Don Quixote, Fiksera z Biura Klin\n- Na koniec tury własny licznik Drżenia rośnie o 1\n- Znika, jeśli na początku tury na polu walki nie ma wrogiej postaci z Biura Klin
704. [Słowo kluczowe [ComboSkill] — nazwa] 연
   źródło: BattleKeywords.json :: dataList[id=ComboSkill].name
   kontekst: identyfikator tagu w tekstach: `[ComboSkill]`
   limit: do 40 znaków
   EN: Joint Combo
   PL: Współdziałanie
705. [Słowo kluczowe [ComboSkill] — opis] 해당하는 인격이 전장에 행동 가능한 상태로 생존해 있으면, 추가 효과 발동 (해당하는 인격이 모든 종류의 행동 불가 상태, E.G.O 침식, 흐트러짐 상태인 경우, 발동하지 않음)
   źródło: BattleKeywords.json :: dataList[id=ComboSkill].desc
   limit: do 320 znaków
   EN: If the pertinent Identity is on the field, alive, and isn't immobilized, activate the linked effects (does not activate if the pertinent Identity is in any of the following states: all types of immobilized states, E.G.O Corrosions, and Staggers)
   PL: Jeśli wskazana Tożsamość żyje na polu walki i może działać, aktywuje się dodatkowy efekt (nie działa, gdy Tożsamość jest w dowolnym stanie uniemożliwiającym działanie, w Korozji E.G.O lub w stanie przełamania)

## Słowa kluczowe bitwy — BattleKeywords_Mirror3
- plik gry: `BattleKeywords_Mirror3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

706. [Słowo kluczowe [MDcFaBa] — nazwa] 화상 추가 부여
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBa].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBa]`
   limit: do 40 znaków
   EN: Inflict additional Burn
   PL: Dodatkowe Nakładanie Oparzenia
707. [Słowo kluczowe [MDcFaBa] — opis] 스킬로 부여하는 화상 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBa].desc
   limit: do 120 znaków
   EN: Inflict +1 more Burn with Skills
   PL: Oparzenie nakładane umiejętnościami +1
708. [Słowo kluczowe [MDcFaBb] — nazwa] 출혈 추가 부여
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBb].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBb]`
   limit: do 40 znaków
   EN: Inflict additional Bleed
   PL: Dodatkowe Nakładanie Krwawienia
709. [Słowo kluczowe [MDcFaBb] — opis] 스킬로 부여하는 출혈 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBb].desc
   limit: do 120 znaków
   EN: Inflict +1 more Bleed with Skills
   PL: Krwawienie nakładane umiejętnościami +1
710. [Słowo kluczowe [MDcFaBc] — nazwa] 진동 추가 부여
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBc].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBc]`
   limit: do 40 znaków
   EN: Inflict additional Tremor
   PL: Dodatkowe Nakładanie Drżenia
711. [Słowo kluczowe [MDcFaBc] — opis] 스킬로 부여하는 진동 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBc].desc
   limit: do 120 znaków
   EN: Inflict +1 more Tremor with Skills
   PL: Drżenie nakładane umiejętnościami +1
712. [Słowo kluczowe [MDcFaBd] — nazwa] 파열 추가 부여
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBd].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBd]`
   limit: do 40 znaków
   EN: Inflict additional Rupture
   PL: Dodatkowe Nakładanie Rozerwania
713. [Słowo kluczowe [MDcFaBd] — opis] 스킬로 부여하는 파열 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBd].desc
   limit: do 120 znaków
   EN: Inflict +1 more Rupture with Skills
   PL: Rozerwanie nakładane umiejętnościami +1
714. [Słowo kluczowe [MDcFaBe] — nazwa] 침잠 추가 부여
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBe].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBe]`
   limit: do 40 znaków
   EN: Inflict additional Sinking
   PL: Dodatkowe Nakładanie Zatonięcia
715. [Słowo kluczowe [MDcFaBe] — opis] 스킬로 부여하는 침잠 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBe].desc
   limit: do 120 znaków
   EN: Inflict +1 more Sinking with Skills
   PL: Zatonięcie nakładane umiejętnościami +1
716. [Słowo kluczowe [MDcFaBf] — nazwa] 참격 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBf].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBf]`
   limit: do 40 znaków
   EN: Slash Boost
   PL: Wzmocnienie Cięcia
717. [Słowo kluczowe [MDcFaBf] — opis] 참격 속성으로 가하는 피해량 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBf].desc
   limit: do 120 znaków
   EN: Slash damage +15%
   PL: Obrażenia zadawane typem Cięcie +15%
718. [Słowo kluczowe [MDcFaBg] — nazwa] 관통 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBg].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBg]`
   limit: do 40 znaków
   EN: Pierce Boost
   PL: Wzmocnienie Przebicia
719. [Słowo kluczowe [MDcFaBg] — opis] 관통 속성으로 가하는 피해량 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBg].desc
   limit: do 120 znaków
   EN: Pierce damage +15%
   PL: Obrażenia zadawane typem Przebicie +15%
720. [Słowo kluczowe [MDcFaBh] — nazwa] 타격 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBh].name
   kontekst: identyfikator tagu w tekstach: `[MDcFaBh]`
   limit: do 40 znaków
   EN: Blunt Boost
   PL: Wzmocnienie Uderzenia
721. [Słowo kluczowe [MDcFaBh] — opis] 타격 속성으로 가하는 피해량 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFaBh].desc
   limit: do 120 znaków
   EN: Blunt damage +15%
   PL: Obrażenia zadawane typem Uderzenie +15%
722. [Słowo kluczowe [MDcFbBa] — nazwa] 속성 내성 강화 (분노 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBa].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBa]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Wrath)
   PL: Większa odporność (bez: Gniew)
723. [Słowo kluczowe [MDcFbBa] — opis] 분노 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBa].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Wrath)
   PL: Mnożniki odporności na typy inne niż Gniew -0,1
724. [Słowo kluczowe [MDcFbBb] — nazwa] 속성 내성 강화 (색욕 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBb].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBb]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Lust)
   PL: Większa odporność (bez: Żądza)
725. [Słowo kluczowe [MDcFbBb] — opis] 색욕 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBb].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Lust)
   PL: Mnożniki odporności na typy inne niż Żądza -0,1
726. [Słowo kluczowe [MDcFbBc] — nazwa] 속성 내성 강화 (나태 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBc].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBc]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Sloth)
   PL: Większa odporność (bez: Lenistwo)
727. [Słowo kluczowe [MDcFbBc] — opis] 나태 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBc].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Sloth)
   PL: Mnożniki odporności na typy inne niż Lenistwo -0,1
728. [Słowo kluczowe [MDcFbBd] — nazwa] 속성 내성 강화 (탐식 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBd].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBd]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Glut.)
   PL: Większa odporność (bez: Obżarstwo)
729. [Słowo kluczowe [MDcFbBd] — opis] 탐식 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBd].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Gluttony)
   PL: Mnożniki odporności na typy inne niż Obżarstwo -0,1
730. [Słowo kluczowe [MDcFbBe] — nazwa] 속성 내성 강화 (우울 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBe].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBe]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Gloom)
   PL: Większa odporność (bez: Przygnębienie)
731. [Słowo kluczowe [MDcFbBe] — opis] 우울 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBe].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Gloom)
   PL: Mnożniki odporności na typy inne niż Przygnębienie -0,1
732. [Słowo kluczowe [MDcFbBf] — nazwa] 속성 내성 강화 (오만 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBf].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBf]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Pride)
   PL: Większa odporność (bez: Pycha)
733. [Słowo kluczowe [MDcFbBf] — opis] 오만 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBf].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Pride)
   PL: Mnożniki odporności na typy inne niż Pycha -0,1
734. [Słowo kluczowe [MDcFbBg] — nazwa] 속성 내성 강화 (질투 제외)
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBg].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBg]`
   limit: do 40 znaków
   EN: Affinity Res Up (Exc. Envy)
   PL: Większa odporność (bez: Zazdrość)
735. [Słowo kluczowe [MDcFbBg] — opis] 질투 속성을 제외한 속성의 내성 -0.1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBg].desc
   limit: do 120 znaków
   EN: Resistance against all Affinities -0.1 (Except Envy)
   PL: Mnożniki odporności na typy inne niż Zazdrość -0,1
736. [Słowo kluczowe [MDcFbBh] — nazwa] 체력 증진
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBh].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBh]`
   limit: do 40 znaków
   EN: Max HP +
   PL: Krzepa
737. [Słowo kluczowe [MDcFbBh] — opis] 최대 체력 15% 증가
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBh].desc
   limit: do 120 znaków
   EN: Max HP +15%
   PL: Maks. HP +15%
738. [Słowo kluczowe [MDcFcBa] — nazwa] 슬롯 가중치 증가
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBa].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBa]`
   limit: do 40 znaków
   EN: Slot Weight +
   PL: Większa Waga Slotu
739. [Słowo kluczowe [MDcFcBa] — opis] 슬롯 가중치 1 증가
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBa].desc
   limit: do 120 znaków
   EN: Slot Weight +1
   PL: Waga slotu +1
740. [Słowo kluczowe [MDcFcBb] — nazwa] 피해량 흡수
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBb].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBb]`
   limit: do 40 znaków
   EN: Siphon Damage
   PL: Wchłanianie Obrażeń
741. [Słowo kluczowe [MDcFcBb] — opis] 적중 시 가한 피해량의 5%만큼 체력 회복
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBb].desc
   limit: do 120 znaków
   EN: On Hit, heal 5% of damage dealt as HP
   PL: Po trafieniu odzyskuje HP równe 5% zadanych obrażeń
742. [Słowo kluczowe [MDcFcBc] — nazwa] 속도 증가
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBc].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBc]`
   limit: do 40 znaków
   EN: Boost Speed
   PL: Większa Szybkość
743. [Słowo kluczowe [MDcFcBc] — opis] 속도 최댓값 1 증가
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBc].desc
   limit: do 120 znaków
   EN: Max Speed +1
   PL: Maksymalna szybkość +1
744. [Słowo kluczowe [MDcFcBd] — nazwa] 정신 공격
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBd].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBd]`
   limit: do 40 znaków
   EN: Sanity Attack
   PL: Atak na Umysł
745. [Słowo kluczowe [MDcFcBd] — opis] 적중 시, 정신력 고정 피해 2 입힘
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBd].desc
   limit: do 120 znaków
   EN: On Hit, deal 2 fixed SP damage
   PL: Po trafieniu zadaje 2 pkt stałych obrażeń Poczytalności
746. [Słowo kluczowe [MDcFcBe] — nazwa] 예리함
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBe].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBe]`
   limit: do 40 znaków
   EN: Keenness
   PL: Przenikliwe Ostrze
747. [Słowo kluczowe [MDcFcBe] — opis] 이전 턴 동안 한 번이라도 피해를 입혔다면 턴 시작 시 피해량 증가 1 얻음
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBe].desc
   limit: do 120 znaków
   EN: Turn Start: gain 1 Damage Up if this unit dealt damage at least once last turn
   PL: Po zadaniu obrażeń w poprzedniej turze na początku tury zyskuje Wzrost Obrażeń 1
748. [Słowo kluczowe [MDcFcBf] — nazwa] 재정비
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBf].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBf]`
   limit: do 40 znaków
   EN: Regroup
   PL: Przegrupowanie
749. [Słowo kluczowe [MDcFcBf] — opis] 이전 턴 동안 체력 피해를 받지 않았다면 턴 시작 시 공격 레벨 증가 3 얻음
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBf].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 3 Offense Level Up if this unit did not take HP damage last turn
   PL: Bez obrażeń HP w poprzedniej turze na początku tury zyskuje Wzrost Poziomu Ataku 3
750. [Słowo kluczowe [MDcFcBg] — nazwa] 일방 공격 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBg].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBg]`
   limit: do 40 znaków
   EN: Unopposed Attack Boost
   PL: Wzmocnienie Ataku Jednostronnego
751. [Słowo kluczowe [MDcFcBg] — opis] 일방 공격 시 최종 위력 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBg].desc
   limit: do 120 znaków
   EN: Final Power +1 to Unopposed Attacks
   PL: Przy ataku jednostronnym moc końcowa +1
752. [Słowo kluczowe [MDcFcBh] — nazwa] 합 공격 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBh].name
   kontekst: identyfikator tagu w tekstach: `[MDcFcBh]`
   limit: do 40 znaków
   EN: Clash Attack Boost
   PL: Wzmocnienie Ataku w Starciu
753. [Słowo kluczowe [MDcFcBh] — opis] 합 진행 시 최종 위력 +1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFcBh].desc
   limit: do 120 znaków
   EN: Final Power +1 in a Clash
   PL: W starciu moc końcowa +1
754. [Słowo kluczowe [MDHcFaBa] — nazwa] 방어 레벨 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBa].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFaBa]`
   limit: do 40 znaków
   EN: Defense Level Up
   PL: Wzmocnienie Poziomu Obrony
755. [Słowo kluczowe [MDHcFaBa] — opis] 방어 레벨 +4
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBa].desc
   limit: do 120 znaków
   EN: Defense Level +4
   PL: Poziom obrony +4
756. [Słowo kluczowe [MDHcFaBb] — nazwa] 수비 위력 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBb].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFaBb]`
   limit: do 40 znaków
   EN: Defense Power Up
   PL: Wzmocnienie Mocy Obrony
757. [Słowo kluczowe [MDHcFaBb] — opis] 수비 스킬 기본 위력 +2
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBb].desc
   limit: do 120 znaków
   EN: Defense Skill Base Power +2
   PL: Moc bazowa umiejętności obronnych +2
758. [Słowo kluczowe [MDHcFaBc] — nazwa] 최대 체력 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBc].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFaBc]`
   limit: do 40 znaków
   EN: Max HP Up
   PL: Wzmocnienie maks. HP
759. [Słowo kluczowe [MDHcFaBc] — opis] 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBc].desc
   limit: do 120 znaków
   EN: Max HP +10%
   PL: Maks. HP +10%
760. [Słowo kluczowe [MDHcFaBd] — nazwa] 받는 피해량 경감
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBd].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFaBd]`
   limit: do 40 znaków
   EN: Damage Taken Down
   PL: Złagodzenie Obrażeń
761. [Słowo kluczowe [MDHcFaBd] — opis] 받는 피해량 -10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFaBd].desc
   limit: do 120 znaków
   EN: Damage Taken -10%
   PL: Otrzymywane obrażenia -10%
762. [Słowo kluczowe [MDHcFbBa] — nazwa] 공격 레벨 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBa].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFbBa]`
   limit: do 40 znaków
   EN: Offense Level Up
   PL: Wzmocnienie Poziomu Ataku
763. [Słowo kluczowe [MDHcFbBa] — opis] 공격 레벨 +3, 최대 체력 +5%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBa].desc
   limit: do 120 znaków
   EN: Offense Level +3, Max HP +5%
   PL: Poziom ataku +3, Maks. HP +5%
764. [Słowo kluczowe [MDHcFbBb] — nazwa] 최종 위력 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBb].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFbBb]`
   limit: do 40 znaków
   EN: Final Power Up
   PL: Wzmocnienie Mocy Końcowej
765. [Słowo kluczowe [MDHcFbBb] — opis] 최종 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBb].desc
   limit: do 120 znaków
   EN: Final Power +1, Max HP +5%
   PL: Moc końcowa +1, Maks. HP +5%
766. [Słowo kluczowe [MDHcFbBc] — nazwa] 기본 위력 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBc].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFbBc]`
   limit: do 40 znaków
   EN: Base Power Up
   PL: Wzmocnienie Mocy Bazowej
767. [Słowo kluczowe [MDHcFbBc] — opis] 기본 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBc].desc
   limit: do 120 znaków
   EN: Base Power +1, Max HP +5%
   PL: Moc bazowa +1, Maks. HP +5%
768. [Słowo kluczowe [MDHcFbBd] — nazwa] 가하는 피해량 강화
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBd].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFbBd]`
   limit: do 40 znaków
   EN: Damage Dealt Up
   PL: Wzmocnienie Zadawanych Obrażeń
769. [Słowo kluczowe [MDHcFbBd] — opis] 가하는 피해량 +15%, 최대 체력 +5%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFbBd].desc
   limit: do 120 znaków
   EN: Deal +15% damage, Max HP +5%
   PL: Zadawane obrażenia +15%, Maks. HP +5%
770. [Słowo kluczowe [MDHcFcBa] — nazwa] 최종 위력 증폭 I
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBa].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBa]`
   limit: do 40 znaków
   EN: Final Power Up I
   PL: Spotęgowana Moc Końcowa I
771. [Słowo kluczowe [MDHcFcBa] — opis] 최종 위력 +1, 최대 체력 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBa].desc
   limit: do 120 znaków
   EN: Final Power +1, Max HP +15%
   PL: Moc końcowa +1, Maks. HP +15%
772. [Słowo kluczowe [MDHcFcBb] — nazwa] 최종 위력 증폭 II
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBb].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBb]`
   limit: do 40 znaków
   EN: Final Power Up II
   PL: Spotęgowana Moc Końcowa II
773. [Słowo kluczowe [MDHcFcBb] — opis] 최종 위력 +2, 방어 레벨 -4, 최대 체력 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBb].desc
   limit: do 120 znaków
   EN: Final Power +2, Defense Level -4, Max HP +15%
   PL: Moc końcowa +2, Poziom obrony -4, Maks. HP +15%
774. [Słowo kluczowe [MDHcFcBc] — nazwa] 기본 위력 증폭 I
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBc].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBc]`
   limit: do 40 znaków
   EN: Base Power Up I
   PL: Spotęgowana Moc Bazowa I
775. [Słowo kluczowe [MDHcFcBc] — opis] 기본 위력 +1, 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBc].desc
   limit: do 120 znaków
   EN: Base Power +1, Max HP +10%
   PL: Moc bazowa +1, Maks. HP +10%
776. [Słowo kluczowe [MDHcFcBd] — nazwa] 기본 위력 증폭 II
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBd].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBd]`
   limit: do 40 znaków
   EN: Base Power Up II
   PL: Spotęgowana Moc Bazowa II
777. [Słowo kluczowe [MDHcFcBd] — opis] 기본 위력 +2, 방어 레벨 -4, 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBd].desc
   limit: do 120 znaków
   EN: Base Power +2, Defense Level -4, Max HP +10%
   PL: Moc bazowa +2, Poziom obrony -4, Maks. HP +10%
778. [Słowo kluczowe [MDHcFcBe] — nazwa] 코인 위력 증폭
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBe].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBe]`
   limit: do 40 znaków
   EN: Coin Power Up I
   PL: Spotęgowana Moc Monety
779. [Słowo kluczowe [MDHcFcBe] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBe].desc
   limit: do 120 znaków
   EN: Plus Coin Power +1, Minus Coin Power -1
   PL: Moc monety dodatniej +1, Moc monety ujemnej -1
780. [Słowo kluczowe [MDHcFcBf] — nazwa] 과부하 I
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBf].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFcBf]`
   limit: do 40 znaków
   EN: Overload I
   PL: Przeciążenie I
781. [Słowo kluczowe [MDHcFcBf] — opis] 공격 레벨 +7, 방어 레벨 -7
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFcBf].desc
   limit: do 120 znaków
   EN: Offense Level +7, Defense Level -7
   PL: Poziom ataku +7, Poziom obrony -7
782. [Słowo kluczowe [MDHcFdBa] — nazwa] 최종 위력 증폭 III
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBa].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBa]`
   limit: do 40 znaków
   EN: Final Power Up III
   PL: Spotęgowana Moc Końcowa III
783. [Słowo kluczowe [MDHcFdBa] — opis] 최종 위력 +2, 방어 레벨 +6, 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBa].desc
   limit: do 120 znaków
   EN: Final Power +2, Defense Level +6, Max HP +10%
   PL: Moc końcowa +2, Poziom obrony +6, Maks. HP +10%
784. [Słowo kluczowe [MDHcFdBb] — nazwa] 최종 위력 증폭 IV
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBb].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBb]`
   limit: do 40 znaków
   EN: Final Power Up IV
   PL: Spotęgowana Moc Końcowa IV
785. [Słowo kluczowe [MDHcFdBb] — opis] 최종 위력 +3, 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBb].desc
   limit: do 120 znaków
   EN: Final Power +3, Max HP +10%
   PL: Moc końcowa +3, Maks. HP +10%
786. [Słowo kluczowe [MDHcFdBc] — nazwa] 코인 위력 증폭 II
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBc].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBc]`
   limit: do 40 znaków
   EN: Coin Power Up II
   PL: Spotęgowana Moc Monety II
787. [Słowo kluczowe [MDHcFdBc] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1, 최대 체력 +15%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBc].desc
   limit: do 120 znaków
   EN: Plus Coin Power +1, Minus Coin Power -1, Max HP +15%
   PL: Moc monety dodatniej +1, Moc monety ujemnej -1, Maks. HP +15%
788. [Słowo kluczowe [MDHcFdBd] — nazwa] 기본 위력 증폭 III
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBd].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBd]`
   limit: do 40 znaków
   EN: Base Power Up III
   PL: Spotęgowana Moc Bazowa III
789. [Słowo kluczowe [MDHcFdBd] — opis] 기본 위력 +2, 방어 레벨 +3, 최대 체력 +10%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBd].desc
   limit: do 120 znaków
   EN: Base Power +2, Defense Level +3, Max HP +10%
   PL: Moc bazowa +2, Poziom obrony +3, Maks. HP +10%
790. [Słowo kluczowe [MDHcFdBe] — nazwa] 과부하 II
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBe].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBe]`
   limit: do 40 znaków
   EN: Overload II
   PL: Przeciążenie II
791. [Słowo kluczowe [MDHcFdBe] — opis] 공격 레벨 +10, 방어 레벨 -7
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBe].desc
   limit: do 120 znaków
   EN: Offense Level +10, Defense Level -7
   PL: Poziom ataku +10, Poziom obrony -7
792. [Słowo kluczowe [MDHcFdBf] — nazwa] 강인함
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBf].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBf]`
   limit: do 40 znaków
   EN: Resilient
   PL: Hart
793. [Słowo kluczowe [MDHcFdBf] — opis] 최대 체력 +25%, 방어 레벨 +5
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBf].desc
   limit: do 120 znaków
   EN: Max HP +25%, Defense Level +5
   PL: Maks. HP +25%, Poziom obrony +5
794. [Słowo kluczowe [MDHcFdBg] — nazwa] 완강함
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBg].name
   kontekst: identyfikator tagu w tekstach: `[MDHcFdBg]`
   limit: do 40 znaków
   EN: Headstrong
   PL: Nieustępliwość
795. [Słowo kluczowe [MDHcFdBg] — opis] 가하는 피해량 +50%, 받는 피해량 -50%
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDHcFdBg].desc
   limit: do 120 znaków
   EN: Deal +50% damage and take -50% damage
   PL: Zadawane obrażenia +50%, Otrzymywane obrażenia -50%

## Słowa kluczowe bitwy — BattleKeywords_Mirror4
- plik gry: `BattleKeywords_Mirror4.json` (opisy wyświetlane w dymkach pomocy podczas walki)

796. [Słowo kluczowe [MDEMaa] — nazwa] 방어 레벨 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMaa].name
   kontekst: identyfikator tagu w tekstach: `[MDEMaa]`
   (powtórzenie elementu 754 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
797. [Słowo kluczowe [MDEMaa] — opis] 방어 레벨 +2
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMaa].desc
   limit: do 120 znaków
   EN: Defense Level +2
   PL: Poziom obrony +2
798. [Słowo kluczowe [MDEMab] — nazwa] 수비 스킬 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMab].name
   kontekst: identyfikator tagu w tekstach: `[MDEMab]`
   limit: do 40 znaków
   EN: Defense Skill Up
   PL: Wzmocnienie Umiejętności Obronnych
799. [Słowo kluczowe [MDEMab] — opis] 수비 스킬 최종 위력 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMab].desc
   limit: do 120 znaków
   EN: Defense Skill Final Power +1
   PL: Moc końcowa umiejętności obronnych +1
800. [Słowo kluczowe [MDEMac] — nazwa] 공격 레벨 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMac].name
   kontekst: identyfikator tagu w tekstach: `[MDEMac]`
   (powtórzenie elementu 762 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Słowo kluczowe [MDEMac] — opis] 공격 레벨 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMac].desc
   limit: do 120 znaków
   EN: Offense Level +1
   PL: Poziom ataku +1
802. [Słowo kluczowe [MDEMad] — nazwa] 최대 체력 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMad].name
   kontekst: identyfikator tagu w tekstach: `[MDEMad]`
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Słowo kluczowe [MDEMad] — opis] 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMad].desc
   limit: do 120 znaków
   EN: Max HP +5%
   PL: Maks. HP +5%
804. [Słowo kluczowe [MDEMae] — nazwa] 받는 피해량 감소 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMae].name
   kontekst: identyfikator tagu w tekstach: `[MDEMae]`
   limit: do 40 znaków
   EN: Take Less Damage
   PL: Silniejsza Redukcja Obrażeń
805. [Słowo kluczowe [MDEMae] — opis] 받는 피해량 -5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMae].desc
   limit: do 120 znaków
   EN: Damage Taken -5%
   PL: Otrzymywane obrażenia -5%
806. [Słowo kluczowe [MDEMca] — nazwa] 육체 비대
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMca].name
   kontekst: identyfikator tagu w tekstach: `[MDEMca]`
   limit: do 40 znaków
   EN: Body Corpulence
   PL: Przerost Ciała
807. [Słowo kluczowe [MDEMca] — opis] 공격 레벨 +2, 방어 레벨 +2, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMca].desc
   limit: do 120 znaków
   EN: Offense Level +2, Defense Level +2, Max HP +5%
   PL: Poziom ataku +2, Poziom obrony +2, Maks. HP +5%
808. [Słowo kluczowe [MDEMcb] — nazwa] 육체 강대
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcb].name
   kontekst: identyfikator tagu w tekstach: `[MDEMcb]`
   limit: do 40 znaków
   EN: Body Reinforcement
   PL: Potęga Ciała
809. [Słowo kluczowe [MDEMcb] — opis] 공격 레벨 +2, 방어 레벨 +4
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcb].desc
   limit: do 120 znaków
   EN: Offense Level +2, Defense Level +4
   PL: Poziom ataku +2, Poziom obrony +4
810. [Słowo kluczowe [MDEMcc] — nazwa] 최대 체력 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcc].name
   kontekst: identyfikator tagu w tekstach: `[MDEMcc]`
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Słowo kluczowe [MDEMcc] — opis] 최대 체력 +20%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcc].desc
   limit: do 120 znaków
   EN: Max HP +20%
   PL: Maks. HP +20%
812. [Słowo kluczowe [MDEMcd] — nazwa] 최종 공격 증강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcd].name
   kontekst: identyfikator tagu w tekstach: `[MDEMcd]`
   limit: do 40 znaków
   EN: Final Attack Boost
   PL: Zwiększony Atak Końcowy
813. [Słowo kluczowe [MDEMcd] — opis] 최종 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcd].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Słowo kluczowe [MDEMce] — nazwa] 기본 공격 증강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMce].name
   kontekst: identyfikator tagu w tekstach: `[MDEMce]`
   limit: do 40 znaków
   EN: Base Attack Boost
   PL: Zwiększony Atak Bazowy
815. [Słowo kluczowe [MDEMce] — opis] 기본 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMce].desc
   (powtórzenie elementu 767 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Słowo kluczowe [MDEMcf] — nazwa] 합 공격 증강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcf].name
   kontekst: identyfikator tagu w tekstach: `[MDEMcf]`
   limit: do 40 znaków
   EN: Clash Attack Boost
   PL: Zwiększony Atak w Starciu
817. [Słowo kluczowe [MDEMcf] — opis] 합 위력 +2, 방어 레벨 -3
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcf].desc
   limit: do 120 znaków
   EN: Clash Power +2, Defense Level -3
   PL: Siła starcia +2, Poziom obrony -3
818. [Słowo kluczowe [MDEMcg] — nazwa] 최종 위력 강화
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcg].name
   kontekst: identyfikator tagu w tekstach: `[MDEMcg]`
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Słowo kluczowe [MDEMcg] — opis] 최종 위력 +1, 수비 스킬 최종 위력 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMcg].desc
   limit: do 120 znaków
   EN: Final Power +1, Defense Skill Final Power+1
   PL: Moc końcowa +1, Moc końcowa umiejętności obronnych +1
820. [Słowo kluczowe [MDEMda] — nazwa] 육체 신장
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMda].name
   kontekst: identyfikator tagu w tekstach: `[MDEMda]`
   limit: do 40 znaków
   EN: Body Growth
   PL: Wydłużenie Ciała
821. [Słowo kluczowe [MDEMda] — opis] 공격 레벨 +3, 방어 레벨 +2, 최대 체력 +10%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMda].desc
   limit: do 120 znaków
   EN: Offense Level +3, Defense Level +2, Max HP +10%
   PL: Poziom ataku +3, Poziom obrony +2, Maks. HP +10%
822. [Słowo kluczowe [MDEMdb] — nazwa] 육체 보강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdb].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdb]`
   limit: do 40 znaków
   EN: Body Fortification
   PL: Dozbrojenie Ciała
823. [Słowo kluczowe [MDEMdb] — opis] 공격 레벨 +5, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdb].desc
   limit: do 120 znaków
   EN: Offense Level +5, Max HP +7.5%
   PL: Poziom ataku +5, Maks. HP +7,5%
824. [Słowo kluczowe [MDEMdc] — nazwa] 기본 전투 장비
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdc].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdc]`
   limit: do 40 znaków
   EN: Base Combat Gear
   PL: Bazowy Rynsztunek Bojowy
825. [Słowo kluczowe [MDEMdc] — opis] 기본 위력 +1, 방어 레벨 +3, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdc].desc
   limit: do 120 znaków
   EN: Base Power +1, Defense Level +3, Max HP +5%
   PL: Moc bazowa +1, Poziom obrony +3, Maks. HP +5%
826. [Słowo kluczowe [MDEMdd] — nazwa] 최종 전투 장비
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdd].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdd]`
   limit: do 40 znaków
   EN: Final Combat Gear
   PL: Końcowy Rynsztunek Bojowy
827. [Słowo kluczowe [MDEMdd] — opis] 최종 위력 +1, 방어 레벨 -2, 최대 체력 +17.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdd].desc
   limit: do 120 znaków
   EN: Final Power +1, Defense Level -2, Max HP +17.5%
   PL: Moc końcowa +1, Poziom obrony -2, Maks. HP +17,5%
828. [Słowo kluczowe [MDEMde] — nazwa] 방어 장비
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMde].name
   kontekst: identyfikator tagu w tekstach: `[MDEMde]`
   limit: do 40 znaków
   EN: Defense Gear
   PL: Rynsztunek Obronny
829. [Słowo kluczowe [MDEMde] — opis] 방어 레벨+3, 최대 체력 +22.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMde].desc
   limit: do 120 znaków
   EN: Defense Level +3, Max HP +22.5%
   PL: Poziom obrony +3, Maks. HP +22,5%
830. [Słowo kluczowe [MDEMdf] — nazwa] 코인 공격 증강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdf].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdf]`
   limit: do 40 znaków
   EN: Coin Attack Boost
   PL: Zwiększony Atak Monety
831. [Słowo kluczowe [MDEMdf] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1, 방어 레벨 +2
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdf].desc
   limit: do 120 znaków
   EN: Plus Coin Power +1, Minus Coin Power -1, Defense Level +2
   PL: Moc monety dodatniej +1, Moc monety ujemnej -1, Poziom obrony +2
832. [Słowo kluczowe [MDEMdg] — nazwa] 강대무비
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdg].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdg]`
   limit: do 40 znaków
   EN: Peerless Might
   PL: Niezrównana Potęga
833. [Słowo kluczowe [MDEMdg] — opis] 기본 위력 +1, 더하기 코인 위력 +1, 빼기 코인 위력 -1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdg].desc
   limit: do 120 znaków
   EN: Base Power +1, Plus Coin Power +1, Minus Coin Power -1
   PL: Moc bazowa +1, Moc monety dodatniej +1, Moc monety ujemnej -1
834. [Słowo kluczowe [MDEMdh] — nazwa] 되와 말로 주기
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdh].name
   kontekst: identyfikator tagu w tekstach: `[MDEMdh]`
   limit: do 40 znaków
   EN: Eyes and Teeth for an Eye
   PL: Oddane z Nawiązką
835. [Słowo kluczowe [MDEMdh] — opis] 받는 피해량 -25%, 가하는 피해량 +25%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDEMdh].desc
   limit: do 120 znaków
   EN: Damage Taken -25%, Damage Dealt +25%
   PL: Otrzymywane obrażenia -25%, Zadawane obrażenia +25%
836. [Słowo kluczowe [MDHMaa] — nazwa] 육체 증폭 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMaa].name
   kontekst: identyfikator tagu w tekstach: `[MDHMaa]`
   limit: do 40 znaków
   EN: Amplify Body I
   PL: Spotęgowanie Ciała I
837. [Słowo kluczowe [MDHMaa] — opis] 공격 레벨 +1, 방어 레벨 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMaa].desc
   limit: do 120 znaków
   EN: Offense Level +1, Defense Level +1
   PL: Poziom ataku +1, Poziom obrony +1
838. [Słowo kluczowe [MDHMab] — nazwa] 단단함
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMab].name
   kontekst: identyfikator tagu w tekstach: `[MDHMab]`
   limit: do 40 znaków
   EN: Durable
   PL: Twardość
839. [Słowo kluczowe [MDHMab] — opis] 방어 레벨 +2, 수비 스킬 최종 위력 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMab].desc
   limit: do 120 znaków
   EN: Defense Level +2, Defense Skill Final Power +1
   PL: Poziom obrony +2, Moc końcowa umiejętności obronnych +1
840. [Słowo kluczowe [MDHMac] — nazwa] 육체 확대 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMac].name
   kontekst: identyfikator tagu w tekstach: `[MDHMac]`
   limit: do 40 znaków
   EN: Expand Body I
   PL: Rozrost Ciała I
841. [Słowo kluczowe [MDHMac] — opis] 방어 레벨 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMac].desc
   limit: do 120 znaków
   EN: Defense Level +1, Max HP +5%
   PL: Poziom obrony +1, Maks. HP +5%
842. [Słowo kluczowe [MDHMad] — nazwa] 최대 체력 증강 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMad].name
   kontekst: identyfikator tagu w tekstach: `[MDHMad]`
   limit: do 40 znaków
   EN: Max HP Boost I
   PL: Zwiększone maks. HP I
843. [Słowo kluczowe [MDHMad] — opis] 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMad].desc
   limit: do 120 znaków
   EN: Max HP +7.5%
   PL: Maks. HP +7,5%
844. [Słowo kluczowe [MDHMae] — nazwa] 받는 피해량 경감
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMae].name
   kontekst: identyfikator tagu w tekstach: `[MDHMae]`
   (powtórzenie elementu 760 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Słowo kluczowe [MDHMae] — opis] 받는 피해량 -7.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMae].desc
   limit: do 120 znaków
   EN: Damage Taken -7.5%
   PL: Otrzymywane obrażenia -7,5%
846. [Słowo kluczowe [MDHMba] — nazwa] 육체 증폭 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMba].name
   kontekst: identyfikator tagu w tekstach: `[MDHMba]`
   limit: do 40 znaków
   EN: Amplify Body II
   PL: Spotęgowanie Ciała II
847. [Słowo kluczowe [MDHMba] — opis] 공격 레벨 +2, 방어 레벨 +2, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMba].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Słowo kluczowe [MDHMbb] — nazwa] 육체 확대 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbb].name
   kontekst: identyfikator tagu w tekstach: `[MDHMbb]`
   limit: do 40 znaków
   EN: Expand Body II
   PL: Rozrost Ciała II
849. [Słowo kluczowe [MDHMbb] — opis] 공격 레벨 +2, 최대 체력 +10%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbb].desc
   limit: do 120 znaków
   EN: Offense Level +2, Max HP +10%
   PL: Poziom ataku +2, Maks. HP +10%
850. [Słowo kluczowe [MDHMbc] — nazwa] 최종 위력 증강 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbc].name
   kontekst: identyfikator tagu w tekstach: `[MDHMbc]`
   limit: do 40 znaków
   EN: Final Power Boost I
   PL: Zwiększona Moc Końcowa I
851. [Słowo kluczowe [MDHMbc] — opis] 최종 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbc].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Słowo kluczowe [MDHMbd] — nazwa] 기본 위력 증강 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbd].name
   kontekst: identyfikator tagu w tekstach: `[MDHMbd]`
   limit: do 40 znaków
   EN: Base Power Boost I
   PL: Zwiększona Moc Bazowa I
853. [Słowo kluczowe [MDHMbd] — opis] 기본 위력 +1, 방어 레벨 +1
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbd].desc
   limit: do 120 znaków
   EN: Base Power +1, Defense Level +1
   PL: Moc bazowa +1, Poziom obrony +1
854. [Słowo kluczowe [MDHMbe] — nazwa] 강인함 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbe].name
   kontekst: identyfikator tagu w tekstach: `[MDHMbe]`
   limit: do 40 znaków
   EN: Resilient I
   PL: Hart I
855. [Słowo kluczowe [MDHMbe] — opis] 방어 레벨 +4, 최대 체력 +10%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbe].desc
   limit: do 120 znaków
   EN: Defense Level +4, Max HP +10%
   PL: Poziom obrony +4, Maks. HP +10%
856. [Słowo kluczowe [MDHMbf] — nazwa] 말로 주기Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbf].name
   kontekst: identyfikator tagu w tekstach: `[MDHMbf]`
   limit: do 40 znaków
   EN: Take an Eye I
   PL: Z Nawiązką I
857. [Słowo kluczowe [MDHMbf] — opis] 받는 피해량 -10%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMbf].desc
   limit: do 120 znaków
   EN: Damage Taken -10%, Damage Dealt +10%
   PL: Otrzymywane obrażenia -10%, Zadawane obrażenia +10%
858. [Słowo kluczowe [MDHMca] — nazwa] 육체 증폭 Ⅲ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMca].name
   kontekst: identyfikator tagu w tekstach: `[MDHMca]`
   limit: do 40 znaków
   EN: Amplify Body III
   PL: Spotęgowanie Ciała III
859. [Słowo kluczowe [MDHMca] — opis] 공격 레벨 +4, 방어 레벨 +3, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMca].desc
   limit: do 120 znaków
   EN: Offense Level +4, Defense Level +3, Max HP +7.5%
   PL: Poziom ataku +4, Poziom obrony +3, Maks. HP +7,5%
860. [Słowo kluczowe [MDHMcb] — nazwa] 육체 확대 Ⅲ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcb].name
   kontekst: identyfikator tagu w tekstach: `[MDHMcb]`
   limit: do 40 znaków
   EN: Expand Body III
   PL: Rozrost Ciała III
861. [Słowo kluczowe [MDHMcb] — opis] 공격 레벨 +4, 최대 체력 +15%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcb].desc
   limit: do 120 znaków
   EN: Offense Level +4, Max HP +15%
   PL: Poziom ataku +4, Maks. HP +15%
862. [Słowo kluczowe [MDHMcc] — nazwa] 최종 위력 증강 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcc].name
   kontekst: identyfikator tagu w tekstach: `[MDHMcc]`
   limit: do 40 znaków
   EN: Final Power Boost II
   PL: Zwiększona Moc Końcowa II
863. [Słowo kluczowe [MDHMcc] — opis] 최종 위력 +1, 방어 레벨 +6
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcc].desc
   limit: do 120 znaków
   EN: Final Power +1, Defense Level +6
   PL: Moc końcowa +1, Poziom obrony +6
864. [Słowo kluczowe [MDHMcd] — nazwa] 기본 위력 증강 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcd].name
   kontekst: identyfikator tagu w tekstach: `[MDHMcd]`
   limit: do 40 znaków
   EN: Base Power Boost II
   PL: Zwiększona Moc Bazowa II
865. [Słowo kluczowe [MDHMcd] — opis] 기본 위력 +1, 방어 레벨 +5
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcd].desc
   limit: do 120 znaków
   EN: Base Power +1, Defense Level +5
   PL: Moc bazowa +1, Poziom obrony +5
866. [Słowo kluczowe [MDHMce] — nazwa] 최종 위력 증강 Ⅲ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMce].name
   kontekst: identyfikator tagu w tekstach: `[MDHMce]`
   limit: do 40 znaków
   EN: Final Power Boost III
   PL: Zwiększona Moc Końcowa III
867. [Słowo kluczowe [MDHMce] — opis] 최종 위력 +2, 방어 레벨 -2, 최대 체력 +5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMce].desc
   limit: do 120 znaków
   EN: Final Power +2, Defense Level -2, Max HP +5%
   PL: Moc końcowa +2, Poziom obrony -2, Maks. HP +5%
868. [Słowo kluczowe [MDHMcf] — nazwa] 최대 체력 증강 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcf].name
   kontekst: identyfikator tagu w tekstach: `[MDHMcf]`
   limit: do 40 znaków
   EN: Max HP Boost II
   PL: Zwiększone maks. HP II
869. [Słowo kluczowe [MDHMcf] — opis] 최대 체력 +30%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcf].desc
   limit: do 120 znaków
   EN: Max HP +30%
   PL: Maks. HP +30%
870. [Słowo kluczowe [MDHMcg] — nazwa] 합 공격 증강 Ⅰ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcg].name
   kontekst: identyfikator tagu w tekstach: `[MDHMcg]`
   limit: do 40 znaków
   EN: Clash Attack Boost I
   PL: Zwiększony Atak w Starciu I
871. [Słowo kluczowe [MDHMcg] — opis] 합 위력 +2, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMcg].desc
   limit: do 120 znaków
   EN: Clash Power +2, Max HP +7.5%
   PL: Siła starcia +2, Maks. HP +7,5%
872. [Słowo kluczowe [MDHMda] — nazwa] 육체 증폭  Ⅳ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMda].name
   kontekst: identyfikator tagu w tekstach: `[MDHMda]`
   limit: do 40 znaków
   EN: Amplify Body IV
   PL: Spotęgowanie Ciała IV
873. [Słowo kluczowe [MDHMda] — opis] 공격 레벨 +6, 방어 레벨 +6, 최대 체력 +15%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMda].desc
   limit: do 120 znaków
   EN: Offense Level +6, Defense Level +6, Max HP +15%
   PL: Poziom ataku +6, Poziom obrony +6, Maks. HP +15%
874. [Słowo kluczowe [MDHMdb] — nazwa] 육체 확대  Ⅳ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdb].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdb]`
   limit: do 40 znaków
   EN: Expand Body IV
   PL: Rozrost Ciała IV
875. [Słowo kluczowe [MDHMdb] — opis] 공격 레벨 +4, 방어 레벨 +3, 최대 체력 +30%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdb].desc
   limit: do 120 znaków
   EN: Offense Level +4, Defense Level +3, Max HP +30%
   PL: Poziom ataku +4, Poziom obrony +3, Maks. HP +30%
876. [Słowo kluczowe [MDHMdc] — nazwa] 최종 위력 증강 Ⅳ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdc].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdc]`
   limit: do 40 znaków
   EN: Final Power Boost IV
   PL: Zwiększona Moc Końcowa IV
877. [Słowo kluczowe [MDHMdc] — opis] 최종 위력 +2, 최대 체력 +25%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdc].desc
   limit: do 120 znaków
   EN: Final Power +2, Max HP +25%
   PL: Moc końcowa +2, Maks. HP +25%
878. [Słowo kluczowe [MDHMdd] — nazwa] 기본 위력 증강 Ⅲ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdd].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdd]`
   limit: do 40 znaków
   EN: Base Power Boost III
   PL: Zwiększona Moc Bazowa III
879. [Słowo kluczowe [MDHMdd] — opis] 기본 위력 +1, 최종 위력 +1, 최대 체력 +20%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdd].desc
   limit: do 120 znaków
   EN: Base Power +1, Final Power +1, Max HP +20%
   PL: Moc bazowa +1, Moc końcowa +1, Maks. HP +20%
880. [Słowo kluczowe [MDHMde] — nazwa] 강인함 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMde].name
   kontekst: identyfikator tagu w tekstach: `[MDHMde]`
   limit: do 40 znaków
   EN: Resilient II
   PL: Hart II
881. [Słowo kluczowe [MDHMde] — opis] 방어 레벨+9, 최대 체력 +30%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMde].desc
   limit: do 120 znaków
   EN: Defense Level +9, Max HP +30%
   PL: Poziom obrony +9, Maks. HP +30%
882. [Słowo kluczowe [MDHMdf] — nazwa] 코인 위력 증강
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdf].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdf]`
   limit: do 40 znaków
   EN: Coin Power Boost
   PL: Zwiększona Moc Monety
883. [Słowo kluczowe [MDHMdf] — opis] 더하기 코인 위력 +2, 빼기 코인 위력 -2
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdf].desc
   limit: do 120 znaków
   EN: Plus Coin Power +2, Minus Coin Power -2
   PL: Moc monety dodatniej +2, Moc monety ujemnej -2
884. [Słowo kluczowe [MDHMdg] — nazwa] 합 공격 증강 Ⅱ
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdg].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdg]`
   limit: do 40 znaków
   EN: Clash Attack Boost II
   PL: Zwiększony Atak w Starciu II
885. [Słowo kluczowe [MDHMdg] — opis] 합 위력 +2, 최대 체력 +30%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdg].desc
   limit: do 120 znaków
   EN: Clash Power +2, Max HP +30%
   PL: Siła starcia +2, Maks. HP +30%
886. [Słowo kluczowe [MDHMdh] — nazwa] 완강함
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdh].name
   kontekst: identyfikator tagu w tekstach: `[MDHMdh]`
   (powtórzenie elementu 794 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Słowo kluczowe [MDHMdh] — opis] 받는 피해량 -50%, 가하는 피해량 +50%
   źródło: BattleKeywords_Mirror4.json :: dataList[id=MDHMdh].desc
   limit: do 120 znaków
   EN: Damage Taken -50%, Damage Dealt +50%
   PL: Otrzymywane obrażenia -50%, Zadawane obrażenia +50%
888. [Słowo kluczowe [AccumulatedPastMirror] — nazwa] 축적된 과거
   źródło: BattleKeywords_Mirror4.json :: dataList[id=AccumulatedPastMirror].name
   kontekst: identyfikator tagu w tekstach: `[AccumulatedPastMirror]`
   limit: do 40 znaków
   EN: Accumulated Past
   PL: Nagromadzona Przeszłość
889. [Słowo kluczowe [AccumulatedPastMirror] — opis] 턴 종료 시, 11씩 증가함.\n몸통 부위 파괴 시, 전부 소모됨.
   źródło: BattleKeywords_Mirror4.json :: dataList[id=AccumulatedPastMirror].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 11 at the end of the Turn.\nSpent completely when the Body Part is broken.
   PL: Na koniec tury rośnie o 11.\nPo zniszczeniu części Tułów zostaje w całości zużyte.

## Słowa kluczowe bitwy — BattleKeywords_Mirror5
- plik gry: `BattleKeywords_Mirror5.json` (opisy wyświetlane w dymkach pomocy podczas walki)

890. [Słowo kluczowe [MD511] — nazwa] 공격 레벨 강화 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD511].name
   kontekst: identyfikator tagu w tekstach: `[MD511]`
   limit: do 40 znaków
   EN: Offense Level Up I
   PL: Wzmocnienie Poziomu Ataku I
891. [Słowo kluczowe [MD511] — opis] 공격 레벨 +1
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD511].desc
   (powtórzenie elementu 801 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Słowo kluczowe [MD512] — nazwa] 방어 레벨 강화
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD512].name
   kontekst: identyfikator tagu w tekstach: `[MD512]`
   (powtórzenie elementu 754 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
893. [Słowo kluczowe [MD512] — opis] 방어 레벨 +2
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD512].desc
   (powtórzenie elementu 797 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
894. [Słowo kluczowe [MD513] — nazwa] 강인함 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD513].name
   kontekst: identyfikator tagu w tekstach: `[MD513]`
   limit: do 40 znaków
   EN: Resilient I
   PL: Hart I
895. [Słowo kluczowe [MD513] — opis] 방어 레벨 +1, 최대 체력 +2.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD513].desc
   limit: do 120 znaków
   EN: Defense Level +1, Max HP +2.5%
   PL: Poziom obrony +1, Maks. HP +2,5%
896. [Słowo kluczowe [MD514] — nazwa] 성장 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD514].name
   kontekst: identyfikator tagu w tekstach: `[MD514]`
   limit: do 40 znaków
   EN: Growth I
   PL: Wzrost I
897. [Słowo kluczowe [MD514] — opis] 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD514].desc
   (powtórzenie elementu 803 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Słowo kluczowe [MD515] — nazwa] 수비 스킬 강화
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD515].name
   kontekst: identyfikator tagu w tekstach: `[MD515]`
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
899. [Słowo kluczowe [MD515] — opis] 수비 스킬 최종 위력 +1
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD515].desc
   (powtórzenie elementu 799 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Słowo kluczowe [MD516] — nazwa] 받는 피해량 감소 강화
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD516].name
   kontekst: identyfikator tagu w tekstach: `[MD516]`
   (powtórzenie elementu 804 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
901. [Słowo kluczowe [MD516] — opis] 받는 피해량 -5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD516].desc
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
902. [Słowo kluczowe [MD521] — nazwa] 공격 레벨 강화 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD521].name
   kontekst: identyfikator tagu w tekstach: `[MD521]`
   limit: do 40 znaków
   EN: Offense Level Up II
   PL: Wzmocnienie Poziomu Ataku II
903. [Słowo kluczowe [MD521] — opis] 공격 레벨 +2
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD521].desc
   limit: do 120 znaków
   EN: Offense Level +2
   PL: Poziom ataku +2
904. [Słowo kluczowe [MD522] — nazwa] 육체 강화 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD522].name
   kontekst: identyfikator tagu w tekstach: `[MD522]`
   limit: do 40 znaków
   EN: Body Up I
   PL: Wzmocnienie Ciała I
905. [Słowo kluczowe [MD522] — opis] 공격 레벨 +1, 방어 레벨 +1, 최대 체력 +2.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD522].desc
   limit: do 120 znaków
   EN: Offense Level +1, Defense Level +1, Max HP +2.5%
   PL: Poziom ataku +1, Poziom obrony +1, Maks. HP +2,5%
906. [Słowo kluczowe [MD523] — nazwa] 예리 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD523].name
   kontekst: identyfikator tagu w tekstach: `[MD523]`
   limit: do 40 znaków
   EN: Keen I
   PL: Ostrość I
907. [Słowo kluczowe [MD523] — opis] 공격 레벨 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD523].desc
   limit: do 120 znaków
   EN: Offense Level +1, Max HP +5%
   PL: Poziom ataku +1, Maks. HP +5%
908. [Słowo kluczowe [MD524] — nazwa] 강인함 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD524].name
   kontekst: identyfikator tagu w tekstach: `[MD524]`
   limit: do 40 znaków
   EN: Resilient II
   PL: Hart II
909. [Słowo kluczowe [MD524] — opis] 방어 레벨 +1, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD524].desc
   limit: do 120 znaków
   EN: Defense Level +1, Max HP +7.5%
   PL: Poziom obrony +1, Maks. HP +7,5%
910. [Słowo kluczowe [MD525] — nazwa] 강인함 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD525].name
   kontekst: identyfikator tagu w tekstach: `[MD525]`
   limit: do 40 znaków
   EN: Resilient III
   PL: Hart III
911. [Słowo kluczowe [MD525] — opis] 방어 레벨 +2, 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD525].desc
   limit: do 120 znaków
   EN: Defense Level +2, Max HP +5%
   PL: Poziom obrony +2, Maks. HP +5%
912. [Słowo kluczowe [MD526] — nazwa] 성장 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD526].name
   kontekst: identyfikator tagu w tekstach: `[MD526]`
   limit: do 40 znaków
   EN: Growth II
   PL: Wzrost II
913. [Słowo kluczowe [MD526] — opis] 최대 체력 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD526].desc
   (powtórzenie elementu 759 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Słowo kluczowe [MD527] — nazwa] 완강함 I
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD527].name
   kontekst: identyfikator tagu w tekstach: `[MD527]`
   limit: do 40 znaków
   EN: Headstrong I
   PL: Nieustępliwość I
915. [Słowo kluczowe [MD527] — opis] 받는 피해량 -7.5%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD527].desc
   limit: do 120 znaków
   EN: Damage Taken -7.5%, Damage Dealt +7.5%
   PL: Otrzymywane obrażenia -7,5%, Zadawane obrażenia +7,5%
916. [Słowo kluczowe [MD531] — nazwa] 예리 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD531].name
   kontekst: identyfikator tagu w tekstach: `[MD531]`
   limit: do 40 znaków
   EN: Keen II
   PL: Ostrość II
917. [Słowo kluczowe [MD531] — opis] 공격 레벨 +2, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD531].desc
   limit: do 120 znaków
   EN: Offense Level +2, Max HP +7.5%
   PL: Poziom ataku +2, Maks. HP +7,5%
918. [Słowo kluczowe [MD532] — nazwa] 예리 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD532].name
   kontekst: identyfikator tagu w tekstach: `[MD532]`
   limit: do 40 znaków
   EN: Keen III
   PL: Ostrość III
919. [Słowo kluczowe [MD532] — opis] 공격 레벨 +3, 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD532].desc
   (powtórzenie elementu 763 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Słowo kluczowe [MD533] — nazwa] 강인함 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD533].name
   kontekst: identyfikator tagu w tekstach: `[MD533]`
   limit: do 40 znaków
   EN: Resilient IV
   PL: Hart IV
921. [Słowo kluczowe [MD533] — opis] 방어 레벨 +3, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD533].desc
   limit: do 120 znaków
   EN: Defense Level +3, Max HP +7.5%
   PL: Poziom obrony +3, Maks. HP +7,5%
922. [Słowo kluczowe [MD534] — nazwa] 강인함 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD534].name
   kontekst: identyfikator tagu w tekstach: `[MD534]`
   limit: do 40 znaków
   EN: Resilient V
   PL: Hart V
923. [Słowo kluczowe [MD534] — opis] 방어 레벨 +4, 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD534].desc
   limit: do 120 znaków
   EN: Defense Level +4, Max HP +5%
   PL: Poziom obrony +4, Maks. HP +5%
924. [Słowo kluczowe [MD535] — nazwa] 성장 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD535].name
   kontekst: identyfikator tagu w tekstach: `[MD535]`
   limit: do 40 znaków
   EN: Growth III
   PL: Wzrost III
925. [Słowo kluczowe [MD535] — opis] 최대 체력 +15%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD535].desc
   limit: do 120 znaków
   EN: Max HP +15%
   PL: Maks. HP +15%
926. [Słowo kluczowe [MD536] — nazwa] 합 위력 증폭
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD536].name
   kontekst: identyfikator tagu w tekstach: `[MD536]`
   limit: do 40 znaków
   EN: Clash Power Boost
   PL: Spotęgowana Siła Starcia
927. [Słowo kluczowe [MD536] — opis] 합 위력 +1, 최대 체력 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD536].desc
   limit: do 120 znaków
   EN: Clash Power +1, Max HP +7.5%
   PL: Siła starcia +1, Maks. HP +7,5%
928. [Słowo kluczowe [MD537] — nazwa] 최종 위력 증폭
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD537].name
   kontekst: identyfikator tagu w tekstach: `[MD537]`
   limit: do 40 znaków
   EN: Final Power Boost
   PL: Spotęgowana Moc Końcowa
929. [Słowo kluczowe [MD537] — opis] 최종 위력 +1, 최대 체력 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD537].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Słowo kluczowe [MD538] — nazwa] 기본 위력 증폭
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD538].name
   kontekst: identyfikator tagu w tekstach: `[MD538]`
   limit: do 40 znaków
   EN: Base Power Boost
   PL: Spotęgowana Moc Bazowa
931. [Słowo kluczowe [MD538] — opis] 기본 위력 +1, 최대 체력 +2.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD538].desc
   limit: do 120 znaków
   EN: Base Power +1, Max HP +2.5%
   PL: Moc bazowa +1, Maks. HP +2,5%
932. [Słowo kluczowe [MD541] — nazwa] 예리 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD541].name
   kontekst: identyfikator tagu w tekstach: `[MD541]`
   limit: do 40 znaków
   EN: Keen IV
   PL: Ostrość IV
933. [Słowo kluczowe [MD541] — opis] 공격 레벨 +3, 최대 체력 +15%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD541].desc
   limit: do 120 znaków
   EN: Offense Level +3, Max HP +15%
   PL: Poziom ataku +3, Maks. HP +15%
934. [Słowo kluczowe [MD542] — nazwa] 육체 강화 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD542].name
   kontekst: identyfikator tagu w tekstach: `[MD542]`
   limit: do 40 znaków
   EN: Body Up II
   PL: Wzmocnienie Ciała II
935. [Słowo kluczowe [MD542] — opis] 공격 레벨 +2, 방어 레벨 +3, 최대 체력 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD542].desc
   limit: do 120 znaków
   EN: Offense Level +2, Defense Level +3, Max HP +10%
   PL: Poziom ataku +2, Poziom obrony +3, Maks. HP +10%
936. [Słowo kluczowe [MD543] — nazwa] 육체 강화 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD543].name
   kontekst: identyfikator tagu w tekstach: `[MD543]`
   limit: do 40 znaków
   EN: Body Up III
   PL: Wzmocnienie Ciała III
937. [Słowo kluczowe [MD543] — opis] 공격 레벨 +3, 방어 레벨 +2, 최대 체력 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD543].desc
   (powtórzenie elementu 821 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Słowo kluczowe [MD544] — nazwa] 성장 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD544].name
   kontekst: identyfikator tagu w tekstach: `[MD544]`
   limit: do 40 znaków
   EN: Growth IV
   PL: Wzrost IV
939. [Słowo kluczowe [MD544] — opis] 최대 체력 +30%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD544].desc
   (powtórzenie elementu 869 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [Słowo kluczowe [MD545] — nazwa] 합 위력 증강
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD545].name
   kontekst: identyfikator tagu w tekstach: `[MD545]`
   limit: do 40 znaków
   EN: Clash Power Spurt
   PL: Zwiększona Siła Starcia
941. [Słowo kluczowe [MD545] — opis] 합 위력 +1, 최대 체력 +15%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD545].desc
   limit: do 120 znaków
   EN: Clash Power +1, Max HP +15%
   PL: Siła starcia +1, Maks. HP +15%
942. [Słowo kluczowe [MD546] — nazwa] 최종 위력 증강
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD546].name
   kontekst: identyfikator tagu w tekstach: `[MD546]`
   limit: do 40 znaków
   EN: Final Power Spurt
   PL: Zwiększona Moc Końcowa
943. [Słowo kluczowe [MD546] — opis] 최종 위력 +1, 최대 체력 +12.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD546].desc
   limit: do 120 znaków
   EN: Final Power +1, Max HP +12.5%
   PL: Moc końcowa +1, Maks. HP +12,5%
944. [Słowo kluczowe [MD547] — nazwa] 기본 위력 증강
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD547].name
   kontekst: identyfikator tagu w tekstach: `[MD547]`
   limit: do 40 znaków
   EN: Base Power Spurt
   PL: Zwiększona Moc Bazowa
945. [Słowo kluczowe [MD547] — opis] 기본 위력 +1, 최대 체력 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD547].desc
   (powtórzenie elementu 775 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [Słowo kluczowe [MD548] — nazwa] 파괴력
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD548].name
   kontekst: identyfikator tagu w tekstach: `[MD548]`
   limit: do 40 znaków
   EN: Brutality
   PL: Siła Niszcząca
947. [Słowo kluczowe [MD548] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD548].desc
   (powtórzenie elementu 779 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
948. [Słowo kluczowe [MD549] — nazwa] 완강함 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD549].name
   kontekst: identyfikator tagu w tekstach: `[MD549]`
   limit: do 40 znaków
   EN: Headstrong II
   PL: Nieustępliwość II
949. [Słowo kluczowe [MD549] — opis] 받는 피해량 -25%, 가하는 피해량 +25%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD549].desc
   (powtórzenie elementu 835 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Słowo kluczowe [MD5Base] — nazwa] 추가되는 고난
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD5Base].name
   kontekst: identyfikator tagu w tekstach: `[MD5Base]`
   limit: do 40 znaków
   EN: Mounting Trials
   PL: Kolejne Trudy
951. [Słowo kluczowe [MD551] — nazwa] 예리 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD551].name
   kontekst: identyfikator tagu w tekstach: `[MD551]`
   limit: do 40 znaków
   EN: Keen V
   PL: Ostrość V
952. [Słowo kluczowe [MD551] — opis] 공격 레벨 +4, 최대 체력 +10%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD551].desc
   limit: do 120 znaków
   EN: Offense Level +4, Max HP +10%, Damage Dealt +5%
   PL: Poziom ataku +4, Maks. HP +10%, Zadawane obrażenia +5%
953. [Słowo kluczowe [MD552] — nazwa] 육체 강화 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD552].name
   kontekst: identyfikator tagu w tekstach: `[MD552]`
   limit: do 40 znaków
   EN: Body Up IV
   PL: Wzmocnienie Ciała IV
954. [Słowo kluczowe [MD552] — opis] 공격 레벨 +3, 방어 레벨 +3, 최대 체력 +7.5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD552].desc
   limit: do 120 znaków
   EN: Offense Level +3, Defense Level +3, Max HP +7.5%, Damage Dealt +5%
   PL: Poziom ataku +3, Poziom obrony +3, Maks. HP +7,5%, Zadawane obrażenia +5%
955. [Słowo kluczowe [MD553] — nazwa] 육체 강화 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD553].name
   kontekst: identyfikator tagu w tekstach: `[MD553]`
   limit: do 40 znaków
   EN: Body Up V
   PL: Wzmocnienie Ciała V
956. [Słowo kluczowe [MD553] — opis] 공격 레벨 +4, 방어 레벨 +2, 최대 체력 +5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD553].desc
   limit: do 120 znaków
   EN: Offense Level +4, Defense Level +2, Max HP +5%, Damage Dealt +5%
   PL: Poziom ataku +4, Poziom obrony +2, Maks. HP +5%, Zadawane obrażenia +5%
957. [Słowo kluczowe [MD554] — nazwa] 성장 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD554].name
   kontekst: identyfikator tagu w tekstach: `[MD554]`
   limit: do 40 znaków
   EN: Growth V
   PL: Wzrost V
958. [Słowo kluczowe [MD554] — opis] 공격 레벨 +1, 최대 체력 +25%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD554].desc
   limit: do 120 znaków
   EN: Offense Level +1, Max HP +25%, Damage Dealt +5%
   PL: Poziom ataku +1, Maks. HP +25%, Zadawane obrażenia +5%
959. [Słowo kluczowe [MD555] — nazwa] 합 위력 증강 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD555].name
   kontekst: identyfikator tagu w tekstach: `[MD555]`
   limit: do 40 znaków
   EN: Clash Power Up II
   PL: Zwiększona Siła Starcia II
960. [Słowo kluczowe [MD555] — opis] 합 위력 +1, 공격 레벨 +1, 최대 체력 +10%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD555].desc
   limit: do 120 znaków
   EN: Clash Power +1, Offense Level +1, Max HP +10%, Damage Dealt +5%
   PL: Siła starcia +1, Poziom ataku +1, Maks. HP +10%, Zadawane obrażenia +5%
961. [Słowo kluczowe [MD556] — nazwa] 최종 위력 증강 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD556].name
   kontekst: identyfikator tagu w tekstach: `[MD556]`
   limit: do 40 znaków
   EN: Final Power Up II
   PL: Zwiększona Moc Końcowa II
962. [Słowo kluczowe [MD556] — opis] 최종 위력 +1, 공격 레벨 +1, 최대 체력 +7.5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD556].desc
   limit: do 120 znaków
   EN: Final Power +1, Offense Level +1, Max HP +7.5%, Damage Dealt +5%
   PL: Moc końcowa +1, Poziom ataku +1, Maks. HP +7,5%, Zadawane obrażenia +5%
963. [Słowo kluczowe [MD557] — nazwa] 기본 위력 증강 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD557].name
   kontekst: identyfikator tagu w tekstach: `[MD557]`
   limit: do 40 znaków
   EN: Base Power Up II
   PL: Zwiększona Moc Bazowa II
964. [Słowo kluczowe [MD557] — opis] 기본 위력 +1, 공격 레벨 +1, 최대 체력 +5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD557].desc
   limit: do 120 znaków
   EN: Base Power +1, Offense Level +1, Max HP +5%, Damage Dealt +5%
   PL: Moc bazowa +1, Poziom ataku +1, Maks. HP +5%, Zadawane obrażenia +5%
965. [Słowo kluczowe [MD558] — nazwa] 파괴력 II
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD558].name
   kontekst: identyfikator tagu w tekstach: `[MD558]`
   limit: do 40 znaków
   EN: Brutality II
   PL: Siła Niszcząca II
966. [Słowo kluczowe [MD558] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD558].desc
   limit: do 120 znaków
   EN: Plus Coin Power +1, Minus Coin Power -1, Damage Dealt +5%
   PL: Moc monety dodatniej +1, Moc monety ujemnej -1, Zadawane obrażenia +5%
967. [Słowo kluczowe [MD561] — nazwa] 예리 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD561].name
   kontekst: identyfikator tagu w tekstach: `[MD561]`
   limit: do 40 znaków
   EN: Keen VI
   PL: Ostrość VI
968. [Słowo kluczowe [MD561] — opis] 공격 레벨 +5, 최대 체력 +10%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD561].desc
   limit: do 120 znaków
   EN: Offense Level +5, Max HP +10%, Damage Dealt +5%
   PL: Poziom ataku +5, Maks. HP +10%, Zadawane obrażenia +5%
969. [Słowo kluczowe [MD562] — nazwa] 강인함 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD562].name
   kontekst: identyfikator tagu w tekstach: `[MD562]`
   limit: do 40 znaków
   EN: Resilient VI
   PL: Hart VI
970. [Słowo kluczowe [MD562] — opis] 공격 레벨 +2, 방어 레벨 +6, 최대 체력 +10%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD562].desc
   limit: do 120 znaków
   EN: Offense Level +2, Defense Level +6, Max HP +10%, Damage Dealt +5%
   PL: Poziom ataku +2, Poziom obrony +6, Maks. HP +10%, Zadawane obrażenia +5%
971. [Słowo kluczowe [MD563] — nazwa] 육체 강화 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD563].name
   kontekst: identyfikator tagu w tekstach: `[MD563]`
   limit: do 40 znaków
   EN: Body Up VI
   PL: Wzmocnienie Ciała VI
972. [Słowo kluczowe [MD563] — opis] 공격 레벨 +5, 방어 레벨 +2, 최대 체력 +5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD563].desc
   limit: do 120 znaków
   EN: Offense Level +5, Defense Level +2, Max HP +5%, Damage Dealt +5%
   PL: Poziom ataku +5, Poziom obrony +2, Maks. HP +5%, Zadawane obrażenia +5%
973. [Słowo kluczowe [MD564] — nazwa] 성장 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD564].name
   kontekst: identyfikator tagu w tekstach: `[MD564]`
   limit: do 40 znaków
   EN: Growth VI
   PL: Wzrost VI
974. [Słowo kluczowe [MD564] — opis] 공격 레벨 +2, 최대 체력 +25%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD564].desc
   limit: do 120 znaków
   EN: Offense Level +2, Max HP +25%, Damage Dealt +5%
   PL: Poziom ataku +2, Maks. HP +25%, Zadawane obrażenia +5%
975. [Słowo kluczowe [MD565] — nazwa] 합 위력 증강 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD565].name
   kontekst: identyfikator tagu w tekstach: `[MD565]`
   limit: do 40 znaków
   EN: Clash Power Up III
   PL: Zwiększona Siła Starcia III
976. [Słowo kluczowe [MD565] — opis] 합 위력 +1, 공격 레벨 +2, 최대 체력 +10%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD565].desc
   limit: do 120 znaków
   EN: Clash Power +1, Offense Level +2, Max HP +10%, Damage Dealt +5%
   PL: Siła starcia +1, Poziom ataku +2, Maks. HP +10%, Zadawane obrażenia +5%
977. [Słowo kluczowe [MD566] — nazwa] 최종 위력 증강 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD566].name
   kontekst: identyfikator tagu w tekstach: `[MD566]`
   limit: do 40 znaków
   EN: Final Power Up III
   PL: Zwiększona Moc Końcowa III
978. [Słowo kluczowe [MD566] — opis] 최종 위력 +1, 공격 레벨 +2, 최대 체력 +7.5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD566].desc
   limit: do 120 znaków
   EN: Final Power +1, Offense Level +2, Max HP +7.5%, Damage Dealt +5%
   PL: Moc końcowa +1, Poziom ataku +2, Maks. HP +7,5%, Zadawane obrażenia +5%
979. [Słowo kluczowe [MD567] — nazwa] 기본 위력 증강 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD567].name
   kontekst: identyfikator tagu w tekstach: `[MD567]`
   limit: do 40 znaków
   EN: Base Power Up III
   PL: Zwiększona Moc Bazowa III
980. [Słowo kluczowe [MD567] — opis] 기본 위력 +1, 공격 레벨 +2, 최대 체력 +5%, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD567].desc
   limit: do 120 znaków
   EN: Base Power +1, Offense Level +2, Max HP +5%, Damage Dealt +5%
   PL: Moc bazowa +1, Poziom ataku +2, Maks. HP +5%, Zadawane obrażenia +5%
981. [Słowo kluczowe [MD568] — nazwa] 파괴력 III
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD568].name
   kontekst: identyfikator tagu w tekstach: `[MD568]`
   limit: do 40 znaków
   EN: Brutality III
   PL: Siła Niszcząca III
982. [Słowo kluczowe [MD568] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1, 가하는 피해량 +5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD568].desc
   (powtórzenie elementu 966 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Słowo kluczowe [MD571] — nazwa] 예리 VII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD571].name
   kontekst: identyfikator tagu w tekstach: `[MD571]`
   limit: do 40 znaków
   EN: Keen VII
   PL: Ostrość VII
984. [Słowo kluczowe [MD571] — opis] 공격 레벨 +5, 최대 체력 +20%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD571].desc
   limit: do 120 znaków
   EN: Offense Level +5, Max HP +20%, Damage Dealt +7.5%
   PL: Poziom ataku +5, Maks. HP +20%, Zadawane obrażenia +7,5%
985. [Słowo kluczowe [MD572] — nazwa] 강인함 VII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD572].name
   kontekst: identyfikator tagu w tekstach: `[MD572]`
   limit: do 40 znaków
   EN: Resilient VII
   PL: Hart VII
986. [Słowo kluczowe [MD572] — opis] 공격 레벨 +2, 방어 레벨 +6, 최대 체력 +20%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD572].desc
   limit: do 120 znaków
   EN: Offense Level +2, Defense Level +6, Max HP +20%, Damage Dealt +7.5%
   PL: Poziom ataku +2, Poziom obrony +6, Maks. HP +20%, Zadawane obrażenia +7,5%
987. [Słowo kluczowe [MD573] — nazwa] 육체 강화 VII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD573].name
   kontekst: identyfikator tagu w tekstach: `[MD573]`
   limit: do 40 znaków
   EN: Body Up VII
   PL: Wzmocnienie Ciała VII
988. [Słowo kluczowe [MD573] — opis] 공격 레벨 +5, 방어 레벨 +2, 최대 체력 +15%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD573].desc
   limit: do 120 znaków
   EN: Offense Level +5, Defense Level +2, Max HP +15%, Damage Dealt +7.5%
   PL: Poziom ataku +5, Poziom obrony +2, Maks. HP +15%, Zadawane obrażenia +7,5%
989. [Słowo kluczowe [MD574] — nazwa] 성장 VII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD574].name
   kontekst: identyfikator tagu w tekstach: `[MD574]`
   limit: do 40 znaków
   EN: Growth VII
   PL: Wzrost VII
990. [Słowo kluczowe [MD574] — opis] 공격 레벨 +2, 최대 체력 +35%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD574].desc
   limit: do 120 znaków
   EN: Offense Level +2, Max HP +35%, Damage Dealt +7.5%
   PL: Poziom ataku +2, Maks. HP +35%, Zadawane obrażenia +7,5%
991. [Słowo kluczowe [MD575] — nazwa] 합 위력 증강 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD575].name
   kontekst: identyfikator tagu w tekstach: `[MD575]`
   limit: do 40 znaków
   EN: Clash Power Up IV
   PL: Zwiększona Siła Starcia IV
992. [Słowo kluczowe [MD575] — opis] 합 위력 +1, 공격 레벨 +2, 최대 체력 +20%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD575].desc
   limit: do 120 znaków
   EN: Clash Power +1, Offense Level +2, Max HP +20%, Damage Dealt +7.5%
   PL: Siła starcia +1, Poziom ataku +2, Maks. HP +20%, Zadawane obrażenia +7,5%
993. [Słowo kluczowe [MD576] — nazwa] 최종 위력 증강 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD576].name
   kontekst: identyfikator tagu w tekstach: `[MD576]`
   limit: do 40 znaków
   EN: Final Power Up IV
   PL: Zwiększona Moc Końcowa IV
994. [Słowo kluczowe [MD576] — opis] 최종 위력 +1, 공격 레벨 +2, 최대 체력 +17.5%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD576].desc
   limit: do 120 znaków
   EN: Final Power +1, Offense Level +2, Max HP +17.5%, Damage Dealt +7.5%
   PL: Moc końcowa +1, Poziom ataku +2, Maks. HP +17,5%, Zadawane obrażenia +7,5%
995. [Słowo kluczowe [MD577] — nazwa] 기본 위력 증강 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD577].name
   kontekst: identyfikator tagu w tekstach: `[MD577]`
   limit: do 40 znaków
   EN: Base Power Up IV
   PL: Zwiększona Moc Bazowa IV
996. [Słowo kluczowe [MD577] — opis] 기본 위력 +1, 공격 레벨 +2, 최대 체력 +15%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD577].desc
   limit: do 120 znaków
   EN: Base Power +1, Offense Level +2, Max HP +15%, Damage Dealt +7.5%
   PL: Moc bazowa +1, Poziom ataku +2, Maks. HP +15%, Zadawane obrażenia +7,5%
997. [Słowo kluczowe [MD578] — nazwa] 파괴력 IV
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD578].name
   kontekst: identyfikator tagu w tekstach: `[MD578]`
   limit: do 40 znaków
   EN: Brutality IV
   PL: Siła Niszcząca IV
998. [Słowo kluczowe [MD578] — opis] 더하기 코인 위력 +1, 빼기 코인 위력 -1, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD578].desc
   limit: do 120 znaków
   EN: Plus Coin Power +1, Minus Coin Power -1, Damage Dealt +7.5%
   PL: Moc monety dodatniej +1, Moc monety ujemnej -1, Zadawane obrażenia +7,5%
999. [Słowo kluczowe [MD581] — nazwa] 예리 VIII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD581].name
   kontekst: identyfikator tagu w tekstach: `[MD581]`
   limit: do 40 znaków
   EN: Keen VIII
   PL: Ostrość VIII
1000. [Słowo kluczowe [MD581] — opis] 공격 레벨 +6, 최대 체력 +30%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD581].desc
   limit: do 120 znaków
   EN: Offense Level +6, Max HP +30%, Damage Dealt +7.5%
   PL: Poziom ataku +6, Maks. HP +30%, Zadawane obrażenia +7,5%
1001. [Słowo kluczowe [MD582] — nazwa] 강인함 VIII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD582].name
   kontekst: identyfikator tagu w tekstach: `[MD582]`
   limit: do 40 znaków
   EN: Resilient VIII
   PL: Hart VIII
1002. [Słowo kluczowe [MD582] — opis] 공격 레벨 +3, 방어 레벨 +6, 최대 체력 +30%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD582].desc
   limit: do 120 znaków
   EN: Offense Level +3, Defense Level +6, Max HP +30%, Damage Dealt +7.5%
   PL: Poziom ataku +3, Poziom obrony +6, Maks. HP +30%, Zadawane obrażenia +7,5%
1003. [Słowo kluczowe [MD583] — nazwa] 육체 강화 VIII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD583].name
   kontekst: identyfikator tagu w tekstach: `[MD583]`
   limit: do 40 znaków
   EN: Body Up VIII
   PL: Wzmocnienie Ciała VIII
1004. [Słowo kluczowe [MD583] — opis] 공격 레벨 +5, 방어 레벨 +4, 최대 체력 +22.5%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD583].desc
   limit: do 120 znaków
   EN: Offense Level +5, Defense Level +4, Max HP +22.5%, Damage Dealt +7.5%
   PL: Poziom ataku +5, Poziom obrony +4, Maks. HP +22,5%, Zadawane obrażenia +7,5%
1005. [Słowo kluczowe [MD584] — nazwa] 성장 VIII
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD584].name
   kontekst: identyfikator tagu w tekstach: `[MD584]`
   limit: do 40 znaków
   EN: Growth VIII
   PL: Wzrost VIII
1006. [Słowo kluczowe [MD584] — opis] 공격 레벨 +3, 최대 체력 +45%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD584].desc
   limit: do 120 znaków
   EN: Offense Level +3, Max HP +45%, Damage Dealt +7.5%
   PL: Poziom ataku +3, Maks. HP +45%, Zadawane obrażenia +7,5%
1007. [Słowo kluczowe [MD585] — nazwa] 합 위력 증강 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD585].name
   kontekst: identyfikator tagu w tekstach: `[MD585]`
   limit: do 40 znaków
   EN: Clash Power Up V
   PL: Zwiększona Siła Starcia V
1008. [Słowo kluczowe [MD585] — opis] 합 위력 +2, 공격 레벨 +1, 최대 체력 +25%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD585].desc
   limit: do 120 znaków
   EN: Clash Power +2, Offense Level +1, Max HP +25%, Damage Dealt +7.5%
   PL: Siła starcia +2, Poziom ataku +1, Maks. HP +25%, Zadawane obrażenia +7,5%
1009. [Słowo kluczowe [MD586] — nazwa] 최종 위력 증강 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD586].name
   kontekst: identyfikator tagu w tekstach: `[MD586]`
   limit: do 40 znaków
   EN: Final Power Up V
   PL: Zwiększona Moc Końcowa V
1010. [Słowo kluczowe [MD586] — opis] 최종 위력 +2, 공격 레벨 +1, 최대 체력 +20%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD586].desc
   limit: do 120 znaków
   EN: Final Power +2, Offense Level +1, Max HP +20%, Damage Dealt +7.5%
   PL: Moc końcowa +2, Poziom ataku +1, Maks. HP +20%, Zadawane obrażenia +7,5%
1011. [Słowo kluczowe [MD587] — nazwa] 기본 위력 증강 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD587].name
   kontekst: identyfikator tagu w tekstach: `[MD587]`
   limit: do 40 znaków
   EN: Base Power Up V
   PL: Zwiększona Moc Bazowa V
1012. [Słowo kluczowe [MD587] — opis] 기본 위력 +2, 공격 레벨 +1, 최대 체력 +15%, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD587].desc
   limit: do 120 znaków
   EN: Base Power +2, Offense Level +1, Max HP +15%, Damage Dealt +7.5%
   PL: Moc bazowa +2, Poziom ataku +1, Maks. HP +15%, Zadawane obrażenia +7,5%
1013. [Słowo kluczowe [MD588] — nazwa] 파괴력 V
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD588].name
   kontekst: identyfikator tagu w tekstach: `[MD588]`
   limit: do 40 znaków
   EN: Brutality V
   PL: Siła Niszcząca V
1014. [Słowo kluczowe [MD588] — opis] 더하기 코인 위력 +2, 빼기 코인 위력 -2, 가하는 피해량 +7.5%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD588].desc
   limit: do 120 znaków
   EN: Plus Coin Power +2, Minus Coin Power -2, Damage Dealt +7.5%
   PL: Moc monety dodatniej +2, Moc monety ujemnej -2, Zadawane obrażenia +7,5%
1015. [Słowo kluczowe [MD591] — nazwa] 예리 IX
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD591].name
   kontekst: identyfikator tagu w tekstach: `[MD591]`
   limit: do 40 znaków
   EN: Keen IX
   PL: Ostrość IX
1016. [Słowo kluczowe [MD591] — opis] 공격 레벨 +8, 최대 체력 +40%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD591].desc
   limit: do 120 znaków
   EN: Offense Level +8, Max HP +40%, Damage Dealt +10%
   PL: Poziom ataku +8, Maks. HP +40%, Zadawane obrażenia +10%
1017. [Słowo kluczowe [MD592] — nazwa] 강인함 IX
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD592].name
   kontekst: identyfikator tagu w tekstach: `[MD592]`
   limit: do 40 znaków
   EN: Resilient IX
   PL: Hart IX
1018. [Słowo kluczowe [MD592] — opis] 공격 레벨 +3, 방어 레벨 +9, 최대 체력 +40%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD592].desc
   limit: do 120 znaków
   EN: Offense Level +3, Defense Level +9, Max HP +40%, Damage Dealt +10%
   PL: Poziom ataku +3, Poziom obrony +9, Maks. HP +40%, Zadawane obrażenia +10%
1019. [Słowo kluczowe [MD593] — nazwa] 육체 강화 IX
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD593].name
   kontekst: identyfikator tagu w tekstach: `[MD593]`
   limit: do 40 znaków
   EN: Body Up IX
   PL: Wzmocnienie Ciała IX
1020. [Słowo kluczowe [MD593] — opis] 공격 레벨 +6, 방어 레벨 +5, 최대 체력 +32.5%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD593].desc
   limit: do 120 znaków
   EN: Offense Level +6, Defense Level +5, Max HP +32.5%, Damage Dealt +10%
   PL: Poziom ataku +6, Poziom obrony +5, Maks. HP +32,5%, Zadawane obrażenia +10%
1021. [Słowo kluczowe [MD594] — nazwa] 성장 IX
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD594].name
   kontekst: identyfikator tagu w tekstach: `[MD594]`
   limit: do 40 znaków
   EN: Growth IX
   PL: Wzrost IX
1022. [Słowo kluczowe [MD594] — opis] 공격 레벨 +3, 최대 체력 +72.5%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD594].desc
   limit: do 120 znaków
   EN: Offense Level +3, Max HP +72.5%, Damage Dealt +10%
   PL: Poziom ataku +3, Maks. HP +72,5%, Zadawane obrażenia +10%
1023. [Słowo kluczowe [MD595] — nazwa] 합 위력 증강 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD595].name
   kontekst: identyfikator tagu w tekstach: `[MD595]`
   limit: do 40 znaków
   EN: Clash Power Up VI
   PL: Zwiększona Siła Starcia VI
1024. [Słowo kluczowe [MD595] — opis] 합 위력 +2, 공격 레벨 +2, 최대 체력 +40%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD595].desc
   limit: do 120 znaków
   EN: Clash Power +2, Offense Level +2, Max HP +40%, Damage Dealt +10%
   PL: Siła starcia +2, Poziom ataku +2, Maks. HP +40%, Zadawane obrażenia +10%
1025. [Słowo kluczowe [MD596] — nazwa] 최종 위력 증강 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD596].name
   kontekst: identyfikator tagu w tekstach: `[MD596]`
   limit: do 40 znaków
   EN: Final Power Up VI
   PL: Zwiększona Moc Końcowa VI
1026. [Słowo kluczowe [MD596] — opis] 최종 위력 +2, 공격 레벨 +2, 최대 체력 +35%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD596].desc
   limit: do 120 znaków
   EN: Final Power +2, Offense Level +2, Max HP +35%, Damage Dealt +10%
   PL: Moc końcowa +2, Poziom ataku +2, Maks. HP +35%, Zadawane obrażenia +10%
1027. [Słowo kluczowe [MD597] — nazwa] 기본 위력 증강 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD597].name
   kontekst: identyfikator tagu w tekstach: `[MD597]`
   limit: do 40 znaków
   EN: Base Power Up VI
   PL: Zwiększona Moc Bazowa VI
1028. [Słowo kluczowe [MD597] — opis] 기본 위력 +2, 공격 레벨 +2, 최대 체력 +30%, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD597].desc
   limit: do 120 znaków
   EN: Base Power +2, Offense Level +2, Max HP +30%, Damage Dealt +10%
   PL: Moc bazowa +2, Poziom ataku +2, Maks. HP +30%, Zadawane obrażenia +10%
1029. [Słowo kluczowe [MD598] — nazwa] 파괴력 VI
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD598].name
   kontekst: identyfikator tagu w tekstach: `[MD598]`
   limit: do 40 znaków
   EN: Brutality VI
   PL: Siła Niszcząca VI
1030. [Słowo kluczowe [MD598] — opis] 더하기 코인 위력 +2, 빼기 코인 위력 -2, 가하는 피해량 +10%
   źródło: BattleKeywords_Mirror5.json :: dataList[id=MD598].desc
   limit: do 120 znaków
   EN: Plus Coin Power +2, Minus Coin Power -2, Damage Dealt +10%
   PL: Moc monety dodatniej +2, Moc monety ujemnej -2, Zadawane obrażenia +10%
