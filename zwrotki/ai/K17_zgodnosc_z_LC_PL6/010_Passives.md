# Zwrotka AI K17 — formy Tłumacza w tekstach AI według K17_spojnosc_z_tlumaczem.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K17_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 5

1. [AI · desc] 턴 종료 시, 생존한 아군이 2명 이하면 자신의 정신력을 10 소모하여 “해안의 폭주자” 2개체를 전장에 부름\n\n턴 종료시 현재 스테이지에 [NetherseaBrandUnit]이 존재하면, 다음 턴에 모든 시테러 개체에게 [Enhancement] 2 부여\n- [NetherseaBrandUnit] 단계 당 추가로 [AttackUp] 1 부여
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129104].desc
   EN: Turn End: if there are 2 or fewer surviving allies, consume 10 SP on self to summon 2 "Shell Sea Runner" units to the battlefield\n\nTurn End: if [NetherseaBrandUnit] exists in this Stage, apply 2 [Enhancement] next turn to all Sea Terror units\n- Apply 1 [AttackUp] as well for every Stage of [NetherseaBrandUnit]
   PL: na koniec tury, jeżeli ocalałych sojuszników jest 2 lub mniej, zużywa 10 SP jednostki, by przywołać 2 jednostki „Szaleniec z Wybrzeża” na pole walki\n\nna koniec tury, jeżeli [NetherseaBrandUnit] istnieje na tym etapie, nakłada 2 [Enhancement] w następnej turze wszystkim jednostkom Sea Terrorów\n- dodatkowo nakłada 1 [AttackUp] za każdy Etap [NetherseaBrandUnit]

2. [AI · summary] [NetherseaBrandUnit]이 존재하면, 다음 턴에 모든 시테러 개체에게 공격 버프 부여
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129104].summary
   EN: If there is [NetherseaBrandUnit] on the field, apply offensive buff next turn to all Sea Terror units
   PL: jeżeli istnieje [NetherseaBrandUnit] na polu walki, nakłada buff ofensywny w następnej turze wszystkim jednostkom Sea Terrorów

3. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -90%\n턴 시작 시, [Protection] 10 얻음\n\n턴 종료 시, [AbyssalVitality]을 소모하여 시테러 무리를 불러옴\n- 해안의 폭주자 또는 저해의 활주자가 전장에 셋 미만이면, 다음 턴에 대상의 합이 셋이 될 때까지 무작위로 불러오고 (소환한 수 x 4)만큼 소모\n- 심해의 정초자가 전장에 없으면, 다음 턴에 불러오고 8 소모\n- 심해의 분출자가 전장에 없으면, 다음 턴에 불러오고 12 소모\n- 발해의 수확자가 전장에 없으면, 다음 턴에 불러오고 20 소모
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129701].desc
   EN: Take -90% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking]\nTurn Start: gain 10 [Protection]\n\nTurn End: consume [AbyssalVitality] to summon Sea Terror horde\n- If there are fewer than 3 Shell Sea Runners or Deep Sea Sliders on the battlefield, randomly summon either of those units until there are a sum of 3 of them next turn and consume (# of summoned units x 4) [AbyssalVitality]\n- If Nethersea Founder isn't on the battlefield, consume 8 [AbyssalVitality] to summon it next turn\n- If Nethersea Spewer isn't on the battlefield, consume 12 [AbyssalVitality] to summon it next turn\n- If Basin Sea Reaper isn't on the battlefield, consume 20 [AbyssalVitality] to summon it next turn
   PL: otrzymuje o 90% mniej obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]\nna początku tury, zyskuje 10 [Protection]\n\nna koniec tury, zużywa [AbyssalVitality], by przywołać hordę Sea Terrorów\n- jeżeli na polu walki jest mniej niż 3 Biegaczy Wybrzeża albo Ślizgaczy Morskiej Niziny, losowo przywołuje jedną z tych jednostek, aż ich suma wyniesie 3 w następnej turze, i zużywa (liczba przywołanych jednostek x 4) [AbyssalVitality]\n- jeżeli Fundatora z Głębin nie ma na polu walki, zużywa 8 [AbyssalVitality], by przywołać go w następnej turze\n- jeżeli Wydzielacza Głębin nie ma na polu walki, zużywa 12 [AbyssalVitality], by przywołać go w następnej turze\n- jeżeli Żniwiarza z Zatoki nie ma na polu walki, zużywa 20 [AbyssalVitality], by przywołać go w następnej turze

4. [AI · desc] 자신이 불러온 시테러가 사망할 때마다, 대상의 최대 체력 100%만큼 고정 체력 피해를 입음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129702].desc
   EN: Every time a Sea Terror this unit summoned is killed, take fixed HP damage equal to the unit's max HP
   PL: za każdym razem, gdy przywołany przez tę jednostkę Sea Terror zginie, jednostka otrzymuje stałe obrażenia HP równe Maks. HP tej jednostki

5. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 해당 턴 동안 체력이 1로 유지됨 (전투당 1회)\n\n턴 종료 시 [Breath] 위력이 30 이상이면, 다음 턴에 속도 20으로 고정하고 맨 왼쪽 슬롯에 ‘육참’ 장착\n- 스킬 효과로 '육참'을 사용할 수 없으면, 이 효과는 발동하지 않음
   źródło: Passives_Assist-exme.json :: dataList[id=40004005].desc
   EN: In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn (once per Encounter)\n\nTurn End: At 30+ [Breath] Potency, fix this unit's Speed to 20 next turn and equip "Yield My Flesh" on the leftmost Skill Slot\n- If "Yield My Flesh" becomes inaccessible due to Skill effect, this effect does not activate
   PL: W tej walce: gdy ta jednostka ma otrzymać obrażenia obniżające jej HP do 0, nie otrzymuje ich, a przez resztę tury jej HP nie spada poniżej 1 (1 raz na walkę)\n\nKoniec tury: przy 30+ Siły [Breath] zamraża Szybkość tej jednostki na 20 w następnej turze i wyposaża „Poświęcić ciało” w skrajnie lewym slocie\n- jeżeli przez efekt Umiejętności „Poświęcić ciało” jest niedostępna, ten efekt nie działa
