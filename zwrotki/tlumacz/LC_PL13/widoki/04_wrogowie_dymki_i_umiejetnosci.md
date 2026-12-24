# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c10p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c10p2
- grupa rozdziału/trybu: `a1c10p2` · plik: `Skills_Abnormality-a1c10p2.json`

1. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 모든 공격 대상을 공격함
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin attacks all targets of the attack
   PL: Ta moneta atakuje wszystkie cele ataku
2. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 2 — opis] 이 코인은 모든 대상을 공격
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin attacks all targets
   PL: Ta moneta atakuje wszystkie cele
3. [Umiejętność wroga [148803] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬은 체력이 가장 낮은 아군을 우선으로 지정함\n\n지정한 대상을 공격하지 못했으면, 스킬이 취소됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148803].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantChangeTarget]\nThis Skill prioritizes allies that have the lowest HP\n\nIf this unit failed to attack the targeted unit, cancel this Skill
   PL: [CantChangeTarget]\nTa umiejętność w pierwszej kolejności wskazuje sojusznika z najniższym HP\n\nJeśli nie uda się zaatakować wskazanego celu, umiejętność zostaje anulowana

## [a1c10p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c10p3
- grupa rozdziału/trybu: `a1c10p3` · plik: `Skills_Abnormality-a1c10p3.json`

4. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격함</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>
   EN: This Coin <color=#ff6000><mark=#ff000040><b><u>attacks only the main target</u></b></mark></color>
   PL: Ta moneta <color=#ff6000><mark=#ff000040><b><u>atakuje tylko główny cel</u></b></mark></color>
5. [Umiejętność wroga [148607] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailSecondPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuelAttack], [RestrainingNailSecondPhase]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RestrainingNailSecondPhase] = 망치 못[단죄] / Hammernail [Condemnation]
   EN: On <color=#ff6000><mark=#ff000040><b><u>Clash Lose</u></b></mark></color>, this Coin <color=#ff6000><mark=#ff000040><b><u>attacks only the main target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Inflict 9 [RestrainingNailSecondPhase]</u></b></mark></color>
   PL: Po <color=#ff6000><mark=#ff000040><b><u>porażce</u></b></mark></color> moneta <color=#ff6000><mark=#ff000040><b><u>atakuje tylko gł. cel</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Nakłada: [RestrainingNailSecondPhase] 9</u></b></mark></color>
6. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격함</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [Umiejętność wroga [148707] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailThirdPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuelAttack], [RestrainingNailThirdPhase]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RestrainingNailThirdPhase] = 못[Exception] / Nail [Exception]
   EN: On <color=#ff6000><mark=#ff000040><b><u>Clash Lose</u></b></mark></color>, this Coin <color=#ff6000><mark=#ff000040><b><u>attacks only the main target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Inflict 9 [RestrainingNailThirdPhase]</u></b></mark></color>
   PL: Po <color=#ff6000><mark=#ff000040><b><u>porażce</u></b></mark></color> moneta <color=#ff6000><mark=#ff000040><b><u>atakuje tylko gł. cel</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Nakłada: [RestrainingNailThirdPhase] 9</u></b></mark></color>

## [bossraid] Umiejętności wrogów / Anomalii — Skills_Abnormality-BossRaid
- grupa rozdziału/trybu: `bossraid` · plik: `Skills_Abnormality-BossRaid.json`

8. [Umiejętność wroga [502305] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 가시춘을 우선 타겟으로 함</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>이 스킬을 장착한 턴에 공격 스킬로 피격 시, [ResultReduction] 1 얻음 (최대 7)</color></mark></b></u>\n[WhenUse] 자신에게 [DrunkIntoxication]이 있으면, 최종 위력 +1, 피해량 +30%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [DrunkIntoxication]을 제거하고 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ResultReduction], [WhenUse], [DrunkIntoxication], [DefeatDuel], [EndSkill]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down; [WhenUse] = [사용시] / [On Use]; [DrunkIntoxication] = 취운[醉雲] / Drunken Nimbus [醉雲]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <color=#ff6000><mark color=#ff000040><b><u>This Skill prioritizes Jia Xichun</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>During the turn this unit has this Skill equipped, gain 1 [ResultReduction] when hit by Attack Skills (max 7)</color></mark></b></u>\n[WhenUse] If this unit has [DrunkIntoxication], Final Power +1 and deal +30% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove this unit's [DrunkIntoxication] and end the current turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność najpierw celuje w Jia Xichun</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>W turze z tą umiejętnością, po przyjęciu ciosu umiejętnością ataku zyskuje: [ResultReduction] 1 (maks. 7)</color></mark></b></u>\n[WhenUse] Jeśli ma efekt [DrunkIntoxication]: moc końcowa +1, obrażenia +30%\n[DefeatDuel] Obrażenia maleją o 80%, i nie przełamuje celu\n[EndSkill] Usuwa z siebie [DrunkIntoxication] i kończy tę turę
9. [Umiejętność wroga [502306] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>보호막 1300 얻고</color></mark></b></u> [DrunkShieldTurn]을 제거함\n(이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음)\n[WhenUse] [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502306].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [StartBattle], [DrunkShieldTurn], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DrunkShieldTurn] = 호운[護雲] / Warding Nimbus [護雲]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>Gain 1300 Shield</u></b></mark></color> and remove [DrunkShieldTurn]\n(Shield gained from this effect does not expire at Turn End)\n[WhenUse] Gain 6 [Breath] Potency and +6 [Breath] Count
   PL: [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>Zyskuje 1300 pkt Tarczy</color></mark></b></u> i usuwa [DrunkShieldTurn]\n(Tarcza z tego efektu nie znika na koniec tury)\n[WhenUse] Zyskuje: [Breath] 6, licznik [Breath] +6

## [mr8] Pasywka wroga: Passives_Abnormality-mr8
- plik gry: `Passives_Abnormality-mr8.json`

10. [[mr8] Pasywka wroga [164101] — nazwa] 전투 속행
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164101].name
   limit: do 40 znaków
   EN: The Battle Continues
   PL: Walka trwa dalej
11. [[mr8] Pasywka wroga [164101] — opis] 스테이지 시작시, 정신력이 45인 상태로 시작
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164101].desc
   limit: do 120 znaków
   EN: Start this Encounter with 45 SP
   PL: Zaczyna etap z 45 pkt Poczytalności
12. [[mr8] Pasywka wroga [164102] — nazwa] 원죄적 원피수급
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164102].name
   limit: do 50 znaków
   EN: Reaping Raw Hide: Original Sin Style
   PL: Pozyskiwanie surowej skóry: grzech pierworodny
13. [[mr8] Pasywka wroga [164102] — opis] 턴 시작시 전장에 존재하는 무두질된 죄수가 2개체 이하면, 추가 슬롯 생성\n턴 종료시 <color=#ff6000><mark=#ff000040><b><u>전장에 존재하는 무두질된 죄수</u></b></mark></color> 1개체당, 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164102].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: When there are 2 or fewer Tanned Prisoners on the field, gain additional Slot\nTurn End: Gain 1 [AttackDmgUp] next turn for every <color=#ff6000><mark=#ff000040><b><u>Tanned Prisoner on the field</u></b></mark></color>
   PL: Jeśli na początku tury na polu walki są najwyżej 2 jednostki Wygarbowanych Więźniów, powstaje dodatkowy slot\nNa koniec tury za każdą <color=#ff6000><mark=#ff000040><b><u>jednostkę Wygarbowanego Więźnia na polu walki</u></b></mark></color> zyskuje na następną turę: [AttackDmgUp] 1
14. [[mr8] Pasywka wroga [164102] — tekst klimatyczny] 죄인의 가죽을 뜯어내고 붙어있는 죄를 긁어내어 가죽을 수급한다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164102].flavor
   limit: do 160 znaków
   EN: The transgressor's hide is torn away, and the sin clinging to it is scraped clean, leaving only the hide to be harvested.
   PL: Zdziera skórę z grzeszników i zeskrobuje przywarte grzechy, by pozyskać surowiec.
15. [[mr8] Pasywka wroga [164610] — nazwa] 위압적인 몸
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164610].name
   limit: do 40 znaków
   EN: Intimidating Bulk
   PL: Przytłaczające cielsko
16. [[mr8] Pasywka wroga [164610] — opis] 자신의 [UnresolvedFeelings] 1당, 받는 최종 피해량 -2% (최대 -60%)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164610].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnresolvedFeelings]
   znaczenie tagów: [UnresolvedFeelings] = 다층 레이어 패치워크 / Layered Patchwork
   EN: Take -2% final damage for every 1 [UnresolvedFeelings] on self (max -60%)
   PL: Za każdy punkt [UnresolvedFeelings] na sobie otrzymywane końcowe obrażenia -2% (maks. -60%)
17. [[mr8] Pasywka wroga [164302] — nazwa] 렉스티미테(l'extimité)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164302].name
   limit: do 40 znaków
   EN: L'Extimité
   PL: L'Extimité
18. [[mr8] Pasywka wroga [164302] — opis] 스테이지 시작 시 모든 적에게 [BuffetScruple] 부여 (대기 인원 포함)\n\n스킬 사용 시 대상이 <color=#ff6000><mark=#ff000040><b><u>[BuffetScruple]을 보유</u></b></mark></color>했으면, 정신력 10 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164302].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetScruple]
   znaczenie tagów: [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie
   EN: Encounter Start: Apply [BuffetScruple] on all enemies (including Backup Units)\n\nOn Skill Use, <color=#ff6000><mark=#ff000040><b><u>if target has [BuffetScruple]</u></b></mark></color>, lose 10 SP
   PL: Na początku etapu nakłada na wszystkich wrogów: [BuffetScruple] (wliczając oczekujących)\n\nGdy przy użyciu umiejętności cel <color=#ff6000><mark=#ff000040><b><u>ma efekt [BuffetScruple]</u></b></mark></color>, traci 10 pkt Poczytalności
19. [[mr8] Pasywka wroga [164302] — tekst klimatyczny] …당신들은 나의 몸 가장 바깥에 있으면서도, 나의 가장 안쪽에 자리 잡고 있어.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164302].flavor
   limit: do 150 znaków
   EN: ... You're there at the very edge of my body, and yet somehow, you are also rooted in the deepest part of me.
   PL: …Jesteście na samym zewnątrz mojego ciała, a zarazem zajmujecie miejsce w najgłębszym moim wnętrzu.
20. [[mr8] Pasywka wroga [164302] — podsumowanie] 정신력 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164302].summary
   limit: do 120 znaków
   EN: Lose SP
   PL: Spadek Poczytalności
21. [[mr8] Pasywka wroga [164303] — nazwa] 르 무아(le moi)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164303].name
   limit: do 40 znaków
   EN: Le Moi
   PL: Le Moi
22. [[mr8] Pasywka wroga [164303] — opis] [BuffetScruple]을 가진 수감자가 특정 스킬과 합 승리 시\n<color=#ff6000><mark=#ff000040><b><u>붉은 신이 [BuffetDream] 1 얻음</u></b></mark></color>\n[BuffetDream]이 5가 되면 패턴이 변경되며, 변경된 패턴의 스킬과 합 승리 시 전투 승리\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 50까지 누적되고 횟수는 최대 15까지 누적됨\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -50%\n패닉 변경 불가\n턴 종료 시 패닉 상태라면 정신력이 0이 됨\n\n받는 최종 피해량 -70%. [BuffetDream] 1당, 8%씩 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164303].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BuffetScruple], [BuffetDream], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: When the Sinner who has [BuffetScruple] wins a Clash against a certain Skill, <color=#ff6000><mark=#ff000040><b><u>The Crimson God gains 1 [BuffetDream]</u></b></mark></color>\nWhen The Crimson God reaches 5 [BuffetDream] Stacks, it gains a new pattern; winning the Clash against the Skill in that new pattern will win the Encounter\n\nRaise max Potency and Count cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] to 50 and 15, respectively\n\nTake -50% HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n- Fixed Panic\n- Turn End: If this unit is in Panic, SP becomes 0\n\nTake -70% final damage; damage reduction decreases by 8% for every [BuffetDream]
   PL: Gdy Grzesznik z efektem [BuffetScruple] wygra starcie z określoną umiejętnością,\n<color=#ff6000><mark=#ff000040><b><u>Szkarłatny Bóg zyskuje: [BuffetDream] 1</u></b></mark></color>\nGdy [BuffetDream] osiągnie 5, zmienia się schemat ataku, a wygrane starcie z umiejętnością z nowego schematu wygrywa walkę\n\nMoc efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] kumuluje się maks. do 50, a licznik maks. do 15\nObrażenia HP i Poczytalności otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\nStała Panika\nJeśli na koniec tury panikuje, Poczytalność wynosi 0\n\nOtrzymywane końcowe obrażenia -70%. Za każdy punkt [BuffetDream] redukcja maleje o 8%
23. [[mr8] Pasywka wroga [164303] — tekst klimatyczny] 나. 물속에 비친 나의 모습을 봤어. 난 완전한 몸을 지녔어…
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164303].flavor
   limit: do 120 znaków
   EN: I saw my reflection in the water. My body, it's been... completed...
   PL: Ja. Zobaczyłam swoje odbicie w wodzie. Mam pełne ciało…
24. [[mr8] Pasywka wroga [164305] — nazwa] 라 주이상스 팔리크(la jouissance phallique)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164305].name
   limit: do 50 znaków
   EN: La Jouissance phallique
   PL: La Jouissance phallique
25. [[mr8] Pasywka wroga [164305] — opis] 턴 시작 시 [BuffetRouge] 상태가 아닐 때,\n자신의 [ChargeRouge] 횟수가 15 이상이면,\n[ChargeRouge] 횟수를 모두 소모하여 [BuffetRouge]를 최대로 얻음.\n소모한 [ChargeRouge] 횟수 1당 정신력 2 회복\n\n스킬 사용 시 [BuffetRouge] 상태가 아니고,\n자신의 [ChargeRouge] 횟수가 10 이상이면,\n[ChargeRouge] 횟수를 10 소모하여 코인 위력 +2
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164305].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BuffetRouge], [ChargeRouge]
   znaczenie tagów: [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]; [ChargeRouge] = 맥동 / Pulsation
   EN: Turn Start: If this unit does not have [BuffetRouge] and is at 15+ [ChargeRouge] Count, consume all [ChargeRouge] Count and gain up to max [BuffetRouge] Stack; then, heal 2 SP for every [ChargeRouge] Count consumed\n\nOn Skill Use, if this unit does not have [BuffetRouge] and is at 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +2
   PL: Jeśli na początku tury nie jest w stanie [BuffetRouge],\na licznik efektu [ChargeRouge] na sobie to min. 15,\nzużywa cały licznik efektu [ChargeRouge] i zyskuje maksimum efektu [BuffetRouge].\nOdzyskuje 2 pkt Poczytalności za każdy zużyty punkt licznika efektu [ChargeRouge]\n\nJeśli przy użyciu umiejętności nie jest w stanie [BuffetRouge],\na licznik efektu [ChargeRouge] na sobie to min. 10,\nzużywa 10 licznika efektu [ChargeRouge]: moc monety +2
26. [[mr8] Pasywka wroga [164305] — tekst klimatyczny] 생의 향락을 누리는 것에 조건이 붙는다. 조건이 붙는 이상, 육체적 쾌락은 한계와 끝을 지니고, 필연적으로 실패한다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164305].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are conditions to tasting the pleasures of life, and as it is with all things conditional, this carnal pleasure is fated to fail.\n\nThe stipulated limits and end have deemed it so.
   PL: Na czerpanie rozkoszy z życia nałożone są warunki. A skoro są warunki, cielesna przyjemność ma granice i koniec, i z konieczności zawodzi.
27. [[mr8] Pasywka wroga [164305] — podsumowanie] 맥동 횟수를 소모하여, 코인 위력이 증가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164305].summary
   limit: do 120 znaków
   EN: Consume Pulsation Count to gain Coin Power
   PL: Zużywa licznik Pulsowania, zwiększając moc monety
28. [[mr8] Pasywka wroga [164701] — nazwa] 신의 대리인
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164701].name
   limit: do 40 znaków
   EN: Vicarius Dei
   PL: Namiestnik Boga
29. [[mr8] Pasywka wroga [164701] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n스테이지 시작 시,\n- 정신력이 30으로 변경됨\n- [UnstableConnection] 2 얻음\n\n3턴마다 강력한 스킬을 사용\n- 해당 턴 동안 수감자에게 피격 시, [ParryingResultDown] 1 얻음 (수감자별 1회)\n\n체력이 1 이하가 되면, 페이즈 변경
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164701].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [UnstableConnection], [ParryingResultDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [UnstableConnection] = 불안정한 현현 / Precarious Theophany; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: Take -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 30\n\nEncounter Start:\n- Change SP to 30\n- Gain 2 [UnstableConnection]\n\nUse a powerful Skill every 3 turns\n- During that turn, when hit by a Sinner, gain 1 [ParryingResultDown] (once per Sinner)\n\nWhen this unit's HP drops to 1 or below, enter a new Phase
   PL: Obrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\n\nDziała efekt [PanicChangeLock],\na na koniec tury w stanie paniki Poczytalność zmienia się na 30\n\nNa początku etapu:\n- Poczytalność zmienia się na 30\n- Zyskuje: [UnstableConnection] 2\n\nCo 3 tury używa potężnej umiejętności\n- Po przyjęciu w tej turze ciosu od Grzesznika zyskuje: [ParryingResultDown] 1 (1 raz na Grzesznika)\n\nGdy HP wynosi 1 lub mniej, zmienia się faza
30. [[mr8] Pasywka wroga [164701] — tekst klimatyczny] 길에서 벗어난 자들을 단죄하는 검은 신의 대리인.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164701].flavor
   limit: do 120 znaków
   EN: The Vicar of the Obsidian God who visits punishment upon those who have gone astray.
   PL: Namiestnik Czarnego Boga, który potępia zbłąkanych.
31. [[mr8] Pasywka wroga [164701] — podsumowanie] 3턴마다 강력한 스킬 사용\n체력이 1 이하가 되면 페이즈 변경\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량이 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164701].summary
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Use a powerful Skill every 3 turns\nAt 1 or lower HP, enter a new phase\nTake less damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Co 3 tury używa potężnej umiejętności\nGdy HP spadnie do 1 lub mniej, zmienia się faza\nOtrzymuje mniejsze obrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
32. [[mr8] Pasywka wroga [164702] — nazwa] 신성형벌촛대
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164702].name
   limit: do 50 znaków
   EN: Hallowed Candles of Retribution
   PL: Święte świece kary
33. [[mr8] Pasywka wroga [164702] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 둘을 소환함</u></b></mark></color>\n- 턴이 지날 때마다 턴 시작 시 소환하는 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수 +1</u></b></mark></color>\n- 형벌 촛대는 전장에 최대 4개까지 존재할 수 있음\n\n전장의 형벌 촛대가 파괴될 때마다 간수가 [Vulnerable] 1 얻음\n\n스킬 사용 시\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 해당 스킬의 <color=#ff6000><mark=#ff000040><b><u>모든 코인이\n[SuperCoin]으로 변경되고 최종 위력 +2, 피해량 +100%</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -1
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164702].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable], [SuperCoin]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Summon 2 Candle of Retribution</u></b></mark></color>\n- Summon <color=#ff6000><mark=#ff000040><b><u>+1 more Candle of Retribution</u></b></mark></color> at Turn Start with every passing turn\n- Up to 4 Candles of Retribution can exist simultaneously on the field\n\nEvery time a Candle of Retribution is destroyed, the Warden gains 1 [Vulnerable]\n\nOn Skill Use:\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has 1 Speed, convert all Coins on this unit's Skill into [SuperCoin]s, gain Final Power +2, and deal +100% damage</u></b></mark></color>\n- If there are no Candles of Retribution on the field, Clash Power -1
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>przywołuje dwa Świeczniki Kary</u></b></mark></color>\n- Z każdą turą <color=#ff6000><mark=#ff000040><b><u>liczba przywoływanych na początku tury Świeczników Kary +1</u></b></mark></color>\n- Na polu walki mogą być najwyżej 4 Świeczniki Kary\n\nZa każdym razem, gdy zostaje zniszczony Świecznik Kary na polu walki, Strażnik Więzienny zyskuje: [Vulnerable] 1\n\nPrzy użyciu umiejętności:\n- Jeśli główny cel ma <color=#ff6000><mark=#ff000040><b><u>szybkość 1</u></b></mark></color>, <color=#ff6000><mark=#ff000040><b><u>wszystkie monety tej umiejętności\nzmieniają się w: [SuperCoin], moc końcowa +2, obrażenia +100%</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -1
34. [[mr8] Pasywka wroga [164702] — tekst klimatyczny] 백화점의 운명을 거스르는 죄인들의 위로 떨어지는 촛대.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164702].flavor
   limit: do 130 znaków
   EN: The candle that smites those sinful ones who dare defy the fate allotted by the department store.
   PL: Świece spadające na grzeszników, którzy sprzeciwiają się przeznaczeniu domu towarowego.
35. [[mr8] Pasywka wroga [164702] — podsumowanie] 매 턴 형벌 촛대 소환, 파괴 시 [Vulnerable] 얻음\n메인 타겟의 속도가 1이면, 스킬 강화
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164702].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Summon Candle of Retribution every turn, gain [Vulnerable] when Candle is destroyed\nIf the main target has 1 Speed, strengthen the Skill
   PL: Co turę przywołuje Świeczniki Kary, po ich zniszczeniu zyskuje: [Vulnerable]\nJeśli główny cel ma szybkość 1, umiejętność zostaje wzmocniona
36. [[mr8] Pasywka wroga [164704] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164704].name
   limit: do 40 znaków
   EN: Perfect Conservation
   PL: Doskonałe zachowanie
37. [[mr8] Pasywka wroga [164704] — opis] 스테이지 시작 시, 자신의 <color=#ff6000><mark=#ff000040><b><u>[ChargeNoir] 위력 3 증가</u></b></mark></color>\n\n전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 발동하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164704].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Encounter Start: <color=#ff6000><mark=#ff000040><b><u>Gain 3 [ChargeNoir] Potency</u></b></mark></color>\n\nGain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nTurn Start: At fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger
   PL: Na początku etapu <color=#ff6000><mark=#ff000040><b><u>moc [ChargeNoir] na sobie +3</u></b></mark></color>\n\nZa każde łącznie zużyte w walce\n10 pkt licznika [ChargeNoir] na sobie zyskuje: [ChargeNoir] (moc 1)\n\nGdy na początku tury licznik [ChargeNoir] na sobie wynosi mniej niż 10,\nlicznik [ChargeNoir] na sobie +5\n\nEfekt [ChargeNoir] ‘na koniec tury licznik -1’ nie działa
38. [[mr8] Pasywka wroga [164704] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164704].flavor
   limit: do 120 znaków
   EN: Within the Sisyphe System, conservation itself is preserved perfectly.
   PL: W Systemie Sisyphe to zachowanie jest zachowane doskonale.
39. [[mr8] Pasywka wroga [164704] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음\n스테이지 시작 시 [ChargeNoir] 위력이 증가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164704].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain [ChargeNoir] Potency when consuming [ChargeNoir] Count cumulatively\n[ChargeNoir] Count is not lost at Turn End\nEncounter Start: Gain [ChargeNoir] Potency
   PL: Łącznie zużywany licznik efektu [ChargeNoir] daje moc efektu [ChargeNoir]\nLicznik efektu [ChargeNoir] nie maleje na koniec tury\nNa początku etapu moc efektu [ChargeNoir] rośnie
40. [[mr8] Pasywka wroga [164711] — nazwa] …불가능하다!
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164711].name
   limit: do 40 znaków
   EN: ... Impossible!
   PL: …Niemożliwe!
41. [[mr8] Pasywka wroga [164711] — opis] 턴 시작 시, [GoldenHideWarderFirstPhase]과 [GoldenFabricWarderFirstPhase]가 무작위 수감자에게 부여됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164711].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
   znaczenie tagów: [GoldenHideWarderFirstPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderFirstPhase] = 정지 / Stillness
   EN: Turn Start: Random Sinners gain [GoldenHideWarderFirstPhase] and [GoldenFabricWarderFirstPhase]
   PL: Na początku tury losowi Grzesznicy otrzymują: [GoldenHideWarderFirstPhase] i [GoldenFabricWarderFirstPhase]
42. [[mr8] Pasywka wroga [164711] — tekst klimatyczny] “그 정지와 변화의 표상은… 신의 권능일 터…!”
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164711].flavor
   limit: do 120 znaków
   EN: "That which betokeneth stillness and change... is reserved for none but God...!!"
   PL: “Te uosobienia bezruchu i przemiany… to z pewnością potęga Boga…!”
43. [[mr8] Pasywka wroga [164711] — podsumowanie] 매 턴 무작위 수감자에게 [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase] 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164711].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
   znaczenie tagów: [GoldenHideWarderFirstPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderFirstPhase] = 정지 / Stillness
   EN: Random Sinners gain [GoldenHideWarderFirstPhase] and [GoldenFabricWarderFirstPhase] every turn
   PL: Co turę nakłada na losowych Grzeszników: [GoldenHideWarderFirstPhase], [GoldenFabricWarderFirstPhase]
44. [[mr8] Pasywka wroga [164804] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164804].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [[mr8] Pasywka wroga [164804] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n페이즈 변경 이후 첫 턴 시작 시 자신의 [ChargeNoir] 위력이 5 미만이면,\n<color=#ff6000><mark=#ff000040><b><u>[ChargeNoir] 위력이 5까지 증가</u></b></mark></color>하고 증가한 수치만큼 이번 페이즈 동안 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 얻음</u></b></mark></color>\n\n턴 시작 시 자신의 [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 발동하지 않음\n\n자신의 [ChargeNoir] 횟수 최대치 +5\n- 자신의 [ChargeNoir] 위력이 10 이상이면, 대신 자신의 [ChargeNoir] 횟수 최대치 +10
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164804].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ChargeNoir], [Vulnerable]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vulnerable] = 취약 / Fragile
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nFirst Turn Start after Phase change: At fewer than 5 [ChargeNoir] Potency, <color=#ff6000><mark=#ff000040><b><u>gain [ChargeNoir] Potency up to 5</u></b></mark></color>; then, gain <color=#ff6000><mark=#ff000040><b><u>[Vulnerable]</u></b></mark></color> equal to [ChargeNoir] Potency gained for the rest of the Phase\n\nTurn Start: At fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger\n\n[ChargeNoir] Count max cap +5\n- At 10+ [ChargeNoir] Potency, [ChargeNoir] Count max cap +10 instead
   PL: Za każde łącznie zużyte w walce\n10 pkt licznika [ChargeNoir] na sobie zyskuje: [ChargeNoir] (moc 1)\n\nGdy na początku pierwszej tury po zmianie fazy moc [ChargeNoir] na sobie wynosi mniej niż 5,\n<color=#ff6000><mark=#ff000040><b><u>moc [ChargeNoir] rośnie do 5</u></b></mark></color> i na tę fazę <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Vulnerable]</u></b></mark></color> w liczbie równej wzrostowi\n\nGdy na początku tury licznik [ChargeNoir] na sobie wynosi mniej niż 10,\nlicznik [ChargeNoir] na sobie +5\n\nEfekt [ChargeNoir] ‘na koniec tury licznik -1’ nie działa\n\nMaks. licznik [ChargeNoir] na sobie +5\n- Gdy moc [ChargeNoir] na sobie to min. 10, zamiast tego maks. licznik +10
46. [[mr8] Pasywka wroga [164804] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164804].flavor
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [[mr8] Pasywka wroga [164804] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음\n페이즈 변경 이후 첫 턴에 [ChargeNoir] 위력 5 보장, 증가한 만큼 [Vulnerable] 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164804].summary
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [Vulnerable]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vulnerable] = 취약 / Fragile
   EN: Gain [ChargeNoir] Potency when consuming [ChargeNoir] Count cumulatively\n[ChargeNoir] Count is not lost at Turn End\nFirst Turn after Phase change: Gain [ChargeNoir] Potency up to 5, and gain [Vulnerable] by [ChargeNoir] Potency gained
   PL: Łącznie zużywany licznik efektu [ChargeNoir] daje moc efektu [ChargeNoir]\nLicznik efektu [ChargeNoir] nie maleje na koniec tury\nW 1. turze po zmianie fazy moc [ChargeNoir] to min. 5; za wzrost zyskuje: [Vulnerable]
48. [[mr8] Pasywka wroga [164904] — nazwa] 완벽 보존
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164904].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [[mr8] Pasywka wroga [164904] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n페이즈 변경 이후 첫 턴 시작 시 자신의 [ChargeNoir] 위력이 10 미만이면,\n<color=#ff6000><mark=#ff000040><b><u>[ChargeNoir] 위력이 10까지 증가</u></b></mark></color>하고 증가한 수치만큼 이번 페이즈 동안 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 얻음</u></b></mark></color> (전투당 1회)\n\n턴 시작 시 자신의 [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 발동하지 않음\n\n자신의 [ChargeNoir] 횟수 최대치 +10
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164904].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ChargeNoir], [Vulnerable]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vulnerable] = 취약 / Fragile
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nFirst Turn Start after Phase change: At fewer than 10 [ChargeNoir] Potency, <color=#ff6000><mark=#ff000040><b><u>gain [ChargeNoir] Potency up to 10</u></b></mark></color>; then, gain <color=#ff6000><mark=#ff000040><b><u>[Vulnerable]</u></b></mark></color> equal to [ChargeNoir] Potency gained for the rest of the Phase (once per Encounter)\n\nTurn Start: At fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger\n\n[ChargeNoir] Count max cap +10
   PL: Za każde łącznie zużyte w walce\n10 pkt licznika [ChargeNoir] na sobie zyskuje: [ChargeNoir] (moc 1)\n\nGdy na początku pierwszej tury po zmianie fazy moc [ChargeNoir] na sobie wynosi mniej niż 10,\n<color=#ff6000><mark=#ff000040><b><u>moc [ChargeNoir] rośnie do 10</u></b></mark></color> i na tę fazę <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Vulnerable]</u></b></mark></color> w liczbie równej wzrostowi (1 raz na walkę)\n\nGdy na początku tury licznik [ChargeNoir] na sobie wynosi mniej niż 10,\nlicznik [ChargeNoir] na sobie +5\n\nEfekt [ChargeNoir] ‘na koniec tury licznik -1’ nie działa\n\nMaks. licznik [ChargeNoir] na sobie +10
50. [[mr8] Pasywka wroga [164904] — tekst klimatyczny] 시지프 시스템적으로 이 보존은 완벽하게 보존된다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164904].flavor
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [[mr8] Pasywka wroga [164904] — podsumowanie] [ChargeNoir] 횟수를 누적 소모하면 [ChargeNoir] 위력 얻음\n[ChargeNoir] 횟수가 턴 종료 시 감소하지 않음\n페이즈 변경 이후 첫 턴에 [ChargeNoir] 위력 10 보장, 증가한 만큼 [Vulnerable] 얻음 (전투당 1회)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164904].summary
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [Vulnerable]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vulnerable] = 취약 / Fragile
   EN: Gain [ChargeNoir] Potency when consuming [ChargeNoir] Count cumulatively\n[ChargeNoir] Count is not lost at Turn End\nFirst Turn after Phase change: Gain [ChargeNoir] Potency up to 10, and gain [Vulnerable] by [ChargeNoir] Potency gained (once per Encounter)
   PL: Łącznie zużywany licznik efektu [ChargeNoir] daje moc efektu [ChargeNoir]\nLicznik efektu [ChargeNoir] nie maleje na koniec tury\nW 1. turze po zmianie fazy moc [ChargeNoir] to min. 10; za wzrost zyskuje: [Vulnerable] (1 raz na walkę)
52. [[mr8] Pasywka wroga [164801] — nazwa] 보존의 규율대로
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164801].name
   limit: do 60 znaków
   EN: As Ordained by the Rule of Conservation
   PL: Zgodnie z regułą zachowania
53. [[mr8] Pasywka wroga [164801] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n등장 이후 첫 턴 시작 시,\n- 정신력이 45로 변경됨\n- [SpreadingVoiceSecondPhase] 100, [LeaderVoiceSecondPhase] 3 얻음\n- 직전 페이즈의 [ChargeNoir] 위력과 횟수가 그대로 유지됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164801].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [SpreadingVoiceSecondPhase], [LeaderVoiceSecondPhase], [ChargeNoir]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [LeaderVoiceSecondPhase] = 시지프 형벌의 간수 / Warden of the Sisyphe Penalty …
   EN: Take -50% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking]\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 30\n\nFirst Turn Start: Gain the following effects:\n- Change SP to 45\n- Gain 100 [SpreadingVoiceSecondPhase] and 3 [LeaderVoiceSecondPhase]\n- [ChargeNoir] Potency and Count from the previous Phase carries over
   PL: Obrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\n\nDziała efekt [PanicChangeLock],\na na koniec tury w stanie paniki Poczytalność zmienia się na 30\n\nNa początku pierwszej tury po pojawieniu się:\n- Poczytalność zmienia się na 45\n- Zyskuje: [SpreadingVoiceSecondPhase] 100, [LeaderVoiceSecondPhase] 3\n- Moc i licznik efektu [ChargeNoir] z poprzedniej fazy zostają zachowane
54. [[mr8] Pasywka wroga [164801] — podsumowanie] [PanicChangeLock]\n직전 페이즈의 [ChargeNoir] 위력, 횟수 유지\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량이 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164801].summary
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [ChargeNoir], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChargeNoir] = 보존 / Preservation; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [PanicChangeLock]\n[ChargeNoir] Potency and Count carries over from the previous Phase\nTake less damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [PanicChangeLock]\nZachowuje moc i licznik efektu [ChargeNoir] z poprzedniej fazy\nOtrzymuje mniejsze obrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
55. [[mr8] Pasywka wroga [164802] — nazwa] 심판의 날
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164802].name
   limit: do 40 znaków
   EN: Dies Irae
   PL: Dzień Sądu
56. [[mr8] Pasywka wroga [164802] — opis] 턴 시작 시 [SpreadingVoiceSecondPhase]이 있으면,\n패턴이 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘심판…! 선고…! 단죄…!’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 간수가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘사형 집행’</u></b></mark></color>을 사용\n\n[SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceSecondPhase] 1 얻음</u></b></mark></color>\n\n체력이 1 이하가 되면, 페이즈 변경
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164802].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SpreadingVoiceSecondPhase], [EncompassingVoiceSecondPhase], [LeaderVoiceSecondPhase]
   znaczenie tagów: [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [EncompassingVoiceSecondPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceSecondPhase] = 시지프 형벌의 간수 / Warden of the Sisyphe Penalty
   EN: Turn Start: If this unit has [SpreadingVoiceSecondPhase], gain a new pattern and use a <color=#ff6000><mark=#ff000040><b><u>powerful Skill, "Judgment... Sentencing... Condemnation!"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Warden loses the Clash</u></b></mark></color> while in this pattern, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Death Unto the Condemned"</u></b></mark></color>\n\nEvery time [SpreadingVoiceSecondPhase] and [EncompassingVoiceSecondPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nAt 1 or lower HP, enter a new Phase
   PL: Gdy na początku tury ma efekt [SpreadingVoiceSecondPhase],\nzmienia schemat i używa <color=#ff6000><mark=#ff000040><b><u>mocnej umiejętności ‘Sąd…! Wyrok…! Potępienie…!’</u></b></mark></color>\n- W tej turze minimalna i maksymalna szybkość +20\n- <color=#ff6000><mark=#ff000040><b><u>Gdy w tym schemacie Strażnik Więzienny przegra starcie</u></b></mark></color>,\nw kolejnej turze znów zmienia schemat i używa <color=#ff6000><mark=#ff000040><b><u>mocnej umiejętności ‘Wykonanie wyroku’</u></b></mark></color>\n\nZa każdą zmianę [SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]\n<color=#ff6000><mark=#ff000040><b><u>odzyskuje 45 pkt Poczytalności</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [LeaderVoiceSecondPhase] 1</u></b></mark></color>\n\nHP 1 lub mniej: zmiana fazy
57. [[mr8] Pasywka wroga [164802] — tekst klimatyczny] 형벌로도 속죄치 못한 자들은… 심판의 날에 죽으리.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164802].flavor
   limit: do 120 znaków
   EN: They who have failed to atone through punishment shall perish on the Day of Judgment.
   PL: Ci, których grzechów nie odkupiła nawet kara… umrą w dniu sądu.
58. [[mr8] Pasywka wroga [164802] — podsumowanie] [SpreadingVoiceSecondPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '사형 집행' 사용
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164802].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [SpreadingVoiceSecondPhase]
   znaczenie tagów: [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: Use a powerful Skill if this unit has [SpreadingVoiceSecondPhase]\nOn Clash Lose in this pattern, use "Death Unto the Condemned" next turn
   PL: Z efektem [SpreadingVoiceSecondPhase] używa potężnej umiejętności\nPo przegranym wtedy starciu w następnej turze używa ‘Wykonanie wyroku’
59. [[mr8] Pasywka wroga [164901] — nazwa] ‘보존의 규율대로’
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164901].name
   limit: do 60 znaków
   EN: "As Ordained by the Rule of Conservation"
   PL: “Zgodnie z regułą zachowania”
60. [[mr8] Pasywka wroga [164901] — opis] <color=#ff6000><mark=#ff000040><b><u>합 횟수가 10 이상</u></b></mark></color>이 되면, 해당 스킬의 <color=#ff6000><mark=#ff000040><b><u>합 위력 +(합을 진행한 횟수)</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 <color=#ff6000><mark=#ff000040><b><u>위력이 최대 50까지 누적</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>횟수는 최대 15까지 누적</u></b></mark></color>됨\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -75%\n\n[PanicChangeLock] 효과가 적용되며,\n<color=#ff6000><mark=#ff000040><b><u>정신력이 0 미만으로 내려가지 않음</u></b></mark></color>\n\n등장 이후 첫 턴 시작 시,\n- 정신력이 45로 변경됨\n- [SpreadingVoiceThirdPhase] 100 얻음, [LeaderVoiceThirdPhase] 3 얻음 (전투당 1회)\n- 직전 페이즈의 [ChargeNoir] 위력과 횟수가 그대로 유지됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164901].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [SpreadingVoiceThirdPhase], [LeaderVoiceThirdPhase], [ChargeNoir]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [LeaderVoiceThirdPhase] = 시지프 형벌의 신부 / Chaplain of the Sisyphe Penalty …
   EN: <color=#ff6000><mark=#ff000040><b><u>At 10+ Clashes</u></b></mark></color>, the said Skill <color=#ff6000><mark=#ff000040><b><u>gains Clash Power by (Clash Count)</u></b></mark></color>\n\nFor [Combustion], [Laceration], [Vibration], [Burst], [Sinking]:\n- <color=#ff6000><mark=#ff000040><b><u>Max Potency cap: 50\n- Max Count cap: 15</u></b></mark></color>\n- Take -75% damage from above effects\n\nApply the [PanicChangeLock] effect, and <color=#ff6000><mark=#ff000040><b><u>this unit's SP does not drop below 0</u></b></mark></color>\n\nFirst Turn Start after entry:\n- Change SP to 45\n- Gain 100 [SpreadingVoiceThirdPhase] and 3 [LeaderVoiceThirdPhase] (once per Encounter)\n- [ChargeNoir] Potency and Count carry over from the preceding Phase
   PL: Od <color=#ff6000><mark=#ff000040><b><u>10 starć</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>siła starcia +(liczba starć)</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Moc efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] kumuluje się maks. do 50</u></b></mark></color>, a <color=#ff6000><mark=#ff000040><b><u>licznik maks. do 15</u></b></mark></color>\nObrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -75%\n\nDziała efekt [PanicChangeLock],\n<color=#ff6000><mark=#ff000040><b><u>Poczytalność nie spada poniżej 0</u></b></mark></color>\n\n1. tura po pojawieniu się:\n- Poczytalność zmienia się na 45\n- Zyskuje: [SpreadingVoiceThirdPhase] 100, [LeaderVoiceThirdPhase] 3 (1 raz na walkę)\n- Zachowuje moc i licznik [ChargeNoir] z poprzedniej fazy
61. [[mr8] Pasywka wroga [164901] — podsumowanie] 합 횟수 10 이상이면 합 위력이 증가\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량이 감소
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164901].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At 10+ Clash Count, gain Clash Power\nTake less damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Od 10 starć rośnie siła starcia\nOtrzymuje mniejsze obrażenia od [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
62. [[mr8] Pasywka wroga [164902] — nazwa] ‘심판의 날’
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164902].name
   limit: do 40 znaków
   EN: "Dies Irae"
   PL: “Dzień Sądu”
63. [[mr8] Pasywka wroga [164902] — opis] 턴 시작 시 [SpreadingVoiceThirdPhase]이 있으면, 패턴이 변경되고\n<color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘시지프 시스템을 진짜 망가트리려고?’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 신부가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘강제 퇴장’</u></b></mark></color>을 사용\n\n[SpreadingVoiceThirdPhase]/[EncompassingVoiceThirdPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceThirdPhase] 1 얻음</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164902].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SpreadingVoiceThirdPhase], [EncompassingVoiceThirdPhase], [LeaderVoiceThirdPhase]
   znaczenie tagów: [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [EncompassingVoiceThirdPhase] = 검은 신의 목소리 / Voice of the Obsidian God; [LeaderVoiceThirdPhase] = 시지프 형벌의 신부 / Chaplain of the Sisyphe Penalty
   EN: Turn Start: If this unit has [SpreadingVoiceThirdPhase], gain a new pattern and use a <color=#ff6000><mark=#ff000040><b><u>powerful Skill, "Do you seriously mean to break the Sisyphe System?"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Chaplain loses the Clash</u></b></mark></color> while in this pattern, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Systemwide Ban"</u></b></mark></color>\n\nEvery time [SpreadingVoiceThirdPhase] and [EncompassingVoiceThirdPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceThirdPhase]</u></b></mark></color>
   PL: Jeśli na początku tury ma efekt [SpreadingVoiceThirdPhase], zmienia się schemat\ni używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Naprawdę chcesz zepsuć System Sisyphe?’</u></b></mark></color>\n- W tej turze minimalna i maksymalna szybkość +20\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>w tym schemacie Kapelan przegra starcie</u></b></mark></color>,\nw następnej turze schemat zmienia się ponownie i używa <color=#ff6000><mark=#ff000040><b><u>potężnej umiejętności ‘Przymusowe usunięcie’</u></b></mark></color>\n\nPrzy każdej zamianie efektu [SpreadingVoiceThirdPhase]/[EncompassingVoiceThirdPhase]\n<color=#ff6000><mark=#ff000040><b><u>odzyskuje 45 pkt Poczytalności</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [LeaderVoiceThirdPhase] 1</u></b></mark></color>
64. [[mr8] Pasywka wroga [164902] — tekst klimatyczny] 벌받고도 반성을 안 했으면, 심판받아야지. 죽을 만큼 말이야.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164902].flavor
   limit: do 170 znaków
   EN: If getting punished still wasn't enough to make you reflect, then I guess it's time for judgment. Enough to kill you, that is.
   PL: Skoro kara nie nauczyła was skruchy, trzeba was osądzić. Na śmierć.
65. [[mr8] Pasywka wroga [164902] — podsumowanie] [SpreadingVoiceThirdPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '강제 퇴장' 사용
   źródło: Passives_Abnormality-mr8.json :: dataList[id=164902].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [SpreadingVoiceThirdPhase]
   znaczenie tagów: [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: Use a powerful Skill if this unit has [SpreadingVoiceThirdPhase]\nOn Clash Lose in this pattern, use "Systemwide Ban" next turn
   PL: Z efektem [SpreadingVoiceThirdPhase] używa potężnej umiejętności\nPo przegranym starciu w następnej turze używa ‘Przymusowego usunięcia’
66. [[mr8] Pasywka wroga [165002] — nazwa] 피어오르는 죄악
   źródło: Passives_Abnormality-mr8.json :: dataList[id=165002].name
   limit: do 40 znaków
   EN: Sin Aflame
   PL: Wzbierający grzech
67. [[mr8] Pasywka wroga [165002] — opis] 최대 체력이 간수 최대 체력의 1%만큼 증가\n\n수감자 스킬에 의해 서브 타겟으로 지정되었을 때,\n해당 스킬로 받는 피해량 -50%\n\n사망 시,\n- 모든 속성 E.G.O 자원 +1\n- 자신을 가장 마지막에 공격한 수감자의 정신력을 5만큼 회복\n· 해당 수감자에게 [Binding]이 있으면, 대신 10만큼 회복\n· 효과 적용 대상을 판별할 수 없으면, 대신 정신력이 가장 낮은 수감자에게 효과 발동
   źródło: Passives_Abnormality-mr8.json :: dataList[id=165002].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Gain max HP equal to 1% of The Warden's max HP\n\nWhen this unit is sub-targeted by a Sinner's Skill, take -50% damage from the said Skill\n\nUpon defeat:\n- Give 1 E.G.O resource for all Affinities\n- The last Sinner to attack this unit heals 5 SP\n  · If the said Sinner has [Binding], heal 10 SP instead\n  · If the "last Sinner" to attack this unit cannot be determined, above effects activate for the Sinner that has the lowest SP
   PL: Maks. HP rośnie o 1% maks. HP Strażnika Więziennego\n\nGdy umiejętność Grzesznika wskazuje tę jednostkę jako cel poboczny,\nobrażenia otrzymywane od tej umiejętności -50%\n\nPo śmierci:\n- Zasoby E.G.O wszystkich typów +1\n- Grzesznik, który ostatni zaatakował tę jednostkę, odzyskuje 5 pkt Poczytalności\n· Jeśli ma efekt [Binding], odzyskuje zamiast tego 10\n· Jeśli nie da się ustalić celu efektu, działa on na Grzesznika z najniższą Poczytalnością
68. [[mr8] Pasywka wroga [165002] — podsumowanie] 서브 타겟일 때 받는 피해량이 감소\n사망 시, E.G.O 자원 획득, 공격자 정신력 회복\n최대 체력이 간수 최대 체력에 비례하여 증가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=165002].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take less damage when sub-targeted\nOn death, give E.G.O resource; heal attacker's SP\nGain max HP based on The Warden's max HP
   PL: Jako cel poboczny otrzymuje mniejsze obrażenia\nPo śmierci daje zasoby E.G.O i przywraca atakującemu Poczytalność\nMaks. HP rośnie proporcjonalnie do maks. HP Strażnika Więziennego

## [podstawowe] Dymek bojowy: BattleSpeechBubbleDlg
- plik gry: `BattleSpeechBubbleDlg.json`

69. [[podstawowe] Dymek bojowy [battle_special_10817_1] — kwestia] 정당방위예요. 아시죠?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_1].dlg
   limit: do 120 znaków
   EN: We're clear on this being self-defense, right?
   PL: To obrona konieczna. To jasne, prawda?
70. [[podstawowe] Dymek bojowy [battle_special_10817_2_3-03] — kwestia] 더블 다잉.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_2_3-03].dlg
   limit: do 120 znaków
   EN: Double dyeing.
   PL: Podwójne farbowanie.
71. [[podstawowe] Dymek bojowy [battle_special_10817_2_1-04] — kwestia] 타이.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_2_1-04].dlg
   limit: do 120 znaków
   EN: Tie.
   PL: Tie.
72. [[podstawowe] Dymek bojowy [battle_special_10817_2_2-04] — kwestia] 앤 다이.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_2_2-04].dlg
   limit: do 120 znaków
   EN: And dye.
   PL: And dye.
73. [[podstawowe] Dymek bojowy [battle_special_10817_2_3-04] — kwestia] ...세 피니.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_2_3-04].dlg
   limit: do 120 znaków
   EN: ... C'est fini.
   PL: ...C’est fini.
74. [[podstawowe] Dymek bojowy [battle_special_10817_3_1] — kwestia] 좀 밋밋하네요.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_3_1].dlg
   limit: do 120 znaków
   EN: It's kinda flat, isn't it?
   PL: Trochę to mdłe.
75. [[podstawowe] Dymek bojowy [battle_special_10817_3_4] — kwestia] 역시, 가먼트 워싱이 낫네.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10817_3_4].dlg
   limit: do 120 znaków
   EN: Yup, knew it needed a garment wash.
   PL: Jednak lepiej sprać gotową sztukę.
76. [[podstawowe] Dymek bojowy [battle_s3_10817_1_2] — kwestia] 채도를 조금만...
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_10817_1_2].dlg
   limit: do 120 znaków
   EN: Let's kill the saturation...
   PL: Nasycenie odrobinę...
77. [[podstawowe] Dymek bojowy [battle_s3_10817_1_3] — kwestia] 죽이죠.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_10817_1_3].dlg
   limit: do 120 znaków
   EN: ... just a shade down.
   PL: przygasimy.
78. [[podstawowe] Dymek bojowy [battle_s2_40701_1_1-05] — kwestia] 이거냐?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s2_40701_1_1-05].dlg
   limit: do 120 znaków
   EN: This the one you've been hankerin' for?
   PL: O to chodzi?
79. [[podstawowe] Dymek bojowy [battle_s2_40701_1_2-05] — kwestia] 하,
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s2_40701_1_2-05].dlg
   limit: do 120 znaków
   EN: *sigh*
   PL: Ech,
80. [[podstawowe] Dymek bojowy [battle_s2_40701_1_3-05] — kwestia] 배달까지 좀 기다리라니까...!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s2_40701_1_3-05].dlg
   limit: do 120 znaków
   EN: Couldn't you have just waited for the delivery bloke to get there?
   PL: Mówiłem, żeby poczekać na dostawę...!
81. [[podstawowe] Dymek bojowy [battle_s3_40701_1_2] — kwestia] 왜 자꾸 선물이 움직이는 거야?!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_40701_1_2].dlg
   limit: do 120 znaków
   EN: Aagh...! Why's this gift squirmin' about so much?!
   PL: Czemu ten prezent ciągle się rusza?!
82. [[podstawowe] Dymek bojowy [battle_s4_40701_1_1-02] — kwestia] 모두...
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s4_40701_1_1-02].dlg
   limit: do 120 znaków
   EN: Complete and jolly...
   PL: Wszyscy...
83. [[podstawowe] Dymek bojowy [battle_s4_40701_1_2-02] — kwestia] 선물 받아라!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s4_40701_1_2-02].dlg
   limit: do 120 znaków
   EN: GIFT DELIVERY!
   PL: Brać prezenty!
84. [[podstawowe] Dymek bojowy [battle_s3_41101_1_1] — kwestia] 하!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_41101_1_1].dlg
   limit: do 120 znaków
   EN: Hah!
   PL: Ha!
85. [[podstawowe] Dymek bojowy [battle_s3_41101_1_2] — kwestia] 선물은 마음에 드나?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_41101_1_2].dlg
   limit: do 120 znaków
   EN: How do you like this gift?
   PL: Jak się podoba prezent?
86. [[podstawowe] Dymek bojowy [battle_s3_41101_1_1-01] — kwestia] 이런,
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_41101_1_1-01].dlg
   limit: do 120 znaków
   EN: Well, Well...
   PL: No proszę,
87. [[podstawowe] Dymek bojowy [battle_s3_41101_1_2-01] — kwestia] 착한 아이는 아니었나 보군.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_41101_1_2-01].dlg
   limit: do 120 znaków
   EN: Been naughty this year, have you?
   PL: Widać grzecznym dzieckiem się nie było.
88. [[podstawowe] Dymek bojowy [battle_special_41101_1] — kwestia] 손질 끝. 포장하도록.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_41101_1].dlg
   limit: do 120 znaków
   EN: Treatment complete. Now pack it up!
   PL: Obróbka skończona. Pakować.
89. [[podstawowe] Dymek bojowy [battle_special_41101_2] — kwestia] 선물에 하자가 있어서야 되겠나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_41101_2].dlg
   limit: do 120 znaków
   EN: Can't have any defects in a gift, can we?
   PL: Prezent z wadą? Tak być nie może.
90. [[podstawowe] Dymek bojowy [battle_special_41101_3] — kwestia] 불량품이로군.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_41101_3].dlg
   limit: do 120 znaków
   EN: This one's defective.
   PL: Towar wybrakowany.

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror8-extreme
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality_Mirror8-extreme.json`

91. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 모든 공격 대상을 공격함
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [164101] (ulepszenie 1) — nazwa] 가죽 뜯기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164101].levelList[level=1].name
   limit: do 40 znaków
   EN: Flaying
   PL: Zdzieranie skóry
93. [Umiejętność wroga [164101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
94. [Umiejętność wroga [164101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
95. [Umiejętność wroga [164101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
96. [Umiejętność wroga [164101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
97. [Umiejętność wroga [164102] (ulepszenie 1) — nazwa] 육면 제거
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].name
   limit: do 40 znaków
   EN: Fleshing
   PL: Mizdrowanie
98. [Umiejętność wroga [164102] (ulepszenie 1) — opis] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia +10% za każdego żyjącego Wygarbowanego Więźnia</u></b></mark></color> na polu walki\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu
99. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
100. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
101. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
102. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
104. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
105. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność wroga [164102] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164102].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
107. [Umiejętność wroga [164103] (ulepszenie 1) — nazwa] 브레인 태닝
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164103].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Tanning
   PL: Brain Tanning
108. [Umiejętność wroga [164103] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬은 체력이 가장 낮은 아군을 우선으로 지정함\n\n지정한 대상을 공격하지 못했으면, 스킬이 취소됨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164103].levelList[level=1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [164103] (ulepszenie 1) — tekst klimatyczny] 정육된 원피들의 뇌 기름으로 처리하는 무두질. 지하 3층의 비법소스.
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164103].levelList[level=1].flavor
   limit: do 150 znaków
   EN: Tanning treatment technique using the brain fat of the butchered original hides. This is B3F's secret recipe.
   PL: Garbowanie tłuszczem z mózgów oprawionych skór. Sekretny sos z poziomu -3.
110. [Umiejętność wroga [164103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면 아래 효과 적용\n- 대상을 등에 다시 넣음\n- 자신의 최대 체력의 1%만큼 체력 회복\n- 정신력 20 회복\n- 이번 턴과 다음 턴에 [AttackDmgUp] 2 얻음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] If the target is an ally, apply the following effects:\n- Re-insert the target into its back\n- Heal 1% HP\n- Heal 20 SP\n- Gain 2 [AttackDmgUp] this turn and next turn
   PL: [OnSucceedAttack] Jeśli cel jest sojusznikiem, działają poniższe efekty\n- Zarzuca cel z powrotem na plecy\n- Odzyskuje HP równe 1% maks. HP\n- Odzyskuje 20 pkt Poczytalności\n- Zyskuje w tej i następnej turze: [AttackDmgUp] 2
111. [Umiejętność wroga [164104] (ulepszenie 1) — nazwa] 스플리팅
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164104].levelList[level=1].name
   limit: do 40 znaków
   EN: Splitting
   PL: Splitting
112. [Umiejętność wroga [164104] (ulepszenie 1) — opis] [EndBattle] 다음 턴에 무두질된 죄수를 2명까지 소환하고 [B3FreshMob] 부여\n\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n- <color=#ff6000><mark=#ff000040><b><u>아래 조건 만족시 이 효과 비활성화</u></b></mark></color>\n· 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 2개 이상\n· 전장에 생존한 무두질된 죄수가 6명 이상
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164104].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [EndBattle], [B3FreshMob]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [B3FreshMob] = 주름잡히지 않은 가죽 / Uncreased Hide
   EN: [EndBattle] Summon up to 2 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n- <color=#ff6000><mark=#ff000040><b><u>Disable this effect if either of the following conditions is met:</u></b></mark></color>\n· If the Skill Slot using this Skill is a main target of 2+ Attack Skills\n· If there are 6 or more surviving Tanned Prisoners on the field
   PL: [EndBattle] Przyzywa na następną turę do 2 Wygarbowanych Więźniów i nakłada na nich: [B3FreshMob]\n\n- Nie może przyzwać tylu, by na polu walki żyło więcej niż 6 Wygarbowanych Więźniów\n- Za każdego przyzwanego Wygarbowanego Więźnia traci 0,5% maks. HP\n- <color=#ff6000><mark=#ff000040><b><u>Efekt nie działa, gdy spełniony jest jeden z warunków</u></b></mark></color>\n· Slot używający tej umiejętności jest głównym celem co najmniej 2 umiejętności ataku\n· Na polu walki żyje co najmniej 6 Wygarbowanych Więźniów
113. [Umiejętność wroga [164104] (ulepszenie 1) — tekst klimatyczny] 원죄와 원피를 분할하는 작업
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164104].levelList[level=1].flavor
   limit: do 120 znaków
   EN: A treatment process separating the Original Sin from the Original Hide
   PL: Praca polegająca na oddzielaniu grzechu pierworodnego od surowej skóry
114. [Umiejętność wroga [164104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Umiejętność wroga [164105] (ulepszenie 1) — nazwa] 매시브 스플리팅
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164105].levelList[level=1].name
   limit: do 40 znaków
   EN: Massive Splitting
   PL: Massive Splitting
116. [Umiejętność wroga [164105] (ulepszenie 1) — opis] [EndBattle] 다음 턴에 무두질된 죄수를 4명까지 소환하고 [B3FreshMob] 부여\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n\n[StartBattle] 모든 아군에게 다음 턴에 [AttackDmgUp] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164105].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [B3FreshMob], [StartBattle], [AttackDmgUp]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [B3FreshMob] = 주름잡히지 않은 가죽 / Uncreased Hide; [StartBattle] = [전투 시작시] / [Combat Start]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EndBattle] Summon up to 4 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n\n[StartBattle] Apply 1 [AttackDmgUp] next turn on all allies
   PL: [EndBattle] Przyzywa na następną turę do 4 Wygarbowanych Więźniów i nakłada na nich: [B3FreshMob]\n- Nie może przyzwać tylu, by na polu walki żyło więcej niż 6 Wygarbowanych Więźniów\n- Za każdego przyzwanego Wygarbowanego Więźnia traci 0,5% maks. HP\n\n[StartBattle] Nakłada na wszystkich sojuszników na następną turę: [AttackDmgUp] 1
117. [Umiejętność wroga [164105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [164106] (ulepszenie 1) — nazwa] 원죄적 뇌유 텀블링
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].name
   limit: do 70 znaków
   EN: Leather Tumbling in Brain Fat: Original Sin Style
   PL: Tumbling w tłuszczu mózgowym: grzech pierworodny
119. [Umiejętność wroga [164106] (ulepszenie 1) — opis] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[StartBattle] 자신을 제외한 모든 아군에게 [Enhancement] 2 부여\n[WhenUse] 자신의 현재 체력이 최대 체력의 50% 미만이면, 전장에 존재하는 무두질된 죄수 1명당 최종 위력 +1\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [Enhancement], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[StartBattle] Apply 2 [Enhancement] on all other allies\n[WhenUse] If this unit has lower than 50% HP, gain Final Power +1 for every Tanned Prisoner on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia +10% za każdego żyjącego Wygarbowanego Więźnia</u></b></mark></color> na polu walki\n[StartBattle] Nakłada na wszystkich sojuszników poza sobą: [Enhancement] 2\n[WhenUse] Jeśli własne obecne HP jest poniżej 50% maks. HP: moc końcowa +1 za każdego Wygarbowanego Więźnia na polu walki\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu
120. [Umiejętność wroga [164106] (ulepszenie 1) — tekst klimatyczny] 그것의 뇌속에서 죄인의 뇌들이 흔들리고 뒤섞여 뇌유와 함께 무두질된 가죽이 흩뿌려진다
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].flavor
   limit: do 140 znaków
   EN: Within its brain are the brains of sinners, tumbling and mixing as they are tanned by its cerebral fluid.
   PL: W jego mózgu mózgi grzeszników trzęsą się i mieszają, a wraz z tłuszczem mózgowym tryska wygarbowana skóra
121. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność wroga [164106] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164106].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność wroga [164107] (ulepszenie 1) — nazwa] 퍼니싱 버니싱 피니싱
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].name
   limit: do 50 znaków
   EN: Punishing Burnishing Finishing
   PL: Punishing Burnishing Finishing
128. [Umiejętność wroga [164107] (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n\n[EndSkill] 무작위 무두질된 죄수 3명이 대상에게 무작위 스킬을 사용하도록 명령 (흐트러지지 않은 아군 우선)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\n\n[EndSkill] Order 3 random Tanned Prisoners to use random Skills against the target (prioritizes allies that are not Staggered)
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych (także zdolnych do starcia)\n\n[EndSkill] Nakazuje 3 losowym Wygarbowanym Więźniom użyć na celu losowej umiejętności (w pierwszej kolejności nieprzełamanym)
129. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 1 — opis] 피해량 +100%
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +100% damage
   PL: Obrażenia +100%
130. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 10 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 10 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 10
131. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
132. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
133. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Umiejętność wroga [164107] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164107].levelList[level=1].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [164201] (ulepszenie 1) — nazwa] 뇌유 뿌리기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164201].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Fat Spray
   PL: Natrysk tłuszczu mózgowego
136. [Umiejętność wroga [164201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [164201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 2
138. [Umiejętność wroga [164202] (ulepszenie 1) — nazwa] 뇌유 문대기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164202].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Fat Buffing
   PL: Wcieranie tłuszczu mózgowego
139. [Umiejętność wroga [164202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność wroga [164202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 5 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 5
141. [Umiejętność wroga [164202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
142. [Umiejętność wroga [164203] (ulepszenie 1) — nazwa] 속죄적 엠보싱
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164203].levelList[level=1].name
   limit: do 40 znaków
   EN: Expiatory Embossing
   PL: Pokutny embossing
143. [Umiejętność wroga [164203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체 체력을 회복
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] Części i Korpus Nadzorcy odzyskują HP równe 1% maks. HP Nadzorcy
144. [Umiejętność wroga [164203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność wroga [164203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체체력을 회복
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] Części i Korpus Nadzorcy odzyskują HP równe 1% maks. HP Nadzorcy
146. [Umiejętność wroga [164607] (ulepszenie 1) — nazwa] 쾅! 쾅! 콰와앙!
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164607].levelList[level=1].name
   limit: do 40 znaków
   EN: WHUMP! THUMP! KRA-KOOM!
   PL: Bum! Bum! Ku-bum!
147. [Umiejętność wroga [164607] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] 최대 체력의 20%만큼 보호막 얻음\n- 공격 시작 전, 남은 보호막 수치가 이 스킬로 얻은 보호막의 50%당, 마지막 코인 재사용 1회 (최대 2회)\n- 남은 보호막 수치는 보유한 보호막 총량 기준 (제약 등 다른 효과로 얻은 보호막 포함)\n[WhenUse] 메인 타겟의 [Vibration]과 [Sinking]의 합 6당, 최종 위력 +1, 코인 위력 +1 (각각 최대 4)\n[DefeatDuel] 다음 효과가 적용됨\n- 최종 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164607].levelList[level=1].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse], [Vibration], [Sinking], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed\n[StartBattle] Gain Shield equal to 20% of this unit's max HP\nBefore Attack, Reuse the final Coin (remaining Shield HP / 50% of the Shield gained from this Skill) times (max 2 times; rounded down)\n- The remaining Shield is calculated based on the sum of this unit's total Shield HP (including Shield gained from effects such as Adversity)\n\n[WhenUse] Final Power +1 and Coin Power +1 for every 6 ([Vibration] + [Sinking]) on the main target (max 4 each)\n[DefeatDuel] Gain the following effects:\n- Deal -75% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[StartBattle] Zyskuje Tarczę równą 20% maks. HP\n- Przed atakiem za każde 50% pozostałej Tarczy z tej umiejętności ostatnia moneta działa ponownie 1 raz (maks. 2)\n- Pozostała Tarcza to suma wszystkich posiadanych tarcz (także z innych efektów, np. ograniczeń)\n[WhenUse] Za każde 6 pkt sumy [Vibration] i [Sinking] głównego celu: moc końcowa +1, moc monety +1 (maks. po 4)\n[DefeatDuel] Działają efekty:\n- Obrażenia końcowe -75%\n- Obrażenia tej umiejętności nie przełamują celu, a trafienie nie wywołuje efektu [Sinking] celu
148. [Umiejętność wroga [164607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [164607] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] ([UnresolvedFeelings]/3)만큼 [Sinking] 부여 (최대 10)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164607].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [UnresolvedFeelings], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [UnresolvedFeelings] = 다층 레이어 패치워크 / Layered Patchwork; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict ([UnresolvedFeelings] / 3) [Sinking] (max 10)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada efekt [Sinking] o wartości ([UnresolvedFeelings]/3) (maks. 10)
150. [Umiejętność wroga [164607] (ulepszenie 1) — moneta 1, efekt 3 — opis] [ReUseOnSucceedAttack] 대상에게 [ReliefSense]가 없으면, [Wariness] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164607].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [ReliefSense], [Wariness]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [ReliefSense] = 경청에 대한 감사 / Gratitude for Listening; [Wariness] = 경계심 / Guarded Caution
   EN: [ReUseOnSucceedAttack] If target does not have [ReliefSense], inflict 1 [Wariness]
   PL: [ReUseOnSucceedAttack] Jeśli cel nie ma efektu [ReliefSense], nakłada: [Wariness] 1
151. [Umiejętność wroga [164608] (ulepszenie 1) — nazwa] 층 울리기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].name
   limit: do 40 znaków
   EN: Floorwide Echo
   PL: Dudnienie na całe piętro
152. [Umiejętność wroga [164608] (ulepszenie 1) — opis] [CantChangeTarget]\n패닉 상태인 대상을 우선으로 지정\n[ReliefSense]를 보유한 수감자일 경우, 대상 변경 가능\n이 스킬은 대상의 수비 스킬을 발동시키지 않음\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 공격 가중치 +3\n- 메인 타겟의 [ReliefSense] 1당, 증가하는 공격 가중치가 1씩 감소\n[WhenUse] 다음 효과가 적용됨\n- 메인 타겟의 [Vibration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 4)\n- 메인 타겟의 [Wariness] 3당, 합 위력 +1 (최대 3)\n- 피해량 +(대상의 [Wariness] x 10)% (최대 100%, 타겟별로 적용)\n[DefeatDuel] 다음 효과가 적용됨\n- 최종 피해량 -50%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [ReliefSense], [WhenUse], [Vibration], [Sinking], [Wariness], [DefeatDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [ReliefSense] = 경청에 대한 감사 / Gratitude for Listening; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [Wariness] = 경계심 / Guarded Caution; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CantChangeTarget]\nPrioritizes targets that are in Panic\nSinners that have [ReliefSense] can draw this Skill to itself\nThis Skill does not trigger the target's Defense Skill\nCan Clash with this Skill regardless of Speed\n[WhenUse] Gain +3 Atk Weight\n- Reduce Atk Weight gain by 1 for every 1 [ReliefSense] on the main target\n[WhenUse] Gain the following effects:\n- Final Power +1 for every 4 ([Vibration] + [Sinking]) on the main target (max 4)\n- Clash Power +1 for every 3 [Wariness] on the main target (max 3)\n- Deal +([Wariness] on target x 10)% damage (max 100%; calculated separately for each target)\n[DefeatDuel] Gain the following effects:\n- Deal -50% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: [CantChangeTarget]\nNajpierw wyznacza cel w panice\nGrzesznik z efektem [ReliefSense] może zmienić cel\nTa umiejętność nie aktywuje umiejętności obronnych celu\nZ tą umiejętnością można wejść w starcie bez względu na szybkość\n[WhenUse] Waga ataku +3\n- Za każdy punkt [ReliefSense] głównego celu przyrost wagi ataku maleje o 1\n[WhenUse] Działają efekty:\n- Moc końcowa +1 za każde 4 pkt sumy [Vibration] i [Sinking] głównego celu (maks. 4)\n- Siła starcia +1 za każde 3 pkt [Wariness] głównego celu (maks. 3)\n- Obrażenia +([Wariness] celu x 10)% (maks. 100%, liczone dla każdego celu osobno)\n[DefeatDuel] Działają efekty:\n- Obrażenia końcowe -50%\n- Obrażenia tej umiejętności nie przełamują celu, a trafienie nie wywołuje efektu [Sinking] celu
153. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
155. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [UnresolvedFeelings]만큼 [Sinking] 부여 (최대 15)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [UnresolvedFeelings], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [UnresolvedFeelings] = 다층 레이어 패치워크 / Layered Patchwork; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Sinking] equal to [UnresolvedFeelings] (max 15)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada efekt [Sinking] o wartości efektu [UnresolvedFeelings] (maks. 15)
157. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność wroga [164608] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [UnresolvedFeelings]만큼 [Sinking] 부여 (최대 15)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164608].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [164609] (ulepszenie 1) — nazwa] 쾅! 쾅! 콰앙! 콰아아앙!!!
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164609].levelList[level=1].name
   limit: do 50 znaków
   EN: WHUMP! THUMP! KRA-KOOM! BOOM-CRACK!
   PL: Bum! Bum! Ku-bum! Ku-buuum!!!
160. [Umiejętność wroga [164609] (ulepszenie 1) — opis] 이 스킬은 대상의 수비 스킬을 발동시키지 않음\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] 최대 체력의 30%만큼 보호막 얻음\n- 공격 시작 전, 남은 보호막 수치가 이 스킬로 얻은 보호막의 25%당, 마지막 코인 재사용 1회 (최대 3회)\n- 남은 보호막 수치는 보유한 보호막 총량 기준 (제약 등 다른 효과로 얻은 보호막 포함)\n[WhenUse] 다음 효과가 적용됨\n- 메인 타겟의 [Vibration]과 [Sinking]의 합 6당, 최종 위력 +1, 코인 위력 +1 (각각 최대 4)\n- 메인 타겟의 [Wariness] 2당, 합 위력 +1 (최대 5)\n- 피해량 +(대상의 [Wariness] x 10)% (최대 100%, 타겟별로 적용)\n[DefeatDuel] 다음 효과가 적용됨\n- 최종 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164609].levelList[level=1].desc
   limit: do 1160 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse], [Vibration], [Sinking], [Wariness], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [Wariness] = 경계심 / Guarded Caution; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: This Skill does not trigger the target's Defense Skill\nCan Clash with this Skill regardless of Speed\n[StartBattle] Gain Shield equal to 30% of this unit's max HP\n- Before Attack, Reuse the final Coin (remaining Shield HP / 25% of the Shield gained from this Skill) times (max 3 times; rounded down)\n- The remaining Shield is calculated based on the sum of this unit's total Shield HP (including Shield gained from effects such as Adversity)\n[WhenUse] Gain the following effects:\n- Final Power +1 and Coin Power +1 for every 6 ([Vibration] + [Sinking]) on the main target (max 4 each)\n- Clash Power +1 for every 2 [Wariness] on the main target (max 5)\n- Deal +([Wariness] on target x 10)% damage (max 100%; calculated separately for each target)\n[DefeatDuel] Gain the following effects:\n- Deal -75% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: Ta umiejętność nie aktywuje umiejętności obronnych celu\nZ tą umiejętnością można wejść w starcie bez względu na szybkość\n[StartBattle] Zyskuje Tarczę równą 30% maks. HP\n- Przed atakiem za każde 25% pozostałej Tarczy z tej umiejętności ostatnia moneta działa ponownie 1 raz (maks. 3)\n- Pozostała Tarcza to suma wszystkich posiadanych tarcz (także z innych efektów, np. ograniczeń)\n[WhenUse] Działają efekty:\n- Za każde 6 pkt sumy [Vibration] i [Sinking] głównego celu: moc końcowa +1, moc monety +1 (maks. po 4)\n- Siła starcia +1 za każde 2 pkt [Wariness] głównego celu (maks. 5)\n- Obrażenia +([Wariness] celu x 10)% (maks. 100%, liczone dla każdego celu osobno)\n[DefeatDuel] Działają efekty:\n- Obrażenia końcowe -75%\n- Obrażenia tej umiejętności nie przełamują celu, a trafienie nie wywołuje efektu [Sinking] celu
161. [Umiejętność wroga [164609] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164609].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [164609] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] ([UnresolvedFeelings]/2)만큼 [Sinking] 부여 (최대 15)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164609].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [UnresolvedFeelings], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [UnresolvedFeelings] = 다층 레이어 패치워크 / Layered Patchwork; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict ([UnresolvedFeelings] / 2) [Sinking] (max 15)
   PL: [OnSucceedAttack] Nakłada efekt [Sinking] o wartości ([UnresolvedFeelings]/2) (maks. 15)
163. [Umiejętność wroga [164609] (ulepszenie 1) — moneta 1, efekt 3 — opis] [ReUseOnSucceedAttack] 대상에게 [ReliefSense]가 없으면, [Wariness] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164609].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [164306] (ulepszenie 1) — nazwa] 라 주이상스(la jouissance)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].name
   limit: do 40 znaków
   EN: La Jouissance
   PL: La Jouissance
165. [Umiejętność wroga [164306] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>전장의 르루주 고위 스태프 1명당, 정신력 15 회복, 합 위력 +2</u></b></mark></color>\n[WhenUse] 르루주 고위 스태프가 <color=#ff6000><mark=#ff000040><b><u>모두 사망한 상태</u></b></mark></color>이면, 합 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음.</u></b></mark></color> 최종 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [DefeatDuel], [BuffetDream], [EndSkill], [BuffetScruple], [BuffetResolve]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [EndSkill] = [공격 종료시] / [Attack End]; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [BuffetResolve] = 결단 / Decision
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Heal 15 SP and gain Clash Power +2 for every Le Rouge Senior Staff</u></b></mark></color> on the field\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>all Le Rouge Senior Staff are defeated</u></b></mark></color>, Clash Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: Starcie z nią możliwe przy każdej szybkości\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każdą jednostkę Starszy personel Le Rouge na polu walki: odzyskuje 15 pkt Poczytalności, siła starcia +2</u></b></mark></color>\n[WhenUse] Gdy <color=#ff6000><mark=#ff000040><b><u>cały Starszy personel Le Rouge nie żyje</u></b></mark></color>, siła starcia -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [BuffetDream] 1.</u></b></mark></color> Końcowe obrażenia -80%, nie przełamuje celu\n[EndSkill] Zmienia [BuffetScruple] gł. celu w [BuffetResolve]
166. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
170. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 2
171. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Umiejętność wroga [164306] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 3회 발동. 대상의 [Laceration] 횟수 3 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164306].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target 3 times. Target loses 3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (3 razy). [Laceration] celu: licznik -3
174. [Umiejętność wroga [164308] (ulepszenie 1) — nazwa] 르 농뒤페르(le Nom-du-Père)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].name
   limit: do 40 znaków
   EN: Le Nom-du-Père
   PL: Le Nom-du-Père
175. [Umiejętność wroga [164308] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[BuffetRouge]가 있으면</u></b></mark></color>, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 가중치 -2\n[DefeatDuel] 최종 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple] 제거
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [BuffetRouge], [SuperCoin], [WhenUse], [Laceration], [BuffetScruple], [DefeatDuel], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [BuffetRouge]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple], lose 2 Atk Weight</u></b></mark></color>\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove [BuffetScruple] on the main target
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli ma efekt [BuffetRouge]</u></b></mark></color>, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Moc monety +1 za każde 4 pkt [Laceration] głównego celu (maks. 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [BuffetScruple]</u></b></mark></color>, waga ataku -2\n[DefeatDuel] Obrażenia końcowe -80%, nie przełamuje celu\n[EndSkill] Usuwa [BuffetScruple] głównego celu
176. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNail] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 2 [BoneNail]
   PL: [OnSucceedAttack] Nakłada: [BoneNail] 2
178. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [BoneNail]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [BoneNail]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [BoneNail] 1
179. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Umiejętność wroga [164308] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164308].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [164309] (ulepszenie 1) — nazwa] 라 카스트라시옹(la castration)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].name
   limit: do 40 znaków
   EN: La Castration
   PL: La Castration
184. [Umiejętność wroga [164309] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream]이 5 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 코인 위력 -3\n[WhenUse] 메인 타겟의 [Laceration] 6당, 최종 위력 +2 (최대 6)\n[DefeatDuel] 최종 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않고 <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [BuffetDream], [SuperCoin], [BuffetScruple], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed\nCannot be Staggered before using this Skill\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If this unit has fewer than 5 [BuffetDream], convert all Coins on this Skill to [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple]</u></b></mark></color>, Coin Power -3\n[WhenUse] Final Power +2 for every 6 [Laceration] on the main target (max 6)\n[DefeatDuel] Deal -80% final damage, damage dealt by this Skill cannot Stagger the target, <color=#ff6000><mark=#ff000040><b><u>and gain 1 [BuffetDream]</u></b></mark></color>
   PL: Starcie z nią możliwe przy każdej szybkości\nBez przełamania do jej użycia\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gdy [BuffetDream] wynosi mniej niż 5, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gdy gł. cel ma [BuffetScruple]</u></b></mark></color>, moc monety -3\n[WhenUse] Moc końcowa +2 za każde 6 pkt [Laceration] gł. celu (maks. 6)\n[DefeatDuel] Końcowe obrażenia -80%, nie przełamuje celu i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [BuffetDream] 1</u></b></mark></color>
185. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
191. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność wroga [164309] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 2회 발동. 대상의 [Laceration] 횟수 2 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164309].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target 2 times. Target loses 2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (2 razy). [Laceration] celu: licznik -2
193. [Umiejętność wroga [164310] (ulepszenie 1) — nazwa] 르 트레튀네르(le trait unaire)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].name
   limit: do 40 znaków
   EN: Le Trait unaire
   PL: Le Trait unaire
194. [Umiejętność wroga [164310] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] 모든 적이 보유한 <color=#ff6000><mark=#ff000040><b><u>[BoneNail]의 합 5당, 가중치 +1</u></b></mark></color> (최대 4)\n[DefeatDuel] 최종 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DuelCounter], [WhenUse], [Laceration], [BoneNail], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BoneNail] = 라브젝트(l'abject) / L'Abject; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gain +1 Atk Weight for every 5 total sum of [BoneNail] on all enemies</u></b></mark></color> (max 4)\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DuelCounter]\n[WhenUse] Moc monety +1 za każde 4 pkt [Laceration] głównego celu (maks. 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każde 5 pkt sumy [BoneNail] wszystkich wrogów: waga ataku +1</u></b></mark></color> (maks. 4)\n[DefeatDuel] Obrażenia końcowe -80%, obrażenia tej umiejętności nie przełamują celu
195. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 1
199. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 3, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>모든 적의 [BoneNail] 소모</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [BoneNail]
   znaczenie tagów: [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: <color=#ff6000><mark=#ff000040><b><u>Consume [BoneNail] on all enemies</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Zużywa cały efekt [BoneNail] wszystkich wrogów</u></b></mark></color>
201. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량 (소모한 [BoneNail] 수치x 10)%만큼 대상에게 색욕 피해
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Deal Lust damage equal to ([BoneNail] Stack consumed x 10)% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje celowi obrażenia od Żądzy równe (zużyty efekt [BoneNail] x 10)% końcowych obrażeń tej monety
202. [Umiejętność wroga [164310] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 소모한 [BoneNail] 4당, [Laceration] 1 횟수 증가 (최대 5)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164310].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count for every 4 [BoneNail] consumed (max 5)
   PL: [OnSucceedAttack] Za każde 4 pkt zużytego [BoneNail]: licznik [Laceration] +1 (maks. 5)
203. [Umiejętność wroga [164313] (ulepszenie 1) — nazwa] 라 주이상스(la jouissance)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].name
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [164313] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 자신의 정신력 20 감소, 코인 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>. 최종 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [BuffetScruple], [DefeatDuel], [BuffetDream], [EndSkill], [BuffetResolve]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [DefeatDuel] = [합 패배] / [Clash Lose]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [EndSkill] = [공격 종료시] / [Attack End]; [BuffetResolve] = 결단 / Decision
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>the main target has [BuffetScruple]</u></b></mark></color>, lose 20 SP and Coin Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: Starcie z nią możliwe przy każdej szybkości\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gdy gł. cel ma [BuffetScruple]</u></b></mark></color>, traci 20 pkt Poczytalności, moc monety -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [BuffetDream] 1.</u></b></mark></color> Obrażenia końcowe -80%, nie przełamuje celu\n[EndSkill] Zmienia [BuffetScruple] głównego celu w [BuffetResolve]
205. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [164313] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 3회 발동. 대상의 [Laceration] 횟수 3 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164313].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 173 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Umiejętność wroga [164703] (ulepszenie 1) — nazwa] 단죄
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].name
   limit: do 40 znaków
   EN: Condemnation
   PL: Potępienie
214. [Umiejętność wroga [164703] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수만큼 공격 가중치 증가 (최대 2)</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +50%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +3 (최대 12)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 코인 위력 +1\n[DefeatDuel] [Paralysis] 3 얻음, 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Gain +(# of Candle of Retribution on the field) Atk Weight (max 2)</u></b></mark></color>\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +50% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +3 for every Candle of Retribution on the field (max 12)</u></b></mark></color>\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +1\n[DefeatDuel] Gain 3 [Paralysis], deal -70% final damage and damage dealt by this Skill cannot Stagger the target
   PL: Starcie z nią możliwe przy każdej szybkości\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Waga ataku + liczba Świeczników Kary (maks. 2)</u></b></mark></color>\n[WhenUse]\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>szybkość gł. celu wynosi 1</u></b></mark></color>: obrażenia +50%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary: moc końcowa +3 (maks. 12)</u></b></mark></color>\n- Jeśli [ChargeNoir] ma licznik co najmniej 15, zużywa 10 pkt, by zyskać: moc monety +1\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia końcowe -70%, nie przełamuje celu
215. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +1)
216. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +2)
217. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 2 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 2 [Binding]</u></b></mark></color> next turn\n- <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [Binding]</u></b></mark></color> instead to the main target
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada na następną turę: [Binding] 2</u></b></mark></color>\n- Na główny cel <color=#ff6000><mark=#ff000040><b><u>nakłada zamiast tego: [Binding] 4</u></b></mark></color>
219. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 3, efekt 2 — podsumowanie] 다음 턴에 [Binding] 2 부여, 메인 타겟이면 대신 4 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Inflict 2 [Binding] next turn; 4 instead on the main target
   PL: Nakłada na następną turę: [Binding] 2, na główny cel zamiast tego 4
220. [Umiejętność wroga [164703] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164703].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking] and +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +3)
221. [Umiejętność wroga [164704] (ulepszenie 1) — nazwa] 죄악감이 그대를 옥죈다
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].name
   limit: do 50 znaków
   EN: Your sinfulness shall constrict you.
   PL: Poczucie grzechu cię zdusi
222. [Umiejętność wroga [164704] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 형벌 촛대 수만큼 공격 가중치 증가 (최대 4)\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +3 (최대 12)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -6\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 최종 위력 +1, 코인 위력 +1\n[DefeatDuel] [Paralysis] 4 얻음, 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] Gain +(# of Candle of Retribution on the field) Atk Weight (max 4)\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +3 for every Candle of Retribution on the field (max 12)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -6\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +1 and Coin Power +1\n[DefeatDuel] Gain 4 [Paralysis], deal -70% final damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[BeforeAttack] Waga ataku rośnie o liczbę Świeczników Kary na polu walki (maks. 4)\n[WhenUse]\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>szybkość głównego celu wynosi 1</u></b></mark></color>: obrażenia +100%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +3 (maks. 12)</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -6\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 15: zużywa licznik 10, moc końcowa +1, moc monety +1\n[DefeatDuel] Zyskuje: [Paralysis] 4, obrażenia końcowe -70%, obrażenia tej umiejętności nie przełamują celu
223. [Umiejętność wroga [164704] (ulepszenie 1) — tekst klimatyczny] ‘마네킹들은 지저귀고…’
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].flavor
   limit: do 120 znaków
   EN: "Mannequins are singing..."
   PL: ‘Manekiny świergoczą…’
224. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 3 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Binding]</u></b></mark></color> next turn\n- <color=#ff6000><mark=#ff000040><b><u>Inflict 3 [Binding]</u></b></mark></color> instead to main targets
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada na następną turę: [Binding] 1</u></b></mark></color>\n- Na główny cel <color=#ff6000><mark=#ff000040><b><u>nakłada zamiast tego: [Binding] 3</u></b></mark></color>
226. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 1, efekt 2 — podsumowanie] 다음 턴에 [Binding] 1 부여, 메인 타겟이면 대신 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#0].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Inflict 1 [Binding] next turn; 3 instead on the main target
   PL: Nakłada na następną turę: [Binding] 1, na główny cel zamiast tego 3
227. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
228. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 3 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 2, efekt 2 — podsumowanie] 다음 턴에 [Binding] 1 부여, 메인 타겟이면 대신 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#1].coindescs[#1].summary
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2
232. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +2)
234. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [164704] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BlackStigmata] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164704].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackStigmata]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackStigmata] = 죄악감 / Compunction
   EN: [OnSucceedAttack] Inflict 2 [BlackStigmata] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [BlackStigmata] 2
236. [Umiejętność wroga [164705] (ulepszenie 1) — nazwa] 징벌
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].name
   limit: do 40 znaków
   EN: Divine Retribution
   PL: Kara
237. [Umiejętność wroga [164705] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -5\n- 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 4 얻음, 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- If the main target has <color=#ff6000><mark=#ff000040><b><u>1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -5\n- If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 4 [Paralysis], deal -70% final damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[WhenUse]\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>szybkość głównego celu wynosi 1</u></b></mark></color>: obrażenia +100%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -5\n- Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 4, obrażenia końcowe -70%, obrażenia tej umiejętności nie przełamują celu
238. [Umiejętność wroga [164705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Umiejętność wroga [164705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [164705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność wroga [164705] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [164705] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164705].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność wroga [164803] (ulepszenie 1) — nazwa] 심판
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].name
   limit: do 40 znaków
   EN: Judgement
   PL: Sąd
244. [Umiejętność wroga [164803] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionSecondPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -70% final damage, and damage dealt by this Skill cannot Stagger the target
   PL: Starcie z nią możliwe przy każdej szybkości\nGdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] gł. celu to min. 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] gł. celu to min. 5/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>waga ataku +1/+3</u></b></mark></color>\n[WhenUse] Gdy [ChargeNoir] ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia końcowe -70%, nie przełamuje celu
245. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격함</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 3, efekt 3 — opis] 피해량 +(자신의 잃은 체력 비율)% (최대 100%)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: Deal +(missing HP percentage on self)% damage (max 100%)
   PL: Obrażenia +(procent utraconego HP tej jednostki)% (maks. 100%)
250. [Umiejętność wroga [164803] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[ExecutionNailSecondPhase] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164803].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [ExecutionNailSecondPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ExecutionNailSecondPhase] = 망치 못[심판] / Hammernail [Judgment]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [ExecutionNailSecondPhase]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [ExecutionNailSecondPhase] 4</u></b></mark></color>
251. [Umiejętność wroga [164909] (ulepszenie 1) — nazwa] Shift + Delete
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].name
   limit: do 40 znaków
   EN: Shift + Delete
   PL: Shift + Delete
252. [Umiejętność wroga [164909] (ulepszenie 1) — opis] 대상의 수비 스킬을 발동시키지 않음\n대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase] 또는 [GoldenFabricWarderThirdPhase]가 있으면,</u></b></mark></color> 합 위력 -20\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[DefeatDuel] 이번 턴과 다음 턴에 [Vulnerable] 10 얻음, 이 스킬의 피해로 대상이 흐트러지지 않고 체력이 1 미만으로 내려가지 않음\n[EndSkill] 신부가 합에서 패배했으면, <color=#ff6000><mark=#ff000040><b><u>신부가 현재 보유한 보호막이 50%만큼 감소</u></b></mark></color> (최소 0)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [GoldenHideWarderThirdPhase], [GoldenFabricWarderThirdPhase], [DefeatDuel], [Vulnerable], [EndSkill]
   znaczenie tagów: [GoldenHideWarderThirdPhase] = 박동 / Thumping Pulse; [GoldenFabricWarderThirdPhase] = 정지 / Stillness; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Does not trigger the target's Defense Skill\nIf target has <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase] or [GoldenFabricWarderThirdPhase],</u></b></mark></color>, Clash Power -20\nCannot be Staggered before using this Skill\n[DefeatDuel] Gain 10 [Vulnerable] this turn and next turn; damage dealt by this Skill cannot Stagger the target or bring their HP below 1\n[EndSkill] If the Chaplain lost the Clash, <color=#ff6000><mark=#ff000040><b><u>the Chaplain loses 50% of its current Shield</u></b></mark></color> (min 0)
   PL: Ta umiejętność nie uruchamia umiejętności obronnej celu\nJeśli cel <color=#ff6000><mark=#ff000040><b><u>ma efekt [GoldenHideWarderThirdPhase] lub [GoldenFabricWarderThirdPhase],</u></b></mark></color> siła starcia -20\nDo użycia tej umiejętności brak przełamania\n[DefeatDuel] Zyskuje na tę i następną turę: [Vulnerable] 10; nie przełamuje celu i nie zbijają HP poniżej 1\n[EndSkill] Jeśli Kapelan przegrał starcie, <color=#ff6000><mark=#ff000040><b><u>jego obecna Tarcza maleje o 50%</u></b></mark></color> (min. 0)
253. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ExtractCoin]
   znaczenie tagów: [ExtractCoin] = 적출 코인 / Excision Coin
   EN: [ExtractCoin]
   PL: [ExtractCoin]
254. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>현재 체력 50%만큼 고정 피해</u></b></mark></color>를 입힘\n(최소 0)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 50% of target's current HP</u></b></mark></color> (min 0)
   PL: [OnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 50% obecnego HP celu</u></b></mark></color>\n(min. 0)
255. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 2, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>현재 체력 50%만큼 고정 피해</u></b></mark></color>를 입힘\n(최소 0)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 3, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [164909] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>최대 체력 200%만큼 고정 피해</u></b></mark></color>를 입힘
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164909].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 200% of target's max HP</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 200% maks. HP celu</u></b></mark></color>
259. [Umiejętność wroga [164807] (ulepszenie 1) — nazwa] 심판…! 선고…! 단죄…!
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164807].levelList[level=1].name
   limit: do 60 znaków
   EN: Judgment... Sentencing... Condemnation!
   PL: Sąd…! Wyrok…! Potępienie…!
260. [Umiejętność wroga [164807] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderSecondPhase]가 있으면,</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- 최종 위력 -10, 합 위력 -10</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceSecondPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceSecondPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 최종 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164807].levelList[level=1].desc
   limit: do 1100 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [GoldenFabricWarderSecondPhase], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel], [Paralysis], [EndSkill], [Vulnerable]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [GoldenFabricWarderSecondPhase] = 정지 / Stillness; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Final Power -10, Clash Power -10</u></b></mark></color>\n[WhenUse] Consume up to 40 [SpreadingVoiceSecondPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceSecondPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceSecondPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -75% final damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: Starcie z nią możliwe przy każdej szybkości\nNie uruchamia obrony celu\nBez przełamania do jej użycia\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Moc końcowa -10, siła starcia -10</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 40)\n- Moc końcowa +3, obrażenia +50%\n[WhenUse] Obrażenia +(posiadane [SpreadingVoiceSecondPhase])%. Po ataku zużywa cały efekt [SpreadingVoiceSecondPhase]\n- <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu ten efekt nie działa</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 5, obrażenia końcowe -75%, nie przełamuje celu\n[EndSkill]\n- Zyskuje na następną turę: [Vulnerable] 2\n- Kończy tę turę
261. [Umiejętność wroga [164807] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상이 보유한 [ConfessionSecondPhase] 효과를 발동시키고\n전부 소모</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164807].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [ConfessionSecondPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Activate the effects of [ConfessionSecondPhase] on target, then consume them all</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje efekt [ConfessionSecondPhase] celu\ni zużywa go w całości</u></b></mark></color>
262. [Umiejętność wroga [164807] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailSecondPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164807].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Umiejętność wroga [164807] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, [BlackStigmata] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164807].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackStigmata]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackStigmata] = 죄악감 / Compunction
   EN: [OnSucceedAttack] If it is the main target, inflict 3 [BlackStigmata]
   PL: [OnSucceedAttack] Na główny cel nakłada: [BlackStigmata] 3
264. [Umiejętność wroga [164903] (ulepszenie 1) — nazwa] ‘심판’
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].name
   limit: do 40 znaków
   EN: "Judgment."
   PL: “Sąd”
265. [Umiejętność wroga [164903] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 최종 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionThirdPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -75% final damage, and damage dealt by this Skill cannot Stagger the target
   PL: Starcie z nią możliwe przy każdej szybkości\nGdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] gł. celu to min. 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] gł. celu to min. 5/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>waga ataku +1/+3</u></b></mark></color>\n[WhenUse] Gdy [ChargeNoir] ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia końcowe -75%, nie przełamuje celu
266. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격함</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 3, efekt 3 — opis] 피해량 +(자신의 잃은 체력 비율)% (최대 100%)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [164903] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[ExecutionNailThirdPhase] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164903].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [ExecutionNailThirdPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ExecutionNailThirdPhase] = 못[Breakpoint] / Nail [Breakpoint]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [ExecutionNailThirdPhase]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [ExecutionNailThirdPhase] 4</u></b></mark></color>
272. [Umiejętność wroga [164907] (ulepszenie 1) — nazwa] 시지프 시스템을 진짜 망가트리려고?
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].name
   limit: do 70 znaków
   EN: Do you seriously mean to break the Sisyphe System?
   PL: Naprawdę chcesz zepsuć System Sisyphe?
273. [Umiejętność wroga [164907] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] 1당, 피해량 +5%</u></b></mark></color> (대상 별로 판정)\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderThirdPhase]가 있으면,\n- 최종 위력 -10, 합 위력 -10</u></b></mark></color>\n- 이 스킬로 타겟된 모든 대상이 <color=#ff6000><mark=#ff000040><b><u>최대 체력 50%만큼 보호막 얻음.</u></b></mark></color> 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceThirdPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceThirdPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 최종 피해량 -90%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].desc
   limit: do 1430 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [GoldenFabricWarderThirdPhase], [SpreadingVoiceThirdPhase], [ChargeNoir], [DefeatDuel], [Paralysis], [EndSkill], [Vulnerable]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [GoldenFabricWarderThirdPhase] = 정지 / Stillness; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nDeal +5% damage for every [ConfessionThirdPhase] on target (against each target separately)\n<color=#ff6000><mark=#ff000040><b><u>If the main target has 3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderThirdPhase]:\n- Final Power -10\n- Clash Power -10</u></b></mark></color>\n- All targets of this Skill <color=#ff6000><mark=#ff000040><b><u>gain Shield equal to 50% of their max HP, respectively</u></b></mark></color>; Shield gained from this effect is removed from the Sinner's total Shield at Attack End\n[WhenUse] Consume up to 40 [SpreadingVoiceThirdPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceThirdPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceThirdPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -90% final damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: Starcie z nią możliwe przy każdej szybkości\nNie uruchamia obrony celu\nDo użycia tej umiejętności brak przełamania\nZa <color=#ff6000><mark=#ff000040><b><u>każdy punkt efektu [ConfessionThirdPhase] celu: obrażenia +5%</u></b></mark></color> (liczone dla każdego celu osobno)\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [GoldenFabricWarderThirdPhase]:\n- Moc końcowa -10, siła starcia -10</u></b></mark></color>\n- Wszystkie cele tej umiejętności <color=#ff6000><mark=#ff000040><b><u>zyskują Tarczę równą 50% maks. HP.</u></b></mark></color> Po ataku tarcze Grzeszników tracą tyle punktów, ile wynosiła Tarcza zyskana z tego efektu\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 40)\n- Moc końcowa +3, obrażenia +50%\n[WhenUse] Obrażenia +(posiadane [SpreadingVoiceThirdPhase])%. Po ataku zużywa cały efekt [SpreadingVoiceThirdPhase]\n- <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu ten efekt nie działa</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 5, obrażenia końcowe -90%, nie przełamuje celu\n[EndSkill]\n- Zyskuje na następną turę: [Vulnerable] 2\n- Kończy tę turę
274. [Umiejętność wroga [164907] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[VibrationFocusing]으로 [Switch_Vibration]</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [VibrationFocusing], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationFocusing] = 진동 - 보존 / Tremor - Conservation; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Trigger [Switch_Vibration] into [VibrationFocusing]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationFocusing])</u></b></mark></color>
275. [Umiejętność wroga [164907] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상이 보유한 [ConfessionThirdPhase] 효과를 발동시키고\n전부 소모</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [ConfessionThirdPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConfessionThirdPhase] = 〜 / 〜
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Activate the effects of [ConfessionThirdPhase] on target, then consume them all</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje efekt [ConfessionThirdPhase] celu\ni zużywa go w całości</u></b></mark></color>
276. [Umiejętność wroga [164907] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟만 공격</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailThirdPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [164907] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164907].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
278. [Umiejętność wroga [163701] (ulepszenie 1) — nazwa] 돌려줘…
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].name
   limit: do 40 znaków
   EN: Give It Back...
   PL: Oddaj…
279. [Umiejętność wroga [163701] (ulepszenie 1) — opis] 대상이 수비 스킬을 장착했으면 피해량 -90%\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 대상의 [TangleBlackYarn] 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: If target has equipped Defense Skills, deal -90% damage\nClash Power +1 for every [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 5 [TangleBlackYarn] on target (max 2)
   PL: Jeśli cel ma założoną umiejętność obronną: obrażenia -90%\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 5 pkt efektu [TangleBlackYarn] celu: moc bazowa +1 (maks. 2)
280. [Umiejętność wroga [163701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [163701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 2 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 2
282. [Umiejętność wroga [163701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [163701] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163701].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [163702] (ulepszenie 1) — nazwa] 내놔….
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].name
   limit: do 40 znaków
   EN: Hand It Over...
   PL: Dawaj…
285. [Umiejętność wroga [163702] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 합 위력 +1 (최대 8)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nGain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Clash Power +1 for every 3 [TangleBlackYarn] on the main target (max 8)
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] głównego celu: siła starcia +1 (maks. 8)
286. [Umiejętność wroga [163702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [163702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [163702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [163702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 3 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 3
290. [Umiejętność wroga [163702] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상 흐트러짐</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163702].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] If target <color=#ff6000><mark=#ff000040><b><u>has 15+ [TangleBlackYarn], Stagger target</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Gdy [TangleBlackYarn] celu to min. 15, cel zostaje przełamany</u></b></mark></color>
291. [Umiejętność wroga [163703] (ulepszenie 1) — nazwa] 앗아가지마….
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163703].levelList[level=1].name
   limit: do 50 znaków
   EN: Don't Take It Away From Me...
   PL: Nie zabieraj…
292. [Umiejętność wroga [163703] (ulepszenie 1) — opis] 자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163703].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: Gain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 5 [TangleBlackYarn] on the main target (max 2)
   PL: Siła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 5 pkt efektu [TangleBlackYarn] głównego celu: moc bazowa +1 (maks. 2)
293. [Umiejętność wroga [163703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [163703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [163704] (ulepszenie 1) — nazwa] 엉키고 엉킨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].name
   limit: do 40 znaków
   EN: Coiled and Tangled
   PL: Splątane i skłębione
296. [Umiejętność wroga [163704] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 대상의 [TangleBlackYarn] 3당, 합 위력 +1 (최대 8)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nGain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Clash Power +1 for every 3 [TangleBlackYarn] on target (max 8)
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] celu: siła starcia +1 (maks. 8)
297. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +4)
298. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [TangleBlackYarn]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [TangleBlackYarn] 1
300. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [163704] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상 흐트러짐</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163704].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [163705] (ulepszenie 1) — nazwa] 옛것의 몸부림
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrashing of an Elden Being
   PL: Szamotanina pradawnego bytu
307. [Umiejętność wroga [163705] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 -1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 기본 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [TangleBlackYarn]이 15 이상이면, 기본 위력 +3
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nLose Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 3 [TangleBlackYarn] on the main target (max 3)\n[WhenUse] If the main target has 15+ [TangleBlackYarn], Base Power +3
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia -1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] głównego celu: moc bazowa +1 (maks. 3)\n[WhenUse] Jeśli [TangleBlackYarn] głównego celu wynosi co najmniej 15: moc bazowa +3
308. [Umiejętność wroga [163705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [163705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [163705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność wroga [163705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [163705] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상 흐트러짐</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163705].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [163706] (ulepszenie 1) — nazwa] 뒤엉킴
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].name
   limit: do 40 znaków
   EN: Tangling
   PL: Splątanie
314. [Umiejętność wroga [163706] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 -1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 기본 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [TangleBlackYarn]이 15 이상이면, 기본 위력 +3
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].desc
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [163706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [163706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 5 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 5
317. [Umiejętność wroga [163706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [163706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [163707] (ulepszenie 1) — nazwa] 무저갱의 아가리
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].name
   limit: do 40 znaków
   EN: Abyssal Maw
   PL: Paszcza otchłani
320. [Umiejętność wroga [163707] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[StartBattle] 대상의 [TangleBlackYarn] 2당, 기본 위력 +1, 피해량 +10%
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [TangleBlackYarn]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[StartBattle] Base Power +1 and deal +10% damage for every 2 [TangleBlackYarn] on target
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\n[StartBattle] Za każde 2 pkt efektu [TangleBlackYarn] celu: moc bazowa +1, obrażenia +10%
321. [Umiejętność wroga [163707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [TangleBlackYarn]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [TangleBlackYarn] 5
322. [Umiejętność wroga [163707] (ulepszenie 1) — moneta 1, efekt 2 — opis] [DefeatDuelAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn] 10 제거</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuelAttack], [TangleBlackYarn]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [DefeatDuelAttack] <color=#ff6000><mark=#ff000040><b><u>Remove 10 [TangleBlackYarn]</u></b></mark></color> on target
   PL: [DefeatDuelAttack] <color=#ff6000><mark=#ff000040><b><u>Usuwa z celu: [TangleBlackYarn] 10</u></b></mark></color>
323. [Umiejętność wroga [163707] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태</u></b></mark></color>이거나 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 20 이상</u></b></mark></color>이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] If target is <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color> or if target <color=#ff6000><mark=#ff000040><b><u>has 20+ [TangleBlackYarn]</u></b></mark></color>, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli cel jest w <color=#ff6000><mark=#ff000040><b><u>stanie przełamania</u></b></mark></color> lub <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn] celu wynosi co najmniej 20</u></b></mark></color>: ponowne użycie tej monety (1 raz na umiejętność)
324. [Umiejętność wroga [163707] (ulepszenie 1) — moneta 1, efekt 4 — opis] [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상 최대 체력의 150%만큼 고정 피해</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163707].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 150% of target's max HP</u></b></mark></color>
   PL: [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Stałe obrażenia równe 150% maks. HP celu</u></b></mark></color>
325. [Umiejętność wroga [163708] (ulepszenie 1) — nazwa] 씻어내기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163708].levelList[level=1].name
   limit: do 40 znaków
   EN: Cleansing
   PL: Obmycie
326. [Umiejętność wroga [163708] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상의 [TangleBlackYarn] 2당, 기본 위력 +1\n[WinDuel] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]을 모두 제거</u></b></mark></color>하고, 이 스킬을 사용한 부위의 [SickBlackYarn]을 모두 제거\n[DefeatDuel] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]을 모두 제거</u></b></mark></color>하고, 이 스킬을 사용한 부위의 [SickBlackYarn] 절반 감소 (소수점 올림)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163708].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DuelCounter], [WhenUse], [TangleBlackYarn], [WinDuel], [SickBlackYarn], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling; [WinDuel] = [합 승리시] / [Clash Win]; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] Base Power +1 for every 2 [TangleBlackYarn] on target\n[WinDuel] <color=#ff6000><mark=#ff000040><b><u>Remove all [TangleBlackYarn] on target</u></b></mark></color>, then remove all [SickBlackYarn] from the Part that used this Skill\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Remove all [TangleBlackYarn] on target</u></b></mark></color>, then halve the [SickBlackYarn] from the Part that used this Skill (rounded up)
   PL: [DuelCounter]\n[WhenUse] Za każde 2 pkt efektu [TangleBlackYarn] celu: moc bazowa +1\n[WinDuel] <color=#ff6000><mark=#ff000040><b><u>Całkowicie usuwa z celu: [TangleBlackYarn]</u></b></mark></color>, a z części, która użyła tej umiejętności, całkowicie usuwa: [SickBlackYarn]\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Całkowicie usuwa z celu: [TangleBlackYarn]</u></b></mark></color>, a [SickBlackYarn] części, która użyła tej umiejętności, maleje o połowę (z zaokrągleniem w górę)
327. [Umiejętność wroga [163708] (ulepszenie 1) — tekst klimatyczny] 하지만 백화점의 시대에서 옛 시대의 잔재는 씻겨지지 않는다.
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163708].levelList[level=1].flavor
   limit: do 130 znaków
   EN: Alas, the remnants of the elden age cannot be cleansed away in the Age of the Department Store.
   PL: Lecz w epoce domów towarowych osadu dawnych czasów nie da się zmyć.
328. [Umiejętność wroga [163708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [163708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
330. [Umiejętność wroga [164701] (ulepszenie 1) — nazwa] 죄를 범했군…
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164701].levelList[level=1].name
   limit: do 40 znaków
   EN: Thou hast sinned...
   PL: Zgrzeszyłeś…
331. [Umiejętność wroga [164701] (ulepszenie 1) — opis] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, 합 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164701].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field</u></b></mark></color> (max 8)\n- At 10+ [ChargeNoir] Count, Clash Power +1\n[WhenUse] Gain +3 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 10: siła starcia +1\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +3)\n[DefeatDuel] Nie przełamuje celu
332. [Umiejętność wroga [164701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
333. [Umiejętność wroga [164701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Umiejętność wroga [164702] (ulepszenie 1) — nazwa] 뉘우쳐라
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].name
   limit: do 40 znaków
   EN: Atone.
   PL: Pokutuj
335. [Umiejętność wroga [164702] (ulepszenie 1) — opis] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +3 (최대 12)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 5 소모하여 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +3 for every Candle of Retribution on the field</u></b></mark></color> (max 12)\n- At 15+ [ChargeNoir] Count, consume 5 [ChargeNoir] Count to gain Final Power +2\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +3 (maks. 12)</u></b></mark></color>\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 15, zużywa 5 pkt, by zyskać: moc końcowa +2\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n[DefeatDuel] Nie przełamuje celu
336. [Umiejętność wroga [164702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
337. [Umiejętność wroga [164702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Umiejętność wroga [164702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Umiejętność wroga [164702] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164702].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Binding]</u></b></mark></color> next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: <color=#ff6000><mark=#ff000040><b><u>[Binding] 1</u></b></mark></color>
340. [Umiejętność wroga [164805] (ulepszenie 1) — nazwa] 속죄하라
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].name
   limit: do 40 znaków
   EN: Repent.
   PL: Odpokutuj
341. [Umiejętność wroga [164805] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +1, 피해량 +15%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +1, deal +15% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Deal -70% final damage and damage dealt by this Skill cannot Stagger the target
   PL: Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 15)\n- Moc końcowa +1, obrażenia +15%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[DefeatDuel] Końcowe obrażenia -70%, nie przełamuje celu
342. [Umiejętność wroga [164805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MarkingNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MarkingNail] = 못[속죄] / Nail [Penance]
   EN: [OnSucceedAttack] Inflict 1 [MarkingNail]
   PL: [OnSucceedAttack] Nakłada: [MarkingNail] 1
343. [Umiejętność wroga [164805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [164805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [164805] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
346. [Umiejętność wroga [164805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [164806] (ulepszenie 1) — nazwa] 형벌받으라
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].name
   limit: do 40 znaków
   EN: Receive thy punishment.
   PL: Przyjmij karę
348. [Umiejętność wroga [164806] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +2, 피해량 +30%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +2, deal +30% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Deal -70% final damage and damage dealt by this Skill cannot Stagger the target
   PL: Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu to min. 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 15)\n- Moc końcowa +2, obrażenia +30%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[DefeatDuel] Końcowe obrażenia -70%, nie przełamuje celu
349. [Umiejętność wroga [164806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CeremonialNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CeremonialNail] = 못[형벌] / Nail [Punishment]
   EN: [OnSucceedAttack] Inflict 1 [CeremonialNail]
   PL: [OnSucceedAttack] Nakłada: [CeremonialNail] 1
350. [Umiejętność wroga [164806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Umiejętność wroga [164806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [164806] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [164806] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [164905] (ulepszenie 1) — nazwa] ‘속죄하라’
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].name
   limit: do 40 znaków
   EN: "Repent."
   PL: “Odpokutuj”
355. [Umiejętność wroga [164905] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 15 소모\n- 최종 위력 +1, 피해량 +15%\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [SpreadingVoiceThirdPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionThirdPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceThirdPhase]\n- Final Power +1, deal +15% damage\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Deal -70% final damage and damage dealt by this Skill cannot Stagger the target
   PL: Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 15)\n- Moc końcowa +1, obrażenia +15%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n[DefeatDuel] Końcowe obrażenia -70%, nie przełamuje celu
356. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [GoldenNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GoldenNail] = 못[Console] / Nail [Console]
   EN: [OnSucceedAttack] Inflict 1 [GoldenNail]
   PL: [OnSucceedAttack] Nakłada: [GoldenNail] 1
357. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 2
358. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 3
360. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Umiejętność wroga [164905] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164905].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
362. [Umiejętność wroga [164906] (ulepszenie 1) — nazwa] ‘형벌받으라’
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].name
   limit: do 40 znaków
   EN: "Receive thy punishment."
   PL: “Przyjmij karę”
363. [Umiejętność wroga [164906] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 15 소모\n- 최종 위력 +2, 피해량 +30%\n[WhenUse] 자신의 [ChargeNoir] 횟수 6 증가\n[DefeatDuel] 최종 피해량 -70%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [SpreadingVoiceThirdPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionThirdPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceThirdPhase]\n- Final Power +2, deal +30% damage\n[WhenUse] Gain +6 [ChargeNoir] Count\n[DefeatDuel] Deal -70% final damage and damage dealt by this Skill cannot Stagger the target
   PL: Gdy <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu to min. 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 15)\n- Moc końcowa +2, obrażenia +30%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +6)\n[DefeatDuel] Końcowe obrażenia -70%, nie przełamuje celu
364. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] (licznik +2)
366. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] (licznik +3)
368. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [164906] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164906].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [164908] (ulepszenie 1) — nazwa] 강제 퇴장
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164908].levelList[level=1].name
   limit: do 40 znaków
   EN: Systemwide Ban
   PL: Przymusowe usunięcie
371. [Umiejętność wroga [164908] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]을 보유한 수감자</u></b></mark></color>는 속도에 상관없이 <color=#ff6000><mark=#ff000040><b><u>이 스킬과 합을 진행</u></b></mark></color>할 수 있음\n[RestrainingNailThirdPhase]을 보유한 수감자를 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]이 있으면, 합 위력 -25</u></b></mark></color>\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음\n[EndBattle] [SpreadingVoiceThirdPhase] 전부 소모
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164908].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [GoldenHideWarderThirdPhase], [RestrainingNailThirdPhase], [WhenUse], [DefeatDuel], [Vulnerable], [EndBattle], [SpreadingVoiceThirdPhase]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [GoldenHideWarderThirdPhase] = 박동 / Thumping Pulse; [RestrainingNailThirdPhase] = 못[Exception] / Nail [Exception]; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [EndBattle] = [턴 종료 시] / [Turn End]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Sinners that have [GoldenHideWarderThirdPhase] can Clash with this Skill</u></b></mark></color> regardless of Speed\nPrioritizes Sinners that have [RestrainingNailThirdPhase]\nDoes not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has [GoldenHideWarderThirdPhase], Clash Power -25</u></b></mark></color>\n[DefeatDuel] Gain 5 [Vulnerable] next turn\n[EndBattle] Consume all [SpreadingVoiceThirdPhase] on self
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Grzesznik z efektem [GoldenHideWarderThirdPhase]</u></b></mark></color> może <color=#ff6000><mark=#ff000040><b><u>wejść w starcie z tą umiejętnością</u></b></mark></color> bez względu na szybkość\nNajpierw wyznacza Grzesznika z efektem [RestrainingNailThirdPhase]\nNie uruchamia obrony celu\nBez przełamania do jej użycia\n[WhenUse] Gdy cel ma <color=#ff6000><mark=#ff000040><b><u>efekt [GoldenHideWarderThirdPhase]: siła starcia -25</u></b></mark></color>\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 5\n[EndBattle] Zużywa cały efekt [SpreadingVoiceThirdPhase]
372. [Umiejętność wroga [164908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [164908] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상 <color=#ff6000><mark=#ff000040><b><u>최대 체력의 200%만큼 고정 피해</u></b></mark></color>를 입힘
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=164908].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 200% of target's max HP</u></b></mark></color>
   PL: [OnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 200% maks. HP celu</u></b></mark></color>

## [twth] Umiejętności wrogów / Anomalii — Skills_Abnormality-twth
- grupa rozdziału/trybu: `twth` · plik: `Skills_Abnormality-twth.json`

374. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 5, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>이 코인은 모든 대상을 공격</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>
   EN: <color=#ff6000><mark=#ff000040><b><u>This Coin attacks all targets</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Ta moneta atakuje wszystkie cele</u></b></mark></color>
375. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 5, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>이 코인은 모든 대상을 공격</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu10] Umiejętności wrogów / Anomalii — Skills_Abnormality-walpu10
- grupa rozdziału/trybu: `walpu10` · plik: `Skills_Abnormality-walpu10.json`

376. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 3 — opis] - 재사용 시, 이 코인은 모든 공격 대상을 공격함
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: - On Reuse, this Coin attacks all targets of the attack
   PL: - Przy ponownym użyciu ta moneta atakuje wszystkie cele ataku
