# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 60

1. [AI · flavor] S사에서 전승되는 본국검 또한 살·피·뼈, 세 갈래로 나뉜다.\n그중에는 산군과 같은 거대한 존재를 베어내기 위한 검술도 전해진다.\n그러한 검술을 온전히 펼치기 위해서는, 그에 걸맞은 거대한 환도가 필요하다.
   źródło: Passives-BossRaid.json :: dataList[id=501201].flavor
   EN: The Sword of the Homeland, S Corp.'s traditional art of swordsmanship, is also divided into three branches: Sal, Pi, and Ppyeo.\nWithin their teachings exist techniques to hew and cleave through creatures of colossal stature such as Sanguns.\nTo perform them in full, a swordsman must wield a great hwando capable of bearing the strain of the techniques.
   PL: Szermierka Ojczyzny, tradycyjna sztuka miecza przekazywana w Korp. S, dzieli się także na trzy gałęzie: Sal, Pi i Ppyeo.\nW jej naukach przekazywane są również techniki do siekania i przecinania gigantycznych istot takich jak Sangu.\nAby w pełni je wykonać, szermierz musi dzierżyć wielki hwando, zdolny znieść obciążenie tych technik.

2. [AI · flavor] 동부의 기승갑은 ‘장착’한다기보다 ‘탑승’하는 개념에 가까운 무구이며, S사의 두정갑 또한 그러한 기승갑의 일종이다.\nR사의 파워드 아머 슈트나 서부 기사들의 풀 플레이트 아머와 같이 두정갑은 사용자의 공방 능력을 비약적으로 끌어올린다.\n다만, 이처럼 뛰어난 성능을 지닌 갑주는 쉽게 보급되지 않는다. 또한 저마다 조작법이 다르고, 작동에는 별도의 연료가 필요하다는 제약 또한 따른다.\n그럼에도 확실한 것은 파워드 아머 슈트와 풀 플레이트 아머, 그리고 여타 기승갑들이 그러했듯, 두정갑이 제공하는 확장된 사거리와 강화된 출력에 탑승자가 익숙해지는 순간, 전장에서의 살상력이 비약적으로 상승한다는 점이다.
   źródło: Passives-BossRaid.json :: dataList[id=501202].flavor
   EN: The Eastern Warstride Armors are not so much "equipped" as they are "piloted." S Corp.'s Dujeong Brigandine is one example of such armor.\nMuch like R Corp.'s Powered Armor Suit and the Full Plate Armor used by the Knights of the West, the Dujeong Brigandine greatly augments the user's offensive and defensive combat capabilities.\nYet these advantages do not mean that armors of such potency are readily supplied for combat personnel. Each unit has its own unique controls and comes with the limitation of requiring separate fuels.\nWhat remains certain, however, is that, as with all the aforementioned armors, once a rider has familiarized himself with the Dujeong Brigandine's extended reach and heightened power output, he becomes a machine of war that strides across battlefields with the promise of slaughter.
   PL: Wschodnie Pancerze Warstride to broń, którą się raczej „pilotuje”, niż „zakłada”, a Brigandyna Dujeong Korp. S jest jedną z nich.\nPodobnie jak skafandry Pancerza Napędowego Korp. R czy pełne zbroje płytowe zachodnich rycerzy, Brigandyna Dujeong gwałtownie podnosi zdolności bojowe użytkownika w ataku i obronie.\nJednak pancerze o tak znakomitych osiągach nie są łatwo dostępne. Każdy z nich ma inne metody obsługi, a do działania wymagają osobnego paliwa.\nNiemniej pewne jest jedno: tak jak w przypadku skafandrow Pancerza Napędowego, pełnych zbroi płytowych i innych pancerzy Warstride, gdy tylko pilot oswoi się z rozszerzonym zasięgiem i wzmocnioną mocą wyjściową Brigandyny Dujeong, siła zabijania na polu bitwy rośnie skokowo.

3. [AI · flavor] ‘누군가는 재능이 없어 노력한다. 다른 누군가는 재능이 있으면서도 노력하지 않는다.’\n‘결국 제일검의 이름을 받는 것은 재능을 타고난 자라고, 모두가 말했다.’\n‘하지만 상관없다. 언젠가 이 검이 구름과 맞닿을 때까지, 나는 그저 단련할 뿐.’
   źródło: Passives-BossRaid.json :: dataList[id=501203].flavor
   EN: 'There are those who persevere in training for lack of talent. Then there are those blessed with talent, only to let it rust.'\n'All men say that the title of Apex Blade can only be seized by the gifted.'\n'It matters not. Until the day comes for this blade of mine to rise high enough to meet the clouds, I shall persevere in honing my prowess.'
   PL: 'Są tacy, którzy treningiem nadrabiają brak talentu. Są i tacy, którzy obdarzeni talentem, nie wkładają w nic trudu.'\n'Wszyscy powtarzali, że imię Najdoskonalszego Ostrza może zdobyć tylko ktoś utalentowany.'\n'Ale nieważne. Aż przyjdzie dzień, w którym to ostrze sięgnie chmur, będę po prostu trenować.'

4. [AI · flavor] 살 당파에서 사용하는 본국검은 죽이는 것에 그 본질을 두지 않는다.\n피가 흐르고 뼈가 드러나도록, 베고 또 베어 대적자의 살점을 떨구는 것. 그것이 '살'의 본국검이다.
   źródło: Passives-BossRaid.json :: dataList[id=501301].flavor
   EN: The Sword of the Homeland passed down in the Sal Court Circle is not, at its heart, an art of killing.\nTo cut and cut again until blood runs dry and the bone is laid bare—that is the essence of this art that strips the opponent's flesh into ribbons.\nThat is the Sword of the Homeland practiced by "Sal."
   PL: Szermierka Ojczyzny przekazywana w Kręgu Dworskim Sal nie ma w swej istocie zabijania jako celu.\nCiąć i znów ciąć, aż krew popłynie, a kość będzie odsłonięta, odrywając płaty mięsa z ciała przeciwnika. Takie jest Szermierka Ojczyzny „Sal”.

5. [AI · flavor] S사의 기본적인 두정갑을 기반으로, 살·피·뼈, 세 당파는 저마다의 사상에 맞춘 두정갑을 만들어냈다.\n옛이야기에 따르면 ‘살’은 언제나 살생의 첫 시작을 열어왔다. 그들은 누구보다 앞서 적의 살을 가른다.\n‘피’는 살이 갈라질 때마다 흘러나오는 피를 받아 내고, 그 피를 이용해 전투의 지속성을 보완한다.\n‘뼈’는 살생의 마무리를 맡는다. 마디와 마디를 끊어 무릎을 꿇리고, 끝내 적의 목뼈를 베어 삶을 끝낸다.
   źródło: Passives-BossRaid.json :: dataList[id=501305].flavor
   EN: The three Court Circles of Sal, Pi, and Ppyeo each remade the standard Dujeong Brigandine of S Corp. into forms suited to their own doctrines.\nThe olden tales say that the "Sal" has ever been the first to spearhead a slaughter, eager to cleave the enemy's flesh before any other.\nThe "Pi" harvests the blood that spills forth from each opened flesh wound and turns it into endurance on the battlefield.\nThe "Ppyeo" takes the close of a slaughter. They part one joint from the other, bringing the enemy to their knees. Then, a blade through the neckbone finishes the collective act of killing.
   PL: Trzy Kręgi Dworskie Sal, Pi i Ppyeo przekształciły standardową Brigandynę Dujeong Korp. S w formy zgodne z własnymi doktrynami.\nWedług starych opowieści „Sal” zawsze otwierało rzeź jako pierwsze, eagerly siekąc ciało wroga przed innymi.\n„Pi” zbiera krew wylatującą z każdej rozciętej rany i wykorzystuje ją, by podtrzymać trwanie bitwy.\n„Ppyeo” zadaje ostateczny cios rzezi. Przerywa stawy zginając przeciwnika na kolana, by w końcu ściąć jego kręgi szyjne i zakończyć życie.

6. [AI · summary] 사망 시, E.G.O 자원 획득
   źródło: Passives-BossRaid.json :: dataList[id=501501].summary
   EN: Give E.G.O resource on death
   PL: Po śmierci daje zasób E.G.O

7. [AI · desc] 전투 중 자신의 공격으로 아군을 사망시켰으면, 다음 턴동안 [FellBulletPersonality]을 얻음 (자신의 E.G.O 침식 및 아군 공격 포함)\n자신의 E.G.O 흉탄을 사용하여, [BoseProjektil]이 소모되면, 턴 종료 시 소모한만큼 다음 턴에 [BoseProjektil]을 얻음
   źródło: Passives.json :: dataList[id=1011301].desc
   EN: If this unit killed an allied unit using its attack, gain [FellBulletPersonality] for the next turn (including using this unit's 'E.G.O Corrosion' and attacks against allies)\nIf this unit uses its E.G.O 'Fell Bullet' and consumes [BoseProjektil]: Next turn, gain [BoseProjektil] equal to the amount of it consumed by the end of the last turn
   PL: Jeżeli podczas walki ta jednostka zabiła atakiem sojusznika, zyskuje [FellBulletPersonality] na następną turę (w tym Korozję E.G.O tej jednostki i ataki na sojuszników)\nGdy ta jednostka używa swojego E.G.O „Złowieszcza Kula” i zużywa [BoseProjektil]: w następnej turze zyskuje [BoseProjektil] równe ilości zużytej do końca ostatniej tury

8. [AI · name] 검지 아비
   źródło: Passives.json :: dataList[id=1011504].name
   EN: The Index Nursefather
   PL: Piastun ze Wskaziciela

9. [AI · name] 떠밀린 후회
   źródło: Passives.json :: dataList[id=1020701].name ; dataList[id=1020711].name
   EN: Coerced Regret
   PL: Wymuszony Żal

10. [AI · desc] 전투 시작 시 자신의 잃은 체력이 80% 이상이고 [Combustion]이 30 미만이면, [Combustion]을 30까지 얻음. (스테이지 당 1회)\n\n턴 종료 시 자신의 [Combustion] 6당, 다음 턴에 [AttackUp] 1 얻음 (최대 5)\n\n사망 시 아래의 효과 발동\n- 모든 적에게 [Combustion] 2 부여. 자신의 [Combustion]을 나누어 부여 (1명당 최대 3)\n- 가장 부족한 속성의 E.G.O 자원 2종 2개씩 획득\n\n홍염살 최대 감응 【열화침식】 스킬의 효과로 사망하였으면, 효과가 강화됨\n- 모든 적에게 [Combustion] 3 부여. 자신의 [Combustion]을 나누어 부여 (1명당 최대 5)\n- 가장 부족한 속성의 E.G.O 자원 2종 2개씩 획득\n- 자신의 [Combustion]이 30 이상이었으면, 대기 해제되는 인원 1명에게 [AttackUp] 3 부여
   źródło: Passives.json :: dataList[id=1021111].desc
   EN: Combat Start: At 80%+ missing HP, and at less than 30 [Combustion], gain up to 30 [Combustion] (once per Encounter)\n\nTurn End: Gain 1 [AttackUp] next turn for every 6 [Combustion] on self (max 5)\n\nOn death, activate the following:\n- Inflict 2 [Combustion] on all enemies and inflict this unit's [Combustion] between all enemies (max 3 per enemy)\n- Gain 2 E.G.O resource for the 2 least-owned Affinities\n\nIf this unit died due to the A.B.S. Max Attunement 【Degraded Corrosion】 Skill, enhance the effect:\n- Inflict 3 [Combustion] on all enemies and inflict this unit's [Combustion] between all enemies (max 5 per enemy)\n- Gain 2 E.G.O resource for 2 least-owned E.G.O resources\n- If this unit had 30+ [Combustion], apply 3 [AttackUp] to 1 ally that Substitutes in
   PL: Na początku walki, jeżeli brakuje tej jednostce 80%+ HP i [Combustion] jest poniżej 30, zyskuje [Combustion] do 30. (1 raz na spotkanie)\n\nNa koniec tury zyskuje w następnej turze 1 [AttackUp] za każde 6 [Combustion] (maks. 5)\n\nPo śmierci uruchamia następujące efekty:\n- Nakłada 2 [Combustion] na wszystkich wrogów i dzieli własne [Combustion] między nich (maks. 3 na wroga)\n- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie\n\nJeżeli ta jednostka umarła wskutek efektu Umiejętności „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Degradacja】”, efekt jest wzmocniony:\n- Nakłada 3 [Combustion] na wszystkich wrogów i dzieli własne [Combustion] między nich (maks. 5 na wroga)\n- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie\n- Jeżeli ta jednostka miała 30+ [Combustion], nakłada 3 [AttackUp] na 1 Sojusznika wchodzącego z rezerwy

11. [AI · desc] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테를 편성하면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사 싱클레어로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어가 편성 해제되면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 돈키호테로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 싱클레어 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1031602].desc
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Don Quixote automatically equips Sinclair's Identity as <noparse>Wedge Office</noparse> Fixer Sinclair\n- When <noparse>Wedge Office</noparse> Fixer Sinclair is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Don Quixote (If <noparse>Wedge Office</noparse> Fixer Don Quixote Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Don Quixote Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Sinclair Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL: W oknie składu drużyny:\n- Przy wybraniu Fiksera Biura Klin Don Quixote Tożsamość Sinclaira zostaje automatycznie ustawiona jako Fikser Biura Klin Sinclair\n- Przy odłożeniu Fiksera Biura Klin Sinclair automatycznie zostaje ustawiona ostatnio wybrana Tożsamość Sinclaira, która nie jest Fikserem Biura Klin Don Quixote (jeżeli w momencie wejścia do okna składu drużyny wybraną Tożsamością był już Fikser Biura Klin Don Quixote, po odłożeniu tej Tożsamości automatycznie ustawia się Grzesznik LCB Don Quixote)\n\nOd początku tury do rozpoczęcia walki: jeżeli Szybkość tej jednostki jest niższa niż Szybkość sojuszniczej Tożsamości Fiksera Biura Klin Sinclair, jej Szybkość rośnie do ich zrównania (efekt nie działa, gdy którakolwiek z tych Tożsamości ma -45 Poczytalności albo jest pod efektem blokującym Szybkość)

12. [AI · summary] 적안 얻는 코인의 피해량이 증가. 대상에게 출혈이 있으면, 적안 1 얻음\n참회 얻는 코인의 피해량이 증가. 자신의 정신력이 20 이상이면 참회 1 얻음
   źródło: Passives.json :: dataList[id=1041001].summary
   EN: Coins that gain Red Eyes deal more damage; if the target has Bleed, gain 1 Red Eyes\nCoins that gain Penitence deal more damage; at 20+ SP, gain 1 Penitence
   PL: Monety zyskujące Czerwone Oczy zadają więcej obrażeń; jeżeli cel ma Krwawienie, zyskuje 1 Czerwone Oczy\nMonety zyskujące Skruchę zadają więcej obrażeń; przy Poczytalności 20+ zyskuje 1 Skruchy

13. [AI · summary] 충전 횟수를 획득할 때, 대신 적안 또는 참회를 얻음
   źródło: Passives.json :: dataList[id=1041002].summary
   EN: When gaining Charge Count, gain Red Eyes or Penitence instead
   PL: Zyskując Licznik Ładowania, zamiast tego zyskuje Czerwone Oczy lub Skruchę

14. [AI · summary] 적안 얻는 코인의 피해량이 증가. 대상에게 출혈이 있으면, 적안 1 얻음\n참회 얻는 코인의 피해량이 증가. 자신의 정신력이 20 이상이면 참회 1 얻음\n적에게 피격 시, 참회 1 얻음 (최대 3)
   źródło: Passives.json :: dataList[id=1041011].summary
   EN: Coins that gain Red Eyes deal more damage; if the target has Bleed, gain 1 Red Eyes\nCoins that gain Penitence deal more damage; at 20+ SP, gain 1 Penitence\nWhen hit by an enemy, gain 1 Penitence (max 3)
   PL: Monety zyskujące Czerwone Oczy zadają więcej obrażeń; jeżeli cel ma Krwawienie, zyskuje 1 Czerwone Oczy\nMonety zyskujące Skruchę zadają więcej obrażeń; przy Poczytalności 20+ zyskuje 1 Skruchy\nPrzy trafieniu przez wroga zyskuje 1 Skruchy (maks. 3)

15. [AI · desc] 적이 아군을 공격하여 해당 아군이 사망했거나 체력이 25% 미만이면, 해당 공격 종료시 홍원 방랑무사 료슈가 ‘가척아원’으로 해당 적 일방 공격 (전투 당 1회)\n- 홍원 군주 홍루는 횟수 제한을 초과하여 이 효과 1회 추가 발동 가능\n\n‘군.가.곁.좋’ 패시브 효과로 ‘어이, 물러서라’ 발동 시, 해당 스킬 크리티컬 피해량 +30%. 자신을 제외한 정신력이 가장 낮은 아군 1명의 정신력 2 ~ 4 회복 (턴 당 1회. 정신력이 -40 이하인 아군 제외)
   źródło: Passives.json :: dataList[id=1041301].desc
   EN: If an ally is killed by enemy attack, or if the attacked ally's HP is at less than 25% after the attack: After that Attack, Drifting Blade of Hongyuan Ryōshū uses "Aiding Strike" as an Unopposed Attack against that enemy (once per Encounter)\n- The Lord of Hongyuan Hong Lu may activate this effect 1 more time past its usage limit\n\nIf "Hey, Back Off" is activated via the Passive 'I.L.T.L.T', the Skill deals +30% damage on Critical Hit and heals 2~4 SP for 1 other ally with the lowest SP (once per turn; excluding allies at -40 or lower SP)
   PL: Jeżeli sojusznik ginie od ataku wroga lub jego HP po ataku spada poniżej 25%, na koniec tego ataku Wędrowny szermierz z Hongyuan Ryōshū używa „Cios Wsparcia” jako ataku nieopartego na tym wrogu (1 raz na spotkanie)\n- Władca Hongyuan Hong Lu może dodatkowo uruchomić ten efekt 1 raz ponad limit\n\nGdy „Hej, Odstąp” uruchamia się dzięki pasywce „I. L. T. L. T.”, ta Umiejętność zadaje +30% obrażeń przy trafieniu krytycznym i odzyskuje 2–4 Poczytalności 1 innemu Sojusznikowi z najniższą Poczytalnością (1 raz na turę; wyłączając sojuszników z Poczytalnością -40 lub niższą)

16. [AI · desc] 전투에 첫 등장 시, [SojiRyoshuEchoPast] 0, [SojiRyoshuEntangle] 0 얻음.\n\n전투에 첫 등장 시, 편성된 거미집 소속 아군 인격(자신 포함) 3명당 [SojiRyoshuEchoPast]의 최솟값, 최댓값이 1 증가 (최대 3)\n\n거미집 소속 인격이 출전중이면, 자신이 체력 피해를 받을 때 현재 체력 비율이 가장 낮은 거미집 소속 아군 인격에게 받은 체력 피해를 전가함\n\n체력이 0이 되는 피해를 받을 때 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n거미집 소속 아군 인격이 사망한 상태면, 아래 효과 적용\n- [SojiRyoshuEchoPast] 1 얻음\n- 사망한 인격에 따라 이번 전투 동안 아래 추가 효과를 얻음\n · 거미집 검지 아비 이상 : 기본 공격 스킬 사용시 마지막 코인이 [SuperCoin]으로 변경됨. 기본 공격 스킬의 [SuperCoin]의 피해량 +10%\n · 검지 대행자 - 개화[TabExplain] E.G.O:: 대행 돈키호테 : 기본 공격 스킬 사용시 [Breath] 2 얻음. 기본 공격 스킬 크리티컬 적중시 [Sinking] 1 부여\n · 거미집 중지 제자 이스마엘 : 방어 레벨 +2, 기본 스킬로 부여하는 [Combustion] 위력 +1\n · 거미집 약지 아비 홍루 : [MelodyBodyArt] 얻음\n · 거미집 약지 제자 파우스트 : 매 턴 시작시 최대 체력의 10%만큼 보호막 얻음\n · 거미집 소지 제자 싱클레어 : 매 턴 시작시 [Breath] 횟수 1, [CriticalDamageUp] 1 얻음\n\n대기 해제 또는 복귀할 인격이 없으면, 사망 상태인 아군 거미집 소속 인격 3명당 거미집의 검 료슈의 슬롯 수 +1 (최대 3회 증가)\n- 이 효과로 인해 해당 전투의 최대 슬롯 수를 초과하여 슬롯이 증가할 수 없음\n- 일부 콘텐츠의 슬롯 증가 제한 효과를 무시하고 발동 가능\n\n이 인격은 [Combustion], [Laceration], [Breath]을 부여하는 인격으로만 취급됨\n\n특정 조건 달성 시 이번 전투 동안 전투 BGM을 변경 (일부 전투 제외)
   źródło: Passives.json :: dataList[id=1041502].desc
   EN: Upon entering the Encounter for the first time, gain 0 [SojiRyoshuEchoPast] and 0 [SojiRyoshuEntangle]\n\nUpon entering the Encounter for the first time, for every 3 The House of Spiders Identities in the Loadout (including this unit), raise [SojiRyoshuEchoPast]'s Min & Max Stack cap by 1 (max 3)\n\nIf any of The House of Spiders allied Identities are on the field, transfer HP damage taken to The House of Spiders Identity that has the lowest current HP percentage\n\nWhen this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\nApply the following effects based on The House of Spiders ally death:\n- Gain 1 [SojiRyoshuEchoPast]\n- For this Encounter, gain additional effects based on which of The House of Spiders allied Identity was defeated\n · The House of Spiders: The Index Nursefather Yi Sang: On Base Attack Skill Use, convert the final Coin into [SuperCoin]. Deal +10% damage with Base Attack Skills' [SuperCoin]s\n · The Index Proxy - Effloresced E.G.O::Procuration Don Quixote: On Base Attack Skill Use, gain 2 [Breath]. On Crit using Base Attack Skills, inflict 1 [Sinking]\n · The House of Spiders: The Middle Apprentice Ishmael: Defense Level +2. Inflict +1 more [Combustion] Potency using Base Skills\n · The House of Spiders: The Ring Nursefather Hong Lu: Gain [MelodyBodyArt]\n · The House of Spiders: The Ring Apprentice Faust: Gain Shield equal to 10% HP at every Turn Start\n · The House of Spiders: The Pinky Apprentice Sinclair: Gain +1 [Breath] Count and 1 [CriticalDamageUp] at every Turn Start\n\nIf there are no Identities left to Substitute or Return, Blade of the House of Spiders Ryōshū gains +1 Skill Slot for every 3 The House of Spiders allies that are defeated (max 3 times)\n- This effect cannot increase Skill Slots beyond the maximum Skill Slot cap of this Encounter\n- For certain game contents, this effect can activate regardless of the contents' Skill Slot increase restriction\n\nThis Identity only counts as an "Identity that applies [Combustion], [Laceration], and [Breath]"\n\nWhen conditions are met, change battle music for the rest of the Encounter (excluding certain Encounters)
   PL: Przy pierwszym pojawieniu się na polu zyskuje 0 [SojiRyoshuEchoPast] i 0 [SojiRyoshuEntangle]\n\nPrzy pierwszym pojawieniu się na polu, za każde 3 Tożsamości Domu Pająków w składzie (łącznie z tą jednostką), podnosi minimalny i maksymalny stos [SojiRyoshuEchoPast] o 1 (maks. 3)\n\nJeżeli jakakolwiek sojusznicza Tożsamość Domu Pająków jest na polu, przenosi otrzymane obrażenia HP na sojuszniczą Tożsamość Domu Pająków z najniższym obecnym procentem HP\n\nGdy ta jednostka otrzymuje obrażenia redukujące HP do 0, jej HP nie spada poniżej 1 w tej turze (1 raz na spotkanie)\n\nGdy sojusznicza Tożsamość Domu Pająków ginie, stosuje poniższe efekty:\n- Zyskuje 1 [SojiRyoshuEchoPast]\n- Na czas tego spotkania zyskuje dodatkowe efekty zależnie od tego, która Tożsamość Domu Pająków została pokonana\n · Wyroczni Abi Yi Sang Domu Pająków: przy użyciu podstawowej Umiejętności ataku ostatnia moneta zmienia się w [SuperCoin]. Zadaje +10% obrażeń monetami [SuperCoin] podstawowych Umiejętności ataku\n · Pełnomocnik Wskaziciela - Rozkwita E.G.O::Pełnomocnictwo Don Quixote: przy użyciu podstawowej Umiejętności ataku zyskuje 2 [Breath]. Przy trafieniu krytycznym podstawowymi Umiejętnościami ataku nakłada 1 [Sinking]\n · Środkowego Uczeń Ishmael Domu Pająków: Poziom obrony +2. Nakłada o 1 więcej Mocy [Combustion] podstawowymi Umiejętnościami\n · Ringu Abi Hong Lu Domu Pająków: zyskuje [MelodyBodyArt]\n · Ringu Uczeń Faust Domu Pająków: na początku każdej tury zyskuje Tarczę równą 10% HP\n · Wyroczni Mały Palec Uczeń Sinclair Domu Pająków: na początku każdej tury zyskuje +1 Licznika [Breath] i 1 [CriticalDamageUp]\n\nGdy nie ma już Tożsamości do Wejścia z rezerwy lub Powrotu, Ostrze Domu Pająków Ryōshū zyskuje +1 slot Umiejętności za każde 3 pokonane sojusznicze Tożsamości Domu Pająków (maks. 3 razy)\n- Ten efekt nie może zwiększyć slotów Umiejętności ponad maksymalny limit slotów tego spotkania\n- Dla niektórych treści ten efekt może się uruchomić, ignorując ograniczenie zwiększania slotów Umiejętności tych treści\n\nTa Tożsamość liczy się wyłącznie jako „Tożsamość nakładająca [Combustion], [Laceration] i [Breath]”[TabExplain]\n\nPo spełnieniu warunków zmienia muzykę walki na czas tego spotkania (wyłączając niektóre walki)

17. [AI · summary] 받는 피해를 거미집 인격에게 전가
   źródło: Passives.json :: dataList[id=1041502].summary
   EN: Transfer damage taken to The House of Spiders Identities
   PL: Przenosi otrzymane obrażenia na Tożsamości Domu Pająków

18. [AI · desc] 턴 시작시 무작위 적 1명에게 [SojiRyoshuEchoFuture] 부여 (집중 전투인 경우, 본체로 판정)\n- 사망한 아군 거미집 소속 인격 3명당, 추가로 무작위 적 1명에게 [SojiRyoshuEchoFuture] 부여 (최대 3개 생성)\n- 전투 시작 시 [SojiRyoshuEchoFuture]이 부여된 적을 기본 공격 스킬 메인 타겟으로 지정했으면, 해당 스킬 사용 전 ‘필연쇄’로 일방 공격함. (턴당 1회)\n- [SojiRyoshuEchoFuture]을 보유한 대상에게 기본 공격 스킬 사용시,\n · 해당 스킬 코인이 모두 [SuperCoin]으로 변경되고, 최종 위력 +1\n · [SojiRyoshuEchoPast] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1041504].desc
   EN: Turn Start: Inflict [SojiRyoshuEchoFuture] on a random enemy (in Focused Encounters, the Core)\n- Inflict [SojiRyoshuEchoFuture] on 1 additional random enemy for every 3 defeated The House of Spiders allied Identities (max 3)\n- Combat Start: If an enemy that has [SojiRyoshuEchoFuture] is the main target of this unit's Base Attack Skills, use "Inevitable Termination" as an Unopposed Attack before using the said Base Attack Skill (once per turn)\n- On Base Attack Skill Use against target that has [SojiRyoshuEchoFuture],\n · Convert all Coins of the said Skill into [SuperCoin]s and gain Final Power +1\n · Gain 1 [SojiRyoshuEchoPast] (once per turn)
   PL: Na początku tury nakłada [SojiRyoshuEchoFuture] na 1 losowego wroga (w walce skupionej: na trzon)\n- Za każde 3 pokonane sojusznicze Tożsamości Domu Pająków nakłada dodatkowo [SojiRyoshuEchoFuture] na 1 losowego wroga (maks. 3)\n- Na początku walki jeżeli wrogowie z [SojiRyoshuEchoFuture] są głównym celem podstawowych Umiejętności ataku tej jednostki, przed użyciem tej Umiejętności używa „Nieuchronnej Egzekucji” jako ataku nieopartego (1 raz na turę)\n- Przy użyciu podstawowej Umiejętności ataku na celu z [SojiRyoshuEchoFuture],\n · wszystkie monety tej Umiejętności zmieniają się w [SuperCoin] i zyskuje Moc Końcową +1\n · zyskuje 1 [SojiRyoshuEchoPast] (1 raz na turę)

19. [AI · desc] 기본 스킬 적중 시 [BearClawWoundAlly] 1 부여\n- 이 효과는 스킬에서 부정적인 효과를 부여하는 것으로 취급됨\n\n턴 종료 시 이번 전투 동안 자신이 [BearClawWoundAlly]를 10 이상 부여했으면, [FaubismMaskMeursault] 얻음\n\n약지 야수파 도슨트 로쟈의 ‘크리틱’ 스킬 코인 시작 시, 약지 야수파 스튜던트 뫼르소가 [TestWaitingMeursault] 얻음
   źródło: Passives.json :: dataList[id=1051502].desc
   EN: On Hit with a Base Skill: Inflict 1 [BearClawWoundAlly]\n- This counts as "inflicting negative effects with the Skill"\n\nTurn End: If this unit has inflicted 10+ [BearClawWoundAlly] during this Encounter, gain [FaubismMaskMeursault]\n\nAt Coin Start of The Ring Fauvist Docent Rodion's "Critique" Skill, The Ring Fauvist Student Meursault gains [TestWaitingMeursault]
   PL: Przy trafieniu podstawową Umiejętnością nakłada 1 [BearClawWoundAlly]\n- Ten efekt liczy się jako „nakładanie negatywnych efektów Umiejętnością”\n\nNa koniec tury jeżeli nakładanie 10+ [BearClawWoundAlly] w tym spotkaniu, zyskuje [FaubismMaskMeursault]\n\nNa początku monety Umiejętności „Krytyka” Tożsamości Docent fowizmu Serdecznego Palca Rodion Tożsamość Student fowizmu Serdecznego Palca Meursault zyskuje [TestWaitingMeursault]

20. [AI · name] 약지 야수파 스튜던트
   źródło: Passives.json :: dataList[id=1051502].name
   EN: The Ring Fauvist Student
   PL: Student fowizmu Serdecznego Palca

21. [AI · desc] 전투 시작시 자신이 수비스킬을 장착하지 않고 일방공격 당할 예정이면, [SupportProtect] 수치가 가장 낮은 무작위 흑수 아군 (최대 공명 수 / 3)명에게 [HeishouSupportProtect] 1 부여. (최대 2명, 인격 당 1회. [SupportProtect]를 획득하는 스킬 보유 인격 제외)\n\n이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고 해당 턴 동안 체력이 1로 유지되며, [CondensedBlood] 1 얻음 (전투 당 1회)\n\n자신의 [CondensedBlood] 1 당 스킬 피해량 +3%\n\nE.G.O 스킬 ‘오혈읍루 - 종’ 발동 시, 공격 종료시 사망 효과가 발동하지 않고 최대 체력의 60% 회복. 다음 턴부터 매 턴 시작시마다 [AttackDmgUp] 1 얻음 (전투 당 1회)
   źródło: Passives.json :: dataList[id=1061301].desc
   EN: Combat Start: If this unit did not equip a Defense Skill and is about to take an Unopposed Attack, apply 1 [HeishouSupportProtect] to (highest Reson. / 3) random Heishou Pack allies that have the least [SupportProtect] Stacks (max 2 allies; once per Identity; excludes Identities that have Skills that gain [SupportProtect])\n\nIn this Encounter, when this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn, and it gains 1 [CondensedBlood] (once per Encounter)\n\nThis unit's Skills deal +3% damage for every [CondensedBlood] on self\n\nWhen activating the E.G.O Skill 'Tears[TabExplain] of the Tarnished Blood[TabExplain] - The End', nullify the death effect in its Attack End effects; instead, heal 60% HP. Starting next turn, gain 1 [AttackDmgUp] at every Turn Start (once per Encounter)
   PL: Na początku walki jeżeli nie wyposażyła Umiejętności obrony i jest celem nadchodzącego ataku nieopartego, nakłada 1 [HeishouSupportProtect] na (najwyższy Rezonans / 3) losowych sojuszniczych Watah Heishou z najmniejszą liczbą stosów [SupportProtect] (maks. 2 sojuszników; 1 raz na Tożsamość; wyłączając Tożsamości z Umiejętnościami zyskującymi [SupportProtect])\n\nW tym spotkaniu, gdy ta jednostka otrzymuje obrażenia redukujące HP do 0, unieważnia te obrażenia; jej HP nie spada poniżej 1 w tej turze i zyskuje 1 [CondensedBlood] (1 raz na spotkanie)\n\nUmiejętności tej jednostki zadają +3% obrażeń za każde 1 [CondensedBlood]\n\nPrzy uruchomieniu Umiejętności E.G.O „Łzy Skażonej Krwi - Kres” na koniec ataku efekt śmierci nie uruchamia się, zamiast tego odzyskuje 60% Maks. HP. Od następnej tury zyskuje 1 [AttackDmgUp] na początku każdej tury (1 raz na spotkanie)

22. [AI · summary] 체력이 0이 되는 피해를 받으면 사망하지 않고 [CondensedBlood] 얻음\n'오혈읍루-종' 발동 시 사망 효과를 무시하고 체력 회복, [AttackDmgUp] 얻음
   źródło: Passives.json :: dataList[id=1061301].summary
   EN: When taking damage that brings this unit's HP to 0, nullify death, and gain [CondensedBlood]\nWhen activating 'Tears[TabExplain] of the Tarnished Blood[TabExplain]', nullify death, heal HP, and gain [AttackDmgUp]
   PL: Gdy otrzymuje obrażenia redukujące HP do 0, nie ginie i zyskuje [CondensedBlood]\nPrzy uruchomieniu „Łzy Skażonej Krwi - Kres” ignoruje efekt śmierci, odzyskuje HP i zyskuje [AttackDmgUp]

23. [AI · name] 원한 문신 공명
   źródło: Passives.json :: dataList[id=1071503].name
   EN: Vengeance Tattoo Resonance
   PL: Rezonans Tatuażu urazy

24. [AI · desc] 거미집 엄지 아비 로쟈가 전장에 있을 경우, 다음 효과 발동\n(자신이 패닉 또는 흐트러진 턴 제외)\n- 거미집 엄지 아비 로쟈가 [FutureEyeOnRodion]이 있을 때 적에게 기본 스킬 적중 시,\n해당 공격 종료 시점에 대상에게 ‘팔레르모 스파다’로 일방 공격 (턴당 1회)\n- 전투 시작 시 거미집 엄지 아비 로쟈가 [FutureEyeOffRodion]이 있는 상태에서 적으로부터 일방 공격으로 지정된 스킬이 있으면,\n거미집 엄지 제자 히스클리프가 [SupportProtect] 1 얻음\n(이 [SupportProtect]는 거미집 엄지 아비 로쟈를 대상으로만 발동)
   źródło: Passives.json :: dataList[id=1071603].desc
   EN: If The House of Spiders: The Thumb Nursefather Rodion is on the field, activate the following:\n(Does not activate in turns where this unit is Panicked or Staggered)\n- When The Thumb Nursefather Rodion (that has [FutureEyeOnRodion]) hits an enemy with a Base Skill, at its Attack End, follow up with "La Spada di Palermo" as an Unopposed Attack against the target (once per turn)\n- Combat Start: When The Thumb Nursefather Rodion (that has [FutureEyeOffRodion]) is targeted by an enemy's Unopposed Skill, The Thumb Apprentice Heathcliff gains 1 [SupportProtect]\n(This [SupportProtect] activates only for The House of Spiders: The Thumb Nursefather Rodion)
   PL: Jeżeli Dom Pająków: Piastun z Kciuka Rodion jest na polu, uruchamia poniższe efekty:\n(nie aktywuje w turze Paniki albo Przełamania tej jednostki)\n- Gdy Abi Kciuka Rodion (posiadająca [FutureEyeOnRodion]) trafia wroga podstawową Umiejętnością, na koniec tego ataku podąża „La Spada di Palermo” jako atak nieoparty przeciwko celowi (1 raz na turę)\n- Na początku walki, jeżeli Abi Kciuka Rodion (posiadająca [FutureEyeOffRodion]) jest celem ataku nieopartego wroga, Uczeń z Kciuka Heathcliff zyskuje 1 [SupportProtect]\n(ten [SupportProtect] uruchamia się wyłącznie dla Dom Pająków: Piastun z Kciuka Rodion)

25. [AI · desc] 스테이지 시작 시 사망한 상태거나 전투 중 사망 시,\n거미집의 검 료슈 인격이 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 기본 스킬로 합 승리 시 [Vibration] 2를 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (턴당 2회)
   źródło: Passives.json :: dataList[id=1071604].desc
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- On Clash Win using a Base Skill, inflict 2 [Vibration] and trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (2 times per turn)
   PL: Jeżeli ginie na początku spotkania albo podczas walki, Ostrze Domu Pająków Ryōshū zyskuje poniższe efekty:\n- Zyskuje 1 [SojiRyoshuEchoPast]\n- Przy wygranej w starciu podstawową Umiejętnością nakłada 2 [Vibration] i wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1 (2 razy na turę)

26. [AI · desc] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091602].desc
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym wejściu na pole spotkania zyskuje 30 [FutureEyeOnRodion]\nPrzy 0 stosów [FutureEyeOnRodion], [FutureEyeOnRodion] zamienia się w [FutureEyeOffRodion]\n\nPrzy posiadaniu [FutureEyeOnRodion] uruchamia poniższe efekty:\n- W starciu zyskuje 1 [LookingFutureRodion] przy każdym starciu (5 razy na Umiejętność)\n- Przy otrzymaniu ataku nieopartego, ataku [SuperCoin] albo przegranej w starciu z Umiejętnością ataku stosuje Umiejętność „Przeczuwanie” (1 raz na turę)\n\n[FutureEyeOnRodion] zmniejsza się w następujących warunkach:\n- Traci 1 [FutureEyeOnRodion] przy każdym starciu\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu otrzymania ataku nieopartego albo ataku [SuperCoin] traci 3 [FutureEyeOnRodion]\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu przegranej w starciu traci 5 [FutureEyeOnRodion]\n\nPoniższe warunki powodują zyskanie [ObsessionAndGreedRodion] w następnej turze:\n- Jeżeli stos [FutureEyeOnRodion] spadnie do 0\n- Jeżeli zostanie Przełamana\n- Jeżeli Dom Pająków: Uczeń z Kciuka Heathcliff ginie (jeżeli ta Tożsamość już nie żyje, gdy ta jednostka Wchodzi z rezerwy, zyskuje [ObsessionAndGreedRodion] na początku tury)\n\nNa koniec tury, jeżeli po raz pierwszy w tym spotkaniu zostaje Przełamana, dochodzi z Przełamania (z wyłączeniem wymuszonego Przełamania)

27. [AI · desc] 스테이지 시작 시 사망한 상태거나 전투 중 사망 시, 거미집의 검 료슈 인격이 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 수비 스킬 코인 위력 +1, 보호막을 보유한 대상에게 가하는 기본 공격 스킬 피해량 +10%
   źródło: Passives.json :: dataList[id=1091604].desc
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- Defense Skill Coin Power +1, Base Attack Skills deal +10% damage against targets that have Shield
   PL: Jeżeli ginie na początku spotkania albo podczas walki, Ostrze Domu Pająków Ryōshū zyskuje poniższe efekty:\n- Zyskuje 1 [SojiRyoshuEchoPast]\n- Moc Monet Umiejętności obrony +1, podstawowe Umiejętności ataku zadają +10% obrażeń celom posiadającym Tarczę

28. [AI · desc] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n<style="highlight">자신의 [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경된 턴 종료 시, 다음 효과 발동\n- [FullReload] (전투당 1회)\n- 다음 턴 시작 시 조작 슬롯에 ‘처분’이 없다면, 기본 스킬 하나를 ‘처분’으로 변경 (가장 왼쪽 슬롯의 위 스킬 우선)</style>\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091612].desc
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\n<style="highlight">At the end of the turn this unit's [FutureEyeOnRodion] is converted into [FutureEyeOffRodion], activate the following effects:\n- [FullReload] (once per Encounter)\n- At the start of the next turn, if this unit has no "Disposal" on its Dashboard, replace a Base Skill with "Disposal" (prioritizes the Skill on the leftmost Slot's top row)</style>\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered due to damage for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym wejściu na pole spotkania zyskuje 30 [FutureEyeOnRodion]\nPrzy 0 stosów [FutureEyeOnRodion], [FutureEyeOnRodion] zamienia się w [FutureEyeOffRodion]\n\nPrzy posiadaniu [FutureEyeOnRodion] uruchamia poniższe efekty:\n- W starciu zyskuje 1 [LookingFutureRodion] przy każdym starciu (5 razy na Umiejętność)\n- Przy otrzymaniu ataku nieopartego, ataku [SuperCoin] albo przegranej w starciu z Umiejętnością ataku stosuje Umiejętność „Przeczuwanie” (1 raz na turę)\n\n[FutureEyeOnRodion] zmniejsza się w następujących warunkach:\n- Traci 1 [FutureEyeOnRodion] przy każdym starciu\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu otrzymania ataku nieopartego albo ataku [SuperCoin] traci 3 [FutureEyeOnRodion]\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu przegranej w starciu traci 5 [FutureEyeOnRodion]\n\n<style="highlight">Na koniec tury, w której [FutureEyeOnRodion] zamieniło się w [FutureEyeOffRodion], uruchamia poniższe efekty:\n- [FullReload] (1 raz na spotkanie)\n- Na początku następnej tury, jeżeli nie ma „Utylizacji” na panelu, zamienia jedną podstawową Umiejętność na „Utylizacja” (najpierw górna Umiejętność lewego slotu)</style>\n\nPoniższe warunki powodują zyskanie [ObsessionAndGreedRodion] w następnej turze:\n- Jeżeli stos [FutureEyeOnRodion] spadnie do 0\n- Jeżeli zostanie Przełamana\n- Jeżeli Dom Pająków: Uczeń z Kciuka Heathcliff ginie (jeżeli ta Tożsamość już nie żyje, gdy ta jednostka Wchodzi z rezerwy, zyskuje [ObsessionAndGreedRodion] na początku tury)\n\nNa koniec tury, jeżeli po raz pierwszy w tym spotkaniu zostaje Przełamana obrażeniami, dochodzi z Przełamania (z wyłączeniem wymuszonego Przełamania)

29. [AI · desc] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어를 편성하면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사 돈키호테로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테가 편성 해제되면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 싱클레어로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 돈키호테 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1101702].desc
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Sinclair automatically equips Don Quixote's Identity as <noparse>Wedge Office</noparse> Fixer Don Quixote\n- When <noparse>Wedge Office</noparse> Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Sinclair (If <noparse>Wedge Office</noparse> Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL: W menu wyposażenia drużyny:\n- Wybranie <noparse>Wedge Office</noparse> Fikser Sinclair automatycznie wybiera Tożsamość Don Quixote jako <noparse>Wedge Office</noparse> Fikser Don Quixote\n- Odwołanie <noparse>Wedge Office</noparse> Fikser Don Quixote automatycznie wybiera Tożsamość Sinclair jako najnowszą wybraną Tożsamość, która nie jest <noparse>Wedge Office</noparse> Fikser Sinclair (jeżeli Tożsamość <noparse>Wedge Office</noparse> Fikser Sinclair była już wybrana przy wejściu do menu wyposażenia, jej odwołanie automatycznie wybierze Grzesznik LCB Sinclair)\n\nOd początku tury do rozpoczęcia walki, jeżeli Szybkość jest niższa niż Szybkość sojusznika Tożsamości <noparse>Wedge Office</noparse> Fikser Don Quixote, Szybkość rośnie, aż wartości się zrównają (ten efekt nie uruchamia się, jeżeli którakolwiek z tych dwóch Tożsamości ma -45 Poczytalności albo działa na nią efekt unieruchamiający Szybkość)

30. [AI · desc] 턴 종료시\n- 해당 턴에 아군에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBook]을 부여\n- 해당 턴에 자신에게 스킬로 가장 많이 피해를 준 적 1명에게 [RetaliationBookSpiderOutis]을 부여\n\n전투 시작 시 질투 공명 1당 [ResentmentSpiderOutis] 1 얻음 (최대 7)\n\n전투 중 아래 조건 만족 시 [ResentmentSpiderOutis] 2 얻음\n- 자신이 다른 캐릭터의 스킬로 피격 시 (턴당 2회)\n- 거미집 중지 제자 이스마엘이 다른 캐릭터의 스킬로 피격 시 (턴당 1회)\n\n전투 중 아래 조건을 만족 시 [ResentmentSpiderOutis] 1 얻음 (자신 및 거미집 중지 제자 이스마엘은 대상에서 제외)\n- 중지 소속 아군이 다른 캐릭터의 스킬로 피격 시 (인격별 턴당 1회)\n- 거미집 소속 아군이 다른 캐릭터의 스킬로 피격 시 (인격별 턴당 1회)\n\n자신이 [ResentmentSpiderOutis]을 얻을 때, 대상이 [RetaliationBook]이면, 추가로 1 얻음\n\n자신이 [ResentmentSpiderOutis]을 5 소모할 때 마다 [ReinforcedTattooSpiderOutis] 1 얻음\n\n【거미집 중지 제자 이스마엘 전용 효과】\n거미집 중지 아비 오티스가 다른 캐릭터의 스킬로 피격 시, 이스마엘이 [ResentmentIshmael] 2 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1111501].desc
   EN: Turn End:\n- Apply [RetaliationBook] on the unit that dealt the most Skill damage to an ally\n- Apply [RetaliationBookSpiderOutis] on the unit that dealt the most Skill damage to this unit\n\nCombat Start: Gain 1 [ResentmentSpiderOutis] for every Envy Reson. (max 7)\n\nIf the following conditions are met during the Combat Phase, gain 2 [ResentmentSpiderOutis]\n- When this unit is hit by another unit's Skill (2 times per turn)\n- When The House of Spiders: The Middle Apprentice Ishmael is hit by another unit's Skill (once per turn)\n\nIf the following conditions are met during the Combat Phase, gain 1 [ResentmentSpiderOutis] (this unit and The House of Spiders: The Middle Apprentice Ishmael getting hit do not count toward either conditional below)\n- When a The Middle ally is hit by another unit's Skill (once per turn per Identity)\n- When a The House of Spiders ally is hit by another unit's Skill (once per turn per Identity)\n\nWhen this unit gains [ResentmentSpiderOutis], if the target has [RetaliationBook], gain an additional Stack of [ResentmentSpiderOutis]\n\nGain 1 [ReinforcedTattooSpiderOutis] every time this unit consumes 5 [ResentmentSpiderOutis]\n\n【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】\nWhen The House of Spiders: The Middle Nursefather Outis is hit by another unit's Skill, Ishmael gains 2 [ResentmentIshmael] (once per turn)
   PL: Na koniec tury:\n- Nakłada [RetaliationBook] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami sojusznikowi\n- Nakłada [RetaliationBookSpiderOutis] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami tej jednostce\n\nNa początku walki zyskuje 1 [ResentmentSpiderOutis] za każde 1 Rezonansu Zazdrości (maks. 7)\n\nPodczas fazy walki, po spełnieniu poniższych warunków, zyskuje 2 [ResentmentSpiderOutis]\n- Gdy zostanie trafiona Umiejętnością innej jednostki (2 razy na turę)\n- Gdy Dom Pająków: Uczeń ze Środkowego Palca Ishmael zostanie trafiony Umiejętnością innej jednostki (1 raz na turę)\n\nPodczas fazy walki, po spełnieniu poniższych warunków, zyskuje 1 [ResentmentSpiderOutis] (ta jednostka i trafienia Domu Pająków: Uczeń ze Środkowego Palca Ishmael nie liczą się do żadnego z poniższych warunków)\n- Gdy sojusznik Środkowego zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)\n- Gdy sojusznik Domu Pająków zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)\n\nZyskując [ResentmentSpiderOutis], jeżeli cel ma [RetaliationBook], zyskuje dodatkowo 1 stos\n\nZyskuje 1 [ReinforcedTattooSpiderOutis] za każde zużycie 5 [ResentmentSpiderOutis]\n\n【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】\nGdy Dom Pająków: Piastun ze Środkowego Palca Outis zostanie trafiona Umiejętnością innej jednostki, Ishmael zyskuje 2 [ResentmentIshmael] (1 raz na turę)

31. [AI · name] 앙갚음 장부 - 거미집 특별 조항
   źródło: Passives.json :: dataList[id=1111501].name
   EN: Book of Vengeance - The House of Spiders Special Clause
   PL: Księga Zemsty - Specjalny Paragraf Domu Pająków

32. [AI · desc] 거미집 중지 제자 이스마엘이 자신과 함께 전장에 있으면, 아래 효과 발동\n- 자신의 합 승리시 [DaughterEducationSpiderOutis] 1 얻음 (턴당 1회, 해당 턴에 자신이 처음 사용한 스킬이면, 추가로 1 얻음)\n- 자신의 스킬 적중시 [DaughterEducationSpiderOutis] 1 얻음 (턴당 1회, 파괴된 코인일 경우 얻지 않음)\n\n【거미집 중지 제자 이스마엘 전용 효과】\n- 이스마엘이 합 승리시 [GotAComplimentIshmael] 1 얻음 (턴당 1회, 해당 턴에 이스마엘이 처음 사용한 스킬이면, 추가로 1 얻음)\n- 이스마엘이 스킬 적중시 [GotAComplimentIshmael] 1 얻음 (턴당 1회, 파괴된 코인일 경우 얻지 않음, 해당 스킬이 반격으로 사용한 스킬 3이면, 추가로 1 얻음)
   źródło: Passives.json :: dataList[id=1111504].desc
   EN: If The House of Spiders: The Middle Apprentice Ishmael is on the field alongside this unit, activate the following effects:\n- On Clash Win, gain 1 [DaughterEducationSpiderOutis] (once per turn; if it was the first Skill this unit used in that turn, gain 1 additional [DaughterEducationSpiderOutis])\n- On Hit using a Skill, gain 1 [DaughterEducationSpiderOutis] (once per turn; does not gain [DaughterEducationSpiderOutis] from using Cracked Coins)\n\n【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】\n- When Ishmael wins a Clash, Ishmael gains 1 [GotAComplimentIshmael] (once per turn; if it was the first Skill Ishmael used in that turn, Ishmael gains 1 additional [GotAComplimentIshmael])\n- On Hit using Ishmael's Skill, Ishmael gains 1 [GotAComplimentIshmael] (once per turn; does not gain [GotAComplimentIshmael] from using Cracked Coins; if the Skill that hit was Skill 3 activated as a Counter, gain 1 additional [GotAComplimentIshmael])
   PL: Jeżeli Dom Pająków: Uczeń ze Środkowego Palca Ishmael jest na polu bitwy wraz z tą jednostką, uruchamia poniższe efekty:\n- Przy wygranej w starciu zyskuje 1 [DaughterEducationSpiderOutis] (1 raz na turę; jeżeli była to pierwsza użyta Umiejętność w tej turze, zyskuje dodatkowo 1)\n- Przy trafieniu Umiejętnością zyskuje 1 [DaughterEducationSpiderOutis] (1 raz na turę; nie zyskuje przy użyciu popękanych monet)\n\n【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】\n- Przy wygranej starcia przez Ishmael zyskuje on 1 [GotAComplimentIshmael] (1 raz na turę; jeżeli była to pierwsza Umiejętność Ishmael w tej turze, zyskuje dodatkowo 1)\n- Przy trafieniu Umiejętnością Ishmael zyskuje 1 [GotAComplimentIshmael] (1 raz na turę; nie zyskuje przy użyciu popękanych monet; jeżeli Umiejętność 3 była użyta jako Kontra, zyskuje dodatkowo 1)

33. [AI · desc] 스테이지 시작시 사망한 상태거나 전투 중 사망 시, 거미집의 검 료슈가 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 받는 피해 -20%\n- 피격 시 [AttackUp] 1 얻음 (턴당 2회)
   źródło: Passives.json :: dataList[id=1111505].desc
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- Take -20% damage\n- When hit, gain 1 [AttackUp] (2 times per turn)
   PL: Jeżeli ginie na początku sceny albo podczas spotkania, Miecz Domu Pająków Ryōshū zyskuje poniższe efekty:\n- Zyskuje 1 [SojiRyoshuEchoPast]\n- Otrzymuje -20% obrażeń\n- Przy trafieniu zyskuje 1 [AttackUp] (2 razy na turę)

34. [AI · desc] [MiddleFatherSwordFourOutis] 상태면, 체력이 20% 미만인 아군이 적과의 합에서 패배했을 때 해당 적을 메인 타겟, 해당 아군을 서브 타겟으로 타겟팅한 ‘가족을 위해 희생하는 딸램의 마음, 잊지 않고 갚아주지’를 사용함 (전투당 1회)\n- 거미집 중지 제자 이스마엘은 체력 조건을 대신 30%로 판정함\n\n해당 스킬로 중지 소속 아군을 처치 했을 경우, 다음 턴에 [VioletDamageUp] 1 얻음\n- 거미집 중지 제자 이스마엘을 처치 했을 경우, 대신 다음 턴에 [MidFamilyOutis] 얻음
   źródło: Passives.json :: dataList[id=1111506].desc
   EN: When this unit has [MiddleFatherSwordFourOutis]: When an ally that has less than 20% HP loses a Clash against an enemy, use "Good Girl. Your Sacrifice for the Family Won't Be Forgotten." Skill that targets the enemy as the main target and the said ally as the sub-target (once per Encounter)\n- The House of Spiders: The Middle Apprentice Ishmael has a 30% HP conditional instead of 20%\n\nIf this Skill killed an ally in The Middle, gain 1 [VioletDamageUp] next turn\n- If this Skill killed The House of Spiders: The Middle Apprentice Ishmael, gain [MidFamilyOutis] next turn instead
   PL: W stanie [MiddleFatherSwordFourOutis], gdy sojusznik z HP poniżej 20% przegrywa starcie z wrogiem, stosuje „Dobra Dziewczynka. Twoja Ofiara dla Rodziny Nie Zostanie Zapomniana.” celującego w tego wroga jako główny cel i tego sojusznika jako cel dodatkowy (1 raz na spotkanie)\n- Dom Pająków: Uczeń ze Środkowego Palca Ishmael zamiast tego traktuje warunek HP jako 30%\n\nJeżeli ta Umiejętność pokonuje sojusznika Środkowego, zyskuje 1 [VioletDamageUp] w następnej turze\n- Jeżeli pokonuje Dom Pająków: Uczeń ze Środkowego Palca Ishmael, zamiast tego zyskuje [MidFamilyOutis] w następnej turze

35. [AI · desc] 밤의 송곳 카피타노 그레고르의 ‘메르체’는 외부 효과로 재사용된 경우를 제외하고 턴당 최대 2회 사용 가능
   źródło: Passives.json :: dataList[id=1121302].desc
   EN: Unless Reused via external effects, Night Awl Capitano Gregor's Skill 'Mercé' can be used up to 2 times per turn
   PL: Umiejętność „Mercé” Tożsamości Capitano Nocnych Szydeł Gregor może być użyta maks. 2 razy na turę, z wyjątkiem ponownego użycia zewnętrznymi efektami

36. [AI · name] 붉은시선
   źródło: Passives.json :: dataList[id=999901].name
   EN: The Red Gaze
   PL: Czerwone Spojrzenie

37. [AI · desc] 공격 직전 대상에게 [Burst]이 있으면, 20%확률로 [Burst] 횟수 1 증가\n대상에게 [ThornNoose]를 부여할 때, 가시 올가미를 생성함.
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837601].desc
   EN: If the target has [Burst] immediately before attack, 20% chance to inflict +1 [Burst] Count\nWhen inflicting [ThornNoose], generate a 'Barbed Lasso' Unit.
   PL: jeżeli cel ma [Burst] bezpośrednio przed atakiem, 20% szans na nałożenie 1 Licznika [Burst]\nprzy nakładaniu [ThornNoose] tworzy jednostkę „Kolczasta Pętla”.

38. [AI · desc] 생성된 가시 올가미만큼 속도가 증가함.
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837602].desc
   EN: Gain Speed equal to the generated 'Barbed Lasso' Unit on the field
   PL: zyskuje Szybkość równą liczbie utworzonych na polu jednostek „Kolczasta Pętla”

39. [AI · name] 검지 아비 뤼엔
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134701].name
   EN: Rien, The Index Nursefather
   PL: Rien, Piastun ze Wskaziciela

40. [AI · name] 걸어다니는 봉이닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139501].name
   EN: Bongy Chicken Struts
   PL: Bongi Kroczy Dumnie

41. [AI · name] 힘이 쑥쑥 봉이닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139701].name
   EN: Bongy Chicken Beefs Up
   PL: Bongi Nabiera Krzepy

42. [AI · desc] 전투 내 ‘엄지 제자 - 루치오’가 있는 동안 받는 최종 피해량 -50%
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137901].desc
   EN: Take -50% final damage if "The Thumb Apprentice - Lucio" is on the field
   PL: otrzymuje o 50% mniej końcowych obrażeń, jeżeli „Uczeń z Kciuka - Lucio” jest na polu walki

43. [AI · desc] ‘엄지 제자 - 루치오’가 전투 불능이 되면, 패시브 ‘사냥 시간’이 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137906].desc
   EN: When "The Thumb Apprentice - Lucio" is defeated, activate "Time to Hunt" Passive
   PL: gdy „Uczeń z Kciuka - Lucio” zostanie pokonany, uruchamia się passivka „Time to Hunt”

44. [AI · desc] 피격 시 혹은 ‘엄지 제자 - 루치오’가 전투 불능이 되면, 다음 턴에 [ObsessionAndGreed] 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137909].desc
   EN: When hit, or when "The Thumb Apprentice - Lucio" is defeated, gain [ObsessionAndGreed] next turn
   PL: gdy jednostka zostanie trafiona albo gdy „Uczeń z Kciuka - Lucio” zostanie pokonany, zyskuje [ObsessionAndGreed] w następnej turze

45. [AI · name] 검지 아비 뤼엔
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138001].name
   EN: Rien, The Index Nursefather
   PL: Rien, Piastun ze Wskaziciela

46. [AI · desc] 스테이지 시작시 [HeatingWireOffSpider]를 가지고 시작함\n\n턴 시작 시 자신이 보유한 [GotACompliment]가 3 이상이면 [HeatingWireOnSpider]으로 바뀌고, [Laceration]을 부여하는 스킬로 [Combustion]을 추가로 부여함\n- 턴 종료시 자신이 보유한 [GotACompliment]가 3 미만이면 [HeatingWireOnSpider]이 [HeatingWireOffSpider]로 전환됨\n\n중지 아비 - 마티아스가 [MiddleFatherSwordFour] 보유 시, [HeatingWireOffSpider] 상태가 되지 않음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138801].desc
   EN: Begins Encounter with [HeatingWireOffSpider]\n\nTurn Start: At 3+ [GotACompliment], gain [HeatingWireOnSpider] and also inflict [Combustion] with Skills that inflict [Laceration]\n- Turn End: At less than 3 [GotACompliment], convert this unit's [HeatingWireOnSpider] to [HeatingWireOffSpider]\n\nIf "The Middle Nursefather - Matthias" has [MiddleFatherSwordFour], this unit does not enter [HeatingWireOffSpider] state
   PL: rozpoczyna walkę ze stanem [HeatingWireOffSpider]\n\nna początku tury, jeżeli jednostka ma 3+ [GotACompliment], zyskuje [HeatingWireOnSpider] i dodatkowo nakłada [Combustion] Umiejętnościami nakładającymi [Laceration]\n- na koniec tury, jeżeli jednostka ma mniej niż 3 [GotACompliment], zmienia [HeatingWireOnSpider] w [HeatingWireOffSpider]\n\njeżeli „Piastun ze Środkowego Palca - Matthias” ma [MiddleFatherSwordFour], jednostka nie przechodzi w stan [HeatingWireOffSpider]

47. [AI · desc] 약지 아비 등장 시 자신의 정신력이 20미만이면, 정신력이 20이 됨
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141706].desc
   EN: At less than 20 SP when the Ring Nursefather enters the Encounter, heal SP to 20
   PL: gdy Piastun z Serdecznego Palca wchodzi na etap, jeżeli SP jednostki poniżej 20, przywraca SP do 20

48. [AI · desc] - 턴 시작 시 [SupportProtect] 3 얻음\n- 엄지 아비가 합에서 승리하면, 해당 공격 종료 시 '콜피 소타니'로 일방 공격 (턴당 2회)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141801].desc
   EN: - Turn Start: Gain 3 [SupportProtect]\n- When the Thumb Nursefather wins a Clash, and uses an Attack against the target, follow up with "Colpi Sottani" as an Unopposed Attack against the same target (2 times per turn)
   PL: - na początku tury, zyskuje 3 [SupportProtect]\n- jeżeli Piastun z Kciuka wygra Starcie i użyje Ataku na cel, następuje po nim „Colpi Sottani” jako Atak Jednostronny przeciwko temu samemu celowi (2 razy na turę)

49. [AI · name] 걸어다니는 봉이닭
   źródło: Passives_Abnormality.json :: dataList[id=803401].name
   EN: Bongy Chicken Struts
   PL: Bongi Kroczy Dumnie

50. [AI · name] 힘이 쑥쑥 봉이닭
   źródło: Passives_Abnormality.json :: dataList[id=803701].name
   EN: Bongy Chicken Beefs Up
   PL: Bongi Nabiera Krzepy

51. [AI · name] 검지 아비 뤼엔
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955101].name
   EN: Rien, The Index Nursefather
   PL: Rien, Piastun ze Wskaziciela

52. [AI · desc] 스테이지 시작시, [YellowHarpoon]을 얻음\n\n턴 시작시 중지 아비의 [ReinforcedTattooSpider]이 2이고 자신의 정신력이 0 이상이면, [YellowHarpoonSin]을 얻음\n\n자신의 정신력이 0 미만이면, [YellowHarpoonSin] 제거
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000901].desc
   EN: Encounter Start: Gain [YellowHarpoon]\n\nTurn Start: If this unit has 0+ SP and The Middle Nursefather has 2 [ReinforcedTattooSpider], gain [YellowHarpoonSin]\n\nAt less than 0 SP, lose [YellowHarpoonSin]
   PL: Początek etapu: zyskuje [YellowHarpoon]\n\nPoczątek tury: jeżeli ta jednostka ma 0+ SP, a Piastun ze Środkowego Palca ma 2 [ReinforcedTattooSpider], zyskuje [YellowHarpoonSin]\n\nPrzy SP niższym niż 0 traci [YellowHarpoonSin]

53. [AI · desc] 중지 아비가 레바테인 보유 시 [MosesSin]를 얻고,\n‘붉은 숨을 깊게 들이마신다.’를 매 턴 사용함\n\n[MosesRedBreathCharge]을 보유 중이면, 패닉 상태가 되지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 종료시 자신의 [MosesRedBreathCharge]이 3이면, 강력한 스킬을 사용함</color></mark></b></u>
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001002].desc
   EN: If the Middle Nursefather has Lævateinn, this unit gains [MosesSin] and uses 'Inhale Deep the Red Breath' every turn\n\nIf this unit has [MosesRedBreathCharge], becomes immune to Panic\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn End: At 3 [MosesRedBreathCharge], use a powerful Skill</color></mark></b></u>
   PL: Gdy Piastun ze Środkowego Palca ma Lævateinn, ta jednostka zyskuje [MosesSin] i każdej tury używa „Inhale Deep the Red Breath”\n\nJeżeli ta jednostka ma [MosesRedBreathCharge], nie przechodzi w Panikę\n\n<color=#ff6000><mark color=#ff000040><b><u>Koniec tury: przy 3 [MosesRedBreathCharge] używa potężnej Umiejętności</u></b></mark></color>

54. [AI · desc] ‘엄지 아비 - 발렌치나’가 [ObsessionAndGreed]를 보유하면, 다음 턴에 [VergiliusSin]을 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001205].desc
   EN: When 'The Thumb Nursefather - Valencina' has [ObsessionAndGreed], this unit gains [VergiliusSin] next turn
   PL: Gdy „Piastun z Kciuka - Valencina” ma [ObsessionAndGreed], ta jednostka zyskuje [VergiliusSin] w następnej turze

55. [AI · flavor] ‘내가 아라야를 이미 거미집 밖으로 피신시킨 것처럼 보여야만 한다.’\n\n‘아라야를 찾으러 따라오는 아비들을 처리하기 위해, 칼부림을 벌인 것처럼 보이게 한다.’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001501].flavor
   EN: 'I must make it look as though Araya is already safely out of the House of Spiders.'\n\n'I'll stage it by raising this blade against the Nursefathers—that should sell the story that I am trying to stop them from going after Araya.'
   PL: „Muszę wyglądać, jakbym już uratował Arayę i wyniósł ją z Domu Pająków.”\n\n„Ustawiam scenę: rąbam Ojców, którzy tropią Arayę — jakbym próbował ich powstrzymać.”

56. [AI · name] 약지 아비의 작품
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103601].name
   EN: The Ring Nursefather's Artwork
   PL: Dzieło Piastuna z Serdecznego Palca

57. [AI · desc] 특정 턴마다, 전봇대 부위가 [ElectricPolePower] 10 얻음\n[ElectricPolePower]의 효과로 0이 되어 소멸하면, 전봇대 부위가 파괴됨\n턴 종료 시까지 [ElectricPolePower]이 남아 있으면, 다음 턴에 강력한 스킬 사용
   źródło: Passives_Enemy-schema.json :: dataList[id=601101].desc
   EN: The "Telepole" Part gains 10 [ElectricPolePower] every specific turn\nIf [ElectricPolePower] is reduced to 0 due to its effects, the "Telepole" Part will be destroyed\nIf [ElectricPolePower] remains until Turn End, this unit uses a powerful Skill next turn
   PL: Część „Słup Telegraficzny” zyskuje 10 [ElectricPolePower] w określone tury\njeżeli [ElectricPolePower] spadnie do 0 przez swoje efekty, Część „Słup Telegraficzny” zostaje zniszczona\njeżeli [ElectricPolePower] utrzyma się do końca tury, jednostka używa potężnej Umiejętności w następnej turze

58. [AI · desc] 전봇대가 파괴되지 않았으면 공격 종료 시, [DogThunder] 1 얻음\n전봇대 피격 시, [DogThunder] 1 소모
   źródło: Passives_Enemy-schema.json :: dataList[id=601103].desc
   EN: While the Telepole isn’t broken, gain 1 [DogThunder] after an attack\nWhenever the Telepole is hit by an attack, lose 1 [DogThunder]
   PL: dopóki Słup Telegraficzny nie zostanie zniszczony, zyskuje 1 [DogThunder] po ataku\nza każdym razem, gdy Słup Telegraficzny zostanie trafiony atakiem, traci 1 [DogThunder]

59. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Enemy-schema.json :: dataList[id=601104].desc
   EN: When Telepole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Słup Telegraficzny zostaje Przełamany lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Alleyway Watchdog zostają w tej turze anulowane

60. [AI · name] 쥐는 자의 망치
   źródło: Passives_Enemy.json :: dataList[id=9100501].name
   EN: Hammer of the One Who Grips
   PL: Młot Dzierżącej
