# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEventsResultLog` · elementów: 8

1. [AI · content] <color=#ebcaa2>[{0}]</color>가 흐트러짐 손상, 진동 폭발로 받는 흐트러짐을 2배로 받음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_failure_3].content ; dataList[id=816401_success_3].content
   EN: Double the amount of Stagger threshold raised, including the said effect from Tremor Burst, for <color=#ebcaa2>[{0}]</color>
   PL: Podwaja wielkość podniesienia progu Przełamania, wliczając w to wspomniany efekt od wybuchu Drżenia, dla <color=#ebcaa2>[{0}]</color>

2. [AI · content] <color=#ebcaa2>E.G.O GIFT 획득!</color>
   źródło: AbEventsResultLog.json :: dataList[id=acquire_ego_gift].content
   EN: <color=#ebcaa2>Got an E.G.O Gift!</color>
   PL: <color=#ebcaa2>Zdobyto E.G.O Gift!</color>

3. [AI · content] <color=#ebcaa2>전투 승리 시 E.G.O GIFT 획득!</color>
   źródło: AbEventsResultLog.json :: dataList[id=acquire_ego_gift_if_win].content
   EN: <color=#ebcaa2>Win the battle to earn an E.G.O Gift!</color>
   PL: <color=#ebcaa2>Wygraj bitwę, by zdobyć E.G.O Gift!</color>

4. [AI · content] <color=#ebcaa2>E.G.O GIFT {0}</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=disappear_ego_gift].content
   EN: <color=#ebcaa2>The E.G.O Gift ‘{0}’</color> <color=#e30000>expired.</color>
   PL: <color=#ebcaa2>E.G.O Gift ‘{0}’</color> <color=#e30000>wygasł.</color>

5. [AI · content] <color=#ebcaa2>{0}의 물리 내성 약화\n- 참격, 관통, 타격 내성 +0.3</color>
   źródło: AbEventsResultLog_Refraction5.json :: dataList[id=863201_1_1].content
   EN: <color=#ebcaa2>{0} physical resistances weakened\n- Slash, Pierce, Blunt Resistance +0.3</color>
   PL: <color=#ebcaa2>Oporności fizyczne {0} osłabione\n- Oporność Cięcia, Przebicia i Uderzenia +0.3</color>

6. [AI · content] - 매 턴마다 참격 피해량 증가 1, 관통 피해량 증가 1, 타격 피해량 증가 1 중 무작위 1개 얻음. 해당 속성의 E.G.O 스킬 사용 시 가하는 피해량 +50%
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=955101_2_2].content
   EN: - Gain 1 Stack of a random status, chosen from Slash DMG Up, Pierce DMG Up, and Blunt DMG Up. When using an E.G.O Skill of the corresponding Attack Type, deal +50% damage
   PL: - Zyskuje 1 ładunek losowego efektu, wybranego spośród Wzrostu Obrażeń Cięcia, Wzrostu Obrażeń Przebicia i Wzrostu Obrażeń Uderzenia. Przy użyciu Umiejętności E.G.O danego typu ataku zadaje obrażenia +50%

7. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 첫 번째 효과인\n\n‘나생접을 공격할 때마다 수감자의 화상 위력과 횟수 증가’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_1].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Past" Passive:\n"When hit by a Sinner, Butterfly of Entangled Lives inflicts Burn and Burn Count on the said Sinner"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywu „Przeszłość”:\n„Gdy Motyl Splątanych Żywotów zostaje trafiony przez Grzesznika, nakłada na niego Oparzenie i Licznik Oparzenia”

8. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 세 번째 효과인\n\n‘화상이 일정 수치 이상인 수감자에게 체력 회복량 감소, 분노 취약 부여’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_3].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Past" Passive:\n"Butterfly of Entangled Lives inflicts HP Healing Down and Wrath Fragility on Sinners who have enough Burn"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje trzeci efekt Pasywu „Przeszłość”:\n„Motyl Splątanych Żywotów nakłada Spadek Wydajności Leczenia PŻ i Kruchość Gniewu na Grzeszników z dostatecznym Oparzeniem”
