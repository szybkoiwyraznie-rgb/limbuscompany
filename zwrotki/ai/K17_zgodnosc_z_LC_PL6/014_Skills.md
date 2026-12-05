# Zwrotka AI K17 — formy Tłumacza w tekstach AI według K17_spojnosc_z_tlumaczem.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K17_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 5

1. [AI · desc] 최대 위력이 가장 높은 스킬 슬롯을 우선 지정함\n[WhenUse] 이 스킬 종료 시까지\n- 자신의 [Breath] 1당, 공격으로 받는 피해량 -2% (최소 -80%)\n- 자신의 [Breath] 1당, 합 위력 -1 (최소 -30)\n- 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 ‘골단’ 사용\n[EndBattle] 다음 턴까지 ‘육참’ 사용 불가능
   źródło: Skills_Assist-exme.json :: dataList[id=40004004].levelList[level=1].desc
   EN: Targets the Skill Slot that has the highest max Power\n[WhenUse] Until this Skill ends:\n- Take -2% damage from Attacks for every [Breath] on self (min -80%)\n- Clash Power -1 for every [Breath] on self (min -30)\n- Cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Use "To Claim Their Bones" after being hit\n[EndBattle] Cannot use "Yield My Flesh" until next turn
   PL: celuje w Slot Umiejętności z najwyższą maksymalną Mocą\n[WhenUse] do końca tej Umiejętności:\n- otrzymuje o 2% mniej obrażeń z Ataków za każde 1 [Breath] tej jednostki (min. -80%)\n- Moc Starcia -1 za każde 1 [Breath] tej jednostki (min. -30)\n- nie przechodzi w Przełamanie od otrzymywanych obrażeń\n[WinDuel] zyskuje 5 [Breath]\n[DefeatDuel] po otrzymaniu trafienia używa „Zmiażdżyć kości”\n[EndBattle] do następnej tury nie może użyć „Poświęcić ciało”

2. [AI · abName] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].abName ; dataList[id=2060211].levelList[level=3].abName ; dataList[id=2060211].levelList[level=4].abName ; dataList[id=2060221].levelList[level=1].abName ; dataList[id=2060221].levelList[level=3].abName ; dataList[id=2060221].levelList[level=4].abName ; dataList[id=2080211].levelList[level=1].abName ; dataList[id=2080211].levelList[level=3].abName ; dataList[id=2080211].levelList[level=4].abName ; dataList[id=2080221].levelList[level=1].abName ; dataList[id=2080221].levelList[level=3].abName ; dataList[id=2080221].levelList[level=4].abName
   EN: Pink Shoes
   PL: Różowe Trzewiki

3. [AI · desc] [OnSucceedAttack] 붕괴 앰플 1 부여.\n다음 턴에 마비 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Decay Ampule\nInflict 1 Paralyze next turn
   PL: [OnSucceedAttack] nakłada 1 Ampułkę rozpadu\nnakłada 1 Paraliżu w następnej turze

4. [AI · desc] [OnSucceedAttackHead] 붕괴 앰플 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 Decay Ampule
   PL: [OnSucceedAttackHead] nakłada 2 Ampułki rozpadu

5. [AI · desc] [OnSucceedAttackHead] 붕괴 앰플 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005702].levelList[level=1].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Decay Ampule
   PL: [OnSucceedAttackHead] nakłada 3 Ampułki rozpadu
