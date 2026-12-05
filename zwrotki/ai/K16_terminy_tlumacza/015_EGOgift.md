# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 271

1. [AI · desc] 타격 스킬의 피해량 +10%\n\n타격 스킬 마지막 코인 적중 시, 적에게 [Vibration] 위력 2 부여. (턴 당 1회)
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].desc
   EN: Blunt Skills deal +10% damage\n\nFinal Coin of Blunt Skills inflict 2 [Vibration] Potency On Hit. (once per turn)
   PL: Umiejętności Uderzenia zadają +10% obrażeń\n\nOstatnia moneta Umiejętności Uderzenia nakłada na wroga Moc [Vibration] 2. (1 raz na turę)

2. [AI · simpleDesc] 타격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].simpleDesc[abilityID=9706].simpleDesc
   EN: Blunt Skills deal +10% damage
   PL: Umiejętności Uderzenia zadają +10% obrażeń

3. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)로 적에게 피해를 입힐 때, 가하는 피해량 +10%.\n\n해당 스킬로 적에게 이번 턴 동안 처음으로 [VibrationExplosion]을 적용하였다면, 다음 턴에 [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9721].desc
   EN: When dealing damage to an enemy with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency, Count, or Unique Tremor, deal +10% damage.\n\nIf the Skill triggered [VibrationExplosion] on the enemy for the first time this turn, inflict +2 [Vibration] Count next turn (once per turn)
   PL: Gdy Umiejętność ataku (poza Umiejętnościami E.G.O) nakładająca Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zadaje wrogowi obrażenia, zadaje +10% obrażeń.\n\nJeżeli ta Umiejętność po raz pierwszy w tej turze wywoła [VibrationExplosion] na wrogu, nakłada w następnej turze +2 Licznika [Vibration] (1 raz na turę).

4. [AI · desc] 턴 종료 시, 속도가 제일 빠른 적 1명에게 다음 턴에 [Binding] 1 부여 (환상체일 경우, 부위 하나).\n\n대상이 [Vibration] 또는 특수 진동을 보유한 경우, 효과가 강화되어 [Binding] 2 부여.\n\n아군이 [Binding]을 보유한 대상을 공격할 때, 가하는 피해량 +(5 + [[Binding] 수치x2.5])% (최대 15%).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9723].desc
   EN: Turn End: Inflict 1 [Binding] to the fastest enemy next turn. (for Abnormalities, a Part)\n\nIf the target has [Vibration] or 'Unique Tremor', inflict 2 [Binding] instead.\n\nWhen an ally attacks targets with [Binding], deal +(5 + (2.5 x [Binding] value)) more damage. (max 15%)
   PL: Na koniec tury nakłada w następnej turze 1 [Binding] na najszybszego wroga (w przypadku Anomalii — jedna Partia).\n\nJeżeli cel ma [Vibration] lub 'Szczególne Drżenie', zamiast tego nakłada 2 [Binding].\n\nGdy sojusznik atakuje cel z [Binding], zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń (maks. 15%).

5. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 3명에게 (9-현재 속도)만큼 [Vibration] 위력 부여 (최소 3).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적을 대상으로 가하는 피해량 +10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9724].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency to 3 enemies with the slowest Speed. (min. 3)\n\nDeal +10% damage against targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada Moc [Vibration] równą (9-bieżąca Szybkość) na 3 wrogów z najniższą Szybkością (min. 3).\n\nZadaje +10% obrażeń celom z 12+ Moc [Vibration] lub 'Szczególne Drżenie' na początku tury.

6. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 높은 적 1명에게 (9-현재 속도)만큼 [Vibration] 위력(최소 3)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적에게 받는 피해량 -10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9725].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part)\n\nTake -10% damage from targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada (9-bieżąca Szybkość) Moc [Vibration] (min. 3) i tyle samo Licznika [Vibration], ile wynosi połowa tej wartości (zaokrąglone w górę; w przypadku Anomalii — jedna Partia) na 1 wroga z najwyższą Szybkością.\n\nOtrzymuje -10% obrażeń od celów z 12+ Moc [Vibration] lub 'Szczególne Drżenie' na początku tury.

7. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)을 보유한 아군이 적과 합하여 승리 시, [Vibration] 위력 2, [Vibration] 횟수 2 부여 (턴 당 2회).\n\n유로지비 소속 인격일 경우 효과가 강화되어, [Vibration] 위력 3, [Vibration] 횟수 3 부여 (턴 당 3회)\n\n해당 인격이 자신보다 공격 레벨이 높은 적과 합 진행 시 합 위력 +2, 합하여 승리 시 가하는 피해량 +20%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].desc
   EN: When an ally with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency, Count, or 'Unique Tremor' wins a Clash, inflict 2 [Vibration] Potency and +2 [Vibration] Count. (2 times per turn)\n\nYurodivy Identities: inflict 3 [Vibration] Potency and +3 [Vibration] Count instead (3 times per turn)\n\nIf the affected Identity Clashes against targets with higher Offense Levels, Clash Power +2; deal +20% damage when attacking after winning the Clash.
   PL: Gdy sojusznik z Umiejętnością ataku (poza Umiejętnościami E.G.O) nakładającą Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' wygrywa starcie z wrogiem, nakłada 2 Moc [Vibration] i +2 Licznika [Vibration] (2 razy na turę).\n\nTożsamości Jurodiwych: efekt jest wzmocniony i nakładają 3 Moc [Vibration] i +3 Licznika [Vibration] (3 razy na turę).\n\nGdy ta Tożsamość prowadzi starcie z wrogiem o wyższym Poziomie Ataku, zyskuje Moc Starcia +2, a gdy atakuje po wygranej w starciu, zadaje +20% obrażeń.

8. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 공격 스킬(E.G.O 스킬 포함)을 사용하여 적을 [Switch_Vibration] 또는 [FusionVibration] 상태로 만들 경우, 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용(다른 유형으로 변환되는 경우에만 적용)되고 다음 턴에 [DefenseDown] 5를 부여 (턴 당 1회).\n\n턴 시작 시, 속도가 제일 낮은 적 3명에게 (12-현재 속도)만큼 [Vibration] 위력 부여 (최소 6, 웨이브 당 최대 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' triggers [Switch_Vibration] or [FusionVibration] on an enemy with Attack Skills(Including E.G.O Skills): multiply the [Vibration] Potency and Count by 1.5(only when actually Converting them into different 'Tremor' types) and inflict 5 [DefenseDown] next turn. (once per turn)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) to 3 enemies with the slowest Speed. (once per wave)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' wywoła Umiejętnością ataku (łącznie z Umiejętnościami E.G.O) [Switch_Vibration] lub [FusionVibration] na wrogu, przekształcane wartości Moc [Vibration] i Licznik [Vibration] są mnożone x 1.5 (działa wyłącznie przy przekształceniu w inny typ „Drżenia”) i nakłada w następnej turze 5 [DefenseDown] (1 raz na turę).\n\nNa początku tury nakłada (12-bieżąca Szybkość) Moc [Vibration] (min. 6) na 3 wrogów z najniższą Szybkością (do 1 razy na falę).

9. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 자신보다 속도가 2 이상 느린 적에게 피해를 입힐 때 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 25)%, 피해를 입힐 때마다 [DefenseDown] 2 부여 (최대 6).\n\n턴 시작 시, 속도가 제일 높은 적 1명에게 (12-현재 속도)만큼 [Vibration] 위력(최소 6)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나, 웨이브 당 최대 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9729].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' deals damage to a slower enemy with 2+ Speed difference between them: deal +([Vibration] Potency on target, max 25)% damage and inflict 2 [DefenseDown] every time the ally deals damage (max 6)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) and (12 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part; once per wave)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zadaje obrażenia wrogowi o co najmniej 2 Szybkości wolniejszemu od siebie, zadaje +(Moc [Vibration] celu, maks. 25)% obrażeń i nakłada 2 [DefenseDown] za każdym razem, gdy zadaje obrażenia (maks. 6).\n\nNa początku tury nakłada (12-bieżąca Szybkość) Moc [Vibration] (min. 6) i połowę tej wartości Licznika [Vibration] (zaokrąglone w górę; w przypadku Anomalii — jedna Partia; do 1 razy na falę) na 1 wroga z najwyższą Szybkością.

10. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n유로지비 소속 인격일 경우 효과가 강화되어 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합, 최대 100)%.\n\n유로지비 소속 인격이 턴 시작 시, 자신의 [Vibration] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9730].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nYurodivy Identities: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage. (max 100%)\n\nYurodivy Identities: gain +3 [Vibration] Count at Turn Start.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nTożsamości Jurodiwych: efekt jest wzmocniony i Umiejętność 3 zyskuje Moc Monet +2, zadając +(25 + suma Mocy [Vibration] i Licznika [Vibration] celu, maks. 100)% obrażeń.\n\nTożsamości Jurodiwych: na początku tury zyskują +3 Licznika [Vibration].

11. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 합을 진행할 때, 자신보다 속도가 2 이상 높은 적과 진행할 경우 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 50)%.\n\n 턴 시작 시, 속도가 제일 느린 아군 셋이 속도가 느린 순으로 [AttackUp] 5, [AttackUp] 3, [AttackUp] 2를 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9731].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' Clashes against a faster enemy with 2+ Speed difference: Clash Power +2 and deal +([Vibration] Potency on target)% damage. (max 50%)\n\nTurn Start: from slowest to fastest, the 3 slowest allies gain 5 [AttackUp], 3 [AttackUp], and 2 [AttackUp] respectively.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' prowadzi starcie z wrogiem szybszym o co najmniej 2 Szybkości, zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu, maks. 50)% obrażeń.\n\nNa początku tury trzej najwolniejsi sojusznicy, od najwolniejszego do najszybszego, zyskują kolejno 5 [AttackUp], 3 [AttackUp] i 2 [AttackUp].

12. [AI · desc] [1번 편성 전용 효과]\n\n매 턴마다 [Enhancement] 2, [Vulnerable] 1 얻음\n\n메인 공격 대상의 방어 레벨이 감소한 상태면, 공격 전에 [Breath] 5 얻음\n\n오만 관통 스킬의 피해량 +(50/코인 수)%. (E.G.O 포함)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].desc
   EN: [Effect applies only to #1 Deployed Identity]\n\nGain 2 [Enhancement] and 1 [Vulnerable] every turn\n\nIf the main target currently has a reduced Defense Level, gain 5 [Breath] before attack\n\nPride Pierce Skills deal +(50 / # of Coins)% damage (including E.G.O)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nW każdej turze zyskuje 2 [Enhancement] i 1 [Vulnerable]\n\nJeżeli główny cel ma obniżony Poziom Obrony, zyskuje 5 [Breath] przed atakiem\n\nUmiejętności Przebicia Pychy zadają +(50/liczba monet)% obrażeń. (łącznie z E.G.O)

13. [AI · simpleDesc] 관통 스킬의 피해량이 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].simpleDesc[abilityID=97672].simpleDesc
   EN: Pierce Skills deal more damage
   PL: Umiejętności Przebicia zadają więcej obrażeń

14. [AI · desc] 적의 관통 내성이 1.5 이하인 경우, 관통 내성 +0.3
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9768].desc
   EN: If the target has 1.5 or lower Pierce Resistance, Pierce Resistance +0.3
   PL: Jeżeli odporność celu na Przebicie wynosi 1.5 lub mniej, Odporność na Przebicie +0.3

15. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 기본 공격 스킬로 적과 합 승리 시, [Combustion] 위력 2 부여 (인격 별로 턴 당 2회).\n\n[Combustion] 횟수를 부여하는 기본 공격 스킬로 적과 합 승리 시, 대상의 [Combustion] 횟수 2 증가. (적 별로 턴 당 3회)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 기본 공격 스킬이 각 스킬의 보유량만큼 공격 레벨이 증가 (최대 3).\n- 해당 스킬의 보유량이 3개 이상인 경우, 공격 레벨이 2만큼 추가로 증가.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9772].desc
   EN: On Clash Win with a Base Attack Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 2 [Combustion] Potency (2 times per turn per Identity)\n\nOn Clash Win with a Base Attack Skill that inflicts [Combustion] Count, inflict +2 [Combustion] Count (3 times per turn per enemy)\n\nBase Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': each Skill gains Offense Level equal to the number of copies of each Skill(max 3).\n- If a Skill has 3+ copies, gain 2 additional Offense Level.
   PL: Gdy Podstawowa Umiejętność ataku nakładająca Moc [Combustion] lub 'Szczególne Oparzenie' wygra starcie z wrogiem, nakłada 2 Moc [Combustion] (2 razy na turę na Tożsamość).\n\nGdy Podstawowa Umiejętność ataku nakładająca Licznik [Combustion] wygra starcie z wrogiem, zwiększa Licznik [Combustion] celu o 2. (3 razy na turę na wroga)\n\nPodstawowe Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub 'Szczególne Oparzenie' zyskują Poziom Ataku równy liczbie posiadanych Umiejętności (maks. 3).\n- Jeżeli dana Umiejętność ma 3 lub więcej, Poziom Ataku rośnie dodatkowo o 2.

16. [AI · desc] [Combustion] 횟수를 부여하는 기본 공격 스킬의 피해량 +20%, [Combustion] 횟수 부여량 +1. 해당 스킬을 사용하여 [Combustion] 또는 특수 화상을 보유한 적에게 적중 시, [DefenseDown] 1 부여 (인격 별로 턴 당 2회)\n\n모든 기본 공격 스킬이 [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 인격이 턴 시작 시, 생존한 턴만큼 [AttackUp]를 얻음 (등장 턴 제외, 최대 5)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9774].desc
   EN: Base Attack Skills that inflict [Combustion] Count: deal +20% damage and inflict +1 more [Combustion] Count. On Hit with these Skills against enemies with [Combustion] or 'Unique Burn': inflict 1 [DefenseDown] (2 times per turn per Identity)\n\nIdentities whose all Base Attack Skills inflict [Combustion] Potency, Count, or 'Unique Burn': at Turn Start, gain [AttackUp] equal to the number of surviving turns (except for the turn they join the Encounter; max 5)
   PL: Podstawowe Umiejętności ataku nakładające Licznik [Combustion] zadają +20% obrażeń i nakładają +1 Licznika [Combustion]. Gdy ta Umiejętność trafi wroga z [Combustion] lub 'Szczególnym Oparzeniem', nakłada 1 [DefenseDown] (2 razy na turę na Tożsamość)\n\nTożsamości, których wszystkie Podstawowe Umiejętności ataku nakładają Moc [Combustion], Licznik [Combustion] lub 'Szczególne Oparzenie', zyskują na początku tury [AttackUp] równy liczbie przeżytych tur (z pominięciem tury wejścia, maks. 5)

17. [AI · desc] 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)의 [Combustion] 횟수 1~2 증가\n\n[Combustion]을 보유한 적이 아군으로부터 [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬(E.G.O 스킬 포함)로 5회 적중받을 경우, [Combustion]이 1회 발동하고 [Combustion] 횟수 1 감소 (적 별로 턴 당 2회, 환상체일 경우 부위 별로 계산)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9776].desc
   EN: Turn Start: All enemies (for Abnormalities, all Parts) gain +1~2 [Combustion] Count\n\nWhen enemies take 5 hits from ally Attack Skills(including E.G.O Skills) that inflict [Combustion] Potency, Count, or 'Unique Burn': Trigger [Combustion] once, then reduce [Combustion] Count by 1 (2 times per turn per enemy; for Abnormalities, for each Part)
   PL: Na początku tury zwiększa Licznik [Combustion] o 1~2 wszystkich wrogów (w przypadku Anomalii — wszystkich Partii)\n\nGdy wrogowie z [Combustion] zostaną trafieni 5 razy Umiejętnościami ataku sojuszników (łącznie z E.G.O) nakładającymi Moc [Combustion], Licznik [Combustion] lub 'Szczególne Oparzenie', [Combustion] wywołuje się raz, a Licznik [Combustion] maleje o 1 (2 razy na turę na wroga; Anomalie liczone per Partia)

18. [AI · desc] 타격 스킬의 합 위력 +1\n- 중지 소속 인격일 경우 효과를 대신하여, 합 위력 +1, 코인 위력 +1\n- 중지 소속 인격일 경우 메인 대상이 [RetaliationBook]이면 효과를 대신하여, 합 위력 +1, 코인 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9786].desc
   EN: Blunt Skills: Clash Power +1\n- The Middle Identities: gain Clash Power +1 and Coin Power +1 instead\n- The Middle Identities: if the main target has [RetaliationBook], gain Clash Power +1, Coin Power +1, and deal +10% damage instead
   PL: Umiejętności Uderzenia zyskują Moc Starcia +1\n- Tożsamości Środkowego: zamiast tego zyskują Moc Starcia +1 i Moc Monet +1\n- Tożsamości Środkowego: jeżeli główny cel ma [RetaliationBook], zamiast tego zyskują Moc Starcia +1, Moc Monet +1 i zadają +10% obrażeń

19. [AI · simpleDesc] 파열 위력, 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].simpleDesc[abilityID=97871].simpleDesc
   EN: Inflict Rupture Potency and Count
   PL: Nakłada Moc Rozerwania i Licznik Rozerwania

20. [AI · simpleDesc] 파열 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].simpleDesc[abilityID=9787].simpleDesc ; dataList[id=9793].simpleDesc[abilityID=97931].simpleDesc ; dataList[id=9793].simpleDesc[abilityID=9793].simpleDesc
   EN: Inflict Rupture
   PL: Nakłada Rozerwanie

21. [AI · desc] 자신의 속도가 대상보다 빠를 때, 스킬로 부여하는 파열 혹은 파열 횟수를 대상에게 (속도 차 / 3)만큼 추가 부여 (최대 3)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9788].desc
   EN: If an ally's Speed is faster than the target's, the ally inflicts (Speed difference / 3) additional [Burst] or [Burst] Count when inflicting them with Skills (max 3)
   PL: Gdy Szybkość jest wyższa niż celu, nakłada dodatkowo (różnica Szybkości/3) Mocy Rozerwania lub Licznika Rozerwania na cel Umiejętnościami je nakładającymi (maks. 3)

22. [AI · simpleDesc] 파열 또는 파열 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9788].simpleDesc[abilityID=9788].simpleDesc
   EN: Inflict Rupture or Rupture Count
   PL: Nakłada Rozerwanie lub Licznik Rozerwania

23. [AI · desc] 턴 시작 시, 중지 소속 인격이 2인 이상일 때 발동 (출격 인원을 기준으로 함)\n\n같은 소속의 인격이 피격 시, 같은 소속의 인원들 타격 피해량 +5% (턴 당 최대 15%)\n중지 소속 인격일 경우, 효과를 대신하여 공격 레벨 증가 1 얻음, 타격 피해량 +10% (턴 당 최대 3, 턴 당 최대 30%)\n\n타격 스킬의 기본 위력 +1\n- 중지 소속 인격일 경우 효과를 대신하여, 기본 위력 +1, 코인 위력 +1\n- 중지 소속 인격일 경우 대상이 [RetaliationBook]이면 효과를 대신하여, 기본 위력 +1, 코인 위력 +1, 피해량 +30%\n\n중지 인격의 경우, 전투 동안 속도 최솟값 +1, 속도 최댓값 +1
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].desc
   EN: Turn Start: activates when there are 2 or more The Middle Identities (only counts Identities on the field)\n\nWhen hit, all allies in the same faction deal +5% more Blunt damage (15% per turn)\nThe Middle Identities gain 1 [AttackUp] and deal +10% more Blunt damage instead (3 per turn, 30% per turn)\n\nBlunt Skills gain Base Power +1\n- The Middle Identities gain Base Power +1 and Coin Power +1 instead\n- If the target has [RetaliationBook], The Middle Identities gain Base Power +1, Coin Power +1, and deal +30% damage instead\n\nThe Middle Identities gain Min Speed +1 and Max Speed +1 for the Encounter
   PL: Na początku tury uruchamia się, gdy jest co najmniej 2 Tożsamości Środkowego (liczone na polu).\n\nGdy Tożsamość tej samej frakcji zostanie trafiona, wszyscy z tej samej frakcji zadają +5% obrażeń Uderzenia (do 15% na turę)\nTożsamości Środkowego: zamiast tego zyskują Wzrost Poziomu Ataku 1 i zadają +10% obrażeń Uderzenia (do 3 na turę, maks. 30%)\n\nUmiejętności Uderzenia zyskują Moc Bazową +1\n- Tożsamości Środkowego: zamiast tego zyskują Moc Bazową +1 i Moc Monet +1\n- Tożsamości Środkowego: jeżeli cel ma [RetaliationBook], zamiast tego zyskują Moc Bazową +1, Moc Monet +1 i zadają +30% obrażeń\n\nTożsamości Środkowego: podczas walki minimalna Szybkość +1 i Maks. Szybkość +1

24. [AI · simpleDesc] 타격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].simpleDesc[abilityID=97921].simpleDesc
   EN: Blunt Skill Power Up
   PL: Wzrost Mocy Umiejętności Uderzenia

25. [AI · desc] 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적과 합하여 승리 시, [NailPersonality] 1 ~ 2 부여.\n\nN사 광신도 소속일 경우, 턴 시작 시 광신 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].desc
   EN: When an ally wins a Clash using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 1~2 [NailPersonality].\n\nIf the said ally is an 'N Corp. Fanatic', gain 1 Fanatic at Turn Start.
   PL: Gdy sojusznik wygra starcie Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie', nakłada 1~2 [NailPersonality].\n\nTożsamości Fanatyka N Corp.: na początku tury zyskują 1 Fanatyzmu.

26. [AI · simpleDesc] N사 광신도 소속일 경우, 턴 시작 시 광신 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].simpleDesc[abilityID=94131].simpleDesc
   EN: If the unit is an 'N Corp. Fanatic', gain 1 Fanatic at Turn Start.
   PL: Fanatyk N Corp.: na początku tury zyskuje 1 Fanatyzmu.

27. [AI · desc] 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적과 합하여 승리 시, [NailPersonality] 2 ~ 3 부여.\n\nN사 광신도 소속 인격이 적을 공격할 때 피해량 +25%, 턴 시작 시 광신 1 얻음. 해당 소속 인격의 정신력이 최대이거나 이전 턴에 색욕 공명을 3 이상 했으면, 해당 인격이 [AttackDmgUp] 3을 추가로 얻음.\n\nN사 광신도 소속 인격의 최종 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1, 공격 스킬의 [NailPersonality] 부여량 +1.\n\nN사 광신도 소속 인격이 <기계 융화 생명체>인 적에게 가하는 기본 스킬 피해량 +50%
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].desc
   EN: If the ally wins a Clash using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 2~3 [NailPersonality].\n\n'N Corp. Fanatic' Identities deal +25% damage against enemies and gain 1 Fanatic at Turn Start. If the said ally's SP is maxed, or if a 3+ Lust Reson. was formed last turn, the said ally additionally gains 3 [AttackDmgUp].\n\n'N Corp. Fanatic' Identities gain Final Power +2, Plus Coin Power +1, Minus Coin Power -1, and their Attack Skills inflict +1 more [NailPersonality].\n\n'N Corp. Fanatic' Identities deal +50% damage against <Mechanical Amalgam> enemies with Base Skills
   PL: Gdy sojusznik wygra starcie Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie', nakłada 2~3 [NailPersonality].\n\nTożsamości Fanatyka N Corp.: zadają +25% obrażeń wrogom i zyskują na początku tury 1 Fanatyzmu. Jeżeli Poczytalność tej Tożsamości jest maksymalna lub w poprzedniej turze osiągnięto Rezonans Żądzy 3+, ta Tożsamość dodatkowo zyskuje 3 [AttackDmgUp].\n\nTożsamości Fanatyka N Corp.: zyskują Moc Końcową +2, Moc Monet Plus +1, Moc Monet Minus -1, a Umiejętności ataku nakładają +1 [NailPersonality].\n\nTożsamości Fanatyka N Corp.: zadają +50% obrażeń Podstawowymi Umiejętnościami wrogom <Mechaniczny Amalgamat>

28. [AI · simpleDesc] 흐트러진 대상은 보유한 진동 위력이 2배로 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=94332].simpleDesc
   EN: [Vibration] Potency on the Staggered target increases by x2
   PL: Moc Drżenia przełamanego celu rośnie 2 razy

29. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 1회)\n<style="upgradeHighlight">- 추가로 [VioletResistDown] 1 부여</style>
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (once per turn)\n<style="upgradeHighlight">- Also, inflict 1 [VioletResistDown]</style>
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególny Ładunek', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (1 raz na turę)\n<style="upgradeHighlight">- Dodatkowo nakłada 1 [VioletResistDown]</style>

30. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 <style="upgradeHighlight">2</style>회)\n- 추가로 [VioletResistDown] 1 부여, <style="upgradeHighlight">[AzureResistDown] 1 부여</style>
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=29818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (<style="upgradeHighlight">2</style> times per turn)\n- Also, inflict 1 [VioletResistDown] <style="upgradeHighlight">and 1 [AzureResistDown]</style>
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególny Ładunek', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (<style="upgradeHighlight">2</style> razy na turę)\n- Dodatkowo nakłada 1 [VioletResistDown], <style="upgradeHighlight">1 [AzureResistDown]</style>

31. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 1회)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (once per turn)
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególny Ładunek', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (1 raz na turę)

32. [AI · desc] [Charge] 횟수 또는 특수 충전을 획득하는 스킬 사용 종료 시, 획득한 수치만큼 [EmergencyChargeForceField] 얻음 (인격당 최대 7)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9840].desc
   EN: After using a Skill that gains [Charge] Count or <noparse>Unique Charge</noparse>, gain [EmergencyChargeForceField] equal to the Count gained (max 7 per Identity)
   PL: Po użyciu Umiejętności zyskującej Licznik [Charge] lub 'Szczególny Ładunek', zyskuje [EmergencyChargeForceField] równy zdobytej wartości (maks. 7 na Tożsamość)

33. [AI · name] W사 보급 모자
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9840].name
   EN: W Corp. Standard Issue Cap
   PL: Czapka Wyposażenia W Corp.

34. [AI · desc] [Charge] 횟수 또는 특수 충전을 획득하는 스킬 사용 종료 시, 획득한 수치만큼 [EmergencyChargeForceField] 얻음 (인격당 최대 7)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 스킬의 피해량 +([Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유한 인격이 편성된 수)% (편성 인원 포함)\n\n[Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬 1의 합 위력 +3, 피해량 +15%\n- 해당 스킬 사용 시, [Charge] 횟수 4, [ChargeForceField] 1 얻음 (인격당 턴당 1회)\n\nW사 소속 인격이면, 아래의 효과 적용\n- 스킬(E.G.O 스킬 포함)로 적에게 피해를 입혔다면, [TakeHpHealReduce] 2 부여 (중첩 불가)\n- 전투 중 스킬의 직접적인 피해를 제외한 효과에 의해 체력 피해를 입었다면, [ChargeForceField] 5 얻음 (인격당 턴당 1회)\n- 스킬 2의 합 위력 +3, 피해량 +15%\n- 턴 시작 시, 이번 턴 동안 스킬 3의 피해량 +(전투에 참여한 W사 소속 인격 수 x 6.25)%\n- 턴 시작 시, W사 2등급 직원에게 [PlusCoinValueUp] 1 부여\n- 턴 시작 시, [ChargeLoad]를 (전투에 참여한 W사 소속 인격 수/3)만큼 얻음 (최대 2. 소수점 내림)\n편성 순서가 가장 빠른 자신의 기본 스킬로 [DimensionRift]을 부여하는 인격 중 W사 소속이 아닌 인격 1인을 W사 소속으로 취급함
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].desc
   EN: After using a Skill that gains [Charge] Count or <noparse>Unique Charge</noparse>, gain [EmergencyChargeForceField] equal to Count gained (max 7 per Identity)\n\nSkills that consume [Charge] Count or <noparse>Unique Charge</noparse> deal +(number of Identities in the Team with Skills that gain or consume [Charge] Count or <noparse>Unique Charge</noparse>)% damage (counts all units in the Team)\n\nSkills that consume [Charge] Count or <noparse>Unique Charge</noparse> gain Clash Power +3 and deal +15% damage\n- When using said Skills, the unit gains +4 [Charge] Count and 1 [ChargeForceField] (once per Identity per turn)\n\nW Corp. Identities gain the following effects:\n- When dealing damage with a Skill(including E.G.O Skills), inflict 2 [TakeHpHealReduce] (cannot Stack)\n- During the combat phase, when this unit takes HP damage from sources other than direct Skill damage, gain 5 [ChargeForceField] (once per turn per Identity)\n- Skill 2 gains Clash Power +3 and deals +15% damage\n- Turn Start: for this turn, Skill 3 deals +(number of W Corp. Identities on the field x 6.25)% damage\n- Turn Start: W Corp. L2 Agents gain 1 [PlusCoinValueUp]\n- Turn Start: gain (number of W Corp. Identities on the field / 3) [ChargeLoad] (max 2; rounded down)\n\nAmong Identities that inflict [DimensionRift] using Base Skills, count 1 non-W Corp. Identity with the earliest Deployment order as a W Corp. Identity
   PL: Po użyciu Umiejętności zyskującej Licznik [Charge] lub 'Szczególny Ładunek', zyskuje [EmergencyChargeForceField] równy zdobytej wartości (maks. 7 na Tożsamość)\n\nUmiejętności zużywające Licznik [Charge] lub 'Szczególny Ładunek' zadają +(liczba Tożsamości w składzie z Umiejętnościami zyskującymi lub zużywającymi Licznik [Charge] lub 'Szczególny Ładunek')% obrażeń (łącznie z rezerwą)\n\nUmiejętność 1 zużywająca Licznik [Charge] lub 'Szczególny Ładunek' zyskuje Moc Starcia +3 i zadaje +15% obrażeń\n- Przy użyciu tej Umiejętności zyskuje 4 Licznika [Charge] i 1 [ChargeForceField] (1 raz na turę na Tożsamość)\n\nTożsamości W Corp. zyskują poniższe efekty:\n- Gdy zadają wrogowi obrażenia Umiejętnością (łącznie z Umiejętnościami E.G.O), nakładają 2 [TakeHpHealReduce] (bez kumulowania)\n- Gdy podczas fazy walki otrzyma obrażenia HP od źródeł innych niż bezpośrednie obrażenia Umiejętności, zyskuje 5 [ChargeForceField] (1 raz na turę na Tożsamość)\n- Umiejętność 2 zyskuje Moc Starcia +3 i zadaje +15% obrażeń\n- Na początku tury Umiejętność 3 zadaje +(liczba Tożsamości W Corp. na polu x 6.25)% obrażeń w tej turze\n- Na początku tury nakłada 1 [PlusCoinValueUp] na Agenta 2. Klasy W Corp.\n- Na początku tury zyskuje (liczba Tożsamości W Corp. na polu/3) [ChargeLoad] (maks. 2; zaokrąglone w dół)\n\nSpośród Tożsamości nakładających [DimensionRift] Podstawowymi Umiejętnościami 1 Tożsamość spoza W Corp. o najwcześniejszej kolejności Przydziału liczy się jako Tożsamość W Corp.

35. [AI · simpleDesc] 충전을 소모하는 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98411].simpleDesc
   EN: Skills that consume Charge Count deal more damage
   PL: Umiejętności zużywające Ładunek zadają więcej obrażeń

36. [AI · simpleDesc] 스킬 1의 합 위력, 피해량 증가하고 충전 횟수, 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98412].simpleDesc
   EN: Skill 1 gains Clash Power and deals more damage; gain Charge Count and Charge Barrier
   PL: Umiejętność 1 zyskuje Moc Starcia i zadaje więcej obrażeń; zyskuje Licznik Ładunku i Bariery Ładunku

37. [AI · desc] [Charge] 횟수 또는 특수 충전을 증가시키는 스킬 1의 합 위력 +1, 피해량 +5%.\n\n해당 스킬이 단일 코인인 경우에는 효과가 강화되어, 합 위력 +1, 피해량 +12.5%.\n\nW사 소속 인격이 질투 속성 스킬(E.G.O 스킬 포함)로 적에게 피해를 입혔다면, 체력 회복 감소 2 부여 (중첩 불가).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].desc
   EN: Skill 1s that gain [Charge] Count or 'Unique Charge' gain Clash Power +1 and deal +5% damage.\n\nIf that Skill 1 was a Single-coin Skill, gain Clash Power +1 and deal +12.5% damage instead.\n\nIf a W Corp. Identity dealt damage to an enemy with an Envy Skill(including E.G.O Skills), inflict 2 HP Healing Down. (does not stack)
   PL: Umiejętność 1 zwiększająca Licznik [Charge] lub 'Szczególny Ładunek' zyskuje Moc Starcia +1 i zadaje +5% obrażeń.\n\nJeżeli ta Umiejętność 1 ma jedną monetę, efekt jest wzmocniony i zyskuje Moc Starcia +1 oraz zadaje +12.5% obrażeń.\n\nGdy Tożsamość W Corp. zada wrogowi obrażenia Umiejętnością atrybutu Żądzy (łącznie z Umiejętnościami E.G.O), nakłada 2 Spadku Leczenia HP (bez kumulowania).

38. [AI · desc] [Charge] 횟수 또는 특수 충전을 증가시키는 스킬 1의 합 위력 +2.\n\n해당 스킬 사용 시, [Charge] 횟수 2, [ChargeForceField] 1 얻음 (턴 당 1회).\n\nW사 소속 인격이 전투 중 스킬의 직접적인 피해를 제외한 효과에 의해 체력 피해를 입었다면, [ChargeForceField] 5 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].desc
   EN: Skill 1s that gain [Charge] Count or 'Unique Charge' gain Clash Power +2.\n\nWhen using a Skill 1 that gains [Charge] Count, gain +2 [Charge] Count and 1 [ChargeForceField]. (once per turn)\n\nIf a W Corp. Identity takes HP damage due to any effect other than a direct damage, gain 5 [ChargeForceField]. (once per turn)
   PL: Umiejętność 1 zwiększająca Licznik [Charge] lub 'Szczególny Ładunek' zyskuje Moc Starcia +2.\n\nPrzy użyciu tej Umiejętności zyskuje 2 Licznika [Charge] i 1 [ChargeForceField] (1 raz na turę).\n\nGdy Tożsamość W Corp. otrzyma obrażenia HP od efektu innego niż bezpośrednie obrażenia Umiejętności podczas fazy walki, zyskuje 5 [ChargeForceField] (1 raz na turę).

39. [AI · simpleDesc] 스킬 1 합 위력과 충전 횟수 증가, 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].simpleDesc[abilityID=9735].simpleDesc
   EN: Skill 1 gains Clash Power, Charge Count, and Charge Barrier
   PL: Umiejętność 1 zyskuje Moc Starcia i Licznik Ładunku oraz Bariery Ładunku

40. [AI · desc] [Charge] 횟수 또는 특수 충전을 보유한 아군이 합을 진행한 횟수만큼 공격 레벨이 증가 (최대 6, 공격 종료 시 초기화).\n\n턴 종료 시 [Charge] 횟수와 특수 충전(위력 고정)의 합이 10 이상인 인격이 다음 턴에 [Agility] 1 얻음. [Charge] 횟수와 특수 충전(위력 고정)의 합이 18 이상이면, [AttackUp] 3을 추가로 얻음.\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9736].desc
   EN: Allies with [Charge] Count or 'Unique Charge' gain 1 Offense Level with every Clash. (max 6. Resets at Attack End)\n\nTurn End: Identities with 10+ ([Charge] Count + 'Unique Charge'(fixed Potency)) gain 1 [Agility] next turn. At 18+ ([Charge] Count + 'Unique Charge'(fixed Potency)), gain 3 [AttackUp] as well.\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Sojusznicy z Licznikiem [Charge] lub 'Szczególnym Ładunkiem' zyskują Poziom Ataku za każde przeprowadzone starcie (maks. 6, resetuje się na koniec ataku).\n\nNa koniec tury Tożsamości z sumą Licznika [Charge] i 'Szczególnego Ładunku' (z ustaloną Mocą) co najmniej 10 zyskują w następnej turze 1 [Agility]. Jeżeli suma wynosi co najmniej 18, zyskują dodatkowo 3 [AttackUp].\n\n※ 'Szczególny Ładunek' posiadające zarówno Moc, jak i Licznik liczone jest jako Licznik Ładunku

41. [AI · desc] [Charge] 횟수 또는 특수 충전을 보유한 아군이 합 패배 시, [Charge] 횟수와 특수 충전의 합만큼 보호막을 얻음 (턴 당 1회).\n\n체력이 절반 이하인 경우 효과가 강화되어, (충전 횟수와 특수 충전의 합 x 2)만큼 보호막을 얻음 (턴 당 1회)\n\n멀티크랙 사무소 소속 인격이 이번 전투 동안 체력 피해를 입었다면, 다음 턴에 이전 턴 동안 잃은 체력의 33%만큼 회복 (버림하여 처리)
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9737].desc
   EN: When an ally with [Charge] Count or 'Unique Charge' loses a Clash, gain Shield equal to ([Charge] Count + 'Unique Charge'). (once per turn)\n\nWhen at 50%- HP, gain (([Charge] Count + 'Unique Charge') x 2) Shield instead. (once per turn)\n\nIf a MultiCrack Office Identity received HP damage during this Encounter: next turn, they heal 33% of the HP lost last turn. (rounded down)
   PL: Gdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładunkiem' przegra starcie, zyskuje Tarczę równą sumie Licznika [Charge] i 'Szczególnego Ładunku' (1 raz na turę).\n\nPrzy HP ≤ połowy efekt jest wzmocniony i zyskuje Tarczę równą (suma Licznika Ładunku i 'Szczególnego Ładunku' x 2) (1 raz na turę)\n\nGdy Tożsamość Biura MultiCrack otrzymała obrażenia HP w tej potyczce, w następnej turze odzyskuje 33% HP straconego w poprzedniej turze (zaokrąglone w dół)

42. [AI · desc] 아군이 [Charge] 횟수 또는 특수 충전을 획득하는 기본 공격 스킬을 사용한 횟수만큼 다음 턴에 [Agility]과 [Charge] 횟수를 얻음 (최대 2).\n\n멀티크랙 사무소 소속 인격이 기본 공격 스킬로 [Charge] 횟수를 획득하거나 소모할 때마다 [Charge] 횟수 1 추가로 얻음 (최대 2).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].desc
   EN: Next turn: allies gain [Agility] and [Charge] Count equal to the number of [Charge] Count or 'Unique Charge' gaining base Attack Skills they used this turn. (max 2)\n\nWhen a MultiCrack Office Identity gains or consumes [Charge] Count with a base Attack Skill, they gain +1 additional [Charge] Count. (max 2)
   PL: W następnej turze sojusznicy zyskują [Agility] i Licznik [Charge] równy liczbie użytych Podstawowych Umiejętności ataku zyskujących Licznik [Charge] lub 'Szczególny Ładunek' (maks. 2).\n\nZa każde zdobycie lub zużycie Licznika [Charge] Podstawową Umiejętnością ataku, Tożsamość Biura MultiCrack zyskuje dodatkowo 1 Licznika [Charge] (maks. 2).

43. [AI · simpleDesc] 충전 횟수 추가로 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].simpleDesc[abilityID=97381].simpleDesc
   EN: Gain more Charge Count
   PL: Zyskuje dodatkowo Licznika Ładunku

44. [AI · simpleDesc] 신속과 충전 횟수 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].simpleDesc[abilityID=9738].simpleDesc
   EN: Gain Haste and Charge Count
   PL: Zyskuje Pośpiech i Licznik Ładunku

45. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n턴 종료 시 [Charge] 횟수 또는 특수 충전을 보유한 아군이 이번 전투 동안 [Charge] 횟수와 특수 충전을 소모하는 기본 공격 스킬을 사용한 횟수만큼 다음 턴에 [Agility] 1 (최대 2), [AttackDmgUp] 1 (최대 3) 얻음.\n\n멀티크랙 사무소 소속 인격이 보유한 [Charge]이 5 이상이면, 기본 공격 스킬의 코인 위력 +1.
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\nMinus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nTurn End: allies with [Charge] Count or 'Unique Charge' gain 1 [Agility] (max 2) and 1 [AttackDmgUp] (max 3) next turn for every instance they used a Base Attack Skill that consumes [Charge] Count or 'Unique Charge' in this Encounter.\n\nIf a MultiCrack Office Identity has 5+ [Charge], they gain Coin Power +1 to base Attack Skills.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególny Ładunek' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególny Ładunek' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładunku' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nNa koniec tury sojusznicy z Licznikiem [Charge] lub 'Szczególnym Ładunkiem' zyskują w następnej turze 1 [Agility] (maks. 2) i 1 [AttackDmgUp] (maks. 3) za każde użycie Podstawowej Umiejętności ataku zużywającej Licznik [Charge] i 'Szczególny Ładunek' podczas tej potyczki.\n\nJeżeli Tożsamość Biura MultiCrack ma co najmniej 5 [Charge], Podstawowe Umiejętności ataku zyskują Moc Monet +1.

46. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Charge] 횟수 또는 특수 충전을 보유한 아군이 기본 공격 스킬로 합 진행 시 합 위력 +2, 합 승리 시 [Charge] 횟수가 3 증가하고 합 패배 시 [Charge] 횟수 6 감소.\n\n질투 속성 기본 공격 스킬로 합 승리 시, [VioletTakeDamageUp] 1 부여 (최대 3회까지 중첩).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\nMinus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies with [Charge] Count or 'Unique Charge' engage in Clashes with base Attack Skills: Clash Power +2; gain +3 [Charge] Count upon Clash Win, and lose 6 [Charge] Count upon Clash Lose.\n\nWhen winning a Clash with an Envy Base Attack Skill, inflict 1 [VioletTakeDamageUp]. (stacks 3 times)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególny Ładunek' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególny Ładunek' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładunku' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nGdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładunkiem' prowadzi starcie Podstawową Umiejętnością ataku, zyskuje Moc Starcia +2; przy wygranej w starciu Licznik [Charge] rośnie o 3, a przy przegranej maleje o 6.\n\nPrzy wygranej w starciu Podstawową Umiejętnością ataku atrybutu Żądzy, nakłada 1 [VioletTakeDamageUp] (kumuluje się do 3 razy).

47. [AI · simpleDesc] 합 위력 증가, 합 승리 시 충전 횟수 증가, 합 패배 시 충전 횟수 감소
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].simpleDesc[abilityID=97411].simpleDesc
   EN: Gain Clash Power; gain Charge Count upon Clash Win, lose Charge Count upon Clash Lose
   PL: Zyskuje Moc Starcia; zyskuje Licznik Ładunku przy wygranej w starciu, traci przy przegranej

48. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는특수 충전(위력 고정)을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전(위력 고정)의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Charge] 횟수 또는 특수 충전을 보유한 아군이 기본 공격 스킬로 합 진행 시 합 위력 +1, 턴 시작 시 이번 전투 동안 해당 합에서 승리한 횟수만큼 [AttackUp] 2 얻음 (최대 6).\n\n전투 중 사망에 이르는 피해를 받을 때, 보유한 [Charge] 횟수와 특수 충전(위력 고정)을 전부 소모하고 최대 체력의 (10 + 소모한 충전 횟수와 특수 충전(위력 고정)의 합)%만큼 즉시 회복 (전투당 1회), 사망 전까지 [Protection] 3 얻음.\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge'(fixed Potency): gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge'(fixed Potency) consumed by that Skill x 4)% damage (max 40%)\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies with [Charge] Count or 'Unique Charge' engage in a Clash with Base Attack Skills: Clash Power +1; gain 2 [AttackUp] at Turn Start for every instance of Clash Win in that Clash during this Encounter. (max 6)\n\nIn this Encounter, when an ally takes damage that would kill them, consume all [Charge] Count and 'Unique Charge'(fixed Potency) on self; then, immediately heal (10 + sum of [Charge] Count and 'Unique Charge'(fixed Potency) consumed)% HP (once per Encounter); then, gain 3 [Protection] until the ally is defeated.\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególny Ładunek' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególny Ładunek' (z ustaloną Mocą) zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładunku' (z ustaloną Mocą) zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nGdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładunkiem' prowadzi starcie Podstawową Umiejętnością ataku, zyskuje Moc Starcia +1, a na początku tury zyskuje 2 [AttackUp] za każdą wygraną w starciu podczas tej potyczki (maks. 6).\n\nGdy podczas walki otrzymuje obrażenia śmiertelne, zużywa cały posiadany Licznik [Charge] i 'Szczególny Ładunek' (z ustaloną Mocą) i natychmiast odzyskuje (10 + suma zużytego Licznika Ładunku i 'Szczególnego Ładunku' (z ustaloną Mocą))% Maks. HP (1 raz na potyczkę), zyskując przed śmiercią 3 [Protection].\n\n※ 'Szczególny Ładunek' posiadające zarówno Moc, jak i Licznik liczone jest jako Licznik Ładunku

49. [AI · simpleDesc] 사망 직전에 충전 횟수를 소모하여 즉시 회복, 보호 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].simpleDesc[abilityID=97422].simpleDesc
   EN: Immediately before death, consume Charge Count to instantly heal and gain Protection
   PL: Tuż przed śmiercią zużywa Licznik Ładunku, by natychmiast odzyskać HP i Ochronę

50. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n보유한 [Charge] 횟수와 특수 충전의 합이 15 이상인 상태에서 [Charge] 횟수 또는 특수 충전을 소모하는 스킬 3을 사용할 경우, 공격 종료 시에 [Charge] 횟수 또는 특수 충전이 남아있다면 이를 전부 소모하여 입힌 피해의 (소모한 [Charge] 횟수와 특수 충전의 합 x 7.5)%만큼 추가 고정 피해를 입힘 (최대 75%).\n\n[Charge] 횟수 최대치 +5.
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies have 15+ ([Charge] Count + 'Unique Charge'): when they use a Skill 3 that consumes [Charge] Count or 'Unique Charge', and if there are remaining [Charge] Count or 'Unique Charge' at Attack End, consume all remaining [Charge] Count and 'Unique Charge' to deal (sum of [Charge] Count and 'Unique Charge' consumed x 7.5)% fixed bonus damage. (max 75%)\n\nMax [Charge] Count +5.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególny Ładunek' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególny Ładunek' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładunku' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nJeżeli suma posiadanych Licznika [Charge] i 'Szczególnego Ładunku' wynosi co najmniej 15 i użyto Umiejętności 3 zużywającej Licznik [Charge] lub 'Szczególny Ładunek', na koniec ataku, jeżeli pozostał Licznik [Charge] lub 'Szczególny Ładunek', zużywa go w całości i zadaje dodatkowe obrażenia stałe równe (suma zużytego Licznika [Charge] i 'Szczególnego Ładunku' x 7.5)% zadanych obrażeń (maks. 75%).\n\nMaks. Licznik Ładunku +5.

51. [AI · simpleDesc] 충전 횟수를 추가로 소모하여 추가 피해
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].simpleDesc[abilityID=97431].simpleDesc
   EN: Spend additional Charge Count to deal bonus damage
   PL: Zużywa dodatkowo Licznik Ładunku, by zadać dodatkowe obrażenia

52. [AI · simpleDesc] 충전 횟수 최대치 +5
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].simpleDesc[abilityID=97432].simpleDesc
   EN: Max Charge Count +5
   PL: Maks. Licznik Ładunku +5

53. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 4</style> 무작위로 나누어 부여.\n\n분노 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 6</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of <style="upgradeHighlight">4 [Combustion] Potency</style> between all enemies.\n\nWhen activating Wrath Absolute Resonance, randomly inflict a total of <style="upgradeHighlight">6 [Combustion] Potency</style> between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Oparzenie wroga w stanie [Combustion] lub 'Szczególnego Oparzenia', losowo dzieli <style="upgradeHighlight">4 Moc [Combustion]</style> między wszystkich wrogów.\n\nPrzy wywołaniu Pełnego Rezonansu Gniewu, na początku walki losowo dzieli <style="upgradeHighlight">6 Moc [Combustion]</style> między wszystkich wrogów.

54. [AI · desc] 전투 시작 시 <style="upgradeHighlight">[Combustion] 또는 특수 화상에 걸린 적 전체(환상체일 경우, 모든 부위)에게</style> [Combustion] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19003].desc
   EN: Combat Start: <style="upgradeHighlight">inflict 2 [Combustion] Potency on all enemies (or all Abnormality parts) with [Combustion] or 'Unique Burn'</style>.
   PL: Na początku walki <style="upgradeHighlight">nakłada 2 Moc [Combustion] na wszystkich wrogów (Anomalie — wszystkie Partie) w stanie [Combustion] lub 'Szczególnego Oparzenia'</style>.

55. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">[Combustion] 위력 4</style> 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, [Combustion] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', <style="upgradeHighlight">inflict 4 [Combustion] Potency</style>.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, (Current [Combustion] Potency on enemy) x2
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Oparzenie albo Umiejętnością atrybutu Żądzy, nakłada <style="upgradeHighlight">4 Moc [Combustion]</style> na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], Moc [Combustion] rośnie 2 razy.

56. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +12.5%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +25%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].desc
   EN: Skills deal <style="upgradeHighlight">+12.5% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+25% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Przełamania <style="upgradeHighlight">+12.5% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Drżenia lub Licznik Drżenia, wywołuje Konwersję Amplitudy, Wybuch Drżenia lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+25% obrażeń</style>.

57. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">3만큼의 정신력 고정 피해를 입힘.</style>\n\n정신력이 0 미만인 아군이 <style="upgradeHighlight">가하는 피해량 +15%</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict <style="upgradeHighlight">3 fixed SP damage on target</style>.\n\nAllies with less than 0 SP deal <style="upgradeHighlight">+15% damage</style>.
   PL: Przy trafieniu wroga Umiejętnością Uderzenia lub atrybutu Pychy, zadaje celowi <style="upgradeHighlight">3 obrażeń stałych Poczytalności</style>.\n\nSojusznicy z Poczytalnością poniżej 0 zadają <style="upgradeHighlight">+15% obrażeń</style>.

58. [AI · desc] <style="upgradeHighlight">분노 공명을 발동하였거나</style> [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 [Charge] 횟수 3 증가 (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19043].desc
   EN: When activating <style="upgradeHighlight">Wrath Resonance</style> or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies gain +3 [Charge] Count at the next Turn Start. (Once per turn)
   PL: Przy <style="upgradeHighlight">Rezonansie Gniewu</style> albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególny Ładunek, wszyscy sojusznicy zyskują +3 Liczniki [Charge] na początku następnej tury (1 raz na turę).

59. [AI · desc] 턴 시작 시, 무작위 아군 둘이 <style="upgradeHighlight">[Charge] 횟수 3 증가 </style>(스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n<style="upgradeHighlight">나태 공명을 발동하였다면</style> 전투 시작 시, 무작위 아군 중 한 명이 [Charge] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19052].desc
   EN: Turn Start: two random allies gain <style="upgradeHighlight">+3 [Charge] Count</style>. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen <style="upgradeHighlight">activating Sloth Resonance</style>, one random ally gains +3 [Charge] Count at Combat Start.
   PL: Na początku tury dwóch losowych sojuszników zyskuje <style="upgradeHighlight">+3 Liczniki [Charge]</style> (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególny Ładunek).\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Lenistwa</style>, na początku walki 1 losowy sojusznik zyskuje +3 Liczniki [Charge].

60. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Burst] 위력 4</style>, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. <style="upgradeHighlight">(파열 횟수 최대 7까지 적용)</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19060].desc
   EN: Turn Start: inflict <style="upgradeHighlight">4 [Burst] Potency</style> and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) <style="upgradeHighlight">(counts up to 7 Rupture Count)</style>
   PL: Na początku tury nakłada <style="upgradeHighlight">4 Moc [Burst]</style> i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozerwania x Liczniki Rozerwania) <style="upgradeHighlight">(liczy do 7 Liczników Rozerwania)</style>.

61. [AI · simpleDesc] ([Burst] 위력 x [Burst] 횟수)만큼 탐식 체력 피해, 대상의 [Burst] 횟수 1 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19060].simpleDesc[abilityID=190601].simpleDesc
   EN: Inflict ([Burst] Potency x [Burst] Count) Gluttony HP damage, then reduce [Burst] Count by 1
   PL: Zadaje (Moc Rozerwania x Liczniki Rozerwania) obrażeń Obżarstwa HP, zmniejsza Liczniki [Burst] celu o 1

62. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 2 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 3</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">2 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">3 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładunku zyskują <style="upgradeHighlight">2 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują <style="upgradeHighlight">3 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

63. [AI · desc] 턴 시작 시, <style="upgradeHighlight">[Charge] 횟수와 특수 충전을 합하여 3 이상</style> 보유한 아군이 [AttackDmgUp] 1 얻음.\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [AttackDmgUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19069].desc
   EN: Turn Start: allies with <style="upgradeHighlight">3+ ([Charge] Count + 'Unique Charge')</style> gain 1 [AttackDmgUp].\n\nIf the ally has Pride Affinity Attack Skills, gain 2 [AttackDmgUp] instead.
   PL: Na początku tury sojusznicy z łącznie <style="upgradeHighlight">3+ Liczników [Charge] i Szczególnego Ładunku</style> zyskują 1 [AttackDmgUp].\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego zyskują 2 [AttackDmgUp].

64. [AI · desc] [VibrationExplosion]이 적용된 적에게 <style="upgradeHighlight">이번 턴과 다음 턴에</style> [Vulnerable] 1 부여 (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19091].desc
   EN: Inflict 1 [Vulnerable] <style="upgradeHighlight">this turn and next turn</style> to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała 1 [Vulnerable] <style="upgradeHighlight">w tej i następnej turze</style> wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Drżenia).

65. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수/2+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins/2 + 1)</style> [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, nakłada <style="upgradeHighlight">(pozostałe monety/2+1)</style> Moc [Combustion] na wroga.

66. [AI · desc] 아군이 대상보다 정신력이 <style="upgradeHighlight">25</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+12.5%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].desc
   EN: If the ally has <style="upgradeHighlight">25</style> or more SP than the target, deal <style="upgradeHighlight">+12.5%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o <style="upgradeHighlight">25</style> lub więcej wyższą niż cel, zadaje <style="upgradeHighlight">+12.5%</style> obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie (Poczytalność wrogów bez niej liczona jako 0)

67. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 <style="upgradeHighlight">[Agility] 2</style>, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, <style="upgradeHighlight">3 times per turn</style>)\n\nIf the affected unit already has [Agility], gain <style="upgradeHighlight">2 [Agility]</style> and 2 [AttackUp] instead.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Oparzenia Umiejętnością wrogowi w stanie [Combustion] lub Szczególnego Oparzenia, zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, maks. 3 na turę).\n\nJeżeli ma już [Agility], zamiast tego zyskuje <style="upgradeHighlight">2 [Agility]</style> i 2 [AttackUp].

68. [AI · simpleDesc] 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].simpleDesc[abilityID=19103].simpleDesc ; dataList[id=9103].simpleDesc[abilityID=9103].simpleDesc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect, gain 1 [Agility] next turn.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Oparzenia Umiejętnością zyskuje 1 [Agility] na następną turę.

69. [AI · desc] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].desc
   EN: Turn End: If at less than <style="upgradeHighlight">4</style> [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">4+</style> [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż <style="upgradeHighlight">4</style>, zyskuje +3 Liczniki [Charge] na początku następnej tury (wliczając Szczególny Ładunek).\n\nPrzy <style="upgradeHighlight">4</style> lub więcej: zyskuje 1 [AttackDmgUp] na początku następnej tury (wliczając Szczególny Ładunek).

70. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+1</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 <style="upgradeHighlight">2</style>배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].desc
   EN: Turn End: heal HP and SP equal to <style="upgradeHighlight">(the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn + 1)</style>.\n\nIf this unit has 50%- remaining HP, boost the heal amount by <style="upgradeHighlight">x2</style>.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe (suma Liczników [Charge] i Szczególnego Ładunku zużytych przez Umiejętności ataku w tej turze<style="upgradeHighlight">+1</style>).\n\nPrzy HP ≤ połowy odzyskiwana wartość działa <style="upgradeHighlight">2</style> razy mocniej.

71. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">3</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].desc
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">3</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">15</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nNa początku tury objęta efektem Tożsamość zyskuje <style="upgradeHighlight">3</style> [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególny Ładunek, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +<style="upgradeHighlight">15</style>% obrażeń.

72. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] <style="upgradeHighlight">2</style> 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">50%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 <style="upgradeHighlight">75%</style> 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain <style="upgradeHighlight">2</style> [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">50</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">2</style> Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują <style="upgradeHighlight">2</style> [Agility] i Moc Starcia +2.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do <style="upgradeHighlight">50</style>% (utrzymywane lub odzyskiwane); w zamian otrzymują <style="upgradeHighlight">75</style>% mniej obrażeń i <style="upgradeHighlight">75</style>% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z E.G.O Gift).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia <style="upgradeHighlight">2</style>.

73. [AI · desc] [편성 <style="upgradeHighlight">5번</style>, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, <style="upgradeHighlight">[PenetrateDamageUp] 1</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].desc
   EN: [Effects apply only to <style="upgradeHighlight">#5</style>, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (once per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">1 additional [PenetrateDamageUp]</style> next turn (once per turn for each Identity).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale <style="upgradeHighlight">#5</style>, #6]\n\nPrzy trafieniu wroga Umiejętnością Przebicia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (1 raz na turę na Tożsamość).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] i <style="upgradeHighlight">1 [PenetrateDamageUp]</style> na następną turę (1 raz na turę na Tożsamość).

74. [AI · desc] 관통 공격 스킬의 합 위력 +1, <style="upgradeHighlight">피해량 +5%</style>\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">50</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].desc
   EN: Pierce Skills gain Clash Power +1 <style="upgradeHighlight">and deal +5% damage</style>\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">50</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Przebicia zyskują Moc Starcia +1 i <style="upgradeHighlight">zadają +5% obrażeń</style>\n\nUmiejętności zużywające [Bullet] zadają +(<style="upgradeHighlight">50</style>/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

75. [AI · simpleDesc] 관통 스킬의 합 위력 +1, 피해량 +5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=19145].simpleDesc
   EN: Pierce Skills gain Clash Power +1 and deal +5% damage
   PL: Umiejętności Przebicia zyskują Moc Starcia +1 i zadają +5% obrażeń

76. [AI · desc] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].desc
   EN: [Effects apply only to #3, #4, <style="upgradeHighlight">and #5</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, <style="upgradeHighlight">#5</style>]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Przebicia zadają +20% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Przebicia zadają +10% obrażeń.

77. [AI · simpleDesc] 일방 공격 진행 시 관통 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=191461].simpleDesc ; dataList[id=9146].simpleDesc[abilityID=91461].simpleDesc
   EN: In an unopposed attack, Pierce Skills deal +10% damage.
   PL: Przy ataku bez sprzeciwu Umiejętności Przebicia zadają +10% obrażeń.

78. [AI · simpleDesc] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=19146].simpleDesc ; dataList[id=9146].simpleDesc[abilityID=9146].simpleDesc
   EN: In a Clash, Clash Power +1; Pierce Skills deal +20% damage
   PL: Podczas Starcia Moc Starcia +1; Umiejętności Przebicia zadają +20% obrażeń

79. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용<style="upgradeHighlight">되고 약점 분석 추가로 부여</style>\n\n<style="upgradeHighlight">홀수 번째 턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, <style="upgradeHighlight">and inflict Weakness Analyzed as well</style>\n\n<style="upgradeHighlight">Odd-numbered Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Przebicia i Uderzenia<style="upgradeHighlight">, a także dodatkowo nakłada Analizę Słabości</style>\n\n<style="upgradeHighlight">Na początku nieparzystej tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2).

80. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 <style="upgradeHighlight">최대 2</style>).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 <style="upgradeHighlight">4</style> 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; <style="upgradeHighlight">max 2</style> per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (once per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain <style="upgradeHighlight">4</style> Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Przebicia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. <style="upgradeHighlight">2</style> na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują <style="upgradeHighlight">4</style> Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (1 raz na turę na Tożsamość).

81. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형 <style="upgradeHighlight">또는 탐식 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">(자신이 보유한 부정적인 효과 수 + 1)</style>만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type <style="upgradeHighlight">or Gluttony Affinity</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">(# of negative effects on self + 1)</style> [AttackUp]. (max <style="upgradeHighlight">4</style>)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Przebicia <style="upgradeHighlight">lub Grzechu Obżarstwa</style>\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują <style="upgradeHighlight">(liczba posiadanych ujemnych efektów + 1)</style> [AttackUp] (maks. <style="upgradeHighlight">4</style>).

82. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급 + 1)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 1)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">4</style>)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Przebicia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy (Ranga odrzuconej Umiejętności<style="upgradeHighlight"> + 1</style>) (liczone wg najwyższej rangi; maks. <style="upgradeHighlight">4</style>).

83. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 <style="upgradeHighlight">[Combustion] 5</style> 무작위로 나누어 부여.\n\n<style="upgradeHighlight">분노 공명</style>을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 8</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of <style="upgradeHighlight">5 [Combustion]</style> between all enemies.\n\nWhen activating <style="upgradeHighlight">Wrath Resonance</style>, randomly inflict a total of <style="upgradeHighlight">8 [Combustion] Potency</style> between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Oparzenie wroga w stanie [Combustion] lub 'Szczególnego Oparzenia', losowo dzieli <style="upgradeHighlight">5 [Combustion]</style> między wszystkich wrogów.\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Gniewu</style>, na początku walki losowo dzieli <style="upgradeHighlight">8 Moc [Combustion]</style> między wszystkich wrogów.

84. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [Combustion] 위력 4 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, <style="upgradeHighlight">[Combustion] 위력이 2.5배</style>로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 4 [Combustion] Potency.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, <style="upgradeHighlight">(Current [Combustion] Potency on enemy) x2.5</style>
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Oparzenie albo Umiejętnością atrybutu Żądzy, nakłada 4 Moc [Combustion] na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], <style="upgradeHighlight">Moc [Combustion] rośnie 2.5 razy</style>.

85. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +15%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +30%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].desc
   EN: Skills deal <style="upgradeHighlight">+15% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+30% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Przełamania <style="upgradeHighlight">+15% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Drżenia lub Licznik Drżenia, wywołuje Konwersję Amplitudy, Wybuch Drżenia lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+30% obrażeń</style>.

86. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">5만큼의 정신력 고정 피해를 입힘.</style>\n\n정신력이 0 미만인 아군이 <style="upgradeHighlight">가하는 피해량 +25%</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict <style="upgradeHighlight">5 fixed SP damage on target</style>.\n\nAllies with less than 0 SP deal +<style="upgradeHighlight">25% damage</style>.
   PL: Przy trafieniu wroga Umiejętnością Uderzenia lub atrybutu Pychy, zadaje celowi <style="upgradeHighlight">5 obrażeń stałych Poczytalności</style>.\n\nSojusznicy z Poczytalnością poniżej 0 zadają <style="upgradeHighlight">+25% obrażeń</style>.

87. [AI · desc] 분노 공명을 발동하였거나 [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 <style="upgradeHighlight">[Charge] 횟수 4 증가</style> (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29043].desc
   EN: When activating Wrath Resonance or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies <style="upgradeHighlight">gain +4 [Charge] Count</style> at the next Turn Start. (Once per turn)
   PL: Przy Rezonansie Gniewu albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególny Ładunek, wszyscy sojusznicy zyskują <style="upgradeHighlight">+4 Liczniki [Charge]</style> na początku następnej tury (1 raz na turę).

88. [AI · desc] 턴 시작 시, <style="upgradeHighlight">무작위 아군 셋</style>이 [Charge] 횟수 3 증가 (스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n나태 공명을 발동하였다면 전투 시작 시, 무작위 아군 중 한 명이 <style="upgradeHighlight">[Charge] 횟수 5 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29052].desc
   EN: Turn Start: <style="upgradeHighlight">three random allies</style> gain +3 [Charge] Count. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen activating Sloth Resonance, one random ally <style="upgradeHighlight">gains +5 [Charge] Count</style> at Combat Start.
   PL: Na początku tury <style="upgradeHighlight">trzech losowych sojuszników</style> zyskuje +3 Liczniki [Charge] (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególny Ładunek).\n\nPrzy wywołaniu Rezonansu Lenistwa, na początku walki 1 losowy sojusznik zyskuje <style="upgradeHighlight">+5 Liczniki [Charge]</style>.

89. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Burst] 위력 6</style>, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. <style="upgradeHighlight">(파열 횟수 최대 10까지 적용)</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29060].desc
   EN: Turn Start: inflict <style="upgradeHighlight">6 [Burst] Potency</style> and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) <style="upgradeHighlight">(counts up to 10 Rupture Count)</style>
   PL: Na początku tury nakłada <style="upgradeHighlight">6 Moc [Burst]</style> i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozerwania x Liczniki Rozerwania) <style="upgradeHighlight">(liczy do 10 Liczników Rozerwania)</style>.

90. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 3 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 4</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">3 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">4 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładunku zyskują <style="upgradeHighlight">3 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują <style="upgradeHighlight">4 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

91. [AI · desc] 턴 시작 시, <style="upgradeHighlight">[Charge] 횟수 또는 특수 충전을 보유한 아군이 [AttackDmgUp] 2 얻음.</style>\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 <style="upgradeHighlight">[AttackDmgUp] 3 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29069].desc
   EN: Turn Start: allies with <style="upgradeHighlight">([Charge] Count + 'Unique Charge') gain 2 [AttackDmgUp]</style>.\n\nIf the ally has Pride Affinity Attack Skills, gain <style="upgradeHighlight">3 [AttackDmgUp] instead.</style>
   PL: Na początku tury <style="upgradeHighlight">sojusznicy z jakimkolwiek Licznikiem [Charge] lub Szczególnym Ładunkiem zyskują 2 [AttackDmgUp].</style>\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego <style="upgradeHighlight">zyskują 3 [AttackDmgUp].</style>

92. [AI · desc] [VibrationExplosion]이 적용된 적에게 이번 턴과 다음 턴에 <style="upgradeHighlight">[Vulnerable] 2 부여</style> (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29091].desc
   EN: <style="upgradeHighlight">Inflict 2 [Vulnerable]</style> this turn and next turn to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała <style="upgradeHighlight">2 [Vulnerable]</style> w tej i następnej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Drżenia).

93. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins + 1)</style> [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, nakłada <style="upgradeHighlight">(pozostałe monety+1)</style> Moc [Combustion] na wroga.

94. [AI · desc] 아군이 대상보다 정신력이 <style="upgradeHighlight">15</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+20%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].desc
   EN: If the ally has <style="upgradeHighlight">15</style> or more SP than the target, deal <style="upgradeHighlight">+20%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o <style="upgradeHighlight">15</style> lub więcej wyższą niż cel, zadaje <style="upgradeHighlight">+20%</style> obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie (Poczytalność wrogów bez niej liczona jako 0)

95. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 2, [AttackUp] 2, <style="upgradeHighlight">[AttackDmgUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 3 times per turn)\n\nIf the affected unit already has [Agility], gain 2 [Agility], 2 [AttackUp], and <style="upgradeHighlight">2 [AttackDmgUp]</style> instead.
   PL: Przy nakładaniu Moc [Combustion], Licznika [Combustion] lub Szczególnego Oparzenia efektem Umiejętności wrogowi w stanie [Combustion] lub 'Szczególnego Oparzenia', zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, do 3 razy na turę).\n\nJeżeli jednostka ma już [Agility], efekt jest wzmocniony i zamiast tego zyskuje 2 [Agility], 2 [AttackUp] i <style="upgradeHighlight">2 [AttackDmgUp]</style>.

96. [AI · simpleDesc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].simpleDesc[abilityID=29103].simpleDesc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Oparzenia Umiejętnością wrogowi w stanie [Combustion] lub Szczególnego Oparzenia zyskuje 1 [Agility] na następną turę.

97. [AI · desc] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 <style="upgradeHighlight">4</style> 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] <style="upgradeHighlight">2</style> 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].desc
   EN: Turn End: If at less than <style="upgradeHighlight">5</style> [Charge] Count, gain <style="upgradeHighlight">+4</style> [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">5+</style> [Charge] Count, gain <style="upgradeHighlight">2</style> [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż <style="upgradeHighlight">5</style>, zyskuje <style="upgradeHighlight">+4</style> Liczniki [Charge] na początku następnej tury (wliczając Szczególny Ładunek).\n\nPrzy <style="upgradeHighlight">5</style> lub więcej: zyskuje <style="upgradeHighlight">2</style> [AttackDmgUp] na początku następnej tury (wliczając Szczególny Ładunek).

98. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+2</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 <style="upgradeHighlight">75</style>% 이하일 경우, 회복되는 수치가 2배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].desc
   EN: Turn End: heal HP and SP equal to (the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn <style="upgradeHighlight">+ 2</style>).\n\nIf this unit has <style="upgradeHighlight">75</style>%- remaining HP, boost the heal amount by x2.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe (suma Liczników [Charge] i Szczególnego Ładunku zużytych przez Umiejętności ataku w tej turze<style="upgradeHighlight">+2</style>).\n\nPrzy HP ≤ <style="upgradeHighlight">75</style>% odzyskiwana wartość działa 2 razy mocniej.

99. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">4</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">4</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">25</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nNa początku tury objęta efektem Tożsamość zyskuje <style="upgradeHighlight">4</style> [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególny Ładunek, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +<style="upgradeHighlight">25</style>% obrażeń.

100. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 2 얻고 <style="upgradeHighlight">최종 위력 +1\n- 해당 인격의 속도가 7 이상이면, 해당 인격의 참격 스킬의 피해량 +10%</style>.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">49%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 75% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">3</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 2 [Agility] <style="upgradeHighlight">and Final Power +1</style> starting from the second turn.\n<style="upgradeHighlight">- If the affected Identity is at 7+ Speed, the said Identity's Slash Skills deal +10% damage</style>\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">49</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">3</style> Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują 2 [Agility] i <style="upgradeHighlight">Moc Końcową +1\n- Jeżeli Szybkość tej Tożsamości wynosi 7 lub więcej, Umiejętności Cięcia tej Tożsamości zadają +10% obrażeń</style>.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do <style="upgradeHighlight">49</style>% (utrzymywane lub odzyskiwane); w zamian otrzymują 75% mniej obrażeń i 75% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z E.G.O Gift).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia <style="upgradeHighlight">3</style>.

101. [AI · desc] [편성 5번, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] <style="upgradeHighlight">2</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].desc
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (<style="upgradeHighlight">2</style> times per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">2</style> additional [PenetrateDamageUp] next turn (once per turn for each Identity).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, #6]\n\nPrzy trafieniu wroga Umiejętnością Przebicia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] i <style="upgradeHighlight">2</style> [PenetrateDamageUp] na następną turę (1 raz na turę na Tożsamość).

102. [AI · desc] 관통 공격 스킬의 합 위력 +1, 피해량 +<style="upgradeHighlight">10</style>%\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">60</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].desc
   EN: Pierce Skills gain Clash Power +1 and deal <style="upgradeHighlight">+10%</style> damage\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">60</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Przebicia zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">10</style>% obrażeń\n\nUmiejętności zużywające [Bullet] zadają +(<style="upgradeHighlight">60</style>/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

103. [AI · simpleDesc] 관통 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].simpleDesc[abilityID=29145].simpleDesc
   EN: Pierce Skills gain Clash Power +1 and deal +10% damage
   PL: Umiejętności Przebicia zyskują Moc Starcia +1 i zadają +10% obrażeń

104. [AI · desc] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +<style="upgradeHighlight">25</style>%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +<style="upgradeHighlight">12.5</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].desc
   EN: [Effects apply only to #3, #4, #5, <style="upgradeHighlight">and #6</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal <style="upgradeHighlight">+25%</style> damage.\n\nIn an unopposed attack, Pierce Skills deal <style="upgradeHighlight">+12.5%</style> damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, #5, <style="upgradeHighlight">#6</style>]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Przebicia zadają +<style="upgradeHighlight">25</style>% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Przebicia zadają +<style="upgradeHighlight">12.5</style>% obrażeń.

105. [AI · simpleDesc] 일방 공격 진행 시 관통 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=291461].simpleDesc
   EN: In an unopposed attack, Pierce Skills deal +12.5% damage.
   PL: Przy ataku bez sprzeciwu Umiejętności Przebicia zadają +12.5% obrażeń.

106. [AI · simpleDesc] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=29146].simpleDesc
   EN: In a Clash, Clash Power +1; Pierce Skills deal +25% damage
   PL: Podczas Starcia Moc Starcia +1; Umiejętności Przebicia zadają +25% obrażeń

107. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용되고 약점 분석, <style="upgradeHighlight">합 위력 감소 1</style> 추가로 부여\n\n<style="upgradeHighlight">턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2). <style="upgradeHighlight">합 승리 시 해당 스킬의 피해량 +20%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, and inflict Weakness Analyzed and 1<style="upgradeHighlight"> Clash Power Down</style> as well\n\n<style="upgradeHighlight">Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up. (rounded down; max 2) <style="upgradeHighlight">On Clash Win, deal +20% damage with the Skill.</style>
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Przebicia i Uderzenia, a także dodatkowo nakłada Analizę Słabości i <style="upgradeHighlight">1 Spadek Mocy Starcia</style>\n\n<style="upgradeHighlight">Na początku tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2). <style="upgradeHighlight">Przy wygranej Starciu Umiejętności zadają +20% obrażeń.</style>

108. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 최대 2).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 4 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; max 2 per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (<style="upgradeHighlight">2</style> times per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 4 Poise Potency On Hit (<style="upgradeHighlight">2</style> times per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Przebicia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. 2 na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (<style="upgradeHighlight">2</style> razy na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 4 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).

109. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">합 위력 증가 1</style>,(자신이 보유한 부정적인 효과 중 가장 높은 수치의 값 +1)만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to <style="upgradeHighlight">all</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">1 Clash Power Up</style> and (value of highest Stack among negative effects on self + 1) [AttackUp]. (max <style="upgradeHighlight">5</style>)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do <style="upgradeHighlight">wszystkich</style> podstawowych Umiejętności ataku\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują <style="upgradeHighlight">1 Wzrost Mocy Starcia</style> oraz [AttackUp] w liczbie równej (najwyższa wartość posiadanych ujemnych efektów +1) (maks. <style="upgradeHighlight">5</style>).

110. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급+2)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 2)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">5</style>)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Przebicia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy (Ranga odrzuconej Umiejętności<style="upgradeHighlight">+2</style>) (liczone wg najwyższej rangi; maks. <style="upgradeHighlight">5</style>).

111. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 [Combustion] 위력 3 무작위로 나누어 부여.\n\n분노 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 [Combustion] 위력 5 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of 3 [Combustion] Potency between all enemies.\n\nWhen activating Wrath Absolute Resonance, randomly inflict a total of 5 [Combustion] Potency between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Oparzenie wroga w stanie [Combustion] lub 'Szczególnego Oparzenia', losowo dzieli 3 Moc [Combustion] między wszystkich wrogów.\n\nPrzy wywołaniu Pełnego Rezonansu Gniewu, na początku walki losowo dzieli 5 Moc [Combustion] między wszystkich wrogów.

112. [AI · desc] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Combustion] 또는 특수 화상에 걸린 경우, 적 전체(환상체일 경우, 모든 부위)에게 [Combustion] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9003].desc
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Combustion] or 'Unique Burn', inflict 2 [Combustion] Potency on all enemies (or all Abnormality parts).
   PL: Na początku walki, jeżeli wszyscy wrogowie (Anomalie — wszystkie Partie) są w stanie [Combustion] lub 'Szczególnego Oparzenia', nakłada 2 Moc [Combustion] na wszystkich wrogów (Anomalie — wszystkie Partie).

113. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [Combustion] 위력 3 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, [Combustion] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 3 [Combustion] Potency.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, (Current [Combustion] Potency on enemy) x2
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Oparzenie albo Umiejętnością atrybutu Żądzy, nakłada 3 Moc [Combustion] na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], Moc [Combustion] rośnie 2 razy.

114. [AI · desc] 타격 스킬 또는 나태 속성 스킬로 공격 종료시 적이 사망했으면, 해당 아군이 이번 턴을 제외한 다음 턴부터 2턴 동안 타격 스킬 위력 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9012].desc
   EN: If an enemy is killed by Attack End of a Blunt Skill or a Sloth Skill: For 2 turns, starting next turn, raise the Blunt Skill Power by 2 for the unit who used the Skill
   PL: Jeżeli na koniec ataku Umiejętność Uderzenia lub atrybutu Lenistwa zabije wroga, Tożsamość, która jej użyła, zyskuje od następnej tury (z pominięciem bieżącej) przez 2 tury Moc Umiejętności Uderzenia +2.

115. [AI · simpleDesc] 타격 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9012].simpleDesc[abilityID=9012].simpleDesc
   EN: Blunt Skill Power +2
   PL: Moc Umiejętności Uderzenia +2

116. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 가하는 피해량 +10%.\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9015].desc
   EN: Skills deal +10% damage to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal +20% damage instead.
   PL: Umiejętności zadają +10% obrażeń wrogom w stanie Przełamania.\n\nJeżeli Umiejętność nakłada Moc Drżenia lub Licznik Drżenia, wywołuje Konwersję Amplitudy, Wybuch Drżenia lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje +20% obrażeń.

117. [AI · desc] 관통 스킬 또는 탐식 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [DefenseDown] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9019].desc
   EN: When hitting an enemy with a Pierce Skill or a Gluttony Affinity Skill, inflict 2 [DefenseDown].
   PL: Przy trafieniu wroga Umiejętnością Przebicia lub atrybutu Obżarstwa, nakłada 2 [DefenseDown] na cel.

118. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 2만큼의 정신력 고정 피해를 입힘.\n\n정신력이 0 미만인 아군이 가하는 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict 2 fixed SP damage on target.\n\nAllies with less than 0 SP deal +10% damage.
   PL: Przy trafieniu wroga Umiejętnością Uderzenia lub atrybutu Pychy, zadaje celowi 2 obrażeń stałych Poczytalności.\n\nSojusznicy z Poczytalnością poniżej 0 zadają +10% obrażeń.

119. [AI · desc] 관통 스킬 또는 오만 속성 스킬로 공격 종료시 적이 사망했으면, 해당 아군이 이번 턴을 제외한 다음 턴부터 2턴 동안 관통 스킬 위력 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9030].desc
   EN: If an enemy is killed by Attack End of a Pierce Skill or a Pride Skill: For 2 turns, starting next turn, raise the Pierce Skill Power by 2 for the unit who used the Skill
   PL: Jeżeli na koniec ataku Umiejętność Przebicia lub atrybutu Pychy zabije wroga, Tożsamość, która jej użyła, zyskuje od następnej tury (z pominięciem bieżącej) przez 2 tury Moc Umiejętności Przebicia +2.

120. [AI · simpleDesc] 관통 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9030].simpleDesc[abilityID=9030].simpleDesc
   EN: Pierce Skill Power +2
   PL: Moc Umiejętności Przebicia +2

121. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여(소수는 올림하여 계산).\n- [중첩 발동 불가] 입주 신고 히스클리프 E.G.O의 패시브 「회로 연결」 발동 시, 이 효과가 발동하지 않음\n\n적중시 대상의 [Combustion] 위력이 99면, [IDMicroChip] 1 부여 (적당 1회, 턴당 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9034].desc
   EN: When hitting an enemy with an Envy Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict additional [Combustion] Potency by half the Skill's total Coins. (rounded up)\n- [Cannot Stack] When Move-in Reg. Heathcliff E.G.O Passive 「Circuit Wiring」 activates, this effect does not activate)\n\nOn Hit, if target has 99 [Combustion] Potency, inflict 1 [IDMicroChip] (once per enemy, 3 times per turn)
   PL: Przy trafieniu wroga Umiejętnością atrybutu Zazdrości albo nakładającą Moc [Combustion] lub Szczególne Oparzenie, nakłada dodatkowo Moc [Combustion] równą połowie liczby monet tej Umiejętności (zaokrąglając w górę).\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Podłączenie Obwodu」 Tożsamości Kartą Zameldowania Heathcliff\n\nPrzy trafieniu, jeżeli cel ma 99 Moc [Combustion], nakłada 1 [IDMicroChip] (1 raz na wroga, do 3 razy na turę)

122. [AI · desc] 분노 완전 공명을 발동하였거나 [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 [Charge] 횟수 3 증가 (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9043].desc
   EN: When activating Wrath Absolute Resonance or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies gain +3 [Charge] Count at the next Turn Start. (Once per turn)
   PL: Przy Pełnym Rezonansie Gniewu albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególny Ładunek, wszyscy sojusznicy zyskują +3 Liczniki [Charge] na początku następnej tury (1 raz na turę).

123. [AI · desc] 턴 시작 시, 무작위 아군 둘이 [Charge] 횟수 2 증가 (스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n나태 완전 공명을 발동하였다면 전투 시작 시, 무작위 아군 중 한 명이 [Charge] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9052].desc
   EN: Turn Start: Two random allies gain +2 [Charge] Count. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen activating Sloth Absolute Resonance, one random ally gains +3 [Charge] Count at Combat Start.
   PL: Na początku tury dwóch losowych sojuszników zyskuje +2 Liczniki [Charge] (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególny Ładunek).\n\nPrzy wywołaniu Pełnego Rezonansu Lenistwa, na początku walki 1 losowy sojusznik zyskuje +3 Liczniki [Charge].

124. [AI · desc] 턴 시작 시, [Charge] 횟수가 15 이상인 인격이 있을 경우 발동. (특수 충전을 포함)\n\n전투 시작 시, 해당 인격이 [Charge] 횟수를 3 소모하고 이번 턴 동안 공격 레벨이 5 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9057].desc
   EN: This Gift activates when an ally has 15+ [Charge] Count at Turn Start. (including 'Unique Charge')\n\nCombat Start: the ally with 15+ [Charge] Count loses 3 [Charge] Count and gains 5 'Offense Level' for the turn.
   PL: Uruchamia się, gdy na początku tury jakaś Tożsamość ma co najmniej 15 Liczników [Charge] (wliczając Szczególny Ładunek).\n\nNa początku walki ta Tożsamość zużywa 3 Liczniki [Charge] i zyskuje Poziom Ataku +5 w tej turze.

125. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Burst] 위력 3, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. (파열 횟수 최대 5까지 적용)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9060].desc
   EN: Turn Start: inflict 3 [Burst] Potency and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) (counts up to 5 Rupture Count)
   PL: Na początku tury nakłada 3 Moc [Burst] i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozerwania x Liczniki Rozerwania) (liczy do 5 Liczników Rozerwania).

126. [AI · simpleDesc] ([Burst] 위력 x [Burst] 횟수)만큼 탐식 체력 피해, 대상의 [Burst] 횟수 2 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9060].simpleDesc[abilityID=90601].simpleDesc
   EN: Inflict ([Burst] Potency x [Burst] Count) Gluttony HP damage, then reduce [Burst] Count by 2
   PL: Zadaje (Moc Rozerwania x Liczniki Rozerwania) obrażeń Obżarstwa HP, zmniejsza Liczniki [Burst] celu o 2

127. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 [Agility] 1 얻음.\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 [Agility] 2, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain 1 [Agility] next turn.\n\nIf the ally has Gloom Affinity Skills, gain 2 [Agility] and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładunku zyskują 1 [Agility] na następną turę.\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują 2 [Agility] i 1 [ResultEnhancement] na następną turę.

128. [AI · desc] 턴 시작 시, [Charge] 횟수와 특수 충전을 합하여 5 이상 보유한 아군이 [AttackDmgUp] 1 얻음.\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [AttackDmgUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9069].desc
   EN: Turn Start: allies with 5+ ([Charge] Count + 'Unique Charge') gain 1 [AttackDmgUp].\n\nIf the ally has Pride Affinity Attack Skills, gain 2 [AttackDmgUp] instead.
   PL: Na początku tury sojusznicy z łącznie 5+ Liczników [Charge] i Szczególnego Ładunku zyskują 1 [AttackDmgUp].\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego zyskują 2 [AttackDmgUp].

129. [AI · desc] 전투 승리 시 획득하는 코스트 20% 증가 (시작 버프, 다른 E.G.O 기프트의 영향을 받지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9079].desc
   EN: Gain +20% Cost after winning a combat Encounter. (Not affected by Starter Buffs or other E.G.O Gifts)
   PL: Punkty zdobywane po wygranej potyczce zwiększone o 20% (nie podlega wpływowi buffów startowych ani innych E.G.O Gift).

130. [AI · desc] 턴 시작 시, [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 모든 적(환상체일 경우, 모든 부위)의 [Combustion] 횟수가 6 증가하고 [Combustion] 위력 15를 무작위로 나누어 부여. (웨이브 당 최대 1회)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 더하기 코인 스킬의 최종 위력 +1, 코인 위력 +1, [Combustion] 위력 부여 값 +1, [Combustion] 횟수 부여 값 +1.\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Combustion] 위력, 횟수, 특수 화상을 부여하는 스킬로 합 승리 시, (남은 코인 수 + 1)만큼 대상 적에게 [Combustion] 위력을 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn' (except E.G.O Skills; except Backup Units)\n\nTurn Start: Inflict +6 [Combustion] Count to all enemies and randomly inflict a total of 15 [Combustion] Potency between all enemies (or all Abnormality Parts; once per wave)\n\nPlus Coin Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': Final Power +1, Coin Power +1, inflicted [Combustion] Potency +1, inflicted [Combustion] Count +1\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict (# of remaining Coins + 1) [Combustion] Potency to the target enemy.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury zwiększa Liczniki [Combustion] wszystkich wrogów o 6 i losowo dzieli 15 Moc [Combustion] między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) (do 1 raz na falę).\n\nUmiejętności z monetą Plus nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie: Moc Końcowa +1, Moc Monet +1, nakładana Moc [Combustion] +1, nakładany Licznik [Combustion] +1.\n- Umiejętności podstawowe z monetą Minus: zamiast Moc Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nPrzy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, nakłada (liczba pozostałych monet + 1) Moc [Combustion] na wroga.

131. [AI · desc] [VibrationExplosion]이 적용된 적에게 이번 턴에 [Vulnerable] 1 부여  (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9091].desc
   EN: Inflict 1 [Vulnerable] this turn to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała 1 [Vulnerable] w tej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Drżenia).

132. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Vibration] 위력 5, [Vibration] 횟수 5 부여. (웨이브 당 최대 1회)\n\n[VibrationExplosion]이 적용된 적에게 이번 턴과 다음 턴에 [Vibration] 위력 5, [Vulnerable] 2 부여 (공격 스킬을 사용하여 [VibrationExplosion] 부여 시, 스킬 당 최대 1회).\n\n이번 턴에 대상에게 [VibrationExplosion]을 3회 부여하였을 경우, 다음 턴 시작 시 대상을 흐트러뜨리고 현재 체력 기준 66%, 33%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nInflict 5 [Vibration] and +5 [Vibration] Count to all enemies. (or all Abnormality parts; once per wave)\n\nApply 5 [Vibration] Potency and 2 [Vulnerable] this turn and next turn to enemies affected by [VibrationExplosion]. (activates once per Attack Skill that triggers [VibrationExplosion])\n\nAfter triggering 3 [VibrationExplosion] to a target this turn, Stagger the target at the next Turn Start and add a new Stagger Threshold at 66% and 33% marks of the target's current HP. (once per Encounter)\n\nWhen triggering [Switch_Vibration] or [FusionVibration], inflict 1 [Vulnerable] (3 times per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególne Drżenie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury nakłada 5 Moc [Vibration] i 5 Liczniki [Vibration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie) (do 1 raz na falę).\n\nNakłada 5 Moc [Vibration] i 2 [Vulnerable] w tej i następnej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą [VibrationExplosion]).\n\nPo wywołaniu 3 [VibrationExplosion] na celu w tej turze, przełamana go na początku następnej tury i dodaje nowy Próg Przełamania przy 66% i 33% bieżącego HP celu (uruchamia się 1 raz na potyczkę).\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (do 3 razy na turę)

133. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 모든 아군이 [ChargeForceField] 7 얻음. (웨이브 당 최대 1회)\n\n턴 시작 시, 아군이 ([Charge] 횟수/5+1)만큼 [AttackDmgUp]를 얻음. (최대 9. 올림하여 처리. 특수 충전을 포함)\n\n각 인격마다 (이번 전투 동안 공격 스킬을 사용하여 누적 소모한 [Charge] 횟수/4)만큼 턴 시작 시, 공격 레벨 증가 얻음. ([Charge] 횟수 40 소모 시, 효과 최대)\n\n각 인격마다 [Charge] 횟수를 10 소모할 때마다 [Charge] 1 얻음. (전투당 인격별로 5회, 위력 고정인 특수 충전 제외)\n\n턴 시작시, 모든 아군이 자신의 [Charge] 위력 2 당 [Enhancement] 1 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain 7 [ChargeForceField]. (once per wave)\n\nTurn Start: all allies gain (([Charge] Count)/5 +1) [AttackDmgUp]. (max 9, rounded up; including 'Unique Charge')\n\nEach Identity gains (total [Charge] Count consumed by using Attack Skills during this Encounter / 4) Offense Level Up at Turn Start. (maxes out after consuming 40 [Charge] Count)\n\nEach Identity gains 1 [Charge] every time they consume 10 [Charge] Count. (5 times per Identity per Encounter; does not interact with 'Unique Charge' with fixed Potency)\n\nTurn Start: all allies gain 1 [Enhancement] for every 2 [Charge] Potency on their respective selves (max 3)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególny Ładunek, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury wszyscy sojusznicy zyskują 7 [ChargeForceField] (do 1 raz na falę).\n\nNa początku tury sojusznicy zyskują ((Liczniki [Charge])/5+1) [AttackDmgUp] (maks. 9, zaokrąglając w górę; wliczając Szczególny Ładunek).\n\nKażda Tożsamość na początku tury zyskuje Wzrost Poziomu Ataku równy (łącznie zużyte Liczniki [Charge] przez Umiejętności ataku podczas tej potyczki/4) (efekt osiąga maksimum po zużyciu 40 Liczników [Charge]).\n\nKażda Tożsamość zyskuje 1 [Charge] za każde zużyte 10 Liczników [Charge] (5 razy na potyczkę na Tożsamość; bez Szczególnego Ładunku z ustaloną Mocą).\n\nNa początku tury wszyscy sojusznicy zyskują 1 [Enhancement] za każde 2 Moc [Charge] (maks. 3)

134. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict (# of remaining Coins/2) [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, nakłada (pozostałe monety/2) Moc [Combustion] na wroga.

135. [AI · desc] 아군이 대상보다 정신력이 30 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 +7.5% (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].desc
   EN: If the ally has 30 or more SP than the target, deal +7.5% damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o 30 lub więcej wyższą niż cel, zadaje +7.5% obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie (Poczytalność wrogów bez niej liczona jako 0)

136. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 2회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 1, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 2 times per turn)\n\nIf the affected unit already has [Agility], gain 1 [Agility] and 2 [AttackUp] instead.
   PL: Przy nakładaniu Moc [Combustion], Licznika [Combustion] lub Szczególnego Oparzenia Umiejętnością wrogowi w stanie [Combustion] lub 'Szczególnego Oparzenia', zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, do 2 razy na turę).\n\nJeżeli jednostka ma już [Agility], efekt jest wzmocniony i zamiast tego zyskuje 1 [Agility] i 2 [AttackUp].

137. [AI · desc] 분노 공명이 3 이상이면 [Combustion] 위력, 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1\n- 분노 완전 공명 3 이상이거나 분노 공명이 6 이상이면, 대신 합 위력 +2\n\n[편성 1번, 2번 인격 전용 효과]\n\n아군이 적을 공격할 때 대상의 남은 체력이 최대 체력의 (보유한 [Combustion] 위력)% 이하일 경우 (환상체일 경우, 본체 체력으로 계산), [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬로 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].desc
   EN: At 3+ Wrath Reson., Skills that inflict [Combustion] Potency, Count, or Unique 'Burn' gain Clash Power +1\n- At 3+ Wrath A-Reson., or at 6+ Wrath Reson., gain +2 Clash Power instead\n\n[Effect applies only to #1, #2 Deployed Identities]\n\nWhen an ally attacks an enemy, if the target has ([Combustion] Potency on self)% or less HP(for Abnormalities, Core HP), deal +50% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'.
   PL: Przy Rezonansie Gniewu 3 lub wyższym Umiejętności nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie zyskują Moc Starcia +1\n- Przy Pełnym Rezonansie Gniewu 3 lub wyższym albo Rezonansie Gniewu 6 lub wyższym, zamiast tego Moc Starcia +2\n\n[Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nGdy sojusznik atakuje wroga, jeżeli pozostałe HP celu wynosi (posiadana Moc [Combustion])% Maks. HP lub mniej (w przypadku Anomalii — HP korpusu), zadaje +50% obrażeń Umiejętnościami ataku nakładającymi [Combustion]

138. [AI · desc] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (분노 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n분노 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Combustion] 횟수를 추가로 부여(E.G.O 등급에 비례하며 ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(공격 가중치/공격 대상 수x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].desc
   EN: Activates when using E.G.O Skills that apply [Combustion] Potency, Count, or 'Unique Burn'.\n\nGain Final Power equal to (Wrath E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nWrath E.G.O Skills: Inflict additional [Combustion] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on) and deal +(Atk Weight/# of attack targets x 20)% damage.
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Gniewu + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Gniewu: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Combustion] (zależnie od rangi E.G.O: ZAYIN 2, każda wyższa ranga +1) i zadaje +(Waga ataku/liczba celów x 20)% obrażeń

139. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (나태 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n나태 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Vibration] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(대상이 보유한 [Vibration] 위력 x1.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].desc
   EN: Activates when using E.G.O Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'.\n\nGain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nSloth E.G.O Skills: Inflict additional [Vibration] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +([Vibration] Potency on target x 1.5)% damage
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Vibration], Licznik [Vibration] lub Szczególne Drżenie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Lenistwa + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Lenistwa: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Vibration] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Moc [Vibration] celu x 1.5)% obrażeń

140. [AI · desc] 턴 종료 시 [Charge] 횟수가 3 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 3 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].desc
   EN: Turn End: If at less than 3 [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at 3+ [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż 3, zyskuje +3 Liczniki [Charge] na początku następnej tury (wliczając Szczególny Ładunek).\n\nPrzy 3 lub więcej: zyskuje 1 [AttackDmgUp] na początku następnej tury (wliczając Szczególny Ładunek).

141. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 [Charge] 횟수와 특수 충전의 합만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 1.5배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].desc
   EN: Turn End: heal HP and SP equal to the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn.\n\nIf this unit has 50%- remaining HP, boost the heal amount by x1.5.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe sumie Liczników [Charge] i Szczególnego Ładunku zużytych przez Umiejętności ataku w tej turze.\n\nPrzy HP ≤ połowy odzyskiwana wartość działa 1.5 razy mocniej.

142. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] 2 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때 대상의 스킬 1 합 위력 +1, 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn Start: The affected Identity gains 2 [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +10% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nNa początku tury objęta efektem Tożsamość zyskuje 2 [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególny Ładunek, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +10% obrażeń.

143. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 [Charge] 횟수와 특수 충전(위력 고정)의 합이 10 이상인 경우 발동. \n\n[Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n해당 스킬의 기본 위력이 5 미만일 경우 피해량 +25%, 기본 위력이 5 이상일 경우 더하기 코인 위력 추가로 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nActivates when the unit has 10+ ([Charge] Count + 'Unique Charge'(fixed Potency)) at Turn Start.\n\nPlus Coin Power +1 to Skill 3 that gains or consumes [Charge] Count or 'Unique Charge'(fixed Potency).\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nIf the said Skill has less than 5 Base Power, deal +25% damage; if it has 5+ Base Power, gain an additional Plus Coin Power +1.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUruchamia się na początku tury, jeżeli suma Liczników [Charge] i Szczególnego Ładunku (z ustaloną Mocą) wynosi co najmniej 10.\n\nUmiejętność 3 zyskująca lub zużywająca Licznik [Charge] lub Szczególny Ładunek (z ustaloną Mocą) zyskuje Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nJeżeli Moc Bazowa tej Umiejętności jest niższa niż 5, zadaje +25% obrażeń; jeżeli wynosi co najmniej 5, dodatkowo zyskuje Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\n※ Szczególny Ładunek posiadające jednocześnie Moc i Licznik liczone jako Liczniki Ładunku

144. [AI · simpleDesc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬 3의 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].simpleDesc[abilityID=9135].simpleDesc
   EN: Skill 3 that consumes [Charge] Count or 'Unique Charge' gain Coin/Base Power
   PL: Umiejętność 3 zużywająca Licznik [Charge] lub Szczególny Ładunek zyskuje Moc Monet/Bazowej

145. [AI · desc] [Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (질투 E.G.O 자원 +나머지 E.G.O 자원/3)만큼 최종 위력이 증가, 피해량 +50%\n\n질투 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Charge] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(보유한 [Charge] 횟수와 특수 충전(위력 고정)의 합x5)% (최대 200%).※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].desc
   EN: Activates when using E.G.O Awakening Skills that gain or consume [Charge] Count or 'Unique Charge'(fixed Potency).\n\nGain Final Power equal to (Envy E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nEnvy E.G.O Skills: gain additional [Charge] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(([Charge] Count on self + 'Unique Charge'(fixed Potency)) x 5)% damage. (200% max)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Uruchamia się przy użyciu Umiejętności Przebudzenia E.G.O zyskujących lub zużywających Licznik [Charge] lub Szczególny Ładunek (z ustaloną Mocą).\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Zazdrości + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Zazdrości: efekt jest wzmocniony i przed atakiem zyskuje dodatkowe Liczniki [Charge] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(suma posiadanych Liczników [Charge] i Szczególnego Ładunku (z ustaloną Mocą) x 5)% obrażeń (maks. 200%).※ Szczególny Ładunek posiadające jednocześnie Moc i Licznik liczone jako Liczniki Ładunku

146. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 1 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 75%로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 50% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 1 [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to 75% of Max HP. In return, take 50% less damage and receive 50% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and 1 Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują 1 [Agility] i Moc Starcia +2.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do 75% (utrzymywane lub odzyskiwane); w zamian otrzymują 50% mniej obrażeń i 50% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z E.G.O Gift).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia 1.

147. [AI · desc] [편성 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1 추가로 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn. (once per turn)\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] next turn. (once per turn)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nPrzy trafieniu wroga Umiejętnością Przebicia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (1 raz na turę).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] na następną turę (1 raz na turę).

148. [AI · desc] 관통 공격 스킬의 합 위력 +1\n\n[Bullet]을 소모하는 스킬의 피해량 +(40/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].desc
   EN: Pierce Skills gain Clash Power +1\n\nSkills that consume [Bullet] deal +(40/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Przebicia zyskują Moc Starcia +1\n\nUmiejętności zużywające [Bullet] zadają +(40/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

149. [AI · simpleDesc] 관통 공격 스킬의 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].simpleDesc[abilityID=9145].simpleDesc
   EN: Pierce Skills gain Clash Power +1
   PL: Umiejętności ataku Przebicia zyskują Moc Starcia +1

150. [AI · desc] [편성 3번, 4번 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].desc
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Przebicia zadają +20% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Przebicia zadają +10% obrażeń.

151. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n관통 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n관통 공격 스킬을 사용하여 합 승리 시 피해량 +15%, 해당 스킬로 적중 시 메인 공격 대상보다 속도가 빠르다면 피해량 +(메인 공격 대상과의 속도 차이x 2.5, 최대 35)% (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].desc
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nPierce Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Pierce Attack Skill(except E.G.O Skills), deal +15% damage with that Skill; On Hit with that Skill, if faster than the main target, deal +(Speed difference with the main target x 2.5)% damage(35% max)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności ataku Przebicia (z wliczeniem Umiejętności E.G.O) zyskują Moc Bazową +2, Moc Monety Plus +1 i Moc Monety Minus -1.\n\nPrzy wygranej Starciu Umiejętnością ataku Przebicia zadaje +15% obrażeń; przy trafieniu tą Umiejętnością, jeżeli jest szybsza niż główny cel, zadaje +(różnica Szybkości z głównym celem x 2.5, maks. 35)% obrażeń (poza Umiejętnościami E.G.O).

152. [AI · simpleDesc] 관통 공격 스킬 피해량 증가, 속도 차이에 비례하여 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=91471].simpleDesc
   EN: Pierce Attack Skills deal more damage; deal more damage based on the Speed difference
   PL: Umiejętności ataku Przebicia zadają więcej obrażeń; dodatkowo więcej obrażeń zależnie od różnicy Szybkości

153. [AI · simpleDesc] 관통 공격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=9147].simpleDesc
   EN: Pierce Attack Skill Power Up
   PL: Wzrost Mocy Umiejętności ataku Przebicia

154. [AI · desc] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].desc
   EN: Skills that inflict [Combustion] Potency, Count, or 'Unique Burn' gain Clash Power +1.
   PL: Umiejętności nakładające Moc/Licznik [Combustion] lub Szczególne Oparzenie zyskują Moc Starcia +1.

155. [AI · desc] 턴 시작 시, [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 최종 위력 +1\n\n[Combustion] 위력, 횟수, 특수 화상을 부여하는 스킬로 합 승리 시, (남은 코인 수/2+1)만큼 대상 적에게 [Combustion] 위력을 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nSkills that inflict [Combustion] Potency, Count, or 'Unique Burn': Final Power +1\n\nOn Clash Win with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': inflict ((# of remaining Coins / 2) +1) [Combustion] Potency on the target
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie: Moc Końcowa +1\n\nPrzy wygranej Starciu Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Oparzenie nakłada (pozostałe monety/2+1) Moc [Combustion] na wroga

156. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n이번 턴에 대상에게 [VibrationExplosion]을 6회 부여하였을 경우, 대상의 현재 체력 기준 0%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nWhen [VibrationExplosion] triggers on a target for the 6th time this turn, add an additional Stagger Threshold at 0% mark of their current HP (once per Encounter)\n\nInflict 1 [Vulnerable] when triggering [Switch_Vibration] or [FusionVibration] (once per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPo 6. nałożeniu [VibrationExplosion] na cel w tej turze dodaje nowy próg Przełamania przy 0% aktualnego HP celu (1 raz na walkę)\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (maks. 1 raz na turę)

157. [AI · simpleDesc] 파열 횟수 부여량 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=91691].simpleDesc
   EN: Inflict +1 more Rupture Count
   PL: Nakłada +1 więcej Liczników Rozerwania

158. [AI · simpleDesc] 파열 횟수 대신 파열 위력 소모
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=9169].simpleDesc
   EN: Consume Rupture Potency in place of Count
   PL: Zużywa Moc Rozerwania zamiast Liczników Rozerwania

159. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 아군이 ([Charge] 횟수/10)만큼 [AttackDmgUp]를 얻음 (최대 2, 올림하여 처리. 특수 충전을 포함)\n\n턴 종료 시 [ChargeForceField]이 없으면, [ChargeForceField] 1 얻음.\n\n각 인격마다 [Charge] 횟수를 20 소모할 때 [Charge] 위력 1 얻음. (전투당 인격별로 2회, 특수 충전은 적용되지 않음)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain ([Charge] Count/ 10) [AttackDmgUp]. (max 2, rounded up; including 'Unique Charge')\n\nTurn End: allies without [ChargeForceField] gain 1 [ChargeForceField].\n\nEach Identity gains 1 [Charge] Potency every time they consume 20 [Charge] Count. (2 times per Identity per Encounter; Unique Charge does not interact with this effect)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególny Ładunek, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury sojusznicy zyskują (Liczniki [Charge]/10) [AttackDmgUp] (maks. 2, w górę; wliczając Szczególny Ładunek)\n\nNa koniec tury, jeżeli jednostka nie ma [ChargeForceField], zyskuje 1 [ChargeForceField].\n\nZa każde zużycie 20 Liczników [Charge] Tożsamość zyskuje 1 Moc [Charge] (2 razy na walkę na Tożsamość; Szczególny Ładunek się nie liczy)

160. [AI · desc] 상점에서 E.G.O 기프트 강화 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9189].desc
   EN: Shop E.G.O Gift Enhance Cost -30%
   PL: Koszt ulepszania E.G.O Gift w Sklepie -30%

161. [AI · desc] 상점에서 E.G.O 기프트 구매 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9191].desc
   EN: Shop E.G.O Gift Purchase Cost -30%
   PL: Koszt kupowania E.G.O Gift w Sklepie -30%

162. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과 적용\n\n스테이지 시작 시, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well\n\nEncounter Start: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Przebicia i Uderzenia\n\nNa początku walki Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2).

163. [AI · desc] [편성 3번 인격 전용 효과]\n\n관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n[Agility]을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 [Agility] 값 x 3)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].desc
   EN: [Effects apply only to the #3 Deployed Identity]\n\nPierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nAt 3+ [Agility]: when attacking an enemy, deal +(10 + ([Agility] on self x 3))% more Pierce damage (max 25%).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nUmiejętności Przebicia zyskują Poziom Ataku +(liczba Umiejętności podstawowych ataku Przebicia) (identyczne Umiejętności liczone jako jedna; maks. 3).\n\nPrzy [Agility] co najmniej 3 przy atakowaniu wroga zadaje +(10+wartość [Agility] x 3)% więcej obrażeń Przebicia (maks. 25%).

164. [AI · simpleDesc] 신속을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 신속 값 x 3)% (최대 25%)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=91971].simpleDesc
   EN: At 3+ Haste: when attacking an enemy, deal +(10 + (Haste on self x 3))% more Pierce damage (max 25%).
   PL: Przy Pośpiechu co najmniej 3 zadaje +(10+wartość Pośpiechu x 3)% więcej obrażeń Przebicia (maks. 25%)

165. [AI · simpleDesc] 관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=9197].simpleDesc
   EN: Pierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)
   PL: Umiejętności Przebicia: Poziom Ataku +(liczba Umiejętności podstawowych ataku Przebicia) (identyczne jako jedna; maks. 3).

166. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 2 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; does not stack against the same enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well.\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Przebicia nakłada 1 Spętanie na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 2 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (1 raz na turę na Tożsamość).

167. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 자신이 보유한 부정적인 효과 수만큼 [AttackUp]를 얻음 (최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain (# of negative effects on self) [AttackUp]. (max 3)
   PL: Umiejętność 2 typu Przebicia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Przebicia\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują [AttackUp] w liczbie równej liczbie posiadanych ujemnych efektów (maks. 3).

168. [AI · desc] 관통 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 관통 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 관통 유형인 아군이 턴 시작 시 [PenetrateDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n회피 스킬 위력 +2. 아군 인격이 이번 턴 동안 회피를 2회 성공할 때마다 다음 턴에 [AttackDmgUp] 1 얻음 (최대 3).\n\n섕크 협회 소속 인격이 턴 시작 시 [PenetrateResultUp] 1, [PenetrateDamageUp] 2 얻음. 섕크 협회 소속 인격이 본인이 부여한 결투 선포, 점혈 또는 집중 공격을 보유한 적에게 기본 스킬로 공격 적중 시 피해를 입혔다면, 다음 턴에 [PenetrateDamageUp] 2, [Agility] 1 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].desc
   EN: Pierce Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Pierce base Attack Skills this turn. (max 3)\n\nAllies with Pierce Attack Type for all of their base Attack Skills gain 2 [PenetrateDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nEvade Skill Power +2. Every time an allied Identity successfully Evades 2 times within a single turn, they gain 1 [AttackDmgUp] next turn (max 3)\n\nAt Turn Start, Cinq Association Identities gain 1 [PenetrateResultUp] and 2 [PenetrateDamageUp]; if a Cinq Association Identity, using Base Skills to attack, dealt damage On Hit against an enemy inflicted by their 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 [PenetrateDamageUp] and 1 [Agility] next turn. (once per Identity per turn)
   PL: Moc Starcia podstawowych Umiejętności ataku Przebicia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających podstawowych Umiejętności ataku Przebicia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie podstawowe Umiejętności ataku są typu Przebicia, zyskują na początku tury 2 [PenetrateDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nMoc Umiejętności Uniku +2. Za każde 2 udane Uniki sojuszniczej Tożsamości w tej turze zyskuje ona 1 [AttackDmgUp] na następną turę (maks. 3).\n\nTożsamości Stowarzyszenia Cinq zyskują na początku tury 1 [PenetrateResultUp] i 2 [PenetrateDamageUp]. Przy trafieniu podstawową Umiejętnością wroga posiadającego Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak nałożone przez tę Tożsamość, jeżeli zadano obrażenia, zyskuje ona 2 [PenetrateDamageUp] i 1 [Agility] na następną turę (1 raz na turę na Tożsamość).

169. [AI · simpleDesc] 회피 스킬 위력 증가. 회피 3회 성공시마다 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92002].simpleDesc
   EN: Gain Evade Skill Power. Gain Pierce DMG Up after every 3 successful Evade
   PL: Wzrost Mocy Umiejętności Uniku. Za każde 3 udane Uniki Wzrost Obrażeń Przebicia

170. [AI · simpleDesc] 관통 위력 증가, 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92003].simpleDesc
   EN: Gain Pierce Power Up and deal more Pierce damage
   PL: Wzrost Mocy Przebicia i Wzrost Obrażeń Przebicia

171. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 버린 스킬의 등급만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain (rank of the Discarded Skill) Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max 3)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Przebicia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy Rangi odrzuconej Umiejętności (liczone wg najwyższej rangi; maks. 3).

172. [AI · desc] 1등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9991].desc
   EN: Counts as a Tier 1 E.G.O Gift. Can be sold at a Shop or be used as an ingredient for Fusion.
   PL: Liczy się jako E.G.O Gift 1. stopnia; można ją sprzedać w Sklepie lub użyć jako składnika Fuzji.

173. [AI · desc] 2등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9992].desc
   EN: Counts as a Tier 2 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift 2. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

174. [AI · desc] 3등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9993].desc
   EN: Counts as a Tier 3 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift 3. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

175. [AI · desc] 4등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9994].desc
   EN: Counts as a Tier 4 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift 4. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

176. [AI · desc] 5등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9995].desc
   EN: Counts as a Tier 5 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift 5. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

177. [AI · desc] 턴 시작 시, [Combustion] 및 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬(E.G.O 스킬 포함) 적중 시 대상의 [Combustion] 횟수가 3 이상이면, 대상의 [Combustion]을 1회 발동함. ([Combustion] 횟수 1 감소, 스킬당 1회 발동)\n\n턴 종료시, [Combustion] 횟수를 3 이상 보유한 적이 [Combustion]을 1회 더 발동함 ([Combustion] 횟수 1 감소)\n\n[Combustion] 상태인 적이 사망하였을 경우(환상체일 경우, 본체 사망 시), 남은 [Combustion] 위력 수치만큼을 다음 턴 시작 시 [Combustion] 위력 수치가 제일 적은 적 중 하나에게 부여.\n\n턴 시작 시 [Combustion] 상태인 적에게 이번 턴 동안 [AttackDown] 4 부여\n\n[Combustion]을 보유한 적이 사망하였을 경우, 다음 턴 시작시, [Combustion] 부여 스킬을 보유한 아군 (사망한 적의 [Combustion] 위력/15)명이 [AttackDmgUp] 2 얻음. (턴 당 1회 발동)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nOn Hit with a Skill(including E.G.O Skills): if the target has 3+ [Combustion] Count, activate [Combustion] once on the target. (target loses 1 [Combustion] Count; activates once per Skill)\n\nTurn End: targets with 3+ [Combustion] Count activates [Combustion] one more time (target loses 1 [Combustion] Count)\n\nIf a target with [Combustion] is defeated(for Abnormalities, when the Core is defeated), inflict its remaining [Combustion] Potency to one of the enemies with the least [Combustion] Potency at the next Turn Start.\n\nTurn Start: for this turn, inflict 4 [AttackDown] to enemies with [Combustion]\n\nIf a target with [Combustion] is defeated, at the next Turn Start, (defeated enemy's [Combustion] Potency / 15) allies with Skills that inflict [Combustion] gain 2 [AttackDmgUp]. (once per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające [Combustion] lub Szczególne Oparzenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPrzy trafieniu Umiejętnością (z wliczeniem Umiejętności E.G.O), jeżeli cel ma co najmniej 3 Liczniki [Combustion], wywołuje [Combustion] na celu 1 raz (Liczniki [Combustion] maleją o 1; wywoływane 1 raz na Umiejętność)\n\nNa koniec tury wrogowie z co najmniej 3 Licznikami [Combustion] wywołują [Combustion] 1 dodatkowy raz (Liczniki [Combustion] maleją o 1)\n\nGdy ginie wróg w stanie [Combustion] (w przypadku Anomalii — śmierć korpusu), na początku następnej tury nakłada Moc [Combustion] równą pozostałej Mocy [Combustion] na 1 wroga z najniższą Mocą [Combustion]\n\nNa początku tury nakłada 4 [AttackDown] na wrogów w stanie [Combustion] na czas tej tury\n\nGdy ginie wróg z [Combustion], na początku następnej tury (liczba pozostałej Mocy [Combustion] pokonanego wroga/15) sojuszników z Umiejętnościami nakładającymi [Combustion] zyskuje 2 [AttackDmgUp] (1 wywołanie na turę)

178. [AI · simpleDesc] 사망한 적의 남은 화상 위력 수치만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91582].simpleDesc
   EN: Inflict [Combustion] Potency equal to (remaining [Combustion] Stack on defeated enemy)
   PL: Nakłada Moc [Combustion] równą pozostałej Mocy Oparzenia pokonanego wroga

179. [AI · simpleDesc] 진동 횟수를 소모하는 스킬 포함 나태 공명 3 이상으로 합 승리 시, 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=91631].simpleDesc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count and is a part of a 3+ Sloth Reson.: inflict +3 [Vibration] Count
   PL: Przy wygranej Starciu Umiejętnością zużywającą Liczniki Drżenia i Rezonansie Lenistwa 3 lub wyższym, zwiększa Liczniki [Vibration] celu o 3

180. [AI · simpleDesc] 진동 횟수를 소모하는 스킬로 합 승리 시, 대상의 [Vibration] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=9163].simpleDesc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count, inflict +2 [Vibration] Count
   PL: Przy wygranej Starciu Umiejętnością zużywającą Liczniki Drżenia, zwiększa Liczniki [Vibration] celu o 2

181. [AI · simpleDesc] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=91641].simpleDesc ; dataList[id=9166].simpleDesc[abilityID=91662].simpleDesc ; dataList[id=9167].simpleDesc[abilityID=91672].simpleDesc
   EN: When winning a Clash with a Skill that consumes [Vibration] Count: gain [Vibration] Count
   PL: Gdy pokona wroga lub przełamie go Umiejętnością zużywającą Liczniki Drżenia, zwiększa Liczniki Drżenia

182. [AI · simpleDesc] 자신의 진동 횟수가 8 이상이면, 합 위력 +1
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=9164].simpleDesc
   EN: At 8+ Tremor Count, Clash Power +1
   PL: Przy co najmniej 8 własnych Licznikach Drżenia Moc Starcia +1

183. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하거나 자신의 [Vibration] 횟수를 소모하는 스킬로 합 승리 시 남은 코인만큼 대상에게 [Vibration] 위력 부여. 자신의 진동 횟수 증가 (스킬당 자신의 진동 횟수 최대 3 증가). 대상에게 [Vibration]이 없으면, 대상의 [Vibration] 횟수 3 증가.\n\n턴 시작 시 [ParryingResultUp]를 1 + (자신의 [Vibration] 횟수/5)만큼 얻음. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)\n\n스킬의 피해량 +(자신이 소모한 [Vibration] 횟수 + 적이 보유한 [Vibration] 위력 + 5)% (E.G.O 스킬 제외, 최대 50%)\n대상에게 [VibrationNesting]이 있을 때, 그 대상에게 중첩되지 않은 유형의 [Vibration]으로 [Switch_Vibration], [FusionVibration]을 사용하면, 턴 종료 시 대상이 보유한 [VibrationNesting]을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that inflicts [Vibration] Potency or Count, or consumes [Vibration] Count on self: inflict (# of remaining Coins) [Vibration] Potency against the target and gain (# of remaining Coins) Tremor Count (max +3 Tremor Count gained per Skill). If the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain (1 + ([Vibration] Count on self / 5)) [ParryingResultUp]. (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: when defeating or Staggering a target, gain ([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)\n\nSkills deal +([Vibration] consumed on self + [Vibration] Potency on the enemy + 5)% damage (except E.G.O Skills; max 50%)\nWhen the target has [VibrationNesting], when triggering either [Switch_Vibration] or [FusionVibration] against the enemy with a type of [Vibration] they don't have in their [VibrationNesting], extend the [VibrationNesting] on target at Turn End to the next turn
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych; nie uruchamia się dla Tożsamości zyskujących same Liczniki [Vibration])\n\nPrzy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Liczniki [Vibration] albo zużywającą własne Liczniki [Vibration] nakłada na cel Moc [Vibration] równą pozostałym monetom; zwiększa własne Liczniki Drżenia (maks. +3 Liczników Drżenia na Umiejętność). Jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3.\n\nNa początku tury zyskuje 1 [ParryingResultUp] + (własne Liczniki [Vibration]/5) (maks. 3)\n\nPrzy użyciu Umiejętności zużywającej własne Liczniki [Vibration], gdy pokona wroga lub przełamie go, zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/2) (1 raz na Umiejętność)\n\nUmiejętność zadaje +(zużyte własne Liczniki [Vibration] + Moc [Vibration] wroga + 5)% obrażeń (poza Umiejętnościami E.G.O; maks. 50%)\nGdy cel ma [VibrationNesting] i użyto [Switch_Vibration] lub [FusionVibration] typu [Vibration] nienakładającego się z typem celu, na koniec tury przedłuża [VibrationNesting] celu na następną turę

184. [AI · simpleDesc] 턴 시작 시 합 위력 증가를 자신의 진동 횟수에 비례하여 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91671].simpleDesc
   EN: Turm Start: gain Clash Power Up based on Tremor Count on self
   PL: Na początku tury zyskuje Wzrost Mocy Starcia proporcjonalny do Liczników Drżenia

185. [AI · simpleDesc] 자신의 진동 횟수를 소모하는 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91673].simpleDesc
   EN: Skills that consume [Tremor] Count deal more damage
   PL: Umiejętności zużywające własne Liczniki Drżenia zadają więcej obrażeń

186. [AI · simpleDesc] 턴 종료 시 대상이 보유한 진동 - 중첩을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91674].simpleDesc
   EN: Extends the Tremor - Superposition on target at Turn End until next turn
   PL: Na koniec tury przedłuża Drżenie - Superpozycja celu na następną turę

187. [AI · simpleDesc] 합 승리 시, 남은 코인만큼 진동 부여. 대상에게 [Vibration]이 없으면, 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=9167].simpleDesc
   EN: On Clash Win, inflict Tremor equal to the # of remaining Coins. If the target does not have [Vibration], inflict Tremor Count
   PL: Przy wygranej Starciu nakłada Drżenie równe pozostałym monetom. Jeżeli cel nie ma [Vibration], zwiększa Liczniki Drżenia

188. [AI · simpleDesc] 파열 효과가 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=9170].simpleDesc
   EN: Rupture effects deal +100% damage against Shields
   PL: Efekty Rozerwania zadają +100% obrażeń Tarczom

189. [AI · desc] 턴 시작 시, [Burst] 위력, [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +150%\n\n턴 시작 시, [Burst] 상태인 적 또는 부위의 공격 레벨과 방어 레벨이 (3 + [Burst] 위력/2) 만큼 감소. (최대 6)\n\n스킬 효과로 [Burst] 위력, [Burst] 횟수를 부여할 때마다 대상에게 [Burst] 위력 2, [Burst] 횟수 1 부여. 대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 2 부여.\n\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\n[Burst] effects deal +150% damage against enemy Shield\n\nTurn Start: enemies or Parts with [Burst] lose (3 + ([Burst] Potency / 2)) Offense Level and Defense Level. (max 6)\n\nWhen inflicting [Burst] Potency or Count with Skill effects, inflict 2 [Burst] Potency and +1 [Burst] Count against the target. If the target has less than 15 [Burst] Potency, inflict 2 additional [Burst] Potency.\n\nCoin Power +1 for Plus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Liczniki [Burst], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nEfekty [Burst] zadają +150% obrażeń Tarczom wroga\n\nNa początku tury Poziom Ataku i Poziom Obrony wrogów lub Partii w stanie [Burst] maleje o (3 + Moc [Burst]/2) (maks. 6)\n\nZa każde nałożenie Mocy [Burst] lub Liczników [Burst] efektem Umiejętności nakłada na cel 2 Moc [Burst] i 1 Licznik [Burst]. Jeżeli cel ma Moc [Burst] niższą niż 15, przy nakładaniu Mocy [Burst] nakłada dodatkowo 2 Moc [Burst].\n\nUmiejętności monety Plus nakładające Moc [Burst], Liczniki [Burst] lub Szczególne Rozerwanie zyskują Moc Monet +1\nUmiejętności monety Minus nakładające Moc [Burst], Liczniki [Burst] lub Szczególne Rozerwanie zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)

190. [AI · desc] 자신의 [Charge] 횟수를 7 이상 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/4)만큼 자신의 [Charge] 횟수 증가 (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].desc
   EN: Attack End with a Skill Attack that consumed 7+ [Charge] Count on self: if the target is defeated, gain ([Charge] Count consumed by the Skill / 4) [Charge] Count (including 'Unique Charge')
   PL: Na koniec ataku Umiejętnością zużywającą co najmniej 7 własnych Liczników [Charge], jeżeli cel ginie, zwiększa własne Liczniki [Charge] o (zużyte przez tę Umiejętność Liczniki [Charge]/4) (wliczając Szczególny Ładunek)

191. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n자신의 [Charge] 횟수를 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/3)만큼 자신의 [Charge] 횟수 증가\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 3 증가. 턴 시작 시 충전 횟수가 3 이상인 경우, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nAttack End with a Skill Attack that consumes [Charge] Count on self: If the target is defeated, gain ([Charge] Count consumed by the Skill / 3) [Charge] Count\n\nTurn Start: At less than 3 [Charge] Count, gain +3 [Charge] Count\nTurn Start: At 3+ [Charge] Count, gain 1 [AttackDmgUp]
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególny Ładunek, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa koniec ataku Umiejętnością zużywającą własne Liczniki [Charge], jeżeli cel ginie, zwiększa własne Liczniki [Charge] o (zużyte przez tę Umiejętność Liczniki [Charge]/3)\n\nNa początku tury przy Licznikach [Charge] niższych niż 3, zyskuje +3 Liczniki [Charge]. Na początku tury przy Licznikach Ładunku co najmniej 3, zyskuje 1 [AttackDmgUp].

192. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 5 증가. 턴 시작 시 충전 횟수가 5 이상인 경우, 속도 최솟값, 속도 최댓값 +2, [Enhancement] 1, [AttackDmgUp] 2 얻음. (특수 충전을 포함)\n\n모든 아군이 전투 참여 턴 시작 시 [ShareCharge]를 얻음.\n\n자신의 [Charge] 횟수를 소모하거나 얻는 스킬 3 공격 종료 시 대상이 사망하였거나 [Charge]이 3 이상이면, 스킬 3 1개를 다음 턴에 사용할 스킬 목록에 추가함. (아군 당 턴 당 1회 발동. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: At less than 3 [Charge] Count, gain +5 [Charge] Count.\nTurn Start: At 5+ [Charge] Count, gain +2 min/max Speed, 1 [Enhancement], and 2 [AttackDmgUp]. (including 'Unique Charge')\n\nAll allies on the field gain [ShareCharge] at Turn Start.\n\nAttack End with a Skill 3 that consumes or gains [Charge] Count on self: If the target is defeated, or if the ally who used the Skill is at 3+ [Charge], they add 1 Skill 3 to the list of Skills for the next upcoming turn. (once per turn for each ally; including 'Unique Charge')
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególny Ładunek, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury przy Licznikach [Charge] niższych niż 3, zyskuje +5 Liczniki [Charge]. Na początku tury przy Licznikach Ładunku co najmniej 5, zyskuje minimalną i maksymalną Szybkość +2, 1 [Enhancement] i 2 [AttackDmgUp] (wliczając Szczególny Ładunek).\n\nWszyscy sojusznicy na polu zyskują [ShareCharge] na początku tury.\n\nNa koniec ataku Umiejętnością 3 zużywającą lub zyskującą Liczniki [Charge], jeżeli cel ginie lub Liczniki [Charge] wynoszą co najmniej 3, dodaje 1 Umiejętność 3 do listy Umiejętności na następną turę (1 wywołanie na turę na sojusznika; wliczając Szczególny Ładunek)

193. [AI · desc] 모든 기프트 구매 및 강화 비용이 1로 고정됨.\n\n보유한 코스트 500 당 모든 아군이 [AttackUp] 1 얻음 (최대 20)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].desc
   EN: Fix all E.G.O Gift Purchase & Enhancement Cost to 1.\n\nAllies gain 1 [AttackUp] for every 500 Cost on self (max 20)
   PL: Koszt zakupu i ulepszania wszystkich E.G.O Gift jest ustalony na 1.\n\nWszyscy sojusznicy zyskują 1 [AttackUp] za każde 500 Kosztu (maks. 20)

194. [AI · desc] [Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 1 부여 (스킬 당 3회 발동. 특수 충전을 포함)\n\n[Burst], [Charge]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n- 6인 이상\n적에게 [Burst] 피해를 입히면, [Charge] 횟수 1 증가 (스킬 당 3회)\n\n- 8인 이상\n[Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 횟수 1 증가 (스킬 당 3회. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].desc
   EN: On Hit with Skills that consume [Charge] Count: inflict 1 [Burst] (3 times per Skill; including 'Unique Charge')\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Charge]. (except E.G.O Skills; counts all units in the Team)\n\n- At 6+...\nWhen dealing [Burst] damage to enemies, gain +1 [Charge] Count (3 times per Skill)\n\n- At 8+...\nOn Hit with Skills that consume [Charge] Count, inflict +1 [Burst] Count (3 times per Skill; including 'Unique Charge')
   PL: Przy trafieniu Umiejętnością zużywającą Liczniki [Charge], nakłada 1 [Burst] (3 wywołania na Umiejętność; wliczając Szczególny Ładunek)\n\nEfekty tego Daru są wzmocnione w zależności od liczby Tożsamości w zespole z Umiejętnościami ataku nakładającymi [Burst] lub zyskującymi [Charge] (poza Umiejętnościami E.G.O; wlicza wszystkie jednostki zespołu).\n\n- Przy co najmniej 6 Tożsamościach\nPrzy zadaniu obrażeń [Burst] wrogowi, zwiększa Liczniki [Charge] o 1 (3 razy na Umiejętność)\n\n- Przy co najmniej 8 Tożsamościach\nPrzy trafieniu Umiejętnością zużywającą Liczniki [Charge], zwiększa Liczniki [Burst] o 1 (3 razy na Umiejętność; wliczając Szczególny Ładunek)

195. [AI · simpleDesc] 충전 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980202].simpleDesc
   EN: Gain +1 Charge Count
   PL: Zwiększa Liczniki Ładunku o 1

196. [AI · simpleDesc] 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980203].simpleDesc ; dataList[id=9803].simpleDesc[abilityID=980303].simpleDesc
   EN: Inflict +1 Rupture Count
   PL: Zwiększa Liczniki Rozerwania o 1

197. [AI · simpleDesc] 파열 1 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=9802].simpleDesc
   EN: Inflict 1 Rupture
   PL: Nakłada 1 Rozerwanie

198. [AI · simpleDesc] 파열 위력 3 부여, 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=9803].simpleDesc
   EN: Inflict 3 Rupture Potency and +1 Rupture Count
   PL: Nakłada 3 Moc Rozerwania i zwiększa Liczniki Rozerwania o 1

199. [AI · simpleDesc] 진동 폭발 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=92141].simpleDesc
   EN: Tremor Burst increases Stagger threshold further
   PL: Wybuch Drżenia dodatkowo podnosi Próg Przełamania

200. [AI · simpleDesc] 화상 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=9214].simpleDesc
   EN: Inflict Burn
   PL: Nakłada Oparzenie

201. [AI · desc] [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 합 위력 +2, 피해량 +30%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].desc
   EN: Skill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn': Clash Power +2 and deal +30% damage
   PL: Umiejętności 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Oparzenie zyskują Moc Starcia +2 i +30% obrażeń

202. [AI · desc] 턴 시작 시, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n리우 협회 소속 인격의 기본 공격 스킬의 더하기 코인 위력 +2 (빼기 코인 스킬일 경우, 기본 위력 +(8/코인 수) (최소 1, 소수점 버림))\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3이 아닌 스킬의 피해량 +20%. (E.G.O 스킬 포함)\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 더하기 코인 위력 +1 (빼기 코인 스킬일 경우, 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)), 피해량 +30%.\n- 동일한 소속 인격을 편성한 수당 해당 소속 인격의 해당 스킬 피해량 5% 증가 (최대 20%, 대기 인원 포함)\n\n턴 종료 시 정신력이 가장 낮은 아군 2명의 정신력 8 회복\n- 대상의 정신력이 0 이하면, 추가로 5 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nLiu Association Identities: Base Attack Skills gain Plus Coin Power +2 (Minus Coin Skills gain Base Power +(8 / # of Coins) (min 1; rounded down))\n\nNon-Skill 3 Skills (including E.G.O Skills) that inflict [Combustion] Potency, Count or 'Unique Burn' deal +20% damage\n\nSkill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn' gain Plus Coin Power +1 (Minus Coin Skills gain Base Power +(4 / # of Coins) (min 1; rounded down)) and deal +30% damage \n- Identities in a faction deal +5% damage for every same-faction Identity in the Team (max 20%; including Backup Units)\n\nTurn End: 2 allies with the least SP heal 8 SP\n- If affected allies are at 0 SP or lower, heal 5 additional SP
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Oparzenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; bez jednostek zapasowych)\n\nPodstawowe Umiejętności ataku Tożsamości Stowarzyszenia Liu zyskują Moc Monety Plus +2 (Umiejętności monety Minus zyskują Moc Bazową +(8/liczba monet) (min. 1, zaokrąglając w dół))\n\nUmiejętności inne niż Umiejętność 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Oparzenie zadają +20% obrażeń (wliczając Umiejętności E.G.O).\n\nUmiejętności 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Oparzenie zyskują Moc Monety Plus +1 (Umiejętności monety Minus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)) i zadają +30% obrażeń.\n- Za każdą Tożsamość tego samego Stowarzyszenia w zespole Umiejętności te zadają +5% obrażeń (maks. 20%, z jednostkami zapasowymi)\n\nNa koniec tury 2 sojuszników o najniższej Poczytalności odzyskuje 8 Poczytalności\n- Jeżeli Poczytalność celu wynosi 0 lub mniej, odzyskuje dodatkowo 5

203. [AI · simpleDesc] 화상 횟수 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=92211].simpleDesc
   EN: Reduce Burn Count
   PL: Zmniejsza Liczniki Oparzenia

204. [AI · simpleDesc] 출혈, 화상 횟수 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=9221].simpleDesc
   EN: Inflict Bleed Count and Burn Count
   PL: Zwiększa Liczniki Krwawienia i Oparzenia

205. [AI · desc] 전투 시작 시 보호막이 있으면, [CriticalDamageUp] 1 얻음\n아군의 스킬이 크리티컬 적중 시, 다음 턴에 해당 아군이 ([Breath] 수치/5)만큼 보호막을 얻음 (최대 15)\n\n[거미집 소지 제자 싱클레어 전용 효과]\n전투 종료 시, 자신의 [Breath] 횟수가 30을 초과하면, [Breath] 횟수를 10 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 (턴당 1회)\nE.G.O 기프트 ‘캐스크 스피리츠’의 효과 중 전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 효과를 적용 받지 않음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].desc
   EN: Combat Start: Allies with Shield gain 1 [CriticalDamageUp]\nOn Crit with ally Skill, said ally gains Shield equal to ([Breath] / 5) for the next turn (max 15)\n\n[The House of Spiders: The Pinky Apprentice Sinclair exclusive effect]\nCombat End: At more than 30 [Breath] Count, consume 10 [Breath] Count to Discard 1 Skill of the lowest Rank in all of this unit's Skill Slots (once per turn)\n\nAmong the E.G.O Gift "Cask Spirits" effects, the following does not apply to this unit:\n"Combat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to Discard 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)"
   PL: Na początku walki sojusznicy z Tarczą zyskują 1 [CriticalDamageUp]\nPrzy trafieniu Umiejętnością sojusznika z Trafieniem Krytycznym, ta Tożsamość zyskuje Tarczę równą (wartość [Breath]/5) na następną turę (maks. 15)\n\n[Efekt wyłącznie dla Domu Pająków: Ucznia z Małego Palca Sinclaira]\nNa koniec walki, jeżeli Liczniki [Breath] przekraczają 30, zużywa 10 Liczników [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności (1 raz na turę)\nNie stosuje efektu E.G.O Gift „Trunek z Beczki”: na koniec walki, jeżeli Moc [Breath] przekracza 40, zużycia 15 Mocy [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności

206. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군이 받는 피해 20% 증가, 합위력 -1
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nFor all allies: Take +20% damage, Clash Power -1
   PL: Po 6 wygranych walkach ten E.G.O Gift się zmienia\n{0}\n\nWszyscy sojusznicy otrzymują +20% obrażeń, Moc Starcia maleje o 1

207. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군의 속도 최소, 최댓값 5 감소 (1미만으로 내려가지 않음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nMin & Max Speed -5 for all allies (this effect cannot reduce Speed below 1)
   PL: Po 6 wygranych walkach ten E.G.O Gift się zmienia\n{0}\n\nMin. i Maks. Szybkość wszystkich sojuszników maleje o 5 (nie maleje poniżej 1)

208. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n턴 시작 시 흐트러짐 상태가 아닌 무작위 아군 1명 강제 흐트러짐 발생
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nTurn Start: A random ally who is not Staggered enters a forced Stagger state
   PL: Po 6 wygranych walkach ten E.G.O Gift się zmienia\n{0}\n\nNa początku tury 1 losowy sojusznik nieprzełamany doznaje wymuszonego Przełamania

209. [AI · desc] 층 클리어 시 보유한 코스트가 1.5배씩 늘어남\n\n- 보유한 기프트 개수 1개당, 피해량 0.5% 증가 (현재 {0}%. 최대 100%)\n- 보유한 기프트 개수 20개당, 턴 시작 시 [Enhancement] 1 얻음 (현재 {1} 얻음. 최대 10)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].desc
   EN: Multiply Cost owned by 1.5 upon clearing a Floor\n\n- Deal +0.5% damage for every E.G.O Gift owned (Current: +{0}%; max 100%)\n- Turn Start: Gain 1 [Enhancement] for every 20 E.G.O Gift owned (Current Stack: {1}; max 10)
   PL: Po ukończeniu piętra posiadany Koszt rośnie 1,5 razy\n\n- Za każdy posiadany E.G.O Gift obrażenia +0,5% (obecnie {0}%. maks. 100%)\n- Za każde 20 posiadanych E.G.O Gift na początku tury zyskuje 1 [Enhancement] (obecnie zyskuje {1}. maks. 10)

210. [AI · name] 보급형 K사 앰플
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9250].name
   EN: Mid-range K Corp. Ampule
   PL: Ampułka Seryjna K Corp.

211. [AI · desc] N사 광신도 소속이면, 기본 스킬의 기본 위력 +3\n\nN사 광신도 소속 인격이 [AssemblePersonality]을 얻을 때, 모든 N사 광신도 소속 인격도 해당 수치만큼 [AssemblePersonality] 얻음 (턴당 1회, 본인 포함)\n- 색욕 완전 공명이 있으면, 부여량 3배로 적용\n\n스테이지 시작시 모든 적에게 [NailPersonality] 2 부여\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상과 기본 스킬로 합 진행 시 [Laceration] 3 부여 (스킬당 1회)\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상에게 기본 스킬로 가하는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9252].desc
   EN: <noparse>N Corp. Fanatic</noparse> Identities: Base Skills gain Base Power +3\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity gains [AssemblePersonality], all <noparse>N Corp. Fanatic</noparse> Identities gain the same Stack of [AssemblePersonality] (once per turn including the first unit)\n- If there is a Lust A-Reson., triple the Stack gained\n\nEncounter Start: Inflict 2 [NailPersonality] on all enemies\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity uses a Base Skill to Clash against a target that has [NailPersonality], inflict 3 [Laceration] (once per Skill)\n\n<noparse>N Corp. Fanatic</noparse> Identities deal +100% damage using Base Skills against targets that have [NailPersonality]
   PL: Jeżeli Tożsamość jest Fanatykiem N Corp., podstawowe Umiejętności zyskują Moc Bazową +3\n\nGdy Tożsamość Fanatyka N Corp. zyskuje [AssemblePersonality], wszystkie Tożsamości Fanatyków N Corp. zyskują tę samą liczbę [AssemblePersonality] (1 raz na turę, wliczając jednostkę)\n- Przy Pełnym Rezonansie Żądzy wartość nakładana jest 3 razy większa\n\nNa początku spotkania nakłada 2 [NailPersonality] na wszystkich wrogów\n\nGdy Tożsamość Fanatyka N Corp. prowadzi Starcie podstawową Umiejętnością z celem mającym [NailPersonality], nakłada 3 [Laceration] (1 raz na Umiejętność)\n\nTożsamości Fanatyków N Corp. zadają +100% obrażeń podstawową Umiejętnością celom posiadającym [NailPersonality]

212. [AI · desc] [Vibration] 횟수나 [Charge] 횟수를 소모하는 기본 스킬의 피해량 +20% (특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)\n\n기본 스킬로 [Vibration] 횟수나 [Charge] 횟수를 소모했으면, 스킬 종료 시 소모한 횟수의 절반 돌려받음 (최소 1, 소수점 <noparse>버림</noparse>, 특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9254].desc
   EN: Base Skills that consume [Vibration] Count or [Charge] Count deal +20% damage (including 'Unique Charge'; excluding 'Unique Charge'(fixed Potency))\n\nWhen consuming [Vibration] Count or [Charge] Count by using Base Skills, regain the half of consumed Count at Skill End (min 1, rounded down; including 'Unique Charge', excluding 'Unique Charge'(fixed Potency))
   PL: Podstawowe Umiejętności zużywające Liczniki [Vibration] lub Liczniki [Charge] zadają +20% obrażeń (wliczając Szczególny Ładunek; z pominięciem Szczególnego Ładunku o zablokowanej Mocy)\n\nJeżeli podstawowa Umiejętność zużyła Liczniki [Vibration] lub Liczniki [Charge], na koniec Umiejętności odzyskuje połowę zużytych Liczników (min. 1, zaokrąglając w dół; wliczając Szczególny Ładunek; z pominięciem Szczególnego Ładunku o zablokowanej Mocy)

213. [AI · desc] 적에게 [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 기본 스킬로 합 승리시 아래 특수 <noparse>진동</noparse> 중 무작위 특수 <noparse>진동</noparse>으로 [FusionVibration] (턴당 최대 1회)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9255].desc
   EN: On Clash Win using a Base Skill that inflicts [Vibration] Potency, Count, or 'Unique Tremor' against an enemy, trigger [FusionVibration] into a random 'Unique Tremor' from the following (once per turn):\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   PL: Przy wygranej Starciu podstawową Umiejętnością nakładającą Moc [Vibration], Liczniki [Vibration] lub Szczególny <noparse>Drżenie</noparse> na wroga, wywołuje [FusionVibration] w losowy Szczególny <noparse>Drżenie</noparse> spośród poniższych (maks. 1 raz na turę)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]

214. [AI · name] N사 고정팀 가방
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9275].name
   EN: N Corp. Service des Clous Briefcase
   PL: Walizka Pinframing N Corp.

215. [AI · desc] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3\n참격 스킬 공격 레벨 +2\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).\n\n[Breath] 1당, 참격 스킬의 피해량 +1.5% (최대 30%)\n\n검계 소속 인격을 제외한 편성 순서가 가장 빠른 S사 소속 인격 1인을 검계 소속으로 취급하고, 매 턴 [BongukGiftEnhance] 부여\n\n턴 시작시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n- 전투 시작 시 분노, 오만 스킬을 장착한 검계 소속 아군 인격에게 [BongukGiftEnhance] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].desc
   EN: If an enemy has 1.5 or lower Slash Resist., Slash Resist. +0.3\nSlash Skills gain Offense Level +2\nWhen attacking enemies that are Weak (greater than 1.0 Resist.; Staggered states do not count) to Slash, deal +(5 + (target's Slash Resist. x 10))% damage (max 25%)\n\nSlash Skills deal +1.5% damage for every [Breath] (max 30%)\n\nCount 1 non-Blade Lineage S Corp. Identity with the earliest Deployment order as a Blade Lineage Identity and apply [BongukGiftEnhance] on it every turn\n\nTurn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n- Combat Start: Apply 1 [BongukGiftEnhance] on allied Blade Lineage Identities that have equipped Wrath or Pride Skills
   PL: Jeżeli Odporność wroga na Cięcie wynosi co najwyżej 1,5, Odporność na Cięcie +0,3\nUmiejętności Cięcia zyskują Poziom Ataku +2\nPrzy atakowaniu wrogów słabych na Cięcie (Odporność powyżej 1,0; stany Przełamania się nie liczą), zadaje +(5+Odporność celu na Cięcie x 10)% obrażeń Cięcia (maks. 25%).\n\nUmiejętności Cięcia zadają +1,5% obrażeń za każdy [Breath] (maks. 30%)\n\nTraktuje 1 Tożsamość S Corp. przydzieloną najwcześniej w kolejności (poza Tożsamościami Rodu Ostrza) jako Tożsamość Rodu Ostrza i nakłada co turę [BongukGiftEnhance]\n\nNa początku tury uruchamia się, gdy na polu są co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu)\n- Na początku walki nakłada 1 [BongukGiftEnhance] na sojusznicze Tożsamości Rodu Ostrza wyposażone w Umiejętności Gniewu lub Pychy

216. [AI · desc] 에고 기프트 획득 시 던전 내에서 아래의 효과 적용\n• 돈키호테의 레벨이 50레벨로 상승\n• 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승\n(레벨, 동기화, 환상해석 단계가 더 높은 경우 유지함.)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].desc
   EN: Upon obtaining this E.G.O Gift, gain the following effects:\n• Don Quixote's level rises to 50\n• Don Quixote's Uptie and Threadspin Tiers rise to Tier 4\n(If the Level, Uptie Tier, or Threadspin Tier are higher than the above values, then maintain those values.)
   PL: Przy zdobyciu tego E.G.O Gift stosuje w lochu następujące efekty\n• Poziom Don Quixote rośnie do 50\n• Etap Synchronizacji Tożsamości Don Quixote i etap Interpretacji Anomalii E.G.O rosną do 4. etapu\n(jeżeli Poziom, Synchronizacja lub Interpretacja Anomalii mają wyższe wartości, są zachowywane.)

217. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)로 적에게 피해를 입힐 때, 가하는 피해량 +10%.\n\n해당 스킬로 적에게 이번 턴 동안 처음으로 [VibrationExplosion]을 적용하였다면, 다음 턴에 [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].desc
   EN: When dealing damage to an enemy with Attack Skills(Not counting E.G.O Skills) that inflict [Vibration] Potency, Count, or Unique Tremor, deal +10% damage.\n\nIf the Skill triggered [VibrationExplosion] on the enemy for the first time this turn, inflict +2 [Vibration] Count next turn (once per turn)
   PL: Gdy Umiejętność ataku (poza Umiejętnościami E.G.O) nakładająca Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' zadaje wrogowi obrażenia, zadaje +10% obrażeń.\n\nJeżeli ta Umiejętność po raz pierwszy w tej turze wywoła [VibrationExplosion] na wrogu, nakłada w następnej turze +2 Licznika [Vibration] (1 raz na turę).

218. [AI · desc] 턴 종료 시, 속도가 제일 빠른 적 1명에게 다음 턴에 [Binding] 1 부여 (환상체일 경우, 부위 하나).\n\n대상이 [Vibration] 또는 특수 진동을 보유한 경우, 효과가 강화되어 [Binding] 2 부여.\n\n아군이 [Binding]을 보유한 대상을 공격할 때, 가하는 피해량 +(5 + [[Binding] 수치x2.5])% (최대 15%).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].desc
   EN: Turn End: Inflict 1 [Binding] to the fastest enemy next turn. (for Abnormalities, a Part)\n\nIf the target has [Vibration] or 'Unique Tremor', inflict 2 [Binding] instead.\n\nWhen an ally attacks targets with [Binding], deal +(5 + (2.5 x [Binding] value)) more damage. (max 15%)
   PL: Na koniec tury nakłada w następnej turze 1 [Binding] na najszybszego wroga (w przypadku Anomalii — jedna Partia).\n\nJeżeli cel ma [Vibration] lub 'Szczególne Drżenie', zamiast tego nakłada 2 [Binding].\n\nGdy sojusznik atakuje cel z [Binding], zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń (maks. 15%).

219. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 3명에게 (9-현재 속도)만큼 [Vibration] 위력 부여 (최소 3).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적을 대상으로 가하는 피해량 +10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency to 3 enemies with the slowest Speed. (min. 3)\n\nDeal +10% damage against targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada Moc [Vibration] równą (9-bieżąca Szybkość) na 3 wrogów z najniższą Szybkością (min. 3).\n\nZadaje +10% obrażeń celom z 12+ Moc [Vibration] lub 'Szczególne Drżenie' na początku tury.

220. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 높은 적 1명에게 (9-현재 속도)만큼 [Vibration] 위력(최소 3)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적에게 받는 피해량 -10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part)\n\nTake -10% damage from targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada (9-bieżąca Szybkość) Moc [Vibration] (min. 3) i tyle samo Licznika [Vibration], ile wynosi połowa tej wartości (zaokrąglone w górę; w przypadku Anomalii — jedna Partia) na 1 wroga z najwyższą Szybkością.\n\nOtrzymuje -10% obrażeń od celów z 12+ Moc [Vibration] lub 'Szczególne Drżenie' na początku tury.

221. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)을 보유한 아군이 적과 합하여 승리 시, [Vibration] 위력 2, [Vibration] 횟수 2 부여 (턴 당 2회).\n\n유로지비 소속 인격일 경우 효과가 강화되어, [Vibration] 위력 3, [Vibration] 횟수 3 부여 (턴 당 3회)\n\n해당 인격이 자신보다 공격 레벨이 높은 적과 합 진행 시 합 위력 +2, 합하여 승리 시 가하는 피해량 +20%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].desc
   EN: When an ally with Attack Skills(Not E.G.O Skills) that inflict [Vibration] Potency, Count, or 'Unique Tremor' wins a Clash, inflict 2 [Vibration] Potency and +2 [Vibration] Count. (2 times per turn)\n\nYurodivy Identities: inflict 3 [Vibration] Potency and +3 [Vibration] Count instead (3 times per turn)\n\nIf the affected Identity Clashes against targets with higher Offense Levels, Clash Power +2; deal +20% damage when attacking after winning the Clash.
   PL: Gdy sojusznik z Umiejętnością ataku (poza Umiejętnościami E.G.O) nakładającą Moc [Vibration], Licznik [Vibration] lub 'Szczególne Drżenie' wygrywa starcie z wrogiem, nakłada 2 Moc [Vibration] i +2 Licznika [Vibration] (2 razy na turę).\n\nTożsamości Jurodiwych: efekt jest wzmocniony i nakładają 3 Moc [Vibration] i +3 Licznika [Vibration] (3 razy na turę).\n\nGdy ta Tożsamość prowadzi starcie z wrogiem o wyższym Poziomie Ataku, zyskuje Moc Starcia +2, a gdy atakuje po wygranej w starciu, zadaje +20% obrażeń.

222. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 공격 스킬(E.G.O 스킬 포함)을 사용하여 적을 [Switch_Vibration]할 경우, 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용(다른 유형으로 변환되는 경우에만 적용)되고 다음 턴에 [DefenseDown] 5를 부여 (턴 당 1회).\n\n턴 시작 시, 속도가 제일 낮은 적 3명에게 (12-현재 속도)만큼 [Vibration] 위력 부여 (최소 6, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' triggers [Switch_Vibration] on an enemy with Attack Skills(Including E.G.O Skills): multiply the [Vibration] Potency and Count by 1.5(only when actually Converting them into different 'Tremor' types) and inflict 5 [DefenseDown] next turn. (once per turn)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) to 3 enemies with the slowest Speed. (once per wave)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie [Switch_Vibration] wroga Umiejętnością ataku (wliczając Umiejętności E.G.O), przekształcana Moc [Vibration] i Liczniki [Vibration] są stosowane 1,5 razy większe (tylko przy przekształceniu w inny typ) i nakłada 5 [DefenseDown] na następną turę (1 raz na turę).\n\nNa początku tury 3 wrogów o najniższej Szybkości zyskuje Moc [Vibration] równą (12-obecna Szybkość) (min. 6; maks. 1 raz na falę).

223. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 자신보다 속도가 2 이상 느린 적에게 피해를 입힐 때 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 25)%, 피해를 입힐 때마다 [DefenseDown] 2 부여 (최대 6).\n\n턴 시작 시, 속도가 제일 높은 적 1명에게 (12-현재 속도)만큼 [Vibration] 위력(최소 6)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' deals damage to a slower enemy with 2+ Speed difference between them: deal +([Vibration] Potency on target, max 25)% damage and inflict 2 [DefenseDown] every time the ally deals damage (max 6)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) and (12 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part; once per wave)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie zadaje obrażenia wrogowi o co najmniej 2 Szybkości wolniejszemu od niego, zadaje +(Moc [Vibration] celu, maks. 25)% obrażeń, a przy każdym zadaniu obrażeń nakłada 2 [DefenseDown] (maks. 6).\n\nNa początku tury nakłada 1 wrogowi z najwyższą Szybkością Moc [Vibration] równą (12-obecna Szybkość) (min. 6) i Liczniki [Vibration] równe połowie tej wartości (zaokrąglając w górę; w przypadku Anomalii — 1 Partię; maks. 1 raz na falę).

224. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n유로지비 소속 인격일 경우 효과가 강화되어 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합, 최대 100)%.\n\n유로지비 소속 인격이 턴 시작 시, 자신의 [Vibration] 횟수 3 증가.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nYurodivy Identities: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage. (max 100%)\n\nYurodivy Identities: gain +3 [Vibration] Count at Turn Start.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nJeżeli Tożsamość należy do Jurodiwych, efekt jest wzmocniony: Umiejętność 3 zyskuje Moc Monet +2 i zadaje +(25 + suma Mocy [Vibration] i Liczników [Vibration] celu, maks. 100)% obrażeń.\n\nTożsamości Jurodiwych zwiększają na początku tury własne Liczniki [Vibration] o 3.

225. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 합을 진행할 때, 자신보다 속도가 2 이상 높은 적과 진행할 경우 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 50)%.\n\n 턴 시작 시, 속도가 제일 느린 아군 셋이 속도가 느린 순으로 [AttackUp] 5, [AttackUp] 3, [AttackUp] 2를 얻음.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' Clashes against a faster enemy with 2+ Speed difference: Clash Power +2 and deal +([Vibration] Potency on target)% damage. (max 50%)\n\nTurn Start: from slowest to fastest, the 3 slowest allies gain 5 [AttackUp], 3 [AttackUp], and 2 [AttackUp] respectively.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególne Drżenie prowadzi Starcie z wrogiem o co najmniej 2 Szybkości szybszym od niego, zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu, maks. 50)% obrażeń.\n\nNa początku tury 3 najwolniejsi sojusznicy zyskują, w kolejności od najwolniejszego, 5 [AttackUp], 3 [AttackUp] i 2 [AttackUp].

226. [AI · desc] 매 전투의 첫 턴마다 모든 적에게 화상 1(5회 발동) 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1006].desc
   EN: On the first turn of battle, inflict 1 Burn on all enemies 5 times.
   PL: W pierwszej turze każdej walki nakłada 1 Oparzenie na wszystkich wrogach (5 wywołań)

227. [AI · simpleDesc] 화상 1 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1006].simpleDesc[abilityID=1006].simpleDesc
   EN: Inflict 1 Burn
   PL: Nakłada 1 Oparzenie

228. [AI · name] N사의 인장
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1037].name
   EN: N Corp. Seal
   PL: Pieczęć N Corp.

229. [AI · desc] 스킬로 진동 부여 시 50% 확률로 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1049].desc
   EN: When inflicting Tremor with skill effects, inflict 1 more at a 50% chance.
   PL: Przy nakładaniu Drżenia Umiejętnością, 50% szans na nałożenie 1 dodatkowego.

230. [AI · simpleDesc] 진동 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1049].simpleDesc[abilityID=1049].simpleDesc
   EN: Inflict 1 additional Tremor
   PL: Nakłada 1 dodatkowe Drżenie

231. [AI · simpleDesc] 스킬로 화상 부여 시 화상 횟수 5 증가
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1052].simpleDesc[abilityID=1052].simpleDesc
   EN: When inflicting Burn with skill effects, inflict +5 Burn Count.
   PL: Nakładając Oparzenie Umiejętnością, dodaje +5 do Licznika Oparzenia.

232. [AI · simpleDesc] 스킬로 파열 부여 시 파열 횟수 5 증가
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1053].simpleDesc[abilityID=1053].simpleDesc
   EN: When inflicting Rupture with skill effects, inflict +5 Rupture Count.
   PL: Nakładając Rozerwanie Umiejętnością, dodaje +5 do Licznika Rozerwania.

233. [AI · desc] [Combustion] 위력 최댓값 <style="upgradeHighlight">+21</style>\n\n전투 중 가장 처음으로 부여하는 [Combustion] 위력 부여 값 3배로 증가 (전투당 1회)\n\n적이 [Combustion] 발동으로 [Combustion] 피해를 입을 때, [Combustion] 위력만큼 분노 피해\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 피해량 <style="upgradeHighlight">+25%</style>
   źródło: EGOgift_TwiningThreads.json :: dataList[id=19267].desc
   EN: Max [Combustion] Potency <style="upgradeHighlight">+21</style>\n\nTriple the first [Combustion] Potency to be inflicted in the Encounter (once per Encounter)\n\nWhen an enemy takes [Combustion] damage from [Combustion] activation, deal Wrath damage equal to [Combustion] Potency\n\nSkills that inflict [Combustion] Potency, [Combustion] Count, or 'Unique Burn' deal <style="upgradeHighlight">+25%</style> damage
   PL: Maks. Siła [Combustion] <style="upgradeHighlight">+21</style>\n\nPierwsza nakładana w walce wartość Siły [Combustion] jest 3-krotnie większa (1 raz na walkę)\n\nGdy wróg otrzymuje obrażenia [Combustion] od wywołania [Combustion], zadaje mu obrażenia Gniewu równe Sile [Combustion]\n\nUmiejętności nakładające Siłę, Licznik [Combustion] lub Szczególne Oparzenie zadają <style="upgradeHighlight">+25%</style> obrażeń

234. [AI · desc] [Combustion] 위력 최댓값 +21\n\n전투 중 가장 처음으로 부여하는 [Combustion] 위력 부여 값 3배로 증가 (전투당 1회)\n\n적이 [Combustion] 발동으로 [Combustion] 피해를 입을 때, ([Combustion] 위력 x <style="upgradeHighlight">1.5</style>)만큼 분노 피해\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 피해량 <style="upgradeHighlight">+30%</style>
   źródło: EGOgift_TwiningThreads.json :: dataList[id=29267].desc
   EN: Max [Combustion] Potency +21\n\nTriple the first [Combustion] Potency to be inflicted in the Encounter (once per Encounter)\n\nWhen an enemy takes [Combustion] damage due to [Combustion] activation, deal Wrath damage equal to ([Combustion] Potency x <style="upgradeHighlight">1.5</style>)\n\nSkills that inflict [Combustion] Potency, [Combustion] Count, or 'Unique Burn' deal <style="upgradeHighlight">+30%</style> damage
   PL: Maks. Siła [Combustion] +21\n\nPierwsza nakładana w walce wartość Siły [Combustion] jest 3-krotnie większa (1 raz na walkę)\n\nGdy wróg otrzymuje obrażenia [Combustion] od wywołania [Combustion], zadaje mu obrażenia Gniewu równe (Siła [Combustion] x <style="upgradeHighlight">1,5</style>)\n\nUmiejętności nakładające Siłę, Licznik [Combustion] lub Szczególne Oparzenie zadają <style="upgradeHighlight">+30%</style> obrażeń

235. [AI · desc] 한 턴 동안 자신의 기본 스킬로 [Charge] 횟수를 10 이상 소모했으면, 다음 턴에 기본 스킬로 가하는 피해량 +20% (위력 고정인 특수 <noparse>충전</noparse> 제외)\n- 소모한 [Charge]이 특수 충전이면, 다음 턴에 부여하는 [Laceration] 위력과 [Laceration] 횟수 +1
   źródło: EGOgift_TwiningThreads.json :: dataList[id=9260].desc
   EN: If an ally consumed 10+ [Charge] Count in a single turn with its Base Skills, the said ally deals +20% damage with Base Skills next turn (excluding 'Unique Charge' with fixed Potency)\n- If the [Charge] consumed was 'Unique Charge', inflict +1 more [Laceration] and [Laceration] Count next turn
   PL: Jeżeli w ciągu jednej tury Tożsamość zużyła Podstawowymi Umiejętnościami co najmniej 10 Liczników [Charge], następnej tury jej Podstawowe Umiejętności zadają +20% obrażeń (z wyjątkiem Szczególnego Ładunku o stałej Mocy)\n- Jeżeli zużyte [Charge] było Szczególnym Ładunkiem, następnej tury nakładane [Laceration] zyskują +1 do Mocy i Licznika

236. [AI · desc] [Combustion] 위력 최댓값 +11\n\n전투 중 가장 처음으로 부여하는 [Combustion] 위력 부여 값 3배로 증가 (전투당 1회)\n\n적이 [Combustion] 발동으로 [Combustion] 피해를 입을 때, [Combustion] 위력만큼 분노 피해\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 피해량 +20%
   źródło: EGOgift_TwiningThreads.json :: dataList[id=9267].desc
   EN: Max [Combustion] Potency +11\n\nTriple the first [Combustion] Potency to be inflicted in the Encounter (once per Encounter)\n\nWhen an enemy takes [Combustion] damage due to [Combustion] activation, deal Wrath damage equal to [Combustion] Potency\n\nSkills that inflict [Combustion] Potency, [Combustion] Count, or 'Unique Burn' deal +20% damage
   PL: Maks. Siła [Combustion] +11\n\nPierwsza nakładana w walce wartość Siły [Combustion] jest 3-krotnie większa (1 raz na walkę)\n\nGdy wróg otrzymuje obrażenia [Combustion] od wywołania [Combustion], zadaje mu obrażenia Gniewu równe Sile [Combustion]\n\nUmiejętności nakładające Siłę, Licznik [Combustion] lub Szczególne Oparzenie zadają +20% obrażeń

237. [AI · simpleDesc] 파열이 없는 모든 적, 모든 부위에 파열 위력 3 부여, 파열 횟수 1 증가
   źródło: EGOgift_a1c8p2.json :: dataList[id=2067].simpleDesc[abilityID=2067].simpleDesc
   EN: Inflict 3 Rupture Potency and +1 Rupture Count to all enemies/Parts without Rupture
   PL: Nakłada 3 Siły Rozerwania i +1 do Licznika Rozerwania na wszystkich wrogów bez Rozerwania

238. [AI · desc] 파열 위력이 5 이상 부여된 적에게 공격 적중 시 호흡 위력 1을 얻고, 자신의 호흡 횟수 1 증가 (스킬당 최대 3회).\n\n<i><color=#a16a3b>흐르는 물 지는 꽃 둘 다 무정하여라.</color></i>
   źródło: EGOgift_a1c8p2.json :: dataList[id=2070].desc
   EN: On Hit against enemies with 5+ Rupture Potency: gain 1 Poise Potency and +1 Poise Count (3 times per Skill)\n\n<i><color=#a16a3b>How heartless they are—the flowing stream and the wilting blossom both.</color></i>
   PL: Przy trafieniu atakiem we wroga z co najmniej 5 Siły Rozerwania zyskuje 1 Siłę Oddechu i +1 do własnego Licznika Oddechu (maks. 3 razy na Umiejętność).\n\n<i><color=#a16a3b>Niech płynąca woda i opadający kwiat będą równie bezlitosne.</color></i>

239. [AI · simpleDesc] 파열이 5 이상 부여된 적에게 공격 적중 시 호흡 위력 얻고, 자신의 호흡 횟수 증가
   źródło: EGOgift_a1c8p2.json :: dataList[id=2070].simpleDesc[abilityID=2070].simpleDesc
   EN: On Hit against enemies with 5+ Rupture: gain Poise Potency and Count
   PL: Przy trafieniu atakiem we wroga z co najmniej 5 Rozerwania zyskuje Siłę Oddechu i Licznik Oddechu

240. [AI · simpleDesc] 파열이 15 이상 부여된 대상이 사망했으면, 다음 턴에 처치한 캐릭터가 공격 레벨 증가 2 얻음
   źródło: EGOgift_a1c8p2.json :: dataList[id=2071].simpleDesc[abilityID=20712].simpleDesc
   EN: If a target with 15+ Rupture is defeated, the unit that defeated it gains 2 Offense Level Up next turn
   PL: Jeżeli cel z co najmniej 15 Rozerwania ginie, pokonująca go jednostka następnej tury zyskuje 2 Wzrosty Poziomu Ataku

241. [AI · simpleDesc] 파열을 부여하는 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_a1c8p2.json :: dataList[id=2071].simpleDesc[abilityID=2071].simpleDesc
   EN: Skills that inflict Rupture: Clash Power +1, deal +10% damage
   PL: Umiejętności nakładające Rozerwanie: +1 do Mocy Starcia, +10% obrażeń

242. [AI · simpleDesc] 충전이 2 이상이면, 다음 턴에 합 위력 증가 1 얻음
   źródło: EGOgift_a1c8p2.json :: dataList[id=2072].simpleDesc[abilityID=20721].simpleDesc
   EN: At 2+ Charge, gain 1 Clash Power Up next turn
   PL: Przy 2+ Ładunku następnej tury zyskuje 1 Wzrost Mocy Starcia

243. [AI · simpleDesc] 충전 횟수를 5 이상 소모한 스킬 적중 시 파열 1 부여
   źródło: EGOgift_a1c8p2.json :: dataList[id=2072].simpleDesc[abilityID=20722].simpleDesc
   EN: On Hit with Skills that consumed 5+ Charge Count: inflict 1 Rupture
   PL: Przy trafieniu Umiejętnością, która zużyła 5+ Liczników Ładunku, nakłada 1 Rozerwanie

244. [AI · simpleDesc] 충전 횟수 10을 소모할 때마다, 충전 1 얻음
   źródło: EGOgift_a1c8p2.json :: dataList[id=2072].simpleDesc[abilityID=2072].simpleDesc
   EN: Gain 1 Charge every time this unit consumes 10 Charge Count
   PL: Za każde zużycie 10 Liczników Ładunku zyskuje 1 Ładunek

245. [AI · desc] 스테이지 첫 턴 시작 시, 자신에게 [Combustion]을 부여하는 기본 공격 스킬을 보유한 인격이 [Combustion] 5를 얻고, 정신력 8 회복\n\n흑수-유 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 49%로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 50% 감소 (E.G.O 기프트로 인한 회복 제외)
   źródło: EGOgift_cultivation.json :: dataList[id=9819].desc
   EN: First Turn Start of an Encounter: Identities with Base Attack Skills that gain [Combustion] gain 5 [Combustion] and heal 8 SP\n\nFor Heishou Pack - You Branch Identities: HP gets capped to 49% of Max HP. In return, take 50% less damage and receive 50% reduced heal (except healing from E.G.O Gifts)
   PL: Na początku pierwszej tury walki: Tożsamości z Podstawowymi Umiejętnościami ataku nakładającymi [Combustion] zyskują 5 [Combustion] i odzyskują 8 SP\n\nTożsamości frakcji Heishou - Gałąź You mają Maks. HP ograniczone do 49%; w zamian otrzymują o 50% mniej obrażeń i o 50% mniej leczenia (z wyjątkiem leczenia z E.G.O Gift)

246. [AI · simpleDesc] 속도 비례 진동 위력 부여, 다음 턴에 방어 레벨 증가
   źródło: EGOgift_cultivation.json :: dataList[id=9820].simpleDesc[abilityID=98201].simpleDesc
   EN: Inflict Tremor Potency based on Speed; gain Defense Level next turn
   PL: Nakłada Siłę Drżenia proporcjonalną do Prędkości; następna tura zyskuje Poziom Obrony

247. [AI · desc] [편성 1번 인격 전용 효과]\n[Bullet]을 소모하는 스킬 사용 시 다음 효과 적용\n- 다음 턴에 [Agility] 3 얻음. (턴 당 1회)\n- 적중 시 [VibrationExplosion]. [Vibration] 횟수 1 소모 (턴 당 2회)\n- 합 승리 후 적중시 대상에게 [Combustion]과 [Vibration](특수 화상과 특수 진동을 포함)이 함께 존재할 경우, [Combustion]과 [Vibration]의 위력 합만큼 분노 피해를 입힘. (턴 당 2회)\n\n분노 공명을 4 이상 발동하였다면, 다음 효과 적용\n- 분노 속성 스킬을 사용할 경우, 스킬의 코인 위력 2 증가\n- 적중 시 [Bullet]을 소모하였다면, 피해량 +30%
   źródło: EGOgift_cultivation.json :: dataList[id=9828].desc
   EN: [Effects apply only to #1 Deployed Identity]\nWhen using a Skill that spends [Bullet], activate the following:\n- Gain 3 [Agility] next turn (once per turn)\n- On Hit: Trigger [VibrationExplosion] once (and consume 1 [Vibration] Count) (2 times per turn)\n- On Hit after Clash Win: If target has both [Combustion] and [Vibration](including both 'Unique Burn' and 'Unique Tremor'), inflict Wrath damage equal to ([Combustion] + [Vibration]). (2 times per turn)\n\nAt 4+ Wrath Reson., activate the following:\n- Wrath Skills gain Coin Power +2 upon use\n- On Hit, if [Bullet] was spent, deal +30% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\nPrzy użyciu Umiejętności zużywającej [Bullet] działają następujące efekty:\n- Następna tura zyskuje 3 [Agility] (1 raz na turę)\n- Przy trafieniu: wywołuje [VibrationExplosion] i zużywa 1 Licznika [Vibration] (2 razy na turę)\n- Przy trafieniu po wygranym Starciu: jeżeli cel ma jednocześnie [Combustion] i [Vibration] (łącznie ze Szczególnym Oparzeniem i Szczególnym Drżeniem), zadaje obrażenia Gniewu równe sumie Sił [Combustion] i [Vibration]. (2 razy na turę)\n\nPrzy Rezonansie Gniewu 4+ działają następujące efekty:\n- Umiejętności Gniewu przy użyciu zyskują +2 Moc Monety\n- Przy trafieniu, jeżeli zużyto [Bullet], zadaje +30% obrażeń

248. [AI · simpleDesc] 진동 폭발
   źródło: EGOgift_cultivation.json :: dataList[id=9828].simpleDesc[abilityID=98281].simpleDesc
   EN: Trigger Tremor Burst
   PL: Wybuch Drżenia

249. [AI · desc] 타격 유형 기본 스킬의 코인 위력 +1, 중지 소속 인격은 효과가 강화되어 코인 위력 +2\n아군 피격 시 다음 턴에 모든 아군이 [AttackUp] 2 얻음 (턴 당 최대 3회)\n\n아래 효과는 전투 내 중지 소속 인격이 3인 이상일 때 추가로 발동.\n전투 시작 시 질투 공명 수 만큼 [Enhancement] 1 얻음, [Protection] 1 얻음 (최대 3)\n중지 소속 인격이 질투 속성 기본 스킬을 사용할 때 [SuperCoin]으로 변경되며, 받는 피해량이 50% 감소,\n이번 턴과 다음 턴에 [HitDamageUp] 2 얻음
   źródło: EGOgift_cultivation.json :: dataList[id=9829].desc
   EN: Blunt Attack Type Base Skills: Coin Power +1; "The Middle" Identities gain Coin Power +2 instead\nWhen an ally is hit, all allies gain 2 [AttackUp] next turn (3 times per turn)\n\nThe following effects activate when there are 3 or more "The Middle" Identities in the Encounter.\nCombat Start: Gain 1 [Enhancement] and 1 [Protection] for every Envy Reson. (max 3)\nWhen "The Middle" Identity uses an Envy Base Skill, convert its Coins to [SuperCoin]s, they take -50% damage, and gain 2 [HitDamageUp] this turn and next turn
   PL: Podstawowe Umiejętności Uderzenia: +1 do Mocy Monety; Tożsamości frakcji Środkowego zyskują zamiast tego +2 do Mocy Monety\nGdy sojusznik zostanie trafiony, wszyscy sojusznicy następną turę zyskują 2 [AttackUp] (maks. 3 razy na turę)\n\nPoniższe efekty działają dodatkowo, gdy w walce są co najmniej 3 Tożsamości frakcji Środkowego.\nPoczątek Walki: za każdą wartość Rezonansu Zazdrości zyskuje 1 [Enhancement] i 1 [Protection] (maks. 3)\nGdy Tożsamość frakcji Środkowego użyje Podstawowej Umiejętności Zazdrości, jej Monety zamieniają się w [SuperCoin], otrzymuje o 50% mniej obrażeń, a w tej i następnej turze zyskuje 2 [HitDamageUp]

250. [AI · desc] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬의 피해량 +10%\n- 자신의 [Combustion] 횟수를 증가하는 스킬이면, 추가로 합 위력 +1\n- 자신의 잃은 체력 2%당, 추가로 피해량 +1% (최대 15%)
   źródło: EGOgift_lcbcheckup-re.json :: dataList[id=9243].desc
   EN: Deal +10% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'\n- If the Skill applies [Combustion] Count on self, Clash Power +1\n- Deal +1% damage for every 2% missing HP on self (max 15%)
   PL: Umiejętności ataku nakładające Siłę, Licznik [Combustion] lub Szczególne Oparzenie zadają +10% obrażeń\n- Jeżeli Umiejętność zwiększa własny Licznik [Combustion], dodatkowo +1 do Mocy Starcia\n- Za każde 2% brakującego własnego HP dodatkowo +1% obrażeń (maks. 15%)

251. [AI · desc] 이번 턴에 [Charge] 횟수 또는 특수 충전을 초과해서 얻으면, 다음 턴에 초과한 수치 2당, [AttackUp] 1 얻음 (인격별 턴당 최대 2)\n- [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 기본 스킬을 보유한 인격이면, 인격별 턴당 최대 6까지 얻을 수 있음\n- 자신에게 [HighVoltageExoshell]가 있으면, 추가로 [Charge] 위력 1 얻음 (전투당 1회)
   źródło: EGOgift_lcbcheckup-re.json :: dataList[id=9245].desc
   EN: If this unit gained [Charge] Count or 'Unique Charge' over maximum limit this turn, gain 1 [AttackUp] next turn for every 2 surplus Stack (2 per turn per Identity)\n- Identities with Base Skills that gain or consume [Charge] Count or 'Unique Charge': max 6 per turn per Identity instead\n- If this unit has [HighVoltageExoshell], also gain 1 [Charge] Potency (once per Encounter)
   PL: Jeżeli w tej turze zyskano Liczniki [Charge] lub Szczególny Ładunek ponad limit, następna tura zyskuje 1 [AttackUp] za każde 2 nadwyżki (maks. 2 na turę na Tożsamość)\n- Tożsamości z Podstawowymi Umiejętnościami zyskującymi lub zużywającymi Liczniki [Charge] albo Szczególny Ładunek: zamiast tego maks. 6 na turę na Tożsamość\n- Jeżeli jednostka posiada [HighVoltageExoshell], dodatkowo zyskuje 1 Siły [Charge] (1 raz na walkę)

252. [AI · simpleDesc] 신경 손상이 있으면 소모하고 대신 수치에 비례하여 화상 얻음
   źródło: EGOgift_pilgrimage.json :: dataList[id=9835].simpleDesc[abilityID=98352].simpleDesc
   EN: If this unit has Nervous Impairment, consume it to gain a proportional amount of Burn
   PL: Jeżeli jednostka ma Uszkodzenie nerwów, zużywa je i zyskuje proporcjonalne Oparzenie

253. [AI · desc] 공격 가중치가 2 이상인 스킬의 피해량 +15%.\n[Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 스킬이면 효과가 강화되어, 대신 피해량 +(15 + 공격 가중치 x 5)% (최대 50%).\n\n[눈부시지 않은 영광 그레고르 E.G.O 전용 효과]\n- 각성 : E.G.O 스킬의 코인을 재사용할 때마다 피해량 +20% (최대 60%)\n- 침식 : 공격 시작 전, 소모한 [MlynarWaiting] 10당 [AttackDmgUp] 1 얻음 (최대 4)
   źródło: EGOgift_pilgrimage.json :: dataList[id=9839].desc
   EN: Skills with 2+ Atk Weight deal +15% damage\nSkills that inflict [Vibration] Potency, [Vibration] Count, or ‘Unique Tremor’ deal +(15 + Atk Weight x 5)% damage instead (max 50%)\n\n[Unbrilliant Glory Gregor E.G.O Exclusive Effect]\nAwakening Skill : Deal +20% damage with every E.G.O Skill Coin Reuse (max 60%)\nCorrosion : Before attacking, gain [AttackDmgUp] for every 10 [MlynarWaiting] consumed (max 4)
   PL: Umiejętności o Wadze Ataku 2+ zadają +15% obrażeń.\nUmiejętności nakładające Siłę, Licznik [Vibration] lub Szczególne Drżenie zadają zamiast tego +(15 + Waga Ataku x 5)% obrażeń (maks. 50%).\n\n[Efekt wyłącznie dla E.G.O Gregor — Nieolśniewająca Chwała]\n- Przebudzenie: za każde ponowne użycie Monety Umiejętności E.G.O zadaje +20% obrażeń (maks. 60%)\n- Korozja: przed atakiem zyskuje 1 [AttackDmgUp] za każde zużyte 10 [MlynarWaiting] (maks. 4)

254. [AI · simpleDesc] 공격 가중치 2 이상인 진동 부여 스킬 사용 시, 피해량 증가
   źródło: EGOgift_pilgrimage.json :: dataList[id=9839].simpleDesc[abilityID=98391].simpleDesc
   EN: When using Tremor-inflicting Skills with 2+ Atk Weight, deal more damage
   PL: Umiejętności nakładające Drżenie o Wadze Ataku 2+ zadają więcej obrażeń

255. [AI · simpleDesc] 대상에게 진동 폭발
   źródło: EGOgift_tktRe.json :: dataList[id=19812].simpleDesc[abilityID=19812].simpleDesc ; dataList[id=29812].simpleDesc[abilityID=29812].simpleDesc ; dataList[id=9812].simpleDesc[abilityID=9812].simpleDesc
   EN: Trigger Tremor Burst on target
   PL: Wywołuje Wyładowanie Drżenia na celu

256. [AI · desc] [편성 순서 <style="upgradeHighlight">2번</style>, 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 [Enhancement] 2, [Vulnerable] 1 얻음\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 1 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +<style="upgradeHighlight">12.5</style>%
   źródło: EGOgift_tktRe.json :: dataList[id=19813].desc
   EN: [Effects apply only to <style="upgradeHighlight">#2 and</style> #3 Deployed Identities]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, gain 2 [Enhancement] and 1 [Vulnerable] at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain 1 additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +<style="upgradeHighlight">12.5</style>% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach <style="upgradeHighlight">#2</style>, #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego E.G.O Gift od następnej tury do końca walki na początku tury zyskuje 2 [Enhancement] i 1 [Vulnerable]\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje 1 dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +<style="upgradeHighlight">12,5</style>% obrażeń

257. [AI · simpleDesc] 진동 - 분배로 진폭 얽힘
   źródło: EGOgift_tktRe.json :: dataList[id=19814].simpleDesc[abilityID=19814].simpleDesc ; dataList[id=29814].simpleDesc[abilityID=29814].simpleDesc ; dataList[id=9814].simpleDesc[abilityID=9814].simpleDesc
   EN: Trigger Amplitude Entanglement into Tremor - Distribution
   PL: Wywołuje Splątanie Amplitudy w Drżenie - Dystrybucja

258. [AI · desc] [편성 순서 <style="upgradeHighlight">1번</style>, 2번, 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 <style="upgradeHighlight">[Enhancement] 2 얻음</style>\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 <style="upgradeHighlight">2</style> 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +<style="upgradeHighlight">15</style>%
   źródło: EGOgift_tktRe.json :: dataList[id=29813].desc
   EN: [Effects apply only to <style="upgradeHighlight">#1,</style> #2, and #3 Deployed Identities]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, <style="upgradeHighlight">gain 2 [Enhancement]</style> at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain <style="upgradeHighlight">2</style> additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +<style="upgradeHighlight">15</style>% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach <style="upgradeHighlight">#1</style>, #2, #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego E.G.O Gift od następnej tury do końca walki na początku tury <style="upgradeHighlight">zyskuje 2 [Enhancement]</style>\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje <style="upgradeHighlight">2</style> dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +<style="upgradeHighlight">15</style>% obrażeń

259. [AI · desc] [편성 순서 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 [Enhancement] 2, [Vulnerable] 1 얻음\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 1 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +10%
   źródło: EGOgift_tktRe.json :: dataList[id=9813].desc
   EN: [Effects apply only to #3 Deployed Identity]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, gain 2 [Enhancement] and 1 [Vulnerable] at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain 1 additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +10% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego E.G.O Gift od następnej tury do końca walki na początku tury zyskuje 2 [Enhancement] i 1 [Vulnerable]\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje 1 dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +10% obrażeń

260. [AI · desc] 스테이지 시작 시 무작위 아군 1명에게 [CursedBlessing] 부여\n[CursedBlessing]을 보유한 인격이 생존한 상태로 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨 (기사의 긍지)\n{0}
   źródło: EGOgift_walpu10.json :: dataList[id=9294].desc
   EN: Encounter Start: Apply [CursedBlessing] to 1 random ally\nThis E.G.O Gift changes into "Pride of the Knight" after 6 Encounter wins in which the Identity that has [CursedBlessing] survives\n{0}
   PL: Początek walki: nakłada [CursedBlessing] na 1 losowego sojusznika\nJeżeli Tożsamość z [CursedBlessing] przeżyje 6 wygranych walk, ten E.G.O Gift się zmienia (Duma Rycerza)\n{0}

261. [AI · desc] [Sinking] 위력 또는 횟수, 특수 [Sinking]을 부여하는 관통 속성 기본 스킬의 최종 위력 +1\n\n아군의 스킬 적중 시, 대상의 정신력이 -20 이하면, 대상의 [Sinking] 위력만큼 우울 피해 (스킬당 1회)\n- 관통 스킬이었으면, 대상의 ([Sinking] 횟수 / 2)만큼 추가 고정 피해 (스킬당 1회)\n\n[로보토미 E.G.O::<noparse>눈물로 벼려낸 검</noparse> 로쟈 전용 효과]\n공격 가중치가 1인 [BlackTearsAlly]을 소모하는 기본 스킬로 적에게 마지막 코인 적중 시 최종 피해량의 (소모한 [BlackTearsAlly])%만큼 모든 적에게 오만 피해\n\n[<noparse>눈물로 벼려낸 검</noparse> 홍루 E.G.O 스킬 전용 효과]\nE.G.O 스킬 최종 위력 +1
   źródło: EGOgift_walpu10.json :: dataList[id=9296].desc
   EN: Pierce Base Skills that inflict [Sinking] Potency, Count, or Unique [Sinking] gain Final Power +1\n\nOn Hit by an ally using a Skill, if target has -20 or lower SP, deal Gloom damage equal to [Sinking] Potency to target (once per Skill)\n- If the said Skill was a Pierce Skill, deal additional fixed damage equal to ([Sinking] Count on target / 2) (once per Skill)\n\n[Lobotomy E.G.O::<noparse>The Sword Sharpened with Tears</noparse> Rodion Exclusive Effect]\nOn Hit against an enemy using the final Coin of a Base Skill that consumes [BlackTearsAlly] and has 1 Atk Weight, deal Pride damage to all enemies equal to ([BlackTearsAlly] Potency consumed)% of final damage\n\n[<noparse>The Sword Sharpened with Tears</noparse> Hong Lu E.G.O Skill Exclusive Effect]\nE.G.O Skill Final Power +1
   PL: Podstawowe Umiejętności Przebicia nakładające Siłę, Licznik lub Szczególne [Sinking] zyskują +1 do Mocy Końcowej\n\nGdy sojusznik trafi Umiejętnością, a cel ma SP ≤ -20, zadaje celowi obrażenia Przygnębienia równe Sile [Sinking] celu (1 raz na Umiejętność)\n- Jeżeli to była Umiejętność Przebicia, zadaje dodatkowe stałe obrażenia równe (Licznik [Sinking] celu / 2) (1 raz na Umiejętność)\n\n[Lobotomy E.G.O::<noparse>Miecz Hartowany Łzami</noparse> — Efekt wyłącznie dla Rodion]\nGdy ostatnia Moneta Podstawowej Umiejętności zużywającej [BlackTearsAlly] i mającej Wagę Ataku 1 trafi wroga, zadaje wszystkim wrogom obrażenia Pychy równe (zużyte [BlackTearsAlly])% obrażeń końcowych\n\n[<noparse>Miecz Hartowany Łzami</noparse> — Efekt wyłącznie dla Umiejętności E.G.O Hong Lu]\nUmiejętność E.G.O zyskuje +1 do Mocy Końcowej

262. [AI · simpleDesc] 합 진행 시 진동 부여\n조건 만족시 진동 폭발, 스킬 크리티컬 피해량이 증가
   źródło: EGOgift_walpu10.json :: dataList[id=9298].simpleDesc[abilityID=9298].simpleDesc
   EN: In a Clash, inflict Tremor\nTrigger Tremor Burst when conditions are met, Skills deal more damage on Critical Hit
   PL: W Starciu nakłada Drżenie\nWywołuje Wyładowanie Drżenia przy spełnionych warunkach; Umiejętności zadają więcej obrażeń krytycznych

263. [AI · desc] 관통 기본 공격 스킬로 크리티컬 피해를 입혔으면, 공격 종료 시 대상에게 [EmbeddedSpearhead] 부여 (인격당 턴당 1회. 집중 전투면, 부위로 판정)
   źródło: EGOgift_walpu10.json :: dataList[id=9300].desc
   EN: On Crit using a Pierce Base Attack Skill, inflict [EmbeddedSpearhead] on target at Attack End (once per turn per Identity; in Focused Encounters, the Parts)
   PL: Przy trafieniu krytycznym Podstawową Umiejętnością ataku Przebicia nakłada na cel [EmbeddedSpearhead] na koniec ataku (1 raz na turę na Tożsamość; w starciach skupionych liczone per Część)

264. [AI · desc] 기본 공격 스킬에서 소모하는 [Charge] 횟수 또는 특수 충전의 절반만큼 추가 소모\n기본 공격 스킬에서 소모한 [Charge] 횟수 또는 특수 충전당 피해량 +2% (최대 20%)
   źródło: EGOgift_walpu4.json :: dataList[id=9745].desc
   EN: Base Attack Skills that consume [Charge] Count or 'Unique Charge' consume 1.5x more\nDeal +2% damage for every [Charge] Count or 'Unique Charge' consumed by Base Attack Skills (max 20%)
   PL: Podstawowe Umiejętności ataku zużywają dodatkowo połowę zużywanych Liczników [Charge] lub Szczególnego Ładunku\nZadaje +2% obrażeń za każdy Licznik [Charge] lub Szczególny Ładunek zużyte przez Podstawowe Umiejętności ataku (maks. 20%)

265. [AI · simpleDesc] [Charge] 횟수 또는 특수 충전 추가 소모하여 피해량 증가
   źródło: EGOgift_walpu4.json :: dataList[id=9745].simpleDesc[abilityID=9745].simpleDesc
   EN: Consume additional [Charge] Count or 'Unique Charge' to deal more damage
   PL: Zużywa dodatkowe Liczniki [Charge] lub Szczególny Ładunek, by zadawać więcej obrażeń

266. [AI · desc] 아군의 스킬 적중 시, 대상의 정신력이 -20 이하면, 대상의 [Sinking] 위력만큼 우울 피해 (스킬 당 1회)\n\n- 관통 스킬이었으면, 대상의 ([Sinking] 횟수 / 2)만큼 추가 고정 피해
   źródło: EGOgift_walpu6.json :: dataList[id=9807].desc
   EN: When an ally hits with a Skill, if target has -20 or less SP, deal Gloom damage equal to [Sinking] on target (once per Skill)\n\n- If it was a Pierce Skill, deal ([Sinking] Count on target / 2) bonus fixed damage
   PL: Gdy sojusznik trafi Umiejętnością, a cel ma SP ≤ -20, zadaje celowi obrażenia Przygnębienia równe Sile [Sinking] celu (1 raz na Umiejętność)\n\n- Jeżeli to była Umiejętność Przebicia, zadaje dodatkowe stałe obrażenia równe (Licznik [Sinking] celu / 2)

267. [AI · desc] 아군의 [Charge] 횟수 또는 특수 충전을 얻거나 소모하는 스킬 적중시마다, 무작위 아군의 체력 또는 정신력이 무작위로 3 회복됨 (코인 당 1회. 체력 또는 정신력이 최대인 아군 제외)\n\n아군이 패닉 또는 E.G.O 침식 상태에서 회복할 때, 정신력 20 회복
   źródło: EGOgift_walpu6.json :: dataList[id=9808].desc
   EN: When an ally hits with a Skill that gains or consumes [Charge] Count or 'Unique Charge', a random ally's HP or SP heals by 3 (once per Coin; excludes allies with max HP or SP)\n\nWhen an ally recovers from Panic or 'E.G.O Corrosion', heal 20 SP
   PL: Za każdym razem, gdy sojusznik trafi Umiejętnością zyskującą lub zużywającą Liczniki [Charge] albo Szczególny Ładunek, losowy sojusznik odzyskuje 3 HP lub SP (1 raz na Monetę; z wyjątkiem sojuszników z pełnym HP lub SP)\n\nGdy sojusznik dojdzie do siebie z Paniki lub Korozji E.G.O, odzyskuje 20 SP

268. [AI · desc] 공격 스킬로 [Charge] 횟수를 소모하면, 다음 턴에 (소모한 [Charge] 횟수 / 2) 만큼 [AttackUp] 얻음 (턴 당 최대 10. 특수 충전을 포함)\n\n턴 종료 시 이번 턴에 아군의 정신력이 감소했다면, 해당 아군이 다음 턴에 [Enhancement] 1, [Vulnerable] 1 얻음
   źródło: EGOgift_walpu6.json :: dataList[id=9809].desc
   EN: When consuming [Charge] Count with Attack Skills, gain ([Charge] Count consumed / 2) [AttackUp] next turn (10 per turn; including 'Unique Charge')\n\nTurn End: if an ally lost SP this turn, the said ally gains 1 [Enhancement] and 1 [Vulnerable] next turn
   PL: Zużywając Liczniki [Charge] Umiejętnością ataku, następna tura zyskuje (zużyte Liczniki [Charge] / 2) [AttackUp] (maks. 10 na turę; łącznie ze Szczególnym Ładunkiem)\n\nNa koniec tury: jeżeli w tej turze sojusznik stracił SP, dotknięty sojusznik następnej tury zyskuje 1 [Enhancement] i 1 [Vulnerable]

269. [AI · desc] [Bullet]을 얻거나 소모하는 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함)\n\n- 2인 이상\n[Bullet]을 얻거나 소모하는 스킬 사용 시 다음 턴에 [Agility] 2, [AttackUp] 4 얻음 (인격별로 턴당 1회)\n\n- 5인 이상\n[Bullet]을 얻거나 소모하는 인격이 사용하는 스킬의 합 위력 +1, 피해량 +10%\n[Bullet]을 얻거나 소모하는 스킬의 피해량 +(100/코인 수)%\n[Bullet]을 전부 소모했으면, 다음 턴 시작 시 [Bullet] 4 얻음 (인격 별로 전투 당 1회)\n\n- 8인 이상\n턴 시작 시 [Bullet]을 얻거나 소모하는 인격에게 [DesperadoBuff] 1 부여\n• 이전 턴에 [Bullet]을 소모하지 않았으면, [DesperadoBuff] 1 추가 부여\n전투 종료 시 무작위 적 1명에게 (아군이 보유한 모든 [DesperadoBuff]의 합 x 3)만큼 관통 피해를 입힘 (최대 30)\n• 이후, 이 효과를 (편성된 수 - 1)만큼 반복함
   źródło: EGOgift_walpu8.json :: dataList[id=9235].desc
   EN: This E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that gain or spend [Bullet] (except E.G.O Skills; counts all units in the Team)\n\n- At 2+...\nOn Use with a Skill that gains or spends [Bullet]: Gain 2 [Agility] and 4 [AttackUp] next turn (once per Identity per turn)\n\n- At 5+...\nSkills used by Identities that gain or spend [Bullet]: Clash Power +1, deal +10% damage\nSkills that gain or spend [Bullet]: Deal +(100 / # of Coins)% damage\nIf an affected unit is out of [Bullet], gain 4 [Bullet] at the next Turn Start (once per Identity per Encounter)\n\n- At 8+...\nTurn Start: Apply 1 [DesperadoBuff] to Identities that gain or spend [Bullet]\n• If the affected unit did not spend [Bullet] last turn, apply 1 additional [DesperadoBuff]\nCombat End: deal (total sum of [DesperadoBuff] on all allies x 3) Pierce damage to 1 random enemy (max 30)\n• Then, repeat the above effect (number of Identities in the Team that gain or spend [Bullet] - 1) times
   PL: Efekty tego E.G.O Gift są wzmocnione zależnie od liczby Tożsamości w składzie z Umiejętnościami zyskującymi lub zużywającymi [Bullet] (z wyjątkiem Umiejętności E.G.O; liczy wszystkie jednostki składu)\n\n- Przy 2+\nPrzy użyciu Umiejętności zyskującej lub zużywającej [Bullet] następna tura zyskuje 2 [Agility] i 4 [AttackUp] (1 raz na Tożsamość na turę)\n\n- Przy 5+\nUmiejętności używane przez Tożsamości zyskujące lub zużywające [Bullet]: +1 do Mocy Starcia, +10% obrażeń\nUmiejętności zyskujące lub zużywające [Bullet] zadają +(100 / liczba Monet)% obrażeń\nJeżeli dotknięta jednostka zużyła całe [Bullet], na początku następnej tury zyskuje 4 [Bullet] (1 raz na Tożsamość na walkę)\n\n- Przy 8+\nNa początku tury: nakłada 1 [DesperadoBuff] na Tożsamości zyskujące lub zużywające [Bullet]\n• Jeżeli dotknięta jednostka nie zużyła [Bullet] w poprzedniej turze, nakłada dodatkowo 1 [DesperadoBuff]\nNa koniec walki: zadaje (suma wszystkich [DesperadoBuff] sojuszników x 3) obrażeń Przebicia 1 losowemu wrogowi (maks. 30)\n• Następnie powtarza powyższy efekt (liczba Tożsamości w składzie zyskujących lub zużywających [Bullet] - 1) razy

270. [AI · simpleDesc] 무작위 적 1명에게 관통 피해를 입힘
   źródło: EGOgift_walpu8.json :: dataList[id=9235].simpleDesc[abilityID=92355].simpleDesc
   EN: Deal Pierce damage to 1 random enemy
   PL: Zadaje obrażenia Przebicia 1 losowemu wrogowi

271. [AI · desc] 관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격별 턴당 2회)\n- 해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 2 추가로 얻음 (인격별 턴당 1회)\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬로 적에게 공격 적중 시, [PinkPetals] 2 부여\n- 적의 [Sinking] 위력 5당, [PinkPetals] 1 추가 부여 (최대 4)\n- 적의 [PinkPetals] 수치가 10 이상이면, 공격 적중 시 [Vibration] 2 부여 (턴당 3회)\n\n턴 종료 시, [Sinking]과 [Vibration] 위력의 합 5 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2, [DefenseDown] 3 부여\n- 대상이 [Sinking]과 [Vibration] 위력의 합이 10 이상이면, 효과가 강화되어 [Binding] 2, [Paralysis] 1, [DefenseDown] 4 부여\n\n턴 종료 시 모든 적에게 [PinkPetals]이 있을 경우, 다음 턴에 모든 아군이 [Enhancement] 1 얻음
   źródło: EGOgift_walpu8.json :: dataList[id=9239].desc
   EN: On Hit with a Pierce Skill against an enemy: Gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (2 times per turn per Identity)\n- On enemy Kill with the said Skill: gain 1 additional [Agility] and 2 additional [PenetrateDamageUp] next turn (once per turn per Identity)\n\nOn Hit by an ally with a Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking', inflict 2 [PinkPetals]\n- Inflict 1 additional [PinkPetals] for every 5 [Sinking] on the enemy (max 4)\n- If the enemy has 10+ [PinkPetals] Stack, inflict 2 [Vibration] On Hit (3 times per turn)\n\nTurn End: Inflict 2 [Binding] and 3 [DefenseDown] next turn against enemies(for Abnormalities, Parts) with 5+ ([Sinking] + [Vibration])\n- If target has 10+ ([Sinking] + [Vibration]), inflict 2 [Binding], 1 [Paralysis], and 4 [DefenseDown] instead\n\nTurn End: If all enemies have remaining [PinkPetals] Stack, all allies gain 1 [Enhancement] next turn
   PL: Przy trafieniu wroga Umiejętnością Przebicia następna tura zyskuje 1 [Agility] i 1 [PenetrateDamageUp] (2 razy na turę na Tożsamość)\n- Jeżeli ta Umiejętność pokona wroga, dodatkowo zyskuje 1 [Agility] i 2 [PenetrateDamageUp] następnej tury (1 raz na turę na Tożsamość)\n\nGdy sojusznik trafi wroga Umiejętnością nakładającą Siłę, Licznik [Sinking] lub Szczególne Zatonięcie, nakłada 2 [PinkPetals]\n- +1 dodatkowego [PinkPetals] za każde 5 Siły [Sinking] wroga (maks. 4)\n- Jeżeli wróg ma 10+ wartości [PinkPetals], przy trafieniu nakłada 2 [Vibration] (3 razy na turę)\n\nNa koniec tury: wrogom (lub Partiom Anomalii) z sumą Sił [Sinking] i [Vibration] wynoszącą 5+ nakłada następnej tury 2 [Binding] i 3 [DefenseDown]\n- Jeżeli suma Sił [Sinking] i [Vibration] celu wynosi 10+, efekt wzmocniony: nakłada 2 [Binding], 1 [Paralysis] i 4 [DefenseDown]\n\nNa koniec tury: jeżeli wszyscy wrogowie mają [PinkPetals], wszyscy sojusznicy następnej tury zyskują 1 [Enhancement]
