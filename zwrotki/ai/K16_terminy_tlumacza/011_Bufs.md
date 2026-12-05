# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Bufs` · elementów: 335

1. [AI · desc] - 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- <color=#f8c200>H사 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -30%\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5001AllyTwo].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gluttony</color> Skills or Skills that inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- <color=#f8c200>H Corp.</color> Identities deal +15% damage and take -30% damage\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>
   PL: - Ataki <color=#f8c200>Obżarstwa</color> lub z <color=#f8c200>Rozerwaniem</color>: +25% obrażeń (E.G.O +100%)\n- Tożsamości <color=#f8c200>H Corp.</color>: +15% zadawanych, -30% otrzymywanych\n- Na początku walki przy <color=#f8c200>Rezonansie Absolutnym</color> 4 razy zyskuj <color=#f8c200>1 Zasób E.G.O rzadkiego Grzechu</color>

2. [AI · desc] - 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- <color=#f8c200>H사 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -30%\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>\n- 리카르도가 <color=#f8c200>흐트러짐 상태</color>일 때 공격자의 속도가 더 빠르면, (속도 차이 x 2)% 만큼 <color=#f8c200>받는 피해량이 증가</color> (최대 20%)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5001SecondPhaseForUI].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gluttony</color> Skills or Skills that inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- <color=#f8c200>H Corp.</color> Identities deal +15% damage and take -30% damage\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>\n- If the attacker's Speed is faster than Ricardo's when he is <color=#f8c200>Staggered</color>, Ricardo takes <color=#f8c200>+(Speed difference x 2)% damage</color> (max 20%)
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Rozerwanie</color> albo należą do Grzechu <color=#f8c200>Obżarstwa</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Tożsamości <color=#f8c200>H Corp.</color> zadają wrogom obrażenia +15%, a otrzymują -30%\n- Jeżeli na początku walki wywołano <color=#f8c200>Rezonans Absolutny</color>, 4 razy zyskuj <color=#f8c200>1 Zasób E.G.O najmniej posiadanego Grzechu</color>\n- Gdy Ricardo jest w stanie <color=#f8c200>Przełamania</color>, a atakujący jest szybszy, jego <color=#f8c200>otrzymywane obrażenia rosną</color> o (różnica Szybkości x 2)% (maks. 20%)

3. [AI · desc] - 인격의 스킬 중 <color=#f8c200>화상, 특수 화상을 부여하거나 분노 속성</color>에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 <color=#f8c200>진동 폭발</color>로 흐트러짐 손상을 줄 때 대신 <color=#f8c200>분노 피해</color>를 줌\n· 위 효과로 <color=#f8c200>분노 피해</color>를 주거나 대상이 <color=#f8c200>화상 및 특수 화상</color> 피해를 입을 때 <color=#f8c200>보호막</color>이 받는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOneForUI].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Wrath Skills or Skills that inflict Burn or 'Unique Burn'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via <color=#f8c200>Tremor Burst</color> against enemy Shield, deal <color=#f8c200>Wrath damage</color> instead\n· When dealing <color=#f8c200>Wrath damage</color> via the above effect against target, or when target takes <color=#f8c200>Burn or 'Unique Burn'</color> damage, target's <color=#f8c200>Shield</color> takes +50% damage (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Oparzenie lub „Specjalne Oparzenie” albo należą do Grzechu Gniewu</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Wyładowanie Drżenia zadaje <color=#f8c200>obrażenia Przełamania</color> Tarczy wroga, zamiast tego zadaje <color=#f8c200>obrażenia od Gniewu</color>\n· Zadając w ten sposób <color=#f8c200>obrażenia od Gniewu</color> lub gdy cel otrzymuje obrażenia od <color=#f8c200>Oparzenia i „Specjalnego Oparzenia”</color>, jego <color=#f8c200>Tarcza</color> otrzymuje obrażenia +50% (zaokrąglane w dół)\n- Przy Rezonansie zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)

4. [AI · desc] - 인격의 스킬 중 화상, 특수 화상을 부여하거나 분노 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 진동 폭발로 흐트러짐 손상을 줄 때 대신 분노 피해를 줌\n· 위 효과로 분노 피해를 줄 때 보호막에 입히는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].desc
   EN: - The Identities' Attack Skills that are Wrath Skills or Skills that inflict Burn or 'Unique Burn' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via Tremor Burst against enemy Shield, deal Wrath damage instead\n· When dealing Wrath damage via the above effect, deal +50% damage against Shield (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Umiejętności ataku Tożsamości, które nakładają Oparzenie lub „Specjalne Oparzenie” albo należą do Grzechu Gniewu, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Wyładowanie Drżenia zadaje obrażenia Przełamania Tarczy wroga, zamiast tego zadaje obrażenia od Gniewu\n· Zadając w ten sposób obrażenia od Gniewu, zadaje Tarczy obrażenia +50% (zaokrąglane w dół)\n- Przy Rezonansie zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)

5. [AI · summary] 화상 스킬 피해량 증가, 흐트러짐 손상으로 분노 피해
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].summary
   EN: Burn Skills and 'Unique Burn' Skills deal more damage; raising Stagger threshold deals Wrath damage
   PL: Umiejętności Oparzenia i „Specjalnego Oparzenia” zadają więcej obrażeń; obniżanie Progu Przełamania zadaje obrażenia od Gniewu

6. [AI · desc] - 화상 및 특수 화상 피해를 입을 때 보호막이 받는 피해량 +50% (소수점 버림)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012EnemyOne].desc
   EN: - Shield takes +50% damage from Burn and 'Unique Burn' (rounded down)
   PL: - Tarcza otrzymuje obrażenia +50% od Oparzenia i „Specjalnego Oparzenia” (zaokrąglane w dół)

7. [AI · desc] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +8 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 인격이 적과 합 진행 시, 메인 타겟의 <color=#f8c200>속박</color> 2당 합 위력 +1 (최대 2)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffLeiheng1stPhaseForUI].desc ; dataList[id=FavorBuffLeiheng].desc
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +8 Base Offense Level and +8 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 1 random least-owned E.G.O resource (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Gluttony</color> Skills or inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When an Identity Clashes with an enemy, the Identity gains +1 Clash Power for every 2 <color=#f8c200>Bind</color> on the main target (max 2)
   PL: - Każda Tożsamość na polu bitwy <color=#f8c200>usuwa 1 Próg Przełamania</color> i zyskuje +8 do Podstawowego Poziomu Ataku i +8 do Podstawowego Poziomu Obrony (nie kumuluje się)\n- Przy <color=#f8c200>Rezonansie</color> zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)\n- Umiejętności E.G.O zadają obrażenia +50%\n- Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Rozerwanie</color> albo należą do Grzechu <color=#f8c200>Obżarstwa</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Tożsamość prowadzi Starcie z wrogiem, zyskuje Moc Starcia +1 za każde 2 <color=#f8c200>Spętania</color> na głównym celu (maks. 2)

8. [AI · desc] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +15 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 2개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>화상, 특수 화상</color>을 부여하거나 <color=#f8c200>분노</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffLeiheng2ndPhaseForUI].desc ; dataList[id=FavorBuffLeihengTwo].desc
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +15 Base Offense Level and +15 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 2 random least-owned E.G.O resources (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Wrath</color> Skills or inflict <color=#f8c200>Burn or Unique Burn</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)
   PL: - Każda Tożsamość na polu bitwy <color=#f8c200>usuwa 1 Próg Przełamania</color> i zyskuje +15 do Podstawowego Poziomu Ataku i +15 do Podstawowego Poziomu Obrony (nie kumuluje się)\n- Przy <color=#f8c200>Rezonansie</color> zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 2 losowe najmniej posiadane Zasoby E.G.O (2 razy na turę)\n- Umiejętności E.G.O zadają obrażenia +50%\n- Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Oparzenie lub „Specjalne Oparzenie”</color> albo należą do Grzechu <color=#f8c200>Gniewu</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)

9. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: Bufs-BossRaid.json :: dataList[id=HugeIrritationReflectrial].desc
   EN: - Turn Start: Gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Convert the final Coins of "Double Slash - Blast" and "Triple Slash - Blast" to Unbreakable Coins
   PL: - Na początek tury: zyskuje 1 Wzrostu Obrażeń i 1 Wzrostu Mocy za każde 15% brakującego HP (każde maks. 5)\n- Wartość Siły Drżenia nadawanej Umiejętnościami wrogom +3, wartość nadawanego Licznika Drżenia +1\n- Jeśli Szybkość tej jednostki przewyższa Szybkość celu o 3 lub więcej, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 40%)\n- Ostatnie monety umiejętności 'Podwójne cięcie - Wybuch' i 'Potrójny cios - Seria' zmieniają się w Niezniszczalne Monety

10. [AI · desc] 턴 종료시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 2배로 받음
   źródło: Bufs-BossRaid.json :: dataList[id=RicardoJokeRaid].desc
   EN: Turn End: Lose 1 Stack\nWhile this effect is active, double damage taken from Skills, and double the amount of Stagger threshold raised from Tremor Burst
   PL: Na koniec tury traci 1 ładunek\nDopóki aktywny jest ten efekt, obrażenia od Umiejętności oraz obniżenie Progu Przełamania z Wyładowania Drżenia są podwajane

11. [AI · desc] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs-a1c10p1.json :: dataList[id=ChargeNoir].desc ; dataList[id=ChargeRouge].desc
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count\n\n<color=#1aece7>Cumulative Count consumed: {2}</color>
   PL: - Szczególny Ładunek\n- Maks. Licznika: 20\n- Efekty zwiększające lub zmniejszające Moc i Licznik Ładunku działają na nią tak samo\n- Na koniec tury Licznik maleje o 1\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

12. [AI · desc] - 특수 출혈\n- 관통 피해를 받으면, 출혈 횟수 1 증가하고 수치 1 감소\n- 턴 종료시 출혈 1 얻고 수치 1 감소
   źródło: Bufs-a1c10p1.json :: dataList[id=NiddlePin].desc
   EN: - Unique Bleed\n- When taking Pierce damage, gain +1 Bleed Count and reduce this effect's Stack by 1\n- Turn End: Gain 1 Bleed and reduce this effect's Stack by 1
   PL: - Specjalne Krwawienie\n- Przy otrzymaniu obrażeń Przebicia zyskuje 1 Licznika Krwawienia i traci 1 ładunek\n- Na koniec tury zyskuje 1 Krwawienia i traci 1 ładunek

13. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1
   źródło: Bufs-a1c10p1.json :: dataList[id=SisyphusAmber].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 1 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu

14. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1
   źródło: Bufs-a1c10p1.json :: dataList[id=SisyphusAmethyst].desc
   EN: - Inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency using Skills against enemies
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia

15. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)
   źródło: Bufs-a1c10p1.json :: dataList[id=SisyphusEmerald].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 1 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)

16. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1
   źródło: Bufs-a1c10p1.json :: dataList[id=SisyphusGold].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 1 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)\n- Moc Starcia +1

17. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1\n- 최종 위력 +1
   źródło: Bufs-a1c10p1.json :: dataList[id=SisyphusRuby].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1\n- Final Power +1
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 1 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)\n- Moc Starcia +1\n- Moc Końcowa +1

18. [AI · desc] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: Bufs-a1c10p2.json :: dataList[id=AlriuneSillage].desc
   EN: - Max Stack: 30\n- Turn End: Take SP damage equal to Stack\n- If this unit took Sinking damage, gain 1 Stack\n- On Tremor Burst, apply 1 ~ 2 Faint Aroma on 3 other random allies\n- At max Stack:\n · Gain 2 Tremor and trigger Tremor Burst on self\n · Take Gloom damage equal to Sinking on self\n · Faint Aroma expires\n · Cannot gain for the rest of the turn\n- On death, apply half of this unit's Faint Aroma Stack randomly between this unit's allies (rounded down)
   PL: - Maks. ładunków: 30\n- Na koniec tury otrzymuje obrażenia Poczytalności równe liczbie ładunków\n- Przy otrzymaniu obrażeń od Zatonięcia zyskuje 1 ładunek\n- Przy Wyładowaniu Drżenia nakłada 1–2 „Subtelnego Aromatu” na 3 innych losowych sojuszników\n- Przy Maks. ładunków zyskuje 2 Drżenia i wywołuje Wyładowanie Drżenia, otrzymuje obrażenia Przygnębienia równe własnemu Zatonięciu, a Subtelny Aromat znika; do końca tury nie można go zyskać\n- Przy śmierci rozdziela losowo między sojuszników połowę własnych ładunków „Subtelnego Aromatu” (zaokrąglane w dół)

19. [AI · desc] - 최댓값 : 3\n- 자신에게 진동 폭발 발생 시,\n· 자신의 진동 위력만큼 나태 피해를 입음\n· 취약 1 얻음\n· 수치 1 감소
   źródło: Bufs-a1c10p2.json :: dataList[id=NoirNail].desc
   EN: - Max Stack: 3\n- When Tremor Burst is triggered on this unit,\n · Take Sloth damage equal to Tremor Potency on self\n · Gain 1 Fragile\n · Lose 1 Stack
   PL: - Maks. ładunków: 3\n- Gdy na tej jednostce wywołane zostaje Wyładowanie Drżenia,\n· otrzymuje obrażenia Lenistwa równe własnej Siły Drżenia\n· zyskuje 1 Wrażliwości\n· traci 1 ładunek

20. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +2\n- 최종 위력 +1\n- 가하는 피해량 +10%
   źródło: Bufs-a1c10p2.json :: dataList[id=SisyphusDiamond].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +2\n- Final Power +1\n- Deal +10% damage
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 2 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)\n- Moc Starcia +2\n- Moc Końcowa +1\n- Zadaje obrażenia +10%

21. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +2\n- 최종 위력 +1
   źródło: Bufs-a1c10p2.json :: dataList[id=SisyphusOnyx].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +2\n- Final Power +1
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 2 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)\n- Moc Starcia +2\n- Moc Końcowa +1

22. [AI · desc] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1\n- 최종 위력 +1
   źródło: Bufs-a1c10p2.json :: dataList[id=SisyphusSapphire].desc
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1\n- Final Power +1
   PL: - Umiejętności nakładają na wrogów o 1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia\n- Zyskuje o 2 więcej Licznika przy zdobywaniu Licznika Ładunku i Licznika Oddechu\n- Przy zdobyciu tego efektu zyskuje 10 Licznika Ładunku (1 raz na walkę)\n- Moc Starcia +1\n- Moc Końcowa +1

23. [AI · desc] - 사기 저하\n받는 피해량 +7.5%\n피격받을 때마다 자신의 진동 횟수 1 증가 (스킬당 1회, 턴당 최대 5)
   źródło: Bufs-a1c10p2.json :: dataList[id=ThirdTailor_LowMorale].desc
   EN: - Low Morale\n- Take +7.5% damage\n- Every time this unit is hit, gain +1 Tremor Count (once per Skill, max 5 per turn)
   PL: - Niskie Morale\nOtrzymuje obrażenia +7,5%\nPrzy każdym trafieniu zyskuje +1 Licznika Drżenia (1 raz na Umiejętność, maks. 5 na turę)

24. [AI · desc] - 패닉\n받는 피해량 +15%\n피격받을 때마다 자신의 진동 위력 1, 진동 횟수 1 증가 (스킬당 1회, 턴당 최대 5)
   źródło: Bufs-a1c10p2.json :: dataList[id=ThirdTailor_Panic].desc
   EN: - Panic\n- Take +15% damage\n- Every time this unit is hit, gain 1 Tremor Potency and +1 Tremor Count (once per Skill, max 5 per turn)
   PL: - Panika\nOtrzymuje obrażenia +15%\nPrzy każdym trafieniu zyskuje 1 Siły Drżenia i +1 Licznika Drżenia (1 raz na Umiejętność, maks. 5 na turę)

25. [AI · desc] - 최댓값 : 2\n- 진동 폭발로 받는 피해량, 흐트러짐 피해량 -90%\n- 가하는 피해량 +20%\n- 턴 종료시 1 감소
   źródło: Bufs-a1c10p2.json :: dataList[id=VibrationResonance].desc
   EN: - Max Stack: 2\n- Take -90% damage from Tremor Burst; -90% to Stagger Threshold raised\n- Deal +20% damage\n- Turn End: Lose 1 Stack
   PL: - Maks. ładunków: 2\n- Otrzymuje -90% obrażeń od Wyładowania Drżenia i -90% obniżenia Progu Przełamania\n- Zadaje obrażenia +20%\n- Na koniec tury traci 1 ładunek

26. [AI · desc] - 진동 폭발 시 진동 위력의 (60 + 공격자의 충전 위력 또는 특수 충전 x 8)%만큼\n나태 피해를 입고 횟수 1 감소 (최대 120%)\n· 르누아르 소속 캐릭터의 스킬, 패시브 효과로 진동 폭발 시 이 효과로 횟수가 감소하지 않음\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].desc
   EN: - On Tremor Burst, take Sloth Damage equal to (60 + sum of Charge Potency or Unique Charge on the attacker x 8)% of Tremor Potency, and reduce the Count by 1 (max 120%)\n · When "Le Noir" units' Skills and Passives trigger Tremor Burst, the above effect does not reduce the Count\n- When hit by Tremor Burst Skills, raise Stagger Threshold by this effect's Potency\n- Turn End: Lose 1 Count\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wyładowaniu Drżenia otrzymuje obrażenia Lenistwa równe (60 + suma Siły Ładunku lub Specjalnego Ładunku atakującego x 8)% Siły Drżenia\ni traci 1 Licznika (maks. 120%)\n· Gdy Wyładowanie Drżenia wywołują Umiejętności lub umiejętności pasywne jednostek z Le Noir, ten efekt nie zmniejsza Licznika\n- Przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia podnosi Próg Przełamania o Siłę tego efektu\n- Na koniec tury traci 1 Licznika\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Siłę i Licznik Drżenia)

27. [AI · name] 진동 - 보존
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].name
   EN: Tremor - Conservation
   PL: Drżenie - Zachowanie

28. [AI · summary] 진동 폭발 시 나태 피해 입음\n진동 폭발 스킬로 피격 시 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].summary
   EN: On Tremor Burst, take Sloth Damage\nWhen hit by Skills that trigger Tremor Burst, raise Stagger Threshold
   PL: Przy Wyładowaniu Drżenia otrzymuje obrażenia Lenistwa\nPrzy trafieniu Umiejętnościami z Wyładowaniem Drżenia podnosi Próg Przełamania

29. [AI · desc] 턴 종료 시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 3배로 받음.\n이 효과가 사라질 때 흐트러짐 상태가 아닌 경우, 다음 턴 시작 시 피해량 증가 5를 얻음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBi].desc
   EN: - Turn End: Lose 1 Stack\n- While this effect is active, triple the damage taken from Skills and the amount of Stagger Threshold raised from Tremor Burst\n- If this unit is not Staggered when this effect expires, gain 5 Damage Up at the next Turn Start
   PL: Na koniec tury traci 1 ładunek\nDopóki aktywny jest ten efekt, obrażenia od Umiejętności oraz obniżenie Progu Przełamania z Wyładowania Drżenia są potrajane.\nJeżeli przy znikaniu tego efektu jednostka nie jest przełamana, na początku następnej tury zyskuje 5 Wzrostu Obrażeń

30. [AI · desc] 우선 공격 지정 대상이 됨.\n피격시 얻는 모든 화상 위력, 화상 횟수의 2배를 추가로 얻음
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBa].desc
   EN: Will be primarily targeted.\nWhen hit, gain additional Burn Potency and Burn Count equal to 2 times the amount gained.
   PL: Staje się głównym celem ataków.\nPrzy trafieniu zyskuje dodatkowo podwójną ilość Siły Oparzenia i Licznika Oparzenia

31. [AI · desc] - 최댓값: 10\n- 기본값 : 0\n- 수치가 10이면, 자신의 스킬 적중시 파열 1 추가로 부여
   źródło: Bufs-a1c7p2.json :: dataList[id=BloodyHand].desc
   EN: - Max Value: 10\n- Base Value: 0\n- At 10 Stack: inflict +1 additional Rupture On Hit with this unit's Skill
   PL: - Maks. wartości: 10\n- Wartość bazowa: 0\n- Przy 10 stosach Umiejętności tej jednostki nakładają przy trafieniu dodatkowe 1 Rozerwania

32. [AI · desc] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 30\n- 기본값 : 20\n- 공격 위력 1 증가\n- 수치가 30이면, 자신의 스킬 적중시 파열 2, 파열 횟수 1 추가로 부여\n- 수치가 30이면, 자신의 스킬 적중시 자신과 공격 대상에게 서로 출혈 3 부여
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodyHand_3rd].desc
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 30\n- Base Value: 20\n- Gain 1 Attack Power\n- At 30 Stack: On Hit with this unit's Skill, inflict additional 2 Rupture and +1 Rupture Count\n- At 30 Stack: On Hit with this unit's Skill, inflict 3 Bleed both on self and against the target
   PL: - Efekty zdobywające Rękę zbroczoną krwią zdobywają zamiast tego ten efekt\n- Maks. wartości: 30\n- Wartość bazowa: 20\n- Zyskuje 1 Mocy Ataku\n- Przy 30 stosach Umiejętności tej jednostki nakładają przy trafieniu dodatkowe 2 Rozerwania i +1 Licznika Rozerwania\n- Przy 30 stosach Umiejętności tej jednostki nakładają przy trafieniu po 3 Siły Krwawienia na sobie i na celu

33. [AI · desc] - 최대 20\n- 다시 도는 피의 충동 2단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 합 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_2nd].desc
   EN: - Max Value: 20\n- Stage 2 Returning Bloodlust\n- Turn Start: gain 1 Offense Level up and 1 Defense Level Up for every 5 Value\n- Clash Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 20\n- Powracający Popęd Krwi 2. stopnia\n- Na początku tury zyskuje 1 Wzrost Poziomu Ataku i 1 Wzrost Poziomu Obrony za każde 5 wartości\n- Umiejętności zużywające Powracający Popęd Krwi zyskują Moc Starcia +1 i nakładają o 1 więcej Siły i Licznika Krwawienia oraz Rozerwania

34. [AI · desc] - 최대 30\n- 다시 도는 피의 충동 3단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 2, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 코인 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_3rd].desc
   EN: - Max Value: 30\n- Stage 3 Returning Bloodlust\n- Turn Start: gain 2 Offense Level up and 1 Defense Level Up for every 5 Value\n- Coin Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 30\n- Powracający Popęd Krwi 3. stopnia\n- Na początku tury zyskuje 2 Wzrostu Poziomu Ataku i 1 Wzrost Poziomu Obrony za każde 5 wartości\n- Umiejętności zużywające Powracający Popęd Krwi zyskują Moc Monety +1 i nakładają o 1 więcej Siły i Licznika Krwawienia oraz Rozerwania

35. [AI · desc] - 최댓값: 3\n- 턴 종료 시 파열 2, 파열 횟수 2 증가\n- 턴 종료 시 수치가 1 이상이면, 다음 턴에 속도가 1로 고정됨.\n- 턴 종료 시 수치가 2가 되면, 20의 탐식 피해를 입음.\n- 턴 종료 시 수치가 3이 되면, 다음 턴에 강제 흐트러짐 상태가 됨.  버프 제거 및 연결된 가시 올가미 제거됨.\n- 턴 시작 시 1 증가
   źródło: Bufs-a1c7p3.json :: dataList[id=ThornNoose].desc
   EN: - Max Stack: 3\n- Turn End: gain 2 Rupture and +2 Rupture Count\n- Turn End: at 1+ Stack, fix this unit's Speed to 1.\n- Turn End: at 2 Stack, take 20 Gluttony damage.\n- Turn End: at 3 Stack, become forcibly Staggered next turn. This effect and the connected Barbed Lasso both expire.\n- Gain 1 at Turn Start
   PL: - Maks. 3 stosów\n- Na koniec tury zyskuje 2 Siły Rozerwania i 2 Licznika Rozerwania\n- Na koniec tury przy 1+ stosach Szybkość w następnej turze wynosi 1.\n- Na koniec tury przy 2 stosach otrzymuje 20 obrażeń Obżarstwa.\n- Na koniec tury przy 3 stosach przechodzi w wymuszone Przełamanie w następnej turze; efekt i połączona Kolczasta Pętla znikają.\n- Na początku tury rośnie o 1

36. [AI · desc] 기본값: 4\n- 주살\n- 속박이 3 이상 있는 상태에서 파열이 발동될 때, 1 감소.\n- 수치 감소 시 10만큼 흐트러짐 손상\n- 수치가 0이 될 때, 파열 위력만큼 흐트러짐 손상. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstStop].desc
   EN: Base Stack: 4\n- Deathrite\n- When getting Rupture triggered while this unit has 3+ Bind, lose 1 Stack\n- When losing Stacks, raise this unit's Stagger Threshold by 10\n- At 0 Stack, raise this unit's Stagger Threshold by Rupture Potency on self, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 4\n- Obrzęd Śmierci\n- Gdy wywołane zostaje Rozerwanie, a jednostka ma 3 lub więcej Spętań, maleje o 1.\n- Przy utracie wartości podnosi Próg Przełamania o 10\n- Przy wartości 0 podnosi Próg Przełamania o Siłę Rozerwania, po czym znika\n- ※ Ten efekt nie odnawia się.

37. [AI · desc] 기본값: 10\n- 주살\n부여자에 의해 파열이 발동될 때, 1 감소.\n- 해당 효과를 제외한 자신이 가지고 있는 주살 중 무작위 1개의 수치가 1 감소함.\n- 수치가 0이 될 때, 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWave].desc
   EN: Base Stack: 10\n- Deathrite\nWhen the unit that inflicted this effect triggers Rupture, lose 1 Stack\n- Also lose 1 Stack of a random Deathrite on self, except for this Deathrite\n- At 0 Stack, expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 10\n- Obrzęd Śmierci\nGdy jednostka, która nałożyła ten efekt, wywołuje Rozerwanie, maleje o 1.\n- Dodatkowo o 1 maleje wartość losowego Obrzędu Śmierci na tej jednostce (poza tym Obrzędem)\n- Przy wartości 0 znika\n- ※ Ten efekt nie odnawia się.

38. [AI · desc] 기본값: 5\n- 주살\n- 대상의 속도가 빠르고, 속도 차이가 5 이상일 때, 피격 시 파열이 발동될 때, 1 감소.\n- 수치 감소 시 다음 턴에 방어 레벨 감소 1 을 얻음 (턴 당 최대 1)\n- 수치가 0이 될 때, 다음 턴 방어 레벨 감소 3, 속박 1을 얻고 소멸\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWeakness].desc
   EN: Base Stack: 5\n- Deathrite\n- If the target's Speed is faster than this unit's, and if the Speed difference 5 or greater: when getting Rupture triggered, lose 1 Stack\n- When losing Stacks, gain 1 Defense Level Down next turn (once per turn)\n- At 0 Stack, gain 3 Defense Level Down and 1 Bind next turn, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 5\n- Obrzęd Śmierci\n- Jeżeli Szybkość celu jest większa, a różnica Szybkości wynosi 5 lub więcej: gdy przy trafieniu wywołane zostaje Rozerwanie, maleje o 1.\n- Przy utracie wartości zyskuje 1 Spadek Poziomu Obrony na następną turę (1 raz na turę)\n- Przy wartości 0 zyskuje 3 Spadek Poziomu Obrony i 1 Spętanie na następną turę, po czym znika\n- ※ Ten efekt nie odnawia się.

39. [AI · desc] - 최대값 : 10\n- 턴 종료시, (수치/2)만큼 파열 횟수, 출혈 횟수 얻음 (소수점 버림)\n- 턴 종료시, 수치 1 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather].desc
   EN: - Max Stack: 10\n- Turn End: gain (Stack / 2) Rupture Count and Bleed Count (rounded down)\n- Turn End: lose 1 Stack
   PL: - Maks. stosów: 10\n- Na koniec tury zyskuje (stosy/2) Licznika Rozerwania i Licznika Krwawienia (zaokrąglone w dół)\n- Na koniec tury traci 1 stos

40. [AI · desc] - 사기 저하\n턴 시작시 취약 1, 체력 회복 증가 1 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_LowMorale].desc
   EN: - Low Morale\nTurn Start: gain 1 Fragile and 1 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Niskie Morale\nNa początku tury zyskuje 1 Wrażliwości i 1 Wzrost Leczenia HP. Przy trafieniu nakłada 1 Rozerwanie i 1 Krwawienie

41. [AI · desc] - 패닉\n턴 시작시 취약 2, 체력 회복 증가 2 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_Panic].desc
   EN: -Panic\nTurn Start: gain 2 Fragile and 2 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Panika\nNa początku tury zyskuje 2 Wrażliwości i 2 Wzrost Leczenia HP. Przy trafieniu nakłada 1 Rozerwanie i 1 Krwawienie

42. [AI · desc] - 기본값 : 10\n- 수치가 0이 될 때, 파열 위력만큼 탐식 속성 피해와 정신력 피해를 받고 소멸 (정신력 피해 최대 20)\n- 불길한 부적이 감소할 때 감소한 수치만큼 파열 위력을 얻고 그 수치의 절반만큼 파열 횟수가 증가 (소수점 버림)\n※ 이 효과는 갱신되지 않음
   źródło: Bufs-a1c8p2.json :: dataList[id=OminousTalisman].desc
   EN: - Max Stack: 10\n- When dropping to 0 Stack: take Gluttony damage and SP damage equal to Rupture Potency on self, then expires (max SP damage: 20)\n- When losing Omen Talismans, gain Rupture Potency equal to the number of Omen Talismans lost; then, gain half of Rupture Potency lost as Rupture Count (rounded down)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 10\n- Przy spadku do 0 stosów otrzymuje obrażenia Obżarstwa i obrażenia Poczytalności równe Sile Rozerwania, po czym znika (maks. obrażeń Poczytalności: 20)\n- Gdy Złowieszczy Talizman maleje, zyskuje Siłę Rozerwania równą utraconej liczbie, a Licznik Rozerwania rośnie o połowę tej liczby (zaokrąglone w dół)\n※ Ten efekt nie odnawia się

43. [AI · desc] - 사기 저하\n파열을 보유한 대상과 합 진행 시, 충전 횟수 3, 취약 1 얻음 (턴 당 2회)
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].desc
   EN: - Low Morale\nWhen Clashing against targets with Rupture, gain +3 Charge Count and 1 Fragile (2 times per turn)
   PL: - Niskie Morale\nW Starciu z celami posiadającymi Rozerwanie zyskuje +3 Liczby Ładunków i 1 Wrażliwości (2 razy na turę)

44. [AI · name] 충전 회로 역류
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].name ; dataList[id=UncontrolledChargeAxe_Panic].name
   EN: Charge Circuitry Countercurrent
   PL: Wsteczny Prąd Obwodu Ładunku

45. [AI · desc] - 패닉\n파열을 보유한 대상과 합 진행 시, 충전 횟수 5, 피해량 증가 1, 취약 2 얻음 (턴 당 2회)
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_Panic].desc
   EN: - Panic\nWhen Clashing against targets with Rupture, gain +5 Charge Count, 1 Damage Up, and 2 Fragile (2 times per turn)
   PL: - Panika\nW Starciu z celami posiadającymi Rozerwanie zyskuje +5 Liczby Ładunków, 1 Wzrost Obrażeń i 2 Wrażliwości (2 razy na turę)

46. [AI · desc] - 사기 저하\n- 피해량 증가 1, 취약 1, 파열 취약 1 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_LowMorale].desc
   EN: - Low Morale\n- Gain 1 Damage Up, 1 Fragile, and 1 Rupture Fragility
   PL: - Niskie Morale\n- Zyskuje 1 Wzrost Obrażeń, 1 Wrażliwości i 1 Wrażliwość na Rozerwanie

47. [AI · desc] - 패닉\n- 피해량 증가 2, 취약 2, 파열 취약 2 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_Panic].desc
   EN: - Panic\n- Gain 2 Damage Up, 2 Fragile, and 2 Rupture Fragility
   PL: - Panika\n- Zyskuje 2 Wzrostu Obrażeń, 2 Wrażliwości i 2 Wrażliwość na Rozerwanie

48. [AI · desc] - 특수 탄환\n- 특정 스킬 사용 시 소모 (호표탄의 효과가 적용됨)\n- 장착한 탄환과 남은 탄환이 이 효과의 위력과 횟수로 표기됨\n· 위력 최댓값 (장착한 탄환) : 6\n- 이 탄환을 소모한 코인의 피해량이 30%만큼 증가하고, 부여하는 화상 위력, 화상 횟수의 부여값이 2배로 증가\n- 장착한 탄환과 남은 탄환을 전부 소모하면 호표탄으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=BulletPropellantSpecial].desc
   EN: - Unique Ammo\n- Spent by certain Skills (actives the same way as Tigermark Round does)\n- The Potency and the Count of this effect are "Loaded Ammo" and "Remaining Ammo", respectively\n· Max Potency (Loaded Ammo): 6\n- Coins that spent this Ammo deal +30% damage, and inflict double the normal amount of Burn Potency and Count\n- When all Loaded Ammo and Remaining Ammo are spent, converts back to Tigermark Round
   PL: - Specjalna amunicja\n- Zużywana przy użyciu określonych Umiejętności (działa jak Pocisk Znaku Tygrysa)\n- Siła i Licznik tego efektu oznaczają „Załadowaną Amunicję” i „Pozostałą Amunicję”\n· Maks. Siły (Załadowana Amunicja): 6\n- Monety, które zużyły tę amunicję, zadają +30% obrażeń i nakładają dwukrotnie więcej Siły i Licznika Oparzenia\n- Po zużyciu całej Załadowanej i Pozostałej Amunicji zmienia się z powrotem w Pocisk Znaku Tygrysa

49. [AI · desc] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨 -7\n- 합 승리 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 감소, 방어 레벨 1 증가\n- 수치가 최대치면, 다음 턴에 보호 2를 얻고 수치 0으로 초기화
   źródło: Bufs-a1c8p3.json :: dataList[id=GahwanEgoContempt].desc
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -7\n- On Clash Win, gain 1 Stack\n- Lose 1 Offense Level and gain 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Protection and reset the Stack to 0
   PL: - E.G.O wyekstrahowane przez N Corp. Użytkownik spełnia wymogi predyspozycji, ale brak doświadczenia może sprawiać trudności.\n- Maks. stosów: 5\n- Poziom Ataku i Poziom Obrony -7\n- Po wygranym Starciu zyskuje 1 stos\n- Traci 1 Poziom Ataku i zyskuje 1 Poziom Obrony za każdy stos\n- Przy Maks. stosach zyskuje w następnej turze 2 Ochrony i resetuje liczbę stosów do 0

50. [AI · desc] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨  -2\n- 합 패배 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 증가, 방어 레벨 1 감소\n- 수치가 최대치면, 다음 턴에 피해량 증가 2를 얻고 수치 0으로 초기화
   źródło: Bufs-a1c8p3.json :: dataList[id=GuboEgoShooter].desc
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -2\n- On Clash Lose, gain 1 Stack\n- Gain 1 Offense Level and lose 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Damage Up and reset the Stack to 0
   PL: - E.G.O wyekstrahowane przez N Corp. Użytkownik spełnia wymogi predyspozycji, ale brak doświadczenia może sprawiać trudności.\n- Maks. stosów: 5\n- Poziom Ataku i Poziom Obrony -2\n- Po przegranej w Starciu zyskuje 1 stos\n- Zyskuje 1 Poziom Ataku i traci 1 Poziom Obrony za każdy stos\n- Przy Maks. stosach zyskuje w następnej turze 2 Wzrost Obrażeń i resetuje liczbę stosów do 0

51. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=HugeIrritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Blast' to Unbreakable Coins
   PL: - Na początku tury zyskuje 1 Wzrost Obrażeń i 1 Wzrost Mocy za każde 15% brakującego HP (każdy maks. 5)\n- Umiejętności nakładają na wrogów o 3 więcej Siły Drżenia i +1 Licznika Drżenia\n- Jeżeli Szybkość tej jednostki jest o 3 lub więcej większa od Szybkości celu, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 20%)\n- Ostatnie Monety „Podwójnego cięcia - Wybuch” i „Potrójnego ciosu - Wybuch” stają się Niezniszczalnymi Monetami

52. [AI · desc] - 턴 시작 시, 잃은 체력 20%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 3)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +2\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경\n- 특정 패턴 시, 이 버프가 신(心) - 천퇴성[天退星]으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=Irritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 20% missing HP on self (max 3 each)\n- Inflict +2 more Tremor Potency with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coin of 'Triple Slash - Blast' to an Unbreakable Coin\n- This buff changes into Shin (心) - Tiantui Star [天退星] when using a specific pattern
   PL: - Na początku tury zyskuje 1 Wzrost Obrażeń i 1 Wzrost Mocy za każde 20% brakującego HP (każdy maks. 3)\n- Umiejętności nakładają na wrogów o 2 więcej Siły Drżenia\n- Jeżeli Szybkość tej jednostki jest o 3 lub więcej większa od Szybkości celu, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 20%)\n- Ostatnia Moneta „Potrójnego ciosu - Wybuch” staje się Niezniszczalną Monetą\n- Przy określonym wzorcu ten buff zmienia się w Shin (心) - Gwiazdę Tiantui [天退星]

53. [AI · desc] - 사기 저하\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 1 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 1 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 2 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_LowMorale].desc
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 1 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 1 Wrath DMG Up\n- If this unit failed to inflict anything, gain 2 Defense Level Down
   PL: - Niskie Morale\n- Jeżeli w poprzedniej turze nałożyła 2 lub więcej Drżenia, zyskuje 1 Wzrost Obrażeń Lenistwa,\n- Jeżeli w poprzedniej turze nałożyła 2 lub więcej Oparzenia, zyskuje 1 Wzrost Obrażeń Gniewu,\n- Jeżeli nie nałożyła niczego, zyskuje 2 Spadek Poziomu Obrony

54. [AI · desc] - 패닉\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 2 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 2 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 3 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_Panic].desc
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 2 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 2 Wrath DMG Up\n- If this unit failed to inflict anything, gain 3 Defense Level Down
   PL: - Panika\n- Jeżeli w poprzedniej turze nałożyła 2 lub więcej Drżenia, zyskuje 2 Wzrostu Obrażeń Lenistwa,\n- Jeżeli w poprzedniej turze nałożyła 2 lub więcej Oparzenia, zyskuje 2 Wzrostu Obrażeń Gniewu,\n- Jeżeli nie nałożyła niczego, zyskuje 3 Spadek Poziomu Obrony

55. [AI · desc] - 진동 폭발 시 (진동 위력과 화상 위력의 합/2)만큼 분노 피해를 입고 화상 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c8p3.json :: dataList[id=VibrationIgnition].desc
   EN: - On Tremor Burst, take Wrath Damage equal to (sum of Tremor Potency and Burn Potency / 2), and lose 1 Burn Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wyładowaniu Drżenia otrzymuje obrażenia Gniewu równe (suma Siły Drżenia i Siły Oparzenia / 2) i traci 1 Licznika Oparzenia\n- Przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia podnosi Próg Przełamania o Siłę tego efektu\n- Po zakończeniu tury traci 1 Licznika\n(Działa tak samo jak zwykłe Drżenie wobec efektów zwiększających lub zmniejszających Siłę i Licznik Drżenia)

56. [AI · name] 진동 - 작열
   źródło: Bufs-a1c8p3.json :: dataList[id=VibrationIgnition].name
   EN: Tremor - Scorch
   PL: Drżenie - Żar

57. [AI · desc] 매 턴 시작 시, 턴 수만큼 화상을 얻음.
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971a].desc
   EN: Every Turn Start: gain Burn equal to Turn Count
   PL: Na początku każdej tury zyskuje Oparzenie równe liczbie tur.

58. [AI · desc] - 기본값 : 3\n- 속도가 10 이상인 대상에게 공격 스킬로 피격되어 파열이 발동될 때 1 감소, 자신의 파열 횟수 1 증가\n- 수치가 0이 될 때, (파열 위력) 만큼 탐식 속성 피해를 받고 소멸\n※ 이 효과는 갱신되지 않음
   źródło: Bufs-a1c9116.json :: dataList[id=BurstAgility].desc
   EN: - Base Stack: 3\n- When getting Rupture triggered by getting hit by an Attack Skill from a target with 10+ Speed, lose 1 Stack and gain +1 Rupture Count\n- At 0 Stack, take Gluttony damage equal to Rupture Potency on self; then, this effect expires\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 3\n- Gdy Rozerwanie zostanie wywołane przez trafienie Umiejętnością ataku celu o Szybkości 10 lub więcej, maleje o 1, a Licznik Rozerwania rośnie o 1\n- Przy wartości 0 otrzymuje obrażenia Obżarstwa równe Mocy Rozerwania i znika\n※ Ten efekt nie odświeża się

59. [AI · desc] 턴 종료 시 {1}만큼 다음 턴에 자신의 호흡 횟수를 증가.\n충전 횟수가 0이되면, 제거됨.
   źródło: Bufs-a1c951.json :: dataList[id=AaCeSeBa].desc
   EN: Turn End: Gain {1} Poise Count next turn.\nExpires at 0 Charge Count.
   PL: Na koniec tury Licznik Oddechu w następnej turze rośnie o {1}.\nZnika przy 0 Licznika Ładunku.

60. [AI · desc] - 베스파에게 피격 시 효과 위력만큼 고정 피해를 입음\n- 턴 종료 후 횟수 1 감소 (진동 횟수를 증가시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c9p2.json :: dataList[id=HornetPoison].desc
   EN: - When attacked by Vespa, take fixed damage equal to this effect's Potency\n- Reduce Count by 1 after Turn End (Interacts the same way as normal Tremor does to effects that raise Tremor Count)
   PL: - Przy trafieniu przez Vespę otrzymuje obrażenia stałe równe Siłe tego efektu\n- Po zakończeniu tury traci 1 Licznika (Działa tak samo jak zwykłe Drżenie wobec efektów zwiększających Licznik Drżenia)

61. [AI · desc] 잔상 얽힘 4단계\n- 자신의 속도 최댓값, 최솟값 -2\n- 자신의 공격 적중시 아래 효과 적용\n  · 독 1 부여\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleFour].desc
   EN: Stage 4 Afterimage Entanglement\n- Min & Max Speed -2 for this unit\n- On Hit, activate the following effects:\n  · Inflict 1 Poison\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splot Powideł 4. stopnia\n- Min. i Maks. Szybkość tej jednostki -2\n- Przy trafieniu działają następujące efekty:\n  · Nakłada 1 Zatrucia\n  · Nakłada 2 Krwawienia\n  · Nakłada 1 Spętanie w następnej turze\n  · Nakłada 2 Oparzenia

62. [AI · desc] 잔상 얽힘 1단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleOne].desc
   EN: Stage 1 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Burn
   PL: Splot Powideł 1. stopnia\n- Przy trafieniu działają następujące efekty:\n  · Nakłada 2 Oparzenia

63. [AI · desc] 잔상 얽힘 3단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleThree].desc
   EN: Stage 3 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splot Powideł 3. stopnia\n- Przy trafieniu działają następujące efekty:\n  · Nakłada 2 Krwawienia\n  · Nakłada 1 Spętanie w następnej turze\n  · Nakłada 2 Oparzenia

64. [AI · desc] 잔상 얽힘 2단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleTwo].desc
   EN: Stage 2 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splot Powideł 2. stopnia\n- Przy trafieniu działają następujące efekty:\n  · Nakłada 1 Spętanie w następnej turze\n  · Nakłada 2 Oparzenia

65. [AI · desc] - 사기 저하\n- 관통 위력 증가 1, 정신력 회복 효율 감소 1 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_LowMorale].desc
   EN: - Low Morale\n- Gain 1 Pierce Power Up and 1 SP Heal Efficiency Down
   PL: - Niskie Morale\n- Zyskuje 1 Wzrost Mocy Przebicia i 1 Spadek Wydajności Leczenia Poczytalności

66. [AI · desc] - 패닉\n- 관통 위력 증가 2, 관통 피해량 증가 1, 정신력 회복 효율 감소 2 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_Panic].desc
   EN: - Panic\n- Gain 2 Pierce Power Up, 1 Pierce DMG Up, and 2 SP Heal Efficiency Down
   PL: - Panika\n- Zyskuje 2 Wzrostu Mocy Przebicia, 1 Wzrost Obrażeń Przebicia i 2 Spadek Wydajności Leczenia Poczytalności

67. [AI · desc] - 공격 레벨 -5, 방어 레벨 -5\n- 턴 시작 시 수치 1당, 화상 횟수 1, 출혈 횟수 1 증가\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +10%\n· 화상과 출혈 둘 다 부여 시, 대신 +15%\n- 최대 5
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien].desc
   EN: - Offense Level -5, Defense Level -5\n- Turn Start: Gain +1 Burn Count and +1 Bleed Count for every Stack\n- For every Stack, take +10% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +15% damage for every Stack instead\n- Max Stack: 5
   PL: - Poziom Ataku -5, Poziom Obrony -5\n- Na początku tury zyskuje +1 Licznika Oparzenia i +1 Licznika Krwawienia za każdy stos\n- Za każdy stos otrzymuje +10% obrażeń od Umiejętności nakładających Oparzenie lub Krwawienie (z Siłą, Licznikiem i wariantami Specjalnymi)\n· Jeżeli Umiejętność nakłada oba, zamiast tego +15% za stos\n- Maks. 5

68. [AI · desc] - 공격 레벨 -5, 방어 레벨 -5\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +5%\n· 화상과 출혈 둘 다 부여 시, 대신 +7.5%\n- 최대 1
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].desc
   EN: - Offense Level -5, Defense Level -5\n- For every Stack, take +5% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +7.5% damage for every Stack instead\n- Max Stack: 1
   PL: - Poziom Ataku -5, Poziom Obrony -5\n- Za każdy stos otrzymuje +5% obrażeń od Umiejętności nakładających Oparzenie lub Krwawienie (z Siłą, Licznikiem i wariantami Specjalnymi)\n· Jeżeli Umiejętność nakłada oba, zamiast tego +7,5% za stos\n- Maks. 1

69. [AI · desc] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +5%
   źródło: Bufs-a1c9p3.json :: dataList[id=DaughterEducationSpider].desc
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +5% damage for every Stack
   PL: - Maks. stosów: 10\n- Maleje o 1 przy trafieniu 2 Umiejętnościami\n- Moc Bazowa +1 za każde 2 stosy\n- Umiejętności Cięcia i Uderzenia zadają +5% obrażeń za każdy stos

70. [AI · desc] - 최댓값: 50\n- 자신에게 (화상, 출혈, 진동, 파열, 침잠)의 위력 또는 횟수가 부여될 시, 부여될 효과의 수치만큼 감소하고, 해당 효과를 부여받지 않음\n- 턴 종료시 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=DefenseBug].desc
   EN: - Max Stack: 50\n- Whenever this unit is inflicted with (Burn, Bleed, Tremor, Rupture, Sinking) Potency or Count, instead of gaining those effects, lose the same amount of Stack of this effect instead\n- Expires at Turn End
   PL: - Maks. stosów: 50\n- Gdy zostają nałożone Siła lub Licznik (Oparzenia, Krwawienia, Drżenia, Rozerwania, Zatonięcia), zamiast zdobywania efektu traci równą liczbę stosów tego efektu\n- Znika na koniec tury

71. [AI · flavor] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraD].flavor
   EN: "Now this one's got G Corp.'s Singularity baked in—the Sphere! Here's how it works: You float up, pop the switch midair, and crush down with the weight of the gravity. Land a solid hit, and it's gonna be... brutal."
   PL: „Ten ma w sobie osobliwość G Corp. — Kulę! Działa tak: wzlatujesz, wciskasz przełącznik w powietrzu i dociskasz ciężarem grawitacji. Jak trafi porządnie, to boli... brutalnie.”

72. [AI · desc] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +8%
   źródło: Bufs-a1c9p3.json :: dataList[id=GotACompliment].desc
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +8% damage for every Stack
   PL: - Maks. stosów: 10\n- Maleje o 1 przy trafieniu 2 Umiejętnościami\n- Moc Bazowa +1 za każde 2 stosy\n- Umiejętności Cięcia i Uderzenia zadają +8% obrażeń za każdy stos

73. [AI · desc] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOnSpider].desc
   EN: On Hit with Thermal Blade Skill Coins: additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą Umiejętności Ostrzy Termicznych dodatkowo nadaje Oparzenie (Moc i Licznik) w wysokości nadawanego Krwawienia (Moc i Licznik)

74. [AI · desc] 사용된 K사 앰플
   źródło: Bufs-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].desc
   EN: Used K Corp. Ampule
   PL: Użyta Ampułka K Corp.

75. [AI · name] K사 앰플 사용
   źródło: Bufs-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].name
   EN: K Corp. Ampule Used
   PL: Użyta Ampułka K Corp.

76. [AI · desc] 자신을 제외한 아군이 생존했을 때, 자신의 체력이 0이 되는 피해를 받으면, 아래 효과 발동\n- 흐트러짐 상태면, 흐트러짐 상태 해제\n- 체력 전부 회복\n- 아군이 보유한 모든 비상용 K사 앰플 수치 1 감소\n- 이 효과는 인격/EGO 패시브로 체력이 1 미만으로 감소하지 않는 효과보다 우선적으로 발동함
   źródło: Bufs-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].desc
   EN: If at least one ally other than this unit is alive, activate the following effects upon taking damage that would reduce this unit's HP to 0:\n- If Staggered, recover from Stagger\n- Fully heal HP\n- All allies lose 1 K Corp. Emergency Ampule\n- This effect activates before the "X does not reduce HP below 1" effects from Identities & E.G.O Passives
   PL: Gdy co najmniej 1 sojusznik poza tą jednostką żyje, a otrzymane obrażenia obniżyłyby jej HP do 0, działają następujące efekty\n- Jeżeli jest przełamana, wychodzi z Przełamania\n- Pełne leczenie HP\n- Wszyscy sojusznicy tracą 1 Ampułki Awaryjnej K Corp.\n- Ten efekt działa przed efektami „X nie obniża HP poniżej 1” z Tożsamości i pasywnych E.G.O

77. [AI · desc] - 패닉\n- 턴 시작 시 취약 1, 화상 5 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=LCEFireFly_Panic].desc
   EN: - Panic\n- Turn Start: Gain 1 Fragile and 5 Burn
   PL: - Panika\n- Na początku tury zyskuje 1 Wrażliwości i 5 Oparzenia

78. [AI · desc] - 기본 공격 레벨 10 증가\n- 기본 방어 레벨 10 증가\n- 턴 종료 시, 화상 4 얻음. 정신력 5 소모
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly_Over].desc
   EN: - Base Offense Level +10\n- Base Defense Level +10\n- Turn End: Gain 4 Burn and lose 5 SP
   PL: - Podstawowy Poziom Ataku +10\n- Podstawowy Poziom Obrony +10\n- Koniec tury: zyskuje 4 Oparzenia i traci 5 Poczytalności

79. [AI · desc] 검의 상태에 따라 특정 스킬을 사용할 수 있다.\n턴 시작 시 모든 캐릭터에게 화상 5 부여, 화상 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].desc
   EN: Unlocks access to certain Skills based on the state of the sword.\nTurn Start: Inflict 5 Burn and +2 Burn Count against all units
   PL: Otwiera dostęp do określonych Umiejętności zależnie od stanu miecza.\nNa początku tury nakłada 5 Oparzenia i +2 Licznika Oparzenia na wszystkie postacie

80. [AI · desc] - 사기 저하\n- 턴 시작 시, 화상 5, 출혈 5 얻음\n- 수감자 료슈에게 받는 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_LowMorale].desc
   EN: - Low Morale\n- Turn Start: Gain 5 Burn and 5 Bleed\n- Take +10% damage from Sinner Ryōshū
   PL: - Niskie Morale\n- Na początku tury zyskuje 5 Oparzenia i 5 Krwawienia\n- Otrzymuje +10% obrażeń od Grzesznika Ryōshū

81. [AI · desc] - 패닉\n- 턴 시작 시, 화상 5, 화상 횟수 3, 출혈 5, 출혈 횟수 3 얻음\n- 수감자 료슈에게 받는 피해량 +20%
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_Panic].desc
   EN: - Panic\n- Turn Start: Gain 5 Burn, +3 Burn Count, 5 Bleed, and +3 Bleed Count\n- Take +20% damage from Sinner Ryōshū
   PL: - Panika\n- Na początku tury: 5 Oparzenia, 3 Licznika Oparzenia, 5 Krwawienia i 3 Licznika Krwawienia\n- Otrzymuje +20% obrażeń od Grzesznika Ryōshū

82. [AI · desc] - 최댓값: 3\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].desc
   EN: - Max Stack: 3\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. stosów: 3\n- Znika na koniec tury\n- Zadaje +10% obrażeń Uderzenia i Zazdrości

83. [AI · desc] - 최댓값: 2\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].desc
   EN: - Max Stack: 2\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. stosów: 2\n- Znika na koniec tury\n- Zadaje +10% obrażeń Uderzenia i Zazdrości

84. [AI · desc] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음, 호흡 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].desc
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise and +2 Poise Count
   PL: - Zadaje obrażenia Uderzenia\n- Przy trafieniu bez Roztrzaskania zyskuje 2 Oddechu i +2 Licznika Oddechu

85. [AI · desc] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet].desc
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise
   PL: - Zadaje obrażenia Uderzenia\n- Przy trafieniu bez Roztrzaskania zyskuje 2 Oddechu

86. [AI · desc] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여, 침잠 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].desc
   EN: - Deals Pierce damage\n- On Hit without Cracking, inflict 2 Sinking and +2 Sinking Count
   PL: - Zadaje obrażenia Przebicia\n- Przy trafieniu bez Roztrzaskania nakłada 2 Zatonięcia i +2 Licznika Zatonięcia

87. [AI · desc] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto].desc
   EN: - Deals Pierce damage\n- On Hit Without Cracking, inflict 2 Sinking
   PL: - Zadaje obrażenia Przebicia\n- Przy trafieniu bez Roztrzaskania nakłada 2 Zatonięcia

88. [AI · desc] - 관통 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 다음 턴까지 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].desc
   EN: - Deals Pierce damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down until next turn (2 times per turn)
   PL: - Zadaje obrażenia Przebicia\n- Ta Moneta zadaje +7,5% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Spadek Poziomu Obrony do następnej tury (2 razy na turę)

89. [AI · desc] - 관통 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 다음 턴에 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier].desc
   EN: - Deals Pierce damage\n- This Coin deals +5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down next turn (2 times per turn)
   PL: - Zadaje obrażenia Przebicia\n- Ta Moneta zadaje +5% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Spadek Poziomu Obrony w następnej turze (2 razy na turę)

90. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 5만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].desc
   EN: - Deals Blunt damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 5
   PL: - Zadaje obrażenia Uderzenia\n- Ta Moneta zadaje +7,5% obrażeń\n- Przy trafieniu bez Roztrzaskania podnosi Próg Przełamania celu o 5

91. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 3만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].desc
   EN: - Deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Zadaje obrażenia Uderzenia\n- Ta Moneta zadaje +5% obrażeń\n- Przy trafieniu bez Roztrzaskania podnosi Próg Przełamania celu o 3

92. [AI · desc] - 관통 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 관통 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].desc
   EN: - Deals Pierce damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia Przebicia\n- Ta Moneta zadaje +15% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Wrażliwość na Przebicie do następnej tury (2 razy na turę)

93. [AI · desc] - 관통 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 관통 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance].desc
   EN: - Deals Pierce damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility (2 times per turn)
   PL: - Zadaje obrażenia Przebicia\n- Ta Moneta zadaje +10% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Wrażliwość na Przebicie (2 razy na turę)

94. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 타격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].desc
   EN: - Deals Blunt damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia Uderzenia\n- Ta Moneta zadaje +15% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Wrażliwość na Uderzenie do następnej tury (2 razy na turę)

95. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 타격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain].desc
   EN: - Deals Blunt damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility (2 times per turn)
   PL: - Zadaje obrażenia Uderzenia\n- Ta Moneta zadaje +10% obrażeń\n- Przy trafieniu bez Roztrzaskania nakłada 1 Wrażliwość na Uderzenie (2 razy na turę)

96. [AI · desc] - 최댓값: 1\n- 턴 종료시 소멸\n- 화상으로 받는 피해 1.2배 (소수점 버림, 특수 화상 제외)\n- 이상의 분노 속성과 우울 속성 기본 공격 스킬로 받는 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].desc
   EN: - Max Stack: 1\n- Expires at Turn End\n- Take x1.2 damage from Burn (rounded down; except Unique Burn)\n- Take +10% damage from Yi Sang's Wrath and Gloom Base Attack Skills
   PL: - Maks. stosów: 1\n- Znika na koniec tury\n- Otrzymuje x1,2 obrażeń od Oparzenia (zaokrąglone w dół; poza Specjalnym Oparzeniem)\n- Otrzymuje +10% obrażeń od podstawowych ataków Yisanga z Gniewu i Przygnębienia

97. [AI · desc] - 최댓값 : 10\n- 자신의 공격 적중시 수치에 따라 아래 효과 적용\n  · (해당 코인 최종 피해량 / 10)만큼 참격 피해 (수치만큼 발동)\n  · 2 이상 : 화상 1 부여\n  · 3 이상 : 출혈 1 부여\n  · 4 이상 : 다음 턴에 속박 1 부여\n  · 5 이상 : 독 1 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=TimeEntangleUnstable].desc
   EN: - Max Stack: 10\n- On Hit, activate the following effects based on Stack:\n  · Deal Slash damage equal to (final damage of the Coin / 10) (activates (# of Stack) times)\n  · 2+: Inflict 1 Burn\n  · 3+: Inflict 1 Bleed\n  · 4+: Inflict 1 Bind next turn\n  · 5+: Inflict 1 Poison
   PL: - Maks. stosów: 10\n- Przy trafieniu działają następujące efekty zależnie od stosów:\n  · Zadaje obrażenia Cięcia równe (ostateczne obrażenia Monety / 10) (działa tyle razy, ile stosów)\n  · 2+: nakłada 1 Oparzenie\n  · 3+: nakłada 1 Krwawienie\n  · 4+: nakłada 1 Spętanie w następnej turze\n  · 5+: nakłada 1 Zatrucia

98. [AI · desc] - 최댓값: 3\n- 피격 시 피해량을 수치 당 30% 추가로 받음 (최대 90%)\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.5배로 받음. (소수점 버림)\n- 최대 수치에 도달했다면 턴 종료시 전부 소모되고 다음 턴 강제 흐트러짐
   źródło: Bufs-cultivation.json :: dataList[id=ConcussionWei].desc
   EN: - Max Stack: 3\n- When hit, take +30% damage for every Stack (max 90%)\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.5 (rounded down)\n- At max Stack, consume all of it at Turn End and enter forced Stagger state next turn
   PL: - Maks. stosów: 3\n- Przy trafieniu otrzymuje +30% obrażeń za każdy stos (maks. 90%)\n- Podczas tego efektu otrzymuje x1,5 podniesienia Progu Przełamania od Wyładowania Drżenia i obrażeń Rozerwania (zaokrąglone w dół)\n- Przy Maks. stosów zużywa je wszystkie na koniec tury i przechodzi w wymuszone Przełamanie w następnej turze

99. [AI · desc] - 최댓값: 3\n- 턴 종료 시 다음 턴에 신속 2, 방어 레벨 증가를 (수치 x 2)만큼 얻음\n- 스킬 적중시 진동 위력을 수치만큼 추가로 부여 (턴 당 최대 6)
   źródło: Bufs-cultivation.json :: dataList[id=LegStrengthHorse].desc
   EN: - Max Stack: 3\n- Turn End: gain 2 Haste and (Stack x 2) Defense Level Up next turn\n- On Hit with a Skill, inflict additional Tremor Potency equal to Stack (max 6 per turn)
   PL: - Maks. stosów: 3\n- Na koniec tury zyskuje 2 Pośpiechu i (stosy x 2) Wzrost Poziomu Obrony w następnej turze\n- Umiejętności nakładają dodatkowo Siłę Drżenia równą stosom przy trafieniu (maks. 6 na turę)

100. [AI · flavor] 잘못된 대상에게 진동 폭발을 입힘으로 생긴 반동이다.
   źródło: Bufs-cultivation.json :: dataList[id=ReboundWei].flavor
   EN: Triggered Tremor Burst against the wrong target. Every action has an equal and opposite reaction, after all.
   PL: To odrzut po wywołaniu Wyładowania Drżenia na niewłaściwym celu. Każde działanie ma równą i przeciwną reakcję.

101. [AI · desc] - 최댓값: 10\n- 진동 폭발로 인한 흐트러짐 손상을 2배로 받음.\n- 턴 종료 시 1 감소
   źródło: Bufs-cultivation.json :: dataList[id=SweptAwayWei].desc
   EN: - Max Stack: 10\n- Double the amount of Stagger Threshold raised on this unit due to Tremor Burst\n- Reduced by 1 at Turn End
   PL: - Maks. stosów: 10\n- Podwaja podniesienie Progu Przełamania od Wyładowania Drżenia\n- Na koniec tury maleje o 1

102. [AI · flavor] S사가 있는 19구의 산에는 온갖 짐승이 산다.\n그중에서도 곰은 그 덩치와 힘이 절벽에서 굴러오는 바위와 같아, 첫 합에서 밀리지 않고 일격에 베어내야 한다.
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipOne].flavor
   EN: The mountains of S Corp.'s District 19 are home to all manner of beasts.\nAmongst them, the bear, in particular, boasts strength and force akin to boulders falling from the cliff in a landslide. Giving ground to the creature's charge is ill-advised—one must aim to hew it down with the first slash of the blade.
   PL: W górach Dystryktu 19 S Corp. żyją rozmaite bestie.\nSpośród nich niedźwiedź ma siłę i potęgę skał toczących się z urwiska — nie wolno dać się odepchnąć w pierwszym Starciu; trzeba ściąć go jednym ciosem.

103. [AI · flavor] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraDTwo].flavor
   EN: "Now this one's got G Corp.'s Singularity baked in—the Sphere! Here's how it works: You float up, pop the switch midair, and crush down with the weight of the gravity. Land a solid hit, and it's gonna be... brutal."
   PL: „Ten ma w sobie osobliwość G Corp. — Kulę! Działa tak: wzlatujesz, wciskasz przełącznik w powietrzu i dociskasz ciężarem grawitacji. Jak trafi porządnie, to boli... brutalnie.”

104. [AI · desc] - 최댓값 : 10\n- 턴 시작 시 속박 수치 2당, 공격 레벨 감소 1 얻음 (최대 3)\n- 턴 시작 시 수치 만큼 출혈 얻음\n- 진동 폭발 시 수치 만큼 출혈 횟수 증가 (턴당 1회)\n- 턴 종료 시 수치 만큼 다음 턴에 속박을 얻고 (최대 6), 수치 1 감소
   źródło: Bufs-exme.json :: dataList[id=LensmanNail].desc
   EN: - Max Stack: 10\n- Turn Start: Gain 1 Offense Level Down for every 2 Bind (max 3)\n- Turn Start: Gain Bleed equal to Stack\n- On Tremor Burst, gain Bleed Count equal to Stack (once per turn)\n- Turn End: Gain Bind equal to Stack next turn (max 6), then lose 1 Stack
   PL: - Maks. stosów: 10\n- Na początku tury zyskuje 1 Spadek Poziomu Ataku za każde 2 Spętań (maks. 3)\n- Na początku tury zyskuje Krwawienie równe stosom\n- Przy Wyładowaniu Drżenia zyskuje Licznik Krwawienia równy stosom (1 raz na turę)\n- Na koniec tury zyskuje Spętań równych stosom w następnej turze (maks. 6), a wartość maleje o 1

105. [AI · desc] 모든 내성이 보통 상태가 됨\n스킬로 받는 화상, 출혈, 진동, 파열의 위력을 2배로 받음
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_Panic].desc ; dataList[id=DOQ_Panic].summary
   EN: All Resistances change to 'Normal'\nDouble the amount of Burn, Bleed, Tremor, and Rupture Potency gained due to Skill effects
   PL: Wszystkie odporności zmieniają się na Zwykłą\nPodwaja Siłę Oparzenia, Krwawienia, Drżenia i Rozerwania otrzymywaną przez Umiejętności

106. [AI · desc] - 최댓값 : 10\n- 진동 폭발 피격 시 5 감소 (스킬당 1회)\n- 나태 속성 스킬 피격 시 1 감소 (스킬당 1회)\n- 나태 속성이 아닌 스킬에 받는 피해량 -100%\n- 흐트러짐 상태가 되지 않음
   źródło: Bufs-schema.json :: dataList[id=ElectricPolePower].desc
   EN: - Max Stack: 10\n- When hit by Tremor Burst, lose 5 Stacks (once per Skill)\n- When hit by Sloth Skills, lose 1 Stack (once per Skill)\n- Take -100% damage from non-Sloth Skills\n- Cannot become Staggered
   PL: - Maks. stosów: 10\n- Przy trafieniu Wyładowaniem Drżenia traci 5 stosów (raz na Umiejętność)\n- Przy trafieniu Umiejętnościami Lenistwa traci 1 stos (raz na Umiejętność)\n- Otrzymuje -100% obrażeń od Umiejętności poza Lenistwem\n- Nie może zostać przełamany

107. [AI · desc] - 자신에게 신속이 있을 때, 자신의 기본 스킬로 얻는 자신의 진동 횟수 +1\n- 자신의 속도가 대상보다 빠르면, 피해량 (대상과의 속도 차이 x 3)% (최대 15%)
   źródło: Bufs-tkt-re.json :: dataList[id=OutisNoHat].desc
   EN: - If this unit has Haste, gain +1 more Tremor Count from its Base Skills\n- If this unit's Speed is faster than the target's, deal +(Speed difference x 3)% damage (max 15%)
   PL: - Jeżeli ma Pośpiech, podstawowe Umiejętności zyskują +1 więcej Licznika Drżenia\n- Jeżeli Szybkość jest większa niż celu, zadaje +(różnica Szybkości x 3)% obrażeń (maks. 15%)

108. [AI · desc] - 얽힘시키는 진동 효과와 대상의 진동 계열을 진동 - 중첩으로 합침.\n- 얽힘 시 기존 진동의 위력, 횟수가 유지됨.\n- 진동 - 중첩에 진폭 변환 발동 시 변환시키려는 진동 효과가 얽힘으로 적용됨.\n- 턴 종료시, 진동으로 변환됨
   źródło: Bufs-tkt.json :: dataList[id=FusionVibration].desc
   EN: - Fuses the effects of the Tremor type added by Amplitude Entanglement and the Tremor type currently on target together under Tremor - Superposition.\n- Potency and Count values do not change over Entanglement.\n- When triggering Amplitude Conversion on Tremor - Superposition, it activates as Amplitude Entanglement instead.\n- Turn End: converted into base Tremor.
   PL: - Scala efekt Drżenia dodawany przez Splątanie Amplitudy z typem Drżenia na celu w Drżenie - Superpozycja.\n- Podczas Splątania Siła i Licznik obecnego Drżenia zostają zachowane.\n- Przy wywołaniu Konwersji Amplitudy na Drżeniu - Superpozycji efekt Drżenia zadziała jako Splątanie Amplitudy.\n- Na koniec tury zamienia się w zwykłe Drżenie

109. [AI · name] T사 특별 수사관 배지
   źródło: Bufs-tkt.json :: dataList[id=TcorpSpecialInvestigator].name
   EN: T Corp. Special Investigator Badge
   PL: Odznaka Specjalnego Śledczego T Corp.

110. [AI · desc] - 자신의 속도 5 증가\n- 자신의 스킬이 강화됨.\n- 취약 1을 얻고, 진동 폭발, 스킬, 코인 효과로 받는 흐트러짐 손상이 50% 증가함.
   źródło: Bufs-tkt.json :: dataList[id=TimeAcceleration].desc
   EN: - Gain 5 Speed\n- Enhances this unit's Skills.\n- Gain 1 Fragile; when Tremor Burst, Skill or Coin effect raises this unit's Stagger Threshold, it raises it by +50% more.
   PL: - Zyskuje 5 Szybkości\n- Wzmacnia Umiejętności tej jednostki.\n- Zyskuje 1 Wrażliwości; podniesienie Progu Przełamania przez Wyładowanie Drżenia, Umiejętności lub efekty Monet rośnie o 50%

111. [AI · name] T사의 시간 대여
   źródło: Bufs-tkt.json :: dataList[id=TimeRentalTwo].name
   EN: T Corp. Borrowed Time
   PL: Pożyczony czas T Corp.

112. [AI · desc] 수치만큼 자신의 속도 최저 기본값과 최고 기본값이 증가\n진동 위력, 횟수를 부여하거나, 진동 폭발 효과를 보유한 스킬의 기본 위력 +(수치), 적에게 가하는 피해량 +(수치 X 10)%, 적에게 진동 폭발로 가하는 흐트러짐 손상 (수치 X 10)% 증가 (E.G.O 스킬 포함)\n턴 종료 시 1 감소\n수치가 1이면, 0이 되지 않고 스테이지동안 유지됨
   źródło: Bufs-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].desc
   EN: This unit gains base Min and Max Speed by Stack\nSkills that inflict Tremor Potency, Count, or trigger Tremor Burst: gain Base Power +(Stack), deal +(Stack x 10)% damage against enemies, and when raising Stagger Thresholds via Tremor Burst, increase the amount raised by (Stack x 10)% (including E.G.O Skills)\nReduced by 1 at Turn End\nAt 1 Stack, the Stack does not drop below 0, and is maintained through the Encounter.
   PL: Zyskuje bazowe Min. i Maks. Szybkość równe stosom\nUmiejętności nakładające Siłę lub Licznik Drżenia albo wywołujące Wyładowanie Drżenia zyskują Moc Bazową +(stosy), zadają +(stosy x 10)% obrażeń wrogom, a podniesienie Progu Przełamania przez Wyładowanie Drżenia rośnie o (stosy x 10)% (w tym Umiejętności E.G.O)\nNa koniec tury maleje o 1\nPrzy 1 stosie wartość nie spada do 0 i utrzymuje się przez całą walkę

113. [AI · desc] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].desc
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- For {1} Turns: When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}.\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Moc Starcia maleje o 1 za każde 10 Mocy Drżenia (maks. 3)\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}\n- Na koniec tury Licznik maleje o 1\n- (Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Drżenia)

114. [AI · name] 진동 - 사슬
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].name
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch

115. [AI · summary] 진동 위력 10 당 합 위력 1 감소\n{0}만큼 흐트러짐 손상
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].summary
   EN: Lose 1 Clash Power for every 10 Tremor Potency on self\nRaise Stagger Threshold by {0}
   PL: Moc Starcia maleje o 1 za każde 10 Mocy Drżenia\nPróg Przełamania rośnie o {0}

116. [AI · desc] - 턴 종료 시 (아군 전체의 진동 횟수의 합 / 살아있는 아군 수)만큼 다음 턴에 공격 레벨 증가를 얻음 (최대 5)\n- {1}턴 동안 진동 폭발 스킬로 피격 시, {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationDistribution].desc
   EN: - Turn End: Gain ((sum of all allies' Tremor Count) / (# of surviving allies)) Offense Level Up next turn (max 5)\n- For {1} turns, when hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Na koniec tury zyskuje w następnej turze Wzrost Poziomu Ataku w ilości (suma Liczników Drżenia wszystkich sojuszników / liczba żyjących sojuszników) (maks. 5)\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}\n- Na koniec tury Licznik maleje o 1\n- (Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Drżenia)

117. [AI · name] 진동 - 분배
   źródło: Bufs-tkt.json :: dataList[id=VibrationDistribution].name
   EN: Tremor - Distribution
   PL: Drżenie - Dystrybucja

118. [AI · desc] - 진폭 얽힘을 통해 얻을 수 얻을 수 있음.\n- 진폭 변환시 진동 - 중첩에 해당 특수 진동이 추가됨.
   źródło: Bufs-tkt.json :: dataList[id=VibrationNesting].desc
   EN: - Gained through Amplitude Entanglement\n- When triggering Amplitude Conversion, add the effects of the resulting Tremor type to the list of active Tremor effects under Tremor - Superposition.
   PL: - Zdobywany przez Splątanie Amplitudy\n- Przy wywołaniu Konwersji Amplitudy do listy aktywnych efektów Drżenia w Drżeniu - Superpozycji dołącza wynikowy Specjalne Drżenie

119. [AI · name] 진동 - 중첩
   źródło: Bufs-tkt.json :: dataList[id=VibrationNesting].name
   EN: Tremor - Superposition
   PL: Drżenie - Superpozycja

120. [AI · desc] - 사기 저하\n취약 1 얻음. 피격시, 자신의 진동 횟수 1 증가. (최대 3회)
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_LowMorale].desc
   EN: - Low Morale\nGain 1 Fragile. Gain 1 Tremor Count when hit. (3 times max)
   PL: - Niskie Morale\nZyskuje 1 Wrażliwości. Przy trafieniu zyskuje 1 Licznika Drżenia. (maks. 3 razy)

121. [AI · desc] - 패닉\n취약 2 얻음. 피격 시, 자신의 진동 횟수 2 증가. (최대 3회)
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_Panic].desc
   EN: - Panic\nGain 2 Fragile. Gain 2 Tremor Count when hit. (3 times max)
   PL: - Panika\nZyskuje 2 Wrażliwości. Przy trafieniu zyskuje 2 Licznika Drżenia. (maks. 3 razy)

122. [AI · flavor] “흑수, R사 혹은 다른 짐승을 이용한 무언가들과 야수파가 무엇이 다른가 싶을 수 있죠.”\n\n“흑수가 짐승을 몸에 박아 넣은 것이라면, 야수파는 덧씌워 입는 작품으로 표현해내는 것.”
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMask].flavor
   EN: "One might ask: What even distinguishes les Fauves from factions such as Heishous, R Corp. Packs, and more that incorporate beasts into their identities?"\n\n"A reasonable query, of that there is no doubt; to that I say we are distinguished by the transcendence of beastliness into artistic costumery, while the Heishous have mindlessly jammed it into their anatomies, disregarding their aesthetic qualities."
   PL: „Można pytać: co odróżnia les Fauves od frakcji takich jak Heishou, stada R Corp. i innych, które wplatają bestie w swoją tożsamość?”\n\n„Słuszne pytanie; odpowiem tak: my przemieniamy dzikość w dzieło sztuki nakładane na siebie, podczas gdy Heishou bezmyślnie wpisują je we własne ciała, nie dbając o walory estetyczne.”

123. [AI · desc] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: Bufs-twth.json :: dataList[id=HeatingWireOnSpiderTwo].desc
   EN: On Hit with Thermal Blade Skill Coins: Additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą Umiejętności Ostrzy Termicznych dodatkowo nadaje Oparzenie (Moc i Licznik) w wysokości nadawanego Krwawienia (Moc i Licznik)

124. [AI · desc] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].desc ; dataList[id=DawnOfficeStigmaSThree].desc ; dataList[id=DawnOfficeStigmaSTwo].desc
   EN: - Max Stack: 30\n- Turn Start: Gain 1 Burn for every 5 Stacks\n- Turn Start: Gain +1 Burn Count for every 10 Stacks\n- At 10+ Stacks, inflict +1 more Burn Potency using Base Skills against the enemy\n- At 20+ Stacks, inflict +1 more Burn Count using Base Skills against the enemy
   PL: - Maks. stosów: 30\n- Na początku tury zyskuje 1 Oparzenie za każde 5 stosów\n- Na początku tury zyskuje +1 Licznika Oparzenia za każde 10 stosów\n- Od 10 stosów podstawowe Umiejętności nadają wrogom +1 więcej Mocy Oparzenia\n- Od 20 stosów podstawowe Umiejętności nadają wrogom +1 więcej Licznika Oparzenia

125. [AI · desc] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].desc ; dataList[id=DawnOfficeStigmaYThree].desc ; dataList[id=DawnOfficeStigmaYTwo].desc
   EN: - Max Stack: 30\n- On Hit using Base Skills, gain 3 Stacks\n · If the said Skill is Skill 1 used via the "Dawn Office - Seonbae" Passive, gain 1 more Stack\n · If target has Burn, gain 1 more Stack\n- Turn End: At more than 20 Stacks, gain (excess Stack / 2) Burn next turn (rounded down)\n · At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks. stosów: 30\n- Przy trafieniu podstawową Umiejętnością zyskuje 3 stosy\n · Jeśli to Umiejętność 1 użyta przez pasyw „Biuro Jutrzenka - Starszy kolega”, dodatkowo +1 stos\n · Jeśli cel ma Oparzenie, dodatkowo +1 stos\n- Na koniec tury, powyżej 20 stosów, w następnej turze otrzymuje Oparzenie równe połowie nadwyżki (zaokrąglone w dół)\n · Przy 30 stosach zamiast tego otrzymuje 5 Oparzenia i +2 Licznika Oparzenia

126. [AI · desc] - 사기 저하\n- 화상이 있는 적에게 가하는 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_LowMorale].desc
   EN: - Low Morale\n- Deal -5% damage to enemies that have Burn\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Spadek Moralu\n- Zadaje -5% obrażeń wrogom z Oparzeniem\n- +5% do Progu Przełamania podnoszonego wrogom z Drżeniem

127. [AI · desc] - 패닉\n- 화상이 있는 적에게 가하는 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_Panic].desc
   EN: - Panic\n- Deal -10% damage to enemies that have Burn\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Zadaje -10% obrażeń wrogom z Oparzeniem\n- +10% do Progu Przełamania podnoszonego wrogom z Drżeniem

128. [AI · desc] - 최댓값 : 30\n- 최종 위력 +1\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 19가 될 때까지 19 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 19면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelOne].desc
   EN: - Max Stack: 30\n- Final Power +1\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 19 Stacks until all allies are at 19 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 19 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: - Maks. stosów: 30\n- Moc Końcowa +1\n- Otrzymuje -75% obrażeń od efektów Oparzenia (zaokrąglone w dół)\n- Nie rośnie powyżej 19 stosów, dopóki wszyscy sojusznicy nie osiągną 19 stosów Poziomu Emocji\n- +3 stosy po wygranym Starciu, trafieniu awersem monety i zabiciu wroga\n- +1 stos po przegranej w Starciu, trafieniu rewersem monety i śmierci sojusznika\n- Na koniec tury, jeśli wszyscy sojusznicy mają 19 stosów Poziomu Emocji, zyskuje +1 stos i przechodzi do kolejnego etapu emocji\n\n[Efekt wyznaczonego Bibliotekarza]\n- Popiół: przy trafieniu nadaje atakującemu 1–3 Oparzenia, a z 40% szansą zyskuje na następną turę zdolność „Przy trafieniu Umiejętnością nadaje 1 Oparzenie” (bez kumulowania)

129. [AI · desc] - 최댓값 : 30\n- 최종 위력 +3\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)\n- 식탐 : 자신의 공격 대상이 이번 턴에 피해를 받았다면, 적중 시 피해량이 1-3 증가하고, 체력을 2-5 회복함
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelThree].desc
   EN: - Max Stack: 30\n- Final Power +3\n- Take -75% damage from Burn effects (rounded down)\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)\n- Gluttony: If this unit's attack target has taken damage this turn, deal 1-3 additional damage On Hit and heal 2-5 HP
   PL: - Maks. stosów: 30\n- Moc Końcowa +3\n- Otrzymuje -75% obrażeń od efektów Oparzenia (zaokrąglone w dół)\n\n[Efekt wyznaczonego Bibliotekarza]\n- Popiół: przy trafieniu nadaje atakującemu 1–3 Oparzenia, a z 40% szansą zyskuje na następną turę zdolność „Przy trafieniu Umiejętnością nadaje 1 Oparzenie” (bez kumulowania)\n- Tęskny Uścisk Dawnych Dni: po wygranym Starciu 20% szans na wywołanie Wybuchu Drżenia u celu; szansa rośnie z każdym Starciem z tym samym celem (2% na Starcie, maks. 50%)\n- Łakomstwo: jeśli cel ataku tej jednostki otrzymał w tej turze obrażenia, przy trafieniu zadaje 1–3 dodatkowych obrażeń i odzyskuje 2–5 HP

130. [AI · desc] - 최댓값 : 30\n- 최종 위력 +2\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 29가 될 때까지 29 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 29면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelTwo].desc
   EN: - Max Stack: 30\n- Final Power +2\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 29 Stacks until all allies are at 29 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 29 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: - Maks. stosów: 30\n- Moc Końcowa +2\n- Otrzymuje -75% obrażeń od efektów Oparzenia (zaokrąglone w dół)\n- Nie rośnie powyżej 29 stosów, dopóki wszyscy sojusznicy nie osiągną 29 stosów Poziomu Emocji\n- +3 stosy po wygranym Starciu, trafieniu awersem monety i zabiciu wroga\n- +1 stos po przegranej w Starciu, trafieniu rewersem monety i śmierci sojusznika\n- Na koniec tury, jeśli wszyscy sojusznicy mają 29 stosów Poziomu Emocji, zyskuje +1 stos i przechodzi do kolejnego etapu emocji\n\n[Efekt wyznaczonego Bibliotekarza]\n- Popiół: przy trafieniu nadaje atakującemu 1–3 Oparzenia, a z 40% szansą zyskuje na następną turę zdolność „Przy trafieniu Umiejętnością nadaje 1 Oparzenie” (bez kumulowania)\n- Tęskny Uścisk Dawnych Dni: po wygranym Starciu 20% szans na wywołanie Wybuchu Drżenia u celu; szansa rośnie z każdym Starciem z tym samym celem (2% na Starcie, maks. 50%)

131. [AI · desc] - 최댓값 : 30\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 9가 될 때까지 9 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 9면, 1 추가로 얻고 감정 단계 증가
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelZero].desc
   EN: - Max Stack: 30\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 9 Stacks until all allies are at 9 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 9 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage
   PL: - Maks. stosów: 30\n- Otrzymuje -75% obrażeń od efektów Oparzenia (zaokrąglone w dół)\n- Nie rośnie powyżej 9 stosów, dopóki wszyscy sojusznicy nie osiągną 9 stosów Poziomu Emocji\n- +3 stosy po wygranym Starciu, trafieniu awersem monety i zabiciu wroga\n- +1 stos po przegranej w Starciu, trafieniu rewersem monety i śmierci sojusznika\n- Na koniec tury, jeśli wszyscy sojusznicy mają 9 stosów Poziomu Emocji, zyskuje +1 stos i przechodzi do kolejnego etapu emocji

132. [AI · desc] 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: Bufs-walpu10.json :: dataList[id=HistoryAshes].desc
   EN: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: Przy trafieniu nadaje atakującemu 1–3 Oparzenia, a z 40% szansą zyskuje na następną turę zdolność „Przy trafieniu Umiejętnością nadaje 1 Oparzenie” (bez kumulowania)

133. [AI · desc] 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: Bufs-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].desc
   EN: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: Po wygranym Starciu 20% szans na wywołanie Wybuchu Drżenia u celu; szansa rośnie z każdym Starciem z tym samym celem (2% na Starcie, maks. 50%)

134. [AI · desc] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n- 자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n- 관통 속성 스킬 사용시 피해량 +30%\n- 스킬 적중시 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 +1 (스킬당 2회)
   źródło: Bufs-walpu10.json :: dataList[id=PatronLibrarianofHistorysPage].desc
   EN: - Skill Slot +1, lose 1 use of Skill 1, gain 1 use of Skill 3\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted using Skills by +1 (including Unique Status Effects)\n- Increase the amount of Poise or Charge (including Unique Charge) gained from Skills by +1\n- Pierce Skills deal +30% damage On Use\n- On Hit using Skills, gain 1 random least-owned E.G.O resource (2 times per Skill)
   PL: - Sloty tej postaci: +1; liczba Umiejętności 1: -1; liczba Umiejętności 3: +1\n- Gdy Umiejętnościami nadaje Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, wartość nadania +1 (również szczególne stany)\n- Gdy Umiejętnościami zyskuje Oddech lub Ładunek (również szczególne ładowanie), wartość +1\n- Umiejętności Przebicia zadają +30% obrażeń przy użyciu\n- Przy trafieniu Umiejętnością zyskuje +1 losowego zasobu E.G.O, którego ma najmniej (2 na Umiejętność)

135. [AI · desc] - 자신의 스킬 종료 후 정신력 5 회복\n- 진동을 보유한 적에게 가하는 피해량 +20%\n- 턴 시작시 흐트러짐 상태면, 흐트러짐을 해제하고 해당 턴 동안 자신의 모든 내성을 1.5로 고정함
   źródło: Bufs-walpu10.json :: dataList[id=PhilipPower].desc
   EN: - At Skill End, heal 5 SP\n- Deal +20% damage to enemies that have Tremor\n- Turn Start: When Staggered, recover from Stagger; then, all Resist. on self are fixed to 1.5 for the turn
   PL: - Po zakończeniu Umiejętności odzyskuje 5 Poczytalności\n- Zadaje +20% obrażeń wrogom z Drżeniem\n- Na początku tury, jeśli jest przełamany, wychodzi z Przełamania, a wszystkie jego Odporności są przez tę turę ustalone na 1,5

136. [AI · desc] - 피격 시 공격자에게 화상 2 부여\n- 공격으로 받는 피해 5% 감소
   źródło: Bufs-walpu10.json :: dataList[id=PhilipShield].desc
   EN: - When hit, inflict 2 Burn on the attacker\n- Take -5% damage from Attack Skills
   PL: - Przy trafieniu nadaje atakującemu 2 Oparzenia\n- Otrzymuje -5% obrażeń od ataków

137. [AI · desc] 공격 적중시 대상에게 화상 2 부여
   źródło: Bufs-walpu10.json :: dataList[id=PhilipSword].desc
   EN: On Hit, inflict 2 Burn
   PL: Przy trafieniu nadaje celowi 2 Oparzenia

138. [AI · desc] - 최댓값 : 5\n- 수치 1당 화상 위력 최댓값 +10\n· 이 효과 감소 및 소멸 시, 초과되는 화상 위력은 소멸함\n- 수치 1당 화상 발동으로 받는 피해 +10%\n- 화상 발동 시 1 감소
   źródło: Bufs-walpu10.json :: dataList[id=PhilipWax].desc
   EN: - Max Stack: 5\n- Burn Potency Cap +10 for every Stack\n · When this effect expires or is reduced, the surplus Burn Potency expires\n- Take +10% damage from Burn activation for every Stack\n- When Burn activates, lose 1 Stack
   PL: - Maks. stosów: 5\n- Za każdy stos Maks. Moc Oparzenia +10\n · Gdy efekt maleje lub znika, nadwyżka Mocy Oparzenia znika\n- Za każdy stos otrzymuje +10% obrażeń przy aktywacji Oparzenia\n- Przy aktywacji Oparzenia traci 1 stos

139. [AI · desc] - 최대 체력 50% 증가\n- 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 공격 레벨 +3\n- 화상, 출혈, 진동, 파열, 침잠의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n- 출혈, 진동, 파열, 침잠으로 받는 피해량 -30%
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenHard].desc
   EN: - Max HP +50%\n- Remove the first Stagger Threshold\n- Offense Level +3\n- Max Potency cap for Burn, Bleed, Tremor, Rupture, Sinking: 30\n- Max Count cap for Burn, Bleed, Tremor, Rupture, Sinking: 10\n- Take -30% damage from Bleed, Tremor, Rupture, Sinking
   PL: - Maks. HP +50%\n- Usuwa pierwszy Próg Przełamania\n- Poziom Ataku +3\n- Maks. Mocy Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia: 30\n- Maks. Liczników Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia: 10\n- Otrzymuje -30% obrażeń od Krwawienia, Drżenia, Rozerwania i Zatonięcia

140. [AI · desc] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].desc ; dataList[id=WalpuTenWedgeMarkSilver].desc
   EN: - Max Stack: 5\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no "Wedge Office" enemies on the field, this effect expires
   PL: - Maks. stosów: 5\n- Na koniec tury zyskuje +1 Licznika Drżenia\n- Na początku tury, jeśli na polu nie ma wrogów z „Biura Klin”, efekt znika

141. [AI · desc] - 사기 저하\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_LowMorale].desc
   EN: - Low Morale\n- Gain 1 Fragile\n- Deal +10% damage to enemies that have Burn
   PL: - Spadek Moralu\n- Zyskuje 1 Wrażliwość\n- Zadaje +10% obrażeń wrogom z Oparzeniem

142. [AI · desc] - 패닉\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +25%
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_Panic].desc
   EN: - Low Morale\n- Gain 1 Fragile\n- Deal +25% damage to enemies that have Burn
   PL: - Panika\n- Zyskuje 1 Wrażliwość\n- Zadaje +25% obrażeń wrogom z Oparzeniem

143. [AI · desc] - 사기 저하\n- 크리티컬 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_LowMorale].desc
   EN: - Low Morale\n- Deal -5% damage on Critical hit\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Spadek Moralu\n- Zadaje -5% obrażeń krytycznych\n- +5% do Progu Przełamania podnoszonego wrogom z Drżeniem

144. [AI · desc] - 패닉\n- 크리티컬 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_Panic].desc
   EN: - Panic\n- Deal -10% damage on Critical Hit\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Zadaje -10% obrażeń krytycznych\n- +10% do Progu Przełamania podnoszonego wrogom z Drżeniem

145. [AI · desc] 해당 캐릭터의 슬롯 +1\n1스킬 수량 -1, 3스킬 수량 +1\n턴 시작 시 정신력 15 회복\n자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: Bufs-walpu4.json :: dataList[id=TrainTeamCaptain].desc
   EN: Skill Slot +1\nModify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\nTurn Start: heal 15 SP\nIncrease the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted by +1 (including 'Unique Status Effects')\nIncrease the amount of Poise or Charge(including 'Unique Charge') gained by +1\nOn Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: Sloty tej postaci: +1\nLiczba Umiejętności 1: -1, liczba Umiejętności 3: +1\nNa początku tury odzyskuje 15 Poczytalności\nGdy Umiejętnościami nadaje Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, wartość nadania +1 (również szczególne stany)\nGdy Umiejętnościami zyskuje Oddech lub Ładunek (również szczególne ładowanie), wartość +1\nPrzy zabiciu wroga: +2 zasobu E.G.O atrybutu zabijającej Umiejętności, +1 zasobu każdego pozostałego atrybutu

146. [AI · desc] - 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 이 효과를 받는 게 로보토미 E.G.O::눈물로 벼려낸 검 로쟈라면, 매 턴 시작시 관통 피해량 증가 1 얻음
   źródło: Bufs-walpu6.json :: dataList[id=BestWelfareTeamMember].desc
   EN: - When inflicting Burn, Bleed, Rupture, Sinking, and Tremor Potency with this unit's Skills, inflict +1 more of each (including 'Unique Status Effects')\n- Instead of Panicking or Corroding, reset this unit's SP to 0 next turn (once per Encounter)\n- If this effect is applied to Lobotomy E.G.O::The Sword Sharpened with Tears Rodion, gain 1 Pierce DMG Up at every Turn Start
   PL: - Gdy Umiejętnościami nadaje Moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, wartość nadania +1 (również szczególne stany)\n- Ignoruje Panikę i Korozję, a w następnej turze Poczytalność spada do 0 (1 na walkę)\n- Jeśli ten efekt działa na Lobotomy E.G.O::Miecz Ostrzony Łzami Rodion, na początku każdej tury zyskuje 1 Wzrost Obrażeń Przebicia

147. [AI · desc] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 자신이 스킬로 호흡 위력, 충전 횟수(특수 충전 포함)를 얻을 때, 획득값 +1\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 공격 가중치가 2 이상인 기본 스킬의 피해량 +30%\n- 적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: Bufs-walpu6.json :: dataList[id=CentralCommandTeamCaptain].desc
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +1 (including 'Unique Status Effects')\n- Increase the amount of Poise Potency or Charge Count(including 'Unique Charge') gained from Skills by +1\n- Instead of Panicking or Corroding, reset SP to 0 next turn (once per Encounter)\n- Base Attack Skills with 2+ Atk Weight deal +30% damage\n- On Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: - Sloty tej postaci: +1; liczba Umiejętności 1: -1; liczba Umiejętności 3: +1\n- Gdy Umiejętnościami nadaje Moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, wartość nadania +1 (również szczególne stany)\n- Gdy Umiejętnościami zyskuje Moc Oddechu lub Licznik Ładunku (również szczególne ładowanie), wartość +1\n- Ignoruje Panikę i Korozję, a w następnej turze Poczytalność spada do 0 (1 na walkę)\n- Podstawowe Umiejętności ataku o Wadze 2+ zadają +30% obrażeń\n- Przy zabiciu wroga: +2 zasobu E.G.O atrybutu zabijającej Umiejętności, +1 zasobu każdego pozostałego atrybutu

148. [AI · desc] - 최댓값: 2\n- 이 효과를 얻으면, 공격 위력 증가 1, 피해량 증가 1 얻음\n- 자신의 충전 횟수를 증가하거나 충전 횟수를 소모하는 공격 스킬의 최종 위력 +1, 피해량 +10%\n- 턴 종료 시 1 감소
   źródło: Bufs-walpu6.json :: dataList[id=MagicalGirlResponse].desc
   EN: - Max Stack: 2\n- When gaining this effect, gain 1 Attack Power Up and 1 Damage Up\n- This unit's Attack Skills that gain or consume Charge Count gain Final Power +1 and deal +10% damage\n- Reduced by 1 at Turn End
   PL: - Maks. stosów: 2\n- Przy uzyskaniu tego efektu zyskuje 1 Wzrost Mocy Ataku i 1 Wzrost Obrażeń\n- Podstawowe Umiejętności ataku, które zyskują lub zużywają Licznik Ładunku, zyskują Moc Końcową +1 i zadają +10% obrażeń\n- Na koniec tury maleje o 1

149. [AI · desc] - 위력 당 파열 위력 부여량 1 증가
   źródło: Bufs-walpu6.json :: dataList[id=PowerOfLoveAndJustice].desc
   EN: - For every Stack, inflict +1 more Rupture Potency
   PL: - Za każdą Moc nadaje +1 więcej Mocy Rozerwania

150. [AI · desc] - 횟수 최댓값: 20\n- 특수 충전\n- 소모 시 특정 스킬의 능력이 상승함. 횟수를 최대 20까지 얻을 수 있음. 턴 종료 시 횟수 1 감소\n(충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs-walpu6.json :: dataList[id=ThePowerOfLoveAndHate].desc
   EN: - Max Count: 20\n- Unique Charge\n- Resource used by certain skills for additional effects. Its Count can go up to 20. Count lowers by 1 at the end of each turn.\n(Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency/Count)\n\n<color=#1aece7>Total Count consumed: {2}</color>
   PL: - Maks. Licznika: 20\n- Szczególny Ładunek\n- Zużywane przez określone Umiejętności dla efektów dodatkowych. Licznik może osiągnąć 20. Na koniec tury Licznik maleje o 1\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Ładunku)\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

151. [AI · desc] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +2  (특수 상태이상 포함)\n- 탄환을 얻음 또는 소모하는 기본 스킬의 피해량 + 30%\n- 탄환을 얻음 또는 소모하는 기본 스킬 사용 시 자신을 포함하여, 정신력이 가장 낮은 아군 1명 정신력 10 회복\n- 적 처치시 다음 효과 발동\n· 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1\n· 다음 턴에 해당 적이 보유했던 화상, 출혈, 파열, 침잠, 진동의 위력과 횟수를 각각 모든 적에게 무작위로 부여. (최소 1)
   źródło: Bufs-walpu8.json :: dataList[id=BestWelfareTeamCaptain].desc
   EN: - Skill Slot +1\n  - Modify Skill pool: Gain 1 copy of Skill 3, but lose 1 copy of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +2 (including 'Unique Status Effects')\n- Base Skills that gain or spend Ammo deal +30% damage\n- On Use with Base Skills that gain or spend Ammo, heal 10 SP for 1 ally with the lowest SP (including this unit)\n- On Kill, activate the following:\n· E.G.O Resource +2 to the Affinity that killed the enemy; E.G.O Resource +1 to all Affinities\n· Next turn, inflict the remaining Burn, Bleed, Rupture, Sinking, and Tremor Potency and Count on the said enemy randomly between all enemies (min 1)
   PL: - Sloty tej postaci: +1; liczba Umiejętności 1: -1; liczba Umiejętności 3: +1\n- Gdy Umiejętnościami nadaje Moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, wartość nadania +2 (również szczególne stany)\n- Podstawowe Umiejętności, które zyskują lub zużywają Amunicję, zadają +30% obrażeń\n- Przy użyciu takich podstawowych Umiejętności leczy 10 Poczytalności u 1 sojusznika z najniższą Poczytalnością (wliczając siebie)\n- Przy zabiciu wroga:\n· +2 zasobu E.G.O atrybutu zabijającej Umiejętności, +1 zasobu każdego pozostałego atrybutu\n· W następnej turze losowo rozdziela pozostałą wrogu Moc i Licznik Oparzenia, Krwawienia, Rozerwania, Zatonięcia i Drżenia między wszystkich wrogów (min. 1)

152. [AI · desc] - 최댓값: 30\n- 수치 1당, 우울 속성 스킬로 피격 시 받는 피해량 +1% (최대 15%)\n- 수치 10당, 피격 시 침잠 횟수 1 증가 (턴당 2회)\n- 진동 폭발 시 (침잠 위력과 분홍 꽃잎 수치의 합/5)만큼 우울 피해\n- 턴 종료 시 1 감소
   źródło: Bufs-walpu8.json :: dataList[id=PinkPetals].desc
   EN: - Max Stack: 30\n- For every Stack, take +1% damage when hit by Gloom Skills (max 15%)\n- For every 10 Stack, gain +1 Sinking Count when hit (2 times per turn)\n- When Tremor Burst is triggered on this unit, take ((Sinking Potency + Pink Petals) / 5) Gloom damage\n- Turn End: Lose 1 Stack
   PL: - Maks. stosów: 30\n- Za każdy stos otrzymuje +1% obrażeń przy trafieniu Umiejętnościami Przygnębienia (maks. 15%)\n- Za każde 10 stosów zyskuje +1 Licznika Zatonięcia przy trafieniu (2 na turę)\n- Po wywołaniu Wybuchu Drżenia otrzymuje (Moc Zatonięcia + Różowe Płatki)/5 obrażeń Przygnębieniem\n- Na koniec tury maleje o 1

153. [AI · desc] - 자신의 화상 수치 3당, 피격시 받는 피해량 +1% (최대 20%)\n- 턴 종료 시 효과 소멸
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeeMark].desc
   EN: - For every 3 Burn on self, take +1% damage when hit (max 20%)\n- Expires at Turn End
   PL: - Za każde 3 Oparzenia na sobie otrzymuje +1% obrażeń przy trafieniu (maks. 20%)\n- Znika na koniec tury

154. [AI · desc] - 도발치 10 증가\n- 피격 시 대상에게 화상 3 부여
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeepheromone].desc
   EN: - Gain +10 Aggro\n- When hit, inflict 3 Burn on target
   PL: - Wartość Prowokacji +10\n- Przy trafieniu nadaje celowi 3 Oparzenia

155. [AI · desc] 화상에 피해를 입을 때, {0}0%만큼 피해량 감소 (최대 10)
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].desc
   EN: When taking damage from Burn, reduce the damage by {0}0% (Max 10)
   PL: Otrzymując obrażenia od Oparzenia, zmniejsza je o {0}0% (maks. 10)

156. [AI · name] 화상 저항
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].name
   EN: Burn Resistance
   PL: Odporność na Oparzenie

157. [AI · summary] 화상에 피해를 입을 때, {0}0%만큼 감소한 피해를 입는다.
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].summary
   EN: When taking damage from Burn, take {0}0% less damage
   PL: Otrzymując obrażenia od Oparzenia, otrzymuje {0}0% mniej obrażeń

158. [AI · desc] - 최댓값 : 30\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여  (환상체의 경우, 부위로 판정)\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: Bufs.json :: dataList[id=AlriuneEGOThey].desc
   EN: - Max Stack: 30\n- Gain 1 Stack if this unit takes Sinking damage\n- Upon Tremor Burst, apply 1~2 Faint Aroma on 3 other random allies (for Abnormalities, the Part)\n- At max Stack, gain 2 Tremor and trigger Tremor Burst on self; then, take Gloom damage equal to Sinking on self and lose all Faint Aroma. Cannot gain Faint Aroma for the rest of the turn.\n- If this unit is killed, inflict (remaining Faint Aroma on this unit / 2) Faint Aroma randomly between this unit's allies (rounded down)
   PL: - Maks.: 30\n- Przy otrzymaniu obrażeń Zatonięciem wartość rośnie o 1\n- Przy Wybuchu Drżenia nadaje 1-2 Pogłosów 3 losowym sojusznikom poza sobą (w przypadku Anomalii: częściom)\n- Przy maksymalnej wartości zyskuje 2 Drżenia i wywołuje Wybuch Drżenia, otrzymuje obrażenia Przygnębieniem równe własnemu Zatonięciu, po czym Pogłos znika. Do końca tury nie może zyskać Pogłosu\n- Po śmierci losowo rozdziela połowę swojego Pogłosu między sojuszników (zaokrąglona w dół)

159. [AI · desc] - 최댓값: 5\n- 대상에게 화상이 있으면, 수치당 분노 내성 +0.1 (이 효과로 분노 내성은 2.0 초과가 될 수 없음)\n- 턴 종료 시, 다음 턴에 속박을 수치만큼 얻음\n- 턴 종료 시 수치 반으로 감소 (소수점 버림)\n※ 이 효과는 갱신되지 않음
   źródło: Bufs.json :: dataList[id=BirdCage].desc
   EN: Max Stack: 5\nIf this unit has Burn, Wrath Resistance +0.1 for every Stack (cannot exceed 2.0 Wrath Resistance with this effect)\nTurn End: gain Bind equal to Stack next turn\nTurn End: halve Stack (rounded down)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: Maks.: 5\nJeśli jednostka ma Oparzenie, +0,1 Odporności na Gniew za każdą wartość (tym efektem Odporność nie przekroczy 2,0)\nNa koniec tury zyskuje w następnej turze Spętania równe wartości\nNa koniec tury wartość maleje o połowę (zaokrąglona w dół)\n※ Efekt nie ulega odnowieniu, dopóki jest aktywny

160. [AI · desc] - 최댓값 : 12\n- 턴 시작 시 (수치 / 4)만큼 자신의 충전 횟수 증가 (소수점 버림)\n- 턴 시작 시 수치 4당 공격 레벨 증가 1 얻음\n- 자신의 충전, 호흡을 얻거나 소모하는 스킬 피해량 +(수치)%
   źródło: Bufs.json :: dataList[id=BlackWingHole].desc
   EN: - Max Stack: 12\n- Turn Start: Gain (Stack / 4) Charge Count (rounded down)\n- Turn Start: Gain 1 Offense Level Up for every 4 Stacks\n- This unit's Skills that gain or consume Charge or Poise deal +(Stack)% damage
   PL: - Maks.: 12\n- Na początku tury zyskuje (wartość / 4) Liczników Ładunku (zaokrąglona w dół)\n- Na początku tury zyskuje 1 Wzrost Poziomu Ataku za każde 4 wartości\n- Umiejętności zyskujące lub zużywające Ładunek lub Oddech zadają +(wartość)% obrażeń

161. [AI · desc] - 최댓값 : 10\n- 피로 물든 손 1단계\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: Bufs.json :: dataList[id=BloodyHandGregFirst].desc
   EN: - Max Value: 10\n- Stage 1 Bloodied Hand\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 10\n- Ręka zbroczona krwią, etap 1\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozerwania i 1 Krwawienia

162. [AI · desc] - 최댓값 : 20\n- 피로 물든 손 2단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: Bufs.json :: dataList[id=BloodyHandGregSecond].desc
   EN: - Max Value: 20\n- Stage 2 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 20\n- Ręka zbroczona krwią, etap 2\n- Na początku tury za każde 10 stosów: 1 Wzrost Poziomu Ataku\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozerwania i 1 Krwawienia

163. [AI · desc] - 최댓값 : 30\n- 피로 물든 손 3단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: Bufs.json :: dataList[id=BloodyHandGregThird].desc
   EN: - Max Value: 30\n- Stage 3 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- On Hit with Base Skills: additionally inflict 1 Rupture and 1 Bleed\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks.: 30\n- Ręka zbroczona krwią, etap 3\n- Na początku tury za każde 10 stosów: 1 Wzrost Poziomu Ataku\n- Każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozerwania i 1 Krwawienia\n- Przy 10 lub więcej zamienia się w Rękę zbroczoną krwią II\n- Przy 20 lub więcej zamienia się w Rękę zbroczoną krwią III\n- Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu\n- Na etapie II zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku\n- Na etapie III zyskuje proporcjonalnie do stosów 1 Wzrost Poziomu Ataku, a każde trafienie Umiejętnością bazową dodatkowo nadaje 1 Rozerwania i 1 Krwawienia

164. [AI · desc] - 최댓값 : 10\n- 피어나는 가시 1단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: Bufs.json :: dataList[id=BloomingThornsRodionFirst].desc
   EN: - Max Value: 10\n- Stage 1 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 10\n- Kwitnące Ciernie, etap 1\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla osobowości Księżniczki La Manchalandy Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Mocy Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

165. [AI · desc] - 최댓값 : 20\n- 피어나는 가시 2단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: Bufs.json :: dataList[id=BloomingThornsRodionSecond].desc
   EN: - Max Value: 20\n- Stage 2 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 20\n- Kwitnące Ciernie, etap 2\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla osobowości Księżniczki La Manchalandy Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

166. [AI · desc] - 최댓값 : 30\n- 피어나는 가시 3단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: Bufs.json :: dataList[id=BloomingThornsRodionThird].desc
   EN: - Max Value: 30\n- Stage 3 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks.: 30\n- Kwitnące Ciernie, etap 3\n- Za każde 2 wartości: Poziom Obrony +1 (maks. 5)\n- Przy trafieniu nadaje atakującemu 1 Krwawienia, po czym wartość maleje o 1\n- [Tylko dla osobowości Księżniczki La Manchalandy Rodion]\n· Przy maksymalnej wartości zamienia się w następny etap\n· Efekty monet Umiejętności bazowych nadają o (obecny etap - 1) więcej Krwawienia i Rozerwania\n· Po zużyciu stosów, gdy ich brakuje, wraca do poprzedniego etapu

167. [AI · desc] - 공격 레벨 +2\n\n- 적에게 사용하는 기본 공격 스킬의 코인 시작 시, 자신의 충전 횟수 1을 소모하여 가하는 피해량 +5%\n· 출혈 위력 또는 횟수를 부여하는 스킬이면, 대신 가하는 피해량 +10% (특수 출혈 포함)\n· 전장에 뷔페가 1 이상이며, 자신의 충전 횟수가 최대가 아니면, 뷔페를 1 소모하여 자신의 충전 횟수 1 증가\n· 충전 횟수와 뷔페가 모두 없으면, 대신 자신의 최대 체력의 1%만큼 체력을 소모하여 효과 발동 (소수점 버림)\n(해당 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음. 체력이 1이어도 발동)\n\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=BuffetThirst].desc
   EN: - Offense Level +2\n\n- At Coin Start of a Base Attack Skill used against an enemy, consume 1 Charge Count to deal +5% damage\n · Skills that inflict Bleed Potency or Count deal +10% damage instead (including Unique Bleed)\n · At 1+ Buffet Value on the field, if this unit is not at max Charge Count, consume 1 Buffet to gain +1 Charge Count\n · If both Charge Count and Buffet are at 0, consume 1% HP on self instead to activate the effect (rounded down; damage dealt by this effect does not Stagger or reduce this unit's HP below 1; activates even at 1 HP)\n\n- Turn End: This effect expires
   PL: - Poziom Ataku +2\n\n- Na początku monety bazowej Umiejętności ataku użytej przeciw wrogowi zużywa 1 Licznik Ładunku, zadając +5% obrażeń\n· Jeśli Umiejętność nadaje Moc lub Licznik Krwawienia, zamiast tego zadaje +10% obrażeń (łącznie ze Szczególnym Krwawieniem)\n· Jeśli na polu jest 1 lub więcej Bufetu, a Licznik Ładunku nie jest maksymalny, zużywa 1 Bufetu, zyskując 1 Licznik Ładunku\n· Jeśli ani Liczników Ładunku, ani Bufetu nie ma, zamiast tego zużywa 1% własnego maks. HP, by aktywować efekt (zaokrąglona w dół; te obrażenia nie Przełamią ani nie obniżą HP poniżej 1; aktywuje się nawet przy 1 HP)\n\n- Znika na koniec tury

168. [AI · summary] 충전 횟수를 사용하여 가하는 피해량 증가
   źródło: Bufs.json :: dataList[id=BuffetThirst].summary
   EN: Consume Charge Count to deal more damage
   PL: Zużywa Liczniki Ładunku, by zadawać więcej obrażeń

169. [AI · desc] - 위력/횟수 최대값 : 100/4\n- 화상 위력, 횟수, 특수 화상을 부여하는 스킬로 피격 후 피격받은 스킬의 공격 종료 시, 위력 5 증가 (스킬당 1회)\n- 턴 종료 시, 횟수 1 증가\n- 횟수가 4이면, (위력 x 횟수 + 44)만큼 분노 피해를 받고 이 효과 소멸
   źródło: Bufs.json :: dataList[id=BurningMatch].desc
   EN: - Max Potency/Count cap: 100/4\n- When hit by Skills that inflict Burn Potency, Count, or Unique Burn: At Attack End of the said Skills, gain 5 Potency (once per Skill)\n- Turn End: Gain +1 Count\n- At 4 Count, take (Potency x Count + 44) Wrath damage; then, this effect expires
   PL: - Maks. Mocy/Licznika: 100/4\n- Po otrzymaniu trafienia Umiejętnością nadającą Moc, Licznik lub Szczególne Oparzenie, na zakończeniu ataku tej Umiejętności zyskuje 5 Mocy (raz na Umiejętność)\n- Na koniec tury zyskuje 1 Licznika\n- Przy 4 Liczników otrzymuje (Moc x Licznik + 44) obrażeń Gniewu, po czym ten efekt znika

170. [AI · desc] - 공격 레벨 +3, 방어 레벨 -3\n- 일방 공격으로 받는 피해량 -25%\n- 턴 시작 시 화상 1, 출혈 1 얻음\n- 기본 공격 스킬의 파괴 불가 코인 피해량 +15%
   źródło: Bufs.json :: dataList[id=BurningWoundYisang].desc
   EN: - Offense Level +3, Defense Level -3\n- Take -25% damage from Unopposed Attacks\n- Turn Start: Gain 1 Burn and 1 Bleed\n- Deal +15% damage with Base Attack Skill's Unbreakable Coins
   PL: - Poziom Ataku +3, Poziom Obrony -3\n- Otrzymuje -25% obrażeń od ataków niekwestionowanych\n- Na początku tury zyskuje 1 Oparzenia i 1 Krwawienia\n- Niezniszczalne Monety bazowych Umiejętności ataku zadają +15% obrażeń

171. [AI · desc] - 기본값 : 5\n- 대상에게 크리티컬 피해를 받아 파열이 발동될 때, 1 감소\n- 버프 효과에 의해 감소할 때, 공격 레벨 감소 1 또는 방어 레벨 감소 1 얻음 (턴 당 최대 3회)\n버프 효과에 의해 감소할 때, 수치가 0이면, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: Bufs.json :: dataList[id=BurstPoison].desc
   EN: Base Stack: 5\n- When getting Rupture triggered by a Critical Hit from the target, lose 1 Stack\n- When losing Stacks due to this effect, gain 1 Offense Level Down or 1 Defense Level Down (3 times per turn)\n- When losing Stacks due to this effect, if the Stack drops to 0, take Gluttony damage equal to Rupture Potency on self\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 5\n- Gdy Rozerwanie zostanie wywołane przez trafienie krytyczne celu, maleje o 1\n- Tracąc stosy z tego efektu zyskuje 1 Spadek Poziomu Ataku lub 1 Spadek Poziomu Obrony (3 razy na turę)\n- Tracąc stosy z tego efektu, przy wartości 0 otrzymuje obrażenia Obżarstwa równe Mocy Rozerwania\n※ Ten efekt nie odświeża się.

172. [AI · desc] 이번 턴 동안 파열 효과로 받는 피해 -{0}
   źródło: Bufs.json :: dataList[id=BurstProtection].desc
   EN: Take -{0} damage from Rupture effects this turn.
   PL: W tej turze otrzymuje -{0} obrażeń od efektów Rozerwania

173. [AI · name] 파열 보호
   źródło: Bufs.json :: dataList[id=BurstProtection].name
   EN: Rupture Protection
   PL: Ochrona przed Rozerwaniem

174. [AI · desc] 이번 턴 동안 파열 효과로 받는 피해 {0} 증가
   źródło: Bufs.json :: dataList[id=BurstVulnerable].desc
   EN: Take +{0} damage from Rupture effects this turn.
   PL: W tej turze otrzymuje {0} więcej obrażeń od efektów Rozerwania

175. [AI · name] 파열 취약
   źródło: Bufs.json :: dataList[id=BurstVulnerable].name
   EN: Rupture Fragility
   PL: Wrażliwość na Rozerwanie

176. [AI · desc] - 기본값 : 3\n- 자신에게 주살이 있는 상태에서 파열이 발동될 때, 수치가 1 감소하고, 다음 턴에 속박 1 부여\n· 해당 효과가 발동할 때 자신에게 다음 턴에 부여되는 속박이 3 이상이면, 속박 부여 대신 수치 2 감소\n- 수치가 0이 될 때, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: Bufs.json :: dataList[id=BurstZilu].desc
   EN: - Base Stack: 3\n- When getting Rupture triggered while this unit has Deathrite, lose 1 Stack, and gain 1 Bind next turn\n· When this effect activates, if this unit is to gain 3 or more Bind next turn, lose 2 Stacks instead of gaining Bind\n- At 0 Stack, take Gluttony damage equal to Rupture Potency on self\n※ Cannot gain additional Stacks of this effect while it is already active.
   PL: - Wartość bazowa: 3\n- Gdy Rozerwanie zostanie wyzwolone, podczas gdy jednostka ma Obrzęd Śmierci, wartość maleje o 1, a w następnej turze zyskuje 1 Spętania\n· Jeśli przy aktywacji tego efektu jednostka ma otrzymać 3 lub więcej Spętań w następnej turze, zamiast Spętań wartość maleje o 2\n- Gdy wartość spadnie do 0, otrzymuje obrażenia Obżarstwem równe własnej Mocy Rozerwania\n※ Efekt nie ulega odnowieniu, dopóki jest aktywny.

177. [AI · name] 파열
   źródło: Bufs.json :: dataList[id=Burst].name
   EN: Rupture
   PL: Rozerwanie

178. [AI · desc] - 최댓값 : 1\n- 턴 종료 시, 다음 턴에 화상 3 얻고 사라짐
   źródło: Bufs.json :: dataList[id=CaseOverheating].desc
   EN: - Max Stack: 1\n- Turn End:\n· Gain 3 Burn next turn\n· This effect expires
   PL: - Maks.: 1\n- Na koniec tury zyskuje w następnej turze 3 Oparzenia, po czym znika

179. [AI · desc] - 횟수 최댓값: 20\n- 특수 충전\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용 받음\n- 턴 종료 시 횟수 1 감소\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs.json :: dataList[id=ChargeBodyArt].desc
   EN: - Max Count: 20\n- Unique Charge\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count\n\n<color=#1aece7>Cumulative Count consumed: {2}</color>
   PL: - Maks. Licznika: 20\n- Szczególny Ładunek\n- Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Ładunku\n- Na koniec tury Licznik maleje o 1\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

180. [AI · desc] - ({0} x 3)만큼 보호막을 얻음.\n- ({0} x 3)만큼 보호막을 잃으면, 충전 역장 1 감소.\n- (효과가 부여된 대상이 W사 직원이면, 보호막 계수가 3 대신 5로 적용됨)\n- 턴 종료 시 충전 횟수를 충전 역장 수치만큼 얻고, 충전 역장과 충전 역장 효과로 얻는 보호막 소멸.
   źródło: Bufs.json :: dataList[id=ChargeForceField].desc
   EN: - Gain ({0} x 3) Shield.\n- Lose 1 Charge Barrier # after losing ({0} x 3) Shield.\n- (If the unit is a W Corp. employee, ALL Charge Barrier effects activate at ({0} x 5) instead of at ({0} x 3))\n- Turn End: Gain a Charge Count for each Charge Barrier #, and Charge Barrier and Shield Gained from Charge Barrier expire completely next turn
   PL: - Zyskuje Tarczę równą ({0} x 3).\n- Traci 1 Bariery Ładunku po utracie ({0} x 3) Tarczy.\n- (Jeżeli celem efektu jest pracownik W Corp., mnożnik Tarczy wynosi 5 zamiast 3)\n- Na koniec tury zyskuje Licznik Ładunku równy wartości Bariery Ładunku, po czym Bariera Ładunku i Tarcza zyskana dzięki niej znikają.

181. [AI · desc] - 횟수 최댓값 : 20\n- 특수 충전\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs.json :: dataList[id=ChargeKhakiAlly].desc
   EN: - Max Count: 20\n- Unique Charge\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count\n\n<color=#1aece7>Cumulative Count consumed: {2}</color>
   PL: - Maks. Licznika: 20\n- Szczególny Ładunek\n- Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Ładunku\n- Na koniec tury Licznik maleje o 1\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

182. [AI · desc] - 최댓값 : 6\n- 충전 횟수를 소모한 공격 스킬의 피해량 +({0} x 2.5)% (최대 15%)\n- 효과가 부여된 대상이 W사 직원이면, 피해량 +({0} x 5)%로 적용됨. (최대 30%)\n- 턴 종료시 소멸
   źródło: Bufs.json :: dataList[id=ChargeLoad].desc
   EN: - Max Value: 6\n- Attack Skills that consumed Charge Count: deal +({0} x 2.5)% damage (max 15%)\n- If the affected unit is a W Corp. employee, deal +({0} x 5)% damage instead. (max 30%)\n- Turn End: this effect expires
   PL: - Maks. wartości: 6\n- Umiejętności ataku zużywające Licznik Ładunku zadają +({0} x 2.5)% obrażeń (maks. 15%)\n- Jeśli celem efektu jest pracownik W Corp., zamiast tego zadają +({0} x 5)% obrażeń (maks. 30%)\n- Znika na koniec tury

183. [AI · desc] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료 시 횟수 1 감소\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs.json :: dataList[id=ChargeNoirAlly].desc
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count\n\n<color=#1aece7>Cumulative Count consumed: {2}</color>
   PL: - Szczególny Ładunek\n- Maks. Licznika: 20\n- Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Ładunku\n- Na koniec tury Licznik maleje o 1\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

184. [AI · summary] 특수 충전
   źródło: Bufs.json :: dataList[id=ChargeNoirAlly].summary
   EN: Unique Charge
   PL: Szczególny Ładunek

185. [AI · desc] - 특수 충전\n- 횟수 최댓값: 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs.json :: dataList[id=ChargeRougeAlly].desc
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count\n\n<color=#1aece7>Cumulative Count consumed: {2}</color>
   PL: - Szczególny Ładunek\n- Maks. Licznika: 20\n- Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Ładunku\n- Na koniec tury Licznik maleje o 1\n\n<color=#1aece7>Skumulowane zużycie Licznika: {2}</color>

186. [AI · name] 충전
   źródło: Bufs.json :: dataList[id=Charge].name
   EN: Charge
   PL: Ładunek

187. [AI · desc] - 충전 횟수(특수 충전 포함)를 획득하거나 소모하는 스킬로 받는 피해량이 수치당 4% 증가 (최대 20%)\n· 해당 스킬이 질투 속성이면, 효과가 강화되어 수치당 8% 증가 (최대 40%)\n- 최댓값 : 5\n- 효과 발동 조건에 맞는 스킬로 피격 후 해당 스킬 공격 종료 시 또는 턴 종료 시, 1 감소\n(단, 전하침을 부여하는 기본 공격 스킬로 피격받은 경우에는 수치가 감소하지 않음)
   źródło: Bufs.json :: dataList[id=ChargedSting].desc
   EN: - For every Stack, take +4% damage from Skills that gain or consume Charge Count (including 'Unique Charge') (max 20%)\n· For Envy Skills, strengthen this effect and take +8% damage for every Stack instead (max 40%)\n- Max Stack: 5\n- Lose 1 Stack at Attack End or Turn End after being hit by Skills that fulfill the effect-triggering conditions above (excluding Base Attack Skills that inflict Charged Sting)
   PL: - Otrzymuje +4% obrażeń za każdą wartość od Umiejętności zyskujących lub zużywających Licznik Ładunku (łącznie ze Szczególnym Ładunkiem) (maks. 20%)\n· Jeśli Umiejętność jest atrybutu Zazdrości, efekt się wzmacnia: +8% za wartość (maks. 40%)\n- Maks.: 5\n- Po trafieniu Umiejętnością spełniającą warunek traci 1 wartości na zakończeniu ataku tej Umiejętności lub na koniec tury\n(ale nie przy trafieniu bazową Umiejętnością ataku nadającą Naładowane Żądło)

188. [AI · desc] - 최댓값: 3\n- 자신의 기본 스킬로 적에게 부여하는 화상, 파열 위력 +1\n- 이 버프를 보유한 상태로 적을 흐트러뜨리거나 처치하면, 정신력 3 회복 (턴 당 3회)\n· 위 효과가 발동했을 때 자신의 정신력이 최대치면, 다음 턴에 공격 레벨 증가 1, 신속 1 얻음\n- 턴 종료시 수치 1 감소
   źródło: Bufs.json :: dataList[id=ChickenStance].desc
   EN: - Max Stack: 3\n- This unit inflicts +1 more Burn and Rupture Potency with its Base Skills\n- While this unit has this effect, heal 3 SP upon Staggering or killing an enemy (3 times per turn)\n· If this unit's SP is at max when the above effect activates, gain 1 Offense Level Up and 1 Haste next turn\n- Lose 1 Stack at Turn End
   PL: - Maks.: 3\n- Bazowe Umiejętności nadają wrogom o 1 więcej Mocy Oparzenia i Rozerwania\n- Przełamanie lub pokonanie wroga regeneruje 3 Poczytalności (do 3 razy na turę)\n· Przy pełnej Poczytalności zyskuje w następnej turze 1 Wzrost Poziomu Ataku i 1 Pośpiechu\n- Na koniec tury wartość maleje o 1

189. [AI · summary] 부여하는 화상, 파열 +1
   źródło: Bufs.json :: dataList[id=ChickenStance].summary
   EN: Inflict +1 more Burn or Rupture
   PL: Nadaje o 1 więcej Oparzenia lub Rozerwania

190. [AI · desc] - 최대값 : 100\n- 자신이 충전 횟수를 소모할 때, 소모값만큼 이 버프 수치 증가\n- 충전 횟수 최대치 +10\n- 아군이 충전 위력이나 횟수를 얻을 때, 자신의 충전 횟수 1 증가\n- 자신의 스킬로 충전 횟수를 소모할 때, 소모량만큼 추가 1회 소모 (횟수가 부족하면, 부족한 만큼 최대로 소모)\n- 수치 10 당 자신의 스킬 피해량 +10%\n- 수치 20 당, 자신의 공격에 한해 적의 모든 내성 +0.1 . (최대 +0.5. 흐트러짐 상태 제외)\n- 이 버프를 보유한 인격 사망 시, 현재 출전 인원 중 편성 순서가 다음으로 빠른 아군에게 이 버프가 계승되며, 버프 수치가 유지됨\n- 이 버프의 효과는 특수 충전에도 적용됨
   źródło: Bufs.json :: dataList[id=ChoSuperCharge].desc
   EN: - Max Stack: 100\n- When consuming Charge Count, add the amount consumed to this buff's Stack\n- Max Charge Count Cap +10\n- Gain 1 Charge Count when allies gain Charge Potency or Count\n- When this unit consumes Charge Count with its Skills, consume the same amount of Charge Count 1 more time (when there isn't enough Charge Count, consume as much as available)\n- Deal +10% damage for every 10 Stack\n- Enemies gain +0.1 Resistance against this unit's attacks for every 20 Stack (max +0.5 Resist; does not activate against Staggered enemies)\n- When the Identity with this effect dies, the buff transfers to the ally who is second earliest to this unit in the Deployment order. The Stack carries over as well.\n- This effect works on 'Unique Charge' as well.
   PL: - Maks.: 100\n- Zużywając Licznik Ładunku, dodaje zużytą ilość do stosów wzmocnienia\n- Limit Liczników Ładunku +10\n- Zyskuje 1 Licznika Ładunku, gdy sojusznicy zyskują Moc lub Licznik Ładunku\n- Zużywając Licznik Ładunku Umiejętnościami, zużywa tę samą ilość jeszcze raz (przy niedoborze zużywa maksymalnie tyle, ile jest dostępne)\n- Zadaje +10% obrażeń za każde 10 stosów\n- Wrogowie zyskują +0,1 Odporności na ataki tej jednostki za każde 20 stosów (maks. +0,5; nie działa na przełamanych)\n- Po śmierci osobowości z tym wzmocnieniem przechodzi na sojusznika następnego w kolejce składu, zachowując stosy\n- Działa także na Szczególny Ładunek

191. [AI · desc] 이번 턴동안 파열 10을 얻음.
   źródło: Bufs.json :: dataList[id=Choice_1040301].desc
   EN: Gain 10 Rupture for this turn.
   PL: W tej turze zyskuje Rozerwanie 10.

192. [AI · summary] 턴동안 파열 10을 얻음
   źródło: Bufs.json :: dataList[id=Choice_1040301].summary
   EN: Gain 10 Rupture for the turn
   PL: W tej turze zyskuje Rozerwanie 10

193. [AI · name] 화상
   źródło: Bufs.json :: dataList[id=Combustion].name
   EN: Burn
   PL: Oparzenie

194. [AI · desc] - 최댓값: 2\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.2배로 받음. (소수점 버림)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=ConcussionYisang].desc
   EN: - Max Stack: 2\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.2 (rounded down)\n- Lose 1 Stack at Turn End
   PL: - Maks.: 2\n- Podczas działania tego efektu otrzymywane obrażenia Rozerwaniem i podnoszenie Progu Przełamania przez Wybuch Drżenia mnożą się x 1,2 (zaokrąglone w dół)\n- Na koniec tury maleje o 1

195. [AI · desc] - 기본값: 3\n- 진동 폭발 시 출혈 횟수 1 증가 (턴당 2회)\n- 상처를 얻을 수 없음 (집중 전투일 경우, 부위로 판정)\n- 턴 종료 시 다음 턴에 (수치 - 1)만큼 속박 얻음\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=CriHurtNightStiletto].desc
   EN: - Base Stack: 3\n- On Tremor Burst, gain +1 Bleed Count (2 times per turn)\n- Cannot gain Open Wound (in Focused Encounters, the Part)\n- Turn End: Gain (Stack - 1) Bind next turn\n- Turn End: Reduce Stack by 1
   PL: - Wartość bazowa: 3\n- Przy Wybuchu Drżenia zyskuje 1 Licznik Krwawienia (do 2 razy na turę)\n- Nie może zyskać Otwartej Rany (w walkach skupionych: dotyczy części)\n- Na koniec tury zyskuje w następnej turze (wartość - 1) Spętań\n- Na koniec tury wartość maleje o 1

196. [AI · desc] - 특수 화상\n- 최댓값: 7\n- 대상의 방어 레벨 -{0}\n- 턴 종료 시 ({0} x 대상의 화상)만큼 오만 속성 피해를 주고, 효과 소멸
   źródło: Bufs.json :: dataList[id=DarkFlame].desc
   EN: - Unique Burn\n- Max Value: 7\n- Target Defense Level -{0}\n- Turn End: Deal ({0} x Burn on target) Pride Affinity damage, then expires
   PL: - Specjalne Oparzenie\n- Maks. wartości: 7\n- Poziom Obrony celu -{0}\n- Na koniec tury zadaje ({0} x Oparzenie celu) obrażeń atrybutu Pychy, po czym efekt znika

197. [AI · desc] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +3, 피해량 +(90/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +150%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 사용 시 작열지대를 최대 100 소모하고 소모한 수치 1당, 피해량 +1.5% (최대 150%)\n\n- 이번 턴에 체력이 0이 되는 피해를 받았을 때, 피해로 인한 흐트러짐 상태를 해제하고 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnFaustDying].desc
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +3 and deal +(90 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +150% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: Consume up to 100 Scorchfield and deal +1.5% damage for every Scorchfield consumed (max 150%)\n\n- When this unit takes damage that brings its HP down to 0 this turn, this unit's HP cannot drop below 1 for the turn, and recovers from Stagger when Staggered due to damage (once per Encounter)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna Szybkość +2\n- Przy użyciu bazowej Umiejętności ataku zyskuje Moc Bazową +3 i zadaje +(90 / liczba monet)% obrażeń\n\n- Dodaje następujące efekty do „Ostrza Zachodu Słońca”:\n· Przy trafieniu ostatnią monetą, jeśli cel ma 15 lub więcej Oparzenia, aktywuje Oparzenie celu. Traci 1 Licznik Oparzenia celu\n\n- Dodaje następujące efekty do „Płonącego ciosu”:\n· Zadaje +150% obrażeń\n· Przy użyciu wszystkie monety stają się Niezniszczalnymi Monetami\n· Przy trafieniu wroga aktywuje Oparzenie celu. Traci 1 Licznik Oparzenia celu\n· Przy użyciu zużywa do 100 Strefy Żaru i zadaje +1,5% obrażeń za każdą zużytą wartość (maks. 150%)\n\n- Gdy w tej turze otrzyma obrażenia, które obniżają HP do 0, dochodzi do siebie z Przełamania spowodowanego tymi obrażeniami, a HP nie spada poniżej 1 w tej turze (raz na walkę)\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Oparzeniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

198. [AI · desc] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +2, 피해량 +(45/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +100%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 불안정한 격정이 3 이상이면, 사용 시 작열지대를 최대 100 소모\n· 소모한 수치 1당, 피해량 +1% (최대 100%)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnFaust].desc
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +2 and deal +(45 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +100% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: At 3+ Volatile Passion, consume up to 100 Scorchfield\n· Deal +1% damage for every Scorchfield consumed (max 100%)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna Szybkość +2\n- Przy użyciu bazowej Umiejętności ataku zyskuje Moc Bazową +2 i zadaje +(45 / liczba monet)% obrażeń\n\n- Dodaje następujące efekty do „Ostrza Zachodu Słońca”:\n· Przy trafieniu ostatnią monetą, jeśli cel ma 15 lub więcej Oparzenia, aktywuje Oparzenie celu. Traci 1 Licznik Oparzenia celu\n\n- Dodaje następujące efekty do „Płonącego ciosu”:\n· Zadaje +100% obrażeń\n· Przy użyciu wszystkie monety stają się Niezniszczalnymi Monetami\n· Przy trafieniu wroga aktywuje Oparzenie celu. Traci 1 Licznik Oparzenia celu\n· Przy 3 lub więcej Niestabilnej Żarliwości zużywa przy użyciu do 100 Strefy Żaru\n· Zadaje +1% obrażeń za każdą zużytą wartość (maks. 100%)\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Oparzeniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

199. [AI · desc] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 8 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 45 미만으로 감소하지 않음\n\n- 턴 시작 시 불안정 E.G.O::밀랍날개 상태가 되며, 최대 체력의 50%만큼 체력 회복, 정신력 최대치로 회복 (전투당 1회)\n- 턴 시작 시 정신력이 0 이하여도 불안정 E.G.O::밀랍날개 상태가 유지됨\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 20% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 2 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnGregorDying].desc
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 8 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 45\n\n- Turn Start: enter the Volatile E.G.O::Waxen Pinion State, heal 50% HP, and heal SP to max (once per Encounter)\n- Volatile E.G.O::Waxen Pinion State is maintained even when this unit has 0 or lower SP at Turn Start\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 20% of max HP\n  · When hit while this unit has Shield, inflict 2 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Przy 3 lub więcej Progach Przełamania usuwa pierwszy z nich\n- Na koniec tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania; a jeśli ma Uptie 3 lub wyższe, zamienia 1 bazową Umiejętność w Umiejętność 3\n(pomijając Wymuszone Przełamanie; raz na walkę; priorytet dla Umiejętności najniższej rangi)\n\n- Na początku tury regeneruje 8 Poczytalności\n- Z powodu efektów pasywu „Niestabilnej Skorupy Jaźni”, efektów bazowych Umiejętności ataku i efektu Niestabilnej Żarliwości Poczytalność tej jednostki nie spada poniżej 45\n\n- Na początku tury wchodzi w stan Niestabilne E.G.O::Woskowe Skrzydło, regeneruje HP równe 50% maks. HP i przywraca Poczytalność do maksimum (raz na walkę)\n- Stan Niestabilne E.G.O::Woskowe Skrzydło utrzymuje się nawet, gdy na początku tury Poczytalność wynosi 0 lub mniej\n\n- W stanie Niestabilne E.G.O::Woskowe Skrzydło zyskuje następujące efekty:\n· Na początku tury zyskuje Tarczę równą 20% maks. HP\n· Przy trafieniu posiadając Tarczę, nadaje atakującemu 2 Oparzenia (2 razy na turę)\n· Aktywuje Strefę Żaru na tym polu\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Oparzeniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

200. [AI · desc] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 5 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 25 미만으로 감소하지 않음\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 15% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 1 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnGregor].desc
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 5 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 25\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 15% of max HP\n  · When hit while this unit has Shield, inflict 1 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Przy 3 lub więcej Progach Przełamania usuwa pierwszy z nich\n- Na koniec tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania; a jeśli ma Uptie 3 lub wyższe, zamienia 1 bazową Umiejętność w Umiejętność 3\n(pomijając Wymuszone Przełamanie; raz na walkę; priorytet dla Umiejętności najniższej rangi)\n\n- Na początku tury regeneruje 5 Poczytalności\n- Z powodu efektów pasywu „Niestabilnej Skorupy Jaźni”, efektów bazowych Umiejętności ataku i efektu Niestabilnej Żarliwości Poczytalność tej jednostki nie spada poniżej 25\n\n- W stanie Niestabilne E.G.O::Woskowe Skrzydło zyskuje następujące efekty:\n· Na początku tury zyskuje Tarczę równą 15% maks. HP\n· Przy trafieniu posiadając Tarczę, nadaje atakującemu 1 Oparzenia (2 razy na turę)\n· Aktywuje Strefę Żaru na tym polu\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Oparzeniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

201. [AI · desc] - 최댓값: 3\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬로 가하는 피해량 +10%\n· 해당 스킬이 분노 속성 스킬일 경우 대신 피해량 +15%\n- 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 스킬의 합 위력 +1\n· 새벽 사무소 소속 인격이면, 대신 기본 위력 +1 \n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=DawnLight].desc
   EN: - Max Stack: 3\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn' deal +10% damage\n· If the said Skill is a Wrath Skill, deal +15% damage instead\n\n- Base Skills that inflict Burn Potency, Count, or 'Unique Burn', gain Clash Power +1\n· If this unit is a Dawn Office Identity, gain Base Power +1 instead\n- Turn End: Lose 1 Stack
   PL: - Maks.: 3\n- Zadaje +10% obrażeń bazowymi Umiejętnościami nadającymi Moc, Licznik lub Szczególne Oparzenie\n· Jeśli ta Umiejętność jest atrybutu Gniewu, zamiast tego zadaje +15% obrażeń\n- Bazowe Umiejętności nadające Moc, Licznik lub Szczególne Oparzenie zyskują Moc Starcia +1\n· Jeśli ta jednostka to osobowość Biura Jutrzenka, zamiast tego zyskuje Moc Bazową +1\n- Na koniec tury maleje o 1

202. [AI · desc] - 최댓값: 2\n- 이 효과는 합산되지 않고, 갱신됨\n- 턴 종료 시 1 감소\n- 이 효과를 얻으면 다음 턴에 아래 효과 적용\n· 속도가 최솟값으로 고정됨\n· 방어 레벨 증가 5 얻음\n· (10 / 자신의 슬롯 수)만큼 자신의 각 슬롯 도발치 증가\n· 스킬 지정 시 속도에 관계 없이 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)\n· 합 승리시 진동 폭발\n· 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: Bufs.json :: dataList[id=DefensiveStance].desc
   EN: - Max Value: 2\n- This effect does not compound in potency; stacking it only extends its duration.\n- Reduced by 1 at Turn End\n- When a unit gains this effect, gain the following effects next turn:\n  · Fix this unit's Speed to its minimum value\n  · Gain 5 Defense Level Up\n  · Each of this unit's Slots gain +(10 / this unit's # of Slots) Aggro\n  · When chaining Skills, this unit can draw enemies' attack toward this unit regardless of Speed (Focused Encounters only)\n  · Upon Clash Win, trigger Tremor Burst\n  · Cannot be Staggered by damage
   PL: - Maks.: 2\n- Nie kumuluje się — nadanie przedłuża czas działania\n- Na koniec tury maleje o 1\n- Po nadaniu, w następnej turze:\n· Szybkość zostaje zablokowana na wartości minimalnej\n· 5 Wzrostów Poziomu Obrony\n· Każdy slot zyskuje +(10/liczba slotów) Wartości Prowokacji\n· Może przyciągać ataki wrogów niezależnie od Szybkości przy wskazywaniu Umiejętności (tylko walki skupione)\n· Po wygranej w Starciu wywołuje Wybuch Drżenia\n· Nie zostaje przełamany przez obrażenia

203. [AI · desc] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n- 정신력이 없는 대상이면, 방어 레벨 -2\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 현혹 패닉 효과\n- 사기 저하 : 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 2 얻음\n- 패닉 : 턴 종료 시 다음 턴에 속박 1, 공격 레벨 감소 4 얻음
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird].desc
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- SP Units: Change their Panic Type to "Dazzle"\n- Non-SP Units: Defense Level -2\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types\n\n※ Dazzle Panic-type Effects\n- Low Morale: Turn End: Gain 1 Bind and 2 Offense Level Down next turn\n- Panic: Turn End: Gain 1 Bind and 4 Offense Level Down next turn
   PL: - Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\n- Jednostki z Poczytalnością: zmienia rodzaj Paniki na „Omam”\n- Jednostki bez Poczytalności: Poziom Obrony -2\n- Na koniec tury maleje o 1\n- Nie kumuluje się — nadanie zastępuje bieżącą wartość\n- Jednostki z Poczytalnością, które nie mogą zmieniać rodzaju Paniki, podlegają regułom jednostek bez Poczytalności\n\n※ Efekty Paniki „Omamu”\n- Spadek Moralu: na koniec tury zyskuje w następnej turze 1 Spętania i 2 Spadki Poziomu Ataku\n- Panika: na koniec tury zyskuje w następnej turze 1 Spętania i 4 Spadki Poziomu Ataku

204. [AI · summary] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n정신력이 없는 대상이면, 방어 레벨 -2
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird].summary
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nSP Units: Change their Panic Type to "Dazzle"\nNon-SP Units: Defense Level -2
   PL: Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\nZ Poczytalnością: zmienia Panikę na „Omam”\nBez Poczytalności: Poziom Obrony -2

205. [AI · desc] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 있는 대상이면, 패닉 유형이 현혹으로 변경됨\n- 턴 종료시 1 감소
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird_Main].desc
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- SP Units: Change their Panic Type to "Dazzle"\n- Turn End: Lose 1 Stack
   PL: - Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\n- Jednostki z Poczytalnością: zmienia rodzaj Paniki na „Omam”\n- Na koniec tury maleje o 1

206. [AI · summary] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n패닉 유형이 현혹으로 변경됨
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird_Main].summary
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nChange Panic Type to "Dazzle"
   PL: Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\nZmienia rodzaj Paniki na „Omam”

207. [AI · desc] - 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n- 정신력이 없는 대상이면, 방어 레벨 -2\n- 턴 종료시 1 감소
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird_Sub].desc
   EN: - For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\n- Non-SP Units: Defense Level -2\n- Turn End: Lose 1 Stack
   PL: - Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\n- Jednostki bez Poczytalności: Poziom Obrony -2\n- Na koniec tury maleje o 1

208. [AI · summary] 침잠과 화상의 합 1당 기본 공격 스킬로 받는 피해량 +0.5% (최대 10%)\n방어 레벨 -2
   źródło: Bufs.json :: dataList[id=DelusionGregBigBird_Sub].summary
   EN: For every 1 (Sinking + Burn), take +0.5% damage from Base Attack Skills (max 10%)\nDefense Level -2
   PL: Otrzymuje +0,5% obrażeń od bazowych Umiejętności ataku za każde 1 (suma Zatonięcia i Oparzenia) (maks. 10%)\nPoziom Obrony -2

209. [AI · desc] - 최댓값 : 3\n- 충전을 얻거나 소모하는 스킬 피해량 +(충전 위력 x 2)% (최대 10%)\n- 관통 또는 오만 스킬 피해량 +(수치 x 5)%\n- 자신의 관통 또는 오만 스킬 적중시, (이 효과 수치 x 2) + (해당 코인 최종 피해량의 5%)만큼 오만 피해\n- 공격 종료시, 메인 타겟이 적이면 수치만큼 침잠 위력 부여
   źródło: Bufs.json :: dataList[id=DespairKnightEGOSword].desc
   EN: - Max Stack: 3\n- Skills that gain or consume Charge deal +(Charge Potency x 2)% damage (max 10%)\n- Pierce Skills and Pride Skills deal +(Stack x 5)% damage\n- On Hit using this unit's Pierce or Pride Skills, deal Pride damage equal to ((Stack x 2) + (5% of the Coin's final damage))\n- Attack End: If the main target is an enemy, inflict Sinking Potency equal to Stack
   PL: - Maks.: 3\n- Umiejętności zyskujące lub zużywające Ładunek zadają +(Moc Ładunku x 2)% obrażeń (maks. 10%)\n- Umiejętności typu Przebicie lub atrybutu Pychy zadają +(wartość x 5)% obrażeń\n- Przy trafieniu własną Umiejętnością typu Przebicie lub atrybutu Pychy zadaje obrażenia Pychy równe ((wartość x 2) + (5% końcowych obrażeń monety))\n- Na koniec ataku, jeśli główny cel jest wrogiem, nadaje Mocy Zatonięcia równą wartości

210. [AI · desc] 이번 턴 종료 시 파열 횟수가 {0} 증가
   źródło: Bufs.json :: dataList[id=DimensionRift].desc
   EN: Turn End: Gain +{0} Rupture Count
   PL: Na koniec tej tury Licznik Rozerwania rośnie o {0}

211. [AI · summary] 파열 횟수 증가
   źródło: Bufs.json :: dataList[id=DimensionRift].summary
   EN: Increase Rupture Count
   PL: Licznik Rozerwania rośnie

212. [AI · desc] - 최댓값: 999\n- 전장에서 체력을 회복할 때마다 (실제로 회복한 체력 / 10)만큼 수치 증가\n(최대 100, 회복 건별 소수점 올림, E.G.O 기프트로 인한 회복 제외)\n\n- 모든 캐릭터가 수치를 공유함\n- 전투 장소 변경 시 초기화
   źródło: Bufs.json :: dataList[id=DinnerField].desc
   EN: - Max Value: 999\n- This value is increased by (actual HP healed / 10) whenever allies' or enemies' HP is healed on the field\n · Max 100 per instance of healing\n · Rounded up for each instance\n · Healing from E.G.O Gifts does not count\n\n- This value is shared by all characters\n- Resets when moving to a different zone
   PL: - Maks.: 999\n- Za każde regenerowanie HP na polu rośnie o (faktycznie zregenerowane HP / 10)\n(maks. 100 za każde pojedyncze leczenie, zaokrąglona w górę; nie liczy regeneracji z E.G.O Gift)\n\n- Wartość współdzielona przez wszystkie jednostki\n- Resetuje się przy zmianie strefy walki

213. [AI · desc] 피격 시 공격자의 충전 횟수 1 증가. 우울 속성으로 피격 시 자신의 파열 횟수 1 증가. 이후 수치 1 감소
   źródło: Bufs.json :: dataList[id=EmittedCurrent].desc
   EN: When hit, the attacker gains +1 Charge Count; when hit with a Gloom attack, gain +1 Rupture Count, then reduce Count by 1
   PL: Przy trafieniu atakujący zyskuje +1 Licznika Ładunku; przy trafieniu atakiem Przygnębienia zyskuje +1 Licznika Rozerwania, po czym wartość maleje o 1

214. [AI · desc] - 최댓값: 5\n- 자신을 제외한 아군 피격 시 자신의 진동 횟수가 1 증가하고, 이 효과 수치 1 감소 (스킬당 1회)\n- 자신을 제외한 아군이 없으면, 피격 시 자신이 진동 위력을 2 얻고, 이 효과 수치 1 감소 (스킬당 1회)\n- 크리티컬 공격으로 피격 시, 받는 피해량 +(자신의 진동 위력)% (최대 15%)
   źródło: Bufs.json :: dataList[id=EmpathicDistressAlly].desc
   EN: - Max Stack: 5\n- When other allies are hit, gain +1 Tremor Count, and lose 1 Stack (once per Skill)\n- If there are no other allies on the field, gain 2 Tremor Potency when hit, and lose 1 Stack (once per Skill)\n- When hit by Crit Attack, take +(Tremor Potency on self)% damage (max 15%)
   PL: - Maks.: 5\n- Gdy trafiony zostanie sojusznik poza tą jednostką, zyskuje 1 Licznik Drżenia i traci 1 wartości (raz na Umiejętność)\n- Gdy nie ma innych sojuszników, przy trafieniu zyskuje 2 Mocy Drżenia i traci 1 wartości (raz na Umiejętność)\n- Przy trafieniu atakiem krytycznym otrzymuje +(własna Moc Drżenia)% obrażeń (maks. 15%)

215. [AI · desc] - 최댓값 : 10\n- 턴 종료 시 제거\n- 수치가 10 이상이면, 스킬 피해로 30 이상의 피해를 받았을 때 파열 횟수 1 증가, 파열 위력만큼 탐식 피해받음 (턴 당 1회)\n- 이 효과가 제거될 때 다음 턴에 (수치/4)만큼 공격 위력 감소 부여 (최대 2)\n※ 이 효과는 갱신되지 않음
   źródło: Bufs.json :: dataList[id=EntangledCurseTalisman].desc
   EN: - Max Stack: 10\n- Expires at Turn End\n- At 10+ Stack, when taking 30+ damage from a Skill: gain +1 Rupture Count; take Gluttony damage equal to Rupture Potency on self (once per turn)\n- When this effect expires, gain (Stack / 4) Attack Power Down next turn (max 2)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Maks.: 10\n- Usuwany na koniec tury\n- Przy 10 lub więcej stosach, przy otrzymaniu 30 lub więcej obrażeń od Umiejętności: 1 Licznik Rozerwania i obrażenia Obżarstwem równe własnej Mocy Rozerwania (raz na turę)\n- Przy usunięciu zyskuje w następnej turze (wartość/4) Spadków Mocy Ataku (maks. 2)\n※ Efekt nie ulega odnowieniu, dopóki jest aktywny

216. [AI · desc] - 최대 위력: 3\n- 최대 횟수: 6\n- 자신이 화상을 보유 중이면, 적으로부터 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 스킬로 피격 시 횟수 1 감소 (E.G.O 스킬 포함)\n\n- 자신에게 화상이 없는 상태로 피격 시 횟수 6으로 초기화\n\n- 횟수가 0이면, 아래 효과 적용\n· 자신의 화상 1회 발동. 화상 횟수 1 감소\n· 잔불 위력 1 감소\n· 남은 잔불 위력이 1 이상이면, 횟수 6으로 초기화
   źródło: Bufs.json :: dataList[id=FaustFlameMothEmber].desc
   EN: - Max Potency: 3\n- Max Count: 6\n- If this unit has Burn, lose 1 Embers Count when hit by a Skill that inflicts Burn Potency, Count, or 'Unique Burn' (including E.G.O Skills)\n\n- If this unit does not have Burn, reset Embers Count to 6 when hit (independent of Skills that inflict Burn)\n\n- At 0 Embers Count, activate the following effects:\n· Activate Burn on self once and lose 1 Burn Count\n· Lose 1 Embers Potency\n· If this unit has 1+ remaining Embers Potency, reset Embers Count to 6
   PL: - Maks. Mocy: 3\n- Maks. Licznika: 6\n- Jeśli jednostka ma Oparzenie, traci 1 Licznika Żaru przy trafieniu Umiejętnością nadającą Moc, Licznik lub Szczególne Oparzenie (łącznie z Umiejętnościami E.G.O)\n\n- Przy trafieniu bez Oparzenia Licznik Żaru wraca do 6\n\n- Przy 0 Liczników Żaru:\n· Aktywuje własne Oparzenie raz i traci 1 Licznik Oparzenia\n· Traci 1 Mocy Żaru\n· Przy 1 lub więcej pozostałej Mocy Żaru Licznik wraca do 6

217. [AI · desc] - 최댓값: 999\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=FireField].desc
   EN: - Max Value: 999\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Maks.: 999\n- Gromadzi wszystkie obrażenia Oparzeniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

218. [AI · desc] - 최댓값 : 3\n- 속도 최솟값, 최댓값 +2\n- 적에게 기본 스킬로 부여하는 화상 위력과 화상 횟수 부여값 +1\n- 스킬 ‘사출’ 피해량 +(수치 x 5)%\n- 스킬 ‘사출-정오‘, ‘정오의 해체’ 피해량 +(수치 x 10)%
   źródło: Bufs.json :: dataList[id=Firstlight].desc
   EN: - Max Stack: 3\n- Min & Max Speed +2\n- Base Skills inflict +1 more Burn Potency and Burn Count on enemies\n- Skill "Eject" deals +(Stack x 5)% damage\n- Skills "Eject - High Noon" and "Dismemberment at High Noon" deal +(Stack x 10)% damage
   PL: - Maks.: 3\n- Minimalna i maksymalna Szybkość +2\n- Bazowe Umiejętności nadają wrogom o 1 więcej Mocy i Liczników Oparzenia\n- Umiejętność „Wystrzelenie” zadaje +(wartość x 5)% obrażeń\n- Umiejętności „Wystrzelenie - Południe” i „Rozłożenie o Południu” zadają +(wartość x 10)% obrażeń

219. [AI · desc] - 최댓값 : 4\n- 수치당 아래 효과 얻음\n· 1 ~ : 공격 레벨 +1\n· 2 ~ : 방어 레벨 +2\n· 3 ~ : 자신의 스킬로 얻는 충전 횟수 +1\n· 4 ~ : 자신의 스킬 피해량 +(충전 위력 x 4)% (최대 20%)\n\n- 이 효과의 최대치를 초과하여 얻으면, 초과값만큼 다음 턴에 얻음\n- 턴 종료시 1 감소
   źródło: Bufs.json :: dataList[id=FourDimensionYisang].desc
   EN: - Max Stack: 4\n- Gain the following effects based on Stack:\n· 1+: Offense Level +1\n· 2+: Defense Level +2\n· 3+: Gain +1 more Charge Count from this unit's Skills\n· 4+: This unit's Skills deal +(Charge Potency x 4)% damage (max 20%)\n\n- If this unit gains this effect past its max cap, this unit gains the surplus Stack next turn\n- Turn End: Lose 1 Stack
   PL: - Maks.: 4\n- Zyskuje następujące efekty zależnie od wartości:\n· 1 lub więcej: Poziom Ataku +1\n· 2 lub więcej: Poziom Obrony +2\n· 3 lub więcej: zyskuje o 1 więcej Liczników Ładunku z własnych Umiejętności\n· 4 lub więcej: Umiejętności zadają +(Moc Ładunku x 4)% obrażeń (maks. 20%)\n\n- Przy zyskaniu ponad maksimum zyskuje nadwyżkę w następnej turze\n- Na koniec tury maleje o 1

220. [AI · desc] - 가하는 피해량 +20%\n- 공격 시작 전 가중치 2 증가\n- 적중시 대상에게 공격 위력 감소 2, 화상 10 부여
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_3rd].desc
   EN: - Deal +20% damage\n- Before Attack: gain +2 Atk Weight\n- On Hit, inflict 2 Attack Power Down and 10 Burn
   PL: - Zadawane obrażenia +20%\n- Przed atakiem: wagi +2\n- Przy trafieniu nadaje 2 Spadki Mocy Ataku i 10 Oparzenia

221. [AI · desc] - 가하는 피해량 +30%\n- 공격 시작 전 가중치 4 증가\n- 적중시 대상에게 화상 10 부여. 다음 턴에 공격 레벨 감소 4, 방어 레벨 감소 4 부여
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_5th].desc
   EN: - Deal +30% damage\n- Before Attack: gain +4 Atk Weight\n- On Hit, inflict 10 Burn; then, inflict 4 Offense Level down and 4 Defense Level Down next turn
   PL: - Zadawane obrażenia +30%\n- Przed atakiem: wagi +4\n- Przy trafieniu nadaje 10 Oparzenia, a w następnej turze 4 Spadki Poziomu Ataku i 4 Spadki Poziomu Obrony

222. [AI · desc] - 공격 시작 전 가중치 6 증가\n- 적중시 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 30)\n- 메인 타겟의 화상 7당 코인을 재사용함 (최대 2회 재사용)\n- 더하기 코인 스킬 기본 위력 16 감소\n- 빼기 코인 스킬 기본 위력 22 감소\n - 더하기 코인 위력 8 감소\n - 빼기 코인 위력 12 감소
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_6th].desc
   EN: - Before Attack: gain +6 Atk Weight\n- On Hit, raise the target's Stagger Threshold by damage dealt (max 30)\n- Reuse the Coin for every 7 Burn on the main target (2 times max)\n- Plus Coin Skill Base Power -16\n- Minus Coin Skill Base Power -22\n - Plus Coin Power -8\n - Minus Coin Power -12
   PL: - Przed atakiem: wagi +6\n- Przy trafieniu podnosi Próg Przełamania celu o zadane obrażenia (maks. 30)\n- Używa monety ponownie za każde 7 Oparzenia na głównym celu (maks. 2 razy)\n- Moc Bazowa Umiejętności z monetą plus -16\n- Moc Bazowa Umiejętności z monetą minus -22\n- Moc monety plus -8\n- Moc monety minus -12

223. [AI · desc] - 최댓값 5\n- 턴 시작 시 조작 패널에서 가장 왼쪽 슬롯이 도발치 10 얻음\n- 자신의 받는 피해량 + 50%\n- 피격 시 대상에게 파열 1 부여 (대상의 스킬당 최대 3회)\n· 자신의 체력이 최대 체력의 50% 미만이면, 파열 1 추가 부여\n· 대상의 파열 위력이 15 이상이면, 이 효과로 파열을 부여하지 않음\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=GlowingLantern].desc
   EN: - Max Stack: 5\n- Turn Start: leftmost Slot on the Dashboard gains +10 Aggro\n- Take +50% damage\n- When hit, inflict 1 Rupture against the Attacker (3 times per target's Skill)\n· At less than 50% HP, inflict 1 additional Rupture\n· If the target has 15+ Rupture, this effect does not inflict Rupture\n- Reduced by 1 at Turn End
   PL: - Maks.: 5\n- Na początku tury skrajnie lewy slot na panelu zyskuje +10 Wartości Prowokacji\n- Otrzymywane obrażenia +50%\n- Przy trafieniu nadaje atakującemu 1 Rozerwania (do 3 razy na Umiejętność atakującego)\n· Przy HP poniżej 50% dodatkowo nadaje 1 Rozerwania\n· Przy 15 lub więcej Mocy Rozerwania atakującego ten efekt nie nadaje Rozerwania\n- Na koniec tury maleje o 1

224. [AI · desc] - 최댓값 : 3\n- 자신의 기본 스킬로 적에게 부여하는 파열, 침잠 위력 +1\n- 턴 종료 시, 1 감소
   źródło: Bufs.json :: dataList[id=GrownHorns].desc
   EN: - Max value: 3\n- This unit's Base Skills inflict +1 more of Rupture and Sinking Potency\n- Turn End: Lose 1 Stack
   PL: - Maks. wartości: 3\n- Bazowe Umiejętności tej jednostki nadają +1 Mocy Rozerwania i Zatonięcia\n- Na koniec tury maleje o 1

225. [AI · summary] 부여하는 파열, 침잠 위력 +1
   źródło: Bufs.json :: dataList[id=GrownHorns].summary
   EN: Inflict +1 more of Rupture and Sinking Potency
   PL: Nadaje o 1 więcej Mocy Rozerwania i Zatonięcia

226. [AI · desc] 이번 턴 동안 공격 앞면 적중 시 화상 1 부여
   źródło: Bufs.json :: dataList[id=HeatedGasHarpoon].desc
   EN: This Turn: Inflict 1 Burn with Heads Hit
   PL: W tej turze nadaje Oparzenie 1 przy trafieniu Awersami

227. [AI · desc] - 최댓값: 2\n- 기본 스킬을 적중한 대상이 화상을 보유 중이면, 자신의 정신력 3 회복 (턴당 2회)\n- 특정 스킬 코인으로 출혈 부여 시 화상 부여\n- 턴 종료시 1 감소
   źródło: Bufs.json :: dataList[id=HeatingWireIshmael].desc
   EN: - Max Stack: 2\n- If target hit by Base Skills has Burn, heal 3 SP (2 times per turn)\n- Inflict Burn when inflicting Bleed with certain Skill Coins\n- Turn End: Lose 1 Stack
   PL: - Maks.: 2\n- Jeśli cel trafiony Umiejętnością bazową ma Oparzenie, regeneruje 3 Poczytalności (do 2 razy na turę)\n- Nadając Krwawienie monetami określonych Umiejętności, nadaje Oparzenie\n- Na koniec tury maleje o 1

228. [AI · desc] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화됨\n- 강화 효과는 중첩됨\n\n· 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%\n· 흑수 - 묘 료슈 : 자신의 속도가 대상보다 빠르면, 피해량 +5%\n· 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)\n· 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)\n· 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: Bufs.json :: dataList[id=HeishouComboCountHonglu].desc
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with\n- The Heishou Bolus Contamination effects can stack with each other\n\n· Heishou - Mao Adept Faust: take -5% damage from Skills\n· Heishou - Mao Ryōshū: if this unit's Speed is faster than the target's, deal +5% damage\n· Heishou - Mao Outis: inflict +1 Rupture Count On Hit with Unopposed Attacks (once per turn)\n· Heishou - Si Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)\n· Heishou - Si Gregor: Gain +1 Poise Count when dealing Rupture damage (once per turn)
   PL: - Maks.: 11\n- Władca Hongyuan Hong Lu zyskuje wzmocnienia zależnie od Heishou, z którym wykonał połączenie\n- Efekty się kumulują\n\n· Heishou - Mao Adept Faust: otrzymywane obrażenia od Umiejętności -5%\n· Heishou - Mao Ryośu: jeśli Szybkość przewyższa cel, zadawane obrażenia +5%\n· Heishou - Mao Outis: trafienie atakiem niekwestionowanym zwiększa Licznik Rozerwania o 1 (raz na turę)\n· Heishou - Si Rodion: trafienie krytyczne nadaje 1 Rozerwania (do 3 razy na turę)\n· Heishou - Si Gregor: zadanie obrażeń Rozerwaniem zyskuje 1 Licznik Oddechu (raz na turę)

229. [AI · desc] - (수치 x 5)만큼 보호막을 얻음\n- (수치 x 5)만큼 보호막을 잃으면, 고전압 외피 1 감소\n- 턴 종료 시 충전 횟수를 고전압 외피 수치만큼 얻고, 고전압 외피와 고전압 외피 효과로 얻는 보호막 소멸\n- 최댓값 : 20
   źródło: Bufs.json :: dataList[id=HighVoltageExoshell].desc
   EN: - Gain (Stack x 5) Shield\n- If this unit loses (Stack x 5) Shield, lose 1 Stack\n- Turn End: Gain Charge Count equal to Stack; both High-voltage Exoskeleton and Shield gained from its effect expire\n- Max Stack: 20
   PL: - Zyskuje (wartość x 5) Tarczy\n- Po utracie (wartość x 5) Tarczy traci 1 Pancerza Wysokiego Napięcia\n- Na koniec tury zyskuje Licznik Ładunku równy wartości, po czym Pancerz Wysokiego Napięcia i Tarcza z niego znikają\n- Maks.: 20

230. [AI · desc] - 기본값: 3\n- 진동 폭발 시 출혈 횟수 3 증가 (턴당 2회)\n- 상처를 얻을 수 없음 (집중 전투일 경우, 부위로 판정)\n- 턴 종료 시 다음 턴에 수치만큼 속박 얻음\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=HorrHurtNightStiletto].desc
   EN: - Base Stack: 3\n- On Tremor Burst, gain +3 Bleed Count (2 times per turn)\n- Cannot gain Open Wound (in Focused Encounters, the Part)\n- Turn End: Gain Bind equal to Stack next turn\n- Turn End: Reduce Stack by 1
   PL: - Wartość bazowa: 3\n- Przy Wybuchu Drżenia zyskuje 3 Liczniki Krwawienia (do 2 razy na turę)\n- Nie może zyskać Otwartej Rany (w walkach skupionych: dotyczy części)\n- Na koniec tury zyskuje w następnej turze Spętania równe wartości\n- Na koniec tury wartość maleje o 1

231. [AI · desc] - 속도 최솟값, 최댓값 3 증가\n- 자신의 속도가 대상보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- 적에게 스킬로 부여하는 진동 위력과 진동 횟수 부여값 +2\n- 최댓값 : 1
   źródło: Bufs.json :: dataList[id=HugeIrritationAlly].desc
   EN: - Min & Max Speed +3\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Inflict +2 more Tremor Potency and Tremor Count with this unit's Skills\n- Max Stack: 1
   PL: - Minimalna i maksymalna Szybkość +3\n- Jeśli Szybkość przewyższa cel o 3 lub więcej, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 40%)\n- Umiejętności nadają wrogom o 2 więcej Mocy i Licznika Drżenia\n- Maks.: 1

232. [AI · desc] - 최댓값: 2\n- 분노 속성, 질투 속성으로 피격 시 받는 피해량 +10%\n- 합 패배 시 화상 1 얻음 (턴당 최대 3회)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=IDMicroChip].desc
   EN: - Max Stack: 2\n- Take +10% damage from Wrath and Envy Skills\n- On Clash Lose, gain 1 Burn (3 times per turn)\n- Turn End: Lose 1 Stack
   PL: - Maks.: 2\n- Otrzymuje +10% obrażeń od Umiejętności Gniewu i Zazdrości\n- Po przegranej w Starciu zyskuje 1 Oparzenia (do 3 razy na turę)\n- Na koniec tury maleje o 1

233. [AI · desc] - 속도 최솟값, 최댓값 1 증가\n- 자신의 속도가 대상보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 2.5)% (최대 20%)\n- 적에게 스킬로 부여하는 진동 위력과 진동 횟수 부여값 +1\n- 소모한 호표탄, 맹호표탄 합이 8 이상이면, 턴 종료 시 다음 턴에 이 버프가 신(心) - 천퇴성[天退星]으로 변경\n- 최댓값 : 1
   źródło: Bufs.json :: dataList[id=IrritationAlly].desc
   EN: - Min & Max Speed +1\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 2.5)% damage (max 20%)\n- Inflict +1 more Tremor Potency and Tremor Count with this unit's Skills\n- If this unit has spent 8+ (sum of Tigermark Round and Savage Tigermark Round): at Turn End, convert this buff to Shin (心) - Tiantui Star [天退星] next turn\n- Max Stack: 1
   PL: - Minimalna i maksymalna Szybkość +1\n- Jeśli Szybkość przewyższa cel o 3 lub więcej, zadaje +(różnica Szybkości x 2,5)% obrażeń (maks. 20%)\n- Umiejętności nadają wrogom o 1 więcej Mocy i Licznika Drżenia\n- Przy łącznym zużyciu 8 lub więcej Pocisków Tygrysiego Znaku i Dzikich Pocisków Tygrysiego Znaku: na koniec tury wzmocnienie zamienia się w Serce (心) - Gwiazdę Tianhui [天退星]\n- Maks.: 1

234. [AI · name] K사 앰플
   źródło: Bufs.json :: dataList[id=KCorpSerum].name
   EN: K Corp Ampule
   PL: Ampułka K Corp.

235. [AI · desc] - 최댓값: 3\n- 턴 종료 시 다음 턴에 신속 2, 도발치를 (수치 x 2)만큼 얻음\n- 공격 시작 전 진동 위력을 수치만큼 메인 타겟에게 부여 (턴 당 최대 6)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=LegStrengthHorseYisang].desc
   EN: - Max Stack: 3\n- Turn End: gain 2 Haste and (Stack x 2) Aggro next turn\n- Before Attack: inflict (Stack) Tremor Potency against the main target (max 6 per turn)\n- Lose 1 Stack at Turn End
   PL: - Maks.: 3\n- Na koniec tury zyskuje w następnej turze 2 Pośpiechu i (wartość x 2) Wartości Prowokacji\n- Przed atakiem nadaje głównemu celowi Moc Drżenia równą wartości (do 6 na turę)\n- Na koniec tury maleje o 1

236. [AI · desc] - 해당 캐릭터의 슬롯 +1\n- 턴 시작 시 정신력 15 회복\n- 자신이 스킬로 부여하는 화상, 출혈, 파열, 침잠, 진동의 위력, 횟수가 2배로 부여됨. (특수 상태이상에도 적용)\n- 적이 사망하면, 자신을 포함하여 정신력이 가장 낮은 아군 2명 정신력 25 회복.\n- 적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: Bufs.json :: dataList[id=LibrarianOfHistoryHard].desc
   EN: - Skill Slot +1\n- Heal 15 SP at Turn Start\n- Inflicts double the amount of Potency & Count for Burn, Bleed, Rupture, Sinking, and Tremor. (applies to 'Unique' Status effects as well)\n- When an enemy is defeated, 2 allies(including this unit) with the least SP heal 25 SP.\n- On Kill, gain +2 E.G.O resource for the Affinity that defeated the enemy; +1 to all E.G.O resources
   PL: - Liczba slotów Umiejętności +1\n- Na początek tury odzyskuje 15 Poczytalności\n- Podwaja nadawaną przez Umiejętności Moc i Licznik Oparzenia, Krwawienia, Rozerwania, Zatonięcia i Drżenia (dotyczy również stanów „Specjalnych”)\n- Gdy wróg ginie, 2 sojusznicy (wliczając tę jednostkę) z najniższą Poczytalnością odzyskują 25 Poczytalności.\n- Przy zabiciu: +2 zasobów E.G.O atrybutu, który zabił wroga; +1 wszystkich zasobów E.G.O

237. [AI · desc] - 해당 캐릭터의 슬롯 +1\n-턴 시작 시 정신력 15 회복\n- 자신이 스킬로 부여하는 화상, 출혈, 파열, 침잠, 진동의 위력, 횟수가 2배로 부여됨. (특수 상태이상에도 적용)
   źródło: Bufs.json :: dataList[id=LibrarianOfHistoryNormal].desc
   EN: - Skill Slot +1\n- Heal 15 SP at Turn Start\n- Inflicts double the amount of Potency & Count for Burn, Bleed, Rupture, Sinking, and Tremor. (applies to 'Unique' Status effects as well)
   PL: - Liczba slotów Umiejętności +1\n- Na początek tury odzyskuje 15 Poczytalności\n- Podwaja nadawaną przez Umiejętności Moc i Licznik Oparzenia, Krwawienia, Rozerwania, Zatonięcia i Drżenia (dotyczy również stanów „Specjalnych”)

238. [AI · desc] 피격 시 화상 횟수 1 증가
   źródło: Bufs.json :: dataList[id=Liu_Meursault_Guard_Buff].desc
   EN: When attacked, inflict +1 Burn Count on the attacker.
   PL: Przy trafieniu Licznik Oparzenia atakującego rośnie o 1

239. [AI · summary] 화상 횟수 1 증가
   źródło: Bufs.json :: dataList[id=Liu_Meursault_Guard_Buff].summary
   EN: Attacker Burn Count +1
   PL: Licznik Oparzenia atakującego +1

240. [AI · desc] 이번 턴동안 관통, 타격 속성 스킬로 받는 피해 +20%. 표적이 찍힌 적 처치 시 처치한 아군의 정신력 10 회복되며, 해당 아군이 N사 광신도면 다음 턴에 광신 1을 얻음
   źródło: Bufs.json :: dataList[id=MarkOfHeresy].desc
   EN: Take +20% damage from Pierce and Blunt skills this turn.\nThe ally that defeats the marked unit heals 10 SP; if the ally is an 'N Corp. Fanatic', also apply 1 Fanatic next turn.
   PL: W tej turze otrzymuje +20% obrażeń od Umiejętności Przebicia i Uderzenia. Sojusznik, który zabije oznaczonego wroga, odzyskuje 10 Poczytalności; jeśli tym sojusznikiem jest Fanatyk N Corp., zyskuje w następnej turze 1 Fanatyzmu

241. [AI · desc] - 최댓값: 15\n- 턴 종료 시 수치 5당 화상 횟수 1 증가\n- 다음 턴에 속박 1 얻음
   źródło: Bufs.json :: dataList[id=MeursaultBeeSpore].desc
   EN: - Max Stack: 15\n- Turn End: Gain +1 Burn Count for every 5 Stack\n- Gain 1 Bind next turn
   PL: - Maks.: 15\n- Na koniec tury za każde 5 wartości zyskuje 1 Licznik Oparzenia\n- Zyskuje 1 Spętania w następnej turze

242. [AI · desc] - 턴 시작 시 전장에 있는 모든 캐릭터에게 화상 3 부여\n- 자신의 기본 스킬이 해당 스킬 등급에 해당하는 레바테인 전용 스킬로 변경됨\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 관통 피해 (소수점 버림)
   źródło: Bufs.json :: dataList[id=MiddleFatherSwordFourOutis].desc
   EN: - Turn Start: Inflict 3 Burn on all units on the field\n- Replace this unit's Base Skills with Lævateinn-exclusive Skills corresponding to each Skill's rank\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Pierce damage (rounded down)
   PL: - Na początku tury nadaje 3 Oparzenia wszystkim jednostkom na polu\n- Własne bazowe Umiejętności zostają zastąpione wyłącznymi Umiejętnościami Lævateinn odpowiadającymi ich randze\n- Zadaje +2% obrażeń Umiejętnościami ataku typu Uderzenie za każde 4 (Oparzenie + Krwawienie) (maks. 10%)\n- Przy trafieniu ostatnią monetą bazowej Umiejętności, gdy cel ma 20+ (Oparzenie + Krwawienie), zadaje obrażenia Przebiciem równe 10% końcowych obrażeń monety (zaokrąglona w dół)

243. [AI · desc] - 턴 종료시 다음 턴에 신속 1 얻음\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 참격 피해 (소수점 버림)
   źródło: Bufs.json :: dataList[id=MiddleFatherSwordThreeOutis].desc
   EN: - Turn End: Gain 1 Haste next turn\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Slash damage (rounded down)
   PL: - Na koniec tury zyskuje w następnej turze 1 Pośpiechu\n- Zadaje +2% obrażeń Umiejętnościami ataku typu Uderzenie za każde 4 (Oparzenie + Krwawienie) (maks. 10%)\n- Przy trafieniu ostatnią monetą, gdy cel ma 20+ (Oparzenie + Krwawienie), zadaje obrażenia Cięciem równe 10% końcowych obrażeń monety (zaokrąglona w dół)

244. [AI · desc] - 턴 종료시 다음 턴에 신속 1 얻음\n- 적의 화상과 출혈의 합 4당 타격 속성 기본 스킬로 가하는 피해량 +2% (최대 10%)\n- 기본 스킬의 마지막 코인 적중시 적의 화상과 출혈의 합이 20 이상이면, 해당 코인 최종 피해량의 10%만큼 타격 피해 (소수점 버림)
   źródło: Bufs.json :: dataList[id=MiddleFatherSwordTwoOutis].desc
   EN: - Turn End: Gain 1 Haste next turn\n- Blunt Base Skills deal +2% damage for every 4 (Burn + Bleed) on target (max 10%)\n- On final Coin Hit using Base Skills, if target has 20+ (Burn + Bleed), deal (10% of the Coin's final damage) Blunt damage (rounded down)
   PL: - Na koniec tury zyskuje w następnej turze 1 Pośpiechu\n- Zadaje +2% obrażeń Umiejętnościami ataku typu Uderzenie za każde 4 (Oparzenie + Krwawienie) (maks. 10%)\n- Przy trafieniu ostatnią monetą, gdy cel ma 20+ (Oparzenie + Krwawienie), zadaje obrażenia Uderzeniem równe 10% końcowych obrażeń monety (zaokrąglona w dół)

245. [AI · name] N사의 못
   źródło: Bufs.json :: dataList[id=Nail].name
   EN: N Corp’s Nails
   PL: Gwóźdź N Corp.

246. [AI · desc] - 특수 출혈\n- 최댓값 : 10\n- 턴 종료시 수치 1 감소\n\n- 이 효과의 수치가 감소할 때, 감소량 1당 효과 보유자의 출혈 위력이 1 증가하고 색욕 피해 3 받음\n\n- 전장에 적 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 있으면, 턴 종료시 이 효과 보유자가 라브젝트(l'abject) 1 얻음
   źródło: Bufs.json :: dataList[id=NiddlePinAlly].desc
   EN: - Unique Bleed\n- Max Stack: 10\n- Turn End: Lose 1 Stack\n\n- When losing this effect's Stack, gain 1 Bleed Potency and take 3 Lust damage for every Stack lost\n\n- Turn End: If enemy Haute Couture::The Crimson God of Le Rouge Sinclair is on the field and this unit has this effect, this unit gains 1 L'Abject
   PL: - Szczególne Krwawienie\n- Maks.: 10\n- Na koniec tury maleje o 1\n\n- Przy utracie wartości tego efektu zyskuje 1 Mocy Krwawienia za każdą utraconą wartość i otrzymuje 3 obrażeń Żądzy\n\n- Jeśli na polu jest wroga osobowość Haute Couture::Czerwony Bóg Le Rouge Sinclair, na koniec tury posiadacz tego efektu zyskuje 1 L'Abject

247. [AI · desc] - 최댓값: 30\n- 스킬 효과로 진동 폭발 시 이 효과 수치 1당, 나태 피해 1 입음 (최대 10, 스킬당 1회)\n- 턴 종료 시 수치가 4 이상이면, 다음 턴에 속박 1 얻음\n- 턴 시작 시 전장에 오트쿠튀르::르누아르 브랜드 매니저 돈키호테가 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=NoirNailDonQuixote].desc
   EN: - Max Stack: 30\n- Upon Tremor Burst due to Skill effects, take 1 Sloth damage for every Stack (max 10; once per Skill)\n- Turn End: At 4+ Stack, gain 1 Bind next turn\n- Turn Start: If Haute Couture::Le Noir Brand Manager Don Quixote is not on the field, expires
   PL: - Maks.: 30\n- Przy Wybuchu Drżenia z powodu efektu Umiejętności otrzymuje 1 obrażeń Lenistwa za każdą wartość (maks. 10, raz na Umiejętność)\n- Na koniec tury, przy 4 lub więcej wartości, zyskuje w następnej turze 1 Spętania\n- Na początku tury znika, jeśli na polu nie ma Haute Couture::Menedżerka Marki Le Noir Don Quixote

248. [AI · desc] - 최댓값 : 1\n- 공격 레벨 +3, 방어 레벨 +3\n- 충전 인격이면, 스킬 사용시 정신력 5 회복 (턴당 1회)\n- 기본 스킬 적중시, 해당 코인 최종 피해량의 5%만큼 참격 피해\n- 턴 종료시 소멸
   źródło: Bufs.json :: dataList[id=NoirScissorShield].desc
   EN: - Max Stack: 1\n- Offense Level +3, Defense Level +3\n- On Skill Use, heal 5 SP if this unit is a Charge ID (once per turn)\n- On Base Skill Hit, deal Slash damage equal to 5% of each Coin's final damage\n- Expires at Turn End
   PL: - Maks.: 1\n- Poziom Ataku +3, Poziom Obrony +3\n- Jeśli to Tożsamość Ładunku, przy użyciu Umiejętności regeneruje 5 Poczytalności (raz na turę)\n- Przy trafieniu bazową Umiejętnością zadaje obrażenia Cięciem równe 5% końcowych obrażeń każdej monety\n- Znika na koniec tury

249. [AI · desc] - 최댓값: 5\n- 모든 아군 인격에게 아래 효과 부여\n· 스킬 사용 시 각 아군의 최대 체력의 (돈키호테의 보존 위력 x 2)%만큼 보호막 얻음 (턴당 1회, 최대 10%)\n\n- 모든 르누아르 소속 아군 인격에게 아래 효과 부여\n· 공격 레벨 +(돈키호테의 보존 위력/3) (소수점 버림, 최대 2)\n· 방어 레벨 +(돈키호테의 보존 위력/2) (소수점 버림, 최대 3)\n\n- 모든 적에게 아래 효과 부여\n· 속도 최솟값, 최댓값 -1 (이 효과로 속도 최솟값, 최댓값이 1 미만이 되지 않음)\n· 진동 폭발 시 받는 흐트러짐 피해량 +10%\n· 충전 횟수 또는 특수 충전을 소모하는 스킬로 받는 피해량 +10% (르누아르 소속 아군 인격의 스킬이면, 대신 2배로 적용)\n\n- 턴 종료 시 수치 1 감소
   źródło: Bufs.json :: dataList[id=OathFieldDonQuixote].desc
   EN: - Max Stack: 5\n- Apply the following effect on all allied Identities:\n  · On Skill Use, each ally gains Shield equal to (Preservation Potency on Don Quixote x 2)% of their respective max HP (once per turn, max 10%)\n\n- Apply the following effects on all "Le Noir" allied Identities:\n  · Offense Level +(Preservation Potency on Don Quixote / 3) (rounded down; max 2)\n  · Defense Level +(Preservation Potency on Don Quixote / 2) (rounded down; max 3)\n\n- Apply the following effects on all enemies:\n  · Min & Max Speed -1 (this effect cannot reduce Min & Max Speed below 1)\n  · Stagger Threshold raised by Tremor Burst +10%\n  · Take +10% damage from Skills that consume Charge Count or Unique Charge (from "Le Noir" allied Identities' Skills, take +20% damage instead)\n\n- Turn End: Lose 1 Stack
   PL: - Maks.: 5\n- Nadaje następujący efekt wszystkim sojuszniczym osobowościom:\n· Przy użyciu Umiejętności każdy sojusznik zyskuje Tarczę równą (Moc Zachowania Don Quixote x 2)% swojego maks. HP (raz na turę, maks. 10%)\n\n- Nadaje następujące efekty wszystkim sojuszniczym osobowościom Le Noir:\n· Poziom Ataku +(Moc Zachowania Don Quixote / 3) (zaokrąglona w dół, maks. 2)\n· Poziom Obrony +(Moc Zachowania Don Quixote / 2) (zaokrąglona w dół, maks. 3)\n\n- Nadaje następujące efekty wszystkim wrogom:\n· Minimalna i maksymalna Szybkość -1 (ten efekt nie obniża Minimalnej i maksymalnej Szybkości poniżej 1)\n· Przy Wybuchu Drżenia otrzymuje +10% obrażeń Przełamaniem\n· Otrzymuje +10% obrażeń od Umiejętności zużywających Liczniki Ładunku lub Szczególny Ładunek (z Umiejętności sojuszniczych osobowości Le Noir zamiast tego otrzymuje +20%)\n\n- Na koniec tury maleje o 1

250. [AI · desc] - 속도 최솟값, 최댓값 1 증가\n- 기본 스킬로 부여하는 진동, 화상 위력과 횟수 부여량 +1\n- 자신의 호흡 위력 3당, 가하는 피해량 +3% (최대 15%)
   źródło: Bufs.json :: dataList[id=ObsessionAndGreedRodion].desc
   EN: - Min & Max Speed +1\n- Base Skills inflict +1 more Tremor and Burn Potency and Count\n- Deal +3% damage for every 3 Poise Potency on self (max 15%)
   PL: - Minimalna i maksymalna Szybkość +1\n- Bazowe Umiejętności nadają o 1 więcej Mocy i Licznika Drżenia oraz Oparzenia\n- Zadaje +3% obrażeń za każde 3 Mocy Oddechu (maks. 15%)

251. [AI · desc] 이번 턴 동안 공격 적중 시 화상 1 부여
   źródło: Bufs.json :: dataList[id=OverHeatedGasHarpoon].desc
   EN: This Turn: inflict 1 Burn On Hit
   PL: W tej turze nadaje Oparzenie 1 przy trafieniu

252. [AI · desc] 파열 위력, 파열 횟수 또는 특수 파열을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityBurst].desc
   EN: Identities that have Base Attack Skills that inflict Rupture Potency, Rupture Count, or Unique Rupture
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Rozerwania, Licznik Rozerwania lub Szczególne Rozerwanie

253. [AI · name] 파열 인격
   źródło: Bufs.json :: dataList[id=PersonalityBurst].name
   EN: Rupture ID
   PL: Tożsamość Rozerwania

254. [AI · desc] 충전 또는 특수 충전을 부여하거나 얻거나 소모하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityCharge].desc
   EN: Identities that have Base Attack Skills that apply, gain, or consume Charge or Unique Charge
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające, zyskujące lub zużywające Ładunek lub Szczególny Ładunek

255. [AI · name] 충전 인격
   źródło: Bufs.json :: dataList[id=PersonalityCharge].name
   EN: Charge ID
   PL: Tożsamość Ładunku

256. [AI · desc] 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityCombustion].desc
   EN: Identities that have Base Attack Skills that inflict Burn Potency, Burn Count, or Unique Burn
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Oparzenia, Licznik Oparzenia lub Szczególne Oparzenie

257. [AI · name] 화상 인격
   źródło: Bufs.json :: dataList[id=PersonalityCombustion].name
   EN: Burn ID
   PL: Tożsamość Oparzenia

258. [AI · desc] 진동 위력, 진동 횟수 또는 특수 진동을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityVibration].desc
   EN: Identities that have Base Attack Skills that inflict Tremor Potency, Tremor Count, or Unique Tremor
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Drżenia, Licznik Drżenia lub Szczególne Drżenie

259. [AI · name] 진동 인격
   źródło: Bufs.json :: dataList[id=PersonalityVibration].name
   EN: Tremor ID
   PL: Tożsamość Drżenia

260. [AI · desc] 최댓값 : 3\n피격 시 공격자의 충전 횟수가 수치만큼 증가 (스킬당 1회)\n- 공격자의 충전 횟수가 5 이하면, 충전 횟수 3 추가로 얻음\n턴 종료 시 효과 소멸됨
   źródło: Bufs.json :: dataList[id=PhotoElectricity].desc
   EN: Max Value: 3\nWhen this unit is hit, the Attacker gains Charge Count equal to the value (once per Skill)\n- If the Attacker has 5- Charge Count, they gain +3 additional Charge Count\nTurn End: this effect expires
   PL: Maks.: 3\nPrzy trafieniu atakujący zyskuje Licznik Ładunku równy wartości (raz na Umiejętność)\n- Przy 5 lub mniej Liczników Ładunku atakujący dodatkowo zyskuje 3\n- Na koniec tury efekt znika

261. [AI · name] 화상 강화
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_M_ALLY].name
   EN: Burn Boost
   PL: Wzmocnienie Oparzenia

262. [AI · name] 진동 강화
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_O_ALLY].name
   EN: Tremor Boost
   PL: Wzmocnienie Drżenia

263. [AI · name] 파열 강화
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_P_ALLY].name
   EN: Rupture Boost
   PL: Wzmocnienie Rozerwania

264. [AI · name] 충전 강화
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_S_ALLY].name
   EN: Charge Boost
   PL: Wzmocnienie Ładunku

265. [AI · desc] 대상에게 진동 폭발 또는 흐트러짐 손상을 줄 때, 추가로 고정 피해량 ({0}X3)과 흐트러짐 손상 ({0}X3)% 입힘
   źródło: Bufs.json :: dataList[id=Resonate].desc
   EN: When triggering Tremor Burst or raising Stagger Threshold, deal ({0} * 3) fixed damage and raise Stagger Threshold by ({0} * 3)%
   PL: Wywołując Wyładowanie Drżenia lub podnosząc Próg Przełamania celu, zadaje dodatkowo ({0} x 3) obrażeń stałych i podnosi Próg Przełamania o ({0} x 3)%

266. [AI · summary] 진동 폭발 혹은 흐트러짐 손상을 줄 때, 피해량과 흐트러짐 손상을 추가로 줌.
   źródło: Bufs.json :: dataList[id=Resonate].summary
   EN: When triggering Tremor Burst or raising Stagger Thresholds, deal damage and raise Stagger Threshold further
   PL: Wywołując Wybuch Drżenia lub podnosząc Próg Przełamania, zadaje dodatkowe obrażenia i podnosi Próg Przełamania

267. [AI · desc] - 자신의 맥동 횟수 최대치를 초과하여 맥동 횟수를 얻었으면, 초과값만큼 이어진 실을 보유한 아군에게 충전 횟수를 부여 (턴당 최대 10)
   źródło: Bufs.json :: dataList[id=RougeGregRed].desc
   EN: - If this unit gained Pulsation Count past its max cap, apply Charge Count equal to surplus Pulsation Count to allies that have Thread Tether (max 10 per turn)
   PL: - Jeśli jednostka zyskała Liczniki Pulsacji ponad maksimum, nadaje Liczniki Ładunku równe nadwyżce sojusznikom z Połączoną Nicią (do 10 na turę)

268. [AI · desc] - 이어진 실을 보유한 아군의 스킬 피해량 +(색욕 공명 수 x 5)% (최대 20%)
   źródło: Bufs.json :: dataList[id=RougeGregYellow].desc
   EN: - Allies that have Thread Tether deal +(Lust Reson. x 5)% damage using Skills (max 20%)
   PL: - Sojusznicy z Połączoną Nicią zadają +(liczba Rezonansów Żądzy x 5)% obrażeń Umiejętnościami (maks. 20%)

269. [AI · desc] - 최종 위력 +2\n- 수치가 감소할 때마다 그 수치만큼 자신의 충전 횟수 증가\n- 다음 조건 만족 시, 감소\n· 자신이 피격당한 스킬의 공격 종료 시, 1 감소\n· 공격 종료 시, 3 감소\n· 턴 종료 시, 5 감소\n- 최댓값 : 20\n- 이 효과가 소멸되기 전까지 체력이 1 미만으로 내려가지 않음
   źródło: Bufs.json :: dataList[id=SelfChargeAlly].desc
   EN: - Final Power +2\n- Gain Charge Count equal to Stack lost\n- Lose Stack at:\n· Attack End of Skills that hit this unit (lose 1 Stack)\n· Attack End (lose 3 Stack)\n· Turn End (lose 5 Stack)\n- Max Stack: 20\n- This unit's HP cannot drop below 1 before this effect expires
   PL: - Moc Końcowa +2\n- Przy każdej utracie wartości zyskuje Licznik Ładunku równy utraconej ilości\n- Traci wartość przy:\n· zakończeniu ataku Umiejętności, która trafiła tę jednostkę (traci 1)\n· zakończeniu ataku (traci 3)\n· końcu tury (traci 5)\n- Maks.: 20\n- Dopóki efekt nie zniknie, HP nie spada poniżej 1

270. [AI · desc] 턴 종료 시 {0}X5만큼 파열 얻음
   źródło: Bufs.json :: dataList[id=ShardOfUmbrella].desc ; dataList[id=ShardOfUmbrella].summary
   EN: Turn End: Gain {0} x 5 Rupture
   PL: Na koniec tury zyskuje {0} x 5 Rozerwania

271. [AI · desc] 현재 모든 아군이 보유한 충전 횟수의 총합\n\n아군 충전 횟수 누적 소모량: {0}\n\n스킬 적중 시 피해량 +(현재 아군 충전 횟수 총합 / 3)%\n아군 충전 횟수 누적 소모량 100 당, 모든 아군이 공격 레벨 증가 1 얻음
   źródło: Bufs.json :: dataList[id=ShareCharge].desc
   EN: Total sum of Charge Count currently owned by all allies\n\nCumulative Charge Count consumed by allies: {0}\n\nOn Hit with a Skill: deal +(sum of charge count on all allies / 3)% damage\nAll allies gain 1 Offense Level Up for every 100 cumulative Charge Count consumed by allies
   PL: Łączna suma Liczników Ładunku posiadanych obecnie przez wszystkich sojuszników\n\nSkumulowane zużycie Liczników Ładunku sojuszników: {0}\n\nPrzy trafieniu Umiejętnością: zadaje +(suma Liczników Ładunku sojuszników / 3)% obrażeń\nZa każde 100 skumulowanego zużycia Liczników Ładunku sojuszników wszyscy sojusznicy zyskują 1 Wzrost Poziomu Ataku

272. [AI · desc] 최댓값: 3\n턴 종료 시, 다음 턴에 호흡 3 얻음, 호흡 횟수 2 증가\n기본 공격 스킬 사용시 대상에게 파열이 있으면, 호흡 5 얻음\n턴 종료 시, 1 감소
   źródło: Bufs.json :: dataList[id=SnakeStance].desc
   EN: Max Stack: 3\nTurn End: gain 3 Poise and +2 Poise Count next turn\nOn Base Attack Skill use, if target has Rupture, gain 5 Poise\nTurn End: lose 1 Stack
   PL: Maks.: 3\nNa koniec tury zyskuje w następnej turze 3 Oddechu i 2 Liczniki Oddechu\nPrzy użyciu bazowej Umiejętności ataku, jeśli cel ma Rozerwanie, zyskuje 5 Oddechu\nNa koniec tury maleje o 1

273. [AI · desc] - 최댓값 : 3\n- 턴 종료시 자신의 현재 속도만큼 파열 위력 얻음 (최대 5), 다음 턴에 속박 1 얻음\n- 턴 종료시 수치 1 감소
   źródło: Bufs.json :: dataList[id=Snare].desc
   EN: - Max Value: 3\n- Turn End: gain Rupture Potency equal to this unit's current Speed value (max 5), and gain 1 Bind next turn\n- Turn End: reduced by 1
   PL: - Maks.: 3\n- Na koniec tury zyskuje Moc Rozerwania równą aktualnej Szybkości (maks. 5), a w następnej turze 1 Spętania\n- Na koniec tury maleje o 1

274. [AI · desc] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n- 기본 스킬 적중 시, 수치 2 증가\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: Bufs.json :: dataList[id=StigmaWorkshopCelloCaseOne].desc ; dataList[id=StigmaWorkshopCelloCaseThree].desc ; dataList[id=StigmaWorkshopCelloCaseTwo].desc
   EN: - Max Stack: 30\n- Can gain up to 20 Stacks per turn\n- On Hit using a Base Skill, gain 2 Stacks\n- Turn End: At 20+ Stacks, gain Burn next turn equal to half of surplus Stacks past 20 (rounded down)\n· At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks.: 30\n- Można zyskać do 20 wartości na turę\n- Przy trafieniu bazową Umiejętnością zyskuje 2 wartości\n- Na koniec tury, przy ponad 20 wartości, zyskuje w następnej turze Oparzenie równe połowie nadwyżki ponad 20 (zaokrąglona w dół)\n· Przy 30 wartości zamiast tego zyskuje 5 Oparzenia i 2 Liczniki Oparzenia

275. [AI · summary] 적중 시, 수치 증가\n수치에 비례하여 다음 턴에 화상 얻음
   źródło: Bufs.json :: dataList[id=StigmaWorkshopCelloCaseOne].summary ; dataList[id=StigmaWorkshopCelloCaseThree].summary ; dataList[id=StigmaWorkshopCelloCaseTwo].summary
   EN: Gain Stack On Hit, gain Burn next turn based on Stack
   PL: Zyskuje wartości przy trafieniu\nW zależności od wartości zyskuje Oparzenie w następnej turze

276. [AI · desc] - 최댓값: 30\n- 턴당 최대 20까지 얻을 수 있음\n- 턴 시작 시 수치 5당, 화상 1 얻은 뒤 수치 10당, 자신의 화상 횟수 1 증가\n- 기본 공격 스킬 적중 시 (1 + 대상의 화상 위력 / 3)만큼 수치 증가 (최대 3)\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: Bufs.json :: dataList[id=StigmaWorkshopHandStep1].desc ; dataList[id=StigmaWorkshopHandStep2].desc ; dataList[id=StigmaWorkshopHandStep3].desc
   EN: - Max Stack: 30\n- Can gain up to 20 Stack per turn\n- Turn Start: Gain 1 Burn for every 5 Stack; then, gain +1 Burn Count for every 10 Stack\n- On Hit using a Base Attack Skill, gain (1 + (Burn on target / 3)) Stack (max 3)\n- At 10+ Stack, Base Skills inflict +1 more Burn Potency on enemies\n- At 20+ Stack, Base Skills inflict +1 more Burn Count on enemies
   PL: - Maks.: 30\n- Można zyskać do 20 wartości na turę\n- Na początku tury zyskuje 1 Oparzenia za każde 5 wartości, następnie 1 Licznik Oparzenia za każde 10 wartości\n- Przy trafieniu bazową Umiejętnością ataku zyskuje (1 + Moc Oparzenia celu / 3) wartości (maks. 3)\n- Przy 10 lub więcej wartości bazowe Umiejętności nadają wrogom o 1 więcej Mocy Oparzenia\n- Przy 20 lub więcej wartości bazowe Umiejętności nadają wrogom o 1 więcej Liczników Oparzenia

277. [AI · summary] 적중 시 수치 증가\n조건 만족 시 화상 위력, 횟수 부여량 증가
   źródło: Bufs.json :: dataList[id=StigmaWorkshopHandStep1].summary ; dataList[id=StigmaWorkshopHandStep2].summary ; dataList[id=StigmaWorkshopHandStep3].summary
   EN: Gain Stack On Hit\nWhen conditions are met, inflict more Burn Potency and Count
   PL: Zyskuje wartości przy trafieniu\nPo spełnieniu warunków nadaje więcej Mocy i Liczników Oparzenia

278. [AI · desc] 대상의 진동과 변경된 진동을 다른 유형의 진동으로 변경함.\n변경 시 기존 진동의 위력, 횟수가 유지됨.
   źródło: Bufs.json :: dataList[id=Switch_Vibration].desc
   EN: Converts Tremor or already converted Tremor on target to a different type of Tremor.\nPotency and Count values do not change over the conversion.
   PL: Zamienia Drżenie lub już przekształcone Drżenie celu w inny rodzaj Drżenia.\nMoc i Licznik pozostają bez zmian.

279. [AI · desc] 최댓값 : 6\n- 공격 적중 시 대상의 파열 횟수를 1 소모하여 (수치/2)만큼 파열 부여 (파열 횟수를 소모한 경우 최소 1 부여. 소수점 버림)\n- 피격 시 (수치/2)만큼 파열을 얻고 수치 1 감소 (최소 1 얻음, 소수점 버림)\n- 턴 종료 시 수치가 6 이상이면, 부적을 전부 소모하고 수치만큼 고정 피해를 받음
   źródło: Bufs.json :: dataList[id=Talisman].desc
   EN: Max Stack: 6\nOn Hit, consume 1 Rupture Count on target to inflict (Stack / 2) Rupture (inflicts at least 1 Rupture if Rupture Count was consumed; rounded down)\nWhen hit, gain (Stack / 2) Rupture and lose 1 Stack (gain at least 1 Rupture; rounded down)\nTurn End: at 6+ Stack, remove all Talisman on self and take fixed damage by Stack
   PL: Maks.: 6\n- Przy trafieniu atakiem zużywa 1 Licznika Rozerwania celu, by nadać (wartość/2) Rozerwania (przy zużytym Liczniku nadaje co najmniej 1; zaokrąglone w dół)\n- Przy trafieniu zyskuje (wartość/2) Rozerwania, a wartość maleje o 1 (co najmniej 1; zaokrąglone w dół)\n- Na koniec tury, przy wartości 6 lub wyższej, zużywa wszystkie Talizmany i otrzymuje obrażenia stałe równe wartości

280. [AI · summary] 공격 적중 시 파열 횟수를 소모하여 파열 부여, 피격 시 파열 얻고 수치 1 감소
   źródło: Bufs.json :: dataList[id=Talisman].summary
   EN: On Hit, consume Rupture Count on target to inflict Rupture; when hit, gain Rupture and lose 1 Stack
   PL: Przy trafieniu zużywa Licznik Rozerwania celu, by nadać Rozerwanie; przy trafieniu zyskuje Rozerwanie, a wartość maleje o 1

281. [AI · desc] - 이 효과가 있는 동안 모든 피해를 받지 않고 저장함\n- 전투 종료 시 횟수가 1이면, {3}만큼 나태 피해를 입히고 진동 폭발 {0}회 발동.\n- 턴 종료 시 위력 1 증가, 횟수 1 감소\n- 시간 유예가 적용된 대상에게 시간 유예를 추가로 부여 시, 시간 유예의 나태 피해와 진동 폭발 효과가 즉시 발동하고 버프 해제\n- 저장된 피해량: {2}
   źródło: Bufs.json :: dataList[id=TimeSuspend].desc
   EN: - Does not take any damage as long as this effect is active; store all damage received instead\n- Combat End: If there is only 1 Count left of this effect, the effect triggers {0} Tremor Burst(s) after dealing {3} Sloth damage.\n- Turn End: Gain 1 Stack and lose 1 Count\n- The Time Moratorium will immediately expire after triggering the Tremor Burst and the Sloth damage effect if another instance of Time Moratorium is inflicted on a unit that has Time Moratorium.\n- Stored damage: {2}
   PL: - Dopóki efekt jest aktywny, nie otrzymuje obrażeń, lecz je magazynuje\n- Po zakończeniu walki, przy Liczniku równym 1, zadaje {3} obrażeń Lenistwem i wywołuje Wybuch Drżenia {0} razy.\n- Na koniec tury wartość rośnie o 1, a Licznik maleje o 1\n- Nadanie kolejnego Zawieszenia Czasu jednostce, która je posiada, natychmiast uruchamia efekt obrażeń Lenistwem i Wybuch Drżenia, po czym wzmocnienie znika\n- Magazynowane obrażenia: {2}

282. [AI · desc] 자신의 맥동 위력에 따라 아래 효과 얻음\n- 2 ~ : 출혈로 받는 피해량 -25%\n- 3 ~ : 기본 스킬의 출혈 위력 및 횟수 부여량 +1\n- 4 ~ : 기본 스킬의 기본 위력 +1\n\n- 속도 최솟값, 최댓값 +1\n- 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n- 르루주 소속 아군 인격(자신 포함)에게 다음 효과 적용\n· 속도 최솟값, 최댓값 +1\n· 충전 횟수를 소모하는 스킬의 효과 발동에 필요한 횟수가 부족하면, 부족한 횟수 1당 뷔페 1을 소모하여 자신의 충전 횟수 1 증가
   źródło: Bufs.json :: dataList[id=TransformSinclair].desc
   EN: Gain all of the following effects based on Pulsation Potency on self:\n- 2+: Take -25% damage from Bleed\n- 3+: Base Skills inflict +1 more Bleed Potency and Count\n- 4+: Base Skill Base Power +1\n\n- Min & Max Speed +1\n- When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\n- Apply the following effects to "Le Rouge" allied Identities (including this unit):\n  · Min & Max Speed +1\n  · If there is not enough Charge Count to activate the effects of Skills that consume Charge Count, consume 1 Buffet to gain 1 Charge Count for every missing Charge Count required for activation
   PL: Zyskuje następujące efekty zależnie od własnej Mocy Pulsacji:\n- 2 lub więcej: otrzymuje -25% obrażeń od Krwawienia\n- 3 lub więcej: bazowe Umiejętności nadają o 1 więcej Mocy i Liczników Krwawienia\n- 4 lub więcej: Moc Bazowa bazowych Umiejętności +1\n\n- Minimalna i maksymalna Szybkość +1\n- Po otrzymaniu obrażeń, które obniżają HP do 0, HP nie spada poniżej 1 w tej turze (raz na walkę)\n\n- Stosuje następujące efekty u sojuszniczych osobowości Le Rouge (łącznie z tą jednostką):\n· Minimalna i maksymalna Szybkość +1\n· Jeśli Liczników Ładunku jest za mało, by aktywować efekty Umiejętności je zużywających, zużywa 1 Bufetu za każdy brakujący Licznik Ładunku, zyskując 1 Licznik Ładunku

283. [AI · desc] - 공격 적중 시 화상 1 부여\n- 메인 타겟에게 화상이 있으면 최종 위력 +1\n- 수비 스킬을 연결하고 전투를 시작하면, 해당 턴동안 피격 시 공격자에게 화상 1 부여\n- 턴 종료 시 정신력이 {0} x 5만큼 감소.(최대 정신력 감소량 : 40)
   źródło: Bufs.json :: dataList[id=UnstableFeeling].desc
   EN: - On Hit, inflict 1 Burn\n- If the main target has Burn, Final Power +1\n- If this unit has a Defense Skill chained at Combat Start, inflict 1 Burn per hit against the attacker for the turn\n- Turn End: lose ({0} x 5) SP. (Max SP loss : 40)
   PL: - Przy trafieniu nadaje Oparzenie 1\n- Jeśli główny cel posiada Oparzenie, Moc Końcowa +1\n- Jeśli rozpoczyna walkę z połączoną Umiejętnością obrony, przez tę turę nadaje atakującemu Oparzenie 1 przy każdym trafieniu\n- Na koniec tury traci {0} x 5 Poczytalności (maks. utraty: 40)

284. [AI · desc] 대상이 가지고 있는 진동 5마다, 대상의 합 위력 -1
   źródło: Bufs.json :: dataList[id=VibrationAssimilation].desc ; dataList[id=VibrationAssimilation].summary
   EN: In a clash, the opponent has -1 Clash Power for every 5 Tremor they have
   PL: Podczas Starcia przeciwnik ma -1 Mocy Starcia za każde 5 Drżenia, które posiada

285. [AI · name] 진동 동화
   źródło: Bufs.json :: dataList[id=VibrationAssimilation].name
   EN: Tremor Sync
   PL: Synchronizacja Drżenia

286. [AI · desc] - 진동 폭발 시 (진동 위력과 출혈 위력의 합/2)만큼 색욕 속성 피해를 입고 출혈 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationBleeding].desc
   EN: - On Tremor Burst, take Lust Damage equal to (sum of Tremor Potency and Bleed Potency / 2), and lose 1 Bleed Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia Żądzą równe (suma Mocy Drżenia i Mocy Krwawienia / 2) i traci 1 Licznik Krwawienia\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Drżenia podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n(Reaguje tak samo jak zwykłe Drżenie na efekty zmieniające Moc/Licznik Drżenia)

287. [AI · name] 진동 - 과다출혈
   źródło: Bufs.json :: dataList[id=VibrationBleeding].name
   EN: Tremor - Hemorrhage
   PL: Drżenie - Krwotok

288. [AI · desc] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationChainPersonality].desc
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Moc Starcia maleje o 1 za każde 10 Mocy Drżenia (maks. 3)\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Drżenia podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n- (Reaguje tak samo jak zwykłe Drżenie na efekty zmieniające Moc/Licznik Drżenia)

289. [AI · name] 진동 - 사슬
   źródło: Bufs.json :: dataList[id=VibrationChainPersonality].name
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch

290. [AI · desc] 대상의 진동 위력 4 당 방어 레벨 1 감소\n{1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationCollapse].desc
   EN: Lose 1 Defense Level for every 4 Tremor Potency on self\nFor {1} turns: when Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: Poziom Obrony maleje o 1 za każde 4 Mocy Drżenia celu\nPrzez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Drżenia)

291. [AI · name] 진동 - 붕괴
   źródło: Bufs.json :: dataList[id=VibrationCollapse].name
   EN: Tremor - Decay
   PL: Drżenie - Rozpad

292. [AI · summary] 대상의 진동 위력 4 당 방어 레벨 1 감소\n{0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=VibrationCollapse].summary
   EN: Lose 1 Defense Level for every 4 Tremor Potency on self\nRaise Stagger Threshold by {0}
   PL: Poziom Obrony maleje o 1 za każde 4 Mocy Drżenia celu\nPróg Przełamania rośnie o {0}

293. [AI · desc] - 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 위력)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 횟수)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationContinue].desc
   EN: - When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Potency on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Count on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy trafieniu Umiejętnościami lub monetami wyzwalającymi Wybuch Drżenia: szansa równa (Moc Drżenia)% na dodatkowy Wybuch Drżenia. (maks. 50%)\n- Przy trafieniu Umiejętnościami lub monetami wyzwalającymi Wybuch Drżenia: szansa równa (Licznik Drżenia)% na dodatkowy Wybuch Drżenia. (maks. 50%)\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Drżenia podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n(Reaguje tak samo jak zwykłe Drżenie na efekty zmieniające Moc/Licznik Drżenia)

294. [AI · name] 진동 - 영속
   źródło: Bufs.json :: dataList[id=VibrationContinue].name
   EN: Tremor - Everlasting
   PL: Drżenie - Wieczność

295. [AI · desc] - 흐트러짐 상태가 되었을 때, 자신의 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n- 해당 효과로 최대 흐트러짐 단계를 초과할 수 없음\n{1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationCrack].desc
   EN: - When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\n- Cannot exceed maximum Stagger Level with this effect\nWhen hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turns\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: - W stanie Przełamania, przy sumie Mocy i Licznika Drżenia wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\n- Ten efekt nie może przekroczyć maksymalnego Poziomu Przełamania\nPrzez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Drżenia)

296. [AI · name] 진동 - 균열
   źródło: Bufs.json :: dataList[id=VibrationCrack].name
   EN: Tremor - Fracture
   PL: Drżenie - Pęknięcie

297. [AI · summary] 흐트러짐 상태가 되었을 때, 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n{0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=VibrationCrack].summary
   EN: When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\nRaise Stagger Threshold by {0}
   PL: W stanie Przełamania, przy sumie Mocy i Licznika Drżenia wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\nPróg Przełamania rośnie o {0}

298. [AI · desc] - {1} 턴 동안 진동 폭발 시 {0}만큼 나태 피해를 입음.\n- {1} 턴 동안 진동 폭발 스킬로 피격 시, {0}만큼 흐트러짐 손상.\n- 턴 종료 시 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationEcho].desc
   EN: - For {1} Turns: On Tremor Burst, take {0} Sloth damage.\n- For {1} Turns: When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}.\n- Turn End: reduce the Count by 1.\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przez {1} tur przy Wyładowaniu Drżenia otrzymuje {0} obrażeń Lenistwa.\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}.\n- Na koniec tury Licznik maleje o 1.\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Drżenia)

299. [AI · name] 진동 - 반향
   źródło: Bufs.json :: dataList[id=VibrationEcho].name
   EN: Tremor - Reverb
   PL: Drżenie - Rezonans

300. [AI · desc] 대상의 진동 위력만큼 흐트러짐 손상을 입힘
   źródło: Bufs.json :: dataList[id=VibrationExplosion].desc
   EN: Raise target's Stagger Threshold by Tremor Potency on target
   PL: Podnosi Próg Przełamania celu o Moc Drżenia celu

301. [AI · name] 진동 폭발
   źródło: Bufs.json :: dataList[id=VibrationExplosion].name
   EN: Tremor Burst
   PL: Wybuch Drżenia

302. [AI · desc] - 속도 최댓값 +2\n- 자신이 스킬, 코인 효과로 진동 위력이나 진동 횟수를 부여할 때, 자신의 진동 횟수를 1 소모하여 부여량 +1\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationSpring].desc
   EN: - Max Speed + 2\n- Consume Tremor Count on self to inflict 1 more of Tremor Potency or Count when inflicting them with this unit's Skill or Coin effects\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Maksymalna Szybkość +2\n- Nadając Moc lub Licznik Drżenia efektami własnych Umiejętności lub monet, zużywa 1 Licznika Drżenia, by nadać o 1 więcej\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Drżenia podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n- (Reaguje tak samo jak zwykłe Drżenie na efekty zmieniające Moc/Licznik Drżenia)

303. [AI · name] 진동 - 태엽감기
   źródło: Bufs.json :: dataList[id=VibrationSpring].name
   EN: Tremor - Clockwinding
   PL: Drżenie - Nakręcanie

304. [AI · summary] 속도 최댓값 +2\n자신의 진동 횟수를 소모하여 진동 위력, 횟수 부여량 +1
   źródło: Bufs.json :: dataList[id=VibrationSpring].summary
   EN: Max Speed +2\nConsume Tremor Count on self to inflict +1 more Tremor Potency and Count
   PL: Maks. Szybkość +2\nZużywa własny Licznik Drżenia, nadając o 1 więcej Mocy i Licznika Drżenia

305. [AI · desc] {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=Vibration].desc
   EN: When hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turn(s).
   PL: Przez {1} tur przy trafieniu atakami wywołującymi Wyładowanie Drżenia Próg Przełamania rośnie o {0}

306. [AI · name] 진동
   źródło: Bufs.json :: dataList[id=Vibration].name
   EN: Tremor
   PL: Drżenie

307. [AI · desc] - 최댓값 : 1\n- 행동 불가 상태가 됨 \n- 받는 피해량 10 + (자신의 충전 위력x5)% 만큼 감소 (최대 25%)\n- 턴 시작 시 자신의 충전 위력만큼 충전 역장을 얻음 (최대 5)\n- 턴 종료 시 다음 턴에 충전 횟수 10, 공격 위력 증가 2 얻고 이 버프 소멸\n- 자신의 충전 위력만큼 자신의 가장 왼쪽 슬롯이 도발치를 얻음 (최대 5)\n- 피격 시 다음 턴에 충전 횟수 1, 부하 1 얻음 (턴 당 최대 5)\n- 자신이 흐트러졌거나, 턴 시작 시 패닉 또는 E.G.O 침식 상태면, 이 버프 소멸
   źródło: Bufs.json :: dataList[id=WOverCharge].desc
   EN: - Max Value : 1\n- Become Immobilized\n- Take 10 + (Charge Potency on self x 5)% less damage (max 25%)\n- Turn Start: Gain Charge Barrier based on Charge Potency on self (max 5)\n- Turn End: Gain +10 Charge Count and 2 Attack Power Up next turn, and lose this effect\n- Gain Aggro to this unit's leftmost Slot based on Charge Potency on self (max 5)\n- When hit, gain +1 Charge Count and 1 Load next turn (max 5 per turn)\n- If this unit is in Panic or in E.G.O Corrosion at Turn Start, or if this unit is Staggered, lose this effect
   PL: - Maks.: 1\n- Nie może podejmować działań\n- Otrzymywane obrażenia maleją o 10 + (Moc Ładunku x 5)% (maks. 25%)\n- Na początku tury zyskuje Bariery Ładunku równe Mocy Ładunku (maks. 5)\n- Na koniec tury zyskuje w następnej turze 10 Liczników Ładunku i 2 Wzrosty Mocy Ataku, po czym efekt znika\n- Skrajnie lewy slot zyskuje Wartości Prowokacji równe Mocy Ładunku (maks. 5)\n- Przy trafieniu zyskuje w następnej turze 1 Licznik Ładunku i 1 Obciążenia (do 5 razy na turę)\n- W stanie Paniki lub Korozji E.G.O na początku tury albo po przełamaniu efekt znika

308. [AI · summary] 행동 불가. 받는 피해량 감소. 도발치, 충전 역장 얻음. 다음 턴에 충전 횟수 얻음. 피격 시 부하, 충전 횟수 얻음
   źródło: Bufs.json :: dataList[id=WOverCharge].summary
   EN: Immobilized. Take less damage. Gain Aggro and Charge Barrier. Gain Charge Count next turn. When hit, gain Load and Charge Count
   PL: Nie może działać. Mniej otrzymywanych obrażeń. Prowokacja i Bariera Ładunku. Liczniki Ładunku w następnej turze. Przy trafieniu: Obciążenie i Liczniki Ładunku

309. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 돈키호테의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=WedgeMarkGreen].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Don Quixote\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Rozwiązującego Biura Klin Don Quixote\n- Na koniec tury zyskuje 1 Licznik Drżenia\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin

310. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 싱클레어의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=WedgeMarkYellow].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Sinclair\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Rozwiązującego Biura Klin Sinclaira\n- Na koniec tury zyskuje 1 Licznik Drżenia\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klin

311. [AI · desc] 최댓값 : 20\n- 턴 종료시 또는 피격 시 수치 1 증가\n- 수치 5당 공격 레벨 1 증가\n- 이 버프를 보유한 캐릭터가 사망 시, 모든 적에게 수치만큼 탐식 피해를 입히고 파열 5 부여\n- 사망 시 또는 퇴각 시 버프 소멸
   źródło: Bufs.json :: dataList[id=YesdragonSelf].desc
   EN: Max Stack: 20\n- Gain 1 Stack at Turn End or when hit\n- Gain 1 Offense Level per 5 Stack\n- If the unit that has this effect dies, inflict Gluttony damage equal to Stack and inflict 5 Rupture\n- Expires upon death or Retreat
   PL: Maks.: 20\n- Na koniec tury lub przy trafieniu wartość rośnie o 1\n- Za każde 5 wartości: Poziom Ataku +1\n- Po śmierci nosiciela tego wzmocnienia zadaje wszystkim wrogom obrażenia Obżarstwem równe wartości i nadaje 5 Rozerwania\n- Znika po śmierci, Odwrócie lub na koniec tury

312. [AI · desc] 스킬로 부여하는 화상 +1
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBa].desc
   EN: Inflict +1 more Burn with Skills
   PL: Umiejętności nadają o 1 więcej Oparzenia

313. [AI · name] 화상 추가 부여
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBa].name
   EN: Inflict additional Burn
   PL: Nadanie Dodatkowego Oparzenia

314. [AI · desc] 스킬로 부여하는 진동 +1
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBc].desc
   EN: Inflict +1 more Tremor with Skills
   PL: Umiejętności nadają o 1 więcej Drżenia

315. [AI · name] 진동 추가 부여
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBc].name
   EN: Inflict additional Tremor
   PL: Nadanie Dodatkowego Drżenia

316. [AI · desc] 스킬로 부여하는 파열 +1
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBd].desc
   EN: Inflict +1 more Rupture with Skills
   PL: Umiejętności nadają o 1 więcej Rozerwania

317. [AI · name] 파열 추가 부여
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFaBd].name
   EN: Inflict additional Rupture
   PL: Nadanie Dodatkowego Rozerwania

318. [AI · desc] 색욕 속성을 제외한 속성의 내성 -0.1
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFbBb].desc
   EN: Resistance against all Affinities -0.1 (Except Lust)
   PL: Odporność na wszystkie atrybuty -0.1 (poza Żądzą)

319. [AI · name] 속성 내성 강화 (색욕 제외)
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFbBb].name
   EN: Affinity Res Up (Exc. Lust)
   PL: Odporność Atrybutów (poza Żądzą)

320. [AI · desc] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: Bufs_Mirror6.json :: dataList[id=DerivativeHugeIrritation].desc
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Burst' to Unbreakable Coins
   PL: - Na początek tury: zyskuje 1 Wzrostu Obrażeń i 1 Wzrostu Mocy za każde 15% brakującego HP (każde maks. 5)\n- Wartość Siły Drżenia nadawanej Umiejętnościami wrogom +3, wartość nadawanego Licznika Drżenia +1\n- Jeśli Szybkość tej jednostki przewyższa Szybkość celu o 3 lub więcej, zadaje +(różnica Szybkości x 5)% obrażeń (maks. 40%)\n- Ostatnie monety umiejętności 'Podwójne cięcie - Wybuch' i 'Potrójny cios - Seria' zmieniają się w Niezniszczalne Monety

321. [AI · desc] 상점 내 판매를 제외한 모든 기능의 가격 2배 상승
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit104].desc
   EN: Doubles the cost of every Shop function, except for selling E.G.O Gifts
   PL: Podwaja ceny wszystkich funkcji Sklepu, z wyjątkiem sprzedaży E.G.O Gift

322. [AI · desc] E.G.O 사용 시 소모되는 자원이 2배로 증가\n(기프트 효과에 영향을 주지 않음)
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit105].desc
   EN: Doubles the amount of E.G.O Resources consumed when using E.G.O Skills\n(Does not interact with E.G.O Gift effects)
   PL: Podwaja ilość zasobów E.G.O zużywanych przy użyciu Umiejętności E.G.O\n(Nie wpływa na efekty E.G.O Gift)

323. [AI · name] 진동 차단
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit123].name
   EN: Tremor Barrier
   PL: Bariera Drżenia

324. [AI · desc] 상점 내 판매를 제외한 모든 기능의 가격 3배 상승
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit124].desc
   EN: Triples the cost of every Shop function, except for selling E.G.O Gifts
   PL: Potroja ceny wszystkich funkcji Sklepu, z wyjątkiem sprzedaży E.G.O Gift

325. [AI · desc] E.G.O 사용 시 소모되는 자원이 3배로 증가\n(기프트 효과에 영향을 주지 않음)
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit125].desc
   EN: Triples the amount of E.G.O Resources consumed when using E.G.O Skills\n(Does not interact with E.G.O Gift effects)
   PL: Potroja ilość zasobów E.G.O zużywanych przy użyciu Umiejętności E.G.O\n(Nie wpływa na efekty E.G.O Gift)

326. [AI · desc] 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠의 부여량 2배로 증가
   źródło: Bufs_Mirror7.json :: dataList[id=MD7Limit131].desc
   EN: Skills inflict x2 Burn, Bleed, Tremor, Rupture, and Sinking
   PL: Umiejętności nakładają 2x Oparzenie, Krwawienie, Drżenie, Rozerwanie i Zatonięcie

327. [AI · desc] 턴 시작 시 모든 아군(인격)에게 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력 5 부여
   źródło: Bufs_Mirror7.json :: dataList[id=MD7Limit141].desc
   EN: Turn Start: Inflict 5 Potency of a random status, chosen from Burn, Bleed, Tremor, Rupture, and Sinking, on all allies(Identities)
   PL: Na początek tury nakłada na wszystkich sojuszników (tożsamości) 5 Mocy losowego efektu z puli: Oparzenie, Krwawienie, Drżenie, Rozerwanie i Zatonięcie

328. [AI · desc] - 출혈을 20 이상 보유하고 있는 적에게 사용하는 기본 스킬의 코인 위력 +1, 가하는 피해량 +20% (가중치가 2 이상인 스킬일 경우, 모든 타겟의 출혈의 합으로 계산)\n- 특수 충전을 소모하는 기본 스킬의 코인 위력 +1 (E.G.O 스킬 제외)\n- 턴 종료시 소멸
   źródło: Bufs_Mirror7.json :: dataList[id=RingFingerPhysical].desc
   EN: - Against enemies that have 20+ Bleed, Base Skills gain Coin Power +1 and deal +20% damage (calculated as the sum of Bleed on all targets for Skills that have 2+ Atk Weight)\n- Base Skills that consume 'Unique Charge' gain Coin Power +1 (excluding E.G.O Skills)\n- Turn End: This effect expires
   PL: - Umiejętności podstawowe używane przeciwko wrogom posiadającym 20+ Krwawienia zyskują Moc Monet +1 i zadają +20% obrażeń (dla Umiejętności o Wadze 2+ obliczane jako suma Krwawień wszystkich celów)\n- Umiejętności podstawowe zużywające Szczególny Ładunek zyskują Moc Monet +1 (z wyłączeniem Umiejętności E.G.O)\n- Znika na koniec tury

329. [AI · desc] 전투 시작 시 속도 기준으로 양 옆의 인격에게 자신의 화상만큼 화상 부여.\n점화가 있을 때는 불씨를 얻을 수 없음.\n턴 종료 시 1 감소
   źródło: Bufs_Refraction3.json :: dataList[id=MRcAiBc].desc
   EN: Combat Start: inflict Burn equal to Burn on self against 2 adjacent(based on Speed) units.\nCannot gain Ember when this unit has Spark.\nTurn End: reduce the value by 1
   PL: Na początku walki nakłada na sąsiednie Tożsamości (po obu stronach, według Szybkości) Oparzenie równe posiadanemu Oparzeniu.\nPrzy posiadaniu Iskry nie może zyskać Ognika.\nNa koniec tury maleje o 1

330. [AI · desc] - 최대 1\n- 해당 버프를 소유한 채, 접지 거부 스킬에 합 승리시 대상에게 연결된 플러그 1 부여\n- 대상의 충전 횟수 절반 감소\n-다음 턴에 소멸됨
   źródło: Bufs_Refraction4.json :: dataList[id=AntiSheepGround].desc
   EN: - Max 1\n- When a unit under this effect wins a Clash against the 'Grounding Refusal' Skill, inflict 1 Plugged In against the target\n- Halve the Charge Count on the target\n- Expires next turn
   PL: - Maks. 1\n- Posiadając ten efekt, przy wygranej w Starciu z Umiejętnością 'Odmowa uziemienia' nakłada na cel 1 Podłączenia\n- Zmalekuje Licznik Ładunku celu o połowę\n- Znika w następnej turze

331. [AI · desc] 턴 종료시\n- 최대 3\n- 3이 되면, 다음 턴동안 흐트러짐 상태가 됨.\n- 3이 되면, 자신의 모든 충전 횟수를 소모함.
   źródło: Bufs_Refraction4.json :: dataList[id=ConnectedPlug].desc
   EN: Turn End:\n- Max 3\n- At 3, become Staggered next turn.\n- At 3, consume all Charge Count on self.
   PL: Na koniec tury:\n- maks. 3\n- przy 3, w następnej turze staje się Przełamany\n- przy 3, zużywa wszystkie własne Liczniki Ładunku

332. [AI · name] 굴절된 파열
   źródło: Bufs_Refraction5.json :: dataList[id=MRR507].name
   EN: Refracted Rupture
   PL: Załamane Rozerwanie

333. [AI · desc] - 사기 저하\n- 턴 시작 시, 화상 5, 출혈 5 얻음
   źródło: Bufs_Refraction6.json :: dataList[id=PainfulScarRailway_LowMorale].desc
   EN: - Low Morale\n- Turn Start: Gain 5 Burn and 5 Bleed
   PL: - Niskie Morale\n- Na początek tury zyskuje Moc Oparzenia 5 i Moc Krwawienia 5

334. [AI · desc] - 패닉\n- 턴 시작 시, 화상 5, 화상 횟수 3, 출혈 5, 출혈 횟수 3 얻음
   źródło: Bufs_Refraction6.json :: dataList[id=PainfulScarRailway_Panic].desc
   EN: - Panic\n- Turn Start: Gain 5 Burn, +3 Burn Count, 5 Bleed, and +3 Bleed Count
   PL: - Panika\n- Na początek tury zyskuje Moc Oparzenia 5, Licznik Oparzenia 3, Moc Krwawienia 5 i Licznik Krwawienia 3

335. [AI · desc] - 패시브 ‘과거 [過去]’ 활성화\n- 수치에 따라 효과 적용\n· 0~10 : 스킬로 부여하는 화상 위력, 횟수 +1\n· 11~20 : 합 위력 +1, 스킬로 부여하는 화상 위력 +2, 화상 횟수 +1\n· 21~30 : 최종 위력 +2, 스킬로 부여하는 화상 위력 +3, 화상 횟수 +2\n- 최대 30
   źródło: Bufs_Refraction6.json :: dataList[id=StackPastActivate].desc
   EN: - Passive "Past [過去]" activated\n- Gain different effects based on Stack:\n· 0~10: Skills inflict +1 more Burn Potency and Count\n· 11~20: Clash Power +1; Skills inflict +2 more Burn Potency and +1 more Burn Count\n· 21~30: Final Power +2; Skills inflict +3 more Burn Potency and +2 more Burn Count\n- Max Stack: 30
   PL: - Pasyw 'Przeszłość' aktywny\n- Efekty zależne od wartości\n· 0~10: Umiejętności nadają Moc Oparzenia i Licznik Oparzenia +1\n· 11~20: Moc Starcia +1, Umiejętności nadają Moc Oparzenia +2 i Licznik Oparzenia +1\n· 21~30: Moc Końcowa +2, Umiejętności nadają Moc Oparzenia +3 i Licznik Oparzenia +2\n- Maks. 30
