# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialRenewalDesc` · elementów: 6

1. [AI · content] 모든 캐릭터의 체력에는 <color=#f8c200><흐트러짐><color=#ebcaa2> 구간이 선으로 표시되어 있습니다.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_00_03_02_02].content
   EN: Please direct your attention to this unit's HP(Health Point) bar. This thin line here is called the <color=#f8c200><Stagger Threshold><color=#ebcaa2>.
   PL: Na pasku PŻ każdej postaci linia oznacza próg <color=#f8c200>„Przełamania”<color=#ebcaa2>.

2. [AI · content] 피격으로 인해 체력이 <color=#f8c200><흐트러짐><color=#ebcaa2> 구간 이하로 감소하면 <color=#f8c200><흐트러짐 상태><color=#ebcaa2>가 됩니다.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_00_03_02_03].content
   EN: When a unit's HP drops below the <color=#f8c200><Stagger Threshold><color=#ebcaa2> line, they become <color=#f8c200><Staggered><color=#ebcaa2>.
   PL: Gdy wskutek obrażeń PŻ spadną poniżej progu <color=#f8c200>„Przełamania”<color=#ebcaa2>, postać wpada w <color=#f8c200>„stan Przełamania”<color=#ebcaa2>.

3. [AI · content] <color=#f8c200><흐트러짐 상태><color=#ebcaa2>인 대상은 행동을 할 수 없고 받는 피해가 크게 증가하기 때문에 전투에서 상당히 불리해집니다.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_00_03_03_01].content
   EN: <color=#f8c200><Staggered><color=#ebcaa2> units cannot take any action and take double the damage, which puts them at a significant disadvantage in battle.
   PL: Cel w <color=#f8c200>„stanie Przełamania”<color=#ebcaa2> nie może wykonywać akcji i otrzymuje znacznie większe obrażenia, co stawia go w fatalnym położeniu.

4. [AI · content] <color=#f8c200><반격><color=#ebcaa2>은 <color=#f8c200>피격 후 대상에게 일방 공격<color=#ebcaa2>을 가합니다.\n피격당해 흐트러진다면 반격할 수 없게 되니 주의하세요.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_01_03_01_11].content
   EN: <color=#f8c200><Counter><color=#ebcaa2> Skills allow the enemy to strike first, <color=#f8c200>then perform an Unopposed Attack against the attacker<color=#ebcaa2>.\nWarning: If the unit is Staggered by the enemy's attack, the Counter will not activate.
   PL: <color=#f8c200>„Kontra”<color=#ebcaa2> <color=#f8c200>po otrzymaniu trafienia wyprowadza atak jednostronny<color=#ebcaa2> w agresora.\nUwaga: jeśli postać ulegnie Przełamaniu od ciosu wroga, nie wykona Kontry.

5. [AI · content] 이곳에 <color=#f8c200><E.G.O><color=#ebcaa2>스킬을 사용하는 데 필요한 <color=#f8c200><E.G.O 자원><color=#ebcaa2>의 종류와 수가 표시됩니다.\n\n주황색 <color=#ff6600><색욕><color=#ebcaa2> 자원과 보라색 <color=#9500de><질투><color=#ebcaa2> 자원이 필요하네요.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_01_08_01_07].content
   EN: Here, you can view the number of <E.G.O resources> and their Affinities required to use this <color=#f8c200><E.G.O><color=#ebcaa2> Skill.\n\nIt seems that we do not have enough Orange <color=#ff6600><Lust><color=#ebcaa2> and Purple <color=#9500de><Envy><color=#ebcaa2> E.G.O resources.
   PL: Tutaj pokazane są rodzaje i liczba <color=#f8c200>„zasobów E.G.O”<color=#ebcaa2> wymaganych do użycia tej umiejętności <color=#f8c200>„E.G.O”<color=#ebcaa2>.\n\nPotrzebujemy pomarańczowych zasobów <color=#ff6600>„Żądzy”<color=#ebcaa2> oraz fioletowych zasobów <color=#9500de>„Zazdrości”<color=#ebcaa2>.

6. [AI · content] <E.G.O> 스킬의 해석 단계를 올리면, <color=#f8c200><E.G.O> 패시브<color=#ebcaa2>가 <E.G.O> 스킬을 사용한 <color=#f8c200>다음 턴<color=#ebcaa2>부터 <color=#f8c200>활성화<color=#ebcaa2>됩니다.\n\n<E.G.O> 패시브의 효과는 수감자의 정보창에서 확인할 수 있습니다.
   źródło: TutorialRenewalDesc.json :: dataList[id=tuto_01_08_03_01].content
   EN: Raising an <E.G.O> Skill's Threadspinning Tier unlocks its <color=#f8c200><E.G.O> Passive<color=#ebcaa2>.\nOnce the turn in which this unit used the <E.G.O> Skill ends and the battle moves to the <color=#f8c200>next turn<color=#ebcaa2>, the Skill's unique <color=#f8c200><E.G.O> Passive<color=#ebcaa2> will activate.\n\nYou can view detailed information about <E.G.O> Passives in each Sinner's detailed info menu.
   PL: Podniesienie stopnia Interpretacji Anomalii „E.G.O” sprawia, że od <color=#f8c200>następnej tury<color=#ebcaa2> po użyciu tej umiejętności <color=#f8c200>aktywuje się<color=#ebcaa2> <color=#f8c200>pasywka „E.G.O”<color=#ebcaa2>.\n\nDziałanie pasywki „E.G.O” sprawdzisz w oknie informacji o Grzeszniku.
