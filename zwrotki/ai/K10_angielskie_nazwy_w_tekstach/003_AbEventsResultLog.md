# Zwrotka AI K10 — angielskie nazwy własne w tekstach AI i Mżawka → Ślepy Deszcz

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K10_angielskie_nazwy_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEventsResultLog` · elementów: 23

1. [AI · content] 뒤틀린 호엔하임의 호흡 관련 패시브 「적응」이 약화되어 「부적응」으로 변경
   źródło: AbEventsResultLog-a1c971.json :: dataList[id=108201_1_1].content
   EN: Distorted Hohenheim's Poise Passive 「Adaptation」 weakens, becoming 「Maladaptation」
   PL: Pasyw Oddechu Zniekształconego Hohenheima 「Adaptacja」 słabnie i zmienia się w 「Nieprzystosowanie」

2. [AI · content] 뒤틀린 호엔하임의 보호막 관련 패시브 「방어기제」가 약화되어 「엉성한 방어기제」으로 변경
   źródło: AbEventsResultLog-a1c971.json :: dataList[id=108201_2_1].content
   EN: Distorted Hohenheim's Shield Passive 「Defense Mechanism」 weakens, becoming 「Inadequate Defense Mechanism」
   PL: Pasyw Tarczy Zniekształconego Hohenheima 「Mechanizm obronny」 słabnie i zmienia się w 「Nieudolny mechanizm obronny」

3. [AI · content] 뒤틀린 호엔하임의 정신력 관련 패시브 「확증편향」이 약화되어 「자기 의심」으로 변경
   źródło: AbEventsResultLog-a1c971.json :: dataList[id=108201_3_1].content
   EN: Distorted Hohenheim's SP Passive 「Confirmation Bias」 weakens, becoming 「Self-doubt」
   PL: Pasyw Poczytalności Zniekształconego Hohenheima 「Efekt potwierdzenia」 słabnie i zmienia się w 「Zwątpienie w siebie」

4. [AI · content] <color=#ebcaa2>모든 적의 강화공장가동 패시브</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_1_2_2].content
   EN: <color=#ebcaa2>All the Cyborgs</color> <color=#e30000>have lost</color> <color=#ebcaa2>their [Upgrade Factory at Work] Passives!</color>
   PL: <color=#ebcaa2>Wszystkie Cyborgi</color> <color=#e30000>straciły</color> <color=#ebcaa2>swoje Pasywki [Fabryka Ulepszeń w Ruchu]!</color>

5. [AI · content] <color=#ebcaa2>모든 적의 강화공장가동 패시브</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_2_2].content
   EN: <color=#ebcaa2>All enemies</color> <color=#e30000>have lost</color> <color=#ebcaa2>their [Upgrade Factory at Work] Passives!</color>
   PL: <color=#ebcaa2>Wszyscy wrogowie</color> <color=#e30000>stracili</color> <color=#ebcaa2>swoje Pasywki [Fabryka Ulepszeń w Ruchu]!</color>

6. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유하지 않은 인격이</color> <color=#e30000>{1} 만큼 체력</color> <color=#ebcaa2>피해</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_not_own_skill_attribute_hp_decrease].content
   EN: <color=#ebcaa2>Identities without</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>take</color> <color=#e30000>{1} HP damage.</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> %Umiejętności ataku o Afiniczności {0}/% <color=#ebcaa2>otrzymują</color> <color=#e30000>{1} obrażeń PŻ.</color>

7. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유하지 않은 인격이</color> <color=#00ff9c>{1} 만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_not_own_skill_attribute_hp_increase].content
   EN: <color=#ebcaa2>Identities without</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>heal</color> <color=#00ff9c>{1} HP.</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> %Umiejętności ataku o Afiniczności {0}/% <color=#ebcaa2>odzyskują</color> <color=#00ff9c>{1} PŻ.</color>

8. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유하지 않은 인격이</color> <color=#fe4b48>{1} 만큼 정신력</color> <color=#ebcaa2>피해</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_not_own_skill_attribute_mp_decrease].content
   EN: <color=#ebcaa2>Identities without</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>take</color> <color=#fe4b48>{1} SP damage.</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> %Umiejętności ataku o Afiniczności {0}/% <color=#ebcaa2>otrzymują</color> <color=#fe4b48>{1} obrażeń Poczytalności.</color>

9. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유하지 않은 인격이</color> <color=#80c9ff>{1} 만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_not_own_skill_attribute_mp_increase].content
   EN: <color=#ebcaa2>Identities without</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>heal</color> <color=#80c9ff>{1} SP.</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> %Umiejętności ataku o Afiniczności {0}/% <color=#ebcaa2>odzyskują</color> <color=#80c9ff>{1} Poczytalności.</color>

10. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유한 인격이</color> <color=#e30000>{1} 만큼 체력</color> <color=#ebcaa2>피해</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_own_skill_attribute_hp_decrease].content
   EN: <color=#ebcaa2>Identities with</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>take</color> <color=#e30000>{1} HP damage.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> %Umiejętnością ataku o Afiniczności {0}/% <color=#ebcaa2>otrzymują</color> <color=#e30000>{1} obrażeń PŻ.</color>

11. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유한 인격이</color> <color=#00ff9c>{1} 만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_own_skill_attribute_hp_increase].content
   EN: <color=#ebcaa2>Identities with</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>heal</color> <color=#00ff9c>{1} HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> %Umiejętnością ataku o Afiniczności {0}/% <color=#ebcaa2>odzyskują</color> <color=#00ff9c>{1} PŻ.</color>

12. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유한 인격이</color> <color=#fe4b48>{1} 만큼 정신력</color> <color=#ebcaa2>피해</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_own_skill_attribute_mp_decrease].content
   EN: <color=#ebcaa2>Identities with</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>take</color> <color=#fe4b48>{1} SP damage.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> %Umiejętnością ataku o Afiniczności {0}/% <color=#ebcaa2>otrzymują</color> <color=#fe4b48>{1} obrażeń Poczytalności.</color>

13. [AI · content] %{0} 속성 공격 스킬/%<color=#ebcaa2>을 보유한 인격이</color> <color=#80c9ff>{1} 만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: AbEventsResultLog.json :: dataList[id=ally_own_skill_attribute_mp_increase].content
   EN: <color=#ebcaa2>Identities with</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>heal</color> <color=#80c9ff>{1} SP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> %Umiejętnością ataku o Afiniczności {0}/% <color=#ebcaa2>odzyskują</color> <color=#80c9ff>{1} Poczytalności.</color>

14. [AI · content] - 자신의 최대 체력 +50% (최대 200, 질투 죄종 제외)
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=955101_1_2].content ; dataList[id=955601_1_2].content ; dataList[id=956701_1_2].content
   EN: - Gain +50% max HP (max 200; excluding Peccatula Invidiae)
   PL: - Zyskuje +50% maks. PŻ (maks. 200; z pominięciem Peccatula Zazdrości)

15. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 첫 번째 효과인\n\n‘나생접을 공격할 때마다 수감자의 화상 위력과 횟수 증가’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_1].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Past" Passive:\n"When hit by a Sinner, Butterfly of Entangled Lives inflicts Burn and Burn Count on the said Sinner"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywu „Przeszłość”:\n„Gdy Motyl Splątanych Żywotów zostaje trafiony przez Grzesznika, nakłada na niego Podpalenie i Licznik Podpalenia”

16. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 두 번째 효과인\n\n‘나생접의 과거 상태 전용 스킬 ‘겁화’의 최종 위력 증가, 마지막 코인 적중 시 정신력 피해’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Past" Passive:\n"Butterfly of Entangled Lives's 'In the Past'-exclusive Skill 'Kalpāgni' gains Final Power and its final Coin inflicts SP damage On Hit"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Przeszłość”:\n„Umiejętność »Kalpāgni«, dostępna wyłącznie w Stanie Przeszłości Motyla Splątanych Żywotów, zyskuje Moc Końcową, a jej ostatnia Moneta zadaje obrażenia Poczytalności przy trafieniu”

17. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘과거’ 패시브의 세 번째 효과인\n\n‘화상이 일정 수치 이상인 수감자에게 체력 회복량 감소, 분노 취약 부여’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956401_3].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Past" Passive:\n"Butterfly of Entangled Lives inflicts HP Healing Down and Wrath Fragility on Sinners who have enough Burn"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywu „Przeszłość”:\n„Motyl Splątanych Żywotów nakłada Spadek Wydajności Leczenia PŻ i Kruchość Gniewu na Grzeszników z dostatecznym Podpaleniem”

18. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘현재’ 패시브의 첫 번째 효과인\n\n‘나생접이 크리티컬 발동 시 호흡 횟수 감소하지 않으며, 턴 시작 시 호흡 위력과 횟수 크게 증가’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956501_1].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Present" Passive:\n"When Butterfly of Entangled Lives hits Critically, it does not lose Poise Count; gains a large amount of Poise Potency and Count at Turn Start"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywu „Teraźniejszość”:\n„Gdy Motyl Splątanych Żywotów trafia krytycznie, nie traci Licznika Oddechu; na początku tury zyskuje dużo Siły i Licznika Oddechu”

19. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘현재’ 패시브의 두 번째 효과인\n\n‘나생접의 현재 상태 전용 스킬 ‘파사’의 최종 위력 증가, 마지막 코인 적중 시 흐트러짐 피해’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956501_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Present" Passive:\n"Butterfly of Entangled Lives's 'In the Present'-exclusive Skill 'Smite the Wicked' gains Final Power and its final Coin raises Stagger Threshold On Hit"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Teraźniejszość”:\n„Umiejętność »Zgniot Złych«, dostępna wyłącznie w Stanie Teraźniejszości Motyla Splątanych Żywotów, zyskuje Moc Końcową, a jej ostatnia Moneta podnosi próg Przełamania przy trafieniu”

20. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘현재’ 패시브의 세 번째 효과인\n\n‘나생접이 자신의 호흡 위력과 횟수에 비례하여 크리티컬 피해량 크게 증가’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956501_3].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Present" Passive:\n"Butterfly of Entangled Lives deals more damage on Critical Hit based on its Poise Potency and Count"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywu „Teraźniejszość”:\n„Motyl Splątanych Żywotów zadaje większe obrażenia przy trafieniu krytycznym w zależności od swojej Siły i Licznika Oddechu”

21. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘미래’ 패시브의 첫 번째 효과인\n\n‘턴 시작 시 수감자의 출혈 횟수 증가’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956601_1].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Future" Passive:\n"Turn Start: Sinners gain Bleed Count"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywu „Przyszłość”:\n„Początek tury: Grzesznicy zyskują Licznik Krwawienia”

22. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘미래’ 패시브의 두 번째 효과인\n\n‘나생접의 미래 상태 전용 스킬 ‘혈화’의 최종 위력 증가, 마지막 코인 적중 시 체력 회복’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956601_2].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Future" Passive: \n"Butterfly of Entangled Lives's 'In the Future'-exclusive Skill 'Bloodflower' gains Final Power; On Hit, its final Coin heals HP on self"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywu „Przyszłość”:\n„Umiejętność »Krwisty Kwiat«, dostępna wyłącznie w Stanie Przyszłości Motyla Splątanych Żywotów, zyskuje Moc Końcową; przy trafieniu jej ostatnia Moneta przywraca mu PŻ”

23. [AI · content] 제5구간에 등장하는 나생접::나비와의 전투에서\n\n‘미래’ 패시브의 세 번째 효과인\n\n‘나생접 또는 수감자에게 출혈이 발동할 때마다 나생접의 체력 회복’ 효과가 비활성화됨
   źródło: AbEventsResultLog_Refraction6.json :: dataList[id=956601_3].content
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Future" Passive:\n"Butterfly of Entangled Lives heals HP every time Bleed is activated on it or the Sinners"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywu „Przyszłość”:\n„Motyl Splątanych Żywotów przywraca PŻ za każdym razem, gdy Krwawienie zostaje aktywowane na nim lub na Grzesznikach”
