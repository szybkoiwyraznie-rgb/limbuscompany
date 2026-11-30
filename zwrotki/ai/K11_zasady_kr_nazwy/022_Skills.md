# Zwrotka AI K11 — formy Tłumacza w tekstach AI według K11_zasady_kr_nazwy.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K11_zasady_kr_nazwy.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 27

1. [AI · flavor] 공간을 베는 기술. 공간참. 공간을 베고자하는 마음은 검사들의 숙원이었고 다양한 방식으로 그 숙원에 도달했다.
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].flavor
   EN: A technique that cuts through space itself. Sundering the fabric of space has long been the ambition of those who live by the sword—a hard-won feat reached through divergent disciplines.
   PL: Technika przecinająca przestrzeń. Cięcie Przestrzeni. Pragnienie przecięcia przestrzeni było odwiecznym dążeniem szermierzy, a do tego celu dochodzono na wiele rozmaitych sposobów.

2. [AI · desc] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[StartBattle] 속도가 가장 느린 아군 심해신도에게 다음 턴에 [Agility] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].desc
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[StartBattle] Apply 2 [Agility] next turn to the allied Cultist of the Deep with the slowest Speed
   PL: Moc Monety +1 za każde 6 [Sinking] celu (maks. 2)\n[StartBattle] nakłada 2 [Agility] w następnej turze na sojuszniczego Wyznawcę Głębin z najniższą Szybkością

3. [AI · desc] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[StartBattle] 속도가 가장 빠른 아군 심해신도에게 [Enhancement] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129102].levelList[level=1].desc
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[StartBattle] Apply 2 [Enhancement] next turn to the allied Cultist of the Deep with the fastest Speed
   PL: Moc Monety +1 za każde 6 [Sinking] celu (maks. 2)\n[StartBattle] nakłada 2 [Enhancement] w następnej turze na sojuszniczego Wyznawcę Głębin z najwyższą Szybkością

4. [AI · name] 겁화
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956706].levelList[level=1].name
   EN: Kalpāgni
   PL: Ogień Kalpy

5. [AI · name] 무상
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956707].levelList[level=1].name
   EN: Anitya
   PL: Nietrwałość

6. [AI · name] 파사
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956709].levelList[level=1].name
   EN: Smite the Wicked
   PL: Odparcie Zła

7. [AI · name] 낙뢰[落雷]
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956807].levelList[level=1].name ; dataList[id=956908].levelList[level=1].name
   EN: Levinfall [落雷]
   PL: Uderzenie Pioruna [落雷]

8. [AI · name] 하모니
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].name ; dataList[id=2100911].levelList[level=3].name ; dataList[id=2100911].levelList[level=4].name ; dataList[id=2100921].levelList[level=1].name ; dataList[id=2100921].levelList[level=3].name ; dataList[id=2100921].levelList[level=4].name
   EN: Harmony
   PL: Harmony

9. [AI · desc] [EndSkill] 현재 정신력이 가장 낮은 아군 2명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 2 allies with the least SP
   PL: [EndSkill] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 2 sojuszników z najniższym aktualnym SP

10. [AI · desc] [EndSkill] 현재 정신력이 가장 낮은 아군 3명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 3 allies with the least SP
   PL: [EndSkill] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 3 sojuszników z najniższym aktualnym SP

11. [AI · desc] [EndSkill] 현재 정신력이 가장 낮은 아군 4명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 4 allies with the least SP
   PL: [EndSkill] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 4 sojuszników z najniższym aktualnym SP

12. [AI · desc] [OnSucceedAttackTail] 가장 높은 공명 속성의 취약을 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackTail] Inflict 1 Fragility to the Affinity with the highest Resonance count
   PL: [OnSucceedAttackTail] nakłada 1 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

13. [AI · desc] [OnSucceedAttackTail] 가장 높은 공명 속성의 취약을 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackTail] Inflict 2 Fragility for the Affinity with the highest Resonance count
   PL: [OnSucceedAttackTail] nakłada 2 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

14. [AI · desc] [EndSkillTail] 가장 높은 공명 속성의 피해량 증가를 1 얻음
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#3].desc
   EN: [EndSkillTail] Gain 1 'Damage Up' to the Affinity with the highest Resonance count
   PL: [EndSkillTail] zyskuje 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem

15. [AI · desc] [OnSucceedAttack] 가장 높은 공명 속성의 취약을 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 2 Fragility for the Affinity with the highest Resonance count
   PL: [OnSucceedAttack] nakłada 2 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

16. [AI · desc] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 4)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 20)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].desc
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 4)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 20)
   PL: przy ataku bez oporu: nie uruchamia efektów [UnBrokenCoinOnSucceedAttack] tej Umiejętności\n[WinDuel] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 4)\n[DefeatDuel] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 20)

17. [AI · desc] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 5)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 25)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=3].desc
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 5)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 25)
   PL: przy ataku bez oporu: nie uruchamia efektów [UnBrokenCoinOnSucceedAttack] tej Umiejętności\n[WinDuel] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 5)\n[DefeatDuel] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 25)

18. [AI · desc] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 6)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 30)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=4].desc
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 6)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 30)
   PL: przy ataku bez oporu: nie uruchamia efektów [UnBrokenCoinOnSucceedAttack] tej Umiejętności\n[WinDuel] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 6)\n[DefeatDuel] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 30)

19. [AI · desc] [BeforeAttack] 가장 높은 공명이 3 이상이면, 공격 가중치 +1\n[WhenUse] 아군 1 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=1].desc
   EN: [BeforeAttack] At 3+ highest Reson., Atk Weight +1\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (1 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'
   PL: [BeforeAttack] przy najwyższym Rezonansie 3+ Waga Ataku +1\n[WhenUse] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (1 + najwyższy Rezonans) sojuszników\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi

20. [AI · desc] [BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 아군 2 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 증가를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=3].desc
   EN: [BeforeAttack] Gain (# of highest Reson. - 2) Atk Weight (Max 2)\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (2 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'\n- At 5+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Power Up'
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)\n[WhenUse] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (2 + najwyższy Rezonans) sojuszników\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi\n- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 zwiększenia Mocy Umiejętności odpowiadającego temu Atrybutowi

21. [AI · desc] [BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)\n[WhenUse] 아군 4 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 증가를 1 추가 부여\n- 해당 공명이 완전 공명 6 이상이면, 다음 턴에도 동일한 효과 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=4].desc
   EN: [BeforeAttack] Gain (# of highest Reson. - 2) Atk Weight (Max 3)\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (4 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'\n- At 5+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Power Up'\n- At 6+ Corresponding A-Reson., apply the above effects next turn as well
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 3)\n[WhenUse] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (4 + najwyższy Rezonans) sojuszników\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi\n- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 zwiększenia Mocy Umiejętności odpowiadającego temu Atrybutowi\n- przy odpowiednim Rezonansie Absolutnym 6+ nakłada te same efekty następnej tury

22. [AI · desc] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Reson. count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'
   PL: [OnSucceedAttack] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższym Rezonansem\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi

23. [AI · desc] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 감소를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Resonance count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'\n- At 5+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Power Down'
   PL: [OnSucceedAttack] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższym Rezonansem\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi\n- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 Redukcji Mocy odpowiadającej temu Atrybutowi

24. [AI · desc] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 감소를 1 추가 부여\n- 해당 공명이 완전 공명 6 이상이면, 다음 턴에도 동일한 효과 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Resonance count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'\n- At 5+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Power Down'\n- At 6+ Corresponding A-Reson., apply the above effects next turn as well
   PL: [OnSucceedAttack] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższą liczbą Rezonansu\n- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi\n- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 Redukcji Mocy odpowiadającej temu Atrybutowi\n- przy odpowiednim Rezonansie Absolutnym 6+ nakłada te same efekty następnej tury

25. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 1</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction] <style="highlight">i 1 Kruchości[TabExplain] odpowiadającej Atrybutowi z najwyższym Rezonansem</style>

26. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and 2 Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction] <style="highlight">i 2 Kruchości[TabExplain] odpowiadającej Atrybutowi z najwyższym Rezonansem</style>

27. [AI · name] 발도 자세
   źródło: Skills_Enemy-schema.json :: dataList[id=600203].levelList[level=1].name
   EN: Battō Shisei
   PL: Postawa Dobycia
