# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `Passives` · elementów: 145

1. [AI · desc] 동일한 대상과의 합 횟수가 10을 초과하면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Laceration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n\n[Combustion], [Vibration]은 위력이 <color=#ff6000><mark color=#ff000040><b><u>최대 50까지 누적되고 횟수는 최대 30까지</color></mark></b></u> 누적됨
   źródło: Passives-BossRaid.json :: dataList[id=501206].desc
   limit: do 450 znaków
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Laceration], [Burst], and [Sinking]: 30\nMax Count cap for [Laceration], [Burst], and [Sinking]: 10\n\n<color=#ff6000><mark color=#ff000040><b><u>Max Potency cap for [Combustion] and [Vibration]: 50\nMax Count cap for [Combustion] and [Vibration]: 30</color></mark></b></u>
   PL: Po ponad 10 starciach z tym samym przeciwnikiem Moc Starcia losowo rośnie lub maleje o (Liczba Starć/10) w starciu (zaokrąglone w dół)\n\nMoc [Laceration], [Burst] i [Sinking] kumuluje się do maks. 30, a ich Licznik do maks. 10\n\nMoc [Combustion] i [Vibration] kumuluje się do <color=#ff6000><mark color=#ff000040><b><u>maks. 50, a ich Licznik do maks. 30</color></mark></b></u>


2. [AI · desc] 동일한 대상과의 합 횟수가 10을 초과하면,\n합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (최대 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고\n횟수는 최대 10까지 누적됨\n\n첫 번째 편성으로 입장할 때 스테이지 시작 시,\n- 자신과 전장에 있는 모든 수감자의 정신력을 30으로 변경\n(빼기 코인 인격이면, -30으로 적용)\n- 모든 속성 E.G.O 자원 +3\n\n패시브 천퇴성 효과 발동 시,\n턴이 종료되고 다음 턴에 2페이즈로 변경됨\n- 보유 효과가 페이즈 전환으로 인해 초기화되지 않음\n\n두 번째, 세 번째 편성으로 입장할 때 스테이지 시작 시,\n현재 체력 비율에 따라 아래의 패시브가 순서대로 이미 발동했던 것으로 취급함\n- 85% 초과 : <noparse>호표탄</noparse> 장전\n- 85% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡\n- 66% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성\n- 50% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성, 소지 천퇴성 뇌횡
   źródło: Passives-BossRaid.json :: dataList[id=501911].desc
   limit: do 1350 znaków
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (max 10)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for the above effects: 10\n\nTeam 1 Encounter Start:\n- This unit and all Sinners on the field: Change SP to 30 (for Minus Coin Identities, -30)\n- Gain +3 E.G.O Resource for all Affinities\n\nUpon activating the Passive effects of "Tiantui Star",\nEnd the turn and enter Phase 2 next turn\n- Entering the new phase does not reset effects on this unit\n\nTeam 2 & 3 Encounter Start:\nBased on this unit's current HP percentage, the Passive effects below are considered to have activated in the order listed\n- More than 85% HP: Tigermark Round[TabExplain] Reload[TabExplain]\n- 85% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng\n- 66% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star\n- 50% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star; Lei Heng, The Pinky's Tiantui Star
   PL: Po ponad 10 starciach z tym samym przeciwnikiem\nMoc Starcia losowo rośnie lub maleje o (Liczba Starć/10) w starciu (maks. 10)\n\nMoc [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] kumuluje się do maks. 30,\na Licznik do maks. 10\n\nPrzy wejściu w 1. Przydziale na początku sceny:\n- Zmienia Poczytalność siebie i wszystkich Grzeszników na polu bitwy na 30\n(dla Tożsamości z monetami minus na -30)\n- Zasoby E.G.O wszystkich Afinności +3\n\nPo uruchomieniu efektów pasywki „Gwiazda Tiantui”\ntura się kończy, a w następnej turze wchodzi w Fazę 2\n- Wejście w nową fazę nie resetuje efektów tej jednostki\n\nPrzy wejściu w 2. i 3. Przydziale na początku sceny,\nwedług obecnego procentu HP poniższe pasywki traktowane są jako już uruchomione, w podanej kolejności\n- Ponad 85%: Przeładowanie <noparse>Naboju Tygrysiego Znaku</noparse>\n- 85% lub mniej: Przeładowanie <noparse>Naboju Tygrysiego Znaku</noparse>, Lei Heng\n- 66% lub mniej: Przeładowanie <noparse>Naboju Tygrysiego Znaku</noparse>, Lei Heng, Gwiazda Tiantui\n- 50% lub mniej: Przeładowanie <noparse>Naboju Tygrysiego Znaku</noparse>, Lei Heng, Gwiazda Tiantui, Lei Heng, Gwiazda Odwrotu Niebios Małego Palca


3. [AI · name] 필두선봉[筆頭先鋒]
   źródło: Passives.json :: dataList[id=1011403].name
   limit: do 40 znaków
   EN: Adept Vanguard [筆頭先鋒]
   PL: Przodownik w awangardzie [筆頭先鋒]


4. [AI · name] 천구성[天究星]
   źródło: Passives.json :: dataList[id=1021203].name
   limit: do 40 znaków
   EN: Tianjiu Star [天究星]
   PL: Gwiazda Dociekań Niebios [天究星]


5. [AI · name] 쾌도[快刀]
   źródło: Passives.json :: dataList[id=1021221].name
   limit: do 40 znaków
   EN: Blinkblade [快刀]
   PL: Błyskawiczne ostrze [快刀]


6. [AI · name] 발파각쇄[發破角碎]
   źródło: Passives.json :: dataList[id=1031301].name ; dataList[id=1031311].name
   limit: do 50 znaków
   EN: Explosive Battering Ram [發破角碎]
   PL: Wybuchowy taran [發破角碎]


7. [AI · desc] 자신을 포함한 아군이 대상의 [BurstPoison]을 감소시킨 만큼 [SnakeHeatMeursault] 얻음\n전투 종료시 자신의 [Breath] 횟수만큼 [SnakeHeatMeursault] 얻음 (최대 3)\n\n자신의 [SnakeStance]당 피해량 +5% (최대 15%)\n대상에게 [BurstPoison]이 있으면, 피해량 +5%
   źródło: Passives.json :: dataList[id=1051601].desc
   limit: do 390 znaków
   EN: When allies, including this unit, reduce [BurstPoison] on targets, gain [SnakeHeatMeursault] equal to the amount reduced\nCombat End: Gain [SnakeHeatMeursault] equal to [Breath] Count on self (max 3)\n\nDeal +5% damage for every [SnakeStance] on self (max 15%)\nIf target has [BurstPoison], deal +5% damage
   PL: Zyskuje [SnakeHeatMeursault] równy wartości [BurstPoison] celu zmniejszonej przez sojuszników, łącznie z tą jednostką\nNa koniec walki zyskuje [SnakeHeatMeursault] równy własnemu Licznikowi [Breath] (maks. 3)\n\nZadawane obrażenia +5% za każdy [SnakeStance] na tej jednostce (maks. 15%)\nJeżeli cel ma [BurstPoison], zadawane obrażenia +5%


8. [AI · name] 흑수화[사] / 사 필두
   źródło: Passives.json :: dataList[id=1051601].name
   limit: do 60 znaków
   EN: Heishou Mutation [Si] / Si Branch Adept
   PL: Mutacja Heishou [Si] / Przodownik Gałęzi Si


9. [AI · desc] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 기본 스킬 최종 위력 +2\n- <H사> 소속 아군 인격에게 [HeishouCombo]을 명령했으면, 해당 인격에게 [AttackDmgUp] 2 부여\n- <H사> 소속 아군 인격이 대기 해제 또는 복귀했으면, 해당 인격에게 [AttackDmgUp] 2 부여\n\n대기 해제 또는 복귀로 등장한 턴에 [SnakeStance] 3, [Breath] 횟수 3 얻음
   źródło: Passives.json :: dataList[id=1051602].desc
   limit: do 630 znaków
   EN: When activating [HeishouCombo] with The Lord of Hongyuan Hong Lu, Hong Lu gains the following as the [HeishouComboCountHonglu] effect:\n- Base Skill Final Power +2\n- When bestowing [HeishouCombo] on allied <H Corp.> Identities, apply 2 [AttackDmgUp] on the said Identity\n- When an allied <H Corp.> Identity Substitutes in or Returns to the field, apply 2 [AttackDmgUp] on the said Identity\n\nOn the turn this unit Substituted in or Returned to the field, gain 3 [SnakeStance] and +3 [Breath] Count
   PL: Gdy Władca Hongyuan Hong Lu uruchomi [HeishouCombo], zyskuje poniższe efekty jako [HeishouComboCountHonglu]:\n- Moc Końcowa Podstawowych Umiejętności +2\n- Jeżeli rozkazał [HeishouCombo] sojuszniczej Tożsamości z <H Corp.>, nakłada na nią 2 [AttackDmgUp]\n- Jeżeli sojusznicza Tożsamość z <H Corp.> weszła przez Wejście Rezerwy lub Powrót, nakłada na nią 2 [AttackDmgUp]\n\nW turze, w której ta jednostka weszła na pole przez Wejście Rezerwy lub Powrót, zyskuje 3 [SnakeStance], a Licznik [Breath] rośnie o 3


10. [AI · name] 암림출아[暗林出牙]
   źródło: Passives.json :: dataList[id=1051602].name
   limit: do 70 znaków
   EN: Past the Penumbra, a Fang Slithers into View [暗林出牙]
   PL: Z mrocznego lasu wychyla się kieł [暗林出牙]


11. [AI · desc] 전투 시작시 편성 순서가 가장 빠른 아군 인격 1명의 [Breath] 횟수 2 증가
   źródło: Passives.json :: dataList[id=1051621].desc
   limit: do 120 znaków
   EN: Combat Start: The ally with the earliest Deployment order gains +2 [Breath] Count
   PL: Na początku walki Licznik [Breath] 1 sojuszniczej Tożsamości przydzielonej najwcześniej rośnie o 2


12. [AI · name] 금적금왕[擒賊擒王]
   źródło: Passives.json :: dataList[id=1051621].name
   limit: do 60 znaków
   EN: To Fell Your Enemies, Slay Their King [擒賊擒王]
   PL: By pojmać zbójców, pojmij ich króla [擒賊擒王]


13. [AI · name] 투계[鬪鷄]
   źródło: Passives.json :: dataList[id=1101402].name ; dataList[id=1071402].name
   limit: do 40 znaków
   EN: Gamefowl [鬪鷄]
   PL: Kogut bojowy [鬪鷄]


14. [AI · desc] 전투 시작 시 자신과 자신을 제외한 편성 순서가 가장 빠른 <H사> 소속 아군 인격 (최대 공명 수)명에게 [SamjaeGeombeop] 부여 (최대 8명)\n\n전투 시작 시 모든 적에게 [Paju] 부여 (집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1101801].desc
   limit: do 290 znaków
   EN: Combat Start: Apply [SamjaeGeombeop] to this unit and (highest Reson.) other <H Corp.> allies with the earliest Deployment order (max 8 units)\n\nCombat Start: Inflict [Paju] on all enemies (in Focused Encounters, the Parts)
   PL: Na początku walki nakłada [SamjaeGeombeop] na tę jednostkę i na (najwyższy Rezonans) innych sojuszniczych Tożsamości z <H Corp.> przydzielonych najwcześniej (maks. 8)\n\nNa początku walki nakłada [Paju] na wszystkich wrogów (w walce skupionej: części)


15. [AI · name] 취수의 가르침
   źródło: Passives.json :: dataList[id=1101801].name ; dataList[id=1101811].name
   limit: do 50 znaków
   EN: Teachings of the Drunken Palm
   PL: Nauki Pijanej Dłoni


16. [AI · desc] 턴 시작 시 자신에게 [DrunkAwakeningAlly]가 없고, 자신의 [SipOfAlcoholAlly]이 8 이상이면, [SipOfAlcoholAlly]을 8 소모하고 [DrunkAwakeningAlly] 얻음\n\n대기 해제 또는 복귀로 등장한 턴에 [SipOfAlcoholAlly] 4 얻음\n\n홍원 군주 홍루의 ‘흑수군주’ 패시브로 일방공격 명령 받을 때 <흑수> 또는 <가씨 가문> 소속으로 간주함
   źródło: Passives.json :: dataList[id=1101802].desc
   limit: do 520 znaków
   EN: Turn Start: At 8+ [SipOfAlcoholAlly], if this unit does not have [DrunkAwakeningAlly], consume 8 [SipOfAlcoholAlly] to gain [DrunkAwakeningAlly]\n\nOn the turn this unit Substitutes in or Returns to the battlefield, gain 4 [SipOfAlcoholAlly]\n\nWhen this unit activates an Unopposed Attack due to The Lord of Hongyuan Hong Lu's "The Heishou Lord" Passive, treat this unit as a <Heishou Pack> or <Jia Family> Identity
   PL: Na początku tury, jeżeli ta jednostka nie ma [DrunkAwakeningAlly], a ma co najmniej 8 [SipOfAlcoholAlly], zużywa 8 [SipOfAlcoholAlly] i zyskuje [DrunkAwakeningAlly]\n\nW turze, w której ta jednostka weszła na pole przez Wejście Rezerwy lub Powrót, zyskuje 4 [SipOfAlcoholAlly]\n\nGdy otrzymuje rozkaz ataku nieopartego od pasywki „Władca Heishou” Władcy Hongyuan Hong Lu, liczy się jako frakcja <Wataha Heishou> lub <Ród Jia>


17. [AI · name] 오래되어 독한 탁주에… 맑은 정수가 떠오를 터.
   źródło: Passives.json :: dataList[id=1101802].name
   limit: do 140 znaków
   EN: The unsieved dregs of old, cloudy wine will settle... and the clear, crisp waters shall spring forth.
   PL: Ze starego, mocnego, mętnego wina… wypłynie czysta esencja.


18. [AI · desc] 전투 시작 시 자신과 자신을 제외한 편성 순서가 가장 빠른 <H사> 소속 아군 인격 (1 + 최대 공명 수)명에게 [SamjaeGeombeop] 부여 (최대 8명)\n\n전투 시작 시 모든 적에게 [Paju] 부여 (집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1101811].desc
   limit: do 310 znaków
   EN: Combat Start: Apply [SamjaeGeombeop] to this unit and (highest Reson. + 1) other allied <H Corp.> Identities with the earliest Deployment order (max 8 units)\n\nCombat Start: Inflict [Paju] on all enemies (in Focused Encounters, the Parts)
   PL: Na początku walki nakłada [SamjaeGeombeop] na tę jednostkę i na (1 + najwyższy Rezonans) innych sojuszniczych Tożsamości z <H Corp.> przydzielonych najwcześniej (maks. 8)\n\nNa początku walki nakłada [Paju] na wszystkich wrogów (w walce skupionej: części)


19. [AI · desc] 편성 순서가 가장 빠른 아군 인격 1명이 [Burst] 위력 또는 [Burst] 횟수를 부여하는 기본 공격 스킬로 가하는 피해량 +(해당 아군의 잃은 체력 비율/2)% (최대 20%, 소수점 버림)
   źródło: Passives.json :: dataList[id=1101821].desc
   limit: do 250 znaków
   EN: The ally with the earliest Deployment Order deals +(missing HP percentage on self / 2)% damage using Base Attack Skills that inflict [Burst] Potency or [Burst] Count (max 20%, rounded down)
   PL: 1 sojusznicza Tożsamość przydzielona najwcześniej zadaje +(odsetek utraconego HP tego sojusznika/2)% obrażeń Podstawowymi Umiejętnościami ataku nakładającymi Siłę lub Licznik [Burst] (maks. 20%, zaokrąglone w dół)


20. [AI · name] 만취 수행
   źródło: Passives.json :: dataList[id=1101821].name
   limit: do 40 znaków
   EN: Plastered Training
   PL: Pijacki trening


21. [AI · desc] 본체 체력이 60% 이하가 되면, 다음 턴에 패턴이 변경됨\n- '차원 도주' 패시브 비활성화\n- '갇혀버린 차원 탈출' 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130904].desc
   limit: do 280 znaków
   EN: At 60% or less Core HP, gain a new pattern next turn\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of its Arms are broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, w następnej turze zmienia wzorzec\n- wyłącza pasywkę „Ucieczka w wymiar”\n- wyłącza pasywkę „Ucieczka z wymiaru, który uwięził”\n- jeżeli żadna z Rąk nie została zniszczona, co kilka tur używa potężnej Umiejętności


22. [AI · desc] 등장 시 정신력 30 회복\n\n공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133102].desc
   limit: do 390 znaków
   EN: When this unit enters the Encounter, heal 30 SP\n\nOn Hit with Attack Skill: If this unit inflicts negative effect and gains beneficial effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (2 times per turn)
   PL: Przy pojawieniu się przywraca 30 SP\n\nPrzy trafieniu Umiejętnością ataku, jeżeli jednostka nakłada negatywny efekt i jednocześnie zyskuje pozytywny efekt, na koniec Monety przywraca 4 SP\n- jeżeli przy przywracaniu SP tym efektem jednostka ma Maks. SP, zyskuje 1 [ResultEnhancement] w następnej turze (2 razy na turę)


23. [AI · desc] 스킬 종료 시 자신의 스킬로 피해를 줬으면, 대상 하나당 [HumanBoneTheRings] 30, [HumanBloodTheRings] 1 얻음\n- 공격 대상이 사망한 경우, 대상 수에 관계 없이 [HumanBoneTheRings] 30, [HumanBloodTheRings] 1만 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133103].desc
   limit: do 280 znaków
   EN: After using a Skill, gain 30 [HumanBoneTheRings] and 1 [HumanBloodTheRings] for every target damaged by this unit's Skill\n- If an attacked target is defeated, gain 30 [HumanBoneTheRings] and 1 [HumanBloodTheRings]
   PL: Po zakończeniu Umiejętności, jeżeli jednostka zadała obrażenia Umiejętnością, zyskuje 30 [HumanBoneTheRings] i 1 [HumanBloodTheRings] za każdy trafiony cel\n- Jeżeli atakowany cel zginie, zyskuje tylko 30 [HumanBoneTheRings] i 1 [HumanBloodTheRings], niezależnie od liczby celów


24. [AI · desc] 신체관극이 약지 아비 외 다른 캐릭터에게 처치되면, 아래의 효과가 발동됨\n- 다음 턴에 연결된 캐릭터가 전투에 복귀하고 정신력이 10 미만이면, 정신력이 10이 됨\n- 모든 E.G.O 자원 2개씩 획득
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133203].desc
   limit: do 320 znaków
   EN: If Corpus Theater is destroyed by units other than the Ring Nursefather, activate the following effects:\n- The tethered unit returns to battle next turn; if the unit is at less than 10 SP, heal SP to 10\n- Gain 2 E.G.O Resource for all Affinities
   PL: Jeżeli Teatr Ciał zostanie zniszczony przez jednostkę inną niż Ojciec Serdecznego Palca, uruchamiają się następujące efekty:\n- powiązana jednostka wraca do walki w następnej turze; jeżeli ma mniej niż 10 SP, jej SP wynosi 10\n- zyskuje po 2 zasoby E.G.O każdej Afinności


25. [AI · desc] [Combustion]으로 받는 피해가 3배가 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133204].desc
   limit: do 120 znaków
   EN: Take x3 damage from [Combustion]
   PL: Otrzymuje 3x obrażeń od [Combustion]


26. [AI · desc] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [Agility] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133602].desc
   limit: do 310 znaków
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains positive effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [Agility] next turn (2 times per turn)
   PL: Przy trafieniu Umiejętnościami ataku, jeżeli jednostka nakłada negatywny efekt i jednocześnie zyskuje pozytywny efekt, na koniec Monety przywraca 4 SP\n- jeżeli przy przywracaniu SP tym efektem jednostka ma Maks. SP, zyskuje 1 [Agility] w następnej turze (2 razy na turę)


27. [AI · desc] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134502].desc
   limit: do 320 znaków
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains positive effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (2 times per turn)
   PL: Przy trafieniu Umiejętnościami ataku, jeżeli jednostka nakłada negatywny efekt i jednocześnie zyskuje pozytywny efekt, na koniec Monety przywraca 4 SP\n- jeżeli przy przywracaniu SP tym efektem jednostka ma Maks. SP, zyskuje 1 [ResultEnhancement] w następnej turze (2 razy na turę)


28. [AI · desc] 스테이지 시작 시 정신력이 -15로 감소하고, [LegStrengthHorse] 3, [CrazyWeiBokGak] 1 얻음\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Burst] 효과를 발동하지 않음 (횟수 차감 없음)\n\n흐트러진 적에게 피해량 +50%
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163801].desc
   limit: do 470 znaków
   EN: Encounter Start: reset this unit's SP to -15 and gain 3 [LegStrengthHorse] and 1 [CrazyWeiBokGak]\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nIf this unit hits with a Cracked [SuperCoin], it does not activate the target's [Burst] effect (does not consume Count either)\n\nDeal +50% damage against Staggered enemies
   PL: Początek walki: SP tej jednostki spada do -15, zyskuje 3 [LegStrengthHorse] i 1 [CrazyWeiBokGak]\nOtrzymuje o 50% mniej obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglane w dół)\n\nPrzy trafieniu rozbitym [SuperCoin]em nie uruchamia efektu [Burst] celu (nie zużywa też jego Licznika)\n\nZadaje +50% obrażeń Przełamanym wrogom


29. [AI · name] 전 흑수 - 오 필두
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163801].name
   limit: do 40 znaków
   EN: Former Heishou - Wu Adept
   PL: Były Heishou - Przodownik Gałęzi Wu


30. [AI · desc] 자신에게 [LegStrengthHorse]가 있으면, [VibrationExplosion]을 적중 시킬 때 마다 대상이 메인 타겟이면 [ConcussionWei]을 1 부여함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163802].desc
   limit: do 200 znaków
   EN: If this unit has [LegStrengthHorse], inflict 1 [ConcussionWei] against the main target when this unit triggers [VibrationExplosion] against the main target
   PL: jeżeli jednostka ma [LegStrengthHorse], nakłada 1 [ConcussionWei] na główny cel za każdym razem, gdy uruchamia na nim [VibrationExplosion]


31. [AI · name] 짓밟아서… 으깨드리겠습니다
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163802].name
   limit: do 60 znaków
   EN: I will trample... and crush you to mulch
   PL: Stratuję… i zmiażdżę na miazgę


32. [AI · desc] 자신에게 [LegStrengthHorse]가 있으면, <color=#ff6000><mark color=#ff000040><b><u>[Vibration]이 없는 대상에게 [VibrationExplosion] 효과가 있는 코인 적중시 [ReboundWei] 1 획득</color></mark></b></u> ([ReboundWei]이 최댓값이라면 획득하지 않음)\n\n턴 종료 시 자신의 [ReboundWei]이 최댓값이라면 전부 소모하고 [LegStrengthHorse]1 감소
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163803].desc
   limit: do 410 znaków
   EN: If this unit has [LegStrengthHorse], <color=#ff6000><mark color=#ff000040><b><u>gain 1 [ReboundWei] when hitting with a Skill that triggers [VibrationExplosion] against targets without [Vibration]</color></mark></b></u> (does not gain any [ReboundWei] if its Stack is already maxed)\n\nTurn End: If this unit's [ReboundWei] Stack is maxed, consume all of it; then, lose 1 [LegStrengthHorse]
   PL: Jeżeli jednostka ma [LegStrengthHorse], <color=#ff6000><mark color=#ff000040><b><u>zyskuje 1 [ReboundWei] przy trafieniu Monetą z efektem [VibrationExplosion] celu bez [Vibration]</color></mark></b></u> (nie zyskuje [ReboundWei], jeżeli osiągnął maksimum)\n\nNa koniec tury, jeżeli [ReboundWei] jednostki osiągnął maksimum, zużywa go cały i traci 1 [LegStrengthHorse]


33. [AI · name] 혼비중천(魂飛中天)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163803].name
   limit: do 40 znaków
   EN: Soul Lost in Daylight (魂飛中天)
   PL: Dusza ulatuje w biały dzień


34. [AI · desc] 턴 시작 시 자신의 속도 2 당 [AttackUp] 1 얻음 (최대 2)\n자신의 속도가 5 이상이면, 추가로 [SlashDamageUp] 1, [HitDamageUp] 1 얻음
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163804].desc
   limit: do 180 znaków
   EN: Turn Start: gain 1 [AttackUp] for every 2 Speed this unit has (max 2)\nAt 5+ Speed, gain 1 [SlashDamageUp] and 1 [HitDamageUp] as well
   PL: na Początku tury zyskuje 1 [AttackUp] za każde 2 Szybkości tej jednostki (maks. 2)\nprzy Szybkości 5+ dodatkowo zyskuje 1 [SlashDamageUp] i 1 [HitDamageUp]


35. [AI · name] 그 더러운 비늘 하나 남지 않도록…
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163804].name
   limit: do 70 znaków
   EN: I'll scrape every filthy scale off your skin...
   PL: Nie zostawię ani jednej plugawej łuski…


36. [AI · desc] 합에서 졌을 경우 합을 진행했던 대상의 코인이 더하기 코인이라면 대상의 정신력 5 회복 시키거나, 빼기 코인이라면 대상의 정신력 5 감소 시키고(정신력이 -40 이하라면 이 효과를 받지 않음) 대상이 사용했던 스킬 속성의 E.G.O 자원 +2. (턴 당 3회 발동)\n- 해당 스킬이 분노 혹은 탐식 속성 스킬이라면 가장 부족한 E.G.O 자원 추가로 +2.
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163805].desc
   limit: do 500 znaków
   EN: On Clash Lose: if the target's Coin was a Plus Coin, target heals 5 SP; if the target's Coin was a Minus Coin, target loses 5 SP (does not activate if the target's SP is at -40 or less). Then, give 2 E.G.O resources to the Affinity of the Skill the target used (3 times per turn)\n- If the Skill's Affinity was Wrath or Gluttony, give 2 E.G.O resources of the least-owned Affinities as well
   PL: po przegranej w Starciu: jeżeli Moneta celu była Monetą Plus, cel przywraca 5 SP; jeżeli była Monetą Minus, cel traci 5 SP (nie uruchamia się, jeżeli SP celu wynosi -40 lub mniej), a następnie daje 2 zasoby E.G.O Afinności Umiejętności użytej przez cel (3 razy na turę)\n- jeżeli Afinnością Umiejętności był Gniew albo Obżarstwo, dodatkowo daje 2 zasoby E.G.O Afinności, których ma najmniej


37. [AI · name] 감히 이곳이 어디라고…!
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163805].name
   limit: do 40 znaków
   EN: Intrepid trespasser...!
   PL: Jak śmiesz tu wkraczać…!


38. [AI · desc] [ReboundWei] 획득 시 정신력 5 회복\n\n[LegStrengthHorse] 감소 시 정신력 15 감소\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 종료시 정신력이 45면, 정신력이 0이 됨</color></mark></b></u>\n\n턴 시작 시 자신의 체력이 50% 이하면, 합 위력 +1\n- 자신의 정신력이 0 이상이면, 대신 합 위력 +2
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163806].desc
   limit: do 250 znaków
   EN: Heal 5 SP upon gaining [ReboundWei]\n\nLose 15 SP upon losing [LegStrengthHorse]\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn End: At 45 SP, SP drops to 0</color></mark></b></u>\n\nTurn Start: At 50% or less HP, Clash Power +1\n- At 0+ SP, Clash Power +2 instead
   PL: Przy zdobyciu [ReboundWei] odzyskuje 5 SP\n\nPrzy utracie [LegStrengthHorse] traci 15 SP\n\n<color=#ff6000><mark color=#ff000040><b><u>Na koniec tury, jeżeli SP wynosi 45, spada do 0</color></mark></b></u>\n\nNa początku tury, przy HP ≤50%, Moc Starcia +1\n- Jeżeli SP wynosi 0 lub więcej, zamiast tego Moc Starcia +2


39. [AI · name] 흐려진 판단력
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163806].name
   limit: do 40 znaków
   EN: Clouded Mind
   PL: Zmącony Osąd


40. [AI · desc] 전투 중 피해를 입었을 때, 해당 턴동안 가하는 피해량 +20%\n전투 중 합 패배시 해당 스킬로부터 받는 피해량 +15%
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163901].desc
   limit: do 180 znaków
   EN: When taking damage during the combat phase: +20% damage for the turn\nDuring the combat phase: On Clash Lose, take +15% damage from the Skill
   PL: przy otrzymaniu obrażeń podczas fazy walki: +20% zadawanych obrażeń w tej turze\npodczas fazy walki: po przegranej w Starciu otrzymuje +15% obrażeń od tej Umiejętności


41. [AI · name] 그간의 피해
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163901].name
   limit: do 40 znaków
   EN: Damage Taken
   PL: Dotychczasowe obrażenia


42. [AI · desc] 자신의 잃은 체력 1%당 가하는 피해량 +2% (최대 100%)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163902].desc
   limit: do 120 znaków
   EN: Deal +2% damage for every 1% missing HP on self (max 100%)
   PL: zadaje +2% obrażeń za każde 1% brakującego HP jednostki (maks. 100%)


43. [AI · name] 만취 수행
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163902].name
   limit: do 40 znaków
   EN: Plastered Training
   PL: Pijacki trening


44. [AI · desc] 턴 시작 시 자신의 [SipOfAlcoholJin]이 최대 값이라면 2 소모하고 [DrunkAwakening]을 획득함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163903].desc
   limit: do 120 znaków
   EN: Turn Start: at max [SipOfAlcoholJin] Stack, consume 2 of its Stack and gain [DrunkAwakening]
   PL: na Początku tury, jeżeli Licznik [SipOfAlcoholJin] osiągnął maksimum, zużywa 2 Liczniki i zyskuje [DrunkAwakening]


45. [AI · name] 술과 함께라면 아무것도 두려울 것이 없지
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163903].name
   limit: do 80 znaków
   EN: I've got nothing to fear with a bottle of wine by my side
   PL: Z trunkiem u boku niczego się nie boję


46. [AI · desc] 스테이지 시작 시 정신력이 15로 증가함\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n수감자에게 받는 피해량 -30%\n\n전 턴에 [SipOfAlcoholJin]을 2 이상 얻었다면 턴 시작 시 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n페이즈 변환 시 자신이 흐트러짐 상태라면 해제함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163904].desc
   limit: do 470 znaków
   EN: Encounter Start: Reset this unit's SP to 15\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nTake -30% damage from Sinners\n\nIf this unit gained 2 or more [SipOfAlcoholJin] last turn, heal 5 SP for every 10% missing HP at Turn Start (max 40)\n\nWhen entering a new phase, if this unit is Staggered, recover from Stagger
   PL: Początek walki: SP tej jednostki rośnie do 15\nOtrzymuje o 50% mniej obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglane w dół)\n\nOtrzymuje o 30% mniej obrażeń od Grzeszników\n\nJeżeli w poprzedniej turze jednostka zyskała 2 lub więcej [SipOfAlcoholJin], na początku tury przywraca 5 SP za każde 10% brakującego HP (maks. 40)\n\nPrzy zmianie fazy, jeżeli jednostka jest Przełamana, wychodzi z Przełamania


47. [AI · name] 취수야객
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163904].name
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni


48. [AI · desc] 턴 종료 시 [Laceration]이 10 이상인 적이 한 명이라도 있을 경우 발동함\n[Laceration]을 가지고 있는 적에게 [Laceration] 5 당 [DrunkBlood]를 1 부여함 (수감자당 3회)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163905].desc
   limit: do 230 znaków
   EN: Activates if at least 1 enemy has 10+ [Laceration] at Turn End\nAgainst enemies with [Laceration], inflict 1 [DrunkBlood] for every 5 [Laceration] they have (3 times per Sinner)
   PL: Uruchamia się na koniec tury, jeżeli co najmniej 1 wróg ma 10+ [Laceration]\nNa wrogach z [Laceration] nakłada 1 [DrunkBlood] za każde 5 [Laceration] wroga (3 razy na Grzesznika)


49. [AI · name] 혈적성하(血滴成河)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163905].name
   limit: do 40 znaków
   EN: River of Blooddrops (血滴成河)
   PL: Z kropel krwi rzeka


50. [AI · desc] 자신에게 [LegStrengthHorse]가 있으면, [Vibration]이 없는 대상에게 [VibrationExplosion] 효과가 있는 코인 적중시 [ReboundWei] 1 획득 ([ReboundWei]이 최댓값이라면 획득하지 않음)\n\n턴 종료 시 자신의 [ReboundWei]이 최댓값이라면 전부 소모하고 [LegStrengthHorse]1 감소
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124703].desc
   limit: do 410 znaków
   EN: If this unit has [LegStrengthHorse], gain 1 [ReboundWei] when hitting with a Skill that triggers [VibrationExplosion] against targets without [Vibration] (does not gain any [ReboundWei] if its Stack is already maxed)\n\nTurn End: if this unit's [ReboundWei] Stack is maxed, consume all of it; then, lose 1 [LegStrengthHorse]
   PL: Jeżeli jednostka ma [LegStrengthHorse], zyskuje 1 [ReboundWei] przy trafieniu Monetą z efektem [VibrationExplosion] celu bez [Vibration] (nie zyskuje [ReboundWei], jeżeli osiągnął maksimum)\n\nNa koniec tury, jeżeli [ReboundWei] jednostki osiągnął maksimum, zużywa go cały i traci 1 [LegStrengthHorse]


51. [AI · desc] 스테이지에 첫 등장 시, 모든 적에게 [ObservedPerson] 1을 부여하고\n[ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160301].desc
   limit: do 480 znaków
   EN: Upon entering the Encounter for the first time, apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Przy pierwszym pojawieniu się w etapie nakłada 1 [ObservedPerson] na wszystkich wrogów,\na następnie zyskuje Siłę [Breath] i zwiększa Licznik [Breath] o liczbę jednostek z [ObservedPerson]\n\nNa początku tury nakłada 1 [ObservedPerson] na cele bez [ObservedPerson]\n\nZa każde 10 [ObservedPerson] celu Siła i Licznik [Vibration] nakładane Umiejętnościami +1 (maks. 3)


52. [AI · name] 관찰
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160301].name
   limit: do 40 znaków
   EN: Observation
   PL: Obserwacja


53. [AI · desc] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff9000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160302].desc ; dataList[id=160309].desc
   limit: do 780 znaków
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken\n\n<color=#ff9000><mark=#ff000040><b><u>Turn Start: Inflict 3 [ResultReduction] and 5 [ObservedPerson] to the Sinner who dealt the most damage to this unit in the previous turn\n- If the target has 30 [ObservedPerson], inflict 5 [ResultReduction] instead</u></b></mark></color>
   PL: zyskuje 1 Moc [Breath] za każdym razem gdy zadaje obrażenia efektami Umiejętności ataku (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu\n\nzyskuje +1 Licznik [Breath] za każdym razem gdy otrzymuje obrażenia efektami Umiejętności ataku Grzesznika (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo +1 Licznik [Breath] przy każdym otrzymanym trafieniu\n\n<color=#ff9000><mark=#ff000040><b><u>na początku tury nakłada 3 [ResultReduction] i 5 [ObservedPerson] na Grzesznika, który w poprzedniej turze zadał tej jednostce najwięcej obrażeń\n- jeżeli cel ma 30 [ObservedPerson], zamiast tego nakłada 5 [ResultReduction]</u></b></mark></color>


54. [AI · name] 적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160302].name ; dataList[id=160309].name
   limit: do 40 znaków
   EN: Adaptation
   PL: Adaptacja


55. [AI · desc] 턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160303].desc ; dataList[id=160310].desc
   limit: do 520 znaków
   EN: Turn Start: <color=#ff9000><mark=#ff000040><b><u>Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 25% of the max HP)</u></b></mark></color>\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: na początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje Tarczę równą 30% brakującego HP (HP Tarczy nie może przekroczyć 25% Maks. HP)</u></b></mark></color>\n- jeżeli ta jednostka ma [Combustion], traci (Licznik [Combustion] x 1.5)% HP Tarczy\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nna koniec tury, jeżeli Tarcza zyskana dzięki temu efektowi została zniszczona, przez resztę tej walki na początku tury zyskuje 1 [DefenseDown] za każde zniszczenie Tarczy (maks. 5)


56. [AI · name] 방어기제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160303].name ; dataList[id=160310].name
   limit: do 40 znaków
   EN: Defense Mechanism
   PL: Mechanizm obronny


57. [AI · desc] 턴 종료 시, <color=#ff9000><mark=#ff000040><b><u>수감자의 정신력을 10만큼 빼앗음</u></b></mark></color> (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)\n\n<color=#ff9000><mark=#ff000040><b><u>자신의 정신력이 15 미만으로 내려가지 않음</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160304].desc
   limit: do 270 znaków
   EN: Turn End: <color=#ff9000><mark=#ff000040><b><u>Siphon 10 SP from Sinners</u></b></mark></color> (max 3 Sinners in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)\n\n<color=#ff9000><mark=#ff000040><b><u>This unit's SP does not drop below 15</u></b></mark></color>
   PL: na koniec tury <color=#ff9000><mark=#ff000040><b><u>wyssie 10 Poczytalności Grzesznikom</u></b></mark></color> (maks. 3 Grzeszników w kolejności od najwyższej Poczytalności; nie kumuluje się na tym samym celu)\n(nie aktywuje się gdy Hohenheim jest w Panice)\n\n<color=#ff9000><mark=#ff000040><b><u>Poczytalność tej jednostki nie spada poniżej 15</u></b></mark></color>


58. [AI · name] 확증편향
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160304].name
   limit: do 40 znaków
   EN: Confirmation Bias
   PL: Efekt potwierdzenia


59. [AI · desc] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160305].desc
   limit: do 440 znaków
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: W trzeciej turze zmienia wzorzec i zaczyna przygotowywać potężną Umiejętność.\nPotem, na koniec tury, powyższy efekt uruchamia się przy 30+ Licznika [Breath]\n\nJeżeli podczas przygotowania potężnej Umiejętności nie otrzymała obrażeń HP, moc niszcząca tej Umiejętności gwałtownie rośnie (obrażenia Tarczy się nie liczą)


60. [AI · name] 가설 정립
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160305].name
   limit: do 40 znaków
   EN: Establish Hypothesis
   PL: Postawienie hipotezy


61. [AI · desc] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160306].desc ; dataList[id=160311].desc
   limit: do 790 znaków
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical damage does not increase or decrease
   PL: gdy zostanie osłabiona przez Zdarzenie Wyboru, ten Pasyw zastępuje „Adaptacja”\n\nzyskuje 1 Siły [Breath] za każdym razem, gdy zadaje obrażenia efektami Umiejętności ataku (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowe 1 Siły [Breath] przy każdym trafieniu, ale zmniejsza [ObservedPerson] celu o 3\n\nzyskuje 1 Licznika [Breath] za każdym razem, gdy otrzymuje obrażenia od efektów Umiejętności ataku Grzesznika (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowe 1 Licznika [Breath] przy każdym otrzymanym trafieniu, ale zmniejsza [ObservedPerson] celu o 3\n\nobrażenia krytyczne nie rosną ani nie maleją


62. [AI · name] 부적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160306].name ; dataList[id=160311].name
   limit: do 40 znaków
   EN: Maladaptation
   PL: Nieprzystosowanie


63. [AI · desc] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160307].desc
   limit: do 620 znaków
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Mechanizm Obrony”\n\nNa początku tury zyskuje Tarczę równą 15% brakującego HP (Tarcza nie może przekroczyć 5% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 2)%\n- Tarcza otrzymuje +150% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 2 [DefenseDown] na początku tury za każde zniszczenie (maks. 10)


64. [AI · name] 엉성한 방어기제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160307].name
   limit: do 40 znaków
   EN: Inadequate Defense Mechanism
   PL: Nieudolny mechanizm obronny


65. [AI · desc] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>[Vulnerable] 3 얻고</u></b></mark></color> 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160308].desc
   limit: do 400 znaków
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: <color=#ff9000><mark=#ff000040><b><u>Gain 3 [Vulnerable]</u></b></mark></color> and lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: gdy jednostka jest osłabiona przez Wybór, ta pasywka zastępuje 「Efekt Potwierdzenia」 następującymi efektami\n\nna początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje 3 [Vulnerable]</u></b></mark></color> i traci 15 Poczytalności\nna koniec tury wyssie 5 Poczytalności celom z wyższą Poczytalnością niż ta jednostka (maks. 3 cele; w kolejności od najwyższej Poczytalności; nie kumuluje się na tym samym celu)\n(nie aktywuje się gdy Hohenheim jest w Panice)


66. [AI · name] 자기 의심
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160308].name
   limit: do 40 znaków
   EN: Self-doubt
   PL: Zwątpienie w siebie


67. [AI · desc] [PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160312].desc
   limit: do 120 znaków
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: nakłada efekt [PanicChangeLock]\nna koniec tury, jeżeli ta jednostka jest w Panice, Poczytalność rośnie do 45


68. [AI · name] 패닉 변경 불가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160312].name
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała panika


69. [AI · desc] 턴 시작 시 전장에 [TagGameBuff]가 없으면, 아래 우선 순위에 따라 질투 죄종 1/2/3명에게 [TagGameBuff] 3 부여함 (효과가 발동할 때마다 [TagGameBuff]를 부여하는 인원 수가 늘어남, 순위 내에서는 랜덤 적용됨)\n  • 1순위: 뫼르소, 돈키호테, 싱클레어\n  • 2순위: 히스클리프, 이스마엘\n  • 3순위: 오티스\n\n<color=#ff9000><mark=#ff000040><b><u>[TagGameBuff]인 질투 죄종이 살아있는 상태에서 [TagGameBuff]가 소멸하면</u></b></mark></color>, 아래 효과 발동\n- 모든 수감자가 각자 최대 체력의 40%만큼 체력 피해를 입음 (이 효과로 흐트러짐 가능, 사망 가능)\n- 침식/패닉이 가능한 무작위 수감자 1명의 정신력이 -45로 강제 변경됨\n\n[TagGameBuff]인 질투 죄종이 수감자에 의해 사망했으면, 처치한 수감자는 이번 전투 동안 [ResultEnhancement] 1 얻음 (스킬당 1회, 이 효과는 누적됨)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160601].desc
   limit: do 1170 znaków
   EN: Turn Start: If there are no [TagGameBuff]s on the field, 1/2/3 Peccatulum Invidiae gain 3 [TagGameBuff] based on the following priority (the number of units receiving this effect increases every time this effect activates; application of the effect is randomized within priority):\n  • 1st Priority: Meursault, Don Quixote, Sinclair\n  • 2nd Priority: Heathcliff, Ishmael\n  • 3rd Priority: Outis\n\n<color=#ff9000><mark=#ff000040><b><u>If the [TagGameBuff] effect expires while the Peccatulum Invidiae that had the [TagGameBuff] effect is alive,</u></b></mark></color> activate the following effects:\n- All Sinners take fixed damage equal to 40% HP each (can be killed or Staggered by this effect)\n- Reduce SP to -45 for a random Sinner who can enter <noparse>E.G.O Corrosion</noparse> or Panic\n\nIf the Peccatulum Invidiae that has the [TagGameBuff] effect is killed by a Sinner, the said Sinner gains 1 [ResultEnhancement] for the rest of this Encounter (once per Skill; this effect can be gained cumulatively)
   PL: Na początku tury, jeżeli na polu walki nie ma [TagGameBuff], nakłada 3 [TagGameBuff] na 1/2/3 Peccatulum Invidiae według poniższej kolejności (z każdą aktywacją efektu rośnie liczba jednostek, na które nakłada [TagGameBuff]; w obrębie jednego priorytetu wybór jest losowy)\n  • Priorytet 1: Meursault, Don Quixote, Sinclair\n  • Priorytet 2: Heathcliff, Ishmael\n  • Priorytet 3: Outis\n\n<color=#ff9000><mark=#ff000040><b><u>Jeżeli [TagGameBuff] wygaśnie, gdy Peccatulum Invidiae z [TagGameBuff] wciąż żyje</u></b></mark></color>, aktywują się następujące efekty:\n- wszyscy Grzesznicy otrzymują obrażenia HP równe 40% własnego Maks. HP (ten efekt może Przełamać i zabić)\n- Poczytalność losowego Grzesznika zdolnego do Erozji lub Paniki zostaje wymuszona na -45\n\nJeżeli Peccatulum Invidiae z [TagGameBuff] zginie z ręki Grzesznika, zabójca zyskuje 1 [ResultEnhancement] na czas tej walki (raz na Umiejętność; efekt się kumuluje)


70. [AI · name] 술래잡기 시작이야
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160601].name
   limit: do 40 znaków
   EN: Let's Play Tag! Here I Go!
   PL: Gramy w berka! Gonię!


71. [AI · desc] 턴 종료 시 살아있는 아군이 자신만 있거나 본체 체력이 50%이하면, 다음 턴에 ‘영원히 같이 놀자~!’를 사용함 (전투당 1회)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160602].desc
   limit: do 190 znaków
   EN: Turn End: If this unit is the only surviving ally, or if the Core is at 50%- HP, use "Let's Play Together Forever~!" next turn (once per Encounter)
   PL: na koniec tury, jeżeli ta jednostka jest jedynym żyjącym sojusznikiem albo HP Core wynosi 50% lub mniej, używa w następnej turze „Bawmy się razem na zawsze~!" (1 raz na walkę)


72. [AI · name] 놀아줄래? 놀아줄래? 놀아줄래?
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160602].name
   limit: do 60 znaków
   EN: Will You Play? Will You Play? Will You Play?
   PL: Pobawisz się? Pobawisz się? Pobawisz się?


73. [AI · desc] 턴 시작 시 인형 부위가 <color=#ff9000><mark=#ff000040><b><u>자신을 제외한 질투 죄종 수만큼 [Protection]를 얻음</u></b></mark></color>\n\n인형 부위가 파괴되면 놀아줄래와 남은 질투 죄종이 사망함
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160603].desc
   limit: do 280 znaków
   EN: Turn Start: The "Stuffed Toy" Part <color=#ff9000><mark=#ff000040><b><u>gains [Protection] equal to the number of Peccatulum Invidiae excluding this unit</u></b></mark></color>\n\nWhen the "Stuffed Toy" Part is destroyed, Will You Play? and remaining Peccatulum Invidiae are killed
   PL: Na początku tury część „Pluszak” <color=#ff9000><mark=#ff000040><b><u>zyskuje [Protection] równą liczbie Peccatulum Invidiae poza tą jednostką</u></b></mark></color>\n\nGdy część „Pluszak” zostanie zniszczona, „Pobawisz się ze mną?” i pozostałe Peccatulum Invidiae giną


74. [AI · name] 끝나버린 놀이
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160603].name
   limit: do 40 znaków
   EN: No More Playtime
   PL: Koniec zabawy


75. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>몸통 부위가 받는 체력 피해는 0으로 고정됨</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160604].desc
   limit: do 120 znaków
   EN: <color=#ff9000><mark=#ff000040><b><u>HP damage taken by the Core is fixed at 0</u></b></mark></color>
   PL: <color=#ff9000><mark=#ff000040><b><u>obrażenia HP otrzymywane przez Core są stałe i wynoszą 0</u></b></mark></color>


76. [AI · name] 애착 인형
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160604].name
   limit: do 40 znaków
   EN: Attachment Plushie
   PL: Ukochana przytulanka


77. [AI · desc] 스테이지 등장 시 [MiddleFingerLeashBuff] 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160701].desc
   limit: do 120 znaków
   EN: Upon entering the Encounter, gain [MiddleFingerLeashBuff]
   PL: po pojawieniu się w walce zyskuje [MiddleFingerLeashBuff]


78. [AI · name] 억제된 힘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160701].name
   limit: do 40 znaków
   EN: Suppressed Might
   PL: Stłumiona moc


79. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162101].desc
   limit: do 270 znaków
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers
   PL: na początku walki zyskuje 3 [YesdragonSelfRefraction]\nna koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nza każdym razem gdy pasywka „Thundering Wrath" się aktywuje, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej


80. [AI · name] 일첨지명[一櫼之命]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162101].name ; dataList[id=162202].name
   limit: do 50 znaków
   EN: Life Hanging on a Wedge [一櫼之命]
   PL: Życie zawieszone na klinie


81. [AI · desc] 역린 부위가 자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음\n역린 부위 피격 시 다음 턴 스킬 슬롯에서 역린 부위가 사라지며, ‘역린지화’ 스킬로 소모한 [YesdragonSelfRefraction] 수치 1당, [AttackUp] 1, [DefenseDown] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162102].desc ; dataList[id=162208].desc
   limit: do 460 znaków
   EN: The Inverted Scale Part takes damage only from Skills that it is the main target of; does not take damage from any other sources\nWhen the Inverted Scale Part is hit, remove the Inverted Scale Part from the Skill Slots next turn; gain 1 [AttackUp] and 1 [DefenseDown] for every [YesdragonSelfRefraction] Stack consumed by the "Wrath of the Inverted Scale" Skill
   PL: część „Odwrócona Łuska” otrzymuje obrażenia tylko z Umiejętności, dla których jest głównym celem; nie otrzymuje obrażeń z innych źródeł\ngdy część „Odwrócona Łuska” zostanie trafiona, znika ze slotów Umiejętności w następnej turze; za każdy Stos [YesdragonSelfRefraction] zużyty przez Umiejętność „Gniew Odwróconej Łuski" zyskuje 1 [AttackUp] i 1 [DefenseDown]


82. [AI · name] 진노[震怒]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162102].name ; dataList[id=162208].name
   limit: do 40 znaków
   EN: Thundering Wrath [震怒]
   PL: Grzmiący gniew


83. [AI · desc] [Agility]과 [Binding]에 영향 받지 않음.\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 흐트러짐 손상 피해량 -50%
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162104].desc
   limit: do 230 znaków
   EN: Unaffected by [Agility] and [Binding]\nTake -50% HP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]
   PL: niezależna od [Agility] i [Binding]\notrzymuje -50% obrażeń HP od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; [Vibration] podnosi Próg Przełamania o 50% mniej


84. [AI · name] 용의 비늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162104].name
   limit: do 40 znaków
   EN: Dragon's Scale
   PL: Smocza łuska


85. [AI · desc] 스테이지 시작 시 머리 부위가 최대 체력의 100% 만큼 보호막을 얻음\n턴 종료 시 보호막이 사라지지 않음\n보호막이 파괴되면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162105].desc
   limit: do 210 znaków
   EN: Encounter Start: The Head Part gains Shield equal to 100% of this unit's max HP\nDoes not lose Shield at Turn End\nWhen the Shield is broken, enter a new phase
   PL: na początku walki część Head zyskuje Tarczę równą 100% Maks. HP tej jednostki\nna koniec tury nie traci Tarczy\ngdy Tarcza pęknie, rozpoczyna się nowa faza


86. [AI · name] 오를 수 없는 하늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162105].name
   limit: do 40 znaków
   EN: The Unreachable Heavens
   PL: Nieosiągalne niebiosa


87. [AI · desc] 모든 부위가 부위 파괴 가능 및 적출 불가 상태로 변경됨\n파괴된 부위는 3턴 뒤 최대 체력의 30%로 <noparse>재생</noparse>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162201].desc
   limit: do 120 znaków
   EN: All Parts become Breakable and Unseverable\nBroken Parts regenerate in 3 turns with 30% HP
   PL: wszystkie Części mogą być zniszczone, ale nie da się ich odciąć\nzniszczone Części po 3 turach <noparse>odrastają</noparse> z 30% HP


88. [AI · name] 더럽혀진 몸
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162201].name
   limit: do 40 znaków
   EN: Tarnished Body
   PL: Splugawione ciało


89. [AI · desc] <noparse>매화첨</noparse> 부위가 파괴되지 않는 동안, 사망하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162202].desc
   limit: do 120 znaków
   EN: Cannot be killed as long as the <noparse>Flower-burying Wedge</noparse> Part isn't broken
   PL: nie może zginąć dopóki część „Klin Grzebiący Kwiaty” nie zostanie zniszczona


90. [AI · desc] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않고 모든 부위에 [DefenseDown] 6 얻음\n역린 부위가 파괴되어 있는 동안 턴 시작 시 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162203].desc
   limit: do 290 znaków
   EN: When the Inverted Scale Part is broken, the "Thundering Wrath" Passive does not activate, and all Parts gain 6 [DefenseDown]\nWhile the Inverted Scale Part is broken, all Parts gain 3 [AttackUp] and 6 [DefenseDown] at Turn Start
   PL: Gdy część „Odwrócona Łuska” zostanie zniszczona, pasywka „Grzmiący gniew” nie aktywuje się, a wszystkie części zyskują 6 [DefenseDown]\nDopóki część „Odwrócona Łuska” jest zniszczona, na początku tury wszystkie części zyskują 3 [AttackUp] i 6 [DefenseDown]


91. [AI · name] 부서진 비늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162203].name
   limit: do 40 znaków
   EN: Broken Scale
   PL: Pęknięta łuska


92. [AI · desc] 머리 부위가 파괴되어 있는 동안 매턴 마다 모든 부위에 [Vulnerable] 2 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162204].desc
   limit: do 120 znaków
   EN: While the Head part is broken, all Parts gain 2 [Vulnerable] every turn
   PL: dopóki część Head jest zniszczona, wszystkie Części zyskują 2 [Vulnerable] co turę


93. [AI · name] 파괴된 머리
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162204].name
   limit: do 40 znaków
   EN: Broken Skull
   PL: Strzaskana głowa


94. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 재생되면, 추가 수치 초기화
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162207].desc
   limit: do 380 znaków
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers\n- When the Inverted Scale regenerates, reset the increased [YesdragonSelfRefraction] gain
   PL: Na początku walki zyskuje 3 [YesdragonSelfRefraction]\nNa koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nZa każdym razem, gdy aktywuje się pasywka „Grzmiący gniew”, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej\n- gdy część „Odwrócona Łuska” się zregeneruje, dodatkowa wartość zostaje zresetowana


95. [AI · name] 매화만개[梅花滿開]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162207].name
   limit: do 60 znaków
   EN: Erumpent Flower-burying Efflorescence [梅花滿開]
   PL: Pełny rozkwit śliwy


96. [AI · desc] 턴 시작 시 본체의 최대 체력의 300%만큼 보호막을 얻음\n- 공격 스킬 장착 시 해당 패시브 효과 발동하지 않음\n턴 시작 시 흐트러짐 상태이면, 흐트러짐을 해제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162301].desc
   limit: do 220 znaków
   EN: Turn Start: Gain Shield equal to 300% of the Core's max HP\n- This effect does not trigger when Attack Skills are equipped\nTurn Start: When Staggered, recover from Stagger
   PL: na początku tury zyskuje Tarczę równą 300% Maks. HP Core\n- ten efekt nie aktywuje się gdy wyposażone są Umiejętności ataku\nna początku tury, jeżeli jest Przełamana, dochodzi do siebie z Przełamania


97. [AI · name] 용맥[龍脈]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162301].name
   limit: do 40 znaków
   EN: Dragon's Vein [龍脈]
   PL: Smocza żyła


98. [AI · desc] 피격 시 공격한 대상에게 다음 턴에 [YesdragonPower] 부여\n\n사망한 즉시 모든 수감자에게 [YesdragonPower] 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162302].desc
   limit: do 160 znaków
   EN: When hit, apply [YesdragonPower] on the attacker next turn\n\nOn death, immediately apply [YesdragonPower] on all Sinners
   PL: przy otrzymaniu trafienia nakłada [YesdragonPower] na atakującego w następnej turze\n\nnatychmiast po śmierci nakłada [YesdragonPower] na wszystkich Grzeszników


99. [AI · name] 흘러나오는 용맥
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162302].name
   limit: do 40 znaków
   EN: The Dragon's Bleeding Vein
   PL: Krwawiąca smocza żyła


100. [AI · desc] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 ‘자천멸오’ 스킬을 사용함.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162303].desc
   limit: do 400 znaków
   EN: When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn; recover from Stagger due to damage\nFor the rest of the turn, this unit cannot be Staggered or killed due to damage; then, use "Impale the Self, Impurity[TabExplain] to Purge" at the very end of that turn
   PL: gdy ta jednostka otrzyma obrażenia sprowadzające jej HP do 0, w tej turze jej HP nie spada poniżej 1; dochodzi do siebie z Przełamania od obrażeń\nprzez resztę tury ta jednostka nie może zostać Przełamana ani zginąć od obrażeń, a na samym końcu tury używa Umiejętności „Impale the Self, Impurity[TabExplain] to Purge"


101. [AI · name] 회광반조[回光返照]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162303].name
   limit: do 40 znaków
   EN: One Last Radiance [回光返照]
   PL: Ostatni blask


102. [AI · desc] 이 유닛은 회복과 원호 방어를 받지 않음\n자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162304].desc
   limit: do 240 znaków
   EN: This unit cannot be subject to healing or Assist Defense[TabExplain] effects\nTake damage only from Skills that this unit is the main target of; does not take damage from any other sources
   PL: ta jednostka nie może być leczona ani korzystać z Asysty obronnej[TabExplain]\notrzymuje obrażenia tylko z Umiejętności, dla których jest głównym celem; nie otrzymuje obrażeń z innych źródeł


103. [AI · name] 고고한 정기
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162304].name
   limit: do 40 znaków
   EN: Lofty Energy
   PL: Wyniosła energia


104. [AI · desc] 퇴각 불가능
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162306].desc
   limit: do 120 znaków
   EN: Cannot Retreat
   PL: Nie Można się Wycofać


105. [AI · name] 굴절된 출구
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162306].name
   limit: do 40 znaków
   EN: Refracted Egress
   PL: Załamane wyjście


106. [AI · desc] 응룡의 ‘낙뢰’ 스킬 피격 시, 바로 사망하며 응룡에게 [YesdragonSelfRefraction] 1 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162401].desc
   limit: do 140 znaków
   EN: When hit by Yinglong's "Levinfall" Skill, die instantly and apply 1 [YesdragonSelfRefraction] on Yinglong
   PL: gdy zostanie trafiona Umiejętnością „Levinfall" Yinglonga, natychmiast ginie i nakłada 1 [YesdragonSelfRefraction] na Yinglonga


107. [AI · name] 물귀원주[物歸原主]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162401].name
   limit: do 40 znaków
   EN: Return to Origin [物歸原主]
   PL: Powrót do prawowitego właściciela


108. [AI · desc] 스테이지 시작시 체력을 최대로 회복함\n\n본체와 부위가 [Combustion], [Laceration]로 피해를 받지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].desc
   limit: do 140 znaków
   EN: Encounter Start: Heal to max HP\n\nThe Core and the Part do not take damage from [Combustion] and [Laceration]
   PL: Na początku etapu: przywraca HP do maksimum\n\nrdzeń i Części nie otrzymują obrażeń od [Combustion] i [Laceration]


109. [AI · flavor] 도자기와 같은 피부는 흙으로부터 왔다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].flavor
   limit: do 120 znaków
   EN: That porcelain-like skin came from clay.
   PL: Porcelanowa skóra pochodzi z gliny.


110. [AI · name] 흙으로 빚어진 인형
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].name
   limit: do 40 znaków
   EN: A Doll Molded from Clay
   PL: Lalka ulepiona z gliny


111. [AI · desc] 전투 시작시 [AlriunePetal]을 1 얻음\n\n자신이 흐트러지면,\n- 다음 턴에 [Vulnerable]을 2 얻음\n- 수감자 및 조력자의 정신력을 20 회복\n- 흐트러짐에서 회복한 턴 시작시 [AlriunePetal]을 1로 초기화\n\n턴 시작시 [FlowerLaurelWreathMirror]을 보유한 적이 없으면 <color=#ff6000><mark color=#ff000040><b><u>‘좋은 향기가 나는 월계관’을 장착함</color></mark></b></u>\n- ‘흙으로 돌아가고자 하는 소망을 품고’을 장착했을 경우 다음 턴에 장착함\n\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreathMirror] 효과를 보유하지 않은 적에게 스킬로 받는 피해량 -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreathMirror] 효과를 보유한 적에게 스킬로 받는 피해량 +150%</color></mark></b></u>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].desc
   limit: do 740 znaków
   EN: Combat Start: Gain 1 [AlriunePetal]\n\nIf this unit becomes Staggered,\n- Gain 2 [Vulnerable] next turn\n- Heal 20 SP on Sinners and Assist Units\n- Turn Start: If this unit recovered from Stagger, reset [AlriunePetal] to 1\n\nTurn Start: If no enemies have [FlowerLaurelWreathMirror], <color=#ff6000><mark color=#ff000040><b><u>equip the "Fragrant Laurel Wreath" Skill</color></mark></b></u>\n- Equip the said Skill next turn if this unit equipped "Bearing the hope to return to dust..." this turn\n\n<color=#ff6000><mark color=#ff000040><b><u>Take -50% damage from Skills used by enemies that do not have [FlowerLaurelWreathMirror]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u> Take +150% damage from enemies that have [FlowerLaurelWreathMirror]</color></mark></b></u>
   PL: Na początku walki zyskuje 1 [AlriunePetal]\n\nJeżeli ta jednostka zostanie Przełamana:\n- w następnej turze zyskuje 2 [Vulnerable]\n- Grzesznicy i jednostki wsparcia odzyskują 20 SP\n- na początku tury, w której wychodzi z Przełamania, resetuje [AlriunePetal] do 1\n\nNa początku tury, jeżeli żaden wróg nie ma [FlowerLaurelWreathMirror], <color=#ff6000><mark color=#ff000040><b><u>zakłada Umiejętność „Wonny wieniec laurowy”</color></mark></b></u>\n- jeżeli założono „W nadziei powrotu do prochu…”, zakłada ją w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>Otrzymuje -50% obrażeń z Umiejętności wrogów bez [FlowerLaurelWreathMirror]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>Otrzymuje +150% obrażeń z Umiejętności wrogów z [FlowerLaurelWreathMirror]</color></mark></b></u>


112. [AI · flavor] 꽃은 시든다. 그리고 다시 피어난다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].flavor
   limit: do 120 znaków
   EN: Flowers wilt. Then they bloom again.
   PL: Kwiaty więdną. I znów zakwitają.


113. [AI · name] 시들지 않는 꽃
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].name
   limit: do 40 znaków
   EN: Unwithering Flower
   PL: Niewiędnący kwiat


114. [AI · desc] 적이 흐트러졌으면, 대상에게 정신력 피해 20\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>패닉 또는 침식 상태인 대상이 있으면, 해당 대상에게 ‘살고자 하는 모든 것들과 무덤으로 돌아가리’를 사용함</color></mark></b></u> (턴당 2회, 속도가 느린 대상 순으로 사용, 조력자 제외)\n\n해당 대상이 해당 스킬로 사망했으면, 다음 턴에 흙에서 태어난 자 1명이 생성됨\n- 전투에 흙에서 태어난 자가 4명이면, 생성되지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].desc
   limit: do 610 znaków
   EN: Deal 20 SP damage to Staggered enemies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If there is a target in Panic or in Corrosion, use "... It shall go back to the grave with all that desires to live" on the said target</color></mark></b></u> (max 2 times per turn, prioritizes the slowest enemies in ascending order of Speed, excluding Assist Units)\n\nIf the said Skill killed the target, summon 1 "One Who Emerged from the Earth" next turn\n- This effect does not activate when there are 4 "One Who Emerged from the Earth" on the field
   PL: zadaje 20 obrażeń SP przełamanym wrogom\n\nPoczątek tury: <color=#ff6000><mark color=#ff000040><b><u>jeżeli istnieje cel w Panice lub w Korozji, używa „... …wróci do grobu ze wszystkim, co pragnie żyć” na tym celu</u></b></mark></color> (maks. 2 razy na turę, używa na celach od najwolniejszych, z wyłączeniem jednostek wsparcia)\n\njeżeli ta Umiejętność pokonała cel, w następnej turze powstaje 1 Ten, Który Wyszedł z Ziemi\n- efekt nie uruchamia się, jeżeli na polu są 4 jednostki „Ten, Który Wyszedł z Ziemi”


115. [AI · flavor] 봄이 오면 피어나리
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].flavor
   limit: do 120 znaków
   EN: When spring comes, it shall bloom.
   PL: Gdy przyjdzie wiosna, zakwitnie.


116. [AI · name] 입춘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].name
   limit: do 40 znaków
   EN: Spring's Advent
   PL: Nadejście wiosny


117. [AI · desc] [Combustion], [Laceration]으로 피해를 받지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>[Vibration]으로 받는 흐트러짐 피해 +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신이 흐트러짐이 되면 사망함</color></mark></b></u>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].desc
   limit: do 200 znaków
   EN: This unit does not take damage from [Combustion] and [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>+100% to Stagger Threshold raised by [Vibration]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>This unit is defeated when Staggered</color></mark></b></u>
   PL: ta jednostka nie otrzymuje obrażeń od [Combustion] i [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>podniesienie Progu Przełamania przez [Vibration] zwiększa się o 100%</u></b></mark></color>\n\n<color=#ff6000><mark color=#ff000040><b><u>ta jednostka zostaje pokonana, gdy przechodzi w Przełamanie</u></b></mark></color>


118. [AI · flavor] 다시 흙으로
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].flavor
   limit: do 120 znaków
   EN: Back to the earth.
   PL: Z powrotem do ziemi.


119. [AI · name] 흙으로부터
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].name
   limit: do 40 znaków
   EN: From the Earth
   PL: Z ziemi


120. [AI · desc] 스테이지 첫 등장 시 정신력 -45로 패닉을 얻고 전투 시작
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].desc
   limit: do 120 znaków
   EN: Upon entering the Encounter for the first time, change SP to -45 and enter Panic state
   PL: Przy pierwszym pojawieniu się w etapie rozpoczyna walkę w Panice z SP -45


121. [AI · flavor] 옛것의 아이들은 더 이상 남지 않게되어버렸다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].flavor
   limit: do 120 znaków
   EN: The children of the thing of eld are no more.
   PL: Dzieci dawnej rzeczy już nie istnieją.


122. [AI · name] 멎지 않는 곡성
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].name
   limit: do 40 znaków
   EN: Ceaseless Wailing
   PL: Nieustający lament


123. [AI · desc] 스킬과 사기저하, 패닉 효과로 적에게 [TangleBlackYarn] 부여\n※[TangleBlackYarn]은 <color=#ff6000><mark color=#ff000040><b><u>수비 스킬을 사용하거나 특정 스킬을 통해 감소 가능</color></mark></b></u>\n\n피격 시 다음 효과 발동\n- 피격시 [SickBlackYarn] 1 얻음\n- 피격 당한 스킬이 <color=#ff6000><mark color=#ff000040><b><u>참격 속성</color></mark></b></u>이면, [SickBlackYarn] 1 추가 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>가중치 5 이상</color></mark></b></u>인 스킬로 피격 시 다음 턴에 [HeavyBlackYarn] 얻음 (턴당 1회)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].desc
   limit: do 570 znaków
   EN: The effects of this unit's Skills, Low Morale, and Panic inflict [TangleBlackYarn] on the enemy\n※ [TangleBlackYarn] can be reduced either by <color=#ff6000><mark color=#ff000040><b><u>using Defense Skills or via certain Skills of this unit</color></mark></b></u>\nWhen hit, activate the following effects:\n- Gain 1 [SickBlackYarn]\n- If the Skill that hit this unit is a <color=#ff6000><mark color=#ff000040><b><u>Slash Skill</color></mark></b></u>, gain 1 additional [SickBlackYarn]\n- If the Skill that hit this unit has <color=#ff6000><mark color=#ff000040><b><u>5+ Atk Weight</color></mark></b></u>, gain [HeavyBlackYarn] next turn (once per turn)
   PL: Umiejętności oraz efekty Niskiego Morale i Paniki nakładają na wroga [TangleBlackYarn]\n※ [TangleBlackYarn] można zmniejszyć, <color=#ff6000><mark color=#ff000040><b><u>używając Umiejętności obrony lub określonych Umiejętności</color></mark></b></u>\n\nPrzy trafieniu uruchamia następujące efekty:\n- zyskuje 1 [SickBlackYarn]\n- jeżeli trafiająca Umiejętność ma <color=#ff6000><mark color=#ff000040><b><u>typ Cięcia</color></mark></b></u>, zyskuje dodatkowo 1 [SickBlackYarn]\n- przy trafieniu Umiejętnością o <color=#ff6000><mark color=#ff000040><b><u>Wadze Ataku 5+</color></mark></b></u> w następnej turze zyskuje [HeavyBlackYarn] (raz na turę)


124. [AI · flavor] 이것의 몸에 감긴 검은실은 이전에 없었다. 운좋게도 시대가 바뀌는 때에 실들이 옛것의 몸에 감겼고, 실로 감겨진 몸 덕분에 백화점의 시대에서 살아남을수있었다. 그리고 그 검은실이 이제 헤쳐풀어진다.\n\n아쿠아리움의 시대 이전에는 플라자의 시대, 방공호의 시대, 재판장의 시대 여러 시대가 있었고 그 이름과 형식은 다를지언정 시지프 시스템을 작동시키는 본질은 같았다.\n\n그리고 시대가 바뀔 때마다 사람들은 바뀐 세계에 인간의 모습을 한 채 적응해가며 시지프 속에서 시대를 견뎌왔다.\n\n지금 이 엉킨 실은 두 시대만이 아닌 퇴적되어온 모든 시대의 엉킴인 것이다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].flavor
   limit: do 1040 znaków
   EN: The black thread wound around its body was not there before. By sheer fortune, when the previous age gave way to the next, those threads coiled around the body of the thing of eld. Wrapped in thread, it survived into the Age of the Department Store. Now, those black threads begin to come undone.\n\nBefore the Age of the Aquarium, came the Age of the Plaza, the Age of the Bomb Shelters, the Age of the Courtroom, and many others. Their names and forms may have differed, but the essence that drove the workings of the Sisyphe System remained ever the same.\n\nWith each passing Age, people adapted to the transformed world, enduring one era after another in their human form.\n\nWhat lies tangled in the threads of the present Age is not merely that of the two preceding Ages, but every Age that has settled here, layer upon layer.
   PL: Czarne włókno oplatające jego ciało nie znajdowało się tam wcześniej. Z czystego szczęścia, gdy poprzednia era ustępowała następnej, włókna oplotły ciało dawnej rzeczy. Oplecione włóknem ciało pozwoliło mu przetrwać Erę Domu Towarowego. A teraz te czarne włókna zaczynają się rozplatać.\n\nPrzed Erą Akwarium była Era Placu, Era Schronów, Era Sali Rozpraw i wiele innych. Różniły się nazwami i formą, lecz istota napędzająca System Sisyphe pozostawała niezmienna.\n\nZ każdą zmianą ery ludzie dostosowywali się do przemienionego świata, odcierając cierpienia kolejnych czasów w ludzkiej postaci.\n\nWłókna splątane w obecnej Erze nie są jedynie spleceniem dwóch poprzednich, lecz wszystkich er, które osiadały tu warstwa po warstwie.


125. [AI · name] 엉킨 검은실
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].name
   limit: do 40 znaków
   EN: Tangled Black Thread
   PL: Splątana czarna nić


126. [AI · desc] 부위가 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태</color></mark></b></u>가 되면, 다른 부위의 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 구간을 1개씩 제거하고 턴 종료</color></mark></b></u>\n이후 다음 턴 모든 부위에 [HideBlackYarn] 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>피격으로 [HideBlackYarn]가 소멸</color></mark></b></u>했으면,\n- [SickBlackYarn] 10 얻음\n- [SickBlackYarn]의 최댓값을 초과하여 얻었으면, 이번 턴과 다음 턴에 취약 3 얻음\n\n턴 종료 시 [HideBlackYarn]가 소멸했으면,\n- [SickBlackYarn]을 (7 - 남은 위력)만큼 얻음\n- 다음 턴에 [AngryBlackYarn] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].desc
   limit: do 540 znaków
   EN: If a Part becomes <color=#ff6000><mark color=#ff000040><b><u>Staggered</color></mark></b></u>, remove <color=#ff6000><mark color=#ff000040><b><u>1 Stagger Threshold from other Parts and end the turn</color></mark></b></u>; then, all Parts gain [HideBlackYarn] next turn\n\n<color=#ff6000><mark color=#ff000040><b><u>If [HideBlackYarn] expired due to being hit</color></mark></b></u>,\n- Gain 10 [SickBlackYarn]\n- If [SickBlackYarn] was gained beyond its max cap, gain 3 Fragile this turn and next turn\n\nTurn End: If [HideBlackYarn] expired,\n- Gain (7 - remaining Potency) [SickBlackYarn]\n- Gain 1 [AngryBlackYarn] next turn
   PL: gdy <color=#ff6000><mark color=#ff000040><b><u>Część przechodzi w Przełamanie</u></b></mark></color>, <color=#ff6000><mark color=#ff000040><b><u>usuwa po 1 Próg Przełamania z innych Części i kończy turę</u></b></mark></color>, a następnie wszystkie Części zyskują [HideBlackYarn] w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>jeżeli [HideBlackYarn] wygasło przez trafienie</u></b></mark></color>,\n- zyskuje 10 [SickBlackYarn]\n- jeżeli zyskane [SickBlackYarn] przekroczyło maksimum, zyskuje w tej i w następnej turze 3 Kruchości\n\njeżeli [HideBlackYarn] wygasło na koniec tury,\n- zyskuje (7 - pozostała Siła) [SickBlackYarn]\n- zyskuje 1 [AngryBlackYarn] w następnej turze


127. [AI · flavor] 한때 당연하고도 자유롭게 헤엄쳤던, 이제는 사라진 시대의 바다의 품속으로.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].flavor
   limit: do 140 znaków
   EN: Into the embrace of the sea from a bygone age, where once it swam as naturally and freely as could be.
   PL: W objęcia morza minionej ery, gdzie niegdyś pływało tak swobodnie i naturalnie, jak tylko się dało.


128. [AI · name] 옛 바다속으로
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].name
   limit: do 40 znaków
   EN: Into the Waters of Eld
   PL: W wody pradawnego morza


129. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n\n패닉 유형이 변경되지 않으며, 턴 종료 시 패닉 상태라면 정신력이 0이 됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].desc
   limit: do 370 znaków
   EN: Take less HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\n\nThis unit's Panic Type does not change when inflicted with an effect that changes Panic Types\nTurn End: If this unit is in Panic, SP returns to 0
   PL: otrzymuje -50% obrażeń HP i SP od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; podniesienie Progu Przełamania przez [Vibration] zmniejsza się o 50%\n\ntyp Paniki tej jednostki nie ulega zmianie\nKoniec tury: jeżeli ta jednostka jest w Panice, jej SP wynosi 0


130. [AI · flavor] 시지프 아쿠아리움은 사라졌지만, 이 몸에는 아직 실로 변하지 않은 미약한 그때 그 물기가 남아있다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].flavor
   limit: do 180 znaków
   EN: Aquarium Sisyphe is gone, yet this body still retains a faint trace of the water from those days—moisture that has not yet turned to thread.
   PL: Aquarium Sisyphe odszedł, lecz w tym ciele wciąż kryje się nikłe mokre piętno tamtych czasów — wilgoć, która nie zdążyła stać się włóknem.


131. [AI · name] 아직 마르지 않은 물기
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].name
   limit: do 40 znaków
   EN: Lingering Dampness
   PL: Nieobeschnięta wilgoć


132. [AI · desc] 동일한 대상과의 합 횟수가 10을 초과하면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500601].desc ; dataList[id=500701].desc
   limit: do 390 znaków
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 10
   PL: Po ponad 10 Starciach z tym samym wrogiem Moc Starcia w Starciach losowo rośnie lub maleje o (Liczba Starć/10) (zaokrąglone w dół)\n\nMoc [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] kumuluje się do maks. 30, a Licznik do maks. 10


133. [AI · desc] 자신이 처치되면 다음 턴에 처치한 수감자 신속 2 얻음.\n떠돌이 여우의 모든 부위에 다음 턴에 속박 2, 우산 파편 1 부여.
   źródło: Passives_Abnormality.json :: dataList[id=805201].desc
   limit: do 200 znaków
   EN: When this unit is defeated, the Sinner that defeated it gains 2 Haste next turn.\nInflict 2 Bind and 1 Umbrella Splinters next turn on all Drifting Fox Parts
   PL: Gdy ta jednostka zostanie pokonana, pokonujący ją Grzesznik zyskuje 2 Pośpiechu w następnej turze.\nW następnej turze wszystkie części Błędnego Lisa otrzymują 2 Spętania i 1 Odłamki Parasola.


134. [AI · desc] 이 유닛이 인격에 의해 처치되면 다음 턴에 처치한 캐릭터 신속 2 얻음.\n떠돌이 여우 모든 부위에 다음 턴에 속박 2, 우산 파편 1 부여.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854001].desc
   limit: do 210 znaków
   EN: When this unit is defeated, the Identity that defeated it gains 2 Haste next turn.\nInflict 2 Bind and 1 Umbrella Splinters next turn on all Drifting Fox Parts
   PL: Gdy ta jednostka zostanie pokonana przez Tożsamość, pokonująca ją postać zyskuje 2 Pośpiechu w następnej turze.\nW następnej turze wszystkie części Błędnego Lisa otrzymują 2 Spętania i 1 Odłamki Parasola.


135. [AI · desc] 본체 체력이 60% 이하가 되면, 다음 턴에 패턴이 변경됨\n- 차원 도주[TabExplain] 패시브 비활성화\n- 갇혀버린 차원 탈출 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960504].desc
   limit: do 280 znaków
   EN: At 60% or less Core HP, gain a new pattern next turn\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of the arms is broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, w następnej turze zmienia wzorzec\n- wyłącza pasywkę Ucieczka w wymiar[TabExplain]\n- wyłącza pasywkę „Ucieczka z wymiaru, który uwięził”\n- jeżeli żadna z Rąk nie została zniszczona, co kilka tur używa potężnej Umiejętności


136. [AI · desc] 이 유닛이 인격의 스킬 종료시 사망했으면, 해당 인격이 정신력 10 회복, 다음 턴에 [Agility] 2 얻음\n\n이 유닛 사망 시, 떠돌이 여우에게 모든 부위에 다음 턴에 [ShardOfUmbrella] 1과 [Binding] 2 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].desc
   limit: do 290 znaków
   EN: When this unit is defeated at Skill End of an Identity, the said Identity heals 10 SP and gains 2 [Agility] next turn \n\nWhen this unit is defeated, inflict 1 [ShardOfUmbrella] and 2 [Binding] next turn on all Drifting Fox Parts
   PL: Gdy ta jednostka zginie na koniec Umiejętności Tożsamości, ta Tożsamość odzyskuje 10 Poczytalności i zyskuje 2 [Agility] w następnej turze\n\nGdy ta jednostka zginie, w następnej turze nakłada 1 [ShardOfUmbrella] i 2 [Binding] na wszystkie części Błędnego Lisa


137. [AI · desc] 턴 시작 시 [TagGameBuff]가 없으면, 자신을 제외한 레벨이 가장 낮은 아군 1/2/3명이 3턴 동안 [TagGameBuff]가 됨 (이 효과 발동 횟수에 따라 인원 수가 증가함)\n\n<color=#ff9000><mark=#ff000040><b><u>[TagGameBuff]가 살아있는 상태에서 [TagGameBuff]가 끝났으면</u></b></mark></color>, 아래 효과 발동\n- 모든 수감자가 각자 최대 체력의 40%만큼 고정 체력 피해를 입음\n- 침식/패닉이 가능한 무작위 수감자 1명의 정신력이 -45로 강제 변경됨\n\n[TagGameBuff]가 수감자에 의해 사망했으면, 처치한 수감자는 이번 전투 동안 [ResultEnhancement] 1 얻음 (스킬당 1회, 이 효과는 누적됨)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955601].desc
   limit: do 820 znaków
   EN: Turn Start: If there are no [TagGameBuff]s, this unit's 1/2/3 other allies that have the lowest Level become [TagGameBuff] for 3 turns (number of units receiving this effect increases every time this effect activates)\n\n<color=#ff9000><mark=#ff000040><b><u>If [TagGameBuff] effect expires while the unit that had the [TagGameBuff] effect is alive</u></b></mark></color>, gain the following effects:\n- All Sinners take fixed damage equal to 40% HP each\n- Reduce SP to -45 for a random Sinner who can enter E.G.O Corrosion[TabExplain] or Panic\n\nIf a Sinner kills a [TagGameBuff], the said Sinner gains 1 [ResultEnhancement] for the rest of this Encounter (once per Skill; this effect can be gained cumulatively)
   PL: Na początku tury, jeżeli nie ma żadnego [TagGameBuff], 1/2/3 sojuszników tej jednostki (poza nią samą) o najniższym poziomie staje się [TagGameBuff] na 3 tury (liczba objętych jednostek rośnie z każdą aktywacją tego efektu)\n\n<color=#ff9000><mark=#ff000040><b><u>Jeżeli efekt [TagGameBuff] wygaśnie, a jednostka z tym efektem żyje</u></b></mark></color>, aktywują się następujące efekty:\n- wszyscy Grzesznicy otrzymują stałe obrażenia HP równe 40% własnego Maks. HP\n- Poczytalność losowego Grzesznika zdolnego do Erozji lub Paniki zostaje wymuszona na -45\n\nJeżeli [TagGameBuff] zginie z ręki Grzesznika, zabójca zyskuje 1 [ResultEnhancement] na czas tej walki (raz na Umiejętność; efekt się kumuluje)


138. [AI · desc] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않고 모든 부위에 [DefenseDown] 6 얻음\n역린 부위가 파괴되어 있는 동안 턴 시작 시 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956903].desc
   limit: do 290 znaków
   EN: When the Inverted Scale Part is broken, the "Thundering Wrath" Passive does not activate, and all Parts gain 6 [DefenseDown]\nWhile the Inverted Scale Part is broken, all Parts gain 3 [AttackUp] and 6 [DefenseDown] at Turn Start
   PL: Gdy część „Odwrócona Łuska” zostanie zniszczona, pasywka „Grzmiący gniew” nie aktywuje się, a wszystkie części zyskują 6 [DefenseDown]\nDopóki część „Odwrócona Łuska” jest zniszczona, na początku tury wszystkie części zyskują 3 [AttackUp] i 6 [DefenseDown]


139. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 재생되면, 추가 수치 초기화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956907].desc
   limit: do 380 znaków
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers\n- When the Inverted Scale regenerates, reset the increased [YesdragonSelfRefraction] gain
   PL: Na początku walki zyskuje 3 [YesdragonSelfRefraction]\nNa koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nZa każdym razem, gdy aktywuje się pasywka „Grzmiący gniew”, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej\n- gdy część „Odwrócona Łuska” się zregeneruje, dodatkowa wartość zostaje zresetowana


140. [AI · desc] 턴 시작 시 싱클레어 수감자가 전투에 참여 중이면, 자신과 싱클레어가 [AttackUp] 3 , [DefenseUp] 3 얻음 (대기 인원 제외)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000511].desc
   limit: do 220 znaków
   EN: Turn Start: if Sinner Sinclair is participating in this battle, this unit and Sinclair both gain 3 [AttackUp] and 3 [DefenseUp] (does not count if he is a Backup Unit)
   PL: Początek tury: jeżeli Grzesznik Sinclair uczestniczy w walce, ta jednostka i Sinclair zyskują po 3 [AttackUp] i 3 [DefenseUp] (nie licząc rezerwy)


141. [AI · desc] 자신의 공격 스킬로 대상 처치 시 대상이 가지고 있던, [Burst]만큼 [Breath]을 얻음 (최대 5) (턴당 2회)
   źródło: Passives_Assist.json :: dataList[id=40000101].desc
   limit: do 150 znaków
   EN: On Kill with this unit's Attack Skill, gain [Breath] equal to [Burst] on the target (max 5; 2 times per turn)
   PL: Zabijając cel własną Umiejętnością ataku, zyskuje tyle [Breath], ile [Burst] miał cel (maks. 5) (2 razy na turę)


142. [AI · desc] 부여하는 [Burst] 위력과 [Burst] 횟수 +1 (턴 당 2 회)\n공격 대상보다 공격 레벨이 높을 경우, 합 위력 +1
   źródło: Passives_Assist.json :: dataList[id=40000102].desc
   limit: do 190 znaków
   EN: Inflict +1 more [Burst] Potency and [Burst] Count (2 times per turn)\nIf this unit's Offense Level is higher than the target's, Clash Power +1
   PL: Nakłada o 1 więcej Siły i Licznika [Burst] (2 razy na turę)\nJeżeli Poziom Ataku tej jednostki jest wyższy niż Poziom Ataku celu, Moc Starcia +1


143. [AI · desc] 스테이지 입장 시, 수업으로 얻는 지/용/인의 합에 비례하여 [StudyStatSinclair] 획득\n\n가시춘에게 받는 피해량 -(자신의 잃은 체력 비율)% (최소 -80%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].desc
   limit: do 240 znaków
   EN: Upon entering the Stage, gain [StudyStatSinclair] based on the sum of Zhi, Yong, and Ren gained from classes\n\nTake -(missing HP percentage on self)% damage from Jia Xichun (min -80%)
   PL: Przy wejściu na etap zyskuje [StudyStatSinclair] zależnie od sumy Zhi, Yong i Ren zdobytych na zajęciach\n\nObrażenia otrzymywane od Jia Xichun -(odsetek utraconego HP tej jednostki)% (min. -80%)


144. [AI · desc] 흐트러짐 상태가 되면, 아래 효과 발동\n- 이번 턴에 체력 피해를 받지 않음\n- 자신의 해제 가능한 부정적인 효과 전부 제거\n- 해당 턴을 종료함\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   limit: do 420 znaków
   EN: When Staggered, activate the following effects\n- Does not take HP damage for this turn\n- Remove all removable negative effect on self\n- End the turn\n\nTurn Start: if this unit is Staggered, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: Po Przełamaniu aktywuje następujące efekty:\n- w tej turze nie otrzymuje obrażeń HP\n- usuwa wszystkie własne usuwalne negatywne efekty\n- kończy turę\n\nNa początku tury, jeżeli jednostka jest Przełamana, wychodzi z Przełamania i zyskuje [StudySignSinclair] (raz na walkę)\n- każda później użyta Umiejętność ma Niezniszczalne Monety


145. [AI · desc] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 -15 미만으로 내려가지 않음\n- 정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환 (턴당 1회)
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   limit: do 570 znaków
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below -15\n- At -15 SP, take Gloom damage from [Sinking] instead of losing SP\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies (once per turn)
   PL: W tej walce stosuje następujące efekty na Ricarda:\n- Maks. HP +25%, usunięcie jednego Progu Przełamania (25%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Uderzenia (od Umiejętności E.G.O zamiast tego +100%)</u></b></mark></color>\n- Poczytalność nie spada poniżej -15\n- przy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Przygnębienia\n- Minimalna i Maksymalna Szybkość Ricarda +1 za każdym razem, gdy ginie sojusznik ze Środkowego Palca z jego strony (każda maks. 3)\n- po użyciu „Wszyscy na zbiórkę” przywołuje 2 dodatkowych sojuszników (raz na turę)
