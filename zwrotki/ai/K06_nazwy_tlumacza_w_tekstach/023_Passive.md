# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passive` · elementów: 10

1. [AI · name] 퍼져나가는 올가미
   źródło: Passive_Ego.json :: dataList[id=2020711].name
   EN: Sprawling Lasso
   PL: Rozprzestrzeniająca się Pętla

2. [AI · desc] 턴 시작 시, 자신과 현재 체력 비율이 가장 낮은 아군 1명의 체력을 자신의 최대 체력의 ([CuredFilm] 수치)%만큼 회복\n- 자신의 체력이 최대일 경우, 대신 현재 체력 비율이 가장 낮은 다른 아군 2명의 체력을 회복\n- 회복받는 대상의 체력이 25% 이하거나 흐트러짐 상태면, 이 효과로 회복하는 수치가 1.5배로 증가\n\n턴 종료 시 이번 전투에서 파우스트가 가장 마지막에 사용한 E.G.O 스킬이 명령 : 용해일 경우, [CuredFilm] 효과의 턴 종료 시 감소량이 1로 변경\n- 이 효과는 E.G.O 스킬을 사용한 턴부터 즉시 적용
   źródło: Passive_Ego.json :: dataList[id=2020911].desc
   EN: Turn Start: heal self and 1 ally with the lowest HP percentage by ([CuredFilm] Stack)% of this unit's max HP\n- If this unit is at max HP, heal 2 other allies with the lowest HP percentages instead\n- If the heal-receiving units are at 25% or lower HP, or are Staggered, multiply this effect's healing by 1.5\n\nTurn End: if the last E.G.O Skill Faust used during this Encounter was Command : Meltdown, lose only 1 Stack of [CuredFilm] at Turn End instead\n- This effect activates in the same turn the E.G.O Skill is used
   PL: Na początku tury leczy siebie i 1 sojusznika z najniższym procentem HP o ([CuredFilm] Stos)% Maks. HP tej jednostki\n- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników z najniższym procentem HP\n- jeżeli HP leczonych jednostek wynosi 25% lub mniej albo są Przełamane, mnoży leczenie tego efektu x 1,5\n\nNa koniec tury jeżeli ostatnią Umiejętnością E.G.O użytą przez Faust w tej walce było Rozkaz: Stopienie, na koniec tury [CuredFilm] traci zamiast tego tylko 1 Stos\n- ten efekt działa już w turze użycia Umiejętności E.G.O

3. [AI · desc] 체력이 25%미만일 때 <나사빠진 일격> E.G.O 스킬 사용시 매 턴마다 공격 위력 증가, 수비 위력 증가, 신속 3을 얻고, 3턴 뒤 사망함.
   źródło: Passive_Ego.json :: dataList[id=2050211].desc
   EN: If the E.G.O Skill <Screwloose Wallop> is used when this unit is at less than 25% HP, this unit gains 3 [Enhancement], [Endurance], and [Agility] every turn, but dies in 3 turns
   PL: przy HP niższym niż 25% użycie Umiejętności E.G.O <Cios bez Piątej Klepki> daje tej jednostce co turę 3 zwiększenia Mocy Umiejętności, Wytrzymałości i Szybkości, ale umiera ona po 3 turach

4. [AI · desc] 기본 공격 스킬로 적중 시, 자신의 ([FreischutzShotCount] / 3)만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 로보토미 E.G.O:: 마탄[TabExplain] 오티스 인격인 경우, 대신 자신의 [FreischutzShotCount]만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 대상의 [Combustion] 위력이 30 이상이면, 위 효과를 대신하여 [DarkFlame] 1 부여 (턴 당 최대 2회 부여)
   źródło: Passive_Ego.json :: dataList[id=2110811].desc
   EN: - On Hit with Base Attack Skills: inflict ([FreischutzShotCount] / 3) [Combustion] (3 times per turn)\n- For Lobotomy E.G.O::Magic Bullet[TabExplain] Outis Identity, inflict ([FreischutzShotCount]) [Combustion] instead (3 times per turn)\n- If the target has 30+ [Combustion], inflict 1 [DarkFlame] instead of the above effect (2 times per turn)
   PL: przy trafieniu Podstawową Umiejętnością Ataku, nakłada tyle [Combustion], ile wynosi ([FreischutzShotCount] / 3) (maks. 3 na turę)\n- w przypadku Tożsamości Outis Lobotomy E.G.O::Zaczarowana Kula[TabExplain], zamiast tego nakłada tyle [Combustion], ile wynosi [FreischutzShotCount] (maks. 3 na turę)\n- jeżeli Siła [Combustion] celu wynosi 30 lub więcej, zamiast tego nakłada 1 [DarkFlame] (maks. 2 na turę)

5. [AI · summary] (2) 마법소녀 인격, EGO의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].summary
   EN: (2) Magical Girl Identities / E.G.O deal +10% damage using Skills
   PL: (2) Tożsamości/E.G.O „Magiczna Dziewczynka" zadają +10% obrażeń Umiejętnościami

6. [AI · summary] (3) 모든 아군 빼기 코인 스킬 피해량 +10%, '눈물로 벼려낸 검' 공격 종료시, [DespairKnightEGOAlly] 1 부여
   źródło: Passive_Ego.json :: dataList[id=50002].summary
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAttack End of "The Sword Sharpened with Tears": Inflict 1 [DespairKnightEGOAlly]
   PL: (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku „The Sword Sharpened with Tears", nakłada 1 [DespairKnightEGOAlly]

7. [AI · desc] [SynergyActivationConditions]\n다음 [SynergyActivationConditions_ForthMatchFlame]을 만족한 4번째 성냥불 E.G.O가\n편성된 수에 따라 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n[SynergyActivationEffect]\n(2) 편성 창에 편성된 [PersonalityCombustion] 수가 3/5/7/10명 이상이면,\n4번째 성냥불 E.G.O의 피해량 20/40/60/80% 증가\n- 전투에 참여하지 않은 인격 포함\n- 해당 E.G.O 스킬의 공격 가중치보다 낮은 대상 1당, 피해량 +20%
   źródło: Passive_Ego.json :: dataList[id=50003].desc
   EN: [SynergyActivationConditions]\nActivate the [SynergyActivationEffect] based on the number of equipped 4th Match Flame E.G.O that meet the conditions stipulated in [SynergyActivationConditions_ForthMatchFlame] (includes Identities not on the field)\n\n[SynergyActivationEffect]\n(2) If 3+/5+/7+/10+ [PersonalityCombustion]s are equipped in the Team Loadout, 4th Match Flame E.G.O deals +20%/+40%/+60%/+80% damage\n- Includes Identities not on the field\n- Deal +20% damage for every excess Atk Weight beyond the # of actual targets
   PL: [SynergyActivationConditions]\nwywołuje [SynergyActivationEffect] w zależności od liczby wyposażonych E.G.O „Płomień Czwartej Zapałki" spełniających warunki z [SynergyActivationConditions_ForthMatchFlame] (wliczając Tożsamości nieuczestniczące w walce)\n\n[SynergyActivationEffect]\n(2) jeżeli w Oknie Składu wyposażono 3/5/7/10 lub więcej [PersonalityCombustion], E.G.O „Płomień Czwartej Zapałki" zadaje +20%/+40%/+60%/+80% obrażeń\n- wliczając Tożsamości nieuczestniczące w walce\n- zadaje +20% obrażeń za każdego 1 celu poniżej Wagi Ataku tej Umiejętności E.G.O

8. [AI · summary] (2) 4번째 성냥불 E.G.O 스킬 피해량 증가[TabExplain]
   źródło: Passive_Ego.json :: dataList[id=50003].summary
   EN: (2) 4th Match Flame E.G.O deals more damage
   PL: (2) Umiejętności E.G.O „Płomień Czwartej Zapałki" zadają więcej obrażeń[TabExplain]

9. [AI · desc] (3) 4번째 성냥불 E.G.O 스킬 공격 종료 시, 적중한 모든 타겟의 [BurningMatch] 횟수가 1 증가하고 적중한 대상에게 25만큼 [BurningMatch] 위력을 무작위로 나누어 부여 (각 E.G.O마다 턴당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=50004].desc
   EN: (3) At 4th Match Flame E.G.O Skill Attack End, inflict +1 [BurningMatch] Count on all targets hit and randomly inflict 25 [BurningMatch] Potency between targets hit (once per turn per E.G.O)
   PL: (3) na koniec ataku Umiejętności E.G.O „Płomień Czwartej Zapałki", zwiększa Licznik [BurningMatch] wszystkich trafionych celów o 1 i losowo rozdziela 25 Siły [BurningMatch] między trafionych celów (uruchamia się 1 raz na turę na każde E.G.O)

10. [AI · summary] (3) 4번째 성냥불 E.G.O 스킬 공격 종료 시, 적중한 타겟에게 [BurningMatch] 부여
   źródło: Passive_Ego.json :: dataList[id=50004].summary
   EN: (3) At 4th Match Flame E.G.O Skill Attack End, inflict [BurningMatch] on targets hit
   PL: (3) na koniec ataku Umiejętności E.G.O „Płomień Czwartej Zapałki", nakłada [BurningMatch] na trafione cele
