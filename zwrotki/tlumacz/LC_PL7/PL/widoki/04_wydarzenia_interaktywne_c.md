# Wydarzenia interaktywne i wybory w lochach (ActionEvents) (część c) — Limbus Company

Sceny wyboru w Lochach Fabularnych i Lochach Lustra: opis sytuacji, opcje gracza, podpowiedzi skutków i rezultaty.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenie interaktywne [956701]: 956701 (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1. [Wydarzenie [956701] — opis] 종착역.\n\n노을빛을 품은 나그네가 우리에게 다가온다.\n\n"긴말은 필요하지 않겠네요!"\n\n"편히 쉬었다 가세요. 바쁘다면 일찍 떠나도 괜찮답니다."<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <size=0%>, \n
   EN: The final stop.\n\nA wayfarer tinged in the glow of the sunset approaches us.\n\n"It would seem there is no need to say much."\n\n"Make yourself comfortable and rest awhile. Of course, feel free to leave now if you're in a hurry."<size=0%>
   PL: Stacja końcowa.\n\nPodchodzi do nas wędrowiec skąpany w blasku zachodu.\n\n“Wielu słów chyba nie trzeba!”\n\n“Odpocznijcie spokojnie. A jeśli się spieszycie, możecie ruszać od razu.”<size=0%>
2. [Wydarzenie [956701] — opcja 1 — opcja wyboru] 수액을 마시며 편히 쉬었다 떠난다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#0].message
   limit: do 120 znaków
   EN: Drink the sap and take a good, long rest.
   PL: Napić się soku, spokojnie odpocząć i ruszyć dalej.
3. [Wydarzenie [956701] — opcja 1 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 아군이 생존력이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to apply a survivability-enhancing effect on all allied units throughout this Section
   PL: Po wyborze: na tym odcinku wszyscy sojusznicy zyskują efekt zwiększający przeżywalność
4. [Wydarzenie [956701] — opcja 1 — wariant 1 — rezultat wyboru] 수액으로 목을 축이며 편히 쉰 덕분일지,  수감자들의 컨디션이 눈에 띄게 좋아졌다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#0].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: The Sinners quenched their thirst with sap and took a proper rest. They seemed to feel noticeably better.<size=0%>
   PL: Może dzięki temu, że ugasili pragnienie sokiem i spokojnie odpoczęli, Grzesznicy wyraźnie poczuli się lepiej.<size=0%>
5. [Wydarzenie [956701] — opcja 2 — opcja wyboru] 잠시 쉬었다 나비들과 함께 떠난다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#1].message
   limit: do 120 znaków
   EN: Rest awhile and depart with the butterflies.
   PL: Chwilę odpocząć i ruszyć z motylami.
6. [Wydarzenie [956701] — opcja 2 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 아군이 피해량이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to apply a damage-enhancing effect on all allied units throughout this Section
   PL: Po wyborze: na tym odcinku wszyscy sojusznicy zyskują efekt zwiększający zadawane obrażenia
7. [Wydarzenie [956701] — opcja 2 — wariant 1 — rezultat wyboru] 전투 감각을 잊기 전에 나비들을 따라 적당히 자리를 떠났다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: We followed the butterflies, leaving the site while our fighting instincts were still sharp.<size=0%>
   PL: Nim zatarło się wyczucie walki, w porę odeszliśmy za motylami.<size=0%>
8. [Wydarzenie [956701] — opcja 3 — opcja wyboru] 바쁘게 떠난다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#2].message
   limit: do 120 znaków
   EN: Hurry up and leave.
   PL: Ruszyć w pośpiechu.
9. [Wydarzenie [956701] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#2].messageDesc
   limit: do 120 znaków
   EN: No particular effect
   PL: Brak dodatkowych efektów
10. [Wydarzenie [956701] — opcja 3 — wariant 1 — rezultat wyboru] 쉬지 않고 싸우기로 했다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956701].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: We decided to enter the battle without getting any rest.<size=0%>
   PL: Postanowiliśmy walczyć bez odpoczynku.<size=0%>

## Wydarzenie interaktywne [956401]: Illusory Butterfly of Entangled Lives::The Past Choice Event (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

11. [Wydarzenie [956401] — nazwa] 나생접 환영::과거 선택지 이벤트
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].name
   limit: do 80 znaków
   EN: Illusory Butterfly of Entangled Lives::The Past Choice Event
   PL: Iluzoryczny Motyl Splątanych Żywotów::Wybór Przeszłości
12. [Wydarzenie [956401] — opis] 환상체를 둘러싼 붉은 실오라기를 걷어내는 것에 성공했다.\n\n어떻게 할까?<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <size=0%>, \n
   EN: We managed to peel off the strands of red thread wrapped around the Abnormality.\n\nHow should we proceed?<size=0%>
   PL: Udało się zerwać czerwone nitki oplatające Anomalię.\n\nCo robimy?<size=0%>
13. [Wydarzenie [956401] — opcja 1 — opcja wyboru] 그을음을 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#0].message
   limit: do 120 znaków
   EN: Sever the soot.
   PL: Odciąć sadzę.
14. [Wydarzenie [956401] — opcja 1 — podpowiedź efektu] 제5구간 나생접::나비의 ‘과거’ 패시브 중 첫 번째 효과\n‘나생접을 공격할 때마다 수감자의 화상 위력과 횟수 증가’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#0].messageDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Past" Passive:\n"When hit by a Sinner, Butterfly of Entangled Lives inflicts Burn and Burn Count on the said Sinner"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 1. efekt pasywki ‘Przeszłość’\n“Przy każdym ataku na Motyla Splątanych Żywotów rośnie moc i liczba Oparzenia Grzesznika”
15. [Wydarzenie [956401] — opcja 1 — wariant 1 — rezultat wyboru] 환영은 흩어져, 과거로 사라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: The illusion disperses, disappearing into the past.<size=0%>
   PL: Iluzja rozprasza się i znika w przeszłości.<size=0%>
16. [Wydarzenie [956401] — opcja 2 — opcja wyboru] 불씨를 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#1].message
   limit: do 120 znaków
   EN: Sever the ember.
   PL: Odciąć żar.
17. [Wydarzenie [956401] — opcja 2 — podpowiedź efektu] 제5구간 나생접::나비의 ‘과거’ 패시브 중 두 번째 효과\n‘나생접의 과거 상태 전용 스킬 ‘겁화’의 최종 위력 증가, 마지막 코인 적중 시 정신력 피해’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#1].messageDesc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Past" Passive:\n"Butterfly of Entangled Lives's 'In the Past'-exclusive Skill 'Kalpāgni' gains Final Power and its final Coin inflicts SP damage On Hit"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 2. efekt pasywki ‘Przeszłość’\n“Rośnie moc końcowa umiejętności ‘Ogień kalpy’ (tylko w stanie Przeszłości Motyla Splątanych Żywotów); ostatnia moneta przy trafieniu zadaje obrażenia Poczytalności”
18. [Wydarzenie [956401] — opcja 2 — wariant 1 — rezultat wyboru] 환영은 흩어져, 과거로 사라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#1].result[#0]
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Wydarzenie [956401] — opcja 3 — opcja wyboru] 잔해를 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#2].message
   limit: do 120 znaków
   EN: Sever the remains.
   PL: Odciąć szczątki.
20. [Wydarzenie [956401] — opcja 3 — podpowiedź efektu] 제5구간 나생접::나비의 ‘과거’ 패시브 중 세 번째 효과\n‘화상이 일정 수치 이상인 수감자에게 체력 회복량 감소, 분노 취약 부여’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#2].messageDesc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Past" Passive:\n"Butterfly of Entangled Lives inflicts HP Healing Down and Wrath Fragility on Sinners who have enough Burn"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 3. efekt pasywki ‘Przeszłość’\n“Grzesznicy z Oparzeniem powyżej określonej wartości otrzymują słabsze leczenie HP i Podatność na Gniew”
21. [Wydarzenie [956401] — opcja 3 — wariant 1 — rezultat wyboru] 환영은 흩어져, 과거로 사라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#2].result[#0]
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [956501]: Illusory Butterfly of Entangled Lives::The Present Choice Event (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

22. [Wydarzenie [956501] — nazwa] 나생접 환영::현재 선택지 이벤트
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].name
   limit: do 90 znaków
   EN: Illusory Butterfly of Entangled Lives::The Present Choice Event
   PL: Iluzoryczny Motyl Splątanych Żywotów::Wybór Teraźniejszości
23. [Wydarzenie [956501] — opis] 환상체를 둘러싼 붉은 실오라기를 걷어내는 것에 성공했다.\n\n어떻게 할까?<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Wydarzenie [956501] — opcja 1 — opcja wyboru] 실을 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#0].message
   limit: do 120 znaków
   EN: Sever the thread.
   PL: Odciąć nić.
25. [Wydarzenie [956501] — opcja 1 — podpowiedź efektu] 제5구간 나생접::나비의 ‘현재’ 패시브 중 첫 번째 효과\n‘나생접이 크리티컬 발동 시 호흡 횟수 감소하지 않으며, 턴 시작 시 호흡 위력과 횟수 크게 증가’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#0].messageDesc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Present" Passive:\n"When Butterfly of Entangled Lives hits Critically, it does not lose Poise Count; gains a large amount of Poise Potency and Count at Turn Start"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 1. efekt pasywki ‘Teraźniejszość’\n“Gdy Motyl Splątanych Żywotów zada trafienie krytyczne, liczba Oddechu nie spada; na początku tury moc i liczba Oddechu mocno rosną”
26. [Wydarzenie [956501] — opcja 1 — wariant 1 — rezultat wyboru] 환영은 흩어져, 현재로 옅어진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: The illusion disperses, fading into the present.<size=0%>
   PL: Iluzja rozprasza się i blednie w teraźniejszości.<size=0%>
27. [Wydarzenie [956501] — opcja 2 — opcja wyboru] 순간을 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#1].message
   limit: do 120 znaków
   EN: Sever the moment.
   PL: Odciąć chwilę.
28. [Wydarzenie [956501] — opcja 2 — podpowiedź efektu] 제5구간 나생접::나비의 ‘현재’ 패시브 중 두 번째 효과\n‘나생접의 현재 상태 전용 스킬 ‘파사’의 최종 위력 증가, 마지막 코인 적중 시 흐트러짐 피해’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#1].messageDesc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Present" Passive:\n"Butterfly of Entangled Lives's 'In the Present'-exclusive Skill 'Smite the Wicked' gains Final Power and its final Coin raises Stagger Threshold On Hit"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 2. efekt pasywki ‘Teraźniejszość’\n“Rośnie moc końcowa umiejętności ‘Pogromienie zła’ (tylko w stanie Teraźniejszości Motyla Splątanych Żywotów); ostatnia moneta przy trafieniu zadaje obrażenia przełamania”
29. [Wydarzenie [956501] — opcja 2 — wariant 1 — rezultat wyboru] 환영은 흩어져, 현재로 옅어진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#1].result[#0]
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Wydarzenie [956501] — opcja 3 — opcja wyboru] 날개를 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#2].message
   limit: do 120 znaków
   EN: Sever the wing.
   PL: Odciąć skrzydło.
31. [Wydarzenie [956501] — opcja 3 — podpowiedź efektu] 제5구간 나생접::나비의 ‘현재’ 패시브 중 세 번째 효과\n‘나생접이 자신의 호흡 위력과 횟수에 비례하여 크리티컬 피해량 크게 증가’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#2].messageDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Present" Passive:\n"Butterfly of Entangled Lives deals more damage on Critical Hit based on its Poise Potency and Count"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 3. efekt pasywki ‘Teraźniejszość’\n“Obrażenia krytyczne Motyla Splątanych Żywotów mocno rosną proporcjonalnie do mocy i liczby jego Oddechu”
32. [Wydarzenie [956501] — opcja 3 — wariant 1 — rezultat wyboru] 환영은 흩어져, 현재로 옅어진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956501].options[#2].result[#0]
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [956601]: Illusory Butterfly of Entangled Lives::The Future Choice Event (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

33. [Wydarzenie [956601] — nazwa] 나생접 환영::미래 선택지 이벤트
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].name
   limit: do 90 znaków
   EN: Illusory Butterfly of Entangled Lives::The Future Choice Event
   PL: Iluzoryczny Motyl Splątanych Żywotów::Wybór Przyszłości
34. [Wydarzenie [956601] — opis] 환상체를 둘러싼 붉은 실오라기를 걷어내는 것에 성공했다.\n\n어떻게 할까?<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Wydarzenie [956601] — opcja 1 — opcja wyboru] 전조를 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#0].message
   limit: do 120 znaków
   EN: Sever the portent.
   PL: Odciąć omen.
36. [Wydarzenie [956601] — opcja 1 — podpowiedź efektu] 제5구간 나생접::나비의 ‘미래’ 패시브 중 첫 번째 효과\n‘턴 시작 시 수감자의 출혈 횟수 증가’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#0].messageDesc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Future" Passive:\n"Turn Start: Sinners gain Bleed Count"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 1. efekt pasywki ‘Przyszłość’\n“Na początku tury liczba Krwawienia Grzeszników rośnie”
37. [Wydarzenie [956601] — opcja 1 — wariant 1 — rezultat wyboru] 환영은 흩어져, 미래로 바스라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: The illusion disperses, crumbling into the future.<size=0%>
   PL: Iluzja rozprasza się i kruszy w przyszłość.<size=0%>
38. [Wydarzenie [956601] — opcja 2 — opcja wyboru] 가능성을 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#1].message
   limit: do 120 znaków
   EN: Sever the possibility.
   PL: Odciąć możliwość.
39. [Wydarzenie [956601] — opcja 2 — podpowiedź efektu] 제5구간 나생접::나비의 ‘미래’ 패시브 중 두 번째 효과\n‘나생접의 미래 상태 전용 스킬 ‘혈화’의 최종 위력 증가, 마지막 코인 적중 시 체력 회복’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#1].messageDesc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the second effect of the "Future" Passive: \n"Butterfly of Entangled Lives's 'In the Future'-exclusive Skill 'Bloodflower' gains Final Power; On Hit, its final Coin heals HP on self"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 2. efekt pasywki ‘Przyszłość’\n“Rośnie moc końcowa umiejętności ‘Krwawy kwiat’ (tylko w stanie Przyszłości Motyla Splątanych Żywotów); ostatnia moneta przy trafieniu przywraca HP”
40. [Wydarzenie [956601] — opcja 2 — wariant 1 — rezultat wyboru] 환영은 흩어져, 미래로 바스라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#1].result[#0]
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Wydarzenie [956601] — opcja 3 — opcja wyboru] 퇴로를 베어낸다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#2].message
   limit: do 120 znaków
   EN: Sever the way out.
   PL: Odciąć drogę odwrotu.
42. [Wydarzenie [956601] — opcja 3 — podpowiedź efektu] 제5구간 나생접::나비의 ‘미래’ 패시브 중 세 번째 효과\n‘나생접 또는 수감자에게 출혈이 발동할 때마다 나생접의 체력 회복’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#2].messageDesc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Future" Passive:\n"Butterfly of Entangled Lives heals HP every time Bleed is activated on it or the Sinners"
   PL: Odcinek 5, Motyl Splątanych Żywotów::Motyl: neutralizuje 3. efekt pasywki ‘Przyszłość’\n“Motyl Splątanych Żywotów odzyskuje HP za każdym razem, gdy na nim lub na Grzeszniku aktywuje się Krwawienie”
43. [Wydarzenie [956601] — opcja 3 — wariant 1 — rezultat wyboru] 환영은 흩어져, 미래로 바스라진다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=956601].options[#2].result[#0]
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10506]: Black Ledger Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

44. [Wydarzenie [10506] — nazwa] 검은 장부 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].name
   limit: do 40 znaków
   EN: Black Ledger Choice
   PL: Czarna Księga: wybór
45. [Wydarzenie [10506] — opis] "여기는 이제부터 흑운회가 주관하는 영역이다."\n\n"지나가고 싶으면 통행세를 내야할 거 아냐!"\n\n아무런 무장도 하고 있지 않은 주민들에게, 흑운회로 보이는 자들이 길을 막고 겁박을 하고 있다.\n\n"...빌미를 한 번 만들더니, 이렇게 우리 구역까지 와서 설치는군."\n\n앵두는 이를 아득거리며 분노를 숨기지 않는다.\n\n저들을 어떻게 하는 것이 좋을까?
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "It's us Kurokumo Clan's turf from here on out."\n\n"Is it that hard for you to understand that you gotta pay the toll to use our road? Huh?"\n\nPeople dressed in Kurokumo Clan garb stand in the way of unarmed civilians, threatening them.\n\n"... I suppose that excuse was enough for them to tread on our territory as well."\n\nAeng-du does not hide her indignation. She is gritting her teeth.\n\nWhat should we do about them?
   PL: “Od teraz ten teren należy do Klanu Kurokumo.”\n\n“Chcecie przejść, to płaćcie myto!”\n\nLudzie wyglądający na członków Klanu Kurokumo zastępują drogę bezbronnym mieszkańcom i ich zastraszają.\n\n“…Raz znaleźli pretekst, a teraz panoszą się nawet w naszym rewirze.”\n\nAeng-du zgrzyta zębami, nie kryjąc gniewu.\n\nCo z nimi zrobić?
46. [Wydarzenie [10506] — opcja 1 — opcja wyboru] 주민들을 구한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].options[#0].message
   limit: do 120 znaków
   EN: Save the civilians.
   PL: Uratować mieszkańców.
47. [Wydarzenie [10506] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)
48. [Wydarzenie [10506] — opcja 2 — opcja wyboru] 모른척 지나간다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].options[#1].message
   limit: do 120 znaków
   EN: Turn a blind eye.
   PL: Przejść obok, udając, że nic się nie dzieje.
49. [Wydarzenie [10506] — opcja 2 — wariant 1 — rezultat wyboru] "도시에서는 흔한 일이야."\n\n수감자 중 누군가가 한숨 섞인 목소리로 말했다.\n\n"......."\n\n앵두는 어떻게 안되겠냐는 표정을 하고 서 있지만, 막상 뛰쳐나가지는 않는다.\n\n앞으로의 전투나, 결국 마주할 뒤틀린 김삿갓을 상대하려면...\n\n필요 이상의 전투는 지양하는 것이 좋겠지.\n\n찝찝한 마음을 뒤에 남기고, 우리는 소란 옆을 지나갔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].options[#1].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Another day, another mugging in the City."\n\nOne of the Sinners mutters with a sigh.\n\n"......"\n\nAeng-du stands there with her eyes pleading us to do something, but does not step forward.\n\nWe should avoid unnecessary battles...\n\n... if we are to survive the coming challenges and face Distorted Bamboo-hatted Kim who awaits us at the end of this path.\n\nThis left a bad taste in our mouths as we ignored the commotion and walked away.
   PL: “W Mieście to codzienność.”\n\nOdzywa się z westchnieniem ktoś z Grzeszników.\n\n“…”\n\nAeng-du stoi z miną, jakby pytała, czy naprawdę nic się nie da zrobić, ale nie rusza się z miejsca.\n\nJeśli mamy przetrwać nadchodzące walki i w końcu stawić czoła Zniekształconemu Kimowi w Kapeluszu…\n\nlepiej unikać walk ponad potrzebę.\n\nZ niesmakiem minęliśmy zamieszanie i poszliśmy dalej.

## Wydarzenie interaktywne [1050602]: Black Ledger Choice #2 (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

50. [Wydarzenie [1050602] — nazwa] 검은 장부 2차 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].name
   limit: do 40 znaków
   EN: Black Ledger Choice #2
   PL: Czarna Księga: drugi wybór
51. [Wydarzenie [1050602] — opis] "아이고, 감사합니다..."\n\n흑운회의 횡포에서 벗어난 주민들이 저마다 고개를 숙이며 감사를 표한다.\n\n"헌데... 못 보던 행색이십니다만..."\n\n"혹시 뉘신지 알 수 있을런지요?"
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Thank you, thank you so much..."\n\nThe civilians, freed from the threat of the Kurokumo Clan, each bow and give us their thanks.\n\n"But... You're not dressed like a local."\n\n"If you don't mind us prying... who might you be?"
   PL: “Ojej, dziękujemy…”\n\nMieszkańcy uwolnieni spod samowoli Klanu Kurokumo kłaniają się jeden po drugim w podzięce.\n\n“Tylko że… nie widzieliśmy tu jeszcze takich strojów…”\n\n“Czy można wiedzieć, kim państwo są?”
52. [Wydarzenie [1050602] — opcja 1 — opcja wyboru] 그저 지나가던 사람이라고 말한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].options[#0].message
   limit: do 120 znaków
   EN: Say that you're just passing by.
   PL: Powiedzieć, że tylko tędy przechodzimy.
53. [Wydarzenie [1050602] — opcja 1 — wariant 1 — rezultat wyboru] "예에...?"\n\n주민들은 어리둥절한 표정이다.\n\n"이렇게 많은 분들을 이끄시고... 그저 지나가고 있단 말씀이신지요?"\n\n어설펐나, 조금 더 고민을 하고 대답해야했던 걸까...\n\n"흑운회와 아무 관계가 없는데 이렇게 도움을 주실 이유가..."\n\n그들은 서로 얼굴을 마주보며 당혹스러움을 감추지 못하다가..\n\n"아, 아무튼 감사합니다."\n\n"살펴, 살펴 가십시오!"\n\n그런 말을 남기고 후다닥 달아나버렸다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].options[#0].result[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Huhh...?"\n\nThe civilians appear puzzled.\n\n"You're just... 'passing by' with this many people behind you?"\n\nMaybe I should've given my answer more thought before replying...\n\n"Why would you help us if you don't have anything to do with the Kurokumo Clan...?"\n\nThey looked at each other, clearly perplexed.\n\n"T-thank you anyways."\n\n"Sa-safe travels to you!"\n\nWith that, they hurriedly left the scene.
   PL: “Słucham…?”\n\nMieszkańcy patrzą zdezorientowani.\n\n“Prowadzi pan tylu ludzi… i tylko tędy przechodzi?”\n\nWyszło niezręcznie? Może trzeba było lepiej się zastanowić nad odpowiedzią…\n\n“Skoro nic was nie łączy z Klanem Kurokumo, to po co nam pomagać…”\n\nPrzez chwilę spoglądali po sobie, nie kryjąc konsternacji…\n\n“A, w każdym razie dziękujemy.”\n\n“Szczęśliwej, szczęśliwej drogi!”\n\nPo czym pospiesznie się ulotnili.
54. [Wydarzenie [1050602] — opcja 2 — opcja wyboru] 검계라고 말한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].options[#1].message
   limit: do 120 znaków
   EN: Say that you're with the Blade Lineage.
   PL: Powiedzieć, że jesteśmy z Rodu Ostrza.
55. [Wydarzenie [1050602] — opcja 2 — podpowiedź efektu] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].options[#1].messageDesc
   limit: do 120 znaków
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [10507]: Rusted Hilt Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

56. [Wydarzenie [10507] — nazwa] 녹슨 칼자루 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].name
   limit: do 40 znaków
   EN: Rusted Hilt Choice
   PL: Zardzewiała Rękojeść: wybór
57. [Wydarzenie [10507] — opis] "이곳은 주막인가..."\n\n술집처럼 보이는 공간에서 사람들이 기분 좋은 듯 떠들고 있다.\n\n그 중에, 고성으로 서로 삿대질을 하는 모습도 보인다.\n\n"아니, 아니! 자고로 검은 베어내는 물건! 베는 것이 옳은 검법이지."\n\n"모르는 소리! 한 점에 힘을 집중해서 한 번에 찔러버리면 일격 필살 아닌가!"\n\n"...둘 다 틀렸어. 어설프게 베고 찔러보아야 적은 다시 일어나기 마련."\n\n"칼자루나 검집으로 머리를 두드려 패면, 골이 어질거려 일어나지 못하게 된단 말이다!"\n\n무언가 심오한 논의를 하는 것 같아, 잠시 멈추어 서서 듣고 있는데...\n\n그들이 그런 우리를 보고 말을 걸었다.\n\n"그대들! 척 보아도 무인이군!"\n\n"답해보게. 가장 우수한 검격이 무엇인가!"\n\n"당연히 참격을 제일로 치겠지?"\n\n무어라 답해야 할까.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].desc
   limit: do 1480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This must be a tavern..."\n\nThis bar or an inn is bustling, and its patrons are energetically chattering away. They all seem to be in a rather good mood.\n\nA trio among the crowd is quite boisterously arguing and pointing fingers at each other.\n\n"No, NO! I don't understand why this is even a matter of dispute! A blade is a weapon made for cutting, and the 'right' way to use a blade is to slash with it."\n\n"You don't know what you're talking about! Stab a single point with all your might, and your foe shall surely fall!"\n\n"... You're both wrong. Your half-hearted cuts and stabs won't do anything but piss 'em off. They'll be back on their feet immediately!"\n\n"Smack their skulls with the blunt end—hilt or the scabbard, and knock them down for good! Make 'em too dazed to get up!"\n\nThe trio appeared to be talking about something pretty serious, so we'd stopped to listen to their debate...\n\nThey suddenly turned in our direction and called over to us.\n\n"You there! Your band can clearly handle your weapons, am I wrong?"\n\n"Answer us. What is the best way to wield your sword?"\n\n"Of course, to slash is the best way to use a blade, is it not?"\n\nWhat should I say to that?
   PL: “Czy to karczma…”\n\nW lokalu przypominającym szynk ludzie gwarzą w dobrym humorze.\n\nNiektórzy wytykają się palcami, podnosząc głos.\n\n“Nie, nie! Miecz z natury służy do cięcia! Tnąc, szermierz postępuje jak należy!”\n\n“Co ty wiesz! Skupić siłę w jednym punkcie i pchnąć raz, a dobrze - oto cios, który zabija na miejscu!”\n\n“…Obaj się mylicie. Jak się byle jak tnie i kłuje, wróg i tak zaraz wstanie.”\n\n“Trzeba go grzmotnąć w łeb rękojeścią albo pochwą, żeby mu się w głowie zakręciło i już się nie podniósł!”\n\nWyglądało to na jakąś głęboką dysputę, więc przystanęliśmy na chwilę, żeby posłuchać…\n\na oni, widząc nas, zagadnęli.\n\n“Hej, wy! Na pierwszy rzut oka widać, żeście wojownicy!”\n\n“Odpowiedzcie. Jaki cios mieczem jest najlepszy?”\n\n“Rzecz jasna, cięcie stoi najwyżej, prawda?”\n\nCo odpowiedzieć?
58. [Wydarzenie [10507] — opcja 1 — opcja wyboru] 맞다. 검술은 참격을 담기에 적합한 무술이다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#0].message
   limit: do 120 znaków
   EN: Right. Slashing is the way to go when wielding a blade.
   PL: Owszem. Sztuka miecza najlepiej nadaje się do cięcia.
59. [Wydarzenie [10507] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)
60. [Wydarzenie [10507] — opcja 2 — opcja wyboru] 그렇지 않다. 참격도, 관통도, 타격도 모두 쓰임새가 있다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#1].message
   limit: do 120 znaków
   EN: Not true. Slash, Pierce, and Blunt all have their uses.
   PL: Nieprawda. Cięcie, przebicie i uderzenie - każde ma swoje zastosowanie.
61. [Wydarzenie [10507] — opcja 2 — wariant 1 — rezultat wyboru] "흐음."\n\n세 사람은 불편한 듯 불퉁한 표정을 짓는다.\n\n"정론이네."\n\n"정론이지."\n\n"우리도 그걸 모르는게 아니야..."\n\n속이 타는지, 각자 술을 한 잔 씩 털어넣는다.\n\n"우리가 전쟁을 준비하려 이런 말을 하고 있겠는가?"\n\n"술자리 화담으로 좋은 주제 일 뿐인데, 그런 재미없는 대답을..."\n\n"에잉, 됐소. 가시던 길 가시게!"\n\n그들은 흥미가 떨어졌는지, 우리를 등지고 다시 탁자에 앉았다...
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#1].result[#0]
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm."\n\nThe three of them suddenly grow very obviously uncomfortable.\n\n"That's the right answer, isn't it?"\n\n"That's certainly the textbook answer."\n\n"It's not like we don't know what the right answer is..."\n\nThey all take frustrated swigs from their respective cups.\n\n"What, you think we're sitting here talking about weapons like generals preparing for war?"\n\n"It's just a fun topic to argue about with liquor in our bellies. What a way to kill the mood with that uninspired answer..."\n\n"Bah, forget it. Be on your way, then!"\n\nThey turned away from us and returned to drinking, clearly having lost interest.
   PL: “Hmm.”\n\nCała trójka krzywi się z niezadowoleniem.\n\n“Słuszna racja.”\n\n“Słuszna, a jakże.”\n\n“My też to wiemy…”\n\nChyba ich to rozjątrzyło, bo każdy jednym haustem wychyla kielich.\n\n“Myślisz, że gadamy o tym, bo się do wojny szykujemy?”\n\n“To po prostu dobry temat do pogawędki przy kieliszku, a ty z taką nudną odpowiedzią…”\n\n“E tam, dość. Idźcie swoją drogą!”\n\nStracili chyba zainteresowanie, bo odwrócili się do nas plecami i znów zasiedli przy stole…

## Wydarzenie interaktywne [10508]: Fractured & Broken Blade Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

62. [Wydarzenie [10508] — nazwa] 조각난 칼날, 부서진 칼날 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].name
   limit: do 50 znaków
   EN: Fractured & Broken Blade Choice
   PL: Pokruszone Ostrze, Złamane Ostrze: wybór
63. [Wydarzenie [10508] — opis] "무언가 이상하군... 안개가..."\n\n언제부터인지 모르게, 안개가 주변을 감싸고 있었다.\n\n"들은 적 있소. 밤길, 걷다보니 스산하게 안개가 내려앉은 곳으로 흘러가더니 이 세상의 것이 아닌 것을..."\n\n"으아악! 그만, 그만!"\n\n수감자들이 왁자지껄 떠드는 동안, 앞에 무언가 흐릿한 것이 있다는 걸 깨달았다.\n\n"춤을 추고... 있는 거야?"\n\n정체를 알 수 없는 흰 복장을 입은 무언가가, 커다란 검을 들고 하늘하늘 춤을 추고 있는 것 같다.\n\n그리고 그것과 눈이 마주친 것 같다는 생각이 들자...\n\n내 손아귀에는 어느새 낡은 검집에 검이 꽂힌 채 들려져 있었다.\n\n무얼 하라는 걸까?
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is odd... this mist is..."\n\nI don't know when it happened, but a thick layer of mist had descended all around us.\n\n"I have heard a tale of one such nightly stroll. In this tale, a clueless traveler heedlessly wanders into a brumous haze, and finds himself afore an otherworldly being—"\n\n"AAAGH! Stop, stop it!"\n\nJust as the Sinners began loudly bickering with each other, I realized that there was something hazy standing in our way.\n\n"Is that thing... dancing?"\n\nA mysterious thing, dressed in white, danced gracefully before us with a large blade in hand.\n\nWhen it met my gaze... or, when I thought it did...\n\n... a sheathed blade had materialized in my hand.\n\nWhat does it want me to do with it?
   PL: “Coś tu nie tak… Ta mgła…”\n\nNie wiadomo kiedy, otoczyła nas mgła.\n\n“Jest taka opowieść. Idzie człek nocą i ani się obejrzy, jak zabłądzi tam, gdzie złowieszczo zaległa mgła, a tam ujrzy coś nie z tego świata…”\n\n“Aaaa! Przestań, przestań!”\n\nGdy Grzesznicy hałaśliwie się przekrzykiwali, zorientowałem się, że przed nami majaczy coś mglistego.\n\n“Czy to coś… tańczy?”\n\nNiewiadoma istota w białym stroju zdaje się tańczyć lekko i zwiewnie z wielkim mieczem w dłoni.\n\nA kiedy pomyślałem, że nasze spojrzenia się spotkały…\n\nw mojej dłoni nagle znalazł się miecz tkwiący w starej pochwie.\n\nCzego to ode mnie chce?
64. [Wydarzenie [10508] — opcja 1 — opcja wyboru] 발검 자세를 취해볼까.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#0].message
   limit: do 120 znaków
   EN: Assume a stance like I'm about to draw the sword.
   PL: Przybrać postawę do dobycia miecza.
65. [Wydarzenie [10508] — opcja 1 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Gloom Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
66. [Wydarzenie [10508] — opcja 2 — opcja wyboru] 검을 뽑아서 늘어뜨릴까.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#1].message
   limit: do 120 znaków
   EN: Unsheathe the sword and hold it on my side.
   PL: Dobyć miecza i swobodnie go opuścić.
67. [Wydarzenie [10508] — opcja 2 — podpowiedź efektu] 오만 · 분노 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#1].messageDesc
   limit: do 120 znaków
   EN: Pride & Wrath Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (Oddech)
68. [Wydarzenie [10508] — opcja 3 — opcja wyboru] 검을 버리고 도망치자.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#2].message
   limit: do 120 znaków
   EN: Leave the sword, let's leave.
   PL: Rzucić miecz i uciekać.
69. [Wydarzenie [10508] — opcja 3 — wariant 1 — rezultat wyboru] 대응해야 할 환상체도 아니고, 회사에서 목표로 지정하지도 않은 것이다.\n\n알 수 없는 것과의 전투는 필요하지 않다면 언제나 피하는 것이 좋다.\n\n나는 그 자리에 검을 던지고 수감자들과 함께 다른 곳으로 이탈했다.\n\n...흐느끼는 듯한 웃음소리가 내내 뒤에서 따라오는 것만 같았다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#2].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's not an Abnormality we have to deal with, and the company never said that we had to engage them.\n\nI should always avoid battles against unknown entities.\n\nI tossed the sword on the ground before fleeing from the scene with the Sinners.\n\nA weeping laughter seemed to follow me the entire way back.
   PL: To nie Anomalia, z którą musimy się mierzyć, ani cel wyznaczony przez firmę.\n\nWalki z czymś nieznanym, jeśli nie jest konieczna, zawsze lepiej unikać.\n\nRzuciłem miecz na ziemię i razem z Grzesznikami oddaliłem się stamtąd.\n\n…Przez całą drogę miałem wrażenie, że ściga nas śmiech podobny do szlochu.

## Wydarzenie interaktywne [10509]: Red Tassel Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

70. [Wydarzenie [10509] — nazwa] 붉은 색술 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].name
   limit: do 40 znaków
   EN: Red Tassel Choice
   PL: Czerwony Chwost: wybór
71. [Wydarzenie [10509] — opis] 돌담을 따라 걷는데, 검을 차고 있는 두 행인의 말 소리가 들렸다.\n\n"이곳 사람들도 딱해..."\n\n"뭐, 날개가 그렇게 하겠다는데 그저 깃털들이 무얼 할 수 있겠나."\n\n한 명의 옷차림이 조금 유별난 걸 보니, 외지의 사람일 수도 있을 것 같다.\n\n"하지만, 흑운회 놈들이 이렇게 치고 들어오는 것은 좀 과한 것 같은데."\n\n"그런 자잘한 것에 신경 쓰기엔, 날개는 이미 푸드덕 거리는 일에만 전념하고 있으니."\n\n지금의 S사에 대해 이야기 하는 것 같다.\n\n"마침 외지의 인물이 더 늘은 것 같군."\n\n어느새 앞을 걷던 자들이 멈추어 우리를 바라보고 있었다.\n\n"흑운회... 로는 보이지 않는군. 혼란한 뒷골목에서 한탕 하려는 양민으로 보이지도 않고."\n\n"그래, 자네는 작금의 상황을 어떻게 보는가?"\n\n무어라 답해야 할까.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].desc
   limit: do 1170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We hear a pair of voices as we walk alongside a stone fence. The two travelers are both carrying blades.\n\n"I pity the people here..."\n\n"Well, the decision of a Wing is absolute for its feathers. There is very little they can do about it."\n\nOne of them stands out—their clothing sets them apart from the locals. Maybe they're not from around here.\n\n"Still, to allow the Kurokumo Clan to make their way in here? That's too much."\n\n"The Wing cares about naught else but fluttering its wings. All else becomes insignificant."\n\nSounds like they're talking about the current S Corp.\n\n"More outsiders, I see. How convenient."\n\nThe pair stops in their tracks, then turns around to face us.\n\n"The Kurokumo Clan... no. You do not wear their garb. You don't appear to be peasants seeking to make some cash in the chaos of the Backstreets, either..."\n\n"Well, then. What do you outsiders think of the current climate?"\n\nHow should I answer this?
   PL: Gdy szliśmy wzdłuż kamiennego muru, usłyszałem rozmowę dwóch przechodniów z mieczami u pasa.\n\n“Szkoda tutejszych ludzi…”\n\n“Cóż, skoro Skrzydło tak postanowiło, co mogą zrobić zwykłe pióra.”\n\nJeden z nich jest dość osobliwie ubrany; może to ktoś nietutejszy.\n\n“Ale żeby tak wpuścić tu tych z Klanu Kurokumo, to chyba przesada.”\n\n“Skrzydło zajęte jest tylko trzepotaniem, nie w głowie mu takie drobiazgi.”\n\nChyba mówią o obecnym S Corp.\n\n“O, jak raz przybyło nam nietutejszych.”\n\nIdący przed nami nie wiadomo kiedy się zatrzymali i patrzyli na nas.\n\n“Klan Kurokumo… to nie wy. Na zwykły lud, który chce się obłowić w zamęcie Zaułków, też nie wyglądacie.”\n\n“A zatem, co sądzisz o obecnym położeniu?”\n\nCo odpowiedzieć?
72. [Wydarzenie [10509] — opcja 1 — opcja wyboru] 고래 싸움에 새우등이 터져나가는 건 도시 어디를 가나 같지 않나.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].options[#0].message
   limit: do 130 znaków
   EN: It's the City. That's just what happens to small fries getting mixed up in large-scale conflicts.
   PL: Czy nie wszędzie w Mieście tak jest? Gdzie drwa rąbią, tam wióry lecą.
73. [Wydarzenie [10509] — opcja 1 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)
74. [Wydarzenie [10509] — opcja 2 — opcja wyboru] 무념무상. 안타깝기는 하다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].options[#1].message
   limit: do 120 znaków
   EN: I have no thoughts regarding the matter. A pity, though.
   PL: Żadnych przemyśleń. Choć szkoda ich.
75. [Wydarzenie [10509] — opcja 2 — wariant 1 — rezultat wyboru] "안타깝다라..."\n\n검을 찬 자가 팔짱을 낀 채로 한숨을 푹 쉰다.\n\n"그래, 그리 생각할 수도 있겠지. 생각은 자유히 해야하는 법."\n\n"그러나 별 생각이 없을 것이라면, 함부로 안타까움을 느끼는 것도 죄악일 수 있음은 알았으면 좋겠군."\n\n둘은 어딘가 어두운 표정을 지으며, 등을 돌려 어딘가로 걸어나갔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].options[#1].result[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A pity, you say..."\n\nThe sword-carrying man crosses his arms, then sighs.\n\n"Sure, I suppose that's one way of looking at it. A thought must remain free, indeed."\n\n"Yet, if you have no thoughts regarding the matter, do understand that to feel pity may be a sin of its own."\n\nThe pair walks away. They both wear a dark expression.
   PL: “Szkoda, powiadasz…”\n\nTen z mieczem krzyżuje ręce na piersi i ciężko wzdycha.\n\n“Cóż, można i tak na to patrzeć. Myśl winna być wolna.”\n\n“Wiedz jednak, że jeśli nie masz żadnych przemyśleń, to pochopne litowanie się też bywa grzechem.”\n\nObaj z posępnymi minami odwrócili się i gdzieś odeszli.

## Wydarzenie interaktywne [10510]: Bamboo Hat & Dopo Robe Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

76. [Wydarzenie [10510] — nazwa] 삿갓 도포 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].name
   limit: do 50 znaków
   EN: Bamboo Hat & Dopo Robe Choice
   PL: Bambusowy Kapelusz i Szata: wybór
77. [Wydarzenie [10510] — opis] 눈 앞에 푸른 빛의 글자들이 둥둥 떠다닌다.\n\n글자들은 비슷한 단어들이 줄줄이 쓰여 있어 이해가 어려운 것 같다.\n\n'옳은 것을 옳다 하고 그른 것을 그르다 함이 옳지 않으며,'\n\n'그른 것을 옳다 하고 옳은 것을 그르다 함이 옳지 않음이 아니다.'\n\n'그른 것을 옳다 하고 옳은 것을 그르다 함이 그른 것이 아니며,'\n\n'옳다는 것을 옳다 하고 그른 것을 그르다고 함이 도리어 이 그른 것을 옳다 함이다.'\n\n...이 말에 대한 감상이 필요한 걸까?\n\n무슨 뜻일까.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shimmering blue letters float before you.\n\nThe way that these similar words are ordered makes it difficult to understand what it's trying to say.\n\nTo say what is right is right and what is wrong is wrong is not right,\n\nbut that is not to say that to say what is wrong is right and right is wrong is wrong.\n\nTo say that what is wrong is right and right is wrong is not wrong,\n\nand to say that what is right is right and what is wrong is wrong is, in turn, to say that this wrong is right.\n\n... Does it want my impression of these words?\n\nWhat is it talking about?
   PL: Przed oczami unoszą się litery z niebieskiego światła.\n\nPodobne słowa ciągną się rzędami, więc trudno cokolwiek z nich zrozumieć.\n\n‘Nazywać słuszne słusznym, a błędne błędnym - to niesłuszne,’\n\n‘a nazywać błędne słusznym, a słuszne błędnym - to nie jest niesłuszne.’\n\n‘Nazywać błędne słusznym, a słuszne błędnym - to nie błąd,’\n\n‘a nazywać słuszne słusznym, a błędne błędnym - to właśnie nazywać ten błąd słusznym.’\n\n…Czy ktoś oczekuje mojego zdania o tych słowach?\n\nCo to może znaczyć?
78. [Wydarzenie [10510] — opcja 1 — opcja wyboru] 옳고 그름이 가장 중요한 것일까? 중요한 건 다른 것이라고 말한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].options[#0].message
   limit: do 180 znaków
   EN: What is 'right' and what is 'wrong'... is it really that important to tell which is which? Say that what really matters is something else.
   PL: Czy słuszne i błędne to naprawdę najważniejsze? Powiedzieć, że ważne jest coś innego.
79. [Wydarzenie [10510] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Oddech)
80. [Wydarzenie [10510] — opcja 2 — opcja wyboru] 그래도 옳은 것을 옳다고 말해야 한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].options[#1].message
   limit: do 120 znaków
   EN: Still, it must be said that what is right, is right.
   PL: Mimo wszystko słuszne trzeba nazywać słusznym.
81. [Wydarzenie [10510] — opcja 2 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].options[#1].messageDesc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971049]: Worn Hilt Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

82. [Wydarzenie [971049] — nazwa] 낡은 칼자루 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].name
   limit: do 40 znaków
   EN: Worn Hilt Choice
   PL: Wysłużona Rękojeść: wybór
83. [Wydarzenie [971049] — opis] "여긴 선술집인가?"\n\n술집처럼 보이는 공간에서 사람들이 기분 좋은 듯 떠들고 있다.\n\n자연스럽게 빈자리 하나를 찾아 앉으니, 근처에 앉은 이들이 말을 걸어왔다.\n\n"뭐야. 못 보던 얼굴인데?"\n\n"기분 좋은 날 괜히 힘 빼지 말고 앉아. 오늘은 거슬려도 다 봐주는 걸로."\n\n"옙! 알겠습니다, 누님!"\n\n주변 사람들은 모두 검을 차고 있다.\n\n검에는 신기한 구름무늬가 물결처럼 새겨져 있다.\n\n"요즘 새로 생긴 조직 보셨습니까?"\n\n"아, 그... 창을 주무기로 쓴다던..."\n\n"최고의 무기인 검을 두고, 그런 걸 쓰다니."\n\n"솔직히 우리가 엄지 산하긴 하지만, 주먹이나 총보단 검이 더 멋있잖아."\n\n"마침 여기 공정한 시선으로 봐줄 사람이 있네."\n\n시선이 나와 수감자들을 향한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].desc
   limit: do 1360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Is this a tavern?"\n\nWe walk into what seems to be a bar of sorts, its guests rowdily drinking and chatting about in groups.\n\nWe find a seat to relax, but another group that was sitting nearby approaches us.\n\n"What's going on here? I haven't seen your faces around here before..."\n\n"This is a good day, boys—let this one slide. Don't stir up unnecessary trouble."\n\n"Yes, dame! Of course, dame!"\n\nThat's when we realize that they're all carrying swords with them.\n\nSwords engraved with elaborate cloud patterns.\n\n"Did you hear about that new Syndicate that sprang up today?"\n\n"Ah, the... the group that primarily uses spears, right...?"\n\n"Dumbasses. Swords are the most superior form of weaponry there is, the apex of arms. And they use <i>spears</i> instead?\n\n"Let's all be completely honest here, guys. Sure, we're a Thumb subsidiary, but there's just something badass about a sword, huh? Way cooler than fists or guns."\n\n"Good thing we have these fine people here to give us a most fair assessment on the superiority of swords.\n\nWe feel their gaze simultaneously turning to look at us.
   PL: “To jakaś knajpa?”\n\nW lokalu przypominającym szynk ludzie gwarzą w dobrym humorze.\n\nGdy jak gdyby nigdy nic siadamy na wolnym miejscu, zagadują nas ci, co siedzą obok.\n\n“Co jest? Nowe twarze?”\n\n“Nie psujcie sobie dobrego dnia. Siadać. Dziś przymykamy oko, nawet jak ktoś działa na nerwy.”\n\n“Tak jest! Zrozumiano, szefowo!”\n\nWszyscy dookoła mają miecze u pasa.\n\nNa ostrzach falują wygrawerowane osobliwe wzory chmur.\n\n“Widzieliście tę nową organizację?”\n\n“A, tę… co podobno walczy głównie włóczniami…”\n\n“Mają miecz, najlepszą broń, a używają czegoś takiego.”\n\n“Szczerze, niby podlegamy Kciukowi, ale miecz to jednak lepszy szpan niż pięści czy spluwy.”\n\n“O, akurat jest tu ktoś, kto oceni bezstronnie.”\n\nSpojrzenia kierują się na mnie i Grzeszników.
84. [Wydarzenie [971049] — opcja 1 — opcja wyboru] 검이 그 정도인지 잘 모르겠다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].options[#0].message
   limit: do 120 znaków
   EN: Are swords really all that, though?
   PL: Nie wiem, czy miecz jest aż taki wspaniały.
85. [Wydarzenie [971049] — opcja 1 — wariant 1 — rezultat wyboru] "이 자식 묻을까요?"\n\n"쯧. 우리가 검이 뭐 진짜 최강의 병기라고 생각해서 말하겠냐."\n\n"여기 다 검 찬 놈들 밖에 없는 거 안 보이냐? 눈치 안 챙겨?"\n\n"얘들 화났네. 너희가 맞장구 좀 쳐주지 그랬어."\n\n"난 먼저 가봐야겠다. 내 말 기억하지? 이 사람들 건들지 말고."\n\n"넵, 누님!"\n\n대장으로 보이는 사람이 나가자, 술집 내부의 분위기가 금세 살벌해졌다.\n\n조용히, 그리고 조심히 자리를 벗어났다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].options[#0].result[#0]
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Let's put 'em six feet under. Let's go."\n\n"Tsk, it's not like we seriously think that swords are actually the best weapons in the world."\n\n"Look around ya, see anyone without a sword? Learn to read the room."\n\n"Looks like you pissed off my boys. Would it have hurt to pretend to go along with them?"\n\n"I think I'll head out now. Remember what I said earlier—don't start trouble and leave them alone."\n\n"Yes, dame!"\n\nAs soon as the person who appeared to be their leader left the room, things became a lot more tense all of a sudden...\n\nWe quietly and carefully excused ourselves and left the place.
   PL: “Zakopać tego gnojka?”\n\n“Tsk. Myślisz, że gadamy tak, bo naprawdę wierzymy, że miecz to najpotężniejsza broń?”\n\n“Nie widzisz, że wszyscy tu noszą miecze? Nie umiesz wyczuć atmosfery?”\n\n“Chłopaki się wkurzyli. Trzeba było im trochę przytaknąć.”\n\n“Muszę już iść. Pamiętacie, co mówiłam? Tych ludzi nie ruszać.”\n\n“Tak jest, szefowo!”\n\nGdy ta, która wyglądała na przywódczynię, wyszła, atmosfera w knajpie natychmiast zrobiła się groźna.\n\nCicho i ostrożnie się wymknęliśmy.
86. [Wydarzenie [971049] — opcja 2 — opcja wyboru] 검이야 말로 무기의 왕이다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].options[#1].message
   limit: do 120 znaków
   EN: Swords are indeed the king of all weapons. Hail!
   PL: Miecz to król wszelkiej broni.
87. [Wydarzenie [971049] — opcja 2 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=971049].options[#1].messageDesc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971050]: Bamboo Hat & Dopo Robe Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

88. [Wydarzenie [971050] — nazwa] 삿갓 도포 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].name
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Wydarzenie [971050] — opis] 돌담을 따라 걷자, 두 행인의 말소리가 들린다.\n\n"니들도 고생이 많네."\n\n"갑자기 뚝 떨어진 검계 놈들만 아니었어도, 상납에 차질이 없었을 텐데..." \n\n한명의 옷차림이 유독 이질적이다. \n\n수감자 중 몇몇이 엄지라고 수군거리는 소리가 들린다.\n\n"일단 구역을 침범한 건 확실히 응징하고..."\n\n"물론이죠."\n\n"대신 예의를 갖출 사람에겐 갖춰가면서. 알지?"\n\n"잠깐, 너흰 누구지? 검계 놈…은 아닌 것 같은데."\n\n앞을 걷던 자들은 우리의 인기척을 눈치챘는지 뒤를 돌아보았다.\n\n"흠. 이렇게 된 거 이 녀석에게도 물어볼까."\n\n"거기 너. 넌 지금 흑운회의 정세에 대해 어떻게 생각하냐?"\n\n"잘 말하는 편이 좋을 거야."
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].desc
   limit: do 1130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Walking along the stone brick wall, we hear a pair of voices conversing.\n\n"I understand that you've been having some trouble as of late."\n\n"We would not have had any troubles with the tributes if those Blade Lineage bastards had not suddenly appeared in our turf, sir..."\n\nThe outfit of one of the pair stands out.\n\nI can hear some of the Sinners recognizing it as the uniform of the Thumb.\n\n"First, exact the appropriate punishment for breaking into your turf..."\n\n"Of course, sir."\n\n"But don't forget to show the right respect for those who deserve it. Am I understood?"\n\n"Wait. Who's there? Is it the Blade Lineage...? Hm, doesn't seem like it."\n\nNoticing our presence, the pair turns around to face us.\n\n"Hm. Why don't we ask for their opinion as well, now that they're here?"\n\n"You there. What are your thoughts on the Kurokumo Clan's current status?"\n\n"Better choose your words carefully."
   PL: Gdy idziemy wzdłuż kamiennego muru, słychać rozmowę dwóch przechodniów.\n\n“Macie ostatnio sporo kłopotów.”\n\n“Gdyby nie ci z Rodu Ostrza, co nagle spadli nam na głowę, z daniną nie byłoby problemu…”\n\nStrój jednego z nich wyraźnie odstaje od reszty.\n\nSłyszę, jak kilku Grzeszników szepcze, że to Kciuk.\n\n“Najpierw trzeba surowo ukarać to wtargnięcie na wasz teren…”\n\n“Oczywiście.”\n\n“Ale tym, którym się należy, okazujcie należny szacunek. Jasne?”\n\n“Chwila, kim wy jesteście? Raczej nie z Rodu Ostrza…”\n\nIdący przed nami chyba wyczuli naszą obecność, bo się odwrócili.\n\n“Hm. Skoro już tu jest, zapytajmy i jego.”\n\n“Ty tam. Co sądzisz o obecnym położeniu Klanu Kurokumo?”\n\n“Lepiej dobrze się zastanów, co mówisz.”
90. [Wydarzenie [971050] — opcja 1 — opcja wyboru] 안타깝지만, 검계와 싸워나갈 수밖에 없어 보이네.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].options[#0].message
   limit: do 120 znaków
   EN: Unfortunately, war with the Blade Lineage seems to be the only option.
   PL: Szkoda, ale chyba nie ma wyjścia: trzeba walczyć z Rodem Ostrza.
91. [Wydarzenie [971050] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
92. [Wydarzenie [971050] — opcja 2 — opcja wyboru] 싸움터 옆에 있다가 지팡이에 맞은 격이다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].options[#1].message
   limit: do 120 znaków
   EN: Wrong place at the wrong time, man.
   PL: Ot, oberwali rykoszetem, bo stali za blisko bójki.
93. [Wydarzenie [971050] — opcja 2 — wariant 1 — rezultat wyboru] "도시에선 흔한 일이지."\n\n"뭐, 그냥 보낼까요? 그렇게 재밌는 답을 꺼낼 놈으로 보이지도 않고…"\n\n"들었으면 가라. 마음 바뀌기 전에."
   źródło: ActionEvents_Ycgd.json :: dataList[id=971050].options[#1].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A regular occurrence in the City."\n\n"Why don't we just let 'em go, sir? Doesn't seem like they have anything interesting to contribute."\n\n"You heard him. Scram, before we change our minds."
   PL: “W Mieście to codzienność.”\n\n“To co, puścić go? Nie wygląda, żeby miał coś ciekawego do powiedzenia…”\n\n“Słyszałeś. Spadaj, zanim zmienię zdanie.”

## Wydarzenie interaktywne [910701]: 'Yield My Flesh to Claim Their Bones' Dungeon Renewal Starting Point (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

94. [Wydarzenie [910701] — nazwa] 육참골단 던전 리뉴얼 시작점
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].name
   limit: do 90 znaków
   EN: 'Yield My Flesh to Claim Their Bones' Dungeon Renewal Starting Point
   PL: “Poświęcić ciało, by zmiażdżyć kości”: odnowiony loch, punkt startowy
95. [Wydarzenie [910701] — opis] 심상 던전 입구에는 자판기가 배치되어 있다.\n\n자판기에는 여러 버튼들이 늘어서 있다.\n\n어떻게 할까?
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We find a vending machine at the entrance of the Dungeon of the Fathoms.\n\nWe see rows of buttons on the vending machine.\n\nWhat should we do?
   PL: Przy wejściu do lochu wyobrażeń stoi automat.\n\nNa automacie ciągną się rzędy przycisków.\n\nCo robimy?
96. [Wydarzenie [910701] — opcja 1 — opcja wyboru] 제일 윗열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#0].message
   limit: do 120 znaków
   EN: Press one of the buttons on the top row.
   PL: Nacisnąć jeden z przycisków w najwyższym rzędzie.
97. [Wydarzenie [910701] — opcja 1 — podpowiedź efektu] 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Poise E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Oddech)
98. [Wydarzenie [910701] — opcja 1 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#0].result[#0]
   limit: do 120 znaków
   EN: We pick up the E.G.O Gift that dropped from the vending machine with a clunk.
   PL: Podnieśliśmy E.G.O Gift, który z łoskotem wypadł z automatu.
99. [Wydarzenie [910701] — opcja 2 — opcja wyboru] 중간 열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#1].message
   limit: do 120 znaków
   EN: Press one of the buttons on the middle row.
   PL: Nacisnąć jeden z przycisków w środkowym rzędzie.
100. [Wydarzenie [910701] — opcja 2 — podpowiedź efektu] 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain a Slash E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Cięcie)
101. [Wydarzenie [910701] — opcja 2 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#1].result[#0]
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Wydarzenie [910701] — opcja 3 — opcja wyboru] 제일 아랫열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#2].message
   limit: do 120 znaków
   EN: Press one of the buttons on the bottom row.
   PL: Nacisnąć jeden z przycisków w najniższym rzędzie.
103. [Wydarzenie [910701] — opcja 3 — podpowiedź efektu] 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (uniwersalny)
104. [Wydarzenie [910701] — opcja 3 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#2].result[#0]
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [910702]: 'Yield My Flesh to Claim Their Bones' Dungeon Renewal Normal Fusion (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

105. [Wydarzenie [910702] — nazwa] 육참골단 던전 리뉴얼 Normal 합성
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].name
   limit: do 90 znaków
   EN: 'Yield My Flesh to Claim Their Bones' Dungeon Renewal Normal Fusion
   PL: “Poświęcić ciało, by zmiażdżyć kości”: odnowiony loch, fuzja Normal
106. [Wydarzenie [910702] — opis] 익숙한 쉼터의 모습이다.\n\n입구는 잠겨있고 유리문에 무언가가 붙어있다.\n\n'죄송합니다. 주인장의 사정으로 금일은 영업하지 않습니다.'\n\n'대신 합성 장치는 이용 가능하오니, 합성을 이용하실 고객님께서는 입구 옆에 있는 장치를 사용해주시면 대단히 감사드리겠습니다!'\n\n어떻게 할까?
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We come upon a familiar rest stop.\n\nThe glass door is locked, with a notice attached to it.\n\n'We are closed today due to personal reasons. We apologize for the inconvenience.'\n\n'However, our fusion device is available for use. Customers requiring fusion service are kindly asked to use the device beside the entrance.'\n\nWhat should we do?
   PL: Znajomo wyglądające miejsce odpoczynku.\n\nWejście jest zamknięte, a na szklanych drzwiach coś przyklejono.\n\n‘Przepraszamy. Z przyczyn osobistych właściciela dziś nieczynne.’\n\n‘Urządzenie do fuzji jest jednak dostępne. Klientów, którzy chcą skorzystać z fuzji, uprzejmie prosimy o użycie urządzenia obok wejścia. Serdecznie dziękujemy!’\n\nCo robimy?
107. [Wydarzenie [910702] — opcja 1 — opcja wyboru] 녹슨 칼자루와 조각난 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#0].message
   limit: do 120 znaków
   EN: Try putting in Rusted Hilt and Fractured Blade.
   PL: Włożyć Zardzewiałą Rękojeść i Pokruszone Ostrze.
108. [Wydarzenie [910702] — opcja 1 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#0].result[#0]
   limit: do 120 znaków
   EN: After a drawn-out rattling, an E.G.O Gift drops from the device.
   PL: Po dłuższym klekotaniu z urządzenia wypadł E.G.O Gift.
109. [Wydarzenie [910702] — opcja 2 — opcja wyboru] 녹슨 칼자루와 부서진 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#1].message
   limit: do 120 znaków
   EN: Try putting in Rusted Hilt and Broken Blade.
   PL: Włożyć Zardzewiałą Rękojeść i Złamane Ostrze.
110. [Wydarzenie [910702] — opcja 2 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#1].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Wydarzenie [910702] — opcja 3 — opcja wyboru] 마땅히 넣을 만한 게 없다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#2].message
   limit: do 120 znaków
   EN: There is nothing that seems right to put in the device.
   PL: Nie ma nic, co warto by włożyć.
112. [Wydarzenie [910702] — opcja 3 — wariant 1 — rezultat wyboru] 마땅히 넣을 만한 E.G.O 기프트가 없어보인다.\n\n아쉬움을 뒤로 하고 마저 가던 길로 이동했다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#2].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We have nothing quite suitable to put in the device.\n\nThere was no choice but to return to the road.
   PL: Chyba nie mamy żadnego E.G.O Gift, który warto by włożyć.\n\nZ żalem ruszyliśmy dalej.

## Wydarzenie interaktywne [911501]: 'Yield My Flesh to Claim Their Bones' Renewal Hard Fusion (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

113. [Wydarzenie [911501] — nazwa] 육참골단 던전 리뉴얼 Hard 합성
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].name
   limit: do 80 znaków
   EN: 'Yield My Flesh to Claim Their Bones' Renewal Hard Fusion
   PL: “Poświęcić ciało, by zmiażdżyć kości”: odnowienie, fuzja Hard
114. [Wydarzenie [911501] — opis] 익숙한 쉼터의 모습이다.\n\n입구는 잠겨있고 유리문에 무언가가 붙어있다.\n\n'죄송합니다. 주인장의 사정으로 금일은 영업하지 않습니다.'\n\n'대신 합성 장치는 이용 가능하오니, 합성을 이용하실 고객님께서는 입구 옆에 있는 장치를 사용해주시면 대단히 감사드리겠습니다!'\n\n어떻게 할까?
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Wydarzenie [911501] — opcja 1 — opcja wyboru] 녹슨 칼자루와 조각난 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#0].message
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Wydarzenie [911501] — opcja 1 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#0].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Wydarzenie [911501] — opcja 2 — opcja wyboru] 녹슨 칼자루와 부서진 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#1].message
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Wydarzenie [911501] — opcja 2 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#1].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Wydarzenie [911501] — opcja 3 — opcja wyboru] 낡은 칼자루와 조각난 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#2].message
   limit: do 120 znaków
   EN: Try putting in Worn Hilt and Fractured Blade.
   PL: Włożyć Wysłużoną Rękojeść i Pokruszone Ostrze.
120. [Wydarzenie [911501] — opcja 3 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#2].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [Wydarzenie [911501] — opcja 4 — opcja wyboru] 낡은 칼자루와 부서진 칼날을 넣어본다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#3].message
   limit: do 120 znaków
   EN: Try putting in Worn Hilt and Broken Blade.
   PL: Włożyć Wysłużoną Rękojeść i Złamane Ostrze.
122. [Wydarzenie [911501] — opcja 4 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#3].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Wydarzenie [911501] — opcja 5 — opcja wyboru] 마땅히 넣을 만한 게 없다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#4].message
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Wydarzenie [911501] — opcja 5 — wariant 1 — rezultat wyboru] 마땅히 넣을 만한 E.G.O 기프트가 없어보인다.\n\n아쉬움을 뒤로 하고 마저 가던 길로 이동했다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911501].options[#4].result[#0]
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [911502]: Worn Hilt Choice (ActionEvents_Ycgd)
- plik gry: `ActionEvents_Ycgd.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

125. [Wydarzenie [911502] — nazwa] 낡은 칼자루 선택지
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].name
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Wydarzenie [911502] — opis] "여긴 선술집인가?"\n\n술집처럼 보이는 공간에서 사람들이 기분 좋은 듯 떠들고 있다.\n\n자연스럽게 빈자리 하나를 찾아 앉으니, 근처에 앉은 이들이 말을 걸어왔다.\n\n"뭐야. 못 보던 얼굴인데?"\n\n"기분 좋은 날 괜히 힘 빼지 말고 앉아. 오늘은 거슬려도 다 봐주는 걸로."\n\n"옙! 알겠습니다, 누님!"\n\n주변 사람들은 모두 검을 차고 있다.\n\n검에는 신기한 구름무늬가 물결처럼 새겨져 있다.\n\n"요즘 새로 생긴 조직 보셨습니까?"\n\n"아, 그... 창을 주무기로 쓴다던..."\n\n"최고의 무기인 검을 두고, 그런 걸 쓰다니."\n\n"솔직히 우리가 엄지 산하긴 하지만, 주먹이나 총보단 검이 더 멋있잖아."\n\n"마침 여기 공정한 시선으로 봐줄 사람이 있네."\n\n시선이 나와 수감자들을 향한다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Wydarzenie [911502] — opcja 1 — opcja wyboru] 검이 그 정도인지 잘 모르겠다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].options[#0].message
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Wydarzenie [911502] — opcja 1 — wariant 1 — rezultat wyboru] "이 자식 묻을까요?"\n\n"쯧. 우리가 검이 뭐 진짜 최강의 병기라고 생각해서 말하겠냐."\n\n"여기 다 검 찬 놈들 밖에 없는 거 안 보이냐? 눈치 안 챙겨?"\n\n"얘들 화났네. 너희가 맞장구 좀 쳐주지 그랬어."\n\n"난 먼저 가봐야겠다. 내 말 기억하지? 이 사람들 건들지 말고."\n\n"넵, 누님!"\n\n대장으로 보이는 사람이 나가자, 술집 내부의 분위기가 금세 살벌해졌다.\n\n조용히, 그리고 조심히 자리를 벗어났다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].options[#0].result[#0]
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Wydarzenie [911502] — opcja 2 — opcja wyboru] 검이야 말로 무기의 왕이다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].options[#1].message
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Wydarzenie [911502] — opcja 2 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=911502].options[#1].messageDesc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [108201]: 108201 (ActionEvents_a1c971)
- plik gry: `ActionEvents_a1c971.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

131. [Wydarzenie [108201] — opis] "제압은 굉장히 순조롭네만, 무언가 걸리는 것이라도 있는 건가?"\n\n"음. 관리자, 자네가 본 것 그대로일세. 약간의 검열이 들어갔지만, 숨기는 것 없이 보여주었지."\n\n"나는 직원들을 버리고 혼자 나온 것이 잘못이라 생각하진 않는다네."\n\n"아, 물론 윤리적인 의미에서 잘못일 수 있음은 알고 있지. 하지만 관리자, 자네도 알지 않나?"\n\n"이 도시에서 그런 시각이 얼마나 부질없고 허망한지 말일세."\n\n호엔하임의 시선이 느껴진다.\n\n그의 말대로 제압은 순조롭지만, 이렇게 끝나선 안 될 것 같은 직감이 든다.\n\n무엇을 말해야할까.\n\n호엔하임은, 우리에게 무엇을 감추고 싶어하는 걸까.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].desc
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "What plagues your mind, manager? Your suppression efforts seem to be smooth-sailing."\n\n"Mm. It is exactly as you have seen, manager, save for a few parts that were censored. I concealed nothing from your view."\n\n"I don't believe I have committed any wrong by escaping that place alone, leaving the others to be buried there."\n\n"Ah, of course. It may be reprehensible from a moral standpoint. But why would anyone ever look at it from that perspective, manager?"\n\n"Especially when you are well aware that, in the City, such a perspective is entirely irrelevant and worthless."\n\nI can feel his gaze on me.\n\nLike he said, the suppression is going well. But this feels wrong—that it shouldn't end like this.\n\nWhat should I tell him?\n\nWhat is Hohenheim trying to hide from us?
   PL: “Tłumienie idzie wyjątkowo gładko, a jednak coś cię gryzie?”\n\n“Hm. Kierowniku, wszystko jest dokładnie tak, jak widziałeś. Wprowadziłem drobną cenzurę, ale pokazałem ci wszystko, niczego nie ukrywając.”\n\n“Nie uważam, by porzucenie pracowników i wyjście stamtąd w pojedynkę było złe.”\n\n“Ach, oczywiście zdaję sobie sprawę, że w sensie etycznym mogło być złe. Ale Kierowniku, czyż sam nie wiesz…”\n\n“jak jałowe i złudne jest takie spojrzenie w tym Mieście?”\n\nCzuję na sobie wzrok Hohenheima.\n\nJak sam powiedział, tłumienie idzie gładko, ale przeczucie mówi mi, że nie może się tak skończyć.\n\nCo powinienem powiedzieć?\n\nCo takiego Hohenheim chce przed nami ukryć?
132. [Wydarzenie [108201] — opcja 1 — opcja wyboru] 사실 잘못이라고 생각하는 거 아냐?
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#0].message
   limit: do 120 znaków
   EN: What if you <i>do</i> feel like what you did was wrong?
   PL: Tak naprawdę uważasz, że to było złe, prawda?
133. [Wydarzenie [108201] — opcja 1 — podpowiedź efektu] 선택 시, 이번 전투 동안 호흡 관련 패시브 「적응」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#0].messageDesc
   limit: do 120 znaków
   EN: Weakens the Poise Passive 「Adaptation」 for this Encounter
   PL: Po wyborze pasywka Oddechu “Adaptacja” słabnie na czas tej walki
134. [Wydarzenie [108201] — opcja 1 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"그 지적이 나온 배경에 대해서는 알 것 같군."\n\n"허나, 아닐세."\n\n"이미 그 문제에 대해서, 많은 고민을 했고 최종적으로 잘못이 아니라 확신한지 꽤 오랜 시간이 지난 참이지."\n\n"미리 말해두자면, 나는 연구자로서 드물게도 확률과 통계를 퍽 싫어한다네."\n\n"그곳에서 비이성적인 뽑기를 제안하는 것도, 야만적인 무력 다툼을 하는 것도 이 호엔하임이라는 존재가 떠올릴 방법이 아니야."\n\n"그래, 떠올릴 수 있는 방법 따윈 없었다네."\n\n"할 수 있는 거라곤 고작 밖에서의 쓸모라는… 생존욕구 앞에서는 무의미한 주장일 뿐이었지."\n\n"하지만… 그들은 객관적인 판단을 내려주었어. 생존하고 싶다는 욕망을 넘어, 미래의 가치를 생각해주었지."\n\n"그러니 잘못이라 생각하지 않는 걸세."\n\n"잘못이어서도… 안된다는 거지."\n\n잘못하지 않았다. 죄가 되지 않는다.\n\n호엔하임은 그렇게 말하면서도, 무언가의 책임을 떨쳐내지 못한 것처럼 보였다.\n\n특히 마지막 말에는… 특유의 말투에서 느껴지던 확신이 유난히 옅어진 것도 같았다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#0].result[#0]
   limit: do 1640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faust relayed my words to Hohenheim.\n\n"I see how you may have arrived at that conclusion."\n\n"But you are incorrect."\n\n"I have already done much contemplation regarding that matter, and have definitively concluded a long time ago that I have indeed done no wrong."\n\n"Let me say this in advance, that I am a rare breed of researcher who detests the study of probabilities and statistics."\n\n"I, Hohenheim, am not the kind to make irrational suggestions such as drawing lots to see who gets to survive. I am not the kind to partake in barbaric contests of strengths to survive, either."\n\n"Indeed, there was no other recourse."\n\n"My only option was to come up with an argument that was ultimately vain before the urge to survive—arguing for my survival on the grounds that I was the most useful one out of us all."\n\n"However... they all made a rather objective decision for me. They overcame their base desires for mere survival and made a forward-thinking decision for the future."\n\n"So, no. I have no reason to believe what I did was wrong."\n\n"... It shouldn't be wrong."\n\n'I didn't do anything wrong. This wasn't a sin.'\n\nEven as Hohenheim defended himself, it seemed as though some sense of responsibility was pulling him down.\n\nEspecially those last words... I could barely sense his usual air of confidence.
   PL: Faust przekazała moje słowa Hohenheimowi.\n\n“Rozumiem, skąd wzięła się ta uwaga.”\n\n“A jednak nie.”\n\n“Wiele już się nad tym zastanawiałem i dawno temu doszedłem do ostatecznego przekonania, że nie było to złe.”\n\n“Zaznaczę od razu, że jak na badacza wyjątkowo nie znoszę rachunku prawdopodobieństwa i statystyki.”\n\n“Zaproponować tam irracjonalne losowanie albo barbarzyńską walkę na siłę… to nie są metody, które przyszłyby do głowy istocie zwanej Hohenheimem.”\n\n“Tak, żadna metoda nie przychodziła mi do głowy.”\n\n“Mogłem jedynie powołać się na swoją przydatność na zewnątrz… argument bez znaczenia wobec woli przetrwania.”\n\n“Ale… oni dokonali obiektywnej oceny. Ponad pragnienie przeżycia przedłożyli wartość przyszłości.”\n\n“Dlatego nie uważam, że to było złe.”\n\n“To nie… może być złe.”\n\nNie zrobiłem nic złego. To nie jest grzech.\n\nChoć Hohenheim tak mówił, wyglądał, jakby nie potrafił zrzucić z siebie ciężaru jakiejś odpowiedzialności.\n\nZwłaszcza w ostatnich słowach… pewność, którą zwykle czuć w jego charakterystycznym tonie, jakby wyraźnie osłabła.
135. [Wydarzenie [108201] — opcja 2 — opcja wyboru] 무언가로부터 네가 도망치고 있는 것 같아.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#1].message
   limit: do 120 znaków
   EN: You're running away from something.
   PL: Wygląda, jakbyś przed czymś uciekał.
136. [Wydarzenie [108201] — opcja 2 — podpowiedź efektu] 선택 시, 이번 전투 동안 보호막 관련 패시브 「방어기제」가 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#1].messageDesc
   limit: do 120 znaków
   EN: Weakens the Shield Passive 「Defense Mechanism」 for this Encounter
   PL: Po wyborze pasywka Tarczy “Mechanizm obronny” słabnie na czas tej walki
137. [Wydarzenie [108201] — opcja 2 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"도망이라니 흥미로운 지적이군."\n\n"허나 반론하자면, 내가 택한 것이 도망은 아니라네. 일어난 사건을 부정하고 회피하는 것은 너무 병리적인 선택이지 않나."\n\n"문제를 직면하지 않으면, 해결되지 않는다는 것을 나는 인지하고 있다네."\n\n"이것만으로도 평범한 인간들보다 뛰어나다고 볼 수 있겠군."\n\n"무언가 문제가 생겼을 때, 혹은 드물게 감정에 흔들림이 일었을 때… 나는 그것을 논리적으로 해명하려 노력한다네."\n\n"인지한 것을 재구성하고, 감정을 조절하지. 단순히 화만 내는 것은 낭비잖나."\n\n"…하지만 그래. 자네의 말을 듣고 냉철히 성찰한 결과… 인정할 수밖에 없겠군."\n\n"심상 내에서의 이 모든 검열이, 그리 성숙하진 못했음을."\n\n"물론 그렇다고 검열을 풀어줄 생각은 조금도 없다네. 자네의 말 몇마디에 흔들릴 정도로 유약한 자아를 갖진 않았으니."\n\n호엔하임이 하는 말의 대부분은 이해하지 못했지만…\n\n그가 설명하는 모든 것이, 자신을 스스로의 감정에게서 떨어뜨리려는 것만 같다는 생각이 지워지지 않는다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#1].result[#0]
   limit: do 1480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faust relayed my words to Hohenheim.\n\n"Running away? An interesting point."\n\n"But allow me to retort. My choice was not to run away. To deny and evade what has happened is too pathological a choice, isn't it?"\n\n"I am very well aware that the only way to solve a problem is to face it head-on."\n\n"Which is another aspect of myself that sets me apart from the common man."\n\n"When an issue arises, or, in very rare cases, were I to find myself in a tumult of emotional nature... I first attempt to establish a logical explanation."\n\n"I reconstruct what was perceived and regulate my emotions. Expressing fury and anger is a plain waste of resources."\n\n"... But I must admit one thing. Now that I have conducted some level of cold introspection..."\n\n"... I will admit that it wasn't entirely mature of me to censor so much of my Fathoms."\n\n"Of course, this does not mean that I will now remove the censored memories. My ego is not so feeble as to be shaken by a few words."\n\nI didn't really understand most of what Hohenheim was talking about, but...\n\n... I can't shake this thought that everything he's been saying was just an effort to distance himself from his own emotions.
   PL: Faust przekazała moje słowa Hohenheimowi.\n\n“Ucieczka? Interesująca uwaga.”\n\n“Pozwól jednak, że zaoponuję: to, co wybrałem, nie było ucieczką. Zaprzeczanie temu, co się wydarzyło, i unikanie tego byłoby wyborem nazbyt patologicznym, nie sądzisz?”\n\n“Mam świadomość, że problemu, któremu nie stawi się czoła, nie da się rozwiązać.”\n\n“Już samo to pozwala uznać, że przewyższam przeciętnych ludzi.”\n\n“Kiedy pojawia się problem albo kiedy, z rzadka, chwieją mną emocje… staram się wyjaśnić to logicznie.”\n\n“Przebudowuję to, co postrzegłem, i reguluję emocje. Sama złość to przecież marnotrawstwo, czyż nie?”\n\n“…Ale owszem. Wysłuchawszy cię i chłodno to przemyślawszy… muszę przyznać…”\n\n“że cała ta cenzura w moich wyobrażeniach nie była zbyt dojrzała.”\n\n“Rzecz jasna nie mam najmniejszego zamiaru jej znosić. Moja jaźń nie jest tak krucha, by zachwiało nią kilka twoich słów.”\n\nWiększości z tego, co mówił Hohenheim, nie zrozumiałem, ale…\n\nnie mogę się pozbyć wrażenia, że wszystko, co wyjaśnia, to tylko próba odgrodzenia się od własnych uczuć.
138. [Wydarzenie [108201] — opcja 3 — opcja wyboru] 네가 보여준 과거에는 이면이 있어.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#2].message
   limit: do 120 znaków
   EN: There is another side to that story you've told me.
   PL: Przeszłość, którą mi pokazałeś, ma drugie dno.
139. [Wydarzenie [108201] — opcja 3 — podpowiedź efektu] 선택 시, 이번 전투 동안 정신력 관련 패시브 「확증편향」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#2].messageDesc
   limit: do 120 znaków
   EN: Weakens the SP Passive 「Confirmation Bias」 for this Encounter
   PL: Po wyborze pasywka Poczytalności “Efekt potwierdzenia” słabnie na czas tej walki
140. [Wydarzenie [108201] — opcja 3 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"이면이라. 그럴 듯한 지적일세."\n\n"맞는 말이야. 심상, 속마음… 그런 허울 좋은 것에 휘둘리다보면 잊을 수 있는 본질이지."\n\n"사실 기억이라는 건 결과적으로 한정된 시각을 가지고 있다네."\n\n"절대적인 진실만이 있다고 생각하는 마음 깊은 곳, 이 심상 속에서조차… 인간은 거짓을 말할 수 있다는 걸세. 놀랍지 않은가?"\n\n"메타인지 오류, 라고 부른다네. 혹은 무의식적인 편향이라 부를 때도 있지."\n\n"… 자네는 말하고 싶은가 보군. 내가 보여준 장면이, 그저 멋대로 만들어낸 왜곡된 이야기에 불과하다고."\n\n"…그래, 이곳에 직원의 시각은 없다네. 확인할 길도 없지. 그야 당연하지 않은가?"\n\n"그들은 모두 땅에 묻혀, 한마디 말조차 꺼낼 수 없을 테니."\n\n호엔하임의 말을 모두 들은 나는, 베르길리우스나 돈키호테가 내게 해온 말을 조금이나마 이해할 수 있었다.\n\n인간의 얼굴에서 한없이 벗어난, 뒤틀림의 외양임에도…\n\n어쩐지 호엔하임의 표정이 더 없이 쓸쓸해 보인다는 생각이 들었다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108201].options[#2].result[#0]
   limit: do 1490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faust relayed my words to Hohenheim.\n\n"Another side to my story, is it? Indeed, indeed. That is quite feasible."\n\n"You are correct. That 'another side' is what oft gets lost in the process of obsessing over specious concepts like the Fathoms and the heart."\n\n"Speaking from a consequential point of view, perspective provided by one's memory is narrow by nature."\n\n"Even in the Fathoms—the deepest part of one's heart, where many believe lies nothing the empirical, absolute truth—we are still capable of lying. Fascinating, isn't it?"\n\n"They call it 'metacognitive error'. Some call it 'unconcious bias' as well."\n\n"... I see. You argue that the story I have shown you was simply a fabrication."\n\n"... Indeed, I have not shared any perspectives from my employees. But there is no way by which we may verify them, anyway. Isn't it obvious why that is?"\n\n"They're all buried underground. Reaved even of their final words."\n\n... I could finally understand, at least to a degree, what Vergilius and Don Quixote have been telling me.\n\nThough there was nothing to call a human 'face' remaining in his Distorted form...\n\n... I think I caught a glimpse of loneliness from Hohenheim's expression.
   PL: Faust przekazała moje słowa Hohenheimowi.\n\n“Drugie dno. Trafna uwaga.”\n\n“Masz rację. To istota rzeczy, o której łatwo zapomnieć, gdy człowiek daje się powodować tak z pozoru efektownym pojęciom jak wyobrażenia czy najskrytsze myśli.”\n\n“W gruncie rzeczy pamięć zawsze ma ograniczoną perspektywę.”\n\n“Nawet w głębi serca, gdzie ponoć istnieje wyłącznie prawda absolutna, w tych wyobrażeniach… człowiek potrafi kłamać. Czyż to nie zdumiewające?”\n\n“Nazywa się to błędem metapoznawczym. Albo czasem nieświadomym uprzedzeniem.”\n\n“…Widzę, że chcesz powiedzieć, iż scena, którą ci pokazałem, to tylko zniekształcona opowieść, którą sobie wymyśliłem.”\n\n“…Owszem, nie ma tu perspektywy pracowników. Nie da się jej też sprawdzić. Czyż to nie oczywiste?”\n\n“Wszyscy leżą pogrzebani w ziemi i nie wydobędą z siebie ani słowa.”\n\nWysłuchawszy Hohenheima do końca, choć trochę zrozumiałem to, co mówili mi Vergilius i Don Quixote.\n\nChoć to postać Zniekształcenia, w której nie ostało się nic z ludzkiej twarzy…\n\nnie wiedzieć czemu pomyślałem, że wyraz twarzy Hohenheima jest bezgranicznie samotny.

## Wydarzenie interaktywne [108202]: 108202 (ActionEvents_a1c971)
- plik gry: `ActionEvents_a1c971.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

141. [Wydarzenie [108202] — opis] "자네, 또 하고 싶은 말이 있나보군."\n\n"그래 말해보게나. 무엇을 물어도, 그에 답할 준비는 되어있으니."\n\n호엔하임의 시선이 느껴진다.\n\n이번에는 무엇을 말해야할까.\n\n호엔하임은, 우리에게 무엇을 감추고 싶어하는 걸까.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "It seems that there is something else you would like to tell me."\n\n"Very well, you may go ahead and ask. I am prepared to answer any of your questions."\n\nI can feel Hohenheim's gaze lingering on me.\n\nWhat should I say this time?\n\nWhat is Hohenheim trying to hide from us?
   PL: “Widzę, że masz mi jeszcze coś do powiedzenia.”\n\n“Mów śmiało. O cokolwiek zapytasz, jestem gotów odpowiedzieć.”\n\nCzuję na sobie wzrok Hohenheima.\n\nCo powiedzieć tym razem?\n\nCo takiego Hohenheim chce przed nami ukryć?
142. [Wydarzenie [108202] — opcja 1 — opcja wyboru] 사실 잘못이라고 생각하는 거 아냐?
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#0].message
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Wydarzenie [108202] — opcja 1 — podpowiedź efektu] 선택 시, 이번 전투 동안 호흡 관련 패시브 「적응」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#0].messageDesc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Wydarzenie [108202] — opcja 1 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"그 지적이 나온 배경에 대해서는 알 것 같군."\n\n"허나, 아닐세."\n\n"이미 그 문제에 대해서, 많은 고민을 했고 최종적으로 잘못이 아니라 확신한지 꽤 오랜 시간이 지난 참이지."\n\n"미리 말해두자면, 나는 연구자로서 드물게도 확률과 통계를 퍽 싫어한다네."\n\n"그곳에서 비이성적인 뽑기를 제안하는 것도, 야만적인 무력 다툼을 하는 것도 이 호엔하임이라는 존재가 떠올릴 방법이 아니야."\n\n"그래, 떠올릴 수 있는 방법 따윈 없었다네."\n\n"할 수 있는 거라곤 고작 밖에서의 쓸모라는… 생존욕구 앞에서는 무의미한 주장일 뿐이었지."\n\n"하지만… 그들은 객관적인 판단을 내려주었어. 생존하고 싶다는 욕망을 넘어, 미래의 가치를 생각해주었지."\n\n"그러니 잘못이라 생각하지 않는 걸세."\n\n"잘못이어서도… 안된다는 거지."\n\n잘못하지 않았다. 죄가 되지 않는다.\n\n호엔하임은 그렇게 말하면서도, 무언가의 책임을 떨쳐내지 못한 것처럼 보였다.\n\n특히 마지막 말에는… 특유의 말투에서 느껴지던 확신이 유난히 옅어진 것도 같았다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#0].result[#0]
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Wydarzenie [108202] — opcja 2 — opcja wyboru] 무언가로부터 네가 도망치고 있는 것 같아.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#1].message
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [Wydarzenie [108202] — opcja 2 — podpowiedź efektu] 선택 시, 이번 전투 동안 보호막 관련 패시브 「방어기제」가 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#1].messageDesc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Wydarzenie [108202] — opcja 2 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"도망이라니 흥미로운 지적이군."\n\n"허나 반론하자면, 내가 택한 것이 도망은 아니라네. 일어난 사건을 부정하고 회피하는 것은 너무 병리적인 선택이지 않나."\n\n"문제를 직면하지 않으면, 해결되지 않는다는 것을 나는 인지하고 있다네."\n\n"이것만으로도 평범한 인간들보다 뛰어나다고 볼 수 있겠군."\n\n"무언가 문제가 생겼을 때, 혹은 드물게 감정에 흔들림이 일었을 때… 나는 그것을 논리적으로 해명하려 노력한다네."\n\n"인지한 것을 재구성하고, 감정을 조절하지. 단순히 화만 내는 것은 낭비잖나."\n\n"…하지만 그래. 자네의 말을 듣고 냉철히 성찰한 결과… 인정할 수밖에 없겠군."\n\n"심상 내에서의 이 모든 검열이, 그리 성숙하진 못했음을."\n\n"물론 그렇다고 검열을 풀어줄 생각은 조금도 없다네. 자네의 말 몇마디에 흔들릴 정도로 유약한 자아를 갖진 않았으니."\n\n호엔하임이 하는 말의 대부분은 이해하지 못했지만…\n\n그가 설명하는 모든 것이, 자신을 스스로의 감정에게서 떨어뜨리려는 것만 같다는 생각이 지워지지 않는다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#1].result[#0]
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Wydarzenie [108202] — opcja 3 — opcja wyboru] 네가 보여준 과거에는 이면이 있어.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#2].message
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Wydarzenie [108202] — opcja 3 — podpowiedź efektu] 선택 시, 이번 전투 동안 정신력 관련 패시브 「확증편향」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#2].messageDesc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Wydarzenie [108202] — opcja 3 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"이면이라. 그럴 듯한 지적일세."\n\n"맞는 말이야. 심상, 속마음… 그런 허울 좋은 것에 휘둘리다보면 잊을 수 있는 본질이지."\n\n"사실 기억이라는 건 결과적으로 한정된 시각을 가지고 있다네."\n\n"절대적인 진실만이 있다고 생각하는 마음 깊은 곳, 이 심상 속에서조차… 인간은 거짓을 말할 수 있다는 걸세. 놀랍지 않은가?"\n\n"메타인지 오류, 라고 부른다네. 혹은 무의식적인 편향이라 부를 때도 있지."\n\n"… 자네는 말하고 싶은가 보군. 내가 보여준 장면이, 그저 멋대로 만들어낸 왜곡된 이야기에 불과하다고."\n\n"…그래, 이곳에 직원의 시각은 없다네. 확인할 길도 없지. 그야 당연하지 않은가?"\n\n"그들은 모두 땅에 묻혀, 한마디 말조차 꺼낼 수 없을 테니."\n\n호엔하임의 말을 모두 들은 나는, 베르길리우스나 돈키호테가 내게 해온 말을 조금이나마 이해할 수 있었다.\n\n인간의 얼굴에서 한없이 벗어난, 뒤틀림의 외양임에도…\n\n어쩐지 호엔하임의 표정이 더 없이 쓸쓸해 보인다는 생각이 들었다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108202].options[#2].result[#0]
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [108203]: 108203 (ActionEvents_a1c971)
- plik gry: `ActionEvents_a1c971.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

151. [Wydarzenie [108203] — opis] "꽤 많은 답을 한 것 같네만… 그럼에도 자네의 째깍임에서는 호기심이 달아나질 않는군."\n\n"관리자가 아니라, 연구원으로서의 자질도 꽤 나쁘지 않은 듯 보인다네."\n\n"하지만… 의문에 항상 답을 들을 수는 없지. 이번이 마지막 대답이 될 걸세."\n\n호엔하임의 시선이 느껴진다.\n\n마지막으로 그에게 이야기를 건네보자.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I feel as though I have given you quite a few replies... But there is simply so much curiosity in your ticking noises."\n\n"Perhaps you have some aptitude to be a researcher as well, aside from that of a manager."\n\n"Yet... not all questions can be answered. This will be the last answer I provide you."\n\nI can feel his gaze on me.\n\nLet's ask him the final question.
   PL: “Udzieliłem już chyba wielu odpowiedzi… a mimo to z twojego tykania wciąż nie ulatuje ciekawość.”\n\n“Zdaje się, że nie tylko na Kierownika, ale i na badacza miałbyś całkiem niezłe predyspozycje.”\n\n“Ale… nie na każde pytanie dostaje się odpowiedź. To będzie moja ostatnia.”\n\nCzuję na sobie wzrok Hohenheima.\n\nPorozmawiajmy z nim po raz ostatni.
152. [Wydarzenie [108203] — opcja 1 — opcja wyboru] 사실 잘못이라고 생각하는 거 아냐?
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#0].message
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Wydarzenie [108203] — opcja 1 — podpowiedź efektu] 선택 시, 이번 전투 동안 호흡 관련 패시브 「적응」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#0].messageDesc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Wydarzenie [108203] — opcja 1 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"그 지적이 나온 배경에 대해서는 알 것 같군."\n\n"허나, 아닐세."\n\n"이미 그 문제에 대해서, 많은 고민을 했고 최종적으로 잘못이 아니라 확신한지 꽤 오랜 시간이 지난 참이지."\n\n"미리 말해두자면, 나는 연구자로서 드물게도 확률과 통계를 퍽 싫어한다네."\n\n"그곳에서 비이성적인 뽑기를 제안하는 것도, 야만적인 무력 다툼을 하는 것도 이 호엔하임이라는 존재가 떠올릴 방법이 아니야."\n\n"그래, 떠올릴 수 있는 방법 따윈 없었다네."\n\n"할 수 있는 거라곤 고작 밖에서의 쓸모라는… 생존욕구 앞에서는 무의미한 주장일 뿐이었지."\n\n"하지만… 그들은 객관적인 판단을 내려주었어. 생존하고 싶다는 욕망을 넘어, 미래의 가치를 생각해주었지."\n\n"그러니 잘못이라 생각하지 않는 걸세."\n\n"잘못이어서도… 안된다는 거지."\n\n잘못하지 않았다. 죄가 되지 않는다.\n\n호엔하임은 그렇게 말하면서도, 무언가의 책임을 떨쳐내지 못한 것처럼 보였다.\n\n특히 마지막 말에는… 특유의 말투에서 느껴지던 확신이 유난히 옅어진 것도 같았다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#0].result[#0]
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Wydarzenie [108203] — opcja 2 — opcja wyboru] 무언가로부터 네가 도망치고 있는 것 같아.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#1].message
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Wydarzenie [108203] — opcja 2 — podpowiedź efektu] 선택 시, 이번 전투 동안 보호막 관련 패시브 「방어기제」가 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#1].messageDesc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Wydarzenie [108203] — opcja 2 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"도망이라니 흥미로운 지적이군."\n\n"허나 반론하자면, 내가 택한 것이 도망은 아니라네. 일어난 사건을 부정하고 회피하는 것은 너무 병리적인 선택이지 않나."\n\n"문제를 직면하지 않으면, 해결되지 않는다는 것을 나는 인지하고 있다네."\n\n"이것만으로도 평범한 인간들보다 뛰어나다고 볼 수 있겠군."\n\n"무언가 문제가 생겼을 때, 혹은 드물게 감정에 흔들림이 일었을 때… 나는 그것을 논리적으로 해명하려 노력한다네."\n\n"인지한 것을 재구성하고, 감정을 조절하지. 단순히 화만 내는 것은 낭비잖나."\n\n"…하지만 그래. 자네의 말을 듣고 냉철히 성찰한 결과… 인정할 수밖에 없겠군."\n\n"심상 내에서의 이 모든 검열이, 그리 성숙하진 못했음을."\n\n"물론 그렇다고 검열을 풀어줄 생각은 조금도 없다네. 자네의 말 몇마디에 흔들릴 정도로 유약한 자아를 갖진 않았으니."\n\n호엔하임이 하는 말의 대부분은 이해하지 못했지만…\n\n그가 설명하는 모든 것이, 자신을 스스로의 감정에게서 떨어뜨리려는 것만 같다는 생각이 지워지지 않는다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#1].result[#0]
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Wydarzenie [108203] — opcja 3 — opcja wyboru] 네가 보여준 과거에는 이면이 있어.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#2].message
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Wydarzenie [108203] — opcja 3 — podpowiedź efektu] 선택 시, 이번 전투 동안 정신력 관련 패시브 「확증편향」이 약화됨
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#2].messageDesc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Wydarzenie [108203] — opcja 3 — wariant 1 — rezultat wyboru] 파우스트가 내 말을 호엔하임에게 전달했다.\n\n"이면이라. 그럴 듯한 지적일세."\n\n"맞는 말이야. 심상, 속마음… 그런 허울 좋은 것에 휘둘리다보면 잊을 수 있는 본질이지."\n\n"사실 기억이라는 건 결과적으로 한정된 시각을 가지고 있다네."\n\n"절대적인 진실만이 있다고 생각하는 마음 깊은 곳, 이 심상 속에서조차… 인간은 거짓을 말할 수 있다는 걸세. 놀랍지 않은가?"\n\n"메타인지 오류, 라고 부른다네. 혹은 무의식적인 편향이라 부를 때도 있지."\n\n"… 자네는 말하고 싶은가 보군. 내가 보여준 장면이, 그저 멋대로 만들어낸 왜곡된 이야기에 불과하다고."\n\n"…그래, 이곳에 직원의 시각은 없다네. 확인할 길도 없지. 그야 당연하지 않은가?"\n\n"그들은 모두 땅에 묻혀, 한마디 말조차 꺼낼 수 없을 테니."\n\n호엔하임의 말을 모두 들은 나는, 베르길리우스나 돈키호테가 내게 해온 말을 조금이나마 이해할 수 있었다.\n\n인간의 얼굴에서 한없이 벗어난, 뒤틀림의 외양임에도…\n\n어쩐지 호엔하임의 표정이 더 없이 쓸쓸해 보인다는 생각이 들었다.
   źródło: ActionEvents_a1c971.json :: dataList[id=108203].options[#2].result[#0]
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10901]: Story Dungeon Starting Choice Event (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

161. [Wydarzenie [10901] — nazwa] 스토리 던전 시작용 선택지
   źródło: ActionEvents_exme.json :: dataList[id=10901].name
   limit: do 50 znaków
   EN: Story Dungeon Starting Choice Event
   PL: Wybór na start lochu fabularnego
162. [Wydarzenie [10901] — opis] 안으로 들어서자, 매캐하고 답답한 공기로 가득찬 어두운 동굴이 나타났다.\n\n그 속에는 가느다란 빛이 보이고 있었는데, 그 빛을 따라 앞으로 걸어나가다보니 네 갈래로 나뉘어진 통로가 보였다.\n\n강한 바람이 몰아치는 통로, 피비린내가 흘러나오는 통로, 그저 고요한 통로, 칼날끼리 부딪히는 소리가 나는 통로가 있다.\n\n어느 길로 가는 것이 좋을까?
   źródło: ActionEvents_exme.json :: dataList[id=10901].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We emerged into a dark and muggy cavern, filled with air so stale it almost felt stifling.\n\nUp ahead, a thin ray of light shone through the darkness, seemingly guiding our path. Following the light led us to a four-way fork in the road.\n\nA constant, powerful gust howled through one of the paths. Another was filled with a metallic tang—the smell of blood. Then, there was a path that was entirely silent, and the last one echoed with the harsh noise of sword striking against sword.\n\nWhich path should we choose?
   PL: Gdy weszliśmy do środka, ukazała się ciemna jaskinia pełna gryzącego, dusznego powietrza.\n\nW głębi widać było wąską smugę światła, a gdy poszliśmy za nią, zobaczyliśmy korytarz rozwidlający się na cztery odnogi.\n\nKorytarz, przez który hula silny wiatr, korytarz, z którego bije woń krwi, korytarz po prostu cichy i korytarz, z którego dobiega szczęk ostrzy.\n\nKtórą drogą najlepiej pójść?
163. [Wydarzenie [10901] — opcja 1 — opcja wyboru] 강한 바람이 몰아치는 통로로 간다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#0].message
   limit: do 120 znaków
   EN: The wind-howling path.
   PL: Iść korytarzem, przez który hula silny wiatr.
164. [Wydarzenie [10901] — opcja 1 — podpowiedź efektu] 선택 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Poise E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Oddech)
165. [Wydarzenie [10901] — opcja 1 — wariant 1 — rezultat wyboru] "생각보다… 세차네요…!"\n\n바람은 앞으로 나아갈수록 더욱 세차게 휘몰아쳐서, 마지막엔 수감자들이 눈을 질끈 감고 팔로 얼굴을 가리며 나아가야만 했다.\n\n그러다 어느 순간… 뚝, 끊기듯이 바람이 그쳤고.\n\n바람이 걷히며 드러난, 돌로 쌓인 단상 위에는 검붉은 밧줄 같은 것이 아무렇게나 놓여 있었다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#0].result[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "W-wow, the wind's... pretty... strong in here...!"\n\nThe wind only got more turbulent the deeper we progressed; by the time we were nearing the end of the passage, the Sinners could barely keep their eyes open and had to cover them with their arms.\n\nThen, all of a sudden... tranquility arrived, the wind settling as though it hadn't been blasting us in the face just a moment ago.\n\nThe dust the wind kicked up dissipated, and revealed a scarlet rope haphazardly thrown atop a pedestal made of stacked stones.
   PL: “Wieje… mocniej, niż myślałem…!”\n\nIm dalej szliśmy, tym gwałtowniej szalał wiatr, aż w końcu Grzesznicy musieli iść z mocno zaciśniętymi oczami, zasłaniając twarze ramionami.\n\nAż w pewnej chwili… wiatr ustał, jakby ktoś go uciął.\n\nNa kamiennym postumencie, który odsłonił się, gdy wiatr przycichł, leżało niedbale rzucone coś jakby ciemnoczerwony sznur.
166. [Wydarzenie [10901] — opcja 2 — opcja wyboru] 피비린내가 흘러나오는 통로로 간다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#1].message
   limit: do 120 znaków
   EN: The path that smells of blood.
   PL: Iść korytarzem, z którego bije woń krwi.
167. [Wydarzenie [10901] — opcja 2 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Bleed E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Krwawienie)
168. [Wydarzenie [10901] — opcja 2 — wariant 1 — rezultat wyboru] "제법… 피냄새가 짙군…"\n"야, 정신 똑바로 차려. 안될 것 같으면 그 혈액팩 하나 더 먹고."\n"…이런 것 따위에 흔들리지는 않는다네."\n\n비릿한 피비린내가 공간을 가득 메워 점점 현기증까지 느껴질 때 즈음, 공기는 언제 그랬냐는 듯 갑작스레 청명해졌다.\n\n문득 정신을 차려보니, 눈 앞에는 단상 하나가 있었다.\n\n돌로 쌓인 단상 위에는 정갈해 보이는 브리프 케이스 하나가 놓여 있었다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#1].result[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The scent of blood... saturates the very air..."\n"Oi, lass! Pull yourself together, yeah? Don't wait too long to take another one of them blood packs if you need it."\n"... 'Tis hardly enough to shake my resolve."\n\nBut as we progressed through the passage, the scent of blood only got more oppressive, and we were starting to stumble from the sheer thickness of it... Until all of a sudden, the air cleared to a fresh crispness.\n\nAs we were getting our bearings, I noticed a pedestal of stone stacked before us.\n\nOn top of it lay a neat briefcase that seemed to have been well-cared for.
   PL: “Woń krwi… zaiste gęsta…”\n“Ej, weź się w garść. Jak nie dajesz rady, łyknij jeszcze jedną torebkę krwi.”\n“…Takie byle co mną nie zachwieje.”\n\nGdy mdląca woń krwi wypełniła całą przestrzeń i zaczęło nam się już kręcić w głowach, powietrze nagle zrobiło się czyste, jakby nigdy nic.\n\nGdy oprzytomniałem, miałem przed oczami postument.\n\nNa kamiennym postumencie leżała schludna aktówka.
169. [Wydarzenie [10901] — opcja 3 — opcja wyboru] 고요한 통로로 간다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#2].message
   limit: do 120 znaków
   EN: The silent path.
   PL: Iść cichym korytarzem.
170. [Wydarzenie [10901] — opcja 3 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Keywordless E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (uniwersalny)
171. [Wydarzenie [10901] — opcja 3 — wariant 1 — rezultat wyboru] 소름끼칠 정도로 고요한 통로라, 모두들 잔뜩 긴장한 채로 조금씩 통로를 걸어나갔다.\n\n수감자들의 발소리만 공허하게 울려퍼진다고 생각하던 순간, 눈 앞에 갑자기 단상 하나가 나타났다.\n\n돌로 쌓인 그 단상 위에는 익숙하게 보아왔던 흡입용 캔이 놓여있었다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#2].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The passage was quiet, but that only intensified the uncanny dread pervading its silence.\n\nNervous, the Sinners progressed through the passage accompanied by the absolute lack of sound save for the deep echoes of their own footsteps... until we reached what appeared to be a pedestal made of stacked stones.\n\nOn top of the pedestal was something we'd become familiar with at this point—a can made for inhaling.
   PL: Korytarz był tak cichy, że aż ciarki przechodziły, więc wszyscy, mocno spięci, posuwali się powoli naprzód.\n\nWłaśnie gdy pomyślałem, że rozbrzmiewają tu pusto tylko kroki Grzeszników, przed nami nagle ukazał się postument.\n\nNa tym kamiennym postumencie stała dobrze nam znana puszka do inhalacji.
172. [Wydarzenie [10901] — opcja 4 — opcja wyboru] 칼날끼리 부딪히는 소리가 나는 통로로 간다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#3].message
   limit: do 120 znaków
   EN: The path loud with the sound of clashing swords.
   PL: Iść korytarzem, z którego dobiega szczęk ostrzy.
173. [Wydarzenie [10901] — opcja 4 — podpowiedź efektu] 선택 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#3].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)
174. [Wydarzenie [10901] — opcja 4 — wariant 1 — rezultat wyboru] "저 앞엔 대체 몇 명이 싸우고 있는 거지…?"\n"관리자님, 전투에 휘말릴 수도 있으니 주의를 하며 나아가야 할 것 같습니다."\n\n수감자들이 긴장하는 것이 당연할 만큼, 통로의 끝에선 칼날끼리 서슬퍼렇게 부딪히는 소리가 울려퍼지고 있었다.\n\n점점 그 부딪히는 횟수가 많아지고 있다고 느끼던 찰나, 뚝하고 끊기듯 소리가 멎었고.\n\n어느새 눈 앞에는 돌로 쌓인 단상이 놓여져 있었다.\n\n그 위엔, 칼자루 아래를 장식하는 용도로 보이는 붉은 장신구 같은 것이 있었다.
   źródło: ActionEvents_exme.json :: dataList[id=10901].options[#3].result[#0]
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Just how many people are fighting up there...?"\n"We must proceed with caution, Executive Manager. There may be a battle underway."\n\nThe Sinners all looked disconcerted at the strident noise of metal against metal; it was an unmistakable sound of battle.\n\nWe stood ready in troubled silence as the sounds of war only grew louder and louder... until they came to a sudden, silent stop.\n\nA pedestal made of stacked stones appeared before us, though none of us knew how long it had been there.\n\nAtop it was a red accessory, the kind one would hang at the bottom of the hilt.
   PL: “Ilu ludzi tam się, u licha, bije…?”\n“Kierowniku, możemy zostać wciągnięci w walkę, więc trzeba chyba iść naprzód z ostrożnością.”\n\nNic dziwnego, że Grzesznicy byli spięci: z końca korytarza dobiegał złowrogi szczęk ścierających się ostrzy.\n\nGdy wydało mi się, że uderzeń jest coraz więcej, dźwięk urwał się nagle, jakby ktoś go uciął.\n\nNie wiadomo kiedy przed nami pojawił się kamienny postument.\n\nLeżało na nim coś jakby czerwona ozdoba, chyba do zawieszania u dołu rękojeści.

## Wydarzenie interaktywne [10902]: Bamboo-hatted Kim's Past 1 (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

175. [Wydarzenie [10902] — nazwa] 김삿갓의 과거 1
   źródło: ActionEvents_exme.json :: dataList[id=10902].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 1
   PL: Przeszłość Kima w Kapeluszu 1
176. [Wydarzenie [10902] — opis] "저, 실례 좀 하겠는데…"\n\nS사의 골목을 돌아보던 도중, 한 청년이 혹시 도와줄 수 있는지 어렵사리 말을 붙였다.\n\n이야기를 들어보니, 그는 자신에게 입신양명의 뜻이 있어 S사의 공채인 과거시험을 보았고, 좋은 성적을 거두게 되었다고 했다.\n\n하지만 본래라면 좋은 성적으로 급제한 자에겐 집으로 돌아갈 여비와 안내자를 붙여준다고 들었는데, 무언가 잘못 되었는지 자신에게 아무 마중도 나오지 않아 길을 잃어 여기까지 흘러 걸어내려왔다고 했다.\n\n혹시나 근처의 길을 알려줄 수 있는 지 묻는데, 어떻게 해야 할까?
   źródło: ActionEvents_exme.json :: dataList[id=10902].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Um, excuse me..."\n\nAs we were slowly looking around the streets of S Corp., a youth, after fidgeting and hesitating for a moment, walked up to us and asked for help.\n\nThe youth explained that, wishing to better his own status, he took the Royal Examination—akin to a public employment policy in S Corp.—and was able to attain a high grade for himself.\n\nAnd that was where his problems began; as far as he knew, people who passed the exam with flying colors like himself had their travel expenses paid for the homeward trip and were to be granted a guide. But there must've been a misunderstanding or something, because when he left the exam grounds, no one was there to escort him.\n\nConfused by the unexpected turn of events, he wandered away from the exam grounds in search of his escort, lost his bearings, and found himself in these alleys.\n\nHe's asking if we could help him with directions... What should we do?
   PL: “Przepraszam, czy mogę…”\n\nGdy rozglądaliśmy się po zaułkach S Corp., pewien młodzieniec z trudem zebrał się na odwagę i zapytał, czy moglibyśmy mu pomóc.\n\nZ jego opowieści wynikało, że pragnąc zrobić karierę i okryć się sławą, przystąpił do egzaminu urzędniczego, czyli publicznego naboru S Corp., i uzyskał dobry wynik.\n\nSłyszał jednak, że ci, którzy zdadzą z dobrym wynikiem, dostają pieniądze na drogę do domu i przewodnika, ale chyba coś poszło nie tak, bo nikt po niego nie wyszedł, więc zabłądził i tak dotarł aż tutaj.\n\nPyta, czy możemy wskazać mu drogę w okolicy. Co robić?
177. [Wydarzenie [10902] — opcja 1 — opcja wyboru] 안타깝게도 우리도 초행이라서 도와줄 방법이 없다.
   źródło: ActionEvents_exme.json :: dataList[id=10902].options[#0].message
   limit: do 120 znaków
   EN: "Sorry, we've never been here before, either."
   PL: Niestety, my też jesteśmy tu pierwszy raz i nie możemy pomóc.
178. [Wydarzenie [10902] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_exme.json :: dataList[id=10902].options[#0].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Wydarzenie [10902] — opcja 1 — wariant 1 — rezultat wyboru] "아, 귀하들도 초행인가?"\n\n그럼 어쩔 수 없겠다며, 그 청년은 입맛을 쩝 다시곤 어디론가로 사라졌다.\n\n"…허어."\n\n그 자가 떠나가자, 뒷편에서 모른척 뒷짐을 지고 있던 김삿갓이 나직하게 한숨을 내쉬었다.\n\n"우두, 뭐라 할 말이 있으신겁니까?"\n"아니, 저거…나 라서."\n\n…갑작스러운 발언에 잠시동안 수감자들이 소란스러워 졌다.\n\n"아직 천지 무서운 줄 모르고 지 잘난 맛에 떠돌아 다닐 때지."\n"마침 과거 주제가 역적이었겠다, 신나서 그런 놈이 다시 나타나지 않게 할 방법을 적어놨다가…"\n"집에 도착해서야 알게 되겠지. 그 역적이란게 자기 윗대의 선조를 가리키는 거란 걸."\n\n"허, 허면… 우두께서 과거에 급제하고서도 관직에 나서지 않으신 것이…"\n\n"할래야 할 수가 있었겠니, 앵두야. 왜 저 천치에게 안내자가 붙지 않았을 것 같냐."\n"나 말곤 다른 사람들은 사정을 전부 알았거든. 자기 선조를 팔아먹고 급제한 후레자식이라고 소문이 파다해졌지."\n\n김삿갓은 아무렇지도 않다는 듯, 농짓거리라도 하듯이 말을 뱉곤, 우리보다 앞서서 길을 걸어 나갔다.\n\n"뭐, 그렇지 않았더라도 내 스스로가 부끄러워 붓을 꺾었지마는."\n\n…살짝 떨리는 손을 얼른 뒷짐을 지고 가리면서.
   źródło: ActionEvents_exme.json :: dataList[id=10902].options[#0].result[#0]
   limit: do 1960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, you too are unfamiliar with these streets?"\n\nThe youth wandered off, clicking his tongue in disappointment.\n\n"... Hmmh."\n\nAs soon as the youth disappeared from our sight, Bamboo-hatted Kim, who had slinked away to the back of the group, suddenly let out a deep sigh.\n\n"Have you aught to say, Mentor?"\n"Uh, that's... me. I am that youth."\n\n... The sudden reveal threw the Sinners for a brief loop.\n\n"Back then, I was a conceited fool who proudly smelled his own farts, not knowing how ridiculous he appeared."\n"The exam was to compose an essay on a certain someone who has committed treason against S Corp. Full of foolish confidence as always, I wrote them a long paper humiliating the treasonous wretch so that no such embarrassment could ever stain our history again..."\n"... and only upon arriving home did I realize who he was. Who would've known that the 'treasonous wretch' I had excoriated savagely in the exam was none other than my own ancestor?"\n\n"T-then the reason you did not seek out a seat of an official, even after passing the test, was..."\n\n"How could I dare, Aeng-du? Why do you think no escort volunteered to guide my foolish past self?"\n"Because every soul in S Corp. but myself already knew what I had done, who I was—a bastard who betrayed his own ancestor's name to pass an exam."\n\nKim muttered placidly as though he was sharing a mildly funny joke, then walked ahead of us...\n\n"But they needn't have shamed me into breaking my brush, for I had already done that myself."\n\n... while quickly hiding his shaking hand beneath the other.
   PL: “Ach, waszmościowie też są tu pierwszy raz?”\n\nSkoro tak, trudno, rzekł młodzieniec, cmoknął z niezadowoleniem i gdzieś zniknął.\n\n“…Hmm.”\n\nGdy odszedł, Kim w Kapeluszu, który do tej pory stał z tyłu z rękami założonymi za plecami, jakby nic go to nie obchodziło, cicho westchnął.\n\n“Czy Przywódca chce coś powiedzieć?”\n“Nie, to… to byłem ja.”\n\n…Na tę niespodziewaną uwagę Grzesznicy na chwilę podnieśli wrzawę.\n\n“Z czasów, kiedy jeszcze nie bałem się ani nieba, ani ziemi i włóczyłem się zachwycony samym sobą.”\n“Akurat tematem egzaminu był zdrajca, więc w uniesieniu rozpisałem się, jak sprawić, żeby taki łotr nigdy więcej się nie pojawił…”\n“A dopiero w domu się dowie, że ten zdrajca to jego własny przodek.”\n\n“T-to znaczy… że Przywódca, choć zdał egzamin, nie objął urzędu, bo…”\n\n“A choćbym chciał, to czy mógłbym, Aeng-du? Jak myślisz, czemu temu durniowi nikt nie dał przewodnika?”\n“Wszyscy oprócz mnie znali całą sprawę. Po świecie poszła plotka, że jestem sukinsynem, który sprzedał własnego przodka, żeby zdać egzamin.”\n\nKim w Kapeluszu wyrzucił to z siebie, jakby nic go to nie obchodziło, jakby żartował, i ruszył przodem.\n\n“Zresztą nawet gdyby nie to, i tak sam złamałbym pędzel ze wstydu.”\n\n…szybko chowając za plecami lekko drżące dłonie.
180. [Wydarzenie [10902] — opcja 2 — opcja wyboru] 일행에게 혹시 도울 방법이 있는지 물어보겠다.
   źródło: ActionEvents_exme.json :: dataList[id=10902].options[#1].message
   limit: do 120 znaków
   EN: "Let me ask my group if they can help."
   PL: Zapytam towarzyszy, czy mogą jakoś pomóc.
181. [Wydarzenie [10902] — opcja 2 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=10902].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Pride Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha): otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [10903]: Bamboo-hatted Kim's Past 2 (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

182. [Wydarzenie [10903] — nazwa] 김삿갓의 과거 2
   źródło: ActionEvents_exme.json :: dataList[id=10903].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 2
   PL: Przeszłość Kima w Kapeluszu 2
183. [Wydarzenie [10903] — opis] 품에 칼을 품은 자가 길가에서 아무렇게나 앉아 하늘을 멍하니 바라보고 있다.\n\n"…아."\n\n우리를 눈치챘는지, 그는 우리의 행색을 쓰윽 둘러보다가, 다시 그 자리에 퍼질러 앉았다.\n\n"지나들 가쇼. 귀하들에게 위협을 가할 생각은 없어."\n\n조금 다르긴 하지만, 어디선가 들어본 듯한 목소리라는 생각이 드는데…\n\n"구름 흘러가는거 본다고 답이 나오진 않을 걸."\n\n그 때, 갑작스레 김삿갓이 불쑥 말을 던졌다.\n…아, 그럼 저 사람이…\n\n"…귀하는 날 아나?"\n"꼭 알아야만 훈수를 두나? 바둑판 근처를 지나가다보면 으레 두는 거지."\n\n그 자는 짐짓 놀란듯 눈을 동그랗게 뜨다가, 이내 무언가를 말하기 시작했다.\n\n"적어도 귀하가 나보단 고단수인 것 같으니 말 좀 여쭙지."\n"내 뒤를 돌아보니 두었던 수가 더럽고 부끄러워 흙바닥에서 칼밥이나 먹고 사려하는데."\n"청렴하고 정의로우신 분이 나를 주워 칼로 쓰려 하시는데, 그 분 손도 더럽힐까 걱정이거든."\n"어째, 귀하는 이 수를 두겠나? 아니면…"
   źródło: ActionEvents_exme.json :: dataList[id=10903].desc
   limit: do 1740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Navigating our way through the streets of S Corp., we come across a young man hugging a blade, his gaze wandering blankly toward the sky.\n\n"... Ah."\n\nHe seemed to have caught us staring—he turned his head toward us, gave us a once-over, then slumped back where he sat.\n\n"Pass on by, folks. I have no intent of bringing you harm."\n\nHis voice was familiar... but I couldn't quite place my finger on it.\n\n"Search not for a revelation in the clouds drifting by, for they hold no answers."\n\nKim blurted out of the blue as we were about to walk past the sword-hugging man.\nOh, then that man must be...\n\n"... Do you know me?"\n"Must I know you to impart some unsolicited advice? A meddler in me simply cannot help himself when walking past a disadvantageous game of baduk."\n\nThe man widened his eyes in brief surprise, then began in a contemplative voice.\n\n"You are a player of greater <i>dan</i> than I—that I can tell; so if you will, permit me to solicit some advice."\n"Shamed I am of my past plays, for they were dishonorable and deserving of ridicule; thus I had begun to wonder if I would be of better use should I become a blade for hire..."\n"Then, a man of incorruptible integrity, a just soul, sought me out and asked me that I serve as his blade. Yet, I worry that my filth may befoul his hands, too."\n"What say you? Would you say that I take this opportunity and make this play? Or..."
   PL: Przy drodze siedzi niedbale ktoś z mieczem przy piersi i bezmyślnie patrzy w niebo.\n\n“…Ach.”\n\nChyba nas zauważył, bo zmierzył nas wzrokiem od stóp do głów, po czym znów rozwalił się na swoim miejscu.\n\n“Idźcie swoją drogą. Nie zamierzam waszmościom grozić.”\n\nTen głos jest trochę inny, ale wydaje mi się, że gdzieś już go słyszałem…\n\n“Od patrzenia, jak płyną chmury, odpowiedź się nie znajdzie.”\n\nWtedy Kim w Kapeluszu nagle się wtrącił.\n…Ach, to znaczy, że ten człowiek to…\n\n“…Waść mnie znasz?”\n“A trzeba kogoś znać, żeby mu podpowiadać? Jak się przechodzi obok czyjejś partii go, zawsze się coś podpowie.”\n\nUdał zaskoczenie i szeroko otworzył oczy, po czym zaczął mówić.\n\n“Skoro waść gra chyba lepiej ode mnie, pozwól, że zapytam.”\n“Gdy oglądam się za siebie, ruchy, które wykonałem, są brudne i haniebne, więc chciałem już tylko żyć z miecza, w błocie.”\n“A teraz pewien prawy i sprawiedliwy człowiek chce mnie przygarnąć i użyć jako swojego miecza, tylko boję się, że przeze mnie i jego ręce się ubrudzą.”\n“Jak sądzisz, waść wykonałbyś ten ruch? Czy może…”
184. [Wydarzenie [10903] — opcja 1 — opcja wyboru] 김삿갓에게 대답을 맡긴다.
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#0].message
   limit: do 120 znaków
   EN: Let Bamboo-hatted Kim answer.
   PL: Pozwolić odpowiedzieć Kimowi w Kapeluszu.
185. [Wydarzenie [10903] — opcja 1 — podpowiedź efektu] 선택 시, 참격 E.G.O 기프트 획득
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)
186. [Wydarzenie [10903] — opcja 1 — wariant 1 — rezultat wyboru] "수가 부끄러워도 어떻겠나."\n\n"어차피 물러줄 사람도 그 바둑판 위에는 없는 것 같은데, 별수가 있겠어? 둬야지."\n\n"그리 갔다가 결국엔 죄다 뜯겨서 크게 집을 잃으면 어쩌려고?"\n\n"그러면 돌을 던져야지."\n"끝까지 갔는데도 그 모양이면 방법이 있나. 일단 끝까지나 가기나 해봐."\n"어차피 흐름따라 수를 둘 뿐이잖아?"\n\n"……."\n"이제 마주쳤을 뿐인데, 어째 뼛속까지 전부 들여다보신 듯 하군."\n"이건 훈수값이요."\n\n청년… 아니, 과거의 김삿갓은 뭔가를 깨달은 모양인지 지팡이 같은 무언가를 우리에게 쥐어주곤 어딘가로 뛰어갔다.\n\n"…이미 잘못 둔 수, 이어가서 달라질 것은 없지만."\n김삿갓의 그런 중얼거림이 슬쩍 들린 것만도 같았다.
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#0].result[#0]
   limit: do 1220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Shamed you may be of your past plays, yet what of it?"\n\n"What choice have you got but to continue placing the stones, when the game shall avail you no mercy of reverting a move?"\n\n"What if continuing this play leads me to lose all of my territories?"\n\n"Then resign the game."\n"You've given it all to the end, and if it is indeed a bitter one, then what can you do? The least you can do is play it until the game is called."\n"You're playing by following the flow anyhow, aren't you?"\n\n"......."\n"Though we have but just met, it seems as though your gaze penetrates deep into my bones, stranger."\n"Take this as a token of my thanks for your 'meddling.'"\n\nA lightbulb seemed to have gone off in his head; light flashed in the eyes of the man, or Bamboo-hatted Kim of the past, and he jumped to his feet and sped off, but not before handing us something.\n\n"... Not that you'll be able to do anything to change the course of this losing game."\nI think I heard Kim whisper.
   PL: “Choćby ruch był haniebny, cóż z tego?”\n\n“I tak nie widzę przy tej planszy nikogo, kto pozwoliłby ci cofnąć ruch, więc co ci zostaje? Graj dalej.”\n\n“A jeśli tak zagram, a w końcu wszystko mi wybiją i stracę całe terytorium?”\n\n“To wtedy poddasz partię.”\n“Skoro dojdziesz do końca, a dalej będzie tak źle, to nic się nie poradzi. Najpierw dograj do końca.”\n“I tak przecież grasz, idąc z biegiem partii, nie?”\n\n“…”\n“Dopiero co się spotkaliśmy, a jakby waść przejrzał mnie do szpiku kości.”\n“To za podpowiedź.”\n\nMłodzieniec… nie, dawny Kim w Kapeluszu chyba coś zrozumiał, bo wcisnął nam do rąk coś jakby laskę i gdzieś pobiegł.\n\n“…Choć ciągnięcie źle zagranej partii niczego nie zmieni.”\nZdawało mi się, że słyszę ciche mamrotanie Kima w Kapeluszu.
187. [Wydarzenie [10903] — opcja 2 — opcja wyboru] 수감자에게 대답을 맡긴다.
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#1].message
   limit: do 120 znaków
   EN: Let a Sinner answer instead.
   PL: Pozwolić odpowiedzieć Grzesznikowi.
188. [Wydarzenie [10903] — opcja 2 — podpowiedź efektu] 나태 · 오만 유리 판정 진행 시, 선택한 인격 체력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Pride Advantage check to heal the selected Identity.
   PL: Test z ułatwieniem (Lenistwo · Pycha): wybrana Tożsamość odzyskuje HP

## Wydarzenie interaktywne [10904]: Bamboo-hatted Kim's Past 3 (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

189. [Wydarzenie [10904] — nazwa] 김삿갓의 과거 3
   źródło: ActionEvents_exme.json :: dataList[id=10904].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 3
   PL: Przeszłość Kima w Kapeluszu 3
190. [Wydarzenie [10904] — opis] 어두컴컴한 감옥 안에 누군가 얼이 빠진 채로 앉아있다.\n\n"허…"\n\n김삿갓의 허탈한 호흡이 채 흐트러지기도 전에…\n\n"누구냐!"\n\n날카로운 목소리가 그 공간을 파고들었다. 아무래도 감옥을 지키는 자들에게 들킨 것 같다.\n\n어떻게 해야 할까?
   źródło: ActionEvents_exme.json :: dataList[id=10904].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I catch a glimpse of a figure, staring off into the darkness of the unlit prison.\n\n"Hah..."\n\nBamboo-hatted Kim lets out a sigh, but before he even fully exhales...\n\n"Who goes there?!"\n\nA sharp cry cuts through the stagnant air. Someone here must've noticed us.\n\nWhat should we do?
   PL: W mrocznym więzieniu ktoś siedzi z nieobecnym spojrzeniem.\n\n“Ech…”\n\nZanim zdążył się rozwiać bezradny oddech Kima w Kapeluszu…\n\n“Kto tam?!”\n\nPrzestrzeń przeszył ostry głos. Chyba nakryli nas strażnicy więzienia.\n\nCo robić?
191. [Wydarzenie [10904] — opcja 1 — opcja wyboru] 이곳을 지키는 자라고 한다.
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#0].message
   limit: do 120 znaków
   EN: Claim that we are the prison's guards, keeping our eyes on the prisoner.
   PL: Powiedzieć, że pilnujemy tego miejsca.
192. [Wydarzenie [10904] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#0].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Wydarzenie [10904] — opcja 1 — wariant 1 — rezultat wyboru] "씨알이 먹히는 소리를 해야할 것 아냐!"\n\n뻔뻔하게 옥을 지키는 자라고 말하는 것은 역시 먹히진 않은 것 같다…\n\n불같이 화를 내며 검을 뽑아드는 자를 피해, 쫓기듯이 다른 구역으로 이동했다.
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#0].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "At least put a little effort into your lies, huh?!"\n\nClearly, pretending to be prison guards the way we are was a lie too easily disproven...\n\nWe took to our heels as the woman, red with anger, came after us with her sword unsheathed.
   PL: “Moglibyście chociaż łgać wiarygodniej!”\n\nBezczelne twierdzenie, że pilnujemy więzienia, jednak nie chwyciło…\n\nUciekając przed tą, która w gniewie dobyła miecza, jak zwierzyna przed pościgiem przenieśliśmy się w inną część.
194. [Wydarzenie [10904] — opcja 2 — opcja wyboru] 무기를 꺼내어 경계한다.
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#1].message
   limit: do 120 znaków
   EN: Unsheathe our weapons and stand ready for battle.
   PL: Dobyć broni i mieć się na baczności.
195. [Wydarzenie [10904] — opcja 2 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 참격 E.G.O 기프트 획득
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain a Slash E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (Cięcie)
196. [Wydarzenie [10904] — opcja 2 — wariant 1 — rezultat wyboru] "…옥졸이 아니군."\n\n의외로 무기를 꺼내든 우리를 뜯어보던 목소리의 주인은, 개의치 않는다는듯… 그러나 적의도 없다는 듯 터벅터벅 걸어왔다.\n\n그러곤 오히려, 감옥 안에 든 누군가에게 말을 걸었다.\n\n"귀하가 설명해봐. 이들은 누구고, 또 무슨 일이 있었는지를…"\n\n그 자가 열심히 감옥에 있는 자에게 말을 걸지만, 그 안에서 돌아오는 대답은 없다.\n\n"…하. 시체마냥 기운이 빠져가지곤."\n\n가벼운 한숨을 내쉰 그 자는, 이번엔 우리에게 다시 말을 걸었다.
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#1].result[#0]
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... You're not the prison guards."\n\nThe woman who called us stood there for a moment, nonchalantly trying to gauge us even as we stood with our weapons drawn. Then, she walked toward us in a gait that could not be called aggressive.\n\nBut instead of chatting with us, she called upon the figure sitting inside the prison.\n\n"Would you care to explain? Who are they? And... what happened?"\n\nThe one-sided exchange continued for a while as she tried various lines of questioning to chat up the figure inside the cell, but it was to no avail.\n\n"... Hah. Might as well be talking to a corpse long dead."\n\nShe let out an exasperated sigh before turning to us.
   PL: “…To nie strażnicy.”\n\nWłaścicielka głosu, która przyglądała się nam, gdy wbrew oczekiwaniom dobyliśmy broni, podeszła ciężkim krokiem, jakby się tym nie przejmowała… ale też bez wrogości.\n\nA potem zamiast do nas zwróciła się do kogoś w celi.\n\n“Niechże waść wyjaśni. Kim oni są i co się stało…”\n\nUsilnie próbowała coś z niego wydobyć, ale z celi nie padła żadna odpowiedź.\n\n“…Ha. Siły z niego uszły jak z trupa.”\n\nWestchnęła lekko i tym razem znów zwróciła się do nas.

## Wydarzenie interaktywne [1090401]: Bamboo-hatted Kim's Past 3 (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

197. [Wydarzenie [1090401] — nazwa] 김삿갓의 과거 3
   źródło: ActionEvents_exme.json :: dataList[id=1090401].name
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Wydarzenie [1090401] — opis] "귀하들도 저 녀석을 보러 온 자들 아닌가? 뜻을 함께 도모하는 자들인가?"
   źródło: ActionEvents_exme.json :: dataList[id=1090401].desc
   limit: do 120 znaków
   EN: "Are you not here to visit him as well? Might you be those who share his purpose?"
   PL: “Czyż i waszmościowie nie przyszli zobaczyć się z tamtym? Czy dzielicie z nim cel?”
199. [Wydarzenie [1090401] — opcja 1 — opcja wyboru] 아니라고 한다.
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#0].message
   limit: do 120 znaków
   EN: Say that you're not.
   PL: Zaprzeczyć.
200. [Wydarzenie [1090401] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#0].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Wydarzenie [1090401] — opcja 1 — wariant 1 — rezultat wyboru] "…뭐?"\n"그렇다는 건… 조정의 옥에 잡것들이 들었다고 간주해도 된다는 것인가?"\n\n무어라 변명할 새도 주지 않고 우리를 향해 달려드는 자를 피해서, 우리는 황급히 다른 곳으로 도망칠 수밖에 없었다.
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... You're not?"\n"Then might I... consider you naught but spies who have infiltrated the prison of the Royal Court?"\n\nWe took to our heels as the woman, without giving us even a second to explain ourselves, charged at us with her weapon drawn.
   PL: “…Co?”\n“Czy to znaczy… że mogę uznać, iż do więzienia dworu zakradły się szumowiny?”\n\nNie dając nam czasu na żadne wyjaśnienia, rzuciła się na nas, a my w pośpiechu musieliśmy uciekać gdzie indziej.
202. [Wydarzenie [1090401] — opcja 2 — opcja wyboru] 맞다고 하며, 자초지종을 설명한다.
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#1].message
   limit: do 120 znaków
   EN: Say that you are, and explain the situation.
   PL: Potwierdzić i wyjaśnić całą sprawę od początku.
203. [Wydarzenie [1090401] — opcja 2 — podpowiedź efektu] 색욕 · 오만 유리 판정 진행 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Pride Advantage check to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha): otrzymujesz E.G.O Gift (Cięcie)

## Wydarzenie interaktywne [10905]: Bamboo-hatted Kim's Past 4 (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

204. [Wydarzenie [10905] — nazwa] 김삿갓의 과거 4
   źródło: ActionEvents_exme.json :: dataList[id=10905].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 4
   PL: Przeszłość Kima w Kapeluszu 4
205. [Wydarzenie [10905] — opis] 사람이 많은 저잣거리에서 칼을 허리에 차고 자루를 매어든 누군가가 달려오더니 급하게 건초더미로 숨는다.\n\n잠시 뒤, 그 자가 뛰어온 길 쪽으로 추노꾼들이 횃불을 든 채 떼를 지어 달려왔다.\n\n"나라의 재물을 탐한 이가 이곳으로 도망쳤다. 누구 목도한 이 없는가!"\n\n지나는 행인마다 붙잡고 그렇게 물어보는데, 다들 건초 속으로 숨어든 자를 보았음에도 아무 말을 하지 않는다.\n\n일부러 숨겨주는 것일까?\n\n이윽고 추노꾼들은 우리에게까지 다가 왔다.\n\n어떻게 할까?
   źródło: ActionEvents_exme.json :: dataList[id=10905].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someone carrying a sword on his belt and a sack on his shoulder leaped into a haystack near us.\n\nA few moments later, a small squad of Ch'unokkuns, torches in hand, rushed in from the same direction the man had come from.\n\n"We saw a criminal who has coveted the Kingdom's properties flee in this direction. Speak up if you have seen the wretch!"\n\nThe Ch'unokkuns began walking up to the civilians and questioning them about the criminal's whereabouts. Despite all having seen the man jump into the haystack, all of them shake their heads and refuse to give up the criminal.\n\nAre they hiding him for some reason?\n\nSoon, the Ch'unokkuns, having made their way through the crowd, approached us as well.\n\nWhat should we do?
   PL: Przez zatłoczone targowisko przybiega ktoś z mieczem u pasa i workiem na plecach i w pośpiechu chowa się w kopie siana.\n\nChwilę później drogą, którą przybiegł, nadciąga gromada łowców zbiegów z pochodniami.\n\n“Uciekł tędy ktoś, kto połakomił się na majątek państwa. Czy nikt go nie widział?!”\n\nZaczepiają tak każdego przechodnia, ale choć wszyscy widzieli, jak tamten chował się w sianie, nikt nic nie mówi.\n\nCzyżby celowo go ukrywali?\n\nW końcu łowcy zbiegów podchodzą i do nas.\n\nCo zrobić?
206. [Wydarzenie [10905] — opcja 1 — opcja wyboru] 모른다고 말하며 건초더미 쪽으로 눈길을 준다.
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#0].message
   limit: do 120 znaków
   EN: Say that you don't know, then slowly turn toward the haystack.
   PL: Powiedzieć, że nic nie wiemy, i zerknąć w stronę kopy siana.
207. [Wydarzenie [10905] — opcja 1 — podpowiedź efektu] 선택 시, 모든 인격 정신력 감소
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#0].messageDesc
   limit: do 120 znaków
   EN: All Identities lose SP
   PL: Po wyborze Poczytalność wszystkich Tożsamości spada
208. [Wydarzenie [10905] — opcja 1 — wariant 1 — rezultat wyboru] "흐음…"\n\n추노꾼들이 건초 더미 바로 앞까지 다가오자, 갑자기 그 안에서 숨어있던 자가 퍼석, 하고 튀어나오더니 순식간에 다른 곳으로 도망쳤다.\n\n"저, 저놈이다!"\n\n추노꾼들은 잠시 황당해 하다가, 곧 정신을 차리고 그쪽을 향해 달려갔다.\n\n…주변 행인들의 시선이 어째선지 따갑기만 하다.
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#0].result[#0]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hmmmmm..."\n\nAs the Ch'unokkuns began to surround the haystack, the man who had been hiding in there suddenly burst out and bolted away in the opposite direction.\n\n"T-that's him!"\n\nThe Ch'unokkuns briefly froze in stunned silence, then began rushing toward where the man had fled.\n\n... Something about the way the civilians were glaring at us made it clear they didn't like that.
   PL: “Hmm…”\n\nGdy łowcy zbiegów podeszli tuż pod kopę siana, ukryty w niej człowiek nagle z szelestem wyskoczył i w mgnieniu oka uciekł gdzie indziej.\n\n“T-to on!”\n\nŁowcy zbiegów przez chwilę stali osłupiali, ale zaraz się otrząsnęli i rzucili się w tamtą stronę.\n\n…Spojrzenia okolicznych przechodniów jakoś nieprzyjemnie kłują.
209. [Wydarzenie [10905] — opcja 2 — opcja wyboru] 전혀 다른 곳을 가리키며 그쪽으로 갔다고 말한다.
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#1].message
   limit: do 120 znaków
   EN: Point them to the wrong direction.
   PL: Wskazać zupełnie inny kierunek i powiedzieć, że uciekł tam.
210. [Wydarzenie [10905] — opcja 2 — podpowiedź efektu] 오만 · 질투 유리 판정 진행 시, 모든 인격 체력과 정신력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Pride & Envy Advantage check to heal HP and SP for all Identities.
   PL: Test z ułatwieniem (Pycha · Zazdrość): wszystkie Tożsamości odzyskują HP i Poczytalność

## Wydarzenie interaktywne [10906]: Blade Lineage (ActionEvents_exme)
- plik gry: `ActionEvents_exme.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

211. [Wydarzenie [10906] — nazwa] 검계
   źródło: ActionEvents_exme.json :: dataList[id=10906].name
   limit: do 40 znaków
   EN: Blade Lineage
   PL: Ród Ostrza
212. [Wydarzenie [10906] — opis] 허리춤에 검을 차고 있는 사내가 늙은 여인의 짐을 우악스럽게 빼앗으려고 한다.\n\n실랑이의 내용을 자세히 들어보니… 그 여인은 검을 차고 있는 자의 어머니인 듯 하다.\n\n아들을 꾸짖으려는 모양이지만, 그는 들으려 하지도 않고 그저 사납게 힘만 쓰고 있다.\n\n"저러다 어르신이 쓰러지시겠소…!"\n\n이 일에 개입하는 것이 좋을까?
   źródło: ActionEvents_exme.json :: dataList[id=10906].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A man with a sword hanging from his belt was wrestling an old woman, trying to take the bags she was carrying.\n\nIt soon became clear from their arguments that the old woman was the man's mother.\n\nThough it seemed that the old woman was trying to reprimand her son, he responded by manhandling her and refused to let go of her bags.\n\n"Should we do naught and watch, that man will surely injure the old woman...!"\n\nShould we get involved?
   PL: Mężczyzna z mieczem u pasa brutalnie próbuje wyrwać starej kobiecie tobołek.\n\nZ odgłosów szarpaniny wynika… że ta kobieta to chyba matka tego z mieczem.\n\nPróbuje zbesztać syna, ale on nawet nie słucha, tylko z całej siły szarpie.\n\n“Jeśli tak dalej pójdzie, czcigodna niewiasta upadnie…!”\n\nCzy powinniśmy się wtrącić?
213. [Wydarzenie [10906] — opcja 1 — opcja wyboru] 검을 차고 있는 자를 위협하여 쫓아낸다.
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#0].message
   limit: do 120 znaków
   EN: Threaten the sword-carrying man and get him to leave.
   PL: Zastraszyć tego z mieczem i przegnać go.
214. [Wydarzenie [10906] — opcja 1 — podpowiedź efektu] 분노 · 오만 유리 판정 진행 시, 모든 인격 체력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Pride Advantage check to heal HP for all Identities.
   PL: Test z ułatwieniem (Gniew · Pycha): wszystkie Tożsamości odzyskują HP
215. [Wydarzenie [10906] — opcja 2 — opcja wyboru] 검을 차고 있는 자를 기습하고 노모에게서 떼어낸다.
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#1].message
   limit: do 120 znaków
   EN: Attack the sword-carrying man and get him off his mother.
   PL: Zaskoczyć tego z mieczem i odciągnąć go od starej matki.
216. [Wydarzenie [10906] — opcja 2 — podpowiedź efektu] 선택 시, 모든 인격 정신력 감소
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#1].messageDesc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Wydarzenie [10906] — opcja 2 — wariant 1 — rezultat wyboru] 사내는 갑작스러운 습격을 감지하진 못했는지, 그대로 상처를 입었고.\n\n"제, 젠장…!"\n\n뒤도 돌아볼 겨를 없이 부리나케 어둠 속으로 도망쳤다.\n\n여인에게 짐을 돌려주며 이제 괜찮다고 안심시키려고 하자…\n\n"그렇다고 내 아들을 그렇게 베어버리면 어쩌자는 거요?!"\n\n되려 노모에게는 크게 한 소리를 듣고 등짝을 얻어맞았다.\n\n짐을 빼앗으려는 걸 저지하려 가벼운 상처를 냈다고 서둘러 설명해보려 했지만, 이미 상처입은 아들을 눈앞에서 보아서 인지, 더는 우리의 이야기를 들으려 하지 않았다.\n\n등 뒤로 쏟아지는 욕지거리를 애써 무시하며, 가려던 길을 가는 수 밖에 없었다…
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#1].result[#0]
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Preoccupied with wrestling his mother, the man did not see us coming—he allowed a strike to his back.\n\n"Agh, sh-shit...!"\n\nThe man immediately turned tail and disappeared into the dark alleys.\n\nWe approached the old woman with her things, hoping that we could at least give her peace of mind...\n\n"So you <i>cut my son with a weapon?!</i> What is wrong with you people?!"\n\n... but had to take a step back as she began to furiously smack us on our backs.\n\nWe tried to explain to her that the best way to stop him from trying to manhandle her was to scare him straight by giving him a light flesh wound, but it seemed that the old woman was done trying to hear us out.\n\nWe returned to our original journey, trying our best not to let the old woman's curses get to us...
   PL: Mężczyzna chyba nie wyczuł nagłego ataku, bo od razu został ranny.\n\n“C-cholera…!”\n\nNie oglądając się za siebie, co sił w nogach uciekł w ciemność.\n\nGdy oddaliśmy kobiecie tobołek i chcieliśmy ją uspokoić, że już wszystko w porządku…\n\n“A kto wam pozwolił tak ciąć mojego syna?!”\n\nTo stara matka porządnie nas zbeształa, a do tego oberwaliśmy po plecach.\n\nPróbowaliśmy w pośpiechu wyjaśnić, że lekko go zraniliśmy tylko po to, żeby nie zabrał jej tobołka, ale może dlatego, że widziała na własne oczy rannego syna, nie chciała nas już słuchać.\n\nUdając, że nie słyszymy wyzwisk sypiących się za naszymi plecami, nie mieliśmy innego wyjścia, jak tylko ruszyć dalej swoją drogą…

## Wydarzenie interaktywne [971100]: Ardor Blossom Moth Containment Breach (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

218. [Wydarzenie [971100] — nazwa] 홍염나방 탈출
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].name
   limit: do 60 znaków
   EN: Ardor Blossom Moth Containment Breach
   PL: Ucieczka Ćmy Szkarłatnego Płomienia
219. [Wydarzenie [971100] — opis] 격리실의 관리가 느슨해졌던 걸까?\n홍염나방은 발갛게 피어오른 불꽃 무리와 함께 복도 위를 천천히 유영하고 있다.\n\n곧 복도에 탈출을 알리는 방송이 나오고, 연구원들이 허겁지겁 달려왔다.\n\n이들을 도와 제압을 할까? 아니면 그들에게 맡기고 걸음을 재촉할까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Perhaps the containment unit's security management has grown lax.\nThe Ardor Blossom Moth drifts languidly along the corridor, trailing a cluster of bright-red embers and flames in its wake.\n\nBefore long, the facility's announcement system erupts with warnings of a containment breach. Researchers come rushing down the hallway, scrambling to respond.\n\nShould we step in and help the researchers suppress the Abnormality, or leave it to them and be on our way?
   PL: Czyżby nadzór nad izolatkami się rozluźnił?\nĆma Szkarłatnego Płomienia powoli dryfuje nad korytarzem w roju rozkwitłych na czerwono płomieni.\n\nWkrótce z głośników na korytarzu rozległ się komunikat o ucieczce i w pośpiechu nadbiegli badacze.\n\nPomóc im w tłumieniu? Czy zostawić to im i ruszyć dalej?
220. [Wydarzenie [971100] — opcja 1 — opcja wyboru] 제압에 협력한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].options[#0].message
   limit: do 120 znaków
   EN: Step in and help with the suppression.
   PL: Pomóc w tłumieniu.
221. [Wydarzenie [971100] — opcja 1 — podpowiedź efektu] 분노 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew). Sukces: otrzymujesz E.G.O Gift (Oparzenie)
222. [Wydarzenie [971100] — opcja 2 — opcja wyboru] 맡긴다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].options[#1].message
   limit: do 120 znaków
   EN: Leave the suppression to the researchers.
   PL: Zostawić to im.
223. [Wydarzenie [971100] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Wydarzenie [971100] — opcja 2 — wariant 1 — rezultat wyboru] E.G.O 장비를 제대로 장착하고 왔으니 충분히 제압도 가능하겠지.\n\n우선 우리가 가야할 길을 서두르자.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971100].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They're armed to the teeth with E.G.O gears. Suppressing the Abnormality shouldn't pose much of a threat to them.\n\nLet's pick up the pace and be on our way.
   PL: Przyszli w porządnie założonym sprzęcie E.G.O, więc pewnie sami dadzą radę ją stłumić.\n\nNa razie pospieszmy się w swoją drogę.

## Wydarzenie interaktywne [971101]: Faelantern Containment Breach (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

225. [Wydarzenie [971101] — nazwa] 요정초롱 탈출
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].name
   limit: do 50 znaków
   EN: Faelantern Containment Breach
   PL: Ucieczka Wróżkowej Latarni
226. [Wydarzenie [971101] — opis] 어디선가 형광빛 일렁임이 아른거리고 있다.\n\n불현듯 이끌리며, 꼭 그 일렁임을 향해 나아가야만 할 것 같은 기분.\n\n홀린 것처럼 달려드는 연구원들을 보고나니, 이것이 환상체의 유인이라는 걸 어렵사리 깨달을 수 있었다.\n\n저들을 막아서고 함께 제압을 도울까? 아니면 어디에 있을지 모를 함정을 피해 지나갈까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A fluorescent, glowing hue of teal is dancing and rippling somewhere down the hallway.\n\nAn inexplicable impulse to walk toward the light takes hold of us.\n\nYet, seeing the researchers rush toward it as though drawn by an irresistible lure, it becomes clear that this is the doing of an Abnormality.\n\nShould we force the researchers back and help suppress the Abnormality, or should we steer clear of whatever trap may lie ahead and move on?
   PL: Gdzieś migocze falujący, fluorescencyjny blask.\n\nNagle czuję, że coś mnie przyciąga, jakbym koniecznie musiał iść w stronę tego światła.\n\nDopiero gdy zobaczyłem badaczy, którzy biegli tam jak zahipnotyzowani, z trudem zrozumiałem, że to przynęta Anomalii.\n\nZatrzymać ich i pomóc w tłumieniu? Czy obejść pułapkę, która może czaić się nie wiadomo gdzie?
227. [Wydarzenie [971101] — opcja 1 — opcja wyboru] 제압에 협력한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].options[#0].message
   (powtórzenie elementu 220 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Wydarzenie [971101] — opcja 1 — podpowiedź efektu] 탐식 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
229. [Wydarzenie [971101] — opcja 2 — opcja wyboru] 피한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].options[#1].message
   limit: do 120 znaków
   EN: Avoid the trap.
   PL: Ominąć.
230. [Wydarzenie [971101] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Wydarzenie [971101] — opcja 2 — wariant 1 — rezultat wyboru] 빛으로 유인을 하는 것으로 보아, 저 환상체는 요정초롱이라는 환상체일 것이다.\n\n정확한 위치를 파악하지 못한다면, 우리로서도 위험부담이 있는 환상체다.\n\n차라리 이 자리를 피하는 것이 우리의 전력을 보존하는데 도움이 될지도 모른다.\n\n...우리가 가야할 길을 서두르자.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971101].options[#1].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An Abnormality that lures its prey in with light... that can only mean the Faelantern.\n\nWe'd be taking a dangerous gamble ourselves if we attempted to confront it without a clear sense of where it's lurking.\n\nBest pass this place by and keep our fighting strength intact.\n\n... Let's hurry along and keep moving.
   PL: Skoro wabi światłem, to musi być Anomalia zwana Wróżkową Latarnią.\n\nJeśli nie ustalimy, gdzie dokładnie jest, będzie groźna także dla nas.\n\nMoże lepiej omijać to miejsce i oszczędzić siły.\n\n…Pospieszmy się w swoją drogę.

## Wydarzenie interaktywne [971102]: Shock Centipede (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

232. [Wydarzenie [971102] — nazwa] 충격지네
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].name
   limit: do 40 znaków
   EN: Shock Centipede
   PL: Skolopendra Porażająca
233. [Wydarzenie [971102] — opis] 격리실의 유리창 너머로 충격지네가 보인다.\n"아, 마침 충격지네의 제압 직전 불사 현상에 대한 실험이 진행중입니다."\n\n"저희 연구팀에서 진행하는 논문 주제가, 효율 좋은 충전 장비를 추출해 낼 수 있는 근원을 찾는 것이거든요."\n\n"잘 알고 계시죠? 이 환상체에게서 추출되는 E.G.O 기프트의 이름."\n\n...뭐였을까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We can see the Shock Centipede beyond the glass of the containment unit.\n\n"Ah, we're in the middle of studying how the Shock Centipede becomes effectively 'immortal' for a short while right before suppression."\n\n"You see, our team's research paper focuses on discovering potential energy sources that allow for highly efficient charging gears."\n\n"I trust you're all aware of the name of the E.G.O Gift extracted from this Abnormality?"\n\n... What was it again?
   PL: Za szybą izolatki widać Skolopendrę Porażającą.\n“Ach, akurat trwa eksperyment dotyczący zjawiska nieśmiertelności, które pojawia się u Skolopendry Porażającej tuż przed stłumieniem.”\n\n“Tematem artykułu naszego zespołu jest poszukiwanie źródła, z którego da się pozyskać wydajny sprzęt do ładowania.”\n\n“Na pewno ją znacie, prawda? Nazwę E.G.O Gift pozyskiwanego z tej Anomalii.”\n\n…Jak to było?
234. [Wydarzenie [971102] — opcja 1 — opcja wyboru] 제한 풀린 제세동기
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#0].message
   limit: do 120 znaków
   EN: Uncapped Defibrilator
   PL: Defibrylator bez Ograniczników
235. [Wydarzenie [971102] — opcja 1 — podpowiedź efektu] 정답 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select the right answer to gain a Charge E.G.O Gift
   PL: Za poprawną odpowiedź otrzymujesz E.G.O Gift (Ładunek)
236. [Wydarzenie [971102] — opcja 1 — wariant 1 — rezultat wyboru] "맞습니다! 일시적인 과충전도 안전하게 보존되고, 출력도 손실이 거의 없죠! 정말 신비하죠..."\n\n즐거운듯 빠른 속도로 말하던 연구원은 뒤에 있던 캐비닛에서 무언가를 꺼냈다.\n\n"마침 이번에 새로운 방식으로 추출값을 바꿔서요. 특이한 형태의 E.G.O 기프트가 추출되었답니다."\n\n"한 번 써보시겠어요? 괜찮으시면 사용감에 대한 후기도..."
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#0].result[#0]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Correct! On top of safely containing temporary overcharges, there's barely any loss in the output as well! It is indeed a most remarkable phenomenon..."\n\nThe researcher chattered away happily before pulling something out from the cabinet behind.\n\n"We recently implemented a new mechanism for calibrating Extractions—it produced quite an unusual form of E.G.O Gift."\n\n"Maybe you'd be willing to try it out? Oh, we'd also appreciate any feedback on its performance..."
   PL: “Zgadza się! Nawet chwilowe przeładowanie zostaje bezpiecznie zachowane, a moc prawie nic nie traci! Prawda, że niezwykłe…”\n\nBadacz, trajkocząc z wyraźną radością, wyjął coś z szafki za plecami.\n\n“Akurat ostatnio zmieniliśmy parametry ekstrakcji w nowy sposób. Wyszedł E.G.O Gift o nietypowej formie.”\n\n“Może wypróbujecie? Jeśli to nie kłopot, chętnie posłuchamy też, jak się go używa…”
237. [Wydarzenie [971102] — opcja 2 — opcja wyboru] 근무용 비상 배터리
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#1].message
   limit: do 120 znaków
   EN: Nonstandard-duty Battery
   PL: Służbowa Bateria Awaryjna
238. [Wydarzenie [971102] — opcja 2 — podpowiedź efektu] 정답 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#1].messageDesc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Wydarzenie [971102] — opcja 2 — wariant 1 — rezultat wyboru] "……."\n\n"상당히 자주 사용하셔서 기억하고 있을거라고 생각했는데요."\n\n"조금 더 관찰하시는 편이 좋겠네요."\n\n연구원은 실망했다는 듯 한숨을 푹 쉬고 우리를 떠나갔다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971102].options[#1].result[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "......."\n\n"Thought you'd remember it. I mean, you've been making use of it quite often..."\n\n"You probably need more observation sessions."\n\nWith a drawn-out, disappointed sigh, the researcher walked away from us.
   PL: “…”\n\n“Myślałem, że korzystacie z niej tak często, że będziecie pamiętać.”\n\n“Chyba przydałoby się wam trochę więcej obserwacji.”\n\nBadacz westchnął ciężko, jakby się rozczarował, i odszedł.

## Wydarzenie interaktywne [971103]: Post-choice Development (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

240. [Wydarzenie [971103] — nazwa] 글귀 선택지 이후
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].name
   limit: do 40 znaków
   EN: Post-choice Development
   PL: Po wyborze przy napisach
241. [Wydarzenie [971103] — opis] "여기엔... 출입 금지라고 쓴건가?"\n\n난잡하게 벽에 새겨진 글귀를 지나쳐 왔더니, 이번엔 다른 문을 발견했다.\n\n문은 무언가 무거운 것으로 크게 들이 받은 듯, 이리저리 구겨져 있었다.\n\n"이만하면... 힘으로 어떻게 될 거 같은데?"\n\n"아니, 아직 전원이 들어와 있소. 가능하면 올바른 방법으로 여는 것이 후환이 없지 않겠는가."\n\n구겨진 문의 옆에는 카드를 인식할 수 있는 패드가 붙어있는 것 같다.\n\n어떻게 할까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Let's see what it says... 'Entry Forbidden'...?"\n\nWe'd just passed the wall inscribed with messy, frantic letters when another door came into view.\n\nThe door was riddled with dents, as though something massive had repeatedly slammed into it with brutal force.\n\n"At this point... think we could just force it open?"\n\n"Nay, the current yet courses through it. It would be more prudent to open it by the rightful means and keep from inviting the consequences of crude handling."\n\nA card reader panel is attached beside the battered door.\n\nWhat should we do?
   PL: “Tu jest… napisane ‘Wstęp wzbroniony’?”\n\nMinęliśmy ścianę z chaotycznie wyrytymi napisami, a teraz trafiliśmy na kolejne drzwi.\n\nByły powyginane na wszystkie strony, jakby coś ciężkiego z impetem w nie uderzyło.\n\n“W takim stanie… chyba damy radę siłą?”\n\n“Nie, wciąż płynie przez nie prąd. Jeśli się da, lepiej otworzyć je jak należy, by nie ściągnąć na siebie przykrych następstw.”\n\nObok powyginanych drzwi chyba wisi czytnik kart.\n\nCo robimy?
242. [Wydarzenie [971103] — opcja 1 — opcja wyboru] 작전 승인 카드로 문을 연다.\n<size=75%><color=#a16a3b>E.G.O 기프트「작전 승인 카드」보유 시 선택 가능</color></size>
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#0].message
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Open the door with the Operation Authorization Card.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Operation Authorization Card"</color></size>
   PL: Otworzyć drzwi Kartą Zatwierdzenia Operacji.\n<size=75%><color=#a16a3b>Dostępne, gdy masz E.G.O Gift “Karta Zatwierdzenia Operacji”</color></size>
243. [Wydarzenie [971103] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#0].messageDesc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Wydarzenie [971103] — opcja 1 — wariant 1 — rezultat wyboru] 문이 구겨져서 다소 시끄러운 소음이 들리긴 했지만, 결과적으로 문은 열렸다.\n그리고 그 안에는, 말라붙은 핏자국과 처절한 전투의 흔적들이 흩뿌려져 있었다.\n\n"...이건 사원증인 것 같소."\n\n수감자가 가져다 준 작은 플라스틱 카드를 들여다 봤다.\n\n도저히 지워지지 않을 정도로 두껍게 핏자국이 말라붙어 있어, 얼굴도 이름도 알아볼 수가 없었다.\n\n...우선 가지고 있는 편이 좋겠지.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#0].result[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The metallic screech of forcing the mangled door open grated on our ears, but eventually, the effort paid off.\n\nWhat greeted us was the sight of a room caked in blood, littered with bits and traces of a desperate struggle.\n\n"... This seems to be an employee ID card."\n\nI took a closer look at the small plastic card the Sinner had picked up.\n\nThe blood had dried over the card in such thick layers that I couldn't make out the face and the name written on it.\n\n... Perhaps it'd be best to hold onto it for now.
   PL: Drzwi były powyginane, więc otwierały się z dość głośnym zgrzytem, ale w końcu ustąpiły.\nW środku wszędzie widniały zaschnięte plamy krwi i ślady rozpaczliwej walki.\n\n“…Zda się, że to identyfikator pracowniczy.”\n\nPrzyjrzałem się małej plastikowej karcie, którą przyniósł mi Grzesznik.\n\nKrew zaschła na niej tak grubą warstwą, że nie dało się jej zetrzeć; nie sposób było rozpoznać ani twarzy, ani nazwiska.\n\n…Na razie lepiej ją zatrzymać.
245. [Wydarzenie [971103] — opcja 2 — opcja wyboru] 억지로 문을 연다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#1].message
   limit: do 120 znaków
   EN: Force the door open.
   PL: Wyważyć drzwi.
246. [Wydarzenie [971103] — opcja 2 — podpowiedź efektu] 분노 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#1].messageDesc
   limit: do 120 znaków
   EN: Wrath & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
247. [Wydarzenie [971103] — opcja 3 — opcja wyboru] 지나친다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#2].message
   limit: do 120 znaków
   EN: Walk away.
   PL: Przejść obok.
248. [Wydarzenie [971103] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#2].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Wydarzenie [971103] — opcja 3 — wariant 1 — rezultat wyboru] 들어오지 말라고 적혀있는 곳에 강제로 들어가려 했던 흔적.\n\n사람이 들어서기엔 어려운 작은 틈이지만, 작은 개나 새 정도의 동물이라면 충분히 들어갔을 수도 있을 공간이다.\n\n심지어 그것이 환상체라면...\n\n안쪽은 상상하기 싫은 공간이 되어있을 확률이 높다.\n\n지금은 지나치는 것이, 피해를 줄일 방법일 것이다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=971103].options[#2].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are signs of someone—or <i>something</i>—forcing their way into the place that explicitly warned "Entry Forbidden."\n\nThe gap is far too small for a person to crawl through, but a small dog or a bird could have easily slipped in.\n\nAnd if whatever went in through that gap is an Abnormality...\n\nThen what awaits within is likely not a sight we'd wish to see or even picture in our minds.\n\nMoving on should be the safest choice for now.
   PL: Ślady czyjejś próby wdarcia się siłą tam, gdzie napisano, żeby nie wchodzić.\n\nSzczelina jest za mała, by przecisnął się przez nią człowiek, ale zwierzę wielkości małego psa czy ptaka spokojnie by się zmieściło.\n\nA jeśli to była Anomalia…\n\nW środku najpewniej jest coś, czego wolę sobie nie wyobrażać.\n\nNajlepszym sposobem, by ograniczyć straty, będzie teraz przejść obok.

## Wydarzenie interaktywne [10711]: Ardor Blossom Moth Containment Breach (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

250. [Wydarzenie [10711] — nazwa] 홍염나방 탈출
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].name
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Wydarzenie [10711] — opis] 격리실의 관리가 느슨해졌던 걸까?\n홍염나방은 발갛게 피어오른 불꽃 무리와 함께 복도 위를 천천히 유영하고 있다.\n\n곧 복도에 탈출을 알리는 방송이 나오고, 연구원들이 허겁지겁 달려왔다.\n\n이들을 도와 제압을 할까? 아니면 그들에게 맡기고 걸음을 재촉할까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].desc
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Wydarzenie [10711] — opcja 1 — opcja wyboru] 제압에 협력한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#0].message
   (powtórzenie elementu 220 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Wydarzenie [10711] — opcja 1 — podpowiedź efektu] 분노 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#0].messageDesc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Wydarzenie [10711] — opcja 2 — opcja wyboru] 맡긴다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#1].message
   (powtórzenie elementu 222 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Wydarzenie [10711] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Wydarzenie [10711] — opcja 2 — wariant 1 — rezultat wyboru] E.G.O 장비를 제대로 장착하고 왔으니 충분히 제압도 가능하겠지.\n\n우선 우리가 가야할 길을 서두르자.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#1].result[#0]
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10712]: Faelantern Containment Breach (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

257. [Wydarzenie [10712] — nazwa] 요정초롱 탈출
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Wydarzenie [10712] — opis] 어디선가 형광빛 일렁임이 아른거리고 있다.\n\n불현듯 이끌리며, 꼭 그 일렁임을 향해 나아가야만 할 것 같은 기분.\n\n홀린 것처럼 달려드는 연구원들을 보고나니, 이것이 환상체의 유인이라는 걸 어렵사리 깨달을 수 있었다.\n\n저들을 막아서고 함께 제압을 도울까? 아니면 어디에 있을지 모를 함정을 피해 지나갈까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Wydarzenie [10712] — opcja 1 — opcja wyboru] 제압에 협력한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#0].message
   (powtórzenie elementu 220 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Wydarzenie [10712] — opcja 1 — podpowiedź efektu] 탐식 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#0].messageDesc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Wydarzenie [10712] — opcja 2 — opcja wyboru] 피한다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#1].message
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Wydarzenie [10712] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Wydarzenie [10712] — opcja 2 — wariant 1 — rezultat wyboru] 빛으로 유인을 하는 것으로 보아, 저 환상체는 요정초롱이라는 환상체일 것이다.\n\n정확한 위치를 파악하지 못한다면, 우리로서도 위험부담이 있는 환상체다.\n\n차라리 이 자리를 피하는 것이 우리의 전력을 보존하는데 도움이 될지도 모른다.\n\n...우리가 가야할 길을 서두르자.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#1].result[#0]
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10713]: Shock Centipede (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

264. [Wydarzenie [10713] — nazwa] 충격지네
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].name
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Wydarzenie [10713] — opis] 격리실의 유리창 너머로 충격지네가 보인다.\n"아, 마침 충격지네의 제압 직전 불사 현상에 대한 실험이 진행중입니다."\n\n"저희 연구팀에서 진행하는 논문 주제가, 효율 좋은 충전 장비를 추출해 낼 수 있는 근원을 찾는 것이거든요."\n\n"잘 알고 계시죠? 이 환상체에게서 추출되는 E.G.O 기프트의 이름."\n\n...뭐였을까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Wydarzenie [10713] — opcja 1 — opcja wyboru] 제한 풀린 제세동기
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#0].message
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Wydarzenie [10713] — opcja 1 — podpowiedź efektu] 정답 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#0].messageDesc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Wydarzenie [10713] — opcja 1 — wariant 1 — rezultat wyboru] "맞습니다! 일시적인 과충전도 안전하게 보존되고, 출력도 손실이 거의 없죠! 정말 신비하죠..."\n\n즐거운듯 빠른 속도로 말하던 연구원은 뒤에 있던 캐비닛에서 무언가를 꺼냈다.\n\n"마침 이번에 새로운 방식으로 추출값을 바꿔서요. 특이한 형태의 E.G.O 기프트가 추출되었답니다."\n\n"한 번 써보시겠어요? 괜찮으시면 사용감에 대한 후기도..."
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#0].result[#0]
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Wydarzenie [10713] — opcja 2 — opcja wyboru] 근무용 비상 배터리
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#1].message
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Wydarzenie [10713] — opcja 2 — podpowiedź efektu] 정답 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#1].messageDesc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Wydarzenie [10713] — opcja 2 — wariant 1 — rezultat wyboru] "……."\n\n"상당히 자주 사용하셔서 기억하고 있을거라고 생각했는데요."\n\n"조금 더 관찰하시는 편이 좋겠네요."\n\n연구원은 실망했다는 듯 한숨을 푹 쉬고 우리를 떠나갔다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#1].result[#0]
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10714]: Post-choice Development (ActionEvents_lcbcheckup-re)
- plik gry: `ActionEvents_lcbcheckup-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

272. [Wydarzenie [10714] — nazwa] 글귀 선택지 이후
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].name
   (powtórzenie elementu 240 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Wydarzenie [10714] — opis] "여기엔... 출입 금지라고 쓴건가?"\n\n난잡하게 벽에 새겨진 글귀를 지나쳐 왔더니, 이번엔 다른 문을 발견했다.\n\n문은 무언가 무거운 것으로 크게 들이 받은 듯, 이리저리 구겨져 있었다.\n\n"이만하면... 힘으로 어떻게 될 거 같은데?"\n\n"아니, 아직 전원이 들어와 있소. 가능하면 올바른 방법으로 여는 것이 후환이 없지 않겠는가."\n\n구겨진 문의 옆에는 카드를 인식할 수 있는 패드가 붙어있는 것 같다.\n\n어떻게 할까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Wydarzenie [10714] — opcja 1 — opcja wyboru] 작전 승인 카드로 문을 연다.\n<size=75%><color=#a16a3b>E.G.O 기프트「작전 승인 카드」보유 시 선택 가능</color></size>
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#0].message
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Wydarzenie [10714] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#0].messageDesc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Wydarzenie [10714] — opcja 1 — wariant 1 — rezultat wyboru] 문이 구겨져서 다소 시끄러운 소음이 들리긴 했지만, 결과적으로 문은 열렸다.\n그리고 그 안에는, 말라붙은 핏자국과 처절한 전투의 흔적들이 흩뿌려져 있었다.\n\n"...이건 사원증인 것 같소."\n\n수감자가 가져다 준 작은 플라스틱 카드를 들여다 봤다.\n\n도저히 지워지지 않을 정도로 두껍게 핏자국이 말라붙어 있어, 얼굴도 이름도 알아볼 수가 없었다.\n\n...우선 가지고 있는 편이 좋겠지.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#0].result[#0]
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Wydarzenie [10714] — opcja 2 — opcja wyboru] 억지로 문을 연다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#1].message
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Wydarzenie [10714] — opcja 2 — podpowiedź efektu] 분노 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#1].messageDesc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Wydarzenie [10714] — opcja 3 — opcja wyboru] 지나친다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#2].message
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Wydarzenie [10714] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#2].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Wydarzenie [10714] — opcja 3 — wariant 1 — rezultat wyboru] 들어오지 말라고 적혀있는 곳에 강제로 들어가려 했던 흔적.\n\n사람이 들어서기엔 어려운 작은 틈이지만, 작은 개나 새 정도의 동물이라면 충분히 들어갔을 수도 있을 공간이다.\n\n심지어 그것이 환상체라면...\n\n안쪽은 상상하기 싫은 공간이 되어있을 확률이 높다.\n\n지금은 지나치는 것이, 피해를 줄일 방법일 것이다.
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#2].result[#0]
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971042]: 971042 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

282. [Wydarzenie [971042] — opis] 심상 던전의 시작점.\n\nE.G.O 장비를 받을 수 있는 정비소 형태의 방에 들어왔다.\n\n'적성 검사 결과, 동화율 100% 미만인 경우 하나의 E.G.O만을 가져가시오.'\n\n살벌한 경고판과 함께 스피커에서 위험을 경고하는 녹음된 말을 끊임없이 되풀이 하고 있다.\n\nE.G.O라는 말에 수감자들이 다 같이 살펴보았지만, 그곳에 있는 건… E.G.O 기프트다.\n\n"뭐야. 에고가 아니라, 그 선물인가 뭔가하는 거잖아?"\n\n"아무래도, E.G.O를 기프트의 형태로 투영하는 것 같네요."\n\n"음. 다 가져갈 순 없는 건가요?"\n\n"이곳은 심상 던전. 일반적인 거울 던전과 달리, 이 심상의 법칙을 따르는 편이 좋을 테죠."\n\n어떻게 할까?
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].desc
   limit: do 1050 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We're at the starting point of the Dungeon of the Fathoms.\n\nWe found ourselves in a room that appears to be a workshop of E.G.O gears.\n\n'If you have scored below 100% synchronization rate in the aptitude test, take only a single E.G.O from here.'\n\nAn ominous warning sign greets us all, and the same words repeat ceaselessly from the speaker.\n\nThe Sinners all go to take a look, enticed by the sign telling us that we can pick up E.G.O gears here... but what we find there are E.G.O Gifts.\n\n"Wha? These ain't E.G.O gears. These are... them gifts or something, right?"\n\n"It appears that E.G.O are manifest here in the shape of E.G.O Gifts."\n\n"Hm. Can't we just take them all?"\n\n"This is a Dungeon of the Fathoms. As it differs from the usual Mirror Dungeons, it is highly advisable that its rules are followed.\n\nWhat should we do?
   PL: Punkt startowy lochu wyobrażeń.\n\nWeszliśmy do pomieszczenia przypominającego warsztat, w którym można dostać ekwipunek E.G.O.\n\n‘Jeśli w teście predyspozycji stopień synchronizacji wyniósł poniżej 100%, zabierz tylko jedno E.G.O.’\n\nObok groźnej tablicy ostrzegawczej z głośnika bez końca płynie nagrane ostrzeżenie przed niebezpieczeństwem.\n\nNa słowo “E.G.O” wszyscy Grzesznicy podeszli się przyjrzeć, ale leżą tam… E.G.O Gift.\n\n“Co jest? To nie E.G.O, tylko te prezenty czy coś?”\n\n“Najwyraźniej E.G.O przybiera tu postać E.G.O Gift.”\n\n“Hm. Nie możemy zabrać wszystkich?”\n\n“To loch wyobrażeń. W odróżnieniu od zwykłych Lochów Lustra lepiej przestrzegać praw tego wyobrażenia.”\n\nCo robimy?
283. [Wydarzenie [971042] — opcja 1 — opcja wyboru] 이글거리는 장갑을 가져간다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#0].message
   limit: do 120 znaków
   EN: Take the flaming gauntlet.
   PL: Zabrać rozżarzoną rękawicę.
284. [Wydarzenie [971042] — opcja 1 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Burn E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Oparzenie)
285. [Wydarzenie [971042] — opcja 1 — wariant 1 — rezultat wyboru] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n점화 장갑이라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#0].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Combustion Gloves' E.G.O Gift.
   PL: Czy to nie tego E.G.O Gift najbardziej teraz potrzebujemy?\n\nWzięliśmy E.G.O Gift o nazwie Rękawica Zapłonowa.
286. [Wydarzenie [971042] — opcja 2 — opcja wyboru] 뾰족한 장식이 달린 전투화를 가져간다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#1].message
   limit: do 120 znaków
   EN: Take the combat boots with spiky bits on them.
   PL: Zabrać buty bojowe z kolczastymi ozdobami.
287. [Wydarzenie [971042] — opcja 2 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Rupture E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Rozerwanie)
288. [Wydarzenie [971042] — opcja 2 — wariant 1 — rezultat wyboru] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n가시 전투화라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#1].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Spiked Combat Boots' E.G.O Gift.
   PL: Czy to nie tego E.G.O Gift najbardziej teraz potrzebujemy?\n\nWzięliśmy E.G.O Gift o nazwie Kolczaste Buty Bojowe.
289. [Wydarzenie [971042] — opcja 3 — opcja wyboru] 청소용 스프레이를 가져간다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#2].message
   limit: do 120 znaków
   EN: Take the cleaning solution spray.
   PL: Zabrać spray czyszczący.
290. [Wydarzenie [971042] — opcja 3 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#2].messageDesc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Wydarzenie [971042] — opcja 3 — wariant 1 — rezultat wyboru] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n환상 사냥이라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#2].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Illusory Hunt' E.G.O Gift.
   PL: Czy to nie tego E.G.O Gift najbardziej teraz potrzebujemy?\n\nWzięliśmy E.G.O Gift o nazwie Iluzoryczne Łowy.

## Wydarzenie interaktywne [971043]: 971043 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

292. [Wydarzenie [971043] — opis] 열정적으로 자료를 살펴보는 연구원들이 잔뜩 모인 장소.\n\n감정과 불꽃이라는 주제로 연구원들이 토의를 진행하고 있다.\n\n"일반적인 불꽃은 환상체에게 큰 피해를 줄 수 없어. 그런데 이건 왜…"\n\n"분노의 감정이 강해질수록, 그 열기는 미지의 존재인 환상체와 뒤틀림에 닿는 것일지도 모르겠군."\n\n그것을 흥미롭게 듣고 있어서일까, 연구원 중 한 명이 눈을 빛내며 우리에게 다가온다.\n\n"자네가 그 실험에 동의해준 표본인가?"\n\n"맞다면, 이걸 장착해보게."\n\n점화 플러그 같기도, 검사기 같기도 한 것을 연구원이 내밀었다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We came across a group of researchers passionately poring over various documents.\n\nThey're having a debate about two subjects: emotions and flame.\n\n"Regular flames don't seem to hurt the Abnormalities very much. So why does this work, I wonder...?"\n\n"Perhaps a greater degree of wrathful emotions opens up the room for the fire's heat to touch Abnormalities and Distortions, both entities of the unknown."\n\nThey must've noticed us listening in to their conversation intently—one of them approaches us with a glint in their eyes.\n\n"Are you the 'sample' who's agreed to this experiment?"\n\n"If so, try this on."\n\nIn the researcher's hands was what looked like an ignition plug... or a testing machine of sorts.
   PL: Miejsce, gdzie zebrało się mnóstwo badaczy żarliwie przeglądających materiały.\n\nToczą dyskusję na temat emocji i ognia.\n\n“Zwykły ogień nie wyrządza Anomaliom większych szkód. To czemu ten…”\n\n“Może im silniejszy gniew, tym bardziej jego żar sięga nieznanych bytów, czyli Anomalii i Zniekształceń.”\n\nMoże dlatego, że przysłuchiwaliśmy się z zaciekawieniem, jeden z badaczy podchodzi do nas z błyskiem w oku.\n\n“To ty jesteś tą próbką, która zgodziła się na eksperyment?”\n\n“Jeśli tak, załóż to.”\n\nBadacz podał nam coś, co przypominało świecę zapłonową, a może jakiś tester.
293. [Wydarzenie [971043] — opcja 1 — opcja wyboru] 다른 사람과 착각한 것 같다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].options[#0].message
   limit: do 120 znaków
   EN: You have the wrong person.
   PL: Chyba nas z kimś pomylono.
294. [Wydarzenie [971043] — opcja 1 — wariant 1 — rezultat wyboru] "뭐야, 아니라고?"\n\n"그럼 여긴 왜 들어와 있는 거지? 방해하지 말고 썩 나가게!"\n\n쫓겨났다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].options[#0].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Wha? You're not the sample?"\n\n"Then what the hell are you doing in here? Get out, now!"\n\nWe were kicked out.
   PL: “Co, to nie wy?”\n\n“To czemu tu weszliście? Nie przeszkadzajcie i wynocha!”\n\nWyrzucono nas.
295. [Wydarzenie [971043] — opcja 2 — opcja wyboru] 우리가 그 표본이다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].options[#1].message
   limit: do 120 znaków
   EN: We're the 'samples'.
   PL: To my jesteśmy próbkami.
296. [Wydarzenie [971043] — opcja 2 — podpowiedź efektu] 분노 · 색욕 유리 판정 진행 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Lust Advantage check to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza): otrzymujesz E.G.O Gift (Oparzenie)

## Wydarzenie interaktywne [971044]: 971044 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

297. [Wydarzenie [971044] — opis] 정신없이 바쁜 실험실에서 연구원들이 바삐 움직이고 있다.\n\n무언가 탈출이라도 한 걸까.\n\n무슨 일인가 싶어 멀뚱히 서 있는 사이 누군가 수감자들 앞으로 다가왔다.\n\n"거기 막지 말고 비켜!"\n\n"아, 아니다. 당신들이 먹어보면 되겠네."\n\n"빨리 먹어봐. 임상 시험 결과 제출까지 이제 몇 분 안 남았다고!"
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Several researchers are moving about busily in a hectic-looking laboratory.\n\nDid something escape, or something?\n\nAs we stood there gawking at the mess, someone walked up to the Sinners.\n\n"Get outta my way!"\n\n"A-actually, you know what? Perfect timing."\n\n"Eat this. C'mon, we don't have much time 'till the clinical trial report deadline!"
   PL: W gorączkowo zabieganym laboratorium badacze uwijają się jak w ukropie.\n\nCzyżby coś uciekło?\n\nGdy staliśmy bezradnie, zastanawiając się, co się dzieje, ktoś podszedł do Grzeszników.\n\n“Nie tarasujcie przejścia, z drogi!”\n\n“A, nie, czekajcie. Wy możecie spróbować.”\n\n“Szybko, jedzcie. Do oddania wyników badania klinicznego zostało już tylko parę minut!”
298. [Wydarzenie [971044] — opcja 1 — opcja wyboru] 먹어본다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].options[#0].message
   limit: do 120 znaków
   EN: Eat it.
   PL: Skosztować.
299. [Wydarzenie [971044] — opcja 1 — podpowiedź efektu] 탐식 · 우울 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Gloom Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
300. [Wydarzenie [971044] — opcja 2 — opcja wyboru] 무엇인지도 모르고 먹을 순 없다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].options[#1].message
   limit: do 120 znaków
   EN: We're not eating that. We don't even know what that is.
   PL: Nie możemy jeść czegoś, nie wiedząc, co to jest.
301. [Wydarzenie [971044] — opcja 2 — wariant 1 — rezultat wyboru] "그럼 비켜!"\n\n연구원에게 밀려났다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Well, then get the hell outta my way!"\n\nThe researcher pushed us aside.
   PL: “To z drogi!”\n\nBadacz nas odepchnął.

## Wydarzenie interaktywne [971045]: 971045 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

302. [Wydarzenie [971045] — opis] 격리실 내부로 홍염나방이 보인다.\n\n그것의 주변에는 붉은 불꽃이 분진처럼 흩뿌려져있다.\n\n날개는 불현듯 꺼졌다가도, 금새 다시 타오르고…\n\n끊임없이 주변에 닿는 모든 것에 불을 붙이려 든다.\n\n"홍염나방은 멋진 환상체죠. 관찰은 끝나셨나요?"\n\n"여기서 저희는 홍염나방에 대한 많은 정보를 얻었답니다."\n\n"물론 아직 모르는 것도 많지만요."\n\n"그러고 보니, 홍염나방에게서 얻을 수 있는 E.G.O 기프트의 이름을 알고 계신가요?"
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We see the Ardor Blossom Moth within the containment unit.\n\nSmall, crimson particles of flame surround it like an aura.\n\nThe flaming wings die out one moment, only to roar vigorously in the next.\n\nAn incessant attempt to set fire to everything around it.\n\n"What a beautiful specimen, this Ardor Blossom Moth. Have you finished your observations?"\n\n"We've been learning a lot about the Abnormality recently."\n\n"There's still a lot of unknowns, but still."\n\n"Speaking of which, here's a pop quiz. What E.G.O Gift can you get from the Ardor Blossom Moth?"
   PL: W izolatce widać Ćmę Płomiennego Kwiatu.\n\nWokół niej, niczym pył, rozsypane są czerwone iskry.\n\nSkrzydła nagle gasną, by zaraz znów zapłonąć…\n\nBez ustanku próbuje podpalić wszystko, czego dotknie.\n\n“Ćma Płomiennego Kwiatu to wspaniała Anomalia. Skończyli państwo obserwację?”\n\n“Dowiedzieliśmy się tu o niej bardzo wiele.”\n\n“Choć oczywiście wielu rzeczy wciąż nie wiemy.”\n\n“Skoro już o tym mowa, czy znają państwo nazwę E.G.O Gift, który można otrzymać od Ćmy Płomiennego Kwiatu?”
303. [Wydarzenie [971045] — opcja 1 — opcja wyboru] 물밑꽃
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#0].message
   limit: do 120 znaków
   EN: Subaquatic Blossom
   PL: Podwodny Kwiat
304. [Wydarzenie [971045] — opcja 1 — podpowiedź efektu] 정답 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select the right answer to gain a Burn E.G.O Gift
   PL: Za poprawną odpowiedź otrzymujesz E.G.O Gift (Oparzenie)
305. [Wydarzenie [971045] — opcja 1 — wariant 1 — rezultat wyboru] "……."\n\n"조금 더 관찰하시는 편이 좋겠네요."\n\n연구원은 우리를 외면하며 지나쳤다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "……."\n\n"Pay more attention next time."\n\nThe researcher brushed past us.
   PL: “…”\n\n“Chyba powinni państwo jeszcze trochę poobserwować.”\n\nBadacz odwrócił wzrok i nas minął.
306. [Wydarzenie [971045] — opcja 2 — opcja wyboru] 지옥나비의 꿈
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#1].message
   limit: do 120 znaków
   EN: Hellterfly’s Dream
   PL: Sen Piekielnego Motyla
307. [Wydarzenie [971045] — opcja 2 — podpowiedź efektu] 정답 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#1].messageDesc
   (powtórzenie elementu 304 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Wydarzenie [971045] — opcja 2 — wariant 1 — rezultat wyboru] "그런 이름이었죠. 홍염나방에 대해 잘 아시는 분들이네요."\n\n"하지만, 그게 다가 아니예요. 최근에는 이런 것도 주기 시작했으니까."\n\n"받으세요. 동지를 만난 기념이랍니다."\n\n홍염나방에게서 받은 것 같은, 타오르는 불꽃 하나를 받았다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#1].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Right on the money. You know your Ardor Blossom Moth."\n\n"But that's not all. Recently, it's been giving out these things, too."\n\n"Take this with you. I'm just glad to have run into a kindred soul."\n\nYou receive a burning, flickering flame. It seems to have come directly from the Ardor Blossom Moth itself.
   PL: “Tak, właśnie tak się nazywał. Widzę, że dobrze znają państwo Ćmę Płomiennego Kwiatu.”\n\n“Ale to nie wszystko. Ostatnio zaczęła dawać też coś takiego.”\n\n“Proszę. Na pamiątkę spotkania bratnich dusz.”\n\nDostaliśmy płonący płomyk, jakby prosto od Ćmy Płomiennego Kwiatu.

## Wydarzenie interaktywne [971046]: 971046 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

309. [Wydarzenie [971046] — opis] 격리실 내부로 요정초롱이 보인다.\n\n고목이 얽힌 것 같은 가지 위로 푸른빛을 품은 요정 한 마리가 날아든다.\n\n요정이 앉은 가지는 마치 가까이 오라는 듯 흔들리고…\n\n뿌리와 맞닿은 곳에서는 수많은 샛노란 눈이 우리를 바라본다.\n\n"요정초롱은 멋진 환상체죠. 관찰은 끝나셨나요?"\n\n"여기서 저희는 요정초롱에 대한 많은 정보를 얻었답니다."\n\n"물론 아직 모르는 것도 많지만요."\n\n"그러고보니, 요정초롱에게서 얻을 수 있는 E.G.O 기프트의 이름을 알고 계신가요?"
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We see the Faelantern within the containment unit.\n\nA cyan-hued fairy flutters toward the wiry, ancient branches of the tree and softly lands on one of them.\n\nThe branch seating the fairy sways, as though to entice us to get closer to them...\n\nBright, countless yellow eyes glimmer from the shadows beneath its roots.\n\n"What a beautiful specimen, this Faelantern. Have you finished your observations?"\n\n"We've been learning a lot about the Abnormality recently."\n\n"There's still a lot of unknowns, but still."\n\n"Speaking of which, here's a pop quiz. What E.G.O Gift can you get from the Faelantern?"
   PL: W izolatce widać Wróżkową Latarnię.\n\nNa gałąź, jakby splecioną ze starych drzew, sfruwa wróżka spowita błękitnym światłem.\n\nGałąź, na której przysiadła, kołysze się, jakby nas przywoływała…\n\na tam, gdzie styka się z korzeniami, wpatrują się w nas niezliczone jaskrawożółte oczy.\n\n“Wróżkowa Latarnia to wspaniała Anomalia. Skończyli państwo obserwację?”\n\n“Dowiedzieliśmy się tu o niej bardzo wiele.”\n\n“Choć oczywiście wielu rzeczy wciąż nie wiemy.”\n\n“Skoro już o tym mowa, czy znają państwo nazwę E.G.O Gift, który można otrzymać od Wróżkowej Latarni?”
310. [Wydarzenie [971046] — opcja 1 — opcja wyboru] 한겨울 밤의 악몽
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#0].message
   limit: do 120 znaków
   EN: Midwinter Nightmare
   PL: Koszmar Nocy Zimowej
311. [Wydarzenie [971046] — opcja 1 — podpowiedź efektu] 정답 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select the right answer to gain a Rupture E.G.O Gift
   PL: Za poprawną odpowiedź otrzymujesz E.G.O Gift (Rozerwanie)
312. [Wydarzenie [971046] — opcja 1 — wariant 1 — rezultat wyboru] "그런 이름이었죠. 요정초롱에 대해 잘 아시는 분들이네요."\n\n"하지만, 그게 다가 아니예요. 최근에는 이런 것도 주기 시작했으니까."\n\n"받으세요. 동지를 만난 기념이랍니다."\n\n요정초롱에게서 받은 것 같은, 앙상한 가지 하나를 받았다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#0].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Right on the money. You know your Faelantern."\n\n"But that's not all. Recently, it's been giving out these things, too."\n\n"Take this with you. I'm just glad to have run into a kindred soul."\n\nYou receive a bony twig. It seems to have come directly from the Faelantern itself.
   PL: “Tak, właśnie tak się nazywał. Widzę, że dobrze znają państwo Wróżkową Latarnię.”\n\n“Ale to nie wszystko. Ostatnio zaczęła dawać też coś takiego.”\n\n“Proszę. Na pamiątkę spotkania bratnich dusz.”\n\nDostaliśmy wychudłą gałązkę, jakby prosto od Wróżkowej Latarni.
313. [Wydarzenie [971046] — opcja 2 — opcja wyboru] 오목
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#1].message
   limit: do 120 znaków
   EN: Concavity
   PL: Wklęsłość
314. [Wydarzenie [971046] — opcja 2 — podpowiedź efektu] 정답 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#1].messageDesc
   (powtórzenie elementu 311 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Wydarzenie [971046] — opcja 2 — wariant 1 — rezultat wyboru] "……."\n\n"조금 더 관찰하시는 편이 좋겠네요."\n\n연구원은 우리를 외면하며 지나쳤다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#1].result[#0]
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971047]: 971047 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

316. [Wydarzenie [971047] — opis] 긴 복도, 어두운 곳 앞에서 연구원들이 이야기를 나누고 있다.\n\n우리를 발견하자 연구원들은 반가운 듯 다가왔다.\n\n"자네들. 이 앞을 조사해줄 수 있나?"\n\n"승낙한다면… 최선을 다해 도와주겠네."
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the end of this hallway, a group of researchers is having a discussion in front of an unnaturally dark place.\n\nNoticing our presence, their faces brighten up as they approach us.\n\n"Please, will you investigate this area ahead for us?"\n\n"We will help with the best of our abilities should you accept."
   PL: W długim korytarzu, przed pogrążonym w ciemności miejscem, rozmawiają badacze.\n\nNa nasz widok podchodzą, wyraźnie ucieszeni.\n\n“Hej, wy. Moglibyście zbadać, co jest dalej?”\n\n“Jeśli się zgodzicie… pomożemy wam, jak tylko zdołamy.”
317. [Wydarzenie [971047] — opcja 1 — opcja wyboru] 조사를 승낙한다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].options[#0].message
   limit: do 120 znaków
   EN: Accept and investigate.
   PL: Zgodzić się na badanie.
318. [Wydarzenie [971047] — opcja 1 — podpowiedź efektu] 모든 아군의 체력 회복\n오만 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].options[#0].messageDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heal all allies\nRun a Pride & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Wszyscy sojusznicy odzyskują HP\nTest z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
319. [Wydarzenie [971047] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].options[#1].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odmówić.
320. [Wydarzenie [971047] — opcja 2 — wariant 1 — rezultat wyboru] "뭐, 싫다면 됐네."\n\n"좋은 기회를 차버리겠다는데, 그걸 붙잡을 이유는 없지."\n\n연구원들은 미련 없이 등을 돌렸다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Fine, walk away."\n\n"We're not the ones losing out on a good deal."\n\nThe researchers all turned around without a moment's hesitation.
   PL: “No cóż, jak nie, to nie.”\n\n“Skoro chcecie przepuścić dobrą okazję, nie ma powodu was zatrzymywać.”\n\nBadacze bez żalu odwrócili się plecami.

## Wydarzenie interaktywne [971048]: 971048 (ActionEvents_lcbcheckup)
- plik gry: `ActionEvents_lcbcheckup.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

321. [Wydarzenie [971048] — opis] 벽에는 칼로 새겨진 글귀가 뒤엉켜 있다.\n\n휘갈겨 써 엉망이 된 글자가 이를 새긴 자의 절박함을 고스란히 드러내고 있다.\n\n조금 더 가까이서 살피자, 두려움에 몸서리치는 말들이 깊은 흠집 사이에 스며들었음이 보인다.\n\n'몰려오고 있어 괴물들의 소리 숨이 가까워져서 곧 우리를 죽일 거야'\n\n'살려줘 살려줘 제발 아무나 살려줘 죽기 싫어'\n\n'사람들이 두려움에 미쳐가고 있다. 괴물들은 지척까지 왔다. 아마도 이제 곧…'\n\n중간 중간 완성되지 못한 글귀들이 보인다.\n\n미처 쓰지 못하고 달아난 듯한 흔적에는 죽음이 깊게 배여있다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Several messy, frantic letters are carved into the wall with knives.\n\nI can practically feel the sheer horror and desperation of their writers from the wild letters.\n\nUpon close inspection, the deep marks tell a tale written in terror.\n\n'They're swarming us the monsters I hear them their breathing they're going to kill us all'\n\n'Save me please someone anyone save me I dont want to die please'\n\n'Fear is what drives men to madness. The monsters are near, I can feel the rumble of their feet. They are coming…'\n\nThere are unfinished sentences written on the wall.\n\nDeath has carved deep marks between them.
   PL: Na ścianie kłębią się napisy wyryte nożem.\n\nNabazgrane, pogmatwane litery bez reszty zdradzają desperację tego, kto je wyrył.\n\nGdy przyglądam się z bliska, widzę, że w głębokie rysy wsiąkły słowa drżące ze strachu.\n\n‘Nadchodzą słychać potwory ich oddech jest coraz bliżej zaraz nas zabiją’\n\n‘Ratunku ratunku błagam niech ktoś mnie ratuje nie chcę umierać’\n\n‘Ludzie wariują ze strachu. Potwory są tuż-tuż. Pewnie zaraz…’\n\nTu i ówdzie widać niedokończone napisy.\n\nŚlady kogoś, kto uciekł, nie zdążywszy dopisać, przesiąkły śmiercią.
322. [Wydarzenie [971048] — opcja 1 — opcja wyboru] 무시한다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].options[#0].message
   limit: do 120 znaków
   EN: Ignore them and move on.
   PL: Zignorować.
323. [Wydarzenie [971048] — opcja 1 — wariant 1 — rezultat wyboru] 이런 곳에 오래 있어봤자, 수감자들에게 좋지 못한 영향을 줄 뿐이다.\n\n살펴보지 않고, 빠르게 지나치기로 했다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].options[#0].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nothing good can possibly come out of poking around in here. This won't be good for the Sinners.\n\nWe decided to quickly walk away from that place.
   PL: Dłuższy pobyt w takim miejscu źle wpłynie na Grzeszników.\n\nPostanowiliśmy nie przyglądać się i szybko przejść dalej.
324. [Wydarzenie [971048] — opcja 2 — opcja wyboru] 주변을 좀 더 둘러본다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].options[#1].message
   limit: do 120 znaków
   EN: Look around some more.
   PL: Rozejrzeć się jeszcze trochę.
325. [Wydarzenie [971048] — opcja 2 — podpowiedź efektu] 분노 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971080]: Hardblood weapon found while resting (ActionEvents_mowe-re)
- plik gry: `ActionEvents_mowe-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

326. [Wydarzenie [971080] — nazwa] 휴식 중 경혈식 무기 발견
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].name
   limit: do 50 znaków
   EN: Hardblood weapon found while resting
   PL: Broń Twardej Krwi znaleziona podczas odpoczynku
327. [Wydarzenie [971080] — opis] 끝없이 몰려드는 피주머니와의 전투 중에…\n\n<음…?>\n\n불길한 물건이 떨어져 있는 것을 발견했다.\n\n그건 피주머니가 들고 있던 무기와 비슷하면서도, 또 다른 무언가였다.\n\n"딱 봐도 강력해 보이는데?"\n\n"딱 봐도 위험해 보이는구료."\n\n"딱 봐도 본인은 잘 모르겠네!"\n\n수감자들의 의견이 저마다 분분하다.\n\n…아무래도 저걸 주워서 쓸지는 내 선택에 달린 것 같다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the midst of our battle against the nigh-endless Bloodbag horde...\n\n<Hm...?>\n\n... we came across an ominous object on the ground.\n\nWhile it resembled the Bloodbags' weapons somewhat, there was enough to distinguish it from them.\n\n"It's gotta be a powerful weapon, right?"\n\n"It has got to be a rather dangerous weapon."\n\n"Verily, 'tis an item most puzzling!"\n\nClearly, the Sinners are having a hard time coming to a consensus.\n\n... Looks like it's up to me to decide whether we're picking that thing up or not.
   PL: W trakcie walki z niekończącą się falą Bukłaków Krwi…\n\n<Hm…?>\n\nZauważyłem leżący na ziemi złowieszczy przedmiot.\n\nPrzypominał broń, którą trzymały Bukłaki Krwi, a zarazem był czymś innym.\n\n“Na oko wygląda na potężną, nie?”\n\n“Na oko zda się niebezpieczna.”\n\n“Na oko… jam nic z tego nie pojmuje!”\n\nKażdy z Grzeszników ma inne zdanie.\n\n…Wygląda na to, że ode mnie zależy, czy to podniesiemy.
328. [Wydarzenie [971080] — opcja 1 — opcja wyboru] 무기를 줍는다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#0].message
   limit: do 120 znaków
   EN: Pick up the weapon.
   PL: Podnieść broń.
329. [Wydarzenie [971080] — opcja 1 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#0].messageDesc
   (powtórzenie elementu 167 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Wydarzenie [971080] — opcja 1 — wariant 1 — rezultat wyboru] 어떤 형태로든 도움이 되겠지.\n\n휴식을 마친 수감자들은 다시 목적지를 향해 나아갔다.\n\n…무기를 주운 수감자의 시선이 핏자국을 쫓고 있는 것도 모른 채로.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#0].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It should probably come in handy, in whichever form that might be.\n\nAfter a brief rest, the Sinners forged on toward the destination.\n\n... But none of us noticed how the Sinner who held the weapon seemed unable to tear their eyes away from bloodstains.
   PL: Tak czy inaczej, na coś się przyda.\n\nPo odpoczynku Grzesznicy znów ruszyli do celu.\n\n…Nieświadomi, że spojrzenie Grzesznika, który podniósł broń, wodzi za plamami krwi.
331. [Wydarzenie [971080] — opcja 2 — opcja wyboru] 무기를 줍지 않는다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#1].message
   limit: do 120 znaków
   EN: Don't pick up the weapon.
   PL: Nie podnosić broni.
332. [Wydarzenie [971080] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Wydarzenie [971080] — opcja 2 — wariant 1 — rezultat wyboru] 정체를 알 수 없는 물건을 곁에 두고 싶지 않았다.\n\n아쉬운 마음을 뒤로하고 수감자들과 함께 다음 목적지를 향해 나아갔다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971080].options[#1].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I wasn't just about to carry around a mysterious artifact like that with us.\n\nThe Sinners forged on toward the next destination, despite their mild disappointment.
   PL: Nie chciałem trzymać przy sobie przedmiotu nie wiadomo czego.\n\nZostawiwszy za sobą żal, ruszyłem z Grzesznikami do kolejnego celu.

## Wydarzenie interaktywne [971081]: There is a useful piece of gear on a W Corp. Cleanup Agent who was turned into a Bloodbag. (ActionEvents_mowe-re)
- plik gry: `ActionEvents_mowe-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

334. [Wydarzenie [971081] — nazwa] 피주머니가 된 W사 정리 요원에게서 유용한 물건 발견
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].name
   limit: do 120 znaków
   EN: There is a useful piece of gear on a W Corp. Cleanup Agent who was turned into a Bloodbag.
   PL: Przydatny sprzęt przy agencie porządkowym W Corp., który zmienił się w Bukłak Krwi
335. [Wydarzenie [971081] — opis] 피주머니가 된 W사 직원은 열차 내의 다른 피주머니보다 상대하기 더 까다로웠다.\n\n그들을 쓰러뜨리고 남은 자리에 묘하게 생긴 장비가 떨어져 있었다.\n\nW사 인격 속에서 보았던, W사의 건틀릿처럼 보인다.\n\n"살점끼리 엉겨 붙어서 이대로 사용하긴 어려울 것 같습니다."\n\n이걸 사용하려면 적지 않은 수고를 들여야 할 것 같은데…
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: W Corp. Agents who turned into Bloodbags made for higher difficulty enemies than the other Bloodbags aboard the train.\n\nOnce they were defeated, we found a strange-looking gear from the aftermath of the battle.\n\nI'd seen a W Corp. Identity with that gauntlet before.\n\n"This gear is gunked up with gore; it'll be difficult to use it as-is."\n\nLooks like we'll have to go through considerable trouble to bring it back to working order...
   PL: Pracownicy W Corp. zmienieni w Bukłaki Krwi byli groźniejszymi przeciwnikami niż pozostałe Bukłaki Krwi w pociągu.\n\nTam, gdzie padli, leżał dziwnie wyglądający sprzęt.\n\nWygląda jak rękawica W Corp., którą widziałem przy Tożsamości z W Corp.\n\n“Jest cała oblepiona zlepionymi ochłapami mięsa. W tym stanie trudno będzie jej użyć.”\n\nŻeby jej użyć, trzeba się będzie sporo natrudzić…
336. [Wydarzenie [971081] — opcja 1 — opcja wyboru] 피와 살점을 떼어낸다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#0].message
   limit: do 120 znaków
   EN: Tear off the gore.
   PL: Oczyścić ją z krwi i ochłapów mięsa.
337. [Wydarzenie [971081] — opcja 1 — podpowiedź efektu] 분노 · 우울 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Gloom Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
338. [Wydarzenie [971081] — opcja 2 — opcja wyboru] 가져가지 않는다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#1].message
   limit: do 120 znaków
   EN: Leave it.
   PL: Nie zabierać.
339. [Wydarzenie [971081] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Wydarzenie [971081] — opcja 2 — wariant 1 — rezultat wyboru] 이런 곳에서 시간을 낭비할만큼 상황이 여유롭지 않다.\n\n건틀릿을 뒤로 하고 우리는 계속 전진했다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We don't have the luxury of wasting our time over something like this.\n\nLeaving the gauntlet behind, we forged on.
   PL: Nie mamy aż tyle czasu, żeby go tu marnować.\n\nZostawiliśmy rękawicę i ruszyliśmy dalej.

## Wydarzenie interaktywne [971082]: There is a useful piece of gear on the body of a W Corp. Cleanup Agent who was turned into a Bloodbag. (ActionEvents_mowe-re)
- plik gry: `ActionEvents_mowe-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

341. [Wydarzenie [971082] — nazwa] 피주머니가 된 W사 정리 요원에게서 유용한 물건 발견
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].name
   limit: do 140 znaków
   EN: There is a useful piece of gear on the body of a W Corp. Cleanup Agent who was turned into a Bloodbag.
   PL: Przydatny sprzęt przy zwłokach agenta porządkowego W Corp., który zmienił się w Bukłak Krwi
342. [Wydarzenie [971082] — opis] 조금만 더 하면 수리가 될 것 같다.\n\n하지만 수감자를 괜히 다치게 하는 것은 아닐까?
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looks like it's almost fully repaired.\n\nBut maybe risking an injury to a Sinner isn't worth the effort.
   PL: Jeszcze trochę i chyba da się ją naprawić.\n\nAle czy nie narazimy Grzesznika na niepotrzebne rany?
343. [Wydarzenie [971082] — opcja 1 — opcja wyboru] 건틀릿을 수리한다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#0].message
   limit: do 120 znaków
   EN: Repair the gauntlet.
   PL: Naprawić rękawicę.
344. [Wydarzenie [971082] — opcja 1 — podpowiedź efektu] 색욕 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)
345. [Wydarzenie [971082] — opcja 2 — opcja wyboru] 수리를 그만둔다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#1].message
   limit: do 120 znaków
   EN: Give up the repair.
   PL: Przerwać naprawę.
346. [Wydarzenie [971082] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Wydarzenie [971082] — opcja 2 — wariant 1 — rezultat wyboru] 이런 곳에서 시간을 보낼만큼 상황이 여유롭지 않았다.\n\n살점에 뒤덮인 건틀릿을 뒤로 하고 우리는 계속 전진했다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We don't have the luxury of wasting our time over something like this.\n\nLeaving behind the gauntlet gunked up with gore, we forged on.
   PL: Nie mieliśmy aż tyle czasu, żeby go tu tracić.\n\nZostawiliśmy oblepioną mięsem rękawicę i ruszyliśmy dalej.

## Wydarzenie interaktywne [971083]: A merchant passenger (ActionEvents_mowe-re)
- plik gry: `ActionEvents_mowe-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

348. [Wydarzenie [971083] — nazwa] 승객 중 한 명이 물건을 판매함
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].name
   limit: do 40 znaków
   EN: A merchant passenger
   PL: Pasażer sprzedający towar
349. [Wydarzenie [971083] — opis] 승객들이 몰려있는 구간.\n\n그중 유난히 침착해 보이는 승객이 보인다.\n\n"이리 가까이 와 보시죠…"\n\n그의 손에는 수상한 알약이 들려있었다.\n\n그는 자신이 멀쩡한 이유가 바로 자기가 가지고 있는 알약 덕분이라고 말한다.\n\n"한번 써 보시겠습니까…?"
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This section seems to be rather crowded with passengers.\n\nAmong them, we notice a surprisingly calm and collected passenger.\n\n"Come closer, won't you...?"\n\nThere was a bottle full of suspicious looking pills in his outstretched hands.\n\nThe passenger proceeds to explain that his present sanity is thanks to the pills in his possession.\n\n"Woud you like to try some yourself?"
   PL: Odcinek, w którym tłoczą się pasażerowie.\n\nWśród nich jeden wydaje się wyjątkowo spokojny.\n\n“Proszę podejść bliżej…”\n\nW dłoni trzymał podejrzane pigułki.\n\nTwierdzi, że trzyma się dobrze właśnie dzięki nim.\n\n“Może spróbujecie…?”
350. [Wydarzenie [971083] — opcja 1 — opcja wyboru] 알약을 산다
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#0].message
   limit: do 120 znaków
   EN: Purchase the pills.
   PL: Kupić pigułki.
351. [Wydarzenie [971083] — opcja 1 — podpowiedź efektu] 코스트 소모 후 모든 아군 체력과 정신력 회복
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#0].messageDesc
   limit: do 120 znaków
   EN: Spend Cost to heal all allies' HP & SP
   PL: Wydajesz Cost, wszyscy sojusznicy odzyskują HP i Poczytalność
352. [Wydarzenie [971083] — opcja 1 — wariant 1 — rezultat wyboru] 금액을 치르고 그 알약을 수감자들에게 나누어 주었다.\n\n"오… 이건 생각보다 좋은데…"\n\n효과는 눈에 띌 정도로 좋아, 모두의 상처가 낫고 정신도 또렷해진 것 같다.\n\n"또 이용해 주시죠…"\n\n승객이 꾸벅하며 인사를 하는 것을 받아주고, 우리는 다음 장소로 떠났다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#0].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I paid the price and distributed the pill among the Sinners.\n\n"Ooh... this ain't half bad."\n\nThe effects were quite apparent; the pills seemed to have healed everyone, both physically and mentally.\n\n"Please, do come again..."\n\nThe passengers bade us farewell, so we continued on after responding in kind.
   PL: Zapłaciłem i rozdałem pigułki Grzesznikom.\n\n“Ooo… Lepsze, niż się spodziewałem…”\n\nDziałanie było wyraźnie widoczne: rany wszystkich się zagoiły, a umysły chyba się rozjaśniły.\n\n“Zapraszam ponownie…”\n\nOdkłoniliśmy się pasażerowi i ruszyliśmy dalej.
353. [Wydarzenie [971083] — opcja 2 — opcja wyboru] 구경만 하고 지나간다
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#1].message
   limit: do 120 znaków
   EN: Just take a quick look, then leave.
   PL: Tylko popatrzeć i iść dalej.
354. [Wydarzenie [971083] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Wydarzenie [971083] — opcja 2 — wariant 1 — rezultat wyboru] 수상한 것에 굳이 투자할 필요가 있을까.\n\n우리는 다음 장소로 떠났다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971083].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No need to pay out of pocket for something that suspicious.\n\nWe continued on.
   PL: Po co inwestować w coś podejrzanego?\n\nRuszyliśmy dalej.

## Wydarzenie interaktywne [971084]: A W Corp. Cleanup Agent is battling a group of Bloodbags. (ActionEvents_mowe-re)
- plik gry: `ActionEvents_mowe-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

356. [Wydarzenie [971084] — nazwa] 전투 중인 W사 정리 요원과 피주머니 발견
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].name
   limit: do 80 znaków
   EN: A W Corp. Cleanup Agent is battling a group of Bloodbags.
   PL: Agent porządkowy W Corp. walczący z Bukłakami Krwi
357. [Wydarzenie [971084] — opis] "저기! 혼자 피주머니와 싸우고 있는 자가 있네!"\n\n수감자들이 바라본 방향에는 W사의 제복을 입고 있는 자가 있었다.\n\n실력은 뛰어나 보였지만, 피주머니의 숫자가 너무 많아 금방이라도 쓰러질 것만 같다.\n\n<도와줘야…>\n\n말을 끝마치기도 전에, 우리를 발견한 다른 피주머니들이 쏟아져나와 우리를 포위한다.\n\n"큭… 전투 준비!"\n\n"하, 하지만 저자는 어떻게 하려는 겐가!"\n\n"그건…"
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Lo! A lone warrior battles a horde of Bloodbags!"\n\nThe Sinners were looking at someone wearing a W Corp. uniform.\n\nHe seemed rather skilled, but the sheer number of Bloodbags were about to overwhelm him.\n\n<We've got to help—>\n\nBut I am cut off by another horde of Bloodbags that poured into this cabin, surrounding us.\n\n"Dammit... prepare for battle!"\n\n"Y-yet what of the lone warrior?!"\n\n"Well—"
   PL: “Baczcie! Oto ktoś w pojedynkę bije się z Bukłakami Krwi!”\n\nTam, gdzie patrzyli Grzesznicy, stał ktoś w mundurze W Corp.\n\nWyglądał na wprawnego, ale Bukłaków Krwi było tyle, że lada chwila mógł paść.\n\n<Trzeba mu pomóc…>\n\nZanim skończyłem, wysypały się kolejne Bukłaki Krwi, które nas dostrzegły, i otoczyły nas.\n\n“Kh… Do walki!”\n\n“A-ale cóż z owym śmiałkiem?!”\n\n“To…”
358. [Wydarzenie [971084] — opcja 1 — opcja wyboru] E식 차원 단검을 빌려준다
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#0].message
   limit: do 120 znaków
   EN: Lend him an E-Type Dimensional Dagger.
   PL: Pożyczyć mu Sztylet Wymiarowy Typu E.
359. [Wydarzenie [971084] — opcja 1 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)
360. [Wydarzenie [971084] — opcja 1 — wariant 1 — rezultat wyboru] "이거라도…!"\n\n가지고 있던 단검을 W사의 직원을 향해 던졌다.\n\n입을 벌리던 피주머니의 뒤통수에 정확히 꽂힌 단검을, 직원이 뽑아내어 휘두르기 시작했다.\n\n서로 정리가 끝나자 그자는 감사 인사와 함께 단검을 돌려주었다.\n\n"도와주셔서 감사합니다! 하마터면 저도 저런 괴물로…"\n\n끔찍한 상상을 했는지, 직원은 말을 잇지 못하고 화제를 돌린다.\n\n"아, 저는 이대로 후퇴할 예정입니다. 부족하지만… 이거라도 받으시죠.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#0].result[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This should help, at least...!"\n\nWe threw the dagger at the W Corp. Agent...\n\n... and hit a Bloodbag squarely in the back of its head, just as it was about to sink its teeth into him. He quickly pulled out the dagger and used it to defend himself.\n\nOnce we were done cleaning up, he thanked us and returned the dagger.\n\n"Thank you for stepping in! Another second and I'd also have turned into one of those mons—"\n\nHorrified, the Agent cuts himself short and shifts away from the grim thought.\n\n"I'm pulling back. Take this—it's not much, but I hope it helps."
   PL: “Chociaż to…!”\n\nRzuciłem sztylet w stronę pracownika W Corp.\n\nOstrze wbiło się prosto w potylicę Bukłaka Krwi, który właśnie rozdziawiał paszczę; pracownik wyrwał sztylet i zaczął nim wywijać.\n\nGdy obie strony uprzątnęły swoje, podziękował nam i oddał sztylet.\n\n“Dziękuję za pomoc! Jeszcze chwila i sam zmieniłbym się w takiego potwo…”\n\nPewnie wyobraził sobie coś okropnego, bo urywa w pół słowa i zmienia temat.\n\n“Ach, ja się teraz wycofuję. To niewiele, ale… proszę, weźcie chociaż to.
361. [Wydarzenie [971084] — opcja 2 — opcja wyboru] W사 정리 요원을 도울 수감자를 보낸다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#1].message
   limit: do 120 znaków
   EN: Send a Sinner to assist the W Corp. Agent.
   PL: Wysłać Grzesznika na pomoc agentowi porządkowemu W Corp.
362. [Wydarzenie [971084] — opcja 2 — podpowiedź efektu] 질투 · 분노 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#1].messageDesc
   limit: do 120 znaków
   EN: Envy & Wrath Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Gniew). Sukces: otrzymujesz E.G.O Gift (Ładunek)
363. [Wydarzenie [971084] — opcja 3 — opcja wyboru] 수감자를 보내지 않는다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#2].message
   limit: do 120 znaków
   EN: Don't send anyone.
   PL: Nie wysyłać Grzesznika.
364. [Wydarzenie [971084] — opcja 3 — podpowiedź efektu] 모든 아군 정신력 피해
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#2].messageDesc
   limit: do 120 znaków
   EN: All allies lose SP
   PL: Poczytalność wszystkich sojuszników spada.
365. [Wydarzenie [971084] — opcja 3 — wariant 1 — rezultat wyboru] 눈앞의 피주머니를 처리하는 게 우선이기에, W사 직원을 돕지 않기로 했다.\n\n얼마 지나지 않아, W사 직원은 피주머니의 맹렬한 행렬 속에 파묻혀 모습을 감췄다.\n\n그 틈새로 살려달라는 외침과 비명이 새어 나왔지만… 이제와서 우리가 도와줄 수 있는 방법은 없었다.
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#2].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As we had our own share of Bloodbags to deal with, we decided to save ourselves first.\n\nIt wasn't long before the W Corp. Agent was swept up in the relentless swarm of Bloodbags.\n\nWe could hear his agonizing screams through the stampede, pleading for anyone to rescue him, but... it was too late for us to do anything.
   PL: Najpierw trzeba było rozprawić się z Bukłakami Krwi przed nami, więc postanowiliśmy nie pomagać pracownikowi W Corp.\n\nNiedługo potem zniknął, pogrzebany w zajadłej ciżbie Bukłaków Krwi.\n\nPrzez szczeliny dobiegały krzyki i błagania o ratunek, ale… nie mogliśmy już nic dla niego zrobić.

## Wydarzenie interaktywne [971027]: 971027 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

366. [Wydarzenie [971027] — opis] 워프 열차 승강장 내의 매표소.\n\n많은 사람이 워프 열차 이용을 위해 긴 줄을 서고 있다.\n\n차례를 기다리던 중 날개의 직원으로 보이는 승객이 말을 걸어왔다.\n\n"혹시 하나만 여쭤봐도 괜찮을까요?"\n\n"무엇이든 물어보게나!"\n\n"10초면 도착하는데 일등석과 일반석이 무슨 차이일까요?"\n\n"이번 출장으로 돈은 많이 벌었지만… 굳이 일등석을 타서 낭비할 필요는 없겠죠?"\n\n대기 중인 승객의 질문에 수감자들이 일제히 나를 바라본다.
   źródło: ActionEvents_mowe.json :: dataList[id=971027].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A ticket booth inside a WARP train platform.\n\nIn front of it is a long line of people trying to get their tickets.\n\nAs we were waiting in line, a passenger approached us. They're dressed like an employee of a Wing...\n\n"'Scuse me, can I ask you folks something?"\n\n"Verily! Ask away!"\n\n"If it's gonna take just ten seconds to get there anyway... what's the real difference between first class and economy class seats?"\n\n"I did make bank from this work trip, but... first class ticket's probably a waste of money, right?"\n\nThe Sinners all turn to look at me as the passenger waits for our reply.
   PL: Kasa biletowa na peronie pociągu Warp.\n\nMnóstwo ludzi stoi w długiej kolejce, żeby skorzystać z pociągu Warp.\n\nGdy czekaliśmy na swoją kolej, zagadnął nas pasażer, który wyglądał na pracownika jednego ze Skrzydeł.\n\n“Mógłbym was o coś zapytać?”\n\n“Pytaj śmiało, waszmość!”\n\n“Skoro podróż trwa dziesięć sekund, to czym właściwie różni się pierwsza klasa od zwykłej?”\n\n“Na tej delegacji sporo zarobiłem, ale… chyba nie ma sensu przepłacać za pierwszą klasę, prawda?”\n\nNa pytanie czekającego pasażera wszyscy Grzesznicy naraz spoglądają na mnie.
367. [Wydarzenie [971027] — opcja 1 — opcja wyboru] 일등석을 추천한다.
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#0].message
   limit: do 120 znaków
   EN: You should buy a first class ticket.
   PL: Polecić pierwszą klasę.
368. [Wydarzenie [971027] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Po wyborze, zależnie od następnego wyboru, otrzymujesz E.G.O Gift (uniwersalny)
369. [Wydarzenie [971027] — opcja 1 — wariant 1 — rezultat wyboru] 대화를 나누지 않았다면 모를까, 간단한 조언 정도는 해주는 편이 좋을 것 같다.\n\n자세한 설명은 할 수 없지만, 여력이 된다면 일등석을 타는 것이 좋을 거라 추천했다.\n\n"네? 일등석을요?"\n\n승객은 눈을 크게 뜨고 이쪽을 바라본다.
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#0].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Well, now that we've talked to one another... I suppose a little tip couldn't hurt.\n\nWhile we couldn't explain the details, we recommended that, as long as they could afford it, they should buy a first class ticket.\n\n"Wha? A first class ticket?"\n\nThe passenger's eyes open wide, surprised.
   PL: Gdybyśmy nie zamienili ani słowa, to co innego, ale skoro już rozmawiamy, drobna rada nie zaszkodzi.\n\nNie mogłem wdawać się w szczegóły, ale poleciłem, żeby jechał pierwszą klasą, jeśli tylko go stać.\n\n“Co? Pierwszą klasą?”\n\nPasażer patrzy na nas szeroko otwartymi oczami.
370. [Wydarzenie [971027] — opcja 2 — opcja wyboru] 일반석도 나쁘지 않다고 말한다.
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#1].message
   limit: do 120 znaków
   EN: Economy class isn't so bad.
   PL: Powiedzieć, że zwykła klasa też nie jest zła.
371. [Wydarzenie [971027] — opcja 2 — wariant 1 — rezultat wyboru] 처음 보는 사람에게… 날개의 특이점에 관련된 조언을 건넬 이유는 없다.\n\n짧은 인사를 끝으로 대화는 끝났다.\n\n작은 죄악감이 수감자들의 얼굴에 비친다.
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#1].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We've never met this person before. No reason for us to give them advice on a sensitive subject like a Wing's Singularity.\n\nWe ended the conversation with a polite goodbye.\n\nA subtle look of guilt appears on the Sinners' faces.
   PL: Nie ma powodu… dawać obcemu człowiekowi rad związanych z Osobliwością Skrzydła.\n\nRozmowa skończyła się na krótkim pożegnaniu.\n\nNa twarzach Grzeszników widać lekkie poczucie winy.

## Wydarzenie interaktywne [97102701]: 97102701 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

372. [Wydarzenie [97102701] — opis] 일등석이면… 제 두 달치 월급인데… 그만한 가치가 있을까요?
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].desc
   limit: do 140 znaków
   EN: A first class ticket...? That's like... my two months' salary. Are you sure it's worth that much money?
   PL: Pierwsza klasa… to moja pensja za dwa miesiące… Naprawdę jest tyle warta?
373. [Wydarzenie [97102701] — opcja 1 — opcja wyboru] 다시 한번 강력하게 추천한다.
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].options[#0].message
   limit: do 120 znaków
   EN: You SHOULD buy a first class ticket.
   PL: Jeszcze raz gorąco polecić.
374. [Wydarzenie [97102701] — opcja 1 — podpowiedź efektu] 질투 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
375. [Wydarzenie [97102701] — opcja 2 — opcja wyboru] 그 정도는 아닌 것 같다.
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].options[#1].message
   limit: do 120 znaków
   EN: Eh, not really.
   PL: Chyba aż tak nie warto.
376. [Wydarzenie [97102701] — opcja 2 — wariant 1 — rezultat wyboru] "역시 10초 여행에 그만한 돈은 좀 아깝죠?"\n\n짧은 인사를 끝으로 대화는 끝났다.\n\n작은 죄악감이 수감자들의 얼굴에 비친다.
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Yeah, it's just ten seconds, right? It's probably a waste of money."\n\nWe ended the conversation with a polite goodbye.\n\nA subtle look of guilt appears on the Sinners' faces.
   PL: “No właśnie, szkoda takich pieniędzy na dziesięć sekund podróży, co?”\n\nRozmowa skończyła się na krótkim pożegnaniu.\n\nNa twarzach Grzeszników widać lekkie poczucie winy.

## Wydarzenie interaktywne [971028]: 971028 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

377. [Wydarzenie [971028] — opis] 승강장에서 기다리던 중 의체 해결사를 만났다.\n\n멋들어진 복장과 네 개의 기계팔.\n\n수감자 중 몇명이 호기심 어린 표정으로 의체 해결사를 바라본다.\n\n그 시선을 느낀 걸까?\n\n의체 해결사와 수감자들의 눈이 마주친다.\n\n"아까부터 빤히 처다보는데, 뭐 궁금한 거라도 있어?"
   źródło: ActionEvents_mowe.json :: dataList[id=971028].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As we were waiting around on the platform, we happened across a Fixer equipped with various prosthetic parts.\n\nA cool costume and four mechanical arms.\n\nThat was more than enough to draw the interest of a few Sinners. They all look at them intently.\n\nMaybe the Fixer felt their gaze.\n\nThey turn around and look back in our direction.\n\n"I noticed that you've been watching me for a while. What's up?"
   PL: Czekając na peronie, spotkaliśmy Fiksera z protezami.\n\nEfektowny strój i cztery mechaniczne ramiona.\n\nKilku Grzeszników przygląda mu się z zaciekawieniem.\n\nCzyżby poczuł te spojrzenia?\n\nFikser z protezami i Grzesznicy patrzą sobie w oczy.\n\n“Gapicie się na mnie od dłuższego czasu. Chcecie o coś zapytać?”
378. [Wydarzenie [971028] — opcja 1 — opcja wyboru] "북부에서 오셨나요?"
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#0].message
   limit: do 120 znaków
   EN: "Are you from up north?"
   PL: “Z Północy, prawda?”
379. [Wydarzenie [971028] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#0].messageDesc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Wydarzenie [971028] — opcja 1 — wariant 1 — rezultat wyboru] "맞아, 북부에서 왔지. 복장을 보고 알아챘나? 하긴 북부가 이것저것 껴입다보니 티가 나긴 해."\n\n"여기는 좀 건물들이 낮다고 해야하나, 풍경이 확 보여서 좋은 것 같아. 우리 북부는 건물이 하도 높아서, 도심지에서는 어딜 둘러봐도 고층 빌딩만 잔뜩 보이거든."\n\n"그런데 너희는 무기가 꽤 수수하네. 좀 이렇게 색도 칠하고, 장식도 달린, 큼직한 걸 들고 다녀야 무시를 안 당할텐데."\n\n"아 그리고, P사에 있는 우리 마을에서 파는 삼색 아이스크림 통조림이 정말 맛있거든? 이게 또 별미…"\n\n"……."\n\n귀가 없지만, 귀가 따가워지는 기분을 이해할 것 같다.\n\n북부에 대한 상세한 설명을 들었다.\n\nP사의 여러가지 통조림이 특산품이라는 것까진 들은 것 같다.
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#0].result[#0]
   limit: do 1280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Yep, from up north. Was it the outfit? I guess northern outfits do stand out with how heavily we're dressed."\n\n"Whew, I really enjoy the sights down south. I can actually take in the horizon, 'yknow? Up north, we've got so many damn tall buildings that we basically don't ever see a proper horizon. It's even worse in downtown areas. It's like I'm walking through a building jungle."\n\n"Hm, your weapons are pretty simple, huh? Gotta color 'em, put some dangly bits on 'em, make 'em stand out, catch my drift? They'll look down on you if you can't immediately show how impressive you are."\n\n"Oh, also, another thing. Lemme tell you folks about the tricolor canned ice cream they sell back in my hometown. Man, it's a real delicacy. If you ever—"\n\n"……."\n\nIt's not like I've got ears myself, but I'm starting to understand what it means to "talk someone's ear off".\n\nWe learned a lot more than we wanted to about the northern regions.\n\nI think we lost them somewhere around a harangue about various canned items of P Corp.
   PL: “Zgadza się, z Północy. Poznaliście po stroju? No, na Północy człowiek wkłada na siebie to i owo, to i widać.”\n\n“Tu budynki są jakby niższe, więc widać cały krajobraz, fajnie jest. U nas na Północy budynki są tak wysokie, że w centrum, gdzie się nie obejrzysz, same wieżowce.”\n\n“A wy macie dość skromną broń. Trzeba by ją pomalować, dodać ozdób, nosić coś dużego, to nikt nie będzie was lekceważył.”\n\n“A, i jeszcze! W moim miasteczku w P Corp. sprzedają trójkolorowe lody w puszce, są przepyszne, wiecie? To dopiero przysmak…”\n\n“…”\n\nNie mam uszu, ale chyba rozumiem, co znaczy, że od gadania więdną uszy.\n\nWysłuchaliśmy szczegółowego wykładu o Północy.\n\nChyba dotrwałem do momentu, w którym okazało się, że specjałem P Corp. są najróżniejsze konserwy.
381. [Wydarzenie [971028] — opcja 2 — opcja wyboru] "팔이 네 개라서 좋은 점은 어떤 게 있나요?"
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#1].message
   limit: do 120 znaków
   EN: "What are the benefits of having four arms?"
   PL: “Jakie są zalety posiadania czterech ramion?”
382. [Wydarzenie [971028] — opcja 2 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#1].messageDesc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Wydarzenie [971028] — opcja 2 — wariant 1 — rezultat wyboru] "비싼 공방에서 만들어준 거라 일단 튼튼해. 해결사일 하다보면 손이나 팔 다칠 일이 많잖아?"\n\n"그때마다 팔을 재생시키는 것보단 훨씬 저렴한 비용으로 수리를 받을 수 있거든."\n\n"그리고 타이핑하면서 전화를 편하게 받을 수 있지… 자료 검토 중에 아이스크림 통조림도 여유롭게 열 수 있지…"\n\n"참, 내가 서부에 있을 때는 말이지. 정말 팔이 네 개여도 부족할만큼 일이…"\n\n"……."\n\n귀가 없지만, 귀가 따가워지는 기분을 이해할 것 같다.\n\n팔이 네 개일 때의 장점을 잔뜩 알게 되었다.\n\n일하면서도 통조림을 딸 수 있다는 건 확실히 기억했다.
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#1].result[#0]
   limit: do 1140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "First, it's sturdy. I commissioned it from one of the more expensive workshops, you know. Also, think about how often you hurt your arms and hands as you're doing Fixer work."\n\n"I'm tellin' ya, prosthetic maintenance is way cheaper than getting your flesh regenerated."\n\n"Oh, another thing. You don't have to hold your phone awkwardly with your cheek when you're typing and calling at the same time. You can open a can of ice cream with a pair of hands while the other goes over some documents..."\n\n"Man, back when I was working in the western regions, I had so, so much work that I even thought about installing more sets of arms beyond these four!"\n\n"……."\n\nIt's not like I've got ears myself, but I'm starting to understand what it means to "talk someone's ear off".\n\nNow we know for sure how nice it is to have four arms.\n\nAnd we'll probably never forget how much one can get done while opening a can.
   PL: “Robił je drogi Warsztat, więc przede wszystkim są wytrzymałe. W robocie Fiksera człowiek ciągle obrywa po rękach, nie?”\n\n“A naprawa wychodzi o wiele taniej niż za każdym razem regenerować ramię.”\n\n“No i można wygodnie odbierać telefon, pisząc na klawiaturze… można spokojnie otworzyć puszkę lodów, przeglądając papiery…”\n\n“A właśnie, wiecie, na Zachodzie to było tyle roboty, że nawet cztery ręce nie starczały…”\n\n“…”\n\nNie mam uszu, ale chyba rozumiem, co znaczy, że od gadania więdną uszy.\n\nDowiedzieliśmy się mnóstwa rzeczy o zaletach czterech ramion.\n\nNa pewno zapamiętałem, że można otwierać puszki, nie przerywając pracy.
384. [Wydarzenie [971028] — opcja 3 — opcja wyboru] "좋은 여행 되세요."
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#2].message
   limit: do 120 znaków
   EN: "Nothing. Have a nice trip."
   PL: “Udanej podróży.”
385. [Wydarzenie [971028] — opcja 3 — wariant 1 — rezultat wyboru] "어? 그, 그래. 너희도 좋은 여행 해라."\n\n인사하고 도망치듯 다른 줄로 옮겼다..
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#2].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm? S-sure. Have a nice trip to you, too."\n\nWe quickly said our farewells and moved to a different line...
   PL: “Co? N-no dobra. Wam też udanej podróży.”\n\nPożegnaliśmy się i jakby uciekając, przeszliśmy do innej kolejki…

## Wydarzenie interaktywne [97102801]: 97102801 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

386. [Wydarzenie [97102801] — opis] 무언가 더 물어볼까?
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].desc
   limit: do 120 znaków
   EN: Should we ask some more questions?
   PL: Zapytać o coś jeszcze?
387. [Wydarzenie [97102801] — opcja 1 — opcja wyboru] "팔이 네 개라서 좋은 점은 어떤 게 있나요?"
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].options[#0].message
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Wydarzenie [97102801] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].options[#0].messageDesc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Wydarzenie [97102801] — opcja 1 — wariant 1 — rezultat wyboru] "비싼 공방에서 만들어준 거라 일단 튼튼해. 해결사일 하다보면 손이나 팔 다칠 일이 많잖아?"\n\n"그때마다 팔을 재생시키는 것보단 훨씬 저렴한 비용으로 수리를 받을 수 있거든."\n\n"그리고 타이핑하면서 전화를 편하게 받을 수 있지… 자료 검토 중에 아이스크림 통조림도 여유롭게 열 수 있지…"\n\n"참, 내가 서부에 있을 때는 말이지. 정말 팔이 네 개여도 부족할만큼 일이…"\n\n"……."\n\n귀가 없지만, 귀가 따가워지는 기분을 이해할 것 같다.\n\n팔이 네 개일 때의 장점을 잔뜩 알게 되었다.\n\n일하면서도 통조림을 딸 수 있다는 건 확실히 기억했다.\n\n"어이쿠, 난 이번 열차를 타야해서 가볼게."\n\n"호기심 많은 친구, 이것도 인연인데 이거 가져가."
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].options[#0].result[#0]
   limit: do 1340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "First, it's sturdy. I commissioned it from one of the more expensive workshops, you know. Also, think about how often you hurt your arms and hands as you're doing Fixer work."\n\n"I'm tellin' ya, prosthetic maintenance is way cheaper than getting your flesh regenerated."\n\n"Oh, another thing. You don't have to hold your phone awkwardly with your cheek when you're typing and calling at the same time. You can open a can of ice cream with a pair of hands while the other goes over some documents..."\n\n"Man, back when I was working in the western regions, I had so, so much work that I even thought about installing more sets of arms beyond these four!"\n\n"……."\n\nIt's not like I've got ears myself, but I'm starting to understand what it means to "talk someone's ear off".\n\nNow we know for sure how nice it is to have four arms.\n\nAnd we'll probably never forget how much one can get done while opening a can.\n\n"Oh boy, looks like my train's here. Gotta go."\n\n"Well, my curious friends, they say that there are no chance meetings in this world. Take this, why don't you?"
   PL: “Robił je drogi Warsztat, więc przede wszystkim są wytrzymałe. W robocie Fiksera człowiek ciągle obrywa po rękach, nie?”\n\n“A naprawa wychodzi o wiele taniej niż za każdym razem regenerować ramię.”\n\n“No i można wygodnie odbierać telefon, pisząc na klawiaturze… można spokojnie otworzyć puszkę lodów, przeglądając papiery…”\n\n“A właśnie, wiecie, na Zachodzie to było tyle roboty, że nawet cztery ręce nie starczały…”\n\n“…”\n\nNie mam uszu, ale chyba rozumiem, co znaczy, że od gadania więdną uszy.\n\nDowiedzieliśmy się mnóstwa rzeczy o zaletach czterech ramion.\n\nNa pewno zapamiętałem, że można otwierać puszki, nie przerywając pracy.\n\n“Ojej, muszę złapać ten pociąg, to lecę.”\n\n“Ciekawscy przyjaciele, skoro już los nas zetknął, weźcie to.”
390. [Wydarzenie [97102801] — opcja 2 — opcja wyboru] "좋은 여행 되세요."
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].options[#1].message
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Wydarzenie [97102801] — opcja 2 — wariant 1 — rezultat wyboru] "어? 그, 그래. 너희도 좋은 여행 해라."\n\n인사하고 도망치듯 다른 줄로 옮겼다..
   źródło: ActionEvents_mowe.json :: dataList[id=97102801].options[#1].result[#0]
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [97102802]: 97102802 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

392. [Wydarzenie [97102802] — opis] 무언가 더 물어볼까?
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].desc
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Wydarzenie [97102802] — opcja 1 — opcja wyboru] "북부에서 오셨나요?"
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].options[#0].message
   (powtórzenie elementu 378 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Wydarzenie [97102802] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].options[#0].messageDesc
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Wydarzenie [97102802] — opcja 1 — wariant 1 — rezultat wyboru] "맞아, 북부에서 왔지. 복장을 보고 알아챘나? 하긴 북부가 이것저것 껴입다보니 티가 나긴 해."\n\n"여기는 좀 건물들이 낮다고 해야하나, 풍경이 확 보여서 좋은 것 같아. 우리 북부는 건물이 하도 높아서, 도심지에서는 어딜 둘러봐도 고층 빌딩만 잔뜩 보이거든."\n\n"그런데 너희는 무기가 꽤 수수하네. 좀 이렇게 색도 칠하고, 장식도 달린, 큼직한 걸 들고 다녀야 무시를 안 당할텐데."\n\n"아 그리고, P사에 있는 우리 마을에서 파는 삼색 아이스크림 통조림이 정말 맛있거든? 이게 또 별미…"\n\n"……."\n\n귀가 없지만, 귀가 따가워지는 기분을 이해할 것 같다.\n\n북부에 대한 상세한 설명을 들었다.\n\nP사의 여러가지 통조림이 특산품이라는 것까진 들은 것 같다.\n\n"어이쿠, 난 이번 열차를 타야해서 가볼게."\n\n"호기심 많은 친구, 이것도 인연인데 이거 가져가."
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].options[#0].result[#0]
   limit: do 1490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Yep, from up north. Was it the outfit? I guess northern outfits do stand out with how heavily we're dressed."\n\n"Whew, I really enjoy the sights down south. I can actually take in the horizon, 'yknow? Up north, we've got so many damn tall buildings that we basically don't ever see a proper horizon. It's even worse in downtown areas. It's like I'm walking through a building jungle."\n\n"Hm, your weapons are pretty simple, huh? Gotta color 'em, put some dangly bits on 'em, make 'em stand out, catch my drift? They'll look down on you if you can't immediately show how impressive you are."\n\n"Oh, also, another thing. Lemme tell you folks about the tricolor canned ice cream they sell back in my hometown. Man, it's a real delicacy. If you ever—"\n\n"……."\n\nIt's not like I've got ears myself, but I'm starting to understand what it means to "talk someone's ear off".\n\nWe learned a lot more than we wanted to about the northern regions.\n\nI think we lost them somewhere around a harangue about various canned items of P Corp.\n\n"Oh boy, looks like my train's here. Gotta go."\n\n"Well, my curious friends, they say that there are no chance meetings in this world. Take this, why don't you?"
   PL: “Zgadza się, z Północy. Poznaliście po stroju? No, na Północy człowiek wkłada na siebie to i owo, to i widać.”\n\n“Tu budynki są jakby niższe, więc widać cały krajobraz, fajnie jest. U nas na Północy budynki są tak wysokie, że w centrum, gdzie się nie obejrzysz, same wieżowce.”\n\n“A wy macie dość skromną broń. Trzeba by ją pomalować, dodać ozdób, nosić coś dużego, to nikt nie będzie was lekceważył.”\n\n“A, i jeszcze! W moim miasteczku w P Corp. sprzedają trójkolorowe lody w puszce, są przepyszne, wiecie? To dopiero przysmak…”\n\n“…”\n\nNie mam uszu, ale chyba rozumiem, co znaczy, że od gadania więdną uszy.\n\nWysłuchaliśmy szczegółowego wykładu o Północy.\n\nChyba dotrwałem do momentu, w którym okazało się, że specjałem P Corp. są najróżniejsze konserwy.\n\n“Ojej, muszę złapać ten pociąg, to lecę.”\n\n“Ciekawscy przyjaciele, skoro już los nas zetknął, weźcie to.”
396. [Wydarzenie [97102802] — opcja 2 — opcja wyboru] "좋은 여행 되세요."
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].options[#1].message
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Wydarzenie [97102802] — opcja 2 — wariant 1 — rezultat wyboru] "어? 그, 그래. 너희도 좋은 여행 해라."\n\n인사하고 도망치듯 다른 줄로 옮겼다..
   źródło: ActionEvents_mowe.json :: dataList[id=97102802].options[#1].result[#0]
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971029]: 971029 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

398. [Wydarzenie [971029] — opis] 객실문 너머로 피주머니가 된 W사 정리 요원들이 보인다.\n\n그들은 순찰을 도는 것처럼 열차 안을 끝없이 배회한다.\n\n격렬한 전투가 있었는지, 바닥에는 혈관이나 살점이 찐득하게 달라붙은 장비가 널브러져 있다.\n\n아직까지는 이쪽을 눈치채지 못한 것 같다.\n\n조용히 지나가면, 별 일 없이 빠져나갈 수 있겠지만…\n\n널브러진 장비 중에 우리가 쓸만한 게 있을지도 모른다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Past the dividing door, I see several W Corp. Cleanup Agents who have been turned into Bloodbags.\n\nThey're endlessly wandering the train car like they're patrolling the area.\n\nSigns of a brutal fight litter the floor. Various agent gears covered in blood and viscera...\n\nThey haven't noticed us yet.\n\nWe could probably sneak by them...\n\n... but maybe there's something we can use among the gears littered on the floor.
   PL: Za drzwiami przedziału widać agentów porządkowych W Corp., którzy stali się Bukłakami Krwi.\n\nKrążą bez końca po pociągu, jakby patrolowali.\n\nMusiała tu być zażarta walka, bo na podłodze walają się elementy sprzętu, do których lepią się naczynia krwionośne i strzępy mięsa.\n\nChyba jeszcze nas nie zauważyli.\n\nGdybyśmy przemknęli po cichu, pewnie wyszlibyśmy z tego bez kłopotów, ale…\n\nmoże wśród porozrzucanego sprzętu jest coś, co nam się przyda.
399. [Wydarzenie [971029] — opcja 1 — opcja wyboru] 조용히 지나간다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#0].message
   limit: do 120 znaków
   EN: Sneak by.
   PL: Przemknąć po cichu.
400. [Wydarzenie [971029] — opcja 1 — wariant 1 — rezultat wyboru] 피주머니들에게 들키지 않고 빠져나왔다.\n\n바닥에 있던 장비는 아깝지만, 이런 상황에서 무리할 필요는 없었을 것이다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#0].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We successfully snuck by the Bloodbags.\n\nPicking up those gear would've been nice, but there's no need to take unnecessary risks at this moment.
   PL: Wymknęliśmy się, nie zwracając uwagi Bukłaków Krwi.\n\nSzkoda sprzętu z podłogi, ale w takiej sytuacji nie było sensu ryzykować.
401. [Wydarzenie [971029] — opcja 2 — opcja wyboru] 지나가며 쓸만한 장비를 챙겨간다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#1].message
   limit: do 120 znaków
   EN: Look for anything useful on the floor.
   PL: Przemykając, zabrać przydatny sprzęt.
402. [Wydarzenie [971029] — opcja 2 — podpowiedź efektu] 질투 · 탐식 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#1].messageDesc
   limit: do 120 znaków
   EN: Envy & Gluttony Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Ładunek)
403. [Wydarzenie [971029] — opcja 3 — opcja wyboru] 먼저 공격한다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#2].message
   limit: do 120 znaków
   EN: Attempt a preemptive attack.
   PL: Zaatakować pierwsi.
404. [Wydarzenie [971029] — opcja 3 — podpowiedź efektu] 전투 발생. 승리 시 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#2].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain a Charge E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (Ładunek)
405. [Wydarzenie [971029] — opcja 3 — wariant 1 — rezultat wyboru] 들키지 않고 지나가는 건 힘들 것 같다.\n\n그렇다고 장비를 챙겨가기에도, 피주머니들의 경계가 삼엄하다.\n\n차라리 이쪽을 눈치 채기 전에 먼저 공격하는 것도 방법일지도 모른다.\n\n조심스레 다가간 뒤, 수감자들이 정리 요원을 기습하기로 했다.
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#2].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sneaking by the agents won't be easy.\n\nWe can't just take our time looking for a useful gear on the floor, either. The Bloodbags are alert.\n\nMaybe it's a better idea to attempt a preemptive attack before they notice us.\n\nWe decided to quietly sneak up to them for an ambush.
   PL: Przemknąć niepostrzeżenie raczej się nie uda.\n\nA żeby zabrać sprzęt, Bukłaki Krwi są zbyt czujne.\n\nMoże lepiej zaatakować pierwsi, zanim nas zauważą.\n\nPostanowiliśmy, że Grzesznicy ostrożnie podejdą i zaskoczą agentów porządkowych.

## Wydarzenie interaktywne [97102902]: 97102902 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

406. [Wydarzenie [97102902] — opis] 앞으로 간 수감자는 좌우를 살피다가 나를 바라본다.\n\n정리 요원이 밟고 있는 서로 다른 장비들이 보인다.\n\n둘 중 하나를 가져오면, 이 칸의 모든 피주머니가 수감자의 위치를 알아챌 것 같다.\n\n모두 챙기는 것은 욕심이다.\n\n무엇을 가져오게 할지 정하자.
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sinner in the vanguard looks to the left, to the right, then at me.\n\nThe Cleanup Agents are stepping on two different items on the floor.\n\nEvery single Bloodbag in this car will notice us as soon as we take even one of them.\n\nBeing greedy and trying to take both of them will slow us down too much.\n\nLet's choose which of the two seems more useful to us.
   PL: Grzesznik, który poszedł przodem, rozgląda się na boki, a potem patrzy na mnie.\n\nAgenci porządkowi depczą po dwóch różnych elementach sprzętu.\n\nJeśli zabierzemy którykolwiek z nich, wszystkie Bukłaki Krwi w tym wagonie dowiedzą się, gdzie jest Grzesznik.\n\nZabrać oba to już chciwość.\n\nTrzeba zdecydować, co ma przynieść.
407. [Wydarzenie [97102902] — opcja 1 — opcja wyboru] 강력해 보이는 무기
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#0].message
   limit: do 120 znaków
   EN: A powerful-looking weapon
   PL: Groźnie wyglądająca broń
408. [Wydarzenie [97102902] — opcja 1 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#0].messageDesc
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Wydarzenie [97102902] — opcja 1 — wariant 1 — rezultat wyboru] 무기를 들어올리자마자, 다음 칸으로 도망쳤다.
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#0].result[#0]
   limit: do 120 znaków
   EN: We sprinted to the next car as soon as we picked up the weapon.
   PL: Gdy tylko podnieśliśmy broń, uciekliśmy do następnego wagonu.
410. [Wydarzenie [97102902] — opcja 2 — opcja wyboru] 유용해 보이는 장비
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#1].message
   limit: do 120 znaków
   EN: A useful-looking gear
   PL: Przydatnie wyglądający sprzęt
411. [Wydarzenie [97102902] — opcja 2 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#1].messageDesc
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Wydarzenie [97102902] — opcja 2 — wariant 1 — rezultat wyboru] 장비를 들어올리자마자, 다음 칸으로 도망쳤다.
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#1].result[#0]
   limit: do 120 znaków
   EN: We sprinted to the next car as soon as we picked up the gear.
   PL: Gdy tylko podnieśliśmy sprzęt, uciekliśmy do następnego wagonu.

## Wydarzenie interaktywne [971030]: 971030 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

413. [Wydarzenie [971030] — opis] 심장이 뛰는 소리, 근육이 움직이는 소리, 살결이 스치는 소리.\n\n그런 기괴한 소리로 가득한 객실 칸으로 들어섰다.\n\n피와 살로 만들어진 거대한 기계와 선반 사이로 워프 열차의 푸른빛이 점멸한다.\n\n무언가를 보관하는 듯한 거대한 데이터 센터. 하지만 그것을 이루는 모든 것은 인간에서 비롯된 유기체다.\n\n다음 칸으로 건너가기 위해서는 생체 인증이 필요하다는 목소리가 흘러나온다.\n\n인증을 위해서는 살점이 뒤엉킨 중앙에 다가갈 필요가 있는 것 같다.
   źródło: ActionEvents_mowe.json :: dataList[id=971030].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hearts beating. Muscle tissues straining. Skin brushing.\n\nThose were the sounds that filled the giant train car we emerged into.\n\nBlue outlines of the WARP train flash intermittently between an imposing machine of blood and flesh.\n\nIt is a data center of sorts, made to store something. But the parts that form the machine are made from organic material of humans.\n\nA voice speaks, saying that biometric authentication is needed for us to cross over to the next car.\n\nWe'll have to walk to the center of the room where the worming, intertwined mass of flesh is.
   PL: Bicie serca, ruch mięśni, ocieranie się skóry o skórę.\n\nWeszliśmy do wagonu wypełnionego tymi upiornymi odgłosami.\n\nMiędzy olbrzymią maszyną z krwi i mięsa a regałami miga niebieskie światło pociągu Warp.\n\nWielkie centrum danych, w którym chyba coś się przechowuje. Ale wszystko, z czego się składa, to organizmy pochodzące od ludzi.\n\nRozlega się głos oznajmiający, że do przejścia do następnego wagonu potrzebne jest uwierzytelnienie biometryczne.\n\nŻeby je przejść, trzeba chyba podejść do środka, gdzie kłębią się splątane strzępy mięsa.
414. [Wydarzenie [971030] — opcja 1 — opcja wyboru] 인증을 받는다.
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#0].message
   limit: do 120 znaków
   EN: Proceed with the authentication.
   PL: Poddać się uwierzytelnieniu.
415. [Wydarzenie [971030] — opcja 1 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Pride Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Ładunek)
416. [Wydarzenie [971030] — opcja 2 — opcja wyboru] 인증을 거부한다.
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#1].message
   limit: do 120 znaków
   EN: Refuse the authentication process.
   PL: Odmówić uwierzytelnienia.
417. [Wydarzenie [971030] — opcja 2 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#1].messageDesc
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Wydarzenie [971030] — opcja 2 — wariant 1 — rezultat wyboru] 승객의 육체로 만들어진 생체 케이블이 수감자들에게 뻗어온다.\n\n우글거리는 덩어리들과 기분 나쁜 감촉을 견디지 못한 수감자들이 케이블을 잘라낸다.\n\n수많은 혈관과 살점, 뼛조각들이 끓어오르듯 움직인다.\n\n두꺼운 케이블이 수감자들을 붙잡으려 했지만…\n\n다행히 잡히지 않고, 다음 칸으로 빠져나갔다.\n\n빠져나온 수감자 중 한 명의 심장 부근에 무언가 붙어있다.
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#1].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Bio-cables woven from a passenger's body reaches out toward the Sinners.\n\nThe writhing mass, the disgusting sensation is too much for the Sinners; they immediately move to cut off the cables.\n\nCountless blood veins, bone shards, and viscera shamble like boiling water.\n\nAnother thick cable reaches out toward the Sinners...\n\n... but we managed to make it to the next car.\n\nThere's something over the heart of one of the Sinners who made it out.
   PL: Biologiczny kabel utkany z ciała pasażera wyciąga się w stronę Grzeszników.\n\nNie mogąc znieść kłębiących się grud i obrzydliwego dotyku, Grzesznicy przecinają kabel.\n\nNiezliczone naczynia, strzępy mięsa i odłamki kości poruszają się, jakby wrzały.\n\nGruby kabel próbuje schwytać Grzeszników, ale…\n\nna szczęście nikt nie daje się złapać i uciekamy do następnego wagonu.\n\nCoś przylgnęło do piersi jednego z Grzeszników, w okolicy serca.

## Wydarzenie interaktywne [971031]: 971031 (ActionEvents_mowe)
- plik gry: `ActionEvents_mowe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

419. [Wydarzenie [971031] — opis] 칸과 칸 사이, 길을 막고 있는 의체가 보인다.\n\n혹시 피주머니일까 싶어, 조심스레 가까이 다가갔다.\n\n피주머니는 맞지만, 활동할 수 없는 상태로 보인다.\n\n자세히 보니, 기계로 이루어진 관절 사이로 말라붙은 내부가 훤히 보인다.\n\n부풀어오른 혈관은 강철의 틈을 비집고 나와 붉은 결정이 되어 의체 곳곳에 솟아올랐다.\n\n그 표정은 알 수 없지만, 발버둥치며 꺾인 자세를 보며 참혹한 고통이 뒤따랐음을 짐작할 수 있다.
   źródło: ActionEvents_mowe.json :: dataList[id=971031].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A prosthetic body blocks the passageway between two train cars.\n\nWe approach them carefully, just in case that it is a Bloodbag.\n\n... It is a Bloodbag, just dormant and immobilized.\n\nA closer inspection through the mechanical joints reveals that any flesh that was once there has been completely desiccated.\n\nThe swollen veins broke through the steel armor, turning into red crystal growths all over the prosthetic body.\n\nThough their expression is unobservable, it isn't hard to imagine that palpable pain must have been involved in this process. The Fixer's last moments left them in a twisted form that couldn't have been born from anything else but unimaginable pain.
   PL: Przejście między wagonami tarasuje czyjaś proteza.\n\nNa wypadek, gdyby to był Bukłak Krwi, ostrożnie podeszliśmy bliżej.\n\nTo rzeczywiście Bukłak Krwi, ale chyba nie jest w stanie się ruszać.\n\nZ bliska widać, że między mechanicznymi stawami prześwitują wyschnięte wnętrzności.\n\nNabrzmiałe naczynia przecisnęły się przez szczeliny w stali i wyrosły na całej protezie czerwonymi kryształami.\n\nWyrazu twarzy nie da się odczytać, ale po powykręcanej, szamoczącej się sylwetce można się domyślić, jak straszliwy był to ból.
420. [Wydarzenie [971031] — opcja 1 — opcja wyboru] 도와줄 방법이 없을지 살펴본다.
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#0].message
   limit: do 120 znaków
   EN: See if anything can be done to help.
   PL: Sprawdzić, czy da się jakoś pomóc.
421. [Wydarzenie [971031] — opcja 1 — podpowiedź efektu] 오만 · 질투 · 우울 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Envy & Gloom Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Ładunek)
422. [Wydarzenie [971031] — opcja 2 — opcja wyboru] 혈귀의 능력과 관계가 있는지 조사한다.
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#1].message
   limit: do 120 znaków
   EN: Investigate if this has anything to do with a Bloodfiend.
   PL: Zbadać, czy ma to związek ze zdolnościami Krwiopijcy.
423. [Wydarzenie [971031] — opcja 2 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#1].messageDesc
   (powtórzenie elementu 167 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Wydarzenie [971031] — opcja 2 — wariant 1 — rezultat wyboru] 혈귀에게 당한 것은 틀림 없다.\n\n결정화된 혈액과 의체 사이로 삐져나온 말라붙은 장기를 본 수감자들이 경계심을 높인다.\n\n수감자들과 상의 끝에 피로 이루어진 결정 일부를 떼어가기로 했다. \n\n이건 쓸모가 있을지도.
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#1].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is no doubt that this Fixer was attacked by a Bloodfiend.\n\nThe Sinners grow alarmed at the sight of desiccated viscera visible through the crystallized blood and the prosthetic husk.\n\nAfter a brief discussion with the Sinners, I decided to take a sample of the crystallized blood.\n\nIt might come in useful.
   PL: To bez wątpienia sprawka Krwiopijcy.\n\nNa widok wyschniętych narządów wystających spomiędzy skrystalizowanej krwi i protezy Grzesznicy stają się czujniejsi.\n\nPo naradzie z Grzesznikami postanowiliśmy odłamać kawałek kryształu z krwi.\n\nMoże się przydać.

## Wydarzenie interaktywne [971108]: Post-Heishou Choice Development (ActionEvents_night-clean-up-re)
- plik gry: `ActionEvents_night-clean-up-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

425. [Wydarzenie [971108] — nazwa] 흑수 선택지 이후
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].name
   limit: do 50 znaków
   EN: Post-Heishou Choice Development
   PL: Po wyborze przy Heishou
426. [Wydarzenie [971108] — opis] 임무를 끝마친 흑수들이 흑수 선인에게 받은 묘환을 나눠주고 있다.\n\n"너희는 누구지? 본 적 없는 자들인데…"\n\n"새로 들어온 토끼들 아니겠습니까?"\n\n"…정체를 밝혀라."
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Their duties completed, the Heishous are handing out the Mao Boluses they received from the Heishou-Xianren.\n\n"And you, who are you? I haven't seen you around..."\n\n"Perhaps they're the newly-initiated Hares?"\n\n"... Identify yourselves."
   PL: Heishou, którzy skończyli zadanie, rozdają pigułki Mao otrzymane od Niebiańskiego Starszego Heishou.\n\n“Kim jesteście? Nie widziałem was wcześniej…”\n\n“Może to nowe zające?”\n\n“…Przedstawcie się.”
427. [Wydarzenie [971108] — opcja 1 — opcja wyboru] 신입이라고 말하며 묘각을 보여준다.\n<size=75%><color=#a16a3b>E.G.O 기프트「묘각」보유 시 선택 가능</color></size>
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#0].message
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Show them the Harestride and tell them you're new.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Harestride"</color></size>
   PL: Pokazać Zajęczy Krok jako nowi.\n<size=75%><color=#a16a3b>Dostępne, gdy masz E.G.O Gift “Zajęczy Krok”</color></size>
428. [Wydarzenie [971108] — opcja 1 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#0].messageDesc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [Wydarzenie [971108] — opcja 1 — wariant 1 — rezultat wyboru] 묘각을 보여주자, 흑수들은 순순히 묘환을 주고 자리를 떠났다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#0].result[#0]
   limit: do 130 znaków
   EN: Once they've seen the Harestride, the Heishous moved on, leaving a Mao Bolus with the Sinner.
   PL: Gdy pokazaliśmy Zajęczy Krok, Heishou bez sprzeciwu dali nam pigułkę Mao i odeszli.
430. [Wydarzenie [971108] — opcja 2 — opcja wyboru] 다른 곳에서 임무를 수행한 토끼라고 말한다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#1].message
   limit: do 120 znaków
   EN: Tell them you're a Hare returned from a duty elsewhere.
   PL: Powiedzieć, że jesteśmy zającami, które wróciły z zadania gdzie indziej.
431. [Wydarzenie [971108] — opcja 2 — podpowiedź efektu] 탐식 · 오만 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Pride Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
432. [Wydarzenie [971108] — opcja 3 — opcja wyboru] 지나가던 행인이라고 말한다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#2].message
   limit: do 120 znaków
   EN: Say that you're just passing by.
   PL: Powiedzieć, że jesteśmy przypadkowymi przechodniami.
433. [Wydarzenie [971108] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#2].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Wydarzenie [971108] — opcja 3 — wariant 1 — rezultat wyboru] 자연스럽게 흑수들을 지나쳐 자리에서 벗어났다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#2].result[#0]
   limit: do 120 znaków
   EN: We passed by the Heishous with nonchalance and left unscathed.
   PL: Jak gdyby nigdy nic minęliśmy Heishou i odeszliśmy.

## Wydarzenie interaktywne [971109]: Oddly Familiar Boombox (ActionEvents_night-clean-up-re)
- plik gry: `ActionEvents_night-clean-up-re.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

435. [Wydarzenie [971109] — nazwa] 어디선가 본 붐박스
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].name
   limit: do 40 znaków
   EN: Oddly Familiar Boombox
   PL: Skądś znajomy boombox
436. [Wydarzenie [971109] — opis] 대호수에서 본 것과 같은 복장의 중지 조직원들이 누군가를 찾듯이 길목을 막고 있다.\n\n그냥 지나갔다간 붙잡힐지도 모른다.\n\n주변을 살피자, 그들과 조금 떨어진 곳에 덩그러니 놓인 붐박스 하나를 찾을 수 있었다.\n\n저자들이 나타날 때마다 들려오는 음악 소리의 근원이 저 붐박스일까.\n\n그렇다면 저걸 다른 곳으로 옮겨서 틀어두면, 골목을 지키는 중지 조직원들을 유인할 수 있을지도 모른다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We see a group of the Middle's thugs blocking the path ahead, all donning the same attire as the ones we saw at the Great Lake.\n\nGoing right through them would risk a battle.\n\nLooking around, we find a lone boombox some distance from them.\n\nIs that the source of the raucous music that plays in the background whenever these thugs show up?\n\nPerhaps moving it somewhere else would bait the thugs away from the road with its music.
   PL: Członkowie Środkowego Palca, ubrani tak samo jak ci, których widzieliśmy nad Wielkim Jeziorem, blokują przejście, jakby kogoś szukali.\n\nJeśli spróbujemy po prostu przejść, mogą nas złapać.\n\nRozejrzawszy się, znaleźliśmy boombox stojący samotnie w pewnej odległości od nich.\n\nCzy to z niego płynie muzyka, która rozbrzmiewa za każdym razem, gdy się pojawiają?\n\nJeśli tak, to gdyby przenieść go gdzie indziej i włączyć, może dałoby się odciągnąć członków Środkowego Palca pilnujących zaułka.
437. [Wydarzenie [971109] — opcja 1 — opcja wyboru] 붐박스를 가져간다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#0].message
   limit: do 120 znaków
   EN: Take the Boombox.
   PL: Zabrać boombox.
438. [Wydarzenie [971109] — opcja 1 — podpowiedź efektu] 탐식 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Uderzenie)
439. [Wydarzenie [971109] — opcja 2 — opcja wyboru] 다른 길을 찾아 우회한다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#1].message
   limit: do 120 znaków
   EN: Take a different route.
   PL: Obejść inną drogą.
440. [Wydarzenie [971109] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Wydarzenie [971109] — opcja 2 — wariant 1 — rezultat wyboru] 굳이 저들이 막고 있는 길목을 지나갈 이유는 없다.\n\n조심히 자리를 빠져나와, 다른 길로 돌아갔다.
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#1].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is no reason for us to risk a battle by taking this route.\n\nWe quietly turned our course and moved on via another path.
   PL: Nie ma powodu przechodzić akurat drogą, którą blokują.\n\nOstrożnie wycofaliśmy się i poszliśmy inną drogą.

## Wydarzenie interaktywne [971051]: 971051 (ActionEvents_night-clean-up)
- plik gry: `ActionEvents_night-clean-up.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

442. [Wydarzenie [971051] — opis] 깊은 밤.\n\n달조차 떠오르지 않는 막힌 하늘 아래, 창밖에서 옥색의 빛이 들어온다.\n\n수감자와 대화를 나누던 중, 불현듯 무언가가 빛을 가렸다.\n\n경계하는 사이, 예리한 쇳소리와 함께 누군가 방안으로 들어와 날붙이를 휘둘렀다.\n\n다행히 무기를 꺼내든 수감자가 불청객의 공격을 막아냈다.\n\n일이 틀어졌다고 생각한걸까?\n\n상대는 묵묵히 우리를 바라보더니 어둑한 곳으로 달아나기 시작했다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971051].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The night deepens.\n\nJade light shines through the window under the stifling moonless night sky.\n\nAs I conversed with the Sinner, something seemed to block out the light all of a sudden.\n\nAs we stood there, wary, someone ran into the room and swung a bladed instrument at us.\n\nThankfully, a Sinner unsheathed a weapon to block the intruder's attack.\n\nThey must've decided that the mission was a failure.\n\nThe opponent stared at us in silence for a moment before fleeing the scene.
   PL: Głęboka noc.\n\nPod zasklepionym niebem, na które nie wschodzi nawet księżyc, przez okno wpada nefrytowe światło.\n\nGdy rozmawiałem z Grzesznikiem, coś nagle przesłoniło światło.\n\nNim zdążyliśmy się przygotować, z ostrym zgrzytem stali ktoś wpadł do pokoju i ciął ostrzem.\n\nNa szczęście Grzesznik dobył broni i odparł atak nieproszonego gościa.\n\nCzyżby uznał, że coś poszło nie tak?\n\nPrzeciwnik w milczeniu popatrzył na nas, po czym rzucił się do ucieczki w mrok.
443. [Wydarzenie [971051] — opcja 1 — opcja wyboru] 도망가는 것을 잡는다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971051].options[#0].message
   limit: do 120 znaków
   EN: Pursue the fleeing intruder.
   PL: Złapać uciekiniera.
444. [Wydarzenie [971051] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971051].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Pride Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
445. [Wydarzenie [971051] — opcja 2 — opcja wyboru] 도망가는 것을 지켜만 본다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971051].options[#1].message
   limit: do 120 znaków
   EN: Just watch the intruder run away.
   PL: Tylko patrzeć, jak ucieka.

## Wydarzenie interaktywne [971052]: 971052 (ActionEvents_night-clean-up)
- plik gry: `ActionEvents_night-clean-up.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

446. [Wydarzenie [971052] — opis] 먼 곳에서 중지의 일원들이 모여 이야기를 나누고 있다.\n\n아무래도 앙갚음 장부에 있는 원한 대상을 찾고 있는 듯 보인다.\n\n가까이 다가가자 우리를 붙잡고 사진 하나를 보여준다.\n\n"너희 이렇게 생긴 놈 본 적 없어?"
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We notice henchmen of the Middle standing in the distance, discussing something.\n\nIt is likely that they are searching for a target who happened to get themselves written up in their Book of Vengeance.\n\nUpon our approach, they stop us in our tracks and show us a picture.\n\n"Seen a guy like this before?"
   PL: W oddali zebrali się członkowie Środkowego Palca i o czymś rozmawiają.\n\nWygląda na to, że szukają kogoś wpisanego do Księgi zemsty.\n\nGdy podchodzimy bliżej, zatrzymują nas i pokazują zdjęcie.\n\n“Widzieliście takiego gościa?”
447. [Wydarzenie [971052] — opcja 1 — opcja wyboru] 본 적 있는 것 같다고 말한다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].options[#0].message
   limit: do 120 znaków
   EN: Say "I think I've seen him before".
   PL: Powiedzieć, że chyba go widziałem.
448. [Wydarzenie [971052] — opcja 1 — podpowiedź efektu] 탐식 · 오만 · 질투 유리 판정 진행 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony, Pride, & Envy Advantage check to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Uderzenie)
449. [Wydarzenie [971052] — opcja 2 — opcja wyboru] 모르는 얼굴이라고 말한다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].options[#1].message
   limit: do 120 znaków
   EN: Say "Nope, never seen him before."
   PL: Powiedzieć, że nie znam tej twarzy.
450. [Wydarzenie [971052] — opcja 2 — wariant 1 — rezultat wyboru] 전혀 모르는 눈치로 멀뚱멀뚱 서 있자, 중지는 순순히 우리를 보내주었다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].options[#1].result[#0]
   limit: do 130 znaków
   EN: We stared back at them with blank, innocent eyes until they decided to let us go without trouble.
   PL: Stanęliśmy z niewinną miną, jakbyśmy nic nie wiedzieli, i Środkowy Palec bez oporu nas puścił.

## Wydarzenie interaktywne [971053]: 971053 (ActionEvents_night-clean-up)
- plik gry: `ActionEvents_night-clean-up.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

451. [Wydarzenie [971053] — opis] 어두운 실내.\n\n삿갓을 쓴 검은 복장의 사람들이 모여있다.\n\n그들은 누군가의 침입을 대비하듯 준비에 만전을 기하고 있다.\n\n"오늘 주군을 노리는 자가 있다는 정보를 입수했다."\n\n"예비조는 이곳에서 다음 명령을 기다린다."\n\n"임무조는 적의 침입 경로로 가 사전 작업을 실시하지."\n\n"각자 배정받은 조에 따라 움직이도록."
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971053].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We come across a dark interior.\n\nPeople dressed in dark clothes are standing in a group. They are all wearing bamboo hats.\n\nIt seems that this group is expecting enemies; they are busily preparing for something.\n\n"We have intercepted intelligence that someone will be going after our lord tonight."\n\n"Backup team, stay here and wait for your next order."\n\n"Operation team, head to the enemy infiltration points and prepare for their arrival."\n\n"You all know your missions. Stick to them."
   PL: Ciemne wnętrze.\n\nZebrali się tu ludzie w czarnych strojach i bambusowych kapeluszach.\n\nPrzygotowują się starannie, jakby spodziewali się czyjegoś wtargnięcia.\n\n“Mamy informację, że ktoś czyha dziś na naszego pana.”\n\n“Oddział rezerwowy czeka tutaj na dalsze rozkazy.”\n\n“Oddział operacyjny rusza na trasę wtargnięcia wroga i wszystko przygotowuje.”\n\n“Każdy działa zgodnie z przydziałem.”
452. [Wydarzenie [971053] — opcja 1 — opcja wyboru] 명령을 기다린다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971053].options[#0].message
   limit: do 120 znaków
   EN: Await orders.
   PL: Czekać na rozkazy.
453. [Wydarzenie [971053] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971053].options[#0].messageDesc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Wydarzenie [971053] — opcja 2 — opcja wyboru] 임무조를 따라간다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971053].options[#1].message
   limit: do 120 znaków
   EN: Follow the Operation team.
   PL: Pójść za oddziałem operacyjnym.
455. [Wydarzenie [971053] — opcja 2 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971053].options[#1].messageDesc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971054]: 971054 (ActionEvents_night-clean-up)
- plik gry: `ActionEvents_night-clean-up.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

456. [Wydarzenie [971054] — opis] 시간을 확인할 수 없는 어두운 밤.\n\n조사를 위해 버스에서 내려 어느정도 걷던 중 수상한 진동이 느껴진다.\n\n진원으로 시선을 돌리니, 멀리서 부터 붉은빛을 점멸하며 청소부들이 파도처럼 몰려오고 있다.\n\n그것들이 지나간 자리는 깨끗하게 청소될 것이다.\n\n망설이는 사이, 청소부들이 점점 가까워지고 있다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It is that hour of the night when it becomes impossible to guess the time.\n\nWe'd gotten off the bus for some reconnaissance when I sense a sudden, ominous tremor.\n\nI turn to face the origin of the tremor, only to see a massive flood of Sweepers rushing toward us, blinking with their red lights.\n\nThey will sweep everything clean in their wake.\n\nThe longer we hesitate, the closer they're getting.
   PL: Ciemna noc, w której nie sposób określić godziny.\n\nWysiedliśmy z autobusu na zwiad i po krótkim marszu poczułem podejrzane drżenie.\n\nGdy spojrzałem w stronę jego źródła, zobaczyłem Zamiataczy, którzy migając czerwonymi światłami, nadciągali z oddali niczym fala.\n\nTam, którędy przejdą, wszystko zostanie wyczyszczone do cna.\n\nGdy się wahamy, Zamiatacze są coraz bliżej.
457. [Wydarzenie [971054] — opcja 1 — opcja wyboru] 가까운 거처로 숨는다
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#0].message
   limit: do 120 znaków
   EN: Find a nearby shelter.
   PL: Schować się w pobliskiej kryjówce
458. [Wydarzenie [971054] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#0].messageDesc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Wydarzenie [971054] — opcja 2 — opcja wyboru] 전속력으로 버스로 돌아간다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#1].message
   limit: do 120 znaków
   EN: Run for the bus.
   PL: Biec co sił z powrotem do autobusu.
460. [Wydarzenie [971054] — opcja 2 — podpowiedź efektu] 50% 확률로 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#1].messageDesc
   limit: do 120 znaków
   EN: 50% chance to begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: 50% szansy na walkę. Po zwycięstwie otrzymujesz E.G.O Gift (uniwersalny)
461. [Wydarzenie [971054] — opcja 2 — wariant 1 — rezultat wyboru] 전속력으로 메피스토펠레스를 향해 달려 간신히 모든 수감자가 안으로 들어갈 수 있었다.\n\n문이 닫힌 직후, 거대한 청소부의 파도가 창밖으로 지나간다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only by sprinting back to Mephistopheles do we make it all inside.\n\nThe relentless wave of Sweepers passes by moments after we close the door behind us.
   PL: Pędząc co sił do Mephistophelesa, ledwo zdążyliśmy wpuścić do środka wszystkich Grzeszników.\n\nTuż po zamknięciu drzwi za oknem przetoczyła się ogromna fala Zamiataczy.
462. [Wydarzenie [971054] — opcja 2 — wariant 2 — rezultat wyboru] 전속력으로 버스를 향해 달려갔다. 하지만 한 걸음이 모자랐다.\n\n뒤를 돌아볼 새도 없이, 몰려오는 것들이 온 시야를 집어삼켰다.
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#1].result[#1]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We sprint back to Mephistopheles, but it seems that we were a second too late.\n\nWe do not even have the time to turn around before the swarm overwhelmed us.
   PL: Pobiegliśmy co sił do autobusu. Zabrakło jednak jednego kroku.\n\nNim zdążyliśmy się obejrzeć, nadciągająca masa pochłonęła wszystko, co było w zasięgu wzroku.

## Wydarzenie interaktywne [10511]: Factory Laborer (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

463. [Wydarzenie [10511] — nazwa] 공장 노동자
   źródło: ActionEvents_tkt.json :: dataList[id=10511].name
   limit: do 40 znaków
   EN: Factory Laborer
   PL: Robotnik fabryczny
464. [Wydarzenie [10511] — opis] 바쁘게 돌아가는 어느 시계 공장.\n\n"!@#$!#$#!$@#$!$#@$."\n\n번쩍이는 구두에 빳빳한 양복을 차려입은 공장주가 기름때 묻은 작업복 입은 직원들한테 고래고래 소리 지른다.\n\n그러다 갑자기 무언가를 보더니, 한 직원에게 다가가 쌍심지를 켜고 화를 내기 시작했다.\n\n일하기에도 정신없던 직원은 잔뜩 당황해 무언가 말하려 하지만, 너무 느린 나머지 입을 떼는 것조차 한세월이 걸린다.\n\n답답해 죽겠다는 듯, 공장주가 녹음기까지 꺼내 자기 목소리를 들려주지만, 소통이 되질 않는다.\n\n"방금 카메라를 확인해 보니 2시간을 잤더군. 할 말이 있나?"\n\n"공… … … … … …"\n\n"… … 장… … … …"\n\n"좀 빨리빨리 말해보게!"\n\n이 상황을 해결할 정보가 주변에 있지 않을까?
   źródło: ActionEvents_tkt.json :: dataList[id=10511].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just another busy, busy watch factory.\n\n"!@#$!#$#!$@#$!$#@$."\n\nA man in shiny dress shoes and a clean set of suit, clearly the factory's owner, is shouting at his employees in dirty, oil-gunked work clothes.\n\nSomething seems to catch his eye, causing him to glare at one of the employees and scream with anger.\n\nThe employee, who is already occupied with his work, gets flustered and tries to say something. But it takes him ages to even open his mouth.\n\nThe owner pulls out a recorder in a frustrated attempt to communicate, but it doesn't help.\n\n"I just checked the security camera. You've been napping for two whole hours! Explain yourself."\n\n"F… … … a… … …"\n\n"… … c… … … t…"\n\n"Can't you speak any faster, man?!"\n\nMaybe there's something around here to resolve this situation?
   PL: Pewna fabryka zegarów pracuje pełną parą.\n\n“!@#$!#$#!$@#$!$#@$.”\n\nWłaściciel fabryki w lśniących butach i sztywnym garniturze wrzeszczy na pracowników w umorusanych smarem kombinezonach.\n\nNagle coś zauważa, podchodzi do jednego z pracowników i wpada w szał.\n\nPracownik, i tak oszołomiony robotą, próbuje coś powiedzieć, ale jest tak powolny, że samo otwarcie ust zajmuje mu wieki.\n\nWłaściciel, jakby zaraz miał umrzeć z irytacji, wyjmuje nawet dyktafon i puszcza mu własny głos, ale porozumieć się nie sposób.\n\n“Właśnie sprawdziłem kamery. Przespałeś dwie godziny. Masz coś do powiedzenia?”\n\n“Pro… … … … … …”\n\n“… … szę… … … …”\n\n“Mówże szybciej!”\n\nMoże gdzieś w pobliżu są informacje, które pomogą rozwiązać tę sytuację?
465. [Wydarzenie [10511] — opcja 1 — opcja wyboru] 공장을 전체적으로 살펴본다.
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#0].message
   limit: do 120 znaków
   EN: Take a general, sweeping look around the factory.
   PL: Rozejrzeć się po całej fabryce.
466. [Wydarzenie [10511] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Pride Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Drżenie)
467. [Wydarzenie [10511] — opcja 2 — opcja wyboru] 공장주와 직원을 면밀히 살펴본다.
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#1].message
   limit: do 120 znaków
   EN: Take a closer look at the factory owner and the employee.
   PL: Dokładnie przyjrzeć się właścicielowi i pracownikowi.
468. [Wydarzenie [10511] — opcja 2 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

## Wydarzenie interaktywne [10512]: T Corp. Tax Collection (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

469. [Wydarzenie [10512] — nazwa] T사 세금 징수
   źródło: ActionEvents_tkt.json :: dataList[id=10512].name
   limit: do 40 znaków
   EN: T Corp. Tax Collection
   PL: Pobór podatków T Corp.
470. [Wydarzenie [10512] — opis] T사 거리, 시간 징수자가 한 사람을 붙잡고 세금을 징수하고 있다.\n\n"납부는 시간으로 하십니까? 아니면 돈으로 하십니까?"\n\n"그러니까… 저희는 시간세를 다 냈다니까요! 거기다가 3억 안이라니…"\n\n"기부 증여세로 인해 발생한 시간세입니다."\n\n"설마 저번에 뒷골목 아이들에게 나눠준 시간 때문에 이러는 거예요?"\n\n"300시간을 기부했을 뿐인데, 3억 안을 시간세로 내야 하는 건 이상하잖아요!"\n\n"T사의 징세 계산은 언제나 정확합니다."\n\n시간 징수자가 제압을 위해 시민에게 성큼성큼 다가간다.
   źródło: ActionEvents_tkt.json :: dataList[id=10512].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You find yourself at a random T Corp. street. A Collection Staff is collecting taxes from a citizen.\n\n"Will you be making your payments in time, or in cash?"\n\n"Like I said, we already paid our Time Taxes in full! Besides, three-hundred-million Ahn? That's absurd...!"\n\n"The records state that you have accrued additional Time Tax responsibilities due to the donation gift tax."\n\n"No way. Is this because I gave away my time to those kids in the Backstreets?"\n\n"I only gave them three hundred hours, so how the hell does that suddenly snowball into a three-hundred-million Ahn in taxes?! That doesn't make any sense!"\n\n"Tax calculations in T Corp. are always exceptionally accurate."\n\nThe Time Collector strides toward the citizen to neutralize them.
   PL: Na ulicy T Corp. poborca czasu zatrzymał pewnego człowieka i ściąga od niego podatek.\n\n“Płaci pan czasem czy pieniędzmi?”\n\n“Mówię przecież… zapłaciliśmy cały podatek od czasu! A do tego trzysta milionów ahn…”\n\n“To podatek od czasu naliczony z tytułu podatku od darowizny.”\n\n“Chyba nie chodzi o ten czas, który niedawno rozdałem dzieciom z Zaułków?”\n\n“Podarowałem raptem trzysta godzin, a mam zapłacić trzysta milionów ahn podatku od czasu? To chore!”\n\n“Wyliczenia podatkowe T Corp. są zawsze dokładne.”\n\nPoborca czasu wielkimi krokami podchodzi do obywatela, żeby go obezwładnić.
471. [Wydarzenie [10512] — opcja 1 — opcja wyboru] 말을 건다.
   źródło: ActionEvents_tkt.json :: dataList[id=10512].options[#0].message
   limit: do 120 znaków
   EN: Talk to them.
   PL: Zagadnąć.
472. [Wydarzenie [10512] — opcja 1 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10512].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
473. [Wydarzenie [10512] — opcja 2 — opcja wyboru] 지나친다.
   źródło: ActionEvents_tkt.json :: dataList[id=10512].options[#1].message
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Wydarzenie [10512] — opcja 2 — wariant 1 — rezultat wyboru] 징수소에서 잘 이야기하는 수밖에 없어 보인다.\n\n직접 나선다고 변하는 건 없다.\n\n문득, 이 생각이 T사를 이렇게 만든 거라는 생각에 말을 걸어보려 했지만…\n\n이미 시민은 가진 시간을 빼앗기고 한없이 느려졌다.
   źródło: ActionEvents_tkt.json :: dataList[id=10512].options[#1].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looks like he'll have to defend himself somehow at the Collections Office.\n\nIt's not like you can change anything by stepping in.\n\n... You suddenly come to a realization that this is the kind of thought that transformed T Corp. to a place like this. You whip around and try to intervene...\n\n... But the Time Collector had already extracted time from the citizen, slowing him to a crawl.
   PL: Wygląda na to, że zostaje mu tylko dogadać się w urzędzie poboru.\n\nNasze wtrącanie się niczego nie zmieni.\n\nNagle dotarło do mnie, że to właśnie takie myślenie uczyniło T Corp. tym, czym jest, więc chciałem go zagadnąć, ale…\n\nobywatelowi już odebrano cały czas, jaki miał, i stał się bezgranicznie powolny.

## Wydarzenie interaktywne [10513]: Streets of T Corp. (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

475. [Wydarzenie [10513] — nazwa] T사 거리
   źródło: ActionEvents_tkt.json :: dataList[id=10513].name
   limit: do 40 znaków
   EN: Streets of T Corp.
   PL: Ulica T Corp.
476. [Wydarzenie [10513] — opis] 저마다 다른 시간을 가진 사람들이 느리고 빠르게 말하고, 행동한다.\n\n그 어긋남에서 오는 기이한 소리가 거리를 불균형으로 가득 채운다.\n\n그때, 시계를 바라보는 두 사람이 시야를 스쳐 간다.\n\n부유해 보이는 청년은 시간이 많아 보이는데도 바쁜 걸음으로 거리 쪽으로 향하고\n\n노인으로 보이는 사람은 시간이 부족해 보이는데도 여유로운 표정으로 골목길로 들어선다.\n\n누구를 따라가 볼까?
   źródło: ActionEvents_tkt.json :: dataList[id=10513].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: People from all walks of life, all with different hours to spend in a given day, speak and move about in varying speeds.\n\nThe sound coming from this odd inequality fills the street with incongruence.\n\nTwo people catch your attention in that chaos.\n\nA rich-looking youth, despite his apparent time affluence, is walking in a brisk pace toward the streets...\n\n... and a poor-looking old man, despite his apparent time poverty, is slowly walking into an alley with a leisurely look on his face.\n\nWho to follow?
   PL: Ludzie, z których każdy ma inny czas, mówią i poruszają się to wolno, to szybko.\n\nDziwaczne dźwięki biorące się z tego rozjechania wypełniają ulicę nierównowagą.\n\nWtedy przed oczami przemykają mi dwie osoby wpatrzone w zegarki.\n\nZamożnie wyglądający młodzieniec, choć zdaje się mieć mnóstwo czasu, śpieszy w stronę ulicy,\n\na ktoś, kto wygląda na starca, choć czasu ma chyba niewiele, ze spokojną miną skręca w zaułek.\n\nZa kim pójść?
477. [Wydarzenie [10513] — opcja 1 — opcja wyboru] 청년을 따라가본다.
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#0].message
   limit: do 120 znaków
   EN: Follow the youth.
   PL: Pójść za młodzieńcem.
478. [Wydarzenie [10513] — opcja 1 — podpowiedź efektu] 오만 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
479. [Wydarzenie [10513] — opcja 2 — opcja wyboru] 노인을 따라가본다.
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#1].message
   limit: do 120 znaków
   EN: Follow the old man.
   PL: Pójść za starcem.
480. [Wydarzenie [10513] — opcja 2 — podpowiedź efektu] 나태 · 색욕 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Lust Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Drżenie)
481. [Wydarzenie [10513] — opcja 3 — opcja wyboru] 누구도 쫓아가지 않는다.
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#2].message
   limit: do 120 znaków
   EN: Don't follow anyone.
   PL: Nie iść za nikim.
482. [Wydarzenie [10513] — opcja 3 — wariant 1 — rezultat wyboru] 저들은 저들의 시간을 보내고 있을 뿐이다.\n\n그럼 우리도 저 사람들을 쫓아가지 말고, 우리의 시간을 보내야지.\n\n불공평한 시간에 대해 생각하며 거리를 걸었다.
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#2].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They're just two people minding their own business, spending their own time as they see fit.\n\nWhy go after them? Let's just spend our time as we see fit.\n\nYou continue down the street, your head brimming with thoughts of time inequality.
   PL: Oni po prostu spędzają swój czas.\n\nTo i my nie będziemy za nimi chodzić, tylko spędzimy swój.\n\nSzedłem ulicą, myśląc o niesprawiedliwym czasie.

## Wydarzenie interaktywne [10514]: Yurodiviye Hideout (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

483. [Wydarzenie [10514] — nazwa] 유로지비 아지트
   źródło: ActionEvents_tkt.json :: dataList[id=10514].name
   limit: do 40 znaków
   EN: Yurodiviye Hideout
   PL: Kryjówka Jurodiwych
484. [Wydarzenie [10514] — opis] 유로지비들의 비밀 아지트. 그곳에서는 성자가 전해준 글을 한 활동단원이 열심히 낭독하고 있다.\n\n"우리는 이제 공장주, 유산계급, 그리고 날개의 부품이 되었다."\n\n"적나라한 이해관계, 무정한 금전 관계 이외에 도시의 사람들 사이, 다른 어떤 관계가 남았는가?"\n\n"그러니 우리는 차가운 동전 대신, 서로 필요한 따스한 것을 교환하여 서로를 이해하고, 끝없이 나눌 것이다!"\n\n"둥지의 법은 가진 자의 안전을 위한 부산물이자, 가지지 못한 자를 지배할 족쇄에 불과하지 않은가?"\n\n"그렇다면 우리는 둥지의 법을 거스르고, 가지지 못한 자의 분노를 보여줄 것이다!"\n\n"유로지비가 끝에 잃을 것이라고는 사슬뿐이요, 얻을 것은 배곯는 일 하나 없는 세상이다!"\n\n그 순간, 낭독하던 활동단원이 우리를 가리켰다.\n\n뭐라도 반응하지 않으면 안 될 것 같다.
   źródło: ActionEvents_tkt.json :: dataList[id=10514].desc
   limit: do 1180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A secret hideout of the Yurodiviye. A Yurodivy is fervently reciting the texts given to them by the Saint.\n\n"We have become nothing but cogs in a machine that exists solely for the industrialists, the bourgeoisie, and the Wings."\n\n"What else, what other human relation remains among the Citizens but the narrow self-interest and heartless bonds created by capital?\n\n"Thus, we shall cast aside the cold, unfeeling metal we call coin; instead, we shall trade our warmth with one another based on our needs!"\n\n"To the haves, the laws of the Nests are shields that protect their privileges; yet, to the have-nots, they are chains that shackle us!"\n\n"Then we shall defy the laws of the Nest! We shall show them the wrath of the have-nots!"\n\n"All that the Yurodiviye have to lose is our chains; all that we have to gain is a world without hunger!"\n\nThe Yurodivy suddenly points in our direction.\n\nLooks like we're going to have to say something.
   PL: Tajna kryjówka Jurodiwych. Jeden z aktywistów żarliwie odczytuje tam tekst przekazany przez świętego.\n\n“Staliśmy się trybikami fabrykantów, klas posiadających i Skrzydeł.”\n\n“Jakaż inna więź została między ludźmi Miasta prócz nagiego interesu i bezdusznej gotówki?”\n\n“Dlatego zamiast zimnych monet będziemy wymieniać ciepło, którego sobie nawzajem potrzebujemy, by się rozumieć i dzielić się bez końca!”\n\n“Czyż prawo Gniazda nie jest jedynie produktem ubocznym bezpieczeństwa posiadaczy i kajdanami, którymi mają władać nad tymi, którzy nie mają nic?”\n\n“A zatem sprzeciwimy się prawu Gniazda i pokażemy gniew tych, którzy nie mają nic!”\n\n“Jurodiwi nie mają nic do stracenia prócz swych kajdan, a do zdobycia mają świat, w którym nikt nie chodzi głodny!”\n\nW tej chwili czytający aktywista wskazał na nas.\n\nChyba trzeba jakoś zareagować.
485. [Wydarzenie [10514] — opcja 1 — opcja wyboru] 도, 도시의 유로지비여, 단결하라!
   źródło: ActionEvents_tkt.json :: dataList[id=10514].options[#0].message
   limit: do 120 znaków
   EN: T-the Yurodiviye of the City, Unite!
   PL: J-Jurodiwi Miasta, łączcie się!
486. [Wydarzenie [10514] — opcja 1 — podpowiedź efektu] 분노 · 질투 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10514].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Envy & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
487. [Wydarzenie [10514] — opcja 2 — opcja wyboru] 좋은 생각이지만, 제대로 실행될 리 없어.
   źródło: ActionEvents_tkt.json :: dataList[id=10514].options[#1].message
   limit: do 120 znaków
   EN: I like the idea, but there's no way it'll work right.
   PL: Dobry pomysł, ale nie ma szans, żeby się udał.
488. [Wydarzenie [10514] — opcja 2 — wariant 1 — rezultat wyboru] 수감자의 말에 주변의 분위기가 싸늘하게 굳는다.\n\n대장으로 보이는 활동단원이 문을 가리키며 나가라 눈짓한다.\n\n화를 입기 전에, 빠르게 아지트에서 빠져나갔다.
   źródło: ActionEvents_tkt.json :: dataList[id=10514].options[#1].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As soon as the Sinner finishes speaking, the room immediately falls cold and silent.\n\nThe Yurodivy who appears to be their leader points at the door and motions you to leave.\n\nYou leave the place before something happens.
   PL: Po słowach Grzesznika atmosfera dookoła lodowacieje.\n\nAktywista, który wygląda na przywódcę, wskazuje drzwi i daje znak, żebyśmy wyszli.\n\nZanim spotkało nas coś złego, szybko wynieśliśmy się z kryjówki.

## Wydarzenie interaktywne [10515]: The Timekilling Scene (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

489. [Wydarzenie [10515] — nazwa] 시간살인현장
   źródło: ActionEvents_tkt.json :: dataList[id=10515].name
   limit: do 40 znaków
   EN: The Timekilling Scene
   PL: Miejsce zabójstwa czasu
490. [Wydarzenie [10515] — opis] 시간 살인마에게 당해 멈춰버린 피해자가 있다.\n\n시공간 전위 중첩 현상 때문에 만지는 것조차 불가능하다.\n\n이 사람을 도울 방법이 없을까?
   źródło: ActionEvents_tkt.json :: dataList[id=10515].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a victim of the Time Ripper.\n\nYou can't even touch them thanks to the spatio-temporal displacement superposition phenomenon.\n\nIs there anything you can do here to help?
   PL: Jest tu ofiara, która zastygła w bezruchu po ataku Rozpruwacza Czasu.\n\nZ powodu nakładania się przesunięć czasoprzestrzennych nie da się jej nawet dotknąć.\n\nCzy da się jakoś pomóc temu człowiekowi?
491. [Wydarzenie [10515] — opcja 1 — opcja wyboru] 돕는다.
   źródło: ActionEvents_tkt.json :: dataList[id=10515].options[#0].message
   limit: do 120 znaków
   EN: Try to help.
   PL: Pomóc.
492. [Wydarzenie [10515] — opcja 1 — podpowiedź efektu] 나태 · 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10515].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
493. [Wydarzenie [10515] — opcja 2 — opcja wyboru] 무시한다.
   źródło: ActionEvents_tkt.json :: dataList[id=10515].options[#1].message
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Wydarzenie [10515] — opcja 2 — wariant 1 — rezultat wyboru] 시간 살인마를 쫓아야 한다.\n\n이곳에서 낭비할 시간은 없다.
   źródło: ActionEvents_tkt.json :: dataList[id=10515].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You have to go after the Time Ripper.\n\nNo time to waste.
   PL: Musimy ścigać Rozpruwacza Czasu.\n\nNie ma czasu do stracenia.

## Wydarzenie interaktywne [910901]: Timekilling Time Dungeon Renewal Starting Point (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

495. [Wydarzenie [910901] — nazwa] 시살시 던전 리뉴얼 시작점
   źródło: ActionEvents_tkt.json :: dataList[id=910901].name
   limit: do 70 znaków
   EN: Timekilling Time Dungeon Renewal Starting Point
   PL: Czas zabijania czasu: odnowiony loch, punkt startowy
496. [Wydarzenie [910901] — opis] T사 골목을 닮은 심상 던전 안으로 들어왔다.\n\n오가는 행인들 사이, 빛을 그대로 간직한 자판기가 멀지 않은 곳에 보인다.\n\n색을 빼앗긴 거리여서 그럴까?\n\n주변에서 쏟아지는 빛이 더욱 강렬하게 마음속을 파고든다.\n\n빛을 따라 걷다보니 자판기 앞에 다다랐다.\n\n주변을 다시 둘러보지만 여전히 다른 행인들은 위화감을 느끼지 못하는 것 같다.\n\n자판기에는 여러 버튼들이 늘어서 있다.\n\n어떻게 할까?
   źródło: ActionEvents_tkt.json :: dataList[id=910901].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We enter the Dungeon of the Fathoms. It resembles a T Corp. street.\n\nPast the crowds of busy passers-by, we notice the glowing vending machine nearby.\n\nWith the streets completely devoid of color...\n\n... the vending machine's light seems to resonate much more vibrantly with our heart.\n\nLooking around, the other passers-by don't seem to notice anything unusual.\n\nWe see rows of buttons on the vending machine.\n\nWhat should we do?
   PL: Weszliśmy do lochu wyobrażeń przypominającego zaułek T Corp.\n\nNiedaleko, wśród przechodzących ludzi, widać automat z napojami, który zachował swoje światło.\n\nMoże dlatego, że ulicy odebrano kolory?\n\nŚwiatło bijące z automatu wdziera się w serce jeszcze mocniej.\n\nIdąc za światłem, dotarliśmy do automatu.\n\nZnów rozglądam się dookoła, ale inni przechodnie wciąż chyba nie czują nic dziwnego.\n\nNa automacie ciągnie się rząd przycisków.\n\nCo robimy?
497. [Wydarzenie [910901] — opcja 1 — opcja wyboru] 제일 윗열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#0].message
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Wydarzenie [910901] — opcja 1 — podpowiedź efektu] 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Tremor E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Drżenie)
499. [Wydarzenie [910901] — opcja 1 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.\n\n시간 살인 시간의 진실까지 얼마 남지 않았다.\n\n이 사건이 어떤 끝을 맺게 될지 아직 모르지만,\n\n우리는 충만한 빛을 이정표 삼아 앞으로 향하기로 했다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We pick up the E.G.O Gift that dropped from the vending machine with a clunk.\n\nWe're <i>this</i> close to unveiling the truth of the Timekilling Time.\n\nWe don't exactly know how this case will end...\n\n... but we decide to forge on, the brilliance our guiding light.
   PL: Automat z łoskotem wypluł E.G.O Gift, a ja go podniosłem.\n\nDo prawdy o Czasie zabijania czasu zostało już niewiele.\n\nNie wiemy jeszcze, jak skończy się ta sprawa,\n\nale postanowiliśmy iść naprzód, kierując się tym pełnym światłem jak drogowskazem.
500. [Wydarzenie [910901] — opcja 2 — opcja wyboru] 중간 열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#1].message
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Wydarzenie [910901] — opcja 2 — podpowiedź efektu] 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#1].messageDesc
   (powtórzenie elementu 498 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Wydarzenie [910901] — opcja 2 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.\n\n시간 살인 시간의 진실까지 얼마 남지 않았다.\n\n이 사건이 어떤 끝을 맺게 될지 아직 모르지만,\n\n우리는 충만한 빛을 이정표 삼아 앞으로 향하기로 했다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#1].result[#0]
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Wydarzenie [910901] — opcja 3 — opcja wyboru] 제일 아랫열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#2].message
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Wydarzenie [910901] — opcja 3 — podpowiedź efektu] 범용 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#2].messageDesc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Wydarzenie [910901] — opcja 3 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.\n\n시간 살인 시간의 진실까지 얼마 남지 않았다.\n\n이 사건이 어떤 끝을 맺게 될지 아직 모르지만,\n\n우리는 충만한 빛을 이정표 삼아 앞으로 향하기로 했다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#2].result[#0]
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [910902]: Timekilling Time Dungeon Renewal Fusion (ActionEvents_tkt)
- plik gry: `ActionEvents_tkt.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

506. [Wydarzenie [910902] — nazwa] 시살시 던전 리뉴얼 합성
   źródło: ActionEvents_tkt.json :: dataList[id=910902].name
   limit: do 60 znaków
   EN: Timekilling Time Dungeon Renewal Fusion
   PL: Czas zabijania czasu: odnowiony loch, fuzja
507. [Wydarzenie [910902] — opis] 익숙한 쉼터의 모습이다.\n\n입구는 잠겨있고 유리문에 무언가가 붙어있다.\n\n'죄송합니다. 주인장의 사정으로 금일은 영업하지 않습니다.'\n\n'대신 합성 장치는 이용 가능하오니, 합성을 이용하실 고객님께서는 입구 옆에 있는 장치를 사용해주시면 대단히 감사드리겠습니다!'\n\n어떻게 할까?
   źródło: ActionEvents_tkt.json :: dataList[id=910902].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Wydarzenie [910902] — opcja 1 — opcja wyboru] 은빛 시계 케이스와 에칭 시계침을 넣어본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#0].message
   limit: do 120 znaków
   EN: Try putting in Silver Watch Case and Etched Clock Hands.
   PL: Włożyć Srebrną Kopertę Zegarka i Grawerowaną Wskazówkę.
509. [Wydarzenie [910902] — opcja 1 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#0].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Wydarzenie [910902] — opcja 2 — opcja wyboru] 은빛 시계 케이스와 녹슨 시계침을 넣어본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#1].message
   limit: do 120 znaków
   EN: Try putting in Silver Watch Case and Rusted Clock Hands.
   PL: Włożyć Srebrną Kopertę Zegarka i Zardzewiałą Wskazówkę.
511. [Wydarzenie [910902] — opcja 2 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#1].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Wydarzenie [910902] — opcja 3 — opcja wyboru] 빛바랜 시계 케이스와 에칭 시계침을 넣어본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#2].message
   limit: do 120 znaków
   EN: Try putting in Faded Watch Case and Etched Clock Hands.
   PL: Włożyć Wyblakłą Kopertę Zegarka i Grawerowaną Wskazówkę.
513. [Wydarzenie [910902] — opcja 3 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#2].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Wydarzenie [910902] — opcja 4 — opcja wyboru] 빛바랜 시계 케이스와 녹슨 시계침을 넣어본다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#3].message
   limit: do 120 znaków
   EN: Try putting in Faded Watch Case and Rusted Clock Hands.
   PL: Włożyć Wyblakłą Kopertę Zegarka i Zardzewiałą Wskazówkę.
515. [Wydarzenie [910902] — opcja 4 — wariant 1 — rezultat wyboru] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#3].result[#0]
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Wydarzenie [910902] — opcja 5 — opcja wyboru] 마땅히 넣을 만한 게 없다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#4].message
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Wydarzenie [910902] — opcja 5 — wariant 1 — rezultat wyboru] 마땅히 넣을 만한 E.G.O 기프트가 없어보인다.\n\n아쉬움을 뒤로 하고 마저 가던 길로 이동했다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#4].result[#0]
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971104]: LCE Recovers The Ring's Artwork (ActionEvents_twth)
- plik gry: `ActionEvents_twth.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

518. [Wydarzenie [971104] — nazwa] 약지 작품 수거한 LCE 팀원들
   źródło: ActionEvents_twth.json :: dataList[id=971104].name
   limit: do 50 znaków
   EN: LCE Recovers The Ring's Artwork
   PL: LCE odzyskuje dzieła Serdecznego Palca
519. [Wydarzenie [971104] — opis] LCE의 연구원들이 거미집에서 수거한 물품들을 들고 바쁘게 돌아다니고 있다.\n\n그 중 눈에 익은 것이 보여 그 주위를 기웃거리고 있자, 한 연구원이 다가와 말을 걸었다.\n\n“아, 그쪽에 쌓여있는 건 이번에 약지의 갤러리로 보이는 곳에서 가져온 샘플입니다. 성분 분석은 다 끝낸 것들이라 필요하시다면 가져가셔도 됩니다.”\n\n어떻게 할까?
   źródło: ActionEvents_twth.json :: dataList[id=971104].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Researchers of the LCE are running about busily, each carrying various items recovered from the House of Spiders in their hands.\n\nRecognizing something from the pile, we stood around gawking at the item—until one of the researchers finally decided to talk to us.\n\n"Oh, those are samples taken from the Corridor that looked like the Ring's gallery. We're done with the component analysis, so feel free to take them."\n\nWhat should we do?
   PL: Badacze LCE krzątają się, nosząc przedmioty zebrane w Domu Pająków.\n\nGdy zauważyliśmy wśród nich coś znajomego i zaczęliśmy się tam kręcić, podszedł jeden z badaczy i nas zagadnął.\n\n“Ach, to, co tam leży, to próbki przyniesione tym razem z miejsca, które wygląda na galerię Serdecznego Palca. Analizę składu już skończyliśmy, więc jeśli są państwu potrzebne, można je zabrać.”\n\nCo zrobić?
520. [Wydarzenie [971104] — opcja 1 — opcja wyboru] 뼈와 근육으로 되어있는 무언가를 집는다.
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#0].message
   limit: do 120 znaków
   EN: Grab something made of bones and musculature.
   PL: Wziąć coś złożonego z kości i mięśni.
521. [Wydarzenie [971104] — opcja 1 — podpowiedź efektu] 색욕 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#0].messageDesc
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Wydarzenie [971104] — opcja 2 — opcja wyboru] 살점과 상피로 되어있는 무언가를 집는다.
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#1].message
   limit: do 120 znaków
   EN: Grab something made of flesh and animal hide.
   PL: Wziąć coś złożonego z ochłapów mięsa i naskórka.
523. [Wydarzenie [971104] — opcja 2 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#1].messageDesc
   limit: do 120 znaków
   EN: Lust & Gloom Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)
524. [Wydarzenie [971104] — opcja 3 — opcja wyboru] 돌아간다.
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#2].message
   limit: do 120 znaków
   EN: Turn back.
   PL: Wrócić.
525. [Wydarzenie [971104] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#2].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [Wydarzenie [971104] — opcja 3 — wariant 1 — rezultat wyboru] 굳이 핏덩이로 보이는 것이나, 털뭉치 같은 걸 가져갈 필요는 없어보인다.
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#2].result[#0]
   limit: do 120 znaków
   EN: Why would anyone even think of taking these piles of meat and fur?
   PL: Chyba nie ma potrzeby zabierać czegoś, co wygląda jak bryła krwi czy kłąb sierści.

## Wydarzenie interaktywne [971105]: Gallery of the Ring's School of Fauvism (ActionEvents_twth)
- plik gry: `ActionEvents_twth.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

527. [Wydarzenie [971105] — nazwa] 야수파 약지 갤러리
   źródło: ActionEvents_twth.json :: dataList[id=971105].name
   limit: do 60 znaków
   EN: Gallery of the Ring's School of Fauvism
   PL: Galeria fowizmu Serdecznego Palca
528. [Wydarzenie [971105] — opis] 어디선가 차분한 음악 소리가 흘러나오는 것 같다.\n\n소리를 따라가자, 여러 작품들이 전시되어 있는 공간이 나타났다.\n\n약지의 갤러리 같은데... 둘러보다보니, 작품 없이 전시대만 놓여져 있는 곳을 발견했다.\n\n한 손으로도 들어올릴 수 있을 정도의 크기라, 가져가기에도 나쁘지 않을 것 같았다.\n\n우선 챙겨볼까?
   źródło: ActionEvents_twth.json :: dataList[id=971105].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A gentle, calming music playing from an unknown source tickles our ears.\n\nFollowing the sound, we came upon an area containing multiple pieces of artwork.\n\nWe began taking a cautious look around, realizing that we'd probably just walked into one of the Ring's galleries... and came across a pedestal for an artwork—except it had no art on top of it.\n\nIt was small enough to lift with one hand, so it wouldn't be too much trouble to take it with us.\n\nShould we?
   PL: Skądś chyba dobiega spokojna muzyka.\n\nIdąc za dźwiękiem, trafiliśmy do miejsca, gdzie wystawiono wiele dzieł.\n\nTo chyba galeria Serdecznego Palca… Rozglądając się, znaleźliśmy miejsce, gdzie stał sam postument, bez dzieła.\n\nBył na tyle mały, że dałoby się go podnieść jedną ręką, więc zabranie go nie sprawiłoby kłopotu.\n\nMoże go weźmiemy?
529. [Wydarzenie [971105] — opcja 1 — opcja wyboru] 챙긴다.
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#0].message
   limit: do 120 znaków
   EN: Take it.
   PL: Zabrać.
530. [Wydarzenie [971105] — opcja 1 — podpowiedź efektu] 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
531. [Wydarzenie [971105] — opcja 2 — opcja wyboru] 가져가지 않는다.
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#1].message
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Wydarzenie [971105] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Wydarzenie [971105] — opcja 2 — wariant 1 — rezultat wyboru] 특별히 쓰일만한 곳이 떠오르지도 않는데, 괜히 무게만 늘릴 필요는 없을 것 같다.\n\n전시대를 두고 떠나기로 했다.
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#1].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There doesn't seem to be any immediate use for it. No need to slow ourselves down with this paperweight.\n\nWe decided to leave the pedestal behind.
   PL: Nie przychodzi mi do głowy, do czego mógłby się szczególnie przydać, a nie ma co niepotrzebnie dźwigać.\n\nPostanowiliśmy zostawić postument.

## Wydarzenie interaktywne [971106]: Quiet Corridor of the Middle (ActionEvents_twth)
- plik gry: `ActionEvents_twth.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

534. [Wydarzenie [971106] — nazwa] 조용한 중지 복도
   źródło: ActionEvents_twth.json :: dataList[id=971106].name
   limit: do 40 znaków
   EN: Quiet Corridor of the Middle
   PL: Cichy korytarz Środkowego Palca
535. [Wydarzenie [971106] — opis] 천장이 보이지 않는 공간, 끝없이 높이 서있는 진열장 사이를 돌아다닌다.\n\n다 합쳐서 몇 개였는지 기억하기 어려울 정도로 많은 장난감 박스를 지나치다가...\n\n“이건 뭔가요?”\n\n마치 뽐내듯 혼자 서 있는 나무 손가락 모형을 발견 했다.\n\n무언가를 움켜쥐려는 듯 굽혀져 있는 손가락 사이에는, 너클이 끼워져 있었다.\n\n가져가면 활용할 수 있지 않을까?
   źródło: ActionEvents_twth.json :: dataList[id=971106].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We explore the hall filled with endless stretches of display cases. The ceiling is so high that we can't even see where it ends.\n\nAt first, I tried counting how many toy boxes we'd walked past, but soon lost count...\n\n"What's this?"\n\n... and came upon an articulated hand model, standing proud in its lonesome glory.\n\nThe fingers are curled into a fist, as if to grasp something between them—a knuckle duster.\n\nMaybe we can put that to use if we can manage to pry it from the fist?
   PL: Krążymy po przestrzeni, w której nie widać sufitu, między gablotami ciągnącymi się bez końca w górę.\n\nMinęliśmy tyle pudełek z zabawkami, że trudno spamiętać, ile ich było…\n\n“Co to jest?”\n\naż natrafiliśmy na drewniany model dłoni, stojący samotnie, jakby się popisywał.\n\nMiędzy palcami zgiętymi, jakby chciały coś chwycić, tkwił kastet.\n\nMoże się przyda, jeśli go zabierzemy?
536. [Wydarzenie [971106] — opcja 1 — opcja wyboru] 챙긴다.
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#0].message
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Wydarzenie [971106] — opcja 1 — podpowiedź efektu] 질투 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość). Sukces: otrzymujesz E.G.O Gift (Uderzenie)
538. [Wydarzenie [971106] — opcja 2 — opcja wyboru] 챙기지 않는다.
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#1].message
   limit: do 120 znaków
   EN: Leave it.
   PL: Nie zabierać.
539. [Wydarzenie [971106] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [Wydarzenie [971106] — opcja 2 — wariant 1 — rezultat wyboru] 굳이 챙겨서 저걸 쓸 일이 있을까...?\n\n혼자 장난감 박스에 들어가 있지 않는 점도 수상하다 느껴져, 챙기지 않기로 했다.
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#1].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Not sure what we can use that for, though...\n\nSomething about the way it sat outside the toy boxes all on its own struck me as quite suspicious as well. We decided to leave it there.
   PL: Czy naprawdę przyda nam się do czegoś…?\n\nWydało się nam też podejrzane, że jako jedyny nie leży w pudełku z zabawkami, więc postanowiliśmy go nie brać.

## Wydarzenie interaktywne [971107]: Gallery of the Ring's School of Fauvism (ActionEvents_twth)
- plik gry: `ActionEvents_twth.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

541. [Wydarzenie [971107] — nazwa] 야수파 약지 갤러리
   źródło: ActionEvents_twth.json :: dataList[id=971107].name
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Wydarzenie [971107] — opis] 어디선가 차분한 음악 소리가 흘러나오는 것 같다.\n\n소리를 따라가자, 여러 작품들이 전시되어 있는 공간이 나타났다.\n\n약지의 갤러리 같은데... 둘러보다보니, 작품 없이 전시대만 놓여져 있는 곳을 발견했다.\n\n한 손으로도 들어올릴 수 있을 정도의 크기라, 가져가기에도 나쁘지 않을 것 같았다.\n\n우선 챙겨볼까?
   źródło: ActionEvents_twth.json :: dataList[id=971107].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Wydarzenie [971107] — opcja 1 — opcja wyboru] 챙긴다.
   źródło: ActionEvents_twth.json :: dataList[id=971107].options[#0].message
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Wydarzenie [971107] — opcja 1 — podpowiedź efektu] 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971107].options[#0].messageDesc
   (powtórzenie elementu 530 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Wydarzenie [971107] — opcja 2 — opcja wyboru] 가져가지 않는다.
   źródło: ActionEvents_twth.json :: dataList[id=971107].options[#1].message
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Wydarzenie [971107] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_twth.json :: dataList[id=971107].options[#1].messageDesc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Wydarzenie [971107] — opcja 2 — wariant 1 — rezultat wyboru] 특별히 쓰일만한 곳이 떠오르지도 않는데, 괜히 무게만 늘릴 필요는 없을 것 같다.\n\n전시대를 두고 떠나기로 했다.
   źródło: ActionEvents_twth.json :: dataList[id=971107].options[#1].result[#0]
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
