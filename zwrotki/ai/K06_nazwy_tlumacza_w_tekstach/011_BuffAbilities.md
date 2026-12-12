# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BuffAbilities` · elementów: 11

1. [AI · desc] 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%
   źródło: BuffAbilities.json :: dataList[id=Heishou10212].desc
   EN: Heishou Pack - Mao Branch Adept Faust: Take -5% damage from Skills
   PL: Wataha Heishou - Przodownik Gałęzi Mao Faust: otrzymuje -5% obrażeń od Umiejętności

2. [AI · desc] 흑수 - 유 필두 히스클리프 : 기본 스킬로 적에게 가한 탐식 피해의 5%만큼 분노 피해
   źródło: BuffAbilities.json :: dataList[id=Heishou10714].desc
   EN: Heishou Pack - You Branch Adept Heathcliff: Deal 5% of Gluttony damage dealt by Base Skills as Wrath damage
   PL: Wataha Heishou - Przodownik Gałęzi You Heathcliff: zadaje obrażenia Gniewu równe 5% obrażeń Obżarstwa zadanych Umiejętnościami bazowymi

3. [AI · desc] - 최댓값 : 4\n- 사망한 아군 거미집 아비 인격 1명당 수치 1 증가\n- 사망한 아군 거미집 인격에 따라 고유 효과 얻음\n- 수치당 받는 피해 -7.5%
   źródło: BuffAbilities.json :: dataList[id=SojiRyoshuEntangle].desc
   EN: - Max Stack: 4\n- Gain 1 Stack for every defeated The House of Spiders Nursefather Identity\n- Gain a different unique effect based on which of The House of Spiders ally was defeated\n- Take -7.5% damage for every Stack
   PL: - Maks.: 4\n- Zyskuje 1 wartości za każdą pokonaną osobowość sojuszniczego Ojca Domu Pająków\n- Zyskuje unikalny efekt zależnie od tego, która sojusznicza osobowość Domu Pająków poległa\n- Otrzymuje -7,5% obrażeń za każdą wartość

4. [AI · desc] 거미집 검지 아비 이상 : 기본 공격 스킬 사용시 마지막 코인이 파괴 불가 코인으로 변경됨. 기본 공격 스킬의 파괴 불가 코인의 피해량 +10%
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10115].desc
   EN: The House of Spiders: The Index Nursefather Yi Sang\n- On Base Attack Skill Use, convert the final Coin into Unbreakable Coin. Unbreakable Coins of Base Attack Skills deal +10% damage
   PL: Dom Pająków: Piastun ze Wskaziciela Yi Sang\n- Przy użyciu Umiejętności ataku bazowej zamienia ostatnią monetę w Niezniszczalną Monetę. Niezniszczalne Monety Umiejętności ataku bazowej zadają +10% obrażeń

5. [AI · desc] 거미집 약지 제자 파우스트 : 매 턴 시작시 최대 체력의 10%만큼 보호막 얻음
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10215].desc
   EN: The House of Spiders: The Ring Apprentice Faust\n- Turn Start: Gain Shield equal to 10% HP
   PL: Dom Pająków: Uczeń z Serdecznego Palca Faust\n- Na początek tury zyskuje Tarczę równą 10% HP

6. [AI · desc] 거미집 약지 아비 홍루 : 신체가 울리는 선율 얻음
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10614].desc
   EN: The House of Spiders: The Ring Nursefather Hong Lu\n- Gain Somatic Frisson-inspiring Melody
   PL: Dom Pająków: Piastun z Serdecznego Palca Hong Lu\n- Zyskuje Melodię Drgającego Ciała

7. [AI · desc] 거미집 엄지 제자 히스클리프 : 기본 스킬로 합 승리시 진동 2를 부여하고 진동 폭발. 대상의 진동 횟수 1 감소 (턴당 2회)
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10716].desc
   EN: The House of Spiders: The Thumb Apprentice Heathcliff: On Clash Win using a Base Skill, inflict 2 Tremor and trigger Tremor Burst; then, reduce target's Tremor Count by 1 (2 times per turn)
   PL: Dom Pająków: Uczeń z Kciuka Heathcliff: wygrywając Starcie Umiejętnością bazową, nadaje 2 Wstrząsu i wywołuje Wybuch Wstrząsu; Licznik Wstrząsu celu maleje o 1 (2 razy na turę)

8. [AI · desc] 거미집 중지 제자 이스마엘 : 방어 레벨 +2, 기본 스킬로 부여하는 화상 위력 +1
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10814].desc
   EN: The House of Spiders: The Middle Apprentice Ishmael\n- Defense Level +2 and inflict 1 additional Burn Potency using Base Skills
   PL: Dom Pająków: Uczeń ze Środkowego Palca Ishmael\n- Poziom Obrony +2; Umiejętności bazowe nadają +1 Mocy Podpalenia

9. [AI · desc] 거미집 엄지 아비 로쟈 : 수비 스킬 코인 위력 +1, 보호막을 보유한 대상에게 가하는 기본 공격 스킬 피해량 +10%
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10916].desc
   EN: The House of Spiders: The Thumb Nursefather Rodion: Defense Skill Coin Power +1, Base Attack Skills deal +10% damage against targets that have Shield
   PL: Dom Pająków: Piastun z Kciuka Rodion: Moc Monet Umiejętności obrony +1; Umiejętności ataku bazowe zadają +10% obrażeń celom z Tarczą

10. [AI · desc] 거미집 소지 제자 싱클레어 : 매 턴 시작시 호흡 횟수 1, 크리티컬 피해량 증가 1 얻음
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse11015].desc
   EN: The House of Spiders: The Pinky Apprentice Sinclair\n- Turn Start: Gain +1 Poise Count and 1 Crit DMG Up
   PL: Dom Pająków: Uczeń z Małego Palca Sinclair\n- Na początek tury zyskuje 1 Licznika Oddechu i 1 Wzrostu Obrażeń Krytycznych

11. [AI · desc] 거미집 중지 아비 오티스 : 받는 피해 -20%. 피격 시 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse11115].desc
   EN: The House of Spiders: The Middle Nursefather Outis: Take -20% damage; when hit, gain 1 Offense Level Up (2 times per turn)
   PL: Dom Pająków: Piastun ze Środkowego Palca Outis: otrzymuje -20% obrażeń; przy trafieniu zyskuje 1 Wzrost Poziomu Ataku (2 razy na turę)
