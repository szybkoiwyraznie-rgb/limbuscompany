# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Bufs` · elementów: 290

1. [AI · desc] - 리카르도가 <color=#f8c200>흐트러짐 상태</color>일 때 공격자의 속도가 더 빠르면, (속도 차이 x 2)% 만큼 받는 <color=#f8c200>피해량이 증가</color> (최대 20%)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5001EnemySecond].desc
   EN: - If the attacker's Speed is faster than Ricardo's when he is <color=#f8c200>Staggered</color>, Ricardo takes <color=#f8c200>+(Speed difference x 2)% damage</color> (max 20%)
   PL: - Gdy Ricardo jest w stanie <color=#f8c200>Przełamania</color>, a atakujący jest szybszy, jego <color=#f8c200>otrzymywane obrażenia rosną</color> o (różnica Szybkości x 2)% (maks. 20%)

2. [AI · desc] - 스테이지 시작 시 <color=#f8c200>중지 소속</color> 인격이 4명 이상 출전한 상태면, 리카르도의 첫 번째, 두 번째 <color=#f8c200>패턴이 변경</color>되며, <color=#f8c200>모든 E.G.O 자원을 2개씩 얻음</color>\n- <color=#f8c200>수비 스킬을 장착</color>한 인격에게는 리카르도의 스킬 효과로 <color=#f8c200>마비가 부여되지 않음</color>\n- 인격의 스킬 중 <color=#f8c200>출혈 또는 특수 출혈</color>을 부여하거나 <color=#f8c200>질투</color> 속성에 해당하는 공격 스킬의 피해량 +30% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5001FirstPhaseForUI].desc
   EN: - Encounter Start: If 4+ <color=#f8c200>The Middle-faction</color> Identities are on the field, activate the following effects:\n · Ricardo's first and second <color=#f8c200>patterns change</color>\n · <color=#f8c200>Gain 2 E.G.O Resources for all Affinities</color>\n- Ricardo's Skill effects <color=#f8c200>do not inflict Paralyze</color> on Identities that have <color=#f8c200>equipped Defense Skills</color>\n- The Identities' Attack Skills that are <color=#f8c200>Envy</color> Skills or Skills that inflict <color=#f8c200>Bleed or 'Unique Bleed'</color> deal +30% damage (for E.G.O Skills, deal +100% damage instead)\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>
   PL: - Jeżeli na początku spotkania na polu jest co najmniej 4 Tożsamości <color=#f8c200>frakcji Środkowego</color>, pierwszy i drugi wzorzec Ricarda <color=#f8c200>ulega zmianie</color>, a Ty <color=#f8c200>zyskujesz po 2 Zasobów E.G.O każdego Grzechu</color>\n- Umiejętności Ricarda <color=#f8c200>nie nakładają Paraliżu</color> na Tożsamości, które mają <color=#f8c200>wyposażone Umiejętności obrony</color>\n- Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Krwawienie lub „Specjalne Krwawienie”</color> albo należą do Grzechu <color=#f8c200>Zazdrości</color>, zadają obrażenia +30% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Jeżeli na początku walki wywołano <color=#f8c200>Rezonans Absolutny</color>, 4 razy zyskuj <color=#f8c200>1 Zasób E.G.O najmniej posiadanego Grzechu</color>

3. [AI · desc] - 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- <color=#f8c200>H사 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -30%\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>\n- 리카르도가 <color=#f8c200>흐트러짐 상태</color>일 때 공격자의 속도가 더 빠르면, (속도 차이 x 2)% 만큼 <color=#f8c200>받는 피해량이 증가</color> (최대 20%)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5001SecondPhaseForUI].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gluttony</color> Skills or Skills that inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- <color=#f8c200>H Corp.</color> Identities deal +15% damage and take -30% damage\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>\n- If the attacker's Speed is faster than Ricardo's when he is <color=#f8c200>Staggered</color>, Ricardo takes <color=#f8c200>+(Speed difference x 2)% damage</color> (max 20%)
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Rozdarcie</color> albo należą do Grzechu <color=#f8c200>Obżarstwa</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Tożsamości <color=#f8c200>Korporacji H</color> zadają wrogom obrażenia +15%, a otrzymują -30%\n- Jeżeli na początku walki wywołano <color=#f8c200>Rezonans Absolutny</color>, 4 razy zyskuj <color=#f8c200>1 Zasób E.G.O najmniej posiadanego Grzechu</color>\n- Gdy Ricardo jest w stanie <color=#f8c200>Przełamania</color>, a atakujący jest szybszy, jego <color=#f8c200>otrzymywane obrażenia rosną</color> o (różnica Szybkości x 2)% (maks. 20%)

4. [AI · desc] - 인격의 스킬 중 <color=#f8c200>화상, 특수 화상을 부여하거나 분노 속성</color>에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 <color=#f8c200>진동 폭발</color>로 흐트러짐 손상을 줄 때 대신 <color=#f8c200>분노 피해</color>를 줌\n· 위 효과로 <color=#f8c200>분노 피해</color>를 주거나 대상이 <color=#f8c200>화상 및 특수 화상</color> 피해를 입을 때 <color=#f8c200>보호막</color>이 받는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOneForUI].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Wrath Skills or Skills that inflict Burn or 'Unique Burn'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via <color=#f8c200>Tremor Burst</color> against enemy Shield, deal <color=#f8c200>Wrath damage</color> instead\n· When dealing <color=#f8c200>Wrath damage</color> via the above effect against target, or when target takes <color=#f8c200>Burn or 'Unique Burn'</color> damage, target's <color=#f8c200>Shield</color> takes +50% damage (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Podpalenie lub „Specjalne Podpalenie” albo należą do Grzechu Gniewu</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Wyładowanie Wstrząsu zadaje <color=#f8c200>obrażenia Przełamania</color> Tarczy wroga, zamiast tego zadaje <color=#f8c200>obrażenia od Gniewu</color>\n· Zadając w ten sposób <color=#f8c200>obrażenia od Gniewu</color> lub gdy cel otrzymuje obrażenia od <color=#f8c200>Podpalenia i „Specjalnego Podpalenia”</color>, jego <color=#f8c200>Tarcza</color> otrzymuje obrażenia +50% (zaokrąglane w dół)\n- Przy Rezonansie zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)

5. [AI · desc] - 인격의 스킬 중 화상, 특수 화상을 부여하거나 분노 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 진동 폭발로 흐트러짐 손상을 줄 때 대신 분노 피해를 줌\n· 위 효과로 분노 피해를 줄 때 보호막에 입히는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].desc
   EN: - The Identities' Attack Skills that are Wrath Skills or Skills that inflict Burn or 'Unique Burn' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via Tremor Burst against enemy Shield, deal Wrath damage instead\n· When dealing Wrath damage via the above effect, deal +50% damage against Shield (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Umiejętności ataku Tożsamości, które nakładają Podpalenie lub „Specjalne Podpalenie” albo należą do Grzechu Gniewu, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Wyładowanie Wstrząsu zadaje obrażenia Przełamania Tarczy wroga, zamiast tego zadaje obrażenia od Gniewu\n· Zadając w ten sposób obrażenia od Gniewu, zadaje Tarczy obrażenia +50% (zaokrąglane w dół)\n- Przy Rezonansie zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)

6. [AI · summary] 화상 스킬 피해량 증가, 흐트러짐 손상으로 분노 피해
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].summary
   EN: Burn Skills and 'Unique Burn' Skills deal more damage; raising Stagger threshold deals Wrath damage
   PL: Umiejętności Podpalenia i „Specjalnego Podpalenia” zadają więcej obrażeń; obniżanie Progu Przełamania zadaje obrażenia od Gniewu

7. [AI · desc] - 인격의 스킬 중 <color=#f8c200>호흡 위력 또는 호흡 횟수를 부여하거나 획득하거나 소모하는 효과가 있는 공격 스킬 또는 오만 속성</color>공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 오만 속성 스킬 사용 시 해당 스킬 등급에 해당하는 <color=#f8c200>호흡 위력을 얻고</color>, 호흡 횟수 2 증가 (수감자당 턴당 2회, E.G.O 스킬은 3등급으로 취급함)\n- <color=#f8c200>검계 소속 인격</color>이면, 아래 효과 적용\n· 맨 앞의 흐트러짐 구간 1개 제거\n· 최종 위력 +2\n· 적에게 가하는 피해량 +30%, 받는 피해량 -15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyTwoForUI].desc
   EN: - The Identities' <color=#f8c200>Attack Skills that are Pride Skills, or Attack Skills that apply, gain, or consume Poise</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When using Pride Skills, <color=#f8c200>gain (Skill's Rank) Poise Potency</color> and +2 Poise Count (2 times per turn per Sinner; E.G.O Skills are considered Skill 3 for this purpose)\n- For <color=#f8c200>Blade Lineage Identities</color>, apply the following effects:\n· Remove this unit's first Stagger Threshold\n· Final Power +2\n· Deal +30% damage to and take -15% damage from enemies
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>należą do Grzechu Pychy albo nakładają, zyskują lub zużywają Siłę Oddechu bądź Licznik Oddechu</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Przy użyciu Umiejętności Grzechu Pychy <color=#f8c200>zyskuje Siłę Oddechu równą randze Umiejętności</color> oraz Licznik Oddechu +2 (2 razy na turę na Grzesznika; Umiejętności E.G.O liczą się jako ranga 3)\n- Tożsamości <color=#f8c200>z Rodu Ostrza</color> otrzymują następujące efekty:\n· Usunięcie pierwszego Progu Przełamania tej jednostki\n· Moc Końcowa +2\n· Obrażenia zadawane wrogom +30%, otrzymywane -15%

8. [AI · desc] - 인격의 스킬 중 호흡 위력 또는 호흡 횟수를 부여하거나 획득하거나 소모하는 효과가 있는 공격 스킬 또는 오만 속성 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 오만 속성 스킬 사용 시 해당 스킬 등급에 해당하는 호흡 위력을 얻고, 호흡 횟수 2 증가 (수감자당 턴당 2회, E.G.O 스킬은 3등급으로 취급함)\n- 검계 소속 인격이면, 아래 효과 적용\n· 맨 앞의 흐트러짐 구간 1개 제거\n· 최종 위력 +2\n· 적에게 가하는 피해량 +30%, 받는 피해량 -15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5012AllyTwo].desc
   EN: - The Identities' Attack Skills that are Pride Skills, or Attack Skills that apply, gain, or consume Poise deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When using Pride Skills, gain (Skill's Rank) Poise Potency and +2 Poise Count (2 times per turn per Sinner; E.G.O Skills are considered Skill 3 for this purpose)\n- For Blade Lineage Identities, apply the following effects:\n· Remove this unit's first Stagger Threshold\n· Final Power +2\n· Deal +30% damage to and take -15% damage from enemies
   PL: - Umiejętności ataku Tożsamości, które należą do Grzechu Pychy albo nakładają, zyskują lub zużywają Siłę Oddechu bądź Licznik Oddechu, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Przy użyciu Umiejętności Grzechu Pychy zyskuj Siłę Oddechu równą randze Umiejętności oraz Licznik Oddechu +2 (2 razy na turę na Grzesznika; Umiejętności E.G.O liczą się jako ranga 3)\n- Tożsamości z Rodu Ostrza otrzymują następujące efekty:\n· Usunięcie pierwszego Progu Przełamania tej jednostki\n· Moc Końcowa +2\n· Obrażenia zadawane wrogom +30%, otrzymywane -15%

9. [AI · desc] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +8 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 인격이 적과 합 진행 시, 메인 타겟의 <color=#f8c200>속박</color> 2당 합 위력 +1 (최대 2)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffLeiheng1stPhaseForUI].desc ; dataList[id=FavorBuffLeiheng].desc
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +8 Base Offense Level and +8 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 1 random least-owned E.G.O resource (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Gluttony</color> Skills or inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When an Identity Clashes with an enemy, the Identity gains +1 Clash Power for every 2 <color=#f8c200>Bind</color> on the main target (max 2)
   PL: - Każda Tożsamość na polu bitwy <color=#f8c200>usuwa 1 Próg Przełamania</color> i zyskuje +8 do Podstawowego Poziomu Ataku i +8 do Podstawowego Poziomu Obrony (nie kumuluje się)\n- Przy <color=#f8c200>Rezonansie</color> zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 1 losowy najmniej posiadany Zasób E.G.O (2 razy na turę)\n- Umiejętności E.G.O zadają obrażenia +50%\n- Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Rozdarcie</color> albo należą do Grzechu <color=#f8c200>Obżarstwa</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Gdy Tożsamość prowadzi Starcie z wrogiem, zyskuje Moc Starcia +1 za każde 2 <color=#f8c200>Spętania</color> na głównym celu (maks. 2)

10. [AI · desc] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +15 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 2개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>화상, 특수 화상</color>을 부여하거나 <color=#f8c200>분노</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffLeiheng2ndPhaseForUI].desc ; dataList[id=FavorBuffLeihengTwo].desc
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +15 Base Offense Level and +15 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 2 random least-owned E.G.O resources (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Wrath</color> Skills or inflict <color=#f8c200>Burn or Unique Burn</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)
   PL: - Każda Tożsamość na polu bitwy <color=#f8c200>usuwa 1 Próg Przełamania</color> i zyskuje +15 do Podstawowego Poziomu Ataku i +15 do Podstawowego Poziomu Obrony (nie kumuluje się)\n- Przy <color=#f8c200>Rezonansie</color> zyskuj 1 Zasób E.G.O Grzechu, który go wywołał, oraz 2 losowe najmniej posiadane Zasoby E.G.O (2 razy na turę)\n- Umiejętności E.G.O zadają obrażenia +50%\n- Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Podpalenie lub „Specjalne Podpalenie”</color> albo należą do Grzechu <color=#f8c200>Gniewu</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)

11. [AI · desc] - 인격의 스킬 중 <color=#f8c200>침잠 또는 특수 침잠</color>을 부여하거나 <color=#f8c200>우울</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 턴 시작 시, <color=#f8c200>패닉 상태</color>인 적이 취약 3 얻음\n- <color=#f8c200>손가락 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffTwth2ndPhaseForUI].desc
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gloom Skills</color> or <color=#f8c200>Skills that inflict Sinking or 'Unique Sinking'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- Turn Start: Enemies in <color=#f8c200>Panic</color> gain 3 Fragile\n- <color=#f8c200>The Finger-faction Identities</color> deal +15% damage to and take -15% damage from enemies
   PL: - Umiejętności ataku Tożsamości, które <color=#f8c200>nakładają Zatonięcie lub „Specjalne Zatonięcie”</color> albo należą do Grzechu <color=#f8c200>Przygnębienia</color>, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Na początku tury wrogowie w stanie <color=#f8c200>Paniki</color> otrzymują 3 Wrażliwości\n- Tożsamości <color=#f8c200>frakcji Palca</color> zadają wrogom obrażenia +15%, a otrzymują -15%

12. [AI · desc] - 침잠 또는 특수 침잠을 부여하거나 우울 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 손가락 소속 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffTwthTwo].desc
   EN: - Attack Skills that are Gloom Skills or Skills that inflict Sinking or 'Unique Sinking' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- The Finger-faction Identities deal +15% damage to and take -15% damage from enemies
   PL: - Umiejętności ataku, które nakładają Zatonięcie lub „Specjalne Zatonięcie” albo należą do Grzechu Przygnębienia, zadają obrażenia +25% (w przypadku Umiejętności E.G.O zamiast tego obrażenia +100%)\n- Tożsamości frakcji Palca zadają wrogom obrażenia +15%, a otrzymują -15%

13. [AI · summary] 침잠, 특수 침잠, 우울 속성 스킬 피해량 증가
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuffTwthTwo].summary
   EN: Sinking Skills, 'Unique Sinking' Skills, and Gloom Skills deal more damage
   PL: Umiejętności Zatonięcia, „Specjalnego Zatonięcia” i Grzechu Przygnębienia zadają więcej obrażeń

14. [AI · desc] 턴 종료시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 2배로 받음
   źródło: Bufs-BossRaid.json :: dataList[id=RicardoJokeRaid].desc
   EN: Turn End: Lose 1 Stack\nWhile this effect is active, double damage taken from Skills, and double the amount of Stagger threshold raised from Tremor Burst
   PL: Na koniec tury traci 1 ładunek\nDopóki aktywny jest ten efekt, obrażenia od Umiejętności oraz obniżenie Progu Przełamania z Wyładowania Wstrząsu są podwajane

15. [AI · name] 원한 문신
   źródło: Bufs-BossRaid.json :: dataList[id=RicardoTattooRaid].name
   EN: Vengeance Tattoo
   PL: Tatuaż urazy

16. [AI · desc] - 기본값 : 3\n- 자신의 출혈 3당, 가하는 피해량 +5% (최대 30%)\n- 모든 부위가 흐트러짐 상태가 되지 않으며, 출혈로 받는 피해량 -75%\n- 턴 종료 시 1 감소\n- 효과가 소멸할 때 맥동 횟수를 모두 소모
   źródło: Bufs-a1c10p1.json :: dataList[id=Gourmandise].desc
   EN: - Base Stack: 3\n- Deal +5% damage for every 3 Bleed on self (max 30%)\n- All Parts cannot be Staggered; take -75% damage from Bleed\n- Turn End: Lose 1 Stack\n- Consume all Pulsation Count when this effect expires
   PL: - Wartość początkowa: 3\n- Zadaje obrażenia +5% za każde 3 własne Krwawienia (maks. 30%)\n- Żadna Część nie może ulec Przełamaniu; otrzymuje -75% obrażeń od Krwawienia\n- Na koniec tury traci 1 ładunek\n- Gdy efekt znika, zużywa cały Licznik Pulsowania

17. [AI · desc] - 최댓값 : 1\n- 턴 시작 시 E.G.O 침식 상태면, 이번 턴 동안 모든 대상에게 가하는 피해량 -50%\n- 턴 종료 시, 현재 체력의 50%만큼 체력 피해를 받고 소멸 (소수점 버림, 이 효과로 흐트러지지 않음)
   źródło: Bufs-a1c10p1.json :: dataList[id=HorribleTerror].desc
   EN: - Max Stack: 1\n- Turn Start: If this unit is in E.G.O Corrosion state, deal -50% damage to all targets this turn\n- Turn End: This unit takes 50% HP damage; then, this effect expires (rounded down, this effect cannot Stagger this unit)
   PL: - Maks. ładunków: 1\n- Na początku tury, jeżeli jednostka jest w stanie Korozji E.G.O, zadaje wszystkim celom obrażenia -50% w tej turze\n- Na koniec tury otrzymuje obrażenia HP w wysokości 50% obecnego HP i znika (zaokrąglane w dół; ten efekt nie przełamuje jednostki)

18. [AI · desc] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>3이면 해당 턴에 강력한 스킬을 사용함</color></mark></b></u>\n- 흐트러진 대상에게 가하는 피해량 (자신의 꽃잎 x 10)% 만큼 증가\n- 턴 종료시 1 증가
   źródło: Bufs-a1c10p2.json :: dataList[id=AlriunePetal].desc
   EN: Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>At 3 Stacks, use a powerful Skill that turn</color></mark></b></u>\n- Deal +(Petals Stack on self x 10)% damage to Staggered targets\n- Turn End: Gain 1 Stack
   PL: - Maks. ładunków: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Przy 3 ładunkach w tej turze używa potężnej Umiejętności</u></b></mark></color>\n- Zadaje przełamanym celom obrażenia +(Płatki na sobie x 10)%\n- Na koniec tury zyskuje 1 ładunek

19. [AI · desc] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: Bufs-a1c10p2.json :: dataList[id=AlriuneSillage].desc
   EN: - Max Stack: 30\n- Turn End: Take SP damage equal to Stack\n- If this unit took Sinking damage, gain 1 Stack\n- On Tremor Burst, apply 1 ~ 2 Faint Aroma on 3 other random allies\n- At max Stack:\n · Gain 2 Tremor and trigger Tremor Burst on self\n · Take Gloom damage equal to Sinking on self\n · Faint Aroma expires\n · Cannot gain for the rest of the turn\n- On death, apply half of this unit's Faint Aroma Stack randomly between this unit's allies (rounded down)
   PL: - Maks. ładunków: 30\n- Na koniec tury otrzymuje obrażenia Poczytalności równe liczbie ładunków\n- Przy otrzymaniu obrażeń od Zatonięcia zyskuje 1 ładunek\n- Przy Wyładowaniu Wstrząsu nakłada 1–2 „Subtelnego Aromatu” na 3 innych losowych sojuszników\n- Przy Maks. ładunków zyskuje 2 Wstrząsu i wywołuje Wyładowanie Wstrząsu, otrzymuje obrażenia Przygnębienia równe własnemu Zatonięciu, a Subtelny Aromat znika; do końca tury nie można go zyskać\n- Przy śmierci rozdziela losowo między sojuszników połowę własnych ładunków „Subtelnego Aromatu” (zaokrąglane w dół)

20. [AI · desc] - 방어 레벨 +10\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 최대 체력의 50%만큼 체력 회복 (전투당 1회)
   źródło: Bufs-a1c10p2.json :: dataList[id=BuffetGoldenClothes].desc
   EN: - Defense Level +10\n- Turn End: If this unit is Staggered, recover from Stagger and heal 50% HP (once per Encounter)
   PL: - Poziom Obrony +10\n- Na koniec tury, jeżeli jednostka jest przełamana, wychodzi z Przełamania i odzyskuje 50% Maks. HP (1 raz na walkę)

21. [AI · desc] - 자신의 흐트러짐 선 모두 제거\n- 합 위력 +2\n- 침잠으로 받는 정신 피해 -50% (소수점 버림)\n- 턴 종료시 정신력 10 회복, 다음 턴에 신속 5 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>합 승리시 본인과 조력자를 포함한 모든 아군의 정신력 5 회복</color></mark></b></u>
   źródło: Bufs-a1c10p2.json :: dataList[id=FlowerLaurelWreath].desc
   EN: - Remove all Stagger Thresholds\n- Clash Power +2\n- Take -50% SP damage from Sinking (rounded down)\n- Turn End: Heal 10 SP and gain 5 Haste next turn\n- <color=#ff6000><mark color=#ff000040><b><u>Clash Win: Heal 5 SP for all allies including this unit and Assist Units</color></mark></b></u>
   PL: - Usuwa wszystkie Progi Przełamania\n- Moc Starcia +2\n- Otrzymuje -50% obrażeń Poczytalności od Zatonięcia (zaokr. w dół)\n- Na koniec tury odzyskuje 10 Poczytalności i 5 Pośpiechu w następnej turze\n- <color=#ff6000><mark color=#ff000040><b><u>Po wygranej w Starciu wszyscy sojusznicy (łącznie z Wsparciem) odzyskują 5 Poczytalności</u></b></mark></color>

22. [AI · desc] - 기본 위력 +1, 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 자신의 출혈 3당, 가하는 피해량 +5% (최대 30%), 대상의 체력 회복량 +10% (최대 100%, 소수점 버림)\n- 흐트러짐 상태가 되지 않으며, 출혈로 받는 피해량 -90% (강제 흐트러짐 제외)\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c10p2.json :: dataList[id=GourmandiseAlly].desc
   EN: - Base Power +1, convert all Coins on all Skills into Unbreakable Coins\n- Deal +5% damage for every 3 Bleed on self (max 30%); heal +10% more HP on target (max 100%, rounded down)\n- Cannot be Staggered; take -90% damage from Bleed (excluding forced Staggers)\n- Turn End: Lose 1 Stack
   PL: - Moc Bazowa +1, wszystkie Monety wszystkich Umiejętności stają się Niezniszczalnymi Monetami\n- Zadaje obrażenia +5% za każde 3 własne Krwawienia (maks. 30%); leczy cele o 10% więcej HP (maks. 100%, zaokrąglane w dół)\n- Nie może ulec Przełamaniu; otrzymuje -90% obrażeń od Krwawienia (z wyłączeniem wymuszonych Przełamań)\n- Na koniec tury traci 1 ładunek

23. [AI · desc] - 위력 최댓값 : 6\n- 횟수 최댓값 : 2\n- <color=#ff6000><mark color=#ff000040><b><u>피격 시 위력 1 감소</color></mark></b></u> (스킬당 1회)\n- 턴 종료 시 횟수 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>위력이나 횟수가 0이 되면 소멸</color></mark></b></u>\n- 흐트러짐 상태가 되지 않음\n- 일방 공격 시 가하는 피해량 +100%\n- 받는 피해량 -100%
   źródło: Bufs-a1c10p2.json :: dataList[id=HideBlackYarn].desc
   EN: - Max Potency: 6\n- Max Count: 2\n- <color=#ff6000><mark color=#ff000040><b><u>When hit, lose 1 Potency</color></mark></b></u> (once per Skill)\n- Turn End: Lose 1 Count\n- <color=#ff6000><mark color=#ff000040><b><u>Expires if Potency or Count reaches 0</color></mark></b></u>\n- Cannot be Staggered\n- On Unopposed Attack, deal +100% damage\n- Take -100% damage
   PL: - Maks. Siły: 6\n- Maks. licznika: 2\n- <color=#ff6000><mark color=#ff000040><b><u>Przy trafieniu traci 1 Siły</u></b></mark></color> (1 raz na Umiejętność)\n- Na koniec tury traci 1 Licznika\n- <color=#ff6000><mark color=#ff000040><b><u>Znika, gdy Siła lub Licznik osiągną 0</u></b></mark></color>\n- Nie może ulec Przełamaniu\n- Przy Ataku Jednostronnym zadaje obrażenia +100%\n- Otrzymuje obrażenia -100%

24. [AI · desc] - 위력 최댓값 : 999\n- 횟수 기본값 : 2\n- 흐트러짐 면역\n- 턴 시작시 수치만큼 부위가 보호막 얻음\n- 이 효과는 보호막 관리 효과로 취급됨\n- 보호막이 감소하면 수치도 감소함\n- 턴 종료시 횟수 1 감소
   źródło: Bufs-a1c10p2.json :: dataList[id=NoirShieldUp].desc
   EN: - Max Potency: 999\n- Base Count: 2\n- Cannot be Staggered\n- Turn Start: The Part gains Shield equal to Stack\n- This effect counts as a "Shield Management" effect\n- Lose Stack when losing Shield\n- Turn End: Lose 1 Count
   PL: - Maks. Siły: 999\n- Początkowy Licznik: 2\n- Nie może ulec Przełamaniu\n- Na początku tury Część zyskuje Tarczę równą liczbie ładunków\n- Ten efekt liczy się jako efekt zarządzania Tarczą\n- Gdy traci Tarczę, traci też ładunki\n- Na koniec tury traci 1 Licznika

25. [AI · desc] - 최댓값 : 2\n- 진동 폭발로 받는 피해량, 흐트러짐 피해량 -90%\n- 가하는 피해량 +20%\n- 턴 종료시 1 감소
   źródło: Bufs-a1c10p2.json :: dataList[id=VibrationResonance].desc
   EN: - Max Stack: 2\n- Take -90% damage from Tremor Burst; -90% to Stagger Threshold raised\n- Deal +20% damage\n- Turn End: Lose 1 Stack
   PL: - Maks. ładunków: 2\n- Otrzymuje -90% obrażeń od Wyładowania Wstrząsu i -90% obniżenia Progu Przełamania\n- Zadaje obrażenia +20%\n- Na koniec tury traci 1 ładunek

26. [AI · desc] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 5)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].desc
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 5%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. ładunków: 9\n- Gdy ten efekt zostaje wywołany przez „Sąd...! Wyrok...! Potępienie...!”, <color=#ff6000><mark=#ff000040><b><u>otrzymuje obrażenia stałe równe (ładunki x 5)% Maks. HP</u></b></mark></color> (min. 10)\n· Na początku walki, jeżeli wyposażono Umiejętności obrony, otrzymywane obrażenia maleją o połowę i ten efekt nie pozbawia życia ani nie przełamuje

27. [AI · desc] - 최댓값 : 9\n- '시지프 시스템을 진짜 망가트리려고?'로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 10)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].desc
   EN: - Max Stack: 9\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 10%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. ładunków: 9\n- Gdy ten efekt zostaje wywołany przez „Czy naprawdę próbujesz zepsuć System Sisyphe?”, <color=#ff6000><mark=#ff000040><b><u>otrzymuje obrażenia stałe równe (ładunki x 10)% Maks. HP</u></b></mark></color> (min. 10)\n· Na początku walki, jeżeli wyposażono Umiejętności obrony, otrzymywane obrażenia maleją o połowę i ten efekt nie pozbawia życia ani nie przełamuje

28. [AI · desc] - 최댓값 : 9\n- 전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>수치가 9</u></b></mark></color>이면, 이번 턴 동안 이 효과를 보유한 수감자가 신부에게 <color=#ff6000><mark=#ff000040><b><u>공격 적중 시 자신의 최대 체력 2%만큼 고정 체력 피해</u></b></mark></color>를 입음 (이 효과로 흐트러지지 않음)\n- ‘시지프 시스템을 진짜 망가트리려고?’로 인하여 이 효과가 발동될 때, 수치만큼 침잠 얻고 (수치 x 2)만큼 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].desc
   EN: - Max Stack: 9\n- Combat Start: <color=#ff6000><mark=#ff000040><b><u>At 9 Stacks, On Hit against the Chaplain</u></b></mark></color>, the Sinner who has this effect for this turn <color=#ff6000><mark=#ff000040><b><u>takes fixed damage equal to 2% of max HP</u></b></mark></color> (this effect cannot Stagger this unit)\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", gain Sinking equal to Stack and raise Stagger Threshold by (Stack x 2)
   PL: - Maks. ładunków: 9\n- Na początku walki przy <color=#ff6000><mark=#ff000040><b><u>9 ładunkach</u></b></mark></color> Grzesznik posiadający ten efekt w tej turze <color=#ff6000><mark=#ff000040><b><u>otrzymuje przy trafieniu atakiem w Kapłana obrażenia HP stałe równe 2% Maks. HP</u></b></mark></color> (ten efekt nie przełamuje)\n- Gdy ten efekt zostaje wywołany przez „Czy naprawdę próbujesz zepsuć System Sisyphe?”, zyskuje Zatonięcie równe liczbie ładunków i podnosi Próg Przełamania o (ładunki x 2)

29. [AI · summary] 발동 시 침잠 얻음, 흐트러짐 손상\n최대 수치면 공격 적중 시 고정 피해 입음
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].summary
   EN: When activated, gain Sinking and raise Stagger Threshold\nAt max Stack, take fixed damage when hit
   PL: Po wywołaniu zyskuje Zatonięcie i podnosi Próg Przełamania\nPrzy Maks. ładunków otrzymuje obrażenia stałe przy trafieniu

30. [AI · desc] - 최댓값: 5\n- 수치당 합 위력 +1\n- 수치당 스킬로 받는 피해량 +10%\n- 턴 시작시 4이상이면, 아래 효과 적용\n· 모든 흐트러짐 선 제거\n· 흐트러짐 시 흐트러짐 상태 해제\n· 슬롯 가중치 +1
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneBlueprint].desc
   EN: - Max Stack: 5\n- Clash Power +1 for every Stack\n- Take +10% damage from Skills for every Stack\n- Turn Start: At 4+ Stacks, apply the following effects:\n · Remove all Stagger Thresholds\n · When Staggered, recover from Stagger\n · Slot Weight +1
   PL: - Maks. ładunków: 5\n- Moc Starcia +1 za każdy ładunek\n- Otrzymuje obrażenia +10% od Umiejętności za każdy ładunek\n- Na początku tury przy 4 lub więcej ładunkach stosowane są następujące efekty:\n· Usunięcie wszystkich Progów Przełamania\n· Po Przełamaniu wychodzi z Przełamania\n· Waga Slotu +1

31. [AI · desc] - <color=#ff6000><mark color=#ff000040><b><u>자신의 코인 앞면 확률 100% 고정</color></mark></b></u>\n- 자신과 합을 진행하거나 자신을 공격하는 <color=#ff6000><mark color=#ff000040><b><u>대상의 스킬 더하기 코인 뒷면 확률 100% 고정</color></mark></b></u>\n· 빼기 코인이면, 앞면 코인 확률 100% 고정\n- 포착 스킬 장착 또는 흐트러짐 시 효과 해제
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneManager].desc
   EN: - <color=#ff6000><mark color=#ff000040><b><u>This unit has 100% chance to flip Heads</color></mark></b></u>\n- Targets Clashing with or attacking this unit have <color=#ff6000><mark color=#ff000040><b><u>100% chance to flip Tails for Plus Coins</color></mark></b></u>\n · The said units' Minus Coins have 100% chance to flip Heads\n- Remove this effect upon equipping the "Focusing" Skill, or if this unit becomes Staggered
   PL: - <color=#ff6000><mark color=#ff000040><b><u>Szanse na Awers własnych Monet zamrożone na 100%</u></b></mark></color>\n- Cele prowadzące z nim Starcie lub atakujące go mają <color=#ff6000><mark color=#ff000040><b><u>Monety Plus o zamrożonych szansach na Rewers wynoszących 100%</u></b></mark></color>\n· Monety Minus tych jednostek mają 100% szans na Awers\n- Efekt znika po wyposażeniu Umiejętności „Skupienie” lub gdy jednostka zostanie przełamana

32. [AI · desc] - 이 효과 획득 시 대상의 모든 부정적인 효과 제거\n- 정신력을 45로 고정\n· 빼기 코인을 사용하는 인격일 경우, 정신력을 -30으로 고정\n- 흐트러짐 상태가 되지 않음\n- 잔느의 페이즈 변경 시 제거
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartner].desc
   EN: - Targets that gain this effect lose all negative effects\n- Fix SP to 45\n · For Minus Coin Identities, fix SP to -30\n- Cannot be Staggered\n- Remove this effect when Jeanne enters a new phase
   PL: - Przy zdobyciu tego efektu cel traci wszystkie negatywne efekty\n- Zamraża Poczytalność na 45\n· Dla Tożsamości używających Monet Minus zamraża Poczytalność na -30\n- Nie może ulec Przełamaniu\n- Znika, gdy Jeanne zmienia fazę

33. [AI · desc] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, (수치 x 2)만큼 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].desc
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", raise Stagger Threshold by (Stack x 2)
   PL: - Maks. ładunków: 9\n- Gdy ten efekt zostaje wywołany przez „Sąd...! Wyrok...! Potępienie...!”, podnosi Próg Przełamania o (ładunki x 2)

34. [AI · summary] 발동 시 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].summary
   EN: When activated raise Stagger Threshold
   PL: Po wywołaniu podnosi Próg Przełamania

35. [AI · desc] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 간수와 합 진행 시,\n· 합 위력 +1\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 20%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 2개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].desc
   EN: Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- When Clashing against the Warden:\n · Clash Power +1\n · Deal +(missing HP percentage on self / 2)% damage (max 20%)\n · On Clash Win, gain 1 E.G.O resource for each of the 2 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeżeli w tej walce przeżywa co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Podczas Starcia ze Strażnikiem:\n· Moc Starcia +1\n· Zadaje obrażenia +(procent utraconego HP na sobie / 2)% (maks. 20%)\n· Po wygranym Starciu zyskuje w sumie 2 Zasoby E.G.O — po 1 Zasobie losowego Grzechu spośród najmniej posiadanych\n- Przy otrzymaniu obrażeń, które przełamałyby go, nie zostaje przełamany i usuwa dany Próg Przełamania; następnie w następnej turze zyskuje 1 Wzrost Mocy Ataku (bez limitu na walkę)\n- Nie może się wycofać

36. [AI · summary] 간수와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].summary ; dataList[id=MeursaultBuffWarderSecondPhase].summary
   EN: Gain Clash Power and deal more damage when Clashing with the Warden\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: - Podczas Starcia ze Strażnikiem Moc Starcia i obrażenia rosną\n- Nie zostaje przełamany; gdy żyją inni sojusznicy, nie ginie

37. [AI · desc] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +1\n- 간수와 합 진행 시,\n· 합 위력 +2\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 40%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 2 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].desc
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +1\n- When Clashing against the Warden:\n · Clash Power +2\n · Deal +(missing HP percentage on self / 2)% damage (max 40%)\n · On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 2 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeżeli w tej walce przeżywa co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i Maks. Szybkość +1\n- Podczas Starcia ze Strażnikiem:\n· Moc Starcia +2\n· Zadaje obrażenia +(procent utraconego HP na sobie / 2)% (maks. 40%)\n· Po wygranym Starciu zyskuje w sumie 3 Zasoby E.G.O — po 1 Zasobie losowego Grzechu spośród najmniej posiadanych\n- Przy otrzymaniu obrażeń, które przełamałyby go, nie zostaje przełamany i usuwa dany Próg Przełamania; następnie w następnej turze zyskuje 2 Wzrostu Mocy Ataku (bez limitu na walkę)\n- Nie może się wycofać

38. [AI · desc] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +3\n- 최종 위력 +3, 피해량 +30%\n- 신부와 합 진행 시,\n· 피해량 +(자신의 잃은 체력 비율)% (최대 90%)\n· 합 승리 시, 정신력 8 회복\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 5개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 3 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].desc
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +3\n- Final Power +3 and deal +30% damage\n- When Clashing against the Chaplain:\n · Deal +(missing HP percentage on self)% damage (max 90%)\n · On Clash Win, heal 8 SP\n · On Clash Win, gain 1 E.G.O resource for each of the 5 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 3 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeżeli w tej walce przeżywa co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i Maks. Szybkość +3\n- Moc Końcowa +3, zadaje obrażenia +30%\n- Podczas Starcia z Kapłanem:\n· Zadaje obrażenia +(procent utraconego HP na sobie)% (maks. 90%)\n· Po wygranym Starciu odzyskuje 8 Poczytalności\n· Po wygranym Starciu zyskuje w sumie 5 Zasobów E.G.O — po 1 Zasobie losowego Grzechu spośród najmniej posiadanych\n- Przy otrzymaniu obrażeń, które przełamałyby go, nie zostaje przełamany i usuwa dany Próg Przełamania; następnie w następnej turze zyskuje 3 Wzrostu Mocy Ataku (bez limitu na walkę)\n- Nie może się wycofać

39. [AI · summary] 신부와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].summary
   EN: Gain Clash Power and deal more damage when Clashing with the Chaplain\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: - Podczas Starcia z Kapłanem Moc Starcia i obrażenia rosną\n- Nie zostaje przełamany; gdy żyją inni sojusznicy, nie ginie

40. [AI · desc] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 해당 턴 종료 시 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].desc
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, and this effect expires at Turn End
   PL: - Maks. ładunków: 9\n- Na początku tury, jeżeli jednostka posiada ten efekt, zmienia się w stan <color=#ff6000><mark=#ff000040><b><u>Przełamania</u></b></mark></color>\n· Po wywołaniu tego efektu znika na koniec tury\n· Jeżeli posiada Tętnienie, nie zostaje nim przełamany i znika na koniec tej tury

41. [AI · summary] 턴 시작 시 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].summary
   EN: Turn Start: Become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered
   PL: Na początku tury zmienia się w stan Przełamania\nPosiadając Tętnienie, nie zostaje przełamany

42. [AI · desc] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>현재 체력의 50%만큼 고정 피해</u></b></mark></color>를 입고 <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 받는 피해가 절반으로 줄어들며, 해당 턴 종료 시 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].desc
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to 50% current HP</u></b></mark></color> and become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, halve damage taken, and this effect expires at Turn End
   PL: - Maks. ładunków: 9\n- Na początku tury, jeżeli jednostka posiada ten efekt, <color=#ff6000><mark=#ff000040><b><u>otrzymuje obrażenia stałe równe 50% obecnego HP</u></b></mark></color> i zmienia się w stan <color=#ff6000><mark=#ff000040><b><u>Przełamania</u></b></mark></color>\n· Po wywołaniu tego efektu znika na koniec tury\n· Jeżeli posiada Tętnienie, nie zostaje nim przełamany, otrzymywane obrażenia maleją o połowę, a efekt znika na koniec tej tury

43. [AI · summary] 턴 시작 시 고정 피해 입고 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않고 피해 절반
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].summary
   EN: Turn Start: Take fixed damage and become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered and take only half damage
   PL: Na początku tury otrzymuje obrażenia stałe i zmienia się w stan Przełamania\nPosiadając Tętnienie, nie zostaje przełamany i otrzymuje tylko połowę obrażeń

44. [AI · desc] - 진동 폭발 시 진동 위력의 (60 + 공격자의 충전 위력 또는 특수 충전 x 8)%만큼\n나태 피해를 입고 횟수 1 감소 (최대 120%)\n· 르누아르 소속 캐릭터의 스킬, 패시브 효과로 진동 폭발 시 이 효과로 횟수가 감소하지 않음\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].desc
   EN: - On Tremor Burst, take Sloth Damage equal to (60 + sum of Charge Potency or Unique Charge on the attacker x 8)% of Tremor Potency, and reduce the Count by 1 (max 120%)\n · When "Le Noir" units' Skills and Passives trigger Tremor Burst, the above effect does not reduce the Count\n- When hit by Tremor Burst Skills, raise Stagger Threshold by this effect's Potency\n- Turn End: Lose 1 Count\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wyładowaniu Wstrząsu otrzymuje obrażenia Lenistwa równe (60 + suma Siły Ładunku lub Specjalnego Ładunku atakującego x 8)% Siły Wstrząsu\ni traci 1 Licznika (maks. 120%)\n· Gdy Wyładowanie Wstrząsu wywołują Umiejętności lub umiejętności pasywne jednostek z Le Noir, ten efekt nie zmniejsza Licznika\n- Przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu podnosi Próg Przełamania o Siłę tego efektu\n- Na koniec tury traci 1 Licznika\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Siłę i Licznik Wstrząsu)

45. [AI · summary] 진동 폭발 시 나태 피해 입음\n진동 폭발 스킬로 피격 시 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].summary
   EN: On Tremor Burst, take Sloth Damage\nWhen hit by Skills that trigger Tremor Burst, raise Stagger Threshold
   PL: Przy Wyładowaniu Wstrząsu otrzymuje obrażenia Lenistwa\nPrzy trafieniu Umiejętnościami z Wyładowaniem Wstrząsu podnosi Próg Przełamania

46. [AI · desc] 턴 종료 시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 3배로 받음.\n이 효과가 사라질 때 흐트러짐 상태가 아닌 경우, 다음 턴 시작 시 피해량 증가 5를 얻음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBi].desc
   EN: - Turn End: Lose 1 Stack\n- While this effect is active, triple the damage taken from Skills and the amount of Stagger Threshold raised from Tremor Burst\n- If this unit is not Staggered when this effect expires, gain 5 Damage Up at the next Turn Start
   PL: Na koniec tury traci 1 ładunek\nDopóki aktywny jest ten efekt, obrażenia od Umiejętności oraz obniżenie Progu Przełamania z Wyładowania Wstrząsu są potrajane.\nJeżeli przy znikaniu tego efektu jednostka nie jest przełamana, na początku następnej tury zyskuje 5 Wzrostu Obrażeń

47. [AI · desc] 수치가 3이 되면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBc].desc
   EN: At 3+ value, this unit becomes staggered.
   PL: Przy wartości 3 lub większej jednostka zostaje przełamana.

48. [AI · name] 맹목
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBc].name
   EN: Blind Obsession
   PL: Ślepa Obsesja

49. [AI · desc] 포획 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBk].desc
   EN: If inflicted against a target with Capture, Stagger target
   PL: Jeśli nadany na cel posiadający Pojmanie, cel popada w stan Przełamania

50. [AI · summary] 조건 만족 시 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBk].summary ; dataList[id=AaCePcBl].summary
   EN: Stagger target under certain conditions
   PL: Przy spełnieniu warunków cel popada w stan Przełamania

51. [AI · desc] 결박 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBl].desc
   EN: If inflicted against a target with Tangle, Stagger target
   PL: Jeśli nadany na cel posiadający Splecenie, cel popada w stan Przełamania

52. [AI · desc] 턴 시작 시 수치 1당 정신력 3 회복.\n회피 실패 시, 죄책감의 무게 스킬 사용 시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBo].desc
   EN: Turn Start: Heal 3 SP per value.\nDecreases when using Weight of Guilt after failing Evade.\nTurn End: If at 0, get Staggered.
   PL: Na początku tury odzyskuje 3 Poczytalności za wartość.\nMaleje przy nieudanym Uniku i użyciu „Ciężaru Poczucia Winy”.\nNa koniec tury przy 0 — Przełamanie.

53. [AI · desc] 턴 시작 시 수치 5당 보호 1 얻음.\n사냥감의 징표 가 있는 대상과의 합 패배 시 합에서 파괴된 코인 수만큼 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBp].desc
   EN: Turn Start: Gain 1 Protection for every 5 value.\nDecreases for every Coin destroyed in Clash against targets with Prey Mark.\nTurn End: If at 0, get Staggered.
   PL: Na początku tury zyskuje 1 Ochrony za każde 5 wartości.\nMaleje o liczbę Monet zniszczonych w Starciu z celem posiadającym „Piętno Zdobyczy”.\nNa koniec tury przy wartości 0 jednostka zostaje przełamana.

54. [AI · desc] 턴 종료 시 보호막이 남아있으면 수치 증가\n턴 종료 시 보호막이 없거나 탈색된 참회 스킬 사용시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBq].desc
   EN: Turn End: Gain value if Shielded\nTurn End: Lose value when without Shield or when using Bleached Atonement.\nTurn End: At 0, get Staggered.
   PL: Na koniec tury, gdy jest Tarcza, wartość rośnie\nNa koniec tury maleje bez Tarczy lub przy użyciu „Wybielonej Pokuty”.\nNa koniec tury przy 0 — Przełamanie.

55. [AI · desc] 피격 시 피해만큼 수치 감소.\n턴 종료 시 사라지지 않음.\n에이헤브가 1페이즈일 때, 턴 종료 시 수치가 0이 되면 다음 턴에 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBr].desc
   EN: Reduce value by the amount of damage taken.\nDoes not expire at the end of the turn.\nTurn End: If this value becomes 0 during Ahab's 1st phase, get Staggered next turn.
   PL: Wartość maleje o wielkość otrzymanych obrażeń.\nNie znika na koniec tury.\nGdy Ahab znajduje się w 1. fazie, jeśli wartość osiągnie 0 na koniec tury, w następnej turze popada w stan Przełamania.

56. [AI · desc] - 우울 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 정신력 피해 3, 자신은 침잠 횟수를 1 얻고, 다음 턴에 공격 레벨 증가 1 얻음 (턴 당 최대 9회 발동)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].desc
   EN: - Gloom Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: inflict 3 SP damage on the attacker, gain 1 Sinking Count, and gain 1 Offense Level Up next turn (9 times per turn)
   PL: - Odporność na Przygnębienie +0,3\n- Pozostałe odporności -0,5\n- Przy trafieniu zadaje atakującemu 3 obrażeń Poczytalności, zyskuje 1 Licznik Zatonięcia i 1 Wzrostu Poziomu Ataku na następną turę (maks. 9 razy na turę)

57. [AI · name] 폭발하는 우울
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].name
   EN: Explosive Gloom
   PL: Wybuchowa Przygnębienie

58. [AI · summary] 우울 속성에만 취약해짐.\n피격 시 정신력 피해 3, 자신은 침잠 횟수를 1 얻고, 다음 턴에 공격 레벨 증가 1 얻음.
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].summary
   EN: Resistance to Gloom(and only Gloom) becomes Fatal.\nWhen hit: Inflict 3 SP damage on the attacker, gain 1 Sinking Count, and gain 1 Offense Level Up next turn.
   PL: Odporność na Przygnębienie (i wyłącznie na Przygnębienie) staje się śmiertelna.\nPrzy trafieniu zadaje atakującemu 3 obrażeń Poczytalności, zyskuje 1 Licznika Zatonięcia i w następnej turze 1 Wzrost Poziomu Ataku.

59. [AI · desc] - 질투 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 공격 레벨 증가 1, 출혈 2, 출혈 횟수 2 부여, 다음 턴에 방어 레벨 감소 1 얻음 (턴 당 최대 9회 발동)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBb].desc
   EN: - Envy Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: apply 1 Offense Level Up, inflict 2 Bleed, and 2 Bleed Count on attacker, and gain 1 Defense Level Down next turn (9 times per turn)
   PL: - Odporność na Zazdrość +0,3\n- Pozostałe odporności -0,5\n- Przy trafieniu nakłada na atakującego 1 Wzrost Poziomu Ataku, 2 Siły Krwawienia i 2 Liczniki Krwawienia, a w następnej turze zyskuje 1 Spadek Poziomu Obrony (maks. 9 razy na turę)

60. [AI · name] 폭발하는 질투
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBb].name
   EN: Explosive Envy
   PL: Wybuchowa Zazdrość

61. [AI · desc] - 최대 3\n- 턴 종료시 1 증가\n- 턴 종료 시 다음 턴에 속박을 수치만큼 얻음.\n- 턴 종료 시 수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.\n소멸하지 않음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBc].desc
   EN: - Max 3\n- Turn End: increases by 1\n- Turn End: gain Bind equal to the Value of this effect.\n- Turn End: if at 3 Value, become Staggered for the rest of the Encounter.\nDoes not expire.
   PL: - Maks. 3\n- Na koniec tury rośnie o 1\n- Na koniec tury zyskuje w następnej turze Spętanie równe wartości.\n- Na koniec tury, przy wartości 3, popada w stan Przełamania na resztę walki.\nNie znika.

62. [AI · summary] 다음 턴에 속박을 수치만큼 얻음.\n수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBc].summary
   EN: Gain Bind equal to the Value next turn.\nIf at 3 Value, become Staggered for the rest of the Encounter.
   PL: W następnej turze zyskuje Spętań w liczbie wartości.\nPrzy wartości 3 przechodzi w stan Przełamania na resztę walki.

63. [AI · desc] 특정 조건에서 턴 종료시 3이상이면, 다음 턴에 모든 부위가 흐트러짐 상태가 됨.\n사슬 부위에 취약을 3 얻고 소멸함.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBf].desc
   EN: Under a certain condition, and at 3+ Value at Turn End, all Parts become Staggered next turn.\nExpires after applying 3 Fragile to the Chain Part
   PL: - Przy określonym warunku, przy wartości 3+ na koniec tury, wszystkie części przechodzą w Przełamanie w następnej turze.\nNakłada 3 Wrażliwości na część Łańcucha i znika

64. [AI · desc] - (수치 X 0.2)만큼 모든 죄악 속성 내성 증가\n- 수치가 3이 되면 흐트러짐 상태가 된다.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBn].desc
   EN: - Every Sin Affinity Resistance is increased by (Value x 0.2)\n- At 3 Value, become Staggered.
   PL: - Zwiększa odporność na wszystkie Grzechy o (wartość x 0,2)\n- Przy wartości 3 przechodzi w stan Przełamania.

65. [AI · name] 경혈
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor].name
   EN: Hardblood
   PL: Twarda krew

66. [AI · desc] - 최댓값: 3\n- 턴 종료 시 파열 2, 파열 횟수 2 증가\n- 턴 종료 시 수치가 1 이상이면, 다음 턴에 속도가 1로 고정됨.\n- 턴 종료 시 수치가 2가 되면, 20의 탐식 피해를 입음.\n- 턴 종료 시 수치가 3이 되면, 다음 턴에 강제 흐트러짐 상태가 됨.  버프 제거 및 연결된 가시 올가미 제거됨.\n- 턴 시작 시 1 증가
   źródło: Bufs-a1c7p3.json :: dataList[id=ThornNoose].desc
   EN: - Max Stack: 3\n- Turn End: gain 2 Rupture and +2 Rupture Count\n- Turn End: at 1+ Stack, fix this unit's Speed to 1.\n- Turn End: at 2 Stack, take 20 Gluttony damage.\n- Turn End: at 3 Stack, become forcibly Staggered next turn. This effect and the connected Barbed Lasso both expire.\n- Gain 1 at Turn Start
   PL: - Maks. 3 stosów\n- Na koniec tury zyskuje 2 Siły Rozdarcia i 2 Licznika Rozdarcia\n- Na koniec tury przy 1+ stosach Szybkość w następnej turze wynosi 1.\n- Na koniec tury przy 2 stosach otrzymuje 20 obrażeń Obżarstwa.\n- Na koniec tury przy 3 stosach przechodzi w wymuszone Przełamanie w następnej turze; efekt i połączone Kolczaste Lasso znikają.\n- Na początku tury rośnie o 1

67. [AI · desc] 기본값: 4\n- 주살\n- 속박이 3 이상 있는 상태에서 파열이 발동될 때, 1 감소.\n- 수치 감소 시 10만큼 흐트러짐 손상\n- 수치가 0이 될 때, 파열 위력만큼 흐트러짐 손상. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstStop].desc
   EN: Base Stack: 4\n- Deathrite\n- When getting Rupture triggered while this unit has 3+ Bind, lose 1 Stack\n- When losing Stacks, raise this unit's Stagger Threshold by 10\n- At 0 Stack, raise this unit's Stagger Threshold by Rupture Potency on self, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 4\n- Obrzęd Śmierci\n- Gdy wywołane zostaje Rozdarcie, a jednostka ma 3 lub więcej Spętań, maleje o 1.\n- Przy utracie wartości podnosi Próg Przełamania o 10\n- Przy wartości 0 podnosi Próg Przełamania o Siłę Rozdarcia, po czym znika\n- ※ Ten efekt nie odnawia się.

68. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)
   źródło: Bufs-a1c8p3.json :: dataList[id=DisengageCombat].desc
   EN: - Turn End: recover from Stagger and escape from the Encounter (excluding forced Staggers; does not count as death)
   PL: - Na koniec tury dochodzi do siebie po przełamaniu i opuszcza walkę (poza wymuszonym przełamaniem; nie liczy się jako śmierć)

69. [AI · desc] - 홍루의 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Ai].desc
   EN: - Hong Lu's Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +3\n- Po wygranej w Starciu sojusznik (łącznie z tą jednostką) z najniższą Poczytalnością regeneruje 5 Poczytalności\n- Po śmierci sojusznika pozostali sojusznicy zyskują na koniec tury 1 Wzrost Mocy Ataku w następnej turze (raz na turę)\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

70. [AI · desc] - 홍루의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Le].desc
   EN: - Hong Lu's Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +1\n- Po wygranej w Starciu sojusznik (łącznie z tą jednostką) z najniższą Poczytalnością regeneruje 5 Poczytalności\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

71. [AI · desc] - 홍루의 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Nu].desc
   EN: - Hong Lu's Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +5\n- Na początku każdej tury wszyscy sojusznicy regenerują 5 Poczytalności (łącznie z tą jednostką)\n- Po śmierci sojusznika pozostali sojusznicy zyskują na koniec tury 1 Wzrost Mocy Ataku w następnej turze (raz na turę)\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\n- Zadawane obrażenia rosną o 30% łącznie utraconego procentu HP w tej walce (maks. 100%)\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

72. [AI · desc] - 홍루의 합 위력 +1\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi].desc
   EN: - Hong Lu's Clash Power +1\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Starcia Hong Lu +1\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\n- Jednorazowo unieważnia przemianę w Jadeit; w Starciu z Umiejętnością przemieniającą w Jadeit Moc Starcia +5; po wygranej nie następuje przemiana, przełamanie zostaje wyleczone, Poczytalność Jia Mu maleje o 10, a Jia Mu otrzymuje 2 Wrażliwości\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

73. [AI · desc] - 합 위력 +1\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi_Mirror].desc
   EN: - Clash Power +1\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Starcia +1\n- Raz w tej fazie nie staje się Jadeitem. W Starciu z Umiejętnościami zamieniającymi w Jadeit Moc Starcia +5; przy wygranej w takim Starciu nie staje się Jadeitem, dochodzi do siebie z Przełamania, Poczytalność Jia Mu spada o 10, a Jia Mu otrzymuje 2 Wrażliwości\nWygrana w Starciu z Jia Mu: zyskuje po 1 zasobu E.G.O losowych atrybutów spośród 3 najmniej posiadanych, łącznie 3 zasoby

74. [AI · desc] - 가모의 특정 스킬에 피격 시 흡수 당함\n- 이 효과가 가모에게 부여된 경우, 수치당 취약 1 얻고, 수치가 5면, 흐트러짐 상태가 됨
   źródło: Bufs-a1c8p3.json :: dataList[id=ImperfectEternalLife].desc
   EN: - Absorbed when struck by certain Skills of Jia Mu\n- If this effect was inflicted against Jia Mu, gain 1 Fragile per Stack; at 5 Stack, become Staggered
   PL: - Jest absorbowany przy trafieniu określonymi Umiejętnościami Jia Mu\n- Jeżeli ten efekt nałożono na Jia Mu, zyskuje 1 Wrażliwości za każdy stos; przy 5 stosach przechodzi w stan Przełamania

75. [AI · desc] - 진동 폭발 시 (진동 위력과 화상 위력의 합/2)만큼 분노 피해를 입고 화상 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c8p3.json :: dataList[id=VibrationIgnition].desc
   EN: - On Tremor Burst, take Wrath Damage equal to (sum of Tremor Potency and Burn Potency / 2), and lose 1 Burn Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wyładowaniu Wstrząsu otrzymuje obrażenia Gniewu równe (suma Siły Wstrząsu i Siły Podpalenia / 2) i traci 1 Licznika Podpalenia\n- Przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu podnosi Próg Przełamania o Siłę tego efektu\n- Po zakończeniu tury traci 1 Licznika\n(Działa tak samo jak zwykły Wstrząs wobec efektów zwiększających lub zmniejszających Siłę i Licznik Wstrząsu)

76. [AI · name] 퍼져나가는 우울
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971b].name
   EN: Propagating Gloom
   PL: Rozprzestrzeniająca się Przygnębienie

77. [AI · desc] 최댓값 : 4\n체력이 0이 되는 피해를 받으면, 80% 확률로 해당 피해를 받지 않고, 체력을 60 회복, 흐트러짐 해제하고 이 버프 소멸\n\n아래 상황에서는 사망 방지 및 회복 효과가 발동하지 않음\n- 피격 시 코인 피해량이 자신의 최대 체력을 초과\n- 체력 회복 감소 효과를 보유\n턴 종료시 수치 1 감소
   źródło: Bufs-a1c9116.json :: dataList[id=Persistent].desc
   EN: Max Stack: 4\nWhen taking lethal damage, 80% chance to not take that damage, heal 60 HP, recover from Stagger, and lose this effect\n\nThe above effects do not activate under the following conditions:\n- When the Coin damage taken exceeds this unit's max HP\n- When this unit has the HP Healing Down effect\nReduced by 1 at Turn End
   PL: Maks. stosów: 4\nGdy otrzymuje obrażenia redukujące HP do 0, z 80% szansą nie otrzymuje ich, leczy 60 HP, wychodzi z Przełamania i traci ten buff\n\nPoniższe efekty nie działają w następujących sytuacjach:\n- Gdy obrażenia Monety przy trafieniu przekraczają Maks. HP\n- Gdy posiada efekt obniżenia Leczenia HP\nNa koniec tury traci 1 stos

78. [AI · name] 피갈망
   źródło: Bufs-a1c971.json :: dataList[id=BloodthirstHard].name ; dataList[id=Bloodthirst].name
   EN: Yearning for Blood
   PL: Głód krwi

79. [AI · desc] - 최대 30\n- 턴 시작 시, 3 증가 (획득한 다음 턴부터 적용)\n- 뒤틀린 호엔하임에게 공격 스킬 효과로 피해를 받거나 입힐 때마다 1 증가\n- (수치 x 4)%만큼 적에게 받는 피해량 증가\n- (수치 x 2)%만큼 가하는 피해량이 증가하는 대신 적중 시 입힌 피해량의 (수치 / 2)%만큼 체력 피해를 입음 (이 효과로 흐트러지지 않음)
   źródło: Bufs-a1c971.json :: dataList[id=ObservedPerson].desc
   EN: - Max Stack: 30\n- Turn Start: gain 3 Stack (starting from the turn after this unit gained this effect)\n- Gain 1 Stack every time this unit takes or deals damage with an Attack Skill effect against Distorted Hohenheim\n- Take +(Stack x 4)% damage from enemies\n- Deal +(Stack x 2)% damage, but On Hit, take (Stack / 2)% of the damage dealt as HP damage (cannot be Staggered from this effect)
   PL: - Maks. 30\n- Na początku tury rośnie o 3 (od tury po zdobyciu)\n- Rośnie o 1 za każde otrzymanie lub zadanie obrażeń efektem Umiejętności ataku wobec Wykrzywionego Hohenheima\n- Otrzymuje +(stosy x 4)% obrażeń od wrogów\n- Zadaje +(stosy x 2)% obrażeń, ale przy trafieniu otrzymuje (stosy / 2)% zadanych obrażeń jako obrażenia HP (nie powoduje Przełamania)

80. [AI · desc] - 검지 소속에게 받는 피해 +10%\n- 검지 소속 인격 수와 상관없이 매 턴마다 하나의 대상에게만 적용됨
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptTargetToEnemy].desc
   EN: - Take +10% damage from The Index units\n- This effect is applied to a single target every turn regardless of the number of The Index units deployed
   PL: - Otrzymuje +10% obrażeń od jednostek Wskaziciela\n- Niezależnie od liczby Tożsamości Wskaziciela efekt nakładany jest co turę tylko na jeden cel

81. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pajęczyn\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)\n- Wycofanie niemożliwe

82. [AI · desc] - 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuStartA1C9].desc
   EN: - Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Zadaje +10% obrażeń wrogom z Domu Pajęczyn\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)

83. [AI · desc] - 최댓값: 3\n- ‘억압당한 육체’ 사용 시 수치 1당, 최종 위력 10 감소\n- ‘억압당한 육체’ 공격 종료 후 수치가 3이면, 효과 소멸하고 다음 턴까지 흐트러짐 상태가 됨
   źródło: Bufs-a1c9p1.json :: dataList[id=UnsteadyTheRings].desc
   EN: - Max Stack: 3\n- When using 'Repressed Flesh', lose 10 Final Power for every Stack\n- At 3 Stacks after using 'Repressed Flesh', lose this effect and become Staggered until next turn
   PL: - Maks. stosów: 3\n- Przy użyciu „Uciskanego Ciała” traci 10 Mocy Końcowej za każdy stos\n- Jeżeli po zakończeniu ataku „Uciskanego Ciała” wartość wynosi 3, efekt znika, a jednostka pozostaje w stanie Przełamania do następnej tury

84. [AI · desc] 검지 소속 적에게 사용하는 스킬 위력 -2, 받는 피해량 +20%
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].desc
   EN: Skill Power -2 against and take +20% damage from The Index enemies
   PL: Siła Umiejętności -2 i otrzymuje +20% obrażeń od wrogów Wskaziciela

85. [AI · name] 검지의 지령 대상
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].name
   EN: The Prescript's Target - The Index
   PL: Cel Nakazu - Wskaziciel

86. [AI · desc] - 스킬 슬롯 수 +1\n- 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuParrySoji].desc
   EN: - Skill Slot +1\n- Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (1 raz na turę)\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

87. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작 시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pajęczyn\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)

88. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pajęczyn\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (1 raz na turę)\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

89. [AI · desc] - 턴 시작 시 흐트러짐 상태가 아니면, 마지막 스킬 슬롯에 장착한 공격 스킬은 대상 변경 불가 스킬이 되고, 호엔하임을 우선 공격함\n- 효과가 발동된 턴 종료 시 효과 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=DelusionHohenheimBigBird].desc
   EN: - Turn Start: If this unit is not Staggered, the Attack Skill equipped in this unit's last Skill Slot prioritizes Hohenheim and cannot be redirected\n- This effect expires at the end of the turn it is activated
   PL: - Na początku tury, jeżeli nie jest przełamana, Umiejętność ataku w ostatnim slocie celuje priorytetowo w Hohenheima i nie może zmienić celu\n- Efekt znika na koniec tury, w której zadziałał

90. [AI · desc] - 모든 스킬 코인이 파괴 불가 코인으로 변경됨\n- 피해량 +100%\n- 더하기 코인 스킬인 경우, 코인 위력 +1, 빼기 코인 스킬인 경우, 최종 위력 +1\n- 이번 턴에 모든 피해로 흐트러짐 상태가 되지 않음\n- 자신의 체력이 10 이하면, 10으로 회복함\n- 이번 턴 동안 피해로 인해 체력이 10 미만으로 감소하지 않음\n- 이번 턴동안 기본 공격 스킬과 반격 스킬의 코인 적중시 피해량의 10%만큼 체력 회복 (스킬당 최대 회복량 : 100) \n- 턴 종료시 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=Gebura_Reinforcement].desc
   EN: - Convert all Skill Coins into Unbreakable Coins\n- Deal +100% damage\n- Plus Coin Skills gain Coin Power +1; Minus Coin Skills gain Final Power +1\n- For this turn, this unit cannot be Staggered from all sources of damage\n- At less than 10 HP, heal to 10 HP\n- For this turn, this unit's HP does not drop below 10\n- For this turn, every Coin Hit from Base Attack Skills and Counter Skills heals 10% of the damage dealt (max healing from each Skill: 100)\n- Expires at Turn End
   PL: - Wszystkie Monety Umiejętności stają się Niezniszczalnymi Monetami\n- Zadaje +100% obrażeń\n- Umiejętności z Monetami Plus zyskują Moc Monety +1; Umiejętności z Monetami Minus zyskują Moc Końcowa +1\n- W tej turze nie przechodzi w Przełamanie od żadnych obrażeń\n- Przy HP poniżej 10 leczy do 10 HP\n- W tej turze HP nie spada poniżej 10\n- W tej turze każde trafienie Monetą podstawowej Umiejętności ataku i Kontrą leczy 10% zadanych obrażeń (maks. leczenia na Umiejętność: 100)\n- Znika na koniec tury

91. [AI · desc] 자신을 제외한 아군이 생존했을 때, 자신의 체력이 0이 되는 피해를 받으면, 아래 효과 발동\n- 흐트러짐 상태면, 흐트러짐 상태 해제\n- 체력 전부 회복\n- 아군이 보유한 모든 비상용 K사 앰플 수치 1 감소\n- 이 효과는 인격/EGO 패시브로 체력이 1 미만으로 감소하지 않는 효과보다 우선적으로 발동함
   źródło: Bufs-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].desc
   EN: If at least one ally other than this unit is alive, activate the following effects upon taking damage that would reduce this unit's HP to 0:\n- If Staggered, recover from Stagger\n- Fully heal HP\n- All allies lose 1 K Corp. Emergency Ampule\n- This effect activates before the "X does not reduce HP below 1" effects from Identities & E.G.O Passives
   PL: Gdy co najmniej 1 sojusznik poza tą jednostką żyje, a otrzymane obrażenia obniżyłyby jej HP do 0, działają następujące efekty\n- Jeżeli jest przełamana, wychodzi z Przełamania\n- Pełne leczenie HP\n- Wszyscy sojusznicy tracą 1 Ampułki Awaryjnej Korporacji K\n- Ten efekt działa przed efektami „X nie obniża HP poniżej 1” z Tożsamości i pasywnych E.G.O

92. [AI · desc] - 최댓값: 3\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].desc
   EN: - Max Stack: 3\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. stosów: 3\n- Znika na koniec tury\n- Zadaje +10% obrażeń Obuchu i Zazdrości

93. [AI · desc] - 최댓값: 2\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].desc
   EN: - Max Stack: 2\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. stosów: 2\n- Znika na koniec tury\n- Zadaje +10% obrażeń Obuchu i Zazdrości

94. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 5만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].desc
   EN: - Deals Blunt damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 5
   PL: - Zadaje obrażenia Obuchu\n- Ta Moneta zadaje +7,5% obrażeń\n- Przy trafieniu bez Roztrzaskania podnosi Próg Przełamania celu o 5

95. [AI · desc] - 타격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 3만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].desc
   EN: - Deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Zadaje obrażenia Obuchu\n- Ta Moneta zadaje +5% obrażeń\n- Przy trafieniu bez Roztrzaskania podnosi Próg Przełamania celu o 3

96. [AI · flavor] “이렇게 크고 무거운 검은 무엇보다 무게중심이 중요하단다.”\n“그리고 중량을 이용하는 게 좋지.”\n“5층 옥상에서 떨어지며 이걸로 1급 해결사를 암살했을 때가 생각나는구나.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].flavor
   EN: "When it comes to wielding blades of ponderous size and weight, such as this one, it is important to find your center of gravity."\n"And of course, don't forget to take advantage of its sheer mass."\n"I once jumped from the rooftop of a five-story building with this weapon and dropped on top of a Grade 1 Fixer's head, killing him instantly."
   PL: „Przy tak wielkiej i ciężkiej broni najważniejszy jest środek ciężkości.”\n„I wykorzystuj jej masę.”\n„Przypominam sobie, jak, spadając z dachu pięciopiętrowego budynku, udało mi się jednym ciosem zabić tą bronią Fiksera I klasy.”

97. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능 (아군 포함)
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat (including allies)
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe (w tym sojuszników)

98. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- Cannot Retreat
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Ojca Małego Palca; po wygranym Starciu zadaje Ojcu Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- Wycofanie niemożliwe

99. [AI · desc] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +1, 공격 적중 시 피해량 +10%\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].desc
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +1; On Hit, deal +10% damage\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Dopóki w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Moc Starcia +1; przy trafieniu zadaje +10% obrażeń\n- Po wygranym Starciu zyskuje 1 Zasób E.G.O z każdego z 3 najmniej posiadanych Grzechów\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (bez limitu)\n- Wycofanie niemożliwe

100. [AI · desc] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +2, 공격 적중 시 피해량 +25%\n- 대상의 이글거리는 상처 1당\n· 공격 레벨 +1, 방어 레벨 +1\n· 공격 적중 시 피해량 +5% (최대 25%), 기본 E.G.O 스킬을 사용했으면 대신 피해량 +50% (최대 250%)\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].desc
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +2; On Hit, deal +25% damage\n- For every Sizzling Wound Stack on target:\n· Offense Level +1, Defense Level +1\n· Deal +5% damage On Hit (max 25%); if this unit used a Base E.G.O Skill, deal +50% damage per Stack instead (max 250%)\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Dopóki w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Moc Starcia +2; przy trafieniu zadaje +25% obrażeń\n- Za każdy stos Kipiącej Rany celu:\n· Poziom Ataku +1, Poziom Obrony +1\n· Przy trafieniu zadaje +5% obrażeń (maks. 25%); jeżeli użyła podstawowej Umiejętności E.G.O, zamiast tego +50% za stos (maks. 250%)\n- Po wygranym Starciu zyskuje 1 Zasób E.G.O z każdego z 3 najmniej posiadanych Grzechów\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (bez limitu)\n- Wycofanie niemożliwe

101. [AI · desc] - 자신보다 레벨이 높은 적과 합 진행 시, 합 위력 +2\n- 턴 종료 시, 흐트러짐 상태면 다음 턴에 흐트러짐 상태를 해제함
   źródło: Bufs-a1c9p3.json :: dataList[id=SignAwakenSinclair].desc
   EN: - When Clashing against higher-level targets, Clash Power +2\n- Turn End: If Staggered, recover from Stagger next turn
   PL: - W Starciu z celami o wyższym poziomie Moc Starcia +2\n- Na koniec tury, jeżeli jest przełamany, w następnej turze wychodzi z Przełamania

102. [AI · desc] - 최댓값: 1\n- 턴 종료시 소멸\n- 화상으로 받는 피해 1.2배 (소수점 버림, 특수 화상 제외)\n- 이상의 분노 속성과 우울 속성 기본 공격 스킬로 받는 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].desc
   EN: - Max Stack: 1\n- Expires at Turn End\n- Take x1.2 damage from Burn (rounded down; except Unique Burn)\n- Take +10% damage from Yi Sang's Wrath and Gloom Base Attack Skills
   PL: - Maks. stosów: 1\n- Znika na koniec tury\n- Otrzymuje x1,2 obrażeń od Podpalenia (zaokrąglone w dół; poza Specjalnym Podpaleniem)\n- Otrzymuje +10% obrażeń od podstawowych ataków Yisanga z Gniewu i Przygnębienia

103. [AI · name] 앙갚음 장부
   źródło: Bufs-a1c9p3.json :: dataList[id=VengeanceBookSpider].name
   EN: The Book of Vengeance
   PL: Księga zemsty

104. [AI · name] 신(心) - 붉은시선
   źródło: Bufs-a1c9p3.json :: dataList[id=VergiliusSin].name
   EN: Shin (心) - The Red Gaze
   PL: Shin - Szkarłatne Spojrzenie

105. [AI · desc] - 최댓값: 3\n- 피격 시 피해량을 수치 당 30% 추가로 받음 (최대 90%)\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.5배로 받음. (소수점 버림)\n- 최대 수치에 도달했다면 턴 종료시 전부 소모되고 다음 턴 강제 흐트러짐
   źródło: Bufs-cultivation.json :: dataList[id=ConcussionWei].desc
   EN: - Max Stack: 3\n- When hit, take +30% damage for every Stack (max 90%)\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.5 (rounded down)\n- At max Stack, consume all of it at Turn End and enter forced Stagger state next turn
   PL: - Maks. stosów: 3\n- Przy trafieniu otrzymuje +30% obrażeń za każdy stos (maks. 90%)\n- Podczas tego efektu otrzymuje x1,5 podniesienia Progu Przełamania od Wyładowania Wstrząsu i obrażeń Rozdarcia (zaokrąglone w dół)\n- Przy Maks. stosów zużywa je wszystkie na koniec tury i przechodzi w wymuszone Przełamanie w następnej turze

106. [AI · desc] - 최댓값: 10\n- 진동 폭발로 인한 흐트러짐 손상을 2배로 받음.\n- 턴 종료 시 1 감소
   źródło: Bufs-cultivation.json :: dataList[id=SweptAwayWei].desc
   EN: - Max Stack: 10\n- Double the amount of Stagger Threshold raised on this unit due to Tremor Burst\n- Reduced by 1 at Turn End
   PL: - Maks. stosów: 10\n- Podwaja podniesienie Progu Przełamania od Wyładowania Wstrząsu\n- Na koniec tury maleje o 1

107. [AI · name] 현상된 기억
   źródło: Bufs-exme.json :: dataList[id=ChoiSword_LowMorale].name ; dataList[id=ChoiSword_Panic].name
   EN: Developed Memories
   PL: Wywołane wspomnienia

108. [AI · desc] - 기본값 : 3\n- 턴 종료 시 수치 1 감소. 턴 시작 시 수치가 0이면, 특정 유닛과 버프가 변경됨\n(흐트러짐 상태면, 흐트러짐 해제)\n\n- 위 효과 발동 후 기억 전환 수치는 기본값으로 돌아감
   źródło: Bufs-exme.json :: dataList[id=PhotoTransition].desc
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack. If this unit has 0 Stacks of this effect at Turn Start, certain units and effects transform\n(when Staggered, recover from Stagger)\n\n- Once the above effect activates, reset Memory Transition Stack to Base Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury maleje o 1. Jeżeli na początku tury wartość wynosi 0, określone jednostki i buffy się zmieniają\n(przy Przełamaniu wychodzi z Przełamania)\n\n- Po wywołaniu powyższego efektu stosy Przełączania Wspomnień wracają do wartości bazowej

109. [AI · name] 지끈거리는 기억
   źródło: Bufs-exme.json :: dataList[id=RegretSCorp].name
   EN: Headsplitting Memory
   PL: Rozsadzające głowę wspomnienie

110. [AI · desc] - 기본값: 1\n- {0} 포박중\n- 속도가 1로 고정됨\n- 자신이 대상에게 부여한 포박 효과가 소멸하거나, 자신(추노꾼)이 사망 혹은 흐트러짐 상태가 되면, 버프 소멸\n- 자신이 포박을 부여한 대상이 이번 턴에 사망한 경우, ‘압송 채비’ 버프 소멸
   źródło: Bufs-exme.json :: dataList[id=TiedWithRope].desc
   EN: - Base Stack: 1\n- Currently Trussing {0}\n- Fix this unit's Speed to 1\n- If the Trussed effect this unit inflicted on target expires, or if this unit is defeated or Staggered, lose this effect\n- If the target this unit inflicted "Trussed" on is defeated this turn, lose the "Prisoner Transport Arrangements" effect
   PL: - Wartość bazowa: 1\n- Obecnie skuwa: {0}\n- Szybkość jest ustalona na 1\n- Jeśli efekt „Skuty” nadany przez tę jednostkę na cel wygaśnie, albo ta jednostka zginie lub popada w stan Przełamania, Wzmocnienie znika\n- Jeśli cel, na który ta jednostka nadała efekt „Skuty”, zginie w tej turze, Wzmocnienie „Przygotowania Konwoju” znika

111. [AI · desc] - 최댓값 : 3\n- 냉기 1당, 속도 1 감소\n- 스킬 종료 시 수치가 3이면, 우울 피해 20과 정신력 피해 20을 받고, 이번 턴과 다음 턴에 빙결 1 얻음 모든 효과 발동 후 냉기 소멸\n- 턴 종료 시 이번 턴에 마지막 기사를 공격하지 않았으면, 소멸
   źródło: Bufs-pilgrimage.json :: dataList[id=ColdAirDOQ].desc
   EN: - Max Stack: 3\n- Lose 1 Speed for every Cold Stack\n- If this unit has 3 Stacks after Skill End: take 20 Gloom damage and 20 SP damage; then, gain 1 Frozen this turn and next turn.\n- Cold Stack expires after all effects are activated\n- Turn End: if this unit did not attack The Last Knight, expires
   PL: - Maks. stosów: 3\n- Traci 1 Szybkości za każdy stos Chłodu\n- Jeżeli na koniec Umiejętności ma 3 stosy: otrzymuje 20 obrażeń Przygnębienia i 20 obrażeń Poczytalności, a w tej i następnej turze zyskuje 1 Zamarznięcia\n- Chłód znika po wywołaniu wszystkich efektów\n- Na koniec tury znika, jeżeli w tej turze nie zaatakował Ostatniego Rycerza

112. [AI · desc] - 모든 아군의 제일 앞에 있는 흐트러짐 선을 하나 제거\n- 흐트러질 경우, 1회에 한하여 다음 턴 시작 시 흐트러짐 상태에서 즉시 해제
   źródło: Bufs-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].desc
   EN: - Remove 1 highest Stagger threshold from every allied unit\n- When Staggered, immediately recover from Stagger at the start of the next turn (once)
   PL: - Usuwa 1 najwyższy Próg Przełamania z każdej jednostki sojusznika\n- Przy Przełamaniu natychmiast wychodzi z Przełamania na początku następnej tury (1 raz)

113. [AI · summary] 흐트러짐 선 하나 제거\n흐트러질 시, 다음 턴에 흐트러짐 상태에서 즉시 해제
   źródło: Bufs-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].summary
   EN: Remove one Stagger Threshold\nWhen Staggered, immediately recover next turn
   PL: Usuwa jeden Próg Przełamania\nPrzy Przełamaniu natychmiast wychodzi z Przełamania w następnej turze

114. [AI · desc] - 턴 종료 시 보호막이 사라지지 않음 (피해, 효과로 사라지는 경우는 제외)\n- 보호막이 피격을 받아 파괴되면, 흐트러지고 다음 턴까지 취약 5 얻음\n- 흐트러짐 손상으로 흐트러지면, 다음 턴까지 취약 5 얻음\n- 이 버프 효과로 얻는 취약은 중첩되지 않음\n- 보호막 수치는 중첩 가능하며, 이 효과가 적용 중인 경우에는 보호막의 수치가 보호막 적용 대상의 최대 체력 50%를 넘을 수 없음\n- 이 효과는 보호막 관리 효과로 취급됨 (다른 보호막 관리 효과 적용 시, 교체됨)
   źródło: Bufs-pilgrimage.json :: dataList[id=IndelibleGoodwill].desc
   EN: - This unit does not lose Shield at Turn End (unless removed by damage or certain effects)\n- When the Shield breaks due to getting hit, become Staggered and gain 5 Fragile until next turn\n- When becoming Staggered due to raised Stagger threshold, gain 5 Fragile until next turn\n- Fragile gained due to this buff's effects do not stack\n- Shield HP can stack, however; when this effect is active, the shield HP cannot be more than 50% of the Shielded unit's max HP\n- This effect counts as a 'Shield Management' effect. (replaced when gaining a different Shield Management effect)
   PL: - Na koniec tury Tarcza nie znika (chyba że zniknęła od obrażeń lub efektów)\n- Gdy Tarcza pęknie od trafienia, zostaje przełamana i zyskuje 5 Wrażliwości do następnej tury\n- Gdy zostaje przełamana przez podniesiony Próg Przełamania, zyskuje 5 Wrażliwości do następnej tury\n- Wrażliwości zdobyte dzięki temu buffowi się nie kumulują\n- HP Tarczy może się kumulować; podczas tego efektu HP Tarczy nie może przekraczać 50% Maks. HP chronionej jednostki\n- Ten efekt liczy się jako „Zarządzanie Tarczą” (zastępowany przy zdobyciu innego efektu Zarządzania Tarczą)

115. [AI · desc] - 최댓값 : 30\n- 수치가 30이면, 흐트러진 다음 최대 체력의 25%만큼 고정 피해를 입고 이 효과 제거
   źródło: Bufs-pilgrimage.json :: dataList[id=NervousImpairment].desc
   EN: - Max Stack : 30\n- At 30 Stack, become Staggered; then, take fixed damage equal to 25% of this unit's max HP, and remove this effect
   PL: - Maks. stosów: 30\n- Przy 30 stosach zostaje przełamany, a następnie otrzymuje obrażenia stałe równe 25% HP i traci ten efekt

116. [AI · summary] 흐트러지고 큰 체력 피해를 입음
   źródło: Bufs-pilgrimage.json :: dataList[id=NervousImpairment].summary
   EN: Become Staggered and take significant HP damage
   PL: Zostaje przełamany i otrzymuje znaczne obrażenia HP

117. [AI · name] 흑운도
   źródło: Bufs-schema.json :: dataList[id=BlackCloudBladeEnemy].name
   EN: Dark Cloud Blade
   PL: Kokuuntō

118. [AI · desc] - 최댓값 : 10\n- 진동 폭발 피격 시 5 감소 (스킬당 1회)\n- 나태 속성 스킬 피격 시 1 감소 (스킬당 1회)\n- 나태 속성이 아닌 스킬에 받는 피해량 -100%\n- 흐트러짐 상태가 되지 않음
   źródło: Bufs-schema.json :: dataList[id=ElectricPolePower].desc
   EN: - Max Stack: 10\n- When hit by Tremor Burst, lose 5 Stacks (once per Skill)\n- When hit by Sloth Skills, lose 1 Stack (once per Skill)\n- Take -100% damage from non-Sloth Skills\n- Cannot become Staggered
   PL: - Maks. stosów: 10\n- Przy trafieniu Wyładowaniem Wstrząsu traci 5 stosów (raz na Umiejętność)\n- Przy trafieniu Umiejętnościami Lenistwa traci 1 stos (raz na Umiejętność)\n- Otrzymuje -100% obrażeń od Umiejętności poza Lenistwem\n- Nie może zostać przełamany

119. [AI · desc] - 체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투당 1회 발동)\n- 버프 효과 발동 시 다음 턴부터 5턴 동안 턴 시작 시 공격 위력 증가 2 얻음.
   źródło: Bufs-tkt.json :: dataList[id=TcorpSpecialInvestigator].desc
   EN: -When this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (Once per Encounter)\n- When this buff effect activates, starting next turn, this unit gains 2 Attack Power Up at every Turn Start for 5 turns.
   PL: - Przy śmiertelnych obrażeniach HP nie spada poniżej 1, natychmiast leczy 80% Maks. HP i wychodzi z Przełamania (1 raz na walkę)\n- Po wywołaniu tego efektu, od następnej tury, zyskuje 2 Wzrostu Mocy Ataku na początku każdej tury przez 5 tur.

120. [AI · desc] - 자신의 속도 5 증가\n- 자신의 스킬이 강화됨.\n- 취약 1을 얻고, 진동 폭발, 스킬, 코인 효과로 받는 흐트러짐 손상이 50% 증가함.
   źródło: Bufs-tkt.json :: dataList[id=TimeAcceleration].desc
   EN: - Gain 5 Speed\n- Enhances this unit's Skills.\n- Gain 1 Fragile; when Tremor Burst, Skill or Coin effect raises this unit's Stagger Threshold, it raises it by +50% more.
   PL: - Zyskuje 5 Szybkości\n- Wzmacnia Umiejętności tej jednostki.\n- Zyskuje 1 Wrażliwości; podniesienie Progu Przełamania przez Wyładowanie Wstrząsu, Umiejętności lub efekty Monet rośnie o 50%

121. [AI · desc] 턴 종료시\n-다음 턴에 신속, 합 위력 증가, 취약 {1} 만큼 얻음.\n- 횟수가 1이면, 턴 종료시 효과를 대신하여 다음 턴에 속박 {0} 얻음\n- 위력 1 증가, 횟수 1 감소\n- 가지고 있는 신속보다 속박이 많을 경우 시간 대여 해제, 흐트러짐 상태가 됨.
   źródło: Bufs-tkt.json :: dataList[id=TimeRentalTwo].desc
   EN: Turn End:\n- Gain {1} Haste, Clash Power Up, and Fragile next turn.\n- At 1 Count, gain {0} Bind next turn instead.\n- Gain 1 Stack and lose 1 Count\n- If this unit has more Bind than it has Haste, the Borrowed Time effect expires and this unit gets Staggered.
   PL: Na koniec tury\n- W następnej turze zyskuje {1} Pośpiechu, Wzrostu Mocy Starcia i Wrażliwości.\n- Przy 1 Liczniku zamiast powyższego efektu zyskuje w następnej turze {0} Spętań\n- Zyskuje 1 Siły i traci 1 Licznika\n- Jeżeli ma więcej Spętań niż Pośpiechu, efekt Pożyczonego Czasu znika, a jednostka zostaje przełamana.

122. [AI · desc] 수치만큼 자신의 속도 최저 기본값과 최고 기본값이 증가\n진동 위력, 횟수를 부여하거나, 진동 폭발 효과를 보유한 스킬의 기본 위력 +(수치), 적에게 가하는 피해량 +(수치 X 10)%, 적에게 진동 폭발로 가하는 흐트러짐 손상 (수치 X 10)% 증가 (E.G.O 스킬 포함)\n턴 종료 시 1 감소\n수치가 1이면, 0이 되지 않고 스테이지동안 유지됨
   źródło: Bufs-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].desc
   EN: This unit gains base Min and Max Speed by Stack\nSkills that inflict Tremor Potency, Count, or trigger Tremor Burst: gain Base Power +(Stack), deal +(Stack x 10)% damage against enemies, and when raising Stagger Thresholds via Tremor Burst, increase the amount raised by (Stack x 10)% (including E.G.O Skills)\nReduced by 1 at Turn End\nAt 1 Stack, the Stack does not drop below 0, and is maintained through the Encounter.
   PL: Zyskuje bazowe Min. i Maks. Szybkość równe stosom\nUmiejętności nakładające Siłę lub Licznik Wstrząsu albo wywołujące Wyładowanie Wstrząsu zyskują Moc Bazową +(stosy), zadają +(stosy x 10)% obrażeń wrogom, a podniesienie Progu Przełamania przez Wyładowanie Wstrząsu rośnie o (stosy x 10)% (w tym Umiejętności E.G.O)\nNa koniec tury maleje o 1\nPrzy 1 stosie wartość nie spada do 0 i utrzymuje się przez całą walkę

123. [AI · desc] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].desc
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- For {1} Turns: When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}.\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Moc Starcia maleje o 1 za każde 10 Mocy Wstrząsu (maks. 3)\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}\n- Na koniec tury Licznik maleje o 1\n- (Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Wstrząsu)

124. [AI · summary] 진동 위력 10 당 합 위력 1 감소\n{0}만큼 흐트러짐 손상
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].summary
   EN: Lose 1 Clash Power for every 10 Tremor Potency on self\nRaise Stagger Threshold by {0}
   PL: Moc Starcia maleje o 1 za każde 10 Mocy Wstrząsu\nPróg Przełamania rośnie o {0}

125. [AI · desc] - 턴 종료 시 (아군 전체의 진동 횟수의 합 / 살아있는 아군 수)만큼 다음 턴에 공격 레벨 증가를 얻음 (최대 5)\n- {1}턴 동안 진동 폭발 스킬로 피격 시, {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationDistribution].desc
   EN: - Turn End: Gain ((sum of all allies' Tremor Count) / (# of surviving allies)) Offense Level Up next turn (max 5)\n- For {1} turns, when hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Na koniec tury zyskuje w następnej turze Wzrost Poziomu Ataku w ilości (suma Liczników Wstrząsu wszystkich sojuszników / liczba żyjących sojuszników) (maks. 5)\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}\n- Na koniec tury Licznik maleje o 1\n- (Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Wstrząsu)

126. [AI · desc] - 사기 저하\n- 화상이 있는 적에게 가하는 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_LowMorale].desc
   EN: - Low Morale\n- Deal -5% damage to enemies that have Burn\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Spadek Moralu\n- Zadaje -5% obrażeń wrogom z Podpaleniem\n- +5% do Progu Przełamania podnoszonego wrogom z Wstrząsem

127. [AI · desc] - 패닉\n- 화상이 있는 적에게 가하는 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_Panic].desc
   EN: - Panic\n- Deal -10% damage to enemies that have Burn\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Zadaje -10% obrażeń wrogom z Podpaleniem\n- +10% do Progu Przełamania podnoszonego wrogom z Wstrząsem

128. [AI · desc] - 자신의 스킬 종료 후 정신력 5 회복\n- 진동을 보유한 적에게 가하는 피해량 +20%\n- 턴 시작시 흐트러짐 상태면, 흐트러짐을 해제하고 해당 턴 동안 자신의 모든 내성을 1.5로 고정함
   źródło: Bufs-walpu10.json :: dataList[id=PhilipPower].desc
   EN: - At Skill End, heal 5 SP\n- Deal +20% damage to enemies that have Tremor\n- Turn Start: When Staggered, recover from Stagger; then, all Resist. on self are fixed to 1.5 for the turn
   PL: - Po zakończeniu Umiejętności odzyskuje 5 Poczytalności\n- Zadaje +20% obrażeń wrogom z Wstrząsem\n- Na początku tury, jeśli jest przełamany, wychodzi z Przełamania, a wszystkie jego Odporności są przez tę turę ustalone na 1,5

129. [AI · desc] - 최대 체력 50% 증가\n- 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 공격 레벨 +3\n- 화상, 출혈, 진동, 파열, 침잠의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n- 출혈, 진동, 파열, 침잠으로 받는 피해량 -30%
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenHard].desc
   EN: - Max HP +50%\n- Remove the first Stagger Threshold\n- Offense Level +3\n- Max Potency cap for Burn, Bleed, Tremor, Rupture, Sinking: 30\n- Max Count cap for Burn, Bleed, Tremor, Rupture, Sinking: 10\n- Take -30% damage from Bleed, Tremor, Rupture, Sinking
   PL: - Maks. HP +50%\n- Usuwa pierwszy Próg Przełamania\n- Poziom Ataku +3\n- Maks. Mocy Podpalenia, Krwawienia, Wstrząsu, Rozdarcia i Zatonięcia: 30\n- Maks. Liczników Podpalenia, Krwawienia, Wstrząsu, Rozdarcia i Zatonięcia: 10\n- Otrzymuje -30% obrażeń od Krwawienia, Wstrząsu, Rozdarcia i Zatonięcia

130. [AI · desc] - 사기 저하\n- 크리티컬 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_LowMorale].desc
   EN: - Low Morale\n- Deal -5% damage on Critical hit\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Spadek Moralu\n- Zadaje -5% obrażeń krytycznych\n- +5% do Progu Przełamania podnoszonego wrogom z Wstrząsem

131. [AI · desc] - 패닉\n- 크리티컬 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_Panic].desc
   EN: - Panic\n- Deal -10% damage on Critical Hit\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Zadaje -10% obrażeń krytycznych\n- +10% do Progu Przełamania podnoszonego wrogom z Wstrząsem

132. [AI · name] 적안
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeFirst].name
   EN: Red Eyes
   PL: Czerwone Oczy

133. [AI · desc] - 특수 침잠\n- 기본값 : 0, 최댓값 : 15\n- 피격 시 공격자의 정신력을 {2}만큼 회복.\n- 피격 시 정신력이 0 미만이면, {3}만큼 우울 피해를 받음.\n- 턴 종료 시 이 효과의 죽은나비 0으로 초기화, 이 효과의 산나비(위력)만큼 침잠 부여 후 산나비가 죽은나비(횟수)로 변환.\n- 산나비와 죽은나비가 모두 0이 되면 효과가 제거됨.
   źródło: Bufs-walpu4.json :: dataList[id=SinkingWhite].desc
   EN: - Unique Sinking\n- Base Value: 0, Max Value: 15\n- When hit, the attacker heals {2} SP.\n- When hit, and if this unit's SP is at less than 0, take {3} Gloom damage.\n- Turn End: Reset The Departed of this effect to 0; gain Sinking equal to The Living(Potency) and convert The Living into The Departed(Count).\n- This effect expires when both The Living and The Departed reach 0.
   PL: - Szczególne Zatonięcie\n- Wartość bazowa: 0, maks.: 15\n- Przy trafieniu atakujący odzyskuje {2} Poczytalności.\n- Przy trafieniu, jeśli Poczytalność jest niższa od 0, otrzymuje {3} obrażeń Przygnębienia.\n- Na koniec tury Martwe Motyle tego efektu resetują się do 0, po czym zyskuje Zatonięcie równe Żywym Motylom (Mocy), a Żywe Motyle stają się Martwymi Motylami (Licznik).\n- Efekt znika, gdy Żywe i Martwe Motyle osiągną 0.

134. [AI · name] 매지컬 아르카나
   źródło: Bufs-walpu6.json :: dataList[id=ArcanaQueenOfHate].name
   EN: Magical Arcana
   PL: Magical Arcana

135. [AI · desc] - 턴 시작 시 보호 2 얻음\n- 1을 초과하는 물리 내성이 1로 조정됨 (흐트러짐 상태 제외)
   źródło: Bufs-walpu6.json :: dataList[id=KnightBless].desc
   EN: - Turn Start: gain 2 Protection\n- Adjust any Attack Type Resistances exceeding 1 to 1 (unless Staggered)
   PL: - Na początku tury zyskuje 2 Ochrony\n- Wszystkie Odporności fizyczne powyżej 1 są korygowane do 1 (poza stanem Przełamania)

136. [AI · desc] - 돈키호테의 공격에 받는 피해량 +10%\n\n- 턴마다 가장 먼저 부여 받은 대상에게만 부여됨
   źródło: Bufs-walpu6.json :: dataList[id=VillainMark].desc
   EN: - Take +10% damage from Don Quixote\n\n- Applies only to the first target to receive the effect in each turn
   PL: - Otrzymuje +10% obrażeń od ataków Don Quixote\n\n- W każdej turze nakładany tylko na pierwszego celu, który go otrzymał

137. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함\n(강제 흐트러짐 제외, 사망으로 처리되지 않음)\n- 연속 전투 인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동
   źródło: Bufs-walpu8.json :: dataList[id=NextHallway].desc
   EN: - Turn End: recover from Stagger and escape from the Encounter\n(excluding forced Stagger; does not count as death)\n- In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order
   PL: - Na koniec tury wychodzi z Przełamania i opuszcza walkę\n(poza wymuszonym Przełamaniem; nie liczy się jako śmierć)\n- W walkach łańcuchowych przy odwrocie przekazuje liczbę swoich slotów jednostce zastępującej, po czym przenosi się na koniec kolejki jednostek rezerwowych

138. [AI · desc] - 최댓값: 30\n- 수치 1당, 우울 속성 스킬로 피격 시 받는 피해량 +1% (최대 15%)\n- 수치 10당, 피격 시 침잠 횟수 1 증가 (턴당 2회)\n- 진동 폭발 시 (침잠 위력과 분홍 꽃잎 수치의 합/5)만큼 우울 피해\n- 턴 종료 시 1 감소
   źródło: Bufs-walpu8.json :: dataList[id=PinkPetals].desc
   EN: - Max Stack: 30\n- For every Stack, take +1% damage when hit by Gloom Skills (max 15%)\n- For every 10 Stack, gain +1 Sinking Count when hit (2 times per turn)\n- When Tremor Burst is triggered on this unit, take ((Sinking Potency + Pink Petals) / 5) Gloom damage\n- Turn End: Lose 1 Stack
   PL: - Maks. stosów: 30\n- Za każdy stos otrzymuje +1% obrażeń przy trafieniu Umiejętnościami Przygnębienia (maks. 15%)\n- Za każde 10 stosów zyskuje +1 Licznika Zatonięcia przy trafieniu (2 na turę)\n- Po wywołaniu Wybuchu Wstrząsu otrzymuje (Moc Zatonięcia + Różowe Płatki)/5 obrażeń Przygnębieniem\n- Na koniec tury maleje o 1

139. [AI · desc] - 최댓값: 3\n- 수치 1당, 분노, 색욕 속성 스킬로 가하는 피해량 +5%\n- 피격 시 (5 x 수치)만큼 흐트러짐 피해 입음\n- 턴 종료 시 효과 소멸
   źródło: Bufs-walpu8.json :: dataList[id=TensionUp].desc
   EN: - Max Stack: 3\n- For every Stack, deal +5% damage with Wrath and Lust Skills\n- When hit, raise this unit's Stagger Threshold by (5 x Stack)\n- Expires at Turn End
   PL: - Maks. stosów: 3\n- Za każdy stos zadaje +5% obrażeń Umiejętnościami Gniewu i Żądzy\n- Przy trafieniu otrzymuje (5 x stosy) obrażeń Przełamania\n- Znika na koniec tury

140. [AI · desc] - 최댓값 : 30\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여  (환상체의 경우, 부위로 판정)\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: Bufs.json :: dataList[id=AlriuneEGOThey].desc
   EN: - Max Stack: 30\n- Gain 1 Stack if this unit takes Sinking damage\n- Upon Tremor Burst, apply 1~2 Faint Aroma on 3 other random allies (for Abnormalities, the Part)\n- At max Stack, gain 2 Tremor and trigger Tremor Burst on self; then, take Gloom damage equal to Sinking on self and lose all Faint Aroma. Cannot gain Faint Aroma for the rest of the turn.\n- If this unit is killed, inflict (remaining Faint Aroma on this unit / 2) Faint Aroma randomly between this unit's allies (rounded down)
   PL: - Maks.: 30\n- Przy otrzymaniu obrażeń Zatonięciem wartość rośnie o 1\n- Przy Wybuchu Wstrząsu nadaje 1-2 Pogłosów 3 losowym sojusznikom poza sobą (w przypadku Anomalii: częściom)\n- Przy maksymalnej wartości zyskuje 2 Wstrząsu i wywołuje Wybuch Wstrząsu, otrzymuje obrażenia Przygnębieniem równe własnemu Zatonięciu, po czym Pogłos znika. Do końca tury nie może zyskać Pogłosu\n- Po śmierci losowo rozdziela połowę swojego Pogłosu między sojuszników (zaokrąglona w dół)

141. [AI · desc] 이번 턴 동안 우울 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureDamageDown].desc
   EN: Deal -{0}0% damage with Gloom skills this turn. (Max 100%)
   PL: Zadaje -{0}0% obrażeń Umiejętnościami Przygnębienia w tej turze (maks. 100%)

142. [AI · name] 우울 피해량 감소
   źródło: Bufs.json :: dataList[id=AzureDamageDown].name
   EN: Gloom DMG Down
   PL: Spadek Obrażeń Przygnębienia

143. [AI · summary] 우울 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AzureDamageDown].summary
   EN: Gloom damage -{0}0%
   PL: Obrażenia Umiejętności Przygnębienia -{0}0%

144. [AI · desc] 이번 턴 동안 우울 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureDamageUp].desc
   EN: Deal +{0}0% damage with Gloom skills this turn. (Max 100%)
   PL: Zadaje +{0}0% obrażeń Umiejętnościami Przygnębienia w tej turze (maks. 100%)

145. [AI · name] 우울 피해량 증가
   źródło: Bufs.json :: dataList[id=AzureDamageUp].name
   EN: Gloom DMG Up
   PL: Wzrost Obrażeń Przygnębienia

146. [AI · summary] 우울 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AzureDamageUp].summary
   EN: Gloom damage +{0}0%
   PL: Obrażenia Umiejętności Przygnębienia +{0}0%

147. [AI · desc] 대상의 우울 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=AzureResistDown].desc
   EN: Increase Gloom Resistance by {0:F1}
   PL: Zwiększa Odporność celu na Przygnębienie o {0:F1}

148. [AI · name] 우울 내성 약화
   źródło: Bufs.json :: dataList[id=AzureResistDown].name
   EN: Gloom Resist Down
   PL: Osłabienie Odporności na Przygnębienie

149. [AI · name] 우울 내성 강화
   źródło: Bufs.json :: dataList[id=AzureResistUp].name
   EN: Gloom Resist Up
   PL: Wzmocnienie Odporności na Przygnębienie

150. [AI · desc] 이번 턴 동안 우울 속성 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=AzureResultDown].desc
   EN: Gloom Skill Final Power -{0} for this turn.
   PL: W tej turze Moc Końcowa Umiejętności Przygnębienia -{0}

151. [AI · name] 우울 위력 감소
   źródło: Bufs.json :: dataList[id=AzureResultDown].name
   EN: Gloom Power Down
   PL: Spadek Mocy Przygnębienia

152. [AI · summary] 우울 속성 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=AzureResultDown].summary
   EN: Gloom Skill Final Power -{0}
   PL: Moc Końcowa Umiejętności Przygnębienia -{0}

153. [AI · desc] 이번 턴 동안 우울 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=AzureResultUp].desc
   EN: Gloom Skill Final Power +{0} for this turn.
   PL: W tej turze Moc Końcowa Umiejętności Przygnębienia +{0}

154. [AI · name] 우울 위력 증가
   źródło: Bufs.json :: dataList[id=AzureResultUp].name
   EN: Gloom Power Up
   PL: Wzrost Mocy Przygnębienia

155. [AI · summary] 우울 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=AzureResultUp].summary
   EN: Gloom Skill Final Power +{0}
   PL: Moc Końcowa Umiejętności Przygnębienia +{0}

156. [AI · desc] 이번 턴 동안 우울 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].desc
   EN: Take -{0}0% damage from Gloom skills this turn. (Max 100%)
   PL: Otrzymuje w tej turze -{0}0% obrażeń od Umiejętności Przygnębienia (maks. 100%)

157. [AI · name] 우울 보호
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].name
   EN: Gloom Protection
   PL: Ochrona przed Przygnębieniem

158. [AI · summary] 우울 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].summary
   EN: Gloom damage taken -{0}0%
   PL: Obrażenia od Umiejętności Przygnębienia -{0}0%

159. [AI · desc] 이번 턴 동안 우울 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].desc
   EN: Take +{0}0% damage from Gloom skills this turn. (Max 100%)
   PL: Otrzymuje w tej turze +{0}0% obrażeń od Umiejętności Przygnębienia (maks. 100%)

160. [AI · name] 우울 취약
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].name
   EN: Gloom Fragility
   PL: Wrażliwość na Przygnębienie

161. [AI · summary] 우울 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].summary
   EN: Gloom damage taken +{0}0%
   PL: Obrażenia od Umiejętności Przygnębienia +{0}0%

162. [AI · desc] - 최댓값: 5\n- 이 효과의 수치가 증가할 때, 자신의 호흡 횟수 1 증가\n- 턴 종료 시 수치만큼 자신의 호흡 횟수 증가\n- 턴 시작 시 자신이 흐트러짐 상태면, 흐트러짐 해제 (전투당 2회, 강제 흐트러짐 제외)\n- 이 효과 수치에 따라 기본 공격 스킬이 아래 효과 얻음\n· 2 ~ : 스킬 사용 시 적에게 가하는 피해량 +(30/코인 수)% (소수점 버림)\n· 3 ~ : 코인 위력 +1, 스킬 사용 시 마지막 코인이 파괴 불가 코인이 됨\n· 4 ~ : 스킬 사용 시 적에게 가하는 피해량 +(30/코인 수)% (소수점 버림)\n· 5 ~ : 공격 시작 시부터 공격 종료 시까지 공격 대상의 관통 내성 +0.1\n- 피해량 증가와 파괴 불가 코인 변경은 스킬 사용 직전의 수치로 판정
   źródło: Bufs.json :: dataList[id=BattleFieldKnow].desc
   EN: - Max Stack: 5\n- Gain +1 Poise Count when gaining Stacks of this effect\n- Turn End: Gain +(Stack) Poise Count\n- Turn Start: If this unit is Staggered at Turn Start, recover from Stagger (2 times per Encounter; excluding forced Staggers)\n- Base Attack Skills gain the following effects based on Stack:\n  · 2+: On Skill Use, deal +(30 / # of Coins)% damage on enemies (rounded down)\n  · 3+: Coin Power +1; On Skill Use, convert the final Coin to Unbreakable Coin\n  · 4+: On Skill Use, deal +(30 / # of Coins)% damage on enemies (rounded down)\n  · 5+: Target's Pierce Resist. +0.1 from Attack Start to Attack End\n- The Stack immediately before Skill Use is used to determine whether the damage-boosting and Unbreakable Coin conversion effects are activated
   PL: - Maks.: 5\n- Przy zyskiwaniu wartości tego efektu zyskuje 1 Licznik Oddechu\n- Na koniec tury zyskuje Liczniki Oddechu równe wartości\n- Na początku tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania (2 razy na walkę, poza wymuszonym Przełamaniem)\n- Bazowe Umiejętności ataku zyskują następujące efekty zależnie od wartości:\n· 2 lub więcej: przy użyciu Umiejętności zadaje wrogom +(30 / liczba monet)% obrażeń (zaokrąglona w dół)\n· 3 lub więcej: Moc Monety +1; przy użyciu Umiejętności ostatnia moneta staje się Niezniszczalną Monetą\n· 4 lub więcej: przy użyciu Umiejętności zadaje wrogom +(30 / liczba monet)% obrażeń (zaokrąglona w dół)\n· 5 lub więcej: od początku do końca ataku odporność celu na Przebicie +0.1\n- O tym, czy aktywują się efekty zwiększające obrażenia i zamiany na Niezniszczalne Monety, decyduje wartość bezpośrednio przed użyciem Umiejętności

163. [AI · name] 흑운도
   źródło: Bufs.json :: dataList[id=BlackCloudBlade].name
   EN: Dark Cloud Blade
   PL: Kokuuntō

164. [AI · desc] 최댓값 : 1\n이번 턴에 자신이 사용하는 기본 공격 스킬의 코인이 파괴 불가 코인으로 변경되며, 해당 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고, 코인에서 적에게 부여하는 출혈 효과의 값 +1\n합 패배시 최종 위력 3 증가\n턴 종료시 버프 소멸
   źródło: Bufs.json :: dataList[id=BlackCloud].desc
   EN: Max Stack: 1\nConverts all of this unit's Base Attack Skill Coins used this turn to Unbreakable Coins, prevents damage from Staggering this unit until Skill End, and inflict +1 more of Bleed effects\nOn Clash Lose: gain Final Power +3\nTurn End: this effect expires
   PL: Maks.: 1\nZamienia wszystkie monety bazowych Umiejętności ataku użytych w tej turze w Monety Niezniszczalne, do końca Umiejętności chroni przed przełamaniem od obrażeń i zwiększa o 1 wartość Krwawienia nadawanego monetami\nPo przegranej w Starciu: Moc Końcowa +3\nNa koniec tury wzmocnienie znika

165. [AI · desc] - 최댓값: 3\n- 출혈 또는 특수 출혈을 보유한 적과 합을 진행할 때, 합 위력 +1\n- 공격 스킬에서 혈찬을 소모 시 혈찬이 부족하면, 대신 부족한 혈찬 1당 체력 1 소모하여 혈찬을 생성한 후 혈찬 소모 (이 효과로 인해 받는 피해로 흐트러짐이 되지 않고, 체력이 1 미만으로 감소하지 않음)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=BloodArmorCasting].desc
   EN: - Max Stack: 3\n- When clashing against enemies with Bleed or Unique Bleed, Clash Power +1\n- When consuming Bloodfeast with an Attack Skill, if there isn't enough Bloodfeast, consume 1 HP for every 1 missing Bloodfeast to generate it before consuming it (the damage from this effect does not Stagger or reduce this unit's HP below 1)\n- Reduced by 1 at Turn End
   PL: - Maks.: 3\n- W Starciach z wrogami z Krwawieniem lub Szczególnym Krwawieniem: Moc Starcia +1\n- Zużywając Ucztę Krwi Umiejętnością ataku, przy niedoborze zużywa 1 HP za każdy brakujący 1 Uczty Krwi, by go wygenerować (obrażenia od tego efektu nie powodują przełamania i nie redukują HP poniżej 1)\n- Na koniec tury maleje o 1

166. [AI · name] 경혈
   źródło: Bufs.json :: dataList[id=BloodArmorPersonalityFirst].name
   EN: Hardblood
   PL: Twarda krew

167. [AI · desc] - 최댓값: 3\n- 수치 1당 공격 레벨 +1 (최대 3)\n- 속도 최솟값, 최댓값 +1\n- 자신의 출혈 1당, 피해량 +1% (최대 15%)\n\n- 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)\n- 출혈로 받는 피해량 -50%\n- 출혈 피해로 사망하지 않음\n\n- 기본 공격 스킬 사용 시 자신의 출혈 횟수 3 증가\n- 기본 공격 스킬 적중 시 폭주 수치만큼 출혈 얻음\n\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=BuffetSinclair].desc
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack (max 3)\n- Min & Max Speed +1\n- Deal +1% damage for every Bleed on self (max 15%)\n\n- Cannot become Staggered (excluding forced Stagger)\n- Take -50% damage from Bleed\n- Cannot be defeated by Bleed damage\n\n- On Base Attack Skill Use, gain +3 Bleed Count\n- On Base Attack Skill Hit, gain Bleed equal to Uncontrollable Rampage Stack\n\n- Turn End: Lose 1 Count
   PL: - Maks.: 3\n- Poziom Ataku +1 za każdą wartość (maks. 3)\n- Minimalna i maksymalna Szybkość +1\n- Zadaje +1% obrażeń za każde 1 własnego Krwawienia (maks. 15%)\n\n- Nie może zostać Przełamana (poza wymuszonym Przełamaniem)\n- Otrzymuje -50% obrażeń od Krwawienia\n- Nie umiera od obrażeń Krwawienia\n\n- Przy użyciu bazowej Umiejętności ataku zyskuje 3 Liczniki Krwawienia\n- Przy trafieniu bazową Umiejętnością ataku zyskuje Krwawienie równe wartości Paroksyzmu\n\n- Na koniec tury maleje o 1

168. [AI · desc] - 공격 레벨 +2\n\n- 적에게 사용하는 기본 공격 스킬의 코인 시작 시, 자신의 충전 횟수 1을 소모하여 가하는 피해량 +5%\n· 출혈 위력 또는 횟수를 부여하는 스킬이면, 대신 가하는 피해량 +10% (특수 출혈 포함)\n· 전장에 뷔페가 1 이상이며, 자신의 충전 횟수가 최대가 아니면, 뷔페를 1 소모하여 자신의 충전 횟수 1 증가\n· 충전 횟수와 뷔페가 모두 없으면, 대신 자신의 최대 체력의 1%만큼 체력을 소모하여 효과 발동 (소수점 버림)\n(해당 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음. 체력이 1이어도 발동)\n\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=BuffetThirst].desc
   EN: - Offense Level +2\n\n- At Coin Start of a Base Attack Skill used against an enemy, consume 1 Charge Count to deal +5% damage\n · Skills that inflict Bleed Potency or Count deal +10% damage instead (including Unique Bleed)\n · At 1+ Buffet Value on the field, if this unit is not at max Charge Count, consume 1 Buffet to gain +1 Charge Count\n · If both Charge Count and Buffet are at 0, consume 1% HP on self instead to activate the effect (rounded down; damage dealt by this effect does not Stagger or reduce this unit's HP below 1; activates even at 1 HP)\n\n- Turn End: This effect expires
   PL: - Poziom Ataku +2\n\n- Na początku monety bazowej Umiejętności ataku użytej przeciw wrogowi zużywa 1 Licznik Ładowania, zadając +5% obrażeń\n· Jeśli Umiejętność nadaje Moc lub Licznik Krwawienia, zamiast tego zadaje +10% obrażeń (łącznie ze Szczególnym Krwawieniem)\n· Jeśli na polu jest 1 lub więcej Bufetu, a Licznik Ładowania nie jest maksymalny, zużywa 1 Bufetu, zyskując 1 Licznik Ładowania\n· Jeśli ani Liczników Ładowania, ani Bufetu nie ma, zamiast tego zużywa 1% własnego maks. HP, by aktywować efekt (zaokrąglona w dół; te obrażenia nie Przełamią ani nie obniżą HP poniżej 1; aktywuje się nawet przy 1 HP)\n\n- Znika na koniec tury

169. [AI · name] 4번째 성냥불
   źródło: Bufs.json :: dataList[id=BurningMatch].name
   EN: 4th Match Flame
   PL: Płomień Czwartej Zapałki

170. [AI · desc] - 합 승리 시 대상에게 마지막 합 위력만큼 흐트러짐 손상을 입힘.\n- 합 패배 후 피격 시 최종 위력만큼 공격자의 스킬 최종 위력을 감소시킴.\n- 합 패배 시 공격 스킬과의 레벨 차이, 공명으로 인해 최종 위력이 증가하지 않음.
   źródło: Bufs.json :: dataList[id=CanDuelGuard].desc
   EN: - On Clash Win: raise the target's Stagger Threshold by this unit's final Clash Power.\n- On Clash Lose: when hit, reduce the attacker's final Skill Power by this unit's Final Power.\n- On Clash Lose: does not gain Final Power from the following sources: Resonance and the Level disparity against the Attack Skill
   PL: - Po wygranej w Starciu podnosi Próg Przełamania celu o własną końcową Moc Starcia\n- Po przegranej w Starciu, przy trafieniu, obniża końcową Moc Umiejętności atakującego o własną Moc Końcową\n- Po przegranej w Starciu nie zyskuje Mocy Końcowej z Rezonansu ani różnicy poziomów względem Umiejętności ataku

171. [AI · desc] - 최댓값: 3\n- 자신의 기본 스킬로 적에게 부여하는 화상, 파열 위력 +1\n- 이 버프를 보유한 상태로 적을 흐트러뜨리거나 처치하면, 정신력 3 회복 (턴 당 3회)\n· 위 효과가 발동했을 때 자신의 정신력이 최대치면, 다음 턴에 공격 레벨 증가 1, 신속 1 얻음\n- 턴 종료시 수치 1 감소
   źródło: Bufs.json :: dataList[id=ChickenStance].desc
   EN: - Max Stack: 3\n- This unit inflicts +1 more Burn and Rupture Potency with its Base Skills\n- While this unit has this effect, heal 3 SP upon Staggering or killing an enemy (3 times per turn)\n· If this unit's SP is at max when the above effect activates, gain 1 Offense Level Up and 1 Haste next turn\n- Lose 1 Stack at Turn End
   PL: - Maks.: 3\n- Bazowe Umiejętności nadają wrogom o 1 więcej Mocy Podpalenia i Rozdarcia\n- Przełamanie lub pokonanie wroga regeneruje 3 Poczytalności (do 3 razy na turę)\n· Przy pełnej Poczytalności zyskuje w następnej turze 1 Wzrost Poziomu Ataku i 1 Pośpiechu\n- Na koniec tury wartość maleje o 1

172. [AI · desc] - 최대값 : 100\n- 자신이 충전 횟수를 소모할 때, 소모값만큼 이 버프 수치 증가\n- 충전 횟수 최대치 +10\n- 아군이 충전 위력이나 횟수를 얻을 때, 자신의 충전 횟수 1 증가\n- 자신의 스킬로 충전 횟수를 소모할 때, 소모량만큼 추가 1회 소모 (횟수가 부족하면, 부족한 만큼 최대로 소모)\n- 수치 10 당 자신의 스킬 피해량 +10%\n- 수치 20 당, 자신의 공격에 한해 적의 모든 내성 +0.1 . (최대 +0.5. 흐트러짐 상태 제외)\n- 이 버프를 보유한 인격 사망 시, 현재 출전 인원 중 편성 순서가 다음으로 빠른 아군에게 이 버프가 계승되며, 버프 수치가 유지됨\n- 이 버프의 효과는 특수 충전에도 적용됨
   źródło: Bufs.json :: dataList[id=ChoSuperCharge].desc
   EN: - Max Stack: 100\n- When consuming Charge Count, add the amount consumed to this buff's Stack\n- Max Charge Count Cap +10\n- Gain 1 Charge Count when allies gain Charge Potency or Count\n- When this unit consumes Charge Count with its Skills, consume the same amount of Charge Count 1 more time (when there isn't enough Charge Count, consume as much as available)\n- Deal +10% damage for every 10 Stack\n- Enemies gain +0.1 Resistance against this unit's attacks for every 20 Stack (max +0.5 Resist; does not activate against Staggered enemies)\n- When the Identity with this effect dies, the buff transfers to the ally who is second earliest to this unit in the Deployment order. The Stack carries over as well.\n- This effect works on 'Unique Charge' as well.
   PL: - Maks.: 100\n- Zużywając Licznik Ładowania, dodaje zużytą ilość do stosów wzmocnienia\n- Limit Liczników Ładowania +10\n- Zyskuje 1 Licznika Ładowania, gdy sojusznicy zyskują Moc lub Licznik Ładowania\n- Zużywając Licznik Ładowania Umiejętnościami, zużywa tę samą ilość jeszcze raz (przy niedoborze zużywa maksymalnie tyle, ile jest dostępne)\n- Zadaje +10% obrażeń za każde 10 stosów\n- Wrogowie zyskują +0,1 Odporności na ataki tej jednostki za każde 20 stosów (maks. +0,5; nie działa na przełamanych)\n- Po śmierci osobowości z tym wzmocnieniem przechodzi na sojusznika następnego w kolejce składu, zachowując stosy\n- Działa także na Szczególne Ładowanie

173. [AI · desc] 전투 시작 시 색욕 공격 스킬을 보유하지 않은 인격이 흐트러짐 상태로 시작함
   źródło: Bufs.json :: dataList[id=Choice_901010].desc
   EN: Combat Start: Allies without Lust Affinity Attack Skill are Staggered.
   PL: Na początku walki Tożsamości bez Umiejętności ataku atrybutu Żądzy rozpoczynają w stanie Przełamania

174. [AI · desc] 해당하는 인격이 전장에 행동 가능한 상태로 생존해 있으면, 추가 효과 발동 (해당하는 인격이 모든 종류의 행동 불가 상태, E.G.O 침식, 흐트러짐 상태인 경우, 발동하지 않음)
   źródło: Bufs.json :: dataList[id=ComboSkill].desc
   EN: If the pertinent Identity is on the field, alive, and isn't immobilized, activate the linked effects (does not activate if the pertinent Identity is in any of the following states: all types of immobilized states, E.G.O Corrosions, and Staggers)
   PL: Jeśli odpowiednia osobowość jest na polu, żyje i może działać, aktywują się powiązane efekty (nie aktywują się, gdy odpowiednia osobowość jest w dowolnym stanie unieruchomienia, w Korozji E.G.O lub Przełamana)

175. [AI · desc] - 최댓값 : 30\n- 턴당 최대 20까지 얻을 수 있음\n턴 시작 시 자신이 흐트러짐 상태면, 흐트러짐 해제 (전투당 1회, 강제 흐트러짐 제외)
   źródło: Bufs.json :: dataList[id=ComboWedge].desc
   EN: - Max Stack: 30\n- Can gain up to 20 Stacks per turn\nTurn Start: If this unit is Staggered, recover from Stagger (once per Encounter; excluding forced Staggers)
   PL: - Maks.: 30\n- Można zyskać do 20 wartości na turę\nNa początku tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania (raz na walkę, poza wymuszonym Przełamaniem)

176. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)
   źródło: Bufs.json :: dataList[id=CommonExit].desc
   EN: - Turn End: recover from Stagger and escape from the Encounter (excluding forced Staggers; does not count as death)
   PL: - Na koniec tury dochodzi do siebie po przełamaniu i opuszcza walkę (poza wymuszonym przełamaniem; nie liczy się jako śmierć)

177. [AI · desc] - 최댓값: 2\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.2배로 받음. (소수점 버림)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=ConcussionYisang].desc
   EN: - Max Stack: 2\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.2 (rounded down)\n- Lose 1 Stack at Turn End
   PL: - Maks.: 2\n- Podczas działania tego efektu otrzymywane obrażenia Rozdarciem i podnoszenie Progu Przełamania przez Wybuch Wstrząsu mnożą się x 1,2 (zaokrąglone w dół)\n- Na koniec tury maleje o 1

178. [AI · desc] 최댓값: 5\n- 턴 종료 시 수치당 최대 체력의 20%만큼 체력 피해를 받음 (해당 피해로 인해 흐트러지지 않음)\n- 턴 종료 시 1 증가\n- 사망, 퇴각 시 제거됨
   źródło: Bufs.json :: dataList[id=CondensedBlood].desc
   EN: Max Stack: 5\n- Turn End: take 20% HP damage per Stack (cannot be Staggered by this effect)\n- Gain 1 Stack at Turn End\n- Expires upon death or Retreat
   PL: Maks.: 5\n- Na koniec tury otrzymuje za każdą wartość 20% HP jako obrażenia (nie powodują przełamania)\n- Na koniec tury wartość rośnie o 1\n- Znika po śmierci lub Odwrócie

179. [AI · desc] 이번 턴 동안 흐트러짐 상태가 되고, 크로머에게 받는 피해량 +100%
   źródło: Bufs.json :: dataList[id=Cromer_Target].desc
   EN: Staggered for this turn. Take +100% damage from Kromer.
   PL: W tej turze popada w stan Przełamania i otrzymuje +100% obrażeń od Kromer

180. [AI · desc] - 탐식 속성, 우울 속성 스킬로 피격 시 받는 피해량 +10%\n- 정신력이 있는 대상이면, 패닉 유형이 '파쇄흔'으로 변경됨\n- 정신력이 없는 대상이면, 합 위력 -1\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 파쇄흔 패닉 효과\n- 사기 저하 : 자신의 합 위력 -1, 방어 레벨 -2\n- 패닉 : 자신의 합 위력 -2, 방어 레벨 -3
   źródło: Bufs.json :: dataList[id=CrushMarks].desc
   EN: - Take +10% damage from Gluttony and Gloom Skills\n- SP Units: change their Panic Type to "Shattermark"\n- Non-SP Units: Clash Power -1\n- Turn End: Reduce 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types\n\n※ Shattermark Panic-type Effects\n- Low Morale: Clash Power -1, Defense Level -2 on self\n- Panic: Clash Power -2, Defense Level -3 on self
   PL: - Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Jednostki z Poczytalnością: zmienia rodzaj Paniki na „Znamiona Roztrzaskania”\n- Jednostki bez Poczytalności: Moc Starcia -1\n- Na koniec tury maleje o 1\n- Nie kumuluje się — nadanie zastępuje bieżącą wartość\n- Jednostki z Poczytalnością, które nie mogą zmieniać rodzaju Paniki, podlegają regułom jednostek bez Poczytalności\n\n※ Efekty Paniki „Znamion Roztrzaskania”\n- Spadek Moralu: Moc Starcia -1 i Poziom Obrony -2\n- Panika: Moc Starcia -2 i Poziom Obrony -3

181. [AI · summary] 탐식 속성, 우울 속성 스킬 피격 시 받는 피해량 +10%\n- 정신력이 있으면, 패닉 유형이 '파쇄흔'으로 변경\n- 정신력이 없으면, 더하기 코인 앞면 확률 -10%
   źródło: Bufs.json :: dataList[id=CrushMarks].summary
   EN: Take +10% damage from Gluttony and Gloom Skills\n- SP Units: change their Panic Type to "Shattermark"\n- Non-SP Units: -10% chance to flip Heads for Plus Coins
   PL: Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Jednostki z Poczytalnością zmieniają typ Paniki na „Ślad Roztrzaskania”\n- Jednostki bez Poczytalności: szansa na Awersy monet Plus -10%

182. [AI · desc] - 탐식 속성, 우울 속성 스킬로 피격 시 받는 피해량 +10%\n- 정신력이 있는 대상이면, 패닉 유형이 '파쇄흔'으로 변경됨\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=CrushMarks_Main].desc
   EN: Take +10% damage from Gluttony and Gloom Skills\n- SP Units: change their Panic Type to "Shattermark"\n- Turn End: Reduce 1 Stack
   PL: - Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Jednostki z Poczytalnością zmieniają typ Paniki na „Ślad Roztrzaskania”\n- Na koniec tury maleje o 1

183. [AI · summary] 탐식 속성, 우울 속성 스킬 피격 시 받는 피해량 +10%\n- 패닉 유형이 '파쇄흔'으로 변경
   źródło: Bufs.json :: dataList[id=CrushMarks_Main].summary
   EN: Take +10% damage from Gluttony and Gloom Skills\n- Change Panic Type to "Shattermark"
   PL: Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Zmienia typ Paniki na „Ślad Roztrzaskania”

184. [AI · desc] - 탐식 속성, 우울 속성 스킬로 피격 시 받는 피해량 +10%\n- 정신력이 없는 대상이면, 합 위력 -1\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=CrushMarks_Sub].desc
   EN: - Take +10% damage from Gluttony and Gloom Skills\n- Non-SP Units: Clash Power -1\n- Turn End: Reduce 1 Stack
   PL: - Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Jednostki bez Poczytalności: Moc Starcia -1\n- Na koniec tury maleje o 1

185. [AI · summary] 탐식 속성, 우울 속성 스킬 피격 시 받는 피해량 +10%\n- 합 위력 -1
   źródło: Bufs.json :: dataList[id=CrushMarks_Sub].summary
   EN: Take +10% damage from Gluttony and Gloom Skills\n- Clash Power -1
   PL: Otrzymuje +10% obrażeń od Umiejętności Obżarstwa i Przygnębienia\n- Moc Starcia -1

186. [AI · desc] - 홍루의 모든 스킬의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 다음 턴에 자신이 공격 위력 증가 2, 남은 아군이 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: Bufs.json :: dataList[id=DarkHongluQiuAndHonglu].desc
   EN: - Hong Lu's Skills gain +1 Final Power\n- On Clash Win, 1 ally(including this unit) with the least SP heals 5 SP\n- When an ally dies, next turn, this unit gains 2 Attack Power Up and remaining allies gain 1 Attack Power Up (once per turn)
   PL: - Moc Końcowa wszystkich Umiejętności Hong Lu +1\n- Po wygranej w Starciu sojusznik (łącznie z tą jednostką) z najniższą Poczytalnością regeneruje 5 Poczytalności\n- Po śmierci sojusznika ta jednostka zyskuje 2 Wzrosty Mocy Ataku, a pozostali 1 Wzrost Mocy Ataku w następnej turze (raz na turę)

187. [AI · desc] - 홍루의 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs.json :: dataList[id=DarkHonglu_Ai].desc
   EN: - Hong Lu's Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +3\n- Po wygranej w Starciu sojusznik (łącznie z tą jednostką) z najniższą Poczytalnością regeneruje 5 Poczytalności\n- Po śmierci sojusznika pozostali sojusznicy zyskują na koniec tury 1 Wzrost Mocy Ataku w następnej turze (raz na turę)\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

188. [AI · desc] [홍루 특수 효과]\n- 이번 전투에서 자신의 스킬 공격 종료 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 1회)\n- 피해를 받았을 때, 다음 턴에 참격 피해량 증가 2를 얻음(턴당 1회)
   źródło: Bufs.json :: dataList[id=DarkHonglu_EGOResourceup].desc
   EN: [Hong Lu Exclusive Effect]\n- For this Encounter: after using a Skill Attack, gain 2 additional E.G.O resources of the Skill's Affinity (once per turn)\n- When this unit takes damage, it gains 2 Slash DMG Up next turn (once per turn)
   PL: [Specjalny efekt Hong Lu]\n- W tej walce po zakończeniu ataku Umiejętnością zyskuje 2 dodatkowych zasobów E.G.O jej atrybutu (raz na turę)\n- Po otrzymaniu obrażeń zyskuje w następnej turze 2 Wzrosty Obrażeń Cięcia (raz na turę)

189. [AI · desc] - 홍루의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs.json :: dataList[id=DarkHonglu_Le].desc
   EN: - Hong Lu's Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +1\n- Po wygranej w Starciu sojusznik (łącznie z tą jednostką) z najniższą Poczytalnością regeneruje 5 Poczytalności\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

190. [AI · desc] - 홍루의 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs.json :: dataList[id=DarkHonglu_Nu].desc
   EN: - Hong Lu's Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Końcowa Hong Lu +5\n- Na początku każdej tury wszyscy sojusznicy regenerują 5 Poczytalności (łącznie z tą jednostką)\n- Po śmierci sojusznika pozostali sojusznicy zyskują na koniec tury 1 Wzrost Mocy Ataku w następnej turze (raz na turę)\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\n- Zadawane obrażenia rosną o 30% łącznie utraconego procentu HP w tej walce (maks. 100%)\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

191. [AI · desc] - 홍루의 합 위력 +1\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs.json :: dataList[id=DarkHonglu_Xi].desc
   EN: - Hong Lu's Clash Power +1\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc Starcia Hong Lu +1\n- W tej walce, gdy żyje co najmniej 1 inny sojusznik: otrzymanie obrażeń redukujących HP Hong Lu do 1 nie zabija go — regeneruje 50% HP\n- Jednorazowo unieważnia przemianę w Jadeit; w Starciu z Umiejętnością przemieniającą w Jadeit Moc Starcia +5; po wygranej nie następuje przemiana, przełamanie zostaje wyleczone, Poczytalność Jia Mu maleje o 10, a Jia Mu otrzymuje 2 Wrażliwości\nPo wygranej w Starciu z Jia Mu zyskuje po 1 zasobu losowych atrybutów E.G.O z 3 najbardziej deficytowych

192. [AI · desc] - 속도 최솟값 +2\n- 기본 공격 스킬 사용 시 기본 위력 +3, 피해량 +(90/코인수)%\n\n- ‘노을빛 검’에 아래 효과 추가\n· 마지막 코인 적중 시 대상의 화상이 15 이상이면, 대상의 화상 발동. 대상의 화상 횟수 1 감소\n\n- ‘타오르는 일격’에 아래 효과 추가\n· 피해량 +150%\n· 사용 시 모든 코인이 파괴 불가 코인으로 변경됨\n· 적에게 공격 적중 시 대상의 화상 발동. 대상의 화상 횟수 1 감소\n· 사용 시 작열지대를 최대 100 소모하고 소모한 수치 1당, 피해량 +1.5% (최대 150%)\n\n- 이번 턴에 체력이 0이 되는 피해를 받았을 때, 피해로 인한 흐트러짐 상태를 해제하고 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnFaustDying].desc
   EN: - Min Speed +2\n- On Base Attack Skill Use: Gain Base Power +3 and deal +(90 / # of Coins)% damage\n\n- Apply the following effects to "Sunset Blade"\n· On final Coin Hit: If target has 15+ Burn, activate Burn on target; then, reduce target's Burn Count by 1\n\n- Apply the following effects to "Blazing Strike"\n· Deal +150% damage\n· On Use: Convert all Coins into Unbreakable Coins\n· On Hit against an enemy, activate Burn on target; then, reduce target's Burn Count by 1\n· On Use: Consume up to 100 Scorchfield and deal +1.5% damage for every Scorchfield consumed (max 150%)\n\n- When this unit takes damage that brings its HP down to 0 this turn, this unit's HP cannot drop below 1 for the turn, and recovers from Stagger when Staggered due to damage (once per Encounter)\n\n* Scorchfield Effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Minimalna Szybkość +2\n- Przy użyciu bazowej Umiejętności ataku zyskuje Moc Bazową +3 i zadaje +(90 / liczba monet)% obrażeń\n\n- Dodaje następujące efekty do „Ostrza Zachodu Słońca”:\n· Przy trafieniu ostatnią monetą, jeśli cel ma 15 lub więcej Podpalenia, aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n\n- Dodaje następujące efekty do „Płonącego Ciosu”:\n· Zadaje +150% obrażeń\n· Przy użyciu wszystkie monety stają się Niezniszczalnymi Monetami\n· Przy trafieniu wroga aktywuje Podpalenie celu. Traci 1 Licznik Podpalenia celu\n· Przy użyciu zużywa do 100 Strefy Żaru i zadaje +1,5% obrażeń za każdą zużytą wartość (maks. 150%)\n\n- Gdy w tej turze otrzyma obrażenia, które obniżają HP do 0, dochodzi do siebie z Przełamania spowodowanego tymi obrażeniami, a HP nie spada poniżej 1 w tej turze (raz na walkę)\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Podpaleniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

193. [AI · desc] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 8 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 45 미만으로 감소하지 않음\n\n- 턴 시작 시 불안정 E.G.O::밀랍날개 상태가 되며, 최대 체력의 50%만큼 체력 회복, 정신력 최대치로 회복 (전투당 1회)\n- 턴 시작 시 정신력이 0 이하여도 불안정 E.G.O::밀랍날개 상태가 유지됨\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 20% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 2 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnGregorDying].desc
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 8 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 45\n\n- Turn Start: enter the Volatile E.G.O::Waxen Pinion State, heal 50% HP, and heal SP to max (once per Encounter)\n- Volatile E.G.O::Waxen Pinion State is maintained even when this unit has 0 or lower SP at Turn Start\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 20% of max HP\n  · When hit while this unit has Shield, inflict 2 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Przy 3 lub więcej Progach Przełamania usuwa pierwszy z nich\n- Na koniec tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania; a jeśli ma Uptie 3 lub wyższe, zamienia 1 bazową Umiejętność w Umiejętność 3\n(pomijając Wymuszone Przełamanie; raz na walkę; priorytet dla Umiejętności najniższej rangi)\n\n- Na początku tury regeneruje 8 Poczytalności\n- Z powodu efektów pasywu „Niestabilnej Skorupy Jaźni”, efektów bazowych Umiejętności ataku i efektu Niestabilnej Żarliwości Poczytalność tej jednostki nie spada poniżej 45\n\n- Na początku tury wchodzi w stan Niestabilne E.G.O::Woskowe Skrzydło, regeneruje HP równe 50% maks. HP i przywraca Poczytalność do maksimum (raz na walkę)\n- Stan Niestabilne E.G.O::Woskowe Skrzydło utrzymuje się nawet, gdy na początku tury Poczytalność wynosi 0 lub mniej\n\n- W stanie Niestabilne E.G.O::Woskowe Skrzydło zyskuje następujące efekty:\n· Na początku tury zyskuje Tarczę równą 20% maks. HP\n· Przy trafieniu posiadając Tarczę, nadaje atakującemu 2 Podpalenia (2 razy na turę)\n· Aktywuje Strefę Żaru na tym polu\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Podpaleniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

194. [AI · desc] - 흐트러짐 구간이 3개 이상이면, 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 인격 동기화 단계가 3단계 이상이면, 기본 스킬 1개를 스킬 3으로 변경\n(강제 흐트러짐 제외, 전투당 1회, 등급이 가장 낮은 스킬 우선)\n\n- 턴 시작 시 정신력 5 회복\n- 패시브'불안정한 자아의 껍질'과 기본 공격 스킬의 효과와 불안정한 격정 효과로 인해, 정신력이 25 미만으로 감소하지 않음\n\n- 불안정 E.G.O::밀랍날개 상태일 시, 다음 효과 추가\n· 턴 시작 시 최대 체력의 15% 만큼 보호막을 얻음\n· 보호막이 있는 동안 피격 시, 공격자에게 화상 1 부여 (턴당 2회)\n· 해당 장소에서 작열지대 활성화\n\n※ 작열지대 효과\n- 해당 장소에서 발생한 화상 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함
   źródło: Bufs.json :: dataList[id=DawnGregor].desc
   EN: - If this unit has 3+ Stagger Thresholds, remove the first Stagger Threshold\n- Turn End: If this unit is Staggered, recover from Stagger; if this unit is at Uptie 3 or higher, replace 1 of its Base Skills with Skill 3\n(excluding forced Staggers; once per Encounter; prioritizes the Skill of lowest rank)\n\n- Turn Start: Heal 5 SP\n- Passive "Unstable Shell of Ego" effects, Base Attack Skill effects, and Volatile Passion effects cannot reduce this unit's SP below 25\n\n- When in Volatile E.G.O::Waxen Pinion state, gain the following effects:\n  · Turn Start: Gain Shield equal to 15% of max HP\n  · When hit while this unit has Shield, inflict 1 Burn against the attacker (2 times per turn)\n  · Activate Scorchfield on this field\n\n※ Scorchfield effects\n- Stores all Burn damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters
   PL: - Przy 3 lub więcej Progach Przełamania usuwa pierwszy z nich\n- Na koniec tury, jeśli jednostka jest Przełamana, dochodzi do siebie z Przełamania; a jeśli ma Uptie 3 lub wyższe, zamienia 1 bazową Umiejętność w Umiejętność 3\n(pomijając Wymuszone Przełamanie; raz na walkę; priorytet dla Umiejętności najniższej rangi)\n\n- Na początku tury regeneruje 5 Poczytalności\n- Z powodu efektów pasywu „Niestabilnej Skorupy Jaźni”, efektów bazowych Umiejętności ataku i efektu Niestabilnej Żarliwości Poczytalność tej jednostki nie spada poniżej 25\n\n- W stanie Niestabilne E.G.O::Woskowe Skrzydło zyskuje następujące efekty:\n· Na początku tury zyskuje Tarczę równą 15% maks. HP\n· Przy trafieniu posiadając Tarczę, nadaje atakującemu 1 Podpalenia (2 razy na turę)\n· Aktywuje Strefę Żaru na tym polu\n\n※ Efekty Strefy Żaru\n- Gromadzi wszystkie obrażenia Podpaleniem zadane w tej strefie\n- Resetuje się przy zmianie strefy walki\n- Wartość współdzielona przez wszystkie jednostki

195. [AI · desc] - 최댓값: 2\n- 이 효과는 합산되지 않고, 갱신됨\n- 턴 종료 시 1 감소\n- 이 효과를 얻으면 다음 턴에 아래 효과 적용\n· 속도가 최솟값으로 고정됨\n· 방어 레벨 증가 5 얻음\n· (10 / 자신의 슬롯 수)만큼 자신의 각 슬롯 도발치 증가\n· 스킬 지정 시 속도에 관계 없이 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)\n· 합 승리시 진동 폭발\n· 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: Bufs.json :: dataList[id=DefensiveStance].desc
   EN: - Max Value: 2\n- This effect does not compound in potency; stacking it only extends its duration.\n- Reduced by 1 at Turn End\n- When a unit gains this effect, gain the following effects next turn:\n  · Fix this unit's Speed to its minimum value\n  · Gain 5 Defense Level Up\n  · Each of this unit's Slots gain +(10 / this unit's # of Slots) Aggro\n  · When chaining Skills, this unit can draw enemies' attack toward this unit regardless of Speed (Focused Encounters only)\n  · Upon Clash Win, trigger Tremor Burst\n  · Cannot be Staggered by damage
   PL: - Maks.: 2\n- Nie kumuluje się — nadanie przedłuża czas działania\n- Na koniec tury maleje o 1\n- Po nadaniu, w następnej turze:\n· Szybkość zostaje zablokowana na wartości minimalnej\n· 5 Wzrostów Poziomu Obrony\n· Każdy slot zyskuje +(10/liczba slotów) Wartości Prowokacji\n· Może przyciągać ataki wrogów niezależnie od Szybkości przy wskazywaniu Umiejętności (tylko walki skupione)\n· Po wygranej w Starciu wywołuje Wybuch Wstrząsu\n· Nie zostaje przełamany przez obrażenia

196. [AI · desc] 기본값 : 3\n자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n턴 종료시 1 감소\n부여한 캐릭터가 퇴각 또는 사망하거나, 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 동일한 효과가 부여될 경우 교체됨.\n\n적에게 사망 시, 공격자에게 다음 턴에 취약 2를 부여하고, 이 효과 부여자가 다음 턴에 공격 위력 증가 2, 피해량 증가 3 얻음 (턴당 1회)
   źródło: Bufs.json :: dataList[id=DespairKnightEGOProtect].desc
   EN: Base Stack: 3\nThis unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nTurn End: Lose 1 Stack\nExpires when the character that applied this effect retreats, is defeated, or applies this effect to a different target; replaced when another character applies an equivalent effect\n\nIf this unit is defeated by an enemy, inflict 2 Fragile against the attacker next turn, and the unit that applied this effect gains 2 Attack Power Up and 3 Damage Up next turn (once per turn)
   PL: Wartość bazowa: 3\nOdporności na Typy Ataku tej jednostki powyżej 1.5 zostają doprowadzone do 1.5 (poza Stanem Przełamania)\nJeśli jednostka jest Przełamana, otrzymuje -30% obrażeń (łącznie z wymuszonym Przełamaniem)\n\nNa koniec tury maleje o 1\nZnika, gdy nadający się wycofa, polegnie lub przeniesie ten efekt na inną jednostkę; zastępowany, gdy inna jednostka nada równoważny efekt\n\nPo śmierci z rąk wroga nadaje atakującemu w następnej turze 2 Wrażliwości, a nadający ten efekt zyskuje w następnej turze 2 Wzrosty Mocy Ataku i 3 Wzrosty Obrażeń (raz na turę)

197. [AI · name] 눈물로 벼려낸 검
   źródło: Bufs.json :: dataList[id=DespairKnightEGOSword].name
   EN: Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami

198. [AI · name] 점혈 - 돈키호테
   źródło: Bufs.json :: dataList[id=DianxueDonQuixote].name
   EN: Nerve Strike - Don Quixote
   PL: Punkt Witalny - Don Quixote

199. [AI · desc] 수치가 4 이상이면 동랑이 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptiness].desc
   EN: At 4+ Count, Dongrang becomes staggered.
   PL: Przy wartości 4 lub wyższej Dongrang zostaje przełamany

200. [AI · desc] 이번 턴 동안 아군을 공격함\n흐트러짐 상태가 되면 다음 턴 시작 시 상태 해제\n2턴 동안 해제되지 않으면, 턴 종료 시 정신력이 30 감소하고, 상태 해제
   źródło: Bufs.json :: dataList[id=DongbaekFascination].desc
   EN: Targets allies for attacks\nWhen staggered, remove this effect next turn\nIf this effect isn't removed for 2 turns, lose 30 SP and remove it at the end of the turn
   PL: W tej turze atakuje sojuszników\nPo przełamaniu efekt znika na początku następnej tury\nJeśli nie zostanie zdjęty przez 2 tury, na koniec tury traci 30 Poczytalności i znika

201. [AI · desc] 턴 종료 시 수치가 6 이상이면 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=DongbaekScatterPetal].desc
   EN: Turn End: At 6+ Count, become staggered
   PL: Na koniec tury, przy wartości 6 lub wyższej, zostaje przełamany

202. [AI · desc] 기본값: 0\n최댓값: 3\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 수치당 공격 레벨 증가 2, 방어 레벨 감소 2 얻음\n- 턴 시작 시 수치가 3 이상이면, 오혈 1 얻음 (전투당 1회)\n- 턴 종료 시 1 증가\n※ 위 효과만으로 증가할 수 있음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루 - 종'스킬을 사용함. 해당 스킬 종료 시 매화첨 제거.\n턴 종료시 체력이 1이 되는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루 - 종'스킬 사용.
   źródło: Bufs.json :: dataList[id=DragonLance].desc
   EN: Base Stack: 0\nMax Stack: 3\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: gain 2 Offense Level Up and 2 Defense Level Down for every Stack\n- Turn Start: at 3+ Stack, gain 1 Tarnished Blood (once per Encounter)\n- Turn End: gain 1 Stack\n※ Cannot raise the effect's Stack by any other means than the ones above\n- Expires upon death or Retreat\n\n- When this unit takes damage that brings their HP down to 0: instead of letting this unit's HP drop below 1, or becoming Staggered or Defeated, use the 'Tears of the Tarnished Blood - The End' Skill at the very end of that turn. Remove the Flower-burying Wedge when the Skill ends.\nWhen this unit takes damage that brings their HP down to 1 at Turn End, use 'Tears of the Tarnished Blood - The End' Skill based on this unit's Speed next turn
   PL: Wartość bazowa: 0\nMaks.: 3\n- Wszystkie monety skrajnie lewej bazowej Umiejętności ataku na panelu stają się Monetami Niezniszczalnymi\n- Na początku tury za każdą wartość: 2 Wzrosty Poziomu Ataku i 2 Spadki Poziomu Obrony\n- Na początku tury, przy wartości 3 lub wyższej, zyskuje 1 Splamionej Krwi (raz na walkę)\n- Na koniec tury wartość rośnie o 1\n※ Efekt rośnie wyłącznie dzięki powyższym regułom\n- Znika po śmierci lub Odwrócie\n\n- Gdy jednostka otrzyma obrażenia redukujące HP do 0: zamiast utraty HP poniżej 1, przełamania lub śmierci, używa na samym końcu tej tury Umiejętności „Łzy Splamionej Krwi - Kres”. Po zakończeniu Umiejętności Klin Pogrzebania Kwiatów znika.\nGdy na koniec tury jednostka otrzyma obrażenia redukujące HP do 1, w następnej turze użyje Umiejętności „Łzy Splamionej Krwi - Kres” według własnej Szybkości

203. [AI · name] 결투 선포 - 돈키호테
   źródło: Bufs.json :: dataList[id=DuelDeclaration_DonQuixote].name
   EN: Declared Duel - Don Quixote
   PL: Wyzwanie na Pojedynek - Don Quixote

204. [AI · desc] 3턴간 흐트러짐 상태가 되고 퇴각 관련 기능이 작동하지 않음\nkqe-1j-23이 흐트러짐 상태인 경우 해제됨
   źródło: Bufs.json :: dataList[id=Duress].desc
   EN: Become Staggered for 3 turns; disable any Retreat-related abilities\nRemove this effect when kqe-1j-23 becomes Staggered
   PL: Pozostaje przełamana przez 3 tury; zdolności odwrotu są wyłączone\nEfekt znika, gdy kqe-1j-23 zostanie przełamane

205. [AI · name] 구속
   źródło: Bufs.json :: dataList[id=Duress].name
   EN: Captivity
   PL: Więzy

206. [AI · desc] - 최댓값: 7\n- 흐트러짐 상태가 되면, 비상용 역장 배터리를 전부 소모하고, 소모된 수치만큼 충전 역장 얻음
   źródło: Bufs.json :: dataList[id=EmergencyChargeForceField].desc
   EN: - Max Stack: 7\n- When Staggered, consume all Emergency Barrier Battery Stack and gain Charge Barrier by the Stack consumed
   PL: - Maks.: 7\n- Po przełamaniu zużywa wszystkie stosy i zyskuje Bariery Ładunku równe zużytej liczbie

207. [AI · desc] 피격 시 공격자의 충전 횟수 1 증가. 우울 속성으로 피격 시 자신의 파열 횟수 1 증가. 이후 수치 1 감소
   źródło: Bufs.json :: dataList[id=EmittedCurrent].desc
   EN: When hit, the attacker gains +1 Charge Count; when hit with a Gloom attack, gain +1 Rupture Count, then reduce Count by 1
   PL: Przy trafieniu atakujący zyskuje +1 Licznika Ładowania; przy trafieniu atakiem Przygnębienia zyskuje +1 Licznika Rozdarcia, po czym wartość maleje o 1

208. [AI · name] 흉탄
   źródło: Bufs.json :: dataList[id=FellBulletPersonality].name
   EN: Fell Bullet
   PL: Złowieszcza Kula

209. [AI · desc] 패닉 상태면 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=Fragile_Mind_Panic].desc ; dataList[id=Fragile_Mind_Panic].summary
   EN: In panic, become staggered.
   PL: W stanie Paniki zostaje przełamany

210. [AI · name] 마탄
   źródło: Bufs.json :: dataList[id=FreischutzShotCount].name
   EN: Magic Bullet
   PL: Zaczarowana Kula

211. [AI · desc] - 가하는 피해량 +20%\n- 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 30)
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_1st].desc
   EN: - Deals +20% damage\n- Raise the target's Stagger Threshold by damage dealt (max 30)
   PL: - Zadawane obrażenia +20%\n- Podnosi Próg Przełamania celu o zadane obrażenia (maks. 30)

212. [AI · desc] - 가하는 피해량 +30%\n- 공격 시작 전 가중치 3 증가\n- 적중시 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 20), 다음 턴에 취약 3 부여
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_4th].desc
   EN: - Deal +30% damage\n- Before Attack: gain +3 Atk Weight\n- On Hit, raise the target's Stagger Threshold by damage dealt (max 20); then, inflict 3 Fragility next turn
   PL: - Zadawane obrażenia +30%\n- Przed atakiem: wagi +3\n- Przy trafieniu podnosi Próg Przełamania celu o zadane obrażenia (maks. 20), a w następnej turze nadaje 3 Wrażliwości

213. [AI · desc] - 공격 시작 전 가중치 6 증가\n- 적중시 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 30)\n- 메인 타겟의 화상 7당 코인을 재사용함 (최대 2회 재사용)\n- 더하기 코인 스킬 기본 위력 16 감소\n- 빼기 코인 스킬 기본 위력 22 감소\n - 더하기 코인 위력 8 감소\n - 빼기 코인 위력 12 감소
   źródło: Bufs.json :: dataList[id=FreishutzOutisEgoBullet_6th].desc
   EN: - Before Attack: gain +6 Atk Weight\n- On Hit, raise the target's Stagger Threshold by damage dealt (max 30)\n- Reuse the Coin for every 7 Burn on the main target (2 times max)\n- Plus Coin Skill Base Power -16\n- Minus Coin Skill Base Power -22\n - Plus Coin Power -8\n - Minus Coin Power -12
   PL: - Przed atakiem: wagi +6\n- Przy trafieniu podnosi Próg Przełamania celu o zadane obrażenia (maks. 30)\n- Używa monety ponownie za każde 7 Podpalenia na głównym celu (maks. 2 razy)\n- Moc Bazowa Umiejętności z monetą plus -16\n- Moc Bazowa Umiejętności z monetą minus -22\n- Moc monety plus -8\n- Moc monety minus -12

214. [AI · desc] - 우울 속성 스킬로 받는 피해 +10%\n- 정신력이 있는 대상이면, 패닉 유형이 ‘고독’으로 변경됨\n- 정신력이 없는 대상이면, 턴 종료시 침잠 횟수 2 증가\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n※ 고독 패닉 효과\n- 사기 저하 : 턴 종료시 침잠 횟수 2 증가\n- 패닉 : 턴 종료시 침잠 횟수 3 증가
   źródło: Bufs.json :: dataList[id=GodokPanicType].desc
   EN: - Take +10% damage from Gloom Skills\n- SP Units: Change their Panic Type to 'Solitude'\n- Non-SP Units: Gain +2 Sinking Count at Turn End\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Non-SP Units" conditional to certain enemies that have SP but cannot change their Panic Types\n\n※ Solitude Panic Effect:\n- Low Morale: Gain +2 Sinking Count at Turn End\n- Panic: Gain +3 Sinking Count at Turn End
   PL: - Otrzymuje +10% obrażeń od Umiejętności Przygnębienia\n- Jednostki z Poczytalnością: zmienia rodzaj Paniki na „Samotność”\n- Jednostki bez Poczytalności: na koniec tury zyskuje 2 Liczniki Zatonięcia\n\n- Na koniec tury maleje o 1\n- Nie kumuluje się — nadanie zastępuje bieżącą wartość\n- Jednostki z Poczytalnością, które nie mogą zmieniać rodzaju Paniki, podlegają regułom jednostek bez Poczytalności\n※ Efekty Paniki „Samotności”\n- Spadek Moralu: na koniec tury zyskuje 2 Liczniki Zatonięcia\n- Panika: na koniec tury zyskuje 3 Liczniki Zatonięcia

215. [AI · desc] - 우울 속성 스킬로 받는 피해 +10%\n- 패닉 유형이 ‘고독’으로 변경됨\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨
   źródło: Bufs.json :: dataList[id=GodokPanicType_Main].desc
   EN: - Take +10% damage from Gloom Skills\n- Change Panic Type to 'Solitude'\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value
   PL: - Otrzymuje +10% obrażeń od Umiejętności Przygnębienia\n- Zmienia rodzaj Paniki na „Samotność”\n\n- Na koniec tury maleje o 1\n- Nie kumuluje się — nadanie zastępuje bieżącą wartość

216. [AI · desc] - 우울 속성 스킬로 받는 피해 +10%\n- 턴 종료시 침잠 횟수 2 증가\n\n- 턴 종료시 1 감소\n- 이 효과는 합산되지 않고 갱신됨
   źródło: Bufs.json :: dataList[id=GodokPanicType_Sub].desc
   EN: - Take +10% damage from Gloom Skills\n- Turn End: Gain +2 Sinking Count\n\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value
   PL: - Otrzymuje +10% obrażeń od Umiejętności Przygnębienia\n- Na koniec tury zyskuje 2 Liczniki Zatonięcia\n\n- Na koniec tury maleje o 1\n- Nie kumuluje się — nadanie zastępuje bieżącą wartość

217. [AI · desc] - 최댓값 : 1\n- 방어 레벨 +3\n- 이번 전투에서 처음으로 흐트러지면, 턴 종료시 흐트러짐을 해제 (강제 흐트러짐 제외. 전투당 1회)
   źródło: Bufs.json :: dataList[id=GoldBuffet].desc
   EN: - Max Stack: 1\n- Defense Level +3\n- Turn End: If this unit was Staggered for the first time in this Encounter, recover from Stagger (excluding forced Stagger; once per Encounter)
   PL: - Maks.: 1\n- Poziom Obrony +3\n- Przy pierwszym Przełamaniu w tej walce na koniec tury dochodzi do siebie z Przełamania (poza wymuszonym Przełamaniem; raz na walkę)

218. [AI · desc] - 스킬 3 기본 위력 +1\n- 자신의 가장 왼쪽 슬롯에 <color=#15c3ee>우울</color> 속성인 기본 공격 스킬 또는 E.G.O 스킬을 장착하고 사용 시 ‘코이코이’의 ‘짝패’ 관련 효과 발동
   źródło: Bufs.json :: dataList[id=HanafudaThree].desc
   EN: - Skill 3 Base Power +1\n- When this unit equips and uses a <color=#15c3ee>Gloom</color> Base Attack Skill or E.G.O Skill on its leftmost Skill Slot, activate the "forming a Hand" effects on the "Koi-Koi" Passive
   PL: - Moc Bazowa Umiejętności 3 +1\n- Wyposażając i używając na skrajnie lewym slocie bazowej Umiejętności ataku lub Umiejętności E.G.O atrybutu <color=#15c3ee>Przygnębienia</color>, aktywuje efekt „Ręka” pasywu „Koi-Koi”

219. [AI · desc] - 최댓값 : 6\n- 스킬을 버릴 때 자신의 최대 체력의 (지식 단련 x 1.5)%만큼의 보호막을 얻음 (턴 당 1회)\n- 탐구한 지식이 2 이상인 상태에서 스킬을 버릴 때, 합 위력 증가 1 얻음 (턴 당 1회)\n- 적에게 공격 스킬로 피격받아 체력 피해를 입을 때마다 1 감소\n- 흐트러질 시 효과 소멸됨
   źródło: Bufs.json :: dataList[id=KnowledgeTraining].desc
   EN: - Max Value: 6\n- When Discarding a Skill, gain (Erudition x 1.5)% of this unit's max HP as Shield (once per turn)\n- If this unit Discards a Skill at 2+ Insight, gain 1 Clash Power (once per turn)\n- Reduced by 1 when taking HP damage after getting hit by an enemy's Attack Skill\n- Expires when Staggered
   PL: - Maks.: 6\n- Odrzucając Umiejętność, zyskuje Tarczę równą (Biegłość x 1,5)% Maks. HP (raz na turę)\n- Odrzucając Umiejętność przy 2 lub więcej Zgłębionej Wiedzy, zyskuje 1 Wzrost Mocy Starcia (raz na turę)\n- Maleje o 1 przy każdej utracie HP od trafienia Umiejętnością ataku wroga\n- Znika po przełamaniu

220. [AI · desc] - 속도 최솟값, 최댓값 +1\n- 이번 턴에 처음으로 사용하는 기본 공격 스킬의 최종 위력 +2\n- 해당 스킬 적중시마다 최대 체력의 2%만큼 체력 피해를 입음 (최대 10%, 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음)\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=MatchesPersonality].desc
   EN: - Min & Max Speed +1\n- This turn's first-used Base Attack Skill gains Final Power +2\n- Take 2% HP damage On Hit with the affected Skill (max 10%; this damage does not Stagger or reduce this unit's HP below 1)\n- Expires at Turn End
   PL: - Minimalna i maksymalna Szybkość +1\n- Pierwsza użyta w tej turze bazowa Umiejętność ataku zyskuje Moc Końcową +2\n- Przy każdym trafieniu tą Umiejętnością otrzymuje obrażenia HP równe 2% maks. HP (maks. 10%; te obrażenia nie Przełamią ani nie obniżą HP poniżej 1)\n- Znika na koniec tury

221. [AI · desc] - 최댓값: 3\n- 자신의 보통(1.0)을 초과하는 물리 내성을 보통(1.0)으로 변경 (흐트러진 경우 제외)\n- 스킬로 받는 피해량 30 + (중지 - 원한 문신 [<s>큰 누님</s>] 수치 x 4)%만큼 감소 (최대 50%, 소수점 버림)\n- 합 승리시 (합 횟수 x 5)만큼 정신력 추가로 오름 (최대 15)\n- 턴 종료시 자신의 스킬 효과로 이번 턴 정신력이 감소했으면, 다음 턴에 기본 스킬로 가하는 피해량 +10% (턴당 1회)\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=MiddleFatherGutsOutis].desc
   EN: - Max Stack: 3\n- Fix any Attack Type Resistances that exceed Normal (1.0) to Normal (unless Staggered)\n- Take -(30 + (The Middle - Vengeance Tattoo [<s>Great Sister</s>] Stack x 4))% damage from Skills (max 50%; rounded down)\n- On Clash Win, heal an additional (Clash count x 5) SP (max 15)\n- Turn End: If this unit lost SP this turn due to its Skill effects, deal +10% damage next turn using Base Skills (once per turn)\n- Turn End: Lose 1 Stack
   PL: - Maks.: 3\n- Przywraca każdą Odporność na Typy Ataku powyżej Normalnej (1.0) do Normalnej (1.0) (poza Stanem Przełamania)\n- Otrzymuje -(30 + (wartość Środkowy - Tatuaż Zemsty [<s>Wielka Siostra</s>] x 4))% obrażeń od Umiejętności (maks. 50%, zaokrąglona w dół)\n- Przy wygranej Starciu regeneruje dodatkowo (liczba Starć x 5) Poczytalności (maks. 15)\n- Na koniec tury, jeśli w tej turze Poczytalność tej jednostki spadła z powodu jej własnych Umiejętności, zadaje w następnej turze +10% obrażeń bazowymi Umiejętnościami (raz na turę)\n- Na koniec tury maleje o 1

222. [AI · name] 원한 문신
   źródło: Bufs.json :: dataList[id=MiddleFingerTattooID].name
   EN: Vengeance Tattoo
   PL: Tatuaż urazy

223. [AI · desc] - 최댓값: 30\n- 스킬 효과로 진동 폭발 시 이 효과 수치 1당, 나태 피해 1 입음 (최대 10, 스킬당 1회)\n- 턴 종료 시 수치가 4 이상이면, 다음 턴에 속박 1 얻음\n- 턴 시작 시 전장에 오트쿠튀르::르누아르 브랜드 매니저 돈키호테가 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=NoirNailDonQuixote].desc
   EN: - Max Stack: 30\n- Upon Tremor Burst due to Skill effects, take 1 Sloth damage for every Stack (max 10; once per Skill)\n- Turn End: At 4+ Stack, gain 1 Bind next turn\n- Turn Start: If Haute Couture::Le Noir Brand Manager Don Quixote is not on the field, expires
   PL: - Maks.: 30\n- Przy Wybuchu Wstrząsu z powodu efektu Umiejętności otrzymuje 1 obrażeń Lenistwa za każdą wartość (maks. 10, raz na Umiejętność)\n- Na koniec tury, przy 4 lub więcej wartości, zyskuje w następnej turze 1 Spętania\n- Na początku tury znika, jeśli na polu nie ma Haute Couture::Menedżerka Marki Le Noir Don Quixote

224. [AI · desc] - 최댓값 : 1\n- 공격 레벨 +3, 방어 레벨 +3\n- 충전 인격이면, 스킬 사용시 정신력 5 회복 (턴당 1회)\n- 기본 스킬 적중시, 해당 코인 최종 피해량의 5%만큼 참격 피해\n- 턴 종료시 소멸
   źródło: Bufs.json :: dataList[id=NoirScissorShield].desc
   EN: - Max Stack: 1\n- Offense Level +3, Defense Level +3\n- On Skill Use, heal 5 SP if this unit is a Charge ID (once per turn)\n- On Base Skill Hit, deal Slash damage equal to 5% of each Coin's final damage\n- Expires at Turn End
   PL: - Maks.: 1\n- Poziom Ataku +3, Poziom Obrony +3\n- Jeśli to Tożsamość Ładowania, przy użyciu Umiejętności regeneruje 5 Poczytalności (raz na turę)\n- Przy trafieniu bazową Umiejętnością zadaje obrażenia Cięciem równe 5% końcowych obrażeń każdej monety\n- Znika na koniec tury

225. [AI · desc] - 최댓값: 100\n- 턴 시작 시 자신의 최대 체력의 (수치/5)%만큼 보호막 얻음 (소수점 버림)\n- 수치가 25 이상이면, 기본 공격 스킬 사용 시 모든 코인이 파괴 불가 코인이 됨\n- 수치가 40 이상이면, 자신은 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)
   źródło: Bufs.json :: dataList[id=NoirShieldUpDonQuixote].desc
   EN: - Max Stack: 100\n- Turn Start: Gain Shield equal to (Stack / 5)% of this unit's max HP (rounded down)\n- At 25+ Stack, On Base Attack Skill Use, convert all Coins into Unbreakable Coins\n- At 40+ Stack, this unit cannot be Staggered (excluding forced Staggers)
   PL: - Maks.: 100\n- Na początku tury zyskuje Tarczę równą (wartość / 5)% maks. HP (zaokrąglona w dół)\n- Przy 25 lub więcej wartości, przy użyciu bazowej Umiejętności ataku, wszystkie monety stają się Niezniszczalnymi Monetami\n- Przy 40 lub więcej wartości ta jednostka nie może zostać Przełamana (poza wymuszonym Przełamaniem)

226. [AI · desc] - 최댓값: 5\n- 모든 아군 인격에게 아래 효과 부여\n· 스킬 사용 시 각 아군의 최대 체력의 (돈키호테의 보존 위력 x 2)%만큼 보호막 얻음 (턴당 1회, 최대 10%)\n\n- 모든 르누아르 소속 아군 인격에게 아래 효과 부여\n· 공격 레벨 +(돈키호테의 보존 위력/3) (소수점 버림, 최대 2)\n· 방어 레벨 +(돈키호테의 보존 위력/2) (소수점 버림, 최대 3)\n\n- 모든 적에게 아래 효과 부여\n· 속도 최솟값, 최댓값 -1 (이 효과로 속도 최솟값, 최댓값이 1 미만이 되지 않음)\n· 진동 폭발 시 받는 흐트러짐 피해량 +10%\n· 충전 횟수 또는 특수 충전을 소모하는 스킬로 받는 피해량 +10% (르누아르 소속 아군 인격의 스킬이면, 대신 2배로 적용)\n\n- 턴 종료 시 수치 1 감소
   źródło: Bufs.json :: dataList[id=OathFieldDonQuixote].desc
   EN: - Max Stack: 5\n- Apply the following effect on all allied Identities:\n  · On Skill Use, each ally gains Shield equal to (Preservation Potency on Don Quixote x 2)% of their respective max HP (once per turn, max 10%)\n\n- Apply the following effects on all "Le Noir" allied Identities:\n  · Offense Level +(Preservation Potency on Don Quixote / 3) (rounded down; max 2)\n  · Defense Level +(Preservation Potency on Don Quixote / 2) (rounded down; max 3)\n\n- Apply the following effects on all enemies:\n  · Min & Max Speed -1 (this effect cannot reduce Min & Max Speed below 1)\n  · Stagger Threshold raised by Tremor Burst +10%\n  · Take +10% damage from Skills that consume Charge Count or Unique Charge (from "Le Noir" allied Identities' Skills, take +20% damage instead)\n\n- Turn End: Lose 1 Stack
   PL: - Maks.: 5\n- Nadaje następujący efekt wszystkim sojuszniczym osobowościom:\n· Przy użyciu Umiejętności każdy sojusznik zyskuje Tarczę równą (Moc Zachowania Don Quixote x 2)% swojego maks. HP (raz na turę, maks. 10%)\n\n- Nadaje następujące efekty wszystkim sojuszniczym osobowościom Le Noir:\n· Poziom Ataku +(Moc Zachowania Don Quixote / 3) (zaokrąglona w dół, maks. 2)\n· Poziom Obrony +(Moc Zachowania Don Quixote / 2) (zaokrąglona w dół, maks. 3)\n\n- Nadaje następujące efekty wszystkim wrogom:\n· Minimalna i maksymalna Szybkość -1 (ten efekt nie obniża Minimalnej i maksymalnej Szybkości poniżej 1)\n· Przy Wybuchu Wstrząsu otrzymuje +10% obrażeń Przełamaniem\n· Otrzymuje +10% obrażeń od Umiejętności zużywających Liczniki Ładowania lub Szczególne Ładowanie (z Umiejętności sojuszniczych osobowości Le Noir zamiast tego otrzymuje +20%)\n\n- Na koniec tury maleje o 1

227. [AI · desc] 호흡 위력, 호흡 횟수를 부여하거나 얻는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityBreath].desc
   EN: Identities that have Base Attack Skills that apply or gain Poise Potency or Poise Count
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające lub zyskujące Moc Oddechu lub Licznik Oddechu

228. [AI · name] 호흡 인격
   źródło: Bufs.json :: dataList[id=PersonalityBreath].name
   EN: Poise ID
   PL: Tożsamość Oddechu

229. [AI · desc] 파열 위력, 파열 횟수 또는 특수 파열을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityBurst].desc
   EN: Identities that have Base Attack Skills that inflict Rupture Potency, Rupture Count, or Unique Rupture
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Rozdarcia, Licznik Rozdarcia lub Szczególne Rozdarcie

230. [AI · name] 파열 인격
   źródło: Bufs.json :: dataList[id=PersonalityBurst].name
   EN: Rupture ID
   PL: Tożsamość Rozdarcia

231. [AI · desc] 충전 또는 특수 충전을 부여하거나 얻거나 소모하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityCharge].desc
   EN: Identities that have Base Attack Skills that apply, gain, or consume Charge or Unique Charge
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające, zyskujące lub zużywające Ładowanie lub Szczególne Ładowanie

232. [AI · name] 충전 인격
   źródło: Bufs.json :: dataList[id=PersonalityCharge].name
   EN: Charge ID
   PL: Tożsamość Ładowania

233. [AI · desc] 화상 위력, 화상 횟수 또는 특수 화상을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityCombustion].desc
   EN: Identities that have Base Attack Skills that inflict Burn Potency, Burn Count, or Unique Burn
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Podpalenia, Licznik Podpalenia lub Szczególne Podpalenie

234. [AI · name] 화상 인격
   źródło: Bufs.json :: dataList[id=PersonalityCombustion].name
   EN: Burn ID
   PL: Tożsamość Podpalenia

235. [AI · desc] 출혈 위력, 출혈 횟수 또는 특수 출혈을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityLaceration].desc
   EN: Identities that have Base Attack Skills that inflict Bleed Potency, Bleed Count, or Unique Bleed
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Krwawienia, Licznik Krwawienia lub Szczególne Krwawienie

236. [AI · name] 출혈 인격
   źródło: Bufs.json :: dataList[id=PersonalityLaceration].name
   EN: Bleed ID
   PL: Tożsamość Krwawienia

237. [AI · desc] 침잠 위력, 침잠 횟수 또는 특수 침잠을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalitySinking].desc
   EN: Identities that have Base Attack Skills that inflict Sinking Potency, Sinking Count, or Unique Sinking
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Zatonięcia, Licznik Zatonięcia lub Szczególne Zatonięcie

238. [AI · name] 침잠 인격
   źródło: Bufs.json :: dataList[id=PersonalitySinking].name
   EN: Sinking ID
   PL: Tożsamość Zatonięcia

239. [AI · desc] 진동 위력, 진동 횟수 또는 특수 진동을 부여하는 기본 공격 스킬을 보유한 인격
   źródło: Bufs.json :: dataList[id=PersonalityVibration].desc
   EN: Identities that have Base Attack Skills that inflict Tremor Potency, Tremor Count, or Unique Tremor
   PL: Tożsamości posiadające bazowe Umiejętności ataku nadające Moc Wstrząsu, Licznik Wstrząsu lub Szczególny Wstrząs

240. [AI · name] 진동 인격
   źródło: Bufs.json :: dataList[id=PersonalityVibration].name
   EN: Tremor ID
   PL: Wstrząsowa Tożsamość

241. [AI · name] 우울 강화
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_H_ALLY].name
   EN: Gloom Boost
   PL: Wzmocnienie Przygnębienia

242. [AI · desc] 아군 인격의 첫 번째 흐트러짐 구간을 무효로 함
   źródło: Bufs.json :: dataList[id=RemoveBreakSection].desc
   EN: The 1st stagger thresholds of allies are nullified
   PL: Unieważnia pierwszy Próg Przełamania sojuszników

243. [AI · summary] 첫 흐트러짐 구간을 무효로 함
   źródło: Bufs.json :: dataList[id=RemoveBreakSection].summary
   EN: Nullify 1st stagger threshold
   PL: Unieważnia pierwszy Próg Przełamania

244. [AI · desc] 대상에게 진동 폭발 또는 흐트러짐 손상을 줄 때, 추가로 고정 피해량 ({0}X3)과 흐트러짐 손상 ({0}X3)% 입힘
   źródło: Bufs.json :: dataList[id=Resonate].desc
   EN: When triggering Tremor Burst or raising Stagger Threshold, deal ({0} * 3) fixed damage and raise Stagger Threshold by ({0} * 3)%
   PL: Wywołując Wyładowanie Wstrząsu lub podnosząc Próg Przełamania celu, zadaje dodatkowo ({0} x 3) obrażeń stałych i podnosi Próg Przełamania o ({0} x 3)%

245. [AI · summary] 진동 폭발 혹은 흐트러짐 손상을 줄 때, 피해량과 흐트러짐 손상을 추가로 줌.
   źródło: Bufs.json :: dataList[id=Resonate].summary
   EN: When triggering Tremor Burst or raising Stagger Thresholds, deal damage and raise Stagger Threshold further
   PL: Wywołując Wybuch Wstrząsu lub podnosząc Próg Przełamania, zadaje dodatkowe obrażenia i podnosi Próg Przełamania

246. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n- 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n- 전투 복귀 시 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: Bufs.json :: dataList[id=RetreatForCommon].desc
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury dochodzi do siebie po przełamaniu i opuszcza walkę (poza wymuszonym przełamaniem; nie liczy się jako śmierć)\n- W walkach łańcuchowych przekazuje swoje sloty jednostce zastępczej i trafia na koniec kolejki rezerwowych (jeśli w następnej turze nie ma kogo zastąpić, opuszcza walkę całkowicie; przy powrocie wraca w kolejności odwrotu)\n- Wracając do walki zachowuje HP i Poczytalność z chwili odwrotu i traci wszystkie efekty poza nielicznymi wyjątkami (przy Poczytalności poniżej 0 zostaje ona wyzerowana)

247. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n· 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n· 전투 복귀 시 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: Bufs.json :: dataList[id=Retreat].desc
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury dochodzi do siebie z Przełamania i wycofuje się z walki (nie dotyczy wymuszonego Przełamania; nie traktowane jako śmierć)\n· W walkach łańcuchowych oddaje swoje sloty jednostce zastępczej i przesuwa się na koniec kolejności rozmieszczenia jednostek rezerwowych (opuszcza walkę całkowicie, jeśli w następnej turze nie ma innych jednostek rezerwowych do zamiany. Przy powrocie do walki wraca w kolejności wycofań)\n· Przy powrocie do walki wraca z HP i Poczytalnością z momentu wycofania i traci wszystkie efekty poza wybranymi kilkoma (przy Poczytalności poniżej 0 resetuje ją do 0)

248. [AI · desc] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n· 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n· 전투 복귀 시 자신의 슬롯 수가 1로 초기화, 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: Bufs.json :: dataList[id=Retreat_FullStop].desc
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury dochodzi do siebie po przełamaniu i opuszcza walkę (poza wymuszonym przełamaniem; nie liczy się jako śmierć)\n· W walkach łańcuchowych przekazuje swoje sloty jednostce zastępczej i trafia na koniec kolejki rezerwowych (jeśli w następnej turze nie ma kogo zastąpić, opuszcza walkę całkowicie; przy powrocie wraca w kolejności odwrotu)\n· Wracając do walki zachowuje HP i Poczytalność z chwili odwrotu i traci wszystkie efekty poza nielicznymi wyjątkami (przy Poczytalności poniżej 0 zostaje ona wyzerowana)

249. [AI · desc] - 최댓값 : 2\n- 속도가 1로 고정됨 \n- 스킬로 받는 피해량 -50%\n- 획득 즉시 흐트러짐 선을 제거 및 흐트러짐 상태일 때 흐트러짐을 해제함\n- 턴 시작시, 도발치 10 얻음\n- 피격 시, 맥동 횟수 1 얻음 (턴당 최대 20회)\n- 턴 종료시 1 감소\n- 퇴각 불가\n- E.G.O 침식 상태가 되지 않고 기본 패닉 상태가 됨 (패닉 변경 효과는 적용 받을 수 있음)\n- 이 상태일 때 ‘목소리에 따라 기꺼이 나의 안으로’가 아닌 수비 스킬을 장착하거나 E.G.O 스킬을 장착할 수 없음
   źródło: Bufs.json :: dataList[id=RougeIshmaelCocoon].desc
   EN: - Max Stack: 2\n- Fix this unit's Speed to 1\n- Take -50% damage from Skills\n- Immediately after gaining this effect, remove Stagger Thresholds; when Staggered, recover from Stagger\n- Turn Start: Gain 10 Aggro\n- When hit, gain +1 Pulsation Count (20 times per turn)\n- Turn End: Lose 1 Stack\n- Cannot Retreat\n- Cannot enter E.G.O Corrosion; instead, enters default Panic state (is affected by Panic-changing effects)\n- While in this state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills
   PL: - Maks.: 2\n- Szybkość zostaje ustalona na 1\n- Otrzymuje -50% obrażeń od Umiejętności\n- Przy zyskaniu tego efektu natychmiast usuwa Progi Przełamania, a będąc Przełamaną, dochodzi do siebie\n- Na początku tury zyskuje 10 Wartości Prowokacji\n- Przy trafieniu zyskuje 1 Licznik Pulsacji (do 20 razy na turę)\n- Na koniec tury maleje o 1\n- Nie może się wycofać\n- Nie wchodzi w Korozję E.G.O; zamiast tego wchodzi w podstawowy stan Paniki (może podlegać efektom zmiany Paniki)\n- W tym stanie nie można wyposażyć Umiejętności Obrony ani Umiejętności E.G.O poza wyłączną Umiejętnością „Jak Głos Przykaże, Radośnie Wstępuję w Głąb Siebie”

250. [AI · desc] - 체력이 10이 되는 피해를 받으면, 해당 턴 동안 체력이 10 미만으로 감소하지 않음\n- 위 효과가 발동한 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음, 이탈이 불가능한 전투에서는 이탈 효과가 발동되지 않으며 턴 종료 시 소멸)\n\n- 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동\n  (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n- 전투 복귀 시 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨\n  (정신력이 0 미만이면, 0으로 초기화)
   źródło: Bufs.json :: dataList[id=RunSinclair].desc
   EN: - When this unit takes damage that brings its HP down to 10, this unit's HP does not drop below 10 for the turn\n- Turn End after the above effect activates: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death; in Encounters where Retreat is disabled, the Retreat effect does not activate and expires at Turn End)\n  · In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n  · When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Po otrzymaniu obrażeń, które obniżają HP do 10, HP tej jednostki nie spada poniżej 10 w tej turze\n- Na koniec tury, w której aktywował się powyższy efekt, dochodzi do siebie z Przełamania i opuszcza walkę (poza Wymuszonym Przełamaniem; nie liczy się jako śmierć; w walkach bez możliwości odwrotu efekt nie aktywuje się i znika na koniec tury)\n\n- W walkach łańcuchowych: przy odwrocie przekazuje liczbę swoich slotów jednostce zastępczej, zostaje wymieniona i przesuwa się na koniec kolejki jednostek rezerwowych\n  (jeśli w następnej turze nie ma rezerwowych do wymiany, opuszcza walkę całkowicie; przy powrocie wraca w kolejności odwrotu)\n- Przy powrocie do walki traci wszystkie efekty poza nielicznymi nadanymi jej efektami, zachowując HP i Poczytalność z momentu odwrotu\n  (przy Poczytalności poniżej 0 jest ona resetowana do 0)

251. [AI · desc] - 특수 침잠\n- 최댓값: 10\n- 수치 1당, 나태 속성, 우울 속성 스킬로 피격 시 받는 피해량 +1%\n- 수치가 최댓값에 도달하면 우울 취약 1 얻음(턴당 1회). 자신의 침잠 위력만큼 우울 피해를 받은 후 소멸 (침잠 횟수 1 감소)\n- 효과를 가진 채 사망하면 정신력이 가장 높은 아군 1명에게 수치의 절반만큼 부여 (소수점 버림)\n- 턴 시작 시 출전 인원 중 LCA 소속 인격이 없으면 소멸
   źródło: Bufs.json :: dataList[id=SheutFracture].desc
   EN: - Unique Sinking\n- Max Stack: 10\n- For every Stack, take +1% more damage from Sloth and Gloom Skills\n- At max Stack, gain 1 Gloom Fragility (once per turn), take Gloom damage equal to Sinking Potency on self (lose 1 Sinking Count), then expires\n- If the unit that has this effect dies, transfer half of its Stack to its ally that has the highest SP (rounded down)\n- Turn Start: If there are no LCA Identities on the field, expires
   PL: - Szczególne Zatonięcie\n- Maks.: 10\n- Za każdą wartość: +1% otrzymywanych obrażeń od Umiejętności Lenistwa i Przygnębienia\n- Przy maksymalnej wartości zyskuje 1 Wrażliwości na Przygnębienie (raz na turę), otrzymuje obrażenia Przygnębieniem równe własnej Mocy Zatonięcia (traci 1 Licznik Zatonięcia), po czym znika\n- Po śmierci nosiciela przenosi połowę stosów (zaokrąglona w dół) na sojusznika z najwyższą Poczytalnością\n- Na początku tury znika, jeśli w składzie nie ma osobowości LCA

252. [AI · desc] (침잠 횟수 x 침잠 위력)만큼 정신 피해를 주고, 침잠 제거\n대상의 정신력이 -45 이하면 초과된 정신 피해를 우울 속성 피해로 가함.\n(정신력이 없는 대상에게는 전부 우울 속성 피해로 적용됨)
   źródło: Bufs.json :: dataList[id=SinkingSurge].desc
   EN: Deal SP damage by (Sinking Count * Sinking Potency), then remove Sinking\nIf target's SP is -45 or lower, the excess SP damage is dealt as Gloom-affinity HP damage\n(Non-SP Units take all of it as Gloom HP damage)
   PL: Zadaje (Licznik Zatonięcia x Moc Zatonięcia) obrażeń Poczytalności i usuwa Zatonięcie\nJeśli Poczytalność celu wynosi -45 lub mniej, nadwyżka obrażeń Poczytalności trafia jako obrażenia Przygnębieniem\n(Jednostki bez Poczytalności otrzymują całość jako obrażenia Przygnębieniem)

253. [AI · desc] {1}번 피격 시 {0}만큼 고정 정신력 피해를 받음. (정신력이 없는 대상에게는 우울 속성 피해로 적용됨)
   źródło: Bufs.json :: dataList[id=Sinking].desc
   EN: The next {1} time(s) the unit is hit, take {0} fixed SP damage. (Non-SP Units take Gloom damage.)
   PL: Przez następne {1} trafienia: {0} stałych obrażeń Poczytalności. (Bez Poczytalności: obrażenia Przygnębienia)

254. [AI · name] 올가미
   źródło: Bufs.json :: dataList[id=Snare].name
   EN: Lasso
   PL: Pętla

255. [AI · desc] - 이 효과 보유 시 아래 효과 적용\n· 가장 왼쪽에 장착한 기본 공격 스킬을 '섬궁'으로 변경하여 전투 시작 시 사용함.\n· 피해, 흐트러짐 손상 효과로 받는 흐트러짐 피해로 인해 흐트러짐 상태가 되지 않음\n· 원호 공격을 사용하지 않음\n- E.G.O 스킬 장착하여 전투를 시작한 경우, 해제됨
   źródło: Bufs.json :: dataList[id=SnipingArrowMode].desc
   EN: - When this unit has this effect, activate the following:\n· Converts the leftmost Base Attack Skill on the Dashboard to "Bow's Glimmer", then uses it at Combat Start\n· This unit cannot be Staggered from taking damage, Tremor Burst, or raised Stagger Threshold\n· Does not trigger <noparse>Assist Attack</noparse>\n· Removed if an E.G.O Skill was equipped at Combat Start
   PL: - Posiadając ten efekt, jednostka:\n· Zamienia skrajnie lewą bazową Umiejętność ataku na „Błysk Łuku” i używa jej na początku walki\n· Nie zostaje przełamana przez obrażenia, Wybuch Wstrząsu ani podniesienie Progu Przełamania\n· Nie wykonuje Ataków Wsparcia\n- Efekt znika, jeśli na początku walki wyposażono Umiejętność E.G.O

256. [AI · desc] 턴 종료 시 횟수가 2 이상이면,\n- 다음 턴에 신속, 합 위력 증가, 취약 {1}만큼 얻음\n- 다음 턴에 얻을 신속보다 속박이 많을 경우, 다음 턴 시작 시 시간 대여 해제, 흐트러짐 상태가 됨\n턴 종료 시 횟수가 1이면, 다음 턴에 속박 {0} 얻음\n턴 종료 시 위력 1 증가, 횟수 1 감소
   źródło: Bufs.json :: dataList[id=TimeRentalTwoPersonality].desc
   EN: Turn End at 2+ Count:\n- Gain {1} Haste, Clash Power Up, and Fragile next turn\n- If this unit is set to gain more Bind than Haste next turn, the Borrowed Time effect expires at the next Turn Start, and this unit gets Staggered\n\nTurn End: At 1 Count, gain {0} Bind next turn\nTurn End: Gain 1 Stack, lose 1 Count
   PL: Na koniec tury, przy Liczniku 2+:\n- W następnej turze zyskuje {1} Pośpiechu, Wzrostów Mocy Starcia i Wrażliwości\n- Jeśli w następnej turze ma otrzymać więcej Spętań niż Pośpiechu, efekt Pożyczonego Czasu znika na początku następnej tury, a jednostka zostaje przełamana\nNa koniec tury, przy Liczniku 1, w następnej turze zyskuje {0} Spętań\nNa koniec tury wartość rośnie o 1, a Licznik maleje o 1

257. [AI · desc] - 최댓값 : 2\n- 자신의 기본 스킬의 기본 위력 +1\n- 전투 시작시 가장 왼쪽 슬롯에 더하기 코인 스킬을 장착한 인격의 정신력 4 회복, 빼기 코인 스킬을 장착한 인격의 정신력 4 감소 (수감자 별 턴당 1회)\n· 해당 효과로 대상의 정신력이 -40 미만으로 내려가지 않음\n- 전투 시작시 더하기 코인 스킬을 장착한 인격의 정신력이 40 이상이거나 빼기 코인 스킬을 장착한 인격의 정신력이 -40 이하이면, 해당 인격에게 나태 피해량 증가 1 부여 (수감자 별 턴당 1회)\n· 해당 인격이 르누아르 소속이면, 추가로 기본 위력 증가 1 부여\n- 턴 종료시 1 감소
   źródło: Bufs.json :: dataList[id=TimeToListenHonglu].desc
   EN: - Max Stack: 2\n- Base Skill Base Power +1\n- Combat Start (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills in their leftmost Slots heal 4 SP\n  · Identities that equipped Minus Coin Skills in their leftmost Slots lose 4 SP (this effect cannot reduce the unit's SP below -40)\n- Combat Start: Apply 1 Sloth DMG Up on the following Identities (once per turn per Sinner):\n  · Identities that equipped Plus Coin Skills and have 40 or higher SP; Le Noir Identities additionally gain 1 Base Power Up\n  · Identities that equipped Minus Coin Skills and have -40 or lower SP; Le Noir Identities additionally gain 1 Base Power Up\n- Turn End: Lose 1 Stack
   PL: - Maks.: 2\n- Moc Bazowa własnych bazowych Umiejętności +1\n- Na początku walki regeneruje 4 Poczytalności osobowości z Umiejętnościami Monet Plus w skrajnie lewych slotach i odbiera 4 Poczytalności osobowości z Umiejętnościami Monet Minus (raz na turę na więźnia)\n· Ten efekt nie obniża Poczytalności celu poniżej -40\n- Na początku walki nadaje 1 Wzrostu Obrażeń Lenistwa następującym osobowościom (raz na turę na więźnia):\n· Tożsamości z Umiejętnościami Monet Plus, których Poczytalność wynosi 40 lub więcej; osobowości Le Noir zyskują dodatkowo 1 Wzrost Mocy Bazowej\n· Tożsamości z Umiejętnościami Monet Minus, których Poczytalność wynosi -40 lub mniej; osobowości Le Noir zyskują dodatkowo 1 Wzrost Mocy Bazowej\n- Na koniec tury maleje o 1

258. [AI · desc] - 진동 폭발 시 (진동 위력과 출혈 위력의 합/2)만큼 색욕 속성 피해를 입고 출혈 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationBleeding].desc
   EN: - On Tremor Burst, take Lust Damage equal to (sum of Tremor Potency and Bleed Potency / 2), and lose 1 Bleed Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Wstrząsu otrzymuje obrażenia Żądzą równe (suma Mocy Wstrząsu i Mocy Krwawienia / 2) i traci 1 Licznik Krwawienia\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Wstrząsu podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n(Reaguje tak samo jak zwykły Wstrząs na efekty zmieniające Moc/Licznik Wstrząsu)

259. [AI · desc] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationChainPersonality].desc
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Moc Starcia maleje o 1 za każde 10 Mocy Wstrząsu (maks. 3)\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Wstrząsu podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n- (Reaguje tak samo jak zwykły Wstrząs na efekty zmieniające Moc/Licznik Wstrząsu)

260. [AI · desc] 대상의 진동 위력 4 당 방어 레벨 1 감소\n{1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationCollapse].desc
   EN: Lose 1 Defense Level for every 4 Tremor Potency on self\nFor {1} turns: when Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: Poziom Obrony maleje o 1 za każde 4 Mocy Wstrząsu celu\nPrzez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Wstrząsu)

261. [AI · summary] 대상의 진동 위력 4 당 방어 레벨 1 감소\n{0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=VibrationCollapse].summary
   EN: Lose 1 Defense Level for every 4 Tremor Potency on self\nRaise Stagger Threshold by {0}
   PL: Poziom Obrony maleje o 1 za każde 4 Mocy Wstrząsu celu\nPróg Przełamania rośnie o {0}

262. [AI · desc] - 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 위력)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 횟수)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationContinue].desc
   EN: - When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Potency on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Count on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy trafieniu Umiejętnościami lub monetami wyzwalającymi Wybuch Wstrząsu: szansa równa (Moc Wstrząsu)% na dodatkowy Wybuch Wstrząsu. (maks. 50%)\n- Przy trafieniu Umiejętnościami lub monetami wyzwalającymi Wybuch Wstrząsu: szansa równa (Licznik Wstrząsu)% na dodatkowy Wybuch Wstrząsu. (maks. 50%)\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Wstrząsu podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n(Reaguje tak samo jak zwykły Wstrząs na efekty zmieniające Moc/Licznik Wstrząsu)

263. [AI · desc] - 흐트러짐 상태가 되었을 때, 자신의 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n- 해당 효과로 최대 흐트러짐 단계를 초과할 수 없음\n{1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationCrack].desc
   EN: - When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\n- Cannot exceed maximum Stagger Level with this effect\nWhen hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turns\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: - W stanie Przełamania, przy sumie Mocy i Licznika Wstrząsu wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\n- Ten efekt nie może przekroczyć maksymalnego Poziomu Przełamania\nPrzez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Wstrząsu)

264. [AI · summary] 흐트러짐 상태가 되었을 때, 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n{0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=VibrationCrack].summary
   EN: When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\nRaise Stagger Threshold by {0}
   PL: W stanie Przełamania, przy sumie Mocy i Licznika Wstrząsu wynoszącej 20 lub więcej, Poziom Przełamania rośnie o 1\nPróg Przełamania rośnie o {0}

265. [AI · desc] - {1} 턴 동안 진동 폭발 시 {0}만큼 나태 피해를 입음.\n- {1} 턴 동안 진동 폭발 스킬로 피격 시, {0}만큼 흐트러짐 손상.\n- 턴 종료 시 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationEcho].desc
   EN: - For {1} Turns: On Tremor Burst, take {0} Sloth damage.\n- For {1} Turns: When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}.\n- Turn End: reduce the Count by 1.\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przez {1} tur przy Wyładowaniu Wstrząsu otrzymuje {0} obrażeń Lenistwa.\n- Przez {1} tur przy trafieniu Umiejętnościami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}.\n- Na koniec tury Licznik maleje o 1.\n(Podlega w ten sam sposób efektom zwiększającym lub zmniejszającym Moc i Licznik Wstrząsu)

266. [AI · desc] 대상의 진동 위력만큼 흐트러짐 손상을 입힘
   źródło: Bufs.json :: dataList[id=VibrationExplosion].desc
   EN: Raise target's Stagger Threshold by Tremor Potency on target
   PL: Podnosi Próg Przełamania celu o Moc Wstrząsu celu

267. [AI · desc] - 속도 최댓값 +2\n- 자신이 스킬, 코인 효과로 진동 위력이나 진동 횟수를 부여할 때, 자신의 진동 횟수를 1 소모하여 부여량 +1\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs.json :: dataList[id=VibrationSpring].desc
   EN: - Max Speed + 2\n- Consume Tremor Count on self to inflict 1 more of Tremor Potency or Count when inflicting them with this unit's Skill or Coin effects\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Maksymalna Szybkość +2\n- Nadając Moc lub Licznik Wstrząsu efektami własnych Umiejętności lub monet, zużywa 1 Licznika Wstrząsu, by nadać o 1 więcej\n- Przy trafieniu Umiejętnością wyzwalającą Wybuch Wstrząsu podnosi Próg Przełamania o moc efektu\n- Na koniec tury Licznik maleje o 1\n- (Reaguje tak samo jak zwykły Wstrząs na efekty zmieniające Moc/Licznik Wstrząsu)

268. [AI · desc] {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=Vibration].desc
   EN: When hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turn(s).
   PL: Przez {1} tur przy trafieniu atakami wywołującymi Wyładowanie Wstrząsu Próg Przełamania rośnie o {0}

269. [AI · summary] {0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=Vibration].summary
   EN: Raise Stagger Threshold by {0}
   PL: Próg Przełamania rośnie o {0}

270. [AI · desc] - 최댓값 : 1\n- 행동 불가 상태가 됨 \n- 받는 피해량 10 + (자신의 충전 위력x5)% 만큼 감소 (최대 25%)\n- 턴 시작 시 자신의 충전 위력만큼 충전 역장을 얻음 (최대 5)\n- 턴 종료 시 다음 턴에 충전 횟수 10, 공격 위력 증가 2 얻고 이 버프 소멸\n- 자신의 충전 위력만큼 자신의 가장 왼쪽 슬롯이 도발치를 얻음 (최대 5)\n- 피격 시 다음 턴에 충전 횟수 1, 부하 1 얻음 (턴 당 최대 5)\n- 자신이 흐트러졌거나, 턴 시작 시 패닉 또는 E.G.O 침식 상태면, 이 버프 소멸
   źródło: Bufs.json :: dataList[id=WOverCharge].desc
   EN: - Max Value : 1\n- Become Immobilized\n- Take 10 + (Charge Potency on self x 5)% less damage (max 25%)\n- Turn Start: Gain Charge Barrier based on Charge Potency on self (max 5)\n- Turn End: Gain +10 Charge Count and 2 Attack Power Up next turn, and lose this effect\n- Gain Aggro to this unit's leftmost Slot based on Charge Potency on self (max 5)\n- When hit, gain +1 Charge Count and 1 Load next turn (max 5 per turn)\n- If this unit is in Panic or in E.G.O Corrosion at Turn Start, or if this unit is Staggered, lose this effect
   PL: - Maks.: 1\n- Nie może podejmować działań\n- Otrzymywane obrażenia maleją o 10 + (Moc Ładowania x 5)% (maks. 25%)\n- Na początku tury zyskuje Bariery Ładunku równe Mocy Ładowania (maks. 5)\n- Na koniec tury zyskuje w następnej turze 10 Liczników Ładowania i 2 Wzrosty Mocy Ataku, po czym efekt znika\n- Skrajnie lewy slot zyskuje Wartości Prowokacji równe Mocy Ładowania (maks. 5)\n- Przy trafieniu zyskuje w następnej turze 1 Licznik Ładowania i 1 Obciążenia (do 5 razy na turę)\n- W stanie Paniki lub Korozji E.G.O na początku tury albo po przełamaniu efekt znika

271. [AI · name] 물주머니
   źródło: Bufs.json :: dataList[id=WaterPocket].name
   EN: Fluid Sac
   PL: Wodny Pęcherz

272. [AI · desc] - 최대값 : 3\n피격 시, 수치만큼 침잠 위력 얻음\n\n턴 종료시 자신의 정신력이 -30 이하면 아래 효과 적용 (정신력이 없는 적은 침잠 위력 60 이상 보유시 발동)\n- 자신의 (침잠 위력 x 수치)만큼 우울 피해를 받음\n- 자신을 제외한 정신력이 가장 낮은 대상 둘 (환상체의 경우, 부위)에게 역류 1 부여하고, 각 대상의 (침잠 위력 x 수치) 만큼 우울 피해\n- 역류를 보유한 상태로 사망 시, 역류 수치가 가장 높은 아군에게 자신의 역류 수치만큼 역류 부여
   źródło: Bufs.json :: dataList[id=WaveSinking].desc
   EN: - Max Stack: 3\nWhen hit, gain Sinking Potency equal to Stack\n\nTurn End: if this unit has -30 or less SP, activate the following effects (for Non-SP Units, activates at 60+ Sinking Potency)\n- Take (Sinking Potency on self x Stack) Gloom damage\n- Inflict 1 Reflux against 2 other targets with the least SP (for Abnormalities, Parts); then, deal (Sinking Potency x Stack) Gloom damage to both targets, respectively\nIf the unit with Reflux dies, transfer its Reflux Stack to its ally with the highest Reflux stack
   PL: - Maks.: 3\nPrzy trafieniu zyskuje Moc Zatonięcia równą wartości\n\nNa koniec tury, przy Poczytalności -30 lub niższej, aktywuje poniższe efekty (jednostki bez Poczytalności: przy 60 lub więcej Mocy Zatonięcia)\n- Otrzymuje (Moc Zatonięcia x wartość) obrażeń Przygnębieniem\n- Nadaje 1 Refluksu 2 jednostkom (w walkach skupionych: częściom) z najniższą Poczytalnością poza sobą, zadając każdemu (Moc Zatonięcia x wartość) obrażeń Przygnębieniem\n- Jednostka, która umrze z Refluksem, przenosi swoje stosy na sojusznika z najwyższą ich liczbą

273. [AI · desc] - 최댓값: 8\n- 이 효과가 일정 수치 이상이면, 쐐기 사무소 해결사 돈키호테의 특정 스킬이 강화됨\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 쐐기 사무소 소속 캐릭터가 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=WedgeMarkGreen].desc
   EN: - Max Stack: 8\n- At sufficient Stacks, empower a certain Skill of Wedge Office Fixer Don Quixote\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no enemy "Wedge Office" characters on the field, this effect expires
   PL: - Maks.: 8\n- Przy wystarczającej wartości wzmacnia określoną Umiejętność Rozwiązującego Biura Klinów Don Quixote\n- Na koniec tury zyskuje 1 Licznik Wstrząsu\n- Na początku tury znika, jeśli na polu nie ma wrogich jednostek Biura Klinów

274. [AI · name] 쐐기 - 돈키호테
   źródło: Bufs.json :: dataList[id=WedgeMarkYellow].name
   EN: Wedge - Don Quixote
   PL: Klin - Don Quixote

275. [AI · desc] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n위 효과가 발동한 경우, 턴 종료 시 사망함.\n사망 시, 퇴각 시 또는 턴 종료시 버프 소멸
   źródło: Bufs.json :: dataList[id=YesdragonNodie].desc
   EN: When this unit takes damage that brings their HP down to 0: this unit's HP does not drop below 1; recover from Stagger due to damage.\nIf the above effect activated, dies at Turn End.\nExpires upon death, Retreat, or Turn End
   PL: Gdy jednostka otrzyma obrażenia redukujące HP do 0: jej HP nie spada poniżej 1, a przełamanie od obrażeń zostaje wyleczone.\nJeśli powyższy efekt się aktywował, jednostka umiera na koniec tury.\nZnika po śmierci, Odwrócie lub na koniec tury

276. [AI · desc] - 이 코인의 피해는 타격 속성 피해로 적용됨\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시 3만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=YisangWeapon05Sledgehammer].desc
   EN: - This Coin deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Ta moneta zadaje obrażenia Uderzeniem\n- Ta moneta zadaje +5% obrażeń\n- Przy trafieniu bez Roztrzaskania podnosi Próg Przełamania celu o 3

277. [AI · desc] 우울 속성을 제외한 속성의 내성 -0.1
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFbBe].desc
   EN: Resistance against all Affinities -0.1 (Except Gloom)
   PL: Odporność na wszystkie atrybuty -0.1 (poza Przygnębieniem)

278. [AI · name] 속성 내성 강화 (우울 제외)
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFbBe].name
   EN: Affinity Res Up (Exc. Gloom)
   PL: Odporność Atrybutów (poza Przygnębieniem)

279. [AI · desc] 모든 적의 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제
   źródło: Bufs_Mirror6.json :: dataList[id=MD6Limit123].desc
   EN: Remove the first Stagger Threshold for all enemies
   PL: Usuwa pierwszy Próg Przełamania u wszystkich przeciwników

280. [AI · desc] 자신의 체력이 0이 되는 피해를 받으면, 아래 효과 발동\n- 흐트러짐 상태면, 흐트러짐 상태 해제\n- 체력 전부 회복\n- 이 효과는 인격/EGO 패시브로 체력이 1 미만으로 감소하지 않는 효과보다 우선적으로 발동함\n-  효과 발동시 소멸
   źródło: Bufs_Mirror7.json :: dataList[id=KAmpouleMirror].desc
   EN: Activate the following effects upon taking damage that would reduce this unit's HP to 0:\n- If Staggered, recover from Stagger\n- Fully heal HP\n- This effect activates before the "X does not reduce HP below 1" effects from Identities & E.G.O Passives\n- Expires after activation
   PL: Po otrzymaniu obrażeń, które obniżyłyby HP do 0, uruchamia następujące efekty:\n- Jeśli znajduje się w stanie Przełamania, znosi Przełamanie\n- W pełni odzyskuje HP\n- Ten efekt uruchamia się przed efektami pasywów Tożsamości/E.G.O, które zapobiegają spadnięciu HP poniżej 1\n- Znika po uruchomieniu efektu

281. [AI · desc] - 모든 스킬의 최종 위력 +2\n- 피해로 인해 흐트러짐 상태가 되면, 즉시 흐트러짐 상태를 해제하고 최대 체력의 100% 만큼 보호막을 얻음 (턴당 1회, 강제 흐트러짐 제외)
   źródło: Bufs_Mirror7.json :: dataList[id=RedButterfly].desc
   EN: - Final Power +2 for all Skills\n- When Staggered due to damage, immediately recover from Stagger and gain Shield equal to 100% HP (once per turn, excluding forced Staggers)
   PL: - Moc Końcowa wszystkich Umiejętności +2\n- Gdy wskutek obrażeń popada w stan Przełamania, natychmiast znosi Przełamanie i zyskuje Tarczę równą 100% Maks. HP (raz na turę, z wyłączeniem wymuszonego Przełamania)

282. [AI · desc] 거울굴절철도 누적 턴 수가 표시되어있다.\n턴 종료 시, 1씩 증가함.\n몸통 부위 파괴 시, 전부 소모됨.
   źródło: Bufs_Refraction2.json :: dataList[id=AccumulatedPast].desc
   EN: This displays the Total Turns taken in the Refraction Railway\nThe number goes up by 1 at the end of the turn\nSpent completely when Body is broken
   PL: Wyświetla łączną liczbę tur na Lustrzanej Kolei Refrakcyjnej.\nNa koniec tury rośnie o 1.\nPrzy zniszczeniu części Tułowia zużywana jest całkowicie.

283. [AI · desc] 공격 종료 시 대상이 흐트러짐 상태가 되었거나 사망하였으면, 오만 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 1종 +1 (턴 당 최대 3회 발동)
   źródło: Bufs_Refraction4.json :: dataList[id=BigWelcome].desc
   EN: Attack End: If the target is Staggered or defeated, gain +1 Pride E.G.O resource and +1 E.G.O resource for 1 other random Affinity (3 times per turn)
   PL: Po zakończeniu ataku, jeśli cel popadł w stan Przełamania lub zginął, zyskuje +1 zasobu E.G.O atrybutu Pychy i +1 zasobu losowego pozostałego atrybutu (maks. 3 razy na turę)

284. [AI · desc] 턴 종료시\n- 최대 3\n- 3이 되면, 다음 턴동안 흐트러짐 상태가 됨.\n- 3이 되면, 자신의 모든 충전 횟수를 소모함.
   źródło: Bufs_Refraction4.json :: dataList[id=ConnectedPlug].desc
   EN: Turn End:\n- Max 3\n- At 3, become Staggered next turn.\n- At 3, consume all Charge Count on self.
   PL: Na koniec tury:\n- maks. 3\n- przy 3, w następnej turze staje się Przełamany\n- przy 3, zużywa wszystkie własne Liczniki Ładowania

285. [AI · desc] - 최대 5\n- 수치가 1일 때, 강한 스킬을 사용함.\n- 턴 종료 시 1 감소함. 흐트러짐 상태가 되면, 1 증가
   źródło: Bufs_Refraction4.json :: dataList[id=ThundercloudFormation].desc
   EN: - Max 5\n- At 1 value, use a powerful Skill.\n- Reduced by 1 at Turn End. Gain 1 value when Staggered
   PL: - Maks. 5\n- Przy wartości 1 używa potężnej Umiejętności\n- Na koniec tury maleje o 1. Po popadnięciu w stan Przełamania rośnie o 1

286. [AI · desc] - 해제 불가능\n- 턴 종료 시 0이 되면, 다음 턴에 흐트러짐 상태가 됨\n- 대상 지정 사격 스킬 사용시 타겟에게 징표가 없으면 1 감소\n- 대상 조정 사격 스킬이 합에서 패배하면 1 감소\n- 대상 조정 사격 스킬 사용 전 타겟으로 삼은 아군이 사망한 경우 1 감소
   źródło: Bufs_Refraction5.json :: dataList[id=FellBulletGroggy].desc
   EN: - Cannot be removed\n- If at 0 at Turn End, become Staggered next turn\n- When using 'Designated Target Fire' Skill, if the target isn't Stigmatized, lose 1 Stack\n- If the 'Designated Target Fire' Skill loses the Clash, lose 1 Stack\n- If the ally this unit targeted before using the 'Designated Target Fire' Skill is killed, lose 1 Stack
   PL: - Nie można go usunąć\n- Jeśli na koniec tury osiąga 0, w następnej turze popada w stan Przełamania\n- Przy użyciu Umiejętności 'Wystrzał Wskazanego Celu', jeśli cel nie posiada Napiętnowania, maleje o 1\n- Jeśli Umiejętność 'Wystrzał Wskazanego Celu' przegra Starcie, maleje o 1\n- Jeśli sojusznik wskazany jako cel przed użyciem Umiejętności 'Wystrzał Wskazanego Celu' zginie, maleje o 1

287. [AI · desc] - 위력 최댓값: 50\n- 턴 종료 시 수치당 최대 체력의 1%만큼 체력 피해를 받음 (최소 1, 해당 피해로 인해 흐트러지지 않음)\n- 수비 스킬 사용 시 횟수 1 감소 (턴당 1회)\n- 턴 종료 시 위력이 2배로 증가하고, 횟수 1 감소\n- 해당 효과는 횟수가 0이 되어야만 해제됨
   źródło: Bufs_Refraction6.json :: dataList[id=CondensedBloodRefraction].desc
   EN: - Max Potency: 50\n- Turn End: Take 1% HP damage per Potency (min 1; cannot be Staggered by this effect)\n- Lose 1 Count when using a Defense Skill (once per turn)\n- Turn End: Double Potency and lose 1 Count\n- This effect can be removed only by reducing Count to 0
   PL: - Maks. Mocy: 50\n- Na koniec tury otrzymuje obrażenia HP równe 1% Maks. HP za każdą wartość (min. 1; nie popada w Przełamanie z tych obrażeń)\n- Przy użyciu Umiejętności obrony Licznik maleje o 1 (raz na turę)\n- Na koniec tury Moc rośnie dwukrotnie, a Licznik maleje o 1\n- Ten efekt znika dopiero przy Liczniku 0

288. [AI · desc] - 자신의 최대 체력 +50% (최대 200, 질투 죄종 제외)\n- 자신의 첫번째 흐트러짐 구간 삭제
   źródło: Bufs_Refraction6.json :: dataList[id=NoeulNageuneBuffA3].desc
   EN: - Gain +50% max HP (max 200; excluding Peccatula Invidiae)\n- Remove this unit's first Stagger Threshold
   PL: - Maks. HP +50% (maks. 200, z wyłączeniem Peccatulum Zazdrości)\n- Usuwa pierwszy Próg Przełamania

289. [AI · desc] - 자신의 최대 체력 +50% (최대 200, 질투 죄종 제외)\n- 자신의 첫번째 흐트러짐 구간 삭제\n- 턴 종료 시 정신력이 가장 낮은 아군 4명의 정신력 4 회복 (패닉, 침식 상태인 아군 제외)
   źródło: Bufs_Refraction6.json :: dataList[id=NoeulNageuneBuffA5].desc
   EN: - Gain +50% max HP (max 200; excluding Peccatula Invidiae)\n- Remove this unit's first Stagger Threshold\n- Turn End: 4 allies that have the lowest SP heal 4 SP (excluding Panicked or Corroded allies)
   PL: - Maks. HP +50% (maks. 200, z wyłączeniem Peccatulum Zazdrości)\n- Usuwa pierwszy Próg Przełamania\n- Na koniec tury 4 sojuszników z najniższą Poczytalnością odzyskuje 4 Poczytalności (z wyłączeniem sojuszników w stanie Paniki lub Korozji)

290. [AI · desc] - [4번째 성냥불] 이상 : 환상 해석 5단계\n- [4번째 성냥불] 료슈 : 환상 해석 5단계\n- [4번째 성냥불] 로쟈 : 환상 해석 5단계
   źródło: Bufs_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].desc
   EN: - [4th Match Flame] Yi Sang: Threadspin Tier 5\n- [4th Match Flame] Ryōshū: Threadspin Tier 5\n- [4th Match Flame] Rodion: Threadspin Tier 5
   PL: - [4. Płomyk Zapałki] Yi Sang: Interpretacja Anomalii na 5. stopniu\n- [4. Płomyk Zapałki] Ryōshū: Interpretacja Anomalii na 5. stopniu\n- [4. Płomyk Zapałki] Rodion: Interpretacja Anomalii na 5. stopniu
