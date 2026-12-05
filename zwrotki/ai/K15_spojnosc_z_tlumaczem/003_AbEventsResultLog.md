# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEventsResultLog` · elementów: 7

1. [AI · content] 장미 사냥꾼 <color=#f8c200>공격 레벨 증가 3, 방어 레벨 증가 3</color> 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_failure_1_2].content
   EN: The Rose Hunter gains <color=#f8c200>3 Offense Level Up and 3 Defense Level Up</color>
   PL: Łowczyni Róż zyskuje <color=#f8c200>3 Wzrosty Poziomu Ataku i 3 Wzrosty Poziomu Obrony</color>

2. [AI · content] 장미 사냥꾼 <color=#e30000>공격 레벨 감소 3, 방어 레벨 감소 3</color> 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_success_1_1].content ; dataList[id=837601_success_1_2].content
   EN: The Rose Hunter gains <color=#e30000>3 Offense Level Down and 3 Defense Level Down</color>
   PL: Łowczyni Róż zyskuje <color=#e30000>3 Spadki Poziomu Ataku i 3 Spadki Poziomu Obrony</color>

3. [AI · content] <color=#ebcaa2>누구도 울지 않도록</color>에게 다시 붙여진 저주 부적 5 <color=#ebcaa2>부여</color>
   źródło: AbEventsResultLog.json :: dataList[id=804701_nobodygonnacry_success_1_1].content
   EN: <color=#ebcaa2>So That No One Will Cry gains</color> 5 Reattached Curse Talisman
   PL: <color=#ebcaa2>Aby Nikt Nie Płakał zyskuje</color> 5 Ponownie Naklejonych Talizmanów Klątwy

4. [AI · content] <color=#ebcaa2>이 스테이지의</color> <color=#fe4b48>혈찬이 절반으로 감소</color>
   źródło: AbEventsResultLog_Refraction5.json :: dataList[id=863301_4_1].content
   EN: <color=#fe4b48>Halve the Bloodfeast present</color> <color=#ebcaa2>in this Encounter</color>
   PL: <color=#fe4b48>Krwawa uczta obecna</color> <color=#ebcaa2>w tym Spotkaniu</color> zostaje zmniejszona o połowę

5. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 두 번째 효과인\n\n‘나생접의 과거 상태 전용 스킬 ‘겁화’의 최종 위력 증가, 마지막 코인 적중 시 정신력 피해’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Past" Passive:\n"Butterfly of Entangled Lives's 'In the Past'-exclusive Skill 'Kalpāgni' gains Final Power and its final Coin inflicts SP damage On Hit"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Przeszłość”:\n„Umiejętność »Ogień kalpy«, dostępna wyłącznie w Stanie Przeszłości Motyla Splątanych Żywotów, zyskuje Moc Końcową, a jej ostatnia Moneta zadaje obrażenia Poczytalności przy trafieniu”

6. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘현재’ 패시브의 두 번째 효과인\n\n‘나생접의 현재 상태 전용 스킬 ‘파사’의 최종 위력 증가, 마지막 코인 적중 시 흐트러짐 피해’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956501_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Present" Passive:\n"Butterfly of Entangled Lives's 'In the Present'-exclusive Skill 'Smite the Wicked' gains Final Power and its final Coin raises Stagger Threshold On Hit"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Teraźniejszość”:\n„Umiejętność »Pogromienie zła«, dostępna wyłącznie w Stanie Teraźniejszości Motyla Splątanych Żywotów, zyskuje Moc Końcową, a jej ostatnia Moneta podnosi próg Przełamania przy trafieniu”

7. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘미래’ 패시브의 두 번째 효과인\n\n‘나생접의 미래 상태 전용 스킬 ‘혈화’의 최종 위력 증가, 마지막 코인 적중 시 체력 회복’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956601_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Future" Passive: \n"Butterfly of Entangled Lives's 'In the Future'-exclusive Skill 'Bloodflower' gains Final Power; On Hit, its final Coin heals HP on self"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Przyszłość”:\n„Umiejętność »Krwawy kwiat«, dostępna wyłącznie w Stanie Przyszłości Motyla Splątanych Żywotów, zyskuje Moc Końcową; przy trafieniu jej ostatnia Moneta przywraca mu PŻ”
