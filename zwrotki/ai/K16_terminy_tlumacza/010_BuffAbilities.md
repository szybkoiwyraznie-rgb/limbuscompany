# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BuffAbilities` · elementów: 24

1. [AI · desc] 흐트러짐 상태가 되었을 때, 자신의 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n해당 효과로 최대 흐트러짐 단계를 초과할 수 없음
   źródło: BuffAbilities.json :: dataList[id=Crack].desc
   EN: When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\nCannot exceed maximum Stagger Level with this effect
   PL: W stanie Przełamania, przy sumie Mocy i Licznika Drżenia wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\nTen efekt nie może przekroczyć maksymalnego Poziomu Przełamania

2. [AI · desc] 진동 위력 4 당 방어 레벨 1 감소
   źródło: BuffAbilities.json :: dataList[id=DefAdderByStackCeilToInt].desc
   EN: Lose 1 Defense Level for every 4 Tremor Potency
   PL: Poziom Obrony maleje o 1 za każde 4 Mocy Drżenia

3. [AI · desc] 턴 시작 시 화상, 출혈, 진동, 파열, 침잠 중 무작위로 {0} 획득
   źródło: BuffAbilities.json :: dataList[id=GiveRandomNegativeSinbuffOnRoundStart].desc
   EN: Turn Start: Gain {0} Potency randomly among Burn, Bleed, Tremor, Rupture, and Sinking
   PL: Na początek tury zyskuje losowo {0} z: Oparzenia, Krwawienia, Drżenia, Rozerwania, Zatonięcia

4. [AI · desc] 흑수 - 오 필두 이상 : 기본 스킬의 마지막 코인 적중 시, 진동 폭발 1회 (턴 당 1회)
   źródło: BuffAbilities.json :: dataList[id=Heishou10114].desc
   EN: Heishou Pack - Wu Branch Adept Yi Sang: On Hit with a Base Skill's Final Coin, trigger Tremor Burst once (once per turn)
   PL: Wataha Heishou - Gałąź Wu, Adept Yi Sang: przy trafieniu ostatnią monetą Umiejętności bazowej wywołuje Wybuch Drżenia (raz na turę)

5. [AI · desc] 흑수 - 미 돈키호테 : 스킬로 파열 부여 시, 침잠 1 부여 (턴 당 3회)
   źródło: BuffAbilities.json :: dataList[id=Heishou10313].desc
   EN: Heishou Pack - Wei Branch Don Quixote: When inflicting Rupture with Skills, inflict 1 Sinking (3 times per turn)
   PL: Wataha Heishou - Gałąź Wei, Don Quixote: nakładając Rozerwanie Umiejętnością, nadaje 1 Zatonięcia (3 razy na turę)

6. [AI · desc] 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)
   źródło: BuffAbilities.json :: dataList[id=Heishou10912].desc
   EN: Heishou Pack - Si Branch Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)
   PL: Wataha Heishou - Gałąź Si, Rodion: przy trafieniu krytycznym nadaje 1 Rozerwania (3 razy na turę)

7. [AI · desc] 흑수 - 유 싱클레어 : 스킬로 파열 부여 시, 화상 1 부여 (턴 당 3회)
   źródło: BuffAbilities.json :: dataList[id=Heishou11014].desc
   EN: Heishou Pack - You Branch Sinclair: When inflicting Rupture with Skills, inflict 1 Burn (3 times per turn)
   PL: Wataha Heishou - Gałąź You, Sinclair: nakładając Rozerwanie Umiejętnością, nadaje 1 Oparzenia (3 razy na turę)

8. [AI · desc] 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)
   źródło: BuffAbilities.json :: dataList[id=Heishou11112].desc
   EN: Heishou Pack - Mao Branch Outis: Inflict +1 Rupture Count On Hit with an Unopposed Attack (once per turn)
   PL: Wataha Heishou - Gałąź Mao, Outis: przy trafieniu atakiem jednostronnym zwiększa Licznik Rozerwania o 1 (raz na turę)

9. [AI · desc] 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: BuffAbilities.json :: dataList[id=Heishou11212].desc
   EN: Heishou Pack - Si Branch Gregor: When dealing Rupture damage, gain +1 Poise Count (once per turn)
   PL: Wataha Heishou - Gałąź Si, Gregor: zadając obrażenia Rozerwania, zyskuje 1 Licznika Oddechu (raz na turę)

10. [AI · desc] 스킬, 코인의 화상, 출혈, 진동, 파열, 침잠 부여량 {0} 배로 증가
   źródło: BuffAbilities.json :: dataList[id=MD7LimitSinBuffGiveBooster].desc
   EN: Skills and Coins inflict x{0} more Burn, Bleed, Tremor, Rupture, and Sinking
   PL: Umiejętności i monety nakładają x{0} więcej Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia

11. [AI · desc] 적에게 스킬, 코인 효과로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 {0}
   źródło: BuffAbilities.json :: dataList[id=MRR501].desc
   EN: +{0} to Burn, Bleed, Tremor, Rupture, and Sinking Potency inflicted against enemies with Skills & Coin effects
   PL: Umiejętności i monety nakładają na wrogów +{0} Mocy Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia

12. [AI · desc] 거미집 엄지 제자 히스클리프 : 기본 스킬로 합 승리시 진동 2를 부여하고 진동 폭발. 대상의 진동 횟수 1 감소 (턴당 2회)
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10716].desc
   EN: The House of Spiders: The Thumb Apprentice Heathcliff: On Clash Win using a Base Skill, inflict 2 Tremor and trigger Tremor Burst; then, reduce target's Tremor Count by 1 (2 times per turn)
   PL: Dom Pająków: Uczeń z Kciuka Heathcliff: wygrywając Starcie Umiejętnością bazową, nadaje 2 Drżenia i wywołuje Wybuch Drżenia; Licznik Drżenia celu maleje o 1 (2 razy na turę)

13. [AI · desc] 거미집 중지 제자 이스마엘 : 방어 레벨 +2, 기본 스킬로 부여하는 화상 위력 +1
   źródło: BuffAbilities.json :: dataList[id=SpiderHouse10814].desc
   EN: The House of Spiders: The Middle Apprentice Ishmael\n- Defense Level +2 and inflict 1 additional Burn Potency using Base Skills
   PL: Dom Pająków: Uczeń ze Środkowego Palca Ishmael\n- Poziom Obrony +2; Umiejętności bazowe nadają +1 Mocy Oparzenia

14. [AI · desc] 효과 발동 시 {3}만큼 나태 피해를 입히고 진동 폭발 {0}회 발동
   źródło: BuffAbilities.json :: dataList[id=TimeSuspend].desc
   EN: Upon activation, deal {3} Sloth damage and trigger {0} Tremor Burst(s)
   PL: Przy aktywacji efektu zadaje {3} obrażeń Lenistwem i wywołuje Wybuch Drżenia {0} razy

15. [AI · desc] {1} 턴 동안 진동 폭발 시 ({0}+출혈 위력)/2 만큼 색욕 속성 피해를 입고 출혈 횟수 1 감소
   źródło: BuffAbilities.json :: dataList[id=VibrationBleeding].desc
   EN: For {1} turns, upon Tremor Burst, take ({0} + Bleed Potency) / 2 Lust Damage; then, reduce Bleed Count by 1
   PL: Przez {1} tur, przy Wybuchu Drżenia, otrzymuje ({0} + Moc Krwawienia) / 2 obrażeń atrybutu Żądzy, a Licznik Krwawienia maleje o 1

16. [AI · desc] 진동 위력 10 당 합 위력 1 감소 (최대 3)
   źródło: BuffAbilities.json :: dataList[id=VibrationChainPersonality].desc
   EN: Lose 1 Clash Power for every 10 Tremor Potency (max 3)
   PL: Moc Starcia maleje o 1 za każde 10 Mocy Drżenia (maks. 3)

17. [AI · name] 진동 - 사슬
   źródło: BuffAbilities.json :: dataList[id=VibrationChainPersonality].name
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch

18. [AI · desc] 대상의 진동 위력 10 당 합 위력 1 감소 (최대 3)
   źródło: BuffAbilities.json :: dataList[id=VibrationChain].desc
   EN: Lose 1 Clash Power for every 10 Tremor Potency on target (max 3)
   PL: Moc Starcia maleje o 1 za każde 10 Mocy Drżenia celu (maks. 3)

19. [AI · desc] 스킬, 코인 효과로 진동 폭발 시 자신의 {0}% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 스킬, 코인 효과로 진동 폭발 시 자신의 {1}% 확률로 진동 폭발 1회 추가 발동. (최대 50%)
   źródło: BuffAbilities.json :: dataList[id=VibrationContinue].desc
   EN: - When triggering Tremor Burst with Skill or Coin effects, {0}% chance to trigger an additional Tremor Burst. (max 50%)\n- When triggering Tremor Burst with Skill or Coin effects, {1}% chance to trigger an additional Tremor Burst. (max 50%)
   PL: - Przy wywołaniu Wybuchu Drżenia efektem Umiejętności lub Monety, {0}% szans na wywołanie dodatkowego Wybuchu Drżenia (maks. 50%)\n- Przy wywołaniu Wybuchu Drżenia efektem Umiejętności lub Monety, {1}% szans na wywołanie dodatkowego Wybuchu Drżenia (maks. 50%)

20. [AI · desc] 턴 종료 시 (아군 전체의 진동 - 분배 횟수의 합 / (인원 수(진동 - 분배가 있는 아군 수))만큼 다음 턴에 공격 레벨 증가를 얻음 (최대 5)
   źródło: BuffAbilities.json :: dataList[id=VibrationDistribution].desc
   EN: Turn End: Gain ((sum of all allies' Tremor - Distribution Count) / (# of allies with Tremor - Distribution)) Offense Level Up next turn (max 5)
   PL: Na koniec tury zyskuje Wzrost Poziomu Ataku w następnej turze równy (suma Liczników Drżenia - Rozdzielania sojuszników / liczba sojuszników z Drżeniem - Rozdzielaniem) (maks. 5)

21. [AI · desc] {1} 턴 동안 진동 폭발 시 {0}만큼 나태 피해를 입음.
   źródło: BuffAbilities.json :: dataList[id=VibrationEcho].desc
   EN: When hit by attacks that trigger Tremor Burst, take {0} Sloth damage
   PL: Przez {1} tur przy trafieniu atakami wywołującymi Wyładowanie Drżenia otrzymuje {0} obrażeń Lenistwa

22. [AI · desc] {1} 턴 동안 진동 폭발 시 {0} x (60 + 공격자의 충전 위력 또는 특수 충전 x 8)%만큼 나태 피해를 입고 진동 횟수 1 감소\n· 르누아르 소속 캐릭터의 스킬, 패시브 효과로 진동 폭발 시 이 효과로 횟수가 감소하지 않음
   źródło: BuffAbilities.json :: dataList[id=VibrationFocusing].desc
   EN: For {1} turns, upon Tremor Burst, take Sloth Damage equal to (60 + Sum of Charge Potency or Unique Charge on the attacker x 8)% of {0} and reduce the Count by 1\n  · When "Le Noir" units' Skills and Passives trigger Tremor Burst, the above effect does not reduce the Count
   PL: Przez {1} tur, przy Wybuchu Drżenia, otrzymuje obrażenia Lenistwa równe {0} x (60 + suma Mocy Ładunku lub Szczególnego Ładunku atakującego x 8)%, a Licznik maleje o 1\n· Przy Wybuchu Drżenia wywołanym Umiejętnościami i Pasywami postaci frakcji Le Noir Licznik nie maleje

23. [AI · desc] {1} 턴 동안 진동 폭발 시 ({0}+화상 위력)/2 만큼 분노 피해를 입고 화상 횟수 1 감소
   źródło: BuffAbilities.json :: dataList[id=VibrationIgnition].desc
   EN: For {1} turns, upon Tremor Burst, take ({0} + Burn Potency) / 2 Wrath Damage; then, reduce Tremor Count by 1
   PL: Przez {1} tur, przy Wybuchu Drżenia, otrzymuje ({0} + Moc Oparzenia) / 2 obrażeń Gniewu, a Licznik Drżenia maleje o 1

24. [AI · desc] {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상
   źródło: BuffAbilities.json :: dataList[id=Vibration].desc
   EN: When hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turn(s)
   PL: Przez {1} tur przy trafieniu atakami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}
