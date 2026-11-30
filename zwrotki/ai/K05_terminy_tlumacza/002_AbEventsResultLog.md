# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEventsResultLog` · elementów: 8

1. [AI · content] <color=#ebcaa2>[{0}]</color>가 흐트러짐 손상, 진동 폭발로 받는 흐트러짐을 2배로 받음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_failure_3].content ; dataList[id=816401_success_3].content
   EN: Double the amount of Stagger threshold raised, including the said effect from Tremor Burst, for <color=#ebcaa2>[{0}]</color>
   PL: Podwaja wielkość podniesienia progu Przełamania, wliczając w to wspomniany efekt od wybuchu Wstrząsu, dla <color=#ebcaa2>[{0}]</color>

2. [AI · content] <color=#ebcaa2>요정 부위가 흐트러짐 상태가 됨</color>
   źródło: AbEventsResultLog-a1c9p1.json :: dataList[id=130801_success_1].content
   EN: <color=#ebcaa2>Fairy is Staggered!</color>
   PL: <color=#ebcaa2>Wróżka popada w Przełamanie!</color>

3. [AI · content] <color=#ebcaa2>[{0}]가 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=800105_whitesnow_success_1_2].content ; dataList[id=803001_cromer_success_1_1].content
   EN: <color=#ebcaa2>[{0}] got Staggered!</color>
   PL: <color=#ebcaa2>[{0}] wpada w Przełamanie!</color>

4. [AI · content] <color=#ebcaa2>[{0}] 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=851001_cryingtoad_success_1_1].content ; dataList[id=851901_kqe_success_1_2].content ; dataList[id=852701_statue_failure_1_3].content ; dataList[id=852701_statue_success_1_1].content
   EN: <color=#ebcaa2>[{0}] got Staggered!</color>
   PL: <color=#ebcaa2>[{0}] wpada w Przełamanie!</color>

5. [AI · content] <color=#ebcaa2>{0}가 흐트러짐 상태가 됨</color>
   źródło: AbEventsResultLog_Refraction2.json :: dataList[id=854501_success_1_1].content
   EN: <color=#ebcaa2>{0} is Staggered</color>
   PL: <color=#ebcaa2>{0} popada w Przełamanie</color>

6. [AI · content] <color=#ebcaa2>요정 흐트러짐 상태가 됨</color>
   źródło: AbEventsResultLog_Refraction2.json :: dataList[id=854901_success_1_1].content
   EN: <color=#ebcaa2>Fairy is Staggered!</color>
   PL: <color=#ebcaa2>Wróżka popada w Przełamanie!</color>

7. [AI · content] - 자신의 첫번째 흐트러짐 구간 삭제
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=955601_1_3].content ; dataList[id=956701_1_3].content
   EN: - Remove the first Stagger Threshold
   PL: - Usuwa pierwszy próg Przełamania

8. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘현재’ 패시브의 두 번째 효과인\n\n‘나생접의 현재 상태 전용 스킬 ‘파사’의 최종 위력 증가, 마지막 코인 적중 시 흐트러짐 피해’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956501_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Present" Passive:\n"Butterfly of Entangled Lives's 'In the Present'-exclusive Skill 'Smite the Wicked' gains Final Power and its final Coin raises Stagger Threshold On Hit"
   PL: W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Present":\n"Umiejętność 'Smite the Wicked', ekskluzywna dla stanu 'In the Present' Butterfly of Entangled Lives, zyskuje Moc Końcową, a jej ostatnia Moneta podnosi próg Przełamania przy trafieniu"
