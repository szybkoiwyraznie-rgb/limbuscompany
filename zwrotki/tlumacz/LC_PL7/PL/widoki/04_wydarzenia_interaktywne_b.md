# Wydarzenia interaktywne i wybory w lochach (ActionEvents) (część b) — Limbus Company

Sceny wyboru w Lochach Fabularnych i Lochach Lustra: opis sytuacji, opcje gracza, podpowiedzi skutków i rezultaty.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenie interaktywne [10405]: Make a Wish (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1. [Wydarzenie [10405] — nazwa] 소원 빌기
   źródło: ActionEvents.json :: dataList[id=10405].name
   limit: do 40 znaków
   EN: Make a Wish
   PL: Życzenie
2. [Wydarzenie [10405] — opis] "저건… 별인가?"\n고개를 들어 위를 올려다보니, 균열 틈새로 밤하늘 같은 것이 들여다 보였다.\n"별똥별이오!!"\n별똥별이 지나갈 때 소원을 빌면, 이룰 수 있다고 했던가.\n우리도 한 번 소원을 빌어보면 어떨까?
   źródło: ActionEvents.json :: dataList[id=10405].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Are those... stars up there?"\nLooking up, we saw a scenery that looks like a night sky through a crack.\n"Lo, a shooting star!!"\nI heard that making a wish while a shooting star falls can make it true.\nMaybe we'll try it?
   PL: “Czy to… gwiazdy?”\nGdy uniosłem głowę, przez szczelinę dało się dojrzeć coś na kształt nocnego nieba.\n“Patrzajcie, spadająca gwiazda!!”\nPodobno życzenie wypowiedziane, gdy spada gwiazda, się spełnia.\nMoże i my spróbujemy?
3. [Wydarzenie [10405] — opcja 1 — opcja wyboru] 소원을 빈다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#0].message
   limit: do 120 znaków
   EN: Make a wish.
   PL: Pomyśleć życzenie.
4. [Wydarzenie [10405] — opcja 1 — podpowiedź efektu] 50%확률로 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10405].options[#0].messageDesc
   limit: do 120 znaków
   EN: 50% chance to gain an E.G.O Gift
   PL: 50% szansy na E.G.O Gift
5. [Wydarzenie [10405] — opcja 1 — wariant 1 — rezultat wyboru] "로맨틱하구료."\n모두가 눈을 감고 조용히 소원을 빌었다.\n그 중 무언가에 반응이라도 한 것일까?\n감았던 눈을 뜨니, 반짝이는 조각이 땅에 덩그러니 놓여져 있었다.\n"흠, 누가 이런 소원을 빌었을까?"\n저마다 무어라 이야기를 했지만, 아무래도 소원과는 관련이 없었던 것 같다.\n우리는 그 조각을 챙기고 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#0].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Romantic."\nEveryone quietly made a wish with their eyes closed.\nCould it have evoked a response?\nWhen the eyes were open, a sparkling shard was on the ground. \n"Hmm, I wonder who wished for this?"\nThe Sinners commented, but it might not have been related to the wishes after all.\nWe took the shard and left the place.
   PL: “Jakież to romantyczne.”\nWszyscy zamknęli oczy i w ciszy pomyśleli życzenie.\nCzyżby coś na któreś z nich odpowiedziało?\nGdy otworzyliśmy oczy, na ziemi leżał samotnie lśniący odłamek.\n“Hm, ciekawe, kto życzył sobie czegoś takiego?”\nKażdy coś tam mówił, ale z życzeniami chyba nie miało to nic wspólnego.\nZabraliśmy odłamek i opuściliśmy pomieszczenie.
6. [Wydarzenie [10405] — opcja 1 — wariant 2 — rezultat wyboru] "로맨틱하구료."\n모두가 눈을 감고 조용히 소원을 빌었다.\n…하지만 아무 일도 일어나지 않았다.\n"누구요! 누군가 눈을 떴을 것이 분명하오!"\n길길이 날뛰는 한 수감자를 어르며, 우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#0].result[#1]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Romantic."\nEveryone quietly made a wish with their eyes closed.\n...However, nothing happened.\n"Who was it! One of you must have opened your eyes in the middle of it!"\nCoaxing one infuriated Sinner, we left the room.
   PL: “Jakież to romantyczne.”\nWszyscy zamknęli oczy i w ciszy pomyśleli życzenie.\n…Ale nic się nie wydarzyło.\n“Któż to był?! Ktoś zaiste otworzył oczy, jam tego pewna!”\nUłagodziwszy jakoś miotającą się Grzesznicę, opuściliśmy pomieszczenie.
7. [Wydarzenie [10405] — opcja 2 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#1].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść.
8. [Wydarzenie [10405] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않는다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#1].messageDesc
   limit: do 120 znaków
   EN: Nothing happened.
   PL: Nic się nie dzieje.
9. [Wydarzenie [10405] — opcja 2 — wariant 1 — rezultat wyboru] 그런 꿈 같은 소리가 먹혔다면, 진작 내 시계 대가리도 본래의 머리통을 되찾았을 것이다.\n시간 낭비를 하는 것 보다 효율적인 선택을 했다고 생각하며, 우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10405].options[#1].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If that fanciful tale really was true, I would've gotten my real head back a while ago.\nWe left the room, believing this choice to be better than wasting our time.
   PL: Gdyby takie bajki działały, mój zegarowy łeb już dawno odzyskałby prawdziwą głowę.\nUznawszy, że to rozsądniejsze niż marnowanie czasu, opuściliśmy pomieszczenie.

## Wydarzenie interaktywne [10406]: ApproachingTheFlower (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

10. [Wydarzenie [10406] — nazwa] 꽃에게다가가기
   źródło: ActionEvents.json :: dataList[id=10406].name
   limit: do 40 znaków
   EN: ApproachingTheFlower
   PL: Podejściedokwiatu
11. [Wydarzenie [10406] — opis] <i>벌판한복판에 꽃나무하나가있소.\n근처(近處)에는꽃나무가하나도없소.\n꽃나무는제가생각하는꽃나무를\n열심(熱心)으로생각하는것처럼\n열심으로꽃을피워가지고섰소.</i>\n\n어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=10406].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>AFloweringTreestands inthemiddleofthePlain.\nNootherFloweringTreesarenearby(近處).\nTheFloweringTreestood\nWithFlowersbloomedinEarnest(熱心)\nMuchlikehowitthinksofFloweringTreesinitsThoughtsinEarnest.</i>\n\nWhat will you do?
   PL: <i>Pośrodkurówniny stoijednokwitnącedrzewo.\nWpobliżużadnegokwitnącegodrzewaniema.\nKwitnącedrzewo,jakbyżarliwiemyślało\nodrzewie,októrymmyśli,\nżarliwiekwitnącstoi.</i>\n\nCo zrobić?
12. [Wydarzenie [10406] — opcja 1 — opcja wyboru] 꽃에게 다가간다.
   źródło: ActionEvents.json :: dataList[id=10406].options[#0].message
   limit: do 120 znaków
   EN: Approach the flower.
   PL: Podejść do kwiatu.
13. [Wydarzenie [10406] — opcja 1 — wariant 1 — rezultat wyboru] <i>꽃나무는제가생각하는꽃나무에게갈수없소.\n\n강한 파동이 다가오지 말라는 듯 모두를 밀쳐냈다.</i>
   źródło: ActionEvents.json :: dataList[id=10406].options[#0].result[#0]
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>TheFloweringTreecannotreachtheFloweringTreeinitsThoughts.</i>\n\nA strong shockwave pushed everyone away, denying our approach.
   PL: <i>Kwitnącedrzewoniemożedojśćdodrzewa,októrymmyśli.\n\nSilna fala odepchnęła wszystkich, jakby zakazywała podchodzić.</i>
14. [Wydarzenie [10406] — opcja 2 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents.json :: dataList[id=10406].options[#1].message
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Wydarzenie [10406] — opcja 2 — wariant 1 — rezultat wyboru] <i>꽃나무는제가생각하는꽃나무에게갈수없소.\n나는막달아났소.\n한꽃나무를위(爲)하여 그러는것처럼 나는참그런이상스러운흉내를내었소.</i>\n\n자리를 떠나려는 찰나 꽃나무가 흩어지며 사라졌다.\n꽃나무가 있던 자리에 남겨진 가지를 챙겼다.
   źródło: ActionEvents.json :: dataList[id=10406].options[#1].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>ThefloweringTreecannotreachtheFloweringTreeinitsThoughts.\nIranwildly.\nAsthoughIwasdoingit for(爲)asingleFloweringTree, IdidsuchaPeculiarImitation.</i>\n\nRight when you were about to leave, the tree scattered away.\nYou took the branch left in its place.
   PL: <i>Kwitnącedrzewoniemożedojśćdodrzewa,októrymmyśli.\nUciekłemnaoślep.\nJakbydlajednegokwitnącegodrzewa,odegrałemtakąosobliwąimitację.</i>\n\nGdy już mieliśmy odejść, drzewo rozsypało się i znikło.\nZabraliśmy gałąź, która została w jego miejscu.

## Wydarzenie interaktywne [10407]: Run (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

16. [Wydarzenie [10407] — nazwa] 달린다
   źródło: ActionEvents.json :: dataList[id=10407].name
   limit: do 40 znaków
   EN: Run
   PL: Biec
17. [Wydarzenie [10407] — opis] 공간이 뒤틀린다.\n동시에, 낯익은 울음소리가 뒤쫓아온다.\n무슨 일인지, 우리가 알로 돌려보냈던 환상체의 울음 같다.\n"일단 뛰어!!"\n열 셋의 수감자들이 마구 질주했다.\n"저 안으로!"\n\n"마, 막다른 골목 같은데요…"수감자들은 무서워 하는 것 같다… 그래도 저 안으로 들어가야 할까?
   źródło: ActionEvents.json :: dataList[id=10407].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The space twists.\nAt the same time, a familiar cry is heard from behind.\nIt somehow bears resemblance to the cry of an Abnormality we reduced to an egg earlier.\n"Start running!!"\nThirteen Sinners haphazardly rushed down the path.\n"In there!"\n"T-That looks like a dead end..."\nThe Sinners seem scared... Do we still go in there?
   PL: Przestrzeń się wykrzywia.\nW tej samej chwili goni nas znajomy ryk.\nNie wiem czemu, ale brzmi jak ryk Anomalii, którą wcześniej zamieniliśmy z powrotem w jajo.\n“Biegiem!!”\nTrzynastu Grzeszników pognało na oślep.\n“Tam, do środka!”\n\n“T-to chyba ślepy zaułek…” Grzesznicy wyglądają na przestraszonych… Mimo to biec tam?
18. [Wydarzenie [10407] — opcja 1 — opcja wyboru] 달린다
   źródło: ActionEvents.json :: dataList[id=10407].options[#0].message
   limit: do 120 znaków
   EN: Run.
   PL: Biec
19. [Wydarzenie [10407] — opcja 2 — opcja wyboru] 달리지 않는다
   źródło: ActionEvents.json :: dataList[id=10407].options[#1].message
   limit: do 120 znaków
   EN: Don't run.
   PL: Nie biec
20. [Wydarzenie [10407] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10407].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift
21. [Wydarzenie [10407] — opcja 2 — wariant 1 — rezultat wyboru] 막다른 곳으로 들어가야 어차피 결과는 정해져 있다.\n"크윽!"\n달려드는 환상체에게 수감자들이 그대로 들이받혔다.\n"이 황소 새끼…"\n어쩔 수 없다, 다시 알로 돌려놓는 수 밖에.
   źródło: ActionEvents.json :: dataList[id=10407].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Running into a dead end could obviously end in one way.\n"Kgh!"\nThe Abnormality rammed the Sinners.\n"You stubborn bull..."\nWe have no choice. It has to be suppressed once more.
   PL: Wbiegając w ślepy zaułek, i tak wiadomo, jak to się skończy.\n“Kgh!”\nPędząca Anomalia staranowała Grzeszników.\n“Ty byczy sukinsynu…”\nNie ma wyjścia, trzeba ją znów zamienić w jajo.

## Wydarzenie interaktywne [1040701]: Run. (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

22. [Wydarzenie [1040701] — nazwa] 달린다
   źródło: ActionEvents.json :: dataList[id=1040701].name
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Wydarzenie [1040701] — opis] 막다른 골목을 계속해서 질주한다.\n"이, 이대로면 결국 들이 받히잖아!"\n"저 황소, 속도가 더 붙기만 할 텐데요…"\n저마다 불안한 기색을 숨기지 않는다.\n어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=1040701].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We keep running down the closed street.\n"W-We'll get hit by that thing if we keep up!"\n"That bull will only grow faster as the chase goes on..."\nThe unease is palpable.\nWhat should we do?
   PL: Pędzimy dalej przez ślepy zaułek.\n“J-jak tak dalej pójdzie, w końcu nas staranuje!”\n“Ten byk będzie tylko przyspieszał…”\nNikt nie ukrywa niepokoju.\nCo robić?
24. [Wydarzenie [1040701] — opcja 1 — opcja wyboru] 달린다
   źródło: ActionEvents.json :: dataList[id=1040701].options[#0].message
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Wydarzenie [1040701] — opcja 2 — opcja wyboru] 달리지 않는다
   źródło: ActionEvents.json :: dataList[id=1040701].options[#1].message
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Wydarzenie [1040701] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040701].options[#1].messageDesc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Wydarzenie [1040701] — opcja 2 — wariant 1 — rezultat wyboru] 방법이 없다.\n차라리 뛰는 걸 그만두고 싸울 체력이라도 보존하는 수 밖에…\n"크윽!"\n달려드는 환상체에게 수감자들이 그대로 들이 받혔다.\n"이 황소 새끼…"\n어쩔 수 없다, 다시 알로 돌려놓는 수 밖에.
   źródło: ActionEvents.json :: dataList[id=1040701].options[#1].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's no other way.\nWe might as well stop running and save ourselves a little energy for the inevitable fight...\n"Kgh!"\nThe Abnormality rammed the Sinners.\n"You stubborn bull..."\nWe have no choice. It has to be suppressed once more.
   PL: Nie ma rady.\nLepiej przestać biec i oszczędzić choć trochę sił na walkę…\n“Kgh!”\nPędząca Anomalia staranowała Grzeszników.\n“Ty byczy sukinsynu…”\nNie ma wyjścia, trzeba ją znów zamienić w jajo.

## Wydarzenie interaktywne [1040702]: Run. (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

28. [Wydarzenie [1040702] — nazwa] 달린다
   źródło: ActionEvents.json :: dataList[id=1040702].name
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Wydarzenie [1040702] — opis] 그래도 계속해서 질주한다.\n"다른 사정은 차라리 없는 것이 낫겠소."\n수감자 하나가 불현듯 이해하기 힘든 말을 꺼냈다.\n"어?!"\n그러자 눈 앞을 가로막던 막다른 벽이, 너른 공간으로 변해버렸다.\n이제는, 어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=1040702].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We keep running anyway.\n"It would be preferable if there were no other circumstances to worry about.\nA Sinner muttered a peculiar remark.\n"Huh?!"\nJust then, the wall ahead of us morphed into a wide area.\nWhat will we do now?
   PL: Mimo to pędzimy dalej.\n“Lepiej, by innych okoliczności nie było wcale.”\nJeden z Grzeszników rzucił nagle coś trudnego do zrozumienia.\n“Co?!”\nI wtedy ślepa ściana, która zagradzała nam drogę, zmieniła się w rozległą przestrzeń.\nCo teraz?
30. [Wydarzenie [1040702] — opcja 1 — opcja wyboru] 달린다
   źródło: ActionEvents.json :: dataList[id=1040702].options[#0].message
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Wydarzenie [1040702] — opcja 1 — podpowiedź efektu] 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040702].options[#0].messageDesc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Wydarzenie [1040702] — opcja 1 — wariant 1 — rezultat wyboru] 역시나 그대로 공간을 향해 질주한다.\n그 공간이 어디로 이어지는지는 전혀 알 수 없지만…\n"어엇?"\n얼만큼 달렸을까.\n달려나온 공간에는, 어째서인지 환상체 와의 전투를 하기 알맞은 공간으로 바뀌어져 있었다.\n"이 황소 새끼…"\n어쩔 수 없다, 다시 알로 돌려놓는 수 밖에.
   źródło: ActionEvents.json :: dataList[id=1040702].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We kept running through the passage.\nEven though we had no idea where it could lead to...\n"What?"\nHow long did we run?\nWe ended up in an arena fit for a battle with the Abnormality.\n"You stubborn bull..."\nWe have no choice. It has to be suppressed once more.
   PL: Jak można się było spodziewać, pędzimy prosto w tę przestrzeń.\nNie mamy pojęcia, dokąd prowadzi…\n“Co jest?”\nJak długo biegliśmy?\nPrzestrzeń, do której wypadliśmy, z jakiegoś powodu zmieniła się w miejsce w sam raz na walkę z Anomalią.\n“Ty byczy sukinsynu…”\nNie ma wyjścia, trzeba ją znów zamienić w jajo.
33. [Wydarzenie [1040702] — opcja 2 — opcja wyboru] 달리지 않는다
   źródło: ActionEvents.json :: dataList[id=1040702].options[#1].message
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Wydarzenie [1040702] — opcja 2 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040702].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift.
   PL: Otrzymujesz E.G.O Gift
35. [Wydarzenie [1040702] — opcja 2 — wariant 1 — rezultat wyboru] 질주는 여기까지다.\n저 무서운 것이 달려들겠지만, 또 그럴 것이라는 걸 알아서 무섭지만.\n그래도, 괜찮을 것이라는 생각이 어째서인지 들었다.\n"아…"\n환상체는, 우리를 스르륵 통과해 알 수 없는 공간으로 질주해 버렸다.\n그리고 그것이 지나간 자리에서, 푸른 액체를 얻을 수 있었다.
   źródło: ActionEvents.json :: dataList[id=1040702].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is where the run ends.\nThat scary thing will charge at us, and knowing that makes it doubly scary.\nBut still, I somehow had the feeling that we'll be alright.\n"Ah..."\nThe Abnormality passed through us and disappeared into the unknown.\nWe found a blue fluid in its trail.
   PL: Tu kończy się nasz bieg.\nTo straszne coś zaraz na nas wpadnie, a to, że o tym wiemy, tylko potęguje strach.\nA jednak z jakiegoś powodu czułem, że wszystko będzie dobrze.\n“Ach…”\nAnomalia przemknęła przez nas jak przez mgłę i popędziła w nieznaną przestrzeń.\nTam, gdzie przebiegła, znaleźliśmy niebieski płyn.

## Wydarzenie interaktywne [10408]: Try Talking (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

36. [Wydarzenie [10408] — nazwa] 말을 건네본다
   źródło: ActionEvents.json :: dataList[id=10408].name
   limit: do 40 znaków
   EN: Try Talking
   PL: Zagadnąć
37. [Wydarzenie [10408] — opis] 창문에 알 수 없는 형체가 어른거리고 있다.\n무언가를 해야 할까?
   źródło: ActionEvents.json :: dataList[id=10408].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Mysterious figures glimmer in the window.\nShould we do something?
   PL: W oknie majaczy jakiś niewyraźny kształt.\nCoś z tym zrobić?
38. [Wydarzenie [10408] — opcja 1 — opcja wyboru] 말을 건네본다.
   źródło: ActionEvents.json :: dataList[id=10408].options[#0].message
   limit: do 120 znaków
   EN: Try Talking.
   PL: Zagadnąć.
39. [Wydarzenie [10408] — opcja 2 — opcja wyboru] 침묵한다.
   źródło: ActionEvents.json :: dataList[id=10408].options[#1].message
   limit: do 120 znaków
   EN: Keep quiet.
   PL: Milczeć.
40. [Wydarzenie [10408] — opcja 2 — wariant 1 — rezultat wyboru] 침묵을 타박하여 주면 좋겠다.\n천체를잡아찢는다면소리쯤은나겠지.\n별안간 창문이 깨어지며 조각이 사방으로 산발했다.\n수감자들 모두가 다쳤다.\n"…물리적으로 아팠소."\n아직 전부 제거하지 못한 창문의 조각과 함께, 우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10408].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I wish that silence was scolded.\nItwouldatleastmakesomenoiseifyoutoreacelestialbodyapart.\nThe window shattered all of a sudden, and its fragments fell on the Sinners.\nAll the Sinners were hurt.\n"...It hurt physically."\nWe left the room, some shards still stuck on our bodies.
   PL: Chciałbym, żeby ktoś zganił tę ciszę.\nGdybyrozedrzećciałoniebieskie,pewniezabrzmiałbychoćjakiśdźwięk.\nNagle okno pękło, a odłamki rozprysły się na wszystkie strony.\nWszyscy Grzesznicy odnieśli rany.\n“…Zabolało. I to cieleśnie.”\nZ odłamkami szkła, których nie zdążyliśmy jeszcze powyciągać, opuściliśmy pomieszczenie.

## Wydarzenie interaktywne [805001]: Stand in his way. (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

41. [Wydarzenie [805001] — nazwa] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805001].name
   limit: do 40 znaków
   EN: Stand in his way.
   PL: Zastąpić mu drogę.
42. [Wydarzenie [805001] — opis] 동랑은 더 이상 실험 당하는 것들을 가여워 하지 않아.\n\n자신의 기술이 인정받지 못해도…\n고향에 남겨진 누렁이를 생각해도…\n더는 슬프지 않지.\n\n"과거는 전부 쓸모 없어. 모두 태워 없애겠어."\n\n"이상, 너도 그만 사라져 줬으면 좋겠어."\n\n동랑은 이상을 향해 질주하기 시작해.
   źródło: ActionEvents.json :: dataList[id=805001].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dongrang no longer feels pity for test subjects.\n\nEven if his technology isn't recognized...\nEven when he thinks of the yellow calf in his hometown...\nHe isn't sad anymore.\n\n"The past is all useless. I'll burn it all."\n\n"And Yi Sang, I'd like you gone as well."\n\nDongrang begins to rush at Yi Sang.
   PL: Dongrang nie lituje się już nad tymi, na których prowadzi eksperymenty.\n\nNawet jeśli nikt nie uznaje jego technologii…\nNawet gdy myśli o płowym byczku, który został w rodzinnych stronach…\nNie jest mu już smutno.\n\n“Przeszłość jest bezużyteczna. Spalę ją całą.”\n\n“Ty też, Yi Sang, mógłbyś wreszcie zniknąć.”\n\nDongrang rzuca się pędem na Yi Sanga.
43. [Wydarzenie [805001] — opcja 1 — opcja wyboru] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805001].options[#0].message
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [805003]: Stand in his way. (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

44. [Wydarzenie [805003] — nazwa] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805003].name
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Wydarzenie [805003] — opis] "저는… 과거를 전부 지워버리기로 마음 먹었어요."\n\n"그러니, 이상만 사라진다면 당신들에게는 볼일이 없다는 말입니다."\n\n동랑은, 사뭇 불쾌한 듯 잔뜩 얼굴을 찡그렸어.\n\n"그런데… 왜 자꾸 방해하는 거지?"\n\n동랑은 강력한 일격을 준비하는 것 같아. 어쩌면, 그 빈틈을 잘 노려볼 수 있을지도 모르지.
   źródło: ActionEvents.json :: dataList[id=805003].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I've... decided to erase all of the past."\n\n"In other words, I will have no business left with you once Yi Sang is gone."\n\nDongrang frowned, seeming quite displeased.\n\n"And yet... Why do you keep interrupting?"\n\nDongrang seems to be preparing for a powerful attack. Maybe this gap could be exploited.
   PL: “Ja… postanowiłem wymazać całą przeszłość.”\n\n“Innymi słowy, kiedy zniknie Yi Sang, nie będę miał z wami żadnych spraw.”\n\nDongrang skrzywił się z wyraźnym niezadowoleniem.\n\n“Więc… czemu ciągle mi przeszkadzacie?”\n\nWygląda na to, że Dongrang szykuje potężny cios. Może uda się wykorzystać lukę, którą przy tym zostawi.
46. [Wydarzenie [805003] — opcja 1 — opcja wyboru] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805003].options[#0].message
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [805005]: Stand in his way. (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

47. [Wydarzenie [805005] — nazwa] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805005].name
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Wydarzenie [805005] — opis] "이렇게 시간 낭비하고 있을 때가 아닌데."\n\n동랑은 문득 깨달았다는 듯, 그 자리에 우뚝 멈춰섰어.\n그리고 마치, 하늘의 별이라도 올려다 보듯 천장을 바라보았지.\n\n"지금 이 시간에도… 저것이 울어주지 않는 만큼 손해를 보고 있어."\n\n"세상을 바꿀 수 있는 기회와 시간이… 흩어지고 있다고."\n\n동랑은 핏발 선 눈으로 노려보았지.\n\n"이상… 너만, 너만 사라지면 끝날 일이잖아?!"
   źródło: ActionEvents.json :: dataList[id=805005].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I really shouldn't be wasting my time like this."\n\nComing to a sudden realization, Dongrang stopped in place.\nAnd he looked at the ceiling as though he was looking up at stars in the sky.\n\n"At this very moment... I'm losing out for each second it spends without crying."\n\n"The opportunities and time to change the world... are scattering."\n\nDongrang then glared with bloodshot eyes.\n\n"Yi Sang... It's you, you're the only one who needs to go for this to be over!"
   PL: “Nie powinienem tracić tyle czasu.”\n\nDongrang staje jak wryty, jakby coś sobie nagle uświadomił.\nI patrzy w sufit, jakby wypatrywał gwiazd na niebie.\n\n“Nawet teraz… tracę z każdą chwilą, w której to coś nie płacze.”\n\n“Szanse i czas, by zmienić świat… rozwiewają się.”\n\nDongrang mierzy nas przekrwionymi oczami.\n\n“Yi Sang… Wystarczy, że ty, tylko ty znikniesz, i będzie po wszystkim, prawda?!”
49. [Wydarzenie [805005] — opcja 1 — opcja wyboru] 막아선다.
   źródło: ActionEvents.json :: dataList[id=805005].options[#0].message
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [1040402]: Picking a Row and Column (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

50. [Wydarzenie [1040402] — nazwa] 번째 줄 번째 칸 고르기
   źródło: ActionEvents.json :: dataList[id=1040402].name
   limit: do 40 znaków
   EN: Picking a Row and Column
   PL: Który rząd, która przegródka
51. [Wydarzenie [1040402] — opis] 숨겨진 칸에서 여러 물건들이 나타났다.\n챙겨 둔다면 앞으로의 전투에 도움이 되지 않을까.\n그렇다면, 무얼 가져가야 할까?
   źródło: ActionEvents.json :: dataList[id=1040402].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Many objects appeared in the hidden compartment.\nThey might be useful for the coming encounters.\nWhat should we take?
   PL: W ukrytej przegródce pojawiło się mnóstwo przedmiotów.\nGdybyśmy je zabrali, może przydałyby się w nadchodzących walkach.\nCo więc wziąć?
52. [Wydarzenie [1040402] — opcja 1 — opcja wyboru] 2번째 줄 5번째 칸의 것을 고른다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#0].message
   limit: do 120 znaków
   EN: Pick the drawer on the second row, fifth column.
   PL: Wziąć przedmiot z 2. rzędu, 5. przegródki.
53. [Wydarzenie [1040402] — opcja 1 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040402].options[#0].messageDesc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Wydarzenie [1040402] — opcja 1 — wariant 1 — rezultat wyboru] 2번째 줄 5번째 칸의 물건을 꺼냈다.\n초록색 알 수 없는 덩어리이다.\n얼핏 가면처럼 보이는 거 같기도 하다.\n이윽고 공간이 흐려지며 선반이 사라졌다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#0].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You took the item out of the drawer on the second row, fifth column.\nIt's a mysterious green mass.\nWhen you look at it, it kind of resembles a mask.\nSoon, the area began to blur, and the cabinet disappeared.
   PL: Wyjąłem przedmiot z 2. rzędu, 5. przegródki.\nTo jakaś zielona, niezidentyfikowana bryła.\nNa pierwszy rzut oka przypomina chyba maskę.\nPo chwili przestrzeń się rozmyła, a regał zniknął.
55. [Wydarzenie [1040402] — opcja 2 — opcja wyboru] 5번째 줄 8번째 칸의 것을 고른다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#1].message
   limit: do 120 znaków
   EN: Pick the drawer on the fifth row, eighth column.
   PL: Wziąć przedmiot z 5. rzędu, 8. przegródki.
56. [Wydarzenie [1040402] — opcja 2 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040402].options[#1].messageDesc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Wydarzenie [1040402] — opcja 2 — wariant 1 — rezultat wyboru] 5번째 줄 8번째 칸의 물건을 꺼냈다.\n파란색 알 수 없는 덩어리이다.\n얼핏 칼처럼 보이는 거 같기도 하다.\n이윽고 공간이 흐려지며 선반이 사라졌다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#1].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You took the item out of the drawer on the fifth row, eighth column.\nIt's a mysterious blue mass.\nWhen you look at it, it kind of resembles a knife.\nSoon, the area began to blur, and the cabinet disappeared.
   PL: Wyjąłem przedmiot z 5. rzędu, 8. przegródki.\nTo jakaś niebieska, niezidentyfikowana bryła.\nNa pierwszy rzut oka przypomina chyba nóż.\nPo chwili przestrzeń się rozmyła, a regał zniknął.
58. [Wydarzenie [1040402] — opcja 3 — opcja wyboru] 6번째 줄 1번째 칸의 것을 고른다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#2].message
   limit: do 120 znaków
   EN: Pick the drawer on the sixth row, first column.
   PL: Wziąć przedmiot z 6. rzędu, 1. przegródki.
59. [Wydarzenie [1040402] — opcja 3 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=1040402].options[#2].messageDesc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Wydarzenie [1040402] — opcja 3 — wariant 1 — rezultat wyboru] 6번째 줄 1번째 칸의 물건을 꺼냈다.\n노란색 알 수 없는 덩어리이다.\n얼핏 꽃처럼 보이는 거 같기도 하다.\n이윽고 공간이 흐려지며 선반이 사라졌다.
   źródło: ActionEvents.json :: dataList[id=1040402].options[#2].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You took the item out of the drawer on the sixth row, first column.\nIt's a mysterious yellow mass.\nWhen you look at it, it kind of resembles a flower.\nSoon, the area began to blur, and the cabinet disappeared.
   PL: Wyjąłem przedmiot z 6. rzędu, 1. przegródki.\nTo jakaś żółta, niezidentyfikowana bryła.\nNa pierwszy rzut oka przypomina chyba kwiat.\nPo chwili przestrzeń się rozmyła, a regał zniknął.

## Wydarzenie interaktywne [910303]: Hell's Chicken Dungeon Renewal - Starting Point Choice (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

61. [Wydarzenie [910303] — nazwa] 헬스치킨 던전 리뉴얼 - 시작점 선택지
   źródło: ActionEvents.json :: dataList[id=910303].name
   limit: do 80 znaków
   EN: Hell's Chicken Dungeon Renewal - Starting Point Choice
   PL: Odnowiony loch Hell’s Chicken - wybór punktu startowego
62. [Wydarzenie [910303] — opis] 심상 던전의 시작점.\n\n아무것도 없는 빈 공간에 어째서인지 자판기가 들어서 있다.\n\n어디서부터 전기가 들어오는 걸까…?\n\n그리고 이 기시감은 뭘까…?\n\n자판기 앞에 서 보니 여러 가지 버튼들이 늘어서 있다.
   źródło: ActionEvents.json :: dataList[id=910303].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We stand at the entrance of the Dungeon of the Fathoms.\n\nIn an empty space, we find a lone vending machine.\n\nWhere does it get its power...?\n\nBesides that, what's with this uncanny feeling...?\n\nStanding in front of the vending machine, we see rows of buttons.
   PL: Punkt startowy lochu wyobrażeń.\n\nW pustej przestrzeni z jakiegoś powodu stoi automat z napojami.\n\nSkąd on bierze prąd…?\n\nI skąd to wrażenie, że już to kiedyś widziałem…?\n\nStaję przed automatem: rzędy najróżniejszych przycisków.
63. [Wydarzenie [910303] — opcja 1 — opcja wyboru] 제일 윗열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#0].message
   limit: do 120 znaków
   EN: Press one of the buttons on the top row.
   PL: Nacisnąć jeden z przycisków w górnym rzędzie.
64. [Wydarzenie [910303] — opcja 1 — podpowiedź efektu] 화상 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910303].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Burn E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Oparzenie)
65. [Wydarzenie [910303] — opcja 1 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 E.G.O 기프트가 자판기에서 나왔다.\n\n혹시나 싶어서 다른 버튼들도 눌러봤지만, 이후로는 전혀 반응이 없었다.\n\n기시감의 여운에 잠기며 다른 장소로 이동하였다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An E.G.O Gift drops from the machine with a clunk.\n\nWe try pressing the other buttons just in case, but the machine doesn't respond.\n\nStill caught in the lingering sense of déjà vu, we decide to move on.
   PL: Z łoskotem automat wypluł E.G.O Gift.\n\nNa wszelki wypadek nacisnąłem też inne przyciski, ale nic już nie zareagowało.\n\nWciąż pogrążony w echu déjà vu, ruszyłem dalej.
66. [Wydarzenie [910303] — opcja 2 — opcja wyboru] 중간 열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#1].message
   limit: do 120 znaków
   EN: Press one of the buttons on the middle row.
   PL: Nacisnąć jeden z przycisków w środkowym rzędzie.
67. [Wydarzenie [910303] — opcja 2 — podpowiedź efektu] 파열 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910303].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain a Rupture E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Rozerwanie)
68. [Wydarzenie [910303] — opcja 2 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 E.G.O 기프트가 자판기에서 나왔다.\n\n혹시나 싶어서 다른 버튼들도 눌러봤지만, 이후로는 전혀 반응이 없었다.\n\n기시감의 여운에 잠기며 다른 장소로 이동하였다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#1].result[#0]
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Wydarzenie [910303] — opcja 3 — opcja wyboru] 제일 아랫열의 버튼 중 하나를 눌러본다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#2].message
   limit: do 120 znaków
   EN: Press one of the buttons on the bottom row.
   PL: Nacisnąć jeden z przycisków w dolnym rzędzie.
70. [Wydarzenie [910303] — opcja 3 — podpowiedź efektu] 범용 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910303].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (uniwersalny)
71. [Wydarzenie [910303] — opcja 3 — wariant 1 — rezultat wyboru] 덜컹 소리와 함께 E.G.O 기프트가 자판기에서 나왔다.\n\n혹시나 싶어서 다른 버튼들도 눌러봤지만, 이후로는 전혀 반응이 없었다.\n\n기시감의 여운에 잠기며 다른 장소로 이동하였다.
   źródło: ActionEvents.json :: dataList[id=910303].options[#2].result[#0]
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [900011]: 900011 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

72. [Wydarzenie [900011] — opis] 아무 것도 없는 빈 공간에\n어째서인지 자판기가 들어서 있다.\n\n어디서부터 전기가 들어오는 걸까?...\n\n그리고 이 파도소리는 어디서부터 들려오는 것일까.\n\n마침, 앞은 깔끔한 공터라 이곳에서\n수감자들을 쉬어가게 해도 좋을 것 같다.\n\n자판기 앞에 서 보니 여러가지 버튼들이 늘어서 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900011].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In an empty space,\nyou find a lone vending machine.\n\nWhere does it get its power…?\n\nBesides that, what’s with this sound of crashing waves?\n\nRegardless, this vacant lot looks to be a good place\nfor your Sinners to take a break.\n\nStanding in front of the vending machine, you see rows of buttons.
   PL: W pustej przestrzeni\nz jakiegoś powodu stoi automat z napojami.\n\nSkąd on bierze prąd…?\n\nI skąd dobiega ten szum fal?\n\nAkurat przed nami jest pusty plac,\nmożna by tu dać Grzesznikom odpocząć.\n\nStaję przed automatem: rzędy najróżniejszych przycisków.
73. [Wydarzenie [900011] — opcja 1 — opcja wyboru] 버튼을 눌러본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900011].options[#0].message
   limit: do 120 znaków
   EN: Press one.
   PL: Nacisnąć przycisk.
74. [Wydarzenie [900011] — opcja 1 — wariant 1 — rezultat wyboru] 그저 버튼을 한 번 눌렀을 뿐인데,\n자판기에서는 쉬지않고 음료캔들이 쏟아져 나왔다.\n\n캔들은 죄다 보라색일 뿐이다.\n\n배와 포도 같은 것이 그려져 있는 의미를 알 수는 없지만,\n어디선가 이 것을 보았던 것만 같은 기분이 든다.\n\n아마, 마셔도 괜찮을 것이다.\n\n수감자 모두에게 캔을 나누어 주었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900011].options[#0].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With just a single press,\nthe machine ejected one can after another.\n\nAll the cans are purple.\n\nYou can’t fathom the meaning of the ships and grapes doodled on them,\nbut they somehow feel familiar, and well… cheery.\n\nThey should be okay to drink.\n\nYou passed the cans out to the Sinners.
   PL: Nacisnąłem przycisk tylko raz,\na z automatu bez końca sypały się puszki.\n\nWszystkie co do jednej fioletowe.\n\nNie wiem, co znaczą namalowane na nich statek i winogrona,\nale mam wrażenie, że gdzieś już to widziałem.\n\nPewnie można to pić.\n\nRozdałem puszki wszystkim Grzesznikom.

## Wydarzenie interaktywne [900012]: 900012 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

75. [Wydarzenie [900012] — opis] 아무 것도 없는 빈 공간에\n어째서인지 자판기가 들어서 있다.\n\n어디서부터 전기가 들어오는 걸까?...\n\n그리고 이 파도소리는 어디서부터 들려오는 것일까.\n\n마침, 앞은 깔끔한 공터라 이곳에서\n수감자들을 쉬어가게 해도 좋을 것 같다.\n\n자판기 앞에 서 보니 여러가지 버튼들이 늘어서 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900012].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Wydarzenie [900012] — opcja 1 — opcja wyboru] 버튼을 눌러본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900012].options[#0].message
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Wydarzenie [900012] — opcja 1 — wariant 1 — rezultat wyboru] 그저 버튼을 한 번 눌렀을 뿐인데,\n자판기에서는 쉬지않고 음료캔들이 쏟아져 나왔다.\n\n캔들은 죄다 보라색일 뿐이다.\n\n배와 포도 같은 것이 그려져 있는 의미를 알 수는 없지만,\n어디선가 이 것을 보았던 것만 같은 기분이 든다.\n\n아마, 마셔도 괜찮을 것이다.\n\n수감자 모두에게 캔을 나누어 주었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900012].options[#0].result[#0]
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [900013]: 900013 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

78. [Wydarzenie [900013] — opis] 아무 것도 없는 빈 공간에\n어째서인지 자판기가 들어서 있다.\n\n어디서부터 전기가 들어오는 걸까?...\n\n그리고 이 파도소리는 어디서부터 들려오는 것일까.\n\n마침, 앞은 깔끔한 공터라 이곳에서\n수감자들을 쉬어가게 해도 좋을 것 같다.\n\n자판기 앞에 서 보니 여러가지 버튼들이 늘어서 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900013].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Wydarzenie [900013] — opcja 1 — opcja wyboru] 버튼을 눌러본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900013].options[#0].message
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Wydarzenie [900013] — opcja 1 — wariant 1 — rezultat wyboru] 그저 버튼을 한 번 눌렀을 뿐인데,\n자판기에서는 쉬지않고 음료캔들이 쏟아져 나왔다.\n\n캔들은 죄다 보라색일 뿐이다.\n\n배와 포도 같은 것이 그려져 있는 의미를 알 수는 없지만,\n어디선가 이 것을 보았던 것만 같은 기분이 든다.\n\n아마, 마셔도 괜찮을 것이다.\n\n수감자 모두에게 캔을 나누어 주었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900013].options[#0].result[#0]
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [900021]: 900021 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

81. [Wydarzenie [900021] — opis] 내어다보니, 무언가 반짝이며 빛을 쏘아내는 것이 있었다.\n\n들여다보니, 길쭉한 거울들이\n몇 개 씩이나 서로를 마주보고 서있었다.\n\n그렇다보니, 그곳으로 가\n거울 앞에 서보아야만 할 것 같았다.\n\n거울로 둘러싸인 방의 안은 고요하고도 조금은 서늘하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900021].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Up ahead, you see some sort of ray of light.\n\nLooking closely, there are numerous tall mirrors.\nThey all face each other.\n\nWhile examining them,\nyou feel the need to stand before the mirrors.\n\nThe room, wall-to-wall with reflections, is quiet and chilly.
   PL: Wyjrzawszy, ujrzałem coś, co połyskiwało i rzucało światło.\n\nZajrzawszy, ujrzałem podłużne lustra,\nustawione naprzeciw siebie.\n\nUjrzawszy je, poczułem, że muszę tam pójść\ni stanąć przed lustrem.\n\nWnętrze pokoju otoczonego lustrami jest ciche i nieco chłodne.
82. [Wydarzenie [900021] — opcja 1 — opcja wyboru] 거울 앞에 선다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900021].options[#0].message
   limit: do 120 znaków
   EN: Stand in front of one.
   PL: Stanąć przed lustrem.
83. [Wydarzenie [900021] — opcja 1 — wariant 1 — rezultat wyboru] 어느새 나는 정신을 잃었던 것 같다.\n\n깨어나보니, 무수한 자아의\n공간으로 빠져들어간 후였다.\n\n그 속에서 조우한 것은 거울 너머\n무한한 가능성들 사이에 놓여진 자들이었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900021].options[#0].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You seem to have lost consciousness.\n\nWhen you came to your senses,\nyou found yourself in a dreamscape of infinite selves.\n\nThere, you encountered those placed between limitless possibilities beyond the mirrors.
   PL: Chyba straciłem przytomność.\n\nGdy się ocknąłem, byłem już\nw przestrzeni niezliczonych jaźni.\n\nSpotkałem tam tych, którzy za lustrem\ntkwią pośród nieskończonych możliwości.

## Wydarzenie interaktywne [900031]: 900031 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

84. [Wydarzenie [900031] — opis] 그 기계는 누군가가 줄곧 관리하고 있었던 것처럼\n먼지 한 톨 없이 깔끔한 모습이었다.\n\n[원하시는 앰플을 선택하고 자리에 누워주십시오.]\n\n기계 앞 전광판에는 그렇게 쓰여있었다.\n\n전광판의 뒷편으로는 적색, 녹색, 하얀색 등\n갖가지 색이 든 앰플이 보인다.\n\n차갑게 식은 수술대 위에 조심스레 올라간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900031].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The machine seemed to be well-maintained.\nNot a single speck of dirt rested on its surface.\n\n[Please select an ampule and go atop the table.]\n\nThose were the instructions on the display next to it.\n\nBehind that display, you see ampules containing\nliquids of various colors, like red, green, and white.\n\nYou carefully get on the cold operating table.
   PL: Maszyna lśniła czystością, bez jednego pyłku,\njakby ktoś przez cały czas o nią dbał.\n\n[Proszę wybrać ampułkę i położyć się na stole.]\n\nTak głosił wyświetlacz przed maszyną.\n\nZa wyświetlaczem widać ampułki z płynami\nw najróżniejszych kolorach: czerwonym, zielonym, białym.\n\nOstrożnie wchodzę na zimny stół operacyjny.
85. [Wydarzenie [900031] — opcja 1 — opcja wyboru] 앰플을 선택한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900031].options[#0].message
   limit: do 120 znaków
   EN: Choose an ampule.
   PL: Wybrać ampułkę.
86. [Wydarzenie [900031] — opcja 1 — wariant 1 — rezultat wyboru] [앰플 선택을 확인했습니다.]\n\n섬칫한 기분이 드는 기계팔이 갑작스레 움직이더니,\n앰플 하나를 꺼내어 또 다른 기계에 꽂아 넣었다.\n\n[고통은 잠시입니다.]\n\n상당히 우악스러운 속도와 움직임으로,\n그 기계팔은 큼지막한 주사를 수감자에게 꽂아넣었다.\n\n[90db 이상의 소음을 감지했습니다.\n30분 이상 지속되면 영구적인\n고막의 손상을 초래할 수 있습니다.]\n\n전광판에는 단조로운 느낌으로 그렇게 쓰여졌지만,\n당연히 그들의 비명 소리가 줄어들 일은 없었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=900031].options[#0].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Confirmed choice of ampule.]\n\nA foreboding mechanical arm suddenly began to move,\ntaking out your selection and plugging it into another machine.\n\n[The pain is temporary.]\n\nThe arm swung wildly,\njabbing a large needle into the Sinner.\n\n[Noise over 90 dB detected.\nMore than 30 minutes of exposure\nmay permanently damage eardrums.]\n\nThe display plainly warned,\nbut that obviously didn’t help palliate the scream.
   PL: [Potwierdzono wybór ampułki.]\n\nZłowrogie mechaniczne ramię nagle drgnęło,\nwyjęło jedną ampułkę i wetknęło ją w inną maszynę.\n\n[Ból jest chwilowy.]\n\nZ brutalną szybkością i siłą\nramię wbiło Grzesznikowi ogromną strzykawkę.\n\n[Wykryto hałas powyżej 90 dB.\nNarażenie dłuższe niż 30 minut może\ntrwale uszkodzić błonę bębenkową.]\n\nTak monotonnie głosił wyświetlacz,\nale krzyki, rzecz jasna, wcale nie ucichły.

## Wydarzenie interaktywne [901001]: 901001 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

87. [Wydarzenie [901001] — opis] 아롱거리며 떠다니는 주홍빛 동그라미들이 보인다.\n빛들은 휘날리고 흐늘거리며 아지랑이를 만든다.\n\n아지랑이 속에는 무언가 타 죽어간다.\n저 불에 닿으면 나도 타버리는 걸까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Orange circles float in the air before your eyes.\nThe lights flutter and dance in the air, creating a haze.\n\nSomething is burning to death within.\nWould you be scorched as well if the flames touched you?
   PL: Widzę migotliwe pomarańczowe kręgi, które unoszą się w powietrzu.\nŚwiatła falują i chwieją się, tworząc drżącą mgiełkę.\n\nW tej mgiełce coś płonie i umiera.\nCzy jeśli dotknę tego ognia, ja też spłonę?
88. [Wydarzenie [901001] — opcja 1 — opcja wyboru] 손을 뻗는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#0].message
   limit: do 120 znaków
   EN: Reach out.
   PL: Wyciągnąć rękę.
89. [Wydarzenie [901001] — opcja 1 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Burn E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Oparzenie)
90. [Wydarzenie [901001] — opcja 1 — wariant 1 — rezultat wyboru] 아지랑이에 홀린 듯이 손가락을 \n내밀어 불빛이 다가오길 기다린다.\n\n아른거리는 불은 손가락 위에 살며시 앉는다.\n그러자 불이 손가락을 감싸 안았다.\n\n하나의 불은 둘이 되어, 넷이 되어, 여덟이 되어\n걷잡을 수 없이 불어나 몸을 뒤덮는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#0].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Enchanted by the haze, you extend a finger,\nwaiting for one of the lights to land.\n\nA glimmering ball gently perches on your digit.\nThen, a fire engulfs it.\n\nAnother glow attaches to your body, then four, then eight.\nThey multiply until you have been entirely shrouded in light.
   PL: Jak zauroczony mgiełką, wyciągam palec\ni czekam, aż światełko się zbliży.\n\nMigotliwy ogień siada lekko na palcu.\nI zaraz otula go płomieniem.\n\nJeden ogień staje się dwoma, czterema, ośmioma,\nmnoży się bez opamiętania i spowija całe ciało.
91. [Wydarzenie [901001] — opcja 2 — opcja wyboru] 등을 돌린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#1].message
   limit: do 120 znaków
   EN: Turn around.
   PL: Odwrócić się.
92. [Wydarzenie [901001] — opcja 2 — wariant 1 — rezultat wyboru] 아쉬움에 손을 뻗을까 고민했지만,\n이유 모를 온기는 피하는 편이 나았기에 등을 돌렸다.\n\n한순간 모든 것이 식는 듯 등이 싸늘해졌지만 다행이었을지도 모른다.\n\n어쩌면 전부 타버렸을 테니.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#1].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resisting the temptation to reach out,\nyou decide it’s better to stay away from such dubious warmth.\n\nYou feel a cold wave crawl up your spine in an instant, but it may be the right choice.\n\nEven children know not to play with fire.
   PL: Z żalem zastanawiałem się, czy nie wyciągnąć ręki,\nale tego niewiadomego ciepła lepiej było unikać, więc się odwróciłem.\n\nPlecy przeszył nagły chłód, jakby wszystko w jednej chwili ostygło, ale może to i dobrze.\n\nInaczej pewnie spłonęłoby wszystko.
93. [Wydarzenie [901001] — opcja 3 — opcja wyboru] 아지랑이 속으로 들어간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#2].message
   limit: do 120 znaków
   EN: Enter the haze.
   PL: Wejść w mgiełkę.
94. [Wydarzenie [901001] — opcja 3 — podpowiedź efektu] 전투 승리 시, 화상 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Burn E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Oparzenie)
95. [Wydarzenie [901001] — opcja 3 — wariant 1 — rezultat wyboru] 홀린 듯이 아지랑이 안으로 들어갔다.\n\n그곳에는 나비를 닮은 아름다운 꽃으로 수놓아진 별천지가 있다.\n\n꽃 하나를 꺾어가려 하니, 수많은 열기가 아지랑이 속에서 흐늘거리며 덮쳐온다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901001].options[#2].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something draws you into the haze.\n\nCountless flowers in the shape of a butterfly flutter and form a field of stars.\n\nA fiery heat assaults you from the haze as you lean over to pick a flower.
   PL: Jak zauroczony wszedłem w mgiełkę.\n\nRozciąga się tam baśniowy świat, wyhaftowany pięknymi kwiatami podobnymi do motyli.\n\nGdy chciałem zerwać jeden kwiat, z mgiełki chwiejnie runęły na mnie fale żaru.

## Wydarzenie interaktywne [901002]: 901002 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

96. [Wydarzenie [901002] — opis] 피가 쏟아져 내리고, 황금향이 너머에 있다.\n눈앞의 나선이 요란하게 쇳소리를 낸다.\n\n파고들며 파고들다 여기에 다다른듯하다.\n눈은 없지만, 이것은 삐걱거리며 나를 마주한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Blood pours from above; the land of gold lies beyond.\nThe spiral ahead loudly screeches.\n\nIt must have reached this depth after burrowing and burrowing.\nAlthough it has no eyes, it creaks to face you.
   PL: Leje się krew, a za nią leży kraina złota.\nSpirala przede mną hałaśliwie zgrzyta metalem.\n\nWwiercając się i wwiercając, dotarła chyba aż tutaj.\nNie ma oczu, a jednak, skrzypiąc, zwraca się ku mnie.
97. [Wydarzenie [901002] — opcja 1 — opcja wyboru] 눈을 떼지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#0].message
   limit: do 120 znaków
   EN: Keep looking.
   PL: Nie odrywać wzroku.
98. [Wydarzenie [901002] — opcja 1 — wariant 1 — rezultat wyboru] 눈을 떼지 않고 기묘한 움직임을 탐하듯 바라본다.\n가시의 나선들이 머릿속을 파고드는 느낌.\n\n뇌가 파헤쳐지며 혐오와 경멸이 쏟아져 나온다.\n마치 이런 감정들이 원래 내 안에 자리했던 것처럼.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#0].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You continue to stare at its peculiar movements with yearning eyes.\nIt feels as though spirals of spikes are digging into your head.\n\nFrom the excavated brain, geysers of hatred and contempt erupt.\nIt’s as if those feelings were inside you all along.
   PL: Nie odrywam wzroku, chłonę łapczywie jej dziwaczny ruch.\nCzuję, jak kolczaste spirale wwiercają mi się w głowę.\n\nMózg zostaje rozkopany, a z niego wylewają się odraza i pogarda.\nJakby te uczucia od zawsze we mnie tkwiły.
99. [Wydarzenie [901002] — opcja 2 — opcja wyboru] 눈을 돌린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#1].message
   limit: do 120 znaków
   EN: Avert your eyes.
   PL: Odwrócić wzrok.
100. [Wydarzenie [901002] — opcja 2 — podpowiedź efektu] 분노 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#1].messageDesc
   limit: do 120 znaków
   EN: Wrath & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
101. [Wydarzenie [901002] — opcja 3 — opcja wyboru] 나선을 붙잡는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#2].message
   limit: do 120 znaków
   EN: Seize the spiral.
   PL: Chwycić spiralę.
102. [Wydarzenie [901002] — opcja 3 — podpowiedź efektu] 전투 승리 시, 범용 E.G.O GIFT · 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Keywordless E.G.O Gift and a Bleed E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (uniwersalny) i E.G.O Gift (Krwawienie)
103. [Wydarzenie [901002] — opcja 3 — wariant 1 — rezultat wyboru] 삐걱거리는 나선을 수감자가 붙잡았다.\n쇳소리가 기분 나쁘게 소용돌이치고, 경멸 어린 시선이 사방으로 뻗어나간다.\n이윽고, 나선이 수감자의 심장을 향해 파고든다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901002].options[#2].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Sinner seized the creaking spiral.\nUnpleasant, metallic noise whirls, and its contemptuous gaze radiates in all directions.\nThe spiral strikes at the Sinner's heart.
   PL: Jeden z Grzeszników chwycił skrzypiącą spiralę.\nZgrzyt metalu wiruje odrażająco, a pełne pogardy spojrzenie rozchodzi się na wszystkie strony.\nW końcu spirala zaczyna wwiercać się w serce Grzesznika.

## Wydarzenie interaktywne [901003]: 901003 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

104. [Wydarzenie [901003] — opis] 울음소리가 잿빛 황야를 울린다.\n멀리서 거대하고 울렁이는 안개가 스멀스멀 밀려온다.\n\n그것은 마치 인간의 형상과도 같다.\n혹은 망령이나 귀신이 형태를 갖춘 모습 같기도 하다.\n\n절규하듯 벌려진 입이 끝없이 검다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901003].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cry rings out in the ashen wilderness.\nFrom the distance, an undulating wall of fog rises.\n\nIts shape resembles a human.\nYet, it could be a spirit or a ghost taken form.\n\nIts mouth, agape as if crying in despair, is completely dark.
   PL: Płacz rozbrzmiewa nad popielatym pustkowiem.\nZ oddali powoli napływa ogromna, falująca mgła.\n\nWygląda niczym ludzka postać.\nAlbo jak upiór czy duch, który przybrał kształt.\n\nUsta, rozwarte jak do krzyku rozpaczy, są bezdennie czarne.
105. [Wydarzenie [901003] — opcja 1 — opcja wyboru] 안개 속으로 걸어 들어 간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901003].options[#0].message
   limit: do 120 znaków
   EN: Walk into the mist.
   PL: Wejść w mgłę.
106. [Wydarzenie [901003] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901003].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Lust Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Oparzenie)
107. [Wydarzenie [901003] — opcja 2 — opcja wyboru] 안개의 눈을 바라본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901003].options[#1].message
   limit: do 120 znaków
   EN: Look the mist in the eye.
   PL: Spojrzeć mgle w oczy.

## Wydarzenie interaktywne [901004]: 901004 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

108. [Wydarzenie [901004] — opis] 피를 필요로 하는 사람에게 피를 나눠준다.\n하지만 나눠주는 피는 자신의 피뿐이다.\n\n자신의 피를 필요치 않은 이들도\n여지없이 가위로 갈라 피를 들이붓는다.\n\n그렇기에 그것의 앞에는 피를 필요로 하는 자밖에 없다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It gives blood to those who need it.\nThe only blood it has to give is its own.\n\nEven those who don’t need a transfusion\nare bled dry with scissors, forced to accept.\n\nThus, its road is filled with receivers that need blood.
   PL: To coś daje krew tym, którzy jej potrzebują.\nAle daje tylko własną krew.\n\nNawet tym, którzy jego krwi nie potrzebują,\nbez wyjątku rozcina ciało nożycami i wlewa krew.\n\nDlatego przed nim stoją wyłącznie ci, którzy krwi potrzebują.
109. [Wydarzenie [901004] — opcja 1 — opcja wyboru] 피를 받는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].options[#0].message
   limit: do 120 znaków
   EN: Accept blood.
   PL: Przyjąć krew.
110. [Wydarzenie [901004] — opcja 1 — wariant 1 — rezultat wyboru] 그것은 매달아 둔 혈액 팩을 떼어내어 우리에게 내밀었다.\n\n우리가 받아드는 걸 보고,\n그것은 재빠르게 빈 혈액 팩을 매달았다.\n\n기이한 속도로 팩이 핏물로 차올라간다.\n\n그것은 자신이 해야 할 일을 마무리했다는\n듯이 아무렇지 않게 우리를 지나갔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It plucked a blood bag and handed it to us.\n\nSeeing us accept it,\nit quickly hung an empty one in its place.\n\nThe bag fills with blood at an uncanny pace.\n\nHaving fulfilled its duty, it strolled past us.
   PL: To coś odczepiło zawieszony worek z krwią i podało go nam.\n\nWidząc, że go przyjmujemy,\nszybko zawiesiło pusty worek.\n\nWorek z niesamowitą prędkością napełnia się krwią.\n\nPo czym to coś minęło nas obojętnie,\njakby wypełniło swój obowiązek.
111. [Wydarzenie [901004] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Keywordless E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (uniwersalny)
112. [Wydarzenie [901004] — opcja 2 — opcja wyboru] 피를 기부한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].options[#1].message
   limit: do 120 znaków
   EN: Donate blood.
   PL: Oddać krew.
113. [Wydarzenie [901004] — opcja 2 — wariant 1 — rezultat wyboru] 그것이 자신의 피를 계속해서\n나눈다는 것이 문득 서글펐다.\n\n우리는 그것에게 피를 나누기로 했다.\n\n기기긱\n그것에게 의사를 밝히자,\n그것은 마음에 들지 않는 듯이 울었다.\n\n그러고는 팔을 내민 자에게\n가위를 들어 그대로 팔뚝을 잘라냈다.\n\n기기긱\n그리고는 자신의 몸에 연결된\n수많은 관 중 하나를 단면에 꽂아 넣었다.\n\n그러자 팔이 생겨났다.\n흘러나온 피는 바닥에 그대로 엎질러져 있을 뿐이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901004].options[#1].result[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Its endless donation of blood\nwas a pitiful sight.\n\nWe decided to share some of our own.\n\nGIGIGIH.\nWhen we expressed our willingness to donate,\nit cried as if to signal its displeasure.\n\nThen, it raised a pair of scissors,\nchopping off the arm of the one who volunteered their blood.\n\nGIGIGIH.\nThen, it pulled out one of the tubes connected to its body,\nplugging it into the cut wound.\n\nAn arm soon grew back.\nThe spilled blood stayed on the floor.
   PL: Nagle zrobiło mi się smutno, że to coś\nbez końca oddaje własną krew.\n\nPostanowiliśmy oddać mu trochę naszej.\n\nZgrzyt-zgrzyt\nGdy wyraziliśmy tę wolę,\nto coś zawyło z wyraźnym niezadowoleniem.\n\nPo czym temu, kto wyciągnął rękę,\nuniosło nożyce i odcięło przedramię.\n\nZgrzyt-zgrzyt\nPotem jedną z licznych rurek podłączonych do swego ciała\nwetknęło w kikut.\n\nI wtedy ręka odrosła.\nWylana krew wciąż leży rozlana na podłodze.

## Wydarzenie interaktywne [901005]: 901005 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

114. [Wydarzenie [901005] — opis] 곡소리가 숲을 메운다.\n무엇이 서러워서 저렇게 목놓아 우는 걸까.\n\n숲의 가운데에 관이 하나 놓여있다.\n그 무엇이더라도 부디 관에서 나오지\n말아 달라는 듯 여러 끈이 동여매져 있다.\n\n하지만 관은 덜컹거리고 끼익거린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901005].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A wail fills the forest.\nYou can’t help but wonder what it’s so sorrowful for.\n\nThere’s a coffin in the middle of the woods.\nIt has been tied with multiple cords and ropes,\nin what appears to be a desperate attempt to keep its contents from escaping.\n\nHowever, the coffin continues to rumble and creak.
   PL: Lament wypełnia las.\nCo go tak zasmuciło, że zawodzi na cały głos?\n\nPośrodku lasu stoi trumna.\nOplatają ją liczne sznury, jakby błagały,\nby to, co w środku, za nic z niej nie wychodziło.\n\nAle trumna dygocze i skrzypi.
115. [Wydarzenie [901005] — opcja 1 — opcja wyboru] 관을 연다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901005].options[#0].message
   limit: do 120 znaków
   EN: Open the coffin.
   PL: Otworzyć trumnę.
116. [Wydarzenie [901005] — opcja 1 — podpowiedź efektu] 분노 · 탐식 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901005].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Gluttony Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
117. [Wydarzenie [901005] — opcja 2 — opcja wyboru] 그대로 둔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901005].options[#1].message
   limit: do 120 znaków
   EN: Leave it be.
   PL: Zostawić w spokoju.

## Wydarzenie interaktywne [901006]: 901006 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

118. [Wydarzenie [901006] — opis] '당신은 누구시길래 이곳까지 왔소?'\n\n종이가 바스락거리며 말을 건다.\n\n'안 그래도 급한 일거리가 있었는데,\n마침 잘됐군. 이 일을 맡아 주지 않겠소?'\n\n종이가 내민 종이에는 요란한 글자들이 쓰여있다.\n안타깝게도 나는 전혀 알아채지 못할 선과 점들이다.\n\n'어떻소? 해보지 않겠소?'
   źródło: ActionEvents_Mirror.json :: dataList[id=901006].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Who are you, and what brings you here?”\n\nA piece of paper rustles.\n\n“Well, you came just at the right time for me;\nI’ve urgent business that needs doing.\nWon’t you take the job?”\n\nIt held out another piece of paper with lousy letters written on it.\nUnfortunately, you can’t make sense of these lines and dots.\n\n“How’s about it? You up for it?”
   PL: “Kimże jesteś, że zawędrowałeś aż tutaj?”\n\nPapier szeleści, zagadując.\n\n“Akurat mam pilną robotę,\nwięc dobrze się składa. Nie podjąłbyś się jej?”\n\nNa papierze, który podsuwa mi papier, widnieją krzykliwe litery.\nNiestety, to kreski i kropki, z których nic nie rozumiem.\n\n“No jak? Nie spróbujesz?”
119. [Wydarzenie [901006] — opcja 1 — opcja wyboru] 고개를 끄덕인다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901006].options[#0].message
   limit: do 120 znaków
   EN: Nod.
   PL: Kiwnąć głową.
120. [Wydarzenie [901006] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901006].options[#1].message
   limit: do 120 znaków
   EN: Shake your head.
   PL: Odmówić.
121. [Wydarzenie [901006] — opcja 2 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901006].options[#1].messageDesc
   limit: do 120 znaków
   EN: Lust & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [901007]: 901007 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

122. [Wydarzenie [901007] — opis] '이것 봐요, 이 나비들 정말 아름답지 않나요?'\n\n'그리고 이 노을빛은 어떻구요!\n계속 이 길을 천천히 걸어보고 싶네요.'\n\n'당신도 잠시 여기서 숨을\n돌리고 쉬어가는 것이 어떤가요?'\n\n노란빛을 띤 무언가가 따스한 말투로 손짓하고 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Look at those butterflies! Aren’t they just beautiful?”\n\n“And gander at that sunset, too!\nReally makes you want to go for a stroll.”\n\n“Why don’t you stop for a moment\nand take a breather here?”\n\nSomething yellow gestures warmly at you.
   PL: “Niech pan spojrzy, czyż te motyle nie są piękne?”\n\n“A ta łuna zachodu!\nChciałoby się iść tą drogą powoli bez końca.”\n\n“Może i pan odsapnie tu chwilkę\ni odpocznie?”\n\nCoś żółtawego przywołuje mnie gestem, ciepłym głosem.
123. [Wydarzenie [901007] — opcja 1 — opcja wyboru] 잠시 쉬어간다
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].options[#0].message
   limit: do 120 znaków
   EN: Take a break.
   PL: Odpocząć chwilę
124. [Wydarzenie [901007] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Wydarzenie [901007] — opcja 1 — wariant 1 — rezultat wyboru] '여기까지 오느라 힘들지는 않았나요?'\n\n'이 나비를 보세요.\n쳐다만 보고 있어도 마음이 따스해진답니다.'\n\n그것의 말을 따라\n흐놀아지는 나비들을 쳐다보았다.\n마음이 따스하게 퍼지는 것이 느껴진다.\n\n'그 아이들이 당신들을 따라가고 싶은 모양이네요!'\n\n그 말처럼, 몇몇 나비 무리가\n자리를 떠도 계속해서 우리를 찾아왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].options[#0].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Wasn’t it tiring coming all the way here?”\n\n“Really, check out those butterflies.\nJust watching them will warm your heart.”\n\nYou looked at the butterflies as the voice suggested.\nThey indeed fill the heart with a certain warmth.\n\n“Looks like some of them want to tag along!”\n\nA kaleidoscope of butterflies started following you,\neven after you left that scenic spot.
   PL: “Ciężko było tu dotrzeć?”\n\n“Proszę popatrzeć na te motyle.\nWystarczy na nie patrzeć, a od razu robi się cieplej na sercu.”\n\nZgodnie z jego słowami\npopatrzyłem na trzepoczące motyle.\nCzuję, jak w sercu rozlewa się ciepło.\n\n“Zdaje się, że te maleństwa chcą iść z wami!”\n\nI rzeczywiście, nawet gdy odeszliśmy,\nkilka gromadek motyli wciąż do nas wracało.
126. [Wydarzenie [901007] — opcja 2 — opcja wyboru] 무시하고 떠난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].options[#1].message
   limit: do 120 znaków
   EN: Ignore it and leave.
   PL: Zignorować i odejść.
127. [Wydarzenie [901007] — opcja 2 — wariant 1 — rezultat wyboru] '아주 바쁘신가 보네요!'\n\n그것은 처음과 같이 우리에게 손짓하고 있었다.\n그것은 잘 가라는 배웅의 표시였을지도 모른다.\n\n'기회가 되면 또 봐요!'
   źródło: ActionEvents_Mirror.json :: dataList[id=901007].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You must be very busy then!”\n\nIt made the same gesture as when it first greeted us.\nPerhaps it was waving goodbye all along.\n\n“Another time, I suppose!”
   PL: “Pewnie bardzo się państwu spieszy!”\n\nTo coś machało do nas tak samo jak na początku.\nMoże był to gest pożegnania.\n\n“Do zobaczenia przy okazji!”

## Wydarzenie interaktywne [901008]: 901008 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

128. [Wydarzenie [901008] — opis] 구석구석 못이 박혀 아파하는 곰 인형이다.\n\n못 사이에 잔뜩 번진 핏자국으로\n고통받아온 나날들을 짐작할 수 있다.\n\n눈으로 추정되는 구멍은\n말라붙은 핏자국과 함께 텅 비어버렸다.\n\n그럼에도 불구하고 의무를 다하려는 듯,\n안아 줄 것처럼 팔을 벌리고 서 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A teddy bear suffers from having nails lodged into its body.\n\nThe bloodstains decorating it\nare a telling sign of all the time it spent in pain.\n\nThe holes where its eyes should be are empty.\nNothing but dry red marks remain inside.\n\nIn spite of that, it stands with its arms wide,\nendeavoring to fulfill its duty of giving hugs.
   PL: Pluszowy miś, cały nabity gwoździami, cierpi.\n\nPo plamach krwi rozlanych między gwoździami\nłatwo zgadnąć, ile dni przecierpiał.\n\nDziury, które pewnie były oczami,\nzionęły pustką, obwiedzione zaschniętą krwią.\n\nMimo to stoi z rozłożonymi ramionami, gotów przytulić,\njakby za wszelką cenę chciał spełnić swój obowiązek.
129. [Wydarzenie [901008] — opcja 1 — opcja wyboru] 못을 뺀다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#0].message
   limit: do 120 znaków
   EN: Remove the nails.
   PL: Wyciągnąć gwoździe.
130. [Wydarzenie [901008] — opcja 1 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Gloom Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
131. [Wydarzenie [901008] — opcja 2 — opcja wyboru] 반창고를 붙여준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#1].message
   limit: do 120 znaków
   EN: Bandage its wounds.
   PL: Nakleić plaster.
132. [Wydarzenie [901008] — opcja 2 — wariant 1 — rezultat wyboru] 반창고를 주머니에서 꺼내\n가슴의 구멍에 붙였다.\n\n피가 천천히 배어 나와 반창고를 적셨다.\n아직 그 상처가 많이 시려 보인다.\n\n한동안은 떨어질 일이 없게,\n반창고를 여러 개 덧붙였다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#1].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You applied bandages\nto the holes in its chest.\n\nBlood leaks and saturates them.\nThe wound still seems sore.\n\nYou gave it some extra dressing,\nmaking sure that it’ll last a good while.
   PL: Wyjąłem z kieszeni plaster\ni nakleiłem go na dziurę w piersi.\n\nKrew powoli przesiąkła i zmoczyła plaster.\nTa rana chyba wciąż mocno boli.\n\nŻeby długo nie odpadł,\nnakleiłem na wierzch jeszcze kilka plastrów.
133. [Wydarzenie [901008] — opcja 3 — opcja wyboru] 수감자들을 안아준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#2].message
   limit: do 120 znaków
   EN: Embrace the Sinners.
   PL: Przytulić Grzeszników.
134. [Wydarzenie [901008] — opcja 3 — podpowiedź efektu] 전투 승리 시, 출혈 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Bleed E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Krwawienie)
135. [Wydarzenie [901008] — opcja 3 — wariant 1 — rezultat wyboru] 못이 잔뜩 박힌 저 곰 인형과 포옹하는 것은 무리일 것 같다.\n\n대신, 수감자들을 한 번씩 안아주며 반응을 살피기로 했다.\n\n수감자들 대부분이 어색한 듯 밀쳐냈지만\n\n곰 인형은 부러운 듯 발을 동동 구른다.\n\n결국, 애정을 원했던 걸까?\n\n자신도 안아달라는 듯 우리를 향해 달려들기 시작했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901008].options[#2].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hugging that teddy bear would be very difficult, given all those nails protruding from its body.\n\nInstead, I decide to hug the Sinners one by one to see how it reacts.\n\nMost Sinners push me away, taken aback from the sudden awkwardness...\n\n... but the teddy bear impatiently stomps its feet, apparently jealous.\n\nPerhaps what it wanted was affection, after all?\n\nThe teddy bear rushes toward us, as if it's asking us to hug it as well.
   PL: Uścisk z tym misiem najeżonym gwoździami raczej nie wchodzi w grę.\n\nZamiast tego postanowiłem przytulić po kolei każdego z Grzeszników i obserwować reakcję.\n\nWiększość Grzeszników odepchnęła mnie, zmieszana,\n\nale miś z zazdrością przytupywał w miejscu.\n\nCzyżby przez cały czas pragnął czułości?\n\nRzucił się na nas, jakby domagał się, żeby i jego przytulić.

## Wydarzenie interaktywne [901009]: 901009 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

136. [Wydarzenie [901009] — opis] 조용히 촛불이 타들어 가는 곳.\n무언가를 적는 소리만이 공간을 채운다.\n\n거대한 살갗으로 만들어진 책을\n세 눈이 번갈아 가며 뚫어지게 쳐다본다.\n\n무엇을 보고 적는 것인지,\n아니면 생각하고 적는 것인지는\n모르지만 기록은 거침없다.\n\n파멸과 멸망을 열망하며\n써 내려가고 써 내려간다.\n\n어딘가의 예언이 될 수 있는 구절들이 적혀갈 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Candles quietly burn away.\nScribbling sounds are all that fill the air.\n\nA trio of eyes takes turns glaring\ninto a grand tome, bound in skin.\n\nYou can’t tell what it’s referencing,\nor if there is any deliberation in its writing;\nhands are busy nonetheless.\n\nYearning for destruction and doom,\nit writes and writes and writes.\n\nYou feel the passages it’s writing may be prophecies for someplace and sometime.
   PL: Miejsce, w którym w ciszy dopalają się świece.\nPrzestrzeń wypełnia tylko skrobanie pióra.\n\nTrzy oczy na zmianę wpatrują się uporczywie\nw księgę oprawioną w ogromny płat skóry.\n\nNie wiem, czy zapisuje to, co widzi,\nczy to, co myśli,\nale pisze bez wahania.\n\nPisze i pisze,\nłaknąc zagłady i zniszczenia.\n\nMam wrażenie, że spisuje wersety, które gdzieś mogą stać się proroctwem.
137. [Wydarzenie [901009] — opcja 1 — opcja wyboru] 촛불을 끈다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#0].message
   limit: do 120 znaków
   EN: Snuff out the candles.
   PL: Zgasić świece.
138. [Wydarzenie [901009] — opcja 1 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#0].messageDesc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Wydarzenie [901009] — opcja 1 — wariant 1 — rezultat wyboru] 주변에 있는 촛불을 하나씩 꺼트렸다.\n\n점점 공간은 어두워졌지만,\n그것의 기록은 멈출 생각이 없어 보였다.\n\n남은 불빛은,\n그것이 쥐고 있던 깃털 펜.\n\n그마저도 우리는 앗아가 버렸다.\n\n그러더니 아무것도 보이지 않게 되었다.\n\n남은 것은,\n손에 쥔 그 펜뿐.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#0].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You hushed the candles, one by one.\n\nThe space grew darker,\nbut its hands won’t stop.\n\nThe only light left\nwas on the quill it held.\n\nEven that was snuffed by our breaths.\n\nThen, the whole place went dark.\n\nAll that’s left\nis the pen in its hand.
   PL: Gasiliśmy po kolei świece dookoła.\n\nPrzestrzeń coraz bardziej ciemniała,\nale to coś ani myślało przestać pisać.\n\nOstatnim światłem\nbyło gęsie pióro w jego dłoni.\n\nI to mu odebraliśmy.\n\nWtedy wszystko pogrążyło się w ciemności.\n\nZostało tylko\npióro w naszej dłoni.
140. [Wydarzenie [901009] — opcja 2 — opcja wyboru] 책을 엿본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#1].message
   limit: do 120 znaków
   EN: Peek at the book.
   PL: Zajrzeć do księgi.
141. [Wydarzenie [901009] — opcja 2 — wariant 1 — rezultat wyboru] !@)(!@&)&*%(%@!@#*(#)*(%&!@#$\n\n@$*@)$ ?\n@#$!!@#* !\n@*()!%&$(^!!!!@&(@)
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: !@)(!@&)&*%(%@!@#*(#)*(%&!@#$\n\n@$*@)$ ?\n@#$!!@#* !\n@*()!%&$(^!!!!@&(@)
   PL: !@)(!@&)&*%(%@!@#*(#)*(%&!@#$\n\n@$*@)$ ?\n@#$!!@#* !\n@*()!%&$(^!!!!@&(@)
142. [Wydarzenie [901009] — opcja 3 — opcja wyboru] 초를 한 곳에 모은다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#2].message
   limit: do 120 znaków
   EN: Gather the candles together.
   PL: Zebrać świece w jednym miejscu.
143. [Wydarzenie [901009] — opcja 3 — podpowiedź efektu] 전투 승리 시, 화상 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#2].messageDesc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Wydarzenie [901009] — opcja 3 — wariant 1 — rezultat wyboru] 주변에 흩어져있는 초를 한 곳에 모았다.\n한데 모인 초 사이로 한줄기 바람이 지나가면, 촛불이 흔들리며 더욱 거세게 타오른다.\n@#$!!@#* !\n그 열기가 책에 닿자 세 눈이 희번득거리며 수감자들을 노려본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901009].options[#2].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gathered the scattered candles to a single spot.\nThe flames suddenly rise high when a gust of wind whooshes past the gathered candles.\n@#$!!@#*!\nAs soon as the pillar of flame touches the book, the three eyes all whip around to glare at the Sinners.
   PL: Zebrałem rozrzucone świece w jednym miejscu.\nGdy między nimi przemknął powiew, płomienie zachwiały się i buchnęły jeszcze mocniej.\n@#$!!@#* !\nGdy żar dosięgnął księgi, trzy oczy błysnęły białkami i wbiły wzrok w Grzeszników.

## Wydarzenie interaktywne [901010]: 901010 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

145. [Wydarzenie [901010] — opis] 붉은 방안에 종소리가 이따금씩 울려 퍼진다.\n그 소리는 낮고 가라앉는 울림이다.\n\n불상은 무언가를 외고 있다.\n무엇을 읊고 있는지는 알아듣지 못한다.\n\n하지만 기쁨이 아닌 것을\n중얼거리고 있음을 알 것만 같다.\n\n불상의 손가락은 놋쇠로 된 고리를 쥐고 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A bell occasionally tolls in the red room.\nIt’s a heavy, subduing sound.\n\nThe statue is chanting something.\nYou’re unable to recognize its words.\n\nBut, you feel that whatever it is,\nis not a joyous thing.\n\nThere’s a brass ring on the statue’s finger.
   PL: W czerwonym pokoju co jakiś czas rozbrzmiewa dzwon.\nTo niski, przygaszony pogłos.\n\nPosąg Buddy coś recytuje.\nNie rozumiem, co.\n\nAle chyba wiem, że mamrocze\ncoś, co nie jest radością.\n\nPalce posągu ściskają mosiężny pierścień.
146. [Wydarzenie [901010] — opcja 1 — opcja wyboru] 귀를 기울인다
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#0].message
   limit: do 120 znaków
   EN: Listen closer.
   PL: Nadstawić ucha
147. [Wydarzenie [901010] — opcja 1 — wariant 1 — rezultat wyboru] 눈을 감고 소리에 집중한다.\n무엇을 말하고 있는 것일까.\n\n이것이 말하는 것은 생각이다.\n\n생각을 말로 토해냄으로 자신을 비운다.\n그 무엇도 자신에 남아있지 않도록.\n\n그것이 불상이 찾아낸 자신을 잊는 방법이다.\n\n어느새 나 또한 사라져간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#0].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You close your eyes and focus on the sound.\nWhat is it saying?\n\nThis thing is uttering thoughts.\n\nEmpty oneself by verbalizing one’s thoughts.\nExpel everything within so that nothing remains.\n\nThat is the statue’s way of forgetting the self.\n\nYou sense yourself disappearing as well.
   PL: Zamykam oczy i skupiam się na dźwięku.\nCo on mówi?\n\nTo, co wypowiada, to myśli.\n\nWyrzucając myśli w słowach, opróżnia samego siebie.\nTak, by nic w nim nie zostało.\n\nTo sposób, w jaki posąg nauczył się zapominać o sobie.\n\nNim się obejrzę, i ja zaczynam znikać.
148. [Wydarzenie [901010] — opcja 1 — wariant 2 — rezultat wyboru] 눈을 감고 소리에 집중한다.\n무엇을 말하고 있는지에 더욱 집중한다.\n\n이것은 스스로의 생각을 설법한다.\n\n생각을 말해내는 것으로 자신을 비워내려 한다.\n\n그렇다면 나는 그것을 주워섬긴다.\n\n비워낸 것을 받아들여, 채워나간다.\n\n그것은 자신을 잊었으나, 나는 자신을 자각한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#0].result[#1]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You close your eyes and focus on the sound.\nYou are able to pay closer attention to what it is saying.\n\nIt is uttering its thoughts in the form of a mantra.\n\nIt is emptying itself by verbalizing its thoughts.\n\nIn that case, you will absorb its teachings.\n\nFill yourself with the sermon it has gouged out.\n\nWhile it has forgotten itself, you gain a clearer sense of self.
   PL: Zamykam oczy i skupiam się na dźwięku.\nJeszcze uważniej słucham, co mówi.\n\nGłosi kazanie z własnych myśli.\n\nWypowiadając myśli, próbuje opróżnić samego siebie.\n\nSkoro tak, ja je zbieram i powtarzam.\n\nPrzyjmuję to, co z siebie wyrzucił, i się tym napełniam.\n\nOn zapomniał o sobie, ja zaś siebie dostrzegam.
149. [Wydarzenie [901010] — opcja 2 — opcja wyboru] 놋쇠반지를 집는다
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#1].message
   limit: do 120 znaków
   EN: Take the brass ring.
   PL: Wziąć mosiężny pierścień
150. [Wydarzenie [901010] — opcja 2 — podpowiedź efektu] 색욕 · 탐식 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#1].messageDesc
   limit: do 120 znaków
   EN: Lust & Gluttony Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
151. [Wydarzenie [901010] — opcja 3 — opcja wyboru] 동전을 올려둔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#2].message
   limit: do 120 znaków
   EN: Place a coin.
   PL: Położyć monetę.
152. [Wydarzenie [901010] — opcja 3 — podpowiedź efektu] 전투 승리 시, 범용 E.G.O GIFT · 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Keywordless E.G.O Gift and a Sinking E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (uniwersalny) i E.G.O Gift (Zatonięcie)
153. [Wydarzenie [901010] — opcja 3 — wariant 1 — rezultat wyboru] 장엄한 불상 앞에 동전을 올렸다.\n끝없던 읊조림이 멎자, 방안에 종소리만이 공허하게 울려퍼진다.\n비워내던 것에 세속된 것이 닿아서일까?\n설법이 멈춘 자리에, 불상에 홀린 것들이 몰려든다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901010].options[#2].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You place a coin before the grand Buddha Mūrti.\nWith the ceaseless chanting gone, only the hollow echo of the bell bounces off the walls of the chamber.\nPerhaps the touch of secularity in the face of an emptying form has triggered something.\nThose taken by the Buddha Mūrti begin to swarm the void the chanting left behind.
   PL: Położyłem monetę przed majestatycznym posągiem Buddy.\nGdy niekończąca się recytacja ucichła, w pokoju rozbrzmiewał już tylko pusty dźwięk dzwonu.\nCzyżby to, co doczesne, dotknęło tego, co się opróżniało?\nTam, gdzie umilkło kazanie, zbiegają się istoty urzeczone posągiem.

## Wydarzenie interaktywne [901011]: 901011 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

154. [Wydarzenie [901011] — opis] 쓰레기장 골목길.\n비가 그친지 얼마 안 되어 꿉꿉하고 불쾌하다.\n\n그 골목에는 낡고 찢겨진 우산들이 모여있다.\n\n우산들이 들썩인다.\n자세히보니, 우산 속에 덩치가 큰 여우가 있다.\n\n우산은 여우의 등에 녹슨 쇠를 뿌리내렸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An alleyway garbage dump.\nIts atmosphere is stuffy and unpleasant thanks to the humidity from the rain.\n\nA pile of old and torn umbrellas sits in a corner.\n\nThe umbrellas jiggled.\nLooking closer, there’s a large fox underneath.\n\nThe umbrellas’ rusted iron blades have firmly rooted themselves in its back.
   PL: Zaułek przy śmietnisku.\nDopiero co przestało padać, jest duszno i obrzydliwie.\n\nW zaułku leżą stare, podarte parasole.\n\nParasole się poruszają.\nGdy przyjrzeć się bliżej, kryje się pod nimi wielki lis.\n\nParasole zapuściły w jego grzbiet korzenie z zardzewiałego żelaza.
155. [Wydarzenie [901011] — opcja 1 — opcja wyboru] 우산을 뽑는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#0].message
   limit: do 120 znaków
   EN: Pull out the umbrellas.
   PL: Wyrwać parasole.
156. [Wydarzenie [901011] — opcja 1 — wariant 1 — rezultat wyboru] 등에 뿌리내린 우산이 여우를 아프게 하는 것 같다.\n\n힘을 주어 뽑으니, 여우의 살갗이 함께 딸려 나왔다.\n\n여우는 날카로운 음성과 함께 우리를 노려보았다.\n\n그러고서는 입에 물고 있는 우산으로 힘껏 후려쳤다.\n\n이해보다 해결을 추구하는 마음을 끊어내듯.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#0].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Those umbrellas seem to be causing it pain.\n\nWhen you pull them out with force, bits of its flesh come off with them.\n\nThe fox yelped sharply and gave us a glare.\n\nThen, it smacked you with the umbrella in its mouth.\n\nIt seemed to reprimand your attitude of pursuing resolution without forethought.
   PL: Wygląda na to, że parasole wrośnięte w grzbiet sprawiają lisowi ból.\n\nGdy szarpnęliśmy mocno, wyszły razem z płatami jego skóry.\n\nLis przeszył nas wzrokiem, wydając przenikliwy pisk.\n\nPo czym z całej siły zdzielił nas parasolem trzymanym w pysku.\n\nJakby chciał uciąć tę skłonność, by naprawiać, zamiast rozumieć.
157. [Wydarzenie [901011] — opcja 2 — opcja wyboru] 쓰다듬는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#1].message
   limit: do 120 znaków
   EN: Pet the fox.
   PL: Pogłaskać.
158. [Wydarzenie [901011] — opcja 2 — podpowiedź efektu] 나태 · 색욕· 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#1].messageDesc
   limit: do 120 znaków
   EN: Lust & Sloth & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
159. [Wydarzenie [901011] — opcja 3 — opcja wyboru] 모여있는 우산을 가져간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#2].message
   limit: do 120 znaków
   EN: Take the gathered umbrellas.
   PL: Zabrać zgromadzone parasole.
160. [Wydarzenie [901011] — opcja 3 — podpowiedź efektu] 전투 승리 시, 범용 E.G.O GIFT · 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Keywordless E.G.O Gift and a Rupture E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (uniwersalny) i E.G.O Gift (Rozerwanie)
161. [Wydarzenie [901011] — opcja 3 — wariant 1 — rezultat wyboru] 해질 대로 해져서, 비 한 방울 막아주지 못하는 우산이 쌓여있다.\n\n왜 여우가 우산에 파묻혀 지냈는지 알 수 없지만, 모두 치우면 여우도 다른 장소로 가지 않을까.\n\n여우는 낡고 해진 우산이 소중한 것이라도 되는 듯 입에 물고 가져가지 말라는 듯 캥캥거린다.\n\n무엇을 해야할까.\n\n깊은 고민 끝에 여우에게 물릴 각오로 해진 우산을 가져왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901011].options[#2].result[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is a pile of weathered and torn umbrellas. They can no longer stop the falling rain.\n\nThere is no way to know why the fox remained buried under the umbrellas, but perhaps removing them all will inspire it to a move to a different spot.\n\nThe fox gently holds the old and worn umbrella in its mouth and yips at us, as though it did not want us to take it away.\n\nAfter a long consideration, we bring back a worn umbrella to the fox's mouth in hopes of letting it bite onto it.
   PL: Leży tu sterta parasoli tak zniszczonych, że nie zatrzymają ani kropli deszczu.\n\nNie wiem, czemu lis żyje zakopany w parasolach, ale może jeśli je uprzątniemy, przeniesie się gdzie indziej.\n\nLis chwyta w pysk stary, wytarty parasol, jakby był dla niego skarbem, i skomli, żebyśmy go nie zabierali.\n\nCo robić?\n\nPo długim namyśle, gotów na to, że lis mnie ugryzie, zabrałem zniszczony parasol.

## Wydarzenie interaktywne [901013]: 901013 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

162. [Wydarzenie [901013] — opis] 조용히 타들어 가는 촛불 소리가 들린다.\n좁고 답답한 이 방안에 나무 인형 하나가 서 있다.\n\n이 방을 가득 채운 부적은 소원의 부적일까.\n\n나무 인형이 바라는 것이 있는 것일까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You hear the quiet flickering of candles.\nIn this cramped room, you find a wooden doll, standing.\n\nAre the talismans filling the room for a wish?\n\nDoes this wooden doll wish for anything?
   PL: Słychać ciche skwierczenie dopalających się świec.\nW tym ciasnym, dusznym pokoju stoi drewniana lalka.\n\nCzy talizmany, którymi oklejono cały pokój, to talizmany życzeń?\n\nCzy ta drewniana lalka czegoś pragnie?
163. [Wydarzenie [901013] — opcja 1 — opcja wyboru] 인형에 붙어있는 부적을 뗀다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#0].message
   limit: do 120 znaków
   EN: Remove the doll’s talismans.
   PL: Zerwać talizmany z lalki.
164. [Wydarzenie [901013] — opcja 1 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Rupture E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Rozerwanie)
165. [Wydarzenie [901013] — opcja 1 — wariant 1 — rezultat wyboru] 부적을 떼자 나무 인형이 무릎을 꿇었다.\n\n부적을 가져가지 말아 달라는 간청일까,\n아니면 고맙다는 감사의 표현일까.\n\n지금은 알지 못할 사실이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#0].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After you removed them, the doll knelt.\n\nIs it begging you not to take it,\nor is it a gesture of gratitude?\n\nYou won’t know for now.
   PL: Gdy zerwałem talizmany, drewniana lalka uklękła.\n\nCzy błaga, by ich nie zabierać,\nczy tak wyraża wdzięczność?\n\nTego na razie nie wiadomo.
166. [Wydarzenie [901013] — opcja 2 — opcja wyboru] 방에 붙어있는 부적을 뗀다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#1].message
   limit: do 120 znaków
   EN: Remove the wall talismans.
   PL: Zerwać talizmany ze ścian.
167. [Wydarzenie [901013] — opcja 2 — podpowiedź efektu] 나태 · 분노 유리 판정 성공 시, 다음 선택지의 선택에 따라 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#1].messageDesc
   limit: do 140 znaków
   EN: Sloth & Wrath Advantage check. Then, maybe gain a Poise E.G.O Gift depending on the subsequent choice
   PL: Test z ułatwieniem (Lenistwo · Gniew). Sukces: zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Oddech)
168. [Wydarzenie [901013] — opcja 3 — opcja wyboru] 모든 부적을 뗀다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#2].message
   limit: do 120 znaków
   EN: Remove all talismans.
   PL: Zerwać wszystkie talizmany.
169. [Wydarzenie [901013] — opcja 3 — podpowiedź efektu] 전투 승리 시, 파열 E.G.O GIFT · 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Rupture E.G.O Gift and a Poise E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Rozerwanie) i E.G.O Gift (Oddech)
170. [Wydarzenie [901013] — opcja 3 — wariant 1 — rezultat wyboru] 눈에 보이는 모든 부적을 떼기 시작했다.\n나무 인형이 어쩔 줄 몰라하며 방 안을 서성인다.\n무시하고 계속 떼어냈다.\n붙어있는 부적이 거의 남지 않자, 나무 인형은 그만두라는 듯 수감자들 앞을 가로막았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901013].options[#2].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We start removing every single talisman in the room.\n\nThe wooden doll paces here and there, uneasy and anxious.\n\nWe ignore it and continue removing the talismans.\n\nAs we were almost finished with removing the talismans, the wooden doll stands before the Sinners as though to tell them that enough is enough.
   PL: Zacząłem zrywać każdy talizman, jaki widziałem.\nDrewniana lalka krąży po pokoju, nie wiedząc, co począć.\nZignorowałem ją i zrywałem dalej.\nGdy talizmanów prawie już nie zostało, drewniana lalka zastąpiła Grzesznikom drogę, jakby kazała przestać.

## Wydarzenie interaktywne [90101302]: 90101302 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

171. [Wydarzenie [90101302] — opcja 1 — opcja wyboru] 계속 떼어낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101302].options[#0].message
   limit: do 120 znaków
   EN: Continue.
   PL: Zrywać dalej.
172. [Wydarzenie [90101302] — opcja 1 — podpowiedź efektu] 선택 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90101302].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Poise E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Oddech)
173. [Wydarzenie [90101302] — opcja 1 — wariant 1 — rezultat wyboru] 무언가에 홀린 듯 방에 있는\n부적들을 떼어내기 시작했다.\n\n그러자 꺼져있던 촛불에\n하나씩 불이 옮겨붙었고,\n\n좁은 방 안은 이미 새하얄\n정도로 밝은 방이 되어버렸다.\n\n그 가운데에, 나무 인형은\n자유로워진 모양새가 되어 있었다.\n\n그것은 뚜벅뚜벅 걸어오더니,\n손을 내밀어 무언가를 쥐어주었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101302].options[#0].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You followed the urge\nto remove every talisman from the room.\n\nAs you did, the candles lit up one by one…\n\nUntil the room was filled\nwith a pale brightness.\n\nThe wooden doll at the center\nseemed to be liberated from a binding force.\n\nIt walked to you,\noffering an object.
   PL: Jak urzeczony zacząłem zrywać\ntalizmany w pokoju.\n\nWtedy zgasłe świece\njedna po drugiej zajęły się ogniem,\n\na ciasny pokój rozjaśnił się\naż do białości.\n\nPośrodku stała drewniana lalka,\nwyglądająca na uwolnioną.\n\nPodeszła ciężkim krokiem,\nwyciągnęła rękę i coś mi wręczyła.
174. [Wydarzenie [90101302] — opcja 2 — opcja wyboru] 그만둔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101302].options[#1].message
   limit: do 120 znaków
   EN: Stop.
   PL: Przestać.
175. [Wydarzenie [90101302] — opcja 2 — wariant 1 — rezultat wyboru] 아무 일도 일어나지 않았다.\n인형은 그저 그곳에서 삐걱거릴 뿐이다.\n\n손에 쥔 부적은 어느새 끈적한\n피가 되어 손가락 사이로 흘러내렸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101302].options[#1].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nothing happened.\nThe doll would simply stand there, producing small noises.\n\nThe talismans in hand have turned into sticky blood,\nslipping between your fingers.
   PL: Nic się nie stało.\nLalka tylko skrzypi w miejscu.\n\nTalizmany w dłoni zamieniły się w lepką\nkrew i spłynęły między palcami.

## Wydarzenie interaktywne [901014]: 901014 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

176. [Wydarzenie [901014] — opis] 고통 소리가 뜨거운 열기 속에서 울려 퍼진다.\n짐승의 소리인지 사람의 소리인지 구분하기 힘들다.\n\n지글거리며 타는 소리와 살이 타는\n냄새가 공간 속에 스며든다.\n\n'제발! 물 한 모금이라도,\n누가 물 한 모금이라도 나에게 줘!'
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A pained moan echoes across the heat.\nIt’s hard to tell if it comes from a beast or a human.\n\nA sizzle spreads into the air\nalong with the smell of burning flesh.\n\n“Please! I need water!\nWon’t someone give me water to drink?”
   PL: W palącym żarze rozbrzmiewają odgłosy cierpienia.\nTrudno odróżnić, czy to zwierzę, czy człowiek.\n\nPrzestrzeń przesiąka skwierczeniem\ni swądem palonego mięsa.\n\n“Błagam! Choć łyk wody,\nniech ktoś da mi choć łyk wody!”
177. [Wydarzenie [901014] — opcja 1 — opcja wyboru] 물을 준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#0].message
   limit: do 120 znaków
   EN: Give water.
   PL: Dać wody.
178. [Wydarzenie [901014] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Wydarzenie [901014] — opcja 1 — wariant 1 — rezultat wyboru] 물을 입 안으로 흘려 넣자,\n곧바로 속에서 수증기가 터져 나온다.\n\n달궈진 몸은 물 한 모금조차 허락하지 않는다.\n\n물이 끓어 터진 괴로움 때문인지,\n갈증을 달래지 못한 아쉬움 때문인지 모르겠지만,\n황소는 날뛰며 여기저기 몸을 부딪친다.\n\n그리고 우리에게도 달려들어 달궈진 몸통을 부딪친다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#0].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You pour some water into the mouth,\nonly for it to immediately burst into steam.\n\nIts scorching body won’t allow a single drop in.\n\nWhether from the pain inflicted by scalds,\nor the frustration of unquenched thirst,\nthe bull is thrown into a rampage, ramming into walls.\n\nWe are not spared from its wrathful charge.
   PL: Gdy wlałem wodę do pyska,\nz wnętrza natychmiast buchnęła para.\n\nRozgrzane ciało nie przyjmie nawet łyka wody.\n\nCzy to z bólu po wrzątku, który w nim wybuchł,\nczy z żalu, że nie ugasił pragnienia,\nbyk szaleje i obija się o wszystko wokół.\n\nAż w końcu rzuca się i na nas, uderzając rozgrzanym cielskiem.
180. [Wydarzenie [901014] — opcja 2 — opcja wyboru] 물을 주지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#1].message
   limit: do 120 znaków
   EN: Don’t give water.
   PL: Nie dawać wody.
181. [Wydarzenie [901014] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#1].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Wydarzenie [901014] — opcja 2 — wariant 1 — rezultat wyboru] 몸을 치켜들고 싶지만 치켜들 수 없는 몸으로\n황소는 땅 가운데에서 크게 울부짖는다.\n\n그 소리가 너무 고통스러워 문득 울고만 싶어진다.\n\n깊고 깊은 울음이 내내 허공을 맴돌았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unable to even lift its body,\nthe bull lets out a great bellow.\n\nIt is a sorrowful wail that brings a tear to your eye.\n\nA deep, mournful cry rang through the air for a long time.
   PL: Ciałem, które chciałoby się dźwignąć, a nie może,\nbyk ryczy przeraźliwie pośrodku ziemi.\n\nTen dźwięk jest tak bolesny, że nagle samemu chce się płakać.\n\nGłęboki, głęboki płacz długo krążył w powietrzu.
183. [Wydarzenie [901014] — opcja 3 — opcja wyboru] 물을 마신다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#2].message
   limit: do 120 znaków
   EN: Drink water.
   PL: Wypić wodę.
184. [Wydarzenie [901014] — opcja 3 — podpowiedź efektu] 전투 승리 시, 범용 E.G.O GIFT · 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Keywordless E.G.O Gift and a Burn E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (uniwersalny) i E.G.O Gift (Oparzenie)
185. [Wydarzenie [901014] — opcja 3 — wariant 1 — rezultat wyboru] 달궈진 놋쇠 안으로 물을 흘려보낸다고 의미가 있을까.\n대신 더운 열기에 힘들어하는 수감자들에게 물을 마시게 했다.\n황소가 절규하듯이 울부짖는다.\n그래도 수감자들이 목을 축여서 다행이야.\n그렇게 생각할 때쯤 황소가 우리를 노리듯 정면으로 달려든다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901014].options[#2].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems a bit pointless to pour water in there.\nYou give water to the Sinners, who were sweating and suffering in the sweltering heat, instead.\nThe bull roars in despair...\n... But at least the Sinners each got to take a sip of water.\nEven before you finish the thought, the bull begins to charge in your direction.
   PL: Czy jest sens wlewać wodę do rozżarzonego mosiądzu?\nZamiast tego dałem pić Grzesznikom wymęczonym upałem.\nByk ryczy, jakby wył z rozpaczy.\nDobrze chociaż, że Grzesznicy zwilżyli gardła.\nLedwie o tym pomyślałem, byk rzucił się prosto na nas.

## Wydarzenie interaktywne [901016]: 901016 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

186. [Wydarzenie [901016] — opis] 향기와 악취가 뒤섞인 동굴이다.\n\n'오랜만의 손님이군! 뭐라도 대접해야 할 텐데.'\n\n'여기서 먹을 수 있는 건 다 먹어버린 것 같아서 말이지.'\n\n'보다시피, 남은 건 손에 든 요정주 한잔이야.'\n\n'요정주라도 한잔할래?'\n\n두툼하고 끈적한 손이 이쪽을 향한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The cavern is full of smells, good and bad.\n\n“Been a while since I had visitors! I oughta give you a right treat.”\n\n“Plum outta luck for eatery, I’ve already had all the food.”\n\n“Straight as you can see, this glass o’ fairy wine is all I have.”\n\n“Would ya care for a drink?”\n\nA thick, slimy hand makes its offer.
   PL: Jaskinia, w której woń miesza się ze smrodem.\n\n“Gość, i to po tak długim czasie! Trzeba cię czymś poczęstować.”\n\n“Tylko że chyba zjadłem już wszystko, co się tu dało zjeść.”\n\n“Jak widać, została mi tylko czarka nalewki z wróżek.”\n\n“Napijesz się choć nalewki z wróżek?”\n\nGruba, lepka dłoń wyciąga się w moją stronę.
187. [Wydarzenie [901016] — opcja 1 — opcja wyboru] 고개를 끄덕인다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#0].message
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Wydarzenie [901016] — opcja 1 — wariant 1 — rezultat wyboru] 역겨운 냄새가 가득한 잔이다.\n곰팡내 가득한 신발에 꽃향기 탈취제를\n뿌려 새로 생겨나는 냄새와 같다.\n\n잔에 담긴 액체에는 요정들의 팔다리가 떠 있다.\n\n'양껏 들게!'
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#0].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The glass smells awful.\nIt stinks like a moldy shoe\nsprayed with some flowery air freshener.\n\nThe limbs of fairies float in the liquid.\n\n“Help yourself!”
   PL: Czarka bije obrzydliwym zapachem.\nTak pachnie spleśniały but\npsiknięty kwiatowym odświeżaczem.\n\nW płynie unoszą się rączki i nóżki wróżek.\n\n“Pij do woli!”
189. [Wydarzenie [901016] — opcja 2 — opcja wyboru] 고개를 젓는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#1].message
   limit: do 120 znaków
   EN: Shake your head.
   PL: Pokręcić głową.
190. [Wydarzenie [901016] — opcja 2 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Tremor E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Drżenie)
191. [Wydarzenie [901016] — opcja 2 — wariant 1 — rezultat wyboru] 호의였을지 모르는 제안을 거절한다.\n\n'그래? 사양하진 않아도 되는데.'\n\n초록빛 덩어리는 다시 물어볼 필요는 없다는 듯\n잔에 든 내용물을 입에 털어 넣었다.\n\n'그냥 보내긴 그러니,\n이 잔이라도 가져가는 건 어때?'\n\n잔을 받아보니,\n안에는 아직도 초록빛 물체가 차 있었다.\n\n무얼 마신 건지 도저히 알 수가 없다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#1].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You turn down the possibly cordial offer.\n\n“Really now? No need to hold back.”\n\nThe green blob swallowed down the contents in one gulp,\nnot bothering to ask you twice.\n\n“Well, can’t have a visitor leave empty-handed.\nWhy don’tcha take this glass at the very least?”\n\nLooking into it,\nyou still find the green substance inside.\n\nThere’s no way at all to tell what it drank.
   PL: Odmawiam propozycji, która mogła być życzliwa.\n\n“Tak? Nie musisz się krępować.”\n\nZielona bryła, jakby nie widziała potrzeby pytać drugi raz,\nwychyliła zawartość czarki jednym haustem.\n\n“Głupio tak cię puścić z niczym,\nweź chociaż tę czarkę, co?”\n\nGdy wziąłem czarkę,\nw środku wciąż była zielona substancja.\n\nNie mam pojęcia, co to coś wypiło.
192. [Wydarzenie [901016] — opcja 3 — opcja wyboru] 손을 쳐낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#2].message
   limit: do 120 znaków
   EN: Slap away the hand.
   PL: Odtrącić dłoń.
193. [Wydarzenie [901016] — opcja 3 — podpowiedź efektu] 전투 승리 시, 진동 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Tremor E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Drżenie)
194. [Wydarzenie [901016] — opcja 3 — wariant 1 — rezultat wyboru] 두툼한 손에 쥐여진 잔이 바닥에 떨어진다.\n요정들의 팔다리와 초록빛의 액체가 사방에 흩뿌려진다.\n'손님이 아니라 진상이었군.'\n덩어리의 배에 있던 입이 쩍 벌어지더니, 시큼한 냄새의 액체가 우리를 향해 쏟아진다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901016].options[#2].result[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The glass in its thick hands clatters to the floor,\nspilling fairy limbs and green fluid everywhere.\n'Some visitors you are! How rude!'\nThe mouth on the blob's abdomen splits open and spews sour fluid in our direction.
   PL: Czarka wypada z grubej dłoni na ziemię.\nRączki i nóżki wróżek oraz zielony płyn rozpryskują się wokoło.\n“Nie gość, tylko cham.”\nUsta na brzuchu bryły rozwierają się szeroko i chlusta z nich na nas kwaśno cuchnący płyn.

## Wydarzenie interaktywne [90101601]: 90101601 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

195. [Wydarzenie [90101601] — opcja 1 — opcja wyboru] 모두와 나누어 마신다
   źródło: ActionEvents_Mirror.json :: dataList[id=90101601].options[#0].message
   limit: do 120 znaków
   EN: Share it with everyone.
   PL: Wypić razem ze wszystkimi
196. [Wydarzenie [90101601] — opcja 1 — wariant 1 — rezultat wyboru] 한 잔이라고 해도 꽤 커다란 잔이다.\n\n모두와 함께 나누어 마실까 싶어,\n천천히 나누어 마셨다.\n\n기분 나쁜 촉감이 목구멍을 괴롭혔지만,\n생각보다 맛은 좋았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101601].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The glass is rather large for just one person.\n\nYou decide to share it with everyone,\nand slowly sip your portion.\n\nAn unpleasant texture tingled your throat,\nbut it was surprisingly tasty otherwise.
   PL: Jak na jedną czarkę, jest dość pokaźna.\n\nPomyślałem, że podzielimy się wszyscy,\ni powoli piliśmy po trochu.\n\nObrzydliwa konsystencja drażniła gardło,\nale smakowało lepiej, niż się spodziewałem.
197. [Wydarzenie [90101601] — opcja 2 — opcja wyboru] 한명이 전부 마신다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101601].options[#1].message
   limit: do 120 znaków
   EN: Let one person drink it all.
   PL: Niech jedna osoba wypije wszystko.
198. [Wydarzenie [90101601] — opcja 2 — wariant 1 — rezultat wyboru] 목이 마른 자가 모두 마시게 했다.\n\n생각보다 맛은 좋았다고 하지만,\n계속해서 헛구역질을 하고 있다.\n\n기분 나쁜 촉감이 목에 남아있다는 듯하다.\n종종 씹히는 작은 요정의 몸체가 비릿하다고도 한다.\n\n갈증은 해소된 듯하지만,\n무언가 다른 문제가 생긴 것 같기도 하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90101601].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You had the thirstiest one drink it all.\n\nIt apparently tastes pretty good,\nbut they kept heaving.\n\nThere’s an odd, bothering feeling in their throat.\nThey also complained that the bits of fairy flesh are bitter.\n\nTheir thirst was quenched,\nbut it might have only been replaced with another problem.
   PL: Kazałem wypić wszystko temu, kto był najbardziej spragniony.\n\nPodobno smakowało lepiej, niż się spodziewał,\nale wciąż ma odruchy wymiotne.\n\nObrzydliwe wrażenie najwyraźniej zostało mu w gardle.\nMówi też, że chrupiące czasem w zębach ciałka wróżek mają rybi posmak.\n\nPragnienie chyba ugasił,\nale wygląda na to, że pojawił się inny problem.

## Wydarzenie interaktywne [901017]: 901017 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

199. [Wydarzenie [901017] — opis] 옳고 그름을 기록한다.\n그분이 내린 옳고 그름을, 그것은 기록한다.\n\n그저 기록할 뿐, 판단하지 않는다.\n판단은 보좌의 일이 아니기 때문일 것이다.\n\n보좌는 침묵과 함께 에메랄드빛 석판을 건넸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901017].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It records right and wrong.\nIts job is to record the judgement of the one above.\n\nIt does not assess what it writes.\nTo lay down judgement is not a secretary’s role.\n\nThe scribe silently presented an emerald tablet.
   PL: Zapisuje dobro i zło.\nTo, co Ten na górze uznał za dobre i złe, ono zapisuje.\n\nTylko zapisuje, nie osądza.\nOsądzanie nie należy bowiem do pomocnika.\n\nPomocnik w milczeniu podał szmaragdową tablicę.
200. [Wydarzenie [901017] — opcja 1 — opcja wyboru] 석판을 읽는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901017].options[#0].message
   limit: do 120 znaków
   EN: Read the tablet.
   PL: Przeczytać tablicę.
201. [Wydarzenie [901017] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901017].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Pride Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha): otrzymujesz E.G.O Gift (uniwersalny)
202. [Wydarzenie [901017] — opcja 2 — opcja wyboru] 석판의 글자를 지운다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901017].options[#1].message
   limit: do 120 znaków
   EN: Scrape out the letters.
   PL: Zetrzeć napis z tablicy.
203. [Wydarzenie [901017] — opcja 2 — wariant 1 — rezultat wyboru] 날카로운 물건을 꺼내 글자를 긁어냈다.\n그것은 그저 가만히 서 있을 뿐이다.\n\n그것이 당신의 판단이라면 그 또한 옳을 것이라는 듯.\n\n어느 순간 석판은 파삭거리며\n부러지더니, 흙처럼 흩어졌다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901017].options[#1].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You use a sharp implement to scrape out the letters.\nIt stood still, giving no response.\n\nIt seems to accept your judgement as valid.\n\nAt one point, the tablet began to break,\nand eventually crumbled into dust.
   PL: Wyjąłem coś ostrego i zeskrobałem litery.\nTo coś tylko stoi bez ruchu.\n\nJakby mówiło, że skoro taki jest twój osąd, to i on jest słuszny.\n\nW pewnej chwili tablica z chrzęstem\npękła i rozsypała się jak ziemia.

## Wydarzenie interaktywne [901018]: 901018 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

204. [Wydarzenie [901018] — opis] 이 표지판은 무엇을 가리키는 걸까.\n자신을 나무에 동여매어 무언가를 알리고 있다.\n\n절박하게 알리는 그 모습은 애처롭기까지 하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What does this signboard say?\nIt hangs itself on a tree, trying to make its content known.\n\nIts desperation is almost pitiable.
   PL: Na co wskazuje ten drogowskaz?\nPrzywiązał się do drzewa i coś obwieszcza.\n\nRozpacz, z jaką to robi, jest wręcz żałosna.
205. [Wydarzenie [901018] — opcja 1 — opcja wyboru] 장미를 딴다
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#0].message
   limit: do 120 znaków
   EN: Pick a rose.
   PL: Zerwać różę
206. [Wydarzenie [901018] — opcja 1 — podpowiedź efektu] 탐식 · 질투 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Envy Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
207. [Wydarzenie [901018] — opcja 2 — opcja wyboru] 가시덩굴을 풀어낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#1].message
   limit: do 120 znaków
   EN: Unravel the brambles.
   PL: Rozplątać ciernie.
208. [Wydarzenie [901018] — opcja 2 — wariant 1 — rezultat wyboru] 덩굴을 풀어내려 할 때마다\n누런 살점이 투둑투둑 떨어진다.\n\n몸을 조이고 상처를 내 고통을 주는 줄 알았던 덩굴은\n아이러니하게도 형체를 잃지 않도록 도와주고 있다.\n\n살점을 잃어만 가는 모습에 몸부림치는 몸통은\n주변에 널린 꽃송이들로 비명을 지른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#1].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As you try to untangle the vines,\nsallow bits of flesh fall off.\n\nThe thorny brambles you thought were a source of constricting pain\nironically had been keeping the body together.\n\nThe body writhes as its flesh falls apart.\nBlossoms of flowers sprawled on the ground substitute its screams.
   PL: Przy każdej próbie rozplątania pnączy\nodpadają z plaśnięciem płaty pożółkłego mięsa.\n\nPnącza, które, jak sądziłem, ściskają i ranią ciało, zadając ból,\nna ironię pomagają mu nie stracić kształtu.\n\nKorpus, który wije się, tracąc kolejne płaty mięsa,\nkrzyczy kwiatami rozsianymi dookoła.
209. [Wydarzenie [901018] — opcja 3 — opcja wyboru] 표지판을 넘어뜨린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#2].message
   limit: do 120 znaków
   EN: Knock down the sign.
   PL: Przewrócić drogowskaz.
210. [Wydarzenie [901018] — opcja 3 — podpowiedź efektu] 전투 승리 시, 파열 E.G.O GIFT · 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Rupture E.G.O Gift and a Bleed E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Rozerwanie) i E.G.O Gift (Krwawienie)
211. [Wydarzenie [901018] — opcja 3 — wariant 1 — rezultat wyboru] 무엇을 그리 절박하게 알리고 싶어했는지 모르겠지만.\n올바른 것을 가리킬 것 같진 않다.\n다음에 헷갈리지 않도록 수감자를 시켜 표지판을 넘어뜨렸다.\n그러자 장미덩쿨이 다시 표지판을 일으켜 세우고, 사방에 장미가 피어나기 시작한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901018].options[#2].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's no way to tell what it's so desperately trying to share.\nBut it's unlikely that it points to anything of worth.\nYou order one of the Sinners to knock down the sign, just in case it gets you lost later.\n... The brambles suddenly begin to gather, raising the sign back up. Roses begin to bloom in all directions.
   PL: Nie wiem, co tak rozpaczliwie chciał obwieścić.\nRaczej nie wskazuje właściwej drogi.\nŻebyśmy się następnym razem nie pomylili, kazałem jednemu z Grzeszników go przewrócić.\nWtedy różane pnącza znów postawiły drogowskaz, a wokoło zaczęły rozkwitać róże.

## Wydarzenie interaktywne [901019]: 901019 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

212. [Wydarzenie [901019] — opis] 소금 내와 악취가 섞인 황량한 갯벌이다.\n그나마 남아있는 옥빛 바닷물은\n이미 무엇도 품고 있는 것 같지 않다.\n\n눈앞에 거대한 조개가 걸어가고 있다.\n조개가 걸을 때마다 악취가 뒤섞인 녹색 오물을 뿌린다.\n\n더러운 것을 조개가 머금은 걸까,\n조개한테서 더러운 것들이 나오고 있는 걸까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The barren mudflat reeks of salt and rot.\nWhat little jade-colored seawater is left there\ndoesn’t seem to have anything inside.\n\nA giant clam walks before you.\nWith each step it takes, it sprays a fetid green muck.\n\nIs the clam the source of the contamination,\nor is it working to contain the filth?
   PL: Jałowe błota pływowe, cuchnące solą i zgnilizną.\nResztki nefrytowej wody morskiej\nchyba nie kryją w sobie już niczego.\n\nPrzede mną kroczy olbrzymi małż.\nZ każdym krokiem rozpryskuje cuchnący zielony szlam.\n\nCzy to małż wchłonął brud,\nczy to z małża wylewa się brud?
213. [Wydarzenie [901019] — opcja 1 — opcja wyboru] 녹색물질을 담는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#0].message
   limit: do 120 znaków
   EN: Sample the green substance.
   PL: Nabrać zielonej substancji.
214. [Wydarzenie [901019] — opcja 1 — podpowiedź efektu] 탐식 · 우울 유리 판정 성공 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Gloom Advantage check. Pass to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Przebicie)
215. [Wydarzenie [901019] — opcja 2 — opcja wyboru] 다가간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#1].message
   limit: do 120 znaków
   EN: Approach it.
   PL: Podejść.
216. [Wydarzenie [901019] — opcja 2 — wariant 1 — rezultat wyboru] 녹색 오물을 헤치고 다가간다.\n\n오물이 가득한 벌에 발이\n잠길 때마다 끔찍한 고통이 따라온다.\n\n더 이상 앞으로 나아갈 수 없다.\n\n걷기 힘든 장소인 것도 이유이지만,\n더 걷다간 다리가 녹아내릴 것만 같았다.\n\n잠시 그렇게 망설였던 순간,\n그것은 순식간에 다른 곳으로 이동해 버렸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wade through the virescence.\n\nWith each step, the foul mud\nbrings terrible pain to one’s feet.\n\nYou can no longer move forward.\n\nBesides struggling to wade through,\nyou worry that your legs might slough off if you go farther.\n\nWhile you were hesitating,\nthe clam walked off into the distance.
   PL: Brnę przez zielony szlam.\n\nZa każdym razem, gdy stopy zapadają się\nw bagno pełne szlamu, przychodzi straszny ból.\n\nNie mogę iść dalej.\n\nNie tylko dlatego, że trudno tu iść;\nczułem, że jeśli pójdę dalej, nogi mi się roztopią.\n\nI w tej krótkiej chwili wahania\nto coś w mgnieniu oka przeniosło się gdzie indziej.
217. [Wydarzenie [901019] — opcja 3 — opcja wyboru] 녹색물질을 던진다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#2].message
   limit: do 120 znaków
   EN: Throw the green substance at it.
   PL: Rzucić zieloną substancją.
218. [Wydarzenie [901019] — opcja 3 — podpowiedź efektu] 전투 승리 시, 관통 E.G.O GIFT · 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Pierce E.G.O Gift and a Tremor E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Przebicie) i E.G.O Gift (Drżenie)
219. [Wydarzenie [901019] — opcja 3 — wariant 1 — rezultat wyboru] 유리병에 녹색 물질을 담는다.\n그것을 거대한 조개의 입으로 던져넣는다.\n갑작스레 입에 들어온 오물이 당혹스러운 걸까.\n유리병을 바닥에 뱉어낸 조개가 오물 사이를 뚫고 이쪽으로 달려온다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901019].options[#2].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gather the green substance into a glass bottle...\n... and chuck it into the giant clam's maw.\nPerhaps you caught it off guard by throwing a bottle full of filth into its mouth.\nThe clam spits out the bottle and begins crashing through the filth in your direction.
   PL: Nabieram zielonej substancji do szklanej butelki.\nI wrzucam ją w paszczę olbrzymiego małża.\nCzyżby szlam, który nagle wpadł mu do paszczy, tak go zaskoczył?\nMałż wypluwa butelkę na ziemię i przedziera się przez szlam prosto na nas.

## Wydarzenie interaktywne [901020]: 901020 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

220. [Wydarzenie [901020] — opis] 하얗지만 어두운 꽃들의 밭이 펼쳐져 있다.\n이곳의 하늘은 붉고 바람은 스산하다.\n\n꽃밭 한가운데에서 거대한 꽃 하나가 하늘하늘 움직인다.\n\n마치 멀리서 누군가 손짓하는 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A field of white, yet somehow dark flowers is ahead.\nThe sky is red, the air windy and bleak.\n\nOne giant flower flutters amidst the field.\n\nIt resembles a person waving from afar.
   PL: Rozciąga się pole kwiatów białych, a jednak ciemnych.\nNiebo jest tu czerwone, a wiatr ponury.\n\nPośrodku pola kołysze się lekko jeden olbrzymi kwiat.\n\nZupełnie jakby ktoś z daleka przywoływał gestem.
221. [Wydarzenie [901020] — opcja 1 — opcja wyboru] 다가간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#0].message
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Wydarzenie [901020] — opcja 1 — podpowiedź efektu] 탐식 · 색욕 유리 판정 진행 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony & Lust Advantage check to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Żądza): otrzymujesz E.G.O Gift (Krwawienie)
223. [Wydarzenie [901020] — opcja 2 — opcja wyboru] 나도 손짓 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#1].message
   limit: do 120 znaków
   EN: Wave back.
   PL: Też do niego pomachać.
224. [Wydarzenie [901020] — opcja 2 — podpowiedź efektu] 전투 승리 시, 출혈 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#1].messageDesc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Wydarzenie [901020] — opcja 2 — wariant 1 — rezultat wyboru] 그리운 마음에 멀리서 손을 흔든다.\n\n모든 꽃이 순식간에\n붉게 물들며 이쪽으로 고개를 돌렸다.\n\n우리를 바라보는 것만 같던\n붉은 꽃잎은, 이윽고 우리를 덮쳤다.\n\n마치 어중간한 마음으로 나에게 손을 내밀지 말라는 듯이.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#1].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wave out of nostalgia.\n\nIn an instant, all the flowers went awash with red,\nsimultaneously turning to face you.\n\nAfter staring into us for a little while,\ntheir red petals flew at us.\n\nIt was like a punishment for making a half-hearted gesture.
   PL: Z tęsknoty macham z daleka.\n\nW jednej chwili wszystkie kwiaty\nzabarwiły się na czerwono i zwróciły ku nam.\n\nCzerwone płatki, które zdawały się\nnam przyglądać, w końcu rzuciły się na nas.\n\nJakby mówiły: nie wyciągaj do mnie ręki, jeśli nie jesteś pewien.
226. [Wydarzenie [901020] — opcja 3 — opcja wyboru] 무시한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#2].message
   limit: do 120 znaków
   EN: Ignore it completely.
   PL: Zignorować.
227. [Wydarzenie [901020] — opcja 3 — wariant 1 — rezultat wyboru] 시선을 돌리고 가던 길을 마저 나아간다.\n그러자 거대한 꽃이 자신을 보라는 듯 더욱 격하게 흔들린다.\n그 모습이 어딘가 불온하고 섬뜩하다.\n눈길을 주는 수감자들을 챙겨 빠르게 꽃밭을 벗어났다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901020].options[#2].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You look away and continue on your path.\nThe massive flower begins shaking violently, perhaps in an attempt to catch your attention.\nIt appears a tad unnatural, a tad unsettling.\nYou gather the gawking Sinners and escape the field of flowers.
   PL: Odwracam wzrok i idę dalej swoją drogą.\nWtedy olbrzymi kwiat kołysze się jeszcze gwałtowniej, jakby chciał, żebym na niego spojrzał.\nJest w tym coś złowrogiego i przerażającego.\nZebrałem zapatrzonych Grzeszników i szybko opuściliśmy pole kwiatów.

## Wydarzenie interaktywne [901021]: 901021 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

228. [Wydarzenie [901021] — opis] 차원의 틈에 사고로 낙오된 불쌍한 승객이 보인다.\n대부분은 이 승객이 사라졌다는 것조차 알기 힘들 것이다.\n\n적어도 운송 회사는 알겠지만,\n그런 승객은 애초에 없었던 것과 같이 감춘다.\n\n그렇게 승객은 단순히 길을 잃은 것만이 아닌,\n도시에서 존재를 잃은 무엇도 아닌 폐기물이 된다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a poor passenger, stranded between dimensions.\nMost will never realize that this person ever disappeared.\n\nWell, the transport company would know,\nbut they’ll simply pretend that the passenger never existed.\n\nLost and abandoned, tossed out like trash,\nhaving no place left in the City.
   PL: Widzę biednego pasażera, który przez wypadek utknął w szczelinie między wymiarami.\nWiększość nawet się nie dowie, że ten pasażer zniknął.\n\nFirma przewozowa przynajmniej będzie wiedzieć,\nale zatuszuje sprawę, jakby takiego pasażera nigdy nie było.\n\nI tak pasażer nie tylko się zgubił;\nstaje się odpadem, niczym, kimś, kto w Mieście przestał istnieć.
229. [Wydarzenie [901021] — opcja 1 — opcja wyboru] 가야할 방향을 손으로 알려준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#0].message
   limit: do 120 znaków
   EN: Point the direction it should go.
   PL: Wskazać ręką, dokąd powinien iść.
230. [Wydarzenie [901021] — opcja 1 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
231. [Wydarzenie [901021] — opcja 2 — opcja wyboru] 가만히 서 있는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#1].message
   limit: do 120 znaków
   EN: Stand still.
   PL: Stać w miejscu.
232. [Wydarzenie [901021] — opcja 2 — podpowiedź efektu] 전투 승리 시, 범용 E.G.O GIFT · 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#1].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Keywordless E.G.O Gift and a Charge E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (uniwersalny) i E.G.O Gift (Ładunek)
233. [Wydarzenie [901021] — opcja 2 — wariant 1 — rezultat wyboru] 그것은 멀뚱멀뚱 이곳을 바라보았다.\n\n그리고는 깨달았다는 듯, 천천히 다가왔다.\n\n다가오자 알 수 있었던 것은, 그것이 승객이\n아니라 운송회사의 직원이었다는 것이었다.\n\n가슴께에 매달린 사원증을 보면 알 수 있었다.\n\n즉, 사원이었던 그것은\n원래 하던 일을 해야 한다는 생각으로 다가오고 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#1].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It idly stared in our direction.\n\nThen, it began shambling for us, realizing something.\n\nAs it drew closer, you were able to identify\nthat the being was a company employee, not a passenger.\n\nThe ID card on its chest gave it away.\n\nThis stranded employee was approaching us,\npreparing to go through the motions.
   PL: To coś gapiło się na nas tępo.\n\nPo czym, jakby coś zrozumiało, powoli podeszło.\n\nGdy się zbliżyło, stało się jasne, że to nie\npasażer, tylko pracownik firmy przewozowej.\n\nZdradzała to legitymacja służbowa zawieszona na piersi.\n\nInnymi słowy, to coś, co było pracownikiem,\nnadchodzi z myślą, że musi wykonywać swoją dawną pracę.
234. [Wydarzenie [901021] — opcja 3 — opcja wyboru] 가야할 곳으로 직접 안내한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#2].message
   limit: do 120 znaków
   EN: Guide it personally.
   PL: Osobiście zaprowadzić go tam, dokąd powinien iść.
235. [Wydarzenie [901021] — opcja 3 — podpowiedź efektu] 우울 · 색욕 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901021].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gloom & Lust Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Żądza). Sukces: otrzymujesz E.G.O Gift (Ładunek)

## Wydarzenie interaktywne [901022]: 901022 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

236. [Wydarzenie [901022] — opis] 때때로 마음은 길을 잃는다.\n\n그런 마음들은 어디로 가는 걸까.\n\n그런 곳이 실존한다면,\n아마도 이런 곳일 것이다.\n\n사람 모양을 한 텅 빈 석상에,\n마음은 자리를 잡았다.\n\n그리고 무엇이라도 움켜쥐려 팔을 뻗는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sometimes, the mind wanders.\n\nWhere does such a mind end up?\n\nIf it had a physical destination,\nthen it must look like this.\n\nAn empty, humanlike statue\nis where that mind would decide to settle.\n\nNow, it extends its arms, trying to grab at anything.
   PL: Czasem serce się gubi.\n\nDokąd trafiają takie serca?\n\nJeśli takie miejsce naprawdę istnieje,\nto zapewne wygląda właśnie tak.\n\nW pustym kamiennym posągu w ludzkim kształcie\nserce znalazło sobie miejsce.\n\nI wyciąga ręce, by pochwycić cokolwiek.
237. [Wydarzenie [901022] — opcja 1 — opcja wyboru] 팔을 뻗어 손을 잡는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].options[#0].message
   limit: do 120 znaków
   EN: Reach out to grab its hand.
   PL: Wyciągnąć rękę i chwycić jego dłoń.
238. [Wydarzenie [901022] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Wydarzenie [901022] — opcja 1 — wariant 1 — rezultat wyboru] 그것이 뻗어대는 손을 잡았다.\n하지만 잡히지 않았다.\n\n그것은 존재해선 안 되는 것이 보이는 것처럼,\n마치 허상과 같았다.\n\n그것도 그 사실을 깨달은 듯,\n뻗어 대던 팔을 거두더니...\n\n그대로 스스로 부서져,\n자그마한 조각상으로 변했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].options[#0].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You tried to hold its hand,\nbut you couldn’t touch it.\n\nIt was an illusion—something that shouldn’t be—made visible.\n\nIt retracted its arm,\nas if it understood as well…\n\nThen, it broke itself,\nturning into a small statue.
   PL: Chwyciłem wyciągniętą dłoń.\nAle nie dało się jej chwycić.\n\nByła jak złuda,\njakby widać było coś, co nie powinno istnieć.\n\nPosąg chyba też to zrozumiał,\nbo cofnął wyciągnięte ramiona…\n\nI sam się rozkruszył,\nzamieniając się w małą figurkę.
240. [Wydarzenie [901022] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].options[#1].message
   limit: do 120 znaków
   EN: Refuse it.
   PL: Odmówić.
241. [Wydarzenie [901022] — opcja 2 — podpowiedź efektu] 우울 · 탐식 · 오만 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901022].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gloom & Gluttony & Pride Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Drżenie)

## Wydarzenie interaktywne [901023]: 901023 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

242. [Wydarzenie [901023] — opis] 황야 가운데 원념이 서린 나무 한 그루가 놓여있다.\n\n불쾌한 기운이 뒤섞인 공간.\n하늘조차 어수선한 모습이다.\n\n마치, 팔처럼 뻗어진 듯 한 가지가 인상적이다.\n\n나무는 아무런 움직임이 없지만, 무언가를 원하는 듯하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A resentful tree stands among a desolate plain.\n\nThe place has an air of umbrage.\nSomething feels discordant about the sky.\n\nYou note one twig growing out of the tree like an arm.\n\nThough the tree is unmoving, it seems to want something.
   PL: Pośrodku pustkowia stoi drzewo przesiąknięte urazą.\n\nPrzestrzeń pełna niepokojącej, zmąconej aury.\nNawet niebo wygląda na wzburzone.\n\nUwagę przykuwa gałąź wyciągnięta niczym ramię.\n\nDrzewo stoi nieruchomo, ale chyba czegoś chce.
243. [Wydarzenie [901023] — opcja 1 — opcja wyboru] 물을 뿌린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#0].message
   limit: do 120 znaków
   EN: Sprinkle water.
   PL: Polać wodą.
244. [Wydarzenie [901023] — opcja 1 — podpowiedź efektu] 선택 시, 일정 확률로 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select for a chance to gain a Rupture E.G.O Gift
   PL: Po wyborze z pewną szansą otrzymujesz E.G.O Gift (Rozerwanie)
245. [Wydarzenie [901023] — opcja 1 — wariant 1 — rezultat wyboru] 나무의 주위에 물을 조금 뿌렸다.\n\n마치 뜨거운 철판 위에 물을 뿌리듯,\n물은 끓듯이 사라졌다.\n\n하지만, 무언가 바뀐 점은 보이지 않는 듯하다.\n\n가지가 조금 생기가 돋았을까?\n하지만 그렇게 변하지는 않은 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#0].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You sprinkled water around the tree.\n\nIt soon boiled away,\nas it would on a cast-iron skillet.\n\nYou don’t see any change in the tree.\n\nMaybe the twig has become livelier?\nNo matter how you look at it, it’s rather hard to tell.
   PL: Polałem trochę wody wokół drzewa.\n\nJak na rozgrzanej blasze,\nwoda zasyczała i znikła.\n\nAle nic się chyba nie zmieniło.\n\nCzy gałąź nieco ożyła?\nRaczej jednak się nie zmieniła.
246. [Wydarzenie [901023] — opcja 2 — opcja wyboru] 가지를 꺾어간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#1].message
   limit: do 120 znaków
   EN: Snap the twig.
   PL: Odłamać gałąź.
247. [Wydarzenie [901023] — opcja 2 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#1].messageDesc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Wydarzenie [901023] — opcja 2 — wariant 1 — rezultat wyboru] 계속 신경 쓰이던 팔처럼 뻗어진 가지를 뜯어냈다.\n\n그러자 끔찍한 비명이 여러 개가 섞여서 튀어나왔다.\n\n꺾인 가지에 귀를 기울여 보니,\n비명은 그곳에서 나오고 있었다.\n\n꺼림칙하지만, 동시에 이것을 아무렇게나 버리면\n무언가 잘못될 것 같다는 예감이 강하게 찾아왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901023].options[#1].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You snapped the arm-like twig that had been bothering you.\n\nA cacophony of dreadful screams struck your ears.\n\nYou noticed that the screams were coming from the twig.\n\nAs much as it creeps you out, you get a strong feeling\nthat you will suffer terrible consequences if you throw it away.
   PL: Oderwałem gałąź wyciągniętą jak ramię, która od początku nie dawała mi spokoju.\n\nWtedy buchnęło naraz wiele okropnych krzyków.\n\nGdy przyłożyłem ucho do odłamanej gałęzi,\nokazało się, że krzyki dobiegają właśnie z niej.\n\nTo niepokojące, ale zarazem naszło mnie silne przeczucie,\nże jeśli ją byle gdzie wyrzucę, stanie się coś złego.

## Wydarzenie interaktywne [90102301]: 90102301 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

249. [Wydarzenie [90102301] — opcja 1 — opcja wyboru] 물을 좀 더 뿌린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#0].message
   limit: do 120 znaków
   EN: Give it more water.
   PL: Polać jeszcze trochę wodą.
250. [Wydarzenie [90102301] — opcja 1 — podpowiedź efektu] 선택 시, 일정 확률로 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#0].messageDesc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Wydarzenie [90102301] — opcja 1 — wariant 1 — rezultat wyboru] 문득, 정신을 차리고 보니\n나무가 기억하던 것 보다 생생해진 것처럼 보였다.\n\n불쾌한 기운은 언제부터인지 느껴지질 않고 있었다.\n\n정말 오랫동안 메말라 있었던 것일까.\n손처럼 뻗어진 가지가 움직여 나에게로 다가왔다.\n\n그것은, 감사를 표하려는 것처럼\n많은 선물을 내게 쥐여주었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#0].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With another go and look around,\nthe tree appeared more alive than you first thought.\n\nThe foreboding aura disappeared at some point, too.\n\nCould you really have quenched its age-long thirst?\nThe twig rustled and came to you.\n\nIt gave you a handful of gifts\nas a token of its gratitude.
   PL: Gdy nagle się ocknąłem,\ndrzewo wydawało się żywsze, niż je zapamiętałem.\n\nNiepokojącej aury od jakiegoś czasu już nie czułem.\n\nCzy naprawdę tak długo usychało?\nGałąź wyciągnięta jak ręka poruszyła się i sięgnęła ku mnie.\n\nJakby chciało okazać wdzięczność,\nwcisnęło mi w dłoń mnóstwo podarunków.
252. [Wydarzenie [90102301] — opcja 1 — wariant 2 — rezultat wyboru] 좀 더 물을 뿌려보지만,\n끓듯이 사라지는 것은 변하지 않는다.\n\n조금 흡수하는 양이 적어진 걸까?\n하지만 그렇게 변하지는 않은 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#0].result[#1]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You try pouring more water,\nbut it still vaporizes in an instant.\n\nMaybe it’s started to absorb less?\nAnother close look still shows no changes.
   PL: Polewam jeszcze trochę,\nale woda wciąż znika, jakby się zagotowała.\n\nCzy wchłania jej odrobinę mniej?\nRaczej jednak nic się nie zmieniło.
253. [Wydarzenie [90102301] — opcja 2 — opcja wyboru] 가지를 꺾어간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#1].message
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Wydarzenie [90102301] — opcja 2 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#1].messageDesc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Wydarzenie [90102301] — opcja 2 — wariant 1 — rezultat wyboru] 계속 신경 쓰이던 팔처럼 뻗어진 가지를 뜯어냈다.\n\n그러자 끔찍한 비명이 여러 개가 섞여서 튀어나왔다.\n\n꺾인 가지에 귀를 기울여 보니,\n비명은 그곳에서 나오고 있었다.\n\n꺼림칙하지만, 동시에 이것을 아무렇게나 버리면\n무언가 잘못될 것 같다는 예감이 강하게 찾아왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90102301].options[#1].result[#0]
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [901024]: 901024 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

256. [Wydarzenie [901024] — opis] 꾸엥 꾸엥 꾸엥\n거대한 두꺼비가 동굴 속에서 운다.\n\n동굴 여기저기에는 검푸른 진액이 묻어있다.\n\n이 진액은 마치 우울과 같다.\n눈물이나 슬픔과는 다른, 우울의 즙.\n\n두꺼비는 이 즙을 품고 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Croohoo, croohoo, croohoo.”\nA giant toad cries inside a cave.\n\nPatches of dark blue resin cover the cave.\n\nThis resin is like gloom.\nA sap of gloom, not quite like tears or sadness.\n\nThe toad holds this resin.
   PL: Kuum, kuum, kuum\nW jaskini kumka olbrzymia ropucha.\n\nJaskinię tu i ówdzie pokrywa granatowa żywica.\n\nTa żywica jest jak przygnębienie.\nNie łzy ani smutek, tylko sok przygnębienia.\n\nRopucha nosi ten sok w sobie.
257. [Wydarzenie [901024] — opcja 1 — opcja wyboru] 울음 소리를 흉내낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#0].message
   limit: do 120 znaków
   EN: Mimic the cry.
   PL: Naśladować jej głos.
258. [Wydarzenie [901024] — opcja 1 — wariant 1 — rezultat wyboru] 꾸어엉 꾸엥\n두꺼비는 답하듯 다른 소리를 낸다.\n\n마치 알았다는 듯, 이해한다는 듯한 소리다.\n\n그러더니 기다랗고 새파란 혀를 불쑥 꺼내어\n우리 중 하나를 잡아 채 간다.\n\n잠시 뒤에 끌려간 누군가가 입속에서 돌아왔다.\n\n푹 젖은 듯했다.\n수분에든, 우울감이든.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#0].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Cruh-huh, croohoo.”\nThe toad makes a different noise as if to answer.\n\nIt sounds like an affirmative reply.\n\nIt extracts its long blue tongue,\nsnatching a person from our group.\n\nSometime later, they walked back out of its mouth.\n\nThey seemed drenched…\nin moisture, or gloom.
   PL: Kuuuum, kuum\nRopucha odpowiada innym dźwiękiem.\n\nBrzmi to tak, jakby zrozumiała, jakby przytakiwała.\n\nPo czym nagle wysuwa długi, jaskrawoniebieski język\ni porywa jedno z nas.\n\nPo chwili porwany wrócił z jej pyska.\n\nWyglądał na przemoczonego.\nCzy to wilgocią, czy przygnębieniem.
259. [Wydarzenie [901024] — opcja 1 — wariant 2 — rezultat wyboru] 꾸잉 꾸엥\n두꺼비의 소리가 탁하고 낮다.\n\n무슨 말인지 알 수 없다는 듯한 소리다.\n\n그것은 몇 번을 그렇게 울더니,\n어느 순간 펄쩍거리며 자리를 떠났다.\n\n자리에는 쩐득거리는 검푸른 진액만 남아있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#0].result[#1]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Croohic, croohoo.”\nThe toad’s cry is dull and heavy.\n\nIt doesn’t seem to have understood what it heard.\n\nAfter crying like that a few more times,\nit hopped away from its spot.\n\nAll that’s left is the sticky blue resin.
   PL: Kuiii, kuum\nGłos ropuchy jest mętny i niski.\n\nBrzmi tak, jakby nie rozumiała, o co chodzi.\n\nZakumkała tak jeszcze kilka razy,\naż w pewnej chwili odskoczyła susami.\n\nZostała po niej tylko kleista granatowa żywica.
260. [Wydarzenie [901024] — opcja 2 — opcja wyboru] 차분히 앉아서 기다린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#1].message
   limit: do 120 znaków
   EN: Sit and wait.
   PL: Usiąść spokojnie i czekać.
261. [Wydarzenie [901024] — opcja 2 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#1].messageDesc
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Wydarzenie [901024] — opcja 2 — wariant 1 — rezultat wyboru] 동굴 속에서 얼마나 시간이 지났는지 모르겠다.\n\n두꺼비가 울음을 멎을 때까지 기다리자,\n그것은 눈을 꿈뻑거리며 우리를 응시했다.\n\n쑤욱, 그런 소리가 나더니\n이내 기다랗고 새파란 혓바닥이\n우리에게 천천히 다가왔다.\n\n혓바닥 위에는 두꺼비의\n눈알이 올라가 있었다.\n\n가져가라는 듯하여 집어 들자,\n남은 한쪽 눈을 우리에게 꿈뻑거리고\n어디론가로 가버렸다.\n\n들어줘서 고맙다는 걸까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#1].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An indeterminate amount of time passes.\n\nAs you waited for the toad to finish its cries,\nit gazed into us, closing and opening its eyelids slowly.\n\nWith a quick, slick sound,\na long blue tongue\npopped out towards us.\n\nAn eyeball belonging to the toad\nwas on its tongue.\n\nWhen we picked it up,\nit blinked its other eye at us\nbefore going on its way.\n\nWas that its thanks for lending an ear?
   PL: Nie wiem, ile czasu minęło w jaskini.\n\nGdy czekaliśmy, aż ropucha przestanie kumkać,\nwpatrzyła się w nas, mrugając powoli.\n\nRozległo się mlaśnięcie\ni długi, jaskrawoniebieski jęzor\npowoli wysunął się w naszą stronę.\n\nNa jęzorze leżało\noko ropuchy.\n\nWyglądało na to, że mamy je wziąć, więc je podnieśliśmy;\nropucha mrugnęła do nas drugim okiem\ni odeszła gdzieś w głąb.\n\nCzyżby dziękowała, że jej wysłuchaliśmy?
263. [Wydarzenie [901024] — opcja 3 — opcja wyboru] 귀를 막는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#2].message
   limit: do 120 znaków
   EN: Block your ears.
   PL: Zatkać uszy.
264. [Wydarzenie [901024] — opcja 3 — podpowiedź efektu] 전투 승리 시, 진동 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#2].messageDesc
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Wydarzenie [901024] — opcja 3 — wariant 1 — rezultat wyboru] "관리자님 괜찮으십니까?"\n\n <…괜찮은데?>\n\n"대가리가 시계라서 괜찮은 거겠지!"\n\n두꺼비의 울음소리가 귀를 막아도 머릿속에 울리는지, 수감자들이 괴로워한다.\n\n그러다가 결국 누군가 참지 못하고 두꺼비를 향해 무기를 휘둘렀다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901024].options[#2].result[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Are you... alright, Executive Manager...?!"\n\n<… Uh, yeah?>\n\n"It's because they've got a clock for a noggin'!"\n\nBlocking their ears don't seem to help at all against the toad's cry; the Sinners begin writhing in pain.\n\nThen, all of a sudden, someone decides that they've had enough of this toad and swings their weapon wildly at the entity.
   PL: “Nic panu nie jest, Kierowniku?”\n\n <…Nic mi nie jest?>\n\n“Bo ma zegar zamiast łba, to i nic mu nie jest!”\n\nKumkanie ropuchy chyba dudni im w głowach mimo zatkanych uszu; Grzesznicy się męczą.\n\nAż w końcu ktoś nie wytrzymał i zamachnął się bronią na ropuchę.

## Wydarzenie interaktywne [901025]: 901025 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

266. [Wydarzenie [901025] — opis] 광장에 한 사람이 서 있다.\n\n한쪽 팔을 휘적이며 이쪽을 바라본다.\n\n머리에 있는 구멍은 그자의 눈 같기도,\n탄환이 뚫어낸 자국 같기도 하다.\n\n아마, 그건 손에 들고 있는\n리볼버로 만들어낸 바람구멍이다.\n\n사람은 총구를 나에게 겨눈다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A person stands in the square.\n\nThey look this way, waving an arm.\n\nThe cavity in their head may be an eye,\nor a bullet hole.\n\nIf it is, it must have been the work\nof the revolver in their hand.\n\nThat person points the gun at you.
   PL: Na placu stoi człowiek.\n\nWymachuje jedną ręką i patrzy w naszą stronę.\n\nDziura w jego głowie wygląda jak oko,\nalbo jak ślad po kuli.\n\nPewnie to przestrzelina zrobiona\nrewolwerem, który trzyma w dłoni.\n\nCzłowiek celuje we mnie.
267. [Wydarzenie [901025] — opcja 1 — opcja wyboru] 다가간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].options[#0].message
   limit: do 120 znaków
   EN: Approach them.
   PL: Podejść.
268. [Wydarzenie [901025] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Wydarzenie [901025] — opcja 1 — wariant 1 — rezultat wyboru] 겨눠진 총구는 두렵지 않다.\n\n방아쇠를 당기더라도.\n\n몇 번이고 격철이 움직이더라도,\n\n사람은 자신의 머리에 총알을 박을 테니까.\n\n나에게 향한 총구는\n순식간에 자신을 향했고,\n이내 불을 뿜는다.\n\n사람은 사라지고,\n잿빛 코트만 바닥에 덩그러니 남았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].options[#0].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You don’t fear the pointed gun.\n\nEven if they were to pull the trigger…\n\nIt doesn’t matter how many times the hammer strikes.\n\nYou know the bullet will hit that person’s head.\n\nIn the blink of an eye,\nthe gun aimed at their own temple,\nand soon fired.\n\nThe person was gone,\nleaving an ashen coat on the floor.
   PL: Nie boję się wymierzonej lufy.\n\nNawet jeśli pociągnie za spust.\n\nNawet jeśli kurek szczęknie raz po raz,\n\nczłowiek i tak wpakuje kulę we własną głowę.\n\nLufa wymierzona we mnie\nw mgnieniu oka zwróciła się ku niemu\ni zaraz plunęła ogniem.\n\nCzłowiek zniknął,\na na ziemi został samotnie popielaty płaszcz.
270. [Wydarzenie [901025] — opcja 2 — opcja wyboru] 엎드린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].options[#1].message
   limit: do 120 znaków
   EN: Duck and cover.
   PL: Paść na ziemię.
271. [Wydarzenie [901025] — opcja 2 — wariant 1 — rezultat wyboru] 맞아야 할 운은 피하면 도망간다.\n\n맞지 않으려 한 불운은 기어코 쫓아오기 마련이다.\n\n총구는 사람의 머리로 돌아갔지만,\n탄환은 우리에게 향했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901025].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oncoming fortune will slip past if you avoid it.\n\nMisfortune you thought to avoid will come back to bite you.\n\nAlthough the gun was pointed at their head,\nthe bullet came your way.
   PL: Szczęście, które miało cię trafić, ucieka, gdy się przed nim uchylasz.\n\nPech, przed którym się uchylasz, zawsze cię dopadnie.\n\nLufa zwróciła się ku głowie człowieka,\nlecz kula poleciała w nas.

## Wydarzenie interaktywne [901026]: 901026 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

272. [Wydarzenie [901026] — opis] 여러 눈알이 이쪽을 바라본다.\n가운데 있는 것은 나무가지 같이 보이지만 사람이다.\n\n천국은 파고들기도 하지만\n때로는 마음속에 기생한다.\n\n한번 박혀버린 천국은 내가 아닌\n누군가의 눈으로밖에 보지 못할 것이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cluster of eyes looks this way.\nThe thing in the middle has the appearance of a tree branch, but it is human.\n\nHeaven sometimes burrows;\nother times, it makes a home in the heart.\n\nOnce taken root, that heaven\nwill only be visible through the eyes of others.
   PL: Mnóstwo gałek ocznych patrzy w moją stronę.\nTo pośrodku wygląda jak gałąź, ale jest człowiekiem.\n\nRaj potrafi się wwiercić,\nale czasem pasożytuje w sercu.\n\nGdy raz utkwi, nie da się już patrzeć\ninaczej niż cudzymi oczami.
273. [Wydarzenie [901026] — opcja 1 — opcja wyboru] 눈을 감는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].options[#0].message
   limit: do 120 znaków
   EN: Close your eyes.
   PL: Zamknąć oczy.
274. [Wydarzenie [901026] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Wydarzenie [901026] — opcja 1 — wariant 1 — rezultat wyboru] 눈을 감아도 보이는 것이 천국이다.\n\n천국이 박혀있는 이상\n내가 보고 싶지 않은 것을\n보지 않을 수는 없다.\n\n그 말은 이것이 보고 싶어 하는\n것만을 보아야 하는 것이다.\n\n나는 눈을 감고 있었지만,\n동시에 눈을 뜨고 있었다.\n\n영원히 감을 수 없을 것이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].options[#0].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Even with one’s eyes closed, heaven is there.\n\nAs long as heaven is lodged in,\nthere is no way to avert your gaze\nfrom what you wish not to see.\n\nMeaning, you may only see\nwhat it wants you to see.\n\nEven though one’s eyes were closed,\none’s sight remained open.\n\nIt will be forever impossible to close.
   PL: Raj widać nawet z zamkniętymi oczami.\n\nSkoro raj tkwi we mnie,\nnie mogę nie widzieć tego,\nczego widzieć nie chcę.\n\nTo znaczy, że muszę widzieć\ntylko to, co on chce widzieć.\n\nMiałem zamknięte oczy,\na zarazem otwarte.\n\nNigdy już ich nie zamknę.
276. [Wydarzenie [901026] — opcja 2 — opcja wyboru] 마주한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].options[#1].message
   limit: do 120 znaków
   EN: Return the gaze.
   PL: Spojrzeć mu w twarz.
277. [Wydarzenie [901026] — opcja 2 — wariant 1 — rezultat wyboru] 눈을 깜빡이지 않고 그대로 바라본다.\n\n이것의 눈알은 미동조차 하지 않는다.\n\n사람이 괴로움에 움찔거려도 눈동자는 개의치 않는다.\n\n이것들이 바라보는 것은 내가 아니다.\n\n내 뒤에 있을 어딘가의 천국일 것이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901026].options[#1].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You stare into it without blinking.\n\nIts eyes won’t so much as flinch.\n\nThose eyes don’t care if the host twitches in pain.\n\nYou are not what the eyes are looking at.\n\nIt must be heaven somewhere behind me.
   PL: Patrzę, nie mrugając.\n\nJego oczy nawet nie drgną.\n\nCzłowiek może wić się z bólu, źrenice się tym nie przejmują.\n\nNie na mnie patrzą.\n\nPatrzą pewnie na jakiś raj, który jest gdzieś za mną.

## Wydarzenie interaktywne [901027]: 901027 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

278. [Wydarzenie [901027] — opis] 아아, 이것은 너무나 파랗다.\n\n이 순수한 푸르름은 그 무엇도\n가까이 오게 두지 않는다.\n\n다가가고자 할수록 몸이 밀려난다.\n그러나 그것은 너무나 파랗다.\n\n파랗고 싶어진다.\n\n너무나 강한 이끌림에\n몸이 찢겨나갈 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh, how blue this is.\n\nThe pure hue of blue\nallows nothing to approach.\n\nWhen you try to go near, your body is pushed away.\nAnd yet, it is so, so blue.\n\nYou wish to have that color.\n\nThe irresistible allure\nis almost tearing you apart.
   PL: Ach, to jest takie niebieskie.\n\nTen czysty błękit\nnie dopuszcza do siebie niczego.\n\nIm bardziej próbuję się zbliżyć, tym mocniej mnie odpycha.\nA jednak jest takie niebieskie.\n\nChcę być niebieski.\n\nTa przemożna siła przyciągania\nzaraz rozerwie mnie na strzępy.
279. [Wydarzenie [901027] — opcja 1 — opcja wyboru] 나아간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#0].message
   limit: do 120 znaków
   EN: Forward.
   PL: Iść naprzód.
280. [Wydarzenie [901027] — opcja 1 — podpowiedź efektu] 선택 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Blunt E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Uderzenie)
281. [Wydarzenie [901027] — opcja 1 — wariant 1 — rezultat wyboru] 파랗다.\n\n파랗다.\n\n우리도 파랗다.\n\n나도 파랗다.\n\n짙고도연하고울적하고도유쾌하고시리고도따뜻\n하고날카롭고도부드럽고서늘하면서도후덥하다
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#0].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Blue.\n\nIt’s blue.\n\nWe’re blue.\n\nI’m blue too.\n\nDEEPYETFAINTGLOOMYYETMERRYFRIGIDYET\nWARMSHARPYETSOFTCOOLYETSWELTERING
   PL: Niebieskie.\n\nNiebieskie.\n\nMy też niebiescy.\n\nJa też niebieski.\n\nGłębokiiblady,ponuryiradosny,zimnyiciep\nły,ostryimiękki,chłodny,aleiduszny
282. [Wydarzenie [901027] — opcja 2 — opcja wyboru] 밀려난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#1].message
   limit: do 120 znaków
   EN: Backward.
   PL: Dać się odepchnąć.
283. [Wydarzenie [901027] — opcja 2 — wariant 1 — rezultat wyboru] 그러나 우리는 불순물이다.\n\n진정 파랗고 싶다면\n진정한 푸르름을 가진 것을\n푸름으로 두어야 한다.\n\n우리는 그대로 튕겨 나왔다.\n\n무언가 모를 고양감이\n우리를 감싸 안았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Alas, we are but impurities.\n\nTo be truly blue,\nthe one with the true blue\nmust be left alone in one’s blueness.\n\nWe were bounced off.\n\nA strange, uplifting aura\nshrouded us.
   PL: Lecz my jesteśmy domieszką.\n\nJeśli naprawdę chcemy być niebiescy,\nto, co ma prawdziwy błękit,\ntrzeba zostawić w błękicie.\n\nOdbiliśmy się i zostaliśmy wyrzuceni.\n\nOgarnęło nas jakieś\nniepojęte uniesienie.
284. [Wydarzenie [901027] — opcja 3 — opcja wyboru] 서둘러 떠난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#2].message
   limit: do 120 znaków
   EN: Take your leave.
   PL: Odejść w pośpiechu.
285. [Wydarzenie [901027] — opcja 3 — wariant 1 — rezultat wyboru] 정신을 바르게 하고 눈을 피했다.\n\n저것에 이끌려서는 안 된다.\n\n저런 것을 보는 것도,\n보았던 기억조차도 남겨서는 안 된다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901027].options[#2].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gathered your wits and turned away.\n\nYou mustn’t fall for its temptation.\n\nYou will keep your eyes away from it,\nand forget that you ever saw such a thing.
   PL: Zebrałem myśli i odwróciłem wzrok.\n\nNie wolno dać się temu przyciągnąć.\n\nNie wolno patrzeć na coś takiego\nani nawet zachować wspomnienia, że się na to patrzyło.

## Wydarzenie interaktywne [901028]: 901028 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

286. [Wydarzenie [901028] — opis] 이곳은 가시덩굴로 만들어진 거미집.\n거미집은 한때 축하에 쓰였을 꽃으로 채워져 있다.\n\n누군가의 피로 채워져 있는 듯한 꽃과,\n그 사이를 기어 다니는 신랑 신부.\n\n이들이 기어갈 때마다\n손과 발에서 피가 배어 나온다.\n\n한쪽의 피가 너무 많이 쏟아지기 전에\n다른 한쪽과 위아래를 바꾸며 움직이는 듯하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It’s a spider’s nest made of thorny vines\nand filled with flowers, perhaps once used for celebration.\n\nThe buds appear to be filled with someone’s blood.\nThe bride and groom crawl between them.\n\nAs they scuttle around,\nblood seeps out of their hands and feet.\n\nIt appears that they change sides\nbefore the bottom one loses too much blood.
   PL: To pajęczyna utkana z cierni.\nWypełniają ją kwiaty, które kiedyś pewnie służyły do świętowania.\n\nKwiaty, jakby wypełnione czyjąś krwią,\na między nimi pełzają pan młody i panna młoda.\n\nZa każdym razem, gdy pełzną,\nz ich dłoni i stóp sączy się krew.\n\nWygląda na to, że zamieniają się miejscami, góra z dołem,\nnim jedno z nich wykrwawi się za bardzo.
287. [Wydarzenie [901028] — opcja 1 — opcja wyboru] 꽃 하나를 따간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#0].message
   limit: do 120 znaków
   EN: Pick a flower.
   PL: Zerwać jeden kwiat.
288. [Wydarzenie [901028] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Wydarzenie [901028] — opcja 1 — wariant 1 — rezultat wyboru] 피에 얼룩진 꽃을 떼어가니 그것은 기뻐했다.\n\n축복의 꽃들은 어느새 저주가 되어\n이들이 거미집을 벗어나지 못하게\n하고 있는 것인지도 모른다.\n\n그 꽃은 그것들이 심고 기른 것이 아니다.\n\n누군가의 알량한 마음이\n꽃잎을 자라게 만들고 있을 뿐이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you plucked a blood-soaked flower, it expressed joy.\n\nThose congratulatory flowers\nmay be acting as a curse now,\npreventing them from leaving the nest.\n\nThose flowers were not planted or raised by the couple.\n\nThe petals were feeding on\nsomeone’s naïveté.
   PL: Gdy oderwałem zakrwawiony kwiat, ucieszyli się.\n\nKwiaty błogosławieństwa może z czasem stały się klątwą\ni nie pozwalają im\nopuścić pajęczyny.\n\nTych kwiatów nie zasadzili ani nie wyhodowali oni.\n\nTo tylko czyjaś marna życzliwość\nkarmi te płatki.
290. [Wydarzenie [901028] — opcja 2 — opcja wyboru] 가시덩굴을 뜯어간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#1].message
   limit: do 120 znaków
   EN: Remove the brambles.
   PL: Wyrwać ciernie.
291. [Wydarzenie [901028] — opcja 2 — wariant 1 — rezultat wyboru] 가시덩굴을 뜯어내자 그것은 괴성을 질렀다.\n\n자신들을 아프게 하는 장소일지라도 이들에게는 집이다.\n\n보금자리를 망치는 자는 미움을 받는다.\n\n섣부르게 아픔에 다가가려 하는 것은 독일지 모른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you tore out a vine, it screamed.\n\nAs much as it hurts them, it’s still their home.\n\nThose who ruin it will be detested.\n\nIt may not be wise to approach the ache so rashly.
   PL: Gdy wyrwałem ciernie, rozległ się dziki wrzask.\n\nNawet jeśli to miejsce zadaje im ból, jest ich domem.\n\nKto niszczy gniazdo, ściąga na siebie nienawiść.\n\nPochopne zbliżanie się do cudzego bólu może być trucizną.
292. [Wydarzenie [901028] — opcja 2 — wariant 2 — rezultat wyboru] 가시덩굴을 뜯어내려 했지만,\n생각보다 그 덩굴이 질기다는 걸 알 수 있었다.\n\n몇 번을 더 힘을 썼지만,\n남는 것은 손바닥에 남은 상처들뿐이었다.\n\n그것들은 조용한 모습으로\n그저 쳐다보고 있을 뿐이었다.\n\n화가 난 것 같기도,\n두려워하는 것 같기도 하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901028].options[#1].result[#1]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You tried to remove the vines,\nbut they were tougher than they seemed.\n\nAfter a few tugs pass,\nyou only have scratches on your palms.\n\nThey were quietly watching the affair.\n\nThey looked both upset,\nor afraid in some way.
   PL: Próbowałem wyrwać ciernie,\nale okazały się mocniejsze, niż sądziłem.\n\nSzarpałem jeszcze kilka razy,\nale zostały mi tylko rany na dłoniach.\n\nOni zaś tylko w milczeniu\nprzyglądali się temu.\n\nWyglądali na rozgniewanych,\na może przestraszonych.

## Wydarzenie interaktywne [901031]: 901031 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

293. [Wydarzenie [901031] — opis] 그것은 묵묵히 무거운 것을 옮긴다.\n\n옮기는 횟수가 늘어가는 만큼,\n진공관의 숫자가 갱신되는 것 같다.\n\n기계는 목적을 위해 존재한다.\n무슨 일이라도 시켜봐야만 할 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It carries heavy objects without a word.\n\nAs it does its work,\nthe number on the electronic display seems to update.\n\nMachines exist for a purpose.\nYou feel like you should give it an order.
   PL: To coś w milczeniu przenosi ciężkie rzeczy.\n\nZ każdym kolejnym kursem\nliczba na lampach próżniowych chyba się zmienia.\n\nMaszyna istnieje po to, by służyć jakiemuś celowi.\nChyba trzeba jej coś zlecić.
294. [Wydarzenie [901031] — opcja 1 — opcja wyboru] 짐을 옮기라고 명령한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#0].message
   limit: do 120 znaków
   EN: Order it to carry luggage.
   PL: Kazać przenieść bagaż.
295. [Wydarzenie [901031] — opcja 1 — podpowiedź efektu] 질투 · 탐식 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy & Gluttony & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Obżarstwo · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
296. [Wydarzenie [901031] — opcja 2 — opcja wyboru] 아무것도 하지 말라 명령한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#1].message
   limit: do 120 znaków
   EN: Order it to do nothing.
   PL: Kazać nic nie robić.
297. [Wydarzenie [901031] — opcja 2 — wariant 1 — rezultat wyboru] 작동은 하지만 목적 없이 서 있는\n기계는 존재를 잃기 마련이다.\n\n아무것도 하지 않는 것을 목적으로 삼은\n기계는 하지 않는 것을 하게 된다.\n\n요란한 끓는 소리와 함께\n몸체가 달궈지며 뜨거운 증기를 내뿜는다.\n\n위험한 색으로 몸이 달아오르는 것을 보고,\n서둘러 방에서 빠져 나왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#1].result[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A purposeless machine is bound to lose\nthe meaning of its existence, even if it is functional.\n\nA machine whose purpose is to do nothing\nwill do whatever it takes to achieve its directive.\n\nWith a loud boiling noise,\nthe machine’s body begins to heat, expelling hot steam.\n\nSeeing it glow a dangerous-looking hue,\nwe quickly escaped the room.
   PL: Maszyna, która działa, ale stoi bez celu,\nmusi stracić rację bytu.\n\nMaszyna, której celem stało się nicnierobienie,\nzaczyna robić to, czego nie robi.\n\nZ głośnym bulgotem\njej korpus rozgrzewa się i bucha gorącą parą.\n\nWidząc, jak rozżarza się do niebezpiecznego koloru,\nczym prędzej wydostaliśmy się z pomieszczenia.
298. [Wydarzenie [901031] — opcja 3 — opcja wyboru] 짐을 더 빨리 옮기라고 명령한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#2].message
   limit: do 120 znaków
   EN: Order it to carry luggage faster.
   PL: Kazać przenosić bagaż szybciej.
299. [Wydarzenie [901031] — opcja 3 — podpowiedź efektu] 전투 승리 시, 진동 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#2].messageDesc
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Wydarzenie [901031] — opcja 3 — wariant 1 — rezultat wyboru] 짐을 옮기는 속도가 점점 빨라진다.\n진공관의 숫자가 빠르게 오르고, 내뿜는 증기가 자욱해진다.\n결국 얼마 지나지 않아 기계는 모든 짐을 옮겼다.\n옮길 것이 없어지자, 기계는 우리를 옮기려는 듯 다가온다.\n수감자 한 명이 우리는 짐이 아니라 외쳐봤지만, 소용없는 일이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901031].options[#2].result[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The machine begins to carry luggage faster and faster.\nThe numbers on the vacuum tube displays begin to rise rapidly, and so does the steam fuming from its body.\nIt doesn't take too long for the machine to move all the luggage.\nNow that there wasn't anything left to carry, the machine slowly turns in our direction.\nOne of the Sinners shouts, 'Wait, we're not luggage!' but it falls on deaf ears.
   PL: Maszyna przenosi bagaż coraz szybciej.\nLiczba na lampach próżniowych szybko rośnie, a buchająca para gęstnieje.\nNiedługo potem maszyna przeniosła cały bagaż.\nGdy nie było już czego przenosić, ruszyła ku nam, jakby chciała przenieść nas.\nJeden z Grzeszników krzyknął, że nie jesteśmy bagażem, ale na próżno.

## Wydarzenie interaktywne [901032]: 901032 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

301. [Wydarzenie [901032] — opis] 어두운 도시, 하지만 건물들의\n불빛은 제대로 켜져 있다.\n\n가운데 있는 거대한 전기 구름에서\n전기를 가져다 쓰는 것 같다.\n\n먹구름에는 머리와 다리가 달려있다.\n모습은 마치 양과 같다.\n\n전기양은 괴로워한다.\n전기를 빼앗기고 있는 걸까?
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It’s a dark cityscape,\nbut the buildings are well-lit.\n\nIt appears that they are powered\nby the massive buzzing cloud at the center.\n\nThe cloud has a head and two pairs of legs.\nIt resembles a sheep.\n\nThe “electric sheep” seems to be in pain.\nIs it being siphoned of its power?
   PL: Mroczne miasto, ale światła\nw budynkach palą się jak należy.\n\nWygląda na to, że czerpią prąd\nz ogromnej chmury elektrycznej pośrodku.\n\nCiemna chmura ma głowę i nogi.\nWygląda zupełnie jak owca.\n\nElektryczna owca cierpi.\nCzy ktoś odbiera jej prąd?
302. [Wydarzenie [901032] — opcja 1 — opcja wyboru] 케이블을 끊는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].options[#0].message
   limit: do 120 znaków
   EN: Cut the cables.
   PL: Przeciąć kable.
303. [Wydarzenie [901032] — opcja 1 — podpowiedź efektu] 선택 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)
304. [Wydarzenie [901032] — opcja 1 — wariant 1 — rezultat wyboru] 집들의 조명이 순식간에 꺼졌다.\n\n전기양은 폭풍 소리와 같은 울음을 내며 멀리 달려갔다.\n\n어둠만이 남은 도시에는\n빛을 잃은 울음이 가득 찼다.\n\n전기양이 있던 자리에는 작은 무언가만 놓여 있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].options[#0].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The buildings blacked out in an instant.\n\nThe electric sheep dashed off into the distance, propelling a thunderous cry.\n\nIn the unlit town,\nweeps of the lightless fill the air.\n\nA tiny object rests where the electric sheep once was.
   PL: Światła w domach zgasły w jednej chwili.\n\nElektryczna owca z rykiem podobnym do burzy pognała w dal.\n\nMiasto, w którym została tylko ciemność,\nwypełnił płacz pozbawionych światła.\n\nTam, gdzie stała elektryczna owca, leżało tylko coś małego.
305. [Wydarzenie [901032] — opcja 2 — opcja wyboru] 바닥에 놓인 케이블을 전기양에게 하나 더 연결한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].options[#1].message
   limit: do 120 znaków
   EN: Plug another cable into the electric sheep.
   PL: Podłączyć do elektrycznej owcy jeszcze jeden kabel leżący na ziemi.
306. [Wydarzenie [901032] — opcja 2 — wariant 1 — rezultat wyboru] 전기양이 비명을 지른다.\n\n불쾌한 비명이 시끄럽게 나부끼고,\n공간을 번쩍거리게 한다.\n\n건물들의 불빛은 밝다 못해 불타는 듯 밝아졌다.\n\n이내 그것의 구름이 발하는 빛이 흐릿해졌다.\n\n꿈을 꾸는 걸까.\n\n비명을 멈춘 양은 눈을 감은 듯한 모습이었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901032].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The electric sheep bleats and screams.\n\nAs its distressed screech shakes the air,\nflashes of light hit the eyes.\n\nThe buildings are lit brighter than ever.\n\nSoon, the light from the creature’s cloud dimmed.\n\nCould it be dreaming?\n\nThe sheep appeared to have closed its eyes after it fell silent.
   PL: Elektryczna owca krzyczy.\n\nPrzykry krzyk łopocze hałaśliwie\ni rozświetla przestrzeń błyskami.\n\nŚwiatła budynków rozjarzyły się tak, że zdawały się płonąć.\n\nWkrótce światło bijące z jej chmury przygasło.\n\nCzyżby śniła?\n\nOwca, która przestała krzyczeć, wyglądała, jakby zamknęła oczy.

## Wydarzenie interaktywne [901033]: 901033 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

307. [Wydarzenie [901033] — opis] '이 지네는 초고압의 전기를 방출할 수 있습니다.'\n\n수조의 안내문에는 그렇게 적혀있다.\n\n이곳은 수족관일까, 연구실일까.\n\n지네의 마디마디는 매끄럽지 않은지\n움직일 때마다 불꽃을 일으킨다.\n\n수조 앞에는 두 가지 버튼이 놓여있다.\n\n전기 모양 버튼, 물방울 모양의 버튼.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “This centipede is capable of discharging a high voltage.”\n\nThat’s what the sign attached to the tank says.\n\nIs this an aquarium, or a laboratory?\n\nThe segments of the creature spark each time they move,\nsuggesting faulty connections.\n\nThere are two buttons at the tank.\n\nOne is shaped like a thunderbolt, while the other looks like a waterdrop.
   PL: “Ta skolopendra potrafi wyładować prąd o bardzo wysokim napięciu.”\n\nTak głosi tabliczka na akwarium.\n\nCzy to oceanarium, czy laboratorium?\n\nSegmenty skolopendry chyba nie są gładkie,\nbo przy każdym ruchu sypią iskrami.\n\nPrzed akwarium są dwa przyciski.\n\nJeden w kształcie błyskawicy, drugi w kształcie kropli.
308. [Wydarzenie [901033] — opcja 1 — opcja wyboru] 전기모양 버튼을 누른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#0].message
   limit: do 120 znaków
   EN: Press the lightning-shaped button.
   PL: Nacisnąć przycisk w kształcie błyskawicy.
309. [Wydarzenie [901033] — opcja 1 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#0].messageDesc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Wydarzenie [901033] — opcja 1 — wariant 1 — rezultat wyboru] '지네에게 자극과 고통을 주면\n방출하는 전기의 강도가 더 강해집니다.'\n\n버튼 위의 안내문은 그렇게 적혀있다.\n\n전기 모양의 버튼을 누르면 그렇게 되는 걸까.\n\n버튼을 누르니, 기계적인 소리가 한동안 들리고는 멈췄다.\n\n달칵, 아래에서는 충전지 케이스처럼\n생긴 것이 튀어나왔다.\n\n지네는 아까부터 움직임이 없다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#0].result[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Apply stimulation and pain to the centipede\nto increase the discharge intensity.”\n\nSo writes a message above the buttons.\n\nThat seems to be what this one does.\n\nWhen you pressed it, a mechanical sound played for a short while.\n\nAn item that resembles a battery casing\ndropped through the chute below. \n\nThe centipede isn’t moving.
   PL: “Bodźce i ból zadawane skolopendrze\nzwiększają natężenie wyładowań.”\n\nTak głosi napis nad przyciskiem.\n\nCzy to właśnie robi przycisk z błyskawicą?\n\nPo naciśnięciu przez chwilę słychać było mechaniczny szum, po czym ucichł.\n\nKlik. Z dołu wyskoczyło coś,\nco wyglądało jak obudowa akumulatora.\n\nSkolopendra od dłuższej chwili się nie rusza.
311. [Wydarzenie [901033] — opcja 2 — opcja wyboru] 물방울 모양 버튼을 누른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#1].message
   limit: do 120 znaków
   EN: Press the droplet-shaped button.
   PL: Nacisnąć przycisk w kształcie kropli.
312. [Wydarzenie [901033] — opcja 2 — podpowiedź efektu] 질투 · 분노 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#1].messageDesc
   limit: do 120 znaków
   EN: Envy & Wrath Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Gniew). Sukces: otrzymujesz E.G.O Gift (Ładunek)
313. [Wydarzenie [901033] — opcja 3 — opcja wyboru] 모든 버튼을 연타한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#2].message
   limit: do 120 znaków
   EN: Rapidly mash both buttons.
   PL: Walić we wszystkie przyciski.
314. [Wydarzenie [901033] — opcja 3 — podpowiedź efektu] 전투 승리 시, 파열 E.G.O GIFT · 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Rupture E.G.O Gift and a Charge E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Rozerwanie) i E.G.O Gift (Ładunek)
315. [Wydarzenie [901033] — opcja 3 — wariant 1 — rezultat wyboru] '지네에게 자극과 고통을 주면 방출하는 전기의 강도가 더 강해집니다.'\n\n버튼 위의 안내문을 무시하고 두 버튼을 마구잡이로 눌렀다.\n\n아래에서는 충전지 케이스 같이 생긴 것들이 튀어나오고 있다.\n\n수조에는 물이 차오르고, 지네가 이리저리 몸을 꼰다.\n\n그러다 수조의 유리에 금이 가더니, 고압 전류가 흐르는 물과 함께 지네가 빠져나왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901033].options[#2].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Apply stimulation and pain to the centipede to increase the discharge intensity.”\n\nYou ignore the warning sign and start rapidly mashing the two buttons.\n\nThe machine begins ejecting battery casings from its body.\n\nWater fills the tank, and the centipede begins to writhe.\n\nThe glass window on the tank fractures for a moment—then out comes the electrified water and the centipede.
   PL: “Bodźce i ból zadawane skolopendrze zwiększają natężenie wyładowań.”\n\nIgnorując napis nad przyciskami, zacząłem na oślep wciskać oba.\n\nZ dołu wyskakują jedna po drugiej rzeczy przypominające obudowy akumulatorów.\n\nAkwarium wypełnia się wodą, a skolopendra wije się na wszystkie strony.\n\nW końcu szyba akwarium pękła i skolopendra wydostała się razem z wodą, przez którą płynął prąd wysokiego napięcia.

## Wydarzenie interaktywne [901034]: 901034 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

316. [Wydarzenie [901034] — opis] 어두운 이곳은 공장일지 모른다.\n\n날카로운 기계음이 울려 퍼진다.\n형광빛의 눈과 같은 조명이 나를 바라본다.\n\n로봇은 천천히 다가온다.\n\n완성되지 않았는지, 움직일 때마다\n전선들이 여기저기 터져 나와 있다.\n\n끈덕지게 흐르고 있는 저건 부동액일까, 아니면 피일까.\n\n그때, 로봇의 가슴에 있는 단말기가 번쩍였다.\n\n무언가를 입력할 수 있을 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This dark place might be a factory.\n\nA sharp mechanical noise zips through the air.\nIlluminating eyes are fixed on you.\n\nA robot slowly approaches.\n\nIt appears to be incomplete, as suggested by the bare wires protruding with each movement.\n\nIs that leakage antifreeze, or blood?\n\nWhile you were wondering, the terminal on its chest flashed to life.\n\nLooks like you can write something.
   PL: To mroczne miejsce może być fabryką.\n\nRozbrzmiewa przenikliwy dźwięk maszyn.\nPatrzą na mnie fluorescencyjne światła, podobne do oczu.\n\nRobot powoli się zbliża.\n\nChyba nie został ukończony, bo przy każdym ruchu\ntu i ówdzie wyłażą z niego kable.\n\nCzy to, co z niego lepko cieknie, to płyn niezamarzający, czy krew?\n\nW tej chwili terminal na piersi robota rozbłysnął.\n\nChyba można coś na nim wpisać.
317. [Wydarzenie [901034] — opcja 1 — opcja wyboru] 안녕이라고 적는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#0].message
   limit: do 120 znaków
   EN: Write [Hello].
   PL: Wpisać “Cześć”.
318. [Wydarzenie [901034] — opcja 1 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#0].messageDesc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Wydarzenie [901034] — opcja 1 — wariant 1 — rezultat wyboru] 로봇은 힘겹게 양팔을 들어 올린다.\n\n단말기에는 다음과 같은 말이 출력된다.\n\n<환영합니다, 손님. 마을 견학은 즐거우셨습니까?\n기념품을 증정해 드립니다.>\n\n단말기는 웃고 있지만 로봇의 몸짓에서\n살려달라는 아우성이 들리는 것만 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#0].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The robot lifts both arms with some struggle.\n\nThe terminal prints out its words:\n\n<Welcome, Dear Guest. Have you enjoyed the town tour?\nWe’d like you to have a souvenir. :-)>\n\nA smile is displayed on the terminal,\nbut in the robot’s gestures, you feel a plea for help.
   PL: Robot z trudem unosi obie ręce.\n\nNa terminalu wyświetla się:\n\n<Witamy, Szanowny Gościu. Czy zwiedzanie miasteczka było udane?\nPragniemy wręczyć pamiątkę.>\n\nTerminal się uśmiecha, ale w gestach robota\nzdaje się słyszeć wołanie o ratunek.
320. [Wydarzenie [901034] — opcja 2 — opcja wyboru] 잘가라고 적는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#1].message
   limit: do 120 znaków
   EN: Write [Goodbye].
   PL: Wpisać “Żegnaj”.
321. [Wydarzenie [901034] — opcja 2 — wariant 1 — rezultat wyboru] 단말기가 붉게 변하고, 경고음이 울려 퍼진다.\n\n로봇은 괴로워하듯 격하게 진동한다.\n\n<잘 가요. 잘 가, 잘가잘가잘가잘가잘가잘가잘가잘가잘가>\n\n단말기에 한 가지 단어만 빽빽하게 차더니,\n부품들과 살점을 뿜어내며 눈앞에서 로봇은 폭발했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#1].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The terminal’s light goes red, and warnings start to blare.\n\nThe robot shakes intensely as if in pain.\n\n<Farewell. Farewell, FarewellFarewellFarewellFarewellFarewellFarewellFarewellFarewellFarewell>\n\nA single word filled the whole screen moments before the robot exploded into bits of metal and gore before your eyes.
   PL: Terminal czerwienieje, rozlega się sygnał ostrzegawczy.\n\nRobot trzęsie się gwałtownie, jakby cierpiał.\n\n<Żegnaj. Żegnaj, żegnajżegnajżegnajżegnajżegnajżegnajżegnajżegnajżegnaj>\n\nTerminal zapełnił się gęsto jednym słowem,\na robot wybuchnął na naszych oczach, rozbryzgując części i strzępy mięsa.
322. [Wydarzenie [901034] — opcja 3 — opcja wyboru] 바보라고 적는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#2].message
   limit: do 120 znaków
   EN: Write [Dumbass].
   PL: Wpisać “Głupek”.
323. [Wydarzenie [901034] — opcja 3 — podpowiedź efektu] 전투 승리 시, 화상 E.G.O GIFT · 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Burn E.G.O Gift and a Charge E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Oparzenie) i E.G.O Gift (Ładunek)
324. [Wydarzenie [901034] — opcja 3 — wariant 1 — rezultat wyboru] 로봇이 바들바들 떨기 시작한다.\n\n겁에 질렸다기보다는 화가 난 것처럼 보인다.\n\n단말기에 적힌 단어의 의미를 알아차린 걸까?\n\n<적대적 개체 감지, 적대적 개체 감지.>\n\n<규칙 D63ICRQ1에 의해 퇴거 절차를 이행합니다!>\n\n로봇이 양팔을 맹렬하게 휘두른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901034].options[#2].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The robot begins to tremble uncontrollably.\n\nNot out of fear, no—out of anger.\n\nMaybe it knows what the word written on the terminal means?\n\n<Hostile entity detected. Hostile entity detected.>\n\n<Commencing eviction in accordance to rule D63ICRQ1!>\n\nThe robot begins wildly flailing its arms.
   PL: Robot zaczyna dygotać.\n\nWygląda raczej na rozgniewanego niż przerażonego.\n\nCzyżby zrozumiał znaczenie słowa na terminalu?\n\n<Wykryto wrogi obiekt, wykryto wrogi obiekt.>\n\n<Zgodnie z regułą D63ICRQ1 wszczynam procedurę usunięcia!>\n\nRobot wściekle wymachuje rękami.

## Wydarzenie interaktywne [90103401]: 90103401 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

325. [Wydarzenie [90103401] — opcja 1 — opcja wyboru] 마을에 대해 설명해달라고 적는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103401].options[#0].message
   limit: do 120 znaków
   EN: Ask for an explanation of the “town”.
   PL: Wpisać prośbę o wyjaśnienie, co to za miasteczko.
326. [Wydarzenie [90103401] — opcja 1 — wariant 1 — rezultat wyboru] <질문을 이해하지 못했습니다.>\n\n로봇은 고개를 갸웃거리며 그런 말을 출력했다.\n\n반대쪽으로 까딱이지 않는 고개를 계속해서\n들어 올리려 시도하며, 다음 말을 출력한다.\n\n<혹시 손님은 마을을 견학하지 않았습니까?>\n\n그것은 대답을 원하는 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103401].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Failed to parse question.>\n\nThe robot tilted its head.\n\nWhile unable to lift and tilt its head in the other direction,\nit displays a question on the screen.\n\n<Did you not take a tour of the town, Dear Guest?>\n\nIt seems to want an answer.
   PL: <Nie zrozumiano pytania.>\n\nRobot przekrzywił głowę i wyświetlił te słowa.\n\nWciąż próbując unieść głowę, która nie chce\nprzechylić się w drugą stronę, wyświetla kolejne:\n\n<Czyżby Szanowny Gość nie zwiedzał miasteczka?>\n\nWygląda na to, że oczekuje odpowiedzi.
327. [Wydarzenie [90103401] — opcja 2 — opcja wyboru] 기념품을 받아들고 떠난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103401].options[#1].message
   limit: do 120 znaków
   EN: Take the souvenir and leave.
   PL: Wziąć pamiątkę i odejść.

## Wydarzenie interaktywne [90103402]: 90103402 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

328. [Wydarzenie [90103402] — opcja 1 — opcja wyboru] 솔직하게 대답한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103402].options[#0].message
   limit: do 120 znaków
   EN: Confess the truth.
   PL: Odpowiedzieć szczerze.
329. [Wydarzenie [90103402] — opcja 1 — wariant 1 — rezultat wyboru] <그렇다면 기념품을 증정할 수 없습니다!>\n\n갑자기 단말기가 위로 덜컹거리며 열리더니,\n기계 팔이 튀어나와 내게서 무언가를 잡아채려 했다.\n\n<기념품 압수에 협조하십시오! 거짓말은 나쁩니다.>\n\n이리저리 몸을 비틀어 피하자,\n기계 팔의 속도는 더욱 빨라져 갔다.\n\n<협조하지 않을 경우,\n규칙A62GBFE1에 의해 처벌될 수 있습니다!>\n\n자리를 벗어나지 않고는 그것은 멈출 것 같지 않았기에,\n나는 넘어지듯이 그곳에서 달려 빠져나왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103402].options[#0].result[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Then you may not have a souvenir!>\n\nThe terminal suddenly opened upward,\nand a mechanical arm popped out, trying to snatch something from you.\n\n<Please cooperate with confiscation! Lying is bad behavior.>\n\nAs you duck and twist out of the arm’s way,\nit gradually grew faster.\n\n<Please cooperate,\nor you may be punished according to Rule #A62GBFE1!>\n\nYou hurriedly made your escape,\nfleeing the robot’s unending rampage.
   PL: <W takim razie nie możemy wręczyć pamiątki!>\n\nTerminal nagle odskoczył z łoskotem do góry,\na spod niego wystrzeliło mechaniczne ramię i próbowało mi coś wyrwać.\n\n<Proszę współpracować przy konfiskacie pamiątki! Kłamstwo jest złe.>\n\nGdy wywijałem się na wszystkie strony,\nramię poruszało się coraz szybciej.\n\n<W przypadku braku współpracy\nmoże zostać nałożona kara zgodnie z regułą A62GBFE1!>\n\nNie zanosiło się, że przestanie, dopóki stamtąd nie odejdę,\nwięc rzuciłem się do ucieczki, niemal się przewracając.
330. [Wydarzenie [90103402] — opcja 2 — opcja wyboru] 마을을 견학했다고 말한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103402].options[#1].message
   limit: do 120 znaków
   EN: Tell it that you took a tour.
   PL: Powiedzieć, że zwiedziło się miasteczko.
331. [Wydarzenie [90103402] — opcja 2 — wariant 1 — rezultat wyboru] <그렇다면 견학 프로그램에 문제가 있었던 것 같습니다.>\n\n로봇은 그 말을 출력한 뒤\n한참을 가만히 서 있었다.\n\n망가진 걸까, 그런 생각을\n하고 있을 때 단말기가 번쩍였다.\n\n<관리자 호출을 계속 시도했지만 응답하지 않습니다.>\n\n<시스템 이상, 시스템 이상.>\n\n<재부팅 중…>\n\n그러고는 파란 화면에 무언가 복잡한\n말을 계속해서 뱉어낼 뿐이었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103402].options[#1].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <There must have been an issue with the tour program.>\n\nAfter printing those words,\nthe robot stood still for a while.\n\nJust when you started to wonder if it was broken,\nthe terminal flashed.\n\n<No response after multiple requests to the Administrator.>\n\n<System Error. System Error.>\n\n<Rebooting…>\n\nAfter that, it kept throwing up complicated words\non a blue screen.
   PL: <W takim razie zapewne wystąpił problem z programem zwiedzania.>\n\nPo wyświetleniu tych słów\nrobot długo stał bez ruchu.\n\nGdy zacząłem się zastanawiać,\nczy się nie zepsuł, terminal rozbłysnął.\n\n<Wielokrotne próby wezwania administratora pozostały bez odpowiedzi.>\n\n<Błąd systemu, błąd systemu.>\n\n<Ponowne uruchamianie…>\n\nPo czym na niebieskim ekranie wypluwał już tylko\njakieś zawiłe komunikaty.
332. [Wydarzenie [90103402] — opcja 3 — opcja wyboru] 대답하지 않고 떠난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103402].options[#2].message
   limit: do 120 znaków
   EN: Leave without answering.
   PL: Odejść bez odpowiedzi.

## Wydarzenie interaktywne [901035]: 901035 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

333. [Wydarzenie [901035] — opis] '여기는 나만의 공간이야.'\n\n'내가 정한 방식대로 놀아야 하는 곳이야!'\n\n그렇게 하지 않으면 큰일 나는 곳인 것만 같다.\n\n'가위바위보 하자!'\n\n'난 가위를 낼게, 너는?'
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “This here’s ma turf.”\n\n“Here folks play by ma rules, or else!”\n\nSounds like there can be dire consequences.\n\n“Let’s play rock, paper, scissors!”\n\n“I’ll go fer scissors. How ‘bout you?”
   PL: “To moje miejsce.”\n\n“Tu trzeba się bawić tak, jak ja mówię!”\n\nWygląda na to, że kto się nie posłucha, będzie miał kłopoty.\n\n“Zagrajmy w papier, kamień, nożyce!”\n\n“Ja pokażę nożyce, a ty?”
334. [Wydarzenie [901035] — opcja 1 — opcja wyboru] 바위를 낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#0].message
   limit: do 120 znaków
   EN: Play rock.
   PL: Pokazać kamień.
335. [Wydarzenie [901035] — opcja 1 — wariant 1 — rezultat wyboru] 무얼 하든 이기는 편이 나을 거라는 생각이 들었다.\n\n그것은 물끄러미 바위를 내민\n손을 내려다보더니 빙긋 웃었다.\n\n'네가 졌어.'\n\n그러더니 한쪽 팔이 커다란 가위로\n바꾸고선 그 팔을 잘라내 버렸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#0].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You felt like you ought to win here.\n\nIt stared at your balled-up fist and smiled.\n\n“You lose.”\n\nThen, it morphed one of its arms\ninto a massive pair of scissors to chop your arm off.
   PL: Pomyślałem, że cokolwiek się stanie, lepiej wygrać.\n\nTo coś popatrzyło w milczeniu na pięść\nzaciśniętą w kamień i uśmiechnęło się.\n\n“Przegrałeś.”\n\nPo czym zamieniło jedną rękę w wielkie nożyce\ni odcięło mi rękę.
336. [Wydarzenie [901035] — opcja 2 — opcja wyboru] 보를 낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#1].message
   limit: do 120 znaków
   EN: Play paper.
   PL: Pokazać papier.
337. [Wydarzenie [901035] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#1].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Wydarzenie [901035] — opcja 2 — wariant 1 — rezultat wyboru] 놀아주기 위해서는, 일부러 지는 것도\n나쁜 방법은 아닐 것이다.\n\n그것은 물끄러미 손바닥을\n내려다보더니 샐쭉한 표정을 지었다.\n\n'네가 이겼어. 가위는 천이 있어야 쓸모가 있거든.'\n\n그러더니 상품이라면서 손바닥에 작은 인형을 내려놓았다.\n\n'자, 가위와 천으로 만든 인형이야.'
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#1].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It might be a good idea to lose and play along.\n\nIt stared into your open palm and went sulky.\n\n“You win. Scissors are only useful when cloth’s around.”\n\nThen, it placed a small puppet in your hand as a reward.\n\n“Here, a prize dolly made wiv scissors and cloth.”
   PL: Żeby się z nim pobawić, celowo przegrać\nto chyba niezły pomysł.\n\nTo coś popatrzyło w milczeniu na otwartą dłoń\ni się nadąsało.\n\n“Wygrałeś. Nożyce bez papieru są do niczego.”\n\nPo czym położyło mi na dłoni małą laleczkę, mówiąc, że to nagroda.\n\n“Masz, laleczka wycięta nożycami z papieru.”
339. [Wydarzenie [901035] — opcja 3 — opcja wyboru] 가위를 낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#2].message
   limit: do 120 znaków
   EN: Play scissors.
   PL: Pokazać nożyce.
340. [Wydarzenie [901035] — opcja 3 — wariant 1 — rezultat wyboru] 이기는 쪽도 지는 쪽도 좋은 결과가\n아닐 것이란 생각이 들었다.\n\n그것은 자신과 같은 모양의 손을 내려다보더니\n조금 언짢은 듯한 표정을 보였다.\n\n'비겼잖아. 내가 가위를 안 낼 거라고 생각 한 거야?'\n\n나를 믿지 않는 사람하고는 안 놀아,\n그런 말을 한 것 같다는 생각이 들었을 때,\n이미 공간은 전혀 다른 곳으로 변해 있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901035].options[#2].result[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You figured that neither a win nor a loss would end well.\n\nLooking at both your and its matching shaped hands,\nit grew rather upset.\n\n“A draw. Did you think I wouldn’t play scissors?”\n\n“I don’t play with folks who don’t trust me.”\nA remark like that seemed to ring in your ears,\nas before you realized it, your surroundings had shifted completely.
   PL: Pomyślałem, że ani wygrana, ani przegrana nie skończą się dobrze.\n\nTo coś popatrzyło na dłoń ułożoną tak samo jak jego\ni zrobiło nieco urażoną minę.\n\n“Remis. Myślałeś, że nie pokażę nożyc?”\n\nNie bawię się z kimś, kto mi nie wierzy -\nwydało mi się, że coś takiego usłyszałem,\na przestrzeń była już zupełnie innym miejscem.

## Wydarzenie interaktywne [901012]: 901012 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

341. [Wydarzenie [901012] — opis] 사람 가죽을 덮어 쓴 무언가가 제자리에서 삐그덕 거리며 춤을 추고있다.\n그것은 이윽고, 나를 발견한다.\n거미처럼 다그닥거리며 다가온 그것은, 나에게 이렇게 말한다.\n\n"저는 어제 이런 표정을 지었어요."\n\n휘익휘익. 타다닥.\n"내일은 어떤 표정 지을 것 같아요?"\n\n휘릭. 타다다닥.\n"우리는 어떤 표정을 지어야만 할까요?"
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A thing wearing human skin was dancing in place, clicking and creaking.\nIt soon spots me.\nClopping like a spider, it talks to me.\n\n"I made this face yesterday."\n\nFwip-pip. Tap-trrt.\n"What face do you think I'll make tomorrow?"\n\nFwip. Trrt-tap.\n"What face should we make?"
   PL: Coś, co naciągnęło na siebie ludzką skórę, tańczy w miejscu, skrzypiąc.\nW końcu mnie dostrzega.\nPodchodzi, stukając jak pająk, i mówi do mnie tak:\n\n“Wczoraj moja twarz wyglądała tak.”\n\nŚwist, świst. Tup-tup-tup.\n“Jak myślisz, jaką minę zrobię jutro?”\n\nFiuu. Tup-tup-tup-tup.\n“Jaką minę powinniśmy zrobić?”
342. [Wydarzenie [901012] — opcja 1 — opcja wyboru] 웃으면 된다고 생각해.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#0].message
   limit: do 120 znaków
   EN: I think we will smile.
   PL: Myślę, że wystarczy się uśmiechnąć.
343. [Wydarzenie [901012] — opcja 1 — wariant 1 — rezultat wyboru] "웃어? 웃어? 웃어!"\n\n소음과도 같은 괴기한 웃음 소리가 퍼진다.\n\n"웃을게! 웃을게!"\n\n찌익, 휘리릭. 타다닥.\n\n굳은 가죽이 억지로 늘려지는 소리, 표정이 정신 없이 바뀌는 소리.\n\n그 모든 것들이 한 차례 휩쓸고 간 후에야, 나의 가죽을 앗아갔다는 걸 깨달을 수 있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#0].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Smile? Smile? Smile!"\n\nA creepy laughter bursts out, almost indistinguishable from noise.\n\n"I'll smile! I'll smile!"\n\nKrrrt, fwip. Trrt-tap.\n\nSounds of stiffened skin being stretched, and faces hastily shifting.\n\nOnly after all those sounds stormed past, I realized that my skin was taken.
   PL: “Uśmiechnąć? Uśmiechnąć? Uśmiechnąć!”\n\nRozchodzi się upiorny śmiech, podobny do zgiełku.\n\n“Uśmiechnę się! Uśmiechnę!”\n\nTrrrach, fiuu. Tup-tup-tup.\n\nOdgłos sztywnej skóry rozciąganej na siłę, odgłos min zmieniających się jak oszalałe.\n\nDopiero gdy to wszystko przetoczyło się nade mną, zrozumiałem, że odebrano mi skórę.
344. [Wydarzenie [901012] — opcja 2 — opcja wyboru] 아무 표정도 짓지마.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#1].message
   limit: do 120 znaków
   EN: Don't make any expression.
   PL: Nie rób żadnej miny.
345. [Wydarzenie [901012] — opcja 2 — podpowiedź efektu] 선택 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#1].messageDesc
   (powtórzenie elementu 280 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Wydarzenie [901012] — opcja 2 — wariant 1 — rezultat wyboru] "표정을 짓지 말라고?"\n\n"그거 어떻게 하는 거지?"\n\n"어떻게? 어떻게?"\n\n찌익, 휘리릭. 타다닥.\n\n혼란스러워 하는 듯한 소리와 빠르게 회전하는 소리가 어지럽게 울리더니...\n\n"......."\n\n어느 순간, 그것이 있던 자리에는 가죽으로 된 가면 만이 남아있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#1].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Don't make any?"\n\n"How do I do that?"\n\n"How? How?"\n\nKrrrt, fwip. Trrt-tap.\n\nA hazy racket of confused sounds and rapid spins stirred the air...\n\n"......."\n\nThen, only a leather mask remained where it stood.
   PL: “Nie robić miny?”\n\n“A jak to się robi?”\n\n“Jak? Jak?”\n\nTrrrach, fiuu. Tup-tup-tup.\n\nOdgłosy jakby zagubienia i szybkiego wirowania rozbrzmiały chaotycznie…\n\n“…”\n\nW pewnej chwili tam, gdzie to stało, została już tylko skórzana maska.
347. [Wydarzenie [901012] — opcja 3 — opcja wyboru] 울고 더 울어서 가라앉아.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#2].message
   limit: do 120 znaków
   EN: Cry and cry until you sink.
   PL: Płacz i płacz, aż utoniesz.
348. [Wydarzenie [901012] — opcja 3 — wariant 1 — rezultat wyboru] "우에에에에엥!"\n\n오만 생명이 함께 울부짖는 것만 같은 소리가 귀를 찢을 기세로 퍼져나왔다.\n\n"으아앙! 으아앙!"\n\n정신을 쏙 빼놓을 것만 같은 그 울음소리가 그쳤을 때는,\n\n피폐해진 정신만이 남기고, 그것이 사라진 후 였다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901012].options[#2].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Bweeeeh!"\n\nEar-piercing cries of what felt like countless lives burst forth.\n\n"Waah! Waah!"\n\nWhen the disorienting cry finally stopped,\n\nIt had already disappeared, leaving only weathered minds.
   PL: “Łeeeeeeee!”\n\nRozległ się dźwięk, jakby zawodziły naraz wszystkie żywe istoty, aż pękały bębenki.\n\n“Uaaa! Uaaa!”\n\nGdy ten płacz, od którego można postradać zmysły, ucichł,\n\nto coś już zniknęło, zostawiając po sobie tylko wycieńczone umysły.

## Wydarzenie interaktywne [901015]: 901015 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

349. [Wydarzenie [901015] — opis] 증기가 자욱하다.\n\n단순히 물이 끓어 맺힌 것이 아닌, 갈색 빛을 띈 증기다.\n\n그 너머에서, 누군가의 목소리가 들려온다.\n\n"음! 역시 술은 병 째로 마셔야 맛이지!"\n\n"요즘엔 서쪽에서 온 술이 입에 맞더군."\n\n"어이! 너는 술 좋아하나?"
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The air is thick with steam.\n\nIt's not simply gaseous water; the steam's color is brown.\n\nBeyond the veil of steam, you hear a voice.\n\n"Mhm! It's only right to drink straight from the bottle!"\n\n"The ones from the west are good-tasting these days."\n\n"You there! You like booze?"
   PL: Wszędzie gęsta para.\n\nNie zwykła para z gotującej się wody, tylko brunatna.\n\nZza niej dobiega czyjś głos.\n\n“Hm! Trunek najlepiej smakuje prosto z butelki!”\n\n“Ostatnio najbardziej mi podchodzą trunki z zachodu.”\n\n“Hej! Lubisz wypić?”
350. [Wydarzenie [901015] — opcja 1 — opcja wyboru] 좋아한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#0].message
   limit: do 120 znaków
   EN: I do.
   PL: Lubię.
351. [Wydarzenie [901015] — opcja 2 — opcja wyboru] 좋아하지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#1].message
   limit: do 120 znaków
   EN: I don't.
   PL: Nie lubię.
352. [Wydarzenie [901015] — opcja 2 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#1].messageDesc
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Wydarzenie [901015] — opcja 2 — wariant 1 — rezultat wyboru] "에잉! 진짜 좋은 술을 안 마셔 봐서 그래~ 자!"\n\n그래도 한사코 거절한다.\n\n"진짜...? 이 귀한 걸 안 마시겠다고?"\n\n역시 거절한다.\n\n"쳇... 흥이 식었어."\n\n그것은 마시던 술병을 내려놓더니, 증기 속으로 다시 돌아가버렸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#1].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Pfeh! You only hate it because you haven't had a taste of the good ones~ Here!"\n\nIt's met with a staunch refusal.\n\n"Seriously...? You won't drink this precious stuff?"\n\nStill rejected.\n\n"Tch... My mood's all dampened now."\n\nIt placed the bottle of alcohol down, and walked back into the veil of steam.
   PL: “Ee tam! To dlatego, że nie piłeś jeszcze naprawdę dobrego trunku~ Masz!”\n\nMimo to stanowczo odmawiam.\n\n“Serio…? Nie wypijesz takiego rarytasu?”\n\nZnów odmawiam.\n\n“Tsk… Cała ochota mi przeszła.”\n\nTo coś odstawiło butelkę, z której piło, i wróciło w kłęby pary.
354. [Wydarzenie [901015] — opcja 3 — opcja wyboru] 술이 없는 삶은 생각해본 적도 없다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#2].message
   limit: do 120 znaków
   EN: I don't know how to live without alcohol.
   PL: Nie wyobrażam sobie życia bez trunku.
355. [Wydarzenie [901015] — opcja 3 — podpowiedź efektu] 나태 · 탐식 유리 판정 진행 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901015].options[#2].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Gluttony Advantage check to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift

## Wydarzenie interaktywne [901030]: 901030 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

356. [Wydarzenie [901030] — opis] 이 곳은 어두운 동굴이다.\n\n동굴속에서는 딱딱한 것을 부딪히는 듯한 소리가 시끄럽고 요란스럽게 불규칙적으로 들려온다.\n\n소음의 주인은 거대한 세 개의 두개골이다. 저마다 딱딱거리는 소리를 내며 앞으로 다가온다.\n\n그들은 몸이 없다. 그러니 구른다. 구르면서도 쉬지 않고 소리를 낸다.\n\n발 밑 까지 굴러온 세 해골을 보니, 셋 다 각각의 표정을 가지고 있다.\n\n하나를 선택해야 하는 걸까?
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is a dark cavern.\n\nSounds of hard objects hitting each other loudly echo at random intervals.\n\nThe noise is coming from three large skulls. They approach us, clacking and rattling.\n\nThey have no bodies. So they roll. They make noises endlessly even as they roll.\n\nLooking at the three skulls that rolled at our feet, we find they have different expressions.\n\nShould we choose one of them?
   PL: To mroczna jaskinia.\n\nZ wnętrza dobiega hałaśliwy, nieregularny łoskot, jakby coś twardego obijało się o siebie.\n\nŹródłem hałasu są trzy ogromne czaszki. Każda klekocze, sunąc naprzód.\n\nNie mają ciał. Więc się toczą. I tocząc się, nieustannie hałasują.\n\nGdy trzy czaszki dotoczyły się do moich stóp, widzę, że każda ma inny wyraz twarzy.\n\nCzy trzeba wybrać jedną?
357. [Wydarzenie [901030] — opcja 1 — opcja wyboru] 웃는 해골을 선택한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].options[#0].message
   limit: do 120 znaków
   EN: Choose the laughing skull.
   PL: Wybrać roześmianą czaszkę.
358. [Wydarzenie [901030] — opcja 2 — opcja wyboru] 화난 해골을 선택한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].options[#1].message
   limit: do 120 znaków
   EN: Choose the angry skull.
   PL: Wybrać rozgniewaną czaszkę.
359. [Wydarzenie [901030] — opcja 2 — podpowiedź efektu] 분노 · 질투 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].options[#1].messageDesc
   limit: do 120 znaków
   EN: Wrath & Envy Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
360. [Wydarzenie [901030] — opcja 3 — opcja wyboru] 정신나간 해골을 선택한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].options[#2].message
   limit: do 120 znaków
   EN: Choose the deranged skull.
   PL: Wybrać obłąkaną czaszkę.
361. [Wydarzenie [901030] — opcja 3 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901030].options[#2].messageDesc
   limit: do 120 znaków
   EN: Lust & Gloom Advantage check. Pass to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Przebicie)

## Wydarzenie interaktywne [901036]: 901036 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

362. [Wydarzenie [901036] — opis] 이 꽃은 한때 작고 아름다울 한송이 장미였다.\n\n하지만 지금은 모든 피를 머금어 잔혹한 냄새를 풍긴다.\n\n피를 마시고 거대해진 장미는, 어느 샘물로 부터 넘쳐 흐른 피를 마셨다.\n\n그저 하염없이.\n\n흘러오는 피를 여러 갈래로 갈라진 자신의 뿌리로 게걸스럽게 마시고 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This flower was once a rose that could have been tiny and beautiful.\n\nBut now, the blood it holds gives off a cruel smell.\n\nDrinking and growing giant, it sucked in blood that overflowed from a spring.\n\nWithout an end.\n\nIt greedily gobbles up the stream of blood with its branched roots.
   PL: Ten kwiat był niegdyś różą, małą i piękną.\n\nAle teraz nasiąkł wszelką krwią i bije od niego okrutny zapach.\n\nRóża, która urosła od krwi, piła krew przelewającą się z pewnego źródła.\n\nPo prostu bez końca.\n\nZachłannie pije napływającą krew rozgałęzionymi korzeniami.
363. [Wydarzenie [901036] — opcja 1 — opcja wyboru] 샘물을 막아 피를 못 마시게 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#0].message
   limit: do 120 znaków
   EN: Plug the spring to stop it from drinking blood.
   PL: Zatkać źródło, żeby nie mogła pić krwi.
364. [Wydarzenie [901036] — opcja 1 — wariant 1 — rezultat wyboru] 샘물의 입구를 막아 넘치는 피를 흐르지 못하게 막았다.\n\n그러나 그것은 장미에겐 억울한 일이다.\n\n장미가 그 샘물의 피를 넘치게 한 것은 아니다.\n\n그저 장미는 피를 좋아하여 그 곳에 싹튼 것 뿐이다.\n\n좋아하던 것이 사라졌으니, 그것은 이제 우리의 피를 원할 것이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#0].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The spring was blocked so that it can't drink the overflowing blood.\n\nHowever, it's an unfair action for the rose.\n\nThe rose wasn't responsible for causing the spring to overflow.\n\nIt simply took root here because it liked blood.\n\nNow that the source of its favorite thing is gone, it will try to take our blood.
   PL: Zatkaliśmy wylot źródła, by przelewająca się krew nie mogła płynąć.\n\nAle dla róży to krzywda.\n\nTo nie róża sprawiła, że krew w źródle się przelewa.\n\nRóża po prostu lubi krew i dlatego tu wykiełkowała.\n\nSkoro zniknęło to, co lubiła, teraz zapragnie naszej krwi.
365. [Wydarzenie [901036] — opcja 2 — opcja wyboru] 샘물의 입구를 부숴 더 넓혀 피를 더 많이 마시게 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#1].message
   limit: do 120 znaków
   EN: Break the spring's entryway to let more blood out.
   PL: Rozbić wylot źródła, żeby róża mogła pić więcej krwi.
366. [Wydarzenie [901036] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#1].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Wydarzenie [901036] — opcja 2 — wariant 1 — rezultat wyboru] 샘물을 부수자 어느 누군가의 피였을 것이 폭포처럼 흘러 넘쳐 장미에게 흐른다.\n\n장미는 기쁨에 겨워하는듯 뿌리를 철썩이고 그위에 드러누우려한다.\n\n그렇게 장미는 핏속에 몸을 맡겨 고개를 떨구었고 가라앉았다.\n\n가라앉은 그 중심에, 자그마한 꽃이 또 하나 피어난 것을 보았다.\n\n이것은 보답이라는 것일까. 조심히 그것을 주워들었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#1].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the spring's entryway was broken, the blood that must've belonged to someone in the past flows like a waterfall and onto the rose.\n\nAs if overjoyed, the rose waves its roots and lies in the pool of blood.\n\nLike that, the rose drooped low and sank into blood.\n\nAt the center, a small flower bloomed.\n\nCould this be its reward? We carefully picked it up.
   PL: Gdy rozbiliśmy źródło, krew, która pewnie należała kiedyś do kogoś, chlusnęła jak wodospad i spłynęła do róży.\n\nRóża, jakby nie mogła się nacieszyć, chlapie korzeniami i próbuje się w niej położyć.\n\nI tak róża, oddawszy się krwi, opuściła głowę i zatonęła.\n\nW samym środku miejsca, gdzie zatonęła, zakwitł jeszcze jeden maleńki kwiat.\n\nCzyżby to była odpłata? Ostrożnie go podniosłem.
368. [Wydarzenie [901036] — opcja 3 — opcja wyboru] 수감자들의 피를 마시게 한다
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#2].message
   limit: do 120 znaków
   EN: Feed it the blood of the Sinners
   PL: Napoić ją krwią Grzeszników
369. [Wydarzenie [901036] — opcja 3 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Bleed E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Krwawienie)
370. [Wydarzenie [901036] — opcja 3 — wariant 1 — rezultat wyboru] 샘물에 가득 찬 피는 누구의, 아니 어떤 것의 피일까.\n\n어디서 왔는지 모를 피 대신, 수감자들의 피를 먹여보기로 했다.\n\n이미 피를 잔뜩 머금었음에도, 장미는 잎을 뻗어 우리가 준 피를 갈망한다.\n\n수감자들의 피를 마신 장미의 아래로 자그마한 꽃이 또 하나 피어난다.\n\n피를 내어준 우리를 향한 선물일까. 조심히 꽃을 주워들었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901036].options[#2].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What is the nature of the blood that fills the spring? Who—or what—is it from?\n\nInstead of feeding it that mysterious blood, I decide to feed it blood of the Sinners.\n\nThe bloodsteeped rose extends its petals, yearning for our blood nevertheless.\n\nThe rose drinks the blood of the Sinners, and a smaller flower blossoms next to the base of its stem.\n\nPerhaps it is giving us a gift in return for our blood. I carefully pick up the flower.
   PL: Czyja, nie, raczej czego krew wypełnia źródło?\n\nZamiast krwi niewiadomego pochodzenia postanowiliśmy napoić różę krwią Grzeszników.\n\nChoć jest już cała przesiąknięta krwią, róża wyciąga liście, łaknąc krwi, którą jej dajemy.\n\nU stóp róży, która napiła się krwi Grzeszników, zakwita jeszcze jeden maleńki kwiat.\n\nCzyżby to był prezent dla nas, którzy oddaliśmy krew? Ostrożnie podniosłem kwiat.

## Wydarzenie interaktywne [901037]: 901037 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

371. [Wydarzenie [901037] — opis] 끼익거리고 삐걱거리며 흔들리는 무언가가 눈 앞에 서있다.\n\n그 속에는 분홍액체가 넘실거린다.\n\n유리병이 흔들릴때마다 움직인다.\n\n아니, 액체가 먼저 움직여 거대한 유리로된 몸통이 움직이는 것일지도 모른다.\n\n액체는 하나가 아닌 여러 개이자 여러명인 것 같다.\n\n저마다의 액체방울에는 표정이 담겨있다.\n\n그 중 한 액체방울이 슬픈표정을 지으며 짖궂은 표정을 가진 다른 방울들에 의해 밀려난다.\n\n유리로된 거대한 몸이 떨리더니, 이윽고 분홍액체 한 방울을 뱉어낸다.\n\n그 방울은 울고있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901037].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something that creaks, squeaks, and shakes is stood before us.\n\nInside it is a pink liquid.\n\nIt heaves whenever the liquid container shakes.\n\nOr it might be the liquid's movement that causes the massive glass body to move.\n\nThe liquid seems to consist of multiple things and beings.\n\nEach droplet has its own face.\n\nOne sad-looking droplet is pushed away by its mean-faced peers.\n\nThe glass giant trembles, and a pink droplet is ejected.\n\nThe droplet is crying.
   PL: Przede mną stoi coś, co skrzypi, trzeszczy i się kołysze.\n\nW środku faluje różowy płyn.\n\nPorusza się za każdym razem, gdy szklana butla się chwieje.\n\nA może to płyn porusza się pierwszy i dlatego rusza się ogromny szklany korpus.\n\nTen płyn to chyba nie jedno, lecz wiele rzeczy, wiele osób.\n\nKażda kropla ma swój wyraz twarzy.\n\nJedna z kropel, smutna, zostaje wypchnięta przez inne, o złośliwych minach.\n\nOgromne szklane ciało zadrżało i w końcu wypluło jedną różową kroplę.\n\nTa kropla płacze.
372. [Wydarzenie [901037] — opcja 1 — opcja wyboru] 분홍 물방울을 위로한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901037].options[#0].message
   limit: do 120 znaków
   EN: Comfort the pink droplet.
   PL: Pocieszyć różową kroplę.
373. [Wydarzenie [901037] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901037].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
374. [Wydarzenie [901037] — opcja 2 — opcja wyboru] 분홍 물방울을 다시 유리병으로 된 몸속에 집어 넣어준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901037].options[#1].message
   limit: do 120 znaków
   EN: Put the pink droplet back into its pink body.
   PL: Włożyć różową kroplę z powrotem do ciała ze szklanej butli.

## Wydarzenie interaktywne [901038]: 901038 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

375. [Wydarzenie [901038] — opis] "저는 무엇이든 닦아드립니다."\n\n"청소 작업은 즐겁습니다."\n\n"저는 남들과 다르지 않은게 좋습니다."\n\n"……."\n\n"사실 고민됩니다."\n\n"제 옆 모델이 자신은 남들과 달리 여러 부품을 가졌다며 좋아하더군요."\n\n"그래야만 특별해지는 걸까요?"\n\n"저는 이대로도 특별한가요?"
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I wipe everything."\n\n"Cleaning is enjoyable."\n\n"I like to be the same as others."\n\n"……."\n\n"I am frankly troubled."\n\n"The model next to mine boasted that it has multiple parts that others don't."\n\n"Is that what makes one special?"\n\n"Am I special the way I am?"
   PL: “Wycieram wszystko.”\n\n“Sprzątanie sprawia mi radość.”\n\n“Lubię nie różnić się od innych.”\n\n“…”\n\n“Prawdę mówiąc, mam dylemat.”\n\n“Model obok mnie chwalił się, że w odróżnieniu od innych ma wiele części.”\n\n“Czy dopiero wtedy jest się wyjątkowym?”\n\n“Czy ja jestem wyjątkowy taki, jaki jestem?”
376. [Wydarzenie [901038] — opcja 1 — opcja wyboru] 너는 특별하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].options[#0].message
   limit: do 120 znaków
   EN: You are special.
   PL: Jesteś wyjątkowy.
377. [Wydarzenie [901038] — opcja 1 — wariant 1 — rezultat wyboru] "아뇨. 전 특별하지 않습니다."\n\n답변이 무색하게, 그것은 단호한 대답을 내놓는다.\n\n"이대로, 원래 부여받은 대로, 특별하지 않게 살아갈래요."\n\n그리고 그것은 깜짝 놀랄 정도로 빠르게 회전하며 어둠 속으로 사라져갔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].options[#0].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No. I am not special."\n\nDisregarding the answer, it gives a stern reply.\n\n"I will keep living an ordinary life, the same as now, just as assigned to me."\n\nThen it disappeared into the dark, spinning at a surprising speed.
   PL: “Nie. Nie jestem wyjątkowy.”\n\nWbrew mojej odpowiedzi to coś odpowiada stanowczo.\n\n“Chcę żyć tak jak teraz, tak, jak mi przydzielono, bez niczego wyjątkowego.”\n\nPo czym, wirując zdumiewająco szybko, zniknęło w ciemności.
378. [Wydarzenie [901038] — opcja 2 — opcja wyboru] 너는 특별하지 않다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].options[#1].message
   limit: do 120 znaków
   EN: You are not special.
   PL: Nie jesteś wyjątkowy.
379. [Wydarzenie [901038] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].options[#1].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Wydarzenie [901038] — opcja 2 — wariant 1 — rezultat wyboru] "특별하지 않습니까, 않습니까, 않습니까?"\n\n기긱대며 그것이 대답을 하더니, 별안간 자신에게 달려있는 청소 부품들을 전부 떼어버리고 이리 저리 몸을 부딪히기 시작했다.\n\n스파크를 일으키며 다른 물건에 비비적 거리는 것이, 무언가를 다시 몸에 붙이려하는 것 같기도 했다.\n\n얼마간 시간이 흐르고서야, 그것은 멈춰 섰다.\n\n"저는 특별해지고 싶었나 봅니다."\n\n텅 빈 것 같은 목소리가 들렸는가 싶더니, 그것은 이미 사라지고 없었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901038].options[#1].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Am I not special, not special, not special?"\n\nAfter giving a lagged reply, it suddenly began tearing off all the cleaning gadgets from its body and crashing into walls.\n\nIt rubbed its body on other objects while sparks flew off as if it was trying to attach things to it.\n\nIt only stopped after a while.\n\n"Maybe I wanted to be special."\n\nIt had already disappeared when the empty voice seemed to reach the ears.
   PL: “Nie jestem wyjątkowy, nie jestem, nie jestem?”\n\nOdpowiedziawszy ze zgrzytem, nagle oderwało od siebie wszystkie części do sprzątania i zaczęło obijać się o wszystko dookoła.\n\nOcierając się o inne przedmioty i sypiąc iskrami, zdawało się próbować coś do siebie z powrotem przyczepić.\n\nDopiero po jakimś czasie się zatrzymało.\n\n“Chyba chciałem być wyjątkowy.”\n\nLedwie usłyszałem ten jakby pusty głos, a już go nie było.

## Wydarzenie interaktywne [901039]: 901039 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

381. [Wydarzenie [901039] — opis] 그 방은 천장이 너무도 높았다. 그러나 너비가 좁아 어떻게 보아도 좁은 공간이라는 기분 밖에 들지 않았다.\n\n그 안에는 노인 처럼 생긴 것이 의자에 앉아 있었다. 벽에 붙은 그림을 응시한 채, 그것은 꼼짝을 않고 그렇게 앉아 있다.\n\n그것의 뒤에서는 검고도 짙은, 그리고 끈적한 연기가 스멀스멀 흘러나온다.\n\n고독이라는 것을 형상화하면 아마도 저렇지 않을까.\n\n"젊은이가 이 방에는 무슨 일이지."\n\n그것은 그림에서 눈 하나 떼지 않고 말을 걸었다. 언제부터 눈치채고 있었던 걸까.\n\n"나의 이야기를 듣고 싶은 겐가?"
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The room's ceiling was too high. Yet it was so narrow that it felt like a tight space.\n\nSomething that looks like an old person sits on a chair, staring into a painting on the wall. It didn't so much as flinch.\n\nA dark, thick, and sticky smoke crawls out from behind it.\n\nPerhaps that's what loneliness might look like if it's visualized.\n\n"What's a young one like you doing in this room."\n\nIt spoke to us, its eyes still glued to the painting. How long has it been aware?\n\n"Are you interested in hearing my stories?"
   PL: Sufit tego pokoju był przeraźliwie wysoko. Ale pokój był tak wąski, że jakkolwiek by patrzeć, czułem się jak w ciasnej klitce.\n\nNa krześle siedziało coś, co przypominało starca. Wpatrzone w obraz na ścianie, siedzi tak bez najmniejszego ruchu.\n\nZza jego pleców sączy się czarny, gęsty i lepki dym.\n\nGdyby samotności nadać kształt, pewnie wyglądałaby właśnie tak.\n\n“Cóż młody człowiek robi w tym pokoju?”\n\nZagadnęło nas, nie odrywając oczu od obrazu. Od kiedy wiedziało, że tu jesteśmy?\n\n“Chcesz posłuchać mojej opowieści?”
382. [Wydarzenie [901039] — opcja 1 — opcja wyboru] 이야기를 듣겠다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#0].message
   limit: do 120 znaków
   EN: Say that you're willing to hear the stories.
   PL: Zgodzić się wysłuchać opowieści.
383. [Wydarzenie [901039] — opcja 1 — podpowiedź efektu] 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)
384. [Wydarzenie [901039] — opcja 1 — wariant 1 — rezultat wyboru] "내 이야기는 길고도 길어서 자네 같은 젊은이가 듣다간 나 같은 노인이 되겠지."\n\n"이 길고 긴 이야기는... 단지 내가 집에 가고 싶었지만 도착하지 못했다는 이야기로 끝날 뿐이거든."\n\n그것은 미련을 끊고 싶다는 듯, 긴 한숨과 함께 이렇게 말했다.\n\n"그림을 떼고 가져가게. 차라리 그러는 것이 나을테니."
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#0].result[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "My stories are so long, young ones like you might end up being as old as me while hearing one."\n\n"These long, long stories... They only end in one way: I wanted to go home, but couldn't make it."\n\nIt says with a long sigh, like it was wishing to let go of a longing.\n\n"Get this painting off the wall and take it with you. It'll be better off that way."
   PL: “Moja opowieść jest długa, bardzo długa. Taki młodzik jak ty zestarzałby się przy niej jak ja.”\n\n“A ta długa, długa opowieść… kończy się tylko tym, że chciałem wrócić do domu, ale nigdy nie dotarłem.”\n\nPowiedziało to z długim westchnieniem, jakby chciało wreszcie zerwać z tęsknotą.\n\n“Zdejmij obraz i weź go ze sobą. Tak będzie lepiej.”
385. [Wydarzenie [901039] — opcja 2 — opcja wyboru] 듣지않고 떠난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#1].message
   limit: do 120 znaków
   EN: Leave without listening.
   PL: Odejść bez słuchania.
386. [Wydarzenie [901039] — opcja 2 — wariant 1 — rezultat wyboru] "......."\n\n그것에게 대답하지 않고 그대로 나오며 공간의 문을 닫으려 했다.\n\n그 찰나, 닫혀가는 문틈 사이로 보였던 것은 흘러나온 고독과 같은 연기가 넘실거리고 터져나오는 모습이었다.\n\n나는 황급히 문을 닫았지만... 조금 새어나온  연기까지 막을 수는 없었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "......."\n\nWithout replying, we tried to walk out of the room and close the door.\n\nIn that instant, the desolate smoke could be seen surging and bursting through the narrowing gap.\n\nI quickly closed the door shut... but couldn't stop a cloud of smoke from leaking through.
   PL: “…”\n\nNie odpowiadając, wyszliśmy i spróbowaliśmy zamknąć drzwi.\n\nW tej samej chwili przez zwężającą się szparę zobaczyłem, jak dym, podobny do wylewającej się samotności, kłębi się i wybucha.\n\nZatrzasnąłem drzwi w pośpiechu… ale smużki, która zdążyła się wymknąć, nie zatrzymałem.

## Wydarzenie interaktywne [90103901]: 90103901 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

387. [Wydarzenie [90103901] — opis] 어떻게 할까?
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].desc
   limit: do 120 znaków
   EN: What will you do?
   PL: Co zrobić?
388. [Wydarzenie [90103901] — opcja 1 — opcja wyboru] 그림을 가져간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].options[#0].message
   limit: do 120 znaków
   EN: Take the painting.
   PL: Wziąć obraz.
389. [Wydarzenie [90103901] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Wydarzenie [90103901] — opcja 1 — wariant 1 — rezultat wyboru] 그림을 벽에서 떼어내자, 별안간 등 뒤가 묵지근해지는 느낌이 들었다.\n\n돌아보니, 진득한 연기가 아까보다 훨씬 많이 뿜어져 나오고 있었다.\n\n"내게는 그것이 유일한 집이었는데..."\n\n최대한 할 말을 삼키려는 듯한 그것의 모습은 차라리 절규에 가까웠다.\n\n다시 그림을 돌려놓으려고 하자...\n\n"아니! 그러지 말게... 가져가게. 나는 결심했으니."\n\n라는 외침이 들려왔다.\n\n"내가 자네의 집을 빼앗기 전에, 어서 가지고 달아나게. 어서."\n\n...그 말을 따라 서둘러 그림을 들고 빠져나왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].options[#0].result[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When we removed the painting from the wall, a creeping feeling weighed on our backs.\n\nWe turned around to find that much more of the sticky smoke was gushing out than before.\n\n"It was my only home..."\n\nThe way it tried its utmost to hold its tongue, its murmur almost felt like a wail.\n\nWhen we tried to put the painting back...\n\n"No! Don't do that... Just take it. I've made up my mind."\n\nIt shouted.\n\n"Take it and leave, before I take your home. Now."\n\n...We followed its plea and left the place in a hurry.
   PL: Gdy zdjęliśmy obraz ze ściany, nagle poczułem na plecach przytłaczający ciężar.\n\nOdwróciłem się: lepkiego dymu buchało o wiele więcej niż przedtem.\n\n“To był mój jedyny dom…”\n\nTo, jak usiłowało przełknąć wszystko, co cisnęło mu się na usta, bliższe było rozpaczliwemu krzykowi.\n\nGdy chcieliśmy odwiesić obraz…\n\n“Nie! Nie rób tego… Weź go. Postanowiłem.”\n\nrozległ się okrzyk.\n\n“Zanim odbiorę ci twój dom, bierz go i uciekaj. Prędko.”\n\n…Posłuchaliśmy i czym prędzej wynieśliśmy się z obrazem.
391. [Wydarzenie [90103901] — opcja 2 — opcja wyboru] 그림을 내버려둔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].options[#1].message
   limit: do 120 znaków
   EN: Leave the painting be.
   PL: Zostawić obraz.
392. [Wydarzenie [90103901] — opcja 2 — wariant 1 — rezultat wyboru] [흑흑 왜 이걸 두는 거야. 하지만 고마우니 이거라도 가져가게. 그런데 너무 괴로워]\n\n그것이 그림을 바라보는 것은 단순한 감상의 분위기가 아니였다.\n\n응시를 넘어서는 집착, 어떤 의미에서는 애착과도 닮아 있었다.\n\n그림을 가져가는 것은 그만두기로 했다.\n\n"어째서... 이걸 두는 게지..."\n\n그것의 목소리는 떨리고 있었지만, 사뭇 안도의 분위기가 느껴지기도 했다.\n\n"그래... 이것은 돌아가지 못하는 나의 집이지. 바라보고 있기만 해도 슬프지만... 바라보기라도 해야만 안도가 되는."\n\n"그림을 놔두어준 것은 괴롭지만... 고맙네. 대신 여비로 이것이라도 가져게나."\n\n그것은 밝게 빛나는 무언가를 쥐어주더니, 다시 그림을 쳐다보기 시작했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90103901].options[#1].result[#0]
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It wasn't looking at the painting purely to admire it.\n\nIt transcended gaze and became an obsession, or attachment in a way.\n\nWe decided against taking the picture.\n\n"Why... Why do you leave it..."\n\nAlthough its voice was shaky, there was a hint of relief in it.\n\n"Yes... This is my home I can't return to. It saddens me just to look... but if I can't do even that, my mind wouldn't be at ease."\n\n"While it pains me that you chose to leave the painting be... I must thank you. Take this instead to help with your travels."\n\nIt handed us a glowing thing, and went back to staring at the painting.
   PL: [Chlip, chlip, czemu go zostawiasz. Ale dziękuję, weź chociaż to. Tylko że tak bardzo boli]\n\nTo nie było zwykłe podziwianie obrazu.\n\nTo coś więcej niż wpatrywanie się: obsesja, a w pewnym sensie także przywiązanie.\n\nPostanowiliśmy nie brać obrazu.\n\n“Czemu… czemu go zostawiasz…”\n\nGłos mu drżał, ale dało się w nim wyczuć ulgę.\n\n“Tak… To mój dom, do którego nie mogę wrócić. Smutno mi, nawet gdy tylko na niego patrzę… ale tylko patrzenie przynosi mi ulgę.”\n\n“Boli mnie, że go zostawiłeś… ale dziękuję. Weź chociaż to, na drogę.”\n\nWcisnęło mi w dłoń coś jasno świecącego i znów zapatrzyło się w obraz.

## Wydarzenie interaktywne [901040]: 901040 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

393. [Wydarzenie [901040] — opis] 어둠속에서 푸른 별들이 넘실거린다.\n\n다가가서 자세히 바라보니, 그것은 별이 아니었다.\n\n파란 구슬을 여러 팔로 쥐고 흔드는 한 사람이 있을 뿐이다.\n\n"이건 별이야."\n\n그러나 그것은 구슬이 아니라 별이라 말한다.\n\n마치 내 마음을 들여다 보기라도 했다는 듯.
   źródło: ActionEvents_Mirror.json :: dataList[id=901040].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stars glow blue in the dark.\n\nLooking at them up close, those weren't actually stars.\n\nIt was a person waving their arms with blue marbles in their hands.\n\n"These are stars."\n\nThe person claims what they're holding are stars.\n\nAs if they read my mind and knew what I was thinking.
   PL: W ciemności falują niebieskie gwiazdy.\n\nGdy podszedłem i przyjrzałem się z bliska, okazało się, że to wcale nie gwiazdy.\n\nTo tylko ktoś, kto wieloma rękami ściska i potrząsa niebieskimi kulkami.\n\n“To są gwiazdy.”\n\nA jednak twierdzi, że to nie kulki, tylko gwiazdy.\n\nJakby zajrzał mi w myśli.
394. [Wydarzenie [901040] — opcja 1 — opcja wyboru] 구슬이라고 말한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901040].options[#0].message
   limit: do 120 znaków
   EN: Tell them those are marbles.
   PL: Powiedzieć, że to kulki.
395. [Wydarzenie [901040] — opcja 2 — opcja wyboru] 별이 맞다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901040].options[#1].message
   limit: do 120 znaków
   EN: Agree that they are stars.
   PL: Przyznać, że to gwiazdy.
396. [Wydarzenie [901040] — opcja 2 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901040].options[#1].messageDesc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [901041]: 901041 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

397. [Wydarzenie [901041] — opis] 지네와 같은 그것의 몸에는 썩어 문드러진 천이 둘러져 있다.\n\n시체를 염했다가 풀기라도 했는지, 그 천에서는 시체 썩는 냄새가 연신 풍겨나온다.\n\n그것의 온 몸에는 정체를 알 수 없는 책자가 매달려 있기도 하다.\n\n자세히 보면, 그것은 기도서이다.\n\n무엇을 믿고, 무엇을 기도하는 걸까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The centipede-like thing donned a rotten sheet of cloth.\n\nThe cloth reeks of rotting bodies, like it was used to dress a corpse.\n\nThere are strange booklets hanging all over its body.\n\nLooking closely, those are prayer books.\n\nWhat does it believe in, and what does it pray for?
   PL: Jego ciało, podobne do stonogi, owija przegniła tkanina.\n\nJakby ktoś zawinął w nią zwłoki, a potem rozwinął: bije od niej nieustannie odór gnijącego trupa.\n\nNa całym jego cielsku wiszą jakieś niezidentyfikowane książeczki.\n\nPrzyjrzawszy się, rozpoznałem modlitewniki.\n\nW co wierzy i o co się modli?
398. [Wydarzenie [901041] — opcja 1 — opcja wyboru] 무엇을 믿는지 물어본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].options[#0].message
   limit: do 120 znaków
   EN: Ask what it believes in.
   PL: Zapytać, w co wierzy.
399. [Wydarzenie [901041] — opcja 1 — wariant 1 — rezultat wyboru] 무엇을 믿느냐는 말을 듣자, 그것은 갑작스레 고개를 떨군다.\n\n땅을 가리키려고 하는 것일까 생각하는 찰나, 이윽고 몸을 부들거리더니 무수한 다리를 일제히 떨어댄다.\n\n"저건... 화가 난 것 같소만."순간, 그것은 지면을 박차고 나를 향해 달려들었다.\n\n믿음은 그저 믿음으로서 작용할 뿐.\n\n그 실체를 묻는 것... 의문을 품는 것은 안되는 일이었던 것일지도 모른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].options[#0].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When asked what it believes in, it droops its head down.\n\nJust as I wondered if it was pointing at the ground, it then begins to tremble and shake its numerous legs.\n\n"That... appears upset."\n\nSuddenly, it kicked off the ground and rushed at me.\n\nFaith simply works as a secure belief.\n\nQuestioning its substance... may not have been something we should have done.
   PL: Na pytanie, w co wierzy, nagle zwiesiło łeb.\n\nGdy pomyślałem, że może chce wskazać ziemię, zadygotało i wszystkie jego niezliczone nogi zaczęły naraz drżeć.\n\n“Ono… zda się rozgniewane.” W tej samej chwili odbiło się od ziemi i rzuciło się na mnie.\n\nWiara działa po prostu jako wiara.\n\nPytać, czym jest naprawdę… wątpić… tego chyba nie wolno było robić.
400. [Wydarzenie [901041] — opcja 2 — opcja wyboru] 몸에 있는 기도서 중 하나를 떼어온다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].options[#1].message
   limit: do 120 znaków
   EN: Take one of the prayer books from its body.
   PL: Oderwać z jego ciała jeden modlitewnik.
401. [Wydarzenie [901041] — opcja 2 — podpowiedź efektu] 분노 · 탐식 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Gluttony Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

## Wydarzenie interaktywne [901042]: 901042 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

402. [Wydarzenie [901042] — opis] 그것은 뱀, 벌레, 혹은 이루어진 평화의 형상화일 것이다.\n\n자세하게 들여다보면 철조망과, 그곳에 얽힌 수많은 시체 더미들이 움직인다는 것을 알 수 있다.\n\n고통스러워 보이는 모습으로 잔뜩 얽힌 그 살덩이들은, 언젠가의 전쟁에서 스러져간 무장한 자들의 시체일 것이다.\n\n이제는 그것이 하나의 생명체와 같은 모습으로, 연기전쟁이 일어났을 곳을 누비고 있다.\n\n윤형철조망은 너와 나를 구분하는 선이자 격리판이었다.\n\n하지만 이제는 이 녹슬고 피를 머금은 철조망이, 너와 나를 하나로 묶고 쥐어짜 서로 눈과 살을 맞대게 만든다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901042].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That must be snakes, bugs, or the symbolization of fulfilled peace.\n\nLooking closely, the fence of wire and the countless corpses caught up in it can be seen moving.\n\nThose sacks of flesh entangled in painful ways must be the remains of those who perished in a war fought in the past.\n\nNow, it moves like a living thing, wandering where the Smoke War may have taken place.\n\nThe concertina wire was a line crossed between you and me, and a separator.\n\nHowever, this rusted, bloodstained wire now binds us together and squeezes us so our flesh and eyes meet.
   PL: To musi być wcielenie węża, robaka albo osiągniętego pokoju.\n\nGdy się przyjrzeć, widać, że drut kolczasty i splątane z nim niezliczone stosy trupów się poruszają.\n\nTe kłęby mięsa, splecione w boleśnie wyglądający węzeł, to pewnie zwłoki uzbrojonych, którzy padli w jakiejś dawnej wojnie.\n\nTeraz, niczym jedna żywa istota, przemierzają miejsce, gdzie musiała się toczyć Wojna Dymna.\n\nZwoje drutu kolczastego były linią i przegrodą, która oddzielała ciebie ode mnie.\n\nTeraz jednak ten zardzewiały, nasiąknięty krwią drut wiąże nas w jedno i ściska, aż stykamy się oczami i ciałem.
403. [Wydarzenie [901042] — opcja 1 — opcja wyboru] 몰래 다가가 철조망 일부를 떼어낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901042].options[#0].message
   limit: do 120 znaków
   EN: Sneak up and remove a part of the wire.
   PL: Podkraść się i oderwać kawałek drutu.
404. [Wydarzenie [901042] — opcja 1 — podpowiedź efektu] 분노 · 오만 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901042].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Pride Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
405. [Wydarzenie [901042] — opcja 2 — opcja wyboru] 손 끝을 살짝 베어 나의 피 또한 철조망 위에 흘린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901042].options[#1].message
   limit: do 120 znaków
   EN: Cut the tip of a finger to drop my blood on the wire.
   PL: Lekko naciąć opuszkę palca i pozwolić, by moja krew też spłynęła na drut.

## Wydarzenie interaktywne [901043]: 901043 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

406. [Wydarzenie [901043] — opis] 탕- 탕- 탕-\n\n플라스틱과 같은 무언가가 부딪히고, 그에 맞추어 액체가 출렁이는 소리가 들려온다.\n\n그것은 어느 회사의 직원이었던 것만 같다.\n\n낡았지만 정갈해 보이는 복장과 사원증이 그를 반증하고 있다.\n\n사원증은 알아보기 힘들정도로 낡았고 오염되었다.\n\n엔케팔린이 가득찬 박스를 머리에 뒤집어쓴 채, 하염없이 격리실로 보이는 곳의 문을 머리로 박고 있다.\n\n그의 목에는 고무 오링이 걸려있다. 엔케팔린이 흘러 나오는 것을 방지하는 것일까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Tang- Tang- Tang-\n\nThe sound of plastic crashing is accompanied by the sloshing of a liquid.\n\nIt looks like something that used to be an employee of a company.\n\nIts identity is evidenced by the now-worn formal outfit and the employee card.\n\nThe card is almost too battered and contaminated to recognize.\n\nWearing a box filled with Enkephalin on their head, the employee rams it into what looks like the door to a containment unit.\n\nA rubber O-ring is worn around their neck. Could it be there to prevent Enkephalin from spilling?
   PL: Łup- łup- łup-\n\nSłychać, jak uderza coś jakby plastikowego, a do wtóru chlupocze ciecz.\n\nTo coś było chyba kiedyś pracownikiem jakiejś firmy.\n\nŚwiadczą o tym znoszony, choć schludny strój i identyfikator.\n\nIdentyfikator jest tak zniszczony i zabrudzony, że trudno cokolwiek odczytać.\n\nZ nasadzonym na głowę pudłem pełnym Enkefaliny bez końca tłucze głową w drzwi czegoś, co wygląda na izolatkę.\n\nNa szyi ma gumowy o-ring. Może ma zapobiegać wyciekaniu Enkefaliny?
407. [Wydarzenie [901043] — opcja 1 — opcja wyboru] 끊는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].options[#0].message
   limit: do 120 znaków
   EN: Cut the ring.
   PL: Przeciąć.
408. [Wydarzenie [901043] — opcja 1 — podpowiedź efektu] 우울 · 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom & Envy Advantage check to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Zazdrość): otrzymujesz E.G.O Gift (Ładunek)
409. [Wydarzenie [901043] — opcja 2 — opcja wyboru] 끊지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].options[#1].message
   limit: do 120 znaków
   EN: Don't cut the ring.
   PL: Nie przecinać.
410. [Wydarzenie [901043] — opcja 2 — wariant 1 — rezultat wyboru] 탕-탕-탕- 계속해서 머리를 문에 부딪히는 소리와 액체가 출렁이는 소리가 들린다.\n\n그것을 그저 빤히 들여다보고 듣는다.\n\n자세히 들어보니 그 소리는 리듬이 있었다. 어쩌면 그 리듬안에 환희가 있었을지도.
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].options[#1].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Tang- Tang- Tang- The ramming at the door and the sloshing continue.\n\nI keep watching and listening.\n\nA more attentive hearing reveals that the sounds have a rhythm. Perhaps there is delight to be found in it.
   PL: Łup-łup-łup- Wciąż słychać uderzenia głową w drzwi i chlupot cieczy.\n\nPo prostu się w to wpatruję i wsłuchuję.\n\nGdy się wsłuchać, w tych dźwiękach jest rytm. Może w tym rytmie kryła się radość.

## Wydarzenie interaktywne [901047]: 901047 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

411. [Wydarzenie [901047] — opis] 여기는 어둡고 안개가 낀 초록빛 덩굴 숲이다.\n\n썩은 것 같지만 아직 움직이는 사과 하나가 급하게 내 앞으로 다가온다.\n\n"제발 저를 숨겨주실 수 있나요."\n\n"저는 그냥 작고 불쌍한... 저주받고 버려진 사과일 뿐이예요."\n\n내가 무어라 대답할 새도 없이, 사과는 내 다리 뒤에 작은 몸을 숨겼다.\n\n"......."\n\n멀리 덩굴 숲의 안개 안에서 말발굽 소리가 들려온다.\n\n그것은 거대한 덩굴로 이루어진 말.\n\n그리고 그 위에 타고 있는 장미 머리를 한 어떤 것이었다.\n\n숨을 거칠게 몰아쉬며 나의 앞에 서는 덩굴말은, 숨을 내쉴 때 마다 짙은 풀냄새를 풍긴다.\n\n"내가 누군가를 사냥하고 있다. 급히 처리해야할 것이지."\n\n"주제도 모르고 공주가 되어버릴 사과, 바로 그것을 찾고 있다."\n\n"그것이 이리 지났을 것이다. 어디로 갔는지 아는가?"
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is a dark forest, full of fog and vine.\n\nAn apple, rotten but still moving, runs to me in a hurry.\n\n"Please help me, I need to hide."\n\n"I'm just a poor, tiny apple... Cursed and thrown away."\n\nBefore I could answer, the apple hid its small body behind my leg.\n\n"......."\n\nAmidst the fog of the viney forest, the clop of a horse is heard.\n\nIt's a giant horse made of vines.\n\nMounted on it was a being with the head of a rose.\n\nThe vine horse stands before me and lets out heavy breaths that reek of green grass.\n\n"I am on the hunt for someone. It needs to be taken care of urgently."\n\n"What I am looking for is an apple that will become a princess, not knowing its rightful place."\n\n"It must have passed this way. Do you know what direction it has taken?"
   PL: To ciemny, zamglony las zielonych pnączy.\n\nJabłko, z pozoru zgniłe, ale wciąż żwawe, w pośpiechu podbiega do mnie.\n\n“Proszę, czy może mnie pan ukryć?”\n\n“Jestem tylko małym, biednym… przeklętym i porzuconym jabłkiem.”\n\nNim zdążyłem cokolwiek odpowiedzieć, jabłko schowało drobne ciałko za moją nogą.\n\n“…”\n\nZ mgły w pnączowym lesie dobiega tętent kopyt.\n\nTo koń z ogromnych pnączy.\n\nA na nim siedzi coś z różą zamiast głowy.\n\nPnączowy koń staje przede mną, ciężko dysząc, i przy każdym wydechu bucha gęstym zapachem trawy.\n\n“Poluję na kogoś. Na coś, czym trzeba się pilnie zająć.”\n\n“Szukam jabłka, które, nie znając swego miejsca, zostanie księżniczką.”\n\n“Musiało tędy przechodzić. Wiesz, dokąd poszło?”
412. [Wydarzenie [901047] — opcja 1 — opcja wyboru] 사실대로 말한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#0].message
   limit: do 120 znaków
   EN: Tell the truth.
   PL: Powiedzieć prawdę.
413. [Wydarzenie [901047] — opcja 1 — podpowiedź efektu] 분노 · 질투 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#0].messageDesc
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Wydarzenie [901047] — opcja 2 — opcja wyboru] 모른다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#1].message
   limit: do 120 znaków
   EN: Say that you don't know.
   PL: Odpowiedzieć, że nie wiem.
415. [Wydarzenie [901047] — opcja 2 — podpowiedź efektu] 전투 승리 시, 파열 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#1].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Rupture E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Rozerwanie)
416. [Wydarzenie [901047] — opcja 2 — wariant 1 — rezultat wyboru] "모르는 건가? 그렇게 정해진 이야기라면, 그대로 따라가야만 하겠지."\n\n"하지만… 그 다리 뒤에 숨은 것에 대한 설명이 필요하겠군."\n\n다리 뒤에서 떨고 있던 사과를 본 것인지, 그것은 위협적으로 물어왔다.\n\n수감자들과 상의한 뒤, 거짓말을 해보기로 했다.\n\n"…사과가 아니라 석류라고? 그대는 그걸 거짓말이라고 하는 건가?"\n\n"더 말할 이유가 없군. 비키지 않으면 그대들도 무사하지 못할 것이다!"\n\n그것은 격렬하게 올가미를 휘두르며 수감자들에게 달려들었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#1].result[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You do not know? I see. If that is the determined trajectory of this tale, then it must be followed."\n\n"Yet... how would you explain that thing hiding behind your leg?"\n\nThe entity asks us with an air of hostility. It must've noticed the apple trembling behind my leg.\n\nAfter a quick deliberation with the Sinners, I decided to try lying to the entity.\n\n"... You say that it is a pomegranate, not an apple? Do you take me for a witless imbecile? "\n\n"Enough talk. Make way, or suffer my wrath!"\n\nThe entity charges at us, the lasso swinging wildly above its head.
   PL: “Nie wiesz? Skoro tak postanowiła opowieść, trzeba za nią podążać.”\n\n“Ale… przydałoby się wyjaśnienie, co się chowa za twoją nogą.”\n\nNajwyraźniej dostrzegło drżące za moją nogą jabłko, bo zapytało groźnie.\n\nPo naradzie z Grzesznikami postanowiłem spróbować kłamstwa.\n\n“…To nie jabłko, tylko granat? I ty to nazywasz kłamstwem?”\n\n“Nie ma o czym mówić. Jeśli nie zejdziecie mi z drogi, i wy nie wyjdziecie z tego cało!”\n\nZawzięcie wywijając lassem, rzuciło się na Grzeszników.
417. [Wydarzenie [901047] — opcja 3 — opcja wyboru] 전혀 다른 방향을 알려준다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#2].message
   limit: do 120 znaków
   EN: Point it in the wrong direction.
   PL: Wskazać zupełnie inny kierunek.
418. [Wydarzenie [901047] — opcja 3 — podpowiedź efektu] 오만 · 질투 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#2].messageDesc
   limit: do 120 znaków
   EN: Pride & Envy Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

## Wydarzenie interaktywne [901049]: 901049 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

419. [Wydarzenie [901049] — opis] 도마뱀 같이 생긴, 그러나 서늘한 기계의 피부를 가진 거대한 것이 서 있다.\n\n마치 사람의 손과 같이 생긴 길쭉한 꼬리는 이리저리 휘어지더니, 어느 순간 꼿꼿한 형태로 나를 손가락질 한다.\n\n"내가 섬기는 분은 하늘의 지시관이다."\n\n"지시를 따르는 것은 지시관을 섬기는 자의 책무이다."\n\n"너는 무엇을 지시하는가."
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A giant lizard-like thing with the cold skin of a machine stands before us.\n\nIts long tail, shaped like the human hand, bends in all directions before straightening to point at me.\n\n"The heavenly commander is who I serve."\n\n"It is the duty of the commander's servant to follow commands."\n\n"Tell me what you command."
   PL: Stoi tu coś ogromnego, podobnego do jaszczurki, ale o chłodnej, mechanicznej skórze.\n\nDługi ogon, podobny do ludzkiej dłoni, wygina się na wszystkie strony, aż w pewnej chwili sztywnieje i wskazuje na mnie palcem.\n\n“Ten, któremu służę, to Niebiański Dowódca.”\n\n“Wypełniać rozkazy to powinność tych, którzy służą Dowódcy.”\n\n“Co rozkazujesz?”
420. [Wydarzenie [901049] — opcja 1 — opcja wyboru] 나는 죽음을 지시한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].options[#0].message
   limit: do 120 znaków
   EN: I command death.
   PL: Rozkazuję śmierć.
421. [Wydarzenie [901049] — opcja 2 — opcja wyboru] 나는 삶을 지시한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].options[#1].message
   limit: do 120 znaków
   EN: I command life.
   PL: Rozkazuję życie.
422. [Wydarzenie [901049] — opcja 3 — opcja wyboru] 그 무엇도 지시하지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].options[#2].message
   limit: do 120 znaków
   EN: Don't command anything.
   PL: Nie rozkazywać niczego.
423. [Wydarzenie [901049] — opcja 3 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gloom & Pride Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

## Wydarzenie interaktywne [901051]: 901051 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

424. [Wydarzenie [901051] — opis] 달그락-\n\n달그락-\n\n구멍뚫린 돌로 만들어진 산. 흰 안개가 자욱하다.\n\n어딘가에서 돌들이 부딪히는 소리가 들린다.\n\n팔다리가 길쭉하고 돌과 같은 살갗을 가진 것이 탑을 쌓고 있다.\n\n저것은 소원을 빌고자 하는 돌탑일까.\n\n아니면 누군가를 산 채로 묻고 있는 무덤일까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901051].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clackle-\n\nClackle-\n\nA mountain made out of holed rocks. It's shrouded with white fog.\n\nRocks can be heard clashing with each other.\n\nThere's a being with long limbs and stone-like skin piling up a tower.\n\nCould it be a stone tower being made for a wish?\n\nOr is it a cairn that is burying someone alive?
   PL: Stuk-\n\nStuk-\n\nGóra z dziurawych kamieni. Wszystko spowija gęsta, biała mgła.\n\nGdzieś słychać stukot kamieni uderzających o siebie.\n\nCoś o długich kończynach i kamiennej skórze układa wieżę.\n\nCzy to kamienny kopczyk, przy którym wypowiada się życzenia?\n\nA może grób, w którym ktoś jest grzebany żywcem?
425. [Wydarzenie [901051] — opcja 1 — opcja wyboru] 돌탑위에 돌을 하나 올린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901051].options[#0].message
   limit: do 120 znaków
   EN: Place a stone over the tower.
   PL: Położyć kamień na kopczyku.
426. [Wydarzenie [901051] — opcja 1 — podpowiedź efektu] 나태 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901051].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)
427. [Wydarzenie [901051] — opcja 2 — opcja wyboru] 돌무덤을 무너트린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901051].options[#1].message
   limit: do 120 znaków
   EN: Bring down the cairn.
   PL: Zburzyć kamienny grób.

## Wydarzenie interaktywne [901056]: 901056 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

428. [Wydarzenie [901056] — opis] 축축하고 미끈거리는 이곳은 에메랄드 숲이다.\n\n점성이 강해보이는 녹색비가 끈적하게 내리고 있다.\n\n마침 앞에는 큰 풀줄기를 우산 삼아 쓰고 있는 누군가 보인다.\n\n'이런, 이 비는 안 맞는게 좋을 텐데요'\n\n'자자 다들 여기 이 우산 안으로 들어오세요'\n\n'이 비를 다 맞았다가는 머리부터 녹아내려 버릴지도 모른답니다'
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Damp and slippery, this is the emerald forest.\n\nA green rain was pouring down, seeming quite sticky.\n\nYou see someone next to you holding a large piece of grass like an umbrella.\n\n'Oh dear, I'd advise against being hit by this rain.'\n\n'Come on, get under this umbrella, all of you.'\n\n'If you stand in the rain, you might melt down head first.'
   PL: To wilgotne, śliskie miejsce to szmaragdowy las.\n\nPada zielony deszcz, gęsty i kleisty.\n\nNagle widzę przed sobą kogoś, kto trzyma nad sobą wielką łodygę trawy jak parasol.\n\n“Ojej, lepiej nie moknąć w tym deszczu.”\n\n“No już, wszyscy pod ten parasol.”\n\n“Jak się zmoknie w tym deszczu, można się roztopić, zaczynając od głowy.”
429. [Wydarzenie [901056] — opcja 1 — opcja wyboru] 우산 안으로 들어가 비가 그칠때까지 기다린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#0].message
   limit: do 120 znaków
   EN: Go under the umbrella and wait until the rain stops.
   PL: Schronić się pod parasolem i przeczekać deszcz.
430. [Wydarzenie [901056] — opcja 1 — podpowiedź efektu] 전투 승리 시, 호흡 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#0].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Poise E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Oddech)
431. [Wydarzenie [901056] — opcja 1 — wariant 1 — rezultat wyboru] '어때요, 비를 맞지 않으니 너무나 아늑하죠?'\n\n'이 빌어먹을 비만 내리면 먹을게 없어지지 뭡니까'\n\n'여러분만큼은 맛이 유지될 수 있어서 다행이에요'\n\n'저 비를 맞으면 녹는게 아니냐구요? 하하하 그럴리가요, 저 비는 오히려 당신들을 치료해주겠죠'\n\n'그러면 왜 녹아버린다고 말했냐고요?'\n\n'그야 당신들이 이 비를 다 맞아버렸다면... 매끈해진 당신의 겉 피부들을 제 손으로 녹여내 한땀 한땀 벗겨내야 할 테니까요.' \n\n'그런데 이제는 감사히도… 수고를 덜었군요'\n\n이보다 기쁜 일은 없다는 듯 활짝 웃으면서 그것이 말을 마쳤다.\n\n비는 조금씩 그쳐가고 있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#0].result[#0]
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'What do you say, it's so cozy under this umbrella, isn't it?'\n\n'This damn rain robs me of all my food every time.'\n\n'I'm glad you could be kept savory at least.'\n\n'Oh, you're concerned that the rain melts things? Hahaha, of course not. The rain would heal you, rather.'\n\n'Then why did I say that it does, you ask?'\n\n'I mean, if you were exposed to that rain... I'd have to go through the extra trouble of peeling off the silky smooth integument with my own hands.' \n\n'But thankfully... This spares me the bother.'\n\nIt finished talking, making a wide smile for its happiest occasion.\n\nThe rain was letting up.
   PL: “I jak, przytulnie, kiedy nie pada na głowę, prawda?”\n\n“Jak tylko spadnie ten przeklęty deszcz, nie ma co jeść.”\n\n“Dobrze, że chociaż wy nie straciliście smaku.”\n\n“Że w tym deszczu się topi? Ha, ha, ha, skądże. Ten deszcz by was raczej uleczył.”\n\n“To czemu było to gadanie o roztapianiu?”\n\n“Ano, gdybyście przemokli… trzeba by własnymi rękami roztapiać i ścieg po ściegu zdzierać waszą wygładzoną skórę.”\n\n“Ale teraz, na szczęście… mam mniej roboty.”\n\nTo coś skończyło mówić, uśmiechając się szeroko, jakby nie było nic radośniejszego.\n\nDeszcz powoli ustawał.
432. [Wydarzenie [901056] — opcja 2 — opcja wyboru] 비를 맞으며 이 곳을 벗어난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#1].message
   limit: do 120 znaków
   EN: Weather the rain and leave the place.
   PL: Wyjść stąd w deszczu.
433. [Wydarzenie [901056] — opcja 2 — podpowiedź efektu] 탐식 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)

## Wydarzenie interaktywne [901057]: 901057 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

434. [Wydarzenie [901057] — opis] 아무것도 없이 텅 비어 있는 시멘트 방이다.\n\n하지만 무언가 있는 것만 같이 오싹한 기분을 떨칠 수가 없다.\n\n다른 수감자들은 이 말에 동의하지 않는 듯 코웃음을 친다.\n\n방에는 스위치 하나가 놓여져 있다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's an empty room of cement.\n\nYet I can shake off the creeping feeling that something might be here.\n\nOther Sinners scoff at me in disagreement.\n\nThere's a switch in the room.
   PL: To zupełnie pusty pokój z betonu.\n\nNie mogę jednak pozbyć się ciarek, jakby coś tu było.\n\nPozostali Grzesznicy prychają, najwyraźniej się ze mną nie zgadzając.\n\nW pokoju jest tylko jeden przełącznik.
435. [Wydarzenie [901057] — opcja 1 — opcja wyboru] 스위치를 누른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#0].message
   limit: do 120 znaków
   EN: Hit the switch.
   PL: Nacisnąć przełącznik.
436. [Wydarzenie [901057] — opcja 1 — podpowiedź efektu] 다음 선택지의 선택에 따라 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Charge E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Ładunek)
437. [Wydarzenie [901057] — opcja 1 — wariant 1 — rezultat wyboru] 스위치를 누르자 방안에 불이 꺼졌다.\n\n아무것도 보이지 않는 어둠 속에 무언가 지글거리는 형상이 나타났다.\n\n이것은 빛과 반대로 움직이기에 빛이 없어야 보인다.\n\n그렇다고 그것에게 빛이 보이는 것 또한 아니다.\n\n마음 속에 투영되고 있는 것이었다.\n\n빛의 스펙트럼으로는 이것을 담을 수 없고 담으려 해서도 안 된다는 것을 알게 된다.\n\n이것은 다른 차원에 있으며, 그렇기에 다른 차원을 통해서야만 느낄 수 있고 볼 수 있는 것이기에.
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#0].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon hitting the switch, the room's light went out.\n\nIn the complete darkness, a sizzling figure appeared.\n\nThis can only be seen in the absence of light as it moves in opposition to light.\n\nBut that doesn't mean it can see light, either.\n\nIt was being projected onto the mind.\n\nI realize that it cannot and should not be contained in spectrums of light.\n\nThis resides in a different dimension, so it can only be felt and seen through it.
   PL: Gdy nacisnąłem przełącznik, w pokoju zgasło światło.\n\nW ciemności, w której nic nie widać, pojawił się skwierczący kształt.\n\nPorusza się przeciwnie do światła, więc widać go tylko wtedy, gdy światła brak.\n\nCo nie znaczy, że on sam widzi światło.\n\nRzutował się wprost w umysł.\n\nRozumiem, że widmo światła nie może go pomieścić - i nie powinno nawet próbować.\n\nIstnieje bowiem w innym wymiarze, więc poczuć go i zobaczyć można tylko przez inny wymiar.
438. [Wydarzenie [901057] — opcja 2 — opcja wyboru] 누르지 않고 방을 나간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#1].message
   limit: do 120 znaków
   EN: Leave without pressing the switch.
   PL: Wyjść, nie naciskając.
439. [Wydarzenie [901057] — opcja 2 — wariant 1 — rezultat wyboru] 인기척을 무시한 채로 방을 벗어나기로 했다.\n\n거봐, 아무것도 없잖아! 누군가가 타박을 뱉었지만 반박할 말이 떠오르지 않아 가만히 있기로 했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We decided to leave the room, ignoring the presence.\n\n"See, I told you there's nothing!"\n\nSomeone told me off, and I couldn't come up with a rebuttal, so I decided to stay quiet.
   PL: Postanowiłem wyjść, ignorując czyjąś obecność.\n\nNo i widzisz, nic tu nie ma! - burknął ktoś z wyrzutem, a ja, nie znajdując odpowiedzi, wolałem milczeć.

## Wydarzenie interaktywne [90105701]: 90105701 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

440. [Wydarzenie [90105701] — opis] 어떻게 할까?
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Wydarzenie [90105701] — opcja 1 — opcja wyboru] 손을 뻗어 만져본다
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#0].message
   limit: do 120 znaków
   EN: Reach out to touch it.
   PL: Wyciągnąć rękę i dotknąć
442. [Wydarzenie [90105701] — opcja 1 — wariant 1 — rezultat wyboru] 이것에 들어간, 혹은 내어진 수감자의 손은 녹아내리면서도 녹아내리지 않는다.\n\n지금의 손은 없어졌고 다른 차원의 손으로 대체되었을 뿐이니.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#0].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sinner's hand that reached out—or was offered, perhaps—melts without melting down.\n\nThe hand they had was lost, but a hand from the other dimension has promptly replaced it.
   PL: Dłoń Grzesznika, która w to weszła - albo została temu oddana - topi się, a jednak się nie roztapia.\n\nTamta dłoń po prostu zniknęła, a zastąpiła ją dłoń z innego wymiaru.
443. [Wydarzenie [90105701] — opcja 2 — opcja wyboru] 이대로 방을 나간다
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#1].message
   limit: do 120 znaków
   EN: Leave the room.
   PL: Wyjść z pokoju
444. [Wydarzenie [90105701] — opcja 2 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)
445. [Wydarzenie [90105701] — opcja 2 — wariant 1 — rezultat wyboru] 아무일도 일어나지 않았지만 목에 무언가가 걸려있었다.\n\n야간 투시경이다.\n\n이거라면, 앞으로 칠흑 같은 어둠을 만나더라도 조금은 괜찮아질 것이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#1].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Although nothing else happened as we left, I found something on my neck.\n\nNight vision goggles.\n\nThese should be handy in case we walk into pitch-black environments.
   PL: Nic się nie stało, ale na szyi coś mi zawisło.\n\nGogle noktowizyjne.\n\nZ nimi nawet w kompletnych ciemnościach będzie nam choć trochę łatwiej.

## Wydarzenie interaktywne [901059]: 901059 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

446. [Wydarzenie [901059] — opis] 한적하고 평화로워 보이는 숲 한가운데 여린 나뭇가지 하나가 놓여져있다.\n\n그 위에는 초록색의 빛을 내고 있는 작은 요정이 앉아있다.\n\n요정은 아무 말도 하지 않고 있지만, 여기로 와서 쉬고 가라는 듯한 손짓을 하고 있다.\n\n요정은 웃고 있는 것 같기도 했고, 춤을 추는 것 같기도 하다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the middle of a quiet and peaceful forest, a delicate tree branch is placed.\n\nA small fairy with a green glow sits atop it.\n\nSaying no words, the fairy waves at us, inviting us to come over and take a break.\n\nIt looked like it was smiling, and it might have been dancing.
   PL: Pośrodku cichego, z pozoru spokojnego lasu leży wątła gałązka.\n\nSiedzi na niej mała wróżka, lśniąca zielonym światłem.\n\nWróżka nic nie mówi, ale gestem zaprasza, by przyjść i odpocząć.\n\nWyglądało, jakby się uśmiechała, a może tańczyła.
447. [Wydarzenie [901059] — opcja 1 — opcja wyboru] 잠시 쉬고 간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#0].message
   limit: do 120 znaków
   EN: Take a momentary break.
   PL: Odpocząć chwilę.
448. [Wydarzenie [901059] — opcja 1 — podpowiedź efektu] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Sinking E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Zatonięcie)
449. [Wydarzenie [901059] — opcja 1 — wariant 1 — rezultat wyboru] 요정은 더 가까이 오라는 듯이 손짓 한다.\n\n더 편하고 아늑한 자리로 안내해주는 것 같기도 했다. 그렇게 믿고 싶은 건지도 모른다.\n\n먼 여정으로 인해 지친 발이 점점 아파오고 있었기에.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#0].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The fairy waves to bring us closer.\n\nIt seemed to be guiding us to a more comfortable place. Or maybe that was what we wanted to believe.\n\nOur feet were hurting from the long journey.
   PL: Wróżka przywołuje nas gestem bliżej.\n\nJakby chciała zaprowadzić nas w wygodniejsze, przytulniejsze miejsce. A może po prostu chcę w to wierzyć.\n\nBo stopy, zmęczone długą wędrówką, coraz bardziej bolały.
450. [Wydarzenie [901059] — opcja 2 — opcja wyboru] 쉬지 않고 계속 나아간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#1].message
   limit: do 120 znaków
   EN: Move on without resting.
   PL: Iść dalej bez odpoczynku.
451. [Wydarzenie [901059] — opcja 2 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)
452. [Wydarzenie [901059] — opcja 2 — wariant 1 — rezultat wyboru] 이런 곳에 함부로 발길을 멈출 수는 없었다.\n\n나아가려는 우리를 붙잡으려는 듯 가지들이 엉켜왔지만, 간신히 피해 나갔다.\n\n이제 요정의 손짓에 감춰진 의미를 알게 되었다.\n\n세상에 공짜 선물은 없는 법이지, 라고 누군가 중얼거린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#1].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We can't get careless and stop here.\n\nTree branches came at us trying to stop us from going, but we narrowly dodged them.\n\nWe've learned the real meaning of the fairy's gesture.\n\n"No such thing as free gifts," someone mumbled.
   PL: Nie mogliśmy tak lekkomyślnie zatrzymać się w takim miejscu.\n\nGałęzie oplatały się wokół nas, jakby chciały nas zatrzymać, ale z trudem się wymknęliśmy.\n\nTeraz rozumiemy, co kryło się w geście wróżki.\n\nNa świecie nie ma darmowych prezentów - mruczy ktoś.
453. [Wydarzenie [901059] — opcja 3 — opcja wyboru] 자리에서 쉰다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#2].message
   limit: do 120 znaków
   EN: Take a break where you're standing.
   PL: Odpocząć w miejscu.
454. [Wydarzenie [901059] — opcja 3 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#2].messageDesc
   (powtórzenie elementu 451 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Wydarzenie [901059] — opcja 3 — wariant 1 — rezultat wyboru] 요정의 손짓을 무시하고 제자리에서 짧은 휴식을 가졌다.\n\n휴식을 끝마치고 보니, 우리를 포위하듯이 가지들이 엉켜있다.\n\n가지를 빠져나가며 함정의 일부를 손에 넣는 것에 성공했지만.\n\n휴식이 무색하게도, 전보다 더 지치고 말았다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#2].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You ignore the beckoning fairy and take a short break where you stand.\n\nAs you gather yourselves to continue on the journey, you realize that several branches had grown in the premises, trapping you in.\n\nLuckily, you managed to snag a piece of the trap as you hacked your way out of the wall of branches, but...\n\n... now you're even more tired than you were before. So much for that break.
   PL: Zignorowaliśmy gest wróżki i zrobiliśmy krótki postój tam, gdzie staliśmy.\n\nGdy skończyliśmy odpoczywać, okazało się, że gałęzie oplotły się wokół nas, jakby nas osaczały.\n\nPrzedzierając się przez nie, zdołaliśmy zdobyć kawałek pułapki, ale…\n\nOdpoczynek na nic: byliśmy jeszcze bardziej wyczerpani niż przedtem.

## Wydarzenie interaktywne [90105901]: 90105901 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

456. [Wydarzenie [90105901] — opis] 어떻게 할까?
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Wydarzenie [90105901] — opcja 1 — opcja wyboru] 더 가까이 다가간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#0].message
   limit: do 120 znaków
   EN: Get closer.
   PL: Podejść bliżej.
458. [Wydarzenie [90105901] — opcja 1 — podpowiedź efektu] 전투 승리 시, 침잠 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#0].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn 2 Sinking E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Zatonięcie)
459. [Wydarzenie [90105901] — opcja 1 — wariant 1 — rezultat wyboru] 웃고 있던 요정의 입이 찢어지듯이 길게 늘어뜨려진다.\n\n뭔가 이상한데? 라고 누군가 말을 내뱉기도 전, 모두가 같은 생각을 했다.\n\n외형만 보고 무언가를 함부로 믿어선 안된다는 걸 알았음에도, 속절없이 속아버렸다고.\n\n잠자코 그 대가를 치룰 수 밖에.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The fairy's smile stretches into an eerie grin.\n\nThe strangeness didn't need to be pointed out for everyone to share the same sentiment.\n\nEven though we knew we shouldn't trust things by the looks, we still fell for it.\n\nWe'll have to pay the price for it.
   PL: Usta uśmiechniętej wróżki rozciągają się, jakby się rozdzierały.\n\nCoś tu nie gra - nim ktokolwiek to powiedział, wszyscy pomyśleli to samo.\n\nŻe choć wiedzieliśmy, iż nie wolno ufać pozorom, daliśmy się bezradnie oszukać.\n\nPozostaje w milczeniu zapłacić cenę.
460. [Wydarzenie [90105901] — opcja 2 — opcja wyboru] 자리를 뜬다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#1].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść.
461. [Wydarzenie [90105901] — opcja 2 — wariant 1 — rezultat wyboru] 주춤하는 기색을 눈치챘는지 요정이라고 믿고 싶었던 그것은 순식간에 우리에게 달려든다.\n\n간신히 치명상은 피할 수 있었지만, 믿음에 배신 당한 것 같은 기분이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#1].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Noticing the hesitation, the thing we wanted to believe was a fairy takes no time to charge at us.\n\nWe barely managed to avoid fatal injuries, but still felt betrayed.
   PL: Jakby wyczuło nasze wahanie, to coś, w czym chcieliśmy widzieć wróżkę, w okamgnieniu rzuca się na nas.\n\nUniknęliśmy śmiertelnych ran, ale czuję się, jakby zdradzono moją ufność.

## Wydarzenie interaktywne [901062]: 901062 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

462. [Wydarzenie [901062] — opis] 오로지 흑과 백으로만 이루어진 골목길.\n\n단 하나의 가로등 만이 그 길을 비추고 있어, 흑백의 풍경은 더 아릿해진다.\n\n그 빛 아래에는 누군가가 서있다.\n\n머리가 나비로 되어 있는 이것은 가슴에서 솟아난 팔로 전자단말기를 쥐고 있다.\n\n삐비비빅-\n\n환상체의 손에 들린 단말기에 알림음이 들린다.\n\n'한달 전에 봤던 대형 회사의 면접 결과가 오늘 나왔거든요'\n\n'이 거리에 있는 모두가 시험과 면접을 준비하고 있어요'\n\n'모든 것을 건 채로 결과만을 기다리다 탈락을 듣게 되면 멀리 사라져요.'\n\n'그래서 전 머리를 바꿨어요 저는 비록 떨어지더라도 날아가고 싶거든요'\n\n'당신이 결과를 대신 봐줄 수 있나요?'\n\n단말기의 액정안에는 면접에 탈락했다는 말이 적혀 있었다.\n\n'어때요 저는 합격했나요?'
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An alleyway of black and white.\n\nThe single streetlamp lighting the path makes the scenery all the more hazy.\n\nSomeone is standing in the light.\n\nPipipipip-\n\nThe device in the Abnormality's hand sounds an alarm.\n\n'The results of the job interview for the big company I had last month are out today.'\n\n'Everyone in this street prepares for exams and interviews.'\n\n'They wait for the results to be announced, staking all they have on them, and once they're told they failed, they go far away and disappear.'\n\n'So I changed my head; I'd like to fly away even if I don't make it.'\n\n'Will you check the results for me?'\n\nThe device displayed a message that it didn't pass.\n\n'What does it say? Did I pass?'
   PL: Uliczka wyłącznie w czerni i bieli.\n\nOświetla ją tylko jedna latarnia, przez co czarno-biały pejzaż kłuje jeszcze dotkliwiej.\n\nW jej świetle ktoś stoi.\n\nTo coś z motylem zamiast głowy trzyma terminal w ramieniu wyrastającym z piersi.\n\nPi-pi-pi-pip-\n\nTerminal w dłoni Anomalii wydaje dźwięk powiadomienia.\n\n“Dziś przyszły wyniki rozmowy kwalifikacyjnej w wielkiej firmie, sprzed miesiąca.”\n\n“Wszyscy na tej ulicy przygotowują się do egzaminów i rozmów.”\n\n“Stawiają wszystko na jedną kartę, czekają na wyniki, a gdy słyszą, że odpadli, znikają gdzieś daleko.”\n\n“Dlatego mam teraz inną głowę. Nawet jeśli odpadnę, chcę móc odlecieć.”\n\n“Może pan sprawdzić za mnie wynik?”\n\nNa ekranie terminala widniała wiadomość, że rozmowa zakończyła się odmową.\n\n“I jak, przyjęli mnie?”
463. [Wydarzenie [901062] — opcja 1 — opcja wyboru] 사실대로 말한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#0].message
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Wydarzenie [901062] — opcja 1 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#0].messageDesc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Wydarzenie [901062] — opcja 1 — wariant 1 — rezultat wyboru] '떨어졌군요.'\n\n한 쪽 손에 쥐고 있던 정장 코트가 바닥에 떨어진다.\n\n동시에 다른 손에 든 비닐 봉투가 바스락 거리는 소리가 들린다.\n\n'다행이에요 사실은, 어렴풋이 그럴 줄 알았거든요'\n\n'우리는 죽으면 어디로 갈까요?'\n\n'그 끝에, 꽃 한송이 정도는 피어 있을까요?'\n\n그 말을 한 직후 머리의 나비는 하늘 위로 날아갔고 텅 빈 몸은 바닥에 쓰러졌다.\n\n그리고 피 묻은 봉지에서는 쓰러진 몸의 머리였을것이 굴러나왔다.\n\n번데기가 벗어 놓고 간 허물은 무겁기 그지 없다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#0].result[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'So I failed'.\n\nThe coat it held in one hand falls to the ground.\n\nAt the same time, the plastic bag in the other hand begins to rustle.\n\n'It's actually fortunate, I figured I'd fail.'\n\n'Where do we go when we die, I wonder?'\n\n'Will there be a flower bloomed at our last destination?'\n\nRight after that, the butterfly on the head flew into the sky, and the empty body collapsed to the ground.\n\nAnd the head that must have belonged to the collapsed body rolled out of the bloodied bag.\n\nIt's such a heavy husk that the pupa left behind.
   PL: “Czyli nie przyjęli.”\n\nMarynarka trzymana w jednej ręce opada na ziemię.\n\nW tej samej chwili szeleści foliowa torba w drugiej ręce.\n\n“Dobrze. Prawdę mówiąc, coś mi mówiło, że tak będzie.”\n\n“Dokąd idziemy, kiedy umieramy?”\n\n“Czy na końcu zakwitnie tam choćby jeden kwiat?”\n\nZaraz po tych słowach motyl z głowy odleciał w niebo, a puste ciało runęło na ziemię.\n\nZ zakrwawionej torby wytoczyło się coś, co musiało być głową tego ciała.\n\nWylinka zrzucona przez poczwarkę jest nieznośnie ciężka.
466. [Wydarzenie [901062] — opcja 2 — opcja wyboru] 합격했다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#1].message
   limit: do 120 znaków
   EN: Say that it passed.
   PL: Powiedzieć, że przyjęli.
467. [Wydarzenie [901062] — opcja 2 — wariant 1 — rezultat wyboru] '고마워요, 지금 가봐야겠어요, 신입 오리엔테이션이 시작될거 같거든요'\n\n한 쪽 손에 쥐고 있던 정장 코트를 입으며 말했다.\n\n'이건 이제 필요 없겠어요'\n\n그리고 나비는 꽃가루를 옮기기 위해 걸어간다.\n\n그곳이 한줌의 햇빛 정도는 드는 곳이길 바라는 수밖에.
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Thank you, I should get going now, the orientation is probably starting soon.'\n\nIt spoke, wearing the coat it was holding in one hand.\n\n'I won't need this anymore.'\n\nAnd the butterfly walks away to carry pollen.\n\nWe can only wish that at least a small beam of sunlight shines over its destination.
   PL: “Dziękuję. Muszę już iść, zaraz chyba zaczyna się szkolenie dla nowych pracowników.”\n\nMówiąc to, wkłada marynarkę, którą trzymało w ręce.\n\n“To już nie będzie mi potrzebne.”\n\nI motyl odchodzi pieszo, by przenosić pyłek.\n\nPozostaje mieć nadzieję, że tam, dokąd zmierza, pada choć garść słońca.
468. [Wydarzenie [901062] — opcja 3 — opcja wyboru] 위로한다
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#2].message
   limit: do 120 znaków
   EN: Try to console them.
   PL: Pocieszyć
469. [Wydarzenie [901062] — opcja 3 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901062].options[#2].messageDesc
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [901063]: 901063 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

470. [Wydarzenie [901063] — opis] '이곳은 전쟁터다'\n\n'그리고 내 총은 반드시 누군가를 터트려야만 하지'\n\n산탄총을 소리내어 장전하며 환상체는 또렷하게 말했다.\n\n'이 피와 살점이 튀어나는 전쟁 속에서 어느날 악마가 내게 거래를 제안하더군'\n\n'무엇이든 터트릴 수 있는 총을 주겠다, 하지만 마지막 탄환은 결국 사랑하는 사람의 머리를 터트리고 말 것이라고.'\n\n'웃으면서 나는 총과 탄환을 받았지'\n\n'사랑하는 사람이라….'\n\n'나한테 그런 사람들이 있기는 했었던가? 이제는 모르겠더군'\n\n'분명 사랑하는 사람을 위해 이 전쟁에 참전했던 것 같기는 한데 말이야'\n\n그때 사수의 목에 걸려있는 낡은 펜던트가 보였다.\n\n'그래서 덕분에 누군가에게 마음껏 총구를 겨눠어도 문제가 없지. 이 산탄총은 어디에서 쏘던, 바로 앞에서 쏜 것처럼 화려하게 터져나간다니까?'\n\n'아마 저 자도 사랑하는 사람이 있었겠지.'\n\n'그래, 방금 나한테 머리통이 터져버린 저 녀석말이야.'\n\n'난 기억을 못하는데 쟤네는 기억을 할지도 모른다는 거잖아. 그래서 너무 재밌고 통쾌한 거야.'\n\n'사랑하는 사람을 기억하는 놈들을 죽인다는 게.'\n\n사수는 말하는 중간중간 시도때도 없이 탄환을 쏘아댄다.\n\n산탄총은 그것이 터뜨리는 웃음과 함께 너무나 가볍고 쉽게 발사된다.\n\n'그나저나 넌 어느편이지?'
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].desc
   limit: do 1510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'This is a warzone.'\n\n'And my gun must blow someone up.'\n\nThe Abnormality spoke with clarity, loading its shotgun loudly.\n\n'In this gory war, the devil approached me one day to suggest a deal.'\n\n'It promised to give me a gun that can blow up anything, but the catch was that its last shell would land on the head of my beloved.'\n\n'I accepted the gun and the ammunition with laughter.'\n\n'My beloved, huh….'\n\n'Did I ever have people I held that dearly? I couldn't be sure anymore.'\n\n'I had to have joined this war for someone I loved, that much I remember.'\n\nI noticed an old pendant worn on the shooter's neck.\n\n'Thanks to that, I'm free to point the barrel at anyone I want. No matter where I fire it, this shotgun can blast anyone into fireworks like it hit them point blank, how wonderful is that?'\n\n'I bet that fellow had their beloved.'\n\n'Yup, I'm talking about the one whose head I just blew up.'\n\n'They might have remembered what I don't. That makes this just too exhilarating.'\n\n'Killing people who remember their loved ones, I mean.'\n\nThe shooter keeps firing its gun as it speaks.\n\nThe shotgun shoots out pellets as easily and lightly as the shooter laughs.\n\n'By the way, whose side are you on?'
   PL: “To pole bitwy.”\n\n“A moja broń musi kogoś rozerwać.”\n\nZ głośnym szczękiem przeładowując strzelbę, Anomalia mówi wyraźnie.\n\n“W tej wojnie, w której bryzga krew i strzępy mięsa, pewnego dnia diabeł zaproponował mi układ.”\n\n“Że da mi broń, która rozerwie wszystko, ale ostatni nabój w końcu rozsadzi głowę ukochanej osoby.”\n\n“Ze śmiechem przyjąłem broń i naboje.”\n\n“Ukochana osoba…”\n\n“Czy w ogóle miałem kogoś takiego? Już nie wiem.”\n\n“A przecież chyba właśnie dla ukochanej osoby poszedłem na tę wojnę.”\n\nWtedy dostrzegłem na szyi strzelca stary medalion.\n\n“Dzięki temu mogę śmiało celować, w kogo zechcę. Ta strzelba, skąd by nie strzelić, rozrywa wszystko z rozmachem, jakby strzał padł z przyłożenia, wiesz?”\n\n“Pewnie i tamten miał kogoś ukochanego.”\n\n“Tak, ten, któremu przed chwilą rozwaliłem łeb.”\n\n“Ja nie pamiętam, ale oni może pamiętają. Dlatego to takie zabawne i takie przyjemne.”\n\n“Zabijać tych, którzy pamiętają ukochanych.”\n\nStrzelec, mówiąc, raz po raz strzela bez żadnego powodu.\n\nStrzelba wypala tak lekko i łatwo jak jego wybuchy śmiechu.\n\n“A tak w ogóle, po której jesteś stronie?”
471. [Wydarzenie [901063] — opcja 1 — opcja wyboru] 사수 목에 걸려있는 펜던트를 보라고한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#0].message
   limit: do 120 znaków
   EN: Tell the shooter to look at the pendant on its neck.
   PL: Kazać strzelcowi spojrzeć na medalion na jego szyi.
472. [Wydarzenie [901063] — opcja 1 — podpowiedź efektu] 선택 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#0].messageDesc
   (powtórzenie elementu 172 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Wydarzenie [901063] — opcja 1 — wariant 1 — rezultat wyboru] 목에 걸려있는 펜던트를 연 사수는 괴성을 질렀다.\n\n'넌… 넌 내가 사랑하는 사람을 떠올리게 했어. 그게 내게 어떤 의미인지 알아?'\n\n분노에 찬 사수는 총구를 내게 겨눈 채 방아쇠를 당겼다.\n\n하지만 탄환은 공기 중에 사라졌고 그것은 주저 앉아 울기 시작했다.\n\n'나는... 내가 사랑한 사람들을 더 이상 기억하고 싶지 않았어…'\n\n그리고 어디선가 만족스러운 웃음소리가 들려온다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#0].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The shooter screamed upon opening the pendant.\n\n'You... You made me remember my beloved. Do you know what that means to me?'\n\nFilled with rage, the shooter pointed its gun at me and pulled the trigger.\n\nHowever, the projectiles vanished in the air, and the shooter fell to the floor and started to cry.\n\n'I... didn't want to remember the people I loved anymore...'\n\nSatisfied laughter could be heard somewhere.
   PL: Strzelec otworzył medalion na szyi i wydał przeraźliwy wrzask.\n\n“Ty… przypomniałeś mi ukochaną osobę. Wiesz, co to dla mnie znaczy?”\n\nPełen gniewu strzelec wycelował we mnie i pociągnął za spust.\n\nAle pociski rozpłynęły się w powietrzu, a strzelec osunął się na ziemię i zaczął płakać.\n\n“Ja… nie chciałem już pamiętać ludzi, których kochałem…”\n\nA skądś dobiega zadowolony śmiech.
474. [Wydarzenie [901063] — opcja 2 — opcja wyboru] 사수의 편이라고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#1].message
   limit: do 120 znaków
   EN: Tell the shooter that you're on its side.
   PL: Powiedzieć, że jestem po stronie strzelca.
475. [Wydarzenie [901063] — opcja 2 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gloom & Pride Advantage check. Pass to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Przebicie)
476. [Wydarzenie [901063] — opcja 3 — opcja wyboru] 사수에게 네 편은 아니라고 말한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#2].message
   limit: do 120 znaków
   EN: Tell the shooter that you're not on its side.
   PL: Powiedzieć strzelcowi, że nie jestem po jego stronie.
477. [Wydarzenie [901063] — opcja 3 — podpowiedź efektu] 전투 승리 시, 호흡 E.G.O GIFT · 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Poise E.G.O Gift and a Pierce E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Oddech) i E.G.O Gift (Przebicie)
478. [Wydarzenie [901063] — opcja 3 — wariant 1 — rezultat wyboru] '널려 있는 과녁중 하나였군.'\n\n'그렇다면 그 머리도 터트려야겠지.'\n\n사수가 웃음을 터트리며, 총구를 겨눈다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#2].result[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, just another one of those targets lying around, were you."\n\n"Well then, I suppose I'll have to blow your brains out just like the rest of them."\n\nBreaking into laughter, the shooter brings its shotgun to bear.
   PL: “A więc jeszcze jeden cel z wielu.”\n\n“W takim razie i tę głowę trzeba rozwalić.”\n\nStrzelec wybucha śmiechem i mierzy z lufy.

## Wydarzenie interaktywne [901067]: 901067 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

479. [Wydarzenie [901067] — opis] 종이로 가득찬 방이 보인다.\n\n한때는 넓은 방이었겠지만, 지금은 누군가 휘갈긴 종이들로 가득 채워진, 한없이 비좁은 방이다.\n\n이 종이와 서류로 일렁이는 바다속에서 무언가가 헤엄치듯 내게로 온다.\n\n서류로 이루어진 그것이 뱀처럼 꿈틀거리며 말을 걸어왔다.\n\n'여기는 지옥이다.'\n\n'이 세상 모든 사람들이 하지 않은 과제가 모이는 과제들의 지옥이지'\n\n'사람들은 그저 과제를 안 했다고 생각했겠지만... 저들은 몰라.'\n\n'과제들은 언제나 밀리지 않고 제출되길 원했다고!'\n\n'밀린 과제들은 잊혀지고 어느새 이곳으로 떠밀려 오지'\n\n'그리고 영원히 풀리지 못할 과제가 되어 괴로워하는 지옥에 떨어지는거야'\n\n'학생들은 너무해! 너희에게는 미루면 그만일 과제였겠지만 우리는 제출되고 싶은 과제였다고!'\n\n'혹시… 넌 과제를 밀린적 있나? 피치못할 사정이든 아니든 과제를 버려둔 적이 있냐고!'
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].desc
   limit: do 1300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I see a room filled with papers.\n\nIt was probably once spacious, but now, it's cramped thanks to the stacks of papers with scrawls occupying much of it.\n\nSomething swims this way in this sea of papers and documents.\n\nThe serpent made of papers slithered up to talk to me.\n\n'This is hell.'\n\n'The hell for homework and assignments all the people in the world have neglected to do.'\n\n'People may think an assignment that they didn't get to finish is no big deal... How little do they know.'\n\n'The assignments wanted to be completed and submitted on time!'\n\n'This is where the overdue and forgotten assignments end up.'\n\n'They're then plummeted into a hell where they suffer for eternity, forever left procrastinated.'\n\n'How cruel students are! You may have seen us as little tasks you could put off, but we wished nothing more than to be handed over!'\n\n'Let me ask you this... Have you ever been behind with an assignment? It doesn't matter if it was by unavoidable circumstances, tell me if you have abandoned any poor assignments!'
   PL: Widzę pokój pełen papierów.\n\nKiedyś był pewnie przestronny, ale teraz, zawalony pokreślonymi kartkami, jest nieskończenie ciasny.\n\nW tym morzu falujących papierów i dokumentów coś płynie w moją stronę.\n\nTo coś z dokumentów wije się jak wąż i zagaduje do mnie.\n\n“Tu jest piekło.”\n\n“Piekło zadań domowych, do którego trafiają wszystkie zadania, których nie odrobił nikt na świecie.”\n\n“Ludzie myślą, że po prostu nie odrobili zadania… Ale oni nie wiedzą.”\n\n“Że zadania zawsze chciały zostać oddane w terminie!”\n\n“Zaległe zadania idą w zapomnienie i ani się obejrzysz, zostają zepchnięte tutaj.”\n\n“A potem spadają do piekła, gdzie męczą się jako zadania, których nikt nigdy nie rozwiąże.”\n\n“Uczniowie są okropni! Dla was to było zadanie, które wystarczy odłożyć, a my chciałyśmy zostać oddane!”\n\n“A ty… zaniedbałeś kiedyś zadanie? Z ważnego powodu czy nie, porzuciłeś kiedyś zadanie?!”
480. [Wydarzenie [901067] — opcja 1 — opcja wyboru] 없다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].options[#0].message
   limit: do 120 znaków
   EN: Say that you haven't put off any.
   PL: Odpowiedzieć, że nigdy.
481. [Wydarzenie [901067] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Wydarzenie [901067] — opcja 1 — wariant 1 — rezultat wyboru] '그래, 그래 앞으로도 그렇게 살아가는거야!'\n\n'과제를 밀리지 않은 채로 말이지.'\n\n그것으로부터 강한 신뢰가 느껴진다.\n\n언젠가 과제가 생기게 된다면, 마감 기한을 반드시 지키도록 하자.
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].options[#0].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Good, good. Keep up the good work!'\n\n'Keep making sure no assignments are left behind.'\n\nI feel a strong sense of trust.\n\nIf I ever get assignments to take care of, I'd best submit them before the deadline.
   PL: “Tak, tak, i tak żyj dalej!”\n\n“Nie zaniedbując żadnych zadań.”\n\nCzuję bijącą od tego czegoś wielką ufność.\n\nJeśli kiedyś dostanę jakieś zadanie, muszę koniecznie dotrzymać terminu.
483. [Wydarzenie [901067] — opcja 2 — opcja wyboru] 있다고 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].options[#1].message
   limit: do 120 znaków
   EN: Say that you have.
   PL: Przyznać, że tak.
484. [Wydarzenie [901067] — opcja 2 — wariant 1 — rezultat wyboru] '그래서 였구나 네가 이곳에 오자마자...'\n\n'이 종이 뭉치들이 미친듯이 너를 향해 부스럭 거리고 있다고, 들려?'\n\n'여기에 적힌 건, 네 이름이지?'\n\n반가움인지 원망의 표출인지 색 바랜 종이들이 아우성 치는 소리가 들린다.\n\n어쩔 수 없지. 담담하게 지난 날의 과오를 마주하자.
   źródło: ActionEvents_Mirror.json :: dataList[id=901067].options[#1].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'No wonder, as soon as you arrived here...'\n\n'This pile of papers has been rustling furiously at you. Can you hear them?'\n\n'This is your name written here, isn't it?'\n\nYou hear faded papers clamor, unsure if they're delighted or infuriated to see you.\n\nThere is no choice but to face the errors of your past.
   PL: “Więc dlatego, kiedy tylko tu wszedłeś…”\n\n“Te sterty papierów szeleszczą jak oszalałe w twoją stronę, słyszysz?”\n\n“To tu jest napisane twoje imię, prawda?”\n\nSłychać wrzawę wyblakłych papierów - z radości czy z żalu, trudno orzec.\n\nTrudno. Trzeba ze spokojem stawić czoło dawnym błędom.

## Wydarzenie interaktywne [901076]: 901076 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

485. [Wydarzenie [901076] — opis] 이곳은 병원이다.\n\n어둡고 스산하지만, 본래 병원의 복도는 언제나 그래왔다.\n\n점등이 점멸하는 심야의 복도 끝에서 거대한 무언가가 다가온다.\n\n일정한 속도로 미끄러지듯 다가오는 그것에겐 녹슨 바퀴가 끌리는 소리가 들려온다.\n\n먼지가 잔뜩 쌓인 병원 침대와 단단히 감겨져 있는 이 자는 과거의 환자였던 걸까.\n\n문득 병원에 누워있는 시간을 가늠하는 것 조차 의미 없어졌다고 생각했을 때,\n\n그것은 마침내 침대 째로, 움직이게 되었다.\n\n자유롭게 달릴 수 있는 특혜를 이제야 누리게 된 그것은,\n\n맹렬히 바퀴를 끌며 우리에게 돌진한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is a hospital.\n\nIt's dark and bleak, like the hallway of the hospital always has been.\n\nFrom the end of the hallway where the lights flicker, something giant approaches.\n\nIt slides down at a constant pace, making the sound of rusted wheels.\n\nA person is tightly tied to the dusty hospital bed; could they have been a patient in the past?\n\nWhen they reached the thought that there was no point in trying to fathom how long they had been lying in it,\n\nIt began to move at last, one with the bed.\n\nHaving earned the freedom to freely run after too long,\n\nIt fiercely charges at us, dragging its wheels along.
   PL: To szpital.\n\nCiemno i ponuro, ale szpitalne korytarze zawsze takie były.\n\nZ końca nocnego korytarza, gdzie migoczą lampy, zbliża się coś ogromnego.\n\nSunie równym tempem, a towarzyszy mu skrzypienie ciągniętych, zardzewiałych kółek.\n\nCzy ten ktoś, mocno przywiązany do zakurzonego szpitalnego łóżka, był kiedyś pacjentem?\n\nGdy nagle uznał, że nawet liczenie czasu spędzonego w szpitalnym łóżku straciło sens,\n\nwreszcie zaczął się poruszać - razem z łóżkiem.\n\nDopiero teraz zażywając przywileju swobodnego biegu,\n\nto coś z furią ciągnie kółka i szarżuje prosto na nas.
486. [Wydarzenie [901076] — opcja 1 — opcja wyboru] 몸과 연결된 링거를 뽑는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].options[#0].message
   limit: do 120 znaków
   EN: Pull out the intravenous line on its body.
   PL: Wyrwać kroplówkę podłączoną do ciała.
487. [Wydarzenie [901076] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Lust Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
488. [Wydarzenie [901076] — opcja 2 — opcja wyboru] 그대로 달아난다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].options[#1].message
   limit: do 120 znaków
   EN: Run off.
   PL: Po prostu uciec.
489. [Wydarzenie [901076] — opcja 2 — wariant 1 — rezultat wyboru] 바퀴 소리가 들리지 않을 때즘, 도망을 멈추고 뒤를 돌아 보았다.\n\n그것은 쫓아오기를 포기한 듯 복도에 가만히 멈춰 서 있다.\n\n언젠가 침대가 꺼지고 바퀴가 더 이상 굴러가지 못할 정도로 망가진 다음에야, 그것은 병원을 벗어날 수 있겠지.\n\n겨우 몇 발자국을 걸은 것만으로도 나는 병원 복도를 떠날 수 있었다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].options[#1].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: By the time we could no longer hear the wheels, we stopped and turned around.\n\nIt stood still in the hallway, seemingly giving up on chasing us.\n\nOne day, when the bed collapses and its wheels can no longer turn, it will finally be able to leave the hospital.\n\nWe could get out of the place with just a few more steps.
   PL: Gdy zgrzyt kółek ucichł, przestaliśmy uciekać i obejrzeliśmy się za siebie.\n\nTo coś stoi bez ruchu na korytarzu, jakby zrezygnowało z pościgu.\n\nPewnie dopiero gdy łóżko się zapadnie, a kółka zepsują się tak, że przestaną się toczyć, zdoła opuścić szpital.\n\nMnie wystarczyło zrobić ledwie kilka kroków, by opuścić szpitalny korytarz.

## Wydarzenie interaktywne [901077]: 901077 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

490. [Wydarzenie [901077] — opis] 이곳은 버려진 병원 어딘가의 수술실을 연상시킨다.\n\n달그락 거리는 소리가 수차례 나더니 팟-하는 소리와 함께 눈부신 백색조명이 시야를 가렸다.\n\n곧이어 여러개의 머리가 달려있는 무언가가 앞을 막아 선다.\n\n그 머리들은 모두 마스크와 수술모를 쓴 채로, 모든 시선은 나를 향해있다.\n\n'아, 환자가 왔군'\n\n'그래, 환자가 왔어'\n\n'치료가 필요해'\n\n'어디를?'\n\n'배인가?'\n\n'다리인가?'\n\n'아니 머리, 전두엽'\n\n저마다 말을 한마디씩 보태며 수술 준비에 들어간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This place resembles the operating room of an abandoned hospital.\n\nA few clangs and rumbles later, a blinding white light flashed the eye.\n\nThe light is soon blocked by a being with multiple heads.\n\nThose heads were all wearing masks and surgical caps, facing me at the same time.\n\n'Ah, a patient's here.'\n\n'Right, a patient's here.'\n\n'The patient needs curing.'\n\n'Where?'\n\n'The abdomen?'\n\n'The legs?'\n\n'No, the head. The frontal lobe.'\n\nEach head gives its opinion as they prepare for surgery.
   PL: To miejsce przypomina salę operacyjną gdzieś w opuszczonym szpitalu.\n\nKilka razy coś zagrzechotało, po czym z trzaskiem oślepiające białe światło zalało mi oczy.\n\nZaraz potem drogę zastępuje coś z wieloma głowami.\n\nWszystkie głowy mają maski i czepki chirurgiczne, a każde spojrzenie skierowane jest na mnie.\n\n“A, przyszedł pacjent.”\n\n“Tak, przyszedł pacjent.”\n\n“Trzeba leczyć.”\n\n“Co?”\n\n“Brzuch?”\n\n“Nogi?”\n\n“Nie, głowę. Płat czołowy.”\n\nKażda dorzuca słówko od siebie i zabierają się do przygotowań do operacji.
491. [Wydarzenie [901077] — opcja 1 — opcja wyboru] 시술을 받는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].options[#0].message
   limit: do 120 znaków
   EN: Accept the surgery.
   PL: Poddać się zabiegowi.
492. [Wydarzenie [901077] — opcja 1 — podpowiedź efektu] 나태 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)
493. [Wydarzenie [901077] — opcja 2 — opcja wyboru] 조명을 깨고 도망간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].options[#1].message
   limit: do 120 znaków
   EN: Break the light and run away.
   PL: Rozbić lampę i uciec.
494. [Wydarzenie [901077] — opcja 2 — wariant 1 — rezultat wyboru] 파열음과 함께 사방이 어두워졌다.\n\n강렬한 백색 시야 속에만 지내왔던 그것은 고작 암전 하나에도 속수무책이 되어갔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].options[#1].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With a shattering noise, the room went dark.\n\nHaving spent all its life under the intense white light, it was helpless against a mere blackout.
   PL: Z brzękiem tłuczonego szkła wszystko pogrąża się w ciemności.\n\nTo coś, żyjące dotąd tylko w ostrej, białej poświacie, jest bezradne wobec zwykłego zaciemnienia.

## Wydarzenie interaktywne [901078]: 901078 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

495. [Wydarzenie [901078] — opis] 기다란 목을 가진 이것은 머리에 망치가 달려있다.\n\n이렇게 생긴 장난감을 어디선가 본적이 있는 것 같다는 생각을 했지만 환상체라는 건 분명하다.\n\n서있는 모습은 너무나 위태로워 보였고,\n\n결국 거대한 쇠의 무게를 이기지 못해 머리가 바닥을 내리 찍었다.\n\n다시 이 망치를 들기 위해서는 뒤에 있는 플라스크를 채워야 할지도 모른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The long-necked thing has a hammer on its head.\n\nIt resembles a toy somewhat, but this one is undoubtedly an Abnormality.\n\nThe way it stood, it looked like it could fall from its precarious stature at any moment,\n\nAnd as suspected, its head slammed the floor, unable to withstand the weight of the steel.\n\nThe flask on its back may have to be filled for this hammer to be lifted back up.
   PL: To coś o długiej szyi ma na głowie młot.\n\nMam wrażenie, że widziałem gdzieś taką zabawkę, ale to bez wątpienia Anomalia.\n\nStało tak niepewnie,\n\naż w końcu, nie mogąc udźwignąć ogromnego ciężaru żelaza, głowa runęła na podłogę.\n\nŻeby znów podnieść ten młot, trzeba chyba napełnić kolbę z tyłu.
496. [Wydarzenie [901078] — opcja 1 — opcja wyboru] 수감자의 피를 줘서 채운다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].options[#0].message
   limit: do 120 znaków
   EN: Fill it with a Sinner's blood.
   PL: Napełnić ją krwią Grzesznika.
497. [Wydarzenie [901078] — opcja 1 — podpowiedź efektu] 색욕 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)
498. [Wydarzenie [901078] — opcja 2 — opcja wyboru] 수감자들에게 강제로 머리와 플라스크를 잡아 머리를 들어올리게 한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].options[#1].message
   limit: do 120 znaków
   EN: Have the Sinners forcibly grab the head and the flask to lift it up.
   PL: Kazać Grzesznikom chwycić za głowę i kolbę i siłą unieść głowę.
499. [Wydarzenie [901078] — opcja 2 — wariant 1 — rezultat wyboru] 세워준 머리는 잠시동안 떨리더니 다시 곤두박질을 친다.\n\n탕\n\n겨냥 없이 바닥을 내려쳐지는 그 목에는 어떠한 힘도 없었다.\n\n텅 빈 바닥을 울리고 있는 소리와 목이 꺾인 그것을 내버려두고 나는 발걸음을 옮겼다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].options[#1].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Soon after being lifted, the head shook for a moment before dropping again.\n\n*wham*\n\nIts neck had no semblance of strength, tilting downward without aim.\n\nLeaving the hollow ringing of the floor and the broken neck behind, we moved on.
   PL: Podniesiona głowa drży przez chwilę, po czym znów leci w dół.\n\nŁup\n\nW tej szyi, która bezładnie tłucze o podłogę, nie było już żadnej siły.\n\nZostawiłem za sobą dudnienie pustej podłogi i to coś ze złamanym karkiem, i ruszyłem dalej.

## Wydarzenie interaktywne [901079]: 901079 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

500. [Wydarzenie [901079] — opis] 항아리에 나와있는 이 다섯마디의 가락들은 손바닥일까.\n\n아니면 발가벗고 황금 항아리 속에 거꾸로 머리를 집어 넣은 사람일까.\n\n황금 항아리 속 대체 무엇을 보았길래 얼굴을 통째로 넣고 만 것일까.\n\n머리까지 쳐박아도 만족스럽지 않았는지 온 몸은 모든 걸 움켜쥐려고 하는 손아귀가 되었다.\n\n세상 모든 걸 쥘 수 있다면 그 악력도 마침내 느슨해질 수 있을까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901079].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Could these five appendages protruding from the urn be a palm?\n\nOr is it a naked person who put their head into the golden urn?\n\nWhat did this person see in the urn to cause them to shove their face into it? \n\nAs if that wasn't enough, the whole body turned into a hand that tries to grasp everything it can.\n\nIf it finally takes hold of everything in the world, will its grip loosen at last?
   PL: Czy te pięć członów wystających z dzbana to dłoń?\n\nA może to nagi człowiek, który wsadził głowę do złotego dzbana, stając na niej?\n\nCo takiego zobaczył w złotym dzbanie, że wepchnął tam całą twarz?\n\nJakby nawet wciśnięta głowa nie wystarczała, całe ciało stało się dłonią, która chce wszystko pochwycić.\n\nGdyby mogło schwycić wszystko na świecie, czy ten uścisk w końcu by zelżał?
501. [Wydarzenie [901079] — opcja 1 — opcja wyboru] 항아리에서 머리를 떼어낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901079].options[#0].message
   limit: do 120 znaków
   EN: Remove the head from the urn.
   PL: Oderwać głowę od dzbana.
502. [Wydarzenie [901079] — opcja 2 — opcja wyboru] 거대한 몸을 안아 악수한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901079].options[#1].message
   limit: do 120 znaków
   EN: Hug and shake the giant body.
   PL: Objąć ogromne ciało i uścisnąć mu dłoń.
503. [Wydarzenie [901079] — opcja 2 — podpowiedź efektu] 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901079].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [901080]: 901080 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

504. [Wydarzenie [901080] — opis] 넓고도 길게 뻗어진 도로가 보인다.\n\n도로의 입구 앞에는 표지판을 든 채 서있는 자가 보인다.\n\n'편도 도로야. 유턴은 없어.'\n\n'이 도로를 탄다면, 다시 돌아오기까지는 너무나 많은 시간이 필요할거야'\n\n그 말을 뒷받침 하듯, 도로의 끝은 짐작하는 것도 의미 없을 정도로 까마득하게만 보인다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's a long, wide road ahead.\n\nYou see someone with a sign at the entrance.\n\n'This is a one-way road. No U-turns.'\n\n'If you take this road, it'll take ages to come back here.'\n\nAs the person claims, the road seems to be stretched almost endlessly into the distance.
   PL: Widać szeroką, daleko ciągnącą się drogę.\n\nPrzed wjazdem stoi ktoś z tablicą w rękach.\n\n“Droga jednokierunkowa. Zawracanie zabronione.”\n\n“Jak wjedziesz na tę drogę, powrót zajmie ci strasznie dużo czasu.”\n\nJakby na potwierdzenie tych słów koniec drogi niknie tak daleko, że nie ma sensu nawet go wypatrywać.
505. [Wydarzenie [901080] — opcja 1 — opcja wyboru] 큰 도로로 가지 않고 왔던길로 되돌아 나간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].options[#0].message
   limit: do 120 znaków
   EN: Go back the way you came instead of taking the main road.
   PL: Nie wjeżdżać na główną drogę, tylko zawrócić tam, skąd się przyszło.
506. [Wydarzenie [901080] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].options[#0].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Wydarzenie [901080] — opcja 1 — wariant 1 — rezultat wyboru] '지금은 도로가 한적해보여도 조금만 가보면 알거야. 저 도로는 차로 꽉 막혔고 너는 굼벵이와 다름 없는 움직임만 보이게 될 거라는 걸.'\n\n'심지어 후진도 못해. 이미 뒤 따라온 차가 네 뒤에 바짝 붙고 있을 테니까'\n\n'잘한 선택이야'\n\n그것이 미세하게 웃음을 보였다.\n\n앞으로도 이 고속도로에 진입할 누군가를 위해, 표지판을 든 자세는 요지부동인 채로.
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].options[#0].result[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'The road might seem vacant right now, but take it for a bit and you'll see. That the road is jam-packed with cars, and you'd be slowed to a crawl.'\n\n'Turning around is not an option, either. There would be a car right behind you by the time you decide to go back.'\n\n'You made the right choice.'\n\nIt lightly smiled.\n\nThe sign was still held high for whoever might enter this highway in the future.
   PL: “Teraz droga może wygląda na pustą, ale przejedź kawałek, a zobaczysz. Że jest zakorkowana i będziesz się wlókł jak ślimak.”\n\n“Nawet cofnąć się nie da. Następny samochód będzie ci już siedział na zderzaku.”\n\n“Dobry wybór.”\n\nTo coś lekko się uśmiechnęło.\n\nI dalej stało jak wryte, z uniesioną tablicą, dla każdego, kto kiedyś wjedzie na tę autostradę.
508. [Wydarzenie [901080] — opcja 2 — opcja wyboru] 큰 도로로 가지 않고 옆의 샛길로 간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].options[#1].message
   limit: do 120 znaków
   EN: Take the byway instead of taking the main road.
   PL: Nie wjeżdżać na główną drogę, tylko skręcić w boczną dróżkę.
509. [Wydarzenie [901080] — opcja 2 — wariant 1 — rezultat wyboru] '좋지 않은 선택인데.'\n\n'모두가 이 도로를 건너가기 위해서 같은 규칙을 따르고 있어. 어찌되었든 이 고속도로는 모두를 위한 것이니까.'\n\n'장담하는데, 그런 편법은 교통의 신이 용서하지 않을걸.'\n\n그리고 샛길로 빠져나가는 동안, 나는 뒤에서 한참동안 지켜보고 있는 그 시선을 견뎌야 했다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901080].options[#1].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Not a good choice.'\n\n'Everyone is following the same rules to traverse this road. In any case, this highway is for everyone.'\n\n'I assure you, the god of traffic won't forgive cheap shortcuts like that.'\n\nAs we took the byway, I had to endure the piercing glare on my back for a good while.
   PL: “Kiepski wybór.”\n\n“Żeby przejechać tę drogę, wszyscy przestrzegają tych samych zasad. Tak czy owak, ta autostrada jest dla wszystkich.”\n\n“Daję słowo, takiego kombinowania bóg ruchu drogowego nie wybaczy.”\n\nI gdy zjeżdżaliśmy w boczną dróżkę, musiałem długo znosić to spojrzenie wbite w moje plecy.

## Wydarzenie interaktywne [902003]: 902003 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

510. [Wydarzenie [902003] — opis] 울음소리가 잿빛 황야를 울린다.\n멀리서 거대하고 울렁이는 안개가 스멀스멀 밀려온다.\n\n그것은 마치 인간의 형상과도 같다.\n혹은 망령이나 귀신이 형태를 갖춘 모습 같기도 하다.\n\n절규하듯 벌려진 입이 끝없이 검다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902003].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Wydarzenie [902003] — opcja 1 — opcja wyboru] 안개 속으로 걸어 들어 간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902003].options[#0].message
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Wydarzenie [902003] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902003].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Lust Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift
513. [Wydarzenie [902003] — opcja 2 — opcja wyboru] 안개의 눈을 바라본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902003].options[#1].message
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [902005]: 902005 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

514. [Wydarzenie [902005] — opis] 곡소리가 숲을 메운다.\n무엇이 서러워서 저렇게 목놓아 우는 걸까.\n\n숲의 가운데에 관이 하나 놓여있다.\n그 무엇이더라도 부디 관에서 나오지\n말아 달라는 듯 여러 끈이 동여매져 있다.\n\n하지만 관은 덜컹거리고 끼익거린다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902005].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Wydarzenie [902005] — opcja 1 — opcja wyboru] 관을 연다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902005].options[#0].message
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Wydarzenie [902005] — opcja 1 — podpowiedź efektu] 분노 · 탐식 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902005].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Gluttony Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift
517. [Wydarzenie [902005] — opcja 2 — opcja wyboru] 그대로 둔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902005].options[#1].message
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [902006]: 902006 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

518. [Wydarzenie [902006] — opis] '당신은 누구시길래 이곳까지 왔소?'\n\n종이가 바스락거리며 말을 건다.\n\n'안 그래도 급한 일거리가 있었는데,\n마침 잘됐군. 이 일을 맡아 주지 않겠소?'\n\n종이가 내민 종이에는 요란한 글자들이 쓰여있다.\n안타깝게도 나는 전혀 알아채지 못할 선과 점들이다.\n\n'어떻소? 해보지 않겠소?'
   źródło: ActionEvents_Mirror.json :: dataList[id=902006].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Wydarzenie [902006] — opcja 1 — opcja wyboru] 고개를 끄덕인다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902006].options[#0].message
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Wydarzenie [902006] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents_Mirror.json :: dataList[id=902006].options[#1].message
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Wydarzenie [902006] — opcja 2 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902006].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Sloth Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift

## Wydarzenie interaktywne [901100]: 901100 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

522. [Wydarzenie [901100] — opis] 달그락거리는 소리와 함께, 벽돌들이 맞물려 돌아간다.\n\n주변에 있는 토우들이 바치는 제물을 받을 때마다, 그것의 형태가 변해간다.\n\n벽돌이 천천히 회전하거나, 붉은 살점들이 수축하고 팽창하기도 한다.\n\n끝없이 뒤틀려가는 그것에서 무언가 떨어지는 소리가 들린다.\n\n벽돌 중 하나가, 변화 끝에 맞물리지 못하고 바닥에 나뒹굴고 있다.\n\n공물을 바치던 토우들도 당황했는지, 움직임을 멈추고 그것을 바라본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The blocks are turning, interlocking and noisily grinding against one another.\n\nThe entity changes shape with every offering from surrounding clay dolls.\n\nSometimes its blocks rotate, and sometimes chunks of its red flesh shrink and stretch.\n\nSomething falls to the ground from its endlessly distorting form.\n\nOne of its blocks fell out of place, pushed out amidst the constant change.\n\nEven the clay dolls stop making their offerings, confused. They stare at the block.
   PL: Z klekotem cegły zazębiają się i obracają.\n\nZa każdym razem, gdy przyjmuje ofiarę od otaczających go glinianych lalek, to coś zmienia kształt.\n\nCegły powoli się obracają, a czerwone strzępy mięsa kurczą się i rozszerzają.\n\nZ tego czegoś, bez końca się wykrzywiającego, coś spada z łoskotem.\n\nJedna z cegieł po kolejnej przemianie nie trafiła na swoje miejsce i toczy się po ziemi.\n\nGliniane lalki, które składały dary, chyba też są zaskoczone: zastygają i wpatrują się w nią.
523. [Wydarzenie [901100] — opcja 1 — opcja wyboru] 벽돌을 줍는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].options[#0].message
   limit: do 120 znaków
   EN: Pick up the block.
   PL: Podnieść cegłę.
524. [Wydarzenie [901100] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Lust Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
525. [Wydarzenie [901100] — opcja 2 — opcja wyboru] 벽돌을 줍지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].options[#1].message
   limit: do 120 znaków
   EN: Don't pick up the block.
   PL: Nie podnosić cegły.
526. [Wydarzenie [901100] — opcja 2 — wariant 1 — rezultat wyboru] 흉흉한 기세로 움직이는 그것에게 다가갈 이유는 없다.\n떨어진 벽돌을 뒤로 하고, 다른 길로 나아갔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No need to get so up close and personal with this monstrous thing.\nWe leave the block on the ground and vacate to find a different path.
   PL: Nie ma powodu zbliżać się do czegoś, co porusza się tak złowrogo.\nZostawiliśmy cegłę i poszliśmy inną drogą.

## Wydarzenie interaktywne [901101]: 901101 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

527. [Wydarzenie [901101] — opis] 번개가 내리치는 곳에서 천둥과 같은 울음소리가 들려온다.\n\n그곳에는 등에 수많은 전봇대가 돋아난, 여러 개의 머리를 가진 개가 있다.\n\n크기가 제각각인 모든 전봇대가 보랏빛 섬락을 내뿜고 있다.\n\n개는 아직 우리가 가까이 왔다는 걸 눈치채지 못한 것 같다.\n\n연결된 전선을 끊고, 가져갈 수 있을지도 모른다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A thunderous howl booms from where lightning strikes.\n\nThere lies a hound with numerous heads; multiple telepoles are protruding from its back.\n\nI can see violet flashovers sparking from all of them, though they were all of differing sizes.\n\nThe hound hasn't noticed our approach just yet.\n\nMaybe we can take one of them if we sever its wire.
   PL: Tam, gdzie biją pioruny, rozlega się wycie podobne do grzmotu.\n\nStoi tam pies o wielu głowach, z grzbietu którego wyrasta mnóstwo słupów telegraficznych.\n\nWszystkie słupy, każdy innej wielkości, sieją fioletowymi wyładowaniami.\n\nPies chyba jeszcze nie zauważył, że podeszliśmy.\n\nMoże da się przeciąć przewody i zabrać jeden ze słupów.
528. [Wydarzenie [901101] — opcja 1 — opcja wyboru] 작은 전봇대 하나를 챙긴다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#0].message
   limit: do 120 znaków
   EN: Take a small telepole.
   PL: Zabrać jeden mały słup.
529. [Wydarzenie [901101] — opcja 1 — podpowiedź efektu] 오만 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)
530. [Wydarzenie [901101] — opcja 2 — opcja wyboru] 모든 전봇대를 뽑아본다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#1].message
   limit: do 120 znaków
   EN: Yank out all of its telepoles.
   PL: Spróbować powyrywać wszystkie słupy.
531. [Wydarzenie [901101] — opcja 2 — podpowiedź efektu] 전투 승리 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#1].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Charge E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Ładunek)
532. [Wydarzenie [901101] — opcja 2 — wariant 1 — rezultat wyboru] 눈에 보이는 모든 전봇대를 뽑아보자고 지시했다.\n\n몇 개의 전봇대를 뽑거나, 쓰러뜨렸을까.\n\n얌전하던 개가 자리에서 일어서며 천둥과도 같은 울음을 다시 터트렸다.\n\n아무래도 전투는 피할 수 없을 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#1].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I told the Sinners to yank out every telepole they see.\n\nThey must've been pulling out its telepoles for a while now...\n\nThe docile hound suddenly jumps to its feet and cries, its howl like a thunder.\n\nLooks like we're going to have to fight our way through.
   PL: Kazałem powyrywać wszystkie słupy, jakie tylko widać.\n\nIle ich zdążyliśmy wyrwać albo przewrócić?\n\nSpokojny dotąd pies podnosi się i znów wydaje wycie podobne do grzmotu.\n\nWalki chyba nie da się uniknąć.

## Wydarzenie interaktywne [901102]: 901102 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

533. [Wydarzenie [901102] — opis] 끼릭거리는 쇳소리, 쾅쾅거리는 프레스 소리가 주변에서 들려온다.\n\n소음을 따라 고개를 돌려보면, 플라스틱 장난감처럼 생긴 공장이 있다.\n\n무엇을 생산하는지 알 수 없는 공장은, 연기를 내뿜으며 바삐 돌아간다.\n\n그러던 중, 공장 안쪽에서 거대한 팔각 나사 하나가 밖으로 굴러나왔다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This place is brimming with the high-pitched screech of metals and industrial machine hammers slamming into something.\n\nFollowing the clamor led us to what looks like a plastic toy model of a factory.\n\nThis smoke-fuming factory of mysterious products churns on and on.\n\nA large octagonal screw tumbles out of the factory.
   PL: Dokoła rozlega się zgrzyt metalu i łomot pras.\n\nGdy odwrócić głowę za hałasem, widać fabrykę, która wygląda jak plastikowa zabawka.\n\nFabryka, nie wiadomo co produkująca, pracuje pełną parą, buchając dymem.\n\nW pewnej chwili z jej wnętrza wytoczyła się ogromna ośmiokątna śruba.
534. [Wydarzenie [901102] — opcja 1 — opcja wyboru] 주워간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#0].message
   limit: do 120 znaków
   EN: Take it.
   PL: Zabrać.
535. [Wydarzenie [901102] — opcja 1 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#0].messageDesc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Wydarzenie [901102] — opcja 1 — wariant 1 — rezultat wyboru] 수감자들과 함께 거대한 팔각 나사를 주웠다.\n\n천천히 멀어짐에도 공장에선 아무런 반응도 없다.\n\n마치 그 나사는 우리에게 필요하지 않다는 듯, 공장은 이전과 다를 바 없이 돌아간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#0].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We picked up the massive octagonal screw.\n\nThere's no reaction from the factory even as we get further and further away.\n\nIt continues to churn and spew fumes as though to say that it has no need of the screw.
   PL: Razem z Grzesznikami podnieśliśmy ogromną ośmiokątną śrubę.\n\nPowoli się oddalamy, ale fabryka nie reaguje.\n\nJakby chciała powiedzieć, że ta śruba nie jest jej potrzebna, pracuje tak samo jak przedtem.
537. [Wydarzenie [901102] — opcja 2 — opcja wyboru] 줍지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#1].message
   limit: do 120 znaków
   EN: Leave it there.
   PL: Nie zabierać.
538. [Wydarzenie [901102] — opcja 2 — wariant 1 — rezultat wyboru] 가만히 지켜보자, 나사는 다시 공장 안으로 들어갔다.\n\n나사는 공장의 부품이었을까, 아니면 공장에서 생산하던 물품이었을까.\n\n그것은 알 수 없지만, 들려오는 쇳소리가 조금 더 정교해진 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#1].result[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We stood there for a while, waiting to see what might happen. The screw eventually rolled its way back into the factory.\n\nWas it a part of the factory, or was it the very thing that the factory produces?\n\nThough there was no way for us to know for sure, I could tell that the metallic noises coming from the factory sounded a tad more coordinated.
   PL: Gdy tylko się przyglądaliśmy, śruba wtoczyła się z powrotem do fabryki.\n\nCzy była częścią fabryki, czy wyrobem, który fabryka produkowała?\n\nTego nie wiadomo, ale dobiegający zgrzyt metalu brzmi jakby odrobinę precyzyjniej.
539. [Wydarzenie [901102] — opcja 3 — opcja wyboru] 나사를 공장 안으로 던진다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#2].message
   limit: do 120 znaków
   EN: Throw the screw into the factory.
   PL: Wrzucić śrubę do fabryki.
540. [Wydarzenie [901102] — opcja 3 — podpowiedź efektu] 전투 승리 시, 충전 E.G.O GIFT · 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#2].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Charge E.G.O Gift and a Tremor E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Ładunek) i E.G.O Gift (Drżenie)
541. [Wydarzenie [901102] — opcja 3 — wariant 1 — rezultat wyboru] 수감자들과 함께 거대한 팔각 나사를 주웠지만, 쓸 곳이 마땅치 않다.\n\n다시 안쪽으로 나사를 던져주자, 깡하고 쇠에 부딪히는 소리가 들렸고…\n\n잠시 후, 요란한 소리와 함께 무언가 공장 안에서 튀어나왔다.\n\n'비상! 비상! 방해하면? 응징한다!!'
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#2].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We picked up the massive octagonal screw, but it doesn't seem to be particularly useful.\n\nI tossed it back inside, and it clanged harshly against a metal object.\n\nAfter a brief pause, something bursts out from within the factory with a deafening crash.\n\n"WArNiNG! WaRniNG! InTerFEre?! ReTaLiATe!"
   PL: Razem z Grzesznikami podnieśliśmy ogromną ośmiokątną śrubę, ale nie bardzo jest do czego jej użyć.\n\nGdy wrzuciliśmy ją z powrotem do środka, rozległ się brzęk metalu o metal…\n\nChwilę później z hukiem coś wyskoczyło z fabryki.\n\n“Alarm! Alarm! Przeszkadzasz? Kara!!”

## Wydarzenie interaktywne [901103]: 901103 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

542. [Wydarzenie [901103] — opis] 인적이 끊긴 여관.\n\n아무도 없는 부엌에서 고소한 스튜 냄새가 흘러나온다.\n\n냄새를 따라 들어가면, 안에는 솥 처럼 생긴 머리를 가진 도마뱀이 웅크리고 있다.\n\n머리 안에는 뜨거운 불과 함께 작은 솥 하나가 걸려있다.\n\n안에 무엇이 들어갔는지 알 수 없을 정도로 고아진 스튜가 솥 안에서 펄펄 끓는 중이다.\n\n스튜를 어떻게 할지 고민하고 있을 때, 솥 아래에서 목소리가 들려왔다.\n\n일렁이는 화롯불이 말을 걸어왔다.\n\n'이곳엔 더 이상 스튜를 먹을 사람이 없어.'\n'솥을 꺼내줬으면 해.'
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A forsaken tavern.\n\nWarm, hearty aroma of stew wafts from the empty kitchen.\n\nFollowing the trail of that delicious scent leads us to a coiling lizard with a head not unlike a cauldron.\n\nWithin its head is a hotly roaring fire and a modest cauldron dangling from above it.\n\nAncient stew boils vigorously from within the cauldron. It's been boiling for so long that it's become impossible to tell what the original ingredients may have been.\n\nAs I stood there wondering what must be done with this stew, a voice echoes from underneath the cauldron.\n\nThere lies a sentient hearthflame, speaking to us.\n\n'There isn't anyone left here to enjoy the stew.'\n'Would ya mind removing the cauldron?'
   PL: Opustoszała gospoda.\n\nZ pustej kuchni płynie smakowity zapach gulaszu.\n\nGdy pójść za zapachem, w środku widać skuloną jaszczurkę z głową w kształcie kotła.\n\nW tej głowie, nad gorącym ogniem, wisi mały kociołek.\n\nW kociołku bulgocze gulasz, wygotowany tak długo, że nie sposób odgadnąć, co do niego wrzucono.\n\nGdy zastanawiałem się, co zrobić z gulaszem, spod kociołka dobiegł głos.\n\nOdezwał się chybotliwy ogień paleniska.\n\n“Nie ma już tu nikogo, kto by jadł gulasz.”\n“Chciałbym, żebyście wyjęli kociołek.”
543. [Wydarzenie [901103] — opcja 1 — opcja wyboru] 스튜를 먹어 치운다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#0].message
   limit: do 120 znaków
   EN: Gobble up the stew.
   PL: Zjeść cały gulasz.
544. [Wydarzenie [901103] — opcja 1 — wariant 1 — rezultat wyboru] 솥을 꺼내기엔 너무 무겁고 뜨거워 보인다.\n\n수감자들과 상의 끝에, 스튜를 먹어 치우기로 했다.\n\n수감자들이 말하길 삶은 고기와 정체를 알 수 없는 야채 맛이 난다고 한다.\n\n스튜는 평범하게 맛있었던 모양이다.\n\n화롯불도 만족했는지, 더 이상 말을 걸어오지 않는다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#0].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The cauldron looks too heavy and hot for us to move, let alone touch.\n\nA discussion with the Sinners led to the conclusion that we would all rather try the stew instead.\n\nAccording to the Sinners, the stew tasted of... stewed meat and mysterious veggies.\n\nClearly, it was pretty delicious, if a bit mundane.\n\nThe hearthflame falls silent as well, apparently satisfied.
   PL: Kociołek wygląda na zbyt ciężki i gorący, żeby go wyjąć.\n\nPo naradzie z Grzesznikami postanowiliśmy zjeść gulasz.\n\nGrzesznicy mówią, że smakuje gotowanym mięsem i nie wiadomo jakimi warzywami.\n\nGulasz był chyba po prostu smaczny.\n\nOgień paleniska chyba też jest zadowolony, bo więcej się nie odzywa.
545. [Wydarzenie [901103] — opcja 2 — opcja wyboru] 솥을 빼낸다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#1].message
   limit: do 120 znaków
   EN: Take the cauldron.
   PL: Wyjąć kociołek.
546. [Wydarzenie [901103] — opcja 2 — podpowiedź efektu] 분노 · 색욕 유리 판정 진행 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Lust Advantage check to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza): otrzymujesz E.G.O Gift (Oparzenie)
547. [Wydarzenie [901103] — opcja 3 — opcja wyboru] 화롯불을 데려간다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#2].message
   limit: do 120 znaków
   EN: Take the hearthflame.
   PL: Zabrać ogień paleniska.
548. [Wydarzenie [901103] — opcja 3 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#2].messageDesc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Wydarzenie [901103] — opcja 3 — wariant 1 — rezultat wyboru] 솥이나 스튜보다는 말하는 불꽃이 더 귀중한 것 아닐까?\n\n수감자들과 상의한 뒤, 화롯불을 데려가기로 했다.\n\n'응? 나, 나를 데려간다고? 왜?'\n'왜, 왜 데려가는 거야?'\n\n불꽃은 연신 의문을 표했지만, 마땅한 답을 주진 못했다.\n생각해보면 대답해도 째깍거리는 소리 밖에 들리지 않았을 것 같다.\n별다른 말 없이 걸음을 서두르자, 화롯불도 조용해졌다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#2].result[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cauldron... stew... all of that pales in comparison to a hearthflame that can speak.\n\nAfter a discussion with the Sinners, I decided to take the hearthflame.\n\n'Wha? Y-you're taking me? Huh? Why?'\n'What the hell— Why are you taking <i>me</i>?'\n\nThe astonished hearthflame continued to express its confusion, but I didn't really have an answer to give it, either.\nIt wasn't like it could understand what I was saying, given that I can communicate only in ticks and tocks...\nI continued to walk away in hurried steps without answering its questions, and the hearthflame soon fell silent as well.
   PL: Czy mówiący płomień nie jest cenniejszy niż kociołek czy gulasz?\n\nPo naradzie z Grzesznikami postanowiłem zabrać ogień paleniska.\n\n“Co? M-mnie zabieracie? Czemu?”\n“C-czemu mnie zabieracie?”\n\nPłomień raz po raz dopytywał, ale nie potrafiłem dać mu sensownej odpowiedzi.\nZresztą nawet gdybym odpowiedział, usłyszałby pewnie tylko tykanie.\nGdy bez słowa przyspieszyłem kroku, ogień paleniska też ucichł.

## Wydarzenie interaktywne [901104]: 901104 (ActionEvents_Mirror)
- plik gry: `ActionEvents_Mirror.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

550. [Wydarzenie [901104] — opis] 움푹 패인 땅에 물이 잔뜩 고여있다.\n\n그곳에는 무언가가 연신 파문을 일으키고 있다.\n\n가까이 다가가면, 얕은 웅덩이에서 헤엄치는 목이 없는 물고기가 보인다.\n\n목이 없음에도 물고기는 생기 넘치는 몸짓으로 물을 찰박거린다.\n\n그것은 고통에 의한 발버둥일까.\n\n아니면, 그저 물을 만나 신난 몸짓에 불과할까.
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is an indent on the earth, filled with water.\n\nSomething that lies within is constantly making ripples on its surface.\n\nA closer approach revealed a headless fish swimming in that shallow puddle.\n\nIts splashing movements are spirited, despite the glaring lack of a head.\n\nIs it twisting its body from pain?\n\nOr is it merely glad to be swimming in water?
   PL: W zagłębieniu w ziemi zebrało się mnóstwo wody.\n\nCoś raz po raz marszczy jej powierzchnię.\n\nGdy podejść bliżej, widać rybę bez szyi pływającą w płytkiej kałuży.\n\nMimo braku szyi ryba żwawo chlapie wodą.\n\nCzy to rzucanie się z bólu?\n\nA może tylko radosne pląsy na widok wody?
551. [Wydarzenie [901104] — opcja 1 — opcja wyboru] 같이 찰박댄다
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#0].message
   limit: do 120 znaków
   EN: Splash around together.
   PL: Chlapać razem z nią
552. [Wydarzenie [901104] — opcja 1 — wariant 1 — rezultat wyboru] 물웅덩이에 엎드려 물고기를 따라 찰박거렸다.\n\n몇몇 수감자들도 함께 찰박거렸다.\n\n어쩐지 조금 기분이 나아진 것 같다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#0].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I fell chest-first into the puddle and splashed around with the fish.\n\nSome Sinners joined in and splashed around together.\n\nWe all felt a little better, for some reason.
   PL: Położyłem się na brzuchu w kałuży i chlapałem razem z rybą.\n\nKilku Grzeszników też chlapało z nami.\n\nJakoś trochę poprawił mi się humor.
553. [Wydarzenie [901104] — opcja 2 — opcja wyboru] 주머니를 터트려본다
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#1].message
   limit: do 120 znaków
   EN: Pop its sac.
   PL: Spróbować przekłuć worek
554. [Wydarzenie [901104] — opcja 2 — podpowiedź efektu] 전투 승리 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#1].messageDesc
   limit: do 120 znaków
   EN: Win the battle to earn a Bleed E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Krwawienie)
555. [Wydarzenie [901104] — opcja 2 — wariant 1 — rezultat wyboru] 피가 고인 저 주머니가 물고기를 고통스럽게 하는 것 같다.\n\n안에 잔뜩 고인 피를 빼내 주면, 더 기분 좋게 찰박거릴 수 있지 않을까?\n\n수감자들에게 피주머니를 터트리라고 명령하자, 물고기는 분노한 듯 우리에게 다가온다.\n\n아무래도 물 위에서 찰박대는 것과 피주머니는 관련이 없었던 모양이다.
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#1].result[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The blood-filled sac of that fish must be causing it pain.\n\nPerhaps it can splash around more comfortably without that big sac of blood weighing it down?\n\nI ask the Sinners to pop its blood sac, but the fish turns aggressive and advances toward us upon hearing my order.\n\nAll that splashing around most likely had little to do with its blood sac.
   PL: Ten worek pełen krwi chyba sprawia rybie ból.\n\nGdyby spuścić z niego krew, może chlapałaby z większą radością?\n\nGdy kazałem Grzesznikom przekłuć worek z krwią, ryba ruszyła na nas, jakby rozwścieczona.\n\nChlapanie w wodzie najwyraźniej nie miało nic wspólnego z workiem krwi.

## Wydarzenie interaktywne [901054]: 901054 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

556. [Wydarzenie [901054] — opis] 철-컥 철-컥\n\n눅진한 태엽 소리가 메아리처럼 들려온다.\n\n기계가 맞물리는 소리이기도 하면서 흐르는 물이 부딪히는 소리이기도 하다.\n\n힘없이 고개를 숙인 오리가 우리 앞에 서 있다.\n\n태엽 소리는 힘찼지만 토끼는 힘이 없다.\n\n아니, 이건 오리가 맞는 것일까.\n\n토끼가 말한다.\n\n'당신 눈에는 내가 무엇으로 보일까?'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901054].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Whirr-clink. Whirr-clink.\n\nSounds of sticky, oily clockwork echoes.\n\nIt is the sound of each cog indents clicking into each other. It is the sound of flowing streams of water conjoining.\n\nA tired, downcast duck stands before you.\n\nThe clockwork whirrs vigorously, but the rabbit appears weary.\n\n... No, perhaps this is a duck.\n\nThe Rabbit asks.\n\n'What am I, in your eyes?'
   PL: Klik-klak, klik-klak\n\nLepki terkot sprężyny niesie się echem.\n\nTo zarazem odgłos zazębiających się trybów i plusk płynącej wody.\n\nPrzed nami stoi kaczka z bezsilnie zwieszoną głową.\n\nSprężyna terkocze raźno, ale królik jest bez sił.\n\nNie, czy to aby na pewno kaczka?\n\nKrólik mówi:\n\n“Czym jestem w twoich oczach?”
557. [Wydarzenie [901054] — opcja 1 — opcja wyboru] 오리다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901054].options[#0].message
   limit: do 120 znaków
   EN: A duck.
   PL: To kaczka.
558. [Wydarzenie [901054] — opcja 2 — opcja wyboru] 토끼다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901054].options[#1].message
   limit: do 120 znaków
   EN: A rabbit.
   PL: To królik.
559. [Wydarzenie [901054] — opcja 2 — podpowiedź efektu] 나태 · 질투 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901054].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Envy Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

## Wydarzenie interaktywne [901058]: 901058 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

560. [Wydarzenie [901058] — opis] '어떻게 생각해?'\n\n공중에 떠 있는 조각이 말을 걸어온다.\n\n'궤도를 따라 도는 것들 말이야.'\n\n'힘에 이끌려서 묶여 있는 거잖아.'\n\n조각은 요란하게 회전하는 띠, 그리고 느리게 회전하는 띠들을 두르고 있다.\n\n'하지만 나도 좋아서 묶어 두는 건 아니야.'\n\n'오히려 내게 들러붙은 것들이니까.'\n\n'네가 볼 때는 어때?'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'What do you think?'\n\nThe shard, suspended in air, asks.\n\n'Those things revolving along the track.'\n\n'They're bound by an unseen force, aren't they?'\n\nThe shard is surrounded by two different types of tracks. Some rotate wildly, while some do so gently.\n\n'But I'm not binding them here because I want to.'\n\n'They're stuck to me, you see.'\n\n'What do you think?'
   PL: “Co o tym myślisz?”\n\nZagaduje mnie unoszący się w powietrzu odłamek.\n\n“O tych, co krążą po orbitach.”\n\n“Przecież to siła je przyciąga i trzyma na uwięzi.”\n\nOdłamek otaczają pierścienie: jedne wirują jak szalone, inne obracają się powoli.\n\n“Ale ja wcale nie trzymam ich przy sobie, bo mi się to podoba.”\n\n“To raczej one się do mnie przyczepiły.”\n\n“Jak ty to widzisz?”
561. [Wydarzenie [901058] — opcja 1 — opcja wyboru] 묶여 있는 것들이 불쌍하다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#0].message
   limit: do 120 znaków
   EN: I pity the ones that are bound.
   PL: Żal mi tych, które są na uwięzi.
562. [Wydarzenie [901058] — opcja 1 — podpowiedź efektu] 탐식 · 분노 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Wrath Advantage check. Pass to level up currently deployed Identities
   PL: Test z ułatwieniem (Obżarstwo · Gniew). Sukces: poziom Tożsamości w składzie rośnie
563. [Wydarzenie [901058] — opcja 2 — opcja wyboru] 묶여져버린 것이 불쌍하다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#1].message
   limit: do 120 znaków
   EN: I pity the one that binds.
   PL: Żal mi tego, co samo zostało spętane.
564. [Wydarzenie [901058] — opcja 2 — podpowiedź efektu] 탐식 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [901061]: 901061 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

565. [Wydarzenie [901061] — opis] 이곳은 마치 거대한 쓰레기장 같다.\n\n모든 쓰레기들이 모이고, 버려지고, 태워진다.\n\n다른 점이 있다면 이 쓰레기장에 있는 건 오로지 뼈뿐이라는 것이다.\n\n사람의 뼈 짐승의 뼈 그것도 아닌 어떤 것의 뼈\n\n그 모든 뼈가 이곳에 모인다.\n\n무더기 속에 목소리가 들려오지만 너무도 희미한 탓에 구별이 가지 않는다
   źródło: ActionEvents_Mirror3.json :: dataList[id=901061].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This place is like a giant scrapyard.\n\nAll kinds of refuse find their way here, only to be burned.\n\nThe difference is that this scrapyard collects nothing but bones.\n\nHuman bones beast bones and the bones of something that is neither human nor beast\n\nAll kinds of bones find their way here.\n\nA faint voice can be heard from the pile, but it is too feeble to be understood.
   PL: To miejsce przypomina ogromne wysypisko.\n\nWszystkie odpadki trafiają tutaj, zostają porzucone i spalone.\n\nZ tą różnicą, że na tym wysypisku nie ma nic prócz kości.\n\nKości ludzkie kości zwierzęce kości czegoś, co nie jest ani jednym, ani drugim\n\nWszystkie kości trafiają właśnie tutaj.\n\nZ hałdy dobiega jakiś głos, ale tak nikły, że nie da się niczego rozróżnić
566. [Wydarzenie [901061] — opcja 1 — opcja wyboru] 목소리의 위치를 찾는다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901061].options[#0].message
   limit: do 120 znaków
   EN: Search to find where the voice is coming from.
   PL: Odszukać, skąd dobiega głos.
567. [Wydarzenie [901061] — opcja 1 — podpowiedź efektu] 우울 · 탐식 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901061].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Gluttony Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)
568. [Wydarzenie [901061] — opcja 2 — opcja wyboru] 무시하고 계속 걸어간다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901061].options[#1].message
   limit: do 120 znaków
   EN: Ignore the voice. Keep going.
   PL: Zignorować go i iść dalej.

## Wydarzenie interaktywne [901066]: 901066 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

569. [Wydarzenie [901066] — opis] 쉬이익-칙\n\n쉬이익-칙\n\n불길한 소리를 내쉬는 해골이 놓여있다.\n\n그 척추 안에 누군가의 그림자가 보인다.\n\n저자의 숨소리일까.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shhhh-chk.\n\nShhhh-chk.\n\nThere is a skeleton, making ominous, labored noises.\n\nThere is a shadow of somebody in its spine.\n\nDoes the shadow breathe, one must ponder.
   PL: Szszsz-czk\n\nSzszsz-czk\n\nLeży tu szkielet, który wydaje złowieszcze odgłosy.\n\nW jego kręgosłupie widać czyjś cień.\n\nCzy to ten ktoś tak oddycha?
570. [Wydarzenie [901066] — opcja 1 — opcja wyboru] 바닥에 놓여져있는 호흡기를 입에 물어준다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].options[#0].message
   limit: do 120 znaków
   EN: Pick up a respirator and put it in its mouth.
   PL: Włożyć mu do ust respirator leżący na ziemi.
571. [Wydarzenie [901066] — opcja 1 — podpowiedź efektu] 오만 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)
572. [Wydarzenie [901066] — opcja 2 — opcja wyboru] 그저 지켜본다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].options[#1].message
   limit: do 120 znaków
   EN: Watch.
   PL: Po prostu patrzeć.
573. [Wydarzenie [901066] — opcja 2 — wariant 1 — rezultat wyboru] 해골 안에 보였던 그 그림자는 그저 미련이었을 뿐.\n\n원망도 뉘우침도 아무런 소용이 없으니, 그저 조용히 사라질 뿐.\n\n어느덧 남은 건 텅 빈 해골이었다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].options[#1].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The shadow in the skull was nothing but a lingering feeling.\n\nResentment. Penance. All of it, to no avail. So it fades away in silence.\n\nAll that remains is a hollow skull.
   PL: Cień w szkielecie był tylko żalem za tym, co minęło.\n\nSkoro ani uraza, ani skrucha na nic się nie zdadzą, pozostaje mu tylko cicho zniknąć.\n\nNim się obejrzałem, został tylko pusty szkielet.

## Wydarzenie interaktywne [901068]: 901068 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

574. [Wydarzenie [901068] — opis] 화려한 의자에 묶여 있는 존재가 있다.\n\n근엄하게 이쪽을 바라보는 것 같다.\n\n계속해서 뭔가를 말해보려 하지만 그 입은 묶여 있다.\n\n의자에 앉은 왕은 몸을 비틀며 다가오려 하지만… 이내 묶인 것에 의해 끌려 들어가 버린다.\n\n아름다운 붉은 색을 띄고 있지만, 잔인하게 끌어당기는 원단. 이것은…
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is an entity bound to an extravagantly ornamented chair.\n\nIt appears as though the entity is shooting a stern glare this way.\n\nIt tries to say something... but its mouth is bound.\n\nThe King on the throne twists and thrashes, trying to approach... but the things that bind drags him away.\n\nThe beautiful yet cruel crimson strips of fabric. They pull mercilessly. They are...
   PL: Na wystawnym krześle siedzi przywiązana istota.\n\nZdaje się z powagą patrzeć w naszą stronę.\n\nWciąż próbuje coś powiedzieć, ale ma związane usta.\n\nKról na krześle wije się, chcąc podejść bliżej… lecz zaraz to, co go krępuje, wciąga go z powrotem.\n\nTkanina o pięknej czerwonej barwie, a jednak bezlitośnie go przyciągająca. To…
575. [Wydarzenie [901068] — opcja 1 — opcja wyboru] 이것은 붕대이다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#0].message
   limit: do 120 znaków
   EN: ... Bandages.
   PL: To bandaże.
576. [Wydarzenie [901068] — opcja 1 — podpowiedź efektu] 오만 · 분노 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Wrath Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
577. [Wydarzenie [901068] — opcja 2 — opcja wyboru] 이것은 사슬이다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#1].message
   limit: do 120 znaków
   EN: ... Chains.
   PL: To łańcuchy.
578. [Wydarzenie [901068] — opcja 2 — podpowiedź efektu] 오만 · 질투 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#1].messageDesc
   limit: do 120 znaków
   EN: Pride & Envy Advantage check. Pass to level up currently deployed Identities.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: poziom Tożsamości w składzie rośnie

## Wydarzenie interaktywne [901069]: 901069 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

579. [Wydarzenie [901069] — opis] 육중한 돌들이 긁히는 소리가 들린다.\n\n손바닥이라고 생각했던 그것은 검은색 돌들로 이뤄져 있다.\n\n손바닥에 달린 손가락의 끝에는 또 다른 손바닥과 손가락이 달려있다.\n\n그 끝의 끝에 있는 손바닥을 내게 내민다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901069].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sounds of heavy rocks scraping against each other.\n\nWhat looked like palms are made of black rocks.\n\nAt the tip of the fingers attached to the palms are smaller palms and smaller fingers.\n\nIt reaches out with the hand of the hand.
   PL: Słychać zgrzyt ciężkich kamieni.\n\nTo, co wziąłem za dłoń, składa się z czarnych kamieni.\n\nNa końcach palców tej dłoni wyrastają kolejne dłonie i palce.\n\nWyciąga do mnie dłoń z samego końca tych końców.
580. [Wydarzenie [901069] — opcja 1 — opcja wyboru] 악수를 한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901069].options[#0].message
   limit: do 120 znaków
   EN: Shake hands.
   PL: Uścisnąć dłoń.
581. [Wydarzenie [901069] — opcja 2 — opcja wyboru] 손을 뿌리친다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901069].options[#1].message
   limit: do 120 znaków
   EN: Push the hand away.
   PL: Odtrącić rękę.
582. [Wydarzenie [901069] — opcja 2 — podpowiedź efektu] 오만 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901069].options[#1].messageDesc
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [901073]: 901073 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

583. [Wydarzenie [901073] — opis] 목소리가 말한다.\n\n'맞아, 바다 깊은 곳은 어두워.'\n\n'하지만 그 어둠 끝에 다다르면 빛이 있어.'\n\n'그곳에 어둠에서 빛을 내는 것들이 있으니까.'\n\n'그곳으로 가자.'\n\n'우리는 가장 어두운 곳에서 가장 밝게 빛나는 거야.'\n\n'우리는 버려졌지만 모두 꿈이 있었잖아, 기억 하지?'\n\n'자, 그 꿈을 이루러 깊이깊이 내려가자.'\n\n등에 박힌 형광등은 탁하게 점멸해 간다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The voice speaks.\n\n'Yes. The deep sea is a dark place.'\n\n'But at the end of that dark path is a light.'\n\n'Because there are things that shine in the dark there.'\n\n'Let's go there.'\n\n'And we'll shine brighter than anything in that dark place.'\n\n'We were all abandoned, yes. But we all had dreams, too. Remember?'\n\n'Well, let's make our dreams come true. Let's sink together into the depths.'\n\nThe dim fluorescent lights impaling the entity's back flicker.
   PL: Głos mówi:\n\n“Tak, w morskich głębinach jest ciemno.”\n\n“Ale na końcu tej ciemności jest światło.”\n\n“Bo są tam istoty, które świecą w mroku.”\n\n“Chodźmy tam.”\n\n“Zabłyśniemy najjaśniej w najciemniejszym miejscu.”\n\n“Porzucono nas, ale każdy z nas miał marzenia, pamiętasz?”\n\n“No to zejdźmy głęboko, głęboko, by je spełnić.”\n\nŚwietlówki wbite w jego grzbiet mrugają coraz mętniej.
584. [Wydarzenie [901073] — opcja 1 — opcja wyboru] 같이 내려간다고 한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#0].message
   limit: do 120 znaków
   EN: Say that you will sink together.
   PL: Powiedzieć, że zejdę razem z nim.
585. [Wydarzenie [901073] — opcja 1 — podpowiedź efektu] 나태 · 우울 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gloom Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)
586. [Wydarzenie [901073] — opcja 2 — opcja wyboru] 약해진 형광등을 고쳐준다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#1].message
   limit: do 120 znaków
   EN: Fix the entity's flickering fluorescent lights.
   PL: Naprawić słabnące świetlówki.
587. [Wydarzenie [901073] — opcja 2 — podpowiedź efektu] 나태 · 질투 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Envy Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)
588. [Wydarzenie [901073] — opcja 3 — opcja wyboru] 형광등을 뽑는다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#2].message
   limit: do 120 znaków
   EN: Yank out the fluorescent lights.
   PL: Wyrwać świetlówki.
589. [Wydarzenie [901073] — opcja 3 — podpowiedź efektu] 전투 승리 시, 파열 E.G.O GIFT · 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#2].messageDesc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Wydarzenie [901073] — opcja 3 — wariant 1 — rezultat wyboru] '안 돼. 아직 목적지에 다다르지 못했어.'\n'그것들은 아직 더 반짝일 수 있어.'\n'모든 힘을 다하고 꺼질 때까지, 그건 더 빛나야 해.'\n'돌려줘.'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#2].result[#0]
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'No. We're not there yet.'\n'They can still glimmer on.'\n'It must shine and shine down to its last flicker.'\n'Give it back.'
   PL: “Nie. Jeszcze nie dotarliśmy do celu.”\n“Wciąż mogą lśnić.”\n“Mają świecić, aż wyczerpią całą moc i zgasną.”\n“Oddaj je.”

## Wydarzenie interaktywne [901074]: 901074 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

591. [Wydarzenie [901074] — opis] 이곳은 오래된 나무로 만들어진 큰 저택의 복도.\n\n멀리서부터 나무판자가 삐걱거리는 소리가 들리며 무언가가 걸어온다.\n\n'제 주인님은 참 불쌍한 분이셨죠.'\n\n'저는 이 저택을 지키는 집사입니다.'\n\n'이곳엔 슬픈 일들이 많이 일어났어요.'\n\n'지금은 기억해 주는 자가 아무도 없기에, 저는 그 분의 초상화를 들고 다닌답니다.'\n\n'어떤가요, 잘 보이시나요?'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is a corridor of a large, wooden mansion. Its floorboards are ancient.\n\nYou can hear creaking noises approaching from a distance. Something walks in this direction.\n\n'My master had a very unfortunate life.'\n\n'I am the butler of this house.'\n\n'Sad, sad things happened here. Many sad things.'\n\n'I still carry with me my master's portrait because no one remembers them anymore.'\n\n'How is it? Can you see it well?'
   PL: To korytarz wielkiej rezydencji ze starego drewna.\n\nZ oddali słychać skrzypienie desek; coś nadchodzi.\n\n“Mój pan był doprawdy godny pożałowania.”\n\n“Jestem kamerdynerem, który strzeże tej rezydencji.”\n\n“Wydarzyło się tu wiele smutnych rzeczy.”\n\n“Teraz nikt już go nie pamięta, dlatego noszę ze sobą jego portret.”\n\n“I jak? Dobrze go widać?”
592. [Wydarzenie [901074] — opcja 1 — opcja wyboru] 보이지 않는다고 답한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#0].message
   limit: do 120 znaków
   EN: Say that you can't see it well.
   PL: Odpowiedzieć, że go nie widać.
593. [Wydarzenie [901074] — opcja 1 — podpowiedź efektu] 질투 · 오만 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy & Pride Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Pycha). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)
594. [Wydarzenie [901074] — opcja 2 — opcja wyboru] 잘 보인다고 답한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#1].message
   limit: do 120 znaków
   EN: Say that you can see it well.
   PL: Odpowiedzieć, że dobrze go widać.
595. [Wydarzenie [901074] — opcja 2 — podpowiedź efektu] 질투 · 나태 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#1].messageDesc
   limit: do 120 znaków
   EN: Envy & Sloth Advantage check. Pass to level up currently deployed Identities.
   PL: Test z ułatwieniem (Zazdrość · Lenistwo). Sukces: poziom Tożsamości w składzie rośnie
596. [Wydarzenie [901074] — opcja 3 — opcja wyboru] 먼지 때문에 안 보인다고 답한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#2].message
   limit: do 120 znaków
   EN: Say that it's too dusty to tell.
   PL: Odpowiedzieć, że przez kurz nic nie widać.
597. [Wydarzenie [901074] — opcja 3 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Oddech)

## Wydarzenie interaktywne [901084]: 901084 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

598. [Wydarzenie [901084] — opis] 한 쌍의 날개가 달린 거대한 대리석 조각상이 놓여 있다.\n\n자세히 보니 머리와 팔은 돌로 이뤄지지 않았다.\n\n대신 반투명한 빛으로 무언가의 형상을 이루듯 일렁인다.\n\n신기루와 같은 그 머리는 나팔을 불고 있으며 한 팔은 검을 쥐고 있다.\n\n무엇을 기리는 조각상일까.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is a massive, winged, marble statue.\n\nIts arms and the head are not made of stone, however.\n\nInstead, a translucent and solid light shimmers there.\n\nThe shimmering, mirage-like head is blowing a trumpet. One of its arms wields a blade.\n\nWhat could this statue be commemorating?
   PL: Stoi tu ogromny marmurowy posąg z parą skrzydeł.\n\nPrzy bliższym spojrzeniu widać, że głowa i ręce nie są z kamienia.\n\nZamiast nich faluje półprzezroczyste światło, jakby układało się w czyjś kształt.\n\nTa głowa, niczym fatamorgana, dmie w trąbę, a jedna z rąk dzierży miecz.\n\nCo upamiętnia ten posąg?
599. [Wydarzenie [901084] — opcja 1 — opcja wyboru] 조각상 앞에서 기도한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#0].message
   limit: do 120 znaków
   EN: Pray before the statue.
   PL: Pomodlić się przed posągiem.
600. [Wydarzenie [901084] — opcja 1 — podpowiedź efektu] 탐식 · 색욕 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Lust Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Cięcie)
601. [Wydarzenie [901084] — opcja 2 — opcja wyboru] 그 자리를 떠난다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#1].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść.
602. [Wydarzenie [901084] — opcja 2 — podpowiedź efektu] 탐식 · 분노 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Wrath Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Gniew). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [901085]: 901085 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

603. [Wydarzenie [901085] — opis] 씩씩거리며 숨을 흉포하게 몰아쉬는 소리가 들려온다.\n\n거대한 덩치를 가진 무언가가 온몸을 떨며 격한 숨소리를 내고 있다.\n\n그 근원이 분노인지 슬픔인진 알 겨를은 없다.\n\n'거기! 거기 누구야!'\n\n그것이 우리를 향해 말을 걸었다.\n\n'이것 좀 봐줘, 대체 여기에 뭐라고 쓰여 있는 거야?'\n\n그것은 눈을 볼 수 없어 보였고, 우리에게 작은 종이 한 장을 내밀었다.\n\n그 종이에는 어떤 것에 대한 비밀을 반드시 지켜야만 한다는 서류가 적혀있다.\n\n어느 환자에 대한 기록이다.\n\n'여기에 대체 뭐가 쓰여 있는 거지?'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someone is breathing heavily and angrily.\n\nA large, towering figure is trembling and shaking. Its breathing is labored.\n\nIt is unclear whether it was from wrath or sadness.\n\n'You! Who's there?!'\n\nThe figure talks to you.\n\n'Look at this. What the hell does it say here?'\n\nThe figure, shoving a piece of paper before you, appears to be blind. \n\nThe paper says that the secret about... something... must be kept.\n\nIt is a record of a certain patient.\n\n'Tell me. What does the paper say?'
   PL: Słychać gniewne, ciężkie sapanie.\n\nCoś o ogromnym cielsku trzęsie się całe i gwałtownie dyszy.\n\nNie ma czasu dociekać, czy to z gniewu, czy ze smutku.\n\n“Tam! Kto tam jest?!”\n\nTo coś odezwało się do nas.\n\n“Spójrz na to. Co tu, do diabła, jest napisane?”\n\nChyba nic nie widziało, bo podsunęło nam mały świstek papieru.\n\nTo dokument, który nakazuje bezwzględnie dochować pewnej tajemnicy.\n\nDotyczy jakiegoś pacjenta.\n\n“Co tu, do cholery, jest napisane?”
604. [Wydarzenie [901085] — opcja 1 — opcja wyboru] 사실대로 말한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#0].message
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Wydarzenie [901085] — opcja 1 — podpowiedź efektu] 우울 · 색욕 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Lust Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Żądza). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
606. [Wydarzenie [901085] — opcja 2 — opcja wyboru] 아무것도 아닌 서류라고 한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#1].message
   limit: do 120 znaków
   EN: Tell the figure that it's nothing.
   PL: Powiedzieć, że to nic ważnego.
607. [Wydarzenie [901085] — opcja 2 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Uderzenie)

## Wydarzenie interaktywne [901091]: 901091 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

608. [Wydarzenie [901091] — opis] 종이 울린다.\n\n이내 몇 번의 삐그덕거리는 소리가 들리더니,\n\n 다시 종이 울린다.\n\n시간을 알리는 그 종은 넘어질 듯 젖혀졌다가도 중심을 잡는다.\n\n중심을 잡을 때마다 망가진 종소리가 들려온다.\n\n다시 그것은 넘어질 듯 몸을 뒤로 젖힌다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The bell tolls.\n\nIt creaks a few times...\n\nAnd tolls again.\n\nThe bell tolls to tell the time. It swings all the way back, as though it's about to tip over... then balances itself again.\n\nEvery time it balances itself, the sound of a broken bell tolls.\n\nThe bell precariously swings back once again.
   PL: Dzwon bije.\n\nZaraz potem rozlega się kilka skrzypnięć,\n\ni dzwon znów bije.\n\nTen dzwon, który wybija godziny, odchyla się, jakby miał się przewrócić, a jednak łapie równowagę.\n\nZa każdym razem, gdy ją łapie, rozlega się zepsuty dźwięk dzwonu.\n\nZnów odchyla się do tyłu, jakby miał upaść.
609. [Wydarzenie [901091] — opcja 1 — opcja wyboru] 균형을 잡도록 도와준다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#0].message
   limit: do 120 znaków
   EN: Help the bell find balance.
   PL: Pomóc mu złapać równowagę.
610. [Wydarzenie [901091] — opcja 1 — podpowiedź efektu] 질투 · 탐식 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy & Gluttony Advantage check. Pass to level up currently deployed Identities.
   PL: Test z ułatwieniem (Zazdrość · Obżarstwo). Sukces: poziom Tożsamości w składzie rośnie
611. [Wydarzenie [901091] — opcja 2 — opcja wyboru] 더욱 젖혀버린다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#1].message
   limit: do 120 znaków
   EN: Push it further.
   PL: Odchylić go jeszcze mocniej.
612. [Wydarzenie [901091] — opcja 2 — podpowiedź efektu] 질투 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#1].messageDesc
   limit: do 120 znaków
   EN: Envy & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

## Wydarzenie interaktywne [901095]: 901095 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

613. [Wydarzenie [901095] — opis] 설산에는 얼어붙은 표지판이 세워져 있다.\n\n가까이 다가가니 이것은 표지판이 아니었다.\n\n그러나 표지판의 기능을 한다.\n\n굳어버린 시체들은 제각각의 팔로 어딘가를 가리키고 있다.\n\n이 팔들이 가리키는 곳에는 무엇이 있을까.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A lone signpost stands atop a snowy mountain.\n\nA closer inspection revealed that it was, in fact, not a signpost.\n\nYet it functions as a signpost.\n\nStiff corpses point to various directions with their frozen arms.\n\nWhat awaits at the end of the paths these fingers point to?
   PL: Na zaśnieżonej górze stoi zamarznięty drogowskaz.\n\nZ bliska okazuje się, że to wcale nie drogowskaz.\n\nA jednak pełni rolę drogowskazu.\n\nZesztywniałe zwłoki wskazują ramionami każde w inną stronę.\n\nCo czeka tam, dokąd wskazują te ramiona?
614. [Wydarzenie [901095] — opcja 1 — opcja wyboru] 터진 팔이 가리키는 북쪽으로.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#0].message
   limit: do 120 znaków
   EN: North, to where the burst-open arm points.
   PL: Na północ, dokąd wskazuje rozerwane ramię.
615. [Wydarzenie [901095] — opcja 1 — wariant 1 — rezultat wyboru] 잿더미가 된 마을이 나왔다.\n\n이곳에서 엄청난 폭발이 있었던 것 마냥 대부분의 건물들은 부서져 있다.\n\n몰려오는 눈보라 속에서는 탄 냄새가 섞여 나온다.\n\n재와 눈으로 덮인 하얀 폐허 속에서 눈에 띄는 오두막이 있다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#0].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the end of the path is an ashen village, burned to the ground.\n\nMost buildings are in ruins, as though this village had once been an epicenter of a great explosion.\n\nThe snowstorm carries with it a burnt scent.\n\nA cabin stands out amidst this ashen ruin buried under ash and snow.
   PL: Trafiamy do wioski obróconej w popiół.\n\nWiększość budynków leży w gruzach, jakby doszło tu do potężnego wybuchu.\n\nW nadciągającej zamieci czuć swąd spalenizny.\n\nW białych ruinach przysypanych popiołem i śniegiem wyróżnia się jedna chata.
616. [Wydarzenie [901095] — opcja 2 — opcja wyboru] 경고하는 손짓의 동쪽으로.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#1].message
   limit: do 120 znaków
   EN: East, to where the warning hand points.
   PL: Na wschód, dokąd wskazuje ostrzegawczy gest.
617. [Wydarzenie [901095] — opcja 2 — podpowiedź efektu] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#1].messageDesc
   (powtórzenie elementu 448 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Wydarzenie [901095] — opcja 2 — wariant 1 — rezultat wyboru] 어두운 동굴이 보인다.\n\n그 안에서 지금껏 들어본 적 없는 모든 비명들이 들려왔다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#1].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is a dark cave.\n\nTerrifying shrieks emanate from the cave. A cacophony of horrible screams.
   PL: Widać ciemną jaskinię.\n\nDobiegają z niej wszelkie krzyki, jakich nigdy dotąd nie słyszałem.
619. [Wydarzenie [901095] — opcja 3 — opcja wyboru] 꺾인 손이 가리키는 서쪽으로.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#2].message
   limit: do 120 znaków
   EN: West, to where the broken hand points.
   PL: Na zachód, dokąd wskazuje złamana dłoń.
620. [Wydarzenie [901095] — opcja 3 — wariant 1 — rezultat wyboru] 눈보라 속에 어울리지 않을 법한 꽃밭이 나타났다.\n\n어쩌면 이곳에서 잠시 휴식을 취해도 될 것 같다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#2].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A flowerbed appears past the snowstorm. It looks rather out of place.\n\nMaybe this can be a place of respite.
   PL: Wśród zamieci pojawia się łąka kwiatów, zupełnie tu nie na miejscu.\n\nMoże da się tu chwilę odpocząć.
621. [Wydarzenie [901095] — opcja 4 — opcja wyboru] 돌아간다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#3].message
   limit: do 120 znaków
   EN: Turn back.
   PL: Zawrócić.
622. [Wydarzenie [901095] — opcja 4 — wariant 1 — rezultat wyboru] 모든 손짓들을 무시하고 지나치기로 했다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#3].result[#0]
   limit: do 120 znaków
   EN: We decided to ignore the signpost of hands and walk past it.
   PL: Postanowiliśmy zignorować wszystkie gesty i iść dalej.

## Wydarzenie interaktywne [90109505]: 90109505 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

623. [Wydarzenie [90109505] — opis] 무슨 일이 벌어진 걸까.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109505].desc
   limit: do 120 znaków
   EN: What happened here?
   PL: Co tu się stało?
624. [Wydarzenie [90109505] — opcja 1 — opcja wyboru] 조사해본다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109505].options[#0].message
   limit: do 120 znaków
   EN: Investigate.
   PL: Zbadać to.
625. [Wydarzenie [90109505] — opcja 1 — wariant 1 — rezultat wyboru] 오두막 안에는 김이 모락모락 나는 냄비가 놓여 있었다.\n\n이미 많은 이들이 이것을 발견하지 못하고 추위 속에서 얼어붙었을 것이다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109505].options[#0].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You find a boiling pot inside the cabin.\n\nMany must have perished in the cold, having failed to find this cabin.
   PL: W chacie stał garnek, z którego unosiła się para.\n\nWielu pewnie go nie znalazło i zamarzło na mrozie.
626. [Wydarzenie [90109505] — opcja 2 — opcja wyboru] 지나친다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109505].options[#1].message
   limit: do 120 znaków
   EN: Walk past it.
   PL: Przejść obok.
627. [Wydarzenie [90109505] — opcja 2 — wariant 1 — rezultat wyboru] 산에서 내려온 눈더미에 의해 오두막은 완전히 덮여 버렸다.\n\n이곳에서 유일하게 형체가 온전했던 그 오두막은 순식간에 사라져갔다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109505].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The cabin is completely buried by an avalanche.\n\nThe cabin, which was the only recognizable structure in this village, is completely gone from sight.
   PL: Śnieg zsuwający się z góry całkowicie zasypał chatę.\n\nJedyna budowla, która zachowała tu kształt, w mgnieniu oka zniknęła.

## Wydarzenie interaktywne [90109506]: 90109506 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

628. [Wydarzenie [90109506] — opis] 무슨 일이 벌어진 걸까.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].desc
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Wydarzenie [90109506] — opcja 1 — opcja wyboru] 조사해본다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#0].message
   (powtórzenie elementu 624 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Wydarzenie [90109506] — opcja 1 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#0].messageDesc
   (powtórzenie elementu 451 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Wydarzenie [90109506] — opcja 1 — wariant 1 — rezultat wyboru] 계속 방향을 잡지 못해 돌고 있는 나침반이 보였다.\n\n나침반을 들어 올리자, 그 모든 비명은 멈췄다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#0].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is a compass there that keeps spinning, unable to find a direction.\n\nThe screams stop as soon as you pick up the compass.
   PL: Widzę kompas, którego igła wiruje, nie mogąc złapać kierunku.\n\nGdy go podniosłem, wszystkie krzyki ucichły.
632. [Wydarzenie [90109506] — opcja 2 — opcja wyboru] 지나친다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#1].message
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Wydarzenie [90109506] — opcja 2 — wariant 1 — rezultat wyboru] 방향을 잃어버린 자들의 아우성이 계속해서 메아리 친다.\n\n방향을 알고 있다고 생각했지만, 끝 없는 눈 밭에 제대로 된 방향을 알 수 있을리가.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#1].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The lost ones' screams continue to echo.\n\nOne may assume that they know the way... but there's no telling directions in this endless field of snow.
   PL: Wrzask zbłąkanych nie przestaje się odbijać echem.\n\nMyśleli, że znają kierunek, ale czy na tym bezkresnym śnieżnym polu da się w ogóle go znać?

## Wydarzenie interaktywne [90109507]: 90109507 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

634. [Wydarzenie [90109507] — opis] 잠시 휴식을 취할까?
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109507].desc
   limit: do 120 znaków
   EN: Should we rest a little?
   PL: Odpocząć chwilę?
635. [Wydarzenie [90109507] — opcja 1 — opcja wyboru] 휴식을 취한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109507].options[#0].message
   limit: do 120 znaków
   EN: Rest a little.
   PL: Odpocząć.
636. [Wydarzenie [90109507] — opcja 1 — wariant 1 — rezultat wyboru] 휴식을 취하고 나니 어느덧 추위는 조금 누그러져 있었다.\n\n조금 헤맬지도 모르겠지만 계속해서 나아가 보기로 한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109507].options[#0].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After taking a brief respite, you notice that the frost had dwindled somewhat.\n\nThe path forward is unclear... but let's keep moving anyway.
   PL: Po odpoczynku mróz jakby trochę zelżał.\n\nMożemy jeszcze trochę pobłądzić, ale idziemy dalej.
637. [Wydarzenie [90109507] — opcja 2 — opcja wyboru] 지나친다
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109507].options[#1].message
   limit: do 120 znaków
   EN: Walk past it.
   PL: Przejść obok
638. [Wydarzenie [90109507] — opcja 2 — wariant 1 — rezultat wyboru] 이곳은 가도 가도 눈보라일 뿐.\n\n아까와 같은 곳은 당분간 발견하기 힘들 것 같다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109507].options[#1].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The path ahead is an endless blizzard.\n\nA respite like the one you saw earlier will not be easy to find.
   PL: Tu, dokąd by nie iść, wszędzie tylko zamieć.\n\nTakiego miejsca jak tamto długo nie uda się znaleźć.

## Wydarzenie interaktywne [901099]: 901099 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

639. [Wydarzenie [901099] — opis] 환영합니다. 이곳은 평화의 도시 메트로폴라리스 입니다.\n\n메트로폴라리스에선 누구도 상처받지 않을 수 있습니다.\n\n하지만 도시라기엔 이곳엔 아무도 보이지 않는다.\n\n유일한 화자라곤 우리를 보지도 않은 채 환영의 인사만을 내뱉는 그것일 뿐이다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Welcome. This is the city of peace, Metropolaris.\n\nNo one can be hurt here at Metropolaris.\n\nThe entity called it a city... but there's nothing here.\n\nThe only recognizable being here is the entity that greets you without even looking in your direction.
   PL: “Witamy. To Metropolaris, miasto pokoju.”\n\n“W Metropolaris nikt nie musi zostać zraniony.”\n\nJak na miasto, nie widać tu jednak nikogo.\n\nJedynym rozmówcą jest to coś, co wygłasza powitanie, nawet na nas nie patrząc.
640. [Wydarzenie [901099] — opcja 1 — opcja wyboru] 다른 시민이 없는지 물어본다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#0].message
   limit: do 120 znaków
   EN: Ask if there are any other citizens.
   PL: Zapytać, czy są tu inni mieszkańcy.
641. [Wydarzenie [901099] — opcja 1 — wariant 1 — rezultat wyboru] '어딘가에는 있어요.'\n\n'하지만 만날 수는 없답니다.'\n\n'이 도시의 시민은 서로를 절대 볼 수 없고 접촉도 할 수 없어요. 그것이 이 도시의 혁신이죠.'\n\n'누구와도 닿지 않는다면…'\n\n그것이 자랑스러운 기색으로 말을 덧붙였다.\n\n'그 어떤 상처도 받지 않을 수 있으니까요.'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#0].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'There are. Somewhere.'\n\n'But you can't meet them.'\n\n'Citizens of this city can never see nor touch each other. That is our revolutionary policy.'\n\n'If no one can touch another...'\n\nThe entity adds, a tinge of pride in its words.\n\n'... then no one can hurt another.'
   PL: “Gdzieś są.”\n\n“Ale nie da się ich spotkać.”\n\n“Mieszkańcy tego miasta nigdy nie mogą się widzieć ani dotknąć. Na tym polega innowacja naszego miasta.”\n\n“Skoro nikt nikogo nie dotyka…”\n\nTo coś dodało z wyraźną dumą:\n\n“…nikt nie może zostać zraniony.”
642. [Wydarzenie [901099] — opcja 2 — opcja wyboru] 악수를 청한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#1].message
   limit: do 120 znaków
   EN: Ask to shake hands.
   PL: Wyciągnąć rękę na powitanie.
643. [Wydarzenie [901099] — opcja 2 — podpowiedź efektu] 다음 선택지의 선택에 따라 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#1].messageDesc
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [Wydarzenie [901099] — opcja 2 — wariant 1 — rezultat wyboru] '지금 무슨 짓을 하시는 거죠?'\n\n'손을 내밀다니요, 접촉은 금기예요.'\n\n'닿으면 당신도, 나도 다치잖아요.'\n\n'그러다 언젠가는 결국, 모두를 다치게 하겠죠.'
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'What are you doing?'\n\n'Reaching out with your hands... to touch is a taboo.'\n\n'If our hands touch, I'll be hurt. You'll be hurt too.'\n\n'And one day... everyone will be hurt.'
   PL: “Co pan wyprawia?”\n\n“Wyciągać rękę? Dotyk jest tabu.”\n\n“Jeśli się dotkniemy, zranimy i pana, i mnie.”\n\n“A w końcu kiedyś zranimy wszystkich.”

## Wydarzenie interaktywne [90109903]: 90109903 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

645. [Wydarzenie [90109903] — opis] 어떻게 할까
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109903].desc
   limit: do 120 znaków
   EN: What will you do?
   PL: Co robimy?
646. [Wydarzenie [90109903] — opcja 1 — opcja wyboru] 도시를 지나치기로 했다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109903].options[#0].message
   limit: do 120 znaków
   EN: Walk past the city.
   PL: Postanowiliśmy minąć miasto.
647. [Wydarzenie [90109903] — opcja 1 — wariant 1 — rezultat wyboru] '마음대로 하세요.'\n\n'시간이 지나면 상처는 그저 흉터로 변하기만 할뿐, 없앨 수는 없어요.'\n\n'당신도 언젠가 그리워지겠죠, 상처를 줄 수도, 받을 수도 없는 우리의 세상을.'
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109903].options[#0].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Do as you will.'\n\n'Time does not heal all wounds. It only turns them into scars.'\n\n'You will one day remember us and miss us. You will miss our world where no one can hurt or be hurt by anyone.'
   PL: “Proszę robić, co pan chce.”\n\n“Z czasem rana zamienia się tylko w bliznę, ale nie da się jej usunąć.”\n\n“Kiedyś i pan zatęskni za naszym światem, w którym nie można ani zadać rany, ani jej odnieść.”
648. [Wydarzenie [90109903] — opcja 2 — opcja wyboru] 아무도 없고 아무도 만나지 않을 이 도시를 천천히 거닐어 보기로 한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109903].options[#1].message
   limit: do 120 znaków
   EN: Stroll this city where there is no one and no one to meet.
   PL: Przejść się powoli po tym mieście, w którym nie ma nikogo i nikogo się nie spotka.
649. [Wydarzenie [90109903] — opcja 2 — wariant 1 — rezultat wyboru] 도시는 끝없이 넓었으며 걷는 내내 누구 하나 숨소리도 내지 않았다.\n\n그리고 시민들은 영원히 평화로웠다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109903].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The city was infinitely vast, and no one even dares to breathe as we walk.\n\nAnd its citizens are forever at peace.
   PL: Miasto było bezkresne i przez cały spacer nikt nie wydał nawet oddechu.\n\nA mieszkańcy trwali w wiecznym pokoju.

## Wydarzenie interaktywne [90109904]: 90109904 (ActionEvents_Mirror3)
- plik gry: `ActionEvents_Mirror3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

650. [Wydarzenie [90109904] — opis] 어떻게 할까
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].desc
   (powtórzenie elementu 645 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Wydarzenie [90109904] — opcja 1 — opcja wyboru] 그럼에도 악수를 청한다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#0].message
   limit: do 120 znaków
   EN: Try to shake its hands anyway.
   PL: Mimo to wyciągnąć rękę na powitanie.
652. [Wydarzenie [90109904] — opcja 1 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#0].messageDesc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Wydarzenie [90109904] — opcja 1 — wariant 1 — rezultat wyboru] '안돼 안돼 안돼 안돼 안돼 안돼!'\n\n'그 무엇도 내게 상처를 입힐 수 없어, 나를 쳐다보지 마, 내게 손 따위 내밀지 마 나를 아프게 하지 마.'\n\n절규를 하며 이내 그것은 사라지고 남은 자리엔 무언가가 떨어져 있다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#0].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'NO NO NO NO NO NO!'\n\n'NOTHING CAN HURT ME. DON'T LOOK AT ME. DON'T GIVE ME YOUR HAND. DON'T HURT ME.'\n\nThe entity cries as it disappears. It leaves something behind.
   PL: “Nie nie nie nie nie nie!”\n\n“Nic nie może mnie zranić, nie patrz na mnie, nie wyciągaj do mnie żadnych rąk, nie rań mnie.”\n\nWśród krzyku to coś znika, a w miejscu, gdzie stało, coś leży.
654. [Wydarzenie [90109904] — opcja 2 — opcja wyboru] 손을 거두며 물러난다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#1].message
   limit: do 120 znaków
   EN: Back off and withdraw your hand.
   PL: Cofnąć rękę i się wycofać.
655. [Wydarzenie [90109904] — opcja 2 — wariant 1 — rezultat wyboru] 처음부터 그것은 우리에게 내밀 손 같은 건 없었다.\n\n어찌할 바 모르는 손을 다시 내려놓는다.
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It didn't even have a hand to shake ours.\n\nYou lower your confused, lost hand.
   PL: To coś od początku nie miało ręki, którą mogłoby do nas wyciągnąć.\n\nOpuszczam bezradną dłoń.

## Wydarzenie interaktywne [971001]: The Chicken Strife (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

656. [Wydarzenie [971001] — nazwa] 치킨파
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].name
   limit: do 40 znaków
   EN: The Chicken Strife
   PL: Stronnictwo Chicken
657. [Wydarzenie [971001] — opis] 길을 막고 있는 자들이 눈에 띈다.\n책상에 마주 앉아 서로에게 고함을 치고 있다.\n"이 풍부한 육즙을 봐! 줄줄 흘러내리면서 강조되는 살코기 결... 이게 참 치킨이지!"\n"틀렸다. 기름기 한톨 찾아볼 수 없는 담백한 이 맛. 이게 진짜 치킨이지."\n둘은 동시에 이쪽을 바라보며 말한다.\n"거기 너! 둘 중 뭐가 더 맛있나!"
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Some folks are blocking the way.\nThey’re sitting on a deck, yelling at each other.\n“Look at this succulent piece! The rich juice running down the fibers of luscious meat… This is what chicken is about!”\n“Wrong. This piece has a clean taste, with not an ounce of grease tainting the tongue. This is the real deal.”\nThe two turn around at the same time to face you.\n“You there! Tell us which is better!”
   PL: Drogę tarasują jakieś postacie.\nSiedzą naprzeciw siebie przy stole i przekrzykują się nawzajem.\n“Patrz, jaki soczysty! Sok spływa strużkami i podkreśla włókna mięsa… To jest prawdziwy kurczak!”\n“Błąd. Ten delikatny smak bez grama tłuszczu. Oto prawdziwy kurczak.”\nObaj jednocześnie spoglądają w naszą stronę.\n“Ty tam! Co jest smaczniejsze?!”
658. [Wydarzenie [971001] — opcja 1 — opcja wyboru] 모두 같은 치킨이다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#0].message
   limit: do 120 znaków
   EN: Chicken’s chicken, duh.
   PL: Kurczak to kurczak.
659. [Wydarzenie [971001] — opcja 1 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT · 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Burn E.G.O Gift and a Rupture E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Oparzenie) i E.G.O Gift (Rozerwanie)
660. [Wydarzenie [971001] — opcja 1 — wariant 1 — rezultat wyboru] "그건... 그렇지."\n"반박할 수 없는 정론이로군."\n그들은 삿대질 하던 손을 내리고 흥분을 가라앉혔다.\n"이상한걸로 싸우고 있었군, 그래."\n"그래... 진리는 치킨이 언제나 옳다는 것인데."\n그들은 뜨거운 악수를 나누더니, 가운데 놓인 치킨을 버켓 째로 우리에게 주었다.\n"현명한 자는 둘 다 먹을 자격이 있지. 받아주길 바란다."
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#0].result[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “That’s… true.”\n“An irrefutable point.”\nThey lowered their hands and settled down.\n“What a strange thing we were fighting over.”\n“They’re right… The one truth is that the chicken is always right.”\nAfter a passionate handshake, the two gave you their bucket of chicken.\n“A wise gourmet such as yourself deserves both pieces. Please, take this, we insist.”
   PL: “To… prawda.”\n“Niepodważalna racja.”\nOpuścili wycelowane w siebie palce i ochłonęli.\n“Kłóciliśmy się o jakieś dziwactwa, co?”\n“No tak… Prawda jest taka, że kurczak zawsze ma rację.”\nUścisnęli sobie gorąco dłonie i oddali nam cały kubełek kurczaka, który stał między nimi.\n“Mądrej głowie należą się oba. Przyjmij go, proszę.”
661. [Wydarzenie [971001] — opcja 2 — opcja wyboru] 육즙의 향연, 다리살이다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#1].message
   limit: do 120 znaków
   EN: Gotta be the drumsticks, all rich and juicy.
   PL: Uczta soczystości, czyli udko.
662. [Wydarzenie [971001] — opcja 2 — podpowiedź efektu] 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#1].messageDesc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Wydarzenie [971001] — opcja 2 — wariant 1 — rezultat wyboru] "거봐! 다리살이 맛있다잖아!"\n"맛을 알지 못하는 자로군."\n가슴살을 쥔 자는 어이가 없다는 듯 한숨을 푹 쉬었다.\n"어이! 상이다. 네게도 다리를 하나 가질 자격이 있어."\n다리살을 쥔 자는 흡족하다는 듯 치킨이 담긴 버켓에서 다리살을 하나 꺼내 주었다.\n"앞으로도 다리살을 잘 부탁한다고!"\n뭘 부탁한다는 지는 모르겠지만, 꺼내 준 다리살을 받아들고 나왔다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#1].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You see! The drumsticks are better!”\n“You don’t know what good taste is.”\nThe person holding a chicken breast let out a baffled sigh.\n“Ey! Here’s your reward. You deserve a drumstick of your own.”\nSatisfied, the one with a drumstick handed you another from the bucket.\n“I’m counting on you to keep that leg up!”\nUnsure of what you’re being trusted with, you left the table with the drumstick.
   PL: “No widzisz! Udko jest smaczniejsze!”\n“Ktoś, kto nie zna się na smaku.”\nTen z piersią westchnął ciężko, jakby nie wierzył własnym uszom.\n“Hej! Nagroda. Tobie też należy się udko.”\nTen z udkiem, wyraźnie zadowolony, wyjął z kubełka udko i nam je podał.\n“Liczę na ciebie w sprawie udek, także na przyszłość!”\nNie wiem, w jakiej sprawie na nas liczy, ale wzięliśmy udko i odeszliśmy.
664. [Wydarzenie [971001] — opcja 3 — opcja wyboru] 담백한 그 맛, 가슴살이다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#2].message
   limit: do 120 znaków
   EN: The breast, of course, unsullied and spotless.
   PL: Delikatny smak, czyli pierś.
665. [Wydarzenie [971001] — opcja 3 — podpowiedź efektu] 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#2].messageDesc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Wydarzenie [971001] — opcja 3 — wariant 1 — rezultat wyboru] "말도 안돼! 이 육즙의 향연을 포기한다고...?"\n"육즙이 아니라 지방이다. 건강하고 담백하며, 양도 많은데다 먹기도 편한 가슴살을 선택하는 것이 합리적인 선택이지."\n가슴살을 쥔 자는 흡족하다는 듯 그렇게 읊조렸다.\n"자, 자네에게 상일세. 이 가슴살을 받게나."\n치킨이 담긴 버켓에서 커다란 가슴살이 하나 꺼내어졌다.\n"득근하시게. 건강하시고."\n득근이 무슨 말인 지는 모르겠지만, 꺼내 준 가슴살을 받아들고 나왔다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#2].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “There ain’t no way! You’d give up this banquet of juiciness…?”\n“It’s fat, not just juice. The breast is healthy, light, comes in hefty servings, and is easy to eat—it’s obviously the reasonable choice.”\nThe person holding a piece of chicken breast pleasantly remarked.\n“Here, a reward for you. Take this breast.”\nA sizable piece was brought out of the bucket.\n“Best of luck with your gains. I hope you stay healthy.”\nUnsure of what you’re supposed to gain, you left the table with the chicken breast.
   PL: “Niemożliwe! Rezygnujesz z tej uczty soczystości…?”\n“To nie sok, tylko tłuszcz. Zdrowa, delikatna, sycąca i łatwa do jedzenia pierś to racjonalny wybór.”\nTen z piersią wyrecytował to z wyraźnym zadowoleniem.\n“Proszę, nagroda dla ciebie. Weź tę pierś.”\nZ kubełka wyjęto dużą pierś.\n“Niech masa rośnie. I dużo zdrowia.”\nNie wiem, jaka masa ma rosnąć, ale wzięliśmy pierś i odeszliśmy.

## Wydarzenie interaktywne [971003]: Tango of Poultry Passion (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

667. [Wydarzenie [971003] — nazwa] 닭의 열정적인 탱고
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].name
   limit: do 40 znaków
   EN: Tango of Poultry Passion
   PL: Namiętne Tango Kurczęcia
668. [Wydarzenie [971003] — opis] 시끌벅적한 공간에 조명 하나가 그 곳을 강렬하게 비추고 있다.\n마치 닭들의 무도회... 가 열리고 있는 것 같다.\n"저건 탱고로군요."\n춤인지 씨름인지 모를 무언가를 쳐다보고 있자니, 하나의 닭에게서 양념이 새어나오는 것이 보였다.\n정작 본계는 모르는 듯 한데...
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A bright spotlight shines on a portion of the noisy area.\nIt seems as though the chickens are attending a… ball.\n“That’s the tango.”\nLooking at their movements which might be a dance or a tussle, you notice sauce leaking from one of them.\nIt doesn’t seem to be aware of this…
   PL: W gwarnym wnętrzu jeden reflektor ostro oświetla parkiet.\nWygląda to na… bal kurcząt.\n“To tango, jak widzę.”\nGdy przyglądam się czemuś, co nie wiadomo, czy jest tańcem, czy zapasami, zauważam, że z jednego kurczęcia wycieka sos.\nSamo zainteresowane kurczę chyba nic nie wie…
669. [Wydarzenie [971003] — opcja 1 — opcja wyboru] 사실대로 이야기해준다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#0].message
   limit: do 120 znaków
   EN: Alert it truthfully.
   PL: Powiedzieć mu prawdę.
670. [Wydarzenie [971003] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Bleed E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (Krwawienie)
671. [Wydarzenie [971003] — opcja 1 — wariant 1 — rezultat wyboru] "그대!!!!! 양념이 새어나오고 있소!!!!!!"\n"크게 말하지 마, 바보야..."\n지적받은 닭은 황급히 자신의 등(이라고 생각되는 곳)을 만지작 거렸다.\n서글프게도, 그것에게 촘촘하게 매어져야 할 실매듭이 헐거워진 상태였다.\n"끼에, 끼이에엡..."\n자신은 도저히 할 수 없다는 것일까. 양념을 뚝뚝 흘리며 다가온 그것은 손(혹은 날개)에 실과 바늘을 쥐고 있었다.\n꿰메어 달라는 뜻일까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#0].result[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Heed me!!!!! Sauce is leaking from thy body!!!!!!”\n“Don’t shout it that loud, you dummy…”\nNotified of its leakage, the chicken quickly ran its wings over its back—or what appeared to be its back, rather.\nSadly, the knot had loosened on its stitching.\n“Kieegh, kiiierg…”\nDoes it mean it can’t do it on its own? Approaching with a trail of sauce dripping behind, it held some thread and a needle in its hands, er, wings.\nDoes it want you to stitch its back?
   PL: “Hej, ty tam!!!!! Wszak sos z ciebie cieknie!!!!!!”\n“Nie drzyj się tak, głupia…”\nKurczę, któremu zwrócono uwagę, w pośpiechu obmacało swoje plecy (a przynajmniej to, co uznaliśmy za plecy).\nNiestety szew, który powinien być ciasno zawiązany, się poluzował.\n“Kie, kiiieep…”\nCzyżby samo nie dawało rady? Podeszło, kapiąc sosem, z igłą i nicią w ręce (albo w skrzydle).\nCzy chce, żeby je zaszyć?
672. [Wydarzenie [971003] — opcja 2 — opcja wyboru] 모른척 한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#1].message
   limit: do 120 znaków
   EN: You saw nothing.
   PL: Udawać, że nic nie widać.
673. [Wydarzenie [971003] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#1].messageDesc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Wydarzenie [971003] — opcja 2 — wariant 1 — rezultat wyboru] "말해줘야 하지 않겠는가?"\n"하지만 말이야~ 지금 꽤 행복해보이지 않아? 좀 더 지켜보는건 어때?"\n"양념이 다 빠지면 어떻게 하지."\n"그냥 양념이 덜 배어든 닭이 되는 거 아닐까요."\n이윽고, 양념이 더 이상 흘러나오지 않게 되었다.\n"끼엣!"\n몸이 가벼워진 걸 눈치챈 것일까? 그것은 갑작스레 고난이도 동작을 선보였다.\n"놀랍군."\n주변에서 춤을 추던 닭들 마저 넋을 놓고 그것을 바라보더니, 이내 기묘한 함성소리 같은 것을 내며 그것에게 다가갔다.\n그것들은 헹가래를 치면서 조명 밖으로 사라져갔다.\n남은 것은... 흐른 양념뿐.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#1].result[#0]
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Should we not inform them?”\n“Yeah, but~ They look pretty happy right now, don’t they? Couldn’t hurt to sit and watch just a bit longer, right?”\n“What will become of it when it loses all its sauce?”\n“Maybe it’ll just become an underseasoned chicken.”\nIn time, the leakage ceased.\n“Kiehg!”\nPerhaps it noticed that it’s become lighter? It suddenly performed a highly technical move.\n“Astonishing.”\nThe chickens around it stopped their dances and watched its performance, mesmerized. Soon enough, they approached the performer, letting out screams that sounded like cheers.\nThey walked out of the light, tossing the special one up and down as a celebration.\nAll that remained… was the spilled sauce.
   PL: “Czyż nie trzeba mu powiedzieć?”\n“Ale wiesz~ Nie wygląda teraz na całkiem szczęśliwe? Może popatrzymy jeszcze trochę?”\n“A co, jeśli wycieknie cały sos?”\n“Chyba po prostu będzie z niego słabiej doprawiony kurczak.”\nW końcu sos przestał wyciekać.\n“Kiet!”\nCzyżby poczuło, że zrobiło mu się lżej? Nagle zaprezentowało niezwykle trudną figurę.\n“Zdumiewające.”\nNawet kurczęta tańczące wokół zapatrzyły się w nie jak urzeczone, po czym z dziwacznym okrzykiem podeszły bliżej.\nPodrzucając je w górę, zniknęły poza kręgiem światła.\nZostał tylko… rozlany sos.
675. [Wydarzenie [971003] — opcja 3 — opcja wyboru] 은근슬쩍 힌트를 준다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#2].message
   limit: do 120 znaków
   EN: Give a few subtle hints.
   PL: Dyskretnie podsunąć wskazówkę.
676. [Wydarzenie [971003] — opcja 3 — podpowiedź efektu] 선택 시, 50% 확률로 범용 E.G.O GIFT 획득.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select for a 50% chance to gain a Keywordless E.G.O Gift.
   PL: Po wyborze: 50% szansy na E.G.O Gift (uniwersalny)
677. [Wydarzenie [971003] — opcja 3 — wariant 1 — rezultat wyboru] "으음~ 맛있는 향기가 나는데, 어~디~서 나는 것인지 모르겠네?!"\n"...좀 더 그럴 듯한 연기는 안되나 보네요."\n수감자의 외침 덕인지, 격렬하게 춤을 추던 닭들이 동시에 멈춰섰다.\n서로의 등을 살펴보던 닭들은, 곧이어 양념이 새어나오는 진원지를 찾았다.\n"끼에, 끼엡."\n"기에."\n그들은 당황하지 않고 실과 바늘로 그것의 등(이라고 생각되는 곳)을 봉합했다.\n그 모습은 능숙하며 빈틈이 없었다.\n봉합이 끝나자, 그들은 조명 밖으로 총총총 사라져 갔다.\n남은 것은 그들이 쓰던 실과 바늘 뿐이었다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#2].result[#0]
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Mm-mmm~ Boy, I smell something tasty! I sure wonder where this smell’s coooming frooom~?!”\n“…I suppose it would be foolish of me to expect more believable acting.”\nThe Sinner’s voice caused the chickens to stop their passionate dance at once.\nExamining each other’s backs, they soon found the source of the leakage.\n“Kieh, kierg.”\n“Giiegh.”\nWithout panicking, they brought some thread and a needle to sew up its back—or what appears to be its back.\nThey were unsullied in their expertise.\nOnce the stitching was done, they scuttled into the dark.\nAll that remained was the thread and needle they used.
   PL: “Mmm~ Ale smakowicie pachnie, tylko skąąąd to?!”\n“…Na bardziej przekonujące aktorstwo chyba nie ma co liczyć.”\nMoże to dzięki okrzykowi Grzesznika rozpląsane kurczęta jednocześnie stanęły.\nObejrzały sobie nawzajem plecy i wkrótce znalazły źródło wycieku.\n“Kie, kiep.”\n“Kie.”\nBez paniki zaszyły igłą i nicią jego plecy (a przynajmniej to, co uznaliśmy za plecy).\nRobiły to wprawnie i bez zarzutu.\nGdy skończyły, drobnym kroczkiem zniknęły poza kręgiem światła.\nZostały tylko igła i nić, których używały.

## Wydarzenie interaktywne [971012]: Black Ledger Choice (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

678. [Wydarzenie [971012] — nazwa] 검은 장부 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].name
   limit: do 40 znaków
   EN: Black Ledger Choice
   PL: Czarna Księga: wybór
679. [Wydarzenie [971012] — opis] "여기는 이제부터 흑운회가 주관하는 영역이다."\n\n"지나가고 싶으면 통행세를 내야할 거 아냐!"\n\n아무런 무장도 하고 있지 않은 주민들에게, 흑운회로 보이는 자들이 길을 막고 겁박을 하고 있다.\n\n"...빌미를 한 번 만들더니, 이렇게 우리 구역까지 와서 설치는군."\n\n앵두는 이를 아득거리며 분노를 숨기지 않는다.\n\n저들을 어떻게 하는 것이 좋을까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "It's us Kurokumo Clan's turf from here on out."\n\n"Is it that hard for you to understand that you gotta pay the toll to use our road? Huh?"\n\nPeople dressed in Kurokumo Clan garb stand in the way of unarmed civilians, threatening them.\n\n"... I suppose that excuse was enough for them to tread on our territory as well."\n\nAeng-du does not hide her indignation. She is gritting her teeth.\n\nWhat should we do about them?
   PL: “Od teraz ten teren należy do Klanu Kurokumo.”\n\n“Chcecie przejść, to płaćcie myto!”\n\nLudzie wyglądający na członków Klanu Kurokumo zastępują drogę bezbronnym mieszkańcom i ich zastraszają.\n\n“…Raz znaleźli pretekst, a teraz panoszą się nawet w naszym rewirze.”\n\nAeng-du zgrzyta zębami, nie kryjąc gniewu.\n\nCo z nimi zrobić?
680. [Wydarzenie [971012] — opcja 1 — opcja wyboru] 주민들을 구한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].options[#0].message
   limit: do 120 znaków
   EN: Save the civilians.
   PL: Uratować mieszkańców.
681. [Wydarzenie [971012] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)
682. [Wydarzenie [971012] — opcja 2 — opcja wyboru] 모른척 지나간다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].options[#1].message
   limit: do 120 znaków
   EN: Turn a blind eye.
   PL: Przejść obok, udając, że nic się nie dzieje.
683. [Wydarzenie [971012] — opcja 2 — wariant 1 — rezultat wyboru] "도시에서는 흔한 일이야."\n\n수감자 중 누군가가 한숨 섞인 목소리로 말했다.\n\n"......."\n\n앵두는 어떻게 안되겠냐는 표정을 하고 서 있지만, 막상 뛰쳐나가지는 않는다.\n\n앞으로의 전투나, 결국 마주할 뒤틀린 김삿갓을 상대하려면...\n\n필요 이상의 전투는 지양하는 것이 좋겠지.\n\n찝찝한 마음을 뒤에 남기고, 우리는 소란 옆을 지나갔다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].options[#1].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Another day, another mugging in the City."\n\nOne of the Sinners mutters with a sigh.\n\n"......"\n\nAeng-du stands there with her eyes pleading us to do something, but does not step forward.\n\nWe should avoid unnecessary battles...\n\n... if we are to survive the coming challenges and face Distorted Bamboo-hatted Kim who awaits us at the end of this path.\n\nThis left a bad taste in our mouths as we ignored the commotion and walked away.
   PL: “W Mieście to codzienność.”\n\nOdzywa się z westchnieniem ktoś z Grzeszników.\n\n“…”\n\nAeng-du stoi z miną, jakby pytała, czy naprawdę nic się nie da zrobić, ale nie rusza się z miejsca.\n\nJeśli mamy przetrwać nadchodzące walki i w końcu stawić czoła Zniekształconemu Kimowi w Kapeluszu…\n\nlepiej unikać walk ponad potrzebę.\n\nZ niesmakiem minęliśmy zamieszanie i poszliśmy dalej.

## Wydarzenie interaktywne [97101202]: Black Ledger Choice #2 (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

684. [Wydarzenie [97101202] — nazwa] 검은 장부 2차 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].name
   limit: do 40 znaków
   EN: Black Ledger Choice #2
   PL: Czarna Księga: drugi wybór
685. [Wydarzenie [97101202] — opis] "아이고, 감사합니다..."\n\n흑운회의 횡포에서 벗어난 주민들이 저마다 고개를 숙이며 감사를 표한다.\n\n"헌데... 못 보던 행색이십니다만..."\n\n"혹시 뉘신지 알 수 있을런지요?"
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Thank you, thank you so much..."\n\nThe civilians, freed from the threat of the Kurokumo Clan, each bow and give us their thanks.\n\n"But... You're not dressed like a local."\n\n"If you don't mind us prying... who might you be?"
   PL: “Ojej, dziękujemy…”\n\nMieszkańcy uwolnieni spod samowoli Klanu Kurokumo kłaniają się jeden po drugim w podzięce.\n\n“Tylko że… nie widzieliśmy tu jeszcze takich strojów…”\n\n“Czy można wiedzieć, kim państwo są?”
686. [Wydarzenie [97101202] — opcja 1 — opcja wyboru] 그저 지나가던 사람이라고 말한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].options[#0].message
   limit: do 120 znaków
   EN: Say that you're just passing by.
   PL: Powiedzieć, że tylko tędy przechodzimy.
687. [Wydarzenie [97101202] — opcja 1 — wariant 1 — rezultat wyboru] "예에...?"\n\n주민들은 어리둥절한 표정이다.\n\n"이렇게 많은 분들을 이끄시고... 그저 지나가고 있단 말씀이신지요?"\n\n어설펐나, 조금 더 고민을 하고 대답해야했던 걸까...\n\n"흑운회와 아무 관계가 없는데 이렇게 도움을 주실 이유가..."\n\n그들은 서로 얼굴을 마주보며 당혹스러움을 감추지 못하다가..\n\n"아, 아무튼 감사합니다."\n\n"살펴, 살펴 가십시오!"\n\n그런 말을 남기고 후다닥 달아나버렸다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].options[#0].result[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Huhh...?"\n\nThe civilians appear puzzled.\n\n"You're just... 'passing by' with this many people behind you?"\n\nMaybe I should've given my answer more thought before replying...\n\n"Why would you help us if you don't have anything to do with the Kurokumo Clan...?"\n\nThey looked at each other, clearly perplexed.\n\n"T-thank you anyways."\n\n"Sa-safe travels to you!"\n\nWith that, they hurriedly left the scene.
   PL: “Słucham…?”\n\nMieszkańcy patrzą zdezorientowani.\n\n“Prowadzi pan tylu ludzi… i tylko tędy przechodzi?”\n\nWyszło niezręcznie? Może trzeba było lepiej się zastanowić nad odpowiedzią…\n\n“Skoro nic was nie łączy z Klanem Kurokumo, to po co nam pomagać…”\n\nPrzez chwilę spoglądali po sobie, nie kryjąc konsternacji…\n\n“A, w każdym razie dziękujemy.”\n\n“Szczęśliwej, szczęśliwej drogi!”\n\nPo czym pospiesznie się ulotnili.
688. [Wydarzenie [97101202] — opcja 2 — opcja wyboru] 검계라고 말한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].options[#1].message
   limit: do 120 znaków
   EN: Say that you're with the Blade Lineage.
   PL: Powiedzieć, że jesteśmy z Rodu Ostrza.
689. [Wydarzenie [97101202] — opcja 2 — podpowiedź efektu] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].options[#1].messageDesc
   limit: do 120 znaków
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971013]: Rusted Hilt Choice (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

690. [Wydarzenie [971013] — nazwa] 녹슨 칼자루 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].name
   limit: do 40 znaków
   EN: Rusted Hilt Choice
   PL: Zardzewiała Rękojeść: wybór
691. [Wydarzenie [971013] — opis] "이곳은 주막인가..."\n\n술집처럼 보이는 공간에서 사람들이 기분 좋은 듯 떠들고 있다.\n\n그 중에, 고성으로 서로 삿대질을 하는 모습도 보인다.\n\n"아니, 아니! 자고로 검은 베어내는 물건! 베는 것이 옳은 검법이지."\n\n"모르는 소리! 한 점에 힘을 집중해서 한 번에 찔러버리면 일격 필살 아닌가!"\n\n"...둘 다 틀렸어. 어설프게 베고 찔러보아야 적은 다시 일어나기 마련."\n\n"칼자루나 검집으로 머리를 두드려 패면, 골이 어질거려 일어나지 못하게 된단 말이다!"\n\n무언가 심오한 논의를 하는 것 같아, 잠시 멈추어 서서 듣고 있는데...\n\n그들이 그런 우리를 보고 말을 걸었다.\n\n"그대들! 척 보아도 무인이군!"\n\n"답해보게. 가장 우수한 검격이 무엇인가!"\n\n"당연히 참격을 제일로 치겠지?"\n\n무어라 답해야 할까.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].desc
   limit: do 1480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This must be a tavern..."\n\nThis bar or an inn is bustling, and its patrons are energetically chattering away. They all seem to be in a rather good mood.\n\nA trio among the crowd is quite boisterously arguing and pointing fingers at each other.\n\n"No, NO! I don't understand why this is even a matter of dispute! A blade is a weapon made for cutting, and the 'right' way to use a blade is to slash with it."\n\n"You don't know what you're talking about! Stab a single point with all your might, and your foe shall surely fall!"\n\n"... You're both wrong. Your half-hearted cuts and stabs won't do anything but piss 'em off. They'll be back on their feet immediately!"\n\n"Smack their skulls with the blunt end—hilt or the scabbard, and knock them down for good! Make 'em too dazed to get up!"\n\nThe trio appeared to be talking about something pretty serious, so we'd stopped to listen to their debate...\n\nThey suddenly turned in our direction and called over to us.\n\n"You there! Your band can clearly handle your weapons, am I wrong?"\n\n"Answer us. What is the best way to wield your sword?"\n\n"Of course, to slash is the best way to use a blade, is it not?"\n\nWhat should I say to that?
   PL: “Czy to karczma…”\n\nW lokalu przypominającym szynk ludzie gwarzą w dobrym humorze.\n\nNiektórzy wytykają się palcami, podnosząc głos.\n\n“Nie, nie! Miecz z natury służy do cięcia! Tnąc, szermierz postępuje jak należy!”\n\n“Co ty wiesz! Skupić siłę w jednym punkcie i pchnąć raz, a dobrze - oto cios, który zabija na miejscu!”\n\n“…Obaj się mylicie. Jak się byle jak tnie i kłuje, wróg i tak zaraz wstanie.”\n\n“Trzeba go grzmotnąć w łeb rękojeścią albo pochwą, żeby mu się w głowie zakręciło i już się nie podniósł!”\n\nWyglądało to na jakąś głęboką dysputę, więc przystanęliśmy na chwilę, żeby posłuchać…\n\na oni, widząc nas, zagadnęli.\n\n“Hej, wy! Na pierwszy rzut oka widać, żeście wojownicy!”\n\n“Odpowiedzcie. Jaki cios mieczem jest najlepszy?”\n\n“Rzecz jasna, cięcie stoi najwyżej, prawda?”\n\nCo odpowiedzieć?
692. [Wydarzenie [971013] — opcja 1 — opcja wyboru] 맞다. 검술은 참격을 담기에 적합한 무술이다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#0].message
   limit: do 120 znaków
   EN: Right. Slashing is the way to go when wielding a blade.
   PL: Owszem. Sztuka miecza najlepiej nadaje się do cięcia.
693. [Wydarzenie [971013] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)
694. [Wydarzenie [971013] — opcja 2 — opcja wyboru] 그렇지 않다. 참격도, 관통도, 타격도 모두 쓰임새가 있다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#1].message
   limit: do 120 znaków
   EN: Not true. Slash, Pierce, and Blunt all have their uses.
   PL: Nieprawda. Cięcie, przebicie i uderzenie - każde ma swoje zastosowanie.
695. [Wydarzenie [971013] — opcja 2 — wariant 1 — rezultat wyboru] "흐음."\n\n세 사람은 불편한 듯 불퉁한 표정을 짓는다.\n\n"정론이네."\n\n"정론이지."\n\n"우리도 그걸 모르는게 아니야..."\n\n속이 타는지, 각자 술을 한 잔 씩 털어넣는다.\n\n"우리가 전쟁을 준비하려 이런 말을 하고 있겠는가?"\n\n"술자리 화담으로 좋은 주제 일 뿐인데, 그런 재미없는 대답을..."\n\n"에잉, 됐소. 가시던 길 가시게!"\n\n그들은 흥미가 떨어졌는지, 우리를 등지고 다시 탁자에 앉았다...
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#1].result[#0]
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm."\n\nThe three of them suddenly grow very obviously uncomfortable.\n\n"That's the right answer, isn't it?"\n\n"That's certainly the textbook answer."\n\n"It's not like we don't know what the right answer is..."\n\nThey all take frustrated swigs from their respective cups.\n\n"What, you think we're sitting here talking about weapons like generals preparing for war?"\n\n"It's just a fun topic to argue about with liquor in our bellies. What a way to kill the mood with that uninspired answer..."\n\n"Bah, forget it. Be on your way, then!"\n\nThey turned away from us and returned to drinking, clearly having lost interest.
   PL: “Hmm.”\n\nCała trójka krzywi się z niezadowoleniem.\n\n“Słuszna racja.”\n\n“Słuszna, a jakże.”\n\n“My też to wiemy…”\n\nChyba ich to rozjątrzyło, bo każdy jednym haustem wychyla kielich.\n\n“Myślisz, że gadamy o tym, bo się do wojny szykujemy?”\n\n“To po prostu dobry temat do pogawędki przy kieliszku, a ty z taką nudną odpowiedzią…”\n\n“E tam, dość. Idźcie swoją drogą!”\n\nStracili chyba zainteresowanie, bo odwrócili się do nas plecami i znów zasiedli przy stole…

## Wydarzenie interaktywne [971014]: Fractured & Broken Blade Choice (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

696. [Wydarzenie [971014] — nazwa] 조각난 칼날, 부서진 칼날 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].name
   limit: do 50 znaków
   EN: Fractured & Broken Blade Choice
   PL: Pokruszone Ostrze, Złamane Ostrze: wybór
697. [Wydarzenie [971014] — opis] "무언가 이상하군... 안개가..."\n\n언제부터인지 모르게, 안개가 주변을 감싸고 있었다.\n\n"들은 적 있소. 밤길, 걷다보니 스산하게 안개가 내려앉은 곳으로 흘러가더니 이 세상의 것이 아닌 것을..."\n\n"으아악! 그만, 그만!"\n\n수감자들이 왁자지껄 떠드는 동안, 앞에 무언가 흐릿한 것이 있다는 걸 깨달았다.\n\n"춤을 추고... 있는 거야?"\n\n정체를 알 수 없는 흰 복장을 입은 무언가가, 커다란 검을 들고 하늘하늘 춤을 추고 있는 것 같다.\n\n그리고 그것과 눈이 마주친 것 같다는 생각이 들자...\n\n내 손아귀에는 어느새 낡은 검집에 검이 꽂힌 채 들려져 있었다.\n\n무얼 하라는 걸까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is odd... this mist is..."\n\nI don't know when it happened, but a thick layer of mist had descended all around us.\n\n"I have heard a tale of one such nightly stroll. In this tale, a clueless traveler heedlessly wanders into a brumous haze, and finds himself afore an otherworldly being—"\n\n"AAAGH! Stop, stop it!"\n\nJust as the Sinners began loudly bickering with each other, I realized that there was something hazy standing in our way.\n\n"Is that thing... dancing?"\n\nA mysterious thing, dressed in white, danced gracefully before us with a large blade in hand.\n\nWhen it met my gaze... or, when I thought it did...\n\n... a sheathed blade had materialized in my hand.\n\nWhat does it want me to do with it?
   PL: “Coś tu nie tak… Ta mgła…”\n\nNie wiadomo kiedy, otoczyła nas mgła.\n\n“Jest taka opowieść. Idzie człek nocą i ani się obejrzy, jak zabłądzi tam, gdzie złowieszczo zaległa mgła, a tam ujrzy coś nie z tego świata…”\n\n“Aaaa! Przestań, przestań!”\n\nGdy Grzesznicy hałaśliwie się przekrzykiwali, zorientowałem się, że przed nami majaczy coś mglistego.\n\n“Czy to coś… tańczy?”\n\nNiewiadoma istota w białym stroju zdaje się tańczyć lekko i zwiewnie z wielkim mieczem w dłoni.\n\nA kiedy pomyślałem, że nasze spojrzenia się spotkały…\n\nw mojej dłoni nagle znalazł się miecz tkwiący w starej pochwie.\n\nCzego to ode mnie chce?
698. [Wydarzenie [971014] — opcja 1 — opcja wyboru] 발검 자세를 취해볼까.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#0].message
   limit: do 120 znaków
   EN: Assume a stance like I'm about to draw the sword.
   PL: Przybrać postawę do dobycia miecza.
699. [Wydarzenie [971014] — opcja 1 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#0].messageDesc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Wydarzenie [971014] — opcja 2 — opcja wyboru] 검을 뽑아서 늘어뜨릴까.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#1].message
   limit: do 120 znaków
   EN: Unsheathe the sword and hold it on my side.
   PL: Dobyć miecza i swobodnie go opuścić.
701. [Wydarzenie [971014] — opcja 2 — podpowiedź efektu] 오만 · 분노 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#1].messageDesc
   limit: do 120 znaków
   EN: Pride & Wrath Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (Oddech)
702. [Wydarzenie [971014] — opcja 3 — opcja wyboru] 검을 버리고 도망치자.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#2].message
   limit: do 120 znaków
   EN: Leave the sword, let's leave.
   PL: Rzucić miecz i uciekać.
703. [Wydarzenie [971014] — opcja 3 — wariant 1 — rezultat wyboru] 대응해야 할 환상체도 아니고, 회사에서 목표로 지정하지도 않은 것이다.\n\n알 수 없는 것과의 전투는 필요하지 않다면 언제나 피하는 것이 좋다.\n\n나는 그 자리에 검을 던지고 수감자들과 함께 다른 곳으로 이탈했다.\n\n...흐느끼는 듯한 웃음소리가 내내 뒤에서 따라오는 것만 같았다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#2].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's not an Abnormality we have to deal with, and the company never said that we had to engage them.\n\nI should always avoid battles against unknown entities.\n\nI tossed the sword on the ground before fleeing from the scene with the Sinners.\n\nA weeping laughter seemed to follow me the entire way back.
   PL: To nie Anomalia, z którą musimy się mierzyć, ani cel wyznaczony przez firmę.\n\nWalki z czymś nieznanym, jeśli nie jest konieczna, zawsze lepiej unikać.\n\nRzuciłem miecz na ziemię i razem z Grzesznikami oddaliłem się stamtąd.\n\n…Przez całą drogę miałem wrażenie, że ściga nas śmiech podobny do szlochu.

## Wydarzenie interaktywne [971016]: Red Tassel Choice (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

704. [Wydarzenie [971016] — nazwa] 붉은 색술 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].name
   limit: do 40 znaków
   EN: Red Tassel Choice
   PL: Czerwony Chwost: wybór
705. [Wydarzenie [971016] — opis] 돌담을 따라 걷는데, 검을 차고 있는 두 행인의 말 소리가 들렸다.\n\n"이곳 사람들도 딱해..."\n\n"뭐, 날개가 그렇게 하겠다는데 그저 깃털들이 무얼 할 수 있겠나."\n\n한 명의 옷차림이 조금 유별난 걸 보니, 외지의 사람일 수도 있을 것 같다.\n\n"하지만, 흑운회 놈들이 이렇게 치고 들어오는 것은 좀 과한 것 같은데."\n\n"그런 자잘한 것에 신경 쓰기엔, 날개는 이미 푸드덕 거리는 일에만 전념하고 있으니."\n\n지금의 S사에 대해 이야기 하는 것 같다.\n\n"마침 외지의 인물이 더 늘은 것 같군."\n\n어느새 앞을 걷던 자들이 멈추어 우리를 바라보고 있었다.\n\n"흑운회... 로는 보이지 않는군. 혼란한 뒷골목에서 한탕 하려는 양민으로 보이지도 않고."\n\n"그래, 자네는 작금의 상황을 어떻게 보는가?"\n\n무어라 답해야 할까.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].desc
   limit: do 1170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We hear a pair of voices as we walk alongside a stone fence. The two travelers are both carrying blades.\n\n"I pity the people here..."\n\n"Well, the decision of a Wing is absolute for its feathers. There is very little they can do about it."\n\nOne of them stands out—their clothing sets them apart from the locals. Maybe they're not from around here.\n\n"Still, to allow the Kurokumo Clan to make their way in here? That's too much."\n\n"The Wing cares about naught else but fluttering its wings. All else becomes insignificant."\n\nSounds like they're talking about the current S Corp.\n\n"More outsiders, I see. How convenient."\n\nThe pair stops in their tracks, then turns around to face us.\n\n"The Kurokumo Clan... no. You do not wear their garb. You don't appear to be peasants seeking to make some cash in the chaos of the Backstreets, either..."\n\n"Well, then. What do you outsiders think of the current climate?"\n\nHow should I answer this?
   PL: Gdy szliśmy wzdłuż kamiennego muru, usłyszałem rozmowę dwóch przechodniów z mieczami u pasa.\n\n“Szkoda tutejszych ludzi…”\n\n“Cóż, skoro Skrzydło tak postanowiło, co mogą zrobić zwykłe pióra.”\n\nJeden z nich jest dość osobliwie ubrany; może to ktoś nietutejszy.\n\n“Ale żeby tak wpuścić tu tych z Klanu Kurokumo, to chyba przesada.”\n\n“Skrzydło zajęte jest tylko trzepotaniem, nie w głowie mu takie drobiazgi.”\n\nChyba mówią o obecnym S Corp.\n\n“O, jak raz przybyło nam nietutejszych.”\n\nIdący przed nami nie wiadomo kiedy się zatrzymali i patrzyli na nas.\n\n“Klan Kurokumo… to nie wy. Na zwykły lud, który chce się obłowić w zamęcie Zaułków, też nie wyglądacie.”\n\n“A zatem, co sądzisz o obecnym położeniu?”\n\nCo odpowiedzieć?
706. [Wydarzenie [971016] — opcja 1 — opcja wyboru] 고래 싸움에 새우등이 터져나가는 건 도시 어디를 가나 같지 않나.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].options[#0].message
   limit: do 130 znaków
   EN: It's the City. That's just what happens to small fries getting mixed up in large-scale conflicts.
   PL: Czy nie wszędzie w Mieście tak jest? Gdzie drwa rąbią, tam wióry lecą.
707. [Wydarzenie [971016] — opcja 1 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)
708. [Wydarzenie [971016] — opcja 2 — opcja wyboru] 무념무상. 안타깝기는 하다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].options[#1].message
   limit: do 120 znaków
   EN: I have no thoughts regarding the matter. A pity, though.
   PL: Żadnych przemyśleń. Choć szkoda ich.
709. [Wydarzenie [971016] — opcja 2 — wariant 1 — rezultat wyboru] "안타깝다라..."\n\n검을 찬 자가 팔짱을 낀 채로 한숨을 푹 쉰다.\n\n"그래, 그리 생각할 수도 있겠지. 생각은 자유히 해야하는 법."\n\n"그러나 별 생각이 없을 것이라면, 함부로 안타까움을 느끼는 것도 죄악일 수 있음은 알았으면 좋겠군."\n\n둘은 어딘가 어두운 표정을 지으며, 등을 돌려 어딘가로 걸어나갔다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].options[#1].result[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A pity, you say..."\n\nThe sword-carrying man crosses his arms, then sighs.\n\n"Sure, I suppose that's one way of looking at it. A thought must remain free, indeed."\n\n"Yet, if you have no thoughts regarding the matter, do understand that to feel pity may be a sin of its own."\n\nThe pair walks away. They both wear a dark expression.
   PL: “Szkoda, powiadasz…”\n\nTen z mieczem krzyżuje ręce na piersi i ciężko wzdycha.\n\n“Cóż, można i tak na to patrzeć. Myśl winna być wolna.”\n\n“Wiedz jednak, że jeśli nie masz żadnych przemyśleń, to pochopne litowanie się też bywa grzechem.”\n\nObaj z posępnymi minami odwrócili się i gdzieś odeszli.

## Wydarzenie interaktywne [971017]: Bamboo Hat & Dopo Robe Choice (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

710. [Wydarzenie [971017] — nazwa] 삿갓 도포 선택지
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].name
   limit: do 50 znaków
   EN: Bamboo Hat & Dopo Robe Choice
   PL: Bambusowy Kapelusz i Szata: wybór
711. [Wydarzenie [971017] — opis] 눈 앞에 푸른 빛의 글자들이 둥둥 떠다닌다.\n\n글자들은 비슷한 단어들이 줄줄이 쓰여 있어 이해가 어려운 것 같다.\n\n'옳은 것을 옳다 하고 그른 것을 그르다 함이 옳지 않으며,'\n\n'그른 것을 옳다 하고 옳은 것을 그르다 함이 옳지 않음이 아니다.'\n\n'그른 것을 옳다 하고 옳은 것을 그르다 함이 그른 것이 아니며,'\n\n'옳다는 것을 옳다 하고 그른 것을 그르다고 함이 도리어 이 그른 것을 옳다 함이다.'\n\n...이 말에 대한 감상이 필요한 걸까?\n\n무슨 뜻일까.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shimmering blue letters float before you.\n\nThe way that these similar words are ordered makes it difficult to understand what it's trying to say.\n\nTo say what is right is right and what is wrong is wrong is not right,\n\nbut that is not to say that to say what is wrong is right and right is wrong is wrong.\n\nTo say that what is wrong is right and right is wrong is not wrong,\n\nand to say that what is right is right and what is wrong is wrong is, in turn, to say that this wrong is right.\n\n... Does it want my impression of these words?\n\nWhat is it talking about?
   PL: Przed oczami unoszą się litery z niebieskiego światła.\n\nPodobne słowa ciągną się rzędami, więc trudno cokolwiek z nich zrozumieć.\n\n‘Nazywać słuszne słusznym, a błędne błędnym - to niesłuszne,’\n\n‘a nazywać błędne słusznym, a słuszne błędnym - to nie jest niesłuszne.’\n\n‘Nazywać błędne słusznym, a słuszne błędnym - to nie błąd,’\n\n‘a nazywać słuszne słusznym, a błędne błędnym - to właśnie nazywać ten błąd słusznym.’\n\n…Czy ktoś oczekuje mojego zdania o tych słowach?\n\nCo to może znaczyć?
712. [Wydarzenie [971017] — opcja 1 — opcja wyboru] 옳고 그름이 가장 중요한 것일까? 중요한 건 다른 것이라고 말한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].options[#0].message
   limit: do 180 znaków
   EN: What is 'right' and what is 'wrong'... is it really that important to tell which is which? Say that what really matters is something else.
   PL: Czy słuszne i błędne to naprawdę najważniejsze? Powiedzieć, że ważne jest coś innego.
713. [Wydarzenie [971017] — opcja 1 — podpowiedź efektu] 색욕 · 오만 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Pride Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Oddech)
714. [Wydarzenie [971017] — opcja 2 — opcja wyboru] 그래도 옳은 것을 옳다고 말해야 한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].options[#1].message
   limit: do 120 znaków
   EN: Still, it must be said that what is right, is right.
   PL: Mimo wszystko słuszne trzeba nazywać słusznym.
715. [Wydarzenie [971017] — opcja 2 — podpowiedź efektu] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].options[#1].messageDesc
   (powtórzenie elementu 707 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971021]: Factory Laborer (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

716. [Wydarzenie [971021] — nazwa] 공장 노동자
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].name
   limit: do 40 znaków
   EN: Factory Laborer
   PL: Robotnik fabryczny
717. [Wydarzenie [971021] — opis] 바쁘게 돌아가는 어느 시계 공장.\n\n"!@#$!#$#!$@#$!$#@$."\n\n번쩍이는 구두에 빳빳한 양복을 차려입은 공장주가 기름때 묻은 작업복 입은 직원들한테 고래고래 소리 지른다.\n\n그러다 갑자기 무언가를 보더니, 한 직원에게 다가가 쌍심지를 켜고 화를 내기 시작했다.\n\n일하기에도 정신없던 직원은 잔뜩 당황해 무언가 말하려 하지만, 너무 느린 나머지 입을 떼는 것조차 한세월이 걸린다.\n\n답답해 죽겠다는 듯, 공장주가 녹음기까지 꺼내 자기 목소리를 들려주지만, 소통이 되질 않는다.\n\n"방금 카메라를 확인해 보니 2시간을 잤더군. 할 말이 있나?"\n\n"공… … … … … …"\n\n"… … 장… … … …"\n\n"좀 빨리빨리 말해보게!"\n\n이 상황을 해결할 정보가 주변에 있지 않을까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just another busy, busy watch factory.\n\n"!@#$!#$#!$@#$!$#@$."\n\nA man in shiny dress shoes and a clean set of suit, clearly the factory's owner, is shouting at his employees in dirty, oil-gunked work clothes.\n\nSomething seems to catch his eye, causing him to glare at one of the employees and scream with anger.\n\nThe employee, who is already occupied with his work, gets flustered and tries to say something. But it takes him ages to even open his mouth.\n\nThe owner pulls out a recorder in a frustrated attempt to communicate, but it doesn't help.\n\n"I just checked the security camera. You've been napping for two whole hours! Explain yourself."\n\n"F… … … a… … …"\n\n"… … c… … … t…"\n\n"Can't you speak any faster, man?!"\n\nMaybe there's something around here to resolve this situation?
   PL: Pewna fabryka zegarów pracuje pełną parą.\n\n“!@#$!#$#!$@#$!$#@$.”\n\nWłaściciel fabryki w lśniących butach i sztywnym garniturze wrzeszczy na pracowników w umorusanych smarem kombinezonach.\n\nNagle coś zauważa, podchodzi do jednego z pracowników i wpada w szał.\n\nPracownik, i tak oszołomiony robotą, próbuje coś powiedzieć, ale jest tak powolny, że samo otwarcie ust zajmuje mu wieki.\n\nWłaściciel, jakby zaraz miał umrzeć z irytacji, wyjmuje nawet dyktafon i puszcza mu własny głos, ale porozumieć się nie sposób.\n\n“Właśnie sprawdziłem kamery. Przespałeś dwie godziny. Masz coś do powiedzenia?”\n\n“Pro… … … … … …”\n\n“… … szę… … … …”\n\n“Mówże szybciej!”\n\nMoże gdzieś w pobliżu są informacje, które pomogą rozwiązać tę sytuację?
718. [Wydarzenie [971021] — opcja 1 — opcja wyboru] 공장을 전체적으로 살펴본다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#0].message
   limit: do 120 znaków
   EN: Take a look around the factory.
   PL: Rozejrzeć się po całej fabryce.
719. [Wydarzenie [971021] — opcja 1 — podpowiedź efektu] 탐식 · 오만 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Pride Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Drżenie)
720. [Wydarzenie [971021] — opcja 2 — opcja wyboru] 공장주와 직원을 면밀히 살펴본다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#1].message
   limit: do 120 znaków
   EN: Take a good look at the factory owner and the employee.
   PL: Dokładnie przyjrzeć się właścicielowi i pracownikowi.
721. [Wydarzenie [971021] — opcja 2 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gloom & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

## Wydarzenie interaktywne [971022]: T Corp. Tax Collection (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

722. [Wydarzenie [971022] — nazwa] T사 세금 징수
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].name
   limit: do 40 znaków
   EN: T Corp. Tax Collection
   PL: Pobór podatków T Corp.
723. [Wydarzenie [971022] — opis] T사 거리, 시간 징수자가 한 사람을 붙잡고 세금을 징수하고 있다.\n\n"납부는 시간으로 하십니까? 아니면 돈으로 하십니까?"\n\n"그러니까… 저희는 시간세를 다 냈다니까요! 거기다가 3억 안이라니…"\n\n"기부 증여세로 인해 발생한 시간세입니다."\n\n"설마 저번에 뒷골목 아이들에게 나눠준 시간 때문에 이러는 거예요?"\n\n"300시간을 기부했을 뿐인데, 3억 안을 시간세로 내야 하는 건 이상하잖아요!"\n\n"T사의 징세 계산은 언제나 정확합니다."\n\n시간 징수자가 제압을 위해 시민에게 성큼성큼 다가간다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A random T Corp. street. A Collection Staff is collecting taxes from someone.\n\n"Will you be making your payments in time, or in cash?"\n\n"Like I said, we already paid our Time Taxes in full! Besides, three-hundred-million Ahn? That's absurd...!"\n\n"The records state that you have accrued additional Time Tax responsibilities due to the donation gift tax."\n\n"No way. Is this because I gave away my time to those kids in the Backstreets?"\n\n"I only gave them three hundred hours, so how the hell does that transform into a three-hundred-million Ahn in taxes?! That doesn't make any sense!"\n\n"Tax calculations in T Corp. are always exceptionally accurate."\n\nThe Time Collector strides toward the citizen to neutralize them.
   PL: Na ulicy T Corp. poborca czasu zatrzymał pewnego człowieka i ściąga od niego podatek.\n\n“Płaci pan czasem czy pieniędzmi?”\n\n“Mówię przecież… zapłaciliśmy cały podatek od czasu! A do tego trzysta milionów ahn…”\n\n“To podatek od czasu naliczony z tytułu podatku od darowizny.”\n\n“Chyba nie chodzi o ten czas, który niedawno rozdałem dzieciom z Zaułków?”\n\n“Podarowałem raptem trzysta godzin, a mam zapłacić trzysta milionów ahn podatku od czasu? To chore!”\n\n“Wyliczenia podatkowe T Corp. są zawsze dokładne.”\n\nPoborca czasu wielkimi krokami podchodzi do obywatela, żeby go obezwładnić.
724. [Wydarzenie [971022] — opcja 1 — opcja wyboru] 말을 건다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].options[#0].message
   limit: do 120 znaków
   EN: Talk to them.
   PL: Zagadnąć.
725. [Wydarzenie [971022] — opcja 1 — podpowiedź efektu] 우울 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].options[#0].messageDesc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Wydarzenie [971022] — opcja 2 — opcja wyboru] 지나친다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].options[#1].message
   limit: do 120 znaków
   EN: Walk away.
   PL: Przejść obok.
727. [Wydarzenie [971022] — opcja 2 — wariant 1 — rezultat wyboru] 징수소에서 잘 이야기하는 수밖에 없어 보인다.\n\n직접 나선다고 변하는 건 없다.\n\n문득, 이 생각이 T사를 이렇게 만든 거라는 생각에 말을 걸어보려 했지만…\n\n이미 시민은 가진 시간을 빼앗기고 한없이 느려졌다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971022].options[#1].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looks like he'll have to defend himself somehow at the Collections Office.\n\nIt's not like you can change anything by stepping in.\n\n... You suddenly come to a realization that this is the kind of thought that transformed T Corp. to a place like this. You whip around and try to intervene...\n\n... But the Time Collector had already extracted time from the citizen, slowing him to a crawl.
   PL: Wygląda na to, że zostaje mu tylko dogadać się w urzędzie poboru.\n\nNasze wtrącanie się niczego nie zmieni.\n\nNagle dotarło do mnie, że to właśnie takie myślenie uczyniło T Corp. tym, czym jest, więc chciałem go zagadnąć, ale…\n\nobywatelowi już odebrano cały czas, jaki miał, i stał się bezgranicznie powolny.

## Wydarzenie interaktywne [971023]: Streets of T Corp. (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

728. [Wydarzenie [971023] — nazwa] T사 거리
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].name
   limit: do 40 znaków
   EN: Streets of T Corp.
   PL: Ulica T Corp.
729. [Wydarzenie [971023] — opis] 저마다 다른 시간을 가진 사람들이 느리고 빠르게 말하고, 행동한다.\n\n그 어긋남에서 오는 기이한 소리가 거리를 불균형으로 가득 채운다.\n\n그때, 시계를 바라보는 두 사람이 시야를 스쳐 간다.\n\n부유해 보이는 청년은 시간이 많아 보이는데도 바쁜 걸음으로 거리 쪽으로 향하고\n\n노인으로 보이는 사람은 시간이 부족해 보이는데도 여유로운 표정으로 골목길로 들어선다.\n\n누구를 따라가 볼까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: People from all walks of life, all with different hours to spend in a given day, speak and move about in varying speeds.\n\nThe sound coming from this odd inequality fills the street with incongruence.\n\nTwo people catch your attention in that chaos.\n\nA rich-looking youth, despite his apparent time affluence, is walking in a brisk pace toward the streets...\n\n... and a poor-looking old man, despite his apparent time poverty, is slowly walking into an alley with a leisurely look on his face.\n\nWho to follow?
   PL: Ludzie, z których każdy ma inny czas, mówią i poruszają się to wolno, to szybko.\n\nDziwaczne dźwięki biorące się z tego rozjechania wypełniają ulicę nierównowagą.\n\nWtedy przed oczami przemykają mi dwie osoby wpatrzone w zegarki.\n\nZamożnie wyglądający młodzieniec, choć zdaje się mieć mnóstwo czasu, śpieszy w stronę ulicy,\n\na ktoś, kto wygląda na starca, choć czasu ma chyba niewiele, ze spokojną miną skręca w zaułek.\n\nZa kim pójść?
730. [Wydarzenie [971023] — opcja 1 — opcja wyboru] 청년을 따라가본다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#0].message
   limit: do 120 znaków
   EN: Follow the youth.
   PL: Pójść za młodzieńcem.
731. [Wydarzenie [971023] — opcja 1 — podpowiedź efektu] 오만 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
732. [Wydarzenie [971023] — opcja 2 — opcja wyboru] 노인을 따라가본다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#1].message
   limit: do 120 znaków
   EN: Follow the old man.
   PL: Pójść za starcem.
733. [Wydarzenie [971023] — opcja 2 — podpowiedź efektu] 나태 · 색욕 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Lust Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Drżenie)
734. [Wydarzenie [971023] — opcja 3 — opcja wyboru] 누구도 쫓아가지 않는다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#2].message
   limit: do 120 znaków
   EN: Don't follow anyone.
   PL: Nie iść za nikim.
735. [Wydarzenie [971023] — opcja 3 — wariant 1 — rezultat wyboru] 저들은 저들의 시간을 보내고 있을 뿐이다.\n\n그럼 우리도 저 사람들을 쫓아가지 말고, 우리의 시간을 보내야지.\n\n불공평한 시간에 대해 생각하며 거리를 걸었다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#2].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They're just two people minding their own business, spending their own time as they see fit.\n\nWhy go after them? Let's just spend our time as we see fit.\n\nYou continue down the street, your head brimming with thoughts of time inequality.
   PL: Oni po prostu spędzają swój czas.\n\nTo i my nie będziemy za nimi chodzić, tylko spędzimy swój.\n\nSzedłem ulicą, myśląc o niesprawiedliwym czasie.

## Wydarzenie interaktywne [971024]: Yurodiviye Hideout (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

736. [Wydarzenie [971024] — nazwa] 유로지비 아지트
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].name
   limit: do 40 znaków
   EN: Yurodiviye Hideout
   PL: Kryjówka Jurodiwych
737. [Wydarzenie [971024] — opis] 유로지비들의 비밀 아지트. 그곳에서는 성자가 전해준 글을 한 활동단원이 열심히 낭독하고 있다.\n\n"우리는 이제 공장주, 유산계급, 그리고 날개의 부품이 되었다."\n\n"적나라한 이해관계, 무정한 금전 관계 이외에 도시의 사람들 사이, 다른 어떤 관계가 남았는가?"\n\n"그러니 우리는 차가운 동전 대신, 서로 필요한 따스한 것을 교환하여 서로를 이해하고, 끝없이 나눌 것이다!"\n\n"둥지의 법은 가진 자의 안전을 위한 부산물이자, 가지지 못한 자를 지배할 족쇄에 불과하지 않은가?"\n\n"그렇다면 우리는 둥지의 법을 거스르고, 가지지 못한 자의 분노를 보여줄 것이다!"\n\n"유로지비가 끝에 잃을 것이라고는 사슬뿐이요, 얻을 것은 배곯는 일 하나 없는 세상이다!"\n\n그 순간, 낭독하던 활동단원이 우리를 가리켰다.\n\n뭐라도 반응하지 않으면 안 될 것 같다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].desc
   limit: do 1180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A secret hideout of the Yurodiviye. A Yurodivy is fervently reciting the texts given to them by the Saint.\n\n"We have become nothing but cogs in a machine that exists solely for the industrialists, the bourgeoisie, and the Wings."\n\n"What else, what other human relation remains among the Citizens but the narrow self-interest and heartless bonds created by capital?\n\n"Thus, we shall cast aside the cold, unfeeling metal we call coin; instead, we shall trade our warmth with one another based on our needs!"\n\n"To the haves, the laws of the Nests are shields that protect their privileges; yet, to the have-nots, they are chains that shackle us!"\n\n"Then we shall defy the laws of the Nest! We shall show them the wrath of the have-nots!"\n\n"All that the Yurodiviye have to lose is our chains; all that we have to gain is a world without hunger!"\n\nThe Yurodivy suddenly points in our direction.\n\nLooks like we're going to have to say something.
   PL: Tajna kryjówka Jurodiwych. Jeden z aktywistów żarliwie odczytuje tam tekst przekazany przez świętego.\n\n“Staliśmy się trybikami fabrykantów, klas posiadających i Skrzydeł.”\n\n“Jakaż inna więź została między ludźmi Miasta prócz nagiego interesu i bezdusznej gotówki?”\n\n“Dlatego zamiast zimnych monet będziemy wymieniać ciepło, którego sobie nawzajem potrzebujemy, by się rozumieć i dzielić się bez końca!”\n\n“Czyż prawo Gniazda nie jest jedynie produktem ubocznym bezpieczeństwa posiadaczy i kajdanami, którymi mają władać nad tymi, którzy nie mają nic?”\n\n“A zatem sprzeciwimy się prawu Gniazda i pokażemy gniew tych, którzy nie mają nic!”\n\n“Jurodiwi nie mają nic do stracenia prócz swych kajdan, a do zdobycia mają świat, w którym nikt nie chodzi głodny!”\n\nW tej chwili czytający aktywista wskazał na nas.\n\nChyba trzeba jakoś zareagować.
738. [Wydarzenie [971024] — opcja 1 — opcja wyboru] 도, 도시의 유로지비여, 단결하라!
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].options[#0].message
   limit: do 120 znaków
   EN: T-the Yurodiviye of the City, Unite!
   PL: J-Jurodiwi Miasta, łączcie się!
739. [Wydarzenie [971024] — opcja 1 — podpowiedź efektu] 분노 · 질투 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Envy & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
740. [Wydarzenie [971024] — opcja 2 — opcja wyboru] 좋은 생각이지만, 제대로 실행될 리 없어.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].options[#1].message
   limit: do 120 znaków
   EN: I like the idea, but there's no way it'll work right.
   PL: Dobry pomysł, ale nie ma szans, żeby się udał.
741. [Wydarzenie [971024] — opcja 2 — wariant 1 — rezultat wyboru] 수감자의 말에 주변의 분위기가 싸늘하게 굳는다.\n\n대장으로 보이는 활동단원이 문을 가리키며 나가라 눈짓한다.\n\n화를 입기 전에, 빠르게 아지트에서 빠져나갔다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].options[#1].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As soon as the Sinner finishes speaking, the room immediately falls cold and silent.\n\nThe Yurodivy who appears to be their leader points at the door and motions you to leave.\n\nYou leave the place before something happens.
   PL: Po słowach Grzesznika atmosfera dookoła lodowacieje.\n\nAktywista, który wygląda na przywódcę, wskazuje drzwi i daje znak, żebyśmy wyszli.\n\nZanim spotkało nas coś złego, szybko wynieśliśmy się z kryjówki.

## Wydarzenie interaktywne [971025]: The Timekilling Scene (ActionEvents_Mirror4)
- plik gry: `ActionEvents_Mirror4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

742. [Wydarzenie [971025] — nazwa] 시간살인현장
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].name
   limit: do 40 znaków
   EN: The Timekilling Scene
   PL: Miejsce zabójstwa czasu
743. [Wydarzenie [971025] — opis] 시간 살인마에게 당해 멈춰버린 피해자가 있다.\n\n시공간 전위 중첩 현상 때문에 만지는 것조차 불가능하다.\n\n이 사람을 도울 방법이 없을까?
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a victim of the Time Ripper.\n\nYou can't even touch them thanks to the spatio-temporal displacement superposition phenomenon.\n\nIs there anything you can do here to help?
   PL: Jest tu ofiara, która zastygła w bezruchu po ataku Rozpruwacza Czasu.\n\nZ powodu nakładania się przesunięć czasoprzestrzennych nie da się jej nawet dotknąć.\n\nCzy da się jakoś pomóc temu człowiekowi?
744. [Wydarzenie [971025] — opcja 1 — opcja wyboru] 돕는다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].options[#0].message
   limit: do 120 znaków
   EN: Try to help.
   PL: Pomóc.
745. [Wydarzenie [971025] — opcja 1 — podpowiedź efektu] 나태 · 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
746. [Wydarzenie [971025] — opcja 2 — opcja wyboru] 무시한다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].options[#1].message
   limit: do 120 znaków
   EN: Ignore them and move on.
   PL: Zignorować.
747. [Wydarzenie [971025] — opcja 2 — wariant 1 — rezultat wyboru] 시간 살인마를 쫓아야 한다.\n\n이곳에서 낭비할 시간은 없다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You have to go after the Time Ripper.\n\nNo time to waste.
   PL: Musimy ścigać Rozpruwacza Czasu.\n\nNie ma czasu do stracenia.

## Wydarzenie interaktywne [971055]: Bizarre Machine (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

748. [Wydarzenie [971055] — nazwa] 기묘한 기계
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].name
   limit: do 40 znaków
   EN: Bizarre Machine
   PL: Dziwaczna maszyna
749. [Wydarzenie [971055] — opis] 눈 앞에 기묘한 기계와 단 한 닢의 동전이 있다.\n\n기계에는 마치 이 곳에 넣으라는 듯 유난히 반짝거리는 동전 투입구가 보인다.\n\n그 앞에 서자, 어디선가 기계적인 목소리가 들려온다.\n\n“당신의 운을 시험해 보세요!”\n\n그건 기계에서 나오는 소리였을까, 아니면 공간 그 자체가 내게 속삭이는 것이었을까.\n\n무언가에 홀린 듯 동전을 집어 들고 투입구에 넣으려다가, 간신히 정신을 붙잡고 고민에 빠졌다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's a bizarre-looking machine. In front of it is a coin.\n\nThen there's a twinkling, glowing coin slot on the machine—it's almost enticing us to deposit the coin inside it.\n\nA disembodied, mechanical voice echoes from somewhere when we walk up to the machine.\n\n"Test your luck!"\n\nWhere did that vocalization come from? Did it come from within the machine, or was it this space itself whispering to me?\n\nI barely catch myself after absentmindedly picking up the coin and walking up to the machine's coin slot. I should think this through.
   PL: Przed nami stoi dziwaczna maszyna, a obok leży jedna jedyna moneta.\n\nNa maszynie wyjątkowo kusząco połyskuje otwór na monety, jakby zapraszał, żeby ją tam wrzucić.\n\nGdy stanąłem przed nią, skądś rozległ się mechaniczny głos.\n\n“Wypróbuj swoje szczęście!”\n\nCzy ten głos dobiegał z maszyny, czy to sama przestrzeń mi szeptała?\n\nJak urzeczony podniosłem monetę i już miałem ją wrzucić, ale w ostatniej chwili się opamiętałem i zacząłem się zastanawiać.
750. [Wydarzenie [971055] — opcja 1 — opcja wyboru] 동전만 가져간다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#0].message
   limit: do 120 znaków
   EN: Just take the coin.
   PL: Zabrać tylko monetę.
751. [Wydarzenie [971055] — opcja 1 — wariant 1 — rezultat wyboru] 자세히 보니, 이 동전은 던전 속에서 사용할 수 있는 것과 닮아 있다.\n\n…이 기계에 넣어 어떤 일이 일어날 지 가늠도 되지 않는 결과를 지켜보는 것 보단, 작고 확실한 이득을 챙기는 것이 나을 지도 모른다.\n\n동전만 챙겨 기계 앞을 떠났다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#0].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On closer examination, this coin could come in useful in the dungeon.\n\n... We should quit while we're ahead, even for a small gain. Much better than gambling this coin away into that suspicious machine for some unknown, mysterious outcome we have no way of gauging.\n\nWe pocket the coin and leave the machine.
   PL: Przy bliższych oględzinach moneta przypomina te, których można używać w lochu.\n\n…Może lepiej zgarnąć mały, ale pewny zysk, niż wrzucać ją do maszyny i patrzeć na skutki, których nie sposób przewidzieć.\n\nZabrałem tylko monetę i odszedłem od maszyny.
752. [Wydarzenie [971055] — opcja 2 — opcja wyboru] 투입구에 동전을 넣는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#1].message
   limit: do 120 znaków
   EN: Insert the coin in the slot.
   PL: Wrzucić monetę do otworu.
753. [Wydarzenie [971055] — opcja 2 — podpowiedź efektu] ???
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#1].messageDesc
   limit: do 120 znaków
   EN: ???
   PL: ???
754. [Wydarzenie [971055] — opcja 2 — wariant 1 — rezultat wyboru] 동전이 찰카닥거리는 소리를 내며 투입구 안으로 빨려들어갔다.\n\n“#%^*@%@!!#@$%”\n\n형언할 수 없는 기괴한 소리가 그 안에서 울리는 것 같더니, 이내 기계는 배출구 같은 곳으로 무언가를 뱉어내듯 내보냈다.\n\n무슨 일인지 파악할 새도 없이, 기계는 어디론가 사라졌다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The slot sucks the coin inside with a clack.\n\n“#%^*@%@!!#@$%”\n\nThe machine makes a strange, ineffable and unsettling noise. After a moment, it spits out something from its... vent-like apparatus.\n\nIt zooms off to somewhere before we even get a chance to realize what happened.
   PL: Moneta z brzękiem wpadła do otworu.\n\n“#%^*@%@!!#@$%”\n\nZe środka chyba dobiegł nieopisanie dziwaczny dźwięk, a zaraz potem maszyna wypluła coś przez coś w rodzaju wylotu.\n\nZanim zdążyliśmy zrozumieć, co się dzieje, maszyna gdzieś zniknęła.
755. [Wydarzenie [971055] — opcja 2 — wariant 2 — rezultat wyboru] 동전이 찰카닥거리는 소리를 내며 투입구 안으로 빨려들어갔다.\n\n“……”\n\n그리곤 아무런 소리도 내지 않았다.\n\n“아이, 돈 먹었네 이거!”\n\n수감자 중 한 명이 기계를 두드리려고 앞으로 나서는 순간, 기계는 어디론가 사라져버렸다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971055].options[#1].result[#1]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The slot sucks the coin inside with a clack.\n\n"……"\n\nThen nothing.\n\n"Aw, darnit! It ate the coin!"\n\nOne of the Sinners stomps forward to beat up the machine, but it zooms off to somewhere before we even get a chance to see what would happen.
   PL: Moneta z brzękiem wpadła do otworu.\n\n“…”\n\nI zapadła cisza.\n\n“Ech, zjadła kasę!”\n\nW chwili, gdy jeden z Grzeszników wystąpił, żeby walnąć w maszynę, ta gdzieś zniknęła.

## Wydarzenie interaktywne [971056]: Carnival of La Manchaland (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

756. [Wydarzenie [971056] — nazwa] 라만차랜드의 카니발
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].name
   limit: do 40 znaków
   EN: Carnival of La Manchaland
   PL: Karnawał w La Manchalandzie
757. [Wydarzenie [971056] — opis] “영원토록 이어지는… 축복의 카니발…”\n\n탄성과 미소가 어우러진 그 퍼레이드는 멀리서도, 가까이서 보아도 화려하기 그지 없다.\n\n노랫말처럼, 이대로 영원히 행복한 행렬이 이어질 것만 같다.\n\n“앗.”\n\n누군가의 짧은 목소리가 울려퍼졌나 싶더니, 딸깡 하는 소리와 함께 바닥에 녹슨 주사기 하나가 떨어졌다.\n\n“피, 피야! 피가 있어!”\n“하, 한 방울만…!”\n\n이윽고 행렬은 와해되고 모두가 그 주사기를 향해 미친 듯이 달려들었다.\n주변에 무엇이 있든, 신경쓰지 않는 모양이다. 방해된다면 즉시 찢어 죽일 것만 같은 눈빛이다.\n\n저들을 말려야 할까?
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "In this endlessly... this eternally... blessed carnival..."\n\nThe parade brings happy exclamations and smiles to the spectators. It's gaudy and extravagant no matter where or how we look at it.\n\nIt's just like the lyrics... it feels as though the carnival really is eternally blessed to go on forever.\n\n"Oh."\n\nSomeone lets out a brief cry of pain, and a rusty syringe clatters to the ground.\n\n"B-blood! Blood!"\n"J-just a drop, please...!"\n\nThe parade falls apart immediately as everyone rushes madly toward the syringe.\nIt's like they don't even realize who or what's around them; they seem just about ready to rip apart whatever that stands in their way.\n\nShould we stop them?
   PL: “Wieczny… karnawał błogosławieństwa…”\n\nParada pełna zachwytów i uśmiechów olśniewa przepychem, czy patrzeć z daleka, czy z bliska.\n\nJak w słowach piosenki, ten szczęśliwy pochód zdaje się trwać wiecznie.\n\n“Ach.”\n\nCzyjś krótki okrzyk poniósł się echem i z brzękiem upadła na ziemię zardzewiała strzykawka.\n\n“K-krew! Tu jest krew!”\n“J-jedną kropelkę…!”\n\nPochód natychmiast się rozpadł i wszyscy jak szaleni rzucili się do strzykawki.\nNie obchodzi ich, co jest dookoła. Patrzą tak, jakby gotowi byli rozszarpać każdego, kto stanie im na drodze.\n\nPowstrzymać ich?
758. [Wydarzenie [971056] — opcja 1 — opcja wyboru] 말린다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].options[#0].message
   limit: do 120 znaków
   EN: Try to stop them.
   PL: Powstrzymać ich.
759. [Wydarzenie [971056] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Sloth Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
760. [Wydarzenie [971056] — opcja 2 — opcja wyboru] 무시한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].options[#1].message
   limit: do 120 znaków
   EN: Ignore them.
   PL: Zignorować.
761. [Wydarzenie [971056] — opcja 2 — wariant 1 — rezultat wyboru] 아무 일도 일어나지 않았다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].options[#1].result[#0]
   limit: do 120 znaków
   EN: Nothing happened.
   PL: Nic się nie stało.

## Wydarzenie interaktywne [971057]: The Carousel (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

762. [Wydarzenie [971057] — nazwa] 회전목마
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].name
   limit: do 40 znaków
   EN: The Carousel
   PL: Karuzela
763. [Wydarzenie [971057] — opis] 저건… 회전목마일까.\n\n어둑한 공간 속에서 혼자 눈이 부실 정도로 빛나고 있는 건물이 보인다.\n\n“…….”\n\n“어머, 무슨 일 있니?”\n\n“응? 아, 아닐세…”\n\n저 회전목마가 신경쓰이는 수감자도 더러 보이는 것 같다.\n\n한 번 짚어보고 넘어가야 할까?
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Is that... a carousel?\n\nThere's an incandescent, almost blindingly bright structure radiating brightly in this dark space.\n\n“…….”\n\n"Oh my, something wrong?"\n\n"Hm? N-nay, 'tis naught to worry."\n\nThe carousel seems to be occupying some Sinners' minds.\n\nShould we stop by?
   PL: Czy to… karuzela?\n\nW mrocznej przestrzeni widać budowlę, która jako jedyna świeci aż do oślepienia.\n\n“…”\n\n“Ojej, coś się stało?”\n\n“Hę? A-ależ nic to…”\n\nWidzę, że karuzela nie daje spokoju niejednemu Grzesznikowi.\n\nMoże jednak warto się jej przyjrzeć?
764. [Wydarzenie [971057] — opcja 1 — opcja wyboru] 회전목마를 붙잡는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].options[#0].message
   limit: do 120 znaków
   EN: Stop by the carousel.
   PL: Uchwycić się karuzeli.
765. [Wydarzenie [971057] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].options[#0].messageDesc
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [Wydarzenie [971057] — opcja 2 — opcja wyboru] 위험하다. 그냥 지나가자.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].options[#1].message
   limit: do 120 znaków
   EN: Seems dangerous. Let's move on.
   PL: Niebezpieczne. Lepiej przejść obok.
767. [Wydarzenie [971057] — opcja 2 — wariant 1 — rezultat wyboru] 아무 일도 일어나지 않았다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971057].options[#1].result[#0]
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971058]: Refracted Sleeping Bag of a Bygone Day (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

768. [Wydarzenie [971058] — nazwa] 굴절된 지난 날의 침낭
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].name
   limit: do 60 znaków
   EN: Refracted Sleeping Bag of a Bygone Day
   PL: Załamany Śpiwór Minionych Dni
769. [Wydarzenie [971058] — opis] 쌔액거리는 소리가 들리나 싶더니, 그 곳엔 이미 기이한 형상의 무언가가 있었다.\n\n환상체로 보이는 그것은, 숨을 쉬기 어려운지 애달픈 소리를 내며 불규칙적인 호흡을 하고 있다.\n\n저건, 울고 있는 걸까.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something is breathing heavily. The source of it, its form strange, lay there.\n\nIt appears to be an Abnormality. The thing is struggling to even breathe—its every breath is laborious and irregular.\n\nIs it... crying?
   PL: Rozległ się świszczący odgłos, a tam już było coś o dziwacznym kształcie.\n\nTo coś, z wyglądu Anomalia, oddycha nierówno i wydaje żałosne dźwięki, jakby z trudem łapało powietrze.\n\nCzy ono… płacze?
770. [Wydarzenie [971058] — opcja 1 — opcja wyboru] 숨소리를 듣는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].options[#0].message
   limit: do 120 znaków
   EN: Listen to the breathing.
   PL: Wsłuchać się w oddech.
771. [Wydarzenie [971058] — opcja 1 — podpowiedź efektu] 오만 · 질투 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Pride & Envy Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)
772. [Wydarzenie [971058] — opcja 2 — opcja wyboru] 귀를 막는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].options[#1].message
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [Wydarzenie [971058] — opcja 2 — wariant 1 — rezultat wyboru] 계속 그 소리를 듣고 있자니, 마음이 쓰라린 기분이 든다.\n\n메스꺼운 기분이 들어 다른 수감자들을 쳐다보니, 수감자들 역시 무언가 이상함을 느낀 듯 머리를 짚거나 식은땀을 흘리고 있다.\n\n“귀, 귀라도 막아. 이거… 계속 듣다간 정신이 나가 버릴 것 같다고.”\n\n수감자들에게 똑같이 지시하니, 이윽고 조금씩 괜찮아지는 것을 느낀다.\n\n…환상체는 좀 더 그 소리를 내다가, 이내 잠잠해졌다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].options[#1].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Listening to the pained breathing is heartrending.\n\nThe sheer sensation was so overwhelming that it was making me nauseous. The Sinners weren't doing much better, either; they were either grabbing their heads or were slowly getting drenched in cold sweat.\n\n"P-plug your ears. I think this... this sound's driving me insane."\n\nI tell the rest of the Sinners to follow suit, and we slowly start to feel better.\n\n... The Abnormality continued to make that noise for a while, before falling completely silent.
   PL: Im dłużej słucham tego dźwięku, tym bardziej ściska mi się serce.\n\nRobi mi się niedobrze. Spoglądam na pozostałych Grzeszników: oni też chyba czują, że coś jest nie tak, bo łapią się za głowy albo zlewa ich zimny pot.\n\n“Z-zatkajcie chociaż uszy. Jak dłużej będę tego słuchać, chyba odbije mi szajba.”\n\nKażę pozostałym Grzesznikom zrobić to samo i po chwili czuję, że powoli robi się lepiej.\n\n…Anomalia jeszcze przez chwilę wydawała ten dźwięk, po czym ucichła.

## Wydarzenie interaktywne [971059]: Refracted Four-hundred Roses (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

774. [Wydarzenie [971059] — nazwa] 굴절된 사백송이의 장미
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].name
   limit: do 40 znaków
   EN: Refracted Four-hundred Roses
   PL: Załamane Czterysta Róż
775. [Wydarzenie [971059] — opis] 선혈을 머금은 꽃잎은 당장이라도 핏물을 떨어뜨릴 것만 같이 붉다.\n\n어디선가 그 꽃잎에 혈액을 모아 나누어주고 있는 줄기 역시 검붉은 색으로 기이하게 휘어져있다.\n\n그 줄기에는 섬뜩할 정도로 날카로운 가시가 빽빽하게 솟아나 있다.\n\n문득, 그 가시를 하나 부러뜨리면, 새빨간 혈액이 흘러나오지 않을까, 라는 호기심이 피어올랐다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The bloodsteeped petals are so crimson that one might almost mistake it to be bleeding.\n\nIts stems, siphoning blood from somewhere to feed the petals, are twisted, dark, and red.\n\nVicious and sharp thorns riddle its skin.\n\nBut curiosity takes hold—perhaps breaking off a thorn might cause it to bleed?
   PL: Płatki nasiąknięte świeżą krwią są tak czerwone, jakby zaraz miały z nich skapywać krople.\n\nŁodyga, która skądś zbiera krew i rozprowadza ją po płatkach, też jest czerwono-czarna i dziwacznie powykręcana.\n\nGęsto wyrastają z niej przerażająco ostre kolce.\n\nNagle zakiełkowała we mnie ciekawość: czy gdyby odłamać jeden kolec, popłynęłaby z niego szkarłatna krew?
776. [Wydarzenie [971059] — opcja 1 — opcja wyboru] 가시를 부러뜨린다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].options[#0].message
   limit: do 120 znaków
   EN: Break off a thorn.
   PL: Odłamać kolec.
777. [Wydarzenie [971059] — opcja 1 — podpowiedź efektu] 색욕 · 질투 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Envy Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
778. [Wydarzenie [971059] — opcja 2 — opcja wyboru] 하지 않는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].options[#1].message
   limit: do 120 znaków
   EN: Don't do that.
   PL: Nie robić tego.
779. [Wydarzenie [971059] — opcja 2 — wariant 1 — rezultat wyboru] 호기심은 보통 위험과 맞닿아 있는 편이 잦았다.\n\n이번엔 굳이 자극하지 말고 지나가는 것이 나을 것 같다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Everyone knows what killed the cat.\n\nLet's not provoke it unnecessarily this time.
   PL: Ciekawość zwykle chodzi w parze z niebezpieczeństwem.\n\nTym razem lepiej jej nie drażnić i przejść obok.

## Wydarzenie interaktywne [971064]: Daily Life (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

780. [Wydarzenie [971064] — nazwa] 일상 생활
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].name
   limit: do 40 znaków
   EN: Daily Life
   PL: Życie codzienne
781. [Wydarzenie [971064] — opis] "엇, 저기..."\n\n시선을 돌려보니, 누군가가 균형을 잡지 못하고 휘청이다가, 이내 아래로 추락하는 것이 보인다.\n\n아주 높지도, 낮지도 않은 위치에서 마치 깃털이 떨어지듯... 혹은 물 속을 유영하듯 천천히.\n\n"위험하네!!!"\n\n그 때, 수감자 하나가 큰 소리를 치며 위험을 알렸다.\n\n그 자를 향해 모두가 달려나갔지만, 우리가 도착을 했을 때도, 숨을 고르고 위를 올려다 보고 있을 때도 아직 높은 곳에서 천천히 떨어지고 있는 중이었다.\n\n마치 그대로 그 자를 받아 들어도 떨어지는 종잇장을 잡는 것처럼 손쉽고 가벼울 것만 같다.\n\n"...질량 마저 무시되지는 않을 것이오. 이대로 받아낸다면..."\n\n"천천히 척추가 으스러지는 것을 느끼며 즉사하는 시민을 목도하게 될 수도 있겠지."\n\n"으엑..."\n\n아직 완전히 추락하기 까지는 여유가 있다. 무언가를 찾아다가 완충할 수 있다면...
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].desc
   limit: do 1330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, there...!"\n\nI turn around to see someone precariously stumbling by the railings... before falling.\n\nFalling... like a feather dropping from a height that is neither too high nor too low, like someone slowly sinking in water.\n\n"WATCH THYSELF!!!"\n\nOne of the Sinners shouts vigorously to alert us to the danger.\n\nWe all sprinted toward the area where the person was falling, but it seemed that they were still falling by the time we got there, and we even had time to catch our breath.\n\nSomething about the ponderousness of their fall made me wonder if it would be as easy and light as grabbing a gently falling piece of paper to grab them.\n\n"... Mass as a factor can hardly be ignored in this case. Despite the ponderous speed with which they fall, if we were to bring them to a sudden stop..."\n\n"We'll get to watch every millisecond of their spine slowly turning to crumbles, and the subsequent, decidedly final agony, stretched to minutes." \n\n"Eww..."\n\nWe still have some time before they hit the ground. We have to find something to break their fall...
   PL: “Ej, tam…”\n\nOdwracam wzrok i widzę, jak ktoś traci równowagę, chwieje się, a potem spada.\n\nZ wysokości ani dużej, ani małej, powoli, jak opadające piórko… albo jakby płynął pod wodą.\n\n“Strzeż się!!!”\n\nW tej chwili jeden z Grzeszników głośno ostrzegł przed niebezpieczeństwem.\n\nWszyscy rzucili się w tamtą stronę, ale kiedy dobiegliśmy, a nawet kiedy łapaliśmy oddech, patrząc w górę, on wciąż powoli spadał z wysoka.\n\nZdawało się, że złapanie go będzie łatwe i lekkie jak złapanie spadającej kartki papieru.\n\n“…Masy wszak nikt nie unieważni. Jeśli złapiemy go tak po prostu…”\n\n“Być może zobaczymy, jak obywatel ginie na miejscu, czując, jak powoli miażdży mu się kręgosłup.”\n\n“Fuj…”\n\nDo upadku zostało jeszcze trochę czasu. Gdyby znaleźć coś, co go zamortyzuje…
782. [Wydarzenie [971064] — opcja 1 — opcja wyboru] 완충이 될 만한 물건을 찾아 가지고 온다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#0].message
   limit: do 120 znaków
   EN: Find something to break their fall.
   PL: Znaleźć i przynieść coś, co zamortyzuje upadek.
783. [Wydarzenie [971064] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Sloth Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo): otrzymujesz E.G.O Gift (Drżenie)
784. [Wydarzenie [971064] — opcja 2 — opcja wyboru] 두 팔을 뻗어 떨어지는 주민을 받아낼 준비를 한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#1].message
   limit: do 120 znaków
   EN: Reach out our arms to grab the falling civilian.
   PL: Wyciągnąć ręce i przygotować się na złapanie spadającego mieszkańca.
785. [Wydarzenie [971064] — opcja 2 — wariant 1 — rezultat wyboru] "뭘 그렇게까지 해. 이런 건 요령이라고."\n\n수감자들은 그럴 필요없다는 듯 서로 둥글게 모이더니, 낙하하는 자를 받아냈다.\n\n"가, 감사합니다..."\n\n그 자는 감사하다는 듯, 자신이 가진 것을 일부를 건네주었다.\n\n...그마저도 느렸지만, 수감자들은 이미 익숙해진 듯 누구 하나 볼멘소리 없이 기다려주었다가 그 자를 환송했다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#1].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No need to go that far. Come on, fellas. Let me show you how it's done."\n\nThe Sinners made a small circle under the falling person, and successfully broke their fall.\n\n"T-thank you so much..."\n\nThey thanked us, and handed us a small portion of what they were carrying.\n\n... Very slowly. But the Sinners had grown used to it at this point, so we all waited patiently before seeing them off.
   PL: “Po co tyle zachodu. Tu trzeba mieć wprawę.”\n\nGrzesznicy, jakby nie widzieli potrzeby szukania czegokolwiek, stanęli w kręgu i złapali spadającego.\n\n“D-dziękuję…”\n\nW podzięce oddał nam część tego, co miał przy sobie.\n\n…Nawet to robił powoli, ale Grzesznicy najwyraźniej już przywykli, bo nikt nie marudził; cierpliwie poczekali i odprowadzili go.
786. [Wydarzenie [971064] — opcja 2 — wariant 2 — rezultat wyboru] "뭘 그렇게까지 해. 이런 건 요령이라고."\n\n수감자들은 그럴 필요없다는 듯 서로 둥글게 모이더니, 낙하하는 자를 받아냈다.\n\n"가, 감사합니다..."\n\n그 자는 감사하다는 듯, 자신이 가진 것을 일부를 건네주었다.\n\n다만, 무릎을 접질린 누군가도 있었던 것 같다...
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#1].result[#1]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No need to go that far. Come on, fellas. Let me show you how it's done."\n\nThe Sinners made a small circle under the falling person, and successfully broke their fall.\n\n"T-thank you so much..."\n\nThey thanked us, and handed us a small portion of what they were carrying.\n\nBut I'm pretty sure I saw one of the Sinners sprain their ankle...
   PL: “Po co tyle zachodu. Tu trzeba mieć wprawę.”\n\nGrzesznicy, jakby nie widzieli potrzeby szukania czegokolwiek, stanęli w kręgu i złapali spadającego.\n\n“D-dziękuję…”\n\nW podzięce oddał nam część tego, co miał przy sobie.\n\nTyle że ktoś chyba skręcił sobie kolano…

## Wydarzenie interaktywne [971065]: 971065 (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

787. [Wydarzenie [971065] — opis] "멈춰! 여기는 외부인 출입 통제 구역이다."\n\nT사의 직원인 것 처럼 높은 모자를 쓴 사람이 우리를 멈춰세웠다.\n\n"T사의 의뢰를 받았거나 특별 허가를 받은 자만이 이 곳을 지나갈 수 있다."\n\n우리가 어떻게 해야할지 아리송한 표정을 짓고 있어서 인지, 그 자는 옆쪽을 가리키며 이어 말했다.\n\n"반응을 보아하니 지날 자격이 있으나 증명을 잊은 모양이군."\n\n"저 옆에서 잊었던 것을 발부 받을 수 있다. 가서 확인해보도록."
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Halt! This area is off-limits to outsiders!"\n\nA man wearing a tall top hat, presumably an employee of T Corp., stops us.\n\n"Only those contracted by T Corp., or those with special authorization slips, may pass through here."\n\nRealizing that we were just standing there dumbfounded and unsure as to what we must do, he points to the side and continues.\n\n"Hmm, looks like you do have the right to pass through here. Perhaps you've misplaced your pass."\n\n"You can request for a reissuance there, off to the side. Go try your luck there."
   PL: “Stać! To strefa zamknięta dla osób z zewnątrz.”\n\nZatrzymał nas ktoś w wysokim kapeluszu, jak pracownik T Corp.\n\n“Przejść tędy mogą wyłącznie ci, którzy przyjęli zlecenie od T Corp. albo otrzymali specjalne zezwolenie.”\n\nMoże dlatego, że mieliśmy niepewne miny, jakbyśmy nie wiedzieli, co robić, wskazał na bok i ciągnął dalej.\n\n“Sądząc po reakcji, macie prawo przejścia, tylko zapomnieliście dokumentu.”\n\n“Tam z boku można otrzymać to, czego zapomnieliście. Proszę iść i sprawdzić.”
788. [Wydarzenie [971065] — opcja 1 — opcja wyboru] 허가를 받는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#0].message
   limit: do 120 znaków
   EN: Receive a pass.
   PL: Uzyskać zezwolenie.
789. [Wydarzenie [971065] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#0].messageDesc
   (powtórzenie elementu 121 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Wydarzenie [971065] — opcja 2 — opcja wyboru] 의뢰를 받는다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#1].message
   limit: do 120 znaków
   EN: Take a contract.
   PL: Przyjąć zlecenie.
791. [Wydarzenie [971065] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (uniwersalny)
792. [Wydarzenie [971065] — opcja 2 — wariant 1 — rezultat wyboru] "요새 T사에도 골치 아픈 사건들이 많아서요. 외부인에게도 의뢰를 부탁하고 있습니다."\n\n"마침 유로지비가 이 곳에서 난동을 부리겠다는 성명을 냈죠. 그들을 격퇴하면, 허가원 없이 배지를 드리겠습니다."그 말이 끝마쳐지자 마자, 인상적인 스카프를 두른 자들이 하나 둘 나타나기 시작했다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#1].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Well, we've had some trouble 'round these parts at T Corp. We'll welcome outside help if we can get it."\n\n"One of them being the Yurodiviye—they've put out a manifesto or what have you, that they're thinking of stirring trouble here. Take them out, and we can hand you a badge without having to go through the process of getting a separate pass permit." As if on cue, we found ourselves surrounded by a group of people in striking scarves.
   PL: “Ostatnio i w T Corp. jest mnóstwo kłopotliwych incydentów. Prosimy o pomoc nawet osoby z zewnątrz.”\n\n“Akurat Jurodiwi ogłosili, że zamierzają tu urządzić zadymę. Jeśli ich odeprzecie, dostaniecie odznakę bez wniosku o przepustkę.”Ledwie skończył mówić, zaczęli się pojawiać, jeden po drugim, ludzie w rzucających się w oczy szalikach.
793. [Wydarzenie [971065] — opcja 3 — opcja wyboru] 경고장을 보인다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#2].message
   limit: do 120 znaków
   EN: Present the Warning Notice.
   PL: Pokazać list ostrzegawczy.
794. [Wydarzenie [971065] — opcja 3 — podpowiedź efektu] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#2].messageDesc
   (powtórzenie elementu 791 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Wydarzenie [971065] — opcja 3 — wariant 1 — rezultat wyboru] "...의도를 모르겠군요."\n\n"경고장을 제시해서 당신들에게 어떤 이득이 있는 걸까요?"\n\n"어차피 전산 검색을 하면 당신들이 경고를 받았다는 사실을 알았겠지만... 아, 혹시 제 시간을 아껴주려는 의도였을까요?"\n\n"배려 깊은 판단은 감사드립니다. 그렇다면 서로 시간 낭비 없이, 깔끔하게 진행하시도록 하죠."\n\n그 말이 끝마쳐지자 마자, 사이렌이 울리면서 접수처의 셔터가 닫혔다.\n\n...이윽고 T사의 직원들이 우리를 에워 쌌다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#2].result[#0]
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Alright? But... why?"\n\n"What benefit could you possibly have to gain from presenting that warning slip?"\n\n"I mean, I was going to search your names in the system, which would have shown that you've all been warned; meaning, it was only a matter of time before I—hang on, were you all trying to save my time?"\n\n"Well, I do appreciate the gesture, chaps. Let's not waste any more time and wrap this up."\n\nThen, as if on cue, a shudder drops in front of the reception desk, and a siren begins to blare.\n\n... It wasn't long before we were surrounded by T Corp. employees.
   PL: “…Nie rozumiem, o co państwu chodzi.”\n\n“Jaki pożytek mają państwo z pokazania listu ostrzegawczego?”\n\n“Przecież i tak po sprawdzeniu w systemie dowiedziałbym się, że dostali państwo ostrzeżenie… Ach, czyżby chcieli państwo zaoszczędzić mi czasu?”\n\n“Dziękuję za tę troskliwość. W takim razie załatwmy to sprawnie, bez marnowania czasu.”\n\nLedwie skończył mówić, zawyła syrena i roleta przy recepcji opadła.\n\n…Wkrótce otoczyli nas pracownicy T Corp.

## Wydarzenie interaktywne [971066]: 971066 (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

796. [Wydarzenie [971066] — opis] 어느 골목, 거칠게 그려진 듯한 포스터가 붙어있다.\n\n포스터에는 작은 안내 문구와 함께, 어느 장소로의 안내가 있다.\n\n'시간은 없고 불만만 있는 당신, 유로지비로.\n\n부조리함에 수긍하며 살텐가?\n\n부조리함을 부수기 위해 살텐가?\n\n간절하게 바라고 바라면, 가능하다.\n\n원한다면, 이 포스터를 떼어내 열차표로 삼아라.\n\nXXX 골목길에서 XX도 방향으로 일속 120km의 속도로 혼자 올 것.'
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We turn into a corner and come across a rather crudely drawn poster.\n\nWritten on the poster is a brief introduction next to a small note with directions.\n\n'Running low on time, but burning full of frustration? Then come join the Yurodiviye.\n\nAre you content with letting the inequity walk all over you?\n\nOr would you rather live for its destruction?\n\nDesire it, desire it hard!\n\nTake this poster, let it be your train ticket.\n\nAt the ■■■ alley, face the ■■ road and walk at a speed of 120km per day. Alone.'
   PL: W pewnym zaułku wisi plakat, jakby naszkicowany niedbałą ręką.\n\nObok krótkiego hasła podano wskazówki, jak dotrzeć w pewne miejsce.\n\n‘Nie masz czasu, a masz tylko pretensje? Wstąp do Jurodiwych.\n\nBędziesz żyć, godząc się z niesprawiedliwością?\n\nCzy będziesz żyć, by ją zburzyć?\n\nJeśli zapragniesz, gorąco zapragniesz, to możliwe.\n\nJeśli chcesz, zerwij ten plakat i niech będzie twoim biletem na pociąg.\n\nZ zaułka XXX w kierunku drogi XX, z prędkością 120 km na dobę, przybądź w pojedynkę.’
797. [Wydarzenie [971066] — opcja 1 — opcja wyboru] 포스터를 떼어내고 쓰여져 있는 곳으로 향한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#0].message
   limit: do 120 znaków
   EN: Take the poster, and follow the directions on the note.
   PL: Zerwać plakat i ruszyć we wskazane miejsce.
798. [Wydarzenie [971066] — opcja 1 — podpowiedź efektu] 색욕 · 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust, Sloth, and Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)
799. [Wydarzenie [971066] — opcja 2 — opcja wyboru] 포스터를 무시한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#1].message
   limit: do 120 znaków
   EN: Ignore the poster.
   PL: Zignorować plakat.
800. [Wydarzenie [971066] — opcja 2 — wariant 1 — rezultat wyboru] 유로지비가 어떤 의도로 단원들을 모집하는 지는 궁금하긴 하지만, 여기서 굳이 시간을 소모하는 것은 아까운 일이다.\n\n포스터에서 눈을 떼고 수감자들과 함께 자리를 떠났다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#1].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It does make one wonder: what could the Yurodiviye be recruiting for? But it seems to be a waste of time to follow this lead.\n\nI look away from the poster and hurry myself alongside the Sinners.
   PL: Ciekawe, w jakim celu Jurodiwi werbują członków, ale szkoda tracić tu czas.\n\nOderwałem wzrok od plakatu i odszedłem razem z Grzesznikami.
801. [Wydarzenie [971066] — opcja 3 — opcja wyboru] 낙수의 잔을 꺼내든다
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#2].message
   limit: do 120 znaków
   EN: Brandish the Chalice of Trickle-down.
   PL: Wyciągnąć Kielich Skapywania
802. [Wydarzenie [971066] — opcja 3 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#2].messageDesc
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Wydarzenie [971066] — opcja 3 — wariant 1 — rezultat wyboru] 먼 곳에서 누군가가 다가온다.\n\n"이봐, 그 잔은..."\n\n"그래. 언젠가 들어본 적이 있어. 단원의 차림을 하고 있지는 않지만, 부의 재분배를 위해 노력하고 있는 자가 있다는 걸."\n\n"고생이 많군, 동지... 이 기계가 도움이 될 거야."\n\n그는 무슨 오해를 한 것인지, 나의 어깨를 툭툭 두드린 뒤, 무언가를 쥐어주고 떠났다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#2].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someone approaches from a distance.\n\n"Wait, that chalice..."\n\n"Of course, I've heard the tales. Someone working hard for the redistribution of wealth, despite not wearing our color..."\n\n"Keep up the good work, comrade... this machine'll come in handy, take it."\n\nClearly, he must've been mistaken. He patted my shoulder lightly before leaving something in my hands.
   PL: Z daleka ktoś się zbliża.\n\n“Hej, ten kielich…”\n\n“Tak. Kiedyś o tym słyszałem. Że jest ktoś, kto nie nosi stroju naszych, ale stara się o redystrybucję bogactwa.”\n\n“Ciężko ci, towarzyszu… Ta maszynka ci się przyda.”\n\nNie wiem, co sobie ubzdurał, ale poklepał mnie po ramieniu, wcisnął mi coś do ręki i odszedł.

## Wydarzenie interaktywne [971067]: 971067 (ActionEvents_Mirror6)
- plik gry: `ActionEvents_Mirror6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

804. [Wydarzenie [971067] — opis] 멀리서 부터 간절한 목소리가 들려온다.\n\n"너도 내 동료가 되어라. 이 부조리함을 함께 부수는 거야."\n\n또 다른 목소리도 말한다.\n\n"애처롭게 죽어가는 가여운 시간을 구하는 일이다. 성스러운 일이지."\n\n다른 목소리는 신이 난 듯 말한다.\n\n"괴도가 되는 거야. 괴도, 알지? 정의로운 도둑이 되는 거지. 아니, 강도인가?"\n\n...이 틈을 타 저들을 기만하는 것도 좋을 지 모르겠다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971067].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A desperate voice echoes from afar.\n\n"Join us. Let's tear down the inequities, together."\n\nAnother voice speaks.\n\n"We're saving time from their poor, miserable deaths. This is a holy deed."\n\nAnother voice speaks excitedly.\n\n"Join us, mate. Become one of the phantom thieves. Know them blokes, right? The gentleman thieves, the thieves who serve justice... Hm, or are we more like muggers of justice?"\n\n... Maybe we can use this as an opportunity to trick them.
   PL: Z oddali dobiega żarliwy głos.\n\n“Zostań i ty naszym towarzyszem. Razem zburzymy tę niesprawiedliwość.”\n\nOdzywa się inny głos.\n\n“To ratowanie biednego czasu, który żałośnie umiera. Święte dzieło.”\n\nJeszcze inny głos mówi z ożywieniem.\n\n“Zostaniesz złodziejem dżentelmenem. Złodziej dżentelmen, wiesz? Taki sprawiedliwy złodziej. Albo nie, raczej rabuś?”\n\n…Może warto skorzystać z okazji i ich oszukać.
805. [Wydarzenie [971067] — opcja 1 — opcja wyboru] 합류하는 척 한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971067].options[#0].message
   limit: do 120 znaków
   EN: Pretend to join them.
   PL: Udać, że się dołączamy.
806. [Wydarzenie [971067] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 코스트 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971067].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Sloth Advantage check. Pass to gain Cost.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz Cost
807. [Wydarzenie [971067] — opcja 2 — opcja wyboru] 거부한다.
   źródło: ActionEvents_Mirror6.json :: dataList[id=971067].options[#1].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odmówić.
808. [Wydarzenie [971067] — opcja 2 — wariant 1 — rezultat wyboru] "거부...? 우리의 제안을 거부해?"\n\n"아니, 차라리 잘 됐어. 아직 우리의 존재는 드러나선 안 돼."\n\n"애초에 난 믿지 않았었다고!"\n\n"신중했어야지! 이미 우리의 대의를 저것들이 들어버렸잖아!"\n\n저마다 싸우는 것 같은 소리가 들리더니, 곧 의견이 정리 된 듯 그 자는 앞으로 다가왔다.\n\n"이 이야기는 잊어라. 아직 우리끼리도 합의되지 않은 내용을 제안해버렸군."
   źródło: ActionEvents_Mirror6.json :: dataList[id=971067].options[#1].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You refuse...? You refused us...?"\n\n"No, this is better. It is not yet the time for the secrecy of our existence to be revealed."\n\n"I never had any faith in them to begin with!"\n\n"Couldn't you have been a tad more careful? They already heard everything! About our purpose!"\n\nThe voices seem to argue amongst one another for a moment before the figure finally approaches us.\n\n"Forget we ever had this conversation. It seems that our offer was made in haste, without a proper agreement made even amongst us."
   PL: “Odmowa…? Odrzucacie naszą propozycję?”\n\n“Nie, tak nawet lepiej. Nasze istnienie nie może jeszcze wyjść na jaw.”\n\n“Od początku im nie ufałem!”\n\n“Trzeba było uważać! Oni już usłyszeli o naszej sprawie!”\n\nRozległy się odgłosy kłótni, aż w końcu, gdy chyba ustalili wspólne zdanie, ktoś wystąpił naprzód.\n\n“Zapomnijcie o tej rozmowie. Zaproponowaliśmy coś, czego nie uzgodniliśmy jeszcze nawet między sobą.”

## Wydarzenie interaktywne [971085]: Yield My Flesh (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

809. [Wydarzenie [971085] — nazwa] 육참
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].name
   limit: do 40 znaków
   EN: Yield My Flesh
   PL: Poświęcić ciało
810. [Wydarzenie [971085] — opis] 기와지붕 아래, 짙게 내려앉은 어둠 속에서 누군가 벽에 기댄 채 서 있다.\n\n그는 말없이 나와 수감자들을 바라보다가, 낮게 가라앉은 목소리로 질문 하나를 던졌다.\n\n“너희는… 상대의 뼈를 깎아내기 위해, 자기 살을 내어줄 수 있는가.”\n“각오가 섰다면, 이 검을 가져가라.”\n\n내밀어진 칼은 언뜻 보기에도 불길한 기운을 풍긴다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Long eaves of the tile-roofing cast an impenetrable umbra. Beneath it stands a figure, submerged in the shadow, leaning against the wall.\n\nThey regard us in momentary silence before muttering in a low voice a question.\n\n"Are you... prepared to yield your flesh, if it meant cleaving into your enemy's bones?"\n"Take this blade, if you carry such determination."\n\nEven at a glance, there's something about the sword in the figure's outstretched hand that gives off a disturbing air.
   PL: Pod dachem z dachówek, w gęstej ciemności, ktoś stoi oparty o ścianę.\n\nPrzez chwilę w milczeniu przypatrywał się mnie i Grzesznikom, aż w końcu niskim, przytłumionym głosem zadał jedno pytanie.\n\n“Czy zdołacie… oddać własne ciało, by zestrugać kości przeciwnika?”\n“Jeśli jesteście gotowi, weźcie ten miecz.”\n\nPodsunięte ostrze nawet na pierwszy rzut oka bije złowrogą aurą.
811. [Wydarzenie [971085] — opcja 1 — opcja wyboru] 검을 가져간다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#0].message
   limit: do 120 znaków
   EN: Take the sword.
   PL: Wziąć miecz.
812. [Wydarzenie [971085] — opcja 1 — podpowiedź efektu] 선택 시, 저주 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Cursed E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Klątwa)
813. [Wydarzenie [971085] — opcja 1 — wariant 1 — rezultat wyboru] “육참골단. 이대도강.”\n“베어질 각오를 품어야, 더 깊이 베어낼 수 있다.”\n\n칼을 받아 들자, 그가 말한 베어질 각오가 무엇인지 알 수 있었다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#0].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Yield the flesh to claim their bones. Be ready to sacrifice the plum tree to save the peach tree." (肉斬骨斷, 李代桃僵)\n"The resolve to be hewn permits one to cleave an even deeper wound."\n\nThe weight of "resolve to be hewn" pressed upon us the moment we took the sword.
   PL: “Poświęcić ciało, by zmiażdżyć kości. Poświęcić śliwę, by ocalić brzoskwinię.”\n“Tylko gotowość, by dać się ciąć, pozwala ciąć głębiej.”\n\nGdy wziąłem miecz, zrozumiałem, o jakiej gotowości mówił.
814. [Wydarzenie [971085] — opcja 2 — opcja wyboru] 가져가지 않는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#1].message
   limit: do 120 znaków
   EN: Don't take the sword.
   PL: Nie brać miecza.
815. [Wydarzenie [971085] — opcja 2 — wariant 1 — rezultat wyboru] “베지 않을 자에겐, 검도 각오도 무용할 테지.”\n\n상대는 칼을 다시 허리춤에 매달고, 조용히 자리를 떠났다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#1].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Those who refuse to cut have no use for blades and resolve alike."\n\nWith that, the figure returned the blade to his waist and left without a word.
   PL: “Temu, kto nie zamierza ciąć, nie przyda się ani miecz, ani gotowość.”\n\nNieznajomy z powrotem zawiesił miecz u pasa i cicho odszedł.

## Wydarzenie interaktywne [971086]: T Corp. Time Prepayment Apparatus (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

816. [Wydarzenie [971086] — nazwa] T사 시간선불지급기
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].name
   limit: do 50 znaków
   EN: T Corp. Time Prepayment Apparatus
   PL: Automat T Corp. do przedpłaty czasu
817. [Wydarzenie [971086] — opis] 낡은 광고판 뒤편, T사 로고가 반쯤 벗겨진 자판기가 보인다.\n\n얇은 시곗바늘이 층층이 겹쳐 돌아가는 원통 모양의 본체 아래, 홍보 문구가 새겨져 있다.\n\n‛더 이상 시간을 빌리지 마세요!’\n‛불필요한 시간을 미리 지불하고, 중요할 때 사용하세요!’\n\n장치 옆에는 손을 넣을 수 있는 작은 슬롯이 보인다.\n그 아래에는 알아보기 힘들 만큼 작은 글씨로 주의 사항이 적혀있다.\n\n<뭐라고 적혀있는 거야?>\n“본 장치는, 이용자가 본 장치의 사용 개시에 앞서 특정한 시간적 자원을 선지급하는 행위를 전제로 사용자에게 일시적인 시간 저하 괄호 열고 상기 시간 저하는 T사 변동 시간을 기준으로 산정하되, 하루 또는 일일의 범위는 A사 표준 시간에 따라 측정함 괄호 닫고가 발생하며, 회수된 선납 시간은 본 장치 내부의 보조 적립 장치에 자동 적립 및 축적되어 사용자가 차후 소정의 절차에 의거하여 환급을 요청하거나, 매뉴얼에 명시된 환급 요건이 충족된 것으로 확인되는 경우에 한하여 사용자의 하루 시간 총량에 별도 셈식에 따라 산출된 가속률 가산분을 합산하는 방식으로 지급되며, 구체적인 반영 시점, 적용 순서 및 제한 조건은 본 장치의 운영 규정에…”\n\n“그, 그만. 그만 읽어도 괜찮을 것 같소.”\n\n“이거 징수직 놈들이 팔에 달고 다니는 그거 아니냐?”
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].desc
   limit: do 2240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Behind an old billboard that's seen better days stands a vending machine emblazoned with a half-faded T Corp. logo.\n\nThe machine is tall, with dozens of thin clock hands ticking and turning down its cylindrical body; there's a promotional tagline written beneath it.\n\n"Stop borrowing time!"\n"Pre-pay with your disposable time, and buy time without delay when in a pinch!"\n\nThere's a small slot next to the machine for users to insert their hands.\nWait, underneath the slot—there are warnings written in nigh-illegibly small font.\n\n<Just what the heck does it say?>\n"Upon use of this device, with the proviso that the user makes a payment of a sum of temporal resource, the user will be imposed a temporary time shortage <i>open parenthesis</i> for the purposes of this agreement, the "temporary time shortage" mentioned will be predicated on the T Corp. Variable Time Scale; however, any sum of a day or greater will be measured based on the A Corp. Standard Time Scale <i>close parenthesis</i>; received time prepayment will automatically be deposited and amassed within the ancillary accumulation device within the machine and will be prepared for provision to the user upon circumstances in which they make a withdrawal request via undertaking a series of procedures or the fulfillment of refund conditions stipulated in the manual thereof, by summation of the user's total per-day hours and the extrapolated acceleration rate subsidies calculated by a distinct formula; the precise period, order, and limitations in reflecting these changes to the user's account balance is determined by the device's terms of service as described—"\n\n"V-very well. The full extent of this multiloquous writing needn't be recited in full."\n\n"Hang on, ain't this one of them things the Collectors wear on their arms?"
   PL: Za starym billboardem widać automat z na wpół zdartym logo T Corp.\n\nPod cylindrycznym korpusem, w którym warstwami kręcą się cienkie wskazówki zegarów, wyryto hasła reklamowe.\n\n‘Koniec z pożyczaniem czasu!’\n‘Zapłać z góry za niepotrzebny czas i użyj go, kiedy będzie ważny!’\n\nZ boku urządzenia widać niewielki otwór, w który można włożyć rękę.\nPod nim drobnym, ledwie czytelnym pismem spisano zastrzeżenia.\n\n<Co tam jest napisane?>\n“Niniejsze urządzenie, pod warunkiem uprzedniego uiszczenia przez użytkownika, przed rozpoczęciem korzystania z niniejszego urządzenia, określonego zasobu czasowego, wywołuje u użytkownika przejściowe obniżenie czasu nawias otwarty przy czym przedmiotowe obniżenie czasu ustala się według Zmiennego Czasu T Corp., zakres doby lub dnia mierzy się zaś według Standardowego Czasu A Corp. nawias zamknięty, przy czym pobrany czas przedpłacony podlega automatycznemu zapisowi i kumulacji w pomocniczym urządzeniu akumulacyjnym wewnątrz niniejszego urządzenia i jest wypłacany poprzez doliczenie do łącznej puli czasu dobowego użytkownika dodatku z tytułu współczynnika przyspieszenia, obliczonego według odrębnego wzoru, wyłącznie w przypadku złożenia przez użytkownika wniosku o zwrot w trybie określonej procedury lub stwierdzenia spełnienia warunków zwrotu wskazanych w instrukcji, przy czym szczegółowy termin uwzględnienia, kolejność stosowania i warunki ograniczające określa regulamin eksploatacji niniejszego urządzenia…”\n\n“D-dość. Zda się, że dalej czytać nie trzeba.”\n\n“Czy to nie to cholerstwo, które poborcy noszą na rękach?”
818. [Wydarzenie [971086] — opcja 1 — opcja wyboru] 장치를 사용한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].options[#0].message
   limit: do 120 znaków
   EN: Use the device.
   PL: Użyć urządzenia.
819. [Wydarzenie [971086] — opcja 1 — podpowiedź efektu] 선택 시, 저주 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].options[#0].messageDesc
   (powtórzenie elementu 812 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Wydarzenie [971086] — opcja 1 — wariant 1 — rezultat wyboru] 여유가 있을 때 시간을 넣어두기로 했다.\n\n”원리는 T사 징수직 직원들이 사용하던 건틀릿과 유사한 것 같습니다, 관리자님.”\n\n”그런데 이거 제대로 넣은 거 맞아? 별로 바뀐 게 없는 것 같단 말이지.”\n\n<…….>\n\n느릿느릿하게 말하는 수감자들을 이끌고, 다시 걸음을 재촉했다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].options[#0].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Well, might as well make a deposit while we've got time to burn.\n\n"It appears that this device functions on a mechanism not dissimilar from those installed in T Corp. Collection Staff's gauntlets, Executive Manager."\n\n"Are you sure the payment went through? I don't feel any different."\n\n<…….>\n\nWith the Sinners' slowed speech trailing behind, I hurried onward.
   PL: Postanowiliśmy wpłacić trochę czasu, póki mamy go w zapasie.\n\n“Zasada działania przypomina chyba rękawice pancerne, których używali poborcy T Corp., Kierowniku.”\n\n“Ale na pewno dobrze to wrzuciliśmy? Jakoś nic się nie zmieniło.”\n\n<…>\n\nPoprowadziłem Grzeszników, którzy mówili teraz bardzo powoli, i znów przyspieszyłem kroku.
821. [Wydarzenie [971086] — opcja 2 — opcja wyboru] 장치를 사용하지 않는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].options[#1].message
   limit: do 120 znaków
   EN: Don't use the device.
   PL: Nie używać urządzenia.
822. [Wydarzenie [971086] — opcja 2 — wariant 1 — rezultat wyboru] 당장은 시간을 미리 넣어둘 만한 여유가 없다.\n\n자판기를 이용하지 않고 떠나기로 했다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971086].options[#1].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We're not exactly flush with time right now.\n\nWe decided to leave the device without using it.
   PL: Na razie nie mamy w zapasie czasu, który można by wpłacić z góry.\n\nPostanowiliśmy odejść, nie korzystając z automatu.

## Wydarzenie interaktywne [971087]: Audio Logs of That Day (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

823. [Wydarzenie [971087] — nazwa] 그 날의 음성 기록
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].name
   limit: do 40 znaków
   EN: Audio Logs of That Day
   PL: Nagrania z tamtego dnia
824. [Wydarzenie [971087] — opis] 낡은 녹음기에 색바랜 라벨이 붙어있다.\n\n<로보토미 코퍼레이션 ■■지부 생존자 면담 기록>\n\n재생 버튼은 누군가가 수백 번 누른 것처럼 유달리 닳아 있다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We see an old voice recorder with a faded label.\n\n<i><Lobotomy Corporation ■■ Branch Survivor Interview Logs></i>\n\nThe "Play" button is smooth and worn from use—as though someone pressed it hundreds of times.
   PL: Na starym dyktafonie widnieje wyblakła etykieta.\n\n<Lobotomy Corporation, filia ■■: zapisy rozmów z ocalałymi>\n\nPrzycisk odtwarzania jest wyjątkowo starty, jakby ktoś naciskał go setki razy.
825. [Wydarzenie [971087] — opcja 1 — opcja wyboru] 녹음 기록을 듣는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].options[#0].message
   limit: do 120 znaków
   EN: Play the recording.
   PL: Odsłuchać nagranie.
826. [Wydarzenie [971087] — opcja 1 — podpowiedź efektu] 선택 시, 저주 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].options[#0].messageDesc
   (powtórzenie elementu 812 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Wydarzenie [971087] — opcja 1 — wariant 1 — rezultat wyboru] “■■■■ 연구원님. 면담 시작해도 괜찮을까요?”\n\n”의미 없는 질문이군. 어차피 시작하는 건 자네 마음 아닌가?”\n\n”하하… 그럼 바로 시작할게요.”\n\n”■■■에 있었던 ■■, ■■ 사건 당시… 어떤 상황이었죠?”\n\n”회사 전체가 흔들리기 시작했고, 100초 후 매몰이 시작된다는 안내 방송이 들렸지.”\n\n”100초… 짧은 것 같긴 해도, ■사에 적용되었던 기술들을 생각하면, 그 시간 내로 나갈 수 있는 여러 이동 장치가 있었을 텐데요.”\n\n”자네도 알다시피 ■■■ 지부는 제법 규모가 컸어. 당연히 위험등급이 높은 환상체도 많았지. ■■■ ■■■나 ■■처럼.”\n\n”당연히 그중에는 시설을 장악하는 개체도 있었네.”\n\n”엘리베이터를 비롯해 밖으로 나갈 수 있는 대부분의 시설이 정지한 상황에서, 탈출용 포드 하나가 도착하더군.”\n\n”그 자리에 있던 이들 중, 살아남았을 때 가장 가치가 높은 사람이 나였네.”\n\n”다른 이들도 이성적으로 내가 탈출해야 한다는 것에 동의했지.”\n\n”그뿐일세.”\n\n”…굉장히 평온하게 말하시네요. 마치 다른 사람 이야기라도 하는 것처럼요.”\n\n”쓸데없는 말을 붙인들, 사건의 본질이 변하는 건 아닐세.”\n\n”괜한 감정을 섞어 이야기하는 것은 효율적이지 못하잖나.”\n\n”그들에게 미안하다는 감정이 들진 않으신가요?”\n\n”전혀.”\n\n”그런 건 사과를 받아줄 이가 있을 때나 품어야 할 감정이지.”\n\n”지금의 내게 그런 감정은 불필요할 걸세.”\n\n그 뒤로도 연구원은 덤덤하게 모든 질문에 답했다.\n\n곧 재생되던 녹음기가 거친 소음과 함께 침묵하고, 공허한 정적만이 남았다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].options[#0].result[#0]
   limit: do 2460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Researcher ■■■■■■■■■. Are we ready to begin the interview?"\n\n"A thoroughly pointless query to set forth when we both know that you are given every authority to choose when to start."\n\n"Haha... Right then. Let's dive straight in."\n\n"Regarding the ■■■■■ ■■■■■■, ■■■■ ■■■■ incident at ■■■... what was the situation like when it happened?"\n\n"The entire facility began to quake and buckle. Then came the broadcast: Initiating site burial in 100 seconds."\n\n"100 seconds... yes, that does sound rather brief, but given the technology implemented at ■ Corp. and the availability of transport units, that should've been enough time to evacuate."\n\n"As you may know, the ■■■ Branch was one of the larger facilities, housing numerous Abnormalities of higher Risk Levels. Take ■■■ ■■■ or ■■, for instance."\n\n"And naturally, some of those entities had the ability to seize control of the facility."\n\n"Most exits were dead, including the elevators. We only had a single escape pod arriving."\n\n"I was deemed the individual of the highest human resource value among those present—the only personnel for whom any available means of escape should be reserved."\n\n"The others agreed, quite rationally, that I should be the one to evacuate."\n\n"That is all."\n\n"... You sound remarkably calm. As if you're relating an event that didn't even happen to you."\n\n"Unnecessary addenda won't change the core issue of the subject under discussion, wouldn't you agree?"\n\n"Nothing could be more inefficient than adding pointless sentiment to words."\n\n"Don't you feel sorry for them? Not even a trace of remorse?"\n\n"None."\n\n"The prerequisite of apologetic sentiment is the existence of those who should receive it."\n\n"That condition does not apply to me. Ergo, I have no need to indulge in such sentimentalities."\n\nIn the audio log, the researcher continued to answer the questions with a flat detachment.\n\nThe recording cut out into harsh, jarring static, leaving a hollow silence in its wake.
   PL: “Badaczu ■■■■, czy możemy zacząć rozmowę?”\n\n“Bezcelowe pytanie. Czyż i tak nie od ciebie zależy, kiedy zaczniemy?”\n\n“Ha, ha… To zaczynam od razu.”\n\n“W czasie zdarzenia ■■, ■■ w ■■■… jak wyglądała sytuacja?”\n\n“Cała firma zaczęła się trząść i usłyszeliśmy komunikat, że za 100 sekund rozpocznie się zasypywanie.”\n\n“100 sekund… Niby krótko, ale biorąc pod uwagę technologie stosowane w ■ Corp., musiało być sporo urządzeń transportowych, którymi dało się w tym czasie wydostać.”\n\n“Jak zapewne wiesz, filia ■■■ była dość duża. Rzecz jasna, było w niej też wiele Anomalii wysokiego stopnia zagrożenia. Choćby ■■■ ■■■ czy ■■.”\n\n“Rzecz jasna, niektóre z nich przejmowały kontrolę nad obiektem.”\n\n“Gdy stanęła większość urządzeń, którymi dało się wydostać na zewnątrz, z windami włącznie, przybyła jedna kapsuła ratunkowa.”\n\n“Spośród obecnych największą wartość miało moje przeżycie.”\n\n“Pozostali, kierując się rozumem, także przyznali, że to ja mam się ewakuować.”\n\n“Nic więcej.”\n\n“…Badacz mówi o tym zadziwiająco spokojnie. Jakby opowiadał o kimś innym.”\n\n“Zbędne słowa nie zmienią istoty zdarzenia.”\n\n“Mieszanie do opowieści niepotrzebnych emocji nie jest efektywne, nieprawdaż?”\n\n“Badacz nie czuje wobec nich żalu?”\n\n“Ani trochę.”\n\n“To uczucie, które należy żywić wtedy, gdy jest ktoś, kto mógłby przyjąć przeprosiny.”\n\n“Mnie, w obecnej sytuacji, jest ono zbędne.”\n\nPotem badacz równie beznamiętnie odpowiadał na wszystkie pytania.\n\nWkrótce nagranie urwało się zgrzytliwym szumem i została tylko pusta cisza.
828. [Wydarzenie [971087] — opcja 2 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].options[#1].message
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [Wydarzenie [971087] — opcja 2 — wariant 1 — rezultat wyboru] 때로는 마주하지 않는 것도 방법일 거다.\n\n녹음기를 무시하고, 자리를 떠났다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971087].options[#1].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sometimes, the best option is to back off.\n\nWe decided to move on without playing the recording.
   PL: Czasem lepiej czemuś nie stawiać czoła.\n\nZignorowaliśmy dyktafon i odeszliśmy.

## Wydarzenie interaktywne [971088]: Recurring Faith and Promise (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

830. [Wydarzenie [971088] — nazwa] 되풀이되는 믿음과 약속
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].name
   limit: do 40 znaków
   EN: Recurring Faith and Promise
   PL: Powracająca wiara i obietnica
831. [Wydarzenie [971088] — opis] 낡은 판이 놓인 테이블 양옆으로 기묘한 생명체 둘이 서 있다.\n\n“돌리시겠습니까? 당첨자에겐 상금이 있습니다.”\n“꽝이면. 상금 없다. 싫으면. 나가.”\n\n그들이 가리키는 낡은 판에는 생소한 문양이 새겨져 있다.\n\n의미를 모름에도 자꾸만 눈길이 간다.\n\n어떻게 할까?
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We come across two bizarre lifeforms standing on either side of a table set with an old roulette wheel.\n\n"Care you test your luck? A prize awaits those who have fortune's favor."\n"Lose. No prize. Leave if don't want."\n\nThe old roulette wheel they point at is inscribed with strange symbols.\n\nWe cannot make sense of the symbols, but something about them keeps drawing our gaze.\n\nWhat should we do?
   PL: Po obu stronach stołu, na którym leży stare koło, stoją dwa dziwaczne stworzenia.\n\n“Zakręcą państwo? Zwycięzca otrzymuje nagrodę.”\n“Pudło. Nagrody nie ma. Nie chcesz. To wyjdź.”\n\nNa starym kole, które wskazują, wyryto obce symbole.\n\nChoć nie znam ich znaczenia, wzrok wciąż mimowolnie do nich wraca.\n\nCo robimy?
832. [Wydarzenie [971088] — opcja 1 — opcja wyboru] 룰렛을 돌린다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#0].message
   limit: do 120 znaków
   EN: Spin the roulette.
   PL: Zakręcić ruletką.
833. [Wydarzenie [971088] — opcja 1 — podpowiedź efektu] 선택 시, 코스트를 얻거나 잃음
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#0].messageDesc
   limit: do 120 znaków
   EN: Choose to gain or lose Cost
   PL: Po wyborze zyskujesz albo tracisz Cost
834. [Wydarzenie [971088] — opcja 1 — wariant 1 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다.\n\n룰렛은 아슬아슬하게 노란색 칸에서 멈춘다.\n\n“오, 당첨입니다!”\n“운이. 좋다.”
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#0].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We cannot take our eyes off the spinning roulette wheel.\n\nThe roulette comes to a stop, just short of slipping past the yellow slot.\n\n"Oh, that's a win!"\n"You. Lucky."
   PL: Nie mogę oderwać wzroku od wirującej ruletki.\n\nRuletka zatrzymuje się, o włos, na żółtym polu.\n\n“O, wygrana!”\n“Masz. Szczęście.”
835. [Wydarzenie [971088] — opcja 1 — wariant 2 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다.\n\n룰렛은 아슬아슬하게 파란색 칸에서 멈춘다.\n\n“너. 꽝이다. 꺼져.”\n“아쉽게도 이러면 상금은 없습니다.”\n\n빈손으로 내쫓겼다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#0].result[#1]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We cannot take our eyes off the spinning roulette wheel.\n\nThe roulette comes to a stop, just short of slipping past the blue slot.\n\n"You. Bust. Scram."\n"Too bad, that's a bust. And that means no prize money for you."\n\nWe were thrown out of the chamber, empty-handed.
   PL: Nie mogę oderwać wzroku od wirującej ruletki.\n\nRuletka zatrzymuje się, o włos, na niebieskim polu.\n\n“Ty. Pudło. Spadaj.”\n“Niestety, w takim razie nagrody nie ma.”\n\nWyrzucono nas z pustymi rękami.
836. [Wydarzenie [971088] — opcja 2 — opcja wyboru] 그만둔다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#1].message
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Wydarzenie [971088] — opcja 2 — wariant 1 — rezultat wyboru] “현명한. 선택이다.”\n“겁쟁이셨군요.”\n\n수감자들과 함께 방에서 도망쳤다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971088].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Wise. Choice."\n"So you prove yourself a coward."\n\nWe escape the chamber.
   PL: “Mądry. Wybór.”\n“A więc tchórz.”\n\nRazem z Grzesznikami uciekłem z pokoju.

## Wydarzenie interaktywne [97108801]: Recurring Faith and Promise 2 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

838. [Wydarzenie [97108801] — nazwa] 되풀이되는 믿음과 약속2
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].name
   limit: do 50 znaków
   EN: Recurring Faith and Promise 2
   PL: Powracająca wiara i obietnica 2
839. [Wydarzenie [97108801] — opis] “한 번 더 돌리시겠습니까? 상금은 두 배로 드리지요.”\n“싫으면. 나가.”
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Another spin, perhaps? Double the prize this time."\n"Leave. If. Don't. Want."
   PL: “Jeszcze raz? Nagroda będzie podwójna.”\n“Nie chcesz. To wyjdź.”
840. [Wydarzenie [97108801] — opcja 1 — opcja wyboru] 룰렛을 계속 돌린다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#0].message
   limit: do 120 znaków
   EN: Keep spinning the roulette.
   PL: Dalej kręcić ruletką.
841. [Wydarzenie [97108801] — opcja 1 — podpowiedź efektu] 선택 시, 코스트를 얻거나 잃음
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#0].messageDesc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Wydarzenie [97108801] — opcja 1 — wariant 1 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다.\n\n룰렛은 아슬아슬하게 노란색 칸에서 멈춘다.\n\n“오, 당첨입니다!”\n“운이. 좋다.”
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#0].result[#0]
   (powtórzenie elementu 834 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Wydarzenie [97108801] — opcja 1 — wariant 2 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다.\n\n룰렛은 아슬아슬하게 파란색 칸에서 멈춘다.\n\n“너. 꽝이다. 꺼져.”\n“아쉽게도 이러면 상금은 없습니다.”\n\n빈손으로 내쫓겼다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#0].result[#1]
   (powtórzenie elementu 835 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [Wydarzenie [97108801] — opcja 2 — opcja wyboru] 그만둔다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#1].message
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Wydarzenie [97108801] — opcja 2 — podpowiedź efektu] 선택 시, 코스트를 얻음
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#1].messageDesc
   limit: do 120 znaków
   EN: Choose to gain Cost
   PL: Po wyborze otrzymujesz Cost
846. [Wydarzenie [97108801] — opcja 2 — wariant 1 — rezultat wyboru] “현명한 사람은 그만둘 때를 잘 아는 법이지요.”\n“현명한. 사람은. 시작도. 안 한다.”\n\n더 이상 룰렛에 시선이 가지 않는다.\n\n돈자루를 건네받고 방 밖으로 나왔다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#1].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The wise knows when to call it quits."\n"The wise. Don't. Gamble."\n\nI no longer feel the magnetic pull the roulette wheel once had on my gaze.\n\nWe leave the room with a sack of cash in hand.
   PL: “Mądry człowiek wie, kiedy przestać.”\n“Mądry. Człowiek. Nawet. Nie zaczyna.”\n\nWzrok już nie ciągnie mnie do ruletki.\n\nWzięliśmy worek pieniędzy i wyszliśmy z pokoju.
847. [Wydarzenie [97108801] — opcja 3 — opcja wyboru] 룰렛이 마음에 든다고 한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#2].message
   limit: do 120 znaków
   EN: Say "I want the roulette wheel."
   PL: Powiedzieć, że podoba nam się ruletka.
848. [Wydarzenie [97108801] — opcja 3 — podpowiedź efektu] 선택 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain an E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift
849. [Wydarzenie [97108801] — opcja 3 — wariant 1 — rezultat wyboru] “그런. 규칙은. 없다.”\n“그런 선택도 재미있을 것 같군요.”\n\n기묘한 생명체들은 퍼즐 조각을 들썩이다, 룰렛 속으로 사라졌다.\n\n남겨진 룰렛을 챙겨 걸음을 옮겼다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#2].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No. Such. Rules."\n"That would indeed make for a rather interesting choice."\n\nThe bizarre creatures trilled their puzzle pieces for a moment, then disappeared into the roulette wheel.\n\nWe picked up the roulette and continued on our way.
   PL: “Nie ma. Takiej. Zasady.”\n“Taki wybór też może być zabawny.”\n\nDziwaczne stworzenia zachybotały kawałkami układanki i zniknęły w ruletce.\n\nZabraliśmy pozostawioną ruletkę i ruszyliśmy dalej.

## Wydarzenie interaktywne [97108802]: Recurring Faith and Promise 3 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

850. [Wydarzenie [97108802] — nazwa] 되풀이되는 믿음과 약속3
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].name
   limit: do 50 znaków
   EN: Recurring Faith and Promise 3
   PL: Powracająca wiara i obietnica 3
851. [Wydarzenie [97108802] — opis] “마지막 판 어떠십니까?”\n“적당히. 만족해라.”
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "How about one last game?"\n"Remember. Always. In moderation."
   PL: “Może ostatnia partia?”\n“Poprzestań. Na tym.”
852. [Wydarzenie [97108802] — opcja 1 — opcja wyboru] 룰렛을 계속 돌린다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#0].message
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
853. [Wydarzenie [97108802] — opcja 1 — podpowiedź efektu] 선택 시, 코스트를 얻거나 잃음
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#0].messageDesc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Wydarzenie [97108802] — opcja 1 — wariant 1 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다. \n\n룰렛은 아슬아슬하게 노란색 칸에서 멈춘다.\n\n“깔끔한 마무리군요!”\n“마지막. 행운이다. 다시는. 하지 마라.”\n\n묵직한 돈자루를 받아 들자, 룰렛과 기묘한 생명체들이 사라졌다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#0].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We cannot take our eyes off the spinning roulette wheel.\n\nThe roulette comes to a stop, just short of slipping past the yellow slot.\n\n"That's a clean win right there!"\n"Your last. Crumb of. Luck. Don't. Ever. Come back."\n\nThe moment we take the hefty sack of cash, the roulette wheel and the bizarre creatures disappear.
   PL: Nie mogę oderwać wzroku od wirującej ruletki.\n\nRuletka zatrzymuje się, o włos, na żółtym polu.\n\n“Czysta wygrana na koniec!”\n“Ostatnie. Szczęście. Nigdy. Więcej.”\n\nGdy wzięliśmy ciężki worek pieniędzy, ruletka i dziwaczne stworzenia zniknęły.
855. [Wydarzenie [97108802] — opcja 1 — wariant 2 — rezultat wyboru] 돌아가는 룰렛에서 시선을 뗄 수 없다. \n\n룰렛은 아슬아슬하게 파란색 칸에서 멈춘다.\n\n“아쉽게도 이러면 상금은 없습니다.”\n“그럴 줄. 알았다. 다시는. 하지 마라.”\n\n빈손으로 내쫓겼다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#0].result[#1]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We cannot take our eyes off the spinning roulette wheel.\n\nThe roulette comes to a stop, just short of slipping past the blue slot.\n\n"Too bad, that's a bust. And that means no prize money for you."\n"Had a. Feeling. Don't. Ever. Come back."\n\nWe were booted out of there, empty-handed.
   PL: Nie mogę oderwać wzroku od wirującej ruletki.\n\nRuletka zatrzymuje się, o włos, na niebieskim polu.\n\n“Niestety, w takim razie nagrody nie ma.”\n“Można. Było. Się. Spodziewać. Nigdy. Więcej.”\n\nWyrzucono nas z pustymi rękami.
856. [Wydarzenie [97108802] — opcja 2 — opcja wyboru] 그만둔다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#1].message
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [Wydarzenie [97108802] — opcja 2 — podpowiedź efektu] 선택 시, 코스트를 얻음
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#1].messageDesc
   (powtórzenie elementu 845 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [Wydarzenie [97108802] — opcja 2 — wariant 1 — rezultat wyboru] “현명한 사람은 그만둘 때를 잘 아는 법이지요.”\n“현명한. 사람은. 시작도. 안 한다.”\n\n더 이상 룰렛에 시선이 가지 않는다.\n\n돈자루를 건네받고 방 밖으로 나왔다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108802].options[#1].result[#0]
   (powtórzenie elementu 846 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971089]: Poultry Memory (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

859. [Wydarzenie [971089] — nazwa] 닭의 기억
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].name
   limit: do 40 znaków
   EN: Poultry Memory
   PL: Kurza pamięć
860. [Wydarzenie [971089] — opis] ‘은봉이네 호프치킨!’\n’일오팔팔~ 은봉은봉! 일오팔팔~ 은봉은봉!’\n\n이상한 광고 음악을 따라가니, 어디서 본 듯한 기계 하나가 덩그러니 놓여있다.\n\n“인형 뽑기 기계네요. 그런데 안에 든 인형이…”\n<…봉이잖아?>\n“그런데 이거 가게에 하나밖에 없는 귀한 보물이라고 하지 않았나요?”\n“…거울 던전에서 그런 상식은 대체로 무의미한 편이죠.”\n“음. 확인되지 않은 특성일 가능성이 있다.”\n“잠깐. 저기 인형 실밥 틈새 보여? 저 황금빛, 분명 돈 되는 게 들어있을 거라구!”\n\n기계 안에는 다양한 봉이 인형이 보인다.\n어떤 걸 노리는 게 좋을까?
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Eunbong's Bar & Fryers!'\n'Dial 555-0102-0386-2664! That's 555-0102-Zero-EUN-BONG!'\n\nWe followed the weird, catchy jingle and found ourselves standing before an oddly familiar machine.\n\n"Hey, that's a claw machine. It's got... Huh, these are..."\n<... Why are there Bongy plushies here?>\n"Didn't that guy say something about how the one he gave us was an invaluable, one-of-a-kind treasure? That there's nothing else like it?"\n"... Such promise carries very little weight in the Mirror Dungeon."\n"Mm. It may be an idiosyncrasy of the experience that is yet to be identified."\n"Guys, hold on. Look at that plush there—I just saw a golden twinkle through its seams! There's gotta be money in these things!\n\nThere are Bongy plushies of various design inside the claw machine.\nWhich one should we go for?
   PL: ‘Bar u Eunbong: kurczak i piwo!’\n‘Jeden-pięć-osiem-osiem~ Eunbong, Eunbong! Jeden-pięć-osiem-osiem~ Eunbong, Eunbong!’\n\nIdąc za dziwnym dżinglem reklamowym, trafiamy na samotnie stojącą maszynę, którą chyba gdzieś już widziałem.\n\n“To automat z pluszakami. Tylko że te pluszaki w środku…”\n<…To przecież Bongi?>\n“Ale czy nie mówiono, że to jedyny taki cenny skarb w całym lokalu?”\n“…W Lochach Lustra taka zdroworozsądkowa wiedza jest na ogół bez znaczenia.”\n“Hm. Może to niepotwierdzona właściwość.”\n“Czekajcie. Widzicie tę szparę w szwach pluszaka? Ten złoty błysk… na pewno jest tam w środku coś, co jest warte kasy!”\n\nW maszynie widać różne pluszowe Bongi.\nW który najlepiej celować?
861. [Wydarzenie [971089] — opcja 1 — opcja wyboru] 작은 봉이 인형을 뽑는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#0].message
   limit: do 120 znaków
   EN: Get the small Bongy plushie.
   PL: Wyciągnąć małego pluszowego Bongiego.
862. [Wydarzenie [971089] — opcja 1 — podpowiedź efektu] 선택 시, 코스트 얻음
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#0].messageDesc
   limit: do 120 znaków
   EN: Choose to gain Cost
   PL: Po wyborze otrzymujesz Cost
863. [Wydarzenie [971089] — opcja 1 — wariant 1 — rezultat wyboru] 작은 봉이 인형은 반드시 뽑을 수 있을 것 같다.\n\n집게를 신중하게 조작해 인형을 뽑아내자, 상품 출구에서 묵직한 금속음이 들려왔다.\n\n“소리도 그렇고, 안에 비싼 게 들어있는 걸까요?”\n“당연하지 아까 그 황금빛 못 봤어? 이리 줘 봐, 단테!”\n“지금 뭐하시는…”\n“이런 건 갈라봐야 하는 거라구.”\n“봉이군!!!!!!”\n\n한 수감자가 봉이 인형의 배를 가르자, 그 안에서 동전이 쏟아져 나왔다.\n동전을 세는 동안, 광고 음악이 서서히 조용해지더니, 이내 기계까지 모습을 감췄다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#0].result[#0]
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A small Bongy plushie should be an easy win for us.\n\nI carefully maneuver the claw over the plushies and grab the small plushie with utmost care... and somehow, it managed to travel to the chute without dropping midway through the journey. A heavy, metallic <i>clunk</i> echoes from the port.\n\n"That sounds heavy. I wonder if there's something expensive in there?"\n"Duh! Didn't ya see that golden gleam earlier? Gimme that, Dante!"\n"What the hell are you—"\n"Gonna cut its belly right open!"\n"Little Sir Bongy!!!!!!"\n\nOne of the Sinners cuts open the belly of the Bongy plushie, and coins start spilling out of it.\nWhile we were occupied with counting the coins, the jingle slowly quieted down, and soon, disappeared with the claw machine.
   PL: Małego pluszowego Bongiego na pewno da się wyciągnąć.\n\nGdy ostrożnie poprowadziłem chwytak i wyciągnąłem pluszaka, z otworu na nagrody dobiegł ciężki metaliczny dźwięk.\n\n“Ten dźwięk… W środku jest coś drogiego?”\n“No jasne, nie widziałeś przedtem tego złotego błysku? Daj no go, Dante!”\n“Co pani wypra…”\n“Takie rzeczy trzeba rozpruć.”\n“Mości Bongi!!!!!!”\n\nJeden z Grzeszników rozpruł brzuch pluszowego Bongiego i ze środka wysypały się monety.\nGdy liczyliśmy monety, dżingiel powoli ucichł, a wkrótce zniknęła nawet maszyna.
864. [Wydarzenie [971089] — opcja 2 — opcja wyboru] 어중간한 봉이 인형을 뽑는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#1].message
   limit: do 120 znaków
   EN: Get the medium-sized Bongy plushie.
   PL: Wyciągnąć średniego pluszowego Bongiego.
865. [Wydarzenie [971089] — opcja 2 — podpowiedź efektu] 선택 시, 코스트 얻음 (일정 확률로 추가 획득)
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#1].messageDesc
   limit: do 120 znaków
   EN: Choose to gain Cost (chance to gain additional Cost)
   PL: Po wyborze otrzymujesz Cost (z pewną szansą więcej)
866. [Wydarzenie [971089] — opcja 2 — wariant 1 — rezultat wyboru] 괜찮은 위치에 있는 어중간한 봉이 인형을 노리기로 했다.\n\n집게를 신중하게 조작해 인형을 뽑아내자, 상품 출구에서 묵직한 금속음이 두 번 들려왔다.\n\n“오… 인형 옆에 작은 인형이 붙어있소. 꿩 먹고 알 먹고, 마당 쓸고 동전 주운 격이구료.”\n<짤랑거리긴 하는데, 진짜 동전이라도 들어있는 건가?>\n“그렇지 않을까? 이리 줘 봐, 단테!”\n“지금 뭐 하시는…”\n“당연히 이런 건 갈라봐야 하는 거라구.”\n“봉이봉이군!!!!!!”\n\n한 수감자가 봉이 인형의 배를 가르자, 그 안에서 동전이 쏟아져 나왔다.\n동전을 세는 동안, 광고 음악이 서서히 조용해지더니, 이내 기계까지 모습을 감췄다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#1].result[#0]
   limit: do 1250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We identified the medium-sized Bongy Plushie in a decent spot to be plucked, and decided to try our luck.\n\nI carefully maneuver the claw over the plushies and grab the medium-sized plushie with utmost care... and somehow, it managed to travel to the chute without dropping midway through the journey. A heavy, metallic <i>clunk</i> echoes from the port. <i>Twice.</i>\n\n"Ooh... Abreast the selected Bongy is a Bongy of smaller dimensions; indeed, the idiom "two birds with one stone" would be most apt here. Not only did the two avians grant us subsistence, it also gave us riches."\n<Well, I hear something jingling in there. Coins, maybe?>\n"Ya think? Gimme that, Dante!"\n"What the hell are you—"\n"Gonna cut their bellies right open!"\n"Little Sir Bongy! And Littlest Sir Bongy!!!!!"\n\nOne of the Sinners cuts open both Bongy plushies' bellies, and coins start spilling out of them.\nWhile we were occupied with counting the coins, the jingle slowly quieted down, and soon, disappeared with the claw machine.
   PL: Postanowiliśmy celować w średniego pluszowego Bongiego, który leżał w dogodnym miejscu.\n\nGdy ostrożnie poprowadziłem chwytak i wyciągnąłem pluszaka, z otworu na nagrody dwa razy dobiegł ciężki metaliczny dźwięk.\n\n“Ooo… Do pluszaka przyczepion jest pluszaczek mniejszy. Zaiste, dwie pieczenie przy jednym ogniu, a i grosz przy zamiataniu podwórca znaleziony!”\n<Brzęczy, ale czy naprawdę są tam monety?>\n“A nie? Daj no go, Dante!”\n“Co pani wypra…”\n“Jasne, że takie rzeczy trzeba rozpruć.”\n“Mości Bongiowie!!!!!!”\n\nJeden z Grzeszników rozpruł brzuch pluszowego Bongiego i ze środka wysypały się monety.\nGdy liczyliśmy monety, dżingiel powoli ucichł, a wkrótce zniknęła nawet maszyna.
867. [Wydarzenie [971089] — opcja 2 — wariant 2 — rezultat wyboru] 집게를 신중하게 조작했지만, 어중간한 봉이 인형이 출입구에 걸리고 말았다.\n하지만 다행히 옆에 붙어있던 작은 봉이 인형 하나가 툭 밑으로 떨어졌다.\n\n“출구에 걸려서 인형이 찢어졌어요…”\n“응? 잠깐 그거 이리 줘봐, 단테!”\n“지금 뭐하시는…”\n“인형 안에 동전이 들었잖아? 횡재했네!”\n\n한 수감자가 봉이 인형의 배를 가르자, 그 안에서 동전이 쏟아져 나왔다.\n동전을 세는 동안, 광고 음악이 서서히 조용해지더니, 이내 기계까지 모습을 감췄다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#1].result[#1]
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I carefully maneuver the claw over the plushies and grab the medium-sized plushie with utmost care... but it somehow got stuck in the chute.\nFortunately, a small plushie right next to it fell out of the chute with a thud.\n\n"It's torn... It must have gotten stuck before it popped out from the chute."\n"Hmm? Hey, gimme that, Dante!\n"What the hell are you—"\n"The plushie's stuffed with coins. Lucky!"\n\nOne of the Sinners cuts open the belly of the Bongy plushie, and coins start spilling out of it.\nWhile we were occupied with counting the coins, the jingle slowly quieted down, and soon, disappeared with the claw machine.
   PL: Ostrożnie poprowadziłem chwytak, ale średni pluszowy Bongi utknął w otworze.\nNa szczęście przyczepiony do niego mały pluszowy Bongi spadł z cichym pacnięciem.\n\n“Zahaczył o otwór i się rozdarł…”\n“Hm? Czekaj, daj no go, Dante!”\n“Co pani wypra…”\n“W pluszaku są monety, widzisz? Ale gratka!”\n\nJeden z Grzeszników rozpruł brzuch pluszowego Bongiego i ze środka wysypały się monety.\nGdy liczyliśmy monety, dżingiel powoli ucichł, a wkrótce zniknęła nawet maszyna.
868. [Wydarzenie [971089] — opcja 3 — opcja wyboru] 거대한 봉이 인형을 뽑는다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#2].message
   limit: do 120 znaków
   EN: Get the huge Bongy plushie.
   PL: Wyciągnąć wielkiego pluszowego Bongiego.
869. [Wydarzenie [971089] — opcja 3 — podpowiedź efektu] 선택 시, 코스트 얻음 (일정 확률로 추가 획득)
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#2].messageDesc
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Wydarzenie [971089] — opcja 3 — wariant 1 — rezultat wyboru] 가느다란 집게로 저 거대한 봉이 인형을 들어 올릴 수 있을까?\n\n확신은 없지만, 신중하게 거대한 봉이 인형을 출구 방향으로 들어 올렸다.\n\n인형을 떨어뜨리자, 상품 출구에서 묵직한 금속음이 들려왔다.\n\n“보, 봉이군의 실밥이 전부 터져버렸지 않는가!?”\n“떨어지는 충격을 견디지 못했다.”\n“잠깐. 그것보다 저기 터진 실밥에서 흘러나오는 거, 돈이잖아?”\n\n인형 가득 들어있던 동전을 챙겼다.\n그러는 사이 광고 음악이 서서히 조용해지더니, 이내 기계까지 모습을 감췄다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#2].result[#0]
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Could those flimsy little pincers even lift that massive Bongy plushie?\n\nI wasn't really sure, but I carefully maneuvered the claw and went for the grab anyway.\n\nA heavy metallic thunk rang out from the prize chute as the doll dropped in.\n\n"F-fie! Little Sir Bongy's seams have completely burst!\n"It couldn't withstand the impact of the fall."\n"Hang on, look at that! Something pouring out from the seams~ Hey, that's money!"\n\nWe scooped up the coins stuffed inside the doll.\nWhile we were occupied with the coins, the jingle slowly quieted down, and soon, disappeared with the claw machine.
   PL: Czy tym cienkim chwytakiem da się w ogóle podnieść tak wielkiego pluszowego Bongiego?\n\nPewności nie miałem, ale ostrożnie uniosłem wielkiego pluszowego Bongiego w stronę otworu.\n\nGdy pluszak spadł, z otworu na nagrody dobiegł ciężki metaliczny dźwięk.\n\n“Mo… mości Bongiemu popękały wszystkie szwy, azaliż nie?!”\n“Nie wytrzymał wstrząsu przy upadku.”\n“Czekaj. Ważniejsze, że z tych pękniętych szwów coś się sypie. To przecież kasa, nie?”\n\nZgarnęliśmy monety, którymi pluszak był wypchany.\nW tym czasie dżingiel powoli ucichł, a wkrótce zniknęła nawet maszyna.
871. [Wydarzenie [971089] — opcja 3 — wariant 2 — rezultat wyboru] 가느다란 집게로 저 거대한 봉이 인형을 들어올릴 수 있을까?\n\n확신은 없지만, 신중하게 거대한 봉이 인형을 출구 방향으로 들어올렸다.\n\n인형을 떨어뜨리자, 상품 출구에서 덜그럭거리는 소리가 들려왔다.\n\n“껴서 안 내려오나 봐요.”\n“실밥도 터졌는지, 안에 있던 동전 같은 게 조금 떨어졌네요.”\n<저거라도 주워가자.>\n\n동전을 세는 동안, 광고 음악이 서서히 조용해지더니, 이내 기계까지 모습을 감췄다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971089].options[#2].result[#1]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Could those flimsy little pincers even lift that massive Bongy plushie?\n\nI wasn't really sure, but I carefully maneuvered the claw and went for the grab anyway.\n\nWe could hear a rattle from the prize chute as the doll dropped in.\n\n"It won't come down... I think it's stuck."\n"The seams must've come loose—there are coins falling out."\n<Let's at least pick them up.>\n\nWhile we were occupied with counting the coins, the jingle slowly quieted down, and soon, disappeared with the claw machine.
   PL: Czy tym cienkim chwytakiem da się w ogóle podnieść tak wielkiego pluszowego Bongiego?\n\nPewności nie miałem, ale ostrożnie uniosłem wielkiego pluszowego Bongiego w stronę otworu.\n\nGdy pluszak spadł, z otworu na nagrody dobiegł grzechot.\n\n“Chyba utknął i nie chce zjechać.”\n“Szwy chyba też puściły, bo wypadło trochę czegoś, co wygląda na monety.”\n<Weźmy chociaż to.>\n\nGdy liczyliśmy monety, dżingiel powoli ucichł, a wkrótce zniknęła nawet maszyna.

## Wydarzenie interaktywne [971110]: Bamboo-hatted Kim's Past 1 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

872. [Wydarzenie [971110] — nazwa] 김삿갓의 과거 1
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 1
   PL: Przeszłość Kima w Kapeluszu 1
873. [Wydarzenie [971110] — opis] "저, 실례 좀 하겠는데…"\n\nS사의 골목을 돌아보던 도중, 한 청년이 혹시 도와줄 수 있는지 어렵사리 말을 붙였다.\n\n이야기를 들어보니, 그는 자신에게 입신양명의 뜻이 있어 S사의 공채인 과거시험을 보았고, 좋은 성적을 거두게 되었다고 했다.\n\n하지만 본래라면 좋은 성적으로 급제한 자에겐 집으로 돌아갈 여비와 안내자를 붙여준다고 들었는데, 무언가 잘못 되었는지 자신에게 아무 마중도 나오지 않아 길을 잃어 여기까지 흘러 걸어내려왔다고 했다.\n\n혹시나 근처의 길을 알려줄 수 있는 지 묻는데, 어떻게 해야 할까?
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Um, excuse me..."\n\nAs we were slowly looking around the streets of S Corp., a youth, after fidgeting and hesitating for a moment, walked up to us and asked for help.\n\nThe youth explained that, wishing to better his own status, he took the Royal Examination—akin to a public employment policy in S Corp.—and was able to attain a high grade for himself.\n\nAnd that was where his problems began; as far as he knew, people who passed the exam with flying colors like himself had their travel expenses paid for the homeward trip and were to be granted a guide. But there must've been a misunderstanding or something, because when he left the exam grounds, no one was there to escort him.\n\nConfused by the unexpected turn of events, he wandered away from the exam grounds in search of his escort, lost his bearings, and found himself in these alleys.\n\nHe's asking if we could help him with directions... What should we do?
   PL: “Przepraszam, czy mogę…”\n\nGdy rozglądaliśmy się po zaułkach S Corp., pewien młodzieniec z trudem zebrał się na odwagę i zapytał, czy moglibyśmy mu pomóc.\n\nZ jego opowieści wynikało, że pragnąc zrobić karierę i okryć się sławą, przystąpił do egzaminu urzędniczego, czyli publicznego naboru S Corp., i uzyskał dobry wynik.\n\nSłyszał jednak, że ci, którzy zdadzą z dobrym wynikiem, dostają pieniądze na drogę do domu i przewodnika, ale chyba coś poszło nie tak, bo nikt po niego nie wyszedł, więc zabłądził i tak dotarł aż tutaj.\n\nPyta, czy możemy wskazać mu drogę w okolicy. Co robić?
874. [Wydarzenie [971110] — opcja 1 — opcja wyboru] 안타깝게도 우리도 초행이라서 도와줄 방법이 없다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].options[#0].message
   limit: do 120 znaków
   EN: "Sorry, we've never been here before, either."
   PL: Niestety, my też jesteśmy tu pierwszy raz i nie możemy pomóc.
875. [Wydarzenie [971110] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].options[#0].messageDesc
   limit: do 120 znaków
   EN: No particular effect
   PL: Brak dodatkowych efektów
876. [Wydarzenie [971110] — opcja 1 — wariant 1 — rezultat wyboru] "아, 귀하들도 초행인가?"\n\n그럼 어쩔 수 없겠다며, 그 청년은 입맛을 쩝 다시곤 어디론가로 사라졌다.\n\n"…허어."\n\n그 자가 떠나가자, 뒷편에서 모른척 뒷짐을 지고 있던 김삿갓이 나직하게 한숨을 내쉬었다.\n\n"우두, 뭐라 할 말이 있으신겁니까?"\n"아니, 저거…나 라서."\n\n…갑작스러운 발언에 잠시동안 수감자들이 소란스러워 졌다.\n\n"아직 천지 무서운 줄 모르고 지 잘난 맛에 떠돌아 다닐 때지."\n"마침 과거 주제가 역적이었겠다, 신나서 그런 놈이 다시 나타나지 않게 할 방법을 적어놨다가…"\n"집에 도착해서야 알게 되겠지. 그 역적이란게 자기 윗대의 선조를 가리키는 거란 걸."\n\n"허, 허면… 우두께서 과거에 급제하고서도 관직에 나서지 않으신 것이…"\n\n"할래야 할 수가 있었겠니, 앵두야. 왜 저 천치에게 안내자가 붙지 않았을 것 같냐."\n"나 말곤 다른 사람들은 사정을 전부 알았거든. 자기 선조를 팔아먹고 급제한 후레자식이라고 소문이 파다해졌지."\n\n김삿갓은 아무렇지도 않다는 듯, 농짓거리라도 하듯이 말을 뱉곤, 우리보다 앞서서 길을 걸어 나갔다.\n\n"뭐, 그렇지 않았더라도 내 스스로가 부끄러워 붓을 꺾었지마는."\n\n…살짝 떨리는 손을 얼른 뒷짐을 지고 가리면서.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].options[#0].result[#0]
   limit: do 1960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, you too are unfamiliar with these streets?"\n\nThe youth wandered off, clicking his tongue in disappointment.\n\n"... Hmmh."\n\nAs soon as the youth disappeared from our sight, Bamboo-hatted Kim, who had slinked away to the back of the group, suddenly let out a deep sigh.\n\n"Have you aught to say, Mentor?"\n"Uh, that's... me. I am that youth."\n\n... The sudden reveal threw the Sinners for a brief loop.\n\n"Back then, I was a conceited fool who proudly smelled his own farts, not knowing how ridiculous he appeared."\n"The exam was to compose an essay on a certain someone who has committed treason against S Corp. Full of foolish confidence as always, I wrote them a long paper humiliating the treasonous wretch so that no such embarrassment could ever stain our history again..."\n"... and only upon arriving home did I realize who he was. Who would've known that the 'treasonous wretch' I had excoriated savagely in the exam was none other than my own ancestor?"\n\n"T-then the reason you did not seek out a seat of an official, even after passing the test, was..."\n\n"How could I dare, Aeng-du? Why do you think no escort volunteered to guide my foolish past self?"\n"Because every soul in S Corp. but myself already knew what I had done, who I was—a bastard who betrayed his own ancestor's name to pass an exam."\n\nKim muttered placidly as though he was sharing a mildly funny joke, then walked ahead of us...\n\n"But they needn't have shamed me into breaking my brush, for I had already done that myself."\n\n... while quickly hiding his shaking hand beneath the other.
   PL: “Ach, waszmościowie też są tu pierwszy raz?”\n\nSkoro tak, trudno, rzekł młodzieniec, cmoknął z niezadowoleniem i gdzieś zniknął.\n\n“…Hmm.”\n\nGdy odszedł, Kim w Kapeluszu, który do tej pory stał z tyłu z rękami założonymi za plecami, jakby nic go to nie obchodziło, cicho westchnął.\n\n“Czy Przywódca chce coś powiedzieć?”\n“Nie, to… to byłem ja.”\n\n…Na tę niespodziewaną uwagę Grzesznicy na chwilę podnieśli wrzawę.\n\n“Z czasów, kiedy jeszcze nie bałem się ani nieba, ani ziemi i włóczyłem się zachwycony samym sobą.”\n“Akurat tematem egzaminu był zdrajca, więc w uniesieniu rozpisałem się, jak sprawić, żeby taki łotr nigdy więcej się nie pojawił…”\n“A dopiero w domu się dowie, że ten zdrajca to jego własny przodek.”\n\n“T-to znaczy… że Przywódca, choć zdał egzamin, nie objął urzędu, bo…”\n\n“A choćbym chciał, to czy mógłbym, Aeng-du? Jak myślisz, czemu temu durniowi nikt nie dał przewodnika?”\n“Wszyscy oprócz mnie znali całą sprawę. Po świecie poszła plotka, że jestem sukinsynem, który sprzedał własnego przodka, żeby zdać egzamin.”\n\nKim w Kapeluszu wyrzucił to z siebie, jakby nic go to nie obchodziło, jakby żartował, i ruszył przodem.\n\n“Zresztą nawet gdyby nie to, i tak sam złamałbym pędzel ze wstydu.”\n\n…szybko chowając za plecami lekko drżące dłonie.
877. [Wydarzenie [971110] — opcja 2 — opcja wyboru] 일행에게 혹시 도울 방법이 있는지 물어보겠다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].options[#1].message
   limit: do 120 znaków
   EN: "Let me ask my group if they can help."
   PL: Zapytam towarzyszy, czy mogą jakoś pomóc.
878. [Wydarzenie [971110] — opcja 2 — podpowiedź efektu] 탐식 · 오만 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971110].options[#1].messageDesc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971111]: Bamboo-hatted Kim's Past 2 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

879. [Wydarzenie [971111] — nazwa] 김삿갓의 과거 2
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 2
   PL: Przeszłość Kima w Kapeluszu 2
880. [Wydarzenie [971111] — opis] 품에 칼을 품은 자가 길가에서 아무렇게나 앉아 하늘을 멍하니 바라보고 있다.\n\n"…아."\n\n우리를 눈치챘는지, 그는 우리의 행색을 쓰윽 둘러보다가, 다시 그 자리에 퍼질러 앉았다.\n\n"지나들 가쇼. 귀하들에게 위협을 가할 생각은 없어."\n\n조금 다르긴 하지만, 어디선가 들어본 듯한 목소리라는 생각이 드는데…\n\n"구름 흘러가는거 본다고 답이 나오진 않을 걸."\n\n그 때, 갑작스레 김삿갓이 불쑥 말을 던졌다.\n…아, 그럼 저 사람이…\n\n"…귀하는 날 아나?"\n"꼭 알아야만 훈수를 두나? 바둑판 근처를 지나가다보면 으레 두는 거지."\n\n그 자는 짐짓 놀란듯 눈을 동그랗게 뜨다가, 이내 무언가를 말하기 시작했다.\n\n"적어도 귀하가 나보단 고단수인 것 같으니 말 좀 여쭙지."\n"내 뒤를 돌아보니 두었던 수가 더럽고 부끄러워 흙바닥에서 칼밥이나 먹고 살려하는데."\n"청렴하고 정의로우신 분이 나를 주워 칼로 쓰려 하시는데, 그 분 손도 더럽힐까 걱정이거든."\n"어째, 귀하는 이 수를 두겠나? 아니면…"
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].desc
   limit: do 1740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Navigating our way through the streets of S Corp., we come across a young man hugging a blade, his gaze wandering blankly toward the sky.\n\n"... Ah."\n\nHe seemed to have caught us staring—he turned his head toward us, gave us a once-over, then slumped back where he sat.\n\n"Pass on by, folks. I have no intent of bringing you harm."\n\nHis voice was familiar... but I couldn't quite place my finger on it.\n\n"Search not for a revelation in the clouds drifting by, for they hold no answers."\n\nKim blurted out of the blue as we were about to walk past the sword-hugging man.\nOh, then that man must be...\n\n"... Do you know me?"\n"Must I know you to impart some unsolicited advice? A meddler in me simply cannot help himself when walking past a disadvantageous game of baduk."\n\nThe man widened his eyes in brief surprise, then began in a contemplative voice.\n\n"You are a player of greater <i>dan</i> than I—that I can tell; so if you will, permit me to solicit some advice."\n"Shamed I am of my past plays, for they were dishonorable and deserving of ridicule; thus I had begun to wonder if I would be of better use should I become a blade for hire..."\n"Then, a man of incorruptible integrity, a just soul, sought me out and asked me that I serve as his blade. Yet, I worry that my filth may befoul his hands, too."\n"What say you? Would you say that I take this opportunity and make this play? Or..."
   PL: Przy drodze siedzi niedbale ktoś z mieczem przy piersi i bezmyślnie patrzy w niebo.\n\n“…Ach.”\n\nChyba nas zauważył, bo zmierzył nas wzrokiem od stóp do głów, po czym znów rozwalił się na swoim miejscu.\n\n“Idźcie swoją drogą. Nie zamierzam waszmościom grozić.”\n\nTen głos jest trochę inny, ale wydaje mi się, że gdzieś już go słyszałem…\n\n“Od patrzenia, jak płyną chmury, odpowiedź się nie znajdzie.”\n\nWtedy Kim w Kapeluszu nagle się wtrącił.\n…Ach, to znaczy, że ten człowiek to…\n\n“…Waść mnie znasz?”\n“A trzeba kogoś znać, żeby mu podpowiadać? Jak się przechodzi obok czyjejś partii go, zawsze się coś podpowie.”\n\nUdał zaskoczenie i szeroko otworzył oczy, po czym zaczął mówić.\n\n“Skoro waść gra chyba lepiej ode mnie, pozwól, że zapytam.”\n“Gdy oglądam się za siebie, ruchy, które wykonałem, są brudne i haniebne, więc chciałem już tylko żyć z miecza, w błocie.”\n“A teraz pewien prawy i sprawiedliwy człowiek chce mnie przygarnąć i użyć jako swojego miecza, tylko boję się, że przeze mnie i jego ręce się ubrudzą.”\n“Jak sądzisz, waść wykonałbyś ten ruch? Czy może…”
881. [Wydarzenie [971111] — opcja 1 — opcja wyboru] 김삿갓에게 대답을 맡긴다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#0].message
   limit: do 120 znaków
   EN: Let Bamboo-hatted Kim answer.
   PL: Pozwolić odpowiedzieć Kimowi w Kapeluszu.
882. [Wydarzenie [971111] — opcja 1 — podpowiedź efektu] 선택 시, 참격 E.G.O 기프트 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)
883. [Wydarzenie [971111] — opcja 1 — wariant 1 — rezultat wyboru] "수가 부끄러워도 어떻겠나."\n\n"어차피 물러줄 사람도 그 바둑판 위에는 없는 것 같은데, 별수가 있겠어? 둬야지."\n\n"그리 갔다가 결국엔 죄다 뜯겨서 크게 집을 잃으면 어쩌려고?"\n\n"그러면 돌을 던져야지."\n"끝까지 갔는데도 그 모양이면 방법이 있나. 일단 끝까지나 가기나 해봐."\n"어차피 흐름따라 수를 둘 뿐이잖아?"\n\n"……."\n"이제 마주쳤을 뿐인데, 어째 뼛속까지 전부 들여다보신 듯 하군."\n"이건 훈수값이요."\n\n청년… 아니, 과거의 김삿갓은 뭔가를 깨달은 모양인지 지팡이 같은 무언가를 우리에게 쥐어주곤 어딘가로 뛰어갔다.\n\n"…이미 잘못 둔 수, 이어가서 달라질 것은 없지만."\n김삿갓의 그런 중얼거림이 슬쩍 들린 것만도 같았다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#0].result[#0]
   limit: do 1220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Shamed you may be of your past plays, yet what of it?"\n\n"What choice have you got but to continue placing the stones, when the game shall avail you no mercy of reverting a move?"\n\n"What if continuing this play leads me to lose all of my territories?"\n\n"Then resign the game."\n"You've given it all to the end, and if it is indeed a bitter one, then what can you do? The least you can do is play it until the game is called."\n"You're playing by following the flow anyhow, aren't you?"\n\n"......."\n"Though we have but just met, it seems as though your gaze penetrates deep into my bones, stranger."\n"Take this as a token of my thanks for your 'meddling.'"\n\nA lightbulb seemed to have gone off in his head; light flashed in the eyes of the man, or Bamboo-hatted Kim of the past, and he jumped to his feet and sped off, but not before handing us something.\n\n"... Not that you'll be able to do anything to change the course of this losing game."\nI think I heard Kim whisper.
   PL: “Choćby ruch był haniebny, cóż z tego?”\n\n“I tak nie widzę przy tej planszy nikogo, kto pozwoliłby ci cofnąć ruch, więc co ci zostaje? Graj dalej.”\n\n“A jeśli tak zagram, a w końcu wszystko mi wybiją i stracę całe terytorium?”\n\n“To wtedy poddasz partię.”\n“Skoro dojdziesz do końca, a dalej będzie tak źle, to nic się nie poradzi. Najpierw dograj do końca.”\n“I tak przecież grasz, idąc z biegiem partii, nie?”\n\n“…”\n“Dopiero co się spotkaliśmy, a jakby waść przejrzał mnie do szpiku kości.”\n“To za podpowiedź.”\n\nMłodzieniec… nie, dawny Kim w Kapeluszu chyba coś zrozumiał, bo wcisnął nam do rąk coś jakby laskę i gdzieś pobiegł.\n\n“…Choć ciągnięcie źle zagranej partii niczego nie zmieni.”\nZdawało mi się, że słyszę ciche mamrotanie Kima w Kapeluszu.
884. [Wydarzenie [971111] — opcja 2 — opcja wyboru] 수감자에게 대답을 맡긴다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#1].message
   limit: do 120 znaków
   EN: Let a Sinner answer instead.
   PL: Pozwolić odpowiedzieć Grzesznikowi.
885. [Wydarzenie [971111] — opcja 2 — podpowiedź efektu] 나태 · 오만 유리 판정 진행 시, 선택한 인격 체력 회복
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Pride Advantage check to heal the selected Identity.
   PL: Test z ułatwieniem (Lenistwo · Pycha): wybrana Tożsamość odzyskuje HP

## Wydarzenie interaktywne [971112]: Bamboo-hatted Kim's Past 3 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

886. [Wydarzenie [971112] — nazwa] 김삿갓의 과거 3
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].name
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Past 3
   PL: Przeszłość Kima w Kapeluszu 3
887. [Wydarzenie [971112] — opis] 어두컴컴한 감옥 안에 누군가 얼이 빠진 채로 앉아있다.\n\n"허…"\n\n김삿갓의 허탈한 호흡이 채 흐트러지기도 전에…\n\n"누구냐!"\n\n날카로운 목소리가 그 공간을 파고들었다. 아무래도 감옥을 지키는 자들에게 들킨 것 같다.\n\n어떻게 해야 할까?
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I catch a glimpse of a figure, staring off into the darkness of the unlit prison.\n\n"Hah..."\n\nBamboo-hatted Kim lets out a sigh, but before he even fully exhales...\n\n"Who goes there?!"\n\nA sharp cry cuts through the stagnant air. Someone here must've noticed us.\n\nWhat should we do?
   PL: W mrocznym więzieniu ktoś siedzi z nieobecnym spojrzeniem.\n\n“Ech…”\n\nZanim zdążył się rozwiać bezradny oddech Kima w Kapeluszu…\n\n“Kto tam?!”\n\nPrzestrzeń przeszył ostry głos. Chyba nakryli nas strażnicy więzienia.\n\nCo robić?
888. [Wydarzenie [971112] — opcja 1 — opcja wyboru] 이곳을 지키는 자라고 한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#0].message
   limit: do 120 znaków
   EN: Claim that we are fellow guards keeping their eyes on the prisoner.
   PL: Powiedzieć, że pilnujemy tego miejsca.
889. [Wydarzenie [971112] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#0].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
890. [Wydarzenie [971112] — opcja 1 — wariant 1 — rezultat wyboru] "씨알이 먹히는 소리를 해야할 것 아냐!"\n\n뻔뻔하게 옥을 지키는 자라고 말하는 것은 역시 먹히진 않은 것 같다…\n\n불같이 화를 내며 검을 뽑아드는 자를 피해, 쫓기듯이 다른 구역으로 이동했다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#0].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "At least put a little effort into your lies, huh?!"\n\nClearly, pretending to be prison guards the way we are was a lie too easily disproven...\n\nWe took to our heels as the woman, red with anger, came after us with her sword unsheathed.
   PL: “Moglibyście chociaż łgać wiarygodniej!”\n\nBezczelne twierdzenie, że pilnujemy więzienia, jednak nie chwyciło…\n\nUciekając przed tą, która w gniewie dobyła miecza, jak zwierzyna przed pościgiem przenieśliśmy się w inną część.
891. [Wydarzenie [971112] — opcja 2 — opcja wyboru] 무기를 꺼내어 경계한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#1].message
   limit: do 120 znaków
   EN: Unsheathe our weapons and stand ready for battle.
   PL: Dobyć broni i mieć się na baczności.
892. [Wydarzenie [971112] — opcja 2 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 참격 E.G.O 기프트 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain a Slash E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (Cięcie)
893. [Wydarzenie [971112] — opcja 2 — wariant 1 — rezultat wyboru] "…옥졸이 아니군."\n\n의외로 무기를 꺼내든 우리를 뜯어보던 목소리의 주인은, 개의치 않는다는듯… 그러나 적의도 없다는 듯 터벅터벅 걸어왔다.\n\n그러곤 오히려, 감옥 안에 든 누군가에게 말을 걸었다.\n\n"귀하가 설명해봐. 이들은 누구고, 또 무슨 일이 있었는지를…"\n\n그 자가 열심히 감옥에 있는 자에게 말을 걸지만, 그 안에서 돌아오는 대답은 없다.\n\n"…하. 시체마냥 기운이 빠져가지곤."\n\n가벼운 한숨을 내쉰 그 자는, 이번엔 우리에게 다시 말을 걸었다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#1].result[#0]
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... You're not the prison guards."\n\nThe woman who called us stood there for a moment, nonchalantly trying to gauge us even as we stood with our weapons drawn. Then, she walked toward us in a gait that could not be called aggressive.\n\nBut instead of chatting with us, she called upon the figure sitting inside the prison.\n\n"Would you care to explain? Who are they? And... what happened?"\n\nThe one-sided exchange continued for a while as she tried various lines of questioning to chat up the figure inside the cell, but it was to no avail.\n\n"... Hah. Might as well be talking to a corpse long dead."\n\nShe let out an exasperated sigh before turning to us.
   PL: “…To nie strażnicy.”\n\nWłaścicielka głosu, która przyglądała się nam, gdy wbrew oczekiwaniom dobyliśmy broni, podeszła ciężkim krokiem, jakby się tym nie przejmowała… ale też bez wrogości.\n\nA potem zamiast do nas zwróciła się do kogoś w celi.\n\n“Niechże waść wyjaśni. Kim oni są i co się stało…”\n\nUsilnie próbowała coś z niego wydobyć, ale z celi nie padła żadna odpowiedź.\n\n“…Ha. Siły z niego uszły jak z trupa.”\n\nWestchnęła lekko i tym razem znów zwróciła się do nas.

## Wydarzenie interaktywne [97111201]: Bamboo-hatted Kim's Past 3 (ActionEvents_Mirror7)
- plik gry: `ActionEvents_Mirror7.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

894. [Wydarzenie [97111201] — nazwa] 김삿갓의 과거 3
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].name
   (powtórzenie elementu 886 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
895. [Wydarzenie [97111201] — opis] "귀하들도 저 녀석을 보러 온 자들 아닌가? 뜻을 함께 도모하는 자들인가?"
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].desc
   limit: do 120 znaków
   EN: "Are you not here to visit him as well? Might you be those who share his purpose?"
   PL: “Czyż i waszmościowie nie przyszli zobaczyć się z tamtym? Czy dzielicie z nim cel?”
896. [Wydarzenie [97111201] — opcja 1 — opcja wyboru] 아니라고 한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#0].message
   limit: do 120 znaków
   EN: Say that you're not.
   PL: Zaprzeczyć.
897. [Wydarzenie [97111201] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#0].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Wydarzenie [97111201] — opcja 1 — wariant 1 — rezultat wyboru] "…뭐?"\n"그렇다는 건… 조정의 옥에 잡것들이 들었다고 간주해도 된다는 것인가?"\n\n무어라 변명할 새도 주지 않고 우리를 향해 달려드는 자를 피해서, 우리는 황급히 다른 곳으로 도망칠 수밖에 없었다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... You're not?"\n"Then might I... consider you naught but spies who have infiltrated the prison of the Royal Court?"\n\nWe took to our heels as the woman, without giving us even a second to explain ourselves, charged at us with her weapon drawn.
   PL: “…Co?”\n“Czy to znaczy… że mogę uznać, iż do więzienia dworu zakradły się szumowiny?”\n\nNie dając nam czasu na żadne wyjaśnienia, rzuciła się na nas, a my w pośpiechu musieliśmy uciekać gdzie indziej.
899. [Wydarzenie [97111201] — opcja 2 — opcja wyboru] 맞다고 하며, 자초지종을 설명한다.
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#1].message
   limit: do 120 znaków
   EN: Say that you are, and explain the situation.
   PL: Potwierdzić i wyjaśnić całą sprawę od początku.
900. [Wydarzenie [97111201] — opcja 2 — podpowiedź efektu] 색욕 · 오만 유리 판정 진행 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Pride Advantage check to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha): otrzymujesz E.G.O Gift (Cięcie)

## Wydarzenie interaktywne [971115]: Le Rouge Casualwear Hall, 1F (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

901. [Wydarzenie [971115] — nazwa] 1층 르루주 SPA 관
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].name
   limit: do 40 znaków
   EN: Le Rouge Casualwear Hall, 1F
   PL: Dział SPA Le Rouge, 1. piętro
902. [Wydarzenie [971115] — opis] "젠장! 유행이 또 지나버렸잖아!"\n\n르루주 점원이 리스트를 보며 진열대에 걸린 옷들을 신경질적으로 바닥에 내팽개치고 있다.\n\n"형광 체크무늬 시즌이 지나간 지 얼마나 됐다고. 이젠 폴카도트? 하!"\n\n이젠 쓸모가 없어진 것 같은데… 우리가 가져가면 도움이 되지 않을까?
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Damn it! The trend's changed again!"\n\nA Rouge sales associate scans a list, yanking clothes from the racks and flinging them onto the floor one after another.\n\n"Fluorescent plaid only just went out. Now it's polka dots? Hah!"\n\nLooks like they have no use for any of those clothes now... Maybe we can take them off their hands?
   PL: “Cholera! Moda znowu przeminęła!”\n\nSprzedawca Le Rouge, zerkając na listę, nerwowo zrzuca na podłogę ubrania wiszące na wieszakach.\n\n“Ledwie minął sezon na fluorescencyjną kratę, a teraz groszki? Ha!”\n\nChyba już się do niczego nie przydadzą… Może przyda się, jeśli je weźmiemy?
903. [Wydarzenie [971115] — opcja 1 — opcja wyboru] 유행이 지났다면 가져가도 될지 물어본다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#0].message
   limit: do 120 znaków
   EN: Ask if we can have the out-of-fashion clothes.
   PL: Zapytać, czy skoro wyszły z mody, możemy je zabrać.
904. [Wydarzenie [971115] — opcja 1 — podpowiedź efektu] 색욕 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#0].messageDesc
   limit: do 140 znaków
   EN: Lust & Gluttony Advantage check. Pass to gain a Keywordless E.G.O Gift (failing begins a combat Encounter)
   PL: Test z ułatwieniem (Żądza · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny) (porażka: walka)
905. [Wydarzenie [971115] — opcja 2 — opcja wyboru] 무시한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#1].message
   (powtórzenie elementu 760 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Wydarzenie [971115] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#1].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
907. [Wydarzenie [971115] — opcja 2 — wariant 1 — rezultat wyboru] 유행이 지나버렸다는 말을 듣고 나니 멀쩡해보이던 옷이 괜스레 촌스러워 보인다.\n\n굳이 챙길 필요는 없을 것 같다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#1].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Funny. Now that we know they've gone out of fashion, the clothes that looked perfectly fine a moment ago suddenly seem a little tacky.\n\nProbably not worth taking after all.
   PL: Kiedy usłyszeliśmy, że wyszły z mody, ubrania, które wyglądały całkiem porządnie, nagle wydały się jakieś obciachowe.\n\nChyba nie warto ich brać.

## Wydarzenie interaktywne [971116]: Sous Chef (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

908. [Wydarzenie [971116] — nazwa] 수셰프
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].name
   limit: do 40 znaków
   EN: Sous Chef
   PL: Zastępca szefa kuchni
909. [Wydarzenie [971116] — opis] "이번 시즌 정육 소다 먹고 가라는 거예요!"\n\n소다가 흘러나오는 분수대 앞에서 수셰프가 지나가던 우리를 붙잡았다.\n\n"까망 갈치, 싱싱한 유체, 낚시꾼 의자까지… 츄릅, 구하기 힘든 재료들을 잔뜩 우려냈다는 거예요!"\n\n"처음 먹어보는 거라면 한 컵에 단돈 3눈알이라는 거예요. 엄청 싸다는 거예요! 특별 할인인 거예요! 다시 오지 않을 기회라는 거예요!"\n\n생각보다 저렴한데… 먹어볼까?
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Come try this season's Meat Soda, you hear?"\n\nSous Chef stops us beside a fountain bubbling with soda.\n\n"Camemblack Scabbardfish... fresh larva, even a fisherman's chair... *slurp* I infused it with all kinds of rarity-rare ingredients, you hear?"\n\n"First time? Then it's just 3 eyeballs a cup, you hear? It's crazy value, you hear? Special discount, you hear? Once-in-a-lifetime deal, you hear?"\n\nThat is indeed cheaper than expected... Should we try it?
   PL: “Spróbujcie mięsnej sody tego sezonu, słyszysz?!”\n\nPrzed fontanną, z której tryska soda, Zastępca szefa kuchni zatrzymał nas w przejściu.\n\n“Czarny pałasz, świeże larwy, a nawet krzesło wędkarza… Mlask, wywarzyłem w niej mnóstwo trudnych do zdobycia składników, słyszysz?”\n\n“Jak pierwszy raz, to kubek za jedyne 3 gałki oczne, słyszysz? Strasznie tanio, słyszysz? Specjalna zniżka, słyszysz? Taka okazja się nie powtórzy, słyszysz?”\n\nTaniej, niż myślałem… Spróbujemy?
910. [Wydarzenie [971116] — opcja 1 — opcja wyboru] 한 컵 달라고 한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#0].message
   limit: do 120 znaków
   EN: Ask for a cup of soda.
   PL: Poprosić o kubek.
911. [Wydarzenie [971116] — opcja 1 — podpowiedź efektu] 색욕 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Gluttony Advantage check. Pass to gain a Keywordless E.G.O Gift
   PL: Test z ułatwieniem (Żądza · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
912. [Wydarzenie [971116] — opcja 2 — opcja wyboru] 그래도 저건 좀… 못 먹을 것 같다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#1].message
   limit: do 120 znaków
   EN: Still, that looks a little... hard to stomach.
   PL: Mimo wszystko to… chyba nie przejdzie nam przez gardło.
913. [Wydarzenie [971116] — opcja 2 — podpowiedź efektu] 선택 시, 모든 아군 체력 감소
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#1].messageDesc
   limit: do 120 znaków
   EN: All allies lose HP
   PL: Po wyborze wszyscy sojusznicy tracą HP.
914. [Wydarzenie [971116] — opcja 2 — wariant 1 — rezultat wyboru] "정성껏 우려낸 정육 소다를 무시하는 거예요?!"\n\n수셰프는 투박한 식칼을 양손에 쥐어들곤 마구 휘두르기 시작했다.\n\n"그렇다면 재료가 되어 소다 맛을 직접 느끼라는 거예요!"\n\n수감자들과 함께 허겁지겁 도망쳤지만, 눈 깜짝할 새에 우리를 스치고 다니는 칼부림을 모두 피할 수는 없었다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#1].result[#0]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You can't just turn down the Meat Soda I worked so hard to make, you hear?!"\n\nSous Chef grabs a pair of crude cleavers in both of her hands and starts swinging wildly.\n\n"Looks like I'll have to infuse the flavors into you, you hear? You'll be my next ingredient, you hear?!"\n\nWe make a run for it, but there was no escaping that tiny whirlwind of cleaver blades unscathed.
   PL: “Gardzicie mięsną sodą, którą tak starannie wywarzyłem, słyszysz?!”\n\nZastępca szefa kuchni chwycił w obie ręce toporne tasaki i zaczął nimi wymachiwać na oślep.\n\n“To zostańcie składnikiem i sami poczujcie smak sody, słyszysz?!”\n\nRazem z Grzesznikami w popłochu rzuciliśmy się do ucieczki, ale nie zdołaliśmy uniknąć wszystkich ciosów tasaków, które w mgnieniu oka śmigały tuż obok nas.

## Wydarzenie interaktywne [971117]: Le Noir, 3F (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

915. [Wydarzenie [971117] — nazwa] 르누아르 3층
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].name
   limit: do 40 znaków
   EN: Le Noir, 3F
   PL: Le Noir, 3. piętro
916. [Wydarzenie [971117] — opis] "이번 시즌 신상에 관심이 있나?"\n\n르누아르 메종을 둘러보던 중, 온몸을 검은 원단으로 감싼 점원들이 다가왔다.\n\n"보는 눈이 있군. 씨실과 날실의 균형이 정교한 옷이지."\n\n"조직이 치밀한데도 뻣뻣한 기색 없이 부드러운 원단의 장점을 제대로 살렸고."\n\n"땀수는 무려 32땀이나 되지. 설령 지하층을 뒹굴어도 해지지 않을 옷감… 바로 우리 브랜드의 시그니처다."\n\n"붉은 것들이 얼기설기 엮어놓은 허접한 살점 뭉텅이와는 비교할 바가 아니지."\n\n"어때, 구매하겠나?"
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Interested in this season's new arrivals?"\n\nWe were browsing the Maison du Noir when a group of sales associates wrapped head to toe in black fabric approached us.\n\n"You have an eye for quality. This one here—the balance of warp and weft is exquisite."\n\n"A dense weave, yet not a trace of stiffness. It brings out the softness of the fabric beautifully."\n\n"32 stitches to the inch. You could roll across the basement floors and still not wear it through. That ruggedness is woven into the spirit of our signature style."\n\n"Those crude slabs of flesh the Le Rouges stitch together cannot possibly compare to this masterpiece."\n\n"Well? Are you going to make the purchase?"
   PL: “Zainteresowani nowościami tego sezonu?”\n\nGdy rozglądaliśmy się po Maison du Noir, podeszli do nas sprzedawcy owinięci od stóp do głów czarnym materiałem.\n\n“Macie oko. Ten strój ma misternie wyważony wątek i osnowę.”\n\n“Splot jest gęsty, a mimo to bez śladu sztywności, w pełni wydobywa zalety miękkiego materiału.”\n\n“Aż 32 ściegi na cal. Materiał, który nie przetrze się, choćbyś tarzał się po podziemnych piętrach… Oto znak rozpoznawczy naszej marki.”\n\n“Nie ma porównania z marnymi płatami mięsa, które tamci czerwoni byle jak zszywają.”\n\n“No i jak, kupujecie?”
917. [Wydarzenie [971117] — opcja 1 — opcja wyboru] 눈알이 없지만 르누아르의 미학에 공감한다며 흥정한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#0].message
   limit: do 120 znaków
   EN: Try bargaining by appealing to Le Noir's aesthetic despite our empty eyeball wallet.
   PL: Targować się bez gałek ocznych, zachwycając się estetyką Le Noir.
918. [Wydarzenie [971117] — opcja 1 — podpowiedź efektu] 나태 · 질투 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Envy Advantage check. Pass to gain a Tremor E.G.O Gift
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Drżenie)
919. [Wydarzenie [971117] — opcja 2 — opcja wyboru] 눈알이 없다고 한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#1].message
   limit: do 120 znaków
   EN: Tell them we don't have any eyeballs.
   PL: Powiedzieć, że nie mamy gałek ocznych.
920. [Wydarzenie [971117] — opcja 2 — podpowiedź efektu] 선택 시, 모든 아군 정신력 감소
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#1].messageDesc
   limit: do 120 znaków
   EN: All allies lose SP
   PL: Poczytalność wszystkich sojuszników spada.
921. [Wydarzenie [971117] — opcja 2 — wariant 1 — rezultat wyboru] "흠… 눈알이 없다고?"\n\n우리가 내민 동전을 본체만체하던 르누아르 점원이 말했다.\n\n"소꿉장난도 아니고… 이런 걸 왜 모으고 다니는 거지?"\n\n"우리 르누아르 메종의 격에 맞는 고객들은 확실히 아니군."\n\n"시간 낭비했어. 출구는 저쪽이야."
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#1].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm... no eyeballs?"\n\nThe Le Noir sales associate barely glances at the coins we offer.\n\n"What is this, child's play? Some juvenile toy you're seen fit to carry around?"\n\n"You are clearly not the sort of clientele the Maison du Noir should be catering to."\n\n"You wasted enough of my time. The exit is that way."
   PL: “Hm… Nie macie gałek ocznych?”\n\nSprzedawca Le Noir ledwie raczył spojrzeć na podane monety.\n\n“To jakaś zabawa w sklep? Po co nosicie przy sobie takie rzeczy?”\n\n“Z pewnością nie jesteście klientami na miarę naszej Maison du Noir.”\n\n“Szkoda czasu. Wyjście jest tam.”
922. [Wydarzenie [971117] — opcja 3 — opcja wyboru] 르루주 부티크가 더 세련되어 보이는데…?
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#2].message
   limit: do 120 znaków
   EN: Boutique du Rouge's lineup looks more stylish, though...?
   PL: Boutique du Rouge wygląda bardziej elegancko…?
923. [Wydarzenie [971117] — opcja 3 — podpowiedź efektu] 색욕 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#2].messageDesc
   limit: do 120 znaków
   EN: Lust & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift
   PL: Test z ułatwieniem (Żądza · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

## Wydarzenie interaktywne [971118]: One-leg, Four-legs (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

924. [Wydarzenie [971118] — nazwa] 원레그, 포레그
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].name
   limit: do 40 znaków
   EN: One-leg, Four-legs
   PL: Jednonóg, Czworonóg
925. [Wydarzenie [971118] — opis] 르누아르의 신발관에 들어가자 원레그가 포레그를 매섭게 타박하고 있다.\n\n"미천하고 역겨운 녀석. 네놈이 내딛는 걸음 소리, 그 간격이 끔찍하게 짧다는 걸 느낄 때마다 구역질이 올라와."\n\n"죄송합니다… 원레그님…"\n\n"닥쳐. 거추장스러운 다리를 주렁주렁 달고 다니는 비천한 것이 걸리적거리는 말까지 내뱉으니 당장에라도 귀를 씻고 싶은 심정이야."\n\n"……."\n\n"대답도 안 하는 건가? 하! 차라리 저 옆에서 망해가는 르루주 족속들을 데려다 쓰는 게 낫겠어."\n\n"그 둘이 지면에 비벼대는 다리 개수는 똑같아도 천하디천한 너보다 일은 두 배로 잘할 테니!"\n\n포레그는 쏟아지는 폭언을 온몸으로 견디며 오들오들 떨고 있다…\n\n"너… 너무한 것 아닌가…?"\n\n"옆에서 들어도 열받네 이거…"\n\n… 듣고 있자니 좀 심한 것 같다…\n\n어떻게 할까?
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As we enter Le Noir's Footwear Hall, we find One-leg tearing Four-legs a new one.\n\n"You vile, lowly little thing. The vulgar sound of your appendages clopping against the floor revolts me. The worst part is how disgustingly close together they are."\n\n"Please forgive me... One-leg..."\n\n"Quiet. Dragging around all those useless legs was bad enough. Now you're cluttering my ears with useless words too, you hideous thing."\n\n"......"\n\n"No excuses this time? Hah! I'd rather hire those Le Rouge wretches next door. Down on their luck, but still better than your kind."\n\n"Between the two of them, they'd have the same number of legs scraping the floor and still get twice as much work done as you!"\n\nFour-leg trembles in fear under the relentless abuse.\n\n"S-such cruel treatment, forsooth..."\n\n"Bloody hell, I'm gettin' pissed off just listening to this..."\n\n... This is getting hard to watch.\n\nWhat should we do?"
   PL: Gdy weszliśmy do Działu obuwia Le Noir, Jednonóg bezlitośnie łajał Czworonoga.\n\n“Ty nędzne, obrzydliwe stworzenie. Kiedy słyszę twoje kroki i czuję, jak okropnie krótkie są między nimi odstępy, aż mnie mdli.”\n\n“Przepraszam… pani Jednonóg…”\n\n“Milcz. Ohydny stwór obwieszony zawadzającymi nogami jeszcze wypluwa zawadzające słowa, aż chciałoby się natychmiast umyć uszy.”\n\n“…”\n\n“Nawet nie odpowiesz? Ha! Już lepiej byłoby wziąć do pracy tych upadających Le Rouge z sąsiedztwa.”\n\n“Tamtych dwoje szoruje po ziemi tyle samo nóg, ale i tak pracowaliby dwa razy lepiej niż taki nędznik jak ty!”\n\nCzworonóg całym sobą znosi lawinę obelg i dygocze…\n\n“To… to azaliż nie przesada…?”\n\n“Aż mnie szlag trafia, jak tego słucham…”\n\n…Słuchając tego, mam wrażenie, że to już lekka przesada…\n\nCo robimy?
926. [Wydarzenie [971118] — opcja 1 — opcja wyboru] 포레그를 감싼다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#0].message
   limit: do 120 znaków
   EN: Stand up for Four-legs.
   PL: Ująć się za Czworonogiem.
927. [Wydarzenie [971118] — opcja 1 — podpowiedź efektu] 나태 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
928. [Wydarzenie [971118] — opcja 2 — opcja wyboru] 무시하고 조용히 지나간다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#1].message
   limit: do 120 znaków
   EN: Ignore the situation and move on.
   PL: Zignorować to i cicho przejść obok.
929. [Wydarzenie [971118] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#1].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Wydarzenie [971118] — opcja 2 — wariant 1 — rezultat wyboru] 잘못 걸렸다간 한참을 붙잡혀 있을 것 같다.\n\n둘의 눈에 띄지 않게 조용히 지나간다.\n\n그곳을 빠져나올 때까지도 구박은 끝날 줄 모르고 계속 이어졌다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#1].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Getting involved would probably keep us here for quite a while.\n\nWe slip past without drawing either of their attention.\n\nEven as we leave, One-leg's berating shows no sign of stopping.
   PL: Jak się tu w coś wplączemy, zatrzymają nas na długo.\n\nPrzechodzimy cicho, żeby żadne z nich nas nie zauważyło.\n\nZanim się stamtąd wydostaliśmy, łajanie trwało dalej i nie zanosiło się na koniec.

## Wydarzenie interaktywne [971119]: Palette and Putty (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

931. [Wydarzenie [971119] — nazwa] 팔레트와 퍼티
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].name
   limit: do 40 znaków
   EN: Palette and Putty
   PL: Palette i Putty
932. [Wydarzenie [971119] — opis] 형형색색으로 빛나는 형광빛 염료가 곳곳에서 흘러내리며 통을 채우고 있다.\n\n그 사이, 팔레트가 복슬복슬한 머리로 바닥을 쓸고 다니며 퍼티의 다리를 이리저리 확인하고 있다.\n\n"무릎에 염료 찌꺼기가 잔뜩 끼었네. 언니 많이 불편했겠다."\n\n"……."\n\n"긁어내지지도 않네… 이미 틈새까지 흘러들어가서 굳었어. 새로 바꿔야 할 것 같아."\n\n"거기, 당신들. 혹시 시간 괜찮아?"\n\n"저기 안쪽 창고에서 우리 언니의 무릎 좀 구해다 줄 수 있어? 직접 가고 싶지만… 염색 작업이 한창이라 눈을 떼기 어렵거든."
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Fluorescent dyes in every color stream down into vats around the room.\n\nBetween them, Palette sweeps the floor with her fluffy hair while checking Putty's legs from every angle.\n\n"You've got dye residue gunking your knee joints. This must've been really uncomfortable, Big Sis."\n\n"......"\n\n"I can't even scrape it off... It's already seeped into the gaps and hardened. I think we'll have to replace the whole thing."\n\n"Hey, you there. Got a minute?"\n\n"Could you grab a new knee for my sister from the storeroom in the back? I'd go myself, but I'm right in the middle of dyeing. Can't leave it unattended."
   PL: Fluorescencyjne barwniki we wszystkich kolorach spływają zewsząd i wypełniają kadzie.\n\nPomiędzy nimi Palette zamiata podłogę kudłatą głową i ze wszystkich stron ogląda nogi Putty.\n\n“Masz kolana pełne resztek barwnika. Musiało ci być strasznie niewygodnie, siostrzyczko.”\n\n“…”\n\n“Nawet się nie da zeskrobać… Już wpłynęło w szczeliny i zaschło. Chyba trzeba będzie wymienić.”\n\n“Hej, wy tam. Macie chwilę?”\n\n“Moglibyście przynieść z magazynu w głębi kolano dla mojej siostry? Poszłabym sama, ale… farbowanie jest w toku, nie mogę spuścić go z oka.”
933. [Wydarzenie [971119] — opcja 1 — opcja wyboru] 갔다 오겠다고 한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#0].message
   limit: do 120 znaków
   EN: Offer to go get it.
   PL: Zaoferować, że pójdziemy.
934. [Wydarzenie [971119] — opcja 1 — podpowiedź efektu] 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy Advantage check. Pass to gain a Charge E.G.O Gift (failing begins a combat Encounter)
   PL: Test z ułatwieniem (Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek) (porażka: walka)
935. [Wydarzenie [971119] — opcja 2 — opcja wyboru] 우리도 바쁘다고 한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#1].message
   limit: do 120 znaków
   EN: Tell her we're busy too.
   PL: Powiedzieć, że też jesteśmy zajęci.
936. [Wydarzenie [971119] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#1].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [Wydarzenie [971119] — opcja 2 — wariant 1 — rezultat wyboru] "…하긴 여기서 남을 도와줄 만큼 여유로운 고객이 어디 있겠어."\n\n"퍼티 언니, 이 작업만 끝나면 같이 가서 바꿔오자."\n\n"……."\n\n삐걱이는 소리를 뒤로하고 그곳을 떠났다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Yeah. I guess there aren't many customers around here with time to spare to help someone else."\n\n"Putty, Big Sis, let's go replace it together once we're done with this batch."\n\n"......"\n\nWe leave the two behind, the faint creak of Putty's joints echoing in the corridor.
   PL: “…No tak, który klient miałby tu czas pomagać innym.”\n\n“Siostrzyczko Putty, jak tylko skończę tę robotę, pójdziemy razem i wymienimy.”\n\n“…”\n\nZostawiliśmy za sobą skrzypienie i odeszliśmy.

## Wydarzenie interaktywne [971120]: Annette (ActionEvents_Mirror8)
- plik gry: `ActionEvents_Mirror8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

938. [Wydarzenie [971120] — nazwa] 아네트
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].name
   limit: do 40 znaków
   EN: Annette
   PL: Annette
939. [Wydarzenie [971120] — opis] "…어깨선이 조금 짧고, 소매는 한 뼘쯤 처졌구나. 손볼 데가 많아보여. 그래, 무엇을 고치러… 아하, 끊어내러 온 거구나."\n\n수선실 중앙에서 원단을 자르고 있는 수선사가 말을 걸어왔다.\n\n"끊어낼 도구를 빌리려는 거니?"\n\n"흠… 그렇다면 너희 중 한 명의 머리를 열어보게 해주겠어?"
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Shoulder seams hanging a touch too low... hems of the arm a span too short. Much work to be done, this one. So, what would you like to have altere—Aha. You came to <i>snip-snip.</i>"\n\nThe Alterationist looks up from the fabric she is cutting in the middle of the room.\n\n"Need to borrow scissors to cut something away?"\n\n"Hm... Then in return, mind if I split open and dig around in one of your heads a little bit?"
   PL: “…Linia ramion trochę za krótka, a rękawy opadają o dobrą piędź. Dużo do poprawy. Dobrze, co przyszliście przerobić… Aha, przyszliście coś odciąć.”\n\nKrawcowa, która w środku pracowni przeróbek kroiła materiał, zagadnęła nas.\n\n“Chcecie pożyczyć narzędzie do odcinania?”\n\n“Hm… W takim razie pozwolicie mi otworzyć głowę jednemu z was?”
940. [Wydarzenie [971120] — opcja 1 — opcja wyboru] 수락한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#0].message
   limit: do 120 znaków
   EN: Accept.
   PL: Zgodzić się.
941. [Wydarzenie [971120] — opcja 1 — podpowiedź efektu] 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#0].messageDesc
   limit: do 120 znaków
   EN: Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)
942. [Wydarzenie [971120] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#1].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odmówić.
943. [Wydarzenie [971120] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#1].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Wydarzenie [971120] — opcja 2 — wariant 1 — rezultat wyboru] "아쉽네. 그렇다면 내어주긴 어려워."\n\n수선사는 이내 다시 원단 수선에 몰두한다.\n말을 걸어도 대답해주지 않을 것 같다.
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Too bad. Then I can't give them to you."\n\nThe Alterationist immediately turns back to her work. It does not look like she's going to answer us again.
   PL: “Szkoda. W takim razie trudno mi będzie je oddać.”\n\nKrawcowa znów pogrąża się w przerabianiu materiału.\nChyba nawet nie odpowie, gdy ją zagadniemy.

## Wydarzenie interaktywne [855601]: Sign of Roses (ActionEvents_Refraction2)
- plik gry: `ActionEvents_Refraction2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

945. [Wydarzenie [855601] — nazwa] 장미 표지판
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].name
   limit: do 40 znaków
   EN: Sign of Roses
   PL: Różany Drogowskaz
946. [Wydarzenie [855601] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].subDesc
   limit: do 120 znaków
   EN: UNUSED TEXT
   PL: Nieużywany tekst
947. [Wydarzenie [855601] — opis] "네가 바라는 건 무엇이니?"\n\n정신을 차리고 보면, 그 표지판은 수감자들에게 말을 걸고 있어.\n\n"너의 바람이 선명해야만 꽃이 피어날 수 있단다."\n\n"죄가 짙을 수록 꽃잎 또한 선명하게 물이 들지."\n\n"알겠니? 죄라는 걸 알면서도 바라고 또 바래야 장미를 틔울 수 있단다. 알록달록한, 장미를."\n\n"장미를 틔워야 할 거야. 정원을 나가고 싶잖니?"\n\n"우리가, 내가 도와줄게."\n\n"우리는 정원에 꽃이 가득하길 바랄 뿐이야."\n\n"자, 어떻게 하고 싶니?"
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "What do you wish for?"\n\nThe Sign asks the sinners.\n\n"A rose can bloom only when you clearly wish for something."\n\n"The heavier your sins, the deeper the color of petals will be.\n\n"See? Wish, wish for it. Knowing that it is a sin. Only then can you bloom such colorful roses."\n\n"You have to bloom the roses. You want to escape this garden, don't you?"\n\n"Let us... let me help you."\n\n"Our only wish is that our garden will bloom full of flowers."\n\n"Now, what will you do?"
   PL: “Czego pragniesz?”\n\nGdy się ocknąć, okazuje się, że ten drogowskaz przemawia do Grzeszników.\n\n“Kwiat zakwitnie tylko wtedy, gdy twoje pragnienie jest wyraziste.”\n\n“Im cięższy grzech, tym żywszą barwą nasiąkają płatki.”\n\n“Rozumiesz? Trzeba pragnąć i pragnąć, wiedząc, że to grzech, a wtedy rozkwitnie róża. Róża we wszystkich kolorach.”\n\n“Musisz sprawić, by róże rozkwitły. Przecież chcesz wyjść z ogrodu, prawda?”\n\n“My… ja ci pomogę.”\n\n“Pragniemy tylko, by ogród był pełen kwiatów.”\n\n“No więc, co zrobisz?”
948. [Wydarzenie [855601] — opcja 1 — opcja wyboru] 제안을 거부한다.
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].options[#0].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odrzucić propozycję.
949. [Wydarzenie [855601] — opcja 1 — wariant 1 — rezultat wyboru] "멍청하구나."\n\n"바라는 게 없다는 거니? 그런건 위선이야."\n\n"네 씨앗들은… 그렇게 선명한데, 꽃으로 만들지 않는다는 건 합리적이지 않아."\n\n"뭐… 어쩔 수 없지."\n\n"바라는 것이 없다면, 영원히 머물 뿐이야."\n\n"인정하지 않고선 아무 것도 할 수 없는 걸 깨달을 때 까지."\n\n"우리랑, 나랑 함께하자."
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].options[#0].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Foolish."\n\n"Everyone has wishes. To deny them is to deny yourself."\n\n"I can see how… vivid your seeds are. To not allow them to bloom isn't fair."\n\n"Well… That's too bad."\n\n"If you have no wishes, then remain here forevermore."\n\n"Until you realize that there is no moving on without acceptance."\n\n"Be with us. With me."
   PL: “Głuptas z ciebie.”\n\n“Niczego nie pragniesz? To obłuda.”\n\n“Twoje nasiona są… tak wyraziste, a ty nie chcesz zrobić z nich kwiatów? To nierozsądne.”\n\n“No cóż… trudno.”\n\n“Kto niczego nie pragnie, zostaje tu na zawsze.”\n\n“Dopóki nie zrozumie, że bez przyznania się do tego nic nie zdziała.”\n\n“Zostań z nami. Ze mną.”
950. [Wydarzenie [855601] — opcja 2 — opcja wyboru] 제안을 받아들인다.
   źródło: ActionEvents_Refraction2.json :: dataList[id=855601].options[#1].message
   limit: do 120 znaków
   EN: Accept.
   PL: Przyjąć propozycję.

## Wydarzenie interaktywne [858501]: 858501 (ActionEvents_Refraction3)
- plik gry: `ActionEvents_Refraction3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

951. [Wydarzenie [858501] — opis] 무언가를 물어보듯 강렬한 시선만이 느껴진다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].desc
   limit: do 120 znaków
   EN: You feel its inquisitive, intense gaze.
   PL: Czuję tylko przenikliwe spojrzenie, jakby o coś pytało.
952. [Wydarzenie [858501] — opcja 1 — opcja wyboru] 그 시선은 날카로워 모든 것을 잘라낸다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#0].message
   limit: do 120 znaków
   EN: The keen gaze cleaves all.
   PL: To spojrzenie jest ostre i tnie wszystko.
953. [Wydarzenie [858501] — opcja 1 — wariant 1 — rezultat wyboru] 날카로운 시선은 자신 또한 잘라낸다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#0].result[#0]
   limit: do 120 znaków
   EN: The keen gaze cleaves itself also.
   PL: Ostre spojrzenie tnie także samo siebie.
954. [Wydarzenie [858501] — opcja 2 — opcja wyboru] 그 시선은 날카로워 모든 것을 꿰뚫는다
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#1].message
   limit: do 120 znaków
   EN: The keen gaze pierces all.
   PL: To spojrzenie jest ostre i przeszywa wszystko
955. [Wydarzenie [858501] — opcja 2 — wariant 1 — rezultat wyboru] 꿰뚫는 시선은 자신 또한 꿰뚫는다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#1].result[#0]
   limit: do 120 znaków
   EN: The piercing gaze pierces itself also.
   PL: Przeszywające spojrzenie przeszywa także samo siebie.
956. [Wydarzenie [858501] — opcja 3 — opcja wyboru] 그 시선은 날카로워 모든 것을 짓누른다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#2].message
   limit: do 120 znaków
   EN: The keen gaze crushes all.
   PL: To spojrzenie jest ostre i miażdży wszystko.
957. [Wydarzenie [858501] — opcja 3 — wariant 1 — rezultat wyboru] 짓누르던 시선은 자신 또한 짓누른다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858501].options[#2].result[#0]
   limit: do 120 znaków
   EN: The crushing gaze crushes itself also.
   PL: Miażdżące spojrzenie miażdży także samo siebie.

## Wydarzenie interaktywne [858502]: 858502 (ActionEvents_Refraction3)
- plik gry: `ActionEvents_Refraction3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

958. [Wydarzenie [858502] — opis] 강렬한 시선은 어느덧 다른 감각이 느껴지는 시선이 되었다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].desc
   limit: do 120 znaków
   EN: The intense gaze had transformed into a gaze of different sensations.
   PL: Przenikliwe spojrzenie niepostrzeżenie zmieniło się w spojrzenie budzące inne odczucie.
959. [Wydarzenie [858502] — opcja 1 — opcja wyboru] 그 감각은 모든 것을 불태우는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#0].message
   limit: do 120 znaków
   EN: The sensation of a gaze that burns all.
   PL: To było odczucie spojrzenia, które spala wszystko.
960. [Wydarzenie [858502] — opcja 2 — opcja wyboru] 그 감각은 모든 것을 상처내는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#1].message
   limit: do 120 znaków
   EN: The sensation of a gaze that wounds all.
   PL: To było odczucie spojrzenia, które rani wszystko.
961. [Wydarzenie [858502] — opcja 3 — opcja wyboru] 그 감각은 모든 것을 지켜보는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#2].message
   limit: do 120 znaków
   EN: The sensation of a gaze that beholds all.
   PL: To było odczucie spojrzenia, które wszystko obserwuje.
962. [Wydarzenie [858502] — opcja 4 — opcja wyboru] 그 감각은 모든 것을 탐식하는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#3].message
   limit: do 120 znaków
   EN: The sensation of a gaze that devours all.
   PL: To było odczucie spojrzenia, które pożera wszystko.
963. [Wydarzenie [858502] — opcja 5 — opcja wyboru] 그 감각은 모든 것을 침체하는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#4].message
   limit: do 120 znaków
   EN: The sensation of a gaze that beglooms all.
   PL: To było odczucie spojrzenia, które wszystko pogrąża w marazmie.
964. [Wydarzenie [858502] — opcja 6 — opcja wyboru] 그 감각은 모든 것을 멸시하는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#5].message
   limit: do 120 znaków
   EN: The sensation of a gaze that is filled with scorn for all things.
   PL: To było odczucie spojrzenia, które wszystkim gardzi.
965. [Wydarzenie [858502] — opcja 7 — opcja wyboru] 그 감각은 모든 것을 질투하는 시선이였다.
   źródło: ActionEvents_Refraction3.json :: dataList[id=858502].options[#6].message
   limit: do 120 znaków
   EN: The sensation of a gaze that is filled with envy for all things.
   PL: To było odczucie spojrzenia, które wszystkiego zazdrości.

## Wydarzenie interaktywne [862901]: 862901 (ActionEvents_Refraction4)
- plik gry: `ActionEvents_Refraction4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

966. [Wydarzenie [862901] — opis] 붉은빛이 드리운 텅 빈 연회장.\n\n그 중앙에서 홀로 왕좌에 묶인 왕이 천천히 팔을 들어올리자,\n\n흐릿한 선율이 차가운 안개처럼 발목을 적신다.\n\n마치 우리를 초대하는 듯, 정중한 태도로 고독한 왕은 멀지 않은 단상을 가리킨다.\n\n그곳에는 각기 다른 표정의 가면들이 놓여있다.\n\n어느 것은 더 없이 기뻐하고, 어느 것은 더 없이 슬퍼하며, 어느 것은 더 없이 분노한다.\n\n우리는 어떤 얼굴로 왕을 마주해야할까.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An empty banquet hall, wreathed in ambient crimson light.\n\nThe solitary king, bound to his throne, raises his arm in an unhurried motion.\n\nYour feet grow drenched in the cold mist of a vague tune.\n\nThe lone king gently points to a platform near you with an inviting cadence.\n\nOn it are masks, each depicting different spectrum of emotions.\n\nThere is a mask of joy. A mask of sorrow. A mask of wrath.\n\nWhat face shall be worn in this audience with the king?
   PL: Pusta sala bankietowa skąpana w czerwonym świetle.\n\nGdy pośrodku samotny król, przywiązany do tronu, powoli unosi rękę,\n\nmętna melodia niczym zimna mgła oblewa nam kostki.\n\nJakby nas zapraszał, samotny król uprzejmym gestem wskazuje pobliskie podwyższenie.\n\nLeżą na nim maski o różnych wyrazach.\n\nJedna promienieje bezgraniczną radością, inna tonie w bezgranicznym smutku, jeszcze inna płonie bezgranicznym gniewem.\n\nZ jaką twarzą mamy stanąć przed królem?
967. [Wydarzenie [862901] — opcja 1 — opcja wyboru] 환희하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#0].message
   limit: do 120 znaków
   EN: Wear the mask of joy.
   PL: Założyć maskę radości.
968. [Wydarzenie [862901] — opcja 1 — podpowiedź efektu] 선택 시 이번 전투동안 속도 최대값 증가, 모든 아군 정신력 회복, 성대한 환대를 얻음.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#0].messageDesc
   limit: do 130 znaków
   EN: Select to gain increased Max Speed, SP heal for all allies, and Grand Welcome for this Encounter.
   PL: Po wyborze: w tej walce wyższa maks. Szybkość; sojusznicy odzyskują Poczytalność; otrzymujesz Wystawne powitanie.
969. [Wydarzenie [862901] — opcja 1 — wariant 1 — rezultat wyboru] 환희하는 가면을 얼굴에 가져대었다.\n\n무엇이라도 해낼 수 있을 것 같은 자신감이 온몸을 휘감는다.\n\n수감자들은 자신감 넘치는 걸음걸이로 당당하게 연회장으로 들어선다.\n\n안식처가 되지 못한 왕좌.\n\n이 전투가 영원히 홀로 있을 왕에게 순간이나마 환희를 안겨주길 바라며\n\n한없이 기쁜 얼굴로, 수감자들이 성대한 연회의 막을 올린다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#0].result[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You place the mask of joy over your face.\n\nConfidence fills you, and nothing seems out of the realm of possibilities.\n\nThe Sinners march into the banquet hall, their feet unbound by uncertainty.\n\nTo the throne that could never be a respite.\n\nLet this battle bring a fleeting moment of joy for the lone-king who shall reign eternal, reign unaccompanied.\n\nThus, the Sinners, wearing expressions of boundless joy, open the prelude to this grand banquet.
   PL: Przyłożyliśmy do twarzy maskę radości.\n\nCałe ciało ogarnia pewność, że wszystko jest w naszym zasięgu.\n\nGrzesznicy pewnym krokiem dumnie wkraczają do sali bankietowej.\n\nTron, który nie stał się przystanią.\n\nW nadziei, że ta walka choć na chwilę da radość królowi, który na wieki pozostanie sam,\n\nz twarzami pełnymi bezgranicznej radości Grzesznicy podnoszą kurtynę wystawnej uczty.
970. [Wydarzenie [862901] — opcja 2 — opcja wyboru] 슬퍼하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#1].message
   limit: do 120 znaków
   EN: Wear the mask of sorrow.
   PL: Założyć maskę smutku.
971. [Wydarzenie [862901] — opcja 2 — podpowiedź efektu] 선택 시 이번 전투동안 합 위력 증가, 모든 아군 정신력 회복, 성대한 환대를 얻음.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain Clash Power, SP heal for all allies, and Grand Welcome for this Encounter.
   PL: Po wyborze: w tej walce wyższa siła starcia; sojusznicy odzyskują Poczytalność; otrzymujesz Wystawne powitanie.
972. [Wydarzenie [862901] — opcja 2 — wariant 1 — rezultat wyboru] 슬퍼하는 가면을 얼굴에 가져대었다.\n\n사방을 옥죄던 압박감이 점차 잦아든다.\n\n수감자들은 차분한 걸음걸이로 고요하게 연회장으로 들어선다.\n\n안식처가 되지 못한 왕좌.\n\n이 전투가 영원히 홀로 있을 왕에게 순간이나마 위안을 안겨주길 바라며\n\n그저 슬픈 얼굴로, 수감자들이 성대한 연회의 막을 올린다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#1].result[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You place the mask of sorrow over your face.\n\nThe omnipresent pressure slowly evaporates.\n\nThe Sinners walk gently into the banquet hall, wreathed in silence.\n\nTo the throne that could never be a respite.\n\nLet this battle bring a fleeting moment of solace for the lone-king who shall reign eternal, reign unaccompanied.\n\nThus, the Sinners, wearing expressions of solemn sorrow, open the prelude to this grand banquet.
   PL: Przyłożyliśmy do twarzy maskę smutku.\n\nDławiący zewsząd ucisk powoli słabnie.\n\nGrzesznicy spokojnym krokiem, w ciszy wkraczają do sali bankietowej.\n\nTron, który nie stał się przystanią.\n\nW nadziei, że ta walka choć na chwilę przyniesie ukojenie królowi, który na wieki pozostanie sam,\n\nz twarzami pełnymi smutku Grzesznicy podnoszą kurtynę wystawnej uczty.
973. [Wydarzenie [862901] — opcja 3 — opcja wyboru] 격분하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#2].message
   limit: do 120 znaków
   EN: Wear the mask of wrath.
   PL: Założyć maskę wściekłości.
974. [Wydarzenie [862901] — opcja 3 — podpowiedź efektu] 선택 시 이번 전투동안 피해량 증가, 모든 아군 정신력 회복, 성대한 환대를 얻음.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#2].messageDesc
   limit: do 130 znaków
   EN: Select to deal more damage, gain SP heal for all allies and Grand Welcome for this Encounter.
   PL: Po wyborze: w tej walce większe obrażenia; sojusznicy odzyskują Poczytalność; otrzymujesz Wystawne powitanie.
975. [Wydarzenie [862901] — opcja 3 — wariant 1 — rezultat wyboru] 격분하는 가면을 얼굴에 가져대었다.\n\n한결 가벼워진 몸과, 여느 때보다 힘이 들어가는 손.\n\n왕좌의 앞, 그곳으로 수감자들은 단숨에 달려간다.\n\n안식처가 되지 못한 왕좌.\n\n이 전투가 영원히 홀로 있을 왕에게 순간이나마 열락을 안겨주길 바라며\n\n투지로 가득찬 얼굴로, 수감자들이 성대한 연회의 막을 올린다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862901].options[#2].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You place the mask of wrath over your face.\n\nYour body feels lighter, yet your fists curl with great might.\n\nThe Sinners sprint passionately toward the throne.\n\nTo the throne that could never be a respite.\n\nLet this battle spark the flames of battle-joy for the lone king who shall reign eternal, reign unaccompanied.\n\nThus, the Sinners, wearing expressions of battle, open the prelude to this grand banquet.
   PL: Przyłożyliśmy do twarzy maskę wściekłości.\n\nCiało staje się lżejsze, a dłonie zaciskają się mocniej niż kiedykolwiek.\n\nGrzesznicy jednym susem dopadają do stóp tronu.\n\nTron, który nie stał się przystanią.\n\nW nadziei, że ta walka choć na chwilę da upojenie królowi, który na wieki pozostanie sam,\n\nz twarzami pełnymi zapału Grzesznicy podnoszą kurtynę wystawnej uczty.

## Wydarzenie interaktywne [862902]: 862902 (ActionEvents_Refraction4)
- plik gry: `ActionEvents_Refraction4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

976. [Wydarzenie [862902] — opis] 연회의 분위기가 무르익어갈 때.\n\n묶인 왕의 손짓에 잠시 전투가 멈춘다. \n\n이 정도 여유라면, 깨지거나 손상된 가면을 내려두고, 새로운 가면을 쓰고 올 수 있을 것 같다.\n\n이번에는 어떤 얼굴로 왕을 마주해야할까.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Passion grows hotter as the banquet slowly reaches a crescendo.\n\nThe King in Binds motions for the battle to pause.\n\nThis gives us enough time to leave our broken masks and don new ones for ourselves.\n\nWhat new face shall we wear in audience of the king?
   PL: Uczta nabiera rumieńców.\n\nNa skinienie spętanego króla walka na chwilę ustaje.\n\nTyle czasu wystarczy, żeby odłożyć pęknięte lub zniszczone maski i założyć nowe.\n\nZ jaką twarzą stanąć przed królem tym razem?
977. [Wydarzenie [862902] — opcja 1 — opcja wyboru] 환희하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#0].message
   (powtórzenie elementu 967 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Wydarzenie [862902] — opcja 1 — podpowiedź efektu] 선택 시 모든 아군 정신력 회복.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to heal SP for all allies.
   PL: Po wyborze wszyscy sojusznicy odzyskują Poczytalność.
979. [Wydarzenie [862902] — opcja 1 — wariant 1 — rezultat wyboru] 환희하는 가면을 얼굴에 가져대었다.\n\n머릿속이 청량하리만큼 맑아진다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wear the mask of joy over your face.\n\nYour thoughts become refreshingly clear.
   PL: Przyłożyliśmy do twarzy maskę radości.\n\nW głowie robi się orzeźwiająco jasno.
980. [Wydarzenie [862902] — opcja 2 — opcja wyboru] 슬퍼하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#1].message
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Wydarzenie [862902] — opcja 2 — podpowiedź efektu] 선택 시 E.G.O 자원을 얻음.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain E.G.O resources.
   PL: Po wyborze otrzymujesz zasoby E.G.O.
982. [Wydarzenie [862902] — opcja 2 — wariant 1 — rezultat wyboru] 슬퍼하는 가면을 얼굴에 가져대었다.\n\n충만한 힘과 의지가 수감자들의 감정 속으로 스며든다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wear the mask of sorrow over your face.\n\nThe Sinners' hearts absorb its strength and determination like sponges.
   PL: Przyłożyliśmy do twarzy maskę smutku.\n\nPełnia sił i woli przenika w uczucia Grzeszników.
983. [Wydarzenie [862902] — opcja 3 — opcja wyboru] 격분하는 가면을 쓴다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#2].message
   (powtórzenie elementu 973 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Wydarzenie [862902] — opcja 3 — podpowiedź efektu] 선택 시 이번 전투동안 피해량 증가를 얻음.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain Damage UP for this Encounter.
   PL: Po wyborze: w tej walce zadajesz większe obrażenia.
985. [Wydarzenie [862902] — opcja 3 — wariant 1 — rezultat wyboru] 격분하는 가면을 얼굴에 가져대었다.\n\n수감자들이 고양감에 저마다 무기를 움켜쥐기 시작한다.
   źródło: ActionEvents_Refraction4.json :: dataList[id=862902].options[#2].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wear the mask of wrath over your face.\n\nPassion compels the Sinners' hands to fiercely grasp their weapons.
   PL: Przyłożyliśmy do twarzy maskę wściekłości.\n\nUniesieni Grzesznicy jeden po drugim chwytają za broń.

## Wydarzenie interaktywne [863201]: 863201 (ActionEvents_Refraction5)
- plik gry: `ActionEvents_Refraction5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

986. [Wydarzenie [863201] — opis] 거대한 해골이 천천히 고개를 들자, 삐걱이는 소리와 함께 기괴한 웃음이 공간을 메운다.\n\n가라앉은 공기 속에서 터질 듯한 기운이 일렁이며, 해골이 강력한 공격을 준비하고 있다.\n\n하지만 그 반동 때문일까?\n\n몸통에 금이 가더니 빈틈을 내어주며 흔들린다.\n\n이대로 기다리는 것보다, 빈틈을 노려 갈라진 몸통을 공격하는 편이 좋아 보인다.\n\n어떻게 할까?
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The great skull rears its head with a loud creaking noise; an eerie cackle echoes.\n\nUnderneath the calmed air vibrates an explosive energy; the skull is preparing to launch a powerful attack.\n\nYet it must have overstrained itself;\n\nthe body cracks and wavers, giving us an opening.\n\nIt might be better to attack the opening on its body instead of waiting for it to attack us.\n\nWhat should we do?
   PL: Gdy olbrzymia czaszka powoli unosi głowę, przestrzeń wypełnia skrzypienie i upiorny śmiech.\n\nW zastygłym powietrzu kłębi się energia gotowa eksplodować: czaszka szykuje potężny atak.\n\nAle może przez to przeciążenie…\n\nkorpus pęka i chwieje się, odsłaniając lukę.\n\nZamiast tak czekać, chyba lepiej uderzyć w pękający korpus, póki jest odsłonięty.\n\nCo robimy?
987. [Wydarzenie [863201] — opcja 1 — opcja wyboru] 몸통을 노린다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#0].message
   limit: do 120 znaków
   EN: Attack the body.
   PL: Celować w korpus.
988. [Wydarzenie [863201] — opcja 1 — podpowiedź efektu] 선택 시, 환상체의 내성이 감소하는 대신 크리티컬 피해량이 상승
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select this to weaken the Abnormality's Resistances but raise its Critical Damage
   PL: Po wyborze odporności Anomalii spadają, ale rosną obrażenia krytyczne
989. [Wydarzenie [863201] — opcja 1 — wariant 1 — rezultat wyboru] 전열에 있던 수감자들이 빈틈을 파고들어 재빠르게 일격을 날렸다.\n\n금이 간 몸통에 더 큰 균열이 일어났다.\n\n그 순간, 뼈 사이로 검은 인영과 눈이 마주친 듯한 기분이 들었다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The frontline Sinners quickly dashed into the opening and struck the Abnormality's body.\n\nThe crack on its torso grows even wider, opening into a crevice.\n\nThat moment, I felt a pair of eyes peering at me from the utter darkness past the bones.
   PL: Grzesznicy z pierwszej linii wdarli się w lukę i błyskawicznie zadali cios.\n\nNa pękniętym korpusie pojawiła się jeszcze większa rysa.\n\nW tej chwili miałem wrażenie, że spomiędzy kości spojrzał mi w oczy czarny kształt.
990. [Wydarzenie [863201] — opcja 2 — opcja wyboru] 상황을 지켜본다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#1].message
   limit: do 120 znaków
   EN: Wait and see.
   PL: Obserwować sytuację.
991. [Wydarzenie [863201] — opcja 2 — podpowiedź efektu] 선택 시, 아군이 보호 효과를 얻음
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select this to apply Protection to allies
   PL: Po wyborze sojusznicy otrzymują Ochronę
992. [Wydarzenie [863201] — opcja 2 — wariant 1 — rezultat wyboru] 공격을 명령하기 직전, 쉼 없이 뿜어져 나오는 숨결 사이로 검은 인영과 눈이 마주쳤다.\n\n진정 위협적인 것은 겉을 둘러 싼 해골이 아니라, 저 그림자와 같은 인영이 아닐까.\n\n찰나에 스친 직감에 성급히 움직이지 않고, 방어적으로 상황을 지켜보기로 했다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863201].options[#1].result[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Immediately before attacking, I noticed through the endless stream of exhalation the eyes of the figure in shadows.\n\nPerhaps the true threat isn't the protective skeleton, but the figure.\n\nA certain momentary intuition stays my hand. We shouldn't be rash about this; let's maintain our defenses and see how this plays out.
   PL: Tuż przed wydaniem rozkazu do ataku, przez nieustannie buchający oddech, spojrzałem w oczy czarnemu kształtowi.\n\nMoże prawdziwym zagrożeniem nie jest okrywająca go czaszka, tylko ten cienisty kształt?\n\nZaufałem przebłyskowi przeczucia i zamiast działać pochopnie, postanowiłem ostrożnie obserwować sytuację.

## Wydarzenie interaktywne [863301]: 863301 (ActionEvents_Refraction5)
- plik gry: `ActionEvents_Refraction5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

993. [Wydarzenie [863301] — wstęp] 뭔가 넣어봄
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].prevDesc
   limit: do 120 znaków
   EN: 뭔가 넣어봄
   PL: Coś wstawione na próbę
994. [Wydarzenie [863301] — opis] 장미는 흐르는 피를 양껏 마시며 그 붉은색을 뽐내고 있다.\n\n그러나 그 많은 피를 마시고도 만족하지 못한 걸까?\n\n번들거리는 눈을 꽃잎 사이에서 빛내며 수감자들을 바라본다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The rose guzzles up the flood of blood, glistening in crimson.\n\nBut even this inundation of blood wasn't enough.\n\nIts glossy eyes glowers at the Sinner from between the petals.
   PL: Róża pije do syta płynącą krew i pyszni się swoją czerwienią.\n\nAle czy, choć wypiła tyle krwi, wciąż jej mało?\n\nSpomiędzy płatków błyszczą lśniące oczy, wpatrzone w Grzeszników.
995. [Wydarzenie [863301] — opcja 1 — opcja wyboru] 무시한다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#0].message
   (powtórzenie elementu 760 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
996. [Wydarzenie [863301] — opcja 1 — podpowiedź efektu] 선택 시, 환상체의 공격력이 상승, 방어력이 감소
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select this to raise the Abnormality's offenses while reducing its defenses
   PL: Po wyborze atak Anomalii rośnie, a obrona spada
997. [Wydarzenie [863301] — opcja 1 — wariant 1 — rezultat wyboru] 피를 주지 않기로 했다.\n\n자신이 원하는 것을 얻지 못해서 일까.\n\n장미는 흉포한 기세로 가시를 세우고 수감자들에게 다가온다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#0].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We agreed to not feed it blood.\n\nDissatisfaction begets frustration, it seems.\n\nThe rose raises its sharp thorns and charges the Sinners.
   PL: Postanowiliśmy nie dawać jej krwi.\n\nMoże dlatego, że nie dostała tego, czego chciała…\n\nróża zjeża groźnie kolce i sunie w stronę Grzeszników.
998. [Wydarzenie [863301] — opcja 2 — opcja wyboru] 모든 수감자가 약간의 피를 준다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#1].message
   limit: do 120 znaków
   EN: Every Sinner feeds it a little bit of blood.
   PL: Każdy Grzesznik oddaje trochę krwi.
999. [Wydarzenie [863301] — opcja 2 — podpowiedź efektu] 선택 시, 아군 체력을 소모하여 환상체의 공격력이 감소, 방어력이 상승
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#1].messageDesc
   limit: do 140 znaków
   EN: Select this to consume HP from allies to reduce the Abnormality's offenses while raising its defenses
   PL: Po wyborze, kosztem HP sojuszników, atak Anomalii spada, a obrona rośnie
1000. [Wydarzenie [863301] — opcja 2 — wariant 1 — rezultat wyboru] 수감자들의 피를 나눠주자 장미는 만족한 듯 보인다.\n\n장미는 번들거리던 눈빛을 거두고, 꽃잎을 움츠러뜨린다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#1].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The rose appears somewhat satisfied after having drunk the Sinners' blood.\n\nThe rose withdraws its glistening glares, and its petals shrink away.
   PL: Gdy Grzesznicy podzielili się z nią krwią, róża wydaje się zadowolona.\n\nGasi lśniący blask oczu i stula płatki.
1001. [Wydarzenie [863301] — opcja 3 — opcja wyboru] 모든 수감자가 적당히 피를 준다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#2].message
   limit: do 120 znaków
   EN: Every Sinner feeds it a moderate amount of blood.
   PL: Każdy Grzesznik oddaje umiarkowaną ilość krwi.
1002. [Wydarzenie [863301] — opcja 3 — podpowiedź efektu] 선택 시, 아군 체력을 소모하여 환상체의 공격력이 감소, 방어력이 상승
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#2].messageDesc
   (powtórzenie elementu 999 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Wydarzenie [863301] — opcja 3 — wariant 1 — rezultat wyboru] 수감자들의 피를 나눠주자 장미는 만족한 듯 보인다.\n\n장미는 번들거리던 눈빛을 거두고, 꽃잎을 움츠러뜨린다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#2].result[#0]
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [Wydarzenie [863301] — opcja 4 — opcja wyboru] 주변의 피를 치우게 한다
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#3].message
   limit: do 120 znaków
   EN: Make the Sinners clean up the blood.
   PL: Kazać posprzątać krew dookoła
1005. [Wydarzenie [863301] — opcja 4 — podpowiedź efektu] 선택 시, 혈찬을 일부 제거하고 환상체의 공격력이 상승, 방어력이 감소
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#3].messageDesc
   limit: do 140 znaków
   EN: Select this to partially eliminate Bloodfeast, raise the Abnormality's offenses, and reduce its defenses
   PL: Po wyborze część krwawej uczty znika, atak Anomalii rośnie, a obrona spada
1006. [Wydarzenie [863301] — opcja 4 — wariant 1 — rezultat wyboru] 수감자들을 시켜 주변의 피를 말끔히 청소했다.\n\n마실 수 있는 피가 더욱 줄어서일까.\n\n장미는 기괴하게 꽃잎을 떨며 가시를 세운다.
   źródło: ActionEvents_Refraction5.json :: dataList[id=863301].options[#3].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sinners busily ran about, cleaning as much blood as they can from the premises.\n\nFacing an even greater dearth of blood...\n\n... its petals begin to shudder uncannily as the thorns rise threateningly.
   PL: Kazałem Grzesznikom dokładnie posprzątać krew dookoła.\n\nMoże dlatego, że krwi do picia jest jeszcze mniej…\n\nróża dziwacznie drży płatkami i jeży kolce.

## Wydarzenie interaktywne [955601]: 955601 (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1007. [Wydarzenie [955601] — opis] 노란빛을 띤 무언가가 우리 앞을 다급히 가로막는다.\n\n"잠시 걸음을 멈춰주지 않을래요?"\n\n"사실… 이 앞에는 투정 많은 아이가 친구들과 함께 놀고 있어요."\n\n"그 아이가 원하는 만큼 놀아주는 건 굉장히 힘들다 보니, 도움을 주기 위해 기다리고 있었답니다."\n\n"어떤 도움을 원하나요?"<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <size=0%>, \n
   EN: Something glowing yellow hurriedly steps in front of us, blocking our path.\n\n"Would you mind stopping for a moment, please?"\n\n"You see... there's a rather fussy child playing with her friends up ahead."\n\n"Keeping the child entertained for as long as she wants is a tall order, so I've been waiting here to lend a helping hand."\n\n"Tell me, which assistance would you like?"<size=0%>
   PL: Coś jarzącego się żółtym blaskiem w pośpiechu zagradza nam drogę.\n\n“Może zatrzymacie się na chwilę?”\n\n“Bo widzicie… dalej bawi się z przyjaciółmi pewne kapryśne dziecko.”\n\n“Bawić się z nim tyle, ile zechce, to ogromny trud, więc czekałam tu, żeby pomóc.”\n\n“Jakiej pomocy chcecie?”<size=0%>
1008. [Wydarzenie [955601] — opcja 1 — opcja wyboru] 찰랑이는 수액을 마신다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#0].message
   limit: do 120 znaków
   EN: Drink the rippling sap.
   PL: Napić się falującego soku.
1009. [Wydarzenie [955601] — opcja 1 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 적과 아군이 생존력이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#0].messageDesc
   limit: do 140 znaków
   EN: Select to apply a survivability-enhancing effect on all allied and enemy units throughout this Section
   PL: Po wyborze: na tym odcinku wszyscy wrogowie i sojusznicy zyskują efekt zwiększający przeżywalność
1010. [Wydarzenie [955601] — opcja 1 — wariant 1 — rezultat wyboru] 찰랑이는 수액을 마시자, 수감자들의 컨디션이 눈에 띄게 좋아졌다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: Once they drank the rippling sap, the Sinners seemed to feel noticeably better.<size=0%>
   PL: Gdy napili się falującego soku, Grzesznicy wyraźnie poczuli się lepiej.<size=0%>
1011. [Wydarzenie [955601] — opcja 2 — opcja wyboru] 노을빛을 띤 나비를 데려간다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#1].message
   limit: do 120 znaków
   EN: Take the sunset-tinted butterfly.
   PL: Zabrać motyla w barwach zachodu.
1012. [Wydarzenie [955601] — opcja 2 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 적과 아군이 피해량이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#1].messageDesc
   limit: do 130 znaków
   EN: Select to apply a damage-enhancing effect on all allied and enemy units throughout this Section
   PL: Po wyborze: na tym odcinku wszyscy wrogowie i sojusznicy zyskują efekt zwiększający obrażenia
1013. [Wydarzenie [955601] — opcja 2 — wariant 1 — rezultat wyboru] 나비들과 함께 앞으로 나아가기로 했다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: We decided to move on together with the butterflies.<size=0%>
   PL: Postanowiliśmy ruszyć naprzód razem z motylami.<size=0%>
1014. [Wydarzenie [955601] — opcja 3 — opcja wyboru] 도움을 받지 않는다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#2].message
   limit: do 120 znaków
   EN: Refuse the help.
   PL: Nie przyjmować pomocy.
1015. [Wydarzenie [955601] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#2].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Wydarzenie [955601] — opcja 3 — wariant 1 — rezultat wyboru] 아무 도움도 받지 않고 싸우기로 한다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955601].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: We decided to enter the battle without receiving any help.<size=0%>
   PL: Postanawiamy walczyć bez żadnej pomocy.<size=0%>

## Wydarzenie interaktywne [955101]: 955101 (ActionEvents_Refraction6)
- plik gry: `ActionEvents_Refraction6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1017. [Wydarzenie [955101] — opis] 노란빛을 띤 무언가가 우리를 기다리고 있다.\n\n"오랜만이에요."\n\n"이 앞에는 결말에 닿지 못한 아이가 홀로 기다리고 있어요."\n\n"그 아이에게 끝을 알려주기 위해선, 제 도움이 필요할 것 같아 기다리고 있었답니다."\n\n"어떤 도움을 원하나요?"<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <size=0%>, \n
   EN: Something glowing yellow is waiting for us.\n\n"Hello. It's been quite a while."\n\n"There's a child waiting all alone up ahead, unable to arrive at the story's ending."\n\n"I've been waiting here to lend a helping hand to anyone who would show the child what it means to end."\n\n"Tell me, which assistance would you like?"<size=0%>
   PL: Czeka na nas coś jarzącego się żółtym blaskiem.\n\n“Dawno się nie widzieliśmy.”\n\n“Dalej czeka w samotności dziecko, które nie dotarło do zakończenia.”\n\n“Żeby pokazać mu koniec, przyda się chyba moja pomoc, więc czekałam.”\n\n“Jakiej pomocy chcecie?”<size=0%>
1018. [Wydarzenie [955101] — opcja 1 — opcja wyboru] 얼어버린 수액을 먹는다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#0].message
   limit: do 120 znaków
   EN: Drink the frozen sap.
   PL: Zjeść zamarznięty sok.
1019. [Wydarzenie [955101] — opcja 1 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 적과 아군이 생존력이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#0].messageDesc
   (powtórzenie elementu 1009 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Wydarzenie [955101] — opcja 1 — wariant 1 — rezultat wyboru] 얼어버린 수액을 녹여 먹자, 수감자들의 컨디션이 눈에 띄게 좋아졌다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: The Sinners melted down the frozen sap and drank it. They seemed to feel noticeably better.<size=0%>
   PL: Gdy roztopili zamarznięty sok i go zjedli, Grzesznicy wyraźnie poczuli się lepiej.<size=0%>
1021. [Wydarzenie [955101] — opcja 2 — opcja wyboru] 반짝이는 날개비늘을 받는다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#1].message
   limit: do 120 znaków
   EN: Take the glittering wing scale.
   PL: Przyjąć lśniącą łuskę ze skrzydła.
1022. [Wydarzenie [955101] — opcja 2 — podpowiedź efektu] 선택 시, 이번 구간 동안 모든 적과 아군이 피해량이 강화되는 효과를 얻음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#1].messageDesc
   (powtórzenie elementu 1012 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [Wydarzenie [955101] — opcja 2 — wariant 1 — rezultat wyboru] 반짝이는 날개비늘을 품에 넣고 앞으로 나아가기로 했다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=0%>
   EN: We tucked the glittering wing scale away and continued ahead.<size=0%>
   PL: Postanowiliśmy schować lśniącą łuskę ze skrzydła za pazuchę i ruszyć naprzód.<size=0%>
1024. [Wydarzenie [955101] — opcja 3 — opcja wyboru] 도움을 받지 않는다.
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#2].message
   (powtórzenie elementu 1014 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Wydarzenie [955101] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#2].messageDesc
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Wydarzenie [955101] — opcja 3 — wariant 1 — rezultat wyboru] 아무 도움도 받지 않고 싸우기로 한다.<size=0%>
   źródło: ActionEvents_Refraction6.json :: dataList[id=955101].options[#2].result[#0]
   (powtórzenie elementu 1016 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
