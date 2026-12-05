# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 20

1. [AI · name] 가시 올가미
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].name
   EN: Barbed Lasso
   PL: Kolczasta Pętla

2. [AI · name] 부여잡는 올가미
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837607].levelList[level=1].name
   EN: Snaring Lasso
   PL: Pętla Chwytająca

3. [AI · desc] [CantChangeTarget]\n가시 올가미를 가진 대상 우선 공격
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837701].levelList[level=1].desc
   EN: [CantChangeTarget]\nPrioritizes targets with Barbed Lasso
   PL: [CantChangeTarget]\npriorytet: cele z Kolczastą Pętlą

4. [AI · flavor] ‘거미집을 탈출한다.’\n\n‘아라야가 사루처럼 되기 전에.’
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40001502].levelList[level=1].flavor
   EN: 'We will escape the House of Spiders...'\n\n'Before Araya meets the same fate as Saru.'
   PL: ‘Wydostaniemy się z Domu Pająków...’\n\n‘Zanim Araya spotka los Saru.’

5. [AI · abName] 지난 날의 침낭
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020811].levelList[level=1].abName ; dataList[id=2020811].levelList[level=3].abName ; dataList[id=2020811].levelList[level=4].abName ; dataList[id=2020821].levelList[level=1].abName ; dataList[id=2020821].levelList[level=3].abName ; dataList[id=2020821].levelList[level=4].abName
   EN: Sleeping Bag of a Bygone Day
   PL: Śpiwór Minionych Dni

6. [AI · abName] 지난 날의 침낭
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=1].abName ; dataList[id=2040811].levelList[level=3].abName ; dataList[id=2040811].levelList[level=4].abName ; dataList[id=2040821].levelList[level=1].abName ; dataList[id=2040821].levelList[level=3].abName ; dataList[id=2040821].levelList[level=4].abName
   EN: Sleeping Bag of a Bygone Day
   PL: Śpiwór Minionych Dni

7. [AI · desc] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=1].desc
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain 1 [AttackUp] next turn
   PL: [CantDuel]\nprzy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę\nprzy 1+ [MlynarWaiting] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"\nta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndSkill] odzyskuje 25 SP\n[EndSkill] następnej tury zyskuje 1 [AttackUp]

8. [AI · desc] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] <style="highlight">2</style> 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=3].desc
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain <style="highlight">2</style> [AttackUp] next turn
   PL: [CantDuel]\nprzy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę\nprzy 1+ [MlynarWaiting] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"\nta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndSkill] odzyskuje 25 SP\n[EndSkill] następnej tury zyskuje <style="highlight">2</style> [AttackUp]

9. [AI · desc] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] 2, <style="highlight">[AttackDmgUp] 1</style> 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=4].desc
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain 2 [AttackUp] <style="highlight">and 1 [AttackDmgUp]</style> next turn
   PL: [CantDuel]\nprzy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę\nprzy 1+ [MlynarWaiting] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"\nta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndSkill] odzyskuje 25 SP\n[EndSkill] następnej tury zyskuje 2 [AttackUp] <style="highlight">i 1 [AttackDmgUp]</style>

10. [AI · name] 남은자에게 엄숙한 애도를
   źródło: Skills_personality-01.json :: dataList[id=1011002].levelList[level=1].name ; dataList[id=1011002].levelList[level=2].name ; dataList[id=1011002].levelList[level=4].name
   EN: Solemn Lament for the Living
   PL: Uroczysta Żałoba dla Żywych

11. [AI · name] E.G.O 홍염살 전개
   źródło: Skills_personality-02.json :: dataList[id=1021102].levelList[level=1].name ; dataList[id=1021102].levelList[level=2].name ; dataList[id=1021102].levelList[level=4].name
   EN: E.G.O - A.B.S Activation
   PL: E.G.O Gwiazda Płomiennego Kwiatu

12. [AI · desc] [StartBattle] [Combustion] 7 얻음, 자신의 [Combustion] 횟수 1 증가\n[BeforeUse] 자신의 [Combustion]이 30 이상이면, ‘홍염살 최대 감응 【열화침식】’으로 발동\n자신의 [Combustion] 5 당, 피해량 +7.5% (최대 30%)\n[WhenUse] (자신의 [Combustion] + 대상의 [Combustion]) 10 이상이면, 기본 위력 +1\n[WhenUse] 자신의 잃은 체력이 30% 이상이면, 코인 위력 +1
   źródło: Skills_personality-02.json :: dataList[id=1021103].levelList[level=3].desc
   EN: [StartBattle] Gain 7 [Combustion] and +1 [Combustion] Count\n[BeforeUse] At 30+ [Combustion], activate "A.B.S Max Attunement 【Degraded Corrosion】" instead\nDeal +7.5% damage for every 5 [Combustion] on self (max 30%)\n[WhenUse] At 10+ ([Combustion] on self + [Combustion] on target), Base Power +1\n[WhenUse] If this unit is missing 30%+ HP, Coin Power +1
   PL: [StartBattle] Zyskuje 7 [Combustion] i zwiększa własny Licznik [Combustion] o 1\n[BeforeUse] Przy 30+ [Combustion] zamiast tego uruchamia „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Degradacja】”\nZadaje +7.5% obrażeń za każde 5 [Combustion] (maks. 30%)\n[WhenUse] Przy 10+ ([Combustion] własnej + [Combustion] celu) Moc Bazowa +1\n[WhenUse] Jeżeli brakuje tej jednostce 30%+ HP, Moc Monet +1

13. [AI · desc] [StartBattle] [Combustion] 7 얻음, 자신의 [Combustion] 횟수 1 증가\n[BeforeUse] 자신의 [Combustion]이 30 이상이면, ‘홍염살 최대 감응 【열화침식】’으로 발동\n자신의 [Combustion] 5 당, 피해량 +12.5% (최대 50%)\n[WhenUse] (자신의 [Combustion] + 대상의 [Combustion]) 10당, 기본 위력 +1 (최대 2)\n[WhenUse] 자신의 잃은 체력 30% 당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-02.json :: dataList[id=1021103].levelList[level=4].desc
   EN: [StartBattle] Gain 7 [Combustion] and +1 [Combustion] Count\n[BeforeUse] At 30+ [Combustion], activate "A.B.S Max Attunement 【Degraded Corrosion】" instead\nDeal +12.5% damage for every 5 [Combustion] on self (max 50%)\n[WhenUse] Base Power +1 for every 10 ([Combustion] on self + [Combustion] on target) (max 2)\n[WhenUse] For every 30% missing HP on this unit, Coin Power +1 (max 2)
   PL: [StartBattle] Zyskuje 7 [Combustion] i zwiększa własny Licznik [Combustion] o 1\n[BeforeUse] Przy 30+ [Combustion] zamiast tego uruchamia „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Degradacja】”\nZadaje +12.5% obrażeń za każde 5 [Combustion] (maks. 50%)\n[WhenUse] Moc Bazowa +1 za każde 10 ([Combustion] własnej + [Combustion] celu) (maks. 2)\n[WhenUse] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)

14. [AI · name] 홍염살의 감응도를 올려 공명하겠습니다.
   źródło: Skills_personality-02.json :: dataList[id=1021104].levelList[level=1].name ; dataList[id=1021104].levelList[level=4].name
   EN: Resonating by Raising A.B.S Attunement.
   PL: Rezonans przez Dostrojenie Gwiazdy Płomiennego Kwiatu.

15. [AI · name] 홍염살 최대 감응 【열화침식】
   źródło: Skills_personality-02.json :: dataList[id=1021105].levelList[level=1].name ; dataList[id=1021105].levelList[level=4].name
   EN: A.B.S Max Attunement 【Degraded Corrosion】
   PL: Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Degradacja】

16. [AI · desc] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=1].desc
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)
   PL: [StartBattle] Namierza 1 sojuszniczą Tożsamość Domu Pająków przydzieloną najpóźniej (2 razy na turę)\n- Przy 1+ [SojiRyoshuEntangle] namierza 1 dodatkowego sojusznika\n- Na koniec wszystkich Umiejętności wyposażonych przez cel w tej turze, albo gdy cel jest Przełamany albo nie ma więcej Umiejętności do użycia, używa „Zabicie Niebios - Tiansha” na celu jako ataku nieopartego (1 raz na Tożsamość)\n- Namierza Wyroczni Mały Palec Ucznia Sinclaira Domu Pająków jako ostatniego\n[StartBattle] Zwiększa własny Licznik [Breath] o 3 (1 raz na turę)

17. [AI · desc] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)\n<style="highlight">[OnSucceedEvade] [Breath] 1 얻음 (턴당 3회)</style>
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=4].desc
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)</style>
   PL: [StartBattle] Namierza 1 sojuszniczą Tożsamość Domu Pająków przydzieloną najpóźniej (2 razy na turę)\n- Przy 1+ [SojiRyoshuEntangle] namierza 1 dodatkowego sojusznika\n- Na koniec wszystkich Umiejętności wyposażonych przez cel w tej turze, albo gdy cel jest Przełamany albo nie ma więcej Umiejętności do użycia, używa „Zabicie Niebios - Tiansha” na celu jako ataku nieopartego (1 raz na Tożsamość)\n- Namierza Wyroczni Mały Palec Ucznia Sinclaira Domu Pająków jako ostatniego\n[StartBattle] Zwiększa własny Licznik [Breath] o 3 (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje 1 [Breath] (3 razy na turę)</style>

18. [AI · desc] [OnSucceedAttack] 대상이 거미집 소속 아군 인격이면, 대상 최대 체력의 120%만큼 고정 피해
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target is a The House of Spiders ally, deal 120% HP damage as fixed damage
   PL: [OnSucceedAttack] Jeżeli celem jest sojusznicza Tożsamość Domu Pająków, zadaje 120% HP jako obrażenia stałe

19. [AI · desc] 메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n질투 공명 2당 최종 위력 +1 (최대 3)\n[StartBattle] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n<style="highlight">[WhenUse] 메인 타겟이 [RetaliationBook]이면, 최종 위력 +2</style>\n[WhenUse] 질투 완전 공명 6 이상이면, 가중치 +1\n<style="highlight">[WhenUse] 자신의 [VengeanceBookHeathcliff]가 20 이상이면, 가중치 +1</style>\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">60</style>% (집중 전투의 경우, 부위로 판정)\n<style="highlight">[EnemyKill] 이 스킬로 처치한 적 1명당 원한 문신 2 얻음 (턴당 최대 6)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].desc
   EN: Final Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 3)\nFinal Power +1 for every 2 Envy Reson. (max 3)\n[StartBattle] This Skill gains (highest Reson.) Offense Level (max 6)\n<style="highlight">[WhenUse] If the main target has [RetaliationBook], Final Power +2</style>\n[WhenUse] At 6+ Envy A-Reson., gain +1 Atk Weight\n<style="highlight">[WhenUse] At 20+ [VengeanceBookHeathcliff], gain +1 Atk Weight</style>\n[WhenUse] Deal +<style="highlight">60</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n<style="highlight">[EnemyKill] For every enemy killed using this Skill, gain 2 Vengeance Tattoo (max 6 per turn)</style>
   PL: Moc Końcowa +1 za każde 4 (suma [Combustion] i [Laceration] głównego celu) (maks. 3)\nMoc Końcowa +1 za każde 2 Rezonansu Zazdrości (maks. 3)\n[StartBattle] Umiejętność ta zyskuje Wzrost Poziomu Ataku równy najwyższemu Rezonansowi (maks. 6)\n<style="highlight">[WhenUse] Jeżeli główny cel ma [RetaliationBook], Moc Końcowa +2</style>\n[WhenUse] Przy 6+ Pełnym Rezonansie Zazdrości Waga ataku +1\n<style="highlight">[WhenUse] Przy 20+ [VengeanceBookHeathcliff] Waga ataku +1</style>\n[WhenUse] Zadaje +<style="highlight">60</style>% obrażeń za każdego nadmiarowego celu ataku poza Wagą ataku tej Umiejętności (w walkach skupionych sądzi się w Partach)\n<style="highlight">[EnemyKill] Za każdego wroga zabitego tą Umiejętnością zyskuje 2 Tatuaże urazy (maks. 6 na turę)</style>

20. [AI · desc] [MiddleFatherSwordFourOutis] 전용 스킬\n[CantDuel]\n[CantChangeTarget]\n이 스킬은 외부 효과로 재사용할 수 없고 수비 스킬을 발동 시키지 않음\n메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]당 최종 위력 +1, 피해량 +10% (최대 3, 100%)\n[WhenUse] 공격 대상 중 거미집 중지 제자 이스마엘이 있으면, 피해량 +100%\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모, [ResentmentSpiderOutis] 5 얻음\n[EndSkill] 공격 대상인 아군이 사망했으면, [ResentmentSpiderOutis] 10 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].desc
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\n[CantDuel]\n[CantChangeTarget]\nExternal effects cannot trigger this Skill to be Reused, and this Skill does not trigger Defense Skills\nFinal Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 3)\n[WhenUse] Final Power +1 and deal +10% damage for every [ReinforcedTattooSpiderOutis] on self (max 3, max 100%)\n[WhenUse] If The House of Spiders: The Middle Apprentice Ishmael is among targets, deal +100% damage\n[EndSkill] Consume all [ResentmentSpiderOutis] on self and gain 5 [ResentmentSpiderOutis]\n[EndSkill] If a targeted ally is killed, gain 10 [ResentmentSpiderOutis]
   PL: [MiddleFatherSwordFourOutis] Umiejętność wyłącznie dla tego stanu\n[CantDuel]\n[CantChangeTarget]\nZewnętrzne efekty nie mogą ponownie użyć tej Umiejętności i nie uruchamia ona Umiejętności obrony\nMoc Końcowa +1 za każde 4 (suma [Combustion] i [Laceration] głównego celu) (maks. 3)\n[WhenUse] Moc Końcowa +1 i zadaje +10% obrażeń za każde 1 stosu [ReinforcedTattooSpiderOutis] (maks. 3, maks. 100%)\n[WhenUse] Jeżeli wśród celów ataku jest Dom Pająków: Uczennica ze Środkowego Palca Ishmael, zadaje +100% obrażeń\n[EndSkill] Zużywa cały [ResentmentSpiderOutis] i zyskuje 5 [ResentmentSpiderOutis]\n[EndSkill] Jeżeli celujący sojusznik ginie, zyskuje 10 [ResentmentSpiderOutis]
