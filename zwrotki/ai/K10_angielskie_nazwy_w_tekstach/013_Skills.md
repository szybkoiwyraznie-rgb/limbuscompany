# Zwrotka AI K10 — angielskie nazwy własne w tekstach AI i Mżawka → Ślepy Deszcz

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K10_angielskie_nazwy_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 15

1. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

2. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염 나방이 사용하는 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

3. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=132005].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=132005].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=877205].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=877205].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

4. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염 나방이 사용하는 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the lowest Speed, inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

5. [AI · desc] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=132005].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=877205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] Against the enemy with the slowest Speed, Inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [UnBrokenCoinOnSucceedAttack] wrogowi z najniższą Szybkością nakłada [Combustion] i Licznik [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

6. [AI · desc] (이번 턴에 홍염 나방이 사용할 분노 스킬 수 x 2)만큼 합 위력 증가\n[WhenUse] 모든 적에게 (홍염 나방이 사용하는 분노 스킬 수 x 2)만큼 [Combustion] 부여\n[DefeatDuel] 아래 효과 적용\n- 이 공격 스킬이 가하는 피해는 0이 됨\n- 모든 대상의 [Combustion] 제거\n- 이 스킬의 [Combustion], [Combustion] 횟수 부여량이 절반으로 감소함
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].desc ; dataList[id=877205].levelList[level=1].desc
   EN: Gain Clash Power equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2)\n[WhenUse] Inflict (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2) [Combustion] to all enemies\n[DefeatDuel] Gain the following effects:\n- This Attack Skill deals 0 damage\n- Remove [Combustion] from all targets\n- Halve the amount of [Combustion] and [Combustion] Count this Skill inflicts
   PL: zyskuje Moc Starcia równą (liczba Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze x 2)\n[WhenUse] nakłada (# Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze x 2) [Combustion] wszystkim wrogom\n[DefeatDuel] zyskuje następujące efekty:\n- ta Umiejętność ataku zadaje 0 obrażeń\n- usuwa [Combustion] wszystkich celów\n- ilość nakładanych przez tę Umiejętność [Combustion] i Liczników [Combustion] maleje o połowę

7. [AI · desc] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] Against the enemy with the slowest Speed, inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [UnBrokenCoinOnSucceedAttack] wrogowi z najniższą Szybkością nakłada [Combustion] i Licznik [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

8. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

9. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada Licznika [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

10. [AI · desc] [OnSucceedAttack] 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] nakłada [Combustion] równy liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

11. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada [Combustion] w liczbie równej liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

12. [AI · desc] [OnSucceedAttackHead] 가장 느린 적에게 이번 턴에 홍염나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=857705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, Inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] wrogowi z najniższą Szybkością nakłada [Combustion] i Licznik [Combustion] w liczbie równej liczbie Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze

13. [AI · desc] (이번 턴에 홍염나방이 사용할 분노 스킬 수 * 2)만큼 합 위력이 증가\n[WhenUse] 모든 적에게 (홍염나방이 사용할 분노 스킬 수 * 2)만큼 [Combustion] 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].desc
   EN: Gain Clash Power equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2)\n[WhenUse] Inflict (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2) [Combustion] to all enemies
   PL: zyskuje Moc Starcia równą (liczba Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze x2)\n[WhenUse] nakłada (liczba Umiejętności Gniewu, których Ćma Szkarłatnego Płomienia użyje w tej turze x2) [Combustion] wszystkim wrogom

14. [AI · abName] 나생접[羅生蝶]
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010811].levelList[level=1].abName ; dataList[id=2010811].levelList[level=3].abName ; dataList[id=2010811].levelList[level=4].abName ; dataList[id=2010821].levelList[level=1].abName ; dataList[id=2010821].levelList[level=3].abName ; dataList[id=2010821].levelList[level=4].abName
   EN: Butterfly of Entangled Lives [羅生蝶]
   PL: Motyl Splątanych Żywotów [羅生蝶]

15. [AI · abName] 나생접[羅生蝶]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].abName ; dataList[id=2040911].levelList[level=3].abName ; dataList[id=2040911].levelList[level=4].abName ; dataList[id=2040921].levelList[level=1].abName ; dataList[id=2040921].levelList[level=3].abName ; dataList[id=2040921].levelList[level=4].abName
   EN: Butterfly of Entangled Lives [羅生蝶]
   PL: Motyl Splątanych Żywotów [羅生蝶]
