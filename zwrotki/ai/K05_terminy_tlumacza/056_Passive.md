# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passive` · elementów: 32

1. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 피해 50% 감소
   źródło: Passive-a1c971.json :: dataList[id=108001].desc
   EN: Unless this unit is Staggered or Part Broken, take -50% damage
   PL: Jeżeli nie jest Przełamana ani nie ma zniszczonej Party, otrzymuje -50% obrażeń

2. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 80% 감소
   źródło: Passive-a1c971.json :: dataList[id=108101].desc
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Sinking] damage
   PL: Jeżeli nie jest Przełamana ani nie ma zniszczonej Party, otrzymuje 80% mniej obrażeń [Sinking]

3. [AI · desc] 공격 종료시 대상을 흐트러짐 상태로 만들거나 처치했다면, 스테이지 시작시 최대 체력의 20%만큼 최대 체력 증가[TabExplain] (최대 100% 증가)
   źródło: Passive-a1c971.json :: dataList[id=9018103].desc
   EN: Attack End: If the target is either Staggered or defeated, raise this unit's max HP by 20% of the max HP at Encounter Start (max +100%)
   PL: Na koniec ataku, jeżeli Przełamała cel albo go pokonała, na początku sceny zwiększa Maks. HP o 20% Maks. HP[TabExplain] (maks. +100%)

4. [AI · desc] 공격 스킬로 적을 흐트러짐 혹은 처치 시, 자신의 체력 50 회복 (본체, 부위 둘 다 회복)
   źródło: Passive-walpu2.json :: dataList[id=814801].desc
   EN: When Staggering or Defeating an enemy with an Attack Skill, this unit heals 50 HP (Both Core and Part)
   PL: Przy Przełamaniu albo pokonaniu wroga Umiejętnością ataku odzyskuje 50 HP (odzyskuje Rdzeń i Party)

5. [AI · desc] 대상이 [SinkingWhite]를 보유하고 있으면, 합 위력 +1\n\n[Sinking]과 모든 [SinkingWhite]의 합이 15 이상인 대상에게 공격 적중시, [SinkingWhite](산나비) 1, [SinkingWhite](죽은나비) 1 부여 (턴당 1회. 집중 전투인 경우, 부위로 판정)\n\n[AlwaysUseEGOPassive2010911]\n\n기본 스킬의 공격 적중 시 대상에게 [Vibration] 2 부여 (스킬당 1회)\n\n이 인격은 [Vibration], [Sinking]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Vibration], [Sinking]을 부여하는 스킬로 취급됨\n\n[WhenUseEGOPassive2010911]\n\n자신의 [BulletLament](위력 + 횟수) 최댓값 +10\n[ReloadLament] 후, 정신력을 10 회복하고 자신의 모든 스킬 슬롯에서 '이상으로 장례는 이상이오'를 제외한 등급이 가장 낮은 기본 공격 스킬 1개를 [Discard] (턴당 2회)\n수비 스킬을 장착한 턴 종료시, 정신력을 10 회복\n턴 종료시 흐트러짐 상태면, 흐트러짐을 해제하고, [ReloadLament] (전투당 1회. 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2010911].desc
   EN: If target has [SinkingWhite], Clash Power +1\n\nOn Hit against targets that have 15+ ([Sinking] + both [SinkingWhite]), inflict 1 [SinkingWhite](The Living) and 1 [SinkingWhite](The Departed) (once per turn; for Focused Encounters, the Part)\n\n[AlwaysUseEGOPassive2010911]\n\nOn Hit, Base Skills inflict 2 [Vibration] on target (once per Skill)\n\nThis Identity counts as an "Identity that inflicts [Vibration] and [Sinking]"\n- This Identity's Base Skills count as "Skills that inflict [Vibration] and [Sinking]"\n\n\n[WhenUseEGOPassive2010911]\n\nMaximum cap +10 for the sum of [BulletLament] Potency and Count\nAfter [ReloadLament]ing, heal 10 SP and [Discard] 1 Base Attack Skill of the lowest rank in all of this unit's Skill Slots (except "Goodbye Now, a Sorrow in You") (2 times per turn)\nTurn End: If this unit had a Defense Skill equipped this turn, heal 10 SP\nTurn End: When Staggered, recover from Stagger, then [ReloadLament] (once per Encounter; excluding forced Staggers)
   PL: Jeżeli cel posiada [SinkingWhite], +1 do Mocy Starcia\n\nPrzy trafieniu atakiem celu, którego suma [Sinking] i wszystkich [SinkingWhite] wynosi 15+, nakłada 1 [SinkingWhite](Żyjącego) i 1 [SinkingWhite](Zmarłego) (1 raz na turę; w walkach skupionych liczone per Część)\n\n[AlwaysUseEGOPassive2010911]\n\nPrzy trafieniu Umiejętności Podstawowe nakładają na cel 2 [Vibration] (1 raz na Umiejętność)\n\nTa Tożsamość liczy się jako „Tożsamość nakładająca [Vibration] i [Sinking]”\n- przez ten efekt Umiejętności Podstawowe tej Tożsamości liczą się jako „Umiejętności nakładające [Vibration] i [Sinking]”\n\n[WhenUseEGOPassive2010911]\n\nMaksymalny limit sumy Siły i Licznika własnych [BulletLament] +10\nPo [ReloadLament] odzyskuje 10 SP i odrzuca przez [Discard] 1 Umiejętność Podstawowego Ataku najniższej rangi ze wszystkich Slotów Umiejętności tej jednostki (z wyjątkiem „Goodbye Now, a Sorrow in You”) (2 razy na turę)\nNa koniec tury: jeżeli jednostka miała w tej turze wyposażoną Umiejętność Obrony, odzyskuje 10 SP\nNa koniec tury: jeżeli jednostka jest Przełamana, usuwa Przełamanie, po czym wykonuje [ReloadLament] (1 raz na walkę; nie licząc wymuszonych Przełamań)

6. [AI · desc] 자신의 공격 중 적이 흐트러짐 상태가 되었으면, 정신력이 가장 낮은 아군 1명의 다음 턴 정신력 회복 효율 +2 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2020111].desc
   EN: If the enemy is Staggered during this unit's attack, apply +2 [MentalSystemResultIncrease_Typo] next turn on the ally that has the least SP (3 times per turn)
   PL: Jeżeli wróg zostaje Przełamany podczas ataku tej jednostki, nakłada +2 [MentalSystemResultIncrease_Typo] następnej tury na sojusznika z najniższym SP (maks. 3 razy na turę)

7. [AI · desc] 공격 종료 시 대상이 흐트러지거나 사망한 경우, 무작위 적 2명의 [Burst] 횟수 1 증가 (턴 당 1회, 중첩 불가, 집중전투인 경우 부위로 판정)
   źródło: Passive_Ego.json :: dataList[id=2020711].desc
   EN: Attack End: If the target is Staggered or defeated, inflict +1 [Burst] Count against 2 random enemies (once per turn; cannot stack; in Focused Encounters, against 2 random Parts)
   PL: Koniec Ataku: jeżeli cel zostaje Przełamany lub pokonany, nakłada +1 Licznika [Burst] na 2 losowych wrogów (1 raz na turę; nie kumuluje się; w walkach skupionych na 2 losowe Części)

8. [AI · summary] 공격 종료 시 대상이 흐트러지거나 사망한 경우, 무작위 적 2명의 [Burst] 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2020711].summary
   EN: Attack End: If the target is Staggered or defeated, inflict +1 [Burst] Count against 2 random enemies
   PL: Koniec Ataku: jeżeli cel zostaje Przełamany lub pokonany, nakłada +1 Licznika [Burst] na 2 losowych wrogów

9. [AI · desc] 턴 시작 시, 자신과 현재 체력 비율이 가장 낮은 아군 1명의 체력을 자신의 최대 체력의 ([CuredFilm] 수치)%만큼 회복\n- 자신의 체력이 최대일 경우, 대신 현재 체력 비율이 가장 낮은 다른 아군 2명의 체력을 회복\n- 회복받는 대상의 체력이 25% 이하거나 흐트러짐 상태면, 이 효과로 회복하는 수치가 1.5배로 증가\n\n턴 종료 시 이번 전투에서 파우스트가 가장 마지막에 사용한 E.G.O 스킬이 명령 : 용해일 경우, [CuredFilm] 효과의 턴 종료 시 감소량이 1로 변경\n- 이 효과는 E.G.O 스킬을 사용한 턴부터 즉시 적용
   źródło: Passive_Ego.json :: dataList[id=2020911].desc
   EN: Turn Start: heal self and 1 ally with the lowest HP percentage by ([CuredFilm] Stack)% of this unit's max HP\n- If this unit is at max HP, heal 2 other allies with the lowest HP percentages instead\n- If the heal-receiving units are at 25% or lower HP, or are Staggered, multiply this effect's healing by 1.5\n\nTurn End: if the last E.G.O Skill Faust used during this Encounter was Command : Meltdown, lose only 1 Stack of [CuredFilm] at Turn End instead\n- This effect activates in the same turn the E.G.O Skill is used
   PL: Na początku tury leczy siebie i 1 sojusznika z najniższym procentem HP o ([CuredFilm] Stos)% Maks. HP tej jednostki\n- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników z najniższym procentem HP\n- jeżeli HP leczonych jednostek wynosi 25% lub mniej albo są Przełamane, mnoży leczenie tego efektu x 1,5\n\nNa koniec tury jeżeli ostatnią Umiejętnością E.G.O użytą przez Faust w tej walce było Rozkaz : Roztopienie, na koniec tury [CuredFilm] traci zamiast tego tylko 1 Stos\n- ten efekt działa już w turze użycia Umiejętności E.G.O

10. [AI · desc] 조작 패널에서 가장 오른쪽의 스킬로 공격하는 대상에게 공격 종료 시 (우울 완전 공명 수X2)만큼 정신력 피해\n(정신력이 없는 대상에게는 우울 속성 피해로 적용)
   źródło: Passive_Ego.json :: dataList[id=2030211].desc
   EN: The target of the rightmost Skill on the Dashboard loses (2 x Gloom A-Reson.) SP at the Skill's Attack End (targets that are Non-SP Units take Gloom damage instead)
   PL: Cel najbardziej prawej Umiejętności na panelu sterowania traci na koniec Ataku tej Umiejętności (2 x Rezonans Absolutny Przygnębienia) SP\n(celami bez SP są jednostki otrzymujące zamiast tego obrażenia Przygnębienia)

11. [AI · name] 밀려오는 우울
   źródło: Passive_Ego.json :: dataList[id=2030211].name
   EN: Wave of Depression
   PL: Fala Przygnębienia

12. [AI · desc] 전투 시작 시 [Charge]을 보유한 무작위 아군의 충전 횟수가 (질투 완전 공명 수/2)만큼 증가
   źródło: Passive_Ego.json :: dataList[id=2030311].desc
   EN: Combat Start: A random ally that has [Charge] gains +(Envy A-Reson. / 2) [Charge] Count
   PL: Początek walki: losowy sojusznik posiadający [Charge] zyskuje +(Rezonans Absolutny Zazdrości / 2) Licznika [Charge]

13. [AI · desc] 자신의 참격 스킬 또는 질투 속성 스킬 종료 시 대상이 사망했으면, 다음 턴에 [Enhancement] 1 얻음 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2030611].desc
   EN: If the target is defeated at this unit's Slash or Envy Affinity Skill End, gain 1 [Enhancement] next turn (once per turn)
   PL: Jeżeli cel ginie na koniec Umiejętności Cięcia lub Grzechu Zazdrości tej jednostki, następnej tury zyskuje 1 [Enhancement] (1 raz na turę)

14. [AI · desc] 전투 중 누적으로 [Charge] 횟수를 10 소모할 때마다, [Charge] 1 얻음\n- 이미 자신의 [Charge] 횟수를 소모하여 [Charge]을 얻고 있다면, 중복되지 않음\n- 자신의 [Charge]당 자신의 [Charge] 횟수를 소모하는 기본 공격 스킬의 피해량 +5% (최대 25%)\n\n로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, 스킬 3이 1개 추가됨
   źródło: Passive_Ego.json :: dataList[id=2030911].desc
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count\n- If this unit already gains [Charge] by consuming [Charge] Count on self, this effect does not stack with that effect\n- This unit's Base Attack Skills that consume [Charge] Count: deal +5% damage for every [Charge] on self (max 25%)\n\nIf this unit is Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 additional Skill 3 use
   PL: zyskuje 1 [Charge] za każde skumulowane zużycie 10 Liczników [Charge]\n- jeżeli ta jednostka już zyskuje [Charge] zużywając własne Liczniki [Charge], ten efekt nie kumuluje się z tamtym\n- Umiejętności Podstawowego Ataku tej jednostki zużywające Liczniki [Charge]: zadają +5% obrażeń za każde własne [Charge] (maks. 25%)\n\nJeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 dodatkowe użycie Umiejętności 3

15. [AI · desc] 질투 속성인 스킬의 피해량 +10%\n- 질투 공명 수 1당, 추가로 해당 스킬의 피해량 +1% (최대 7%)\n\n턴 시작 시 (이번 전투 동안 누적된 자신의 체력 피해(보호막 피해 포함) / 20)만큼 [AttackUp] 얻음 (최대 3)\n\n전투 시작 시 질투 완전 공명을 했으면, 모든 적에게 [NiddleEGO] 1 부여 (집중 전투일 경우, 부위로 판정)
   źródło: Passive_Ego.json :: dataList[id=2031011].desc
   EN: Envy Skills deal +10% damage\n- Said Skills deal +1% more damage for every 1 Envy Reson. (max 7%)\n\nTurn Start: Gain [AttackUp] equal to (cumulative HP damage taken by this unit in this Encounter (including Shield damage) / 20) (max 3)\n\nCombat Start: On Envy A-Reson., inflict 1 [NiddleEGO] to all enemies (in Focused Encounters, all Parts)
   PL: Umiejętności Zazdrości zadają +10% obrażeń\n- te Umiejętności zadają +1% więcej obrażeń za każdy 1 Rezonans Zazdrości (maks. 7%)\n\nNa początku tury zyskuje [AttackUp] równy (skumulowane obrażenia HP otrzymane przez tę jednostkę w tej walce (wliczając obrażenia Tarczy) / 20) (maks. 3)\n\nPoczątek walki: przy Rezonansie Absolutnym Zazdrości nakłada 1 [NiddleEGO] na wszystkich wrogów (w walkach skupionych na wszystkich Częściach)

16. [AI · desc] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 [Disarming] 1 부여 (턴 당 최대 5회)\n\n<style="highlight">흐트러짐 또는 패닉 상태인 적에게 공격 적중 시 다음 턴에 [AttackUp] 1 얻음 (턴 당 3회. 집중 전투인 경우, 본체로 판정)</style>
   źródło: Passive_Ego.json :: dataList[id=2040512].desc
   EN: On Hit, if target has 5+ [Sinking], inflict 1 [Disarming] (5 times per turn)\n\n<style="highlight">On Hit against an enemy in Staggered or Panic states, gain 1 [AttackUp] next turn (3 times per turn; in Focused Encounters, the Core)</style>
   PL: Przy trafieniu jeżeli cel ma 5+ [Sinking], nakłada 1 [Disarming] (maks. 5 razy na turę)\n\n<style="highlight">Przy trafieniu wroga w stanie Przełamania lub Paniki następnej tury zyskuje 1 [AttackUp] (3 razy na turę; w walkach skupionych liczone per Rdzeń)</style>

17. [AI · desc] 공격 스킬 종료 시 적이 흐트러짐 상태가 되었거나 사망했으면, 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2040911].desc
   EN: After using an Attack Skill, if the enemy is Staggered or defeated, gain 1 [CriticalDamageUp] next turn (3 times per turn)
   PL: [OnSucceedAttack] jeżeli cel wpada w Przełamanie lub ginie, następnej tury zyskuje 1 [CriticalDamageUp] (3 razy na turę)

18. [AI · desc] 전투 시작 시 공명이 4 이상 발동하였다면, [AttackUp] 2, [DefenseUp] 2 얻음.\n해당 공명이 질투 공명이었다면, 자신의 조작 패널 양 옆 아군에게도 부여
   źródło: Passive_Ego.json :: dataList[id=2050611].desc
   EN: Combat Start: At 4+ Reson., gain 2 [AttackUp] and 2 [DefenseUp].\nIf the Reson. was an Envy Reson., apply the above effects to the 2 units adjacent to this unit on the Dashboard as well
   PL: Początek walki: przy Rezonansie 4+ zyskuje 2 [AttackUp] i 2 [DefenseUp].\njeżeli ten Rezonans był Rezonansem Zazdrości, nakłada powyższe efekty także na 2 sojuszników sąsiadujących z tą jednostką przy Panelu Sterowania

19. [AI · desc] [AlwaysUseEGOPassive2050911]\n\n기본 스킬의 공격 적중 시 대상에게 [Laceration] 2 부여 (스킬당 1회)\n\n이 인격은 [Laceration], [Breath]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Laceration]과 [Breath]을 부여하는 스킬로 취급됨\n\n[WhenUseEGOPassive]\n\n아군 사망 시 다음 턴에 [AlcoholKimPersonal] 1 얻음\n- 사망한 아군이 검계 소속이면, 대신 [AlcoholKimPersonal] 2 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 있으면, [GhostKimPersonal] 상태가 됨\n- 검계 우두머리 뫼르소면, 추가로 [RootSoupKimPersonal] 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 없으면, 자신의 [GhostKimPersonal], [GrudgePersonal], [RootSoupKimPersonal] 소멸함\n\n[AlcoholKimPersonal]가 있을 때 체력이 0이 되는 피해를 받으면, 자신의 체력을 최대 체력의 ([AlcoholKimPersonal] 수치 x 25)%만큼 회복하고 [AlcoholKimPersonal] 소멸함 (전투당 1회, 인격 패시브 우선 발동)\n- 흐트러짐 상태면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2050911].desc
   EN: [AlwaysUseEGOPassive2050911]\n\nOn Hit with a Base Skill, inflict 2 [Laceration] on target (once per Skill)\n\nThis Identity counts as an "Identity that applies [Laceration] and [Breath]"\n- This Identity's Base Skills count as "Skills that apply [Laceration] and [Breath]"\n\n[WhenUseEGOPassive]\n\nWhen an ally is defeated, gain 1 [AlcoholKimPersonal] next turn\n- If the defeated ally is in Blade Lineage, gain 2 [AlcoholKimPersonal] instead\n\nTurn Start: If this unit has [AlcoholKimPersonal], enter [GhostKimPersonal] state\n- Blade Lineage Mentor Meursault gains [RootSoupKimPersonal] as well when the above effect activates\n\nTurn Start: If this unit does not have [AlcoholKimPersonal], the following effects expire - [GhostKimPersonal], [GrudgePersonal], and [RootSoupKimPersonal]\n\nWhen this unit has [AlcoholKimPersonal]: When this unit takes damage that brings its HP down to 0, heal ([AlcoholKimPersonal] Stack x 25)% HP; then, [AlcoholKimPersonal] expires (once per Encounter; this effect activates after Identity Passives with similar effects)\n- When Staggered, recover from Stagger (excluding forced Staggers)
   PL: [AlwaysUseEGOPassive2050911]\n\nprzy trafieniu Podstawową Umiejętnością Ataku nakłada 2 [Laceration] na cel (1 raz na Umiejętność)\n\nta Tożsamość liczy się jako Tożsamość nakładająca [Laceration] i [Breath]\n- przez ten efekt Podstawowe Umiejętności tej jednostki liczą się jako Umiejętności nakładające [Laceration] i [Breath]\n\n[WhenUseEGOPassive]\n\nprzy pokonaniu sojusznika zyskuje 1 [AlcoholKimPersonal] następnej tury\n- jeżeli pokonany sojusznik należy do Rodu Ostrza, zamiast tego zyskuje 2 [AlcoholKimPersonal]\n\nPoczątek tury: jeżeli ta jednostka ma [AlcoholKimPersonal], wchodzi w stan [GhostKimPersonal]\n- Mentor Rodu Ostrza Meursault zyskuje przy tym dodatkowo [RootSoupKimPersonal]\n\nPoczątek tury: jeżeli ta jednostka nie ma [AlcoholKimPersonal], wygasają następujące efekty: [GhostKimPersonal], [GrudgePersonal] i [RootSoupKimPersonal]\n\njeżeli ta jednostka ma [AlcoholKimPersonal] i otrzymuje obrażenia sprowadzające jej HP do 0, leczy HP równe (Licznik [AlcoholKimPersonal] x 25)% Maks. HP, po czym [AlcoholKimPersonal] wygasa (1 raz na walkę; ten efekt uruchamia się po Pasywach Tożsamości o podobnym działaniu)\n- w stanie Przełamania dochodzi do siebie (poza wymuszonym Przełamaniem)

20. [AI · desc] 턴 종료 시, 영작오 홍루 사용 시 소모되는 E.G.O 자원(나태, 우울, 오만) 중 가장 적게 보유한 E.G.O 자원 1개를 얻음\n\n이번 전투에서 [Cianjing], [SeniorCianjing]이 감소 또는 소모된 수치 1당 피해량 +1% (최대 15%)
   źródło: Passive_Ego.json :: dataList[id=2060911].desc
   EN: Turn End: among the E.G.O resources consumed to use To Remain Oneself Hong Lu(Sloth, Gloom, Pride), gain 1 E.G.O resource of the least-owned Affinity.\n\nDeal +1% damage for every [Cianjing] or [SeniorCianjing] Stack lost or consumed in this Encounter (max 15%)
   PL: Koniec tury: spośród zasobów E.G.O zużywanych przy użyciu To Remain Oneself Hong Lu (Nieczułość, Przygnębienie, Pycha) zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu.\n\nzadaje +1% obrażeń za każde 1 skumulowane zużycie lub utratę [Cianjing] lub [SeniorCianjing] w tej walce (maks. 15%)

21. [AI · desc] 자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n자신의 [DespairKnightEGOMind]가 999면, '눈물로 벼려낸 검' E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n자신을 포함한 아군이 받은 피해만큼 [DespairKnightEGOMind] 얻음 (보호막 피해 포함)\n아군 사망시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n[DespairKnightEGOProtect]를 보유한 아군 사망 시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n\n사망 상태인 아군 2명당 자신의 공격 레벨 +1, 방어 레벨 -1 (최대 5)
   źródło: Passive_Ego.json :: dataList[id=2061111].desc
   EN: This unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nAt 999 [DespairKnightEGOMind], does not consume E.G.O resource when using the "The Sword Sharpened with Tears" E.G.O Skill (both Awakening and Corrosion)\n\nGain [DespairKnightEGOMind] equal to damage taken by allies (including this unit; including Shield damage)\nOn Ally Death, gain 1 [DespairKnightEGOSword] (once per turn)\nWhen an ally that has [DespairKnightEGOProtect] is defeated, gain 1 [DespairKnightEGOSword] (once per turn)\n\nOffense Level +1 and Defense Level -1 for every 2 defeated allies (max 5)
   PL: Odporności tej jednostki na typy ataku wyższe niż 1,5 są korygowane do 1,5 (z wyłączeniem stanu Przełamania)\njeżeli ta jednostka jest Przełamana, otrzymuje -30% obrażeń (w tym wymuszone Przełamanie)\n\nprzy 999 [DespairKnightEGOMind] użycie Umiejętności E.G.O „The Sword Sharpened with Tears” (zarówno Przebudzenia, jak i Korozji) nie zużywa zasobów E.G.O\n\nzyskuje [DespairKnightEGOMind] równe obrażeniom otrzymanym przez sojuszników, wliczając tę jednostkę (wliczając obrażenia Tarczy)\nprzy śmierci sojusznika zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\nprzy pokonaniu sojusznika posiadającego [DespairKnightEGOProtect] zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\n\nPoziom Ataku +1 i Poziom Obrony -1 za każdych 2 pokonanych sojuszników (maks. 5)

22. [AI · desc] 적 처치 시 해당 턴의 (질투 완전 공명 수/2)만큼 충전 횟수 증가
   źródło: Passive_Ego.json :: dataList[id=2070211].desc
   EN: On Enemy Kill, gain +(the turn's Envy A-Reson. / 2) [Charge] Count
   PL: przy pokonaniu wroga zyskuje (Absolutnego Rezonansu Zazdrości w tej turze / 2) Licznika [Charge]

23. [AI · desc] 흐트러짐 상태에서 회복될 때, 최대 체력이 인격의 기본 최대 체력의 15%만큼 증가.\n이후 체력을 현재 최대 체력의 15%만큼 회복. 현재 체력이 현재 최대 체력의 30% 미만인 경우, 대신 25%만큼 회복.\n(스테이지당 최대 3회 발동. 스테이지 종료 시 최대 체력 증가가 해제되며, 해제 시점의 체력 비율에 맞게 현재 체력이 조정됨.)
   źródło: Passive_Ego.json :: dataList[id=2070411].desc
   EN: Raise Max HP equal to 15% of this Identity's base Max HP when recovering from Stagger.\nThen, heal 15% of current Max HP. If this unit has less than 30% of its current Max HP, heal 25% of current Max HP instead (3 times per Encounter. At Encounter End, revert to base Max HP. Current HP value will be adjusted to reflect the HP percentage at the time of Encounter End)
   PL: przy dochodzeniu do siebie z Przełamania Maks. HP tej jednostki rośnie o 15% bazowych Maks. HP Tożsamości.\nnastępnie odzyskuje 15% aktualnych Maks. HP; przy HP niższym niż 30% aktualnych Maks. HP odzyskuje zamiast tego 25%.\n(uruchamia się maks. 3 razy na walkę. na koniec walki Maks. HP wraca do wartości bazowej, a aktualne HP zostaje dostosowane do procentowego HP z chwili zakończenia walki.)

24. [AI · desc] 자신이 [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여\n(소수점 올림, 턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2070911].desc
   EN: On Hit with Skills that apply [Combustion] Potency or 'Unique Burn[TabExplain]', or On Hit with Envy Skills: Inflict additional [Combustion] Potency on target by half of the Skill's total Coins (rounded up; max 3 times per turn)
   PL: przy trafieniu wroga Umiejętnością nakładającą Siłę [Combustion] lub Szczególne Podpalenie[TabExplain] albo Umiejętnością Grzechu Zazdrości, nakłada dodatkowo Siłę [Combustion] równą połowie liczby Monet tej Umiejętności na cel\n(zaokrąglone w górę, 3 razy na turę)

25. [AI · desc] 아군이 스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1 (턴 당 2회 발동)\n- 아군의 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2080811].desc
   EN: Allies gain +1 more [Vibration] Count from Skill or Coin effects (2 times per turn)\n- If the ally's target is in Staggered, Low Morale, or Panic states, gain +2 more instead\n- Effect does not stack with E.G.O Gifts of an identical effect.
   PL: sojusznicy zyskują +1 więcej Licznika [Vibration] z efektów Umiejętności lub Monety (2 razy na turę)\n- jeżeli cel ataku sojusznika jest Przełamany, z Niskim Moral lub w Panice, zamiast tego +2\n- nie kumuluje się z Prezentem E.G.O o identycznym efekcie.

26. [AI · desc] 적이 흐트러짐 상태에 빠질 때마다 아군 중 현재 체력 비율이 가장 낮은 아군 1명이 해당 캐릭터의 최대 체력의 4%만큼 체력을 회복 (턴 당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2090511].desc
   EN: Whenever an enemy is Staggered, the ally with the least HP percentage heals 4% of their Max HP. (Once per turn)
   PL: za każdym Przełamaniem wroga sojusznik z najniższym aktualnym procentem HP odzyskuje HP równe 4% Maks. HP tego sojusznika (1 raz na turę)

27. [AI · desc] [Breath] 위력 또는 횟수를 얻을 때, 자신의 [Breath] 횟수 1 증가 (턴당 2회)\n\n자신이 [PersonalityBreath] 또는 [PersonalityVibration]이면, 기본 공격 가중치가 1이거나 [WideAreaRampage]인 기본 스킬로 가하는 피해량 +10%\n\n공격 종료 시 대상이 흐트러짐 상태거나 사망했으면, 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들에게 나누어 부여 (소수점 올림, 집중 전투면, 부위로 판정)\n- 이 효과는 E.G.O 기프트 거울 촉각 공감각 효과와 중첩되어 발동하지 않음
   źródło: Passive_Ego.json :: dataList[id=2091011].desc
   EN: When this unit gains [Breath] Potency or Count, gain +1 [Breath] Count (2 times per turn)\n\nIf this unit is a [PersonalityBreath] or a [PersonalityVibration], Base Skills that have 1 base Atk Weight or are [WideAreaRampage] deal +10% damage\n\nAt Attack End, if target is Staggered or defeated, randomly inflict 1/3 of [Vibration] Potency on target between other random enemies next turn (rounded up; for Focused Encounters, Parts)\n- This effect does not stack with the effects of the E.G.O Gift "Mirror Tactile Synaesthesia"
   PL: gdy ta jednostka zyskuje Siłę lub Licznik [Breath], zyskuje +1 Licznika [Breath] (2 razy na turę)\n\njeżeli ta jednostka jest [PersonalityBreath] lub [PersonalityVibration], Podstawowe Umiejętności z bazową Wagą Ataku 1 lub typu [WideAreaRampage] zadają +10% obrażeń\n\nna koniec ataku jeżeli cel jest Przełamany lub pokonany, następnej tury rozdziela 1/3 Siły [Vibration] celu między innych losowych wrogów (zaokrąglone w górę; w walkach skupionych per Część)\n- nie kumuluje się z efektami Prezentu E.G.O „Lustrzana Dotykowa Synestezja”

28. [AI · desc] 합 종료 시 호흡 2를 얻음\n흐트러짐 상태가 되면 보호 2를 얻고, 흐트러짐 상태에서 돌아올 때 호흡 5를 얻음
   źródło: Passive_Ego.json :: dataList[id=2110411].desc
   EN: After a clash, gain 2 [Breath]\nWhen staggered, gain 2 [Protection]; when recovering from stagger, gain 5 [Breath]
   PL: po zakończeniu starcia zyskuje 2 [Breath]\ngdy zostaje Przełamana, zyskuje 2 [Protection]; gdy wraca z Przełamania, zyskuje 5 [Breath]

29. [AI · desc] 자신의 공격 종료 시 대상이 흐트러짐 상태가 되었거나 사망하였으면, 오만 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 1종 +1 (턴 당 최대 3회 발동)
   źródło: Passive_Ego.json :: dataList[id=2110611].desc
   EN: Attack End: If the target this unit attacked is Staggered or defeated, gain +1 Pride E.G.O resource and +1 E.G.O resource for 1 other random Affinity (3 times per turn)
   PL: na koniec ataku tej jednostki, jeżeli cel stał się Przełamany lub został pokonany, zyskuje +1 zasobu E.G.O Pychy i +1 zasobu E.G.O 1 losowej innej Afiniczności (uruchamia się maks. 3 razy na turę)

30. [AI · desc] 전투 시작시 흐트러짐, 사기저하, 패닉 상태인 적의 수만큼 모든 적에게 각각 [AttackDown] 1 또는 [DefenseDown] 1 부여. (턴 당 최대 2회)\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2120811].desc
   EN: Combat Start: against all enemies, inflict 1 [AttackDown] or 1 [DefenseDown] to all enemies (# of enemies in Staggered, Low Morale, or Panic states) times. (2 times per turn)\n- Effect does not stack with E.G.O Gifts with the same effect.
   PL: na początku walki nakłada na wszystkich wrogów po 1 [AttackDown] lub 1 [DefenseDown] (tyle razy, ile wynosi liczba wrogów Przełamanych, w Niskim Moralu lub w Panice). (maks. 2 razy na turę)\n- nie kumuluje się z Prezentami E.G.O o tym samym efekcie.

31. [AI · desc] 아래 조건 만족 시 [MlynarWaiting] 얻음\n- 자신의 체력 피해 3 당 1 얻음\n- 자신의 보호막 피해 5 당 1 얻음\n- 본인을 제외한 아군이 흐트러지면, 한 명당 10 얻음\n- 본인을 제외한 아군이 사망하면, 한 명당 20 얻음\n\n턴 시작 시 피해로 인한 흐트러짐 상태일 때, [MlynarWaiting]이 40이면, 해당 턴 동안 모든 내성을 2로 고정하고 자신의 흐트러짐을 해제 (전투당 1회, 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2120911].desc
   EN: Gain [MlynarWaiting] when meeting one of the following conditions:\n- Gain 1 for every 3 HP damage taken\n- Gain 1 for every 5 Shield HP damage taken\n- Gain 10 per Staggered ally when other allies become Staggered\n- Gain 20 per dead ally when other allies are killed\n\nTurn Start: if this unit is Staggered due to damage, and if this unit has 40+ [MlynarWaiting], fix all of this unit's Resistance values to 2 for the turn and recover from Stagger (once per Encounter; excluding forced Staggers)
   PL: zyskuje [MlynarWaiting] przy spełnieniu jednego z poniższych warunków\n- zyskuje 1 za każde 3 otrzymanych obrażeń HP\n- zyskuje 1 za każde 5 otrzymanych obrażeń Tarczy\n- zyskuje 10 za każdego sojusznika innego niż ta jednostka, który zostaje Przełamany\n- zyskuje 20 za każdego sojusznika innego niż ta jednostka, który zostaje pokonany\n\nna początku tury, jeżeli ta jednostka jest Przełamana przez obrażenia i ma 40+ [MlynarWaiting], na czas tej tury ustala wartość wszystkich jej Odporności na 2 i zdejmuje z siebie Przełamanie (1 raz na walkę; z wyłączeniem wymuszonego Przełamania)

32. [AI · name] 4번째 성냥불
   źródło: Passive_Ego.json :: dataList[id=50003].name ; dataList[id=50004].name
   EN: 4th Match Flame
   PL: Płomień Czwartej Zapałki
