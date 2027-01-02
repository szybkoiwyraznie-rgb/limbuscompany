# Dary E.G.O (E.G.O Gifts) — Lochy Fabularne i Lochy Lustra — Limbus Company

Nazwy, pełne opisy i skrócone opisy wszystkich Darów E.G.O oraz kategorii i warunków ich odblokowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Dar E.G.O: EGOgift_MirrorDungeon_7
- plik gry: `EGOgift_MirrorDungeon_7.json`

1. [Dar E.G.O [9256] — opis] [편성 1번 인격 전용 효과]\n- 합 진행 시 매 합마다 자신이 [LookingFutureMirror] 1 얻음. 대상에게 [Vibration]과 [Combustion] 2 부여 (스킬당 최대 10회)\n- 합 승리 시 메인 타겟에게 [VibrationIgnition]로 [Switch_Vibration]하고, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 스킬 적중 시 대상이 흐트러짐 상태라면, 가하는 피해량 +30%\n- 크리티컬 적중 시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 2회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [LookingFutureMirror], [Vibration], [Combustion], [VibrationIgnition], [Switch_Vibration], [VibrationExplosion]
   znaczenie tagów: [LookingFutureMirror] = 순간의 예지 / Glimpse of Precognition; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [Effects apply only to #1 Deployed Identity]\n- In a Clash, gain 1 [LookingFutureMirror] with every Clash. Inflict 2 [Vibration] and [Combustion] on target (10 times per Skill)\n- On Clash Win, trigger [Switch_Vibration] into [VibrationIgnition] and trigger [VibrationExplosion] on the main target. Target loses 1 [Vibration] Count\n- On Hit with a Skill, if target is Staggered, deal +30% damage\n- On Crit, trigger [VibrationExplosion]. Target loses 1 [Vibration] Count (2 times per Skill)
   PL: [Efekt tylko dla Tożsamości z 1. miejsca]\n- W starciu przy każdym jego rozstrzygnięciu zyskuje: [LookingFutureMirror] 1. Nakłada na cel: [Vibration] i [Combustion] 2 (maks. 10 razy na umiejętność)\n- Po wygranym starciu [Switch_Vibration] głównego celu na [VibrationIgnition] i [VibrationExplosion]. Licznik [Vibration] celu -1\n- Jeśli przy trafieniu umiejętnością cel jest przełamany, zadawane obrażenia +30%\n- Przy trafieniu krytycznym [VibrationExplosion]. Licznik [Vibration] celu -1 (2 razy na umiejętność)
2. [Dar E.G.O [9257] — opis] 합 진행 시, 대상의 [Sinking]과 자신의 [Breath]의 합 30당, 합 위력 +1 (최대 5)\n\n[SuperCoin]의 피해량 +25%\n[SuperCoin]으로 피해를 받을 때, 피해량 -25%,\n\n[검지 소속 인격 전용 효과]\n- 전장에 처음으로 등장할 때, [BlessingOfIndexPrescriptAlly] 6 얻음\n· [UnlockBuff_Base]을 획득 가능한 인격일 경우, 추가로 [UnlockBuffAlly_2] 얻음\n- [IndexPrescriptTargetToEnemy]을 보유한 적에게 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [Breath], [SuperCoin], [BlessingOfIndexPrescriptAlly], [UnlockBuff_Base], [UnlockBuffAlly_2], [IndexPrescriptTargetToEnemy]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_Base] = 해금 / Unlock; [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target
   EN: In a Clash, gain Clash Power +1 for every 30 ([Sinking] on target + [Breath] on self) (max 5)\n\nDeal +25% damage with [SuperCoin]s\nTake -25% damage from [SuperCoin]s\n\n[The Index-faction Exclusive Effect]\n- Upon entering the Encounter for the first time, gain 6 [BlessingOfIndexPrescriptAlly]\n· If the unit is an Identity that can gain [UnlockBuff_Base], gain [UnlockBuffAlly_2] as well\n- Deal +50% damage against [IndexPrescriptTargetToEnemy]
   PL: W starciu: siła starcia +1 za każde 30 pkt sumy [Sinking] celu i [Breath] na sobie (maks. 5)\n\n[SuperCoin]: obrażenia +25%\nObrażenia otrzymywane od efektu [SuperCoin] -25%,\n\n[Efekt tylko dla Tożsamości Wskaziciela]\n- Po pierwszym wejściu na pole bitwy zyskuje: [BlessingOfIndexPrescriptAlly] 6\n· Jeśli Tożsamość może zyskać [UnlockBuff_Base], dodatkowo zyskuje: [UnlockBuffAlly_2]\n- Obrażenia zadawane wrogom z efektem [IndexPrescriptTargetToEnemy] +50%
3. [Dar E.G.O [9257] — opis skrócony] 대상의 [Sinking]과 자신의 [Breath]의 합에 비례하여 합 위력이 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=9257].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking], [Breath]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise
   EN: Gain Clash Power based on the sum of Sinking on target and Poise on self
   PL: Siła starcia rośnie proporcjonalnie do sumy [Sinking] celu i [Breath] na sobie
4. [Dar E.G.O [9257] — opis skrócony] [IndexPrescriptTargetToEnemy]을 보유한 적에게 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=92572].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IndexPrescriptTargetToEnemy]
   znaczenie tagów: [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target
   EN: Deal +50% damage against The Prescript's Target
   PL: Obrażenia zadawane wrogom z efektem [IndexPrescriptTargetToEnemy] +50%
5. [Dar E.G.O [9258] — opis] 스테이지 시작시 전장에 있는 중지 소속 아군 1명당 모든 아군이 보호막 50씩 얻음 (대기 인원 미포함, 이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n 중지 소속 아군이 질투 속성이나 타격 속성 기본 스킬 공격 종료 시 입힌 스킬 피해량의 10%만큼 체력 회복\n- 반격 스킬로 발동했을 경우, 대신 입힌 스킬 피해량의 20%만큼 체력 회복\n- 초과된 체력 회복량은 보호막으로 획득함 (이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n전투 시작시, 장착한 수비 스킬 수만큼 해당 턴 동안 중지 소속 아군의 공격 레벨이 증가 (최대 12)\n- 장착한 수비 스킬 수가 6 이상이면, 질투 속성 기본 스킬 피해량 +30%, 초과한 수비 스킬 수만큼 추가로 +10% (최대 추가 증가량 60%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9258].desc
   limit: do 1000 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Encounter Start: All allies gain 50 Shield for every The Middle-faction allied unit on the field (excluding Backup units; Shield gained via this effect does not expire at Turn End)\n\nAttack End with The Middle-faction allied units' Envy or Blunt Base Skills: Heal 10% of Skill damage dealt\n- If this effect is triggered by a Counter Skill, heal 20% of Skill damage dealt instead\n- Excess HP healed is converted into Shield (Shield gained via this effect does not expire at Turn End)\n\nCombat Start: The Middle-faction allied units gain Offense Level for the turn based on the number of Defense Skills equipped (max 12 Offense Level)\n- If 6+ Defense Skills are equipped, deal +30% damage with Envy Base Skills\n- Deal an additional +10% damage for every Defense Skill equipped beyond 6 (max 60%)
   PL: Na początku etapu za każdego sojusznika Środkowego Palca na polu walki wszyscy sojusznicy zyskują 50 pkt Tarczy (bez rezerwowych; ta Tarcza nie znika na koniec tury)\n\n Po ataku bazową umiejętnością typu Zazdrość lub Uderzenie sojusznik ze Środkowego Palca odzyskuje HP równe 10% obrażeń zadanych umiejętnością\n- Jeśli była to Kontra, odzyskuje zamiast tego 20%\n- Nadmiar leczenia staje się Tarczą (ta Tarcza nie znika na koniec tury)\n\nNa początku walki poziom ataku sojuszników ze Środkowego Palca rośnie w tej turze o liczbę wystawionych umiejętności obronnych (maks. 12)\n- Przy co najmniej 6 umiejętnościach obronnych obrażenia bazowych umiejętności typu Zazdrość +30%, i jeszcze +10% za każdą ponad 6 (dodatkowo maks. 60%)
6. [Dar E.G.O [9259] — opis] 약지 소속 인격이 기본 공격 스킬 사용 시, 대상에게 부여된 부정적인 효과의 개수에 따라 해당 스킬에 아래 효과 적용\n- 2 ~ : 합 위력 +2\n- 4 ~ : 피해량 +15%\n- 6 ~ : 코인 효과로 부여하는 부정적인 효과의 위력, 횟수 부여값 +1\n- 7 ~ : 기본 위력 +2\n- 8 ~ : 피해량 +35%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9259].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When The Ring-faction Identities use Base Attack Skills, apply the following effects based on the number of negative effect types on the target:\n- 2+: Clash Power +2\n- 4+: Deal +15% damage\n- 6+: Inflict +1 more Potency and Count of negative effects via Coin effects\n- 7+: Base Power +2\n- 8+: Deal +35% damage
   PL: Gdy Tożsamość Serdecznego Palca używa bazowej umiejętności ataku, umiejętność zyskuje efekty zależnie od liczby negatywnych efektów na celu:\n- od 2: siła starcia +2\n- od 4: obrażenia +15%\n- od 6: moc i licznik negatywnych efektów nakładanych monetami +1\n- od 7: moc bazowa +2\n- od 8: obrażenia +35%

## Dar E.G.O: EGOgift_MirrorDungeon_8
- plik gry: `EGOgift_MirrorDungeon_8.json`

7. [Dar E.G.O [9314] — nazwa] 통제를 따르세요
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].name
   limit: do 40 znaków
   EN: Obey My Oversight, Please
   PL: Proszę poddać się nadzorowi
8. [Dar E.G.O [9314] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/코인 수) (더하기 코인 적용), 최종 위력 +(8/코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n타격 스킬 적중시, [DefenseDown] 1 부여\n타격 스킬이 적 보호막에 가하는 피해량 +50%\n\n전투 종료시 무작위 적 1명에게 무두질된 죄수를 발사하여 30~120의 타격 피해\n- 이 효과는 현재 턴수만큼 반복됨 (최대 6회)\n\n전투 종료시 아군에게 가장 많은 피해를 입힌 적 1명에게 [RestrictDeniedExtreme] 1 부여\n전투 종료시 모든 적의 [RestrictDeniedExtreme]의 합이 3 이상이면, 통제자가 등장하여 모든 적에게 360 ~ 1080의 타격 피해, 다음 턴에 [Vulnerable] 2 부여, 모든 대상의 [RestrictDeniedExtreme] 소멸 (전투당 2회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [DefenseDown], [RestrictDeniedExtreme], [Vulnerable]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [RestrictDeniedExtreme] = 규칙 위반 : 원피 손상 / Rule Violated: Raw Hide Damaged; [Vulnerable] = 취약 / Fragile
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nOn Hit using Blunt Skills, inflict 1 [DefenseDown]\nBlunt Skills deal +50% damage against enemy Shield\n\nCombat End: Launch <noparse>Tanned Prisoner</noparse> at 1 random enemy and deal 30~120 Blunt damage\n- Repeat the above effect (current Turn Count) times (max 6)\n\nCombat End: Inflict 1 [RestrictDeniedExtreme] on the enemy that dealt the most damage to allies\nCombat End: At 3+ (sum of [RestrictDeniedExtreme] on all enemies), the Overseer enters the Encounter. Then, on all enemies, it deals 360~1080 Blunt damage, inflicts 2 [Vulnerable] next turn, and removes [RestrictDeniedExtreme] on all targets (2 times per Encounter)
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nPo trafieniu umiejętnością Uderzenia nakłada: [DefenseDown] 1\nObrażenia umiejętności Uderzenia zadawane Tarczy wroga +50%\n\nNa koniec walki wystrzeliwuje Wygarbowanego Więźnia w 1 losowego wroga: 30~120 obrażeń od Uderzenia\n- Efekt powtarza się tyle razy, ile wynosi numer tury (maks. 6)\n\nNa koniec walki nakłada na 1 wroga, który zadał sojusznikom najwięcej obrażeń: [RestrictDeniedExtreme] 1\nNa koniec walki, jeśli suma [RestrictDeniedExtreme] wszystkich wrogów wynosi co najmniej 3, pojawia się Nadzorca: zadaje wszystkim wrogom 360 ~ 1080 obrażeń od Uderzenia, nakłada na następną turę [Vulnerable] 2 i usuwa [RestrictDeniedExtreme] ze wszystkich celów (2 razy na walkę)
9. [Dar E.G.O [9314] — opis skrócony] [DefenseDown] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].simpleDesc[abilityID=9314].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict [DefenseDown]
   PL: Nakłada: [DefenseDown]
10. [Dar E.G.O [9314] — opis skrócony] 보호막에 가하는 피해량이 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].simpleDesc[abilityID=93141].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage against Shield
   PL: Większe obrażenia zadawane Tarczy
11. [Dar E.G.O [9314] — opis skrócony] 무두질된 죄수 발사
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].simpleDesc[abilityID=93142].simpleDesc
   limit: do 120 znaków
   EN: Launch Tanned Prisoner
   PL: Wystrzelenie Wygarbowanego Więźnia
12. [Dar E.G.O [9314] — opis skrócony] [RestrictDeniedExtreme] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].simpleDesc[abilityID=93143].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RestrictDeniedExtreme]
   znaczenie tagów: [RestrictDeniedExtreme] = 규칙 위반 : 원피 손상 / Rule Violated: Raw Hide Damaged
   EN: Inflict [RestrictDeniedExtreme]
   PL: Nakłada: [RestrictDeniedExtreme]
13. [Dar E.G.O [9314] — opis skrócony] 통제자 등장
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9314].simpleDesc[abilityID=93144].simpleDesc
   limit: do 120 znaków
   EN: Enter the Overseer
   PL: Pojawienie się Nadzorcy
14. [Dar E.G.O [9315] — nazwa] 붉은 신의 사복검
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].name
   limit: do 50 znaków
   EN: Whip Sword of the Crimson God
   PL: Miecz-bicz Szkarłatnego Boga
15. [Dar E.G.O [9315] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/코인 수) (더하기 코인 적용), 최종 위력 +(8/코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n<르루주> 소속 아군이 다음 효과를 얻음\n- 잃은 체력 1%당 받는 피해량 -1% (최대 -80%), 기본 공격 스킬로 가하는 피해량 +1%\n- [BuffetSinclair]가 있으면 기본 스킬의 최종 위력 +1\n- 색욕 완전 공명을 발동하면 체력 10% 감소, 최종 위력 +2\n\n편성 순서가 가장 빠른 인격이 다음 효과를 얻음\n- [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 관통 기본 공격 스킬 적중 시 [BuffetSwordMirror] 1 부여\n· [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬이면, 대신 2 부여\n- 이 스킬의 마지막 코인 적중 시 메인 타겟의 [BuffetSwordMirror]가 최댓값이면, 최종 피해량의 (10 + [Laceration] 위력 / 2)%만큼 색욕 피해 후 [BuffetSwordMirror] 소멸 (소수점 올림)\n\n[오트쿠튀르::르루주 붉은 신 싱클레어 전용 효과]\n- 스테이지 첫 등장 시 [BuffetSinclair] 3 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].desc
   limit: do 1480 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [BuffetSinclair], [Charge], [BuffetSwordMirror], [Laceration]
   znaczenie tagów: [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [Charge] = 충전 / Charge; [BuffetSwordMirror] = 르 코르 모르슬레(le corps morcelé) / Le Corps Morcelé; [Laceration] = 출혈 / Bleed
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\n<Le Rouge> allies gain the following effects:\n- For every 1% missing HP, take -1% damage (max -80%) and Base Attack Skills deal +1% damage\n- Units that have [BuffetSinclair] gain Base Skill Final Power +1\n- On Lust A-Reson., lose 10% HP and gain Final Power +2\n\nThe Identity with the earliest Deployment Order gains the following effects:\n- On Hit using a Pierce Base Attack Skill that gains or consumes [Charge] Count or Unique Charge, inflict 1 [BuffetSwordMirror]\n  · Skills that inflict [Laceration] Potency, Count, or Unique Bleed inflict 2 [BuffetSwordMirror] instead\n- On the Skill's final Coin Hit, if the main target has max [BuffetSwordMirror], deal Lust damage equal to (10 + [Laceration] Potency / 2)% of the final damage (rounded up). Then, [BuffetSwordMirror] expires\n\n[Haute Couture::The Crimson God of Le Rouge exclusive effect]\n- Upon entering the Encounter for the first time, gain 3 [BuffetSinclair]
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nSojusznicy <Le Rouge> zyskują następujące efekty\n- Za każdy 1% utraconego HP otrzymywane obrażenia -1% (maks. -80%), obrażenia bazowych umiejętności ataku +1%\n- Mając [BuffetSinclair]: moc końcowa bazowych umiejętności +1\n- Po aktywacji pełnego rezonansu Żądzy: HP -10%, moc końcowa +2\n\nTożsamość o najwcześniejszej pozycji w składzie zyskuje następujące efekty\n- Po trafieniu bazową umiejętnością ataku Przebicia, która zyskuje lub zużywa licznik [Charge] albo specjalny Ładunek, nakłada: [BuffetSwordMirror] 1\n· Jeśli umiejętność nakłada moc lub licznik [Laceration] albo specjalne Krwawienie, nakłada zamiast tego 2\n- Przy trafieniu ostatnią monetą tej umiejętności, jeśli [BuffetSwordMirror] głównego celu ma maks. wartość: obrażenia od Żądzy równe (10 + moc [Laceration] / 2)% końcowych obrażeń, po czym [BuffetSwordMirror] znika (z zaokrągleniem w górę)\n\n[Efekt tylko dla: Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)]\n- Przy pierwszym pojawieniu się na etapie zyskuje: [BuffetSinclair] 3
16. [Dar E.G.O [9315] — opis skrócony] 받는 피해량이 감소, 가하는 피해량이 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].simpleDesc[abilityID=9315].simpleDesc
   limit: do 120 znaków
   EN: Take less damage, deal more damage
   PL: Mniejsze otrzymywane i większe zadawane obrażenia
17. [Dar E.G.O [9315] — opis skrócony] 체력 감소, 최종 위력이 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].simpleDesc[abilityID=93151].simpleDesc
   limit: do 120 znaków
   EN: Lose HP, gain Final Power
   PL: Utrata HP, większa moc końcowa
18. [Dar E.G.O [9315] — opis skrócony] [BuffetSwordMirror] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].simpleDesc[abilityID=93152].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BuffetSwordMirror]
   znaczenie tagów: [BuffetSwordMirror] = 르 코르 모르슬레(le corps morcelé) / Le Corps Morcelé
   EN: Inflict [BuffetSwordMirror]
   PL: Nakłada: [BuffetSwordMirror]
19. [Dar E.G.O [9315] — opis skrócony] 메인 타겟에게 색욕 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].simpleDesc[abilityID=93153].simpleDesc
   limit: do 120 znaków
   EN: Deal Lust damage to the main target
   PL: Obrażenia od Żądzy dla głównego celu
20. [Dar E.G.O [9315] — opis skrócony] [BuffetSinclair] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9315].simpleDesc[abilityID=93154].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BuffetSinclair]
   znaczenie tagów: [BuffetSinclair] = 폭주 / Uncontrollable Rampage
   EN: Gain [BuffetSinclair]
   PL: Zyskuje: [BuffetSinclair]
21. [Dar E.G.O [9316] — nazwa] 해방된 목소리
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9316].name
   limit: do 40 znaków
   EN: Liberated Voice
   PL: Wyzwolony Głos
22. [Dar E.G.O [9316] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/코인 수) (더하기 코인 적용), 최종 위력 +(8/코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n스테이지 시작 시 모든 아군에게 [UnresolvedFeelingsMirror] 30 부여 (대기 인원 포함)\n\n무작위 전장의 아군 1명에게 [BirdFree] 1 부여\n\n모든 적에게 [WarinessMirror] 6 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9316].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [UnresolvedFeelingsMirror], [BirdFree], [WarinessMirror]
   znaczenie tagów: [UnresolvedFeelingsMirror] = 리뉴얼 패치워크 / Patchwork (Renewal); [BirdFree] = 자유로운 목소리 / Uncaged Voice; [WarinessMirror] = 경계심 / Guarded Caution
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nEncounter Start: Apply 30 [UnresolvedFeelingsMirror] on all allies (including Backup Units)\n\nApply 1 [BirdFree] on 1 random ally on the field\n\nInflict 6 [WarinessMirror] on all enemies
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nNa początku etapu nakłada na wszystkich sojuszników: [UnresolvedFeelingsMirror] 30 (wliczając rezerwowych)\n\nNakłada na 1 losowego sojusznika na polu walki: [BirdFree] 1\n\nNakłada na wszystkich wrogów: [WarinessMirror] 6
23. [Dar E.G.O [9316] — opis skrócony] [UnresolvedFeelingsMirror] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9316].simpleDesc[abilityID=9316].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnresolvedFeelingsMirror]
   znaczenie tagów: [UnresolvedFeelingsMirror] = 리뉴얼 패치워크 / Patchwork (Renewal)
   EN: Apply [UnresolvedFeelingsMirror]
   PL: Nakłada: [UnresolvedFeelingsMirror]
24. [Dar E.G.O [9316] — opis skrócony] [BirdFree] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9316].simpleDesc[abilityID=93161].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BirdFree]
   znaczenie tagów: [BirdFree] = 자유로운 목소리 / Uncaged Voice
   EN: Apply [BirdFree]
   PL: Nakłada: [BirdFree]
25. [Dar E.G.O [9316] — opis skrócony] [WarinessMirror] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9316].simpleDesc[abilityID=93162].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WarinessMirror]
   znaczenie tagów: [WarinessMirror] = 경계심 / Guarded Caution
   EN: Inflict [WarinessMirror]
   PL: Nakłada: [WarinessMirror]
26. [Dar E.G.O [9317] — nazwa] 시지프 바이블
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].name
   limit: do 40 znaków
   EN: Sisyphean Bible
   PL: Biblia Sisyphe
27. [Dar E.G.O [9317] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/코인 수) (더하기 코인 적용), 최종 위력 +(8/코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n적에게 [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 기본 스킬로 합 승리 시, 메인 타겟에게 [VibrationFocusing]으로 [Switch_Vibration]하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (대상별 턴당 최대 1회)\n- 대상에게 [VibrationFocusing] 이외의 특수 진동이 있으면, 이 효과가 발동하지 않음 (단, [FusionVibration]인 경우에는 이 효과가 발동)\n\n[Charge] 횟수 또는 특수 충전을 소모하거나 획득하는 기본 스킬로 합 승리 시, [VibrationExplosion] 1회 발동 (스킬별 1회, 턴당 최대 3회)\n\n<시지프> 소속 아군이 다음 효과 얻음\n- 완전 공명한 스킬이 가하는 피해량 +(완전 공명한 스킬 수 x 4)% (최대 28%)\n· <르누아르> 소속 아군이면, 대신 가하는 피해량 +(완전 공명한 스킬 수 x 7)% (최대 49%)\n\n<르누아르> 소속 아군이 다음 효과 얻음\n- 스킬 사용 시, 자신의 [ChargeNoirAlly] 위력 2당 최종 위력 +1, 피해량 +8% (최대 5, 40%)\n- 이번 전투에서 자신의 체력이 처음으로 33% 이하가 되는 피해를 받으면, 체력이 33% 이하로 내려가지 않고 즉시 자신의 최대 체력 25%만큼 보호막 얻음 (인격별 전투당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].desc
   limit: do 1790 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Vibration], [VibrationFocusing], [Switch_Vibration], [VibrationExplosion], [FusionVibration], [Charge], [ChargeNoirAlly]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [VibrationFocusing] = 진동 - 보존 / Tremor - Conservation; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement; [Charge] = 충전 / Charge; [ChargeNoirAlly] = 보존 / Preservation
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nOn Clash Win using a Base Skill that inflicts [Vibration] Potency, Count, or Unique Tremor, trigger [Switch_Vibration] into [VibrationFocusing] on the main target, then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (once per turn per target)\n- This effect does not activate if the target has Unique Tremors other than [VibrationFocusing] (except [FusionVibration])\n\nOn Clash Win using a Base Skill that consumes or gains [Charge] Count or Unique Charge, trigger [VibrationExplosion] once (once per Skill, 3 times per turn)\n\n<Sisyphe> allies gain the following effects:\n- A-Reson Skills deal +(# of Skills in the A-Reson. chain x 4)% damage (max 28%)\n  · <Le Noir> allies deal +(# of Skills in the A-Reson. chain x 7)% damage instead (max 49%)\n\n<Le Noir> allies gain the following effects:\n- On Skill Use, for every 2 [ChargeNoirAlly] Potency, gain Final Power +1 and deal +8% damage (max 5, 40% respectively)\n- When this unit takes damage that drops its HP to 33% or lower for the first time in this Encounter, HP does not drop below 33%; then, immediately gain Shield equal to 25% of this unit's max HP (once per Identity per Encounter)
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nPo wygraniu starcia bazową umiejętnością nakładającą wrogowi moc lub licznik [Vibration] albo specjalne Drżenie: [Switch_Vibration] głównego celu na [VibrationFocusing] i [VibrationExplosion]. Licznik [Vibration] celu -1 (maks. 1 raz na turę na cel)\n- Jeśli cel ma specjalne Drżenie inne niż [VibrationFocusing], efekt nie działa (ale działa przy [FusionVibration])\n\nPo wygraniu starcia bazową umiejętnością zużywającą lub zyskującą licznik [Charge] albo specjalny Ładunek: 1 raz [VibrationExplosion] (1 raz na umiejętność, maks. 3 razy na turę)\n\nSojusznicy <Sisyphe> zyskują następujące efekty\n- Obrażenia umiejętności w pełnym rezonansie +(liczba tych umiejętności x 4)% (maks. 28%)\n· U sojuszników <Le Noir> zamiast tego +(liczba tych umiejętności x 7)% (maks. 49%)\n\nSojusznicy <Le Noir> zyskują następujące efekty\n- Przy użyciu umiejętności: za każde 2 pkt mocy [ChargeNoirAlly] na sobie moc końcowa +1, obrażenia +8% (maks. 5 i 40%)\n- Gdy po raz pierwszy w tej walce obrażenia miałyby obniżyć HP do 33% lub mniej, HP nie spada poniżej 33% i natychmiast zyskuje Tarczę równą 25% maks. HP (1 raz na walkę na Tożsamość)
28. [Dar E.G.O [9317] — opis skrócony] [VibrationFocusing]으로 [Switch_Vibration]하고 [VibrationExplosion]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].simpleDesc[abilityID=9317].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [VibrationFocusing], [Switch_Vibration], [VibrationExplosion]
   znaczenie tagów: [VibrationFocusing] = 진동 - 보존 / Tremor - Conservation; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Trigger [Switch_Vibration] into [VibrationFocusing]; then, trigger [VibrationExplosion]
   PL: [Switch_Vibration] na [VibrationFocusing] i [VibrationExplosion]
29. [Dar E.G.O [9317] — opis skrócony] [VibrationExplosion]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].simpleDesc[abilityID=93171].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Trigger [VibrationExplosion]
   PL: [VibrationExplosion]
30. [Dar E.G.O [9317] — opis skrócony] 피해량이 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].simpleDesc[abilityID=93172].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage
   PL: Większe obrażenia
31. [Dar E.G.O [9317] — opis skrócony] 최종 위력이 증가, 피해량이 증가, 보호막 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9317].simpleDesc[abilityID=93173].simpleDesc
   limit: do 120 znaków
   EN: Gain Final Power, deal more damage, and gain Shield
   PL: Większa moc końcowa i obrażenia, zyskuje Tarczę
