# Zwrotka AI K17 — formy Tłumacza w tekstach AI według K17_spojnosc_z_tlumaczem.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K17_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 8

1. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬을 장착한 턴 동안 흐트러지지 않음. '육참' 스킬 합 최종 위력 -36, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].desc
   EN: Turn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n\nAll allies deal +50% more Slash damage\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1; Single-Coin Skill 1 gains Coin Power +3\n\n[Blade Lineage Mentor Meursault Only] Cannot be Staggered for the turn this unit equips "Yield My Flesh". "Yield My Flesh" Skill Final Clash Power -36, "To Claim Their Bones" Skill deals +50% damage
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Przywódca Rodu Ostrza Meursault] Podczas tury, w której wyposażono Umiejętność „Poświęcić ciało”, nie podlega Przełamaniu. Umiejętność „Poświęcić ciało” zyskuje Moc Końcową Starcia -36, Umiejętność „Zmiażdżyć kości” zadaje +50% obrażeń.

2. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -24,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].simpleDesc[abilityID=97202].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -24; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Poświęcić ciało” zyskuje Moc Końcową Starcia -24, „Zmiażdżyć kości” zadaje +50% obrażeń

3. [AI · desc] 턴 시작 시 자신과 동일한 소속 인격이 존재할 경우, 자신을 제외한 동일한 소속 인격 수만큼 [AttackUp]를 얻음 (최대 4).\n\n기술해방연합 소속의 인격의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9420].desc
   EN: Turn Start: units accompanied by other Identities from the same faction as themselves gain [AttackUp] equal to the number of other Identities from the same faction. (max 4)\n\nIdentities from Technology Liberation Alliance gain Clash Power +1.
   PL: Na początku tury, jeżeli istnieją inne Tożsamości tej samej frakcji, zyskuje [AttackUp] równy liczbie pozostałych Tożsamości tej samej frakcji (maks. 4).\n\nTożsamości Sojuszu Wyzwolenia Techniki zyskują Moc Starcia +1.

4. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬 합 최종 위력 -12, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nAll allies deal +50% more Slash damage.\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1. Single-Coin Skill 1 gains Coin Power +3.\n\n[Blade Lineage Mentor Meursault Only] 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Their Bones' Skill deals +50% damage.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Przywódca Rodu Ostrza Meursault] Umiejętność „Poświęcić ciało” zyskuje Moc Końcową Starcia -12, Umiejętność „Zmiażdżyć kości” zadaje +50% obrażeń.

5. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -12,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].simpleDesc[abilityID=20352].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Poświęcić ciało” zyskuje Moc Końcową Starcia -12, „Zmiażdżyć kości” zadaje +50% obrażeń

6. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형 <style="upgradeHighlight">또는 탐식 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">(자신이 보유한 부정적인 효과 수 + 1)</style>만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type <style="upgradeHighlight">or Gluttony Affinity</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">(# of negative effects on self + 1)</style> [AttackUp]. (max <style="upgradeHighlight">4</style>)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Techniki: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Przebicia <style="upgradeHighlight">lub Grzechu Obżarstwa</style>\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Techniki zyskują <style="upgradeHighlight">(liczba posiadanych ujemnych efektów + 1)</style> [AttackUp] (maks. <style="upgradeHighlight">4</style>).

7. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">합 위력 증가 1</style>,(자신이 보유한 부정적인 효과 중 가장 높은 수치의 값 +1)만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to <style="upgradeHighlight">all</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">1 Clash Power Up</style> and (value of highest Stack among negative effects on self + 1) [AttackUp]. (max <style="upgradeHighlight">5</style>)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Techniki: efekt zmienia się i stosuje do <style="upgradeHighlight">wszystkich</style> podstawowych Umiejętności ataku\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Techniki zyskują <style="upgradeHighlight">1 Wzrost Mocy Starcia</style> oraz [AttackUp] w liczbie równej (najwyższa wartość posiadanych ujemnych efektów +1) (maks. <style="upgradeHighlight">5</style>).

8. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 자신이 보유한 부정적인 효과 수만큼 [AttackUp]를 얻음 (최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain (# of negative effects on self) [AttackUp]. (max 3)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Techniki: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Przebicia\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Techniki zyskują [AttackUp] w liczbie równej liczbie posiadanych ujemnych efektów (maks. 3).
