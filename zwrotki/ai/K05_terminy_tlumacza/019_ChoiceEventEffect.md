# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ChoiceEventEffect` · elementów: 13

1. [AI · content] <color=#f8c200>우울 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>질투 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070403].content
   EN: Gain <color=#f8c200>2 Gloom E.G.O resources</color>\nGain <color=#f8c200>2 Envy E.G.O resources</color>
   PL: Zyskaj <color=#f8c200>2 zasoby E.G.O Przygnębieniu</color>\nZyskaj <color=#f8c200>2 zasoby E.G.O Zazdrości</color>

2. [AI · content] <color=#ebcaa2>전투 시작 시</color> <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격이 흐트러짐 상태로 시작함</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901010].content
   EN: <color=#ebcaa2>At the start of the next battle,</color> <color=#ebcaa2>Ally Units without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>are Staggered</color>
   PL: <color=#ebcaa2>Na początku walki</color> Tożsamości bez <color=#bb521f>Umiejętności ataku o Afiniczności Żądzy</color> <color=#ebcaa2>zaczynają w stanie Przełamania</color>

3. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901021].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>obrażeń!</color>

4. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>13만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102201].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>13 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>13 HP</color> <color=#ebcaa2>obrażeń!</color>

5. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 무작위 인격 1명</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102301].content
   EN: <color=#ebcaa2>One random Identity without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>takes</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: 1 losowa Tożsamość bez <color=#306471>Umiejętności ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>otrzymuje</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>obrażeń!</color>

6. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>9만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901023].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>9 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>9 SP</color> <color=#ebcaa2>obrażeń!</color>

7. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 정신력이 가장 낮은 인격</color> <color=#f8c200>체력 최대로</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901024].content
   EN: <color=#ebcaa2>The Identity with the lowest Sanity who possesses</color> <color=#306471>Gloom Affinity Attack Skill</color> </color=#ebcaa2>fully heals their</color> <color=#f8c200>HP.</color>
   PL: <color=#ebcaa2>Tożsamość z najniższą Poczytalnością, posiadająca</color> <color=#306471>Umiejętność ataku o Afiniczności Przygnębienia</color> </color=#ebcaa2>przywraca</color> <color=#f8c200>pełne HP.</color>

8. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>20만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102501].content
   EN: <color=#ebcaa2>Identities with</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>20 HP.</color>
   PL: Tożsamości z <color=#306471>Umiejętnością ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>20 HP.</color>

9. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901025].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Przygnębienia</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>obrażeń!</color>

10. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901032].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zazdrości</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>obrażeń!</color>

11. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#e30000>15만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103302].content ; dataList[id=Choice_901034].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#fe4b48>take</color> <color=#e30000>15 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zazdrości</color> <color=#ebcaa2>otrzymują</color> <color=#e30000>15 HP</color> i <color=#fe4b48>SP</color> <color=#ebcaa2>obrażeń!</color>

12. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103501].content
   EN: <color=#ebcaa2>Identities with</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: Tożsamości z <color=#7d4e94>Umiejętnością ataku o Afiniczności Zazdrości</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>15 HP.</color>

13. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>12만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901035].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zazdrości</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>obrażeń!</color>
