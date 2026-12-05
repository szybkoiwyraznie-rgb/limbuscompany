# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 150

1. [AI · desc] 아군이 [Burst] 위력 또는 [Burst] 횟수를 부여하는 스킬로 [Burst] 상태인 적을 공격할 때, 대상의 [Burst] 횟수에 비례하여 입히는 피해량 +(대상의 [Burst] 횟수x1.25, 최대 50)%.\n\n아군이 흐트러짐 상태에서 풀려날 때 최대 체력의 20%만큼 체력을 회복 (전투당 2회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9708].desc
   EN: When an ally attacks an enemy that has [Burst] with a Skill that inflicts [Burst] Potency or Count, deal +([Burst] Count x 1.25)% damage. (max 50%)\n\nWhen an ally recovers from Stagger, heal 20% of max HP. (2 times per Encounter)
   PL: Gdy sojusznik atakuje Umiejętnością nakładającą Moc [Burst] lub Licznik [Burst] wroga w stanie [Burst], zadaje +(Licznik [Burst] celu x 1.25)% obrażeń. (maks. 50%)\n\nGdy sojusznik dochodzi do siebie z Przełamania, odzyskuje 20% Maks. HP. (2 razy na potyczkę)

2. [AI · desc] 아군이 본인의 정신력에 비례하여 적에게 입히는 피해량 +(정신력 절댓값/1.5, 최소 0)%\n\n더하기 코인 스킬을 보유한 아군이 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복 (침식 상태일 경우에는 발동하지 않음).\n\n모든 스킬이 빼기 코인 스킬인 아군의 경우에는 턴 시작 시 [Paralysis] 3 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].desc
   EN: Deal +(absolute value of SP/1.5)% damage. (min 0%)\n\nWhen an ally with Plus Coin Skills recovers from Stagger, fully heal SP. (does not activate when Corroded)\n\nFor an ally with all Minus Coin Skills: gain 3 [Paralysis] at Turn Start.
   PL: Sojusznik zadaje +(wartość bezwzględna Poczytalności/1.5, min. 0)% obrażeń wrogom\n\nGdy sojusznik z monetami Plus dochodzi do siebie z Przełamania, odzyskuje całą Poczytalność (nie działa przy Korozji E.G.O).\n\nSojusznik z samymi monetami Minus zyskuje na początku tury 3 [Paralysis].

3. [AI · simpleDesc] 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].simpleDesc[abilityID=97111].simpleDesc
   EN: When recovering from Stagger, fully heal SP
   PL: — opis skrócony] Gdy dochodzi do siebie z Przełamania, odzyskuje całą Poczytalność

4. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬을 장착한 턴 동안 흐트러지지 않음. '육참' 스킬 합 최종 위력 -36, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].desc
   EN: Turn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n\nAll allies deal +50% more Slash damage\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1; Single-Coin Skill 1 gains Coin Power +3\n\n[Blade Lineage Mentor Meursault Only] Cannot be Staggered for the turn this unit equips "Yield My Flesh". "Yield My Flesh" Skill Final Clash Power -36, "To Claim Their Bones" Skill deals +50% damage
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Mentor Rodu Ostrza Meursault] Podczas tury, w której wyposażono Umiejętność „Oddam Ciało”, nie podlega Przełamaniu. Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -36, Umiejętność „Łamanie Kości” zadaje +50% obrażeń.

5. [AI · desc] 턴 시작 시, 흑운회 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 [ScarletResultUp] 2, [SlashResultUp] 1 얻음.\n\n흑운회 소속 인격이 사용하는 기본 공격 스킬의 코인 위력 +(4/코인 수, 최소 1), [Laceration] 위력 부여량 +1, [Laceration] 횟수 부여량 +1, 피해량 +(80/코인 수)%.\n\n흑운회 소속 인격의 첫 흐트러짐 구간을 무효로 하고, 체력이 최대 체력의 50% 미만이면 턴 시작 시 [Protection] 2 얻음. 이번 턴에 적에게 피해를 받은 흑운회 소속 인격이 다음 턴에 [Agility] 2 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].desc ; dataList[id=9783].desc
   EN: Turn Start: activates when there are 3 or more Kurokumo Clan Identities. (only counts Identities on the field)\n\nAll allies gain 2 [ScarletResultUp] and 1 [SlashResultUp] at Turn Start.\n\nKurokumo Clan Identities' Base Attack Skills: gain Coin Power +(4 / # of Coins; min. 1), inflict an additional 1 [Laceration], +1 [Laceration] Count, and deal +(80/# of Coins)% damage\n\nNullify Kurokumo Clan Identities' first Stagger Threshold; at less than 50% HP, gain 2 [Protection] at Turn Start. Identities that took damage from enemies this turn gain 2 [Agility] next turn.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Klanu Kurokumo (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 [ScarletResultUp] i 1 [SlashResultUp].\n\nPodstawowe Umiejętności ataku Tożsamości Klanu Kurokumo zyskują Moc Monet +(4/liczba monet, min. 1), nakładają dodatkowo +1 Moc [Laceration], +1 Licznika [Laceration] i zadają +(80/liczba monet)% obrażeń.\n\nUnieważnia pierwszy Próg Przełamania Tożsamości Klanu Kurokumo, a jeżeli HP jest poniżej 50% Maks. HP, na początku tury zyskuje 2 [Protection]. Tożsamości Klanu Kurokumo, które otrzymały w tej turze obrażenia od wroga, zyskują w następnej turze 2 [Agility].

6. [AI · simpleDesc] 첫 흐트러짐 구간 무효, 체력이 일정 이하면 보호 얻음, 피해 받을 시 신속 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].simpleDesc[abilityID=20812].simpleDesc ; dataList[id=9783].simpleDesc[abilityID=97832].simpleDesc
   EN: Nullify the first Stagger Threshold; gain Protection at under certain HP; gain Haste after taking damage
   PL: — opis skrócony] Unieważnia pierwszy Próg Przełamania; zyskuje Ochronę przy HP poniżej progu; zyskuje Pośpiech po otrzymaniu obrażeń

7. [AI · desc] [편성 7번 인격 전용 효과]\n\n스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1\n\n- 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9759].desc
   EN: [Effects apply only to #7 Deployed Identity]\n\nGain +1 more [Vibration] Count from Skill or Coin effects\n\n- If the target is in Staggered, Low Morale, or Panic states, gain +2 more instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #7]\n\nZyskuje +1 wartości Licznika [Vibration] z efektów Umiejętności i monet\n\n- Jeżeli cel jest w stanie Przełamania, Niskiego Moralu lub Paniki, zamiast tego zyskuje +2

8. [AI · desc] [편성 1번 인격 전용 효과]\n\n턴 시작시 흐트러짐, 사기저하, 패닉 상태인 적이 있으면, 모든 적에게 [AttackDown] 1 또는 [DefenseDown] 1 부여. (턴 당 최대 3회)\n\n흐트러짐, 사기저하, 패닉 상태인 적에게 공격 적중시, [AttackDown] 1 또는 [DefenseDown] 1 부여 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9760].desc
   EN: [Effects apply only to #1 Deployed Identity]\n\nIf there are enemies in Staggered, Low Morale, or Panic states at Turn Start, inflict 1 [AttackDown] or 1 [DefenseDown] against all enemies. (3 times per turn)\n\nOn Hit against enemies in Staggered, Low Morale, or Panic states: inflict 1 [AttackDown] or 1 [DefenseDown] (3 times per turn)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nNa początku tury, jeżeli jest wrogów w stanie Przełamania, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] na wszystkich wrogów. (do 3 razy na turę)\n\nPrzy trafieniu atakiem wroga w stanie Przełamania, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] (do 3 razy na turę)

9. [AI · desc] [편성 1, 2, 7, 8번 인격 전용 효과]\n\n스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1\n  - 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2\n\n턴 시작시 흐트러짐, 사기저하, 패닉 상태인 적이 있으면, 모든 적에게 [AttackDown] 2 또는 [DefenseDown] 2 부여 (턴 당 최대 3회)\n\n흐트러짐, 사기저하, 패닉 상태인 적에게 공격 적중시, [AttackDown] 1 또는 [DefenseDown] 1 부여 (턴 당 최대 3회. 다른 인격과 횟수 공유)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9761].desc
   EN: [Effects apply only to #1, #2, #7, and #8 Deployed Identities]\n\nGain +1 more [Vibration] Count from Skill & Coin effects\n  - If the target is in Staggered, Low Morale, or Panic states, gain +2 more instead\n\nIf there are enemies in Staggered, Low Morale, or Panic states at Turn Start, inflict 2 [AttackDown] or 2 [DefenseDown] against all enemies. (3 times per turn)\n\nOn Hit against enemies in Staggered, Low Morale, or Panic states: inflict 1 [AttackDown] or 1 [DefenseDown] (3 times per turn between all Identities)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1, #2, #7 i #8]\n\nZyskuje +1 wartości Licznika [Vibration] z efektów Umiejętności i monet\n  - Jeżeli cel jest w stanie Przełamania, Niskiego Moralu lub Paniki, zamiast tego zyskuje +2\n\nNa początku tury, jeżeli jest wrogów w stanie Przełamania, Niskiego Moralu lub Paniki, nakłada 2 [AttackDown] lub 2 [DefenseDown] na wszystkich wrogów (do 3 razy na turę)\n\nPrzy trafieniu atakiem wroga w stanie Przełamania, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] (do 3 razy na turę łącznie dla wszystkich Tożsamości)

10. [AI · desc] 아군이 턴 종료 시 피해를 입힌 공격 스킬 수에 비례하여 다음 턴에 [Breath] 위력 2 획득.\n- 집중 전투 방식의 스테이지에서는 효과가 강화되어 [Breath] 위력 4 획득.\n\n턴 시작 시, 체력이 가장 낮은 아군에게 호흡 2, [Breath] 횟수 2, [Protection] 2 부여.\n\n아군이 본인의 정신력에 비례하여 적에게 입히는 피해량 +(정신력 절댓값. 최소 0)%\n\n더하기 코인 스킬을 보유한 아군이 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복 (침식 상태일 경우에는 발동하지 않음).\n\n모든 스킬이 빼기 코인인 아군의 경우에는 턴 시작 시 [Paralysis] 5 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].desc
   EN: Gain 2 [Breath] Potency next turn based on the number of allied Attack Skills that dealt damage by Turn End\n- In Focused Encounters, gain 4 [Breath] Potency instead.\n\nTurn Start: apply 2 [Breath], +2 [Breath] Count, and 2 [Protection] on the ally with the least HP.\n\nDeal +(absolute value of SP)% damage. (min 0%)\n\nWhen an ally with Plus Coin Skills recovers from Stagger, fully heal SP. (does not activate when Corroded)\n\nFor an ally with all Minus Coin Skills: gain 5 [Paralysis] at Turn Start.
   PL: Na koniec tury sojusznik zyskuje w następnej turze 2 Moc [Breath] za każdą Umiejętność ataku, która zadała obrażenia do końca tury.\n- W walkach skupionych zyskuje 4 Moc [Breath].\n\nNa początku tury nakłada na sojusznika z najmniejszym HP 2 Oddechu, 2 Licznika [Breath] i 2 [Protection].\n\nSojusznik zadaje +(wartość bezwzględna Poczytalności. min. 0)% obrażeń wrogom\n\nGdy sojusznik z Umiejętnościami z monetami Plus dochodzi do siebie z Przełamania, odzyskuje całą Poczytalność (nie uruchamia się w stanie Korozji E.G.O).\n\nSojusznik z samymi monetami Minus zyskuje na początku tury 5 [Paralysis]

11. [AI · name] 의리 사슬
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9789].name
   EN: Chains of Loyalty
   PL: Łańcuch lojalności

12. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 둘(환상체일 경우 무작위 부위 둘, 적이 단일 대상일 경우 효과가 중첩되지 않음)를 선택하여 다음 턴부터 턴 시작 시 [Binding] 5, [DefenseDown] 3을 부여.\n\n적이 흐트러짐에서 풀려날 때, 보유한 흐트러짐 구간이 없다면 대상의 현재 체력 기준 66%에 새로운 흐트러짐 구간 추가 (전투 당 3회).아군이 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬(본인 또는 아군을 대상으로 하는 경우 포함)로 적을 흐트러뜨릴 경우 (E.G.O 스킬 제외), 다음 턴에 대상이 보유한 [Vibration] 위력의 절반만큼 다른 무작위 적들(환상체일 경우, 부위)에게 [Vibration] 위력을 나누어 부여하고 흐트러진 대상은 보유한 [Vibration] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].desc
   EN: First Turn Start of a wave: select 2 enemies with the slowest Speed(or 2 random Abnormality parts. The effect does not stack if the enemy is singular) and inflict 5 [Binding] and 3 [DefenseDown] at Turn Start starting next turn.\n\nWhen the enemy recovers from Stagger, and if they don't have any remaining Stagger Thresholds, create a new Stagger Threshold at 66% mark of the target's current HP (3 times per Encounter). If an ally Staggers an enemy with an Attack Skill(except E.G.O Skills) that applies [Vibration] Potency or [Vibration] Count(including on self or on ally), randomly inflict [Vibration] Potency equal to half of the [Vibration] Potency on target between other enemies(or other Abnormality parts), and increase [Vibration] Potency on the Staggered target by x2.
   PL: Na pierwszym początku tury fali wybiera 2 wrogów z najniższą Szybkością (w przypadku Anomalii — dwie losowe Partie; nie kumuluje się dla wrogów z jedną Partią) i od następnej tury nakłada na nich na początku tury 5 [Binding] i 3 [DefenseDown].\n\nGdy wróg dochodzi do siebie z Przełamania i nie ma już innych progów, dodaje nowy Próg Przełamania przy 66% bieżącego HP celu (3 razy na potyczkę). Gdy sojusznik przełamie wroga Umiejętnością ataku nakładającą Moc [Vibration] lub Licznik [Vibration] (łącznie z celami skierowanymi na siebie lub sojuszników) (poza Umiejętnościami E.G.O), nakłada w następnej turze połowę Mocy [Vibration] celu, dzieląc ją między innych losowych wrogów (w przypadku Anomalii — Partie), a Moc [Vibration] przełamanego celu rośnie 2 razy.

13. [AI · simpleDesc] 현재 체력 기준 66%에 새로운 흐트러짐 구간 추가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=94331].simpleDesc
   EN: Create a new Stagger Threshold at 66% mark of the target's current HP
   PL: — opis skrócony] Dodaje nowy Próg Przełamania przy 66% bieżącego HP celu

14. [AI · simpleDesc] 흐트러진 대상은 보유한 진동 위력이 2배로 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=94332].simpleDesc
   EN: [Vibration] Potency on the Staggered target increases by x2
   PL: — opis skrócony] Moc Wstrząsu przełamanego celu rośnie 2 razy

15. [AI · desc] [편성 6번 인격 전용 효과]\n턴 종료 시, 현재 체력이 최대 체력의 40% 미만이면, 다음 턴에 [Enhancement] 1 얻음\n\n턴 종료 시, 아군 중 흐트러진 대상이 있다면, 다음 턴에 [Aggro] 6 증가. [DefenseUp] 4 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19427].desc
   EN: [Effects apply only to #6 Deployed Identity]\nTurn End: at less than 40% HP, gain 1 [Enhancement] next turn\n\nTurn End: if there is a Staggered ally, gain +6 [Aggro] next turn and gain 4 [DefenseUp] next turn
   PL: [Efekt wyłącznie na Przydziale #6]\nNa koniec tury, jeżeli HP jest poniżej 40% Maks. HP, zyskuje w następnej turze 1 [Enhancement]\n\nNa koniec tury przy przełamanym sojuszniku zyskuje w następnej turze [Aggro] +6 i 4 [DefenseUp]

16. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] <style="upgradeHighlight">2</style> 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +<style="upgradeHighlight">10%</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].desc
   EN: Turn Start: inflict <style="upgradeHighlight">2</style> [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +<style="upgradeHighlight">10%</style> damage for every Stagger Level.
   PL: Na początku tury nakłada <style="upgradeHighlight">2</style> [Binding] na wroga, który doszedł do siebie z Przełamania w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest przełamany, zadaje +<style="upgradeHighlight">10%</style> obrażeń za każdy poziom Przełamania.

17. [AI · simpleDesc] 대상의 흐트러짐 단계에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].simpleDesc[abilityID=194351].simpleDesc ; dataList[id=29435].simpleDesc[abilityID=294351].simpleDesc ; dataList[id=9435].simpleDesc[abilityID=94351].simpleDesc
   EN: Deal more damage based on the target's Stagger LV
   PL: — opis skrócony] Zadaje więcej obrażeń w zależności od poziomu Przełamania celu

18. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].simpleDesc[abilityID=19435].simpleDesc
   EN: Inflict 2 Bind on the enemy that recovered from Stagger
   PL: — opis skrócony] Nakłada 2 Spętania na wroga, który doszedł do siebie z Przełamania

19. [AI · desc] [편성 6번 인격 전용 효과]\n턴 종료 시, 현재 체력이 최대 체력의 50% 미만이면, 다음 턴에 [Enhancement] 1 얻음\n\n턴 종료 시, 아군 중 흐트러진 대상이 있다면, 다음 턴에 [Aggro] 6 증가. [DefenseUp] 4 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29427].desc
   EN: [Effects apply only to #6 Deployed Identity]\nTurn End: at less than 50% HP, gain 1 [Enhancement] next turn\n\nTurn End: if there is a Staggered ally, gain +6 [Aggro] next turn and gain 4 [DefenseUp] next turn
   PL: [Efekt wyłącznie na Przydziale #6]\nNa koniec tury, jeżeli HP jest poniżej 50% Maks. HP, zyskuje w następnej turze 1 [Enhancement]\n\nNa koniec tury przy przełamanym sojuszniku zyskuje w następnej turze [Aggro] +6 i 4 [DefenseUp]

20. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] <style="upgradeHighlight">3</style> 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +<style="upgradeHighlight">12.5%</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29435].desc
   EN: Turn Start: inflict <style="upgradeHighlight">3</style> [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +<style="upgradeHighlight">12.5%</style> damage for every Stagger Level.
   PL: Na początku tury nakłada <style="upgradeHighlight">3</style> [Binding] na wroga, który doszedł do siebie z Przełamania w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest przełamany, zadaje +<style="upgradeHighlight">12.5%</style> obrażeń za każdy poziom Przełamania.

21. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29435].simpleDesc[abilityID=29435].simpleDesc
   EN: Inflict 3 Bind on the enemy that recovered from Stagger
   PL: — opis skrócony] Nakłada 3 Spętania na wroga, który doszedł do siebie z Przełamania

22. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 강제 흐트러짐 제외, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (턴당 3회 발동, 집중 전투에서는 부위로 판정)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and 4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (3 times per turn; in Focused Encounters, the Part)
   PL: Na koniec tury, gdy przełamie, dochodzi do siebie z Przełamania, a na początku następnej tury nakłada 4 Moc [Sinking] i 4 Licznika [Sinking] na wszystkich wrogów (1 raz na potyczkę, poza wymuszonym Przełamaniem, w potyczkach skupionych liczone per Partia)\n- Liczba aktywacji na potyczkę rośnie o 1 za każdą parę Tożsamości Wuthering Heights i Rodziny Edgar w składzie (maks. 4 na potyczkę, łącznie z rezerwą)\n\nPrzy zabiciu wroga zwiększa Licznik [Sinking] o 2 wroga z najmniejszym Licznikiem [Sinking] (3 razy na turę, w potyczkach skupionych liczone per Partia)

23. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] 1 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9435].desc
   EN: Turn Start: inflict 1 [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +7.5% damage for every Stagger Level.
   PL: Na początku tury nakłada 1 [Binding] na wroga, który doszedł do siebie z Przełamania w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest przełamany, zadaje +7.5% obrażeń za każdy poziom Przełamania.

24. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 1 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9435].simpleDesc[abilityID=9435].simpleDesc
   EN: Inflict 1 Bind on the enemy that recovered from Stagger
   PL: — opis skrócony] Nakłada 1 Spętania na wroga, który doszedł do siebie z Przełamania

25. [AI · desc] 정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시,\n대상의 ([Sinking] 위력 / 2)만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 <noparse>침잠</noparse> 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘 \n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9436].desc
   EN: On Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking](including [Sinking] Count and Unique <noparse>Sinking</noparse>), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)
   PL: Przy trafieniu atakiem wroga z Poczytalnością, jeżeli Poczytalność celu wynosi -45, zadaje obrażenia Przygnębienia równe Moc [Sinking] celu\n\nW potyczkach skupionych, przy trafieniu atakiem wrogów z sumą Mocy [Sinking] i Licznika [Sinking] co najmniej 10,\nzadaje obrażenia Przygnębienia równe (Moc [Sinking] celu/2) (1 raz na Umiejętność)\n\nJeżeli Umiejętność, która trafiła wroga, nakłada [Sinking] (łącznie z Licznikiem i 'Szczególnym <noparse>Zatonięciem</noparse>'), zamiast (Moc [Sinking]/2) zadaje obrażenia Przygnębienia równe (Moc [Sinking])\n(dotyczy tylko Umiejętności nakładającej [Sinking], która jako pierwsza trafiła atakiem w turze)

26. [AI · simpleDesc] 대상의 침잠에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9436].simpleDesc[abilityID=94361].simpleDesc ; dataList[id=9436].simpleDesc[abilityID=9436].simpleDesc
   EN: Deal Gloom damage based on Sinking on the target
   PL: — opis skrócony] Zadaje obrażenia Przygnębienia w zależności od Zatonięcia celu

27. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +12.5%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +25%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].desc
   EN: Skills deal <style="upgradeHighlight">+12.5% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+25% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Przełamania <style="upgradeHighlight">+12.5% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+25% obrażeń</style>.

28. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력 6</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of <style="upgradeHighlight">6 [Vibration] Potency</style> between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Przełamania Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli <style="upgradeHighlight">6 Moc [Vibration]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

29. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 <style="upgradeHighlight">(10+흐트러짐 단계x5)만큼</style> <style="upgradeHighlight">[Laceration] 위력을 얻고 그 수치만큼 </style>이번 턴과 다음 턴 동안 대상에게 [AttackDown] 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict <style="upgradeHighlight">(10 + Stagger LV x 5) [Laceration] Potency</style> and <style="upgradeHighlight">(10 + Stagger LV x 5)</style> [AttackDown] on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Przełamania, zamiast dochodzić do siebie z Przełamania otrzymują <style="upgradeHighlight">(10+poziom Przełamania x 5)</style> Moc [Laceration] oraz [AttackDown] równy tej wartości w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Przełamania).

30. [AI · simpleDesc] [Laceration] 위력 (10+흐트러짐 단계x5) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19020].simpleDesc[abilityID=19020].simpleDesc
   EN: Inflict (10 + Stagger Level x 5) [Laceration] Potency
   PL: — opis skrócony] Nakłada (10+poziom Przełamania x 5) Moc [Laceration]

31. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 공격 레벨이 1 증가 <style="upgradeHighlight">(최대 4)</style>.\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 공격 레벨이 2 증가 <style="upgradeHighlight">(최대 5)</style>.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally gains 1 'Offense Level' next turn. <style="upgradeHighlight">(Max 4)</style>\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, gain 2 'Offense Level' next turn instead. <style="upgradeHighlight">(Max 5)</style>
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje Poziom Ataku +1 na następną turę <style="upgradeHighlight">(maks. 4)</style>.\n\nSojusznicy z Umiejętnościami ataku atrybutu Przygnębienia lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego Poziom Ataku +2 na następną turę <style="upgradeHighlight">(maks. 5)</style>.

32. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 3, [Sinking] 횟수 2 부여 (동일한 적에게는 턴 당 1회 발동).\n\n<style="upgradeHighlight">우울 또는 색욕 공명을 발동하였다면</style> 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 2, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict 3 [Sinking] Potency and +2 [Sinking] Count at Turn End. (Once per enemy per turn)\n\nWhen <style="upgradeHighlight">activating Gloom or Lust Resonance</style>, inflict 2 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada 3 Moc [Sinking] i 2 Liczniki [Sinking] na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Przygnębienia lub Żądzy</style>, na początku walki nakłada 2 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

33. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 2 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 3</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">2 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">3 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują <style="upgradeHighlight">2 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują <style="upgradeHighlight">3 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

34. [AI · desc] 전투 시작 시, 무작위 아군 하나가 <style="upgradeHighlight">[Breath] 위력 4 얻음</style> (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 <style="upgradeHighlight">[Breath] 위력 4 얻고 [Breath] 횟수 3 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19063].desc
   EN: Combat Start: a random ally gains <style="upgradeHighlight">4 [Breath] Potency</style>. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain <style="upgradeHighlight">4 [Breath] Potency and +3 [Breath] Count.</style>
   PL: Na początku walki 1 losowy sojusznik zyskuje <style="upgradeHighlight">4 Moc [Breath]</style> (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Przygnębienia; ci sojusznicy zyskują <style="upgradeHighlight">4 Moc [Breath] i +3 Liczniki [Breath].</style>

35. [AI · desc] <style="upgradeHighlight">정신력이 0 미만인 적에게 입히는 피해량 40% 증가.</style>\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19065].desc
   EN: <style="upgradeHighlight">Deal +40% damage against enemies with less than 0 SP.</style>\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: <style="upgradeHighlight">Zadaje +40% obrażeń wrogom z Poczytalnością poniżej 0.</style>\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Przygnębienia zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Przygnębienie.

36. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">10</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">20</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].desc
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">10</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">20</style>)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku +2\n\nJeżeli główny cel jest w stanie [Vibration] i Przełamany, Umiejętność zadaje +(poziom Przełamania x <style="upgradeHighlight">10</style>)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Przełamania x <style="upgradeHighlight">20</style>)% obrażeń

37. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x10)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 10)% damage with the Skill
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 10)% obrażeń Umiejętnością

38. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 20)% damage with the Skill
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 20)% obrażeń Umiejętnością

39. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">4</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">4</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do <style="upgradeHighlight">4</style> razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Quixote Czerwonej Karty.

40. [AI · desc] [편성 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">3 ~ 5</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">4</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].desc
   EN: [Effects apply only to #5, <style="upgradeHighlight">#6</style> Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">3~5</style> Blunt bonus Damage.\n\nGloom Affinity Attack Skill: heal an additional <style="upgradeHighlight">4</style> HP as well.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, <style="upgradeHighlight">#6</style>]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo <style="upgradeHighlight">3 ~ 5</style> obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Przygnębienia: dodatkowo odzyskuje <style="upgradeHighlight">4</style> HP.

41. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +15%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +30%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].desc
   EN: Skills deal <style="upgradeHighlight">+15% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+30% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Przełamania <style="upgradeHighlight">+15% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+30% obrażeń</style>.

42. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력 8</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of <style="upgradeHighlight">8 [Vibration] Potency</style> between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Przełamania Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli <style="upgradeHighlight">8 Moc [Vibration]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

43. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 <style="upgradeHighlight">(12+흐트러짐 단계x6)만큼</style> [Laceration] 위력을 얻고 그 수치만큼 이번 턴과 다음 턴 동안 대상에게 [AttackDown]와 <style="upgradeHighlight">[DefenseDown]</style> 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict <style="upgradeHighlight">(12 + Stagger LV x 6) [Laceration] Potency</style> and <style="upgradeHighlight">(12 + Stagger LV x 6)</style> [AttackDown] and <style="upgradeHighlight">[DefenseDown]</style> on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Przełamania, zamiast dochodzić do siebie z Przełamania otrzymują <style="upgradeHighlight">(12+poziom Przełamania x 6)</style> Moc [Laceration] oraz [AttackDown] równy tej wartości i <style="upgradeHighlight">[DefenseDown]</style> w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Przełamania).

44. [AI · simpleDesc] [Laceration] 위력 (12+흐트러짐 단계x6) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29020].simpleDesc[abilityID=29020].simpleDesc
   EN: Inflict (12 + Stagger Level x 6) [Laceration] Potency
   PL: — opis skrócony] Nakłada (12+poziom Przełamania x 6) Moc [Laceration]

45. [AI · desc] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 <style="upgradeHighlight">[Burst] 위력 3</style>, [Burst] 횟수 1 부여.\n\n<style="upgradeHighlight">우울 속성 스킬을 사용할 경우, 효과가 강화되어 [Burst] 위력 3, [Burst] 횟수 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29023].desc
   EN: When inflicting [Burst] Potency with Skill effects, Inflict <style="upgradeHighlight">3 [Burst] Potency</style> and +1 [Burst] Count on target.\n\n<style="upgradeHighlight">If the Skill's Affinity was Gloom, inflict 3 [Burst] Potency and +2 [Burst] Count instead.</style>
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Burst], nakłada <style="upgradeHighlight">3 Moc [Burst]</style> i 1 Licznika [Burst] na cel.\n\n<style="upgradeHighlight">Umiejętność atrybutu Przygnębienia: efekt jest wzmocniony i nakłada 3 Moc [Burst] oraz 2 Liczniki [Burst].</style>

46. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 <style="upgradeHighlight">공격 레벨이 2 증가</style> (최대 4).\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 <style="upgradeHighlight">공격 레벨이 3 증가 (최대 6)</style>.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally <style="upgradeHighlight">gains 2 'Offense Level' next turn</style>. (Max 4)\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, <style="upgradeHighlight">gain 3 'Offense Level' next turn instead. (Max 6)</style>
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje <style="upgradeHighlight">Poziom Ataku +2</style> na następną turę (maks. 4).\n\nSojusznicy z Umiejętnościami ataku atrybutu Przygnębienia lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego <style="upgradeHighlight">Poziom Ataku +3 na następną turę (maks. 6)</style>.

47. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 <style="upgradeHighlight">[Sinking] 위력 4, [Sinking] 횟수 3 부여</style> (동일한 적에게는 턴 당 1회 발동).\n\n우울 또는 색욕 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 3, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict <style="upgradeHighlight">4 [Sinking] Potency and +3 [Sinking] Count</style> at Turn End. (Once per enemy per turn)\n\nWhen activating Gloom or Lust Resonance, inflict 3 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada <style="upgradeHighlight">4 Moc [Sinking] i 3 Liczniki [Sinking]</style> na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu Rezonansu Przygnębienia lub Żądzy, na początku walki nakłada 3 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

48. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 3 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 4</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">3 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">4 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują <style="upgradeHighlight">3 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują <style="upgradeHighlight">4 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

49. [AI · desc] 전투 시작 시, <style="upgradeHighlight">무작위 아군 둘</style>이 [Breath] 위력 4 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 4 얻고 [Breath] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29063].desc
   EN: Combat Start: <style="upgradeHighlight">two random allies</style> gain 4 [Breath] Potency. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain 4 [Breath] Potency and +3 [Breath] Count.
   PL: Na początku walki <style="upgradeHighlight">dwóch losowych sojuszników</style> zyskuje 4 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Przygnębienia; ci sojusznicy zyskują 4 Moc [Breath] i +3 Liczniki [Breath].

50. [AI · desc] <style="upgradeHighlight">정신력이 없거나 0 미만인 적에게 입히는 피해량 50% 증가.</style>\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29065].desc
   EN: <style="upgradeHighlight">Deal +50% damage against enemies that are non-SP units or have less than 0 SP.</style>\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: <style="upgradeHighlight">Zadaje +50% obrażeń wrogom bez Poczytalności lub z Poczytalnością poniżej 0.</style>\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Przygnębienia zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Przygnębienie.

51. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +<style="upgradeHighlight">3</style>\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">12.5</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">25</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain Offense Level <style="upgradeHighlight">+3</style>\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">12.5</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">25</style>)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku <style="upgradeHighlight">+3</style>\n\nJeżeli główny cel jest w stanie [Vibration] i Przełamany, Umiejętność zadaje +(poziom Przełamania x <style="upgradeHighlight">12.5</style>)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Przełamania x <style="upgradeHighlight">25</style>)% obrażeń

52. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x12.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 12.5)% damage with the Skill
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 12.5)% obrażeń Umiejętnością

53. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x25)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 25)% damage with the Skill
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 25)% obrażeń Umiejętnością

54. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">6</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">6</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do <style="upgradeHighlight">6</style> razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Quixote Czerwonej Karty.

55. [AI · desc] [편성 5번, 6번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">5 ~ 7</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">6</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].desc
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">5~7</style> Blunt bonus Damage\n\nGloom Attack Skills: Heal <style="upgradeHighlight">6</style> HP as well
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, #6]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo <style="upgradeHighlight">5 ~ 7</style> obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Przygnębienia: odzyskuje <style="upgradeHighlight">6</style> HP.

56. [AI · name] 여우비
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9011].name
   EN: Sunshower
   PL: Ślepy Deszcz

57. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 가하는 피해량 +10%.\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9015].desc
   EN: Skills deal +10% damage to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal +20% damage instead.
   PL: Umiejętności zadają +10% obrażeń wrogom w stanie Przełamania.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje +20% obrażeń.

58. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 [Vibration] 위력 4 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of 4 [Vibration] Potency between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Przełamania Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli 4 Moc [Vibration] między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

59. [AI · desc] 적이 흐트러짐 상태에 빠질 때마다 아군 중 가장 체력이 적은 인격이 최대 체력의 5%만큼 체력을 회복.\n\n회복 효과를 받는 인격이 탐식 속성 공격 스킬을 보유한 경우, 효과가 강화되어 최대 체력의 10%만큼을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9017].desc
   EN: Whenever an enemy is Staggered, the ally with the least HP heals 5% of their Max HP.\n\nIf said ally has Gluttony Affinity Attack Skills, heal 10% of Max HP instead.
   PL: Za każdym razem, gdy wróg ulega Przełamaniu, sojusznik z najmniejszym HP odzyskuje 5% Maks. HP.\n\nJeżeli ta Tożsamość ma Umiejętności ataku Obżarstwa, zamiast tego odzyskuje 10% Maks. HP.

60. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 (8+흐트러짐 단계x4)만큼 [Laceration] 위력을 얻고 그 수치의 절반만큼 이번 턴과 다음 턴 동안 대상에게 [AttackDown] 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict (8 + Stagger LV x 4) [Laceration] Potency and (8 + Stagger LV x4)/2 [AttackDown] on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Przełamania, zamiast dochodzić do siebie z Przełamania otrzymują (8+poziom Przełamania x 4) Moc [Laceration] oraz [AttackDown] równy połowie tej wartości w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Przełamania).

61. [AI · simpleDesc] [Laceration] 위력 (8+흐트러짐 단계x4) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].simpleDesc[abilityID=9020].simpleDesc
   EN: Inflict (8 + Stagger Level x 4) [Laceration] Potency
   PL: — opis skrócony] Nakłada (8+poziom Przełamania x 4) Moc [Laceration]

62. [AI · desc] 턴 시작 시, 우울 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 2종 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9021].desc
   EN: Turn Start: gain +1 Gloom E.G.O resource and +1 E.G.O resource of 2 other random Affinities.
   PL: Na początku tury zyskuje +1 zasobu E.G.O atrybutu Przygnębienia oraz +1 zasobów E.G.O 2 innych losowych atrybutów.

63. [AI · simpleDesc] 우울 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 2종 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9021].simpleDesc[abilityID=9021].simpleDesc
   EN: Gain +1 Gloom E.G.O resource and +1 E.G.O resource of 2 other random Affinities.
   PL: — opis skrócony] Zyskuje +1 zasobu E.G.O atrybutu Przygnębienia oraz +1 zasobów E.G.O 2 innych losowych atrybutów.

64. [AI · desc] 공격 가중치가 1인 스킬을 사용할 경우, 가하는 피해량 +15%.\n\n우울 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9022].desc
   EN: Skills with 1 Atk Weight deal +15% damage.\n\nWhen activating Gloom Absolute Resonance, apply 2 [AttackUp] to all allies at Combat Start.
   PL: Umiejętności z Wagą ataku 1 zadają +15% obrażeń.\n\nPrzy wywołaniu Pełnego Rezonansu Przygnębienia, na początku walki wszyscy sojusznicy zyskują 2 [AttackUp].

65. [AI · desc] 공격 가중치가 2 이상인 스킬을 사용하여 적에게 적중 시, 가하는 피해량 +20%.\n\n공격 가중치가 2 이상인 스킬 또는 우울 속성 스킬을 사용하여 적에게 적중 시, 입힌 피해량의 20%만큼 해당 아군이 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9025].desc
   EN: When using a Skill with 2+ Atk Weight, increase its damage by 20%.\n\nWhen hitting an enemy with a Skill with 2+ Atk Weight or a Gloom Affinity Skill, heal by 20% of the damage dealt.
   PL: Umiejętności z Wagą ataku 2 lub wyższą zadają +20% obrażeń przy trafieniu wroga.\n\nPrzy trafieniu wroga Umiejętnością z Wagą ataku 2 lub wyższą albo atrybutu Przygnębienia, ten sojusznik odzyskuje HP równe 20% zadanych obrażeń.

66. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 공격 레벨이 1 증가 (최대 3).\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 공격 레벨이 2 증가 (최대 4).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally gains 1 'Offense Level' next turn. (Max 3)\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, gain 2 'Offense Level' next turn instead. (Max 4)
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje Poziom Ataku +1 na następną turę (maks. 3).\n\nSojusznicy z Umiejętnościami ataku atrybutu Przygnębienia lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego Poziom Ataku +2 na następną turę (maks. 4).

67. [AI · desc] 흐트러짐 상태가 아닌 적에게 스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 [Laceration] 위력 1, [Laceration] 횟수 1 부여.\n\n색욕 속성 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 3, [Laceration] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9048].desc
   EN: When inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects against non-Staggered enemies, inflict 1 [Laceration] Potency and +1 [Laceration] Count.\n\nIf the Skill's Affinity was Lust, inflict 3 [Laceration] Potency and +1 [Laceration] Count instead.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Laceration] lub Szczególne Krwawienie na wroga niebędącego w stanie Przełamania, nakłada 1 Moc [Laceration] i 1 Licznika [Laceration] na cel.\n\nUmiejętność atrybutu Żądzy: zamiast tego nakłada 3 Moc [Laceration] i 1 Licznika [Laceration].

68. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 3, [Sinking] 횟수 2 부여 (동일한 적에게는 턴 당 1회 발동).\n\n우울 또는 색욕 완전 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 2, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict 3 [Sinking] Potency and +2 [Sinking] Count at Turn End. (Once per enemy per turn)\n\nWhen activating Gloom or Lust Absolute Resonance, inflict 2 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada 3 Moc [Sinking] i 2 Liczniki [Sinking] na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu Pełnego Rezonansu Przygnębienia lub Żądzy, na początku walki nakłada 2 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

69. [AI · desc] 전투 시작 단계에서 [Sinking] 상태인 적에게 가하는 피해량 +12.5%, 대상에게 받는 피해량 -12.5%.\n\n우울 속성 공격 스킬을 보유한 아군은 효과가 강화되어, [Sinking] 상태인 적에게 가하는 피해량 +20%, 대상에게 받는 피해량 -20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9061].desc
   EN: Deal +12.5% damage and take -12.5% damage against enemies that had [Sinking] at Combat Start.\n\nAllies with Gloom Affinity Attack Skills deal +20% damage and take -20% damage instead.
   PL: Na początku walki zadaje +12.5% obrażeń i otrzymuje -12.5% obrażeń od wrogów w stanie [Sinking].\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zadają +20% i otrzymują -20% obrażeń od wrogów w stanie [Sinking].

70. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 [Agility] 1 얻음.\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 [Agility] 2, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain 1 [Agility] next turn.\n\nIf the ally has Gloom Affinity Skills, gain 2 [Agility] and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują 1 [Agility] na następną turę.\n\nSojusznicy z Umiejętnościami ataku Przygnębienia: zamiast tego zyskują 2 [Agility] i 1 [ResultEnhancement] na następną turę.

71. [AI · desc] 전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9063].desc
   EN: Combat Start: a random ally gains 3 [Breath] Potency. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain 3 [Breath] Potency and +2 [Breath] Count.
   PL: Na początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Przygnębienia; ci sojusznicy zyskują 3 Moc [Breath] i +2 Liczniki [Breath].

72. [AI · desc] 정신력 감소로 인하여 부정적 효과(사기저하, 패닉)를 얻은 적에게 입히는 피해량 35% 증가.\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9065].desc
   EN: Deal +35% damage against enemies suffering negative effects (Low Morale, Panic) from SP loss.\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: Zadaje +35% obrażeń wrogom dotkniętym negatywnymi efektami (Niskie Morale, Panika) spowodowanymi utratą Poczytalności.\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Przygnębienia zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Przygnębienie.

73. [AI · desc] 전투 중 스킬을 사용하여 피해를 입힐 때 적이 흐트러질 경우, 대상의 최대 체력 33%만큼 (환상체일 경우, 해당 부위) 고정 체력 피해를 입히고 다음 턴에 [Vulnerable] 2 부여 (전투 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9067].desc
   EN: Enemies Staggered by taking Skill damage also receive fixed damage by 33% of their Max HP (for Abnormalities, the Part's HP), and are inflicted with 2 [Vulnerable] next turn. (Once per Encounter)
   PL: Podczas walki, gdy wróg ulega Przełamaniu od obrażeń Umiejętności, zadaje obrażenia stałe HP równe 33% Maks. HP celu (w przypadku Anomalii — danej Partii) i nakłada 2 [Vulnerable] na następną turę (1 raz na potyczkę).

74. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Vibration] 위력 5, [Vibration] 횟수 5 부여. (웨이브 당 최대 1회)\n\n[VibrationExplosion]이 적용된 적에게 이번 턴과 다음 턴에 [Vibration] 위력 5, [Vulnerable] 2 부여 (공격 스킬을 사용하여 [VibrationExplosion] 부여 시, 스킬 당 최대 1회).\n\n이번 턴에 대상에게 [VibrationExplosion]을 3회 부여하였을 경우, 다음 턴 시작 시 대상을 흐트러뜨리고 현재 체력 기준 66%, 33%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nInflict 5 [Vibration] and +5 [Vibration] Count to all enemies. (or all Abnormality parts; once per wave)\n\nApply 5 [Vibration] Potency and 2 [Vulnerable] this turn and next turn to enemies affected by [VibrationExplosion]. (activates once per Attack Skill that triggers [VibrationExplosion])\n\nAfter triggering 3 [VibrationExplosion] to a target this turn, Stagger the target at the next Turn Start and add a new Stagger Threshold at 66% and 33% marks of the target's current HP. (once per Encounter)\n\nWhen triggering [Switch_Vibration] or [FusionVibration], inflict 1 [Vulnerable] (3 times per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególny Wstrząs, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury nakłada 5 Moc [Vibration] i 5 Liczniki [Vibration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie) (do 1 raz na falę).\n\nNakłada 5 Moc [Vibration] i 2 [Vulnerable] w tej i następnej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą [VibrationExplosion]).\n\nPo wywołaniu 3 [VibrationExplosion] na celu w tej turze, przełamana go na początku następnej tury i dodaje nowy Próg Przełamania przy 66% i 33% bieżącego HP celu (uruchamia się 1 raz na potyczkę).\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (do 3 razy na turę)

75. [AI · simpleDesc] 대상을 흐트러짐 상태로 만듦
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].simpleDesc[abilityID=90921].simpleDesc
   EN: Staggers target
   PL: — opis skrócony] Przełamuje cel

76. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용하여 적에게 적중 시, 대상에게 [Sinking] 위력 5 부여.\n\n턴 시작 시, 모든 적 또는 부위가 각자 직전 턴에 피격을 받아 소모한 [Sinking] 횟수의 절반만큼 [Sinking] 횟수를 다시 얻음.\n\n기본 공격 스킬 적중시, (대상의 [Sinking] 위력/10)만큼 우울 속성 피해 (최소 피해 1)\n\n공격 스킬 적중 시, 대상의 0 미만의 정신력 1 당 스킬 피해량 +1%.\n- 대상이 패닉 상태면, 대신 스킬 피해량 +50%\n- 정신력이 없는 대상이면, 대상이 보유한 [Sinking] 위력 2 당 스킬 피해량 +1%. 침잠 위력이 90 이상이면, 대신 스킬 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nOn Hit against an enemy with a Skill: inflict 5 [Sinking] Potency.\n\nTurn Start: enemies or Parts with [Sinking] regain ([Sinking] Count each enemy lost On Hit last turn / 2) [Sinking] Count.\n\nOn Hit with a Base Attack Skill: deal ([Sinking] Potency on target / 10) Gloom damage (min 1 damage)\n\nOn Hit with an Attack Skill: if the target's SP is below 0, Skill deals more damage the further the target's SP is from 0 (+1% damage per SP)\n- If the target is Panicked, deal +50% damage instead\n- For targets that are Non-SP Units: Deal +1% damage for every 2 [Sinking] Potency on target. If target has 90+ [Sinking] Potency, deal +50% damage instead
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nPrzy trafieniu wroga Umiejętnością, nakłada 5 Moc [Sinking] na cel.\n\nNa początku tury wszyscy wrogowie lub Partie w stanie [Sinking] odzyskują połowę Liczników [Sinking] zużytych przez trafienie w poprzedniej turze.\n\nPrzy trafieniu Umiejętnością podstawową, zadaje obrażenia Przygnębienia równe (Moc [Sinking] celu/10) (min. 1 obrażeń)\n\nPrzy trafieniu Umiejętnością ataku, jeżeli Poczytalność celu jest poniżej 0, Umiejętność zadaje więcej obrażeń im dalej Poczytalność celu od 0 (+1% obrażeń za każdy punkt Poczytalności).\n- Jeżeli cel jest w Panice, zamiast tego zadaje +50% obrażeń\n- Dla celów bez Poczytalności: zadaje +1% obrażeń za każde 2 Moc [Sinking] celu. Jeżeli cel ma 90+ Moc [Sinking], zamiast tego zadaje +50% obrażeń

77. [AI · simpleDesc] 우울 속성 피해 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].simpleDesc[abilityID=90962].simpleDesc ; dataList[id=9174].simpleDesc[abilityID=91741].simpleDesc
   EN: Inflict Gloom Affinity damage
   PL: — opis skrócony] Zadaje obrażenia Przygnębienia

78. [AI · desc] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 시작 단계에서 [Breath] 상태인 무작위 아군이 스킬을 사용하여 적에게 치명타 피해를 입힐 경우, 다음 턴 시작 시 모든 아군이 [Breath] 위력 7 얻고 [Breath] 횟수 7 증가 (턴 당 1회 발동).\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격이 사용하는 스킬 3의 최종 위력 +3, 더하기 코인 위력 +(12/코인 수), 피해량 +(50/코인 수)%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 최종 위력 +(12/코인수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nCombat Start: If a random ally with [Breath] Critical Hits on an enemy with a Skill, all allies gain 7 [Breath] Potency and +7 [Breath] Count at the next Turn Start. (Once per turn)\n\nSkill 3 of Identities with Skills that apply or gain [Breath] Potency or Count(not counting E.G.O Skills): Final Power +3, Plus Coin Power +(12 / # of Coins), damage dealt +(50 / # of Coins)%.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Final Power +(12 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that apply or gain [Breath] Potency or Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Licznik [Breath], uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nPodczas fazy walki, gdy losowy sojusznik w stanie [Breath] zada wrogowi Krytykę Umiejętnością, na początku następnej tury wszyscy sojusznicy zyskują 7 Moc [Breath] i 7 Liczniki [Breath] (uruchamia się 1 raz na turę).\n\nUmiejętność 3 Tożsamości z Umiejętnościami nakładającymi lub zyskującymi Moc [Breath] lub Licznik [Breath] (poza Umiejętnościami E.G.O): Moc Końcowa +3, Moc Monety Plus +(12/liczba monet), obrażenia +(50/liczba monet)%.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Końcową +(12/liczba monet) (min. 1, zaokrąglając w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku nakładającymi lub zyskującymi Moc [Breath] lub Licznik [Breath]). Pierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Przygnębienia; ci sojusznicy zyskują 3 Moc [Breath] i 2 Liczniki [Breath].

79. [AI · simpleDesc] [Breath] 위력 3 얻음. 우울 속성 공격 스킬 보유 시, [Breath] 횟수 2 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=90982].simpleDesc ; dataList[id=9179].simpleDesc[abilityID=91791].simpleDesc
   EN: Gain 3 [Breath] Potency. Allies with Gloom Affinity Attack Skills gain an additional +2 [Breath] Count
   PL: — opis skrócony] Zyskuje 3 Moc [Breath]. Z Umiejętnościami ataku Przygnębienia dodatkowo +2 Liczniki [Breath]

80. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x 7.5)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x 15)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku +2\n\nJeżeli główny cel jest w stanie [Vibration] i Przełamany, Umiejętność zadaje +(poziom Przełamania x 7.5)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Przełamania x 15)% obrażeń

81. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 7.5)% damage with the Skill
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 7.5)% obrażeń Umiejętnością

82. [AI · simpleDesc] 조건 만족시, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 15)% damage with the Skill instead
   PL: — opis skrócony] Przy spełnionych warunkach: zadaje +(poziom Przełamania x 15)% obrażeń Umiejętnością

83. [AI · desc] 아군이 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬(본인 또는 아군을 대상으로 하는 경우 포함)로 적을 흐트러뜨릴 경우 (E.G.O 스킬 제외), 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들(환상체일 경우, 무작위 부위)에게 [Vibration] 위력을 나누어 부여함\n\n 해당 효과를 부여할 다른 적들이 없는 경우, 효과가 변경되어 다음 턴에 대상이 보유한 [Vibration] 위력이 1.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].desc
   EN: When an ally Staggers an enemy with an Attack Skill(except E.G.O Skills) that applies(including on self) [Vibration] Potency or Count, randomly apply 1/3 of the [Vibration] Potency on target between other enemies(or a random Abnormality Part) next turn.\n\nIf there are no other enemies to apply the above effect to, multiply [Vibration] Potency on target by 1.5 next turn.
   PL: Gdy sojusznik przełamie wroga Umiejętnością ataku nakładającą Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika; poza Umiejętnościami E.G.O), na następną turę dzieli 1/3 Mocy [Vibration] celu między innych losowych wrogów (w przypadku Anomalii — losowe Partie).\n\nJeżeli nie ma innych wrogów do nałożenia tego efektu, zamiast tego na następną turę Moc [Vibration] celu rośnie 1.5 razy

84. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n우울 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Sinking] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(E.G.O 스킬 사용 시 소모한 정신력x2.5)%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].desc
   EN: Activates when using E.G.O Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'.\n\nGain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nGloom E.G.O Skills: Inflict additional [Sinking] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(SP consumed to activate E.G.O Skill x 2.5)% damage.
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Przygnębieniu + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Przygnębienia: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Sinking] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Poczytalność zużyta przy użyciu Umiejętności E.G.O x 2.5)% obrażeń.

85. [AI · simpleDesc] 소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].simpleDesc[abilityID=9126].simpleDesc
   EN: Gain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: — opis skrócony] Zyskuje Moc Końcową równą (zasoby E.G.O Przygnębieniu + suma pozostałych/3), zadaje więcej obrażeń

86. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 3회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (3 times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do 3 razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Quixote Czerwonej Karty.

87. [AI · desc] [편성 5번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, 3만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 3만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].desc
   EN: [Effects apply only to #5 Deployed Identity]\n\nWhen hitting an enemy with a Blunt Skill, deal 3 bonus Blunt damage.\n\nGloom Affinity Attack Skill: heal an additional 3 HP as well.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo 3 obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Przygnębienia: dodatkowo odzyskuje 3 HP.

88. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n이번 턴에 대상에게 [VibrationExplosion]을 6회 부여하였을 경우, 대상의 현재 체력 기준 0%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nWhen [VibrationExplosion] triggers on a target for the 6th time this turn, add an additional Stagger Threshold at 0% mark of their current HP (once per Encounter)\n\nInflict 1 [Vulnerable] when triggering [Switch_Vibration] or [FusionVibration] (once per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPo 6. nałożeniu [VibrationExplosion] na cel w tej turze dodaje nowy próg Przełamania przy 0% aktualnego HP celu (1 raz na walkę)\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (maks. 1 raz na turę)

89. [AI · simpleDesc] 흐트러짐 구간 추가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].simpleDesc[abilityID=9165].simpleDesc
   EN: Add a new Stagger Threshold
   PL: — opis skrócony] Dodaje nowy próg Przełamania

90. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, [Sinking]을 보유한 적(환상체일 경우, 모든 부위)들이 (직전 턴에 피격을 받아 소모한 [Sinking] 횟수/3)만큼 [Sinking] 횟수를 다시 얻음.\n\n기본 스킬 적중 대상의 정신력이 0 미만일 경우(정신력이 없을 경우 우울 내성이 1.5 이상일 때), ([Sinking] 위력/10)만큼 우울 속성 피해를 입힘 (최소 피해 1, 해당 효과는 턴 당 10회 발동 가능)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: enemies with [Sinking](for Abnormalities, all Parts) regain ([Sinking] Count lost on hit last turn / 3) [Sinking] Count.\n\nIf the Base Attack Skill hits against a target with less than 0 SP(for enemies that are Non-SP units, if they have 1.5+ Gloom Resist.), inflict ([Sinking] Potency / 10) Gloom Affinity damage (min 1, 10 times per turn for this effect)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury wrogowie w stanie [Sinking] (w przypadku Anomalii — wszystkie Partie) odzyskują (Liczniki [Sinking] zużyte przez trafienie w poprzedniej turze/3) Liczników [Sinking].\n\nJeżeli trafiony Umiejętnością podstawową cel ma Poczytalność poniżej 0 (gdy cel nie ma Poczytalności — odporność na Przygnębienia co najmniej 1.5), zadaje (Moc [Sinking]/10) obrażeń Przygnębienia (minimalne obrażenia 1, efekt może uruchomić się 10 razy na turę)

91. [AI · desc] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 획득하는 인격이 사용하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nSkill 3 of Identities with Skills(except E.G.O Skills) that gain [Breath] Potency or Count: Plus Coin Power +1\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that gain [Breath] Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count instead.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Licznik [Breath], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętność 3 Tożsamości zyskujących Moc [Breath] lub Licznik [Breath] poprzez Umiejętności (poza Umiejętnościami E.G.O): Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (z priorytetem dla Tożsamości zyskujących Liczniki [Breath] Umiejętnościami ataku). Priorytetowo stosuje się u sojuszników z Umiejętnościami ataku atrybutu Przygnębienia; w takim przypadku zyskuje 3 Moc [Breath] i 2 Liczniki [Breath]

92. [AI · desc] [편성 3번 인격 전용 효과]\n\n참격 스킬 공격 레벨 +(보유한 참격 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].desc
   EN: [Effects apply only to the #3 Deployed Identity]\n\nSlash Skills gain +(# of Slash Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nWhen attacking enemies Weak(greater than 1.0 Resist.; Staggered states don't count), to Slash, deal +(5 + (target's Slash Resist. x 10))% damage. (max 25%)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nUmiejętności Cięcia zyskują Poziom Ataku +(posiadana liczba Umiejętności podstawowych ataku Cięcia) (identyczne Umiejętności liczone jako jedna; maks. 3).\n\nPrzy atakowaniu wrogów ze słabością do Cięcia (odporność przekracza 1.0; z pominięciem stanów Przełamania) zadaje +(5+odporność celu na Cięcie x 10)% obrażeń (maks. 25%).

93. [AI · desc] 타격 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 타격 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 타격 유형인 아군이 턴 시작 시 [HitDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n반격 스킬 사용 시 (강화 반격 제외), 최대 체력의 7.5%만큼 보호막을 얻고 피해량 +20%. 반격 스킬 사용 중 피격 시 피해로 흐트러지지 않음 (인격 별로 전투당 1회).\n\n중지 소속 인격이 턴 시작 시 [HitResultUp] 1, [Endurance] 2 얻음. 중지 소속 인격이 반격 스킬 사용 시, 위의 반격 스킬 강화 효과가 전투당 2회 발동하고 반격 스킬의 피해량이 +40%로 강화됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].desc
   EN: Blunt Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Blunt base Attack Skills this turn. (max 3)\n\nAllies with Blunt Attack Type for all of their base Attack Skills gain 2 [HitDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nWhen using a Counter Skill(except Power Counters), gain 7.5% of this unit's max HP as Shield HP and deal +20% damage. Cannot be Staggered by damage when using a Counter Skill (once per Identity per Encounter)\n\nAt Turn Start, The Middle Identities gain 1 [HitResultUp] and 2 [Endurance]; when The Middle Identity uses a Counter Skill, the above Counter Skill enhancement activates twice per Encounter and deals +40% damage instead.
   PL: Umiejętności podstawowe ataku Uderzenia zyskują Moc Starcia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających Umiejętności podstawowych ataku Uderzenia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie Umiejętności podstawowe ataku są typu Uderzenia, zyskują na początku tury 2 [HitDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nPrzy użyciu Umiejętności Kontry (z pominięciem Wzmocnionej Kontry) zyskuje Tarczę równą 7.5% Maks. HP i zadaje +20% obrażeń. Przy otrzymaniu obrażeń podczas używania Umiejętności Kontry nie ulega Przełamaniu (1 raz na walkę na Tożsamość).\n\nTożsamości frakcji Środkowego zyskują na początku tury 1 [HitResultUp] i 2 [Endurance]. Przy użyciu Umiejętności Kontry przez Tożsamości frakcji Środkowego powyższy efekt wzmocnienia Kontry uruchamia się 2 razy na walkę, a obrażenia Kontry są wzmocnione do +40%.

94. [AI · name] 앙갚음 장부
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].name
   EN: The Book of Vengeance
   PL: Księga zemsty

95. [AI · simpleDesc] 반격 스킬 사용시 피해로 흐트러지지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92042].simpleDesc
   EN: Cannot be Staggered from damage when counterattacking
   PL: — opis skrócony] Nie ulega Przełamaniu od obrażeń przy użyciu Umiejętności Kontry

96. [AI · desc] 턴 시작 시, [Laceration] 및 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n아군이 합 승리 시, 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소 (아군 1명당 턴 당 1회)\n\n적이 [Laceration] 피해로 흐트러질 수 있으며, 적이 합 진행 중 [Laceration] 피해로 흐트러지면, 적의 남은 코인 수만큼 [Laceration]을 발동시키고, 발동한 횟수만큼 [Laceration] 횟수 감소 \n\n모든 적이 [Laceration]이 부여되어 있으면 방어 레벨 2 감소. 턴 종료 시 ([Laceration]이 발동한 횟수 X 2)만큼 다음 턴에 [DefenseDown]를 얻음 (최대 20)\n\n스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 [Laceration] 위력 3, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\nOn ally Clash Win: activate the enemy's [Laceration] once and reduce [Laceration] Count by 1 (once per turn for each ally)\n\nEnemies become Staggerable by [Laceration] Damage; if an enemy gets Staggered due to [Laceration] damage mid-Clash, activate [Laceration] (# of remaining enemy Coins) times and reduce [Laceration] Count by (# of [Laceration] activations)\n\nIf all enemies have [Laceration], they lose 2 Defense Levels. At Turn End, inflict (# of [Laceration] activations x 2) [DefenseDown] next turn (max 20)\n\nWhen inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects, inflict 3 [Laceration] Potency and +1 [Laceration] Count on the target
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające [Laceration] lub Szczególne Krwawienie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPrzy wygranej Starciu sojusznika wywołuje [Laceration] wroga 1 raz, a Liczniki [Laceration] maleją o 1 (1 raz na turę na sojusznika)\n\nWrogowie mogą ulegać Przełamaniu od obrażeń [Laceration]; jeżeli wróg ulega Przełamaniu od obrażeń [Laceration] w trakcie Starcia, wywołuje [Laceration] tyle razy, ile wynosi liczba pozostałych monet wroga, a Liczniki [Laceration] maleją o liczbę wywołań\n\nJeżeli wszyscy wrogowie mają nałożone [Laceration], ich Poziom Obrony maleje o 2. Na koniec tury zyskują (liczba wywołanych [Laceration] x 2) [DefenseDown] na następną turę (maks. 20)\n\nZa każde nałożenie Mocy [Laceration] lub Szczególnego Krwawienia efektem Umiejętności nakłada na cel 3 Moc [Laceration] i 1 Licznik [Laceration]

97. [AI · desc] 턴 시작 시, 자신의 [Vibration] 횟수가 8 이상이면 합 위력 +1\n\n자신의 [Vibration] 횟수를 소모하는 스킬로 적을 처치하거나 흐트러짐 상태로 만들었으면, (소모한 [Vibration] 횟수 / 4)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].desc
   EN: Turn Start: at 8+ [Vibration] Count, Clash Power +1\n\nWhen defeating or Staggering an enemy with a Skill that consumes [Vibration] Count on self: gain +([Vibration] Count consumed / 4) [Vibration] Count (once per Skill)
   PL: Na początku tury przy co najmniej 8 Licznikach [Vibration] Moc Starcia +1\n\nGdy pokona wroga lub przełamie go Umiejętnością zużywającą własne Liczniki [Vibration], zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/4) (1 raz na Umiejętność)

98. [AI · simpleDesc] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=91641].simpleDesc ; dataList[id=9166].simpleDesc[abilityID=91662].simpleDesc ; dataList[id=9167].simpleDesc[abilityID=91672].simpleDesc
   EN: When winning a Clash with a Skill that consumes [Vibration] Count: gain [Vibration] Count
   PL: — opis skrócony] Gdy pokona wroga lub przełamie go Umiejętnością zużywającą Liczniki Wstrząsu, zwiększa Liczniki Wstrząsu

99. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n자신의 [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration] 이 없다면 대상의 [Vibration] 횟수 3 증가\n\n턴 시작 시 합 위력이 (자신의 [Vibration] 횟수/5)만큼 증가. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가  (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency or Count. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that consumed [Vibration] Count on self: if the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain Clash Power +([Vibration] Count on self / 5) (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: if the target is defeated or Staggered, gain +([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration] lub Liczniki [Vibration], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych; nie uruchamia się dla Tożsamości zyskujących same Liczniki [Vibration])\n\nPrzy wygranej Starciu Umiejętnością zużywającą własne Liczniki [Vibration], jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3\n\nNa początku tury Moc Starcia rośnie o (własne Liczniki [Vibration]/5) (maks. 3)\n\nPrzy użyciu Umiejętności zużywającej własne Liczniki [Vibration], gdy pokona wroga lub przełamie go, zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/2) (1 raz na Umiejętność)

100. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하거나 자신의 [Vibration] 횟수를 소모하는 스킬로 합 승리 시 남은 코인만큼 대상에게 [Vibration] 위력 부여. 자신의 진동 횟수 증가 (스킬당 자신의 진동 횟수 최대 3 증가). 대상에게 [Vibration]이 없으면, 대상의 [Vibration] 횟수 3 증가.\n\n턴 시작 시 [ParryingResultUp]를 1 + (자신의 [Vibration] 횟수/5)만큼 얻음. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)\n\n스킬의 피해량 +(자신이 소모한 [Vibration] 횟수 + 적이 보유한 [Vibration] 위력 + 5)% (E.G.O 스킬 제외, 최대 50%)\n대상에게 [VibrationNesting]이 있을 때, 그 대상에게 중첩되지 않은 유형의 [Vibration]으로 [Switch_Vibration], [FusionVibration]을 사용하면, 턴 종료 시 대상이 보유한 [VibrationNesting]을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that inflicts [Vibration] Potency or Count, or consumes [Vibration] Count on self: inflict (# of remaining Coins) [Vibration] Potency against the target and gain (# of remaining Coins) Tremor Count (max +3 Tremor Count gained per Skill). If the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain (1 + ([Vibration] Count on self / 5)) [ParryingResultUp]. (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: when defeating or Staggering a target, gain ([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)\n\nSkills deal +([Vibration] consumed on self + [Vibration] Potency on the enemy + 5)% damage (except E.G.O Skills; max 50%)\nWhen the target has [VibrationNesting], when triggering either [Switch_Vibration] or [FusionVibration] against the enemy with a type of [Vibration] they don't have in their [VibrationNesting], extend the [VibrationNesting] on target at Turn End to the next turn
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych; nie uruchamia się dla Tożsamości zyskujących same Liczniki [Vibration])\n\nPrzy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Liczniki [Vibration] albo zużywającą własne Liczniki [Vibration] nakłada na cel Moc [Vibration] równą pozostałym monetom; zwiększa własne Liczniki Wstrząsu (maks. +3 Liczników Wstrząsu na Umiejętność). Jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3.\n\nNa początku tury zyskuje 1 [ParryingResultUp] + (własne Liczniki [Vibration]/5) (maks. 3)\n\nPrzy użyciu Umiejętności zużywającej własne Liczniki [Vibration], gdy pokona wroga lub przełamie go, zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/2) (1 raz na Umiejętność)\n\nUmiejętność zadaje +(zużyte własne Liczniki [Vibration] + Moc [Vibration] wroga + 5)% obrażeń (poza Umiejętnościami E.G.O; maks. 50%)\nGdy cel ma [VibrationNesting] i użyto [Switch_Vibration] lub [FusionVibration] typu [Vibration] nienakładającego się z typem celu, na koniec tury przedłuża [VibrationNesting] celu na następną turę

101. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작시, 무작위 적 하나에게 [WaveSinking] 1 부여\n\n[WaveSinking]를 보유한 적 사망 시, 대상의 [WaveSinking] 수치만큼 [WaveSinking] 수치가 최대치가 아닌 가장 높은 적에게 다음 턴 시작 시 [WaveSinking] 부여.\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 4, [Sinking] 횟수 3 부여 (적 1명 당 턴 당 1회 발동)\n우울 또는 색욕 완전 공명을 발동하였다면, 전투 시작 시, 모든 적 (환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 3, [Sinking] 횟수 3 부여.\n\n기본 공격 스킬 공격 종료 시, 적이 [Sinking] 위력이 10 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 5), 대상에게 [DefenseDown] 부여 (최대 5, 적 1명당 턴 당 1회 발동)\n\n턴 종료 시 정신력이 -45거나, 정신력이 없는 적의 수만큼 다음 턴에 모든 아군이 [AttackUp] 얻음 (최대 6)\n\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하거나 획득하는 기본 공격 스킬을 사용하여 적에게 적중 시, 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 턴 종료 시 자신의 정신력 5 회복 (인격 별로 턴 당 2회).\n턴 시작 시 정신력이 45일 경우 효과가 변경되어, 기본 공격 스킬을 사용하여 적중 시 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 대상 적에게 [Sinking] 횟수 3 부여 (인격 별로 턴 당 2회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: inflict 1 [WaveSinking] against a random enemy\n\nWhen an enemy with [WaveSinking] is killed, at the next Turn Start, transfer the [WaveSinking] Stack from the said enemy to an enemy with the highest, but not maxed, [WaveSinking] Stack\n\nWhen hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking', inflict 4 [Sinking] Potency and +3 [Sinking] Count at Turn End (once per turn for each enemy)\nCombat Start: when activating Gloom or Lust A-Reson., inflict 3 [Sinking] and +3 [Sinking] on all enemies (for Abnormalities, a random Part)\n\nAfter using a base Attack Skill, if the target has 10+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 5) and inflict the same amount as [DefenseDown] against the target (max 5; once per turn for each enemy)\n\nTurn End: all allies gain [AttackUp] equal to the number of enemies that have -45 SP or are Non-SP Units next turn (max 6)\n\nCoin Power +1 for Plus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\n\nWhen activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect from a Base Attack Skill that inflicts or gains [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', heal 5 SP at Turn End (2 times per turn per Identity)\nIf the unit was at 45 SP at Turn Start, the effect changes to the following: when hitting and activating the [Sinking] effect(including 'Unique Sinking') on the target with a base Attack Skill, inflict +3 [Sinking] Count against the targeted enemy (2 times per turn per Identity)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury nakłada 1 [WaveSinking] na 1 losowego wroga\n\nGdy ginie wróg posiadający [WaveSinking], na początku następnej tury nakłada na wroga z najwyższą wartością [WaveSinking] poniżej maksimum tyle [WaveSinking], ile wynosiła wartość [WaveSinking] pokonanego wroga.\n\nPrzy trafieniu wroga Umiejętnością nakładającą Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, jeżeli zadano obrażenia HP, na koniec tury nakłada na cel 4 Moc [Sinking] i 3 Liczniki [Sinking] (1 wywołanie na turę na wroga)\nPrzy wywołaniu Pełnego Rezonansu Przygnębienia lub Żądzy, na początku walki nakłada na wszystkich wrogów (w przypadku Anomalii — 1 losową Partię) 3 Moc [Sinking] i 3 Liczniki [Sinking].\n\nNa koniec ataku Umiejętnością podstawową, jeżeli wróg ma co najmniej 10 Mocy [Sinking], odzyskuje Poczytalność równą (Moc [Sinking] celu/10) (maks. 5) i nakłada na cel [DefenseDown] (do maks. 5; 1 wywołanie na turę na wroga)\n\nNa koniec tury wszyscy sojusznicy zyskują [AttackUp] w liczbie równej liczbie wrogów z Poczytalnością -45 lub bez Poczytalności (maks. 6)\n\nUmiejętności monety Plus nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie zyskują Moc Monet +1\nUmiejętności monety Minus nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nPrzy trafieniu wroga Umiejętnością podstawową ataku nakładającą lub zyskującą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) odzyskuje na koniec tury 5 Poczytalności (2 razy na turę na Tożsamość).\nNa początku tury przy Poczytalności 45 efekt się zmienia: przy trafieniu wroga Umiejętnością podstawową, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) nakłada 3 Liczniki [Sinking] na wroga (2 razy na turę na Tożsamość)

102. [AI · desc] 적에게 [VibrationIgnition]이 있을 경우 다음 효과 적용\n- 기본 스킬 적중 시 [Combustion] 위력 1 부여 (스킬당 최대 3회)\n- 기본 스킬 적중 시 [VibrationIgnition]이 15 이상이면, [Combustion] 횟수 1 증가 (스킬당 최대 2회)\n- [Combustion] 3당, [VibrationExplosion]로 인한 흐트러짐 손상 +1% (최대 15%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].desc
   EN: If the enemy has [VibrationIgnition], apply the following effects:\n- On Base Skill Hit, inflict 1 [Combustion] (3 times per Skill)\n- On Base Skill Hit, if the enemy has 15+ [VibrationIgnition], inflict +1 [Combustion] Count (2 times per Skill)\n- For every 3 [Combustion], +1% to Stagger Threshold raised by [VibrationExplosion] (max 15%)
   PL: Jeżeli wróg ma [VibrationIgnition], stosuje efekty:\n- Przy trafieniu Umiejętnością podstawową nakłada 1 Moc [Combustion] (maks. 3 razy na Umiejętność)\n- Przy trafieniu Umiejętnością podstawową, jeżeli wróg ma [VibrationIgnition] co najmniej 15, zwiększa Liczniki [Combustion] o 1 (maks. 2 razy na Umiejętność)\n- Za każde 3 [Combustion] Przełamanie wywołane przez [VibrationExplosion] podnosi Próg +1% (maks. 15%)

103. [AI · simpleDesc] 진동 폭발 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=92141].simpleDesc
   EN: Tremor Burst increases Stagger threshold further
   PL: — opis skrócony] Wybuch Wstrząsu dodatkowo podnosi Próg Przełamania

104. [AI · desc] 공격 종료 시 [IndexPrescriptTargetToEnemy]이 사망했으면, [IndexPrescriptTargetToEnemy]을 처치한 아군이 다음 턴에 [AzureResultUp] 1 얻고 생존한 무작위 적 1명의 [Sinking] 횟수 3 증가 (턴당 1회)\n- [IndexPrescriptTargetToEnemy]을 처치한 아군이 검지 소속 인격이면, [AzureResultUp] 대신 다음 턴에 [Enhancement] 1 얻음. (턴당 1회)\n\n턴 종료 시 검지 소속이면, 최대 체력의 (보유한 [KarmaOfIndexAlly] 수치)%만큼 피해를 입음.\n(이 효과로 흐트러짐 상태가 되지 않으며, 최대 체력의 20% 미만으로 체력이 감소하지 않음)\n이후 해당 효과로 피해를 입은 인격이 다음 턴에 (보유한 [KarmaOfIndexAlly] 수치/5) 만큼 [ResultEnhancement] 얻음 (최대 2)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].desc
   EN: Attack End: If [IndexPrescriptTargetToEnemy] is killed, the Identity who attacked and killed [IndexPrescriptTargetToEnemy] gains 1 [AzureResultUp] next turn; inflict +3 [Sinking] Count to 1 random surviving enemy (once per turn)\n- If the unit that killed [IndexPrescriptTargetToEnemy] is in The Index faction, gain 1 [Enhancement] instead of [AzureResultUp] next turn (once per turn)\n\nTurn End: The Index faction units take ([KarmaOfIndexAlly] Stack on self)% HP damage.\n(Does not get Staggered due to this effect; this damage does not reduce the allies' HP below 20% HP)\nThen, Identities who took damage due to the above effect gain ([KarmaOfIndexAlly] Stack on self / 5) [ResultEnhancement] next turn (max 2)
   PL: Na koniec ataku, jeżeli [IndexPrescriptTargetToEnemy] ginie, sojusznik, który pokonał [IndexPrescriptTargetToEnemy], zyskuje 1 [AzureResultUp] na następną turę, a Liczniki [Sinking] 1 losowego przeżyłego wroga rosną o 3 (1 raz na turę)\n- Jeżeli sojusznikiem, który pokonał [IndexPrescriptTargetToEnemy], jest Tożsamość Wskaziciela, zamiast [AzureResultUp] zyskuje 1 [Enhancement] na następną turę (1 raz na turę)\n\nNa koniec tury jednostki Wskaziciela otrzymują obrażenia równe (posiadana wartość [KarmaOfIndexAlly])% Maks. HP.\n(Z powodu tego efektu nie ulega Przełamaniu, a HP nie maleje poniżej 20% Maks. HP)\nNastępnie Tożsamość, która otrzymała obrażenia od tego efektu, zyskuje (posiadana wartość [KarmaOfIndexAlly]/5) [ResultEnhancement] na następną turę (maks. 2)

105. [AI · simpleDesc] 검지 소속이면 피해를 입고, 다음 턴에 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=92171].simpleDesc
   EN: The Index Identities take damage and gain Power Up next turn
   PL: — opis skrócony] Tożsamości Wskaziciela otrzymują obrażenia i zyskują Wzrost Mocy na następną turę

106. [AI · simpleDesc] 우울 위력 증가 얻음. 검지 소속이면 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=9217].simpleDesc
   EN: Gain Gloom Power Up. The Index Identities gain Attack Power Up instead
   PL: — opis skrócony] Zyskuje Wzrost Mocy Przygnębienia. Jeżeli Tożsamość jest z Wskaziciela, zamiast tego Wzrost Mocy Ataku

107. [AI · name] 도둑맞은 해결사 잡지
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9220].name
   EN: Stolen Fixer Magazine
   PL: Skradzione Czasopismo Fikserów

108. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n턴 시작 시 흐트러짐 상태가 아닌 무작위 아군 1명 강제 흐트러짐 발생
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nTurn Start: A random ally who is not Staggered enters a forced Stagger state
   PL: Po 6 wygranych walkach ten Dar E.G.O się zmienia\n{0}\n\nNa początku tury 1 losowy sojusznik nieprzełamany doznaje wymuszonego Przełamania

109. [AI · desc] 피해로 인한 흐트러짐 상태가 되었을 때 흐트러짐 상태를 해제. 최대 체력의 50%만큼 보호막을 얻고, 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거\n(강제 흐트러짐 제외, 전투당 2회 발동)\n위 효과 발동 후 다음 턴 시작 시 호흡 위력 20 얻음 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].desc
   EN: When Staggered due to damage, recover from Stagger; then gain Shield equal to 50% of Max HP and remove 1 random removable negative effect on self (excluding forced Staggers, 2 times per Encounter)\n\nGain 20 Poise at the start of the next turn after activating the above effect (once per turn)
   PL: Gdy jednostka ulega Przełamaniu od obrażeń, wychodzi z Przełamania; zyskuje Tarczę równą 50% Maks. HP i usuwa 1 losowy ujemny efekt z odwracalnych nałożonych na siebie\n(poza wymuszonym Przełamaniem; 2 razy na walkę)\nNa początku tury następującej po wywołaniu powyższego efektu zyskuje 20 Mocy Oddechu (1 raz na turę)

110. [AI · simpleDesc] 흐트러짐 상태 해제, 부정적인 효과 제거
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].simpleDesc[abilityID=9232].simpleDesc
   EN: Recover from Stagger; remove negative effect
   PL: — opis skrócony] Wychodzi z Przełamania; usuwa ujemny efekt

111. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n[편성 1번 인격 전용 효과]\n- 합 진행 시 매 합마다 자신이 [LookingFutureMirror] 1 얻음. 대상에게 [Vibration]과 [Combustion] 2 부여 (스킬당 최대 10회)\n- 합 승리 시 메인 타겟에게 [VibrationIgnition]로 [Switch_Vibration]하고, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 스킬 적중 시 대상이 흐트러짐 상태라면, 가하는 피해량 +30%\n- 크리티컬 적중 시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 2회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\n[Effects apply only to #1 Deployed Identity]\n- In a Clash, gain 1 [LookingFutureMirror] with every Clash. Inflict 2 [Vibration] and [Combustion] on target (10 times per Skill)\n- On Clash Win, trigger [Switch_Vibration] into [VibrationIgnition] and trigger [VibrationExplosion] on the main target. Target loses 1 [Vibration] Count\n- On Hit with a Skill, if target is Staggered, deal +30% damage\n- On Crit, trigger [VibrationExplosion]. Target loses 1 [Vibration] Count (2 times per Skill)
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\n[Efekt wyłącznie dla Tożsamości na Przydziale #1]\n- Przy Starciu zyskuje 1 [LookingFutureMirror] w każdym Starciu. Nakłada 2 [Vibration] i [Combustion] na cel (maks. 10 razy na Umiejętność)\n- Przy wygranej Starciu [Switch_Vibration] na [VibrationIgnition] głównego celu i [VibrationExplosion]. Liczniki [Vibration] celu maleją o 1\n- Przy trafieniu Umiejętnością, jeżeli cel jest przełamany, zadaje +30% obrażeń\n- Przy trafieniu Trafieniem Krytycznym [VibrationExplosion]. Liczniki [Vibration] celu maleją o 1 (2 razy na Umiejętność)

112. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n합 진행 시, 대상의 [Sinking]과 자신의 [Breath]의 합 30당, 합 위력 +1 (최대 5)\n\n[SuperCoin]의 피해량 +25%\n[SuperCoin]으로 피해를 받을 때, 피해량 -25%,\n\n[검지 소속 인격 전용 효과]\n- 전장에 처음으로 등장할 때, [BlessingOfIndexPrescriptAlly] 6 얻음\n· [UnlockBuff_Base]을 획득 가능한 인격일 경우, 추가로 [UnlockBuffAlly_2] 얻음\n- [IndexPrescriptTargetToEnemy]을 보유한 적에게 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nIn a Clash, gain Clash Power +1 for every 30 ([Sinking] on target + [Breath] on self) (max 5)\n\nDeal +25% damage with [SuperCoin]s\nTake -25% damage from [SuperCoin]s\n\n[The Index-faction Exclusive Effect]\n- Upon entering the Encounter for the first time, gain 6 [BlessingOfIndexPrescriptAlly]\n· If the unit is an Identity that can gain [UnlockBuff_Base], gain [UnlockBuffAlly_2] as well\n- Deal +50% damage against [IndexPrescriptTargetToEnemy]
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\nPrzy Starciu Moc Starcia +1 za każdą sumę 30 (Moc [Sinking] celu + Moc [Breath] jednostki) (maks. 5)\n\nObrażenia [SuperCoin] +25%\nObrażenia otrzymywane od [SuperCoin] -25%,\n\n[Efekt wyłącznie dla Tożsamości Wskaziciela]\n- Przy pierwszym pojawieniu się na polu zyskuje 6 [BlessingOfIndexPrescriptAlly]\n· Jeżeli Tożsamość może zdobyć [UnlockBuff_Base], dodatkowo zyskuje [UnlockBuffAlly_2]\n- Zadaje +50% obrażeń wrogom z [IndexPrescriptTargetToEnemy]

113. [AI · desc] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3\n참격 스킬 공격 레벨 +2\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).\n\n[Breath] 1당, 참격 스킬의 피해량 +1.5% (최대 30%)\n\n검계 소속 인격을 제외한 편성 순서가 가장 빠른 S사 소속 인격 1인을 검계 소속으로 취급하고, 매 턴 [BongukGiftEnhance] 부여\n\n턴 시작시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n- 전투 시작 시 분노, 오만 스킬을 장착한 검계 소속 아군 인격에게 [BongukGiftEnhance] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].desc
   EN: If an enemy has 1.5 or lower Slash Resist., Slash Resist. +0.3\nSlash Skills gain Offense Level +2\nWhen attacking enemies that are Weak (greater than 1.0 Resist.; Staggered states do not count) to Slash, deal +(5 + (target's Slash Resist. x 10))% damage (max 25%)\n\nSlash Skills deal +1.5% damage for every [Breath] (max 30%)\n\nCount 1 non-Blade Lineage S Corp. Identity with the earliest Deployment order as a Blade Lineage Identity and apply [BongukGiftEnhance] on it every turn\n\nTurn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n- Combat Start: Apply 1 [BongukGiftEnhance] on allied Blade Lineage Identities that have equipped Wrath or Pride Skills
   PL: Jeżeli Odporność wroga na Cięcie wynosi co najwyżej 1,5, Odporność na Cięcie +0,3\nUmiejętności Cięcia zyskują Poziom Ataku +2\nPrzy atakowaniu wrogów słabych na Cięcie (Odporność powyżej 1,0; stany Przełamania się nie liczą), zadaje +(5+Odporność celu na Cięcie x 10)% obrażeń Cięcia (maks. 25%).\n\nUmiejętności Cięcia zadają +1,5% obrażeń za każdy [Breath] (maks. 30%)\n\nTraktuje 1 Tożsamość Korp. S przydzieloną najwcześniej w kolejności (poza Tożsamościami Rodu Ostrza) jako Tożsamość Rodu Ostrza i nakłada co turę [BongukGiftEnhance]\n\nNa początku tury uruchamia się, gdy na polu są co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu)\n- Na początku walki nakłada 1 [BongukGiftEnhance] na sojusznicze Tożsamości Rodu Ostrza wyposażone w Umiejętności Gniewu lub Pychy

114. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (집중 전투에서는 부위로 판정)\n\n정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시, 대상의 ([Sinking] 위력/2) 만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 [Sinking] 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘\n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)\n\n[<noparse>와일드헌트</noparse> 히스클리프 전용 효과]\n턴 시작시 자신에게 [NightPathfinding]이 없으면, [NightPathfinding]을 1 얻음\n- 자신의 [Coffin]이 5/10이면, 대신 [NightPathfinding]을 2/3 얻음\n- 워더링하이츠, 에드가 가문 소속 인격에게 [SoundOfStorm] 1 부여 (전투 중 인격당 3회)\n\n[Coffin]을 획득할 때 2배로 얻음\n- 워더링하이츠, 에드가 가문 소속 인격이 적 처치 시에도 [Coffin] 2 얻음\n\n‘비탄하고, 애탄하며, 파탄하라’의 사용시 효과로 감소하는 정신력 수치 15 증가\n- 해당 스킬 및 기프트의 효과로 정신력이 -40 미만으로 내려가지 않음\n\n‘비탄하고, 애탄하며, 파탄하라’의 마지막 코인 적중시 적의 [Sinking]이 20 이상이면, 해당 코인 최종 피해량의 100%만큼 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and +4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (in Focused Encounters, the Part)\n\nOn Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking] (including [Sinking] Count and Unique [Sinking]), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)\n\n[<noparse>Wild Hunt</noparse> Heathcliff exclusive effect]\nTurn Start: If this unit does not have [NightPathfinding], gain 1 [NightPathfinding]\n- At 5/10 [Coffin], gain 2/3 [NightPathfinding]\n- Apply 1 [SoundOfStorm] on "Wuthering Heights" and "Edgar Family" Identities (3 times per Identity per Encounter)\n\nDouble the amount of [Coffin] gained\n- Gain 2 [Coffin] when "Wuthering Heights" or "Edgar Family" Identities defeat an enemy\n\n"Lament, Mourn, and Despair" Skill effects:\n- Lose 15 more SP from the "On Use" effect\n  · The effects of the Skill or this E.G.O Gift cannot reduce this unit's SP below -40\n- On final Coin Hit, if the enemy has 20+ [Sinking] deal Gloom damage equal to 100% of this Coin's final damage
   PL: Na koniec tury, gdy jednostka ulega Przełamaniu, wychodzi z Przełamania, a na początku następnej tury nakłada na wszystkich wrogów 4 Moc [Sinking] i 4 Liczniki [Sinking] (1 wywołanie na walkę; w walkach Skupionych — na Partie)\n- Za każde 2 Tożsamości Wichrowych Wzgórz i Rodu Edgarów w składzie wywołania na walkę rosną o 1 (maks. 4 wywołania na walkę, wliczając jednostki zapasowe)\n\nPrzy zabiciu wroga Liczniki [Sinking] 1 wroga o najniższych Licznikach [Sinking] rosną o 2 (w walkach Skupionych — na Partie)\n\nPrzy trafieniu atakiem wroga posiadającego Poczytalność, jeżeli Poczytalność celu wynosi -45, zadaje obrażenia Przygnębienia równe Mocy [Sinking] celu\n\nW walkach Skupionych przy trafieniu atakiem wroga o sumie Mocy [Sinking] i Liczników [Sinking] co najmniej 10, zadaje obrażenia Przygnębienia równe (Moc [Sinking] celu/2) (1 wywołanie na Umiejętność)\n\nJeżeli Umiejętność, która trafiła wroga atakiem, nakłada [Sinking] (wliczając Liczniki i Szczególne [Sinking]), zadaje zamiast tego obrażenia Przygnębienia równe (Moc [Sinking] celu)\n(stosowane tylko dla Umiejętności nakładającej [Sinking], która pierwsza trafiła atakiem w tej turze)\n\n[Efekt wyłącznie dla Dzikiego Gonu Heathcliff]\nNa początku tury, jeżeli nie ma [NightPathfinding], zyskuje 1 [NightPathfinding]\n- Jeżeli [Coffin] jednostki wynosi 5/10, zamiast tego zyskuje 2/3 [NightPathfinding]\n- Nakłada 1 [SoundOfStorm] na Tożsamości Wichrowych Wzgórz i Rodu Edgarów (3 razy na walkę na Tożsamość)\n\nZa każde zyskanie [Coffin] zyskuje 2 razy więcej\n- Tożsamości Wichrowych Wzgórz i Rodu Edgarów zyskują również 2 [Coffin] przy zabiciu wroga\n\nWartość Poczytalności zmniejszana efektem użycia „Zalujcie, Opłakujcie, Rozpaczajcie” rośnie o 15\n- Dzięki temu Umiejętność i Dar nie pozwalają Poczytalności spaść poniżej -40\n\nPrzy trafieniu ostatnią monetą „Zalujcie, Opłakujcie, Rozpaczajcie”, jeżeli [Sinking] wroga wynosi co najmniej 20, zadaje obrażenia Przygnębienia równe 100% końcowych obrażeń tej monety

115. [AI · simpleDesc] ‘비탄하고, 애탄하며, 파탄하라’ 마지막 코인 적중시 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93015].simpleDesc
   EN: "Lament, Mourn, and Despair" deals Gloom damage on final Coin Hit
   PL: — opis skrócony] „Zalujcie, Opłakujcie, Rozpaczajcie” zadaje obrażenia Przygnębienia przy trafieniu ostatnią monetą

116. [AI · simpleDesc] 대상의 [Sinking]에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=94361].simpleDesc ; dataList[id=9301].simpleDesc[abilityID=9436].simpleDesc
   EN: Deal Gloom damage based on [Sinking] on target
   PL: — opis skrócony] Zadaje obrażenia Przygnębienia proporcjonalnie do [Sinking] celu

117. [AI · desc] 이스마엘의 레벨이 40레벨로 상승\n이스마엘 인격의 동기화 단계, 에고의 환상해석 단계가 4단계로 상승\n이스마엘은 매 전투마다 [AaCePaBa]을 얻음.
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2017].desc
   EN: Ishmael's level rises to 40.\nIshmael's Uptie and Threadspin Tiers rise to Tier 4.\nIshmael gains [AaCePaBa] at the start of every encounter.
   PL: Poziom Ishmael rośnie do 40\nEtap Synchronizacji Tożsamości Ishmael i etap Interpretacji Anomalii jej E.G.O rosną do 4. etapu\nIshmael zyskuje [AaCePaBa] w każdej walce.

118. [AI · desc] 우울 속성 스킬로 합 승리 시 정신력이 가장 낮은 아군 1명의 정신력 5 회복
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2018].desc
   EN: When winning a clash using a Gloom affinity Skill, 1 ally with the lowest SP heals 5 SP
   PL: Przy wygranej Starciu Umiejętnością Przygnębienia, 1 sojusznik o najniższej Poczytalności odzyskuje 5 Poczytalności

119. [AI · desc] 질투, 분노, 우울 속성 스킬의 피해량 +10%\n해당 속성 스킬의 공명 수가 6 이상이면 해당 속성의 스킬의 피해량 10% 추가 증가
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2020].desc
   EN: Deal +10% damage with Envy, Wrath, and Gloom affinity Skills\nDeal additional +10% corresponding affinity damage when activating 6+ Reson. with one of these affinities
   PL: Umiejętności Grzechów Zazdrości, Gniewu i Przygnębienia zadają +10% obrażeń\nPrzy Rezonansie 6 lub wyższym jednego z tych Grzechów Umiejętności tego Grzechu zadają dodatkowo +10% obrażeń

120. [AI · desc] 정신력이 0 미만일 때 질투, 분노, 우울 속성의 최종 위력 +1
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2023].desc
   EN: When at less than 0 SP, Final Power +1 to Envy, Wrath, and Gloom affinities
   PL: Przy Poczytalności poniżej 0 Umiejętności Grzechów Zazdrości, Gniewu i Przygnębienia zyskują Moc Końcową +1

121. [AI · desc] 에고 기프트 획득 시 던전 내에서 아래의 효과 적용\n• 돈키호테의 레벨이 50레벨로 상승\n• 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승\n(레벨, 동기화, 환상해석 단계가 더 높은 경우 유지함.)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].desc
   EN: Upon obtaining this E.G.O Gift, gain the following effects:\n• Don Quixote's level rises to 50\n• Don Quixote's Uptie and Threadspin Tiers rise to Tier 4\n(If the Level, Uptie Tier, or Threadspin Tier are higher than the above values, then maintain those values.)
   PL: Przy zdobyciu tego Daru E.G.O stosuje w lochu następujące efekty\n• Poziom Don Quixote rośnie do 50\n• Etap Synchronizacji Tożsamości Don Quixote i etap Interpretacji Anomalii E.G.O rosną do 4. etapu\n(jeżeli Poziom, Synchronizacja lub Interpretacja Anomalii mają wyższe wartości, są zachowywane.)

122. [AI · simpleDesc] 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=204701].simpleDesc
   EN: Don Quixote's Uptie and Threadspin Tiers rise to Tier 4
   PL: — opis skrócony] Etap Synchronizacji Tożsamości Don Quixote i etap Interpretacji Anomalii E.G.O rosną do 4. etapu

123. [AI · simpleDesc] 돈키호테의 레벨이 50레벨로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=2047].simpleDesc
   EN: Don Quixote's level rises to 50
   PL: — opis skrócony] Poziom Don Quixote rośnie do 50

124. [AI · desc] 돈키호테의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 남은 아군이 정신력을 15 회복하고, 턴 종료 시 다음 턴에 [Enhancement] 1을 얻음 (최대 [Enhancement] 획득량 : 3)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].desc
   EN: All of Don Quixote's Skills gain Final Power +2\nWhen an ally dies, the remaining allies heal 15 SP, and at Turn End, gain 1 [Enhancement] next turn (max [Enhancement]: 3)
   PL: Wszystkie Umiejętności Don Quixote zyskują Moc Końcową +2\nGdy ginie sojusznik, sojusznicy odzyskują 15 Poczytalności, a na koniec tury zyskują 1 [Enhancement] na następną turę (maks. zdobytych [Enhancement]: 3)

125. [AI · simpleDesc] 돈키호테의 모든 스킬의 최종 위력 +2
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].simpleDesc[abilityID=2057].simpleDesc
   EN: Don Quixote's Skill Final Power +2
   PL: — opis skrócony] Wszystkie Umiejętności Don Quixote zyskują Moc Końcową +2

126. [AI · desc] 해당 의식을 진행한 인격의 우울 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1039].desc
   EN: For the Identity that undertook the rite: Boost the Power of Gloom skills by 2.
   PL: Moc Umiejętności Grzechu Przygnębienia Tożsamości, która wykonała rytuał, +2

127. [AI · simpleDesc] 우울 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1039].simpleDesc[abilityID=1039].simpleDesc
   EN: Gloom Skill Power +2
   PL: — opis skrócony] Moc Umiejętności Grzechu Przygnębienia +2

128. [AI · desc] 정신력이 0 미만일 때 우울, 나태 속성 스킬의 최종 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2006].desc
   EN: When below 0 SP, Gloom and Sloth skills have +1 Final Power
   PL: Gdy SP poniżej 0, Umiejętności Przygnębienia i Lenistwa mają +1 do Mocy Końcowej

129. [AI · simpleDesc] 정신력이 0 미만일 때 우울, 나태 속성 스킬의 최종 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2006].simpleDesc[abilityID=2006].simpleDesc
   EN: Gloom and Sloth skill Final Power +1 when SP is below 0
   PL: Umiejętności Przygnębienia i Lenistwa: +1 do Mocy Końcowej, gdy SP poniżej 0

130. [AI · desc] 오만, 질투 속성 스킬로 합 진행 시 합 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2010].desc
   EN: In a clash, Pride and Envy skills have +1 Clash Power
   PL: Umiejętności Pychy i Zazdrości mają +1 do Mocy Starcia w Starciu

131. [AI · simpleDesc] 오만, 질투 속성 스킬로 합 진행 시 합 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2010].simpleDesc[abilityID=2010].simpleDesc
   EN: Pride and Envy skill Clash Power +1 in a clash
   PL: Umiejętności Pychy i Zazdrości: +1 do Mocy Starcia w Starciu

132. [AI · desc] 우울 속성으로 받는 피해 -10%\n\n<i>"비스듬히 바라보다 스며들면 그만일 것이라는게, 안일함이었다는 생각을… 이제야 하게 되오."</i>
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2013].desc
   EN: Take -10% Gloom-affinity damage\n\n<i>"Alas, I was careless in my assumption that I could simply observe slantwise as it comes to pass until it has seeped... Realization comes too late."</i>
   PL: Otrzymuje -10% obrażeń od Przygnębienia\n\n<i>„Ależ byłem lekkomyślny, mniemając, że wystarczy patrzeć z ukosa, jak świat mnie przenika, aż wsiąknie… Zrozumienie przychodzi zbyt późno.”</i>

133. [AI · simpleDesc] 우울 속성으로 받는 피해 -10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2013].simpleDesc[abilityID=2013].simpleDesc
   EN: Gloom damage taken -10%
   PL: Otrzymuje -10% obrażeń od Przygnębienia

134. [AI · desc] 이상의 레벨이 35레벨로 상승.\n이상의 인격 동기화 단계, E.G.O 환상해석 단계가 3단계로 상승\n\n<i>"우리는 야심가도, 탐욕가도 아니며 그저 기술을 사랑했던 아해에 불과했지."</i>
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2016].desc
   EN: Yi Sang's level rises to 35.\nYi Sang's Uptie and Threadspin Tiers rise to Tier 3.\n\n<i>"We were neither highfliers nor greedy vultures; we were merely children who loved technology."</i>
   PL: Poziom Yi Sanga rośnie do 35.\nPoziomy Synchronizacji Yi Sanga i Interpretacji Anomalii jego E.G.O rosną do poziomu 3\n\n<i>„Nie byliśmy ani ambitnymi lotrikami, ani chciwymi sępami — byliśmy tylko dziećmi, które pokochały technologię.”</i>

135. [AI · simpleDesc] 이상의 인격 동기화 단계, E.G.O 환상해석 단계가 3단계로 상승
   źródło: EGOgift_StoryDungeon.json :: dataList[id=2016].simpleDesc[abilityID=201601].simpleDesc
   EN: Yi Sang's Uptie and Threadspin Tiers rise to Tier 3
   PL: Poziomy Synchronizacji Yi Sanga i Interpretacji Anomalii jego E.G.O rosną do poziomu 3

136. [AI · desc] 정신력이 15 이하거나 [Sinking] 위력을 35 이상 보유한 적에게 타격 스킬로 가하는 피해량 +20% (침잠 위력은 부위로 판정)\n- 해당 타격 스킬이 [Laceration] 위력, 횟수, 특수 출혈을 부여하는 스킬 또는 우울 속성 스킬이고 적중했으면, 다음 턴에 [Enhancement] 1 얻음 (턴마다 캐릭터 당 1회)
   źródło: EGOgift_TwiningThreads.json :: dataList[id=9261].desc
   EN: Deal +20% damage with Blunt Skills against enemies that either have 35+ [Sinking] Potency or are at 15 or lower SP ([Sinking] Potency is calculated per-Part)\n- If the said Blunt Skill is either a Gloom Skill or a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and hit the target, gain 1 [Enhancement] next turn (once per turn per Identity)
   PL: Umiejętności obuchowe zadają +20% obrażeń wrogom z SP ≤ 15 lub z co najmniej 35 Siły [Sinking] (Siła Zatonięcia liczona per Część)\n- Jeżeli dana Umiejętność obuchowa nakłada Moc, Licznik [Laceration] lub Szczególne Krwawienie albo jest Umiejętnością Przygnębienia, i trafi, następnej tury zyskuje 1 [Enhancement] (1 raz na turę na Tożsamość)

137. [AI · desc] 홍루의 레벨이 55레벨로 상승\n홍루 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승.\n\n<i><color=#a16a3b>' 공멸일을 기억하라.\n공씨 가문은 그 죄가 한없이 무거워 멸문하였다.\n홍원의 계율을 지키지 않은 업, 가련하지도 않고 우스울 뿐이니.\n이렇듯 응보는 반드시 도래한다.'</color></i>
   źródło: EGOgift_a1c8p2.json :: dataList[id=2078].desc
   EN: Hong Lu's level rises to 55\nHong Lu's Uptie and Threadspin Tiers rise to Tier 4\n\n<i><color=#a16a3b>'Remember the day ruin came to the Kong family,\nwho have brought this destruction upon themselves through their grave transgressions.\nTo violate the laws of Hongyuan is no tragedy—as such, it warrants no pity, only humiliation and scorn.\nThis site of history stands as a monument to the inevitability of karma.'</color></i>
   PL: Poziom Hong Lu rośnie do 55\nPoziomy Synchronizacji Hong Lu i Interpretacji Anomalii jego E.G.O rosną do poziomu 4\n\n<i><color=#a16a3b>„Pamiętajcie dzień zagłady Rodu Kong,\nktóry za winy bezmiernie ciężkie poniósł zagładę domu.\nCzyn złamania praw Hongyuan nie budzi litości — jedynie śmiech.\nTak wiec odwet niechybnie nadejdzie.”</color></i>

138. [AI · desc] 타격 유형 기본 스킬의 코인 위력 +1, 중지 소속 인격은 효과가 강화되어 코인 위력 +2\n아군 피격 시 다음 턴에 모든 아군이 [AttackUp] 2 얻음 (턴 당 최대 3회)\n\n아래 효과는 전투 내 중지 소속 인격이 3인 이상일 때 추가로 발동.\n전투 시작 시 질투 공명 수 만큼 [Enhancement] 1 얻음, [Protection] 1 얻음 (최대 3)\n중지 소속 인격이 질투 속성 기본 스킬을 사용할 때 [SuperCoin]으로 변경되며, 받는 피해량이 50% 감소,\n이번 턴과 다음 턴에 [HitDamageUp] 2 얻음
   źródło: EGOgift_cultivation.json :: dataList[id=9829].desc
   EN: Blunt Attack Type Base Skills: Coin Power +1; "The Middle" Identities gain Coin Power +2 instead\nWhen an ally is hit, all allies gain 2 [AttackUp] next turn (3 times per turn)\n\nThe following effects activate when there are 3 or more "The Middle" Identities in the Encounter.\nCombat Start: Gain 1 [Enhancement] and 1 [Protection] for every Envy Reson. (max 3)\nWhen "The Middle" Identity uses an Envy Base Skill, convert its Coins to [SuperCoin]s, they take -50% damage, and gain 2 [HitDamageUp] this turn and next turn
   PL: Podstawowe Umiejętności Obuchu: +1 do Mocy Monety; Tożsamości frakcji Środkowego zyskują zamiast tego +2 do Mocy Monety\nGdy sojusznik zostanie trafiony, wszyscy sojusznicy następną turę zyskują 2 [AttackUp] (maks. 3 razy na turę)\n\nPoniższe efekty działają dodatkowo, gdy w walce są co najmniej 3 Tożsamości frakcji Środkowego.\nPoczątek Walki: za każdą wartość Rezonansu Zazdrości zyskuje 1 [Enhancement] i 1 [Protection] (maks. 3)\nGdy Tożsamość frakcji Środkowego użyje Podstawowej Umiejętności Zazdrości, jej Monety zamieniają się w [SuperCoin], otrzymuje o 50% mniej obrażeń, a w tej i następnej turze zyskuje 2 [HitDamageUp]

139. [AI · desc] E.G.O 스킬을 포함한 공격 스킬로 단일 대상(환상체일 경우, 부위) 공격 적중 시 피해량 +10%.\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬이면 효과가 강화되어, 대신 피해량 +25%.\n\n[파도의 만가 이스마엘 E.G.O 전용 효과]\n이 E.G.O 스킬로 공격하는 대상이 1명일 경우, 마지막 코인의 위력 +4, 피해량 +20%.
   źródło: EGOgift_pilgrimage.json :: dataList[id=9836].desc
   EN: When using an Attack Skill(including E.G.O Skills) against a single target(for Abnormalities, a single Part), deal +10% damage\nIf the Skill inflicts [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', deal +25% damage instead.\n\n[Tidal Elegy Ishmael E.G.O Exclusive Effect]\nIf this E.G.O Skill targets only a single enemy, the final Coin gains +4 Coin Power and deals +20% damage.
   PL: Przy trafieniu atakiem Umiejętnością ataku (łącznie z Umiejętnościami E.G.O) w pojedynczy cel (lub Partię Anomalii) zadaje +10% obrażeń.\nJeżeli Umiejętność nakłada Siłę, Licznik [Sinking] lub Szczególne Zatonięcie, efekt jest wzmocniony: zamiast tego +25% obrażeń.\n\n[Efekt wyłącznie dla E.G.O Ishmael — Elegia Przypływu]\nJeżeli ta Umiejętność E.G.O celuje w 1 wroga, jej ostatnia Moneta zyskuje +4 Moc Monety i zadaje +20% obrażeń.

140. [AI · simpleDesc] 파도의 만가 이스마엘 E.G.O 효과 강화
   źródło: EGOgift_pilgrimage.json :: dataList[id=9836].simpleDesc[abilityID=98362].simpleDesc
   EN: Empower Tidal Elegy Ishmael E.G.O
   PL: Wzmacnia E.G.O Ishmael — Elegia Przypływu

141. [AI · desc] [편성 순서 <style="upgradeHighlight">2번</style>, 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 [Enhancement] 2, [Vulnerable] 1 얻음\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 1 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +<style="upgradeHighlight">12.5</style>%
   źródło: EGOgift_tktRe.json :: dataList[id=19813].desc
   EN: [Effects apply only to <style="upgradeHighlight">#2 and</style> #3 Deployed Identities]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, gain 2 [Enhancement] and 1 [Vulnerable] at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain 1 additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +<style="upgradeHighlight">12.5</style>% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach <style="upgradeHighlight">#2</style>, #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego Daru E.G.O od następnej tury do końca walki na początku tury zyskuje 2 [Enhancement] i 1 [Vulnerable]\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje 1 dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +<style="upgradeHighlight">12,5</style>% obrażeń

142. [AI · desc] [편성 순서 <style="upgradeHighlight">1번</style>, 2번, 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 <style="upgradeHighlight">[Enhancement] 2 얻음</style>\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 <style="upgradeHighlight">2</style> 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +<style="upgradeHighlight">15</style>%
   źródło: EGOgift_tktRe.json :: dataList[id=29813].desc
   EN: [Effects apply only to <style="upgradeHighlight">#1,</style> #2, and #3 Deployed Identities]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, <style="upgradeHighlight">gain 2 [Enhancement]</style> at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain <style="upgradeHighlight">2</style> additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +<style="upgradeHighlight">15</style>% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach <style="upgradeHighlight">#1</style>, #2, #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego Daru E.G.O od następnej tury do końca walki na początku tury <style="upgradeHighlight">zyskuje 2 [Enhancement]</style>\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje <style="upgradeHighlight">2</style> dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +<style="upgradeHighlight">15</style>% obrażeń

143. [AI · desc] [편성 순서 3번 인격 전용 효과]\n\n체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투마다 인격당 1회 발동, 소수점 올림)\nE.G.O 기프트의 효과 발동 시 다음 턴부터 스테이지동안 턴 시작 시 [Enhancement] 2, [Vulnerable] 1 얻음\nT사 직원이면, [TimeRentalTwoPersonality]를 얻을 때 1 추가로 얻음\nT사 직원이면, 대상에게 [TimeSuspend]가 있으면, 공격 스킬로 가하는 피해량 +10%
   źródło: EGOgift_tktRe.json :: dataList[id=9813].desc
   EN: [Effects apply only to #3 Deployed Identity]\n\nWhen this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (once per Encounter, rounded up)\nWhen the E.G.O Gift activates, starting next turn, gain 2 [Enhancement] and 1 [Vulnerable] at every Turn Start for this Encounter.\nIf the affected unit is a T Corp. employee, gain 1 additional [TimeRentalTwoPersonality] when gaining a Stack of it.\nIf the affected unit is a T Corp. employee, if the target has [TimeSuspend], deal +10% damage with Attack Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nGdy HP spadłoby do 0, nie spada poniżej 1 i natychmiast leczy 80% Maks. HP. Dochodzi do siebie z Przełamania (wywołuje 1 raz na walkę na Tożsamość, zaokrąglenie w górę)\nPo wywołaniu efektu tego Daru E.G.O od następnej tury do końca walki na początku tury zyskuje 2 [Enhancement] i 1 [Vulnerable]\nJeżeli dotknięta jednostka jest pracownikiem T Corp., przy zdobywaniu [TimeRentalTwoPersonality] zyskuje 1 dodatkowo\nJeżeli dotknięta jednostka jest pracownikiem T Corp. i cel posiada [TimeSuspend], Umiejętności ataku zadają +10% obrażeń

144. [AI · desc] 해결사 인격을 2인 이상 편성했을 시, 아군 해결사 중 편성 순서가 가장 느린 1명에게 다음 효과 발동 (대기 인원 미포함)\n- 스테이지 첫 등장 시 [Emulation] 얻음\n\n전장의 아군 해결사 인격 2명당, 턴 시작 시 아군 해결사의 정신력 2 회복\n\n해결사이면서 같은 소속인 인격이 3인 이상이면 다음 효과 적용\n- [Emulation]를 보유한 아군의 기본 공격 스킬의 피해량 +(전장의 해결사 아군 수 x 3)% (최대 15%)\n\n해결사이면서 소속이 서로 다른 인격이 3인 이상이면 다음 효과 적용\n- [Emulation]를 보유한 아군이 기본 공격 스킬 사용 시 [Enhancement] 1 얻음 (턴당 2회)\n- [Emulation]를 보유한 아군이 기본 공격 스킬 적중 시 [Vulnerable] 1 부여 (턴당 2회. 집중 전투면, 부위로 판정)
   źródło: EGOgift_walpu10.json :: dataList[id=9292].desc
   EN: If there are 2 or more "Fixer" Identities in the Team Loadout, activate the following effect for 1 "Fixer" ally with the lattermost Deployment Order (excluding Backup units):\n- Upon entering the Encounter for the first time, gain [Emulation]\n\nTurn Start: Allied "Fixer" Identities heal 2 SP for every 2 allied "Fixer" Identities on the field\n\nIf there are 3 or more "Fixer" Identities of the same faction on the field, activate the following effect:\n- Base Attack Skills of allies that have [Emulation] deal +(# of "Fixer" allies on the field x 3)% damage (max 15%)\n\nIf there are 3 or more "Fixer" Identities of different factions on the field, activate the following effect:\n- On Base Attack Skill Use by an ally that has [Emulation], the said ally gains 1 [Enhancement] (2 times per turn)\n- On Hit using a Base Attack Skill by an ally that has [Emulation], inflict 1 [Vulnerable] (2 times per turn; in Focused Encounters, the Part)
   PL: Jeżeli w składzie są co najmniej 2 Tożsamości „Fikserów”, wywołuje następujący efekt dla 1 sojusznika Fiksera z najpóźniejszym Przydziałem (nie licząc Rezerwy):\n- Przy pierwszym pojawieniu się w walce zyskuje [Emulation]\n\nNa początku tury: sojusznicy Fikserzy odzyskują 2 SP za każdych 2 Tożsamości Fikserów na polu\n\nJeżeli na polu są co najmniej 3 Tożsamości Fikserów tej samej frakcji, działa następujący efekt:\n- Podstawowe Umiejętności ataku sojuszników z [Emulation] zadają +(liczba sojuszników Fikserów na polu x 3)% obrażeń (maks. 15%)\n\nJeżeli na polu są co najmniej 3 Tożsamości Fikserów różnych frakcji, działa następujący efekt:\n- Gdy sojusznik z [Emulation] użyje Podstawowej Umiejętności ataku, zyskuje 1 [Enhancement] (2 razy na turę)\n- Gdy sojusznik z [Emulation] trafi Podstawową Umiejętnością ataku, nakłada 1 [Vulnerable] (2 razy na turę; w starciach skupionych liczone per Część)

145. [AI · desc] [편성 순서 1번 전용 효과]\n모든 흐트러짐 구간 제거. 스테이지 시작 시 [BeyondDespair] 부여.
   źródło: EGOgift_walpu10.json :: dataList[id=9295].desc
   EN: [Effects apply only to #1 Deployed Identity]\nRemove all Stagger thresholds\nEncounter Start: Apply [BeyondDespair]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\nUsuwa wszystkie Progi Przełamania. Początek walki: nakłada [BeyondDespair].

146. [AI · desc] [Sinking] 위력 또는 횟수, 특수 [Sinking]을 부여하는 관통 속성 기본 스킬의 최종 위력 +1\n\n아군의 스킬 적중 시, 대상의 정신력이 -20 이하면, 대상의 [Sinking] 위력만큼 우울 피해 (스킬당 1회)\n- 관통 스킬이었으면, 대상의 ([Sinking] 횟수 / 2)만큼 추가 고정 피해 (스킬당 1회)\n\n[로보토미 E.G.O::<noparse>눈물로 벼려낸 검</noparse> 로쟈 전용 효과]\n공격 가중치가 1인 [BlackTearsAlly]을 소모하는 기본 스킬로 적에게 마지막 코인 적중 시 최종 피해량의 (소모한 [BlackTearsAlly])%만큼 모든 적에게 오만 피해\n\n[<noparse>눈물로 벼려낸 검</noparse> 홍루 E.G.O 스킬 전용 효과]\nE.G.O 스킬 최종 위력 +1
   źródło: EGOgift_walpu10.json :: dataList[id=9296].desc
   EN: Pierce Base Skills that inflict [Sinking] Potency, Count, or Unique [Sinking] gain Final Power +1\n\nOn Hit by an ally using a Skill, if target has -20 or lower SP, deal Gloom damage equal to [Sinking] Potency to target (once per Skill)\n- If the said Skill was a Pierce Skill, deal additional fixed damage equal to ([Sinking] Count on target / 2) (once per Skill)\n\n[Lobotomy E.G.O::<noparse>The Sword Sharpened with Tears</noparse> Rodion Exclusive Effect]\nOn Hit against an enemy using the final Coin of a Base Skill that consumes [BlackTearsAlly] and has 1 Atk Weight, deal Pride damage to all enemies equal to ([BlackTearsAlly] Potency consumed)% of final damage\n\n[<noparse>The Sword Sharpened with Tears</noparse> Hong Lu E.G.O Skill Exclusive Effect]\nE.G.O Skill Final Power +1
   PL: Podstawowe Umiejętności Kłucia nakładające Siłę, Licznik lub Szczególne [Sinking] zyskują +1 do Mocy Końcowej\n\nGdy sojusznik trafi Umiejętnością, a cel ma SP ≤ -20, zadaje celowi obrażenia Przygnębienia równe Sile [Sinking] celu (1 raz na Umiejętność)\n- Jeżeli to była Umiejętność Kłucia, zadaje dodatkowe stałe obrażenia równe (Licznik [Sinking] celu / 2) (1 raz na Umiejętność)\n\n[Lobotomy E.G.O::<noparse>The Sword Sharpened with Tears</noparse> — Efekt wyłącznie dla Rodion]\nGdy ostatnia Moneta Podstawowej Umiejętności zużywającej [BlackTearsAlly] i mającej Wagę Ataku 1 trafi wroga, zadaje wszystkim wrogom obrażenia Pychy równe (zużyte [BlackTearsAlly])% obrażeń końcowych\n\n[<noparse>The Sword Sharpened with Tears</noparse> — Efekt wyłącznie dla Umiejętności E.G.O Hong Lu]\nUmiejętność E.G.O zyskuje +1 do Mocy Końcowej

147. [AI · simpleDesc] 스킬 최종 위력이 증가, 우울 피해, 대상의 정신력이 낮으면 고정 피해
   źródło: EGOgift_walpu10.json :: dataList[id=9296].simpleDesc[abilityID=9296].simpleDesc
   EN: Skills gain Final Power, deal Gloom damage; if target has low SP, deal fixed damage
   PL: Umiejętności zyskują Moc Końcową, zadają obrażenia Przygnębienia; przy niskim SP celu dodatkowe stałe obrażenia

148. [AI · desc] 적의 [Sinking] 횟수 감소 또는 소모 시 (대상의 [Sinking] 위력)% 확률로 감소 또는 소모 직전 [Sinking] 횟수 1 증가 (턴 당 3회 발동, 최대 100%)\n- (최대 공명 수 x 2)%만큼 기본 확률 증가 (최대 12%)\n- 해당 최대 공명이 우울 또는 질투 공명이면 부여하는 [Sinking] 횟수 +1
   źródło: EGOgift_walpu4.json :: dataList[id=9747].desc
   EN: When the enemy is about to lose or consume [Sinking] Count: ([Sinking] Potency on the target)% chance to inflict +1 [Sinking] Count immediately before the target is about to lose or consume [Sinking] Count (3 times per turn; max 100%)\n- Raise base chance by (highest Reson. x2)% (max 12%)\n- If the said highest Reson. was a Gloom or an Envy Reson.: Inflict +1 more [Sinking] Count
   PL: Gdy wróg ma stracić lub zużyć Liczniki [Sinking]: z szansą (Siła [Sinking] celu)% nakłada +1 Licznika [Sinking] tuż przed utratą lub zużyciem (wywołuje 3 razy na turę, maks. 100%)\n- Podnosi bazową szansę o (najwyższy Rezonans x 2)% (maks. 12%)\n- Jeżeli ten najwyższy Rezonans to Rezonans Przygnębienia lub Zazdrości, nakłada +1 Licznika [Sinking]

149. [AI · desc] 아군의 스킬 적중 시, 대상의 정신력이 -20 이하면, 대상의 [Sinking] 위력만큼 우울 피해 (스킬 당 1회)\n\n- 관통 스킬이었으면, 대상의 ([Sinking] 횟수 / 2)만큼 추가 고정 피해
   źródło: EGOgift_walpu6.json :: dataList[id=9807].desc
   EN: When an ally hits with a Skill, if target has -20 or less SP, deal Gloom damage equal to [Sinking] on target (once per Skill)\n\n- If it was a Pierce Skill, deal ([Sinking] Count on target / 2) bonus fixed damage
   PL: Gdy sojusznik trafi Umiejętnością, a cel ma SP ≤ -20, zadaje celowi obrażenia Przygnębienia równe Sile [Sinking] celu (1 raz na Umiejętność)\n\n- Jeżeli to była Umiejętność Kłucia, zadaje dodatkowe stałe obrażenia równe (Licznik [Sinking] celu / 2)

150. [AI · name] 눈물로 벼려낸 검
   źródło: EGOgift_walpu6.json :: dataList[id=9807].name
   EN: Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami
