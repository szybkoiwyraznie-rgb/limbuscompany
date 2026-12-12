# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleResultHint` · elementów: 32

1. [AI · content] 수셰프는 처치한 대상으로 '토막난 요리재료'를 얻고, 턴이 끝날 때 이를 먹어 '맛있는거 먹고 힘난다는거예요'를 쌓습니다.\n수치가 쌓일수록 강력한 스킬 '제 시그니쳐인 거예요'가 빨라지고 강해집니다.
   źródło: BattleResultHint-a1c10p1.json :: dataList[id=battleTip_11008_1].content
   EN: Sous Chef gains "Chopped Ingredients" from units she kills. These are consumed at the end of the turn, granting her stacks of "Eat yummies and perk up, you hear?".\n\nThe more she gets the stacks, the stronger and more frequent will her powerful move, "My signature knife work, you hear?", become.
   PL: Zastępca szefa kuchni zdobywa „Pokrojone Składniki” od pokonanych celów. Na koniec tury zjada je, kumulując „Zjadam przysmaki i nabieram sił, słyszysz?”.\nIm więcej stosów, tym silniejsza i częstsza jest jej potężna Umiejętność „Moje sygnaturowe cięcie, słyszysz?”

2. [AI · content] 수셰프는 자신의 가죽 지갑도 재료로 삼기 때문에, 수감자만 지켜서는 요리를 막을 수 없습니다.
   źródło: BattleResultHint-a1c10p1.json :: dataList[id=battleTip_11008_2].content
   EN: Leather Wallets are not an exception when it comes to Sous Chef's ingredient-gathering. You cannot stop her culinary activity by playing defensively.
   PL: Zastępca szefa kuchni traktuje jako składniki również Skórzane Portfele — sama defensywa Grzeszników nie zatrzyma jej gotowania.

3. [AI · content] 수셰프가 아무도 처치하지 못한 턴에는 '배고픈 거예요'가 쌓입니다.\n수치가 3에 도달하면 또 다른 강력한 스킬을 사용하니, 한 번씩은 요리하도록 내버려 두는 것도 방법입니다.
   źródło: BattleResultHint-a1c10p1.json :: dataList[id=battleTip_11008_3].content
   EN: When Sous Chef fails to kill any targets, she will get stacks of "Got an appetite, you hear?". \nAt 3 stacks, she will use <i>another</i> powerful Skill. It may be a good idea to let her continue cooking every once in a while.
   PL: W turze, gdy Zastępca szefa kuchni nie pokona nikogo, kumuluje „Mam apetyt, słyszysz?”.\nPrzy 3 stosach użyje kolejnej potężnej Umiejętności — czasem warto pozwolić jej ugotować

4. [AI · content] 수셰프는 처치한 대상으로 '토막난 요리재료'를 얻고, 턴이 끝날 때 이를 먹어 '맛있는거 먹고 힘난다는거예요'를 쌓습니다.\n수치가 쌓일수록 강력한 스킬 '제 시그니쳐인 거예요'가 빨라지고 강해집니다.
   źródło: BattleResultHint-a1c10p2.json :: dataList[id=battleTip_11033_1].content
   EN: Sous Chef gains "Chopped Ingredients" from units she kills. These are consumed at the end of the turn, granting her stacks of "Eat yummies and perk up, you hear?".\n\nThe more she gets the stacks, the stronger and more frequent will her powerful move, "My signature knife work, you hear?", become.
   PL: Zastępca szefa kuchni zdobywa „Pokrojone Składniki” od pokonanych celów. Na koniec tury zjada je, kumulując „Zjadam przysmaki i nabieram sił, słyszysz?”.\nIm więcej stosów, tym silniejsza i częstsza jest jej potężna Umiejętność „Moje sygnaturowe cięcie, słyszysz?”

5. [AI · content] 수셰프는 자신의 가죽 지갑도 재료로 삼기 때문에, 수감자만 지켜서는 요리를 막을 수 없습니다.
   źródło: BattleResultHint-a1c10p2.json :: dataList[id=battleTip_11033_2].content
   EN: Leather Wallets are not an exception when it comes to Sous Chef's ingredient-gathering. You cannot stop her culinary activity by playing defensively.
   PL: Zastępca szefa kuchni traktuje jako składniki również Skórzane Portfele — sama defensywa Grzeszników nie zatrzyma jej gotowania.

6. [AI · content] 수셰프가 아무도 처치하지 못한 턴에는 '배고픈 거예요'가 쌓입니다.\n수치가 3에 도달하면 또 다른 강력한 스킬을 사용하니, 한 번씩은 요리하도록 내버려 두는 것도 방법입니다.
   źródło: BattleResultHint-a1c10p2.json :: dataList[id=battleTip_11033_3].content
   EN: When Sous Chef fails to kill any targets, she will get stacks of "Got an appetite, you hear?". \nAt 3 stacks, she will use <i>another</i> powerful Skill. It may be a good idea to let her continue cooking every once in a while.
   PL: W turze, gdy Zastępca szefa kuchni nie pokona nikogo, kumuluje „Mam apetyt, słyszysz?”.\nPrzy 3 stosach użyje kolejnej potężnej Umiejętności — czasem warto pozwolić jej ugotować

7. [AI · content] 옛 바다의 검은 실의 스킬 '무저갱의 아가리'는 대상이 흐트러진 상태이거나 뒤엉킴이 20 이상이면 대상에게 즉사급 피해를 입힙니다.\n속도와 관계없이 합을 걸 수 있는 스킬이니 수감자들의 뒤엉킴을 20 아래로 관리하고, 위험할 때는 반드시 합으로 막아내세요.
   źródło: BattleResultHint-a1c10p2.json :: dataList[id=battleTip_11038_3].content
   EN: "Abyssal Maw," Blackthread of the Elden Sea's Skill, deals near-lethal damage if the target is Staggered or has 20+ "Tangling". It can be Clashed against regardless of Speed, so keep "Tangling" Stacks below 20 and always intercept it when a Sinner is at risk.
   PL: „Paszcza Otchłani”, Umiejętność Czarnej Nici Pradawnego Morza, zadaje niemal śmiertelne obrażenia, gdy cel jest przełamany albo ma 20 lub więcej „Splątania”.\nBez względu na Szybkość można ją przejąć Starciem — trzymaj „Splątanie” Grzeszników poniżej 20 i zawsze blokuj ją Starciem, gdy Grzesznik jest zagrożony

8. [AI · content] 시지프 백화점 설계도를 잔느의 포착 스킬로 처치 못하도록 먼저 처치 하는 것이 중요합니다.
   źródło: BattleResultHint-a1c10p3.json :: dataList[id=battleTip_11039_phase1_1].content
   EN: Prioritize taking out the Grand Magasin Sisyphe Blueprints before Jeanne can finish them off with her "Focusing" Skill.
   PL: Ważne jest zniszczenie Schematów Dom Towarowy Sisyphe, zanim Jeanne zdąży ich użyć Umiejętnością „Pojmania”

9. [AI · content] 아비의 명령으로 엄지 제자는 료슈에게 강한 일격을 날릴 수 없습니다.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10903_1].content
   EN: By the command of the Nursefather, the Thumb Apprentice is forbidden from using powerful attacks on Ryōshū.
   PL: Rozkazem Ojca Kciuka Uczeń Kciuka nie może wymierzyć silnego ciosu w Ryōshū.

10. [AI · content] 엄지 제자에게 동일한 수감자로 계속해서 합을 하는 것은 좋지 않습니다.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10903_2].content
   EN: Using the same Sinner to repeatedly Clash against the Thumb Apprentice is not recommended.
   PL: Nie zaleca się wielokrotnego prowadzenia Starć z Uczniem Kciuka tym samym Grzesznikiem.

11. [AI · content] 엄지 제자의 강력한 공격이 들어가기 전에 다른 공격 스킬 먼저 합으로 승리해야 합니다.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10903_3].content
   EN: Make sure to win Clashes against the Thumb Apprentice's other Attack Skills before he unleashes a deadlier Skill.
   PL: Zanim Uczeń Kciuka wyprowadzi potężniejszy atak, trzeba najpierw wygrać Starcia z jego pozostałymi Umiejętnościami ataku.

12. [AI · content] 소지 제자의 강력한 스킬에는 반드시 합을 이길 수 있도록 전략을 준비하세요.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10918_phase1_1].content
   EN: Prepare a strategy that can win Clashes against the Pinky Apprentice's deadlier Skills.
   PL: Przygotuj strategię, która wygra Starcia z zabójczymi Umiejętnościami Ucznia Małego Palca.

13. [AI · content] 약지 제자의 강력한 공격은 합 대신 다른 방법으로 약화시킬 수 있습니다.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10918_phase2_1].content
   EN: Clashing is not the only way to weaken the Ring Apprentice's most dangerous Skill.
   PL: Najgroźniejszą Umiejętność Uczennicy Serdecznego Palca można osłabić także inaczej niż Starciem.

14. [AI · content] 약지 제자의 수비는 출혈을 부여하니 신중하게 공격할 필요가 있습니다.
   źródło: BattleResultHint-a1c9p1.json :: dataList[id=battleTip_10918_phase2_2].content
   EN: The Ring Apprentice's Defense Skill inflicts Bleed—exercise caution when Clashing with it.
   PL: Obrona Uczennicy Serdecznego Palca nakłada Krwawienie — prowadź z nią Starcia ostrożnie.

15. [AI · content] 검지 제자 소라는 지령을 달성하지 못하면 카르마가 증가합니다. 지령의 내용을 확인하고 지령을 수행하지 못하도록 방해해봅시다.
   źródło: BattleResultHint-a1c9p2.json :: dataList[id=battleTip_10930_1].content
   EN: The Index Apprentice Sora gains Karmic Consequence if she fails to fulfill the Prescript. Make sure to check which Prescript she has received and prevent her from executing it.
   PL: Gdy Uczennica Wskaziciela Sora nie zrealizuje Nakazu, zyskuje Karma. Sprawdź treść Nakazu i przeszkadzaj w jego wykonaniu.

16. [AI · content] 료슈가 보유한 버프에는 숨겨진 특수한 효과가 있습니다. 검지 제자의 특정 공격이 지나치게 까다로울 때, 료슈로 대응해봅시다.
   źródło: BattleResultHint-a1c9p2.json :: dataList[id=battleTip_10930_3].content
   EN: Ryōshū's has a hidden, unique effect in this Encounter. If a certain attack used by the Index Apprentice is difficult to overcome, try commanding Ryōshū against her.
   PL: Buff Ryōshū kryje ukryty efekt specjalny. Gdy określony atak Uczennicy Wskaziciela okaże się zbyt trudny, odpowiedz Ryōshū.

17. [AI · content] 약지 아비의 스킬 중 반드시 합을 이겨야 하는 스킬에 집중하는 것이 좋습니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10937_2].content
   EN: It is recommended to focus on the Ring Nursefather's Skills whose Clashes must be won.
   PL: Zaleca się skupienie na Umiejętnościach Ojca Serdecznego Palca, których Starć trzeba wygrać za wszelką cenę.

18. [AI · content] 약지 아비와 제자의 강력한 공격은 합을 진행하기 전에 다른 방법으로 약화시킬 수 있습니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10937_3].content
   EN: The Ring Nursefather and his Apprentice's powerful Skills can be weakened before Clashing.
   PL: Potężne ataki Ojca Serdecznego Palca i jego Ucznia można osłabić jeszcze przed Starciem.

19. [AI · content] `확정된 상대` 스킬에 합이 가능한 수감자를 확인해 적절한 공격을 명령하고, 소지 아비에게 피해를 누적시키세요.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10941_1].content
   EN: Check for Sinners that can Clash against 'Destinated Opponent' Skill with suitable Attack Skills, and build up damage on The Pinky Nursefather.
   PL: Sprawdź, którzy Grzesznicy mogą prowadzić Starcia z Umiejętnością „Gwarantowany Przeciwnik”, wydaj odpowiednie rozkazy ataku i kumuluj obrażenia na Ojcu Małego Palca.

20. [AI · content] 상황에 따라 소지 아비의 어떤 스킬에 먼저 합을 진행할지에 대한 임기응변이 중요합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10941_2].content
   EN: Depending on the situation, it is important to plan impromptu and decide on which of The Pinky Nursefather's Skills should be Clashed first.
   PL: W zależności od sytuacji ważna jest improwizacja: z którą Umiejętnością Ojca Małego Palca prowadzić Starcie najpierw.

21. [AI · content] 엄지 제자가 강력한 스킬을 사용하기 전에 다른 수감자들로 먼저 합을 진행하여 스킬을 약화시키세요.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10942_phase1_1].content
   EN: Use the Sinners to Clash with The Thumb Apprentice's Skills to weaken his powerful Skill.
   PL: Zanim Uczeń Kciuka użyje potężnej Umiejętności, osłabij ją, prowadząc Starcia innymi Grzesznikami.

22. [AI · content] 엄지 제자의 체력을 절반 이하로 감소시켜야 합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10942_phase1_2].content
   EN: Reduce The Thumb Apprentice's HP to below half.
   PL: Trzeba obniżyć HP Ucznia Kciuka poniżej połowy.

23. [AI · content] 엄지 제자가 조력자의 공격을 방해하고 있습니다.\n수감자들로 엄지 제자를 먼저 공략하는 것이 좋습니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10942_phase2_1].content
   EN: The Thumb Apprentice is interfering with the Assist Units' attacks.\nIt is recommended to focus the Sinners' attacks on The Thumb Apprentice first.
   PL: Uczeń Kciuka przeszkadza atakom jednostek wspierających.\nZaleca się najpierw skupić ataki Grzeszników na Uczniu Kciuka.

24. [AI · content] 엄지 아비는 공격을 받을 때 예지안을 소모하여 회피 스킬을 사용합니다.\n조력자를 활용해 예지안을 지속적으로 소모시키는 것이 중요합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10942_phase2_2].content
   EN: When attacked, The Thumb Nursefather consumes her "Eye of Precognition" Stack to evade.\nIt is important to have the non-Sinner ally constantly drain her Eye of Precognition Stack.
   PL: Przy ataku Ojciec Kciuka zużywa stos Oko przewidywania, by użyć Umiejętności uniku.\nWażne jest nieustanne wyczerpywanie Oko przewidywania przez jednostki wspierające.

25. [AI · content] 엄지 아비의 강력한 스킬은 대상을 변경할 수 없습니다.\n해당 스킬은 예지안을 소모할수록 약화되므로, 스킬 발동 전에 예지안을 최대한 소모시키는 것이 중요합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10942_phase2_3].content
   EN: You cannot redirect The Thumb Nursefather's powerful Skill.\nMake sure to drain her Eye of Precognition as much as possible before the Skill is activated; the fewer Eye of Precognition Stacks she has, the weaker the Skill becomes.
   PL: Potężnej Umiejętności Ojca Kciuka nie można przekierować.\nOsłabia się wraz ze zużywaniem Oko przewidywania — wyczerpij je maksymalnie przed aktywacją Umiejętności

26. [AI · content] 공격 해충[바퀴]가 많이 누적되었다면 바퀴 황제의 `황제의 포식` 스킬에 피격되어 수치를 낮출 수도 있습니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10945_2].content
   EN: "Hurting Pest [Roaches]" Stacks can be lowered by letting The Roach Emperor's "Emperor's Devouring" Skill hit you.
   PL: Stosy „Raniącego Szkodnika [Karaluchy]” można obniżyć, przyjmując trafienie Umiejętnością Cesarza Karaluchów „Cesarskie pożarcie”

27. [AI · content] 전투 상황에서 아군이 유리하면 소지 아비는 공격적으로,\n아군이 불리하면 방어적으로 행동합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10948_1].content
   EN: The Pinky Nursefather will go on the offensive if you have the advantage, and will go on the defensive if she has the advantage.
   PL: Gdy sojusznicy mają przewagę, Ojciec Małego Palca działa ofensywnie,\na gdy jest im trudno — defensywnie.

28. [AI · content] 소지 아비의 공격을 견딜 수 있는 전략을 세우고, 꾸준히 피해를 누적시키세요.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10948_2].content
   EN: Strategize around surviving The Pinky Nursefather's attacks and slowly chip away at her health.
   PL: Zbuduj strategię przetrwania ataków Ojca Małego Palca i cierpliwie kumuluj obrażenia.

29. [AI · content] 검지 제자와 소지 제자를 쓰러뜨리기 전에 뫼르소와 오티스가 먼저 사망하지 않도록 주의해야 합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10949_1].content
   EN: Focus on ensuring that Meursault and Outis survive the fight, rather than defeating Sora and Ren, the two Apprentices.
   PL: Uważaj, by Meursault i Outis nie zginęli pierwsi, zanim upadną Uczennica Wskaziciela i Uczeń Małego Palca.

30. [AI · content] 료슈는 매 턴마다 검지 제자 또는 소지 제자 중 한 명을 공격합니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10949_2].content
   EN: Every turn, Ryōshū will attack one of the two enemies—The Index Apprentice or The Pinky Apprentice.
   PL: W każdej turze Ryōshū atakuje jednego z dwóch wrogów: Uczennicę Wskaziciela albo Ucznia Małego Palca.

31. [AI · content] 검지 아비는 지령 실패 시, 카르마를 얻습니다. 카르마가 증가할수록 검지 아비의 합 위력을 포함한 전반적인 능력이 약화됩니다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10950_1].content
   EN: The Index Nursefather gains Karmic Consequence when he fails to carry out his Prescripts.\nRaising his Karmic Consequence Stack weakens his various stats, including his Clash Power.
   PL: Gdy Ojciec Wskaziciela zawiedzie w wykonywaniu Nakazów, zyskuje Karma. Im więcej Karmy, tym słabsze jego ogólne zdolności, w tym Moc Starcia.

32. [AI · content] 검지 아비가 체력이 낮을 때 사용하는 강력한 스킬은 위력이 매우 높습니다. 이때 료슈의 기본 E.G.O인 '삼라염상'으로 맞서봅시다.
   źródło: BattleResultHint-a1c9p3.json :: dataList[id=battleTip_10950_3].content
   EN: At low HP, The Index Nursefather uses a powerful Skill with a very high Power.\nRyōshū's Base E.G.O., "Forest for the Flames" may be effective against this attack.
   PL: Potężna Umiejętność używana przez Ojca Wskaziciela przy niskim HP ma bardzo wysoką Moc. Spróbuj przeciwstawić jej bazowe E.G.O Ryōshū — „Las dla Płomieni”
