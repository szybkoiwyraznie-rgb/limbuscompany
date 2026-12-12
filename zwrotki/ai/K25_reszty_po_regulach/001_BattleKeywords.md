# Zwrotka AI K25 — reszty terminów po regułach (Przełamanie, Przygnębienie, Tożsamość, Grzesznik, Menedżer marki, Komnata Potępionych)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K25_reszty_po_regulach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 4

1. [AI · desc] 무작위 상대를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].desc
   EN: Stagger or eliminate a random target.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Przełamuje lub zabija losowy cel.\n\n- Na początku tury zdobywany przy Odblokowaniu - II\n- Maksymalna Łaska Nakazu osiągalna tym Nakazem: 9

2. [AI · desc] 자신을 포함한 아군이 무작위 수감자를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 지령의 가호가 6~8일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_2].desc
   EN: Stagger or eliminate a random Sinner, either by you or your ally.\n\n- Turn Start: At 6~8 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Ty lub sojusznik przełamujesz albo zabijasz losowego Grzesznika.\n\n- Na początku tury, przy 6–8 Łaskach Nakazu\n- Maksymalna Łaska Nakazu osiągalna tym Nakazem: 9

3. [AI · desc] - 최댓값: 30\n- 스킬 효과로 진동 폭발 시 이 효과 수치 1당, 나태 피해 1 입음 (최대 10, 스킬당 1회)\n- 턴 종료 시 수치가 4 이상이면, 다음 턴에 속박 1 얻음\n- 턴 시작 시 전장에 오트쿠튀르::르누아르 브랜드 매니저 돈키호테가 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=NoirNailDonQuixote].desc
   EN: - Max Stack: 30\n- Upon Tremor Burst due to Skill effects, take 1 Sloth damage for every Stack (max 10; once per Skill)\n- Turn End: At 4+ Stack, gain 1 Bind next turn\n- Turn Start: If Haute Couture::Le Noir Brand Manager Don Quixote is not on the field, expires
   PL: - Maks.: 30\n- Przy Wybuchu Drżenia z powodu efektu Umiejętności otrzymuje 1 obrażeń Lenistwa za każdą wartość (maks. 10, raz na Umiejętność)\n- Na koniec tury, przy 4 lub więcej wartości, zyskuje w następnej turze 1 Spętania\n- Na początku tury znika, jeśli na polu nie ma Haute Couture::Menedżer marki Le Noir Don Quixote

4. [AI · summary] <라만차랜드>소속이면, 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=ParadeConcentration].summary
   EN: <La Manchaland> Identities take less damage
   PL: Tożsamości <La Manchaland> otrzymują mniej obrażeń
