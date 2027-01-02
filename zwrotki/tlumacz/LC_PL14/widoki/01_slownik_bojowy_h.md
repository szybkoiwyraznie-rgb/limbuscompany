# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część h) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Statusy i efekty bojowe — Bufs (część 1/3)
- plik gry: `Bufs.json`

1. [Status [Enhancement] — nazwa] 공격 위력 증가
   źródło: Bufs.json :: dataList[id=Enhancement].name
   kontekst: identyfikator statusu w tekstach: `[Enhancement]`
   limit: do 40 znaków
   EN: Attack Power Up
   PL: Wzrost Mocy Ataku
2. [Status [Enhancement] — opis] 이번 턴 동안 공격 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=Enhancement].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Attack Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności ataku +{0}
3. [Status [Enhancement] — podsumowanie] 공격 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=Enhancement].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: ATK Skill Final Power +{0}
   PL: Moc końcowa umiejętności ataku +{0}
4. [Status [Agility] — nazwa] 신속
   źródło: Bufs.json :: dataList[id=Agility].name
   kontekst: identyfikator statusu w tekstach: `[Agility]`
   limit: do 40 znaków
   EN: Haste
   PL: Przyspieszenie
5. [Status [Agility] — opis] 이번 턴 동안 속도 +{0}
   źródło: Bufs.json :: dataList[id=Agility].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Speed +{0} for this turn.
   PL: W tej turze szybkość +{0}
6. [Status [Agility] — podsumowanie] 속도 +{0}
   źródło: Bufs.json :: dataList[id=Agility].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SPD +{0}
   PL: Szybkość +{0}
7. [Status [Endurance] — nazwa] 수비 위력 증가
   źródło: Bufs.json :: dataList[id=Endurance].name
   kontekst: identyfikator statusu w tekstach: `[Endurance]`
   limit: do 40 znaków
   EN: Defense Power Up
   PL: Wzrost Mocy Obrony
8. [Status [Endurance] — opis] 이번 턴 동안 수비 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=Endurance].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności obronnych +{0}
9. [Status [Endurance] — podsumowanie] 수비 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=Endurance].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: DEF Skill Final Power +{0}
   PL: Moc końcowa umiejętności obronnych +{0}
10. [Status [Reduction] — nazwa] 공격 위력 감소
   źródło: Bufs.json :: dataList[id=Reduction].name
   kontekst: identyfikator statusu w tekstach: `[Reduction]`
   limit: do 40 znaków
   EN: Attack Power Down
   PL: Spadek Mocy Ataku
11. [Status [Reduction] — opis] 이번 턴 동안 공격 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=Reduction].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Attack Skill Final Power -{0} for this turn.
   PL: W tej turze moc końcowa umiejętności ataku -{0}
12. [Status [Reduction] — podsumowanie] 공격 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=Reduction].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: ATK Skill Final Power -{0}
   PL: Moc końcowa umiejętności ataku -{0}
13. [Status [Binding] — nazwa] 속박
   źródło: Bufs.json :: dataList[id=Binding].name
   kontekst: identyfikator statusu w tekstach: `[Binding]`
   limit: do 40 znaków
   EN: Bind
   PL: Spętanie
14. [Status [Binding] — opis] 이번 턴 동안 속도 -{0}
   źródło: Bufs.json :: dataList[id=Binding].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Speed -{0} for this turn.
   PL: W tej turze szybkość -{0}
15. [Status [Binding] — podsumowanie] 속도 -{0}
   źródło: Bufs.json :: dataList[id=Binding].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SPD -{0}
   PL: Szybkość -{0}
16. [Status [Vulnerable] — nazwa] 취약
   źródło: Bufs.json :: dataList[id=Vulnerable].name
   kontekst: identyfikator statusu w tekstach: `[Vulnerable]`
   limit: do 40 znaków
   EN: Fragile
   PL: Podatność
17. [Status [Vulnerable] — opis] 이번 턴 동안 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=Vulnerable].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage this turn. (Max 100%)
   PL: W tej turze otrzymywane obrażenia +{0}0% (maks. 100%)
18. [Status [Vulnerable] — podsumowanie] 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=Vulnerable].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}0% Damage Taken
   PL: Otrzymywane obrażenia +{0}0%
19. [Status [Taunt] — nazwa] 도발
   źródło: Bufs.json :: dataList[id=Taunt].name
   kontekst: identyfikator statusu w tekstach: `[Taunt]`
   limit: do 40 znaków
   EN: Taunt
   PL: Prowokowanie
20. [Status [ElectricShock] — nazwa] 감전
   źródło: Bufs.json :: dataList[id=ElectricShock].name
   kontekst: identyfikator statusu w tekstach: `[ElectricShock]`
   limit: do 40 znaków
   EN: Shock
   PL: Porażenie
21. [Status [ElectricShock] — opis] 이번 턴동안 받는 피해가 {0}만큼 고정으로 증가
   źródło: Bufs.json :: dataList[id=ElectricShock].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take {0} more damage this turn.
   PL: W tej turze otrzymywane obrażenia rosną o stałe {0}
22. [Status [Target] — nazwa] 표적
   źródło: Bufs.json :: dataList[id=Target].name
   kontekst: identyfikator statusu w tekstach: `[Target]`
   limit: do 40 znaków
   EN: Marked
   PL: Oznaczenie
23. [Status [Target] — opis] [날카로운 칼] 패시브를 가지고 있는 캐릭터의 공격 대상이 됨
   źródło: Bufs.json :: dataList[id=Target].desc
   limit: do 120 znaków
   EN: Targeted by the character with the Passive [Sharp Edge].
   PL: Staje się celem ataku postaci z pasywką [Wyostrzone ostrze]
24. [Status [SelfHarm_LowMorale] — nazwa] 자해
   źródło: Bufs.json :: dataList[id=SelfHarm_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[SelfHarm_LowMorale]`
   limit: do 40 znaków
   EN: Compulsion
   PL: Samookaleczenie
25. [Status [SelfHarm_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 신속 2, 취약 2를 얻음
   źródło: Bufs.json :: dataList[id=SelfHarm_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Haste and 2 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Przyspieszenie 2 i Podatność 2
26. [Status [SelfHarm_Panic] — nazwa] 자해
   źródło: Bufs.json :: dataList[id=SelfHarm_Panic].name
   kontekst: identyfikator statusu w tekstach: `[SelfHarm_Panic]`
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Status [SelfHarm_Panic] — opis] - 패닉\n- 턴 시작 시 자신의 체력 -10
   źródło: Bufs.json :: dataList[id=SelfHarm_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Lose 10 HP
   PL: - Panika\n- Na początku tury traci 10 pkt HP
28. [Status [Blame_LowMorale] — nazwa] 비난
   źródło: Bufs.json :: dataList[id=Blame_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Blame_LowMorale]`
   limit: do 40 znaków
   EN: Outlash
   PL: Obwinianie
29. [Status [Blame_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 공격 위력 증가 2, 취약 2를 얻음
   źródło: Bufs.json :: dataList[id=Blame_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Attack Power Up and 2 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 2 i Podatność 2
30. [Status [Blame_Panic] — nazwa] 비난
   źródło: Bufs.json :: dataList[id=Blame_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Blame_Panic]`
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Status [Blame_Panic] — opis] - 패닉\n- 턴 시작 시 무작위 아군의 정신력 -20
   źródło: Bufs.json :: dataList[id=Blame_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: A random ally loses 20 SP
   PL: - Panika\n- Na początku tury losowy sojusznik traci 20 pkt Poczytalności
32. [Status [EgoErode] — nazwa] E.G.O침식
   źródło: Bufs.json :: dataList[id=EgoErode].name
   kontekst: identyfikator statusu w tekstach: `[EgoErode]`
   limit: do 40 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
33. [Status [EgoErode] — opis] 이번 턴 동안 명령 불가. E.G.O 침식 스킬만 사용 가능.
   źródło: Bufs.json :: dataList[id=EgoErode].desc
   limit: do 120 znaków
   EN: Won’t listen to orders and will only use Corrosion Skills.
   PL: W tej turze brak rozkazów. Można używać tylko umiejętności Korozji E.G.O.
34. [Status [EgoErode] — podsumowanie] 명령 불가. E.G.O 침식 스킬 사용
   źródło: Bufs.json :: dataList[id=EgoErode].summary
   limit: do 120 znaków
   EN: Out of control; uses Corrosion Skills
   PL: Brak rozkazów. Używa umiejętności Korozji E.G.O
35. [Status [Charge] — nazwa] 충전
   źródło: Bufs.json :: dataList[id=Charge].name
   kontekst: identyfikator statusu w tekstach: `[Charge]`
   limit: do 40 znaków
   EN: Charge
   PL: Ładunek
36. [Status [Charge] — opis] 소모 시 특정 스킬의 능력이 상승함. 횟수를 최대 20까지 얻을 수 있음. 턴 종료 시 횟수 1 감소.\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs.json :: dataList[id=Charge].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#1aece7>, </color>, {2}, \n
   EN: Resource used by certain skills for additional effects. Its Count can go up to 20. Count lowers by 1 at the end of each turn.\n\n<color=#1aece7>Total Count consumed: {2}</color>
   PL: Niektóre umiejętności zużywają go, by zyskać dodatkowe działanie. Licznik może sięgnąć 20. Na koniec tury licznik spada o 1.\n\n<color=#1aece7>Łącznie zużyty licznik: {2}</color>
37. [Status [Charge] — podsumowanie] 특정 스킬 사용 시 증가 또는 소모
   źródło: Bufs.json :: dataList[id=Charge].summary
   limit: do 120 znaków
   EN: Specific Skill Resource
   PL: Rośnie lub jest zużywany przy użyciu określonych umiejętności
38. [Status [DamageOverTime] — nazwa] 지속 피해
   źródło: Bufs.json :: dataList[id=DamageOverTime].name
   kontekst: identyfikator statusu w tekstach: `[DamageOverTime]`
   limit: do 40 znaków
   EN: Ongoing Damage
   PL: Obrażenia Ciągłe
39. [Status [DamageOverTime] — opis] 턴 시작 시 {0} 만큼 고정 체력 피해를 입음
   źródło: Bufs.json :: dataList[id=DamageOverTime].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn Start: Take {0} fixed HP damage.
   PL: Na początku tury otrzymuje {0} pkt stałych obrażeń HP
40. [Status [DamageOverTime] — podsumowanie] 고정 체력 피해 -{0}
   źródło: Bufs.json :: dataList[id=DamageOverTime].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} fixed HP damage
   PL: Stałe obrażenia HP: {0}
41. [Status [ResultEnhancement] — nazwa] 위력 증가
   źródło: Bufs.json :: dataList[id=ResultEnhancement].name
   kontekst: identyfikator statusu w tekstach: `[ResultEnhancement]`
   limit: do 40 znaków
   EN: Power Up
   PL: Wzrost Mocy
42. [Status [ResultEnhancement] — opis] 이번 턴 동안 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=ResultEnhancement].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności +{0}
43. [Status [ResultEnhancement] — podsumowanie] 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=ResultEnhancement].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power +{0}
   PL: Moc końcowa umiejętności +{0}
44. [Status [Protection] — nazwa] 보호
   źródło: Bufs.json :: dataList[id=Protection].name
   kontekst: identyfikator statusu w tekstach: `[Protection]`
   limit: do 40 znaków
   EN: Protection
   PL: Ochrona
45. [Status [Protection] — opis] 이번 턴 동안 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=Protection].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage this turn. (Max 100%)
   PL: W tej turze otrzymywane obrażenia -{0}0% (maks. 100%)
46. [Status [Protection] — podsumowanie] 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=Protection].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: -{0}0% Damage Taken
   PL: Otrzymywane obrażenia -{0}0%
47. [Status [AttackDmgUp] — nazwa] 피해량 증가
   źródło: Bufs.json :: dataList[id=AttackDmgUp].name
   kontekst: identyfikator statusu w tekstach: `[AttackDmgUp]`
   limit: do 40 znaków
   EN: Damage Up
   PL: Wzrost Obrażeń
48. [Status [AttackDmgUp] — opis] 이번 턴 동안 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AttackDmgUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami +{0}0% (maks. 100%)
49. [Status [AttackDmgUp] — podsumowanie] 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AttackDmgUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}0% Damage Dealt
   PL: Zadawane obrażenia +{0}0%
50. [Status [DefenseUp] — nazwa] 방어 레벨 증가
   źródło: Bufs.json :: dataList[id=DefenseUp].name
   kontekst: identyfikator statusu w tekstach: `[DefenseUp]`
   limit: do 40 znaków
   EN: Defense Level Up
   PL: Wzrost Poziomu Obrony
51. [Status [DefenseUp] — opis] 이번 턴 동안 방어 레벨 +{0}
   źródło: Bufs.json :: dataList[id=DefenseUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level +{0} for this turn.
   PL: W tej turze poziom obrony +{0}
52. [Status [DefenseUp] — podsumowanie] 방어 레벨 +{0}
   źródło: Bufs.json :: dataList[id=DefenseUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level +{0}
   PL: Poziom obrony +{0}
53. [Status [PlusCoinValueUp] — nazwa] 더하기 코인 강화
   źródło: Bufs.json :: dataList[id=PlusCoinValueUp].name
   kontekst: identyfikator statusu w tekstach: `[PlusCoinValueUp]`
   limit: do 40 znaków
   EN: Plus Coin Boost
   PL: Wzmocnienie Monet Dodatnich
54. [Status [PlusCoinValueUp] — opis] 이번 턴 동안 더하기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=PlusCoinValueUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Plus Coin Power +{0} for this turn.
   PL: W tej turze moc monet dodatnich +{0}
55. [Status [PlusCoinValueUp] — podsumowanie] 더하기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=PlusCoinValueUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Plus Coin Power +{0}
   PL: Moc monet dodatnich +{0}
56. [Status [MinusCoinValueUp] — nazwa] 빼기 코인 강화
   źródło: Bufs.json :: dataList[id=MinusCoinValueUp].name
   kontekst: identyfikator statusu w tekstach: `[MinusCoinValueUp]`
   limit: do 40 znaków
   EN: Minus Coin Boost
   PL: Wzmocnienie Monet Ujemnych
57. [Status [MinusCoinValueUp] — opis] 이번 턴 동안 빼기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=MinusCoinValueUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Minus Coin Power +{0} for this turn.
   PL: W tej turze moc monet ujemnych +{0}
58. [Status [MinusCoinValueUp] — podsumowanie] 빼기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=MinusCoinValueUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Minus Coin Power +{0}
   PL: Moc monet ujemnych +{0}
59. [Status [TimesCoinValueUp] — nazwa] 곱하기 코인 강화
   źródło: Bufs.json :: dataList[id=TimesCoinValueUp].name
   kontekst: identyfikator statusu w tekstach: `[TimesCoinValueUp]`
   limit: do 40 znaków
   EN: Multiply Coin Boost
   PL: Wzmocnienie Monet Mnożących
60. [Status [TimesCoinValueUp] — opis] 이번 턴 동안 곱하기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=TimesCoinValueUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Multiply Coin Power +{0} for this turn.
   PL: W tej turze moc monet mnożących +{0}
61. [Status [TimesCoinValueUp] — podsumowanie] 곱하기 코인 위력 +{0}
   źródło: Bufs.json :: dataList[id=TimesCoinValueUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Multiply Coin Power +{0}
   PL: Moc monet mnożących +{0}
62. [Status [Disarming] — nazwa] 수비 위력 감소
   źródło: Bufs.json :: dataList[id=Disarming].name
   kontekst: identyfikator statusu w tekstach: `[Disarming]`
   limit: do 40 znaków
   EN: Defense Power Down
   PL: Spadek Mocy Obrony
63. [Status [Disarming] — opis] 이번 턴 동안 수비 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=Disarming].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Skill Final Power -{0} for this turn.
   PL: W tej turze moc końcowa umiejętności obronnych -{0}
64. [Status [Disarming] — podsumowanie] 수비 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=Disarming].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: DEF Skill Final Power -{0}
   PL: Moc końcowa umiejętności obronnych -{0}
65. [Status [ResultReduction] — nazwa] 위력 감소
   źródło: Bufs.json :: dataList[id=ResultReduction].name
   kontekst: identyfikator statusu w tekstach: `[ResultReduction]`
   limit: do 40 znaków
   EN: Power Down
   PL: Spadek Mocy
66. [Status [ResultReduction] — opis] 이번 턴 동안 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=ResultReduction].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power -{0} for this turn.
   PL: W tej turze moc końcowa umiejętności -{0}
67. [Status [ResultReduction] — podsumowanie] 스킬의 최종 위력 -{0}
   źródło: Bufs.json :: dataList[id=ResultReduction].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power -{0}
   PL: Moc końcowa umiejętności -{0}
68. [Status [AttackDmgDown] — nazwa] 피해량 감소
   źródło: Bufs.json :: dataList[id=AttackDmgDown].name
   kontekst: identyfikator statusu w tekstach: `[AttackDmgDown]`
   limit: do 40 znaków
   EN: Damage Down
   PL: Spadek Obrażeń
69. [Status [AttackDmgDown] — opis] 이번 턴 동안 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AttackDmgDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami -{0}0% (maks. 100%)
70. [Status [AttackDmgDown] — podsumowanie] 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AttackDmgDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: -{0}0% Damage Dealt
   PL: Zadawane obrażenia -{0}0%
71. [Status [DefenseDown] — nazwa] 방어 레벨 감소
   źródło: Bufs.json :: dataList[id=DefenseDown].name
   kontekst: identyfikator statusu w tekstach: `[DefenseDown]`
   limit: do 40 znaków
   EN: Defense Level Down
   PL: Spadek Poziomu Obrony
72. [Status [DefenseDown] — opis] 이번 턴 동안 방어 레벨 -{0}
   źródło: Bufs.json :: dataList[id=DefenseDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level -{0} for this turn.
   PL: W tej turze poziom obrony -{0}
73. [Status [DefenseDown] — podsumowanie] 방어 레벨 -{0}
   źródło: Bufs.json :: dataList[id=DefenseDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level -{0}
   PL: Poziom obrony -{0}
74. [Status [Paralysis] — nazwa] 마비
   źródło: Bufs.json :: dataList[id=Paralysis].name
   kontekst: identyfikator statusu w tekstach: `[Paralysis]`
   limit: do 40 znaków
   EN: Paralyze
   PL: Paraliż
75. [Status [Paralysis] — opis] 이번 턴 동안 코인 {0}개의 값을 0으로 고정
   źródło: Bufs.json :: dataList[id=Paralysis].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Fix the Power of {0} Coin(s) to 0 for this turn.
   PL: W tej turze moc monet (liczba monet: {0}) zostaje ustalona na 0
76. [Status [Paralysis] — podsumowanie] {0}개의 코인 값 0
   źródło: Bufs.json :: dataList[id=Paralysis].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Coin(s) have 0 Power
   PL: Monety z mocą 0: {0}
77. [Status [PlusCoinValueDown] — nazwa] 더하기 코인 약화
   źródło: Bufs.json :: dataList[id=PlusCoinValueDown].name
   kontekst: identyfikator statusu w tekstach: `[PlusCoinValueDown]`
   limit: do 40 znaków
   EN: Plus Coin Drop
   PL: Osłabienie Monet Dodatnich
78. [Status [PlusCoinValueDown] — opis] 이번 턴 동안 더하기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=PlusCoinValueDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Plus Coin Power -{0} for this turn.
   PL: W tej turze moc monet dodatnich -{0}
79. [Status [PlusCoinValueDown] — podsumowanie] 더하기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=PlusCoinValueDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Plus Coin Power -{0}
   PL: Moc monet dodatnich -{0}
80. [Status [MinusCoinValueDown] — nazwa] 빼기 코인 약화
   źródło: Bufs.json :: dataList[id=MinusCoinValueDown].name
   kontekst: identyfikator statusu w tekstach: `[MinusCoinValueDown]`
   limit: do 40 znaków
   EN: Minus Coin Drop
   PL: Osłabienie Monet Ujemnych
81. [Status [MinusCoinValueDown] — opis] 이번 턴 동안 빼기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=MinusCoinValueDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Minus Coin Power -{0} for this turn.
   PL: W tej turze moc monet ujemnych -{0}
82. [Status [MinusCoinValueDown] — podsumowanie] 빼기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=MinusCoinValueDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Minus Coin Power -{0}
   PL: Moc monet ujemnych -{0}
83. [Status [TimesCoinValueDown] — nazwa] 곱하기 코인 약화
   źródło: Bufs.json :: dataList[id=TimesCoinValueDown].name
   kontekst: identyfikator statusu w tekstach: `[TimesCoinValueDown]`
   limit: do 40 znaków
   EN: Multiply Coin Drop
   PL: Osłabienie Monet Mnożących
84. [Status [TimesCoinValueDown] — opis] 이번 턴 동안 곱하기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=TimesCoinValueDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Multiply Coin Power -{0} for this turn.
   PL: W tej turze moc monet mnożących -{0}
85. [Status [TimesCoinValueDown] — podsumowanie] 곱하기 코인 위력 -{0}
   źródło: Bufs.json :: dataList[id=TimesCoinValueDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Multiply Coin Power -{0}
   PL: Moc monet mnożących -{0}
86. [Status [BeingGolden] — nazwa] 황금빛
   źródło: Bufs.json :: dataList[id=BeingGolden].name
   kontekst: identyfikator statusu w tekstach: `[BeingGolden]`
   limit: do 40 znaków
   EN: Golden Sheen
   PL: Złoty Blask
87. [Status [BeingGolden] — opis] 턴 시작 시 수치당 10만큼 체력 회복
   źródło: Bufs.json :: dataList[id=BeingGolden].desc
   limit: do 120 znaków
   EN: Turn Start: Heal 10 HP per Count.
   PL: Na początku tury odzyskuje 10 pkt HP za każdy punkt wartości
88. [Status [BeingGolden] — podsumowanie] 체력 회복
   źródło: Bufs.json :: dataList[id=BeingGolden].summary
   limit: do 120 znaków
   EN: HP Recovery
   PL: Leczenie HP
89. [Status [MoonLight] — nazwa] 달빛
   źródło: Bufs.json :: dataList[id=MoonLight].name
   kontekst: identyfikator statusu w tekstach: `[MoonLight]`
   limit: do 40 znaków
   EN: Moonlight
   PL: Blask Księżyca
90. [Status [MoonLight] — opis] 특정 스킬 사용 시 달빛을 소모하여 추가 효과가 발동함
   źródło: Bufs.json :: dataList[id=MoonLight].desc
   limit: do 120 znaków
   EN: Resource used by certain skills for additional effects.
   PL: Niektóre umiejętności zużywają Blask Księżyca, by wywołać dodatkowe działanie
91. [Status [MoonLight] — podsumowanie] 추가 효과 발동
   źródło: Bufs.json :: dataList[id=MoonLight].summary
   limit: do 120 znaków
   EN: For additional effects
   PL: Dodatkowe działanie
92. [Status [Daunted_LowMorale] — nazwa] 위축 (사기저하)
   źródło: Bufs.json :: dataList[id=Daunted_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Daunted_LowMorale]`
   limit: do 40 znaków
   EN: Atrophied (Low Morale)
   PL: Struchlenie (Niskie Morale)
93. [Status [Daunted_LowMorale] — opis] 턴 시작 시 공격 위력 감소 2를 얻음
   źródło: Bufs.json :: dataList[id=Daunted_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Attack Power Down.
   PL: Na początku tury zyskuje Spadek Mocy Ataku 2
94. [Status [Daunted_LowMorale] — podsumowanie] 공격 위력 감소 2 얻음
   źródło: Bufs.json :: dataList[id=Daunted_LowMorale].summary
   limit: do 120 znaków
   EN: Gain 2 Attack Power Down
   PL: Zyskuje Spadek Mocy Ataku 2
95. [Status [Daunted_Panic] — nazwa] 위축
   źródło: Bufs.json :: dataList[id=Daunted_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Daunted_Panic]`
   limit: do 40 znaków
   EN: Atrophied
   PL: Struchlenie
96. [Status [Daunted_Panic] — opis] - 패닉\n- 턴 시작 시 공격 위력 감소 4를 얻음
   źródło: Bufs.json :: dataList[id=Daunted_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 4 Attack Power Down
   PL: - Panika\n- Na początku tury zyskuje Spadek Mocy Ataku 4
97. [Status [Daunted_Panic] — podsumowanie] 공격 위력 감소 4 얻음
   źródło: Bufs.json :: dataList[id=Daunted_Panic].summary
   limit: do 120 znaków
   EN: Gain 4 Attack Power Down
   PL: Zyskuje Spadek Mocy Ataku 4
98. [Status [Overwhelm_LowMorale] — nazwa] 압도 (사기저하)
   źródło: Bufs.json :: dataList[id=Overwhelm_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Overwhelm_LowMorale]`
   limit: do 40 znaków
   EN: Overwhelmed (Low Morale)
   PL: Przytłoczenie (Niskie Morale)
99. [Status [Overwhelm_LowMorale] — opis] 턴 시작 시 공격 위력 감소 2를 얻음
   źródło: Bufs.json :: dataList[id=Overwhelm_LowMorale].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Status [Overwhelm_LowMorale] — podsumowanie] 공격 위력 감소 2 얻음
   źródło: Bufs.json :: dataList[id=Overwhelm_LowMorale].summary
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Status [Overwhelm_Panic] — nazwa] 압도
   źródło: Bufs.json :: dataList[id=Overwhelm_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Overwhelm_Panic]`
   limit: do 40 znaków
   EN: Overwhelmed
   PL: Przytłoczenie
102. [Status [Overwhelm_Panic] — opis] - 패닉\n- 이번 턴 동안 행동하지 않음
   źródło: Bufs.json :: dataList[id=Overwhelm_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Does not act for this turn
   PL: - Panika\n- W tej turze nie działa
103. [Status [Overwhelm_Panic] — podsumowanie] 행동하지 않음
   źródło: Bufs.json :: dataList[id=Overwhelm_Panic].summary
   limit: do 120 znaków
   EN: Inactive
   PL: Nie działa
104. [Status [Anger_LowMorale] — nazwa] 분함
   źródło: Bufs.json :: dataList[id=Anger_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Anger_LowMorale]`
   limit: do 40 znaków
   EN: Agitated
   PL: Rozżalenie
105. [Status [Anger_LowMorale] — opis] - 사기저하\n- 턴 시작 시  피해량 증가 1, 취약 2를 얻음
   źródło: Bufs.json :: dataList[id=Anger_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Attack Power Up and 2 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Obrażeń 1, Podatność 2
106. [Status [Anger_LowMorale] — podsumowanie] 피해량 증가 1, 취약 2 얻음
   źródło: Bufs.json :: dataList[id=Anger_LowMorale].summary
   limit: do 120 znaków
   EN: Gain 1 Damage Up and 2 Fragile
   PL: Zyskuje Wzrost Obrażeń 1, Podatność 2
107. [Status [Anger_Panic] — nazwa] 분함
   źródło: Bufs.json :: dataList[id=Anger_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Anger_Panic]`
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Status [Anger_Panic] — opis] - 패닉\n- 턴 시작 시  피해량 증가 2, 취약5를 얻음
   źródło: Bufs.json :: dataList[id=Anger_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Damage Up and 5 Fragile
   PL: - Panika\n- Na początku tury zyskuje Wzrost Obrażeń 2, Podatność 5
109. [Status [Anger_Panic] — podsumowanie] 피해량 증가 2, 취약 5 얻음
   źródło: Bufs.json :: dataList[id=Anger_Panic].summary
   limit: do 120 znaków
   EN: Gain 2 Damage Up and 5 Fragile
   PL: Zyskuje Wzrost Obrażeń 2, Podatność 5
110. [Status [Run_LowMorale] — nazwa] 도주
   źródło: Bufs.json :: dataList[id=Run_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Run_LowMorale]`
   limit: do 40 znaków
   EN: Running
   PL: Ucieczka
111. [Status [Run_LowMorale] — opis] 행동하지 않음. 피격 시, 해당 스킬 종료 후 사망
   źródło: Bufs.json :: dataList[id=Run_LowMorale].desc
   limit: do 120 znaków
   EN: Does not act. When hit, this unit is defeated after the skill ends.
   PL: Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności
112. [Status [Run_LowMorale] — podsumowanie] 행동하지 않음
   źródło: Bufs.json :: dataList[id=Run_LowMorale].summary
   limit: do 120 znaków
   EN: Inactive & Fleeing
   PL: Nie działa
113. [Status [Nail] — nazwa] N사의 못
   źródło: Bufs.json :: dataList[id=Nail].name
   kontekst: identyfikator statusu w tekstach: `[Nail]`
   limit: do 40 znaków
   EN: N Corp’s Nails
   PL: Gwoździe N Corp.
114. [Status [Nail] — opis] 턴 시작 시 출혈 1을 얻고, 출혈 횟수가 {0} 증가. 턴 종료 시 수치가 1 감소
   źródło: Bufs.json :: dataList[id=Nail].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Turn Start: Gain 1 Bleed and increase the Bleed Count by {0}.\nTurn End: Reduce this effect by 1.
   PL: Na początku tury otrzymuje Krwawienie 1, a licznik Krwawienia rośnie o {0}. Na koniec tury wartość spada o 1
115. [Status [Nail] — podsumowanie] 출혈 1 얻음. 출혈 횟수 {0} 증가
   źródło: Bufs.json :: dataList[id=Nail].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain 1 Bleed and add +{0} Bleed Count
   PL: Otrzymuje Krwawienie 1. Licznik Krwawienia +{0}
116. [Status [Inactible] — nazwa] 행동 불가
   źródło: Bufs.json :: dataList[id=Inactible].name
   kontekst: identyfikator statusu w tekstach: `[Inactible]`
   limit: do 40 znaków
   EN: Immobilized
   PL: Unieruchomienie
117. [Status [Inactible] — opis] 이번 턴 동안 행동하지 않음
   źródło: Bufs.json :: dataList[id=Inactible].desc
   limit: do 120 znaków
   EN: Does not act for this turn.
   PL: W tej turze nie wykonuje żadnego działania
118. [Status [Inactible] — podsumowanie] 행동하지 않음
   źródło: Bufs.json :: dataList[id=Inactible].summary
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Status [Combustion] — nazwa] 화상
   źródło: Bufs.json :: dataList[id=Combustion].name
   kontekst: identyfikator statusu w tekstach: `[Combustion]`
   limit: do 40 znaków
   EN: Burn
   PL: Oparzenie
120. [Status [Combustion] — opis] {1}턴 동안 턴 종료 시 {0}만큼 고정 체력 피해를 입음
   źródło: Bufs.json :: dataList[id=Combustion].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: Turn End: Take {0} fixed damage. Lasts {1} turn(s).
   PL: Na koniec tury otrzymuje {0} pkt stałych obrażeń HP. Pozostałe tury: {1}
121. [Status [Combustion] — podsumowanie] 고정 체력 피해 -{0}
   źródło: Bufs.json :: dataList[id=Combustion].summary
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Status [Laceration] — nazwa] 출혈
   źródło: Bufs.json :: dataList[id=Laceration].name
   kontekst: identyfikator statusu w tekstach: `[Laceration]`
   limit: do 40 znaków
   EN: Bleed
   PL: Krwawienie
123. [Status [Laceration] — opis] {1}번 공격 스킬의 코인 판정 시 {0}만큼 고정 체력 피해를 받음
   źródło: Bufs.json :: dataList[id=Laceration].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: The next {1} time(s) this unit tosses an attack skill Coin, take {0} fixed damage.
   PL: Przy rzucie monetą umiejętności ataku otrzymuje {0} pkt stałych obrażeń HP. Pozostałe rzuty: {1}
124. [Status [Laceration] — podsumowanie] 고정 체력 피해 -{0}
   źródło: Bufs.json :: dataList[id=Laceration].summary
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Status [Vibration] — nazwa] 진동
   źródło: Bufs.json :: dataList[id=Vibration].name
   kontekst: identyfikator statusu w tekstach: `[Vibration]`
   limit: do 40 znaków
   EN: Tremor
   PL: Drżenie
126. [Status [Vibration] — opis] {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=Vibration].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: When hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by {0}. Lasts {1} turn(s).
   PL: Po przyjęciu ciosu umiejętnością wywołującą Wybuch Drżenia otrzymuje {0} pkt obrażeń przełamania. Pozostałe tury: {1}
127. [Status [Vibration] — podsumowanie] {0}만큼 흐트러짐 손상
   źródło: Bufs.json :: dataList[id=Vibration].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Raise Stagger Threshold by {0}
   PL: Obrażenia przełamania: {0}
128. [Status [Burst] — nazwa] 파열
   źródło: Bufs.json :: dataList[id=Burst].name
   kontekst: identyfikator statusu w tekstach: `[Burst]`
   limit: do 40 znaków
   EN: Rupture
   PL: Rozerwanie
129. [Status [Burst] — opis] {1}번 피격 시 {0}만큼 고정 체력 피해를 받음
   źródło: Bufs.json :: dataList[id=Burst].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: The next {1} time(s) the unit is hit, take {0} fixed damage.
   PL: Po otrzymaniu trafienia otrzymuje {0} pkt stałych obrażeń HP. Pozostałe trafienia: {1}
130. [Status [Burst] — podsumowanie] 고정 체력 피해 -{0}
   źródło: Bufs.json :: dataList[id=Burst].summary
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Status [Sinking] — nazwa] 침잠
   źródło: Bufs.json :: dataList[id=Sinking].name
   kontekst: identyfikator statusu w tekstach: `[Sinking]`
   limit: do 40 znaków
   EN: Sinking
   PL: Zatonięcie
132. [Status [Sinking] — opis] {1}번 피격 시 {0}만큼 고정 정신력 피해를 받음. (정신력이 없는 대상에게는 우울 속성 피해로 적용됨)
   źródło: Bufs.json :: dataList[id=Sinking].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: The next {1} time(s) the unit is hit, take {0} fixed SP damage. (Non-SP Units take Gloom damage.)
   PL: Po trafieniu otrzymuje {0} pkt stałych obrażeń Poczytalności (bez Poczytalności: od Przygnębienia). Pozostałe trafienia: {1}
133. [Status [Sinking] — podsumowanie] 침잠 피해 -{0}
   źródło: Bufs.json :: dataList[id=Sinking].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Sinking DMG
   PL: Obrażenia Zatonięcia: {0}
134. [Status [Breath] — nazwa] 호흡
   źródło: Bufs.json :: dataList[id=Breath].name
   kontekst: identyfikator statusu w tekstach: `[Breath]`
   limit: do 40 znaków
   EN: Poise
   PL: Oddech
135. [Status [Breath] — opis] {1}회 적중 시 크리티컬 확률 {0}x5%만큼 증가
   źródło: Bufs.json :: dataList[id=Breath].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: Boost critical hit chance by {0}x5% for the next {1} hit(s).
   PL: Przy trafieniu szansa na trafienie krytyczne rośnie o {0}x5%. Pozostałe trafienia: {1}
136. [Status [Breath] — podsumowanie] 크리티컬 확률 {0}x5%
   źródło: Bufs.json :: dataList[id=Breath].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}x5% crit chance
   PL: Szansa na trafienie krytyczne: {0}x5%
137. [Status [BloodPocket] — nazwa] 피주머니
   źródło: Bufs.json :: dataList[id=BloodPocket].name
   kontekst: identyfikator statusu w tekstach: `[BloodPocket]`
   limit: do 40 znaków
   EN: Blood Sac
   PL: Bukłak Krwi
138. [Status [BloodPocket] — opis] 특정 수치에 강력한 공격을 사용
   źródło: Bufs.json :: dataList[id=BloodPocket].desc
   limit: do 120 znaków
   EN: Use a powerful attack at a certain Count.
   PL: Po osiągnięciu określonej wartości używa potężnego ataku
139. [Status [BloodPocket] — podsumowanie] 강력한 공격 사용
   źródło: Bufs.json :: dataList[id=BloodPocket].summary
   limit: do 120 znaków
   EN: Readies a powerful attack
   PL: Szykuje potężny atak
140. [Status [WaterPocket] — nazwa] 물주머니
   źródło: Bufs.json :: dataList[id=WaterPocket].name
   kontekst: identyfikator statusu w tekstach: `[WaterPocket]`
   limit: do 40 znaków
   EN: Fluid Sac
   PL: Bukłak Płynu
141. [Status [WaterPocket] — opis] {0}x20만큼 체력을 회복
   źródło: Bufs.json :: dataList[id=WaterPocket].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Heals {0} x 20 HP.
   PL: Odzyskuje {0}x20 pkt HP
142. [Status [WaterPocket] — podsumowanie] 체력 회복량 증가
   źródło: Bufs.json :: dataList[id=WaterPocket].summary
   limit: do 120 znaków
   EN: HP heal boost
   PL: Większe leczenie HP
143. [Status [DogThunder] — nazwa] 번개
   źródło: Bufs.json :: dataList[id=DogThunder].name
   kontekst: identyfikator statusu w tekstach: `[DogThunder]`
   limit: do 40 znaków
   EN: Lightning
   PL: Błyskawica
144. [Status [DogThunder] — opis] 특정 수치에 자신을 강화
   źródło: Bufs.json :: dataList[id=DogThunder].desc
   limit: do 120 znaków
   EN: Powers up at a certain Count.
   PL: Po osiągnięciu określonej wartości wzmacnia się
145. [Status [DogThunder] — podsumowanie] 자신 강화
   źródło: Bufs.json :: dataList[id=DogThunder].summary
   limit: do 120 znaków
   EN: Strengthens self
   PL: Wzmocnienie
146. [Status [Run_Panic] — nazwa] 압도
   źródło: Bufs.json :: dataList[id=Run_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Run_Panic]`
   limit: do 40 znaków
   EN: Oppression
   PL: Przytłoczenie
147. [Status [Run_Panic] — opis] 이번 턴 동안 행동 불가. 피격 시 공격자의 스킬이 종료된 후 도주함.
   źródło: Bufs.json :: dataList[id=Run_Panic].desc
   limit: do 120 znaków
   EN: Does not act. When hit, this unit is defeated after the skill ends.
   PL: W tej turze nie może działać. Po przyjęciu ciosu ucieka z walki, gdy umiejętność atakującego dobiegnie końca.
148. [Status [Run_Panic] — podsumowanie] 행동하지 않음
   źródło: Bufs.json :: dataList[id=Run_Panic].summary
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Status [Operation] — nazwa] 시술
   źródło: Bufs.json :: dataList[id=Operation].name
   kontekst: identyfikator statusu w tekstach: `[Operation]`
   limit: do 40 znaków
   EN: Surgery
   PL: Zabieg
150. [Status [Operation] — opis] 이 수치가 5가 되면 사망함\n최대 체력이 수치에 비례하여 20%씩 감소 \n가하는 피해량이 수치에 비례하여 20%씩 증가\n신속 {0}을 얻음
   źródło: Bufs.json :: dataList[id=Operation].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Die when Count reaches 5.\nReduce Max HP by 20% per Count ({0}).\nDeal +20% damage per Count ({0}).\nTurn Start: Gain {0} Haste.
   PL: Przy wartości 5 jednostka umiera\nMaks. HP -20% za każdy punkt wartości\nZadawane obrażenia +20% za każdy punkt wartości\nZyskuje Przyspieszenie {0}
151. [Status [Operation] — podsumowanie] 시술 5가 되면 사망
   źródło: Bufs.json :: dataList[id=Operation].summary
   limit: do 120 znaków
   EN: Dies at 5 Count
   PL: Umiera przy 5 punktach Zabiegu
152. [Status [Emergency_Operation] — nazwa] 긴급 시술
   źródło: Bufs.json :: dataList[id=Emergency_Operation].name
   kontekst: identyfikator statusu w tekstach: `[Emergency_Operation]`
   limit: do 40 znaków
   EN: Makeshift Surgery
   PL: Zabieg Doraźny
153. [Status [Emergency_Operation] — opis] 자신의 '긴급 시술' 수에 비례하여 최대 체력이 25%, 위력이 1만큼 증가함.\nn매 턴마다 '긴급 시술'을 1 얻음\n'긴급 시술'이 5가 될 경우, 사망함
   źródło: Bufs.json :: dataList[id=Emergency_Operation].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Boost Max HP by 25% and skill Power by 1 per this effect’s Count.\nEach turn, increase this effect’s Count by 1.\nDie when Count reaches 5.
   PL: Za każdy punkt ‘Zabiegu Doraźnego’ maks. HP rośnie o 25%, a moc o 1.\nCo turę zyskuje 1 punkt ‘Zabiegu Doraźnego’\nPrzy 5 punktach ‘Zabiegu Doraźnego’ jednostka umiera
154. [Status [Emergency_Operation] — podsumowanie] 긴급 시술 5가 되면 사망
   źródło: Bufs.json :: dataList[id=Emergency_Operation].summary
   limit: do 120 znaków
   EN: Dies at 5 Count
   PL: Umiera przy 5 punktach Zabiegu Doraźnego
155. [Status [BabayagaTimeLimit] — nazwa] 다가오는 바바야가
   źródło: Bufs.json :: dataList[id=BabayagaTimeLimit].name
   kontekst: identyfikator statusu w tekstach: `[BabayagaTimeLimit]`
   limit: do 40 znaków
   EN: Baba Yaga’s Coming!
   PL: Nadchodzi Baba Jaga
156. [Status [BabayagaTimeLimit] — opis] 바바야가가 당신에게 다가오고 있습니다. 달아나지 못하면 죽음을 맞이합니다.
   źródło: Bufs.json :: dataList[id=BabayagaTimeLimit].desc
   limit: do 120 znaków
   EN: Baba Yaga is closing in. Clear the way or face certain death.
   PL: Baba Jaga się zbliża. Jeśli nie zdołasz uciec, czeka cię śmierć.
157. [Status [BabayagaTimeLimit] — podsumowanie] 바바야가가 다가옵니다
   źródło: Bufs.json :: dataList[id=BabayagaTimeLimit].summary
   limit: do 120 znaków
   EN: Baba Yaga approaches!
   PL: Baba Jaga nadchodzi
158. [Status [PinkRibbon_Ishmael] — nazwa] 분홍 리본
   źródło: Bufs.json :: dataList[id=PinkRibbon_Ishmael].name
   kontekst: identyfikator statusu w tekstach: `[PinkRibbon_Ishmael]`
   limit: do 40 znaków
   EN: Pink Ribbons
   PL: Różowe Wstążki
159. [Status [PinkRibbon_Ishmael] — opis] 한 턴동안 공격 스킬의 코인을 사용할 때마다 수치 증가\n턴 종료 시 수치만큼 속박을 얻은 뒤 효과 소멸
   źródło: Bufs.json :: dataList[id=PinkRibbon_Ishmael].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Count by 1 whenever the unit tosses an attack skill Coin.\nTurn End: Gain Bind by the Count, then remove this effect.
   PL: W tej turze wartość rośnie przy każdym użyciu monety umiejętności ataku\nNa koniec tury zyskuje Spętanie równe wartości, po czym efekt znika
160. [Status [PinkRibbon_Ishmael] — podsumowanie] 속박 +{0}
   źródło: Bufs.json :: dataList[id=PinkRibbon_Ishmael].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain {0} Bind
   PL: Spętanie +{0}
161. [Status [Muckworm] — nazwa] 구더기
   źródło: Bufs.json :: dataList[id=Muckworm].name
   kontekst: identyfikator statusu w tekstach: `[Muckworm]`
   limit: do 40 znaków
   EN: Maggots
   PL: Czerwie
162. [Status [Muckworm] — opis] 턴 종료 시 수치만큼 탐식 피해를 받고, 출혈 횟수가 1 증가한 뒤 수치 1 감소
   źródło: Bufs.json :: dataList[id=Muckworm].desc
   limit: do 120 znaków
   EN: Turn End: Take Gluttony damage by the Count, then lower it by 1; Bleed Count +1.
   PL: Na koniec tury otrzymuje obrażenia od Obżarstwa równe wartości, licznik Krwawienia rośnie o 1, a wartość spada o 1
163. [Status [Muckworm] — podsumowanie] 수치만큼 탐식 피해. 출혈 횟수 1 증가
   źródło: Bufs.json :: dataList[id=Muckworm].summary
   limit: do 120 znaków
   EN: Gluttony damage; Bleed Count +1
   PL: Obrażenia od Obżarstwa równe wartości. Licznik Krwawienia +1
164. [Status [AttackUp] — nazwa] 공격 레벨 증가
   źródło: Bufs.json :: dataList[id=AttackUp].name
   kontekst: identyfikator statusu w tekstach: `[AttackUp]`
   limit: do 40 znaków
   EN: Offense Level Up
   PL: Wzrost Poziomu Ataku
165. [Status [AttackUp] — opis] 이번 턴 동안 공격 레벨 +{0}
   źródło: Bufs.json :: dataList[id=AttackUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Offense Level +{0} for this turn.
   PL: W tej turze poziom ataku +{0}
166. [Status [AttackUp] — podsumowanie] 공격 레벨 +{0}
   źródło: Bufs.json :: dataList[id=AttackUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Offense Level +{0}
   PL: Poziom ataku +{0}
167. [Status [AttackDown] — nazwa] 공격 레벨 감소
   źródło: Bufs.json :: dataList[id=AttackDown].name
   kontekst: identyfikator statusu w tekstach: `[AttackDown]`
   limit: do 40 znaków
   EN: Offense Level Down
   PL: Spadek Poziomu Ataku
168. [Status [AttackDown] — opis] 이번 턴 동안 공격 레벨 -{0}
   źródło: Bufs.json :: dataList[id=AttackDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Offense Level -{0} for this turn.
   PL: W tej turze poziom ataku -{0}
169. [Status [AttackDown] — podsumowanie] 공격 레벨 -{0}
   źródło: Bufs.json :: dataList[id=AttackDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Offense Level -{0}
   PL: Poziom ataku -{0}
170. [Status [Liu_Meursault_Guard_Buff] — nazwa] 태산
   źródło: Bufs.json :: dataList[id=Liu_Meursault_Guard_Buff].name
   kontekst: identyfikator statusu w tekstach: `[Liu_Meursault_Guard_Buff]`
   limit: do 40 znaków
   EN: Great Mountain
   PL: Wielka Góra
171. [Status [Liu_Meursault_Guard_Buff] — opis] 피격 시 화상 횟수 1 증가
   źródło: Bufs.json :: dataList[id=Liu_Meursault_Guard_Buff].desc
   limit: do 120 znaków
   EN: When attacked, inflict +1 Burn Count on the attacker.
   PL: Po otrzymaniu ataku licznik Oparzenia atakującego rośnie o 1
172. [Status [Liu_Meursault_Guard_Buff] — podsumowanie] 화상 횟수 1 증가
   źródło: Bufs.json :: dataList[id=Liu_Meursault_Guard_Buff].summary
   limit: do 120 znaków
   EN: Attacker Burn Count +1
   PL: Licznik Oparzenia atakującego +1
173. [Status [SlashResistUp] — nazwa] 참격 내성 강화
   źródło: Bufs.json :: dataList[id=SlashResistUp].name
   kontekst: identyfikator statusu w tekstach: `[SlashResistUp]`
   limit: do 40 znaków
   EN: Slash Resist Up
   PL: Wzmocnienie Odporności na Cięcie
174. [Status [SlashResistUp] — opis] 대상의 참격 내성을 {0:F1} 감소
   źródło: Bufs.json :: dataList[id=SlashResistUp].desc
   limit: do 120 znaków
   EN: Reduce Slash Resistance by {0:F1}
   PL: Mnożnik obrażeń od Cięcia otrzymywanych przez cel -{0:F1}
175. [Status [PenetrateResistUp] — nazwa] 관통 내성 강화
   źródło: Bufs.json :: dataList[id=PenetrateResistUp].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateResistUp]`
   limit: do 40 znaków
   EN: Pierce Resist Up
   PL: Wzmocnienie Odporności na Przebicie
176. [Status [PenetrateResistUp] — opis] 대상의 관통 내성을 {0:F1} 감소
   źródło: Bufs.json :: dataList[id=PenetrateResistUp].desc
   limit: do 120 znaków
   EN: Reduce Pierce Resistance by {0:F1}
   PL: Mnożnik obrażeń od Przebicia otrzymywanych przez cel -{0:F1}
177. [Status [HitResistUp] — nazwa] 타격 내성 강화
   źródło: Bufs.json :: dataList[id=HitResistUp].name
   kontekst: identyfikator statusu w tekstach: `[HitResistUp]`
   limit: do 40 znaków
   EN: Blunt Resist Up
   PL: Wzmocnienie Odporności na Uderzenie
178. [Status [HitResistUp] — opis] 대상의 타격 내성을 {0:F1} 감소
   źródło: Bufs.json :: dataList[id=HitResistUp].desc
   limit: do 120 znaków
   EN: Reduce Blunt Resistance by {0:F1}
   PL: Mnożnik obrażeń od Uderzenia otrzymywanych przez cel -{0:F1}
179. [Status [SlashDamageUp] — nazwa] 참격 피해량 증가
   źródło: Bufs.json :: dataList[id=SlashDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[SlashDamageUp]`
   limit: do 40 znaków
   EN: Slash DMG Up
   PL: Wzrost Obrażeń od Cięcia
180. [Status [SlashDamageUp] — opis] 이번 턴 동안 참격 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=SlashDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Slash skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Cięcie +{0}0% (maks. 100%)
181. [Status [SlashDamageUp] — podsumowanie] 참격 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=SlashDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Cięcie +{0}0%
182. [Status [PenetrateDamageUp] — nazwa] 관통 피해량 증가
   źródło: Bufs.json :: dataList[id=PenetrateDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateDamageUp]`
   limit: do 40 znaków
   EN: Pierce DMG Up
   PL: Wzrost Obrażeń od Przebicia
183. [Status [PenetrateDamageUp] — opis] 이번 턴 동안 관통 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=PenetrateDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Pierce skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Przebicie +{0}0% (maks. 100%)
184. [Status [PenetrateDamageUp] — podsumowanie] 관통 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=PenetrateDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pierce damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Przebicie +{0}0%
185. [Status [HitDamageUp] — nazwa] 타격 피해량 증가
   źródło: Bufs.json :: dataList[id=HitDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[HitDamageUp]`
   limit: do 40 znaków
   EN: Blunt DMG Up
   PL: Wzrost Obrażeń od Uderzenia
186. [Status [HitDamageUp] — opis] 이번 턴 동안 타격 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=HitDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Blunt skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Uderzenie +{0}0% (maks. 100%)
187. [Status [HitDamageUp] — podsumowanie] 타격 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=HitDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Uderzenie +{0}0%
188. [Status [SlashResistDown] — nazwa] 참격 내성 약화
   źródło: Bufs.json :: dataList[id=SlashResistDown].name
   kontekst: identyfikator statusu w tekstach: `[SlashResistDown]`
   limit: do 40 znaków
   EN: Slash Resist Down
   PL: Osłabienie Odporności na Cięcie
189. [Status [SlashResistDown] — opis] 대상의 참격 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=SlashResistDown].desc
   limit: do 120 znaków
   EN: Increase Slash Resistance by {0:F1}
   PL: Mnożnik obrażeń od Cięcia otrzymywanych przez cel +{0:F1}
190. [Status [PenetrateResistDown] — nazwa] 관통 내성 약화
   źródło: Bufs.json :: dataList[id=PenetrateResistDown].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateResistDown]`
   limit: do 40 znaków
   EN: Pierce Resist Down
   PL: Osłabienie Odporności na Przebicie
191. [Status [PenetrateResistDown] — opis] 대상의 관통 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=PenetrateResistDown].desc
   limit: do 120 znaków
   EN: Increase Pierce Resistance by {0:F1}
   PL: Mnożnik obrażeń od Przebicia otrzymywanych przez cel +{0:F1}
192. [Status [HitResistDown] — nazwa] 타격 내성 약화
   źródło: Bufs.json :: dataList[id=HitResistDown].name
   kontekst: identyfikator statusu w tekstach: `[HitResistDown]`
   limit: do 40 znaków
   EN: Blunt Resist Down
   PL: Osłabienie Odporności na Uderzenie
193. [Status [HitResistDown] — opis] 대상의 타격 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=HitResistDown].desc
   limit: do 120 znaków
   EN: Increase Blunt Resistance by {0:F1}
   PL: Mnożnik obrażeń od Uderzenia otrzymywanych przez cel +{0:F1}
194. [Status [SlashDamageDown] — nazwa] 참격 피해량 감소
   źródło: Bufs.json :: dataList[id=SlashDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[SlashDamageDown]`
   limit: do 40 znaków
   EN: Slash DMG Down
   PL: Spadek Obrażeń od Cięcia
195. [Status [SlashDamageDown] — opis] 이번 턴 동안 참격 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=SlashDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Slash skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Cięcie -{0}0% (maks. 100%)
196. [Status [SlashDamageDown] — podsumowanie] 참격 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=SlashDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Cięcie -{0}0%
197. [Status [PenetrateDamageDown] — nazwa] 관통 피해량 감소
   źródło: Bufs.json :: dataList[id=PenetrateDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateDamageDown]`
   limit: do 40 znaków
   EN: Pierce DMG Down
   PL: Spadek Obrażeń od Przebicia
198. [Status [PenetrateDamageDown] — opis] 이번 턴 동안 관통 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=PenetrateDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Pierce skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Przebicie -{0}0% (maks. 100%)
199. [Status [PenetrateDamageDown] — podsumowanie] 관통 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=PenetrateDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pierce damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Przebicie -{0}0%
200. [Status [HitDamageDown] — nazwa] 타격 피해량 감소
   źródło: Bufs.json :: dataList[id=HitDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[HitDamageDown]`
   limit: do 40 znaków
   EN: Blunt DMG Down
   PL: Spadek Obrażeń od Uderzenia
201. [Status [HitDamageDown] — opis] 이번 턴 동안 타격 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=HitDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Blunt skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Uderzenie -{0}0% (maks. 100%)
202. [Status [HitDamageDown] — podsumowanie] 타격 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=HitDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Uderzenie -{0}0%
203. [Status [CrimsonResistDown] — nazwa] 분노 내성 약화
   źródło: Bufs.json :: dataList[id=CrimsonResistDown].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonResistDown]`
   limit: do 40 znaków
   EN: Wrath Resist Down
   PL: Osłabienie Odporności na Gniew
204. [Status [CrimsonResistDown] — opis] 대상의 분노 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=CrimsonResistDown].desc
   limit: do 120 znaków
   EN: Increase Wrath Resistance by {0:F1}
   PL: Mnożnik obrażeń od Gniewu otrzymywanych przez cel +{0:F1}
205. [Status [ScarletResistDown] — nazwa] 색욕 내성 약화
   źródło: Bufs.json :: dataList[id=ScarletResistDown].name
   kontekst: identyfikator statusu w tekstach: `[ScarletResistDown]`
   limit: do 40 znaków
   EN: Lust Resist Down
   PL: Osłabienie Odporności na Żądzę
206. [Status [ScarletResistDown] — opis] 대상의 색욕 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=ScarletResistDown].desc
   limit: do 120 znaków
   EN: Increase Lust Resistance by {0:F1}
   PL: Mnożnik obrażeń od Żądzy otrzymywanych przez cel +{0:F1}
207. [Status [AmberResistDown] — nazwa] 나태 내성 약화
   źródło: Bufs.json :: dataList[id=AmberResistDown].name
   kontekst: identyfikator statusu w tekstach: `[AmberResistDown]`
   limit: do 40 znaków
   EN: Sloth Resist Down
   PL: Osłabienie Odporności na Lenistwo
208. [Status [AmberResistDown] — opis] 대상의 나태 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=AmberResistDown].desc
   limit: do 120 znaków
   EN: Increase Sloth Resistance by {0:F1}
   PL: Mnożnik obrażeń od Lenistwa otrzymywanych przez cel +{0:F1}
209. [Status [ShamrockResistDown] — nazwa] 탐식 내성 약화
   źródło: Bufs.json :: dataList[id=ShamrockResistDown].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockResistDown]`
   limit: do 40 znaków
   EN: Gluttony Resist Down
   PL: Osłabienie Odporności na Obżarstwo
210. [Status [ShamrockResistDown] — opis] 대상의 탐식 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=ShamrockResistDown].desc
   limit: do 120 znaków
   EN: Increase Gluttony Resistance by {0:F1}
   PL: Mnożnik obrażeń od Obżarstwa otrzymywanych przez cel +{0:F1}
211. [Status [AzureResistDown] — nazwa] 우울 내성 약화
   źródło: Bufs.json :: dataList[id=AzureResistDown].name
   kontekst: identyfikator statusu w tekstach: `[AzureResistDown]`
   limit: do 40 znaków
   EN: Gloom Resist Down
   PL: Osłabienie Odporności na Przygnębienie
212. [Status [AzureResistDown] — opis] 대상의 우울 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=AzureResistDown].desc
   limit: do 120 znaków
   EN: Increase Gloom Resistance by {0:F1}
   PL: Mnożnik obrażeń od Przygnębienia otrzymywanych przez cel +{0:F1}
213. [Status [IndigoResistDown] — nazwa] 오만 내성 약화
   źródło: Bufs.json :: dataList[id=IndigoResistDown].name
   kontekst: identyfikator statusu w tekstach: `[IndigoResistDown]`
   limit: do 40 znaków
   EN: Pride Resist Down
   PL: Osłabienie Odporności na Pychę
214. [Status [IndigoResistDown] — opis] 대상의 오만 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=IndigoResistDown].desc
   limit: do 120 znaków
   EN: Increase Pride Resistance by {0:F1}
   PL: Mnożnik obrażeń od Pychy otrzymywanych przez cel +{0:F1}
215. [Status [VioletResistDown] — nazwa] 질투 내성 약화
   źródło: Bufs.json :: dataList[id=VioletResistDown].name
   kontekst: identyfikator statusu w tekstach: `[VioletResistDown]`
   limit: do 40 znaków
   EN: Envy Resist Down
   PL: Osłabienie Odporności na Zazdrość
216. [Status [VioletResistDown] — opis] 대상의 질투 내성을 {0:F1} 증가
   źródło: Bufs.json :: dataList[id=VioletResistDown].desc
   limit: do 120 znaków
   EN: Increase Envy Resistance by {0:F1}
   PL: Mnożnik obrażeń od Zazdrości otrzymywanych przez cel +{0:F1}
217. [Status [CrimsonResistUp] — nazwa] 분노 내성 강화
   źródło: Bufs.json :: dataList[id=CrimsonResistUp].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonResistUp]`
   limit: do 40 znaków
   EN: Wrath Resist Up
   PL: Wzmocnienie Odporności na Gniew
218. [Status [ScarletResistUp] — nazwa] 색욕 내성 강화
   źródło: Bufs.json :: dataList[id=ScarletResistUp].name
   kontekst: identyfikator statusu w tekstach: `[ScarletResistUp]`
   limit: do 40 znaków
   EN: Lust Resist Up
   PL: Wzmocnienie Odporności na Żądzę
219. [Status [AmberResistUp] — nazwa] 나태 내성 강화
   źródło: Bufs.json :: dataList[id=AmberResistUp].name
   kontekst: identyfikator statusu w tekstach: `[AmberResistUp]`
   limit: do 40 znaków
   EN: Sloth Resist Up
   PL: Wzmocnienie Odporności na Lenistwo
220. [Status [ShamrockResistUp] — nazwa] 탐식 내성 강화
   źródło: Bufs.json :: dataList[id=ShamrockResistUp].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockResistUp]`
   limit: do 40 znaków
   EN: Gluttony Resist Up
   PL: Wzmocnienie Odporności na Obżarstwo
221. [Status [AzureResistUp] — nazwa] 우울 내성 강화
   źródło: Bufs.json :: dataList[id=AzureResistUp].name
   kontekst: identyfikator statusu w tekstach: `[AzureResistUp]`
   limit: do 40 znaków
   EN: Gloom Resist Up
   PL: Wzmocnienie Odporności na Przygnębienie
222. [Status [IndigoResistUp] — nazwa] 오만 내성 강화
   źródło: Bufs.json :: dataList[id=IndigoResistUp].name
   kontekst: identyfikator statusu w tekstach: `[IndigoResistUp]`
   limit: do 40 znaków
   EN: Pride Resist Up
   PL: Wzmocnienie Odporności na Pychę
223. [Status [VioletResistUp] — nazwa] 질투 내성 강화
   źródło: Bufs.json :: dataList[id=VioletResistUp].name
   kontekst: identyfikator statusu w tekstach: `[VioletResistUp]`
   limit: do 40 znaków
   EN: Envy Resist Up
   PL: Wzmocnienie Odporności na Zazdrość
224. [Status [CrimsonDamageDown] — nazwa] 분노 피해량 감소
   źródło: Bufs.json :: dataList[id=CrimsonDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonDamageDown]`
   limit: do 40 znaków
   EN: Wrath DMG Down
   PL: Spadek Obrażeń od Gniewu
225. [Status [CrimsonDamageDown] — opis] 이번 턴 동안 분노 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=CrimsonDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Wrath skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Gniew -{0}0% (maks. 100%)
226. [Status [CrimsonDamageDown] — podsumowanie] 분노 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=CrimsonDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Gniew -{0}0%
227. [Status [ScarletDamageDown] — nazwa] 색욕 피해량 감소
   źródło: Bufs.json :: dataList[id=ScarletDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[ScarletDamageDown]`
   limit: do 40 znaków
   EN: Lust DMG Down
   PL: Spadek Obrażeń od Żądzy
228. [Status [ScarletDamageDown] — opis] 이번 턴 동안 색욕 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ScarletDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Lust skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Żądza -{0}0% (maks. 100%)
229. [Status [ScarletDamageDown] — podsumowanie] 색욕 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=ScarletDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lust damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Żądza -{0}0%
230. [Status [AmberDamageDown] — nazwa] 나태 피해량 감소
   źródło: Bufs.json :: dataList[id=AmberDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[AmberDamageDown]`
   limit: do 40 znaków
   EN: Sloth DMG Down
   PL: Spadek Obrażeń od Lenistwa
231. [Status [AmberDamageDown] — opis] 이번 턴 동안 나태 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AmberDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Sloth skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Lenistwo -{0}0% (maks. 100%)
232. [Status [AmberDamageDown] — podsumowanie] 나태 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AmberDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Lenistwo -{0}0%
233. [Status [ShamrockDamageDown] — nazwa] 탐식 피해량 감소
   źródło: Bufs.json :: dataList[id=ShamrockDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockDamageDown]`
   limit: do 40 znaków
   EN: Gluttony DMG Down
   PL: Spadek Obrażeń od Obżarstwa
234. [Status [ShamrockDamageDown] — opis] 이번 턴 동안 탐식 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ShamrockDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Gluttony skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Obżarstwo -{0}0% (maks. 100%)
235. [Status [ShamrockDamageDown] — podsumowanie] 탐식 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=ShamrockDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gluttony damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Obżarstwo -{0}0%
236. [Status [AzureDamageDown] — nazwa] 우울 피해량 감소
   źródło: Bufs.json :: dataList[id=AzureDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[AzureDamageDown]`
   limit: do 40 znaków
   EN: Gloom DMG Down
   PL: Spadek Obrażeń od Przygnębienia
237. [Status [AzureDamageDown] — opis] 이번 턴 동안 우울 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Gloom skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Przygnębienie -{0}0% (maks. 100%)
238. [Status [AzureDamageDown] — podsumowanie] 우울 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AzureDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gloom damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Przygnębienie -{0}0%
239. [Status [IndigoDamageDown] — nazwa] 오만 피해량 감소
   źródło: Bufs.json :: dataList[id=IndigoDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[IndigoDamageDown]`
   limit: do 40 znaków
   EN: Pride DMG Down
   PL: Spadek Obrażeń od Pychy
240. [Status [IndigoDamageDown] — opis] 이번 턴 동안 오만 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=IndigoDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Pride skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Pycha -{0}0% (maks. 100%)
241. [Status [IndigoDamageDown] — podsumowanie] 오만 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=IndigoDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pride damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Pycha -{0}0%
242. [Status [VioletDamageDown] — nazwa] 질투 피해량 감소
   źródło: Bufs.json :: dataList[id=VioletDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[VioletDamageDown]`
   limit: do 40 znaków
   EN: Envy DMG Down
   PL: Spadek Obrażeń od Zazdrości
243. [Status [VioletDamageDown] — opis] 이번 턴 동안 질투 속성 스킬로 가하는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=VioletDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal -{0}0% damage with Envy skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Zazdrość -{0}0% (maks. 100%)
244. [Status [VioletDamageDown] — podsumowanie] 질투 속성 스킬로 가하는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=VioletDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy damage -{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Zazdrość -{0}0%
245. [Status [CrimsonDamageUp] — nazwa] 분노 피해량 증가
   źródło: Bufs.json :: dataList[id=CrimsonDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonDamageUp]`
   limit: do 40 znaków
   EN: Wrath DMG Up
   PL: Wzrost Obrażeń od Gniewu
246. [Status [CrimsonDamageUp] — opis] 이번 턴 동안 분노 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=CrimsonDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Wrath skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Gniew +{0}0% (maks. 100%)
247. [Status [CrimsonDamageUp] — podsumowanie] 분노 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=CrimsonDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Gniew +{0}0%
248. [Status [ScarletDamageUp] — nazwa] 색욕 피해량 증가
   źródło: Bufs.json :: dataList[id=ScarletDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[ScarletDamageUp]`
   limit: do 40 znaków
   EN: Lust DMG Up
   PL: Wzrost Obrażeń od Żądzy
249. [Status [ScarletDamageUp] — opis] 이번 턴 동안 색욕 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ScarletDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Lust skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Żądza +{0}0% (maks. 100%)
250. [Status [ScarletDamageUp] — podsumowanie] 색욕 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=ScarletDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lust damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Żądza +{0}0%
251. [Status [AmberDamageUp] — nazwa] 나태 피해량 증가
   źródło: Bufs.json :: dataList[id=AmberDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[AmberDamageUp]`
   limit: do 40 znaków
   EN: Sloth DMG Up
   PL: Wzrost Obrażeń od Lenistwa
252. [Status [AmberDamageUp] — opis] 이번 턴 동안 나태 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AmberDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Sloth skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Lenistwo +{0}0% (maks. 100%)
253. [Status [AmberDamageUp] — podsumowanie] 나태 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AmberDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Lenistwo +{0}0%
254. [Status [ShamrockDamageUp] — nazwa] 탐식 피해량 증가
   źródło: Bufs.json :: dataList[id=ShamrockDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockDamageUp]`
   limit: do 40 znaków
   EN: Gluttony DMG Up
   PL: Wzrost Obrażeń od Obżarstwa
255. [Status [ShamrockDamageUp] — opis] 이번 턴 동안 탐식 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ShamrockDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Gluttony skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Obżarstwo +{0}0% (maks. 100%)
256. [Status [ShamrockDamageUp] — podsumowanie] 탐식 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=ShamrockDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gluttony damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Obżarstwo +{0}0%
257. [Status [AzureDamageUp] — nazwa] 우울 피해량 증가
   źródło: Bufs.json :: dataList[id=AzureDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[AzureDamageUp]`
   limit: do 40 znaków
   EN: Gloom DMG Up
   PL: Wzrost Obrażeń od Przygnębienia
258. [Status [AzureDamageUp] — opis] 이번 턴 동안 우울 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Gloom skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Przygnębienie +{0}0% (maks. 100%)
259. [Status [AzureDamageUp] — podsumowanie] 우울 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AzureDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gloom damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Przygnębienie +{0}0%
260. [Status [IndigoDamageUp] — nazwa] 오만 피해량 증가
   źródło: Bufs.json :: dataList[id=IndigoDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[IndigoDamageUp]`
   limit: do 40 znaków
   EN: Pride DMG Up
   PL: Wzrost Obrażeń od Pychy
261. [Status [IndigoDamageUp] — opis] 이번 턴 동안 오만 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=IndigoDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Pride skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Pycha +{0}0% (maks. 100%)
262. [Status [IndigoDamageUp] — podsumowanie] 오만 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=IndigoDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pride damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Pycha +{0}0%
263. [Status [VioletDamageUp] — nazwa] 질투 피해량 증가
   źródło: Bufs.json :: dataList[id=VioletDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[VioletDamageUp]`
   limit: do 40 znaków
   EN: Envy DMG Up
   PL: Wzrost Obrażeń od Zazdrości
264. [Status [VioletDamageUp] — opis] 이번 턴 동안 질투 속성 스킬로 가하는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=VioletDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}0% damage with Envy skills this turn. (Max 100%)
   PL: W tej turze obrażenia zadawane umiejętnościami typu Zazdrość +{0}0% (maks. 100%)
265. [Status [VioletDamageUp] — podsumowanie] 질투 속성 스킬로 가하는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=VioletDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy damage +{0}0%
   PL: Obrażenia zadawane umiejętnościami typu Zazdrość +{0}0%
266. [Status [Curse] — nazwa] 저주
   źródło: Bufs.json :: dataList[id=Curse].name
   kontekst: identyfikator statusu w tekstach: `[Curse]`
   limit: do 40 znaków
   EN: Curse
   PL: Klątwa
267. [Status [Curse] — opis] 턴 종료 시 다음 턴에 공격 위력 감소 1, 수비 위력 감소 1, 공격 레벨 감소 2, 방어 레벨 감소 2 중 무작위 1개의 효과를 얻고, 수치 1 감소
   źródło: Bufs.json :: dataList[id=Curse].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Next turn, randomly gain one of the following, then reduce this effect’s Count by 1.\n1 Attack Power Down/1 Defense Power Down/2 Offense Level Down/2 Defense Level Down.
   PL: Na koniec tury zyskuje na następną turę jeden losowy efekt: Spadek Mocy Ataku 1, Spadek Mocy Obrony 1, Spadek Poziomu Ataku 2 lub Spadek Poziomu Obrony 2; potem wartość spada o 1
268. [Status [Curse] — podsumowanie] 무작위 효과 얻음. 수치 1 감소
   źródło: Bufs.json :: dataList[id=Curse].summary
   limit: do 120 znaków
   EN: Gain a negative status effect, then reduce Count by 1
   PL: Zyskuje losowy efekt. Wartość -1
269. [Status [AttackDmgUp_Weak] — nazwa] 약점 공격 시 피해 증가
   źródło: Bufs.json :: dataList[id=AttackDmgUp_Weak].name
   kontekst: identyfikator statusu w tekstach: `[AttackDmgUp_Weak]`
   limit: do 40 znaków
   EN: Weak-resist DMG Boost
   PL: Wzrost Obrażeń w Słaby Punkt
270. [Status [AttackDmgUp_Weak] — opis] 약점 공격 시 피해 {0}% 증가
   źródło: Bufs.json :: dataList[id=AttackDmgUp_Weak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Boost the damage of attacks against Weak resistances by {0}%
   PL: Obrażenia ataków w słaby punkt +{0}%
271. [Status [AttackDmgUp_Weak] — podsumowanie] 약점 피해량 +{0}%
   źródło: Bufs.json :: dataList[id=AttackDmgUp_Weak].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}% damage to Weak resistances
   PL: Obrażenia w słaby punkt +{0}%
272. [Status [Bullet] — nazwa] 탄환
   źródło: Bufs.json :: dataList[id=Bullet].name
   kontekst: identyfikator statusu w tekstach: `[Bullet]`
   limit: do 40 znaków
   EN: Ammo
   PL: Amunicja
273. [Status [Bullet] — opis] 특정 스킬에서 소모. 탄환이 없는 경우 스킬이 취소됨.
   źródło: Bufs.json :: dataList[id=Bullet].desc
   limit: do 120 znaków
   EN: Spent by certain skills. Some attacks cancel if lacking Ammo.
   PL: Zużywana przez niektóre umiejętności. Bez amunicji umiejętność zostaje anulowana.
274. [Status [Bullet] — podsumowanie] 탄환 소모
   źródło: Bufs.json :: dataList[id=Bullet].summary
   limit: do 120 znaków
   EN: Resource for certain skills
   PL: Zużycie amunicji
275. [Status [Meursault_Last_Remodeling] — nazwa] 마지막 개조
   źródło: Bufs.json :: dataList[id=Meursault_Last_Remodeling].name
   kontekst: identyfikator statusu w tekstach: `[Meursault_Last_Remodeling]`
   limit: do 40 znaków
   EN: Final Augment
   PL: Ostatnia Modyfikacja
276. [Status [Meursault_Last_Remodeling] — opis] 매 턴마다 공격 위력 증가, 수비 위력 증가, 신속 3을 얻고, {0} 턴 뒤 사망함
   źródło: Bufs.json :: dataList[id=Meursault_Last_Remodeling].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn Start: Gain 3 Attack Power Up, Defense Power Up, and Haste; die in {0} turn(s).
   PL: Co turę zyskuje Wzrost Mocy Ataku, Wzrost Mocy Obrony i Przyspieszenie 3; tury pozostałe do śmierci: {0}
277. [Status [Choice_90103301] — nazwa] 바둥거림
   źródło: Bufs.json :: dataList[id=Choice_90103301].name
   kontekst: identyfikator statusu w tekstach: `[Choice_90103301]`
   limit: do 40 znaków
   EN: Struggle
   PL: Szamotanina
278. [Status [Choice_90103301] — opis] 이번 전투 동안 속도 +1
   źródło: Bufs.json :: dataList[id=Choice_90103301].desc
   limit: do 120 znaków
   EN: Speed +1 for this battle.
   PL: W tej walce szybkość +1
279. [Status [Choice_90103301] — podsumowanie] 속도 +1
   źródło: Bufs.json :: dataList[id=Choice_90103301].summary
   limit: do 120 znaków
   EN: SPD +1
   PL: Szybkość +1
280. [Status [Choice_90103402] — nazwa] 후련함
   źródło: Bufs.json :: dataList[id=Choice_90103402].name
   kontekst: identyfikator statusu w tekstach: `[Choice_90103402]`
   limit: do 40 znaków
   EN: Relief
   PL: Ulga
281. [Status [Choice_90103402] — opis] 이번 전투 동안 속도 +2
   źródło: Bufs.json :: dataList[id=Choice_90103402].desc
   limit: do 120 znaków
   EN: Speed +2 for this battle.
   PL: W tej walce szybkość +2
282. [Status [Choice_90103402] — podsumowanie] 속도 +2
   źródło: Bufs.json :: dataList[id=Choice_90103402].summary
   limit: do 120 znaków
   EN: SPD +2
   PL: Szybkość +2
283. [Status [Choice_901001] — nazwa] 불번짐
   źródło: Bufs.json :: dataList[id=Choice_901001].name
   kontekst: identyfikator statusu w tekstach: `[Choice_901001]`
   limit: do 40 znaków
   EN: Spreading Flame
   PL: Szerzący się Ogień
284. [Status [Choice_901001] — opis] 다음 전투에서 분노 속성 죄를 보유하지 않은 인격이 스테이지 시작 시, 분노 피해 5를 입음
   źródło: Bufs.json :: dataList[id=Choice_901001].desc
   limit: do 120 znaków
   EN: At the start of the next Encounter, allies without Wrath Affinity take 5 Wrath damage
   PL: W następnej walce Tożsamości bez grzechu typu Gniew otrzymują na początku etapu 5 obrażeń od Gniewu
285. [Status [Choice_901007] — nazwa] 나긋한 배웅
   źródło: Bufs.json :: dataList[id=Choice_901007].name
   kontekst: identyfikator statusu w tekstach: `[Choice_901007]`
   limit: do 40 znaków
   EN: Gentle Sendoff
   PL: Łagodne Pożegnanie
286. [Status [Choice_901007] — opis] 턴 시작 시 10만큼 체력과 정신력 회복 (최대 3턴)
   źródło: Bufs.json :: dataList[id=Choice_901007].desc
   limit: do 120 znaków
   EN: Turn Start: Heal 10 HP and SP. (Up to 3 turns)
   PL: Na początku tury odzyskuje 10 pkt HP i Poczytalności (maks. 3 tury)
287. [Status [Choice_901007] — podsumowanie] 체력, 정신력 +10
   źródło: Bufs.json :: dataList[id=Choice_901007].summary
   limit: do 120 znaków
   EN: HP & SP +10
   PL: HP i Poczytalność +10
288. [Status [Choice_901009] — nazwa] 명순응
   źródło: Bufs.json :: dataList[id=Choice_901009].name
   kontekst: identyfikator statusu w tekstach: `[Choice_901009]`
   limit: do 40 znaków
   EN: Photopia
   PL: Adaptacja do Światła
289. [Status [Choice_901009] — opis] 다음 전투에서 모든 인격이 스킬 최종 위력 1 감소
   źródło: Bufs.json :: dataList[id=Choice_901009].desc
   limit: do 120 znaków
   EN: All Ally Units lose 1 Skill Final Power for the next Encounter
   PL: W następnej walce moc końcowa umiejętności wszystkich Tożsamości -1
290. [Status [Choice_901009] — podsumowanie] 스킬 최종 위력 -1
   źródło: Bufs.json :: dataList[id=Choice_901009].summary
   limit: do 120 znaków
   EN: Skill Final Power -1
   PL: Moc końcowa umiejętności -1
291. [Status [Choice_901010] — nazwa] 비워짐
   źródło: Bufs.json :: dataList[id=Choice_901010].name
   kontekst: identyfikator statusu w tekstach: `[Choice_901010]`
   limit: do 40 znaków
   EN: Emptied
   PL: Opróżnienie
292. [Status [Choice_901010] — opis] 전투 시작 시 색욕 공격 스킬을 보유하지 않은 인격이 흐트러짐 상태로 시작함
   źródło: Bufs.json :: dataList[id=Choice_901010].desc
   limit: do 120 znaków
   EN: Combat Start: Allies without Lust Affinity Attack Skill are Staggered.
   PL: Na początku walki Tożsamości bez umiejętności ataku typu Żądza zaczynają w stanie przełamania
293. [Status [Choice_901019] — nazwa] 오물
   źródło: Bufs.json :: dataList[id=Choice_901019].name
   kontekst: identyfikator statusu w tekstach: `[Choice_901019]`
   limit: do 40 znaków
   EN: Contamination
   PL: Nieczystości
294. [Status [Choice_901019] — opis] 전투 시작 시 속도 -2
   źródło: Bufs.json :: dataList[id=Choice_901019].desc
   limit: do 120 znaków
   EN: Combat Start: Speed -2.
   PL: Na początku walki szybkość -2
295. [Status [Choice_901019] — podsumowanie] 속도 -2
   źródło: Bufs.json :: dataList[id=Choice_901019].summary
   limit: do 120 znaków
   EN: SPD -2
   PL: Szybkość -2
296. [Status [Choice_1030301] — nazwa] 선택지 효과
   źródło: Bufs.json :: dataList[id=Choice_1030301].name
   kontekst: identyfikator statusu w tekstach: `[Choice_1030301]`
   limit: do 40 znaków
   EN: Event Effect
   PL: Efekt Wyboru
297. [Status [Choice_1030301] — opis] 전투 시작 시 공격 위력 증가 3 얻음
   źródło: Bufs.json :: dataList[id=Choice_1030301].desc
   limit: do 120 znaków
   EN: Combat Start: Gain 3 Attack Power Up.
   PL: Na początku walki zyskuje Wzrost Mocy Ataku 3
298. [Status [Choice_1030301] — podsumowanie] 공격 위력 증가 3 얻음
   źródło: Bufs.json :: dataList[id=Choice_1030301].summary
   limit: do 120 znaków
   EN: Gain 3 Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku 3
299. [Status [Choice_1030501] — nazwa] 선택지 효과
   źródło: Bufs.json :: dataList[id=Choice_1030501].name
   kontekst: identyfikator statusu w tekstach: `[Choice_1030501]`
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Status [Choice_1030501] — opis] 매 턴 공격 위력 감소 5 얻음
   źródło: Bufs.json :: dataList[id=Choice_1030501].desc
   limit: do 120 znaków
   EN: Gain 5 Attack Power Down each turn.
   PL: Co turę zyskuje Spadek Mocy Ataku 5
301. [Status [Choice_1030501] — podsumowanie] 공격 위력 감소 5 얻음
   źródło: Bufs.json :: dataList[id=Choice_1030501].summary
   limit: do 120 znaków
   EN: Gain 5 Attack Power Down
   PL: Zyskuje Spadek Mocy Ataku 5
302. [Status [Choice_1031001] — nazwa] 선택지 효과
   źródło: Bufs.json :: dataList[id=Choice_1031001].name
   kontekst: identyfikator statusu w tekstach: `[Choice_1031001]`
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Status [Choice_1031001] — opis] 매 턴 피해량 감소 3 얻음
   źródło: Bufs.json :: dataList[id=Choice_1031001].desc
   limit: do 120 znaków
   EN: Gain 3 Damage Down each turn.
   PL: Co turę zyskuje Spadek Obrażeń 3
304. [Status [Choice_1031001] — podsumowanie] 피해량 감소 3 얻음
   źródło: Bufs.json :: dataList[id=Choice_1031001].summary
   limit: do 120 znaków
   EN: Gain 3 Damage Down
   PL: Zyskuje Spadek Obrażeń 3
305. [Status [Assemble] — nazwa] 광신
   źródło: Bufs.json :: dataList[id=Assemble].name
   kontekst: identyfikator statusu w tekstach: `[Assemble]`
   limit: do 40 znaków
   EN: Fanatic
   PL: Fanatyzm
306. [Status [Assemble] — opis] 이번 턴 동안 못이 부여된 대상 공격 시 최종 위력 +{0} (합 진행 시에도 적용됨)
   źródło: Bufs.json :: dataList[id=Assemble].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power +{0} against units that have Nails for this turn. (Applies to clashes as well)
   PL: W tej turze przy ataku na cel z Gwoździami moc końcowa +{0} (działa także w starciach)
307. [Status [Assemble] — podsumowanie] 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=Assemble].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Final Power +{0}
   PL: Moc końcowa +{0}
308. [Status [ReinforcedAssemble] — nazwa] 크로머의 휘파람
   źródło: Bufs.json :: dataList[id=ReinforcedAssemble].name
   kontekst: identyfikator statusu w tekstach: `[ReinforcedAssemble]`
   limit: do 40 znaków
   EN: Kromer’s Whistles
   PL: Gwizd Kromer
309. [Status [ReinforcedAssemble] — opis] 쥐는 자께서 함께하시니 두려움 없도다.
   źródło: Bufs.json :: dataList[id=ReinforcedAssemble].desc
   limit: do 120 znaków
   EN: We shall fear not, for the One Who Grips is with us.
   PL: Dzierżąca jest z nami, więc nie lękajcie się.
310. [Status [Greedy] — nazwa] 탐욕
   źródło: Bufs.json :: dataList[id=Greedy].name
   kontekst: identyfikator statusu w tekstach: `[Greedy]`
   limit: do 40 znaków
   EN: Desirous
   PL: Chciwość
311. [Status [Greedy] — opis] 이번 턴 동안 취약 2,  속박  10를 얻음. 스킬 슬롯이 1 증가하며, 스킬 패턴이 변경됨.
   źródło: Bufs.json :: dataList[id=Greedy].desc
   limit: do 120 znaków
   EN: Gain 2 Fragile and 10 Bind this turn. Also, gain a skill slot and change behavior.
   PL: W tej turze zyskuje Podatność 2, Spętanie 10 i 1 slot umiejętności; wzorzec umiejętności się zmienia.
312. [Status [Greedy] — podsumowanie] 취약 2, 속박 10 얻음
   źródło: Bufs.json :: dataList[id=Greedy].summary
   limit: do 120 znaków
   EN: Gain 2 Fragile and 10 Bind
   PL: Zyskuje Podatność 2 i Spętanie 10
313. [Status [Desire] — nazwa] 욕망
   źródło: Bufs.json :: dataList[id=Desire].name
   kontekst: identyfikator statusu w tekstach: `[Desire]`
   limit: do 40 znaków
   EN: Urge
   PL: Pożądanie
314. [Status [Desire] — opis] 턴 종료 시 스택이 5 이상이면 정신력 피해를 30 받고, 다음 턴에 취약 2, 속박 10을 얻은 뒤 버프 소멸.
   źródło: Bufs.json :: dataList[id=Desire].desc
   limit: do 130 znaków
   EN: Turn End: At 5+ Stack, take 30 SP damage, gain 2 Fragile and 10 Bind, and remove this effect.
   PL: Na koniec tury, przy wartości min. 5: 30 obrażeń Poczytalności, na następną turę Podatność 2 i Spętanie 10; efekt znika.
315. [Status [Desire] — podsumowanie] 정신력 피해 -30, 취약 2, 속박 10 얻음
   źródło: Bufs.json :: dataList[id=Desire].summary
   limit: do 120 znaków
   EN: Take 30 SP damage & gain 2 Fragile and 10 Bind
   PL: Obrażenia Poczytalności 30, Podatność 2, Spętanie 10
316. [Status [GreedyReady] — nazwa] 조여드는 욕망
   źródło: Bufs.json :: dataList[id=GreedyReady].name
   kontekst: identyfikator statusu w tekstach: `[GreedyReady]`
   limit: do 40 znaków
   EN: Constricting Desires
   PL: Zaciskające się Pragnienia
317. [Status [GreedyReady] — opis] {0}턴 후에 탐욕 상태가 되는 스킬을 사용함
   źródło: Bufs.json :: dataList[id=GreedyReady].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Use a skill that applies ‘Desirous’ in {0} turn(s).
   PL: Po {0} turach użyje umiejętności, która wprowadza w stan chciwości
318. [Status [Decay] — nazwa] 썩어가는 피부
   źródło: Bufs.json :: dataList[id=Decay].name
   kontekst: identyfikator statusu w tekstach: `[Decay]`
   limit: do 40 znaków
   EN: Rotting Skin
   PL: Gnijąca Skóra
319. [Status [Decay] — opis] 피격 시 공격자에게 독 3 부여
   źródło: Bufs.json :: dataList[id=Decay].desc
   limit: do 120 znaków
   EN: When attacked, inflict 3 Poison on the attacker.
   PL: Po przyjęciu ciosu nakłada na atakującego Truciznę 3
320. [Status [Decay] — podsumowanie] 피격 시 독 3 부여
   źródło: Bufs.json :: dataList[id=Decay].summary
   limit: do 120 znaków
   EN: Inflict 3 Poison on attacker
   PL: Po ciosie nakłada Truciznę 3
321. [Status [Poison] — nazwa] 독
   źródło: Bufs.json :: dataList[id=Poison].name
   kontekst: identyfikator statusu w tekstach: `[Poison]`
   limit: do 40 znaków
   EN: Poison
   PL: Trucizna
322. [Status [Poison] — opis] 턴 종료 시 피해를 {0} 주고, 수치가 반으로 감소
   źródło: Bufs.json :: dataList[id=Poison].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn End: Take {0} fixed damage, then halve the Count.
   PL: Na koniec tury otrzymuje {0} pkt obrażeń, a wartość spada o połowę
323. [Status [Poison] — podsumowanie] 체력 피해 -{0}
   źródło: Bufs.json :: dataList[id=Poison].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} HP damage
   PL: Obrażenia HP: {0}
324. [Status [Cromer_Target] — nazwa] 쥐는 자의 주시
   źródło: Bufs.json :: dataList[id=Cromer_Target].name
   kontekst: identyfikator statusu w tekstach: `[Cromer_Target]`
   limit: do 40 znaków
   EN: Gaze of the One Who Grips
   PL: Spojrzenie Dzierżącej
325. [Status [Cromer_Target] — opis] 이번 턴 동안 흐트러짐 상태가 되고, 크로머에게 받는 피해량 +100%
   źródło: Bufs.json :: dataList[id=Cromer_Target].desc
   limit: do 120 znaków
   EN: Staggered for this turn. Take +100% damage from Kromer.
   PL: W tej turze wpada w stan przełamania, a obrażenia otrzymywane od Kromer +100%
326. [Status [Cromer_Boredom] — nazwa] 고통을 받아들여!
   źródło: Bufs.json :: dataList[id=Cromer_Boredom].name
   kontekst: identyfikator statusu w tekstach: `[Cromer_Boredom]`
   limit: do 40 znaków
   EN: Accept the Pain!
   PL: Przyjmij cierpienie!
327. [Status [Cromer_Boredom] — opis] 받는 피해량, 가하는 피해량 +100%. 수비 스킬 최종 위력 -5.
   źródło: Bufs.json :: dataList[id=Cromer_Boredom].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal and take 100% more damage.\nDefense Skill Final Power -5.
   PL: Otrzymywane i zadawane obrażenia +100%. Moc końcowa umiejętności obronnych -5.
328. [Status [Cromer_Ecstasy] — nazwa] 희열
   źródło: Bufs.json :: dataList[id=Cromer_Ecstasy].name
   kontekst: identyfikator statusu w tekstach: `[Cromer_Ecstasy]`
   limit: do 40 znaków
   EN: Ecstatic
   PL: Ekstaza
329. [Status [Cromer_Ecstasy] — opis] 입 부위의 모든 물리 내성이 취약으로 변경됨.
   źródło: Bufs.json :: dataList[id=Cromer_Ecstasy].desc
   limit: do 120 znaków
   EN: All the Maw’s physical resistances change to ‘Fatal’.
   PL: Wszystkie odporności fizyczne paszczy zmieniają się na Podatność.
330. [Status [Cromer_Ecstasy] — podsumowanie] 부위 물리 내성 취약
   źródło: Bufs.json :: dataList[id=Cromer_Ecstasy].summary
   limit: do 120 znaków
   EN: Weaken part’s phys. resist
   PL: Odporności fizyczne części: Podatność
331. [Status [Cromer_Madness] — nazwa] 순수
   źródło: Bufs.json :: dataList[id=Cromer_Madness].name
   kontekst: identyfikator statusu w tekstach: `[Cromer_Madness]`
   limit: do 40 znaków
   EN: Purity
   PL: Czystość
332. [Status [Cromer_Madness] — opis] 모든 부위가 속박 3, 피해량 증가 3을 얻고, 모든 물리 내성이 취약으로 변경됨.
   źródło: Bufs.json :: dataList[id=Cromer_Madness].desc
   limit: do 120 znaków
   EN: All parts gain 3 Bind and 3 Damage Up, and their phys. resistances change to ‘Fatal’.
   PL: Wszystkie części zyskują Spętanie 3 i Wzrost Obrażeń 3, a wszystkie ich odporności fizyczne zmieniają się na Podatność.
333. [Status [Hardening] — nazwa] 경화
   źródło: Bufs.json :: dataList[id=Hardening].name
   kontekst: identyfikator statusu w tekstach: `[Hardening]`
   limit: do 40 znaków
   EN: Hardening
   PL: Stwardnienie
334. [Status [Hardening] — opis] 턴 시작 시 수치가 3 이상이면, 팔이 완전한 상태로 변경됨.
   źródło: Bufs.json :: dataList[id=Hardening].desc
   limit: do 120 znaków
   EN: Turn Start: At 3+ Count, the Arms change into a “perfect” state.
   PL: Jeśli na początku tury wartość wynosi co najmniej 3, ramię przechodzi w pełny stan.
335. [Status [Perfected] — nazwa] 완전한 껍데기
   źródło: Bufs.json :: dataList[id=Perfected].name
   kontekst: identyfikator statusu w tekstach: `[Perfected]`
   limit: do 40 znaków
   EN: Perfect Shell
   PL: Doskonała Skorupa
336. [Status [Perfected] — opis] 매 턴마다 팔이 공격 위력 증가 2를 얻음. 팔의 체력이 50% 미만이 되면 해제됨.
   źródło: Bufs.json :: dataList[id=Perfected].desc
   limit: do 120 znaków
   EN: Turn Start: The Arms gain 2 Attack Power Up. Removed when the Arms’ HP falls below 50%
   PL: Co turę ramię zyskuje Wzrost Mocy Ataku 2. Znika, gdy HP ramienia spadnie poniżej 50%.
337. [Status [Perfected] — podsumowanie] 공격 위력 증가 2 얻음
   źródło: Bufs.json :: dataList[id=Perfected].summary
   limit: do 120 znaków
   EN: Gain 2 Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku 2
338. [Status [Enrage] — nazwa] 광란
   źródło: Bufs.json :: dataList[id=Enrage].name
   kontekst: identyfikator statusu w tekstach: `[Enrage]`
   limit: do 40 znaków
   EN: Frenzy
   PL: Furia
339. [Status [Enrage] — opis] 이번 턴동안 공격 위력 증가 3, 취약 3을 얻고, 스킬 패턴이 변경됨. 피격 시 본능을 얻지 않음.
   źródło: Bufs.json :: dataList[id=Enrage].desc
   limit: do 140 znaków
   EN: Gain 3 Attack Power Up and 3 Fragile this turn, and change behavior. Does not gain Instincts when attacked.
   PL: W tej turze zyskuje Wzrost Mocy Ataku 3 i Podatność 3 oraz zmienia wzorzec umiejętności. Po otrzymaniu trafienia nie zyskuje Instynktu.
340. [Status [Enrage] — podsumowanie] 공격 위력 증가 3, 취약 3 얻음
   źródło: Bufs.json :: dataList[id=Enrage].summary
   limit: do 120 znaków
   EN: Gain 3 Attack Power Up & 3 Fragile
   PL: Zyskuje Wzrost Mocy Ataku 3 i Podatność 3
341. [Status [Aggressive] — nazwa] 본능
   źródło: Bufs.json :: dataList[id=Aggressive].name
   kontekst: identyfikator statusu w tekstach: `[Aggressive]`
   limit: do 40 znaków
   EN: Instincts
   PL: Instynkt
342. [Status [Aggressive] — opis] 턴 종료 시 수치가 4 이상이면 상태가 공격적으로 변경됨.
   źródło: Bufs.json :: dataList[id=Aggressive].desc
   limit: do 120 znaków
   EN: Turn End: At 4+ Stack, change to an “aggressive” state.
   PL: Na koniec tury, jeśli wartość wynosi co najmniej 4, jednostka przechodzi w stan agresji.
343. [Status [Whistle_Courage] — nazwa] 공포를 이기는 용기
   źródło: Bufs.json :: dataList[id=Whistle_Courage].name
   kontekst: identyfikator statusu w tekstach: `[Whistle_Courage]`
   limit: do 40 znaków
   EN: Courage to Triumph Fear
   PL: Odwaga Silniejsza od Strachu
344. [Status [Whistle_Courage] — opis] 매 턴마다 공격 위력 증가 1, 보호 2를 얻음
   źródło: Bufs.json :: dataList[id=Whistle_Courage].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Attack Power Up and 2 Protection.
   PL: Co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 2
345. [Status [Whistle_Courage] — podsumowanie] 공격 위력 증가 1, 보호 2 얻음
   źródło: Bufs.json :: dataList[id=Whistle_Courage].summary
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up & 2 Protection
   PL: Zyskuje Wzrost Mocy Ataku 1, Ochronę 2
346. [Status [Whistle_Fear] — nazwa] 휘파람의 공포
   źródło: Bufs.json :: dataList[id=Whistle_Fear].name
   kontekst: identyfikator statusu w tekstach: `[Whistle_Fear]`
   limit: do 40 znaków
   EN: Fearsome Whistles
   PL: Groza Gwizdania
347. [Status [Whistle_Fear] — opis] 매 턴마다 속박 1, 마비 1을 얻음
   źródło: Bufs.json :: dataList[id=Whistle_Fear].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Bind and 1 Paralyze.
   PL: Co turę zyskuje Spętanie 1, Paraliż 1
348. [Status [Whistle_Fear] — podsumowanie] 속박 1, 마비 1 얻음
   źródło: Bufs.json :: dataList[id=Whistle_Fear].summary
   limit: do 120 znaków
   EN: Gain 1 Bind & 1 Paralyze
   PL: Zyskuje Spętanie 1, Paraliż 1
349. [Status [SlashTakeDamageDown] — nazwa] 참격 보호
   źródło: Bufs.json :: dataList[id=SlashTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[SlashTakeDamageDown]`
   limit: do 40 znaków
   EN: Slash Protection
   PL: Ochrona przed Cięciem
350. [Status [SlashTakeDamageDown] — opis] 이번 턴 동안 참격 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=SlashTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Slash skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Cięcie -{0}0% (maks. 100%)
351. [Status [SlashTakeDamageDown] — podsumowanie] 참격 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=SlashTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Cięcie -{0}0%
352. [Status [PenetrateTakeDamageDown] — nazwa] 관통 보호
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateTakeDamageDown]`
   limit: do 40 znaków
   EN: Pierce Protection
   PL: Ochrona przed Przebiciem
353. [Status [PenetrateTakeDamageDown] — opis] 이번 턴 동안 관통 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Pierce skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Przebicie -{0}0% (maks. 100%)
354. [Status [PenetrateTakeDamageDown] — podsumowanie] 관통 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pierce damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Przebicie -{0}0%
355. [Status [HitTakeDamageDown] — nazwa] 타격 보호
   źródło: Bufs.json :: dataList[id=HitTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[HitTakeDamageDown]`
   limit: do 40 znaków
   EN: Blunt Protection
   PL: Ochrona przed Uderzeniem
356. [Status [HitTakeDamageDown] — opis] 이번 턴 동안 타격 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=HitTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Blunt skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Uderzenie -{0}0% (maks. 100%)
357. [Status [HitTakeDamageDown] — podsumowanie] 타격 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=HitTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Uderzenie -{0}0%
358. [Status [CrimsonTakeDamageDown] — nazwa] 분노 보호
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonTakeDamageDown]`
   limit: do 40 znaków
   EN: Wrath Protection
   PL: Ochrona przed Gniewem
359. [Status [CrimsonTakeDamageDown] — opis] 이번 턴 동안 분노 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Wrath skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Gniew -{0}0% (maks. 100%)
360. [Status [CrimsonTakeDamageDown] — podsumowanie] 분노 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Gniew -{0}0%
361. [Status [ScarletTakeDamageDown] — nazwa] 색욕 보호
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[ScarletTakeDamageDown]`
   limit: do 40 znaków
   EN: Lust Protection
   PL: Ochrona przed Żądzą
362. [Status [ScarletTakeDamageDown] — opis] 이번 턴 동안 색욕 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Lust skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Żądza -{0}0% (maks. 100%)
363. [Status [ScarletTakeDamageDown] — podsumowanie] 색욕 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lust damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Żądza -{0}0%
364. [Status [AmberTakeDamageDown] — nazwa] 나태 보호
   źródło: Bufs.json :: dataList[id=AmberTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[AmberTakeDamageDown]`
   limit: do 40 znaków
   EN: Sloth Protection
   PL: Ochrona przed Lenistwem
365. [Status [AmberTakeDamageDown] — opis] 이번 턴 동안 나태 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AmberTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Sloth skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Lenistwo -{0}0% (maks. 100%)
366. [Status [AmberTakeDamageDown] — podsumowanie] 나태 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AmberTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Lenistwo -{0}0%
367. [Status [ShamrockTakeDamageDown] — nazwa] 탐식 보호
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockTakeDamageDown]`
   limit: do 40 znaków
   EN: Gluttony Protection
   PL: Ochrona przed Obżarstwem
368. [Status [ShamrockTakeDamageDown] — opis] 이번 턴 동안 탐식 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Gluttony skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Obżarstwo -{0}0% (maks. 100%)
369. [Status [ShamrockTakeDamageDown] — podsumowanie] 탐식 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gluttony damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Obżarstwo -{0}0%
370. [Status [AzureTakeDamageDown] — nazwa] 우울 보호
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[AzureTakeDamageDown]`
   limit: do 40 znaków
   EN: Gloom Protection
   PL: Ochrona przed Przygnębieniem
371. [Status [AzureTakeDamageDown] — opis] 이번 턴 동안 우울 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Gloom skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Przygnębienie -{0}0% (maks. 100%)
372. [Status [AzureTakeDamageDown] — podsumowanie] 우울 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=AzureTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gloom damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Przygnębienie -{0}0%
373. [Status [IndigoTakeDamageDown] — nazwa] 오만 보호
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[IndigoTakeDamageDown]`
   limit: do 40 znaków
   EN: Pride Protection
   PL: Ochrona przed Pychą
374. [Status [IndigoTakeDamageDown] — opis] 이번 턴 동안 오만 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Pride skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Pycha -{0}0% (maks. 100%)
375. [Status [IndigoTakeDamageDown] — podsumowanie] 오만 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pride damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Pycha -{0}0%
376. [Status [VioletTakeDamageDown] — nazwa] 질투 보호
   źródło: Bufs.json :: dataList[id=VioletTakeDamageDown].name
   kontekst: identyfikator statusu w tekstach: `[VioletTakeDamageDown]`
   limit: do 40 znaków
   EN: Envy Protection
   PL: Ochrona przed Zazdrością
377. [Status [VioletTakeDamageDown] — opis] 이번 턴 동안 질투 속성 스킬로 받는 피해량 -{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=VioletTakeDamageDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0}0% damage from Envy skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Zazdrość -{0}0% (maks. 100%)
378. [Status [VioletTakeDamageDown] — podsumowanie] 질투 속성 스킬로 받는 피해량 -{0}0%
   źródło: Bufs.json :: dataList[id=VioletTakeDamageDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy damage taken -{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Zazdrość -{0}0%
379. [Status [SlashTakeDamageUp] — nazwa] 참격 취약
   źródło: Bufs.json :: dataList[id=SlashTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[SlashTakeDamageUp]`
   limit: do 40 znaków
   EN: Slash Fragility
   PL: Podatność na Cięcie
380. [Status [SlashTakeDamageUp] — opis] 이번 턴 동안 참격 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=SlashTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Slash skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Cięcie +{0}0% (maks. 100%)
381. [Status [SlashTakeDamageUp] — podsumowanie] 참격 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=SlashTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Cięcie +{0}0%
382. [Status [PenetrateTakeDamageUp] — nazwa] 관통 취약
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[PenetrateTakeDamageUp]`
   limit: do 40 znaków
   EN: Pierce Fragility
   PL: Podatność na Przebicie
383. [Status [PenetrateTakeDamageUp] — opis] 이번 턴 동안 관통 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Pierce skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Przebicie +{0}0% (maks. 100%)
384. [Status [PenetrateTakeDamageUp] — podsumowanie] 관통 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=PenetrateTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pierce damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Przebicie +{0}0%
385. [Status [HitTakeDamageUp] — nazwa] 타격 취약
   źródło: Bufs.json :: dataList[id=HitTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[HitTakeDamageUp]`
   limit: do 40 znaków
   EN: Blunt Fragility
   PL: Podatność na Uderzenie
386. [Status [HitTakeDamageUp] — opis] 이번 턴 동안 타격 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=HitTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Blunt skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Uderzenie +{0}0% (maks. 100%)
387. [Status [HitTakeDamageUp] — podsumowanie] 타격 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=HitTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Uderzenie +{0}0%
388. [Status [CrimsonTakeDamageUp] — nazwa] 분노 취약
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonTakeDamageUp]`
   limit: do 40 znaków
   EN: Wrath Fragility
   PL: Podatność na Gniew
389. [Status [CrimsonTakeDamageUp] — opis] 이번 턴 동안 분노 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Wrath skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Gniew +{0}0% (maks. 100%)
390. [Status [CrimsonTakeDamageUp] — podsumowanie] 분노 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=CrimsonTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Gniew +{0}0%
391. [Status [ScarletTakeDamageUp] — nazwa] 색욕 취약
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[ScarletTakeDamageUp]`
   limit: do 40 znaków
   EN: Lust Fragility
   PL: Podatność na Żądzę
392. [Status [ScarletTakeDamageUp] — opis] 이번 턴 동안 색욕 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Lust skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Żądza +{0}0% (maks. 100%)
393. [Status [ScarletTakeDamageUp] — podsumowanie] 색욕 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=ScarletTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lust damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Żądza +{0}0%
394. [Status [AmberTakeDamageUp] — nazwa] 나태 취약
   źródło: Bufs.json :: dataList[id=AmberTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[AmberTakeDamageUp]`
   limit: do 40 znaków
   EN: Sloth Fragility
   PL: Podatność na Lenistwo
395. [Status [AmberTakeDamageUp] — opis] 이번 턴 동안 나태 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AmberTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Sloth skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Lenistwo +{0}0% (maks. 100%)
396. [Status [AmberTakeDamageUp] — podsumowanie] 나태 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AmberTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Lenistwo +{0}0%
397. [Status [ShamrockTakeDamageUp] — nazwa] 탐식 취약
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[ShamrockTakeDamageUp]`
   limit: do 40 znaków
   EN: Gluttony Fragility
   PL: Podatność na Obżarstwo
398. [Status [ShamrockTakeDamageUp] — opis] 이번 턴 동안 탐식 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Gluttony skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Obżarstwo +{0}0% (maks. 100%)
399. [Status [ShamrockTakeDamageUp] — podsumowanie] 탐식 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=ShamrockTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gluttony damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Obżarstwo +{0}0%
400. [Status [AzureTakeDamageUp] — nazwa] 우울 취약
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[AzureTakeDamageUp]`
   limit: do 40 znaków
   EN: Gloom Fragility
   PL: Podatność na Przygnębienie
401. [Status [AzureTakeDamageUp] — opis] 이번 턴 동안 우울 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Gloom skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Przygnębienie +{0}0% (maks. 100%)
402. [Status [AzureTakeDamageUp] — podsumowanie] 우울 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=AzureTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gloom damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Przygnębienie +{0}0%
403. [Status [IndigoTakeDamageUp] — nazwa] 오만 취약
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[IndigoTakeDamageUp]`
   limit: do 40 znaków
   EN: Pride Fragility
   PL: Podatność na Pychę
404. [Status [IndigoTakeDamageUp] — opis] 이번 턴 동안 오만 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Pride skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Pycha +{0}0% (maks. 100%)
405. [Status [IndigoTakeDamageUp] — podsumowanie] 오만 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=IndigoTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Pride damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Pycha +{0}0%
406. [Status [VioletTakeDamageUp] — nazwa] 질투 취약
   źródło: Bufs.json :: dataList[id=VioletTakeDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[VioletTakeDamageUp]`
   limit: do 40 znaków
   EN: Envy Fragility
   PL: Podatność na Zazdrość
407. [Status [VioletTakeDamageUp] — opis] 이번 턴 동안 질투 속성 스킬로 받는 피해량 +{0}0% (최대 10)
   źródło: Bufs.json :: dataList[id=VioletTakeDamageUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}0% damage from Envy skills this turn. (Max 100%)
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Zazdrość +{0}0% (maks. 100%)
408. [Status [VioletTakeDamageUp] — podsumowanie] 질투 속성 스킬로 받는 피해량 +{0}0%
   źródło: Bufs.json :: dataList[id=VioletTakeDamageUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy damage taken +{0}0%
   PL: Obrażenia otrzymywane od umiejętności typu Zazdrość +{0}0%
409. [Status [LittleCourage] — nazwa] 어느 표지
   źródło: Bufs.json :: dataList[id=LittleCourage].name
   kontekst: identyfikator statusu w tekstach: `[LittleCourage]`
   limit: do 40 znaków
   EN: A Sign
   PL: Pewien Znak
410. [Status [LittleCourage] — opis] 크로머에 맞서고자 하는 싱클레어의 마음. 획이 3번 그어지면...
   źródło: Bufs.json :: dataList[id=LittleCourage].desc
   limit: do 120 znaków
   EN: Sinclair’s determination to stand up to Kromer. Once three strokes have been drawn…
   PL: Serce Sinclaira, które chce stawić czoła Kromer. Gdy kreska zostanie pociągnięta 3 razy…
411. [Status [LittleCourage] — podsumowanie] 싱클레어의 마음
   źródło: Bufs.json :: dataList[id=LittleCourage].summary
   limit: do 120 znaków
   EN: Sinclair’s Will
   PL: Serce Sinclaira
412. [Status [NailPersonality] — nazwa] 못
   źródło: Bufs.json :: dataList[id=NailPersonality].name
   kontekst: identyfikator statusu w tekstach: `[NailPersonality]`
   limit: do 40 znaków
   EN: Nails
   PL: Gwoździe
413. [Status [NailPersonality] — opis] 특수 출혈\n턴 시작 시 출혈 1을 얻고, 출혈 횟수가 {0} 증가. 턴 종료 시 수치가 절반으로 감소 (소수점 버림)
   źródło: Bufs.json :: dataList[id=NailPersonality].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Unique Bleed\nTurn Start: Gain 1 Bleed and increase the Bleed Count by {0}.\nTurn End: Halve this effect’s Count. (Rounded down)
   PL: Specjalne Krwawienie\nNa początku tury otrzymuje Krwawienie 1, a licznik Krwawienia rośnie o {0}. Na koniec tury wartość spada o połowę (z zaokrągleniem w dół)
414. [Status [NailPersonality] — podsumowanie] 출혈 1 얻음. 출혈 횟수 {0} 증가
   źródło: Bufs.json :: dataList[id=NailPersonality].summary
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Status [AssemblePersonality] — nazwa] 광신
   źródło: Bufs.json :: dataList[id=AssemblePersonality].name
   kontekst: identyfikator statusu w tekstach: `[AssemblePersonality]`
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Status [AssemblePersonality] — opis] 이번 턴 동안 못이 있는 대상 공격 시 최종 위력 +{0} (합 진행 시에도 적용됨)
   źródło: Bufs.json :: dataList[id=AssemblePersonality].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power +{0} against units that have Nails for this turn. (Applies to clashes as well)
   PL: W tej turze przy ataku na cel z Gwoździami moc końcowa +{0} (działa także w starciach)
417. [Status [AssemblePersonality] — podsumowanie] 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=AssemblePersonality].summary
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Status [MarkOfHeresy] — nazwa] 주시
   źródło: Bufs.json :: dataList[id=MarkOfHeresy].name
   kontekst: identyfikator statusu w tekstach: `[MarkOfHeresy]`
   limit: do 40 znaków
   EN: Gaze
   PL: Baczne Spojrzenie
419. [Status [MarkOfHeresy] — opis] 이번 턴동안 관통, 타격 속성 스킬로 받는 피해 +20%. 표적이 찍힌 적 처치 시 처치한 아군의 정신력 10 회복되며, 해당 아군이 N사 광신도면 다음 턴에 광신 1을 얻음
   źródło: Bufs.json :: dataList[id=MarkOfHeresy].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take +20% damage from Pierce and Blunt skills this turn.\nThe ally that defeats the marked unit heals 10 SP; if the ally is an 'N Corp. Fanatic', also apply 1 Fanatic next turn.
   PL: W tej turze obrażenia otrzymywane od umiejętności typu Przebicie i Uderzenie +20%. Sojusznik, który zabije oznaczonego wroga, odzyskuje 10 pkt Poczytalności; jeśli to Fanatyk N Corp., na następną turę zyskuje Fanatyzm 1
420. [Status [MarkOfHeresy] — podsumowanie] 관통, 타격 속성 스킬로 받는 피해 +20%
   źródło: Bufs.json :: dataList[id=MarkOfHeresy].summary
   limit: do 120 znaków
   EN: Pierce & Blunt damage taken +20%
   PL: Obrażenia otrzymywane od umiejętności typu Przebicie i Uderzenie +20%
421. [Status [HitResultUp] — nazwa] 타격 위력 증가
   źródło: Bufs.json :: dataList[id=HitResultUp].name
   kontekst: identyfikator statusu w tekstach: `[HitResultUp]`
   limit: do 40 znaków
   EN: Blunt Power Up
   PL: Wzrost Mocy Uderzenia
422. [Status [HitResultUp] — opis] 이번 턴 동안 타격 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=HitResultUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności typu Uderzenie +{0}
423. [Status [HitResultUp] — podsumowanie] 타격 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=HitResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Blunt Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Uderzenie +{0}
424. [Status [WeaknessAnalysis] — nazwa] 약점 분석
   źródło: Bufs.json :: dataList[id=WeaknessAnalysis].name
   kontekst: identyfikator statusu w tekstach: `[WeaknessAnalysis]`
   limit: do 40 znaków
   EN: Weakness Analyzed
   PL: Analiza Słabości
425. [Status [WeaknessAnalysis] — opis] 이번 턴 동안 공격 유형 내성에서 '견딤', '보통' 내성 중 무작위 하나를 선택하여 약화[+0.2]시킴
   źródło: Bufs.json :: dataList[id=WeaknessAnalysis].desc
   limit: do 140 znaków
   EN: A random “Endure” or “Normal” attack type resistance is weakened [+0.2 to damage multiplier] for this turn.
   PL: W tej turze osłabia [+0,2] losową odporność na typ ataku spośród ‘Wytrzymałość’ i ‘Norma’
426. [Status [WeaknessAnalysis] — podsumowanie] '견딤', '보통' 내성 중 1개 약화[+0.2]
   źródło: Bufs.json :: dataList[id=WeaknessAnalysis].summary
   limit: do 120 znaków
   EN: Weaken [+0.2 dmg multi] an “Endured” or “Normal” resistance
   PL: Osłabia jedną odporność: ‘Wytrzymałość’ lub ‘Norma’ [+0,2]
427. [Status [Cycle] — nazwa] 업보
   źródło: Bufs.json :: dataList[id=Cycle].name
   kontekst: identyfikator statusu w tekstach: `[Cycle]`
   limit: do 40 znaków
   EN: Karma
   PL: Karma
428. [Status [Cycle] — opis] 받는 피해량 +{0}%. 턴 종료 시 수치가 108이 되면 사망한다.
   źródło: Bufs.json :: dataList[id=Cycle].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0}% damage. Turn End: Die at 108+ Count.
   PL: Otrzymywane obrażenia +{0}%. Gdy na koniec tury wartość osiągnie 108, jednostka umiera.
429. [Status [Cycle] — podsumowanie] 나는 비워내느니 전용 패시브
   źródło: Bufs.json :: dataList[id=Cycle].summary
   limit: do 120 znaków
   EN: My Form Empties’ Passive
   PL: Pasywka Mojej Postaci Się Opróżnia
430. [Status [Duress] — nazwa] 구속
   źródło: Bufs.json :: dataList[id=Duress].name
   kontekst: identyfikator statusu w tekstach: `[Duress]`
   limit: do 40 znaków
   EN: Captivity
   PL: Niewola
431. [Status [Duress] — opis] 3턴간 흐트러짐 상태가 되고 퇴각 관련 기능이 작동하지 않음\nkqe-1j-23이 흐트러짐 상태인 경우 해제됨
   źródło: Bufs.json :: dataList[id=Duress].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Become Staggered for 3 turns; disable any Retreat-related abilities\nRemove this effect when kqe-1j-23 becomes Staggered
   PL: Na 3 tury wpada w stan przełamania, a funkcje związane z odwrotem nie działają\nEfekt znika, gdy kqe-1j-23 wpadnie w stan przełamania
432. [Status [Duress] — podsumowanie] kqe 전용 패시브
   źródło: Bufs.json :: dataList[id=Duress].summary
   limit: do 120 znaków
   EN: Kqe’s Passive
   PL: Pasywka kqe
433. [Status [VioletResultUp] — nazwa] 질투 위력 증가
   źródło: Bufs.json :: dataList[id=VioletResultUp].name
   kontekst: identyfikator statusu w tekstach: `[VioletResultUp]`
   limit: do 40 znaków
   EN: Envy Power Up
   PL: Wzrost Mocy Zazdrości
434. [Status [VioletResultUp] — opis] 이번 턴 동안 질투 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=VioletResultUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności typu Zazdrość +{0}
435. [Status [VioletResultUp] — podsumowanie] 질투 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=VioletResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Envy Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Zazdrość +{0}
436. [Status [CyclingKarma] — nazwa] 순환하는 업보
   źródło: Bufs.json :: dataList[id=CyclingKarma].name
   kontekst: identyfikator statusu w tekstach: `[CyclingKarma]`
   limit: do 40 znaków
   EN: Cyclical Karma
   PL: Krążąca Karma
437. [Status [CyclingKarma] — opis] 모든 캐릭터가 공격 적중 시마다 업보를 공격 대상에게 옮긴다. 아군이 살아있는동안에는 나는 비워내느니에게는 업보가 옮겨지지 않는다.
   źródło: Bufs.json :: dataList[id=CyclingKarma].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All units transfer their Karma to their targets after a successful attack.\nKarma is not transferred to My Form Empties as long as its allies are alive.
   PL: Każda postać przy każdym trafieniu przenosi swoją karmę na cel ataku. Dopóki żyją sojusznicy Mojej Postaci Się Opróżnia, karma nie przechodzi na nią.
438. [Status [CyclingKarma] — podsumowanie] 공격 적중 시 업보 이동
   źródło: Bufs.json :: dataList[id=CyclingKarma].summary
   limit: do 120 znaków
   EN: Karma transfers on hit
   PL: Przeniesienie karmy przy trafieniu
439. [Status [TakeHpHealReduce] — nazwa] 체력 회복 감소
   źródło: Bufs.json :: dataList[id=TakeHpHealReduce].name
   kontekst: identyfikator statusu w tekstach: `[TakeHpHealReduce]`
   limit: do 40 znaków
   EN: HP Healing Down
   PL: Osłabienie Leczenia HP
440. [Status [TakeHpHealReduce] — opis] 이번 턴 동안 패시브, 스킬, 코인의 효과로 회복하는 체력 -{0}0% (최대 5)
   źródło: Bufs.json :: dataList[id=TakeHpHealReduce].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Heal -{0}0% HP from Passives, Skills, and Coin effects this turn. (Max 5)
   PL: W tej turze leczenie HP z efektów pasywek, umiejętności i monet -{0}0% (maks. 50%)
441. [Status [TakeHpHealReduce] — podsumowanie] 체력 회복량 -{0}0%
   źródło: Bufs.json :: dataList[id=TakeHpHealReduce].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: HP Healing -{0}0%
   PL: Leczenie HP -{0}0%
442. [Status [AttackLevelAdder] — nazwa] 공격 레벨+
   źródło: Bufs.json :: dataList[id=AttackLevelAdder].name
   kontekst: identyfikator statusu w tekstach: `[AttackLevelAdder]`
   limit: do 40 znaków
   EN: Offense Level+
   PL: Poziom Ataku+
443. [Status [AttackLevelAdder] — opis] 이번 턴 동안 공격 레벨 +{0}
   źródło: Bufs.json :: dataList[id=AttackLevelAdder].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Status [AttackLevelAdder] — podsumowanie] 공격 레벨 +{0}
   źródło: Bufs.json :: dataList[id=AttackLevelAdder].summary
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Status [Thirst] — nazwa] 갈증
   źródło: Bufs.json :: dataList[id=Thirst].name
   kontekst: identyfikator statusu w tekstach: `[Thirst]`
   limit: do 40 znaków
   EN: Appetite
   PL: Pragnienie
446. [Status [Thirst] — opis] 즉흥 조리 패시브의 회복량 +{0}0%. 패시브 발동 시 전부 소모.
   źródło: Bufs.json :: dataList[id=Thirst].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: +{0}0% healing from [Rustle Up].\nSpent when the Passive activates.
   PL: Leczenie z pasywki [Improwizacja w kuchni] +{0}0%. Zużywane w całości po aktywacji pasywki.
447. [Status [Thirst] — podsumowanie] 즉흥 조리의 회복량 +{0}0%
   źródło: Bufs.json :: dataList[id=Thirst].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: [Rustle Up] healing +{0}0% HP
   PL: Leczenie z [Improwizacja w kuchni] +{0}0%
448. [Status [GainSinStockAdder] — nazwa] E.G.O 자원 획득량 +
   źródło: Bufs.json :: dataList[id=GainSinStockAdder].name
   kontekst: identyfikator statusu w tekstach: `[GainSinStockAdder]`
   limit: do 40 znaków
   EN: E.G.O Resource Amp
   PL: Przyrost Zasobów E.G.O +
449. [Status [GainSinStockAdder] — opis] 이번 턴 동안 스킬 사용 시 획득하는 E.G.O 자원 수 +{0}
   źródło: Bufs.json :: dataList[id=GainSinStockAdder].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain +{0} E.G.O resources from using skills this turn.
   PL: W tej turze zasoby E.G.O zdobywane przy użyciu umiejętności +{0}
450. [Status [GainSinStockAdder] — podsumowanie] 획득 E.G.O 자원 수 +{0}
   źródło: Bufs.json :: dataList[id=GainSinStockAdder].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0} E.G.O resource gain
   PL: Zdobywane zasoby E.G.O +{0}
451. [Status [Weak_Chicken] — nazwa] 닭들의 종말 요리
   źródło: Bufs.json :: dataList[id=Weak_Chicken].name
   kontekst: identyfikator statusu w tekstach: `[Weak_Chicken]`
   limit: do 40 znaków
   EN: Poultry Apocalypse
   PL: Danie Kurzej Zagłady
452. [Status [Weak_Chicken] — opis] 수감자들의 요리가 만들어낸 반응. 체력이 최대 체력의 40%만큼 감소
   źródło: Bufs.json :: dataList[id=Weak_Chicken].desc
   limit: do 120 znaków
   EN: The reaction wrought by the Sinners’ cooking. Loses HP by 40% of Max HP.
   PL: Reakcja wywołana potrawą Grzeszników. HP maleje o 40% maks. HP
453. [Status [Weak_Chicken] — podsumowanie] 체력 -40%
   źródło: Bufs.json :: dataList[id=Weak_Chicken].summary
   limit: do 120 znaków
   EN: HP -40%
   PL: HP -40%
454. [Status [Strong_Chicken] — nazwa] 표현되지 않은 분노
   źródło: Bufs.json :: dataList[id=Strong_Chicken].name
   kontekst: identyfikator statusu w tekstach: `[Strong_Chicken]`
   limit: do 40 znaków
   EN: Unvented Anger
   PL: Niewyrażony Gniew
455. [Status [Strong_Chicken] — opis] 매 턴마다 공격 위력 증가 1 얻음.
   źródło: Bufs.json :: dataList[id=Strong_Chicken].desc
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up every turn.
   PL: Co turę zyskuje Wzrost Mocy Ataku 1.
456. [Status [Strong_Chicken] — podsumowanie] 공격 위력 증가 1 얻음.
   źródło: Bufs.json :: dataList[id=Strong_Chicken].summary
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku 1.
457. [Status [DimensionRift] — nazwa] 차원 균열
   źródło: Bufs.json :: dataList[id=DimensionRift].name
   kontekst: identyfikator statusu w tekstach: `[DimensionRift]`
   limit: do 40 znaków
   EN: Dimensional Rift
   PL: Pęknięcie Wymiaru
458. [Status [DimensionRift] — opis] 이번 턴 종료 시 파열 횟수가 {0} 증가
   źródło: Bufs.json :: dataList[id=DimensionRift].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn End: Gain +{0} Rupture Count
   PL: Na koniec tej tury licznik Rozerwania +{0}
459. [Status [DimensionRift] — podsumowanie] 파열 횟수 증가
   źródło: Bufs.json :: dataList[id=DimensionRift].summary
   limit: do 120 znaków
   EN: Increase Rupture Count
   PL: Wzrost licznika Rozerwania
460. [Status [Scared] — nazwa] 두려움
   źródło: Bufs.json :: dataList[id=Scared].name
   kontekst: identyfikator statusu w tekstach: `[Scared]`
   limit: do 40 znaków
   EN: Fear
   PL: Strach
461. [Status [Scared] — opis] 정신력이 -20이하일 때, 턴 종료 시 다음 턴에 보호 1 얻음.
   źródło: Bufs.json :: dataList[id=Scared].desc
   limit: do 120 znaków
   EN: Turn End: At -20 SP or lower, gain 1 Protection next turn.
   PL: Na koniec tury, jeśli Poczytalność wynosi -20 lub mniej, zyskuje Ochronę 1 na następną turę.
462. [Status [Scared] — podsumowanie] 정신력이 -20이하일 때, 턴 종료 시 다음 턴에 보호 1 얻음.
   źródło: Bufs.json :: dataList[id=Scared].summary
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Status [Stressed] — nazwa] 스트레스
   źródło: Bufs.json :: dataList[id=Stressed].name
   kontekst: identyfikator statusu w tekstach: `[Stressed]`
   limit: do 40 znaków
   EN: Stressed
   PL: Stres
464. [Status [Stressed] — opis] 정신력이 -25이하일 때, 턴 종료 시 다음 턴에 수비 위력 증가 1 얻음.
   źródło: Bufs.json :: dataList[id=Stressed].desc
   limit: do 120 znaków
   EN: Turn End: At -25 SP or lower, gain 1 Defense Power Up next turn
   PL: Na koniec tury, jeśli Poczytalność wynosi -25 lub mniej, zyskuje Wzrost Mocy Obrony 1 na następną turę.
465. [Status [Stressed] — podsumowanie] 정신력이 -25이하일 때, 턴 종료 시 다음 턴에 수비 위력 증가 1 얻음.
   źródło: Bufs.json :: dataList[id=Stressed].summary
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Status [Nervous] — nazwa] 초조함
   źródło: Bufs.json :: dataList[id=Nervous].name
   kontekst: identyfikator statusu w tekstach: `[Nervous]`
   limit: do 40 znaków
   EN: Nervous
   PL: Niepokój
467. [Status [Nervous] — opis] 정신력이 -15이하일 때, 턴 종료 시 다음 턴에 방어 레벨 증가 5 얻음.
   źródło: Bufs.json :: dataList[id=Nervous].desc
   limit: do 120 znaków
   EN: Turn End: At -15 SP or lower, gain 5 Defense Level Up next turn
   PL: Na koniec tury, jeśli Poczytalność wynosi -15 lub mniej, zyskuje Wzrost Poziomu Obrony 5 na następną turę.
468. [Status [Nervous] — podsumowanie] 정신력이 -15이하일 때, 턴 종료 시 다음 턴에 방어 레벨 증가 5 얻음.
   źródło: Bufs.json :: dataList[id=Nervous].summary
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Status [ShardOfUmbrella] — nazwa] 우산 파편
   źródło: Bufs.json :: dataList[id=ShardOfUmbrella].name
   kontekst: identyfikator statusu w tekstach: `[ShardOfUmbrella]`
   limit: do 40 znaków
   EN: Umbrella Splinters
   PL: Odłamki Parasola
470. [Status [ShardOfUmbrella] — opis] 턴 종료 시 {0}X5만큼 파열 얻음
   źródło: Bufs.json :: dataList[id=ShardOfUmbrella].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn End: Gain {0} x 5 Rupture
   PL: Na koniec tury zyskuje Rozerwanie równe {0}X5
471. [Status [ShardOfUmbrella] — podsumowanie] 턴 종료 시 {0}X5만큼 파열 얻음
   źródło: Bufs.json :: dataList[id=ShardOfUmbrella].summary
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Status [WrappedCurseTag] — nazwa] 얽혀온 저주 부적
   źródło: Bufs.json :: dataList[id=WrappedCurseTag].name
   kontekst: identyfikator statusu w tekstach: `[WrappedCurseTag]`
   limit: do 40 znaków
   EN: Entangled Curse Talisman
   PL: Wplątany Talizman Klątwy
473. [Status [WrappedCurseTag] — opis] 가하는 피해량 +{0}%\n9이상이라면, 턴 시작 시 공격 위력 감소 2 얻음
   źródło: Bufs.json :: dataList[id=WrappedCurseTag].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Deal +{0}% damage\nAt 9+ Stack, gain 2 Attack Power Down at turn start
   PL: Zadawane obrażenia +{0}%\nPrzy 9 lub więcej na początku tury zyskuje Spadek Mocy Ataku 2
474. [Status [WrappedCurseTag] — podsumowanie] 가하는 피해량 +{0}%, 9이상이라면, 턴 시작 시 공격 위력 감소 2 얻음
   źródło: Bufs.json :: dataList[id=WrappedCurseTag].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}% damage; at 9+ Stack, gain 2 Attack Power Down at turn start
   PL: Zadawane obrażenia +{0}%, przy 9+ na początku tury zyskuje Spadek Mocy Ataku 2
475. [Status [ReattachedCurseTag] — nazwa] 다시 붙여진 저주 부적
   źródło: Bufs.json :: dataList[id=ReattachedCurseTag].name
   kontekst: identyfikator statusu w tekstach: `[ReattachedCurseTag]`
   limit: do 40 znaków
   EN: Reattached Curse Talisman
   PL: Ponownie Przyklejony Talizman Klątwy
476. [Status [ReattachedCurseTag] — opis] 9이상이라면, 턴 시작 시 속박 5 얻음.\n12이상이라면, 턴 시작 시 공격 위력 감소 5 얻음.
   źródło: Bufs.json :: dataList[id=ReattachedCurseTag].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 9+, gain 5 Bind at the start of the turn.\nAt 12+, gain 5 Attack Power Down at the start of the turn.
   PL: Przy 9 lub więcej na początku tury zyskuje Spętanie 5.\nPrzy 12 lub więcej na początku tury zyskuje Spadek Mocy Ataku 5.
477. [Status [ReattachedCurseTag] — podsumowanie] 9이상이라면, 턴 시작 시 속박 5 얻음.\n12이상이라면, 턴 시작 시 공격 위력 감소 5 얻음.
   źródło: Bufs.json :: dataList[id=ReattachedCurseTag].summary
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Status [ElectricStorage] — nazwa] 축전
   źródło: Bufs.json :: dataList[id=ElectricStorage].name
   kontekst: identyfikator statusu w tekstach: `[ElectricStorage]`
   limit: do 40 znaków
   EN: Capacitor
   PL: Kumulacja Prądu
479. [Status [ElectricStorage] — opis] 몸에 전류가 쌓인 것 같다.
   źródło: Bufs.json :: dataList[id=ElectricStorage].desc
   limit: do 120 znaków
   EN: It seems to be storing electricity in its body.
   PL: Jakby w ciele gromadził się prąd.
480. [Status [ElectricStorage] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=ElectricStorage].summary
   limit: do 120 znaków
   EN: 표시용
   PL: Do wyświetlania
481. [Status [SelfCharge] — nazwa] 자가 충전
   źródło: Bufs.json :: dataList[id=SelfCharge].name
   kontekst: identyfikator statusu w tekstach: `[SelfCharge]`
   limit: do 40 znaków
   EN: Self-charge
   PL: Samoładowanie
482. [Status [SelfCharge] — opis] 몸 주변으로 전류가 흐르는 것 같다.\n죽음을 맞이한 후 자가 충전이 남아있다면 전부 소모하기 전까지 체력 1로 고정. (최대 20)
   źródło: Bufs.json :: dataList[id=SelfCharge].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Electric currents seem to flow around its body.\nAfter the unit faces death, as long as it has Self-charge, its HP is fixed at 1 until it is fully consumed. (Max 20)
   PL: Wokół ciała zdaje się płynąć prąd.\nPo śmiertelnym ciosie, jeśli zostało Samoładowanie, HP pozostaje równe 1, aż zostanie ono w całości zużyte. (Maks. 20)
483. [Status [SelfCharge] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=SelfCharge].summary
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Status [Exalted] — nazwa] 고양
   źródło: Bufs.json :: dataList[id=Exalted].name
   kontekst: identyfikator statusu w tekstach: `[Exalted]`
   limit: do 40 znaków
   EN: Morale Boost
   PL: Podniesienie Morale
485. [Status [Exalted] — opis] 매 턴마다 피해량 증가 {0} 얻음 (최대 5)\n취기가 있을 때, 얻을 수 없음.
   źródło: Bufs.json :: dataList[id=Exalted].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Gain {0} Damage Up every turn (Max 5)\nCannot gain the status while Tipsy
   PL: Co turę zyskuje Wzrost Obrażeń {0} (maks. 5)\nNie można zyskać przy Upojeniu.
486. [Status [Exalted] — podsumowanie] 매 턴마다 피해량 증가 수치만큼 얻음. 취기가 있을 때, 얻을 수 없음.
   źródło: Bufs.json :: dataList[id=Exalted].summary
   limit: do 120 znaków
   EN: Gain Damage Up by the effect's Count every turn; Cannot gain the status while Tipsy
   PL: Co turę zyskuje Wzrost Obrażeń równy wartości. Nie można zyskać przy Upojeniu.
487. [Status [Tipsiness] — nazwa] 취기
   źródło: Bufs.json :: dataList[id=Tipsiness].name
   kontekst: identyfikator statusu w tekstach: `[Tipsiness]`
   limit: do 40 znaków
   EN: Tipsy
   PL: Upojenie
488. [Status [Tipsiness] — opis] 합 위력 -{0} (최대 5)
   źródło: Bufs.json :: dataList[id=Tipsiness].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clash Power -{0} (Max 5)
   PL: Siła starcia -{0} (maks. 5)
489. [Status [Tipsiness] — podsumowanie] 합 위력이 수치만큼 감소
   źródło: Bufs.json :: dataList[id=Tipsiness].summary
   limit: do 120 znaków
   EN: Lose Clash Power equal to Stack
   PL: Siła starcia maleje o wartość efektu
490. [Status [Predation] — nazwa] 포식
   źródło: Bufs.json :: dataList[id=Predation].name
   kontekst: identyfikator statusu w tekstach: `[Predation]`
   limit: do 40 znaków
   EN: Predation
   PL: Pożeranie
491. [Status [Predation] — opis] 강력한 기술을 사용하는 것 같다.
   źródło: Bufs.json :: dataList[id=Predation].desc
   limit: do 120 znaków
   EN: It seems to be preparing a powerful move.
   PL: Zdaje się szykować potężną technikę.
492. [Status [Predation] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=Predation].summary
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Status [ATL_Agility] — nazwa] 더 빠르게!
   źródło: Bufs.json :: dataList[id=ATL_Agility].name
   kontekst: identyfikator statusu w tekstach: `[ATL_Agility]`
   limit: do 40 znaków
   EN: Faster!
   PL: Jeszcze szybciej!
494. [Status [ATL_Agility] — opis] 신속 2 얻음
   źródło: Bufs.json :: dataList[id=ATL_Agility].desc
   limit: do 120 znaków
   EN: Gain 2 Haste
   PL: Zyskuje Przyspieszenie 2
495. [Status [ATL_Agility] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=ATL_Agility].summary
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Status [ATL_Breath] — nazwa] 더 정확하게!
   źródło: Bufs.json :: dataList[id=ATL_Breath].name
   kontekst: identyfikator statusu w tekstach: `[ATL_Breath]`
   limit: do 40 znaków
   EN: Aim True!
   PL: Jeszcze celniej!
497. [Status [ATL_Breath] — opis] 호흡 3 얻음
   źródło: Bufs.json :: dataList[id=ATL_Breath].desc
   limit: do 120 znaków
   EN: Gain 3 Poise
   PL: Zyskuje Oddech 3
498. [Status [ATL_Breath] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=ATL_Breath].summary
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Status [ATL_Target] — nazwa] 저 놈 잡아!
   źródło: Bufs.json :: dataList[id=ATL_Target].name
   kontekst: identyfikator statusu w tekstach: `[ATL_Target]`
   limit: do 40 znaków
   EN: Get 'Em!
   PL: Brać go!
500. [Status [ATL_Target] — opis] 한 명의 적을 동시 공격합니다.
   źródło: Bufs.json :: dataList[id=ATL_Target].desc
   limit: do 120 znaków
   EN: Simultaneously attacks one unit
   PL: Atakują jednocześnie jednego wroga.
501. [Status [ATL_Target] — podsumowanie] 표시용
   źródło: Bufs.json :: dataList[id=ATL_Target].summary
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Status [ATL_EndureCombustion] — nazwa] 화상 저항
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].name
   kontekst: identyfikator statusu w tekstach: `[ATL_EndureCombustion]`
   limit: do 40 znaków
   EN: Burn Resistance
   PL: Odporność na Oparzenie
503. [Status [ATL_EndureCombustion] — opis] 화상에 피해를 입을 때, {0}0%만큼 피해량 감소 (최대 10)
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When taking damage from Burn, reduce the damage by {0}0% (Max 10)
   PL: Obrażenia otrzymywane od Oparzenia maleją o {0}0% (maks. 10)
504. [Status [ATL_EndureCombustion] — podsumowanie] 화상에 피해를 입을 때, {0}0%만큼 감소한 피해를 입는다.
   źródło: Bufs.json :: dataList[id=ATL_EndureCombustion].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When taking damage from Burn, take {0}0% less damage
   PL: Od Oparzenia otrzymuje obrażenia mniejsze o {0}0%.
505. [Status [Resonate] — nazwa] 공진
   źródło: Bufs.json :: dataList[id=Resonate].name
   kontekst: identyfikator statusu w tekstach: `[Resonate]`
   limit: do 40 znaków
   EN: Resonant
   PL: Współdrganie
506. [Status [Resonate] — opis] 대상에게 진동 폭발 또는 흐트러짐 손상을 줄 때, 추가로 고정 피해량 ({0}X3)과 흐트러짐 손상 ({0}X3)% 입힘
   źródło: Bufs.json :: dataList[id=Resonate].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When triggering Tremor Burst or raising Stagger Threshold, deal ({0} * 3) fixed damage and raise Stagger Threshold by ({0} * 3)%
   PL: Zadając celowi Wybuch Drżenia lub obrażenia przełamania, zadaje dodatkowo stałe obrażenia ({0}X3) i obrażenia przełamania ({0}X3)%
507. [Status [Resonate] — podsumowanie] 진동 폭발 혹은 흐트러짐 손상을 줄 때, 피해량과 흐트러짐 손상을 추가로 줌.
   źródło: Bufs.json :: dataList[id=Resonate].summary
   limit: do 140 znaków
   EN: When triggering Tremor Burst or raising Stagger Thresholds, deal damage and raise Stagger Threshold further
   PL: Przy Wybuchu Drżenia lub obrażeniach przełamania zadaje dodatkowe obrażenia i obrażenia przełamania.
508. [Status [VibrationAssimilation] — nazwa] 진동 동화
   źródło: Bufs.json :: dataList[id=VibrationAssimilation].name
   kontekst: identyfikator statusu w tekstach: `[VibrationAssimilation]`
   limit: do 40 znaków
   EN: Tremor Sync
   PL: Asymilacja Drżenia
509. [Status [VibrationAssimilation] — opis] 대상이 가지고 있는 진동 5마다, 대상의 합 위력 -1
   źródło: Bufs.json :: dataList[id=VibrationAssimilation].desc
   limit: do 120 znaków
   EN: In a clash, the opponent has -1 Clash Power for every 5 Tremor they have
   PL: Za każde 5 punktów Drżenia celu siła starcia celu -1
510. [Status [VibrationAssimilation] — podsumowanie] 대상이 가지고 있는 진동 5마다, 대상의 합 위력 -1
   źródło: Bufs.json :: dataList[id=VibrationAssimilation].summary
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Status [CollapseAmpoule] — nazwa] 붕괴 앰플
   źródło: Bufs.json :: dataList[id=CollapseAmpoule].name
   kontekst: identyfikator statusu w tekstach: `[CollapseAmpoule]`
   limit: do 40 znaków
   EN: Decay Ampule
   PL: Ampułki Rozpadu
512. [Status [CollapseAmpoule] — opis] 최대 체력의 {0}X2%만큼 피해 입힘.
   źródło: Bufs.json :: dataList[id=CollapseAmpoule].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take damage by {0} * 2% of Max HP
   PL: Zadaje obrażenia równe {0}X2% maks. HP.
513. [Status [CollapseAmpoule] — podsumowanie] 최대 체력의 {0}X2%만큼 피해 입힘.
   źródło: Bufs.json :: dataList[id=CollapseAmpoule].summary
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Status [InterlockingTime] — nazwa] 맞물리는 시간
   źródło: Bufs.json :: dataList[id=InterlockingTime].name
   kontekst: identyfikator statusu w tekstach: `[InterlockingTime]`
   limit: do 40 znaków
   EN: Interlocking Time
   PL: Zazębiający się Czas
515. [Status [InterlockingTime] — opis] 최종 피해의 30%만큼 감소 및 저장. 수치가 3이 되면, 쌓인 피해량의 1.5배만큼 고정 피해를 입음.
   źródło: Bufs.json :: dataList[id=InterlockingTime].desc
   limit: do 150 znaków
   EN: Reduce final damage by 30% and store it. At 3 Stacks, take fixed damage equal to 1.5 times the accumulated damage
   PL: Końcowe obrażenia maleją o 30%, a ta część zostaje zmagazynowana. Gdy wartość wyniesie 3, otrzymuje stałe obrażenia równe 1,5 x nagromadzone obrażenia.
516. [Status [InterlockingTime] — podsumowanie] 최종 피해의 30%만큼 감소 및 저장. 수치가 3이 되면, 쌓인 피해량의 1.5배만큼 고정 피해를 입음.
   źródło: Bufs.json :: dataList[id=InterlockingTime].summary
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Status [TimeRental] — nazwa] 심상 속 시간 대여
   źródło: Bufs.json :: dataList[id=TimeRental].name
   kontekst: identyfikator statusu w tekstach: `[TimeRental]`
   limit: do 40 znaków
   EN: Borrowed Time of the Fathoms
   PL: Pożyczony Czas z Wyobrażeń
518. [Status [TimeRental] — opis] 턴 종료 시 신속 3, 피해량 증가 2 얻음. 턴 종료 시 수치가 1 남았다면, 다음 턴에 속박 4, 공격 위력 감소 1 얻음
   źródło: Bufs.json :: dataList[id=TimeRental].desc
   limit: do 130 znaków
   EN: Turn End: Gain 3 Haste and 2 Damage Up; If only 1 Stack remains, gain 4 Bind and 1 Attack Power Down
   PL: Na koniec tury zyskuje Przyspieszenie 3 i Wzrost Obrażeń 2. Jeśli na koniec tury została 1 wartość, w następnej turze zyskuje Spętanie 4 i Spadek Mocy Ataku 1
519. [Status [TimeRental] — podsumowanie] 턴 종료 시 신속 3, 피해량 증가 2 얻음. 턴 종료 시 수치가 1 남았다면, 다음 턴에 속박 4, 공격 위력 감소 1 얻음
   źródło: Bufs.json :: dataList[id=TimeRental].summary
   (powtórzenie elementu 518 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Status [Bull_FadedHeat] — nazwa] 잠시 사그라든 열기
   źródło: Bufs.json :: dataList[id=Bull_FadedHeat].name
   kontekst: identyfikator statusu w tekstach: `[Bull_FadedHeat]`
   limit: do 40 znaków
   EN: Momentary Cool
   PL: Chwilowo Przygasły Żar
521. [Status [Bull_FadedHeat] — opis] 본체와 몸통 부위의 최대 체력 -50%
   źródło: Bufs.json :: dataList[id=Bull_FadedHeat].desc
   limit: do 120 znaków
   EN: Core and body lose 50% Max HP
   PL: Maks. HP części Korpus i Tułów -50%
522. [Status [Bull_Fever] — nazwa] 흥분
   źródło: Bufs.json :: dataList[id=Bull_Fever].name
   kontekst: identyfikator statusu w tekstach: `[Bull_Fever]`
   limit: do 40 znaków
   EN: Fever
   PL: Podniecenie
523. [Status [Bull_Fever] — opis] 가하는 피해량 +{0}0%\n턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=Bull_Fever].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Deal +{0}0% damage\nTurn End: Reduce Count by 1
   PL: Zadawane obrażenia +{0}0%\nNa koniec tury maleje o 1
524. [Status [Bull_Sadness] — nazwa] 해소되지 않은 슬픔
   źródło: Bufs.json :: dataList[id=Bull_Sadness].name
   kontekst: identyfikator statusu w tekstach: `[Bull_Sadness]`
   limit: do 40 znaków
   EN: Unresolved Sorrow
   PL: Niewygasły Smutek
525. [Status [Bull_Sadness] — opis] 다음 턴에 수치만큼 공격 위력 감소를 얻음.\n턴 종료 시 수치가 3 이상이면, 팽창하는 슬픔 으로 교체됨.
   źródło: Bufs.json :: dataList[id=Bull_Sadness].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Attack Power Down by the Count next turn.\nTurn End: At 3+ Count, changes to Expanding Sorrow.
   PL: W następnej turze zyskuje Spadek Mocy Ataku równy wartości.\nGdy na koniec tury wartość wynosi co najmniej 3, zmienia się w Wzbierający Smutek.
526. [Status [Bull_ReinforcedSadness] — nazwa] 팽창하는 슬픔
   źródło: Bufs.json :: dataList[id=Bull_ReinforcedSadness].name
   kontekst: identyfikator statusu w tekstach: `[Bull_ReinforcedSadness]`
   limit: do 40 znaków
   EN: Expanding Sorrow
   PL: Wzbierający Smutek
527. [Status [Bull_ReinforcedSadness] — opis] 스킬 패턴이 변경됨.
   źródło: Bufs.json :: dataList[id=Bull_ReinforcedSadness].desc
   limit: do 120 znaków
   EN: Changes behavior.
   PL: Zmienia się schemat umiejętności.
528. [Status [Bull_ReinforcedSadness] — podsumowanie] 스킬 패턴이 변경됨.
   źródło: Bufs.json :: dataList[id=Bull_ReinforcedSadness].summary
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Status [Bull_BuzzingEmotion] — nazwa] 울렁이는 감정
   źródło: Bufs.json :: dataList[id=Bull_BuzzingEmotion].name
   kontekst: identyfikator statusu w tekstach: `[Bull_BuzzingEmotion]`
   limit: do 40 znaków
   EN: Wavering Emotions
   PL: Wzburzone Emocje
530. [Status [Bull_BuzzingEmotion] — opis] 턴 시작 시 공격 위력 감소, 마비, 속박 중 무작위로 수치만큼 얻고 소멸
   źródło: Bufs.json :: dataList[id=Bull_BuzzingEmotion].desc
   limit: do 150 znaków
   EN: Turn Start: Randomly gain Attack Power Down, Paralyze, or Bind by this effect's Count, then remove this effect
   PL: Na początku tury zyskuje losowo Spadek Mocy Ataku, Paraliż albo Spętanie równe wartości, po czym efekt znika
531. [Status [Bull_BuzzingEmotion] — podsumowanie] 턴 시작 시 공격 위력 감소, 마비, 속박 중 무작위로 수치만큼 얻고 소멸
   źródło: Bufs.json :: dataList[id=Bull_BuzzingEmotion].summary
   (powtórzenie elementu 530 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Status [Crazy_LowMorale] — nazwa] 광인
   źródło: Bufs.json :: dataList[id=Crazy_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Crazy_LowMorale]`
   limit: do 40 znaków
   EN: Maddened
   PL: Szaleniec
533. [Status [Crazy_LowMorale] — opis] - 사기 저하\n- 첫 사기저하일 때, 피아식별 불가상태
   źródło: Bufs.json :: dataList[id=Crazy_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When at low morale for the first time, targets units indiscriminately
   PL: - Niskie morale\n- Przy pierwszym niskim morale: stan ataku na oślep
534. [Status [Crazy_Panic] — nazwa] 광인
   źródło: Bufs.json :: dataList[id=Crazy_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Crazy_Panic]`
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Status [Crazy_Panic] — opis] - 패닉\n- 피아식별 불가상태, 합 위력 +1, 피해량 증가 2 얻음
   źródło: Bufs.json :: dataList[id=Crazy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Targets indiscriminately; Clash Power +1, and gain 2 Damage Up
   PL: - Panika\n- Stan ataku na oślep, siła starcia +1, zyskuje Wzrost Obrażeń 2
536. [Status [Suicide_LowMorale] — nazwa] 자살
   źródło: Bufs.json :: dataList[id=Suicide_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Suicide_LowMorale]`
   limit: do 40 znaków
   EN: Suicidal
   PL: Samobójstwo
537. [Status [Suicide_LowMorale] — opis] - 사기 저하\n- 첫 사기저하 상태였을 때, 행동 불가 상태.
   źródło: Bufs.json :: dataList[id=Suicide_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When at low morale for the first time, become unable to act
   PL: - Niskie morale\n- Przy pierwszym stanie niskiego morale: unieruchomienie.
538. [Status [Suicide_Panic] — nazwa] 자살
   źródło: Bufs.json :: dataList[id=Suicide_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Suicide_Panic]`
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Status [Suicide_Panic] — opis] - 패닉\n- 3턴 간 행동불가 상태. 턴 시작 시 죽음. 모든 아군 고정 정신력 -10
   źródło: Bufs.json :: dataList[id=Suicide_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Cannot act for 3 turns. Unit dies at turn start; all its allies lose 10 SP
   PL: - Panika\n- Unieruchomienie na 3 tury. Na początku tury umiera. Wszyscy sojusznicy: -10 Poczytalności (stałe)
540. [Status [Prowl_LowMorale] — nazwa] 배회
   źródło: Bufs.json :: dataList[id=Prowl_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Prowl_LowMorale]`
   limit: do 40 znaków
   EN: Wandering
   PL: Włóczęga
541. [Status [Prowl_LowMorale] — opis] - 사기 저하\n- 턴 종료 시 아군에게 정신력 2 피해
   źródło: Bufs.json :: dataList[id=Prowl_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn End: Deal 2 SP damage to allies
   PL: - Niskie morale\n- Na koniec tury zadaje sojusznikom 2 pkt obrażeń Poczytalności
542. [Status [Prowl_Panic] — nazwa] 배회
   źródło: Bufs.json :: dataList[id=Prowl_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Prowl_Panic]`
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Status [Prowl_Panic] — opis] - 패닉\n- 3턴 간 턴 종료 시 아군에게 정신력 5 피해. 3턴 종료 시 도주
   źródło: Bufs.json :: dataList[id=Prowl_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn End: Deal 5 SP damage to allies. Flees from battle after 3 turns have passed
   PL: - Panika\n- Przez 3 tury na koniec tury zadaje sojusznikom 5 pkt obrażeń Poczytalności. Po 3. turze ucieka
544. [Status [Thorn] — nazwa] 가시
   źródło: Bufs.json :: dataList[id=Thorn].name
   kontekst: identyfikator statusu w tekstach: `[Thorn]`
   limit: do 40 znaków
   EN: Thorns
   PL: Ciernie
545. [Status [Thorn] — opis] 피격 시 자신이 받은 피해량의 50%를 공격자에게 돌려줌
   źródło: Bufs.json :: dataList[id=Thorn].desc
   limit: do 120 znaków
   EN: When hit, return 50% of the damage taken to the attacker
   PL: Po otrzymaniu trafienia odbija na atakującego 50% otrzymanych obrażeń
546. [Status [Thorn] — podsumowanie] 받은 피해의 50%를 공격자에게 입힘
   źródło: Bufs.json :: dataList[id=Thorn].summary
   limit: do 120 znaków
   EN: Deal 50% of damage taken to attacker
   PL: Zadaje atakującemu 50% otrzymanych obrażeń
547. [Status [Fragile_Mind_LowMorale] — nazwa] 위태로운 마음
   źródło: Bufs.json :: dataList[id=Fragile_Mind_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Fragile_Mind_LowMorale]`
   limit: do 40 znaków
   EN: Perilous Heart
   PL: Chwiejne Serce
548. [Status [Fragile_Mind_LowMorale] — opis] 턴 시작 시 공격 위력 증가 2 , 속박 3 얻음
   źródło: Bufs.json :: dataList[id=Fragile_Mind_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Attack Power Up and 3 Bind
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 2 i Spętanie 3
549. [Status [Fragile_Mind_LowMorale] — podsumowanie] 턴 시작 시 공격 위력 증가 2 , 속박 3 얻음
   źródło: Bufs.json :: dataList[id=Fragile_Mind_LowMorale].summary
   (powtórzenie elementu 548 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Status [Fragile_Mind_Panic] — nazwa] 흐트러진 마음
   źródło: Bufs.json :: dataList[id=Fragile_Mind_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Fragile_Mind_Panic]`
   limit: do 40 znaków
   EN: Faltering Heart
   PL: Rozchwiane Serce
551. [Status [Fragile_Mind_Panic] — opis] 패닉 상태면 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=Fragile_Mind_Panic].desc
   limit: do 120 znaków
   EN: In panic, become staggered.
   PL: W stanie paniki wpada w stan przełamania
552. [Status [Fragile_Mind_Panic] — podsumowanie] 패닉 상태면 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=Fragile_Mind_Panic].summary
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Status [ErodingMind] — nazwa] 침식되는 마음
   źródło: Bufs.json :: dataList[id=ErodingMind].name
   kontekst: identyfikator statusu w tekstach: `[ErodingMind]`
   limit: do 40 znaków
   EN: Corroding Heart
   PL: Korodujące Serce
554. [Status [ErodingMind] — opis] 턴 시작 시 공격 위력 감소 2, 취약 2, 속박 5를 얻음
   źródło: Bufs.json :: dataList[id=ErodingMind].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Attack Power Down, 2 Fragile, and 5 Bind
   PL: Na początku tury zyskuje Spadek Mocy Ataku 2, Podatność 2 i Spętanie 5
555. [Status [ErodingMind] — podsumowanie] 턴 시작 시 공격 위력 감소 2, 취약 2, 속박 5를 얻음
   źródło: Bufs.json :: dataList[id=ErodingMind].summary
   (powtórzenie elementu 554 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Status [Blue_LowMorale] — nazwa] 슬픔
   źródło: Bufs.json :: dataList[id=Blue_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Blue_LowMorale]`
   limit: do 40 znaków
   EN: Dejection
   PL: Smutek
557. [Status [Blue_LowMorale] — opis] - 사기 저하\n- 합 중 코인이 한 번이라도 뒷면이라면, 해당 합 동안 대상의 합 위력 -1
   źródło: Bufs.json :: dataList[id=Blue_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- In a clash, if any Coin lands tails, Clash Power -1 for the clash
   PL: - Niskie morale\n- Jeśli w starciu choć raz wypadnie reszka, siła starcia celu -1 w tym starciu
558. [Status [Blue_Panic] — nazwa] 슬픔
   źródło: Bufs.json :: dataList[id=Blue_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Blue_Panic]`
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Status [Blue_Panic] — opis] - 패닉\n- 합 중 코인이 한 번이라도 뒷면이라면, 해당 합 동안 대상의 합 위력 -3
   źródło: Bufs.json :: dataList[id=Blue_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- In a clash, if any Coin lands tails, Clash Power -3 for the clash
   PL: - Panika\n- Jeśli w starciu choć raz wypadnie reszka, siła starcia celu -3 w tym starciu
560. [Status [ATL_EndureLaceration] — nazwa] 출혈 저항
   źródło: Bufs.json :: dataList[id=ATL_EndureLaceration].name
   kontekst: identyfikator statusu w tekstach: `[ATL_EndureLaceration]`
   limit: do 40 znaków
   EN: Bleed Resistance
   PL: Odporność na Krwawienie
561. [Status [ATL_EndureLaceration] — opis] 출혈에 피해를 입을 때, {0}0%만큼 피해량 감소 (최대 10)
   źródło: Bufs.json :: dataList[id=ATL_EndureLaceration].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When taking damage from Bleed, reduce the damage by {0}0% (Max 10)
   PL: Obrażenia otrzymywane od Krwawienia maleją o {0}0% (maks. 10)
562. [Status [ATL_EndureLaceration] — podsumowanie] 출혈에 피해를 입을 때, {0}0%만큼 감소한 피해를 입는다.
   źródło: Bufs.json :: dataList[id=ATL_EndureLaceration].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When taking damage from Bleed, take {0}0% less damage
   PL: Od Krwawienia otrzymuje obrażenia mniejsze o {0}0%.
563. [Status [DongbaekGrow] — nazwa] 성장
   źródło: Bufs.json :: dataList[id=DongbaekGrow].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekGrow]`
   limit: do 40 znaków
   EN: Growing
   PL: Wzrost
564. [Status [DongbaekGrow] — opis] 턴 종료 시 수치가 1 증가하고, 수치에 비례하여 최대 체력이 증가한다. (최대 3)
   źródło: Bufs.json :: dataList[id=DongbaekGrow].desc
   limit: do 120 znaków
   EN: Turn End: Add +1 Count, and gain Max HP proportionally to the Count (Max 3)
   PL: Na koniec tury wartość rośnie o 1, a maks. HP rośnie proporcjonalnie do wartości. (Maks. 3)
565. [Status [DongbaekGrow] — podsumowanie] 턴 종료 시 수치가 1 증가하고, 수치에 비례하여 최대 체력이 증가한다. (최대 3)
   źródło: Bufs.json :: dataList[id=DongbaekGrow].summary
   (powtórzenie elementu 564 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Status [DongbaekFlorescence] — nazwa] 개화
   źródło: Bufs.json :: dataList[id=DongbaekFlorescence].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekFlorescence]`
   limit: do 40 znaków
   EN: Blooming
   PL: Rozkwit
567. [Status [DongbaekFlorescence] — opis] 턴 종료 시 수치가 5 이상이면, 최대 체력의 (수치)%만큼 나태 속성 피해를 받고 만개 상태가 됨\n수치가 5 미만이면, (수치x5)만큼 정신력 피해를 받고, 수치가 1 감소함
   źródło: Bufs.json :: dataList[id=DongbaekFlorescence].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: At 5+ Count, take Sloth damage by (Count)% of Max HP, and become Fully Bloomed\nAt less than 5 Count, lose (Count * 5) SP, then reduce Count by 1
   PL: Koniec tury, wartość 5+: obrażenia od Lenistwa równe (wartość)% maks. HP i Pełen Rozkwit\nWartość poniżej 5: (wartość x 5) obrażeń Poczytalności, wartość -1
568. [Status [DongbaekFullBloom] — nazwa] 만개
   źródło: Bufs.json :: dataList[id=DongbaekFullBloom].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekFullBloom]`
   limit: do 40 znaków
   EN: Fully Bloomed
   PL: Pełen Rozkwit
569. [Status [DongbaekFullBloom] — opis] 행동 불가\n턴 종료 시 정신력 -20. 정신력이 -45가 된 경우 정신력을 최대로 회복하고, 다음 턴에 아찔한 정신 상태가 됨\n2턴 동안 해제되지 않으면, 턴 종료 시 상태 해제
   źródło: Bufs.json :: dataList[id=DongbaekFullBloom].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cannot act\nAt the end of the turn, lose 20 SP; if SP reaches -45, fully heal SP, then gain 'Dazzled Mind' next turn.\nIf this effect isn't removed for 2 turns, remove it at the end of the turn.
   PL: Unieruchomienie\nNa koniec tury Poczytalność -20. Gdy Poczytalność spadnie do -45, odzyskuje ją do maksimum, a w następnej turze wchodzi w stan Zamroczony Umysł\nJeśli nie zostanie usunięty przez 2 tury, znika na koniec tury
570. [Status [DongbaekFascination] — nazwa] 아찔한 정신
   źródło: Bufs.json :: dataList[id=DongbaekFascination].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekFascination]`
   limit: do 40 znaków
   EN: Dazzled Mind
   PL: Zamroczony Umysł
571. [Status [DongbaekFascination] — opis] 이번 턴 동안 아군을 공격함\n흐트러짐 상태가 되면 다음 턴 시작 시 상태 해제\n2턴 동안 해제되지 않으면, 턴 종료 시 정신력이 30 감소하고, 상태 해제
   źródło: Bufs.json :: dataList[id=DongbaekFascination].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Targets allies for attacks\nWhen staggered, remove this effect next turn\nIf this effect isn't removed for 2 turns, lose 30 SP and remove it at the end of the turn
   PL: W tej turze atakuje sojuszników\nPo przełamaniu stan znika na początku następnej tury\nJeśli nie zostanie usunięty przez 2 tury, na koniec tury Poczytalność maleje o 30, a stan znika
572. [Status [DongbaekShowdown] — nazwa] 대결
   źródło: Bufs.json :: dataList[id=DongbaekShowdown].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekShowdown]`
   limit: do 40 znaków
   EN: Dueling
   PL: Pojedynek
573. [Status [DongbaekShowdown] — opis] 턴 시작 시 이 효과를 보유하지 않은 대상이 만개 상태가 됨.\n보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음
   źródło: Bufs.json :: dataList[id=DongbaekShowdown].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Units without this status go into a 'Fully Bloomed' status\nIf Yi Sang has this effect, Dongbaek gains 1 Attack Power Up
   PL: Na początku tury cel bez tego efektu wchodzi w stan Pełnego Rozkwitu.\nJeśli ten efekt ma Yi Sang, Dongbaek zyskuje Wzrost Mocy Ataku 1
574. [Status [DongbaekScatterPetal] — nazwa] 흩어지는 꽃잎
   źródło: Bufs.json :: dataList[id=DongbaekScatterPetal].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekScatterPetal]`
   limit: do 40 znaków
   EN: Scattering Petals
   PL: Rozsypujące się Płatki
575. [Status [DongbaekScatterPetal] — opis] 턴 종료 시 수치가 6 이상이면 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=DongbaekScatterPetal].desc
   limit: do 120 znaków
   EN: Turn End: At 6+ Count, become staggered
   PL: Jeśli na koniec tury wartość wynosi 6 lub więcej, wpada w stan przełamania
576. [Status [CrimsonResultUp] — nazwa] 분노 위력 증가
   źródło: Bufs.json :: dataList[id=CrimsonResultUp].name
   kontekst: identyfikator statusu w tekstach: `[CrimsonResultUp]`
   limit: do 40 znaków
   EN: Wrath Power Up
   PL: Wzrost Mocy Gniewu
577. [Status [CrimsonResultUp] — opis] 이번 턴 동안 분노 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=CrimsonResultUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath Skill Final Power +{0} for this turn
   PL: W tej turze moc końcowa umiejętności typu Gniew +{0}
578. [Status [CrimsonResultUp] — podsumowanie] 분노 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=CrimsonResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wrath Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Gniew +{0}
579. [Status [EmittedCurrent] — nazwa] 방출 전류
   źródło: Bufs.json :: dataList[id=EmittedCurrent].name
   kontekst: identyfikator statusu w tekstach: `[EmittedCurrent]`
   limit: do 40 znaków
   EN: Spark Discharge
   PL: Wyładowanie Prądu
580. [Status [EmittedCurrent] — opis] 피격 시 공격자의 충전 횟수 1 증가. 우울 속성으로 피격 시 자신의 파열 횟수 1 증가. 이후 수치 1 감소
   źródło: Bufs.json :: dataList[id=EmittedCurrent].desc
   limit: do 160 znaków
   EN: When hit, the attacker gains +1 Charge Count; when hit with a Gloom attack, gain +1 Rupture Count, then reduce Count by 1
   PL: Po przyjęciu ciosu licznik Ładunku atakującego rośnie o 1. Po ciosie typu Przygnębienie licznik Rozerwania na sobie rośnie o 1. Potem wartość maleje o 1
581. [Status [DistortedDongrangRadiantVanity] — nazwa] 빛나는 허영
   źródło: Bufs.json :: dataList[id=DistortedDongrangRadiantVanity].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangRadiantVanity]`
   limit: do 40 znaków
   EN: Radiant Vanity
   PL: Lśniąca Próżność
582. [Status [DistortedDongrangRadiantVanity] — opis] 턴 시작 시 동랑에게 보호 1, 공격 위력 증가 1 부여
   źródło: Bufs.json :: dataList[id=DistortedDongrangRadiantVanity].desc
   limit: do 120 znaków
   EN: Turn Start: Dongrang gains 1 Protection and 1 Attack Power Up
   PL: Na początku tury nakłada na Dongranga Ochronę 1 i Wzrost Mocy Ataku 1
583. [Status [DistortedDongrangEmptyMark] — nazwa] 텅 빈 징표
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptyMark].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangEmptyMark]`
   limit: do 40 znaków
   EN: Empty Mark
   PL: Pusty Znak
584. [Status [DistortedDongrangEmptyMark] — opis] 동랑의 타겟이 됨. 매 턴 시작 시 속박 2를 얻고, 동랑에게 받는 피해량 +50%
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptyMark].desc
   limit: do 120 znaków
   EN: Targeted by Dongrang. Gain 2 Bind every turn, and take +50% damage from Dongrang.
   PL: Cel Dongranga. Na początku każdej tury zyskuje Spętanie 2, a obrażenia otrzymywane od Dongranga +50%
585. [Status [DistortedDongrangEarnestAchievement] — nazwa] 간절한 성과
   źródło: Bufs.json :: dataList[id=DistortedDongrangEarnestAchievement].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangEarnestAchievement]`
   limit: do 40 znaków
   EN: Earnest Accomplishment
   PL: Upragnione Osiągnięcie
586. [Status [DistortedDongrangEarnestAchievement] — opis] 이 유닛의 체력을 1로 만들거나, 처치하면 공격자가 강화 효과를 얻음
   źródło: Bufs.json :: dataList[id=DistortedDongrangEarnestAchievement].desc
   limit: do 120 znaków
   EN: If this unit is defeated or its HP is brought to 1, the attacker gains buffs
   PL: Kto sprowadzi HP tej jednostki do 1 lub ją zabije, zyskuje efekt wzmacniający
587. [Status [DistortedDongrangEmptyHonor] — nazwa] 공허한 영예
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptyHonor].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangEmptyHonor]`
   limit: do 40 znaków
   EN: Empty Honor
   PL: Pusty Zaszczyt
588. [Status [DistortedDongrangEmptyHonor] — opis] 동랑이 이 유닛을 처치하면, 체력을 잃은 뒤 공허함 1을 얻고 다음 턴에 약화됨
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptyHonor].desc
   limit: do 120 znaków
   EN: If Dongrang defeats this unit, he loses HP, gains 1 Emptiness, and is weakened next turn
   PL: Gdy Dongrang zabije tę jednostkę, traci HP, zyskuje Pustkę 1 i słabnie w następnej turze
589. [Status [DistortedDongrangMomentaryGlory] — nazwa] 찰나의 영광
   źródło: Bufs.json :: dataList[id=DistortedDongrangMomentaryGlory].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangMomentaryGlory]`
   limit: do 40 znaków
   EN: Momentary Glory
   PL: Ulotna Chwała
590. [Status [DistortedDongrangMomentaryGlory] — opis] 수치가 3 이상이면 동랑이 강화 상태가 됨
   źródło: Bufs.json :: dataList[id=DistortedDongrangMomentaryGlory].desc
   limit: do 120 znaków
   EN: At 3+ Count, Dongrang becomes more powerful
   PL: Przy wartości 3 lub więcej Dongrang wchodzi w stan wzmocnienia
591. [Status [DistortedDongrangEmptiness] — nazwa] 공허함
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptiness].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangEmptiness]`
   limit: do 40 znaków
   EN: Emptiness
   PL: Pustka
592. [Status [DistortedDongrangEmptiness] — opis] 수치가 4 이상이면 동랑이 흐트러짐 상태가 됨
   źródło: Bufs.json :: dataList[id=DistortedDongrangEmptiness].desc
   limit: do 120 znaków
   EN: At 4+ Count, Dongrang becomes staggered.
   PL: Przy wartości 4 lub więcej Dongrang wpada w stan przełamania
593. [Status [DistortedDongrangFruition] — nazwa] 맺힌 결실
   źródło: Bufs.json :: dataList[id=DistortedDongrangFruition].name
   kontekst: identyfikator statusu w tekstach: `[DistortedDongrangFruition]`
   limit: do 40 znaków
   EN: Borne Fruition
   PL: Zawiązany Owoc
594. [Status [DistortedDongrangFruition] — opis] 이 유닛을 처치한 대상은 체력을 회복하고, 다음 턴에 신속 1, 공격 위력 증가 1을 얻음
   źródło: Bufs.json :: dataList[id=DistortedDongrangFruition].desc
   limit: do 120 znaków
   EN: The unit that defeated this unit heals HP, and gains 1 Haste and 1 Attack Power Up next turn
   PL: Kto zabije tę jednostkę, odzyskuje HP i w następnej turze zyskuje Przyspieszenie 1 i Wzrost Mocy Ataku 1
595. [Status [EgoAwakenDongrangRadiantDesire] — nazwa] 빛나는 욕망
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangRadiantDesire].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangRadiantDesire]`
   limit: do 40 znaków
   EN: Radiant Desire
   PL: Lśniące Pragnienie
596. [Status [EgoAwakenDongrangRadiantDesire] — opis] 동랑이 턴 시작 시 피해량 증가, 보호 1을 얻음
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangRadiantDesire].desc
   limit: do 120 znaków
   EN: Turn Start: Dongrang gains 1 Damage Up and 1 Protection
   PL: Na początku tury Dongrang zyskuje Wzrost Obrażeń i Ochronę 1
597. [Status [EgoAwakenDongrangSeed] — nazwa] 씨앗
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangSeed].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangSeed]`
   limit: do 40 znaków
   EN: Seeds
   PL: Nasiono
598. [Status [EgoAwakenDongrangSeed] — opis] 턴 종료 시 수치가 5 이상이면, 2턴 동안 양분 흡수 상태가 됨. 수치가 5 미만이면 수치 1 감소
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangSeed].desc
   limit: do 130 znaków
   EN: Turn End: At 5+ Count, gain Nutrient Drain for 2 turns; at less than 5 Count, reduce Count by 1
   PL: Jeśli na koniec tury wartość wynosi 5 lub więcej, na 2 tury wchodzi w stan Wchłaniania Składników Odżywczych. Poniżej 5 wartość maleje o 1
599. [Status [EgoAwakenDongrangTree] — nazwa] 양분 흡수
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangTree].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangTree]`
   limit: do 40 znaków
   EN: Nutrient Drain
   PL: Wchłanianie Składników Odżywczych
600. [Status [EgoAwakenDongrangTree] — opis] 턴 종료 시 동랑의 체력 10 회복
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangTree].desc
   limit: do 120 znaków
   EN: Turn End: Dongrang heals 10 HP
   PL: Na koniec tury Dongrang odzyskuje 10 pkt HP
601. [Status [EgoAwakenDongrangOverHeal] — nazwa] 과잉 회복
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangOverHeal].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangOverHeal]`
   limit: do 40 znaków
   EN: Overheal
   PL: Nadmierne Leczenie
602. [Status [EgoAwakenDongrangOverHeal] — opis] 동랑이 회복시킨 체력만큼 수치 증가. 수치가 50 이상이 되면 수치만큼 탐식 피해를 주고, 다음 턴에 취약 5 부여 후 효과가 소멸됨.
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangOverHeal].desc
   limit: do 200 znaków
   EN: Count rises by the amount of HP Dongrang caused to heal; at 50+ Count, take Gluttony damage by the effect's Count, gain 5 Fragile, and remove the effect.
   PL: Wartość rośnie o HP przywrócone przez Dongranga. Przy 50 lub więcej zadaje obrażenia od Obżarstwa równe wartości, w następnej turze nakłada Podatność 5 i znika.
603. [Status [SinkingSurge] — nazwa] 침잠쇄도
   źródło: Bufs.json :: dataList[id=SinkingSurge].name
   kontekst: identyfikator statusu w tekstach: `[SinkingSurge]`
   limit: do 40 znaków
   EN: Sinking Deluge
   PL: Potop Zatonięcia
604. [Status [SinkingSurge] — opis] (침잠 횟수 x 침잠 위력)만큼 정신 피해를 주고, 침잠 제거\n대상의 정신력이 -45 이하면 초과된 정신 피해를 우울 속성 피해로 가함.\n(정신력이 없는 대상에게는 전부 우울 속성 피해로 적용됨)
   źródło: Bufs.json :: dataList[id=SinkingSurge].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal SP damage by (Sinking Count * Sinking Potency), then remove Sinking\nIf target's SP is -45 or lower, the excess SP damage is dealt as Gloom-affinity HP damage\n(Non-SP Units take all of it as Gloom HP damage)
   PL: Zadaje obrażenia Poczytalności równe (licznik x moc Zatonięcia) i usuwa Zatonięcie\nGdy Poczytalność celu wynosi -45 lub mniej, nadwyżka przechodzi w obrażenia od Przygnębienia.\n(Jednostki bez Poczytalności: całość jako obrażenia od Przygnębienia)
605. [Status [Blue] — nazwa] 눈물
   źródło: Bufs.json :: dataList[id=Blue].name
   kontekst: identyfikator statusu w tekstach: `[Blue]`
   limit: do 40 znaków
   EN: Tears
   PL: Łzy
606. [Status [Blue] — opis] 턴 종료 시, 자신의 정신력 5 감소.\n뒷면 적중 시 침잠 2 부여
   źródło: Bufs.json :: dataList[id=Blue].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 5 SP\nTails Coins inflict 2 Sinking
   PL: Na koniec tury Poczytalność maleje o 5.\nPrzy trafieniu reszką nakłada Zatonięcie 2
607. [Status [AmberResultUp] — nazwa] 나태 위력 증가
   źródło: Bufs.json :: dataList[id=AmberResultUp].name
   kontekst: identyfikator statusu w tekstach: `[AmberResultUp]`
   limit: do 40 znaków
   EN: Sloth Power Up
   PL: Wzrost Mocy Lenistwa
608. [Status [AmberResultUp] — opis] 이번 턴 동안 나태 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=AmberResultUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth Skill Final Power +{0} for this turn
   PL: W tej turze moc końcowa umiejętności typu Lenistwo +{0}
609. [Status [AmberResultUp] — podsumowanie] 나태 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=AmberResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Lenistwo +{0}
610. [Status [EgoAwakenDongrangTreeDisplay] — nazwa] 양분 흡수
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangTreeDisplay].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangTreeDisplay]`
   (powtórzenie elementu 599 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [Status [EgoAwakenDongrangTreeDisplay] — opis] 턴 종료 시 동랑의 체력 10 회복
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangTreeDisplay].desc
   (powtórzenie elementu 600 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Status [DongbaekFullBloomDisplay] — nazwa] 만개
   źródło: Bufs.json :: dataList[id=DongbaekFullBloomDisplay].name
   kontekst: identyfikator statusu w tekstach: `[DongbaekFullBloomDisplay]`
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Status [DongbaekFullBloomDisplay] — opis] 행동 불가\n턴 종료 시 정신력 -20. 정신력이 -45가 된 경우 정신력을 최대로 회복하고, 다음 턴에 아찔한 정신 상태가 됨\n2턴 동안 해제되지 않으면, 턴 종료 시 상태 해제
   źródło: Bufs.json :: dataList[id=DongbaekFullBloomDisplay].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Status [EgoAwakenDongrangShardOfBrokenConnection] — nazwa] 부서진 인연의 조각
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangShardOfBrokenConnection].name
   kontekst: identyfikator statusu w tekstach: `[EgoAwakenDongrangShardOfBrokenConnection]`
   limit: do 40 znaków
   EN: Piece of a Broken Bond
   PL: Odłamek Zerwanej Więzi
615. [Status [EgoAwakenDongrangShardOfBrokenConnection] — opis] 이상의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 신속, 공격 위력 증가 1을 얻음 (턴 당 1회)\n이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 이상이 사망하지 않음
   źródło: Bufs.json :: dataList[id=EgoAwakenDongrangShardOfBrokenConnection].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yi Sang's skills gain +2 Final Power\nWhen an ally dies, remaining allies gain 1 Haste and 1 Attack Power Up next turn (Once per turn)\nAs long as at least one other ally is alive in this battle, Yi Sang does not die
   PL: Moc końcowa wszystkich umiejętności Yi Sanga +2\nPo śmierci sojusznika pozostali sojusznicy na koniec tury zyskują na następną turę Przyspieszenie, Wzrost Mocy Ataku 1 (1 raz na turę)\nDopóki w tej walce żyje co najmniej 1 inny sojusznik, Yi Sang nie ginie
616. [Status [Choice_1040301] — nazwa] 알 수 없는 상처
   źródło: Bufs.json :: dataList[id=Choice_1040301].name
   kontekst: identyfikator statusu w tekstach: `[Choice_1040301]`
   limit: do 40 znaków
   EN: Unknown Wound
   PL: Nieznana Rana
617. [Status [Choice_1040301] — opis] 이번 턴동안 파열 10을 얻음.
   źródło: Bufs.json :: dataList[id=Choice_1040301].desc
   limit: do 120 znaków
   EN: Gain 10 Rupture for this turn.
   PL: W tej turze zyskuje Rozerwanie 10.
618. [Status [Choice_1040301] — podsumowanie] 턴동안 파열 10을 얻음
   źródło: Bufs.json :: dataList[id=Choice_1040301].summary
   limit: do 120 znaków
   EN: Gain 10 Rupture for the turn
   PL: Przez turę zyskuje Rozerwanie 10
619. [Status [TakeHpHealIncrease] — nazwa] 체력 회복 증가
   źródło: Bufs.json :: dataList[id=TakeHpHealIncrease].name
   kontekst: identyfikator statusu w tekstach: `[TakeHpHealIncrease]`
   limit: do 40 znaków
   EN: HP Healing Boost
   PL: Wzmocnienie Leczenia HP
620. [Status [TakeHpHealIncrease] — opis] 이번 턴 동안 패시브, 스킬, 코인의 효과로 회복하는 체력 +{0}0% (최대 5)
   źródło: Bufs.json :: dataList[id=TakeHpHealIncrease].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Heal +{0}0% HP from Passives, Skills, and Coin effects this turn. (Max 5)
   PL: W tej turze leczenie HP z efektów pasywek, umiejętności i monet +{0}0% (maks. 50%)
621. [Status [TakeHpHealIncrease] — podsumowanie] 체력 회복량 +{0}0%
   źródło: Bufs.json :: dataList[id=TakeHpHealIncrease].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: HP Healing +{0}0%
   PL: Leczenie HP +{0}0%
622. [Status [Choice_90104001] — nazwa] 이해
   źródło: Bufs.json :: dataList[id=Choice_90104001].name
   kontekst: identyfikator statusu w tekstach: `[Choice_90104001]`
   limit: do 40 znaków
   EN: Understanding
   PL: Zrozumienie
623. [Status [Choice_90104001] — opis] 이번 전투 시작 시 모든 속성의 E.G.O 자원+2
   źródło: Bufs.json :: dataList[id=Choice_90104001].desc
   limit: do 120 znaków
   EN: At the start of the battle, gain 2 E.G.O resources for every Affinity
   PL: Na początku tej walki zasoby E.G.O wszystkich typów +2
624. [Status [Choice_90104001] — podsumowanie] 모든 속성 E.G.O 자원 +2
   źródło: Bufs.json :: dataList[id=Choice_90104001].summary
   limit: do 120 znaków
   EN: Gain +2 E.G.O resource for all Affinities
   PL: Zasoby E.G.O wszystkich typów +2
625. [Status [Choice_9010400101] — nazwa] 각오
   źródło: Bufs.json :: dataList[id=Choice_9010400101].name
   kontekst: identyfikator statusu w tekstach: `[Choice_9010400101]`
   limit: do 40 znaków
   EN: Determined
   PL: Determinacja
626. [Status [Choice_9010400101] — opis] 이번 전투 동안 모든 인격이 최종 스킬 위력 +2
   źródło: Bufs.json :: dataList[id=Choice_9010400101].desc
   limit: do 120 znaków
   EN: All Ally Units gain +2 Skill Final Power for this battle
   PL: W tej walce wszystkie Tożsamości: moc końcowa umiejętności +2
627. [Status [Choice_9010400101] — podsumowanie] 최종 스킬 위력 +2
   źródło: Bufs.json :: dataList[id=Choice_9010400101].summary
   limit: do 120 znaków
   EN: Skill Final Power +2
   PL: Moc końcowa umiejętności +2
628. [Status [Choice_90104002] — nazwa] 회모
   źródło: Bufs.json :: dataList[id=Choice_90104002].name
   kontekst: identyfikator statusu w tekstach: `[Choice_90104002]`
   limit: do 40 znaków
   EN: Longing
   PL: Tęsknota
629. [Status [Choice_90104002] — opis] 이번 전투 동안 모든 인격이 스킬 위력 +1
   źródło: Bufs.json :: dataList[id=Choice_90104002].desc
   limit: do 120 znaków
   EN: All Ally Units gain +1 Skill Power for this battle
   PL: W tej walce wszystkie Tożsamości: moc umiejętności +1
630. [Status [Choice_90104002] — podsumowanie] 스킬 위력 +1
   źródło: Bufs.json :: dataList[id=Choice_90104002].summary
   limit: do 120 znaków
   EN: Skill Power +1
   PL: Moc umiejętności +1
631. [Status [S2Mirror2ndFloor] — nazwa] 거울의 거울 - 2층
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror2ndFloor]`
   limit: do 40 znaków
   EN: Mirror of Mirrors - F2
   PL: Lustro w Lustrze - Piętro 2
632. [Status [S2Mirror2ndFloor] — opis] 스킬 최종 위력 1 증가
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor].desc
   limit: do 120 znaków
   EN: Skill Final Power +1
   PL: Moc końcowa umiejętności +1
633. [Status [S2Mirror2ndFloor] — podsumowanie] 스킬 최종 위력 1 증가
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor].summary
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Status [S2Mirror3rdFloor] — nazwa] 거울의 거울 - 3층
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror3rdFloor]`
   limit: do 40 znaków
   EN: Mirror of Mirrors - F3
   PL: Lustro w Lustrze - Piętro 3
635. [Status [S2Mirror3rdFloor] — opis] 스킬 최종 위력 1 증가\n공격 레벨 3 증가
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +1\nSkill Offense Level +3
   PL: Moc końcowa umiejętności +1\nPoziom ataku +3
636. [Status [S2Mirror3rdFloor] — podsumowanie] 스킬 최종 위력 1 증가. 공격 레벨 3 증가.
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor].summary
   limit: do 120 znaków
   EN: Skill Final Power +1; Skill Offense Level +3
   PL: Moc końcowa umiejętności +1. Poziom ataku +3.
637. [Status [S2Mirror4thFloor] — nazwa] 거울의 거울 - 4층
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror4thFloor]`
   limit: do 40 znaków
   EN: Mirror of Mirrors - F4
   PL: Lustro w Lustrze - Piętro 4
638. [Status [S2Mirror4thFloor] — opis] 스킬 최종 위력 1 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +1\nSkill Offense Level +3\nSkill Base Power +1
   PL: Moc końcowa umiejętności +1\nPoziom ataku +3\nMoc bazowa umiejętności +1
639. [Status [S2Mirror4thFloor] — podsumowanie] 스킬 최종 위력 1 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가.
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor].summary
   limit: do 120 znaków
   EN: Skill Final Power +1; Skill Offense Level +3; Skill Base Power +1
   PL: Moc końcowa umiejętności +1. Poziom ataku +3. Moc bazowa umiejętności +1.
640. [Status [S2Mirror5thFloor] — nazwa] 거울의 거울 - 5층
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror5thFloor]`
   limit: do 40 znaków
   EN: Mirror of Mirrors - F5
   PL: Lustro w Lustrze - Piętro 5
641. [Status [S2Mirror5thFloor] — opis] 스킬 최종 위력 1 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +1\nSkill Offense Level +3\nSkill Base Power +1\nSkill Plus Coin Power +2\nSkill Minus Coin Power -2
   PL: Moc końcowa umiejętności +1\nPoziom ataku +3\nMoc bazowa umiejętności +1\nMoc monety dodatniej umiejętności +2\nMoc monety ujemnej umiejętności -2
642. [Status [S2Mirror5thFloor] — podsumowanie] 스킬 최종 위력 1 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor].summary
   limit: do 160 znaków
   EN: Skill Final Power +1; Skill Offense Level +3; Skill Base Power +1; Skill Plus Coin Power +2; Skill Minus Coin Power -2
   PL: Moc końcowa umiejętności +1. Poziom ataku +3. Moc bazowa umiejętności +1. Moc monety dodatniej +2. Moc monety ujemnej -2.
643. [Status [SkillPowerUp] — nazwa] 기본 위력 증가
   źródło: Bufs.json :: dataList[id=SkillPowerUp].name
   kontekst: identyfikator statusu w tekstach: `[SkillPowerUp]`
   limit: do 40 znaków
   EN: Base Power Up
   PL: Wzrost Mocy Bazowej
644. [Status [SkillPowerUp] — opis] 스킬 기본 위력 {0}만큼 증가
   źródło: Bufs.json :: dataList[id=SkillPowerUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Base Power +{0} for this turn.
   PL: Moc bazowa umiejętności +{0}
645. [Status [SkillPowerUp] — podsumowanie] 스킬 기본 위력 {0}만큼 증가
   źródło: Bufs.json :: dataList[id=SkillPowerUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Base Power +{0}
   PL: Moc bazowa umiejętności +{0}
646. [Status [MaxHpMultiplier] — nazwa] 최대 체력 증가
   źródło: Bufs.json :: dataList[id=MaxHpMultiplier].name
   kontekst: identyfikator statusu w tekstach: `[MaxHpMultiplier]`
   limit: do 40 znaków
   EN: Max HP Up
   PL: Wzrost Maks. HP
647. [Status [MaxHpMultiplier] — opis] 최대 체력 {0}0만큼 증가
   źródło: Bufs.json :: dataList[id=MaxHpMultiplier].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Increase Max HP by {0}0
   PL: Maks. HP +{0}0
648. [Status [MaxHpMultiplier] — podsumowanie] 최대 체력 {0}0만큼 증가
   źródło: Bufs.json :: dataList[id=MaxHpMultiplier].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Max HP +{0}0
   PL: Maks. HP +{0}0
649. [Status [StickCoinHeadAndTailToMaxPer] — nazwa] 맞물린 가능성
   źródło: Bufs.json :: dataList[id=StickCoinHeadAndTailToMaxPer].name
   kontekst: identyfikator statusu w tekstach: `[StickCoinHeadAndTailToMaxPer]`
   limit: do 40 znaków
   EN: Meshed Possibilities
   PL: Zazębiające się Możliwości
650. [Status [StickCoinHeadAndTailToMaxPer] — opis] 세 번째 턴마다 사용하는 아군 인격 스킬의 코인 결과가 종류에 따라 전부 앞면 혹은 뒷면으로 결정됨
   źródło: Bufs.json :: dataList[id=StickCoinHeadAndTailToMaxPer].desc
   limit: do 140 znaków
   EN: Every three turns, all Coins on each skill used by allies land on the same side depending on the Coin's type
   PL: Co trzecią turę wyniki wszystkich monet umiejętności sojuszniczych Tożsamości, zależnie od rodzaju, to same orły lub same reszki
651. [Status [StickCoinHeadAndTailToMaxPer] — podsumowanie] 세 번째 턴마다 전부 코인 종류에 따라 앞면 혹은 뒷면이 됨
   źródło: Bufs.json :: dataList[id=StickCoinHeadAndTailToMaxPer].summary
   limit: do 120 znaków
   EN: Every 3 turns, all Coins land on the same side based on the type
   PL: Co trzecią turę same orły lub reszki, zależnie od rodzaju monety
652. [Status [RemoveBreakSection] — nazwa] 굳센 정신
   źródło: Bufs.json :: dataList[id=RemoveBreakSection].name
   kontekst: identyfikator statusu w tekstach: `[RemoveBreakSection]`
   limit: do 40 znaków
   EN: Stalwart Spirit
   PL: Niezłomny Duch
653. [Status [RemoveBreakSection] — opis] 아군 인격의 첫 번째 흐트러짐 구간을 무효로 함
   źródło: Bufs.json :: dataList[id=RemoveBreakSection].desc
   limit: do 120 znaków
   EN: The 1st stagger thresholds of allies are nullified
   PL: Unieważnia pierwszy próg przełamania sojuszniczej Tożsamości
654. [Status [RemoveBreakSection] — podsumowanie] 첫 흐트러짐 구간을 무효로 함
   źródło: Bufs.json :: dataList[id=RemoveBreakSection].summary
   limit: do 120 znaków
   EN: Nullify 1st stagger threshold
   PL: Unieważnia pierwszy próg przełamania
655. [Status [KCorpSerum] — nazwa] K사 앰플
   źródło: Bufs.json :: dataList[id=KCorpSerum].name
   kontekst: identyfikator statusu w tekstach: `[KCorpSerum]`
   limit: do 40 znaków
   EN: K Corp Ampule
   PL: Ampułka K Corp.
656. [Status [KCorpSerum] — opis] 턴 시작 시 4 미만이면, 최대 체력의 ({0} X 5) %만큼 체력 회복.\n수치가 4 이상이면, 사망
   źródło: Bufs.json :: dataList[id=KCorpSerum].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Turn Start: At less than 4 Count, heal by ({0} * 5)% of Max HP\nAt 4+ Count, the unit dies
   PL: Jeśli na początku tury poniżej 4, odzyskuje HP równe ({0} X 5)% maks. HP.\nPrzy wartości 4 lub więcej umiera
657. [Status [Talisman] — nazwa] 부적
   źródło: Bufs.json :: dataList[id=Talisman].name
   kontekst: identyfikator statusu w tekstach: `[Talisman]`
   limit: do 40 znaków
   EN: Talisman
   PL: Talizman
658. [Status [Talisman] — opis] 최댓값 : 6\n- 공격 적중 시 대상의 파열 횟수를 1 소모하여 (수치/2)만큼 파열 부여 (파열 횟수를 소모한 경우 최소 1 부여. 소수점 버림)\n- 피격 시 (수치/2)만큼 파열을 얻고 수치 1 감소 (최소 1 얻음, 소수점 버림)\n- 턴 종료 시 수치가 6 이상이면, 부적을 전부 소모하고 수치만큼 고정 피해를 받음
   źródło: Bufs.json :: dataList[id=Talisman].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 6\nOn Hit, consume 1 Rupture Count on target to inflict (Stack / 2) Rupture (inflicts at least 1 Rupture if Rupture Count was consumed; rounded down)\nWhen hit, gain (Stack / 2) Rupture and lose 1 Stack (gain at least 1 Rupture; rounded down)\nTurn End: at 6+ Stack, remove all Talisman on self and take fixed damage by Stack
   PL: Maks. wartość: 6\n- Przy trafieniu zużywa 1 punkt licznika Rozerwania celu i nakłada Rozerwanie równe (wartość/2) (co najmniej 1, jeśli zużyto licznik; z zaokrągleniem w dół)\n- Po otrzymaniu trafienia zyskuje Rozerwanie równe (wartość/2), a wartość spada o 1 (co najmniej 1; z zaokrągleniem w dół)\n- Na koniec tury, jeśli wartość wynosi co najmniej 6, zużywa wszystkie Talizmany i otrzymuje stałe obrażenia równe wartości
659. [Status [Talisman] — podsumowanie] 공격 적중 시 파열 횟수를 소모하여 파열 부여, 피격 시 파열 얻고 수치 1 감소
   źródło: Bufs.json :: dataList[id=Talisman].summary
   limit: do 130 znaków
   EN: On Hit, consume Rupture Count on target to inflict Rupture; when hit, gain Rupture and lose 1 Stack
   PL: Przy trafieniu zużywa licznik Rozerwania celu, by nałożyć Rozerwanie; po przyjęciu ciosu zyskuje Rozerwanie, a wartość spada o 1
660. [Status [S2Mirror2ndFloor_Hard] — nazwa] 거울의 거울 어려움 - 2층
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor_Hard].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror2ndFloor_Hard]`
   limit: do 40 znaków
   EN: Mirror of Mirrors Hard - F2
   PL: Lustro w Lustrze, trudny - Piętro 2
661. [Status [S2Mirror2ndFloor_Hard] — opis] 스킬 최종 위력 1 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor_Hard].desc
   (powtórzenie elementu 641 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Status [S2Mirror2ndFloor_Hard] — podsumowanie] 스킬 최종 위력 1 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror2ndFloor_Hard].summary
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Status [S2Mirror3rdFloor_Hard] — nazwa] 거울의 거울 어려움 - 3층
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor_Hard].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror3rdFloor_Hard]`
   limit: do 40 znaków
   EN: Mirror of Mirrors Hard - F3
   PL: Lustro w Lustrze, trudny - Piętro 3
664. [Status [S2Mirror3rdFloor_Hard] — opis] 스킬 최종 위력 2 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor_Hard].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +2\nSkill Offense Level +3\nSkill Base Power +1\nSkill Plus Coin Power +2\nSkill Minus Coin Power -2
   PL: Moc końcowa umiejętności +2\nPoziom ataku +3\nMoc bazowa umiejętności +1\nMoc monety dodatniej umiejętności +2\nMoc monety ujemnej umiejętności -2
665. [Status [S2Mirror3rdFloor_Hard] — podsumowanie] 스킬 최종 위력 2 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror3rdFloor_Hard].summary
   limit: do 160 znaków
   EN: Skill Final Power +2; Skill Offense Level +3; Skill Base Power +1; Skill Plus Coin Power +2; Skill Minus Coin Power -2
   PL: Moc końcowa umiejętności +2. Poziom ataku +3. Moc bazowa umiejętności +1. Moc monety dodatniej +2. Moc monety ujemnej -2.
666. [Status [S2Mirror4thFloor_Hard] — nazwa] 거울의 거울 어려움 - 4층
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor_Hard].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror4thFloor_Hard]`
   limit: do 40 znaków
   EN: Mirror of Mirrors Hard - F4
   PL: Lustro w Lustrze, trudny - Piętro 4
667. [Status [S2Mirror4thFloor_Hard] — opis] 스킬 최종 위력 3 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor_Hard].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +3\nSkill Offense Level +3\nSkill Base Power +1\nSkill Plus Coin Power +2\nSkill Minus Coin Power -2
   PL: Moc końcowa umiejętności +3\nPoziom ataku +3\nMoc bazowa umiejętności +1\nMoc monety dodatniej umiejętności +2\nMoc monety ujemnej umiejętności -2
668. [Status [S2Mirror4thFloor_Hard] — podsumowanie] 스킬 최종 위력 3 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror4thFloor_Hard].summary
   limit: do 160 znaków
   EN: Skill Final Power +3; Skill Offense Level +3; Skill Base Power +1; Skill Plus Coin Power +2; Skill Minus Coin Power -2
   PL: Moc końcowa umiejętności +3. Poziom ataku +3. Moc bazowa umiejętności +1. Moc monety dodatniej +2. Moc monety ujemnej -2.
669. [Status [S2Mirror5thFloor_Hard] — nazwa] 거울의 거울 어려움 - 5층
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor_Hard].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror5thFloor_Hard]`
   limit: do 40 znaków
   EN: Mirror of Mirrors Hard - F5
   PL: Lustro w Lustrze, trudny - Piętro 5
670. [Status [S2Mirror5thFloor_Hard] — opis] 스킬 최종 위력 5 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor_Hard].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Final Power +5\nSkill Offense Level +3\nSkill Base Power +1\nSkill Plus Coin Power +2\nSkill Minus Coin Power -2
   PL: Moc końcowa umiejętności +5\nPoziom ataku +3\nMoc bazowa umiejętności +1\nMoc monety dodatniej umiejętności +2\nMoc monety ujemnej umiejętności -2
671. [Status [S2Mirror5thFloor_Hard] — podsumowanie] 스킬 최종 위력 5 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror5thFloor_Hard].summary
   limit: do 160 znaków
   EN: Skill Final Power +5; Skill Offense Level +3; Skill Base Power +1; Skill Plus Coin Power +2; Skill Minus Coin Power -2
   PL: Moc końcowa umiejętności +5. Poziom ataku +3. Moc bazowa umiejętności +1. Moc monety dodatniej +2. Moc monety ujemnej -2.
672. [Status [S2Mirror1stFloor_Hard] — nazwa] 거울의 거울 어려움 - 1층
   źródło: Bufs.json :: dataList[id=S2Mirror1stFloor_Hard].name
   kontekst: identyfikator statusu w tekstach: `[S2Mirror1stFloor_Hard]`
   limit: do 40 znaków
   EN: Mirror of Mirrors Hard - F1
   PL: Lustro w Lustrze, trudny - Piętro 1
673. [Status [S2Mirror1stFloor_Hard] — opis] 스킬 최종 위력 1 증가\n공격 레벨 3 증가\n스킬 기본 위력 1 증가\n스킬 더하기 코인 위력 2 증가\n스킬 빼기 코인 위력 2 감소
   źródło: Bufs.json :: dataList[id=S2Mirror1stFloor_Hard].desc
   (powtórzenie elementu 641 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Status [S2Mirror1stFloor_Hard] — podsumowanie] 스킬 최종 위력 1 증가. 공격 레벨 3 증가. 스킬 기본 위력 1 증가. 스킬 더하기 코인 위력 2 증가. 스킬 빼기 코인 위력 2 감소.
   źródło: Bufs.json :: dataList[id=S2Mirror1stFloor_Hard].summary
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Status [MentalSystemResultIncrease_Typo] — nazwa] 정신력 회복 효율
   źródło: Bufs.json :: dataList[id=MentalSystemResultIncrease_Typo].name
   kontekst: identyfikator statusu w tekstach: `[MentalSystemResultIncrease_Typo]`
   limit: do 40 znaków
   EN: SP Heal Efficiency
   PL: Skuteczność Odzyskiwania Poczytalności
676. [Status [MentalSystemResultIncrease_Typo] — opis] 인격의 기본 정신력 증가 조건에 의한 정신력 회복량
   źródło: Bufs.json :: dataList[id=MentalSystemResultIncrease_Typo].desc
   limit: do 120 znaków
   EN: Amount of SP healed due to the Identity's 'Base factors increasing Sanity(SP)'
   PL: Ilość Poczytalności odzyskiwanej dzięki podstawowym warunkom wzrostu Poczytalności Tożsamości
677. [Status [MentalSystemResultDecrease_Typo] — nazwa] 정신력 감소 효율
   źródło: Bufs.json :: dataList[id=MentalSystemResultDecrease_Typo].name
   kontekst: identyfikator statusu w tekstach: `[MentalSystemResultDecrease_Typo]`
   limit: do 40 znaków
   EN: SP Loss Efficiency
   PL: Skuteczność Utraty Poczytalności
678. [Status [MentalSystemResultDecrease_Typo] — opis] 인격의 기본 정신력 감소 조건에 의한 정신력 감소량
   źródło: Bufs.json :: dataList[id=MentalSystemResultDecrease_Typo].desc
   limit: do 120 znaków
   EN: Amount of SP lost due to the Identity's 'Base factors decreasing Sanity(SP)'
   PL: Ilość Poczytalności traconej przez podstawowe warunki spadku Poczytalności Tożsamości
679. [Status [DuelDeclaration] — nazwa] 결투 선포
   źródło: Bufs.json :: dataList[id=DuelDeclaration].name
   kontekst: identyfikator statusu w tekstach: `[DuelDeclaration]`
   limit: do 40 znaków
   EN: Declared Duel
   PL: Wyzwanie na Pojedynek
680. [Status [DuelDeclaration] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1, 공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회) 부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: Bufs.json :: dataList[id=DuelDeclaration].desc
   limit: do 410 znaków
   EN: In a clash between the unit that inflicted Declared Duel and the unit with the status, the declarer has +1 Clash Power, and gains 1 Haste next turn after a successful attack. (4 times per turn) Effect lifted when the unit that declared duel declares it on a different target. Replaced when another unit declares a duel.
   PL: Gdy postać, która nałożyła Wyzwanie na Pojedynek, jest w starciu z celem tego efektu: siła starcia +1; po trafieniu atakiem zyskuje na następną turę Przyspieszenie 1. (Maks. 4 razy na turę) Efekt znika, gdy nakładający nałoży go na inny cel. Wyzwanie od innej postaci zastępuje dotychczasowe.
681. [Status [Aggro] — nazwa] 도발치
   źródło: Bufs.json :: dataList[id=Aggro].name
   kontekst: identyfikator statusu w tekstach: `[Aggro]`
   limit: do 40 znaków
   EN: Aggro
   PL: Prowokacja
682. [Status [Aggro] — opis] 집중 전투에서 도발치가 높은 슬롯일수록 적에게 공격 받을 확률이 증가함
   źródło: Bufs.json :: dataList[id=Aggro].desc
   limit: do 130 znaków
   EN: In focused encounters, slots with higher Aggro values are more likely to be targeted by enemies.
   PL: W skupionej walce sloty z wyższą Prowokacją częściej stają się celem ataków wroga
683. [Status [BurstVulnerable] — nazwa] 파열 취약
   źródło: Bufs.json :: dataList[id=BurstVulnerable].name
   kontekst: identyfikator statusu w tekstach: `[BurstVulnerable]`
   limit: do 40 znaków
   EN: Rupture Fragility
   PL: Podatność na Rozerwanie
684. [Status [BurstVulnerable] — opis] 이번 턴 동안 파열 효과로 받는 피해 {0} 증가
   źródło: Bufs.json :: dataList[id=BurstVulnerable].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0} damage from Rupture effects this turn.
   PL: W tej turze obrażenia otrzymywane od efektu Rozerwania +{0}
685. [Status [EmergencyFeed] — nazwa] 긴급 영양 보급
   źródło: Bufs.json :: dataList[id=EmergencyFeed].name
   kontekst: identyfikator statusu w tekstach: `[EmergencyFeed]`
   limit: do 40 znaków
   EN: Emergency Nutrient Supply
   PL: Awaryjne Uzupełnienie Składników
686. [Status [EmergencyFeed] — opis] 턴 종료 시 총 회복한 양이 자신의 체력 15% 이상이면, 다음 턴에 몸통 부위 회복.
   źródło: Bufs.json :: dataList[id=EmergencyFeed].desc
   limit: do 140 znaków
   EN: At the end of the turn, if this unit has healed 15% of Max HP or more, the body is restored next turn.
   PL: Jeśli do końca tury łączne leczenie wyniosło co najmniej 15% HP tej jednostki, w następnej turze odzyskuje Tułów.
687. [Status [Bullet_Crab] — nazwa] 오래된 게딱지 탄
   źródło: Bufs.json :: dataList[id=Bullet_Crab].name
   kontekst: identyfikator statusu w tekstach: `[Bullet_Crab]`
   limit: do 40 znaków
   EN: Molted Shell Shot
   PL: Pocisk ze Starej Skorupy
688. [Status [Bullet_Crab] — opis] 특정 스킬 사용 시 오래된 게딱지 탄이 소모됨
   źródło: Bufs.json :: dataList[id=Bullet_Crab].desc
   limit: do 120 znaków
   EN: Resource used by certain skills for additional effects.
   PL: Przy użyciu określonych umiejętności zużywany jest Pocisk ze starej skorupy
689. [Status [SinkingVulnerable] — nazwa] 침잠 취약
   źródło: Bufs.json :: dataList[id=SinkingVulnerable].name
   kontekst: identyfikator statusu w tekstach: `[SinkingVulnerable]`
   limit: do 40 znaków
   EN: Sinking Fragility
   PL: Podatność na Zatonięcie
690. [Status [SinkingVulnerable] — opis] 이번 턴 동안 침잠 효과로 받는 피해 +{0}
   źródło: Bufs.json :: dataList[id=SinkingVulnerable].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take +{0} damage from Sinking effects this turn.
   PL: W tej turze obrażenia otrzymywane od efektu Zatonięcia +{0}
691. [Status [BurstProtection] — nazwa] 파열 보호
   źródło: Bufs.json :: dataList[id=BurstProtection].name
   kontekst: identyfikator statusu w tekstach: `[BurstProtection]`
   limit: do 40 znaków
   EN: Rupture Protection
   PL: Ochrona przed Rozerwaniem
692. [Status [BurstProtection] — opis] 이번 턴 동안 파열 효과로 받는 피해 -{0}
   źródło: Bufs.json :: dataList[id=BurstProtection].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take -{0} damage from Rupture effects this turn.
   PL: W tej turze obrażenia otrzymywane od efektu Rozerwania -{0}
693. [Status [PseudoLastBoss_KingCrap] — nazwa] 분.게
   źródło: Bufs.json :: dataList[id=PseudoLastBoss_KingCrap].name
   kontekst: identyfikator statusu w tekstach: `[PseudoLastBoss_KingCrap]`
   limit: do 40 znaków
   EN: Crab Rage
   PL: Wk.Krab
694. [Status [PseudoLastBoss_KingCrap] — opis] 매 턴 시작 시 자신을 제외한 모든 아군 게에게 공격 위력 증가 1 부여하고, 소라가 파괴되지 않았으면, 보호 2를 얻음.\n스킬 사용시 대상의 정신력 5 감소.\n체력이 50% 미만이 되면 모든 부위가 공격 위력 증가 2, 취약 2를 얻음
   źródło: Bufs.json :: dataList[id=PseudoLastBoss_KingCrap].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, apply Attack Power Up to all other allied crabs, and gain 2 Protection if its Shell isn't broken.\n-5 SP to target when using a skill.\nAt 50%- HP, every part gains 2 Attack Power Up and 2 Fragile.
   PL: Na początku każdej tury nakłada na wszystkie pozostałe sojusznicze kraby Wzrost Mocy Ataku 1, a jeśli muszla nie została zniszczona, zyskuje Ochronę 2.\nPrzy użyciu umiejętności Poczytalność celu -5.\nGdy HP spadnie poniżej 50%, wszystkie części zyskują Wzrost Mocy Ataku 2 i Podatność 2
695. [Status [ChargeForceField] — nazwa] 충전 역장
   źródło: Bufs.json :: dataList[id=ChargeForceField].name
   kontekst: identyfikator statusu w tekstach: `[ChargeForceField]`
   limit: do 40 znaków
   EN: Charge Barrier
   PL: Pole Siłowe Ładunku
696. [Status [ChargeForceField] — opis] - ({0} x 3)만큼 보호막을 얻음.\n- ({0} x 3)만큼 보호막을 잃으면, 충전 역장 1 감소.\n- (효과가 부여된 대상이 W사 직원이면, 보호막 계수가 3 대신 5로 적용됨)\n- 턴 종료 시 충전 횟수를 충전 역장 수치만큼 얻고, 충전 역장과 충전 역장 효과로 얻는 보호막 소멸.
   źródło: Bufs.json :: dataList[id=ChargeForceField].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Gain ({0} x 3) Shield.\n- Lose 1 Charge Barrier # after losing ({0} x 3) Shield.\n- (If the unit is a W Corp. employee, ALL Charge Barrier effects activate at ({0} x 5) instead of at ({0} x 3))\n- Turn End: Gain a Charge Count for each Charge Barrier #, and Charge Barrier and Shield Gained from Charge Barrier expire completely next turn
   PL: - Zyskuje Tarczę równą ({0} x 3).\n- Po utracie ({0} x 3) Tarczy Pole Siłowe Ładunku maleje o 1.\n- (jeśli efekt ma pracownik W Corp., współczynnik Tarczy wynosi 5 zamiast 3)\n- Na koniec tury licznik Ładunku rośnie o wartość Pola Siłowego Ładunku, a Pole Siłowe Ładunku i zyskana z niego Tarcza znikają.
697. [Status [SlashResultUp] — nazwa] 참격 위력 증가
   źródło: Bufs.json :: dataList[id=SlashResultUp].name
   kontekst: identyfikator statusu w tekstach: `[SlashResultUp]`
   limit: do 40 znaków
   EN: Slash Power Up
   PL: Wzrost Mocy Cięcia
698. [Status [SlashResultUp] — opis] 이번 턴 동안 참격 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=SlashResultUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash Skill Final Power +{0} for this turn.
   PL: W tej turze moc końcowa umiejętności typu Cięcie +{0}
699. [Status [SlashResultUp] — podsumowanie] 참격 속성 스킬의 최종 위력 +{0}
   źródło: Bufs.json :: dataList[id=SlashResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slash Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Cięcie +{0}
700. [Status [RailBuffForLine2_A_ENEMY] — nazwa] 순환
   źródło: Bufs.json :: dataList[id=RailBuffForLine2_A_ENEMY].name
   kontekst: identyfikator statusu w tekstach: `[RailBuffForLine2_A_ENEMY]`
   limit: do 40 znaków
   EN: Cycle
   PL: Obieg
