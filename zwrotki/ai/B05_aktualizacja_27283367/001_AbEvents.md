# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `AbEvents` · elementów: 24

1. [AI · behaveDesc] 누가 아이를 도와줄까?
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112601].behaveDesc
   limit: do 120 znaków
   EN: Who will help the child?
   PL: Kto pomoże dziecku?


2. [AI · failureDesc] {0} 수감자가 아이를 설득해 놀이에 끼게 하려 했지만, 아직 낯을 가리는 것 같다.\n\n아이는 손에 든 놀이패를 만지작거리더니... \n\n부끄러운 듯 이내 골목 사이로 뛰어가버렸다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112601].failureDesc[#0]
   limit: do 360 znaków
   EN: {0} tried to nudge the child to make friends, but perhaps it takes more than a little push to overcome the shyness of childhood.\n\nThe child fidgeted, the tile moving desperately between the fingers...\n\n... before disappearing into the maze of alleyways, face red with embarrassment.
   PL: Grzesznik {0} próbował namówić dziecko, żeby dołączyło do zabawy, ale chyba wciąż jest zbyt nieśmiałe.\n\nDziecko pomiętosiło w palcach swój żeton do gry…\n\n…i zawstydzone szybko uciekło w boczną uliczkę.


3. [AI · successDesc] {0} 수감자는 아이를 놀이판 가까이 데려갔다.\n\n낯선 어른과 처음 보는 아이의 등장에 먼저 놀고있던 아이들은 조금 긴장한듯 보였지만,\n\n이내 새로 온 아이는 물론이고, {0} 수감자와도 함께 놀았다.\n\n“내일도 나올 거지? 점심 먹고 여기서 보자!”\n\n“잘가!”\n\n한참 뒤, 놀이가 끝나고 아이들은 각자의 집으로 발길을 돌렸다.\n\n뿌듯한 마음을 갖고 우리도 돌아가려는 찰나, 도움을 받은 아이가 조용히 {0} 수감자의 소매를 붙잡았다.\n\n“...고마워. 이거 내가 제일 아끼는 건데... 너 줄게.”
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112601].successDesc[#0]
   limit: do 760 znaków
   EN: {0} nudged the child closer to the game.\n\nAt first, the playing children seemed somewhat unsettled by the sudden appearance of an unfamiliar child accompanied by a stranger.\n\nFortunately, it wasn't long before the children took a liking to the new child <i>and</i> {0}.\n\n"You're coming to play tomorrow, right? Seeya here after lunch?"\n\n"Byeee!"\n\nAfter playing together for a while, the children one by one left the alley, returning to their homes.\n\nAs we prepared to return ourselves, the child we helped approached us and pulled on {0}'s sleeve.\n\n"... Thanks. I'll give you this... It's my favorite one."
   PL: Grzesznik {0} zaprowadził dziecko bliżej planszy.\n\nDzieci, które bawiły się już wcześniej, wyglądały na nieco spięte, gdy pojawił się obcy dorosły z nieznanym dzieciakiem,\n\nale wkrótce bawiły się razem — i z nowym dzieckiem, i z Grzesznikiem {0}.\n\n“Jutro też przyjdziesz, nie? Widzimy się tu po obiedzie!”\n\n“Pa!”\n\nDługo potem, gdy zabawa się skończyła, dzieci rozeszły się do domów.\n\nGdy z poczuciem dobrze spełnionego obowiązku i my mieliśmy już wracać, dziecko, któremu pomogliśmy, cicho złapało Grzesznika {0} za rękaw.\n\n“…Dzięki. To mój najcenniejszy… Weź go.”


4. [AI · title] H사
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112601].title
   limit: do 40 znaków
   EN: H Corp.
   PL: H Corp.


5. [AI · behaveDesc] 누가 시춘이에게 부채를 전해줄까?
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112701].behaveDesc
   limit: do 120 znaków
   EN: Who will bring the fan to Xichun?
   PL: Kto zaniesie wachlarz Xichun?


6. [AI · failureDesc] 부채를 돌려주러 갔으나, 시춘이는 자리를 비운 탓에 만날 수 없었다.\n\n아마 새로 가주가 되었으니 눈코 뜰 새 없이 바쁘겠지.\n\n결국 직접 만나지 못한 채, 난향오 정원 탁자에 부채를 올려놓고 자리를 떠났다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112701].failureDesc[#0]
   limit: do 370 znaków
   EN: We visited Xichun to return the fan, but she wasn't in.\n\nMakes sense. She <i>did</i> just become the new Hierarch of a Wing—there must be thousands of new responsibilities that comes with the position.\n\nWe placed the fan on the garden desk at Nuanxiangwu and left, as Xichun wasn't available today.
   PL: Poszliśmy oddać wachlarz, ale nie zastaliśmy Xichun.\n\nSkoro dopiero co została głową rodu, pewnie nie ma czasu nawet odetchnąć.\n\nOstatecznie, nie spotkawszy jej, zostawiliśmy wachlarz na stole w ogrodzie Nuanxiangwu i odeszliśmy.


7. [AI · successDesc] “내 건 여기 있는 걸?”\n\n하긴... 날개의 대표가 길바닥에 무기를 흘리고 다닐 일은 없어보인다.\n\n“모양은 완전히 똑같네. 비슷한 모조품인가봐.”\n\n“역시 날개 대표쯤 되면 유행을 선도하나봐~”\n\n“아가씨께서 가주에 오르신 후로, 시장에 붉은 천이 동났다고 하더군요.”\n\n“크흠...시답잖은 소릴.”\n\n시춘의 부채와 함께 펼쳐놓고 비교해보니, 균형, 고리 같은 세세한 부분에서 확실히 차이가 보인다.\n\n“흠... 그래도 겉만 흉내낸 허접한 부채는 아니네. 살도 나름 튼튼한 재질이고 선도 꽤 고급 비단이야.”\n\n“가져가. 꽤 괜찮은 부채니까.”
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112701].successDesc[#0]
   limit: do 1040 znaków
   EN: "Thanks, but mine's right here."\n\nGuess we should've seen this coming... She's the head of a Wing, for crying out loud.\n\n"It does look practically identical to mine, though. Must be a replica?"\n\n"Girl, that's called being a Wing's top dog. Whatever ya wear's automatically gonna be in fashion~"\n\n"I did hear on the vine that ever since my lady's ascension to Hierarchdom, there has been a serious demand for red fabric in marketplaces. To the point where we have a real scarcity on our hands."\n\n"Cough... Who cares about that inane stuff?"\n\nNow that we have the two fans right next to each other, the replica <i>does</i> have a few differences from the original.\n\n"Hmm... At least it's not a cheap copy. The skeleton's made of sturdy material, and the fabric's made from expensive silk."\n\n"Why don't you take it? It's a good fan."
   PL: “Przecież mój jest tutaj.”\n\nNo tak… Przedstawicielka Skrzydła raczej nie gubi broni na ulicy.\n\n“Wygląda dokładnie tak samo. Pewnie to jakaś podróbka.”\n\n“No proszę, jak ktoś jest przedstawicielem Skrzydła, to od razu wyznacza modę~”\n\n“Podobno odkąd panienka została głową rodu, na targu zabrakło czerwonego materiału.”\n\n“Ekhm… Co za bzdury.”\n\nGdy rozłożyliśmy go obok wachlarza Xichun, w szczegółach — wyważeniu czy zawieszce — widać było wyraźne różnice.\n\n“Hm… Ale to nie jest tandeta, która tylko udaje z wierzchu. Żeberka są z całkiem mocnego materiału, a jedwab też niezłej jakości.”\n\n“Weź go. To całkiem dobry wachlarz.”


8. [AI · title] 가시춘
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112701].title
   limit: do 40 znaków
   EN: Jia Xichun
   PL: Jia Xichun


9. [AI · behaveDesc] 누가 선두로 나설까?
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112801].behaveDesc
   limit: do 120 znaków
   EN: Who will take the lead?
   PL: Kto pójdzie na czele?


10. [AI · failureDesc] {0} 수감자를 선두로 우리는 흑수 - 오 무리를 돕기 위해 전투에 뛰어들었다.\n\n그러나, 오들의 눈에는 되려 우리 쪽이 돌파구로 보였는지, 갑작스레 방향을 돌려 달려들었다.\n\n“잠깐! 우리는...!”\n\n황급히 피하려 했으나, 수감자 전원이 말발굽에 치어 버렸고, 정신을 차려보니 선두에 있던 {0} 수감자는 피할 새도 없이 말발굽에 짓이겨졌다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112801].failureDesc[#0]
   limit: do 690 znaków
   EN: With {0} as the leader, we leapt into the fray on the Wu Heishous' side.\n\nBut to the Wu Heishous, our intrusion must've appeared like just the opportunity to breach an escape. The entire herd immediately turned toward us... then broke into a cavalry charge.\n\n"W-wait! We're not—"\n\nWe scrambled to get out of their way, but it was too late. The herd of steeds sprinted over us as all 12 Sinners were trampled violently beneath their hooves, and reduced {0}—who was, unfortunately, leading the charge—to an unrecognizable pile of flesh and blood.
   PL: Z Grzesznikiem {0} na czele rzuciliśmy się do walki, żeby pomóc stadu Heishou z Gałęzi Wu.\n\nAle w oczach koni to właśnie my wyglądaliśmy na drogę ucieczki — nagle zawróciły i ruszyły na nas.\n\n“Chwila! My jesteśmy…!”\n\nPróbowaliśmy w pośpiechu uskoczyć, ale kopyta stratowały wszystkich Grzeszników, a gdy oprzytomniałem, Grzesznik {0}, który szedł na czele, był już zmiażdżony — nie zdążył nawet uskoczyć.


11. [AI · successDesc] {0} 수감자를 앞세워 우리는 흑수 - 오 무리를 돕기 위해 전투에 뛰어들었다.\n\n뱀들을 쫓아내고 돌아와보니, 도움을 청했던 말은 이미 독이 깊이 퍼져 명을 달리하고 말았다.\n\n“...도와줘서 고맙군. 자네들이 아니었다면 모두 이 친구와 명을 함께 했겠지.”\n\n필두로 보이는 자가 죽은 말의 면갑을 벗겨 우리에게 건넸다.\n\n“이걸 가져가게. 이 친구도 그걸 바랄거야.”
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112801].successDesc[#0]
   limit: do 580 znaków
   EN: With {0} as the leader, we leapt into the fray on the Wu Heishous' side.\n\nAfter repelling the snakes, we returned to the steed who asked for our assistance—but the poison had already killed him in our absence.\n\n"... Thank you for your assistance. We would have all been perished here with him had you not come to our aid."\n\nThe Adept removed the mask from the deceased steed and handed it over to us.\n\n"Take this with you. It's what he would've wanted."
   PL: Z Grzesznikiem {0} na czele rzuciliśmy się do walki, żeby pomóc stadu Heishou z Gałęzi Wu.\n\nGdy przegoniliśmy węże i wróciliśmy, koń, który prosił nas o pomoc, już nie żył — trucizna rozeszła się zbyt głęboko.\n\n“…Dziękuję za pomoc. Gdyby nie wy, wszyscy podzielilibyśmy jego los.”\n\nTen, który wyglądał na przodownika, zdjął z martwego konia maskę i podał ją nam.\n\n“Weźcie ją. On też by tego chciał.”


12. [AI · title] 흑수 오
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112801].title
   limit: do 40 znaków
   EN: Heishou Pack - Wu Branch
   PL: Wataha Heishou - Gałąź Wu


13. [AI · behaveDesc] 누가 거절할까?
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112901].behaveDesc
   limit: do 120 znaków
   EN: Who will turn him down?
   PL: Kto odmówi?


14. [AI · failureDesc] {0} 수감자가 환은 도저히 못먹겠다며 거절했다.\n\n“못... 먹겠다라.”\n\n흑수는 우리를 바라보며 사모를 들어올리더니...\n\n사완을 예상치 못한 각도로 뻗어 공격해왔다.\n\n“쥐새끼들이 숨어들었군.”
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112901].failureDesc[#0]
   limit: do 370 znaków
   EN: {0} turned the Bolus down, saying they couldn't bring themselves to eat it.\n\n"Can't bring yourself to eat it, hmm?"\n\nThe Heishou watched us as he lifted the shemao...\n\n... then his Serpent Arm shot out and struck from a direction we never expected.\n\n"Looks like we've got rats sneaking in."
   PL: Grzesznik {0} odmówił, mówiąc, że nie przełknie tej pigułki.\n\n“Nie… przełkniesz, tak?”\n\nHeishou spojrzał na nas i uniósł shemao…\n\n…po czym wyrzucił Wężowe Ramię pod kątem, którego nikt się nie spodziewał.\n\n“Szczury nam się zakradły.”


15. [AI · successDesc] {0} 수감자가 환은 먹을 수 없다고 단호하게 거절했다.\n\n“먹을 수 없다라.”\n\n흑수는 우리를 바라보며 사모를 들어올리더니...\n\n등 뒤로 집어넣었다.\n\n“뭐, 교육은 제대로 받고 내려왔나보네.”\n\n“조만간 현장에서 보자고.”\n\n그는 냉소와 함께 우리에게 목도리를 건네주곤 자리를 떠났다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112901].successDesc[#0]
   limit: do 460 znaków
   EN: {0} refused without hesitation. That Bolus was not meant to be eaten.\n\n"Not meant to be eaten, hmm?"\n\nThe Heishou held our gaze and raised his shemao...\n\n... then slipped it behind his back.\n\n"Well. Looks like somebody taught you right before you were sent down here."\n\n"See you out in the field."\n\nWith a cold little smile, he handed us a scarf and walked away.
   PL: Grzesznik {0} stanowczo odmówił — tej pigułki nie wolno połykać.\n\n“Nie wolno, tak?”\n\nHeishou spojrzał na nas i uniósł shemao…\n\n…po czym schował je za plecy.\n\n“No cóż, widać porządnie was wyszkolili, zanim was tu przysłali.”\n\n“Do zobaczenia w terenie.”\n\nZ chłodnym uśmieszkiem podał nam szal i odszedł.


16. [AI · title] 흑수 사
   źródło: AbEvents-cultivation-re.json :: dataList[id=97112901].title
   limit: do 40 znaków
   EN: Heishou Pack - Si Branch
   PL: Wataha Heishou - Gałąź Si


17. [AI · behaveDesc] 누가 가르침을 시도할까?
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113001].behaveDesc ; dataList[id=97113003].behaveDesc ; dataList[id=97113005].behaveDesc
   limit: do 120 znaków
   EN: Who will put his teaching into practice?
   PL: Kto spróbuje zastosować nauki?


18. [AI · failureDesc] 아직 가르침을 그대로 따르기에는 수련이 부족했던 것 같다.\n\n더 정진해야겠다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113001].failureDesc[#0]
   limit: do 140 znaków
   EN: Knowing the lesson and being able to follow it are still two different things.\n\nStill a far way to go.
   PL: Wygląda na to, że wciąż za mało ćwiczyliśmy, by wiernie podążać za naukami.\n\nTrzeba się bardziej przyłożyć.


19. [AI · title] 취수야객 - 시작
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113001].title
   limit: do 70 znaków
   EN: Night Drifter of the Drunken Palm - First Lesson
   PL: Nocny Wędrowiec Pijanej Dłoni - Początek


20. [AI · failureDesc] 소리는 지워냈으나, 형체를 잊기에는 아직 수련이 부족했던 것 같다.\n\n더 정진해야겠다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113003].failureDesc[#0]
   limit: do 150 znaków
   EN: The sound is gone, but the form still lingers. Forgetting it will take more practice.\n\nStill a far way to go.
   PL: Dźwięk udało się wymazać, ale by zapomnieć o formie, wciąż trzeba więcej ćwiczyć.\n\nTrzeba się bardziej przyłożyć.


21. [AI · title] 취수야객 - 무형
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113003].title
   limit: do 80 znaków
   EN: Night Drifter of the Drunken Palm - Emptiness of Form
   PL: Nocny Wędrowiec Pijanej Dłoni - Bez formy


22. [AI · failureDesc] 소리를 지우고 형체를 잊었으나, 아직 마음 속 상념을 잠재우지 못한 것 같다.\n\n더 정진하자.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113005].failureDesc[#0]
   limit: do 180 znaków
   EN: The sound has been erased and the form forgotten, but the thoughts stirring within the mind still haven't settled.\n\nStill a far way to go.
   PL: Dźwięk wymazany, forma zapomniana, ale myśli w sercu wciąż się nie uciszyły.\n\nTrzeba się bardziej przyłożyć.


23. [AI · successDesc] 마음 속 휘몰아치는 탁류에 모든 것을 흘려보낸다.\n\n상념이 회오리치다 잦아들고, 서서히 가라앉더니 이내 사라진다.\n\n비워진 마음에서 무념을 길어 술병에 담아낸다.\n\n술을 벗삼아 동이 트길 기다리던 그를 떠올린다.
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113005].successDesc[#0]
   limit: do 480 znaków
   EN: The murky current churning in the mind carries everything away.\n\nFor a time, thoughts still whirl in the eddies. Then the water quiets. One by one they sink out of sight.\n\nFrom the depths of that nothingness, the mind's emptiness is drawn up and poured into the wine bottle.\n\nThoughts of the master, waiting for the dawn with only his wine for company, comes knocking back.
   PL: Wszystko spływa z mętnym nurtem, który kłębi się w sercu.\n\nMyśli wirują, potem cichną, powoli opadają na dno i znikają.\n\nZ opróżnionego serca czerpiemy brak myśli i nalewamy go do bukłaka.\n\nPrzypomina nam się on — ten, który w towarzystwie wina czekał na świt.


24. [AI · title] 취수야객 - 무념
   źródło: AbEvents-cultivation-re.json :: dataList[id=97113005].title
   limit: do 80 znaków
   EN: Night Drifter of the Drunken Palm - Emptiness of Mind
   PL: Nocny Wędrowiec Pijanej Dłoni - Bez myśli
