# Zwrotka AI K14 — angielskie nazwy jednostek i Umiejętności w tekstach AI (E-104)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K14_nazwy_jednostek.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 2

1. [AI · name] 참선
   źródło: BattleKeywords.json :: dataList[id=Zazen].name
   EN: Dhyāna
   PL: Medytacja

2. [AI · desc] - 흉탄의 사수 표적이 됨\n- 턴 종료시 제거됨
   źródło: BattleKeywords_Refraction5.json :: dataList[id=FellBulletMark].desc
   EN: - Targeted by Der Fluchschütze\n- Expires at Turn End
   PL: - Staje się celem Strzelca Przeklętej Kuli\n- Znika na koniec tury
