# Zwrotka AI K25 — reszty terminów po regułach (Przełamanie, Przygnębienie, Tożsamość, Grzesznik, Menedżer marki, Komnata Potępionych)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K25_reszty_po_regulach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 2

1. [AI · desc] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n르루주 시그니처 소맷자락[TabExplain] 부위가 공격 스킬 사용 시 정신력 5 회복
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].desc
   EN: Apply the [PanicChangeLock] effect\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nWhen the Le Rouge Signature Sleeve[TabExplain] Hem Part uses an Attack Skill, heal 5 SP
   PL: stosuje efekt [PanicChangeLock]\nPoczytalność nie spada poniżej -15\nprzy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Przygnębienia\n\ngdy Część Firmowego Rąbka Rękawa Le Rouge[TabExplain] użyje Umiejętności ataku, przywraca 5 SP

2. [AI · desc] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n이번 전투에서 흑운회 제3조장 미네에게 다음 효과 적용\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬과 합 진행 시, 합 위력 -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬로 받는 피해량 +(150/코인 수)%</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].desc
   EN: Apply the [PanicChangeLock] effect\n\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nIn this Encounter, apply the following effects on Mine, Patriarch of the Kurokumo Clan's Third Family:\n- <color=#ff6000><mark=#ff000040><b><u>In a Clash against Slash E.G.O Skills, Clash Power -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Take +(150 / # of Coins)% damage from Slash E.G.O Skills</u></b></mark></color>
   PL: stosuje efekt [PanicChangeLock]\nPoczytalność nie spada poniżej -15\nprzy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Przygnębienia\n\nw tej walce stosuje następujące efekty na Mine, Patriarchę Trzeciej Rodziny Klanu Kurokumo:\n- <color=#ff6000><mark=#ff000040><b><u>w Starciu przeciwko Umiejętnościom E.G.O atrybutu Cięcia, Moc Starcia -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +(150 / liczba monet)% obrażeń od Umiejętności E.G.O atrybutu Cięcia</u></b></mark></color>
