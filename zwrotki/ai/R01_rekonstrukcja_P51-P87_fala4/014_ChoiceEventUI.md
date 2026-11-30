# Zwrotka AI R01 — rekonstrukcja wpisów AI spoza zwrotek P01–P50 (P51–P87, fala 4, poprawki E-015…E-084) ze stanu 3f937e4

Zwrotka AI z wypełnionymi `PL:` (eksport `--tryb ai`). Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `ChoiceEventUI` · elementów: 5

1. [AI · content] 모든 속성
   źródło: ChoiceEventUI.json :: dataList[id=all_attribute].content
   EN: All Affinities
   PL: Wszystkie Afiniczności

2. [AI · content] 예상 확률 : {0}
   źródło: ChoiceEventUI.json :: dataList[id=event_expected_success_rate_format].content
   EN: Predicted Odds: {0}
   PL: Przewidywane szanse: {0}

3. [AI · content] <color=#f8c200>유리</color> 판정
   źródło: ChoiceEventUI.json :: dataList[id=event_judgement_above].content
   EN: <color=#f8c200>Advantage</color>
   PL: Test <color=#f8c200>korzystny</color>

4. [AI · content] <color=#e30000>불리</color> 판정
   źródło: ChoiceEventUI.json :: dataList[id=event_judgement_below].content
   EN: <color=#e30000>Disadvantage</color>
   PL: Test <color=#e30000>niekorzystny</color>

5. [AI · content] 판정을 진행할 인격을 선택하세요.
   źródło: ChoiceEventUI.json :: dataList[id=event_select_personality_to_proceed_judgement].content
   EN: Choose an Identity to perform the check with:
   PL: Wybierz Tożsamość, która wykona test:
