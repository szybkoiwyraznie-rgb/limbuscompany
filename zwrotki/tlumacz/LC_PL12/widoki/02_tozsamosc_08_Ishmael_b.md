# Grzesznik #08: Ishmael — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Ishmael** (이스마엘) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] The House of Spiders: The Middle Apprentice — Ishmael — 거미집 중지 제자
- ID Tożsamości: `10814` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 92 · szybkość: 2–6 / 3–6 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Bleed, Burn

1. [Karta Tożsamości — tytuł] 거미집\n중지 제자
   źródło: Personalities.json :: dataList[id=10814].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Middle Apprentice
   PL: Dom Pająków:\nUczeń Środkowego Palca
2. [Karta Tożsamości — nazwa] 이스마엘
   źródło: Personalities.json :: dataList[id=10814].name
   limit: do 40 znaków
   EN: Ishmael
   PL: Ishmael
3. [Karta Tożsamości — nazwa z tytułem] 이스마엘
   źródło: Personalities.json :: dataList[id=10814].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 이스마엘의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10814].desc
   limit: do 120 znaków
   EN: Ishmael's 14th Identity
   PL: Czternasta Tożsamość Ishmael
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 욜라 패기
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=1].name ; dataList[id=1081401].levelList[level=2].name ; dataList[id=1081401].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Totally Badass Ass-kicking
   PL: Kozackie skopanie tyłka
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 5 SP
   PL: [WhenUse] Odzyskuje 5 pkt Poczytalności
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
8. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">If target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>\n[WhenUse] Heal 5 SP
   PL: <style="highlight">Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Odzyskuje 5 pkt Poczytalności
9. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">2</style>
10. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 추가 타격 피해 5</style>
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Deal 5 Blunt bonus damage</style>
   PL: <style="highlight">[OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5</style>
11. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 정신력 5 회복<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n[WhenUse] Heal 5 SP<style="highlight"></style>
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Odzyskuje 5 pkt Poczytalności<style="highlight"></style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2<style="highlight"></style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 5<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 Blunt bonus damage<style="highlight"></style>
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5<style="highlight"></style>
14. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [ReinforcedTattooIshmael]이 있으면, [Laceration] 횟수 1 증가</style>
   źródło: Skills_personality-08.json :: dataList[id=1081401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooIshmael], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooIshmael] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] If this unit has [ReinforcedTattooIshmael], inflict +1 [Laceration] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooIshmael], nakłada: [Laceration] (licznik +1)</style>
15. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 십자난무
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=1].name ; dataList[id=1081402].levelList[level=2].name ; dataList[id=1081402].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Crossing Dervish
   PL: Krzyżowy szał
16. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartBattle] (가장 높은 공명 수/2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse], [Aggro]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: [StartBattle] This Skill gains Offense Level by (highest Reson./2) (max 3; rounded down)\n[WhenUse] Gain +5 [Aggro] to this Slot next turn
   PL: [StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] W następnej turze [Aggro] tego slotu +5
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
19. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1</style>\n[StartBattle] (가장 높은 공명 수/2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음\n<style="highlight">[WhenUse] 자신에게 [HeatingWireIshmael]이 있으면, 1, 2 코인 적중시 스킬에서 기본으로 부여하는 [Laceration] 만큼 [Combustion] 부여</style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=2].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [Aggro], [HeatingWireIshmael]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [HeatingWireIshmael] = 열선 / Thermal Blades
   EN: <style="highlight">If target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>\n[StartBattle] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)\n[WhenUse] Gain +5 [Aggro] to this Slot next turn\n<style="highlight">[WhenUse] If this unit has [HeatingWireIshmael], On Hit with 1st and 2nd Coins, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts</style>
   PL: <style="highlight">Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] W następnej turze [Aggro] tego slotu +5\n<style="highlight">[WhenUse] Jeśli ma efekt [HeatingWireIshmael], przy trafieniu monetami 1 i 2 nakłada: [Combustion] o wartości równej bazowemu [Laceration] nakładanemu przez umiejętność</style>
20. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)<style="highlight"></style>
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 추가 타격 피해 5</style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=2].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] (가장 높은 공명 수/2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n<style="highlight">- 해당 공명에 완전 공명이 포함되어 있으면, 위 효과로 증가한 값이 2배로 적용</style>\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음\n[WhenUse] 자신에게 [HeatingWireIshmael]이 있으면, 1, 2 코인 적중시 스킬에서 기본으로 부여하는 [Laceration] 만큼 [Combustion] 부여
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [Aggro], [HeatingWireIshmael]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [HeatingWireIshmael] = 열선 / Thermal Blades
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n[StartBattle] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)\n<style="highlight">- If there was an A-Reson. in the Reson. chain, double the amount of Offense Level gained from the above effect</style>\n[WhenUse] Gain +5 [Aggro] to this Slot next turn\n[WhenUse] If this unit has [HeatingWireIshmael], On Hit with 1st and 2nd Coins, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n<style="highlight">- Jeśli ten rezonans obejmuje pełny rezonans, powyższy wzrost liczy się podwójnie</style>\n[WhenUse] W następnej turze [Aggro] tego slotu +5\n[WhenUse] Jeśli ma efekt [HeatingWireIshmael], przy trafieniu monetami 1 i 2 nakłada: [Combustion] o wartości równej bazowemu [Laceration] nakładanemu przez umiejętność
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 5<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [ReinforcedTattooIshmael]이 있으면, 다음 턴에 [Paralysis] 1, [Binding] 1 부여 (턴당 2회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooIshmael], [Paralysis], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooIshmael] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [Paralysis] = 마비 / Paralyze; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttack] If this unit has [ReinforcedTattooIshmael], inflict 1 [Paralysis] and 1 [Binding] next turn (2 times per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooIshmael], nakłada na następną turę: [Paralysis] 1, [Binding] 1 (2 razy na turę)</style>
27. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 바이올렛 브레이크 슬램
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].name ; dataList[id=1081403].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Violet~ Breaking Slam
   PL: Violet Break Slam
28. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] (가장 높은 공명 수/2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 자신에게 [HeatingWireIshmael]이 있으면, 1, 2, 4 코인 적중시 스킬에서 기본으로 부여하는 [Laceration] 만큼 [Combustion] 부여\n[WhenUse] 자신의 [ResentmentIshmael]이 5 이상이면, 최종 위력 +1\n[EndSkill] 자신의 [ResentmentIshmael] 전부 소모
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [HeatingWireIshmael], [ResentmentIshmael], [EndSkill]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [HeatingWireIshmael] = 열선 / Thermal Blades; [ResentmentIshmael] = 중지 - 원한 / The Middle - Grudge; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n[StartBattle] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)\n[WhenUse] If this unit has [HeatingWireIshmael], On Hit with 1st, 2nd, and 4th Coins, inflict [Combustion] by the base amount of [Laceration] this Skill inflicts\n[WhenUse] At 5+ [ResentmentIshmael], Final Power +1\n[EndSkill] Consume all [ResentmentIshmael] on self
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] Jeśli ma efekt [HeatingWireIshmael], przy trafieniu monetami 1, 2 i 4 nakłada: [Combustion] o wartości równej bazowemu [Laceration] nakładanemu przez umiejętność\n[WhenUse] Jeśli [ResentmentIshmael] na sobie wynosi co najmniej 5: moc końcowa +1\n[EndSkill] Zużywa cały efekt [ResentmentIshmael] na sobie
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (질투 공명 수 x 5)% 만큼 추가 참격 피해 (최대 30%)
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (Envy Reson. x 5)% of this Coin's final damage as Slash bonus damage (max 30%)
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Cięcia równe (rezonans Zazdrości x 5)% końcowych obrażeń tej monety (maks. 30%)
32. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=3].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] (가장 높은 공명 수/2)만큼 이 스킬의 공격 레벨이 증가 (최대3, 소수점 버림)\n<style="highlight">- 해당 공명에 완전 공명이 포함되어 있으면, 위 효과로 증가한 값이 2배로 적용</style>\n[WhenUse] 자신에게 [HeatingWireIshmael]이 있으면, 1, 2, 4 코인 적중시 스킬에서 기본으로 부여하는 [Laceration] 만큼 [Combustion] 부여\n[WhenUse] 자신의 [ResentmentIshmael] 5<style="highlight">당 최종 위력 +1 (최대 3)</style>\n[EndSkill] 자신의 [ResentmentIshmael] 전부 소모\n<style="highlight">[EndSkill] 이 스킬을 반격 스킬로 발동했으면, 다음 턴에 [HitDamageUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=4].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [HeatingWireIshmael], [ResentmentIshmael], [EndSkill], [HitDamageUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [HeatingWireIshmael] = 열선 / Thermal Blades; [ResentmentIshmael] = 중지 - 원한 / The Middle - Grudge; [EndSkill] = [공격 종료시] / [Attack End]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n[StartBattle] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)\n<style="highlight">- If there was an A-Reson. in the Reson. chain, double the amount of Offense Level gained from the above effect</style>\n[WhenUse] If this unit has [HeatingWireIshmael], On Hit with 1st, 2nd, and 4th Coins, inflict [Combustion] by the base amount of [Laceration] this Skill inflicts\n[WhenUse] <style="highlight">Final Power +1 for every 5 [ResentmentIshmael] on self (max 3)</style>\n[EndSkill] Consume all [ResentmentIshmael] on self\n<style="highlight">[EndSkill] If this Skill was activated as a Counter Skill, gain 1 [HitDamageUp] next turn (once per turn)</style>
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n<style="highlight">- Jeśli ten rezonans obejmuje pełny rezonans, powyższy wzrost liczy się podwójnie</style>\n[WhenUse] Jeśli ma efekt [HeatingWireIshmael], przy trafieniu monetami 1, 2 i 4 nakłada: [Combustion] o wartości równej bazowemu [Laceration] nakładanemu przez umiejętność\n[WhenUse] Za każde 5 punktów efektu [ResentmentIshmael] na sobie<style="highlight"> moc końcowa +1 (maks. 3)</style>\n[EndSkill] Zużywa cały efekt [ResentmentIshmael] na sobie\n<style="highlight">[EndSkill] Jeśli tę umiejętność uruchomiono jako umiejętność kontry, zyskuje na następną turę: [HitDamageUp] 1 (1 raz na turę)</style>
34. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +<style="highlight">2</style>)
36. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (질투 공명 수 x 5)% 만큼 추가 참격 피해 (최대 30%)<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (Envy Reson. x 5)% of this Coin's final damage as Slash bonus damage (max 30%)<style="highlight"></style>
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Cięcia równe (rezonans Zazdrości x 5)% końcowych obrażeń tej monety (maks. 30%)<style="highlight"></style>
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1<style="highlight"></style>
38. [Obrona (ulepszenia 1,4) — nazwa] 가만 안둬요
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=1].name ; dataList[id=1081404].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+5)
   limit: do 50 znaków
   EN: I'll Get You Back for This, Man
   PL: Jeszcze mi za to zapłacisz, stary
39. [Obrona (ulepszenie 1) — opis] [StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: [StartBattle] Zyskuje Tarczę równą 25% utraconego HP (1 raz na turę)
40. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 6 회복
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 6
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 6
41. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Obrona (ulepszenie 4) — opis] <style="highlight">[StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 ‘바이올렛 브레이크 슬램’ 사용함\n(조작 패널의 왼쪽 슬롯부터 발동. 턴당 최대 2회 발동)</style>\n[StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: <style="highlight">[StartBattle] At 6+ sum of Envy A-Reson., use 'Violet~ Breaking Slam' as Counter\n(Activates from the leftmost Skill Slot. Activates 2 times per turn)</style>\n[StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Jeśli suma pełnych rezonansów Zazdrości wynosi co najmniej 6, przy kontrze używa ‘Violet Break Slam’\n(uruchamia się od lewego slotu panelu sterowania. Maks. 2 razy na turę)</style>\n[StartBattle] Zyskuje Tarczę równą 25% utraconego HP (1 raz na turę)
43. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 6 회복<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 6<style="highlight"></style>
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 6<style="highlight"></style>
44. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Pasywka bojowa (od ulepszenia 2) — nazwa] 열선 무기
   źródło: Passives.json :: dataList[id=1081402].name
   limit: do 40 znaków
   EN: Thermal Weapon
   PL: Broń termiczna
46. [Pasywka bojowa (od ulepszenia 2) — opis] 이 인격은 [Combustion], [Laceration]을 부여하는 인격으로 취급됨.\n[HeatingWireIshmael] 효과를 보유하고 있을 시, [Laceration]을 부여하는 스킬이 이 효과로 인해서 [Combustion]과 [Laceration]을 부여하는 스킬로 취급됨.
   źródło: Passives.json :: dataList[id=1081402].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [HeatingWireIshmael]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [HeatingWireIshmael] = 열선 / Thermal Blades
   EN: This unit is considered as an "Identity that inflicts [Combustion] and [Laceration]"\nIf this unit has [HeatingWireIshmael], Skills that inflict [Laceration] are considered as Skills that inflict both [Combustion] and [Laceration]
   PL: Ta Tożsamość jest traktowana jako nakładająca [Combustion], [Laceration].\nDopóki ma efekt [HeatingWireIshmael], umiejętności nakładające [Laceration] są dzięki temu efektowi traktowane jako nakładające [Combustion] i [Laceration].
47. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — nazwa] 중지는 잊지 않는다구요
   źródło: Passives.json :: dataList[id=1081401].name
   limit: do 50 znaków
   EN: The Middle Never Forgets, Y'know?
   PL: Środkowy Palec nie zapomina, wiesz?
48. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — opis] 턴 종료시 해당 턴에 아군에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBook]을 부여\n\n자신이 적에게 피격당할 때마다, [ResentmentIshmael] 2 얻음 (턴당 2회)\n자신을 제외한 중지 소속 아군이 적에게 피격당할 때마다, [ResentmentIshmael] 1 얻음 (인격 별로 턴당 1회)\n\n자신이 [ResentmentIshmael]을 5 소모할 때마다 [ReinforcedTattooIshmael] 1 얻음 (턴당 2회)\n\n전투 시작시 자신에게 [HeatingWireIshmael]이 없으면, 질투 공명 수의 합이 3 이상일 때, 다음 턴에 [HeatingWireIshmael] 2 얻음\n전투 시작시 자신에게 [HeatingWireIshmael]이 있으면, 턴 종료시 (질투 공명 수 / 3)만큼 [HeatingWireIshmael] 얻음 (최대 2)
   źródło: Passives.json :: dataList[id=1081401].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n, [RetaliationBook], [ResentmentIshmael], [ReinforcedTattooIshmael], [HeatingWireIshmael]
   znaczenie tagów: [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [ResentmentIshmael] = 중지 - 원한 / The Middle - Grudge; [ReinforcedTattooIshmael] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [HeatingWireIshmael] = 열선 / Thermal Blades
   EN: Turn End: Inflict [RetaliationBook] to the enemy that dealt the most Skill damage to an ally this turn\n\nEvery time this unit is hit by an enemy, gain 2 [ResentmentIshmael] (2 times per turn)\nWhen another The Middle-faction ally is hit by an enemy, gain 1 [ResentmentIshmael] (once per turn per Identity)\n\nGain 1 [ReinforcedTattooIshmael] every time this unit consumes 5 [ResentmentIshmael] (2 times per turn)\n\nCombat Start: If this unit does not have [HeatingWireIshmael], and at 3+ Envy Reson., gain 2 [HeatingWireIshmael] next turn\nCombat Start: If this unit has [HeatingWireIshmael], gain (Envy Reson. / 3) [HeatingWireIshmael] at Turn End (max 2)
   PL: Na koniec tury nakłada na 1 wroga, który w tej turze zadał sojusznikom najwięcej obrażeń umiejętnościami: [RetaliationBook]\n\nZa każdym razem, gdy jednostkę trafi wróg, zyskuje: [ResentmentIshmael] 2 (2 razy na turę)\nZa każdym razem, gdy wróg trafi innego sojusznika należącego do Środkowego Palca, zyskuje: [ResentmentIshmael] 1 (1 raz na turę na Tożsamość)\n\nZa każde 5 zużytych punktów efektu [ResentmentIshmael] zyskuje: [ReinforcedTattooIshmael] 1 (2 razy na turę)\n\nJeśli na początku walki nie ma efektu [HeatingWireIshmael], a suma rezonansów Zazdrości wynosi co najmniej 3, zyskuje na następną turę: [HeatingWireIshmael] 2\nJeśli na początku walki ma efekt [HeatingWireIshmael], na koniec tury zyskuje: [HeatingWireIshmael] w liczbie (rezonans Zazdrości / 3) (maks. 2)
49. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Envy) — nazwa] 중지는 잊지 않는다구요
   źródło: Passives.json :: dataList[id=1081411].name
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Envy) — opis] 턴 종료시 해당 턴에 아군에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBook]을 부여\n\n자신이 적에게 피격당할 때마다, [ResentmentIshmael] 2 얻음 (턴당 2회)\n자신을 제외한 중지 소속 아군이 적에게 피격당할 때마다, [ResentmentIshmael] 1 얻음 (인격 별로 턴당 1회)\n<style="highlight">- 자신이나 아군을 공격한 대상이 [RetaliationBook]이면, 추가로 1 얻음\n- 전투 시작시 질투 완전 공명이 있으면, 이번 턴에 [ResentmentIshmael]을 2배로 얻음</style>\n\n자신이 [ResentmentIshmael]을 5 소모할 때마다 [ReinforcedTattooIshmael] 1 얻음 (턴당 2회)\n\n전투 시작시 자신에게 [HeatingWireIshmael]이 없으면, 질투 공명 수의 합이 3 이상일 때, 다음 턴에 [HeatingWireIshmael] 2 얻음\n전투 시작시 자신에게 [HeatingWireIshmael]이 있으면, 턴 종료시 (질투 공명 수 / 3)만큼 [HeatingWireIshmael] 얻음 (최대 2)
   źródło: Passives.json :: dataList[id=1081411].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [RetaliationBook], [ResentmentIshmael], [ReinforcedTattooIshmael], [HeatingWireIshmael]
   znaczenie tagów: [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [ResentmentIshmael] = 중지 - 원한 / The Middle - Grudge; [ReinforcedTattooIshmael] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [HeatingWireIshmael] = 열선 / Thermal Blades
   EN: Turn End: Inflict [RetaliationBook] to the enemy that dealt the most Skill damage to an ally this turn\n\nEvery time this unit is hit by an enemy, gain 2 [ResentmentIshmael] (2 times per turn)\nWhen another The Middle-faction ally is hit by an enemy, gain 1 [ResentmentIshmael] (once per turn per Identity)\n<style="highlight">- If the target that attacked this unit or an ally has [RetaliationBook], gain 1 more [ResentmentIshmael]\n- Combat Start: If the Dashboard has Envy A-Reson., double the amount of [ResentmentIshmael] gained this turn</style>\n\nGain 1 [ReinforcedTattooIshmael] every time this unit consumes 5 [ResentmentIshmael] (2 times per turn)\n\nCombat Start: If this unit does not have [HeatingWireIshmael], and at 3+ Envy Reson., gain 2 [HeatingWireIshmael] next turn\nCombat Start: If this unit has [HeatingWireIshmael], gain (Envy Reson. / 3) [HeatingWireIshmael] at Turn End (max 2)
   PL: Na koniec tury nakłada na 1 wroga, który w tej turze zadał sojusznikom najwięcej obrażeń umiejętnościami: [RetaliationBook]\n\nZa każdym razem, gdy jednostkę trafi wróg, zyskuje: [ResentmentIshmael] 2 (2 razy na turę)\nZa każdym razem, gdy wróg trafi innego sojusznika należącego do Środkowego Palca, zyskuje: [ResentmentIshmael] 1 (1 raz na turę na Tożsamość)\n<style="highlight">- Jeśli atakującym jednostkę lub sojusznika jest [RetaliationBook], zyskuje dodatkowo 1\n- Jeśli na początku walki jest pełny rezonans Zazdrości, w tej turze [ResentmentIshmael] zyskiwany jest podwójnie</style>\n\nZa każde 5 zużytych punktów efektu [ResentmentIshmael] zyskuje: [ReinforcedTattooIshmael] 1 (2 razy na turę)\n\nJeśli na początku walki nie ma efektu [HeatingWireIshmael], a suma rezonansów Zazdrości wynosi co najmniej 3, zyskuje na następną turę: [HeatingWireIshmael] 2\nJeśli na początku walki ma efekt [HeatingWireIshmael], na koniec tury zyskuje: [HeatingWireIshmael] w liczbie (rezonans Zazdrości / 3) (maks. 2)
51. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Envy) — nazwa] 당신… 해결사 좋아해요?
   źródło: Passives.json :: dataList[id=1081421].name
   limit: do 50 znaków
   EN: Hey, Are Ya Into Fixers, Too?
   PL: Ty… też lubisz Fikserów?
52. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Envy) — opis] 편성 순서 1번의 기본 공격 스킬의 합 위력 +1 (턴당 1회)\n질투 공명이 완전 공명이면, 편성 순서 1번의 기본 스킬 피해량 +10%
   źródło: Passives.json :: dataList[id=1081421].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Power +1 for #1 Deployed Identity's Base Attack Skills (once per turn)\nIf the Dashboard has Envy A-Reson., #1 Deployed Identity deals +10% damage with Base Skills
   PL: Siła starcia podstawowych umiejętności ataku Tożsamości na 1. miejscu w składzie +1 (1 raz na turę)\nJeśli rezonans Zazdrości jest pełny: obrażenia podstawowych umiejętności Tożsamości na 1. miejscu w składzie +10%
53. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Envy) — podsumowanie] 기본 공격 스킬의 합 위력 +1\n질투 완전 공명이면, 기본 스킬 피해량 +10%
   źródło: Passives.json :: dataList[id=1081421].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Power +1 for Base Attack Skills\nIf the Dashboard has Envy A-Reson., deal +10% damage with Base Skills
   PL: Siła starcia podstawowych umiejętności ataku +1\nPrzy pełnym rezonansie Zazdrości: obrażenia podstawowych umiejętności +10%
54. [Kwestia głosowa [get_10814_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=get_10814_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
55. [Kwestia głosowa [get_10814_1] (Identity Acquisition)] 하아, 엄마! 들어올 땐 노크 좀 해달라니까! 아니, 들어오는 게 싫은 건 아니고…\n그냥 월간 해결사 잡지 보고 있었어. …안 바쁘면 엄마도 다음에 누구 죽일지 같이 볼래?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=get_10814_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: *sigh* C'mon, Mama! I thought I asked you to knock before barging into my room! I mean, it's not like I hate you coming in or anything, just... I was just flipping through some <i>Fixers Monthly</i> pages. ... Wanna come read with me and see who our next kill's gonna be, if you're not busy?
   PL: Haa, mamo! Mówiłam, żebyś pukała, zanim wejdziesz! Znaczy, nie to, że nie chcę, żebyś wchodziła…\nPo prostu czytałam “Miesięcznik Fikserów”. …Jak nie jesteś zajęta, to może razem zobaczymy, kogo zabić następnego?
56. [Kwestia głosowa [lobby_morning_10814_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_morning_10814_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
57. [Kwestia głosowa [lobby_morning_10814_1] (Morning Greeting)] 와, 미쳤다. 벌써 아침이야? 시간 가는 줄 모르고 다 봤네…\n엄마 오실 때까진, 흐아암… 좀 자야겠다. 밤새 24화까지 정주행했더니 피곤해…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_morning_10814_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Bruh, this show was rad as hell. I binged the whole season overnight.\nI think I'm gonna crash in a bit 'til... *yawn* mama gets home. Gee, 24-episode marathon really takes a lot outta ya.
   PL: Ale czad. Już rano? Obejrzałam wszystko i nawet nie wiem, kiedy zleciało…\nZanim mama wróci, aaach… muszę się trochę przespać. Cisnęłam przez całą noc do 24. odcinka i padam…
58. [Kwestia głosowa [lobby_noon_10814_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_noon_10814_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
59. [Kwestia głosowa [lobby_noon_10814_1] (Afternoon Greeting)] 뭘 귀찮게 나가서 먹어. 방에 먹을 게 얼마나 많은데…\n나초도 있고, 컵라면도 있고… 아. 토스페도 맛별로 다 있어. 그건 먹고 남은 쓰레기니까 적당히 옆으로 밀어두고 앉아.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_noon_10814_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Go out to eat? Eugh, no thankee. I've got all the food I need in my room.\nGot nachos, cup noodles... Oh, and bop-tarts, every flavor. Just ignore the trash pile—shove it aside and take a seat.
   PL: Po co się męczyć i wychodzić na jedzenie? W pokoju mam tyle żarcia…\nSą nachosy, są zupki chińskie… A. Tostaczki też mam, wszystkie smaki. To tam to śmieci po jedzeniu, odsuń je jakoś na bok i siadaj.
60. [Kwestia głosowa [lobby_night_10814_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_night_10814_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
61. [Kwestia głosowa [lobby_night_10814_1] (Evening Greeting)] 다른 형님 누님들이랑 다르게, 엄마는 혼자 장부를 집행해야 해서 좀 늦게 들어와.\n혼자 있을 때는 뭐… 똑같지. 해결사 방송 좀 보다가… 엄마가 사준 만화책 좀 읽고… 재밌어보이는 기술 있으면, 뭐… 연습도 하고…?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=lobby_night_10814_1].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Mama's gotta carry out the Vengeances solo unlike the other bigger Brothers and Sisters, so she always gets home late.\nWhat do I do when I'm alone...? Well, same stuff as always. Watch a Fixer livestream, read some comic books, and... if I see some cool tech, well... Guess I'll try to replicate it?
   PL: Nie tak jak inni bracia i siostry, mama musi wykonywać księgę sama, więc wraca trochę później.\nA jak jestem sama, to… no, jak zawsze. Pooglądam trochę transmisji z Fikserami… poczytam komiksy, które kupiła mi mama… a jak zobaczę jakąś fajną technikę, to… no, poćwiczę…?
62. [Kwestia głosowa [smalltalk_10814_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
63. [Kwestia głosowa [smalltalk_10814_1] (Chatter #1)] 해결사 욜라 좋아하지. 멋있는 해결사랑 죽을 때까지 치고박다 모가지 따는 것만큼 재밌는 게 없잖아.\n심지어 협회에 소속되었는지, 날개에 소속되었는지. 개인 사무소라면 어떤 공방과 제휴를 맺었는지. 기술적인 힘을 중시하는지, 개인의 단련을 중시하는지에 따라 싸움법이나 장비도 다르… 아니, 물어봤으면 끝까지 듣고 가!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_1].dlg
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh yeah, Fixers are peak radical. Duking it out with a badass Fixer, beating the crap outta each other 'till I pop their head off—nothing tops that, right?\nThere's a buncha other stuff ya gotta consider too, like their fighting styles or gear. Like, are they with an Association, the Wings, or running a private Office? Also gotta consider which Workshop they're partnered with, whether they rely on techy stuff or pure physical grind, and wheth—oh c'mon, don't dip halfway through! You asked, didn'tcha?
   PL: Fikserów lubię mega. Nie ma nic fajniejszego niż tłuc się z jakimś odjechanym Fikserem na śmierć i życie, aż w końcu utnę mu łeb.\nA do tego styl walki i sprzęt różnią się w zależności od tego, czy ktoś jest ze Stowarzyszenia, czy ze Skrzydła. A jak z prywatnego biura, to z jakim Warsztatem współpracuje. I czy stawia na moc technologii, czy na własny trening… Ej, jak pytasz, to słuchaj do końca!
64. [Kwestia głosowa [smalltalk_10814_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
65. [Kwestia głosowa [smalltalk_10814_2] (Chatter #2)] 한 명은 훈련하느라, 한 명은 가야 할 곳이 많아서, 한 명은 작품 만들어야 해서… 하, 진짜 한 번만 읽어보라니까 어떻게 한 명도 말을 안 듣지?\n넌 봤어? 뭐? 정의로운 해결사는 논리적으로 말이 안된다고? 아니, 뭔 만화책에 그런 걸 따져!?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_2].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Aw man... I've been tryna sell it to everyone, but apparently they're all too busy to read it. One of 'em's training all day, one of 'em's got "places to be," one of 'em's busy with "art,"... Hah, how come no one's interested in peak fiction?\nHey, what about you? What? "Verily, the concept of Fixers of Justice is a self-contradictory logical fallacy"? Bro, who gives a shit if it doesn't make sense? It's a comic book!
   PL: Jedno trenuje, drugie ma mnóstwo miejsc do odwiedzenia, trzecie musi tworzyć dzieła… Ha, serio, proszę tylko, żeby raz przeczytali, i jak to możliwe, że nikt nie słucha?\nA ty czytałeś? Co? Że sprawiedliwi Fikserzy są logicznie bez sensu? No weź, kto się takich rzeczy czepia w komiksie?!
66. [Kwestia głosowa [smalltalk_10814_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
67. [Kwestia głosowa [smalltalk_10814_3] (Chatter #3)] 도시에서 제일 강한 해결사? 그 시절 붉은안개 빼고? 그럼 쪽빛노인이려나.\n아… 근데 솔직히 아토스나 옥기린이면 몰라도 지크프리트가 이 논쟁에 끼는 건 좀 그렇지 않나? 흠… 지크프리트… 영상 보면 쎄 보이긴 한데… 그 정돈가?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_3].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Strongest Fixer in the City? You mean, excluding the Red Mist's god-tier era? Maaaybe the Indigo Elder, I'd say...\nOh, but not Siegfried. Real talk, Athos or the Jade Qilin, sure, but does Siegfried even belong in this convo? Hmm... Siegfried, huh. The clips make him look kinda OP, but... I'm not sold that he's actually in that league.
   PL: Najsilniejszy Fikser w Mieście? Nie licząc Szkarłatnej Mgły z tamtych czasów? To chyba Indygowy Starzec.\nAle… szczerze, Athos albo Jadeitowy Qilin to jeszcze rozumiem, ale żeby Siegfried wchodził do tej dyskusji? Hm… Siegfried… Na filmikach wygląda na mocnego… ale aż tak?
68. [Kwestia głosowa [smalltalk_10814_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
69. [Kwestia głosowa [smalltalk_10814_4] (Post-Uptie Chat 1)] 중지의 형님 누님들은 내가 누군지 모를 땐 친근하게 대해주지만, 장부를 보고 나면… 다들 선 그은 것처럼 거리를 둬. 내가 엄마 딸이긴 해도, 아우도 누님도 아니라서… 겠지.\n뭐. 괜찮아. 난 우리 엄마만 있음 돼. 그리고 어차피 나중엔 나도 중지의 가족이 될 거고.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_4].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My Brothers and Sisters in The Middle are super chill with me... until they check the Book, and their vibes do a total 180. Like there's some invisible wall between them and me. It's probably 'cuz I'm not one of their Sisters yet, even though I'm mama's daughter, so... yeah.\nWhatever. I'm good. Mama's all I need. Besides, I'll belong in The Middle with them someday.
   PL: Bracia i siostry ze Środkowego Palca są dla mnie fajni, dopóki nie wiedzą, kim jestem, ale jak zajrzą do księgi… wszyscy trzymają dystans, jakby ktoś narysował kreskę. Bo chociaż jestem córką mamy, to nie jestem ani młodszą siostrą, ani siostrą… pewnie dlatego.\nE tam. Nieważne. Mnie wystarczy moja mama. A poza tym kiedyś i tak zostanę rodziną w Środkowym Palcu.
70. [Kwestia głosowa [smalltalk_10814_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
71. [Kwestia głosowa [smalltalk_10814_5] (Post-Uptie Chat 2)] 일대일 결투도 멋있지만 이렇게 여러 명이 엉켜 싸우는 난전이 더 재밌다니까. 솔직히 해결사 협회만 봐도, 훗… 낭만은 섕크보다 리우잖아?\n언젠가 엄마가 가르쳐주는 싸움법을 전부 배우고 나면… 중지에서 가족들과 함께 리우 협회랑 맞짱 뜰 수도 있겠지?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=smalltalk_10814_5].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Duels are cool, sure, but full-on brawls are so much more peak. Like, just look at the Fixer Associations—I mean, come on, Liu farms way more aura than Cinq ever could, no contest.\nSomeday, once I've mastered everything mama teaches me... Maybe I'll get to jump the Liu Association with my Brothers and Sisters in the Middle fam!
   PL: Pojedynki jeden na jeden są fajne, ale taka zadyma, kiedy wszyscy biją się naraz, to dopiero frajda. Weź choćby same Stowarzyszenia Fikserów, heh… Romantyzm to Liu, nie Cinq, nie?\nJak już nauczę się od mamy wszystkich technik walki… to może razem z rodziną ze Środkowego Palca skopię tyłek Stowarzyszeniu Liu?
72. [Kwestia głosowa [gacksung_10814_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=gacksung_10814_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
73. [Kwestia głosowa [gacksung_10814_1] (Uptying)] 벌써 죽어버리니 아쉽네요. 시티 파이터3에 나오는 주인공이랑 똑같아서, 잡지 인터뷰나 방송에서 언급한 기술은 전부 보고 싶었거든요…\n아. 죽이기 전에 사인도 받아뒀어야 했는데…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=gacksung_10814_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nahh, he folded way too quick. Was tryna see every single move he'd flexed about in interviews and video streams—dude looked exactly like that protagonist from <i>City Fighter 3</i> and all...\nUgh, I really should've gotten an autograph before I kicked his ass into the afterlife.
   PL: Szkoda, że już pan zginął. Wyglądał pan zupełnie jak bohater “City Fighter 3”, więc chciałam zobaczyć wszystkie techniki, o których pan mówił w wywiadach i w transmisjach…\nAch. Trzeba było wziąć autograf, zanim go zabiłam…
74. [Kwestia głosowa [neglect_10814_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=neglect_10814_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
75. [Kwestia głosowa [neglect_10814_1] (Idle)] 도시의 평화를 지키기 위해~ 건물 위를 뛰어다니는~
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=neglect_10814_1].dlg
   limit: do 120 znaków
   EN: Leaping across rooftops of the City~ To protect its peace and safety~
   PL: By strzec pokoju w Mieście~ Skacze po dachach domów~
76. [Kwestia głosowa [formation_10814_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=formation_10814_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
77. [Kwestia głosowa [formation_10814_1] (Deployment)] 오키. 이럴 거 같아서 대기타고 있었지.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=formation_10814_1].dlg
   limit: do 120 znaków
   EN: Yep, saw this coming a mile away. Was chilling in wait mode for this.
   PL: Oki. Tak myślałam, więc czekałam w gotowości.
78. [Kwestia głosowa [battleentry_10814_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battleentry_10814_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
79. [Kwestia głosowa [battleentry_10814_1] (Stage Entry)] 5… 4…321 시작!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battleentry_10814_1].dlg
   limit: do 120 znaków
   EN: Five... Four... Threetwoone! Here I go!
   PL: 5… 4… 321, start!
80. [Kwestia głosowa [battle_select_10814_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_select_10814_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
81. [Kwestia głosowa [battle_select_10814_1] (Viewed in Battle)] 방금 기술 봤어? 디테일 진짜 장난 아니던데… 이렇게 하는 건가? 아니면 이렇게?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_select_10814_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Didya see that move just now? That detail, man, that was just insane...\nIs this the way to move? Or—nah, like <i>this</i>?
   PL: Widziałeś tę technikę? Szczegóły są nie z tej ziemi… Robi się to tak? Czy tak?
82. [Kwestia głosowa [battle_endcommand_10814_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_endcommand_10814_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
83. [Kwestia głosowa [battle_endcommand_10814_1] (Commencing Attack)] 재밌겠는데?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_endcommand_10814_1].dlg
   limit: do 120 znaków
   EN: This is gonna be so dope!
   PL: Będzie zabawa?
84. [Kwestia głosowa [battle_enemy_break_10814_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_enemy_break_10814_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
85. [Kwestia głosowa [battle_enemy_break_10814_1] (Enemy Stagger)] 히히. 욜라 열받죠? 이러면 아무것도 못하죠?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_enemy_break_10814_1].dlg
   limit: do 120 znaków
   EN: Teehee. You malding, bro? Whatchagonna do about it?
   PL: Hi, hi. Mega wkurza, co? Teraz nic nie zrobicie, co?
86. [Kwestia głosowa [battle_break_10814_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_break_10814_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
87. [Kwestia głosowa [battle_break_10814_1] (Staggered)] 으악!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_break_10814_1].dlg
   limit: do 120 znaków
   EN: Argh!
   PL: Aaa!
88. [Kwestia głosowa [battle_kill_10814_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_kill_10814_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
89. [Kwestia głosowa [battle_kill_10814_1] (Enemy Killed)] 핫. 되겠냐고요~
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_kill_10814_1].dlg
   limit: do 120 znaków
   EN: Hah! In your dreams, dumbass~
   PL: Ha. Myśleliście, że wam się uda?~
90. [Kwestia głosowa [battle_dead_10814_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_dead_10814_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
91. [Kwestia głosowa [battle_dead_10814_1] (Death)] 엄… 마…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_dead_10814_1].dlg
   limit: do 120 znaków
   EN: Ma... ma...
   PL: Ma… mo…
92. [Kwestia głosowa [choice_success_p_10814_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=choice_success_p_10814_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
93. [Kwestia głosowa [choice_success_p_10814_2] (Check Passed)] 제가 누구 딸인데, 이런 걸 못 하겠어요?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=choice_success_p_10814_2].dlg
   limit: do 120 znaków
   EN: Hey, I'm my mama's daughter. 'Course I can handle this.
   PL: Jestem córką swojej mamy, to chyba dam radę, nie?
94. [Kwestia głosowa [choice_fail_n_10814_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=choice_fail_n_10814_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
95. [Kwestia głosowa [choice_fail_n_10814_1] (Check Failed)] 만화책에선 이렇게 하면 된다고 했는데… 왜 안 되지?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=choice_fail_n_10814_1].dlg
   limit: do 120 znaków
   EN: This totally worked in the comic books... Why's it not working?
   PL: W komiksie mówili, że tak się robi… czemu nie działa?
96. [Kwestia głosowa [battle_clear_10814_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_clear_10814_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
97. [Kwestia głosowa [battle_clear_10814_1] (Victory Cry)] 에이… 재미없다. 치사하게 도망이나 치고… 엄마 오기 전에 집에 가려고 했는데 괜히 늦었잖아.\n이러면 오늘 인터뷰 영상은 디에치 협회 특집편까지밖에 못 볼 텐데…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_clear_10814_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ugh... you guys are so lame. I was tryna get home before mama finished work, and now I'm late 'cuz you sad losers kept running away.\nLooks like I'll only get to watch as far as that Dieci Fixers special episode today in that interview series...
   PL: Ech… nuda. Tylko podle uciekali… Chciałam wrócić do domu przed mamą, a przez nich się spóźniłam.\nTo dziś obejrzę wywiady najwyżej do odcinka specjalnego o Stowarzyszeniu Dieci…
98. [Kwestia głosowa [battle_clear_ex_10814_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_clear_ex_10814_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
99. [Kwestia głosowa [battle_clear_ex_10814_1] (Extra Conditions Fulfilled)] 저기, 해결사님들. 너무 억울한 표정 짓지 마시죠. 당신들이 방심해서 진 게 아니라, 제가 욜라 쎄서 이긴 거거든요?\n후… 이걸로 이번 월간 해결사들에 나온 주목해야 할 신진 해결사 사무소도 처리 끝났네.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_clear_ex_10814_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hello, Mister and Miss Fixerinos, don't feel too bad about getting folded. It's not that you guys were weak or unprepared, I'm just that rad, mmkay?\nPhew... Well, that takes care of the last of the "Up-and-Coming Fixer Offices" featured in <i>Fixers Monthly</i>.
   PL: Panowie Fikserzy, proszę nie robić takich pokrzywdzonych min. Nie przegraliście, bo straciliście czujność, tylko ja wygrałam, bo jestem mega silna, jasne?\nUff… No to załatwione też to obiecujące nowe biuro Fikserów, na które trzeba zwrócić uwagę według ostatniego “Miesięcznika Fikserów”.
100. [Kwestia głosowa [battle_defeat_10814_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_defeat_10814_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
101. [Kwestia głosowa [battle_defeat_10814_1] (Defeat Wail)] 어… 어어!? 분명 이렇게만 하면 다 이길 수 있다고 엄마가 그랬는데… 왜…?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_KumoMiddle_10814.json :: dataList[id=battle_defeat_10814_1].dlg
   limit: do 120 znaków
   EN: Huh...? Huhhh...!? But mama said... this strat should work for all enemy types... Why...?
   PL: Co… cooo?! Mama mówiła, że jak tylko tak zrobię, to wygram ze wszystkimi… czemu…?

## [000] LCD OSIR Team — Ishmael — LCD 현장추리팀
- ID Tożsamości: `10815` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 85 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Bleed, Poise

102. [Karta Tożsamości — tytuł] LCD\n현장추리팀
   źródło: Personalities.json :: dataList[id=10815].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: LCD OSIR Team
   PL: Zespół Dedukcji Terenowej\nLCD
103. [Karta Tożsamości — nazwa] 이스마엘
   źródło: Personalities.json :: dataList[id=10815].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Karta Tożsamości — nazwa z tytułem] 이스마엘
   źródło: Personalities.json :: dataList[id=10815].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Karta Tożsamości — opis] 이스마엘의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10815].desc
   limit: do 120 znaków
   EN: Ishmael's 15th Identity
   PL: Piętnasta Tożsamość Ishmael
106. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 세법
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=1].name ; dataList[id=1081501].levelList[level=2].name ; dataList[id=1081501].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Rending Arts
   PL: Sztuka cięcia
107. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 자신에게 [Agility]이 있다면, [WindBladeIshmael] 1 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [EndSkill], [Agility], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: [WhenUse] Gain +2 [Breath] Count\n[EndSkill] If this unit has [Agility], gain 1 [WindBladeIshmael] (once per turn)
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)\n[EndSkill] Jeśli ma efekt [Agility], zyskuje: [WindBladeIshmael] 1 (1 raz na turę)
108. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1081501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
109. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
110. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1081501].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1081501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Agility]이 3 이상이면, 합 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 자신에게 [Agility]이 있다면, [WindBladeIshmael] 1 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Agility], [Breath], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: <style="highlight">[WhenUse] At 3+ [Agility], Clash Power +1</style>\n[WhenUse] Gain +2 [Breath] Count\n[EndSkill] If this unit has [Agility], gain 1 [WindBladeIshmael] (once per turn)
   PL: <style="highlight">[WhenUse] Jeśli [Agility] na sobie wynosi co najmniej 3: siła starcia +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[EndSkill] Jeśli ma efekt [Agility], zyskuje: [WindBladeIshmael] 1 (1 raz na turę)
112. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Breath]이 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Laceration] 5당, 합 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Agility]이 3 이상이면, 합 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 자신에게 [Agility]이 있다면, [WindBladeIshmael] 1 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Laceration], [Agility], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: <style="highlight">[WhenUse] At 5+ [Breath], Coin Power +1\n[WhenUse] Clash Power +1 for every 5 [Laceration] on target (max 2)</style>\n[WhenUse] At 3+ [Agility], Clash Power +1\n[WhenUse] Gain +2 [Breath] Count\n[EndSkill] If this unit has [Agility], gain 1 [WindBladeIshmael] (once per turn)
   PL: <style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 5: moc monety +1\n[WhenUse] Za każde 5 punktów efektu [Laceration] celu: siła starcia +1 (maks. 2)</style>\n[WhenUse] Jeśli [Agility] na sobie wynosi co najmniej 3: siła starcia +1\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[EndSkill] Jeśli ma efekt [Agility], zyskuje: [WindBladeIshmael] 1 (1 raz na turę)
113. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] [AengduNewArmIshmael]을 보유한 상태로 자신의 [Agility]이 3 이상이면, 이 코인 재사용 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081501].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AengduNewArmIshmael], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AengduNewArmIshmael] = 도깨비팔 / Dokkaebi Arms; [Agility] = 신속 / Haste
   EN: <style="highlight">[OnSucceedAttack] If this unit has [AengduNewArmIshmael] and 3+ [Agility], Reuse this Coin (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Mając efekt [AengduNewArmIshmael], jeśli [Agility] na sobie wynosi co najmniej 3: ponowne użycie tej monety (1 raz na turę)</style>
114. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 자법
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].name ; dataList[id=1081502].levelList[level=2].name ; dataList[id=1081502].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 3 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Acupuncture
   PL: Akupunktura
115. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill] 자신의 [Agility] 1당, [WindBladeIshmael] 1 얻음 (최대 2, 턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [EndSkill], [Agility], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: [WhenUse] Gain +3 [Breath] Count\n[EndSkill] Gain 1 [WindBladeIshmael] for every [Agility] on self (max 2, once per turn)
   PL: [WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] Za każdy punkt efektu [Agility] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 2, 1 raz na turę)
116. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1081502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1081502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1081502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1081502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1081502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1081502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1081502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 다음 턴에 [Agility] 2 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1081502].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Agility]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Agility] = 신속 / Haste
   EN: [CriticalOnSucceedAttack] Gain 2 [Agility] next turn (once per turn)
   PL: [CriticalOnSucceedAttack] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)
122. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Agility]이 3 이상이면, 합 위력 +2</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill] 자신의 [Agility] 1당, [WindBladeIshmael] 1 얻음 (최대 2, 턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Agility], [Breath], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: <style="highlight">[WhenUse] At 3+ [Agility], Clash Power +2</style>\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill] Gain 1 [WindBladeIshmael] for every [Agility] on self (max 2, once per turn)
   PL: <style="highlight">[WhenUse] Jeśli [Agility] na sobie wynosi co najmniej 3: siła starcia +2</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] Za każdy punkt efektu [Agility] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 2, 1 raz na turę)
123. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Breath]이 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Laceration] 5당, 합 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Agility]이 3 이상이면, 합 위력 +2\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill] 자신의 [Agility] 1당, [WindBladeIshmael] 1 얻음 (최대 2, 턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=4].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Laceration], [Agility], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: <style="highlight">[WhenUse] At 5+ [Breath], Coin Power +1\n[WhenUse] Clash Power +1 for every 5 [Laceration] on target (max 2)</style>\n[WhenUse] At 3+ [Agility], Clash Power +2\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill] Gain 1 [WindBladeIshmael] for every [Agility] on self (max 2, once per turn)
   PL: <style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 5: moc monety +1\n[WhenUse] Za każde 5 punktów efektu [Laceration] celu: siła starcia +1 (maks. 2)</style>\n[WhenUse] Jeśli [Agility] na sobie wynosi co najmniej 3: siła starcia +2\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] Za każdy punkt efektu [Agility] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 2, 1 raz na turę)
124. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [AengduNewArmIshmael]을 보유한 상태로 자신의 [Agility]이 3 이상이면, 이 코인 재사용 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] 다음 턴에 [Agility] 2 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081502].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność 3 (×1) (ulepszenia 1,4) — nazwa] 청린화
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].name ; dataList[id=1081503].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Lucent Rippling Flame
   PL: Lśniący falisty płomień
127. [Umiejętność 3 (×1) (ulepszenie 1) — opis] 자신의 [Breath] 1당, 크리티컬 피해량 +1.5% (최대 30%)\n[WhenUse] 자신의 [Agility] 2당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [WindBladeIshmael] 수치가 10 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음\n[WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n[EndSkill] 자신의 [Agility] 1당, [WindBladeIshmael] 1 얻음 (최대 3, 턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [WhenUse], [Agility], [WindBladeIshmael], [SuperCoin], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Deal +1.5% damage on Critical Hit for every [Breath] on self (max 30%)\n[WhenUse] Final Power +1 for every 2 [Agility] on self (max 2)\n[WhenUse] At 10+ [WindBladeIshmael], convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]\n[WhenUse] Gain 2 [Agility] next turn (once per turn)\n[EndSkill] Gain 1 [WindBladeIshmael] for every [Agility] on self (max 3, once per turn)
   PL: Obrażenia krytyczne +1,5% za każdy punkt efektu [Breath] na sobie (maks. 30%)\n[WhenUse] Za każde 2 punkty efektu [Agility] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli wartość efektu [WindBladeIshmael] na sobie wynosi co najmniej 10: wszystkie monety zmieniają się w [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3\n[WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n[EndSkill] Za każdy punkt efektu [Agility] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 3, 1 raz na turę)
128. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +3 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +3)
129. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 3, efekt 1 — opis] 자신의 [WindBladeIshmael] 수치 1당, 크리티컬 피해량 +2% (최대 20%)
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1081503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WindBladeIshmael]
   znaczenie tagów: [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: Deal +2% damage on Critical Hit for every [WindBladeIshmael] on self (max 20%)
   PL: Obrażenia krytyczne +2% za każdy punkt wartości efektu [WindBladeIshmael] na sobie (maks. 20%)
131. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1081503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [SlashTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=1081503].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [OnSucceedAttack] Inflict 1 [SlashTakeDamageUp] (once per turn)
   PL: [OnSucceedAttack] Nakłada: [SlashTakeDamageUp] 1 (1 raz na turę)
133. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 [Breath] 1당, 크리티컬 피해량 +1.5% (최대 30%)\n[WhenUse] 자신의 [Agility] 2당, 최종 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6 당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [WindBladeIshmael] 수치가 10 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음\n[WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n[EndSkill] 자신의 [Agility] 1당, [WindBladeIshmael] 1 얻음 (최대 3, 턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [WhenUse], [Agility], [Laceration], [WindBladeIshmael], [SuperCoin], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Laceration] = 출혈 / Bleed; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Deal +1.5% damage on Critical Hit for every [Breath] on self (max 30%)\n[WhenUse] Final Power +1 for every 2 [Agility] on self (max 2)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)</style>\n[WhenUse] At 10+ [WindBladeIshmael], convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]\n[WhenUse] Gain 2 [Agility] next turn (once per turn)\n[EndSkill] Gain 1 [WindBladeIshmael] for every [Agility] on self (max 3, once per turn)
   PL: Obrażenia krytyczne +1,5% za każdy punkt efektu [Breath] na sobie (maks. 30%)\n[WhenUse] Za każde 2 punkty efektu [Agility] na sobie: moc końcowa +1 (maks. 2)\n<style="highlight">[WhenUse] Za każde 6 punktów sumy efektu [Breath] na sobie i [Laceration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Jeśli wartość efektu [WindBladeIshmael] na sobie wynosi co najmniej 10: wszystkie monety zmieniają się w [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3\n[WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n[EndSkill] Za każdy punkt efektu [Agility] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 3, 1 raz na turę)
134. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [WindBladeIshmael]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: <style="highlight">[CriticalOnSucceedAttack] Gain 1 [WindBladeIshmael]</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Zyskuje: [WindBladeIshmael] 1</style>
135. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081503].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 골단
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].name ; dataList[id=1081505].levelList[level=2].name ; dataList[id=1081505].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: To Claim Their Bones
   PL: Zmiażdżyć kości
138. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n자신의 잃은 체력 1%당 피해량 +0.5% (최대 20%)\n자신의 [Agility] 1당, 크리티컬 피해량 +3% (최대 15%)
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [Agility]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [Agility] = 신속 / Haste
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\nDeal +0.5% damage for every 1% missing HP on self (max 20%)\nDeal +3% damage on Critical Hit for every [Agility] on self (max 15%)
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych\nObrażenia +0,5% za każdy 1% utraconego własnego HP (maks. 20%)\nObrażenia krytyczne +3% za każdy punkt efektu [Agility] na sobie (maks. 15%)
139. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081505].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1081505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
140. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [SlashTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1081505].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1081505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081505].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081505].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
142. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1081505].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1081505].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
143. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n자신의 잃은 체력 1%당 피해량 +0.5% (최대 20%)\n자신의 [Agility] 1당, 크리티컬 피해량 +3% (최대 15%)\n<style="highlight">[WhenUse] 자신의 [WindBladeIshmael] 수치 1당, 피해량 +1% (최대 15%)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=2].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [Agility], [WhenUse], [WindBladeIshmael]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\nDeal +0.5% damage for every 1% missing HP on self (max 20%)\nDeal +3% damage on Critical Hit for every [Agility] on self (max 15%)\n<style="highlight">[WhenUse] Deal +1% damage for every [WindBladeIshmael] on self (max 15%)</style>
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych\nObrażenia +0,5% za każdy 1% utraconego własnego HP (maks. 20%)\nObrażenia krytyczne +3% za każdy punkt efektu [Agility] na sobie (maks. 15%)\n<style="highlight">[WhenUse] Obrażenia +1% za każdy punkt wartości efektu [WindBladeIshmael] na sobie (maks. 15%)</style>
144. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n자신의 잃은 체력 1%당 피해량 +0.5% (최대 20%)\n자신의 [Agility] 1당, 크리티컬 피해량 +3% (최대 15%)\n[WhenUse] 자신의 [WindBladeIshmael] 수치 1당, 피해량 +1% (최대 15%)\n<style="highlight">[WhenUse] 자신의 [Breath] 1당, 크리티컬 피해량 +1.5% (최대 30%)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081505].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [Agility], [WhenUse], [WindBladeIshmael], [Breath]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire; [Breath] = 호흡 / Poise
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\nDeal +0.5% damage for every 1% missing HP on self (max 20%)\nDeal +3% damage on Critical Hit for every [Agility] on self (max 15%)\n[WhenUse] Deal +1% damage for every [WindBladeIshmael] on self (max 15%)\n<style="highlight">[WhenUse] Deal +1.5% damage on Critical Hit for every [Breath] on self (max 30%)</style>
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych\nObrażenia +0,5% za każdy 1% utraconego własnego HP (maks. 20%)\nObrażenia krytyczne +3% za każdy punkt efektu [Agility] na sobie (maks. 15%)\n[WhenUse] Obrażenia +1% za każdy punkt wartości efektu [WindBladeIshmael] na sobie (maks. 15%)\n<style="highlight">[WhenUse] Obrażenia krytyczne +1,5% za każdy punkt efektu [Breath] na sobie (maks. 30%)</style>
145. [Umiejętność 5 (×0) (ulepszenia 1,4) — nazwa] 상전 청린화
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].name ; dataList[id=1081506].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 60 znaków
   EN: Even the Balance - Lucent Rippling Flame
   PL: Wyrównanie szans - Lśniący falisty płomień
146. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n자신의 [Breath] 1당, 크리티컬 피해량 +1.5% (최대 30%)\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill] 자신의 [WindBladeIshmael] 모두 소모
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [Breath], [WhenUse], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\nDeal +1.5% damage on Critical Hit for every [Breath] on self (max 30%)\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill] Consume all [WindBladeIshmael] on self
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych\nObrażenia krytyczne +1,5% za każdy punkt efektu [Breath] na sobie (maks. 30%)\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] Zużywa cały efekt [WindBladeIshmael] na sobie
147. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081506].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081506].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1081506].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 4, efekt 1 — opis] 자신의 [WindBladeIshmael] 수치가 15를 초과했으면, 초과된 수치 1당, 크리티컬 피해량 +5% (최대 25%)
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=1081506].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WindBladeIshmael]
   znaczenie tagów: [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: At more than 15 [WindBladeIshmael], deal +5% damage on Critical Hit for every excess Stack (max 25%)
   PL: Jeśli wartość efektu [WindBladeIshmael] na sobie przekracza 15: obrażenia krytyczne +5% za każdy punkt nadwyżki (maks. 25%)
151. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=1081506].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność 5 (×0) (ulepszenia 1,4) — moneta 4, efekt 3 — opis] [CriticalOnSucceedAttack] 자신의 [Agility]이 5 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=1].coinlist[#3].coindescs[#2].desc ; dataList[id=1081506].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Agility]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Agility] = 신속 / Haste
   EN: [CriticalOnSucceedAttack] At 5+ [Agility], Reuse this Coin (once per Skill)
   PL: [CriticalOnSucceedAttack] Jeśli [Agility] na sobie wynosi co najmniej 5: ponowne użycie tej monety (1 raz na umiejętność)
153. [Umiejętność 5 (×0) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n자신의 [Breath] 1당, 크리티컬 피해량 +1.5% (최대 30%)\n<style="highlight">자신의 [Agility] 1당, 크리티컬 피해량 +5% (최대 25%)</style>\n[WhenUse] [Breath] 횟수 3 증가\n[EndSkill] 자신의 [WindBladeIshmael] 모두 소모
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [Breath], [Agility], [WhenUse], [EndSkill], [WindBladeIshmael]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\nDeal +1.5% damage on Critical Hit for every [Breath] on self (max 30%)\n<style="highlight">Deal +5% damage on Critical Hit for every [Agility] on self (max 25%)</style>\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill] Consume all [WindBladeIshmael] on self
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych\nObrażenia krytyczne +1,5% za każdy punkt efektu [Breath] na sobie (maks. 30%)\n<style="highlight">Obrażenia krytyczne +5% za każdy punkt efektu [Agility] na sobie (maks. 25%)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] Zużywa cały efekt [WindBladeIshmael] na sobie
154. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [WindBladeIshmael] 1 얻음</style>
   źródło: Skills_personality-08.json :: dataList[id=1081506].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Obrona (ulepszenia 1,4) — nazwa] 앞길을 밝힐게요
   źródło: Skills_personality-08.json :: dataList[id=1081504].levelList[level=1].name ; dataList[id=1081504].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: blok · moc bazowa: 5 · monety: 1 (+8)
   limit: do 40 znaków
   EN: I'll Light the Path Forward
   PL: Oświetlę drogę przed nami
158. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n[WhenUse] 자신의 [Breath] 횟수 2 증가 (턴당 1회)\n[WinDuel] [Breath] 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081504].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [SupportProtect], [WhenUse], [Agility], [Breath], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[WhenUse] Gain 2 [Agility] next turn (once per turn)\n[WhenUse] Gain +2 [Breath] Count (once per turn)\n[WinDuel] Gain 3 [Breath]
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n[WhenUse] Zyskuje: [Breath] (licznik +2) (1 raz na turę)\n[WinDuel] Zyskuje: [Breath] 3
159. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-08.json :: dataList[id=1081504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
160. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n[WhenUse] 자신의 [Breath] 횟수 2 증가 (턴당 1회)\n[WinDuel] [Breath] 3 얻음\n<style="highlight">[EndSkillAll] 자신에게 [Agility]이 있다면, [WindBladeIshmael] 2 얻음 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081504].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [SupportProtect], [WhenUse], [Agility], [Breath], [WinDuel], [EndSkillAll], [WindBladeIshmael]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [EndSkillAll] = [스킬 종료시] / [Skill End] …
   EN: [CanDuelGuard]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[WhenUse] Gain 2 [Agility] next turn (once per turn)\n[WhenUse] Gain +2 [Breath] Count (once per turn)\n[WinDuel] Gain 3 [Breath]\n<style="highlight">[EndSkillAll] If this unit has [Agility], gain 2 [WindBladeIshmael] (once per turn)</style>
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n[WhenUse] Zyskuje: [Breath] (licznik +2) (1 raz na turę)\n[WinDuel] Zyskuje: [Breath] 3\n<style="highlight">[EndSkillAll] Jeśli ma efekt [Agility], zyskuje: [WindBladeIshmael] 2 (1 raz na turę)</style>
161. [Obrona (ulepszenia 1,4) — nazwa] 형세 읽기
   źródło: Skills_personality-08.json :: dataList[id=1081507].levelList[level=1].name ; dataList[id=1081507].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: blok · moc bazowa: 4 · monety: 1 (+9)
   limit: do 50 znaków
   EN: Observing the Stones on the Board
   PL: Czytanie układu kamieni na planszy
162. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081507].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportProtect], [WhenUse], [Breath]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [CanDuelGuard]\n[SupportProtect] Exclusive Skill\n\n[WhenUse] Gain 3 [Breath]
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [SupportProtect]\n\n[WhenUse] Zyskuje: [Breath] 3
163. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-08.json :: dataList[id=1081507].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081507].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n<style="highlight">[WhenUse] [SupportProtect]로 보호[TabExplain]한 대상의 정신력 5 회복</style>\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081507].levelList[level=4].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [SupportProtect], [WhenUse], [TabExplain], [Breath]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [CanDuelGuard]\n[SupportProtect] Exclusive Skill\n<style="highlight">[WhenUse] Heal 5 SP on target this unit guarded using [SupportProtect]</style>\n[WhenUse] Gain 3 [Breath]
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [SupportProtect]\n<style="highlight">[WhenUse] Cel osłonięty[TabExplain] dzięki efektowi [SupportProtect] odzyskuje 5 pkt Poczytalności</style>\n[WhenUse] Zyskuje: [Breath] 3
165. [Pasywka bojowa (od ulepszenia 1) — nazwa] 귀화요격
   źródło: Passives.json :: dataList[id=1081503].name
   limit: do 40 znaków
   EN: Demonfire Spinecleaver
   PL: Upiorny ogień tnący kręgi
166. [Pasywka bojowa (od ulepszenia 1) — opis] 수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격 후 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1081503].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: On Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)
   PL: Po przegranym starciu umiejętności obronnej, jeśli [Agility] wynosi co najmniej 3: do końca tej umiejętności obrażenia nie wprawiają w stan przełamania, a po przyjęciu ciosu aktywuje się ‘Zmiażdżyć kości’ (2 razy na turę, nie dotyczy wymuszonego przełamania)
167. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 조건 만족 시 추가 스킬 발동
   źródło: Passives.json :: dataList[id=1081503].summary
   limit: do 120 znaków
   EN: Activate additional Skill when conditions are met
   PL: Po spełnieniu warunku aktywuje dodatkową umiejętność
168. [Pasywka bojowa (od ulepszenia 1) — nazwa] 돌아가야 할 곳
   źródło: Passives.json :: dataList[id=1081502].name
   limit: do 40 znaków
   EN: To Where I Must Return
   PL: Tam, dokąd muszę wrócić
169. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 자신을 제외한 전장에 있는 검계 소속 아군 인격의 수 1명당, [BladelineagePride] 얻음 (최대 3)\n\n이번 전투에서 자신을 제외한 검계 소속 아군 인격이 3명 이상 사망한 경우\n- 스킬 사용 전 자신에게 [SwordPlayOfTheHomeland]이 없다면, [SwordPlayOfTheHomeland] 얻음\n- 자신의 스킬, 코인 효과로 [Breath] 위력, 횟수를 얻을 때, [Breath] 위력, 횟수 1 추가 증가\n- 검계 소속 아군 인격이 5명 이상 사망한 경우, 대신 2 증가
   źródło: Passives.json :: dataList[id=1081502].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n, [BladelineagePride], [SwordPlayOfTheHomeland], [Breath]
   znaczenie tagów: [BladelineagePride] = 살수본위 / Bearing of a Salsu; [SwordPlayOfTheHomeland] = 본국검술 / Swordplay of the Homeland; [Breath] = 호흡 / Poise
   EN: Upon entering the Encounter for the first time, this unit gains [BladelineagePride] for every Blade Lineage Identity on the field excluding this unit (max 3)\n\nIf 3 or more Blade Lineage Identities, excluding this unit, are defeated in this Encounter:\n- Before Skill Use, if this unit did not have [SwordPlayOfTheHomeland], gain [SwordPlayOfTheHomeland]\n- When this unit gains [Breath] Potency and [Breath] Count with its Skill or Coin effects, gain 1 additional [Breath] Potency and [Breath] Count\n- If 5 or more Blade Lineage Identities are defeated, gain 2 additional [Breath] Potency and [Breath] Count instead
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [BladelineagePride] 1 za każdą inną Tożsamość Rodu Ostrza po stronie sojuszników na polu walki (maks. 3)\n\nJeśli w tej walce zginęły co najmniej 3 inne sojusznicze Tożsamości Rodu Ostrza\n- Przed użyciem umiejętności, jeśli nie ma efektu [SwordPlayOfTheHomeland], zyskuje: [SwordPlayOfTheHomeland]\n- Gdy dzięki efektom własnych umiejętności i monet zyskuje moc lub licznik efektu [Breath], moc i licznik efektu [Breath] rosną o dodatkowe 1\n- Jeśli zginęło co najmniej 5 sojuszniczych Tożsamości Rodu Ostrza, rosną zamiast tego o 2
170. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — nazwa] 림버스 컴퍼니 제작 특수 의체 시제품 mk5 - 도깨비팔
   źródło: Passives.json :: dataList[id=1081501].name
   limit: do 100 znaków
   EN: Limbus Company Specialized Custom Prosthetic Prototype mk5 - Dokkaebi Arms
   PL: Prototyp specjalnej protezy Limbus Company mk5 - Ramiona Dokkaebi
171. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — opis] 전투 시작 시 [AengduNewArmIshmael]을 얻으며, 자신을 제외한 검계 소속 아군 인격의 정신력을 (오만 공명 수)만큼 회복\n\n전투 시작 시 자신을 제외한 현재 체력이 최대 체력의 50% 미만인 아군 인격이 있다면, [SupportProtect] 1 얻음 (턴당 1회)\n\n스킬 종료 시 자신의 [Breath] 위력 3당, [WindBladeIshmael] 1 얻음 (최대 5, 턴당 2회)
   źródło: Passives.json :: dataList[id=1081501].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [AengduNewArmIshmael], [SupportProtect], [Breath], [WindBladeIshmael]
   znaczenie tagów: [AengduNewArmIshmael] = 도깨비팔 / Dokkaebi Arms; [SupportProtect] = 원호 방어 / Assist Defense; [Breath] = 호흡 / Poise; [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   EN: Combat Start: Gain [AengduNewArmIshmael] and heal (Pride Reson.) SP for Blade Lineage allied Identities excluding this unit\n\nCombat Start: If there is an allied Identity at less than 50% HP on the field excluding this unit, gain 1 [SupportProtect] (once per turn)\n\nSkill End: Gain 1 [WindBladeIshmael] for every 3 [Breath] Potency on self (max 5, 2 times per turn)
   PL: Na początku walki zyskuje: [AengduNewArmIshmael], a inne sojusznicze Tożsamości Rodu Ostrza odzyskują Poczytalność w liczbie (rezonans Pychy)\n\nJeśli na początku walki inna sojusznicza Tożsamość ma poniżej 50% maks. HP, zyskuje: [SupportProtect] 1 (1 raz na turę)\n\nPo użyciu umiejętności za każde 3 punkty mocy efektu [Breath] na sobie zyskuje: [WindBladeIshmael] 1 (maks. 5, 2 razy na turę)
172. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — podsumowanie] [AengduNewArmIshmael] 얻음
   źródło: Passives.json :: dataList[id=1081501].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AengduNewArmIshmael]
   znaczenie tagów: [AengduNewArmIshmael] = 도깨비팔 / Dokkaebi Arms
   EN: Gain [AengduNewArmIshmael]
   PL: Zyskuje: [AengduNewArmIshmael]
173. [Pasywka bojowa (od ulepszenia 3) — nazwa] 귀화요격
   źródło: Passives.json :: dataList[id=1081513].name
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [Pasywka bojowa (od ulepszenia 3) — opis] <style="highlight">기본 공격 스킬 종료 시 자신의 [WindBladeIshmael]이 15 이상이면, ‘상전 청린화’ 발동 (턴당 1회)</style>\n\n수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격 후 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1081513].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WindBladeIshmael], [Agility]
   znaczenie tagów: [WindBladeIshmael] = 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불 / Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire; [Agility] = 신속 / Haste
   EN: <style="highlight">On Base Attack Skill End, if this unit has 15+ [WindBladeIshmael], activate "Even the Balance - Lucent Rippling Flame" (once per turn)</style>\n\nOn Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)
   PL: <style="highlight">Po użyciu podstawowej umiejętności ataku, jeśli [WindBladeIshmael] na sobie wynosi co najmniej 15, aktywuje się ‘Wyrównanie szans - Lśniący falisty płomień’ (1 raz na turę)</style>\n\nPo przegranym starciu umiejętności obronnej, jeśli [Agility] wynosi co najmniej 3: do końca tej umiejętności obrażenia nie wprawiają w stan przełamania, a po przyjęciu ciosu aktywuje się ‘Zmiażdżyć kości’ (2 razy na turę, nie dotyczy wymuszonego przełamania)
175. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 조건 만족 시 추가 스킬 발동
   źródło: Passives.json :: dataList[id=1081513].summary
   (powtórzenie elementu 167 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Pride) — nazwa] 베고, 죽일 뿐
   źródło: Passives.json :: dataList[id=1081521].name
   limit: do 40 znaków
   EN: Cut Down What Must Be Felled
   PL: Tylko ciąć i zabijać
177. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Pride) — opis] 속도가 가장 빠른 아군 1명이 가하는 참격 스킬 피해량 +10%\n- 해당 아군에게 [Agility]이 있으면, 대신 참격 스킬 피해량 +15%
   źródło: Passives.json :: dataList[id=1081521].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: 1 ally with the fastest Speed deals +10% damage using Slash Skills\n- If the said ally has [Agility], deal +15% damage using Slash Skills instead
   PL: Obrażenia od umiejętności typu Cięcie zadawane przez 1 sojusznika o najwyższej szybkości +10%\n- Jeśli ten sojusznik ma efekt [Agility], obrażenia od umiejętności typu Cięcie +15% zamiast tego
178. [Kwestia głosowa [get_10815_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=get_10815_1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Kwestia głosowa [get_10815_1] (Identity Acquisition)] 집단적으로 발생한 뒤틀림은 공통된… 공통된…\n씁… 분명 매뉴얼에서 본 내용이었는데… 공통된… 아… 까먹었다.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=get_10815_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A mass outbreak of Distortion shares a common"... uh, common...\nTsk. I know I read this part in the manual. Common... Ah... It's gone—I can't remember.
   PL: “Zniekształcenia występujące masowo mają wspólne…” wspólne…\nTsk… Na pewno widziałam to w instrukcji… Wspólne… Ach… Zapomniałam.
180. [Kwestia głosowa [lobby_morning_10815_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_morning_10815_1].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Kwestia głosowa [lobby_morning_10815_1] (Morning Greeting)] …아직도 이리 늦은 시간까지 뒤척이다 나오는 게 익숙치가 않네요. 검계로 살아갈 땐, 새벽부터 그저 발길 닿는 대로 길을 나섰지만…\n이곳 LCD에선 그리 일찍 걸음하면 부담스러워하는 선배분이 계셔서 되도록 정시에 맞춰 출근하고 있거든요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_morning_10815_1].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... I still can't get used to waking at an hour this late, after idling in bed through the early hours of the day. Back during my life in the Blade Lineage, I would rise before daybreak and set out as my feet would carry me.\nHere in the LCD, though, one of my seniors seems averse to the idea of getting to work so early in the morning—so I make sure to report in right on the dot.
   PL: …Wciąż nie przywykłam, że wstaję o tak późnej porze, przewróciwszy się wpierw z boku na bok. Gdy żyłam w Rodzie Ostrza, od świtu ruszałam, dokąd nogi poniosą…\nTu, w LCD, jest jednak starsza koleżanka, której takie wczesne przychodzenie ciąży, więc staram się zjawiać w pracy punktualnie.
182. [Kwestia głosowa [lobby_noon_10815_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_noon_10815_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Kwestia głosowa [lobby_noon_10815_1] (Afternoon Greeting)] 필요 이상의 과식은 몸을 둔하게 만들기에 주의하고 있지만… 선배 분들이 권하는 다과를 매번 물리는 건 쉬운 일이 아니라서요.\n…무엇보다 이리 달고 맛난 것은 고향에서 한번도 먹어볼 기회가 없었으니, 차마 입에서 거절의 말이 나오질 않네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_noon_10815_1].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I know well enough that excess food dulls the body, so I always try to watch what I'm eating... But it seems rather inappropriate to refuse every sweet treat my seniors offer me.\n... Besides, I've never had the chance to taste anything so sweet and scrumptious back home. That's another reason that it's not easy for me to say "No, thank you."
   PL: Uważam, bo nadmierne objadanie się czyni ciało ociężałym… ale nie tak łatwo za każdym razem odmawiać poczęstunku, którym częstują starsi koledzy.\n…A przede wszystkim w rodzinnych stronach nigdy nie miałam okazji skosztować czegoś tak słodkiego i smacznego, więc słowa odmowy nie chcą mi przejść przez usta.
184. [Kwestia głosowa [lobby_night_10815_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_night_10815_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Kwestia głosowa [lobby_night_10815_1] (Evening Greeting)] 아… 일이 남은 건 아니고요. 새로운 걸 배운 탓인지 좀처럼 잠이 오질 않아, 배운 것을 되짚고 있었어요.\n칼로 베어 길을 뚫는 살수의 방식은 이 회사의 방침과는 너무도 다르니… 짧지 않은 배움이 될 것 같네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=lobby_night_10815_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh... No, I'm done with work. I was simply committing what I'd learned today to memory—learning something new tends to keep me awake at night.\nThe way of a Salsu, who carves out the path forward by the force of one's blade, is nothing like this company's directive... I suspect the forthcoming lessons won't be easy to digest for me.
   PL: Ach… Nie, pracy nie zostało. Może przez to, że uczę się nowych rzeczy, sen nie przychodzi, więc powtarzałam to, czego się nauczyłam.\nDroga zabójczyni, która mieczem toruje sobie ścieżkę, tak bardzo różni się od zasad tej firmy… Nauka chyba nie będzie krótka.
186. [Kwestia głosowa [smalltalk_10815_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Kwestia głosowa [smalltalk_10815_1] (Chatter #1)] 우두는… 여전히 마음이 맑아지지 않았어요. 검계에 대한 이야기도, S사에 대한 이야기도… 여전히 미루고 있을 뿐이죠.\n언제쯤 그 병세가 나아질지는 모르겠지만… 마음을 정하실 때까진 곁에 남아 보필해야죠. 그 뒤에는… 모르겠지만.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_1].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My mentor's mind... is yet to regain its former tranquility. I've much to discuss with him regarding the Blade Lineage and S Corp., but he doesn't seem eager to broach the subject, so I have no choice but to wait indefinitely for his recovery. Until then, I'll do what I must, remaining by his side to offer him what assistance I can. As for what comes after... that's another mystery.
   PL: Umysł Przywódcy… wciąż się nie rozjaśnił. Rozmowę o Rodzie Ostrza i o S Corp.… nadal tylko odkłada.\nNie wiem, kiedy mu się poprawi… ale póki nie podejmie decyzji, trzeba trwać przy nim i go wspierać. A potem… nie wiem.
188. [Kwestia głosowa [smalltalk_10815_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_2].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Kwestia głosowa [smalltalk_10815_2] (Chatter #2)] 익숙함이란 게 참 무섭더라고요. 이토록 따스한 처소에 머물며, 친절한 선배 분들과 매일을 지내다 보면… S사로 돌아가야 한다는 다짐마저 조금씩 옅어지지 뭐예요.\n이럴 때일 수록 더더욱… 잊지 않으려 애써야겠죠. S사를 나올 때 품었던, 저의 뜻을.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_2].dlg
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resting in warm quarters surrounded by kind and caring seniors... It's a frightening amazement how fast complacency sets in. I'd thought my resolve to return to S Corp. was unshakable, but even that rock-ribbed determination seems to falter as I spend more days in comfort.\nIn times like this, I must remind myself... not to forget. To try all the harder to hold onto the purpose I carried in my heart when I left S Corp.
   PL: Przyzwyczajenie to straszna rzecz. Gdy mieszka się w tak ciepłym kącie i co dzień przebywa wśród życzliwych starszych kolegów… nawet postanowienie, by wrócić do S Corp., powoli blednie.\nTym bardziej w takich chwilach… muszę starać się nie zapomnieć. O zamiarze, z którym opuszczałam S Corp.
190. [Kwestia głosowa [smalltalk_10815_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_3].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Kwestia głosowa [smalltalk_10815_3] (Chatter #3)] 그저 칼을 휘두르는 것만이 전부였던 자들은 우두 곁을 떠났고, S사로 돌아가고자 뜻을 품었던 자들은 우두의 검에 베여 목숨을 잃었어요.\n그러니… 지금 검계라는 이름을 마땅히 댈 수 있는 자는 저 하나 뿐이겠네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_3].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Those who sought only the liberty to brandish their swords with abandon have deserted us, while those who shared with us the commitment to someday return to S Corp. had their lives cut short by none other than the sword of their very own mentor.\nOnly I alone... remain unashamed to use the name "Blade Lineage."
   PL: Ci, dla których liczyło się tylko wywijanie mieczem, odeszli od Przywódcy, a ci, którzy chcieli wrócić do S Corp., zginęli od jego miecza.\nZatem… dziś tylko ja jedna mogę z czystym sumieniem nazywać się Rodem Ostrza.
192. [Kwestia głosowa [smalltalk_10815_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_4].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Kwestia głosowa [smalltalk_10815_4] (Post-Uptie Chat 1)] 현상풀이팀에서 내어준 의수만으로도 과분했는데, 이런 훌륭한 검까지 선물받고… 의탁하고 있는 처지에 이만한 대접을 받을 거라곤 상상도 못해봤어요.\n받은만큼… 아니, 그 배는 열심히 해야죠. …받은 은혜를 가벼이 여기는 사람이 되고 싶진 않거든요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_4].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: These prosthetic arms the Phenomena Deciphering Team provided me were already more than what I could have asked for, and now they've even gifted me such a fine sword... I never thought I'd be shown such generosity when I'm already relying on their hospitality.\nI intend to make myself useful and earn everything they've given me—and more. I refuse to be the sort of person who takes kindness for granted.
   PL: Już ręce-protezy od Zespołu Rozszyfrowywania Zjawisk były ponad miarę, a teraz dostałam jeszcze taki wspaniały miecz… Nie wyobrażałam sobie, że ktoś zdany na cudzą gościnę zazna takich względów.\nTrzeba się starać tyle, ile dostałam… nie, dwa razy tyle. …Nie chcę być kimś, kto lekce sobie waży doznane dobro.
194. [Kwestia głosowa [smalltalk_10815_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_5].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Kwestia głosowa [smalltalk_10815_5] (Post-Uptie Chat 2)] 저는 선배 분들처럼 강하지도 않고, 아씨처럼 뛰어난 직관과 지성을 가진 것도 아니라서요.\n살수본위. 살아왔던 궤적대로 검을 휘둘러, 베어야 할 것을 베고, 죽여야 할 것을 죽일 뿐이죠. 그게 사람이든, 뒤틀림이든.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=smalltalk_10815_5].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My battle prowess falls short of that of my seniors, nor am I as perceptive or intelligent as the Lady Team Leader.\nI draw the arc of my blade along the trajectory of my life, I cut down what must be felled, and spill the lifeblood of that which must be killed—human and Distortion alike. For no other reason than that this is how a Salsu must carry herself.
   PL: Nie jestem tak silna jak starsi koledzy ani nie mam tak znakomitej intuicji i rozumu jak panna Moses.\nZasada zabójczyni. Wywijam mieczem po torze, którym szło moje życie, ścinam, co ściąć należy, i zabijam, kogo zabić należy. Czy to człowiek, czy Zniekształcenie.
196. [Kwestia głosowa [gacksung_10815_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=gacksung_10815_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Kwestia głosowa [gacksung_10815_1] (Uptying)] 바람에 닳고, 비에 씻겨도 검결은 흐려지지 않았으니. 본위대로 맡은 바를 다할 뿐.\n후우… LCD부서 현장추리팀 소속 이스마엘. 의뢰하신 바에 따라 뒤틀림 포획 시작하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=gacksung_10815_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The winds may wear me down, and the rains may weather me hollow, but the edge of my blade shall never dull. Therefore, I will take up my burden as I am bidden to carry myself.\n*exhale* LCD On-site Investigative Reasoning Team Ishmael—now commencing Distortion capture as directed.
   PL: Choć ścierał je wiatr i obmywał deszcz, nie stępił się sens ostrza. Wypełnię więc powierzone zadanie wedle zasady.\nFuu… Ishmael z Zespołu Dedukcji Terenowej działu LCD. Zgodnie ze zleceniem rozpoczynam chwytanie Zniekształcenia.
198. [Kwestia głosowa [neglect_10815_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=neglect_10815_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Kwestia głosowa [neglect_10815_1] (Idle)] 조금 멀리서 말해주시겠어요? 여러 사람이 모니터 앞에 모여 웅성거리는 건 금지사항이라고 들어서요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=neglect_10815_1].dlg
   limit: do 220 znaków
   EN: Would you mind keeping a little distance when you speak? I was told that pacing about distractedly and crowding around the monitor in confusion are strictly forbidden.
   PL: Czy mógłby pan mówić z nieco większej odległości? Słyszałam, że tłoczenie się w kilka osób przed monitorem i gwar są zabronione.
200. [Kwestia głosowa [formation_10815_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=formation_10815_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Kwestia głosowa [formation_10815_1] (Deployment)] …벌써요? 아, 매뉴얼을 좀 더 꼼꼼히 읽고 가야… 아, 네!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=formation_10815_1].dlg
   limit: do 120 znaków
   EN: ... We're leaving already? Oh, but I haven't finished perusing the manual—Ah, coming!
   PL: …Już? Ach, powinnam dokładniej przeczytać instrukcję… Ach, już idę!
202. [Kwestia głosowa [battleentry_10815_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battleentry_10815_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Kwestia głosowa [battleentry_10815_1] (Stage Entry)] 후우… 등롱을 밝혀 앞길을 열어라.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battleentry_10815_1].dlg
   limit: do 120 znaków
   EN: *exhale* Light the lantern and open the path ahead.
   PL: Fuu… Zapalcie latarnię i otwórzcie drogę przed nami.
204. [Kwestia głosowa [battle_select_10815_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_select_10815_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Kwestia głosowa [battle_select_10815_1] (Viewed in Battle)] …이 주변은 귀하에겐 해가 될 수 있으니, 물러나시길.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_select_10815_1].dlg
   limit: do 120 znaków
   EN: ... Step back, please. You are inviting undue danger by coming close.
   PL: …Tu może być dla waści niebezpiecznie, proszę się cofnąć.
206. [Kwestia głosowa [battle_endcommand_10815_1] — sytuacja] 공격시작
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_endcommand_10815_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
207. [Kwestia głosowa [battle_endcommand_10815_1] (Commencing Attack)] 발검, 처단!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_endcommand_10815_1].dlg
   limit: do 120 znaków
   EN: Draw the sword... and fell!
   PL: Dobyć miecza, ściąć!
208. [Kwestia głosowa [battle_enemy_break_10815_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_enemy_break_10815_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Kwestia głosowa [battle_enemy_break_10815_1] (Enemy Stagger)] 단수가 이어졌다면…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_enemy_break_10815_1].dlg
   limit: do 120 znaków
   EN: When a foe's points of liberty are all chained...
   PL: Gdy zostaje ostatni oddech…
210. [Kwestia głosowa [battle_break_10815_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_break_10815_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Kwestia głosowa [battle_break_10815_1] (Staggered)] 물러날 때일지도…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_break_10815_1].dlg
   limit: do 120 znaków
   EN: This may be the time to fall back...
   PL: Może pora się wycofać…
212. [Kwestia głosowa [battle_kill_10815_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_kill_10815_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Kwestia głosowa [battle_kill_10815_1] (Enemy Killed)] 몰아떨굴 수밖에!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_kill_10815_1].dlg
   limit: do 120 znaków
   EN: Trap the stones and capture them all!
   PL: Trzeba je wyłapać do ostatniego!
214. [Kwestia głosowa [battle_dead_10815_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_dead_10815_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Kwestia głosowa [battle_dead_10815_1] (Death)] 올곧게… 검을 뻗었으니… 그것으로 충분…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_dead_10815_1].dlg
   limit: do 120 znaków
   EN: Straight and true... was my blade. That alone... is enough.
   PL: Prosto… pchnęłam mieczem… to wystarczy…
216. [Kwestia głosowa [choice_success_p_10815_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=choice_success_p_10815_2].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Kwestia głosowa [choice_success_p_10815_2] (Check Passed)] 선배 분들이 잘 가르쳐주신 덕이죠.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=choice_success_p_10815_2].dlg
   limit: do 120 znaków
   EN: It's all thanks to your teachings, seniors.
   PL: To dzięki temu, że starsi koledzy dobrze mnie uczyli.
218. [Kwestia głosowa [choice_fail_n_10815_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=choice_fail_n_10815_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Kwestia głosowa [choice_fail_n_10815_1] (Check Failed)] 아직 배움이 미진하여…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=choice_fail_n_10815_1].dlg
   limit: do 120 znaków
   EN: I still have much to learn...
   PL: Wciąż za mało się nauczyłam…
220. [Kwestia głosowa [battle_clear_10815_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_clear_10815_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Kwestia głosowa [battle_clear_10815_1] (Victory Cry)] 제압 완료. 이걸로 의뢰는 달성했지만, 어찌하여 저런 모습으로 뒤틀렸는지는 영영 알지 못하게 되었네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_clear_10815_1].dlg
   limit: do 180 znaków
   EN: Suppression complete. This should fulfill the terms of the contract, but now we will never know how that soul Distorted into such a form.
   PL: Obezwładnienie zakończone. Zlecenie tym samym wykonane, ale już nigdy się nie dowiemy, czemu przybrało taką zniekształconą postać.
222. [Kwestia głosowa [battle_clear_ex_10815_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_clear_ex_10815_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Kwestia głosowa [battle_clear_ex_10815_1] (Extra Conditions Fulfilled)] …돌아오고 있어요. 뒤틀림에서 다시 사람의 형상으로. 살수의 방식으로는 절대 도달하지 못했을 결과일 테죠.\n…이젠 좀 알 것 같네요. S사로 떠나기 전까지 제가 현장추리팀에서 무엇을 배워가면 좋을지.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_clear_ex_10815_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... They're coming back. Back from the Distorted form to that of a human. The way of a Salsu would never have achieved this outcome.\nI finally understand what I must learn here in the OSIR Team before I depart for S Corp.
   PL: …Wraca. Ze Zniekształcenia znów do ludzkiej postaci. Drogą zabójczyni nigdy bym tego nie osiągnęła.\n…Teraz chyba już rozumiem. Czego powinnam nauczyć się w Zespole Dedukcji Terenowej, zanim wyruszę do S Corp.
224. [Kwestia głosowa [battle_defeat_10815_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_defeat_10815_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Kwestia głosowa [battle_defeat_10815_1] (Defeat Wail)] 궁지에 몰린 절명의 형세. 상응하는 대책을 세우지 않으면… 아. 시말서요?\n아뇨. 쓰기 싫은 게 아니라, 제가 시말서는 한 번도 써본 적이 없어서… 아… 네. 양식만 알려주시면 바로 제출하겠습니다…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_LCD_10815.json :: dataList[id=battle_defeat_10815_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Our stones on the board are driven to fatal positions, cornered on every side. We ought to devise a proper strategem to counter this... Oh. A Letter of Explanation and Apology? Oh, no, I'll write it, but it's just that... I... I've never had to write one before... Um, all right. I'll submit it at once if you give me the format.
   PL: Kamienie przyparte do muru, układ bez wyjścia. Jeśli nie znajdziemy odpowiedniego ruchu… Ach. Notatka wyjaśniająca?\nNie, nie chodzi o to, że nie chcę jej pisać, tylko że nigdy żadnej nie pisałam… Ach… tak. Jeśli tylko poda mi pan wzór, zaraz ją złożę…

## [000] Haute Couture:: Boutique du Rouge — Ishmael — 오트쿠튀르:: 르루주 부티크
- ID Tożsamości: `10816` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 85 · szybkość: 2–5 / 2–5 / 4–6 / 4–6
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Bleed, Charge

226. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르루주 부티크
   źródło: Personalities.json :: dataList[id=10816].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nBoutique du Rouge
   PL: Haute Couture::\nBoutique du Rouge
227. [Karta Tożsamości — nazwa] 이스마엘
   źródło: Personalities.json :: dataList[id=10816].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Karta Tożsamości — nazwa z tytułem] 이스마엘
   źródło: Personalities.json :: dataList[id=10816].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Karta Tożsamości — opis] 이스마엘의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10816].desc
   limit: do 120 znaków
   EN: Ishmael's 16th Identity
   PL: Szesnasta Tożsamość Ishmael
230. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 아아 당신한테는 들리지 않나보죠?
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=1].name ; dataList[id=1081601].levelList[level=2].name ; dataList[id=1081601].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 3 · monety: 2 (+4)
   limit: do 50 znaków
   EN: Ahh... You Can't Hear It, Can You?
   PL: Ach… ty tego nie słyszysz, prawda?
231. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 현재 체력이 80% 이상이면, [ChargeRougeAlly] 횟수 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [WhenUse] At 80%+ HP, gain +3 [ChargeRougeAlly] Count
   PL: [WhenUse] Jeśli własne HP wynosi co najmniej 80%, zyskuje: [ChargeRougeAlly] (licznik +3)
232. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +2 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +2)
233. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
234. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">자신의 [ChargeRougeAlly]이 2 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 현재 체력이 80% 이상이면, [ChargeRougeAlly] 횟수 3 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">At 2+ [ChargeRougeAlly], Coin Power +1</style>\n[WhenUse] At 80%+ HP, gain +3 [ChargeRougeAlly] Count
   PL: <style="highlight">Jeśli [ChargeRougeAlly] co najmniej 2: moc monety +1</style>\n[WhenUse] Przy HP co najmniej 80% zyskuje: [ChargeRougeAlly] (licznik +3)
235. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +<style="highlight">3</style> [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +<style="highlight">3</style>)
236. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 자신의 [ChargeRougeAlly]이 2 이상이면, 코인 위력 +1\n[WhenUse] 자신의 현재 체력이 80% 이상이면, [ChargeRougeAlly] 횟수 <style="highlight">5</style> 얻음\n<style="highlight">[WhenUse] 대상의 [Laceration] 3당 합 위력 +1 (최대 2)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [Laceration]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: At 2+ [ChargeRougeAlly], Coin Power +1\n[WhenUse] At 80%+ HP, gain +<style="highlight">5</style> [ChargeRougeAlly] Count\n<style="highlight">[WhenUse] Clash Power +1 for every 3 [Laceration] on target (max 2)</style>
   PL: Jeśli [ChargeRougeAlly] co najmniej 2: moc monety +1\n[WhenUse] Przy HP co najmniej 80% zyskuje: [ChargeRougeAlly] (licznik +<style="highlight">5</style>)\n<style="highlight">[WhenUse] Co 3 [Laceration] celu: siła starcia +1 (maks. 2)</style>
237. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +3 [ChargeRougeAlly] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +3)<style="highlight"></style>
238. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 목소리가 들리지 않았다해서 부재했던것이 아니었음을!
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].name ; dataList[id=1081602].levelList[level=2].name ; dataList[id=1081602].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 4 · monety: 2 (+6)
   limit: do 90 znaków
   EN: Indeed, the Silence of the Voice Did Not Signify Its Absence!
   PL: Milczenie głosu nie oznaczało przecież jego nieobecności!
239. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1081602].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1081602].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] 자신에게 [RougeIshmaelEclose]이 있으면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1081602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RougeIshmaelEclose]
   znaczenie tagów: [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: If this unit has [RougeIshmaelEclose], Reuse this Coin once (once per Skill)
   PL: Jeśli ma efekt [RougeIshmaelEclose], ponownie używa tej monety 1 raz (1 raz na umiejętność)
242. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1081602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1081602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
243. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 최대 체력의 ([ChargeRougeAlly] 위력 x 2)%만큼 체력 회복 (최대 10%)
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [ReUseOnSucceedAttack] Heal ([ChargeRougeAlly] Potency x 2)% HP (max 10%)
   PL: [ReUseOnSucceedAttack] Odzyskuje HP równe ([ChargeRougeAlly] x 2)% maks. HP (maks. 10%)
244. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">자신의 [ChargeRougeAlly] 2당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 최대 체력의 3 x (10 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 10으로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 10 소모하여 코인 위력 +1\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[BeforeAttack] 자신에게 [RougeIshmaelEclose]이 있으면, 피해량 +20%\n- [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모 후 발동</style>
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=2].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [Laceration], [BeforeAttack], [RougeIshmaelEclose]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: <style="highlight">Final Power +1 for every 2 [ChargeRougeAlly] (max 2)\n[WhenUse] At fewer than 10 [ChargeRougeAlly] Count, consume 3(10 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 10\n[WhenUse] Consume 10 [ChargeRougeAlly] Count to gain Coin Power +1\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[BeforeAttack] If this unit has [RougeIshmaelEclose], deal +20% damage\n- If this unit does not have [RougeIshmaelEclose], consume 20% HP on self to activate the above effect</style>
   PL: <style="highlight">Za każde 2 punkty efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli własny licznik efektu [ChargeRougeAlly] jest poniżej 10, zużywa HP równe 3 x (10 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 10\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 10), moc monety +1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[BeforeAttack] Jeśli ma efekt [RougeIshmaelEclose]: obrażenia +20%\n- Bez efektu [RougeIshmaelEclose]: przed aktywacją zużywa HP równe 20% maks. HP</style>
245. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +<style="highlight">4</style>)
246. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신의 [ChargeRougeAlly]이 3 이상이면, 다음 턴에 [ScarletTakeDamageUp] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: <style="highlight">[OnSucceedAttack] At 3+ [ChargeRougeAlly], inflict 1 [ScarletTakeDamageUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli [ChargeRougeAlly] na sobie wynosi co najmniej 3, nakłada na następną turę: [ScarletTakeDamageUp] 1 (1 raz na turę)</style>
247. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] 최대 체력의 ([ChargeRougeAlly] 위력 x <style="highlight">3</style>)%만큼 체력 회복 (최대 <style="highlight">15%</style>)
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=2].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [ReUseOnSucceedAttack] Heal ([ChargeRougeAlly] Potency x <style="highlight">3</style>)% HP (max <style="highlight">15</style>%)
   PL: [ReUseOnSucceedAttack] Odzyskuje HP równe ([ChargeRougeAlly] x <style="highlight">3</style>)% maks. HP (maks. <style="highlight">15%</style>)
248. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 자신의 [ChargeRougeAlly] 2당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 최대 체력의 3 x (10 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 10으로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 10 소모하여 코인 위력 +1\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[BeforeAttack] 자신에게 [RougeIshmaelEclose]이 있으면, 피해량 +<style="highlight">40%</style>\n- [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모 후 발동
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [Laceration], [BeforeAttack], [RougeIshmaelEclose]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: Final Power +1 for every 2 [ChargeRougeAlly] (max 2)\n[WhenUse] At fewer than 10 [ChargeRougeAlly] Count, consume 3(10 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 10\n[WhenUse] Consume 10 [ChargeRougeAlly] Count to gain Coin Power +1\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[BeforeAttack] If this unit has [RougeIshmaelEclose], deal +<style="highlight">40</style>% damage\n- If this unit does not have [RougeIshmaelEclose], consume 20% HP on self to activate the above effect
   PL: Za każde 2 punkty efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli własny licznik efektu [ChargeRougeAlly] jest poniżej 10, zużywa HP równe 3 x (10 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 10\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 10), moc monety +1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[BeforeAttack] Jeśli ma efekt [RougeIshmaelEclose]: obrażenia +<style="highlight">40%</style>\n- Bez efektu [RougeIshmaelEclose]: przed aktywacją zużywa HP równe 20% maks. HP
249. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 4 증가<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +4 [ChargeRougeAlly] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +4)<style="highlight"></style>
250. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly]이 <style="highlight">2</style> 이상이면, 다음 턴에 [ScarletTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] At <style="highlight">2</style>+ [ChargeRougeAlly], inflict 1 [ScarletTakeDamageUp] next turn (once per turn)
   PL: [OnSucceedAttack] Jeśli [ChargeRougeAlly] na sobie wynosi co najmniej <style="highlight">2</style>, nakłada na następną turę: [ScarletTakeDamageUp] 1 (1 raz na turę)
251. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] 최대 체력의 ([ChargeRougeAlly] 위력 x 3)%만큼 체력 회복 (최대 15%)<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081602].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [ReUseOnSucceedAttack] Heal ([ChargeRougeAlly] Potency x 3)% HP (max 15%)<style="highlight"></style>
   PL: [ReUseOnSucceedAttack] Odzyskuje HP równe ([ChargeRougeAlly] x 3)% maks. HP (maks. 15%)<style="highlight"></style>
252. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 긁어내고, 뜯어내고, 못 박으라!
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].name ; dataList[id=1081603].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 5 · monety: 3 (+3)
   limit: do 60 znaków
   EN: Scrape It Out, Rip It Off, and Nail It Down!
   PL: Zeskrob, zedrzyj i przybij!
253. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 자신의 [ChargeRougeAlly] 1당 피해량 +5% (최대 25%)\n[StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이거나 자신에게 [RougeIshmaelEclose]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 15 미만이면, 최대 체력의 3 x (15 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 15로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 15 소모하여 코인 위력 +3\n[WhenUse] 대상의 [Laceration] 6당 코인 위력 +1 (최대 2)\n[BeforeAttack] 자신에게 [RougeIshmaelEclose]이 있으면, 피해량 +40%\n- [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모 후 발동
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [StartBattle], [RougeIshmaelEclose], [SuperCoin], [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeIshmaelEclose] = 새단장 / Full Makeover; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Deal +5% damage for every [ChargeRougeAlly] (max 25%)\n[StartBattle] At lower than 50% HP, or if this unit has [RougeIshmaelEclose], convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] At fewer than 15 [ChargeRougeAlly] Count, consume 3(15 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 15\n[WhenUse] Consume 15 [ChargeRougeAlly] Count to gain Coin Power +3\n[WhenUse] Coin Power +1 for every 6 [Laceration] on target (max 2)\n[BeforeAttack] If this unit has [RougeIshmaelEclose], deal +40% damage\n- If this unit does not have [RougeIshmaelEclose], consume 20% HP on self to activate the above effect
   PL: Obrażenia +5% za każdy punkt efektu [ChargeRougeAlly] na sobie (maks. 25%)\n[StartBattle] Jeśli własne HP jest poniżej 50% maks. HP lub ma efekt [RougeIshmaelEclose], wszystkie monety tej umiejętności zmieniają się w [SuperCoin]\n[WhenUse] Jeśli własny licznik efektu [ChargeRougeAlly] jest poniżej 15, zużywa HP równe 3 x (15 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 15\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 15), moc monety +3\n[WhenUse] Za każde 6 punktów efektu [Laceration] celu: moc monety +1 (maks. 2)\n[BeforeAttack] Jeśli ma efekt [RougeIshmaelEclose]: obrażenia +40%\n- Bez efektu [RougeIshmaelEclose]: przed aktywacją zużywa HP równe 20% maks. HP
254. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1081603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] 자신에게 [RougeIshmaelEclose]이 있으면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1081603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [ChargeRougeAlly] 위력 x 10)% 만큼 색욕 피해 (최대 30%)
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1081603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Deal Lust damage equal to ([ChargeRougeAlly] Potency on self x 10)% of this Coin's final damage (max 30%)
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Żądzy równe ([ChargeRougeAlly] na sobie x 10)% końcowych obrażeń tej monety (maks. 30%)
258. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [ReUseOnSucceedAttack] 최대 체력의 ([ChargeRougeAlly] 위력 x 4)%만큼 체력 회복 (최대 20%)
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1081603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [ReUseOnSucceedAttack] Heal ([ChargeRougeAlly] Potency x 4)% HP (max 20%)
   PL: [ReUseOnSucceedAttack] Odzyskuje HP równe ([ChargeRougeAlly] x 4)% maks. HP (maks. 20%)
259. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 [ChargeRougeAlly] 1당 피해량 +<style="highlight">10%</style> (최대 <style="highlight">50%</style>)\n[StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이거나 자신에게 [RougeIshmaelEclose]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 15 미만이면, 최대 체력의 3 x (15 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 15로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 15 소모하여 코인 위력 +3\n[WhenUse] 대상의 [Laceration] 6당 코인 위력 +1 (최대 2)\n[BeforeAttack] 자신에게 [RougeIshmaelEclose]이 있으면, 피해량 +40%\n- [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모 후 발동
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=4].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [StartBattle], [RougeIshmaelEclose], [SuperCoin], [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeIshmaelEclose] = 새단장 / Full Makeover; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Deal +<style="highlight">10</style>% damage for every [ChargeRougeAlly] on self (max <style="highlight">50</style>%)\n[StartBattle] At lower than 50% HP, or if this unit has [RougeIshmaelEclose], convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] At fewer than 15 [ChargeRougeAlly] Count, consume 3(15 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 15\n[WhenUse] Consume 15 [ChargeRougeAlly] Count to gain Coin Power +3\n[WhenUse] Coin Power +1 for every 6 [Laceration] on target (max 2)\n[BeforeAttack] If this unit has [RougeIshmaelEclose], deal +40% damage\n- If this unit does not have [RougeIshmaelEclose], consume 20% HP on self to activate the above effect
   PL: Obrażenia +<style="highlight">10%</style> za każdy punkt efektu [ChargeRougeAlly] na sobie (maks. <style="highlight">50%</style>)\n[StartBattle] Jeśli własne HP jest poniżej 50% maks. HP lub ma efekt [RougeIshmaelEclose], wszystkie monety tej umiejętności zmieniają się w [SuperCoin]\n[WhenUse] Jeśli własny licznik efektu [ChargeRougeAlly] jest poniżej 15, zużywa HP równe 3 x (15 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 15\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 15), moc monety +3\n[WhenUse] Za każde 6 punktów efektu [Laceration] celu: moc monety +1 (maks. 2)\n[BeforeAttack] Jeśli ma efekt [RougeIshmaelEclose]: obrażenia +40%\n- Bez efektu [RougeIshmaelEclose]: przed aktywacją zużywa HP równe 20% maks. HP
260. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">4</style> 부여
   źródło: Skills_personality-08.json :: dataList[id=1081603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">4</style>
261. [Obrona (ulepszenia 1,4) — nazwa] 역시.. 이 세상에 의미는 있던 거죠?
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=1].name ; dataList[id=1081604].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+5)
   limit: do 80 znaków
   EN: Of Course... There was Meaning to this World After All
   PL: Jednak… ten świat miał sens, prawda?
262. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] 자신의 현재 체력이 최대 체력의 10% 이하면, [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n[StartBattle] 자신에게 [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모하고 다음 턴에 이 슬롯의 [Aggro] 10 증가 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [RougeIshmaelCocoon], [RougeIshmaelEclose], [Aggro]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeIshmaelCocoon] = 탈의실 / Changing Room; [RougeIshmaelEclose] = 새단장 / Full Makeover; [Aggro] = 도발치 / Aggro
   EN: [DuelCounter]\n[StartBattle] At 10% or lower HP, gain 2 [RougeIshmaelCocoon] and enter [RougeIshmaelCocoon] (once per Encounter)\n[StartBattle] If this unit does not have [RougeIshmaelEclose], consume 20% HP on self and gain +10 [Aggro] to this Skill Slot next turn (once per turn)
   PL: [DuelCounter]\n[StartBattle] Jeśli własne HP wynosi 10% maks. HP lub mniej, zyskuje: [RougeIshmaelCocoon] 2 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)\n[StartBattle] Bez efektu [RougeIshmaelEclose] zużywa HP równe 20% maks. HP, a w następnej turze [Aggro] tego slotu +10 (1 raz na turę)
263. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 4 증가
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +4 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +4)
264. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1081604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle] 자신의 현재 체력이 최대 체력의 10% 이하면, [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n[StartBattle] 자신에게 [RougeIshmaelEclose]이 없으면, 자신의 체력을 최대 체력의 20%만큼 소모하고 다음 턴에 이 슬롯의 [Aggro] 10 증가 (턴당 1회)\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 4당 피해량 +10% (최대 40%)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=4].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [RougeIshmaelCocoon], [RougeIshmaelEclose], [Aggro], [WhenUse], [ChargeRougeAlly], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeIshmaelCocoon] = 탈의실 / Changing Room; [RougeIshmaelEclose] = 새단장 / Full Makeover; [Aggro] = 도발치 / Aggro; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[StartBattle] At 10% or lower HP, gain 2 [RougeIshmaelCocoon] and enter [RougeIshmaelCocoon] (once per Encounter)\n[StartBattle] If this unit does not have [RougeIshmaelEclose], consume 20% HP on self and gain +10 [Aggro] to this Skill Slot next turn (once per turn)\n<style="highlight">[WhenUse] Final Power +1 for every 2 [ChargeRougeAlly] Potency (max 2)\n[WhenUse] Deal +10% damage for every 4 [Laceration] on target (max 40%)</style>
   PL: [DuelCounter]\n[StartBattle] Jeśli własne HP wynosi 10% maks. HP lub mniej, zyskuje: [RougeIshmaelCocoon] 2 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)\n[StartBattle] Bez efektu [RougeIshmaelEclose] zużywa HP równe 20% maks. HP, a w następnej turze [Aggro] tego slotu +10 (1 raz na turę)\n<style="highlight">[WhenUse] Za każde 2 punkty efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Za każde 4 punkty efektu [Laceration] celu: obrażenia +10% (maks. 40%)</style>
266. [Obrona (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신에게 [RougeIshmaelEclose]이 있으면, 최대 체력의 10%만큼 체력 회복 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081604].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [RougeIshmaelEclose]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: <style="highlight">[OnSucceedAttack] If this unit has [RougeIshmaelEclose], heal 10% HP (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [RougeIshmaelEclose], odzyskuje HP równe 10% maks. HP (1 raz na turę)</style>
267. [Obrona (ulepszenia 1,4) — nazwa] 목소리에 따라 기꺼이 나의 안으로
   źródło: Skills_personality-08.json :: dataList[id=1081605].levelList[level=1].name ; dataList[id=1081605].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: blok · moc bazowa: 6 · monety: 1 (+9)
   limit: do 70 znaków
   EN: As the Voice Says, I Gladly Withdraw into Myself
   PL: Jak każe głos, chętnie zamykam się w sobie
268. [Obrona (ulepszenie 1) — opis] [RougeIshmaelCocoon] 전용 스킬\n[CanDuelGuard]\n[StartBattle] 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 10 소모하여 다음 턴에 편성 순서가 가장 빠른 아군 2명에게 [ResultEnhancement] 1 부여 (턴당 1회)\n[StartBattle] 자신의 최대 체력의 50%만큼 체력 회복 (턴당 1회)\n[WinDuel] 자신의 [ChargeRougeAlly] 횟수 5 증가 (턴당 4회)
   źródło: Skills_personality-08.json :: dataList[id=1081605].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [RougeIshmaelCocoon], [CanDuelGuard], [StartBattle], [ChargeRougeAlly], [ResultEnhancement], [WinDuel]
   znaczenie tagów: [RougeIshmaelCocoon] = 탈의실 / Changing Room; [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeRougeAlly] = 맥동 / Pulsation; [ResultEnhancement] = 위력 증가 / Power Up; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [RougeIshmaelCocoon] exclusive Skill\n[CanDuelGuard]\n[StartBattle] At 10+ [ChargeRougeAlly] Count, consume 10 [ChargeRougeAlly] Count to apply 1 [ResultEnhancement] next turn to 2 allies with the earliest Deployment orders (once per turn)\n[StartBattle] Heal 50% HP (once per turn)\n[WinDuel] Gain +5 [ChargeRougeAlly] Count (4 times per turn)
   PL: Umiejętność tylko dla efektu [RougeIshmaelCocoon]\n[CanDuelGuard]\n[StartBattle] Jeśli własny licznik efektu [ChargeRougeAlly] wynosi co najmniej 10, zużywa 10, a w następnej turze nakłada na 2 sojuszników o najwcześniejszej pozycji w składzie: [ResultEnhancement] 1 (1 raz na turę)\n[StartBattle] Odzyskuje HP równe 50% maks. HP (1 raz na turę)\n[WinDuel] Zyskuje: [ChargeRougeAlly] (licznik +5) (4 razy na turę)
269. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-08.json :: dataList[id=1081605].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Obrona (ulepszenie 4) — opis] [RougeIshmaelCocoon] 전용 스킬\n[CanDuelGuard]\n[StartBattle] 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 10 소모하여 다음 턴에 편성 순서가 가장 빠른 아군 2명에게 [ResultEnhancement] 1 부여 (턴당 1회)\n<style="highlight">- 대상이 르루주 소속이면, 다음 턴에 자신의 [ChargeRougeAlly] 횟수가 5 증가하고, 대상에게 [AttackDmgUp] 1 추가 부여</style>\n[StartBattle] 자신의 최대 체력의 <style="highlight">100%</style>만큼 체력 회복 (턴당 1회)\n<style="highlight">[WinDuel] 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거 (턴당 1회)</style>\n[WinDuel] 자신의 [ChargeRougeAlly] 횟수 5 증가 (턴당 4회)
   źródło: Skills_personality-08.json :: dataList[id=1081605].levelList[level=4].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [RougeIshmaelCocoon], [CanDuelGuard], [StartBattle], [ChargeRougeAlly], [ResultEnhancement], [AttackDmgUp], [WinDuel]
   znaczenie tagów: [RougeIshmaelCocoon] = 탈의실 / Changing Room; [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeRougeAlly] = 맥동 / Pulsation; [ResultEnhancement] = 위력 증가 / Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [RougeIshmaelCocoon] exclusive Skill\n[CanDuelGuard]\n[StartBattle] At 10+ [ChargeRougeAlly] Count, consume 10 [ChargeRougeAlly] Count to apply 1 [ResultEnhancement] next turn to 2 allies with the earliest Deployment orders (once per turn)\n<style="highlight">- If the affected ally is a Rouge Identity, gain +5 [ChargeRougeAlly] Count next turn and additionally apply 1 [AttackDmgUp] on the said ally</style>\n[StartBattle] Heal <style="highlight">100</style>% HP (once per turn)\n<style="highlight">[WinDuel] Remove 1 random removable negative effect applied to self (once per turn)</style>\n[WinDuel] Gain +5 [ChargeRougeAlly] Count (4 times per turn)
   PL: Umiejętność tylko dla efektu [RougeIshmaelCocoon]\n[CanDuelGuard]\n[StartBattle] Jeśli własny licznik efektu [ChargeRougeAlly] wynosi co najmniej 10, zużywa 10, a w następnej turze nakłada na 2 sojuszników o najwcześniejszej pozycji w składzie: [ResultEnhancement] 1 (1 raz na turę)\n<style="highlight">- Jeśli cel należy do Le Rouge, w następnej turze własny licznik efektu [ChargeRougeAlly] +5, a cel dodatkowo zyskuje: [AttackDmgUp] 1</style>\n[StartBattle] Odzyskuje HP równe <style="highlight">100%</style> maks. HP (1 raz na turę)\n<style="highlight">[WinDuel] Usuwa 1 losowy, możliwy do usunięcia negatywny efekt nałożony na tę jednostkę (1 raz na turę)</style>\n[WinDuel] Zyskuje: [ChargeRougeAlly] (licznik +5) (4 razy na turę)
271. [Pasywka bojowa (od ulepszenia 1) — nazwa] 탈의실 속으로…
   źródło: Passives.json :: dataList[id=1081602].name
   limit: do 40 znaków
   EN: Into the Changing Room...
   PL: Do przymierzalni…
272. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [ChargeRougeAlly] 횟수 10을 소모할 때마다 [ChargeRougeAlly] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음\n(체력이 1인 경우, 기본 스킬 효과 중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n- 수비 스킬 효과로 [RougeIshmaelCocoon] 상태가 되었으면, 해당 효과는 이번 전투 동안 발동하지 않음\n\n[RougeIshmaelCocoon] 상태가 될 때 자신의 최대 체력만큼 보호막을 얻음\n- 이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음\n- [RougeIshmaelCocoon] 상태가 해제될 때 위 효과에서 얻은 보호막은 사라짐\n\n[RougeIshmaelCocoon] 상태일 때, ‘목소리에 따라 기꺼이 나의 안으로’만 사용 가능함 (E.G.O 스킬 사용 불가)\n\n턴 종료시 [RougeIshmaelCocoon]이 0이면, [RougeIshmaelCocoon] 상태가 해제 되며 [RougeIshmaelEclose] 상태가 되고, [ChargeRougeAlly] 횟수 5 얻음
   źródło: Passives.json :: dataList[id=1081602].desc
   limit: do 1500 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [RougeIshmaelCocoon], [RougeIshmaelEclose]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [RougeIshmaelCocoon] = 탈의실 / Changing Room; [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: Gain 1 [ChargeRougeAlly] for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1\n(At 1 HP, Base Skill effects that consume HP will be activated for free)\n\nIn this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)\n- If this unit entered [RougeIshmaelCocoon] state via its Defense Skill effects, the above effect will not trigger for the rest of the Encounter\n\nWhen entering [RougeIshmaelCocoon] state, gain Shield equal to this unit's max HP\n- Shield gained from this effect does not expire at Turn End\n- When [RougeIshmaelCocoon] state expires, Shield gained from the above effect expires\n\n- While in the [RougeIshmaelCocoon] state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills\n\nTurn End: At 0 [RougeIshmaelCocoon] Stack, leave [RougeIshmaelCocoon] state and enter [RougeIshmaelEclose] state; then, gain +5 [ChargeRougeAlly] Count
   PL: Za każde 10 punktów licznika efektu [ChargeRougeAlly] zużytych łącznie w walce zyskuje: [ChargeRougeAlly] 1\n\nSpadek HP wywołany przez efekty własnych podstawowych umiejętności nie powoduje przełamania i nie obniża HP poniżej 1\n(przy HP równym 1 nadal działają efekty podstawowych umiejętności uruchamiane przez zużycie HP)\n\nObrażenia, które w tej walce obniżyłyby HP do 0, nie są przyjmowane; jednostka natychmiast zyskuje: [RougeIshmaelCocoon] 2 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)\n- Jeśli stan [RougeIshmaelCocoon] wywołała umiejętność obronna, ten efekt nie działa w tej walce\n\nPrzechodząc w stan [RougeIshmaelCocoon], zyskuje Tarczę równą maks. HP\n- Tarcza z tego efektu nie znika na koniec tury\n- Po wyjściu ze stanu [RougeIshmaelCocoon] Tarcza z powyższego efektu znika\n\nW stanie [RougeIshmaelCocoon] można użyć tylko ‘Jak każe głos, chętnie zamykam się w sobie’ (umiejętności E.G.O niedostępne)\n\nJeśli na koniec tury [RougeIshmaelCocoon] wynosi 0, stan [RougeIshmaelCocoon] mija, jednostka przechodzi w stan [RougeIshmaelEclose] i zyskuje: [ChargeRougeAlly] (licznik +5)
273. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] 옷을 갈아입을 거에요. 더 나다운 모습으로!
   źródło: Passives.json :: dataList[id=1081602].flavor
   limit: do 120 znaków
   EN: I'm going to get myself a makeover! So I can get nearer to my true self!
   PL: Przebiorę się. W coś, w czym będę bardziej sobą!
274. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Wrath, posiadane 1× Lust, posiadane 2× Envy) — nazwa] 변화의 요람
   źródło: Passives.json :: dataList[id=1081601].name
   limit: do 40 znaków
   EN: Cradle of Change
   PL: Kolebka przemiany
275. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Wrath, posiadane 1× Lust, posiadane 2× Envy) — opis] 기본 스킬 사용 시 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 합 위력 +2\n\n자신이 [RougeIshmaelEclose] 상태면, 기본 스킬 적중시 최대 체력의 8%만큼 체력 회복 (턴당 5회)
   źródło: Passives.json :: dataList[id=1081601].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [RougeIshmaelEclose]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [RougeIshmaelEclose] = 새단장 / Full Makeover
   EN: On Base Skill Use, at fewer than 10 [ChargeRougeAlly] Count, Clash Power +2\n\nIf this unit is in [RougeIshmaelEclose] state, heal 8% HP On Hit using Base Skills (5 times per turn)
   PL: Przy użyciu podstawowej umiejętności, jeśli własny licznik efektu [ChargeRougeAlly] jest poniżej 10: siła starcia +2\n\nW stanie [RougeIshmaelEclose] trafienie podstawową umiejętnością przywraca HP równe 8% maks. HP (5 razy na turę)
276. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Wrath, posiadane 1× Lust, posiadane 2× Envy) — tekst klimatyczny] 탈의실이라고도 부르지만, 밖에서는 이것을 번데기나 알이라고 부르는 편이 더 알맞을 거야.\n안에서 자신의 몸을 녹이거나 으깨가면서 변화하고, 때가 되었을 때 껍질을 깨고 밖으로 나오겠지.\n하지만 아직 준비되지 않은 것을 밖에서 찢어버리면, 슬프게도 망가지고 말아.\n그래서 이 시기가 가장 취약하고, 어느 때보다 보살핌이 필요해.
   źródło: Passives.json :: dataList[id=1081601].flavor
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While some might call this a "changing room," it would be more appropriate for those on the other side to call it a "pupa" or an "egg."\nShe melts and tears herself apart, metamorphosing... Until, when the time is right, she will shatter the shells and emerge into the world outside.\nBut if someone from the outside rips into the shell before she is ready... sadly, they will end up breaking her.\nThis is her most vulnerable moment, and therefore must be nurtured and looked after.
   PL: Mówią na to przymierzalnia, ale z zewnątrz trafniej nazwać to poczwarką albo jajem.\nW środku stapia i miażdży własne ciało, zmieniając się, a gdy przyjdzie pora, rozbije skorupę i wyjdzie na świat.\nJeśli jednak coś niegotowego rozerwie się z zewnątrz, niestety ulegnie zniszczeniu.\nDlatego to właśnie wtedy jest najbardziej bezbronne i bardziej niż kiedykolwiek potrzebuje opieki.
277. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — nazwa] [르루주 오트쿠튀르 악트리스] - 로브
   źródło: Passives.json :: dataList[id=1081621].name
   limit: do 60 znaków
   EN: [Actrice Haute Couture du Rouge] - Robes
   PL: [Actrice Haute Couture du Rouge] - Robes
278. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — opis] 편성 순서 1번과 2번 인격이 패시브, 스킬, 코인의 효과로 회복하는 체력 회복량 +20%\n\n색욕 공명이 완전 공명이면, 이번 턴에 편성 순서 1번과 2번의 스킬로 받는 피해량 -10%
   źródło: Passives.json :: dataList[id=1081621].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: #1 and #2 Deployed allies heal +20% more HP from Passive, Skill, and Coin effects\n\nOn Lust A-Reson., #1 and #2 allies take -10% damage from Skills for the turn
   PL: Leczenie HP, które Tożsamości z 1. i 2. miejsca w składzie otrzymują od pasywek, umiejętności i monet, +20%\n\nPrzy pełnym rezonansie Żądzy obrażenia otrzymywane w tej turze od umiejętności Tożsamości z 1. i 2. miejsca w składzie -10%
279. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — tekst klimatyczny] 거울세계의 인격을 원본 그대로 덮어쓰기 어려울 때, 배우만을 위해 맞춰진 형태로 옷이 만들어지고, 입혀진다.\n오트쿠튀르는 일종의 시네마적인 재구성이다. 있었던 존재를 옷으로 치환하여 덮어쓰고, 배우는 그 존재에 이입하고 몰입하여 연기한다. 영화를 보는 사람은 그것이 연기가 아닌 실재라는 거짓말을 받아들이고, 배우는 그 이야기 안에서만큼은 그 존재가 되어 원본을 재현한다.
   źródło: Passives.json :: dataList[id=1081621].flavor
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When it isn't feasible to overwrite the subject with the exact form of the Mirrored Identity, a "costume" fitted for each actor is designed and worn.\n\nHaute Couture is a form of cinematic reinterpretation; it replaces an existent being with an outfit, and the actor, now overwritten, dutifully performs the given role in full immersion. \n\nThis deception of reality is readily accepted by the audience at the theater while the actor, at least within the confines of the narrative, embodies the original existence in earnest recreation.
   PL: Gdy Tożsamości z lustrzanego świata trudno nadpisać w niezmienionym oryginale, szyje się strój skrojony wyłącznie pod aktora i go w ten strój ubiera.\nHaute couture to swego rodzaju filmowa rekonstrukcja. To, co istniało, zamienia się w ubranie i nadpisuje, a aktor wczuwa się w ten byt, zatraca się w nim i go gra. Widz przyjmuje kłamstwo, że to nie gra, lecz prawda, a aktor, choćby tylko w granicach tej opowieści, staje się tym bytem i odtwarza oryginał.
280. [Kwestia głosowa [get_10816_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=get_10816_1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Kwestia głosowa [get_10816_1] (Identity Acquisition)] 그 옷이 마음에 드셨나요? 후후. 만져보셔도 괜찮아요. 르루주의 패션은 손끝으로 경험했을 때, 비로소 그 진가를 알 수 있을 테니까.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=get_10816_1].dlg
   limit: do 270 znaków
   EN: Have you found an outfit to your liking? *chuckle* Go ahead and see how it feels to the touch. They say you can't appreciate the true value of Rouge fashion until you've laid your fingertips on the material.
   PL: Spodobało się panu to ubranie? Hm, hm. Proszę śmiało dotknąć. Prawdziwą wartość mody Le Rouge poznaje się dopiero wtedy, gdy doświadczy się jej opuszkami palców.
282. [Kwestia głosowa [lobby_morning_10816_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_morning_10816_1].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Kwestia głosowa [lobby_morning_10816_1] (Morning Greeting)] 요즘 들어 르누아르 쪽에 비치는 햇살이 유난히 따사롭네요. 그것들이 멋대로 보존하는 황금가죽을 긁어내고, 뜯어내기에 최고의 시즌일지도.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_morning_10816_1].dlg
   limit: do 230 znaków
   EN: The Noir side has been enjoying rather warm sunshine as of late. Maybe this is the season to scrape and rip out the Golden Hide those miserable hoarders are keeping to themselves.
   PL: Ostatnio na stronę Le Noir padają wyjątkowo ciepłe promienie słońca. Może to najlepszy sezon, żeby zeskrobać i zedrzeć Złotą Skórę, którą tamci samowolnie zachowują.
284. [Kwestia głosowa [lobby_noon_10816_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_noon_10816_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Kwestia głosowa [lobby_noon_10816_1] (Afternoon Greeting)] 고객들의 살과 가죽은… 대부분 옷을 만들기 위해 사용해요. 하지만… 가끔은 직접 섭취하기도 하죠.\n입안에서 씹히는 그 감각과 경험을 통해서만 파악할 수 있는 재질도 있거든요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_noon_10816_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We use most of the flesh and hide taken from our customers for clothing. But every now and then... I like to sample some myself.\nSometimes, the only way to get a better feel for the material... is to personally experience the sensation of having them ground between your teeth... and land on your tongue.
   PL: Ciało i skórę klientów… wykorzystujemy głównie do szycia ubrań. Ale… czasem sama je spożywam.\nSą materiały, które poznaje się tylko przez doznanie, kiedy przeżuwa się je w ustach.
286. [Kwestia głosowa [lobby_night_10816_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_night_10816_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Kwestia głosowa [lobby_night_10816_1] (Evening Greeting)] 이런 한적한 시즌에 백화점을 헤매다 보면, 다양한 장소에서 황금가죽을 발견할 수 있어요.\n때로는 벽에서, 때로는 마네킹에서… 그것들을 긁어모아 만든 옷은 곧잘 유행을 선도하고, 그 시즌을 풍미하죠.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=lobby_night_10816_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When I take a quick stroll during the off seasons, I often see pieces of the Golden Hide scattered throughout the department store—in the cracks on the walls, lodged inside mannequins...\nClothes fashioned from the Golden Hide tend to be the trailblazers of each trend, often becoming so influential that they characterize the whole season.
   PL: Kiedy w takim spokojnym sezonie wędruje się po domu towarowym, Złotą Skórę znajduje się w najróżniejszych miejscach.\nCzasem w ścianach, czasem w manekinach… Ubrania uszyte z tego, co się zgarnie, często wyznaczają trendy i nadają ton całemu sezonowi.
288. [Kwestia głosowa [smalltalk_10816_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Kwestia głosowa [smalltalk_10816_1] (Chatter #1)] 단순히 많이 팔아선 눈알을 많이 가질 수 없을 테죠. 아래층이야 시즌 오프 전까지 재고를 빠르게 팔아내면 그만이지만…\n저희는 누구에게 어떻게 파느냐가 중요하거든요. 그런 부분에선 제가 건너편의 멍청한 르누아르들보다 뛰어나죠.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_1].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's a limit to how many eyeballs you can rake in with simplistic metrics like high sales volume. The lower floors can scramble to clear out their stock before the season ends and call it a day, but up here... we ask the questions that really matter: <i>who</i> buys our product, and <i>how</i> do they buy it? Those stupid Noirs on the other side of the floor don't seem to get that, so I have that over them.
   PL: Samą dużą sprzedażą nie zdobędzie się wielu gałek ocznych. Niższe piętra mogą po prostu szybko wyprzedać zapasy przed końcem sezonu…\nAle u nas liczy się, komu i jak się sprzedaje. Pod tym względem jestem lepsza od tych głupich ludzi z Le Noir naprzeciwko.
290. [Kwestia głosowa [smalltalk_10816_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_2].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Kwestia głosowa [smalltalk_10816_2] (Chatter #2)] 고객님, 설마 이 드레스를 비싸다고 느끼시는 걸까요? 보시다시피, 제가 디자인한 옷들은 황금가죽 함량이 이렇게나 높은걸요. 찌꺼기나 조금 집어넣어놓고 과장하는 아래층의 옷과는 격이 다르다고요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_2].dlg
   limit: do 450 znaków
   EN: Dear customer, surely you don't think this dress is overpriced? As it should be obvious to discerning eyes like yours, apparel of my design contains a more generous proportion of the Golden Hide. They're in an entirely different class from the clothes downstairs, which only include paltry dregs just so they can mark up their items with false advertising.
   PL: Szanowny kliencie, czyżby ta suknia wydawała się panu droga? Jak pan widzi, moje projekty mają aż tyle Złotej Skóry. To zupełnie inna klasa niż ubrania z niższych pięter, gdzie wrzuca się odrobinę odpadków, a potem przesadza z reklamą.
292. [Kwestia głosowa [smalltalk_10816_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_3].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Kwestia głosowa [smalltalk_10816_3] (Chatter #3)] 제 매장을 배회하는 광인들의 심정을 이해치 못하는 건 아니예요. 햇살에서 들려오는 그 목소리는, 저의 모든 아픔을 감싸줄만큼 따스하고… 다정했으니.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_3].dlg
   limit: do 300 znaków
   EN: It's not that I don't sympathize with those madmen who wander my shop and their plights. The Voice that the sunshine whispered into my ears was... so warm... and kind... I felt as though it could embrace every last one of my pains.
   PL: Nie powiem, żebym nie rozumiała szaleńców, którzy snują się po moim sklepie. Głos dobiegający z promieni słońca był tak ciepły… i czuły, że mógł otulić cały mój ból.
294. [Kwestia głosowa [smalltalk_10816_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_4].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Kwestia głosowa [smalltalk_10816_4] (Post-Uptie Chat 1)] 그 목소리는 제 신앙이었지만, 저의 신은 아니었어요. 매순간 절실히 기도했음에도 들려오는 건, 늘어질 대로 늘어진… 반복된 구절 뿐.\n반면, 저희의 새로운 신… 그분께서는 저희에게 답을 아끼지 않으세요. 동시에 물음 또한 아끼지 않으시죠.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_4].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though that Voice was my faith, it was never my god. I prayed and prayed, but it only returned the same canned phrases, stretched thin by endless repetition.\nBut our new God, the cherished one... never leaves our prayers unanswered—and never fails to return questions.
   PL: Tamten Głos był moją wiarą, ale nie moim bogiem. Choć modliłam się żarliwie w każdej chwili, słyszałam tylko… wciąż te same frazy, rozwleczone do granic.\nZa to nasz nowy bóg… On nie skąpi nam odpowiedzi. A zarazem nie skąpi pytań.
296. [Kwestia głosowa [smalltalk_10816_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_5].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Kwestia głosowa [smalltalk_10816_5] (Post-Uptie Chat 2)] 제게 목소리를 속삭이셨을 때도, 제가 만든 손수건을 받아주셨을 때도… 저는 언제나 감격스러움에 온몸이 터져나갈 것 같았어요.\n저는 믿고 있어요. 그분께서 슬퍼하는 저희를 이끌고… 백화점의 모든 황금가죽을 뜯어 르루주에게 둘러주실 거라고.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=smalltalk_10816_5].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When I first heard the Voice whispering in my ears... when the cherished one so graciously accepted the handkerchief I made... I felt like I was about to burst with joy.\nI have faith that the cherished one will lead us, the flock, in our grief... And eventually bring us Rouges to tear off every last bit of the Golden Hide in the Grand Magasin, so that we would be comforted under its cozy blanket.
   PL: Kiedy szeptał mi swój Głos, kiedy przyjął chusteczkę, którą uszyłam… zawsze myślałam, że rozsadzi mnie wzruszenie.\nWierzę, że On poprowadzi nas, pogrążonych w smutku… i zedrze całą Złotą Skórę z domu towarowego, by otulić nią Le Rouge.
298. [Kwestia głosowa [gacksung_10816_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=gacksung_10816_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Kwestia głosowa [gacksung_10816_1] (Uptying)] 갈망하라! 섭취하라! 르누아르가 낭비해온 황금가죽을 모두 뜯어내, 남김없이!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=gacksung_10816_1].dlg
   limit: do 170 znaków
   EN: Yearn...! Consume...! The Golden Hide is wasted in the hoarding hands of the Noirs—tear them out of the walls! Every last scrap!
   PL: Łaknij! Spożywaj! Zedrzyj całą Złotą Skórę, którą trwoni Le Noir, bez reszty!
300. [Kwestia głosowa [neglect_10816_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=neglect_10816_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Kwestia głosowa [neglect_10816_1] (Idle)] 걸쳐라… 욕망하라… 바래버린 목소리지만, 그럼에도 잊혀지지가 않네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=neglect_10816_1].dlg
   limit: do 120 znaków
   EN: Don... Desire... The Voice may have faded, but I can't seem to forget it.
   PL: Odziej się… Pożądaj… Ten Głos wyblakł, a jednak nie umiem go zapomnieć.
302. [Kwestia głosowa [formation_10816_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=formation_10816_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Kwestia głosowa [formation_10816_1] (Deployment)] 그분의 앞을 가로막는 모든 것을 제 손으로 거둘 거예요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=formation_10816_1].dlg
   limit: do 120 znaków
   EN: By my own hand, I will fell anything that dares stand in the cherished one's path.
   PL: Własnymi rękami usunę wszystko, co stanie Mu na drodze.
304. [Kwestia głosowa [battleentry_10816_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battleentry_10816_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Kwestia głosowa [battleentry_10816_1] (Stage Entry)] 부름에 따라!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battleentry_10816_1].dlg
   limit: do 120 znaków
   EN: If this be my calling...!
   PL: Na wezwanie!
306. [Kwestia głosowa [battle_select_10816_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_select_10816_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Kwestia głosowa [battle_select_10816_1] (Viewed in Battle)] 그런 패션으로는 어디에서도 환영받기 힘드실 텐데… 저희 매장에 한 번 들르시는 게 어때요?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_select_10816_1].dlg
   limit: do 140 znaków
   EN: Hm... Most places'll turn you away if you show up in that getup. Why don't you stop by my shop sometime?
   PL: W takim stroju trudno gdziekolwiek zostać mile widzianym… Może zajrzy pan do mojego sklepu?
308. [Kwestia głosowa [battle_endcommand_10816_1] — sytuacja] 공격시작
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_endcommand_10816_1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Kwestia głosowa [battle_endcommand_10816_1] (Commencing Attack)] 제게 한 번 더 목소리를!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_endcommand_10816_1].dlg
   limit: do 120 znaków
   EN: Whisper your Voice to me again!
   PL: Daj mi raz jeszcze swój Głos!
310. [Kwestia głosowa [battle_enemy_break_10816_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_enemy_break_10816_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Kwestia głosowa [battle_enemy_break_10816_1] (Enemy Stagger)] 어리석기는…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_enemy_break_10816_1].dlg
   limit: do 120 znaków
   EN: Stupid...
   PL: Co za głupota…
312. [Kwestia głosowa [battle_break_10816_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_break_10816_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Kwestia głosowa [battle_break_10816_1] (Staggered)] 또 못 박힌 채로…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_break_10816_1].dlg
   limit: do 120 znaków
   EN: Nailed down... once again...
   PL: Znów przybita gwoździem…
314. [Kwestia głosowa [battle_kill_10816_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_kill_10816_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Kwestia głosowa [battle_kill_10816_1] (Enemy Killed)] 퇴장하시죠!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_kill_10816_1].dlg
   limit: do 120 znaków
   EN: And... to the exit you go!
   PL: Proszę do wyjścia!
316. [Kwestia głosowa [battle_dead_10816_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_dead_10816_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Kwestia głosowa [battle_dead_10816_1] (Death)] 아… 저는 다시 바닥을 향해…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_dead_10816_1].dlg
   limit: do 120 znaków
   EN: Ah... I collapse to the ground again...
   PL: Ach… znowu lecę na dno…
318. [Kwestia głosowa [choice_success_p_10816_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=choice_success_p_10816_2].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Kwestia głosowa [choice_success_p_10816_2] (Check Passed)] 그분께서 요람에서 깨어나신 덕택이겠죠.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=choice_success_p_10816_2].dlg
   limit: do 120 znaków
   EN: The cherished one's awakening at the Cradle has enabled this success.
   PL: To pewnie dlatego, że On przebudził się w kołysce.
320. [Kwestia głosowa [choice_fail_n_10816_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=choice_fail_n_10816_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Kwestia głosowa [choice_fail_n_10816_1] (Check Failed)] …이 정도 실패로 제 믿음이 흔들리는 일은 없을 거예요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=choice_fail_n_10816_1].dlg
   limit: do 120 znaków
   EN: ... My faith isn't so weak as to be shaken by this setback.
   PL: …Taka porażka nie zachwieje moją wiarą.
322. [Kwestia głosowa [battle_clear_10816_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_clear_10816_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Kwestia głosowa [battle_clear_10816_1] (Victory Cry)] 이번 시즌의 판매량은… 저희 르루주가 앞섰군요. 하지만 그분께서는 이 정도로는 만족하지 않으실 거예요. 멈추지도 않으시겠죠. 저들의 황금가죽을 모두 뜯어, 빼앗을 때까지…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_clear_10816_1].dlg
   limit: do 320 znaków
   EN: Le Rouge... has surpassed Le Noir in sales for this season. But this is not nearly enough to satisfy the cherished one. This campaign will never end, not until we've torn away every last piece of the Noirs' Golden Hide and claimed it for ourselves...
   PL: W tym sezonie w sprzedaży… prowadzi nasze Le Rouge. Ale Jemu to nie wystarczy. I nie zatrzyma się. Dopóki nie zedrzemy i nie odbierzemy im całej Złotej Skóry…
324. [Kwestia głosowa [battle_clear_ex_10816_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_clear_ex_10816_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Kwestia głosowa [battle_clear_ex_10816_1] (Extra Conditions Fulfilled)] 기나긴 시즌이 걸렸지만, 그분의 은혜로 마침내 르누아르들이 이 층에서 퇴장하겠군요.\n자, 그럼 이 칙칙한 누아르를 화려한 루주로 리뉴얼하죠. 더 많은 고객들이 르루주의 패션에 열광하도록!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_clear_ex_10816_1].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It took many Seasons, but thanks to the cherished one's blessing, the Noirs on this floor will finally be shown to the exit.\nAll right, then. It's high time for a renovation—let's do away with this sad, depressingly Noir interior and replace it all with the flamboyant, Rouge beauty. We'll have even more customers clamoring for the fashion only Le Rouge can offer!
   PL: Zajęło to wiele długich sezonów, ale dzięki Jego łasce ludzie z Le Noir wreszcie odejdą z tego piętra do wyjścia.\nA zatem odnówmy to ponure noir w olśniewające rouge. Żeby jeszcze więcej klientów szalało za modą Le Rouge!
326. [Kwestia głosowa [battle_defeat_10816_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_defeat_10816_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Kwestia głosowa [battle_defeat_10816_1] (Defeat Wail)] 아아… 목소리가… 또다시 들리지 않아… 제게 말하지 않으시고, 어디로 가신 거죠? 안 돼…! 다시, 다시 되뇌여야해. 그분의 목소리를, 그분의 말씀을!
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem_10816.json :: dataList[id=battle_defeat_10816_1].dlg
   limit: do 240 znaków
   EN: Arrgh... The Voice, I—the Voice is gone...! Why have you abandoned me?! No, no, no...! I have to... I have to recite the mantra once again. Remember the Voice... remember the Words...!
   PL: Ach… Głosu… znowu nie słychać… Dokąd odszedł, nic mi nie mówiąc? Nie…! Muszę powtarzać, znów powtarzać. Jego Głos, Jego słowa!

## [?] Cheery Chickies Sinnerling — Ishmael — 병아리반 수감생
- ID Tożsamości: `400032` (plik: `Personalities-x1p1c1.json`)

328. [Karta Tożsamości — tytuł] 병아리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400032].title
   limit: do 40 znaków
   EN: Cheery Chickies Sinnerling
   PL: Grzeszniczek z grupy Kurczaczków
329. [Karta Tożsamości — nazwa] 이스마엘
   źródło: Personalities-x1p1c1.json :: dataList[id=400032].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Karta Tożsamości — nazwa z tytułem] 이스마엘
   źródło: Personalities-x1p1c1.json :: dataList[id=400032].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Karta Tożsamości — opis] 이스마엘의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400032].desc
   limit: do 120 znaków
   EN: Ishmael's ??? Identity
   PL: Tożsamość nr ???: Ishmael

## Kwestie testów Anomalii — Ishmael: AbDlg_Ishmael
- plik gry: `AbDlg_Ishmael.json`

332. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 되냐고요? 당연한 걸 굳이 묻지 마세요.
   źródło: AbDlg_Ishmael.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Can I do it? Of course. There’s no point in even asking.
   PL: Czy dam radę? Proszę nie pytać o rzeczy oczywiste.
333. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 이 정도면 할만하죠. 계획이 쓰레기 같지만 않다면.
   źródło: AbDlg_Ishmael.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: This should be reasonable. As long as the plan behind it isn’t total flotsam.
   PL: To jest wykonalne. Byle plan nie był do bani.
334. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 뭐... 할 수 있는 사람이 없다면 제가 해야죠.
   źródło: AbDlg_Ishmael.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: Well… If there’s no one else up for this, I’ll step forward.
   PL: No… Skoro nikt inny nie da rady, to muszę ja.
335. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 하라면 하는데, 쓰레기 같은 계획인 것 같네요.
   źródło: AbDlg_Ishmael.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: I’ll comply, but this honestly sounds like a terrible plan.
   PL: Każe pan, to zrobię, ale plan wygląda na beznadziejny.
336. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 제정신인가요? 미쳤나요? 실망이예요. 말 걸지 마세요.
   źródło: AbDlg_Ishmael.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Are you serious? Several screws loose? I’m disappointed. Don’t talk to me.
   PL: Postradał pan zmysły? Oszalał pan? Jestem rozczarowana. Proszę do mnie nie mówić.
337. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 어떻게... 해내긴 했네요.
   źródło: AbDlg_Ishmael.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: Despite it all… I managed somehow.
   PL: Jakoś… się udało.
338. [Test Anomalii — 이스마엘 (Ishmael) — kwestia] 그러게 다른 사람을 쓰지 그랬어요. 제 탓 하지나 마세요.
   źródło: AbDlg_Ishmael.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: You should’ve had someone else deal with it. Don’t blame me for this.
   PL: Trzeba było posłać kogoś innego. Tylko proszę nie zwalać winy na mnie.
