# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część d) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c5p3] Pasywka wroga: Passives_Abnormality-a1c5p3
- plik gry: `Passives_Abnormality-a1c5p3.json`

1. [[a1c5p3] Pasywka wroga [810001] — nazwa] 모든 것을 밝히는 불빛
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810001].name
   limit: do 40 znaków
   EN: The All-Illuminating Light
   PL: Wszystko Rozświetlające Światło
2. [[a1c5p3] Pasywka wroga [810001] — opis] 촛불이 꺼지고 촛불 체력이 전부 회복된 상태면, 모든 촛불이 켜지기전까지 내성이 올라감.\n모든 촛불이 켜져있을 때, 내성이 내려감.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810001].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If every Candle is snuffed and at full HP, gain resistance until all Candles are lit again.\nWhen all Candles are lit, lose resistance.
   PL: Gdy świece zgasną i w pełni odzyskają HP, odporności rosną, dopóki wszystkie świece się nie zapalą.\nGdy wszystkie świece płoną, odporności maleją.
3. [[a1c5p3] Pasywka wroga [810002] — nazwa] 밀려난 어둠
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810002].name
   limit: do 40 znaków
   EN: Darkness Deterred
   PL: Odegnana Ciemność
4. [[a1c5p3] Pasywka wroga [810002] — opis] 불이 꺼진 이후로 4턴마다 꺼진 촛불이 있다면, 스스로 모든 촛불을 켠다. 모든 촛불의 체력이 1이 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810002].desc
   limit: do 120 znaków
   EN: Light all Candles every 4 turns after a Candle is snuffed. All Candles' HP is reduced to 1.
   PL: Jeśli co 4 tury od zgaśnięcia któraś świeca jest zgaszona, sama zapala wszystkie świece. HP wszystkich świec wynosi wtedy 1.
5. [[a1c5p3] Pasywka wroga [810701] — nazwa] 피어오르는 불씨
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810701].name
   limit: do 40 znaków
   EN: Burning Embers
   PL: Rozżarzające się Iskry
6. [[a1c5p3] Pasywka wroga [810701] — opis] 체력이 1 이하로 떨어지지 않음.\n체력이 1일 때, 불이 켜지며 공격 스킬을 사용함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: HP does not drop below 1.\nAt 1 HP, light the Candles and uses an Attack Skill.
   PL: HP nie spada do 1 lub niżej.\nPrzy 1 HP zapala się i używa umiejętności ataku.
7. [[a1c5p3] Pasywka wroga [810702] — nazwa] 가라앉는 어둠
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810702].name
   limit: do 40 znaków
   EN: Sinking Darkness
   PL: Opadająca Ciemność
8. [[a1c5p3] Pasywka wroga [810702] — opis] 모든 촛불이 켜졌을 때, 방어 스킬을 사용한다.\n방어막이 전부 소모되면, 다음 턴에 불이 꺼진다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810702].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When all Candles are lit, use a Defensive Skill.\nSnuff out the Candles next turn when out of Shield.
   PL: Gdy wszystkie świece płoną, używa umiejętności obronnej.\nGdy cała tarcza się wyczerpie, w następnej turze ogień gaśnie.
9. [[a1c5p3] Pasywka wroga [810101] — nazwa] 노출된 진주
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810101].name
   limit: do 40 znaków
   EN: Exposed Pearl
   PL: Odsłonięta Perła
10. [[a1c5p3] Pasywka wroga [810101] — opis] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810101].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: If at 0 Green Slime, become Staggered. Pearl loses all Affinity Resistances by 0.5.\nGain 10 Green Slime when recovering from Stagger.
   PL: Jeśli na początku tury Zielony Śluz na sobie wynosi 0, zostaje przełamana. Wszystkie odporności na typy Perły maleją o 0,5.\nPo wyjściu z przełamania zyskuje: Zielony Śluz 10.
11. [[a1c5p3] Pasywka wroga [810102] — nazwa] 조각난 패각
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810102].name
   limit: do 40 znaków
   EN: Cracked Shell
   PL: Pęknięta Muszla
12. [[a1c5p3] Pasywka wroga [810102] — opis] 본체 체력이 10% 남았을 때, 패턴이 변경됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810102].desc
   limit: do 120 znaków
   EN: At 10% Core HP, gains a new pattern.
   PL: Gdy korpusowi zostanie 10% HP, zmienia się schemat.
13. [[a1c5p3] Pasywka wroga [810103] — nazwa] 단단한 패각
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810103].name
   limit: do 40 znaków
   EN: Solid Shell
   PL: Twarda Muszla
14. [[a1c5p3] Pasywka wroga [810103] — opis] 껍질 부위는 흐트러짐 상태여도 원래 내성을 유지함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810103].desc
   limit: do 120 znaków
   EN: The Shell Part retains its resistances even during Staggered state.
   PL: Część Muszla zachowuje swoje odporności nawet w stanie przełamania.
15. [[a1c5p3] Pasywka wroga [810104] — nazwa] 모여드는 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810104].name
   limit: do 40 znaków
   EN: Gathering Slime
   PL: Gromadzący się Śluz
16. [[a1c5p3] Pasywka wroga [810104] — opis] 잠식 액체를 사용하는 턴에 속도가 1이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810104].desc
   limit: do 120 znaków
   EN: Fix this Part's speed to 1 for a turn when using Devouring Fluid.
   PL: W turze, w której używa pochłaniającego płynu, ma szybkość 1.
17. [[a1c5p3] Pasywka wroga [810901] — nazwa] 녹색 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810901].name
   limit: do 40 znaków
   EN: Green Slime
   PL: Zielony Śluz
18. [[a1c5p3] Pasywka wroga [810901] — opis] 걷는 진주에게 처치 당하면, 걷는 진주의 녹색 점액 3 증가.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810901].desc
   limit: do 120 znaków
   EN: Apply 3 Green Slime to Ambling Pearl when defeated by Ambling Pearl.
   PL: Gdy zabije ją Wędrowna Perła, Zielony Śluz Wędrownej Perły rośnie o 3.
19. [[a1c5p3] Pasywka wroga [810902] — nazwa] 오염시키는 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810902].name
   limit: do 40 znaków
   EN: Contaminating Slime
   PL: Skażający Śluz
20. [[a1c5p3] Pasywka wroga [810902] — opis] 턴 종료시, 모든 적에게 (2 + 살아있는 녹색 점액)만큼 독 부여.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810902].desc
   limit: do 120 znaków
   EN: Turn End: Apply (2 + Surviving Green Slime) Poison to all enemies.
   PL: Na koniec tury nakłada na wszystkich wrogów: Trucizna (2 + żywe Zielone Śluzy).
21. [[a1c5p3] Pasywka wroga [810201] — nazwa] 확산하는 산소
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810201].name
   limit: do 40 znaków
   EN: Expanding Oxygen
   PL: Rozprzestrzeniający się Tlen
22. [[a1c5p3] Pasywka wroga [810201] — opis] 형광등 부위가 파괴되면, 모든 적에게 [AaCePcBb] 부여.\n형광등 부위는 2턴 후에 재생함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810201].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBb]
   znaczenie tagów: [AaCePcBb] = 형광등 파편 / Fluorescence Shard
   EN: When the Fluorescence Part is broken, inflict [AaCePcBb] on all enemies.\nFluorescence Part regenerates after 2 turns.
   PL: Gdy część Jarzeniówka zostanie zniszczona, nakłada na wszystkich wrogów: [AaCePcBb].\nCzęść Jarzeniówka odradza się po 2 turach.
23. [[a1c5p3] Pasywka wroga [810202] — nazwa] 수중 호흡
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810202].name
   limit: do 40 znaków
   EN: Underwater Breathing
   PL: Oddychanie pod Wodą
24. [[a1c5p3] Pasywka wroga [810202] — opis] 2턴부터 매 턴마다 형광등 부위가 파괴 상태가 아니라면, 이번 턴에 호흡 8을 얻음.\n호흡 횟수 3 증가.2턴부터 매 턴마다 형광등 부위가 파괴 상태라면, 이번 턴에 마비 2. 피해량 감소 2 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810202].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Starting from turn 2, gain 8 Poise this turn if the Fluorescence Part isn't broken.\nGain +3 Poise Count. Starting from turn 2, gain 2 Paralyze and 2 Damage Down this turn if the Fluorescence Part is broken.
   PL: Od 2. tury, co turę, jeśli część Jarzeniówka nie jest zniszczona, zyskuje w tej turze Oddech 8.\nLicznik Oddechu +3.Od 2. tury, co turę, jeśli część Jarzeniówka jest zniszczona, w tej turze zyskuje: Paraliż 2, Spadek Obrażeń 2.
25. [[a1c5p3] Pasywka wroga [810203] — nazwa] 탁류
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810203].name
   limit: do 40 znaków
   EN: Siltcurrent
   PL: Mętny Nurt
26. [[a1c5p3] Pasywka wroga [810203] — opis] 2턴부터 매 턴마다 [AaCePcBb]이 없는 인격들에게 속박 1, 마비 1 부여. 정신력 3 감소.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810203].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [AaCePcBb]
   znaczenie tagów: [AaCePcBb] = 형광등 파편 / Fluorescence Shard
   EN: Starting from turn 2, all Identities without [AaCePcBb] are inflicted with 1 Bind and 1 Paralyze; Identities without [AaCePcBb] lose 3 SP.
   PL: Od 2. tury co turę nakłada na Tożsamości bez efektu [AaCePcBb]: Spętanie 1, Paraliż 1. Ich Poczytalność -3.
27. [[a1c5p3] Pasywka wroga [810801] — nazwa] 단단함
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810801].name
   limit: do 40 znaków
   EN: Harden
   PL: Twardość
28. [[a1c5p3] Pasywka wroga [810801] — opis] 받은 피해가 최소 12이상이여야 피해를 입음.\n그 이하의 피해는 0으로 받음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810801].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Can be damaged only with damages equal to or higher than 12.\nAll damage under 12 is nullified.
   PL: Otrzymuje obrażenia tylko wtedy, gdy wynoszą co najmniej 12.\nMniejsze obrażenia liczą się jako 0.
29. [[a1c5p3] Pasywka wroga [810802] — nazwa] 휩쓸려가는 표류물
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810802].name
   limit: do 40 znaków
   EN: Rolling Flotsam
   PL: Porwane Przez Nurt Szczątki
30. [[a1c5p3] Pasywka wroga [810802] — opis] 꿈먹는 탁류가 맹목을 사용하고, 턴 종료시 파괴되지 않았다면 무작위 인격에게 체력 20 피해를 입힘.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810802].desc
   limit: do 190 znaków
   EN: After the Dream-devouring Siltcurrent uses Blind Obsession, and if this unit is not destroyed at Turn End, deal 20 damage to a random Identity.
   PL: Jeśli Mętny Nurt Pożerający Sny użyje Ślepej Obsesji i na koniec tury nie zostanie zniszczony, zadaje losowej Tożsamości 20 obrażeń HP.
31. [[a1c5p3] Pasywka wroga [810803] — nazwa] 파괴된 표류물
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810803].name
   limit: do 40 znaków
   EN: Destroyed Flotsam
   PL: Zniszczone Szczątki
32. [[a1c5p3] Pasywka wroga [810803] — opis] 죽음을 맞이했을 때, 체력이 1 이하로 떨어지지 않음.\n파괴된 표류물이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: HP does not drop below 1 upon defeat.\nTurns into a Destroyed Flotsam.
   PL: W chwili śmierci HP nie spada do 1 lub niżej.\nZmienia się w Zniszczone szczątki.
33. [[a1c5p3] Pasywka wroga [810301] — nazwa] 선장의 명령
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810301].name
   limit: do 40 znaków
   EN: Captain's Orders
   PL: Rozkazy Kapitana
34. [[a1c5p3] Pasywka wroga [810301] — opis] 턴 시작 시 정신력이 -45가 아니면, (자신을 제외한 살아있는 아군 수 x 5)만큼 정신력을 회복한다.\n턴 시작 시 정신력이 -45면, 턴 종료 시 패닉 상태를 해제하고, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810301].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: If not at -45 SP, heal (# of surviving other allies x 5) SP.\nTurn Start: If at -45 SP, recover from panic at Turn End and reset SP to 0.
   PL: Jeśli na początku tury Poczytalność nie wynosi -45, odzyskuje (liczba innych żywych sojuszników x 5) Poczytalności.\nJeśli na początku tury wynosi -45, na koniec tury panika ustaje, a Poczytalność wraca do 0.
35. [[a1c5p3] Pasywka wroga [810302] — nazwa] 헤집어진 문신
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810302].name
   limit: do 40 znaków
   EN: Mutilated Tattoos
   PL: Okaleczone Tatuaże
36. [[a1c5p3] Pasywka wroga [810302] — opis] 피쿼드타운 소속 아군이 사망할 때마다 호흡 횟수 1 감소, 정신력 10 감소
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810302].desc
   limit: do 120 znaków
   EN: Every time a Pequod Town faction ally is defeated, lose 1 Poise Count and 10 SP.
   PL: Za każdym razem, gdy ginie sojusznik z Pequod Town: licznik Oddechu -1, Poczytalność -10
37. [[a1c5p3] Pasywka wroga [810303] — nazwa] 불굴의 작살잡이
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810303].name
   limit: do 40 znaków
   EN: The Indomitable Harpooneer
   PL: Niezłomny Harpunnik
38. [[a1c5p3] Pasywka wroga [810303] — opis] 자신의 체력이 낮아질수록 적에게 가하는 스킬의 피해량이 증가한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810303].desc
   limit: do 120 znaków
   EN: The lower this unit's HP gets, the more damage this unit's Skills deal.
   PL: Im niższe własne HP, tym większe obrażenia umiejętności zadawane wrogom.
39. [[a1c5p3] Pasywka wroga [810304] — nazwa] 주입된 증오와 미움
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810304].name
   limit: do 50 znaków
   EN: Injected Hatred and Animosity
   PL: Wstrzyknięta Nienawiść i Wrogość
40. [[a1c5p3] Pasywka wroga [810304] — opis] 턴 종료 시 체력이 최대 체력의 50% 미만이면, 2페이즈로 넘어간다.\n2페이즈 전까지 체력이 1 미만으로 감소하지 않는다.\n2페이즈 시작 시 체력을 최대 체력의 50%까지 회복하고, 아군 4명을 소환한다. 이후 매 턴 시작 시 현재 체력 비율이 가장 낮은 적 1명에게 [AaCePcBj]를 부여한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810304].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBj]
   znaczenie tagów: [AaCePcBj] = 사냥감의 징표 / Prey Mark
   EN: Turn End: If 50%- of max HP, move on to Phase 2.\nThis unit's HP does not drop below 1 before Phase 2 start.\nPhase 2 Start: Heal HP to 50% of max HP and summon 4 allies. Inflict [AaCePcBj] against 1 enemy with the lowest HP percentage at the start of every turn.
   PL: Jeśli na koniec tury HP jest poniżej 50% maks. HP, przechodzi do 2. fazy.\nPrzed 2. fazą HP nie spada poniżej 1.\nNa początku 2. fazy odzyskuje HP do 50% maks. HP i przywołuje 4 sojuszników. Następnie na początku każdej tury nakłada na 1 wroga z najniższym obecnym procentem HP: [AaCePcBj].
41. [[a1c5p3] Pasywka wroga [810305] — nazwa] 새겨지는 증오와 미움
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810305].name
   limit: do 50 znaków
   EN: Engraved Hatred and Animosity
   PL: Wyryta Nienawiść i Wrogość
42. [[a1c5p3] Pasywka wroga [810305] — opis] 체력이 1이 될 때,  체력을 최대 체력의 50%까지 회복하고, 다음 턴에 공격 위력 증가 2를 얻는다. (전투 당 1회 발동)
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810305].desc
   limit: do 120 znaków
   EN: At 1 HP, heal up to 50% of max HP and gain 2 Attack Power Up next turn. (Once per encounter)
   PL: Gdy HP spadnie do 1, odzyskuje HP do 50% maks. HP i zyskuje na następną turę Wzrost Mocy Ataku 2. (1 raz na walkę)
43. [[a1c5p3] Pasywka wroga [810306] — nazwa] 혼탁한 정신
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810306].name
   limit: do 40 znaków
   EN: Clouded Mind
   PL: Zmącony Umysł
44. [[a1c5p3] Pasywka wroga [810306] — opis] 흐트러짐 상태가 되면, 턴 종료 시 정신력이 0 미만인 경우, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810306].desc
   limit: do 120 znaków
   EN: When Staggered and when at less than 0 SP at Turn End, reset SP to 0.
   PL: Po przełamaniu, jeśli na koniec tury Poczytalność jest poniżej 0, wraca do 0.
45. [[a1c5p3] Pasywka wroga [810401] — nazwa] 새겨지는 증오와 미움
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810401].name
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [[a1c5p3] Pasywka wroga [810401] — opis] 턴 종료 시 체력이 50% 미만이면, 다음 턴에 신속 2, 공격 위력 증가 2를 얻는다. (전투 당 1회 발동)
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810401].desc
   limit: do 120 znaków
   EN: Turn End: At 50- HP, gain 2 Haste and 2 Attack Power Up next turn. (once per encounter)
   PL: Jeśli na koniec tury HP jest poniżej 50%, zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Ataku 2. (1 raz na walkę)
47. [[a1c5p3] Pasywka wroga [810402] — nazwa] 작살 꿰뚫기
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810402].name
   limit: do 40 znaków
   EN: Puncturing Harpoon
   PL: Przebicie Harpunem
48. [[a1c5p3] Pasywka wroga [810402] — opis] 크리티컬 적중 시 스킬로 부여하는 부정적인 효과의 수치가 1 증가한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810402].desc
   limit: do 120 znaków
   EN: On Critical Hit, inflict 1 additional negative effect with Skill effects.
   PL: Przy trafieniu krytycznym wartość negatywnych efektów nakładanych umiejętnościami rośnie o 1.
49. [[a1c5p3] Pasywka wroga [810501] — nazwa] 피쿼드 호의 선장
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810501].name
   limit: do 40 znaków
   EN: Captain of the Pequod
   PL: Kapitan Pequoda
50. [[a1c5p3] Pasywka wroga [810501] — opis] 턴 시작 시 정신력이 -45가 아니면, 정신력을 15 회복한다.\n턴 종료 시 패닉 상태면, 턴 종료 시 패닉 상태를 해제하고, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810501].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: If not at -45 SP, heal 15 SP.\nTurn End: If panicked, recover from panic. Reset SP to 0.
   PL: Jeśli na początku tury Poczytalność nie wynosi -45, odzyskuje 15 pkt Poczytalności.\nJeśli na koniec tury trwa panika, na koniec tury ustaje, a Poczytalność wraca do 0.
51. [[a1c5p3] Pasywka wroga [810503] — nazwa] 흐릿해진 명령
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810503].name
   limit: do 40 znaków
   EN: Muddled Orders
   PL: Niejasne Rozkazy
52. [[a1c5p3] Pasywka wroga [810503] — opis] 이 캐릭터가 흐트러짐 상태가 되면, 턴 종료 시 자신을 제외한 모든 아군의 정신력이 0 미만인 경우, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810503].desc
   limit: do 150 znaków
   EN: When this unit is Staggered, and when all other allies are at less than 0 SP at Turn End, reset their SP to 0.
   PL: Gdy ta postać zostanie przełamana, na koniec tury Poczytalność wszystkich innych sojuszników poniżej 0 wraca do 0.
53. [[a1c5p3] Pasywka wroga [810504] — nazwa] 냉혹한 결단
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810504].name
   limit: do 40 znaków
   EN: Coldhearted Decision
   PL: Bezwzględna Decyzja
54. [[a1c5p3] Pasywka wroga [810504] — opis] 2페이즈가 되면 체력을 최대로 회복하고, 퀴케그, 스타벅이 보유한 선장의 명령 패시브를 발동시키지 않는다. 또한 퀴케그가 턴 종료 시 원호 방어 보호막 수치가 0이어도 흐트러짐 상태가 되지 않는다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810504].desc
   limit: do 250 znaków
   EN: Phase 2 Start: Fully heal HP; Queequeg and Starbuck no longer activate Captain's Orders Passive. Also, Queequeg no longer gets Staggered even when her Assist Defense Shield value reaches 0.
   PL: Po przejściu do 2. fazy w pełni odzyskuje HP, a Queequeg i Starbuck nie aktywują posiadanej pasywki [Rozkazy kapitana]. Ponadto Queequeg nie zostaje przełamana, nawet gdy na koniec tury jej Tarcza Osłaniania wynosi 0.
55. [[a1c5p3] Pasywka wroga [810601] — nazwa] 에이해브
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810601].name
   limit: do 40 znaków
   EN: Ahab
   PL: Ahab
56. [[a1c5p3] Pasywka wroga [810601] — opis] 턴 시작 시 정신력이 -45가 아니면, 정신력을 15 회복한다.\n턴 종료 시 패닉 상태면, 패닉 상태를 해제하고, 정신력을 0으로 초기화 한 뒤 다음 턴에 공격 위력 증가, 수비 위력 증가 2를 얻는다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810601].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: If not at -45 SP, heal 15 SP.\nTurn End: If panicked, recover from panic. Reset SP to 0 and gain 2 Attack Power Up and 2 Defense Power Up.
   PL: Jeśli na początku tury Poczytalność nie wynosi -45, odzyskuje 15 pkt Poczytalności.\nJeśli na koniec tury trwa panika, panika ustaje, Poczytalność wraca do 0, a następnie zyskuje na następną turę Wzrost Mocy Ataku, Wzrost Mocy Obrony 2.
57. [[a1c5p3] Pasywka wroga [810602] — nazwa] 핍의 죄와 결백
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810602].name
   limit: do 40 znaków
   EN: Pip's Sin and Innocence
   PL: Grzech i Niewinność Pipa
58. [[a1c5p3] Pasywka wroga [810602] — opis] 페이즈 시작 시 핍의 자아 20을 얻는다. \n턴 종료 시 핍의 자아 1당 정신력을 3 회복한다.\n턴 종료 시 [AaCePcBo]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810602].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBo]
   znaczenie tagów: [AaCePcBo] = 핍의 자아 / Pip's Ego
   EN: Phase Start: Gain 20 Pip's Ego.\nTurn End: Heal 3 SP for every Pip's Ego.\nTurn End: If [AaCePcBo] is at 0, get Staggered next turn.
   PL: Na początku fazy zyskuje Jaźń Pipa 20. \nNa koniec tury odzyskuje 3 pkt Poczytalności za każdy punkt efektu Jaźń Pipa.\nJeśli na koniec tury [AaCePcBo] wynosi 0, w następnej turze zostaje przełamana.
59. [[a1c5p3] Pasywka wroga [810603] — nazwa] 스타벅의 두려움
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810603].name
   limit: do 40 znaków
   EN: Starbuck's Fears
   PL: Lęki Starbucka
60. [[a1c5p3] Pasywka wroga [810603] — opis] 페이즈 시작 시 스타벅의 자아 20을 얻는다. \n[AaCePcBj]가 있는 대상과의 합 패배 시 합에서 파괴된 코인 수만큼 [AaCePcBp]가 감소한다.\n턴 시작 시 스타벅의 자아 5당 보호 1 을 얻는다.\n턴 종료 시 [AaCePcBp]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810603].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBj], [AaCePcBp]
   znaczenie tagów: [AaCePcBj] = 사냥감의 징표 / Prey Mark; [AaCePcBp] = 스타벅의 자아 / Starbuck's Ego
   EN: Phase Start: Gain 20 Starbuck's Ego.\nLose 1 [AaCePcBp] for every Coin destroyed in Clash against targets with [AaCePcBj].\nTurn Start: Gain 1 Protection for every 5 Starbuck's Ego.\nTurn End: If [AaCePcBp] is at 0, get Staggered next turn.
   PL: Na początku fazy zyskuje Jaźń Starbucka 20. \nPo przegranym starciu z celem z efektem [AaCePcBj]: [AaCePcBp] maleje o liczbę monet zniszczonych w starciu.\nNa początku tury za każde 5 punktów efektu Jaźń Starbucka zyskuje Ochronę 1.\nJeśli na koniec tury [AaCePcBp] wynosi 0, w następnej turze zostaje przełamana.
61. [[a1c5p3] Pasywka wroga [810604] — nazwa] 작살 꿰뚫기
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810604].name
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [[a1c5p3] Pasywka wroga [810604] — opis] 이번 페이즈동안 크리티컬 적중 시 스킬로 부여하는 부정적인 효과의 수치가 1 증가한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810604].desc
   limit: do 120 znaków
   EN: During this Phase, on Critical Hit, inflict 1 additional negative effect with Skill effects.
   PL: W tej fazie przy trafieniu krytycznym wartość negatywnych efektów nakładanych umiejętnościami rośnie o 1.
63. [[a1c5p3] Pasywka wroga [810605] — nazwa] 퀴케그의 참회
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810605].name
   limit: do 40 znaków
   EN: Queequeg's Atonement
   PL: Pokuta Queequeg
64. [[a1c5p3] Pasywka wroga [810605] — opis] 페이즈 시작 시 퀴케그의 자아 30을 얻는다. \n턴 종료 시 보호막이 남아있으면 퀴케그의 자아를 5 회복하고, 보호막이 없으면 [AaCePcBq]가 10 감소한다.\n턴 종료 시 [AaCePcBq]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810605].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePcBq]
   znaczenie tagów: [AaCePcBq] = 퀴케그의 자아 / Queequeg's Ego
   EN: Phase Start: Gain 30 Queequeg's Ego.\nTurn End: If this unit still has remaining Shield, regain 5 Queequeg's Ego. If this unit does not have remaining Shield, lose 10 [AaCePcBq].\nTurn End: If [AaCePcBq] is at 0, get Staggered next turn.
   PL: Na początku fazy zyskuje Jaźń Queequeg 30. \nJeśli na koniec tury została tarcza, Jaźń Queequeg rośnie o 5, a bez tarczy [AaCePcBq] maleje o 10.\nJeśli na koniec tury [AaCePcBq] wynosi 0, w następnej turze zostaje przełamana.
65. [[a1c5p3] Pasywka wroga [810606] — nazwa] 불굴의 작살잡이
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810606].name
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [[a1c5p3] Pasywka wroga [810606] — opis] 이번 페이즈동안 자신의 체력이 낮아질수록 적에게 가하는 스킬의 피해량이 증가한다.\n자신의 잃은 체력 0.75%당 피해량 1% 증가 \n(최대 100%. 체력이 최대 체력의 25%일 때 최대가 됨)
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810606].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The lower this unit's HP gets, the more damage this unit deals with its Skills.\nDeal 1% more HP for every 0.75% missing HP on self\n(Max 100%. Maxes out when this unit is at 25% HP)
   PL: W tej fazie im niższe własne HP, tym większe obrażenia umiejętności zadawane wrogom.\nObrażenia +1% za każde 0,75% utraconego własnego HP \n(maks. 100%; maksimum przy HP równym 25% maks. HP)
67. [[a1c5p3] Pasywka wroga [810607] — nazwa] 숭고의 대가
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810607].name
   limit: do 40 znaków
   EN: Price of Nobility
   PL: Cena Szlachetności
68. [[a1c5p3] Pasywka wroga [810607] — opis] 다른 캐릭터의 자아를 얻을 때마다 공격 레벨과 방어 레벨이 증가\n특정 스킬 합 패배 시 정신력 감소
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810607].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level and Defense Level every time this unit gains other characters' Ego\nLose SP when losing certain Skill Clashes
   PL: Za każdym razem, gdy zyskuje jaźń innej postaci, rosną poziom ataku i poziom obrony\nPo przegraniu starcia określoną umiejętnością spada Poczytalność
69. [[a1c5p3] Pasywka wroga [814101] — nazwa] 모든 것을 밝히는 불빛
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814101].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [[a1c5p3] Pasywka wroga [814101] — opis] 촛불이 꺼지고 촛불 체력이 전부 회복된 상태면, 모든 촛불이 켜지기전까지 내성이 올라감.\n모든 촛불이 켜져있을 때, 내성이 내려감.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814101].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [[a1c5p3] Pasywka wroga [814102] — nazwa] 밀려난 어둠
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814102].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [[a1c5p3] Pasywka wroga [814102] — opis] 불이 꺼진 이후로 4턴마다 꺼진 촛불이 있다면, 스스로 모든 촛불을 켠다. 모든 촛불의 체력이 1이 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814102].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [[a1c5p3] Pasywka wroga [813601] — nazwa] 피어오르는 불씨
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813601].name
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [[a1c5p3] Pasywka wroga [813601] — opis] 체력이 1 이하로 떨어지지 않음.\n체력이 1일 때, 불이 켜지며 공격 스킬을 사용함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813601].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [[a1c5p3] Pasywka wroga [813602] — nazwa] 가라앉는 어둠
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813602].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [[a1c5p3] Pasywka wroga [813602] — opis] 모든 촛불이 켜졌을 때, 방어 스킬을 사용한다.\n방어막이 전부 소모되면, 다음 턴에 불이 꺼진다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813602].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [[a1c5p3] Pasywka wroga [813701] — nazwa] 노출된 진주
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813701].name
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [[a1c5p3] Pasywka wroga [813701] — opis] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813701].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [[a1c5p3] Pasywka wroga [813702] — nazwa] 조각난 패각
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813702].name
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [[a1c5p3] Pasywka wroga [813702] — opis] 본체 체력이 10% 남았을 때, 패턴이 변경됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813702].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [[a1c5p3] Pasywka wroga [813703] — nazwa] 단단한 패각
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813703].name
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [[a1c5p3] Pasywka wroga [813703] — opis] 껍질 부위는 흐트러짐 상태여도 원래 내성을 유지함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813703].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [[a1c5p3] Pasywka wroga [813704] — nazwa] 모여드는 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813704].name
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [[a1c5p3] Pasywka wroga [813704] — opis] 잠식 액체를 사용하는 턴에 속도가 1이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813704].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [[a1c5p3] Pasywka wroga [813801] — nazwa] 녹색 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813801].name
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [[a1c5p3] Pasywka wroga [813801] — opis] 걷는 진주에게 처치 당하면, 걷는 진주의 녹색 점액 3 증가.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813801].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [[a1c5p3] Pasywka wroga [813802] — nazwa] 오염시키는 점액
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813802].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
88. [[a1c5p3] Pasywka wroga [813802] — opis] 턴 종료시, 모든 적에게 (2 + 살아있는 녹색 점액)만큼 독 부여.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813802].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [[a1c5p3] Pasywka wroga [813901] — nazwa] 확산하는 산소
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813901].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [[a1c5p3] Pasywka wroga [813901] — opis] 형광등 부위가 파괴되면, 모든 적에게 [AaCePcBb] 부여.\n형광등 부위는 2턴 후에 재생함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813901].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [[a1c5p3] Pasywka wroga [813902] — nazwa] 수중 호흡
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813902].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [[a1c5p3] Pasywka wroga [813902] — opis] 2턴부터 매 턴마다 형광등 부위가 파괴 상태가 아니라면, 이번 턴에 호흡 8을 얻음.\n호흡 횟수 3 증가.2턴부터 매 턴마다 형광등 부위가 파괴 상태라면, 이번 턴에 마비 2. 피해량 감소 2 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813902].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [[a1c5p3] Pasywka wroga [813903] — nazwa] 탁류
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813903].name
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [[a1c5p3] Pasywka wroga [813903] — opis] 2턴부터 매 턴마다 [AaCePcBb]이 없는 인격들에게 속박 1, 마비 1 부여. 정신력 3 감소.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=813903].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [[a1c5p3] Pasywka wroga [814001] — nazwa] 단단함
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814001].name
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [[a1c5p3] Pasywka wroga [814001] — opis] 받은 피해가 최소 12이상이여야 피해를 입음.\n그 이하의 피해는 0으로 받음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814001].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [[a1c5p3] Pasywka wroga [814002] — nazwa] 휩쓸려가는 표류물
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814002].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [[a1c5p3] Pasywka wroga [814002] — opis] 꿈먹는 탁류가 맹목을 사용하고, 턴 종료시 파괴되지 않았다면 무작위 인격에게 체력 20 피해를 입힘.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814002].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [[a1c5p3] Pasywka wroga [814003] — nazwa] 파괴된 표류물
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814003].name
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [[a1c5p3] Pasywka wroga [814003] — opis] 죽음을 맞이했을 때, 체력이 1 이하로 떨어지지 않음.\n파괴된 표류물이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814003].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c5p3] Pasywka wroga: Passives_Enemy-a1c5p3
- plik gry: `Passives_Enemy-a1c5p3.json`

101. [[a1c5p3] Pasywka wroga [9009801] — nazwa] 억제된 백화
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009801].name
   limit: do 40 znaków
   EN: Suppressed Pallidification
   PL: Stłumione Zblaknięcie
102. [[a1c5p3] Pasywka wroga [9009801] — opis] 턴 시작 시 (자신을 제외한 살아있는 아군 수)만큼 자신의 공격 레벨과 방어 레벨이 증가
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009801].desc
   limit: do 150 znaków
   EN: At Turn Start, gain Offense Level and Defense Level by the number of surviving allies (not including this unit)
   PL: Na początku tury własny poziom ataku i poziom obrony rosną o (liczba innych żywych sojuszników)
103. [[a1c5p3] Pasywka wroga [9009802] — nazwa] 선장님의 명령
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009802].name
   limit: do 40 znaków
   EN: Captain's Orders
   PL: Rozkazy Pani Kapitan
104. [[a1c5p3] Pasywka wroga [9009802] — opis] 턴 시작 시 (자신을 제외한 살아있는 아군 수 x 3) 만큼 정신력을 회복한다.
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009802].desc
   limit: do 120 znaków
   EN: At Turn Start, heal SP by (# of other surviving allies x 3)
   PL: Na początku tury odzyskuje (liczba innych żywych sojuszników x 3) Poczytalności.
105. [[a1c5p3] Pasywka wroga [9009803] — nazwa] 주입된 증오와 미움
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009803].name
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [[a1c5p3] Pasywka wroga [9009803] — opis] 턴 종료 시 체력이 50% 미만이면, 다음 턴에 공격 위력 증가 1을 얻는다. (전투 당 1회 발동)
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009803].desc
   limit: do 120 znaków
   EN: Turn End: At 50%- HP, gain 1 Attack Power Up next turn. (once per encounter)
   PL: Jeśli na koniec tury HP jest poniżej 50%, zyskuje na następną turę Wzrost Mocy Ataku 1. (1 raz na walkę)
107. [[a1c5p3] Pasywka wroga [9009804] — nazwa] 덮쳐오는 백화
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009804].name
   limit: do 40 znaków
   EN: Crashing Pallidification
   PL: Nadciągające Zblaknięcie
108. [[a1c5p3] Pasywka wroga [9009804] — opis] 턴 종료 시 정신력이 0 미만이면, 50% 확률로 스킬 패턴이 변경된다.
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009804].desc
   limit: do 120 znaków
   EN: Turn End: At less than 0 SP, 50% chance to change Skill patterns.
   PL: Jeśli na koniec tury Poczytalność jest poniżej 0, z 50% szans zmienia się schemat umiejętności.

## [a1c6p1] Wróg / część: Enemies-a1c6p1
- plik gry: `Enemies-a1c6p1.json`

109. [[a1c6p1] Wróg / część [90114] — nazwa] 촉박한 T사 갱단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90114].name
   limit: do 40 znaków
   EN: Urgent T Corp. Gangster
   PL: Ponaglony gangster T Corp.
110. [[a1c6p1] Wróg / część [90115] — nazwa] 겁먹은 T사 갱단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90115].name
   limit: do 40 znaków
   EN: Scared T Corp. Gangster
   PL: Przestraszony gangster T Corp.
111. [[a1c6p1] Wróg / część [90116] — nazwa] 묵직한 데드레빗츠 단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90116].name
   limit: do 40 znaków
   EN: Hefty Dead Rabbits Henchman
   PL: Masywny zbir Dead Rabbits
112. [[a1c6p1] Wróg / część [90117] — nazwa] 느릿한 데드레빗츠 단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90117].name
   limit: do 40 znaków
   EN: Slow Dead Rabbits Henchman
   PL: Powolny zbir Dead Rabbits
113. [[a1c6p1] Wróg / część [90118] — nazwa] 매서운 데드레빗츠 단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90118].name
   limit: do 40 znaków
   EN: Fierce Dead Rabbits Henchman
   PL: Zawzięty zbir Dead Rabbits
114. [[a1c6p1] Wróg / część [90119] — nazwa] 예리한 데드레빗츠 단원
   źródło: Enemies-a1c6p1.json :: dataList[id=90119].name
   limit: do 40 znaków
   EN: Sharp Dead Rabbits Henchman
   PL: Bystry zbir Dead Rabbits
115. [[a1c6p1] Wróg / część [90120] — nazwa] 날렵한 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90120].name
   limit: do 40 znaków
   EN: Swift Edgar Family Butler
   PL: Zwinny Butler Rodu Edgarów
116. [[a1c6p1] Wróg / część [90121] — nazwa] 재빠른 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90121].name
   limit: do 40 znaków
   EN: Fast Edgar Family Butler
   PL: Szybki Butler Rodu Edgarów
117. [[a1c6p1] Wróg / część [90122] — nazwa] 노련한 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90122].name
   limit: do 40 znaków
   EN: Veteran Edgar Family Butler
   PL: Wprawny Butler Rodu Edgarów
118. [[a1c6p1] Wróg / część [90123] — nazwa] 교묘한 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90123].name
   limit: do 40 znaków
   EN: Shifty Edgar Family Butler
   PL: Przebiegły Butler Rodu Edgarów
119. [[a1c6p1] Wróg / część [90124] — nazwa] 숙달된 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90124].name
   limit: do 40 znaków
   EN: Trained Edgar Family Butler
   PL: Wyszkolony Butler Rodu Edgarów
120. [[a1c6p1] Wróg / część [90125] — nazwa] 노련한 에드가 가문 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90125].name
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [[a1c6p1] Wróg / część [90126] — nazwa] 험악한 워더링하이츠 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90126].name
   limit: do 50 znaków
   EN: Hostile Wuthering Heights Butler
   PL: Wrogi Butler z Wuthering Heights
122. [[a1c6p1] Wróg / część [90127] — nazwa] 단련한 워더링하이츠 버틀러
   źródło: Enemies-a1c6p1.json :: dataList[id=90127].name
   limit: do 50 znaków
   EN: Trained Wuthering Heights Butler
   PL: Zahartowany Butler z Wuthering Heights
123. [[a1c6p1] Wróg / część [91014] — nazwa] 조세핀
   źródło: Enemies-a1c6p1.json :: dataList[id=91014].name
   limit: do 40 znaków
   EN: Josephine
   PL: Josephine

## [a1c6p1] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c6p1
- grupa rozdziału/trybu: `a1c6p1` · plik: `Skills_Enemy-a1c6p1.json`

124. [Umiejętność wroga [9011401] (ulepszenie 1) — nazwa] 이봐, 이봐
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011401].levelList[level=1].name
   limit: do 40 znaków
   EN: Oi, Oi
   PL: Ej, ej
125. [Umiejętność wroga [9011401] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Paralysis]가 있다면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze
   EN: [WhenUse] Coin Power +1 against targets with [Paralysis]
   PL: [WhenUse] Jeśli cel ma efekt [Paralysis]: moc monety +1
126. [Umiejętność wroga [9011401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여. [Vibration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5 (licznik +2)
127. [Umiejętność wroga [9011402] (ulepszenie 1) — nazwa] 찌릿할걸!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011402].levelList[level=1].name
   limit: do 40 znaków
   EN: This'll Sting!
   PL: Zapiecze!
128. [Umiejętność wroga [9011402] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Vibration]이 있다면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Coin Power +1 against targets with [Vibration]
   PL: [WhenUse] Jeśli cel ma efekt [Vibration]: moc monety +1
129. [Umiejętność wroga [9011402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여. [Vibration] 횟수 1 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5 (licznik +1)
130. [Umiejętność wroga [9011402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
131. [Umiejętność wroga [9011403] (ulepszenie 1) — nazwa] 빈틈 발견!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011403].levelList[level=1].name
   limit: do 40 znaków
   EN: Found a Gap!
   PL: Mam lukę!
132. [Umiejętność wroga [9011403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]
133. [Umiejętność wroga [9011403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [VibrationExplosion]로 대상이 흐트러졌다면, 코인 재사용
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: If the target is Staggered by [VibrationExplosion], reuse Coin
   PL: Jeśli [VibrationExplosion] doprowadzi do przełamania celu: ponowne użycie monety
134. [Umiejętność wroga [9011501] (ulepszenie 1) — nazwa] 멈추지 말라고
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011501].levelList[level=1].name
   limit: do 40 znaków
   EN: Don't You Stop Now
   PL: Nie Przestawaj
135. [Umiejętność wroga [9011501] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Paralysis]가 있다면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011501].levelList[level=1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [9011501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여. [Vibration] 횟수 4 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +4 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2 (licznik +4)
137. [Umiejętność wroga [9011502] (ulepszenie 1) — nazwa] 띵해져라!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011502].levelList[level=1].name
   limit: do 40 znaków
   EN: Dizzy, Eh?!
   PL: Niech cię zamroczy!
138. [Umiejętność wroga [9011502] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Vibration]이 있다면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011502].levelList[level=1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność wroga [9011502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여. [Vibration] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2 (licznik +3)
140. [Umiejętność wroga [9011502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
141. [Umiejętność wroga [9011503] (ulepszenie 1) — nazwa] 어지러워져라!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011503].levelList[level=1].name
   limit: do 40 znaków
   EN: The Topsy-Turvy!
   PL: Niech ci się zakręci w głowie!
142. [Umiejętność wroga [9011503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność wroga [9011503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [VibrationExplosion]로 대상이 흐트러졌다면, 코인 재사용
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność wroga [9011601] (ulepszenie 1) — nazwa] 사…상처
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011601].levelList[level=1].name
   limit: do 40 znaków
   EN: H-hurt
   PL: R-rana
145. [Umiejętność wroga [9011601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
146. [Umiejętność wroga [9011602] (ulepszenie 1) — nazwa] …부수…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].name
   limit: do 40 znaków
   EN: ...Brea...
   PL: …łam…
147. [Umiejętność wroga [9011602] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 위력이 3이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 3+ [Burst] Potency, Base Power +1
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 3: moc bazowa +1
148. [Umiejętność wroga [9011602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 1
149. [Umiejętność wroga [9011602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
150. [Umiejętność wroga [9011602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Umiejętność wroga [9011602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [9011603] (ulepszenie 1) — nazwa] 약점…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].name
   limit: do 40 znaków
   EN: Weakness...
   PL: Słaby pun…
153. [Umiejętność wroga [9011603] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Burst]이 있다면, [Burst] 위력 3당 기본 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has [Burst], Base Power +1 for every 3 [Burst] Potency on target (max 3)
   PL: [WhenUse] Jeśli cel ma efekt [Burst]: moc bazowa +1 za każde 3 punkty efektu [Burst] (maks. 3)
154. [Umiejętność wroga [9011603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 6 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 6
155. [Umiejętność wroga [9011603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
156. [Umiejętność wroga [9011603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 4 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 4
157. [Umiejętność wroga [9011603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Paralysis] 2
158. [Umiejętność wroga [9011604] (ulepszenie 1) — nazwa] 가...
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011604].levelList[level=1].name
   limit: do 40 znaków
   EN: Gua...
   PL: G…
159. [Umiejętność wroga [9011604] (ulepszenie 1) — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: If this Unit has remaining Shield HP at Turn End, gain 1 [AttackUp] next turn
   PL: Jeśli na koniec tury zostało HP Tarczy, zyskuje na następną turę: [AttackUp] 1
160. [Umiejętność wroga [9011701] (ulepszenie 1) — nazwa] 늘리…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011701].levelList[level=1].name
   limit: do 40 znaków
   EN: Exten...
   PL: Wydłu…
161. [Umiejętność wroga [9011701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
162. [Umiejętność wroga [9011702] (ulepszenie 1) — nazwa] 가…갑
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].name
   limit: do 40 znaków
   EN: A-armor Br-
   PL: Pan…cerz
163. [Umiejętność wroga [9011702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 횟수가 3이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 3+ [Burst] Count, Base Power +1
   PL: [WhenUse] Jeśli [Burst] celu ma licznik co najmniej 3: moc bazowa +1
164. [Umiejętność wroga [9011702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 1
165. [Umiejętność wroga [9011702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [9011702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [9011702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [9011703] (ulepszenie 1) — nazwa] 저미…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].name
   limit: do 40 znaków
   EN: Cut You...
   PL: Pokro…
169. [Umiejętność wroga [9011703] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Burst]이 있다면, [Burst] 횟수 2당 기본 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has [Burst], Base Power +1 for every 2 [Burst] Count on target (max 3)
   PL: [WhenUse] Jeśli cel ma efekt [Burst]: moc bazowa +1 za każde 2 punkty licznika efektu [Burst] (maks. 3)
170. [Umiejętność wroga [9011703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 4 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +4)
171. [Umiejętność wroga [9011703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [9011703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 4 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 4
173. [Umiejętność wroga [9011703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [Umiejętność wroga [9011704] (ulepszenie 1) — nazwa] 드...
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011704].levelList[level=1].name
   limit: do 40 znaków
   EN: ...rd...
   PL: …rda
175. [Umiejętność wroga [9011704] (ulepszenie 1) — moneta 1, efekt 1 — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [9011801] (ulepszenie 1) — nazwa] 처리…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011801].levelList[level=1].name
   limit: do 40 znaków
   EN: Taking Ca...
   PL: Załat…
177. [Umiejętność wroga [9011801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 4
178. [Umiejętność wroga [9011802] (ulepszenie 1) — nazwa] 치…운…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].name
   limit: do 40 znaków
   EN: Remo...ve...
   PL: Usu…nąć…
179. [Umiejętność wroga [9011802] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 위력이 3이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność wroga [9011802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 2
181. [Umiejętność wroga [9011802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Umiejętność wroga [9011802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [9011802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Umiejętność wroga [9011803] (ulepszenie 1) — nazwa] 저…지…
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].name
   limit: do 40 znaków
   EN: Hold... Them Ba...
   PL: Pow…strzy…
185. [Umiejętność wroga [9011803] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 3 피해\n[WhenUse] 대상에게 [Burst]이 있다면, [Burst] 위력 4당 기본 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Inflict 3 SP damage\n[WhenUse] If target has [Burst], Base Power +1 for every 4 [Burst] Potency on target (max 3)
   PL: [WhenUse] Zadaje celowi 3 pkt obrażeń Poczytalności\n[WhenUse] Jeśli cel ma efekt [Burst]: moc bazowa +1 za każde 4 punkty efektu [Burst] (maks. 3)
186. [Umiejętność wroga [9011803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [9011803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
188. [Umiejętność wroga [9011803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 3 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 3
189. [Umiejętność wroga [9011803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność wroga [9011804] (ulepszenie 1) — nazwa] 반...
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011804].levelList[level=1].name
   limit: do 40 znaków
   EN: Cou...
   PL: Kon…
191. [Umiejętność wroga [9011804] (ulepszenie 1) — opis] 대상에게 [Burst]이 있다면, 최종 위력+ 1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has [Burst], Final Power +1
   PL: Jeśli cel ma efekt [Burst]: moc końcowa +1
192. [Umiejętność wroga [9011804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
193. [Umiejętność wroga [9011901] (ulepszenie 1) — nazwa] 비…켜라
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011901].levelList[level=1].name
   limit: do 40 znaków
   EN: M...ove
   PL: Z dro…gi
194. [Umiejętność wroga [9011901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Umiejętność wroga [9011902] (ulepszenie 1) — nazwa] 막지…라
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].name
   limit: do 40 znaków
   EN: Get... Out of My...
   PL: Nie zawa…dzaj
196. [Umiejętność wroga [9011902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 횟수가 3이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Umiejętność wroga [9011902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 2
198. [Umiejętność wroga [9011902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Umiejętność wroga [9011902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Umiejętność wroga [9011902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Umiejętność wroga [9011903] (ulepszenie 1) — nazwa] 돌…파
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].name
   limit: do 40 znaków
   EN: Break...through
   PL: Prze…bicie
202. [Umiejętność wroga [9011903] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 3 피해\n[WhenUse] 대상에게 [Burst]이 있다면, [Burst] 횟수 3당 기본 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Inflict 3 SP damage\n[WhenUse] If target has [Burst], Base Power +1 for every 3 [Burst] Count on target (max 3)
   PL: [WhenUse] Zadaje celowi 3 pkt obrażeń Poczytalności\n[WhenUse] Jeśli cel ma efekt [Burst]: moc bazowa +1 za każde 3 punkty licznika efektu [Burst] (maks. 3)
203. [Umiejętność wroga [9011903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 4 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [9011903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8
205. [Umiejętność wroga [9011903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 3 [AttackDown]
   PL: [OnSucceedAttack] Nakłada: [AttackDown] 3
206. [Umiejętność wroga [9011903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Umiejętność wroga [9011904] (ulepszenie 1) — nazwa] ...격
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011904].levelList[level=1].name
   limit: do 40 znaków
   EN: ...nter...
   PL: …tra
208. [Umiejętność wroga [9011904] (ulepszenie 1) — opis] 대상에게 [Burst]이 있다면, 최종 위력+ 1
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011904].levelList[level=1].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [9011904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [9012001] (ulepszenie 1) — nazwa] 방어 파괴술
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012001].levelList[level=1].name
   limit: do 50 znaków
   EN: Defense Nullification Technique
   PL: Technika Łamania Obrony
211. [Umiejętność wroga [9012001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 2
212. [Umiejętność wroga [9012001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 1 [DefenseDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [DefenseDown] 1
213. [Umiejętność wroga [9012002] (ulepszenie 1) — nazwa] 약점 파악
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].name
   limit: do 40 znaków
   EN: Grasping Vulnerabilities
   PL: Rozpoznanie Słabości
214. [Umiejętność wroga [9012002] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, 자신의 정신력 3 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, heal 3 SP on self
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: odzyskuje 3 pkt Poczytalności
215. [Umiejętność wroga [9012002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
216. [Umiejętność wroga [9012002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackHead] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttackHead] Nakłada: [Vulnerable] 1
217. [Umiejętność wroga [9012002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [9012002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackHead] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Vulnerable] 1
219. [Umiejętność wroga [9012003] (ulepszenie 1) — nazwa] 갑주 파쇄
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].name
   limit: do 40 znaków
   EN: Armor Fracture
   PL: Kruszenie Pancerza
220. [Umiejętność wroga [9012003] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, [SlashResistDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [SlashResistDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [WhenUse] If this unit's Speed is faster than the target's, inflict 1 [SlashResistDown]
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: nakłada: [SlashResistDown] 1
221. [Umiejętność wroga [9012003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 1
222. [Umiejętność wroga [9012003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [9012003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [9012003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [9012004] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012004].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
226. [Umiejętność wroga [9012004] (ulepszenie 1) — opis] [OnSucceedEvade] 자신의 정신력 3 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Heal 3 SP on self
   PL: [OnSucceedEvade] Odzyskuje 3 pkt Poczytalności
227. [Umiejętność wroga [9012101] (ulepszenie 1) — nazwa] 맞받아치기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012101].levelList[level=1].name
   limit: do 40 znaków
   EN: Counterattack
   PL: Kontratak
228. [Umiejętność wroga [9012101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 2
229. [Umiejętność wroga [9012101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AttackDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttackHead] Inflict 1 [AttackDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [AttackDown] 1
230. [Umiejętność wroga [9012102] (ulepszenie 1) — nazwa] 제압술
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].name
   limit: do 40 znaków
   EN: Neutralization Technique
   PL: Technika Obezwładniania
231. [Umiejętność wroga [9012102] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, 자신의 정신력 3 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].desc
   (powtórzenie elementu 214 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [9012102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Umiejętność wroga [9012102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 2 [Paralysis]
   PL: [OnSucceedAttackHead] Nakłada: [Paralysis] 2
234. [Umiejętność wroga [9012102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [9012102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [9012103] (ulepszenie 1) — nazwa] 동작 제압
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].name
   limit: do 40 znaków
   EN: Immobilisation
   PL: Unieruchomienie
237. [Umiejętność wroga [9012103] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, [SlashResistDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].desc
   (powtórzenie elementu 220 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [9012103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2
239. [Umiejętność wroga [9012103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [9012103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność wroga [9012103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [9012104] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012104].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność wroga [9012104] (ulepszenie 1) — opis] [OnSucceedEvade] 자신의 정신력 3 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012104].levelList[level=1].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [9012201] (ulepszenie 1) — nazwa] 빗겨쳐내기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012201].levelList[level=1].name
   limit: do 40 znaków
   EN: Parrying
   PL: Odbicie z Ukosa
245. [Umiejętność wroga [9012201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [9012201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 2 [DefenseDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [DefenseDown] 2
247. [Umiejętność wroga [9012202] (ulepszenie 1) — nazwa] 저지술
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].name
   limit: do 40 znaków
   EN: Suppression
   PL: Technika Powstrzymywania
248. [Umiejętność wroga [9012202] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, 자신의 정신력 5 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, heal 5 SP on self
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: odzyskuje 5 pkt Poczytalności
249. [Umiejętność wroga [9012202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 2 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 2
250. [Umiejętność wroga [9012202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [9012202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność wroga [9012202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność wroga [9012203] (ulepszenie 1) — nazwa] 동체 속박술
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].name
   limit: do 40 znaków
   EN: Restraining Technique
   PL: Technika Krępowania
254. [Umiejętność wroga [9012203] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, [SlashResistDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [SlashResistDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [WhenUse] If this unit's Speed is faster than the target's, inflict 2 [SlashResistDown]
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: nakłada: [SlashResistDown] 2
255. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
256. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 3 [DefenseDown]
   PL: [OnSucceedAttackHead] Nakłada: [DefenseDown] 3
257. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 3 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 3 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 3
260. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashResistDown] 2
261. [Umiejętność wroga [9012203] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012203].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [9012204] (ulepszenie 1) — nazwa] 정리정돈
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012204].levelList[level=1].name
   limit: do 40 znaków
   EN: Housekeeping
   PL: Porządki
263. [Umiejętność wroga [9012204] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, 합 위력 +3
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, Clash Power +3
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: siła starcia +3
264. [Umiejętność wroga [9012204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 15 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 15 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 15 (licznik +3)
265. [Umiejętność wroga [9012204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [9012204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상보다 속도가 3이상 빠르면, 이 스킬 재사용 (1회)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this unit's Speed is faster than the target's by 3 or more, reuse this Skill (once)
   PL: [OnSucceedAttack] Jeśli szybkość jest o co najmniej 3 większa niż celu: ponowne użycie tej umiejętności (1 raz)
267. [Umiejętność wroga [9012205] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012205].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [9012205] (ulepszenie 1) — opis] [OnSucceedEvade] 자신의 정신력 5 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Heal 5 SP on self
   PL: [OnSucceedEvade] Odzyskuje 5 pkt Poczytalności
269. [Umiejętność wroga [9012301] (ulepszenie 1) — nazwa] 쥐잡기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012301].levelList[level=1].name
   limit: do 40 znaków
   EN: Ratcatching
   PL: Łapanie Szczurów
270. [Umiejętność wroga [9012301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
271. [Umiejętność wroga [9012301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
272. [Umiejętność wroga [9012301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Binding] 1
273. [Umiejętność wroga [9012302] (ulepszenie 1) — nazwa] 비틀기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012302].levelList[level=1].name
   limit: do 40 znaków
   EN: Twisting
   PL: Wykręcenie
274. [Umiejętność wroga [9012302] (ulepszenie 1) — opis] [WinDuel] 대상의 체력이 100%라면, 피해량 +30%\n[DefeatDuel] [DefenseDown] 3 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [DefeatDuel], [DefenseDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [WinDuel] If the target's HP is at 100%, deal +30% damage\n[DefeatDuel] Gain 3 [DefenseDown]
   PL: [WinDuel] Jeśli HP celu wynosi 100%: obrażenia +30%\n[DefeatDuel] Zyskuje: [DefenseDown] 3
275. [Umiejętność wroga [9012302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [9012302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +2)
277. [Umiejętność wroga [9012302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 5이상이면, 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If target has 5+ [Laceration] Potency, inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: nakłada na następną turę: [Paralysis] 1
278. [Umiejętność wroga [9012303] (ulepszenie 1) — nazwa] 상처 비집기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].name
   limit: do 40 znaków
   EN: Exacerbate Wound
   PL: Rozwieranie Rany
279. [Umiejętność wroga [9012303] (ulepszenie 1) — opis] [WinDuel] [SlashResultUp] 1 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [SlashResultUp]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: [WinDuel] Gain 1 [SlashResultUp]
   PL: [WinDuel] Zyskuje: [SlashResultUp] 1
280. [Umiejętność wroga [9012303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 187 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [9012303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [9012303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Binding] 2
283. [Umiejętność wroga [9012303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 7이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 7+ [Laceration] Potency, deal 20% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 7: dodatkowe obrażenia równe 20% zadanych
284. [Umiejętność wroga [9012303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 7이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [9012304] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012304].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [9012304] (ulepszenie 1) — opis] [OnSucceedEvade] 자신의 정신력 3 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012304].levelList[level=1].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [9012403] (ulepszenie 1) — nazwa] 신경 비집기
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].name
   limit: do 40 znaków
   EN: Nerve Mutilation
   PL: Szarpanie Nerwów
288. [Umiejętność wroga [9012403] (ulepszenie 1) — opis] [WinDuel] [SlashResultUp] 1 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [9012403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 187 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [9012403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [9012403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność wroga [9012403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 7이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [9012403] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 7이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012403].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [9012501] (ulepszenie 1) — nazwa] 쥐사냥
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012501].levelList[level=1].name
   limit: do 40 znaków
   EN: Rat Hunt
   PL: Polowanie na Szczury
295. [Umiejętność wroga [9012501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
296. [Umiejętność wroga [9012501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
297. [Umiejętność wroga [9012501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność wroga [9012502] (ulepszenie 1) — nazwa] 쥐몰이
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012502].levelList[level=1].name
   limit: do 40 znaków
   EN: Rat Herding
   PL: Zaganianie Szczurów
299. [Umiejętność wroga [9012502] (ulepszenie 1) — opis] [WinDuel] 대상의 체력이 80%이상이라면, 피해량 +50%\n[DefeatDuel] [DefenseDown] 2 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [DefeatDuel], [DefenseDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [WinDuel] If the target's HP is at 80%+, deal +50% damage\n[DefeatDuel] Gain 2 [DefenseDown]
   PL: [WinDuel] Jeśli HP celu wynosi co najmniej 80%: obrażenia +50%\n[DefeatDuel] Zyskuje: [DefenseDown] 2
300. [Umiejętność wroga [9012502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [9012502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [9012502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 5이상이면, 피해량의 20%만큼 추가 피해 입힘
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration] Potency, deal 20% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: dodatkowe obrażenia równe 20% zadanych
303. [Umiejętność wroga [9012503] (ulepszenie 1) — nazwa] 불청객 처리술
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper Banishment
   PL: Technika Pozbywania się Intruzów
304. [Umiejętność wroga [9012503] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 3이상 빠르면, 이 스킬 재사용 (최대 1)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than target's by 3 or more, reuse this Skill (once)
   PL: [WhenUse] Przy szybkości o co najmniej 3 większej niż celu: ponowne użycie umiejętności (maks. 1)
305. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10
306. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 216 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력만큼 흐트러짐 손상을 입힘
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Raise target's Stagger Threshold by value equal to [Laceration] on target
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe wartości efektu [Laceration] celu
308. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 12이상이면, [AttackDown] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] If target has 12+ [Laceration], inflict 3 [AttackDown]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 12: nakłada: [AttackDown] 3
310. [Umiejętność wroga [9012503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력이 15이상이면, 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] If target has 15+ [Laceration] Potency, inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Jeśli [Laceration] celu co najmniej 15, nakłada na następną turę: [Vulnerable] 2
311. [Umiejętność wroga [9012504] (ulepszenie 1) — nazwa] 상자 수여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012504].levelList[level=1].name
   limit: do 40 znaków
   EN: Box Conferment
   PL: Wręczenie Pudła
312. [Umiejętność wroga [9012504] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 3이상 빠르면, 합 위력 +2\n[WinDuel] 자신의 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012504].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] If this unit's Speed is faster than the target's by 3 or more, Clash Power +2\n[WinDuel] Heal 10 SP on self
   PL: [WhenUse] Przy szybkości o co najmniej 3 większej niż celu: siła starcia +2\n[WinDuel] Odzyskuje 10 pkt Poczytalności
313. [Umiejętność wroga [9012504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 3 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność wroga [9012504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [9012504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10
316. [Umiejętność wroga [9012505] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012505].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność wroga [9012505] (ulepszenie 1) — opis] [OnSucceedEvade] 자신의 정신력 5 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012505].levelList[level=1].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [9012601] (ulepszenie 1) — nazwa] 청소 시작
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012601].levelList[level=1].name
   limit: do 40 znaków
   EN: Housekeeping Start
   PL: Początek Sprzątania
319. [Umiejętność wroga [9012601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
320. [Umiejętność wroga [9012601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [9012601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [9012602] (ulepszenie 1) — nazwa] 불청객 맞이
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012602].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper Reception
   PL: Powitanie Intruza
323. [Umiejętność wroga [9012602] (ulepszenie 1) — opis] [WinDuel] [PlusCoinValueUp] 1 얻음\n[DefeatDuel] [Sinking] 3 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [PlusCoinValueUp], [DefeatDuel], [Sinking]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: [WinDuel] Gain 1 [PlusCoinValueUp]\n[DefeatDuel] Gain 3 [Sinking]
   PL: [WinDuel] Zyskuje: [PlusCoinValueUp] 1\n[DefeatDuel] Zyskuje: [Sinking] 3
324. [Umiejętność wroga [9012602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 8 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 8
325. [Umiejętność wroga [9012602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
326. [Umiejętność wroga [9012603] (ulepszenie 1) — nazwa] 접객도 2식 구속
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].name
   limit: do 40 znaków
   EN: Reception Arts 2: Bind
   PL: Gościnność, forma 2: Spętanie
327. [Umiejętność wroga [9012603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 위력 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Base Power +1 for every 5 [Sinking] Potency on target (max 2)
   PL: [WhenUse] Moc bazowa +1 za każde 5 punktów efektu [Sinking] celu (maks. 2)
328. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
329. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력이 8이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target has 8+ [Sinking] Potency, Reuse this Coin (1 time max)
   PL: [OnSucceedAttack] Jeśli [Sinking] celu wynosi co najmniej 8: ponowne użycie tej monety (maks. 1 raz)
333. [Umiejętność wroga [9012603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 4, [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackHead] Inflict 4 [DefenseDown] 4 and 1 [Vulnerable]
   PL: [OnSucceedAttackHead] Nakłada: [DefenseDown] 4, [Vulnerable] 1
334. [Umiejętność wroga [9012604] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012604].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
335. [Umiejętność wroga [9012604] (ulepszenie 1) — opis] 턴 종료 시 보호막이 남아있다면, 10만큼 흐트러짐 회복\n보호막 체력을 전부 소모했다면, 마지막 공격자 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012604].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 10\nIf this unit's Shield HP is depleted, the last attacker heals 10 SP
   PL: Jeśli na koniec tury została Tarcza: obniża własny próg przełamania o 10\nPo zużyciu całego HP Tarczy: ostatni atakujący odzyskuje 10 pkt Poczytalności
336. [Umiejętność wroga [9012701] (ulepszenie 1) — nazwa] 청소 개시
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012701].levelList[level=1].name
   limit: do 40 znaków
   EN: Commence Housekeeping
   PL: Rozpoczęcie Sprzątania
337. [Umiejętność wroga [9012701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Umiejętność wroga [9012701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Umiejętność wroga [9012701] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012701].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Paralysis] 1
340. [Umiejętność wroga [9012702] (ulepszenie 1) — nazwa] 불청객 응대
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012702].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper Response
   PL: Obsłużenie Intruza
341. [Umiejętność wroga [9012702] (ulepszenie 1) — opis] [WinDuel] [PlusCoinValueUp] 1 얻음\n[DefeatDuel] [Sinking] 3 얻음
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012702].levelList[level=1].desc
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [9012702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Umiejętność wroga [9012702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [9012703] (ulepszenie 1) — nazwa] 접객도 2식 탈력
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].name
   limit: do 40 znaków
   EN: Reception Arts 2: Topple
   PL: Gościnność, forma 2: Osłabienie
345. [Umiejętność wroga [9012703] (ulepszenie 1) — opis] 대상의 [Sinking] 위력 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Base Power +1 for every 5 [Sinking] Potency on target (max 2)
   PL: Moc bazowa +1 za każde 5 punktów efektu [Sinking] celu (maks. 2)
346. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 횟수 4이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target has 4+ [Sinking] Count, Reuse this Coin (1 time max)
   PL: [OnSucceedAttack] Jeśli [Sinking] celu ma licznik co najmniej 4: ponowne użycie tej monety (maks. 1)
351. [Umiejętność wroga [9012703] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackDown] 4, [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AttackDown], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 4 [AttackDown] and 1 [Paralysis] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [AttackDown] 4, [Paralysis] 1
352. [Umiejętność wroga [9012704] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012704].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [9012704] (ulepszenie 1) — opis] 턴 종료 시 보호막이 남아있다면, 10만큼 흐트러짐 회복\n보호막 체력을 전부 소모했다면, 마지막 공격자 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012704].levelList[level=1].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [9101401] (ulepszenie 1) — nazwa] 노크
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].name
   limit: do 40 znaków
   EN: Knocking
   PL: Pukanie
355. [Umiejętność wroga [9101401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 위력이 5이상이면, [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking], [AttackDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [WhenUse] If target has 5+ [Sinking] Potency, inflict 1 [AttackDown]
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 5: nakłada: [AttackDown] 1
356. [Umiejętność wroga [9101401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [9101401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [9101401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [9101401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [9101402] (ulepszenie 1) — nazwa] 청소 시간이다!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101402].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Clean!
   PL: Czas sprzątania!
361. [Umiejętność wroga [9101402] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 10이하라면, [AttackDown] 2 부여\n[WinDuel] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101402].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AttackDown], [WinDuel], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [WinDuel] = [합 승리시] / [Clash Win]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] If the target is at 10 or less SP, inflict 2 [AttackDown]\n[WinDuel] Inflict 1 [Vulnerable]
   PL: [WhenUse] Jeśli Poczytalność celu to 10 lub mniej: nakłada: [AttackDown] 2\n[WinDuel] Nakłada: [Vulnerable] 1
362. [Umiejętność wroga [9101402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 더하기 코인 약화 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Plus Coin Drop next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Osłabienie Monet Dodatnich 1
363. [Umiejętność wroga [9101402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [9101402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
365. [Umiejętność wroga [9101403] (ulepszenie 1) — nazwa] 마님의 분부대로...!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].name
   limit: do 40 znaków
   EN: As Mistress Commands...!
   PL: Jak rozkaże pani…!
366. [Umiejętność wroga [9101403] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 위력 3당 기본 위력 +1 (최대 3)\n[WinDuel] 모든 아군 정신력 5 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Base Power +1 for every 3 [Sinking] Potency on target (max 3)\n[WinDuel] All allies heal 5 SP
   PL: [WhenUse] Moc bazowa +1 za każde 3 punkty efektu [Sinking] celu (maks. 3)\n[WinDuel] Wszyscy sojusznicy odzyskują 5 pkt Poczytalności
367. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Sinking]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttackHead] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttackHead] Nakłada: [Sinking] (licznik +2)
369. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [EchoOfMansion] 2 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EchoOfMansion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EchoOfMansion] = 저택의 메아리 / Echoes of the Manor
   EN: [OnSucceedAttack] Inflict 2 [EchoOfMansion] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [EchoOfMansion] 2
372. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [9101403] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101403].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [9101404] (ulepszenie 1) — nazwa] 먼지...한 톨 없이!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].name
   limit: do 40 znaków
   EN: Not Even a Speck of Dust!
   PL: Ani pyłku…!
375. [Umiejętność wroga [9101404] (ulepszenie 1) — opis] [StartBattle] 자신을 포함한 모든 아군에게 [AttackUp] 3, 정신력 15 회복\n[StartBattle] 자신을 제외한 모든 아군에게 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [Vulnerable]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Vulnerable] = 취약 / Fragile
   EN: [StartBattle] Apply 3 [AttackUp] and heal 15 SP for all allies, including this unit\n[StartBattle] Inflict 1 [Vulnerable] to all other allies
   PL: [StartBattle] Wszyscy sojusznicy (w tym ta jednostka): [AttackUp] 3, +15 pkt Poczytalności\n[StartBattle] Wszyscy inni sojusznicy: [Vulnerable] 1
376. [Umiejętność wroga [9101404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] Potency on target. Reduce [Sinking] Count on target by 1
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Przygnębienia równe [Sinking] celu. [Sinking] celu: licznik -1
377. [Umiejętność wroga [9101404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [9101404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność wroga [9101404] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Umiejętność wroga [9101404] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상의 [Sinking] 횟수가 3이상이면, 이 코인 재사용. (최대 2회)
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target has 3+ [Sinking] Count, Reuse this Coin (twice)
   PL: [OnSucceedAttack] Jeśli [Sinking] celu ma licznik co najmniej 3: ponowne użycie tej monety (maks. 2)
381. [Umiejętność wroga [9101405] (ulepszenie 1) — nazwa] 쥐새끼 같은 놈!
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101405].levelList[level=1].name
   limit: do 40 znaków
   EN: Slippery Rat!
   PL: Śliski szczur!
382. [Umiejętność wroga [9101405] (ulepszenie 1) — opis] 턴 종료 시 보호막이 남아있다면, 50만큼 흐트러짐 회복\n보호막 체력을 전부 소모했다면, 모든 적의 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101405].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 50\nIf this unit's Shield HP is depleted, all enemies heal 10 SP
   PL: Jeśli na koniec tury została Tarcza: obniża własny próg przełamania o 50\nPo zużyciu całego HP Tarczy: wszyscy wrogowie odzyskują 10 pkt Poczytalności
383. [Umiejętność wroga [9011404] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011404].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c6p1] Pasywka wroga: Passives_Enemy-a1c6p1
- plik gry: `Passives_Enemy-a1c6p1.json`

384. [[a1c6p1] Pasywka wroga [9011601] — nazwa] 너로...구
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].name
   limit: do 40 znaków
   EN: It's... you...
   PL: To… ty…
385. [[a1c6p1] Pasywka wroga [9011601] — opis] 전투 시작 시 체력이 가장 낮은 적이라면, 피해량 +10%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].desc
   limit: do 120 znaków
   EN: Deal +10% damage to targets with the least HP
   PL: Jeśli cel na początku walki to wróg z najniższym HP: obrażenia +10%
386. [[a1c6p1] Pasywka wroga [9011601] — podsumowanie] 피해량 +10%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].summary
   limit: do 120 znaków
   EN: Damage +10%
   PL: Obrażenia +10%
387. [[a1c6p1] Pasywka wroga [9011801] — nazwa] ...
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].name
   limit: do 40 znaków
   EN: ...
   PL: …
388. [[a1c6p1] Pasywka wroga [9011801] — opis] 합 패배시, 대상의 정신력 3 피해
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].desc
   limit: do 120 znaków
   EN: Target takes 3 SP damage if this unit loses the clash
   PL: Po przegranym starciu zadaje celowi 3 pkt obrażeń Poczytalności
389. [[a1c6p1] Pasywka wroga [9011801] — podsumowanie] 대상의 정신력 3 피해
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].summary
   limit: do 120 znaków
   EN: Target takes 3 SP damage
   PL: Zadaje celowi 3 pkt obrażeń Poczytalności
390. [[a1c6p1] Pasywka wroga [9012001] — nazwa] 정돈
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].name
   limit: do 40 znaków
   EN: Cleaning
   PL: Ład
391. [[a1c6p1] Pasywka wroga [9012001] — opis] 스킬 사용시 대상의 체력이 50%미만일 때, 스킬 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].desc
   limit: do 120 znaków
   EN: When using a Skill, if target's HP is below 50%, Skill Power +1
   PL: Gdy przy użyciu umiejętności HP celu jest poniżej 50%: moc umiejętności +1
392. [[a1c6p1] Pasywka wroga [9012001] — podsumowanie] 스킬 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].summary
   limit: do 120 znaków
   EN: Skill Power +1
   PL: Moc umiejętności +1
393. [[a1c6p1] Pasywka wroga [9012201] — nazwa] 정리
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].name
   limit: do 40 znaków
   EN: Organizing
   PL: Porządkowanie
394. [[a1c6p1] Pasywka wroga [9012201] — opis] 스킬 사용 시 대상의 체력이 50%미만일 때, 피해량 +30%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].desc
   limit: do 120 znaków
   EN: When using a Skill, if target's HP is below 50%, deal +30% damage
   PL: Gdy przy użyciu umiejętności HP celu jest poniżej 50%: obrażenia +30%
395. [[a1c6p1] Pasywka wroga [9012201] — podsumowanie] 피해량 +30%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].summary
   limit: do 120 znaków
   EN: Damage +30%
   PL: Obrażenia +30%
396. [[a1c6p1] Pasywka wroga [9012301] — nazwa] 독 안에 든 쥐
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].name
   limit: do 40 znaków
   EN: Dead End
   PL: Szczur w Pułapce
397. [[a1c6p1] Pasywka wroga [9012301] — opis] 스킬 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].desc
   limit: do 120 znaków
   EN: When using a Skill, if this unit's Speed is faster than the target's, Clash Power +1
   PL: Gdy przy użyciu umiejętności własna szybkość jest większa niż celu: siła starcia +1
398. [[a1c6p1] Pasywka wroga [9012301] — podsumowanie] 합 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].summary
   limit: do 120 znaków
   EN: Clash Power +1
   PL: Siła starcia +1
399. [[a1c6p1] Pasywka wroga [9012501] — nazwa] 쥐사냥
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].name
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [[a1c6p1] Pasywka wroga [9012501] — opis] 스킬 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].desc
   limit: do 150 znaków
   EN: When using a Skill, if this unit's Speed is faster than the target's, gain Clash Power +1 and deal +20% damage
   PL: Gdy przy użyciu umiejętności szybkość jest większa niż celu: siła starcia +1, obrażenia +20%
401. [[a1c6p1] Pasywka wroga [9012501] — podsumowanie] 합 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].summary
   limit: do 120 znaków
   EN: Clash Power +1, deal +20% damage
   PL: Siła starcia +1, obrażenia +20%
402. [[a1c6p1] Pasywka wroga [9012601] — nazwa] 최선을... 다하겠습니다
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012601].name
   limit: do 40 znaków
   EN: I Will... Do My Best
   PL: Dam… z siebie wszystko
403. [[a1c6p1] Pasywka wroga [9012601] — opis] 턴 종료시 흐트러짐 상태가 되었을 때, 정신력 12 회복. 다음 턴에 방어 레벨 감소 2 얻음. (최대 1회)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012601].desc
   limit: do 120 znaków
   EN: Turn End: if Staggered, heal 12 SP. Gain 2 Defense Level Down next turn. (one time max)
   PL: Przełamanie na koniec tury: +12 pkt Poczytalności. Na następną turę Spadek Poziomu Obrony 2. (maks. 1 raz)
404. [[a1c6p1] Pasywka wroga [9012602] — nazwa] 죄송합니다...마님!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].name
   limit: do 40 znaków
   EN: Apologies... Mistress!
   PL: Przepraszam… pani!
405. [[a1c6p1] Pasywka wroga [9012602] — opis] 턴 종료 시 패닉 상태에서 벗어났다면, 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].desc
   limit: do 120 znaków
   EN: Turn End: if this unit recovered from Panic, gain 1 Attack Power Up next turn
   PL: Jeśli na koniec tury panika ustała, zyskuje na następną turę Wzrost Mocy Ataku 1
406. [[a1c6p1] Pasywka wroga [9012602] — podsumowanie] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].summary
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up next turn
   PL: Zyskuje na następną turę Wzrost Mocy Ataku 1
407. [[a1c6p1] Pasywka wroga [9101401] — nazwa] 제대로 치워주지...
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101401].name
   limit: do 40 znaków
   EN: I'll Clean You Up...
   PL: Porządnie cię sprzątnę…
408. [[a1c6p1] Pasywka wroga [9101401] — opis] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101401].desc
   limit: do 150 znaków
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (1 max)
   PL: Jeśli na koniec tury jest przełamanie: kończy je i odzyskuje 20 pkt Poczytalności. Na następną turę Wzrost Poziomu Ataku 1. (maks. 1)
409. [[a1c6p1] Pasywka wroga [9101402] — nazwa] 무례한 것!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].name
   limit: do 40 znaków
   EN: Insolent Fool!
   PL: Bezczelny!
410. [[a1c6p1] Pasywka wroga [9101402] — opis] 대상이 자신보다 속도가 낮다면, 합 위력 +2
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Clash Power +2
   PL: Jeśli szybkość celu jest niższa: siła starcia +2
411. [[a1c6p1] Pasywka wroga [9101402] — podsumowanie] 합 위력 +2
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].summary
   limit: do 120 znaków
   EN: Clash Power +2
   PL: Siła starcia +2
412. [[a1c6p1] Pasywka wroga [9101403] — nazwa] 마님의 소리가...!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].name
   limit: do 40 znaków
   EN: The Mistress's Voice...!
   PL: Głos pani…!
413. [[a1c6p1] Pasywka wroga [9101403] — opis] 한 공격 스킬의 코인이 모두 앞면이라면, 정신력 10 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].desc
   limit: do 120 znaków
   EN: Heal 10 SP when every Coin of an Attack Skill flips heads
   PL: Jeśli wszystkie monety jednej umiejętności ataku wypadną orłem: odzyskuje 10 pkt Poczytalności
414. [[a1c6p1] Pasywka wroga [9101403] — podsumowanie] 정신력 10 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].summary
   limit: do 120 znaków
   EN: Heal 10 SP
   PL: Odzyskuje 10 pkt Poczytalności
415. [[a1c6p1] Pasywka wroga [9101404] — nazwa] 마님, 보고 계신가요?!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101404].name
   limit: do 50 znaków
   EN: Will You Witness Me, Mistress?!
   PL: Pani, czy pani to widzi?!
416. [[a1c6p1] Pasywka wroga [9101404] — opis] 공격시 대상에게 침잠이 있고 대상의 정신력이 -15이하라면, 다음 턴에 공격 레벨 증가 3 얻음. (대상당 한 번)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101404].desc
   limit: do 160 znaków
   EN: If the target has Sinking, and if the target has -15 or less SP, gain 3 Offense Level Up next turn. (once per target)
   PL: Jeśli przy ataku cel ma Zatonięcie i Poczytalność -15 lub mniej: na następną turę Wzrost Poziomu Ataku 3. (raz na cel)
417. [[a1c6p1] Pasywka wroga [9999999] — nazwa] 패닉 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999999].name
   limit: do 40 znaków
   EN: Panic Recovery
   PL: Wyjście z Paniki
418. [[a1c6p1] Pasywka wroga [9999999] — opis] 턴 종료 시 패닉 상태라면 정신력이 0이됨.
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999999].desc
   limit: do 120 znaków
   EN: Turn End: if in Panic, reset SP to 0.
   PL: Jeśli na koniec tury trwa panika, Poczytalność wraca do 0.
419. [[a1c6p1] Pasywka wroga [9999998] — nazwa] 패닉 변경 불가
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999998].name
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała Panika
420. [[a1c6p1] Pasywka wroga [9999998] — opis] 패닉 유형을 변경하는 버프 획득 시, 패닉 유형이 변경되지 않음. 대신 정신력이 없는 대상에게 부여되는 효과가 부여됨
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999998].desc
   limit: do 240 znaków
   EN: This unit's Panic Type does not change when inflicted with an effect that changes Panic Types. Instead, this unit is inflicted with an effect that is inflicted against Non-SP Units.
   PL: Przy zyskaniu wzmocnienia zmieniającego typ paniki typ się nie zmienia, lecz nakładany jest efekt przeznaczony dla celów bez Poczytalności

## [a1c6p2] Wróg / część: Enemies-a1c6p2
- plik gry: `Enemies-a1c6p2.json`

421. [[a1c6p2] Wróg / część [90128] — nazwa] 완고한 외우피 해결사
   źródło: Enemies-a1c6p2.json :: dataList[id=90128].name
   limit: do 40 znaków
   EN: Stubborn Öufi Fixer
   PL: Uparty Fikser Öufi
422. [[a1c6p2] Wróg / część [90129] — nazwa] 철저한 외우피 해결사
   źródło: Enemies-a1c6p2.json :: dataList[id=90129].name
   limit: do 40 znaków
   EN: Precise Öufi Fixer
   PL: Skrupulatny Fikser Öufi
423. [[a1c6p2] Wróg / część [90130] — nazwa] 외우피 해결사 부장
   źródło: Enemies-a1c6p2.json :: dataList[id=90130].name
   limit: do 40 znaków
   EN: Öufi Assoc. Director
   PL: Dyrektor Stowarzyszenia Öufi
424. [[a1c6p2] Wróg / część [90131] — nazwa] 심취한 약지 연구원?
   źródło: Enemies-a1c6p2.json :: dataList[id=90131].name
   limit: do 50 znaków
   EN: Enamored Researcher of the Ring?
   PL: Zauroczony badacz Serdecznego Palca?
425. [[a1c6p2] Wróg / część [90132] — nazwa] 광적인 약지 연구원?
   źródło: Enemies-a1c6p2.json :: dataList[id=90132].name
   limit: do 40 znaków
   EN: Mad Researcher of the Ring?
   PL: Opętany badacz Serdecznego Palca?
426. [[a1c6p2] Wróg / część [90133] — nazwa] 점묘파 약지 연구원?
   źródło: Enemies-a1c6p2.json :: dataList[id=90133].name
   limit: do 50 znaków
   EN: Pointillist Researcher of the Ring?
   PL: Pointylista Serdecznego Palca?
427. [[a1c6p2] Wróg / część [91015] — nazwa] 힌들리
   źródło: Enemies-a1c6p2.json :: dataList[id=91015].name
   limit: do 40 znaków
   EN: Hindley
   PL: Hindley
428. [[a1c6p2] Wróg / część [8204] — nazwa] 데드레빗츠 보스
   źródło: Enemies-a1c6p2.json :: dataList[id=8204].name
   limit: do 40 znaków
   EN: Dead Rabbits Boss
   PL: Szef Dead Rabbits
429. [[a1c6p2] Wróg / część [8159] — nazwa] 나태 죄종?
   źródło: Enemies-a1c6p2.json :: dataList[id=8159].name
   limit: do 40 znaków
   EN: Peccatulum Pigritiae?
   PL: Peccatulum Pigritiae?
430. [[a1c6p2] Wróg / część [8160] — nazwa] 탐식 죄종?
   źródło: Enemies-a1c6p2.json :: dataList[id=8160].name
   limit: do 40 znaków
   EN: Peccatulum Gulae?
   PL: Peccatulum Gulae?
431. [[a1c6p2] Wróg / część [8162] — nazwa] 기묘한 데드레빗츠 단원
   źródło: Enemies-a1c6p2.json :: dataList[id=8162].name
   limit: do 50 znaków
   EN: Bizarre Dead Rabbits Henchman
   PL: Dziwaczny zbir Dead Rabbits
432. [[a1c6p2] Wróg / część [8163] — nazwa] 뒤덮인 데드레빗츠 단원
   źródło: Enemies-a1c6p2.json :: dataList[id=8163].name
   limit: do 40 znaków
   EN: Veiled Dead Rabbits Henchman
   PL: Okryty zbir Dead Rabbits
433. [[a1c6p2] Wróg / część [8164] — nazwa] 히스클리프?
   źródło: Enemies-a1c6p2.json :: dataList[id=8164].name
   limit: do 40 znaków
   EN: Heathcliff?
   PL: Heathcliff?
434. [[a1c6p2] Wróg / część [8165] — nazwa] 빼앗겨 울부짖는 힌들리
   źródło: Enemies-a1c6p2.json :: dataList[id=8165].name
   limit: do 40 znaków
   EN: Hindley, The Reaved Lamenter
   PL: Hindley, Lamentujący Ograbiony
435. [[a1c6p2] Wróg / część [90134] — nazwa] 기묘한 데드레빗츠 단원
   źródło: Enemies-a1c6p2.json :: dataList[id=90134].name
   (powtórzenie elementu 431 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [[a1c6p2] Wróg / część [90135] — nazwa] 뒤덮인 데드레빗츠 단원
   źródło: Enemies-a1c6p2.json :: dataList[id=90135].name
   (powtórzenie elementu 432 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c6p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c6p2
- grupa rozdziału/trybu: `a1c6p2` · plik: `Skills_Abnormality-a1c6p2.json`

437. [Umiejętność wroga [815901] (ulepszenie 1) — nazwa] 손아귀
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815901].levelList[level=1].name
   limit: do 40 znaków
   EN: Grasp
   PL: Uchwyt
438. [Umiejętność wroga [815901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여. [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Umiejętność wroga [815901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 282 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [815902] (ulepszenie 1) — nazwa] 돌 쌓기
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].name
   limit: do 40 znaków
   EN: Piling Rocks
   PL: Układanie Kamieni
441. [Umiejętność wroga [815902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 5 이상이면, 합 위력 +1
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 5+ [Vibration], Clash Power +1
   PL: [WhenUse] Jeśli [Vibration] celu wynosi co najmniej 5: siła starcia +1
442. [Umiejętność wroga [815902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
443. [Umiejętność wroga [815902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [815902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 8 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 8 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 8
445. [Umiejętność wroga [815902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [815903] (ulepszenie 1) — nazwa] 나태한 짓누름
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815903].levelList[level=1].name
   limit: do 40 znaków
   EN: Slothful Press
   PL: Leniwe Przygniecenie
447. [Umiejętność wroga [815903] (ulepszenie 1) — opis] [WhenUse] 자신보다 속도가 낮다면, 차이만큼 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815903].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, Clash Power +1 for each Speed difference (max 3)
   PL: [WhenUse] Jeśli szybkość celu jest niższa: siła starcia +1 za każdy punkt różnicy (maks. 3)
448. [Umiejętność wroga [815903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [Umiejętność wroga [815903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Umiejętność wroga [815903] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815903].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [Umiejętność wroga [815904] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815904].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Umiejętność wroga [815904] (ulepszenie 1) — opis] [WhenUse] [Protection] 3 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=815904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 3 [Protection]
   PL: [WhenUse] Zyskuje: [Protection] 3
453. [Umiejętność wroga [816001] (ulepszenie 1) — nazwa] 깨물기
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816001].levelList[level=1].name
   limit: do 40 znaków
   EN: Maul
   PL: Pogryzienie
454. [Umiejętność wroga [816001] (ulepszenie 1) — opis] 이 공격 스킬 적중시 다음 턴에 [TakeHpHealIncrease]를 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TakeHpHealIncrease]
   znaczenie tagów: [TakeHpHealIncrease] = 체력 회복 증가 / HP Healing Boost
   EN: When this Attack Skill hits, gain [TakeHpHealIncrease] next turn
   PL: Po trafieniu tą umiejętnością ataku zyskuje na następną turę: [TakeHpHealIncrease]
455. [Umiejętność wroga [816001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [816001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [816002] (ulepszenie 1) — nazwa] 식사 시간
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].name
   limit: do 40 znaków
   EN: Devouring
   PL: Pora Posiłku
458. [Umiejętność wroga [816002] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Burst]이 있다면, 기본 위력 +1
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has [Burst], Base Power +1
   PL: [WhenUse] Jeśli cel ma efekt [Burst]: moc bazowa +1
459. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 3 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Core and Part both gain 3 HP
   PL: [OnSucceedAttackHead] Korpus i części odzyskują 3 HP
461. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 3 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 460 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 3 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 460 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Umiejętność wroga [816002] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 3 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816002].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 460 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [816003] (ulepszenie 1) — nazwa] 탐욕스러운 식사 시간
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].name
   limit: do 40 znaków
   EN: Ravenous Devouring
   PL: Chciwa Pora Posiłku
468. [Umiejętność wroga [816003] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 5 이상이면, [DefenseDown] 2 부여\n자신의 [TakeHpHealIncrease] 수치만큼, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefenseDown], [TakeHpHealIncrease]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [TakeHpHealIncrease] = 체력 회복 증가 / HP Healing Boost
   EN: [WhenUse] If target has 5+ [Burst], inflict 2 [DefenseDown]\nGain +1 Base Power for every [TakeHpHealIncrease] value on self (max 3)
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 5: nakłada: [DefenseDown] 2\nMoc bazowa +1 za każdy punkt efektu [TakeHpHealIncrease] na sobie (maks. 3)
469. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 5 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Core and Part both gain 5 HP
   PL: [OnSucceedAttackHead] Korpus i części odzyskują 5 HP
471. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
472. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 5 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 5 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [816003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttackHead] 본체 및 부위 체력 5 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [816004] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816004].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
478. [Umiejętność wroga [816004] (ulepszenie 1) — opis] 자신의 본체 체력이 50%이하라면, 이 스킬의 코인 적중시 본체 및 부위 체력 10 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816004].levelList[level=1].desc
   limit: do 120 znaków
   EN: At less than 50% Core HP, Core and Part heal on Coin Hit
   PL: Jeśli HP Korpusu to 50% lub mniej: po trafieniu monetą tej umiejętności Korpus i części odzyskują 10 HP
479. [Umiejętność wroga [816004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +2)
480. [Umiejętność wroga [816004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [816401] (ulepszenie 1) — nazwa] 배트치기
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816401].levelList[level=1].name
   limit: do 40 znaków
   EN: Bat Bash
   PL: Cios Kijem
482. [Umiejętność wroga [816401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [816401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [816402] (ulepszenie 1) — nazwa] 내려박기
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].name
   limit: do 40 znaków
   EN: Smackdown
   PL: Przyłożenie z Góry
485. [Umiejętność wroga [816402] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Enhancement], [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Enhancement], [AttackDmgUp]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [WinDuel] Gain 1 [Enhancement] and 1 [AttackDmgUp] next turn
   PL: [WinDuel] Zyskuje na następną turę: [Enhancement] 1, [AttackDmgUp] 1
486. [Umiejętność wroga [816402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [816402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność wroga [816402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [816402] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]만큼 [Laceration] 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816402].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict [Laceration] equal to [Burst] on target
   PL: [OnSucceedAttack] Nakłada: [Laceration] o wartości równej [Burst] celu
490. [Umiejętność wroga [816403] (ulepszenie 1) — nazwa] 분풀기
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].name
   limit: do 40 znaków
   EN: Upheaval
   PL: Wyładowanie Złości
491. [Umiejętność wroga [816403] (ulepszenie 1) — opis] 대상의 [Burst]이 5 이상이면, 합 위력 +1\n대상의 [Laceration]이 5 이상이면, 합 위력 +1\n[WinDuel] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Laceration], [WinDuel]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If target has 5+ [Burst], Clash Power +1\nIf target has 5+ [Laceration], Clash Power +1\n[WinDuel] Inflict +3 [Burst] Count
   PL: Jeśli [Burst] celu co najmniej 5: siła starcia +1\nJeśli [Laceration] celu co najmniej 5: siła starcia +1\n[WinDuel] Nakłada: [Burst] (licznik +3)
492. [Umiejętność wroga [816403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +1
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Next Coin has +1 Power
   PL: [OnSucceedAttackHead] Moc następnej monety +1
493. [Umiejętność wroga [816403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Next Coin has +2 Power
   PL: [OnSucceedAttackHead] Moc następnej monety +2
494. [Umiejętność wroga [816403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
495. [Umiejętność wroga [816403] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [816404] (ulepszenie 1) — nazwa] 속죄의 시간이다
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Repent
   PL: Czas Pokuty
497. [Umiejętność wroga [816404] (ulepszenie 1) — opis] [CantChangeTarget]
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantChangeTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantChangeTarget]
   PL: [CantChangeTarget]
498. [Umiejętność wroga [816404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수  3, [Burst]  횟수 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Laceration] Count and 3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3), [Burst] (licznik +3)
499. [Umiejętność wroga [816404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3, [Burst] 3
500. [Umiejętność wroga [816404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3, [Burst] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Umiejętność wroga [816404] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816404].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Enhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttack] Gain 1 [Enhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Enhancement] 1
502. [Umiejętność wroga [816405] (ulepszenie 1) — nazwa] 더욱 고통스러워야해!
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816405].levelList[level=1].name
   limit: do 40 znaków
   EN: You Must Suffer More!
   PL: Musisz cierpieć bardziej!
503. [Umiejętność wroga [816405] (ulepszenie 1) — opis] [CantChangeTarget]\n[WinDuel] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WinDuel], [Burst]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture
   EN: [CantChangeTarget]\n[WinDuel] Inflict 3 [Burst] Count
   PL: [CantChangeTarget]\n[WinDuel] Nakłada: [Burst] (licznik +3)
504. [Umiejętność wroga [816405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +1
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [816405] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność wroga [816405] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność wroga [816406] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816406].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność wroga [816406] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Enhancement]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WhenUse] Gain 1 [Enhancement] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Enhancement] 1
509. [Umiejętność wroga [816407] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816407].levelList[level=1].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [816407] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816407].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Umiejętność wroga [816407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [816501] (ulepszenie 1) — nazwa] 치워주마
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816501].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Remove You
   PL: Usunę Cię
513. [Umiejętność wroga [816501] (ulepszenie 1) — opis] 이 공격 스킬이 입힌 피해량의 10%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816501].levelList[level=1].desc
   limit: do 120 znaków
   EN: Core and Part heal by 10% of the damage dealt by this Attack Skill
   PL: Korpus i części odzyskują HP równe 10% obrażeń zadanych tą umiejętnością ataku
514. [Umiejętność wroga [816501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] Gain 1 [AttackUp]
   PL: [OnSucceedAttack] Zyskuje: [AttackUp] 1
515. [Umiejętność wroga [816501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Umiejętność wroga [816501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Agility]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttackHead] Gain 1 [Agility] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: [Agility] 1
517. [Umiejętność wroga [816502] (ulepszenie 1) — nazwa] 빌어먹을 놈
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816502].levelList[level=1].name
   limit: do 40 znaków
   EN: Bloody Bastard!
   PL: Cholerny drań!
518. [Umiejętność wroga [816502] (ulepszenie 1) — opis] 대상보다 속도가 빠르다면, 합 위력+2
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816502].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's Clash Power +2
   PL: Jeśli szybkość jest większa niż celu: siła starcia +2
519. [Umiejętność wroga [816502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4 (licznik +2)
520. [Umiejętność wroga [816502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Umiejętność wroga [816502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상보다 속도가 3이상 빠르다면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this unit's Speed is faster than the target's by 3 or more, reuse this Coin (once)
   PL: [OnSucceedAttack] Przy szybkości o co najmniej 3 większej niż celu: ponowne użycie monety (maks. 1)
522. [Umiejętność wroga [816503] (ulepszenie 1) — nazwa] 내 집이다!
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].name
   limit: do 40 znaków
   EN: This Is My Home!
   PL: To mój dom!
523. [Umiejętność wroga [816503] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격\n[WhenUse] 대상의 현재 체력 비율이 70% 미만이면, 합 위력 +2
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Prioritize targets with the least HP\n[WhenUse] If target has less than 70% HP, Clash Power +2
   PL: Atakuje najpierw cel z najniższym HP\n[WhenUse] Jeśli aktualne HP celu jest poniżej 70%: siła starcia +2
524. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1
525. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +2)
527. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 20이상이면, 피해량 +100%
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 20+ [Laceration], deal +100% damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 20: obrażenia +100%
529. [Umiejętność wroga [816503] (ulepszenie 1) — moneta 4, efekt 2 — opis] [EnemyKill] 이 스킬 재사용 (최대 1)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816503].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Reuse this Skill (1 time max)
   PL: [EnemyKill] Ponowne użycie tej umiejętności (maks. 1)
530. [Umiejętność wroga [816504] (ulepszenie 1) — nazwa] 네놈만은…
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816504].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Get You...!
   PL: Ciebie jednego…!
531. [Umiejętność wroga [816504] (ulepszenie 1) — opis] 히스클리프 우선 공격\n[WhenUse] 속도가 가장 낮은 적일 경우, 기본 위력 +3\n[WhenUse] 다음 턴에 [AaCfPbBe], [Vulnerable] 2, [Paralysis] 3, [Binding] 5 부여
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816504].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AaCfPbBe], [Vulnerable], [Paralysis], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPbBe] = 사냥감 표시 / Marked Prey; [Vulnerable] = 취약 / Fragile; [Paralysis] = 마비 / Paralyze; [Binding] = 속박 / Bind
   EN: Prioritizes Heathcliff\n[WhenUse] If the target is the enemy with the slowest Speed, Base Power +3\n[WhenUse] Inflict [AaCfPbBe], 2 [Vulnerable], 3 [Paralysis], and 5 [Binding] next turn
   PL: Atakuje najpierw Heathcliffa\n[WhenUse] Gdy cel to najwolniejszy wróg: moc bazowa +3\n[WhenUse] Nakłada na następną turę: [AaCfPbBe], [Vulnerable] 2, [Paralysis] 3, [Binding] 5
532. [Umiejętność wroga [816504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] Gain 1 [AttackUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackUp] 1
533. [Umiejętność wroga [816504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Umiejętność wroga [816505] (ulepszenie 1) — nazwa] 돌려줘…!!
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].name
   limit: do 40 znaków
   EN: Give It Back...!!
   PL: Oddawaj…!!
535. [Umiejętność wroga [816505] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
536. [Umiejętność wroga [816505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AttackUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttackHead] Gain 2 [AttackUp] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: [AttackUp] 2
537. [Umiejętność wroga [816505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [816505] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [816505] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 10+ [Laceration], deal 30% of damage dealt as Blunt damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu co najmniej 10: obrażenia od Uderzenia równe 30% zadanych
540. [Umiejętność wroga [816505] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5이상이면, 피해량의 50%만큼 체력 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816505].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], heal by 50% of damage dealt
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: odzyskuje HP równe 50% obrażeń
541. [Umiejętność wroga [816506] (ulepszenie 1) — nazwa] 이 새끼가…
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816506].levelList[level=1].name
   limit: do 40 znaków
   EN: You Little...
   PL: Ty gnoju…
542. [Umiejętność wroga [816506] (ulepszenie 1) — opis] [AaCfPbBe]을 가지고 있는 대상 우선 공격\n대상의 속도가 자신보다 3 이상 낮다면, 이 스킬 재사용 (최대 1)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816506].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPbBe]
   znaczenie tagów: [AaCfPbBe] = 사냥감 표시 / Marked Prey
   EN: Prioritizes targets with [AaCfPbBe]\nIf this unit's Speed is faster than the target's by 3 or more, reuse this Skill (1 time max)
   PL: Atakuje najpierw cel z efektem [AaCfPbBe]\nPrzy szybkości celu niższej o co najmniej 3: ponowne użycie tej umiejętności (maks. 1)
543. [Umiejętność wroga [816506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal Core and Part by 50% of damage dealt
   PL: [OnSucceedAttack] Korpus i części odzyskują HP równe 50% zadanych obrażeń
544. [Umiejętność wroga [816506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Umiejętność wroga [816507] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816507].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [816507] (ulepszenie 1) — opis] 턴 종료시 보호막 체력이 남아있다면, 다음 턴에 [Protection] 4 얻음
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816507].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: If this Unit has remaining Shield HP at Turn End, gain 4 [Protection] next turn
   PL: Jeśli na koniec tury zostało HP Tarczy, zyskuje na następną turę: [Protection] 4
547. [Umiejętność wroga [816508] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816508].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [816508] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [Binding] 1 부여 (최대 2)
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816508].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Binding]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind
   EN: [OnSucceedEvade] Inflict 1 [Binding] next turn (2 times max)
   PL: [OnSucceedEvade] Nakłada na następną turę: [Binding] 1 (maks. 2)
549. [Umiejętność wroga [816509] (ulepszenie 1) — nazwa] 여긴 내자리야!
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].name
   limit: do 40 znaków
   EN: This is My Place!
   PL: To moje miejsce!
550. [Umiejętność wroga [816509] (ulepszenie 1) — opis] 자신의 속도가 대상보다 높으면 코인 위력 +1
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Coin Power +1
   PL: Jeśli szybkość jest większa niż celu: moc monety +1
551. [Umiejętność wroga [816509] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Umiejętność wroga [816509] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Umiejętność wroga [816509] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Umiejętność wroga [816509] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność wroga [816509] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 70%만큼 체력 회복
   źródło: Skills_Abnormality-a1c6p2.json :: dataList[id=816509].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 10+ [Laceration], heal by 70% of damage dealt
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 10: odzyskuje HP równe 70% obrażeń

## [a1c6p2] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c6p2
- grupa rozdziału/trybu: `a1c6p2` · plik: `Skills_Enemy-a1c6p2.json`

556. [Umiejętność wroga [9012801] (ulepszenie 1) — nazwa] 위반자 저지
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012801].levelList[level=1].name
   limit: do 40 znaków
   EN: Deter Rulebreakers
   PL: Powstrzymanie Naruszycieli
557. [Umiejętność wroga [9012801] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Laceration]이 있다면, 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has [Laceration], heal 4 SP
   PL: [WhenUse] Jeśli cel ma efekt [Laceration]: odzyskuje 4 pkt Poczytalności
558. [Umiejętność wroga [9012801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [9012801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [9012802] (ulepszenie 1) — nazwa] 규약 집행
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].name
   limit: do 40 znaków
   EN: Rule Execution
   PL: Egzekwowanie Przepisów
561. [Umiejętność wroga [9012802] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
562. [Umiejętność wroga [9012802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [9012802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], heal 5 SP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: odzyskuje 5 pkt Poczytalności
564. [Umiejętność wroga [9012802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [9012802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [9012803] (ulepszenie 1) — nazwa] 위반자 집행
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].name
   limit: do 40 znaków
   EN: Execute Rulebreakers
   PL: Egzekucja Naruszycieli
567. [Umiejętność wroga [9012803] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Laceration]이 있다면, 다음 턴에 [Enhancement]를 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Laceration], [Enhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WinDuel] If target has [Laceration], gain 1 [Enhancement] next turn
   PL: [WinDuel] Jeśli cel ma efekt [Laceration], zyskuje na następną turę: [Enhancement] 1
568. [Umiejętność wroga [9012803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], deal 20% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: dodatkowe obrażenia równe 20% zadanych
569. [Umiejętność wroga [9012803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 1 [DefenseDown]
   PL: [OnSucceedAttackHead] Nakłada: [DefenseDown] 1
570. [Umiejętność wroga [9012803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Umiejętność wroga [9012803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Umiejętność wroga [9012804] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012804].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [9012804] (ulepszenie 1) — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackDmgUp] 2 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If this unit has remaining Shield HP at Turn End, gain 2 [AttackDmgUp] next turn
   PL: Jeśli na koniec tury zostało HP Tarczy, zyskuje na następną turę: [AttackDmgUp] 2
574. [Umiejętność wroga [9012901] (ulepszenie 1) — nazwa] 위반자 처리
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012901].levelList[level=1].name
   limit: do 40 znaków
   EN: Dispose Rulebreakers
   PL: Załatwienie Naruszycieli
575. [Umiejętność wroga [9012901] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Laceration]이 있다면, 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012901].levelList[level=1].desc
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
576. [Umiejętność wroga [9012901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Umiejętność wroga [9012901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Umiejętność wroga [9012902] (ulepszenie 1) — nazwa] 규약 이행
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].name
   limit: do 40 znaków
   EN: Rule Fulfillment
   PL: Wypełnienie Przepisów
579. [Umiejętność wroga [9012902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 횟수가 4 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration] Count, Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu ma licznik co najmniej 4: moc monety +1
580. [Umiejętność wroga [9012902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Umiejętność wroga [9012902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [9012902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [9012902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Umiejętność wroga [9012903] (ulepszenie 1) — nazwa] 위반자 처벌
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].name
   limit: do 40 znaków
   EN: Punish Rulebreakers
   PL: Ukaranie Naruszycieli
585. [Umiejętność wroga [9012903] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Laceration]이 있다면, 다음 턴에 [Enhancement]를 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Umiejętność wroga [9012903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 4 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 4+ [Laceration] Count, deal 20% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 4: dodatkowe obrażenia: 20% zadanych
587. [Umiejętność wroga [9012903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Umiejętność wroga [9012903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 4 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [9012903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Umiejętność wroga [9012904] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012904].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Umiejętność wroga [9012904] (ulepszenie 1) — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackDmgUp] 2 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9012904].levelList[level=1].desc
   (powtórzenie elementu 573 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [9013001] (ulepszenie 1) — nazwa] 처단 집행
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013001].levelList[level=1].name
   limit: do 40 znaków
   EN: Punishment Execution
   PL: Wykonanie Kary
593. [Umiejętność wroga [9013001] (ulepszenie 1) — opis] [WinDuel] 대상의 [Laceration]이 5 이상이면, 이 스킬 재사용 (최대 1)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Laceration]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuel] If target has 5+ [Laceration], reuse this Skill (once)
   PL: [WinDuel] Jeśli [Laceration] celu co najmniej 5: ponowne użycie tej umiejętności (maks. 1)
594. [Umiejętność wroga [9013001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [9013002] (ulepszenie 1) — nazwa] 위반자 처단
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].name
   limit: do 40 znaków
   EN: Discipline Rulebreakers
   PL: Rozprawa z Naruszycielami
596. [Umiejętność wroga [9013002] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 피해량 +30%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], deal +30% damage
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: obrażenia +30%
597. [Umiejętność wroga [9013002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] If target has [Laceration], Inflict 2 [AttackDown] next turn
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], nakłada na następną turę: [AttackDown] 2
598. [Umiejętność wroga [9013002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Umiejętność wroga [9013002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] (대상의 [Laceration] / 2)만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict [Burst] equal to ([Laceration]/2) on target
   PL: [OnSucceedAttack] Nakłada: [Burst] o wartości ([Laceration] celu / 2)
600. [Umiejętność wroga [9013002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 7 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], heal 7 SP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: odzyskuje 7 pkt Poczytalności
601. [Umiejętność wroga [9013003] (ulepszenie 1) — nazwa] 위반 사항
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].name
   limit: do 40 znaków
   EN: Violated Clause
   PL: Naruszony Przepis
602. [Umiejętność wroga [9013003] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 코인 위력 +1 (최대 3)\n[WinDuel] 대상의 [Laceration]이 6 이상이면, 피해량 +40%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Coin Power +1 for every 3 [Laceration] on target (max 3)\n[WinDuel] If target has 6+ [Laceration], deal +40% damage
   PL: Moc monety +1 za każde 3 punkty efektu [Laceration] celu (maks. 3)\n[WinDuel] Jeśli [Laceration] celu wynosi co najmniej 6: obrażenia +40%
603. [Umiejętność wroga [9013003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [9013003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [9013003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict [Burst] equal to [Laceration] on target
   PL: [OnSucceedAttack] Nakłada: [Burst] o wartości równej [Laceration] celu
606. [Umiejętność wroga [9013003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 10 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], heal 10 SP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: odzyskuje 10 pkt Poczytalności
607. [Umiejętność wroga [9013003] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttackHead] 대상의 [Laceration]이 5 이상이면, 이 스킬 재사용 (최대 1)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013003].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] If target has 5+ [Laceration], reuse this Skill (once)
   PL: [OnSucceedAttackHead] Jeśli [Laceration] celu co najmniej 5: ponowne użycie tej umiejętności (maks. 1)
608. [Umiejętność wroga [9013004] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013004].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [9013004] (ulepszenie 1) — opis] [OnSucceedEvade] [Enhancement] 1 얻음 (최대 1)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Enhancement]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedEvade] Gain [Enhancement] (max 1)
   PL: [OnSucceedEvade] Zyskuje: [Enhancement] 1 (maks. 1)
610. [Umiejętność wroga [9013101] (ulepszenie 1) — nazwa] 스케치
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013101].levelList[level=1].name
   limit: do 40 znaków
   EN: Sketch
   PL: Szkic
611. [Umiejętność wroga [9013101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Umiejętność wroga [9013101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Umiejętność wroga [9013101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Umiejętność wroga [9013102] (ulepszenie 1) — nazwa] 붓 긋기
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].name
   limit: do 40 znaków
   EN: Brushstroke
   PL: Muśnięcie Pędzlem
615. [Umiejętność wroga [9013102] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 기본 위력 +2
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Base Power +2
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +2
616. [Umiejętność wroga [9013102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [Umiejętność wroga [9013102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [9013102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Umiejętność wroga [9013102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Umiejętność wroga [9013102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Umiejętność wroga [9013103] (ulepszenie 1) — nazwa] 혈묘화
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].name
   limit: do 40 znaków
   EN: Sanguine Dots
   PL: Krwawy Obraz
622. [Umiejętność wroga [9013103] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Laceration]이 있다면, 다음 턴에 [Enhancement]를 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
626. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], reuse this Skill (1 time max)
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: ponowne użycie tej monety (maks. 1)
628. [Umiejętność wroga [9013103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 2 [DefenseDown]
   PL: [OnSucceedAttackHead] Nakłada: [DefenseDown] 2
629. [Umiejętność wroga [9013104] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013104].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Umiejętność wroga [9013104] (ulepszenie 1) — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackDmgUp] 3 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If this unit has remaining Shield HP at Turn End, gain 3 [AttackDmgUp] next turn
   PL: Jeśli na koniec tury zostało HP Tarczy, zyskuje na następną turę: [AttackDmgUp] 3
631. [Umiejętność wroga [9013201] (ulepszenie 1) — nazwa] 선화
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013201].levelList[level=1].name
   limit: do 40 znaków
   EN: Line Art
   PL: Kontur
632. [Umiejętność wroga [9013201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Umiejętność wroga [9013201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Umiejętność wroga [9013201] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013201].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Umiejętność wroga [9013202] (ulepszenie 1) — nazwa] 선 긋기
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].name
   limit: do 40 znaków
   EN: Stroke
   PL: Kreska
636. [Umiejętność wroga [9013202] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 기본 위력 +2
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].desc
   (powtórzenie elementu 615 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [9013202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Umiejętność wroga [9013202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [9013202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [9013202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 정신력 5 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 563 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [9013202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [9013203] (ulepszenie 1) — nazwa] 혈점화
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].name
   limit: do 40 znaków
   EN: Sanguine Points
   PL: Krwawe Punkty
643. [Umiejętność wroga [9013203] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Laceration]이 있다면, 다음 턴에 [Enhancement]를 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 4 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 4 이상이면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 4 이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 4+ [Laceration] Count, reuse this Skill (1 time max)
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 4: ponowne użycie monety (maks. 1)
649. [Umiejętność wroga [9013203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 628 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Umiejętność wroga [9013204] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013204].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Umiejętność wroga [9013204] (ulepszenie 1) — opis] 턴 종료 시 보호막 체력이 남아있다면, 다음 턴에 [AttackDmgUp] 3 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013204].levelList[level=1].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Umiejętność wroga [9013301] (ulepszenie 1) — nazwa] 채색
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013301].levelList[level=1].name
   limit: do 40 znaków
   EN: Coloring
   PL: Barwienie
653. [Umiejętność wroga [9013301] (ulepszenie 1) — opis] [WinDuel] 대상의 [Laceration]이 5 이상이면, 공격 종료 후 무작위 적에게 이 스킬 재사용 (최대 1)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013301].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Laceration]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuel] If target has 5+ [Laceration], reuse this Skill on a random enemy at Attack End (once)
   PL: [WinDuel] Jeśli [Laceration] celu co najmniej 5: po ataku ponowne użycie na losowym wrogu (maks. 1)
654. [Umiejętność wroga [9013301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Umiejętność wroga [9013301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [9013301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +4)
657. [Umiejętność wroga [9013302] (ulepszenie 1) — nazwa] 혈점묘화
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].name
   limit: do 40 znaków
   EN: Sanguine Pointillism
   PL: Krwawy Pointylizm
658. [Umiejętność wroga [9013302] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 피해량 +30%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].desc
   (powtórzenie elementu 596 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Umiejętność wroga [9013302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있다면, 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 597 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [9013302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [Umiejętność wroga [9013302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 3 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 3
662. [Umiejętność wroga [9013302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [9013302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Umiejętność wroga [9013303] (ulepszenie 1) — nazwa] 묘화
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013303].levelList[level=1].name
   limit: do 40 znaków
   EN: Pointillism
   PL: Kropkowanie
665. [Umiejętność wroga [9013303] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 코인 위력 +1 (최대 4)\n[WinDuel] 대상의 [Laceration]이 6 이상이면, 피해량 +40%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013303].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Coin Power +1 for every 3 [Laceration] on target (max 4)\n[WinDuel] If target has 6+ [Laceration], deal +40% damage
   PL: Moc monety +1 za każde 3 punkty efektu [Laceration] celu (maks. 4)\n[WinDuel] Jeśli [Laceration] celu wynosi co najmniej 6: obrażenia +40%
666. [Umiejętność wroga [9013303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [9013303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수만큼 [Burst] 횟수 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict [Burst] Count equal to [Laceration] Count on target
   PL: [OnSucceedAttack] Nakłada: licznik efektu [Burst] równy licznikowi efektu [Laceration] celu
668. [Umiejętność wroga [9013303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]만큼 [Burst] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Umiejętność wroga [9013304] (ulepszenie 1) — nazwa] 핏방울꽃
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].name
   limit: do 40 znaków
   EN: Bloody of the Valley
   PL: Kwiat z Kropel Krwi
670. [Umiejętność wroga [9013304] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Laceration]이 있다면, 다음 턴에 [Enhancement]를 1 얻음\n[WinDuel] 대상의 [Laceration]이 10 이상이면, 다음 턴에 [Enhancement]를 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Laceration], [Enhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WinDuel] If target has [Laceration], gain 1 [Enhancement] next turn\n[WinDuel] If target has 10+ [Laceration], gain 1 [Enhancement] next turn
   PL: [WinDuel] Jeśli cel ma efekt [Laceration], zyskuje na następną turę: [Enhancement] 1\n[WinDuel] Jeśli [Laceration] celu co najmniej 10, zyskuje na następną turę: [Enhancement] 1
671. [Umiejętność wroga [9013304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Umiejętność wroga [9013304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Umiejętność wroga [9013304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, 이 코인 재사용 (최대 3회)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], reuse this Skill (3 times max)
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5: ponowne użycie tej monety (maks. 3)
674. [Umiejętność wroga [9013304] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Reduce [Laceration] Count on target by 1
   PL: [OnSucceedAttack] [Laceration] celu: licznik -1
675. [Umiejętność wroga [9013304] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttackHead] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013304].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 628 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [9013305] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013305].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Umiejętność wroga [9013305] (ulepszenie 1) — opis] [OnSucceedEvade] [Enhancement] 1 얻음 (최대 2)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Enhancement]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedEvade] Gain [Enhancement] (max 2)
   PL: [OnSucceedEvade] Zyskuje: [Enhancement] 1 (maks. 2)
678. [Umiejętność wroga [9013501] (ulepszenie 1) — nazwa] 기본 공격 1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013501].levelList[level=1].name
   limit: do 40 znaków
   EN: Normal Attack 1
   PL: Zwykły Atak 1
679. [Umiejętność wroga [9013501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 1
680. [Umiejętność wroga [9013501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 679 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Umiejętność wroga [9013501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Umiejętność wroga [9013502] (ulepszenie 1) — nazwa] 기본 공격 2
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013502].levelList[level=1].name
   limit: do 40 znaków
   EN: Normal Attack 2
   PL: Zwykły Atak 2
683. [Umiejętność wroga [9013502] (ulepszenie 1) — opis] [WhenUse] 대상에게 [AttackDown]이 있다면, 피해량 +20%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [AttackDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [WhenUse] If target has [AttackDown], deal +20% damage
   PL: [WhenUse] Jeśli cel ma efekt [AttackDown]: obrażenia +20%
684. [Umiejętność wroga [9013502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [HitResistDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HitResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HitResistDown] = 타격 내성 약화 / Blunt Resist Down
   EN: [OnSucceedAttack] Inflict 1 [HitResistDown]
   PL: [OnSucceedAttack] Nakłada: [HitResistDown] 1
685. [Umiejętność wroga [9013502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [HitResistDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 684 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Umiejętność wroga [9013502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [HitResistDown] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [HitResistDown], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [HitResistDown] = 타격 내성 약화 / Blunt Resist Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 1 [DefenseDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [HitResistDown] 1
687. [Umiejętność wroga [9013503] (ulepszenie 1) — nazwa] 기본 공격 3
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].name
   limit: do 40 znaków
   EN: Normal Attack 3
   PL: Zwykły Atak 3
688. [Umiejętność wroga [9013503] (ulepszenie 1) — opis] [WhenUse] 대상의 [AttackDown]가 2 이상이면, 합위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [AttackDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [WhenUse] If target has 2+ [AttackDown], Clash Power +1
   PL: [WhenUse] Jeśli [AttackDown] celu wynosi co najmniej 2: siła starcia +1
689. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 4 SP on self
   PL: [OnSucceedAttack] Odzyskuje 4 pkt Poczytalności
692. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Umiejętność wroga [9013503] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013503].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Umiejętność wroga [9013504] (ulepszenie 1) — nazwa] 기본 공격 4
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].name
   limit: do 40 znaków
   EN: Normal Attack 4
   PL: Zwykły Atak 4
698. [Umiejętność wroga [9013504] (ulepszenie 1) — opis] 부정적인 효과가 가장 많은 대상 우선 공격\n[WhenUse] 대상의 [DefenseDown] 3당 합 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefenseDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Prioritizes targets with the most negative effects\n[WhenUse] Clash Power +1 for every 3 [DefenseDown] on target (max 3)
   PL: Atakuje najpierw cel z największą liczbą negatywnych efektów\n[WhenUse] Siła starcia +1 za każde 3 punkty efektu [DefenseDown] celu (maks. 3)
699. [Umiejętność wroga [9013504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Umiejętność wroga [9013504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
701. [Umiejętność wroga [9013504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [Umiejętność wroga [9013504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [AttackDown] 2당 +20% (최대 100%)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Deal +20% damage for every 2 [AttackDown] on target (max 100%)
   PL: [OnSucceedAttack] +20% za każde 2 punkty efektu [AttackDown] celu (maks. 100%)
703. [Umiejętność wroga [9013504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 대상의 부정적인 효과가 3개 이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target has 3+ negative effects, reuse this coin (1 time max)
   PL: [OnSucceedAttackHead] Jeśli cel ma co najmniej 3 negatywne efekty: ponowne użycie monety (maks. 1)
704. [Umiejętność wroga [9013505] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013505].levelList[level=1].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [Umiejętność wroga [9013505] (ulepszenie 1) — opis] 대상에게 [Vulnerable]이 있다면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9013505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: If target has [Vulnerable], Base Power +1
   PL: Jeśli cel ma efekt [Vulnerable]: moc bazowa +1
706. [Umiejętność wroga [9101501] (ulepszenie 1) — nazwa] 잡배놈들이!
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101501].levelList[level=1].name
   limit: do 40 znaków
   EN: Damn Plebs...!
   PL: Hołota…!
707. [Umiejętność wroga [9101501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [9101501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Umiejętność wroga [9101502] (ulepszenie 1) — nazwa] 치워주마
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101502].levelList[level=1].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Umiejętność wroga [9101502] (ulepszenie 1) — opis] [WinDuel] 기본 위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Base Power +1
   PL: [WinDuel] Moc bazowa +1
711. [Umiejętność wroga [9101502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [AttackDown]이 있다면, 피해량 20%만큼 타격 피해 입힘
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] If target has [AttackDown], deal 20% of damage dealt as bonus Blunt damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [AttackDown]: obrażenia od Uderzenia równe 20% zadanych
712. [Umiejętność wroga [9101502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [AttackDown]이 있다면, 피해량 20%만큼 타격 피해 입힘
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Umiejętność wroga [9101503] (ulepszenie 1) — nazwa] 단추를 맞춰야해
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101503].levelList[level=1].name
   limit: do 40 znaków
   EN: Make Things Right Again
   PL: Trzeba Dopiąć Guziki
714. [Umiejętność wroga [9101503] (ulepszenie 1) — opis] [WinDuel] 대상의 [AttackDown]가 2 이상이면, 기본 위력 +1\n[WhenUse] 대상에게 [AttackDown]이 있다면, 피해량 +30%
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101503].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [AttackDown], [WhenUse]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [WhenUse] = [사용시] / [On Use]
   EN: [WinDuel] If target has 2+ [AttackDown], Base Power +1\n[WhenUse] If target has [AttackDown], deal +30% damage
   PL: [WinDuel] Jeśli [AttackDown] celu wynosi co najmniej 2: moc bazowa +1\n[WhenUse] Jeśli cel ma efekt [AttackDown]: obrażenia +30%
715. [Umiejętność wroga [9101503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [9101503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Umiejętność wroga [9101503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Umiejętność wroga [9101504] (ulepszenie 1) — nazwa] 뭉개주마
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].name
   limit: do 40 znaków
   EN: Get Crushed
   PL: Zmiażdżę Cię
719. [Umiejętność wroga [9101504] (ulepszenie 1) — opis] 부정적인 효과가 가장 많은 대상 우선 공격\n[WinDuel] 대상의 [AttackDown] 3당 코인 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [AttackDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: Prioritizes targets with the most negative effects\n[WinDuel] Coin Power +1 for every 3 [AttackDown] on target (max 3)
   PL: Atakuje najpierw cel z największą liczbą negatywnych efektów\n[WinDuel] Moc monety +1 za każde 3 punkty efektu [AttackDown] celu (maks. 3)
720. [Umiejętność wroga [9101504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Umiejętność wroga [9101504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 700 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność wroga [9101504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność wroga [9101504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [AttackDown] 2당 +30% (최대 120%)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Deal +30% damage for every 2 [AttackDown] on target (max 120%)
   PL: [OnSucceedAttack] +30% za każde 2 punkty efektu [AttackDown] celu (maks. 120%)
724. [Umiejętność wroga [9101504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 대상의 부정적인 효과가 3개 이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 703 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Umiejętność wroga [9101505] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101505].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Umiejętność wroga [9101505] (ulepszenie 1) — opis] [StartBattle] 자신을 제외한 살아있는 아군 수당 보호막 체력 20을 추가로 얻음.
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 20 additional Shield HP for every surviving other ally
   PL: [StartBattle] Zyskuje dodatkowo 20 HP Tarczy za każdego innego żywego sojusznika.
727. [Umiejętność wroga [9101601] (ulepszenie 1) — nazwa] 배트치기
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101601].levelList[level=1].name
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Umiejętność wroga [9101601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [Umiejętność wroga [9101601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [9101602] (ulepszenie 1) — nazwa] 내려박기
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].name
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Umiejętność wroga [9101602] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Enhancement], 피해량 증가 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Enhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WinDuel] Gain 1 [Enhancement] and 1 Damage Up next turn
   PL: [WinDuel] Zyskuje na następną turę: [Enhancement], Wzrost Obrażeń 1
732. [Umiejętność wroga [9101602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Umiejętność wroga [9101602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [Umiejętność wroga [9101602] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Umiejętność wroga [9101602] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst]만큼 [Laceration] 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101602].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 489 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [Umiejętność wroga [9101603] (ulepszenie 1) — nazwa] 분풀기
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].name
   (powtórzenie elementu 490 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [Umiejętność wroga [9101603] (ulepszenie 1) — opis] 대상의 [Burst]이 5 이상이면, 합 위력 +1\n대상의 [Laceration]이 5 이상이면, 합 위력 +1\n[WinDuel] [Burst] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].desc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność wroga [9101603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +1
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [9101603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [Umiejętność wroga [9101603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Umiejętność wroga [9101603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] (대상의 [Laceration] X [Laceration] 횟수)만큼 관통 속성 피해를 입힘
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict bonus Pierce damage equal to ([Laceration] x [Laceration] Count)
   PL: [OnSucceedAttack] Zadaje obrażenia od Przebicia równe ([Laceration] celu x jego licznik)
742. [Umiejętność wroga [9101604] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101604].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Umiejętność wroga [9101604] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101604].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Umiejętność wroga [9101605] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101605].levelList[level=1].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Umiejętność wroga [9101605] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Enemy-a1c6p2.json :: dataList[id=9101605].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c6p2] Pasywka wroga: Passives_Abnormality-a1c6p2
- plik gry: `Passives_Abnormality-a1c6p2.json`

746. [[a1c6p2] Pasywka wroga [815901] — nazwa] 죄악 저항
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=815901].name
   limit: do 40 znaków
   EN: Sin Resistance
   PL: Odporność na Grzechy
747. [[a1c6p2] Pasywka wroga [815901] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면, 공격 스킬 적중 시 5만큼 흐트러짐 회복
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=815901].desc
   limit: do 140 znaków
   EN: Unless this unit is Staggered or Part Broken, lower its Stagger Threshold by 5 On Hit with an Attack Skill
   PL: Jeśli nie ma przełamania ani zniszczonej części: trafienie umiejętnością ataku obniża własny próg przełamania o 5
748. [[a1c6p2] Pasywka wroga [816001] — nazwa] 죄악 저항
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816001].name
   (powtórzenie elementu 746 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [[a1c6p2] Pasywka wroga [816001] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면, 자신이 받는 파열 피해 50% 감소
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Burst] damage
   PL: Jeśli nie ma przełamania ani zniszczonej części: otrzymywane obrażenia od Rozerwania -50%
750. [[a1c6p2] Pasywka wroga [816501] — nazwa] 끊임없는 열등감
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816501].name
   limit: do 40 znaków
   EN: Endless Insecurity
   PL: Nieustanne Poczucie Niższości
751. [[a1c6p2] Pasywka wroga [816501] — opis] 자신의 체력이 65% 이하가 되면, 합 승리시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n자신의 체력이 40% 이하가 되면, 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n한 번이라도 조건이 만족되면, 해당 조건으로 계속 발동됨.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816501].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [TakeHpHealIncrease]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [TakeHpHealIncrease] = 체력 회복 증가 / HP Healing Boost
   EN: At less than 65% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win\nAt less than 40% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] On Use\nThe effects linger even after the conditions no longer apply, as long as they have been activated at least once.
   PL: HP do 65%: po wygranym starciu [AttackUp] 1, [TakeHpHealIncrease] 1\nHP do 40%: przy użyciu [AttackUp] 1, [TakeHpHealIncrease] 1\nRaz spełniony warunek działa dalej.
752. [[a1c6p2] Pasywka wroga [816501] — podsumowanie] 조건에 따라 자기 강화 긍정 효과를 얻음.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816501].summary
   limit: do 120 znaków
   EN: Gain conditional self-enhancing positive status effects.
   PL: Zyskuje warunkowe efekty samowzmacniające.
753. [[a1c6p2] Pasywka wroga [816502] — nazwa] 향해지는 분노
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816502].name
   limit: do 40 znaków
   EN: Directed Wrath
   PL: Ukierunkowany Gniew
754. [[a1c6p2] Pasywka wroga [816502] — opis] 첫 흐트러짐 해제 이후 합 승리 시 공격 스킬 적중시 피해량의 10%만큼 추가 분노 피해를 입힘.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816502].desc
   limit: do 160 znaków
   EN: After the first recovery from Stagger, and after Clash Win, deal 10% of the damage dealt On Hit as Wrath bonus damage.
   PL: Po 1. ustaniu przełamania i wygranym starciu trafienia umiejętności ataku zadają +10% obrażeń od Gniewu.
755. [[a1c6p2] Pasywka wroga [816503] — nazwa] 포식
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816503].name
   limit: do 40 znaków
   EN: Predation
   PL: Pożeranie
756. [[a1c6p2] Pasywka wroga [816503] — opis] 적 처치 시, 본체 및 부위 체력을 200 회복.\n다음 턴에 [Agility] 1, [DefenseUp] 3, [AttackUp] 2 얻음.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816503].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [DefenseUp], [AttackUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: On Kill, heal 200 HP for Core and Part.\nGain 1 [Agility], 3 [DefenseUp], and 2 [AttackUp] next turn.
   PL: Po zabiciu wroga Korpus i części odzyskują 200 HP.\nNa następną turę: [Agility] 1, [DefenseUp] 3, [AttackUp] 2.
757. [[a1c6p2] Pasywka wroga [816504] — nazwa] 표식
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816504].name
   limit: do 40 znaków
   EN: Marked
   PL: Naznaczenie
758. [[a1c6p2] Pasywka wroga [816504] — opis] [AaCfPbBe]을 가지고 있는 대상 우선 공격
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816504].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AaCfPbBe]
   znaczenie tagów: [AaCfPbBe] = 사냥감 표시 / Marked Prey
   EN: Prioritizes targets with [AaCfPbBe]
   PL: Atakuje najpierw cel z efektem [AaCfPbBe]
759. [[a1c6p2] Pasywka wroga [816401] — nazwa] 자기 혐오
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816401].name
   limit: do 40 znaków
   EN: Self-loathing
   PL: Nienawiść do Siebie
760. [[a1c6p2] Pasywka wroga [816401] — opis] 모든 스킬이 히스클리프를 타겟으로 함.\n히스클리프가 사망하면, 자신이 전투에서 승리함.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All Skills target Heathcliff.\nWins Encounter if Heathcliff dies.
   PL: Celem wszystkich umiejętności jest Heathcliff.\nJeśli Heathcliff zginie, ta jednostka wygrywa walkę.
761. [[a1c6p2] Pasywka wroga [816402] — nazwa] 폭발하는 감정
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816402].name
   limit: do 40 znaków
   EN: Explosive Emotions
   PL: Wybuchowe Emocje
762. [[a1c6p2] Pasywka wroga [816402] — opis] 폭발하는 감정 계열 효과가 있는 동안 해당 속성에 취약해지고, 그 외 속성의 내성에 강인해지며, 피격 시 특수한 효과를 얻음.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816402].desc
   limit: do 230 znaków
   EN: When this unit has 'Explosive' Affinity effects: become weaker to the corresponding Affinities and become stronger against every other Affinity; gain a special effect when hit.
   PL: Pod efektami wybuchowych emocji: Podatność na ich typ, mocniejsze odporności na pozostałe i specjalny efekt po ciosie.
763. [[a1c6p2] Pasywka wroga [816403] — nazwa] 깊은 상실
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816403].name
   limit: do 40 znaków
   EN: Deep Bereavement
   PL: Głęboka Strata
764. [[a1c6p2] Pasywka wroga [816403] — opis] 폭발하는 감정 계열 효과를 획득한 턴부터 2턴이 종료되기 전에 해당 효과가 해제되면, 다음 턴부터 2턴 간 [AaCfPbBd]을 얻고, 스킬 패턴이 변경됨.\n그 때까지 해제되지 않았다면 효과가 해제되고, 다음 턴에 [AttackUp] 6, [Agility] 3을 얻음.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816403].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPbBd], [AttackUp], [Agility]
   znaczenie tagów: [AaCfPbBd] = 깊은 상실 / Deep Bereavement; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Agility] = 신속 / Haste
   EN: If this unit loses an 'Explosive' Affinity effect before the 2nd turn after obtaining that effect ends, gain [AaCfPbBd] for the next 2 turns, and gain a new Skill pattern.\nIf this effect does not expire within that time limit, lose the effect, then gain 6 [AttackUp] and 3 [Agility] next turn.
   PL: Jeśli efekt wybuchowych emocji zniknie, nim skończy się 2. tura od jego zyskania, od następnej tury przez 2 tury zyskuje [AaCfPbBd] i zmienia schemat umiejętności.\nW innym razie efekt znika, a na następną turę: [AttackUp] 6, [Agility] 3.
765. [[a1c6p2] Pasywka wroga [816404] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816404].name
   limit: do 40 znaków
   EN: NOTHING TO SEE HERE
   PL: Nic Tu nie Ma
766. [[a1c6p2] Pasywka wroga [816404] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816404].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [[a1c6p2] Pasywka wroga [816405] — nazwa] 악에 받친
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816405].name
   limit: do 40 znaków
   EN: Spite-driven
   PL: Z Czystej Złości
768. [[a1c6p2] Pasywka wroga [816405] — opis] 스킬 종료 시 히스클리프에게 공격을 적중시키지 못했으면 폭발하는 감정 1 감소\n턴 종료 시 흐트러짐 상태였으면, 폭발하는 감정 3 감소\n폭발하는 감정은 한 턴 당 최대 3 감소하며, 턴 종료 시 수치가 1이면, 해당 버프가 해제됨
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816405].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this unit failed to land a hit on Heathcliff by Skill End, lose 1 Explosive Emotion\nIf this unit is Staggered at Turn End, lose 3 Explosive Emotion\nThis unit does not lose more than 3 Explosive Emotion per turn; if the value of Explosive Emotion is 1 at Turn End, lose the said effect
   PL: Gdy po umiejętności nie trafi Heathcliffa: wybuchowe emocje -1\nPrzełamanie na koniec tury: wybuchowe emocje -3\nMaks. -3 na turę; przy wartości 1 na koniec tury efekt znika
769. [[a1c6p2] Pasywka wroga [816406] — nazwa] 복수심
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816406].name
   limit: do 40 znaków
   EN: Heart of Vengeance
   PL: Żądza Zemsty
770. [[a1c6p2] Pasywka wroga [816406] — opis] 턴 시작 시 정신력이 -45가 아니면, 정신력 15 회복.\n턴 종료 시 패닉 상태면, 다음 턴 시작 시 패닉 상태를 해제하고, 정신력이 0으로 초기화 됨.\n턴 종료 시 패닉 상태가 해제되면, 다음 턴 시작 시 [Enhancement] 2 얻음
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816406].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn Start: If not at -45 SP, heal 15 SP.\nTurn End: If Panicked, recover from Panic at the next Turn Start and reset SP to 0.\nTurn End: If this unit recovers from Panic, gain 2 [Enhancement] at the next Turn Start
   PL: Jeśli na początku tury Poczytalność nie wynosi -45, odzyskuje 15 pkt Poczytalności.\nPanika na koniec tury ustaje na początku następnej, a Poczytalność wraca do 0.\nGdy panika ustaje na koniec tury, na początku następnej zyskuje: [Enhancement] 2
771. [[a1c6p2] Pasywka wroga [816505] — nazwa] 내가 설 자리
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816505].name
   limit: do 40 znaków
   EN: A Place for Me
   PL: Moje Miejsce
772. [[a1c6p2] Pasywka wroga [816505] — opis] 한 턴동안 체력이 40%이하로 떨어지지않음.\n패턴이 변경됨
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816505].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: HP does not drop below 40% for 1 turn.\nGains a new pattern
   PL: Przez 1 turę HP nie spada poniżej 40%.\nZmienia się schemat
773. [[a1c6p2] Pasywka wroga [816407] — nazwa] 뜻 모를 분노
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816407].name
   limit: do 40 znaków
   EN: Fathomless Wrath
   PL: Niepojęty Gniew
774. [[a1c6p2] Pasywka wroga [816407] — opis] 스킬 종료 시 공격을 적중시키지 못했으면 폭발하는 감정 1 감소\n턴 종료 시 흐트러짐 상태였으면, 폭발하는 감정 3 감소\n폭발하는 감정은 한 턴 당 최대 3 감소하며, 턴 종료 시 수치가 1이면, 해당 버프가 해제됨
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816407].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this unit failed to land a hit by Skill End, lose 1 Explosive Emotion\nIf this unit is Staggered at Turn End, lose 3 Explosive Emotion\nThis unit does not lose more than 3 Explosive Emotion per turn; if the value of Explosive Emotion is 1 at Turn End, lose the said effect
   PL: Gdy po umiejętności nie trafi: wybuchowe emocje -1\nPrzełamanie na koniec tury: wybuchowe emocje -3\nMaks. -3 na turę; przy wartości 1 na koniec tury efekt znika

## [a1c6p2] Pasywka wroga: Passives_Enemy-a1c6p2
- plik gry: `Passives_Enemy-a1c6p2.json`

775. [[a1c6p2] Pasywka wroga [9012801] — nazwa] 느슨한 이행
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].name
   limit: do 40 znaków
   EN: Lenient Rule Fulfillment
   PL: Niedbałe Wypełnianie Przepisów
776. [[a1c6p2] Pasywka wroga [9012801] — opis] 합 진행 시, 합 위력 -1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].desc
   limit: do 120 znaków
   EN: In a Clash, Clash Power -1
   PL: W starciu siła starcia -1
777. [[a1c6p2] Pasywka wroga [9012801] — podsumowanie] 합 위력 -1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].summary
   limit: do 120 znaków
   EN: Clash Power -1
   PL: Siła starcia -1
778. [[a1c6p2] Pasywka wroga [9012802] — nazwa] 혈점
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].name
   limit: do 40 znaków
   EN: Bloody Point
   PL: Krwawy Punkt
779. [[a1c6p2] Pasywka wroga [9012802] — opis] [Laceration]이 있는 대상에게 적중 시 자신의 정신력 2 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Heal 2 SP on self On Hit against targets with [Laceration]
   PL: Po trafieniu celu z efektem [Laceration] odzyskuje 2 pkt Poczytalności
780. [[a1c6p2] Pasywka wroga [9012802] — podsumowanie] 자신의 정신력 2 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].summary
   limit: do 120 znaków
   EN: Heal 2 SP on self
   PL: Odzyskuje 2 pkt Poczytalności
781. [[a1c6p2] Pasywka wroga [9013001] — nazwa] 전력 보강
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013001].name
   limit: do 40 znaków
   EN: Reinforcements
   PL: Posiłki
782. [[a1c6p2] Pasywka wroga [9013001] — opis] 아군이 죽음을 맞이할 때, 다음 턴부터 슬롯이 1 증가함 (최대 2)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013001].desc
   limit: do 120 znaków
   EN: When an ally is defeated, gain 1 Slot next turn (max 2)
   PL: Gdy zginie sojusznik, od następnej tury +1 slot (maks. 2)
783. [[a1c6p2] Pasywka wroga [9013101] — nazwa] 본연의 멋
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].name
   limit: do 40 znaków
   EN: Natural Style
   PL: Naturalny Styl
784. [[a1c6p2] Pasywka wroga [9013101] — opis] 합 진행 시, 합 위력 +1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].desc
   limit: do 120 znaków
   EN: In a Clash, Clash Power +1
   PL: W starciu siła starcia +1
785. [[a1c6p2] Pasywka wroga [9013101] — podsumowanie] 합 위력 +1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].summary
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [[a1c6p2] Pasywka wroga [9013102] — nazwa] 혈점묘화
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013102].name
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [[a1c6p2] Pasywka wroga [9013102] — opis] [Laceration]이 있는 대상에게 적중 시 자신의 정신력 2 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013102].desc
   (powtórzenie elementu 779 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
788. [[a1c6p2] Pasywka wroga [9013301] — nazwa] 전력 보강
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013301].name
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [[a1c6p2] Pasywka wroga [9013301] — opis] 아군이 죽음을 맞이할 때, 다음 턴부터 슬롯이 1 증가함 (최대 2)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013301].desc
   (powtórzenie elementu 782 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [[a1c6p2] Pasywka wroga [9013302] — nazwa] 예술의 한 점
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013302].name
   limit: do 40 znaków
   EN: A Single Point of Art
   PL: Jeden Punkt Sztuki
791. [[a1c6p2] Pasywka wroga [9013302] — opis] 합 승리 시, 자신을 포함한 모든 아군의 정신력 3 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013302].desc
   limit: do 120 znaków
   EN: Clash Win: all allies, including this unit, heals 3 SP
   PL: Po wygranym starciu wszyscy sojusznicy (w tym ta jednostka) odzyskują 3 pkt Poczytalności
792. [[a1c6p2] Pasywka wroga [9101501] — nazwa] 육체 시술 - 육체 증폭
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101501].name
   limit: do 40 znaków
   EN: Body Augment - Phys. Boost
   PL: Augmentacja Ciała - Wzmocnienie Fizyczne
793. [[a1c6p2] Pasywka wroga [9101501] — opis] 턴 종료 시 자신의 정신력이 -10 이하일 때, 다음 턴에 [AttackUp] 3 얻음.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn End: if this unit's SP is at -10 or less, gain 3 [AttackUp] next turn.
   PL: Jeśli na koniec tury Poczytalność wynosi -10 lub mniej, zyskuje na następną turę: [AttackUp] 3.
794. [[a1c6p2] Pasywka wroga [9101502] — nazwa] 전력 보강
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101502].name
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [[a1c6p2] Pasywka wroga [9101502] — opis] 아군이 죽음을 맞이할 때, 다음 턴부터 슬롯이 1 증가함 (최대 3)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101502].desc
   limit: do 120 znaków
   EN: When an ally is defeated, gain 1 Slot next turn (max 3)
   PL: Gdy zginie sojusznik, od następnej tury +1 slot (maks. 3)
796. [[a1c6p2] Pasywka wroga [9101503] — nazwa] 육체 시술 - 쿨다운
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101503].name
   limit: do 40 znaków
   EN: Body Augment - Cooldown
   PL: Augmentacja Ciała - Cooldown
797. [[a1c6p2] Pasywka wroga [9101503] — opis] 패닉 상태라면, 턴 종료 시 정신력이 0이 됨.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101503].desc
   limit: do 120 znaków
   EN: When in Panic, reset SP to 0 at Turn End.
   PL: Jeśli trwa panika, na koniec tury Poczytalność wraca do 0.
798. [[a1c6p2] Pasywka wroga [9101504] — nazwa] 이럴리가 없어
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101504].name
   limit: do 40 znaków
   EN: This Can't Be
   PL: To Niemożliwe
799. [[a1c6p2] Pasywka wroga [9101504] — opis] 죽은 아군 수당 다음 턴부터 [AttackDown] 2를 얻음.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101504].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDown]
   znaczenie tagów: [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: Every time an ally is defeated, gain 2 [AttackDown] starting next turn.
   PL: Za każdego zmarłego sojusznika od następnej tury zyskuje: [AttackDown] 2.
800. [[a1c6p2] Pasywka wroga [9101505] — nazwa] 이번에는 이겼다...!
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101505].name
   limit: do 40 znaków
   EN: This Time, I Win...!
   PL: Tym razem wygrałem…!
801. [[a1c6p2] Pasywka wroga [9101505] — opis] 5합 이상에서 승리할 경우, 가하는 피해량 +50%
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101505].desc
   limit: do 120 znaków
   EN: If this unit wins after 5+ Clashes, deal +50% damage
   PL: Po wygranej w co najmniej 5. starciu zadawane obrażenia +50%
802. [[a1c6p2] Pasywka wroga [9101604] — nazwa] 쓸모 없는 것들...
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101604].name
   limit: do 40 znaków
   EN: Useless Fools...
   PL: Bezużyteczni…
803. [[a1c6p2] Pasywka wroga [9101604] — opis] 적이 아군을 처치하면 다음 턴에 [Enhancement] 1, [Agility] 1을 얻음 (턴 당 최대 3)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101604].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Agility]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste
   EN: If an enemy defeats an ally, gain 1 [Enhancement] and 1 [Agility] next turn (3 times per turn)
   PL: Gdy wróg zabije sojusznika, zyskuje na następną turę: [Enhancement] 1, [Agility] 1 (maks. 3 na turę)
804. [[a1c6p2] Pasywka wroga [9101605] — nazwa] 가시 배트
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101605].name
   limit: do 40 znaków
   EN: Spiked Bat
   PL: Kolczasty Kij
805. [[a1c6p2] Pasywka wroga [9101605] — opis] 공격 적중 시 피해량의 50%만큼 관통 추가 피해를 줌
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101605].desc
   limit: do 120 znaków
   EN: On Hit, inflict bonus Pierce damage equal to 50% of the damage dealt
   PL: Po trafieniu atakiem zadaje dodatkowe obrażenia od Przebicia równe 50% zadanych obrażeń
806. [[a1c6p2] Pasywka wroga [9101601] — nazwa] 데드레빗츠 보스?
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101601].name
   limit: do 40 znaków
   EN: Dead Rabbits Boss?
   PL: Szef Dead Rabbits?
807. [[a1c6p2] Pasywka wroga [9101601] — opis] 턴 시작 시 자신을 제외한 정신력이 가장 낮은 아군 2명에게 [Enhancement] 1 부여\n아군이 사망할 때마다 이번 전투동안 슬롯 수 + 1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101601].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn Start: apply 1 [Enhancement] to 2 other allies with the least SP\nFor this Encounter, gain a Slot every time an ally is defeated
   PL: Na początku tury 2 innych sojuszników z najniższą Poczytalnością: [Enhancement] 1\nKażda śmierć sojusznika: slot +1 do końca walki

## [a1c6p3] Wróg / część: Enemies-a1c6p3
- plik gry: `Enemies-a1c6p3.json`

808. [[a1c6p3] Wróg / część [8166] — nazwa] 마음이 찢겨진 히스클리프
   źródło: Enemies-a1c6p3.json :: dataList[id=8166].name
   limit: do 40 znaków
   EN: Heathcliff, The Heartbroken
   PL: Heathcliff o Rozdartym Sercu
809. [[a1c6p3] Wróg / część [816602] — nazwa] 사슬
   źródło: Enemies-a1c6p3.json :: dataList[id=816602].name
   limit: do 40 znaków
   EN: The Chain
   PL: Łańcuch
810. [[a1c6p3] Wróg / część [8167] — nazwa] 와일드헌트 조세핀
   źródło: Enemies-a1c6p3.json :: dataList[id=8167].name
   limit: do 40 znaków
   EN: Josephine of the Wild Hunt
   PL: Josephine z Wild Hunt
811. [[a1c6p3] Wróg / część [8168] — nazwa] 와일드헌트 힌들리
   źródło: Enemies-a1c6p3.json :: dataList[id=8168].name
   limit: do 40 znaków
   EN: Hindley of the Wild Hunt
   PL: Hindley z Wild Hunt
812. [[a1c6p3] Wróg / część [8169] — nazwa] 와일드헌트 린튼
   źródło: Enemies-a1c6p3.json :: dataList[id=8169].name
   limit: do 40 znaków
   EN: Linton of the Wild Hunt
   PL: Linton z Wild Hunt
813. [[a1c6p3] Wróg / część [8170] — nazwa] 와일드헌트 빼앗겨 울부짖는 힌들리
   źródło: Enemies-a1c6p3.json :: dataList[id=8170].name
   limit: do 50 znaków
   EN: The Reaved Lamenter of the Wild Hunt
   PL: Lamentujący Ograbiony z Wild Hunt
814. [[a1c6p3] Wróg / część [8171] — nazwa] 넬리
   źródło: Enemies-a1c6p3.json :: dataList[id=8171].name
   limit: do 40 znaków
   EN: Nelly
   PL: Nelly
815. [[a1c6p3] Wróg / część [8172] — nazwa] 마왕 히스클리프
   źródło: Enemies-a1c6p3.json :: dataList[id=8172].name
   limit: do 40 znaków
   EN: Erlking Heathcliff
   PL: Król Olch Heathcliff
816. [[a1c6p3] Wróg / część [8173] — nazwa] 마왕 히스클리프
   źródło: Enemies-a1c6p3.json :: dataList[id=8173].name
   (powtórzenie elementu 815 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [[a1c6p3] Wróg / część [8174] — nazwa] 모든 캐서린
   źródło: Enemies-a1c6p3.json :: dataList[id=8174].name
   limit: do 40 znaków
   EN: Every Catherine
   PL: Każda Catherine
818. [[a1c6p3] Wróg / część [8192] — nazwa] 모든 캐서린 왼손
   źródło: Enemies-a1c6p3.json :: dataList[id=8192].name
   limit: do 40 znaków
   EN: Left Hand of Every Catherine
   PL: Lewa dłoń Każdej Catherine
819. [[a1c6p3] Wróg / część [8193] — nazwa] 모든 캐서린 오른손
   źródło: Enemies-a1c6p3.json :: dataList[id=8193].name
   limit: do 50 znaków
   EN: Right Hand of Every Catherine
   PL: Prawa dłoń Każdej Catherine
820. [[a1c6p3] Wróg / część [8161] — nazwa] 분노 죄종??
   źródło: Enemies-a1c6p3.json :: dataList[id=8161].name
   limit: do 40 znaków
   EN: Peccatulum Irae??
   PL: Peccatulum Irae??
821. [[a1c6p3] Wróg / część [9999] — nazwa] 베르길리우스
   źródło: Enemies-a1c6p3.json :: dataList[id=9999].name
   limit: do 40 znaków
   EN: Vergilius
   PL: Vergilius
822. [[a1c6p3] Wróg / część [819201] — nazwa] 왼손
   źródło: Enemies-a1c6p3.json :: dataList[id=819201].name
   limit: do 40 znaków
   EN: Left Hand
   PL: Lewa dłoń
823. [[a1c6p3] Wróg / część [819301] — nazwa] 오른손
   źródło: Enemies-a1c6p3.json :: dataList[id=819301].name
   limit: do 40 znaków
   EN: Right Hand
   PL: Prawa dłoń

## [a1c6p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c6p3
- grupa rozdziału/trybu: `a1c6p3` · plik: `Skills_Abnormality-a1c6p3.json`

824. [Umiejętność wroga [816101] (ulepszenie 1) — nazwa] 찔러대기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816101].levelList[level=1].name
   limit: do 40 znaków
   EN: Impaling
   PL: Dźganie
825. [Umiejętność wroga [816101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 6 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6 (licznik +2)
826. [Umiejętność wroga [816102] (ulepszenie 1) — nazwa] 베어대기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816102].levelList[level=1].name
   limit: do 40 znaków
   EN: Hewing
   PL: Rąbanie
827. [Umiejętność wroga [816102] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Combustion]이 있을 때, 기본 위력 +2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Combustion]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn
   EN: [WinDuel] If target has [Combustion], Base Power +2
   PL: [WinDuel] Jeśli cel ma efekt [Combustion]: moc bazowa +2
828. [Umiejętność wroga [816102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 8 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 8 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 8
829. [Umiejętność wroga [816102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +4 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +4)
830. [Umiejętność wroga [816102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [PenetrateTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: [OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [PenetrateTakeDamageUp] 1
831. [Umiejętność wroga [816103] (ulepszenie 1) — nazwa] 분출하는 분노
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816103].levelList[level=1].name
   limit: do 40 znaków
   EN: Erupting Wrath
   PL: Wybuch Gniewu
832. [Umiejętność wroga [816103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 5당, 코인 위력 +1 (최대 3)\n[WinDuel] 대상의 [Combustion]이 9이상이면, 이 스킬의 가중치 +1
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816103].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 5 [Combustion] on target (max 3)\n[WinDuel] If target has 9+ [Combustion], this Skill gains Atk Weight +1
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [Combustion] celu (maks. 3)\n[WinDuel] Jeśli [Combustion] celu wynosi co najmniej 9: waga tej umiejętności +1
833. [Umiejętność wroga [816103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
834. [Umiejętność wroga [816103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [CrimsonTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [CrimsonTakeDamageUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility
   EN: [OnSucceedAttackHead] Inflict 1 [CrimsonTakeDamageUp] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [CrimsonTakeDamageUp] 1
835. [Umiejętność wroga [816104] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816104].levelList[level=1].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Umiejętność wroga [816104] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion]이 5이상이면, 코인 위력 +2\n[WhenUse] 대상의 [Combustion]이 6이상이면, 이 스킬 재사용 (최대 2)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816104].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] If target has 5+ [Combustion], Coin Power +2\n[WhenUse] If target has 6+ [Combustion], reuse this Skill (2 times max)
   PL: [WhenUse] Jeśli [Combustion] celu co najmniej 5: moc monety +2\n[WhenUse] Jeśli [Combustion] celu co najmniej 6: ponowne użycie tej umiejętności (maks. 2)
837. [Umiejętność wroga [816104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp_Weak] 10 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp_Weak]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp_Weak] = 약점 공격 시 피해 증가 / Weak-resist DMG Boost
   EN: [OnSucceedAttack] Gain 10 [AttackDmgUp_Weak] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp_Weak] 10
838. [Umiejętność wroga [816601] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816601].levelList[level=1].name
   limit: do 40 znaków
   EN: Brush Wounds
   PL: Przejechanie po Ranach
839. [Umiejętność wroga [816601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Umiejętność wroga [816601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +1)
841. [Umiejętność wroga [816601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Umiejętność wroga [816601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [816602] (ulepszenie 1) — nazwa] 찢겨진 마음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].name
   limit: do 40 znaków
   EN: Broken Heart
   PL: Rozdarte Serce
844. [Umiejętność wroga [816602] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [DefenseUp] 3 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [DefenseUp]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [WinDuel] Gain 3 [DefenseUp] next turn
   PL: [WinDuel] Zyskuje na następną turę: [DefenseUp] 3
845. [Umiejętność wroga [816602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Umiejętność wroga [816602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 4 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 4
847. [Umiejętność wroga [816602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Umiejętność wroga [816602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +3)
849. [Umiejętność wroga [816603] (ulepszenie 1) — nazwa] 파탄, 탄식 그리고 절규
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816603].levelList[level=1].name
   limit: do 50 znaków
   EN: Ruination, Wailing, and Lamentation
   PL: Ruina, lament i krzyk
850. [Umiejętność wroga [816603] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816603].levelList[level=1].desc
   (powtórzenie elementu 535 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność wroga [816603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Umiejętność wroga [816603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Attack Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 1
853. [Umiejętność wroga [816603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [EnemyKill] 다음 턴에 공격 위력 증가 2 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Gain 2 Attack Power Up next turn
   PL: [EnemyKill] Zyskuje na następną turę: Wzrost Mocy Ataku 2
854. [Umiejętność wroga [816604] (ulepszenie 1) — nazwa] 인간의 말을 해서도 안되는거야
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816604].levelList[level=1].name
   limit: do 40 znaków
   EN: Undeserving of Speech
   PL: Nie Zasługujesz na Ludzką Mowę
855. [Umiejętność wroga [816604] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 8 이상이면, 합 위력 +1
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 8+ [Laceration], Clash Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 8: siła starcia +1
856. [Umiejętność wroga [816604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 [Laceration]이 4이상이면, 다음 코인 피해량 +20%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] If target has 4+ [Laceration], the next Coin deals +20% damage
   PL: [OnSucceedAttackHead] Jeśli [Laceration] celu co najmniej 4: obrażenia następnej monety +20%
857. [Umiejętność wroga [816604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 부정적인 효과 수가 3개 이상이면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 3+ negative effects, reuse this coin (1 time max)
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 3 negatywne efekty: ponowne użycie monety (maks. 1)
858. [Umiejętność wroga [816605] (ulepszenie 1) — nazwa] 시체자루
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].name
   limit: do 40 znaków
   EN: Bodysack
   PL: Worek na Zwłoki
859. [Umiejętność wroga [816605] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5당, 기본 위력 +1 (최대 3)\n[WhenUse] 대상의 부정적인 효과 수당 합 위력 +1 (최대 2)\n[DefeatDuel] [DefenseDown] 20 얻음\n[DefeatDuel] 해방되지 못한 서글픔 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel], [DefenseDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [WhenUse] Base Power +1 for every 5 [Laceration] on target (max 3)\n[WhenUse] Clash Power +1 for every negative effect on target (max 2)\n[DefeatDuel] Gain 20 [DefenseDown]\n[DefeatDuel] Gain 1 Fettered Woe
   PL: [WhenUse] Moc bazowa +1 za każde 5 punktów efektu [Laceration] celu (maks. 3)\n[WhenUse] Siła starcia +1 za każdy negatywny efekt celu (maks. 2)\n[DefeatDuel] Zyskuje: [DefenseDown] 20\n[DefeatDuel] Zyskuje: Niewyzwolony Smutek 1
860. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 대상의 [Laceration]이 8이상이면, 마지막 코인 피해량 +30%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] If target has 8+ [Laceration], the last Coin deals +30% damage
   PL: [OnSucceedAttackHead] Jeśli [Laceration] celu co najmniej 8: obrażenia ostatniej monety +30%
862. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 대상의 [Laceration]이 8이상이면, 마지막 코인 피해량 +30%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 대상의 [Laceration]이 8이상이면, 마지막 코인 피해량 +30%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
866. [Umiejętność wroga [816605] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이 스킬의 모든 코인이 앞면이면, 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] If this Skill flips all Heads, inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Jeśli wszystkie monety to orły, nakłada na następną turę: [Vulnerable] 2
867. [Umiejętność wroga [816606] (ulepszenie 1) — nazwa] 미친 늑대의 광기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].name
   limit: do 40 znaków
   EN: Lunacy of the Frenzied Wolf
   PL: Szał Oszalałego Wilka
868. [Umiejętność wroga [816606] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5당, 기본 위력 +1 (최대 4)\n[WhenUse] 대상의 부정적인 효과 수당 합 위력 +1 (최대 2)\n[DefeatDuel] 대상이 [AaCfPcBg]을 가지고 있다면, 다음 턴에 100만큼 흐트러짐 손상. 흐트러짐 수치가 없을 경우 0에 흐트러짐 수치를 만듦.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel], [AaCfPcBg]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [AaCfPcBg] = 분노의 대상 / Subject of Wrath
   EN: [WhenUse] Base Power +1 for every 5 [Laceration] on target (max 4)\n[WhenUse] Clash Power +1 for every negative effect on target (max 2)\n[DefeatDuel] If target has [AaCfPcBg], raise this unit's Stagger Threshold by 100 next turn. If this unit does not have a Stagger threshold, create a new Stagger threshold at 0.
   PL: [WhenUse] Moc bazowa +1 za każde 5 punktów efektu [Laceration] celu (maks. 4)\n[WhenUse] Siła starcia +1 za każdy negatywny efekt celu (maks. 2)\n[DefeatDuel] Jeśli cel ma efekt [AaCfPcBg]: w następnej turze 100 obrażeń przełamania. Bez progu przełamania tworzy go na 0.
869. [Umiejętność wroga [816606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Umiejętność wroga [816606] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
871. [Umiejętność wroga [816606] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
872. [Umiejętność wroga [816606] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 이 스킬의 모든 코인이 적중했다면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If every Coin of this Skill hits, reuse this Coin (1 time max)
   PL: [OnSucceedAttack] Jeśli trafiły wszystkie monety umiejętności: ponowne użycie tej monety (maks. 1)
873. [Umiejętność wroga [816607] (ulepszenie 1) — nazwa] 반사적 복수
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816607].levelList[level=1].name
   limit: do 40 znaków
   EN: Reflexive Revenge
   PL: Odruchowa Zemsta
874. [Umiejętność wroga [816607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
875. [Umiejętność wroga [816607] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816607].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Umiejętność wroga [817101] (ulepszenie 1) — nazwa] 불청객 표시
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817101].levelList[level=1].name
   limit: do 40 znaków
   EN: Mark Interloper
   PL: Oznaczenie Intruza
877. [Umiejętność wroga [817101] (ulepszenie 1) — opis] [WhenUse] [AaCfPcBb] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [AaCfPcBb]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPcBb] = 버틀러의 표식 / Butler's Mark
   EN: [WhenUse] Inflict 1 [AaCfPcBb]
   PL: [WhenUse] Nakłada: [AaCfPcBb] 1
878. [Umiejętność wroga [817101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [817101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 1 [DefenseUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [DefenseUp] 1
880. [Umiejętność wroga [817101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
881. [Umiejętność wroga [817102] (ulepszenie 1) — nazwa] 응접도 1식 사냥
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].name
   limit: do 40 znaków
   EN: Receiving Arts 1: The Hunt
   PL: Przyjmowanie, forma 1: Łowy
882. [Umiejętność wroga [817102] (ulepszenie 1) — opis] [WhenUse] 대상에게 [AaCfPcBb]이 있다면, 합 위력 +1\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AaCfPcBb], [WinDuel], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPcBb] = 버틀러의 표식 / Butler's Mark; [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste
   EN: [WhenUse] If target has [AaCfPcBb], Clash Power +1\n[WinDuel] Gain 1 [Agility] next turn
   PL: [WhenUse] Jeśli cel ma efekt [AaCfPcBb]: siła starcia +1\n[WinDuel] Zyskuje na następną turę: [Agility] 1
883. [Umiejętność wroga [817102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [817102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
885. [Umiejętność wroga [817102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
886. [Umiejętność wroga [817102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AaCfPcBb] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AaCfPcBb]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AaCfPcBb] = 버틀러의 표식 / Butler's Mark
   EN: [OnSucceedAttack] Inflict 1 [AaCfPcBb]
   PL: [OnSucceedAttack] Nakłada: [AaCfPcBb] 1
887. [Umiejętność wroga [817103] (ulepszenie 1) — nazwa] 응접도 1역식 사냥
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].name
   limit: do 50 znaków
   EN: Reverse Receiving Arts 1: The Hunt
   PL: Przyjmowanie, odwrócona forma 1: Łowy
888. [Umiejętność wroga [817103] (ulepszenie 1) — opis] [WhenUse] 대상에게 [AaCfPcBb]이 있다면, 합 위력 +1\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].desc
   (powtórzenie elementu 882 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Umiejętność wroga [817103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
890. [Umiejętność wroga [817103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +2)
891. [Umiejętność wroga [817103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 879 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Umiejętność wroga [817103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AaCfPcBb] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 886 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
893. [Umiejętność wroga [817104] (ulepszenie 1) — nazwa] 불청객 위압
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].name
   limit: do 40 znaków
   EN: Overwhelm Interloper
   PL: Przytłoczenie Intruza
894. [Umiejętność wroga [817104] (ulepszenie 1) — opis] [WhenUse] 대상보다 속도가 빠르다면, 합 위력 +2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If this unit's Speed is faster than the target's, Clash Power +2
   PL: [WhenUse] Jeśli szybkość jest większa niż celu: siła starcia +2
895. [Umiejętność wroga [817104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Umiejętność wroga [817104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
897. [Umiejętność wroga [817104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Umiejętność wroga [817104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 3개 이상이면,이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 3+ negative effects, reuse this Coin (1 time max)
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 3 negatywne efekty: ponowne użycie tej monety (maks. 1)
899. [Umiejętność wroga [817105] (ulepszenie 1) — nazwa] 응접도 제 2식 붕괴
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].name
   limit: do 40 znaków
   EN: Receiving Arts 2: Collapse
   PL: Przyjmowanie, forma 2: Zawalenie
900. [Umiejętność wroga [817105] (ulepszenie 1) — opis] [WhenUse] 대상에게 [AaCfPcBb]이 있다면, 합 위력 +10
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [AaCfPcBb]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPcBb] = 버틀러의 표식 / Butler's Mark
   EN: [WhenUse] If target has [AaCfPcBb], Clash Power +10
   PL: [WhenUse] Jeśli cel ma efekt [AaCfPcBb]: siła starcia +10
901. [Umiejętność wroga [817105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 흐트러짐 바가 없다면, 200만큼 체력 피해를 줌.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If the target does not have a Stagger Threshold, deal 200 HP damage.
   PL: [OnSucceedAttack] Jeśli cel nie ma paska przełamania, zadaje 200 obrażeń HP.
902. [Umiejętność wroga [817105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 200만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 200
   PL: [OnSucceedAttack] Obrażenia przełamania: 200
903. [Umiejętność wroga [817106] (ulepszenie 1) — nazwa] 응접도 제 7식 포착
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].name
   limit: do 40 znaków
   EN: Receiving Arts 7: Capture
   PL: Przyjmowanie, forma 7: Pojmanie
904. [Umiejętność wroga [817106] (ulepszenie 1) — opis] [StartBattle] [AaCfPcBb]을 가진 적만큼 가중치 증가\n[WhenUse] 메인 타겟보다 속도가 3이상 빠르다면, 참격 내성 약화 2 부여\n[WhenUse] 대상에게 [AaCfPcBb]이 있다면, 합 위력 +8\n[EndBattle] 모든 [AaCfPcBb] 제거
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AaCfPcBb], [WhenUse], [EndBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AaCfPcBb] = 버틀러의 표식 / Butler's Mark; [WhenUse] = [사용시] / [On Use]; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [StartBattle] Gain Atk Weight equal to the number of enemies with [AaCfPcBb]\n[WhenUse] If this unit's Speed is faster than the main target's by 3 or more, inflict 2 Slash Resist Down\n[WhenUse] If target has [AaCfPcBb], Clash Power +8\n[EndBattle] All [AaCfPcBb] expires
   PL: [StartBattle] Waga +1 za każdego wroga z efektem [AaCfPcBb]\n[WhenUse] Przy szybkości o co najmniej 3 większej niż głównego celu nakłada Osłabienie Odporności na Cięcie 2\n[WhenUse] Jeśli cel ma efekt [AaCfPcBb]: siła starcia +8\n[EndBattle] Usuwa wszystkie [AaCfPcBb]
905. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 884 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 890 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
907. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
909. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Umiejętność wroga [817106] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 4개 이상이면, 피해량의 30%만큼 참격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817106].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 4+ negative effects, deal 30% of damage dealt as bonus Slash damage
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 4 negatywne efekty: obrażenia od Cięcia równe 30% zadanych
911. [Umiejętność wroga [817107] (ulepszenie 1) — nazwa] 불청객 잡이
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817107].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper Apprehension
   PL: Pojmanie Intruza
912. [Umiejętność wroga [817107] (ulepszenie 1) — opis] [AaCfPcBc]이 있는 대상 우선 공격\n[DefeatDuel] 대상이 [AaCfPcBc]을 가지고 있다면, [AaCfPcBc] 소멸
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817107].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPcBc], [DefeatDuel]
   znaczenie tagów: [AaCfPcBc] = 포박술 / Binding Technique; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [AaCfPcBc]\n[DefeatDuel] If target has [AaCfPcBc] [AaCfPcBc] expires
   PL: Atakuje najpierw cel z efektem [AaCfPcBc]\n[DefeatDuel] Jeśli cel ma efekt [AaCfPcBc]: [AaCfPcBc] znika
913. [Umiejętność wroga [817107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Umiejętność wroga [817107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 6 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 6 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 6
915. [Umiejętność wroga [817107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 속도보다 3이상 빠르면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this unit's Speed is faster than the target's by 3 or more, reuse this Coin (1 time max)
   PL: [OnSucceedAttack] Jeśli szybkość jest o co najmniej 3 większa niż celu: ponowne użycie monety (maks. 1)
916. [Umiejętność wroga [817108] (ulepszenie 1) — nazwa] 응접도 제 3식 결속
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].name
   limit: do 40 znaków
   EN: Receiving Arts 3: Binding
   PL: Przyjmowanie, forma 3: Związanie
917. [Umiejętność wroga [817108] (ulepszenie 1) — opis] [WhenUse] 대상이 [AaCfPcBc]을 가지고 있다면, 기본 위력 +5\n[WhenUse] 대상이 [AaCfPcBc]을 가지고 있다면, [AaCfPcBc] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AaCfPcBc]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPcBc] = 포박술 / Binding Technique
   EN: [WhenUse] If target has [AaCfPcBc], Base Power +5\n[WhenUse] If target has [AaCfPcBc], inflict 1 [AaCfPcBc]
   PL: [WhenUse] Jeśli cel ma efekt [AaCfPcBc]: moc bazowa +5\n[WhenUse] Jeśli cel ma efekt [AaCfPcBc], nakłada: [AaCfPcBc] 1
918. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 884 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 890 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
922. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
923. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 3 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 3
924. [Umiejętność wroga [817108] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 3개 이상이면,이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817108].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 3+ negative effects, reuse this coin (1 time max)
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 3 negatywne efekty: ponowne użycie tej monety (maks. 1)
925. [Umiejętność wroga [817109] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817109].levelList[level=1].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Umiejętność wroga [817109] (ulepszenie 1) — opis] [OnSucceedEvade] 정신력 5 회복\n[OnSucceedEvade] 다음 턴만 슬롯 1개 증가. (최대 1번)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817109].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Heal 5 SP\n[OnSucceedEvade] Gain 1 more Slot just for the next Turn. (1 time max)
   PL: [OnSucceedEvade] Odzyskuje 5 pkt Poczytalności\n[OnSucceedEvade] Slot +1 tylko na następną turę. (maks. 1 raz)
927. [Umiejętność wroga [817110] (ulepszenie 1) — nazwa] 응접도 제 9식 와해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817110].levelList[level=1].name
   limit: do 50 znaków
   EN: Receiving Arts 9: Dissolution
   PL: Przyjmowanie, forma 9: Rozpad
928. [Umiejętność wroga [817110] (ulepszenie 1) — opis] [AaCfPcBc]이 있는 대상 우선 공격\n대상에게 [AaCfPcBc]이 있다면, 합 위력 +10\n[AaCfPcBc]이 없는 대상일 경우 이 스킬의 피해량 0이 됨.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817110].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPcBc]
   znaczenie tagów: [AaCfPcBc] = 포박술 / Binding Technique
   EN: Prioritizes targets with [AaCfPcBc]\nIf target has [AaCfPcBc], Base Power +10\nIf the target does not have [AaCfPcBc], this Skill deals 0 damage.
   PL: Atakuje najpierw cel z efektem [AaCfPcBc]\nJeśli cel ma efekt [AaCfPcBc]: siła starcia +10\nPrzeciw celowi bez efektu [AaCfPcBc] obrażenia tej umiejętności wynoszą 0.
929. [Umiejętność wroga [817110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 상태로 만듦.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target.
   PL: [OnSucceedAttack] Wprowadza cel w stan przełamania.
930. [Umiejętność wroga [817201] (ulepszenie 1) — nazwa] 파탄난 유리 세계로 얽힌 검
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817201].levelList[level=1].name
   limit: do 50 znaków
   EN: Fused Blade of Ruined Mirror Worlds
   PL: Miecz Spleciony z Rozbitych Lustrzanych Światów
931. [Umiejętność wroga [817201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가. [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count. Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3 (licznik +3)
932. [Umiejętność wroga [817202] (ulepszenie 1) — nazwa] 내려박기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817202].levelList[level=1].name
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [817202] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Enhancement], [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817202].levelList[level=1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
934. [Umiejętność wroga [817202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가. [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 931 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Umiejętność wroga [817202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Umiejętność wroga [817202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 [Laceration] 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict [Laceration] equal to [Sinking] on target
   PL: [OnSucceedAttack] Nakłada: [Laceration] o wartości równej [Sinking] celu
937. [Umiejętność wroga [817203] (ulepszenie 1) — nazwa] 원한풀기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817203].levelList[level=1].name
   limit: do 40 znaków
   EN: Resolving Grudges
   PL: Wyrównanie Rachunków
938. [Umiejętność wroga [817203] (ulepszenie 1) — opis] 대상의 [Sinking]이 5 이상이면, 합 위력 +1\n대상의 [Laceration]이 5 이상이면, 합 위력 +1\n[WinDuel] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817203].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [Laceration], [WinDuel]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If target has 5+ [Sinking], Clash Power +1\nIf target has 5+ [Laceration], Clash Power +1\n[WinDuel] Inflict +3 [Sinking] Count
   PL: Jeśli [Sinking] celu co najmniej 5: siła starcia +1\nJeśli [Laceration] celu co najmniej 5: siła starcia +1\n[WinDuel] Nakłada: [Sinking] (licznik +3)
939. [Umiejętność wroga [817203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +1
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [Umiejętność wroga [817203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Umiejętność wroga [817203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Umiejętność wroga [817204] (ulepszenie 1) — nazwa] 돌아온 악몽의 복수귀
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817204].levelList[level=1].name
   limit: do 50 znaków
   EN: The Nightmarish Vengeance, Returned
   PL: Mściciel z Koszmaru Powraca
943. [Umiejętność wroga [817204] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse] 대상에게 [AaCfPbBa]이 없으면 합 위력 +10\n[DefeatDuel] 다음 턴에 취약 3 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817204].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [AaCfPbBa], [DefeatDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [AaCfPbBa] = 폭발하는 우울 / Explosive Gloom; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CantChangeTarget]\n[WhenUse] If the target does not have [AaCfPbBa], Clash Power +10\n[DefeatDuel] Gain 3 Fragile next turn
   PL: [CantChangeTarget]\n[WhenUse] Jeśli cel nie ma efektu [AaCfPbBa]: siła starcia +10\n[DefeatDuel] Zyskuje na następną turę Podatność 3
944. [Umiejętność wroga [817204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Umiejętność wroga [817204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [Umiejętność wroga [817205] (ulepszenie 1) — nazwa] 죽도록 달려라 듀라한이여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817205].levelList[level=1].name
   limit: do 40 znaków
   EN: Ride for Death, Dullahan
   PL: Gnaj na śmierć, Dullahanie
947. [Umiejętność wroga [817205] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 대상에게 [AaCfPbBb]가 있으면 피해량 -100%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [AaCfPbBb]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [AaCfPbBb] = 폭발하는 질투 / Explosive Envy
   EN: [CantDuel]\n[WhenUse] If target has [AaCfPbBb], deal -100% damage
   PL: [CantDuel]\n[WhenUse] Jeśli cel ma efekt [AaCfPbBb]: obrażenia -100%
948. [Umiejętność wroga [817205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
949. [Umiejętność wroga [817205] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817205].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Umiejętność wroga [817206] (ulepszenie 1) — nazwa] 파탄의 와일드헌트
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817206].levelList[level=1].name
   limit: do 40 znaków
   EN: Wild Hunt of Desolation
   PL: Wild Hunt Zagłady
951. [Umiejętność wroga [817206] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 대상에게 [AaCfPbBc]가 있으면 피해량 -100%\n[WhenUse] 생존한 아군 수 1명 당 피해량 +25%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817206].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [AaCfPbBc]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [AaCfPbBc] = 폭발하는 분노 / Explosive Wrath
   EN: [CantDuel]\n[WhenUse] If target has [AaCfPbBc], deal -100% damage\n[WhenUse] Deal +25% damage for every surviving ally
   PL: [CantDuel]\n[WhenUse] Jeśli cel ma efekt [AaCfPbBc]: obrażenia -100%\n[WhenUse] Obrażenia +25% za każdego żywego sojusznika
952. [Umiejętność wroga [817207] (ulepszenie 1) — nazwa] 견뎌내기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817207].levelList[level=1].name
   limit: do 40 znaków
   EN: Withstand
   PL: Wytrwałość
953. [Umiejętność wroga [817207] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817207].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Enhancement]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WhenUse] Gain 1 [Enhancement] next turn (once per turn)
   PL: [WhenUse] Zyskuje na następną turę: [Enhancement] 1 (1 raz na turę)
954. [Umiejętność wroga [817208] (ulepszenie 1) — nazwa] 슬픔과 절규를 내뿜는 유리조각
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817208].levelList[level=1].name
   limit: do 50 znaków
   EN: Glass Shard of Wailing Sorrow
   PL: Odłamek Szkła Tryskający Smutkiem i Krzykiem
955. [Umiejętność wroga [817208] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817208].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Umiejętność wroga [817208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
957. [Umiejętność wroga [817208] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817208].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Umiejętność wroga [817301] (ulepszenie 1) — nazwa] 대검 베기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817301].levelList[level=1].name
   limit: do 40 znaków
   EN: Greatsword Rend
   PL: Cięcie Dwuręcznym Mieczem
959. [Umiejętność wroga [817301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가, [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count and 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3 (licznik +3)
960. [Umiejętność wroga [817302] (ulepszenie 1) — nazwa] 내려박기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817302].levelList[level=1].name
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
961. [Umiejętność wroga [817302] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Enhancement], [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817302].levelList[level=1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Umiejętność wroga [817302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가, [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
963. [Umiejętność wroga [817302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Umiejętność wroga [817302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 [Laceration] 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 936 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Umiejętność wroga [817303] (ulepszenie 1) — nazwa] 워더링하이츠여. 나의 부름에 응하도록
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817303].levelList[level=1].name
   limit: do 50 znaków
   EN: Heed My Call, Wuthering Heights
   PL: Wuthering Heights, odpowiedz na me wezwanie
966. [Umiejętność wroga [817303] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 다음 턴에 와일드 헌트 유닛 1명 생성
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [TabExplain]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\n[WhenUse] Generate 1 Wild Hunt[TabExplain] unit next turn
   PL: [CantDuel]\n[WhenUse] W następnej turze tworzy 1 jednostkę Wild Hunt
967. [Umiejętność wroga [817304] (ulepszenie 1) — nazwa] 네 놈도 이 관에 담아주지
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817304].levelList[level=1].name
   limit: do 50 znaków
   EN: You’ll Get Shoved In This Coffin Too
   PL: Ciebie Też Wsadzę do Tej Trumny
968. [Umiejętność wroga [817304] (ulepszenie 1) — opis] [CantDuel]\n[StartBattle] 이번 턴에 [VibrationExplosion], 흐트러짐 손상 효과로 받는 흐트러짐 피해 + 100%\n[WhenUse] 다음 턴에 자신을 포함한 모든 아군에게 [Enhancement] 3, [AttackDmgUp] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817304].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [VibrationExplosion], [WhenUse], [Enhancement], [AttackDmgUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantDuel]\n[StartBattle] +100% to the amount of Stagger Threshold raised from [VibrationExplosion] and any other Stagger Threshold raising effects\n[WhenUse] Apply 3 [Enhancement] and 3 [AttackDmgUp] to all allies, including this unit next turn
   PL: [CantDuel]\n[StartBattle] W tej turze obrażenia przełamania od efektu [VibrationExplosion] i innych +100%\n[WhenUse] Nakłada na następną turę na wszystkich sojuszników (w tym tę jednostkę): [Enhancement] 3, [AttackDmgUp] 3
969. [Umiejętność wroga [817305] (ulepszenie 1) — nazwa] 히스클리프들의 목을 벤다
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817305].levelList[level=1].name
   limit: do 40 znaków
   EN: Behead Heathcliffs
   PL: Ściąć Heathcliffów
970. [Umiejętność wroga [817305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Umiejętność wroga [817305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
972. [Umiejętność wroga [817306] (ulepszenie 1) — nazwa] 빈 관의 철퇴
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817306].levelList[level=1].name
   limit: do 40 znaków
   EN: Hollow Coffin Mace
   PL: Buzdygan Pustej Trumny
973. [Umiejętność wroga [817306] (ulepszenie 1) — opis] 대상의 [Sinking]이 5 이상이면, 합 위력 +1\n대상의 [Laceration]이 5 이상이면, 합 위력 +1\n[WinDuel] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817306].levelList[level=1].desc
   (powtórzenie elementu 938 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Umiejętność wroga [817306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Umiejętność wroga [817307] (ulepszenie 1) — nazwa] 죽도록 달려라 듀라한이여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817307].levelList[level=1].name
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Umiejętność wroga [817307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [Sinking] 5 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict 5 [Sinking]
   PL: Nakłada: [Sinking] 5
977. [Umiejętność wroga [817307] (ulepszenie 1) — moneta 3, efekt 1 — opis] [Sinking] 횟수 5 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817307].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict +5 [Sinking] Count
   PL: Nakłada: [Sinking] (licznik +5)
978. [Umiejętność wroga [817308] (ulepszenie 1) — nazwa] 견뎌내기
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817308].levelList[level=1].name
   (powtórzenie elementu 952 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Umiejętność wroga [817308] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817308].levelList[level=1].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Umiejętność wroga [817309] (ulepszenie 1) — nazwa] 마왕이 다녀가면 슬픔과 절규만이 남는다.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817309].levelList[level=1].name
   limit: do 60 znaków
   EN: Sorrow and Lament In The Erlking's Wake.
   PL: Gdzie przejdzie Król Olch, zostaje tylko smutek i krzyk.
981. [Umiejętność wroga [817309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4, [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Sinking] and 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4, [Laceration] 4
982. [Umiejętność wroga [817309] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817309].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2), [Laceration] (licznik +2)
983. [Umiejętność wroga [817309] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4, [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817309].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 981 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Umiejętność wroga [817309] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817309].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 982 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Umiejętność wroga [817310] (ulepszenie 1) — nazwa] 모든 히스클리프는 죽어야만 한다...
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817310].levelList[level=1].name
   limit: do 40 znaków
   EN: Every Heathcliff Must Die...
   PL: Każdy Heathcliff musi zginąć…
986. [Umiejętność wroga [817310] (ulepszenie 1) — opis] [CantChangeTarget]\n[CantDuel]\n이번 턴동안 흐트러짐 상태가 되지 않음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817310].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [CantDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantChangeTarget]\n[CantDuel]\nDoes not get Staggered this turn
   PL: [CantChangeTarget]\n[CantDuel]\nW tej turze nie ulega przełamaniu
987. [Umiejętność wroga [817310] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 최대 체력의 100%만큼 피해를 줌
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817310].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal damage equal to 100% of the target's max HP
   PL: [OnSucceedAttack] Zadaje obrażenia równe 100% maks. HP celu
988. [Umiejętność wroga [817401] (ulepszenie 1) — nazwa] 소용 없어
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817401].levelList[level=1].name
   limit: do 40 znaków
   EN: It's All Pointless
   PL: To Nic nie da
989. [Umiejętność wroga [817402] (ulepszenie 1) — nazwa] 그가 불행하지 않은 세상을 위해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817402].levelList[level=1].name
   limit: do 50 znaków
   EN: For a World Without His Suffering
   PL: Za świat, w którym on nie cierpi
990. [Umiejętność wroga [817402] (ulepszenie 1) — opis] [CantDuel]\n[StartBattle] 자신을 제외한 모든 아군에게 [Vulnerable] 2, [Enhancement] 2 부여\n[StartBattle] 다음 턴에 [Binding], [AttackDmgUp] 5 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817402].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [Vulnerable], [Enhancement], [Binding], [AttackDmgUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [Vulnerable] = 취약 / Fragile; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Binding] = 속박 / Bind; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantDuel]\n[StartBattle] Apply 2 [Vulnerable] and 2, [Enhancement] to all other allies\n[StartBattle] Gain 5 [Binding] and 5 [AttackDmgUp] next turn
   PL: [CantDuel]\n[StartBattle] Wszyscy inni sojusznicy: [Vulnerable] 2, [Enhancement] 2\n[StartBattle] Zyskuje na następną turę: [Binding] 5, [AttackDmgUp] 5
991. [Umiejętność wroga [817403] (ulepszenie 1) — nazwa] 모든 캐서린은 죽어야해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817403].levelList[level=1].name
   limit: do 40 znaków
   EN: Every Catherine Must Die
   PL: Każda Catherine Musi Zginąć
992. [Umiejętność wroga [817403] (ulepszenie 1) — opis] [CantDuel]\n모든 손의 체력이 1이면 피해량이 0이 됨\n[StartBattle] 자신을 제외한 모든 아군에게 [Vulnerable] 2, [Enhancement] 2 부여\n[EndSkill] [AaCfPcBn] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817403].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [Vulnerable], [Enhancement], [EndSkill], [AaCfPcBn]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [Vulnerable] = 취약 / Fragile; [Enhancement] = 공격 위력 증가 / Attack Power Up; [EndSkill] = [공격 종료시] / [Attack End]; [AaCfPcBn] = 찢어지는 마음 / Breaking Heart
   EN: [CantDuel]\nIf all Hands' HP are at 1, deal 0 damage\n[StartBattle] All other allies gain 2 [Vulnerable] and 2 [Enhancement]\n[EndSkill] Gain 1 [AaCfPcBn]
   PL: [CantDuel]\nJeśli HP wszystkich rąk to 1, obrażenia wynoszą 0\n[StartBattle] Wszyscy inni sojusznicy: [Vulnerable] 2, [Enhancement] 2\n[EndSkill] Zyskuje: [AaCfPcBn] 1
993. [Umiejętność wroga [817403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AaCfPcBn] 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AaCfPcBn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AaCfPcBn] = 찢어지는 마음 / Breaking Heart
   EN: [OnSucceedAttack] Inflict [AaCfPcBn]
   PL: [OnSucceedAttack] Nakłada: [AaCfPcBn]
994. [Umiejętność wroga [817404] (ulepszenie 1) — nazwa] 찢어지는 마음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817404].levelList[level=1].name
   limit: do 40 znaków
   EN: Breaking Heart
   PL: Pękające Serce
995. [Umiejętność wroga [817404] (ulepszenie 1) — opis] [EndSkill] [AaCfPcBn] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [AaCfPcBn]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [AaCfPcBn] = 찢어지는 마음 / Breaking Heart
   EN: [EndSkill] Gain 1 [AaCfPcBn]
   PL: [EndSkill] Zyskuje: [AaCfPcBn] 1
996. [Umiejętność wroga [817404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 15%만큼 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal damage equal to 15% of max HP
   PL: [OnSucceedAttack] Obrażenia równe 15% maks. HP
997. [Umiejętność wroga [817404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AaCfPcBn] 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 993 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Umiejętność wroga [819201] (ulepszenie 1) — nazwa] 비통한 눈물
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819201].levelList[level=1].name
   limit: do 40 znaków
   EN: Tears of Sorrow
   PL: Gorzkie Łzy
999. [Umiejętność wroga [819202] (ulepszenie 1) — nazwa] 비극의 손아귀
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819202].levelList[level=1].name
   limit: do 40 znaków
   EN: Clutch of Tragedy
   PL: Uścisk Tragedii
1000. [Umiejętność wroga [819202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [Umiejętność wroga [819202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Umiejętność wroga [819203] (ulepszenie 1) — nazwa] 절망의 손아귀
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819203].levelList[level=1].name
   limit: do 40 znaków
   EN: Clutch of Despair
   PL: Uścisk Rozpaczy
1003. [Umiejętność wroga [819203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [Umiejętność wroga [819203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 679 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1005. [Umiejętność wroga [819204] (ulepszenie 1) — nazwa] 무의미한 발악
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819204].levelList[level=1].name
   limit: do 40 znaków
   EN: Meaningless Writhing
   PL: Bezsensowna Szamotanina
1006. [Umiejętność wroga [819204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [819205] (ulepszenie 1) — nazwa] 남은 것은 고통 뿐...
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819205].levelList[level=1].name
   limit: do 50 znaków
   EN: Misery is All That Remains...
   PL: Zostało tylko cierpienie…
1008. [Umiejętność wroga [819205] (ulepszenie 1) — opis] [DefeatDuel] [AaCfPcBn] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [AaCfPcBn]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [AaCfPcBn] = 찢어지는 마음 / Breaking Heart
   EN: [DefeatDuel] Gain 1 [AaCfPcBn]
   PL: [DefeatDuel] Zyskuje: [AaCfPcBn] 1
1009. [Umiejętność wroga [819205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 15%만큼 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 996 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [Umiejętność wroga [819206] (ulepszenie 1) — nazwa] 잡히지 않는 영혼
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=819206].levelList[level=1].name
   limit: do 40 znaków
   EN: Soul Out of Reach
   PL: Nieuchwytna Dusza
1011. [Umiejętność wroga [817001] (ulepszenie 1) — nazwa] 치워...
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817001].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Remo...
   PL: Usu…
1012. [Umiejętność wroga [817001] (ulepszenie 1) — opis] 이 공격 스킬이 입힌 피해량의 10%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817001].levelList[level=1].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [817001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1014. [Umiejętność wroga [817001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [817001] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817001].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Umiejętność wroga [817002] (ulepszenie 1) — nazwa] ...놈
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817002].levelList[level=1].name
   limit: do 40 znaków
   EN: ... Bastard
   PL: …drań
1017. [Umiejętność wroga [817002] (ulepszenie 1) — opis] 대상보다 속도가 빠르다면, 합 위력+2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817002].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Clash Power +2
   PL: Jeśli szybkość jest większa niż celu: siła starcia +2
1018. [Umiejętność wroga [817002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1019. [Umiejętność wroga [817002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Umiejętność wroga [817002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상보다 속도가 3이상 빠르다면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [817003] (ulepszenie 1) — nazwa] 내 집...
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].name
   limit: do 40 znaków
   EN: This is My...
   PL: Mój dom…
1022. [Umiejętność wroga [817003] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격\n[WhenUse] 대상의 현재 체력 비율이 70% 미만이면, 합 위력 +2
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 20이상이면, 피해량 +100%
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Umiejętność wroga [817003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [EnemyKill] 이 스킬 재사용 (최대 1)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Umiejętność wroga [817004] (ulepszenie 1) — nazwa] 은…
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817004].levelList[level=1].name
   limit: do 40 znaków
   EN: Get...
   PL: …jednego…
1030. [Umiejętność wroga [817004] (ulepszenie 1) — opis] 히스클리프 우선 공격\n[WhenUse] 속도가 가장 낮은 적일 경우, 기본 위력 +3\n[WhenUse] 다음 턴에 [AaCfPbBe], [Vulnerable] 2, [Paralysis] 3, [Binding] 5 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817004].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AaCfPbBe], [Vulnerable], [Paralysis], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AaCfPbBe] = 사냥감 표시 / Marked Prey; [Vulnerable] = 취약 / Fragile; [Paralysis] = 마비 / Paralyze; [Binding] = 속박 / Bind
   EN: Prioritizes Heathcliff\n[WhenUse] If the target is the enemy with the slowest Speed, Base Power +3\n[WhenUse] Inflict [AaCfPbBe], 2 [Vulnerable], 3 [Paralysis], and 5 [Binding]
   PL: Atakuje najpierw Heathcliffa\n[WhenUse] Gdy cel to najwolniejszy wróg: moc bazowa +3\n[WhenUse] Nakłada na następną turę: [AaCfPbBe], [Vulnerable] 2, [Paralysis] 3, [Binding] 5
1031. [Umiejętność wroga [817004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Umiejętność wroga [817004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Umiejętność wroga [817005] (ulepszenie 1) — nazwa] 줘…!!
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].name
   limit: do 40 znaków
   EN: Back...!!
   PL: …dawaj…!!
1034. [Umiejętność wroga [817005] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].desc
   (powtórzenie elementu 535 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [817005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Umiejętność wroga [817005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [817005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 [AttackUp] 2 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [817005] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1039. [Umiejętność wroga [817005] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5이상이면, 피해량의 50%만큼 체력 회복
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817005].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [817006] (ulepszenie 1) — nazwa] 끼가…
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817006].levelList[level=1].name
   limit: do 40 znaków
   EN: ttle...
   PL: …gnoju…
1041. [Umiejętność wroga [817006] (ulepszenie 1) — opis] [AaCfPbBe]을 가지고 있는 대상 우선 공격\n대상의 속도가 자신보다 3 이상 낮다면, 이 스킬 재사용 (최대 1)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817006].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AaCfPbBe]
   znaczenie tagów: [AaCfPbBe] = 사냥감 표시 / Marked Prey
   EN: Prioritizes targets with [AaCfPbBe]\nIf this unit's Speed is faster than the target by 3 or more, reuse this Skill (1 time max)
   PL: Atakuje najpierw cel z efektem [AaCfPbBe]\nPrzy szybkości celu niższej o co najmniej 3: ponowne użycie tej umiejętności (maks. 1)
1042. [Umiejętność wroga [817006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Umiejętność wroga [817006] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 본체 및 부위 체력 회복
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817006].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Umiejętność wroga [817007] (ulepszenie 1) — nazwa] 가...
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817007].levelList[level=1].name
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [817007] (ulepszenie 1) — opis] 턴 종료시 보호막 체력이 남아있다면, 다음 턴에 [Protection] 4 얻음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817007].levelList[level=1].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [817008] (ulepszenie 1) — nazwa] ...피
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817008].levelList[level=1].name
   limit: do 40 znaków
   EN: ... de
   PL: …de
1047. [Umiejętność wroga [817008] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [Binding] 1 부여 (최대 2)
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817008].levelList[level=1].desc
   (powtórzenie elementu 548 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Umiejętność wroga [817009] (ulepszenie 1) — nazwa] 여긴...!
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].name
   limit: do 40 znaków
   EN: This Is...!
   PL: To moje…!
1049. [Umiejętność wroga [817009] (ulepszenie 1) — opis] 자신의 속도가 대상보다 높으면 코인 위력 +1
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].desc
   (powtórzenie elementu 550 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [817009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1051. [Umiejętność wroga [817009] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Umiejętność wroga [817009] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1053. [Umiejętność wroga [817009] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 30%만큼 타격 피해
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [817009] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10이상이면, 피해량의 70%만큼 체력 회복
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817009].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 555 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c6p3] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c6p3
- grupa rozdziału/trybu: `a1c6p3` · plik: `Skills_Enemy-a1c6p3.json`

1055. [Umiejętność wroga [9013601] (ulepszenie 1) — nazwa] ...크
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].name
   limit: do 40 znaków
   EN: ...nocking
   PL: …kanie
1056. [Umiejętność wroga [9013601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking]이 5이상이면, [AttackDown] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking], [AttackDown]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [WhenUse] If target has 5+ [Sinking], inflict 1 [AttackDown]
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 5: nakłada: [AttackDown] 1
1057. [Umiejętność wroga [9013601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [9013601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [9013601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [9013601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Umiejętność wroga [9013602] (ulepszenie 1) — nazwa] ...시간
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013602].levelList[level=1].name
   limit: do 40 znaków
   EN: ...to Clean
   PL: …sprzątania
1062. [Umiejętność wroga [9013602] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 10이하라면, [AttackDown] 2 부여\n[WinDuel] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013602].levelList[level=1].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [9013602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [PlusCoinValueDown] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PlusCoinValueDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop
   EN: [OnSucceedAttack] Inflict 1 [PlusCoinValueDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [PlusCoinValueDown] 1
1064. [Umiejętność wroga [9013602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [Umiejętność wroga [9013602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 364 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1066. [Umiejętność wroga [9013603] (ulepszenie 1) — nazwa] 대로...!
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].name
   limit: do 40 znaków
   EN: ...mmands...!
   PL: …każe pani…!
1067. [Umiejętność wroga [9013603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 3당 기본 위력 +1 (최대 3)\n[WinDuel] 모든 아군 정신력 5 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Base Power +1 for every 3 [Sinking] on target (max 3)\n[WinDuel] All allies heal 5 SP
   PL: [WhenUse] Moc bazowa +1 za każde 3 [Sinking] celu (maks. 3)\n[WinDuel] Wszyscy sojusznicy: +5 pkt Poczytalności
1068. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1069. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1072. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [Umiejętność wroga [9013603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1074. [Umiejętność wroga [9013604] (ulepszenie 1) — nazwa] 먼지...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].name
   limit: do 40 znaków
   EN: ...of Dust
   PL: Ani pył…
1075. [Umiejętność wroga [9013604] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당, 기본 위력 +1 (최대 3)\n[WhenUse] 대상의 [Sinking] 6당, 피해량 +10% (최대 30%)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Base Power +1 for every 6 [Sinking] on target (max 3)\n[WhenUse] Deal +10% damage for every 6 [Sinking] Count on target (max 30%)
   PL: [WhenUse] Moc bazowa +1 za każde 6 punktów efektu [Sinking] celu (maks. 3)\n[WhenUse] Obrażenia +10% za każde 6 punktów efektu [Sinking] celu (maks. 30%)
1076. [Umiejętność wroga [9013604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] on target. Reduce [Sinking] Count on target by 1
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Przygnębienia równe [Sinking] celu. [Sinking] celu: licznik -1
1077. [Umiejętność wroga [9013604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1076 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1078. [Umiejętność wroga [9013604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 추가 피해 입힘
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] on target.
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Przygnębienia równe [Sinking] celu
1079. [Umiejętność wroga [9013604] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1080. [Umiejętność wroga [9013604] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상의 [Sinking] 횟수가 3이상이면, 이 코인 재사용. (최대 2회)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 380 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1081. [Umiejętność wroga [9013605] (ulepszenie 1) — nazwa] 쥐새끼...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013605].levelList[level=1].name
   limit: do 40 znaków
   EN: Slipp...
   PL: Śli…
1082. [Umiejętność wroga [9013605] (ulepszenie 1) — opis] 턴 종료 시 보호막이 남아있다면, 50만큼 흐트러짐 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013605].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 50
   PL: Jeśli na koniec tury została Tarcza: obniża własny próg przełamania o 50
1083. [Umiejętność wroga [9013701] (ulepszenie 1) — nazwa] 잡배놈...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013701].levelList[level=1].name
   limit: do 40 znaków
   EN: Damn Pl...
   PL: Hoło…
1084. [Umiejętność wroga [9013701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Umiejętność wroga [9013701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1086. [Umiejętność wroga [9013702] (ulepszenie 1) — nazwa] 치워...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013702].levelList[level=1].name
   (powtórzenie elementu 1011 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1087. [Umiejętność wroga [9013702] (ulepszenie 1) — opis] [WinDuel] 기본 위력 +1
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013702].levelList[level=1].desc
   (powtórzenie elementu 710 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1088. [Umiejętność wroga [9013702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [AttackDown]이 있다면, 피해량 20%만큼 타격 피해 입힘
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1089. [Umiejętność wroga [9013702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [AttackDown]이 있다면, 피해량 20%만큼 타격 피해 입힘
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1090. [Umiejętność wroga [9013703] (ulepszenie 1) — nazwa] 단추...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013703].levelList[level=1].name
   limit: do 40 znaków
   EN: Make Things...
   PL: Trzeba…
1091. [Umiejętność wroga [9013703] (ulepszenie 1) — opis] [WinDuel] 대상의 [AttackDown]가 2 이상이면, 기본 위력 +1\n[WhenUse] 대상에게 [DefenseDown]이 있다면, 피해량 30%만큼 타격 피해 입힘
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013703].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [AttackDown], [WhenUse], [DefenseDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [WhenUse] = [사용시] / [On Use]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [WinDuel] If target has 2+ [AttackDown], Base Power +1\n[WhenUse] If target has [DefenseDown], deal 30% of damage dealt as bonus Blunt damage
   PL: [WinDuel] Jeśli [AttackDown] celu wynosi co najmniej 2: moc bazowa +1\n[WhenUse] Jeśli cel ma efekt [DefenseDown]: obrażenia od Uderzenia równe 30% zadanych
1092. [Umiejętność wroga [9013703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Umiejętność wroga [9013703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1094. [Umiejętność wroga [9013703] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 자신의 정신력 4 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013703].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1095. [Umiejętność wroga [9013704] (ulepszenie 1) — nazwa] ...주마
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].name
   limit: do 40 znaków
   EN: ... ove You
   PL: …żdżę cię
1096. [Umiejętność wroga [9013704] (ulepszenie 1) — opis] 부정적인 효과가 가장 많은 대상 우선 공격\n[WinDuel] 대상의 [DefenseDown] 3당 코인 위력 +1 (최대 3)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [DefenseDown]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Prioritizes targets with the most negative effects\n[WinDuel] Coin Power +1 for every 3 [DefenseDown] on target (max 3)
   PL: Atakuje najpierw cel z największą liczbą negatywnych efektów\n[WinDuel] Moc monety +1 za każde 3 punkty efektu [DefenseDown] celu (maks. 3)
1097. [Umiejętność wroga [9013704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1098. [Umiejętność wroga [9013704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 700 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1099. [Umiejętność wroga [9013704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1100. [Umiejętność wroga [9013704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [AttackDown] 2당 +30% (최대 120%)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 723 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [Umiejętność wroga [9013704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 대상의 부정적인 효과가 3개 이상이면, 이 코인 재사용 (1회)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target has 3+ negative effects, reuse this coin (once)
   PL: [OnSucceedAttackHead] Jeśli cel ma co najmniej 3 negatywne efekty: ponowne użycie monety (1 raz)
1102. [Umiejętność wroga [9013705] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013705].levelList[level=1].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1103. [Umiejętność wroga [9013705] (ulepszenie 1) — opis] [StartBattle] 살아있는 아군 수당 보호막 체력 20을 추가로 얻음
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 20 additional Shield HP for every surviving ally
   PL: [StartBattle] Zyskuje dodatkowo 20 HP Tarczy za każdego żywego sojusznika
1104. [Umiejętność wroga [9013801] (ulepszenie 1) — nazwa] 마르...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013801].levelList[level=1].name
   limit: do 40 znaków
   EN: Marc...
   PL: Marc…
1105. [Umiejętność wroga [9013801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1106. [Umiejętność wroga [9013802] (ulepszenie 1) — nazwa] ...트
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013802].levelList[level=1].name
   limit: do 40 znaków
   EN: ...te
   PL: …te
1107. [Umiejętność wroga [9013802] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과가 2개 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 2+ negative effects, Base Power +1
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +1
1108. [Umiejętność wroga [9013802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 3 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1109. [Umiejętność wroga [9013803] (ulepszenie 1) — nazwa] 플...쉬
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013803].levelList[level=1].name
   limit: do 40 znaków
   EN: Fl...he
   PL: Fl…he
1110. [Umiejętność wroga [9013803] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과가 4개 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 4+ negative effects, Coin Power +1
   PL: [WhenUse] Jeśli cel ma co najmniej 4 negatywne efekty: moc monety +1
1111. [Umiejętność wroga [9013803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1112. [Umiejętność wroga [9013803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [PenetrateTakeDamageUp] 1 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1113. [Umiejętność wroga [9013803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1114. [Umiejętność wroga [9013804] (ulepszenie 1) — nazwa] 꾸...와
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].name
   limit: do 40 znaków
   EN: Cou...oit
   PL: Cou…oit
1115. [Umiejętność wroga [9013804] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과가 5개 이상이면, 기본 위력 +2\n[WhenUse] 대상의 부정적인 효과가 5개 이상이면, 피해량 +30%
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 5+ negative effects, Base Power +2\n[WhenUse] If target has 5+ negative effects, deal +30% damage
   PL: [WhenUse] Jeśli cel ma co najmniej 5 negatywnych efektów: moc bazowa +2\n[WhenUse] Jeśli cel ma co najmniej 5 negatywnych efektów: obrażenia +30%
1116. [Umiejętność wroga [9013804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1117. [Umiejętność wroga [9013804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 364 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1118. [Umiejętność wroga [9013804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 5개 이상이면, 이 코인 재사용 (2회)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ negative effects, reuse this coin (2 times max)
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 5 negatywnych efektów: ponowne użycie monety (2 razy)
1119. [Umiejętność wroga [9013804] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 해제 가능한 부정적인 효과 무작위 하나 제거
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013804].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove 1 random removable negative effect applied on target
   PL: [OnSucceedAttack] Usuwa 1 losowy usuwalny negatywny efekt celu
1120. [Umiejętność wroga [9013805] (ulepszenie 1) — nazwa] ...
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013805].levelList[level=1].name
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1121. [Umiejętność wroga [9013805] (ulepszenie 1) — opis] [OnSucceedEvade] 정신력 5 회복 (최대 2회)
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013805].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Heal 5 SP (2 times max)
   PL: [OnSucceedEvade] Odzyskuje 5 pkt Poczytalności (maks. 2 razy)
