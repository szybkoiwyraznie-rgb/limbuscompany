# Zwrotka AI K22 — Ahab i Queequeg nieodmienne jak u Tłumacza (LC_PL9)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K22_nieodmienne_z_LC_PL9.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 1

1. [AI · desc] [StartBattle] 최대 체력의 10%만큼 보호막을 얻음. 퀴케그의 자아 1 당 최대 체력의 0.3%만큼 보호막을 추가로 얻음.\n 보호막이 있는동안 피격 시 대상의 정신력 5 감소.\n피격 시 퀴케그의 자아 10당 스킬 1회 재사용
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858201].levelList[level=1].desc
   EN: [StartBattle] Gain 10% of Max HP as Shield. For every Queequeg's Ego, gain additional 0.3% of Max HP as additional Shield.\nWhen attacked while Shielded, attacker loses 5 SP\nWhen attacked, use this Skill once for every 10 Queequeg's Ego
   PL: [StartBattle] zyskuje Tarczę równą 10% Maks. HP. za każde Ego Queequeg zyskuje dodatkową Tarczę równą 0.3% Maks. HP.\n przy trafieniu, gdy jednostka ma Tarczę, atakujący traci 5 Poczytalności\nprzy trafieniu, używa tej Umiejętności raz za każde 10 Ego Queequeg
