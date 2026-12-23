# Grzesznik #02: Faust — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Faust** (파우스트) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] The Index Proselyte: 【Paper Slip】 — Faust — 검지 수행자: 【쪽지】
- ID Tożsamości: `10214` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 57 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Poise, Sinking

1. [Karta Tożsamości — tytuł] 검지 수행자:\n【쪽지】
   źródło: Personalities.json :: dataList[id=10214].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Index Proselyte:\n【Paper Slip】
   PL: Prozelita Wskaziciela:\n[Karteczka]
2. [Karta Tożsamości — nazwa] 파우스트
   źródło: Personalities.json :: dataList[id=10214].name
   limit: do 40 znaków
   EN: Faust
   PL: Faust
3. [Karta Tożsamości — nazwa z tytułem] 파우스트
   źródło: Personalities.json :: dataList[id=10214].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 파우스트의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10214].desc
   limit: do 120 znaków
   EN: Faust's 14th Identity
   PL: Czternasta Tożsamość Faust
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 지령에 따라, 확실하게
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=1].name ; dataList[id=1021401].levelList[level=2].name ; dataList[id=1021401].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 50 znaków
   EN: Unerringly, as the Prescript Demands
   PL: Niezawodnie, jak żąda Nakaz
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n[WhenUse] Gain +2 [Breath] Count
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +10%\n[WhenUse] Zyskuje: [Breath] (licznik +2)
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +10%\n<style="highlight">Jeśli [Breath] na sobie + [Sinking] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
10. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1021401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1<style="highlight"></style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">합 위력 +1</style>, 피해량 <style="highlight">+20%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Clash Power +1</style> and deal <style="highlight">+20%</style> damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: <style="highlight">siła starcia +1</style>, obrażenia <style="highlight">+20%</style>\n[Breath] na sobie + [Sinking] celu: <style="highlight">moc monety +1 za każde 6 (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-02.json :: dataList[id=1021401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict 1 [Sinking]</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Nakłada: [Sinking] 1</style>
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 지령을 수행하며 수행합니다
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=1].name ; dataList[id=1021402].levelList[level=2].name ; dataList[id=1021402].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 60 znaków
   EN: Undertake the Prescript, Again Undertake
   PL: Wykonuję Nakaz i znów wykonuję
15. [Umiejętność 2 (×2) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n[WhenUse] Gain 3 [Breath]
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: siła starcia +1\n[WhenUse] Zyskuje: [Breath] 3
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 3 얻음, <style="highlight">자신의 [Breath] 횟수 1 증가</style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain 3 [Breath] and <style="highlight">+1 [Breath] Count</style>
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: siła starcia +1\n<style="highlight">Jeśli [Breath] na sobie + [Sinking] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] 3, <style="highlight">zyskuje: [Breath] (licznik +1)</style>
19. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Sinking]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Sinking] 1</style>
21. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1021402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style>\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain 3 [Breath] and <style="highlight">+2</style> [Breath] Count
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: <style="highlight">moc końcowa +1</style>\n[Breath] na sobie + [Sinking] celu: <style="highlight">moc monety +1 za każde 6 (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] 3, zyskuje: [Breath] (licznik +<style="highlight">2</style>)
23. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain <style="highlight">2</style> [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] <style="highlight">2</style>
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [Sinking] 횟수 2 증가</style>
   źródło: Skills_personality-02.json :: dataList[id=1021402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict +2 [Sinking] Count</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Nakłada: [Sinking] (licznik +2)</style>
26. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 지령에 따라 당신을 처단하겠습니다.
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].name ; dataList[id=1021403].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 70 znaków
   EN: As the Prescript Demands, You Will Be Eliminated.
   PL: Zgodnie z Nakazem zlikwiduję cię.
27. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 크리티컬 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] [BlessingOfIndexPrescriptAlly]가 6 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [StartBattle], [BlessingOfIndexPrescriptAlly], [SuperCoin], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +20% damage on Critical Hit\nAt 6+ ([Breath] on self + [Sinking] on target), Coin Power +1\n[StartBattle] At 6+ [BlessingOfIndexPrescriptAlly], convert all Coins of this Skill to [SuperCoin]s\n[WhenUse] Gain +3 [Breath] Count
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia krytyczne +20%\nJeśli [Breath] na sobie + [Sinking] celu wynosi co najmniej 6: moc monety +1\n[StartBattle] Jeśli [BlessingOfIndexPrescriptAlly] wynosi co najmniej 6, wszystkie monety zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +3)
28. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [BlessingOfIndexPrescriptAlly] 1당 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptAlly]가 9면, 대신 피해량 +30%
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript
   EN: Deal +2.5% damage for every [BlessingOfIndexPrescriptAlly] (max 20%)\n- At 9 [BlessingOfIndexPrescriptAlly], deal +30% damage instead
   PL: Za każdy pkt efektu [BlessingOfIndexPrescriptAlly]: obrażenia +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9: zamiast tego obrażenia +30%
31. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [CriticalOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
33. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>, 크리티컬 피해량 <style="highlight">+30%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[StartBattle] [BlessingOfIndexPrescriptAlly]가 6 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 <style="highlight">피해량 +30%</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n<style="highlight">- ([BlessingOfIndexPrescriptAlly]/3)만큼 호흡 얻음 (소수점 버림)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [StartBattle], [BlessingOfIndexPrescriptAlly], [SuperCoin], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style> and deal <style="highlight">+30%</style> damage on Critical Hit\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[StartBattle] At 6+ [BlessingOfIndexPrescriptAlly], convert all Coins of this Skill to [SuperCoin]s and <style="highlight">deal +30% damage</style>\n[WhenUse] Gain +3 [Breath] Count\n<style="highlight">- Gain [Breath] equal to ([BlessingOfIndexPrescriptAlly]/3) (rounded down)</style>
   PL: Jeśli ma efekt [IndexPrescriptTargetMarkToEnemy]: <style="highlight">moc końcowa +1</style>, obrażenia krytyczne <style="highlight">+30%</style>\n[Breath] na sobie + [Sinking] celu: <style="highlight">moc monety +1 za każde 6 (maks. 2)</style>\n[StartBattle] Jeśli [BlessingOfIndexPrescriptAlly] wynosi co najmniej 6, wszystkie monety zmieniają się: [SuperCoin] i <style="highlight">obrażenia +30%</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n<style="highlight">- Zyskuje Oddech o wartości ([BlessingOfIndexPrescriptAlly]/3) (z zaokrągleniem w dół)</style>
34. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [BlessingOfIndexPrescriptAlly] 1당 피해량 <style="highlight">+5%</style> (최대 <style="highlight">40%</style>)\n- [BlessingOfIndexPrescriptAlly]가 9면, 대신 피해량 <style="highlight">+60%</style>
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BlessingOfIndexPrescriptAlly]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript
   EN: Deal <style="highlight">+5%</style> damage for every [BlessingOfIndexPrescriptAlly] (max <style="highlight">40%</style>)\n- At 9 [BlessingOfIndexPrescriptAlly], deal <style="highlight">+60%</style> damage instead
   PL: Za każdy pkt efektu [BlessingOfIndexPrescriptAlly]: obrażenia <style="highlight">+5%</style> (maks. <style="highlight">40%</style>)\n- Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9: zamiast tego obrażenia <style="highlight">+60%</style>
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-02.json :: dataList[id=1021403].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict <style="highlight">+3</style> [Sinking] Count
   PL: [CriticalOnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">3</style>)
39. [Obrona (ulepszenia 1,4) — nazwa] 지령이 하사한 지령으로 만들어진 천
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=1].name ; dataList[id=1021404].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: kontra · moc bazowa: 3 · monety: 3 (+3)
   limit: do 60 znaków
   EN: Prescript-granted, Prescript-woven Fabric
   PL: Tkanina utkana z Nakazów nadanych przez Nakaz
40. [Obrona (ulepszenie 1) — opis] [BlessingOfIndexPrescriptAlly] 3당 최종 위력 +1 (최대 3)\n[StartBattle] 자신의 최대 체력의 10%만큼 보호막 얻음 (턴당 1회)\n- [KarmaOfIndexAlly] 5당 이 효과로 얻는 보호막 수치 1% 감소, [KarmaOfIndexAlly]가 50 이상이면 보호막 얻지 않음\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly], [StartBattle], [KarmaOfIndexAlly], [WhenUse], [Breath]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [StartBattle] = [전투 시작시] / [Combat Start]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every 3 [BlessingOfIndexPrescriptAlly] (max 3)\n[StartBattle] Gain Shield equal to 10% of max HP (once per turn)\n- Reduce Shield gained by 1% for every 5 [KarmaOfIndexAlly]; at 50+ [KarmaOfIndexAlly], does not gain Shield\n[WhenUse] Gain 2 [Breath]
   PL: Za każde 3 pkt efektu [BlessingOfIndexPrescriptAlly]: moc końcowa +1 (maks. 3)\n[StartBattle] Zyskuje Tarczę równą 10% maks. HP (1 raz na turę)\n- Za każde 5 pkt efektu [KarmaOfIndexAlly] Tarcza z tego efektu jest mniejsza o 1%; jeśli [KarmaOfIndexAlly] wynosi co najmniej 50, nie zyskuje Tarczy\n[WhenUse] Zyskuje: [Breath] 2
41. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Obrona (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Obrona (ulepszenie 4) — opis] [BlessingOfIndexPrescriptAlly] 3당 최종 위력 +1, <style="highlight">피해량 +10%</style> (각각 최대 3, <style="highlight">최대 30%</style>)\n[StartBattle] 자신의 최대 체력의 <style="highlight">15%</style>만큼 보호막 얻음 (턴당 1회)\n- [KarmaOfIndexAlly] 5당 이 효과로 얻는 보호막 수치 <style="highlight">1.5%</style> 감소, [KarmaOfIndexAlly]가 50 이상이면 보호막 얻지 않음\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BlessingOfIndexPrescriptAlly], [StartBattle], [KarmaOfIndexAlly], [WhenUse], [Breath]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [StartBattle] = [전투 시작시] / [Combat Start]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 and <style="highlight">deal +10% damage</style> for every 3 [BlessingOfIndexPrescriptAlly] (max 3 and <style="highlight">30%</style>, respectively)\n[StartBattle] Gain Shield equal to <style="highlight">15%</style> of max HP (once per turn)\n- Reduce Shield gained by <style="highlight">1.5%</style> for every 5 [KarmaOfIndexAlly]; at 50+ [KarmaOfIndexAlly], does not gain Shield\n[WhenUse] Gain 2 [Breath]
   PL: Za każde 3 pkt efektu [BlessingOfIndexPrescriptAlly]: moc końcowa +1, <style="highlight">obrażenia +10%</style> (odpowiednio maks. 3, <style="highlight">maks. 30%</style>)\n[StartBattle] Zyskuje Tarczę równą <style="highlight">15%</style> maks. HP (1 raz na turę)\n- Za każde 5 pkt efektu [KarmaOfIndexAlly] Tarcza z tego efektu jest mniejsza o <style="highlight">1,5%</style>; jeśli [KarmaOfIndexAlly] wynosi co najmniej 50, nie zyskuje Tarczy\n[WhenUse] Zyskuje: [Breath] 2
44. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Obrona (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021404].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Pasywka bojowa (od ulepszenia 1) — nazwa] 쪽지로 전해진 지령
   źródło: Passives.json :: dataList[id=1021402].name
   limit: do 50 znaków
   EN: Prescript Delivered on Paper Slips
   PL: Nakaz przekazany na karteczkach
47. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시\n- 자신의 [BlessingOfIndexPrescriptAlly] 수치에 따라 [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] /[IndexPrescriptFaust_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [BlessingOfIndexPrescriptAlly]가 6 이상이면, 스킬 3에 우선 부여\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base] 수행 여부가 적용되지 않음
   źródło: Passives.json :: dataList[id=1021402].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly], [IndexPrescriptFaust_0], [IndexPrescriptFaust_1], [IndexPrescriptFaust_2], [IndexPrescriptFaust_3], [IndexPrescriptTargetToEnemy], [IndexPrescriptTargetMarkToEnemy], [TabExplain], [IndexPrescript_Base]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptFaust_0] = 지령[쪽지] I / Prescript: [Paper Slip] I; [IndexPrescriptFaust_1] = 지령[쪽지] II / Prescript: [Paper Slip] II; [IndexPrescriptFaust_2] = 지령[쪽지] III / Prescript: [Paper Slip] III; [IndexPrescriptFaust_3] = 지령[쪽지] IV / Prescript: [Paper Slip] IV; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [IndexPrescript_Base] = 지령 / Prescript
   EN: Turn Start:\n- Gain [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] / [IndexPrescriptFaust_3] based on [BlessingOfIndexPrescriptAlly] on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, the Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At 6+ [BlessingOfIndexPrescriptAlly], the effect above prioritizes Skill 3\n- All of the effects above and [IndexPrescript_Base] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]
   PL: Na początku tury:\n- Zależnie od wartości efektu [BlessingOfIndexPrescriptAlly] na sobie zyskuje: [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] /[IndexPrescriptFaust_3]\n- Nakłada na 1 losowego wroga: [IndexPrescriptTargetToEnemy] (w skupionej walce: na część)\n- Nakłada na własne podstawowe umiejętności ataku w panelu sterowania: [IndexPrescriptTargetMarkToEnemy] (1 na slot, maks. 2)\n· Jeśli [BlessingOfIndexPrescriptAlly] wynosi co najmniej 6: najpierw na Umiejętność 3\n- W stanie przełamania, unieruchomienia[TabExplain], paniki lub Korozji E.G.O powyższe efekty i wykonanie efektu [IndexPrescript_Base] nie mają zastosowania
48. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 지령 얻음\n무작위 적에 지령 대상 부여\n자신의 무작위 기본 공격 스킬에 지령 표식 부여
   źródło: Passives.json :: dataList[id=1021402].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Prescript\nInflict 'The Prescript's Target' to random target\nApply 'Mark of the Prescript' on a Base Attack Skill
   PL: Zyskuje Nakaz\nNakłada na losowego wroga Cel Nakazu\nNakłada na losową własną podstawową umiejętność ataku Znak Nakazu
49. [Pasywka bojowa (od ulepszenia 1) — nazwa] 지령의 뜻
   źródło: Passives.json :: dataList[id=1021403].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
50. [Pasywka bojowa (od ulepszenia 1) — opis] 이번 턴에 [IndexPrescript_Base]을 수행했으면,\n턴 종료 시 정신력 4 회복, [BlessingOfIndexPrescriptAlly] 1 얻음 (턴당 1회)\n- [IndexPrescript_Base] 수행 시 메인 타겟에게 [IndexPrescriptTargetToEnemy]이 있으면,\n대신 정신력 8 회복, [BlessingOfIndexPrescriptAlly] 3 얻음\n\n이번 턴에 [IndexPrescript_Base]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexAlly] 5 얻음\n- [BlessingOfIndexPrescriptAlly]가 9면, [KarmaOfIndexAlly]를 얻지 않음\n- 전투 시작 시 [IndexPrescript_Base] 수행을 시도했으나, 전투 중 대상을 타겟할 수 없게 되었으면, [KarmaOfIndexAlly]를 얻지 않음
   źródło: Passives.json :: dataList[id=1021403].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescript_Base], [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetToEnemy], [KarmaOfIndexAlly]
   znaczenie tagów: [IndexPrescript_Base] = 지령 / Prescript; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence
   EN: Turn End: If [IndexPrescript_Base] was executed this turn, heal 4 SP and gain 1 [BlessingOfIndexPrescriptAlly] (once per turn)\n- When executing [IndexPrescript_Base], if the main target has [IndexPrescriptTargetToEnemy], heal 8 SP and gain 3 [BlessingOfIndexPrescriptAlly] instead\n\nTurn End: If [IndexPrescript_Base] was not executed this turn, gain 5 [KarmaOfIndexAlly]\n- At 9 [BlessingOfIndexPrescriptAlly], does not gain [KarmaOfIndexAlly]\n- If this unit attempted to execute [IndexPrescript_Base] at Combat Start, but could not target the enemy during the combat phase, does not gain [KarmaOfIndexAlly]
   PL: Jeśli w tej turze nastąpiło wykonanie efektu [IndexPrescript_Base]:\nna koniec tury odzyskuje 4 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptAlly] 1 (1 raz na turę)\n- Jeśli przy wykonywaniu efektu [IndexPrescript_Base] główny cel ma efekt [IndexPrescriptTargetToEnemy]:\nzamiast tego odzyskuje 8 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptAlly] 3\n\nJeśli w tej turze bez wykonania efektu [IndexPrescript_Base]:\nna koniec tury zyskuje: [KarmaOfIndexAlly] 5\n- Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9, nie zyskuje: [KarmaOfIndexAlly]\n- Jeśli na początku walki nastąpiła próba wykonania efektu [IndexPrescript_Base], lecz w trakcie walki cel przestał być możliwy do namierzenia, nie zyskuje: [KarmaOfIndexAlly]
51. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 지령 수행 시, 정신력 회복하고 지령의 가호 얻음\n지령 실패 시, 카르마 얻음
   źródło: Passives.json :: dataList[id=1021403].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon executing Prescript, heal SP and gain Grace of the Prescript\nUpon failing Prescript, gain Karmic Consequence
   PL: Po wykonaniu Nakazu odzyskuje Poczytalność i zyskuje Błogosławieństwo Nakazu\nPo niewykonaniu Nakazu zyskuje Karmę
52. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — nazwa] 수행자의 검
   źródło: Passives.json :: dataList[id=1021401].name
   limit: do 40 znaków
   EN: Proselyte's Blade
   PL: Ostrze Prozelity
53. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — opis] 자신의 [BlessingOfIndexPrescriptAlly] 1당 [IndexPrescriptTargetMarkToEnemy] 스킬 피해량 +2% (최대 16%)\n- [BlessingOfIndexPrescriptAlly]가 9면, 대신 기본 스킬 피해량 +20%\n\n[IndexPrescriptTargetToEnemy]이 있는 대상에게 기본 스킬 적중 시,\n[Breath] 1 얻고 [Sinking] 1 부여 (턴당 1회)\n- [BlessingOfIndexPrescriptAlly] 3당, 턴당 발동 가능한 횟수 +1 (최대 2)\n\n[BlessingOfIndexPrescriptAlly]가 9면, 기본 스킬의 [Sinking] 위력 부여값 +1, [Breath] 위력 획득값 +1
   źródło: Passives.json :: dataList[id=1021401].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetMarkToEnemy], [IndexPrescriptTargetToEnemy], [Breath], [Sinking]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking
   EN: Deal +2% damage with Skills marked with [IndexPrescriptTargetMarkToEnemy] for every [BlessingOfIndexPrescriptAlly] on self (max 16%)\n- At 9 [BlessingOfIndexPrescriptAlly], deal +20% damage with Base Skills instead\n\nOn Hit with a Base Skill against target that has [IndexPrescriptTargetToEnemy], gain 1 [Breath] and inflict 1 [Sinking] (once per turn)\n- Increase the number of times this effect can trigger per turn by 1 for every 3 [BlessingOfIndexPrescriptAlly] (max 2)\n\n- At 9 [BlessingOfIndexPrescriptAlly], Base Skills inflict +1 more [Sinking] Potency and this unit gains +1 more [Breath] Potency
   PL: Za każdy pkt efektu [BlessingOfIndexPrescriptAlly] na sobie obrażenia umiejętności z efektem [IndexPrescriptTargetMarkToEnemy] +2% (maks. 16%)\n- Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9: zamiast tego obrażenia umiejętności podstawowych +20%\n\nGdy umiejętność podstawowa trafia cel z efektem [IndexPrescriptTargetToEnemy],\nzyskuje: [Breath] 1 i nakłada: [Sinking] 1 (1 raz na turę)\n- Za każde 3 pkt efektu [BlessingOfIndexPrescriptAlly] liczba aktywacji na turę +1 (maks. 2)\n\nJeśli [BlessingOfIndexPrescriptAlly] wynosi 9: nakładana przez umiejętności podstawowe moc efektu [Sinking] +1, zyskiwana moc efektu [Breath] +1
54. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — podsumowanie] 지령 표식이 새겨진 스킬이면, 지령의 가호에 비례하여 피해량이 증가\n적중 시 호흡 얻고 침잠 부여
   źródło: Passives.json :: dataList[id=1021401].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skills marked with Mark of the Prescript deal more damage based on Grace of the Prescript Stack\nOn Hit, gain Poise and inflict Sinking
   PL: Umiejętność z wyrytym Znakiem Nakazu: obrażenia rosną wraz z Błogosławieństwem Nakazu\nPrzy trafieniu zyskuje Oddech i nakłada Zatonięcie
55. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — nazwa] 지령이 이끄는 대로…
   źródło: Passives.json :: dataList[id=1021421].name
   limit: do 40 znaków
   EN: As the Prescript Orders...
   PL: Tak, jak prowadzi Nakaz…
56. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — opis] 편성 순서가 가장 빠른 인격에게 효과 적용\n- 검지 소속 인격이 있으면, 해당 인격에게 우선 적용\n\n전투 시작 시 자신의 조작 슬롯 중 가장 왼쪽 스킬로 지정한 적 슬롯을 다른 아군이 같이 지정했으면, 해당 스킬의 피해량이 자신을 제외하고 해당 슬롯을 타겟한 인원 수 1명당 5% 증가\n(최대 15%, 자신과 아군 모두 기본 공격 스킬로 메인 타겟할 때 적용)
   źródło: Passives.json :: dataList[id=1021421].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Effects apply to the Identity with the earliest Deployment order\n- Prioritizes The Index-faction Identities\n\nCombat Start: If this unit's leftmost Skill on the Dashboard and other allies target the same enemy Slot, said Skill deals +5% damage for every ally targeting the same Slot excluding this unit (max 15%, applies when this unit and allies both use Base Attack Skills to main-target enemy Slot)
   PL: Efekt działa na Tożsamość o najwcześniejszej pozycji w składzie\n- Jeśli jest Tożsamość należąca do Wskaziciela, ma ona pierwszeństwo\n\nJeśli na początku walki slot wroga wskazany pierwszą od lewej umiejętnością w panelu sterowania tej Tożsamości wskazują też inni sojusznicy, obrażenia tej umiejętności +5% za każdą inną osobę celującą w ten slot\n(maks. 15%; działa, gdy ta Tożsamość i sojusznicy obierają go za główny cel podstawowymi umiejętnościami ataku)
57. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Sloth, posiadane 1× Pride, posiadane 1× Gloom) — podsumowanie] 자신 제외 해당 슬롯 타겟한 인원 수에 비례하여 피해량이 증가
   źródło: Passives.json :: dataList[id=1021421].summary
   limit: do 120 znaków
   EN: Deal more damage based on number of other units that targeted the slot
   PL: Obrażenia rosną z liczbą innych sojuszników celujących w ten slot
58. [Kwestia głosowa [get_10214_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=get_10214_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
59. [Kwestia głosowa [get_10214_1] (Identity Acquisition)] 지령의 뜻에 호기심을 가질 순 있습니다. 하지만 의문과는 별개로 지령은 집행되어야만 하죠. 절대적이니, 수행할 뿐.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=get_10214_1].dlg
   limit: do 200 znaków
   EN: You may brood over curiosities regarding the Will of the Prescript, yet inquiry bears no weight in its execution. What is absolute can only be obeyed.
   PL: Można być ciekawym woli Nakazu. Ale niezależnie od wątpliwości Nakaz musi zostać wykonany. Jest absolutny, więc po prostu się go wykonuje.
60. [Kwestia głosowa [lobby_morning_10214_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_morning_10214_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
61. [Kwestia głosowa [lobby_morning_10214_1] (Morning Greeting)] 아침에는 주스를 1L 마십니다. 그리고 대행자를 따라나서기 전에 충분히 몸을 풀어두죠. 기한이 무제한인 지령이라, 계속해서 수행 중입니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_morning_10214_1].dlg
   limit: do 230 znaków
   EN: I drink a liter of juice in the morning and warm up before I set out to escort the Proxies. This Prescript has no defined time limit—thus, I remain in perpetual execution of it.
   PL: Rano wypijam litr soku. A zanim wyruszę za Pełnomocnikiem, porządnie się rozgrzewam. To Nakaz bez terminu, więc wykonuję go nieustannie.
62. [Kwestia głosowa [lobby_noon_10214_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_noon_10214_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
63. [Kwestia głosowa [lobby_noon_10214_1] (Afternoon Greeting)] …시간이 되었습니다. 정오까지가 기한이었습니다만. …안타깝지만, 어제 만난 사람 중 저를 보고 다섯번 째로 웃은 사람인 당신의 왼쪽 귓불을 자르겠습니다.\n저항은 권하지 않습니다. 그런 경우엔 평균적으로 더욱 절제 범위가 커진 지령이 새로 도착하는 경우가 잦았으니까요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_noon_10214_1].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... The appointed time has lapsed. The Prescript's deadline was until noon. ... It's unfortunate, but you were the fifth person who smiled at me among all the people I encountered yesterday, so I must proceed by severing your left earlobe.\nResistance is ill-advised. Such cases, with prevailing regularity, result in new Prescripts that dictate deeper and broader excision of the flesh.
   PL: …Czas minął. Termin upływał w południe. …Niestety, jest pan piątą osobą spośród wczorajszych spotkanych, która uśmiechnęła się na mój widok, więc odetnę panu lewy płatek ucha.\nNie radzę stawiać oporu. W takich przypadkach zwykle przychodził nowy Nakaz, z jeszcze szerszym zakresem cięcia.
64. [Kwestia głosowa [lobby_night_10214_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_night_10214_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
65. [Kwestia głosowa [lobby_night_10214_1] (Evening Greeting)] '뒷골목 밤거리의 빛을 세 번 갈라라. 기한은 여섯 달 이내.' …저는 아직도 이 지령의 수행 방식을 고민하고 있습니다.\n그러니 매일 밤, 네온이 걸려있는 골목을 쏘다니며 골몰하고 있죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=lobby_night_10214_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Split the nocturnal lights of the Backstreets thrice before 6 months pass." ... I have yet to determine the exact method of carrying out this Prescript.\nAnd so each night, I pace the neon-lit alleys in nocturnal contemplation.
   PL: ‘Przetnij trzykrotnie światło nocnych ulic Zaułków. Termin: sześć miesięcy.’ …Wciąż zastanawiam się, jak wykonać ten Nakaz.\nDlatego co noc krążę po zaułkach pełnych neonów i rozmyślam.
66. [Kwestia głosowa [smalltalk_10214_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
67. [Kwestia głosowa [smalltalk_10214_1] (Chatter #1)] 지령의 뜻은 곧 도시의 뜻, 도시의 뜻은 곧 지령의 뜻이라 합니다. 과연 정말 그럴까 싶지만 그렇다 해도 파우스트에게 이해받을 필요가 없듯, 지령의 뜻도 이해할 필요는 없겠죠. 그것은 그저 수행하는 데에 가치가 있을테니.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_1].dlg
   limit: do 410 znaków
   EN: It is said that the Will of the Prescript and the Will of the City are one and the same. Whether this is true or not, the Prescript's intent is not to be fathomed—just as my following the Prescript does not require Faust's understanding. The true value of things lies solely in undertaking and fulfilling the Prescript.
   PL: Mówi się, że wola Nakazu to wola Miasta, a wola Miasta to wola Nakazu. Czy tak jest naprawdę, trudno orzec, ale nawet jeśli, to tak jak Faust nie musi mnie rozumieć, tak i ja nie muszę rozumieć woli Nakazu. Jego wartość leży po prostu w wykonaniu.
68. [Kwestia głosowa [smalltalk_10214_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
69. [Kwestia głosowa [smalltalk_10214_2] (Chatter #2)] 가끔은, 지령과 파우스트가 정말 가깝다는 생각을 합니다. 전령을 통해 도시의 이곳 저곳을 부지런히 떠돌아다니는 지령이, 호기심을 좇아 움직이던 때를 떠올리게 하니까요.\n이제는 그런 순간을 멈출 때도 되었죠. 지령을 좇으면 도시의 뜻은 자연히 깨달을 수 있기 마련입니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_2].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At times, the Prescript feels reminiscent of Faust. Through its Messengers, the Prescript busily wends its way through the City, as Faust once did in pursuit of curiosity.\nBut such moments must now be set aside. Follow where the Prescript leads, and the Will of the City shall reveal itself in due course.
   PL: Czasem myślę, że Nakaz i Faust są sobie naprawdę bliscy. Nakaz, który za sprawą Posłańców pilnie wędruje po całym Mieście, przypomina czasy, gdy szło się za ciekawością.\nPora już skończyć z takimi chwilami. Kto idzie za Nakazem, ten w naturalny sposób pojmie wolę Miasta.
70. [Kwestia głosowa [smalltalk_10214_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
71. [Kwestia głosowa [smalltalk_10214_3] (Chatter #3)] 파우스트는 이해하지 못하는 것 같습니다. 지식의 축적과 이해라는 행위가, 도시에선 결국 무의미하다는 것을요.\n그 때문인지 접근 권위를 뺏으려는 시도가 몇몇 있었지만… 이루어지지는 않았습니다. 아마 그 또한, 지령의 뜻이겠죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_3].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faust seems blind to the reality that the accumulation and interpretation of knowledge is ultimately futile within the City.\nPerhaps that nescience explains their attempts to seize my access rights... that failed at every turn. That, too, must be the Will of the Prescript.
   PL: Faust chyba nie rozumieją, że gromadzenie wiedzy i rozumienie są w Mieście ostatecznie bez znaczenia.\nMoże dlatego było kilka prób odebrania mi uprawnień dostępu… ale się nie powiodły. Zapewne i to jest wola Nakazu.
72. [Kwestia głosowa [smalltalk_10214_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
73. [Kwestia głosowa [smalltalk_10214_4] (Post-Uptie Chat 1)] 보통 검지로 무언가를 가리키기 마련입니다. 검지가 검지인 이유는 지령이 저희가 가야할곳을 가리켜주기 때문이겠죠.\n이 모든 것은 우연이 아닙니다. 개개인이 아무리 무리를 지어 지령에 저항하려 한들, 그조차 지령의 뜻에 속한 것 뿐.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_4].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The index finger points; as does the Prescript that indicates the path we must tread. That is what gives the Index its name.\nNone of this is mere happenstance. Even should individuals unite in defiance of the Prescript, such resistance falls within the Will of the Prescript.
   PL: Zwykle wskazuje się coś palcem wskazującym. Wskaziciel jest Wskazicielem zapewne dlatego, że Nakaz wskazuje nam, dokąd mamy iść.\nNic z tego nie jest przypadkiem. Choćby ludzie zbierali się w gromady, by opierać się Nakazowi, i to należy do woli Nakazu.
74. [Kwestia głosowa [smalltalk_10214_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
75. [Kwestia głosowa [smalltalk_10214_5] (Post-Uptie Chat 2)] 대행자나 전령과 같은 역할을 부여받는 순간을 고대하진 않습니다. 그러한 것은 파우스트의 의지로 정해지는 것이 아닐테니까요.\n지금 이들을 베어넘기는 것도, 지령을 받는 것도. 검지의 어떤 역할을 부여 받던 같은 일일 뿐일테니까요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=smalltalk_10214_5].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To be appointed a Proxy or a Messenger holds no particular appeal for Faust; such things are not for Faust to decide.\nCutting these people down, receiving the Prescript, assuming any role within the Index—it is all the same.
   PL: Nie wyczekuję chwili, w której dostanę rolę Pełnomocnika czy Posłańca. O takich rzeczach nie decyduje wola Faust.\nŚcinanie tych tutaj, otrzymywanie Nakazów. Jakąkolwiek rolę we Wskazicielu bym dostała, to ta sama praca.
76. [Kwestia głosowa [neglect_10214_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=neglect_10214_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
77. [Kwestia głosowa [neglect_10214_1] (Idle)] 흠. 다면거울을 통한 빛의 갈라짐… 이건 적합한 지령의 해석은 아닌 것 같군요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=neglect_10214_1].dlg
   limit: do 180 znaków
   EN: Hmm. Refraction of light through a polygonal mirror... This cannot be an appropriate interpretation of the Prescript to "split the lights."
   PL: Hm. Rozszczepienie światła w wielościennym lustrze… To chyba nie jest właściwa interpretacja Nakazu.
78. [Kwestia głosowa [gacksung_10214_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=gacksung_10214_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
79. [Kwestia głosowa [gacksung_10214_1] (Uptying)] 새로운 지령입니다. '목에 칼날을 들이 대었을때 저항하는 뒷골목 거주자 일곱을 참하라.' 당신들의 숫자와 같군요. 그럼, 수행하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=gacksung_10214_1].dlg
   limit: do 240 znaków
   EN: A new Prescript has arrived: "Behead seven dwellers of the Backstreets who resist when a blade touches their throat." The tally aligns—seven of you stand before me. I shall commence.
   PL: Nowy Nakaz. ‘Zetnij siedmioro mieszkańców Zaułków, którzy stawią opór, gdy przyłoży się im ostrze do szyi.’ Tyle samo, ile was. Zatem przystępuję.
80. [Kwestia głosowa [formation_10214_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=formation_10214_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
81. [Kwestia głosowa [formation_10214_1] (Deployment)] 지령을 받았습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=formation_10214_1].dlg
   limit: do 120 znaków
   EN: The Prescript is received.
   PL: Nakaz przyjęty.
82. [Kwestia głosowa [battleentry_10214_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battleentry_10214_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
83. [Kwestia głosowa [battleentry_10214_1] (Stage Entry)] 지령이 가리키는 곳으로.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battleentry_10214_1].dlg
   limit: do 120 znaków
   EN: To where the Prescript points.
   PL: Tam, dokąd wskazuje Nakaz.
84. [Kwestia głosowa [battle_select_10214_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_select_10214_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
85. [Kwestia głosowa [battle_select_10214_1] (Viewed in Battle)] 대화를 하는 것이 지령에 어긋나지는 않죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_select_10214_1].dlg
   limit: do 120 znaków
   EN: To converse is not a violation of the Prescript.
   PL: Rozmowa nie narusza Nakazu.
86. [Kwestia głosowa [battle_endcommand_10214_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_endcommand_10214_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
87. [Kwestia głosowa [battle_endcommand_10214_1] (Commencing Attack)] 지령에 따라, 참격.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_endcommand_10214_1].dlg
   limit: do 120 znaków
   EN: As the Prescript commands—my blade strikes.
   PL: Zgodnie z Nakazem, cięcie.
88. [Kwestia głosowa [battle_enemy_break_10214_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_enemy_break_10214_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
89. [Kwestia głosowa [battle_enemy_break_10214_1] (Enemy Stagger)] 잠시, 아직 다섯번 더 갈라야만 합니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_enemy_break_10214_1].dlg
   limit: do 120 znaków
   EN: Please hold. You are to be cleaved five more times.
   PL: Chwileczkę, muszę jeszcze przeciąć pięć razy.
90. [Kwestia głosowa [battle_break_10214_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_break_10214_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
91. [Kwestia głosowa [battle_break_10214_1] (Staggered)] 으음…
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_break_10214_1].dlg
   limit: do 120 znaków
   EN: Nngh...
   PL: Mhm…
92. [Kwestia głosowa [battle_kill_10214_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_kill_10214_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
93. [Kwestia głosowa [battle_kill_10214_1] (Enemy Killed)] 수행되었습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_kill_10214_1].dlg
   limit: do 120 znaków
   EN: It is done.
   PL: Wykonano.
94. [Kwestia głosowa [battle_dead_10214_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_dead_10214_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
95. [Kwestia głosowa [battle_dead_10214_1] (Death)] 죽으라는 지령은, 없었나요… 그렇다면… 이것은… 누구의, 의지…
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_dead_10214_1].dlg
   limit: do 120 znaków
   EN: Did the Prescript... point toward death...? If not... whose will... could this be...?
   PL: Nie było Nakazu… by umrzeć… Więc… czyja to… wola…
96. [Kwestia głosowa [choice_success_p_10214_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=choice_success_p_10214_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
97. [Kwestia głosowa [choice_success_p_10214_2] (Check Passed)] 완수했습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=choice_success_p_10214_2].dlg
   limit: do 120 znaków
   EN: It is concluded.
   PL: Wypełniono.
98. [Kwestia głosowa [choice_fail_n_10214_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=choice_fail_n_10214_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
99. [Kwestia głosowa [choice_fail_n_10214_1] (Check Failed)] 이것을 실패하라는 지령이었습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=choice_fail_n_10214_1].dlg
   limit: do 120 znaków
   EN: The Prescript has demanded this failure.
   PL: Nakaz kazał mi tu ponieść porażkę.
100. [Kwestia głosowa [battle_clear_10214_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_clear_10214_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
101. [Kwestia głosowa [battle_clear_10214_1] (Victory Cry)] 지령을 이행하지 않은 자들은 차례대로 정리되어가고 있습니다. `머리카락을 663올 자른 뒤 편지 봉투에 넣어 3번 개찰구에 넣어라.'를 수행하기 위해서 조금 차질이 있을 뿐… 걱정은 필요하지 않습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_clear_10214_1].dlg
   limit: do 350 znaków
   EN: Those who have neglected to carry out the Prescript are being taken care of in order. The process is slightly delayed as I perform the following task: "Shear 663 strands of hair and enclose them in an envelope, to be deposited at Ticket Gate 3." There is no cause for concern.
   PL: Ci, którzy nie wypełnili Nakazu, są po kolei usuwani. Jest tylko drobne opóźnienie w wykonaniu ‘Obetnij 663 włosy, włóż je do koperty i wrzuć do bramki numer 3.’… Nie ma powodu do zmartwień.
102. [Kwestia głosowa [battle_clear_ex_10214_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_clear_ex_10214_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
103. [Kwestia głosowa [battle_clear_ex_10214_1] (Extra Conditions Fulfilled)] 지령은 수행되었습니다. 한치의 고민도 필요가 없을, 명확한 지령이었기에 수행 또한 간편했죠. 비록 저희에게 대항하는 자들은 많았지만, 보셨다시피 그런 것은 의미가 없었습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_clear_ex_10214_1].dlg
   limit: do 240 znaków
   EN: The Prescript has been carried out. Its clarity made its execution simple and convenient. Though there were many who resisted, their defiance proved meaningless, as you have witnessed.
   PL: Nakaz został wykonany. Był tak jasny, że nie wymagał ani chwili namysłu, więc i wykonanie było łatwe. Wielu stawiało nam opór, ale jak pan widział, nie miało to znaczenia.
104. [Kwestia głosowa [battle_defeat_10214_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_defeat_10214_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
105. [Kwestia głosowa [battle_defeat_10214_1] (Defeat Wail)] …저는 이것이 지령의 실패라고 생각하지 않습니다. 실패한 것은 저 자신일 뿐. 저의 실패 또한 지령이 계획한 것일 겁니다. 곧 저를 대체할 수행자나 대행자가 도착할 것이고, 실패한 저는 도시에서 사라질 뿐입니다.\n이 모든 결과 또한 지령이 가리키는 방향이었겠죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Index_10214.json :: dataList[id=battle_defeat_10214_1].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... I do not deem this a failure of the Prescript—it is I who have failed, and that, too, is part of the Prescript's design. I am but a speck that will fade from the City, and soon, another Proselyte or Proxy will arrive to take my place.\nSuch must be the direction to which the Prescript points.
   PL: …Nie uważam, że to porażka Nakazu. Porażkę poniosłam tylko ja. I moja porażka zapewne też była częścią planu Nakazu. Wkrótce przybędzie Prozelita lub Pełnomocnik, który mnie zastąpi, a ja, która zawiodłam, po prostu zniknę z Miasta.\nI cały ten wynik był zapewne kierunkiem, który wskazał Nakaz.

## [000] The House of Spiders: The Ring Apprentice — Faust — 거미집 약지 제자
- ID Tożsamości: `10215` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 92 · szybkość: 3–4 / 3–5 / 3–6 / 3–6
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Bleed, Charge

106. [Karta Tożsamości — tytuł] 거미집\n약지 제자
   źródło: Personalities.json :: dataList[id=10215].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Ring Apprentice
   PL: Dom Pająków:\nUczeń Serdecznego Palca
107. [Karta Tożsamości — nazwa] 파우스트
   źródło: Personalities.json :: dataList[id=10215].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Karta Tożsamości — nazwa z tytułem] 파우스트
   źródło: Personalities.json :: dataList[id=10215].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Karta Tożsamości — opis] 파우스트의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10215].desc
   limit: do 120 znaków
   EN: Faust's 15th Identity
   PL: Piętnasta Tożsamość Faust
110. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 도축 - 갈비뼈
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=1].name ; dataList[id=1021501].levelList[level=2].name ; dataList[id=1021501].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Butcher - Ribs
   PL: Ubój - żebra
111. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [IronMaidenPersonality] 전용 스킬
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IronMaidenPersonality]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden
   EN: [IronMaidenPersonality] exclusive Skill
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]
112. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1021501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown] next turn (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 2 (1 raz na turę)
113. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1021501].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1021501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] next turn (once per turn)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [DefenseUp] 2 (1 raz na turę)
114. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 대상의 부정적인 효과 1개당, 합 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [WhenUse], [Laceration]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] Clash Power +1 for every type of negative effect on target (max 2)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)
115. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1021501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
116. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 대상의 부정적인 효과 1개당, 합 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)
   źródło: Skills_personality-02.json :: dataList[id=1021501].levelList[level=4].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [WhenUse], [Laceration]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] Clash Power +1 for every type of negative effect on target (max 2)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)
117. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 파시아가 굶주렸어
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=1].name ; dataList[id=1021502].levelList[level=2].name ; dataList[id=1021502].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Fascia Hungers
   PL: Fascia głoduje
118. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [WhenUse], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
119. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1021502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1 (1 raz na turę)
121. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeBodyArt] 횟수 4 증가
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1021502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1021502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeBodyArt]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: [OnSucceedAttack] Gain +4 [ChargeBodyArt] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeBodyArt] (licznik +4)
122. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [IronMaidenPersonality] 전용 스킬\n<style="highlight">[WhenUse] 대상의 부정적인 효과 1개당, 합 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=2].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IronMaidenPersonality], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [IronMaidenPersonality] exclusive Skill\n<style="highlight">[WhenUse] Clash Power +1 for every type of negative effect on target (max 2)</style>\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)</style>\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n<style="highlight">[WhenUse] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)</style>\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
123. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1021502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
124. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 대상의 부정적인 효과 1개당, 합 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021502].levelList[level=4].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IronMaidenPersonality], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] Clash Power +1 for every type of negative effect on target (max 2)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max <style="highlight">4</style>)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. <style="highlight">4</style>)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
125. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 억압당한 육체
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].name ; dataList[id=1021503].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Repressed Flesh
   PL: Stłamszone ciało
126. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +3%
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [WhenUse], [Laceration], [ChargeBodyArt]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count to gain the following effects:\n- Final Power +2\n- Deal +3% damage for every [ChargeBodyArt] Count consumed
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik maks. 20) i działa:\n- Moc końcowa +2\n- Za każdy zużyty punkt: obrażenia +3%
127. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
128. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1021503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1021503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown] next turn (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1 (1 raz na turę)
130. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 30%)
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1021503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +5% damage for every type of negative effect on target (max 30%)
   PL: Za każdy negatywny efekt celu: obrażenia +5% (maks. 30%)
131. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1021503].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [IronMaidenPersonality] 전용 스킬\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +3%
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [WhenUse], [Laceration], [ChargeBodyArt]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: [IronMaidenPersonality] exclusive Skill\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count to gain the following effects:\n- Final Power +2\n- Deal +3% damage for every [ChargeBodyArt] Count consumed
   PL: Umiejętność tylko dla efektu [IronMaidenPersonality]\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik maks. 20) i działa:\n- Moc końcowa +2\n- Za każdy zużyty punkt: obrażenia +3%
133. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_personality-02.json :: dataList[id=1021503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
134. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 도축 - 갈비뼈
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=1].name ; dataList[id=1021505].levelList[level=2].name ; dataList[id=1021505].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [SilverOpportunity] 전용 스킬
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SilverOpportunity]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State
   EN: [SilverOpportunity] exclusive Skill
   PL: Umiejętność tylko dla efektu [SilverOpportunity]
136. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1021505].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021505].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1021505].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1021505].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [SilverOpportunity] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [WhenUse], [Laceration]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [SilverOpportunity] exclusive Skill\nDeal +5% damage for every type of negative effect on target (max 20%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\nZa każdy negatywny efekt celu: obrażenia +5% (maks. 20%)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)
139. [Umiejętność 4 (×0) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1021505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [SilverOpportunity] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +10% (최대 30%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)
   źródło: Skills_personality-02.json :: dataList[id=1021505].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [WhenUse], [Laceration]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [SilverOpportunity] exclusive Skill\nDeal +10% damage for every type of negative effect on target (max 30%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\nZa każdy negatywny efekt celu: obrażenia +10% (maks. 30%)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)
141. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — nazwa] 파시아 식사 시간이네요
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].name ; dataList[id=1021506].levelList[level=2].name ; dataList[id=1021506].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Time for Your Meal, Fascia
   PL: Pora na posiłek, Fascio
142. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [SilverOpportunity] 전용 스킬\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [WhenUse], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SilverOpportunity] exclusive Skill\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
143. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1021506].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021506].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1021506].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1021506].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn (once per turn)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)
146. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeBodyArt] 횟수 4 증가
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1021506].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1021506].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Umiejętność 5 (×0) (ulepszenie 2) — opis] [SilverOpportunity] 전용 스킬\n<style="highlight">대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)</style>\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=2].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SilverOpportunity], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SilverOpportunity] exclusive Skill\n<style="highlight">Deal +5% damage for every type of negative effect on target (max 20%)</style>\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)</style>\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n<style="highlight">Za każdy negatywny efekt celu: obrażenia +5% (maks. 20%)</style>\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
148. [Umiejętność 5 (×0) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1021506].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność 5 (×0) (ulepszenie 4) — opis] [SilverOpportunity] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">30</style>%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021506].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SilverOpportunity], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SilverOpportunity] exclusive Skill\nDeal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">30</style>%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max <style="highlight">4</style>)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\nZa każdy negatywny efekt celu: obrażenia +<style="highlight">10</style>% (maks. <style="highlight">30</style>%)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. <style="highlight">4</style>)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
150. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 억압당한 육체의 해방
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].name ; dataList[id=1021507].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 50 znaków
   EN: Liberation of the Repressed Flesh
   PL: Wyzwolenie stłamszonego ciała
151. [Umiejętność 6 (×0) (ulepszenie 3) — opis] [SilverOpportunity] 전용 스킬\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n- 모든 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SilverOpportunity] exclusive Skill\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n- Convert all Coins on this Skill to [SuperCoin]s
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n[WhenUse] Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +30% (w skupionej walce liczone wg części)\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik maks. 20) i działa:\n- Moc końcowa +2\n- Za każdy zużyty punkt: obrażenia +1%\n- Jeśli [ChargeBodyArt] wynosi co najmniej 3/5: waga ataku +1/+2\n- Wszystkie monety zmieniają się: [SuperCoin]
152. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1021507].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1021507].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1021507].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1021507].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedAttack] Gain 1 [SlashDamageUp] next turn (once per turn)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [SlashDamageUp] 1 (1 raz na turę)
157. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 30%)
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1021507].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1021507].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność 6 (×0) (ulepszenie 4) — opis] [SilverOpportunity] 전용 스킬\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n- 모든 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=4].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SilverOpportunity] exclusive Skill\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 3)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n- Convert all Coins on this Skill to [SuperCoin]s
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n[WhenUse] Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +30% (w skupionej walce liczone wg części)\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik maks. 20) i działa:\n- Moc końcowa +2\n- Za każdy zużyty punkt: obrażenia +1%\n- Jeśli [ChargeBodyArt] wynosi co najmniej 3/5: waga ataku +1/+2\n- Wszystkie monety zmieniają się: [SuperCoin]
160. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_personality-02.json :: dataList[id=1021507].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Obrona (ulepszenia 1,4) — nazwa] 전시회 준비
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=1].name ; dataList[id=1021504].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: blok · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Exhibition Arrangements
   PL: Przygotowania do wystawy
162. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[IronMaidenPersonality] 전용 스킬\n[WinDuel] 공격자의 [Laceration] 횟수 1 증가 (턴당 최대 2회)\n[WinDuel] 공격자에게 공격자의 [Laceration] 위력만큼 관통 피해를 입힘 (최대 피해 20)
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [IronMaidenPersonality], [WinDuel], [Laceration]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [CanDuelGuard]\n[IronMaidenPersonality] exclusive Skill\n[WinDuel] Inflict +1 [Laceration] Count on the attacker (2 times per turn)\n[WinDuel] Deal Pierce damage equal to [Laceration] Potency on the attacker (max damage: 20)
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [IronMaidenPersonality]\n[WinDuel] [Laceration] atakującego: licznik +1 (maks. 2 razy na turę)\n[WinDuel] Zadaje atakującemu obrażenia od Przebicia równe mocy efektu [Laceration] atakującego (maks. 20)
163. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1021504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
164. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[IronMaidenPersonality] 전용 스킬\n[WinDuel] 공격자의 [Laceration] 횟수 2 증가 (턴당 최대 2회)\n[WinDuel] 공격자에게 <style="highlight">(공격자의 [Laceration] 위력 x 2)</style>만큼 관통 피해를 입힘 (최대 피해 <style="highlight">30</style>)
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [IronMaidenPersonality], [WinDuel], [Laceration]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [CanDuelGuard]\n[IronMaidenPersonality] exclusive Skill\n[WinDuel] Inflict +2 [Laceration] Count on the attacker (2 times per turn)\n[WinDuel] Deal Pierce damage equal to <style="highlight">([Laceration] Potency on the attacker x 2)</style> (max damage: <style="highlight">30</style>)
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [IronMaidenPersonality]\n[WinDuel] [Laceration] atakującego: licznik +2 (maks. 2 razy na turę)\n[WinDuel] Zadaje atakującemu obrażenia od Przebicia równe <style="highlight">(mocy efektu [Laceration] atakującego x 2)</style> (maks. <style="highlight">30</style>)
165. [Obrona (ulepszenia 1,4) — nazwa] 시작된 전시회
   źródło: Skills_personality-02.json :: dataList[id=1021508].levelList[level=1].name ; dataList[id=1021508].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: The Exhibition Begins
   PL: Wystawa się zaczyna
166. [Obrona (ulepszenie 1) — opis] [SilverOpportunity] 전용 스킬\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[OnSucceedEvade] 공격자에게 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021508].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [StartBattle], [SupportProtect], [OnSucceedEvade], [Binding]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind
   EN: [SilverOpportunity] exclusive Skill\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[OnSucceedEvade] Inflict 1 [Binding] next turn against the attacker (once per turn)
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[OnSucceedEvade] Nakłada na następną turę na atakującego: [Binding] 1 (1 raz na turę)
167. [Obrona (ulepszenie 4) — opis] [SilverOpportunity] 전용 스킬\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[OnSucceedEvade] 공격자에게 다음 턴에 [Binding] 1 부여 (턴당 1회)\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021508].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [SilverOpportunity], [StartBattle], [SupportProtect], [OnSucceedEvade], [Binding], [Agility]
   znaczenie tagów: [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind; [Agility] = 신속 / Haste
   EN: [SilverOpportunity] exclusive Skill\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[OnSucceedEvade] Inflict 1 [Binding] next turn against the attacker (once per turn)\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)
   PL: Umiejętność tylko dla efektu [SilverOpportunity]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[OnSucceedEvade] Nakłada na następną turę na atakującego: [Binding] 1 (1 raz na turę)\n[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)
168. [Obrona (ulepszenia 1,4) — nazwa] 반달리즘은 사절입니다
   źródło: Skills_personality-02.json :: dataList[id=1021509].levelList[level=1].name ; dataList[id=1021509].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+4)
   limit: do 50 znaków
   EN: No Acts of Vandalism Allowed.
   PL: Żadnego wandalizmu, proszę.
169. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[SilverOpportunity] 전용 스킬\n[SupportProtect] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021509].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SilverOpportunity], [SupportProtect], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\n[SilverOpportunity] exclusive Skill\n[SupportProtect] exclusive Skill\nDeal +5% damage for every type of negative effect on target (max 20%)\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SilverOpportunity]\nUmiejętność tylko dla efektu [SupportProtect]\nZa każdy negatywny efekt celu: obrażenia +5% (maks. 20%)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
170. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1021509].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1021509].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[SilverOpportunity] 전용 스킬\n[SupportProtect] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">30</style>%)\n[WhenUse] 대상의 [Laceration] 6<style="highlight">당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-02.json :: dataList[id=1021509].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [SilverOpportunity], [SupportProtect], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\n[SilverOpportunity] exclusive Skill\n[SupportProtect] exclusive Skill\nDeal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">30</style>%)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 [Laceration] on target (max 2)</style>\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SilverOpportunity]\nUmiejętność tylko dla efektu [SupportProtect]\nZa każdy negatywny efekt celu: obrażenia +<style="highlight">10</style>% (maks. <style="highlight">30</style>%)\n[WhenUse] Za każde 6<style="highlight"> pkt</style> efektu [Laceration] celu: moc monety +1 <style="highlight">(maks. 2)</style>\n[WhenUse] Jeśli [ChargeBodyArt] na sobie ma licznik co najmniej 10, zużywa: [ChargeBodyArt] (licznik 5) i działa:\n- Siła starcia +1\n- Ostatnia moneta zmienia się: [SuperCoin]
172. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-02.json :: dataList[id=1021509].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
173. [Pasywka bojowa (od ulepszenia 1) — nazwa] 소중한 작품 파시아
   źródło: Passives.json :: dataList[id=1021504].name
   limit: do 40 znaków
   EN: Fascia, My Precious Artwork
   PL: Fascia, moje cenne dzieło
174. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 자신의 [ChargeBodyArt] 횟수가 (전장에 있는 약지 소속 아군 수 x 2)만큼 증가 (최대 10)\n\n스킬 종료 시 해당 스킬로 체력 또는 보호막 피해를 입혔으면, 자신의 [ChargeBodyArt] 횟수 5 증가\n- 대상이 사망했으면, 추가로 횟수 3 증가\n\n전투 중 누적으로 자신의 [ChargeBodyArt] 횟수 10을 소모할 때마다 [ChargeBodyArt]를 1 얻음\n- 위 효과로 [ChargeBodyArt] 위력이 2 이상이 되면, [FasciaPersonality] 얻음\n\n기본 공격 스킬과 합 가능 반격 스킬이 [Charge] 횟수를 얻는 스킬로 취급됨
   źródło: Passives.json :: dataList[id=1021504].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeBodyArt], [FasciaPersonality], [Charge]
   znaczenie tagów: [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [FasciaPersonality] = 작품명: 파시아 / Artwork: Fascia; [Charge] = 충전 / Charge
   EN: Upon entering the Encounter for the first time, gain +(# of The Ring-faction allies on the field x 2) [ChargeBodyArt] Count (max 10)\n\nSkill End: If the Skill dealt HP or Shield damage, gain +5 [ChargeBodyArt] Count\n- If target is killed, gain +3 additional [ChargeBodyArt] Count\n\nGain 1 [ChargeBodyArt] every time this unit consumes 10 cumulative [ChargeBodyArt] Count in this Encounter\n- If the above effect brings this unit's [ChargeBodyArt] Potency to 2 or higher, gain [FasciaPersonality]\n\nBase Attack Skills and Clashable Counter Skill count as Skills that gain [Charge] Count
   PL: Przy pierwszym pojawieniu się na etapie [ChargeBodyArt] na sobie: licznik +(liczba sojuszników Serdecznego Palca na polu walki x 2) (maks. 10)\n\nPo umiejętności, która zadała obrażenia HP lub Tarczy, zyskuje: [ChargeBodyArt] (licznik +5)\n- Jeśli cel zginął, dodatkowo licznik +3\n\nZa każde łącznie zużyte w walce 10 licznika efektu [ChargeBodyArt] zyskuje: [ChargeBodyArt] 1\n- Gdy w ten sposób moc efektu [ChargeBodyArt] osiągnie co najmniej 2, zyskuje: [FasciaPersonality]\n\nPodstawowe umiejętności ataku i kontra podejmująca starcie liczą się jako umiejętności zyskujące licznik efektu [Charge]
175. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [ChargeBodyArt] 얻음
   źródło: Passives.json :: dataList[id=1021504].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeBodyArt]
   znaczenie tagów: [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: Gain [ChargeBodyArt]
   PL: Zyskuje: [ChargeBodyArt]
176. [Pasywka bojowa (od ulepszenia 1) — nazwa] 보호와 억제를 위한 갑주
   źródło: Passives.json :: dataList[id=1021503].name
   limit: do 50 znaków
   EN: Armor of Protection and Repression
   PL: Zbroja ochrony i tłamszenia
177. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지에 첫 등장 시 [IronMaidenPersonality] 얻음\n\n턴 종료 시 자신에게 [FasciaPersonality]가 있으면, [IronMaidenPersonality]이 소멸하고, [SilverOpportunity] 얻음 (전투당 1회)\n- 흐트러짐 상태면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1021503].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [IronMaidenPersonality], [FasciaPersonality], [SilverOpportunity]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden; [FasciaPersonality] = 작품명: 파시아 / Artwork: Fascia; [SilverOpportunity] = 구속 해제 - 창작 몰입 / The Self Unbound - Flow State
   EN: Upon entering the Encounter for the first time, gain [IronMaidenPersonality]\n\nTurn End: If this unit has [FasciaPersonality], this unit loses [IronMaidenPersonality] and gains [SilverOpportunity] (once per Encounter)\n- When Staggered, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [IronMaidenPersonality]\n\nJeśli na koniec tury ma efekt [FasciaPersonality], [IronMaidenPersonality] znika, a jednostka zyskuje: [SilverOpportunity] (1 raz na walkę)\n- W stanie przełamania: przełamanie znika (poza wymuszonym)
178. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [IronMaidenPersonality] 해제
   źródło: Passives.json :: dataList[id=1021503].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IronMaidenPersonality]
   znaczenie tagów: [IronMaidenPersonality] = 아이언 메이든 / Iron Maiden
   EN: Remove [IronMaidenPersonality]
   PL: Usuwa: [IronMaidenPersonality]
179. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — nazwa] 크리틱으로부터의 영감
   źródło: Passives.json :: dataList[id=1021501].name
   limit: do 40 znaków
   EN: Inspired by Critique
   PL: Natchnienie z krytyki
180. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — opis] [MelodyBodyArt]의 속도, 합 위력, 피해량이 증가하는 효과가 2배로 적용됨\n\n공격 적중 시 해당 공격 스킬로 부정적인 효과를 부여했으면, 공격 종료 시 자신의 정신력 4 회복 (턴당 2회)
   źródło: Passives.json :: dataList[id=1021501].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [MelodyBodyArt]
   znaczenie tagów: [MelodyBodyArt] = 신체가 울리는 선율 / Somatic Frisson-inspiring Melody
   EN: Double the amount of Speed, Clash Power, damage buff gained from [MelodyBodyArt]\n\nOn Hit, if the Attack Skill inflicted a negative effect, heal 4 SP at Attack End (2 times per turn)
   PL: Działanie efektu [MelodyBodyArt] zwiększające szybkość, siłę starcia i obrażenia jest podwojone\n\nJeśli przy trafieniu umiejętność ataku nałożyła negatywny efekt, po ataku odzyskuje 4 pkt Poczytalności (2 razy na turę)
181. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — podsumowanie] 자신의 정신력 회복
   źródło: Passives.json :: dataList[id=1021501].summary
   limit: do 120 znaków
   EN: Heal SP on self
   PL: Odzyskuje Poczytalność
182. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — nazwa] 크리틱으로부터의 영감
   źródło: Passives.json :: dataList[id=1021511].name
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — opis] [MelodyBodyArt]의 속도, 합 위력, 피해량이 증가하는 효과가 2배로 적용됨\n\n공격 적중 시 해당 공격 스킬로 부정적인 효과를 부여했으면, 공격 종료 시 자신의 정신력 4 회복 (턴당 2회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashDamageUp] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1021511].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [MelodyBodyArt], [SlashDamageUp]
   znaczenie tagów: [MelodyBodyArt] = 신체가 울리는 선율 / Somatic Frisson-inspiring Melody; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: Double the amount of Speed, Clash Power, damage buff gained from [MelodyBodyArt]\n\nOn Hit, if the Attack Skill inflicted a negative effect, heal 4 SP at Attack End (2 times per turn)\n- If this unit's SP is at max, gain 1 [SlashDamageUp] next turn when this unit heals SP with this effect (once per turn)
   PL: Działanie efektu [MelodyBodyArt] zwiększające szybkość, siłę starcia i obrażenia jest podwojone\n\nJeśli przy trafieniu umiejętność ataku nałożyła negatywny efekt, po ataku odzyskuje 4 pkt Poczytalności (2 razy na turę)\n- Jeśli po tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [SlashDamageUp] 1 (1 raz na turę)
184. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — podsumowanie] 자신의 정신력 회복\n조건 만족 시 다음 턴에 [SlashDamageUp] 얻음
   źródło: Passives.json :: dataList[id=1021511].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [SlashDamageUp]
   znaczenie tagów: [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: Heal SP on self\nGain [SlashDamageUp] next turn if conditions are met
   PL: Odzyskuje Poczytalność\nPo spełnieniu warunku zyskuje na następną turę: [SlashDamageUp]
185. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Lust, posiadane 2× Envy) — nazwa] 아이언메이든 - 가시
   źródło: Passives.json :: dataList[id=1021521].name
   limit: do 40 znaków
   EN: Iron Maiden - Spikes
   PL: Iron Maiden - Kolce
186. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Lust, posiadane 2× Envy) — opis] 이번 턴에 수비 스킬을 장착한 아군이 피격 시 공격자에게 [Laceration] 4 부여 (턴당 2회)\n- 이미 [Laceration]이 있으면, 대신 공격자의 [Laceration] 횟수 2 증가
   źródło: Passives.json :: dataList[id=1021521].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When hit, allies that equipped Defense Skill on their Slots this turn inflict 4 [Laceration] on the attacker (2 times per turn)\n- If the attacker already has [Laceration], inflict +2 [Laceration] Count instead
   PL: Gdy sojusznik, który w tej turze ma założoną umiejętność obronną, przyjmuje cios, nakłada na atakującego: [Laceration] 4 (2 razy na turę)\n- Jeśli ma on już efekt [Laceration], zamiast tego [Laceration] atakującego: licznik +2
187. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Lust, posiadane 2× Envy) — podsumowanie] 피격 시 공격자에게 [Laceration] 부여
   źródło: Passives.json :: dataList[id=1021521].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When hit, inflict [Laceration] on the attacker
   PL: Po przyjęciu ciosu nakłada na atakującego: [Laceration]
188. [Kwestia głosowa [get_10215_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=get_10215_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Kwestia głosowa [get_10215_1] (Identity Acquisition)] 일어났나요, 파시아? 파우스트는 새로운 친구를 소개하고 싶어서 파시아를 기다리고 있었답니다.\n어떤가요? 멋진 살점을 가지신 분이죠?
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=get_10215_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Have you woken up, Fascia? Faust has been waiting—there is a new friend Faust wants to introduce to Fascia.\nHow is it? Such a splendid piece of corpus our new friend has, yes?
   PL: Już nie śpisz, Fascia? Faust czekała na ciebie, bo chce ci przedstawić nowego przyjaciela.\nI jak? Ma wspaniałe mięso, prawda?
190. [Kwestia głosowa [lobby_morning_10215_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_morning_10215_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Kwestia głosowa [lobby_morning_10215_1] (Morning Greeting)] 파시아는 잠이 많아요. 그러니 너무 이른 시간에 파우스트를 찾진 마시길.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_morning_10215_1].dlg
   limit: do 120 znaków
   EN: Fascia is a sleepyhead. Please refrain from visiting Faust in the early hours.
   PL: Fascia to śpioch. Proszę więc nie szukać Faust o zbyt wczesnej porze.
192. [Kwestia głosowa [lobby_noon_10215_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_noon_10215_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Kwestia głosowa [lobby_noon_10215_1] (Afternoon Greeting)] 크리틱이 취소되어서 시간이 남아버리게 되었군요. 파시아, 당신이라면 이 여유 시간을 어떻게 해야 창의적으로 보낼 수 있다고 생각하나요?\n흠… 네. 훗. 파우스트도 그렇게 생각한답니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_noon_10215_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The critique session has been canceled—now there is some time left. How would you propose we spend this leisure in a more creative manner, Fascia?\nHmm... Yes. *chuckle* Faust is in agreement.
   PL: ‘Critique’ odwołano, więc został wolny czas. Fascia, jak twoim zdaniem spędzić go twórczo?\nHm… Tak. Hm, hm. Faust też tak uważa.
194. [Kwestia głosowa [lobby_night_10215_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_night_10215_1].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Kwestia głosowa [lobby_night_10215_1] (Evening Greeting)] 태양빛이 사그라들고, 조도가 낮아지면 기존과 다른 새로운 아이디어가 떠오르죠. 선홍빛 장기들은 칙칙한 고동색으로 변하면서 그림자에게 깎여나갔던 형태감이 온전한 순수함으로 돌아오는 시간…\n아, 그랬군요…! 작품을 수선할 것이 아니라 빛을 수선해야 해결되는 과제였던 거로군요…!
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=lobby_night_10215_1].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When sunlight fades and luminous intensity attenuates, new ideas, untethered from prior renderings, begin to articulate themselves. It is a time when bright-red organs desaturate into earthen brown, and their three-dimensionality, released from chiaroscuro, returns to a state of unmediated neutrality...\nAh, of course...! The assignment was never about amending the work, but light itself!
   PL: Gdy gaśnie światło słońca i spada natężenie oświetlenia, przychodzą nowe pomysły, inne niż dotąd. To pora, gdy jaskrawoczerwone narządy przechodzą w matowy brąz, a bryłowatość, którą ścinał cień, wraca do nieskazitelnej czystości…\nAch, więc tak…! Zadanie nie polegało na poprawianiu dzieła, tylko na poprawieniu światła…!
196. [Kwestia głosowa [smalltalk_10215_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_1].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Kwestia głosowa [smalltalk_10215_1] (Chatter #1)] 반가워요. 저희, 친해지는 시간을 가져볼까요? 그다지 어렵지 않답니다, 파우스트 같은 천재가 아니더라도요. 무엇을 좋아하는지, 취미로는 무엇을 하는지… 그런 것들을 공유하면 되죠.\n아… 해결사와 지령에 대한 이야기는 저장 한도 초과라, 다른 것이라면 좋겠네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_1].dlg
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A pleasure. Would you be willing to spend some time getting to know each other? Surely it won't be too hard to become friends—even for those who aren't geniuses like Faust. It's as simple as sharing the things we love, our hobbies, our dreams... yes, such things should be enough.\nAh, but preferably, something that excludes Fixer stories and the Prescripts. There has been an overload of such tales lately.
   PL: Miło mi. Może spędzimy trochę czasu, żeby się lepiej poznać? To wcale nie takie trudne, nawet jeśli nie jest się geniuszem jak Faust. Wystarczy podzielić się tym, co się lubi i czym się zajmuje w wolnym czasie…\nAch… opowieści o Fikserach i Nakazach przekroczyły już limit pamięci, więc wolałabym coś innego.
198. [Kwestia głosowa [smalltalk_10215_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_2].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Kwestia głosowa [smalltalk_10215_2] (Chatter #2)] 괜찮다면 말이죠, 파우스트에게 뇌 조각을 선물해줄 수 있을까요? 친한 사람끼리는 선물을 주고 받잖아요. 파시아에게 새로운 뇌를 먹여보고 싶어서 말이에요. 파우스트 것은 이미 몇 조각 먹였거든요. 더 잘라내 버린다면 파우스트를 잃어버릴 수 있기 때문에… 부탁드려요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_2].dlg
   limit: do 440 znaków
   EN: If it's not too much trouble, could you gift a piece of your brain to Faust? Friends are supposed to exchange gifts, aren't they? Faust wishes to give Fascia a fresh taste of an unfamiliar brain, you see. She's already had a few slices of Faust's own, and carving away more would risk losing Faust... Please, your generosity would be most welcome.
   PL: Jeśli to nie kłopot, czy mógłby pan podarować Faust kawałek mózgu? Bliscy ludzie przecież wymieniają się prezentami. Chciałabym nakarmić Fascię nowym mózgiem. Mózgu Faust dostała już kilka kawałków. Gdybym odcięła więcej, mogłabym stracić Faust… Proszę.
200. [Kwestia głosowa [smalltalk_10215_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_3].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Kwestia głosowa [smalltalk_10215_3] (Chatter #3)] 보이는 것만이 전부인 것이 미학이지만, 너무나 당연하기 때문에 그 소중함을 놓치기 마련이죠.\n그렇기 때문에 파우스트는 온몸을 감싸는 갑옷을 만들었어요. 파시아의 부끄러움을 숨겨주려는 것도 있지만… 갑옷을 입었을 때의 둔탁한 움직임과, 비로소 벗었을 때 드러나는 신체의 자유와 아름다움이라는 이중적인 미학.\n보이지 않던 것이 보여질 때 얻는 갭의 차이… 느껴지시나요?
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_3].dlg
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Aesthetics concerns itself entirely with the visible, yet this self-evident familiarity often invites neglect that overlooks the inherent significance of what is seen.\nIt is because of this that Faust forged this panoply. Not merely to provide a veil behind which the bashful Fascia might reside, but also to stage a dual aesthetic: the weighted inertia of the armored body against the beautiful liberation of the repressed flesh upon shedding the encasement.\nThe thrill of the gap that arises when the unseen becomes seen... does it resonate with you?
   PL: Estetyka polega na tym, że to, co widać, jest wszystkim, ale właśnie dlatego, że to tak oczywiste, łatwo przeoczyć jej wartość.\nDlatego Faust wykonała zbroję okrywającą całe ciało. Po części, by ukryć wstydliwość Fascii, ale… także dla podwójnej estetyki: ociężałości ruchów w zbroi i swobody oraz piękna ciała, które ukazują się, dopiero gdy się ją zdejmie.\nRóżnica, kontrast, gdy to, co niewidoczne, staje się widoczne… czuje pan?
202. [Kwestia głosowa [smalltalk_10215_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_4].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Kwestia głosowa [smalltalk_10215_4] (Post-Uptie Chat 1)] 자, 저희 좀 더 친해져 볼까요. 함께 해체의 아름다움을 논하며, 제 동체에 대한 평가를 내려주세요. 부디 냉철하고 객관적인 평가를 부탁드립니다. 어디를 더 개선해야 할지, 파우스트는 궁금하거든요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_4].dlg
   limit: do 350 znaków
   EN: Now then, shall we deepen our friendship one step further? Let us examine the artistry of anatomization together as you critique the assembly that forms my body. A candid, impartial assessment would be most welcome—Faust is eager to identify areas for further refinement.
   PL: No dobrze, może zbliżymy się do siebie jeszcze bardziej? Porozmawiajmy razem o pięknie rozbioru, a pan oceni mój korpus. Proszę o chłodną i obiektywną ocenę. Faust jest ciekawa, co jeszcze należy poprawić.
204. [Kwestia głosowa [smalltalk_10215_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_5].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Kwestia głosowa [smalltalk_10215_5] (Post-Uptie Chat 2)] 파시아. 더욱 크게 고동쳐 주세요. 당신의 신체에 돌고 있는 혈액이 빠르게 돌수록 금세 배고파질 테니까요.\n오늘은 포식을 해야 하는 날이랍니다. 끊임없이 살점을 먹어서 당신을 살찌워 주세요. 그럴수록 당신은 더 아름다운 작품으로 거듭날테니.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=smalltalk_10215_5].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Let the cadence of your heartbeat surge, Fascia. As your blood quickens, so too will hunger.\nToday is a day that calls for a feast. Please eat up—there is no need to hold yourself back. Grow corpulent with each piece of corpus consumed. Such excess will elevate you into a more beautiful composition.
   PL: Fascia. Proszę bić mocniej. Im szybciej krąży krew w twoim ciele, tym prędzej zgłodniejesz.\nDziś jest dzień uczty. Jedz mięso bez ustanku i tyj. Tym piękniejszym dziełem się staniesz.
206. [Kwestia głosowa [neglect_10215_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=neglect_10215_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Kwestia głosowa [neglect_10215_1] (Idle)] …파시아에겐 휴식이 필요해요. 어쩌면 파우스트에게도 필요할 테죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=neglect_10215_1].dlg
   limit: do 120 znaków
   EN: ... Fascia needs rest. Perhaps Faust does, too.
   PL: …Fascia potrzebuje odpoczynku. Może Faust również.
208. [Kwestia głosowa [gacksung_10215_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=gacksung_10215_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Kwestia głosowa [gacksung_10215_1] (Uptying)] 집중해서 들어주세요. 파시아의 고동을. 약동하는 이 생명의 소리를!
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=gacksung_10215_1].dlg
   limit: do 120 znaków
   EN: Focus your ears and listen. Listen to Fascia's heartbeat... this pulsating sound of life!
   PL: Proszę wsłuchać się uważnie. W bicie serca Fascii. W ten dźwięk tętniącego życia!
210. [Kwestia głosowa [formation_10215_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=formation_10215_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Kwestia głosowa [formation_10215_1] (Deployment)] 이 떨림… 파시아도 기대되시나요?
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=formation_10215_1].dlg
   limit: do 120 znaków
   EN: This quivering... Are you excited too, Fascia?
   PL: To drżenie… Fascia też nie może się doczekać?
212. [Kwestia głosowa [battleentry_10215_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battleentry_10215_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Kwestia głosowa [battleentry_10215_1] (Stage Entry)] 교류회, 설레네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battleentry_10215_1].dlg
   limit: do 120 znaków
   EN: A critique salon! Exhilarating prospect.
   PL: Spotkanie krytyków, jakie to ekscytujące.
214. [Kwestia głosowa [battle_select_10215_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_select_10215_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Kwestia głosowa [battle_select_10215_1] (Viewed in Battle)] 조금 멀리서, 눈으로만 감상하시길.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_select_10215_1].dlg
   limit: do 120 znaków
   EN: Please observe from a distance—it's for viewing only.
   PL: Proszę podziwiać z pewnej odległości, wyłącznie wzrokiem.
216. [Kwestia głosowa [battle_endcommand_10215_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_endcommand_10215_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Kwestia głosowa [battle_endcommand_10215_1] (Commencing Attack)] 영감이 떠올랐어요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_endcommand_10215_1].dlg
   limit: do 120 znaków
   EN: A spark of inspiration.
   PL: Przyszło natchnienie.
218. [Kwestia głosowa [battle_enemy_break_10215_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_enemy_break_10215_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Kwestia głosowa [battle_enemy_break_10215_1] (Enemy Stagger)] 혈관의 두께. 나쁘지 않아요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_enemy_break_10215_1].dlg
   limit: do 120 znaków
   EN: These blood vessels are sufficiently thick. Not bad at all.
   PL: Grubość naczyń krwionośnych. Niezła.
220. [Kwestia głosowa [battle_break_10215_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_break_10215_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Kwestia głosowa [battle_break_10215_1] (Staggered)] 두려우신가요, 파시아?
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_break_10215_1].dlg
   limit: do 120 znaków
   EN: Are you afraid, Fascia?
   PL: Boisz się, Fascia?
222. [Kwestia głosowa [battle_kill_10215_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_kill_10215_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Kwestia głosowa [battle_kill_10215_1] (Enemy Killed)] 이제야 친해졌네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_kill_10215_1].dlg
   limit: do 120 znaków
   EN: Only now have we become friends.
   PL: Dopiero teraz się zaprzyjaźniliśmy.
224. [Kwestia głosowa [battle_dead_10215_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_dead_10215_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Kwestia głosowa [battle_dead_10215_1] (Death)] 파… 시아…
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_dead_10215_1].dlg
   limit: do 120 znaków
   EN: Fa... scia...
   PL: Fa… scia…
226. [Kwestia głosowa [choice_success_p_10215_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=choice_success_p_10215_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Kwestia głosowa [choice_success_p_10215_2] (Check Passed)] 케 벨로(Che bello). 절묘하군요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=choice_success_p_10215_2].dlg
   limit: do 120 znaków
   EN: Che bello. Exquisite.
   PL: Che bello. Wyborne.
228. [Kwestia głosowa [choice_fail_n_10215_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=choice_fail_n_10215_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Kwestia głosowa [choice_fail_n_10215_1] (Check Failed)] 논 에 벨로(Non è bello). 아름답지 않네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=choice_fail_n_10215_1].dlg
   limit: do 120 znaków
   EN: Non è bello. Devoid of beauty.
   PL: Non è bello. Nie jest piękne.
230. [Kwestia głosowa [battle_clear_10215_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_clear_10215_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Kwestia głosowa [battle_clear_10215_1] (Victory Cry)] 아슬아슬한 합격점이었다는 생각이 드네요. 하지만 이번 교류로는 어떠한 발전도, 개선점도 찾을 수가 없었어요. 파시아는 얼른 스스로 완성되고 싶을 텐데…\n돌아가서 방부 처리한 신체들을 만져보며 습작을 하는 편이 좋겠네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_clear_10215_1].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The artwork is only a borderline pass at best; however, the critique salon this time around yielded neither improvement nor insight for further refinement. Fascia is anxious to reach completion...\nPerhaps it will be more fruitful to return and work on practice pieces among embalmed corpora.
   PL: Odnoszę wrażenie, że to była ocena ledwie dostateczna. Ale to spotkanie nie przyniosło żadnego postępu ani wskazówek do poprawy. A Fascia na pewno chce jak najszybciej stać się ukończona…\nLepiej będzie wrócić i poćwiczyć szkice na zabalsamowanych ciałach.
232. [Kwestia głosowa [battle_clear_ex_10215_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_clear_ex_10215_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Kwestia głosowa [battle_clear_ex_10215_1] (Extra Conditions Fulfilled)] 파우스트는 이번에야말로 완성했어요. 마에스트로님께서도 인정할 수 밖에 없을 완벽한 걸작을.\n후훗. 파시아도 파우스트의 생각에 동의한다고 하네요.
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_clear_ex_10215_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At long last, Faust has completed the masterpiece that even the Maestro will have no choice but to approve.\n*chuckle* Oh, Fascia also agrees with Faust.
   PL: Tym razem Faust naprawdę ukończyła doskonałe arcydzieło, które nawet Maestro będzie musiał uznać.\nHm, hm. Fascia mówi, że zgadza się z Faust.
234. [Kwestia głosowa [battle_defeat_10215_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_defeat_10215_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Kwestia głosowa [battle_defeat_10215_1] (Defeat Wail)] 파우스트는 그저 당신과 친해지고 싶었을 뿐이었는데… 이렇게 파우스트의 예술이 끝나버리는 건가요?\n아… 미안해요, 파시아… 완성시켜주지 못해서…
   źródło: PersonalityVoiceDlg/Voice_Faust_KumoRings_10215.json :: dataList[id=battle_defeat_10215_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faust only wished to be friends with you... Is this where the curtains are drawn upon Faust's art?\nAh... Sorry, Fascia... Faust was in too much of a hurry...
   PL: Faust chciała się tylko z panem zaprzyjaźnić… Czy tak ma się skończyć sztuka Faust?\nAch… przepraszam, Fascia… że nie zdołałam cię ukończyć…

## [000] Dawn Office Fixer — Faust — 새벽 사무소 해결사
- ID Tożsamości: `10216` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9109 · HP bazowe: 66 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Burn, Tremor

236. [Karta Tożsamości — tytuł] 새벽 사무소\n해결사
   źródło: Personalities.json :: dataList[id=10216].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dawn Office\nFixer
   PL: Fikser\nBiura Jutrzenka
237. [Karta Tożsamości — nazwa] 파우스트
   źródło: Personalities.json :: dataList[id=10216].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Karta Tożsamości — nazwa z tytułem] 파우스트
   źródło: Personalities.json :: dataList[id=10216].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Karta Tożsamości — opis] 파우스트의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10216].desc
   limit: do 120 znaków
   EN: Faust's 16th Identity
   PL: Szesnasta Tożsamość Faust
240. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 여명의 섬광
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=1].name ; dataList[id=1021601].levelList[level=2].name ; dataList[id=1021601].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Flash of Sunup
   PL: Błysk świtu
241. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] [StigmaWorkshopCelloCaseOne] 10당, 합 위력 +1 (최대 2)\n[WhenUse] [StigmaWorkshopCelloCaseOne]이 20 이상이면, 마지막 코인 1회 재사용
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse] Clash Power +1 for every 10 [StigmaWorkshopCelloCaseOne] (max 2)\n[WhenUse] At 20+ [StigmaWorkshopCelloCaseOne], Reuse the final Coin once
   PL: [WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]: siła starcia +1 (maks. 2)\n[WhenUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety
242. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
243. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
244. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당, 합 위력 +1 (최대 2)\n[WhenUse] [StigmaWorkshopCelloCaseOne]이 20 이상이면, 마지막 코인 1회 재사용
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] Clash Power +1 for every 10 [StigmaWorkshopCelloCaseOne] (max 2)\n[WhenUse] At 20+ [StigmaWorkshopCelloCaseOne], Reuse the final Coin once
   PL: <style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]: siła starcia +1 (maks. 2)\n[WhenUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety
245. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">2</style>
246. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1<style="highlight"></style>
247. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n<style="highlight">[WhenUse] [StigmaWorkshopCelloCaseOne] 4 얻음</style>\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당, 합 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [StigmaWorkshopCelloCaseOne]이 20 이상이면, 마지막 코인 1회 재사용
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max <style="highlight">3</style>)\n<style="highlight">[WhenUse] Gain 4 [StigmaWorkshopCelloCaseOne]</style>\n[WhenUse] Clash Power +1 for every 10 [StigmaWorkshopCelloCaseOne] (max <style="highlight">3</style>)\n[WhenUse] At 20+ [StigmaWorkshopCelloCaseOne], Reuse the final Coin once
   PL: [WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. <style="highlight">3</style>)\n<style="highlight">[WhenUse] Zyskuje: [StigmaWorkshopCelloCaseOne] 4</style>\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]: siła starcia +1 (maks. <style="highlight">3</style>)\n[WhenUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety
248. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여, <style="highlight">[Combustion] 횟수 1 증가</style>
   źródło: Skills_personality-02.json :: dataList[id=1021601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] and <style="highlight">+1 [Combustion] Count</style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2, <style="highlight">[Combustion] (licznik +1)</style>
249. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 나비 베기
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=1].name ; dataList[id=1021602].levelList[level=2].name ; dataList[id=1021602].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Butterfly Slash
   PL: Cięcie motyla
250. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 2)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max 2)\n- Reuse the final Coin once (2 times per Skill)
   PL: [WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- Siła starcia +1 (maks. 2)\n- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)
251. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [ReUseOnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Inflict 1 [Combustion]
   PL: [ReUseOnSucceedAttack] Nakłada: [Combustion] 1
253. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ReUseOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (once per Skill)
   PL: [ReUseOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (1 raz na umiejętność)
254. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)\n[WhenUse] [StigmaWorkshopCelloCaseOne] 3 얻음</style>\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 2)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=2].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] Gain 3 [StigmaWorkshopCelloCaseOne]</style>\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max 2)\n- Reuse the final Coin once (2 times per Skill)
   PL: <style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Zyskuje: [StigmaWorkshopCelloCaseOne] 3</style>\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- Siła starcia +1 (maks. 2)\n- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)
255. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [StigmaWorkshopCelloCaseOne]이 10 이상이면,\n- [Combustion] 횟수 1 증가\n- [Vibration] 횟수 1 증가</style>
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [StigmaWorkshopCelloCaseOne], [Combustion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] At 10+ [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Inflict +1 [Combustion] Count\n- Inflict +1 [Vibration] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli [StigmaWorkshopCelloCaseOne] wynosi co najmniej 10:\n- [Combustion] celu: licznik +1\n- [Vibration] celu: licznik +1</style>
256. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1021602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [ReUseOnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1021602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL: [ReUseOnSucceedAttack] Nakłada: [Combustion] 1<style="highlight"></style>
258. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1021602].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ReUseOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (once per Skill)<style="highlight"></style>
   PL: [ReUseOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (1 raz na umiejętność)<style="highlight"></style>
259. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [StigmaWorkshopCelloCaseOne] <style="highlight">6</style> 얻음\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 <style="highlight">3</style>)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max <style="highlight">3</style>)\n[WhenUse] Gain <style="highlight">6</style> [StigmaWorkshopCelloCaseOne]\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max <style="highlight">3</style>)\n- Reuse the final Coin once (2 times per Skill)
   PL: [WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje: [StigmaWorkshopCelloCaseOne] <style="highlight">6</style>\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- Siła starcia +1 (maks. <style="highlight">3</style>)\n- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)
260. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [StigmaWorkshopCelloCaseOne] <style="highlight">10당,\n- [Combustion] 횟수 1 증가 (최대 2)\n- [Vibration] 횟수 1 증가 (최대 2)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [StigmaWorkshopCelloCaseOne], [Combustion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] <style="highlight">For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Inflict +1 [Combustion] Count (max 2)\n- Inflict +1 [Vibration] Count (max 2)</style>
   PL: [OnSucceedAttack] <style="highlight">Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- [Combustion] celu: licznik +1 (maks. 2)\n- [Vibration] celu: licznik +1 (maks. 2)</style>
261. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 사출
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].name ; dataList[id=1021603].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Eject
   PL: Wyrzut
262. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘사출-정오’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [StigmaWorkshopCelloCaseOne] 5 얻음\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 2)\n- 대상의 [Combustion] 횟수 1 증가 (최대 2)\n- 대상의 [Vibration] 횟수 1 증가 (최대 2)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [StigmaWorkshopCelloCaseOne], [WhenUse], [Combustion], [Vibration], [TabExplain]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Eject - High Noon[TabExplain]" instead (once per turn)\n[WhenUse] If target has 6+ ([Combustion] + [Vibration]), Coin Power +1\n[WhenUse] Gain 5 [StigmaWorkshopCelloCaseOne]\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max 2)\n- Inflict +1 [Combustion] Count (max 2)\n- Inflict +1 [Vibration] Count (max 2)\n- Reuse the final Coin once (2 times per Skill)
   PL: [BeforeUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi 30, aktywuje się jako ‘Wyrzut - samo południe’ (1 raz na turę)\n[WhenUse] Jeśli suma efektów [Combustion] i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [StigmaWorkshopCelloCaseOne] 5\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- Siła starcia +1 (maks. 2)\n- [Combustion] celu: licznik +1 (maks. 2)\n- [Vibration] celu: licznik +1 (maks. 2)\n- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)
263. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
264. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
265. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (2 times per Skill)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (2 razy na umiejętność)
266. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [ReUseOnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘사출-정오’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopCelloCaseOne] <style="highlight">8</style> 얻음\n[WhenUse] [StigmaWorkshopCelloCaseOne] 10당,\n- 합 위력 +1 (최대 <style="highlight">3</style>)\n- 대상의 [Combustion] 횟수 1 증가 (최대 <style="highlight">3</style>)\n- 대상의 [Vibration] 횟수 1 증가 (최대 <style="highlight">3</style>)\n- 마지막 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [StigmaWorkshopCelloCaseOne], [WhenUse], [Combustion], [Vibration], [TabExplain]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Eject - High Noon[TabExplain]" instead (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] Gain <style="highlight">8</style> [StigmaWorkshopCelloCaseOne]\n[WhenUse] For every 10 [StigmaWorkshopCelloCaseOne], gain the following effects:\n- Clash Power +1 (max <style="highlight">3</style>)\n- Inflict +1 [Combustion] Count (max <style="highlight">3</style>)\n- Inflict +1 [Vibration] Count (max <style="highlight">3</style>)\n- Reuse the final Coin once (2 times per Skill)
   PL: [BeforeUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi 30, aktywuje się jako ‘Wyrzut - samo południe’ (1 raz na turę)\n[WhenUse] Za każde <style="highlight">6 pkt sumy efektów [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Zyskuje: [StigmaWorkshopCelloCaseOne] <style="highlight">8</style>\n[WhenUse] Za każde 10 pkt efektu [StigmaWorkshopCelloCaseOne]:\n- Siła starcia +1 (maks. <style="highlight">3</style>)\n- [Combustion] celu: licznik +1 (maks. <style="highlight">3</style>)\n- [Vibration] celu: licznik +1 (maks. <style="highlight">3</style>)\n- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)
268. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">3</style>
269. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])<style="highlight"></style>
270. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 <style="highlight">3</style>회)
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (<style="highlight">3</style> times per Skill)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (<style="highlight">3</style> razy na umiejętność)
271. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [ReUseOnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność 4 (×0) (ulepszenia 2–4) — nazwa] 연계
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=2].name ; dataList[id=1021605].levelList[level=3].name ; dataList[id=1021605].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 4 · monety: 2 (+3)
   limit: do 40 znaków
   EN: Seconded Offensive
   PL: Wspólne natarcie
273. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가 (턴당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1) (2 razy na turę)
274. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가 (턴당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1) (2 razy na turę)
275. [Umiejętność 4 (×0) (ulepszenie 3) — opis] <style="highlight">[WhenUse] [StigmaWorkshopCelloCaseOne] 1당, 피해량 +1% (최대 30%)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: <style="highlight">[WhenUse] Deal +1% damage for every [StigmaWorkshopCelloCaseOne] on self (max 30%)</style>
   PL: <style="highlight">[WhenUse] Za każdy pkt efektu [StigmaWorkshopCelloCaseOne]: obrażenia +1% (maks. 30%)</style>
276. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1021605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1) (2 razy na turę)<style="highlight"></style>
277. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1021605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1) (2 razy na turę)<style="highlight"></style>
278. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WhenUse] [StigmaWorkshopCelloCaseOne] <style="highlight">수치에 따라\n- 1당, 피해량 +2% (최대 60%)\n- 10당, 최종 위력 +1 (최대 3)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021605].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [StigmaWorkshopCelloCaseOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: <style="highlight">[WhenUse] Gain the following effects based on [StigmaWorkshopCelloCaseOne] Stack:\n- Deal +2% damage for every Stack (max 60%)\n- Final Power +1 for every 10 Stacks (max 3)</style>
   PL: [WhenUse] Efekt [StigmaWorkshopCelloCaseOne] <style="highlight">zależnie od wartości:\n- Za każdy punkt: obrażenia +2% (maks. 60%)\n- Za każde 10 pkt: moc końcowa +1 (maks. 3)</style>
279. [Umiejętność 5 (×0) (ulepszenia 3–4) — nazwa] 사출-정오
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].name ; dataList[id=1021606].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Eject - High Noon
   PL: Wyrzut - samo południe
280. [Umiejętność 5 (×0) (ulepszenie 3) — opis] [WideAreaRampage]\n이 스킬 적중 시마다 대상에게\n- [Combustion] 1 또는 [Vibration] 1 부여\n- [VibrationIgnition]이 없으면, [VibrationIgnition]로 [Switch_Vibration] (대상별 1회)\n[WhenUse]\n- 합 위력 +3\n- 메인 타겟의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1, 합 위력 +2\n- 모든 타겟의 [Combustion] 횟수 2 증가\n- 모든 타겟의 [Vibration] 횟수 2 증가\n[EndSkill]\n- 적중한 모든 대상에게 다음 턴에 [ResultReduction] 1 부여 (턴당 1회)\n- [Firstlight] 1 얻음\n- [CaseOverheating] 1 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [Combustion], [Vibration], [VibrationIgnition], [Switch_Vibration], [WhenUse], [EndSkill], [ResultReduction], [Firstlight], [CaseOverheating]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [ResultReduction] = 위력 감소 / Power Down …
   EN: [WideAreaRampage]\nActivate the following effects on target with every hit of this Skill:\n- Inflict 1 [Combustion] or 1 [Vibration]\n- If target has no [VibrationIgnition], trigger [Switch_Vibration] into [VibrationIgnition] (once per target)\n[WhenUse]\n- Clash Power +3\n- If the main target has 6+ ([Combustion] + [Vibration]), Coin Power +1 and Clash Power +2\n- Inflict +2 [Combustion] Count on all targets\n- Inflict +2 [Vibration] Count on all targets\n[EndSkill]\n- Inflict 1 [ResultReduction] next turn on all targets hit (once per turn)\n- Gain 1 [Firstlight]\n- Gain 1 [CaseOverheating]
   PL: [WideAreaRampage]\nPrzy każdym trafieniu tą umiejętnością w cel:\n- Nakłada: [Combustion] 1 lub [Vibration] 1\n- Jeśli cel nie ma efektu [VibrationIgnition], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition]) (1 raz na cel)\n[WhenUse]\n- Siła starcia +3\n- Jeśli suma efektów [Combustion] i [Vibration] głównego celu wynosi co najmniej 6: moc monety +1, siła starcia +2\n- [Combustion] wszystkich celów: licznik +2\n- [Vibration] wszystkich celów: licznik +2\n[EndSkill]\n- Nakłada na następną turę na wszystkie trafione cele: [ResultReduction] 1 (1 raz na turę)\n- Zyskuje: [Firstlight] 1\n- Zyskuje: [CaseOverheating] 1
281. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] 이 코인 재사용 (최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: Reuse this Coin (max 2 times)
   PL: Ponowne użycie tej monety (maks. 2 razy)
285. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (2 times per Skill)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. Licznik Drżenia celu -1 (2 razy na umiejętność)
286. [Umiejętność 5 (×0) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">피해량 +(자신과 타겟의 [Combustion] 위력 합)% (최대 20%, 대상별로 적용)</style>\n이 스킬 적중 시마다 대상에게\n- [Combustion] 1 또는 [Vibration] 1 부여\n- [VibrationIgnition]이 없으면, [VibrationIgnition]로 [Switch_Vibration] (대상별 1회)\n[WhenUse]\n- 합 위력 +3\n- 메인 타겟의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1, 합 위력 +2 (각각 최대 2, 4)</style>\n- 모든 타겟의 [Combustion] 횟수 <style="highlight">3</style> 증가\n- 모든 타겟의 [Vibration] 횟수 <style="highlight">3</style> 증가\n[EndSkill]\n- 적중한 모든 대상에게 다음 턴에 [ResultReduction] 1 부여 (턴당 1회)\n- [Firstlight] 1 얻음\n- [CaseOverheating] 1 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [Combustion], [Vibration], [VibrationIgnition], [Switch_Vibration], [WhenUse], [EndSkill], [ResultReduction], [Firstlight], [CaseOverheating]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [ResultReduction] = 위력 감소 / Power Down …
   EN: [WideAreaRampage]\n<style="highlight">Deal +([Combustion] on self + [Combustion] on target)% damage (max 20%, counted per target)</style>\nActivate the following effects on target with every hit of this Skill:\n- Inflict 1 [Combustion] or 1 [Vibration]\n- If target has no [VibrationIgnition], trigger [Switch_Vibration] into [VibrationIgnition] (once per target)\n[WhenUse]\n- Clash Power +3\n<style="highlight">- Coin Power +1 and Clash Power +2 for every 6 ([Combustion] + [Vibration]) on the main target (max 2 and 4 respectively)</style>\n- Inflict +<style="highlight">3</style> [Combustion] Count on all targets\n- Inflict +<style="highlight">3</style> [Vibration] Count on all targets\n[EndSkill]\n- Inflict 1 [ResultReduction] next turn on all targets hit (once per turn)\n- Gain 1 [Firstlight]\n- Gain 1 [CaseOverheating]
   PL: [WideAreaRampage]\n<style="highlight">Obrażenia +(suma mocy efektu [Combustion] na sobie i na celu)% (maks. 20%, osobno dla każdego celu)</style>\nPrzy każdym trafieniu tą umiejętnością w cel:\n- Nakłada: [Combustion] 1 lub [Vibration] 1\n- Jeśli cel nie ma efektu [VibrationIgnition], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition]) (1 raz na cel)\n[WhenUse]\n- Siła starcia +3\n- Za każde <style="highlight">6 pkt sumy efektów [Combustion] i [Vibration] głównego celu: moc monety +1, siła starcia +2 (odpowiednio maks. 2 i 4)</style>\n- [Combustion] wszystkich celów: licznik +<style="highlight">3</style>\n- [Vibration] wszystkich celów: licznik +<style="highlight">3</style>\n[EndSkill]\n- Nakłada na następną turę na wszystkie trafione cele: [ResultReduction] 1 (1 raz na turę)\n- Zyskuje: [Firstlight] 1\n- Zyskuje: [CaseOverheating] 1
287. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
288. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] 이 코인 재사용 (최대 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Reuse this Coin (max 2 times)<style="highlight"></style>
   PL: Ponowne użycie tej monety (maks. 2 razy)<style="highlight"></style>
291. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[Firstlight]이 있으면, 피해량 +(대상의 [Combustion] 위력/2)% (최대 20%)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Firstlight], [Combustion]
   znaczenie tagów: [Firstlight] = 전투 감각 / Battle Instinct; [Combustion] = 화상 / Burn
   EN: <style="highlight">If this unit has [Firstlight], deal +([Combustion] Potency on target / 2)% damage (max 20%)</style>
   PL: <style="highlight">Jeśli ma efekt [Firstlight]: obrażenia +(moc efektu [Combustion] celu / 2)% (maks. 20%)</style>
292. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 <style="highlight">3</style>회)
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (<style="highlight">3</style> times per Skill)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. Licznik Drżenia celu -1 (<style="highlight">3</style> razy na umiejętność)
293. [Obrona (ulepszenia 1,3,4) — nazwa] 낙인
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=1].name ; dataList[id=1021604].levelList[level=3].name ; dataList[id=1021604].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Stigmatize
   PL: Piętno
294. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [Combustion] 5 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Combustion] 5 감소 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 3 감소 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Combustion], [WinDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n[WhenUse] At 5+ [Combustion], Coin Power +1\n[WhenUse] Lose 5 [Combustion] (once per turn)\n[WinDuel] Lose 3 [Combustion] (once per turn)
   PL: [DuelCounter]\n[WhenUse] Jeśli [Combustion] na sobie wynosi co najmniej 5: moc monety +1\n[WhenUse] [Combustion] na sobie: -5 (1 raz na turę)\n[WinDuel] [Combustion] na sobie: -3 (1 raz na turę)
295. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여 (턴당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1 (2 razy na turę)
296. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)
297. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n<style="highlight">[BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘정오의 해체’로 발동됨 (턴당 1회)\n- [CaseOverheating]이 있으면, 이 효과가 발동하지 않음\n[WhenUse] 자신의 [Combustion]이 5 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Combustion] 5 감소 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 3 감소 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=3].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [BeforeUse], [StigmaWorkshopCelloCaseOne], [CaseOverheating], [WhenUse], [Combustion], [WinDuel], [TabExplain]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [CaseOverheating] = 과열된 관 / Overheated Coffin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n<style="highlight">[BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Dismemberment at High Noon[TabExplain]" instead (once per turn)\n- If this unit has [CaseOverheating], the effect above does not activate\n[WhenUse] At 5+ [Combustion], Coin Power +1</style>\n[WhenUse] Lose 5 [Combustion] (once per turn)\n[WinDuel] Lose 3 [Combustion] (once per turn)
   PL: [DuelCounter]\n<style="highlight">[BeforeUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi 30, aktywuje się jako ‘Rozczłonkowanie w samo południe’ (1 raz na turę)\n- Ten efekt nie działa, jeśli ma efekt [CaseOverheating]\n[WhenUse] Jeśli [Combustion] na sobie wynosi co najmniej 5: moc monety +1</style>\n[WhenUse] [Combustion] na sobie: -5 (1 raz na turę)\n[WinDuel] [Combustion] na sobie: -3 (1 raz na turę)
298. [Obrona (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1021604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion] (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1 (2 razy na turę)<style="highlight"></style>
299. [Obrona (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1021604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)<style="highlight"></style>
300. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">[StartBattle] [StigmaWorkshopCelloCaseOne] 6 얻음 (전투당 1회)</style>\n[BeforeUse] [StigmaWorkshopCelloCaseOne]이 30이면, ‘정오의 해체’로 발동됨 (턴당 1회)\n- [CaseOverheating]이 있으면, 이 효과가 발동하지 않음\n[WhenUse] 자신의 [Combustion] <style="highlight">5당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Combustion] 5 감소 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 3 감소 (턴당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021604].levelList[level=4].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [StigmaWorkshopCelloCaseOne], [BeforeUse], [CaseOverheating], [WhenUse], [Combustion], [WinDuel], [TabExplain]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [BeforeUse] = [사용전] / [Before Use]; [CaseOverheating] = 과열된 관 / Overheated Coffin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n<style="highlight">[StartBattle] Gain 6 [StigmaWorkshopCelloCaseOne] (once per Encounter)</style>\n[BeforeUse] At 30 [StigmaWorkshopCelloCaseOne], activate "Dismemberment at High Noon[TabExplain]" instead (once per turn)\n- If this unit has [CaseOverheating], the effect above does not activate\n[WhenUse] <style="highlight">Coin Power +1 for every 5 [Combustion] on self (max 2)</style>\n[WhenUse] Lose 5 [Combustion] (once per turn)\n[WinDuel] Lose 3 [Combustion] (once per turn)
   PL: [DuelCounter]\n<style="highlight">[StartBattle] Zyskuje: [StigmaWorkshopCelloCaseOne] 6 (1 raz na walkę)</style>\n[BeforeUse] Jeśli [StigmaWorkshopCelloCaseOne] wynosi 30, aktywuje się jako ‘Rozczłonkowanie w samo południe’ (1 raz na turę)\n- Ten efekt nie działa, jeśli ma efekt [CaseOverheating]\n[WhenUse] Za każde <style="highlight">5 pkt efektu [Combustion] na sobie: moc monety +1 (maks. 2)</style>\n[WhenUse] [Combustion] na sobie: -5 (1 raz na turę)\n[WinDuel] [Combustion] na sobie: -3 (1 raz na turę)
301. [Obrona (ulepszenia 3–4) — nazwa] 정오의 해체
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].name ; dataList[id=1021607].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: kontra · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Dismemberment at High Noon
   PL: Rozczłonkowanie w samo południe
302. [Obrona (ulepszenie 3) — opis] [WideAreaRampage]\n피해량 +(자신의 잃은 체력 비율/2)% (최대 25%)\n이 스킬 적중 시마다 대상에게\n- [Combustion] 1 또는 [Vibration] 1 부여\n- [VibrationIgnition]이 없으면, [VibrationIgnition]로 [Switch_Vibration] (대상별 1회)\n[WhenUse]\n- 합 위력 +3\n- 메인 타겟의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1, 합 위력 +2\n- 모든 타겟의 [Combustion] 횟수 2 증가\n- 모든 타겟의 [Vibration] 횟수 2 증가\n[EndSkill]\n- 보유한 [Combustion]을 최대 30 소모하여 최대 체력의 (5 + 소모한 [Combustion])%만큼 체력 회복 (최대 35%)\n- [StigmaWorkshopCelloCaseOne] 모두 소모\n- [Firstlight] 3 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [Combustion], [Vibration], [VibrationIgnition], [Switch_Vibration], [WhenUse], [EndSkill], [StigmaWorkshopCelloCaseOne], [Firstlight]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin …
   EN: [WideAreaRampage]\nDeal +(missing HP percentage on self / 2)% damage (max 25%)\nActivate the following effects on target with every hit of this Skill:\n- Inflict 1 [Combustion] or 1 [Vibration]\n- If target does not have [VibrationIgnition], trigger [Switch_Vibration] into [VibrationIgnition] (once per target)\n[WhenUse]\n- Clash Power +3\n- If the main target has 6+ ([Combustion] + [Vibration]), Coin Power +1 and Clash Power +2\n- Inflict +2 [Combustion] Count on all targets\n- Inflict +2 [Vibration] Count on all targets\n[EndSkill]\n- Consume up to 30 [Combustion] on self and heal (5 + [Combustion] consumed)% HP (max 35%)\n- Consume all [StigmaWorkshopCelloCaseOne] on self\n- Gain 3 [Firstlight]
   PL: [WideAreaRampage]\nObrażenia +(odsetek utraconego HP / 2)% (maks. 25%)\nPrzy każdym trafieniu tą umiejętnością w cel:\n- Nakłada: [Combustion] 1 lub [Vibration] 1\n- Jeśli cel nie ma efektu [VibrationIgnition], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition]) (1 raz na cel)\n[WhenUse]\n- Siła starcia +3\n- Jeśli suma efektów [Combustion] i [Vibration] głównego celu wynosi co najmniej 6: moc monety +1, siła starcia +2\n- [Combustion] wszystkich celów: licznik +2\n- [Vibration] wszystkich celów: licznik +2\n[EndSkill]\n- Zużywa do 30 pkt efektu [Combustion] i odzyskuje HP równe (5 + zużyta wartość efektu [Combustion])% maks. HP (maks. 35%)\n- Zużywa w całości: [StigmaWorkshopCelloCaseOne]\n- Zyskuje: [Firstlight] 3
303. [Obrona (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Obrona (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Obrona (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Obrona (ulepszenie 3) — moneta 3, efekt 2 — opis] 이 코인 재사용 (최대 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Obrona (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Obrona (ulepszenie 4) — opis] [WideAreaRampage]\n피해량 +(<style="highlight">자신의 잃은 체력 비율</style>)% (최대 <style="highlight">50%</style>)\n<style="highlight">피해량 +(타겟의 [Combustion] 위력)% (최대 20%, 대상별로 적용)</style>\n이 스킬 적중 시마다 대상에게\n- [Combustion] 1 또는 [Vibration] 1 부여\n- [VibrationIgnition]이 없으면, [VibrationIgnition]로 [Switch_Vibration] (대상별 1회)\n[WhenUse]\n- 합 위력 +3\n- 메인 타겟의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1, 합 위력 +2 (각각 최대 2, 4)</style>\n- 모든 타겟의 [Combustion] 횟수 <style="highlight">3</style> 증가\n- 모든 타겟의 [Vibration] 횟수 <style="highlight">3</style> 증가\n[EndSkill]\n- 보유한 [Combustion]을 최대 30 소모하여 최대 체력의 (<style="highlight">20</style> + 소모한 [Combustion])%만큼 체력 회복 (최대 <style="highlight">50%</style>)\n- [StigmaWorkshopCelloCaseOne] 모두 소모\n- [Firstlight] 3 얻음
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [Combustion], [Vibration], [VibrationIgnition], [Switch_Vibration], [WhenUse], [EndSkill], [StigmaWorkshopCelloCaseOne], [Firstlight]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin …
   EN: [WideAreaRampage]\nDeal +(<style="highlight">missing HP percentage on self</style>)% damage (max <style="highlight">50%</style>)\n<style="highlight">Deal +([Combustion] Potency on target)% damage (max 20%, counted per target)</style>\nActivate the following effects on target with every hit of this Skill:\n- Inflict 1 [Combustion] or 1 [Vibration]\n- If target does not have [VibrationIgnition], trigger [Switch_Vibration] into [VibrationIgnition] (once per target)\n[WhenUse]\n- Clash Power +3\n- <style="highlight">Coin Power +1 and Clash Power +2 for every 6 ([Combustion] + [Vibration]) on the main target (max 2 and 4 respectively)</style>\n- Inflict +<style="highlight">3</style> [Combustion] Count on all targets\n- Inflict +<style="highlight">3</style> [Vibration] Count on all targets\n[EndSkill]\n- Consume up to 30 [Combustion] on self and heal (<style="highlight">20</style> + [Combustion] consumed)% HP (max <style="highlight">50%</style>)\n- Consume all [StigmaWorkshopCelloCaseOne] on self\n- Gain 3 [Firstlight]
   PL: [WideAreaRampage]\nObrażenia +(<style="highlight">odsetek utraconego HP</style>)% (maks. <style="highlight">50%</style>)\n<style="highlight">Obrażenia +(moc efektu [Combustion] celu)% (maks. 20%, osobno dla każdego celu)</style>\nPrzy każdym trafieniu tą umiejętnością w cel:\n- Nakłada: [Combustion] 1 lub [Vibration] 1\n- Jeśli cel nie ma efektu [VibrationIgnition], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition]) (1 raz na cel)\n[WhenUse]\n- Siła starcia +3\n- Za każde <style="highlight">6 pkt sumy efektów [Combustion] i [Vibration] głównego celu: moc monety +1, siła starcia +2 (odpowiednio maks. 2 i 4)</style>\n- [Combustion] wszystkich celów: licznik +<style="highlight">3</style>\n- [Vibration] wszystkich celów: licznik +<style="highlight">3</style>\n[EndSkill]\n- Zużywa do 30 pkt efektu [Combustion] i odzyskuje HP równe (<style="highlight">20</style> + zużyta wartość efektu [Combustion])% maks. HP (maks. <style="highlight">50%</style>)\n- Zużywa w całości: [StigmaWorkshopCelloCaseOne]\n- Zyskuje: [Firstlight] 3
309. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Obrona (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Obrona (ulepszenie 4) — moneta 3, efekt 2 — opis] 이 코인 재사용 (최대 2회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Obrona (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[Firstlight]이 있으면, 피해량 +(대상의 [Combustion] 위력)% (최대 20%)</style>
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Firstlight], [Combustion]
   znaczenie tagów: [Firstlight] = 전투 감각 / Battle Instinct; [Combustion] = 화상 / Burn
   EN: <style="highlight">If this unit has [Firstlight], deal +([Combustion] Potency on target)% damage (max 20%)</style>
   PL: <style="highlight">Jeśli ma efekt [Firstlight]: obrażenia +(moc efektu [Combustion] celu)% (maks. 20%)</style>
314. [Obrona (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 <style="highlight">3</style>회)
   źródło: Skills_personality-02.json :: dataList[id=1021607].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Pasywka bojowa (od ulepszenia 1) — nazwa] 단열 코트
   źródło: Passives.json :: dataList[id=1021602].name
   limit: do 40 znaków
   EN: Heatproof Coat
   PL: Termoodporny płaszcz
316. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 [StigmaWorkshopCelloCaseOne] 0 얻음\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면 효과가 강화되어, [Combustion] 효과로 받는 피해량 -75% (소수점 버림)
   źródło: Passives.json :: dataList[id=1021602].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [StigmaWorkshopCelloCaseOne], [Combustion]
   znaczenie tagów: [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [Combustion] = 화상 / Burn
   EN: Upon entering the Encounter for the first time, gain 0 [StigmaWorkshopCelloCaseOne]\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage\nTake -50% damage from [Combustion] effects (rounded down)\n- At less than 50% HP, take -75% damage from [Combustion] effects instead (rounded down)
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [StigmaWorkshopCelloCaseOne] 0\n\nObrażenia od efektu [Combustion] nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1\nObrażenia otrzymywane od efektu [Combustion] -50% (z zaokrągleniem w dół)\n- Poniżej 50% HP efekt się wzmacnia: obrażenia otrzymywane od efektu [Combustion] -75% (z zaokrągleniem w dół)
317. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 화상 효과로 받는 피해가 감소
   źródło: Passives.json :: dataList[id=1021602].summary
   limit: do 120 znaków
   EN: Take less damage from Burn effects
   PL: Mniejsze obrażenia od Oparzenia
318. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] 당신이 만약 열을 다루는 공방 장비를 사용하기로 마음먹었다면, 더 많은 돈을 지불할 각오 또한 해야 한다. 단순히 더 날카롭고 튼튼하기만 하면 되는 통상적인 무기와 달리, 열을 내뿜는 무기는 자신이 그 열에 휘말리지 않도록 여러 밑작업이 필요하기 때문이다.\n\n물론 무작정 불을 지르는 무기나. 불이 잘 붙지 않는 원단 같은 건 쉽게 구할 수 있다. 하지만 사용자가 원하는 순간에, 원하는 만큼의 열을 섬세하게 가하는 무기와 열 자체를 막아주는 원단을 얻기 위해서는 보통 큰 비용을 치러야 하고, 그 사용법을 몸에 익히기 위한 노력도 게을리해선 안 된다.\n\n만약 그렇게 비용과 시간을 투자했다면, 그만큼 당신을 부르는 일거리가 많아질 것이다.
   źródło: Passives.json :: dataList[id=1021602].flavor
   limit: do 1240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If you have made up your mind to use Workshop gears that utilize heat, then you had best be prepared to pay a slew of hidden costs. Unlike conventional weapons, whose variables are in the more obviously observable territory, such as sharpness and durability, weapons that radiate heat require all manner of groundwork to ensure that the wielder is not consumed by that very heat. And that requires money.\n\nIt is, of course, a simple enough thing to procure weapons that set things ablaze outright or fabrics that do not catch fire easily. But to obtain a weapon whose heat output can be fine-tuned and controlled at any given moment according to the wielder's every need, or outlier fabrics that ward off heat <i>completely</i>—such exceptional gear costs not only a fortune but also the wielder's constant training to be as exceptional in handling them.\n\nNaturally, if you have invested that much money and time, the returns will come in the form of many more contracts requiring your services.
   PL: Jeśli zdecydujesz się sięgnąć po warsztatowy sprzęt operujący żarem, przygotuj się też na to, że wydasz więcej. Zwykłej broni wystarczy być ostrzejszą i wytrzymalszą, lecz ta, która zionie gorącem, wymaga wielu zabiegów, by nie pochłonął ono samego właściciela.\n\nOczywiście o broń, która po prostu podpala wszystko jak leci, czy o tkaninę, która niechętnie się zajmuje, nietrudno. Ale za oręż dawkujący żar z wyczuciem, w chwili i w ilości, jakiej życzy sobie użytkownik, oraz za materiał, który samo gorąco zatrzymuje, zwykle trzeba słono zapłacić. A i nauki, by wejść z nimi w jedno, nie wolno zaniedbywać.\n\nJeśli jednak zainwestujesz pieniądze i czas, zleceń, do których będą cię wzywać, przybędzie w tej samej mierze.
319. [Pasywka bojowa (od ulepszenia 1) — nazwa] 선배
   źródło: Passives.json :: dataList[id=1021603].name
   limit: do 40 znaków
   EN: Seonbae
   PL: Senior
320. [Pasywka bojowa (od ulepszenia 1) — opis] 새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 다음 효과 발동\n- 새벽 사무소[TabExplain] 해결사 싱클레어가 [DawnFaust] 얻음\n- 새벽 사무소[TabExplain] 해결사 파우스트가 사망한 상태면, 턴 시작 시 새벽 사무소[TabExplain] 해결사 싱클레어가 보유한 [DawnFaust]가 [DawnFaustDying]로 변경됨
   źródło: Passives.json :: dataList[id=1021603].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [DawnFaust], [DawnFaustDying]
   znaczenie tagów: [DawnFaust] = 정오 / High Noon; [DawnFaustDying] = 고독한 정오 / Loneliness at High Noon
   EN: If Dawn Office[TabExplain] Fixer Sinclair is on the field, activate the following effects:\n- Dawn Office[TabExplain] Fixer Sinclair gains [DawnFaust]\n- Turn Start: If Dawn Office[TabExplain] Fixer Faust is defeated, convert [DawnFaust] on Dawn Office[TabExplain] Fixer Sinclair into [DawnFaustDying]
   PL: Jeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki, działa, co następuje\n- Sinclair, Fikser Biura Jutrzenka[TabExplain], zyskuje: [DawnFaust]\n- Jeśli Faust, Fikserka Biura Jutrzenka[TabExplain], nie żyje, na początku tury [DawnFaust] u Sinclaira, Fiksera Biura Jutrzenka[TabExplain], przechodzi w nowy efekt: [DawnFaustDying]
321. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — nazwa] 포이어팔터[스티그마 공방]
   źródło: Passives.json :: dataList[id=1021601].name
   limit: do 50 znaków
   EN: Feuerfalter [Stigma Workshop]
   PL: Feuerfalter [Warsztat Stigma]
322. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — opis] 자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시,\n새벽 사무소[TabExplain] 해결사 파우스트가 ‘연계’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 대표 그레고르의 ‘새벽을 가르는 검’, ‘새벽녘’ 또는\n새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면,\n새벽 사무소[TabExplain] 해결사 파우스트가 사용하는 기본 스킬의 재사용 코인 적중 시\n대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1021601].desc
   limit: do 1220 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Fixer Faust uses the "Seconded Offensive" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Seconded Offensive" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Seconded Offensive" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Rep Gregor's "Dawnsplitter" and "Crack of Dawn"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Reused Coins of Dawn Office[TabExplain] Fixer Faust's Base Skills, deal additional Wrath damage equal to [Combustion] on targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Gdy inna Tożsamość Biura Jutrzenka[TabExplain] spełni poniższy warunek,\nFaust, Fikserka Biura Jutrzenka[TabExplain], używa umiejętności ‘Wspólne natarcie’ (1 raz na turę na Tożsamość)\n- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa go na ten cel\n(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)\n- Po ataku umiejętnością ‘Ostrze rozcinające świt’ lub ‘Brzask’ Gregora, szefa Biura Jutrzenka[TabExplain], albo\n‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka[TabExplain], używa go na trafionego wroga (najpierw przełamane cele)\n\nJeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki,\nprzy trafieniu monetą ponownego użycia podstawowej umiejętności Faust, Fikserki Biura Jutrzenka[TabExplain],\nzadaje dodatkowe obrażenia od Gniewu równe mocy efektu [Combustion] wroga (maks. 10, maks. 20 na turę)\n- Liczy się to jako aktywacja efektu [Combustion]
323. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — podsumowanie] 추가 공격 발동\n재사용 코인 적중 시 화상 위력에 비례하여 분노 피해 입힘
   źródło: Passives.json :: dataList[id=1021601].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Activate additional attack\nOn Hit using Reused Coins, deal Wrath damage based on Burn Potency
   PL: Dodatkowy atak\nTrafienie ponownie użytą monetą: obrażenia od Gniewu proporcjonalne do mocy Oparzenia
324. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — tekst klimatyczny] 캐리어 또는 악기 케이스와 같이 생긴 이 무기를 쓰는 이유는 명확하다. 첫 번째는 일상에 녹아들기 위함이다. 전투에서 활용하기 어렵고 복잡한 유형의 무기는 오히려 그 비효율성 때문에 무기로 인식되지 않을 확률이 높다.\n두 번째는 캐리어의 모양, 그 자체로 인해 생기는 수납력이다. 그렇기에 무언가를 담는 형태의 무기는 제뱌찌 협회에서 적극적으로 사용한다.\n\n다만, 이러한 장점과 별개로 공방 장비를 쓰는 이들 사이에서 평가는 좋지 않다. 이 무기를 다루기 위해 투자한 시간을 다른 무기에 쏟았다면, 더 강해졌을 것이라거나, 겉멋이나 든 요즘 해결사들이 쓰는 장비라는 말을 종종 들을 수 있다.\n\n이러한 까다로운 장비를 들고 있는 사람을 만났을 때, 그 사람이 고등급 해결사, 혹은 직책 높은 조직원이라는 것은… 역설적이게도 다른 의미를 가진다. 그렇기에 공방에서 이 장비의 명칭은 캐리어가 아닌 관, 코핀으로 불리고 있다. 그리고 관에는 으레 나비가 따라붙는다.
   źródło: Passives.json :: dataList[id=1021601].flavor
   limit: do 1730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The appeal of a weapon shaped like a suitcase or a musical instrument case is clear enough.\n\nFirst, the user may blend into the cover of daily life without raising alarm. Though arms of this sort are unwieldy and complicated to make use of in battle, that perceived shortcoming makes them less likely to be recognized as tools of killing.\n\nSecondly, weapons fashioned into the form of a case afford storage capacity. Container-shaped arms, for example, are actively used by the Fixers of the Devyat' Association.\n\nSuch convenience, however, does not automatically win favors from those who elect Workshop gear as their weapon of choice. The common opinion is that anyone who invests so much time in mastering this sort of weaponry would be better served by training with something else—in fact, the user would often hear snide remarks from other combatants, ranging from "Fixers these days" to "showy and pretentious."\n\nBut should one let this reputation for impracticality drop one's guard when facing an opponent armed with such a finicky piece of equipment, especially if they happen to be a high-ranking Fixer or a Syndicate officer, one will find that the laughable "containers" or "cases" carry quite a different weight—a weight grave enough for any Workshop worth its name to call them "coffins." And coffins, as a matter of fact, have a way of inviting butterflies.
   PL: Powód, dla którego sięga się po broń przypominającą walizkę albo futerał na instrument, jest jasny. Po pierwsze: ma wtopić się w codzienność. Broń nieporęczna i skomplikowana w walce właśnie przez tę nieporadność rzadko bywa brana za broń.\nPo drugie: pojemność, którą daje sam kształt walizki. Dlatego oręż w postaci pojemnika chętnie wykorzystuje Stowarzyszenie Devyat'.\n\nMimo tych zalet wśród użytkowników sprzętu z warsztatów nie cieszy się on dobrą opinią. Nieraz można usłyszeć, że kto poświęcił czas na jej opanowanie, byłby silniejszy, gdyby przelał go w inną broń, albo że to sprzęt dzisiejszych Fikserów, którym w głowie tylko szyk.\n\nLecz gdy spotkasz kogoś z tak kłopotliwym ekwipunkiem, a okaże się, że to Fikser wysokiej rangi albo wysoko postawiony członek organizacji… wtedy, paradoksalnie, nabiera to innego znaczenia. Dlatego w warsztacie tego sprzętu nie nazywa się walizką, lecz trumną, coffin. A za trumną, jak to zwykle bywa, ciągną motyle.
325. [Pasywka bojowa (od ulepszenia 3, posiadane 3× Wrath) — nazwa] 포이어팔터[스티그마 공방]
   źródło: Passives.json :: dataList[id=1021611].name
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Pasywka bojowa (od ulepszenia 3, posiadane 3× Wrath) — opis] <style="highlight">자신에게 [Firstlight]이 있을 때 전투 시작 시 (수치 x 3)만큼 [StigmaWorkshopCelloCaseOne] 얻음</style>\n\n자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시,\n새벽 사무소[TabExplain] 해결사 파우스트가 ‘연계’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 대표 그레고르의 ‘새벽을 가르는 검’, ‘새벽녘’ 또는\n새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면,\n새벽 사무소[TabExplain] 해결사 파우스트가 사용하는 기본 스킬의 재사용 코인 적중 시\n대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1021611].desc
   limit: do 1340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Firstlight], [StigmaWorkshopCelloCaseOne], [TabExplain], [Combustion]
   znaczenie tagów: [Firstlight] = 전투 감각 / Battle Instinct; [StigmaWorkshopCelloCaseOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [Combustion] = 화상 / Burn
   EN: <style="highlight">Combat Start: When this unit has [Firstlight], gain (Stack x 3) [StigmaWorkshopCelloCaseOne]</style>\n\nWhen other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Fixer Faust uses the "Seconded Offensive" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Seconded Offensive" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Seconded Offensive" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Rep Gregor's "Dawnsplitter" and "Crack of Dawn"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Reused Coins of Dawn Office[TabExplain] Fixer Faust's Base Skills, deal additional Wrath damage equal to [Combustion] on the targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: <style="highlight">Na początku walki, mając efekt [Firstlight], zyskuje: [StigmaWorkshopCelloCaseOne] (wartość x 3)</style>\n\nGdy Tożsamość z Biura Jutrzenka[TabExplain] (inna niż ta) spełni poniższe warunki,\nFaust, Fikserka Biura Jutrzenka[TabExplain], używa ‘Wspólnego natarcia’ (1 raz na turę dla każdej Tożsamości)\n- Po ataku umiejętnością bazową, jeśli trafiony wróg zostanie przełamany: używa na tym celu\n(nie aktywuje się, jeśli przełamanie trwało już przed atakiem tej umiejętności)\n- Po ataku ‘Ostrzem rozcinającym świt’ lub ‘Brzaskiem’ Gregora, szefa Biura Jutrzenka[TabExplain], albo\n‘Piętnem’ lub ‘Płonącym ciosem’ Sinclaira, Fiksera Biura Jutrzenka[TabExplain]: używa na trafionym wrogu (najpierw na przełamanym)\n\nJeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki,\ntrafienie ponownie użytą monetą umiejętności bazowej, której używa Faust, Fikserka Biura Jutrzenka[TabExplain],\nzadaje dodatkowo obrażenia od Gniewu równe mocy efektu [Combustion] wroga (maks. 10, maks. 20 na turę)\n- Liczy się to jako wywołanie efektu [Combustion]
327. [Pasywka bojowa (od ulepszenia 3, posiadane 3× Wrath) — podsumowanie] 전투 감각이 있으면, 불꽃나비의 관 얻음\n추가 공격 발동\n재사용 코인 적중 시 화상 위력에 비례하여 분노 피해 입힘
   źródło: Passives.json :: dataList[id=1021611].summary
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this unit has Battle Instinct, gain Fire Butterfly Coffin\nActivate additional attack\nOn Hit using Reused Coins, deal Wrath damage based on Burn Potency
   PL: Mając Zmysł Walki, zyskuje Trumnę Ognistych Motyli\nDodatkowy atak\nTrafienie ponownie użytą monetą: obrażenia od Gniewu proporcjonalne do mocy Oparzenia
328. [Pasywka bojowa (od ulepszenia 3, posiadane 3× Wrath) — tekst klimatyczny] 캐리어 또는 악기 케이스와 같이 생긴 이 무기를 쓰는 이유는 명확하다. 첫 번째는 일상에 녹아들기 위함이다. 전투에서 활용하기 어렵고 복잡한 유형의 무기는 오히려 그 비효율성 때문에 무기로 인식되지 않을 확률이 높다.\n두 번째는 캐리어의 모양, 그 자체로 인해 생기는 수납력이다. 그렇기에 무언가를 담는 형태의 무기는 제뱌찌 협회에서 적극적으로 사용한다.\n\n다만, 이러한 장점과 별개로 공방 장비를 쓰는 이들 사이에서 평가는 좋지 않다. 이 무기를 다루기 위해 투자한 시간을 다른 무기에 쏟았다면, 더 강해졌을 것이라거나, 겉멋이나 든 요즘 해결사들이 쓰는 장비라는 말을 종종 들을 수 있다.\n\n이러한 까다로운 장비를 들고 있는 사람을 만났을 때, 그 사람이 고등급 해결사, 혹은 직책 높은 조직원이라는 것은… 역설적이게도 다른 의미를 가진다. 그렇기에 공방에서 이 장비의 명칭은 캐리어가 아닌 관, 코핀으로 불리고 있다. 그리고 관에는 으레 나비가 따라붙는다.
   źródło: Passives.json :: dataList[id=1021611].flavor
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Lust) — nazwa] 고독한 해결사
   źródło: Passives.json :: dataList[id=1021621].name
   limit: do 40 znaków
   EN: The Lone Fixer
   PL: Samotny Fikser
330. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Lust) — opis] 전투 시작 시 생존한 인격이 대기 인원을 전부 포함하여 1명이면,\n해당 인격이 [AttackUp] 3, [DefenseUp] 3 얻음
   źródło: Passives.json :: dataList[id=1021621].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Combat Start: If there is only 1 surviving Identity, including Backup units, the said Identity gains 3 [AttackUp] and 3 [DefenseUp]
   PL: Jeśli na początku walki żyje 1 Tożsamość (wliczając wszystkie rezerwowe),\nzyskuje ona: [AttackUp] 3, [DefenseUp] 3
331. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Lust) — podsumowanie] 공격 레벨 증가 3, 방어 레벨 증가 3 얻음
   źródło: Passives.json :: dataList[id=1021621].summary
   limit: do 120 znaków
   EN: Gain 3 Offense Level Up and 3 Defense Level Up
   PL: Zyskuje: Wzrost Poziomu Ataku 3, Wzrost Poziomu Obrony 3
332. [Kwestia głosowa [get_10216_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=get_10216_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Kwestia głosowa [get_10216_1] (Identity Acquisition)] 검정색 바늘… 비정형적 문양. 역시, 파우스트의 예상대로 이번 사건의 배후는… 그자였던 것 같군요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=get_10216_1].dlg
   limit: do 210 znaków
   EN: Black needles. Symbols of an irregular, atypical pattern. Faust has surmised correctly. The architect of this incident... appears to have been that individual.
   PL: Czarne igły… nieregularny wzór. Zgodnie z przewidywaniami Faust za tą sprawą stał chyba… właśnie on.
334. [Kwestia głosowa [lobby_morning_10216_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_morning_10216_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [lobby_morning_10216_1] (Morning Greeting)] …이른 아침, 위장 활동을 깨우기 위해 따뜻한 차를 마시는 것은 건강상 권장되긴 합니다만… 콜록, 다른 것들도 즐겨보시는 건 어떨까요, 그레고르.\n…정 싫으시다면 환기라도 부탁드리겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_morning_10216_1].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Warm tea in the early morning is, from a medical perspective, recommended for the regulation of circadian rhythm and the stimulation of gastrointestinal tract reflexes.... *cough* However, may I recommend broadening your options to other forms of beverages, Herr Gregor?\n... If you are opposed to the idea, then please consider giving the room some much-needed ventilation, at the very least.
   PL: …Picie z samego rana ciepłej herbaty dla pobudzenia pracy żołądka jest wprawdzie zalecane ze względów zdrowotnych, ale… khe, khe, może spróbowałby pan czegoś innego, Gregor?\n…A jeśli pan stanowczo nie chce, to proszę przynajmniej przewietrzyć.
336. [Kwestia głosowa [lobby_noon_10216_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_noon_10216_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [lobby_noon_10216_1] (Afternoon Greeting)] 정오의 번화가에서 이런 식의 갑작스러운 폭발 공격… 현실성이 느껴지질 않는군요. 마치… 거대하게 부풀어 올랐던 풍선이 한 번에 터져버린 느낌… 사람이라는 풍선이 터지면서 수 천의 바늘을 흩뿌렸다. 그렇게… 이해해야 할 현상일까요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_noon_10216_1].dlg
   limit: do 580 znaków
   EN: A surprise explosion of such nature in the very center of downtown at high noon... This incident hardly seems to reflect the ordinary reality of urban violence. Balloons, swollen far past their elastic tension would allow, popped synchronically and without warning—except, they were actually people swelling up and scattering thousands of needles in every direction. If the phenomenon is to be put into words... perhaps that would be the closest approximation.
   PL: Taki nagły wybuchowy atak w samo południe, na ruchliwej ulicy… Trudno uwierzyć, że to dzieje się naprawdę. Jakby… olbrzymi, nadęty balon pękł za jednym razem… Pękł balon zwany człowiekiem i rozsiał tysiące igieł. Czy tak… należy rozumieć to zjawisko?
338. [Kwestia głosowa [lobby_night_10216_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_night_10216_1].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [lobby_night_10216_1] (Evening Greeting)] 아직 퇴근하지 않으셨나요, 그레고르. <color=#a1591e>오… 자네도 일이 남았나?</color> 아뇨. 벌써 끝내뒀습니다. 일이 남으셨다면 파우스트에게 맡기시죠. 어차피 오늘은 조금 늦게 들어갈 것 같군요. <color=#a1591e>고맙긴 한데… 왜 일부러 늦게까지 남는 건가?</color> 저 개인적으로… 알아볼 것이 남아서요. <color=#a1591e>뇌간집속 공명기… 어디서 구했는지 찾으려고?</color> …네.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=lobby_night_10216_1].dlg
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#a1591e>, </color>
   EN: You haven't clocked out yet, Herr Gregor? <color=#a1591e>Not yet... You staying to clear some backlog, too?</color> No. Though Faust has concluded all assigned tasks, she will not be calling it a day just yet—please feel free to share any remaining workload with Faust. <color=#a1591e>Thanks, really... But what's got you sticking around this late when you don't have to?</color> There is something... I would personally like to investigate. <color=#a1591e>Lemme guess... Brainstem Focus Resonator, is it? You're trying to trace where it came from.</color> ... Correct.
   PL: Jeszcze pan nie wyszedł z pracy, Gregor? <color=#a1591e>Och… ty też masz coś do zrobienia?</color> Nie. Już skończyłam. Jeśli coś panu zostało, proszę to zostawić Faust. I tak dziś zostanę chyba trochę dłużej. <color=#a1591e>Dzięki, ale… czemu specjalnie siedzisz do późna?</color> Mam… pewną prywatną sprawę do sprawdzenia. <color=#a1591e>Rezonator ogniskujący pnia mózgu… chcesz ustalić, skąd go wzięli?</color> …Tak.
340. [Kwestia głosowa [smalltalk_10216_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_1].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [smalltalk_10216_1] (Chatter #1)] 네. 믿기는 어렵지만… 마치 마법이 실존하기라도 하는 것만 같은 모습이군요. …아니, 파우스트가 아직 파악하지 못하고 있는 외곽 소재의 무언가… 일지도 모르죠. 관련해서는, 파우스트끼리 의논의 시간을 거칠 필요가 있을지도 모르겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_1].dlg
   limit: do 510 znaków
   EN: It strains the realm of believability... But this observation leads one to conjecture that "magic"—or what could crudely be described as such, at least—does exist... No, Faust would rather dignify the hypothesis that it involves something of Outskirts origin that has not yet been cataloged by Faust... for lack of a better explanation. Perhaps this matter calls Faust to confer with the other Fausts.
   PL: Tak. Trudno w to uwierzyć, ale… wygląda to tak, jakby magia naprawdę istniała. …Albo może to coś z Peryferiów, czego Faust jeszcze nie rozpoznała. W tej sprawie Faust być może będą musiały wspólnie się naradzić.
342. [Kwestia głosowa [smalltalk_10216_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_2].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [smalltalk_10216_2] (Chatter #2)] 벽에 꽂힌 바늘이 건물의 벽체를 녹이는 것도, 물론 주요한 문제입니다만… 이 바늘의 연쇄성이 더 문제인 것 같군요.\n주변을 걷고 있던 일반 주민들이 바늘에 찔리는 것만으로 재폭발을 일으키니.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_2].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While it is undeniably problematic that embedded needles can dissolve the structural body of buildings... More hazardous would be the chain reaction they cause: civilians and passersby explode simply by being struck by those needles.
   PL: To, że igły wbite w ścianę topią mury budynku, to oczywiście poważny problem, ale… większym problemem jest chyba ich łańcuchowe działanie.\nWystarczy, że igła ukłuje zwykłych mieszkańców spacerujących w pobliżu, a dochodzi do kolejnego wybuchu.
344. [Kwestia głosowa [smalltalk_10216_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_3].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [smalltalk_10216_3] (Chatter #3)] 이런 단순 반복 업무를 파우스트에게 맡기는 것은 커다란 능력적 손실을 야기합니다. 싱클레어, 당신의 쌍화차 제조 능력은 확실히 훌륭하지만… 당신이 그런 것만 하려고 해결사가 된 것은 아닐테니까요. 이 업무를 봐두도록 하시죠.\n<color=#a1591e>자네가 하기 귀찮아서가 아니고?</color> …실없는 소리는 그의 성장에 도움이 되지 않습니다. 그레고르.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_3].dlg
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#a1591e>, </color>, \n
   EN: Entrusting this sort of rote drudgery to Faust is no less than a tremendous waste of her operational capacity. Sinclair, you certainly possess a remarkable ability in brewing ssanghwa-cha, but I trust that you did not register as a Fixer to be this Office's resident Grade 5 Tea-brewer. Please take over this task instead.\n<color=#a1591e>You sure you're not just shirking your duties and offloading your work on him?</color>\n... Please stop with the absurd jokes, Herr Gregor. It does not contribute in any shape or form to Sinclair's progress as a Fixer.
   PL: Powierzanie Faust tak prostej, powtarzalnej pracy oznacza wielką stratę jej możliwości. Sinclair, pańska umiejętność parzenia ziołowej herbaty jest bez wątpienia znakomita, ale… nie po to chyba został pan Fikserem. Proszę zająć się tym zadaniem.\n<color=#a1591e>A nie dlatego, że tobie się nie chce?</color> …Niepoważne uwagi nie pomogą mu się rozwijać, Gregor.
346. [Kwestia głosowa [smalltalk_10216_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_4].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [smalltalk_10216_4] (Post-Uptie Chat 1)] 어제의 약속… 파우스트는 알고 있습니다. 천의 바늘 사건 외에도, 도시에서 일어난 일련의 사건엔 당신이 배후로 있다는 것을.\n소문으로 떠도는 당신의 계약. 그것에 대한 실마리만 잡는다면…
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_4].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yesterday's Promise... Faust knows that you are the mastermind behind not only the Thousand Needles, but also the series of incidents that have occurred throughout the City of late.\nAll that's left is to gather a threadable clue on the rumored "contract" of which you are the point of origin...
   PL: Wczorajsza Obietnico… Faust wie. Że oprócz sprawy Tysiąca Igieł stoisz także za całą serią zdarzeń w Mieście.\nTwój kontrakt, o którym krążą pogłoski. Gdyby tylko uchwycić jakąś nić…
348. [Kwestia głosowa [smalltalk_10216_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_5].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [smalltalk_10216_5] (Post-Uptie Chat 2)] 파우스트가 알고자 하는 진실에 도달하려면… 우선 이 사무소 월세부터 해결해두는 편이 낫겠죠.\n이 도서관 의뢰만 해결해두면 둥지의 천문학적인 임대료도 3개월은 끄떡없다고 했으니, 저들을 상대하고 천천히 알아보죠. 그 악마의 실체를.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=smalltalk_10216_5].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If Faust is to arrive at the truth she seeks... Settling this Office's monthly rent should be the priority.\nWith our Office located in a Nest, the rent payable is astronomical... But Herr Gregor said that resolving this contract on the "Library" will keep us afloat for at least 3 months. Let us deal with these Librarians first and slowly pace the investigation into the true nature of the demon.
   PL: Żeby dotrzeć do prawdy, którą Faust chce poznać… lepiej najpierw uporać się z czynszem za to biuro.\nPodobno samo to zlecenie w Bibliotece wystarczy, by przez trzy miesiące spokojnie opłacać astronomiczny czynsz w Gnieździe, więc rozprawmy się z nimi, a potem spokojnie poszukajmy. Prawdziwego oblicza tego demona.
350. [Kwestia głosowa [neglect_10216_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=neglect_10216_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Kwestia głosowa [neglect_10216_1] (Idle)] 이 틈에 사무소 지출정산이라도 해둬야겠군요. 싱클레어, 저는 밀크티로.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=neglect_10216_1].dlg
   limit: do 170 znaków
   EN: There is sufficient time to spare. I will finalize our expense calculations in the meantime. Sinclair? Milk tea for me, please.
   PL: Skorzystam z okazji i rozliczę wydatki biura. Sinclair, dla mnie herbata z mlekiem.
352. [Kwestia głosowa [gacksung_10216_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=gacksung_10216_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Kwestia głosowa [gacksung_10216_1] (Uptying)] 말을 길게 끌 것 없겠군요. 그레고르, 싱클레어. 바로… 시작하죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=gacksung_10216_1].dlg
   limit: do 130 znaków
   EN: Let us cut the conversation short, shall we? Herr Gregor, Sinclair... Let us proceed at once.
   PL: Nie ma co przeciągać. Gregor, Sinclair. Zaczynajmy… od razu.
354. [Kwestia głosowa [formation_10216_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=formation_10216_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Kwestia głosowa [formation_10216_1] (Deployment)] 저희 사무소 단독 의뢰인가요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=formation_10216_1].dlg
   limit: do 120 znaków
   EN: Has this request been assigned exclusively to our Office?
   PL: Zlecenie tylko dla naszego biura?
356. [Kwestia głosowa [battleentry_10216_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battleentry_10216_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Kwestia głosowa [battleentry_10216_1] (Stage Entry)] 공세가 시작되기 전에, 파우스트가 나서겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battleentry_10216_1].dlg
   limit: do 120 znaków
   EN: Faust shall launch a preemptive strike before the opponents begin their offensive.
   PL: Zanim zacznie się natarcie, Faust wysunie się naprzód.
358. [Kwestia głosowa [battle_select_10216_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_select_10216_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Kwestia głosowa [battle_select_10216_1] (Viewed in Battle)] 이곳은 위험하니, 무리하지 말고 뒤에서 보조만 해도 괜찮습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_select_10216_1].dlg
   limit: do 150 znaków
   EN: This place offers many hazards. There is no need to overdo it—please stay behind and focus on providing support.
   PL: Tu jest niebezpiecznie, więc proszę się nie forsować. Wystarczy wspierać z tyłu.
360. [Kwestia głosowa [battle_endcommand_10216_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_endcommand_10216_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Kwestia głosowa [battle_endcommand_10216_1] (Commencing Attack)] 칼날 사출.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_endcommand_10216_1].dlg
   limit: do 120 znaków
   EN: Ejecting blades.
   PL: Wyrzut ostrzy.
362. [Kwestia głosowa [battle_enemy_break_10216_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_enemy_break_10216_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Kwestia głosowa [battle_enemy_break_10216_1] (Enemy Stagger)] 나쁘진 않았습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_enemy_break_10216_1].dlg
   limit: do 120 znaków
   EN: Not a bad attempt.
   PL: Nie było najgorzej.
364. [Kwestia głosowa [battle_break_10216_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_break_10216_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Kwestia głosowa [battle_break_10216_1] (Staggered)] 읏…
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_break_10216_1].dlg
   limit: do 120 znaków
   EN: Hngh...
   PL: Ugh…
366. [Kwestia głosowa [battle_kill_10216_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_kill_10216_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Kwestia głosowa [battle_kill_10216_1] (Enemy Killed)] 실력을 잘 이용하지 못하셨을 뿐.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_kill_10216_1].dlg
   limit: do 120 znaków
   EN: Suffice it to say that you could not capitalize on your skills.
   PL: Po prostu nie umiał pan dobrze wykorzystać swoich umiejętności.
368. [Kwestia głosowa [battle_dead_10216_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_dead_10216_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Kwestia głosowa [battle_dead_10216_1] (Death)] 파우스트가… 아니, 저의… 부족이 원인이겠죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_dead_10216_1].dlg
   limit: do 120 znaków
   EN: The fault lies... in Faust's—no, my ineptitude...
   PL: Przyczyną jest zapewne niedostatek… Faust… nie, mój.
370. [Kwestia głosowa [choice_success_p_10216_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=choice_success_p_10216_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Kwestia głosowa [choice_success_p_10216_2] (Check Passed)] 가끔, 파우스트만 사무소를 먹여 살리고 있는 것 같기도 합니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=choice_success_p_10216_2].dlg
   limit: do 120 znaków
   EN: At times, it feels as though Faust is the only working member who sustains this Office.
   PL: Czasem odnoszę wrażenie, że tylko Faust utrzymuje to biuro.
372. [Kwestia głosowa [choice_fail_n_10216_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=choice_fail_n_10216_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Kwestia głosowa [choice_fail_n_10216_1] (Check Failed)] 매번 저만 책임졌으니, 이번엔 부탁하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=choice_fail_n_10216_1].dlg
   limit: do 120 znaków
   EN: Every responsibility has been mine thus far. I would like to entrust this one to you.
   PL: Za każdym razem tylko ja brałam odpowiedzialność, więc tym razem proszę was.
374. [Kwestia głosowa [battle_clear_10216_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_clear_10216_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Kwestia głosowa [battle_clear_10216_1] (Victory Cry)] 저희 사무소 수준이라면 해결할 수 있었을… 별 것 아닌 의뢰였을텐데… 후, 의뢰의 일부를 달성할 수라도 있었으니 만족해야겠죠.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_clear_10216_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This should have been a trivial enough request... for an Office of our level to handle.\n*sigh* In any case, we did manage to accomplish at least some part of the objective. Limited satisfaction would be permissible.
   PL: Na poziomie naszego biura… to powinno być błahe zlecenie…\nUff, trzeba się zadowolić tym, że udało się wykonać choć część.
376. [Kwestia głosowa [battle_clear_ex_10216_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_clear_ex_10216_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Kwestia głosowa [battle_clear_ex_10216_1] (Extra Conditions Fulfilled)] 순조롭게 끝났군요. 꽤 고생할 것이라고 생각했습니다만… 여러분들이 파우스트가 생각했던 것보다 유능했던 덕도 있겠군요.\n츠바이의 책도 이번에 회수하도록 할까요.
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_clear_ex_10216_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This ended smoothly, without overstrenuous complications initially anticipated... An outcome that may be attributed to your competence that Faust had possibly underestimated.\nLet us utilize this opportunity and retrieve the Book of Zwei Association per the request.
   PL: Poszło gładko. Spodziewałam się, że będzie sporo kłopotu, ale… pewnie to także zasługa tego, że okazaliście się bardziej kompetentni, niż Faust sądziła.\nMoże przy okazji odzyskamy też księgę Zwei.
378. [Kwestia głosowa [battle_defeat_10216_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_defeat_10216_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Kwestia głosowa [battle_defeat_10216_1] (Defeat Wail)] 홈 파티는… 못 하게 되겠군요, 그레고르. 싱클레어는… 잘 빠져 나갔을지…
   źródło: PersonalityVoiceDlg/Voice_Faust_Dawn_10216.json :: dataList[id=battle_defeat_10216_1].dlg
   limit: do 150 znaków
   EN: The house party... will have to be canceled, Herr Gregor. Sinclair... I wonder if he has made his escape unharmed...
   PL: Z przyjęcia w domu… nic chyba nie będzie, Gregor. Czy Sinclairowi… udało się wydostać…

## [?] Early Elephants Class Captain — Faust — 코끼리반 반장
- ID Tożsamości: `400026` (plik: `Personalities-x1p1c1.json`)

380. [Karta Tożsamości — tytuł] 코끼리반 반장
   źródło: Personalities-x1p1c1.json :: dataList[id=400026].title
   limit: do 50 znaków
   EN: Early Elephants Class Captain
   PL: Starosta grupy Słoników
381. [Karta Tożsamości — nazwa] 파우스트
   źródło: Personalities-x1p1c1.json :: dataList[id=400026].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Karta Tożsamości — nazwa z tytułem] 파우스트
   źródło: Personalities-x1p1c1.json :: dataList[id=400026].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Karta Tożsamości — opis] 파우스트의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400026].desc
   limit: do 120 znaków
   EN: Faust's ??? Identity
   PL: Tożsamość nr ???: Faust

## Kwestie testów Anomalii — Faust: AbDlg_Faust
- plik gry: `AbDlg_Faust.json`

384. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 당신이 합리적인 사람이라면, 제가 가는게 맞겠네요.
   źródło: AbDlg_Faust.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: The rational choice would be to allow me to handle this.
   PL: Jeśli jest pan człowiekiem rozsądnym, pośle pan mnie.
385. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 비교적 쉬울 임무라곤 판단되네요.
   źródło: AbDlg_Faust.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: My analysis does tell me that this task will be relatively easy.
   PL: Oceniam to zadanie jako stosunkowo łatwe.
386. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 장담은 못해요. 우주의 섭리에 따르죠.
   źródło: AbDlg_Faust.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: I can’t guarantee the results. It will be up to the chaos of the universe.
   PL: Niczego nie gwarantuję. Zdajmy się na prawa wszechświata.
387. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 저라면 다른 자를 보내겠어요.
   źródło: AbDlg_Faust.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: If I were you, I would assign someone else to this task.
   PL: Na pana miejscu posłałabym kogoś innego.
388. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 당신을 관리자 직책에 앉힌 걸 후회하게 만들 선택이에요.
   źródło: AbDlg_Faust.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: This choice would make the decision to place you as our manager a regrettable one.
   PL: Taki wybór każe żałować, że powierzono panu stanowisko Kierownika.
389. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 성공에 연연해 하지 마세요.
   źródło: AbDlg_Faust.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: Try not to cling to this success.
   PL: Proszę nie przywiązywać się do sukcesu.
390. [Test Anomalii — W 파우스트 (W. Faust) — kwestia] 실패에 연연해 하지 마세요.
   źródło: AbDlg_Faust.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Try not to dwell on this failure.
   PL: Proszę nie rozpamiętywać porażki.
391. [Test Anomalii — 파우스트 (Faust) — kwestia] 당신이 합리적인 사람이라면, 제가 가는게 맞겠네요.
   źródło: AbDlg_Faust.json :: dataList[id=36].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Test Anomalii — 파우스트 (Faust) — kwestia] 비교적 쉬울 임무라곤 판단되네요.
   źródło: AbDlg_Faust.json :: dataList[id=37].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Test Anomalii — 파우스트 (Faust) — kwestia] 장담은 못해요. 우주의 섭리에 따르죠.
   źródło: AbDlg_Faust.json :: dataList[id=38].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Test Anomalii — 파우스트 (Faust) — kwestia] 저라면 다른 자를 보내겠어요.
   źródło: AbDlg_Faust.json :: dataList[id=39].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Test Anomalii — 파우스트 (Faust) — kwestia] 당신을 관리자 직책에 앉힌 걸 후회하게 만들 선택이에요.
   źródło: AbDlg_Faust.json :: dataList[id=40].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Test Anomalii — 파우스트 (Faust) — kwestia] 성공에 연연해 하지 마세요.
   źródło: AbDlg_Faust.json :: dataList[id=41].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Test Anomalii — 파우스트 (Faust) — kwestia] 실패에 연연해 하지 마세요.
   źródło: AbDlg_Faust.json :: dataList[id=42].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
