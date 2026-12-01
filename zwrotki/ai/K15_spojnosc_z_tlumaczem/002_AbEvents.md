# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEvents` · elementów: 37

1. [AI · title] 살갗 예언자
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].title
   EN: Skin Prophet
   PL: Prorok ze Skóry

2. [AI · title] 걷는 진주
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].title
   EN: Ambling Pearl
   PL: Wędrowna Perła

3. [AI · title] 꿈먹는 탁류
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].title
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny

4. [AI · title] 마음이 찢겨진 히스클리프
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].title ; dataList[id=816602].title
   EN: Heathcliff, The Heartbroken
   PL: Heathcliff o Rozdartym Sercu

5. [AI · failureDesc] 가시 올가미가 정확히 {0} 수감자를 후려쳤다.\n\n고통에 신음하는 수감자를 보며, 장미 사냥꾼은 더욱 기세를 올린다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].failureDesc[#0]
   EN: The barbed lasso struck {0} hard.\n\nWatching the Sinner writhing in pain seems to have invigorated the Rose Hunter.
   PL: Kolczaste lasso trafiło Grzesznika {0} z całej siły.\n\nWidok wijącego się w bólu Grzesznika zdaje się rozpędzać Łowczynię Róż.

6. [AI · successDesc] 가시 올가미를 {0} 수감자가 정확히 쳐냈다.\n\n날아온 올가미는 빠른 속도로 반대방향으로 날아갔다.\n\n장미 사냥꾼은 당황한 듯 주춤거린다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].successDesc[#0]
   EN: With lightning-fast reflexes, {0} deflects the barbed lasso to the side.\n\nThe lasso, deflected, flies in the other direction.\n\nThe Rose Hunter hesitates, surprised by the turn of events.
   PL: Grzesznik {0}, z odruchem szybkim jak błyskawica, odbija kolczaste lasso w bok.\n\nOdbite lasso pędzi w przeciwnym kierunku.\n\nŁowczyni Róż na moment przystaje, zaskoczony obrotem spraw.

7. [AI · title] 장미 사냥꾼
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].title
   EN: Rose Hunter
   PL: Łowczyni Róż

8. [AI · title] 홍염나방
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].title
   EN: Ardor Blossom Moth
   PL: Ćma Płomiennego Kwiatu

9. [AI · failureDesc] 가시 올가미가 정확히 {0} 수감자를 후려쳤다.\n\n고통에 신음하는 수감자를 보며, 장미 사냥꾼은 더욱 기세를 올린다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].failureDesc[#0]
   EN: The barbed lasso struck {0} hard.\n\nWatching the Sinner writhing in pain seems to have invigorated the Rose Hunter.
   PL: Kolczaste lasso trafiło Grzesznika {0} z całej siły.\n\nWidok wijącego się w bólu Grzesznika zdaje się rozpędzać Łowczynię Róż.

10. [AI · successDesc] 가시 올가미를 {0} 수감자가 정확히 쳐냈다.\n\n날아온 올가미는 빠른 속도로 반대방향으로 날아갔다.\n\n장미 사냥꾼은 당황한 듯 주춤거린다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].successDesc[#0]
   EN: With lightning-fast reflexes, {0} deflects the barbed lasso to the side.\n\nThe lasso, deflected, flies in the other direction.\n\nThe Rose Hunter hesitates, surprised by the turn of events.
   PL: Grzesznik {0}, z odruchem szybkim jak błyskawica, odbija kolczaste lasso w bok.\n\nOdbite lasso pędzi w przeciwnym kierunku.\n\nŁowczyni Róż na moment przystaje, zaskoczony obrotem spraw.

11. [AI · title] 장미 사냥꾼
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].title
   EN: Rose Hunter
   PL: Łowczyni Róż

12. [AI · title] 길 잃은 승객
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].title
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer

13. [AI · title] 마지막 기사와 로시난테
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880301].title ; dataList[id=12880302].title
   EN: The Last Knight and Rocinante
   PL: Ostatni Rycerz i Rosynant

14. [AI · successDesc] "…그렇네요. 그저 바라는 게 다를 뿐이었을지도."\n\n"시간을 더 갖고 접근해야겠어요. 그리고 연구의 방향성도… 조금 다르게 잡는 편이 좋겠네요."\n\n"소금으로 인해 황폐해진 땅을 되돌릴 방법이라든가…"\n\n"아, 혹시 바다로 가실 예정이면 이걸 받아주시겠어요?"\n\n"오랜 시간 연구한 시테러에 관한 연구 자료예요. 당장은 저도, 육지 사람들도 쓸 곳이 없는 것 같으니, 여러분이 써주세요."\n\n연구 자료를 넘겨준 그는 홀가분한 표정으로 어딘가를 향해 떠나갔다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].successDesc[#0]
   EN: "... Maybe so. Maybe it was just a matter of what they actually want."\n\n"I should approach this more carefully, and... possibly find a different research angle."\n\n"Maybe it should be about trying to find a way to restore the soil from all the salt that destroyed it."\n\n"Oh, if you're headed out to sea, would you take this with you?"\n\n"These are years' worth of Sea Terror research notes. Take them, maybe you'll find more use for them than I or the land-dwellers did."\n\nAfter handing over his research notes, the Ægir walks away with an unburdened expression.
   PL: "... Możliwe. Może po prostu różnili się pragnienia."\n\n"Muszę podchodzić ostrożniej. I... kierunek badań... chyba nieco inaczej. '\n\n"Może szukać sposobu, by odbudować ziemię, którą wyniszczyła sól."\n\n"Ach, jeśli wybieracie się w morze, przyjmiecie to?"\n\n"To notatki badawcze zbierane latami o Morskich Postrachach. Weźcie je; wam, może, znajdą większe zastosowanie niż mnie czy mieszkańcom lądu."\n\nPo wręczeniu notatek Ægir odchodzi, z ulgą na twarzy.

15. [AI · title] 심해 교단이 이베리아인들을 시테러화하기 위해, 굶주린 자들을 돕는 척하며 시테러 음식을 나누는 모습
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107701].title
   EN: Here, the Church of the Deep is giving out food made of Sea Terrors under the guise of relief to turn Iberians into Sea Terrors
   PL: Kościół Głębin rozdaje tu jedzenie z Morskich Postrachów pod przykrywką pomocy, by zamienić Iberczyków w Morskie Postrachy

16. [AI · title] 새벽 사무소
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].title
   EN: Dawn Office
   PL: Biuro Jutrzenka

17. [AI · title] 말을 건네본다
   źródło: AbEvents.json :: dataList[id=1040801].title
   EN: Try Talking
   PL: Zagadnąć

18. [AI · title] 충격 지네
   źródło: AbEvents.json :: dataList[id=804501].title
   EN: Shock Centipede
   PL: Skolopendra Porażająca

19. [AI · title] 떠돌이 여우
   źródło: AbEvents.json :: dataList[id=804601].title
   EN: Drifting Fox
   PL: Włóczęga Lis

20. [AI · title] 누구도 울지 않도록
   źródło: AbEvents.json :: dataList[id=804701].title
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał

21. [AI · title] 막아선다.
   źródło: AbEvents.json :: dataList[id=805002].title ; dataList[id=805004].title ; dataList[id=805006].title
   EN: Stand in his way.
   PL: Zastąpić mu drogę.

22. [AI · title] 키다리 요정
   źródło: AbEvents.json :: dataList[id=805901].title
   EN: Fairy Longlegs
   PL: Wróżka-Długonóżka

23. [AI · title] 울음 두꺼비
   źródło: AbEvents.json :: dataList[id=851001].title
   EN: Blubbering Toad
   PL: Zapłakana Ropucha

24. [AI · title] 나는 비워내느니
   źródło: AbEvents.json :: dataList[id=852701].title
   EN: My Form Empties
   PL: Moja Postać Się Opróżnia

25. [AI · failureDesc] "으흥흥~ 여기 마셔보라는 거예요."\n\n{0} 수감자가 눈 꾹 감고 한 모금 마신 소다의 맛은…\n\n"…!"\n\n차마 목구멍으로 넘길 수 없었는지 {0} 수감자는 그대로 뱉어냈다.\n\n그러자 바닥에 뱉어낸 소다를 푸드코트의 다른 고객들이 몰려들어 핥아먹기 시작했다.\n\n"아깝게 뭐 하냐는 거예요! 저것들에 한 컵씩만 주고 팔았어도 서른 눈알은 될 거라는 거예요!"\n\n"푸드코트에서 당장 나가라는 거예요!"\n\n몰려드는 인파를 헤치고 황급히 그곳에서 빠져나왔다.
   źródło: AbEvents_Mirror8.json :: dataList[id=97111601].failureDesc[#0]
   EN: "Ehehe~ Of course! Go on, try some, you hear?"\n\nEyes squeezed shut, {0} took a sip of the soda...\n\n"...!"\n\n{0} couldn't bring themself to swallow the soda and spat it straight back out.\n\nThe moment it hit the floor, nearby Food Court customers rushed over and began licking up the spill.\n\n"Such a waste, you hear?! I could've sold each of them a cup and made 30 eyeballs, you hear?"\n\n"Get out of the Food Court right now, you hear? Scram, you hear?!"\n\nWe hurriedly pushed our way through the gathering crowd and made our escape.
   PL: "Ehehe~ No jasne! Pij, słyszysz?"\n\n{0}, z mocno zaciśniętymi oczami, wziął łyk sody...\n\n"...!"\n\n{0} nie zdołał przełknąć sody i wypluł ją z powrotem.\n\nGdy tylko trafiła na podłogę, okoliczni klienci Strefy gastronomicznej rzucili się i zaczęli zlizywać rozlaną plamę.\n\n"Cóż za marnotrawstwo, słyszysz?! Mógłbym sprzedać każdemu z nich kubek i mieć 30 gałek ocznych, słyszysz?"\n\n"Wynoście się ze Strefy gastronomicznej natychmiast, słyszysz? Zniknijcie, słyszysz?!"\n\nPrzebiliśmy się przez rosnący tłum i pośpiesznie stąd umkneliśmy.

26. [AI · title] 수셰프
   źródło: AbEvents_Mirror8.json :: dataList[id=97111601].title
   EN: Sous Chef
   PL: Zastępca szefa kuchni

27. [AI · title] 떠돌이 여우
   źródło: AbEvents_Refraction2.json :: dataList[id=853901].title
   EN: Drifting Fox
   PL: Włóczęga Lis

28. [AI · title] 충격 지네
   źródło: AbEvents_Refraction2.json :: dataList[id=854101].title
   EN: Shock Centipede
   PL: Skolopendra Porażająca

29. [AI · title] 누구도 울지 않도록
   źródło: AbEvents_Refraction2.json :: dataList[id=854401].title
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał

30. [AI · title] 키다리 요정
   źródło: AbEvents_Refraction2.json :: dataList[id=854501].title
   EN: Fairy-Long-Legs
   PL: Wróżka-Długonóżka

31. [AI · title] 길 잃은 승객
   źródło: AbEvents_Refraction2.json :: dataList[id=855001].title
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer

32. [AI · title] 증기 운반 기계
   źródło: AbEvents_Refraction2.json :: dataList[id=855501].title
   EN: Steam Transport Machine
   PL: Parowa Maszyna Transportowa

33. [AI · title] 홍염나방
   źródło: AbEvents_Refraction3.json :: dataList[id=857701].title
   EN: Ardor Blossom Moth
   PL: Ćma Płomiennego Kwiatu

34. [AI · title] 묶인 왕
   źródło: AbEvents_Refraction4.json :: dataList[id=862903].title
   EN: The King in Binds
   PL: Spętany Król

35. [AI · failureDesc] {0} 수감자가 미처 움직이기도 전에, 홍염나방의 날개짓이 순식간에 연구원들을 집어삼켰다.\n\n...그러더니 곧, 천천히 우리를 향해 돌아섰다.
   źródło: AbEvents_lcbcheckup-re.json :: dataList[id=1071101].failureDesc[#0] ; dataList[id=97110001].failureDesc[#0]
   EN: In the blink of an eye, the Ardor Blossom Moth's beating wings engulfed the researchers before {0} could even react.\n\n... Then, slowly, the Abnormality turned to face us.
   PL: W oka mgnieniu trzepot skrzydeł Ćmy Płomiennego Kwiatu pochłonął naukowców, nim {0} zdążył zareagować.\n\n...Po czym, powoli, Anomalia obróciła się ku nam.

36. [AI · successDesc] {0} 수감자가 연구원들과 합류하여 금방 홍염나방을 제압할 수 있었다.\n\n"감사합니다. 사실 이 E.G.O 장비는 조정중이여서 제압이 좀 어려웠었거든요..."\n\n"도와주시지 않았으면 여럿 다쳤을 겁니다. 감사합니다."\n\n그들은 별 것 아닌 성의의 표시라며, 시험 조정중인 E.G.O 장비를 전해주었다.\n\n"쓸모가 있을 거예요. 아, 가능하면 써보고 사용감을 저희 연구팀에 전달해주시면 좋겠네요."
   źródło: AbEvents_lcbcheckup-re.json :: dataList[id=1071101].successDesc[#0] ; dataList[id=97110001].successDesc[#0]
   EN: {0} joined the researchers and swiftly helped suppress the Ardor Blossom Moth.\n\n"Thank you. The truth is, this E.G.O gear is still undergoing calibration. It's still a bit tricky to use for Suppression..."\n\n"A lot of us would've ended up seriously hurt had you not stepped in. We're grateful for your help, really."\n\nThe researchers passed us the E.G.O gear that was still being tested, calling it a "small token of appreciation."\n\n"Trust me, it'll come in handy. Oh, and we'd appreciate it if you could try the gear out and let us know how well it performs out there."
   PL: {0} dołączył do naukowców i zręcznie pomógł stłumić Ćmę Płomiennego Kwiatu.\n\n"Dziękujemy. Prawda jest taka, że ten sprzęt E.G.O wciąż przechodzi kalibrację. Trudno się go używa do Tłumienia..."\n\n"Wielu z nas skończyłoby ciężko rannych, gdybyście nie wkroczyli. Jesteśmy wdzięczni za pomoc, naprawdę."\n\nNaukowcy przekazali nam sprzęt E.G.O, który wciąż był testowany, nazywając go "małym znakiem wdzięczności".\n\n"Wierzcie mi, przyda się. Och, i będzie miło, jeśli przetestujecie sprzęt i dacie znać naszemu zespołowi badawczemu, jak sobie radzi na zewnątrz."

37. [AI · title] 홍염나방 탈출
   źródło: AbEvents_lcbcheckup-re.json :: dataList[id=1071101].title ; dataList[id=97110001].title
   EN: Ardor Blossom Moth Containment Breach
   PL: Ćma Płomiennego Kwiatu — Naruszenie Izolacji
