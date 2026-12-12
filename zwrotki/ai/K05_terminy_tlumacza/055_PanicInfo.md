# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `PanicInfo` · elementów: 6

1. [AI · panicName] 현상된 기억
   źródło: PanicInfo-exme.json :: dataList[id=1096].panicName
   EN: Developed Memories
   PL: Wywołane wspomnienia

2. [AI · lowMoraleDescription] [Combustion]이 있는 적에게 가하는 피해량 -5%\n[Vibration]이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: PanicInfo-walpu10.json :: dataList[id=1123].lowMoraleDescription
   EN: Deal -5% damage to enemies that have [Combustion]\n+5% to Stagger Threshold raised against enemies that have [Vibration]
   PL: Zadawane obrażenia wrogom z [Combustion] -5%\nObrażenia Przełamania przeciw wrogom z [Vibration] +5%

3. [AI · panicDescription] [Combustion]이 있는 적에게 가하는 피해량 -10%\n[Vibration]이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: PanicInfo-walpu10.json :: dataList[id=1123].panicDescription
   EN: Deal -10% damage to enemies that have [Combustion]\n+10% to Stagger Threshold raised against enemies that have [Vibration]
   PL: Zadawane obrażenia wrogom z [Combustion] -10%\nObrażenia Przełamania przeciw wrogom z [Vibration] +10%

4. [AI · lowMoraleDescription] 크리티컬 피해량 -5%\n[Vibration]이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: PanicInfo-walpu10.json :: dataList[id=1124].lowMoraleDescription
   EN: Deal -5% damage on Critical Hit\n+5% to Stagger Threshold raised against enemies that have [Vibration]
   PL: Obrażenia krytyczne -5%\nObrażenia Przełamania przeciw wrogom z [Vibration] +5%

5. [AI · panicDescription] 크리티컬 피해량 -10%\n[Vibration]이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: PanicInfo-walpu10.json :: dataList[id=1124].panicDescription
   EN: Deal -10% damage on Critical Hit\n+10% to Stagger Threshold raised against enemies that have [Vibration]
   PL: Obrażenia krytyczne -10%\nObrażenia Przełamania przeciw wrogom z [Vibration] +10%

6. [AI · panicDescription] 턴 시작 시 흐트러짐
   źródło: PanicInfo.json :: dataList[id=1011].panicDescription
   EN: Turn Start: Become staggered
   PL: Początek Tury: wpada w Przełamanie
