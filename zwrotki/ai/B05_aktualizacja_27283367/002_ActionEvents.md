# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `ActionEvents` · elementów: 37

1. [AI · desc] 홍원의 작은 골목에서 아이들이 뛰어놀고 있다.\n\n“뭐야! 왜 뱀이 나오는데!”\n\n“봐봐 내가 이겼지?”\n\n“삼세판이야. 한판 더 해!”\n\n호기심에 멀찍이서 몇 판 하는 걸 구경해보니, \n동물이 새겨진 동전 모양 놀이패를 들고 승부를 겨루는 놀이인 듯 하다.\n\n“토끼... 뱀... 양... 흑수의 형상을 본따 만든 놀이감으로 보입니다.”\n\n“애들이 하기엔 좀 그렇지 않나?”\n\n“전.연. 인게 당연하지 않나?”\n\n신난 아이들 사이 유독 한 아이가 끼지 못한 채 우물쭈물 보고만 서있다.\n\n아이가 손에 쥔 손때 묻은 용 패가 눈길을 끈다.\n\n“흠... 놀이에 끼고 싶어하는 것 같소만.”\n\n“음! 함께하도록 우리가 도와주는게 어떻겠는가?”
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].desc
   limit: do 1280 znaków
   EN: Children are playing in a narrow alleyway of Hongyuan.\n\n"Aw, c'mon! I get a Snake, really?!"\n\n"Haha! I said I'd win!"\n\n"It's best outta three! Let's play again!"\n\nUnable to move past this curious hubbub, we stand a fair bit of distance away and watch as children play a few more rounds of the game.\nIt appears to be a game played with round, coin-shaped tiles with drawings of animals on them.\n\n"Hare... Snake... Sheep... It appears to be a game inspired by the Heishou Packs, Executive Manager."\n\n"Ain't that inspiration a bit violent for a young lads' game?"\n\n"That game targets A.A.A., obviously."\n\nPast the laughter and the cries of youthful rivalry, we notice a young child standing a little bit from the rest of the group, kicking nervously at the dirt.\n\nThere's a Dragon tile in the child's hand. It is shiny, clearly having passed through many hands to get there.\n\n"Hmm... The child desires camaraderie in games, it seems."\n\n"Oho! Then what sayest thou that we lend our assistance in this quest for friendship?"
   PL: W wąskiej uliczce Hongyuan bawią się dzieci.\n\n“Co jest?! Czemu wypadł wąż?!”\n\n“No i patrz, wygrałem, nie?”\n\n“Do trzech razy sztuka. Jeszcze jedna runda!”\n\nZ ciekawości przyglądamy się z daleka kilku rundom — wygląda na to, że to gra, w której rywalizuje się żetonami w kształcie monet z wyrytymi zwierzętami.\n\n“Zając… wąż… owca… Wygląda na zabawkę wzorowaną na Heishou.”\n\n“Czy to aby nie za dużo jak na dziecięcą zabawę?”\n\n“Chyba oczywiste, że jest dla W.S.Z.Y.S.T.K.I.C.H.?”\n\nWśród rozbawionych dzieci jedno stoi z boku i niepewnie się tylko przygląda, nie mogąc dołączyć.\n\nWzrok przyciąga wytarty od dotyku żeton ze smokiem, który ściska w dłoni.\n\n“Hm… Zdaje się, że chciałoby dołączyć do zabawy.”\n\n“Ha! Może pomożemy mu się przyłączyć?”


2. [AI · name] H사
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].name
   limit: do 40 znaków
   EN: H Corp.
   PL: H Corp.


3. [AI · message] 아이가 놀이에 낄 수 있도록 도와준다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].options[#0].message
   limit: do 120 znaków
   EN: Help the child play with the other children.
   PL: Pomóc dziecku dołączyć do zabawy.


4. [AI · messageDesc] 오만 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)


5. [AI · message] 지나간다
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].options[#1].message
   limit: do 120 znaków
   EN: Just move on.
   PL: Przejść obok.


6. [AI · messageDesc] 별도 효과 없음
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].options[#1].messageDesc ; dataList[id=971127].options[#1].messageDesc ; dataList[id=971128].options[#1].messageDesc
   limit: do 120 znaków
   EN: No particular effect
   PL: Brak dodatkowych efektów


7. [AI · result] 아이들 노는 데 굳이 어른이 낄 필요는 없을 것 같다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971126].options[#1].result[#0]
   limit: do 120 znaków
   EN: There's no need for adults to involve themselves in children's games.
   PL: Dorośli chyba nie muszą się wtrącać do dziecięcej zabawy.


8. [AI · desc] 홍원 거리를 거닐다 길가에 떨어진 부채를 발견했다.\n\n붉은 부채살에 화려한 금박문양, 곱게 꼬아진 붉은 실을 보아하니,\n\n시춘이가 들고 다니던 부채인 것 같은데...\n\n어쩌면 잃어버린 것일지도 모르겠다.\n\n어떻게 할까?
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].desc
   limit: do 410 znaków
   EN: As we were strolling down the streets of Hongyuan, we came across an abandoned fan on the road.\n\nThe striking red color, extravagantly gilted patterns, and the finely twined red threads... all available evidence pointed toward this being Xichun's folding fan.\n\nMaybe she'd dropped it here.\n\nWhat should we do with it?
   PL: Spacerując ulicami Hongyuan, znaleźliśmy na poboczu wachlarz.\n\nSądząc po czerwonych żeberkach, zdobnym złotym wzorze i starannie skręconym czerwonym sznurku,\n\nto chyba wachlarz, który nosiła przy sobie Xichun…\n\nMoże go zgubiła.\n\nCo zrobić?


9. [AI · name] 가시춘
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].name
   limit: do 40 znaków
   EN: Jia Xichun
   PL: Jia Xichun


10. [AI · message] H사로 돌려주러 간다
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].options[#0].message
   limit: do 120 znaków
   EN: Head back to H Corp. to return the fan.
   PL: Pójść do H Corp., żeby go oddać


11. [AI · messageDesc] 탐식 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)


12. [AI · message] 내버려둔다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].options[#1].message
   limit: do 120 znaków
   EN: Leave it.
   PL: Zostawić go.


13. [AI · result] 아무리 그래도 길바닥에 무기를 흘리고 다니진 않을 것 같다.\n\n문양만 비슷한 다른 부채겠지.\n\n잃어버린 사람이 찾을지도 모르니, 굳이 손대지 않고 자리를 떠났다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971127].options[#1].result[#0]
   limit: do 320 znaków
   EN: Despite our impressions, she did not seem like the type of person to leave her weapon lying around like that.\n\nMust be a different—if similar—fan that belongs to someone else.\n\nWe decided to leave the fan there, in case its owner came back to find it.
   PL: Ona raczej nie gubiłaby broni na ulicy.\n\nTo pewnie inny wachlarz, tylko z podobnym wzorem.\n\nWłaściciel może go szukać, więc nie dotykaliśmy go i odeszliśmy.


14. [AI · desc] “...자네들 도와줄 수 있겠는가.”\n\n어두운 그늘 안쪽, 주살 독에 범벅이 된 흑수 - 오 하나가 다리가 꺾인 채 도움을 요청한다.\n\n“포위를 풀어내지 못한다면 모두 사냥 당하고 말걸세.”\n\n넘어진 그자의 뒷편을 보니, 건물 사이 넓은 공터에서 흑수 - 사 무리가 흑수 - 오 무리를 포위하고 있다.\n\n뱀들은 말들이 돌파하지 못하게 사완을 뻗어 몰아가며 서서히 포위망을 조여간다.\n\n오 무리는 전열을 가다듬고 돌파구를 찾으려 하지만, 수적열세 탓에 돌파하기가 쉽지 않아 보인다.\n\n분투에도 불구하고, 이대로라면 말들이 전멸할 것 같다.\n\n도와줘야 할까?
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].desc
   limit: do 840 znaków
   EN: "... Might I bother you for a bit of assistance?"\n\nA pained voice speaks from the shadows. It belongs to a wounded Wu Heishou, his legs broken and skin soaked in Deathrite venom.\n\n"Help my herd break through the encirclement, lest the snakes hunt all of them dead."\n\nI look over the wounded Wu Heishou's shoulder and see a tangle of Si Heishous slowly coiling around a herd of Wu Heishous, using their elongating Serpent Arms to cut off any room for escape.\n\nDespite the Wu Heishous' best efforts to form a line and breach an escape, it seems they are too outnumbered to succeed.\n\nAt this rate, the snakes will slowly finish off the steeds one by one.\n\nShould we help?
   PL: “…Pomożecie nam?”\n\nW głębokim cieniu Heishou z Gałęzi Wu, oblepiony jadem Obrzędu Śmierci, ze złamaną nogą, prosi o pomoc.\n\n“Jeśli nie przełamiemy okrążenia, wszystkich nas upolują.”\n\nZa leżącym widać, jak na szerokim placu między budynkami stado Heishou z Gałęzi Si okrąża stado Heishou z Gałęzi Wu.\n\nWęże wyrzucają Wężowe Ramiona, nie pozwalając koniom się przebić, i powoli zaciskają pierścień.\n\nStado Wu próbuje uformować szyk i znaleźć wyłom, ale przy przewadze liczebnej wroga przebicie się nie wygląda na łatwe.\n\nMimo zaciekłej walki konie chyba zginą co do jednego.\n\nPomóc im?


15. [AI · name] 흑수 오
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].name
   limit: do 40 znaków
   EN: Heishou Pack - Wu Branch
   PL: Wataha Heishou - Gałąź Wu


16. [AI · message] 도와준다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].options[#0].message
   limit: do 120 znaków
   EN: Help them.
   PL: Pomóc.


17. [AI · messageDesc] 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)


18. [AI · message] 도와주지 않는다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].options[#1].message
   limit: do 120 znaków
   EN: Refuse to help.
   PL: Nie pomagać.


19. [AI · result] 사정은 안타깝지만, 섣불리 도와주었다가 우리가 큰 피해를 입을 것 같다.\n\n쓰러진 흑수를 뒤로하고 발길을 돌렸다.\n\n멀리서 들려오던 말발굽 소리가 서서히 잦아들었다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971128].options[#1].result[#0]
   limit: do 310 znaków
   EN: It really is unfortunate, but rashly involving ourselves in every random conflict could come back to bite us.\n\nWe turned away, leaving the fallen Heishou behind.\n\nThe sound of frantic hooves soon began to quiet down, until they all fell silent.
   PL: Szkoda ich, ale pochopna pomoc mogłaby nas drogo kosztować.\n\nZostawiliśmy powalonego Heishou i odeszliśmy.\n\nTętent kopyt dobiegający z oddali powoli cichł.


20. [AI · desc] “벌써 신입들을 장에 담굴 시기가 온 건가?”\n\n팔에 붕대를 감고 있던 흑수 - 사로 보이는 자가 말을 걸어왔다.\n\n“흠... 눈알들이 흐리멍덩한 게... 영 모자라보이는데.”\n\n“어차피 또 갈아넣고 새로 채워넣으면 그만일텐데.”\n\n“...우리를 새로 보충될 흑수로 생각하는 것 같은데?”\n\n“대체 어딜봐서. 쟤들 눈깔이 더 문제있는 거 아냐?”\n\n“아냐. 그렇다기엔... 뭔가... 수상한 냄새가 난단 말이지.”\n\n항아리 뒤쪽에서 사모를 쥔 흑수가 천천히 걸어나왔다.\n\n“하긴, 뱀 특유의 독기도, 팔려온 놈들에게서 나는 억울함도... 없군.”\n\n“뭐, 간단히 알아보면 되잖아? 진짜 신입이라면... 이 환을 씹어 삼켜봐.”\n\n사모를 쥔 흑수가 우리에게 환을 내밀었다.\n\n어떻게 할까?
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].desc
   limit: do 1130 znaków
   EN: "Time to get another batch of recruits soaked already?"\n\nA Heishou looks up from wrapping his arm in bandages and addresses us. Si Branch, by the look of him.\n\n"Hmm... Look at those dull eyes. Not a whole lot going on behind them, is there?"\n\n"So? Once we use these up, we can always bring in more."\n\n"... I think they have us confused with the new Heishou recruits."\n\n"How? And <i>they</i> think there's something wrong with <i>our</i> eyes?"\n\n"No. That doesn't add up... Something about this bunch smells off."\n\nAnother Heishou walks slowly out from behind a jar, shemao in hand.\n\n"Come to think of it, I can't smell a snake's venom on you. Or the bitterness of someone who's been given a price tag. Not a trace of either."\n\n"Well, there's an easy way to find out. If you really are new recruits... chew this Bolus up and swallow it."\n\nThe Heishou with the spear holds the Bolus out to us.\n\nWhat should we do?
   PL: “Już czas moczyć nowych w słoju?”\n\nZagadnął nas ktoś z obandażowanym ramieniem, wyglądający na Heishou z Gałęzi Si.\n\n“Hm… Mętne te ślepia… Coś słabo to widzę.”\n\n“I tak się ich zmieli i wsypie nowych, więc co za różnica.”\n\n“…Chyba biorą nas za nowych rekrutów Heishou?”\n\n“Niby po czym? To z ich ślepiami jest coś nie tak, nie?”\n\n“Nie. Coś mi tu… śmierdzi.”\n\nZza dzbana powoli wyszedł Heishou z shemao w dłoni.\n\n“W sumie nie ma w nich ani wężowego jadu, ani goryczy tych, których sprzedano… Nic.”\n\n“To łatwo sprawdzić, nie? Jak naprawdę jesteście nowi… przegryźcie i połknijcie tę pigułkę.”\n\nHeishou z shemao podał nam pigułkę.\n\nCo zrobić?


21. [AI · name] 흑수 사
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].name
   limit: do 40 znaków
   EN: Heishou Pack - Si Branch
   PL: Wataha Heishou - Gałąź Si


22. [AI · message] 거절한다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].options[#0].message
   limit: do 120 znaków
   EN: Refuse it.
   PL: Odmówić.


23. [AI · messageDesc] 우울 · 질투 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Envy Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)


24. [AI · message] 환을 삼킨다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].options[#1].message
   limit: do 120 znaków
   EN: Swallow the Bolus.
   PL: Połknąć pigułkę.


25. [AI · messageDesc] 전투 발생
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].options[#1].messageDesc
   limit: do 120 znaków
   EN: Combat Encounter
   PL: Wybuch Walki


26. [AI · result] 우리가 환을 받아 삼키려하자,\n\n지켜보던 흑수가 사완을 휘둘러 환을 채갔다.\n\n“환을 삼키겠다고?”\n\n“쥐새끼가 뱀 시늉을 하려면 뱀에 대해 조금이라도 알아보고 왔어야지.”\n\n돌아서서 정신 없이 도망치는 와중에도 뒤에서는 아무 소리도 들려오지 않는다.\n\n하지만, 소리만 사라졌을 뿐 뱀들의 소름끼치는 기척이 점점 가까워진다.\n\n아무래도 싸움을 피할 수 없을 것 같다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971129].options[#1].result[#0]
   limit: do 640 znaków
   EN: We take the Bolus. Just as we're about to swallow it...\n\n... the watching Heishou flicks his Serpent Arm and snatches it back.\n\n"You were really going to swallow that?"\n\n"Foolish rats. You really should've learned something about snakes before you tried to play one."\n\nWe turn and run for our lives. Not a sound comes from behind us.\n\nBut silence is all we've gained. We can still feel the snakes back there, and the closer they get, the more our skin crawls.\n\nLooks like we'll have to fight our way out.
   PL: Gdy wzięliśmy pigułkę i mieliśmy ją połknąć,\n\nprzyglądający się Heishou machnął Wężowym Ramieniem i wyrwał nam ją.\n\n“Połknąć pigułkę?”\n\n“Jak szczur chce udawać węża, to powinien najpierw choć trochę się o wężach dowiedzieć.”\n\nOdwracamy się i uciekamy na oślep, a z tyłu nie dobiega żaden dźwięk.\n\nAle zniknął tylko dźwięk — mrożąca krew w żyłach obecność węży jest coraz bliżej.\n\nChyba nie unikniemy walki.


27. [AI · desc] 발끝의 미세한 마찰, 옷깃의 스침, 내쉬는 숨결. 세상과 맞닿는 모든 울림을 하나씩 천천히 지워나가자 기척이 안개처럼 흐릿해졌다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113002].desc
   limit: do 280 znaków
   EN: The slight friction from the tips of the toes, the ruffle of the clothes, the breaths... we erase them all, erase every ripple and echo we leave upon this world. Soon, even our presence is as hard to pin down as mist.
   PL: Lekkie tarcie czubków stóp, szelest szat, wydychany oddech. Gdy powoli wymazujemy po kolei każde echo, które styka się ze światem, nasza obecność rozmywa się jak mgła.


28. [AI · name] 취수야객 - 무형
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113002].name
   limit: do 80 znaków
   EN: Night Drifter of the Drunken Palm - Emptiness of Form
   PL: Nocny Wędrowiec Pijanej Dłoni - Bez formy


29. [AI · message] 형체를 잊는다
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113002].options[#0].message
   limit: do 120 znaków
   EN: Forget the form.
   PL: Zapomnieć o formie


30. [AI · desc] 손에 쥔 무기를 잊고, 정해진 자세도 잊고, 형을 깨고 흐름이 되어 오직 자신이 하고자 하는 의지만 남기자 움직임이 불규칙해져 예측할 수 없게 되었다
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113004].desc
   limit: do 310 znaków
   EN: The weapon is still in had, but it no longer crosses the mind. The practiced stance slips away with it. Form gives way to flow; all that remains is the will to act. From one movement to the next, there is no longer a pattern anyone could read.
   PL: Gdy zapominamy o broni w dłoni, o wyuczonej postawie, gdy łamiemy formę i stajemy się nurtem, a zostaje tylko wola tego, co chcemy zrobić, ruchy stają się nieregularne i nie do przewidzenia


31. [AI · name] 취수야객 - 무념
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113004].name
   limit: do 80 znaków
   EN: Night Drifter of the Drunken Palm - Emptiness of Mind
   PL: Nocny Wędrowiec Pijanej Dłoni - Bez myśli


32. [AI · message] 마음의 향방도, 욕망도, 의도도 모두 비워낸다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113004].options[#0].message
   limit: do 120 znaków
   EN: Empty the mind of direction, desire, and intent.
   PL: Opróżnić serce z kierunku, pragnień i zamiarów.


33. [AI · messageDesc] 탐식 유리 판정 성공 시, 선택한 인격 정신력 회복. 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation-re.json :: dataList[id=97113004].options[#0].messageDesc
   limit: do 130 znaków
   EN: Gluttony Advantage check. Pass to heal SP for the selected Identity and gain a Poise E.G.O Gift
   PL: Test z ułatwieniem (Obżarstwo). Sukces: wybrana Tożsamość odzyskuje SP, otrzymujesz E.G.O Gift (Oddech)


34. [AI · desc] 무음.\n무형.\n무념.\n\n술을 벗삼아 밤을 지새우던 그의 가르침이 생각난다.
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971130].desc
   limit: do 200 znaków
   EN: Emptiness of sound.\nEmptiness of form.\nEmptiness of mind.\n\nThe lesson comes back to us. He used to sit through the night with only his wine for company.
   PL: Bez dźwięku.\nBez formy.\nBez myśli.\n\nPrzypominają nam się nauki tego, który w towarzystwie wina czuwał całe noce.


35. [AI · name] 취수야객 - 시작
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971130].name
   limit: do 70 znaków
   EN: Night Drifter of the Drunken Palm - First Lesson
   PL: Nocny Wędrowiec Pijanej Dłoni - Początek


36. [AI · message] 소리를 지운다
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971130].options[#0].message
   limit: do 120 znaków
   EN: Erase every sound.
   PL: Wymazać dźwięk


37. [AI · messageDesc] 탐식 유리 판정 성공 시, 선택한 인격 정신력 회복. 다음 선택지 등장
   źródło: ActionEvents-cultivation-re.json :: dataList[id=971130].options[#0].messageDesc ; dataList[id=97113002].options[#0].messageDesc
   limit: do 130 znaków
   EN: Gluttony Advantage check. Pass to heal SP for the selected Identity and reveal the next option.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: wybrana Tożsamość odzyskuje SP, pojawia się kolejny wybór
