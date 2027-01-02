# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część k) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [bossraid] Umiejętności wrogów / Anomalii — Skills_Abnormality-BossRaid
- grupa rozdziału/trybu: `bossraid` · plik: `Skills_Abnormality-BossRaid.json`

1. [Umiejętność wroga [500101] (ulepszenie 1) — nazwa] 주먹질
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500101].levelList[level=1].name
   limit: do 40 znaków
   EN: Punching
   PL: Okładanie Pięściami
2. [Umiejętność wroga [500101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
3. [Umiejętność wroga [500101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Umiejętność wroga [500101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 3
5. [Umiejętność wroga [500102] (ulepszenie 1) — nazwa] 발길질
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500102].levelList[level=1].name
   limit: do 40 znaków
   EN: Kicking
   PL: Kopniaki
6. [Umiejętność wroga [500102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
7. [Umiejętność wroga [500102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Umiejętność wroga [500102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
9. [Umiejętność wroga [500103] (ulepszenie 1) — nazwa] 되갚기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500103].levelList[level=1].name
   limit: do 40 znaków
   EN: Payback
   PL: Odpłata
10. [Umiejętność wroga [500103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 5 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 5 SP
   PL: [OnSucceedAttack] Poczytalność celu -5
11. [Umiejętność wroga [500104] (ulepszenie 1) — nazwa] 뒤통수 조심!
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500104].levelList[level=1].name
   limit: do 40 znaków
   EN: Watch Your Back!
   PL: Uważaj na plecy!
12. [Umiejętność wroga [500104] (ulepszenie 1) — opis] 대상의 정신력이 0 미만인 경우, 코인 위력 +3
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500104].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has less than 0 SP, Coin Power +3
   PL: Jeśli Poczytalność celu jest poniżej 0: moc monety +3
13. [Umiejętność wroga [500104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 10 회복
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 SP on self
   PL: [OnSucceedAttack] Odzyskuje 10 pkt Poczytalności
14. [Umiejętność wroga [500104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2, [Reduction] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 2 [Binding] and 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2, [Reduction] 2
15. [Umiejętność wroga [500104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 20 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 20 SP
   PL: [OnSucceedAttack] Poczytalność celu -20
16. [Umiejętność wroga [500105] (ulepszenie 1) — nazwa] 다들 집합
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500105].levelList[level=1].name
   limit: do 40 znaków
   EN: Assemble
   PL: Wszyscy na Zbiórkę
17. [Umiejętność wroga [500105] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 아군 2명 소환
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Summon 2 allies next turn
   PL: [StartBattle] W następnej turze przywołuje 2 sojuszników
18. [Umiejętność wroga [500106] (ulepszenie 1) — nazwa] 내 몸에 새겨봐라
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500106].levelList[level=1].name
   limit: do 40 znaków
   EN: Make this Memorable
   PL: Spróbuj Coś na Mnie Wyryć
19. [Umiejętność wroga [500107] (ulepszenie 1) — nazwa] 내 헤어쿠포오오오온!!!
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].name
   limit: do 40 znaków
   EN: MY HAIR COUPOOOOOOOOOOONS!!!
   PL: MOJE KUPONY DO FRYZJEEERA!!!
20. [Umiejętność wroga [500107] (ulepszenie 1) — opis] [DefeatDuel] 최종 피해량이 30%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -30% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia końcowe -30%, a obrażenia tej umiejętności nie przełamują celu
21. [Umiejętność wroga [500107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 30
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia przełamania: 30
22. [Umiejętność wroga [500107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
23. [Umiejętność wroga [500107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 5 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] Reduce [RicardoBookRaid] on target by 5
   PL: [OnSucceedAttack] [RicardoBookRaid] celu -5
24. [Umiejętność wroga [500108] (ulepszenie 1) — nazwa] 고통 새기기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].name
   limit: do 40 znaków
   EN: Promised Suffering
   PL: Wyryte Cierpienie
25. [Umiejętność wroga [500108] (ulepszenie 1) — opis] [RicardoBookRaid]의 수치가 가장 높은 대상을 우선 지정\n[WhenUse] 대상의 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 3 이상이면,</u></b></mark></color>\n이 스킬의 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RicardoBookRaid], [WhenUse], [SuperCoin]
   znaczenie tagów: [RicardoBookRaid] = 장부에 적힘 / Written in the Book; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Prioritizes targets that have the highest [RicardoBookRaid] Stack\n[WhenUse] If target has <color=#ff6000><mark=#ff000040><b><u>3+ [RicardoBookRaid],</u></b></mark></color> convert all Coins on this Skill to [SuperCoin]s
   PL: Atakuje najpierw cel z najwyższą wartością efektu [RicardoBookRaid]\n[WhenUse] Jeśli <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid] celu wynosi co najmniej 3,</u></b></mark></color>\nwszystkie monety tej umiejętności to monety typu: [SuperCoin]
26. [Umiejętność wroga [500108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] this turn and next turn
   PL: [OnSucceedAttack] Nakłada w tej i następnej turze: [Vulnerable] 1
27. [Umiejętność wroga [500108] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Umiejętność wroga [500108] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] (대상이 보유한 [RicardoBookRaid] x 3)만큼 타격 추가 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] Inflict ([RicardoBookRaid] on target x 3) Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: ([RicardoBookRaid] celu x 3)
29. [Umiejętność wroga [500108] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 3 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500108].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] Reduce [RicardoBookRaid] on target by 3
   PL: [OnSucceedAttack] [RicardoBookRaid] celu -3
30. [Umiejętność wroga [500109] (ulepszenie 1) — nazwa] 장난이 길었군
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500109].levelList[level=1].name
   limit: do 40 znaków
   EN: Enough Games
   PL: Dość Tych Zabaw
31. [Umiejętność wroga [500109] (ulepszenie 1) — opis] [StartBattle] 정신력 20 회복\n[EndBattle] 다음 턴에 [Enhancement] 5 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500109].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [EndBattle], [Enhancement]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [StartBattle] Heal 20 SP\n[EndBattle] Gain 5 [Enhancement] next turn
   PL: [StartBattle] Odzyskuje 20 pkt Poczytalności\n[EndBattle] Zyskuje na następną turę: [Enhancement] 5
32. [Umiejętność wroga [500110] (ulepszenie 1) — nazwa] 전원, 처형이다!!!
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500110].levelList[level=1].name
   limit: do 50 znaków
   EN: COMPLETE AND TOTAL EXTERMINATION!!!
   PL: WSZYSCY ZOSTANIECIE STRACENI!!!
33. [Umiejętność wroga [500110] (ulepszenie 1) — opis] [DefeatDuel] 최종 피해량이 30%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500110].levelList[level=1].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [500110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
35. [Umiejętność wroga [500110] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [RicardoBookRaid] 1당 최대 체력의 3% 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500110].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [UnBrokenCoinOnSucceedAttack] Deal damage equal to 3% of target's max HP for every [RicardoBookRaid] on target
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia równe 3% maks. HP celu za każdy punkt efektu [RicardoBookRaid] celu
36. [Umiejętność wroga [500110] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 10 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500110].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] Reduce [RicardoBookRaid] on target by 10
   PL: [OnSucceedAttack] [RicardoBookRaid] celu -10
37. [Umiejętność wroga [500111] (ulepszenie 1) — nazwa] 우리 식구들이었군
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500111].levelList[level=1].name
   limit: do 40 znaków
   EN: Ah, You Were One of the Fam
   PL: A, to ktoś z rodziny
38. [Umiejętność wroga [500111] (ulepszenie 1) — opis] [StartBattle] 모든 중지 소속 유닛의 정신력 10 회복
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500111].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All of The Middle-faction units heal 10 SP
   PL: [StartBattle] Wszystkie jednostki Środkowego Palca odzyskują po 10 pkt Poczytalności
39. [Umiejętność wroga [500112] (ulepszenie 1) — nazwa] 날 속인거냐!!!
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500112].levelList[level=1].name
   limit: do 40 znaków
   EN: TRICKED ME, DID YOU??!!
   PL: Oszukałeś mnie?!!!
40. [Umiejętność wroga [500112] (ulepszenie 1) — opis] [StartBattle] 정신력 20 감소\n[StartBattle] [AttackUp] 6 얻음\n[StartBattle] [Vulnerable] 4 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500112].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [Vulnerable]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Vulnerable] = 취약 / Fragile
   EN: [StartBattle] Lose 20 SP\n[StartBattle] Gain 6 [AttackUp]\n[StartBattle] Gain 4 [Vulnerable]
   PL: [StartBattle] Traci 20 pkt Poczytalności\n[StartBattle] Zyskuje: [AttackUp] 6\n[StartBattle] Zyskuje: [Vulnerable] 4
41. [Umiejętność wroga [500112] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500112].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność wroga [500113] (ulepszenie 1) — nazwa] 원한 곱씹기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500113].levelList[level=1].name
   limit: do 40 znaków
   EN: Swear Vengeance
   PL: Przeżuwanie Urazy
43. [Umiejętność wroga [500113] (ulepszenie 1) — opis] [EndBattle] 다음 턴에 [AttackUp] 3 얻음\n- 이 스킬을 사용하는 슬롯을 <color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 지정한 공격 스킬이 있으면,</u></b></mark></color>\n이 효과로 얻는 [AttackUp] 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500113].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [EndBattle], [AttackUp]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [EndBattle] Gain 3 [AttackUp] next turn\n- If the Slot using this Skill <color=#ff6000><mark=#ff000040><b><u>is a main target of an Attack Skill</u></b></mark></color>, gain 1 less [AttackUp] Stack from this effect
   PL: [EndBattle] Zyskuje na następną turę: [AttackUp] 3\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>jakaś umiejętność ataku ma za główny cel slot używający tej umiejętności,</u></b></mark></color>\n[AttackUp] z tego efektu -1
44. [Umiejętność wroga [500114] (ulepszenie 1) — nazwa] 즉결 처형이다!
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500114].levelList[level=1].name
   limit: do 70 znaków
   EN: IMMEDIATE, COMPLETE, AND TOTAL EXTERMINATION!
   PL: Doraźna egzekucja!
45. [Umiejętność wroga [500114] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 1당 최대 체력의 1% 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500114].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] Deal damage equal to 1% of target's max HP for every [RicardoBookRaid] on target
   PL: [OnSucceedAttack] Obrażenia równe 1% maks. HP celu za każdy punkt efektu [RicardoBookRaid] celu
46. [Umiejętność wroga [500114] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 1당 최대 체력의 1% 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500114].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [500114] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [RicardoBookRaid] 1당 최대 체력의 1% 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500114].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność wroga [500115] (ulepszenie 1) — nazwa] 시험은 끝났다
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500115].levelList[level=1].name
   limit: do 40 znaków
   EN: No More Tests
   PL: Koniec Testów
49. [Umiejętność wroga [500115] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [HitDamageUp] 3 얻음\n[WhenUse] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 5 이상이면,</u></b></mark></color>\n이 스킬의 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500115].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [HitDamageUp], [RicardoBookRaid], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [RicardoBookRaid] = 장부에 적힘 / Written in the Book; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Gain 3 [HitDamageUp] next turn\n[WhenUse] If the main target has <color=#ff6000><mark=#ff000040><b><u>5+ [RicardoBookRaid]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s
   PL: [WhenUse] Zyskuje na następną turę: [HitDamageUp] 3\n[WhenUse] Jeśli <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid] głównego celu wynosi co najmniej 5,</u></b></mark></color>\nwszystkie monety tej umiejętności to monety typu: [SuperCoin]
50. [Umiejętność wroga [500116] (ulepszenie 1) — nazwa] 형님의 자비
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500116].levelList[level=1].name
   limit: do 40 znaków
   EN: Mercy of the Big Brother
   PL: Łaska Starszego Brata
51. [Umiejętność wroga [500116] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500116].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [500116] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상의 [RicardoBookRaid] 10 감소</u></b></mark></color>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500116].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [RicardoBookRaid]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RicardoBookRaid] = 장부에 적힘 / Written in the Book
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Reduce [RicardoBookRaid] on target by 10</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid] celu -10</u></b></mark></color>
53. [Umiejętność wroga [500116] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500116].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Stagger target</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Przełamuje cel</u></b></mark></color>
54. [Umiejętność wroga [500301] (ulepszenie 1) — nazwa] 기회 잡기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500301].levelList[level=1].name
   limit: do 40 znaków
   EN: Seize ya Chance
   PL: Łap Okazję
55. [Umiejętność wroga [500301] (ulepszenie 1) — opis] [BeforeHit] 대상의 [MiddleFingerBook] 수치당, 보호막 5 얻음 (턴 당 1회, 최대 50)\n[WhenUse] 대상의 [MiddleFingerBook] 수치가 5 이상이면, 기본 위력 +3, [DefenseDown] 4 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500301].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeHit], [MiddleFingerBook], [WhenUse], [DefenseDown]
   znaczenie tagów: [BeforeHit] = [피격 직전] / [Before Getting Hit]; [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark; [WhenUse] = [사용시] / [On Use]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [BeforeHit] Gain 5 Shield for every [MiddleFingerBook] on the target (once per turn; max 50)\n[WhenUse] If target has 5+ [MiddleFingerBook], Base Power +3; inflict 4 [DefenseDown]
   PL: [BeforeHit] Zyskuje 5 pkt Tarczy za każdy punkt efektu [MiddleFingerBook] celu (1 raz na turę, maks. 50)\n[WhenUse] Jeśli [MiddleFingerBook] celu wynosi co najmniej 5: moc bazowa +3, nakłada: [DefenseDown] 4
56. [Umiejętność wroga [500401] (ulepszenie 1) — nazwa] 배로 갚기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500401].levelList[level=1].name
   limit: do 40 znaków
   EN: Multifold Retribution
   PL: Oddać z Nawiązką
57. [Umiejętność wroga [501203] (ulepszenie 1) — nazwa] 곰 허리 끊기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501203].levelList[level=1].name
   limit: do 40 znaków
   EN: Bearspine Breaker
   PL: Łamanie Niedźwiedziego Grzbietu
58. [Umiejętność wroga [501203] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501203].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 8: obrażenia krytyczne +40%\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi co najmniej 7, wszystkie monety to monety typu: [SuperCoin], a obrażenia krytyczne +100%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Trafienie krytyczne nie następuje\n- Obrażenia tej umiejętności nie przełamują celu
59. [Umiejętność wroga [501203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 1 [SlashResistDown] this turn and next turn
   PL: [OnSucceedAttack] Nakłada w tej i następnej turze: [SlashResistDown] 1
60. [Umiejętność wroga [501203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +3)
61. [Umiejętność wroga [501207] (ulepszenie 1) — nazwa] 범 가르기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].name
   limit: do 40 znaków
   EN: Tigersplitter
   PL: Rozpłatanie Tygrysa
62. [Umiejętność wroga [501207] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 3 or fewer [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 8: obrażenia krytyczne +40%\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi 3 lub mniej, wszystkie monety to monety typu: [SuperCoin], a obrażenia krytyczne +100%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Trafienie krytyczne nie następuje\n- Obrażenia tej umiejętności nie przełamują celu
63. [Umiejętność wroga [501207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +2)
64. [Umiejętność wroga [501207] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [501207] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
66. [Umiejętność wroga [501207] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Umiejętność wroga [501209] (ulepszenie 1) — nazwa] 본국검[살] - 가다듬기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501209].levelList[level=1].name
   limit: do 70 znaków
   EN: Sword of the Homeland [Sal] - Reassume Stance
   PL: Ojczysty miecz [Sal] - Powrót do postawy
68. [Umiejętność wroga [501209] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 감소</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501209].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [SupportProtect], [SuperCoin], [StartDuel], [EndSkill]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SupportProtect] = 원호 방어 / Assist Defense; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StartDuel] = [합 시작 시] / [Clash Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Unaffected by [ChoiSwordsmanship]\nIf target's Skill is [SupportProtect] Exclusive Skill, convert into [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Lose 3 [ChoiSwordsmanship]</color></mark></b></u>\n- If target's Skill is [SupportProtect] Exclusive Skill, this effect does not activate\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>On Hit as an Unopposed Attack, or On Hit against target that used [SupportProtect] Exclusive Skill, gain 2 [ChoiSwordsmanship]</color></mark></b></u>
   PL: Efekt [ChoiSwordsmanship] na nią nie wpływa\nJeśli cel używa umiejętności tylko do efektu [SupportProtect], moneta staje się monetą typu: [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] -3</color></mark></b></u>\n- Ten efekt nie działa, jeśli cel używa umiejętności tylko do efektu [SupportProtect]\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Jeśli to atak jednostronny lub trafiony cel użył umiejętności tylko do efektu [SupportProtect], zyskuje: [ChoiSwordsmanship] 2</color></mark></b></u>
69. [Umiejętność wroga [501210] (ulepszenie 1) — nazwa] 본국검[살] - 벼리기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501210].levelList[level=1].name
   limit: do 60 znaków
   EN: Sword of the Homeland [Sal] - Swordhoning
   PL: Ojczysty miecz [Sal] - Hartowanie
70. [Umiejętność wroga [501210] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 얻음</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 감소</color></mark></b></u>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501210].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [SupportProtect], [SuperCoin], [StartDuel], [EndSkill]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SupportProtect] = 원호 방어 / Assist Defense; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StartDuel] = [합 시작 시] / [Clash Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Unaffected by [ChoiSwordsmanship]\nIf target's Skill is [SupportProtect] Exclusive Skill, convert into [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Gain 3 [ChoiSwordsmanship]</color></mark></b></u>\n- If target's Skill is [SupportProtect] Exclusive Skill, this effect does not activate\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>On Hit as an Unopposed Attack, or On Hit against target that used [SupportProtect] Exclusive Skill, lose 2 [ChoiSwordsmanship]</color></mark></b></u>
   PL: Efekt [ChoiSwordsmanship] na nią nie wpływa\nJeśli cel używa umiejętności tylko do efektu [SupportProtect], moneta staje się monetą typu: [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Zyskuje: [ChoiSwordsmanship] 3</color></mark></b></u>\n- Ten efekt nie działa, jeśli cel używa umiejętności tylko do efektu [SupportProtect]\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Jeśli to atak jednostronny lub trafiony cel użył umiejętności tylko do efektu [SupportProtect], [ChoiSwordsmanship] -2</color></mark></b></u>
71. [Umiejętność wroga [501303] (ulepszenie 1) — nazwa] 곰 허리 끊기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501303].levelList[level=1].name
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [501303] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값만큼 <noparse>최종 위력 증가</noparse> (최대 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501303].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power for every excess [ChoiSwordsmanship] Stack (max 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 8: obrażenia krytyczne +40%\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)\n[WhenUse] Jeśli [ChoiSwordsmanship] na sobie przekracza 6, <noparse>moc końcowa rośnie</noparse> o nadwyżkę (maks. 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi co najmniej 7, wszystkie monety to monety typu: [SuperCoin], a obrażenia krytyczne +100%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Trafienie krytyczne nie następuje\n- Obrażenia tej umiejętności nie przełamują celu
73. [Umiejętność wroga [501303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Umiejętność wroga [501303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Umiejętność wroga [501304] (ulepszenie 1) — nazwa] 산군도 이 칼끝 아래 두동강나리
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].name
   limit: do 60 znaków
   EN: Even Sanguns Shall Be Cleft Under This Sword
   PL: Nawet Pan Gór Padnie Rozpłatany pod Tym Ostrzem
76. [Umiejętność wroga [501304] (ulepszenie 1) — opis] [Laceration]이 가장 많은 적을 대상으로 함\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값당 최종 위력 +2 (최대 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath] 횟수를 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [ChoiSwordsmanship] 2당 크리티컬 피해량 +30% (최대 120%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [WhenUse], [ChoiSwordsmanship], [WinDuel], [Breath], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy that has the most [Laceration]\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power +2 for every excess [ChoiSwordsmanship] Stack (max 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +30% damage on Critical Hit for every 2 [ChoiSwordsmanship] on self (max 120%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najwyższym efektem [Laceration]\n[WhenUse] Do końca tej umiejętności obrażenia nie przełamują\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Laceration] celu (maks. 3)\n[WhenUse] Jeśli [ChoiSwordsmanship] na sobie przekracza 6: moc końcowa +2 za każdy punkt nadwyżki (maks. 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność nie zużywa licznika efektu [Breath], a jej monety zawsze wypadają na orła i trafiają krytycznie</color></mark></b></u>\n[BeforeAttack] Obrażenia krytyczne +30% za każde 2 punkty efektu [ChoiSwordsmanship] na sobie (maks. 120%)\n[DefeatDuel]\n- Obrażenia -80%\n- Trafienie krytyczne nie następuje\n- Obrażenia tej umiejętności nie przełamują celu
77. [Umiejętność wroga [501304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [501304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인의 최종 피해량의 (자신의 [Breath] X 10)%만큼 참격 피해 (최대 100%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Deal (([Breath] on self x 10)% of this Coin's final damage) Slash damage (max 100%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Cięcia równe ([Breath] na sobie x 10)% końcowych obrażeń tej monety (maks. 100%)
79. [Umiejętność wroga [501304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인의 최종 피해량의 (대상의 [Laceration] X 10)%만큼 색욕 피해 (최대 100%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Deal (([Laceration] on target x 10)% of this Coin's final damage) Lust damage (max 100%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Żądzy równe ([Laceration] celu x 10)% końcowych obrażeń tej monety (maks. 100%)
80. [Umiejętność wroga [501304] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
81. [Umiejętność wroga [501307] (ulepszenie 1) — nazwa] 범 가르기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].name
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Umiejętność wroga [501307] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność wroga [501307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Umiejętność wroga [501307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Umiejętność wroga [501307] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Umiejętność wroga [501307] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501307].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność wroga [501308] (ulepszenie 1) — nazwa] 어떤 산범들의 살이든 가르리
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].name
   limit: do 60 znaków
   EN: No Tiger's Flesh Shall Be Left Uncloven
   PL: Rozetnę Ciało Każdego Górskiego Tygrysa
88. [Umiejętność wroga [501308] (ulepszenie 1) — opis] [Laceration]이 가장 많은 적을 대상으로 함\n<color=#ff6000><mark color=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath]을 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [Breath] 2당 크리티컬 피해량 +30% (최대 120%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [WhenUse], [WinDuel], [Breath], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy that has the most [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +30% damage on Critical Hit for every 2 [Breath] on self (max 120%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najwyższym efektem [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Starcie z tą umiejętnością można podjąć niezależnie od szybkości</color></mark></b></u>\n[WhenUse] Do końca tej umiejętności obrażenia nie przełamują\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Laceration] celu (maks. 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność nie zużywa efektu [Breath], a jej monety zawsze wypadają na orła i trafiają krytycznie</color></mark></b></u>\n[BeforeAttack] Obrażenia krytyczne +30% za każde 2 punkty efektu [Breath] na sobie (maks. 120%)\n[DefeatDuel]\n- Obrażenia -80%\n- Trafienie krytyczne nie następuje\n- Obrażenia tej umiejętności nie przełamują celu
89. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
91. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 메인 타겟의 [Laceration]이 10 이상이면, 이 코인이 적중한 대상의 [Laceration] 횟수 8 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If the main target has 10+ [Laceration], inflict +8 [Laceration] Count on targets hit by this Coin
   PL: [OnSucceedAttack] Jeśli [Laceration] głównego celu wynosi co najmniej 10, nakłada na cel trafiony tą monetą: [Laceration] (licznik +8)
100. [Umiejętność wroga [501308] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 8 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +8 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +8)
101. [Umiejętność wroga [501309] (ulepszenie 1) — nazwa] 본국검[살] - 가다듬기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501309].levelList[level=1].name
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Umiejętność wroga [501309] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 감소</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501309].levelList[level=1].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [501310] (ulepszenie 1) — nazwa] 본국검[살] - 벼리기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501310].levelList[level=1].name
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Umiejętność wroga [501310] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 얻음</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 감소</color></mark></b></u>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501310].levelList[level=1].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Umiejętność wroga [501901] (ulepszenie 1) — nazwa] 이연참
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501901].levelList[level=1].name
   limit: do 40 znaków
   EN: Double Slash
   PL: Podwójne Cięcie
106. [Umiejętność wroga [501901] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Vibration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)
   PL: Moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] celu (maks. 2)
107. [Umiejętność wroga [501901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
108. [Umiejętność wroga [501901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
109. [Umiejętność wroga [501902] (ulepszenie 1) — nazwa] 삼연격
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501902].levelList[level=1].name
   limit: do 40 znaków
   EN: Triple Slash
   PL: Potrójny Cios
110. [Umiejętność wroga [501902] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501902].levelList[level=1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [501902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
112. [Umiejętność wroga [501902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (licznik +2)
113. [Umiejętność wroga [501902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
114. [Umiejętność wroga [501903] (ulepszenie 1) — nazwa] 이연참-폭[爆]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].name
   limit: do 40 znaków
   EN: Double Slash - Blast [爆]
   PL: Podwójne Cięcie - Wybuch
115. [Umiejętność wroga [501903] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 4)\n[DefeatDuel] [BulletPropellant] 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [DefeatDuel], [BulletPropellant]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 4)\n[DefeatDuel] Lose 1 [BulletPropellant]
   PL: Moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] celu (maks. 4)\n[DefeatDuel] [BulletPropellant] -1
116. [Umiejętność wroga [501903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność wroga [501903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Spend 1 [BulletPropellant]
   PL: Zużywa: [BulletPropellant] 1
118. [Umiejętność wroga [501903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3 (licznik +2)
119. [Umiejętność wroga [501903] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501903].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3 (licznik +2)
120. [Umiejętność wroga [501904] (ulepszenie 1) — nazwa] 삼연격-폭[爆]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].name
   limit: do 40 znaków
   EN: Triple Slash - Blast [爆]
   PL: Potrójny Cios - Wybuch
121. [Umiejętność wroga [501904] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 4)\n[DefeatDuel] [BulletPropellant] 1 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
126. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 3, efekt 1 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [501904] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501904].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
129. [Umiejętność wroga [501905] (ulepszenie 1) — nazwa] 폭쇄참 [爆碎斬]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].name
   limit: do 40 znaków
   EN: Blasting Shatterslash [爆碎斬]
   PL: Wybuchowe Cięcie Kruszące
130. [Umiejętność wroga [501905] (ulepszenie 1) — opis] [Prey_leiheng]을 보유한 대상을 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n대상의 [Combustion]과 [Vibration]의 합 6당 코인 위력 +1 (최대 3)\n[DefeatDuel] 자신의 정신력 10 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Prey_leiheng], [Combustion], [Vibration], [DefeatDuel]
   znaczenie tagów: [Prey_leiheng] = 사냥감 / Prey; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets that have [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Can clash with this Skill regardless of Speed</u></b></mark></color>\nCoin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 3)\n[DefeatDuel] Lose 10 SP
   PL: Atakuje najpierw cel z efektem [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Starcie z tą umiejętnością można podjąć niezależnie od szybkości</u></b></mark></color>\nMoc monety +1 za każde 6 punktów sumy [Combustion] i [Vibration] celu (maks. 3)\n[DefeatDuel] Traci 10 pkt Poczytalności
131. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
134. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 4 부여, [Vibration] 횟수 4 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Vibration] and +4 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 4 (licznik +4)
136. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
139. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
140. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 2, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
141. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 3, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 3, efekt 3 — opis] <color=#ff6000><mark=#ff000040><b><u>이 코인 효과로 [BulletPropellant]을 소모하였다면, 피해량 +50%</u></b></mark></color>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit spent [BulletPropellant] due to this Coin's effect, deal +50% damage</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli efekt tej monety zużył [BulletPropellant]: obrażenia +50%</u></b></mark></color>
144. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3, [Combustion] (licznik +3)
145. [Umiejętność wroga [501905] (ulepszenie 1) — moneta 3, efekt 5 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501905].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
146. [Umiejętność wroga [501906] (ulepszenie 1) — nazwa] 쾌도난마 [快刀亂麻]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].name
   limit: do 40 znaków
   EN: Tanglecleaver [快刀亂麻]
   PL: Przecięcie Węzła Gordyjskiego
147. [Umiejętność wroga [501906] (ulepszenie 1) — opis] [Prey_leiheng]을 보유한 대상을 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음</u></b></mark></color>\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 2)\n- 25일 경우, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 5)\n[DefeatDuel] [Paralysis] 1 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, <color=#ff6000><mark=#ff000040><b><u>[Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소</u></b></mark></color> (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].desc
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Prey_leiheng], [WhenUse], [BattleSense], [Combustion], [Vibration], [DefeatDuel], [Paralysis], [EndSkill], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [Prey_leiheng] = 사냥감 / Prey; [WhenUse] = [사용시] / [On Use]; [BattleSense] = 저력 [底力] / Inner Strength [底力]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Prioritizes targets that have [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill</u></b></mark></color>\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stacks, gain Atk Weight +1 for every 10 Stack consumed (max 2)\n- ... 25 Stacks, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 5)\n[DefeatDuel] Gain 1 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; <color=#ff6000><mark=#ff000040><b><u>inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill</u></b></mark></color> (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: Atakuje najpierw cel z efektem [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Starcie z tą umiejętnością można podjąć niezależnie od szybkości; do jej użycia nie następuje przełamanie</u></b></mark></color>\n[WhenUse] Zużywa cały efekt [BattleSense]. Jeśli zużyta wartość wynosi\n- co najmniej 10: waga ataku +1 za każde 10 (maks. 2)\n- 25: moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] głównego celu (maks. 5)\n[DefeatDuel] Zyskuje: [Paralysis] 1\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu, a <color=#ff6000><mark=#ff000040><b><u>nakładane przez nią moc i licznik efektów [Combustion] i [Vibration] są o połowę mniejsze</u></b></mark></color> (bez wartości zwiększonych innymi efektami)\n[EndSkill] [FullReload] (1 raz na turę)\n- Przy efekcie [BulletPropellantSpecial] zamiast tego: [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] Kończy tę turę
148. [Umiejętność wroga [501906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [501906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 전부 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Spend all [BulletPropellant]
   PL: Zużywa cały efekt [BulletPropellant]
150. [Umiejętność wroga [501906] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 소모한 [BulletPropellant]만큼 [Combustion] 부여, [Combustion] 횟수 증가, [Vibration] 부여, [Vibration] 횟수 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BulletPropellant], [Combustion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BulletPropellant] = 호표탄 / Tigermark Round; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict [Combustion], [Combustion] Count, [Vibration], and [Vibration] Count by [BulletPropellant] spent
   PL: [OnSucceedAttack] Nakłada [Combustion] i [Vibration] (moc i licznik) w liczbie zużytego [BulletPropellant]
151. [Umiejętność wroga [501906] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [501906] (ulepszenie 1) — moneta 1, efekt 5 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> [VibrationExplosion] 3회. 대상의 [Vibration] 횟수 3 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Trigger [VibrationExplosion] 3 times; then, reduce target's [Vibration] Count by 3
   PL: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Wywołuje: [VibrationExplosion] (3 razy). [Vibration] celu: licznik -3
153. [Umiejętność wroga [501907] (ulepszenie 1) — nazwa] 초절맹호살격난참 [超絕猛虎殺擊亂斬]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].name
   limit: do 80 znaków
   EN: Savage Tigerslayer's Perfected Flurry of Blades [超絕猛虎殺擊亂斬]
   PL: Doskonała Nawała Ostrzy Pogromcy Tygrysów
154. [Umiejętność wroga [501907] (ulepszenie 1) — opis] [Prey_leiheng]을 보유한 대상을 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음</u></b></mark></color>\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 4)\n- 25 이상이면, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 6)\n- 50일 경우, 코인 위력 +1, 피해량 +50%\n[DefeatDuel] [Paralysis] 6 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, <color=#ff6000><mark=#ff000040><b><u>[Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소</u></b></mark></color> (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Prey_leiheng], [WhenUse], [BattleSense], [Combustion], [Vibration], [DefeatDuel], [Paralysis], [EndSkill], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [Prey_leiheng] = 사냥감 / Prey; [WhenUse] = [사용시] / [On Use]; [BattleSense] = 저력 [底力] / Inner Strength [底力]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Prioritizes targets that have [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill</u></b></mark></color>\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stacks, gain Atk Weight +1 for every 10 Stack consumed (max 4)\n- ... 25+ Stacks, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 6)\n- ... 50 Stacks, Coin Power +1 and deal +50% damage\n[DefeatDuel] Gain 6 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; <color=#ff6000><mark=#ff000040><b><u>inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill</u></b></mark></color> (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: Atakuje najpierw cel z efektem [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Starcie z tą umiejętnością można podjąć niezależnie od szybkości; do jej użycia nie następuje przełamanie</u></b></mark></color>\n[WhenUse] Zużywa cały efekt [BattleSense]. Jeśli zużyta wartość wynosi\n- co najmniej 10: waga ataku +1 za każde 10 (maks. 4)\n- co najmniej 25: moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] głównego celu (maks. 6)\n- 50: moc monety +1, obrażenia +50%\n[DefeatDuel] Zyskuje: [Paralysis] 6\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu, a <color=#ff6000><mark=#ff000040><b><u>nakładane przez nią moc i licznik efektów [Combustion] i [Vibration] są o połowę mniejsze</u></b></mark></color> (bez wartości zwiększonych innymi efektami)\n[EndSkill] [FullReload] (1 raz na turę)\n- Przy efekcie [BulletPropellantSpecial] zamiast tego: [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] Kończy tę turę
155. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6
158. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 2, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 6 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +6 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +6)
161. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 3, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 6 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 6 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 6
164. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 4, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 6 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +6 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +6)
167. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 5, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 5, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#4].coindescs[#2].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 6, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#5].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 6, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#5].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [501907] (ulepszenie 1) — moneta 6, efekt 3 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> [VibrationExplosion] 5회. 대상의 [Vibration] 횟수 5 감소
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].coinlist[#5].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Trigger [VibrationExplosion] 5 times; then, reduce target's [Vibration] Count by 5
   PL: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack]</u></b></mark></color> Wywołuje: [VibrationExplosion] (5 razy). [Vibration] celu: licznik -5
173. [Umiejętność wroga [501908] (ulepszenie 1) — nazwa] 천퇴성도 장전
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].name
   limit: do 50 znaków
   EN: Reloading Tiantui Star's Blade
   PL: Przeładowanie Ostrza Gwiazdy Odwrotu Niebios
174. [Umiejętność wroga [501908] (ulepszenie 1) — opis] [DuelCounter]\n[DefeatDuel] [BulletPropellant] 1 감소\n[EndBattle] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [DefeatDuel], [BulletPropellant], [EndBattle], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BulletPropellant] = 호표탄 / Tigermark Round; [EndBattle] = [턴 종료 시] / [Turn End]; [FullReload] = 재장전 / Reload; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round; [ReloadKeepAmmo] = 재장전 - 잔탄 유지 / Reload - Tactical
   EN: [DuelCounter]\n[DefeatDuel] Lose 1 [BulletPropellant]\n[EndBattle] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)
   PL: [DuelCounter]\n[DefeatDuel] [BulletPropellant] -1\n[EndBattle] [FullReload] (1 raz na turę)\n- Przy efekcie [BulletPropellantSpecial] zamiast tego: [ReloadKeepAmmo] (1 raz na turę)
175. [Umiejętność wroga [501908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [501908] (ulepszenie 1) — moneta 2, efekt 1 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność wroga [501908] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność wroga [501908] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501908].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność wroga [502001] (ulepszenie 1) — nazwa] 맹호표탄 지원
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502001].levelList[level=1].name
   limit: do 40 znaków
   EN: Savage Tigermark Support
   PL: Wsparcie Dzikim Tygrysim Pociskiem
180. [Umiejętność wroga [502001] (ulepszenie 1) — opis] [EndBattle] 뇌횡에게 [BulletPropellantSpecial] 6 부여\n[EndBattle] [DisengageCombat]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [BulletPropellantSpecial], [DisengageCombat]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round; [DisengageCombat] = 전투 이탈 / Escape Battle
   EN: [EndBattle] Give 6 [BulletPropellantSpecial] to Lei Heng\n[EndBattle] [DisengageCombat]
   PL: [EndBattle] Nakłada na Lei Henga: [BulletPropellantSpecial] 6\n[EndBattle] [DisengageCombat]

## [cultivation] Wróg / część: Enemies-cultivation
- plik gry: `Enemies-cultivation.json`

181. [[cultivation] Wróg / część [1247] — nazwa] 웨이
   źródło: Enemies-cultivation.json :: dataList[id=1247].name
   limit: do 40 znaków
   EN: Wei
   PL: Wei
182. [[cultivation] Wróg / część [1247] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=1247].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
183. [[cultivation] Wróg / część [1272] — nazwa] 진 - 취수야객
   źródło: Enemies-cultivation.json :: dataList[id=1272].name
   limit: do 60 znaków
   EN: True Night Drifter of the Drunken Palm
   PL: Prawdziwy Nocny Wędrowiec Pijanej Dłoni
184. [[cultivation] Wróg / część [1272] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=1272].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [[cultivation] Wróg / część [90215] — nazwa] 흑수 - 사 : 은격
   źródło: Enemies-cultivation.json :: dataList[id=90215].name
   limit: do 50 znaków
   EN: Heishou Pack - Si : Veilstriker
   PL: Wataha Heishou - Gałąź Si : Cios Zasłony
186. [[cultivation] Wróg / część [90215] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=90215].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [[cultivation] Wróg / część [90216] — nazwa] 흑수 - 사 : 음격
   źródło: Enemies-cultivation.json :: dataList[id=90216].name
   limit: do 50 znaków
   EN: Heishou Pack - Si : Shadestriker
   PL: Wataha Heishou - Gałąź Si : Cios Cienia
188. [[cultivation] Wróg / część [90216] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=90216].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [[cultivation] Wróg / część [91023] — nazwa] 흑수 - 사 : 잠격
   źródło: Enemies-cultivation.json :: dataList[id=91023].name
   limit: do 50 znaków
   EN: Heishou Pack - Si : Depthstriker
   PL: Wataha Heishou - Gałąź Si : Cios Głębi
190. [[cultivation] Wróg / część [91023] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=91023].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [[cultivation] Wróg / część [1286] — nazwa] 취수야객
   źródło: Enemies-cultivation.json :: dataList[id=1286].name
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
192. [[cultivation] Wróg / część [1286] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=1286].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [[cultivation] Wróg / część [1287] — nazwa] 싱클레어
   źródło: Enemies-cultivation.json :: dataList[id=1287].name
   limit: do 40 znaków
   EN: Sinclair
   PL: Sinclair
194. [[cultivation] Wróg / część [1287] — opis] 본체
   źródło: Enemies-cultivation.json :: dataList[id=1287].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [cultivation] Dymek bojowy: BattleSpeechBubbleDlg_Cultivation
- plik gry: `BattleSpeechBubbleDlg_Cultivation.json`

195. [[cultivation] Dymek bojowy [battle_react_400005_1] — opis] 가시춘 패시브 이상
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_1].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 이상
   PL: Jia Xichun - pasywka: Yi Sang
196. [[cultivation] Dymek bojowy [battle_react_400005_1] — kwestia] 다른 누구도 아닌… 나 자신을 들여다 봐야 해.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_1].dlg
   limit: do 120 znaków
   EN: I have to reflect upon... none other than myself.
   PL: Nie na nikogo innego… muszę spojrzeć w siebie.
197. [[cultivation] Dymek bojowy [battle_react_400005_2] — opis] 가시춘 패시브 파우스트
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_2].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 파우스트
   PL: Jia Xichun - pasywka: Faust
198. [[cultivation] Dymek bojowy [battle_react_400005_2] — kwestia] 좋아, 구조는 파악했어!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_2].dlg
   limit: do 120 znaków
   EN: Perfect, I know your structure, now!
   PL: Dobra, struktura rozpracowana!
199. [[cultivation] Dymek bojowy [battle_react_400005_3] — opis] 가시춘 패시브 돈키호테
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_3].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 돈키호테
   PL: Jia Xichun - pasywka: Don Quixote
200. [[cultivation] Dymek bojowy [battle_react_400005_3] — kwestia] 그 해결사의 역경에 비하면…!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_3].dlg
   limit: do 120 znaków
   EN: This is nothing compared to the trials that Fixer faced...!
   PL: W porównaniu z próbami tamtego Fiksera…!
201. [[cultivation] Dymek bojowy [battle_react_400005_4] — opis] 가시춘 패시브 이스마엘
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_4].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 이스마엘
   PL: Jia Xichun - pasywka: Ishmael
202. [[cultivation] Dymek bojowy [battle_react_400005_4] — kwestia] 지도자라면… 동료를 포기하지 않아.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_4].dlg
   limit: do 120 znaków
   EN: A true leader... never abandons her men.
   PL: Przywódca… nie porzuca towarzyszy.
203. [[cultivation] Dymek bojowy [battle_react_400005_5] — opis] 가시춘 패시브 그레고르
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_5].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 그레고르
   PL: Jia Xichun - pasywka: Gregor
204. [[cultivation] Dymek bojowy [battle_react_400005_5] — kwestia] 최고의 방책은… 전쟁이 일어나지 않게 하는 것!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_5].dlg
   limit: do 120 znaków
   EN: The best strategy... is to not have a war at all!
   PL: Najlepsza strategia… to nie dopuścić do wojny!
205. [[cultivation] Dymek bojowy [battle_react_400005_6] — opis] 가시춘 패시브 홍루
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_6].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 홍루
   PL: Jia Xichun - pasywka: Hong Lu
206. [[cultivation] Dymek bojowy [battle_react_400005_6] — kwestia] 큭, 싸하다 싶더니… 감을 키우길 잘 했어.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_6].dlg
   limit: do 120 znaków
   EN: Agh, I had a feeling... Good thing I worked on my intuition.
   PL: Kh, coś mi tu nie grało… Dobrze, że wyćwiczyłam przeczucie.
207. [[cultivation] Dymek bojowy [battle_react_400005_7] — opis] 가시춘 패시브 뫼르소
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_7].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 뫼르소
   PL: Jia Xichun - pasywka: Meursault
208. [[cultivation] Dymek bojowy [battle_react_400005_7] — kwestia] …이런 일에 흔들리면 안 돼.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_7].dlg
   limit: do 120 znaków
   EN: ... Can't let this shake me.
   PL: …Nie mogę dać się zbić z tropu.
209. [[cultivation] Dymek bojowy [battle_react_400005_8] — opis] 가시춘 패시브 오티스
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_8].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 오티스
   PL: Jia Xichun - pasywka: Outis
210. [[cultivation] Dymek bojowy [battle_react_400005_8] — kwestia] 자, 알고 있는 걸 전부 말해.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_8].dlg
   limit: do 120 znaków
   EN: Now, tell me everything you know.
   PL: No, mów wszystko, co wiesz.
211. [[cultivation] Dymek bojowy [battle_react_400005_9] — opis] 가시춘 패시브 료슈
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_9].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 료슈
   PL: Jia Xichun - pasywka: Ryōshū
212. [[cultivation] Dymek bojowy [battle_react_400005_9] — kwestia] 중요한 건 내가 어떤 사람인지 알게 하는 것.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_9].dlg
   limit: do 120 znaków
   EN: What's important is helping them understand just what kind of person I am.
   PL: Ważne, żeby wiedzieli, z kim mają do czynienia.
213. [[cultivation] Dymek bojowy [battle_react_400005_10] — opis] 가시춘 패시브 로쟈
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_10].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 로쟈
   PL: Jia Xichun - pasywka: Rodion
214. [[cultivation] Dymek bojowy [battle_react_400005_10] — kwestia] 이게 그거지…? 잭팟!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_10].dlg
   limit: do 120 znaków
   EN: Hey, this seems like the perfect chance to say—<i>Jackpot!</i>
   PL: To jest to…? Jackpot!
215. [[cultivation] Dymek bojowy [battle_react_400005_11] — opis] 가시춘 패시브 히스클리프
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_11].desc
   limit: do 120 znaków
   EN: 가시춘 패시브 히스클리프
   PL: Jia Xichun - pasywka: Heathcliff
216. [[cultivation] Dymek bojowy [battle_react_400005_11] — kwestia] 같이 배웠던 걸 써먹을 때야!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_11].dlg
   limit: do 120 znaków
   EN: Time to use what we learned together!
   PL: Pora wykorzystać to, czego się razem nauczyliśmy!
217. [[cultivation] Dymek bojowy [battle_react_400005_101] — opis] 가시춘 적격 2~3레벨
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_101].desc
   limit: do 120 znaków
   EN: 가시춘 적격 2~3레벨
   PL: Jia Xichun - Szkarłatny cios, poziomy 2-3
218. [[cultivation] Dymek bojowy [battle_react_400005_101] — kwestia] 조금씩, 앞으로!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_101].dlg
   limit: do 120 znaków
   EN: Onward, little by little!
   PL: Krok po kroku, naprzód!
219. [[cultivation] Dymek bojowy [battle_react_400005_102] — opis] 가시춘 적격 4~5레벨
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_102].desc
   limit: do 120 znaków
   EN: 가시춘 적격 4~5레벨
   PL: Jia Xichun - Szkarłatny cios, poziomy 4-5
220. [[cultivation] Dymek bojowy [battle_react_400005_102] — kwestia] 더 이상 두렵지 않아!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_102].dlg
   limit: do 120 znaków
   EN: I'm not afraid anymore!
   PL: Już się nie boję!
221. [[cultivation] Dymek bojowy [battle_react_400005_201] — opis] 가시춘 적참 2~3레벨
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_201].desc
   limit: do 120 znaków
   EN: 가시춘 적참 2~3레벨
   PL: Jia Xichun - Szkarłatne cięcie, poziomy 2-3
222. [[cultivation] Dymek bojowy [battle_react_400005_201] — kwestia] 망설이지 않고 한 번에…
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_201].dlg
   limit: do 120 znaków
   EN: No hesitation, in a single flourish...!
   PL: Bez wahania, za jednym zamachem…
223. [[cultivation] Dymek bojowy [battle_react_400005_202] — opis] 가시춘 적참 4~5레벨
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_202].desc
   limit: do 120 znaków
   EN: 가시춘 적참 4~5레벨
   PL: Jia Xichun - Szkarłatne cięcie, poziomy 4-5
224. [[cultivation] Dymek bojowy [battle_react_400005_202] — kwestia] 봉황의 날개처럼!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_202].dlg
   limit: do 120 znaków
   EN: Like the wings of a phoenix!
   PL: Jak skrzydła feniksa!
225. [[cultivation] Dymek bojowy [battle_react_400005_301] — opis] 가시춘 적춘 3레벨 1코인
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_301].desc
   limit: do 120 znaków
   EN: 가시춘 적춘 3레벨 1코인
   PL: Jia Xichun - Szkarłatna wiosna, poziom 3, moneta 1
226. [[cultivation] Dymek bojowy [battle_react_400005_301] — kwestia] 꽃처럼 화려하면서
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_301].dlg
   limit: do 120 znaków
   EN: Splendid as the blossoms...
   PL: Barwnie jak kwiat,
227. [[cultivation] Dymek bojowy [battle_react_400005_302] — opis] 가시춘 적춘 3레벨 2코인
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_302].desc
   limit: do 120 znaków
   EN: 가시춘 적춘 3레벨 2코인
   PL: Jia Xichun - Szkarłatna wiosna, poziom 3, moneta 2
228. [[cultivation] Dymek bojowy [battle_react_400005_302] — kwestia] 바람처럼 가볍게!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_302].dlg
   limit: do 120 znaków
   EN: Light as the wind!
   PL: lekko jak wiatr!
229. [[cultivation] Dymek bojowy [battle_react_400005_303] — opis] 가시춘 적춘 5레벨 1코인
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_303].desc
   limit: do 120 znaków
   EN: 가시춘 적춘 5레벨 1코인
   PL: Jia Xichun - Szkarłatna wiosna, poziom 5, moneta 1
230. [[cultivation] Dymek bojowy [battle_react_400005_303] — kwestia] 꽃처럼 화려하면서…
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_303].dlg
   limit: do 120 znaków
   EN: Splendid as the blossoms...
   PL: Barwnie jak kwiat…
231. [[cultivation] Dymek bojowy [battle_react_400005_304] — opis] 가시춘 적춘 5레벨 2코인
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_304].desc
   limit: do 120 znaków
   EN: 가시춘 적춘 5레벨 2코인
   PL: Jia Xichun - Szkarłatna wiosna, poziom 5, moneta 2
232. [[cultivation] Dymek bojowy [battle_react_400005_304] — kwestia] 바람처럼 가볍지만…
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_304].dlg
   limit: do 120 znaków
   EN: Light as the wind...
   PL: lekko jak wiatr…
233. [[cultivation] Dymek bojowy [battle_react_400005_305] — opis] 가시춘 적춘 5레벨 3코인
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_305].desc
   limit: do 120 znaków
   EN: 가시춘 적춘 5레벨 3코인
   PL: Jia Xichun - Szkarłatna wiosna, poziom 5, moneta 3
234. [[cultivation] Dymek bojowy [battle_react_400005_305] — kwestia] 벌처럼 날카롭게!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_305].dlg
   limit: do 120 znaków
   EN: Yet sharp as a bee's sting!
   PL: a ostro jak żądło pszczoły!
235. [[cultivation] Dymek bojowy [battle_react_400005_401] — opis] 가시춘 수회
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_401].desc
   limit: do 120 znaków
   EN: 가시춘 수회
   PL: Jia Xichun - Wprawny unik
236. [[cultivation] Dymek bojowy [battle_react_400005_401] — kwestia] 움직임을 끝까지 보면…!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_401].dlg
   limit: do 120 znaków
   EN: I just need to observe the entire arc of their move...!
   PL: Jeśli obejrzę ruch do samego końca…!
237. [[cultivation] Dymek bojowy [battle_react_400005_402] — opis] 가시춘 취수낭랑
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_402].desc
   limit: do 120 znaków
   EN: 가시춘 취수낭랑
   PL: Jia Xichun - Pijacki sen, rozkołysane fale
238. [[cultivation] Dymek bojowy [battle_react_400005_402] — kwestia] 무음… 무형... 마지막은… 무념.
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_402].dlg
   limit: do 120 znaków
   EN: Emptiness of sound... form... and... mind.
   PL: Bez dźwięku… bez formy… a na końcu… bez myśli.
239. [[cultivation] Dymek bojowy [battle_react_400005_501] — opis] 가시춘 적참
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_501].desc
   limit: do 120 znaków
   EN: 가시춘 적참
   PL: Jia Xichun - Szkarłatne cięcie
240. [[cultivation] Dymek bojowy [battle_react_400005_501] — kwestia] 하! 전부 보인다고…!
   źródło: BattleSpeechBubbleDlg_Cultivation.json :: dataList[id=battle_react_400005_501].dlg
   limit: do 120 znaków
   EN: Hah! I can read you like an open book...!
   PL: Ha! Widzę wszystko…!

## [cultivation] Umiejętności wrogów / Anomalii — Skills_Abnormality-cultivation
- grupa rozdziału/trybu: `cultivation` · plik: `Skills_Abnormality-cultivation.json`

241. [Umiejętność wroga [124701] (ulepszenie 1) — nazwa] 철마쇄(鐵馬碎)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124701].levelList[level=1].name
   limit: do 40 znaków
   EN: Ironsteed Trample
   PL: Żelazny Rumak Tratuje
242. [Umiejętność wroga [124701] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +3\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124701].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +3\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 6: moc bazowa +3\n[DefeatDuel] Moc efektu [Vibration] celu -2
243. [Umiejętność wroga [124701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
244. [Umiejętność wroga [124701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
245. [Umiejętność wroga [124702] (ulepszenie 1) — nazwa] 파도쇄(破蹈碎)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].name
   limit: do 40 znaków
   EN: Rupturing Trample
   PL: Tratujące Kopyto
246. [Umiejętność wroga [124702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] celu (maks. 4)
247. [Umiejętność wroga [124702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
248. [Umiejętność wroga [124702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność wroga [124702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
250. [Umiejętność wroga [124702] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124702].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [124703] (ulepszenie 1) — nazwa] 마진분쇄(馬陣粉碎)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124703].levelList[level=1].name
   limit: do 40 znaków
   EN: Line-Crushing Cavalry Charge
   PL: Szarża Miażdżąca Szyki
252. [Umiejętność wroga [124703] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +2\n[WhenUse] 자신의 정신력이 -30 이하라면 코인이 뒷면으로 고정됨\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124703].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +2\n[WhenUse] At -30 or lower SP, this unit's Coins always flip Tails\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 6: moc bazowa +2\n[WhenUse] Jeśli własna Poczytalność wynosi -30 lub mniej, monety zawsze wypadają na reszkę\n[DefeatDuel] Moc efektu [Vibration] celu -2
253. [Umiejętność wroga [124703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 8 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 8 [Burst] and +5 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 8 (licznik +5)
254. [Umiejętność wroga [124704] (ulepszenie 1) — nazwa] 격쇄참(擊碎斬)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].name
   limit: do 40 znaków
   EN: Trample and Decapitate
   PL: Stratować i Ściąć
255. [Umiejętność wroga [124704] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n- 대상의 [Burst]과 [Vibration]의 합이 15 이상이라면 빼기 코인 위력 +1
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)\n- At 15+ ([Burst] + [Vibration]) on target, Minus Coin Power +1
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] celu (maks. 4)\n- Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 15: moc Monety Ujemnej +1
256. [Umiejętność wroga [124704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [124704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
258. [Umiejętność wroga [124704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
259. [Umiejętność wroga [124704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [124704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.
261. [Umiejętność wroga [124705] (ulepszenie 1) — nazwa] 더러운 뱀들이… 뭉개주지…
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].name
   limit: do 60 znaków
   EN: Filthy snakes... I'll crush you all...
   PL: Plugawe węże… Zmiażdżę was…
262. [Umiejętność wroga [124705] (ulepszenie 1) — opis] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n[DefeatDuel] 기본 위력 8 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 4)\n[DefeatDuel] Base Power -8\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] głównego celu (maks. 4)\n[DefeatDuel] Moc bazowa -8\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
263. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 2
265. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 2
267. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [124705] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SweptAwayWei]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SweptAwayWei] = 휩쓸림 / Galestruck
   EN: [OnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na cele poboczne: [SweptAwayWei] 1
272. [Umiejętność wroga [124706] (ulepszenie 1) — nazwa] 분마천진(奔馬穿陣)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].name
   limit: do 40 znaków
   EN: Swiftsteed Linebreaker
   PL: Rącza Szarża Przez Szyki
273. [Umiejętność wroga [124706] (ulepszenie 1) — opis] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 6)\n[DefeatDuel] 기본 위력 5 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 6)\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] głównego celu (maks. 6)\n[DefeatDuel] Moc bazowa -5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
274. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이라면 [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If it's the main target, inflict +5 [Vibration]
   PL: [OnSucceedAttack] Na główny cel nakłada: [Vibration] 5
276. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 서브 타겟 1명에게 [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration] against 1 sub-target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na 1 cel poboczny: [Vibration] 3
277. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [124706] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [SweptAwayWei]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [SweptAwayWei] = 휩쓸림 / Galestruck
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę na cele poboczne: [SweptAwayWei] 1
280. [Umiejętność wroga [124707] (ulepszenie 1) — nazwa] 이 앞을 지나갈 순 없다…!
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].name
   limit: do 40 znaków
   EN: You Shall Not Pass...!
   PL: Tędy nie przejdziesz…!
281. [Umiejętność wroga [124707] (ulepszenie 1) — opis] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] 대상에게 [Vibration]이 없으면, 기본 위력 -5\n[BeforeAttack] 대상에게 [Vibration]이 없으면, 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [WhenUse], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] If target does not have [Vibration], Base Power -5\n[BeforeAttack] If target does not have [Vibration], deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najniższą mocą efektu [Vibration]\n[WhenUse] Jeśli cel nie ma efektu [Vibration]: moc bazowa -5\n[BeforeAttack] Jeśli cel nie ma efektu [Vibration]: obrażenia -90%\n[DefeatDuel] Moc bazowa -4\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
282. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [124707] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [124708] (ulepszenie 1) — nazwa] 광마열공충(狂馬裂空衝)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].name
   limit: do 40 znaków
   EN: Mad Steed's Voidrender
   PL: Szalony Rumak Rozdziera Pustkę
291. [Umiejętność wroga [124708] (ulepszenie 1) — opis] 자신의 잃은 HP 1% 당 피해량 +1% (최대 80%)\n[BeforeAttack] 자신의 체력이 50% 이하라면 가중치 추가로 2 증가\n[BeforeAttack] 자신에게 [LegStrengthHorse]가 없다면, 이 스킬의 피해량 + 120%, 다음 턴에 [Vulnerable] 2를 얻음\n[DefeatDuel] 기본 위력 12 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [LegStrengthHorse], [Vulnerable], [DefeatDuel]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [Vulnerable] = 취약 / Fragile; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +1% damage for every 1% missing HP on self (max 80%)\n[BeforeAttack] At 50% or less HP, gain +2 more Atk Weight\n[BeforeAttack] If this unit does not have [LegStrengthHorse], this Skill deals +120% damage; then, gain 2 [Vulnerable] next turn\n[DefeatDuel] Base Power -12\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +1% za każdy 1% utraconego HP (maks. 80%)\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: waga ataku jeszcze +2\n[BeforeAttack] Bez efektu [LegStrengthHorse]: obrażenia tej umiejętności +120%, zyskuje na następną turę: [Vulnerable] 2\n[DefeatDuel] Moc bazowa -12\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
292. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
294. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Burst] and +5 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 5 (licznik +5)
295. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
297. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration] and +5 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 5 (licznik +5)
298. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [124708] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1.
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.
303. [Umiejętność wroga [127201] (ulepszenie 1) — nazwa] 전선참(前旋斬)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127201].levelList[level=1].name
   limit: do 40 znaków
   EN: Frontal Swirl (前旋斬)
   PL: Cięcie z Obrotu
304. [Umiejętność wroga [127201] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127201].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [SipOfAlcoholJin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Gain 1 [SipOfAlcoholJin]
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] celu (maks. 2)\n[WhenUse] Zyskuje: [SipOfAlcoholJin] 1
305. [Umiejętność wroga [127201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
306. [Umiejętność wroga [127201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
307. [Umiejętność wroga [127202] (ulepszenie 1) — nazwa] 인도주(咽道酒)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127202].levelList[level=1].name
   limit: do 60 znaków
   EN: Way of the Open-throat Chugging (咽道酒)
   PL: Picie na Rozwartą Gardziel
308. [Umiejętność wroga [127202] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127202].levelList[level=1].desc
   (powtórzenie elementu 304 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [127202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
310. [Umiejętność wroga [127202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
311. [Umiejętność wroga [127202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5, nakłada: [Laceration] (licznik +2)
312. [Umiejętność wroga [127203] (ulepszenie 1) — nazwa] 낙주(落酒)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].name
   limit: do 40 znaków
   EN: Waterfall (落酒)
   PL: Wodospad Trunku
313. [Umiejętność wroga [127203] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WinDuel] [SipOfAlcoholJin] 1 얻음\n[DefeatDuel] [SipOfAlcoholJin] 2 감소
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [WinDuel], [SipOfAlcoholJin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [WinDuel] = [합 승리시] / [Clash Win]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] Base Power +1 for every [DrunkBlood] Count on target (max 2)\n[WinDuel] Gain 1 [SipOfAlcoholJin]\n[DefeatDuel] Lose 2 [SipOfAlcoholJin]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Moc bazowa +1 za każdy punkt efektu [DrunkBlood] celu (maks. 2)\n[WinDuel] Zyskuje: [SipOfAlcoholJin] 1\n[DefeatDuel] [SipOfAlcoholJin] -2
314. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność wroga [127203] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127203].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
321. [Umiejętność wroga [127204] (ulepszenie 1) — nazwa] 취(取)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunklaim (取)
   PL: Pochwycenie
322. [Umiejętność wroga [127204] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [SipOfAlcoholJin], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Base Power +1 for every [DrunkBlood] on target (max 2)\n[WhenUse] At 3+ [SipOfAlcoholJin], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] celu (maks. 2)\n[WhenUse] Moc bazowa +1 za każdy punkt efektu [DrunkBlood] celu (maks. 2)\n[WhenUse] Jeśli [SipOfAlcoholJin] wynosi co najmniej 3, wszystkie monety to monety typu: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
323. [Umiejętność wroga [127204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [127204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [127204] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 20%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 20%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 20%)
326. [Umiejętność wroga [127204] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [SipOfAlcoholJin]이 3 이상이면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcoholJin]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [OnSucceedAttack] If this unit has 3+ [SipOfAlcoholJin], reuse this Skill once (once per Skill)
   PL: [OnSucceedAttack] Jeśli [SipOfAlcoholJin] na sobie wynosi co najmniej 3, ta moneta jest użyta ponownie 1 raz (1 raz na umiejętność)
327. [Umiejętność wroga [127205] (ulepszenie 1) — nazwa] 진진종참(眞鎭終斬)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow (眞鎭終斬)
   PL: Ostateczne Ścięcie
328. [Umiejętność wroga [127205] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 6 당, 코인 위력 +5 (최대 10)\n[WhenUse] 메인 대상에게 [DrunkBlood]가 있으면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +5 for every 6 [Laceration] on target (max 10)\n[WhenUse] If target has [DrunkBlood], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc monety +5 za każde 6 punktów efektu [Laceration] celu (maks. 10)\n[WhenUse] Jeśli główny cel ma efekt [DrunkBlood], wszystkie monety to monety typu: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
329. [Umiejętność wroga [127205] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 100%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 100%)
330. [Umiejętność wroga [127205] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 [DrunkBlood] 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DrunkBlood]
   znaczenie tagów: [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Deal +10% damage for every [DrunkBlood] on target (max 50%)
   PL: Obrażenia +10% za każdy punkt efektu [DrunkBlood] celu (maks. 50%)
331. [Umiejętność wroga [127205] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [SipOfAlcoholJin] 2 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcoholJin]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [OnSucceedAttack] Gain 2 [SipOfAlcoholJin]
   PL: [OnSucceedAttack] Zyskuje: [SipOfAlcoholJin] 2
332. [Umiejętność wroga [127205] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 ([DrunkBlood] 수치 x 5)만큼 색욕 피해를 줌 (최대 25)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [OnSucceedAttack] Deal ([DrunkBlood] on target x 5) Lust damage (max 25)
   PL: [OnSucceedAttack] Zadaje obrażenia od Żądzy równe ([DrunkBlood] celu x 5) (maks. 25)
333. [Umiejętność wroga [127206] (ulepszenie 1) — nazwa] 취고(醉靠)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127206].levelList[level=1].name
   limit: do 40 znaków
   EN: Intoxicated Leaning (醉靠)
   PL: Pijackie Oparcie
334. [Umiejętność wroga [127206] (ulepszenie 1) — opis] [WhenUse] 자신의 [SipOfAlcoholJin]당 보호막 10 얻음 (최대 50)\n[WhenUse] 대상에게 [DrunkBlood] 가 있으면 [Laceration] 5 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127206].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SipOfAlcoholJin], [DrunkBlood], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain 10 Shield for every [SipOfAlcoholJin] on self (max 50)\n[WhenUse] If target has [DrunkBlood], inflict 5 [Laceration]
   PL: [WhenUse] Zyskuje 10 pkt Tarczy za każdy punkt efektu [SipOfAlcoholJin] na sobie (maks. 50)\n[WhenUse] Jeśli cel ma efekt [DrunkBlood], nakłada: [Laceration] 5
335. [Umiejętność wroga [127207] (ulepszenie 1) — nazwa] 취회공(醉回攻)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127207].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Returning Strike (醉回攻)
   PL: Pijacki Kontratak z Obrotu
336. [Umiejętność wroga [127207] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [SipOfAlcoholJin]당 피해량 +20% (최대 100%)\n[WhenUse] 대상에게 [DrunkBlood]가 있으면, 피해량 +50%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127207].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [SipOfAlcoholJin], [DrunkBlood]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [DuelCounter]\n[WhenUse] Deal +20% damage for every [SipOfAlcoholJin] on self (max 100%)\n[WhenUse] If target has [DrunkBlood], deal +50% damage
   PL: [DuelCounter]\n[WhenUse] Obrażenia +20% za każdy punkt efektu [SipOfAlcoholJin] na sobie (maks. 100%)\n[WhenUse] Jeśli cel ma efekt [DrunkBlood]: obrażenia +50%
337. [Umiejętność wroga [127207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashResistDown] 2
338. [Umiejętność wroga [127207] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 ([DrunkBlood] 수치 x 5)만큼 색욕 피해를 줌 (최대 25)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127207].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Umiejętność wroga [127208] (ulepszenie 1) — nazwa] 진 - 진진종참(眞-眞鎭終斬)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬)
   PL: Prawda - Ostateczne Ścięcie
340. [Umiejętność wroga [127208] (ulepszenie 1) — opis] 가시춘을 타겟으로 함\n[CantChangeTarget]\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1\n[WhenUse] 자신의 [SipOfAlcoholJin] 당, 다음 턴에 [AttackUp] 1, [Agility] 1 획득 (최대 3)\n[WinDuel] 공격 가중치 7 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [SipOfAlcoholJin], [AttackUp], [Agility], [WinDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Agility] = 신속 / Haste; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Prioritizes Jia Xichun\n[CantChangeTarget]\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1\n[WhenUse] Gain 1 [AttackUp] and 1 [Agility] next turn for every [SipOfAlcoholJin] on self (max 3)\n[WinDuel] Gain +7 Atk Weight
   PL: Atakuje Jia Xichun\n[CantChangeTarget]\n[WhenUse] Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1\n[WhenUse] Za każdy punkt efektu [SipOfAlcoholJin] na sobie zyskuje na następną turę: [AttackUp] 1, [Agility] 1 (maks. 3)\n[WinDuel] Waga ataku +7
341. [Umiejętność wroga [127208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [127208] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Umiejętność wroga [127208] (ulepszenie 1) — moneta 1, efekt 3 — opis] 대상의 [DrunkBlood] 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 330 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [127208] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
345. [Umiejętność wroga [127208] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 ([DrunkBlood] 수치 x 10)만큼 색욕 피해를 줌 (최대 50)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127208].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [UnBrokenCoinOnSucceedAttack] Deal ([DrunkBlood] on target x 10) Lust damage (max 50)
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje obrażenia od Żądzy równe ([DrunkBlood] celu x 10) (maks. 50)
346. [Umiejętność wroga [127209] (ulepszenie 1) — nazwa] 낙취참(落醉斬)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Decapitation Bladefall (落醉斬)
   PL: Pijackie Cięcie z Góry
347. [Umiejętność wroga [127209] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 5 당, 기본 위력 +1 (최대 2)\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Base Power +1 for every 5 [Breath] on self (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1
   PL: [WhenUse] Moc bazowa +1 za każde 5 punktów efektu [Breath] na sobie (maks. 2)\n[WhenUse] Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1
348. [Umiejętność wroga [127209] (ulepszenie 1) — moneta 1, efekt 1 — opis] 진 - 진진종참(眞-眞鎭終斬)의 피해량 + 20%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬) deals +20% damage
   PL: Obrażenia umiejętności Prawda - Ostateczne ścięcie +20%
349. [Umiejętność wroga [127209] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 이 코인 재사용 (최대 5회)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127209].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Reuse this Coin (5 times max)
   PL: [CriticalOnSucceedAttack] Ta moneta jest użyta ponownie (maks. 5 razy)
350. [Umiejętność wroga [127210] (ulepszenie 1) — nazwa] 취영보(醉影步)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127210].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking (醉影步)
   PL: Pijacki Krok Cienia
351. [Umiejętność wroga [127210] (ulepszenie 1) — opis] [WhenUse] 현재 생존한 아군 2명 당 기본 위력 +6 (최대 12)\n[OnSucceedEvade] [Breath] 3 얻음\n[EndBattle] [Breath] 횟수 2 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127210].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [OnSucceedEvade], [Breath], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] Base Power +6 for every 2 surviving ally (max 12)\n[OnSucceedEvade] Gain 3 [Breath]\n[EndBattle] Gain +2 [Breath] Count
   PL: [WhenUse] Moc bazowa +6 za każdych 2 obecnie żyjących sojuszników (maks. 12)\n[OnSucceedEvade] Zyskuje: [Breath] 3\n[EndBattle] Zyskuje: [Breath] (licznik +2)
352. [Umiejętność wroga [9102506] (ulepszenie 1) — nazwa] 진진종참
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].name
   limit: do 40 znaków
   EN: True Decapitation Deathblow
   PL: Ostateczne Ścięcie
353. [Umiejętność wroga [9102506] (ulepszenie 1) — opis] [StartBattle] 이 스킬이 종료되기 전까지 체력이 1 이하가 되지 않음.\n[WhenUse] [AttackUp] 10 얻음\n[WhenUse] [Enhancement] 5 얻음\n[WhenUse] [AttackDmgUp] 10 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse], [AttackUp], [Enhancement], [AttackDmgUp], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] HP does not drop below 1 before this Skill ends.\n[WhenUse] Gain 10 [AttackUp]\n[WhenUse] Gain 5 [Enhancement]\n[WhenUse] Gain 10 [AttackDmgUp]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] Do końca tej umiejętności HP nie spada do 1 ani niżej.\n[WhenUse] Zyskuje: [AttackUp] 10\n[WhenUse] Zyskuje: [Enhancement] 5\n[WhenUse] Zyskuje: [AttackDmgUp] 10\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
354. [Umiejętność wroga [9102506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [9102506] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [9102506] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [SipOfAlcohol] 5 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcohol]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcohol] = 한 모금 / Swig
   EN: [OnSucceedAttack] Gain 5 [SipOfAlcohol]
   PL: [OnSucceedAttack] Zyskuje: [SipOfAlcohol] 5
357. [Umiejętność wroga [9102601] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102601].levelList[level=1].name
   limit: do 40 znaków
   EN: Downward Slam
   PL: Grzmotnięcie
358. [Umiejętność wroga [9102601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [9102602] (ulepszenie 1) — nazwa] 연속 휘두르기
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102602].levelList[level=1].name
   limit: do 40 znaków
   EN: Stick Combo
   PL: Seria Zamachów
360. [Umiejętność wroga [9102602] (ulepszenie 1) — opis] [WinDuel] 피해량 +30%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal +30% damage
   PL: [WinDuel] Obrażenia +30%
361. [Umiejętność wroga [9102603] (ulepszenie 1) — nazwa] 세차게 휘두르기
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102603].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful Swing
   PL: Potężny Zamach
362. [Umiejętność wroga [9102603] (ulepszenie 1) — opis] [WinDuel] [Enhancement] 1 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Enhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WinDuel] Gain 1 [Enhancement]
   PL: [WinDuel] Zyskuje: [Enhancement] 1
363. [Umiejętność wroga [9102603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 1 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: [Burst] 1
364. [Umiejętność wroga [9102603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 363 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [9102603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 363 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [9102604] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102604].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
367. [Umiejętność wroga [9102605] (ulepszenie 1) — nazwa] 성장
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].name
   limit: do 40 znaków
   EN: Growth
   PL: Wzrost
368. [Umiejętność wroga [9102605] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
369. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] (licznik +2)
371. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 3
373. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] (licznik +3)
375. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 피해량 +20%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal +20% damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +20%
377. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 피해량 +50%
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal +50% damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +50%
379. [Umiejętność wroga [115905] (ulepszenie 1) — nazwa] 부령술(符靈術) - 사기 폭주
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].name
   limit: do 50 znaków
   EN: Spirit Talisman School - Vilerage
   PL: Sztuka Duchowych Talizmanów - Szał Złej Energii
380. [Umiejętność wroga [115905] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 4당, 최종 위력 +1 (최대 4)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해, 효과로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 4 [Burst] on target (max 4)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Burst] celu (maks. 4)\n[DefeatDuel] Obrażenia -50%, a obrażenia i efekty tej umiejętności nie przełamują celu
381. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [OminousTalisman] 10 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [OminousTalisman]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [OminousTalisman] = 불길한 부적 / Omen Talisman
   EN: [OnSucceedAttack] Inflict 10 [OminousTalisman]
   PL: [OnSucceedAttack] Nakłada: [OminousTalisman] 10
384. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [OminousTalisman] 10 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Umiejętność wroga [115905] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [OminousTalisman] 전부 소모
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [OminousTalisman]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [OminousTalisman] = 불길한 부적 / Omen Talisman
   EN: [UnBrokenCoinOnSucceedAttack] Remove all [OminousTalisman] on target
   PL: [UnBrokenCoinOnSucceedAttack] Zużywa cały efekt [OminousTalisman] celu
389. [Umiejętność wroga [115706] (ulepszenie 1) — nazwa] 이야..
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115706].levelList[level=1].name
   limit: do 40 znaków
   EN: Oh, damn...
   PL: Ej…
390. [Umiejętność wroga [115706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Umiejętność wroga [115706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
392. [Umiejętność wroga [115707] (ulepszenie 1) — nazwa] 이런 병정 놀이 같은..
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115707].levelList[level=1].name
   limit: do 50 znaków
   EN: What is this foolish pretend-fight?
   PL: Co to za zabawa w żołnierzyki…
393. [Umiejętność wroga [115707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
394. [Umiejętność wroga [115708] (ulepszenie 1) — nazwa] ...
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].name
   limit: do 40 znaków
   EN: ...
   PL: …
395. [Umiejętność wroga [115708] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과가 3개 이상이면, 기본 위력 +1\n[WhenUse] 대상의 [Burst] 6당, 코인 위력 +1 (최대 2)\n[DefeatDuel] [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] If target has 3+ types of negative effects, Base Power +1\n[WhenUse] Coin Power +1 for every 6 [Burst] on target (max 2)\n[DefeatDuel] Gain 1 [Vulnerable]
   PL: [WhenUse] Jeśli cel ma co najmniej 3 negatywne efekty: moc bazowa +1\n[WhenUse] Moc monety +1 za każde 6 punktów efektu [Burst] celu (maks. 2)\n[DefeatDuel] Zyskuje: [Vulnerable] 1
396. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 1, efekt 3 — opis] 정신력 5 피해
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: Deal 5 SP damage
   PL: 5 pkt obrażeń Poczytalności
399. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
401. [Umiejętność wroga [115708] (ulepszenie 1) — moneta 2, efekt 3 — opis] 정신력 5 피해
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115708].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność wroga [115709] (ulepszenie 1) — nazwa] 애들 장난하나?
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115709].levelList[level=1].name
   limit: do 40 znaków
   EN: What's this Child's Play?
   PL: Dziecinada jakaś?
403. [Umiejętność wroga [115709] (ulepszenie 1) — opis] [WhenUse] 정신력 15 회복\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 기본 위력 +1
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115709].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 15 SP\n[WhenUse] If target has 3+ types of negative effects, Base Power +1
   PL: [WhenUse] Odzyskuje 15 pkt Poczytalności\n[WhenUse] Jeśli cel ma co najmniej 3 negatywne efekty: moc bazowa +1
404. [Umiejętność wroga [115709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [Umiejętność wroga [115709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [cultivation] Umiejętności wrogów / Anomalii — Skills_Enemy-cultivation
- grupa rozdziału/trybu: `cultivation` · plik: `Skills_Enemy-cultivation.json`

406. [Umiejętność wroga [9021501] (ulepszenie 1) — nazwa] 신장수(伸長手)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021501].levelList[level=1].name
   limit: do 40 znaków
   EN: Elongating Palm
   PL: Wydłużająca się Dłoń
407. [Umiejętność wroga [9021501] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 10 당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021501].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Coin Power +1 for every 10 ([Breath] on self + [Burst] on target) (max 2)\n[WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Moc monety +1 za każde 10 punktów sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +2)
408. [Umiejętność wroga [9021501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 4
409. [Umiejętność wroga [9021501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [BurstPoison], inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Jeśli cel ma efekt [BurstPoison], nakłada: [Burst] (licznik +2)
410. [Umiejętność wroga [9021502] (ulepszenie 1) — nazwa] 사관완(蛇貫腕)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021502].levelList[level=1].name
   limit: do 40 znaków
   EN: Puncturing Serpent Arm
   PL: Ramię Przebijającego Węża
411. [Umiejętność wroga [9021502] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 3)
   PL: [WhenUse] Moc monety +1 za każde 8 punktów sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 3)
412. [Umiejętność wroga [9021502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność wroga [9021502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność wroga [9021502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 2 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [BurstPoison], inflict 2 [Burst]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [BurstPoison], nakłada: [Burst] 2
415. [Umiejętność wroga [9021503] (ulepszenie 1) — nazwa] 은격관사(隱擊貫蛇)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].name
   limit: do 40 znaków
   EN: Serpent's Concealed Puncture
   PL: Ukryte Pchnięcie Węża
416. [Umiejętność wroga [9021503] (ulepszenie 1) — opis] 자신에게 [SnakeStance], 대상에게 [BurstPoison]이 있다면 합 불가 스킬이 됨\n자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 4 당 코인 위력 +1 (최대 10)\n[WinDuel] [Burst] 횟수 2, 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [SnakeStance], [BurstPoison], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If this unit has [SnakeStance] and target has [BurstPoison], this Skill becomes an Unclashable Skill\nCoin Power +1 for every 4 ([Breath] on self + [Burst] on target) (max 10)\n[WinDuel] Inflict +2 [Burst] Count and gain +2 [Breath] Count
   PL: Jeśli ma efekt [SnakeStance], a cel efekt [BurstPoison], staje się umiejętnością, z którą nie można podjąć starcia\nMoc monety +1 za każde 4 punkty sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 10)\n[WinDuel] Nakłada: [Burst] (licznik +2). Zyskuje: [Breath] (licznik +2)
417. [Umiejętność wroga [9021503] (ulepszenie 1) — moneta 1, efekt 1 — opis] 자신의 [SnakeStance]당, 피해량 +25% (최대 50%)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SnakeStance]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm
   EN: Deal +25% damage for every [SnakeStance] on self (max 50%)
   PL: Obrażenia +25% za każdy punkt efektu [SnakeStance] na sobie (maks. 50%)
418. [Umiejętność wroga [9021503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [SnakeStance]당 [BurstPoison] 3 소모 (턴 당 최대 5)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Consume 3 [BurstPoison] for every [SnakeStance] on self (max 5 per turn)
   PL: [OnSucceedAttack] Za każdy punkt efektu [SnakeStance] na sobie zużywa: [BurstPoison] 3 (maks. 5 na turę)
419. [Umiejętność wroga [9021503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 8 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 8 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 8
420. [Umiejętność wroga [9021503] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [BurstPoison] 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [BurstPoison]
421. [Umiejętność wroga [9021504] (ulepszenie 1) — nazwa] 기회를 보지
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021504].levelList[level=1].name
   limit: do 40 znaków
   EN: Eyeing for a Chance
   PL: Wyczekiwanie Okazji
422. [Umiejętność wroga [9021504] (ulepszenie 1) — opis] [CanDuelGuard]\n[WhenUse] 대상의 [Burst] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] [SnakeStance] 3 얻음 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021504].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WhenUse], [Burst], [SnakeStance]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [SnakeStance] = 사완 / Serpent Arm
   EN: [CanDuelGuard]\n[WhenUse] Coin Power +1 for every 4 [Burst] on target (max 2)\n[WhenUse] Gain 3 [SnakeStance] (once per Skill)
   PL: [CanDuelGuard]\n[WhenUse] Moc monety +1 za każde 4 punkty efektu [Burst] celu (maks. 2)\n[WhenUse] Zyskuje: [SnakeStance] 3 (1 raz na umiejętność)
423. [Umiejętność wroga [9021504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność wroga [9021601] (ulepszenie 1) — nazwa] 신장완(伸長腕)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021601].levelList[level=1].name
   limit: do 40 znaków
   EN: Elongating Arm
   PL: Wydłużające się Ramię
425. [Umiejętność wroga [9021601] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 10 당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021601].levelList[level=1].desc
   (powtórzenie elementu 407 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Umiejętność wroga [9021601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [Umiejętność wroga [9021601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [9021602] (ulepszenie 1) — nazwa] 사감완(蛇噛腕)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021602].levelList[level=1].name
   limit: do 40 znaków
   EN: Gnawing Serpent Arm
   PL: Ramię Kąsającego Węża
429. [Umiejętność wroga [9021602] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021602].levelList[level=1].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Umiejętność wroga [9021602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność wroga [9021602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Umiejętność wroga [9021602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [BurstPoison], inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Jeśli cel ma efekt [BurstPoison], nakłada: [Burst] (licznik +1)
433. [Umiejętność wroga [9021603] (ulepszenie 1) — nazwa] 음격관사(陰擊貫蛇)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].name
   limit: do 40 znaków
   EN: Serpent's Shadowed Puncture
   PL: Cieniste Pchnięcie Węża
434. [Umiejętność wroga [9021603] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 4)\n[WinDuel] [Burst] 횟수 2 증가\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 4)\n[WinDuel] Inflict +2 [Burst] Count\n[WinDuel] Gain +2 [Breath] Count
   PL: [WhenUse] Moc monety +1 za każde 8 punktów sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 4)\n[WinDuel] Nakłada: [Burst] (licznik +2)\n[WinDuel] Zyskuje: [Breath] (licznik +2)
435. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BurstPoison] 부여 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison] next turn (once per Skill)
   PL: [OnSucceedAttack] Nakłada na następną turę: [BurstPoison] (1 raz na umiejętność)
437. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신에게 [SnakeStance]이 있으면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm
   EN: [OnSucceedAttack] If this unit has [SnakeStance], Reuse this Coin once (once per Skill)
   PL: [OnSucceedAttack] Jeśli ma efekt [SnakeStance], ta moneta jest użyta ponownie 1 raz (1 raz na umiejętność)
439. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 2, efekt 3 — opis] - 재사용 코인의 피해량 -70%
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: - The Reused Coin deals -70% damage
   PL: - Obrażenia ponownie użytej monety -70%
440. [Umiejętność wroga [9021604] (ulepszenie 1) — nazwa] 기회를 찾지
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021604].levelList[level=1].name
   limit: do 40 znaków
   EN: Observe for a Chance
   PL: Szukanie Okazji
441. [Umiejętność wroga [9021604] (ulepszenie 1) — opis] [CanDuelGuard]\n[WhenUse] 대상의 [Burst] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] [SnakeStance] 3 얻음 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021604].levelList[level=1].desc
   (powtórzenie elementu 422 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność wroga [9021604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [9102301] (ulepszenie 1) — nazwa] 변형신완(變形伸腕)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].name
   limit: do 40 znaków
   EN: Mutated Elongating Arm
   PL: Zmutowane Wydłużające się Ramię
444. [Umiejętność wroga [9102301] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 10 당 코인 위력 +1 (최대 2)\n[WinDuel] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 10 ([Breath] on self + [Burst] on target) (max 2)\n[WinDuel] Gain +3 [Breath] Count
   PL: [WhenUse] Moc monety +1 za każde 10 punktów sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 2)\n[WinDuel] Zyskuje: [Breath] (licznik +3)
445. [Umiejętność wroga [9102301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [9102301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [9102301] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Umiejętność wroga [9102301] (ulepszenie 1) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] 자신에게 [Breath]이 10 이상 있으면, [SnakeStance] 1 얻고 코인 1회 재사용 (스킬당 1회, 턴 당 [SnakeStance] 최대 획득량: 2)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102301].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Breath], [SnakeStance]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise; [SnakeStance] = 사완 / Serpent Arm
   EN: [CriticalOnSucceedAttack] If this unit has 10+ [Breath], gain 1 [SnakeStance] and Reuse Coin once (once per Skill; can gain up to 2 [SnakeStance] per turn)
   PL: [CriticalOnSucceedAttack] Jeśli [Breath] na sobie wynosi co najmniej 10, zyskuje: [SnakeStance] 1, a moneta jest użyta ponownie 1 raz (1 raz na umiejętność; maks. zysk efektu [SnakeStance] na turę: 2)
449. [Umiejętność wroga [9102302] (ulepszenie 1) — nazwa] 사신장완(蛇伸長腕)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].name
   limit: do 40 znaków
   EN: Elongating Serpent Arm
   PL: Wydłużające się Wężowe Ramię
450. [Umiejętność wroga [9102302] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)\n[BeforeAttack] 자신에게 [SnakeStance]이 있으면, 공격 가중치 2 증가\n- [WideAreaRampage] 스킬이 됨.\n- 같은 대상을 공격했을 경우, 대상의 [Burst] 횟수가 2 이하면, [Burst] 횟수 1 증가, [BurstPoison] 1 소모\n[WinDuel] 모든 대상에게 [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [BeforeAttack], [SnakeStance], [WideAreaRampage], [BurstPoison], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SnakeStance] = 사완 / Serpent Arm; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 3)\n[BeforeAttack] If this unit has [SnakeStance], gain +2 Atk Weight\n- Becomes a [WideAreaRampage] Skill\n- When attacking the same target, if target has 2 or fewer [Burst] Count, inflict +1 [Burst] Count and consume 1 [BurstPoison]\n[WinDuel] Inflict +1 [Burst] Count on all targets
   PL: [WhenUse] Moc monety +1 za każde 8 punktów sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 3)\n[BeforeAttack] Jeśli ma efekt [SnakeStance]: waga ataku +2\n- Staje się umiejętnością z efektem [WideAreaRampage].\n- Przy ataku na ten sam cel, jeśli [Burst] celu ma licznik 2 lub mniej, nakłada: [Burst] (licznik +1) i zużywa: [BurstPoison] 1\n[WinDuel] Nakłada na wszystkie cele: [Burst] (licznik +1)
451. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
453. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [9102302] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [9102303] (ulepszenie 1) — nazwa] 사첨관극(蛇尖貫極)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].name
   limit: do 40 znaków
   EN: Serpent's Keenlance
   PL: Wężowa Włócznia
458. [Umiejętność wroga [9102303] (ulepszenie 1) — opis] 자신에게 [SnakeStance], 대상에게 [BurstPoison]이 있다면 합 불가 스킬이 됨\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 4 당 코인 위력 +1 (최대 10)\n[WinDuel] [Burst] 횟수 2, 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [SnakeStance], [BurstPoison], [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If this unit has [SnakeStance] and target has [BurstPoison], this Skill becomes an Unclashable Skill\n[WhenUse] Coin Power +1 for every 4 ([Breath] on self + [Burst] on target) (max 10)\n[WinDuel] Inflict +2 [Burst] Count and gain +3 [Breath] Count
   PL: Jeśli ma efekt [SnakeStance], a cel efekt [BurstPoison], staje się umiejętnością, z którą nie można podjąć starcia\n[WhenUse] Moc monety +1 za każde 4 punkty sumy mocy efektu [Breath] na sobie i mocy efektu [Burst] celu (maks. 10)\n[WinDuel] Nakłada: [Burst] (licznik +2). Zyskuje: [Breath] (licznik +3)
459. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 1 — opis] 자신에게 [SnakeStance]이 있으면, 피해량 +100%
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SnakeStance]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm
   EN: If this unit has [SnakeStance], deal +100% damage
   PL: Jeśli ma efekt [SnakeStance]: obrażenia +100%
460. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [SnakeStance]당 [BurstPoison] 5 소모 (턴 당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Consume 5 [BurstPoison] for every [SnakeStance] on self (once per turn)
   PL: [OnSucceedAttack] Za każdy punkt efektu [SnakeStance] na sobie zużywa: [BurstPoison] 5 (1 raz na turę)
461. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 10 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 10 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 10
462. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [BurstPoison] 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 420 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność wroga [9102304] (ulepszenie 1) — nazwa] 기회를 노리지
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102304].levelList[level=1].name
   limit: do 40 znaków
   EN: Wait for a Chance
   PL: Czyhanie na Okazję
464. [Umiejętność wroga [9102304] (ulepszenie 1) — opis] [CanDuelGuard]\n[WhenUse] 대상의 [Burst] 4당, 코인 위력 +1 (최대 3)\n[WhenUse] [SnakeStance] 3 얻음 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102304].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WhenUse], [Burst], [SnakeStance]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [SnakeStance] = 사완 / Serpent Arm
   EN: [CanDuelGuard]\n[WhenUse] Coin Power +1 for every 4 [Burst] on target (max 3)\n[WhenUse] Gain 3 [SnakeStance] (once per Skill)
   PL: [CanDuelGuard]\n[WhenUse] Moc monety +1 za każde 4 punkty efektu [Burst] celu (maks. 3)\n[WhenUse] Zyskuje: [SnakeStance] 3 (1 raz na umiejętność)
465. [Umiejętność wroga [9102304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [cultivation] Pasywka wroga: Passives_Abnormality-cultivation
- plik gry: `Passives_Abnormality-cultivation.json`

466. [[cultivation] Pasywka wroga [124701] — nazwa] 전 흑수 - 오 필두
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124701].name
   limit: do 40 znaków
   EN: Former Heishou - Wu Adept
   PL: Były Heishou - Przodownik Gałęzi Wu
467. [[cultivation] Pasywka wroga [124701] — opis] 스테이지 시작 시 정신력이 -15로 감소하고, [LegStrengthHorse] 3, [CrazyWei] 1 얻음\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Burst] 효과를 발동하지 않음 (횟수 차감 없음)\n\n흐트러진 적에게 피해량 +50%
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124701].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [LegStrengthHorse], [CrazyWei], [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [SuperCoin]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [CrazyWei] = 광폭화 / Berserking; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Encounter Start: reset this unit's SP to -15 and gain 3 [LegStrengthHorse] and 1 [CrazyWei]\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nIf this unit hits with a Cracked [SuperCoin], it does not activate the target's [Burst] effect (does not consume Count either)\n\nDeal +50% damage against Staggered enemies
   PL: Na początku etapu Poczytalność spada do -15, zyskuje: [LegStrengthHorse] 3, [CrazyWei] 1\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50% (z zaokrągleniem w dół)\n\nTrafienie zniszczoną własną monetą typu [SuperCoin] nie wywołuje efektu [Burst] celu (licznik nie spada)\n\nObrażenia zadawane przełamanym wrogom +50%
468. [[cultivation] Pasywka wroga [124702] — nazwa] 짓밟아서… 으깨드리겠습니다
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124702].name
   limit: do 60 znaków
   EN: I will trample... and crush you to mulch
   PL: Stratuję… i zmiażdżę na miazgę
469. [[cultivation] Pasywka wroga [124702] — opis] 자신에게 [LegStrengthHorse]가 있으면, [VibrationExplosion]을 적중 시킬 때 마다 대상이 메인 타겟이면 [ConcussionWei]을 1 부여함
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124702].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [LegStrengthHorse], [VibrationExplosion], [ConcussionWei]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ConcussionWei] = 뇌진탕 / Concussion
   EN: If this unit has [LegStrengthHorse], inflict 1 [ConcussionWei] against the main target when this unit triggers [VibrationExplosion] against the main target
   PL: Jeśli ma efekt [LegStrengthHorse], przy każdym trafieniu z efektem [VibrationExplosion] nakłada na główny cel: [ConcussionWei] 1
470. [[cultivation] Pasywka wroga [124703] — nazwa] 혼비중천(魂飛中天)
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124703].name
   limit: do 40 znaków
   EN: Soul Lost in Daylight (魂飛中天)
   PL: Dusza Ulatuje w Biały Dzień
471. [[cultivation] Pasywka wroga [124703] — opis] 자신에게 [LegStrengthHorse]가 있으면, [Vibration]이 없는 대상에게 [VibrationExplosion] 효과가 있는 코인 적중시 [ReboundWei] 1 획득 ([ReboundWei]이 최댓값이라면 획득하지 않음)\n\n턴 종료 시 자신의 [ReboundWei]이 최댓값이라면 전부 소모하고 다음 턴에 [LegStrengthHorse]1 감소
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124703].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [LegStrengthHorse], [Vibration], [VibrationExplosion], [ReboundWei]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ReboundWei] = 반동 / Recoiling
   EN: If this unit has [LegStrengthHorse], gain 1 [ReboundWei] when hitting with a Skill that triggers [VibrationExplosion] against targets without [Vibration] (does not gain any [ReboundWei] if its Stack is already maxed)\n\nTurn End: if this unit's [ReboundWei] Stack is maxed, consume all of it; then, lose 1 [LegStrengthHorse] next turn
   PL: Jeśli ma efekt [LegStrengthHorse], przy trafieniu celu bez efektu [Vibration] monetą z efektem [VibrationExplosion] zyskuje: [ReboundWei] 1 (nie zyskuje, gdy [ReboundWei] ma wartość maksymalną)\n\nJeśli na koniec tury [ReboundWei] na sobie ma wartość maksymalną, zużywa go w całości, a w następnej turze [LegStrengthHorse] -1
472. [[cultivation] Pasywka wroga [124704] — nazwa] 그 더러운 비늘 하나 남지 않도록…
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124704].name
   limit: do 70 znaków
   EN: I'll scrape every filthy scale off your skin...
   PL: Nie zostawię ani jednej plugawej łuski…
473. [[cultivation] Pasywka wroga [124704] — opis] 턴 시작 시 자신의 속도 2 당 [AttackUp] 1 얻음 (최대 2)\n자신의 속도가 5 이상이면, 추가로 [SlashDamageUp] 1, [HitDamageUp] 1 얻음
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124704].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [SlashDamageUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn Start: gain 1 [AttackUp] for every 2 Speed this unit has (max 2)\nAt 5+ Speed, gain 1 [SlashDamageUp] and 1 [HitDamageUp] as well
   PL: Na początku tury za każde 2 punkty własnej szybkości zyskuje: [AttackUp] 1 (maks. 2)\nJeśli własna szybkość wynosi co najmniej 5, zyskuje dodatkowo: [SlashDamageUp] 1, [HitDamageUp] 1
474. [[cultivation] Pasywka wroga [124705] — nazwa] 감히 이곳이 어디라고…!
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124705].name
   limit: do 40 znaków
   EN: Intrepid trespasser...!
   PL: Jak śmiesz tu wkraczać…!
475. [[cultivation] Pasywka wroga [124705] — opis] 합에서 졌을 경우 합을 진행했던 대상의 코인이 더하기 코인이라면 대상의 정신력 5 회복 시키거나, 빼기 코인이라면 대상의 정신력 5 감소 시키고(정신력이 -40 이하라면 이 효과를 받지 않음) 대상이 사용했던 스킬 속성의 E.G.O 자원 +2. (턴 당 3회 발동)\n- 해당 스킬이 분노 혹은 탐식 속성 스킬이라면 가장 부족한 E.G.O 자원 추가로 +2.
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124705].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Clash Lose: if the target's Coin was a Plus Coin, target heals 5 SP; if the target's Coin was a Minus Coin, target loses 5 SP (does not activate if the target's SP is at -40 or less). Then, give 2 E.G.O resources to the Affinity of the Skill the target used (3 times per turn)\n- If the Skill's Affinity was Wrath or Gluttony, give 2 E.G.O resources of the least-owned Affinities as well
   PL: Po przegranym starciu, jeśli moneta celu, z którym toczyło się starcie, jest Monetą Dodatnią, cel odzyskuje 5 pkt Poczytalności; jeśli jest Monetą Ujemną, cel traci 5 pkt Poczytalności (bez tego efektu, gdy Poczytalność wynosi -40 lub mniej); zasoby E.G.O typu umiejętności użytej przez cel +2. (3 razy na turę)\n- Jeśli była to umiejętność typu Gniew lub Obżarstwo, dodatkowo +2 najsłabiej zgromadzonych zasobów E.G.O.
476. [[cultivation] Pasywka wroga [127201] — nazwa] 그간의 피해
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127201].name
   limit: do 40 znaków
   EN: Damage Taken
   PL: Dotychczasowe Obrażenia
477. [[cultivation] Pasywka wroga [127201] — opis] 전투 중 피해를 입었을 때, 해당 턴동안 가하는 피해량 +20%\n전투 중 합 패배시 해당 스킬로부터 받는 피해량 +15%
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127201].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When taking damage during the combat phase: +20% damage for the turn\nDuring the combat phase: On Clash Lose, take +15% damage from the Skill
   PL: Po otrzymaniu obrażeń w walce zadawane obrażenia +20% do końca tej tury\nPo przegranym starciu w walce obrażenia otrzymywane od tej umiejętności +15%
478. [[cultivation] Pasywka wroga [127202] — nazwa] 만취 수행
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127202].name
   limit: do 40 znaków
   EN: Plastered Training
   PL: Pijacki Trening
479. [[cultivation] Pasywka wroga [127202] — opis] 자신의 잃은 체력 1%당 가하는 피해량 +2% (최대 100%)
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127202].desc
   limit: do 120 znaków
   EN: Deal +2% damage for every 1% missing HP on self (max 100%)
   PL: Zadawane obrażenia +2% za każdy 1% utraconego HP (maks. 100%)
480. [[cultivation] Pasywka wroga [127203] — nazwa] 술과 함께라면 아무것도 두려울 것이 없지
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127203].name
   limit: do 80 znaków
   EN: I've got nothing to fear with a bottle of wine by my side
   PL: Z Trunkiem u Boku Niczego się nie Boję
481. [[cultivation] Pasywka wroga [127203] — opis] 턴 시작 시 자신의 [SipOfAlcoholJin]이 최대 값이라면 2 소모하고 [DrunkAwakening]을 획득함
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127203].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SipOfAlcoholJin], [DrunkAwakening]
   znaczenie tagów: [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkAwakening] = 정신 각성 / Mental Awakening
   EN: Turn Start: at max [SipOfAlcoholJin] Stack, consume 2 of its Stack and gain [DrunkAwakening]
   PL: Na początku tury, jeśli [SipOfAlcoholJin] ma maks. wartość, zużywa 2 i zyskuje: [DrunkAwakening]
482. [[cultivation] Pasywka wroga [127204] — nazwa] 취수야객
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127204].name
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [[cultivation] Pasywka wroga [127204] — opis] 스테이지 시작 시 정신력이 10으로 증가함\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n수감자에게 받는 피해량 -30%\n\n전 턴에 [SipOfAlcoholJin]을 2 이상 얻었다면 턴 시작 시 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n페이즈 변환 시 자신이 흐트러짐 상태라면 해제함
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127204].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [SipOfAlcoholJin]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: Encounter Start: reset this unit's SP to 10\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nTake -30% damage from Sinners\n\nIf this unit gained 2 or more [SipOfAlcoholJin] last turn, heal 5 SP for every 10% missing HP at Turn Start (max 40)\n\nWhen entering a new phase, if this unit is Staggered, recover from Stagger
   PL: Na początku etapu Poczytalność rośnie do 10\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50% (z zaokrągleniem w dół)\n\nObrażenia otrzymywane od Grzeszników -30%\n\nJeśli w poprzedniej turze zyskano co najmniej 2 [SipOfAlcoholJin], na początku tury odzyskuje 5 pkt Poczytalności za każde 10% utraconego HP (maks. 40)\n\nPrzy zmianie fazy wychodzi ze stanu przełamania
484. [[cultivation] Pasywka wroga [127205] — nazwa] 혈적성하(血滴成河)
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127205].name
   limit: do 40 znaków
   EN: River of Blooddrops (血滴成河)
   PL: Z Kropel Krwi Rzeka
485. [[cultivation] Pasywka wroga [127205] — opis] 턴 종료 시 [Laceration]이 10 이상인 적이 한 명이라도 있을 경우 발동함\n[Laceration]을 가지고 있는 적에게 [Laceration] 5 당 [DrunkBlood]를 1 부여함 (적 당 3회)
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127205].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DrunkBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Activates if at least 1 enemy has 10+ [Laceration] at Turn End\nAgainst enemies with [Laceration], inflict 1 [DrunkBlood] for every 5 [Laceration] they have (3 times per enemy)
   PL: Aktywuje się, jeśli na koniec tury choć jeden wróg ma efekt [Laceration] co najmniej 10\nNakłada na wrogów z efektem [Laceration]: [DrunkBlood] 1 za każde 5 punktów [Laceration] (3 razy na wroga)
486. [[cultivation] Pasywka wroga [124801] — nazwa] 대련 종료
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124801].name
   limit: do 40 znaków
   EN: Sparring Complete
   PL: Koniec Sparingu
487. [[cultivation] Pasywka wroga [124801] — opis] 자신의 체력이 20% 미만으로 감소하면, 전투 종료
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124801].desc
   limit: do 120 znaków
   EN: Ends Encounter when this unit's HP drops below 20%
   PL: Gdy HP spadnie poniżej 20%, walka się kończy
488. [[cultivation] Pasywka wroga [124901] — nazwa] 회로 반전
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124901].name
   limit: do 40 znaków
   EN: Reversed Circuitry
   PL: Odwrócone Obwody
489. [[cultivation] Pasywka wroga [124901] — opis] 턴 시작시 자신의 [Charge] 횟수가 10 미만이면, 자신의 최대 체력의 5%를 소모하여 [Charge] 횟수 5 얻음\n턴 종료시 자신의 [Charge] 횟수가 15 이상이면, [Charge] 횟수를 5 소모하여 자신의 최대 체력의 5% 회복
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124901].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn Start: at less than 10 [Charge] Count, consume 5% HP on self to gain +5 [Charge] Count\nTurn End: at 15+ [Charge] Count, consume 5 [Charge] Count to heal 5% HP on self
   PL: Na początku tury, jeśli [Charge] ma licznik poniżej 10, zużywa 5% maks. HP i zyskuje: [Charge] (licznik +5)\nNa koniec tury, jeśli [Charge] ma licznik co najmniej 15, zużywa: [Charge] (licznik 5) i odzyskuje 5% maks. HP
490. [[cultivation] Pasywka wroga [125001] — nazwa] 조금 내려놓은 짐
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125001].name
   limit: do 40 znaków
   EN: Slightly Relieved Burdens
   PL: Nieco Lżejsze Brzemię
491. [[cultivation] Pasywka wroga [125001] — opis] 턴 시작시 정신력 5 회복\n턴 시작시 자신의 정신력이 20 이상이면, [Enhancement] 1 얻음
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn Start: heal 5 SP\nTurn Start: at 20+ SP, gain 1 [Enhancement]
   PL: Na początku tury odzyskuje 5 pkt Poczytalności\nNa początku tury, przy Poczytalności min. 20, zyskuje: [Enhancement] 1
492. [[cultivation] Pasywka wroga [125002] — nazwa] 책임의 무게
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125002].name
   limit: do 40 znaków
   EN: Burden of Responsibility
   PL: Ciężar Odpowiedzialności
493. [[cultivation] Pasywka wroga [125002] — opis] 이번 전투에서 자신의 체력이 최대 체력의 절반 이하가 되면, 다음 턴부터 매 턴 [AttackDmgUp] 2 얻음
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125002].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If this unit's HP drops below 50% or less in this Encounter, starting from the next turn, gain 2 [AttackDmgUp] every turn
   PL: Jeśli w tej walce HP spadnie do połowy maks. HP lub niżej, od następnej tury co turę zyskuje: [AttackDmgUp] 2
494. [[cultivation] Pasywka wroga [125101] — nazwa] 공포정치
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125101].name
   limit: do 40 znaków
   EN: Rule by Fear
   PL: Rządy Strachu
495. [[cultivation] Pasywka wroga [125101] — opis] 대상의 정신력이 0 미만이면, 0보다 낮은 정신력 1 당 가하는 피해량 +3%
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125101].desc
   limit: do 150 znaków
   EN: If the target has less than 0 SP: deal even more damage the further the target's SP is from 0 (+3% damage per 1 SP)
   PL: Jeśli Poczytalność celu jest poniżej 0: obrażenia +3% za każdy punkt Poczytalności poniżej 0
496. [[cultivation] Pasywka wroga [125102] — nazwa] 재밌을 것 같지 않나?
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125102].name
   limit: do 50 znaków
   EN: It's going to be so much fun, hmm?
   PL: Będzie zabawnie, nie sądzisz?
497. [[cultivation] Pasywka wroga [125102] — opis] 모든 대상이 부정적인 효과를 얻을 때마다, [AttackUp] 1, [DefenseUp] 1 얻음
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Gain 1 [AttackUp] and 1 [DefenseUp] every time any target gains a negative effect
   PL: Za każdym razem, gdy dowolny cel otrzymuje efekt negatywny, zyskuje: [AttackUp] 1, [DefenseUp] 1
498. [[cultivation] Pasywka wroga [125103] — nazwa] 비틀린 의지
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125103].name
   limit: do 40 znaków
   EN: Twisted Determination
   PL: Wypaczona Wola
499. [[cultivation] Pasywka wroga [125103] — opis] 합 승리 시, 정신력 5 회복\n합 패배 시, [Enhancement] 1 얻음
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=125103].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: On Clash Win, heal 5 SP\nOn Clash Lose, gain 1 [Enhancement]
   PL: Po wygranym starciu odzyskuje 5 pkt Poczytalności\nPo przegranym starciu zyskuje: [Enhancement] 1

## [cultivation] Pasywka wroga: Passives_Enemy-cultivation
- plik gry: `Passives_Enemy-cultivation.json`

500. [[cultivation] Pasywka wroga [9021501] — nazwa] 기회는 지금
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021501].name
   limit: do 40 znaków
   EN: Now's Our Chance
   PL: Teraz albo Nigdy
501. [[cultivation] Pasywka wroga [9021501] — opis] 턴동안 자신이 [BurstPoison]을 소모 시켜 수치를 0으로 만들었으면, 다음 턴에 [PenetrateDamageUp] 1 얻음 (최대 2)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021501].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [BurstPoison], [PenetrateDamageUp]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: For a turn, if this unit reduced the target's [BurstPoison] down to 0 Stack, gain 1 [PenetrateDamageUp] next turn (max 2)
   PL: Jeśli w tej turze ta jednostka, zużywając [BurstPoison], sprowadzi wartość do 0, zyskuje na następną turę: [PenetrateDamageUp] 1 (maks. 2)
502. [[cultivation] Pasywka wroga [9021502] — nazwa] 사독(蛇毒)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021502].name
   limit: do 40 znaków
   EN: Snake Venom
   PL: Wężowy Jad
503. [[cultivation] Pasywka wroga [9021502] — opis] 대상에게 [BurstPoison]이 있으면, 자신의 [SnakeStance]당 가하는 피해량 +2.5% (최대 7.5%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BurstPoison], [SnakeStance]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】; [SnakeStance] = 사완 / Serpent Arm
   EN: If target has [BurstPoison], deal +2.5% damage for every [SnakeStance] on self (max 7.5%)
   PL: Jeśli cel ma efekt [BurstPoison]: obrażenia +2,5% za każdy punkt efektu [SnakeStance] na sobie (maks. 7,5%)
504. [[cultivation] Pasywka wroga [9102301] — nazwa] 약점이 보인다
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102301].name
   limit: do 40 znaków
   EN: I See Your Weakness
   PL: Widzę Słaby Punkt
505. [[cultivation] Pasywka wroga [9102301] — opis] [WideAreaRampage] 공격을 할 때, 같은 대상을 공격했다면 피해량 +20%, 부여하는 [Burst] 위력 혹은 [Burst] 횟수 +1
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102301].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [WideAreaRampage], [Burst]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Burst] = 파열 / Rupture
   EN: When using an [WideAreaRampage] attack, when attacking the same target, deal +20% damage and inflict +1 more [Burst] Potency or Count
   PL: Przy ataku [WideAreaRampage] w ten sam cel: obrażenia +20%, nakładane [Burst]: moc lub licznik +1
506. [[cultivation] Pasywka wroga [9102302] — nazwa] 기회가 보인다
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102302].name
   limit: do 40 znaków
   EN: I Spy an Opportunity
   PL: Widzę Okazję
507. [[cultivation] Pasywka wroga [9102302] — opis] 턴동안 자신이 [BurstPoison]을 소모 시켜 수치를 0으로 만들었으면, 다음 턴에 [PenetrateDamageUp] 1 얻음 (최대 2)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102302].desc
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [[cultivation] Pasywka wroga [9102303] — nazwa] 사극독(蛇極毒)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102303].name
   limit: do 40 znaków
   EN: Snake Deathvenom
   PL: Śmiertelny Wężowy Jad
509. [[cultivation] Pasywka wroga [9102303] — opis] 대상에게 [BurstPoison]이 있으면, 자신의 [SnakeStance]당 가하는 피해량 +5% (최대 15%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102303].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BurstPoison], [SnakeStance]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】; [SnakeStance] = 사완 / Serpent Arm
   EN: If target has [BurstPoison], deal +5% damage for every [SnakeStance] on self (max 15%)
   PL: Jeśli cel ma efekt [BurstPoison]: obrażenia +5% za każdy punkt efektu [SnakeStance] na sobie (maks. 15%)
510. [[cultivation] Pasywka wroga [9102601] — nazwa] 각오
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102601].name
   limit: do 40 znaków
   EN: Determination
   PL: Determinacja
511. [[cultivation] Pasywka wroga [9102601] — opis] 흐트러짐이 풀릴 때, [Enhancement] 1 얻음
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102601].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: When recovering from Stagger, gain 1 [Enhancement]
   PL: Przy wyjściu ze stanu przełamania zyskuje: [Enhancement] 1
512. [[cultivation] Pasywka wroga [9102602] — nazwa] 수업의 성과
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].name
   limit: do 40 znaków
   EN: Fruits of Education
   PL: Owoce Nauki
513. [[cultivation] Pasywka wroga [9102602] — opis] 스테이지 입장 시, 수업으로 얻는 지/용/인의 합에 비례하여 [StudyStatSinclair] 획득
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [StudyStatSinclair]
   znaczenie tagów: [StudyStatSinclair] = 알에서 나오기 위한 몸부림 / Thrashing to Hatch
   EN: Upon entering the Stage, gain [StudyStatSinclair] based on the sum of Zhi, Yong, and Ren gained from classes
   PL: Przy wejściu na etap zyskuje [StudyStatSinclair] proporcjonalnie do sumy Mądrości, Odwagi i Dobroci zdobytych na lekcjach
514. [[cultivation] Pasywka wroga [9102603] — nazwa] 내면에 귀를 기울인다면…
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].name
   limit: do 60 znaków
   EN: If I lend my ear to the inner self...
   PL: Gdy wsłucham się w siebie…
515. [[cultivation] Pasywka wroga [9102603] — opis] 턴 시작 시, 흐트러짐 상태면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [StudySignSinclair]
   znaczenie tagów: [StudySignSinclair] = 어느 표지 / A Sign
   EN: Turn Start: if this unit is Staggered, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: Na początku tury w stanie przełamania wychodzi z niego i zyskuje efekt [StudySignSinclair] (1 raz na walkę)\n- Od tej chwili każda używana umiejętność ma Niezniszczalne Monety

## [exme] Wróg / część: Enemies-exme
- plik gry: `Enemies-exme.json`

516. [[exme] Wróg / część [1448] — nazwa] 추노꾼 - 제압
   źródło: Enemies-exme.json :: dataList[id=1448].name
   limit: do 40 znaków
   EN: Ch'unokkun - Incapacitate
   PL: Łowca zbiegów - Obezwładnienie
517. [[exme] Wróg / część [1448] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1448].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [[exme] Wróg / część [1449] — nazwa] 추노꾼 - 포박
   źródło: Enemies-exme.json :: dataList[id=1449].name
   limit: do 40 znaków
   EN: Ch'unokkun - Bind
   PL: Łowca zbiegów - Pojmanie
519. [[exme] Wróg / część [1449] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1449].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [[exme] Wróg / część [1450] — nazwa] 섬광 현상 - 임경업
   źródło: Enemies-exme.json :: dataList[id=1450].name
   limit: do 50 znaków
   EN: Flash Phenomenon - Im Gyeong-eop
   PL: Zjawisko Błysku - Im Gyeong-eop
521. [[exme] Wróg / część [1450] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1450].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [[exme] Wróg / część [1452] — nazwa] 차가운 N사 2등급 직원
   źródło: Enemies-exme.json :: dataList[id=1452].name
   limit: do 40 znaków
   EN: Icy N Corp. Class 2 Staff
   PL: Lodowaty pracownik 2. klasy N Corp.
523. [[exme] Wróg / część [1452] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1452].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [[exme] Wróg / część [1453] — nazwa] 조용한 N사 2등급 직원
   źródło: Enemies-exme.json :: dataList[id=1453].name
   limit: do 50 znaków
   EN: Reticent N Corp. Class 2 Staff
   PL: Milczący pracownik 2. klasy N Corp.
525. [[exme] Wróg / część [1453] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1453].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [[exme] Wróg / część [91057] — nazwa] 원망하는 검계 살수
   źródło: Enemies-exme.json :: dataList[id=91057].name
   limit: do 40 znaków
   EN: Hateful Blade Lineage Salsu
   PL: Mściwy zabójca Rodu Ostrza
527. [[exme] Wróg / część [91057] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=91057].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [[exme] Wróg / część [91058] — nazwa] 한 서린 검계 살수
   źródło: Enemies-exme.json :: dataList[id=91058].name
   limit: do 50 znaków
   EN: Resentful Blade Lineage Salsu
   PL: Zgorzkniały zabójca Rodu Ostrza
529. [[exme] Wróg / część [91058] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=91058].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [[exme] Wróg / część [1451] — nazwa] 심상 속 임경업
   źródło: Enemies-exme.json :: dataList[id=1451].name
   limit: do 40 znaków
   EN: Imagined Im Gyeong-eop
   PL: Wyobrażony Im Gyeong-eop
531. [[exme] Wróg / część [1451] — opis] 본체
   źródło: Enemies-exme.json :: dataList[id=1451].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [exme] Dymek bojowy: BattleSpeechBubbleDlg-exme
- plik gry: `BattleSpeechBubbleDlg-exme.json`

532. [[exme] Dymek bojowy [952SV-001] — opis] 산군도 이 칼끝 아래 두동강나리 사용시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-001].desc
   limit: do 120 znaków
   EN: 산군도 이 칼끝 아래 두동강나리 사용시
   PL: Przy użyciu: Nawet Pan Gór padnie rozpłatany pod tym ostrzem
533. [[exme] Dymek bojowy [952SV-001] — kwestia] 일휘(一揮), 필단(必斷)!
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-001].dlg
   limit: do 120 znaków
   EN: A single slash (一揮). None shall remain unsundered (必斷)!
   PL: Jedno cięcie, wszystko rozcięte!
534. [[exme] Dymek bojowy [952SV-002] — opis] 어떤 산범들의 살이든 가르리 사용시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-002].desc
   limit: do 120 znaków
   EN: 어떤 산범들의 살이든 가르리 사용시
   PL: Przy użyciu: Rozetnę ciało każdego górskiego tygrysa
535. [[exme] Dymek bojowy [952SV-002] — kwestia] 휘몰아치겠다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-002].dlg
   limit: do 120 znaków
   EN: Like a tempest.
   PL: Rozpętam nawałnicę.
536. [[exme] Dymek bojowy [952SV-003] — opis] 두정갑 스택을 모두 잃었을 때
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-003].desc
   limit: do 120 znaków
   EN: 두정갑 스택을 모두 잃었을 때
   PL: Po utracie całego efektu Brygantyna Dujeong
537. [[exme] Dymek bojowy [952SV-003] — kwestia] 잠시, 태세를… 돌보지.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-003].dlg
   limit: do 120 znaków
   EN: I shall... set my form aright.
   PL: Chwila… poprawię postawę.
538. [[exme] Dymek bojowy [952SV-004] — opis] 본국태세 - 곰 사냥으로 태세를 변경 했을 때
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-004].desc
   limit: do 120 znaków
   EN: 본국태세 - 곰 사냥으로 태세를 변경 했을 때
   PL: Po zmianie postawy na: Ojczysta Postawa - Polowanie na Niedźwiedzia
539. [[exme] Dymek bojowy [952SV-004] — kwestia] 심신일여(心身一如), 밀어 붙인다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-004].dlg
   limit: do 120 znaków
   EN: Mind and body as one (心身一如), I shall bear down upon them.
   PL: Umysł i ciało jednym. Naprę na nich.
540. [[exme] Dymek bojowy [952SV-005] — opis] 본국태세 - 범 사냥으로 태세를 변경했을 때
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-005].desc
   limit: do 120 znaków
   EN: 본국태세 - 범 사냥으로 태세를 변경했을 때
   PL: Po zmianie postawy na: Ojczysta Postawa - Polowanie na Tygrysa
541. [[exme] Dymek bojowy [952SV-005] — kwestia] 정중동(靜中動), 기회는 찰나.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-005].dlg
   limit: do 120 znaków
   EN: Silent in form, poised to act (靜中動). Opportunity lasts but for a single instant.
   PL: Ruch w bezruchu. Sposobność trwa mgnienie.
542. [[exme] Dymek bojowy [952SV-006] — opis] 전투에 김삿갓 조력자가 있을 때
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-006].desc
   limit: do 120 znaków
   EN: 전투에 김삿갓 조력자가 있을 때
   PL: Gdy w walce jest jednostka wsparcia Kim w Kapeluszu
543. [[exme] Dymek bojowy [952SV-006] — kwestia] 살피뼈 농축산 2품 무관, 절도사 임경업. 민란의 싹을 베라는 명을… 수행한다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-006].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I, Im Gyeong-eop, Second Ordinant of the Salpippyeo Agroindustries, Official of the Sword, and Military Commissioner to the Royal Court, shall uphold the command...\n... and sever the buds of rebellion before they propagate.
   PL: Oficer drugiej rangi Kombinatu Rolnego Mięso-Krew-Kość, komendant prowincji Im Gyeong-eop.\nWykonuję rozkaz… ścięcia zarodka rebelii.
544. [[exme] Dymek bojowy [952SV-007] — opis] 본국궁[살] - 살 날리기 사용시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-007].desc
   limit: do 120 znaków
   EN: 본국궁[살] - 살 날리기 사용시
   PL: Przy użyciu: Ojczysty łuk [Sal] - Wypuszczenie strzały
545. [[exme] Dymek bojowy [952SV-007] — kwestia] 편전(片箭)을 메긴다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-007].dlg
   limit: do 120 znaków
   EN: Set the pyeonjeon (片箭) upon the bowstring.
   PL: Nakładam krótką strzałę na cięciwę.
546. [[exme] Dymek bojowy [952SV-101] — opis] 턴 시작 시 검계 우두머리 뫼르소가 있을 때 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-101].desc
   limit: do 120 znaków
   EN: 턴 시작 시 검계 우두머리 뫼르소가 있을 때 (전투당 1회)
   PL: Na początku tury z Meursaultem, Przywódcą Rodu Ostrza (1 raz na walkę)
547. [[exme] Dymek bojowy [952SV-101] — kwestia] 허… 저것도 나인가? 무게를 저리 잡고 있는 걸 보니… 그 날을 겪은 후 인가.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-101].dlg
   limit: do 150 znaków
   EN: Hah... Is he supposed to be me, too? Look at him, so self-serious... Must be after that day had come to pass.
   PL: Hm… To też ja? Po tym, jak dźwiga ten ciężar… to już po tamtym dniu.
548. [[exme] Dymek bojowy [952SV-102] — opis] 본국검술 패시브 발동 시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-102].desc
   limit: do 120 znaków
   EN: 본국검술 패시브 발동 시
   PL: Po aktywacji pasywki Ojczysta szermierka
549. [[exme] Dymek bojowy [952SV-102] — kwestia] 본국검.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-102].dlg
   limit: do 120 znaków
   EN: Sword of the Homeland.
   PL: Ojczysta szermierka.
550. [[exme] Dymek bojowy [952SV-103] — opis] 육참 스킬에서 합 승리 후 공격 시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-103].desc
   limit: do 120 znaków
   EN: 육참 스킬에서 합 승리 후 공격 시
   PL: Przy ataku po wygranym starciu umiejętnością Poświęcić ciało
551. [[exme] Dymek bojowy [952SV-103] — kwestia] 살은, 베어낸다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-103].dlg
   limit: do 120 znaków
   EN: Flesh shall be split...
   PL: Ciało… rozcinam.
552. [[exme] Dymek bojowy [952SV-104] — opis] 골단 스킬로 공격 시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-104].desc
   limit: do 120 znaków
   EN: 골단 스킬로 공격 시
   PL: Przy ataku umiejętnością Zmiażdżyć kości
553. [[exme] Dymek bojowy [952SV-104] — kwestia] 그리고 뼈는, 깎는다.
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-104].dlg
   limit: do 120 znaków
   EN: Bones shall be cleft.
   PL: A kość… ociosuję.
554. [[exme] Dymek bojowy [952SV-105] — opis] 검계 소속 아군 사망 시
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-105].desc
   limit: do 120 znaków
   EN: 검계 소속 아군 사망 시
   PL: Po śmierci sojusznika z Rodu Ostrza
555. [[exme] Dymek bojowy [952SV-105] — kwestia] …또 다시, 그 일의 재현…
   źródło: BattleSpeechBubbleDlg-exme.json :: dataList[id=952SV-105].dlg
   limit: do 120 znaków
   EN: ... So the selfsame affair... repeats itself.
   PL: …Znów powtórka tamtego…

## [exme] Umiejętności wrogów / Anomalii — Skills_Abnormality-exme
- grupa rozdziału/trybu: `exme` · plik: `Skills_Abnormality-exme.json`

556. [Umiejętność wroga [144801] (ulepszenie 1) — nazwa] 오랏줄 죄기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144801].levelList[level=1].name
   limit: do 40 znaków
   EN: Constricting Ohra Bonds
   PL: Zaciskanie Powrozu
557. [Umiejętność wroga [144801] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n- 대상보다 속도가 빠르면, 자신의 [Breath] 횟수 1 추가 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144801].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Base Power +1\n[WhenUse] Gain +3 [Breath] Count\n- If this unit's Speed is faster than the target's, gain an additional +1 [Breath] Count
   PL: [WhenUse] Jeśli suma [Breath] na sobie i [Laceration] celu wynosi co najmniej 6: moc bazowa +1\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n- Przy szybkości wyższej niż u celu: [Breath] (licznik +1) dodatkowo
558. [Umiejętność wroga [144801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [144801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [144801] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ScratchesHurt] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144801].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScratchesHurt]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScratchesHurt] = 찢긴 상처 / Avulsion Wound
   EN: [OnSucceedAttack] Inflict 1 [ScratchesHurt] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ScratchesHurt] 1
561. [Umiejętność wroga [144802] (ulepszenie 1) — nazwa] 힘줄 베기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144802].levelList[level=1].name
   limit: do 40 znaków
   EN: Hamstringing
   PL: Cięcie Ścięgien
562. [Umiejętność wroga [144802] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 기본 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상보다 속도가 빠르면, [Breath] 3 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=144802].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Base Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, convert the final Coin into [SuperCoin]\n[WhenUse] Gain 2 [Breath] and +3 [Breath] Count\n[WhenUse] If this unit's Speed is faster than the target's, gain 3 [Breath]
   PL: [WhenUse] Za każde 6 pkt sumy [Breath] na sobie i [Laceration] celu: moc bazowa +1 (maks. 2)\n[WhenUse] Przy szybkości wyższej niż u celu ostatnia moneta zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +3)\n[WhenUse] Przy szybkości wyższej niż u celu zyskuje: [Breath] 3
563. [Umiejętność wroga [144802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
564. [Umiejętność wroga [144802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
565. [Umiejętność wroga [144802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ScratchesHurt] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScratchesHurt]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScratchesHurt] = 찢긴 상처 / Avulsion Wound
   EN: [OnSucceedAttack] Inflict 2 [ScratchesHurt] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ScratchesHurt] 2
566. [Umiejętność wroga [144803] (ulepszenie 1) — nazwa] 찢어베기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].name
   limit: do 40 znaków
   EN: Avulsion Slash
   PL: Cięcie Rozrywające
567. [Umiejętność wroga [144803] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음\n[WinDuel] [Breath] 2 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [SuperCoin], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]\n[WinDuel] Gain 2 [Breath]
   PL: [WhenUse] Za każde 6 pkt sumy [Breath] na sobie i [Laceration] celu: moc monety +1 (maks. 2)\n[WhenUse] Przy szybkości wyższej niż u celu wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3\n[WinDuel] Zyskuje: [Breath] 2
568. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 1 [Laceration]
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 1
570. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ScratchesHurt] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [144803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 다음 턴에 [ScratchesHurt] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [ScratchesHurt]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [ScratchesHurt] = 찢긴 상처 / Avulsion Wound
   EN: [CriticalOnSucceedAttack] Inflict 1 [ScratchesHurt] next turn
   PL: [CriticalOnSucceedAttack] Nakłada na następną turę: [ScratchesHurt] 1
574. [Umiejętność wroga [144804] (ulepszenie 1) — nazwa] 낙인찍기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144804].levelList[level=1].name
   limit: do 40 znaków
   EN: Branding
   PL: Piętnowanie
575. [Umiejętność wroga [144804] (ulepszenie 1) — opis] [TiedRope]이 부여된 대상 우선 공격\n대상보다 속도가 빠르면, 속도 차이 1당 피해량 +25% (최대 100%)\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=144804].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [TiedRope], [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [TiedRope] = 포박 / Trussed; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: Prioritizes target that has [TiedRope]\nIf this unit's Speed is faster than the target's, deal +25% damage for every Speed difference (max 100%)\n[WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)
   PL: Atakuje najpierw cel z efektem [TiedRope]\nPrzy szybkości wyższej niż u celu: obrażenia +25% za każdy punkt różnicy (maks. 100%)\n[WhenUse] Za każde 6 pkt sumy [Breath] na sobie i [Laceration] celu: moc monety +1 (maks. 2)
576. [Umiejętność wroga [144804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Umiejętność wroga [144804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Umiejętność wroga [144804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Umiejętność wroga [144805] (ulepszenie 1) — nazwa] 도주 차단
   źródło: Skills_Abnormality-exme.json :: dataList[id=144805].levelList[level=1].name
   limit: do 40 znaków
   EN: Escape Cutoff
   PL: Odcięcie Ucieczki
580. [Umiejętność wroga [144805] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 기본 위력 +1 (최대 2)\n[WhenUse] [Breath] 3 얻음\n[WinDuel] [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144805].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Breath], [Laceration], [WinDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n[WhenUse] Base Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] Gain 3 [Breath]\n[WinDuel] Gain +3 [Breath] Count
   PL: [DuelCounter]\n[WhenUse] Za każde 6 pkt sumy [Breath] na sobie i [Laceration] celu: moc bazowa +1 (maks. 2)\n[WhenUse] Zyskuje: [Breath] 3\n[WinDuel] Zyskuje: [Breath] (licznik +3)
581. [Umiejętność wroga [144805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [144805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ScratchesHurt] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [144901] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Abnormality-exme.json :: dataList[id=144901].levelList[level=1].name
   limit: do 40 znaków
   EN: Trammel
   PL: Obezwładnienie
584. [Umiejętność wroga [144901] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6 이상이면, 기본 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n- 대상보다 속도가 빠르면, 자신의 [Breath] 횟수 1 추가 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144901].levelList[level=1].desc
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Umiejętność wroga [144901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Umiejętność wroga [144901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Umiejętność wroga [144901] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144901].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
588. [Umiejętność wroga [144902] (ulepszenie 1) — nazwa] 숨통옥죄기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144902].levelList[level=1].name
   limit: do 40 znaków
   EN: Choke Hold
   PL: Duszenie
589. [Umiejętność wroga [144902] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 기본 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[WhenUse] 대상보다 속도가 빠르면, [Breath] 3 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=144902].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Base Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, convert the final Coin into [SuperCoin]\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[WhenUse] If this unit's Speed is faster than the target's, gain 3 [Breath]
   PL: [WhenUse] Za każde 6 pkt sumy [Breath] na sobie i [Laceration] celu: moc bazowa +1 (maks. 2)\n[WhenUse] Przy szybkości wyższej niż u celu ostatnia moneta zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)\n[WhenUse] Przy szybkości wyższej niż u celu zyskuje: [Breath] 3
590. [Umiejętność wroga [144902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Umiejętność wroga [144902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 564 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [144902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [144903] (ulepszenie 1) — nazwa] 추쇄집행
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].name
   limit: do 40 znaków
   EN: Hunter's Scouring
   PL: Obława Łowcy
594. [Umiejętność wroga [144903] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음\n[WinDuel] [Breath] 2 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 2 [Laceration]
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 2
597. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 596 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 이번 턴과 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Binding] this turn and next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada w tej i następnej turze: [Binding] 3
600. [Umiejętność wroga [144903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] ([Binding] 수치 x 20)% 확률로 [TiedRope] 부여\n- 대상이 흐트러짐 상태라면, 확정 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Binding], [TiedRope]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [TiedRope] = 포박 / Trussed
   EN: [OnSucceedAttack] ([Binding] x 20)% chance to inflict [TiedRope]\n- If target is Staggered, this effect is inflicted without fail
   PL: [OnSucceedAttack] ([Binding]: wartość x 20)% szans, że nakłada: [TiedRope]\n- Jeśli cel jest przełamany, nakłada na pewno
601. [Umiejętność wroga [144904] (ulepszenie 1) — nazwa] 낙인찍기
   źródło: Skills_Abnormality-exme.json :: dataList[id=144904].levelList[level=1].name
   (powtórzenie elementu 574 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [144904] (ulepszenie 1) — opis] [TiedRope]이 부여된 대상 우선 공격\n대상보다 속도가 빠르면, 속도 차이 1당 피해량 +25% (최대 100%)\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=144904].levelList[level=1].desc
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [144904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [144904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [144904] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [144905] (ulepszenie 1) — nazwa] 퇴로 차단
   źródło: Skills_Abnormality-exme.json :: dataList[id=144905].levelList[level=1].name
   limit: do 40 znaków
   EN: Route Cutoff
   PL: Odcięcie Odwrotu
607. [Umiejętność wroga [144905] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 기본 위력 +1 (최대 2)\n[WhenUse] [Breath] 3 얻음\n[WinDuel] [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=144905].levelList[level=1].desc
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
608. [Umiejętność wroga [144905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [144905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Umiejętność wroga [145201] (ulepszenie 1) — nazwa] 모서리 찍기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].name
   limit: do 40 znaków
   EN: Briefcase Corner Point
   PL: Cios Rogiem Teczki
611. [Umiejętność wroga [145201] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n대상의 [Laceration]과 [Vibration]의 합 6이상이면, 기본 위력 +1
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Agility], [Laceration], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain 1 [Agility] next turn (once per turn)\nIf target has 6+ ([Laceration] + [Vibration]), Base Power +1
   PL: [WhenUse] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\nJeśli suma [Laceration] i [Vibration] celu wynosi co najmniej 6: moc bazowa +1
612. [Umiejętność wroga [145201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [LensmanNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LensmanNail] = 고정 못 / Pinning Nail
   EN: [OnSucceedAttack] Inflict 1 [LensmanNail]
   PL: [OnSucceedAttack] Nakłada: [LensmanNail] 1
613. [Umiejętność wroga [145201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Umiejętność wroga [145201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [Umiejętność wroga [145201] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145201].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [Umiejętność wroga [145202] (ulepszenie 1) — nazwa] 무게 싣기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].name
   limit: do 40 znaków
   EN: Weighted Bash
   PL: Cios z Całym Ciężarem
617. [Umiejętność wroga [145202] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n대상의 [Laceration]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Agility], [Laceration], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain 2 [Agility] next turn (once per turn)\nCoin Power +1 for every 6 ([Laceration] on target + [Vibration] on target) (max 2)
   PL: [WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\nZa każde 6 pkt sumy [Laceration] i [Vibration] celu: moc monety +1 (maks. 2)
618. [Umiejętność wroga [145202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Umiejętność wroga [145202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
620. [Umiejętność wroga [145202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Umiejętność wroga [145202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
622. [Umiejętność wroga [145202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
623. [Umiejętność wroga [145203] (ulepszenie 1) — nazwa] 피사체 고정
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].name
   limit: do 40 znaków
   EN: Enframe Subject
   PL: Ujęcie Obiektu
624. [Umiejętność wroga [145203] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vibration], [WhenUse], [SuperCoin]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Coin Power +1 for every 6 ([Laceration] on target + [Vibration] on target) (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, convert all Coins into [SuperCoin]s
   PL: Za każde 6 pkt sumy [Laceration] i [Vibration] celu: moc monety +1 (maks. 2)\n[WhenUse] Przy szybkości wyższej niż u celu wszystkie monety zmieniają się w: [SuperCoin]
625. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [LensmanNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LensmanNail] = 고정 못 / Pinning Nail
   EN: [OnSucceedAttack] Inflict 2 [LensmanNail]
   PL: [OnSucceedAttack] Nakłada: [LensmanNail] 2
626. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
631. [Umiejętność wroga [145203] (ulepszenie 1) — moneta 3, efekt 3 — opis] [EndCoin] 다음 턴에 [TakePicture] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145203].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [TakePicture]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [TakePicture] = 정보 취득 / Intelligence Gathering
   EN: [EndCoin] Inflict 1 [TakePicture] next turn
   PL: [EndCoin] Nakłada na następną turę: [TakePicture] 1
632. [Umiejętność wroga [145204] (ulepszenie 1) — nazwa] 순간포착
   źródło: Skills_Abnormality-exme.json :: dataList[id=145204].levelList[level=1].name
   limit: do 40 znaków
   EN: Snapshot
   PL: Uchwycenie Chwili
633. [Umiejętność wroga [145204] (ulepszenie 1) — opis] [DuelCounter]\n대상의 [Laceration]과 [Vibration]의 합 4당, 기본 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-exme.json :: dataList[id=145204].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [Laceration], [Vibration], [WhenUse], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\nBase Power +1 for every 4 ([Laceration] on target + [Vibration] on target) (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, convert all Coins into [SuperCoin]s
   PL: [DuelCounter]\nZa każde 4 pkt sumy [Laceration] i [Vibration] celu: moc bazowa +1 (maks. 2)\n[WhenUse] Przy szybkości wyższej niż u celu wszystkie monety zmieniają się w: [SuperCoin]
634. [Umiejętność wroga [145204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDown] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [AttackDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDown] 3
635. [Umiejętność wroga [145204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Umiejętność wroga [145204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [EndCoin] 다음 턴에 [TakePicture] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [145301] (ulepszenie 1) — nazwa] 철판 강타
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].name
   limit: do 40 znaków
   EN: Steel Plate Slam
   PL: Uderzenie Stalową Płytą
638. [Umiejętność wroga [145301] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n대상의 [Laceration]과 [Vibration]의 합 6이상이면, 기본 위력 +1
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].desc
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [145301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [145301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 619 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [145301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [145301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Umiejętność wroga [145302] (ulepszenie 1) — nazwa] 못머리 치기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].name
   limit: do 40 znaków
   EN: Nailhead Strike
   PL: Cios w Łeb Gwoździa
644. [Umiejętność wroga [145302] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n대상의 [Laceration]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].desc
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Umiejętność wroga [145302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Umiejętność wroga [145302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [145302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Umiejętność wroga [145302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Umiejętność wroga [145302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Umiejętność wroga [145303] (ulepszenie 1) — nazwa] 초점 교정
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].name
   limit: do 40 znaków
   EN: Focus Recompose
   PL: Korekta Ostrości
651. [Umiejętność wroga [145303] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].desc
   (powtórzenie elementu 624 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [LensmanNail] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [Umiejętność wroga [145303] (ulepszenie 1) — moneta 3, efekt 3 — opis] [EndCoin] 다음 턴에 [TakePicture] 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145303].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [TakePicture]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [TakePicture] = 정보 취득 / Intelligence Gathering
   EN: [EndCoin] Inflict [TakePicture] next turn
   PL: [EndCoin] Nakłada na następną turę: [TakePicture]
659. [Umiejętność wroga [145304] (ulepszenie 1) — nazwa] 순간포착
   źródło: Skills_Abnormality-exme.json :: dataList[id=145304].levelList[level=1].name
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [145304] (ulepszenie 1) — opis] [DuelCounter]\n대상의 [Laceration]과 [Vibration]의 합 4당, 기본 위력 +1 (최대 2)\n[WhenUse] 대상보다 속도가 빠르면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-exme.json :: dataList[id=145304].levelList[level=1].desc
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [Umiejętność wroga [145304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDown] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 634 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Umiejętność wroga [145304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [145304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [EndCoin] 다음 턴에 [TakePicture] 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Umiejętność wroga [145001] (ulepszenie 1) — nazwa] 소 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145001].levelList[level=1].name
   limit: do 40 znaków
   EN: Oxsplitter
   PL: Rozpłatanie Wołu
665. [Umiejętność wroga [145001] (ulepszenie 1) — opis] [WhenUse] [Breath] 3 얻음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145001].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain 3 [Breath]\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)
   PL: [WhenUse] Zyskuje: [Breath] 3\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)
666. [Umiejętność wroga [145001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [145001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
668. [Umiejętność wroga [145002] (ulepszenie 1) — nazwa] 곰 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145002].levelList[level=1].name
   limit: do 40 znaków
   EN: Bearsplitter
   PL: Rozpłatanie Niedźwiedzia
669. [Umiejętność wroga [145002] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath]이 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145002].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 [Breath] Count\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At 6+ [Breath], convert all Coins into [SuperCoin]s\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6, wszystkie monety zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
670. [Umiejętność wroga [145002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Umiejętność wroga [145002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 3 [Laceration]
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 3
672. [Umiejętność wroga [145003] (ulepszenie 1) — nazwa] 곰 허리 끊기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145003].levelList[level=1].name
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Umiejętność wroga [145003] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145003].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi min. 8: obrażenia krytyczne +40%\n[WhenUse] Za każde 4 pkt [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi min. 7, wszystkie monety zmieniają się w: [SuperCoin], a obrażenia krytyczne +20%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
674. [Umiejętność wroga [145003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Umiejętność wroga [145003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [145005] (ulepszenie 1) — nazwa] 본국검범 - 살 베기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145005].levelList[level=1].name
   limit: do 60 znaków
   EN: Swordform of the Homeland - Sal's Sundering
   PL: Ojczysta Forma Miecza - Cięcie Sala
677. [Umiejętność wroga [145005] (ulepszenie 1) — opis] [WhenUse] [Breath] 3 얻음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145005].levelList[level=1].desc
   (powtórzenie elementu 665 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Umiejętność wroga [145005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [145005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [145005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Umiejętność wroga [145006] (ulepszenie 1) — nazwa] 범 사냥
   źródło: Skills_Abnormality-exme.json :: dataList[id=145006].levelList[level=1].name
   limit: do 40 znaków
   EN: Tiger Hunt
   PL: Polowanie na Tygrysa
682. [Umiejętność wroga [145006] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath]이 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145006].levelList[level=1].desc
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Umiejętność wroga [145006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [145006] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145006].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Umiejętność wroga [145006] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145006].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Umiejętność wroga [145007] (ulepszenie 1) — nazwa] 범 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].name
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Umiejętność wroga [145007] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 3 or fewer [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi min. 8: obrażenia krytyczne +40%\n[WhenUse] Za każde 4 pkt [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi 3 lub mniej, wszystkie monety zmieniają się w: [SuperCoin], a obrażenia krytyczne +20%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
688. [Umiejętność wroga [145007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Umiejętność wroga [145007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Umiejętność wroga [145007] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Umiejętność wroga [145007] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Umiejętność wroga [145009] (ulepszenie 1) — nazwa] 본국검[살] - 가다듬기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145009].levelList[level=1].name
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [Umiejętność wroga [145009] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n조력자와 [CantDuel]\n수감자를 대상으로 우선 지정함\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 감소</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-exme.json :: dataList[id=145009].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [CantDuel], [SupportProtect], [SuperCoin], [StartDuel], [EndSkill]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [CantDuel] = [합 불가능] / [Unclashable]; [SupportProtect] = 원호 방어 / Assist Defense; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StartDuel] = [합 시작 시] / [Clash Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Unaffected by [ChoiSwordsmanship]\n[CantDuel] with Assist Units\nPrioritizes Sinners\nIf target's Skill is [SupportProtect] Exclusive Skill, convert into [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Lose 3 [ChoiSwordsmanship]</color></mark></b></u>\n- If target's Skill is [SupportProtect] Exclusive Skill, this effect does not activate\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>On Hit as an Unopposed Attack, or On Hit against target that used [SupportProtect] Exclusive Skill, gain 2 [ChoiSwordsmanship]</color></mark></b></u>
   PL: Efekt [ChoiSwordsmanship] tu nie działa\nZ jednostkami wsparcia: [CantDuel]\nCeluje najpierw w Grzeszników\nJeśli umiejętność celu jest tylko dla efektu [SupportProtect], monety to: [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Traci: [ChoiSwordsmanship] 3</color></mark></b></u>\n- Nie działa, jeśli umiejętność celu jest tylko dla efektu [SupportProtect]\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Po trafieniu atakiem jednostronnym lub celu używającego umiejętności tylko dla efektu [SupportProtect] zyskuje: [ChoiSwordsmanship] 2</color></mark></b></u>
694. [Umiejętność wroga [145010] (ulepszenie 1) — nazwa] 본국검[살] - 벼리기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145010].levelList[level=1].name
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Umiejętność wroga [145010] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n조력자와 [CantDuel]\n수감자를 대상으로 우선 지정함\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 얻음</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 감소</color></mark></b></u>
   źródło: Skills_Abnormality-exme.json :: dataList[id=145010].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [CantDuel], [SupportProtect], [SuperCoin], [StartDuel], [EndSkill]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [CantDuel] = [합 불가능] / [Unclashable]; [SupportProtect] = 원호 방어 / Assist Defense; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StartDuel] = [합 시작 시] / [Clash Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Unaffected by [ChoiSwordsmanship]\n[CantDuel] with Assist Units\nPrioritizes Sinners\nIf target's Skill is [SupportProtect] Exclusive Skill, convert into [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Gain 3 [ChoiSwordsmanship]</color></mark></b></u>\n- If target's Skill is [SupportProtect] Exclusive Skill, this effect does not activate\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>On Hit as an Unopposed Attack, or On Hit against target that used [SupportProtect] Exclusive Skill, lose 2 [ChoiSwordsmanship]</color></mark></b></u>
   PL: Efekt [ChoiSwordsmanship] tu nie działa\nZ jednostkami wsparcia: [CantDuel]\nCeluje najpierw w Grzeszników\nJeśli umiejętność celu jest tylko dla efektu [SupportProtect], monety to: [SuperCoin]\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Zyskuje: [ChoiSwordsmanship] 3</color></mark></b></u>\n- Nie działa, jeśli umiejętność celu jest tylko dla efektu [SupportProtect]\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Po trafieniu atakiem jednostronnym lub celu używającego umiejętności tylko dla efektu [SupportProtect] traci: [ChoiSwordsmanship] 2</color></mark></b></u>
696. [Umiejętność wroga [145011] (ulepszenie 1) — nazwa] 본국궁[살] - 살 날리기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].name
   limit: do 60 znaków
   EN: Bow of the Homeland [Sal] - Arrowloose
   PL: Ojczysty łuk [Sal] - Wypuszczenie strzały
697. [Umiejętność wroga [145011] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>[Laceration]이 가장 많은 적을 대상으로 함</color></mark></b></u>\n[ChoiSwordsmanship]의 영향을 받지 않음\n[WhenUse] 자신의 [Breath] 위력 3 소모하여 최종 위력 +2
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [ChoiSwordsmanship], [WhenUse], [Breath]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: <color=#ff6000><mark color=#ff000040><b><u>Targets the enemy that has the most [Laceration]</color></mark></b></u>\nUnaffected by [ChoiSwordsmanship]\n[WhenUse] Consume 3 [Breath] Potency on self to gain Final Power +2
   PL: <color=#ff6000><mark color=#ff000040><b><u>Celuje we wroga z największym [Laceration]</color></mark></b></u>\nEfekt [ChoiSwordsmanship] tu nie działa\n[WhenUse] Zużywa: [Breath] (moc 3), by moc końcowa +2
698. [Umiejętność wroga [145011] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Umiejętność wroga [145011] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +4)
700. [Umiejętność wroga [145011] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 10
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
701. [Umiejętność wroga [145011] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 2
702. [Umiejętność wroga [145011] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vulnerable]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vulnerable] 3
703. [Umiejętność wroga [145012] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Abnormality-exme.json :: dataList[id=145012].levelList[level=1].name
   limit: do 40 znaków
   EN: Guardform
   PL: Obrona
704. [Umiejętność wroga [145012] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n[StartBattle] [Breath] 5 얻음, 자신의 [Breath] 횟수 5 증가\n[WhenUse] 다음 턴에 [CriticalDamageUp] 2 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145012].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [ChoiSwordsmanship], [StartBattle], [Breath], [WhenUse], [CriticalDamageUp]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Unaffected by [ChoiSwordsmanship]\n[StartBattle] Gain 5 [Breath] and +5 [Breath] Count\n[WhenUse] Gain 2 [CriticalDamageUp] next turn
   PL: Efekt [ChoiSwordsmanship] tu nie działa\n[StartBattle] Zyskuje: [Breath] 5 (licznik +5)\n[WhenUse] Zyskuje na następną turę: [CriticalDamageUp] 2
705. [Umiejętność wroga [145013] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-exme.json :: dataList[id=145013].levelList[level=1].name
   limit: do 40 znaków
   EN: Counterform
   PL: Kontra
706. [Umiejętność wroga [145013] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n[StartBattle] [Breath] 5 얻음, 자신의 [Breath] 횟수 5 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145013].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [ChoiSwordsmanship], [StartBattle], [Breath]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise
   EN: Unaffected by [ChoiSwordsmanship]\n[StartBattle] Gain 5 [Breath] and +5 [Breath] Count
   PL: Efekt [ChoiSwordsmanship] tu nie działa\n[StartBattle] Zyskuje: [Breath] 5 (licznik +5)
707. [Umiejętność wroga [145013] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145013].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [145013] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145013].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Umiejętność wroga [145101] (ulepszenie 1) — nazwa] 소 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145101].levelList[level=1].name
   (powtórzenie elementu 664 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Umiejętność wroga [145101] (ulepszenie 1) — opis] [WhenUse] [Breath] 3 얻음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145101].levelList[level=1].desc
   (powtórzenie elementu 665 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Umiejętność wroga [145101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [Umiejętność wroga [145101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 667 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Umiejętność wroga [145102] (ulepszenie 1) — nazwa] 곰 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145102].levelList[level=1].name
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [Umiejętność wroga [145102] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath]이 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145102].levelList[level=1].desc
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Umiejętność wroga [145102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [145102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Umiejętność wroga [145103] (ulepszenie 1) — nazwa] 곰 허리 끊기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145103].levelList[level=1].name
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Umiejętność wroga [145103] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값만큼 <noparse>최종 위력 증가</noparse> (최대 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145103].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Laceration], [ChoiSwordsmanship], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power for every excess [ChoiSwordsmanship] Stack (max 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi min. 8: obrażenia krytyczne +40%\n[WhenUse] Za każde 4 pkt [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChoiSwordsmanship] na sobie przekracza 6, <noparse>moc końcowa rośnie</noparse> o nadwyżkę (maks. 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli [ChoiSwordsmanship] na sobie wynosi min. 7, wszystkie monety zmieniają się w: [SuperCoin], a obrażenia krytyczne +20%</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
719. [Umiejętność wroga [145103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [Umiejętność wroga [145103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Umiejętność wroga [145104] (ulepszenie 1) — nazwa] 산군도 이 칼끝 아래 두동강나리
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].name
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność wroga [145104] (ulepszenie 1) — opis] [Laceration]이 가장 많은 적을 대상으로 함\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값당 최종 위력 +2 (최대 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath] 횟수를 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [ChoiSwordsmanship] 2당 크리티컬 피해량 +20% (최대 80%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [WhenUse], [ChoiSwordsmanship], [WinDuel], [Breath], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy that has the most [Laceration]\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power +2 for every excess [ChoiSwordsmanship] Stack (max 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +20% damage on Critical Hit for every 2 [ChoiSwordsmanship] on self (max 80%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: Za cel obiera wroga, który ma najwięcej [Laceration]\n[WhenUse] Do końca tej umiejętności obrażenia nie powodują przełamania\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli [ChoiSwordsmanship] na sobie przekracza 6: moc końcowa +2 za każdy punkt nadwyżki (maks. 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność nie zużywa licznika [Breath], zawsze wyrzuca orły i trafia krytycznie</color></mark></b></u>\n[BeforeAttack] Obrażenia krytyczne +20% za każde 2 punkty efektu [ChoiSwordsmanship] na sobie (maks. 80%)\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
723. [Umiejętność wroga [145104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność wroga [145104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인의 최종 피해량의 (자신의 [Breath] X 10)%만큼 참격 피해 (최대 100%)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Umiejętność wroga [145104] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인의 최종 피해량의 (대상의 [Laceration] X 10)%만큼 색욕 피해 (최대 100%)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Umiejętność wroga [145104] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Umiejętność wroga [145105] (ulepszenie 1) — nazwa] 본국검범 - 살 베기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145105].levelList[level=1].name
   (powtórzenie elementu 676 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Umiejętność wroga [145105] (ulepszenie 1) — opis] [WhenUse] [Breath] 3 얻음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-exme.json :: dataList[id=145105].levelList[level=1].desc
   (powtórzenie elementu 665 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [Umiejętność wroga [145105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [145105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Umiejętność wroga [145105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Umiejętność wroga [145106] (ulepszenie 1) — nazwa] 범 사냥
   źródło: Skills_Abnormality-exme.json :: dataList[id=145106].levelList[level=1].name
   (powtórzenie elementu 681 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Umiejętność wroga [145106] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath]이 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145106].levelList[level=1].desc
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [Umiejętność wroga [145106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Umiejętność wroga [145106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [Umiejętność wroga [145106] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [Umiejętność wroga [145107] (ulepszenie 1) — nazwa] 범 가르기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].name
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność wroga [145107] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].desc
   (powtórzenie elementu 687 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [145107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [Umiejętność wroga [145107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Umiejętność wroga [145107] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [Umiejętność wroga [145107] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [SlashResistDown] 1 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145107].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Umiejętność wroga [145108] (ulepszenie 1) — nazwa] 어떤 산범들의 살이든 가르리
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].name
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Umiejętność wroga [145108] (ulepszenie 1) — opis] [Laceration]이 가장 많은 적을 대상으로 함\n<color=#ff6000><mark color=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath]을 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [Breath] 2당 크리티컬 피해량 +20% (최대 80%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [WhenUse], [WinDuel], [Breath], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy that has the most [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +20% damage on Critical Hit for every 2 [Breath] on self (max 80%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: Za cel obiera wroga, który ma najwięcej [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Można podjąć starcie z tą umiejętnością bez względu na szybkość</color></mark></b></u>\n[WhenUse] Do końca tej umiejętności obrażenia nie powodują przełamania\n[WhenUse] Za każde 4 pkt [Laceration] celu: moc końcowa +1 (maks. 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność nie zużywa efektu [Breath], zawsze wyrzuca orły i trafia krytycznie</color></mark></b></u>\n[BeforeAttack] Obrażenia krytyczne +20% za każde 2 punkty efektu [Breath] na sobie (maks. 80%)\n[DefeatDuel]\n- Obrażenia -80%\n- Brak trafień krytycznych\n- Obrażenia tej umiejętności nie przełamują celu
745. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 메인 타겟의 [Laceration]이 10 이상이면, 이 코인이 적중한 대상의 [Laceration] 횟수 8 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Umiejętność wroga [145108] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 8 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [Umiejętność wroga [145109] (ulepszenie 1) — nazwa] 본국검[살] - 가다듬기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145109].levelList[level=1].name
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Umiejętność wroga [145109] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n조력자와 [CantDuel]\n수감자를 대상으로 우선 지정함\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 감소</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-exme.json :: dataList[id=145109].levelList[level=1].desc
   (powtórzenie elementu 693 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
759. [Umiejętność wroga [145110] (ulepszenie 1) — nazwa] 본국검[살] - 벼리기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145110].levelList[level=1].name
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [Umiejętność wroga [145110] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n조력자와 [CantDuel]\n수감자를 대상으로 우선 지정함\n대상의 스킬이 [SupportProtect] 전용 스킬인 경우, [SuperCoin]이 됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanship] 3 얻음</color></mark></b></u>\n- 대상의 스킬이 [SupportProtect] 전용 스킬인 경우 이 효과가 발동하지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>일방 공격이거나 [SupportProtect] 전용 스킬을 사용한 대상에게 적중한 경우, [ChoiSwordsmanship] 2 감소</color></mark></b></u>
   źródło: Skills_Abnormality-exme.json :: dataList[id=145110].levelList[level=1].desc
   (powtórzenie elementu 695 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [Umiejętność wroga [145111] (ulepszenie 1) — nazwa] 본국궁[살] - 살 날리기
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].name
   (powtórzenie elementu 696 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Umiejętność wroga [145111] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>[Laceration]이 가장 많은 적을 대상으로 함</color></mark></b></u>\n[ChoiSwordsmanship]의 영향을 받지 않음\n[WhenUse] 자신의 [Breath] 위력 3 소모하여 최종 위력 +2
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].desc
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Umiejętność wroga [145111] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Umiejętność wroga [145111] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [Umiejętność wroga [145111] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 700 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [Umiejętność wroga [145111] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 701 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Umiejętność wroga [145111] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 702 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [Umiejętność wroga [145112] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Abnormality-exme.json :: dataList[id=145112].levelList[level=1].name
   (powtórzenie elementu 703 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [Umiejętność wroga [145112] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n[StartBattle] [Breath] 5 얻음, 자신의 [Breath] 횟수 5 증가\n[WhenUse] 다음 턴에 [CriticalDamageUp] 2 얻음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145112].levelList[level=1].desc
   (powtórzenie elementu 704 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Umiejętność wroga [145113] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-exme.json :: dataList[id=145113].levelList[level=1].name
   (powtórzenie elementu 705 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [Umiejętność wroga [145113] (ulepszenie 1) — opis] [ChoiSwordsmanship]의 영향을 받지 않음\n[StartBattle] [Breath] 5 얻음, 자신의 [Breath] 횟수 5 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145113].levelList[level=1].desc
   (powtórzenie elementu 706 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Umiejętność wroga [145113] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-exme.json :: dataList[id=145113].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [Umiejętność wroga [145113] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=145113].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [exme] Umiejętności wrogów / Anomalii — Skills_Enemy-exme
- grupa rozdziału/trybu: `exme` · plik: `Skills_Enemy-exme.json`

774. [Umiejętność wroga [9105701] (ulepszenie 1) — nazwa] 격세
   źródło: Skills_Enemy-exme.json :: dataList[id=9105701].levelList[level=1].name
   limit: do 40 znaków
   EN: Striker’s Stance
   PL: Postawa do Ciosu
775. [Umiejętność wroga [9105701] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 기본 위력 +1\n[WhenUse] [Breath] 2 얻음\n[DefeatDuel] [Breath] 3 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105701].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 6+ [Breath], Base Power +1\n[WhenUse] Gain 2 [Breath]\n[DefeatDuel] Gain 3 [Breath]
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi min. 6: moc bazowa +1\n[WhenUse] Zyskuje: [Breath] 2\n[DefeatDuel] Zyskuje: [Breath] 3
776. [Umiejętność wroga [9105701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-exme.json :: dataList[id=9105701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 306 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Umiejętność wroga [9105702] (ulepszenie 1) — nazwa] 자법
   źródło: Skills_Enemy-exme.json :: dataList[id=9105702].levelList[level=1].name
   limit: do 40 znaków
   EN: Acupuncture
   PL: Akupunktura
778. [Umiejętność wroga [9105702] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 기본 위력 +2\n[DefeatDuel] [Breath] 5 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] At 8+ [Breath], Base Power +2\n[DefeatDuel] Gain 5 [Breath]
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 8: moc bazowa +2\n[DefeatDuel] Zyskuje: [Breath] 5
779. [Umiejętność wroga [9105702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-exme.json :: dataList[id=9105702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [Umiejętność wroga [9105702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-exme.json :: dataList[id=9105702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [Umiejętność wroga [9105702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedAttack] Gain 1 [SlashDamageUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [SlashDamageUp] 1
782. [Umiejętność wroga [9105703] (ulepszenie 1) — nazwa] 연참
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].name
   limit: do 40 znaków
   EN: Slash Series
   PL: Ciąg Cięć
783. [Umiejętność wroga [9105703] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 4당, 기본 위력 +1 (최대 5)\n[DefeatDuel] 기본 위력 13 감소\n[DefeatDuel] 이 스킬로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [Breath] 전부 소모
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Base Power +1 for every 4 [Breath] on self (max 5)\n[DefeatDuel] Base Power -13\n[DefeatDuel] This Skill cannot Stagger the target\n[EndSkill] Consume all [Breath] on self
   PL: [WhenUse] Za każde 4 pkt efektu [Breath] na sobie: moc bazowa +1 (maks. 5)\n[DefeatDuel] Moc bazowa -13\n[DefeatDuel] Ta umiejętność nie przełamuje celu\n[EndSkill] Zużywa cały efekt [Breath]
784. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Breath] 4 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 4 [Breath] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje na następną turę: [Breath] 4
786. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3
788. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +70%
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +70% damage on Critical Hit
   PL: Obrażenia krytyczne +70%
790. [Umiejętność wroga [9105703] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
791. [Umiejętność wroga [9105704] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-exme.json :: dataList[id=9105704].levelList[level=1].name
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [9105704] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-exme.json :: dataList[id=9105704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] At 6+ [Breath], Base Power +1
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc bazowa +1
793. [Umiejętność wroga [9105704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 5 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 5 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 5
794. [Umiejętność wroga [9105801] (ulepszenie 1) — nazwa] 격세
   źródło: Skills_Enemy-exme.json :: dataList[id=9105801].levelList[level=1].name
   (powtórzenie elementu 774 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Umiejętność wroga [9105801] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 기본 위력 +1\n[WhenUse] [Breath] 2 얻음\n[DefeatDuel] [Breath] 3 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105801].levelList[level=1].desc
   (powtórzenie elementu 775 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [Umiejętność wroga [9105801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-exme.json :: dataList[id=9105801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
797. [Umiejętność wroga [9105802] (ulepszenie 1) — nazwa] 자법
   źródło: Skills_Enemy-exme.json :: dataList[id=9105802].levelList[level=1].name
   (powtórzenie elementu 777 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [Umiejętność wroga [9105802] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 8 이상이면, 기본 위력 +2\n[DefeatDuel] [Breath] 5 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105802].levelList[level=1].desc
   (powtórzenie elementu 778 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
799. [Umiejętność wroga [9105802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-exme.json :: dataList[id=9105802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Umiejętność wroga [9105802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-exme.json :: dataList[id=9105802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Umiejętność wroga [9105802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [9105803] (ulepszenie 1) — nazwa] 연참
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].name
   (powtórzenie elementu 782 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Umiejętność wroga [9105803] (ulepszenie 1) — opis] 대상의 체력이 50% 미만이면, 최종 위력 +2\n[WhenUse] 자신의 [Breath] 4당, 기본 위력 +1 (최대 5)\n[DefeatDuel] 기본 위력 13 감소\n[DefeatDuel] 이 스킬로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [Breath] 전부 소모
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If target is at less than 50% HP, Final Power +2\n[WhenUse] Base Power +1 for every 4 [Breath] on self (max 5)\n[DefeatDuel] Base Power -13\n[DefeatDuel] This Skill cannot Stagger the target\n[EndSkill] Consume all [Breath] on self
   PL: Jeśli HP celu jest poniżej 50%: moc końcowa +2\n[WhenUse] Za każde 4 pkt efektu [Breath] na sobie: moc bazowa +1 (maks. 5)\n[DefeatDuel] Moc bazowa -13\n[DefeatDuel] Ta umiejętność nie przełamuje celu\n[EndSkill] Zużywa cały efekt [Breath]
804. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
805. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 787 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 790 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Umiejętność wroga [9105803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [CriticalOnSucceedAttack] Zadaje obrażenia przełamania równe 20% zadanych obrażeń
810. [Umiejętność wroga [9105804] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-exme.json :: dataList[id=9105804].levelList[level=1].name
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Umiejętność wroga [9105804] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-exme.json :: dataList[id=9105804].levelList[level=1].desc
   (powtórzenie elementu 792 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [Umiejętność wroga [9105804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 5 얻음
   źródło: Skills_Enemy-exme.json :: dataList[id=9105804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 793 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [exme] Pasywka wroga: Passives_Abnormality-exme
- plik gry: `Passives_Abnormality-exme.json`

813. [[exme] Pasywka wroga [145004] — nazwa] 지끈거리는 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145004].name
   limit: do 40 znaków
   EN: Headsplitting Memory
   PL: Rozsadzające Głowę Wspomnienie
814. [[exme] Pasywka wroga [145004] — opis] 합 패배 시 [RegretSCorp] 1 얻음 (턴당 1회)
   źródło: Passives_Abnormality-exme.json :: dataList[id=145004].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RegretSCorp]
   znaczenie tagów: [RegretSCorp] = 지끈거리는 기억 / Headsplitting Memory
   EN: On Clash Lose, gain 1 [RegretSCorp] (once per turn)
   PL: Po przegranym starciu zyskuje: [RegretSCorp] 1 (1 raz na turę)
815. [[exme] Pasywka wroga [144804] — nazwa] 추노꾼
   źródło: Passives_Abnormality-exme.json :: dataList[id=144804].name
   limit: do 40 znaków
   EN: Ch'unokkun
   PL: Łowca Zbiegów
816. [[exme] Pasywka wroga [144804] — opis] 대상에게 [TiedRope]을 부여하는데 성공했으면, [TiedWithRope] 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=144804].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TiedRope], [TiedWithRope]
   znaczenie tagów: [TiedRope] = 포박 / Trussed; [TiedWithRope] = 압송 채비 / Prisoner Transport Arrangements
   EN: If this unit inflicted [TiedRope] on target, gain [TiedWithRope]
   PL: Jeśli uda się nałożyć na cel [TiedRope], zyskuje: [TiedWithRope]
817. [[exme] Pasywka wroga [144804] — tekst klimatyczny] S사의 금기 사냥꾼은 크게 어사와 추노꾼으로 나뉜다.\n어사는 조정에 속한 자들로, 대개 단독으로 움직인다. 신분을 감추고 암행하며, 금기를 어긴 자들을 추적한다.\n추노꾼은 해결사 사무소와 같이 저마다 패거리를 만든다. 이들에게 어떤 노비를, 어떤 낙인을 쫓아야 하는지 명령이나 의뢰가 하달되면, 각 패거리의 방식으로 추쇄를 시작한다. 그러한 추노에는 예도 격도 없다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=144804].flavor
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: S Corp. commands two sorts of Taboo Hunters: The Royal Censors and the Ch'unokkuns.\nAgents of the Royal Court, the Royal Censors generally operate alone, moving undercover to pursue those who have dared to break the Taboo of Salpippyeo.\nCh'unokkuns, much like Fixer Offices, form bands within their own ranks. Once an order or a contract to hunt down a Branded is bestowed upon them, each band hunts its mark in the manner preferred by the band. The hunt for Nobi knows neither honor nor dignity.
   PL: Łowcy Tabu z S Corp. dzielą się z grubsza na dwie grupy: królewskich inspektorów i łowców zbiegów.\nInspektorzy służą dworowi i zwykle działają w pojedynkę. Krążą w przebraniu, ukrywając, kim są, i tropią tych, którzy złamali Tabu.\nŁowcy zbiegów, niczym biura Fikserów, zbierają się każdy we własne bandy. Gdy dostaną rozkaz lub zlecenie, którego niewolnego sługę i jakie piętno mają ścigać, ruszają w pościg sposobem właściwym swojej bandzie. W takich łowach nie ma ani obyczaju, ani godności.
818. [[exme] Pasywka wroga [144801] — nazwa] 추쇄건[推刷巾]
   źródło: Passives_Abnormality-exme.json :: dataList[id=144801].name
   limit: do 40 znaków
   EN: Scouring Hunterband [推刷巾]
   PL: Opaska Obławy
819. [[exme] Pasywka wroga [144801] — opis] 대상의 [Binding] 1당, 가하는 피해량 +5% (최대 15%)
   źródło: Passives_Abnormality-exme.json :: dataList[id=144801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Deal +5% damage for every 1 [Binding] on target (max 15%)
   PL: Obrażenia +5% za każdy punkt efektu [Binding] celu (maks. 15%)
820. [[exme] Pasywka wroga [144801] — tekst klimatyczny] 눈을 가렸다고 해서 보이지 않는 것은 아니다.\nQ사의 특이점으로 만들어진 이 천은 안대와 이마띠를 비롯한 여러 형태로 가공되어, 동부 전역에 널리 퍼져있다. 그렇기에 동부에서는 머리나 얼굴에 천을 두른 해결사나 회사의 직원들을 볼 수 있다.\n그 역할은 도시의 선글라스나 바이저, 전투용 의안과 동일하다. 실시간으로 상대의 정보를 읽어내고, 시야를 보조하며, 상황을 분석해 준다. 때로는 멀리 떨어진 동료와 통신할 수도 있다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=144801].flavor
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To cover the eyes is not to be blind.\nThese fabrics, created using Q Corp.'s Singularity, are fashioned into many forms, such as blindfolds and headbands, and are commonly used throughout the East. It is not unusual to see Fixers and employees of corporate entities in the East covering their heads and faces with these products.\nThe fabrics serve the same function as sunglasses, visors, and combat prosthetic eyes found elsewhere in the City. They scan the target's information in real time, augment the wearer's vision, and provide tactical analysis. At times, they can also serve as a means of communication with distant allies.
   PL: Zasłonięte oczy wcale nie muszą nie widzieć.\nTkaninę tę, stworzoną dzięki Osobliwości Q Corp., przerabia się na opaski na oczy, przepaski na czoło i wiele innych form, powszechnych na całym Wschodzie. Dlatego widuje się tam Fikserów i pracowników firm z głową lub twarzą owiniętą materiałem.\nPełni tę samą funkcję co okulary przeciwsłoneczne, wizjery i bojowe protezy oczu w Mieście. W czasie rzeczywistym odczytuje dane przeciwnika, wspomaga wzrok i analizuje sytuację. Bywa też, że pozwala porozumieć się z dalekimi towarzyszami.
821. [[exme] Pasywka wroga [144802] — nazwa] 흔적 추적
   źródło: Passives_Abnormality-exme.json :: dataList[id=144802].name
   limit: do 40 znaków
   EN: Tracking Traces
   PL: Tropienie Śladów
822. [[exme] Pasywka wroga [144802] — opis] 합 승리 시 대상의 [ScratchesHurt] 수치 1당, [Breath] 2 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=144802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ScratchesHurt], [Breath]
   znaczenie tagów: [ScratchesHurt] = 찢긴 상처 / Avulsion Wound; [Breath] = 호흡 / Poise
   EN: On Clash Win, gain 2 [Breath] for every [ScratchesHurt] on target
   PL: Po wygranym starciu zyskuje: [Breath] 2 za każdy punkt efektu [ScratchesHurt] celu
823. [[exme] Pasywka wroga [144803] — nazwa] 오랏줄 걸기
   źródło: Passives_Abnormality-exme.json :: dataList[id=144803].name
   limit: do 40 znaków
   EN: Throwing the Ohra Bond
   PL: Zarzucenie Powrozu
824. [[exme] Pasywka wroga [144803] — opis] 공격 적중 시 대상이 흐트러짐 상태에 빠지면, 다음 턴에 [Binding] 2 부여 (턴당 1회)
   źródło: Passives_Abnormality-exme.json :: dataList[id=144803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: On Hit, if target is Staggered, inflict 2 [Binding] next turn (once per turn)
   PL: Jeśli przy trafieniu cel wpadnie w stan przełamania, nakłada na następną turę: [Binding] 2 (1 raz na turę)
825. [[exme] Pasywka wroga [144805] — nazwa] 명령 수행
   źródło: Passives_Abnormality-exme.json :: dataList[id=144805].name
   limit: do 40 znaków
   EN: Undertake Orders
   PL: Wykonanie Rozkazów
826. [[exme] Pasywka wroga [144805] — opis] 이번 전투 동안 [SlaveHunersPower] 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=144805].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SlaveHunersPower]
   znaczenie tagów: [SlaveHunersPower] = 압송 명령 / Prisoner Transport Order
   EN: Gain [SlaveHunersPower] for this Encounter
   PL: Na czas tej walki zyskuje: [SlaveHunersPower]
827. [[exme] Pasywka wroga [145201] — nazwa] 정렬된 정보
   źródło: Passives_Abnormality-exme.json :: dataList[id=145201].name
   limit: do 40 znaków
   EN: Arranged Information
   PL: Uporządkowane Informacje
828. [[exme] Pasywka wroga [145201] — opis] 적에게 [TakePicture]를 부여했으면, 정신력 10 회복
   źródło: Passives_Abnormality-exme.json :: dataList[id=145201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TakePicture]
   znaczenie tagów: [TakePicture] = 정보 취득 / Intelligence Gathering
   EN: If this unit inflicted [TakePicture] on an enemy, heal 10 SP
   PL: Jeśli nałoży na wroga [TakePicture], odzyskuje 10 pkt Poczytalności
829. [[exme] Pasywka wroga [145202] — nazwa] 견고한 못질
   źródło: Passives_Abnormality-exme.json :: dataList[id=145202].name
   limit: do 40 znaków
   EN: Firm Nailing
   PL: Solidne Wbijanie Gwoździ
830. [[exme] Pasywka wroga [145202] — opis] 적에게 [VibrationExplosion] 시, 대상의 [LensmanNail] 수치만큼 흐트러짐 손상을 입힘
   źródło: Passives_Abnormality-exme.json :: dataList[id=145202].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [LensmanNail]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [LensmanNail] = 고정 못 / Pinning Nail
   EN: On triggering [VibrationExplosion] on an enemy, raise target's Stagger Threshold by [LensmanNail] Stack
   PL: Gdy na wrogu zadziała [VibrationExplosion], zadaje obrażenia przełamania równe wartości efektu [LensmanNail] celu
831. [[exme] Pasywka wroga [145204] — nazwa] 명령 수행
   źródło: Passives_Abnormality-exme.json :: dataList[id=145204].name
   (powtórzenie elementu 825 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
832. [[exme] Pasywka wroga [145204] — opis] 이번 전투 동안 [LensmanPower] 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=145204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LensmanPower]
   znaczenie tagów: [LensmanPower] = 조사 명령 / Investigation Order
   EN: Gain [LensmanPower] for this Encounter
   PL: Na czas tej walki zyskuje: [LensmanPower]
833. [[exme] Pasywka wroga [145001] — nazwa] 본국검술[살] - 대환도
   źródło: Passives_Abnormality-exme.json :: dataList[id=145001].name
   limit: do 70 znaków
   EN: Swordplay of the Homeland [Sal] - Great Hwando
   PL: Ojczysta szermierka [Sal] - Wielka szabla
834. [[exme] Pasywka wroga [145001] — opis] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>3턴 마다 자신의 본국태세를 변경함</color></mark></b></u>\n\n턴 종료시 보호막을 보유한 상태면, 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시
   źródło: Passives_Abnormality-exme.json :: dataList[id=145001].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [Breath]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Breath] = 호흡 / Poise
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Assume a different Battleform of the Homeland every 3 turns</color></mark></b></u>\n\nTurn End: If this unit has Shield, gain 5 [Breath] and +2 [Breath] Count next turn\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- In the turn after the turn in which this unit spent in Stagger\n- When in Low Morale or Panic
   PL: Na początku etapu zyskuje: [ChoiSwordsmanship] 5\n\n<color=#ff6000><mark color=#ff000040><b><u>Co 3 tury zmienia ojczystą postawę</color></mark></b></u>\n\nJeśli na koniec tury ma Tarczę, zyskuje na następną turę: [Breath] 5 (licznik +2)\n\nPo spełnieniu poniższych warunków używa układu z umiejętnością ‘Ojczysty łuk - Wypuszczenie strzały’\n- Po przegraniu wszystkich starć przez 2 tury z rzędu (bez ataków jednostronnych)\n- W turze po przełamaniu\n- Przy niskim morale i Panice
835. [[exme] Pasywka wroga [145001] — tekst klimatyczny] S사에서 전승되는 본국검 또한 살·피·뼈, 세 갈래로 나뉜다.\n그중에는 산군과 같은 거대한 존재를 베어내기 위한 검술도 전해진다.\n그러한 검술을 온전히 펼치기 위해서는, 그에 걸맞은 거대한 환도가 필요하다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=145001].flavor
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sword of the Homeland, S Corp.'s traditional art of swordsmanship, is also divided into three branches: Sal, Pi, and Ppyeo.\nWithin their teachings exist techniques to hew and cleave through creatures of colossal stature such as Sanguns.\nTo perform them in full, a swordsman must wield a great hwando capable of bearing the strain of the techniques.
   PL: Ojczysty miecz przekazywany w S Corp. także dzieli się na trzy odnogi: Ciało, Krew i Kość.\nIstnieje wśród nich sztuka miecza służąca do cięcia istot tak olbrzymich jak władca gór.\nBy rozwinąć ją w pełni, potrzeba równie olbrzymiej szabli.
836. [[exme] Pasywka wroga [145002] — nazwa] 두정갑[살] - 철벽
   źródło: Passives_Abnormality-exme.json :: dataList[id=145002].name
   limit: do 60 znaków
   EN: Dujeong Brigandine [Sal] - Iron Bulwark
   PL: Brygantyna dujeong [Sal] - Żelazny mur
837. [[exme] Pasywka wroga [145002] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n스테이지 첫 등장 시 [ChoiSwordsmanshipShield] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanshipShield]이 소멸되었으면 전투 종료</color></mark></b></u>
   źródło: Passives_Abnormality-exme.json :: dataList[id=145002].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [ChoiSwordsmanshipShield]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChoiSwordsmanshipShield] = 두정갑[살] / Dujeong Brigandine [Sal]
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (rounded down)\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nUpon entering the Encounter for the first time, gain 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>When [ChoiSwordsmanshipShield] expires, end Encounter</color></mark></b></u>
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30% (z zaokrągleniem w dół)\n\nDziała efekt [PanicChangeLock]; jeśli na koniec tury trwa Panika, Poczytalność zmienia się na 45\n\nPrzy 1. pojawieniu się na etapie zyskuje: [ChoiSwordsmanshipShield] 5\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy [ChoiSwordsmanshipShield] zniknie, walka się kończy</color></mark></b></u>
838. [[exme] Pasywka wroga [145002] — tekst klimatyczny] 동부의 기승갑은 ‘장착’한다기보다 ‘탑승’하는 개념에 가까운 무구이며, S사의 두정갑 또한 그러한 기승갑의 일종이다.\nR사의 파워드 아머 슈트나 서부 기사들의 풀 플레이트 아머와 같이 두정갑은 사용자의 공방 능력을 비약적으로 끌어올린다.\n다만, 이처럼 뛰어난 성능을 지닌 갑주는 쉽게 보급되지 않는다. 또한 저마다 조작법이 다르고, 작동에는 별도의 연료가 필요하다는 제약 또한 따른다.\n그럼에도 확실한 것은 파워드 아머 슈트와 풀 플레이트 아머, 그리고 여타 기승갑들이 그러했듯, 두정갑이 제공하는 확장된 사거리와 강화된 출력에 탑승자가 익숙해지는 순간, 전장에서의 살상력이 비약적으로 상승한다는 점이다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=145002].flavor
   limit: do 1030 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Eastern Warstride Armors are not so much "equipped" as they are "piloted." S Corp.'s Dujeong Brigandine is one example of such armor.\nMuch like R Corp.'s Powered Armor Suit and the Full Plate Armor used by the Knights of the West, the Dujeong Brigandine greatly augments the user's offensive and defensive combat capabilities.\nYet these advantages do not mean that armors of such potency are readily supplied for combat personnel. Each unit has its own unique controls and comes with the limitation of requiring separate fuels.\nWhat remains certain, however, is that, as with all the aforementioned armors, once a rider has familiarized himself with the Dujeong Brigandine's extended reach and heightened power output, he becomes a machine of war that strides across battlefields with the promise of slaughter.
   PL: Zbroja wierzchowa ze Wschodu to oręż, którego się nie tyle ‘zakłada’, ile ‘dosiada’, a brygantyna dujeong z S Corp. to jedna z takich zbroi.\nJak pancerz wspomagany z R Corp. czy pełna zbroja płytowa rycerzy Zachodu, brygantyna dujeong niebywale podnosi bojowe możliwości użytkownika.\nZbroje o tak znakomitych parametrach nie trafiają jednak łatwo do powszechnego użytku. Każdą obsługuje się inaczej, a na dodatek do działania potrzebują osobnego paliwa.\nJedno jest wszakże pewne: tak jak z pancerzem wspomaganym, pełną zbroją płytową i innymi zbrojami wierzchowymi, gdy tylko jeździec przywyknie do większego zasięgu i wzmocnionej mocy, jakie daje brygantyna dujeong, jego zabójczość na polu walki rośnie niebotycznie.
839. [[exme] Pasywka wroga [145003] — nazwa] 단련하는 무예
   źródło: Passives_Abnormality-exme.json :: dataList[id=145003].name
   limit: do 40 znaków
   EN: Martial Arts of Perseverance
   PL: Szlifowanie Sztuk Walki
840. [[exme] Pasywka wroga [145003] — opis] 합 승리시 [Breath] 횟수 2 증가 (턴당 2회)\n\n자신의 스킬이 적중한 대상의 [Laceration] 위력이 5 미만이면, 공격 종료시 대상에게 [Laceration] 1 부여, [Laceration] 횟수 2 증가 (스킬당 1회, 턴당 2회, 메인 타겟 우선 적용)
   źródło: Passives_Abnormality-exme.json :: dataList[id=145003].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Laceration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: On Clash Win, gain +2 [Breath] Count (2 times per turn)\n\nIf the target this unit's Skill hit has less than 5 [Laceration] Potency, inflict 1 [Laceration] and +2 [Laceration] Count at Attack End (once per Skill, 2 times per turn, prioritize the main target)
   PL: Po wygranym starciu [Breath]: licznik +2 (2 razy na turę)\n\nJeśli [Laceration] celu trafionego umiejętnością tej jednostki wynosi poniżej 5, po ataku nakłada na cel: [Laceration] 1, [Laceration] (licznik +2) (1 raz na umiejętność, 2 razy na turę, najpierw główny cel)
841. [[exme] Pasywka wroga [145003] — tekst klimatyczny] ‘누군가는 재능이 없어 노력한다. 다른 누군가는 재능이 있으면서도 노력하지 않는다.’\n‘결국 제일검의 이름을 받는 것은 재능을 타고난 자라고, 모두가 말했다.’\n‘하지만 상관없다. 언젠가 이 검이 구름과 맞닿을 때까지, 나는 그저 단련할 뿐.’
   źródło: Passives_Abnormality-exme.json :: dataList[id=145003].flavor
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'There are those who persevere in training for lack of talent. Then there are those blessed with talent, only to let it rust.'\n'All men say that the title of Apex Blade can only be seized by the gifted.'\n'It matters not. Until the day comes for this blade of mine to rise high enough to meet the clouds, I shall persevere in honing my prowess.'
   PL: ‘Ktoś się trudzi, bo brak mu talentu. Ktoś inny talent ma, a się nie trudzi.’\n‘I wszyscy mówili, że imię pierwszego miecza i tak przypadnie temu, kto urodził się z talentem.’\n‘Ale to nic. Aż ten miecz któregoś dnia sięgnie chmur, będę go po prostu hartować.’
842. [[exme] Pasywka wroga [145005] — nazwa] 육참
   źródło: Passives_Abnormality-exme.json :: dataList[id=145005].name
   limit: do 40 znaków
   EN: Yield My Flesh
   PL: Poświęcić Ciało
843. [[exme] Pasywka wroga [145005] — opis] 김삿갓에게 가하는 크리티컬 피해량 +20%, 받는 크리티컬 피해량 +20%
   źródło: Passives_Abnormality-exme.json :: dataList[id=145005].desc
   limit: do 120 znaków
   EN: Deal and take +20% damage on Critical Hit against and from Bamboo-hatted Kim
   PL: Obrażenia krytyczne zadawane Kimowi w Kapeluszu +20%, otrzymywane od niego +20%
844. [[exme] Pasywka wroga [145005] — tekst klimatyczny] “살을 취해주마.”
   źródło: Passives_Abnormality-exme.json :: dataList[id=145005].flavor
   limit: do 120 znaków
   EN: "This flesh, I claim."
   PL: “Zabiorę ci ciało.”
845. [[exme] Pasywka wroga [145006] — nazwa] 현상된 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145006].name
   limit: do 40 znaków
   EN: Developed Memories
   PL: Wywołane Wspomnienia
846. [[exme] Pasywka wroga [145006] — opis] 스테이지 등장시, [PhotoTransitionChoi] 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 [PhotoTransitionChoi]이 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n\n복귀 시 퇴각한 턴 만큼 본국태세에 따라 [ChoiSwordsmanship]을 얻거나 잃음\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음
   źródło: Passives_Abnormality-exme.json :: dataList[id=145006].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [PhotoTransitionChoi], [ChoiSwordsmanship], [ChoiSwordsmanshipOne], [ChoiSwordsmanshipMany]
   znaczenie tagów: [PhotoTransitionChoi] = 기억 전환 / Memory Transition; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt
   EN: Upon entering the Encounter, gain 3 [PhotoTransitionChoi]\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 [PhotoTransitionChoi] Stack, Retreat and transition into a different location</color></mark></b></u>\n\nWhen Returning to the field, based on current Battleform of the Homeland, gain or lose [ChoiSwordsmanship]\n- When in [ChoiSwordsmanshipOne]: Gain Stack\n- When in [ChoiSwordsmanshipMany]: Lose Stack
   PL: Przy pojawieniu się na etapie zyskuje: [PhotoTransitionChoi] 3\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury [PhotoTransitionChoi] wynosi 0, wycofuje się, a mapa się zmienia</color></mark></b></u>\n\nPo powrocie, za tyle tur, ile trwało wycofanie, zyskuje lub traci [ChoiSwordsmanship] zależnie od ojczystej postawy\n- [ChoiSwordsmanshipOne]: zyskuje\n- [ChoiSwordsmanshipMany]: traci
847. [[exme] Pasywka wroga [145007] — nazwa] 어긋난 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145007].name
   limit: do 40 znaków
   EN: Mismatched Memories
   PL: Rozbieżne Wspomnienia
848. [[exme] Pasywka wroga [145007] — opis] 턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면,\n(5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면,\n초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=145007].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanshipOne], [ChoiSwordsmanship], [Vulnerable], [ChoiSwordsmanshipMany]
   znaczenie tagów: [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Vulnerable] = 취약 / Fragile; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt
   EN: Turn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Na początku tury działają poniższe efekty\n- Jeśli to [ChoiSwordsmanshipOne] i wartość [ChoiSwordsmanship] jest mniejsza niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości (5 - wartość [ChoiSwordsmanship])\n- Jeśli to [ChoiSwordsmanshipMany] i wartość [ChoiSwordsmanship] jest większa niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości nadwyżki
849. [[exme] Pasywka wroga [145101] — nazwa] 본국검술[살] - 살과 살 가르기
   źródło: Passives_Abnormality-exme.json :: dataList[id=145101].name
   limit: do 80 znaków
   EN: Swordplay of the Homeland [Sal] - Rend Flesh from Flesh
   PL: Ojczysta szermierka [Sal] - Oddzielić ciało od ciała
850. [[exme] Pasywka wroga [145101] — opis] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n3턴 마다 자신의 본국태세를 변경함\n\n참격 속성 스킬이 적중했으면, [Breath] 위력 1 얻음 (스킬당 1회)\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시\n\n턴 시작시 자신의 [ChoiSwordsmanship] 수치가 최솟값이거나 최댓값일 때 강력한 스킬을 사용함\n전 턴에 ‘본국궁 - 살 날리기’를 사용했으면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함\n자신의 체력이 55% 이하면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives_Abnormality-exme.json :: dataList[id=145101].desc
   limit: do 940 znaków
   tokeny: zachowaj dokładnie: \n, [ChoiSwordsmanship], [Breath]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [Breath] = 호흡 / Poise
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\nAssume a different Battleform of the Homeland every 3 turns\n\nOn Hit using a Slash Skill, gain 1 [Breath] Potency (once per Skill)\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- Turn after Stagger\n- When in Low Morale or Panic\n\nTurn Start: At Min or Max [ChoiSwordsmanship] Stacks, use a powerful Skill\nIf this unit used the "Bow of the Homeland - Arrowloose" Skill in the last turn, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self\nAt 55% or lower HP, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self
   PL: Na początku etapu zyskuje: [ChoiSwordsmanship] 5\n\nCo 3 tury zmienia ojczystą postawę\n\nPo trafieniu umiejętnością typu Cięcie zyskuje: [Breath] (moc 1) (1 raz na umiejętność)\n\nPo spełnieniu poniższych warunków używa układu z umiejętnością ‘Ojczysty łuk - Wypuszczenie strzały’\n- Po przegraniu wszystkich starć przez 2 tury z rzędu (bez ataków jednostronnych)\n- W turze po przełamaniu\n- Przy niskim morale i Panice\n\nJeśli na początku tury [ChoiSwordsmanship] ma wartość minimalną lub maksymalną, używa potężnej umiejętności\nPo użyciu ‘Ojczysty łuk - Wypuszczenie strzały’ w poprzedniej turze używa potężnej umiejętności bez względu na [ChoiSwordsmanship]\nPrzy HP 55% lub mniej używa potężnej umiejętności bez względu na [ChoiSwordsmanship] (1 raz na walkę)
851. [[exme] Pasywka wroga [145101] — tekst klimatyczny] 살 당파에서 사용하는 본국검은 죽이는 것에 그 본질을 두지 않는다.\n피가 흐르고 뼈가 드러나도록, 베고 또 베어 대적자의 살점을 떨구는 것. 그것이 '살'의 본국검이다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=145101].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sword of the Homeland passed down in the Sal Court Circle is not, at its heart, an art of killing.\nTo cut and cut again until blood runs dry and the bone is laid bare—that is the essence of this art that strips the opponent's flesh into ribbons.\nThat is the Sword of the Homeland practiced by "Sal."
   PL: Ojczysty miecz, którym włada stronnictwo Ciała, nie upatruje swej istoty w zabijaniu.\nCiąć i ciąć, aż popłynie krew i błyśnie kość, aż z przeciwnika zaczną odpadać strzępy ciała. Oto ojczysty miecz ‘Ciała’.
852. [[exme] Pasywka wroga [145104] — nazwa] 본국검술[살] - 태세 변경
   źródło: Passives_Abnormality-exme.json :: dataList[id=145104].name
   limit: do 70 znaków
   EN: Swordplay of the Homeland [Sal] - Shift Battleform
   PL: Ojczysta szermierka [Sal] - Zmiana postawy
853. [[exme] Pasywka wroga [145104] — opis] <color=#ff6000><mark color=#ff000040><b><u>턴 시작시 자신의 본국태세에 따라 [ChoiSwordsmanship] 2를 얻거나 잃음 (1턴은 발동하지 않음)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n질투 속성 스킬을 장착한 턴에는 [ChoiSwordsmanship] 수치 조정 효과에 영향을 받지 않고 <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [ChoiSwordsmanship]을 5로 초기화함</color></mark></b></u>
   źródło: Passives_Abnormality-exme.json :: dataList[id=145104].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChoiSwordsmanship], [ChoiSwordsmanshipOne], [ChoiSwordsmanshipMany]
   znaczenie tagów: [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal]; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanshipMany] = 본국태세 - 범 사냥 / Battleform of the Homeland - Tigerhunt
   EN: <color=#ff6000><mark color=#ff000040><b><u>Turn Start: Gain or lose 2 [ChoiSwordsmanship] Stack based on Battleform of the Homeland on self (does not activate in the first turn of the Encounter)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: Gain Stack\n- [ChoiSwordsmanshipMany]: Lose Stack\n\nIn the turn where this unit equipped Envy Skills, this unit will not be affected by [ChoiSwordsmanship] Stack adjustment effects, and will <color=#ff6000><mark color=#ff000040><b><u>reset [ChoiSwordsmanship] Stack to 5 next turn</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Na początku tury zależnie od ojczystej postawy zyskuje lub traci [ChoiSwordsmanship] 2 (nie działa w 1. turze)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: zyskuje\n- [ChoiSwordsmanshipMany]: traci\n\nW turze z wyposażoną umiejętnością typu Zazdrość zmiany wartości [ChoiSwordsmanship] nie działają, a <color=#ff6000><mark color=#ff000040><b><u>w następnej turze [ChoiSwordsmanship] wraca do 5</color></mark></b></u>
854. [[exme] Pasywka wroga [145105] — nazwa] 두정갑[살] - 태산
   źródło: Passives_Abnormality-exme.json :: dataList[id=145105].name
   limit: do 60 znaków
   EN: Dujeong Brigandine [Sal] - Great Mountain
   PL: Brygantyna dujeong [Sal] - Wielka góra
855. [[exme] Pasywka wroga [145105] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n턴 시작 시 아래 효과 적용\n\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면,\n(5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면,\n초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives_Abnormality-exme.json :: dataList[id=145105].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [PanicChangeLock], [ChoiSwordsmanshipOne], [ChoiSwordsmanship], [Vulnerable], [ChoiSwordsmanshipMany]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [ChoiSwordsmanshipOne] = 본국태세 - 곰 사냥 / Battleform of the Homeland - Bearhunt; [ChoiSwordsmanship] = 본국검술[살] / Swordplay of the Homeland [Sal] …
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (rounded down)\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nTurn Start: Gain the following effects:\n\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30% (z zaokrągleniem w dół)\n\nDziała efekt [PanicChangeLock]; jeśli na koniec tury trwa Panika, Poczytalność zmienia się na 45\n\nNa początku tury działa\n\n- Jeśli to [ChoiSwordsmanshipOne] i wartość [ChoiSwordsmanship] jest mniejsza niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości (5 - wartość [ChoiSwordsmanship])\n\n- Jeśli to [ChoiSwordsmanshipMany] i wartość [ChoiSwordsmanship] jest większa niż 5,\nzyskuje: <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> w wartości nadwyżki
856. [[exme] Pasywka wroga [145105] — tekst klimatyczny] S사의 기본적인 두정갑을 기반으로, 살·피·뼈, 세 당파는 저마다의 사상에 맞춘 두정갑을 만들어냈다.\n옛이야기에 따르면 ‘살’은 언제나 살생의 첫 시작을 열어왔다. 그들은 누구보다 앞서 적의 살을 가른다.\n‘피’는 살이 갈라질 때마다 흘러나오는 피를 받아 내고, 그 피를 이용해 전투의 지속성을 보완한다.\n‘뼈’는 살생의 마무리를 맡는다. 마디와 마디를 끊어 무릎을 꿇리고, 끝내 적의 목뼈를 베어 삶을 끝낸다.
   źródło: Passives_Abnormality-exme.json :: dataList[id=145105].flavor
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The three Court Circles of Sal, Pi, and Ppyeo each remade the standard Dujeong Brigandine of S Corp. into forms suited to their own doctrines.\nThe olden tales say that the "Sal" has ever been the first to spearhead a slaughter, eager to cleave the enemy's flesh before any other.\nThe "Pi" harvests the blood that spills forth from each opened flesh wound and turns it into endurance on the battlefield.\nThe "Ppyeo" takes the close of a slaughter. They part one joint from the other, bringing the enemy to their knees. Then, a blade through the neckbone finishes the collective act of killing.
   PL: Na podstawie zwykłej brygantyny dujeong z S Corp. trzy stronnictwa: Ciała, Krwi i Kości, stworzyły brygantyny odpowiadające ich własnym ideom.\nWedle dawnych opowieści ‘Ciało’ zawsze dawało początek zabijaniu. Oni pierwsi rozcinają ciało wroga.\n‘Krew’ zbiera krew płynącą z każdego rozcięcia i dzięki niej podtrzymuje walkę.\n‘Kość’ dopełnia dzieła. Przecina staw za stawem, rzuca na kolana, aż wreszcie przecina wrogowi kark i kończy życie.
857. [[exme] Pasywka wroga [146101] — nazwa] 흩어지는 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=146101].name
   limit: do 40 znaków
   EN: Scattering Memories
   PL: Rozwiewające się Wspomnienia
858. [[exme] Pasywka wroga [146101] — opis] 사망 시, 가장 적은 수량의 E.G.O 자원 +1
   źródło: Passives_Abnormality-exme.json :: dataList[id=146101].desc
   limit: do 120 znaków
   EN: On death, give +1 E.G.O resource of the least-owned Affinity
   PL: Po śmierci: +1 do najmniej licznych zasobów E.G.O
859. [[exme] Pasywka wroga [146101] — podsumowanie] 사망 시, E.G.O 자원 획득
   źródło: Passives_Abnormality-exme.json :: dataList[id=146101].summary
   limit: do 120 znaków
   EN: Give E.G.O resource on death
   PL: Po śmierci: zdobywa zasoby E.G.O
860. [[exme] Pasywka wroga [146001] — nazwa] 장소형 뒤틀림: 현상소
   źródło: Passives_Abnormality-exme.json :: dataList[id=146001].name
   limit: do 50 znaków
   EN: Location-type Distortion: Photo Lab
   PL: Zniekształcenie Miejsca: Ciemnia
861. [[exme] Pasywka wroga [146001] — opis] 이 유닛은 사망하지 않고, 자신을 메인 타겟 대상으로 한 스킬 피해만 적용되며, 그 외의 피해를 받지 않음 \n\n속도가 1로 고정됨\n\n스테이지 등장 후 턴 시작시, [PhotoTransitionChoiCamera]을 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 체력이 1이 되거나 턴 시작시 [PhotoTransitionChoiCamera]이 0이면</color></mark></b></u>, 아래 효과 적용\n- N사 2등급 직원과 자신을 소멸 시킴\n- 임경업을 복귀시킴\n- 맵을 변경함
   źródło: Passives_Abnormality-exme.json :: dataList[id=146001].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [PhotoTransitionChoiCamera]
   znaczenie tagów: [PhotoTransitionChoiCamera] = 기억 전환 / Memory Transition
   EN: This unit cannot be killed, and does not take any damage from sources other than Skill damage from Skills attacking this unit as the main target\n\nThis unit's Speed is fixed to 1\n\nTurn Start after entering the Encounter: Gain 3 [PhotoTransitionChoiCamera]\n\n<color=#ff6000><mark color=#ff000040><b><u>If this unit's HP reaches 1, or if [PhotoTransitionChoiCamera] reaches 0 Stack at Turn Start</color></mark></b></u>, activate the following:\n- Remove self and N Corp. Class 2 Staff from the Encounter\n- Return Im Gyeong-eop to the Encounter\n- Move the battle to a different location
   PL: Ta jednostka nie ginie; otrzymuje tylko obrażenia umiejętności, które obierają ją za główny cel, i żadne inne\n\nSzybkość stale wynosi 1\n\nNa początku tury po pojawieniu się na etapie zyskuje: [PhotoTransitionChoiCamera] 3\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy HP spadnie do 1 lub na początku tury [PhotoTransitionChoiCamera] wynosi 0</color></mark></b></u>, działają poniższe efekty\n- Usuwa z walki siebie i pracownika 2. klasy N Corp.\n- Przywraca Im Gyeong-eop\n- Zmienia mapę
862. [[exme] Pasywka wroga [146002] — nazwa] 기억에서 기록으로
   źródło: Passives_Abnormality-exme.json :: dataList[id=146002].name
   limit: do 40 znaków
   EN: From Memory to Record
   PL: Od Wspomnienia do Zapisu
863. [[exme] Pasywka wroga [146002] — opis] S사에서 N사로 돌아온 턴이면, 전투 시작 시 모든 수감자들의 정신력 15 회복
   źródło: Passives_Abnormality-exme.json :: dataList[id=146002].desc
   limit: do 140 znaków
   EN: Combat Start: If the battlefield has returned from S Corp. to N Corp. this turn, heal 15 SP for all Sinners
   PL: Jeśli w tej turze walka wróciła z S Corp. do N Corp., na początku walki wszyscy Grzesznicy odzyskują 15 pkt Poczytalności

## [exme] Pasywka wroga: Passives_Enemy-exme
- plik gry: `Passives_Enemy-exme.json`

864. [[exme] Pasywka wroga [9105701] — nazwa] 살수본위
   źródło: Passives_Enemy-exme.json :: dataList[id=9105701].name
   limit: do 40 znaków
   EN: Bearing of a Salsu
   PL: Postawa Zabójcy
865. [[exme] Pasywka wroga [9105701] — opis] 자신의 [Breath] 횟수가 1이면, [Breath] 횟수가 감소하지 않는 대신 자신의 체력 10 감소 (이 효과로 흐트러지지 않고, 체력이 1 미만이 되지 않음)\n\n기본 스킬의 크리티컬 피해량이 (자신의 잃은 체력 비율 / 2)만큼 증가함 (최대 50%)
   źródło: Passives_Enemy-exme.json :: dataList[id=9105701].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 1 [Breath] Count, lose 10 HP instead of losing [Breath] Count (this effect cannot Stagger this unit and does not drop this unit's HP below 1)\n\nDeal +(missing HP percentage on self / 2) damage on Critical Hit using Base Skills (max 50%)
   PL: Jeśli [Breath] na sobie ma licznik 1, zamiast zmniejszać licznik traci 10 pkt HP (ten efekt nie przełamuje i nie zbija HP poniżej 1)\n\nObrażenia krytyczne umiejętności podstawowych rosną o połowę procentu utraconego HP (maks. 50%)
866. [[exme] Pasywka wroga [9105702] — nazwa] 함께 쉬었던 숨
   źródło: Passives_Enemy-exme.json :: dataList[id=9105702].name
   limit: do 40 znaków
   EN: A Breath Taken Together
   PL: Wspólnie Zaczerpnięty Oddech
867. [[exme] Pasywka wroga [9105702] — opis] 자신의 스킬 및 코인 효과로 [Breath] 위력을 얻을 때, [Breath]이 없거나 [Breath] 위력이 가장 낮은 아군 1명에게 [Breath] 1 부여 (턴당 최대 5회)\n\n턴 시작 시 전장에 김삿갓이 있으면, [SlashDamageUp] 1 얻고 자신의 [Laceration] 횟수 2 증가
   źródło: Passives_Enemy-exme.json :: dataList[id=9105702].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [SlashDamageUp], [Laceration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [Laceration] = 출혈 / Bleed
   EN: When gaining [Breath] Potency using this unit's own Skills and Coin effects, apply 1 [Breath] on an ally that does not have [Breath] or has the lowest [Breath] Potency (5 times per turn)\n\nTurn Start: If Bamboo-hatted Kim is on the field, gain 1 [SlashDamageUp] and +2 [Laceration] Count
   PL: Gdy zyskuje [Breath] (moc) z własnych umiejętności i monet, nakłada na 1 sojusznika bez efektu [Breath] lub z najniższą jego mocą: [Breath] 1 (maks. 5 razy na turę)\n\nJeśli na początku tury na polu walki jest Kim w Kapeluszu, zyskuje: [SlashDamageUp] 1, [Laceration] (licznik +2)
868. [[exme] Pasywka wroga [9105703] — nazwa] 지끈거리는 기억
   źródło: Passives_Enemy-exme.json :: dataList[id=9105703].name
   (powtórzenie elementu 813 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [[exme] Pasywka wroga [9105703] — opis] 합 패배 시 [RegretSCorp] 1 얻음
   źródło: Passives_Enemy-exme.json :: dataList[id=9105703].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RegretSCorp]
   znaczenie tagów: [RegretSCorp] = 지끈거리는 기억 / Headsplitting Memory
   EN: On Clash Lose, gain 1 [RegretSCorp]
   PL: Po przegranym starciu zyskuje: [RegretSCorp] 1
870. [[exme] Pasywka wroga [9105704] — nazwa] 마지막 숨
   źródło: Passives_Enemy-exme.json :: dataList[id=9105704].name
   limit: do 40 znaków
   EN: The Last Breath
   PL: Ostatni Oddech
871. [[exme] Pasywka wroga [9105704] — opis] 자신이 사망했으면, 다음 턴 시작 시 모든 검계 소속 아군에게 [Breath] 5 부여, [Breath] 횟수 2 증가\n\n턴 시작 시 [Breath] 위력이 20 이상이면, 맨 왼쪽 슬롯에 ‘연참’ 장착
   źródło: Passives_Enemy-exme.json :: dataList[id=9105704].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: If this unit is defeated, apply 5 [Breath] and +2 [Breath] Count on all Blade Lineage allies at the next Turn Start\n\nTurn Start: At 20+ [Breath] Potency, equip "Slash Series" on the leftmost Slot
   PL: Po śmierci na początku następnej tury nakłada na wszystkich sojuszników z Rodu Ostrza: [Breath] 5 (licznik +2)\n\nJeśli na początku tury [Breath] ma moc co najmniej 20, w skrajnym lewym slocie umieszcza ‘Ciąg Cięć’
872. [[exme] Pasywka wroga [9105804] — nazwa] 마지막 숨
   źródło: Passives_Enemy-exme.json :: dataList[id=9105804].name
   (powtórzenie elementu 870 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [[exme] Pasywka wroga [9105804] — opis] 자신이 사망했으면, 다음 턴 시작 시 모든 검계 소속 아군에게 [Breath] 5 부여, [Breath] 횟수 2 증가\n\n턴 시작 시 [Breath] 위력이 20 이상이면, 맨 왼쪽 슬롯에 ‘연참’ 장착
   źródło: Passives_Enemy-exme.json :: dataList[id=9105804].desc
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [fools] Wróg / część: Enemies-fools
- plik gry: `Enemies-fools.json`

874. [[fools] Wróg / część [8999] — nazwa] 꼬미와 베르길리우스?
   źródło: Enemies-fools.json :: dataList[id=8999].name
   limit: do 40 znaków
   EN: Kkomi and Vergilius?
   PL: Kkomi i Vergilius?
875. [[fools] Wróg / część [8999] — opis] 본체
   źródło: Enemies-fools.json :: dataList[id=8999].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [fools] Umiejętności wrogów / Anomalii — Skills_fools
- grupa rozdziału/trybu: `fools` · plik: `Skills_fools.json`

876. [Umiejętność wroga [899901] (ulepszenie 1) — nazwa] 사탕 줘.
   źródło: Skills_fools.json :: dataList[id=899901].levelList[level=1].name
   limit: do 40 znaków
   EN: Gimme Candy.
   PL: Daj cukierka.
877. [Umiejętność wroga [899901] (ulepszenie 1) — opis] [CandyForCharon]을 가진 대상 우선 공격\n[EndSkill] 대상에게 [CandyForCharon]이 없다면, [CandyForCharon]을 부여함
   źródło: Skills_fools.json :: dataList[id=899901].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CandyForCharon], [EndSkill]
   znaczenie tagów: [CandyForCharon] = 사탕? / Candy?; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Prioritizes targets with [CandyForCharon]\n[EndSkill] If the target does not have [CandyForCharon], inflict [CandyForCharon]
   PL: Atakuje najpierw cel z efektem [CandyForCharon]\n[EndSkill] Jeśli cel nie ma efektu [CandyForCharon], nakłada: [CandyForCharon]
878. [Umiejętność wroga [899901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_fools.json :: dataList[id=899901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [899901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [CandyForCharon]이 있으면, 대상은 다음 턴 흐트러짐 상태가 됨.
   źródło: Skills_fools.json :: dataList[id=899901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CandyForCharon]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CandyForCharon] = 사탕? / Candy?
   EN: [OnSucceedAttack] If target has [CandyForCharon], the target becomes Staggered next turn.
   PL: [OnSucceedAttack] Jeśli cel ma efekt [CandyForCharon], w następnej turze wpada w stan przełamania.
880. [Umiejętność wroga [899902] (ulepszenie 1) — nazwa] 없어. 사탕.
   źródło: Skills_fools.json :: dataList[id=899902].levelList[level=1].name
   limit: do 40 znaków
   EN: No Candy.
   PL: Nie ma. Cukierka.
881. [Umiejętność wroga [899903] (ulepszenie 1) — nazwa] 너희들…
   źródło: Skills_fools.json :: dataList[id=899903].levelList[level=1].name
   limit: do 40 znaków
   EN: You...
   PL: Wy…
882. [Umiejętność wroga [899903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_fools.json :: dataList[id=899903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [Umiejętność wroga [899903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_fools.json :: dataList[id=899903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [899904] (ulepszenie 1) — nazwa] …꼬미가, 화났어.
   źródło: Skills_fools.json :: dataList[id=899904].levelList[level=1].name
   limit: do 40 znaków
   EN: ... Kkomi's angry.
   PL: …Kkomi się gniewa.
885. [Umiejętność wroga [899904] (ulepszenie 1) — opis] [BeforeAttack] [CandyForCharon]을 가진 인격 수만큼 공격 가중치 증가\n[WhenUse] [CandyForCharon]을 가진 인격 수만큼 합 위력이 증가
   źródło: Skills_fools.json :: dataList[id=899904].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [CandyForCharon], [WhenUse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [CandyForCharon] = 사탕? / Candy?; [WhenUse] = [사용시] / [On Use]
   EN: [BeforeAttack] Gain Atk Weight equal to number of enemies with [CandyForCharon]\n[WhenUse] Gain Clash Power equal to the number of enemies with [CandyForCharon]
   PL: [BeforeAttack] Waga ataku rośnie o liczbę Tożsamości z efektem [CandyForCharon]\n[WhenUse] Siła starcia rośnie o liczbę Tożsamości z efektem [CandyForCharon]
886. [Umiejętność wroga [899904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_fools.json :: dataList[id=899904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [899904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_fools.json :: dataList[id=899904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
888. [Umiejętność wroga [899905] (ulepszenie 1) — nazwa] 부릉부릉
   źródło: Skills_fools.json :: dataList[id=899905].levelList[level=1].name
   limit: do 40 znaków
   EN: Vroom-Vroom
   PL: Brum-brum
889. [Umiejętność wroga [899905] (ulepszenie 1) — opis] [WhenUse] [CandyForCharon]을 가진 인격 수만큼 합 위력이 증가\n[CandyForCharon]을 가진 인격 수만큼 피해량 +10% (최대 100%)
   źródło: Skills_fools.json :: dataList[id=899905].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [CandyForCharon]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [CandyForCharon] = 사탕? / Candy?
   EN: [WhenUse] Gain Clash Power equal to the number of Identities with [CandyForCharon]\nDeal +10% damage for every Identity with [CandyForCharon] (max 100%)
   PL: [WhenUse] Siła starcia rośnie o liczbę Tożsamości z efektem [CandyForCharon]\nObrażenia +10% za każdą Tożsamość z efektem [CandyForCharon] (maks. 100%)
890. [Umiejętność wroga [899906] (ulepszenie 1) — nazwa] 때렸어. 꼬미를
   źródło: Skills_fools.json :: dataList[id=899906].levelList[level=1].name
   limit: do 40 znaków
   EN: You hit Kkomi.
   PL: Uderzyliście. Kkomi.
891. [Umiejętność wroga [899906] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [ParryingResultUp] 2, [Agility] 2 얻음
   źródło: Skills_fools.json :: dataList[id=899906].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ParryingResultUp], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Agility] = 신속 / Haste
   EN: [WhenUse] Gain 2 [ParryingResultUp] and 2 [Agility] next turn
   PL: [WhenUse] Zyskuje na następną turę: [ParryingResultUp] 2, [Agility] 2

## [fools] Pasywka wroga: Passives_fools
- plik gry: `Passives_fools.json`

892. [[fools] Pasywka wroga [899901] — nazwa] 사탕 있어?
   źródło: Passives_fools.json :: dataList[id=899901].name
   limit: do 40 znaków
   EN: Got Candy?
   PL: Masz cukierka?
893. [[fools] Pasywka wroga [899901] — opis] 편성 순서가 가장 빠른 인격 순서로 [CandyForCharon]이 없는 적 1명에게 턴 시작 시 [CandyForCharon]을 부여함
   źródło: Passives_fools.json :: dataList[id=899901].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CandyForCharon]
   znaczenie tagów: [CandyForCharon] = 사탕? / Candy?
   EN: Turn Start: in Deployment Order, inflict [CandyForCharon] against 1 enemy without [CandyForCharon]
   PL: Na początku tury nakłada na 1 wroga bez efektu [CandyForCharon], wg kolejności Tożsamości w składzie: [CandyForCharon]
894. [[fools] Pasywka wroga [899902] — nazwa] 붉은 기운
   źródło: Passives_fools.json :: dataList[id=899902].name
   limit: do 40 znaków
   EN: The Red Aura
   PL: Czerwona Aura
895. [[fools] Pasywka wroga [899902] — opis] 스테이지 시작 시, 베르길리우스가 스테이지동안 유지되는 보호막 일정량 얻음\n보호막이 사라지면, 해당 턴 종료됨
   źródło: Passives_fools.json :: dataList[id=899902].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Encounter Start: Vergilius gains a certain amount of Shield that lasts for the duration of the Encounter\nTurn ends when the Shield is broken
   PL: Na początku etapu Vergilius zyskuje pewną ilość Tarczy, która trwa cały etap\nGdy Tarcza zniknie, ta tura się kończy
896. [[fools] Pasywka wroga [899903] — nazwa] 부릉부릉. 화났어
   źródło: Passives_fools.json :: dataList[id=899903].name
   limit: do 40 znaków
   EN: Vroom-vroom. Angry now
   PL: Brum-brum. Gniewa się
897. [[fools] Pasywka wroga [899903] — opis] 보호막이 소모되면, 패턴 변경됨\n- 속도가 20으로 고정됨\n- 체력 피해를 더 이상 받지 않음
   źródło: Passives_fools.json :: dataList[id=899903].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Shield is depleted, gains a new pattern\n- Fix Speed to 20\n- No longer takes any HP damage
   PL: Gdy Tarcza się wyczerpie, zmienia się układ\n- Szybkość stale wynosi 20\n- HP nie ponosi już obrażeń

## [hidden] Wróg / część: Enemies-hidden
- plik gry: `Enemies-hidden.json`

898. [[hidden] Wróg / część [124301] — nazwa] 본체
   źródło: Enemies-hidden.json :: dataList[id=124301].name
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
899. [[hidden] Wróg / część [124301] — opis] 베르길리우스
   źródło: Enemies-hidden.json :: dataList[id=124301].desc
   limit: do 120 znaków
   EN: Vergilius
   PL: Vergilius
900. [[hidden] Wróg / część [124302] — nazwa] 꼬미
   źródło: Enemies-hidden.json :: dataList[id=124302].name
   limit: do 40 znaków
   EN: Kkomi
   PL: Kkomi
901. [[hidden] Wróg / część [124302] — opis] 꼬미
   źródło: Enemies-hidden.json :: dataList[id=124302].desc
   (powtórzenie elementu 900 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
