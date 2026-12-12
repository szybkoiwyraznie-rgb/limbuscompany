# Zwrotka AI K14 — angielskie nazwy jednostek i Umiejętności w tekstach AI (E-104)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K14_nazwy_jednostek.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 116

1. [AI · desc] [SupportProtect] 전용 스킬\n[DefeatDuel] [Vulnerable] 5 얻음\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] 자신이 살아있다면, 수셰프가 자신에게 '재료를 얻는 거예요' 사용</u></b></mark></color>\n(수셰프가 흐트러짐 상태이면, 발동하지 않음)
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=147505].levelList[level=1].desc
   EN: [SupportProtect] exclusive Skill\n[DefeatDuel] Gain 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] If this unit is alive, Sous Chef uses "I'm collecting ingredients, you hear?" on self</u></b></mark></color>\n(Does not trigger if Sous Chef is Staggered)
   PL: Umiejętność wyłącznie dla [SupportProtect]\n[DefeatDuel] zyskuje 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] jeżeli ta jednostka żyje, Sous Chef używa „Zbieram składniki, rozumiecie?” na tej jednostce</u></b></mark></color>\n(nie uruchamia się, jeżeli Sous Chef jest w stanie Przełamania)

2. [AI · name] 원 킥
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148304].levelList[level=1].name
   EN: Single Kick
   PL: Single Kick

3. [AI · name] 원 킥 - 쿠튀르 뮐티플
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148305].levelList[level=1].name
   EN: Single Kick - Couture Multiple
   PL: Single Kick - Couture Multiple

4. [AI · desc] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje <color=#ff6000><mark=#ff000040><b><u>+10% obrażeń za każdego żywego Wygarbowanego Więźnia</u></b></mark></color> na polu\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu

5. [AI · desc] [EndBattle] 다음 턴에 무두질된 죄수를 2명까지 소환하고 [B3FreshMob] 부여\n\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n- <color=#ff6000><mark=#ff000040><b><u>아래 조건 만족시 이 효과 비활성화</u></b></mark></color>\n· 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 2개 이상\n· 전장에 생존한 무두질된 죄수가 6명 이상
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148804].levelList[level=1].desc
   EN: [EndBattle] Summon up to 2 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n- <color=#ff6000><mark=#ff000040><b><u>Disable this effect if either of the following conditions is met:</u></b></mark></color>\n· If the Skill Slot using this Skill is a main target of 2+ Attack Skills\n· If there are 6 or more surviving Tanned Prisoners on the field
   PL: [EndBattle] przywołuje w następnej turze do 2 Wygarbowanych Więźniów i nakłada [B3FreshMob]\n\n- liczba przywołanych Wygarbowanych Więźniów nie może sprawić, by na polu było ich więcej niż 6\n- zużywa 0.5% Maks. HP za każdego przywołanego Wygarbowanego Więźnia\n- <color=#ff6000><mark color=#ff000040><b><u>dezaktywuje ten efekt, jeżeli spełniony jest którykolwiek z poniższych warunków:</u></b></mark></color>\n· jeżeli slot, w którym użyto tej Umiejętności, jest głównym celem 2+ Umiejętności ataku\n· jeżeli na polu przeżywa 6+ Wygarbowanych Więźniów

6. [AI · desc] [EndBattle] 다음 턴에 무두질된 죄수를 4명까지 소환하고 [B3FreshMob] 부여\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n\n[StartBattle] 모든 아군에게 다음 턴에 [AttackDmgUp] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148805].levelList[level=1].desc
   EN: [EndBattle] Summon up to 4 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n\n[StartBattle] Apply 1 [AttackDmgUp] next turn on all allies
   PL: [EndBattle] przywołuje w następnej turze do 4 Wygarbowanych Więźniów i nakłada [B3FreshMob]\n- po przywołaniu na polu nie może być więcej niż 6 Wygarbowanych Więźniów\n- zużywa 0.5% Maks. HP za każdego przywołanego Wygarbowanego Więźnia\n\n[StartBattle] nakłada w następnej turze 1 [AttackDmgUp] na wszystkich sojuszników

7. [AI · desc] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[StartBattle] 자신을 제외한 모든 아군에게 [Enhancement] 2 부여\n[WhenUse] 자신의 현재 체력이 최대 체력의 50% 미만이면, 전장에 존재하는 무두질된 죄수 1명당 최종 위력 +1\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[StartBattle] Apply 2 [Enhancement] on all other allies\n[WhenUse] If this unit has lower than 50% HP, gain Final Power +1 for every Tanned Prisoner on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje <color=#ff6000><mark color=#ff000040><b><u>+10% obrażeń za każdego żywego Wygarbowanego Więźnia</u></b></mark></color> na polu\n[StartBattle] nakłada 2 [Enhancement] na wszystkich innych sojuszników\n[WhenUse] jeżeli aktualne HP tej jednostki jest niższe niż 50% Maks. HP, Moc Końcowa +1 za każdego Wygarbowanego Więźnia na polu\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu

8. [AI · desc] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n\n[EndSkill] 무작위 무두질된 죄수 3명이 대상에게 무작위 스킬을 사용하도록 명령 (흐트러지지 않은 아군 우선)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].desc
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\n\n[EndSkill] Order 3 random Tanned Prisoners to use random Skills against the target (prioritizes allies that are not Staggered)
   PL: [CantDuel]\nta Umiejętność nie uruchamia Umiejętności obrony (łącznie z Obronami zdolnymi do Starcia)\n\n[EndSkill] rozkazuje 3 losowym Wygarbowanym Więźniom użycie losowych Umiejętności na celu (priorytet: sojusznicy spoza Przełamania)

9. [AI · name] 퍼니싱 버니싱 피니싱
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].name
   EN: Punishing Burnishing Finishing
   PL: Punishing Burnishing Finishing

10. [AI · desc] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체 체력을 회복
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] przywraca 1% HP Częściom i rdzeniu Nadzorcy

11. [AI · desc] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체체력을 회복
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] przywraca 1% HP Częściom i rdzeniu Nadzorcy

12. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +1 (최대 4)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, 합 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +1 for every Candle of Retribution on the field</u></b></mark></color> (max 4)\n- At 10+ [ChargeNoir] Count, Clash Power +1\n[WhenUse] Gain +3 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +1 za każdą 1 Świecę Kary na polu</u></b></mark></color> (maks. 4)\n- przy 10+ Licznika [ChargeNoir] Moc Starcia +1\n[WhenUse] zyskuje 3 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

13. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 5 소모하여 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field</u></b></mark></color> (max 8)\n- At 15+ [ChargeNoir] Count, consume 5 [ChargeNoir] Count to gain Final Power +2\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecę Kary na polu</u></b></mark></color> (maks. 8)\n- przy 15+ Licznika [ChargeNoir] zużywa 5 Licznika [ChargeNoir], aby zyskać Moc Końcową +2\n[WhenUse] zyskuje 5 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

14. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수만큼 공격 가중치 증가 (최대 2)</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +50%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 코인 위력 +1\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Gain +(# of Candle of Retribution on the field) Atk Weight (max 2)</u></b></mark></color>\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +50% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +1\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>zyskuje Wagę Ataku równą liczbie Świec Kary na polu (maks. 2)</u></b></mark></color>\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +50% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecę Kary na polu (maks. 8)</u></b></mark></color>\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Monety +1\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

15. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 형벌 촛대 수만큼 공격 가중치 증가 (최대 4)\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -3\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 최종 위력 +1, 코인 위력 +1\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] Gain +(# of Candle of Retribution on the field) Atk Weight (max 4)\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -3\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +1 and Coin Power +1\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] zyskuje Wagę Ataku równą liczbie Świec Kary na polu (maks. 4)\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecę Kary na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Świec Kary, Moc Starcia -3\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Końcową +1 i Moc Monety +1\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

16. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -5\n- 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- If the main target has <color=#ff6000><mark=#ff000040><b><u>1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -5\n- If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Świecę Kary na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Świec Kary, Moc Starcia -5\n- jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

17. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP Strażnika wynosi 50% lub mniej</u></b></mark></color>, pierwsza <color=#ff6000><mark=#ff000040><b><u>Moneta tej Umiejętności zamienia się w [SuperCoin]</u></b></mark></color>\njeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Moc Końcowa +2</u></b></mark></color>\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[WhenUse] zyskuje 1 [Breath] i 1 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

18. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP Strażnika wynosi 50% lub mniej</u></b></mark></color>, pierwsza <color=#ff6000><mark=#ff000040><b><u>Moneta tej Umiejętności zamienia się w [SuperCoin]</u></b></mark></color>\njeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Moc Końcowa +2/+3</u></b></mark></color>\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[WhenUse] zyskuje 2 [Breath] i 2 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

19. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[GoldenFabricWarderSecondPhase]를 보유한 수감자</u></b></mark></color>가 명령 페이즈 시점에 이 스킬이 장착된 슬롯을 메인 타겟하여 공격 시, 해당 스킬의 피해량 +100% (E.G.O 스킬이면, 대신 피해량 +200%)\n[EndBattle] [EncompassingVoiceSecondPhase]가 100 미만이면, 100까지 증가\n- 증가한 수치만큼 간수의 정신력 감소 (최대 45)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148604].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>When the Sinner that has [GoldenFabricWarderSecondPhase]</u></b></mark></color> attacks the Slot equipped with this Skill as its main target in the Chaining Phase, the said Skill used by the Sinner deals +100% damage (for E.G.O Skills, +200% damage)\n[EndBattle] At fewer than 100 [EncompassingVoiceSecondPhase] Stack, gain up to 100 Stack\n- The Warden loses SP equal to Stack gained (max 45)
   PL: <color=#ff6000><mark=#ff000040><b><u>gdy Grzesznik mający [GoldenFabricWarderSecondPhase]</u></b></mark></color> atakuje w Fazie Łączenia slot z założoną tą Umiejętnością jako główny cel, ta Umiejętność Grzesznika zadaje +100% obrażeń (dla Umiejętności E.G.O zamiast tego +200% obrażeń)\n[EndBattle] jeżeli Stosy [EncompassingVoiceSecondPhase] są niższe niż 100, zyskuje do 100 Stosów\n- Strażnik traci SP równe zyskanym Stosom (maks. 45)

20. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[GoldenFabricWarderThirdPhase]를 보유한 수감자</u></b></mark></color>가 명령 페이즈 시점에 이 스킬이 장착된 슬롯을 메인 타겟하여 공격 시, 해당 스킬의 피해량 +100% (E.G.O 스킬이면, 대신 피해량 +200%)\n[EndBattle] [EncompassingVoiceThirdPhase]가 100 미만이면, 100까지 증가\n- 증가한 수치만큼 신부의 정신력 감소 (최대 45)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148704].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>When the Sinner that has [GoldenFabricWarderThirdPhase]</u></b></mark></color> attacks the Slot equipped with this Skill as its main target in the Chaining Phase, the said Skill used by the Sinner deals +100% damage (for E.G.O Skills, +200% damage)\n[EndBattle] At fewer than 100 [EncompassingVoiceThirdPhase] Stack, gain up to 100 Stack\n- The Chaplain loses SP equal to Stack gained (max 45)
   PL: <color=#ff6000><mark=#ff000040><b><u>gdy Grzesznik mający [GoldenFabricWarderThirdPhase]</u></b></mark></color> atakuje w Fazie Łączenia slot z założoną tą Umiejętnością jako główny cel, ta Umiejętność Grzesznika zadaje +100% obrażeń (dla Umiejętności E.G.O zamiast tego +200% obrażeń)\n[EndBattle] jeżeli Stosy [EncompassingVoiceThirdPhase] są niższe niż 100, zyskuje do 100 Stosów\n- Ksiądz traci SP równe zyskanym Stosom (maks. 45)

21. [AI · desc] 대상의 수비 스킬을 발동시키지 않음\n뫼르소 이외의 수감자를 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>뫼르소와 합 진행 시,</u></b></mark></color> 합 위력 -20\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[DefeatDuel] 이번 턴과 다음 턴에 [Vulnerable] 10 얻음\n[EndSkill] 신부가 합에서 패배했으면, <color=#ff6000><mark=#ff000040><b><u>신부가 현재 보유한 보호막이 50%만큼 감소</u></b></mark></color> (최소 0)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].desc
   EN: Does not trigger the target's Defense Skill\nPrioritizes Sinners other than Meursault\n<color=#ff6000><mark=#ff000040><b><u>In a Clash against Meursault</u></b></mark></color>, Clash Power -20\nCannot be Staggered before using this Skill\n[DefeatDuel] Gain 10 [Vulnerable] this turn and next turn\n[EndSkill] If the Chaplain lost the Clash, <color=#ff6000><mark=#ff000040><b><u>the Chaplain loses 50% of its current Shield</u></b></mark></color> (min 0)
   PL: ta Umiejętność nie uruchamia Umiejętności obrony celu\npriorytet: Grzesznicy inni niż Meursault\n<color=#ff6000><mark=#ff000040><b><u>w Starciu z Meursaultem</u></b></mark></color> Moc Starcia -20\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[DefeatDuel] zyskuje 10 [Vulnerable] w tej turze i następnej\n[EndSkill] jeżeli Ksiądz przegrał Starcie, <color=#ff6000><mark=#ff000040><b><u>Ksiądz traci 50% swojej aktualnej Tarczy</u></b></mark></color> (min. 0)

22. [AI · desc] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n르루주 고위 스태프를 타겟으로 지정\n\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 최대 10 소모하고 가중치 +2
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTargets Le Rouge Senior Staff\n\n[WhenUse] At 10+ [ChargeRouge] Count, consume up to 10 [ChargeRouge] Count and gain +2 Atk Weight
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\npriorytet: Starszy Personel Le Rouge\n\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa do 10 Licznika [ChargeRouge] i zyskuje Wagę Ataku +2

23. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>전장의 르루주 고위 스태프 1명당, 정신력 15 회복, 합 위력 +2</u></b></mark></color>\n[WhenUse] 르루주 고위 스태프가 <color=#ff6000><mark=#ff000040><b><u>모두 사망한 상태</u></b></mark></color>이면, 합 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음.</u></b></mark></color> 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Heal 15 SP and gain Clash Power +2 for every Le Rouge Senior Staff</u></b></mark></color> on the field\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>all Le Rouge Senior Staff are defeated</u></b></mark></color>, Clash Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>przywraca 15 SP i zyskuje Moc Starcia +2 za każdą jednostkę Starszego Personelu Le Rouge na polu</u></b></mark></color>\n[WhenUse] jeżeli <color=#ff6000><mark=#ff000040><b><u>wszystkie jednostki Starszego Personelu Le Rouge zostały pokonane</u></b></mark></color>, Moc Starcia -3\n[DefeatDuel]\n- <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [BuffetDream].</u></b></mark></color>\n- zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] zamienia [BuffetScruple] głównego celu w [BuffetResolve]

24. [AI · desc] [EndCoin] '붉은 신의 뜯긴 살점'을 다음 턴에 '르루주 고위 스태프'로 부활 시킴
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151714].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Revive "Ripped Flesh of the Crimson God" as "Le Rouge Senior Staff" next turn
   PL: [EndCoin] ożywia w następnej turze „Wyrwane Ciało Karmazynowego Boga” jako „Starszy Personel Le Rouge”

25. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 1</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152301].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 1</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 1</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Te czasy, gdy rozmawialiśmy razem w kawiarni” na celu

26. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 2</color></mark></b></u>가 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152302].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 2</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 2</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Te czasy, gdy rozmawialiśmy razem w kawiarni” na celu

27. [AI · desc] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 3 또는 E.G.O 스킬</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152303].levelList[level=1].desc
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 3 or E.G.O Skills</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] jeżeli Umiejętność Meursaulta, który wyznaczył Starcie, nie jest <color=#ff6000><mark color=#ff000040><b><u>Umiejętnością 3 lub Umiejętnością E.G.O</u></b></mark></color>, zmienia tę Umiejętność na „You've got to keep to the pattern”\n[WinDuel] kończy tę Umiejętność i używa „Te czasy, gdy rozmawialiśmy razem w kawiarni” na celu

28. [AI · desc] [BeforeUse] 합을 지정한 대상이 <color=#ff6000><mark color=#ff000040><b><u>뫼르소가 아니거나 이 스킬로 일방 공격할 경우,</color></mark></b></u> ‘의도된 패턴대로 하지 않았잖아.’로 변경됨\n[DefeatDuel] 뫼르소의 [JeanneLogos]가 10 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152403].levelList[level=1].desc
   EN: [BeforeUse] When Clashing against targets <color=#ff6000><mark color=#ff000040><b><u>that are not Meursault, or if this Skill is used as an Unopposed Attack,</color></mark></b></u> change this Skill to "You went off-pattern."\n[DefeatDuel] Meursault gains 10 [JeanneLogos]
   PL: [BeforeUse] jeżeli cel wyznaczony do Starcia <color=#ff6000><mark color=#ff000040><b><u>nie jest Meursaultem albo ta Umiejętność wykonuje atak jednostronny,</u></b></mark></color> zmienia tę Umiejętność na „Zboczyłeś ze wzorca.”\n[DefeatDuel] Meursault zyskuje 10 [JeanneLogos]

29. [AI · desc] [StartBattle] 녹색 점액 1 감소
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810101].levelList[level=1].desc ; dataList[id=810102].levelList[level=1].desc ; dataList[id=810103].levelList[level=1].desc
   EN: [StartBattle] Consume 1 Green Slime
   PL: [StartBattle] zużywa 1 Zielonego Śluzu

30. [AI · desc] [StartBattle] 녹색 점액 2 감소\n[WhenUse] 유충 3 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810104].levelList[level=1].desc
   EN: [StartBattle] Consume 2 Green Slime\n[WhenUse] Inflict 3 Larva
   PL: [StartBattle] zużywa 2 Zielonego Śluzu\n[WhenUse] nakłada 3 Larw

31. [AI · desc] [CantDuel][CantChangeTarget]\n녹색 점액을 우선 공격\n녹색 점액을 공격 시 처치한다.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810106].levelList[level=1].desc
   EN: [CantDuel][CantChangeTarget]\nTargets Green Slime primarily\nDefeats Green Slime upon attacking
   PL: [CantDuel][CantChangeTarget]\npriorytet: Zielony Śluz\npokonuje Zielony Śluz przy ataku

32. [AI · desc] [DefeatDuel] 자신의 형광등 부위가 부위 전체 체력의 34%만큼 감소.\n[DefeatDuel] 맹목 1을 얻음
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].desc
   EN: [DefeatDuel] This unit's Fluorescence Part loses 34% of Max HP.\n[DefeatDuel] Gain 1 Blind Obsession
   PL: [DefeatDuel] część Fluorescence tej jednostki traci 34% Maks. HP tej części.\n[DefeatDuel] zyskuje 1 Ślepej Obsesji

33. [AI · desc] [CantDuel][CantChangeTarget] 파괴된 표류물을 공격\n[EndSkill] 자신의 형광등 부위가 부위 전체 체력의 34%만큼 감소.\n[EndBattle] 맹목 1을 얻음.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810206].levelList[level=1].desc
   EN: [CantDuel][CantChangeTarget] Targets destroyed Flotsam\n[EndSkill] Fluorescence Part loses 34% of Max HP.\n[EndBattle] Gain 1 Blind Obsession.
   PL: [CantDuel][CantChangeTarget] atakuje zniszczone Flotsam\n[EndSkill] część Fluorescence tej jednostki traci 34% Maks. HP tej części.\n[EndBattle] zyskuje 1 Ślepej Obsesji.

34. [AI · desc] [StartBattle] 맹목 전부 소모\n[StartBattle] 모든 표류물과 파괴된 표류물 파괴
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810208].levelList[level=1].desc
   EN: [StartBattle] Spend all Blind Obsession\n[StartBattle] Destroy all Flotsam and destroyed Flotsam
   PL: [StartBattle] zużywa całą Ślepą Obsesję\n[StartBattle] niszczy wszystkie Flotsam i zniszczone Flotsam

35. [AI · desc] 부정적인 효과가 적은 대상을 우선으로 지정\n[WhenUse] 대상에게 부정적인 효과가 없으면, 다음 턴에 '거친 애정표현'을 사용\n\n[WhenUse] 대상이 보유한 부정적 효과의 종류 수가 자신의 [FaintMemory] 보다 많으면, 다음 턴에 '서글픈 포옹'을 사용
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837901].levelList[level=1].desc
   EN: Prioritizes targets with the least number of negative effects\n[WhenUse] If the target does not have any negative effects, use 'Rough Expression of Love' next turn\n\n[WhenUse] If target has more negative effects than [FaintMemory] on self, use 'A Sad Embrace' next turn
   PL: priorytet: cele z najmniejszą liczbą negatywnych efektów\n[WhenUse] jeżeli cel nie ma żadnych negatywnych efektów, używa w następnej turze „Brutalne Wyrażenie Miłości”\n\n[WhenUse] jeżeli liczba typów negatywnych efektów celu przekracza [FaintMemory] tej jednostki, używa w następnej turze „Smutny Uścisk”

36. [AI · desc] [CantChangeTarget]\n직전 턴에 '애정 표현'으로 합을 한 대상을 지정
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837905].levelList[level=1].desc
   EN: [CantChangeTarget]\nTargets the target this unit Clashed with 'Expression of Love' last turn
   PL: [CantChangeTarget]\nwskazuje cel ze Starcia „Wyrażenie Miłości” z poprzedniej tury

37. [AI · desc] [CantChangeTarget]\n직전 턴에 '애정 표현'으로 합을 한 대상을 지정\n대상에게 입히는 피해량이 0으로 고정\n[StartBattle] 다음 턴까지 [Vulnerable] 2 얻음\n[EndBattle] 흐트러짐
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].desc
   EN: [CantChangeTarget]\nTargets the target this unit Clashed with 'Expression of Love' last turn\nFix the damage dealt against that target to 0\n[StartBattle] Gain 2 [Vulnerable] until next turn\n[EndBattle] Enter Staggered state
   PL: [CantChangeTarget]\nwskazuje cel ze Starcia „Wyrażenie Miłości” z poprzedniej tury\nobrażenia zadawane temu celowi są zerowe\n[StartBattle] zyskuje 2 [Vulnerable] do następnej tury\n[EndBattle] przechodzi w Przełamanie

38. [AI · desc] [CantDuel]\n[WhenUse] 다음 턴에 굳어진 꿈을 생성함
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841010].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Generate Coagulated Dream next turn
   PL: [CantDuel]\n[WhenUse] tworzy Skrzepnięty Sen w następnej turze

39. [AI · desc] [StartBattle] 무작위 수감자 1명에게 [ParryingResultUp] 1, [AttackDmgUp] 1 부여\n[StartBattle] 돈키호테와 굳어진 꿈에게 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841301].levelList[level=1].desc
   EN: [StartBattle] Apply 1 [ParryingResultUp] and 1 [AttackDmgUp] to a random Sinner\n[StartBattle] Inflict 1 [Vulnerable] against both Don Quixote and his Coagulated Dream
   PL: [StartBattle] nakłada 1 [ParryingResultUp] i 1 [AttackDmgUp] losowemu Grzesznikowi\n[StartBattle] nakłada 1 [Vulnerable] na Don Quixote i jego Skrzepnięty Sen

40. [AI · desc] [CanDuelGuard]\n[BeforeUse] [SupportProtect]가 2 이상이면, 흑수 묘 오의 - 운해현현으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 5% 당, 이 스킬의 방어 레벨이 1 증가 (최대 10)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=113307].levelList[level=1].desc
   EN: [CanDuelGuard]\n[BeforeUse] At 2+ [SupportProtect], activates 'Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation' instead\n[WhenUse] Gain 1 Defense Level for every 5% HP this unit cumulatively lost in this Encounter (max 10)\n[WhenUse] Cannot be Staggered by damage until this Skill ends
   PL: [CanDuelGuard]\n[BeforeUse] przy 2+ [SupportProtect], uruchamia zamiast tego „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”\n[WhenUse] zyskuje 1 Poziomu Obrony za każde 5% HP łącznie utracone przez jednostkę w tej walce (maks. 10)\n[WhenUse] do zakończenia tej Umiejętności nie może przejść w Przełamanie od obrażeń

41. [AI · desc] [WhenUse] 정신력 15 회복\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 기본 위력 +1\n[EndSkill] 현재 체력이 가장 낮은 항아리 1개가 대상에게 ‘뛰어드는 금 간 항아리’ 스킬 발동 (흐트러짐 무시)
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=115704].levelList[level=1].desc
   EN: [WhenUse] Heal 15 SP\n[WhenUse] If target has 3+ types of negative effects, Base Power +1\n[EndSkill] 1 Jar with the least current HP uses the Skill 'Leaping Cracked Jar' at the target (ignores Stagger)
   PL: [WhenUse] przywraca 15 SP\n[WhenUse] jeżeli cel ma 3+ typy negatywnych efektów, Moc Bazowa +1\n[EndSkill] 1 Słoik z najniższym aktualnym HP używa wobec celu Umiejętności „Skaczące Pęknięte Naczynie” (ignoruje Przełamanie)

42. [AI · desc] 홍루 우선 공격\n[WhenUse] 보옥이 있으면, 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115203].levelList[level=1].desc
   EN: Prioritizes Hong Lu\n[WhenUse] When there is Baoyu, the Precious Jade, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 5 (sum of [Laceration] and [Burst] on target) (max 2)
   PL: priorytet: Hong Lu\n[WhenUse] gdy obecny jest Baoyu, Drogocenny Nefryt, zmienia wszystkie Monety tej Umiejętności w [SuperCoin]y\n[WhenUse] Moc Monety +1 za każde 5 (suma [Laceration] i [Burst] celu) (maks. 2)

43. [AI · name] 선인님들 지켜봐주세요...!
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115204].levelList[level=1].name
   EN: Please Watch me, O Xianren...!
   PL: Proszę, Bądźcie mi świadkami, O, Xianrenowie...!

44. [AI · name] 어르신들의 보살핌이 없는 가주가 어떻게 될지 알고 있느냐!
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115205].levelList[level=1].name
   EN: You do not know the fate of a Hierarch without the Xianren's care!
   PL: Czy wiesz, co czeka Głowę Rodu bez opieki Starszyzny?!

45. [AI · name] 바이올렛 브레이크 슬램!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].name
   EN: Violet~ Breaking Slam!
   PL: Violet~ Breaking Slam!

46. [AI · desc] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].desc
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: Teatry Ciała\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

47. [AI · desc] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 4 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].desc
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>4 [AttackDmgDown]</u></b></mark></color>
   PL: priorytet: Uczennica z Serdecznego Palca - Albina\n[DefeatDuel] zyskuje <color=#ff6000><mark=#ff000040><b><u>4 [AttackDmgDown]</u></b></mark></color>

48. [AI · desc] 진 - 진진종참(眞-眞鎭終斬)의 피해량 + 20%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬) deals +20% damage
   PL: Ostateczna Prawdziwa Dekapitacja (眞-眞鎭終斬) zadaje +20% obrażeń

49. [AI · desc] 살아있는 곧 피어날 꽃 1개 당 최종 위력 +5\n\n[EndSkill] 모든 곧 피어날 꽃 제거
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].desc
   EN: Gain +5 Final Power for each living Soon-to-bloom Flower\n\n[EndSkill] Remove all Soon-to-bloom Flowers
   PL: Moc Końcowa +5 za każdy żywy „Kwiat, Który Wkrótce Zakwitnie”\n\n[EndSkill] usuwa wszystkie „Kwiaty, Które Wkrótce Zakwitną”

50. [AI · desc] [OnSucceedAttackHead] 낡은 우산 수만큼 가하는 피해량 +15%
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Deal +15% damage for each Old Umbrella
   PL: [OnSucceedAttackHead] zadaje +15% obrażeń za każdy Stary Parasol

51. [AI · desc] [WhenUse] 다음 턴에 낡은 우산 소환
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].desc
   EN: [WhenUse] Spawn an Old Umbrella next turn
   PL: [WhenUse] przywołuje Stary Parasol w następnej turze

52. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] jeżeli jednostka zaatakowała Wino Wróżek, w następnej turze przywraca 10% HP i zyskuje 2 Wzrostu Mocy Ataku, 2 Pośpiechu i 2 Ochrony.

53. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wino Wróżek

54. [AI · name] 상처 훑기
   źródło: Skills_Abnormality.json :: dataList[id=805901].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

55. [AI · name] 마구 마구 찍기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].name
   EN: Brutal Pummelling
   PL: Brutalne Walenie

56. [AI · desc] [OnSucceedAttackHead] 낡은 우산 수만큼 가하는 피해량 +15%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Deal +15% damage for each Old Umbrella
   PL: [OnSucceedAttackHead] zadaje +15% obrażeń za każdy Stary Parasol

57. [AI · desc] [WhenUse] 다음 턴에 낡은 우산 소환
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].desc
   EN: [WhenUse] Spawn an Old Umbrella next turn
   PL: [WhenUse] przywołuje Stary Parasol w następnej turze

58. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] jeżeli jednostka zaatakowała Wino Wróżek, w następnej turze przywraca 10% HP i zyskuje 2 Wzrostu Mocy Ataku, 2 Pośpiechu i 2 Ochrony.

59. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wino Wróżek

60. [AI · name] 상처 훑기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809201].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

61. [AI · desc] 편성 순서가 가장 빠른 대상 우선 공격\n[WhenUse] 보옥이 있으면, 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].desc
   EN: Prioritizes the target with the earliest Deployment Order\n[WhenUse] When there is Baoyu, the Precious Jade, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 5 ([Laceration] + [Burst]) on target (max 2)
   PL: priorytet: cel z najwcześniejszą kolejnością rozmieszczenia\n[WhenUse] jeżeli jest Baoyu, Drogocenny Nefryt, wszystkie Monety tej Umiejętności stają się [SuperCoin]\n[WhenUse] Moc Monety +1 za każde 5 (suma [Laceration] i [Burst]) celu (maks. 2)

62. [AI · name] 선인님들 지켜봐주세요...!
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118704].levelList[level=1].name
   EN: Please Watch me, O Xianren...!
   PL: Proszę, Bądźcie mi świadkami, O, Xianrenowie...!

63. [AI · desc] [CantDuel]\n[WhenUse] 적에게 피해를 주지 않으며, 다음 턴에 굳어진 꿈을 생성함\n[WhenUse] [RegainedStrength] 5당 부여하는 [Laceration] 횟수 1증가 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Does not deal any damage against enemies; generate Coagulated Dream units next turn\n[WhenUse] For every 5 [RegainedStrength], inflict +1 more [Laceration] Count (max 2)
   PL: [CantDuel]\n[WhenUse] nie zadaje wrogom żadnych obrażeń; tworzy jednostki „Skrzepnięty Sen” w następnej turze\n[WhenUse] za każde 5 [RegainedStrength] nakłada o 1 więcej Licznika [Laceration] (maks. 2)

64. [AI · name] 내려치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139001].levelList[level=1].name ; dataList[id=139002].levelList[level=1].name
   EN: Slam
   PL: Rozbicie

65. [AI · name] 상처 훑기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140801].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

66. [AI · desc] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 얻음.
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If this unit attacked Fairy Wine, apply the following effects next turn:\n- Heal 10% HP\n- Gain 2 [Enhancement]\n- Gain 2 [Agility]\n- Gain 2 [Protection]
   PL: [OnSucceedAttack] jeżeli ta jednostka zaatakowała Wino Wróżek, w następnej turze stosuje następujące efekty:\n- przywraca 10% HP\n- zyskuje 2 [Enhancement]\n- zyskuje 2 [Agility]\n- zyskuje 2 [Protection]

67. [AI · desc] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].desc
   EN: Prioritizes Fairy Wine
   PL: priorytet: Wino Wróżek

68. [AI · desc] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].desc
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: Teatry Ciała\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

69. [AI · desc] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 8 얻음</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].desc
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>8 [AttackDmgDown]</u></b></mark></color>
   PL: priorytet: Uczennica z Serdecznego Palca - Albina\n[DefeatDuel] zyskuje <color=#ff6000><mark=#ff000040><b><u>8 [AttackDmgDown]</u></b></mark></color>

70. [AI · name] 출입 금지
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852101].levelList[level=1].name
   EN: Do Not Enter
   PL: Wstęp Wzbroniony

71. [AI · name] 참선
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852706].levelList[level=1].name
   EN: Dhyāna
   PL: Medytacja

72. [AI · desc] [WhenUse] [Charge] 횟수 전부 소모\n[DefeatDuel] 다음 턴에 마을 주민의 심장 노출
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951904].levelList[level=1].desc
   EN: [WhenUse] Consume all [Charge] count\n[DefeatDuel] Expose Heart of the Townsfolk next turn
   PL: [WhenUse] zużywa wszystkie Liczniki [Charge]\n[DefeatDuel] odsłania Serce Mieszkańca Miasteczka w następnej turze

73. [AI · name] 출입 금지
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952601].levelList[level=1].name
   EN: Do Not Enter
   PL: Wstęp Wzbroniony

74. [AI · name] 참선
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953405].levelList[level=1].name
   EN: Dhyāna
   PL: Medytacja

75. [AI · desc] [OnSucceedAttack] 대상의 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 5 이상이라면, 가하는 피해가 0이 됨.\n신사 요정이 다음 턴에 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>, deal 0 damage.\nFairy Gentleman will be Staggered next turn.
   PL: [OnSucceedAttack] jeżeli cel ma 5+ <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Pijackiego Nastroju</link></u></color>, zadaje 0 obrażeń.\nWróżkowy Dżentelmen przechodzi w stan Przełamania w następnej turze.

76. [AI · desc] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 70%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].desc
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 70% HP
   PL: [StartBattle] przywołuje Wino Wróżek w następnej turze\n[DefeatDuel] Wino Wróżek zostaje przywołane z 70% HP

77. [AI · name] 상처 훑기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854501].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

78. [AI · desc] [StartBattle] 다음 턴에 굴절된 클로버 생성.\n[DefeatDuel] 굴절된 클로버의 체력이 50%인 상태로 생성됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854504].levelList[level=1].desc
   EN: [StartBattle] Spawn a Refracted Clover next turn.\n[DefeatDuel] The Refracted Clover spawns with 50% HP.
   PL: [StartBattle] przywołuje Załamany Clover w następnej turze.\n[DefeatDuel] Załamany Clover zostaje przywołany z 50% HP.

79. [AI · desc] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 50%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].desc
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 50% HP
   PL: [StartBattle] przywołuje Wino Wróżek w następnej turze\n[DefeatDuel] Wino Wróżek zostaje przywołane z 50% HP

80. [AI · desc] 신사 요정이 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: Fairy Gentleman becomes Staggered next turn
   PL: Wróżkowy Dżentelmen przechodzi w stan Przełamania w następnej turze

81. [AI · desc] [StartBattle] 다음 턴에 굴절된 요정주 소환\n[DefeatDuel] 굴절된 요정주 체력 50%로 소환됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].desc
   EN: [StartBattle] Summon Refracted Fairy Wine next turn\n[DefeatDuel] Refracted Fairy Wine summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przywołuje Załamane Wino Wróżek w następnej turze\n[DefeatDuel] Załamane Wino Wróżek zostaje przywołane z 50% HP\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

82. [AI · name] 상처 훑기
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960301].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

83. [AI · desc] [Laceration] 위력이 가장 높은 대상 우선 공격\n[StartBattle] 다음 턴에 굴절된 클로버 생성\n[DefeatDuel] 굴절된 클로버의 체력이 50%인 상태로 생성됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].desc
   EN: Prioritizes target that has the most [Laceration] Potency\n[StartBattle] Summon Refracted Clover next turn\n[DefeatDuel] Refracted Clover summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z największą Siłą [Laceration]\n[StartBattle] przywołuje Załamany Clover w następnej turze\n[DefeatDuel] Załamany Clover zostaje przywołany z 50% HP\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

84. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>일방 공격이거나 합 패배 시, 피해량 +300%</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>대상에게 [ResultReduction]가 있으면, 합 위력 +20</u></b></mark></color>\n[WinDuel] 공격 대상의 수비 스킬을 발동시키지 않음\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘네가 이겼어’ 사용함
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955605].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this Skill is an Unopposed Attack, or if this Skill loses a Clash, deal +300% damage</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>If target has [ResultReduction], Clash Power +20</u></b></mark></color>\n[WinDuel] This Skill does not trigger the target's Defense Skill\n[WinDuel] End this Skill and use "You Win..." on the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli to atak bez kontr lub ta Umiejętność przegrywa Starcie, zadaje +300% obrażeń</u></b></mark></color>\n[StartDuel] <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [ResultReduction], Moc Starcia +20</u></b></mark></color>\n[WinDuel] ta Umiejętność nie aktywuje Umiejętności obronnej celu\n[WinDuel] kończy tę Umiejętność i używa na celu „Wygrałeś..."

85. [AI · desc] 이 스킬은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color> 시에만 발동\n[WhenUse] 자신이 보유한 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 모두 소모</u></b></mark></color>. 소모한 만큼 마지막 코인 재사용 (최대 5회)
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956801].levelList[level=1].desc
   EN: This Skill activates only when <color=#ff6000><mark=#ff000040><b><u>the "Inverted Scale" Part is hit as the main target</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Consume all [YesdragonSelfRefraction]</u></b></mark></color> on self and Reuse the final Coin (# of Stacks consumed) times (max 5 times)
   PL: ta Umiejętność aktywuje się tylko gdy <color=#ff6000><mark=#ff000040><b><u>część „Odwrócona Łuska" zostanie trafiona jako główny cel</u></b></mark></color>\n[WhenUse] zużywa <color=#ff6000><mark=#ff000040><b><u>wszystkie własne [YesdragonSelfRefraction]</u></b></mark></color> i ponownie używa ostatniej monety (liczba zużytych Stosów) razy (maks. 5)

86. [AI · desc] [WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 2당</u></b></mark></color>, 기본 위력 +1\n[WhenUse] 대상에게 [Binding] 혹은 [Paralysis]가 있으면, 기본 위력 +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>다음 턴에 <noparse>매화침</noparse> 소환</u></b></mark></color>\n[DefeatDuel] 대상의 정신력 5 회복\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u><noparse>매화침</noparse>을 소환하지 않으며</u></b></mark></color>, 머리 부위가 <color=#ff6000><mark=#ff000040><b><u>고정 피해</u></b></mark></color>를 받음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956804].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 <color=#ff6000><mark=#ff000040><b><u>for every 2 [YesdragonSelfRefraction]</u></b></mark></color> on self\n[WhenUse] If target has [Binding] or [Paralysis], Base Power +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Spawn "Flower-burying Pin" next turn</u></b></mark></color>\n[DefeatDuel] Heal 5 SP on target\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Does not spawn "Flower-burying Pin"</u></b></mark></color>, and the head takes <color=#ff6000><mark=#ff000040><b><u>fixed damage</u></b></mark></color>
   PL: [WhenUse] Moc Bazowa +1 <color=#ff6000><mark=#ff000040><b><u>za każde 2 [YesdragonSelfRefraction]</u></b></mark></color> na sobie\n[WhenUse] jeżeli cel ma [Binding] lub [Paralysis], Moc Bazowa +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>przyzywa "<noparse>Szpila Grzebiąca Kwiaty</noparse>" w następnej turze</u></b></mark></color>\n[DefeatDuel] odnawia celowi 5 Poczytalności\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>nie przyzywa "<noparse>Szpila Grzebiąca Kwiaty</noparse>"</u></b></mark></color>, a głowa otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia</u></b></mark></color>

87. [AI · desc] [CantDuel][CantChangeTarget]\n<color=#ff6000><mark=#ff000040><b><u><noparse>매화침</noparse>을 타겟으로 지정</u></b></mark></color>\n<noparse>매화침</noparse>이 사망했을 경우 해당 스킬이 취소됨
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956807].levelList[level=1].desc ; dataList[id=956908].levelList[level=1].desc
   EN: [CantDuel][CantChangeTarget] \n<color=#ff6000><mark=#ff000040><b><u>Targets "Flower-burying Pin"</u></b></mark></color>\nIf "Flower-burying Pin" is destroyed, cancel this Skill
   PL: [CantDuel][CantChangeTarget]\n<color=#ff6000><mark=#ff000040><b><u>wskazuje "<noparse>Szpila Grzebiąca Kwiaty</noparse>" jako cel</u></b></mark></color>\njeżeli "<noparse>Szpila Grzebiąca Kwiaty</noparse>" zginie, ta Umiejętność zostaje anulowana

88. [AI · desc] [WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 2당</u></b></mark></color>, 기본 위력 +1\n[WhenUse] 대상에게 [Binding] 혹은 [Paralysis]가 있으면, 기본 위력 +2\n[WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 5 이상이면</u></b></mark></color>, 코인 위력 +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>다음 턴에 <noparse>매화침</noparse> 소환</u></b></mark></color>\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u><noparse>매화침</noparse>을 소환하지 않음</u></b></mark></color>
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956905].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 <color=#ff6000><mark=#ff000040><b><u>for every 2 [YesdragonSelfRefraction]</u></b></mark></color> on self\n[WhenUse] If target has [Binding] or [Paralysis], Base Power +2\n[WhenUse] If this unit has <color=#ff6000><mark=#ff000040><b><u>5+ [YesdragonSelfRefraction]</u></b></mark></color>, Coin Power +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Spawn "Flower-burying Pin" next turn</u></b></mark></color>\n[DefeatDuel]<color=#ff6000><mark=#ff000040><b><u>Does not spawn "Flower-burying Pin"</u></b></mark></color>
   PL: [WhenUse] Moc Bazowa +1 <color=#ff6000><mark=#ff000040><b><u>za każde 2 [YesdragonSelfRefraction]</u></b></mark></color> na sobie\n[WhenUse] jeżeli cel ma [Binding] lub [Paralysis], Moc Bazowa +2\n[WhenUse] jeżeli ta jednostka ma <color=#ff6000><mark=#ff000040><b><u>5+ [YesdragonSelfRefraction]</u></b></mark></color>, Moc Monet +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>przyzywa "<noparse>Szpila Grzebiąca Kwiaty</noparse>" w następnej turze</u></b></mark></color>\n[DefeatDuel]<color=#ff6000><mark=#ff000040><b><u>nie przyzywa "<noparse>Szpila Grzebiąca Kwiaty</noparse>"</u></b></mark></color>

89. [AI · desc] 최대 위력이 가장 높은 스킬 슬롯을 우선 지정함\n[WhenUse] 이 스킬 종료 시까지\n- 자신의 [Breath] 1당, 공격으로 받는 피해량 -2% (최소 -80%)\n- 자신의 [Breath] 1당, 합 위력 -1 (최소 -30)\n- 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 ‘골단’ 사용\n[EndBattle] 다음 턴까지 ‘육참’ 사용 불가능
   źródło: Skills_Assist-exme.json :: dataList[id=40004004].levelList[level=1].desc
   EN: Targets the Skill Slot that has the highest max Power\n[WhenUse] Until this Skill ends:\n- Take -2% damage from Attacks for every [Breath] on self (min -80%)\n- Clash Power -1 for every [Breath] on self (min -30)\n- Cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Use "To Claim Their Bones" after being hit\n[EndBattle] Cannot use "Yield My Flesh" until next turn
   PL: celuje w Slot Umiejętności z najwyższą maksymalną Mocą\n[WhenUse] do końca tej Umiejętności:\n- otrzymuje o 2% mniej obrażeń z Ataków za każde 1 [Breath] tej jednostki (min. -80%)\n- Moc Starcia -1 za każde 1 [Breath] tej jednostki (min. -30)\n- nie przechodzi w Przełamanie od otrzymywanych obrażeń\n[WinDuel] zyskuje 5 [Breath]\n[DefeatDuel] po otrzymaniu trafienia używa „Łamanie Kości”\n[EndBattle] do następnej tury nie może użyć „Oddam Ciało”

90. [AI · name] 육참
   źródło: Skills_Assist-exme.json :: dataList[id=40004004].levelList[level=1].name
   EN: Yield My Flesh
   PL: Oddam Ciało

91. [AI · name] 바이올렛 브레이크 슬램!
   źródło: Skills_Assist-twth.json :: dataList[id=40003705].levelList[level=1].name
   EN: Violet~ Breaking Slam!
   PL: Violet~ Breaking Slam!

92. [AI · desc] [CriticalEnemyTargetKillFail] 대상에게 적참 사용
   źródło: Skills_Assist.json :: dataList[id=40000102].levelList[level=5].coinlist[#3].coindescs[#3].desc
   EN: [CriticalEnemyTargetKillFail] Use Crimson Cleave against the target
   PL: [CriticalEnemyTargetKillFail] używa „Szkarłatne Rozpłatanie” na celu

93. [AI · desc] [CriticalEnemyTargetKill] 무작위 대상에게 적참 사용
   źródło: Skills_Assist.json :: dataList[id=40000102].levelList[level=5].coinlist[#3].coindescs[#4].desc
   EN: [CriticalEnemyTargetKill] Use Crimson Cleave against a random enemy
   PL: [CriticalEnemyTargetKill] używa „Szkarłatne Rozpłatanie” na losowym wrogu

94. [AI · desc] [WhenUse] 대상의 부정적인 효과 2개 당 기본 위력 +2 (최대 10)\n[OnSucceedEvade] 다음 턴에 [Breath] 3 얻음. (스킬 당 최대 2회)\n[OnSucceedEvade] 적참을 사용 (턴 당 1회).
   źródło: Skills_Assist.json :: dataList[id=40000104].levelList[level=4].desc
   EN: [WhenUse] Base Power +2 for every 2 types of negative effect on target (max 10)\n[OnSucceedEvade] Gain 3 [Breath] next turn. (2 times per Skill)\n[OnSucceedEvade] Use Crimson Cleave (once per turn)
   PL: [WhenUse] Moc Bazowa +2 za każde 2 rodzaje negatywnych efektów celu (maks. 10)\n[OnSucceedEvade] zyskuje 3 [Breath] w następnej turze. (maks. 2 razy na Umiejętność)\n[OnSucceedEvade] używa „Szkarłatne Rozpłatanie” (1 raz na turę)

95. [AI · abName] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].abName ; dataList[id=2060211].levelList[level=3].abName ; dataList[id=2060211].levelList[level=4].abName ; dataList[id=2060221].levelList[level=1].abName ; dataList[id=2060221].levelList[level=3].abName ; dataList[id=2060221].levelList[level=4].abName ; dataList[id=2080211].levelList[level=1].abName ; dataList[id=2080211].levelList[level=3].abName ; dataList[id=2080211].levelList[level=4].abName ; dataList[id=2080221].levelList[level=1].abName ; dataList[id=2080221].levelList[level=3].abName ; dataList[id=2080221].levelList[level=4].abName
   EN: Pink Shoes
   PL: Różowe Buciki

96. [AI · name] 상처 훑기
   źródło: Skills_Enemy-a1c8p3.json :: dataList[id=9021402].levelList[level=1].name
   EN: Skim Wounds
   PL: Przeszarpnięcie Ran

97. [AI · desc] [OnSucceedAttack] 오래된 게딱지 탄 1 소모
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend 1 Molted Shell Shot
   PL: [OnSucceedAttack] zużywa 1 Strzał Zrzuconym Pancerzem

98. [AI · name] 출입 금지
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104901].levelList[level=1].name ; dataList[id=7105701].levelList[level=1].name
   EN: Do Not Enter
   PL: Wstęp Wzbroniony

99. [AI · name] 퍼니싱 버니싱 피니싱
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].name ; dataList[id=1011705].levelList[level=4].name
   EN: Punishing Burnishing Finishing
   PL: Punishing Burnishing Finishing

100. [AI · desc] [WhenUse] [Breath] 3 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].desc
   EN: [WhenUse] Gain 3 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: [WhenUse] Zyskuje 3 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

101. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">4</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=2].desc
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">4</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: <style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma własnej Mocy [Breath] i Mocy [Vibration] celu) (maks. 2)</style>\n[WhenUse] Zyskuje <style="highlight">4</style> [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">2</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

102. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 4 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=4].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 4 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma własnej Mocy [Breath] i Mocy [Vibration] celu) (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje 4 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +2\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Używa ostatniej monety ponownie\n[WinDuel] Zyskuje w następnej turze 1 [PenetrateDamageUp] (1 raz na turę)

103. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń\n[WinDuel] Nakłada 2 [Vibration] na celu i wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

104. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">40%</style>\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=4].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">40</style>% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">40</style>% obrażeń\n[WinDuel] Nakłada 2 [Vibration] na celu i wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1

105. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +30%\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +30% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność liczy się jako Umiejętność ataku, nawet gdy uruchamia zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc Obrony, a podlega efektom zmieniającym Moc Ataku\nMoc Starcia +1 za każde 2 [WedgeMarkGreen] na celu (maks. 4)\n[WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +30% obrażeń\n[WinDuel] Nakłada 4 [Vibration] na celu i wywołuje [VibrationExplosion]\n[EndSkill] Całe [WedgeMarkGreen] celu wygasa\n[EndSkill] Tożsamość sojusznicza <noparse>Biura Klina</noparse> — Szefowa Otis zyskuje 3 [ComboWedge]

106. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">50%</style>\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=4].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">50</style>% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność liczy się jako Umiejętność ataku, nawet gdy uruchamia zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc Obrony, a podlega efektom zmieniającym Moc Ataku\nMoc Starcia +1 za każde 2 [WedgeMarkGreen] na celu (maks. 4)\n[WhenUse] Jeżeli cel ma 6+ (suma własnej Mocy [Breath] i Mocy [Vibration] celu), Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Przy Rezonansie z Umiejętnościami Fiksera Biura Klina Sinclaira uruchamia następujące efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">50</style>% obrażeń\n[WinDuel] Nakłada 4 [Vibration] na celu i wywołuje [VibrationExplosion]\n[EndSkill] Całe [WedgeMarkGreen] celu wygasa\n[EndSkill] Tożsamość sojusznicza <noparse>Biura Klina</noparse> — Szefowa Otis zyskuje 3 [ComboWedge]

107. [AI · desc] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n<style="highlight">[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=3].desc
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n<style="highlight">[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End</style>\n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Przy 60+ [NoirSuitAlly]\nefekt ten zmienia się w [RealisationAlly] w następnej turze\n- Poniżej 60 [RealisationAlly]\nefekt ten zmienia się w [NoirSuitAlly] w następnej turze\n<style="highlight">[BeforeUse] Przy 60+ [RealisationAlly] uruchamia się jako „Single Kick - Couture Multiple” (1 raz na turę)\n- Jeżeli ten efekt się uruchomił, zużywa całe [RealisationAlly] na koniec ataku</style>\n[WhenUse] Zwiększa własny Licznik [ChargeNoirAlly] o 2 (2 razy na turę)

108. [AI · desc] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3/5 이상이면, 코인 위력 +1/+2</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=4].desc
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End\n<style="highlight">[WhenUse] At 3+/5+ [ChargeNoirAlly] Potency, Coin Power +1/+2</style> \n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Przy 60+ [NoirSuitAlly]\nefekt ten zmienia się w [RealisationAlly] w następnej turze\n- Poniżej 60 [RealisationAlly]\nefekt ten zmienia się w [NoirSuitAlly] w następnej turze\n[BeforeUse] Przy 60+ [RealisationAlly] uruchamia się jako „Single Kick - Couture Multiple” (1 raz na turę)\n- Jeżeli ten efekt się uruchomił, zużywa całe [RealisationAlly] na koniec ataku\n<style="highlight">[WhenUse] Przy 3+/5+ Mocy [ChargeNoirAlly] Moc Monet +1/+2</style>\n[WhenUse] Zwiększa własny Licznik [ChargeNoirAlly] o 2 (2 razy na turę)

109. [AI · name] 원 킥 - 쿠튀르 뮐티플
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].name ; dataList[id=1041605].levelList[level=4].name
   EN: Single Kick - Couture Multiple
   PL: Single Kick - Couture Multiple

110. [AI · desc] [WhenUse] [Breath] 1 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].desc
   EN: [WhenUse] Gain 1 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Zyskuje 1 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

111. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">2</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=2].desc
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">2</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: <style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. 2)</style>\n[WhenUse] Zyskuje <style="highlight">2</style> [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">2</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

112. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=4].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +2\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Ponownie używa ostatnią monetę 1 raz

113. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage
   PL: [WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń

114. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=4].desc
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage
   PL: [WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">30%</style> obrażeń

115. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku\nMoc Starcia +1 za każde 2 [WedgeMarkYellow] celu (maks. 4)\n[WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +1\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +20% obrażeń\n[EndSkill] Usuwa cały [WedgeMarkYellow] celu\n[EndSkill] Sojusznik Tożsamości Szef <noparse>Biura Klina</noparse> Outis zyskuje 3 [ComboWedge]

116. [AI · desc] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=4].desc
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku\nMoc Starcia +1 za każde 2 [WedgeMarkYellow] celu (maks. 4)\n[WhenUse] Przy 6+ (suma Mocy [Breath] własnej i Mocy [Vibration] celu) Moc Monet +1\n[WhenUse] Zyskuje 2 [Breath]\n[ComboSkill]: Po Rezonansie z Umiejętnościami Fiksera <noparse>Biura Klina</noparse> Don Quixote uruchamia poniższe efekty (1 raz na turę):\n- [WhenUse] Moc Starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje 1 [BattleFieldKnow]\n- [WhenUse] Zadaje +<style="highlight">30%</style> obrażeń\n[EndSkill] Usuwa cały [WedgeMarkYellow] celu\n[EndSkill] Sojusznik Tożsamości Szef <noparse>Biura Klina</noparse> Outis zyskuje 3 [ComboWedge]
