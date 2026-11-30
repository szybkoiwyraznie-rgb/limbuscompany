# Zwrotka AI K10 — angielskie nazwy własne w tekstach AI i Mżawka → Ślepy Deszcz

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K10_angielskie_nazwy_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 3

1. [AI · desc] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy na Piętnie Głębin na koniec tury otrzymują obrażenia stałe równe 5% HP i zyskują 3 Uszkodzenia Nerwów\n- Morskie Koszmary na Piętnie Głębin znacznie zwiększają nakładane na Grzeszników Uszkodzenia Nerwów\n- Z każdą turą wpływy Piętna Głębin rozszerzają się na Grzeszników\n· 1. stopień: terytorium Morskich Koszmarów\n· 2. stopień: 2 Grzeszników z przodu\n· 3. stopień: 5 Grzeszników z przodu\n· 4. stopień: wszyscy Grzesznicy

2. [AI · desc] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą wpływy Piętna Głębin rozszerzają się na Grzeszników.\n- 1. stopień: terytorium Morskich Koszmarów\n- 2. stopień: 2 Grzeszników z przodu\n- 3. stopień: 5 Grzeszników z przodu\n- 4. stopień: wszyscy Grzesznicy

3. [AI · name] 시테러 동화
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   EN: Sea Terror Assimilation
   PL: Asymilacja Morskiego Koszmaru
