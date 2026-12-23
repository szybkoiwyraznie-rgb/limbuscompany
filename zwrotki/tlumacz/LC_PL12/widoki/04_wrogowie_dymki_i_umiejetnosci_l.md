# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część l) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [mirror] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror
- grupa rozdziału/trybu: `mirror` · plik: `Skills_Abnormality_Mirror.json`

1. [Umiejętność wroga [808202] (ulepszenie 1) — nazwa] 깊은 찌르기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808202].levelList[level=1].name
   limit: do 40 znaków
   EN: Deep Thrust
   PL: Głębokie pchnięcie
2. [Umiejętność wroga [808202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 6 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 6
3. [Umiejętność wroga [808203] (ulepszenie 1) — nazwa] 쥐어짐
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808203].levelList[level=1].name
   limit: do 40 znaków
   EN: The Gripping
   PL: Zaciśnięcie
4. [Umiejętność wroga [808203] (ulepszenie 1) — opis] [StartBattle] 다음 턴동안 대상을 주시함
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gazes into the target for the next turn
   PL: [StartBattle] Przez następną turę wpatruje się w cel
5. [Umiejętność wroga [808204] (ulepszenie 1) — nazwa] 광소
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808204].levelList[level=1].name
   limit: do 40 znaków
   EN: Cackle
   PL: Szaleńczy śmiech
6. [Umiejętność wroga [808204] (ulepszenie 1) — opis] [WhenUse] 대상에게 정신피해 10
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Deal 10 SP damage
   PL: [WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności
7. [Umiejętność wroga [808204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Attack Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 1
8. [Umiejętność wroga [808205] (ulepszenie 1) — nazwa] 죄악을 꿰뚫는 못
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808205].levelList[level=1].name
   limit: do 40 znaków
   EN: Sin-skewering Nail
   PL: Gwóźdź przebijający grzech
9. [Umiejętność wroga [808205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Gwoździe N Corp. 1
10. [Umiejętność wroga [808205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [Umiejętność wroga [808205] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808205].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Umiejętność wroga [808206] (ulepszenie 1) — nazwa] 정화
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].name
   limit: do 40 znaków
   EN: Purify
   PL: Oczyszczenie
13. [Umiejętność wroga [808206] (ulepszenie 1) — opis] [WhenUse] 대상 체력이 30%미만이면 스킬 위력 +2
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target’s HP is below 30%, Skill Power +2
   PL: [WhenUse] Jeśli HP celu jest poniżej 30%: moc umiejętności +2
14. [Umiejętność wroga [808206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails
   PL: [OnSucceedAttack] Nakłada: Gwoździe N Corp. 1
15. [Umiejętność wroga [808206] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność wroga [808206] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [808206] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5이상 있으면, 흐트러짐 상태로 만들고 N사의 못을 없앰
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them and remove the Nails
   PL: [OnSucceedAttack] Jeśli cel ma Gwoździe N Corp. o wartości co najmniej 5, przełamuje go i usuwa Gwoździe
18. [Umiejętność wroga [808208] (ulepszenie 1) — nazwa] 처단할지어다!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808208].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shall Claim Your Life!
   PL: Wymierzę ci sprawiedliwość!
19. [Umiejętność wroga [808208] (ulepszenie 1) — opis] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808208].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] User becomes Staggered
   PL: [DefeatDuel] Wpada w stan przełamania
20. [Umiejętność wroga [808208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamuje cel i nakłada na następną turę: Podatność 10
21. [Umiejętność wroga [808210] (ulepszenie 1) — nazwa] 가소로워
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808210].levelList[level=1].name
   limit: do 40 znaków
   EN: You Are Nothing
   PL: Żałosne
22. [Umiejętność wroga [808210] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 정신피해 5
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808210].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Deal 5 SP damage
   PL: [OnSucceedEvade] Zadaje celowi 5 pkt obrażeń Poczytalności
23. [Umiejętność wroga [808301] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808301].levelList[level=1].name
   limit: do 40 znaków
   EN: Protoplast’s Wings
   PL: Skrzydła pierwszego człowieka
24. [Umiejętność wroga [808302] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808302].levelList[level=1].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [808303] (ulepszenie 1) — nazwa] 무구한 날개짓
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].name
   limit: do 40 znaków
   EN: Innocent Flutters
   PL: Niewinny trzepot
26. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 1
27. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1
28. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [808303] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808303].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [808304] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808304].levelList[level=1].name
   limit: do 40 znaków
   EN: Broken Wings
   PL: Złamane skrzydła
35. [Umiejętność wroga [808304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [808304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność wroga [808304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [808304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [808305] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808305].levelList[level=1].name
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [808305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [808305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność wroga [808305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność wroga [808305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność wroga [808306] (ulepszenie 1) — nazwa] 격노한 날개짓
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808306].levelList[level=1].name
   limit: do 40 znaków
   EN: Enraged Flutters
   PL: Wściekły trzepot
45. [Umiejętność wroga [808307] (ulepszenie 1) — nazwa] 고결한 정화
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].name
   limit: do 40 znaków
   EN: Noble Purification
   PL: Szlachetne Oczyszczenie
46. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 1
47. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2
48. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność wroga [808307] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808307].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [808308] (ulepszenie 1) — nazwa] 영예로운 쥐어짐
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808308].levelList[level=1].name
   limit: do 40 znaków
   EN: Honorable Grip
   PL: Zaszczytny ucisk
53. [Umiejętność wroga [808308] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 30%미만이면 피해량 +100%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808308].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target’s HP is below 30%, +100% Damage
   PL: [WhenUse] Jeśli HP celu jest poniżej 30%: obrażenia +100%
54. [Umiejętność wroga [808308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 체력이 30% 미만이면 즉시 처치하고, 체력을 30 회복\n다음 턴에 공격 위력 증가를 2 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target’s HP is below 30%, kill them and heal 30 HP\nGain 2 Attack Power Up next turn
   PL: [OnSucceedAttackHead] Jeśli HP celu jest poniżej 30%, zabija go i odzyskuje 30 pkt HP\nZyskuje na następną turę: Wzrost Mocy Ataku 2
55. [Umiejętność wroga [808309] (ulepszenie 1) — nazwa] 참회하라!!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808309].levelList[level=1].name
   limit: do 40 znaków
   EN: Repent!!
   PL: Pokutuj!!
56. [Umiejętność wroga [808309] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 30%미만이면 피해량 +100%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808309].levelList[level=1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [808309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 5
58. [Umiejętność wroga [808309] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808309].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 5
59. [Umiejętność wroga [808310] (ulepszenie 1) — nazwa] 온전한 살덩이
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808310].levelList[level=1].name
   limit: do 40 znaków
   EN: Peerless Flesh
   PL: Nienaruszone ciało
60. [Umiejętność wroga [808401] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808401].levelList[level=1].name
   limit: do 40 znaków
   EN: Clap
   PL: Klaśnięcie
61. [Umiejętność wroga [808401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 1
62. [Umiejętność wroga [808402] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808402].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful Clap
   PL: Potężne klaśnięcie
63. [Umiejętność wroga [808402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 공격 위력 감소 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Mocy Ataku 3
64. [Umiejętność wroga [808403] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808403].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Whip
   PL: Smagnięcie ogonem
65. [Umiejętność wroga [808403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [808403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Fragile next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność 3
67. [Umiejętność wroga [808404] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808404].levelList[level=1].name
   limit: do 40 znaków
   EN: Pressing Sac
   PL: Ucisk worka
68. [Umiejętność wroga [808404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę Spętanie 3
69. [Umiejętność wroga [808405] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808405].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood Cannon
   PL: Krwawe działo
70. [Umiejętność wroga [808405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 5
71. [Umiejętność wroga [808405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 20 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 20 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 20
72. [Umiejętność wroga [808406] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808406].levelList[level=1].name
   limit: do 40 znaków
   EN: Clotting
   PL: Krzepnięcie
73. [Umiejętność wroga [808406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 30 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 30 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 30
74. [Umiejętność wroga [808501] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808501].levelList[level=1].name
   limit: do 40 znaków
   EN: Claw
   PL: Drapnięcie
75. [Umiejętność wroga [808501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2.
76. [Umiejętność wroga [808502] (ulepszenie 1) — nazwa] 등압
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808502].levelList[level=1].name
   limit: do 40 znaków
   EN: Constant Voltage
   PL: Stałe napięcie
77. [Umiejętność wroga [808502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 1.
78. [Umiejętność wroga [808503] (ulepszenie 1) — nazwa] 등압추격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808503].levelList[level=1].name
   limit: do 40 znaków
   EN: Electromotive Pursuit
   PL: Pościg pod napięciem
79. [Umiejętność wroga [808503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność wroga [808503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 4 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 4.
81. [Umiejętność wroga [808504] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808504].levelList[level=1].name
   limit: do 40 znaków
   EN: Howl
   PL: Howling
82. [Umiejętność wroga [808504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2.
83. [Umiejętność wroga [808504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 수비 위력 감소 4 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Defense Power Down
   PL: [OnSucceedAttackHead] Nakłada: Spadek Mocy Obrony 4.
84. [Umiejętność wroga [808505] (ulepszenie 1) — nazwa] 전격 하울링
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808505].levelList[level=1].name
   limit: do 40 znaków
   EN: Electrified Howl
   PL: Elektryczny Howling
85. [Umiejętność wroga [808505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 3 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 3.
86. [Umiejętność wroga [808506] (ulepszenie 1) — nazwa] 피뢰
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808506].levelList[level=1].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
87. [Umiejętność wroga [808506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2.
88. [Umiejętność wroga [808506] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 파열 5 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 5.
89. [Umiejętność wroga [808507] (ulepszenie 1) — nazwa] 적뢰
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808507].levelList[level=1].name
   limit: do 40 znaków
   EN: Red Bolts
   PL: Czerwone pioruny
90. [Umiejętność wroga [808507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 10 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 10.
91. [Umiejętność wroga [808508] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808508].levelList[level=1].name
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [808508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
93. [Umiejętność wroga [808508] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 수비 위력 감소 4 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność wroga [808601] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808601].levelList[level=1].name
   limit: do 40 znaków
   EN: Bite
   PL: Rozszarpanie zębami
95. [Umiejętność wroga [808601] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain 2 Self-charge\n[DefeatDuel] Lose 1 Self-charge
   PL: [WhenUse] Zyskuje: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 1
96. [Umiejętność wroga [808601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여, 출혈 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed and +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3 (licznik +2)
97. [Umiejętność wroga [808602] (ulepszenie 1) — nazwa] 꼬리찌르기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808602].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Poke
   PL: Dźgnięcie ogonem
98. [Umiejętność wroga [808602] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808602].levelList[level=1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Umiejętność wroga [808602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여, 출혈 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Umiejętność wroga [808602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność wroga [808603] (ulepszenie 1) — nazwa] 감아 조이기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808603].levelList[level=1].name
   limit: do 40 znaków
   EN: Wrapping Coil
   PL: Oplecenie i ściśnięcie
102. [Umiejętność wroga [808603] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808603].levelList[level=1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [808603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile
   PL: [OnSucceedAttack] Nakłada: Podatność 2
104. [Umiejętność wroga [808603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 2
105. [Umiejętność wroga [808604] (ulepszenie 1) — nazwa] 전류 주입
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808604].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Load
   PL: Ładunek elektryczny
106. [Umiejętność wroga [808604] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +10%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Self-charge\nDeal +10% damage to targets with Paralyze
   PL: [WhenUse] Zyskuje: Samoładowanie 1\nJeśli cel ma Paraliż: obrażenia +10%
107. [Umiejętność wroga [808604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 3
108. [Umiejętność wroga [808605] (ulepszenie 1) — nazwa] 전기 방류
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808605].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie prądu
109. [Umiejętność wroga [808605] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +10%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808605].levelList[level=1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [808605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [808606] (ulepszenie 1) — nazwa] 전기 방출
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808606].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Discharge
   PL: Wyładowanie elektryczne
112. [Umiejętność wroga [808606] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +20%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808606].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Self-charge\nDeal +20% damage to targets with Paralyze
   PL: [WhenUse] Zyskuje: Samoładowanie 1\nJeśli cel ma Paraliż: obrażenia +20%
113. [Umiejętność wroga [808606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [808606] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808606].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 5
115. [Umiejętność wroga [808607] (ulepszenie 1) — nazwa] 초고압 전기 방출
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808607].levelList[level=1].name
   limit: do 50 znaków
   EN: High-voltage Electric Discharge
   PL: Wysokonapięciowe wyładowanie
116. [Umiejętność wroga [808607] (ulepszenie 1) — opis] 가지고 있는 자가 충전 전부 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808607].levelList[level=1].desc
   limit: do 120 znaków
   EN: Spend all Self-charge
   PL: Zużywa całe posiadane Samoładowanie
117. [Umiejętność wroga [808607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [808607] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상이 축전 상태일 때, 최종 피해량의 40%만큼 고정 피해
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808607].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Capacitor, deal 40% of damage dealt as fixed damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt Kumulacja Prądu: stałe obrażenia równe 40% końcowych obrażeń
119. [Umiejętność wroga [808607] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 마비 3, 축전 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808607].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze and 1 Capacitor
   PL: [OnSucceedAttack] Nakłada: Paraliż 3, Kumulacja Prądu 1
120. [Umiejętność wroga [808608] (ulepszenie 1) — nazwa] 똬리틀기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808608].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
121. [Umiejętność wroga [808608] (ulepszenie 1) — opis] 이 스킬이 슬롯에 있을 때 머리 부위 현재 체력만큼 보호막 얻음.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808608].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this skill is on a slot, gain Shield by the head's current HP
   PL: Gdy ta umiejętność jest w slocie, zyskuje Tarczę równą obecnemu HP części Głowa.
122. [Umiejętność wroga [808609] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808609].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Head
   PL: Wijąca się głowa
123. [Umiejętność wroga [808609] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 2 소모\n[DefeatDuel] 자가 충전 2 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808609].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 2 Self-charge\n[DefeatDuel] Lose 2 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 2
124. [Umiejętność wroga [808609] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808609].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [808610] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808610].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Tail
   PL: Wijący się ogon
126. [Umiejętność wroga [808610] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 2 소모\n[DefeatDuel] 자가 충전 3 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808610].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 2 Self-charge\n[DefeatDuel] Lose 3 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 3
127. [Umiejętność wroga [808610] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808610].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [808701] (ulepszenie 1) — nazwa] 침울한 신음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808701].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Moan
   PL: Ponury jęk
129. [Umiejętność wroga [808701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 3
130. [Umiejętność wroga [808702] (ulepszenie 1) — nazwa] 몰아치는 침잠
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808702].levelList[level=1].name
   limit: do 40 znaków
   EN: Raging Withdrawal
   PL: Nawałnica przygnębienia
131. [Umiejętność wroga [808702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +2)
132. [Umiejętność wroga [808702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [808703] (ulepszenie 1) — nazwa] 슬픔의 반동
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808703].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Recoil
   PL: Odrzut smutku
134. [Umiejętność wroga [808703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3)
135. [Umiejętność wroga [808703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 2
136. [Umiejętność wroga [808704] (ulepszenie 1) — nazwa] 슬픔의 격류
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Torrent
   PL: Rwący nurt smutku
137. [Umiejętność wroga [808704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +2)
138. [Umiejętność wroga [808704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 3
139. [Umiejętność wroga [808704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 2
140. [Umiejętność wroga [808705] (ulepszenie 1) — nazwa] 무언가를 찾는 울음소리
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].name
   limit: do 40 znaków
   EN: Cries Seeking Something
   PL: Płacz, który czegoś szuka
141. [Umiejętność wroga [808705] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 낡은 우산 소환
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Spawn an Old Umbrella next turn
   PL: [WhenUse] W następnej turze przywołuje: Stary Parasol
142. [Umiejętność wroga [808705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 5
143. [Umiejętność wroga [808705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 낡은 우산 수만큼 가하는 피해량 +15%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal +15% damage for each Old Umbrella
   PL: [OnSucceedAttackHead] Zadawane obrażenia +15% za każdy Stary Parasol
144. [Umiejętność wroga [808706] (ulepszenie 1) — nazwa] 기다림
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808706].levelList[level=1].name
   limit: do 40 znaków
   EN: Waiting
   PL: Czekanie
145. [Umiejętność wroga [808706] (ulepszenie 1) — opis] [StartBattle] 모든 적 정신력 -20
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All enemies lose 20 SP
   PL: [StartBattle] Poczytalność wszystkich wrogów -20
146. [Umiejętność wroga [808801] (ulepszenie 1) — nazwa] 흩뿌려지는 슬픔
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808801].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Sorrow
   PL: Rozsiewany smutek
147. [Umiejętność wroga [808801] (ulepszenie 1) — opis] [EndSkill] 모든 적의 파열 횟수 2, 침잠 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Inflict +2 Rupture Count and +2 Sinking Count to all enemies
   PL: [EndSkill] Liczniki wszystkich wrogów: Rozerwanie +2, Zatonięcie +2
148. [Umiejętność wroga [808901] (ulepszenie 1) — nazwa] 얽혀가는 부적
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808901].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Talisman
   PL: Oplatający talizman
149. [Umiejętność wroga [808901] (ulepszenie 1) — opis] [WhenUse] 대상에게 얽혀온 저주 부적 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 2 Entangled Curse Talisman
   PL: [WhenUse] Nakłada: Wplątany Talizman Klątwy 2
150. [Umiejętność wroga [808901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2. Licznik +2
151. [Umiejętność wroga [808902] (ulepszenie 1) — nazwa] 쌓여가는 저주
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].name
   limit: do 40 znaków
   EN: Cumulating Curse
   PL: Narastająca klątwa
152. [Umiejętność wroga [808902] (ulepszenie 1) — opis] [WhenUse] 대상에게 얽혀온 저주 부적 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 1 Entangled Curse Talisman
   PL: [WhenUse] Nakłada: Wplątany Talizman Klątwy 1
153. [Umiejętność wroga [808902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 얽혀온 저주 부적 만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Entangled Curse Talisman by target's Entangled Curse Talisman
   PL: [OnSucceedAttack] Nakłada Wplątany Talizman Klątwy w liczbie, jaką cel już ma
154. [Umiejętność wroga [808902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 5
155. [Umiejętność wroga [808902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 2 부여. 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 2 oraz licznik Rozerwania +2
156. [Umiejętność wroga [808903] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808903].levelList[level=1].name
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
157. [Umiejętność wroga [808903] (ulepszenie 1) — opis] [EndBattle] 다시 붙여진 저주 부적 전부 소멸
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] Remove all Reattached Curse Talisman
   PL: [EndBattle] Usuwa cały efekt Ponownie Przyklejony Talizman Klątwy
158. [Umiejętność wroga [808903] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808903].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 5
159. [Umiejętność wroga [808903] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808903].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 5
160. [Umiejętność wroga [808904] (ulepszenie 1) — nazwa] 이전하는 부적
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808904].levelList[level=1].name
   limit: do 40 znaków
   EN: Transferring Talisman
   PL: Przenoszący się talizman
161. [Umiejętność wroga [808904] (ulepszenie 1) — opis] [WhenUse] 대상의 얽혀온 저주 부적 을 전부 소멸. 소멸시킨만큼 다시 붙여진 저주 부적 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808904].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Remove all Entangled Curse Talisman from target; Gain the same amount of Reattached Curse Talisman
   PL: [WhenUse] Usuwa celowi cały Wplątany Talizman Klątwy. Zyskuje tyle samo: Ponownie Przyklejony Talizman Klątwy
162. [Umiejętność wroga [808905] (ulepszenie 1) — nazwa] 복제되는 저주
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808905].levelList[level=1].name
   limit: do 40 znaków
   EN: Proliferating Curse
   PL: Mnożąca się klątwa
163. [Umiejętność wroga [808905] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 얽혀온 저주 부적 만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict Entangled Curse Talisman by target's Entangled Curse Talisman
   PL: [WhenUse] Nakłada Wplątany Talizman Klątwy w liczbie, jaką cel już ma
164. [Umiejętność wroga [809001] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809001].levelList[level=1].name
   limit: do 40 znaków
   EN: Wanna Get Drunk?
   PL: Chcesz się upić?
165. [Umiejętność wroga [809001] (ulepszenie 1) — opis] 합 진행 시 고양 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809001].levelList[level=1].desc
   limit: do 120 znaków
   EN: In a clash, give 1 Morale Boost
   PL: W starciu nakłada: Podniesienie Morale 1
166. [Umiejętność wroga [809001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie 5 (licznik +2)
167. [Umiejętność wroga [809002] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809002].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Share the Drink!
   PL: Podzielmy się trunkiem!
168. [Umiejętność wroga [809002] (ulepszenie 1) — opis] 합 진행 시 고양 2 부여\n[WhenUse] 체력 5% 회복
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: In a clash, give 2 Morale Boost\n[WhenUse] Heal 5% HP
   PL: W starciu nakłada: Podniesienie Morale 2\n[WhenUse] Odzyskuje 5% HP
169. [Umiejętność wroga [809002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność wroga [809003] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809003].levelList[level=1].name
   limit: do 40 znaków
   EN: This is All I Got!
   PL: Tylko tyle mi zostało!
171. [Umiejętność wroga [809003] (ulepszenie 1) — opis] 합 진행 시 고양 2 부여\n진동을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In a clash, give 2 Morale Boost\nPrioritizes enemies with Tremor
   PL: W starciu nakłada: Podniesienie Morale 2\nAtakuje najpierw cel z efektem Drżenie
172. [Umiejętność wroga [809003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 폭발
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst by target's Tremor Count
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia tyle razy, ile wynosi licznik Drżenia celu
173. [Umiejętność wroga [809004] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809004].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have This!
   PL: To wypiję ja!
174. [Umiejętność wroga [809004] (ulepszenie 1) — opis] [CantDuel]\n대상 변경 불가.\n고양 을 가진 대상 우선 공격\n대상에게 취기 가 없다면, 합 위력 +5
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809004].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nCannot be redirected\nPrioritizes enemies with Morale Boost\nIf target has no Tipsy, Clash Power +5
   PL: [CantDuel]\nNie można zmienić celu.\nAtakuje najpierw cel z efektem Podniesienie Morale\nJeśli cel nie ma Upojenia: siła starcia +5
175. [Umiejętność wroga [809004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 고양을 가지고 있다면, 고양 만큼 피해량 +10%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Morale Boost, deal +10% damage for each Count
   PL: [OnSucceedAttack] Jeśli cel ma Podniesienie Morale: obrażenia +10% za każdy punkt tego efektu
176. [Umiejętność wroga [809004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 취기 를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Tipsy, deal 0 damage, and user loses 50 HP
   PL: [OnSucceedAttack] Jeśli cel ma Upojenie, zadawane obrażenia spadają do 0, a własne HP -50
177. [Umiejętność wroga [809004] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 고양 혹은 취기 전부 소모 시킴
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809004].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove all Morale Boost or Tipsy
   PL: [OnSucceedAttack] Zużywa w całości Podniesienie Morale lub Upojenie
178. [Umiejętność wroga [809005] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809005].levelList[level=1].name
   (powtórzenie elementu 173 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność wroga [809005] (ulepszenie 1) — opis] 고양을 가진 대상 우선 공격\n대상에게 취기 가 없다면, 합 위력 +5
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809005].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritizes enemies with Morale Boost\nIf target has no Tipsy, Clash Power +5
   PL: Atakuje najpierw cel z efektem Podniesienie Morale\nJeśli cel nie ma Upojenia: siła starcia +5
180. [Umiejętność wroga [809005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 고양 을 가지고 있다면, 고양 만큼 피해량 +100%
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Morale Boost, deal +100% damage for each Count
   PL: [OnSucceedAttack] Jeśli cel ma Podniesienie Morale: obrażenia +100% za każdy punkt tego efektu
181. [Umiejętność wroga [809005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 취기 를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Umiejętność wroga [809005] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 고양 혹은 취기 전부 소모 시킴
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809005].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [809006] (ulepszenie 1) — nazwa] 이번에는 안돼!
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].name
   limit: do 40 znaków
   EN: Not This Time!
   PL: Tym razem nie!
184. [Umiejętność wroga [809006] (ulepszenie 1) — opis] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes Fairy Wine
   PL: Atakuje najpierw Wróżkowe Wino
185. [Umiejętność wroga [809006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] Po ataku na Wróżkowe Wino w następnej turze odzyskuje 10% HP i zyskuje: Wzrost Mocy Ataku 2, Przyspieszenie 2, Ochrona 2.
186. [Umiejętność wroga [809007] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809007].levelList[level=1].name
   limit: do 40 znaków
   EN: You Like This Brew?
   PL: Smakuje ci ten wróżkowy trunek?
187. [Umiejętność wroga [809007] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 속박 1 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809007].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Bind next turn
   PL: [WhenUse] Zyskuje na następną turę: Spętanie 1
188. [Umiejętność wroga [809101] (ulepszenie 1) — nazwa] 요정주
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809101].levelList[level=1].name
   limit: do 40 znaków
   EN: Fairy Wine
   PL: Wróżkowe Wino
189. [Umiejętność wroga [809101] (ulepszenie 1) — opis] [WhenUse] 상대의 고양을 수치만큼 취기로 변환
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Convert opponent's Morale Boost into Tipsy
   PL: [WhenUse] Zamienia Podniesienie Morale przeciwnika w Upojenie o tej samej wartości
190. [Umiejętność wroga [809201] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809201].levelList[level=1].name
   limit: do 40 znaków
   EN: Skim Wounds
   PL: Przejechanie po ranach
191. [Umiejętność wroga [809201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 마비 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, inflict 1 Paralyze
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, nakłada: Paraliż 1
192. [Umiejętność wroga [809201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +3)
193. [Umiejętność wroga [809201] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2 이상이면 출혈 5 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809201].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 2+ Bleed Count, inflict 5 Bleed
   PL: [OnSucceedAttack] Jeśli licznik Krwawienia celu wynosi co najmniej 2, nakłada: Krwawienie 5.
194. [Umiejętność wroga [809202] (ulepszenie 1) — nazwa] 옭아매인 상처
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809202].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangled Injury
   PL: Oplecione rany
195. [Umiejętność wroga [809202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, inflict 1 Bind next turn
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, nakłada na następną turę: Spętanie 1
196. [Umiejętność wroga [809202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3
197. [Umiejętność wroga [809203] (ulepszenie 1) — nazwa] 묻어오는 살점
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809203].levelList[level=1].name
   limit: do 40 znaków
   EN: Smeared Flesh
   PL: Przylepione strzępy ciała
198. [Umiejętność wroga [809203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Umiejętność wroga [809203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 체력 20 회복
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, heal 20 HP
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, odzyskuje 20 pkt HP
200. [Umiejętność wroga [809203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2 이상이면 출혈 5 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Umiejętność wroga [809204] (ulepszenie 1) — nazwa] 드리우는 그늘
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809204].levelList[level=1].name
   limit: do 40 znaków
   EN: Casting Shade
   PL: Rzucany cień
202. [Umiejętność wroga [809204] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 거대 클로버 생성\n[DefeatDuel] 거대 클로버의 체력이 70%인 상태로 생성됨.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Spawn a Giant Clover next turn\n[DefeatDuel] The Giant Clover spawns with 70% HP
   PL: [WhenUse] W następnej turze powstaje Wielka Koniczyna\n[DefeatDuel] Wielka Koniczyna powstaje z 70% HP.
203. [Umiejętność wroga [809204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 전부 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove all Bleed Count
   PL: [OnSucceedAttack] Zużywa cały licznik Krwawienia
204. [Umiejętność wroga [809205] (ulepszenie 1) — nazwa] 소화
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809205].levelList[level=1].name
   limit: do 40 znaków
   EN: Churning
   PL: Trawienie
205. [Umiejętność wroga [809205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈당 자신의 전체 체력의 1%만큼 회복\n출혈 횟수 전부 소모
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 1% of Max HP per target's Bleed\nRemove all Bleed Count
   PL: [OnSucceedAttack] Odzyskuje 1% maks. HP za każdy punkt Krwawienia celu\nZużywa cały licznik Krwawienia
206. [Umiejętność wroga [809401] (ulepszenie 1) — nazwa] 발아
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809401].levelList[level=1].name
   limit: do 40 znaków
   EN: Sprout
   PL: Kiełkowanie
207. [Umiejętność wroga [809402] (ulepszenie 1) — nazwa] 황금 과실
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809402].levelList[level=1].name
   limit: do 40 znaków
   EN: Golden Fruit
   PL: Złoty owoc
208. [Umiejętność wroga [809402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [DefeatDuel] 자신에게 피해 20
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Take 20 damage
   PL: [DefeatDuel] Otrzymuje 20 pkt obrażeń
209. [Umiejętność wroga [809402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [DefeatDuel] 황금빛 1 잃음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 1 Golden Sheen
   PL: [DefeatDuel] Traci: Złoty Blask 1
210. [Umiejętność wroga [809403] (ulepszenie 1) — nazwa] 단단한 황금
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809403].levelList[level=1].name
   limit: do 40 znaków
   EN: Solid Gold
   PL: Twarde złoto
211. [Umiejętność wroga [809501] (ulepszenie 1) — nazwa] 영양분 흡수
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809501].levelList[level=1].name
   limit: do 40 znaków
   EN: Absorb Nutrients
   PL: Wchłanianie składników
212. [Umiejętność wroga [809501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 3 회복
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core heals 3 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 3 pkt HP
213. [Umiejętność wroga [809502] (ulepszenie 1) — nazwa] 허물어지는 과육
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809502].levelList[level=1].name
   limit: do 40 znaków
   EN: Deteriorating Flesh
   PL: Rozpadający się miąższ
214. [Umiejętność wroga [809502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: licznik Krwawienia +3
215. [Umiejętność wroga [809502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 2
216. [Umiejętność wroga [809503] (ulepszenie 1) — nazwa] 포획
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809503].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangle
   PL: Pochwycenie
217. [Umiejętność wroga [809503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 10 회복
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core heals 10 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 10 pkt HP
218. [Umiejętność wroga [809503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [809601] (ulepszenie 1) — nazwa] 들이받기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809601].levelList[level=1].name
   limit: do 40 znaków
   EN: Ram
   PL: Taranowanie
220. [Umiejętność wroga [809601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 3
221. [Umiejętność wroga [809601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 220 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [809602] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809602].levelList[level=1].name
   limit: do 40 znaków
   EN: Pin Down
   PL: Przyszpilenie
223. [Umiejętność wroga [809602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie (licznik +3)
224. [Umiejętność wroga [809603] (ulepszenie 1) — nazwa] 돌진
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].name
   limit: do 40 znaków
   EN: Charge In
   PL: Szarża
225. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 2
226. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] Obrażenia przełamania równe 20% zadanych obrażeń
227. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [809603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [809604] (ulepszenie 1) — nazwa] 넘쳐흐르는 슬픔
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809604].levelList[level=1].name
   limit: do 40 znaków
   EN: Overflowing Sorrow
   PL: Przelewający się smutek
232. [Umiejętność wroga [809604] (ulepszenie 1) — opis] [DefeatDuel] 해소되지 않은 슬픔 1을 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 1 Unresolved Sorrow
   PL: [DefeatDuel] Zyskuje: Niewygasły Smutek 1
233. [Umiejętność wroga [809604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 15 감소
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 15 SP
   PL: [OnSucceedAttack] Poczytalność celu -15
234. [Umiejętność wroga [809604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 대상의 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Zadaje celowi obrażenia przełamania równe 50% zadanych obrażeń
235. [Umiejętność wroga [809605] (ulepszenie 1) — nazwa] 뜨거운 울음소리
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809605].levelList[level=1].name
   limit: do 40 znaków
   EN: Heated Cries
   PL: Gorący płacz
236. [Umiejętność wroga [809605] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 신속, 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Gain 1 Haste and 1 Attack Power Up next turn
   PL: [WinDuel] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Ataku 1
237. [Umiejętność wroga [809605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Wavering Emotions
   PL: [OnSucceedAttack] Nakłada: Wzburzone Emocje 1
238. [Umiejętność wroga [809605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
239. [Umiejętność wroga [809606] (ulepszenie 1) — nazwa] 뜨거운 비명소리
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].name
   limit: do 40 znaków
   EN: Heated Screams
   PL: Gorący krzyk
240. [Umiejętność wroga [809606] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 신속, 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność wroga [809606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [809606] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 2
243. [Umiejętność wroga [809606] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [809606] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809606].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mirror4] Wróg / część: Enemies-mirror4
- plik gry: `Enemies-mirror4.json`

245. [[mirror4] Wróg / część [8175] — nazwa] 분노를 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8175].name
   limit: do 40 znaków
   EN: Wrath-drenched Rose
   PL: Róża Nasiąknięta Gniewem
246. [[mirror4] Wróg / część [8175] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8175].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
247. [[mirror4] Wróg / część [8176] — nazwa] 색욕을 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8176].name
   limit: do 40 znaków
   EN: Lust-drenched Rose
   PL: Róża Nasiąknięta Żądzą
248. [[mirror4] Wróg / część [8176] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8176].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [[mirror4] Wróg / część [8177] — nazwa] 나태를 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8177].name
   limit: do 40 znaków
   EN: Sloth-drenched Rose
   PL: Róża Nasiąknięta Lenistwem
250. [[mirror4] Wróg / część [8177] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8177].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [[mirror4] Wróg / część [8178] — nazwa] 탐식을 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8178].name
   limit: do 40 znaków
   EN: Gluttony-drenched Rose
   PL: Róża Nasiąknięta Obżarstwem
252. [[mirror4] Wróg / część [8178] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8178].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [[mirror4] Wróg / część [8179] — nazwa] 우울을 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8179].name
   limit: do 40 znaków
   EN: Gloom-drenched Rose
   PL: Róża Nasiąknięta Przygnębieniem
254. [[mirror4] Wróg / część [8179] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8179].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [[mirror4] Wróg / część [8180] — nazwa] 오만을 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8180].name
   limit: do 40 znaków
   EN: Pride-drenched Rose
   PL: Róża Nasiąknięta Pychą
256. [[mirror4] Wróg / część [8180] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8180].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [[mirror4] Wróg / część [8181] — nazwa] 질투를 머금은 장미
   źródło: Enemies-mirror4.json :: dataList[id=8181].name
   limit: do 40 znaków
   EN: Envy-drenched Rose
   PL: Róża Nasiąknięta Zazdrością
258. [[mirror4] Wróg / część [8181] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8181].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [[mirror4] Wróg / część [8182] — nazwa] 개화 E.G.O::마름
   źródło: Enemies-mirror4.json :: dataList[id=8182].name
   limit: do 40 znaków
   EN: Effloresced E.G.O::Farmwatch
   PL: Rozkwitłe E.G.O::Rządca
260. [[mirror4] Wróg / część [8182] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8182].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [[mirror4] Wróg / część [8183] — nazwa] 욕망의 나무
   źródło: Enemies-mirror4.json :: dataList[id=8183].name
   limit: do 40 znaków
   EN: Tree of Desires
   PL: Drzewo Pragnień
262. [[mirror4] Wróg / część [8183] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8183].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [[mirror4] Wróg / część [8184] — nazwa] 흡수하는 나무
   źródło: Enemies-mirror4.json :: dataList[id=8184].name
   limit: do 40 znaków
   EN: Absorbing Tree
   PL: Chłonące Drzewo
264. [[mirror4] Wróg / część [8184] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8184].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [[mirror4] Wróg / część [8197] — nazwa] 홍염나방
   źródło: Enemies-mirror4.json :: dataList[id=8197].name
   limit: do 40 znaków
   EN: Ardor Blossom Moth
   PL: Ćma Płomiennego Kwiatu
266. [[mirror4] Wróg / część [8197] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8197].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [[mirror4] Wróg / część [8198] — nazwa] 머금은 목화
   źródło: Enemies-mirror4.json :: dataList[id=8198].name
   limit: do 40 znaków
   EN: Drenched Gossypium
   PL: Nasiąknięta Bawełna
268. [[mirror4] Wróg / część [8198] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8198].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [[mirror4] Wróg / część [8199] — nazwa] 경멸의 나선
   źródło: Enemies-mirror4.json :: dataList[id=8199].name
   limit: do 40 znaków
   EN: Spiral of Contempt
   PL: Spirala Pogardy
270. [[mirror4] Wróg / część [8199] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8199].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [[mirror4] Wróg / część [8200] — nazwa] 손아귀
   źródło: Enemies-mirror4.json :: dataList[id=8200].name
   limit: do 40 znaków
   EN: Grasp
   PL: Uchwyt
272. [[mirror4] Wróg / część [8200] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8200].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [[mirror4] Wróg / część [8201] — nazwa] 장미 표지판
   źródło: Enemies-mirror4.json :: dataList[id=8201].name
   limit: do 40 znaków
   EN: Sign of Roses
   PL: Znak Róż
274. [[mirror4] Wróg / część [8201] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8201].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [[mirror4] Wróg / część [8118] — nazwa] 증기 운반 기계
   źródło: Enemies-mirror4.json :: dataList[id=8118].name
   limit: do 40 znaków
   EN: Steam Transport Machine
   PL: Parowa Maszyna Transportowa
276. [[mirror4] Wróg / część [8118] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8118].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [[mirror4] Wróg / część [8119] — nazwa] 길 잃은 승객
   źródło: Enemies-mirror4.json :: dataList[id=8119].name
   limit: do 40 znaków
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer
278. [[mirror4] Wróg / część [8119] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8119].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [[mirror4] Wróg / część [8120] — nazwa] 피가 흐르는 차원
   źródło: Enemies-mirror4.json :: dataList[id=8120].name
   limit: do 40 znaków
   EN: Hemorrhaging Dimension
   PL: Krwawiący Wymiar
280. [[mirror4] Wróg / część [8120] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8120].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [[mirror4] Wróg / część [8121] — nazwa] 독이 들끓는 차원
   źródło: Enemies-mirror4.json :: dataList[id=8121].name
   limit: do 40 znaków
   EN: Poisonous Dimension
   PL: Wymiar Wrzącej Trucizny
282. [[mirror4] Wróg / część [8121] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8121].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [[mirror4] Wróg / część [8122] — nazwa] 끊임없이 진동하는 차원
   źródło: Enemies-mirror4.json :: dataList[id=8122].name
   limit: do 40 znaków
   EN: Tremoring Dimension
   PL: Nieustannie Drżący Wymiar
284. [[mirror4] Wróg / część [8122] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8122].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [[mirror4] Wróg / część [8123] — nazwa] 전류를 뿜어내는 차원
   źródło: Enemies-mirror4.json :: dataList[id=8123].name
   limit: do 40 znaków
   EN: Electrifying Dimension
   PL: Wymiar Tryskający Prądem
286. [[mirror4] Wróg / część [8123] — opis] 본체
   źródło: Enemies-mirror4.json :: dataList[id=8123].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mirror6] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror6
- grupa rozdziału/trybu: `mirror6` · plik: `Skills_Abnormality_Mirror6.json`

287. [Umiejętność wroga [123901] (ulepszenie 1) — nazwa] 끝나지 않는 축제
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=123901].levelList[level=1].name
   limit: do 40 znaków
   EN: The Infinite Parade
   PL: Niekończący się festyn
288. [Umiejętność wroga [123901] (ulepszenie 1) — opis] [CantDuel]\n대상이 수비 스킬을 사용했으면 피해를 받지 않음\n[WhenUse] 다음 턴에 곤돌라 1개를 생성
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=123901].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\nIf the target used a Defense Skill, the target does not take damage\n[WhenUse] Generate 1 Gondola next turn
   PL: [CantDuel]\nJeśli cel używa umiejętności obronnej, nie otrzymuje obrażeń\n[WhenUse] W następnej turze powstaje 1 gondola
289. [Umiejętność wroga [123902] (ulepszenie 1) — nazwa] 영원한 축제
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=123902].levelList[level=1].name
   limit: do 40 znaków
   EN: The Eternal Festival
   PL: Wieczny festyn
290. [Umiejętność wroga [123902] (ulepszenie 1) — opis] [CantDuel]\n대상이 수비 스킬을 사용했으면 피해를 받지 않음\n[WhenUse] 다음 턴에 곤돌라 4개를 생성
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=123902].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\nIf the target used a Defense Skill, the target does not take damage\n[WhenUse] Generate 4 Gondola next turn
   PL: [CantDuel]\nJeśli cel używa umiejętności obronnej, nie otrzymuje obrażeń\n[WhenUse] W następnej turze powstają 4 gondole
291. [Umiejętność wroga [124001] (ulepszenie 1) — nazwa] 타는 갈증
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124001].levelList[level=1].name
   limit: do 40 znaków
   EN: Burning Thirst
   PL: Palące pragnienie
292. [Umiejętność wroga [124001] (ulepszenie 1) — opis] 자신이 소모한 [BloodDinner] 100당 최종 위력 +1 (최대 5)\n[WhenUse] 대상의 [Laceration] 5당 기본 위력 +1 (최대 3)\n[WhenUse] [BloodDinner]을 최대 30 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻음\n[DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124001].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [WhenUse], [Laceration], [RegainedStrength], [DefeatDuel]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every 100 [BloodDinner] this unit consumed (max 5)\n[WhenUse] Base Power +1 for every 5 [Laceration] on the target (max 3)\n[WhenUse] Consume up to 30 [BloodDinner]: gain 1 [RegainedStrength] for every 10 [BloodDinner] consumed\n[DefeatDuel] Lose 3 SP
   PL: Za każde 100 pkt efektu [BloodDinner] zużytego przez siebie: moc końcowa +1 (maks. 5)\n[WhenUse] Za każde 5 pkt efektu [Laceration] celu: moc bazowa +1 (maks. 3)\n[WhenUse] Zużywa do 30: [BloodDinner]; za każde 10: [RegainedStrength] 1\n[DefeatDuel] Poczytalność -3
293. [Umiejętność wroga [124001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +2)
294. [Umiejętność wroga [124001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
295. [Umiejętność wroga [124002] (ulepszenie 1) — nazwa] 꿰뚫려라
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124002].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Impaled
   PL: Daj się przebić
296. [Umiejętność wroga [124002] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 40 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 3 회복\n\n[DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124002].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [RegainedStrength], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume up to 40 [BloodDinner]: gain 1 [RegainedStrength] and heal 3 SP for every 10 [BloodDinner] consumed\n\n[DefeatDuel] Lose 3 SP
   PL: [WhenUse] Zużywa do 40: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +3 pkt Poczytalności\n\n[DefeatDuel] Poczytalność -3
297. [Umiejętność wroga [124002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력의 20%만큼 색욕 피해를 줌
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Lust damage equal to 20% of the target's max HP
   PL: [OnSucceedAttack] Zadaje obrażenia od Żądzy równe 20% maks. HP celu
298. [Umiejętność wroga [124002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력의 20%만큼 색욕 피해를 줌
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [124003] (ulepszenie 1) — nazwa] 돈키호테류 경혈 2식 - 말뚝
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].name
   limit: do 50 znaków
   EN: Don Quixote Hardblood Arts 2 - Stake
   PL: Twarda Krew Don Quixote, forma 2 - Pal
300. [Umiejętność wroga [124003] (ulepszenie 1) — opis] [Laceration]이 가장 많이 부여된 대상 공격\n자신이 소모한 [BloodDinner] 100당 최종 위력 +1 (최대 5)\n[WhenUse] 대상의 [Laceration] 5당 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast; [WhenUse] = [사용시] / [On Use]
   EN: Attacks the target with the most [Laceration]\nFinal Power +1 for every 100 [BloodDinner] this unit consumed (max 5)\n[WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)
   PL: Atakuje cel z najwyższym efektem [Laceration]\nZa każde 100 pkt efektu [BloodDinner] zużytego przez siebie: moc końcowa +1 (maks. 5)\n[WhenUse] Za każde 5 pkt efektu [Laceration] celu: moc monety +1 (maks. 2)
301. [Umiejętność wroga [124003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +2)
302. [Umiejętność wroga [124003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
303. [Umiejętność wroga [124003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
304. [Umiejętność wroga [124003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [124003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] (대상의 [Laceration] 위력 X 횟수)만큼 색욕 피해를 줌
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal Lust damage equal to ([Laceration] Potency x Count)
   PL: [OnSucceedAttack] Zadaje obrażenia od Żądzy równe (moc efektu [Laceration] celu X licznik)
306. [Umiejętność wroga [124004] (ulepszenie 1) — nazwa] 경혈식 쐐기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Wedge
   PL: Klin Twardej Krwi
307. [Umiejętność wroga [124004] (ulepszenie 1) — opis] 자신이 소모한 [BloodDinner] 100당 최종 위력 +1 (최대 5)\n[StartBattle] 자신의 [RegainedStrength] 3당 가중치 +1 (최대 2)\n[EndSkill] [RegainedStrength] 3 소모\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [StartBattle], [RegainedStrength], [EndSkill], [DefeatDuel]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [StartBattle] = [전투 시작시] / [Combat Start]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [EndSkill] = [공격 종료시] / [Attack End]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every 100 [BloodDinner] this unit consumed (max 5)\n[StartBattle] Atk Weight +1 for every 3 [RegainedStrength] on self (max 2)\n[EndSkill] Consume 3 [RegainedStrength]\n[DefeatDuel] Deal -80% final damage
   PL: Za każde 100 pkt efektu [BloodDinner] zużytego przez siebie: moc końcowa +1 (maks. 5)\n[StartBattle] Za każde 3 pkt efektu [RegainedStrength] na sobie: waga ataku +1 (maks. 2)\n[EndSkill] Zużywa: [RegainedStrength] 3\n[DefeatDuel] Końcowe obrażenia -80%
308. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
309. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +3)
310. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 1, efekt 3 — opis] [WinDuelAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Burst]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Burst] = 파열 / Rupture
   EN: [WinDuelAttack] Inflict 3 [Burst]
   PL: [WinDuelAttack] Nakłada: [Burst] 3
311. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 1, efekt 4 — opis] [DefeatDuelAttack] [RegainedStrength] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuelAttack], [RegainedStrength]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [DefeatDuelAttack] Consume 1 [RegainedStrength]
   PL: [DefeatDuelAttack] Zużywa: [RegainedStrength] 1
312. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
314. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 2, efekt 3 — opis] [WinDuelAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [124004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [124005] (ulepszenie 1) — nazwa] 피의 욕망
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].name
   limit: do 40 znaków
   EN: Desire for Blood
   PL: Żądza krwi
317. [Umiejętność wroga [124005] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 40 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 5 회복\n[WhenUse] [RegainedStrength] 5당 부여하는 [Laceration] 횟수 1증가 (최대 2)\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [RegainedStrength], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume up to 40 [BloodDinner]: gain 1 [RegainedStrength] and heal 5 SP for every 10 [BloodDinner] consumed\n[WhenUse] Inflict +1 more [Laceration] Count for every 5 [RegainedStrength] (max 2)\n[DefeatDuel] Deal -80% final damage
   PL: [WhenUse] Zużywa do 40: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +5 pkt Poczytalności\n[WhenUse] Za każde 5 pkt efektu [RegainedStrength]: nakładany [Laceration] licznik +1 (maks. 2)\n[DefeatDuel] Końcowe obrażenia -80%
318. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
320. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [124005] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124005].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
326. [Umiejętność wroga [124006] (ulepszenie 1) — nazwa] 혈찬의 시간
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124006].levelList[level=1].name
   limit: do 40 znaków
   EN: Moment of Bloodfeast
   PL: Pora krwawej uczty
327. [Umiejętność wroga [124006] (ulepszenie 1) — opis] [CantIdentify]\n[WhenUse] [BloodDinner]을 최대 300 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 3 회복\n[WhenUse] [BloodDinner]을 소모했으면 정신력 30 회복\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124006].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [BloodDinner], [RegainedStrength], [DefeatDuel]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CantIdentify]\n[WhenUse] Consume up to 300 [BloodDinner]: gain 1 [RegainedStrength] and heal 3 SP for every 10 [BloodDinner] consumed\n[WhenUse] If this unit consumed [BloodDinner], heal 30 SP\n[DefeatDuel] Deal -80% final damage
   PL: [CantIdentify]\n[WhenUse] Zużywa do 300: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +3 pkt Poczytalności\n[WhenUse] Jeśli zużywa efekt [BloodDinner], odzyskuje 30 pkt Poczytalności\n[DefeatDuel] Końcowe obrażenia -80%
328. [Umiejętność wroga [124006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [124007] (ulepszenie 1) — nazwa] 돈키호테류 경혈 4식 - 도려내기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 4 - Sundering
   PL: Twarda Krew Don Quixote, forma 4 - Wycięcie
330. [Umiejętność wroga [124007] (ulepszenie 1) — opis] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[WhenUse] [BloodDinner]을 최대 100 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 15 회복\n[WhenUse] 자신의 [BloodDinner_Accumulation] 수치 30당 합 위력 +1 (최대 15)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음.\n[EndSkill] 증가한 합 위력만큼 이번 턴과 다음 턴에 [AttackDown], [DefenseDown]를 얻음. (최대 15)\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [RegainedStrength], [BloodDinner_Accumulation], [DefeatDuel], [EndSkill], [AttackDown], [DefenseDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [BloodDinner_Accumulation] = 누적 소모 혈찬 / Bloodfeast Consumed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Cannot be Staggered until he uses this Skill.\n[WhenUse] Consume up to 100 [BloodDinner]: gain 1 [RegainedStrength] and heal 15 SP for every 10 [BloodDinner] consumed\n[WhenUse] Clash Power +1 for every 30 [BloodDinner_Accumulation] by this unit (max 15)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target.\n[EndSkill] For this turn and next turn, gain [AttackDown] and [DefenseDown] equal to the Clash Power gained with this Skill. (max 15)\n[DefeatDuel] Deal -80% final damage
   PL: Do użycia tej umiejętności nie wpada w stan przełamania.\n[WhenUse] Zużywa do 100: [BloodDinner]; za każde 10: [RegainedStrength] 1 i +15 pkt Poczytalności\n[WhenUse] Za każde 30 pkt efektu [BloodDinner_Accumulation] na sobie: siła starcia +1 (maks. 15)\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu.\n[EndSkill] W tej i następnej turze zyskuje: [AttackDown], [DefenseDown] o wartości dodatkowej siły starcia. (maks. 15)\n[DefeatDuel] Końcowe obrażenia -80%
331. [Umiejętność wroga [124007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność wroga [124007] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8
333. [Umiejętność wroga [124007] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [RegainedStrength] 2 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RegainedStrength]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: [OnSucceedAttack] Consume 2 [RegainedStrength]
   PL: [OnSucceedAttack] Zużywa: [RegainedStrength] 2
334. [Umiejętność wroga [124008] (ulepszenie 1) — nazwa] 돈키호테류 경혈 14식 망토
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124008].levelList[level=1].name
   limit: do 60 znaków
   EN: Don Quixote Hardblood Arts 14: Mantle
   PL: Twarda Krew Don Quixote, forma 14 - Płaszcz
335. [Umiejętność wroga [124008] (ulepszenie 1) — opis] 자신이 소모한 [BloodDinner] 100당 기본 위력 +1 (최대 10)\n[DuelGuard]\n[WinDuel] 대상에게 [Laceration] 4, [Burst] 4 부여\n[DefeatDuel] [RegainedStrength] 2 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124008].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [DuelGuard], [WinDuel], [Laceration], [Burst], [DefeatDuel], [RegainedStrength]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [DuelGuard] = [합 가능 가드] / [Clashable Guard]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: Base Power +1 for every 100 [BloodDinner] this unit consumed (max 10)\n[DuelGuard]\n[WinDuel] Inflict 4 [Laceration] and [Burst]\n[DefeatDuel] Consume 2 [RegainedStrength]
   PL: Za każde 100 pkt efektu [BloodDinner] zużytego przez siebie: moc bazowa +1 (maks. 10)\n[DuelGuard]\n[WinDuel] Nakłada: [Laceration] 4, [Burst] 4\n[DefeatDuel] Zużywa: [RegainedStrength] 2
336. [Umiejętność wroga [124008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Umiejętność wroga [124009] (ulepszenie 1) — nazwa] 약하디 약하구나
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124009].levelList[level=1].name
   limit: do 40 znaków
   EN: Frail, So Frail
   PL: Słabi, jakże słabi
338. [Umiejętność wroga [124009] (ulepszenie 1) — opis] [DuelCounter]\n[RegainedStrength] 5당 기본 위력 +1\n대상의 [Laceration] 5당 코인 위력 +1 (최대 2)\n[DefeatDuel] 정신력 3 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124009].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [RegainedStrength], [Laceration], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\nBase Power +1 for every 5 [RegainedStrength]\nCoin Power +1 for every 5 [Laceration] on the target (max 2)\n[DefeatDuel] Lose 3 SP
   PL: [DuelCounter]\nZa każde 5 pkt efektu [RegainedStrength]: moc bazowa +1\nZa każde 5 pkt efektu [Laceration] celu: moc monety +1 (maks. 2)\n[DefeatDuel] Poczytalność -3
339. [Umiejętność wroga [124009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność wroga [124009] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124009].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Umiejętność wroga [124010] (ulepszenie 1) — nazwa] 블러디 메리 고 라운드
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].name
   limit: do 40 znaków
   EN: Bloody-Merry-Go-Round
   PL: Bloody-Merry-Go-Round
342. [Umiejętność wroga [124010] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 적에게 피해를 주지 않으며, 다음 턴에 굳어진 꿈을 생성함\n[WhenUse] [RegainedStrength] 5당 부여하는 [Laceration] 횟수 1증가 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [RegainedStrength], [Laceration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [Laceration] = 출혈 / Bleed
   EN: [CantDuel]\n[WhenUse] Does not deal any damage against enemies; generate Coagulated Dream units next turn\n[WhenUse] For every 5 [RegainedStrength], inflict +1 more [Laceration] Count (max 2)
   PL: [CantDuel]\n[WhenUse] Nie zadaje wrogom obrażeń; w następnej turze powstaje Skrzepły Sen\n[WhenUse] Za każde 5 pkt efektu [RegainedStrength]: nakładany [Laceration] licznik +1 (maks. 2)
343. [Umiejętność wroga [124010] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [124010] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [124010] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [124010] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124010].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [124011] (ulepszenie 1) — nazwa] 꿰어져라
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Impaled
   PL: Daj się nabić
348. [Umiejętność wroga [124011] (ulepszenie 1) — opis] [DefeatDuel] 정신력 3 감소\n[DefeatDuel] 최종 피해량 -50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 3 SP\n[DefeatDuel] Deal -50% final damage
   PL: [DefeatDuel] Poczytalność -3\n[DefeatDuel] Końcowe obrażenia -50%
349. [Umiejętność wroga [124011] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [124011] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 상태가 되고, 다음 턴에 [Penetration] 상태가 됨
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Penetration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Penetration] = 굳어가는 피 / Congealing Blood
   EN: [OnSucceedAttack] The target becomes staggered, then becomes [Penetration] next turn
   PL: [OnSucceedAttack] Wpada w stan przełamania, a w następnej turze przyjmuje stan [Penetration]
351. [Umiejętność wroga [124011] (ulepszenie 1) — moneta 2, efekt 3 — opis] [EndCoin] 대상의 [Laceration] 위력 25 감소. 해당 수치만큼 [Laceration]을 얻고, [BloodDinner] 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [Laceration], [BloodDinner]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [EndCoin] The target loses 25 [Laceration] Potency. Gain [Laceration] and increase [BloodDinner] equal to that value
   PL: [EndCoin] [Laceration] celu: moc -25. Zyskuje: [Laceration] o tej wartości, [BloodDinner] rośnie o nią
352. [Umiejętność wroga [124012] (ulepszenie 1) — nazwa] 돈키호테류 경혈 오의 - 구
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124012].levelList[level=1].name
   limit: do 70 znaków
   EN: Ascendant Don Quixote Hardblood Arts - The Sphere
   PL: Sekretna technika Twardej Krwi Don Quixote - Kula
353. [Umiejętność wroga [124012] (ulepszenie 1) — opis] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[BloodDinner_Common_Accumulation]만큼 피해량이 증가함.(최대 300%)\n[WhenUse] 정신력 30 회복\n[WhenUse] [RegainedStrength] 10당 합 위력 +1\n[EndSkill] [RegainedStrength] 모두 소모. 이번 턴과 다음 턴에 [Vulnerable] 5 얻음. 다음 턴에 [Binding] 2 얻음.\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124012].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner_Common_Accumulation], [WhenUse], [RegainedStrength], [EndSkill], [Vulnerable], [Binding], [DefeatDuel]
   znaczenie tagów: [BloodDinner_Common_Accumulation] = 공용 누적 소모 혈찬 / Bloodfeast Consumed (shared); [WhenUse] = [사용시] / [On Use]; [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile; [Binding] = 속박 / Bind; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Cannot be Staggered until he uses this Skill.\nDeal more damage equal to [BloodDinner_Common_Accumulation]. (max 300%)\n[WhenUse] Heal 30 SP\n[WhenUse] Clash Power +1 for every 10 [RegainedStrength]\n[EndSkill] Consume all [RegainedStrength]. Gain 5 [Vulnerable] this turn and next turn. Gain 2 [Binding] next turn.\n[DefeatDuel] Deal -80% final damage
   PL: Do użycia tej umiejętności nie wpada w stan przełamania.\nObrażenia rosną o wartość efektu [BloodDinner_Common_Accumulation].(maks. 300%)\n[WhenUse] Odzyskuje 30 pkt Poczytalności\n[WhenUse] Za każde 10 pkt efektu [RegainedStrength]: siła starcia +1\n[EndSkill] Zużywa całość: [RegainedStrength]. W tej i następnej turze zyskuje: [Vulnerable] 5. Na następną turę zyskuje: [Binding] 2.\n[DefeatDuel] Końcowe obrażenia -80%
354. [Umiejętność wroga [124012] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124012].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [124012] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124012].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [117501] (ulepszenie 1) — nazwa] 집요한 상처내기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].name
   limit: do 40 znaków
   EN: Tenacious Wound
   PL: Uporczywe ranienie
357. [Umiejętność wroga [117501] (ulepszenie 1) — opis] 대상의 [Laceration] 위력이 6 이상이면, 코인 위력 +1, 이 스킬에서 부여하는 [Laceration] 위력과 횟수의 값 +1
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 6+ [Laceration] Potency, gain Coin Power +1 and gain +1 to [Laceration] Potency and Count inflicted by this Skill
   PL: Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1, a nakładany tą umiejętnością [Laceration]: moc i licznik +1
358. [Umiejętność wroga [117501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [117501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [117501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Umiejętność wroga [117501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [117502] (ulepszenie 1) — nazwa] 상처내기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117502].levelList[level=1].name
   limit: do 40 znaków
   EN: Wound
   PL: Zranienie
363. [Umiejętność wroga [117502] (ulepszenie 1) — opis] 대상의 [Laceration] 위력이 6 이상이면, 코인 위력 +1, 이 스킬에서 부여하는 [Laceration] 위력과 횟수의 값 +1
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117502].levelList[level=1].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [117502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [117502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [117503] (ulepszenie 1) — nazwa] 죄어오는 가시덩굴
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117503].levelList[level=1].name
   limit: do 40 znaków
   EN: Brambles that Constrict
   PL: Zaciskające się ciernie
367. [Umiejętność wroga [117503] (ulepszenie 1) — opis] 대상의 [Laceration] 위력이 6 이상이면, 이 스킬에서 부여하는 [Laceration] 위력의 값 +1\n대상의 ([Laceration] 위력 + [Laceration] 횟수)가 15이상이면, 공격 가중치 +2
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117503].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 6+ [Laceration] Potency, this Skill inflicts +1 more [Laceration] Potency\nIf target has 15+ ([Laceration] + [Laceration] Count), gain +2 Atk Weight
   PL: Jeśli [Laceration] celu wynosi co najmniej 6: nakładany tą umiejętnością [Laceration]: moc +1\nJeśli moc + licznik efektu [Laceration] celu to co najmniej 15: waga ataku +2
368. [Umiejętność wroga [117503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [117503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [117503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3 (licznik +2)
371. [Umiejętność wroga [117511] (ulepszenie 1) — nazwa] 목마른 꽃잎
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117511].levelList[level=1].name
   limit: do 40 znaków
   EN: Polydipsic Petals
   PL: Spragnione płatki
372. [Umiejętność wroga [117511] (ulepszenie 1) — opis] [Laceration] 위력과 횟수의 합이 가장 높은 대상에게 시전\n[WhenUse] 대상의 [Laceration] 위력이 6 당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117511].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: Attacks the target with the highest sum of [Laceration] Potency + Count\n[WhenUse] Coin Power +1 for every 6 [Laceration] Potency on target (max 2)
   PL: Celuje w cel z najwyższą sumą mocy i licznika [Laceration]\n[WhenUse] Za każde 6 pkt mocy [Laceration] celu: moc monety +1 (maks. 2)
373. [Umiejętność wroga [117511] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [ScarletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117511].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Inflict 2 [ScarletTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [ScarletTakeDamageUp] 2
374. [Umiejętność wroga [117511] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117511].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on the target once (reduce [Laceration] Count by 1)
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz; licznik -1)
375. [Umiejętność wroga [117512] (ulepszenie 1) — nazwa] 폭발하는 꽃잎
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117512].levelList[level=1].name
   limit: do 40 znaków
   EN: Bursting Petals
   PL: Wybuchające płatki
376. [Umiejętność wroga [117512] (ulepszenie 1) — opis] [Laceration] 위력과 횟수의 합이 가장 높은 대상에게 시전\n[WhenUse] 대상의 [Laceration] 위력이 6 당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117512].levelList[level=1].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność wroga [117512] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [ScarletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117512].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [117512] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 모두 발동 ([Laceration] 횟수 모두 감소)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117512].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate all [Laceration] on the target (completely reduce [Laceration] Count)
   PL: [OnSucceedAttack] Wywołuje w całości efekt [Laceration] celu (zużywa cały licznik)
379. [Umiejętność wroga [117513] (ulepszenie 1) — nazwa] 가시 폭풍
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117513].levelList[level=1].name
   limit: do 40 znaków
   EN: Storm of Spikes
   PL: Burza kolców
380. [Umiejętność wroga [117513] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력이 6 이상이면, 최종 위력 +2
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117513].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration] Potency, Final Power +2
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc końcowa +2
381. [Umiejętność wroga [117513] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1회 감소)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117513].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on the target once (reduce [Laceration] Count by 1)
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz; licznik -1)
382. [Umiejętność wroga [117514] (ulepszenie 1) — nazwa] 목마른 가시
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].name
   limit: do 40 znaków
   EN: Polydipsic Thorn
   PL: Spragniony cierń
383. [Umiejętność wroga [117514] (ulepszenie 1) — opis] [StartBattle] [AttackDmgUp] 3, [Vulnerable] 2 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: [StartBattle] Gain 3 [AttackDmgUp] and 2 [Vulnerable]
   PL: [StartBattle] Zyskuje: [AttackDmgUp] 3, [Vulnerable] 2
384. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
387. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Umiejętność wroga [117514] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117514].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Umiejętność wroga [117515] (ulepszenie 1) — nazwa] 멈추지 않는 피
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].name
   limit: do 40 znaków
   EN: Endless Spring of Blood
   PL: Niekończąca się krew
394. [Umiejętność wroga [117515] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 이 스킬과 합을 하는 대상은 합을 진행하는 동안 [Laceration] 횟수가 감소하지 않음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[WhenUse] Targets that clash against this Skill do not lose [Laceration] Count while clashing
   PL: [DuelCounter]\n[WhenUse] Cel w starciu z tą umiejętnością nie traci licznika [Laceration] podczas starcia
395. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]을 1회 발동시키고, 해당 [Laceration] 피해로 생성된 [BloodDinner]을 즉시 소모함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [BloodDinner]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: [OnSucceedAttack] Activate [Laceration] on the target once, and immediately consume [BloodDinner] generated by the [Laceration] damage
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz) i natychmiast zużywa [BloodDinner] powstałą z tych obrażeń
397. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]을 1회 발동시키고, 해당 [Laceration] 피해로 생성된 [BloodDinner]을 즉시 소모함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność wroga [117515] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]을 1회 발동시키고, 해당 [Laceration] 피해로 생성된 [BloodDinner]을 즉시 소모함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117515].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
401. [Umiejętność wroga [117516] (ulepszenie 1) — nazwa] 양분 탐닉
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117516].levelList[level=1].name
   limit: do 40 znaków
   EN: Nutrient Craving
   PL: Łaknienie pożywki
402. [Umiejętność wroga [117516] (ulepszenie 1) — opis] [BloodDinner]이 100 이상이면 사용\n[EndBattle] [BloodDinner]을 최대 100 소모하여 아래 효과 적용\n- 소모한 [BloodDinner]만큼 본체와 몸통 부위 체력 회복\n- 소모한 [BloodDinner] 20 당 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117516].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [EndBattle], [AttackUp]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [EndBattle] = [턴 종료 시] / [Turn End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Activates at 100+ [BloodDinner]\n[EndBattle] Consume up to 100 [BloodDinner] to activate the following effects:\n- Heal the Core and the Body Parts' HP by [BloodDinner] consumed\n- Gain 1 [AttackUp] next turn for every 20 [BloodDinner] consumed
   PL: Używa, gdy [BloodDinner] wynosi co najmniej 100\n[EndBattle] Zużywa do 100: [BloodDinner], by:\n- Korpus i część Tułów odzyskały tyle HP, ile wyniosło zużycie\n- Za każde 20 zużyte pkt zyskać na następną turę: [AttackUp] 1
403. [Umiejętność wroga [117517] (ulepszenie 1) — nazwa] 갈망하는 가시덩굴
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117517].levelList[level=1].name
   limit: do 40 znaków
   EN: Brambles that Yearn
   PL: Spragnione ciernie
404. [Umiejętność wroga [117517] (ulepszenie 1) — opis] [WhenUse] [BloodDinner]을 최대 100 소모하여 아래 효과 적용\n- 소모한 [BloodDinner]만큼 본체와 몸통 부위 체력 회복\n- 소모한 [BloodDinner] 20 당 이 스킬의 최종 위력 +1\n[EndSkill] 이 스킬로 소모한 [BloodDinner]이 30 미만이면, 다음 턴에 [Vulnerable] 2 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=117517].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [EndSkill], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] Consume up to 100 [BloodDinner] to activate the following effects:\n- Heal the Core and the Body Parts' HP by [BloodDinner] consumed\n- This Skill gains Final Power +1 for every 20 [BloodDinner] consumed\n[EndSkill] If this Skill consumed less than 30 [BloodDinner], gain 2 [Vulnerable] next turn
   PL: [WhenUse] Zużywa do 100: [BloodDinner], by:\n- Korpus i część Tułów odzyskały tyle HP, ile wyniosło zużycie\n- Za każde 20 zużyte pkt: moc końcowa tej umiejętności +1\n[EndSkill] Jeśli ta umiejętność zużyła [BloodDinner] w liczbie poniżej 30, zyskuje na następną turę: [Vulnerable] 2
405. [Umiejętność wroga [118308] (ulepszenie 1) — nazwa] 답하라, 가보옥
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].name
   limit: do 40 znaków
   EN: Answer Me, Jia Baoyu
   PL: Odpowiedz, Jia Baoyu
406. [Umiejętność wroga [118308] (ulepszenie 1) — opis] [CantChangeTarget]\n편성 순서가 가장 빠른 대상 우선 공격\n[WinDuel] [Burst] 횟수 4 증가\n[DefeatDuel] 대상의 편성 순서가 가장 빠르면, [Teaching] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WinDuel], [Burst], [DefeatDuel], [Teaching]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]; [Teaching] = 문답 / Dialogues
   EN: [CantChangeTarget]\nPrioritizes the target with the earliest Deployment order\n[WinDuel] Inflict +4 [Burst] Count\n[DefeatDuel] If the target has the earliest Deployment order, inflict 1 [Teaching]
   PL: [CantChangeTarget]\nAtakuje najpierw cel najwcześniej w składzie\n[WinDuel] Nakłada: [Burst] (licznik +4)\n[DefeatDuel] Jeśli cel jest najwcześniej w składzie, nakłada: [Teaching] 1
407. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 2
409. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność wroga [118308] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118308].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność wroga [118309] (ulepszenie 1) — nazwa] 천강성 - 격(格)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].name
   limit: do 40 znaków
   EN: Tiangang Star - Form (格)
   PL: Gwiazda Tiangang - Forma
416. [Umiejętność wroga [118309] (ulepszenie 1) — opis] 편성 순서가 가장 빠른 대상 우선 공격\n대상의 [Teaching]당, 코인 위력 -2\n[DefeatDuel] 이 공격으로 흐트러짐 상태가 되지 않음. 이번 전투동안 [DefenseDown] 24 얻음\n[DefeatDuel] 피해량이 50%만큼 감소함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Teaching], [DefeatDuel], [DefenseDown]
   znaczenie tagów: [Teaching] = 문답 / Dialogues; [DefeatDuel] = [합 패배] / [Clash Lose]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Prioritizes the target with the earliest Deployment order\nCoin Power -2 for every [Teaching] on target\n[DefeatDuel] Cannot Stagger with this attack. Gain 24 [DefenseDown] for this Encounter\n[DefeatDuel] Deal -50% damage
   PL: Atakuje najpierw cel najwcześniej w składzie\nMoc monety -2 za każdy punkt efektu [Teaching] celu\n[DefeatDuel] Ten atak nie przełamuje. Na tę walkę zyskuje: [DefenseDown] 24\n[DefeatDuel] Obrażenia -50%
417. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
419. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 408 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność wroga [118309] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 ([Burst] 위력 + [Burst] 횟수 + 보유한 주살 종류)당 피해량 +5% (최대 100%)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Deal +5% damage for every ([Burst] Potency on target + [Burst] Count on target + number of Deathrite types on target) (max 100%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia +5% za każdy punkt sumy mocy i licznika [Burst] oraz rodzajów Wyroku na celu (maks. 100%)
425. [Umiejętność wroga [118701] (ulepszenie 1) — nazwa] 보옥요람[寶玉搖籃]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118701].levelList[level=1].name
   limit: do 50 znaków
   EN: Precious Jade's Cradle [寶玉搖籃]
   PL: Kołyska Drogocennego Jadeitu
426. [Umiejętność wroga [118701] (ulepszenie 1) — opis] [CantChangeTarget]\n편성 순서가 가장 빠른 대상 우선 공격\n대상이 편성 순서가 빠른 대상이면 피해량이 0으로 고정됨\n[EndSkill] 대상이 편성 순서가 빠른 대상이면, 흐트러짐 상태로 만들고 다음 턴에 [ExpensiveJade]으로 만듦. 이후 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118701].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [EndSkill], [ExpensiveJade]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndSkill] = [공격 종료시] / [Attack End]; [ExpensiveJade] = 보옥요람 / Precious Jade's Cradle
   EN: [CantChangeTarget]\nPrioritizes the target with the earliest Deployment order\nWhen this Skill targets the target with the earliest Deployment order, deal 0 damage\n[EndSkill] When this Skill targets the unit with the earliest Deployment order, Stagger them, then turn them into [ExpensiveJade] next turn; then, end the turn
   PL: [CantChangeTarget]\nAtakuje najpierw cel najwcześniej w składzie\nJeśli cel jest najwcześniej w składzie, obrażenia wynoszą 0\n[EndSkill] Jeśli cel jest najwcześniej w składzie, przełamuje go i w następnej turze zmienia w: [ExpensiveJade]. Potem kończy turę
427. [Umiejętność wroga [118701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [118310] (ulepszenie 1) — nazwa] 휩쓸고 몰아쳐라
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118310].levelList[level=1].name
   limit: do 40 znaków
   EN: Like a Roaring Storm
   PL: Zamiataj i nacieraj
429. [Umiejętność wroga [118310] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n이 스킬은 편성 순서가 가장 빠른 대상 인격을 제외한 인원을 공격함\n다음 턴에 편성 순서가 가장 빠른 대상 인격을 제외한 다른 인격들을 흑수 - 묘를 이용해 흐트러짐 상태로 만듦, 자신의 흐트러짐 상태를 해제함\n[EndSkill] 턴이 종료함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118310].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\n[CantChangeTarget]\nThis Skill attacks targets that are not the earliest in the Deployment order\nUses the Heishou Pack - Mao Branch to Stagger every Identity except for the Identity with the earliest Deployment order next turn; this unit recovers from Stagger\n[EndSkill] Ends turn
   PL: [CantDuel]\n[CantChangeTarget]\nAtakuje wszystkich prócz Tożsamości najwcześniej w składzie\nW następnej turze za pomocą Heishou z Gałęzi Mao przełamuje inne Tożsamości prócz tej najwcześniej w składzie i wychodzi z własnego przełamania\n[EndSkill] Koniec tury
430. [Umiejętność wroga [118310] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118310].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
431. [Umiejętność wroga [118703] (ulepszenie 1) — nazwa] 너희는 그 눈의 힘과 특별함을 아직도 한참을 모르고 있구나
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].name
   limit: do 90 znaków
   EN: You do not know the fathoms of the eye's powers, its special nature
   PL: Wciąż nie pojmujesz potęgi i wyjątkowości tego oka
432. [Umiejętność wroga [118703] (ulepszenie 1) — opis] 편성 순서가 가장 빠른 대상 우선 공격\n[WhenUse] 보옥이 있으면, 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SuperCoin], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: Prioritizes the target with the earliest Deployment Order\n[WhenUse] When there is Baoyu, the Precious Jade, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 5 ([Laceration] + [Burst]) on target (max 2)
   PL: Atakuje najpierw cel najwcześniej w składzie\n[WhenUse] Jeśli obecny jest Baoyu, wszystkie monety tej umiejętności to [SuperCoin]\n[WhenUse] Moc monety +1 za każde 5 punktów sumy [Laceration] i [Burst] celu (maks. 2)
433. [Umiejętność wroga [118703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3), [Burst] (licznik +3)
434. [Umiejętność wroga [118703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1, [Burst] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Laceration] and 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1, [Burst] 1
435. [Umiejętność wroga [118703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1, [Burst] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [118704] (ulepszenie 1) — nazwa] 선인님들 지켜봐주세요...!
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118704].levelList[level=1].name
   limit: do 50 znaków
   EN: Please Watch me, O Xianren...!
   PL: Patrzcie na mnie, Niebiańscy Starsi…!
437. [Umiejętność wroga [118704] (ulepszenie 1) — opis] 편성 순서가 가장 빠른 대상 우선 공격\n[WinDuel] [Breath] 5 얻음, [Breath] 횟수 2 증가\n[DefeatDuel] 다음 턴에 [AttackUp] 2, [DefenseDown] 2 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118704].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Breath], [DefeatDuel], [AttackUp], [DefenseDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Prioritizes the target with the earliest Deployment Order\n[WinDuel] Gain 5 [Breath] and +2 [Breath] Count\n[DefeatDuel] Gain 2 [AttackUp] and 2 [DefenseDown] next turn
   PL: Atakuje najpierw cel najwcześniej w składzie\n[WinDuel] Zyskuje: [Breath] 5 (licznik +2)\n[DefeatDuel] Zyskuje na następną turę: [AttackUp] 2, [DefenseDown] 2
438. [Umiejętność wroga [118704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2, [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Binding] and 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2, [Vulnerable] 2
439. [Umiejętność wroga [118704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2), [Burst] (licznik +2)
440. [Umiejętność wroga [118707] (ulepszenie 1) — nazwa] 너는 여전히 아무것도 할 수 없단다
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].name
   limit: do 40 znaków
   EN: Still, you can do nothing
   PL: I tak nic nie zdołasz zrobić
441. [Umiejętność wroga [118707] (ulepszenie 1) — opis] [WhenUse] 정신력 8 회복\n[WhenUse] 메인 타겟의 체력이 50% 미만이거나, 메인 타겟의 [Burst]과 [Laceration]의 합이 10 이상이면 [SuperCoin]이 됨\n[DefeatDuel] [Vulnerable] 1 얻음\n- 홍루에게 합 패배 시 대신 2 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Laceration], [SuperCoin], [DefeatDuel], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] Heal 8 SP\n[WhenUse] If the main target has less than 50% HP, or if the main target has 10+ ([Burst] + [Laceration]), convert this Skill's Coins to [SuperCoin]s\n[DefeatDuel] Gain 1 [Vulnerable]\n- When losing a clash against Hong Lu, gain 2 [Vulnerable] instead
   PL: [WhenUse] Odzyskuje 8 pkt Poczytalności\n[WhenUse] Jeśli HP głównego celu jest poniżej 50% lub suma jego [Burst] i [Laceration] to co najmniej 10, moneta to [SuperCoin]\n[DefeatDuel] Zyskuje: [Vulnerable] 1\n- Po przegranym starciu z Hong Lu zamiast tego 2
442. [Umiejętność wroga [118707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4, [Burst] 4 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4, [Burst] 4
443. [Umiejętność wroga [118707] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 430 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [118707] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 정신력 피해 10, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 SP damage and raise target's Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] 10 pkt obrażeń Poczytalności; obrażenia przełamania równe 50% zadanych
445. [Umiejętność wroga [118707] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
446. [Umiejętność wroga [118707] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 정신력 8 회복
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 8 SP
   PL: [OnSucceedAttack] Odzyskuje 8 pkt Poczytalności
447. [Umiejętność wroga [124105] (ulepszenie 1) — nazwa] 폭쇄참 [爆碎斬]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].name
   limit: do 40 znaków
   EN: Blasting Shatterslash [爆碎斬]
   PL: Wybuchowe cięcie kruszące
448. [Umiejętność wroga [124105] (ulepszenie 1) — opis] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 [Combustion]과 [Vibration]의 합 6당 코인 위력 +1 (최대 3)\n[DefeatDuel] 최종 피해량 -50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Prey], [Combustion], [Vibration], [DefeatDuel]
   znaczenie tagów: [Prey] = 사냥감 / Prey; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [Prey]\nCan clash with this Skill regardless of Speed\nCoin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 3)\n[DefeatDuel] Deal -50% final damage
   PL: Wybiera najpierw cel z efektem [Prey]\nMożna się z nią zetrzeć bez względu na szybkość\nMoc monety +1 za każde 6 punktów sumy [Combustion] i [Vibration] celu (maks. 3)\n[DefeatDuel] Końcowe obrażenia -50%
449. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Spend 1 [BulletPropellant]
   PL: Zużywa: [BulletPropellant] 1
451. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
452. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
453. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 4 부여, [Vibration] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Vibration] and +4 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 4 (licznik +4)
454. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 2, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
457. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
458. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 2, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
459. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 3, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 3, efekt 3 — opis] 이 코인 효과로 [BulletPropellant]을 소모하였다면, 피해량 +50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: If this unit spent [BulletPropellant] due to this Coin's effect, deal +50% damage
   PL: Jeśli ta moneta zużyła [BulletPropellant]: obrażenia +50%
462. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3, [Combustion] (licznik +3)
463. [Umiejętność wroga [124105] (ulepszenie 1) — moneta 3, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124105].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] twice; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
464. [Umiejętność wroga [124106] (ulepszenie 1) — nazwa] 쾌도난마 [快刀亂麻]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].name
   limit: do 40 znaków
   EN: Tanglecleaver [快刀亂麻]
   PL: Przecięcie węzła gordyjskiego
465. [Umiejętność wroga [124106] (ulepszenie 1) — opis] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 2)\n- 25일 경우, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 5)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[DefeatDuel] 최종 피해량 -50%\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: \n, [Prey], [WhenUse], [BattleSense], [Combustion], [Vibration], [DefeatDuel], [EndSkill], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [Prey] = 사냥감 / Prey; [WhenUse] = [사용시] / [On Use]; [BattleSense] = 저력 [底力] / Inner Strength [底力]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [FullReload] = 재장전 / Reload …
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 2)\n- ... 25 Stack, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 5)\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[DefeatDuel] Deal -50% final damage\n[EndSkill] Ends this turn
   PL: Wybiera najpierw cel z efektem [Prey]\nMożna się z nią zetrzeć bez względu na szybkość; przed jej użyciem nie dochodzi do przełamania\n[WhenUse] Zużywa cały efekt [BattleSense]. Zużyta wartość:\n- co najmniej 10: waga ataku +1 za każde 10 (maks. 2)\n- 25: moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] głównego celu (maks. 5)\n[DefeatDuel] Obrażenia -80%; nie przełamuje; nakładane moc i licznik [Combustion] i [Vibration] -50% (bez przyrostów z innych efektów)\n[EndSkill] [FullReload] (1 raz na turę)\n- Z efektem [BulletPropellantSpecial] zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[DefeatDuel] Końcowe obrażenia -50%\n[EndSkill] Koniec tury
466. [Umiejętność wroga [124106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [124106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 전부 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Spend all [BulletPropellant]
   PL: Zużywa cały efekt [BulletPropellant]
468. [Umiejętność wroga [124106] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 소모한 [BulletPropellant]만큼 [Combustion] 부여, [Combustion] 횟수 증가, [Vibration] 부여, [Vibration] 횟수 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BulletPropellant], [Combustion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BulletPropellant] = 호표탄 / Tigermark Round; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict [Combustion], [Combustion] Count, [Vibration], and [Vibration] Count by [BulletPropellant] spent
   PL: [OnSucceedAttack] Nakłada [Combustion] i [Vibration] (moc i licznik) w liczbie zużytego [BulletPropellant]
469. [Umiejętność wroga [124106] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 458 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Umiejętność wroga [124106] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 3회. 대상의 [Vibration] 횟수 3 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 3 times; then, reduce target's [Vibration] Count by 3
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (3 razy). Licznik [Vibration] celu -3
471. [Umiejętność wroga [124107] (ulepszenie 1) — nazwa] 초절맹호살격난참 [超絕猛虎殺擊亂斬]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].name
   limit: do 80 znaków
   EN: Savage Tigerslayer's Perfected Flurry of Blades [超絕猛虎殺擊亂斬]
   PL: Doskonała nawała ostrzy Pogromcy Tygrysów
472. [Umiejętność wroga [124107] (ulepszenie 1) — opis] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 4)\n- 25 이상이면, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 6)\n- 50일 경우, 코인 위력 +1, 피해량 +50%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[DefeatDuel] 최종 피해량 -50%\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n, [Prey], [WhenUse], [BattleSense], [Combustion], [Vibration], [DefeatDuel], [EndSkill], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [Prey] = 사냥감 / Prey; [WhenUse] = [사용시] / [On Use]; [BattleSense] = 저력 [底力] / Inner Strength [底力]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [FullReload] = 재장전 / Reload …
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 4)\n- ... 25 Stack, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 6)\n- ... 50 Stack, Coin Power +1 and deal +50% damage\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[DefeatDuel] Deal -50% final damage\n[EndSkill] Ends this turn
   PL: Wybiera najpierw cel z efektem [Prey]\nMożna się z nią zetrzeć bez względu na szybkość; przed jej użyciem nie dochodzi do przełamania\n[WhenUse] Zużywa cały efekt [BattleSense]. Zużyta wartość:\n- co najmniej 10: waga ataku +1 za każde 10 (maks. 4)\n- co najmniej 25: moc końcowa +1 za każde 4 punkty sumy [Combustion] i [Vibration] głównego celu (maks. 6)\n- 50: moc monety +1, obrażenia +50%\n[DefeatDuel] Obrażenia -80%; nie przełamuje; nakładane moc i licznik [Combustion] i [Vibration] -50% (bez przyrostów z innych efektów)\n[EndSkill] [FullReload] (1 raz na turę)\n- Z efektem [BulletPropellantSpecial] zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[DefeatDuel] Końcowe obrażenia -50%\n[EndSkill] Koniec tury
473. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6
476. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 6 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +6 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +6)
479. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 3, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 6 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 6 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 6
482. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 4, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 6 증가
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +6 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +6)
485. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 5, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 5, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#4].coindescs[#2].desc
   (powtórzenie elementu 458 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 6, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#5].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 6, efekt 2 — opis] [BulletPropellant] 1 소모
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#5].coindescs[#1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [124107] (ulepszenie 1) — moneta 6, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 5회. 대상의 [Vibration] 횟수 5 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].coinlist[#5].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 5 times; then, reduce target's [Vibration] Count by 5
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (5 razy). Licznik [Vibration] celu -5
491. [Umiejętność wroga [124108] (ulepszenie 1) — nazwa] 천퇴성도 장전
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124108].levelList[level=1].name
   limit: do 50 znaków
   EN: Reloading Tiantui Star's Blade
   PL: Przeładowanie Ostrza Gwiazdy Odwrotu Niebios
492. [Umiejętność wroga [124108] (ulepszenie 1) — opis] [WhenUse] 정신력 10 회복\n- 정신력이 0 미만이면, 정신력 5 추가로 회복\n[DuelCounter]\n[DefeatDuel] [BulletPropellant] 1 감소\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124108].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DuelCounter], [DefeatDuel], [BulletPropellant], [EndSkill], [FullReload], [BulletPropellantSpecial], [ReloadKeepAmmo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BulletPropellant] = 호표탄 / Tigermark Round; [EndSkill] = [공격 종료시] / [Attack End]; [FullReload] = 재장전 / Reload; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round; [ReloadKeepAmmo] = 재장전 - 잔탄 유지 / Reload - Tactical
   EN: [WhenUse] Heal 10 SP\n- At less than 0 SP, heal 5 additional SP\n[DuelCounter]\n[DefeatDuel] Lose 1 [BulletPropellant]\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)
   PL: [WhenUse] Odzyskuje 10 pkt Poczytalności\n- Przy Poczytalności poniżej 0 odzyskuje 5 pkt dodatkowo\n[DuelCounter]\n[DefeatDuel] [BulletPropellant] -1\n[EndSkill] [FullReload] (1 raz na turę)\n- Z efektem [BulletPropellantSpecial] zamiast tego [ReloadKeepAmmo] (1 raz na turę)
493. [Umiejętność wroga [124301] (ulepszenie 1) — nazwa] 사탕 줘.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].name
   limit: do 40 znaków
   EN: Gimme Candy.
   PL: Daj cukierka.
494. [Umiejętność wroga [124301] (ulepszenie 1) — opis] [GiveMeCandy]을 가진 대상 우선 공격\n[WhenUse] 대상의 [GiveMeCandy] 1당 코인 위력 +1 (최대 5)\n[DefeatDuel] 최종 피해량 -50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [GiveMeCandy], [WhenUse], [DefeatDuel]
   znaczenie tagów: [GiveMeCandy] = 사탕 / Candy; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [GiveMeCandy]\n[WhenUse] Coin Power +1 for every [GiveMeCandy] on target (max 5)\n[DefeatDuel] Deal -50% final damage
   PL: Atakuje najpierw cel z efektem [GiveMeCandy]\n[WhenUse] Moc monety +1 za każdy punkt efektu [GiveMeCandy] celu (maks. 5)\n[DefeatDuel] Końcowe obrażenia -50%
495. [Umiejętność wroga [124301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [124301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [WinDuelAttack] 대상에게 [GiveMeCandy]이 있으면, 대상은 다음 턴 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [GiveMeCandy]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [GiveMeCandy] = 사탕 / Candy
   EN: [WinDuelAttack] If target has [GiveMeCandy], the target becomes Staggered next turn.
   PL: [WinDuelAttack] Jeśli cel ma efekt [GiveMeCandy], w następnej turze wpada w stan przełamania.
497. [Umiejętność wroga [124301] (ulepszenie 1) — moneta 1, efekt 3 — opis] [DefeatDuel] 대상의 [GiveMeCandy] 만큼 포만감 얻음.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [GiveMeCandy]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [GiveMeCandy] = 사탕 / Candy
   EN: [DefeatDuel] Gain Indulged equal to [GiveMeCandy] on target.
   PL: [DefeatDuel] Zyskuje Sytość o wartości efektu [GiveMeCandy] celu.
498. [Umiejętność wroga [124301] (ulepszenie 1) — moneta 1, efekt 4 — opis] [EndSkill] 합을 진행한 대상의 [GiveMeCandy] 모두 제거
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [GiveMeCandy]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [GiveMeCandy] = 사탕 / Candy
   EN: [EndSkill] Completely remove [GiveMeCandy] from the target this unit clashed against
   PL: [EndSkill] Usuwa cały efekt [GiveMeCandy] celu, z którym toczyło się starcie
499. [Umiejętność wroga [124302] (ulepszenie 1) — nazwa] 없어. 사탕.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124302].levelList[level=1].name
   limit: do 40 znaków
   EN: No Candy.
   PL: Nie ma. Cukierka.
500. [Umiejętność wroga [124302] (ulepszenie 1) — opis] [BeforeAttack] [GiveMeCandy]을 가진 인격 수만큼 공격 가중치 증가 (최대 3)\n[WhenUse] [GiveMeCandy]을 가진 인격 수만큼 피해량 +10% (최대 50%)\n[WhenUse] 메인 타겟이 보유한 [GiveMeCandy] 1당 코인 위력 +1 (최대 5)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124302].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [GiveMeCandy], [WhenUse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GiveMeCandy] = 사탕 / Candy; [WhenUse] = [사용시] / [On Use]
   EN: [BeforeAttack] Gain +(# of Identities with [GiveMeCandy]) Atk Weight (max 3)\n[WhenUse] Deal +10% damage for every Identity with [GiveMeCandy] (max 50%)\n[WhenUse] Coin Power +1 for every [GiveMeCandy] on the main target (max 5)
   PL: [BeforeAttack] Waga ataku rośnie o liczbę Tożsamości z efektem [GiveMeCandy] (maks. 3)\n[WhenUse] Obrażenia +10% za każdą Tożsamość z efektem [GiveMeCandy] (maks. 50%)\n[WhenUse] Moc monety +1 za każdy punkt efektu [GiveMeCandy] głównego celu (maks. 5)
501. [Umiejętność wroga [124303] (ulepszenie 1) — nazwa] 너희들…
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124303].levelList[level=1].name
   limit: do 40 znaków
   EN: All of you...
   PL: Wy…
502. [Umiejętność wroga [124303] (ulepszenie 1) — opis] [WhenUse] 대상의 [GiveMeCandy] 1당 코인 위력 +1 (최대 5)\n[DefeatDuel] 최종 피해량 -50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124303].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [GiveMeCandy], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [GiveMeCandy] = 사탕 / Candy; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every [GiveMeCandy] on target (max 5)\n[DefeatDuel] Deal -50% final damage
   PL: [WhenUse] Moc monety +1 za każdy punkt efektu [GiveMeCandy] celu (maks. 5)\n[DefeatDuel] Końcowe obrażenia -50%
503. [Umiejętność wroga [124303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [124303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [124304] (ulepszenie 1) — nazwa] 부릉부릉
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124304].levelList[level=1].name
   limit: do 40 znaków
   EN: Vroom-Vroom
   PL: Brum-brum
506. [Umiejętność wroga [124304] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] [GiveMeCandy]을 가진 인격 수만큼 피해량 +20% (최대 100%)
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [GiveMeCandy]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [GiveMeCandy] = 사탕 / Candy
   EN: [CantDuel]\n[WhenUse] Deal +20% damage for every Identity with [GiveMeCandy] (max 100%)
   PL: [CantDuel]\n[WhenUse] Obrażenia +20% za każdą Tożsamość z efektem [GiveMeCandy] (maks. 100%)
507. [Umiejętność wroga [124305] (ulepszenie 1) — nazwa] 나눠. 먹어.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124305].levelList[level=1].name
   limit: do 40 znaków
   EN: Eat. Together.
   PL: Podzielić. Zjeść.
508. [Umiejętność wroga [124305] (ulepszenie 1) — opis] [WhenUse] 무작위 적 2명([GiveMeCandy]이 없는 적 우선 순위)에게 [GiveMeCandy]을 1부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124305].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [GiveMeCandy]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [GiveMeCandy] = 사탕 / Candy
   EN: [WhenUse] Apply 1 [GiveMeCandy] to 2 random enemies(prioritizes enemies without [GiveMeCandy])
   PL: [WhenUse] Nakłada na 2 losowych wrogów (najpierw bez tego efektu): [GiveMeCandy] 1
509. [Umiejętność wroga [124306] (ulepszenie 1) — nazwa] …꼬미가, 화났어.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124306].levelList[level=1].name
   limit: do 40 znaków
   EN: ... Kkomi's angry.
   PL: …Kkomi się gniewa.
510. [Umiejętność wroga [124306] (ulepszenie 1) — opis] [BeforeAttack] [GiveMeCandy]을 가진 인격 수만큼 공격 가중치 증가\n[WhenUse] [GiveMeCandy]을 가진 인격 수만큼 피해량 +10% (최대 50%)\n[WhenUse] [GiveMeCandy]을 가진 인격 수만큼 합 위력 증가 (최대 5)\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124306].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [GiveMeCandy], [WhenUse], [DefeatDuel]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GiveMeCandy] = 사탕 / Candy; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [BeforeAttack] Gain +(# of Identities with [GiveMeCandy]) Atk Weight\n[WhenUse] Deal +10% damage for every Identity with [GiveMeCandy] (max 50%)\n[WhenUse] Gain Clash Power equal to the number of Identities with [GiveMeCandy] (max 5)\n[DefeatDuel] Deal -80% final damage
   PL: [BeforeAttack] Waga ataku rośnie o liczbę Tożsamości z efektem [GiveMeCandy]\n[WhenUse] Obrażenia +10% za każdą Tożsamość z efektem [GiveMeCandy] (maks. 50%)\n[WhenUse] Siła starcia rośnie o liczbę Tożsamości z efektem [GiveMeCandy] (maks. 5)\n[DefeatDuel] Końcowe obrażenia -80%
511. [Umiejętność wroga [124306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [124306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Umiejętność wroga [124307] (ulepszenie 1) — nazwa] 때렸어. 꼬미를
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124307].levelList[level=1].name
   limit: do 40 znaków
   EN: You hit Kkomi.
   PL: Uderzyliście. Kkomi.
514. [Umiejętność wroga [124307] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 모든 부위 합 위력 증가 2 얻음\n[WhenUse] 다음 턴에 모든 부위 신속 2 얻음
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124307].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]
   EN: [DuelCounter]\n[WhenUse] All Parts gain 2 Clash Power Up next turn\n[WhenUse] All Parts gain 2 Haste next turn
   PL: [DuelCounter]\n[WhenUse] W następnej turze wszystkie części: Wzrost Siły Starcia 2\n[WhenUse] W następnej turze wszystkie części: Przyspieszenie 2
515. [Umiejętność wroga [124201] (ulepszenie 1) — nazwa] 주먹질
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124201].levelList[level=1].name
   limit: do 40 znaków
   EN: Punching
   PL: Okładanie pięściami
516. [Umiejętność wroga [124201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
517. [Umiejętność wroga [124201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 3
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [124201] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124201].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Umiejętność wroga [124202] (ulepszenie 1) — nazwa] 발길질
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124202].levelList[level=1].name
   limit: do 40 znaków
   EN: Kicking
   PL: Kopniaki
520. [Umiejętność wroga [124202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
521. [Umiejętność wroga [124202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 추가 피해 5
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [124202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
523. [Umiejętność wroga [124203] (ulepszenie 1) — nazwa] 되갚기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124203].levelList[level=1].name
   limit: do 40 znaków
   EN: Payback
   PL: Odpłata
524. [Umiejętność wroga [124203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 5 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 5 SP
   PL: [OnSucceedAttack] Poczytalność celu -5
525. [Umiejętność wroga [124204] (ulepszenie 1) — nazwa] 뒤통수 조심!
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124204].levelList[level=1].name
   limit: do 40 znaków
   EN: Watch Your Back!
   PL: Uważaj na plecy!
526. [Umiejętność wroga [124204] (ulepszenie 1) — opis] 대상의 정신력이 0 미만인 경우, 코인 위력 +3
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124204].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has less than 0 SP, Coin Power +3
   PL: Jeśli Poczytalność celu jest poniżej 0: moc monety +3
527. [Umiejętność wroga [124204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 10 회복
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 SP on self
   PL: [OnSucceedAttack] Odzyskuje 10 pkt Poczytalności
528. [Umiejętność wroga [124204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 공격 위력 감소 2 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 2 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Spadek Mocy Ataku 2
529. [Umiejętność wroga [124204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 20 감소
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 20 SP
   PL: [OnSucceedAttack] Poczytalność celu -20
530. [Umiejętność wroga [124205] (ulepszenie 1) — nazwa] 다들 집합
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124205].levelList[level=1].name
   limit: do 40 znaków
   EN: Assemble
   PL: Wszyscy na zbiórkę
531. [Umiejętność wroga [124205] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 아군 2명 소환
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Summon 2 allies next turn
   PL: [StartBattle] W następnej turze przywołuje 2 sojuszników
532. [Umiejętność wroga [124206] (ulepszenie 1) — nazwa] 시험은 끝났다
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124206].levelList[level=1].name
   limit: do 40 znaków
   EN: No More Tests
   PL: Koniec testów
533. [Umiejętność wroga [124206] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [HitDamageUp] 3 얻음\n[WhenUse] 메인 타겟의 [MiddleFingerBook] 수치가 3 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 메인 타겟이 보유한 [MiddleFingerBook]이 5 이상인 경우, 가중치 +1\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124206].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [HitDamageUp], [MiddleFingerBook], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain 3 [HitDamageUp] next turn\n[WhenUse] If the main target has 3+ [MiddleFingerBook], convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] If the main target has 5+ [MiddleFingerBook], gain +1 Atk Weight\n[DefeatDuel] Deal -80% final damage
   PL: [WhenUse] Zyskuje na następną turę: [HitDamageUp] 3\n[WhenUse] Jeśli [MiddleFingerBook] głównego celu wynosi co najmniej 3, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Jeśli [MiddleFingerBook] głównego celu wynosi co najmniej 5: waga ataku +1\n[DefeatDuel] Końcowe obrażenia -80%
534. [Umiejętność wroga [124206] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124206].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
535. [Umiejętność wroga [124207] (ulepszenie 1) — nazwa] 고통 새기기
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].name
   limit: do 40 znaków
   EN: Promised Suffering
   PL: Wyryte cierpienie
536. [Umiejętność wroga [124207] (ulepszenie 1) — opis] [MiddleFingerBook] 수치가 가장 높은 대상을 우선 지정\n[WhenUse] 대상의 [MiddleFingerBook] 수치가 3 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 최종 피해량 -50%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFingerBook], [WhenUse], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with the highest [MiddleFingerBook] Stack\n[WhenUse] If target has 3+ [MiddleFingerBook], convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -50% final damage
   PL: W pierwszej kolejności obiera za cel wroga z najwyższym efektem [MiddleFingerBook]\n[WhenUse] Jeśli [MiddleFingerBook] celu wynosi co najmniej 3: wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia końcowe -50%
537. [Umiejętność wroga [124207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] this turn and next turn
   PL: [OnSucceedAttack] Nakłada w tej i następnej turze: [Vulnerable] 1
538. [Umiejętność wroga [124207] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [124207] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] (대상의 [MiddleFingerBook] 수치 x 3)만큼 타격 추가 피해
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MiddleFingerBook]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark
   EN: [OnSucceedAttack] Inflict ([MiddleFingerBook] on the target x 3) Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: ([MiddleFingerBook] celu x 3)
540. [Umiejętność wroga [124207] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 모든 [MiddleFingerBook] 제거
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124207].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MiddleFingerBook]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark
   EN: [OnSucceedAttack] Remove all [MiddleFingerBook] on the target
   PL: [OnSucceedAttack] Usuwa z celu cały efekt [MiddleFingerBook]
541. [Umiejętność wroga [124208] (ulepszenie 1) — nazwa] 장난이 길었군
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124208].levelList[level=1].name
   limit: do 40 znaków
   EN: Enough games
   PL: Dość tych zabaw
542. [Umiejętność wroga [124208] (ulepszenie 1) — opis] [StartBattle] 모든 아군의 정신력 10 회복\n[EndBattle] 패닉 상태인 아군이 있으면, 다음 턴 시작 시 패닉 상태를 해제하고, 정신력을 0으로 초기화함\n[EndBattle] 다음 턴에 자신을 포함한 모든 아군에게 [HitResultUp] 1 부여
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124208].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [EndBattle], [HitResultUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [HitResultUp] = 타격 위력 증가 / Blunt Power Up
   EN: [StartBattle] Heal all allies' SP by 10\n[EndBattle] If there are Panicked allies, recover them from Panic at the next Turn Start and reset their SP to 0\n[EndBattle] Apply 1 [HitResultUp] to all allies, including this unit
   PL: [StartBattle] Wszyscy sojusznicy odzyskują 10 pkt Poczytalności\n[EndBattle] Sojusznikom w panice na początku następnej tury kończy panikę i przywraca Poczytalność do 0\n[EndBattle] Nakłada na następną turę na wszystkich sojuszników (wliczając tę jednostkę): [HitResultUp] 1
543. [Umiejętność wroga [124209] (ulepszenie 1) — nazwa] 전원, 처형이다!!!
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124209].levelList[level=1].name
   limit: do 50 znaków
   EN: COMPLETE AND TOTAL EXTERMINATION!!!
   PL: WSZYSCY ZOSTANIECIE STRACENI!!!
544. [Umiejętność wroga [124209] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 [MiddleFingerBook] 수치가 5 이상이면, 최종 위력 +5\n[DefeatDuel] 최종 피해량 -80%\n[EndSkill] 공격 당한 모든 대상의 [MiddleFingerBook] 제거
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124209].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFingerBook], [DefeatDuel], [EndSkill]
   znaczenie tagów: [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has 5+ [MiddleFingerBook], Final Power +5\n[DefeatDuel] Deal -80% final damage\n[EndSkill] Remove [MiddleFingerBook] from all targets that were hit
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli [MiddleFingerBook] głównego celu wynosi co najmniej 5: moc końcowa +5\n[DefeatDuel] Obrażenia końcowe -80%\n[EndSkill] Usuwa efekt [MiddleFingerBook] ze wszystkich trafionych celów
545. [Umiejętność wroga [124209] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [124209] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] (대상의 [MiddleFingerBook] 수치 x 10)만큼 타격 추가 피해
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124209].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MiddleFingerBook]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MiddleFingerBook] = 중지의 복수 대상 / The Middle's Vendetta Mark
   EN: [OnSucceedAttack] Inflict ([MiddleFingerBook] on the target x 10) Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: ([MiddleFingerBook] celu x 10)

## [mirror7] Wróg / część: Enemies-mirror7
- plik gry: `Enemies-mirror7.json`

547. [[mirror7] Wróg / część [1355] — nazwa] ???
   źródło: Enemies-mirror7.json :: dataList[id=1355].name
   limit: do 40 znaków
   EN: ???
   PL: ???
548. [[mirror7] Wróg / część [1355] — opis] 본체
   źródło: Enemies-mirror7.json :: dataList[id=1355].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [[mirror7] Wróg / część [1353] — nazwa] ???
   źródło: Enemies-mirror7.json :: dataList[id=1353].name
   (powtórzenie elementu 547 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [[mirror7] Wróg / część [1353] — opis] 본체
   źródło: Enemies-mirror7.json :: dataList[id=1353].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mirror7] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror7
- grupa rozdziału/trybu: `mirror7` · plik: `Skills_Abnormality_Mirror7.json`

551. [Umiejętność wroga [136401] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136401].levelList[level=1].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Umiejętność wroga [136401] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n<color=#ff6000><mark color=#ff000040><b><u>대상이 수비 스킬을 사용했으면 피해량 -200%</color></mark></b></u>\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[DefeatDuel] [SelfCharge] 1 소모\n[EndSkill] 일방 공격이었으면, [SelfCharge] 1 소모\n- 공격한 대상이 수비 스킬을 사용했으면, [SelfCharge] 1 추가 소모
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136401].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Paralysis], [SelfCharge], [WhenUse], [DefeatDuel], [EndSkill]
   znaczenie tagów: [Paralysis] = 마비 / Paralyze; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Prioritizes targets with the least HP\nIf target has [Paralysis], deal +50% damage\n<color=#ff6000><mark color=#ff000040><b><u>If target has used a Defense Skill, deal -200% damage</color></mark></b></u>\nBase Power +1 for every [SelfCharge]\n[WhenUse] Lose 1 [SelfCharge]\n[DefeatDuel] Lose 1 [SelfCharge]\n[EndSkill] If it was an Unopposed Attack, lose 1 [SelfCharge]\n- If the target attacked by this Skill used a Defense Skill, lose 1 more [SelfCharge]
   PL: Atakuje najpierw wroga z najniższym HP\nJeśli cel ma efekt [Paralysis]: obrażenia +50%\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli cel użył umiejętności obronnej, obrażenia -200%</color></mark></b></u>\nMoc bazowa +1 za każdy punkt efektu [SelfCharge]\n[WhenUse] Zużywa: [SelfCharge] 1\n[DefeatDuel] Zużywa: [SelfCharge] 1\n[EndSkill] Po ataku jednostronnym zużywa: [SelfCharge] 1\n- Jeśli zaatakowany cel użył umiejętności obronnej, zużywa dodatkowo: [SelfCharge] 1
553. [Umiejętność wroga [136401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Umiejętność wroga [136401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 3
555. [Umiejętność wroga [136402] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136402].levelList[level=1].name
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [136402] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n<color=#ff6000><mark color=#ff000040><b><u>대상이 수비 스킬을 사용했으면 피해량 -200%</color></mark></b></u>\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[DefeatDuel] [SelfCharge] 1 소모\n[EndSkill] 일방 공격이었으면, [SelfCharge] 1 소모\n- 공격한 대상이 수비 스킬을 사용했으면, [SelfCharge] 1 추가 소모
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136402].levelList[level=1].desc
   (powtórzenie elementu 552 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
557. [Umiejętność wroga [136402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [136402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [136402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=136402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 554 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [135509] (ulepszenie 1) — nazwa] 대행: 말살 - 본망[本望]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].name
   limit: do 80 znaków
   EN: Procuration: Annihilation - Mang of Immanent Yearning [本望]
   PL: Pełnomocnictwo: Zgładź - Najgłębsze pragnienie
561. [Umiejętność wroga [135509] (ulepszenie 1) — opis] [WhenUse] <color=#ff6000><mark=#ff000040><b><u>정신력이 0 이상이면, 망 1개 생성</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +20%, 최종 위력 +3</u></b></mark></color>\n[EndSkill] 정신력 15 감소\n[EndSkill] 망을 생성했으면, 정신력 20 소모\n[EndSkill] [PressureOfPrescript] 전부 소모, 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>At 0+ SP, generate 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Deal +20% damage, Final Power +3</u></b></mark></color>\n[EndSkill] Lose 15 SP\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] Consume all [PressureOfPrescript] and end this turn
   PL: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia +20%, moc końcowa +3</u></b></mark></color>\n[EndSkill] Poczytalność -15\n[EndSkill] Po stworzeniu Mang: zużywa 20 pkt Poczytalności\n[EndSkill] Zużywa cały efekt [PressureOfPrescript], kończy tę turę
562. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
564. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Umiejętność wroga [135509] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=135509].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Umiejętność wroga [138201] (ulepszenie 1) — nazwa] 짓밟기
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].name
   limit: do 40 znaków
   EN: Stomping
   PL: Deptanie
573. [Umiejętność wroga [138201] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has 4+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
574. [Umiejętność wroga [138201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Umiejętność wroga [138201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
576. [Umiejętność wroga [138201] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Umiejętność wroga [138201] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ReinforcedTattooSpider], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] If this unit has [ReinforcedTattooSpider], inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpider], nakłada: [Paralysis] 2
578. [Umiejętność wroga [138203] (ulepszenie 1) — nazwa] 원한 스탬핑
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].name
   limit: do 40 znaków
   EN: Stamp of Vengeance
   PL: Stempel zemsty
579. [Umiejętność wroga [138203] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefeatDuel], [EndSkill], [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc bazowa +1 za każde 3 pkt efektu [Laceration] celu (maks. 3)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zużywa cały efekt [ResentmentSpider] na sobie i zyskuje: [DaughterEducationSpider] 1
580. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3
586. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
588. [Umiejętność wroga [138203] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [138204] (ulepszenie 1) — nazwa] 고작 이거에 부서지지 말라고!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].name
   limit: do 60 znaków
   EN: Don't Let Somethin' Like This Break Ya!
   PL: Nie daj się złamać byle czemu!
590. [Umiejętność wroga [138204] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 5\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 5 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Uderzenia: 5\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
591. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 10 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 10
595. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Umiejętność wroga [138204] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 2
597. [Umiejętność wroga [138206] (ulepszenie 1) — nazwa] 포장 하나 뜯는다!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].name
   limit: do 50 znaków
   EN: Gonna Unbox a Layer of Packaging!
   PL: Zrywam jedną warstwę opakowania!
598. [Umiejętność wroga [138206] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] [MiddleFatherSwordOne]이 [MiddleFatherSwordTwo] 상태가 됨
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [EndSkill], [MiddleFatherSwordOne], [MiddleFatherSwordTwo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordOne] = 봉인된 검 / Sealed Sword; [MiddleFatherSwordTwo] = 1단계 봉인 해제 / First Seal Removed
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MiddleFatherSwordOne] becomes [MiddleFatherSwordTwo]
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Uderzenia: 10\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [MiddleFatherSwordOne] zmienia się w stan: [MiddleFatherSwordTwo]
599. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [138206] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [138207] (ulepszenie 1) — nazwa] 짓밟기
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].name
   (powtórzenie elementu 572 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [138207] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [ParryingResultUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [ParryingResultUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [ParryingResultUp] next turn (2 times per turn)
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[DefeatDuel] Zyskuje na następną turę: [ParryingResultUp] 1 (2 razy na turę)
607. [Umiejętność wroga [138207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
608. [Umiejętność wroga [138207] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [138207] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Umiejętność wroga [138207] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [Umiejętność wroga [138209] (ulepszenie 1) — nazwa] 원한 스탬핑
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].name
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Umiejętność wroga [138209] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [EndSkill], [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc bazowa +1 za każde 3 pkt efektu [Laceration] celu (maks. 3)\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zużywa cały efekt [ResentmentSpider] na sobie i zyskuje: [DaughterEducationSpider] 1
613. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 4
619. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Umiejętność wroga [138209] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
622. [Umiejętność wroga [138210] (ulepszenie 1) — nazwa] 후끈해지지 않나?!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].name
   limit: do 40 znaków
   EN: Are Ya Feelin' the Heat?!
   PL: Robi się gorąco, co?!
623. [Umiejętność wroga [138210] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Uderzenia: 10\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: obrażenia +40%
624. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
626. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 15
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 15 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 15
630. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
632. [Umiejętność wroga [138210] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 3
633. [Umiejętność wroga [138212] (ulepszenie 1) — nazwa] 두번째 포장지까지 벗기게 되는군.
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].name
   limit: do 70 znaków
   EN: Looks Like I Gotta Unbox the Second Layer, too.
   PL: Przyjdzie zerwać i drugie opakowanie.
634. [Umiejętność wroga [138212] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 10\n[EndSkill] [MiddleFatherSwordTwo] 상태가 [MiddleFatherSwordThree] 상태가 됨
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [EndSkill], [MiddleFatherSwordTwo], [MiddleFatherSwordThree]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordTwo] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThree] = 2단계 봉인 해제 / Second Seal Removed
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Hit with Unbroken Coin\n[EndSkill] [MiddleFatherSwordTwo] becomes [MiddleFatherSwordThree]
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Uderzenia: 10\n[EndSkill] [MiddleFatherSwordTwo] zmienia się w stan: [MiddleFatherSwordThree]
635. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [138212] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 5 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138212].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 5 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 5
643. [Umiejętność wroga [138213] (ulepszenie 1) — nazwa] 짓밟기!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].name
   limit: do 40 znaków
   EN: Stomping!
   PL: Deptanie!
644. [Umiejętność wroga [138213] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [SkillPowerUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [SkillPowerUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [SkillPowerUp] = 기본 위력 증가 / Base Power Up
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [SkillPowerUp] next turn (2 times per turn)
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[DefeatDuel] Zyskuje na następną turę: [SkillPowerUp] 1 (2 razy na turę)
645. [Umiejętność wroga [138213] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
646. [Umiejętność wroga [138213] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [138213] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
648. [Umiejętność wroga [138213] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Umiejętność wroga [138215] (ulepszenie 1) — nazwa] 즉결 처형 스탬핑!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].name
   limit: do 60 znaków
   EN: Stamp of Complete and Total Extermination!
   PL: Stempel doraźnej egzekucji!
650. [Umiejętność wroga [138215] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 645 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 5
657. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
659. [Umiejętność wroga [138215] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138215].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [138216] (ulepszenie 1) — nazwa] 슬슬 녹아 죽을 차례다
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Melt Away and Die
   PL: Pora się roztopić na śmierć
661. [Umiejętność wroga [138216] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 참격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Slash bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Cięcia: 10\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: obrażenia +40%
662. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 4
664. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 15
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 15 Slash bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Cięcia: 15
668. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [Umiejętność wroga [138216] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Umiejętność wroga [138218] (ulepszenie 1) — nazwa] 레바테인 - 여기까지 꺼내는 것도 오랜만이군!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].name
   limit: do 90 znaków
   EN: Lævateinn - Been a While Since I Had to Unbox the Whole Thing!
   PL: Lævateinn - Dawno nie trzeba było go tak rozpakowywać!
672. [Umiejętność wroga [138218] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않고 코인 적중시 추가 참격 피해 10\n[EndSkill] [MiddleFatherSwordThree] 상태가 [MiddleFatherSwordFour]이 됨
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [EndSkill], [MiddleFatherSwordThree], [MiddleFatherSwordFour]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordThree] = 2단계 봉인 해제 / Second Seal Removed; [MiddleFatherSwordFour] = 레바테인 / Lævateinn
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Slash bonus damage On Hit with Unbroken Coin\n[EndSkill] [MiddleFatherSwordThree] becomes [MiddleFatherSwordFour]
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą, która nie została zniszczona, dodatkowe obrażenia od Cięcia: 10\n[EndSkill] [MiddleFatherSwordThree] zmienia się w stan: [MiddleFatherSwordFour]
673. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 10 Slash bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Cięcia: 10
675. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 674 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 674 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [138218] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 10 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138218].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Vulnerable]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vulnerable] 10
681. [Umiejętność wroga [138220] (ulepszenie 1) — nazwa] 칼빵 [레바테인]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].name
   limit: do 40 znaków
   EN: Gut Stab [Lævateinn]
   PL: Kosa w bebechy [Lævateinn]
682. [Umiejętność wroga [138220] (ulepszenie 1) — opis] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [DefeatDuel], [BeforeAttack], [Combustion]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] Traci 10 pkt Poczytalności\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Przy HP 50% lub mniej: obrażenia +40%\n[BeforeAttack] Zyskuje efekt [Combustion] równy (liczba monet tej umiejętności x 2)
683. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10
689. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +4 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +4)
691. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Umiejętność wroga [138220] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 688 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [Umiejętność wroga [138801] (ulepszenie 1) — nazwa] 몸 좀 풀어볼까?
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].name
   limit: do 40 znaków
   EN: Time for Some Warm-up!
   PL: Rozgrzejemy się?
694. [Umiejętność wroga [138801] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면 기본 위력 +2\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has 5+ [Laceration], Base Power +2\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
695. [Umiejętność wroga [138801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
696. [Umiejętność wroga [138801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 695 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Umiejętność wroga [138801] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [Umiejętność wroga [138801] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
699. [Umiejętność wroga [138801] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ReinforcedTattooSpiderDaughter], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] If this unit has [ReinforcedTattooSpiderDaughter], inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderDaughter], nakłada na następną turę: [Binding] 2
700. [Umiejętność wroga [138804] (ulepszenie 1) — nazwa] 십자난무!
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].name
   limit: do 40 znaków
   EN: Crossing Dervish!
   PL: Krzyżowy wir!
701. [Umiejętność wroga [138804] (ulepszenie 1) — opis] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선 효과가 적용됨\n대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOnSpider], [Laceration], [WhenUse], [ReinforcedTattooSpiderDaughter], [DefeatDuel]
   znaczenie tagów: [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nIf target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Gdy ma efekt [HeatingWireOnSpider], ta umiejętność działa z rozgrzanymi ostrzami\nJeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą [Laceration] celu: licznik +1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
702. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 5
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
710. [Umiejętność wroga [138804] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 699 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Umiejętność wroga [138107] (ulepszenie 1) — nazwa] 소리를 부수고, 생각을 납작하게 짓이겨라
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].name
   limit: do 60 znaków
   EN: Destroy the Sound, Crush Flat the Thought
   PL: Roztrzaskaj dźwięk, zgnieć myśl na płasko
712. [Umiejętność wroga [138107] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 타격 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 타격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +60%\n- 타격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 25만큼 흐트러짐 피해\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].desc
   limit: do 1100 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Blunt Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Blunt Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nBlunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +60% damage\n- Non-Blunt weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Raise target's Stagger Threshold by 25\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Uderzenie</u></b></mark></color>: moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Uderzenie: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Uderzenie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +60%\n- Broń innego typu niż Uderzenie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Zadaje 25 pkt obrażeń przełamania\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
713. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
714. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
715. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 2 [Breath]
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 2
717. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Umiejętność wroga [138107] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain +2 [Breath] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] (licznik +2)
719. [Umiejętność wroga [138108] (ulepszenie 1) — nazwa] 고요의 중심을 찌르고, 기억을 꿰뚫어라
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].name
   limit: do 70 znaków
   EN: Stab the Heart of Silence, Penetrate the Memory
   PL: Pchnij w serce ciszy, przeszyj wspomnienie
720. [Umiejętność wroga [138108] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 관통 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 관통 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +60%\n- 관통 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 다음 턴에 [AttackDmgUp] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel], [AttackDmgUp]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Pierce Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Pierce Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nPierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +60% damage\n- Non-Pierce weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Gain 2 [AttackDmgUp] next turn\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Przebicie</u></b></mark></color>: moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Przebicie: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Przebicie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +60%\n- Broń innego typu niż Przebicie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Zyskuje na następną turę: [AttackDmgUp] 2\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
721. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 713 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 3 [Breath]
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 3
723. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 714 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Umiejętność wroga [138108] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 718 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Umiejętność wroga [138109] (ulepszenie 1) — nazwa] 날카롭게 벼린 비밀로, 형태를 베어내라
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].name
   limit: do 50 znaków
   EN: With Tempered Secret, Sever the Form
   PL: Wytnij kształt ostro wykutym sekretem
728. [Umiejętność wroga [138109] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 참격 스킬이 아니면,</u></b></mark></color> 코인 위력 +2, 피해량 +50%\n- 참격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +60%\n- 참격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 최종 위력 +3\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Slash Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Slash Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nSlash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +60% damage\n- Non-Slash weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Final Power +3\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Cięcie</u></b></mark></color>: moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Cięcie: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Cięcie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +60%\n- Broń innego typu niż Cięcie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Moc końcowa +3\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
729. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 722 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain +3 [Breath] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] (licznik +3)
731. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
733. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [Umiejętność wroga [138109] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 714 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Umiejętność wroga [138010] (ulepszenie 1) — nazwa] Furioso-Replica
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].name
   limit: do 40 znaków
   EN: Furioso-Replica
   PL: Furioso-Replica
736. [Umiejętność wroga [138010] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 합 위력 +5 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien] 5당 1씩 감소, 최소 0</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 1개 생성\n- 피해량이 20%만큼 증가하고 최종 위력 +3\n[WinDuel] \n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 3, [Binding] 1, [Vulnerable] 1 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 20만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien] = 카르마 / Karmic Consequence; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Clash Power +5 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien] on self, down to 0</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 1 Mang\n- Deal +20% damage; Final Power +3\n\n[WinDuel]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Attack End: Inflict 3 [Laceration], 1 [Binding], and 1 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n[WhenUse]\n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n- Siła starcia +5 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 5 pkt efektu [KarmaOfIndexRien] na sobie, min. 0</u></b></mark></color>)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang\n- Obrażenia +20%, moc końcowa +3\n[WinDuel] \n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 3, [Binding] 1, [Vulnerable] 1\n[DefeatDuel]\n- Obrażenia końcowe -80%\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -20\n[EndSkill] Kończy tę turę
737. [Umiejętność wroga [138010] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność wroga [138010] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [138010] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Reuse this Coin (7 times max)</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Ponowne użycie tej monety (maks. 7 razy)</u></b></mark></color>
740. [Umiejętność wroga [138010] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 1
741. [Umiejętność wroga [138110] (ulepszenie 1) — nazwa] Furioso [Crescendo]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].name
   limit: do 40 znaków
   EN: Furioso [Crescendo]
   PL: Furioso [Crescendo]
742. [Umiejętność wroga [138110] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가\n- 합 위력 +10 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien_2Phase] 5당 1씩 감소</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 2개 생성\n- 피해량이 40%만큼 증가하고 최종 위력 +5\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 4, [Binding] 2, [Vulnerable] 2 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 25만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien_2Phase], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 6 [Breath] and +6 [Breath] Count\n- Clash Power +10 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien_2Phase] on self</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 2 Mangs\n- Deal +40% damage; Final Power +5\n\n[WinDuel]\n- Attack End: Inflict 4 [Laceration], 2 [Binding], and 2 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 25 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n[WhenUse]\n- Zyskuje: [Breath] 6, [Breath] (licznik +6)\n- Siła starcia +10 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 5 pkt efektu [KarmaOfIndexRien_2Phase] na sobie</u></b></mark></color>)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 2 Mang\n- Obrażenia +40%, moc końcowa +5\n[WinDuel]\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 4, [Binding] 2, [Vulnerable] 2\n[DefeatDuel]\n- Obrażenia końcowe -80%\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -25\n[EndSkill] Kończy tę turę
743. [Umiejętność wroga [138110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Umiejętność wroga [138110] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Umiejętność wroga [138110] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [Umiejętność wroga [138110] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 740 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Umiejętność wroga [138111] (ulepszenie 1) — nazwa] Furioso [Lacrimosa-Crescendo]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].name
   limit: do 50 znaków
   EN: Furioso [Lacrimosa-Crescendo]
   PL: Furioso [Lacrimosa-Crescendo]
748. [Umiejętność wroga [138111] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 9 얻음, 자신의 [Breath] 횟수 9 증가\n- 합 위력 +15 (자신의 [KarmaOfIndexRien_2Phase] 5당 1씩 감소)\n[WhenUse] 정신력이 0 이상이면, 망 3개 생성\n- 피해량이 60%만큼 증가하고 최종 위력 +8\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 5, [Binding] 3, [Vulnerable] 3 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 30만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien_2Phase], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 9 [Breath] and +9 [Breath] Count\n- Clash Power +15 (Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien_2Phase] on self)\n[WhenUse] At 0+ SP, generate 3 Mangs\n- Deal +60% damage; Final Power +8\n\n[WinDuel]\n- Attack End: Inflict 5 [Laceration], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 30 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n[WhenUse]\n- Zyskuje: [Breath] 9, [Breath] (licznik +9)\n- Siła starcia +15 (maleje o 1 za każde 5 pkt efektu [KarmaOfIndexRien_2Phase] na sobie)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 3 Mang\n- Obrażenia +60%, moc końcowa +8\n[WinDuel]\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 5, [Binding] 3, [Vulnerable] 3\n[DefeatDuel]\n- Obrażenia końcowe -80%\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -30\n[EndSkill] Kończy tę turę
749. [Umiejętność wroga [138111] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Umiejętność wroga [138111] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [Umiejętność wroga [138111] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Umiejętność wroga [138111] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 740 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [Umiejętność wroga [138301] (ulepszenie 1) — nazwa] 설치 미술 제 3호 ‘간이늑골’
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].name
   limit: do 60 znaków
   EN: Installation Art no. 3: Improvised Ribcage
   PL: Instalacja nr 3: “Prowizoryczna klatka żeber”
754. [Umiejętność wroga [138301] (ulepszenie 1) — opis] [CantDuel] [CantChangeTarget]\n레벨이 높은 적 우선 지정\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 대상의 [Laceration] 8당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [WhenUse], [Laceration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [CantDuel] [CantChangeTarget]\nPrioritizes enemy with the highest level\nThis Skill does not trigger Defense Skills\n[WhenUse] Coin Power +1 for every 8 [Laceration] on target (max 2)
   PL: [CantDuel] [CantChangeTarget]\nW pierwszej kolejności obiera za cel wroga o wyższym poziomie\nTa umiejętność nie aktywuje umiejętności obronnych\n[WhenUse] Moc monety +1 za każde 8 punktów efektu [Laceration] celu (maks. 2)
755. [Umiejętność wroga [138301] (ulepszenie 1) — moneta 1, efekt 1 — opis] 이 코인은 체력 피해를 입히지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: This Coin does not deal HP damage
   PL: Ta moneta nie zadaje obrażeń HP
756. [Umiejętność wroga [138301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 정신력 15 회복
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 15 SP on self
   PL: [OnSucceedAttack] Odzyskuje 15 pkt Poczytalności
757. [Umiejętność wroga [138301] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [LivingSpecimenTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LivingSpecimenTheRings] = 신체관극 / Corpus Theater
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings] next turn</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Przełamuje cel i w następnej turze zmienia go w: [LivingSpecimenTheRings]</u></b></mark></color>
758. [Umiejętność wroga [138302] (ulepszenie 1) — nazwa] 해체
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].name
   limit: do 40 znaków
   EN: Anatomize
   PL: Rozbiór
759. [Umiejętność wroga [138302] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Obrażenia końcowe -80%, a obrażenia tej umiejętności nie przełamują celu
760. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
765. [Umiejętność wroga [138302] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 1
766. [Umiejętność wroga [138303] (ulepszenie 1) — nazwa] 재료획득 - 피로 목욕하는 오브제
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].name
   limit: do 60 znaków
   EN: Gather Ingredient - Blood-bathed Objet
   PL: Pozyskanie materiału - objet skąpany we krwi
767. [Umiejętność wroga [138303] (ulepszenie 1) — opis] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: W pierwszej kolejności obiera za cel Teatr Ciał\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Obrażenia końcowe -80%, a obrażenia tej umiejętności nie przełamują celu
768. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultReduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultReduction] = 위력 감소 / Power Down
   EN: [OnSucceedAttack] Inflict 1 [ResultReduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ResultReduction] 1
773. [Umiejętność wroga [138303] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultEnhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [OnSucceedAttack] Gain 1 [ResultEnhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [ResultEnhancement] 1
774. [Umiejętność wroga [138304] (ulepszenie 1) — nazwa] 티비아의 멜로디 - 해체된 것이 해체되지 않은 것을 해체하는 것
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].name
   limit: do 90 znaków
   EN: Tibia's Melody - Anatomization of the Unanatomized by the Anatomized
   PL: Melodia Tibii - rozebrane rozbiera nierozebrane
775. [Umiejętność wroga [138304] (ulepszenie 1) — opis] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [EndSkill], [MineTheRings]
   znaczenie tagów: [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MineTheRings] expires
   PL: W turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia końcowe -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [MineTheRings] znika
776. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 5 SP damage
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
778. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5 SP (once per Skill)
   PL: [OnSucceedAttack] Odzyskuje 5 pkt Poczytalności (1 raz na umiejętność)
779. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
781. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn (once per Skill)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 1 (1 raz na umiejętność)
782. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
784. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn (once per Skill)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp] 1 (1 raz na umiejętność)
785. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [Umiejętność wroga [138304] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [138305] (ulepszenie 1) — nazwa] 우린 피와 살을 사랑해요
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].name
   limit: do 60 znaków
   EN: Oh, How We Love the Flesh and the Blood
   PL: Kochamy krew i ciało
788. [Umiejętność wroga [138305] (ulepszenie 1) — opis] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 8 얻음</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [AttackDmgDown]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>8 [AttackDmgDown]</u></b></mark></color>
   PL: W pierwszej kolejności obiera za cel Uczennicę Serdecznego Palca - Albina\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [AttackDmgDown] 8</u></b></mark></color>
789. [Umiejętność wroga [138305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [138305] (ulepszenie 1) — moneta 1, efekt 2 — opis] 이 코인은 체력 피해를 입히지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 755 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [Umiejętność wroga [138305] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [138305] (ulepszenie 1) — moneta 1, efekt 4 — opis] - 대상이 아군이면 이 효과를 대신하여 다음 턴까지 [AttackUp] 6 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138305].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: - If target is an ally, apply 6 [AttackUp] instead of the effect above
   PL: - Jeśli cel to sojusznik, zamiast tego efektu nakłada do następnej tury: [AttackUp] 6
793. [Umiejętność wroga [138306] (ulepszenie 1) — nazwa] 전시회 주최
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138306].levelList[level=1].name
   limit: do 40 znaków
   EN: Curating the Exhibition
   PL: Kuratorowanie wystawy
794. [Umiejętność wroga [138306] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[SupportProtect] 3 얻음</u></b></mark></color>\n[WhenUse] 공격자의 공격 종료 전까지 공격자가 보유한 [Laceration] 횟수가 감소하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138306].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [SupportProtect], [WhenUse], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Gain 3 [SupportProtect]</u></b></mark></color>\n[WhenUse] The attacker does not lose [Laceration] Count before Attack End
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [SupportProtect] 3</u></b></mark></color>\n[WhenUse] Do końca ataku atakującego jego [Laceration] nie traci licznika
795. [Umiejętność wroga [138307] (ulepszenie 1) — nazwa] 반달리즘은 사절이랍니다
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].name
   limit: do 50 znaków
   EN: Please. Vandalism is Prohibited.
   PL: Wandalizmu prosimy nie uprawiać
796. [Umiejętność wroga [138307] (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 1 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse], [Protection], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nCannot be Staggered before using this Skill\n[WhenUse] Gain 1 [Protection]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [DuelCounter]\nUmiejętność wyłącznie dla efektu [SupportProtect]\nDo użycia tej umiejętności nie ulega przełamaniu\n[WhenUse] Zyskuje: [Protection] 1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
797. [Umiejętność wroga [138307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [Umiejętność wroga [138307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
799. [Umiejętność wroga [138307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 772 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Umiejętność wroga [138307] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 773 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Umiejętność wroga [141704] (ulepszenie 1) — nazwa] 파시아 식사 시간이야
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Eat, Fascia
   PL: Fascia, pora jeść
802. [Umiejętność wroga [141704] (ulepszenie 1) — opis] [DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Końcowe obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
803. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
805. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje 5 pkt obrażeń Poczytalności
809. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 10 회복
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Umiejętność wroga [141704] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [HumanFleshTheRings] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HumanFleshTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HumanFleshTheRings] = 생체 재료 / Corpus Ingredient
   EN: [OnSucceedAttack] Gain 1 [HumanFleshTheRings]
   PL: [OnSucceedAttack] Zyskuje: [HumanFleshTheRings] 1
811. [Umiejętność wroga [141705] (ulepszenie 1) — nazwa] 억압당한 육체의 해방
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].name
   limit: do 50 znaków
   EN: Liberation of the Repressed Flesh
   PL: Wyzwolenie stłamszonego ciała
812. [Umiejętność wroga [141705] (ulepszenie 1) — opis] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [EndSkill], [BoneBladeTheRings]
   znaczenie tagów: [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [BoneBladeTheRings] expires
   PL: W turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia końcowe -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [BoneBladeTheRings] znika
813. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 777 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 778 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 780 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
818. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 783 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 784 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Umiejętność wroga [141705] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [Umiejętność wroga [141706] (ulepszenie 1) — nazwa] 시작된 전시회
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141706].levelList[level=1].name
   limit: do 40 znaków
   EN: The Exhibition Begins
   PL: Wystawa się zaczyna
825. [Umiejętność wroga [141706] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[SupportProtect] 2 얻음</u></b></mark></color>\n[StartBattle] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [SupportProtect], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [Agility] = 신속 / Haste
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u> Gain 2 [SupportProtect]</u></b></mark></color>\n[StartBattle] Gain 1 [Agility] next turn
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [SupportProtect] 2</u></b></mark></color>\n[StartBattle] Zyskuje na następną turę: [Agility] 1
826. [Umiejętność wroga [137903] (ulepszenie 1) — nazwa] 세치오나투라 디 코닐리오
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].name
   limit: do 40 znaków
   EN: Sezionatura di Coniglio
   PL: Sezionatura di Coniglio
827. [Umiejętność wroga [137903] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 기본 위력 + 1 (최대 2)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: At 6+ [Breath], Coin Power +1\n[WhenUse] Base Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[WhenUse] Moc bazowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 2)
828. [Umiejętność wroga [137903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 462 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [Umiejętność wroga [137903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +3)
830. [Umiejętność wroga [137903] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
831. [Umiejętność wroga [137903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
832. [Umiejętność wroga [137908] (ulepszenie 1) — nazwa] 예지
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137908].levelList[level=1].name
   limit: do 40 znaków
   EN: Precognition
   PL: Przewidywanie
833. [Umiejętność wroga [137908] (ulepszenie 1) — opis] 스킬의 모든 코인을 회피 성공할 시, 공격한 대상에게 ‘세치오나투라 디 코닐리오’으로 일방 공격함\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[FutureEyeOn] 수치 3당, 기본 위력 +1</u></b></mark></color>\n[WhenUse] [FullReload] (턴당 1회)\n[OnSucceedEvade] [Breath] 3 얻음 (턴당 2회)\n[OnDefeatEvade] 정신력 5 감소
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=137908].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [FutureEyeOn], [FullReload], [OnSucceedEvade], [Breath], [OnDefeatEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FutureEyeOn] = 예지안 / Eye of Precognition; [FullReload] = 재장전 / Reload; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: Upon successfully evading all Coins on a Skill, use "Sezionatura di Coniglio" as an Unopposed Attack against the attacker\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Base Power +1 for every 3 [FutureEyeOn] Stack</u></b></mark></color>\n[WhenUse] [FullReload] (once per turn)\n[OnSucceedEvade] Gain 3 [Breath] (2 times per turn)\n[OnDefeatEvade] Lose 5 SP
   PL: Po udanym uniku przed wszystkimi monetami umiejętności atakuje napastnika jednostronnie: ‘Sezionatura di Coniglio’\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każde 3 pkt wartości efektu [FutureEyeOn]: moc bazowa +1</u></b></mark></color>\n[WhenUse] Wywołuje: [FullReload] (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] 3 (2 razy na turę)\n[OnDefeatEvade] Poczytalność -5

## [mowe] Wróg / część: Enemies-mowe
- plik gry: `Enemies-mowe.json`

834. [[mowe] Wróg / część [90145] — nazwa] 갈구하는 피주머니 승객
   źródło: Enemies-mowe.json :: dataList[id=90145].name
   limit: do 40 znaków
   EN: Craving Bloodbag Passenger
   PL: Łaknący pasażer-Bukłak Krwi
835. [[mowe] Wróg / część [90145] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90145].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [[mowe] Wróg / część [90146] — nazwa] 난폭한 피주머니 승객
   źródło: Enemies-mowe.json :: dataList[id=90146].name
   limit: do 40 znaków
   EN: Violent Bloodbag Passenger
   PL: Brutalny pasażer-Bukłak Krwi
837. [[mowe] Wróg / część [90146] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90146].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [[mowe] Wróg / część [90147] — nazwa] 저돌적인 피주머니 승객
   źródło: Enemies-mowe.json :: dataList[id=90147].name
   limit: do 50 znaków
   EN: Aggressive Bloodbag Passenger
   PL: Szarżujący pasażer-Bukłak Krwi
839. [[mowe] Wróg / część [90147] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90147].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [[mowe] Wróg / część [90148] — nazwa] 무자비한 피주머니 정리 요원
   źródło: Enemies-mowe.json :: dataList[id=90148].name
   limit: do 50 znaków
   EN: Merciless Bloodbag Cleanup Agent
   PL: Bezlitosny agent porządkowy-Bukłak Krwi
841. [[mowe] Wróg / część [90148] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90148].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [[mowe] Wróg / część [90149] — nazwa] 맹렬한 피주머니 정리 요원
   źródło: Enemies-mowe.json :: dataList[id=90149].name
   limit: do 40 znaków
   EN: Feral Bloodbag Cleanup Agent
   PL: Zażarty agent porządkowy-Bukłak Krwi
843. [[mowe] Wróg / część [90149] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90149].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [[mowe] Wróg / część [90150] — nazwa] 굶주린 피주머니 정리 요원
   źródło: Enemies-mowe.json :: dataList[id=90150].name
   limit: do 50 znaków
   EN: Hungering Bloodbag Cleanup Agent
   PL: Wygłodniały agent porządkowy-Bukłak Krwi
845. [[mowe] Wróg / część [90150] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90150].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [[mowe] Wróg / część [90151] — nazwa] 피주머니 의체 해결사
   źródło: Enemies-mowe.json :: dataList[id=90151].name
   limit: do 40 znaków
   EN: Bloodbag Prosthetic Fixer
   PL: Fikser z protezą-Bukłak Krwi
847. [[mowe] Wróg / część [90151] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=90151].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [[mowe] Wróg / część [91018] — nazwa] 사샤
   źródło: Enemies-mowe.json :: dataList[id=91018].name
   limit: do 40 znaków
   EN: Sasha
   PL: Sasha
849. [[mowe] Wróg / część [91018] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=91018].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [[mowe] Wróg / część [8350] — nazwa] 카세티
   źródło: Enemies-mowe.json :: dataList[id=8350].name
   limit: do 40 znaków
   EN: Cassetti
   PL: Cassetti
851. [[mowe] Wróg / część [8350] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=8350].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [[mowe] Wróg / część [835001] — nazwa] 몸통
   źródło: Enemies-mowe.json :: dataList[id=835001].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
853. [[mowe] Wróg / część [835001] — opis] 본체
   źródło: Enemies-mowe.json :: dataList[id=835001].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mowe] Dymek bojowy: BattleSpeechBubbleDlg_mowe
- plik gry: `BattleSpeechBubbleDlg_mowe.json`

854. [[mowe] Dymek bojowy [6SV-009-002] — opis] 카세티 피격시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-009-002].desc
   limit: do 120 znaków
   EN: 카세티 피격시
   PL: Cassetti: po przyjęciu ciosu
855. [[mowe] Dymek bojowy [6SV-009-002] — kwestia] 젠장, 젠장!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-009-002].dlg
   limit: do 120 znaków
   EN: Curses, curses!
   PL: Cholera, cholera!
856. [[mowe] Dymek bojowy [6SV-009-002-01] — opis] 카세티 피격시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-009-002-01].desc
   (powtórzenie elementu 854 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [[mowe] Dymek bojowy [6SV-009-002-01] — kwestia] 젠장, 젠장!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-009-002-01].dlg
   (powtórzenie elementu 855 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [[mowe] Dymek bojowy [6SV-010-001] — opis] 카세티 공격시_1
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-001].desc
   limit: do 120 znaków
   EN: 카세티 공격시_1
   PL: Cassetti: atak 1
859. [[mowe] Dymek bojowy [6SV-010-001] — kwestia] 흐핫, 꿇어라!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-001].dlg
   limit: do 120 znaków
   EN: Hah! Kneel!
   PL: Ha, na kolana!
860. [[mowe] Dymek bojowy [6SV-010-002] — opis] 카세티 공격시_2
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-002].desc
   limit: do 120 znaków
   EN: 카세티 공격시_2
   PL: Cassetti: atak 2
861. [[mowe] Dymek bojowy [6SV-010-002] — kwestia] 그래, 분수에 맞게 굴어…
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-002].dlg
   limit: do 120 znaków
   EN: That's it, know your place...
   PL: Tak, znaj swoje miejsce…
862. [[mowe] Dymek bojowy [6SV-010-003-01] — opis] 카세티 공격시_3
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-003-01].desc
   limit: do 120 znaków
   EN: 카세티 공격시_3
   PL: Cassetti: atak 3
863. [[mowe] Dymek bojowy [6SV-010-003-01] — kwestia] 됐어! 아, 아니야? 오… 오지마!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-010-003-01].dlg
   limit: do 120 znaków
   EN: I have you! N-no? S-stay back!
   PL: Mam cię! N-nie? N-nie podchodź!
864. [[mowe] Dymek bojowy [6SV-011-001] — opis] 카세티가 전투 중 등장할 때
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-011-001].desc
   limit: do 120 znaków
   EN: 카세티가 전투 중 등장할 때
   PL: Gdy Cassetti pojawia się w trakcie walki
865. [[mowe] Dymek bojowy [6SV-011-001] — kwestia] 왕국의 주인 앞에 예를 갖춰라!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-011-001].dlg
   limit: do 120 znaków
   EN: Bow before the master of the kingdom!
   PL: Okażcie szacunek panu królestwa!
866. [[mowe] Dymek bojowy [6SV-011-002] — opis] 카세티가 전투 중 등장할 때
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-011-002].desc
   (powtórzenie elementu 864 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
867. [[mowe] Dymek bojowy [6SV-011-002] — kwestia] 반역의 죄는 처형이 마땅하리라!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-011-002].dlg
   limit: do 120 znaków
   EN: The crime of treason deserves death!
   PL: Za zdradę należy się śmierć!
868. [[mowe] Dymek bojowy [6SV-012] — opis] 카세티 등장 턴
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-012].desc
   limit: do 120 znaków
   EN: 카세티 등장 턴
   PL: Tura pojawienia się Cassettiego
869. [[mowe] Dymek bojowy [6SV-012] — kwestia] 소란 떨지 않고… 흣, 할 수 있어… 모조리 죽여서 조용히 만드는 거야.
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-012].dlg
   limit: do 120 znaków
   EN: N-no need to fret... Khh! I can do this... They will be quiet once I slaughter them all.
   PL: Bez paniki… kh, dam radę… wybiję wszystkich i zrobi się cicho.
870. [[mowe] Dymek bojowy [6SV-013-001] — opis] 카세티 나는… 이 행진의… 왕자이다…! 사용 시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-013-001].desc
   limit: do 120 znaków
   EN: 카세티 나는… 이 행진의… 왕자이다…! 사용 시
   PL: Cassetti: przy użyciu ‘Jestem… księciem… tej parady…!’
871. [[mowe] Dymek bojowy [6SV-013-001] — kwestia] 이 행진을 끝내고… 나는 진정한 왕으로! 군림하는 것이다!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-013-001].dlg
   limit: do 120 znaków
   EN: Once this march ends... I shall rise a King! To reign over all!
   PL: Gdy skończę ten pochód… stanę się prawdziwym królem! Będę panował!
872. [[mowe] Dymek bojowy [6SV-013-002] — opis] 카세티 나는… 이 행진의… 왕자이다…! 사용 시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-013-002].desc
   (powtórzenie elementu 870 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [[mowe] Dymek bojowy [6SV-013-002] — kwestia] 보아라…! 이것이 진정한, 왕자의 행진이다!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-013-002].dlg
   limit: do 120 znaków
   EN: Observe...! For this is the true march of the Prince!
   PL: Patrzcie…! Oto prawdziwy pochód księcia!
874. [[mowe] Dymek bojowy [6SV-014] — opis] 카세티 나는… 이 행진의… 왕자이다…! 사용 후 다음 턴
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-014].desc
   limit: do 120 znaków
   EN: 카세티 나는… 이 행진의… 왕자이다…! 사용 후 다음 턴
   PL: Cassetti: tura po użyciu ‘Jestem… księciem… tej parady…!’
875. [[mowe] Dymek bojowy [6SV-014] — kwestia] 너무 아프지만… 너무 기대 되는군… 이 힘이 어디까지…!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-014].dlg
   limit: do 120 znaków
   EN: It hurts so... But I desire to see... the extent of this power!
   PL: Strasznie boli… ale jestem ciekaw… jak daleko sięga ta moc…!
876. [[mowe] Dymek bojowy [6SV-015] — opis] 사샤 등장 시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-015].desc
   limit: do 120 znaków
   EN: 사샤 등장 시
   PL: Gdy pojawia się Sasha
877. [[mowe] Dymek bojowy [6SV-015] — kwestia] 왜 알아듣지 못하는지, 하… 피주머니로써 우월해지는 것인데!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-015].dlg
   limit: do 120 znaków
   EN: Don't they understand? Hah... becoming Bloodbags'll be an improvement, an ascension!
   PL: Czemu oni nie rozumieją, ech… Zostać Bukłakiem Krwi to przecież awans!
878. [[mowe] Dymek bojowy [6SV-017_2] — opis] 사샤 스킬 사용시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-017_2].desc
   limit: do 120 znaków
   EN: 사샤 스킬 사용시
   PL: Sasha: przy użyciu umiejętności
879. [[mowe] Dymek bojowy [6SV-017_2] — kwestia] 모자란 피를 채우자고!!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-017_2].dlg
   limit: do 120 znaków
   EN: Let's get some more blood!!
   PL: Uzupełnijmy brakującą krew!!
880. [[mowe] Dymek bojowy [6SV-017_2-02] — opis] 사샤 스킬 사용시
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-017_2-02].desc
   (powtórzenie elementu 878 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
881. [[mowe] Dymek bojowy [6SV-017_2-02] — kwestia] 모자란 피를 채우자고, 하하하…!
   źródło: BattleSpeechBubbleDlg_mowe.json :: dataList[id=6SV-017_2-02].dlg
   limit: do 120 znaków
   EN: Let's get some more blood, ha ha ha...!
   PL: Uzupełnijmy brakującą krew, ha, ha, ha…!

## [mowe] Umiejętności wrogów / Anomalii — Skills_Abnormality-mowe
- grupa rozdziału/trybu: `mowe` · plik: `Skills_Abnormality-mowe.json`

882. [Umiejętność wroga [835001] (ulepszenie 1) — nazwa] 조아려라
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835001].levelList[level=1].name
   limit: do 40 znaków
   EN: Grovel Before Me
   PL: Padnij na twarz
883. [Umiejętność wroga [835001] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Clash Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: siła starcia +1
884. [Umiejętność wroga [835001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
885. [Umiejętność wroga [835002] (ulepszenie 1) — nazwa] 하찮은 것
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835002].levelList[level=1].name
   limit: do 40 znaków
   EN: Pathetic One
   PL: Marny pyłku
886. [Umiejętność wroga [835002] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835002].levelList[level=1].desc
   (powtórzenie elementu 883 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [835002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
888. [Umiejętność wroga [835003] (ulepszenie 1) — nazwa] 저리 가... 저리 가...!
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835003].levelList[level=1].name
   limit: do 40 znaków
   EN: Go... Go Away...!
   PL: Odejdź… Odejdź…!
889. [Umiejętność wroga [835003] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1\n[WhenUse] 대상의 [Laceration] 횟수당, 피해량 +5% (최대 20%)
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835003].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Clash Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the target (max 20%)
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: siła starcia +1\n[WhenUse] Obrażenia +5% za każdy punkt licznika efektu [Laceration] celu (maks. 20%)
890. [Umiejętność wroga [835003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여. [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8 (licznik +2)
891. [Umiejętność wroga [835004] (ulepszenie 1) — nazwa] 퍼레이드의 왕자
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].name
   limit: do 40 znaków
   EN: The Parade's Prince
   PL: Książę parady
892. [Umiejętność wroga [835004] (ulepszenie 1) — opis] [StartBattle] [Laceration]을 가진 대상만큼 가중치 증가 (최대 5)\n[WhenUse] 대상의 [Laceration]이 4 이상이면, 기본 위력 +1\n[WhenUse] 대상의 [Laceration] 횟수가 3 이상이면, 코인 위력 +1\n[DefeatDuel] [KeptBlood] 1 감소
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration], [WhenUse], [DefeatDuel], [KeptBlood]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [StartBattle] Gain Atk Weight equal to the number of targets with [Laceration] (max 5)\n[WhenUse] If target has 4+ [Laceration], Base Power +1\n[WhenUse] If target has 3+ [Laceration] Count, Coin Power +1\n[DefeatDuel] Lose 1 [KeptBlood]
   PL: [StartBattle] Waga ataku rośnie o liczbę celów z efektem [Laceration] (maks. 5)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc bazowa +1\n[WhenUse] Jeśli [Laceration] celu ma licznik co najmniej 3: moc monety +1\n[DefeatDuel] [KeptBlood]: -1
893. [Umiejętność wroga [835004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
894. [Umiejętność wroga [835004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
895. [Umiejętność wroga [835004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Umiejętność wroga [835004] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835004].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
897. [Umiejętność wroga [835005] (ulepszenie 1) — nazwa] 피... 피... 피...!
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood... Blood... Blood...!
   PL: Krew… krew… krew…!
898. [Umiejętność wroga [835005] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 8 이상이면, 코인 위력 +1\n[DefeatDuel] [KeptBlood] 1 감소
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel], [KeptBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [WhenUse] If target has 8+ [Laceration], Coin Power +1\n[DefeatDuel] Lose 1 [KeptBlood]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 8: moc monety +1\n[DefeatDuel] [KeptBlood]: -1
899. [Umiejętność wroga [835005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +3)
900. [Umiejętność wroga [835005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10 이상이면, 다음 코인 피해량 +20%
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 10+ [Laceration], the next Coin deals +20% damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 10: obrażenia następnej monety +20%
901. [Umiejętność wroga [835005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [KeptBlood] 1 얻음
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [KeptBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [OnSucceedAttack] Gain 1 [KeptBlood]
   PL: [OnSucceedAttack] Zyskuje: [KeptBlood] 1
902. [Umiejętność wroga [835005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
903. [Umiejętność wroga [835006] (ulepszenie 1) — nazwa] 날 내버려둬...!
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835006].levelList[level=1].name
   limit: do 40 znaków
   EN: Leave Me Alone...!
   PL: Zostawcie mnie…!
904. [Umiejętność wroga [835006] (ulepszenie 1) — opis] [WhenUseEvade] 대상의 [Laceration] 횟수당 기본 위력 +1 (최대 4)
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835006].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUseEvade], [Laceration]
   znaczenie tagów: [WhenUseEvade] = [회피 사용시] / [On Evade Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUseEvade] Base Power +1 for every [Laceration] Count on the target (max 4)
   PL: [WhenUseEvade] Moc bazowa +1 za każdy punkt licznika efektu [Laceration] celu (maks. 4)
905. [Umiejętność wroga [835007] (ulepszenie 1) — nazwa] 나는... 이 행진의... 왕자이다...!
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].name
   limit: do 60 znaków
   EN: I Am... The Prince... of the Parade...!
   PL: Jestem… księciem… tej parady…!
906. [Umiejętność wroga [835007] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 경혈[TabExplain]식 글레이브의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함.
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [TabExplain], [EndSkill], [KeptBlood]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [CantDuel]\n[WhenUse] Double the amount healed by Hardblood[TabExplain] Glaive\n[WhenUse] Reset SP to 0\n[EndSkill] Gain 10 [KeptBlood]\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] Leczenie Glewii Twardej Krwi[TabExplain] jest podwojone\n[WhenUse] Poczytalność spada do 0\n[EndSkill] Zyskuje: [KeptBlood] 10\nW tej turze nie ulega przełamaniu, a po użyciu tej umiejętności kończy turę.
907. [Umiejętność wroga [835007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +1)
908. [Umiejętność wroga [835007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 907 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
909. [Umiejętność wroga [835007] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 907 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Umiejętność wroga [835007] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 907 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Umiejętność wroga [835008] (ulepszenie 1) — nazwa] 절대... 돌아가지 않아...!
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].name
   limit: do 50 znaków
   EN: I'm... Never... Going Back...!
   PL: Nigdy… nie wrócę…!
912. [Umiejętność wroga [835008] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Laceration] 5당, 합 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [Laceration] 횟수 4 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수당, 피해량 +5% (최대 20%)\n[WhenUse] 경혈[TabExplain]식 글레이브의 회복 효과가 2배로 적용됨\n[EndSkill] [KeptBlood] 10 얻음
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [TabExplain], [EndSkill], [KeptBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [WhenUse] Clash Power +1 for every 5 [Laceration] on the main target (max 3)\n[WhenUse] If the main target has 4+ [Laceration], Coin Power +1\n[WhenUse] Deal +5% damage for every [Laceration] on the main target (max 20%)\n[WhenUse] Double the amount healed by Hardblood[TabExplain] Glaive\n[EndSkill] Gain 10 [KeptBlood]
   PL: [WhenUse] Siła starcia +1 za każde 5 pkt efektu [Laceration] głównego celu (maks. 3)\n[WhenUse] Jeśli [Laceration] głównego celu ma licznik co najmniej 4: moc monety +1\n[WhenUse] Obrażenia +5% za każdy punkt licznika efektu [Laceration] głównego celu (maks. 20%)\n[WhenUse] Leczenie Glewii Twardej Krwi[TabExplain] jest podwojone\n[EndSkill] Zyskuje: [KeptBlood] 10
913. [Umiejętność wroga [835008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)
914. [Umiejętność wroga [835008] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 913 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [835008] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 913 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
916. [Umiejętność wroga [835008] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835008].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 913 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mowe] Umiejętności wrogów / Anomalii — Skills_Enemy-mowe
- grupa rozdziału/trybu: `mowe` · plik: `Skills_Enemy-mowe.json`

917. [Umiejętność wroga [9014501] (ulepszenie 1) — nazwa] 경화된 팔
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014501].levelList[level=1].name
   limit: do 40 znaków
   EN: Coagulated Arm
   PL: Stwardniałe ramię
918. [Umiejętność wroga [9014501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Umiejętność wroga [9014502] (ulepszenie 1) — nazwa] 경혈식 강화 찌르기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014502].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Jag
   PL: Wzmocnione pchnięcie Twardej Krwi
920. [Umiejętność wroga [9014502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Umiejętność wroga [9014502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
922. [Umiejętność wroga [9014503] (ulepszenie 1) — nazwa] 혈액 수집
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].name
   limit: do 40 znaków
   EN: Collecting Blood
   PL: Zbieranie krwi
923. [Umiejętność wroga [9014503] (ulepszenie 1) — opis] 대상의 [Laceration]이 10 이상이면, 피해량 +20%
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 10+ [Laceration], deal +20% damage
   PL: Jeśli [Laceration] celu wynosi co najmniej 10: obrażenia +20%
924. [Umiejętność wroga [9014503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
925. [Umiejętność wroga [9014503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Umiejętność wroga [9014503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Absorb up to 10 [Laceration] Potency from the target and heal ([Laceration] Potency absorbed x 2)% HP (this effect does not lower the target's [Laceration] Potency under 1)
   PL: [OnSucceedAttack] Wchłania z celu do 10 pkt mocy efektu [Laceration] i odzyskuje HP równe (wchłonięta moc x 2)% maks. HP (moc efektu [Laceration] nie spada poniżej 1)
927. [Umiejętność wroga [9014503] (ulepszenie 1) — moneta 3, efekt 1 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014503].levelList[level=1].coinlist[#2].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Absorb [Laceration] on target to heal
   PL: [OnSucceedAttack] Wchłania efekt [Laceration] celu i odzyskuje HP
928. [Umiejętność wroga [9014504] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014504].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
929. [Umiejętność wroga [9014504] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Base Power +1 for every 3 [Laceration] Count on self (max 2)
   PL: [WhenUse] Moc bazowa +1 za każde 3 pkt licznika efektu [Laceration] na sobie (maks. 2)
930. [Umiejętność wroga [9014504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Umiejętność wroga [9014601] (ulepszenie 1) — nazwa] 경화된 팔
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014601].levelList[level=1].name
   (powtórzenie elementu 917 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Umiejętność wroga [9014601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [9014602] (ulepszenie 1) — nazwa] 경혈식 강화 베기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014602].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Slice
   PL: Wzmocnione cięcie Twardej Krwi
934. [Umiejętność wroga [9014602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Umiejętność wroga [9014602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Umiejętność wroga [9014603] (ulepszenie 1) — nazwa] 혈액 수집
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].name
   (powtórzenie elementu 922 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [Umiejętność wroga [9014603] (ulepszenie 1) — opis] 대상의 [Laceration]이 10 이상이면, 피해량 +20%
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Umiejętność wroga [9014603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
939. [Umiejętność wroga [9014603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [Umiejętność wroga [9014603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Umiejętność wroga [9014603] (ulepszenie 1) — moneta 3, efekt 1 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014603].levelList[level=1].coinlist[#2].coindescs[#0].summary
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Umiejętność wroga [9014604] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014604].levelList[level=1].name
   (powtórzenie elementu 928 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Umiejętność wroga [9014604] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014604].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Umiejętność wroga [9014604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Umiejętność wroga [9014701] (ulepszenie 1) — nazwa] 경화된 팔
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014701].levelList[level=1].name
   (powtórzenie elementu 917 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [Umiejętność wroga [9014701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [Umiejętność wroga [9014701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
948. [Umiejętność wroga [9014702] (ulepszenie 1) — nazwa] 경혈식 강화 타격
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014702].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Strike
   PL: Wzmocnione uderzenie Twardej Krwi
949. [Umiejętność wroga [9014702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Umiejętność wroga [9014702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
951. [Umiejętność wroga [9014703] (ulepszenie 1) — nazwa] 혈액 수집
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].name
   (powtórzenie elementu 922 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Umiejętność wroga [9014703] (ulepszenie 1) — opis] 대상의 [Laceration]이 10 이상이면, 피해량 +20%
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
953. [Umiejętność wroga [9014703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [Umiejętność wroga [9014703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Umiejętność wroga [9014703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Umiejętność wroga [9014703] (ulepszenie 1) — moneta 3, efekt 1 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014703].levelList[level=1].coinlist[#2].coindescs[#0].summary
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Umiejętność wroga [9014704] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014704].levelList[level=1].name
   (powtórzenie elementu 928 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Umiejętność wroga [9014704] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014704].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Umiejętność wroga [9014704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
960. [Umiejętność wroga [9014801] (ulepszenie 1) — nazwa] 절단
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014801].levelList[level=1].name
   limit: do 40 znaków
   EN: Rip
   PL: Odcięcie
961. [Umiejętność wroga [9014801] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +2)
962. [Umiejętność wroga [9014801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)
963. [Umiejętność wroga [9014801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Umiejętność wroga [9014802] (ulepszenie 1) — nazwa] 찍어내리기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab Down
   PL: Dźgnięcie w dół
965. [Umiejętność wroga [9014802] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +5 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +5)
966. [Umiejętność wroga [9014802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [Umiejętność wroga [9014802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Umiejętność wroga [9014802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Umiejętność wroga [9014802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [9014803] (ulepszenie 1) — nazwa] 경혈식 무기 강화
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Weapon
   PL: Broń Twardej Krwi
971. [Umiejętność wroga [9014803] (ulepszenie 1) — opis] [WhenUse] 보유한 [Charge] 횟수를 전부 소모하고, 최대 체력의 2 x (15 - 소모한 [Charge] 횟수)% 만큼 체력을 소모하여 코인 위력 +2
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume all [Charge] Count on self and consume 2(15 - [Charge] Count consumed)% HP to gain Coin Power +2
   PL: [WhenUse] Zużywa cały licznik efektu [Charge] oraz HP równe 2 x (15 - zużyty licznik)% maks. HP; moc monety +2
972. [Umiejętność wroga [9014803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
973. [Umiejętność wroga [9014803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 6 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 6
974. [Umiejętność wroga [9014803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Umiejętność wroga [9014803] (ulepszenie 1) — moneta 2, efekt 2 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014803].levelList[level=1].coinlist[#1].coindescs[#1].summary
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Umiejętność wroga [9014804] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014804].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
977. [Umiejętność wroga [9014804] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014804].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Umiejętność wroga [9014901] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014901].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrust
   PL: Pchnięcie
979. [Umiejętność wroga [9014901] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014901].levelList[level=1].desc
   (powtórzenie elementu 961 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Umiejętność wroga [9014901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Umiejętność wroga [9014901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [Umiejętność wroga [9014902] (ulepszenie 1) — nazwa] 베어가르기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].name
   limit: do 40 znaków
   EN: Cleave
   PL: Rozcięcie
983. [Umiejętność wroga [9014902] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].desc
   (powtórzenie elementu 965 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Umiejętność wroga [9014902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Umiejętność wroga [9014902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Umiejętność wroga [9014902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Umiejętność wroga [9014902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
988. [Umiejętność wroga [9014903] (ulepszenie 1) — nazwa] 경혈식 무기 강화
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].name
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Umiejętność wroga [9014903] (ulepszenie 1) — opis] [WhenUse] 보유한 [Charge] 횟수를 전부 소모하고, 최대 체력의 2 x (15 - 소모한 [Charge] 횟수)% 만큼 체력을 소모하여 코인 위력 +2
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Umiejętność wroga [9014903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 972 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [9014903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
992. [Umiejętność wroga [9014903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Umiejętność wroga [9014903] (ulepszenie 1) — moneta 2, efekt 1 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014903].levelList[level=1].coinlist[#1].coindescs[#0].summary
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Umiejętność wroga [9014904] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014904].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
995. [Umiejętność wroga [9014904] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9014904].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
996. [Umiejętność wroga [9015001] (ulepszenie 1) — nazwa] 창 휘두르기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015001].levelList[level=1].name
   limit: do 40 znaków
   EN: Spear Swing
   PL: Zamach włócznią
997. [Umiejętność wroga [9015001] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015001].levelList[level=1].desc
   (powtórzenie elementu 961 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Umiejętność wroga [9015001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [9015001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Umiejętność wroga [9015001] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015001].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [Umiejętność wroga [9015002] (ulepszenie 1) — nazwa] 상처 헤집기
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear Up Wound
   PL: Rozdrapanie rany
1002. [Umiejętność wroga [9015002] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].desc
   (powtórzenie elementu 965 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
1005. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Umiejętność wroga [9015002] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015002].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Umiejętność wroga [9015003] (ulepszenie 1) — nazwa] 경혈식 무기 강화
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].name
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [Umiejętność wroga [9015003] (ulepszenie 1) — opis] [WhenUse] 보유한 [Charge] 횟수를 전부 소모하고, 최대 체력의 2 x (15 - 소모한 [Charge] 횟수)% 만큼 체력을 소모하여 코인 위력 +2
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [Umiejętność wroga [9015003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 972 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Umiejętność wroga [9015003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [9015003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 3 부여.
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 3 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 3
1014. [Umiejętność wroga [9015003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력을 최대 10까지 흡수하여 최대 체력의 (흡수한 [Laceration] 위력 x 2)%만큼 체력 회복 ([Laceration] 위력은 1 미만으로 감소하지 않음)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [9015003] (ulepszenie 1) — moneta 2, efekt 2 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]을 흡수하여 체력 회복
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015003].levelList[level=1].coinlist[#1].coindescs[#1].summary
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Umiejętność wroga [9015004] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015004].levelList[level=1].name
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1017. [Umiejętność wroga [9015004] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015004].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Umiejętność wroga [9015101] (ulepszenie 1) — nazwa] 의체 가동
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015101].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate Prosthesis
   PL: Aktywacja protezy
1019. [Umiejętność wroga [9015101] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수를 5 소모하여 [AttackUp] 3을 얻음
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge], [AttackUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [WhenUse] At 10+ [Charge] Count, consume 5 [Charge] Count to gain 3 [AttackUp]
   PL: [WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10: zużywa: [Charge] (licznik 5), by zyskać: [AttackUp] 3
1020. [Umiejętność wroga [9015101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [9015102] (ulepszenie 1) — nazwa] 작살 표식
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015102].levelList[level=1].name
   limit: do 40 znaków
   EN: Harpoon Mark
   PL: Znacznik harpuna
1022. [Umiejętność wroga [9015102] (ulepszenie 1) — opis] [StartBattle] 자신의 [Charge] 횟수가 5 미만이면, 자신의 [Charge] 횟수 5, [Laceration] 횟수 3 증가하고, [Vulnerable] 1을 얻음\n[WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수를 5 소모하여 [AttackUp] 3을 얻음
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015102].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Charge], [Laceration], [Vulnerable], [WhenUse], [AttackUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile; [WhenUse] = [사용시] / [On Use]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [StartBattle] At 5- [Charge] Count, gain 5 [Charge] Count, 3 [Laceration] Count, and 1 [Vulnerable]\n[WhenUse] At 10+ [Charge] Count, consume 5 [Charge] Count to gain 3 [AttackUp]
   PL: [StartBattle] Jeśli [Charge] na sobie ma licznik poniżej 5: zyskuje: [Charge] (licznik +5), [Laceration] (licznik +3), [Vulnerable] 1\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10: zużywa: [Charge] (licznik 5), by zyskać: [AttackUp] 3
1023. [Umiejętność wroga [9015102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Umiejętność wroga [9015102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Umiejętność wroga [9015102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [9015103] (ulepszenie 1) — nazwa] 경혈식 강화 작살
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Harpoon
   PL: Harpun Twardej Krwi
1027. [Umiejętność wroga [9015103] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 10 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 10% HP on self to gain +10 [Charge] Count
   PL: [WhenUse] Zużywa HP równe 10% maks. HP i zyskuje: [Charge] (licznik +10)
1028. [Umiejętność wroga [9015103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Umiejętność wroga [9015103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여.
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
1030. [Umiejętność wroga [9015103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가.
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count.
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
1031. [Umiejętność wroga [9015103] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015103].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2
1032. [Umiejętność wroga [9015104] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015104].levelList[level=1].name
   (powtórzenie elementu 928 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Umiejętność wroga [9015104] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9015104].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Umiejętność wroga [9101801] (ulepszenie 1) — nazwa] 의체 가동
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101801].levelList[level=1].name
   (powtórzenie elementu 1018 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [9101801] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101801].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 10+ [Charge] Count, consume 3 [Charge] Count to gain Coin Power +1\n[WhenUse] At 15+ [Charge] Count, consume 3 additional [Charge] Count to deal +20% damage\n[WhenUse] At 5- [Charge] Count, lose 10% HP and gain +5 [Charge] Count
   PL: [WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10: zużywa: [Charge] (licznik 3) i moc monety +1\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 15: zużywa dodatkowo: [Charge] (licznik 3) i obrażenia +20%\n[WhenUse] Jeśli [Charge] na sobie ma licznik poniżej 5: HP -10% maks. HP i [Charge]: licznik +5
1036. [Umiejętność wroga [9101801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [9101801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [9101802] (ulepszenie 1) — nazwa] 경혈식 혈액 역류
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Reflux
   PL: Cofnięcie krwi Twardej Krwi
1039. [Umiejętność wroga [9101802] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].desc
   (powtórzenie elementu 1035 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1031 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [9101802] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101802].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [9101803] (ulepszenie 1) — nazwa] 생체 에너지 전환식 충전
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].name
   limit: do 40 znaków
   EN: Bioenergy Conversion Charge
   PL: Ładowanie z konwersji bioenergii
1047. [Umiejętność wroga [9101803] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 10% HP on self to gain +15 [Charge] Count
   PL: [WhenUse] Zużywa HP równe 10% maks. HP i zyskuje: [Charge] (licznik +15)
1048. [Umiejętność wroga [9101803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Umiejętność wroga [9101803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [9101803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 972 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1051. [Umiejętność wroga [9101803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Umiejętność wroga [9101803] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101803].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 2
1053. [Umiejętność wroga [9101804] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101804].levelList[level=1].name
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [9101804] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101804].levelList[level=1].desc
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1055. [Umiejętność wroga [9101805] (ulepszenie 1) — nazwa] 경혈식 혈액 이전
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101805].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Transfusion
   PL: Transfuzja Twardej Krwi
1056. [Umiejętność wroga [9101805] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 5 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101805].levelList[level=1].desc
   (powtórzenie elementu 1035 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1057. [Umiejętność wroga [9101805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [9101805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [9101805] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [9101806] (ulepszenie 1) — nazwa] 생체 에너지 전환식 재충전
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].name
   limit: do 50 znaków
   EN: Bioenergy Conversion Recharge
   PL: Doładowanie z konwersji bioenergii
1061. [Umiejętność wroga [9101806] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].desc
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 1
1064. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1066. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 972 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1067. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1068. [Umiejętność wroga [9101806] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-mowe.json :: dataList[id=9101806].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 1052 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [mowe] Pasywka wroga: Passives_Abnormality-mowe
- plik gry: `Passives_Abnormality-mowe.json`

1069. [[mowe] Pasywka wroga [835001] — nazwa] 머금은 피
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835001].name
   limit: do 40 znaków
   EN: Stored Blood
   PL: Zatrzymana Krew
1070. [[mowe] Pasywka wroga [835001] — opis] 턴 종료 시 [KeptBlood] 수치에 따라\n- 5 이하라면, 매 턴마다 (6 - 수치)만큼 다음 턴에 [Binding] 1, [Vulnerable] 1, [AttackDown] 1씩 얻음\n- 5 초과라면, 매 턴마다 (수치 - 5)만큼 다음 턴에 [AttackUp] 2, [DefenseUp] 2씩 얻음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835001].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [KeptBlood], [Binding], [Vulnerable], [AttackDown], [AttackUp], [DefenseUp]
   znaczenie tagów: [KeptBlood] = 머금은 피 / Stored Blood; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: At Turn End, depending on the [KeptBlood] Stack on self:\n- At 5 or fewer Stack: gain 1 [Binding], 1 [Vulnerable], and 1 [AttackDown] next turn for every (6 - Stack)\n- At more than 5 Stack: gain 2 [AttackUp] and 2 [DefenseUp] next turn for every (Stack - 5)
   PL: Na koniec tury, zależnie od wartości efektu [KeptBlood]:\n- Przy 5 lub mniej: co turę zyskuje na następną turę po [Binding] 1, [Vulnerable] 1, [AttackDown] 1 za każdy punkt różnicy (6 - wartość)\n- Powyżej 5: co turę zyskuje na następną turę po [AttackUp] 2, [DefenseUp] 2 za każdy punkt różnicy (wartość - 5)
1071. [[mowe] Pasywka wroga [835002] — nazwa] 피가 떨어져서는 안 돼
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835002].name
   limit: do 40 znaków
   EN: Must Retain Blood
   PL: Nie wolno stracić krwi
1072. [[mowe] Pasywka wroga [835002] — opis] [KeptBlood]가 처음으로 0이 되었을 때 패턴 변경\n나는... 이 행진의... 왕자이다...!를 사용할 때, 속도가 10으로 고정됨
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835002].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [KeptBlood]
   znaczenie tagów: [KeptBlood] = 머금은 피 / Stored Blood
   EN: Gains a new pattern when [KeptBlood] reaches 0 for the first time\nFix this unit's speed to 10 when using the Skill 'I Am... The Prince... of the Parade...!'
   PL: Gdy [KeptBlood] po raz pierwszy spadnie do 0, zmienia się wzorzec\nPrzy użyciu ‘Jestem… księciem… tej parady…!’ szybkość wynosi stale 10
1073. [[mowe] Pasywka wroga [835003] — nazwa] 왕자의 발악
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835003].name
   limit: do 40 znaków
   EN: The Prince's Frenzy
   PL: Szał księcia
1074. [[mowe] Pasywka wroga [835003] — opis] 현재 체력이 최대 체력의 30%가 되었을 때, [BloodyCrave]를 얻음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloodyCrave]
   znaczenie tagów: [BloodyCrave] = 핏빛 갈구 / Bloodtinged Craving
   EN: When this unit reaches 30% HP, gain [BloodyCrave]
   PL: Gdy obecne HP spadnie do 30% maks. HP, zyskuje: [BloodyCrave]
1075. [[mowe] Pasywka wroga [835004] — nazwa] 경혈식 글레이브
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835004].name
   limit: do 40 znaków
   EN: Hardblood Glaive
   PL: Glewia Twardej Krwi
1076. [[mowe] Pasywka wroga [835004] — opis] [Laceration] 위력과 횟수의 합이 가장 높은 대상 우선 공격\n공격 적중시 대상에게 [Laceration]이 있으면, 최대 체력의 2%만큼 체력 회복
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835004].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Prioritizes targets with the highest sum of [Laceration] Potency and Count\nOn Hit, if the target has [Laceration], heal 2% HP
   PL: Atakuje najpierw cel z najwyższą sumą mocy i licznika efektu [Laceration]\nPrzy trafieniu: jeśli cel ma efekt [Laceration], odzyskuje HP równe 2% maks. HP
1077. [[mowe] Pasywka wroga [835005] — nazwa] 혈식 - 경화
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835005].name
   limit: do 40 znaków
   EN: Sanguivore - Coagulation
   PL: Krwiopijstwo - Krzepnięcie
1078. [[mowe] Pasywka wroga [835005] — opis] 자신에게 [Laceration]이 있을 때,\n- [Laceration] 5당 공격 레벨 증가 1, 방어 레벨 증가 1을 얻음 (최대 10)\n- [Laceration] 10당 합 위력 증가 1을 얻음 (최대 5)\n- 자신이 받는 [Laceration] 피해 50% 감소 (소수점 버림)
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835005].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When this unit has [Laceration]:\n- Gain 1 Offense Level Up and 1 Defense Level Up for every 5 [Laceration] (max 10)\n- Gain 1 Clash Power Up for every 10 [Laceration] (max 5)\n- Damage taken from [Laceration] -50% (rounded down)
   PL: Gdy ma efekt [Laceration]:\n- Za każde 5 pkt efektu [Laceration] zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (maks. 10)\n- Za każde 10 pkt efektu [Laceration] zyskuje Wzrost Siły Starcia 1 (maks. 5)\n- Otrzymywane obrażenia od efektu [Laceration] -50% (z zaokrągleniem w dół)
1079. [[mowe] Pasywka wroga [9014501] — nazwa] 혈액 경화
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014501].name
   limit: do 40 znaków
   EN: Blood Coagulation
   PL: Krzepnięcie krwi
1080. [[mowe] Pasywka wroga [9014501] — opis] 자신이 피격당할 때마다 [Laceration] 횟수 1 을 얻음\n턴 종료 시, 자신의 [Laceration] 횟수를 3 소모하여 [HardenedBlood] 1 얻음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014501].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [HardenedBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [HardenedBlood] = 경화 혈액 / Coagulated Blood
   EN: Gain +1 [Laceration] Count every time this unit is hit\nTurn End: consume 3 [Laceration] Count on self to gain 1 [HardenedBlood]
   PL: Po każdym przyjęciu ciosu zyskuje: [Laceration] (licznik +1)\nNa koniec tury zużywa: [Laceration] (licznik 3) i zyskuje: [HardenedBlood] 1
1081. [[mowe] Pasywka wroga [9014502] — nazwa] 피의 갈증
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014502].name
   limit: do 40 znaków
   EN: Thirst for Blood
   PL: Pragnienie krwi
1082. [[mowe] Pasywka wroga [9014502] — opis] [Laceration]이 부여된 대상을 우선적으로 공격\n턴 종료 시 이번 턴에 피해를 주지 못한 경우, 다음 턴에 [Vulnerable] 2, [AttackUp] 2를 얻음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014502].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Vulnerable], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 [AttackUp] next turn
   PL: Atakuje najpierw cele z efektem [Laceration]\nJeśli na koniec tury nie zadano w niej obrażeń, zyskuje na następną turę: [Vulnerable] 2, [AttackUp] 2
1083. [[mowe] Pasywka wroga [9014503] — nazwa] 흡혈
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014503].name
   limit: do 40 znaków
   EN: Bloodsucking
   PL: Wysysanie krwi
1084. [[mowe] Pasywka wroga [9014503] — opis] 자신이 받는 [Laceration] 피해 10% 감소 (소수점 버림)\n공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 10%만큼 체력 회복
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014503].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Damage taken from [Laceration] -10% (rounded down)\nOn Hit, if the target has [Laceration], heal 10% of the damage dealt
   PL: Obrażenia od efektu [Laceration] na sobie -10% (zaokr. w dół)\nPrzy trafieniu celu z efektem [Laceration] odzyskuje HP równe 10% zadanych obrażeń
1085. [[mowe] Pasywka wroga [9014801] — nazwa] 억센 흡혈
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014801].name
   limit: do 40 znaków
   EN: Rough Bloodsucking
   PL: Brutalne wysysanie krwi
1086. [[mowe] Pasywka wroga [9014801] — opis] 자신이 받는 [Laceration] 피해 20% 감소 (소수점 버림)\n공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014801].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Damage taken from [Laceration] -20% (rounded down)\nOn Hit, if the target has [Laceration], heal 15% of the damage dealt
   PL: Obrażenia od efektu [Laceration] na sobie -20% (zaokr. w dół)\nPrzy trafieniu celu z efektem [Laceration] odzyskuje HP równe 15% zadanych obrażeń
1087. [[mowe] Pasywka wroga [9014802] — nazwa] 누전
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014802].name
   limit: do 40 znaków
   EN: Power Leakage
   PL: Upływ prądu
1088. [[mowe] Pasywka wroga [9014802] — opis] 자신이 피격당할 때마다 공격자가 [Charge]을 얻는 스킬을 사용했으면, [Charge] 횟수 1을 공격자에게 옮긴다. \n(스킬 당 1회, 피격자가 [Charge]이 없으면 발동하지 않음)
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014802].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Every time this unit is hit, if the attacker used a Skill that gains [Charge], the attacker steals 1 [Charge] Count from this unit.\n(Once per Skill. Does not activate if this unit does not have [Charge])
   PL: Po każdym przyjęciu ciosu: jeśli atakujący użył umiejętności dającej efekt [Charge], przekazuje mu: [Charge] (licznik 1) \n(1 raz na umiejętność; nie działa, gdy trafiony nie ma efektu [Charge])
1089. [[mowe] Pasywka wroga [9015101] — nazwa] 피를 뇌로 보내기
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015101].name
   limit: do 40 znaków
   EN: Blood to Brain
   PL: Krew do mózgu
1090. [[mowe] Pasywka wroga [9015101] — opis] 자신이 받는 [Laceration] 피해 30% 감소 (소수점 버림)\n공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015101].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Damage taken from [Laceration] -30% (rounded down)\nOn Hit, if the target has [Laceration], heal 15% of the damage dealt
   PL: Obrażenia od efektu [Laceration] na sobie -30% (zaokr. w dół)\nPrzy trafieniu celu z efektem [Laceration] odzyskuje HP równe 15% zadanych obrażeń
1091. [[mowe] Pasywka wroga [9015102] — nazwa] 의체 모델 - L37
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015102].name
   limit: do 40 znaków
   EN: Prosthesis Model - L37
   PL: Proteza model L37
1092. [[mowe] Pasywka wroga [9015102] — opis] 턴 시작 시 [Charge] 횟수가 5 미만이면 자신에게 [Reduction] 1 부여\n턴 시작 시 [Charge] 횟수가 5 이상이면 [ParryingResultUp] 2 얻음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015102].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Reduction], [ParryingResultUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [Reduction] = 공격 위력 감소 / Attack Power Down; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn Start: At less than 5 [Charge] Count, gain 1 [Reduction]\nTurn Start: At 5+ [Charge] Count, gain 2 [ParryingResultUp]
   PL: Początek tury, licznik efektu [Charge] poniżej 5: nakłada na siebie: [Reduction] 1\nPoczątek tury, licznik efektu [Charge] co najmniej 5: zyskuje: [ParryingResultUp] 2
1093. [[mowe] Pasywka wroga [9015201] — nazwa] 어린 권속
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015201].name
   limit: do 40 znaków
   EN: A Young Kindred
   PL: Młody krewniak
1094. [[mowe] Pasywka wroga [9015201] — opis] 자신이 받는 [Laceration] 피해 30% 감소 (소수점 버림)\n공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 25%만큼 체력 회복
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9015201].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Damage taken from [Laceration] -30% (rounded down)\nOn Hit, if the target has [Laceration], heal 25% of the damage dealt
   PL: Obrażenia od efektu [Laceration] na sobie -30% (zaokr. w dół)\nPrzy trafieniu celu z efektem [Laceration] odzyskuje HP równe 25% zadanych obrażeń
1095. [[mowe] Pasywka wroga [9014803] — nazwa] 끈질김
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014803].name
   limit: do 40 znaków
   EN: Tenacious
   PL: Nieustępliwość
1096. [[mowe] Pasywka wroga [9014803] — opis] 자신의 스킬로 인해 받는 피해로 체력이 1 미만으로 감소하지 않음
   źródło: Passives_Abnormality-mowe.json :: dataList[id=9014803].desc
   limit: do 120 znaków
   EN: Self-inflicted damage due to this unit's Skills does not reduce this unit's HP under 1
   PL: Obrażenia od własnych umiejętności nie obniżają HP poniżej 1
1097. [[mowe] Pasywka wroga [834801] — nazwa] 터진 피주머니
   źródło: Passives_Abnormality-mowe.json :: dataList[id=834801].name
   limit: do 40 znaków
   EN: Burst Bloodbag
   PL: Pęknięty bukłak krwi
1098. [[mowe] Pasywka wroga [834801] — opis] 전투 시작시 체력이 전체 체력의 절반인 상태로 전투함
   źródło: Passives_Abnormality-mowe.json :: dataList[id=834801].desc
   limit: do 120 znaków
   EN: Combat Start: starts the Encounter only with half of max HP
   PL: Rozpoczyna walkę z HP równym połowie maks. HP
1099. [[mowe] Pasywka wroga [834802] — nazwa] 제 7의 권속
   źródło: Passives_Abnormality-mowe.json :: dataList[id=834802].name
   limit: do 40 znaków
   EN: The Seventh Kindred
   PL: Siódmy krewniak
1100. [[mowe] Pasywka wroga [834802] — opis] 체력 1이 된 아군 수에 따라, 슬롯 +1 (최대 2회)
   źródło: Passives_Abnormality-mowe.json :: dataList[id=834802].desc
   limit: do 120 znaków
   EN: Gain +1 Slot for every ally at 1 HP (2 times max)
   PL: Za każdego sojusznika z 1 pkt HP: sloty +1 (maks. 2 razy)
