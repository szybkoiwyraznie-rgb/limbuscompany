# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleHint` · elementów: 5

1. [AI · content] 거울던전 보상 수령 시에는 엔케팔린 모듈이 필요합니다.
   źródło: BattleHint.json :: dataList[id=1].content
   EN: It costs Enkephalin Modules to claim rewards after completing a Mirror Dungeon expedition.
   PL: Odebranie nagród po ukończeniu Lochu Lustra wymaga zużycia Modułów Enkefaliny.

2. [AI · content] 흐트러짐 구간까지 체력이 소모되면, 공격 유형 내성이 취약으로 변경되고 다음 턴까지 행동하지 않습니다.
   źródło: BattleHint.json :: dataList[id=21].content
   EN: When a character’s health falls below the Stagger Threshold, they become vulnerable to all attacks and can’t act until the end of the following turn.
   PL: Gdy PŻ spadną poniżej progu Przełamania, odporności fizyczne stają się Podatne, a postać traci możliwość działania do końca kolejnej tury.

3. [AI · content] 흐트러짐 상태에서 다음 흐트러짐 구간까지 피해를 준다면 추가 피해를 줍니다.
   źródło: BattleHint.json :: dataList[id=31].content
   EN: If a Staggered character’s HP falls below the next Stagger Threshold, they’ll take extra damage.
   PL: Jeśli PŻ Przełamanej postaci spadną poniżej kolejnego progu Przełamania, otrzyma ona dodatkowe obrażenia.

4. [AI · content] 흐트러짐 상태에서 다음 흐트러짐 구간까지 피해를 준다면, 더 강한 추가 피해를 줄 수 있습니다.
   źródło: BattleHint_AbnorBattle.json :: dataList[id=6].content
   EN: If a Staggered character’s health falls below the next Stagger Threshold, they’ll take extra damage.
   PL: Przebicie kolejnego progu Przełamania na już Przełamanym celu zadaje jeszcze dotkliwsze obrażenia dodatkowe.

5. [AI · content] 흐트러짐 상태에서 다음 흐트러짐 구간까지 피해를 준다면, 더 강한 추가 피해를 줄 수 있습니다.
   źródło: BattleHint_NormalBattle.json :: dataList[id=4].content
   EN: If a Staggered character’s health falls below the next Stagger Threshold, they’ll take extra damage.
   PL: Przebicie kolejnego progu Przełamania na już Przełamanym celu zadaje jeszcze dotkliwsze obrażenia dodatkowe.
