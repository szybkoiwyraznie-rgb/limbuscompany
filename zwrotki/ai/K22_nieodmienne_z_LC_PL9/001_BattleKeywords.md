# Zwrotka AI K22 — Ahab i Queequeg nieodmienne jak u Tłumacza (LC_PL9)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K22_nieodmienne_z_LC_PL9.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 2

1. [AI · desc] 에이해브를 공격하는 스킬의 타겟팅이 자신의 슬롯으로 이동됨.\n이 효과를 가진 캐릭터의 슬롯 가중치가 무제한으로 증가함.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBs].desc
   EN: Pull skills targeting Ahab to this unit's slot.\nThe unit with this effect has unlimited Slot Weight.
   PL: Umiejętności atakujące Ahab przenoszą celowanie na slot tej jednostki.\nWaga Slotu jednostki z tym efektem rośnie bez limitu.

2. [AI · desc] 에이해브의 공격 스킬 종료 시 에이해브가 공격한 대상을 1회 일방 공격함.\n이 때 사용하는 스킬은 '명령을 받들어...' 스킬과 동일한 코인 값, 코인 효과, 공격 레벨을 가짐.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBt].desc
   EN: After Ahab's attack, commence unopposed attack against the same target Ahab attacked.\nThe Skill used in this action has the same Offense Level, Coin values and effects as this unit's 'I Follow Orders...' Skill.
   PL: Po zakończeniu Umiejętności ataku Ahab jednostka wykonuje 1 Atak Jednostronny na cel, którego Ahab zaatakował.\nUmiejętność użyta w ten sposób ma takie same wartości i efekty Monet oraz Poziom Ataku jak Umiejętność „Z rozkazu...” tej jednostki.
