# Tożsamości, umiejętności i pasywki — wpisy wspólne oraz wydarzeniowe — Limbus Company

Pozostałe karty, umiejętności przemian, pasywki oraz kwestie głosowe nieprzypisane bezpośrednio do pojedynczej karty w StaticData.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-BossRaid
- plik gry: `Passives-BossRaid.json`

1. [Tożsamości i pasywki (wspólne / dodatkowe) [502101] — nazwa] 뱀은 머리부터 노려야 하거늘
   źródło: Passives-BossRaid.json :: dataList[id=502101].name
   limit: do 60 znaków
   EN: To fell a serpent, strike first at its head.
   PL: Węża trzeba brać od głowy
2. [Tożsamości i pasywki (wspólne / dodatkowe) [502101] — opis] 일정 턴 수 마다 살아있는 <color=#ff6000><mark color=#ff000040><b><u>흑수 - 사</color></mark></b></u> 아군 1명을 타겟으로 <color=#ff6000><mark color=#ff000040><b><u>‘뱀 잡을 준비 하시게’ 스킬을 사용함</color></mark></b></u>\n\n해당 턴 종료시 <color=#ff6000><mark color=#ff000040><b><u>지정한 흑수 - 사가 사망한 상태면</color></mark></b></u>, 취수야객이 [DrunkTeacher]을 1 얻음\n- 턴 시작시 자신의 [DrunkTeacher] 수치만큼 [DrunkTeaching]을 보유하지 않은 수감자에게 [DrunkTeaching] 부여\n\n<color=#ff6000><mark color=#ff000040><b><u>처치하지 못했으면, 다음 턴에 해당 흑수 - 사가 ‘뱀 휩쓸기’를 사용함</color></mark></b></u>\n- 턴 종료시 해당 흑수 - 사가 흐트러짐 상태면, 다음 턴 시작시 흐트러짐 해제\n\n체력이 60% 이하면, 페이즈 변경\n- 흐트러짐 상태면, 흐트러짐 해제\n- 1페이즈에서 얻은 [DrunkTeaching]은 페이즈가 변경되어도 유지됨
   źródło: Passives-BossRaid.json :: dataList[id=502101].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [DrunkTeacher], [DrunkTeaching]
   znaczenie tagów: [DrunkTeacher] = 스승 / Master of His Pupils; [DrunkTeaching] = 가르침대로 / True to the Teachings
   EN: Every few turns, <color=#ff6000><mark color=#ff000040><b><u>use the "Make Ready for the Snake Hunt!" Skill</u></b></mark></color> on 1 surviving <color=#ff6000><mark color=#ff000040><b><u>Heishou Pack - Si</u></b></mark></color> ally\n\nTurn End of the said turn: If the <color=#ff6000><mark color=#ff000040><b><u>targeted Heishou Pack - Si ally is defeated</u></b></mark></color>, Night Drifter gains 1 [DrunkTeacher]\n- Turn Start: Apply [DrunkTeaching] equal to this unit's [DrunkTeacher] to each Sinner that does not have [DrunkTeaching]\n\n<color=#ff6000><mark color=#ff000040><b><u>If the Heishou Pack - Si unit targeted by the Night Drifter is not defeated, the said unit uses the "Serpentine Sweep" Skill next turn</u></b></mark></color>\n- Turn End: If the said Heishou Pack - Si unit is Staggered, it recovers from Stagger at the next Turn Start\n\nAt 60% HP or less, enter a new Phase\n- If this unit is Staggered, recover from Stagger\n- [DrunkTeaching] gained in Phase 1 carries over to the next phase
   PL: Co określoną liczbę tur używa umiejętności <color=#ff6000><mark color=#ff000040><b><u>‘Szykuj się na łowy na węże’</color></mark></b></u> na celu: 1 żyjący sojusznik <color=#ff6000><mark color=#ff000040><b><u>Heishou - Si</color></mark></b></u>\n\nJeśli na koniec tej tury <color=#ff6000><mark color=#ff000040><b><u>wskazany Heishou - Si nie żyje</color></mark></b></u>, Nocny Wędrowiec zyskuje: [DrunkTeacher] 1\n- Na początku tury nakłada: [DrunkTeaching] na tylu Grzeszników bez efektu [DrunkTeaching], ile wynosi [DrunkTeacher]\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli nie został zabity, w następnej turze ten Heishou - Si używa ‘Wymiatania węży’</color></mark></b></u>\n- Jeśli na koniec tury ten Heishou - Si jest przełamany, na początku następnej przełamanie znika\n\nPrzy HP 60% lub mniej zmienia fazę\n- Jeśli jest przełamany, znosi przełamanie\n- [DrunkTeaching] zyskany w 1. fazie zostaje po zmianie fazy
3. [Tożsamości i pasywki (wspólne / dodatkowe) [502101] — tekst klimatyczny] 수업이 아니라고 그새 해이해졌는가?
   źródło: Passives-BossRaid.json :: dataList[id=502101].flavor
   limit: do 120 znaków
   EN: Is it hard to recall your training outside our lessons?
   PL: Skoro to nie lekcja, już się rozleniwiłeś?
4. [Tożsamości i pasywki (wspólne / dodatkowe) [502102] — nazwa] 혈적성하(血滴成河)
   źródło: Passives-BossRaid.json :: dataList[id=502102].name
   limit: do 40 znaków
   EN: River of Blooddrops (血滴成河)
   PL: Z kropel krwi rzeka
5. [Tożsamości i pasywki (wspólne / dodatkowe) [502102] — opis] 턴 종료 시 [Laceration]이 10 이상인 수감자가 한 명이라도 있을 경우 아래 효과 발동\n- [Laceration]을 가지고 있는 수감자에게 [Laceration] 위력 5씩 소모해서 [DrunkBlood] 1 부여\n(수감자당 턴당 3회, 대상의 [DrunkBlood]이 최댓값이면 발동하지 않음, [Laceration] 위력을 많이 보유한 순으로 적용)
   źródło: Passives-BossRaid.json :: dataList[id=502102].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DrunkBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Turn End: Activates if at least 1 Sinner has 10+ [Laceration] \n\n- For each Sinner that has [Laceration], consume 5 of their [Laceration] Potency to inflict 1 [DrunkBlood] on the said Sinner (3 times per turn per Sinner; does not activate for Sinners that have max [DrunkBlood]; apply in descending order of [Laceration] Potency)
   PL: Po zakończeniu tury, jeśli co najmniej jeden Grzesznik ma [Laceration] co najmniej 10, działa poniższy efekt\n- Zużywa po 5 pkt mocy [Laceration] Grzeszników z tym efektem i nakłada: [DrunkBlood] 1\n(3 razy na turę na Grzesznika; nie działa, gdy [DrunkBlood] celu ma maks. wartość; najpierw u tych z największą mocą [Laceration])
6. [Tożsamości i pasywki (wspólne / dodatkowe) [502103] — nazwa] 취수야객 - 전 동부십검
   źródło: Passives-BossRaid.json :: dataList[id=502103].name
   limit: do 90 znaków
   EN: Night Drifter of the Drunken Palm - Former Ten Blades of the East
   PL: Nocny Wędrowiec Pijanej Dłoni - dawniej jedno z Dziesięciu Ostrzy Wschodu
7. [Tożsamości i pasywki (wspólne / dodatkowe) [502103] — opis] [Combustion], [Laceration], [Vibration], [Sinking]으로 받는 피해량 -30%\n\n정신력이 -15미만으로 감소하지 않음\n\n패닉 변경 불가 효과가 적용되며, 턴 종료시 정신력이 -15면 정신력이 45로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=502103].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], and [Sinking]\n\nSP does not drop below -15\n\nGain the Fixed Panic attribute\nTurn End: At -15 SP, raise SP to 45
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Sinking] -30%\n\nPoczytalność nie spada poniżej -15\n\nDziała efekt Stałej paniki, a jeśli na koniec tury Poczytalność wynosi -15, zmienia się na 45
8. [Tożsamości i pasywki (wspólne / dodatkowe) [502104] — nazwa] 사영전투
   źródło: Passives-BossRaid.json :: dataList[id=502104].name
   limit: do 40 znaków
   EN: Reflectrial
   PL: Bój odbić
9. [Tożsamości i pasywki (wspólne / dodatkowe) [502104] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)
   źródło: Passives-BossRaid.json :: dataList[id=502104].desc
   limit: do 160 znaków
   EN: At 10+ Clashes against the same target, randomly gain or lose Clash Power by (current Clash Count / 10) (rounded down)
   PL: Gdy liczba starć z tym samym celem osiągnie co najmniej 10, siła starcia losowo rośnie lub maleje o (liczba starć/10) (z zaokrągleniem w dół)
10. [Tożsamości i pasywki (wspólne / dodatkowe) [502201] — nazwa] 기회포착
   źródło: Passives-BossRaid.json :: dataList[id=502201].name
   limit: do 40 znaków
   EN: Coiling in Wait
   PL: Chwytanie okazji
11. [Tożsamości i pasywki (wspólne / dodatkowe) [502201] — opis] 체력이 가장 적은 수감자 우선 타겟팅 (동률일 경우, 속도가 높은 대상 우선 타겟팅)\n\n취수야객의 <color=#ff6000><mark color=#ff000040><b><u>‘뱀 잡을 준비 하시게’ 스킬에 타겟이 된 다음 턴에</color></mark></b></u> 수감자에게 ‘뱀 휩쓸기’을 사용함
   źródło: Passives-BossRaid.json :: dataList[id=502201].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Prioritizes the Sinner with the lowest HP (if HP is equal among Sinners, prioritizes the Sinner with the fastest Speed)\n\n<color=#ff6000><mark color=#ff000040><b><u>The target of the Night Drifter's "Make Ready for the Snake Hunt!" Skill</color></mark></b></u> uses "Serpentine Sweep" on Sinners <color=#ff6000><mark color=#ff000040><b><u>next turn</color></mark></b></u>
   PL: Na cel wybiera najpierw Grzesznika z najniższym HP (przy remisie szybszego)\n\nW turze po tym, jak Grzesznik staje się <color=#ff6000><mark color=#ff000040><b><u>celem umiejętności ‘Szykuj się na łowy na węże’</color></mark></b></u> Nocnego Wędrowca, używa na nim ‘Wymiatania węży’
12. [Tożsamości i pasywki (wspólne / dodatkowe) [502201] — tekst klimatyczny] 뱀은 때를 노린다. 그때가 오기 전에 목을 쳐야 한다.
   źródło: Passives-BossRaid.json :: dataList[id=502201].flavor
   limit: do 140 znaków
   EN: The snake lies in wait for the opportunity to strike. One must sever its head before the moment arrives.
   PL: Wąż czeka na swoją chwilę. Trzeba mu ściąć łeb, nim nadejdzie.
13. [Tożsamości i pasywki (wspólne / dodatkowe) [502202] — nazwa] 흑수
   źródło: Passives-BossRaid.json :: dataList[id=502202].name
   limit: do 40 znaków
   EN: Heishou
   PL: Heishou
14. [Tożsamości i pasywki (wspólne / dodatkowe) [502202] — opis] [Combustion], [Laceration], [Vibration], [Sinking]으로 받는 피해량 -30%\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료시 패닉 상태면 정신력이 0으로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=502202].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Sinking], [PanicChangeLock]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], and [Sinking]\n\nGain the [PanicChangeLock] attribute\nTurn End: If this unit is in Panic, reset SP to 0
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Sinking] -30%\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 0
15. [Tożsamości i pasywki (wspólne / dodatkowe) [502301] — nazwa] 혈적성하(血滴成河)
   źródło: Passives-BossRaid.json :: dataList[id=502301].name
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Tożsamości i pasywki (wspólne / dodatkowe) [502301] — opis] 턴 종료 시 [Laceration]이 10 이상인 수감자가 한 명이라도 있을 경우 아래 효과 발동\n- [Laceration]을 가지고 있는 수감자에게 [Laceration] 위력 5씩 소모해서 [DrunkBlood] 1 부여 (수감자당 턴당 3회, 대상의 [DrunkBlood]이 최댓값이면 발동하지 않음, [Laceration] 위력을 많이 보유한 순으로 적용)
   źródło: Passives-BossRaid.json :: dataList[id=502301].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DrunkBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Turn End: Activates if at least 1 Sinner has 10+ [Laceration] \n\n- For each Sinner that has [Laceration], consume 5 of their [Laceration] Potency to inflict 1 [DrunkBlood] on the said Sinner (3 times per turn per Sinner; does not activate for Sinners that have max [DrunkBlood]; apply in descending order of [Laceration] Potency)
   PL: Po zakończeniu tury, jeśli co najmniej jeden Grzesznik ma [Laceration] co najmniej 10, działa poniższy efekt\n- Zużywa po 5 pkt mocy [Laceration] Grzeszników z tym efektem i nakłada: [DrunkBlood] 1 (3 razy na turę na Grzesznika; nie działa, gdy [DrunkBlood] celu ma maks. wartość; najpierw u tych z największą mocą [Laceration])
17. [Tożsamości i pasywki (wspólne / dodatkowe) [502302] — nazwa] 취수야객 - 전 동부십검
   źródło: Passives-BossRaid.json :: dataList[id=502302].name
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Tożsamości i pasywki (wspólne / dodatkowe) [502302] — opis] [Combustion], [Laceration], [Vibration], [Sinking]으로 받는 피해량 -30%\n\n정신력이 -15미만으로 감소하지 않음\n\n패닉 변경 불가 효과가 적용되며, 턴 종료시 정신력이 -15면 정신력이 45로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=502302].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Tożsamości i pasywki (wspólne / dodatkowe) [502303] — nazwa] 사영전투
   źródło: Passives-BossRaid.json :: dataList[id=502303].name
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Tożsamości i pasywki (wspólne / dodatkowe) [502303] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)
   źródło: Passives-BossRaid.json :: dataList[id=502303].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Tożsamości i pasywki (wspólne / dodatkowe) [502304] — nazwa] 맛난 술
   źródło: Passives-BossRaid.json :: dataList[id=502304].name
   limit: do 40 znaków
   EN: A Fine Gourd of Wine
   PL: Smaczny trunek
22. [Tożsamości i pasywki (wspólne / dodatkowe) [502304] — opis] 턴 시작 시 자신의 [SipOfAlcoholJin]이 최댓값이면, [SipOfAlcoholJin] 3 소모하고 [DrunkAwakeningHard]을 획득하고 <color=#ff6000><mark color=#ff000040><b><u>자신의 잃은 체력 10%당 정신력 10 회복</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=502304].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [SipOfAlcoholJin], [DrunkAwakeningHard]
   znaczenie tagów: [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkAwakeningHard] = 정신 각성 / Mental Awakening
   EN: Turn Start: At max [SipOfAlcoholJin], consume 3 [SipOfAlcoholJin] to gain [DrunkAwakeningHard] and <color=#ff6000><mark color=#ff000040><b><u>heal 10 SP for every 10% missing HP on self</u></b></mark></color>
   PL: Jeśli na początku tury [SipOfAlcoholJin] ma maks. wartość, zużywa: [SipOfAlcoholJin] 3, zyskuje: [DrunkAwakeningHard] i <color=#ff6000><mark color=#ff000040><b><u>odzyskuje 10 pkt Poczytalności za każde 10% utraconego HP</color></mark></b></u>
23. [Tożsamości i pasywki (wspólne / dodatkowe) [502305] — nazwa] 취수낭랑[醉睡浪浪]
   źródło: Passives-BossRaid.json :: dataList[id=502305].name
   limit: do 60 znaków
   EN: Plastered Sleep, Unrestrained Ripples [醉睡浪浪]
   PL: Pijacki sen, rozkołysane fale
24. [Tożsamości i pasywki (wspólne / dodatkowe) [502305] — opis] 페이즈 변경 및 스테이지 시작시, 정신력을 30까지 회복하고 <color=#ff6000><mark color=#ff000040><b><u>‘취고(醉靠)’ 스킬을 장착함</color></mark></b></u>\n\n[DrunkShieldTurn]가 0이면, <color=#ff6000><mark color=#ff000040><b><u>‘취고(醉靠)’ 스킬을 장착함</color></mark></b></u>\n- 해당 스킬을 사용한 <color=#ff6000><mark color=#ff000040><b><u>다음 턴 종료시까지 보호막이 유지</color></mark></b></u>된 후 해당 턴 종료시 보호막이 남아있을 경우 <color=#ff6000><mark color=#ff000040><b><u>[DrunkIntoxication] 1 얻고 보호막이 제거됨</color></mark></b></u>\n- 해당 스킬로 얻은 <color=#ff6000><mark color=#ff000040><b><u>보호막이 전부 파괴</color></mark></b></u>되었으면, <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [Vulnerable]을 2 얻고 해당 턴을 종료함</color></mark></b></u>\n\n보호막이 제거되었으면, 다음 턴에 [DrunkShieldTurn] 3, [DrunkEmpty] 1을 얻음\n\n[DrunkEmpty]를 얻은 턴 종료시, [DrunkEmpty]를 제거 하고, <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 속도가 1로 고정되며 ‘진 - 진진종참’을 가시춘에게 우선 사용함</color></mark></b></u>\n- 해당 스킬의 타겟이 <color=#ff6000><mark color=#ff000040><b><u>가시춘이면, 타겟 변경이 불가함</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=502305].desc
   limit: do 1030 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [DrunkShieldTurn], [DrunkIntoxication], [Vulnerable], [DrunkEmpty]
   znaczenie tagów: [DrunkShieldTurn] = 호운[護雲] / Warding Nimbus [護雲]; [DrunkIntoxication] = 취운[醉雲] / Drunken Nimbus [醉雲]; [Vulnerable] = 취약 / Fragile; [DrunkEmpty] = 무념 / Emptiness of Mind
   EN: Encounter Start & Phase Transition: Heal to 30 SP and <color=#ff6000><mark color=#ff000040><b><u>equip the "Intoxicated Leaning (醉靠)" Skill</color></mark></b></u>\n\nAt 0 [DrunkShieldTurn], <color=#ff6000><mark color=#ff000040><b><u>equip the "Intoxicated Leaning (醉靠)" Skill</color></mark></b></u>\n- The Shield from this Skill <color=#ff6000><mark color=#ff000040><b><u>lasts until the next Turn End after this Skill is used</color></mark></b></u>. If Shield remains at the next Turn End, <color=#ff6000><mark color=#ff000040><b><u>this unit gains 1 [DrunkIntoxication] and Shield is removed</color></mark></b></u>\n- If the Shield from this Skill is <color=#ff6000><mark color=#ff000040><b><u>fully broken</color></mark></b></u>, <color=#ff6000><mark color=#ff000040><b><u>end the turn and this unit gains 2 [Vulnerable] next turn</color></mark></b></u>\n\nIf Shield is removed or broken, this unit gains 3 [DrunkShieldTurn] and 1 [DrunkEmpty] next turn\n\nTurn End of the turn this unit gains [DrunkEmpty]: Remove [DrunkEmpty]; then, next turn, <color=#ff6000><mark color=#ff000040><b><u>fix this unit's Speed at 1, and prioritize Jia Xichun as the target of "Ultimate True Decapitation Deathblow"</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>If this Skill targets Jia Xichun, target cannot be redirected</color></mark></b></u>
   PL: Przy zmianie fazy i na początku etapu odzyskuje Poczytalność do 30 i <color=#ff6000><mark color=#ff000040><b><u>zakłada umiejętność ‘Pijackie oparcie’</color></mark></b></u>\n\nJeśli [DrunkShieldTurn] wynosi 0, <color=#ff6000><mark color=#ff000040><b><u>zakłada umiejętność ‘Pijackie oparcie’</color></mark></b></u>\n- Po jej użyciu <color=#ff6000><mark color=#ff000040><b><u>Tarcza utrzymuje się do końca następnej tury</color></mark></b></u>; jeśli wtedy zostanie, <color=#ff6000><mark color=#ff000040><b><u>zyskuje: [DrunkIntoxication] 1, a Tarcza znika</color></mark></b></u>\n- Jeśli <color=#ff6000><mark color=#ff000040><b><u>cała Tarcza</color></mark></b></u> z tej umiejętności zostanie zniszczona, <color=#ff6000><mark color=#ff000040><b><u>w następnej turze zyskuje: [Vulnerable] 2 i kończy tę turę</color></mark></b></u>\n\nPo usunięciu Tarczy w następnej turze zyskuje: [DrunkShieldTurn] 3, [DrunkEmpty] 1\n\nNa koniec tury, w której zyskał [DrunkEmpty], usuwa [DrunkEmpty], a <color=#ff6000><mark color=#ff000040><b><u>w następnej turze ma szybkość ustaloną na 1 i najpierw używa ‘Prawda - Ostateczne ścięcie’ na Jia Xichun</color></mark></b></u>\n- Jeśli celem tej umiejętności jest <color=#ff6000><mark color=#ff000040><b><u>Jia Xichun, nie można go zmienić</color></mark></b></u>
25. [Tożsamości i pasywki (wspólne / dodatkowe) [502305] — tekst klimatyczny] 급히 지은 이름치고는 운치가 있구나.
   źródło: Passives-BossRaid.json :: dataList[id=502305].flavor
   limit: do 120 znaków
   EN: *swig* There is a certain poetry to it, for a name plucked from the air!
   PL: Jak na imię wymyślone naprędce, ma swój urok.
26. [Tożsamości i pasywki (wspólne / dodatkowe) [40004401] — nazwa] 가주
   źródło: Passives-BossRaid.json :: dataList[id=40004401].name
   limit: do 40 znaków
   EN: The Family Hierarch
   PL: Głowa rodu
27. [Tożsamości i pasywki (wspólne / dodatkowe) [40004401] — opis] 정신력이 45로 고정됨\n\n<color=#ff6000><mark color=#ff000040><b><u>특정 패턴을 제외하고 취수야객의 타겟이 되지 않음</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=40004401].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: This unit's SP is fixed at 45\n\n<color=#ff6000><mark color=#ff000040><b><u>The Night Drifter does not target this unit except during certain patterns</u></b></mark></color>
   PL: Poczytalność ustalona na 45\n\n<color=#ff6000><mark color=#ff000040><b><u>Poza określonymi wzorcami nie staje się celem Nocnego Wędrowca</color></mark></b></u>
28. [Tożsamości i pasywki (wspólne / dodatkowe) [40004401] — tekst klimatyczny] 사람을 이끄는 자들은 제각각의 방식으로 사람을 이끕니다. 누군가는 정으로 작은 무리를 이끌고, 누군가는 정신적 신념 아래 이끌고, 누군가는 종교적 믿음으로 이끌겠지요. 그중에서도 누구보다 많은 것을 짊어지고, 정치로 치세를 펼치고자 하는 이를 다스리는 자라 하니, 가주를 다스리는 자라 일컫는 것입니다.
   źródło: Passives-BossRaid.json :: dataList[id=40004401].flavor
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Listen well to this final word of advice, my pupil—my Lady Hierarch. Leaders of men come in many forms. Some lead but a small band with the bond of camaraderie. Others rally people around a common ideal or a creed. Others still bring their followers together through faith and religion.\n\nThen there are those who must shoulder more than anyone else. These are leaders who seek to bring order through the art of statecraft, as rulers of the land. Thus you must remember that as Family Hierarch, you shall be counted among those who rule.
   PL: Ci, którzy prowadzą ludzi, czynią to każdy na swój sposób. Jeden wiedzie małą gromadkę sercem, drugi ideą, inny wiarą. Spośród nich tego, kto dźwiga więcej niż ktokolwiek i chce polityką zaprowadzić ład, zwie się władającym: o nim mówi się, że włada jako głowa rodu.
29. [Tożsamości i pasywki (wspólne / dodatkowe) [40004402] — nazwa] 취수낭랑-춘[醉睡浪浪-春]
   źródło: Passives-BossRaid.json :: dataList[id=40004402].name
   limit: do 80 znaków
   EN: Plastered Sleep, Unrestrained Ripples - Spring [醉睡浪浪-春]
   PL: Pijacki sen, rozkołysane fale - Wiosna
30. [Tożsamości i pasywki (wspólne / dodatkowe) [40004402] — opis] 스테이지 첫 등장시, 속도 최솟값, 최댓값이 15 증가하고, <color=#ff6000><mark color=#ff000040><b><u>‘조기’</color></mark></b></u>를 추가로 장착함\n\n취수야객이 <color=#ff6000><mark color=#ff000040><b><u>보호막</color></mark></b></u> 획득 스킬을 장착했거나 취수야객에게 <color=#ff6000><mark color=#ff000040><b><u>보호막</color></mark></b></u>이 있으면 <color=#ff6000><mark color=#ff000040><b><u>‘파훼’</color></mark></b></u>를 장착함\n\n취수야객이 <color=#ff6000><mark color=#ff000040><b><u>진 - 진진종참 장착 시</color></mark></b></u> 속도가 1로 고정되고 <color=#ff6000><mark color=#ff000040><b><u>‘취수낭랑’</color></mark></b></u>을 장착함
   źródło: Passives-BossRaid.json :: dataList[id=40004402].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Upon entering the Encounter for the first time, this unit gains Min and Max Speed +15, and equips <color=#ff6000><mark color=#ff000040><b><u>the "Equilibrium of Breaths" Skill</color></mark></b></u> additionally\n\nIf the Night Drifter has equipped a Skill that gains <color=#ff6000><mark color=#ff000040><b><u>Shield</color></mark></b></u>, or if the Night Drifter already has <color=#ff6000><mark color=#ff000040><b><u>Shield</color></mark></b></u>, equip <color=#ff6000><mark color=#ff000040><b><u>the "Formbreaker" Skill</color></mark></b></u>\n\nIf the Night Drifter <color=#ff6000><mark color=#ff000040><b><u>equips "Ultimate True Decapitation Deathblow"</color></mark></b></u>, fix this unit's Speed to 1, and equip <color=#ff6000><mark color=#ff000040><b><u>"Plastered Sleep, Unrestrained Ripples"</color></mark></b></u>
   PL: Przy pierwszym pojawieniu się na etapie minimalna i maksymalna szybkość +15 i dodatkowo zakłada <color=#ff6000><mark color=#ff000040><b><u>‘Wyrównanie oddechu’</color></mark></b></u>\n\nJeśli Nocny Wędrowiec założył umiejętność dającą <color=#ff6000><mark color=#ff000040><b><u>Tarczę</color></mark></b></u> lub ma <color=#ff6000><mark color=#ff000040><b><u>Tarczę</color></mark></b></u>, zakłada <color=#ff6000><mark color=#ff000040><b><u>‘Rozbicie formy’</color></mark></b></u>\n\nGdy Nocny Wędrowiec <color=#ff6000><mark color=#ff000040><b><u>zakłada ‘Prawda - Ostateczne ścięcie’</color></mark></b></u>, ma szybkość ustaloną na 1 i zakłada <color=#ff6000><mark color=#ff000040><b><u>‘Pijacki sen, rozkołysane fale’</color></mark></b></u>
