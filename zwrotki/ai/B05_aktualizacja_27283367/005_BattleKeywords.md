# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `BattleKeywords` · elementów: 58

1. [AI · desc] - 공격 레벨 10 감소\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].desc
   limit: do 180 znaków
   EN: - Offense Level -10\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom Ataku -10\n- Na koniec tury nie zyskuje Poziomu Obrony z efektu Siła nóg【Wu】; zamiast tego zyskuje Wzrost Poziomu Ataku równy wartości Siły nóg【Wu】


2. [AI · flavor] “…아가씨를 해하려는 모든 것들을… 짓밟아 죽이리…”
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].flavor
   limit: do 120 znaków
   EN: "I'll trample anyone who dares to hurt my lady... I'll trample them to death... "
   PL: „...Wszystko, co ośmieli się skrzywdzić moją panią... zdeptam na śmierć…”


3. [AI · name] 광폭화
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].name
   limit: do 40 znaków
   EN: Berserking
   PL: Szalone Kwitnienie


4. [AI · desc] - 공격 레벨 3 감소\n- 방어 레벨 3 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].desc
   limit: do 120 znaków
   EN: - Offense Level -3\n- Defense Level -3\n- Take 1% HP damage with every Clash
   PL: - Poziom Ataku -3\n- Poziom Obrony -3\n- Otrzymuje 1% Maks. HP obrażeń przy każdym Starciu


5. [AI · name] 퍼지는 뱀 독
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].name
   limit: do 40 znaków
   EN: Spreading Snake Venom
   PL: Rozprzestrzeniający się Jad Węża


6. [AI · desc] - 공격 레벨 15 감소\n- 방어 레벨 15 감소\n\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: BattleKeywords-cultivation.json :: dataList[id=CrazyWei].desc
   limit: do 200 znaków
   EN: - Offense Level -15\n- Defense Level -15\n\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom Ataku -15\n- Poziom Obrony -15\n\n- Na koniec tury nie zyskuje Poziomu Obrony z efektu Siła nóg【Wu】; zamiast tego zyskuje Wzrost Poziomu Ataku równy wartości Siły nóg【Wu】


7. [AI · desc] - 최댓값: 1\n- 이 효과를 지니는 동안 공격 스킬의 최종 위력 4 증가, 받는 피해량 30% 증가\n- 출혈 위력 부여 코인 적중 시 추가로 출혈을 2 부여함 (턴 당 최대 10)\n- 자신에게 호흡이 있으면 크리티컬 피해량 +50%\n- 턴 종료시 소멸
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkAwakening].desc
   limit: do 350 znaków
   EN: - Max Stack: 1\n- As long as this unit has this effect, Attack Skills gain 4 Final Power and take +30% damage\n- On Hit with a Coin that inflicts Bleed Potency: inflict +2 more Bleed On Hit (max 10 per turn)\n- If this unit has Poise, deal +50% damage\n- Expires at Turn End
   PL: - Maks. stosów: 1\n- Dopóki posiada ten efekt: Moc Końcowa Umiejętności ataku +4 i otrzymuje +30% obrażeń\n- Przy trafieniu Monetą nakładającą Siłę Krwawienia nakłada dodatkowo 2 Krwawienia (maks. 10 na turę)\n- Jeżeli posiada Oddech, zadaje +50% obrażeń Krytycznych\n- Znika na koniec tury


8. [AI · desc] - 공격 레벨 7 감소\n- 방어 레벨 7 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJin].desc
   limit: do 120 znaków
   EN: - Offense Level -7\n- Defense Level -7\n- Take 1% HP damage with every Clash
   PL: - Poziom Ataku -7\n- Poziom Obrony -7\n- Otrzymuje 1% Maks. HP obrażeń przy każdym Starciu


9. [AI · desc] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   limit: do 160 znaków
   EN: - Heal 3 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 3 Poczytalności\n- Min. i Maks. Szybkość +1\n- Poziom Ataku +2\n- Poziom Obrony +2\n- Nie zyskuje Krwawienia


10. [AI · desc] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   limit: do 220 znaków
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 1 Attack Power Up and 1 Protection every turn\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 5 Poczytalności\n- Min. i Maks. Szybkość +1,\n- Co turę zyskuje 1 Wzrost Mocy Ataku i 1 Ochrony\n- Poziom Ataku +2\n- Poziom Obrony +2\n- Nie zyskuje Krwawienia


11. [AI · desc] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   limit: do 260 znaków
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 3 Offense Levels\n- Gain 3 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 5 Poczytalności\n- Min. i Maks. Szybkość +1; co turę zyskuje 1 Wzrost Mocy Ataku i 1 Ochrony\n- Podstawowe Umiejętności zyskują 1 Moc Starcia\n- Poziom Ataku +3\n- Poziom Obrony +3\n- Nie zyskuje Krwawienia


12. [AI · desc] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   limit: do 260 znaków
   EN: - Heal 10 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 4 Offense Levels\n- Gain 4 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 10 Poczytalności\n- Min. i Maks. Szybkość +1; co turę zyskuje 1 Wzrost Mocy Ataku i 1 Ochrony\n- Podstawowe Umiejętności zyskują 1 Moc Starcia\n- Poziom Ataku +4\n- Poziom Obrony +4\n- Nie zyskuje Krwawienia


13. [AI · desc] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   limit: do 300 znaków
   EN: - Heal 15 SP every turn\n- Gain 2 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Base Skills gain 1 Coin Power\n- Gain 5 Offense Levels\n- Gain 5 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 15 Poczytalności\n- Min. i Maks. Szybkość +2; co turę zyskuje 1 Wzrost Mocy Ataku i 1 Ochrony\n- Podstawowe Umiejętności zyskują 1 Moc Starcia\n- Podstawowe Umiejętności zyskują 1 Moc Monety\n- Poziom Ataku +5\n- Poziom Obrony +5\n- Nie zyskuje Krwawienia


14. [AI · desc] - 기본값 : 5\n- 주살\n- 대상에게 크리티컬 피해를 받아 파열이 발동될 때, 1 감소\n- 버프 효과에 의해 감소할 때, 공격 레벨 감소 1 또는 방어 레벨 감소 1 얻음 (턴당 최대 3회)\n- 버프 효과에 의해 감소할 때, 수치가 0이면, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords.json :: dataList[id=BurstPoison].desc
   limit: do 530 znaków
   EN: - Base Stack: 5\n- Deathrite\n- When getting Rupture triggered by a Critical Hit from the target, lose 1 Stack\n- When losing Stacks due to this effect, gain 1 Offense Level Down or 1 Defense Level Down (3 times per turn)\n- When losing Stacks due to this effect, if the Stack drops to 0, take Gluttony damage equal to Rupture Potency on self\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 5\n- Obrzęd Śmierci\n- Gdy Rozerwanie zostanie wywołane przez trafienie krytyczne celu, maleje o 1\n- Tracąc stosy z tego efektu, zyskuje 1 Spadek Poziomu Ataku lub 1 Spadek Poziomu Obrony (maks. 3 razy na turę)\n- Tracąc stosy z tego efektu, przy wartości 0 otrzymuje obrażenia Obżarstwa równe Mocy Rozerwania\n※ Ten efekt nie odświeża się.


15. [AI · desc] - 메인 타겟에게 기본 공격 스킬로 가하는 크리티컬 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].desc
   limit: do 120 znaków
   EN: - Base Attack Skills deal +20% damage on Critical Hit against the main target
   PL: - Podstawowe Umiejętności ataku zadają głównemu celowi +20% obrażeń Krytycznych


16. [AI · flavor] 취기에 모든 것이 흔들려 보여도 떨어지던 딸아이만큼은 늘 선명하구나.
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].flavor
   limit: do 170 znaków
   EN: No matter how the drink makes the world reel, the sight of my daughter falling through the air... haunts me with horrifying clarity.
   PL: Choć w upojeniu wszystko się chwieje, spadająca córka zawsze jest wyraźna.


17. [AI · name] 정신 각성[취기]
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].name
   limit: do 50 znaków
   EN: Mental Awakening [Drunken Haze]
   PL: Przebudzenie Umysłu [Upojenie]


18. [AI · desc] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화됨\n- 강화 효과는 중첩됨\n\n· 흑수 - 오 필두 이상 : 기본 스킬의 마지막 코인 적중 시, 진동 폭발 1회 (턴 당 1회)\n· 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%\n· 흑수 - 미 돈키호테 : 스킬로 파열 위력 또는 횟수 부여 시, 침잠 1 부여 (턴당 3회)\n· 흑수 - 묘 료슈 : 자신의 속도가 대상보다 빠르면, 피해량 +5%\n· 흑수 - 사 필두 뫼르소 : 기본 스킬 최종 위력 +2, H사 소속 아군 인격에게 존명을 명령했으면, 피해량 증가 2 부여, H사 소속 아군 인격이 대기 해제 또는 복귀했으면, 피해량 증가 2 부여\n· 흑수 - 유 필두 히스클리프 : 자신의 기본 스킬로 공격 적중 시 해당 적에게 가한 탐식 피해의 5%만큼 분노 피해를 줌\n· 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)\n· 흑수 - 유 싱클레어 : 스킬로 파열 위력 또는 횟수 부여 시, 화상 1 부여 (턴 당 3회)\n· 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)\n· 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCountHonglu].desc
   limit: do 1690 znaków
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with\n- The Heishou Bolus Contamination effects can stack with each other\n\n  · Heishou - Wu Adept Yi Sang: On Hit with a Base Skill's Final Coin, trigger Tremor Burst once (once per turn)\n  · Heishou - Mao Adept Faust: take -5% damage from Skills\n  · Heishou - Wei Don Quixote: Inflict 1 Sinking upon inflicting Rupture Potency or Count by using a Skill (3 times per turn)\n  · Heishou - Mao Ryōshū: if this unit's Speed is faster than the target's, deal +5% damage\n  · Heishou - Si Adept Meursault: Base Skills gain Final Power +2; when bestowing Exalted Command on allied <H Corp.> Identities, apply 2 Damage Up on the said Identity; when an allied <H Corp.> Identity Substitutes in or Returns to the field, apply 2 Damage Up on the said Identity\n  · Heishou - You Adept Heathcliff: On Hit using this unit's Base Skill: Deal 5% of Gluttony damage dealt as Wrath damage\n  · Heishou - Si Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)\n  · Heishou - You Sinclair: When using a Skill to inflict Rupture Potency or Count, inflict 1 Burn (3 times per turn)\n  · Heishou - Mao Outis: inflict +1 Rupture Count On Hit with Unopposed Attacks (once per turn)\n  · Heishou - Si Gregor: Gain +1 Poise Count when dealing Rupture damage (once per turn)
   PL: - Maks.: 11\n- Władca Hongyuan Hong Lu zyskuje wzmocnienia zależnie od Heishou, z którym wykonał połączenie\n- Efekty się kumulują\n\n· Wataha Heishou - Przodownik Gałęzi Wu Yi Sang: przy trafieniu ostatnią Monetą Podstawowej Umiejętności wywołuje 1 Wybuch Drżenia (raz na turę)\n· Wataha Heishou - Przodownik Gałęzi Mao Faust: otrzymywane obrażenia od Umiejętności -5%\n· Wataha Heishou - Gałąź Wei Don Quixote: nałożenie Umiejętnością Siły lub Licznika Rozerwania nakłada 1 Zatonięcia (do 3 razy na turę)\n· Wataha Heishou - Gałąź Mao Ryōshū: jeśli Szybkość przewyższa cel, zadawane obrażenia +5%\n· Wataha Heishou - Przodownik Gałęzi Si Meursault: Moc Końcowa Podstawowych Umiejętności +2; po wydaniu Czcigodnego Rozkazu sojuszniczej Tożsamości z H Corp. nakłada na nią 2 Wzrostu Obrażeń; gdy sojusznicza Tożsamość z H Corp. wejdzie przez Wejście Rezerwy lub Powrót, nakłada na nią 2 Wzrostu Obrażeń\n· Wataha Heishou - Przodownik Gałęzi You Heathcliff: przy trafieniu atakiem własną Podstawową Umiejętnością zadaje temu wrogowi obrażenia Gniewu równe 5% zadanych mu obrażeń Obżarstwa\n· Wataha Heishou - Gałąź Si Rodion: trafienie krytyczne nakłada 1 Rozerwania (do 3 razy na turę)\n· Wataha Heishou - Gałąź You Sinclair: nałożenie Umiejętnością Siły lub Licznika Rozerwania nakłada 1 Oparzenia (do 3 razy na turę)\n· Wataha Heishou - Gałąź Mao Outis: trafienie atakiem niekwestionowanym zwiększa Licznik Rozerwania o 1 (raz na turę)\n· Wataha Heishou - Gałąź Si Gregor: zadanie obrażeń Rozerwaniem zyskuje 1 Licznik Oddechu (raz na turę)


19. [AI · desc] - ‘취수낭랑’ 사용 시 해당 스킬의 공격 종료 시까지 자신의 체력이 10 미만으로 내려가지 않음
   źródło: BattleKeywords.json :: dataList[id=Hoegwangbanjo].desc
   limit: do 160 znaków
   EN: - When using "Plastered Sleep, Unrestrained Ripples", this unit's HP cannot drop below 10 until the said Skill's Attack End
   PL: - Przy użyciu „Pijacki sen, rozkołysane fale” HP tej jednostki nie spada poniżej 10 aż do końca ataku tej Umiejętności


20. [AI · name] 낭랑[浪浪]
   źródło: BattleKeywords.json :: dataList[id=Hoegwangbanjo].name
   limit: do 40 znaków
   EN: Unrestrained Ripples [浪浪]
   PL: Rozkołysane fale [浪浪]


21. [AI · desc] - 파열 효과로 받는 피해량 +10%\n- 파열 인격 또는 호흡 인격에게 받는 피해량 +10%\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=Paju].desc
   limit: do 140 znaków
   EN: - Take +10% damage from Rupture\n- Take +10% damage from Rupture IDs or Poise IDs\n- Expires at Turn End
   PL: - Otrzymuje +10% obrażeń od Rozerwania\n- Otrzymuje +10% obrażeń od Tożsamości Rozerwania lub Tożsamości Oddechu\n- Znika na koniec tury


22. [AI · name] 파주
   źródło: BattleKeywords.json :: dataList[id=Paju].name
   limit: do 40 znaków
   EN: Ruinpour
   PL: Zgubny Toast


23. [AI · desc] - 공격 레벨 +2\n- 기본 스킬의 피해량 +(60/코인 수)% (소수점 버림)\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=SamjaeGeombeop].desc
   limit: do 140 znaków
   EN: - Offense Level +2\n- Base Skills deal +(60 / # of Coins)% damage (rounded down)\n- Expires at Turn End
   PL: - Poziom Ataku +2\n- Podstawowe Umiejętności zadają +(60/liczba Monet)% obrażeń (zaokrąglone w dół)\n- Znika na koniec tury


24. [AI · name] 낭랑검법
   źródło: BattleKeywords.json :: dataList[id=SamjaeGeombeop].name
   limit: do 50 znaków
   EN: Blade Art of Unrestrained Ripples
   PL: Sztuka Miecza Rozkołysanych Fal


25. [AI · desc] - 최댓값: 12\n- 이 효과의 수치가 증가할 때, 자신의 호흡 횟수 1 증가\n- 전투 종료 시 (수치/2)만큼 자신의 호흡 횟수 증가 (최대 4, 소수점 버림)\n- 턴 종료 시 다음 턴에 (수치/2)만큼 신속 얻음 (최대 3, 소수점 버림)\n- 턴 종료 시 수치 1당, 자신의 체력을 최대 체력의 1% 회복 (최대 8%)
   źródło: BattleKeywords.json :: dataList[id=SipOfAlcoholAlly].desc
   limit: do 330 znaków
   EN: - Max Stack: 12\n- When this effect's Stack increases, gain +1 Poise Count\n- Combat End: Gain +(Stack / 2) Poise Count (max 4, rounded down)\n- Turn End: Gain (Stack / 2) Haste next turn (max 3, rounded down)\n- Turn End: Heal 1% HP for every Stack (max 8%)
   PL: - Maks.: 12\n- Gdy wartość tego efektu rośnie, jej Licznik Oddechu rośnie o 1\n- Na koniec walki jej Licznik Oddechu rośnie o (wartość/2) (maks. 4, zaokr. w dół)\n- Na koniec tury zyskuje (wartość/2) Pośpiechu w następnej turze (maks. 3, zaokr. w dół)\n- Na koniec tury za każdy punkt wartości odzyskuje 1% Maks. HP (maks. 8%)


26. [AI · name] 한 모금(眞)
   źródło: BattleKeywords.json :: dataList[id=SipOfAlcoholAlly].name
   limit: do 40 znaków
   EN: Swig (眞)
   PL: Łyczek (眞)


27. [AI · desc] - 최댓값 : 20\n- 수치 10당 공격 레벨 +1\n- 턴당 최대 10까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=SnakeHeatMeursault].desc
   limit: do 130 znaków
   EN: - Max Stack: 20\n- Offense Level +1 for every 10 Stack\n- Can be gained up to 10 Stacks per turn
   PL: - Maks.: 20\n- Poziom Ataku +1 za każde 10 stosów\n- Można zyskać do 10 stosów na turę


28. [AI · name] 패사암야[伯巳暗夜]
   źródło: BattleKeywords.json :: dataList[id=SnakeHeatMeursault].name
   limit: do 50 znaków
   EN: Headserpent's Shadowskulk [伯巳暗夜]
   PL: Głowa Węży w Mroku Nocy [伯巳暗夜]


29. [AI · desc] - 최댓값 : 2\n- 합 위력 -1\n- 공격 레벨 -1\n- 방어 레벨 -1\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=SnakePoison].desc
   limit: do 130 znaków
   EN: - Max Stack: 2\n- Clash Power -1\n- Offense Level -1\n- Defense Level -1\n- Turn End: Lose 1 Stack
   PL: - Maks.: 2\n- Moc Starcia -1\n- Poziom Ataku -1\n- Poziom Obrony -1\n- Na koniec tury maleje o 1


30. [AI · name] 뱀 독
   źródło: BattleKeywords.json :: dataList[id=SnakePoison].name
   limit: do 40 znaków
   EN: Snake Venom
   PL: Jad Węża


31. [AI · desc] - 최댓값 : 1\n- 기본 공격 스킬 적중 시 오혈루 1 부여 (턴 당 10회)
   źródło: BattleKeywords.json :: dataList[id=YesdragonBloodAlly].desc
   limit: do 130 znaków
   EN: - Max Stack: 1\n- On Base Attack Skill Hit, inflict 1 Tarnished Bloodtears (10 times per turn)
   PL: - Maks.: 1\n- Przy trafieniu Podstawową Umiejętnością ataku nakłada 1 Skażonych Krwawych Łez (10 razy na turę)


32. [AI · name] 적우[積雨]
   źródło: BattleKeywords.json :: dataList[id=YesdragonBloodAlly].name
   limit: do 40 znaków
   EN: Gathering Rain [積雨]
   PL: Zbierający się deszcz


33. [AI · desc] - 최댓값 : 10\n- 파열 위력 또는 횟수를 부여하는 기본 스킬로 받는 피해량 +(수치)%\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=YesdragonBlood].desc
   limit: do 160 znaków
   EN: - Max Stack: 10\n- Take +(Stack)% damage from Base Skills that inflict Rupture Potency or Count\n- Turn End: Lose 1 Stack
   PL: - Maks.: 10\n- Otrzymuje +(wartość)% obrażeń od Podstawowych Umiejętności nakładających Siłę lub Licznik Rozerwania\n- Na koniec tury maleje o 1


34. [AI · name] 오혈루
   źródło: BattleKeywords.json :: dataList[id=YesdragonBlood].name
   limit: do 40 znaków
   EN: Tarnished Bloodtears
   PL: Skażone Krwawe Łzy


35. [AI · desc] - 최댓값 : 1\n- 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함 (전투당 1회)\n· 이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함\n· 해당 스킬 종료시 최대 체력의 60%만큼 체력 회복한 뒤, 적우[積雨]를 얻음\n· 홍루인 경우, 오혈읍루 - 종으로 발동하고, 해당 스킬 종료 시 매화첨 제거\n· 싱클레어인 경우, 해당 스킬 종료시 불허 제거\n· 이스마엘인 경우, 해당 스킬 종료시 매화첨-춘 제거\n· 자신에게 매화첨, 매화첨-춘이 있는 경우, 이 효과가 먼저 발동됨.\n· 이 효과로 발동된 E.G.O는 E.G.O 자원을 소모하지 않음.\n\n- 오혈읍루 E.G.O에 아래 효과 적용\n· 피해량 +30%\n· 공격 시작 전 해당 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10%
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhanceHead].desc
   limit: do 1350 znaków
   EN: - Max Stack: 1\n- When this unit takes damage that brings its HP below 1, this unit's HP does not drop below 1 for the turn and recovers from Stagger due to damage (once per Encounter)\n  · For the rest of the turn, this unit cannot be Staggered or defeated due to damage; then, use the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O at the very end of that turn\n  · At its Skill End, heal 60% HP, then gain Gathering Rain [積雨]\n  · For Hong Lu, activate as "Tears of the Tarnished Blood - The End"; then, at its Skill End, remove Flower-burying Wedge\n  · For Sinclair, at its Skill End, remove Denial\n  · For Ishmael, at its Skill End, remove Flower-burying Wedge - Spring\n  · If this unit has Flower-burying Wedge - Spring or Flower-burying Wedge, this effect takes precedence.\n  · E.G.O activated due to this effect does not consume E.G.O resources.\n\n- Apply the following on the Tears of the Tarnished Blood E.G.O\n  · Deal +30% damage\n  · Before Attack: Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)
   PL: - Maks.: 1\n- Gdy otrzyma obrażenia, które zredukowałyby HP poniżej 1, do końca tej tury HP nie spada poniżej 1, a jednostka wychodzi z Przełamania spowodowanego obrażeniami (raz na walkę)\n· Następnie do końca tej tury nie ulega Przełamaniu ani nie ginie od obrażeń, a na samym końcu tej tury używa Umiejętności Przebudzenia E.G.O „Łzy Skażonej Krwi”\n· Po zakończeniu tej Umiejętności odzyskuje 60% Maks. HP, po czym zyskuje Zbierający się deszcz [積雨]\n· Dla Hong Lu aktywuje się jako „Łzy Skażonej Krwi - Koniec”, a po zakończeniu tej Umiejętności usuwa Klin Grzebiący Kwiaty\n· Dla Sinclaira po zakończeniu tej Umiejętności usuwa Zakaz\n· Dla Ishmael po zakończeniu tej Umiejętności usuwa Klin Grzebiący Kwiaty - Wiosna\n· Jeżeli jednostka ma Klin Grzebiący Kwiaty lub Klin Grzebiący Kwiaty - Wiosna, ten efekt aktywuje się pierwszy.\n· E.G.O aktywowane tym efektem nie zużywa zasobów E.G.O.\n\n- Do E.G.O „Łzy Skażonej Krwi” stosuje się poniższe efekty\n· Zadawane obrażenia +30%\n· Przed rozpoczęciem ataku: zadawane obrażenia +10% za każdy cel ataku mniej niż Waga Ataku tej Umiejętności


36. [AI · name] 혈혈단신-군[孑孑單身-君]
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhanceHead].name
   limit: do 50 znaków
   EN: Lonesome Stand - Lord [孑孑單身-君]
   PL: Samotny bój - Władca [孑孑單身-君]


37. [AI · desc] - 최댓값 : 2\n- 수치당 받는 피해 -5%\n\n- 자신이 <동부> 인격이면서 <보필하는 자> 인격이면,\n· 기본 공격 스킬의 최종 위력 +1\n· 수치가 2면, 기본 공격 스킬의 가하는 피해량 +20%\n\n- 자신이 <동부> 인격이면서 <통치하는 자> 인격이면,\n· 기본 공격 스킬 사용시 자신의 호흡 횟수 1 증가\n· 기본 공격 스킬의 최종 위력 +(수치)\n· 3스킬 사용시 메인 타겟의 부정적인 효과 2개당, 최종 위력 +(수치) (최대 4)
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhance].desc
   limit: do 630 znaków
   EN: - Max Stack: 2\n- Take -5% damage for every Stack\n\n- If this Identity has both <East> and <Those Who Attend> Trait Keywords,\n  · Base Attack Skills gain Final Power +1\n  · At 2 Stacks, Base Attack Skills deal +20% damage\n\n- If this Identity has both <East> and <Those Who Govern> Trait Keywords,\n  · On Base Attack Skill Use, gain +1 Poise Count\n  · Base Attack Skills gain Final Power +(Stack)\n  · On Skill 3 Use, Final Power +(Stack) for every 2 types of negative effects on the main target (max 4)
   PL: - Maks.: 2\n- Otrzymywane obrażenia -5% za każdy punkt wartości\n\n- Jeżeli ta Tożsamość ma cechy <Wschód> i <Ci, Którzy Służą>:\n· Moc Końcowa Podstawowych Umiejętności ataku +1\n· Przy wartości 2 Podstawowe Umiejętności ataku zadają +20% obrażeń\n\n- Jeżeli ta Tożsamość ma cechy <Wschód> i <Ci, Którzy Władają>:\n· Przy użyciu Podstawowej Umiejętności ataku Licznik Oddechu tej jednostki rośnie o 1\n· Moc Końcowa Podstawowych Umiejętności ataku +(wartość)\n· Przy użyciu Umiejętności 3: Moc Końcowa +(wartość) za każde 2 negatywne efekty na głównym celu (maks. 4)


38. [AI · name] 용취[龍取]
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhance].name
   limit: do 40 znaków
   EN: Dragon's Claim [龍取]
   PL: Smocze Zawłaszczenie [龍取]


39. [AI · desc] - 최댓값 : 1\n- 자신의 조작 패널에서 가장 왼쪽 기본 공격 스킬의 코인이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 3, 방어 레벨 감소 3 얻음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함. 해당 스킬 종료 시 매화첨-춘 제거\n\n- 턴 종료 시 체력이 1 미만으로 감소하는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루' E.G.O의 각성 스킬 사용
   źródło: BattleKeywords.json :: dataList[id=YesdragonHarpoon].desc
   limit: do 980 znaków
   EN: - Max Stack: 1\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: gain 3 Offense Level Up and 3 Defense Level Down\n- Expires upon death or Retreat\n\n- When this unit takes damage that brings its HP below 1, this unit's HP does not drop below 1 for the turn, and it recovers from Stagger due to damage\n- For the rest of the turn, this unit cannot be Staggered or defeated due to damage, and uses the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O at the very end of that turn. Remove Flower-burying Wedge - Spring when the Skill ends\n\n- When this unit takes damage that brings its HP below 1 at Turn End, use the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O based on this unit's Speed next turn
   PL: - Maks.: 1\n- Monety skrajnie lewej Podstawowej Umiejętności ataku na panelu tej jednostki stają się Monetami Niezniszczalnymi\n- Na początku tury zyskuje 3 Wzrosty Poziomu Ataku i 3 Spadki Poziomu Obrony\n- Znika po śmierci lub Odwrocie\n\n- Gdy w tej turze otrzyma obrażenia, które zredukowałyby HP poniżej 1, do końca tej tury HP nie spada poniżej 1, a jednostka wychodzi z Przełamania spowodowanego obrażeniami\nNastępnie do końca tej tury nie ulega Przełamaniu ani nie ginie od obrażeń, a na samym końcu tej tury używa Umiejętności Przebudzenia E.G.O „Łzy Skażonej Krwi”. Po zakończeniu tej Umiejętności usuwa Klin Grzebiący Kwiaty - Wiosna\n\n- Jeżeli na koniec tury otrzymała obrażenia, które zredukowałyby HP poniżej 1, w następnej turze używa Umiejętności Przebudzenia E.G.O „Łzy Skażonej Krwi” zgodnie z Szybkością


40. [AI · name] 매화첨-춘[埋花櫼-春]
   źródło: BattleKeywords.json :: dataList[id=YesdragonHarpoon].name
   limit: do 60 znaków
   EN: Flower-burying Wedge - Spring [埋花櫼-春]
   PL: Klin Grzebiący Kwiaty - Wiosna [埋花櫼-春]


41. [AI · desc] - 최댓값: 1\n- 침잠 피해와 진동 폭발로 받는 체력 피해, 흐트러짐 피해 +10%
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneGift].desc
   limit: do 130 znaków
   EN: - Max Stack: 1\n- Take +10% HP damage from Sinking; +10% to Stagger Threshold raised by Tremor Burst
   PL: - Maks.: 1\n- Otrzymuje +10% obrażeń HP od Zatonięcia oraz +10% obrażeń Przełamania od Wybuchu Drżenia


42. [AI · name] 분홍빛 꽃의 잔향
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneGift].name
   limit: do 50 znaków
   EN: Faint Aroma of the Pink Bouquet
   PL: Woń Różowego Kwiatu


43. [AI · desc] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)\n- 웨이브 변경 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].desc
   limit: do 610 znaków
   EN: - Max Stack: 30\n- Turn End: Take SP damage equal to Stack\n- If this unit took Sinking damage, gain 1 Stack\n- On Tremor Burst, apply 1 ~ 2 Faint Aroma on 3 other random allies\n- At max Stack:\n · Gain 2 Tremor and trigger Tremor Burst on self\n · Take Gloom damage equal to Sinking on self\n · Faint Aroma expires\n · Cannot gain for the rest of the turn\n- On death, apply half of this unit's Faint Aroma Stack randomly between this unit's allies (rounded down)\n- Expires at Wave change
   PL: - Maks. ładunków: 30\n- Na koniec tury otrzymuje obrażenia Poczytalności równe liczbie ładunków\n- Przy otrzymaniu obrażeń od Zatonięcia zyskuje 1 ładunek\n- Przy Wybuchu Drżenia nakłada 1–2 „Subtelnego Aromatu” na 3 innych losowych sojuszników\n- Przy Maks. ładunków zyskuje 2 Drżenia i wywołuje Wybuch Drżenia, otrzymuje obrażenia Przygnębienia równe własnemu Zatonięciu, a Subtelny Aromat znika; do końca tury nie można go zyskać\n- Przy śmierci rozdziela losowo między sojuszników połowę własnych ładunków „Subtelnego Aromatu” (zaokrąglone w dół)\n- Znika przy zmianie fali


44. [AI · flavor] 향기는 그리움을. 그리움은 사무침을.
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].flavor
   limit: do 120 znaków
   EN: Fragrance begets longing. Longing, in turn, becomes yearning.
   PL: Zapach rodzi tęsknotę. A tęsknota — serdeczny ból.


45. [AI · name] 잔향
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].name
   limit: do 40 znaków
   EN: Faint Aroma
   PL: Subtelny Aromat


46. [AI · desc] - 사기 저하\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 3회)\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠르면, 합 위력 +1
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].desc
   limit: do 210 znaków
   EN: - Low Morale\n- When hit, inflict 1 Tangling on the attacker (3 times per Skill)\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +1
   PL: - Niskie Morale\n- Przy trafieniu nakłada na atakującego 1 Splątania (3 razy na Umiejętność)\n- Przy użyciu Umiejętności, jeżeli głównym celem jest jednostka przydzielona najwcześniej, Moc Starcia +1


47. [AI · name] 자식 잃은 것
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].name ; dataList[id=BlackYarnEX_Panic].name
   limit: do 40 znaków
   EN: Bereaved of Child
   PL: Pogrążone w Żałobie po Dziecku


48. [AI · desc] - 패닉\n- 모든 공격의 대상을 편성 순서가 가장 빠른 인격으로 지정\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠른 인격이면, 합 위력 +3\n- 전투 시작 시 스킬의 모든 코인이 [파괴 불가 코인]으로 변경됨\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 6회)
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_Panic].desc
   limit: do 380 znaków
   EN: - Panic\n- All Attacks target the Identity with the earliest Deployment Order\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +3\n- Combat Start: Convert all Skill Coins into [Unbreakable Coin]s\n- When hit, inflict 1 Tangling on the attacker (6 times per Skill)
   PL: - Panika\n- Wszystkie Ataki celują w Tożsamość przydzieloną najwcześniej\n- Przy użyciu Umiejętności, jeżeli głównym celem jest Tożsamość przydzielona najwcześniej, Moc Starcia +3\n- Na początku walki wszystkie Monety Umiejętności stają się [Niezniszczalnymi Monetami]\n- Przy trafieniu nakłada na atakującego 1 Splątania (6 razy na Umiejętność)


49. [AI · desc] - 자신의 흐트러짐 선 모두 제거\n- 합 위력 +2\n- 침잠으로 받는 정신 피해 -50% (소수점 버림)\n- 턴 종료시 정신력 10 회복, 다음 턴에 신속 5 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>합 승리시 본인과 조력자를 포함한 모든 아군의 정신력 5 회복</color></mark></b></u>\n- 웨이브 변경 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].desc
   limit: do 320 znaków
   EN: - Remove all Stagger Thresholds\n- Clash Power +2\n- Take -50% SP damage from Sinking (rounded down)\n- Turn End: Heal 10 SP and gain 5 Haste next turn\n- <color=#ff6000><mark color=#ff000040><b><u>Clash Win: Heal 5 SP for all allies including this unit and Assist Units</color></mark></b></u>\n- Expires at Wave change
   PL: - Usuwa wszystkie Progi Przełamania\n- Moc Starcia +2\n- Obrażenia Poczytalności od Zatonięcia -50% (zaokr. w dół)\n- Na koniec tury odzyskuje 10 Poczytalności i zyskuje 5 Pośpiechu w następnej turze\n- <color=#ff6000><mark color=#ff000040><b><u>Po wygranym Starciu wszyscy sojusznicy (wraz z nią i Wsparciem) odzyskują 5 Poczytalności</color></mark></b></u>\n- Znika przy zmianie fali


50. [AI · flavor] 죄를 고하는 그 모습, 꽃향기 아래에서 피어나라
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].flavor
   limit: do 120 znaków
   EN: Let the confession of its sins bloom beneath the fragrance of flowers.
   PL: Niech wyznanie grzechów rozkwita pod kwiatową wonią.


51. [AI · name] 속죄의 월계관
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].name
   limit: do 40 znaków
   EN: Laurel Wreath of Atonement
   PL: Wieniec Laurowy Zadośćuczynienia


52. [AI · desc] - 최댓값: 15\n- (현재 턴 수 + 현재 층 수)만큼 아래 효과 중 랜덤 적용\n· 가하는 분노 피해량 +10%\n· 가하는 색욕 피해량 +10%\n· 가하는 나태 피해량 +10%\n· 가하는 탐식 피해량 +10%\n· 가하는 우울 피해량 +10%\n· 가하는 오만 피해량 +10%\n· 가하는 질투 피해량 +10%
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RailWayTwoGift].desc
   limit: do 400 znaków
   EN: - Max Stack: 15\n- Current Stack: Current Turn Count + Floor Count\n- Randomly gain one of the following effects for every Stack\n  · Deal +10% Wrath damage\n  · Deal +10% Lust damage\n  · Deal +10% Sloth damage\n  · Deal +10% Gluttony damage\n  · Deal +10% Gloom damage\n  · Deal +10% Pride damage\n  · Deal +10% Envy damage
   PL: - Maks.: 15\n- Stosuje losowo jeden z poniższych efektów tyle razy, ile wynosi (obecna tura + obecne piętro)\n· Zadawane obrażenia Gniewu +10%\n· Zadawane obrażenia Żądzy +10%\n· Zadawane obrażenia Lenistwa +10%\n· Zadawane obrażenia Obżarstwa +10%\n· Zadawane obrażenia Przygnębienia +10%\n· Zadawane obrażenia Pychy +10%\n· Zadawane obrażenia Zazdrości +10%


53. [AI · name] 순환
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RailWayTwoGift].name
   limit: do 40 znaków
   EN: Cycle
   PL: Cykl


54. [AI · desc] - 최댓값: 3\n- 수치 1당 코인 위력 +1, 적에게 가하는 기본 스킬 피해량 +15%\n- 와일드헌트 히스클리프가 퇴각 및 사망했으면, 소멸
   źródło: BattleKeywords_Mirror8.json :: dataList[id=SoundOfStorm].desc
   limit: do 220 znaków
   EN: - Max Stack: 3\n- For every Stack:\n  · Coin Power +1\n  · Base Skills deal +15% damage against enemies\n- If Wild Hunt Heathcliff has been defeated or Retreated, expires
   PL: - Maks.: 3\n- Za każdy punkt wartości Moc Monet +1, a Podstawowe Umiejętności zadają wrogom +15% obrażeń\n- Znika, gdy Heathcliff Wild Hunt wycofa się lub zginie


55. [AI · desc] - 최댓값: 1\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 6, 방어 레벨 감소 6 얻음\n- 사망, 퇴각 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonGift].desc
   limit: do 270 znaków
   EN: - Max Stack: 1\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: Gain 6 Offense Level Up and 6 Defense Level Down\n- Expires upon defeat or Retreat
   PL: - Maks.: 1\n- Monety skrajnie lewej Podstawowej Umiejętności ataku na panelu tej jednostki stają się Monetami Niezniszczalnymi\n- Na początku tury zyskuje 6 Wzrostów Poziomu Ataku i 6 Spadków Poziomu Obrony\n- Znika po śmierci lub Odwrocie


56. [AI · name] 매화첨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonGift].name
   limit: do 40 znaków
   EN: Flower-burying Wedge
   PL: Klin Grzebiący Kwiaty


57. [AI · desc] - 최댓값: 1\n- 최종 위력 +1\n- 이 효과 보유 시, 보호 1 얻음
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonHostility].desc
   limit: do 120 znaków
   EN: - Max Stack: 1\n- Final Power +1\n- Gain 1 Protection when this unit has this effect
   PL: - Maks.: 1\n- Moc Końcowa +1\n- Dopóki posiada ten efekt, zyskuje 1 Ochrony


58. [AI · name] 역린
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonHostility].name
   limit: do 40 znaków
   EN: Inverted Scale
   PL: Odwrócona Łuska
