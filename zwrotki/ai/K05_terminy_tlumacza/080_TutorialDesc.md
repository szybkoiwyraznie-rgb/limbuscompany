# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialDesc` · elementów: 7

1. [AI · content] 모든 캐릭터의 체력에는 노란색으로 표시된 흐트러짐 구간이 있습니다.
   źródło: TutorialDesc.json :: dataList[id=tutorial_104_01].content
   EN: You will find yellow Stagger Thresholds on the health bars of both your Sinners and enemies.
   PL: Na pasku PŻ każdej postaci widnieją żółte linie oznaczające progi Przełamania.

2. [AI · content] 체력이 흐트러짐 구간까지 감소하면 <흐트러짐 상태>가 됩니다.\n<흐트러짐 상태>는 모든 물리 내성을 취약으로 만듭니다.\n한 턴 동안 흐트러짐 구간을 추가로 넘어갈 때마다 <흐트러짐 상태> 단계가 증가합니다.\n<흐트러짐 단계>는 3단계가 있으며, 단계가 올라갈수록 추가로 받는 피해가 높아집니다.
   źródło: TutorialDesc.json :: dataList[id=tutorial_104_02].content
   EN: When an attack puts a unit’s HP below one of the yellow-lined thresholds, they will become <Staggered>.\nWhile <Staggered>, all physical resistances change to Fatal.\nIf a unit’s HP drops past multiple Stagger Thresholds in a single turn, their <Stagger Level> will increase.\nThis <Stagger Level> can go up to 3, and as it increases, the damage the unit takes is amplified.
   PL: Gdy PŻ spadną poniżej progu Przełamania, postać przechodzi w stan „Przełamania”.\n„Przełamanie” zmienia wszystkie odporności fizyczne na Podatne.\nKażdy kolejny próg Przełamania przekroczony w tej samej turze podnosi stopień „Przełamania”.\nIstnieją 3 stopnie „Przełamania” — im wyższy stopień, tym większe obrażenia przyjmuje cel.

3. [AI · content] 흐트러짐 설명
   źródło: TutorialDesc.json :: dataList[id=tutorial_104_02_popup_title].content
   EN: What is Stagger?
   PL: Przełamanie

4. [AI · content] 좋아요. 적이 <흐트러짐 상태>가 되었어요. 지금까지 알려드렸던 방법으로 명령을 내려 전투를 진행해주세요.
   źródło: TutorialDesc.json :: dataList[id=tutorial_104_03].content
   EN: Well done. We’ve <Staggered> an enemy. Now, keep up the fight with what I’ve taught you so far.
   PL: Doskonale. Wróg został „Przełamany”. Kontynuuj walkę, wydając rozkazy zgodnie z dotychczasowymi wskazówkami.

5. [AI · content] 턴이 시작될 때마다 <흐트러짐>, <패닉>, <E.G.O 침식> 상태에 관계 없이 전투 편성 순서에 따라 스킬 슬롯이 추가됩니다.
   źródło: TutorialDesc.json :: dataList[id=tutorial_202_01].content
   EN: At the start of each turn, a skill slot will be added for a Sinner in the order they were deployed during team setup, regardless of if the Sinner is <Staggered>, <in Panic>, or <E.G.O corrosion>.
   PL: Na początku każdej tury — niezależnie od „Przełamania”, „Paniki” czy „Korozji E.G.O” — dodawane są kolejne pola umiejętności zgodnie z kolejnością wystawienia w składzie.

6. [AI · content] 스킬에는 공격 유형으로 <참격>, <관통>, <타격>과\n죄악 속성으로 <분노>, <색욕>, <나태>, <탐식>, <우울>, <오만>, <질투>이 있습니다.\n대상의 공격 유형과 죄악 속성 내성에 따라 대미지가 결정되죠.
   źródło: TutorialDesc.json :: dataList[id=tutorial_301_02].content
   EN: Skills have two major properties:\nTheir <Attack Type> and <Sin Affinity>.\nThe Attack Types are Slash, Pierce, and Blunt.\nThe Sin Affinities are Wrath, Lust, Sloth, Gluttony, Gloom, Pride, and Envy.\nCombined with Resistances, Attack Types and Affinities determine the damage of skills.
   PL: Umiejętności dzielą się pod względem typu ataku na „Cięcie”, „Kłucie” i „Obuch”\noraz pod względem Grzechu na „Gniew”, „Żądzę”, „Lenistwo”, „Obżarstwo”, „Przygnębienie”, „Pychę” i „Zazdrość”.\nOstateczne obrażenia zależą od odporności celu na dany typ ataku oraz Grzech.

7. [AI · content] 반격은 다른 수비 스킬과 다르게 속성이 있으며 사용 시 E.G.O 자원이 생성됩니다.\n반격은 피격 후 대상에게 일방 공격을 가합니다.\n다만, 피격 후 흐트러진다면 반격할 수 없게됩니다.
   źródło: TutorialDesc.json :: dataList[id=tutorial_302_08].content
   EN: Unlike other defense skills, Counter has an Affinity and will generate its corresponding E.G.O resource.\nWhen using Counter, the unit will launch an unopposed attack after being hit.\nHowever, the unit cannot launch a Counter while Staggered.
   PL: W odróżnieniu od pozostałych umiejętności obrony Kontra posiada własny Grzech i po użyciu generuje zasób E.G.O.\nPo przyjęciu trafienia postać wyprowadza atak jednostronny przeciwko agresorowi.\nJeśli jednak cios doprowadzi do Przełamania, Kontra nie zostanie wykonana.
