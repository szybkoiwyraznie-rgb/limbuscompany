# Grzesznik #11: Outis — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Outis** (오티스) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] LCA Udjat Vanguard Team 3 Leader — Outis — LCA 우제트 선봉 3팀 팀장
- ID Tożsamości: `11114` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 73 · szybkość: 2–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Tremor, Sinking

1. [Karta Tożsamości — tytuł] LCA\n우제트 선봉 3팀 팀장
   źródło: Personalities.json :: dataList[id=11114].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: LCA Udjat Vanguard\nTeam 3 Leader
   PL: Dowódca Zespołu 3\nAwangardy Udjat LCA
2. [Karta Tożsamości — nazwa] 오티스
   źródło: Personalities.json :: dataList[id=11114].name
   limit: do 40 znaków
   EN: Outis
   PL: Outis
3. [Karta Tożsamości — nazwa z tytułem] 오티스
   źródło: Personalities.json :: dataList[id=11114].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 오티스의 열네번째 인격
   źródło: Personalities.json :: dataList[id=11114].desc
   limit: do 120 znaków
   EN: Outis’s 14th Identity
   PL: Czternasta Tożsamość Outis
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 코페쉬 검술
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=1].name ; dataList[id=1111401].levelList[level=2].name ; dataList[id=1111401].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Khopesh Swordplay
   PL: Szermierka khopeshem
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Aggro]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: [WhenUse] Gain +3 [Aggro] to this Skill Slot next turn
   PL: [WhenUse] W następnej turze [Aggro] tego slotu umiejętności +3
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 3 증가\n<style="highlight">[WhenUse] 대상의 [Sinking]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Aggro], [Sinking], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain +3 [Aggro] to this Skill Slot next turn\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Sinking] + [Vibration]) on target (max 2)</style>
   PL: [WhenUse] W następnej turze [Aggro] tego slotu umiejętności +3\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Sinking] i [Vibration] celu: moc monety +1 (maks. 2)</style>
10. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1111401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1111401].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)<style="highlight"></style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 3 증가\n[WhenUse] 대상의 [Sinking]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 자신에게 [TheUdjatOutis]이 있으면, 합 위력 +1\n[WinDuel] [SheutFracture] 2 부여</style>
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Aggro], [Sinking], [Vibration], [TheUdjatOutis], [WinDuel], [SheutFracture]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor; [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [WinDuel] = [합 승리시] / [Clash Win]; [SheutFracture] = 셰우트의 균열 / Sheut Fracture
   EN: [WhenUse] Gain +3 [Aggro] to this Skill Slot next turn\n[WhenUse] Coin Power +1 for every 6 ([Sinking] + [Vibration]) on target (max 2)\n<style="highlight">[WhenUse] If this unit has [TheUdjatOutis], Clash Power +1\n[WinDuel] Inflict 2 [SheutFracture]</style>
   PL: [WhenUse] W następnej turze [Aggro] tego slotu umiejętności +3\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Sinking] i [Vibration] celu: moc monety +1 (maks. 2)\n[WhenUse] Jeśli ma efekt [TheUdjatOutis]: siła starcia +1\n[WinDuel] Nakłada: [SheutFracture] 2</style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (턴당 1회)</style><style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn (once per turn)<style="highlight"></style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [Protection] 1 (1 raz na turę)</style><style="highlight"></style>
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 신기루 절삭
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].name ; dataList[id=1111402].levelList[level=2].name ; dataList[id=1111402].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Mirage Incision
   PL: Cięcie mirażu
15. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Aggro]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: [WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: [WhenUse] W następnej turze [Aggro] tego slotu umiejętności +5
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
17. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1111402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1111402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
20. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가\n<style="highlight">[WhenUse] 대상의 [Sinking]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Aggro], [Sinking], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain +5 [Aggro] to this Skill Slot next turn\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Sinking] + [Vibration]) on target (max 2)</style>
   PL: [WhenUse] W następnej turze [Aggro] tego slotu +5\n<style="highlight">[WhenUse] Za każde 6 sumy efektów [Sinking] i [Vibration] celu: moc monety +1 (maks. 2)</style>
21. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1111402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)<style="highlight"></style>
22. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1111402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2<style="highlight"></style>
23. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1111402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2<style="highlight"></style>
24. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가\n[WhenUse] 대상의 [Sinking]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 자신에게 [TheUdjatOutis]이 있으면, 합 위력 +2, 피해량 +30%\n[WinDuel] [SheutFracture] 2 부여</style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Aggro], [Sinking], [Vibration], [TheUdjatOutis], [WinDuel], [SheutFracture]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor; [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [WinDuel] = [합 승리시] / [Clash Win]; [SheutFracture] = 셰우트의 균열 / Sheut Fracture
   EN: [WhenUse] Gain +5 [Aggro] to this Skill Slot next turn\n[WhenUse] Coin Power +1 for every 6 ([Sinking] + [Vibration]) on target (max 2)\n<style="highlight">[WhenUse] If this unit has [TheUdjatOutis], Clash Power +2 and deal +30% damage\n[WinDuel] Inflict 2 [SheutFracture]</style>
   PL: [WhenUse] W następnej turze [Aggro] tego slotu +5\n[WhenUse] Za każde 6 sumy efektów [Sinking] i [Vibration] celu: moc monety +1 (maks. 2)\n<style="highlight">[WhenUse] Jeśli ma efekt [TheUdjatOutis]: siła starcia +2, obrażenia +30%\n[WinDuel] Nakłada: [SheutFracture] 2</style>
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111402].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [Protection] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [Protection] 1 (1 raz na turę)</style>
26. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 선봉에서 끝낸다
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].name ; dataList[id=1111403].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 6 · monety: 3 (+4)
   limit: do 50 znaków
   EN: The Vanguard will See it Done
   PL: Awangarda dokończy dzieła
27. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 8 증가\n[WhenUse] 이 스킬에서 소모할 [LCA_Bullet] 1당, 기본 위력 +1\n[EndSkill] 다음 턴 [Protection] 2 얻음 (턴당 1회)\n[EndSkill] [LCA_Bullet]이 2발 이하면, [FullReload] (전투당 5회)
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Aggro], [LCA_Bullet], [EndSkill], [Protection], [FullReload]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round; [EndSkill] = [공격 종료시] / [Attack End]; [Protection] = 보호 / Protection; [FullReload] = 재장전 / Reload
   EN: [WhenUse] Gain +8 [Aggro] to this Skill Slot next turn\n[WhenUse] Base Power +1 for every [LCA_Bullet] about to be spent by this Skill\n[EndSkill] Gain 2 [Protection] next turn (once per turn)\n[EndSkill] At 2 or fewer [LCA_Bullet], [FullReload] (5 times per Encounter)
   PL: [WhenUse] W następnej turze [Aggro] tego slotu +8\n[WhenUse] Za każdy punkt efektu [LCA_Bullet] zużywany przez tę umiejętność: moc bazowa +1\n[EndSkill] Zyskuje na następną turę: [Protection] 2 (1 raz na turę)\n[EndSkill] Jeśli [LCA_Bullet] wynosi 2 lub mniej, wywołuje: [FullReload] (5 razy na walkę)
28. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [LCA_Bullet] 2 소모
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LCA_Bullet]
   znaczenie tagów: [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round
   EN: Spend 2 [LCA_Bullet]
   PL: Zużywa: [LCA_Bullet] 2
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
31. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BlueSand] 3 부여
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlueSand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlueSand] = 푸른 모래 / Blue Sand
   EN: [OnSucceedAttack] Inflict 3 [BlueSand] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [BlueSand] 3
33. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [AzureResistDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1111403].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AzureResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureResistDown] = 우울 내성 약화 / Gloom Resist Down
   EN: [OnSucceedAttack] Inflict 1 [AzureResistDown] (once per turn)
   PL: [OnSucceedAttack] Nakłada: [AzureResistDown] 1 (1 raz na turę)
34. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [LCA_Bullet] 2 소모
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
37. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">자신에게 [TheUdjatOutis]이 있으면, 피해량 +50%</style>\n[WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 8 증가\n[WhenUse] 대상의 [Sinking]과 [Vibration]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 이 스킬에서 소모할 [LCA_Bullet] 1당, 기본 위력 +1\n[EndSkill] 다음 턴 [Protection] 2 얻음 (턴당 1회)\n[EndSkill] [LCA_Bullet]이 2발 이하면, [FullReload] (전투당 5회)
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TheUdjatOutis], [WhenUse], [Aggro], [Sinking], [Vibration], [LCA_Bullet], [EndSkill], [Protection], [FullReload]
   znaczenie tagów: [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor; [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round; [EndSkill] = [공격 종료시] / [Attack End]; [Protection] = 보호 / Protection …
   EN: <style="highlight">If this unit has [TheUdjatOutis], deal +50% damage</style>\n[WhenUse] Gain +8 [Aggro] to this Skill Slot next turn\n[WhenUse] At 6+ ([Sinking] + [Vibration]) on target, Coin Power +1\n[WhenUse] Base Power +1 for every [LCA_Bullet] about to be spent by this Skill\n[EndSkill] Gain 2 [Protection] next turn (once per turn)\n[EndSkill] At 2 or fewer [LCA_Bullet], [FullReload] (5 times per Encounter)
   PL: <style="highlight">Jeśli ma efekt [TheUdjatOutis]: obrażenia +50%</style>\n[WhenUse] W następnej turze [Aggro] tego slotu +8\n[WhenUse] Jeśli suma efektów [Sinking] i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Za każdy punkt efektu [LCA_Bullet] zużywany przez tę umiejętność: moc bazowa +1\n[EndSkill] Zyskuje na następną turę: [Protection] 2 (1 raz na turę)\n[EndSkill] Jeśli [LCA_Bullet] wynosi 2 lub mniej, wywołuje: [FullReload] (5 razy na walkę)
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [LCA_Bullet] 2 소모<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [LCA_Bullet]
   znaczenie tagów: [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round
   EN: Spend 2 [LCA_Bullet]<style="highlight"></style>
   PL: Zużywa: [LCA_Bullet] 2<style="highlight"></style>
39. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">피해량 + (소모한 [LCA_Bullet] x 30)%</style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [LCA_Bullet]
   znaczenie tagów: [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round
   EN: <style="highlight">Deal +([LCA_Bullet] spent x 30)% damage</style>
   PL: <style="highlight">Obrażenia +(zużyta wartość efektu [LCA_Bullet] x 30)%</style>
40. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)<style="highlight"></style>
42. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BlueSand] 3 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BlueSand]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlueSand] = 푸른 모래 / Blue Sand
   EN: [OnSucceedAttack] Inflict 3 [BlueSand] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: [BlueSand] 3<style="highlight"></style>
44. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [LCA_Bullet] 2 소모<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">피해량 + (소모한 [LCA_Bullet] x 30)%</style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
48. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 5 — opis] <style="highlight">[OnSucceedAttack] 정신력이 있는 대상이면, [VibrationExplosion]. [Vibration] 횟수 1 감소\n대상의 정신력이 0 미만이면, [AzureTakeDamageUp] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111403].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: <style="highlight">[OnSucceedAttack] If target is a SP Unit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\nIf target has less than 0 SP, inflict 1 [AzureTakeDamageUp] (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli cel ma Poczytalność, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\nJeśli Poczytalność celu jest poniżej 0, nakłada: [AzureTakeDamageUp] 1 (1 raz na turę)</style>
49. [Obrona (ulepszenia 1,4) — nazwa] 가다듬기
   źródło: Skills_personality-11.json :: dataList[id=1111404].levelList[level=1].name ; dataList[id=1111404].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: blok · moc bazowa: 15 · monety: 1 (+5)
   limit: do 40 znaków
   EN: Composure
   PL: Zebranie się w sobie
50. [Obrona (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시 공격자에게 [Sinking] 3 부여 (턴당 3회)\n[WhenUse] 자신의 [Protection] 1당, 최대 체력의 5%만큼 보호막 얻음 (최대 15%, 턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111404].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse], [Protection]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: When hit while this unit has Shield, inflict 3 [Sinking] against the attacker (3 times per turn)\n[WhenUse] For every [Protection] on self, gain Shield equal to 5% of this unit's max HP (max 15%; once per turn)
   PL: Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Sinking] 3 (3 razy na turę)\n[WhenUse] Za każdy punkt efektu [Protection] na sobie zyskuje Tarczę równą 5% maks. HP (maks. 15%, 1 raz na turę)
51. [Obrona (ulepszenie 4) — opis] 보호막이 있는 동안 피격 시 공격자에게 [Sinking] 3 부여 (턴당 3회)\n<style="highlight">[WhenUse] [TheUdjatOutis]이 있으면, [Protection] 1 얻음 (턴당 1회)</style>\n[WhenUse] 자신의 [Protection] 1당, 최대 체력의 5%만큼 보호막 얻음 (최대 15%, 턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111404].levelList[level=4].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse], [TheUdjatOutis], [Protection]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [Protection] = 보호 / Protection
   EN: When hit while this unit has Shield, inflict 3 [Sinking] against the attacker (3 times per turn)\n<style="highlight">[WhenUse] If this unit has [TheUdjatOutis], gain 1 [Protection] (once per turn)</style>\n[WhenUse] For every [Protection] on self, gain Shield equal to 5% of this unit's max HP (max 15%; once per turn)
   PL: Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Sinking] 3 (3 razy na turę)\n<style="highlight">[WhenUse] Jeśli ma efekt [TheUdjatOutis], zyskuje: [Protection] 1 (1 raz na turę)</style>\n[WhenUse] Za każdy punkt efektu [Protection] na sobie zyskuje Tarczę równą 5% maks. HP (maks. 15%, 1 raz na turę)
52. [Pasywka bojowa (od ulepszenia 1) — nazwa] 호루스의 셉터 - 레플리카
   źródło: Passives.json :: dataList[id=1111402].name
   limit: do 50 znaków
   EN: The Scepter of Horus - Replica
   PL: Berło Horusa - replika
53. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 적에게 패닉 타입 변경 효과가 있으면, [TheUdjatOutis] 1 얻음\n\n자신에게 [TheUdjatOutis]이 있으면, 기본 공격 스킬 적중 시 [SheutFracture] 1 부여 (턴당 최대 15)\n\n자신의 기본 스킬, [TheUdjatOutis]을 통해 얻는 [Protection] 수치의 총합은 매턴마다 최대 5를 넘을 수 없음
   źródło: Passives.json :: dataList[id=1111402].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [TheUdjatOutis], [SheutFracture], [Protection]
   znaczenie tagów: [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [SheutFracture] = 셰우트의 균열 / Sheut Fracture; [Protection] = 보호 / Protection
   EN: Turn Start: If an enemy has any of the Panic type changing effects, gain 1 [TheUdjatOutis]\n\nIf this unit has [TheUdjatOutis], inflict 1 [SheutFracture] On Hit with a Base Attack Skill (15 per turn)\n\n[Protection] Stack gained from this unit's Base Skills and [TheUdjatOutis] effect is capped at 5 per turn
   PL: Na początku tury, jeśli któryś wróg ma efekt zmieniający rodzaj paniki, zyskuje: [TheUdjatOutis] 1\n\nMając efekt [TheUdjatOutis], przy trafieniu podstawową umiejętnością ataku nakłada: [SheutFracture] 1 (maks. 15 na turę)\n\nSuma wartości efektu [Protection] zyskanej z własnych umiejętności podstawowych i efektu [TheUdjatOutis] nie może przekroczyć 5 na turę
54. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Gloom) — nazwa] 선봉대
   źródło: Passives.json :: dataList[id=1111401].name
   limit: do 40 znaków
   EN: Vanguard Team
   PL: Oddział awangardy
55. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Gloom) — opis] 자신의 [Protection] 1당, 피해량 5% 증가 (최대 15%)\n\n전투 시작 시 [TheUdjatOutis] 2 얻음
   źródło: Passives.json :: dataList[id=1111401].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [TheUdjatOutis]
   znaczenie tagów: [Protection] = 보호 / Protection; [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]
   EN: Deal +5% damage for every [Protection] on self (max 15%)\n\nCombat Start: gain 2 [TheUdjatOutis]
   PL: Za każdy punkt efektu [Protection] na sobie: obrażenia +5% (maks. 15%)\n\nNa początku walki zyskuje: [TheUdjatOutis] 2
56. [Pasywka bojowa (od ulepszenia 3) — nazwa] 호루스의 셉터 - 레플리카
   źródło: Passives.json :: dataList[id=1111412].name
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Pasywka bojowa (od ulepszenia 3) — opis] 턴 시작 시 적에게 패닉 타입 변경 효과가 있으면, [TheUdjatOutis] 1 얻음\n\n자신에게 [TheUdjatOutis]이 있으면, 기본 공격 스킬 적중 시 [SheutFracture] 1 부여 (턴당 최대 15)\n<style="highlight">- [LCA_Bullet]을 소모한 경우, 소모한 [LCA_Bullet]만큼 추가 부여</style>\n\n자신의 기본 스킬, [TheUdjatOutis]을 통해 얻는 [Protection] 수치의 총합은 매턴마다 최대 5를 넘을 수 없음
   źródło: Passives.json :: dataList[id=1111412].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TheUdjatOutis], [SheutFracture], [LCA_Bullet], [Protection]
   znaczenie tagów: [TheUdjatOutis] = 우제트의 눈 [선봉] / The Udjat [Vanguard]; [SheutFracture] = 셰우트의 균열 / Sheut Fracture; [LCA_Bullet] = LCA 균열탄 / LCA Fracture Round; [Protection] = 보호 / Protection
   EN: Turn Start: If an enemy has any of the Panic type changing effects, gain 1 [TheUdjatOutis]\n\nIf this unit has [TheUdjatOutis], inflict 1 [SheutFracture] On Hit with a Base Attack Skill (15 per turn)\n<style="highlight">- If [LCA_Bullet] was spent, inflict additional [SheutFracture] per [LCA_Bullet] spent</style>\n\n[Protection] Stack gained from this unit's Base Skills and [TheUdjatOutis] effect is capped at 5 per turn
   PL: Na początku tury, jeśli któryś wróg ma efekt zmieniający rodzaj paniki, zyskuje: [TheUdjatOutis] 1\n\nMając efekt [TheUdjatOutis], przy trafieniu podstawową umiejętnością ataku nakłada: [SheutFracture] 1 (maks. 15 na turę)\n<style="highlight">- Jeśli zużyto efekt [LCA_Bullet], nakłada dodatkowo tyle, ile wynosi zużyta wartość efektu [LCA_Bullet]</style>\n\nSuma wartości efektu [Protection] zyskanej z własnych umiejętności podstawowych i efektu [TheUdjatOutis] nie może przekroczyć 5 na turę
58. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Gloom) — nazwa] 매의 눈
   źródło: Passives.json :: dataList[id=1111421].name
   limit: do 40 znaków
   EN: Eagle Eye
   PL: Sokole oko
59. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Gloom) — opis] 전투 시작 시 체력 비율이 제일 낮은 아군 1명에게 다음 턴 [Protection] 1 부여
   źródło: Passives.json :: dataList[id=1111421].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Combat Start: apply 1 [Protection] next turn to 1 ally with the lowest HP percentage
   PL: Na początku walki nakłada na 1 sojusznika z najniższym odsetkiem HP na następną turę: [Protection] 1
60. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Gloom) — podsumowanie] 보호 얻음
   źródło: Passives.json :: dataList[id=1111421].summary
   limit: do 120 znaków
   EN: Gain Protection
   PL: Zyskuje Ochronę
61. [Kwestia głosowa [get_11114_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=get_11114_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
62. [Kwestia głosowa [get_11114_1] (Identity Acquisition)] 전파 차단기 불량. 긴급 차폐합금… 도 불량. 라이플 압력 조절 장치는… 하. 이것도 불량이군.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=get_11114_1].dlg
   limit: do 140 znaków
   EN: EM interceptor... faulty. Emergency shielding alloy... faulty. Rifle pressure regulator... hah. Faulty.
   PL: Blokada fal radiowych: wadliwa. Awaryjny stop ekranujący… też wadliwy. Regulator ciśnienia karabinu… ha. To też wadliwe.
63. [Kwestia głosowa [lobby_morning_11114_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_morning_11114_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
64. [Kwestia głosowa [lobby_morning_11114_1] (Morning Greeting)] 일어나자마자 보고는 들었다. 정찰팀이 거미줄에 걸려 무력하게 전멸했다지.\n서둘러 준비해야겠군. 그 영리한 거미들을 어떻게 집 밖으로 끌어낼지… 답을 찾아야 할테니.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_morning_11114_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I received the report first thing in the morning. The Recon team walked right into the Spiders' web and was subsequently annihilated, I hear.\nWe must begin preparations as soon as possible. Let's think... We need to lure those clever Spiders out of their den somehow.
   PL: Meldunek dostałam zaraz po przebudzeniu. Zespół zwiadowczy wpadł w pajęczynę i bezradnie zginął do nogi.\nTrzeba się szybko przygotować. Jak wywabić te sprytne pająki z domu… na to musimy znaleźć odpowiedź.
65. [Kwestia głosowa [lobby_noon_11114_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_noon_11114_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
66. [Kwestia głosowa [lobby_noon_11114_1] (Afternoon Greeting)] 훈련 종료. 대표님께서 현상보존상자에 특식을 넣어두셨다는군. 그럼에도 외부에서 식사할 인원이 있다면 지금 거수하도록.\n…좋아. 결식 인원 0명으로 보고하겠다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_noon_11114_1].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Training complete. I've just received a report that the Chief Executive Director has sent us special gourmet meals packaged in a stasis preservation box. Those who insist on dining outside regardless, raise your hands now.\n... Very well. I'll report today's tally of meal skippers as 0.
   PL: Koniec ćwiczeń. Prezes zostawił w skrzynce konserwującej specjalny posiłek. Jeśli mimo to ktoś zamierza jeść na mieście, niech teraz podniesie rękę.\n…Dobrze. Zamelduję zero osób pomijających posiłek.
67. [Kwestia głosowa [lobby_night_11114_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_night_11114_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
68. [Kwestia głosowa [lobby_night_11114_1] (Evening Greeting)] 야간 대기 중에 헬멧은 벗어도 되지만, 무장 상태는 완벽히 유지하도록 하지. 회사가 확장하는 이런 시기에… 어떤 불순한 세력이 끼어들지 모르니까.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=lobby_night_11114_1].dlg
   limit: do 280 znaków
   EN: Feel free to remove your helmets when on standby at night, but remain fully geared and armed otherwise. You never know what kind of unscrupulous forces might try to destabilize our company during its period of expansion.
   PL: Podczas nocnego dyżuru wolno zdjąć hełmy, ale uzbrojenie macie utrzymać w pełnej gotowości. W takim okresie, gdy firma się rozrasta… nie wiadomo, jakie wrogie siły mogą się wmieszać.
69. [Kwestia głosowa [smalltalk_11114_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
70. [Kwestia głosowa [smalltalk_11114_1] (Chatter #1)] 후루시야는 도시에서 벌어질 수 있는 다양한 전투 상황과 그에 대한 대처법이 기재된 훈련 교범이다.\n한글자도 빠짐없이 외우고, 몸에 익히면… 앞으로의 작전에 큰 도움이 될 테지. 참고로 본 팀장은… 훗. 교범 전권을 모두 외우는 것에 사흘이 걸렸다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_1].dlg
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Furusiyya refers to the series of combat training manuals containing various battlefield situations that may be encountered in the City, and the appropriate countermeasures for each of them.\nCommit every single letter of it to your memory—both muscle and brain—and it will be of great boon to our future operations. I, your team leader, has... heh, wasted no more than 3 days memorizing every piece of information in the entire series.
   PL: Furusiyya to podręcznik szkoleniowy, w którym opisano rozmaite sytuacje bojowe możliwe w Mieście i sposoby postępowania w każdej z nich.\nWykujcie go co do litery, przyswójcie całym ciałem… a bardzo wam pomoże w przyszłych operacjach. Nawiasem mówiąc, ja, wasz dowódca… heh. Wykułam wszystkie tomy w trzy dni.
71. [Kwestia głosowa [smalltalk_11114_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
72. [Kwestia głosowa [smalltalk_11114_2] (Chatter #2)] 전황을 파악하고 대군을 지휘하는 것은 질릴 만큼 해왔다.\n그래서… 이제는 좀 사양하고 싶더군. 이런 소규모 인원을 굴리는 편이 지금의 내겐 어울릴 거다. 얻어갈 보상은 적어지겠지만, 반대로 책임져야 할 것도 적어질 테니.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_2].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I've done more than my share of commanding entire armies and reading the grand currents of war.\nSo... I wished to move on from that. I'm more comfortable leading a small squad like this now, anyway. I won't be entitled to as much compensation, but... it also means that I'll have less to be responsible for.
   PL: Oceniania sytuacji na froncie i dowodzenia wielkimi armiami miałam aż do znudzenia.\nDlatego… teraz wolę tego unikać. Kierowanie taką małą grupą bardziej mi teraz odpowiada. Nagroda będzie mniejsza, ale i odpowiedzialność też.
73. [Kwestia głosowa [smalltalk_11114_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
74. [Kwestia głosowa [smalltalk_11114_3] (Chatter #3)] 임무에 필요한 물품이라면 가격 같은 사소한 걸 신경 쓸 필요 없다. 생각나는 건 전부 적어서 보고…\n큼. 아니, 보고할 필요는 없다. 적당히 서류만 작성해서 사무실에 두도록. 하아… 그 시절 입버릇은 도통 떨어지질 않는군.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_3].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Should you have need of something for a mission, don't worry about the costs; simply compile a list of items and report—ahem.\nNo, no need to report them. Just compile a list and leave it in my office. *sigh* I can't seem to shake the lingo from back then.
   PL: Jeśli coś jest potrzebne do misji, nie przejmujcie się takimi drobiazgami jak cena. Spiszcie wszystko, co przyjdzie wam do głowy, i zameldujcie…\nKhm. Nie, meldować nie trzeba. Wystarczy wypełnić papiery i zostawić w biurze. Haa… nawyków z tamtych czasów nijak nie mogę się pozbyć.
75. [Kwestia głosowa [smalltalk_11114_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
76. [Kwestia głosowa [smalltalk_11114_4] (Post-Uptie Chat 1)] 림버스 컴퍼니에 소속된 이들에게 해결할 수 없는 문제가 생겼고, 그 문제가 힘으로 해결할 수 있는 부류라면… 그게 청소부든, 손가락이든, 날개의 금기 사냥꾼이든… 대부분 우리가 해결하곤 하지.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_4].dlg
   limit: do 340 znaków
   EN: When members of Limbus Company encounter a problem that cannot be resolved independently, and if the nature of the "problem" is something that can be resolved through force—whether it be Sweepers, Fingers, or Taboo Hunters of Wings—we are called to <i>address</i> the issue.
   PL: Jeśli ludzie z Limbus Company mają problem, którego sami nie rozwiążą, a ten problem należy do tych, które da się rozwiązać siłą… czy to Zamiatacze, czy Palce, czy łowcy Tabu ze Skrzydeł… zwykle rozwiązujemy go my.
77. [Kwestia głosowa [smalltalk_11114_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
78. [Kwestia głosowa [smalltalk_11114_5] (Post-Uptie Chat 2)] 연기전쟁이 끝난 뒤, 마땅히 머물 곳을 찾지 못해 떠돌던 중에 우제트 사무소로부터 스카우트 제의를 받았지.\n막대한 돈과 함께 언젠간 오를 귀로에 도움을 주겠다는 그 말을… 거절할 이유는 없었다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=smalltalk_11114_5].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Udjat Office approached me with a job during my itinerant years following the Smoke War, when I was unable to find a footing for myself.\nI had no reason to refuse their offer, especially when it came coupled with a massive salary and... the promise of aid when I eventually embark on my homeward journey.
   PL: Po zakończeniu Wojny Dymnej, gdy tułałam się, nie mogąc znaleźć sobie miejsca, Biuro Udjat złożyło mi propozycję.\nOgromne pieniądze i obietnica pomocy w drodze do domu, w którą kiedyś wyruszę… Nie miałam powodu odmawiać.
79. [Kwestia głosowa [neglect_11114_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=neglect_11114_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
80. [Kwestia głosowa [neglect_11114_1] (Idle)] …오늘따라 한가한 걸 보니, 이대로… …쯧. 입이 방정이군.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=neglect_11114_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Looks like we're having an unusually easy day today. Maybe I can—\n... Tsk, never should've said anything.
   PL: …Skoro dziś wyjątkowo spokojnie, to może…\n…Tsk. Jeszcze wykrakam.
81. [Kwestia głosowa [gacksung_11114_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=gacksung_11114_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
82. [Kwestia głosowa [gacksung_11114_1] (Uptying)] 우제트 캄사, 시타는 나와 함께 좌측 구역으로. 탈라타, 아샤라는 건물을 끼고 뒤쪽으로 크게 돌아간다.\n나머지 인원은 현 위치 사수. 자율적으로 표적을 압박해라.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=gacksung_11114_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Udjat Khamsa, Sitta, maneuver to our left with me. Udjat Talata, Ashara, circumnavigate the building to its back entrance.\nRemaining units, hold this position. Maintain pressure at will on the target.
   PL: Udjat Khamsa, Sitta, ze mną do lewego sektora. Talata, Ashara, obchodzicie budynek szerokim łukiem od tyłu.\nReszta utrzymuje obecną pozycję. Naciskać cel według własnego uznania.
83. [Kwestia głosowa [formation_11114_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=formation_11114_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
84. [Kwestia głosowa [formation_11114_1] (Deployment)] 후. 여기는 LCA 선봉팀, 우제트. 라디오 체크.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=formation_11114_1].dlg
   limit: do 120 znaków
   EN: *static* This is LCA Vanguard Team, Udjat. Radio check, over.
   PL: Fuu. Tu Awangarda LCA, Udjat. Sprawdzenie łączności.
85. [Kwestia głosowa [battleentry_11114_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battleentry_11114_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
86. [Kwestia głosowa [battleentry_11114_1] (Stage Entry)] 강습 준비 완료.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battleentry_11114_1].dlg
   limit: do 120 znaków
   EN: Ready for assault, over.
   PL: Gotowi do szturmu.
87. [Kwestia głosowa [battle_select_11114_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_select_11114_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
88. [Kwestia głosowa [battle_select_11114_1] (Viewed in Battle)] 말해주지 않아도, 이미 허점을 파악했다. 우제트의 눈은… 아군의 방호 취약점을 놓치지 않지.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_select_11114_1].dlg
   limit: do 140 znaków
   EN: No need. I've already spotted a gap. The Eye of Udjat... never misses faults in allied defensive positions.
   PL: Nie trzeba mówić, już znalazłam lukę. Oko Udjat… nie przeoczy słabych punktów w obronie sojuszników.
89. [Kwestia głosowa [battle_endcommand_11114_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_endcommand_11114_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
90. [Kwestia głosowa [battle_endcommand_11114_1] (Commencing Attack)] 포위망 구축.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_endcommand_11114_1].dlg
   limit: do 120 znaków
   EN: Encircle the target.
   PL: Zamknąć okrążenie.
91. [Kwestia głosowa [battle_enemy_break_11114_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_enemy_break_11114_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
92. [Kwestia głosowa [battle_enemy_break_11114_1] (Enemy Stagger)] 예측한 대로…
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_enemy_break_11114_1].dlg
   limit: do 120 znaków
   EN: As predicted...
   PL: Zgodnie z przewidywaniami…
93. [Kwestia głosowa [battle_break_11114_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_break_11114_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
94. [Kwestia głosowa [battle_break_11114_1] (Staggered)] 큭… 이 패턴은…
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_break_11114_1].dlg
   limit: do 120 znaków
   EN: Dammit, this pattern...
   PL: Kh… ten schemat…
95. [Kwestia głosowa [battle_kill_11114_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_kill_11114_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
96. [Kwestia głosowa [battle_kill_11114_1] (Enemy Killed)] 적 개체 무력화… 확인 사살.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_kill_11114_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Enemy unit neutralized...\nKill confirmed.
   PL: Jednostka wroga zneutralizowana…\nStrzał kontrolny.
97. [Kwestia głosowa [battle_dead_11114_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_dead_11114_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
98. [Kwestia głosowa [battle_dead_11114_1] (Death)] 여기는… 후. 아무것도 아니다. 전원 전투, 속행…
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_dead_11114_1].dlg
   limit: do 120 znaków
   EN: This is... *sigh* Disregard. All units, continue to... engage...
   PL: Tu… fuu. Nic. Wszyscy, kontynuować… walkę…
99. [Kwestia głosowa [choice_success_p_11114_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=choice_success_p_11114_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
100. [Kwestia głosowa [choice_success_p_11114_2] (Check Passed)] 점령지 확보. 다음 포인트로 간다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=choice_success_p_11114_2].dlg
   limit: do 120 znaków
   EN: Position captured. Moving on to the next.
   PL: Pozycja zabezpieczona. Przechodzimy do następnego punktu.
101. [Kwestia głosowa [choice_fail_n_11114_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=choice_fail_n_11114_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
102. [Kwestia głosowa [choice_fail_n_11114_1] (Check Failed)] 점령 계획 실패… 하지만 목표에 변동은 없다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=choice_fail_n_11114_1].dlg
   limit: do 120 znaków
   EN: Failed to capture position... But our objective remains the same.
   PL: Nie udało się zająć pozycji… ale cel się nie zmienia.
103. [Kwestia głosowa [battle_clear_11114_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_clear_11114_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
104. [Kwestia głosowa [battle_clear_11114_1] (Victory Cry)] 정찰 부대의 희생은 있었지만… 작전은 계획대로 진행되었으니 문제될 건 없군.\n우린 이만 퇴출하겠다. 나머지는 클리어 부서에 맡기지.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_clear_11114_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The recon team suffered some losses... but the plan went off without a hitch. All clear.\nCommencing extraction. We'll leave the rest to the Clearance Department.
   PL: Zwiadowcy ponieśli straty… ale operacja przebiegła zgodnie z planem, więc nie ma problemu.\nWycofujemy się. Resztę zostawimy Działowi Sprzątania.
105. [Kwestia głosowa [battle_clear_ex_11114_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_clear_ex_11114_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
106. [Kwestia głosowa [battle_clear_ex_11114_1] (Extra Conditions Fulfilled)] 한때 도시의 별에 올랐던 손가락의 간부라 해도, 이제 와선 시기를 놓쳐버린 퇴물일 뿐이군.\n…여기는 LCA 선봉팀, 우제트. 작전 목표 달성. 시체는 회수한 뒤, 연구 부서에 인계하겠다.
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_clear_ex_11114_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once, a terrifying officer of a Finger and a Star of the City... Now, nothing but an embarrassing has-been.\n... This is LCA Vanguard Team, Udjat. Objective completed. Will retrieve the target's remains for handover to the research department.
   PL: Choćby był to oficer Palców, który wspiął się niegdyś do rangi Gwiazdy Miasta, teraz to tylko przeżytek, któremu minął czas.\n…Tu Awangarda LCA, Udjat. Cel operacji osiągnięty. Zwłoki zabierzemy i przekażemy działowi badawczemu.
107. [Kwestia głosowa [battle_defeat_11114_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_defeat_11114_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
108. [Kwestia głosowa [battle_defeat_11114_1] (Defeat Wail)] 분명 다 점검했을 텐데, 이건… 큭!\n기능이 고장난 무기로 상대할 수 없는 놈들이다! 전 우제트에게 알린다, 목표 극복 실패! 전원 퇴출!
   źródło: PersonalityVoiceDlg/Voice_Outis_LCA_11114.json :: dataList[id=battle_defeat_11114_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: But I checked every piece of equipment for failure... How did these—dammit! We can't handle these targets with faulty equipment! Alerting all Udjat stations! Obstacle insurmountable! Extract, extract now!
   PL: Przecież wszystko sprawdziłam, to… kh!\nNa nich nie da się iść z uszkodzoną bronią! Do wszystkich Udjat: celu nie da się pokonać! Wszyscy się wycofać!

## [000] The House of Spiders: The Middle Nursefather — Outis — 거미집 중지 아비
- ID Tożsamości: `11115` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 91 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Burn, Bleed

109. [Karta Tożsamości — tytuł] 거미집\n중지 아비
   źródło: Personalities.json :: dataList[id=11115].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Middle Nursefather
   PL: Dom Pająków:\nOjciec Środkowego Palca
110. [Karta Tożsamości — nazwa] 오티스
   źródło: Personalities.json :: dataList[id=11115].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Karta Tożsamości — nazwa z tytułem] 오티스
   źródło: Personalities.json :: dataList[id=11115].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Karta Tożsamości — opis] 오티스의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=11115].desc
   limit: do 120 znaków
   EN: Outis's 15th Identity
   PL: Piętnasta Tożsamość Outis
113. [Umiejętność 1 (×3) (ulepszenia 1–4) — nazwa] 짓밟기
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=1].name ; dataList[id=1111501].levelList[level=2].name ; dataList[id=1111501].levelList[level=3].name ; dataList[id=1111501].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Stomping
   PL: Deptanie
114. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 5 SP
   PL: [WhenUse] Odzyskuje 5 pkt Poczytalności
115. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
116. [Umiejętność 1 (×3) (ulepszenia 1–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1111501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1111501].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
117. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)</style>\n[WhenUse] Heal 5 SP
   PL: <style="highlight">Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Odzyskuje 5 pkt Poczytalności
118. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +<style="highlight">2</style>)
119. [Umiejętność 1 (×3) (ulepszenie 3) — opis] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n<style="highlight">[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘배떼지를 갈라주지’로 발동됨</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=3].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n<style="highlight">[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "I'll Gut You Like a Fish"</style>\n[WhenUse] Heal 5 SP
   PL: Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n<style="highlight">[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Wypatroszę cię jak rybę’</style>\n[WhenUse] Odzyskuje 5 pkt Poczytalności
120. [Umiejętność 1 (×3) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1111501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)<style="highlight"></style>
121. [Umiejętność 1 (×3) (ulepszenie 3) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 다음 턴에 [Binding] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Binding] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], nakłada na następną turę: [Binding] 1 (1 raz na turę)</style>
122. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘배떼지를 갈라주지’로 발동됨\n<style="highlight">[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 2코인이 [SuperCoin]으로 변경됨</style>\n[WhenUse] 자신의 정신력 5 회복
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse], [ReinforcedTattooSpiderOutis], [SuperCoin]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "I'll Gut You Like a Fish"\n<style="highlight">[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], convert Coin 2 into [SuperCoin]</style>\n[WhenUse] Heal 5 SP
   PL: Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Wypatroszę cię jak rybę’\n<style="highlight">[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis], 2. moneta zmienia się w: [SuperCoin]</style>\n[WhenUse] Odzyskuje 5 pkt Poczytalności
123. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 흐트러짐 손상 5</style>
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Raise Stagger Threshold by 5</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje 5 pkt obrażeń przełamania</style>
124. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 다음 턴에 [Binding] 1 부여 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Binding] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], nakłada na następną turę: [Binding] 1 (1 raz na turę)<style="highlight"></style>
125. [Umiejętność 2 (×2) (ulepszenia 1–4) — nazwa] 고작 이거에 부서지지 말라고!
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=1].name ; dataList[id=1111502].levelList[level=2].name ; dataList[id=1111502].levelList[level=3].name ; dataList[id=1111502].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 60 znaków
   EN: Don't Let Somethin' Like This Break You!
   PL: Nie daj się złamać byle czemu!
126. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis] 상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [MiddleFatherSwordTwoOutis], [Laceration], [Combustion], [Aggro]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [Aggro] = 도발치 / Aggro
   EN: [WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: [WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[WhenUse] W następnej turze [Aggro] tego slotu +5
127. [Umiejętność 2 (×2) (ulepszenia 1–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1111502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1111502].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1111502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność 2 (×2) (ulepszenia 1–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1111502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1111502].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność 2 (×2) (ulepszenia 1–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1111502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1111502].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1111502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis] 상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=2].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse], [MiddleFatherSwordTwoOutis], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [Aggro] = 도발치 / Aggro
   EN: <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)</style>\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: <style="highlight">Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[WhenUse] W następnej turze [Aggro] tego slotu +5
131. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Binding] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [Binding] 1 (1 raz na turę)</style>
132. [Umiejętność 2 (×2) (ulepszenie 3) — opis] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n<style="highlight">[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘칼빵’으로 발동됨</style>\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis]<style="highlight"> 또는 [MiddleFatherSwordThreeOutis] </style>상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=3].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThreeOutis] = 2단계 봉인 해제 / Second Seal Removed; [Aggro] = 도발치 / Aggro
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n<style="highlight">[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "Gut Stab"</style>\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] <style="highlight">or [MiddleFatherSwordThreeOutis]</style> stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n<style="highlight">[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Kosa w bebechy’</style>\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis]<style="highlight"> lub [MiddleFatherSwordThreeOutis] </style>, przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[WhenUse] W następnej turze [Aggro] tego slotu +5
133. [Umiejętność 2 (×2) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1111502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1 (1 raz na turę)<style="highlight"></style>
134. [Umiejętność 2 (×2) (ulepszenie 3) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합)%만큼 타격 피해 (최대 20%)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], deal Blunt damage equal to ([Combustion] on target + [Laceration] on target)% of this Coin's final damage (max 20%)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], zadaje obrażenia od Uderzenia równe (suma efektów [Combustion] i [Laceration] celu)% końcowych obrażeń tej monety (maks. 20%)</style>
135. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘칼빵’으로 발동됨\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n<style="highlight">[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]만큼 3코인부터 [SuperCoin]으로 변경됨</style>\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis] 또는 [MiddleFatherSwordThreeOutis] 상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=4].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse], [ReinforcedTattooSpiderOutis], [SuperCoin], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed …
   EN: Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "Gut Stab"\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n<style="highlight">[WhenUse] Convert this Skill's Coins equal to [ReinforcedTattooSpiderOutis] on this unit into [SuperCoin]s, beginning with Coin 3</style>\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] or [MiddleFatherSwordThreeOutis] stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: Za każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Kosa w bebechy’\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n<style="highlight">[WhenUse] Począwszy od 3. monety tyle monet, ile wynosi efekt [ReinforcedTattooSpiderOutis] na sobie, zmienia się w: [SuperCoin]</style>\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis] lub [MiddleFatherSwordThreeOutis], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[WhenUse] W następnej turze [Aggro] tego slotu +5
136. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Paralysis] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1 (1 raz na turę)</style>
137. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합)%만큼 타격 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], deal Blunt damage equal to ([Combustion] on target + [Laceration] on target)% of this Coin's final damage (max 20%)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], zadaje obrażenia od Uderzenia równe (suma efektów [Combustion] i [Laceration] celu)% końcowych obrażeń tej monety (maks. 20%)<style="highlight"></style>
138. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 원한 스탬핑
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].name ; dataList[id=1111503].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Stamp of Vengeance
   PL: Stempel zemsty
139. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘즉결처형’으로 발동됨\n[WhenUse] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis] 또는 [MiddleFatherSwordThreeOutis] 상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse], [ReinforcedTattooSpiderOutis], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [EndSkill], [ResentmentSpiderOutis]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThreeOutis] = 2단계 봉인 해제 / Second Seal Removed …
   EN: Final Power +1 for every 4 ([Combustion] + [Laceration]) on target (max 3)\n[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "Complete and Total Extermination"\n[WhenUse] This Skill gains Offense Level equal to (highest Reson.) (max 6)\n[WhenUse] Final Power +1 for every [ReinforcedTattooSpiderOutis] on self (max 3)\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] or [MiddleFatherSwordThreeOutis] stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[EndSkill] Consume all [ResentmentSpiderOutis] on self
   PL: Za każde 4 sumy efektów [Combustion] i [Laceration] celu: moc końcowa +1 (maks. 3)\n[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Doraźna egzekucja’\n[WhenUse] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)\n[WhenUse] Za każdy punkt efektu [ReinforcedTattooSpiderOutis] na sobie: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis] lub [MiddleFatherSwordThreeOutis], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[EndSkill] Zużywa w całości: [ResentmentSpiderOutis]
140. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
141. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
142. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1111503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1111503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
144. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1111503].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n<style="highlight">질투 완전 공명의 수가 6 이상이면, 코인 위력 +1</style>\n[BeforeUse] 자신의 검이 [MiddleFatherSwordFourOutis] 상태면, ‘즉결처형’으로 발동됨\n[WhenUse] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]당 최종 위력 +1 (최대 3)\n<style="highlight">[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]만큼 3코인부터 [SuperCoin]으로 변경됨</style>\n[WhenUse] 자신의 검이 [MiddleFatherSwordTwoOutis] 또는 [MiddleFatherSwordThreeOutis] 상태면, 이 스킬의 코인 적중 시 스킬에서 기본으로 부여하는 [Laceration]만큼 [Combustion] 부여\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모\n<style="highlight">[EndSkill] 이 스킬을 반격 스킬로 발동했으면, 다음 턴에 [HitDamageUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=4].desc
   limit: do 1080 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [BeforeUse], [MiddleFatherSwordFourOutis], [WhenUse], [ReinforcedTattooSpiderOutis], [SuperCoin], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [EndSkill], [ResentmentSpiderOutis], [HitDamageUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [BeforeUse] = [사용전] / [Before Use]; [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed …
   EN: Final Power +1 for every 4 ([Combustion] + [Laceration]) on target (max 3)\n<style="highlight">At 6+ Envy A-Reson., Coin Power +1</style>\n[BeforeUse] If this unit has [MiddleFatherSwordFourOutis], activate as "Complete and Total Extermination"\n[WhenUse] This Skill gains Offense Level equal to (highest Reson.) (max 6)\n[WhenUse] Final Power +1 for every [ReinforcedTattooSpiderOutis] on self (max 3)\n<style="highlight">[WhenUse] Convert this Skill's Coins into [SuperCoin]s equal to [ReinforcedTattooSpiderOutis] on this unit, beginning with Coin 3</style>\n[WhenUse] If this unit's sword is at [MiddleFatherSwordTwoOutis] or [MiddleFatherSwordThreeOutis] stage, inflict [Combustion] by the base amount of [Laceration] the Skill inflicts On Coin Hit\n[EndSkill] Consume all [ResentmentSpiderOutis] on self\n<style="highlight">[EndSkill] If this Skill was activated as a Counter Skill, gain 1 [HitDamageUp] next turn (once per turn)</style>
   PL: Za każde 4 sumy efektów [Combustion] i [Laceration] celu: moc końcowa +1 (maks. 3)\n<style="highlight">Jeśli liczba pełnych rezonansów Zazdrości wynosi co najmniej 6: moc monety +1</style>\n[BeforeUse] Jeśli miecz ma efekt [MiddleFatherSwordFourOutis], aktywuje się jako ‘Doraźna egzekucja’\n[WhenUse] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)\n[WhenUse] Za każdy punkt efektu [ReinforcedTattooSpiderOutis] na sobie: moc końcowa +1 (maks. 3)\n<style="highlight">[WhenUse] Począwszy od 3. monety tyle monet, ile wynosi efekt [ReinforcedTattooSpiderOutis] na sobie, zmienia się w: [SuperCoin]</style>\n[WhenUse] Jeśli miecz ma efekt [MiddleFatherSwordTwoOutis] lub [MiddleFatherSwordThreeOutis], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Combustion] o wartości równej efektowi [Laceration] nakładanemu przez tę umiejętność\n[EndSkill] Zużywa w całości: [ResentmentSpiderOutis]\n<style="highlight">[EndSkill] Jeśli tej umiejętności użyto jako Kontry, zyskuje na następną turę: [HitDamageUp] 1 (1 raz na turę)</style>
146. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_personality-11.json :: dataList[id=1111503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">3</style>
147. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 배떼지를 갈라주지
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].name ; dataList[id=1111505].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: I'll Gut You Like a Fish
   PL: Wypatroszę cię jak rybę
148. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[BeforeAttack] 이 스킬의 코인 수만큼 [Combustion] 얻음\n[EndSkill] 자신의 정신력 5 감소
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFourOutis], [Combustion], [Laceration], [WhenUse], [BeforeAttack], [EndSkill]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\nCoin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n[BeforeAttack] Gain [Combustion] equal to the number of Coins in this Skill\n[EndSkill] Lose 5 SP
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\nZa każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[BeforeAttack] Zyskuje efekt [Combustion] o wartości równej liczbie monet tej umiejętności\n[EndSkill] Traci 5 pkt Poczytalności
149. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1111505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1111505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
151. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5
   PL: [OnSucceedAttack] Zadaje 5 pkt obrażeń przełamania
152. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111505].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여, [Combustion] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1111505].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 4, [Combustion] (licznik +2)
154. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Binding] next turn (once per turn)
   PL: [OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], nakłada na następną turę: [Binding] 1 (1 raz na turę)
155. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n대상의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n<style="highlight">[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 이 스킬의 코인 적중시 [Laceration] 위력 1 부여</style>\n[BeforeAttack] 이 스킬의 코인 수만큼 [Combustion] 얻음\n[EndSkill] 자신의 정신력 5 감소
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=4].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MiddleFatherSwordFourOutis], [Combustion], [Laceration], [WhenUse], [ReinforcedTattooSpiderOutis], [BeforeAttack], [EndSkill]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\nCoin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n<style="highlight">[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Laceration] On Coin Hit</style>\n[BeforeAttack] Gain [Combustion] equal to the number of Coins in this Skill\n[EndSkill] Lose 5 SP
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\nZa każde 6 sumy efektów [Combustion] i [Laceration] celu: moc monety +1 (maks. 2)\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n<style="highlight">[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis], przy trafieniu monetą tej umiejętności nakłada: [Laceration] 1</style>\n[BeforeAttack] Zyskuje efekt [Combustion] o wartości równej liczbie monet tej umiejętności\n[EndSkill] Traci 5 pkt Poczytalności
156. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 흐트러짐 손상 <style="highlight">10</style>
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by <style="highlight">10</style>
   PL: [OnSucceedAttack] Zadaje <style="highlight">10</style> pkt obrażeń przełamania
157. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 다음 턴에 [Binding] 1<style="highlight">, [Paralysis] 1</style> 부여 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ReinforcedTattooSpiderOutis], [Binding], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Binding] <style="highlight">and 1 [Paralysis]</style> next turn (once per turn)
   PL: [OnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderOutis], nakłada na następną turę: [Binding] 1<style="highlight">, [Paralysis] 1</style> (1 raz na turę)
158. [Umiejętność 5 (×0) (ulepszenia 3–4) — nazwa] 칼빵 [레바테인]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].name ; dataList[id=1111506].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 3 · monety: 5 (+3)
   limit: do 40 znaków
   EN: Gut Stab [Lævateinn]
   PL: Kosa w bebechy [Lævateinn]
159. [Umiejętność 5 (×0) (ulepszenia 3–4) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n대상의 [Combustion]과 [Laceration]의 합이 4 이상이면, 최종 위력 +1\n[WhenUse] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 다음 턴에 이 슬롯이 [Aggro] 5를 얻음\n[BeforeAttack] 이 스킬의 코인 수만큼 [Combustion] 얻음\n[EndSkill] 자신의 정신력 5 감소
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].desc ; dataList[id=1111506].levelList[level=4].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFourOutis], [Combustion], [Laceration], [WhenUse], [Aggro], [BeforeAttack], [EndSkill]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\nIf target has 4+ ([Combustion] + [Laceration]), Final Power +1\n[WhenUse] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn\n[BeforeAttack] Gain [Combustion] equal to the number of Coins in this Skill\n[EndSkill] Lose 5 SP
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\nJeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 4: moc końcowa +1\n[WhenUse] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] W następnej turze [Aggro] tego slotu +5\n[BeforeAttack] Zyskuje efekt [Combustion] o wartości równej liczbie monet tej umiejętności\n[EndSkill] Traci 5 pkt Poczytalności
160. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1111506].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
162. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111506].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1111506].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1111506].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
166. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1111506].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1111506].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#4].coindescs[#0].desc ; dataList[id=1111506].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=3].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1 (1 raz na turę)
170. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">4</style> 부여
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">4</style>
171. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">4</style> 부여
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">4</style>
172. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1<style="highlight">, [Paralysis] 1</style> 부여 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111506].levelList[level=4].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Binding] <style="highlight">and 1 [Paralysis]</style> next turn (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1<style="highlight">, [Paralysis] 1</style> (1 raz na turę)
173. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 즉결처형 [레바테인]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].name ; dataList[id=1111507].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 5 (+3)
   limit: do 60 znaków
   EN: Complete and Total Extermination [Lævateinn]
   PL: Doraźna egzekucja [Lævateinn]
174. [Umiejętność 6 (×0) (ulepszenie 3) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n대상의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n대상의 [Combustion]과 [Laceration]의 합만큼 피해량이 증가 (최대 20%)\n[WhenUse] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 코인 위력 +1\n[BeforeAttack] 이 스킬의 코인 수만큼 [Combustion] 얻음\n[EndSkill] 자신의 정신력 5 감소\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFourOutis], [Combustion], [Laceration], [WhenUse], [ReinforcedTattooSpiderOutis], [BeforeAttack], [EndSkill], [ResentmentSpiderOutis]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpiderOutis] = 중지 - 원한 / The Middle - Grudge
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\nFinal Power +1 for every 4 ([Combustion] + [Laceration]) on target (max 3)\nDeal +1% damage for every 1 ([Combustion] + [Laceration]) on target (max 20%)\n[WhenUse] This Skill gains Offense Level equal to (highest Reson.) (max 6)\n[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], Coin Power +1\n[BeforeAttack] Gain [Combustion] equal to the number of Coins of this Skill\n[EndSkill] Lose 5 SP\n[EndSkill] Consume all [ResentmentSpiderOutis] on self
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\nZa każde 4 sumy efektów [Combustion] i [Laceration] celu: moc końcowa +1 (maks. 3)\nObrażenia rosną o sumę efektów [Combustion] i [Laceration] celu w procentach (maks. 20%)\n[WhenUse] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis]: moc monety +1\n[BeforeAttack] Zyskuje efekt [Combustion] o wartości równej liczbie monet tej umiejętności\n[EndSkill] Traci 5 pkt Poczytalności\n[EndSkill] Zużywa w całości: [ResentmentSpiderOutis]
175. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1111507].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1111507].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1111507].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
179. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1111507].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1111507].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1111507].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#4].coindescs[#0].desc ; dataList[id=1111507].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합)%만큼 관통 피해 (최대 25%)
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#4].coindescs[#1].desc ; dataList[id=1111507].levelList[level=4].coinlist[#4].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal Pierce damage equal to ([Combustion] on target + [Laceration] on target)% of this Coin's final damage (max 25%)
   PL: [OnSucceedAttack] Zadaje obrażenia od Przebicia równe (suma efektów [Combustion] i [Laceration] celu)% końcowych obrażeń tej monety (maks. 25%)
185. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합)%만큼 타격 피해 (최대 25%)
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=3].coinlist[#4].coindescs[#2].desc ; dataList[id=1111507].levelList[level=4].coinlist[#4].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal Blunt damage equal to ([Combustion] on target + [Laceration] on target)% of this Coin's final damage (max 25%)
   PL: [OnSucceedAttack] Zadaje obrażenia od Uderzenia równe (suma efektów [Combustion] i [Laceration] celu)% końcowych obrażeń tej monety (maks. 25%)
186. [Umiejętność 6 (×0) (ulepszenie 4) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n대상의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n대상의 [Combustion]과 [Laceration]의 합만큼 피해량이 증가 (최대 <style="highlight">40%</style>)\n[WhenUse] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 이 스킬의 코인 적중시 [Laceration] 위력 1 부여</style>\n[BeforeAttack] 이 스킬의 코인 수만큼 [Combustion] 얻음\n[EndSkill] 자신의 정신력 5 감소\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모\n<style="highlight">[EndSkill] 이 스킬을 반격 스킬로 발동했으면, 다음 턴에 [HitDamageUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=4].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MiddleFatherSwordFourOutis], [Combustion], [Laceration], [WhenUse], [ReinforcedTattooSpiderOutis], [BeforeAttack], [EndSkill], [ResentmentSpiderOutis], [HitDamageUp]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpiderOutis] = 중지 - 원한 / The Middle - Grudge …
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\nFinal Power +1 for every 4 ([Combustion] + [Laceration]) on target (max 3)\nDeal +1% damage for every 1 ([Combustion] + [Laceration]) on target (max <style="highlight">40%</style>)\n[WhenUse] This Skill gains Offense Level equal to (highest Reson.) (max 6)\n[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], Coin Power +1\n<style="highlight">[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], inflict 1 [Laceration] Potency On Coin Hit</style>\n[BeforeAttack] Gain [Combustion] equal to the number of Coins of this Skill\n[EndSkill] Lose 5 SP\n[EndSkill] Consume all [ResentmentSpiderOutis] on self\n<style="highlight">[EndSkill] If this Skill was activated as a Counter Skill, gain 1 [HitDamageUp] next turn (once per turn)</style>
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\nZa każde 4 sumy efektów [Combustion] i [Laceration] celu: moc końcowa +1 (maks. 3)\nObrażenia rosną o sumę efektów [Combustion] i [Laceration] celu w procentach (maks. <style="highlight">40%</style>)\n[WhenUse] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis]: moc monety +1\n<style="highlight">[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis], przy trafieniu monetą tej umiejętności nakłada: [Laceration] 1</style>\n[BeforeAttack] Zyskuje efekt [Combustion] o wartości równej liczbie monet tej umiejętności\n[EndSkill] Traci 5 pkt Poczytalności\n[EndSkill] Zużywa w całości: [ResentmentSpiderOutis]\n<style="highlight">[EndSkill] Jeśli tej umiejętności użyto jako Kontry, zyskuje na następną turę: [HitDamageUp] 1 (1 raz na turę)</style>
187. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">4</style> 부여
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
189. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합 x 2)%만큼 참격 피해 (최대 50%)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Deal Slash damage equal to (([Combustion] on target + [Laceration] on target) x 2)% of this Coin's final damage (max 50%)</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje obrażenia od Cięcia równe (suma efektów [Combustion] i [Laceration] celu x 2)% końcowych obrażeń tej monety (maks. 50%)</style>
190. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion]과 [Laceration]의 합 x 2)%만큼 참격 피해 (최대 50%)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111507].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Umiejętność 7 (×0) (ulepszenia 1,3) — nazwa] 포장을 뜯어볼까
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].name ; dataList[id=1111508].levelList[level=3].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Time to Unpack!
   PL: Pora rozpakować!
192. [Umiejętność 7 (×0) (ulepszenie 1) — opis] 이 스킬은 외부 효과로 재사용할 수 없음\n[EndSkill] 현재 검의 상태를 다음 상태로 변경함
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: External effects cannot trigger this Skill to be Reused\n[EndSkill] Remove a seal from the sword
   PL: Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\n[EndSkill] Miecz przechodzi w następny stan
193. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1111508].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1111508].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
195. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1111508].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1111508].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
197. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1111508].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1111508].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
199. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=1111508].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Umiejętność 7 (×0) (ulepszenia 1,3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [VioletTakeDamageUp] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=1111508].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VioletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VioletTakeDamageUp] = 질투 취약 / Envy Fragility
   EN: [OnSucceedAttack] Inflict 2 [VioletTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [VioletTakeDamageUp] 2
201. [Umiejętność 7 (×0) (ulepszenie 3) — opis] 이 스킬은 외부 효과로 재사용할 수 없음\n<style="highlight">[WhenUse] 자신에게 [ReinforcedTattooSpiderOutis]이 있으면, 이 스킬의 코인 적중시 각 코인 최종 피해량의 25%만큼 참격 피해</style>\n[EndSkill] 현재 검의 상태를 다음 상태로 변경함
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=3].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ReinforcedTattooSpiderOutis], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: External effects cannot trigger this Skill to be Reused\n<style="highlight">[WhenUse] If this unit has [ReinforcedTattooSpiderOutis], deal Slash damage equal to (25% of each Coin's final damage) On Coin Hit</style>\n[EndSkill] Remove a seal from the sword
   PL: Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\n<style="highlight">[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderOutis], każde trafienie monetą tej umiejętności zadaje obrażenia od Cięcia równe 25% końcowych obrażeń monety</style>\n[EndSkill] Miecz przechodzi w następny stan
202. [Umiejętność 8 (×0) (ulepszenie 3) — nazwa] 가족을 위해 희생하는 딸램의 마음, 잊지 않고 갚아주지
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 16 · monety: 1 (+2)
   limit: do 80 znaków
   EN: Good Girl. Your Sacrifice for the Family Won't Be Forgotten.
   PL: Grzeczna córcia. Nie zapomnę ci poświęcenia dla rodziny.
203. [Umiejętność 8 (×0) (ulepszenie 3) — opis] [MiddleFatherSwordFourOutis] 전용 스킬\n[CantDuel]\n[CantChangeTarget]\n이 스킬은 외부 효과로 재사용할 수 없고 수비 스킬을 발동 시키지 않음\n메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ReinforcedTattooSpiderOutis]당 최종 위력 +1, 피해량 +10% (최대 3, 100%)\n[WhenUse] 공격 대상 중 거미집 중지 제자 이스마엘이 있으면, 피해량 +100%\n[EndSkill] 자신의 [ResentmentSpiderOutis] 전부 소모, [ResentmentSpiderOutis] 5 얻음\n[EndSkill] 공격 대상인 아군이 사망했으면, [ResentmentSpiderOutis] 10 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFourOutis], [CantDuel], [CantChangeTarget], [Combustion], [Laceration], [WhenUse], [ReinforcedTattooSpiderOutis], [EndSkill], [ResentmentSpiderOutis]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [MiddleFatherSwordFourOutis] Exclusive Skill\n[CantDuel]\n[CantChangeTarget]\nExternal effects cannot trigger this Skill to be Reused, and this Skill does not trigger Defense Skills\nFinal Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 3)\n[WhenUse] Final Power +1 and deal +10% damage for every [ReinforcedTattooSpiderOutis] on self (max 3, max 100%)\n[WhenUse] If The House of Spiders: The Middle Apprentice Ishmael is among targets, deal +100% damage\n[EndSkill] Consume all [ResentmentSpiderOutis] on self and gain 5 [ResentmentSpiderOutis]\n[EndSkill] If a targeted ally is killed, gain 10 [ResentmentSpiderOutis]
   PL: Umiejętność tylko dla efektu [MiddleFatherSwordFourOutis]\n[CantDuel]\n[CantChangeTarget]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów i nie uruchamia ona umiejętności obronnych\nZa każde 4 sumy efektów [Combustion] i [Laceration] głównego celu: moc końcowa +1 (maks. 3)\n[WhenUse] Za każdy punkt efektu [ReinforcedTattooSpiderOutis] na sobie: moc końcowa +1, obrażenia +10% (maks. 3, 100%)\n[WhenUse] Jeśli wśród celów jest Uczeń Środkowego Palca z Domu Pająków Ishmael: obrażenia +100%\n[EndSkill] Zużywa w całości: [ResentmentSpiderOutis], zyskuje: [ResentmentSpiderOutis] 5\n[EndSkill] Jeśli sojusznik będący celem ataku ginie, zyskuje: [ResentmentSpiderOutis] 10
204. [Umiejętność 8 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność 8 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] 대상의 타격 내성이 보통(1.0) 미만이면, 보통(1.0)으로 취급
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target's Blunt Res. is below "Normal" (1.0), treat it as "Normal" (1.0)
   PL: Jeśli odporność celu na Uderzenie jest poniżej Normy (1,0), liczy się jak Norma (1,0)
206. [Umiejętność 8 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3, [Combustion] (licznik +2)
207. [Umiejętność 8 (×0) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3, [Laceration] (licznik +2)
208. [Umiejętność 8 (×0) (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 100%만큼 타격 피해
   źródło: Skills_personality-11.json :: dataList[id=1111509].levelList[level=3].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Blunt damage equal to (100% of this Coin's final damage)
   PL: [OnSucceedAttack] Zadaje obrażenia od Uderzenia równe 100% końcowych obrażeń tej monety
209. [Obrona (ulepszenia 1,4) — nazwa] 규칙 위반
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=1].name ; dataList[id=1111504].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Rule Violation
   PL: Złamanie zasad
210. [Obrona (ulepszenie 1) — opis] [StartBattle] 잃은 체력의 15%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 15% of missing HP as Shield (once per turn)
   PL: [StartBattle] Zyskuje Tarczę równą 15% utraconego HP (1 raz na turę)
211. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1111504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
212. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 회복 5
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 5
213. [Obrona (ulepszenie 4) — opis] <style="highlight">[StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’을 사용함 (조작 패널의 왼쪽 슬롯부터 발동. 턴당 최대 2회 발동)</style>\n[StartBattle] 잃은 체력의 <style="highlight">30%</style>만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, <noparse>, </noparse>, </style>, \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: <style="highlight">[StartBattle] At 6+ sum of Envy A-Reson., use "Stamp of Vengeance" or "Complete and Total Extermination" as Counter (activates from the leftmost Skill Slot; activates 2 times per turn)</style>\n[StartBattle] Gain <style="highlight">30%</style> of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Jeśli suma pełnych rezonansów Zazdrości wynosi co najmniej 6, kontruje przez ‘Stempel <noparse>zemsty</noparse>’ lub ‘Doraźna egzekucja’ (od lewego slotu panelu. Maks. 2 razy na turę)</style>\n[StartBattle] Zyskuje Tarczę równą <style="highlight">30%</style> utraconego HP (1 raz na turę)
214. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 회복 <style="highlight">10</style>
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by <style="highlight">10</style>
   PL: [OnSucceedAttack] Obniża własny próg przełamania o <style="highlight">10</style>
215. [Pasywka bojowa (od ulepszenia 1) — nazwa] 피와 불의 냄새
   źródło: Passives.json :: dataList[id=1111502].name
   limit: do 40 znaków
   EN: Smell of Blood and Fire
   PL: Woń krwi i ognia
216. [Pasywka bojowa (od ulepszenia 1) — opis] 이 인격은 [Combustion], [Laceration]을 부여하는 인격으로 취급됨.\n자신의 검이 [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis] 상태면, [Laceration]을 부여하는 스킬이 이 효과로 인해서 [Combustion]과 [Laceration]을 부여하는 스킬로 취급됨.
   źródło: Passives.json :: dataList[id=1111502].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThreeOutis] = 2단계 봉인 해제 / Second Seal Removed
   EN: This unit is considered as an "Identity that inflicts [Combustion] and [Laceration]"\nIf this unit's sword has [MiddleFatherSwordTwoOutis] or [MiddleFatherSwordThreeOutis], Skills that inflict [Laceration] are considered as Skills that inflict both [Combustion] and [Laceration]
   PL: Ta Tożsamość liczy się jako nakładająca: [Combustion], [Laceration].\nJeśli miecz ma efekt [MiddleFatherSwordTwoOutis] lub [MiddleFatherSwordThreeOutis], umiejętności nakładające [Laceration] liczą się przez to jako umiejętności nakładające [Combustion] i [Laceration].
217. [Pasywka bojowa (od ulepszenia 1) — nazwa] 봉인된 검 [레바테인]
   źródło: Passives.json :: dataList[id=1111503].name
   limit: do 40 znaków
   EN: Sealed Sword [Lævateinn]
   PL: Zapieczętowany miecz [Lævateinn]
218. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n자신의 체력이 80% 미만이면, 자신의 스킬 종료시 ‘포장을 뜯어볼까’로 일방 공격해 [MiddleFatherSwordOneOutis]을 [MiddleFatherSwordTwoOutis]로 변경함
   źródło: Passives.json :: dataList[id=1111503].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordOneOutis], [MiddleFatherSwordTwoOutis]
   znaczenie tagów: [MiddleFatherSwordOneOutis] = 봉인된 검 / Sealed Sword; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\nAt less than 80% HP, use "Time to Unpack!" as an Unopposed Attack at Skill End, converting [MiddleFatherSwordOneOutis] into [MiddleFatherSwordTwoOutis]
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [MiddleFatherSwordOneOutis]\n\nJeśli HP jest poniżej 80%, po zakończeniu własnej umiejętności atakuje jednostronnie przez ‘Pora rozpakować!’ i zmienia [MiddleFatherSwordOneOutis] na: [MiddleFatherSwordTwoOutis]
219. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] “도시 깊은 곳에 있는 유적. 어느 깊이를 지나고 나면, 그 아래는 도시에 속하지 않는다. 이것은 그러한 유적에서 종말을 기다리던 존재들 중 하나가 휘둘렀다는 검의 편린이자, 그 힘 전부가 잠들어 있는 잔재다.\n…라고 말씀해주셨죠. 그 전설대로, 정말 멋진 검입니다. 형님, 누님.”
   źródło: Passives.json :: dataList[id=1111503].flavor
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Buried in the deepest reaches of the City are the Ruins. Delve past a certain depth, and you are no longer in the City. This is a shard of a sword once wielded by one of the endwatchers who inhabited the Ruins, awaiting the coming apocalypse. Only a fragment, but within it their immense power lies slumbering—untouched, unmarred.\n... So you once told me. Yes, my elder Siblings. This legendary sword is indeed quite badass."
   PL: “W głębi Miasta spoczywają Ruiny. Po przekroczeniu pewnej głębokości to, co leży niżej, nie należy już do Miasta. Oto odprysk miecza, którym ponoć władał jeden z bytów czekających w takich Ruinach na koniec świata, a zarazem pozostałość, w której drzemie cała jego moc.\n…Tak mi mówiliście. I rzeczywiście, jak w tej legendzie: wspaniały miecz. Wielki Bracie, Wielka Siostro.”
220. [Pasywka bojowa (od ulepszenia 1) — nazwa] 자식 교육
   źródło: Passives.json :: dataList[id=1111504].name
   limit: do 40 znaków
   EN: Parenting
   PL: Wychowanie dzieci
221. [Pasywka bojowa (od ulepszenia 1) — opis] 거미집 중지 제자 이스마엘이 자신과 함께 전장에 있으면, 아래 효과 발동\n- 자신의 합 승리시 [DaughterEducationSpiderOutis] 1 얻음 (턴당 1회, 해당 턴에 자신이 처음 사용한 스킬이면, 추가로 1 얻음)\n- 자신의 스킬 적중시 [DaughterEducationSpiderOutis] 1 얻음 (턴당 1회, 파괴된 코인일 경우 얻지 않음)\n\n【거미집 중지 제자 이스마엘 전용 효과】\n- 이스마엘이 합 승리시 [GotAComplimentIshmael] 1 얻음 (턴당 1회, 해당 턴에 이스마엘이 처음 사용한 스킬이면, 추가로 1 얻음)\n- 이스마엘이 스킬 적중시 [GotAComplimentIshmael] 1 얻음 (턴당 1회, 파괴된 코인일 경우 얻지 않음, 해당 스킬이 반격으로 사용한 스킬 3이면, 추가로 1 얻음)
   źródło: Passives.json :: dataList[id=1111504].desc
   limit: do 1220 znaków
   tokeny: zachowaj dokładnie: \n, [DaughterEducationSpiderOutis], [GotAComplimentIshmael]
   znaczenie tagów: [DaughterEducationSpiderOutis] = 잘 봐둬라 딸! / Check This Out, Kiddo!; [GotAComplimentIshmael] = 칭찬 받았다! / I Got Praised!
   EN: If The House of Spiders: The Middle Apprentice Ishmael is on the field alongside this unit, activate the following effects:\n- On Clash Win, gain 1 [DaughterEducationSpiderOutis] (once per turn; if it was the first Skill this unit used in that turn, gain 1 additional [DaughterEducationSpiderOutis])\n- On Hit using a Skill, gain 1 [DaughterEducationSpiderOutis] (once per turn; does not gain [DaughterEducationSpiderOutis] from using Cracked Coins)\n\n【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】\n- When Ishmael wins a Clash, Ishmael gains 1 [GotAComplimentIshmael] (once per turn; if it was the first Skill Ishmael used in that turn, Ishmael gains 1 additional [GotAComplimentIshmael])\n- On Hit using Ishmael's Skill, Ishmael gains 1 [GotAComplimentIshmael] (once per turn; does not gain [GotAComplimentIshmael] from using Cracked Coins; if the Skill that hit was Skill 3 activated as a Counter, gain 1 additional [GotAComplimentIshmael])
   PL: Jeśli na polu walki jest Uczeń Środkowego Palca z Domu Pająków Ishmael, działają poniższe efekty\n- Po wygranym starciu zyskuje: [DaughterEducationSpiderOutis] 1 (1 raz na turę; jeśli to pierwsza użyta w tej turze umiejętność, dodatkowo 1)\n- Po trafieniu umiejętnością zyskuje: [DaughterEducationSpiderOutis] 1 (1 raz na turę; nie przy zniszczonej monecie)\n\n[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]\n- Gdy Ishmael wygrywa starcie, zyskuje: [GotAComplimentIshmael] 1 (1 raz na turę; jeśli to pierwsza użyta przez nią w tej turze umiejętność, dodatkowo 1)\n- Gdy Ishmael trafia umiejętnością, zyskuje: [GotAComplimentIshmael] 1 (1 raz na turę; nie przy zniszczonej monecie; jeśli to Umiejętność 3 użyta jako Kontra, dodatkowo 1)
222. [Pasywka bojowa (od ulepszenia 1) — nazwa] 재회[再会] - 중지
   źródło: Passives.json :: dataList[id=1111505].name
   limit: do 40 znaków
   EN: Saikai [再会] - The Middle
   PL: Ponowne spotkanie - Środkowy Palec
223. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 시작시 사망한 상태거나 전투 중 사망 시, 거미집의 검 료슈가 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 받는 피해 -20%\n- 피격 시 [AttackUp] 1 얻음 (턴당 2회)
   źródło: Passives.json :: dataList[id=1111505].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [SojiRyoshuEchoPast], [AttackUp]
   znaczenie tagów: [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- Take -20% damage\n- When hit, gain 1 [AttackUp] (2 times per turn)
   PL: Gdy na początku etapu jest martwa lub ginie w walce, Ryōshū, Ostrze Domu Pająków, zyskuje:\n- Zyskuje: [SojiRyoshuEchoPast] 1\n- Otrzymywane obrażenia -20%\n- Po przyjęciu ciosu zyskuje: [AttackUp] 1 (2 razy na turę)
224. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — nazwa] 앙갚음 장부 - 거미집 특별 조항
   źródło: Passives.json :: dataList[id=1111501].name
   limit: do 80 znaków
   EN: Book of Vengeance - The House of Spiders Special Clause
   PL: Księga zemsty - klauzula specjalna Domu Pająków
225. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — opis] 턴 종료시\n- 해당 턴에 아군에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBook]을 부여\n- 해당 턴에 자신에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBookSpiderOutis]을 부여\n\n전투 시작 시 질투 공명 1당 [ResentmentSpiderOutis] 1 얻음 (최대 7)\n\n전투 중 아래 조건 만족 시 [ResentmentSpiderOutis] 2 얻음\n- 자신이 다른 캐릭터의 스킬로 피격 시 (턴당 2회)\n- 거미집 중지 제자 이스마엘이 다른 캐릭터의 스킬로 피격 시 (턴당 1회)\n\n전투 중 아래 조건을 만족 시 [ResentmentSpiderOutis] 1 얻음 (자신 및 거미집 중지 제자 이스마엘은 대상에서 제외)\n- 중지 소속 아군이 다른 캐릭터의 스킬로 피격 시 (인격별 턴당 1회)\n- 거미집 소속 아군이 다른 캐릭터의 스킬로 피격 시 (인격별 턴당 1회)\n\n자신이 [ResentmentSpiderOutis]을 얻을 때, 대상이 [RetaliationBook]이면, 추가로 1 얻음\n\n자신이 [ResentmentSpiderOutis]을 5 소모할 때 마다 [ReinforcedTattooSpiderOutis] 1 얻음\n\n【거미집 중지 제자 이스마엘 전용 효과】\n거미집 중지 아비 오티스가 다른 캐릭터의 스킬로 피격 시, 이스마엘이 [ResentmentIshmael] 2 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1111501].desc
   limit: do 1730 znaków
   tokeny: zachowaj dokładnie: \n, [RetaliationBook], [RetaliationBookSpiderOutis], [ResentmentSpiderOutis], [ReinforcedTattooSpiderOutis], [ResentmentIshmael]
   znaczenie tagów: [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [RetaliationBookSpiderOutis] = 앙갚음 장부 [거미집] / Book of Vengeance [The House of Spiders]; [ResentmentSpiderOutis] = 중지 - 원한 / The Middle - Grudge; [ReinforcedTattooSpiderOutis] = 중지 - 원한 문신 [큰 누님] / The Middle - Vengeance Tattoo [Great Sister]; [ResentmentIshmael] = 중지 - 원한 / The Middle - Grudge
   EN: Turn End:\n- Apply [RetaliationBook] on the unit that dealt the most Skill damage to an ally\n- Apply [RetaliationBookSpiderOutis] on the unit that dealt the most Skill damage to this unit\n\nCombat Start: Gain 1 [ResentmentSpiderOutis] for every Envy Reson. (max 7)\n\nIf the following conditions are met during the Combat Phase, gain 2 [ResentmentSpiderOutis]\n- When this unit is hit by another unit's Skill (2 times per turn)\n- When The House of Spiders: The Middle Apprentice Ishmael is hit by another unit's Skill (once per turn)\n\nIf the following conditions are met during the Combat Phase, gain 1 [ResentmentSpiderOutis] (this unit and The House of Spiders: The Middle Apprentice Ishmael getting hit do not count toward either conditional below)\n- When a The Middle ally is hit by another unit's Skill (once per turn per Identity)\n- When a The House of Spiders ally is hit by another unit's Skill (once per turn per Identity)\n\nWhen this unit gains [ResentmentSpiderOutis], if the target has [RetaliationBook], gain an additional Stack of [ResentmentSpiderOutis]\n\nGain 1 [ReinforcedTattooSpiderOutis] every time this unit consumes 5 [ResentmentSpiderOutis]\n\n【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】\nWhen The House of Spiders: The Middle Nursefather Outis is hit by another unit's Skill, Ishmael gains 2 [ResentmentIshmael] (once per turn)
   PL: Na koniec tury\n- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń sojusznikom: [RetaliationBook]\n- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń tej jednostce: [RetaliationBookSpiderOutis]\n\nNa początku walki za każdy rezonans Zazdrości zyskuje: [ResentmentSpiderOutis] 1 (maks. 7)\n\nW walce zyskuje [ResentmentSpiderOutis] 2, gdy:\n- przyjmie cios od umiejętności innej postaci (2 razy na turę)\n- Uczeń Środkowego Palca z Domu Pająków Ishmael przyjmie cios od umiejętności innej postaci (1 raz na turę)\n\nW walce zyskuje [ResentmentSpiderOutis] 1, gdy (bez tej jednostki i Ucznia Środkowego Palca z Domu Pająków Ishmael):\n- sojusznik ze Środkowego Palca przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)\n- sojusznik z Domu Pająków przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)\n\nZyskując [ResentmentSpiderOutis], jeśli cel ma efekt [RetaliationBook], zyskuje dodatkowo 1\n\nZa każde 5 zużytych punktów efektu [ResentmentSpiderOutis] zyskuje: [ReinforcedTattooSpiderOutis] 1\n\n[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]\nGdy Ojciec Środkowego Palca z Domu Pająków Outis przyjmuje cios od umiejętności innej postaci, Ishmael zyskuje: [ResentmentIshmael] 2 (1 raz na turę)
226. [Pasywka bojowa (od ulepszenia 3) — nazwa] 봉인된 검 [레바테인]
   źródło: Passives.json :: dataList[id=1111513].name
   (powtórzenie elementu 217 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Pasywka bojowa (od ulepszenia 3) — opis] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n<style="highlight">각 검의 단계 효과를 얻으면, [CountSkillMidOutis]를 아래 수치에 맞게 얻음\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n아래 조건 만족 시 [CountSkillMidOutis] 1 감소 (턴당 1회)\n- ‘<noparse>원한</noparse> 스탬핑’ 스킬 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수의 합이 6 이상이면, 해당 턴 종료 시\n\n[CountSkillMidOutis]가 0이면, 자신의 스킬 종료 시 ‘포장을 뜯어볼까’로 일방 공격함\n- 턴 종료 시 [CountSkillMidOutis]가 0이고, 해당 턴에 ‘포장을 뜯어볼까’를 사용하지 못했으면, 다음 턴 전투 시작 시 해당 스킬 사용\n- 자신의 검이 [MiddleFatherSwordOneOutis] 상태일 때, 자신의 체력이 80% 미만이면, [CountSkillMidOutis]와 상<noparse>관</noparse> 없이 해당 스킬 사용\n\n자신의 체력이 50% 이하면, [MiddleFatherGutsOutis] 3 얻음 (전투당 1회)\n\n전투에서 처음으로 흐트러지면, 턴 종료 시 흐트러짐을 해제하고 [ResentmentSpiderOutis]을 15 얻음 (강제 흐트러짐 제외)\n\n턴 시작 시 자신의 [ResentmentSpiderOutis]이 15면, 자신의 조작 슬롯의 기본 스킬 하나를 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’으로 변경 (전투당 3회)\n- 가장 왼쪽 슬롯의 아래 스킬만 적용\n- 해당 슬롯에 이미 해당 스킬이 있는 경우, 발동하지 않음</style>
   źródło: Passives.json :: dataList[id=1111513].desc
   limit: do 2030 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, <noparse>, </noparse>, </style>, \n, [MiddleFatherSwordOneOutis], [CountSkillMidOutis], [MiddleFatherSwordTwoOutis], [MiddleFatherSwordThreeOutis], [MiddleFatherGutsOutis], [ResentmentSpiderOutis]
   znaczenie tagów: [MiddleFatherSwordOneOutis] = 봉인된 검 / Sealed Sword; [CountSkillMidOutis] = 달아오르는 재미 / Rising Fever; [MiddleFatherSwordTwoOutis] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThreeOutis] = 2단계 봉인 해제 / Second Seal Removed; [MiddleFatherGutsOutis] = 초근성 / Ridiculous Grit; [ResentmentSpiderOutis] = 중지 - 원한 / The Middle - Grudge
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\n<style="highlight">When each Seal is removed from the sword, gain [CountSkillMidOutis] corresponding to the unsealing stage\n- [MiddleFatherSwordOneOutis]: Gain 1 [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: Gain 2 [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: Gain 2 [CountSkillMidOutis]\n\nWhen the following conditions are met, lose 1 [CountSkillMidOutis] (once per turn)\n- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)\n- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End\n\nAt 0 [CountSkillMidOutis] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End\n- Turn End: At 0 [CountSkillMidOutis] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start\n- While this unit's sword has [MiddleFatherSwordOneOutis], at less than 80% HP, use "Time to Unpack!" regardless of [CountSkillMidOutis] Stack\n\nAt 50%- HP, gain 3 [MiddleFatherGutsOutis] (once per Encounter)\n\nWhen Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [ResentmentSpiderOutis] (excluding forced Staggers)\n\nTurn Start: At 15 [ResentmentSpiderOutis], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)\n- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard\n- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot</style>
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [MiddleFatherSwordOneOutis]\n\n<style="highlight">Po uzyskaniu efektu kolejnego stopnia miecza zyskuje: [CountSkillMidOutis] w wartości:\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n[CountSkillMidOutis]: wartość -1 (1 raz na turę), gdy:\n- używa umiejętności ‘Stempel <noparse>zemsty</noparse>’ (także jako Kontry)\n- suma pełnych rezonansów Zazdrości wynosi co najmniej 6 (na koniec tej tury)\n\nJeśli [CountSkillMidOutis] wynosi 0, po zakończeniu własnej umiejętności atakuje jednostronnie przez ‘Pora rozpakować!’\n- Jeśli na koniec tury [CountSkillMidOutis] wynosi 0, a w tej turze nie użyto ‘Pora rozpakować!’, używa jej na początku walki w następnej turze\n- Gdy miecz ma efekt [MiddleFatherSwordOneOutis] i HP jest poniżej 80%, używa tej umiejętności bez wzgl<noparse>ę</noparse>du na [CountSkillMidOutis]\n\nGdy HP wynosi 50% lub mniej, zyskuje: [MiddleFatherGutsOutis] 3 (1 raz na walkę)\n\nPrzy pierwszym przełamaniu w walce na koniec tury przełamanie znika i zyskuje: [ResentmentSpiderOutis] 15 (nie dotyczy wymuszonego przełamania)\n\nJeśli na początku tury [ResentmentSpiderOutis] wynosi 15, 1 podstawowa umiejętność w slocie panelu sterowania zmienia się w ‘Stempel <noparse>zemsty</noparse>’ lub ‘Doraźna egzekucja’ (3 razy na walkę)\n- Dotyczy tylko dolnej umiejętności pierwszego slotu od lewej\n- Nie działa, jeśli ten slot już ma tę umiejętność</style>
228. [Pasywka bojowa (od ulepszenia 3) — tekst klimatyczny] “도시 깊은 곳에 있는 유적. 어느 깊이를 지나고 나면, 그 아래는 도시에 속하지 않는다. 이것은 그러한 유적에서 종말을 기다리던 존재들 중 하나가 휘둘렀다는 검의 편린이자, 그 힘 전부가 잠들어 있는 잔재다.\n…라고 말씀해주셨죠. 그 전설대로, 정말 멋진 검입니다. 형님, 누님.”
   źródło: Passives.json :: dataList[id=1111513].flavor
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Pasywka bojowa (od ulepszenia 3) — nazwa] 딸램…  고맙다.
   źródło: Passives.json :: dataList[id=1111506].name
   limit: do 40 znaków
   EN: Thanks... Kiddo.
   PL: Córcia… dzięki.
230. [Pasywka bojowa (od ulepszenia 3) — opis] [MiddleFatherSwordFourOutis] 상태면, 체력이 20% 미만인 아군이 적과의 합에서 패배했을 때 해당 적을 메인 타겟, 해당 아군을 서브 타겟으로 타겟팅한 ‘가족을 위해 희생하는 딸램의 마음, 잊지 않고 갚아주지’를 사용함 (전투당 1회)\n- 거미집 중지 제자 이스마엘은 체력 조건을 대신 30%로 판정함\n\n해당 스킬로 중지 소속 아군을 처치 했을 경우, 다음 턴에 [VioletDamageUp] 1 얻음\n- 거미집 중지 제자 이스마엘을 처치 했을 경우, 대신 다음 턴에 [MidFamilyOutis] 얻음
   źródło: Passives.json :: dataList[id=1111506].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFourOutis], [VioletDamageUp], [MidFamilyOutis]
   znaczenie tagów: [MiddleFatherSwordFourOutis] = 레바테인 / Lævateinn; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up; [MidFamilyOutis] = 가족의 복수 / Avenging My Family
   EN: When this unit has [MiddleFatherSwordFourOutis]: When an ally that has less than 20% HP loses a Clash against an enemy, use "Good Girl. Your Sacrifice for the Family Won't Be Forgotten." Skill that targets the enemy as the main target and the said ally as the sub-target (once per Encounter)\n- The House of Spiders: The Middle Apprentice Ishmael has a 30% HP conditional instead of 20%\n\nIf this Skill killed an ally in The Middle, gain 1 [VioletDamageUp] next turn\n- If this Skill killed The House of Spiders: The Middle Apprentice Ishmael, gain [MidFamilyOutis] next turn instead
   PL: Jeśli ma efekt [MiddleFatherSwordFourOutis], gdy sojusznik z HP poniżej 20% przegrywa starcie z wrogiem, używa ‘Grzeczna córcia. Nie zapomnę ci poświęcenia dla rodziny.’ z tym wrogiem jako głównym i tym sojusznikiem jako pobocznym celem (1 raz na walkę)\n- Dla Ucznia Środkowego Palca z Domu Pająków Ishmael próg HP wynosi 30%\n\nPo zabiciu tą umiejętnością sojusznika ze Środkowego Palca zyskuje na następną turę: [VioletDamageUp] 1\n- Po zabiciu Ucznia Środkowego Palca z Domu Pająków Ishmael zamiast tego zyskuje na następną turę: [MidFamilyOutis]
231. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Envy) — nazwa] 누가 가족을 건드렸나
   źródło: Passives.json :: dataList[id=1111521].name
   limit: do 50 znaków
   EN: Someone Mess With the Family?
   PL: Kto ruszył rodzinę?
232. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Envy) — opis] 전투 시작시 반격을 장착한 아군에게 [AttackDmgUp] 1, [Protection] 1 부여 (전투당 최대 2번 발동 가능, 합 가능 반격 제외)\n- 효과를 받는 아군이 중지 소속이면, 대신 [VioletDamageUp] 2, [Protection] 2 부여
   źródło: Passives.json :: dataList[id=1111521].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [AttackDmgUp], [Protection], [VioletDamageUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: Combat Start: Apply 1 [AttackDmgUp] and 1 [Protection] on allies that equipped Counter Skills (2 times per Encounter; excluding Clashable Counters)\n- If the affected ally is in The Middle, apply 2 [VioletDamageUp] and 2 [Protection] instead
   PL: Na początku walki nakłada na sojuszników z wyposażoną Kontrą: [AttackDmgUp] 1, [Protection] 1 (maks. 2 razy na walkę, bez Kontry podejmującej starcie)\n- Jeśli objęty sojusznik należy do Środkowego Palca, zamiast tego nakłada: [VioletDamageUp] 2, [Protection] 2
233. [Kwestia głosowa [get_11115_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=get_11115_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Kwestia głosowa [get_11115_1] (Identity Acquisition)] 딸램! 엄마가 말했지? 마음에 안 드는 거 있음! 언제든 말하라고!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=get_11115_1].dlg
   limit: do 140 znaków
   EN: Kiddo, remember what Mama told you? You ever find anything you don't like, you can talk to me about it!
   PL: Córcia! Mama mówiła, prawda? Jak coś ci się nie podoba! Mów od razu!
235. [Kwestia głosowa [lobby_morning_11115_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_morning_11115_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Kwestia głosowa [lobby_morning_11115_1] (Morning Greeting)] 딸. 오늘 한가하지? 해결사 영상… 그건 뭐 녹화해뒀다가 다음에 봐도 되잖아?\n음… 오늘 같이할 게임은 크릭스슈필이다. 엄마가 집행 끝나고 오면 바로 할 수 있게 미니어처랑 지도, 미리 준비해둘 수 있지? 흐하하! 그래. 역시 우리 딸램이라니까.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_morning_11115_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You free today, Princess? Wha? Watching Fixer clips...? Well, can't you tape 'em and watch 'em later?\nHm... We'll be playing "Kriegsspiel" today. Can you set the board up with miniatures and maps for Mama,\nso we can get to it as soon as I return from executing Vengeance? Bwahahaha! That's my girl! Never says no to her Mama.
   PL: Córcia. Dziś masz wolne, prawda? Filmiki z Fikserami… to możesz nagrać i obejrzeć później, nie?\nHm… Dzisiaj gramy w Kriegsspiel. Przygotujesz wcześniej figurki i mapę, żebyśmy mogły zacząć od razu, jak mama wróci z egzekucji? Hhha-ha-ha! No właśnie. To jest moja córcia.
237. [Kwestia głosowa [lobby_noon_11115_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_noon_11115_1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Kwestia głosowa [lobby_noon_11115_1] (Afternoon Greeting)] 한동안 안 하던 숙제를 다시 혼자 하려니 영 귀찮았는데, 딸램이 같이 해주니 좀 낫네. 일찍 끝나겠어.\n흠… 딸램이 부탁한 해결사 잡지랑 만화책은 챙겼고, 아픈 딸램한테 줄 과일도 이 정도면 충분할 테고… 훗. 좋아할 모습이 벌써부터 눈에 선하군.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_noon_11115_1].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Frankly, I was dreading having to bother myself with homework after so long... But working on them with my princess isn't so bad. Should be able to wrap that up in a minute. \nHm... Got the Fixer mag and comic books Kiddo asked for, and some healthy fruits for my precious buddy—that should help chase the sickies away. Heh, I can already see her bouncing with joy.
   PL: Odrabiać znowu samej lekcje po takiej przerwie to było nudziarstwo, ale jak córcia pomaga, to jakoś lepiej. Szybko skończymy.\nHm… Magazyn o Fikserach i komiksy, o które prosiła córcia, mam, owoców dla chorej córci też chyba wystarczy… Heh. Już widzę, jak się ucieszy.
239. [Kwestia głosowa [lobby_night_11115_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_night_11115_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Kwestia głosowa [lobby_night_11115_1] (Evening Greeting)] …엄마 안 잔다.\n읏차. 보고 싶은 해결사 생방송이 있다고? 음. 지금 보는 것만 다 보면, 딸램 보고 싶은 거 봐도 돼. 1시간이면 끝나, 괜찮지?
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=lobby_night_11115_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Mama's still watching.\nAh, you wanna watch a live Fixer broadcast? Hm. Sure thing, as soon as Mama's done with this one, you can watch whatever you want. It only runs for an extra hour, that good with you?
   PL: …Mama nie śpi.\nHop. Jest transmisja na żywo z Fikserami, którą chcesz zobaczyć? Hm. Jak tylko skończę oglądać to, co oglądam, możesz włączyć, co chcesz. Za godzinę koniec, dobrze?
241. [Kwestia głosowa [smalltalk_11115_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Kwestia głosowa [smalltalk_11115_1] (Chatter #1)] 비겁하다라. 그놈이 내 얘기는 안 했나보군. 중지가 섕크 협회 해결사처럼 일대일이라도 해줄 거라 생각했나?\n흐하하! 안타깝게 됐다! 이쪽은 이렇게 엉켜 싸우는 난전이 취향이라서!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Devious and craven? Guess she never once mentioned me, huh? Did you really expect the Middle to fight you one-on-one like the Cinq or something?\nBwahahaha! Sucks to be you, 'cuz I'm all for these chaotic, all-out brawls!
   PL: Podle, mówisz. Widać ta gnida nic ci o mnie nie mówiła. Myślałeś, że Środkowy Palec będzie się bił jeden na jeden jak Fikserzy ze Stowarzyszenia Cinq?\nHhha-ha-ha! No to pech! Ja tu akurat lubię takie zadymy, gdzie wszyscy tłuką się naraz!
243. [Kwestia głosowa [smalltalk_11115_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Kwestia głosowa [smalltalk_11115_2] (Chatter #2)] 그건 쇄철이다. 다리 파츠가 특이하게 생겼지만, 철의 군세 시리즈 중 하나지. 이건 연철이군. 당연히 철의 군세가 맞다.\n…딸, 운철은 철의 군세처럼 생겼고 철의 군세라고 불리기도 하지만, 철의 군세는 아니라고 말했을 텐데. 하아… 반대쪽 선반에 두도록.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_2].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That one's a Ferrum Scrapus minifig. The legs have their own unique design, but yes, it still counts as part of the Iron Host series.\n... Kiddo. We've been over this. Ferrum Meteoris may <i>look</i> like other Iron Host figs, and sure, people lump them in all the time, but they are absolutely, categorically <i>not</i> part of the series.\n*sigh* Put that one on the opposite shelf.
   PL: To Żelazo Kruszone. Nogi ma dziwne, ale to jedna z figurek serii Żelazne Zastępy. A to Żelazo Kute. Oczywiście, że to Żelazne Zastępy.\n…Córcia, mówiłam ci chyba, że Żelazo Meteorytowe wygląda jak Żelazne Zastępy i bywa tak nazywane, ale Żelaznymi Zastępami nie jest. Haa… Odłóż na półkę po drugiej stronie.
245. [Kwestia głosowa [smalltalk_11115_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_3].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Kwestia głosowa [smalltalk_11115_3] (Chatter #3)] 남부 쪽에 까다로운 원한이 너무 많지 않나? 몇몇개는 과업으로도 충분해 보인다만.\n…그 사건 때문에 의리 순례를 돌만한 인재가 영 없나 보군. 하. 어쩔 수 없지. 가족을 위해서 이 누님이 나설 수밖에.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_3].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The South? Aren't they practically choking on Vengeances too tricky to deal with? Some of them even seem weighty enough to be classified as Labors.\n... That <i>incident</i> must've left that part of the family without anyone capable enough to undertake the Pilgrimage of Loyalty... Hah. A sorry state of affairs, but what can I do? Time for the Great Sister to personally step up for the family.
   PL: Czy na południu nie ma za dużo paskudnych zemst? Niektóre wyglądają nawet na dzieła.\n…Po tamtym zdarzeniu chyba nie ma tam nikogo, kto mógłby odbyć pielgrzymkę lojalności. Ha. Nie ma rady. Dla rodziny ta oto Wielka Siostra musi sama wkroczyć do akcji.
247. [Kwestia głosowa [smalltalk_11115_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_4].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Kwestia głosowa [smalltalk_11115_4] (Post-Uptie Chat 1)] 흠… 물증은 없겠지. 내 증언에서… 앞뒤가 안 맞는 부분도 없을 테고. 그런데도… 날 의심하는 건가?\n하. 그래. 의심 좀 받으면 어때? 이 전설의 검이… 내 손에 들어왔는데.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_4].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hmm... they have no physical evidence, nor did I make any contradictions in my testimony. And yet... they continue to suspect me?\nHah. What's a couple of pointed fingers when this sword of legends... is resting all snug and sweet in my hands?
   PL: Hm… Dowodów rzeczowych pewnie nie ma. W moich zeznaniach… też nic się nie kłóci. A mimo to… mnie podejrzewają?\nHa. No i co z tego, że trochę podejrzewają? Ten legendarny miecz… trafił w moje ręce.
249. [Kwestia głosowa [smalltalk_11115_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_5].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Kwestia głosowa [smalltalk_11115_5] (Post-Uptie Chat 2)] 가족은 다른 가족을 위해서라면, 자기가 조금 희생하더라도 아프지 않은 법이지.\n그러니 내가 가족들에게 진심이었던 만큼, 당연히 형님도, 누님도, 아우도, 딸램도 날 위해 작은 희생 정도는 감수해야 하는 게 당연하지 않나? 그게… 의리니까.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=smalltalk_11115_5].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A little sacrifice ain't a thing if it's for your own family.\nI've been standing by the family with my whole damn heart—my Brothers and Sisters, and even my little girl, shouldn't mind a bit of sacrifice when their turn comes, right? I mean... what is loyalty, if not that?
   PL: Dla innych członków rodziny poświęcić się trochę nie boli.\nSkoro więc ja byłam szczera wobec rodziny, to chyba oczywiste, że i Brat, i Siostra, i młodsi, i córcia też powinni znieść dla mnie małe poświęcenie, nie? To przecież… lojalność.
251. [Kwestia głosowa [neglect_11115_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=neglect_11115_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Kwestia głosowa [neglect_11115_1] (Idle)] 하나, 둘, 셋… 쯧. 이걸 누구 코에 붙이라는 건지 모르겠군. 아무리 그래도 큰 누님인데, 넉넉하게 열장은 담았어야지.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=neglect_11115_1].dlg
   limit: do 250 znaków
   EN: One, two, three... Tsk. They must be mad to send this chump change to line my pockets. Don't they know I'm still their Great Sister? Should've packed it fat with at <i>least</i> ten fresh, crisp bills.
   PL: Jeden, dwa, trzy… Tsk. Komu oni to chcą wcisnąć. Jakby nie było, jestem Wielką Siostrą, mogli włożyć z dziesięć banknotów na zapas.
253. [Kwestia głosowa [gacksung_11115_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=gacksung_11115_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Kwestia głosowa [gacksung_11115_1] (Uptying)] …잘했다, 딸!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=gacksung_11115_1].dlg
   limit: do 120 znaków
   EN: ... Good girl!
   PL: …Dobra robota, córcia!
255. [Kwestia głosowa [formation_11115_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=formation_11115_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Kwestia głosowa [formation_11115_1] (Deployment)] 어디 보자. 거미집 특별 조항에 따르면…
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=formation_11115_1].dlg
   limit: do 120 znaków
   EN: Let's see... According to the Special Clause on the House of Spiders...
   PL: Zobaczmy. Zgodnie z przepisem szczególnym w sprawie Domu Pająków…
257. [Kwestia głosowa [battleentry_11115_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battleentry_11115_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Kwestia głosowa [battleentry_11115_1] (Stage Entry)] 볼 것도 없이 처형이군!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battleentry_11115_1].dlg
   limit: do 120 znaków
   EN: Goes without reading—of course it's complete and total extermination!
   PL: Nie ma co sprawdzać, egzekucja!
259. [Kwestia głosowa [battle_select_11115_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_select_11115_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Kwestia głosowa [battle_select_11115_1] (Viewed in Battle)] 불길한 소리… 예감이 좋지 않다. 경계를 늦추지 말도록.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_select_11115_1].dlg
   limit: do 120 znaków
   EN: That unsettling noise... Got a bad feeling about this. Don't let your guard down.
   PL: Złowróżbny dźwięk… Mam złe przeczucie. Nie tracić czujności.
261. [Kwestia głosowa [battle_endcommand_11115_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_endcommand_11115_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Kwestia głosowa [battle_endcommand_11115_1] (Commencing Attack)] 거긴 킬존이다!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_endcommand_11115_1].dlg
   limit: do 120 znaków
   EN: Welcome to the kill zone!
   PL: Tam jest kill zone!
263. [Kwestia głosowa [battle_enemy_break_11115_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_enemy_break_11115_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Kwestia głosowa [battle_enemy_break_11115_1] (Enemy Stagger)] 준비한 기믹은 이게 다인가?
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_enemy_break_11115_1].dlg
   limit: do 120 znaków
   EN: Alright, out of phases, or do you have more surprises up your sleeve?
   PL: To wszystkie gimmicki, jakie przygotowałeś?
265. [Kwestia głosowa [battle_break_11115_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_break_11115_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Kwestia głosowa [battle_break_11115_1] (Staggered)] 하하! 오랜만에 숨 좀 차는군!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_break_11115_1].dlg
   limit: do 120 znaków
   EN: Haha! It's been so long. I'm actually kinda winded!
   PL: Ha-ha! Dawno się tak nie zasapałam!
267. [Kwestia głosowa [battle_kill_11115_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_kill_11115_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Kwestia głosowa [battle_kill_11115_1] (Enemy Killed)] 그럼 끝이다!
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_kill_11115_1].dlg
   limit: do 120 znaków
   EN: Game over!
   PL: To koniec!
269. [Kwestia głosowa [battle_dead_11115_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_dead_11115_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Kwestia głosowa [battle_dead_11115_1] (Death)] …내 검은… 가져갈 수 없을 거다… 절대…
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_dead_11115_1].dlg
   limit: do 120 znaków
   EN: ... Won't let you... take my sword. Not ever...
   PL: …Mojego miecza… nie zabierzesz… nigdy…
271. [Kwestia głosowa [choice_success_p_11115_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=choice_success_p_11115_2].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Kwestia głosowa [choice_success_p_11115_2] (Check Passed)] 훗. 이래서 몸이 좋으면, 머리 굴릴 필요가 없다는 거다.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=choice_success_p_11115_2].dlg
   limit: do 120 znaków
   EN: Heh. Why work with your brains when you've got the brawn?
   PL: Heh. Dlatego jak się ma dobre ciało, nie trzeba ruszać głową.
273. [Kwestia głosowa [choice_fail_n_11115_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=choice_fail_n_11115_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Kwestia głosowa [choice_fail_n_11115_1] (Check Failed)] 도시에서 이 정도 실패가 뭐 대수라고.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=choice_fail_n_11115_1].dlg
   limit: do 120 znaków
   EN: This setback ain't a big deal in the City.
   PL: W Mieście taka porażka to żadna tragedia.
275. [Kwestia głosowa [battle_clear_11115_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_clear_11115_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Kwestia głosowa [battle_clear_11115_1] (Victory Cry)] 마지막엔 영 센스가 나쁘군. 그런 허접한 전략인 줄 알았으면, 네놈과 놀아주지도 않았을 거다.\n이만 끝내지. 슬슬 지루하군.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_clear_11115_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is quickly spiraling down to a lackluster endgame. I wouldn't have bothered humoring you had I known your strategem was this pathetic.\nLet's wrap this up. It's getting boring.
   PL: Na koniec bez krzty wyczucia. Gdybym wiedziała, że to taka marna strategia, nawet bym się z tobą nie bawiła.\nKończmy. Robi się nudno.
277. [Kwestia głosowa [battle_clear_ex_11115_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_clear_ex_11115_1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Kwestia głosowa [battle_clear_ex_11115_1] (Extra Conditions Fulfilled)] 흐하하하하! 어때, 딸? 엄마밖에 없지?
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_clear_ex_11115_1].dlg
   limit: do 120 znaków
   EN: Hahahaha! Having a good time, Kiddo? Mama's the best, huh?
   PL: Hhha-ha-ha-ha! I jak, córcia? Mama jest najlepsza, nie?
279. [Kwestia głosowa [battle_defeat_11115_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_defeat_11115_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Kwestia głosowa [battle_defeat_11115_1] (Defeat Wail)] 이런 기믹은 좀 치사하지 않나? 쯧. 지금은 바쁘니 장부에만 적어두지.\n네놈… 이걸로 너무 나대진 말도록.
   źródło: PersonalityVoiceDlg/Voice_Outis_KumoMiddle_11115.json :: dataList[id=battle_defeat_11115_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That's one cheap shot of a gimmick! Tsk. Got my hands full right now, so I'll make a note in the Book and come back to it.\nDon't think you've gotten away with this.
   PL: Taki gimmick to chyba trochę podłe? Tsk. Teraz jestem zajęta, więc tylko zapiszę to w księdze.\nTy… nie podskakuj za bardzo.

## [000] Wedge Office Rep — Outis — 쐐기 사무소 대표
- ID Tożsamości: `11116` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9110 · HP bazowe: 85 · szybkość: 3–7 / 3–8 / 4–8 / 4–8
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Tremor, Poise

281. [Karta Tożsamości — tytuł] 쐐기 사무소\n대표
   źródło: Personalities.json :: dataList[id=11116].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Wedge Office\nRep
   PL: Szef\nBiura Klin
282. [Karta Tożsamości — nazwa] 오티스
   źródło: Personalities.json :: dataList[id=11116].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Karta Tożsamości — nazwa z tytułem] 오티스
   źródło: Personalities.json :: dataList[id=11116].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Karta Tożsamości — opis] 오티스의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=11116].desc
   limit: do 120 znaków
   EN: Outis's 16th Identity
   PL: Szesnasta Tożsamość Outis
285. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 쾌속 찌르기
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=1].name ; dataList[id=1111601].levelList[level=2].name ; dataList[id=1111601].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 2 · monety: 3 (+3)
   limit: do 40 znaków
   EN: High-speed Stabbing
   PL: Błyskawiczne pchnięcia
286. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
287. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
288. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 1 — opis] [CriticalOnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [CriticalOnSucceedAttack] [Vibration] celu: licznik +1
290. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: <style="highlight">[WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
291. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1111601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
292. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1111601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [CriticalOnSucceedAttack] [Vibration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1111601].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Inflict +1 [Vibration] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] [Vibration] celu: licznik +1<style="highlight"></style>
294. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [WedgeOffice]가 3이면, 최종 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111601].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration], [WedgeOffice]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WedgeOffice] = 쐐기 사무소 / Wedge Office
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n<style="highlight">[WhenUse] At 3 [WedgeOffice], Final Power +1</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1\n<style="highlight">[WhenUse] Jeśli [WedgeOffice] na sobie wynosi 3: moc końcowa +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
295. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 섬광의 창
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].name ; dataList[id=1111602].levelList[level=2].name ; dataList[id=1111602].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Penetrate · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Sparking Spear
   PL: Iskrząca włócznia
296. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [TabExplain], [PenetrateDamageUp], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n[WhenUse] Gain +2 [Breath] Count
   PL: [StartBattle] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin[TabExplain] (wliczając tę): [PenetrateDamageUp] 1 (1 raz na turę)\n[WhenUse] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją\n[WhenUse] Zyskuje: [Breath] (licznik +2)
297. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
298. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 1 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +1)
299. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
300. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n<style="highlight">[WhenUse] 자신의 [WedgeOffice] 1당 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=2].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [TabExplain], [PenetrateDamageUp], [WhenUse], [Breath], [Vibration], [WedgeOffice]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WedgeOffice] = 쐐기 사무소 / Wedge Office
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n<style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1</style>\n<style="highlight">[WhenUse] Final Power +1 for every [WedgeOffice] on self (max 3)</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: [StartBattle] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin[TabExplain] (wliczając tę): [PenetrateDamageUp] 1 (1 raz na turę)\n[WhenUse] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją\n<style="highlight">[WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1</style>\n<style="highlight">[WhenUse] Za każdy punkt efektu [WedgeOffice] na sobie: moc końcowa +1 (maks. 3)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
301. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1111602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3<style="highlight"></style>
302. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1111602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +1 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +1)<style="highlight"></style>
303. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1111602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
304. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [StartBattle] 자신을 포함한 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 [PenetrateDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬이 '쾌속 찌르기'면 버림\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 6<style="highlight">당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [WedgeOffice] 1당, 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-11.json :: dataList[id=1111602].levelList[level=4].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [TabExplain], [PenetrateDamageUp], [WhenUse], [Breath], [Vibration], [WedgeOffice]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WedgeOffice] = 쐐기 사무소 / Wedge Office
   EN: [StartBattle] Apply 1 [PenetrateDamageUp] to all allied "Wedge Office[TabExplain]" Identities, including this unit (once per turn)\n[WhenUse] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Final Power +1 for every [WedgeOffice] on self (max 3)\n[WhenUse] Gain +<style="highlight">3</style> [Breath] Count
   PL: [StartBattle] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin[TabExplain] (wliczając tę): [PenetrateDamageUp] 1 (1 raz na turę)\n[WhenUse] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją\n[WhenUse] Za każde 6 pkt sumy mocy [Breath] na sobie i mocy [Vibration] celu<style="highlight">: moc monety +1 (maks. 2)</style>\n[WhenUse] Za każdy punkt efektu [WedgeOffice] na sobie: moc końcowa +1 (maks. 3)\n[WhenUse] Zyskuje: [Breath] (licznik +<style="highlight">3</style>)
305. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 꿰뚫기
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].name ; dataList[id=1111603].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 10 · monety: 1 (+12)
   limit: do 40 znaków
   EN: Transpierce
   PL: Wbicie
306. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [TabExplain], [ComboWedgeDawn]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: [WhenUse] Za każde 4 pkt sumy mocy [Breath] na sobie i mocy [Vibration] celu: moc końcowa +1 (maks. 3)\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n\n[ComboSkill]: Gregor, szef Biura Jutrzenka[TabExplain]\n- [WhenUse] Zyskuje: [ComboWedgeDawn] 1 (1 raz na umiejętność)
307. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 이 코인 피해량 +50%
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, this Coin deals +50% damage
   PL: Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]: obrażenia tej monety +50%
309. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [OnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
310. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
313. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 7 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 100%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pierce damage equal to 100% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje obrażenia od Przebicia równe 100% końcowych obrażeń tej monety
314. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 8 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#7].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [ComboSkill]: Gregor, szef Biura Jutrzenka[TabExplain]\n- Obrażenia +30%\n- [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
315. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 피해량 +(대상의 [Vibration] 위력 x [Vibration] 횟수)% (최대 100%)</style>\n<style="highlight">[WhenUse] 크리티컬 피해량 +(자신의 [Breath] 위력 x [Breath] 횟수)% (최대 100%)</style>\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">5</style>)\n<style="highlight">[WhenUse] 자신의 [WedgeOffice]가 3이면, 합 위력 +6</style>\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [Breath], [WedgeOffice], [ComboSkill], [TabExplain], [ComboWedgeDawn]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Breath] = 호흡 / Poise; [WedgeOffice] = 쐐기 사무소 / Wedge Office; [ComboSkill] = 연 / Joint Combo; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: <style="highlight">[WhenUse] Deal +([Vibration] Potency x [Vibration] Count on target)% damage (max 100%)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency x [Breath] Count on self)% damage on Critical Hit (max 100%)</style>\n[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">5</style>)\n<style="highlight">[WhenUse] At 3 [WedgeOffice], Clash Power +6</style>\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: <style="highlight">[WhenUse] Obrażenia +(moc efektu [Vibration] x licznik efektu [Vibration] celu)% (maks. 100%)</style>\n<style="highlight">[WhenUse] Obrażenia krytyczne +(moc efektu [Breath] x licznik efektu [Breath] na sobie)% (maks. 100%)</style>\n[WhenUse] Za każde 4 pkt sumy mocy [Breath] na sobie i mocy [Vibration] celu: moc końcowa +1 (maks. <style="highlight">5</style>)\n<style="highlight">[WhenUse] Jeśli [WedgeOffice] na sobie wynosi 3: siła starcia +6</style>\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n\n[ComboSkill]: Gregor, szef Biura Jutrzenka[TabExplain]\n- [WhenUse] Zyskuje: [ComboWedgeDawn] 1 (1 raz na umiejętność)
316. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
317. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 이 코인 피해량 +50%<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, this Coin deals +50% damage<style="highlight"></style>
   PL: Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]: obrażenia tej monety +50%<style="highlight"></style>
318. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [OnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])<style="highlight"></style>
319. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 6 — opis] <style="highlight">[OnSucceedAttack] [PenetrateTakeDamageUp] 2 부여 (턴당 1회)</style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [PenetrateTakeDamageUp] (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [PenetrateTakeDamageUp] 2 (1 raz na turę)</style>
322. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 7 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
323. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 8 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 100%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#7].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 9 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#8].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [ComboSkill]: Gregor, szef Biura Jutrzenka[TabExplain]\n- Obrażenia +30%\n- [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)<style="highlight"></style>
325. [Umiejętność 4 (×0) (ulepszenie 3) — nazwa] 쐐기 대형 전개
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Assume Wedge Formation
   PL: Szyk klina
326. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [CantDuel]\n[WhenUse] 자신의 [Breath] 위력이 8 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [Vibration] 위력이 8 이상이면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill]\n- 자신의 [ComboWedge] 25 소모\n- 자신을 제외한 아군 쐐기 사무소[TabExplain] 소속 인격에게 다음 턴에 [PenetrateResultUp] 1 부여\n- [ComboWedgeDawn] 1 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Breath], [Vibration], [EndSkill], [ComboWedge], [TabExplain], [PenetrateResultUp], [ComboWedgeDawn]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [ComboWedge] = 승기 / Momentum; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: [CantDuel]\n[WhenUse] At 8+ [Breath] Potency, Coin Power +1\n[WhenUse] If target has 8+ [Vibration] Potency, Final Power +1\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill]\n- Consume 25 [ComboWedge] on self\n- Apply 1 [PenetrateResultUp] next turn to other allied "Wedge Office[TabExplain]" Identities\n- Gain 1 [ComboWedgeDawn]
   PL: [CantDuel]\n[WhenUse] Jeśli moc efektu [Breath] na sobie wynosi co najmniej 8: moc monety +1\n[WhenUse] Jeśli moc efektu [Vibration] celu wynosi co najmniej 8: moc końcowa +1\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[EndSkill] \n- Zużywa: [ComboWedge] 25\n- Nakłada na następną turę na inne sojusznicze Tożsamości Biura Klin[TabExplain]: [PenetrateResultUp] 1\n- Zyskuje: [ComboWedgeDawn] 1
327. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
328. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 돈키호테\n- 피해량 +30%\n- 마지막 코인 적중시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Don Quixote\n- Deal +30% damage\n- On final Coin Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Don Quixote, Fikserka Biura Klin[TabExplain]\n- Obrażenia +30%\n- Przy trafieniu ostatnią monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
329. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 싱클레어\n- 피해량 +30%\n- 마지막 코인 적중시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Sinclair\n- Deal +30% damage\n- On final Coin Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Sinclair, Fikser Biura Klin[TabExplain]\n- Obrażenia +30%\n- Przy trafieniu ostatnią monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
331. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% damage on Critical Hit
   PL: Obrażenia krytyczne +30%
332. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111605].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Umiejętność 5 (×0) (ulepszenie 3) — nazwa] ...전원 격돌 준비.
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 8 · monety: 3 (+4)
   limit: do 50 znaków
   EN: ... All units, engage for collision.
   PL: …Wszystkie jednostki, gotowość do zderzenia.
335. [Umiejętność 5 (×0) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 위력 8당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Vibration] 위력 8당, 최종 위력 +1 (최대 2)\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 행동 가능한 아군 쐐기 사무소[TabExplain] 소속 인격 수만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +60% (집중 전투인 경우, 부위로 판정)\n[EndSkill]\n- 자신의 [ComboWedgeDawn] 모두 소모
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Vibration], [TabExplain], [EndSkill], [ComboWedgeDawn]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: [WhenUse] Coin Power +1 for every 8 [Breath] Potency on self (max 2)\n[WhenUse] Final Power +1 for every 8 [Vibration] Potency on target (max 2)\n[WhenUse]\n- Gain +3 [Breath] Count\n- Gain Atk Weight equal to the number of other non-immobilized[TabExplain] allied "Wedge Office[TabExplain]" Identities (max 2)\n[WhenUse] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[EndSkill]\n- Consume all [ComboWedgeDawn] on self
   PL: [WhenUse] Za każde 8 pkt mocy efektu [Breath] na sobie: moc monety +1 (maks. 2)\n[WhenUse] Za każde 8 pkt mocy efektu [Vibration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] \n- Zyskuje: [Breath] (licznik +3)\n- Waga ataku rośnie o liczbę innych zdolnych do działania sojuszniczych Tożsamości Biura Klin[TabExplain] (maks. 2)\n[WhenUse] Obrażenia +60% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[EndSkill] \n- Zużywa w całości: [ComboWedgeDawn]
336. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 327 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationCollapse]로 [FusionVibration]
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationCollapse], [FusionVibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [OnSucceedAttack] Trigger [FusionVibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Wywołuje: [FusionVibration] (nowy rodzaj: [VibrationCollapse])
338. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 15%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pierce damage equal to 15% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje obrażenia od Przebicia równe 15% końcowych obrażeń tej monety
339. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 4 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 해결사 파우스트\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 3 부여\n- [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [Combustion], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [ComboSkill]: Dawn Office[TabExplain] Fixer Faust\n- Deal +20% damage\n- [OnSucceedAttack] Inflict 3 [Combustion]\n- [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [ComboSkill]: Faust, Fikserka Biura Jutrzenka[TabExplain]\n- Obrażenia +20%\n- [OnSucceedAttack] Nakłada: [Combustion] 3\n- [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
340. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
341. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 15%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 3 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 돈키호테\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Don Quixote\n- Deal +20% damage on Critical Hit\n- [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [ComboSkill]: Don Quixote, Fikserka Biura Klin[TabExplain]\n- Obrażenia krytyczne +20%\n- [OnSucceedAttack] Nakłada: [Vibration] 2
343. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 4 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 싱클레어\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#1].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Sinclair\n- Deal +20% damage on Critical Hit\n- [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ComboSkill]: Sinclair, Fikser Biura Klin[TabExplain]\n- Obrażenia krytyczne +20%\n- [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
344. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 15%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 4 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 2 부여\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ComboSkill], [TabExplain], [OnSucceedAttack], [Combustion], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +20% damage\n- [OnSucceedAttack] Inflict 2 [Combustion]\n- [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- [OnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count
   PL: [ComboSkill]: Gregor, szef Biura Jutrzenka[TabExplain]\n- Obrażenia +20%\n- [OnSucceedAttack] Nakłada: [Combustion] 2\n- [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n- [OnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1
348. [Umiejętność 6 (×0) (ulepszenie 3) — nazwa] 새벽 뒤 꿰뚫어 오는 쐐기
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 8 · monety: 3 (+4)
   limit: do 50 znaków
   EN: The Wedge in the Wake of Dawnbreak
   PL: Klin nadciągający za świtem
349. [Umiejętność 6 (×0) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 위력 8당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Vibration] 위력 8당, 최종 위력 +1 (최대 2)\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 행동 가능한 아군 쐐기 사무소[TabExplain] 소속 인격 수만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +60% (집중 전투인 경우, 부위로 판정)\n[WinDuel] [VibrationCollapse]로 [FusionVibration]\n[EndSkill]\n- 자신의 [ComboWedgeDawn] 모두 소모
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Vibration], [TabExplain], [WinDuel], [VibrationCollapse], [FusionVibration], [EndSkill], [ComboWedgeDawn]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement; [EndSkill] = [공격 종료시] / [Attack End]; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: [WhenUse] Coin Power +1 for every 8 [Breath] Potency on self (max 2)\n[WhenUse] Final Power +1 for every 8 [Vibration] Potency on target (max 2)\n[WhenUse]\n- Gain +3 [Breath] Count\n- Gain Atk Weight equal to the number of other non-immobilized[TabExplain] allied "Wedge Office[TabExplain]" Identities (max 2)\n[WhenUse] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WinDuel] Trigger [FusionVibration] into [VibrationCollapse]\n[EndSkill]\n- Consume all [ComboWedgeDawn] on self
   PL: [WhenUse] Za każde 8 pkt mocy efektu [Breath] na sobie: moc monety +1 (maks. 2)\n[WhenUse] Za każde 8 pkt mocy efektu [Vibration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] \n- Zyskuje: [Breath] (licznik +3)\n- Waga ataku rośnie o liczbę innych zdolnych do działania sojuszniczych Tożsamości Biura Klin[TabExplain] (maks. 2)\n[WhenUse] Obrażenia +60% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[WinDuel] Wywołuje: [FusionVibration] (nowy rodzaj: [VibrationCollapse])\n[EndSkill] \n- Zużywa w całości: [ComboWedgeDawn]
350. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 327 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pierce damage equal to 20% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje obrażenia od Przebicia równe 20% końcowych obrażeń tej monety
352. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 해결사 파우스트\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 3 부여\n- [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 4 — opis] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 2 부여\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 3 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 돈키호테\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 4 — opis] [ComboSkill] : 쐐기 사무소[TabExplain] 해결사 싱클레어\n- 크리티컬 피해량 +20%\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +100%
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +100% damage on Critical Hit
   PL: Obrażenia krytyczne +100%
359. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해
   źródło: Skills_personality-11.json :: dataList[id=1111608].levelList[level=3].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Obrona (ulepszenia 1,4) — nazwa] 숨 고르기
   źródło: Skills_personality-11.json :: dataList[id=1111604].levelList[level=1].name ; dataList[id=1111604].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Catch Breath
   PL: Złapanie oddechu
363. [Obrona (ulepszenie 1) — opis] [StartBattle] [SupportProtect] 1 얻음 (턴당 2회)\n[OnSucceedEvade]\n- [Breath] 2 얻음 (턴 당 3회)\n- 다음 턴에 [Agility] 2 얻음 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111604].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SupportProtect], [OnSucceedEvade], [Breath], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: [StartBattle] Gain 1 [SupportProtect] (2 times per turn)\n[OnSucceedEvade] \n- Gain 2 [Breath] (3 times per turn)\n- Gain 2 [Agility] next turn (once per turn)
   PL: [StartBattle] Zyskuje: [SupportProtect] 1 (2 razy na turę)\n[OnSucceedEvade]\n- Zyskuje: [Breath] 2 (3 razy na turę)\n- Zyskuje na następną turę: [Agility] 2 (1 raz na turę)
364. [Obrona (ulepszenie 4) — opis] [StartBattle] [SupportProtect] 1 얻음 (턴당 2회)\n<style="highlight">[WhenUse] 자신의 [Breath] 위력 3당, 코인 위력 +1 (최대 2)</style>\n[OnSucceedEvade]\n- [Breath] 2 얻음 (턴 당 3회)\n- 다음 턴에 [Agility] 2 얻음 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111604].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [SupportProtect], [WhenUse], [Breath], [OnSucceedEvade], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste
   EN: [StartBattle] Gain 1 [SupportProtect] (2 times per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 3 [Breath] Potency on self (max 2)</style>\n[OnSucceedEvade] \n- Gain 2 [Breath] (3 times per turn)\n- Gain 2 [Agility] next turn (once per turn)
   PL: [StartBattle] Zyskuje: [SupportProtect] 1 (2 razy na turę)\n<style="highlight">[WhenUse] Za każde 3 pkt mocy efektu [Breath] na sobie: moc monety +1 (maks. 2)</style>\n[OnSucceedEvade]\n- Zyskuje: [Breath] 2 (3 razy na turę)\n- Zyskuje na następną turę: [Agility] 2 (1 raz na turę)
365. [Obrona (ulepszenie 1) — nazwa] 물러서도록
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].name
   kontekst: grzech: Envy · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Step Aside.
   PL: Odsuń się.
366. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n[WhenUse] 자신의 잃은 체력 20%당 합 위력 +1 (최대 4)\n[WhenUse]\n- [SupportProtect]한 대상 아군과 자신의 정신력 5 회복\n- 최대 체력의 15%만큼 보호막 얻음 (턴당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]
   EN: [DuelCounter]\n[SupportProtect] Exclusive Skill\n[WhenUse] Clash Power +1 for every 20% missing HP on self (max 4)\n[WhenUse]\n- This unit and the ally this unit used [SupportProtect] on heal 5 SP\n- Gain Shield equal to 15% HP (once per turn)
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SupportProtect]\n[WhenUse] Za każde 20% utraconego HP: siła starcia +1 (maks. 4)\n[WhenUse] \n- Ta jednostka i sojusznik chroniony przez efekt [SupportProtect] odzyskują po 5 pkt Poczytalności\n- Zyskuje Tarczę równą 15% maks. HP (1 raz na turę)
367. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Obrona (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Obrona (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Obrona (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Obrona (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-11.json :: dataList[id=1111607].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Pasywka bojowa (od ulepszenia 1) — nazwa] 불굴
   źródło: Passives.json :: dataList[id=1111602].name
   limit: do 40 znaków
   EN: Unrelenting
   PL: Niezłomność
374. [Pasywka bojowa (od ulepszenia 1) — opis] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 다음 효과가 발동 (전투당 1회)\n- 해당 피해를 받지 않고 해당 턴 동안 체력이 1 미만으로 감소하지 않음\n- 턴 종료 시, 최대 체력의 50%만큼 체력 회복\n- 이번 전투 동안 받는 피해량 -20%
   źródło: Passives.json :: dataList[id=1111602].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In this Encounter, when this unit takes damage that brings its HP down to 0, apply the following effects (once per Encounter):\n- Nullify that damage; then, this unit's HP cannot drop below 1 for the turn\n- Turn End: Heal 50% HP\n- Take -20% damage for this Encounter
   PL: Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0, działają poniższe efekty (1 raz na walkę)\n- Nie otrzymuje tych obrażeń i do końca tury HP nie spada poniżej 1\n- Na koniec tury odzyskuje HP równe 50% maks. HP\n- Do końca tej walki otrzymywane obrażenia -20%
375. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 체력이 0이 되는 피해를 받으면, 체력이 1 미만으로 감소하지 않음
   źródło: Passives.json :: dataList[id=1111602].summary
   limit: do 160 znaków
   EN: When this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1
   PL: Po otrzymaniu obrażeń, które sprowadziłyby HP do 0, HP nie spada poniżej 1
376. [Pasywka bojowa (od ulepszenia 1) — nazwa] 쐐기 사무소
   źródło: Passives.json :: dataList[id=1111603].name
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
377. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시, 자신을 포함한 전장에 있는 아군 쐐기 사무소[TabExplain] 소속 인격이 2명 이상이면, 모든 아군 쐐기 사무소[TabExplain] 소속 인격에게 해당 인원 수만큼 [WedgeOffice] 부여
   źródło: Passives.json :: dataList[id=1111603].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: [TabExplain], [WedgeOffice]
   znaczenie tagów: [WedgeOffice] = 쐐기 사무소 / Wedge Office
   EN: Turn Start: If there are 2+ allied "Wedge Office[TabExplain]" Identities (including this unit) on the field, apply [WedgeOffice] Stack on all allied "Wedge Office[TabExplain]" Identities equal to the number of the said Identities on the field
   PL: Na początku tury, jeśli na polu walki są co najmniej 2 sojusznicze Tożsamości Biura Klin[TabExplain] (wliczając tę), nakłada na wszystkie sojusznicze Tożsamości Biura Klin[TabExplain] efekt [WedgeOffice] o wartości równej ich liczbie
378. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [WedgeOffice] 부여
   źródło: Passives.json :: dataList[id=1111603].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WedgeOffice]
   znaczenie tagów: [WedgeOffice] = 쐐기 사무소 / Wedge Office
   EN: Apply [WedgeOffice]
   PL: Nakłada: [WedgeOffice]
379. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — nazwa] 쐐기식 창술
   źródło: Passives.json :: dataList[id=1111601].name
   limit: do 40 znaków
   EN: Wedge-style Spearmanship
   PL: Włócznictwo stylu Klina
380. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — opis] 자신의 스킬로 가하는 [VibrationExplosion]의 흐트러짐 피해량 +10%\n전투 시작시 [PenetrateResultUp], [PenetrateDamageUp] 1 얻음
   źródło: Passives.json :: dataList[id=1111601].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [PenetrateResultUp], [PenetrateDamageUp]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Increase the Stagger Threshold raise by +10% for [VibrationExplosion] triggered by this unit's Skills\nCombat Start: Gain 1 [PenetrateResultUp] and 1 [PenetrateDamageUp]
   PL: Obrażenia przełamania od efektu [VibrationExplosion] z własnych umiejętności +10%\nNa początku walki zyskuje: [PenetrateResultUp] 1, [PenetrateDamageUp] 1
381. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — tekst klimatyczny] 창끝을 날카롭게 가는 것만으로는 관통력을 높이는 데 한계가 있고, 특허 받은 합금이나 유적에서 발견되는 재료로 만든 창은 어지간한 사무소의 몇년치 예산과 맞먹는다. 반면 주변에 흐르는 바람을 무기에 휘감는 기술은, 다루는 공방이 많고 들어가는 값에 비해 관통력 또한 뛰어나다.\n쐐기 사무소의 창도 이러한 기술을 다루는 공방에서 만들어졌다. 이는 회전을 적극적으로 섞는 쐐기 사무소의 창술과 합쳐져, 여태껏 수많은 적을 꿰뚫었다.
   źródło: Passives.json :: dataList[id=1111601].flavor
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is only so much piercing power to be gained from sharpening a spearhead. Spears forged from Patented alloys or rare materials recovered from the Ruins may offer greater results, but their price can rival several years' worth of an ordinary Fixer Office's budget. A far more economical approach is to harness the surrounding currents of wind and coil them around the weapon, granting it formidable piercing power at a fraction of the cost. The technique is well-established, with many Workshops offering their own implementations.\nWedge Office's spears are the handiwork of one such Workshop. Combined with the Office's distinctive spearwork, which makes masterful use of twisting and rotational movements, these weapons have run countless foes through.
   PL: Samym ostrzeniem grotu przebijalności nie zwiększy się bez końca, a włócznie z opatentowanych stopów czy materiałów znajdowanych w Ruinach kosztują tyle co kilkuletni budżet niejednego biura. Tymczasem sztuka owijania broni krążącym wokół wiatrem, którą para się wiele warsztatów, daje świetną przebijalność za ułamek tej ceny.\nWłócznie Biura Klin też wyszły z warsztatu biegłego w tej technice. W połączeniu ze sztuką włóczni Biura, śmiało wykorzystującą obroty, przeszyły niezliczonych wrogów.
382. [Pasywka bojowa (od ulepszenia 3) — nazwa] 쐐기 원호
   źródło: Passives.json :: dataList[id=1111604].name
   limit: do 40 znaków
   EN: Assistance of the Wedge
   PL: Wsparcie Klina
383. [Pasywka bojowa (od ulepszenia 3) — opis] 자신을 포함한 아군 인격이 스킬 사용시, [ComboWedge] 1 얻음 (인격당 턴당 1회)\n자신을 포함한 아군 쐐기 사무소[TabExplain] 또는 새벽 사무소[TabExplain] 소속 인격이 합 승리시, [ComboWedge] 2 얻음 (인격당 턴당 1회)\n\n자신의 공격 종료시 자신이 보유한 [ComboWedge]가 25 이상이면, '쐐기 대형 전개' 사용 (턴당 1회)
   źródło: Passives.json :: dataList[id=1111604].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [ComboWedge], [TabExplain]
   znaczenie tagów: [ComboWedge] = 승기 / Momentum
   EN: On Skill Use by an allied Identity (including this unit), gain 1 [ComboWedge] (once per turn per Identity)\nOn Clash Win by an allied "Wedge Office[TabExplain]" or "Dawn Office[TabExplain]" Identity, gain 2 [ComboWedge] (once per turn per Identity)\n\nAt this unit's Attack End, if this unit has 25+ [ComboWedge], use "Assume Wedge Formation" (once per turn)
   PL: Gdy sojusznicza Tożsamość (wliczając tę) używa umiejętności, zyskuje: [ComboWedge] 1 (1 raz na turę na Tożsamość)\nGdy sojusznicza Tożsamość Biura Klin[TabExplain] lub Biura Jutrzenka[TabExplain] (wliczając tę) wygrywa starcie, zyskuje: [ComboWedge] 2 (1 raz na turę na Tożsamość)\n\nJeśli po ataku [ComboWedge] wynosi co najmniej 25, używa ‘Szyk klina’ (1 raz na turę)
384. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 보유한 [ComboWedge]가 25 이상이면, '쐐기 대형 전개' 사용
   źródło: Passives.json :: dataList[id=1111604].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ComboWedge]
   znaczenie tagów: [ComboWedge] = 승기 / Momentum
   EN: At 25+ [ComboWedge], use "Assume Wedge Formation"
   PL: Jeśli [ComboWedge] wynosi co najmniej 25, używa ‘Szyk klina’
385. [Pasywka bojowa (od ulepszenia 3) — tekst klimatyczny] 대부분의 해결사 사무소는 협력을 통해 서로의 부족함을 보완한다.\n그 중에서도 호흡이 잘 맞는 사무소들은 더 많은 정보를 교류하고 신뢰를 쌓아 형제처럼 지내기도 한다.
   źródło: Passives.json :: dataList[id=1111604].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Most Fixer Offices work together to make up for one another's shortcomings.\n\nSome Offices, however, find themselves so perfectly in sync that their partnership grows into something more. As they exchange information and forge deeper bonds of trust, they may eventually come to regard one another as siblings.
   PL: Większość biur Fikserów łata swoje braki współpracą.\nTe, którym oddycha się w jednym rytmie, wymieniają więcej wieści, nabierają do siebie zaufania i żyją niekiedy jak rodzeństwo.
386. [Pasywka bojowa (od ulepszenia 3) — nazwa] 새벽 쐐기
   źródło: Passives.json :: dataList[id=1111605].name
   limit: do 40 znaków
   EN: Dawn - Wedge
   PL: Świt - Klin
387. [Pasywka bojowa (od ulepszenia 3) — opis] 아군 새벽 사무소[TabExplain] 대표 그레고르 인격이 ‘새벽녘’ 스킬 사용 시 아래 효과 적용\n- [ComboSkill] : 쐐기 사무소 대표 오티스\n· [WhenUse] 피해량 +30%\n· [WhenUse] 아군 쐐기 사무소 대표 오티스 인격의 [ComboWedgeDawn] 1 증가\n\n턴 시작시 자신이 보유한 [ComboWedgeDawn] 수치에 따라 기본 스킬 하나를 아래 스킬 중 하나로 변경\n- [ComboWedgeDawn]가 4면 ‘...전원 격돌 준비.’\n- [ComboWedgeDawn]가 5면 ‘새벽 뒤 꿰뚫어 오는 쐐기’\n(가장 왼쪽 슬롯의 아래 스킬 우선 변경. 변경된 스킬을 이미 보유 중이면 새로 변경하지 않고, 해당 스킬을 수치에 맞는 스킬로 교체함)
   źródło: Passives.json :: dataList[id=1111605].desc
   limit: do 1040 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [ComboSkill], [WhenUse], [ComboWedgeDawn]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [WhenUse] = [사용시] / [On Use]; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: Apply the following when allied Dawn Office[TabExplain] Rep Gregor Identity uses the "Crack of Dawn" Skill:\n- [ComboSkill]: Wedge Office[TabExplain] Rep Outis\n · [WhenUse] Deal +30% damage\n · [WhenUse] Allied Wedge Office[TabExplain] Rep Outis gains 1 [ComboWedgeDawn]\n\nTurn Start: Convert one of this unit's Base Skills based on [ComboWedgeDawn] Stack on self\n · At 4 [ComboWedgeDawn], convert the said Skill into "... All units, engage for collision."\n · At 5 [ComboWedgeDawn], convert the said Skill into "The Wedge in the Wake of Dawnbreak"\n(prioritizes the Skill on the leftmost Slot's bottom row on this unit's Dashboard. If this unit already has one of the Skills above, the said Skill will not be duplicated; instead, the said Skill will be replaced by the Skill corresponding to the [ComboWedgeDawn] Stack condition)
   PL: Gdy sojusznicza Tożsamość Gregor, szef Biura Jutrzenka[TabExplain], używa umiejętności ‘Brzask’, działa:\n- [ComboSkill]: Outis, szef Biura Klin\n· [WhenUse] Obrażenia +30%\n· [WhenUse] [ComboWedgeDawn] sojuszniczej Tożsamości Outis, szefa Biura Klin: +1\n\nNa początku tury, zależnie od wartości efektu [ComboWedgeDawn], 1 podstawowa umiejętność zmienia się w jedną z poniższych\n- Przy [ComboWedgeDawn] równym 4: ‘…Wszystkie jednostki, gotowość do zderzenia.’\n- Przy [ComboWedgeDawn] równym 5: ‘Klin nadciągający za świtem’\n(Najpierw dolna umiejętność pierwszego slotu od lewej. Jeśli jest już wśród posiadanych, nie dochodzi nowa, lecz ta zostaje zastąpiona umiejętnością zgodną z wartością)
388. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 새벽 사무소[TabExplain] 대표 그레고르의 ‘새벽녘’ 스킬 강화
   źródło: Passives.json :: dataList[id=1111605].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Empower Dawn Office[TabExplain] Rep Gregor's "Crack of Dawn" Skill
   PL: Wzmacnia umiejętność ‘Brzask’ Gregora, szefa Biura Jutrzenka[TabExplain]
389. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Pride) — nazwa] 가속랜스
   źródło: Passives.json :: dataList[id=1111621].name
   limit: do 40 znaków
   EN: Acceleration Lance
   PL: Lanca przyspieszenia
390. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Pride) — opis] 모든 아군의 관통 스킬 피해량 +5%
   źródło: Passives.json :: dataList[id=1111621].desc
   limit: do 120 znaków
   EN: All allies' Pierce Skills deal +5% damage
   PL: Obrażenia umiejętności typu Przebicie wszystkich sojuszników +5%
391. [Kwestia głosowa [get_11116_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=get_11116_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Kwestia głosowa [get_11116_1] (Identity Acquisition)] 그 친구도 참… 곤란한 걸 떠넘기고 갔군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=get_11116_1].dlg
   limit: do 120 znaków
   EN: That old friend left me with quite the troublesome little fellow...
   PL: Ten mój przyjaciel… zostawił mi na głowie niezły kłopot.
393. [Kwestia głosowa [lobby_morning_11116_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_morning_11116_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Kwestia głosowa [lobby_morning_11116_1] (Morning Greeting)] 그녀석에게 듣던 대로… 쌍화차 타는 솜씨는 마음에 드는군. …그밖에 쓸모라는 것도 있으면 좋을 것 같은데.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_morning_11116_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just as he said... You certainly are masterful at making a fine cup of ssanghwa-cha.\n... Now, if only you could prove useful in any other capacity.
   PL: Tak jak mówił… ziołową herbatę parzysz, że aż miło. …Przydałoby się, żebyś był pożyteczny i do czegoś innego.
395. [Kwestia głosowa [lobby_noon_11116_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_noon_11116_1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Kwestia głosowa [lobby_noon_11116_1] (Afternoon Greeting)] 기왕이면 돕고 사는 편이 낫지 않겠나? 대단한 것도 아니야. 점심거리를 사러갈 때, 바쁜 사람 대신 한끼를 더 사오는 것. 협력은 거기서부터가 시작이지.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_noon_11116_1].dlg
   limit: do 340 znaków
   EN: Life runs more smoothly when people lend one another a hand, does it not? It need not be some grand gesture. When you step out for lunch, bring something back for the colleague buried in work. Cooperation begins with learning to spare someone that much consideration.
   PL: Skoro już się żyje, czy nie lepiej sobie pomagać? To nic wielkiego. Gdy idziesz po coś na obiad, kup jeszcze jedną porcję dla kogoś, kto jest zajęty. Od tego zaczyna się współpraca.
397. [Kwestia głosowa [lobby_night_11116_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_night_11116_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Kwestia głosowa [lobby_night_11116_1] (Evening Greeting)] 벌써 이런 시간인가…? 요근래 줄곧 어두침침한 상태에서 의뢰를 해치우다보니, 밤만 되면 신경이 곤두서는군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=lobby_night_11116_1].dlg
   limit: do 200 znaków
   EN: Is it nightfall already...? Lately, I've been spending so much time clearing contracts in the gloom that the hour alone is enough to set my nerves on edge.
   PL: Już ta godzina…? Ostatnio tyle zleceń załatwiałam w półmroku, że jak tylko zapada noc, nerwy mam napięte jak struny.
399. [Kwestia głosowa [smalltalk_11116_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Kwestia głosowa [smalltalk_11116_1] (Chatter #1)] 돈키호테, 싱클레어. 지금 햇병아리 구경이나 할 때인가? 장비나 제대로 점검하도록.\n전원은 제대로 들어오는지, 팔을 휘두를 때 걸리적거리는 부분은 없는지. 사소한 부주의가 현장에서 목숨을 좌우한다는 건… 너희들도 이젠 잘 알지 않나.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Don Quixote. Sinclair. If you have the time to waste gawking at that greenhorn, I'm sure you can spare some for your equipment. You know the drill—check that the power comes on, make sure nothing catches when you swing your arms... You both know by now that the smallest inattention can cost lives on the battlefield.
   PL: Don Quixote, Sinclair. Czas teraz na oglądanie żółtodzioba? Lepiej porządnie sprawdźcie sprzęt.\nCzy zasilanie działa, czy nic nie zawadza przy wymachu ręką. Że drobna nieuwaga decyduje w terenie o życiu… to chyba już dobrze wiecie.
401. [Kwestia głosowa [smalltalk_11116_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Kwestia głosowa [smalltalk_11116_2] (Chatter #2)] 당장 도서관으로 처들어가서 동료의 책을 탈환하고 싶나? 전투 재능은 나쁘지 않아 보이는데, 판단력이 나쁘군.\n꼬맹이들이 준비하는 동안, 심호흡이라도 하고 있도록. 그 초조함이 전장에서 우리의 발목을 잡는다면… 네놈을 먼저 꿰뚫어 죽일 테니.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_2].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You want to storm the Library this instant and reclaim the books of your colleagues? I don't think so. It's a shame your judgment has yet to catch up to what promise you have in combat.\nTake a few deep breaths while the kids finish preparing. And remember this before we depart: as soon as I see your impatience starting to trip us up on the battlefield... you'll be the first one I stab dead.
   PL: Chcesz od razu wpaść do Biblioteki i odbić księgi towarzyszy? Talent do walki masz niezły, ale osąd marny.\nPóki maluchy się szykują, pooddychaj głęboko. Jeśli ta niecierpliwość będzie nam w walce kulą u nogi… ciebie przeszyję pierwszego.
403. [Kwestia głosowa [smalltalk_11116_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_3].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Kwestia głosowa [smalltalk_11116_3] (Chatter #3)] 결국 협회도, 날개도, 손가락도… 뒤틀림에 대해서는 아는 게 없었다. 도서관과 연관이 있다는 것도 근거 없는 추측에 불과하고…\n흐음… 뒤틀림 탐정. 그 수상쩍은 자에게 뭐라도 물어볼 걸 그랬군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_3].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Associations, the Wings, the Fingers...  For all their reach, they proved to be clueless about what to make of the Distortions. Even the phenomenon's supposed connection to the Library has nothing behind it but guesswork...\nHmm... The Distortion Detective—I should have questioned that suspicious individual while I had the chance.
   PL: Ostatecznie ani Stowarzyszenia, ani Skrzydła, ani Palce… nic nie wiedziały o Zniekształceniach. To, że mają związek z Biblioteką, to też tylko domysł bez podstaw…\nHmm… Detektyw Zniekształceń. Trzeba było zapytać o cokolwiek tego podejrzanego typa.
405. [Kwestia głosowa [smalltalk_11116_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_4].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Kwestia głosowa [smalltalk_11116_4] (Post-Uptie Chat 1)] …착각하지 마라. 인간은 이타적이지 않다. 누군가를 위해 목숨을 바치는 것조차 자신을 위한 변명에 불과하지.\n네놈은 스스로가 사무소를 위해 행동한다고 굳게 믿고 있는 것 같다만… 그 어리석은 믿음은 결국 주위의 사람들을 좀 먹고, 파멸로 이끌 거다.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_4].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Don't flatter yourself—truly selfless people don't exist. Even self-sacrifice is ultimately a self-serving excuse.\nYou seem utterly convinced that you're acting for the good of your Office... That foolish conviction will slowly eat away at your peers and lead them to damnation.
   PL: …Nie łudź się. Człowiek nie jest altruistą. Nawet oddanie życia za kogoś to tylko wymówka dla samego siebie.\nTy chyba święcie wierzysz, że działasz dla dobra biura… ale ta głupia wiara w końcu przeżre ludzi wokół i doprowadzi ich do zguby.
407. [Kwestia głosowa [smalltalk_11116_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_5].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Kwestia głosowa [smalltalk_11116_5] (Post-Uptie Chat 2)] 서커스장을 실제로 본 건 그날이 처음이었다. 신비로우면서도 소름이 돋을 만큼 스산한 공간이었지.\n그곳에서 시작된 서커스는… 마치 지옥 속의 축제 같더군. 움직임이 일정하지 않아 예측은 번번이 빗나갔고, 그 탓에 매순간 계산기를 새로 두드려야 했으니.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=smalltalk_11116_5].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That was the first time I had ever seen the Circus in person. Their lair was mysterious and terrifyingly bleak, enough to make my skin crawl.\nThe performance that followed could have passed for a festival in hell, for lack of a better word—their movements followed no specific pattern, and every prediction fell apart. I was forced to run afresh the numbers of possible outcomes at every turn.
   PL: Tamtego dnia pierwszy raz zobaczyłam cyrk na własne oczy. Miejsce tajemnicze, a zarazem tak ponure, że ciarki przechodziły po plecach.\nPrzedstawienie, które się tam zaczęło… było jak festyn w piekle. Ruchy bez żadnego wzorca, przewidywania co rusz chybiały, więc w każdej chwili trzeba było liczyć wszystko od nowa.
409. [Kwestia głosowa [neglect_11116_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=neglect_11116_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Kwestia głosowa [neglect_11116_1] (Idle)] …간만의 여유라고? 하. 해결사 사무소에 일거리가 없다는 게 기분 좋은 일은 아닐텐데.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=neglect_11116_1].dlg
   limit: do 140 znaków
   EN: ... A welcome quiet spell, you say? Hah. A Fixer Office starved of work is nothing to be pleased about.
   PL: …Chwila wytchnienia, mówisz? Ha. Biuro Fikserów bez roboty to nie powód do radości.
411. [Kwestia głosowa [gacksung_11116_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=gacksung_11116_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Kwestia głosowa [gacksung_11116_1] (Uptying)] 도시의 사냥꾼을 상대로, 정보를 너무 많이 줬다고 생각하지 않나?\n이제 더 셈할 것도 없으니, 빠르고 확실하게 꿰뚫어주지.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=gacksung_11116_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rather generous with your intel, aren't you? An unwise habit when facing a hunter of the City.\nThere are no more possible scenarios left to calculate—just a swift, sure thrust to stab you through.
   PL: Czy nie za dużo informacji dałeś łowcy z Miasta?\nNie ma już czego liczyć, więc przeszyję cię szybko i pewnie.
413. [Kwestia głosowa [formation_11116_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=formation_11116_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Kwestia głosowa [formation_11116_1] (Deployment)] 어이, 꼬맹이들. 준비는 만전이겠지? <color=#8b9c15>당연하죠.</color> <color=#ffef23>물론이라네!</color>
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=formation_11116_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, <color=#ffef23>, \n
   EN: Hey, kids. Preparations complete, I trust?\n<color=#8b9c15>Of course.</color>\n<color=#ffef23>Aye, 'tis all in order!</color>
   PL: Hej, maluchy. Wszystko gotowe? <color=#8b9c15>Jasne.</color> <color=#ffef23>Ma się rozumieć!</color>
415. [Kwestia głosowa [battleentry_11116_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battleentry_11116_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Kwestia głosowa [battleentry_11116_1] (Stage Entry)] 목숨이 걸린 이상, 예의 차릴 틈은 없을 거다.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battleentry_11116_1].dlg
   limit: do 120 znaków
   EN: We can't afford to bother with courtesy when our very lives are at risk.
   PL: Gdy w grę wchodzi życie, nie będzie czasu na grzeczności.
417. [Kwestia głosowa [battle_select_11116_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_select_11116_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Kwestia głosowa [battle_select_11116_1] (Viewed in Battle)] 사전에 논의한대로, 대화는 수신호로 대체한다. 가까이 다가오지 말고, 적에게 집중하도록.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_select_11116_1].dlg
   limit: do 130 znaków
   EN: As discussed, we will communicate by hand signals. Keep your distance and your focus on the enemies.
   PL: Zgodnie z ustaleniami rozmowę zastępują sygnały ręczne. Nie podchodzić, skupić się na wrogu.
419. [Kwestia głosowa [battle_endcommand_11116_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_endcommand_11116_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Kwestia głosowa [battle_endcommand_11116_1] (Commencing Attack)] 격돌!
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_endcommand_11116_1].dlg
   limit: do 120 znaków
   EN: Engage for collision!
   PL: Zderzenie!
421. [Kwestia głosowa [battle_enemy_break_11116_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_enemy_break_11116_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Kwestia głosowa [battle_enemy_break_11116_1] (Enemy Stagger)] 아직은 애송이로군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_enemy_break_11116_1].dlg
   limit: do 120 znaków
   EN: Still wet behind the ears.
   PL: Jeszcze żółtodziób.
423. [Kwestia głosowa [battle_break_11116_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_break_11116_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Kwestia głosowa [battle_break_11116_1] (Staggered)] 쯧. 예전만 못하군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_break_11116_1].dlg
   limit: do 120 znaków
   EN: Tsk. I used to be sharper.
   PL: Tsk. Już nie to, co dawniej.
425. [Kwestia głosowa [battle_kill_11116_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_kill_11116_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Kwestia głosowa [battle_kill_11116_1] (Enemy Killed)] 어중간함의 결과다.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_kill_11116_1].dlg
   limit: do 120 znaków
   EN: This is the price of your uncertain actions.
   PL: Oto skutek połowiczności.
427. [Kwestia głosowa [battle_dead_11116_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_dead_11116_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Kwestia głosowa [battle_dead_11116_1] (Death)] …나도 이젠, 기력이 쇠했나.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_dead_11116_1].dlg
   limit: do 120 znaków
   EN: ... Perhaps the years... have caught up with me, too...
   PL: …Czyżby i mnie opuszczały już siły.
429. [Kwestia głosowa [choice_success_p_11116_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=choice_success_p_11116_2].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Kwestia głosowa [choice_success_p_11116_2] (Check Passed)] 핵심을 꿰뚫었군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=choice_success_p_11116_2].dlg
   limit: do 120 znaków
   EN: Stabbed right through the heart of it.
   PL: W samo sedno.
431. [Kwestia głosowa [choice_fail_n_11116_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=choice_fail_n_11116_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Kwestia głosowa [choice_fail_n_11116_1] (Check Failed)] 참 생각 없군.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=choice_fail_n_11116_1].dlg
   limit: do 120 znaków
   EN: Did thinking it through never occur to you?
   PL: Ale bezmyślność.
433. [Kwestia głosowa [battle_clear_11116_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_clear_11116_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Kwestia głosowa [battle_clear_11116_1] (Victory Cry)] 그새 도망쳤나… 8시의 서커스, 예상보다 더 골치아픈 놈들이었군\n사건을 해결하진 못했지만, 대충 견적은 잡았으니… 나머지는 다음을 기약하지.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_clear_11116_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They've slipped away already... The 8 o'clock Circus is more trouble than I accounted for.\nCouldn't put an end to the case, but we've sized up the job pretty well. Let's settle the outstanding business another day.
   PL: Zdążyli już uciec… Cyrk o Ósmej okazał się bardziej kłopotliwy, niż przypuszczałam.\nSprawy nie zamknęliśmy, ale mniej więcej wiemy, z czym mamy do czynienia… resztę załatwimy następnym razem.
435. [Kwestia głosowa [battle_clear_ex_11116_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_clear_ex_11116_1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Kwestia głosowa [battle_clear_ex_11116_1] (Extra Conditions Fulfilled)] 맞수가 없는 걸 보니, 그래도 아직 내 솜씨가 녹슬진 않았군. 훗, 이젠 그 친구보다 내가 낫겠어.\n꼬맹이들, 책 다 챙겼으면 마무리하고 돌아간다. 드잡이질은 돌아가서 하도록.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_clear_ex_11116_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems I haven't lost my edge after all—not one of them proved to be a proper match in the end. Heh... I may even have the better of that old friend of mine by now.\nKids, wrap things up if you're done securing the books. We're heading back. You can scuffle all you like once we're back in the Office.
   PL: Skoro nikt mi nie dorównał, ręka jeszcze mi nie zardzewiała. He, teraz chyba jestem lepsza od tamtego przyjaciela.\nMaluchy, jeśli macie już księgi, kończymy i wracamy. Przepychanki zostawcie na potem.
437. [Kwestia głosowa [battle_defeat_11116_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_defeat_11116_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Kwestia głosowa [battle_defeat_11116_1] (Defeat Wail)] …탈출 장치는 제대로 작동했군… 핫, 이제와서 이런 물러터진 모습이라니… 나도 그 친구도… 나이를 먹긴 먹었나.
   źródło: PersonalityVoiceDlg/Voice_Outis_Wedge_11116.json :: dataList[id=battle_defeat_11116_1].dlg
   limit: do 190 znaków
   EN: ... The escape apparatus worked... Hah, can't believe I've gotten this soft... Guess age finally caught up with us... my old friend... and I both.
   PL: …Urządzenie ewakuacyjne zadziałało… Ha, żeby teraz tak zmięknąć… I ja, i on… chyba jednak się zestarzeliśmy.

## [?] Perky Penguins Class Captain — Outis — 펭귄반 반장
- ID Tożsamości: `400035` (plik: `Personalities-x1p1c1.json`)

439. [Karta Tożsamości — tytuł] 펭귄반 반장
   źródło: Personalities-x1p1c1.json :: dataList[id=400035].title
   limit: do 40 znaków
   EN: Perky Penguins Class Captain
   PL: Starosta grupy Pingwinków
440. [Karta Tożsamości — nazwa] 오티스
   źródło: Personalities-x1p1c1.json :: dataList[id=400035].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Karta Tożsamości — nazwa z tytułem] 오티스
   źródło: Personalities-x1p1c1.json :: dataList[id=400035].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Karta Tożsamości — opis] 오티스의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400035].desc
   limit: do 120 znaków
   EN: Outis's ??? Identity
   PL: Tożsamość nr ???: Outis

## Kwestie testów Anomalii — Outis: AbDlg_Outis
- plik gry: `AbDlg_Outis.json`

443. [Test Anomalii — 오티스 (Outis) — kwestia] 필승이군요. 이런 작전을 세우시다니, 훌륭합니다.
   źródło: AbDlg_Outis.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Victory is all but guaranteed. Your strategy is truly commendable.
   PL: Zwycięstwo murowane. Znakomita strategia, Kierowniku.
444. [Test Anomalii — 오티스 (Outis) — kwestia] 승률이 높습니다. 저를 내보내시죠.
   źródło: AbDlg_Outis.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: The tide is in our favor. Please leave this to me.
   PL: Szanse są wysokie. Proszę mnie posłać.
445. [Test Anomalii — 오티스 (Outis) — kwestia] 내보내주신다면 실망시키지 않겠습니다.
   źródło: AbDlg_Outis.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: I won’t disappoint you if you so choose to send me.
   PL: Jeśli Kierownik mnie pośle, nie zawiodę.
446. [Test Anomalii — 오티스 (Outis) — kwestia] 작전은 훌륭하지만, 제 역량이 부족하진 않을까 걱정됩니다.
   źródło: AbDlg_Outis.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: While the plan is sound, I fear that my capabilities might be insufficient for it.
   PL: Plan znakomity, ale obawiam się, że moje możliwości mogą nie wystarczyć.
447. [Test Anomalii — 오티스 (Outis) — kwestia] 이런 구린 계획을... 아, 농담이신거군요?
   źródło: AbDlg_Outis.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Who comes up with such a crap— Ah, it was a joke, was it not?
   PL: Kto wymyśla taki chłam… Ach, Kierownik raczy żartować, prawda?
448. [Test Anomalii — 오티스 (Outis) — kwestia] 훌륭한 작전 덕분에 승리했을 뿐입니다.
   źródło: AbDlg_Outis.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: This victory can only be attributed to your excellent planning.
   PL: Zwycięstwo zawdzięczamy wyłącznie znakomitemu planowi.
449. [Test Anomalii — 오티스 (Outis) — kwestia] 저의 실책입니다...
   źródło: AbDlg_Outis.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: The fault is mine…
   PL: To mój błąd…
