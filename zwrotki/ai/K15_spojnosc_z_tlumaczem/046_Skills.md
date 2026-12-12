# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 204

1. [AI · desc] [SupportProtect] 전용 스킬\n[DefeatDuel] [Vulnerable] 5 얻음\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] 자신이 살아있다면, 수셰프가 자신에게 '재료를 얻는 거예요' 사용</u></b></mark></color>\n(수셰프가 흐트러짐 상태이면, 발동하지 않음)
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=147505].levelList[level=1].desc
   EN: [SupportProtect] exclusive Skill\n[DefeatDuel] Gain 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] If this unit is alive, Sous Chef uses "I'm collecting ingredients, you hear?" on self</u></b></mark></color>\n(Does not trigger if Sous Chef is Staggered)
   PL: Umiejętność wyłącznie dla [SupportProtect]\n[DefeatDuel] zyskuje 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] jeżeli ta jednostka żyje, Sous Chef używa „Zbieram składniki, słyszysz?” na tej jednostce</u></b></mark></color>\n(nie uruchamia się, jeżeli Sous Chef jest w stanie Przełamania)

2. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +1 (최대 4)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, 합 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +1 for every Candle of Retribution on the field</u></b></mark></color> (max 4)\n- At 10+ [ChargeNoir] Count, Clash Power +1\n[WhenUse] Gain +3 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +1 za każdą 1 Świecznik Kary na polu</u></b></mark></color> (maks. 4)\n- przy 10+ Licznika [ChargeNoir] Moc Starcia +1\n[WhenUse] zyskuje 3 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

3. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 5 소모하여 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field</u></b></mark></color> (max 8)\n- At 15+ [ChargeNoir] Count, consume 5 [ChargeNoir] Count to gain Final Power +2\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecznik Kary na polu</u></b></mark></color> (maks. 8)\n- przy 15+ Licznika [ChargeNoir] zużywa 5 Licznika [ChargeNoir], aby zyskać Moc Końcową +2\n[WhenUse] zyskuje 5 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

4. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수만큼 공격 가중치 증가 (최대 2)</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +50%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 코인 위력 +1\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Gain +(# of Candle of Retribution on the field) Atk Weight (max 2)</u></b></mark></color>\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +50% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +1\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>zyskuje Wagę Ataku równą liczbie Świec Kary na polu (maks. 2)</u></b></mark></color>\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +50% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecznik Kary na polu (maks. 8)</u></b></mark></color>\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Monety +1\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

5. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 형벌 촛대 수만큼 공격 가중치 증가 (최대 4)\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -3\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 최종 위력 +1, 코인 위력 +1\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] Gain +(# of Candle of Retribution on the field) Atk Weight (max 4)\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -3\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +1 and Coin Power +1\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] zyskuje Wagę Ataku równą liczbie Świec Kary na polu (maks. 4)\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecznik Kary na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Świec Kary, Moc Starcia -3\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Końcową +1 i Moc Monety +1\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

6. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -5\n- 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- If the main target has <color=#ff6000><mark=#ff000040><b><u>1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -5\n- If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecznik Kary na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Świec Kary, Moc Starcia -5\n- jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

7. [AI · desc] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n르루주 고위 스태프를 타겟으로 지정\n\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 최대 10 소모하고 가중치 +2
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTargets Le Rouge Senior Staff\n\n[WhenUse] At 10+ [ChargeRouge] Count, consume up to 10 [ChargeRouge] Count and gain +2 Atk Weight
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\npriorytet: Starszy personel Le Rouge\n\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa do 10 Licznika [ChargeRouge] i zyskuje Wagę Ataku +2

8. [AI · desc] [EndCoin] '붉은 신의 뜯긴 살점'을 다음 턴에 '르루주 고위 스태프'로 부활 시킴
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151714].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Revive "Ripped Flesh of the Crimson God" as "Le Rouge Senior Staff" next turn
   PL: [EndCoin] ożywia w następnej turze „Wyrwane Ciało Szkarłatnego Boga” jako „Starszy personel Le Rouge”

9. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 1</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152301].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 1</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 1</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Pamiętam nasze rozmowy w kawiarni” na celu

10. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 2</color></mark></b></u>가 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152302].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 2</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 2</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Pamiętam nasze rozmowy w kawiarni” na celu

11. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 3 또는 E.G.O 스킬</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152303].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 3 or E.G.O Skills</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 3 lub Umiejętnością E.G.O</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Pamiętam nasze rozmowy w kawiarni” na celu

12. [AI · desc] [BeforeUse] 합을 지정한 대상이 <color=#ff6000><mark color=#ff000040><b><u>뫼르소가 아니거나 이 스킬로 일방 공격할 경우,</color></mark></b></u> ‘의도된 패턴대로 하지 않았잖아.’로 변경됨\n[DefeatDuel] 뫼르소의 [JeanneLogos]가 10 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152403].levelList[level=1].desc
   EN: [BeforeUse] When Clashing against targets <color=#ff6000><mark color=#ff000040><b><u>that are not Meursault, or if this Skill is used as an Unopposed Attack,</color></mark></b></u> change this Skill to "You went off-pattern."\n[DefeatDuel] Meursault gains 10 [JeanneLogos]
   PL: [BeforeUse] jeżeli cel wyznaczony do Starcia <color=#ff6000><mark color=#ff000040><b><u>nie jest Meursaultem albo ta Umiejętność wykonuje atak jednostronny,</u></b></mark></color> zmienia tę Umiejętność na „Nie trzymasz się zamierzonego wykroju.”\n[DefeatDuel] Meursault zyskuje 10 [JeanneLogos]

13. [AI · desc] 부정적인 효과가 적은 대상을 우선으로 지정\n[WhenUse] 대상에게 부정적인 효과가 없으면, 다음 턴에 '거친 애정표현'을 사용\n\n[WhenUse] 대상이 보유한 부정적 효과의 종류 수가 자신의 [FaintMemory] 보다 많으면, 다음 턴에 '서글픈 포옹'을 사용
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].desc
   EN: Prioritizes targets with the least number of negative effects\n[WhenUse] If the target does not have any negative effects, use 'Rough Expression of Love' next turn\n\n[WhenUse] If target has more negative effects than [FaintMemory] on self, use 'A Sad Embrace' next turn
   PL: priorytet: cele z najmniejszą liczbą negatywnych efektów\n[WhenUse] jeżeli cel nie ma żadnych negatywnych efektów, używa w następnej turze „Szorstka czułość”\n\n[WhenUse] jeżeli liczba typów negatywnych efektów celu przekracza [FaintMemory] tej jednostki, używa w następnej turze „Smutny uścisk”

14. [AI · desc] [CantDuel]\n[WhenUse] 다음 턴에 굳어진 꿈을 생성함
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Generate Coagulated Dream next turn
   PL: [CantDuel]\n[WhenUse] tworzy Skrzepły Sen w następnej turze

15. [AI · desc] [StartBattle] 무작위 수감자 1명에게 [ParryingResultUp] 1, [AttackDmgUp] 1 부여\n[StartBattle] 돈키호테와 굳어진 꿈에게 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841301].levelList[level=1].desc
   EN: [StartBattle] Apply 1 [ParryingResultUp] and 1 [AttackDmgUp] to a random Sinner\n[StartBattle] Inflict 1 [Vulnerable] against both Don Quixote and his Coagulated Dream
   PL: [StartBattle] nakłada 1 [ParryingResultUp] i 1 [AttackDmgUp] losowemu Grzesznikowi\n[StartBattle] nakłada 1 [Vulnerable] na Don Quixote i jego Skrzepły Sen

16. [AI · desc] [CanDuelGuard]\n[BeforeUse] [SupportProtect]가 2 이상이면, 흑수 묘 오의 - 운해현현으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 5% 당, 이 스킬의 방어 레벨이 1 증가 (최대 10)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=113307].levelList[level=1].desc
   EN: [CanDuelGuard]\n[BeforeUse] At 2+ [SupportProtect], activates 'Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation' instead\n[WhenUse] Gain 1 Defense Level for every 5% HP this unit cumulatively lost in this Encounter (max 10)\n[WhenUse] Cannot be Staggered by damage until this Skill ends
   PL: [CanDuelGuard]\n[BeforeUse] przy 2+ [SupportProtect], uruchamia zamiast tego „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”\n[WhenUse] zyskuje 1 Poziomu Obrony za każde 5% HP łącznie utracone przez jednostkę w tej walce (maks. 10)\n[WhenUse] do zakończenia tej Umiejętności nie może przejść w Przełamanie od obrażeń

17. [AI · desc] [WhenUse] 정신력 15 회복\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 기본 위력 +1\n[EndSkill] 현재 체력이 가장 낮은 항아리 1개가 대상에게 ‘뛰어드는 금 간 항아리’ 스킬 발동 (흐트러짐 무시)
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=115704].levelList[level=1].desc
   EN: [WhenUse] Heal 15 SP\n[WhenUse] If target has 3+ types of negative effects, Base Power +1\n[EndSkill] 1 Jar with the least current HP uses the Skill 'Leaping Cracked Jar' at the target (ignores Stagger)
   PL: [WhenUse] przywraca 15 SP\n[WhenUse] jeżeli cel ma 3+ typy negatywnych efektów, Moc Bazowa +1\n[EndSkill] 1 Słoik z najniższym aktualnym HP używa wobec celu Umiejętności „Skaczący pęknięty dzban” (ignoruje Przełamanie)

18. [AI · desc] 홍루 우선 공격\n[WhenUse] 보옥이 있으면, 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115203].levelList[level=1].desc
   EN: Prioritizes Hong Lu\n[WhenUse] When there is Baoyu, the Precious Jade, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 5 (sum of [Laceration] and [Burst] on target) (max 2)
   PL: priorytet: Hong Lu\n[WhenUse] gdy obecny jest Baoyu, Drogocenny Jadeit, zmienia wszystkie Monety tej Umiejętności w [SuperCoin]y\n[WhenUse] Moc Monety +1 za każde 5 (suma [Laceration] i [Burst] celu) (maks. 2)

19. [AI · desc] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 4 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].desc
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>4 [AttackDmgDown]</u></b></mark></color>
   PL: priorytet: Uczennica Serdecznego Palca - Albina\n[DefeatDuel] zyskuje <color=#ff6000><mark=#ff000040><b><u>4 [AttackDmgDown]</u></b></mark></color>

20. [AI · desc] 진 - 진진종참(眞-眞鎭終斬)의 피해량 + 20%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬) deals +20% damage
   PL: Prawda - Prawdziwe cięcie ostateczne zadaje +20% obrażeń

21. [AI · desc] [ComboSkill] : 쐐기 사무소 해결사 파멜라
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Pamela
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Pamela

22. [AI · desc] [ComboSkill] : 쐐기 사무소 해결사 파멜리
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Pameli
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Pameli

23. [AI · desc] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30%\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 <color=#ff6000><mark color=#ff000040><b><u>행동 가능한 쐐기 사무소 소속 아군 수만큼 공격 가중치 증가</color></mark></b></u> (최대 2)\n[EndSkill]\n- 자신의 [WalpuTenComboWedge] 25 소모\n- (사용하지 못한 코인 갯수 x 5)만큼 다음 턴에 [WalpuTenComboWedge] 얻음\n- 자신을 제외한 쐐기 사무소 소속 아군에게 다음 턴에 [PenetrateResultUp] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].desc
   EN: Deal +30% damage for every excess Atk Weight beyond the # of actual targets\n[WhenUse]\n- Gain +3 [Breath] Count\n- <color=#ff6000><mark color=#ff000040><b><u>Gain Atk Weight equal to the number of other non-immobilized "Wedge Office[TabExplain]" allies</color></mark></b></u> (max 2)\n[EndSkill]\n- Consume 25 [WalpuTenComboWedge] on self\n- Gain [WalpuTenComboWedge] next turn equal to (# of Coins that weren't used x 5)\n- Apply 1 [PenetrateResultUp] next turn to other "Wedge Office[TabExplain]" allies
   PL: zadaje +30% obrażeń za każdego celu ataku poniżej Wagi Ataku tej Umiejętności\n[WhenUse]\n- zwiększa Licznik [Breath] o 3\n- <color=#ff6000><mark color=#ff000040><b><u>zwiększa Wagę Ataku o liczbę pozostałych działających sojuszników Biura Klin</color></mark></b></u> (maks. 2)\n[EndSkill]\n- zużywa 25 [WalpuTenComboWedge] na sobie\n- zyskuje w następnej turze [WalpuTenComboWedge] równe (liczba niewykorzystanych monet x 5)\n- nakłada 1 [PenetrateResultUp] w następnej turze pozostałym sojusznikom Biura Klin

24. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 마지막 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Reuse the final Coin (once per Skill)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu) (maks. 3)\n[WhenUse] zyskuje 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pamela</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- ponownie używa ostatniej monety (1 raz na Umiejętność)

25. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage
   PL: [WhenUse] przy 6+ (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu), Moc Monet +1\n[WhenUse] zyskuje 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pamela</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- zadaje +30% obrażeń

26. [AI · desc] 대상의 [WalpuTenWedgeMarkSilver] 1당, 합 위력 +1 (최대 5)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 모든 코인이 [SuperCoin]이 됨\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%\n[EndSkill] 대상의 [WalpuTenWedgeMarkSilver] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].desc
   EN: Clash Power +1 for every [WalpuTenWedgeMarkSilver] on target (max 5)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Convert all Coins into [SuperCoin]s\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage\n[EndSkill] Consume all [WalpuTenWedgeMarkSilver] on target
   PL: Moc Starcia +1 za każde [WalpuTenWedgeMarkSilver] na celu (maks. 5)\n[WhenUse] przy 6+ (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu), Moc Monet +1\n[WhenUse] zyskuje 2 [Breath]\n[WhenUse] wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pamela</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- zadaje +30% obrażeń\n[EndSkill] zużywa wszystkie [WalpuTenWedgeMarkSilver] celu

27. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 4 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 마지막 코인 재사용 (스킬당 1회)\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow] 1당, 마지막 코인의 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158501].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 4 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Reuse the final Coin (once per Skill)\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)\n[BeforeAttack] The final Coin gains Final Power +1 for every [WalpuTenBattleFieldKnow] on self (max 2)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu) (maks. 3)\n[WhenUse] zyskuje 4 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pameli</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- ponownie używa ostatniej monety (1 raz na Umiejętność)\n[WinDuel] zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)\n[BeforeAttack] ostatnia moneta zyskuje Moc Końcowa +1 za każdy [WalpuTenBattleFieldKnow] na sobie (maks. 2)

28. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +40%\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow] 1당, 마지막 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +40% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n[BeforeAttack] The final Coin gains Final Power +1 for every [WalpuTenBattleFieldKnow] on self (max 4)
   PL: [WhenUse] przy 6+ (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu), Moc Monet +1\n[WhenUse] zyskuje 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pameli</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- zadaje +40% obrażeń\n[WinDuel] nakłada 2 [Vibration] na cel, po czym uruchamia [VibrationExplosion] i zmniejsza Licznik [Vibration] celu o 1\n[BeforeAttack] ostatnia moneta zyskuje Moc Końcowa +1 za każdy [WalpuTenBattleFieldKnow] na sobie (maks. 4)

29. [AI · desc] 대상의 [WalpuTenWedgeMarkGold] 1당, 합 위력 +1 (최대 5)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 모든 코인이 [SuperCoin]이 됨\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow]과 대상의 [WalpuTenWedgeMarkGold]의 합 1당, 마지막 코인의 최종 위력 +1 (최대 8)\n[EndSkill] 대상의 [WalpuTenWedgeMarkGold] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].desc
   EN: Clash Power +1 for every [WalpuTenWedgeMarkGold] on target (max 5)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Convert all Coins into [SuperCoin]s\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage\n[WinDuel] Inflict 4 [Vibration] on target, then trigger [VibrationExplosion]\n[BeforeAttack] The final Coin gains +([WalpuTenBattleFieldKnow] on self + [WalpuTenWedgeMarkGold] on target) Final Power (max 8)\n[EndSkill] Consume all [WalpuTenWedgeMarkGold] on target
   PL: Moc Starcia +1 za każde [WalpuTenWedgeMarkGold] na celu (maks. 5)\n[WhenUse] przy 6+ (suma Mocy [Breath] na sobie i Mocy [Vibration] na celu), Moc Monet +1\n[WhenUse] zyskuje 2 [Breath]\n[WhenUse] wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Biuro Klin[TabExplain] Fikser Pameli</color></mark></b></u> (1 raz na turę)\n- zyskuje 1 [WalpuTenBattleFieldKnow]\n- zadaje +30% obrażeń\n[WinDuel] nakłada 4 [Vibration] na cel, po czym uruchamia [VibrationExplosion]\n[BeforeAttack] ostatnia moneta zyskuje Moc Końcowa +([WalpuTenBattleFieldKnow] na sobie + [WalpuTenWedgeMarkGold] na celu) (maks. 8)\n[EndSkill] zużywa wszystkie [WalpuTenWedgeMarkGold] celu

30. [AI · desc] 살아있는 곧 피어날 꽃 1개 당 최종 위력 +5\n\n[EndSkill] 모든 곧 피어날 꽃 제거
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].desc
   EN: Gain +5 Final Power for each living Soon-to-bloom Flower\n\n[EndSkill] Remove all Soon-to-bloom Flowers
   PL: Moc Końcowa +5 za każdy żywy „Kwiat Bliski Rozkwitu”\n\n[EndSkill] usuwa wszystkie „Kwiaty, Które Wkrótce Zakwitną”

31. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] jeżeli jednostka zaatakowała Wróżkowe Wino, w następnej turze przywraca 10% HP i zyskuje 2 Wzrostu Mocy Ataku, 2 Pośpiechu i 2 Ochrony.

32. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wróżkowe Wino

33. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] jeżeli jednostka zaatakowała Wróżkowe Wino, w następnej turze przywraca 10% HP i zyskuje 2 Wzrostu Mocy Ataku, 2 Pośpiechu i 2 Ochrony.

34. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wróżkowe Wino

35. [AI · desc] 편성 순서가 가장 빠른 대상 우선 공격\n[WhenUse] 보옥이 있으면, 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].desc
   EN: Prioritizes the target with the earliest Deployment Order\n[WhenUse] When there is Baoyu, the Precious Jade, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 5 ([Laceration] + [Burst]) on target (max 2)
   PL: priorytet: cel z najwcześniejszą kolejnością rozmieszczenia\n[WhenUse] jeżeli jest Baoyu, Drogocenny Jadeit, wszystkie Monety tej Umiejętności stają się [SuperCoin]\n[WhenUse] Moc Monety +1 za każde 5 (suma [Laceration] i [Burst]) celu (maks. 2)

36. [AI · desc] [CantDuel]\n[WhenUse] 적에게 피해를 주지 않으며, 다음 턴에 굳어진 꿈을 생성함\n[WhenUse] [RegainedStrength] 5당 부여하는 [Laceration] 횟수 1증가 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Does not deal any damage against enemies; generate Coagulated Dream units next turn\n[WhenUse] For every 5 [RegainedStrength], inflict +1 more [Laceration] Count (max 2)
   PL: [CantDuel]\n[WhenUse] nie zadaje wrogom żadnych obrażeń; tworzy jednostki „Skrzepły Sen” w następnej turze\n[WhenUse] za każde 5 [RegainedStrength] nakłada o 1 więcej Licznika [Laceration] (maks. 2)

37. [AI · desc] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139101].levelList[level=1].desc ; dataList[id=139102].levelList[level=1].desc
   EN: [WhenUse] Clash Power +1 for every other surviving Doomsday Clay Doll
   PL: [WhenUse] Moc Starcia +1 za każdą inną żywą Glinianą Lalkę Zagłady

38. [AI · desc] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139201].levelList[level=1].desc ; dataList[id=139202].levelList[level=1].desc ; dataList[id=139203].levelList[level=1].desc
   EN: [WhenUse] Clash Power +2 for every other surviving Doomsday Clay Doll
   PL: [WhenUse] Moc Starcia +2 za każdą inną żywą Glinianą Lalkę Zagłady

39. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 얻음.
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this unit attacked Fairy Wine, apply the following effects next turn:\n- Heal 10% HP\n- Gain 2 [Enhancement]\n- Gain 2 [Agility]\n- Gain 2 [Protection]
   PL: [OnSucceedAttack] jeżeli ta jednostka zaatakowała Wróżkowe Wino, w następnej turze stosuje następujące efekty:\n- przywraca 10% HP\n- zyskuje 2 [Enhancement]\n- zyskuje 2 [Agility]\n- zyskuje 2 [Protection]

40. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wróżkowe Wino

41. [AI · desc] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 8 얻음</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].desc
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>8 [AttackDmgDown]</u></b></mark></color>
   PL: priorytet: Uczennica Serdecznego Palca - Albina\n[DefeatDuel] zyskuje <color=#ff6000><mark=#ff000040><b><u>8 [AttackDmgDown]</u></b></mark></color>

42. [AI · desc] [WhenUse] [Charge] 횟수 전부 소모\n[DefeatDuel] 다음 턴에 마을 주민의 심장 노출
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951904].levelList[level=1].desc
   EN: [WhenUse] Consume all [Charge] count\n[DefeatDuel] Expose Heart of the Townsfolk next turn
   PL: [WhenUse] zużywa wszystkie Liczniki [Charge]\n[DefeatDuel] odsłania Serce Mieszkańców Miasteczka w następnej turze

43. [AI · desc] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 70%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].desc
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 70% HP
   PL: [StartBattle] przywołuje Wróżkowe Wino w następnej turze\n[DefeatDuel] Wróżkowe Wino zostaje przywołane z 70% HP

44. [AI · desc] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 50%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].desc
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 50% HP
   PL: [StartBattle] przywołuje Wróżkowe Wino w następnej turze\n[DefeatDuel] Wróżkowe Wino zostaje przywołane z 50% HP

45. [AI · desc] [OnSucceedAttack] 다음 턴에 시간 대여 3 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain 3 Borrowed Time next turn
   PL: [OnSucceedAttack] zyskuje 3 Pożyczony czas w następnej turze

46. [AI · desc] [OnSucceedAttack] <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">시간 대여</color></link></u>당 피해량 +20%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Deal +20% damage for every <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Borrowed Time</color></link></u>
   PL: [OnSucceedAttack] zadaje +20% obrażeń za każdy <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Pożyczony czas</link></u></color>

47. [AI · desc] <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">시간 대여</color></link></u>당 스킬 위력 +1\n[DefeatDuel] 자신의 충전 횟수 3 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].desc
   EN: Skill Power +1 for every <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Borrowed Time</color></link></u>\n[DefeatDuel] Spend 3 Charge Count
   PL: Moc Umiejętności +1 za każdy <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Pożyczony czas</link></u></color>\n[DefeatDuel] zużywa 3 Liczniki Ładowania

48. [AI · desc] [StartBattle] 다음 턴에 굴절된 요정주 소환\n[DefeatDuel] 굴절된 요정주 체력 50%로 소환됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].desc
   EN: [StartBattle] Summon Refracted Fairy Wine next turn\n[DefeatDuel] Refracted Fairy Wine summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przywołuje Załamane Wróżkowe Wino w następnej turze\n[DefeatDuel] Załamane Wróżkowe Wino zostaje przywołane z 50% HP\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

49. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze

50. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze

51. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze

52. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada [Combustion] w liczbie równej liczbie Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze

53. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, Inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada [Combustion] i Licznik [Combustion] w liczbie równej liczbie Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze

54. [AI · desc] (이번 턴에 홍염나방이 사용할 분노 스킬 수 * 2)만큼 합 위력이 증가\n[WhenUse] 모든 적에게 (홍염나방이 사용할 분노 스킬 수 * 2)만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].desc
   EN: Gain Clash Power equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2)\n[WhenUse] Inflict (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2) [Combustion] to all enemies
   PL: zyskuje Moc Starcia równą (liczba Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze x2)\n[WhenUse] nakłada (liczba Umiejętności Gniewu, których Ćma Płomiennego Kwiatu użyje w tej turze x2) [Combustion] wszystkim wrogom

55. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>일방 공격이거나 합 패배 시, 피해량 +300%</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>대상에게 [ResultReduction]가 있으면, 합 위력 +20</u></b></mark></color>\n[WinDuel] 공격 대상의 수비 스킬을 발동시키지 않음\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘네가 이겼어’ 사용함
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955605].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this Skill is an Unopposed Attack, or if this Skill loses a Clash, deal +300% damage</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>If target has [ResultReduction], Clash Power +20</u></b></mark></color>\n[WinDuel] This Skill does not trigger the target's Defense Skill\n[WinDuel] End this Skill and use "You Win..." on the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli to atak bez kontr lub ta Umiejętność przegrywa Starcie, zadaje +300% obrażeń</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [ResultReduction], Moc Starcia +20</u></b></mark></color>\n[WinDuel] ta Umiejętność nie aktywuje Umiejętności obronnej celu\n[WinDuel] kończy tę Umiejętność i używa na celu „Wygrałeś…"

56. [AI · desc] 최대 위력이 가장 높은 스킬 슬롯을 우선 지정함\n[WhenUse] 이 스킬 종료 시까지\n- 자신의 [Breath] 1당, 공격으로 받는 피해량 -2% (최소 -80%)\n- 자신의 [Breath] 1당, 합 위력 -1 (최소 -30)\n- 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 ‘골단’ 사용\n[EndBattle] 다음 턴까지 ‘육참’ 사용 불가능
   źródło: Skills_Assist-exme.json :: dataList[id=40004004].levelList[level=1].desc
   EN: Targets the Skill Slot that has the highest max Power\n[WhenUse] Until this Skill ends:\n- Take -2% damage from Attacks for every [Breath] on self (min -80%)\n- Clash Power -1 for every [Breath] on self (min -30)\n- Cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Use "To Claim Their Bones" after being hit\n[EndBattle] Cannot use "Yield My Flesh" until next turn
   PL: celuje w Slot Umiejętności z najwyższą maksymalną Mocą\n[WhenUse] do końca tej Umiejętności:\n- otrzymuje o 2% mniej obrażeń z Ataków za każde 1 [Breath] tej jednostki (min. -80%)\n- Moc Starcia -1 za każde 1 [Breath] tej jednostki (min. -30)\n- nie przechodzi w Przełamanie od otrzymywanych obrażeń\n[WinDuel] zyskuje 5 [Breath]\n[DefeatDuel] po otrzymaniu trafienia używa „Zmiażdżyć kości”\n[EndBattle] do następnej tury nie może użyć „Oddam Ciało”

57. [AI · desc] [CantDuel]\n코인 효과로만 피해를 줌\n마음을 부수는 검, 마음을 찢는 검, 마음을 꿰뚫는 검에게 피해를 주지 않음\n[WornOutKnight]가 있는 체력 600 이하의 적 적중시 턴 종료\n[EndBattle] [UsedTooMuchPower] 얻음
   źródło: Skills_Assist-walpu6.json :: dataList[id=40000307].levelList[level=1].desc
   EN: [CantDuel]\nDeals damage only with Coin effects\nDoes not deal damage against Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword\nEnds Turn when hitting enemies that has [WornOutKnight] and 600- HP\n[EndBattle] Gain [UsedTooMuchPower]
   PL: [CantDuel]\nzadaje obrażenia wyłącznie efektami Monet\nnie zadaje obrażeń Mieczowi Kruszącemu Serca, Mieczowi Rozdzierającemu Serca ani Mieczowi Przebijającemu Serce\nkończy turę po trafieniu wroga z [WornOutKnight] i HP 600 lub mniej\n[EndBattle] zyskuje [UsedTooMuchPower]

58. [AI · desc] [CriticalEnemyTargetKillFail] 대상에게 적참 사용
   źródło: Skills_Assist.json :: dataList[id=40000102].levelList[level=5].coinlist[#3].coindescs[#3].desc
   EN: [CriticalEnemyTargetKillFail] Use Crimson Cleave against the target
   PL: [CriticalEnemyTargetKillFail] używa „Szkarłatne cięcie” na celu

59. [AI · desc] [CriticalEnemyTargetKill] 무작위 대상에게 적참 사용
   źródło: Skills_Assist.json :: dataList[id=40000102].levelList[level=5].coinlist[#3].coindescs[#4].desc
   EN: [CriticalEnemyTargetKill] Use Crimson Cleave against a random enemy
   PL: [CriticalEnemyTargetKill] używa „Szkarłatne cięcie” na losowym wrogu

60. [AI · desc] [WhenUse] 대상의 부정적인 효과 2개 당 기본 위력 +2 (최대 10)\n[OnSucceedEvade] 다음 턴에 [Breath] 3 얻음. (스킬 당 최대 2회)\n[OnSucceedEvade] 적참을 사용 (턴 당 1회).
   źródło: Skills_Assist.json :: dataList[id=40000104].levelList[level=4].desc
   EN: [WhenUse] Base Power +2 for every 2 types of negative effect on target (max 10)\n[OnSucceedEvade] Gain 3 [Breath] next turn. (2 times per Skill)\n[OnSucceedEvade] Use Crimson Cleave (once per turn)
   PL: [WhenUse] Moc Bazowa +2 za każde 2 rodzaje negatywnych efektów celu (maks. 10)\n[OnSucceedEvade] zyskuje 3 [Breath] w następnej turze. (maks. 2 razy na Umiejętność)\n[OnSucceedEvade] używa „Szkarłatne cięcie” (1 raz na turę)

61. [AI · abName] 길 잃은 승객
   źródło: Skills_Ego.json :: dataList[id=2010411].levelList[level=1].abName ; dataList[id=2010411].levelList[level=3].abName ; dataList[id=2010411].levelList[level=4].abName ; dataList[id=2010421].levelList[level=1].abName ; dataList[id=2010421].levelList[level=3].abName ; dataList[id=2010421].levelList[level=4].abName ; dataList[id=2060311].levelList[level=1].abName ; dataList[id=2060311].levelList[level=3].abName ; dataList[id=2060321].levelList[level=1].abName ; dataList[id=2060321].levelList[level=3].abName
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer

62. [AI · abName] 떠돌이 여우
   źródło: Skills_Ego.json :: dataList[id=2010511].levelList[level=1].abName ; dataList[id=2010511].levelList[level=3].abName ; dataList[id=2010521].levelList[level=1].abName ; dataList[id=2010521].levelList[level=3].abName ; dataList[id=2110411].levelList[level=1].abName ; dataList[id=2110411].levelList[level=3].abName ; dataList[id=2110411].levelList[level=4].abName ; dataList[id=2110421].levelList[level=1].abName ; dataList[id=2110421].levelList[level=3].abName ; dataList[id=2110421].levelList[level=4].abName
   EN: Drifting Fox
   PL: Włóczęga Lis

63. [AI · abName] 단수어
   źródło: Skills_Ego.json :: dataList[id=2020211].levelList[level=1].abName ; dataList[id=2020211].levelList[level=3].abName ; dataList[id=2020211].levelList[level=4].abName ; dataList[id=2020221].levelList[level=1].abName ; dataList[id=2020221].levelList[level=3].abName ; dataList[id=2020221].levelList[level=4].abName ; dataList[id=2030211].levelList[level=1].abName ; dataList[id=2030211].levelList[level=3].abName ; dataList[id=2030211].levelList[level=4].abName ; dataList[id=2030221].levelList[level=1].abName ; dataList[id=2030221].levelList[level=3].abName ; dataList[id=2030221].levelList[level=4].abName
   EN: Headless Ichthys
   PL: Bezgłowa Ryba

64. [AI · abName] 아파하는 테디
   źródło: Skills_Ego.json :: dataList[id=2020311].levelList[level=1].abName ; dataList[id=2020311].levelList[level=3].abName ; dataList[id=2020311].levelList[level=4].abName ; dataList[id=2020321].levelList[level=1].abName ; dataList[id=2020321].levelList[level=3].abName ; dataList[id=2020321].levelList[level=4].abName
   EN: Hurting Teddy Bear
   PL: Obolały Miś

65. [AI · abName] 골목파수견
   źródło: Skills_Ego.json :: dataList[id=2020411].levelList[level=1].abName ; dataList[id=2020411].levelList[level=3].abName ; dataList[id=2020411].levelList[level=4].abName ; dataList[id=2020421].levelList[level=1].abName ; dataList[id=2020421].levelList[level=3].abName ; dataList[id=2020421].levelList[level=4].abName ; dataList[id=2030311].levelList[level=1].abName ; dataList[id=2030311].levelList[level=3].abName ; dataList[id=2030311].levelList[level=4].abName ; dataList[id=2030321].levelList[level=1].abName ; dataList[id=2030321].levelList[level=3].abName ; dataList[id=2030321].levelList[level=4].abName ; dataList[id=2070211].levelList[level=1].abName ; dataList[id=2070211].levelList[level=3].abName ; dataList[id=2070211].levelList[level=4].abName ; dataList[id=2070221].levelList[level=1].abName ; dataList[id=2070221].levelList[level=3].abName ; dataList[id=2070221].levelList[level=4].abName
   EN: Alleyway Watchdog
   PL: Zaułkowy Pies Stróżujący

66. [AI · abName] 너 맞아볼래? 매우?
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=1].abName ; dataList[id=2050211].levelList[level=3].abName ; dataList[id=2050221].levelList[level=1].abName ; dataList[id=2050221].levelList[level=3].abName
   EN: You Want To Get Beat? Hurtily?
   PL: Chcesz oberwać? Boleśnie?

67. [AI · abName] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].abName ; dataList[id=2060211].levelList[level=3].abName ; dataList[id=2060211].levelList[level=4].abName ; dataList[id=2060221].levelList[level=1].abName ; dataList[id=2060221].levelList[level=3].abName ; dataList[id=2060221].levelList[level=4].abName ; dataList[id=2080211].levelList[level=1].abName ; dataList[id=2080211].levelList[level=3].abName ; dataList[id=2080211].levelList[level=4].abName ; dataList[id=2080221].levelList[level=1].abName ; dataList[id=2080221].levelList[level=3].abName ; dataList[id=2080221].levelList[level=4].abName
   EN: Pink Shoes
   PL: Czerwone Trzewiki

68. [AI · abName] 충격 지네
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=1].abName ; dataList[id=2070311].levelList[level=3].abName ; dataList[id=2070321].levelList[level=1].abName ; dataList[id=2070321].levelList[level=3].abName ; dataList[id=2070321].levelList[level=4].abName ; dataList[id=2120411].levelList[level=1].abName ; dataList[id=2120411].levelList[level=3].abName ; dataList[id=2120411].levelList[level=4].abName ; dataList[id=2120421].levelList[level=1].abName ; dataList[id=2120421].levelList[level=3].abName ; dataList[id=2120421].levelList[level=4].abName
   EN: Shock Centipede
   PL: Skolopendra Porażająca

69. [AI · abName] 나는 비워내느니
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=1].abName ; dataList[id=2070411].levelList[level=3].abName ; dataList[id=2070411].levelList[level=4].abName ; dataList[id=2070421].levelList[level=1].abName ; dataList[id=2070421].levelList[level=3].abName ; dataList[id=2070421].levelList[level=4].abName ; dataList[id=2110311].levelList[level=1].abName ; dataList[id=2110311].levelList[level=3].abName ; dataList[id=2110321].levelList[level=1].abName ; dataList[id=2110321].levelList[level=3].abName
   EN: My Form Empties
   PL: Moja Postać Się Opróżnia

70. [AI · abName] 홍염나방
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].abName ; dataList[id=2080311].levelList[level=3].abName ; dataList[id=2080311].levelList[level=4].abName ; dataList[id=2080321].levelList[level=1].abName ; dataList[id=2080321].levelList[level=3].abName ; dataList[id=2080321].levelList[level=4].abName
   EN: Ardor Blossom Moth
   PL: Ćma Płomiennego Kwiatu

71. [AI · abName] 황금빛의 사과
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=1].abName ; dataList[id=2120211].levelList[level=3].abName ; dataList[id=2120211].levelList[level=4].abName ; dataList[id=2120221].levelList[level=1].abName ; dataList[id=2120221].levelList[level=3].abName ; dataList[id=2120221].levelList[level=4].abName
   EN: Golden Apple
   PL: Złote Jabłko

72. [AI · abName] 흉탄의 사수
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010711].levelList[level=1].abName ; dataList[id=2010711].levelList[level=3].abName ; dataList[id=2010711].levelList[level=4].abName ; dataList[id=2010721].levelList[level=1].abName ; dataList[id=2010721].levelList[level=3].abName ; dataList[id=2010721].levelList[level=4].abName
   EN: Der Fluchschütze
   PL: Strzelec Złowieszczej Kuli

73. [AI · abName] 살갗 예언자
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020511].levelList[level=1].abName ; dataList[id=2020511].levelList[level=3].abName ; dataList[id=2020511].levelList[level=4].abName ; dataList[id=2020511].levelList[level=5].abName ; dataList[id=2020521].levelList[level=1].abName ; dataList[id=2020521].levelList[level=3].abName ; dataList[id=2020521].levelList[level=4].abName ; dataList[id=2020521].levelList[level=5].abName
   EN: Skin Prophet
   PL: Prorok ze Skóry

74. [AI · abName] 장미 사냥꾼
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020711].levelList[level=1].abName ; dataList[id=2020711].levelList[level=3].abName ; dataList[id=2020711].levelList[level=4].abName ; dataList[id=2020721].levelList[level=1].abName ; dataList[id=2020721].levelList[level=3].abName ; dataList[id=2020721].levelList[level=4].abName
   EN: Rose Hunter
   PL: Łowczyni Róż

75. [AI · abName] 홍염나방
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2021011].levelList[level=1].abName ; dataList[id=2021011].levelList[level=3].abName ; dataList[id=2021011].levelList[level=4].abName ; dataList[id=2021021].levelList[level=1].abName ; dataList[id=2021021].levelList[level=3].abName ; dataList[id=2021021].levelList[level=4].abName
   EN: Ardor Blossom Moth
   PL: Ćma Płomiennego Kwiatu

76. [AI · abName] 누구도 울지 않도록
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030811].levelList[level=1].abName ; dataList[id=2030811].levelList[level=3].abName ; dataList[id=2030811].levelList[level=4].abName ; dataList[id=2030821].levelList[level=1].abName ; dataList[id=2030821].levelList[level=3].abName ; dataList[id=2030821].levelList[level=4].abName
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał

77. [AI · abName] 놀아줄래
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031011].levelList[level=1].abName ; dataList[id=2031011].levelList[level=3].abName ; dataList[id=2031011].levelList[level=4].abName ; dataList[id=2031021].levelList[level=1].abName ; dataList[id=2031021].levelList[level=3].abName ; dataList[id=2031021].levelList[level=4].abName
   EN: Will You Play?
   PL: Pobawisz się ze mną?

78. [AI · abName] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].abName ; dataList[id=2040611].levelList[level=3].abName ; dataList[id=2040611].levelList[level=4].abName ; dataList[id=2040621].levelList[level=1].abName ; dataList[id=2040621].levelList[level=3].abName ; dataList[id=2040621].levelList[level=4].abName
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny

79. [AI · abName] 꿈꾸는 전기양
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].abName ; dataList[id=2050611].levelList[level=3].abName ; dataList[id=2050611].levelList[level=4].abName ; dataList[id=2050621].levelList[level=1].abName ; dataList[id=2050621].levelList[level=3].abName ; dataList[id=2050621].levelList[level=4].abName
   EN: Dreaming Electric Sheep
   PL: Śniąca Elektryczna Owca

80. [AI · abName] 증기 운반 기계
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].abName ; dataList[id=2050811].levelList[level=3].abName ; dataList[id=2050811].levelList[level=4].abName ; dataList[id=2050821].levelList[level=1].abName ; dataList[id=2050821].levelList[level=3].abName ; dataList[id=2050821].levelList[level=4].abName
   EN: Steam Transport Machine
   PL: Parowa Maszyna Transportowa

81. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 4, 최대 12%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +60%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +120%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max 4, max 12% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +60% damage against the main target\n- Blade Lineage Mentor Meursault deals +120% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. 4, maks. 12%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +60% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +120% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

82. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">6</style>, 최대 <style="highlight">24</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">160</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=3].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">6</style>, max <style="highlight">24</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">80</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">160</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">6</style>, maks. <style="highlight">24</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">80</style>% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +<style="highlight">160</style>% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

83. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">8</style>, 최대 <style="highlight">30</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">200</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=4].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">8</style>, max <style="highlight">30</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">100</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">200</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">8</style>, maks. <style="highlight">30</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">100</style>% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +<style="highlight">200</style>% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

84. [AI · desc] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 8, 최대 12%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +60%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +120%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max 8, max 12% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +60% damage against the main target\n- Blade Lineage Mentor Meursault deals +120% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc Walce +2 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. 8, maks. 12%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +60% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje 120% obrażeń głównemu celowi\n[BeforeAttack] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)\n[BeforeAttack] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Breath], 1 [SlashDamageUp] i 1 [SlashTakeDamageUp]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

85. [AI · desc] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 <style="highlight">12</style>, 최대 <style="highlight">24</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">160</style>%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">12</style>, max <style="highlight">24</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">80</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">160</style>% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc Walce +2 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">12</style>, maks. <style="highlight">24</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">80</style>% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje +<style="highlight">160</style>% obrażeń głównemu celowi\n[BeforeAttack] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)\n[BeforeAttack] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Breath], 1 [SlashDamageUp] i 1 [SlashTakeDamageUp]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

86. [AI · desc] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 <style="highlight">16</style>, 최대 <style="highlight">30</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">200</style>%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">16</style>, max <style="highlight">30</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">100</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">200</style>% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc Walce +2 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">16</style>, maks. <style="highlight">30</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">100</style>% obrażeń głównemu celowi\n- Przywódca Rodu Ostrza Meursault zadaje +<style="highlight">200</style>% obrażeń głównemu celowi\n[BeforeAttack] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)\n[BeforeAttack] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Breath], 1 [SlashDamageUp] i 1 [SlashTakeDamageUp]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

87. [AI · abName] 걷는 진주
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].abName ; dataList[id=2060511].levelList[level=3].abName ; dataList[id=2060511].levelList[level=4].abName ; dataList[id=2060521].levelList[level=1].abName ; dataList[id=2060521].levelList[level=3].abName ; dataList[id=2060521].levelList[level=4].abName
   EN: Ambling Pearl
   PL: Wędrowna Perła

88. [AI · abName] 울음 두꺼비
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].abName ; dataList[id=2060611].levelList[level=3].abName ; dataList[id=2060611].levelList[level=4].abName ; dataList[id=2060621].levelList[level=1].abName ; dataList[id=2060621].levelList[level=3].abName ; dataList[id=2060621].levelList[level=4].abName
   EN: Blubbering Toad
   PL: Zapłakana Ropucha

89. [AI · abName] 장미 사냥꾼
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].abName ; dataList[id=2060711].levelList[level=3].abName ; dataList[id=2060711].levelList[level=4].abName ; dataList[id=2060721].levelList[level=1].abName ; dataList[id=2060721].levelList[level=3].abName ; dataList[id=2060721].levelList[level=4].abName
   EN: Rose Hunter
   PL: Łowczyni Róż

90. [AI · abName] 묶인 왕
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].abName ; dataList[id=2070611].levelList[level=3].abName ; dataList[id=2070611].levelList[level=4].abName ; dataList[id=2070621].levelList[level=1].abName ; dataList[id=2070621].levelList[level=3].abName ; dataList[id=2070621].levelList[level=4].abName
   EN: The King in Binds
   PL: Spętany Król

91. [AI · abName] 흉탄의 사수
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].abName ; dataList[id=2070711].levelList[level=3].abName ; dataList[id=2070711].levelList[level=4].abName ; dataList[id=2070721].levelList[level=1].abName ; dataList[id=2070721].levelList[level=3].abName ; dataList[id=2070721].levelList[level=4].abName
   EN: Der Fluchschütze
   PL: Strzelec Złowieszczej Kuli

92. [AI · abName] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].abName ; dataList[id=2080511].levelList[level=3].abName ; dataList[id=2080511].levelList[level=4].abName ; dataList[id=2080521].levelList[level=1].abName ; dataList[id=2080521].levelList[level=3].abName ; dataList[id=2080521].levelList[level=4].abName
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny

93. [AI · abName] 걷는 진주
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=1].abName ; dataList[id=2090411].levelList[level=3].abName ; dataList[id=2090411].levelList[level=4].abName ; dataList[id=2090421].levelList[level=1].abName ; dataList[id=2090421].levelList[level=3].abName ; dataList[id=2090421].levelList[level=4].abName
   EN: Ambling Pearl
   PL: Wędrowna Perła

94. [AI · abName] 아파하는 테디
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].abName ; dataList[id=2090711].levelList[level=3].abName ; dataList[id=2090711].levelList[level=4].abName ; dataList[id=2090721].levelList[level=1].abName ; dataList[id=2090721].levelList[level=3].abName ; dataList[id=2090721].levelList[level=4].abName
   EN: Hurting Teddy Bear
   PL: Obolały Miś

95. [AI · abName] 살갗 예언자
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].abName ; dataList[id=2100511].levelList[level=3].abName ; dataList[id=2100511].levelList[level=4].abName ; dataList[id=2100521].levelList[level=1].abName ; dataList[id=2100521].levelList[level=3].abName ; dataList[id=2100521].levelList[level=4].abName
   EN: Skin Prophet
   PL: Prorok ze Skóry

96. [AI · abName] 울음 두꺼비
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].abName ; dataList[id=2100611].levelList[level=3].abName ; dataList[id=2100611].levelList[level=4].abName ; dataList[id=2100621].levelList[level=1].abName ; dataList[id=2100621].levelList[level=3].abName ; dataList[id=2100621].levelList[level=4].abName
   EN: Blubbering Toad
   PL: Zapłakana Ropucha

97. [AI · abName] 아파하는 테디
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].abName ; dataList[id=2100711].levelList[level=3].abName ; dataList[id=2100711].levelList[level=4].abName ; dataList[id=2100721].levelList[level=1].abName ; dataList[id=2100721].levelList[level=3].abName ; dataList[id=2100721].levelList[level=4].abName
   EN: Hurting Teddy Bear
   PL: Obolały Miś

98. [AI · abName] 묶인 왕
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].abName ; dataList[id=2110611].levelList[level=3].abName ; dataList[id=2110611].levelList[level=4].abName ; dataList[id=2110621].levelList[level=1].abName ; dataList[id=2110621].levelList[level=3].abName ; dataList[id=2110621].levelList[level=4].abName
   EN: The King in Binds
   PL: Spętany Król

99. [AI · abName] 길 잃은 승객
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].abName ; dataList[id=2110711].levelList[level=3].abName ; dataList[id=2110711].levelList[level=4].abName ; dataList[id=2110721].levelList[level=1].abName ; dataList[id=2110721].levelList[level=3].abName ; dataList[id=2110721].levelList[level=4].abName
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer

100. [AI · abName] 놀아줄래
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].abName ; dataList[id=2110911].levelList[level=3].abName ; dataList[id=2110911].levelList[level=4].abName ; dataList[id=2110921].levelList[level=1].abName ; dataList[id=2110921].levelList[level=3].abName ; dataList[id=2110921].levelList[level=4].abName
   EN: Will You Play?
   PL: Pobawisz się ze mną?

101. [AI · name] 쓰레기 처리
   źródło: Skills_Enemy-schema.json :: dataList[id=600703].levelList[level=1].name
   EN: Trash Disposal
   PL: Wywóz śmieci

102. [AI · name] 등압추격
   źródło: Skills_Enemy-schema.json :: dataList[id=601101].levelList[level=1].name
   EN: Electromotive Pursuit
   PL: Pościg pod napięciem

103. [AI · name] 적뢰
   źródło: Skills_Enemy-schema.json :: dataList[id=601103].levelList[level=1].name
   EN: Red Bolts
   PL: Czerwone pioruny

104. [AI · desc] [OnSucceedAttack] 오래된 게딱지 탄 1 소모
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend 1 Molted Shell Shot
   PL: [OnSucceedAttack] zużywa 1 Pocisk ze starej skorupy

105. [AI · desc] [BeforeUse] 자신의 [Charge] 횟수가 15 이상이면, ‘사차각 왜곡 시계열 절단’으로 발동\n[WhenUse] 자신의 [Charge] 횟수가 7 이상, 15 미만이면,\n- [Charge] 횟수를 전부 소모하고, 소모한 [Charge] 횟수 7당 코인 위력 +1 (최대 2)\n\n[WhenUse] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].desc
   EN: [BeforeUse] At 15+ [Charge] Count, activate "Four-dimensional Refraction Time Series Severance" instead\n[WhenUse] At 7~14 [Charge] Count:\n - Consume all [Charge] Count and gain Coin Power +1 for every 7 [Charge] Count consumed (max 2)\n\n[WhenUse] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang]
   PL: [BeforeUse] Przy 15+ Licznika [Charge] aktywuje „Przecięcie szeregu czasowego w czterowymiarowym załamaniu”\n[WhenUse] Przy 7~14 Licznika [Charge]:\n - Zużywa całe Liczniki [Charge] i zyskuje Moc Monet +1 za każde 7 zużytego Licznika [Charge] (maks. 2)\n\n[WhenUse] Zyskuje 1 [DriftingDimensionYisang] i 1 [FourDimensionYisang]

106. [AI · desc] [BeforeUse] 자신의 [Charge] 횟수가 15 이상이면, ‘사차각 왜곡 시계열 절단’으로 발동\n[WhenUse] 자신의 [Charge] 횟수가 7 이상, 15 미만이면,\n- [Charge] 횟수를 전부 소모하고, 소모한 [Charge] 횟수 7당 코인 위력 +1 (최대 2)\n\n<style="highlight">[WhenUse] 대상의 [Burst], [DimensionRift]의 합 6당 최종 위력 +1 (최대 4)</style>\n[WhenUse] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].desc
   EN: [BeforeUse] At 15+ [Charge] Count, activate "Four-dimensional Refraction Time Series Severance" instead\n[WhenUse] At 7~14 [Charge] Count:\n - Consume all [Charge] Count and gain Coin Power +1 for every 7 [Charge] Count consumed (max 2)\n\n<style="highlight">[WhenUse] Final Power +1 for every 6 ([Burst] + [DimensionRift]) on target (max 4)</style>\n[WhenUse] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang]
   PL: [BeforeUse] Przy 15+ Licznika [Charge] aktywuje „Przecięcie szeregu czasowego w czterowymiarowym załamaniu”\n[WhenUse] Przy 7~14 Licznika [Charge]:\n - Zużywa całe Liczniki [Charge] i zyskuje Moc Monet +1 za każde 7 zużytego Licznika [Charge] (maks. 2)\n\n<style="highlight">[WhenUse] Moc Końcowa +1 za każde 6 sumy [Burst] i [DimensionRift] celu (maks. 4)</style>\n[WhenUse] Zyskuje 1 [DriftingDimensionYisang] i 1 [FourDimensionYisang]

107. [AI · name] 가죽 뜯기
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=1].name ; dataList[id=1011701].levelList[level=2].name ; dataList[id=1011701].levelList[level=4].name
   EN: Flaying
   PL: Zdzieranie skóry

108. [AI · name] 스플리팅
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].name ; dataList[id=1011702].levelList[level=2].name ; dataList[id=1011702].levelList[level=4].name
   EN: Splitting
   PL: Splitting

109. [AI · name] 원죄적 뇌유 텀블링
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].name ; dataList[id=1011703].levelList[level=4].name
   EN: Leather Tumbling in Brain Fat: Original Sin Style
   PL: Tumbling w tłuszczu mózgowym: grzech pierworodny

110. [AI · desc] [StartBattle] [Combustion] 7 얻음, 자신의 [Combustion] 횟수 1 증가\n[BeforeUse] 자신의 [Combustion]이 30 이상이면, ‘홍염살 최대 감응 【열화침식】’으로 발동\n자신의 [Combustion] 5 당, 피해량 +7.5% (최대 30%)\n[WhenUse] (자신의 [Combustion] + 대상의 [Combustion]) 10 이상이면, 기본 위력 +1\n[WhenUse] 자신의 잃은 체력이 30% 이상이면, 코인 위력 +1
   źródło: Skills_personality-02.json :: dataList[id=1021103].levelList[level=3].desc
   EN: [StartBattle] Gain 7 [Combustion] and +1 [Combustion] Count\n[BeforeUse] At 30+ [Combustion], activate "A.B.S Max Attunement 【Degraded Corrosion】" instead\nDeal +7.5% damage for every 5 [Combustion] on self (max 30%)\n[WhenUse] At 10+ ([Combustion] on self + [Combustion] on target), Base Power +1\n[WhenUse] If this unit is missing 30%+ HP, Coin Power +1
   PL: [StartBattle] Zyskuje 7 [Combustion] i zwiększa własny Licznik [Combustion] o 1\n[BeforeUse] Przy 30+ [Combustion] zamiast tego uruchamia „Pełne zestrojenie z G.P.K. [Degradująca Korozja]”\nZadaje +7.5% obrażeń za każde 5 [Combustion] (maks. 30%)\n[WhenUse] Przy 10+ ([Combustion] własnej + [Combustion] celu) Moc Bazowa +1\n[WhenUse] Jeżeli brakuje tej jednostce 30%+ HP, Moc Monet +1

111. [AI · desc] [StartBattle] [Combustion] 7 얻음, 자신의 [Combustion] 횟수 1 증가\n[BeforeUse] 자신의 [Combustion]이 30 이상이면, ‘홍염살 최대 감응 【열화침식】’으로 발동\n자신의 [Combustion] 5 당, 피해량 +12.5% (최대 50%)\n[WhenUse] (자신의 [Combustion] + 대상의 [Combustion]) 10당, 기본 위력 +1 (최대 2)\n[WhenUse] 자신의 잃은 체력 30% 당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-02.json :: dataList[id=1021103].levelList[level=4].desc
   EN: [StartBattle] Gain 7 [Combustion] and +1 [Combustion] Count\n[BeforeUse] At 30+ [Combustion], activate "A.B.S Max Attunement 【Degraded Corrosion】" instead\nDeal +12.5% damage for every 5 [Combustion] on self (max 50%)\n[WhenUse] Base Power +1 for every 10 ([Combustion] on self + [Combustion] on target) (max 2)\n[WhenUse] For every 30% missing HP on this unit, Coin Power +1 (max 2)
   PL: [StartBattle] Zyskuje 7 [Combustion] i zwiększa własny Licznik [Combustion] o 1\n[BeforeUse] Przy 30+ [Combustion] zamiast tego uruchamia „Pełne zestrojenie z G.P.K. [Degradująca Korozja]”\nZadaje +12.5% obrażeń za każde 5 [Combustion] (maks. 50%)\n[WhenUse] Moc Bazowa +1 za każde 10 ([Combustion] własnej + [Combustion] celu) (maks. 2)\n[WhenUse] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)

112. [AI · desc] 자신의 속도가 대상보다 빠르면, (대상과의 속도 차이 x 대상의 [Burst] 위력)%만큼 피해량이 증가 (최대 50%)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n[StartBattle] [SupportProtect] 1 얻음 (턴 당 1회)\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n[WhenUse] [LegStrength] 3 얻음\n[WinDuel] [Burst] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021203].levelList[level=3].desc
   EN: If this unit's Speed is faster than the target's, deal +(Speed difference x [Burst] Potency on target)% damage (max 50%)\nIf this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[BeforeUse] At 10+ [EnhanceZilu], activate "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n[WhenUse] Gain 3 [LegStrength]\n[WinDuel] Inflict +2 [Burst] Count
   PL: Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Burst] celu)% obrażeń (maks. 50%)\nJeżeli Szybkość tej jednostki jest większa od celu o 2 lub więcej, Moc Monet +1\n[StartBattle] Zyskuje 1 [SupportProtect] (1 raz na turę)\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”\n[WhenUse] Zyskuje 3 [LegStrength]\n[WinDuel] Zwiększa Licznik [Burst] o 2

113. [AI · desc] 자신의 속도가 대상보다 빠르면, (대상과의 속도 차이 x 대상의 [Burst] 위력)%만큼 피해량이 증가 (최대 50%)\n<style="highlight">자신의 속도가 대상보다 높을수록 코인 위력 +1 (속도 차이 2 당 코인 위력 +1. 최대 2)</style>\n[StartBattle] [SupportProtect] 1 얻음 (턴 당 1회)\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n<style="highlight">[WhenUse] 대상의 [Burst]이 15 이상이면, 코인 위력 +1</style>\n[WhenUse] [LegStrength] 3 얻음\n[WinDuel] [Burst] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021203].levelList[level=4].desc
   EN: If this unit's Speed is faster than the target's, deal +(Speed difference x [Burst] Potency on target)% damage (max 50%)\n<style="highlight">If this unit's Speed is faster than the target's, gain Coin Power based on Speed difference (Coin Power +1 for every 2 Speed difference; max 2)</style>\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[BeforeUse] At 10+ [EnhanceZilu], activate "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n<style="highlight">[WhenUse] If target has 15+ [Burst], Coin Power +1</style>\n[WhenUse] Gain 3 [LegStrength]\n[WinDuel] Inflict +2 [Burst] Count
   PL: Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Burst] celu)% obrażeń (maks. 50%)\n<style="highlight">Zyskuje Moc Monet zależnie od przewagi Szybkości (Moc Monet +1 za każde 2 różnicy Szybkości; maks. 2)</style>\n[StartBattle] Zyskuje 1 [SupportProtect] (1 raz na turę)\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”\n<style="highlight">[WhenUse] Jeżeli cel ma 15+ [Burst], Moc Monet +1</style>\n[WhenUse] Zyskuje 3 [LegStrength]\n[WinDuel] Zwiększa Licznik [Burst] o 2

114. [AI · desc] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10% 당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 2 얻음 (턴 당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=1].desc
   EN: [CanDuelGuard]\nExclusive Skill for [SupportProtect]\n[BeforeUse] At 10+ [EnhanceZilu], activates "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WhenUse] Cannot be Staggered by damage until this Skill ends\n[WhenUse] Gain 2 [Protection] (once per turn)
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [SupportProtect]\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”\n[WhenUse] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)\n[WhenUse] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia\n[WhenUse] Zyskuje 2 [Protection] (1 raz na turę)

115. [AI · desc] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10% 당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 2 얻음 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=4].desc
   EN: [CanDuelGuard]\nExclusive Skill for [SupportProtect]\n[BeforeUse] At 10+ [EnhanceZilu], activates "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WhenUse] Cannot be Staggered by damage until this Skill ends\n[WhenUse] Gain 2 [Protection] (once per turn)<style="highlight"></style>
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [SupportProtect]\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”\n[WhenUse] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)\n[WhenUse] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia\n[WhenUse] Zyskuje 2 [Protection] (1 raz na turę)<style="highlight"></style>

116. [AI · desc] [BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘사출-정오’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [StigmaWorkshopCelloCaseOne] 5 얻음\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 2)\n- 대상의 [Combustion] 횟수 1 증가 (최대 2)\n- 대상의 [Vibration] 횟수 1 증가 (최대 2)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].desc
   EN: [BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Eject - High Noon[TabExplain]" instead (once per turn)\n[WhenUse] If target has 6+ ([Combustion] + [Vibration]), Coin Power +1\n[WhenUse] Gain 5 [StigmaWorkshopCelloCaseOne]\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max 2)\n- Inflict +1 [Combustion] Count (max 2)\n- Inflict +1 [Vibration] Count (max 2)\n- Reuse the final Coin once (2 times per Skill)
   PL: [BeforeUse] Przy 30 [StigmaWorkshopCelloCaseOne] zamiast tego uruchamia „Wyrzut - samo południe” (1 raz na turę)\n[WhenUse] Jeżeli cel ma 6+ (suma [Combustion] i [Vibration]), Moc Monet +1\n[WhenUse] Zyskuje 5 [StigmaWorkshopCelloCaseOne]\n[WhenUse] Za każde 10 [StigmaWorkshopCelloCaseOne] zyskuje następujące efekty:\n- Moc Starcia +1 (maks. 2)\n- Zwiększa Licznik [Combustion] celu o 1 (maks. 2)\n- Zwiększa Licznik [Vibration] celu o 1 (maks. 2)\n- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)

117. [AI · desc] [BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘사출-정오’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopCelloCaseOne] <style="highlight">8</style> 얻음\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 <style="highlight">3</style>)\n- 대상의 [Combustion] 횟수 1 증가 (최대 <style="highlight">3</style>)\n- 대상의 [Vibration] 횟수 1 증가 (최대 <style="highlight">3</style>)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].desc
   EN: [BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Eject - High Noon[TabExplain]" instead (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] Gain <style="highlight">8</style> [StigmaWorkshopCelloCaseOne]\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max <style="highlight">3</style>)\n- Inflict +1 [Combustion] Count (max <style="highlight">3</style>)\n- Inflict +1 [Vibration] Count (max <style="highlight">3</style>)\n- Reuse the final Coin once (2 times per Skill)
   PL: [BeforeUse] Przy 30 [StigmaWorkshopCelloCaseOne] zamiast tego uruchamia „Wyrzut - samo południe” (1 raz na turę)\n[WhenUse] Moc Monet +1 za każde <style="highlight">6</style> (suma [Combustion] i [Vibration] celu) <style="highlight">(maks. 2)</style>\n[WhenUse] Zyskuje <style="highlight">8</style> [StigmaWorkshopCelloCaseOne]\n[WhenUse] Za każde 10 [StigmaWorkshopCelloCaseOne] zyskuje następujące efekty:\n- Moc Starcia +1 (maks. <style="highlight">3</style>)\n- Zwiększa Licznik [Combustion] celu o 1 (maks. <style="highlight">3</style>)\n- Zwiększa Licznik [Vibration] celu o 1 (maks. <style="highlight">3</style>)\n- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)

118. [AI · desc] [DuelCounter]\n<style="highlight">[BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘정오의 해체’로 발동됨 (턴당 1회)\n- [CaseOverheating]이 있으면, 이 효과가 발동하지 않음\n[WhenUse] 자신의 [Combustion]이 5 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Combustion] 5 감소 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 3 감소 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=3].desc
   EN: [DuelCounter]\n<style="highlight">[BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Dismemberment at High Noon[TabExplain]" instead (once per turn)\n- If this unit has [CaseOverheating], the effect above does not activate\n[WhenUse] At 5+ [Combustion], Coin Power +1</style>\n[WhenUse] Lose 5 [Combustion] (once per turn)\n[WinDuel] Lose 3 [Combustion] (once per turn)
   PL: [DuelCounter]\n<style="highlight">[BeforeUse] Przy 30 [StigmaWorkshopCelloCaseOne] zamiast tego uruchamia „Rozczłonkowanie w samo południe” (1 raz na turę)\n- Jeżeli ta jednostka ma [CaseOverheating], ten efekt nie uruchamia się\n[WhenUse] Przy 5+ [Combustion] Moc Monet +1</style>\n[WhenUse] Traci 5 [Combustion] (1 raz na turę)\n[WinDuel] Traci 3 [Combustion] (1 raz na turę)

119. [AI · desc] [DuelCounter]\n<style="highlight">[StartBattle] [StigmaWorkshopCelloCaseOne] 6 얻음 (전투당 1회)</style>\n[BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘정오의 해체’로 발동됨 (턴당 1회)\n- [CaseOverheating]이 있으면, 이 효과가 발동하지 않음\n[WhenUse] 자신의 [Combustion] <style="highlight">5당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Combustion] 5 감소 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 3 감소 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=4].desc
   EN: [DuelCounter]\n<style="highlight">[StartBattle] Gain 6 [StigmaWorkshopCelloCaseOne] (once per Encounter)</style>\n[BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Dismemberment at High Noon[TabExplain]" instead (once per turn)\n- If this unit has [CaseOverheating], the effect above does not activate\n[WhenUse] <style="highlight">Coin Power +1 for every 5 [Combustion] on self (max 2)</style>\n[WhenUse] Lose 5 [Combustion] (once per turn)\n[WinDuel] Lose 3 [Combustion] (once per turn)
   PL: [DuelCounter]\n<style="highlight">[StartBattle] Zyskuje 6 [StigmaWorkshopCelloCaseOne] (1 raz na spotkanie)</style>\n[BeforeUse] Przy 30 [StigmaWorkshopCelloCaseOne] zamiast tego uruchamia „Rozczłonkowanie w samo południe” (1 raz na turę)\n- Jeżeli ta jednostka ma [CaseOverheating], ten efekt nie uruchamia się\n[WhenUse] Moc Monet +1 za każde <style="highlight">5</style> [Combustion] <style="highlight">(maks. 2)</style>\n[WhenUse] Traci 5 [Combustion] (1 raz na turę)\n[WinDuel] Traci 3 [Combustion] (1 raz na turę)

120. [AI · desc] [StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 '정의로운 앙갚음' 스킬을 사용함.\n변경 시 해당 스킬의 속성이 질투로 변경됨.\n(조작 패널의 왼쪽 슬롯 스킬부터 발동. 턴 당 최대 2회 발동)
   źródło: Skills_personality-03.json :: dataList[id=1030604].levelList[level=4].desc
   EN: [StartBattle] At 6+ sum of Envy A-Reson., use 'A Just Vengeance' as Counter.\nUpon activating the above effect, the Skill's affinity is changed to Envy.\n(Leftmost 'Multifold Retribution' is activated first. Activates 2 times per turn)
   PL: [StartBattle] Jeżeli suma Pełnych Rezonansów Zazdrości wynosi 6 lub więcej, w Kontrze używa Umiejętności „Sprawiedliwa zemsta”.\nPrzy uruchomieniu tego efektu atrybut tej Umiejętności zmienia się na Zazdrość.\n(Uruchamia od skrajnie lewej Umiejętności w Panelu Sterowania. Maks. 2 razy na turę)

121. [AI · desc] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 정신력이 가장 낮은 르누아르 소속 아군 인격 1명의 정신력 <style="highlight">5</style> 회복 (턴당 1회)\n<style="highlight">[StartBattle] 자신의 [NoirShieldUpDonQuixote]가</style>\n<style="highlight">- 100이면, 대신 ‘거듭 내리쳐, 탄생을 끊으리라!’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n<style="highlight">- 100 미만이면, 자신의 최대 체력의 ([NoirShieldUpDonQuixote]/10)%만큼 보호막 얻음 (턴당 1회)</style>\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">3</style> 증가 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, <style="highlight">피해량 +10%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=3].desc
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Heal <style="highlight">5</style> SP on self and 1 other "Le Noir" allied Identity that has the lowest SP (once per turn)\n<style="highlight">[StartBattle] Apply the following effects depending on [NoirShieldUpDonQuixote] on self:\n- At 100 [NoirShieldUpDonQuixote], activate "With Each Smite, I Sever Thine Advent!" instead (once per turn; can activate for Unopposed Attacks)\n- At fewer than 100 [NoirShieldUpDonQuixote], gain Shield equal to ([NoirShieldUpDonQuixote] / 10)% of this unit's max HP (once per turn)</style>\n[StartBattle] Gain +<style="highlight">3</style> [ChargeNoirAlly] Count (once per turn)\n<style="highlight">[WhenUse] If target has 6+ ([Vibration] Potency + [NoirNailDonQuixote]), Coin Power +1</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 <style="highlight">and deal +10% damage</style>
   PL: [StartBattle] Zyskuje 3 [OathFieldDonQuixote] (1 raz na turę)\n[StartBattle] Odzyskuje <style="highlight">5</style> Poczytalności na sobie i 1 innej Tożsamości sojuszniczej „Le Noir” z najniższą Poczytalnością (1 raz na turę)\n<style="highlight">[StartBattle] Zależnie od [NoirShieldUpDonQuixote] stosuje następujące efekty:\n- Przy 100 [NoirShieldUpDonQuixote] zamiast tego uruchamia „Każdym Ciosiem Przetnę twe narodziny!” (1 raz na turę; uruchamia się również przy atakach nieopartych)\n- Poniżej 100 [NoirShieldUpDonQuixote] zyskuje Tarczę równą ([NoirShieldUpDonQuixote] / 10)% Maks. HP (1 raz na turę)</style>\n[StartBattle] Zwiększa własny Licznik [ChargeNoirAlly] o <style="highlight">3</style> (1 raz na turę)\n<style="highlight">[WhenUse] Jeżeli cel ma 6+ (suma Mocy [Vibration] i [NoirNailDonQuixote]), Moc Monet +1</style>\n[WhenUse] Przy 3+ Mocy [ChargeNoirAlly] Moc Monet +1 i <style="highlight">zadaje +10% obrażeń</style>

122. [AI · desc] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 정신력이 가장 낮은 르누아르 소속 아군 인격 1명의 정신력 <style="highlight">6</style> 회복 (턴당 1회)\n[StartBattle] 자신의 [NoirShieldUpDonQuixote]가\n- 100이면, 대신 ‘거듭 내리쳐, 탄생을 끊으리라!’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n- 100 미만이면, 자신의 최대 체력의 ([NoirShieldUpDonQuixote]/10)%만큼 보호막 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가 (턴당 1회)\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">20%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=4].desc
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Heal <style="highlight">6</style> SP on self and 1 other "Le Noir" allied Identity that has the lowest SP (once per turn)\n[StartBattle] Apply the following effects depending on [NoirShieldUpDonQuixote] on self:\n- At 100 [NoirShieldUpDonQuixote], activate "With Each Smite, I Sever Thine Advent!" instead (once per turn; can activate for Unopposed Attacks)\n- At fewer than 100 [NoirShieldUpDonQuixote], gain Shield equal to ([NoirShieldUpDonQuixote] / 10)% of this unit's max HP (once per turn)\n[StartBattle] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">20</style>% damage
   PL: [StartBattle] Zyskuje 3 [OathFieldDonQuixote] (1 raz na turę)\n[StartBattle] Odzyskuje <style="highlight">6</style> Poczytalności na sobie i 1 innej Tożsamości sojuszniczej „Le Noir” z najniższą Poczytalnością (1 raz na turę)\n[StartBattle] Zależnie od [NoirShieldUpDonQuixote] stosuje następujące efekty:\n- Przy 100 [NoirShieldUpDonQuixote] zamiast tego uruchamia „Każdym Ciosiem Przetnę twe narodziny!” (1 raz na turę; uruchamia się również przy atakach nieopartych)\n- Poniżej 100 [NoirShieldUpDonQuixote] zyskuje Tarczę równą ([NoirShieldUpDonQuixote] / 10)% Maks. HP (1 raz na turę)\n[StartBattle] Zwiększa własny Licznik [ChargeNoirAlly] o <style="highlight">4</style> (1 raz na turę)\n[WhenUse] Moc Monet +1 za każde <style="highlight">6</style> (suma Mocy [Vibration] i [NoirNailDonQuixote] celu) <style="highlight">(maks. 2)</style>\n[WhenUse] Przy 3+ Mocy [ChargeNoirAlly] Moc Monet +1 i zadaje +<style="highlight">20</style>% obrażeń

123. [AI · desc] [WhenUse] [Breath] 3 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].desc
   EN: [WhenUse] Gain 3 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: [WhenUse] Zyskuje 3 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

124. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">4</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=2].desc
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">4</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: <style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma własnej Mocy [Breath] i Mocy [Vibration] celu) (maks. 2)</style>\n[WhenUse] Zyskuje <style="highlight">4</style> [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">2</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

125. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 4 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=4].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 4 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma własnej Mocy [Breath] i Mocy [Vibration] celu) (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje 4 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +2\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

126. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń\n[WinDuel] Nakłada 2 [Vibration] na celu i wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

127. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">40%</style>\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=4].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">40</style>% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">40</style>% obrażeń\n[WinDuel] Nakłada 2 [Vibration] na celu i wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

128. [AI · desc] <style="highlight">[StartBattle] 대상의 [WedgeMarkGreen]가 4 이상이면, 대신 ‘빈틈 없이 확실하게 꿰뚫어주지’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] <style="highlight">2</style> 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=3].desc
   EN: <style="highlight">[StartBattle] If target has 4+ [WedgeMarkGreen], activate "My Spear Shall Puncture Thee True!" instead (once per turn; can activate for Unopposed Attacks)</style>\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain <style="highlight">2</style> [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: <style="highlight">[StartBattle] Jeżeli cel ma 4+ [WedgeMarkGreen], zamiast tego uruchamia „Ma włócznia przebije cię na wylot!” (1 raz na turę; uruchamia się również przy atakach nieopartych)</style>\n[WhenUse] Przy 6+ Mocy [Breath] Moc Monet +1\n[OnSucceedEvade] Zyskuje <style="highlight">2</style> [Breath] (3 razy na turę)\n[OnBattleEnd] Jeżeli ta jednostka nie zyskała w tej turze [BattleFieldKnow] efektami Umiejętności, zyskuje 1 [BattleFieldKnow] (1 raz na turę)

129. [AI · desc] [StartBattle] 대상의 [WedgeMarkGreen]가 4 이상이면, 대신 ‘빈틈 없이 확실하게 꿰뚫어주지’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 3회)\n<style="highlight">[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=4].desc
   EN: [StartBattle] If target has 4+ [WedgeMarkGreen], activate "My Spear Shall Puncture Thee True!" instead (once per turn; can activate for Unopposed Attacks)\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 2 [Breath] (3 times per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)</style>\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: [StartBattle] Jeżeli cel ma 4+ [WedgeMarkGreen], zamiast tego uruchamia „Ma włócznia przebije cię na wylot!” (1 raz na turę; uruchamia się również przy atakach nieopartych)\n[WhenUse] Przy 6+ Mocy [Breath] Moc Monet +1\n[OnSucceedEvade] Zyskuje 2 [Breath] (3 razy na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje w następnej turze 1 [Agility] (1 raz na turę)</style>\n[OnBattleEnd] Jeżeli ta jednostka nie zyskała w tej turze [BattleFieldKnow] efektami Umiejętności, zyskuje 1 [BattleFieldKnow] (1 raz na turę)

130. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +30%\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +30% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność liczy się jako Umiejętność ataku, nawet gdy uruchamia zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc Obrony, a podlega efektom zmieniającym Moc Ataku\nMoc Starcia +1 za każde 2 [WedgeMarkGreen] na celu (maks. 4)\n[WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +30% obrażeń\n[WinDuel] Nakłada 4 [Vibration] na celu i wywołuje [VibrationExplosion]\n[EndSkill] Całe [WedgeMarkGreen] celu wygasa\n[EndSkill] Tożsamość sojusznicza <noparse>Biura Klin</noparse> — Szefowa Otis zyskuje 3 [ComboWedge]

131. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">50%</style>\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=4].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">50</style>% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność liczy się jako Umiejętność ataku, nawet gdy uruchamia zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc Obrony, a podlega efektom zmieniającym Moc Ataku\nMoc Starcia +1 za każde 2 [WedgeMarkGreen] na celu (maks. 4)\n[WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klin Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">50</style>% obrażeń\n[WinDuel] Nakłada 4 [Vibration] na celu i wywołuje [VibrationExplosion]\n[EndSkill] Całe [WedgeMarkGreen] celu wygasa\n[EndSkill] Tożsamość sojusznicza <noparse>Biura Klin</noparse> — Szefowa Otis zyskuje 3 [ComboWedge]

132. [AI · desc] [BeforeUse] [RedEyeFirst]과 [PenanceFirst]가 각각 15 이상이면, '진심 대가리 터트리기'로 발동됨\n대상의 속도가 자신보다 3 이상 느리면, 코인 위력 +1\n[WhenUse] 정신력이 최대일 경우, 코인 위력 +1\n- [EndSkill] 이 효과가 발동되었다면 정신력 15 감소
   źródło: Skills_personality-04.json :: dataList[id=1041003].levelList[level=3].desc
   EN: [BeforeUse] If [RedEyeFirst] and [PenanceFirst] are both at 15+, activate 'Serious Skullbuster' instead\nIf this unit's Speed is faster than the target's by 3 or more, Coin Power +1\n[WhenUse] At max SP, Coin Power +1\n- [EndSkill] If this effect activated, lose 15 SP
   PL: [BeforeUse] Jeżeli [RedEyeFirst] i [PenanceFirst] mają po 15 lub więcej, uruchamia „Rozwalenie łba na serio”\nJeżeli Szybkość tej jednostki jest większa od celu o 3 lub więcej, Moc Monet +1\n[WhenUse] Przy pełnej Poczytalności Moc Monet +1\n- [EndSkill] Jeżeli ten efekt się uruchomił, traci 15 Poczytalności

133. [AI · desc] [BeforeUse] [RedEyeFirst]과 [PenanceFirst]가 각각 15 이상이면, '진심 대가리 터트리기'로 발동됨\n대상의 속도가 <style="highlight">자신보다 느리면</style>, 코인 위력 +1\n[WhenUse] 정신력이 최대일 경우, <style="highlight">합 위력 +2</style>, 코인 위력 +1\n- [EndSkill] 이 효과가 발동되었다면 정신력 15 감소
   źródło: Skills_personality-04.json :: dataList[id=1041003].levelList[level=4].desc
   EN: [BeforeUse] If [RedEyeFirst] and [PenanceFirst] are both at 15+, activate 'Serious Skullbuster' instead\nIf this unit's Speed <style="highlight">is faster than the target's</style>, Coin Power +1\n[WhenUse] At max SP, <style="highlight">Clash Power +2</style> and Coin Power +1\n- [EndSkill] If this effect activated, lose 15 SP
   PL: [BeforeUse] Jeżeli [RedEyeFirst] i [PenanceFirst] mają po 15 lub więcej, uruchamia „Rozwalenie łba na serio”\nJeżeli Szybkość tej jednostki <style="highlight">jest większa niż celu</style>, Moc Monet +1\n[WhenUse] Przy pełnej Poczytalności <style="highlight">Moc Starcia +2</style> i Moc Monet +1\n- [EndSkill] Jeżeli ten efekt się uruchomił, traci 15 Poczytalności

134. [AI · desc] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n<style="highlight">[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=3].desc
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n<style="highlight">[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End</style>\n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Przy 60+ [NoirSuitAlly]\nefekt ten zmienia się w [RealisationAlly] w następnej turze\n- Poniżej 60 [RealisationAlly]\nefekt ten zmienia się w [NoirSuitAlly] w następnej turze\n<style="highlight">[BeforeUse] Przy 60+ [RealisationAlly] uruchamia się jako „One Kick - Couture Multiple” (1 raz na turę)\n- Jeżeli ten efekt się uruchomił, zużywa całe [RealisationAlly] na koniec ataku</style>\n[WhenUse] Zwiększa własny Licznik [ChargeNoirAlly] o 2 (2 razy na turę)

135. [AI · desc] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3/5 이상이면, 코인 위력 +1/+2</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=4].desc
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End\n<style="highlight">[WhenUse] At 3+/5+ [ChargeNoirAlly] Potency, Coin Power +1/+2</style> \n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Przy 60+ [NoirSuitAlly]\nefekt ten zmienia się w [RealisationAlly] w następnej turze\n- Poniżej 60 [RealisationAlly]\nefekt ten zmienia się w [NoirSuitAlly] w następnej turze\n[BeforeUse] Przy 60+ [RealisationAlly] uruchamia się jako „One Kick - Couture Multiple” (1 raz na turę)\n- Jeżeli ten efekt się uruchomił, zużywa całe [RealisationAlly] na koniec ataku\n<style="highlight">[WhenUse] Przy 3+/5+ Mocy [ChargeNoirAlly] Moc Monet +1/+2</style>\n[WhenUse] Zwiększa własny Licznik [ChargeNoirAlly] o 2 (2 razy na turę)

136. [AI · desc] [WhenUse] 다음 턴에 이 슬롯이 도발치 3 얻음\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 골단 스킬 사용\n[CriticalActivated] 호흡 위력 1당 크리티컬 피해량 +2% (최대 50%)\n크리티컬 피해량 +15%\n 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)
   źródło: Skills_personality-05.json :: dataList[id=1050803].levelList[level=3].desc
   EN: [WhenUse] Gain +3 Aggro to this Skill Slot next turn\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] After getting hit, use 'To Claim Their Bones' Skill\n[CriticalActivated] Deal +2% damage on Critical Hit for every Poise Potency on self (Max 50%)\n+15% Damage on Critical Hit\nDeal +0.5% damage per 1% missing HP on self (Max 25%)
   PL: [WhenUse] Prowokacja tego slotu +3 w następnej turze\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WinDuel] Zyskuje 5 [Breath]\n[DefeatDuel] Po otrzymaniu trafienia używa Umiejętności „Zmiażdżyć kości”\n[CriticalActivated] Zadaje +2% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 50%)\n+15% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% brakującego HP (maks. 25%)

137. [AI · desc] [WhenUse] 다음 턴에 이 슬롯이 도발치 3 얻음\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 골단 스킬 사용\n[CriticalActivated] 호흡 위력 1당 크리티컬 피해량 +3% (최대 75%)\n크리티컬 피해량 +30%\n 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)
   źródło: Skills_personality-05.json :: dataList[id=1050803].levelList[level=4].desc
   EN: [WhenUse] Gain +3 Aggro to this Skill Slot next turn\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] After getting hit, use 'To Claim Their Bones' Skill\n[CriticalActivated] Deal +3% damage on Critical Hit for every Poise Potency on self (Max 75%)\n+30% Damage on Critical Hit\nDeal +0.5% damage per 1% missing HP on self (Max 25%)
   PL: [WhenUse] Prowokacja tego slotu +3 w następnej turze\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WinDuel] Zyskuje 5 [Breath]\n[DefeatDuel] Po otrzymaniu trafienia używa Umiejętności „Zmiażdżyć kości”\n[CriticalActivated] Zadaje +3% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 75%)\n+30% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% brakującego HP (maks. 25%)

138. [AI · desc] 이 스킬에서 적중 시, 입힌 체력 피해량의 50%만큼 체력 회복 (스킬당 최대 85)\n[WhenUse] 메인 대상의 [Laceration] 3당 합 위력 +2 (최대 8)\n[WhenUse] 메인 대상의 [Laceration] 횟수 2당 피해량 +5% (최대 20%)\n[WhenUse] 본인을 제외한 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 2 부여 (최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n[EndSkill] 자신의 [BloodArmorMeursault] 전부 소모\n[EndSkill] 이 스킬로 공격 대상이 사망한 경우, 사망 인원 1명당 혈찬 10 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].desc
   EN: On Hit with this Skill: Heal 50% of the HP damage dealt (max 85 per Skill)\n[WhenUse] Clash Power +2 for every 3 [Laceration] on the main target (max 8)\n[WhenUse] Deal +5% damage for every 2 [Laceration] Count on the main target (max 20%)\n[WhenUse] Apply 2 [BloodArmorMeursault] to (highest Reson.) other allies (max 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n[EndSkill] Consume all [BloodArmorMeursault] on self\n[EndSkill] If this Skill defeated a target, additionally increase Bloodfeast by 10 for every target defeated by this Skill (once per turn)
   PL: Przy trafieniu tą Umiejętnością odzyskuje HP równe 50% zadanych obrażeń HP (maks. 85 na Umiejętność)\n[WhenUse] Moc Starcia +2 za każde 3 [Laceration] głównego celu (maks. 8)\n[WhenUse] Zadaje +5% obrażeń za każde 2 Licznika [Laceration] głównego celu (maks. 20%)\n[WhenUse] Nakłada 2 [BloodArmorMeursault] na (najwyższy Rezonans / N) innych sojuszników (maks. 4 sojuszników; najpierw <La Manchaland>, następnie <Krwiożerca>(Wyżsi Pokrewni); wyłączając sojuszników z maks. stosem)\n[EndSkill] Zużywa całe własne [BloodArmorMeursault]\n[EndSkill] Jeżeli ta Umiejętność pokonała cel, zwiększa Krwawą ucztę dodatkowo o 10 za każdego pokonanego (1 raz na turę)

139. [AI · desc] 이 스킬에서 적중 시, 입힌 체력 피해량의 50%만큼 체력 회복 (스킬당 최대 <style="highlight">100</style>)\n[WhenUse] 메인 대상의 [Laceration] 3당 합 위력 +2 (최대 8)\n[WhenUse] 메인 대상의 [Laceration] 횟수 2당 피해량 <style="highlight">+10% (최대 40%)</style>\n[WhenUse] 본인을 제외한 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 2 부여 (최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n<style="highlight">- 색욕 공명이면, [BloodArmorMeursault] 1 추가 부여</style>\n[EndSkill] 자신의 [BloodArmorMeursault] 전부 소모\n[EndSkill] 이 스킬로 공격 대상이 사망한 경우, 사망 인원 1명당 혈찬 10 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=4].desc
   EN: On Hit with this Skill: Heal 50% of the HP damage dealt (max <style="highlight">100</style> per Skill)\n[WhenUse] Clash Power +2 for every 3 [Laceration] on the main target (max 8)\n[WhenUse] Deal +<style="highlight">10</style>% damage for every 2 [Laceration] Count on the main target (max <style="highlight">40</style>%)\n[WhenUse] Apply 2 [BloodArmorMeursault] to (highest Reson.) other allies (max 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n<style="highlight">- If it was a Lust Reson., apply 1 additional [BloodArmorMeursault]</style>\n[EndSkill] Consume all [BloodArmorMeursault] on self\n[EndSkill] If this Skill defeated a target, additionally increase Bloodfeast by 10 for every target defeated by this Skill (once per turn)
   PL: Przy trafieniu tą Umiejętnością odzyskuje HP równe 50% zadanych obrażeń HP (maks. <style="highlight">100</style> na Umiejętność)\n[WhenUse] Moc Starcia +2 za każde 3 [Laceration] głównego celu (maks. 8)\n[WhenUse] Zadaje +<style="highlight">10</style>% obrażeń za każde 2 Licznika [Laceration] głównego celu (maks. <style="highlight">40</style>%)\n[WhenUse] Nakłada 2 [BloodArmorMeursault] na (najwyższy Rezonans / N) innych sojuszników (maks. 4 sojuszników; najpierw <La Manchaland>, następnie <Krwiożerca>(Wyżsi Pokrewni); wyłączając sojuszników z maks. stosem)\n<style="highlight">- Jeżeli był to Rezonans Żądzy, nakłada dodatkowo 1 [BloodArmorMeursault]</style>\n[EndSkill] Zużywa całe własne [BloodArmorMeursault]\n[EndSkill] Jeżeli ta Umiejętność pokonała cel, zwiększa Krwawą ucztę dodatkowo o 10 za każdego pokonanego (1 raz na turę)

140. [AI · desc] 대상의 [Burst]이 6 이상일 때, 코인 위력 +1\n[WhenUse] 대상의 [Burst]이 15, [Burst] 횟수가 3 이상이면, 이 스킬에서 [Burst]과 [Burst] 횟수를 부여하지 않는 대신 코인 위력 +1\n- 대상이 <혈귀>, <피주머니>면, 추가로 코인 위력 +1\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061002].levelList[level=4].desc
   EN: If target has 6+ [Burst], Coin Power +1\n[WhenUse] If target has 15+ [Burst] and 3+ [Burst] Count: this Skill does not inflict [Burst] or [Burst] Count; instead, gain Coin Power +1\n- If target is a <Bloodfiend> or a <Bloodbag>, gain an additional Coin Power +1\n[WinDuel] Inflict +1 [Burst] Count
   PL: Jeżeli cel ma 6+ [Burst], Moc Monet +1\n[WhenUse] Jeżeli cel ma 15+ [Burst] Mocy i 3+ Licznika [Burst], ta Umiejętność nie nakłada [Burst] ani Licznika [Burst]; zamiast tego zyskuje Moc Monet +1\n- Jeżeli cel jest <Krwiożercą> albo <Bukłakiem Krwi>, zyskuje dodatkowo Moc Monet +1\n[WinDuel] Zwiększa Licznik [Burst] celu o 1

141. [AI · desc] 대상의 [Burst]이 6 이상일 때, 코인 위력 +1\n[WhenUse] 대상의 [Burst]이 15, [Burst] 횟수가 3 이상이면, 이 스킬에서 [Burst]과 [Burst] 횟수를 부여하지 않는 대신 코인 위력 +1\n- 대상이 <혈귀>, <피주머니>면, 추가로 코인 위력 +1\n[WinDuel] [Burst] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061003].levelList[level=4].desc
   EN: If target has 6+ [Burst], Coin Power +1\n[WhenUse] If target has 15+ [Burst] and 3+ [Burst] Count: this Skill does not inflict [Burst] or [Burst] Count; instead, gain Coin Power +1\n- If target is a <Bloodfiend> or a <Bloodbag>, gain an additional Coin Power +1\n[WinDuel] Inflict +2 [Burst] Count
   PL: Jeżeli cel ma 6+ [Burst], Moc Monet +1\n[WhenUse] Jeżeli cel ma 15+ [Burst] Mocy i 3+ Licznika [Burst], ta Umiejętność nie nakłada [Burst] ani Licznika [Burst]; zamiast tego zyskuje Moc Monet +1\n- Jeżeli cel jest <Krwiożercą> albo <Bukłakiem Krwi>, zyskuje dodatkowo Moc Monet +1\n[WinDuel] Zwiększa Licznik [Burst] celu o 2

142. [AI · desc] 턴 시작 시 [Bullet]이 0이면, '그림자의 건너편'으로 변경됨\n[OnSucceedEvade] [Breath] 1 얻음 (턴 당 3회)
   źródło: Skills_personality-06.json :: dataList[id=1061104].levelList[level=1].desc
   EN: Turn Start: at 0 [Bullet], activate 'Beyond the Shadow' instead\n[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)
   PL: Na początku tury przy 0 [Bullet] stosuje się jako „Po drugiej stronie cienia”\n[OnSucceedEvade] Zyskuje 1 [Breath] (3 razy na turę)

143. [AI · desc] 턴 시작 시 [Bullet]이 0이면, '그림자의 건너편'으로 변경됨\n[OnSucceedEvade] [Breath] 1 얻음 (턴 당 <style="highlight">5</style>회)
   źródło: Skills_personality-06.json :: dataList[id=1061104].levelList[level=4].desc
   EN: Turn Start: at 0 [Bullet], activate 'Beyond the Shadow' instead\n[OnSucceedEvade] Gain 1 [Breath] (<style="highlight">5</style> times per turn)
   PL: Na początku tury przy 0 [Bullet] stosuje się jako „Po drugiej stronie cienia”\n[OnSucceedEvade] Zyskuje 1 [Breath] (maks. <style="highlight">5</style> razy na turę)

144. [AI · desc] 이 스킬은 수비 스킬을 발동시키지 않음\n\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 1 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].desc
   EN: This Skill does not trigger Defense Skills\n\n[WhenUse] Gain 3 [Breath] and +1 [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL: Ta Umiejętność nie uruchamia Umiejętności obrony\n\n[WhenUse] Zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 1\n\n[EndSkill] Wśród sojuszniczych Watah Heishou zdolnych do działania wybiera 1 jednostkę z najmniejszym stosem [HeishouComboCount], nakłada [HeishouComboCount], po czym rozkazuje [HeishouCombo]. (1 raz na turę)\n- Po zakończeniu [HeishouCombo] Władca Hongyuan Hong Lu uruchamia „Wytyczę drogę władcy”\n- Jeżeli [HeishouCombo] się nie uruchomiło albo Tożsamość wykonująca kombinację zostanie Przełamana albo pokonana przed jego zakończeniem, zamiast tego używa „Samotny Stand: Poświęcenie, by Zdobyć Ogród”

145. [AI · desc] 이 스킬은 수비 스킬을 발동시키지 않음\n\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합 4 당, 코인 위력 +1 (최대 3)</style>\n[WhenUse] [Breath] <style="highlight">5</style> 얻음, [Breath] 횟수 <style="highlight">3</style> 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].desc
   EN: This Skill does not trigger Defense Skills\n\n<style="highlight">[WhenUse] Coin Power +1 for every 4 ([Burst] on target + [Breath] on self) (max 3)</style>\n[WhenUse] Gain <style="highlight">5</style> [Breath] and +<style="highlight">3</style> [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL: Ta Umiejętność nie uruchamia Umiejętności obrony\n\n<style="highlight">[WhenUse] Moc Monet +1 za każde 4 (suma [Burst] celu i własnego [Breath]) (maks. 3)</style>\n[WhenUse] Zyskuje <style="highlight">5</style> [Breath] i zwiększa Licznik [Breath] o <style="highlight">3</style>\n\n[EndSkill] Wśród sojuszniczych Watah Heishou zdolnych do działania wybiera 1 jednostkę z najmniejszym stosem [HeishouComboCount], nakłada [HeishouComboCount], po czym rozkazuje [HeishouCombo]. (1 raz na turę)\n- Po zakończeniu [HeishouCombo] Władca Hongyuan Hong Lu uruchamia „Wytyczę drogę władcy”\n- Jeżeli [HeishouCombo] się nie uruchomiło albo Tożsamość wykonująca kombinację zostanie Przełamana albo pokonana przed jego zakończeniem, zamiast tego używa „Samotny Stand: Poświęcenie, by Zdobyć Ogród”

146. [AI · desc] [OnSucceedAttack] 대상의 부정적인 효과가 5개 이상이면, 대상에게 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1061402].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1061402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has 5+ types of negative effects, use "Installation Art no. 3: Improvised Ribcage" Skill against the target (once per turn)
   PL: [OnSucceedAttack] Jeżeli cel ma 5+ rodzajów negatywnych efektów, używa na celu Umiejętności „Instalacja nr 3: “Prowizoryczna klatka żeber”” (1 raz na turę)

147. [AI · desc] [DuelCounter]\n<style="highlight">자신의 [ChargeNoirAlly] 위력 2당 피해량 +25% (최대 75%)</style>\n[StartBattle] 자신에게 [SupportProtect]가 없으면, [SupportProtect] 1 얻음\n<style="highlight">[BeforeUse] 자신에게 [TimeToListenHonglu]이 있으면, ‘끔찍한 반복 재생’으로 발동됨 (전투당 1회)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력 3당 코인 위력 +1 (최대 2)</style>\n[WhenUse] <style="highlight">(자신의 [ChargeNoirAlly] 위력 x 3)</style>만큼 [NoirBindArmorAlly] 얻음 (스킬당 최대 <style="highlight">15</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=4].desc
   EN: [DuelCounter]\n<style="highlight">Deal +25% damage for every 2 [ChargeNoirAlly] Potency on self (max 75%)</style>\n[StartBattle] If this unit does not have [SupportProtect], gain 1 [SupportProtect]\n<style="highlight">[BeforeUse] If this unit has [TimeToListenHonglu], activate "Horribly Infinite Replay" instead (once per Encounter)\n[WhenUse] Coin Power +1 for every 3 [ChargeNoirAlly] Potency on self (max 2)</style>\n[WhenUse] <style="highlight">Gain ([ChargeNoirAlly] Potency on self x 3) [NoirBindArmorAlly]</style> (max <style="highlight">15</style> per Skill)\n[WhenUse] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count
   PL: [DuelCounter]\n<style="highlight">Zadaje +25% obrażeń za każde 2 Mocy [ChargeNoirAlly] (maks. 75%)</style>\n[StartBattle] Jeżeli nie ma [SupportProtect], zyskuje 1 [SupportProtect]\n<style="highlight">[BeforeUse] Jeżeli ma [TimeToListenHonglu], stosuje się jako „Straszliwa nieskończona powtórka” (1 raz na spotkanie)\n[WhenUse] Moc Monet +1 za każde 3 Mocy [ChargeNoirAlly] (maks. 2)</style>\n[WhenUse] <style="highlight">Zyskuje (3 x Moc własnego [ChargeNoirAlly])</style> [NoirBindArmorAlly] (maks. <style="highlight">15</style> na Umiejętność)\n[WhenUse] Zwiększa własny Licznik [ChargeNoirAlly] o <style="highlight">4</style>

148. [AI · desc] [WinDuel] 정신력 10 회복\n[BeforeUse] 자신에게 [NightPathfinding]이 있으면, '비탄하고, 애탄하며, 파탄하라'로 발동됨\n[WhenUse] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n자신의 [Coffin] 1당 피해량 +7% (최대 70%)\n[WhenUse] [Coffin] 1 얻음\n[EndSkill] 이 스킬 공격으로 대상 처치시 [Coffin] 2 얻음
   źródło: Skills_personality-07.json :: dataList[id=1071003].levelList[level=3].desc
   EN: [WinDuel] Heal 10 SP\n[BeforeUse] If this unit has [NightPathfinding], activate 'Lament, Mourn, and Despair' instead\n[WhenUse] Coin Power +1 for every 6 [Sinking] on target (max 2)\nDeal +7% damage for every [Coffin] on self (max 70%)\n[WhenUse] Gain 1 [Coffin]\n[EndSkill] If this Skill attack kills the target, gain 2 [Coffin]
   PL: [WinDuel] Odzyskuje 10 Poczytalności\n[BeforeUse] Jeżeli ma [NightPathfinding], stosuje się jako „Lamentuj, opłakuj i rozpaczaj”\n[WhenUse] Moc Monet +1 za każde 6 [Sinking] celu (maks. 2)\nZadaje +7% obrażeń za każde 1 [Coffin] (maks. 70%)\n[WhenUse] Zyskuje 1 [Coffin]\n[EndSkill] Jeżeli atak tej Umiejętności zabija cel, zyskuje 2 [Coffin]

149. [AI · desc] [WinDuel] 정신력 10 회복\n[BeforeUse] 자신에게 [NightPathfinding]이 있으면, '비탄하고, 애탄하며, 파탄하라'로 발동됨\n[WhenUse] 대상의 [Sinking] <style="highlight">3 당</style> 코인 위력 +1 (최대 <style="highlight">4</style>)\n자신의 [Coffin] 1당 피해량 +12% (최대 120%)\n[WhenUse] [Coffin] 1 얻음\n[EndSkill] 이 스킬 공격으로 대상 처치시 [Coffin] 2 얻음
   źródło: Skills_personality-07.json :: dataList[id=1071003].levelList[level=4].desc
   EN: [WinDuel] Heal 10 SP\n[BeforeUse] If this unit has [NightPathfinding], activate 'Lament, Mourn, and Despair' instead\n[WhenUse] Coin Power +1 for <style="highlight">every 3</style> [Sinking] on target (max <style="highlight">4</style>)\nDeal +12% damage for every [Coffin] on self (max 120%)\n[WhenUse] Gain 1 [Coffin]\n[EndSkill] If this Skill attack kills the target, gain 2 [Coffin]
   PL: [WinDuel] Odzyskuje 10 Poczytalności\n[BeforeUse] Jeżeli ma [NightPathfinding], stosuje się jako „Lamentuj, opłakuj i rozpaczaj”\n[WhenUse] Moc Monet +1 za <style="highlight">każde 3</style> [Sinking] celu (maks. <style="highlight">4</style>)\nZadaje +12% obrażeń za każde 1 [Coffin] (maks. 120%)\n[WhenUse] Zyskuje 1 [Coffin]\n[EndSkill] Jeżeli atak tej Umiejętności zabija cel, zyskuje 2 [Coffin]

150. [AI · desc] [DuelCounter]\n<style="highlight">[BeforeUse] [NightPathfinding]이 있고 정신력이 15 이상이면, 비탄하고, 애탄하며, 파탄하라로 반격함 (턴 당 1회 발동)</style>\n[StartBattle] [NightPathfinding]이 없으면, 다음 턴에 [NightPathfinding]을 1 얻음 (턴 당 1회 발동)\n<style="highlight">[WhenUse] 대상의 [Sinking]이 6 이상이면, 코인 위력 +1</style>\n[EndBattle] [NightPathfinding]이 있으면 제거함
   źródło: Skills_personality-07.json :: dataList[id=1071004].levelList[level=3].desc
   EN: [DuelCounter]\n<style="highlight">[BeforeUse] If this unit has [NightPathfinding] and has 15+ SP, use 'Lament, Mourn, and Despair' as Counter (once per turn)</style>\n[StartBattle] If this unit does not have [NightPathfinding], gain 1 [NightPathfinding] next turn (once per turn)\n<style="highlight">[WhenUse] If target has 6+ [Sinking], Coin Power +1</style>\n[EndBattle] If this unit has [NightPathfinding], lose [NightPathfinding]
   PL: [DuelCounter]\n<style="highlight">[BeforeUse] Jeżeli ma [NightPathfinding] i 15+ Poczytalności, odpowiada Kontrą „Lamentuj, opłakuj i rozpaczaj” (1 raz na turę)</style>\n[StartBattle] Jeżeli nie ma [NightPathfinding], zyskuje 1 [NightPathfinding] w następnej turze (1 raz na turę)\n<style="highlight">[WhenUse] Jeżeli cel ma 6+ [Sinking], Moc Monet +1</style>\n[EndBattle] Jeżeli ma [NightPathfinding], traci [NightPathfinding]

151. [AI · desc] [DuelCounter]\n[BeforeUse] [NightPathfinding]이 있고 정신력이 15 이상이면, '비탄하고, 애탄하며, 파탄하라'로 반격함 (턴 당 1회 발동)\n[StartBattle] [NightPathfinding]이 없으면, 다음 턴에 [NightPathfinding]을 1 얻음 (턴 당 1회 발동)\n[WhenUse] 대상의 [Sinking] <style="highlight">3 당</style> 코인 위력 +1 <style="highlight">(최대 2)</style>\n<style="highlight">[WinDuel] (합 횟수/ 3)만큼 다음 턴에 [AttackUp]를 얻음 (최대 3, 턴 당 1회 발동)</style>\n[EndBattle] [NightPathfinding]이 있으면 제거함
   źródło: Skills_personality-07.json :: dataList[id=1071004].levelList[level=4].desc
   EN: [DuelCounter]\n[BeforeUse] If this unit has [NightPathfinding] and has 15+ SP, use 'Lament, Mourn, and Despair' as Counter (once per turn)\n[StartBattle] If this unit does not have [NightPathfinding], gain 1 [NightPathfinding] next turn (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 3 [Sinking] on target (max 2)</style>\n<style="highlight">[WinDuel] Gain [AttackUp] next turn equal to (# of Clashes/3) (max 3, once per turn)</style>\n[EndBattle] If this unit has [NightPathfinding], lose [NightPathfinding]
   PL: [DuelCounter]\n[BeforeUse] Jeżeli ma [NightPathfinding] i 15+ Poczytalności, odpowiada Kontrą „Lamentuj, opłakuj i rozpaczaj” (1 raz na turę)\n[StartBattle] Jeżeli nie ma [NightPathfinding], zyskuje 1 [NightPathfinding] w następnej turze (1 raz na turę)\n[WhenUse] <style="highlight">Moc Monet +1 za każde 3 [Sinking] celu (maks. 2)</style>\n<style="highlight">[WinDuel] Zyskuje w następnej turze [AttackUp] równy (liczba Starć / 3) (maks. 3, 1 raz na turę)</style>\n[EndBattle] Jeżeli ma [NightPathfinding], traci [NightPathfinding]

152. [AI · desc] [BeforeUse] 자신에게 [Bullet_LogicAtelier]가 있으면, '로직 아틀리에제 고속분쇄탄'으로 발동\n대상의 속도가 자신보다 느리면, 대상과의 속도 차이 1 당 피해량 +10% (최대 50%)\n[WhenUse] [Breath] 5 얻음\n[WhenUse] [LogicAtelierAM]을 전부 소모하여 (소모한 수치 x 2)만큼 호흡 위력을 얻고, 피해량 +(소모한 수치 x 12.5)%
   źródło: Skills_personality-07.json :: dataList[id=1071103].levelList[level=3].desc
   EN: [BeforeUse] If this unit has [Bullet_LogicAtelier], activate 'AL-HV Pulverisation Round' instead\nIf this unit's Speed is faster than the target's, deal +10% damage for every 1 Speed difference (max 50%)\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Consume all [LogicAtelierAM] on self, gain (value consumed x 2) Poise Potency, and deal +(value consumed x 12.5)% damage
   PL: [BeforeUse] Jeżeli ma [Bullet_LogicAtelier], stosuje się jako „Pocisk miażdżący HV Logic Atelier”\nJeżeli Szybkość celu jest niższa niż Szybkość tej jednostki, zadaje +10% obrażeń za każde 1 różnicy Szybkości (maks. 50%)\n[WhenUse] Zyskuje 5 [Breath]\n[WhenUse] Zużywa całe [LogicAtelierAM], zyskując Moc [Breath] równą (zużyta wartość x 2) i zadając +(zużyta wartość x 12.5)% obrażeń

153. [AI · desc] [BeforeUse] 자신에게 [Bullet_LogicAtelier]가 있으면, '로직 아틀리에제 고속분쇄탄'으로 발동\n대상의 속도가 자신보다 느리면, 대상과의 속도 차이 1 당 피해량 +10% (최대 50%)\n[WhenUse] [Breath] 5 얻음\n[WhenUse] [LogicAtelierAM]을 전부 소모하여 (소모한 수치 x 2)만큼 호흡 위력을 얻고, 피해량 +(소모한 수치 x 12.5)%\n<style="highlight">[EndSkill] 자신의 [Breath] 횟수 2 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071103].levelList[level=4].desc
   EN: [BeforeUse] If this unit has [Bullet_LogicAtelier], activate 'AL-HV Pulverisation Round' instead\nIf this unit's Speed is faster than the target's, deal +10% damage for every 1 Speed difference (max 50%)\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Consume all [LogicAtelierAM] on self, gain (value consumed x 2) Poise Potency, and deal +(value consumed x 12.5)% damage\n<style="highlight">[EndSkill] Gain +2 [Breath] Count</style>
   PL: [BeforeUse] Jeżeli ma [Bullet_LogicAtelier], stosuje się jako „Pocisk miażdżący HV Logic Atelier”\nJeżeli Szybkość celu jest niższa niż Szybkość tej jednostki, zadaje +10% obrażeń za każde 1 różnicy Szybkości (maks. 50%)\n[WhenUse] Zyskuje 5 [Breath]\n[WhenUse] Zużywa całe [LogicAtelierAM], zyskując Moc [Breath] równą (zużyta wartość x 2) i zadając +(zużyta wartość x 12.5)% obrażeń\n<style="highlight">[EndSkill] Zwiększa własny Licznik [Breath] o 2</style>

154. [AI · desc] 턴 시작시 탄환이 0이면 '엄폐'로 변경됨\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071104].levelList[level=1].desc
   EN: Turn Start: At 0 Ammo, this Skill activates as 'Taking Cover' instead\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: Na początku tury przy 0 amunicji stosuje się jako „Za osłoną”\n[WhenUse] Jeżeli Tożsamość Rep Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

155. [AI · desc] 턴 시작시 탄환이 0이면 '엄폐'로 변경됨\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n<style="highlight">[OnSucceedEvade] [Breath] 3 얻음 (턴 당 최대 3회)</style>\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071104].levelList[level=4].desc
   EN: Turn Start: At 0 Ammo, this Skill activates as 'Taking Cover' instead\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 3 [Breath] (3 times per turn)</style>\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: Na początku tury przy 0 amunicji stosuje się jako „Za osłoną”\n[WhenUse] Jeżeli Tożsamość Rep Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje 3 [Breath] (maks. 3 razy na turę)</style>\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

156. [AI · desc] [CanDuelGuard]\n[StartBattle] 자신의 [Charge] 횟수가 15 미만이면, 아래 효과 발동\n- 다음 턴에 [WOverCharge] 얻음 (턴당 1회)\n- 턴 종료 시 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투 당 1회)\n<style="highlight">- 턴 종료 시 '공간 절단 - CCA 오버드라이브' 1개를 다음 턴에 사용할 스킬 목록에 추가함 (턴당 1회)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=4].desc
   EN: [CanDuelGuard]\n[StartBattle] At less than 15 [Charge] Count, gain the following effects:\n- Gain [WOverCharge] next turn (max 1 per turn)\n- Turn End: Remove this unit's first Stagger Threshold (once per Encounter)\n<style="highlight">- Turn End: Add 1 Rip Space - CCA Overdrive to the list of Skills for the next upcoming turn (once per turn)</style>
   PL: [CanDuelGuard]\n[StartBattle] Przy mniej niż 15 Licznika [Charge] uruchamia poniższe efekty:\n- Zyskuje [WOverCharge] w następnej turze (maks. 1 na turę)\n- Na koniec tury usuwa pierwszy Próg Przełamania tej jednostki (1 raz na spotkanie)\n<style="highlight">- Na koniec tury dodaje 1 „Rozdarcie przestrzeni - CCA Overdrive” do listy Umiejętności na następną turę (1 raz na turę)</style>

157. [AI · desc] <style="highlight">[StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 ‘내 헤어쿠포오오오온!!!!’ 스킬을 사용함. (조작 패널의 왼쪽 슬롯 스킬부터 발동, 턴당 최대 2회 발동)\n[StartBattle] 자신을 포함한 정신력이 가장 낮은 중지 소속 아군 3명의 정신력 (질투 공명 수 + 3)만큼 회복 (턴당 1회, 최대 10. 정신력이 -40 이하인 아군 제외)</style>\n[StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=4].desc
   EN: <style="highlight">[StartBattle] At 6+ sum of Envy A-Reson., use "MY HAIR COUPOOOOOOOOOOONS!!!!" Skill as Counter (Activates from the leftmost Skill Slot. Activates 2 times per turn)\n[StartBattle] Heal (Envy Reson. + 3) SP for 3 of The Middle-faction allies that have the lowest SP (including this unit; once per turn, max 10 SP; excluding allies at -40 or lower SP)</style>\n[StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Przy 6+ sumie Pełnych Rezonansów Zazdrości odpowiada Kontrą Umiejętnością „MOJE KUPONY DO FRYZJEEEEEEERA!!!!” (uruchamia od Umiejętności lewego slotu na panelu; maks. 2 razy na turę)\n[StartBattle] Odzyskuje (Rezonans Zazdrości + 3) Poczytalności dla 3 Tożsamości frakcji Środkowego z najniższą Poczytalnością (łącznie z tą jednostką; 1 raz na turę, maks. 10 Poczytalności; wyłączając sojuszników z Poczytalnością -40 lub niższą)</style>\n[StartBattle] Zyskuje Tarczę równą 25% brakującego HP (1 raz na turę)

158. [AI · desc] <style="highlight">[StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 ‘바이올렛 브레이크 슬램’ 사용함\n(조작 패널의 왼쪽 슬롯부터 발동. 턴당 최대 2회 발동)</style>\n[StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=4].desc
   EN: <style="highlight">[StartBattle] At 6+ sum of Envy A-Reson., use 'Violet~ Breaking Slam' as Counter\n(Activates from the leftmost Skill Slot. Activates 2 times per turn)</style>\n[StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Przy 6+ sumie Pełnych Rezonansów Zazdrości odpowiada Kontrą „Fioletowe~ łamiące walnięcie”\n(uruchamia od najbardziej lewego slotu na panelu; maks. 2 razy na turę)</style>\n[StartBattle] Zyskuje Tarczę równą 25% brakującego HP (1 raz na turę)

159. [AI · desc] [StartBattle] [DevyatDimensionalSack]가 15 이상이면, ‘이건... 잠시 전략적 휴식이야!’로 발동함 (턴 당 1회)\n[StartBattle] 이 스킬로 발동 예정인 경우, 자신의 최대 체력의 ([DevyatDimensionalSack]/2)%만큼 보호막을 얻음 (최대 15%, 턴 당 1회)\n[WhenUse] [DevyatDimensionalSack] 2 얻음 (턴 당 1회)\n- [DevyatDimensionalSack]가 15 미만이면, [DevyatDimensionalSack] 1 추가로 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091004].levelList[level=1].desc
   EN: [StartBattle] At 15+ [DevyatDimensionalSack], activate 'Just... a Strategic Time Off!' instead (once per turn)\n[StartBattle] If this Skill is to be activated, gain ([DevyatDimensionalSack]/2)% of this unit's max HP as Shield (max 15%, once per turn)\n[WhenUse] Gain 2 [DevyatDimensionalSack] (once per turn)\n- At less than 15 [DevyatDimensionalSack], gain 1 additional [DevyatDimensionalSack]
   PL: [StartBattle] Przy 15+ [DevyatDimensionalSack] stosuje się jako „To tylko… strategiczna przerwa!” (1 raz na turę)\n[StartBattle] Jeżeli ma zostać użyta, zyskuje Tarczę równy ([DevyatDimensionalSack]/2)% Maks. HP (maks. 15%, 1 raz na turę)\n[WhenUse] Zyskuje 2 [DevyatDimensionalSack] (1 raz na turę)\n- Jeżeli ma mniej niż 15 [DevyatDimensionalSack], dodatkowo zyskuje 1 [DevyatDimensionalSack]

160. [AI · desc] [StartBattle] [DevyatDimensionalSack]가 15 이상이면, ‘이건... 잠시 전략적 휴식이야!’로 발동함 (턴 당 1회)\n[StartBattle] 이 스킬로 발동 예정인 경우, 자신의 최대 체력의 <style="highlight">([DevyatDimensionalSack])%</style>만큼 보호막을 얻음 (최대 <style="highlight">25%</style>, 턴 당 1회)\n[WhenUse] [DevyatDimensionalSack] 2 얻음 (턴 당 1회)\n- [DevyatDimensionalSack]가 15 미만이면, [DevyatDimensionalSack] 1 추가로 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091004].levelList[level=4].desc
   EN: [StartBattle] At 15+ [DevyatDimensionalSack], activate 'Just... a Strategic Time Off!' instead (once per turn)\n[StartBattle] If this Skill is to be activated, gain <style="highlight">([DevyatDimensionalSack])%</style> of this unit's max HP as Shield (max <style="highlight">25%</style>, once per turn)\n[WhenUse] Gain 2 [DevyatDimensionalSack] (once per turn)\n- At less than 15 [DevyatDimensionalSack], gain 1 additional [DevyatDimensionalSack]
   PL: [StartBattle] Przy 15+ [DevyatDimensionalSack] stosuje się jako „To tylko… strategiczna przerwa!” (1 raz na turę)\n[StartBattle] Jeżeli ma zostać użyta, zyskuje Tarczę równy <style="highlight">([DevyatDimensionalSack])%</style> Maks. HP (maks. <style="highlight">25%</style>, 1 raz na turę)\n[WhenUse] Zyskuje 2 [DevyatDimensionalSack] (1 raz na turę)\n- Jeżeli ma mniej niż 15 [DevyatDimensionalSack], dodatkowo zyskuje 1 [DevyatDimensionalSack]

161. [AI · desc] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n[BeforeUse] 대상의 부정적인 효과가 6개 이상이면,\n‘네 피부 아래 맥동하는 붉은 색감을 거칠게’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].desc
   EN: If target has [IntenseColorsRodion], deal +20% damage\n[BeforeUse] If target has 6+ types of negative effect, activate as "Burst Forth the Pulsing Crimson under Your Skin" (once per turn)\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)
   PL: Jeżeli cel ma [IntenseColorsRodion], zadaje +20% obrażeń\n[BeforeUse] Jeżeli cel ma 6+ rodzajów negatywnych efektów, stosuje się jako „Wyrwij spod skóry pulsującą czerwień” (1 raz na turę)\n[WhenUse] Moc Monet +1 za każde 4 (suma [Laceration] i [Sinking] celu) (maks. 2)

162. [AI · desc] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +20% (최대 60%)</style>\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n[BeforeUse] 대상의 부정적인 효과가 6개 이상이면,\n‘네 피부 아래 맥동하는 붉은 색감을 거칠게’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=4].desc
   EN: <style="highlight">Deal +20% damage for every type of negative effect on target (max 60%)</style>\nIf target has [IntenseColorsRodion], deal +20% damage\n[BeforeUse] If target has 6+ types of negative effect, activate as "Burst Forth the Pulsing Crimson under Your Skin" (once per turn)\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)
   PL: <style="highlight">Zadaje +20% obrażeń za każdy 1 rodzaj negatywnego efektu na celu (maks. 60%)</style>\nJeżeli cel ma [IntenseColorsRodion], zadaje +20% obrażeń\n[BeforeUse] Jeżeli cel ma 6+ rodzajów negatywnych efektów, stosuje się jako „Wyrwij spod skóry pulsującą czerwień” (1 raz na turę)\n[WhenUse] Moc Monet +1 za każde 4 (suma [Laceration] i [Sinking] celu) (maks. 2)

163. [AI · desc] 대상의 [Combustion]이 10 이상이면, 코인 위력 +1\n자신이 불안정 E.G.O 상태면, 타오르는 일격으로 발동됨\n[WinDuel] 정신력 10 회복\n[DefeatDuel] 정신력 10 감소
   źródło: Skills_personality-10.json :: dataList[id=1100903].levelList[level=3].desc
   EN: If target has 10+ [Combustion], Coin Power +1\nWhen in a Volatile E.G.O State, activate Blazing[TabExplain] Strike instead\n[WinDuel] Heal 10 SP\n[DefeatDuel] Lose 10 SP
   PL: Jeżeli cel ma 10+ [Combustion], Moc Monet +1\nJeżeli jest w stanie Niestabilnego E.G.O, stosuje się jako „Płonący cios”[TabExplain]\n[WinDuel] Odzyskuje 10 Poczytalności\n[DefeatDuel] Traci 10 Poczytalności

164. [AI · desc] <style="highlight">대상의 [Combustion] 7 당 코인 위력 +1 (최대 2)</style>\n자신이 불안정 E.G.O 상태면, 타오르는 일격으로 발동됨\n[WinDuel] 정신력 10 회복\n[DefeatDuel] 정신력 10 감소
   źródło: Skills_personality-10.json :: dataList[id=1100903].levelList[level=4].desc
   EN: <style="highlight">Coin Power +1 for every 7 [Combustion] on target (max 2)</style>\nWhen in a Volatile E.G.O state, activate Blazing[TabExplain] Strike instead\n[WinDuel] Heal 10 SP\n[DefeatDuel] Lose 10 SP
   PL: <style="highlight">Moc Monet +1 za każde 7 [Combustion] celu (maks. 2)</style>\nJeżeli jest w stanie Niestabilnego E.G.O, stosuje się jako „Płonący cios”[TabExplain]\n[WinDuel] Odzyskuje 10 Poczytalności\n[DefeatDuel] Traci 10 Poczytalności

165. [AI · desc] [StartBattle] [DevyatDimensionalSackSinclair]가 15 이상이면, '자, 잠깐 정비 좀 할게요...!' 으로 발동함 (턴 당 1회)\n[StartBattle] 이 스킬로 발동 예정인 경우, 자신의 최대 체력의 ([DevyatDimensionalSackSinclair]/2)% 만큼 보호막을 얻음 (최대 15%, 턴 당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101104].levelList[level=1].desc
   EN: [StartBattle] At 15+ [DevyatDimensionalSackSinclair], activate 'W-wait, I need to do some maintenance...!.' instead (once per turn)\n[StartBattle] If this Skill is to be activated, gain ([DevyatDimensionalSackSinclair] / 2)% of this unit's max HP as Shield (max 15%, once per turn)
   PL: [StartBattle] Przy 15+ [DevyatDimensionalSackSinclair] stosuje się jako „C-chwileczkę, muszę coś naprawić…!” (1 raz na turę)\n[StartBattle] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą ([DevyatDimensionalSackSinclair]/2)% Maks. HP (maks. 15%, 1 raz na turę)

166. [AI · desc] [StartBattle] [DevyatDimensionalSackSinclair]가 15 이상이면, '자, 잠깐 정비 좀 할게요...!' 으로 발동함 (턴 당 1회)\n[StartBattle] 이 스킬로 발동 예정인 경우, 자신의 최대 체력의 <style="highlight">([DevyatDimensionalSackSinclair])</style>% 만큼 보호막을 얻음 (최대 <style="highlight">25</style>%, 턴 당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101104].levelList[level=4].desc
   EN: [StartBattle] At 15+ [DevyatDimensionalSackSinclair], activate 'W-wait, I need to do some maintenance...!' instead (once per turn)\n[StartBattle] If this Skill is to be activated, gain <style="highlight">([DevyatDimensionalSackSinclair])%</style> of this unit's max HP as Shield (max <style="highlight">25%</style>, once per turn)
   PL: [StartBattle] Przy 15+ [DevyatDimensionalSackSinclair] stosuje się jako „C-chwileczkę, muszę coś naprawić…!” (1 raz na turę)\n[StartBattle] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą <style="highlight">([DevyatDimensionalSackSinclair])</style>% Maks. HP (maks. <style="highlight">25</style>%, 1 raz na turę)

167. [AI · desc] <style="highlight">[StartBattle] 질투 완전 공명 수의 합에 따라 효과가 변경됨\n- 4 이상이면, 반격 시 '배로 먹여주마'를 사용함\n- 6 이상이면, 반격 시 '똑똑히 새겨라'를 사용함\n(조작 패널의 왼쪽 슬롯 스킬부터 발동, 턴당 최대 2회 발동)</style>\n[StartBattle] 잃은 체력의 <style="highlight">30%</style>만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101204].levelList[level=4].desc
   EN: <style="highlight">[StartBattle] Skill behavior changes based on the sum of Envy A-Reson.:\n- At 4+ sum of A-Reson., use 'Payback with Interest' as Counter\n- At 6+ sum of A-Reson., use 'Write 'em all down' as Counter\n(Activates from the leftmost Skill Slot. Activates 2 times per turn)</style>\n[StartBattle] Gain <style="highlight">30%</style> of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Zachowanie Umiejętności zmienia się zależnie od sumy Pełnych Rezonansów Zazdrości:\n- Przy sumie 4+ stosuje „Odpłacę z procentem” jako Kontrę\n- Przy sumie 6+ stosuje „Zapisz to sobie dobrze” jako Kontrę\n(uruchamia się od lewego slotu na panelu; maks. 2 razy na turę)</style>\n[StartBattle] Zyskuje Tarczę równą <style="highlight">30%</style> brakującego HP (1 raz na turę)

168. [AI · desc] [WhenUse] [Breath] 1 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].desc
   EN: [WhenUse] Gain 1 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Zyskuje 1 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

169. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">2</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=2].desc
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">2</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: <style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. 2)</style>\n[WhenUse] Zyskuje <style="highlight">2</style> [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">2</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

170. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=4].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +2\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

171. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage
   PL: [WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń

172. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=4].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage
   PL: [WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">30%</style> obrażeń

173. [AI · desc] <style="highlight">[StartBattle] 대상의 [WedgeMarkYellow]가 4 이상이면, 대신 ‘빠르고 확실하게 꿰뚫어주마’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] <style="highlight">2</style> 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=3].desc
   EN: <style="highlight">[StartBattle] If target has 4+ [WedgeMarkYellow], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)</style>\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain <style="highlight">2</style> [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: <style="highlight">[StartBattle] Jeżeli cel ma 4+ [WedgeMarkYellow], zamiast tego stosuje „Przebiję cię szybko i pewnie” (1 raz na turę; uruchamia się także przy atakach nieopartych)</style>\n[WhenUse] Przy Mocy [Breath] 6 lub wyższej Moc Monet +1\n[OnSucceedEvade] Zyskuje <style="highlight">2</style> [Breath] (3 razy na turę)\n[OnBattleEnd] Jeżeli w tej turze nie zyskała [BattleFieldKnow] efektami Umiejętności, zyskuje 1 [BattleFieldKnow] (1 raz na turę)

174. [AI · desc] [StartBattle] 대상의 [WedgeMarkYellow]가 4 이상이면, 대신 ‘빠르고 확실하게 꿰뚫어주마’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 3회)\n<style="highlight">[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=4].desc
   EN: [StartBattle] If target has 4+ [WedgeMarkYellow], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 2 [Breath] (3 times per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)</style>\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: [StartBattle] Jeżeli cel ma 4+ [WedgeMarkYellow], zamiast tego stosuje „Przebiję cię szybko i pewnie” (1 raz na turę; uruchamia się także przy atakach nieopartych)\n[WhenUse] Przy Mocy [Breath] 6 lub wyższej Moc Monet +1\n[OnSucceedEvade] Zyskuje 2 [Breath] (3 razy na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje 1 [Agility] w następnej turze (1 raz na turę)</style>\n[OnBattleEnd] Jeżeli w tej turze nie zyskała [BattleFieldKnow] efektami Umiejętności, zyskuje 1 [BattleFieldKnow] (1 raz na turę)

175. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku\nMoc Starcia +1 za każde 2 [WedgeMarkYellow] celu (maks. 4)\n[WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń\n[EndSkill] Usuwa cały [WedgeMarkYellow] celu\n[EndSkill] Sojusznik Tożsamości Szef <noparse>Biura Klin</noparse> Outis zyskuje 3 [ComboWedge]

176. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=4].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku\nMoc Starcia +1 za każde 2 [WedgeMarkYellow] celu (maks. 4)\n[WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klin</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">30%</style> obrażeń\n[EndSkill] Usuwa cały [WedgeMarkYellow] celu\n[EndSkill] Sojusznik Tożsamości Szef <noparse>Biura Klin</noparse> Outis zyskuje 3 [ComboWedge]

177. [AI · desc] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n<style="highlight">[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘배떼지를 갈라주지’로 발동됨</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=3].desc
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n<style="highlight">[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "I'll Gut You Like a Fish"</style>\n[WhenUse] Heal 5 SP
   PL: Moc Monet +1 za każde 6 (suma [Combustion] i [Laceration] celu) (maks. 2)\n<style="highlight">[BeforeUse] Jeżeli jej miecz jest w stanie [MiddleFatherSwordFourOutis], uruchamia się jako „Wypatroszę cię jak rybę”</style>\n[WhenUse] Odzyskuje 5 Poczytalności

178. [AI · desc] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘배떼지를 갈라주지’로 발동됨\n<style="highlight">[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 2코인이 [SuperCoin]으로 변경됨</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=4].desc
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "I'll Gut You Like a Fish"\n<style="highlight">[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], convert Coin 2 into [SuperCoin]</style>\n[WhenUse] Heal 5 SP
   PL: Moc Monet +1 za każde 6 (suma [Combustion] i [Laceration] celu) (maks. 2)\n[BeforeUse] Jeżeli jej miecz jest w stanie [MiddleFatherSwordFourOutis], uruchamia się jako „Wypatroszę cię jak rybę”\n<style="highlight">[WhenUse] Jeżeli ma [ReinforcedTattooSpiderOutis], moneta 2 staje się [SuperCoin]em</style>\n[WhenUse] Odzyskuje 5 Poczytalności

179. [AI · desc] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].desc
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n[WhenUse] Gain +2 [Breath] Count
   PL: [StartBattle] Nakłada 1 [PenetrateDamageUp] na wszystkie Tożsamości sojuszników z Biura Klin[TabExplain], włącznie z tą jednostką (1 raz na turę)\n[WhenUse] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją\n[WhenUse] Zyskuje +2 Licznika [Breath]

180. [AI · desc] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n<style="highlight">[WhenUse] 자신의 [WedgeOffice] 1당 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=2].desc
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n<style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1</style>\n<style="highlight">[WhenUse] Final Power +1 for every [WedgeOffice] on self (max 3)</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: [StartBattle] Nakłada 1 [PenetrateDamageUp] na wszystkie Tożsamości sojuszników z Biura Klin[TabExplain], włącznie z tą jednostką (1 raz na turę)\n[WhenUse] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją\n<style="highlight">[WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1</style>\n<style="highlight">[WhenUse] Moc Końcowa +1 za każde 1 stosu [WedgeOffice] (maks. 3)</style>\n[WhenUse] Zyskuje +2 Licznika [Breath]

181. [AI · desc] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 6<style="highlight">당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [WedgeOffice] 1당, 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=4].desc
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Final Power +1 for every [WedgeOffice] on self (max 3)\n[WhenUse] Gain +<style="highlight">3</style> [Breath] Count
   PL: [StartBattle] Nakłada 1 [PenetrateDamageUp] na wszystkie Tożsamości sojuszników z Biura Klin[TabExplain], włącznie z tą jednostką (1 raz na turę)\n[WhenUse] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. 2)</style>\n[WhenUse] Moc Końcowa +1 za każde 1 stosu [WedgeOffice] (maks. 3)\n[WhenUse] Zyskuje +<style="highlight">3</style> Licznika [Breath]

182. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#7].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Rep Gregor\n- Zadaje +30% obrażeń\n- [OnSucceedAttack] Zwiększa Licznik [Vibration] o 2

183. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. 3)\n[WhenUse] Zyskuje 2 [Breath]\n[WhenUse] Zyskuje +3 Licznika [Breath]\n\n[ComboSkill]: Biuro Jutrzenka[TabExplain] Rep Gregor\n- [WhenUse] Zyskuje 1 [ComboWedgeDawn] (1 raz na Umiejętność)

184. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#8].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Rep Gregor\n- Zadaje +30% obrażeń\n- [OnSucceedAttack] Zwiększa Licznik [Vibration] o 2<style="highlight"></style>

185. [AI · desc] <style="highlight">[WhenUse] 피해량 +(대상의 [Vibration] 위력 x [Vibration] 횟수)% (최대 100%)</style>\n<style="highlight">[WhenUse] 크리티컬 피해량 +(자신의 [Breath] 위력 x [Breath] 횟수)% (최대 100%)</style>\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">5</style>)\n<style="highlight">[WhenUse] 자신의 [WedgeOffice]가 3이면, 합 위력 +6</style>\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].desc
   EN: <style="highlight">[WhenUse] Deal +([Vibration] Potency x [Vibration] Count on target)% damage (max 100%)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency x [Breath] Count on self)% damage on Critical Hit (max 100%)</style>\n[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">5</style>)\n<style="highlight">[WhenUse] At 3 [WedgeOffice], Clash Power +6</style>\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: <style="highlight">[WhenUse] Zadaje +(Moc [Vibration] celu x Licznik [Vibration] celu)% obrażeń (maks. 100%)</style>\n<style="highlight">[WhenUse] Zadaje +(Moc [Breath] własna x Licznik [Breath])% obrażeń krytycznych (maks. 100%)</style>\n[WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. <style="highlight">5</style>)\n<style="highlight">[WhenUse] Przy 3 stosach [WedgeOffice] Moc Starcia +6</style>\n[WhenUse] Zyskuje 2 [Breath]\n[WhenUse] Zyskuje +3 Licznika [Breath]\n\n[ComboSkill]: Biuro Jutrzenka[TabExplain] Rep Gregor\n- [WhenUse] Zyskuje 1 [ComboWedgeDawn] (1 raz na Umiejętność)

186. [AI · desc] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 돈키호테\n- 피해량 +30%\n- 마지막 코인 적중시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Don Quixote\n- Deal +30% damage\n- On final Coin Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Don Quixote\n- Zadaje +30% obrażeń\n- Przy trafieniu ostatnią monetą wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

187. [AI · desc] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 싱클레어\n- 피해량 +30%\n- 마지막 코인 적중시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Sinclair\n- Deal +30% damage\n- On final Coin Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Sinclair\n- Zadaje +30% obrażeń\n- Przy trafieniu ostatnią monetą wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

188. [AI · desc] [CantDuel]\n[WhenUse] 자신의 [Breath] 위력이 8 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Vibration] 위력이 8 이상이면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill]\n- 자신의 [ComboWedge] 25 소모\n- 자신을 제외한 아군 쐐기 사무소[TabExplain] 소속 인격에게 다음 턴에 [PenetrateResultUp] 1 부여\n- [ComboWedgeDawn] 1 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].desc
   EN: [CantDuel]\n[WhenUse] At 8+ [Breath] Potency, Coin Power +1\n[WhenUse] If target has 8+ [Vibration] Potency, Final Power +1\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill]\n- Consume 25 [ComboWedge] on self\n- Apply 1 [PenetrateResultUp] next turn to other allied "Wedge Office[TabExplain]" Identities\n- Gain 1 [ComboWedgeDawn]
   PL: [CantDuel]\n[WhenUse] Przy Mocy [Breath] 8 lub wyższej Moc Monet +1\n[WhenUse] Jeżeli cel ma Moc [Vibration] 8 lub wyższą, Moc Końcowa +1\n[WhenUse] Zyskuje +3 Licznika [Breath]\n[EndSkill]\n- Zużywa 25 własnych [ComboWedge]\n- Nakłada 1 [PenetrateResultUp] w następnej turze na sojuszników z Biura Klin[TabExplain] poza tą jednostką\n- Zyskuje 1 [ComboWedgeDawn]

189. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 해결사 파우스트\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 3 부여\n- [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Fixer Faust\n- Deal +20% damage\n- [OnSucceedAttack] Inflict 3 [Combustion]\n- [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Fikser Faust\n- Zadaje +20% obrażeń\n- [OnSucceedAttack] Nakłada 3 [Combustion]\n- [OnSucceedAttack] Uruchamia [Switch_Vibration] w [VibrationIgnition]

190. [AI · desc] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 돈키호테\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#2].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Don Quixote\n- Deal +20% damage on Critical Hit\n- [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Don Quixote\n- Zadaje +20% obrażeń krytycznych\n- [OnSucceedAttack] Nakłada 2 [Vibration]

191. [AI · desc] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 싱클레어\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#3].desc ; dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#3].desc
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Sinclair\n- Deal +20% damage on Critical Hit\n- [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Biuro Klin[TabExplain] Fikser Sinclair\n- Zadaje +20% obrażeń krytycznych\n- [OnSucceedAttack] Wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

192. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 2 부여\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#3].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +20% damage\n- [OnSucceedAttack] Inflict 2 [Combustion]\n- [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- [OnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Rep Gregor\n- Zadaje +20% obrażeń\n- [OnSucceedAttack] Nakłada 2 [Combustion]\n- [OnSucceedAttack] Wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1\n- [OnSucceedAttack] Uruchamia [Combustion] celu. Cel traci 1 Licznika [Combustion]

193. [AI · desc] [WhenUse] 자신의 [Breath] 위력 8당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Vibration] 위력 8당, 최종 위력 +1 (최대 2)\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 행동 가능한 아군 쐐기 사무소[TabExplain] 소속 인격 수만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +60% (집중 전투인 경우, 부위로 판정)\n[EndSkill]\n- 자신의 [ComboWedgeDawn] 모두 소모
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].desc
   EN: [WhenUse] Coin Power +1 for every 8 [Breath] Potency on self (max 2)\n[WhenUse] Final Power +1 for every 8 [Vibration] Potency on target (max 2)\n[WhenUse]\n- Gain +3 [Breath] Count\n- Gain Atk Weight equal to the number of other non-immobilized[TabExplain] allied "Wedge Office[TabExplain]" Identities (max 2)\n[WhenUse] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[EndSkill]\n- Consume all [ComboWedgeDawn] on self
   PL: [WhenUse] Moc Monet +1 za każde 8 Mocy [Breath] (maks. 2)\n[WhenUse] Moc Końcowa +1 za każde 8 Mocy [Vibration] celu (maks. 2)\n[WhenUse]\n- Zyskuje +3 Licznika [Breath]\n- Zyskuje Waga ataku równy liczbie działających sojuszników z Biura Klin[TabExplain] poza tą jednostką (maks. 2)\n[WhenUse] Zadaje +60% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)\n[EndSkill]\n- Zużywa wszystkie własne [ComboWedgeDawn]

194. [AI · desc] [WhenUse] 자신의 [Breath] 위력 8당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Vibration] 위력 8당, 최종 위력 +1 (최대 2)\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 행동 가능한 아군 쐐기 사무소[TabExplain] 소속 인격 수만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +60% (집중 전투인 경우, 부위로 판정)\n[WinDuel] [VibrationCollapse]로 [FusionVibration]\n[EndSkill]\n- 자신의 [ComboWedgeDawn] 모두 소모
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].desc
   EN: [WhenUse] Coin Power +1 for every 8 [Breath] Potency on self (max 2)\n[WhenUse] Final Power +1 for every 8 [Vibration] Potency on target (max 2)\n[WhenUse]\n- Gain +3 [Breath] Count\n- Gain Atk Weight equal to the number of other non-immobilized[TabExplain] allied "Wedge Office[TabExplain]" Identities (max 2)\n[WhenUse] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WinDuel] Trigger [FusionVibration] into [VibrationCollapse]\n[EndSkill]\n- Consume all [ComboWedgeDawn] on self
   PL: [WhenUse] Moc Monet +1 za każde 8 Mocy [Breath] (maks. 2)\n[WhenUse] Moc Końcowa +1 za każde 8 Mocy [Vibration] celu (maks. 2)\n[WhenUse]\n- Zyskuje +3 Licznika [Breath]\n- Zyskuje Waga ataku równy liczbie działających sojuszników z Biura Klin[TabExplain] poza tą jednostką (maks. 2)\n[WhenUse] Zadaje +60% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)\n[WinDuel] Uruchamia [FusionVibration] w [VibrationCollapse]\n[EndSkill]\n- Zużywa wszystkie własne [ComboWedgeDawn]

195. [AI · desc] [CanDuelGuard]\n<style="highlight">[StartBattle] 이번 턴에 ‘패밀리의 숙청인’ 효과로 발동되는 ‘메르체’의 사용 가능 횟수가 턴당 2회로 증가</style>\n[StartBattle] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[WhenUse] 대상의 [Laceration]과 [Vibration]의 합 6<style="highlight">당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WinDuel] <style="highlight">[Vibration] 2 부여</style>
   źródło: Skills_personality-12.json :: dataList[id=1121304].levelList[level=4].desc
   EN: [CanDuelGuard]\n<style="highlight">[StartBattle] For this turn, increase the number of times 'Mercé' can be used when triggered by the effect of 'Purge Enforcer of the Famiglie' to 2 per turn</style>\n[StartBattle] Gain 1 [Agility] next turn (once per turn)\n[WhenUse] Coin Power +1 <style="highlight">for every</style> 6 ([Laceration] + [Vibration]) on target <style="highlight">(max 2)</style>\n[WinDuel] <style="highlight"> Inflict 2 [Vibration]</style>
   PL: [CanDuelGuard]\n<style="highlight">[StartBattle] W tej turze zwiększa liczbę możliwych użyć „Mercé” uruchamianego efektem „Czyściciel Famiglie” do 2 na turę</style>\n[StartBattle] Zyskuje 1 [Agility] w następnej turze (1 raz na turę)\n[WhenUse] Moc Monet +1 <style="highlight">za każde</style> 6 (suma [Laceration] i [Vibration] celu) <style="highlight">(maks. 2)</style>\n[WinDuel] <style="highlight">Nakłada 2 [Vibration]</style>

196. [AI · desc] [StartBattle] [HighVoltageExoshell]를 [Charge]만큼 얻음 (최대 3, 턴당 1회)\n[BeforeUse] 자신의 [Charge]이 3 이상이면, ‘출력 최대 - 초고압 전류 방전’으로 발동됨 (턴당 1회)\n[WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +2
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].desc
   EN: [StartBattle] Gain [HighVoltageExoshell] equal to [Charge] (max 3, once per turn)\n[BeforeUse] At 3+ [Charge], activate as 'Maximum Output - Ultra High-voltage Current Discharge' (once per turn)\n[WhenUse] At 3+ [Charge], Coin Power +1\n- At 3+ [Charge], convert the final Coin into [SuperCoin]\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Coin Power +2
   PL: [StartBattle] Zyskuje [HighVoltageExoshell] równy [Charge] (maks. 3, 1 raz na turę)\n[BeforeUse] Przy 3+ [Charge] stosuje „Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia” (1 raz na turę)\n[WhenUse] Przy 3+ [Charge] Moc Monet +1\n- Przy 3+ [Charge] ostatnia moneta staje się [SuperCoin]em\n[WhenUse] Przy 10+ Licznika [Charge] zużywa 10 Licznika [Charge], aby zyskać Moc Monet +2

197. [AI · desc] [StartBattle] [HighVoltageExoshell]를 [Charge]만큼 얻음 (최대 <style="highlight">5</style>, 턴당 1회)\n[BeforeUse] 자신의 [Charge]이 3 이상이면, ‘출력 최대 - 초고압 전류 방전’으로 발동됨 (턴당 1회)\n[WhenUse] 자신의 [Charge]이 3<style="highlight">/5</style> 이상이면, 코인 위력 +1<style="highlight">/+2</style>\n- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +2
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].desc
   EN: [StartBattle] Gain [HighVoltageExoshell] equal to [Charge] (max <style="highlight">5</style>, once per turn)\n[BeforeUse] At 3+ [Charge], activate as 'Maximum Output - Ultra High-voltage Current Discharge' (once per turn)\n[WhenUse] At 3+<style="highlight">/5+</style> [Charge], Coin Power +1<style="highlight">/+2</style>\n- At 3+ [Charge], convert the final Coin into [SuperCoin]\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Coin Power +2
   PL: [StartBattle] Zyskuje [HighVoltageExoshell] równy [Charge] (maks. <style="highlight">5</style>, 1 raz na turę)\n[BeforeUse] Przy 3+ [Charge] stosuje „Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia” (1 raz na turę)\n[WhenUse] Przy [Charge] 3<style="highlight">/5</style>+ Moc Monet +1<style="highlight">/+2</style>\n- Przy 3+ [Charge] ostatnia moneta staje się [SuperCoin]em\n[WhenUse] Przy 10+ Licznika [Charge] zużywa 10 Licznika [Charge], aby zyskać Moc Monet +2

198. [AI · desc] [StartBattle] 자신을 제외한 무작위 아군 2명에게 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 최종 위력 +1\n- 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[EndSkill] 다음 턴에 모든 아군에게 [DawnLight] 1 부여\n- [StigmaWorkshopHandStep1]이 20 이상이면, [DawnLight] 1 추가 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].desc
   EN: [StartBattle] Apply 2 [Protection] on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], activate the following effects:\n- Final Power +1\n- Convert all Coins in this Skill into [SuperCoin]s\n[EndSkill] Apply 1 [DawnLight] next turn on all allies\n- At 20+ [StigmaWorkshopHandStep1], apply 1 additional [DawnLight]
   PL: [StartBattle] Nakłada 2 [Protection] na 2 losowych sojuszników poza tą jednostką\n(najpierw sojusznicy bez [Protection]; wśród nich sojusznicy Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[BeforeUse] Przy 30 stosach [StigmaWorkshopHandStep1] stosuje „Brzask” zamiast tego (1 raz na turę)\n[WhenUse] Przy 20+ stosach [StigmaWorkshopHandStep1] uruchamia poniższe efekty\n- Moc Końcowa +1\n- Wszystkie monety tej Umiejętności stają się [SuperCoin]ami\n[EndSkill] Nakłada 1 [DawnLight] w następnej turze na wszystkich Sojuszników\n- Przy 20+ stosach [StigmaWorkshopHandStep1] nakłada dodatkowo 1 [DawnLight]

199. [AI · desc] <style="highlight">피해량 +(자신과 대상이 보유한 [Combustion] 위력)% (최대 30%)</style>\n[StartBattle] 자신을 제외한 무작위 아군 2명에게 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 최종 위력 +1\n- 이 스킬의 모든 코인이 [SuperCoin]이 됨\n<style="highlight">- 마지막 코인 적중 시, 대상의 화상 발동. 대상의 화상 횟수 1 감소</style>\n[EndSkill] 다음 턴에 모든 아군에게 [DawnLight] 1 부여\n- [StigmaWorkshopHandStep1]이 20 이상이면, [DawnLight] 1 추가 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=4].desc
   EN: <style="highlight"> Deal +([Combustion] on self + [Combustion] on target)% damage (max 30%)</style>\n[StartBattle] Apply 2 [Protection] on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], activate the following effects:\n- Final Power +1\n- Convert all Coins in this Skill into [SuperCoin]s\n<style="highlight">- On final Coin Hit, activate [Combustion] on target; then, reduce target's [Combustion] Count by 1</style>\n[EndSkill] Apply 1 [DawnLight] next turn on all allies\n- At 20+ [StigmaWorkshopHandStep1], apply 1 additional [DawnLight]
   PL: <style="highlight">Zadaje +(suma Mocy [Combustion] własnej i celu)% obrażeń (maks. 30%)</style>\n[StartBattle] Nakłada 2 [Protection] na 2 losowych sojuszników poza tą jednostką\n(najpierw sojusznicy bez [Protection]; wśród nich sojusznicy Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[BeforeUse] Przy 30 stosach [StigmaWorkshopHandStep1] stosuje „Brzask” zamiast tego (1 raz na turę)\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] celu) (maks. 2)</style>\n[WhenUse] Przy 20+ stosach [StigmaWorkshopHandStep1] uruchamia poniższe efekty\n- Moc Końcowa +1\n- Wszystkie monety tej Umiejętności stają się [SuperCoin]ami\n<style="highlight">- Przy trafieniu ostatnią monetą uruchamia [Combustion] celu. Zmniejsza Licznik Podpalenia celu o 1</style>\n[EndSkill] Nakłada 1 [DawnLight] w następnej turze na wszystkich Sojuszników\n- Przy 20+ stosach [StigmaWorkshopHandStep1] nakłada dodatkowo 1 [DawnLight]

200. [AI · desc] [DuelCounter]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n<style="highlight">[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)</style>\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 횟수 2 감소 (턴당 1회)\n[EndSkillAll] 자신의 [Combustion] 위력 5 감소 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=3].desc
   EN: [DuelCounter]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n<style="highlight">[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)</style>\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WinDuel] Lose 2 [Combustion] Count (once per turn)\n[EndSkillAll] Lose 5 [Combustion] Potency (once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje 1 [SupportProtect] (1 raz na turę)\n<style="highlight">[BeforeUse] Przy 30 stosach [StigmaWorkshopHandStep1] stosuje „Brzask” zamiast tego (1 raz na turę)</style>\n[WhenUse] Zyskuje 5 stosów [StigmaWorkshopHandStep1] (1 raz na turę)\n[WinDuel] Traci 2 Licznika [Combustion] (1 raz na turę)\n[EndSkillAll] Traci 5 Mocy [Combustion] (1 raz na turę)

201. [AI · desc] [DuelCounter]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WinDuel] 자신의 [Combustion] 횟수 2 감소 (턴당 1회)\n[EndSkillAll] 자신의 [Combustion] 위력 5 감소 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=4].desc
   EN: [DuelCounter]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WinDuel] Lose 2 [Combustion] Count (once per turn)\n[EndSkillAll] Lose 5 [Combustion] Potency (once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje 1 [SupportProtect] (1 raz na turę)\n[BeforeUse] Przy 30 stosach [StigmaWorkshopHandStep1] stosuje „Brzask” zamiast tego (1 raz na turę)\n[WhenUse] Zyskuje 5 stosów [StigmaWorkshopHandStep1] (1 raz na turę)\n<style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma [Combustion] i [Vibration] celu) (maks. 2)</style>\n[WinDuel] Traci 2 Licznika [Combustion] (1 raz na turę)\n[EndSkillAll] Traci 5 Mocy [Combustion] (1 raz na turę)

202. [AI · desc] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신을 제외한 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[WhenUse] 자신의 [Combustion] 위력이 15 이상이면, 코인 위력 +1\n[EndSkill] 다음 효과 발동\n- 다음 턴에 모든 아군에게 [DawnLight] 3 부여\n- 자신의 [Combustion] 위력을 최대 15 소모하여 최대 체력의 (15 + 소모한 [Combustion] 위력)% 만큼 체력 회복\n- [StigmaWorkshopHandStep1] 전부 소모
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].desc
   EN: Deal +50% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[WhenUse] Apply 2 [Protection] next turn on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[WhenUse] At 15+ [Combustion], Coin Power +1\n[EndSkill] Activate the following effects:\n- Apply 3 [DawnLight] next turn on all allies\n- Consume up to 15 [Combustion] on self and heal (15 + [Combustion] consumed)% HP\n- Consume all [StigmaWorkshopHandStep1] on self
   PL: Zadaje +50% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)\n[WhenUse] Nakłada 2 [Protection] w następnej turze na 2 losowych sojuszników poza tą jednostką\n(najpierw sojusznicy bez [Protection]; wśród nich sojusznicy Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[WhenUse] Przy 15+ Mocy [Combustion] Moc Monet +1\n[EndSkill] Uruchamia poniższe efekty\n- Nakłada 3 [DawnLight] w następnej turze na wszystkich Sojuszników\n- Zużywa do 15 Mocy [Combustion], odzyskując HP równy (15 + zużyta Moc [Combustion])% Maks. HP\n- Zużywa wszystkie stosy [StigmaWorkshopHandStep1]

203. [AI · desc] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 <style="highlight">+75%</style> (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신을 제외한 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[WhenUse] 자신의 [Combustion] 위력이 15 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 메인 타겟의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[EndSkill] 다음 효과 발동\n- 다음 턴에 모든 아군에게 [DawnLight] 3 부여\n- 자신의 [Combustion] 위력을 최대 15 소모하여 최대 체력의 (15 + 소모한 [Combustion] 위력)% 만큼 체력 회복\n- [StigmaWorkshopHandStep1] 전부 소모
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=4].desc
   EN: Deal +<style="highlight">75</style>% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[WhenUse] Apply 2 [Protection] next turn on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[WhenUse] At 15+ [Combustion], Coin Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on the main target (max 2)</style>\n[EndSkill] Activate the following effects:\n- Apply 3 [DawnLight] next turn on all allies\n- Consume up to 15 [Combustion] on self and heal (15 + [Combustion] consumed)% HP\n- Consume all [StigmaWorkshopHandStep1] on self
   PL: Zadaje +<style="highlight">75</style>% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)\n[WhenUse] Nakłada 2 [Protection] w następnej turze na 2 losowych sojuszników poza tą jednostką\n(najpierw sojusznicy bez [Protection]; wśród nich sojusznicy Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[WhenUse] Przy 15+ Mocy [Combustion] Moc Monet +1\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] głównego celu) (maks. 2)</style>\n[EndSkill] Uruchamia poniższe efekty\n- Nakłada 3 [DawnLight] w następnej turze na wszystkich Sojuszników\n- Zużywa do 15 Mocy [Combustion], odzyskując HP równy (15 + zużyta Moc [Combustion])% Maks. HP\n- Zużywa wszystkie stosy [StigmaWorkshopHandStep1]

204. [AI · desc] [DuelCounter]\n[SupportProtect] 전용 스킬\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WhenUse] [Protection] 2 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이거나, 이번 턴에 ‘새벽녘’ 스킬을 사용했다면, 이 스킬의 모든 코인이 [SuperCoin]이 됨</style>
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=4].desc
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WhenUse] Gain 2 [Protection] (once per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], or if this unit used "Crack of Dawn" Skill this turn, convert all Coins in this Skill into [SuperCoin]s</style>
   PL: [DuelCounter]\nUmiejętność wyłącznie dla stanu [SupportProtect]\n[WhenUse] Zyskuje 5 stosów [StigmaWorkshopHandStep1] (1 raz na turę)\n[WhenUse] Zyskuje 2 [Protection] (1 raz na turę)\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] celu) (maks. 2)\n[WhenUse] Przy 20+ stosach [StigmaWorkshopHandStep1] albo jeżeli użyła Umiejętności „Brzask” w tej turze, wszystkie monety tej Umiejętności stają się [SuperCoin]ami</style>
