# Wydarzenia interaktywne i wybory w lochach (ActionEvents) (część a) — Limbus Company

Sceny wyboru w Lochach Fabularnych i Lochach Lustra: opis sytuacji, opcje gracza, podpowiedzi skutków i rezultaty.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenie interaktywne [10501]: Checking the Boat (ActionEvents-a1c5p3)
- plik gry: `ActionEvents-a1c5p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1. [Wydarzenie [10501] — nazwa] 보트 확인
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].name
   limit: do 40 znaków
   EN: Checking the Boat
   PL: Sprawdzenie łodzi
2. [Wydarzenie [10501] — opis] 배가 움직인 지 얼마 되지 않았는데…\n\n"우왓!"\n\n배의 밑바닥에서 덜컹거리는 소리가 들려오기 시작했다.\n\n"뭐지…?"\n\n"뭔가가 긁어 대는 것 같기도 하네만!"\n\n"…불길해. 확인하는 게 좋겠는데요."\n\n어떻게 해야 할까?
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: So soon after setting sail...\n\n"Woah!"\n\n... We started hearing something shaking underneath the ship.\n\n"What's that...?"\n\n"Forsooth, there may be a foe underneath our ship, scratching!\n\n"... Yeah, that's ominous. We should check it out."\n\nWhat do we do?
   PL: Ledwie statek ruszył…\n\n“Uaa!”\n\nSpod dna zaczęło dobiegać łomotanie.\n\n“Co to…?”\n\n“Zda się, jakoby coś tam drapało, zaiste!”\n\n“…Niedobrze to wygląda. Lepiej to sprawdzić.”\n\nCo robić?
3. [Wydarzenie [10501] — opcja 1 — opcja wyboru] 배 아래를 확인해본다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#0].message
   limit: do 120 znaków
   EN: Check underneath the ship.
   PL: Sprawdzić, co jest pod statkiem.
4. [Wydarzenie [10501] — opcja 1 — podpowiedź efektu] 이스마엘의 정신력 +10. 다음 선택지 등장
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#0].messageDesc
   limit: do 120 znaków
   EN: Ishmael gains 10 SP. Proceed to the next choice prompt.
   PL: Poczytalność Ishmael rośnie o 10. Pojawia się kolejny wybór
5. [Wydarzenie [10501] — opcja 2 — opcja wyboru] 무슨 일이 일어날 지 알 수 없다. 가만히 있는다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#1].message
   limit: do 120 znaków
   EN: We don't know what'll happen if we do. Let's stay put.
   PL: Nie wiadomo, co się stanie. Siedzieć cicho.
6. [Wydarzenie [10501] — opcja 2 — podpowiedź efektu] 이스마엘의 정신력 -10, 50%확률로 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#1].messageDesc
   limit: do 120 znaków
   EN: Ishmael loses 10 SP. 50% chance for a Combat Encounter. Gain an E.G.O Gift upon victory
   PL: Poczytalność Ishmael spada o 10. 50% szansy na walkę. Po zwycięstwie otrzymujesz E.G.O Gift
7. [Wydarzenie [10501] — opcja 2 — wariant 1 — rezultat wyboru] "이걸 그냥 무시하겠다고요? 대체…"\n\n짜증이 난 수감자는 화를 내뱉으려다, 문득 무의미 하다 생각한 듯 속으로 숨을 삼킨 것 같다.\n\n"…긁는 소리가 계속 커져 가고 있다."\n\n이 배는 일반적인 배와 다르다고 했으니, 그저 그런 이유 때문에 이러는 것일지도 모르지.\n\n"…멎은 것 같군."\n\n"때로는 무시하는 게 정답일 때도 있죠."\n\n조금 시간이 지나자, 긁어대는 소리는 언제 그랬냐는 듯 잠잠해졌다.\n\n…적어도 배에서 나는 소리는 아니었던 모양이다. 운이 좋았어.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#1].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You're going to ignore that? What the hell is..."\n\nThe annoyed Sinner was about to say something... but stopped herself. Maybe she thought it was a waste of effort.\n\n"... The scratching noises are intensifying."\n\nTo be fair, this is no normal ship... so maybe this ship just makes scratching noises from time to time.\n\n"... It has ceased."\n\n"Sometimes, inaction can be a solution indeed."\n\nFew minutes later, the scratching noises stopped.\n\n... I guess it wasn't the boat that made the noise. We got lucky.
   PL: “Chce pan to tak po prostu zignorować? Co, do…”\n\nZirytowana Grzesznica już miała wybuchnąć, ale chyba uznała, że to bez sensu, i przełknęła złość.\n\n“…Drapanie wciąż się nasila.”\n\nPodobno to nie jest zwyczajny statek, więc może po prostu takie ma zwyczaje.\n\n“…Ucichło, jak widać.”\n\n“Czasem zignorować to najlepsze wyjście.”\n\nPo chwili drapanie ucichło, jakby go nigdy nie było.\n\n…Najwyraźniej to jednak nie statek wydawał te dźwięki. Mieliśmy szczęście.
8. [Wydarzenie [10501] — opcja 2 — wariant 2 — rezultat wyboru] "이걸 그냥 무시하겠다고요? 대체…"\n\n짜증이 난 수감자는 화를 내뱉으려다, 문득 무의미 하다 생각한 듯 속으로 숨을 삼킨 것 같다.\n\n"…긁는 소리가 계속 커져 가고 있다."\n\n이 배는 일반적인 배와 다르다고 했으니, 그저 그런 이유 때문에 이러는 것일지도 모르지.\n\n그게… 아니라면…\n\n"그러고보니 그 해적들도…"\n\n"밑바닥에 못을 박은 게 이런 뜻이었나."\n\n밑바닥을 긁는 소리가 점점 옆으로 기어 올라오더니, 기어이 모습을 드러냈다.\n\n…인어였다.\n\n"젠장, 역시 확인하는 게 맞았어."\n\n투덜대는 소리에 대꾸해 줄 수 있는 말은 없었다.\n\n기어올라온 인어를 상대해야 할 뿐이다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#1].result[#1]
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You're going to ignore that? What the hell is..."\n\nThe annoyed Sinner was about to say something... before stopping herself. Maybe she thought it was a waste of effort.\n\n"... The scratching noises are intensifying."\n\nTo be fair, this is no normal ship... so maybe this ship just makes scratching noises from time to time.\n\nIf it doesn't...\n\n"Wait, that reminds me. The pirate ships..."\n\n"I guess this is what those spikes were for."\n\nThe scratching noises continue to intensify, until it moves to the side of the ship. Soon, the source of scratching noises reveals itself.\n\n... Mermaids.\n\n"Damnit, we should've checked."\n\nI had nothing to say to that.\n\nWe had to fight.
   PL: “Chce pan to tak po prostu zignorować? Co, do…”\n\nZirytowana Grzesznica już miała wybuchnąć, ale chyba uznała, że to bez sensu, i przełknęła złość.\n\n“…Drapanie wciąż się nasila.”\n\nPodobno to nie jest zwyczajny statek, więc może po prostu takie ma zwyczaje.\n\nA jeśli… nie…\n\n“Skoro o tym mowa, tamci piraci też…”\n\n“To dlatego nabili gwoździe na dnie?”\n\nDrapanie przesuwało się z dna coraz wyżej, po burcie, aż wreszcie jego źródło się ukazało.\n\n…Syreny.\n\n“Cholera, trzeba było jednak sprawdzić.”\n\nNa to burczenie nie miałem nic do powiedzenia.\n\nZostało tylko rozprawić się z syrenami, które wpełzły na pokład.

## Wydarzenie interaktywne [10504]: The Artery (ActionEvents-a1c5p3)
- plik gry: `ActionEvents-a1c5p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

9. [Wydarzenie [10504] — nazwa] 동맥
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10504].name
   limit: do 40 znaków
   EN: The Artery
   PL: Tętnica
10. [Wydarzenie [10504] — opis] 이곳이 에이해브가 말한 동맥임에 틀림 없다.이걸 잘라내면, 심장의 중앙으로 가는 길이 열릴 것이다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10504].desc
   limit: do 170 znaków
   EN: This has to be the artery Ahab was talking about. Once we cut this thing open... our path to the center of the heart will open.
   PL: To musi być tętnica, o której mówiła Ahab. Jeśli ją przetniemy, otworzy się droga do samego środka serca.
11. [Wydarzenie [10504] — opcja 1 — opcja wyboru] 동맥을 자른다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10504].options[#0].message
   limit: do 120 znaków
   EN: Cut open the artery.
   PL: Przeciąć tętnicę.
12. [Wydarzenie [10504] — opcja 1 — podpowiedź efektu] 다음 선택지 등장
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10504].options[#0].messageDesc
   limit: do 120 znaków
   EN: Proceed to the next choice prompt
   PL: Pojawia się kolejny wybór

## Wydarzenie interaktywne [10505]: Supply Crates (ActionEvents-a1c5p3)
- plik gry: `ActionEvents-a1c5p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

13. [Wydarzenie [10505] — nazwa] 보급품 챙기기
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].name
   limit: do 40 znaków
   EN: Supply Crates
   PL: Zabrać zaopatrzenie
14. [Wydarzenie [10505] — opis] "저건… 나무 상자인가?"\n\n수감자들이 가리킨 곳을 쳐다보니, 어떤 상자들이 어지럽게 쌓여있는 것이 보였다.\n\n"무언가의 보급을 위해 준비된 물건들로 보인다."\n\n어떤 상자에는 쌍갈고리 해적단의 문양이 보이고, 또 어떤 상자에는 LCCB의 로고가 그려져 있기도 하다.\n\n고래가 이것까지 삼킨 모양이다.\n\n"저것을 좀 챙겨가는게 어떨까 싶소만!"\n\n심장 근처에서 어떤 일이 생길 지 모른다.\n\n대비책으로 뭔가를 챙겨가는게 좋을까?
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Is that... a wooden crate?"\n\nThe Sinners found a haphazardly thrown pile of crates.\n\n"It can be extrapolated from their appearances that they were to be used as supply crates."\n\nSome boxes has the Twinhook Pirates' logo drawn on them. Some of them has the Before Team's logo.\n\nThe Whale must've swallowed these crates, too.\n\n"'Tis wise to procure some of them as our provisions!"\n\nRight. We don't know what'll happen once we get to the heart.\n\nShould we take some of them, just in case?
   PL: “To… drewniana skrzynia?”\n\nSpojrzałem tam, gdzie wskazywali Grzesznicy: w nieładzie piętrzyły się jakieś skrzynie.\n\n“Wyglądają na przygotowane jako zaopatrzenie.”\n\nNa jednych widnieje godło Piratów Dwóch Haków, na innych logo LCCB.\n\nWieloryb najwyraźniej połknął i to.\n\n“Może by tak zabrać co nieco, zaiste?”\n\nNie wiadomo, co nas czeka w pobliżu serca.\n\nZabrać coś na wszelki wypadek?
15. [Wydarzenie [10505] — opcja 1 — opcja wyboru] 보급 상자를 뒤져본다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].options[#0].message
   limit: do 120 znaków
   EN: Rummage through the supply crates.
   PL: Przeszukać skrzynie z zaopatrzeniem.
16. [Wydarzenie [10505] — opcja 1 — podpowiedź efektu] 다음 선택지 등장
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].options[#0].messageDesc
   limit: do 120 znaków
   EN: Proceed to the next choice prompt.
   PL: Pojawia się kolejny wybór.
17. [Wydarzenie [10505] — opcja 2 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].options[#1].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść.
18. [Wydarzenie [10505] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않았다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].options[#1].messageDesc
   limit: do 120 znaków
   EN: Nothing happened.
   PL: Nic się nie stało.
19. [Wydarzenie [10505] — opcja 2 — wariant 1 — rezultat wyboru] 이렇게 수상한 것들을 건드려서 좋은 일이 일어나는 경우는 드물었던 것 같다.\n\n우리는 그대로 방을 떠났다.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10505].options[#1].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nothing good ever comes from messing with suspicious items like these.\n\nWe left the room as it is.
   PL: Grzebanie w czymś tak podejrzanym rzadko kiedy dobrze się kończyło.\n\nWyszliśmy z komnaty, niczego nie ruszając.

## Wydarzenie interaktywne [810601]: Ahab (ActionEvents-a1c5p3)
- plik gry: `ActionEvents-a1c5p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

20. [Wydarzenie [810601] — nazwa] 에이해브
   źródło: ActionEvents-a1c5p3.json :: dataList[id=810601].name
   limit: do 40 znaków
   EN: Ahab
   PL: Ahab
21. [Wydarzenie [810601] — opis] "나는 실패했어."\n\n"<…!>"\n\n저것은 환영일까, 아니면 또 다른 이스마엘일까?\n\n선장의 뒤쪽으로, 하얀 막에 덮어 씌워진 듯한 이스마엘이 나타났어.\n\n"결국 나는 아무것도 해결하지 못했어."\n\n"추잡하게, 혼자서 친구의 관을 붙잡고 살아났을 뿐."\n\n광소를 참지 못하는 선장이 그 독백에 말을 얹어."맞아! 이스마엘! 결국 너는 함께 하던 선원, 그 누구도 구할 수 없었지!"\n\n"너는 또 그만두겠지. 두려우니까! 할 수 없을 거라고 생각하겠지!"\n\n수감자들은 동요하네.\n\n"저 새끼가…"\n\n"이스마엘 씨! 저 자의 말을 듣지 마세요! 헛소리를 하고 있을 뿐이에요!"\n\n"<…….>"\n\n관리자는 침묵을 지켜.\n\n그러다가, 조용하게 한 마디를 꺼내.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=810601].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I failed."\n\n"<...!>"\n\nIs that an illusion? Or... is that also Ishmael?\n\nBehind the Captain appears a silhouette of Ishmael, encased in that pale membrane.\n\n"I couldn't solve anything. I failed everything."\n\n"All I managed to do was survive. Pathetically, like a wretch. Hanging on to my dear friend's coffin."\n\nThe Captain guffaws madly. "Indeed, Ishmael! You couldn't save anyone! Not your crew! Not your friend! Nobody!"\n\n"And you will give up again. Because you are afraid! You will give up even before you start!"\n\nThe Sinners start to get agitated.\n\n"That bloody bastard...!"\n\n"Don't listen to her, Ishmael! S-she doesn't know what she's talking about!\n\n"<......>"\n\nThe Manager holds their silence.\n\nThen utters.
   PL: “Zawiodłam.”\n\n“<…!>”\n\nCzy to przywidzenie, czy kolejna Ishmael?\n\nZa plecami kapitan pojawia się Ishmael, jakby spowita białą błoną.\n\n“Koniec końców niczego nie rozwiązałam.”\n\n“Tylko przeżyłam, żałośnie, czepiając się w pojedynkę trumny przyjaciela.”\n\nKapitan, nie mogąc powstrzymać obłąkańczego śmiechu, wtrąca się w ten monolog: “Właśnie! Ishmael! Nie zdołałaś ocalić nikogo z załogi, z którą płynęłaś!”\n\n“I znów się poddasz. Bo się boisz! Bo uznasz, że nie dasz rady!”\n\nGrzesznicy wpadają we wzburzenie.\n\n“Ta gnida…”\n\n“Pani Ishmael! Proszę jej nie słuchać! Ona tylko plecie bzdury!”\n\n“<…>”\n\nKierownik milczy.\n\nAż w końcu cicho wypowiada jedno zdanie.
22. [Wydarzenie [810601] — opcja 1 — opcja wyboru] 저건, 이스마엘이 아냐.
   źródło: ActionEvents-a1c5p3.json :: dataList[id=810601].options[#0].message
   limit: do 120 znaków
   EN: That's not Ishmael.
   PL: To nie jest Ishmael.
23. [Wydarzenie [810601] — opcja 1 — podpowiedź efektu] 다음 선택지 등장
   źródło: ActionEvents-a1c5p3.json :: dataList[id=810601].options[#0].messageDesc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [817301]: 817301 (ActionEvents-a1c6p3)
- plik gry: `ActionEvents-a1c6p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

24. [Wydarzenie [817301] — opis] “들려? 들리는 거야?!”\n\n문득, 익숙하지 않은 목소리가 머릿속에 직접 들려오고 있다는 걸 깨달았다.\n\n“<이건… 황금가지를 통해서 들리는 건가…?>”\n\n“…시계 대가리. 너도 들리냐.”\n\n고개를 돌려보니, 한참 동안 싸우느라 몸과 마음이 지친 히스클리프의 굳어진 표정이 보인다.\n\n히스클리프의 가슴에 꽂혔던 황금가지는 시계가 돌아간 후엔 뽑혀 나왔지만…\n\n무슨 이유에서인지 그 영향만큼은 사라지지 않은 것 같다.\n\n“캐서린…?”\n\n히스클리프가 작게 중얼거린다.
   źródło: ActionEvents-a1c6p3.json :: dataList[id=817301].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Can you hear me? Can you hear my voice?!"\n\nI suddenly realize that an unfamiliar voice is echoing directly in my head.\n\n"<Is this... is this sound coming directly through the Golden Bough...?>"\n\n"... You hear that too, Clockhead?"\n\nI turn around to look at Heathcliff. He appears exhausted from the prolonged battle, both in body and spirit.\n\nThe Golden Bough that once pierced his chest was long removed after my clock turned...\n\n... but its influence seemed to be lingering for some reason.\n\n"Catherine...?"\n\nHeathcliff whispers.
   PL: “Słyszysz? Słyszysz mnie?!”\n\nNagle dociera do mnie, że obcy głos rozbrzmiewa wprost w mojej głowie.\n\n“<Czy to… dochodzi przez Złotą Gałąź…?>”\n\n“…Zegarowy Łbie. Też to słyszysz?”\n\nOdwracam głowę i widzę stężałą twarz Heathcliffa, wyczerpanego długą walką na ciele i duszy.\n\nZłota Gałąź, która tkwiła w jego piersi, wysunęła się z niej, gdy zegar się obrócił…\n\nale z jakiegoś powodu jej wpływ chyba nie zniknął.\n\n“Catherine…?”\n\nHeathcliff mamrocze cicho.
25. [Wydarzenie [817301] — opcja 1 — opcja wyboru] 귀를 기울여본다.
   źródło: ActionEvents-a1c6p3.json :: dataList[id=817301].options[#0].message
   limit: do 120 znaków
   EN: Listen closer.
   PL: Wytężyć słuch.

## Wydarzenie interaktywne [817303]: 817303 (ActionEvents-a1c6p3)
- plik gry: `ActionEvents-a1c6p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

26. [Wydarzenie [817303] — opis] 또다시 머릿 속을 채워넣는 듯한 목소리가 울려퍼진다.\n\n“저 캐서린을 불러선 안됐던 거야…”\n\n“나와 모든 캐서린이 사라질 수 있다면… 더 이상 히스클리프가 불행할 일이 없을 거라고 생각했지만…”\n\n“히스클리프도 같은 생각을 했을 수 밖에 없었다는 걸…!”\n\n가슴이 찢어질 것만 같은 강렬한 슬픔이 전해져 온다.\n\n“…큭. 그때 도망치지 않고 말했어야 했는데.”\n\n히스클리프의 후회 깊은 말처럼… 생략되고 삼켜온 말들이 결국, 엇갈린 평행선을 만들어 버린 것만 같다.\n\n“지금이라도 되돌려 놓을 수는 없는 걸까…”\n\n“그 사람이 쳐 놓은 덫에서 벗어날 수 있는 방법은… 없는 걸까?”
   źródło: ActionEvents-a1c6p3.json :: dataList[id=817303].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My head fills with the voice once again.\n\n"I never should have summoned that Catherine here..."\n\n"I thought... I thought Heathcliff would never have to suffer again if every Catherine were to no longer exist..."\n\n"... But I should have known that Heathcliff would have thought the very same...!"\n\nI can feel her heartrending sorrow.\n\n"... Ah... I never should have fled. I should have talked to her instead of running away."\n\nHeathcliff was right. Every unspoken word, every unshared discussion only broke their hearts further apart from each other... until their words began to run parallel, never to converge.\n\n"If only I could go back..."\n\n"Is there truly no way out of this trap that woman set for us...?"
   PL: Znów rozbrzmiewa głos, jakby wypełniał mi całą głowę.\n\n“Nie powinnam była przywoływać tamtej Catherine…”\n\n“Myślałam, że jeśli ja i wszystkie Catherine znikniemy… Heathcliff już nigdy nie będzie nieszczęśliwy…”\n\n“A przecież Heathcliff musiał pomyśleć dokładnie to samo…!”\n\nCzuję przenikliwy smutek, od którego pęka serce.\n\n“…Kh. Trzeba było wtedy nie uciekać, tylko jej to powiedzieć.”\n\nJak w tych pełnych żalu słowach Heathcliffa… wszystko, co przemilczeli i przełknęli, ułożyło się w końcu w dwie równoległe, które nigdy się nie przetną.\n\n“Czy nie da się tego choćby teraz odwrócić…”\n\n“Czy nie ma sposobu, by wyrwać się z pułapki, którą zastawiła ta kobieta?”
27. [Wydarzenie [817303] — opcja 1 — opcja wyboru] 히스클리프는 외친다.
   źródło: ActionEvents-a1c6p3.json :: dataList[id=817303].options[#0].message
   limit: do 120 znaków
   EN: Heathcliff shouts.
   PL: Heathcliff krzyczy.

## Wydarzenie interaktywne [837901]: 아파하는 테디 선택지 선택 이벤트 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

28. [Wydarzenie [837901] — nazwa] 아파하는 테디 선택지 선택 이벤트
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].name
   limit: do 40 znaków
   EN: 아파하는 테디 선택지 선택 이벤트
   PL: Wybór: obolały miś
29. [Wydarzenie [837901] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].subDesc
   limit: do 120 znaków
   EN: UNUSED TEXT
   PL: Tekst nieużywany
30. [Wydarzenie [837901] — opis] 뾰족한 못이 잔뜩 박힌 곰 인형이 아련한 기색으로 우리를 바라본다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].desc
   limit: do 120 znaków
   EN: A bear plush looks at us with a sad expression. Several sharp nails are impaling its body.
   PL: Pluszowy miś, cały najeżony ostrymi gwoździami, patrzy na nas tęsknie.
31. [Wydarzenie [837901] — opcja 1 — opcja wyboru] 안아준다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].options[#0].message
   limit: do 120 znaków
   EN: Hug the teddy bear.
   PL: Przytulić go.
32. [Wydarzenie [837901] — opcja 1 — podpowiedź efektu] 선택 시, 환상체 합 위력 감소. 색욕 판정 성공 시, 판정한 인격 체력 약간 감소하고 정신력 대폭 회복
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].options[#0].messageDesc
   limit: do 170 znaków
   EN: Select to reduce the Abnormality's Clash Power. Pass a Lust check, and the selected Identity loses some HP but greatly heals SP
   PL: Po wyborze siła starcia Anomalii spada. Test (Żądza). Sukces: testująca Tożsamość traci nieco HP i odzyskuje dużo Poczytalności
33. [Wydarzenie [837901] — opcja 2 — opcja wyboru] 시선을 피한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].options[#1].message
   limit: do 120 znaków
   EN: Look away.
   PL: Odwrócić wzrok.
34. [Wydarzenie [837901] — opcja 2 — podpowiedź efektu] 선택 시, 모든 인격 정신력 감소
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].options[#1].messageDesc
   limit: do 120 znaków
   EN: All Identities lose SP
   PL: Po wyborze Poczytalność wszystkich Tożsamości spada
35. [Wydarzenie [837901] — opcja 2 — wariant 1 — rezultat wyboru] 못이 너무나 위협적이었던 탓일까.\n\n아무도 곰 인형에게 다가가려 하지 않았다.\n\n곰 인형이 상처 받은 듯 몸을 축 늘어뜨리자.\n\n대부분의 수감자들이 마음 아프다는 표정을 지었다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=837901].options[#1].result[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Perhaps the nails looked too threatening.\n\nNo one wanted to get close to the bear plush.\n\nIt slumps its shoulders, clearly hurt.\n\nIt's clear that most Sinners felt bad about this decision.
   PL: Może gwoździe wyglądały zbyt groźnie.\n\nNikt nie chciał podejść do misia.\n\nMiś oklapł, jakby go to zraniło,\n\na większość Grzeszników zrobiła strapione miny.

## Wydarzenie interaktywne [10701]: 10701 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

36. [Wydarzenie [10701] — opis] 일그러진 공간 속, 흐릿한 간판으로 다가갔다.\n\n라만차랜드에 오신 것을 환영합니다.\n\n간판 밑에 적힌 문구 아래로, 판매하는 티켓과 그 가격이 적혀있다.\n\n안쪽으로 들어가기 위해서는 이곳에서 티켓을 구매해야할 것 같다.\n\n어떤 티켓을 구매할까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We approached the faded signpost in this twisted space.\n\n<i>Welcome to La Manchaland.</i>\n\nTwo types of tickets and their prices are written underneath that logo.\n\nLooks like we'll have to purchase a ticket here to enter...\n\nWhich one should we purchase?
   PL: W tej wykrzywionej przestrzeni podeszliśmy do wyblakłego szyldu.\n\n“Witamy w La Manchalandzie.”\n\nPod napisem wypisano sprzedawane bilety i ich ceny.\n\nŻeby wejść do środka, trzeba tu chyba kupić bilet.\n\nKtóry bilet kupić?
37. [Wydarzenie [10701] — opcja 1 — opcja wyboru] 자유이용권을 구매한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#0].message
   limit: do 120 znaków
   EN: Purchase the All-day Pass
   PL: Kupić karnet bez limitu.
38. [Wydarzenie [10701] — opcja 1 — podpowiedź efektu] 모든 아군의 체력 감소. E.G.O 기프트 획득.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#0].messageDesc
   limit: do 120 znaków
   EN: All allies lose HP. Gain an E.G.O Gift.
   PL: HP wszystkich sojuszników spada. Otrzymujesz E.G.O Gift.
39. [Wydarzenie [10701] — opcja 1 — wariant 1 — rezultat wyboru] 모든 수감자가 혈액을 지불하고 자유이용권을 구매했다.\n\n투덜거리는 수감자도 있었지만, 다행히 모두 자유이용권을 사는 것에 동의해주었다.\n\n그래도 이 티켓만 있으면 모든 어트랙션을 자유롭게 탑승할 수 있겠지.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#0].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Each Sinner paid for their own All-day Pass with their blood.\n\nSome of them were none to happy about this decision, but they all agreed to go with All-day Passes.\n\nWe should be able to experience every attraction here as long as we have this ticket.
   PL: Wszyscy Grzesznicy zapłacili krwią i kupili karnety bez limitu.\n\nNiektórzy marudzili, ale na szczęście wszyscy zgodzili się na karnet.\n\nZ takim biletem będziemy przynajmniej mogli swobodnie korzystać ze wszystkich atrakcji.
40. [Wydarzenie [10701] — opcja 2 — opcja wyboru] 일반이용권을 구매한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#1].message
   limit: do 120 znaków
   EN: Purchase the Standard Pass
   PL: Kupić bilet zwykły.
41. [Wydarzenie [10701] — opcja 2 — podpowiedź efektu] 모든 캐릭터가 출혈을 얻는 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#1].messageDesc
   limit: do 120 znaków
   EN: All allies gain E.G.O Gifts that gain Bleed
   PL: Otrzymujesz E.G.O Gift, dzięki któremu wszystkie postacie otrzymują Krwawienie
42. [Wydarzenie [10701] — opcja 2 — wariant 1 — rezultat wyboru] 처음부터 피를 잔뜩 내어주는 것은 좋지 못한 선택이 아닐까?\n\n수감자들과 상의하여 혈액을 지불하지 않아도 되는 일반이용권을 구매했다.\n\n티켓을 확인해보니, 어트랙션을 탑승하기 전 일정량의 혈액을 지불해야한다고 적혀있다.\n\n주의해서 사용한다면, 자유이용권보다 효율이 좋을지도 모르겠다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#1].result[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It might be unwise to lose so much blood here at the entrance.\n\nAfter a discussion with the Sinners, we decided to go with the Standard Pass, which does not require a payment of blood.\n\nThere's a disclaimer on the ticket: 'visitors must pay a certain amount of blood before participating in an attraction'.\n\nWe might be able to get more of our blood's worth, as long as we carefully choose which attraction we want to go for.
   PL: Oddawać tyle krwi na samym początku to chyba nie najlepszy pomysł?\n\nPo naradzie z Grzesznikami kupiliśmy bilet zwykły, za który nie trzeba płacić krwią.\n\nNa bilecie napisano jednak, że przed każdą atrakcją trzeba oddać określoną ilość krwi.\n\nJeśli będziemy z niego korzystać rozważnie, może wyjdzie korzystniej niż karnet bez limitu.

## Wydarzenie interaktywne [1070101]: 1070101 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

43. [Wydarzenie [1070101] — opis] 입구를 지나 라만차랜드 안으로 들어왔다.\n\n이 미로같은 놀이공원을 빠져나가려면, 어떤 구역으로 가는 것이 좋을까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We walked past the entrance and into La Manchaland.\n\nWhich Area should we visit first in order to escape this maze-like amusement park?
   PL: Minęliśmy wejście i znaleźliśmy się w La Manchalandzie.\n\nDo której strefy pójść, żeby wydostać się z tego wesołego miasteczka przypominającego labirynt?
44. [Wydarzenie [1070101] — opcja 1 — opcja wyboru] 판타지 블러드 슈팅에 도전한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#0].message
   limit: do 120 znaków
   EN: Participate in a game of Fantasy Blood-shooting.
   PL: Spróbować sił w Fantasy Blood-shooting.
45. [Wydarzenie [1070101] — opcja 1 — podpowiedź efektu] 전투 발생. 전투 클리어 시 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#0].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain an E.G.O Gift
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift
46. [Wydarzenie [1070101] — opcja 1 — wariant 1 — rezultat wyboru] 최대한 많은 혈귀를 해치우면, 나갈 수 있는 길이 열리지 않을까?\n\n몇몇 수감자의 의견에 따라 판타지 블러드 슈팅에 다시 도전해보기로 했다.\n\n마지막까지 클리어하신 모험가에게 승리의 증표를 드립니다!\n\n과거에 녹음된 듯한, 혈귀의 응원소리가 들려온다.\n\n한번 해보았으니, 이번에도 끝까지 깰 수 있겠지.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#0].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Maybe the way out will open if we defeat as many Bloodfiends as we can.\n\nSome Sinners suggested that we attempt the Fantasy Blood-shooting again.\n\n<i>To Adventurers who make it to the end of the attraction, we grant you a Token of Victory!</i>\n\nThrough the pre-recorded voiceline, a Bloodfiend cheers us on.\n\nWe've already done this once; I'm sure we can do it again.
   PL: Może jeśli ubijemy jak najwięcej Krwiopijców, otworzy się droga wyjścia?\n\nZa radą kilku Grzeszników postanowiliśmy jeszcze raz spróbować sił w Fantasy Blood-shooting.\n\n“Poszukiwacze przygód, którzy dotrą do samego końca, otrzymają Dowód Zwycięstwa!”\n\nSłychać doping Krwiopijcy, chyba nagrany dawno temu.\n\nRaz już nam się udało, więc i tym razem dojdziemy do końca.
47. [Wydarzenie [1070101] — opcja 2 — opcja wyboru] 고해소에 간다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#1].message
   limit: do 120 znaków
   EN: Head to the Confessional.
   PL: Iść do konfesjonału.
48. [Wydarzenie [1070101] — opcja 2 — podpowiedź efektu] 오만 판정 진행. 판정 성공 시 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Pride check. Pass to gain an E.G.O Gift.
   PL: Test (Pycha). Sukces: otrzymujesz E.G.O Gift
49. [Wydarzenie [1070101] — opcja 3 — opcja wyboru] 퍼레이드를 구경한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#2].message
   limit: do 120 znaków
   EN: Watch the Parade
   PL: Obejrzeć paradę.
50. [Wydarzenie [1070101] — opcja 3 — podpowiedź efektu] E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift
   PL: Otrzymujesz E.G.O Gift

## Wydarzenie interaktywne [1070103]: 1070103 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

51. [Wydarzenie [1070103] — opis] 지체할 것 없이 퍼레이드 구역으로 이동했다.\n\n행렬을 따라 앞으로 나아가다보면, 어디선가 나타난 혈귀가 말을 걸어온다.\n\n“퍼레이드를 배경으로 기념 사진 하나 어떠세요?”\n“약간의 혈액만 있으면, 이 순간을 영원히 남길 수 있어요!”\n\n어떻게 할까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We made it to the Parade Area without wasting any more time.\n\nAfter a while of walking along the Parade to the front, a Bloodfiend suddenly came up to us.\n\n"Why not take a commemorative pic with the Parade as the background?"\n"A little bit of blood, and you can remember this moment for-ever-and-ever!"\n\nWhat should we do?
   PL: Bez zwłoki przeszliśmy do strefy parady.\n\nGdy szliśmy za korowodem, nie wiadomo skąd pojawił się Krwiopijca i nas zagadnął.\n\n“Może pamiątkowe zdjęcie na tle parady?”\n“Wystarczy odrobina krwi, a ta chwila zostanie z wami na zawsze!”\n\nCo robimy?
52. [Wydarzenie [1070103] — opcja 1 — opcja wyboru] 피를 지불하고 사진을 찍는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#0].message
   limit: do 120 znaków
   EN: Pay with blood and get a commemorative picture taken.
   PL: Zapłacić krwią i zrobić zdjęcie.
53. [Wydarzenie [1070103] — opcja 1 — podpowiedź efektu] 일부 수감자 체력 감소. E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#0].messageDesc
   limit: do 120 znaków
   EN: Some Sinners lose HP. Gain an E.G.O Gift
   PL: HP niektórych Grzeszników spada. Otrzymujesz E.G.O Gift
54. [Wydarzenie [1070103] — opcja 1 — wariant 1 — rezultat wyboru] 몇몇 수감자들이 혈액을 지불하고 사진을 찍기로 했다.\n\n다 같이 사진을 찍기 위해 모여있으니, 돈키호테의 빈자리가 유독 크게 느껴진다.\n\n찰칵, 하는 소리와 함께 나온 사진을 받아들자, 퍼레이드의 행렬이 멀어지며 공간이 원래대로 돌아왔다.\n\n손에 쥔 사진도 어느새 사라지고, 혈귀들이 쓰던 가면만이 손에 남아있다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#0].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Some Sinners agreed to pay with blood for some pictures.\n\nI can't help but feel the pain of Don Quixote's absence now that we're standing all together for a group photo.\n\nWhen we received the photograph, which appeared after the flash, the Parade marched far, far away from us as the warped space returned to normal.\n\nThe photograph in my hands was gone, replaced with a Bloodfiend's mask.
   PL: Kilku Grzeszników postanowiło zapłacić krwią i zrobić sobie zdjęcie.\n\nGdy stanęliśmy razem do wspólnej fotografii, nieobecność Don Quixote dała się odczuć szczególnie mocno.\n\nRozległo się “pstryk”, a gdy wzięliśmy do rąk gotowe zdjęcie, korowód parady się oddalił, a przestrzeń wróciła do dawnego stanu.\n\nZdjęcie w dłoni gdzieś zniknęło, a została w niej tylko maska, jaką nosili Krwiopijcy.
55. [Wydarzenie [1070103] — opcja 2 — opcja wyboru] 이 곳에서 벗어난다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#1].message
   limit: do 120 znaków
   EN: Get out of here.
   PL: Wynieść się stąd.
56. [Wydarzenie [1070103] — opcja 2 — wariant 1 — rezultat wyboru] 사진을 찍으며 낭비할 시간은 없다.\n\n행렬을 벗어나 계속 앞으로 나아가기로 했다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's no time to waste on pictures.\n\nWe decided to continue walking past the Parade.
   PL: Nie ma czasu na zdjęcia.\n\nPostanowiliśmy odłączyć się od korowodu i iść dalej.

## Wydarzenie interaktywne [10702]: 10702 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

57. [Wydarzenie [10702] — opis] 거대한 격리실의 문이 보인다.\n\n미로를 빠져나가기 위해서는 저곳을 넘어가야할 것 같다.\n\n길 옆에 낯선 기계가 보인다.\n\n라만차랜드에서 이벤트 기간에 사용했던 경품 추첨기인 듯하다.\n\n약간의 혈액으로 유용한 상품을!\n\n화려한 글씨체로 홍보 문구가 쓰여있다.\n\n기계에서 무언가 도움이 될만한 것이 있지 않을까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We see a door to a giant containment chamber.\n\nWe're going to have to get through that to escape this maze.\n\nThere's an unfamiliar machine on the road to the chamber.\n\nIt must be a raffle machine La Manchaland used during event periods.\n\n<i>A little bit of blood for something very useful!</i>\n\nThere's an advertisement written in elaborate typography.\n\nMaybe we'll be able to find 'something very useful' in there?
   PL: Widać drzwi do olbrzymiej izolatki.\n\nŻeby wydostać się z labiryntu, chyba trzeba przez nie przejść.\n\nPrzy drodze stoi dziwna maszyna.\n\nTo chyba automat loteryjny, którego La Manchaland używał w czasie promocji.\n\n“Odrobina krwi za przydatną nagrodę!”\n\nTaki slogan wypisano zdobnymi literami.\n\nMoże w maszynie znajdzie się coś, co nam pomoże?
58. [Wydarzenie [10702] — opcja 1 — opcja wyboru] 피를 지불하고 경품 추첨에 도전한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#0].message
   limit: do 120 znaków
   EN: Pay with Blood to enter the raffle.
   PL: Zapłacić krwią i spróbować szczęścia w loterii.
59. [Wydarzenie [10702] — opcja 1 — podpowiedź efektu] 무작위 수감자 1명의 체력 감소. 일정 확률로 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#0].messageDesc
   limit: do 120 znaków
   EN: A random Sinner loses HP. Random chance to gain an E.G.O Gift
   PL: HP 1 losowego Grzesznika spada. Z pewną szansą otrzymujesz E.G.O Gift
60. [Wydarzenie [10702] — opcja 1 — wariant 1 — rezultat wyboru] 수감자가 피를 지불하자, 추첨기가 요란하게 작동을 시작했다.\n\n꽝입니다!\n\n어딘가 슬픈 음악과 함께 기계가 작동을 멈추고 조용해졌다.\n\n쉽게 뽑을 수 있는 경품은 아닌 모양이다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Sinner pays with their blood, the raffle machine begins to whir loudly.\n\n<i>You get... nothing!</i>\n\nWith a sad jingle, the machine comes to a slow stop before falling silent.\n\nThe chances of pulling what we want is probably pretty low.
   PL: Gdy Grzesznik zapłacił krwią, automat z hałasem ruszył.\n\n“Pudło!”\n\nPrzy jakiejś smętnej melodyjce maszyna zatrzymała się i ucichła.\n\nNagrody najwyraźniej nie wygrywa się tak łatwo.
61. [Wydarzenie [10702] — opcja 1 — wariant 2 — rezultat wyboru] 수감자가 피를 지불하자, 추첨기가 요란하게 작동을 시작했다.\n\n축하합니다!\n\n신나는 음악과 함께 기계에서 피로 이루어진 큐브 모양 결정이 나왔다.\n\n어딘가 쓸모가 있을지도.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#0].result[#1]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Sinner pays with their blood, the raffle machine begins to whir loudly.\n\n<i>YOU WIN! YOU WIN!</i>\n\nA loud, jolly jingle plays, and a cube-shaped crystal made of blood rolls out of the machine.\n\nIt might be useful for something.
   PL: Gdy Grzesznik zapłacił krwią, automat z hałasem ruszył.\n\n“Gratulacje!”\n\nPrzy skocznej melodyjce maszyna wypluła kryształ z krwi w kształcie sześcianu.\n\nMoże się do czegoś przyda.
62. [Wydarzenie [10702] — opcja 2 — opcja wyboru] 경품 추첨기를 부순다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#1].message
   limit: do 120 znaków
   EN: Destroy the raffle machine.
   PL: Rozbić automat loteryjny.
63. [Wydarzenie [10702] — opcja 2 — podpowiedź efektu] ...
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#1].messageDesc
   limit: do 120 znaków
   EN: ...
   PL: …
64. [Wydarzenie [10702] — opcja 2 — wariant 1 — rezultat wyboru] 주변에는 수감자들 말고 아무도 보이지 않는다.\n\n굳이 수감자들의 피를 지불해서 추첨기를 돌릴 필요가 있을까?\n\n문득 추첨기를 부숴서 경품을 가져가면 된다는 생각이 들었다.\n\n기계를 부수라고 지시하자, 몇몇 수감자들이 신나게 추첨기를 박살냈다.\n\n그러자 기계가 기이하게 왜곡되더니, 거대한 죄종이 나타났다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#1].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It wasn't like there was anyone around to stop us.\n\nWhy pay with Sinners' blood to activate this raffle machine?\n\nCan't we just crack the thing open and take the prize in there?\n\nI order the Sinners to break the machine, and some Sinners were all too happy to oblige.\n\nThe machine begins to warp into a bizarre shape—then a massive peccatulum appears before us.
   PL: Dookoła nie widać nikogo poza Grzesznikami.\n\nPo co płacić krwią Grzeszników, żeby uruchomić automat?\n\nNagle przyszło mi do głowy, że wystarczy go rozbić i zabrać nagrodę.\n\nGdy kazałem rozwalić maszynę, kilku Grzeszników z radością roztrzaskało automat.\n\nWtedy maszyna dziwacznie się wykrzywiła i pojawiło się olbrzymie Peccatulum.
65. [Wydarzenie [10702] — opcja 3 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#2].message
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Wydarzenie [10702] — opcja 3 — wariant 1 — rezultat wyboru] 우리에게 도움이 될만한 경품은 없을 것 같다.\n\n추첨기를 무시하고 계속 앞으로 나아가기로 했다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10702].options[#2].result[#0]
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I doubt there's anything that's useful for us in there.\n\nWe decided to ignore the raffle machine and keep moving forward.
   PL: Wątpię, żeby była tam jakaś przydatna dla nas nagroda.\n\nPostanowiliśmy zignorować automat i iść dalej.

## Wydarzenie interaktywne [1070201]: 1070201 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

67. [Wydarzenie [1070201] — opis] 약간의 혈액으로는 유용한 상품을 얻지 못했다.\n\n홍보 문구가 거짓말을 하고 있는 걸까?\n\n단순히 운이 좋지 않았던 걸지도 모른다.\n\n어떻게 할까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A little bit of blood didn't give us anything.\n\nIs the advertisement text lying to us?\n\nOr maybe we were just unlucky.\n\nWhat should we do?
   PL: Za odrobinę krwi nie dostaliśmy żadnej przydatnej nagrody.\n\nCzyżby slogan kłamał?\n\nA może po prostu nie mieliśmy szczęścia.\n\nCo robimy?
68. [Wydarzenie [1070201] — opcja 1 — opcja wyboru] 피를 지불하고 경품 추첨에 도전한다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#0].message
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Wydarzenie [1070201] — opcja 1 — podpowiedź efektu] 무작위 수감자 1명의 체력 감소. 일정 확률로 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#0].messageDesc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Wydarzenie [1070201] — opcja 1 — wariant 1 — rezultat wyboru] 수감자가 피를 지불하자, 추첨기가 요란하게 작동을 시작했다.\n\n꽝입니다!\n\n어딘가 슬픈 음악과 함께 기계가 작동을 멈추고 조용해졌다.\n\n쉽게 뽑을 수 있는 경품은 아닌 모양이다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#0].result[#0]
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Wydarzenie [1070201] — opcja 1 — wariant 2 — rezultat wyboru] 수감자가 피를 지불하자, 추첨기가 요란하게 작동을 시작했다.\n\n축하합니다!\n\n신나는 음악과 함께 기계에서 피로 이루어진 큐브 모양 결정이 나왔다.\n\n어딘가 쓸모가 있을지도.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#0].result[#1]
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Wydarzenie [1070201] — opcja 2 — opcja wyboru] 경품 추첨기를 부순다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#1].message
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Wydarzenie [1070201] — opcja 2 — podpowiedź efektu] ...
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#1].messageDesc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Wydarzenie [1070201] — opcja 2 — wariant 1 — rezultat wyboru] 주변에는 수감자들 말고 아무도 보이지 않는다.\n\n굳이 수감자들의 피를 지불해서 추첨기를 돌릴 필요가 있을까?\n\n문득 추첨기를 부숴서 경품을 가져가면 된다는 생각이 들었다.\n\n기계를 부수라고 지시하자, 몇몇 수감자들이 신나게 추첨기를 박살냈다.\n\n그러자 기계가 기이하게 왜곡되더니, 거대한 죄종이 나타났다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#1].result[#0]
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Wydarzenie [1070201] — opcja 3 — opcja wyboru] 벗어난다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#2].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść.
76. [Wydarzenie [1070201] — opcja 3 — wariant 1 — rezultat wyboru] 우리에게 도움이 될만한 경품은 없을 것 같다.\n\n추첨기를 무시하고 계속 앞으로 나아가기로 했다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#2].result[#0]
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10703]: 10703 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

77. [Wydarzenie [10703] — opis] “기사와 그 종자가 대단한 모험을 떠난 사이.”\n\n“그들의 가족은 주어진 식사나 하며 쓸쓸한 시간을 보냈습니다.”\n\n“그 기다림에 가치가 있었는지는 모르겠지만요.”\n\n냉소적인 내레이션이 어디선가 들려온다.\n\n수감자들의 앞에 그 가족들이 먹던 음식이 남아있다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10703].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "While the noble Knight and his Squire was on their most wonderful adventure..."\n\n"The rest of their Family waited, chewing slowly on what subsistence they were availed."\n\n"Though it is unclear whether all that waiting was worth it."\n\nA sarcastic, disembodied narration echoes from somewhere.\n\nBefore the Sinners, the 'subsistence' that the Family was eating appeared.
   PL: “Gdy rycerz i jego giermek wyruszyli na wielką przygodę…”\n\n“ich rodzina spędzała samotne dni, jedząc to, co jej dano.”\n\n“Choć nie wiadomo, czy to czekanie było coś warte.”\n\nSkądś dobiega cyniczna narracja.\n\nPrzed Grzesznikami zostało jedzenie, które jadła tamta rodzina.
78. [Wydarzenie [10703] — opcja 1 — opcja wyboru] 혈액바를 먹는다. (맛이 없다.)
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10703].options[#0].message
   limit: do 120 znaków
   EN: Eat the hemobar. (It is flavorless.)
   PL: Zjeść batonik z krwi. (Jest bez smaku.)
79. [Wydarzenie [10703] — opcja 2 — opcja wyboru] 그만 둔다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10703].options[#1].message
   limit: do 120 znaków
   EN: Leave it.
   PL: Dać spokój.
80. [Wydarzenie [10703] — opcja 2 — wariant 1 — rezultat wyboru] 먹지 않고 주변을 둘러보고 있자, 공간이 일렁이며 길이 열렸다.\n\n쉴 틈은 없다. 계속 나아가자.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10703].options[#1].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We waited for a while, refusing to eat that thing. The space around us warped and twisted, before opening a path ahead.\n\nThere's no time to rest. Let's keep moving.
   PL: Nie jedliśmy, tylko rozglądaliśmy się dookoła, aż przestrzeń zafalowała i otworzyła się droga.\n\nNie ma czasu na odpoczynek. Idziemy dalej.

## Wydarzenie interaktywne [1070301]: 1070301 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

81. [Wydarzenie [1070301] — opis] “그들은 허겁지겁 음식을 먹어 치웠습니다. 딱딱하고, 맛도 없는 그 음식을요.”\n\n“하지만 그런 것으로 채워질 허기가 아니겠죠.”\n\n“그 허전함을 참지 못하고 그들은 다시 음식을 손에 쥐었습니다.”\n\n“계속 먹으면 그 허기가 해소될 것처럼.”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070301].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "They gobble down on that dry, flavorless 'food'."\n\n"But their hunger is not the kind to be sated by such supplements."\n\n"Unable to bear that hollow feeling, they tried to eat more of that food."\n\n"As though they were trying to convince themselves that gorging on that thing would free them from this starvation."
   PL: “Zjedli wszystko łapczywie. To twarde jedzenie bez smaku.”\n\n“Ale nie takiego głodu się tym zaspokoi.”\n\n“Nie mogąc znieść tej pustki, znów sięgnęli po jedzenie.”\n\n“Jakby głód miał minąć, jeśli tylko będą dalej jeść.”
82. [Wydarzenie [1070301] — opcja 1 — opcja wyboru] 혈액바를 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070301].options[#0].message
   limit: do 120 znaków
   EN: Eat the hemobar.
   PL: Zjeść batonik z krwi.
83. [Wydarzenie [1070301] — opcja 2 — opcja wyboru] 혈액바를 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070301].options[#1].message
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Wydarzenie [1070301] — opcja 3 — opcja wyboru] 그만 둔다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070301].options[#2].message
   limit: do 120 znaków
   EN: Stop eating.
   PL: Dać spokój.
85. [Wydarzenie [1070301] — opcja 3 — wariant 1 — rezultat wyboru] 먹지 않고 주변을 둘러보고 있자, 공간이 일렁이며 길이 열렸다.\n\n쉴 틈은 없다. 계속 나아가자.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070301].options[#2].result[#0]
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [1070302]: 1070302 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

86. [Wydarzenie [1070302] — opis] “그들은 이번에도 음식을 모두 먹어 치웠습니다.”\n\n“먹고, 또 먹고, 입안이 가득 찰 때까지 음식을 쑤셔 넣었죠.”\n\n“그런데 안타깝게도… 그들은 여전히 배가 고팠습니다.”\n\n“어리석은 가족들은 또다시… 그 맛없는 음식을 양껏 앞에 늘어놓고 있네요.”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Once again, they gobbled up the food."\n\n"They ate, and ate, and ate until they could no longer stuff any more of it into their mouths."\n\n"But oh, how unfortunate... They were <i>still hungry</i>."\n\n"The Family once again witlessly begins to set their table with that flavorless food."
   PL: “I tym razem zjedli wszystko do ostatniego kęsa.”\n\n“Jedli i jedli, wpychając jedzenie, aż mieli pełne usta.”\n\n“Ale niestety… nadal byli głodni.”\n\n“Głupia rodzina znów… zastawia przed sobą stół tym jedzeniem bez smaku.”
87. [Wydarzenie [1070302] — opcja 1 — opcja wyboru] 혈액바 10개를 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#0].message
   limit: do 120 znaków
   EN: Eat ten hemobars.
   PL: Zjeść 10 batoników z krwi.
88. [Wydarzenie [1070302] — opcja 1 — podpowiedź efektu] 주의) 계속 먹을 경우 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#0].messageDesc
   limit: do 120 znaków
   EN: WARNING) Continuing to eat will result in gaining an E.G.O Gift with a downside
   PL: Uwaga: jeśli będziesz dalej jeść, otrzymasz E.G.O Gift z karą
89. [Wydarzenie [1070302] — opcja 2 — opcja wyboru] 혈액바 10개를 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#1].message
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Wydarzenie [1070302] — opcja 2 — podpowiedź efektu] 주의) 계속 먹을 경우 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#1].messageDesc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Wydarzenie [1070302] — opcja 3 — opcja wyboru] 혈액바 10개를 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#2].message
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Wydarzenie [1070302] — opcja 3 — podpowiedź efektu] 주의) 계속 먹을 경우 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#2].messageDesc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Wydarzenie [1070302] — opcja 4 — opcja wyboru] 그만 둔다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#3].message
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Wydarzenie [1070302] — opcja 4 — wariant 1 — rezultat wyboru] 먹지 않고 주변을 둘러보고 있자, 공간이 일렁이며 길이 열렸다.\n\n쉴 틈은 없다. 계속 나아가자.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#3].result[#0]
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [1070303]: 1070303 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

95. [Wydarzenie [1070303] — opis] “여전히 순진한 그들은 많이 먹지 못해서 배고프다고 생각하는 모양입니다.”\n\n“언제까지 무의미한 식사를 반복할지… 지켜보도록 하죠.”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "It seems that they, in their endless naïveté, still believe that they simply haven't eaten enough food."\n\n"Let's see how long this... meaningless banquet lasts."
   PL: “Wciąż naiwni, chyba sądzą, że są głodni, bo zjedli za mało.”\n\n“Popatrzmy… jak długo jeszcze będą powtarzać ten bezsensowny posiłek.”
96. [Wydarzenie [1070303] — opcja 1 — opcja wyboru] 혈액바를 계속 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#0].message
   limit: do 120 znaków
   EN: Keep eating the hemobars.
   PL: Dalej jeść batoniki z krwi.
97. [Wydarzenie [1070303] — opcja 1 — podpowiedź efektu] 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift with downsides
   PL: Otrzymujesz E.G.O Gift z karą
98. [Wydarzenie [1070303] — opcja 1 — wariant 1 — rezultat wyboru] “가족들은 먹고, 또 먹으며 간절히 바랐습니다.”\n\n“더 이상 배고프지 않기를.”\n\n“그 다음에는 기대를 품었죠.”\n\n“기사와 그 종자가 돌아오면 이 배고픔이 해소되지 않을까.”\n\n“당연히 그들이 돌아온다해도 허기는 채워지지 않을 겁니다.”\n\n“영원히.”\n\n내레이션이 끝나자, 끝없는 허기가 전해져 온다.\n\n모든 수감자가 굶주림을 느끼는 듯, 힘들어하는 모습이다.\n\n하지만 배를 채우고 갈 시간도 없이 길이 열렸다.\n\n이번에도 앞으로 나아가는 수밖에.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#0].result[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The family ate, and ate, and ate in that desperate wish."\n\n"That this painful hunger might go away."\n\n"What came next was an anticipation, of sorts."\n\n"That maybe, just maybe, this hunger might go away once the Knight and his Squire returns from their adventure."\n\n"But it won't go away."\n\n"It never will."\n\nWe begin to feel a sudden, bottomless hunger once the narration ends.\n\nEvery Sinner lurches over from hunger so intense that it became pain.\n\nBut the path opens, without any time for us to fill our stomachs.\n\nNo choice but to keep moving, I suppose.
   PL: “Rodzina jadła i jadła, gorąco pragnąc jednego.”\n\n“Żeby głód wreszcie minął.”\n\n“A potem zaczęła wyczekiwać.”\n\n“Może głód minie, gdy wrócą rycerz i jego giermek?”\n\n“Oczywiście nawet gdy wrócą, głodu nic nie zaspokoi.”\n\n“Nigdy.”\n\nGdy narracja milknie, ogarnia nas bezdenny głód.\n\nWszyscy Grzesznicy zdają się cierpieć z łaknienia.\n\nAle droga się otworzyła, a nie mamy czasu, żeby się najeść.\n\nI tym razem nie pozostaje nic innego, jak iść naprzód.
99. [Wydarzenie [1070303] — opcja 2 — opcja wyboru] 혈액바를 계속 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#1].message
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Wydarzenie [1070303] — opcja 2 — podpowiedź efektu] 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#1].messageDesc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Wydarzenie [1070303] — opcja 2 — wariant 1 — rezultat wyboru] “가족들은 먹고, 또 먹으며 간절히 바랐습니다.”\n\n“더 이상 배고프지 않기를.”\n\n“그 다음에는 기대를 품었죠.”\n\n“기사와 그 종자가 돌아오면 이 배고픔이 해소되지 않을까.”\n\n“당연히 그들이 돌아온다해도 허기는 채워지지 않을 겁니다.”\n\n“영원히.”\n\n내레이션이 끝나자, 끝없는 허기가 전해져 온다.\n\n모든 수감자가 굶주림을 느끼는 듯, 힘들어하는 모습이다.\n\n하지만 배를 채우고 갈 시간도 없이 길이 열렸다.\n\n이번에도 앞으로 나아가는 수밖에.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#1].result[#0]
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Wydarzenie [1070303] — opcja 3 — opcja wyboru] 혈액바를 계속 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#2].message
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Wydarzenie [1070303] — opcja 3 — podpowiedź efektu] 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#2].messageDesc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Wydarzenie [1070303] — opcja 3 — wariant 1 — rezultat wyboru] “가족들은 먹고, 또 먹으며 간절히 바랐습니다.”\n\n“더 이상 배고프지 않기를.”\n\n“그 다음에는 기대를 품었죠.”\n\n“기사와 그 종자가 돌아오면 이 배고픔이 해소되지 않을까.”\n\n“당연히 그들이 돌아온다해도 허기는 채워지지 않을 겁니다.”\n\n“영원히.”\n\n내레이션이 끝나자, 끝없는 허기가 전해져 온다.\n\n모든 수감자가 굶주림을 느끼는 듯, 힘들어하는 모습이다.\n\n하지만 배를 채우고 갈 시간도 없이 길이 열렸다.\n\n이번에도 앞으로 나아가는 수밖에.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#2].result[#0]
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Wydarzenie [1070303] — opcja 4 — opcja wyboru] 혈액바를 계속 먹는다.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#3].message
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Wydarzenie [1070303] — opcja 4 — podpowiedź efektu] 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#3].messageDesc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Wydarzenie [1070303] — opcja 4 — wariant 1 — rezultat wyboru] “가족들은 먹고, 또 먹으며 간절히 바랐습니다.”\n\n“더 이상 배고프지 않기를.”\n\n“그 다음에는 기대를 품었죠.”\n\n“기사와 그 종자가 돌아오면 이 배고픔이 해소되지 않을까.”\n\n“당연히 그들이 돌아온다해도 허기는 채워지지 않을 겁니다.”\n\n“영원히.”\n\n내레이션이 끝나자, 끝없는 허기가 전해져 온다.\n\n모든 수감자가 굶주림을 느끼는 듯, 힘들어하는 모습이다.\n\n하지만 배를 채우고 갈 시간도 없이 길이 열렸다.\n\n이번에도 앞으로 나아가는 수밖에.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#3].result[#0]
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10704]: 10704 (ActionEvents-a1c7p3)
- plik gry: `ActionEvents-a1c7p3.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

108. [Wydarzenie [10704] — opis] 뾰족한 가시덤불이 길을 막아서고 있다.\n\n”기사와 종자의 모험은 오랫동안 계속 이어졌습니다.”\n\n”그들은 다양하고 많은 모험을 즐겼죠.”\n\n”그 중 어떤 모험이 가장 흥미로웠나요?”\n\n내레이션이 들려온다.\n\n어떤 대답을 해야할까?
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A mass of brambles, its thorns sharp, stands in our way.\n\n"The Knight and the Squire adventured together for a long, long time."\n\n"They enjoyed so many adventures together."\n\n"Which one of them was the most interesting?"\n\nThe narration, again.\n\nWhat should we say?
   PL: Drogę zagradzają kolczaste ciernie.\n\n“Przygody rycerza i giermka trwały długo, bardzo długo.”\n\n“Przeżyli ich mnóstwo, najróżniejszych.”\n\n“Która z nich była najciekawsza?”\n\nDobiega mnie narracja.\n\nCo odpowiedzieć?
109. [Wydarzenie [10704] — opcja 1 — opcja wyboru] 당연히 거대한 거인들과 승부를 벌인 일이지
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#0].message
   limit: do 120 znaków
   EN: Forsooth, 'twas the battle against the mountainous giants
   PL: Wszak bój z ogromnymi olbrzymami, rzecz jasna
110. [Wydarzenie [10704] — opcja 1 — podpowiedź efektu] 분노, 오만 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain Wrath and Pride E.G.O resources
   PL: Otrzymujesz zasoby E.G.O: Gniew i Pycha
111. [Wydarzenie [10704] — opcja 1 — wariant 1 — rezultat wyboru] “기사와 종자는 먼옛날 거인들과 치열한 승부를 벌였습니다.”\n\n”재미없게도… 모든 승부는 기사의 승리로 끝이 났죠.”\n\n”다음에는 어떤 모험이 기다리고 있을까요?”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A long, long time ago, the Knight and the Squire warred against the giants."\n\n"But it wasn't very exciting, as it always ended with the Knight's victory."\n\n"What other adventure awaits, one must wonder."
   PL: “Dawno, dawno temu rycerz i giermek stoczyli zacięty bój z olbrzymami.”\n\n“Nudy… Każde starcie kończyło się zwycięstwem rycerza.”\n\n“Jaka przygoda czeka ich teraz?”
112. [Wydarzenie [10704] — opcja 2 — opcja wyboru] 곤경에 처한 마을을 구해준 일이라네
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#1].message
   limit: do 120 znaków
   EN: 'Twas the deliverance of a troubled village from evil, verily
   PL: Ocalenie wioski w potrzebie, ot co
113. [Wydarzenie [10704] — opcja 2 — podpowiedź efektu] 색욕, 탐식 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain Lust and Gluttony E.G.O resources
   PL: Otrzymujesz zasoby E.G.O: Żądza i Obżarstwo
114. [Wydarzenie [10704] — opcja 2 — wariant 1 — rezultat wyboru] “기사와 종자는 곤경에 처한 마을을 구해냈습니다.”\n\n”힘을 숨기고 있는 그들에겐 너무나 손쉬운 일이었죠.”\n\n”다음에는 어떤 모험이 기다리고 있을까요?”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#1].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The Knight and the Squire rescued the troubled village."\n\n"It was so, so easy for them, as they were two mighty beings hiding their true strengths."\n\n"What other adventure awaits, one must wonder."
   PL: “Rycerz i giermek ocalili wioskę w potrzebie.”\n\n“Dla nich, ukrywających swoją siłę, było to aż nazbyt łatwe.”\n\n“Jaka przygoda czeka ich teraz?”
115. [Wydarzenie [10704] — opcja 3 — opcja wyboru] 맘브리노 투구를 얻은 일이지
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#2].message
   limit: do 120 znaków
   EN: Indeed, 'twas the adventure for the helm of Mambrino
   PL: Zdobycie hełmu Mambryna, ma się rozumieć
116. [Wydarzenie [10704] — opcja 3 — podpowiedź efektu] 우울, 질투 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain Gloom and Envy E.G.O resources
   PL: Otrzymujesz zasoby E.G.O: Przygnębienie i Zazdrość
117. [Wydarzenie [10704] — opcja 3 — wariant 1 — rezultat wyboru] “기사와 종자는 힘겨운 여정 끝에 위대한 맘브리노 투구를 얻었습니다.”\n\n”그 투구가 어떤 힘을 가지고 있는지는 꿈에도 모른 채 말이죠.”\n\n”다음에는 어떤 모험이 기다리고 있을까요?”
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#2].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "After a long, trying journey, the Knight and the Squire claimed the great helm of Mambrino as their own."\n\n"Clueless about the helm's true powers."\n\n"What other adventure awaits, one must wonder."
   PL: “Po trudnej wędrówce rycerz i giermek zdobyli wielki hełm Mambryna.”\n\n“Nie śniąc nawet, jaką moc ów hełm skrywa.”\n\n“Jaka przygoda czeka ich teraz?”

## Wydarzenie interaktywne [10801]: 막힌길_뚫기 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

118. [Wydarzenie [10801] — nazwa] 막힌길_뚫기
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10801].name
   limit: do 40 znaków
   EN: 막힌길_뚫기
   PL: Przebicie_zablokowanej_drogi
119. [Wydarzenie [10801] — opis] 낡은 벽이 길을 막고 있다.\n출입증을 발급해 준다는 문구가 적힌 장치와 다이얼이 눈에 띈다.\n\n‘아무래도 쉽게 지나가는 걸 바라지 않는 모양이야.’\n‘이런 기관 장치에 조예가 있는 사람 있나? 나는 이런 쪽엔 영…’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10801].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A dilapidated wall blocks our path.\nThere's a device on it with a label that says "Pick up your entry cards here". Next to it is a dial of sorts.\n\n'Looks like they won't let us through so easily.'\n'Is anyone particularly good with these devices? I can't seem to figure it out...'
   PL: Drogę zagradza stara ściana.\nW oczy rzuca się urządzenie z napisem, że wydaje przepustki, i pokrętło.\n\n“Najwyraźniej nie chcą, żebyśmy łatwo przeszli.”\n“Zna się ktoś na takich mechanizmach? Ja w tych sprawach jakoś…”
120. [Wydarzenie [10801] — opcja 1 — opcja wyboru] 장치를 조작한다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10801].options[#0].message
   limit: do 120 znaków
   EN: Interface with the device.
   PL: Pomajstrować przy urządzeniu.

## Wydarzenie interaktywne [10802]: 부적_떼기 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

121. [Wydarzenie [10802] — nazwa] 부적_떼기
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10802].name
   limit: do 40 znaków
   EN: 부적_떼기
   PL: Zdejmowanie_talizmanów
122. [Wydarzenie [10802] — opis] 금이 간 벽에 부적이 잔뜩 붙어있다.\n\n갈라진 틈새 너머로 바람이 불어온다.\n\n‘뒤에도 공간이 있는 모양인데요.’\n\n길을 지나갈 방법이 있을까?\n\n수감자들이 흩어져 살펴보니, 다른 부적들과 색이 다른 몇몇 부적이 붙어있는 구역을 찾을 수 있었다.\n\n‘아~ 각 방위에 맞는 색이 붙어있나 보네요~’\n‘아무래도 부적을 순서대로 떼어내어야 하는 구조인 것 같아.’\n\n부적을 떼어볼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10802].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are several talismans glued to the wall.\n\nI can feel the wind blowing through the barely visible cracks on the wall.\n\n'Seems like there's something on the other side.'\n\nMaybe there's a hidden passageway here?\n\nThe Sinners take a moment to investigate the room, and find a wall with conspicuously arranged talismans of different colors.\n\n'Ohh~ These must be colors that match each of the cardinal directions~'\n'Looks like we'll have to peel these talismans in the correct order.'\n\nShould we try peeling the talismans?
   PL: Popękana ściana jest cała oklejona talizmanami.\n\nPrzez szczeliny wieje wiatr.\n\n“Chyba jest za nią jakieś pomieszczenie.”\n\nCzy da się tędy jakoś przejść?\n\nGrzesznicy rozeszli się, żeby wszystko obejrzeć, i znaleźli fragment ściany z kilkoma talizmanami w innych kolorach niż reszta.\n\n“Ach~ Chyba każdy kolor odpowiada stronie świata~”\n“Wygląda na to, że talizmany trzeba zdejmować w określonej kolejności.”\n\nZdjąć talizmany?
123. [Wydarzenie [10802] — opcja 1 — opcja wyboru] 부적을 떼보자
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10802].options[#0].message
   limit: do 120 znaków
   EN: Let's try peeling a talisman.
   PL: Zdejmijmy talizman

## Wydarzenie interaktywne [1080201]: 부적_떼기_북 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

124. [Wydarzenie [1080201] — nazwa] 부적_떼기_북
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].name
   limit: do 40 znaków
   EN: 부적_떼기_북
   PL: Zdejmowanie_talizmanów_północ
125. [Wydarzenie [1080201] — opis] 서쪽 벽에 붙은 파란 부적에 무언가 표시되어 있다.\n\n아무래도 이곳부터 부적을 떼어내라는 뜻으로 보인다.\n\n부적을 떼어내자, 벽이 흔들리기 시작했다.\n\n다음은 어디에 있는 부적을 떼어낼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's something written on the blue talisman to the West.\n\nLooks like they're indicating that this is the first talisman to be removed.\n\nWhen I remove the talisman, the walls begin to shake.\n\nWhich one should I remove next?
   PL: Na niebieskim talizmanie na zachodniej ścianie coś zaznaczono.\n\nChyba to znak, że od niego trzeba zacząć.\n\nGdy go zdjęliśmy, ściana zaczęła drżeć.\n\nKtóry talizman zdjąć teraz?
126. [Wydarzenie [1080201] — opcja 1 — opcja wyboru] 중앙
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#0].message
   limit: do 120 znaków
   EN: Center
   PL: Środek
127. [Wydarzenie [1080201] — opcja 1 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#0].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The walls stop shaking, but something feels off.\n\nAnd right on cue, the host's vibrant voice begins blasting from the speakers.\n\n'Contestants who failed the puzzle should be punished, don't you think?'\n\nThere was a sound of wooden things clattering...\nAnd some doors swing open as wooden dummies rush out.
   PL: Drżenie ściany nagle ustało.\n\nWraz ze złym przeczuciem z głośników rozległ się donośny głos prowadzącego.\n\n“Uczestnicy, którzy nie rozwiązali zagadki, zasługują na karę, prawda?”\n\nRozległ się stukot drewna…\nKilka zamkniętych drzwi otworzyło się i rzuciły się na nas drewniane manekiny.
128. [Wydarzenie [1080201] — opcja 2 — opcja wyboru] 동쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#1].message
   limit: do 120 znaków
   EN: East
   PL: Wschód
129. [Wydarzenie [1080201] — opcja 2 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#1].result[#0]
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Wydarzenie [1080201] — opcja 3 — opcja wyboru] 남쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#2].message
   limit: do 120 znaków
   EN: South
   PL: Południe
131. [Wydarzenie [1080201] — opcja 3 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#2].result[#0]
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Wydarzenie [1080201] — opcja 4 — opcja wyboru] 북쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080201].options[#3].message
   limit: do 120 znaków
   EN: North
   PL: Północ

## Wydarzenie interaktywne [1080202]: 부적_떼기_중앙 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

133. [Wydarzenie [1080202] — nazwa] 부적_떼기_중앙
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].name
   limit: do 40 znaków
   EN: 부적_떼기_중앙
   PL: Zdejmowanie_talizmanów_środek
134. [Wydarzenie [1080202] — opis] 북쪽 벽에 붙은 빨간 부적을 떼어냈다.\n\n벽의 흔들림이 더욱 심해지고 있다.\n\n다음은 어디를 떼어낼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I remove the red talisman in the North.\n\nThe walls are now shaking with greater intensity.\n\nWhich one should we peel next?
   PL: Zdjąłem czerwony talizman z północnej ściany.\n\nŚciana drży coraz mocniej.\n\nKtóry zdjąć teraz?
135. [Wydarzenie [1080202] — opcja 1 — opcja wyboru] 중앙
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].options[#0].message
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Wydarzenie [1080202] — opcja 2 — opcja wyboru] 동쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].options[#1].message
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Wydarzenie [1080202] — opcja 2 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].options[#1].result[#0]
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Wydarzenie [1080202] — opcja 3 — opcja wyboru] 남쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].options[#2].message
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Wydarzenie [1080202] — opcja 3 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080202].options[#2].result[#0]
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [1080203]: 부적_떼기_서 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

140. [Wydarzenie [1080203] — nazwa] 부적_떼기_서
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080203].name
   limit: do 40 znaków
   EN: 부적_떼기_서
   PL: Zdejmowanie_talizmanów_zachód
141. [Wydarzenie [1080203] — opis] 중앙 벽에 붙은 노란 부적을 떼어냈다.\n\n벽의 흔들림이 더욱 심해지고 있다.\n\n다음은 어디를 떼어낼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080203].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I remove the yellow talisman in the center.\n\nThe walls are now shaking with greater intensity.\n\nWhich one should we peel next?
   PL: Zdjąłem żółty talizman ze środkowej ściany.\n\nŚciana drży coraz mocniej.\n\nKtóry zdjąć teraz?
142. [Wydarzenie [1080203] — opcja 1 — opcja wyboru] 동쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080203].options[#0].message
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Wydarzenie [1080203] — opcja 2 — opcja wyboru] 남쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080203].options[#1].message
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Wydarzenie [1080203] — opcja 2 — wariant 1 — rezultat wyboru] 벽에서 느껴지던 흔들림이 일순 멈췄다.\n\n불길한 예감과 함께 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼졌다.\n\n‘퍼즐을 제대로 풀지 못한 참가자에게는 벌칙이 필요하겠죠?’\n\n달그락거리는 나무 부딪히는 소리 들리고…\n닫혀있던 몇몇 문들이 열리며, 안에 있던 목인들이 달려들기 시작했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080203].options[#1].result[#0]
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [1080204]: 부적_떼기_끝 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

145. [Wydarzenie [1080204] — nazwa] 부적_떼기_끝
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080204].name
   limit: do 40 znaków
   EN: 부적_떼기_끝
   PL: Zdejmowanie_talizmanów_koniec
146. [Wydarzenie [1080204] — opis] 동쪽 벽에 붙은 흰 부적을 떼어냈다.\n\n벽이 무너질 듯이 흔들린다.\n\n이제 떼어낼 부적은 하나뿐이다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080204].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I remove the white talisman in the East.\n\nThe walls are shaking like they're about to crumble any minute.\n\nThere's just one more talisman to peel.
   PL: Zdjąłem biały talizman ze wschodniej ściany.\n\nŚciana trzęsie się, jakby miała zaraz runąć.\n\nZostał już tylko jeden talizman.
147. [Wydarzenie [1080204] — opcja 1 — opcja wyboru] 남쪽
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080204].options[#0].message
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Wydarzenie [1080204] — opcja 1 — wariant 1 — rezultat wyboru] 벽이 무너지며 새로운 길이 나타났다.\n\n무너진 잔해 사이엔 반짝이는 동전 몇 개가 떨어져 있다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080204].options[#0].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The wall crumbles, opening a new path forward.\n\nI find some twinkling coins strewn about the debris.
   PL: Ściana runęła i otworzyła się nowa droga.\n\nMiędzy gruzami leży kilka błyszczących monet.

## Wydarzenie interaktywne [10803]: 붉은_출입증_획득_전투 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

149. [Wydarzenie [10803] — nazwa] 붉은_출입증_획득_전투
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].name
   limit: do 40 znaków
   EN: 붉은_출입증_획득_전투
   PL: Czerwona_przepustka_zdobycie_walka
150. [Wydarzenie [10803] — opis] ‘크흠. 너희 그 가보옥과 그 세가… 맞지?’\n\n‘내가 말이야. 벽이 갑자기 올라오는 바람에 세력이랑 좀 떨어졌거든.’\n\n‘날 쫓아온 이 녀석들로는 도통 앞으로 가기가 힘들어서…’\n\n‘그래서 말인데 세력들이 있는 장소를 찾아줄 수 있나?’\n\n‘찾아준다면, 내가 가주가 되었을 때 잘 봐줄 수도 있어.’\n\n‘뭐해? 빨리 방법을 찾아서 나한테 알려줘야지.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ahem. You must be Jia Baoyu... and his clan, right?'\n\n'I, uh... got separated from my faction when the walls suddenly burst from the ground.'\n\n'Some are still with me, but I don't think I'll get very far like this...'\n\n'Can you help me find where the rest of my faction is?'\n\n'Hey, if you help me out today, I'll look out for you when I become the Family Hierarch.'\n\n'C'mon, man. Help me out!'
   PL: “Ehem. Wy to ten Jia Baoyu i jego klan… zgadza się?”\n\n“Bo widzicie, przez te ściany, co nagle wyrosły, odłączyłem się od swoich.”\n\n“Z tymi, co za mną przylecieli, nijak nie mogę się przebić dalej…”\n\n“No więc może znajdziecie, gdzie są moi ludzie?”\n\n“Jak znajdziecie, to kiedy zostanę głową rodu, może przymknę na was oko.”\n\n“Co tak stoicie? Szybko znajdźcie sposób i dajcie mi znać.”
151. [Wydarzenie [10803] — opcja 1 — opcja wyboru] 출입증을 준다.\n<size=75%><color=#a16a3b>낡은 출입증 카드 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#0].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Hand over the Entry Card.\n<size=75%><color=#a16a3b>Choice unlocked with the 'Worn Entry Card'</color></size>
   PL: Dać mu przepustkę.\n<size=75%><color=#a16a3b>Dostępne, gdy masz zużytą kartę przepustki</color></size>
152. [Wydarzenie [10803] — opcja 1 — podpowiedź efektu] 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an Artifact
   PL: Otrzymujesz artefakt
153. [Wydarzenie [10803] — opcja 1 — wariant 1 — rezultat wyboru] 꽤 짜증 나는 후보자지만…\n\n앞으로 몇 명의 후보자를 만날지 모르는 지금, 굳이 적대적이지 않은 수감자와 드잡이질할 필요는 없을 것 같다.\n\n대신 이미 사용한 출입 카드를 후보자에게 건네주었다.\n\n‘우리도 이거 비슷한 걸 가지고 있긴 한데… 영 쓸모가 없었단 말이지.’\n\n‘이건 좀 쓸만했으면 좋겠네. 뭐… 그렇게 됐으니 이 요상한 카드는 너희가 알아서 처리해.’\n\n‘그리고 다른 후보자한테서 이런 환을 주웠는데… 수상쩍어서 쓸 곳도 없고… 이것도 너희 가져라.’\n\n‘그럼 이만. 다음에 만나면 봐주지 않을 테니 조심하라고.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#0].result[#0]
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This guy is pretty annoying...\n\nBut we don't have any reason to pick a fight with him when we don't know how many fights we've got ahead of us. It's not like he's being aggressive.\n\nInstead of starting a fight, I hand him the used entry card.\n\n'We also picked up something like that, but... it turned out to be pretty useless.'\n\n'Here's hoping this one'll be better. Well... I guess I'll exchange your card for mine. Toss it or keep it, up to you.'\n\n'Oh, also... I picked up this weird Bolus from another candidate. Seemed a bit fishy to me, so... I guess I'll let you take care of it.'\n\n'Well, that's all. Hey, I won't go so easy on you the next time we meet, so watch yourself.'
   PL: Kandydat jest dość irytujący, ale…\n\nSkoro nie wiadomo, ilu jeszcze kandydatów spotkamy, nie ma po co szarpać się z kimś, kto nie jest wrogo nastawiony.\n\nZamiast tego dałem mu zużytą już kartę przepustki.\n\n“My też mamy coś podobnego… tylko że na nic się nie przydało.”\n\n“Oby ta była coś warta. No… skoro tak wyszło, tę dziwaczną kartę bierzcie wy i róbcie z nią, co chcecie.”\n\n“A od innego kandydata zgarnąłem taką pigułkę… podejrzana, nie mam jej do czego użyć… ją też weźcie.”\n\n“No to na razie. Następnym razem nie odpuszczę, więc uważajcie.”
154. [Wydarzenie [10803] — opcja 2 — opcja wyboru] 처치해서 동전을 뺏는다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#1].message
   limit: do 120 znaków
   EN: Eliminate him and take his coins.
   PL: Pokonać go i odebrać mu monety.
155. [Wydarzenie [10803] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain coin(s).
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz monety
156. [Wydarzenie [10803] — opcja 2 — wariant 1 — rezultat wyboru] 싸우지 않아도 되는 이유를 수감자들에게 설명하려 했지만…\n\n굳이 도와줘야 할 필요가 있을까?\n\n차라리 해치우고 동전을 빼앗자고 말하자, 대부분의 수감자들이 고개를 끄덕이며 동의를 표했다.\n\n‘뭐, 뭐야? 지금 우리랑 적대하겠다는 거야? 감히 사씨 가문의…’\n\n짜증 나는 말이 더 이어지기 전에, 수감자들이 일제히 무기를 휘둘렀다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10803].options[#1].result[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just as I was about to explain to the Sinners that we don't necessarily have to fight...\n\n... I mean, do we necessarily have to help him?\n\nSo, instead, I make a suggestion to the Sinners that we should probably just beat him up and take his coins. Most Sinners nod in agreement.\n\n'W-what the hell? Seriously? You're gonna fight me? Do you have any idea who I am? I'm the eminent Shi family's—'\n\nThe Sinners start beating him up before the conversation got any longer than it has to be.
   PL: Chciałem wyjaśnić Grzesznikom, że nie musimy walczyć, ale…\n\nCzy właściwie musimy mu pomagać?\n\nGdy zaproponowałem, żeby raczej go załatwić i zabrać mu monety, większość Grzeszników pokiwała głowami na zgodę.\n\n“C-co jest? Chcecie z nami zadrzeć? Jak śmiecie, ja jestem z Rodu Shi…”\n\nZanim zdążył powiedzieć coś jeszcze bardziej irytującego, Grzesznicy jak jeden mąż zamachnęli się bronią.

## Wydarzenie interaktywne [10804]: 죄수_꽃뜯기 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

157. [Wydarzenie [10804] — nazwa] 죄수_꽃뜯기
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].name
   limit: do 40 znaków
   EN: 죄수_꽃뜯기
   PL: Więźniowie_zrywanie_kwiatów
158. [Wydarzenie [10804] — opis] <i>하나는 헛되이 탄식만 하고\n하나는 부질없이 애만 태우네.\n하나는 물에 비친 달,\n하나는 거울에 비친 꽃.</i>\n\n쓰러진 죄수들 위로 꽃이 활짝 피어있다.\n움직임이 멎어 이미 숨을 거둔 듯하다.\n\n‘이곳의 꽃들은… H사의 강화 기술이 담겨 있습니다.’\n‘가져간다면, 앞으로의 싸움에 도움이 될 테죠.”\n\n어떤 꽃을 꺾어갈까.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>One speaks a hollow lamentation,\nThe other yearns in an empty desire.\nOne is a moon on the water's surface, a reflection,\nAnd the other is a blossom's image in a mirror.</i>\n\nFlowers have bloomed over the bodies of the prisoners.\nI don't see any movement... looks like they're all dead.\n\n'These flowers possess... the augmentative qualities of H Corp.'\n'They will most likely provide some advantage in the battles to come.'\n\nWhich flower should we pick?
   PL: <i>Jedno na próżno wzdycha,\njedno daremnie się trapi.\nJedno to księżyc w wodzie,\njedno to kwiat w zwierciadle.</i>\n\nNad poległymi więźniami rozkwitły kwiaty.\nLeżą bez ruchu, chyba już wyzionęli ducha.\n\n“Te kwiaty… kryją w sobie technologię wzmocnień H Corp.”\n“Jeśli je zabierzemy, przydadzą się w dalszych walkach.”\n\nKtóry kwiat zerwać?
159. [Wydarzenie [10804] — opcja 1 — opcja wyboru] 연꽃
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#0].message
   limit: do 120 znaków
   EN: Lotus
   PL: Lotos
160. [Wydarzenie [10804] — opcja 1 — podpowiedź efektu] 선택 시, 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain an Artifact
   PL: Po wyborze otrzymujesz artefakt
161. [Wydarzenie [10804] — opcja 1 — wariant 1 — rezultat wyboru] 연꽃을 꺾었다.\n꺾인 꽃은 작은 환으로 변하고,\n꺾이지 않은 꽃들은 거울 안에 피어난다.\n\n죄수들이 부디 안식을 취할 수 있기를…\n애도를 표하며, 다음 장소로 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We pick the lotus flower.\nThe flower transforms into a small Bolus,\nand the other flowers blossom in the mirror.\n\nLet the prisoners rest in peace...\nWe move on, after paying our respects to the dead.
   PL: Zerwaliśmy lotos.\nZerwany kwiat zmienił się w małą pigułkę,\na niezerwane kwiaty zakwitły w lustrze.\n\nOby więźniowie zaznali spokoju…\nOddaliśmy im cześć i ruszyliśmy dalej.
162. [Wydarzenie [10804] — opcja 2 — opcja wyboru] 석산
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#1].message
   limit: do 120 znaków
   EN: Red Spider Lily
   PL: Likoris
163. [Wydarzenie [10804] — opcja 2 — podpowiedź efektu] 선택 시, 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#1].messageDesc
   (powtórzenie elementu 160 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Wydarzenie [10804] — opcja 2 — wariant 1 — rezultat wyboru] 석산을 꺾었다.\n꺾인 꽃은 작은 환으로 변하고,\n꺾이지 않은 꽃들은 거울 안에 피어난다.\n\n죄수들이 부디 안식을 취할 수 있기를…\n애도를 표하며, 다음 장소로 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#1].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We pick the red spider lily.\nThe flower transforms into a small Bolus,\nand the other flowers blossom in the mirror.\n\nLet the prisoners rest in peace...\nWe move on, after paying our respects to the dead.
   PL: Zerwaliśmy likoris.\nZerwany kwiat zmienił się w małą pigułkę,\na niezerwane kwiaty zakwitły w lustrze.\n\nOby więźniowie zaznali spokoju…\nOddaliśmy im cześć i ruszyliśmy dalej.
165. [Wydarzenie [10804] — opcja 3 — opcja wyboru] 이름 모를 풀
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#2].message
   limit: do 120 znaków
   EN: Nameless Herb
   PL: Bezimienne ziele
166. [Wydarzenie [10804] — opcja 3 — podpowiedź efektu] 선택 시, 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#2].messageDesc
   (powtórzenie elementu 160 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Wydarzenie [10804] — opcja 3 — wariant 1 — rezultat wyboru] 이름 모를 풀을 꺾었다.\n꺾인 풀은 작은 환으로 변하고,\n꺾이지 않은 꽃들은 거울 안에 피어난다.\n\n죄수들이 부디 안식을 취할 수 있기를…\n애도를 표하며, 다음 장소로 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10804].options[#2].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We pick the nameless herb.\nThe herb transforms into a small Bolus,\nand the other flowers blossom in the mirror.\n\nLet the prisoners rest in peace...\nWe move on, after paying our respects to the dead.
   PL: Zerwaliśmy bezimienne ziele.\nZerwane ziele zmieniło się w małą pigułkę,\na niezerwane kwiaty zakwitły w lustrze.\n\nOby więźniowie zaznali spokoju…\nOddaliśmy im cześć i ruszyliśmy dalej.

## Wydarzenie interaktywne [10805]: 환_도박 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

168. [Wydarzenie [10805] — nazwa] 환_도박
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10805].name
   limit: do 40 znaków
   EN: 환_도박
   PL: Pigułka_zakład
169. [Wydarzenie [10805] — opis] 묶인 죄수와, 환이 놓인 탁자가 보이는 새로운 공간.\n그곳에는 한 후보자가 누군가를 기다리듯 서 있었다.\n\n‘이걸로 필요한 인원수가 모두 충족되었군요!’\n\n‘지금부터 탁자 위에 있는 환을 유심히 봐주십시오!’\n\n‘그 환은 현재 H사에서 개발 중인 신제품으로, 아직 상용화되지 않은 상태입니다.’\n\n‘사람의 생기를 북돋아 주는 효능이 있다고 알려져 있습니다만… 과연 어떨까요?’\n\n‘이 환이 정말 그런 효능을 가지고 있는 성공작인지, 아니면 다른 효과를 지니고 있는 실패작인지.’\n\n‘각자 예상되는 답을 정하고, 동전을 걸어주세요!’\n\n‘정답을 맞힌 후보자는 그 판의 모든 동전을 얻습니다!’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10805].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We enter a new room and see a bound prisoner next to a Bolus on a table.\nThere, we see a candidate standing around as though they've been waiting for someone to arrive.\n\n'Ah, now we have enough people for this special game to commence!'\n\n'Please direct your attention to the Bolus on the table! Observe it well!'\n\n'It is a Bolus currently in development here at H Corp; it is yet to be commercialized for mass-market use.'\n\n'Apparently it can help restore your vitality once taken, but... let's see how true that is, shall we?'\n\n'Do you think this is indeed a successful new product, or... is it a failure?'\n\n'Now's the time to place your bets with your coins! Guess—is it a success, or a failure?'\n\n'The candidate who gets this question right gains all the coins in the pool!'
   PL: Nowe pomieszczenie: związany więzień i stół, na którym leży pigułka.\nStoi tam jakiś kandydat, jakby na kogoś czekał.\n\n“No i mamy komplet uczestników!”\n\n“Proszę teraz uważnie przyjrzeć się pigułce na stole!”\n\n“To nowy produkt, nad którym obecnie pracuje H Corp. Jeszcze nie trafił do sprzedaży.”\n\n“Podobno dodaje człowiekowi sił witalnych… ale czy na pewno?”\n\n“Czy ta pigułka to udany produkt o takim działaniu, czy nieudany, o zupełnie innym skutku?”\n\n“Niech każdy wybierze odpowiedź i postawi monety!”\n\n“Kandydat, który zgadnie, zgarnia wszystkie monety z tej rundy!”
170. [Wydarzenie [10805] — opcja 1 — opcja wyboru] 성공작이다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10805].options[#0].message
   limit: do 120 znaków
   EN: It's a success.
   PL: To udany produkt.
171. [Wydarzenie [10805] — opcja 2 — opcja wyboru] 실패작이다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10805].options[#1].message
   limit: do 120 znaków
   EN: It's a failure.
   PL: To nieudany produkt.

## Wydarzenie interaktywne [1080501]: 환_도박_코인_성공 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

172. [Wydarzenie [1080501] — nazwa] 환_도박_코인_성공
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].name
   limit: do 40 znaków
   EN: 환_도박_코인_성공
   PL: Pigułka_zakład_monety_sukces
173. [Wydarzenie [1080501] — opis] 다른 후보자가 실패작을 선택했다.\n\n동전은 몇 개를 걸어볼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The other candidate bets on 'failure'.\n\nHow many coins should we wager?
   PL: Drugi kandydat wybrał nieudany produkt.\n\nIle monet postawić?
174. [Wydarzenie [1080501] — opcja 1 — opcja wyboru] 1개\n<size=75%><color=#a16a3b>동전 1개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#0].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: 1 coin.\n<size=75%><color=#a16a3b>Choice unlocked when carrying 1 or more coin(s)</color></size>
   PL: 1\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 1 monetę</color></size>
175. [Wydarzenie [1080501] — opcja 1 — podpowiedź efektu] 내기 성공 시, 동전 소량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#0].messageDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Win the bet to gain a few coins\nLose the bet, and relinquish the coins you wagered
   PL: Wygrana: otrzymujesz kilka monet\nPrzegrana: tracisz postawione monety
176. [Wydarzenie [1080501] — opcja 1 — wariant 1 — rezultat wyboru] 동전 하나를 걸자, 다른 후보자도 하나의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘실패작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#0].result[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet a coin, and the other candidate bets a coin as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe condemned swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the prisoner grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being a success gains the coins...'\n'... while the candidate who bet on it being a failure must submit their coins!'
   PL: Postawiłem jedną monetę, a drugi kandydat też postawił jedną.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
177. [Wydarzenie [1080501] — opcja 1 — wariant 2 — rezultat wyboru] 동전 하나를 걸자, 다른 후보자도 하나의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘성공작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#0].result[#1]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet a coin, and the other candidate bets a coin as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, and immediately begins screaming with pain.\nHe drops to the floor unconscious after wildly writhing and thrashing around for a minute.\n\n'Oh, what a shame. It was a failure.'\n'The candidate who bet on it being a failure gains the coins...'\n'... while the candidate who bet on it being a success must submit their coins!'
   PL: Postawiłem jedną monetę, a drugi kandydat też postawił jedną.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wydał z siebie krzyk bólu.\nPo chwili stracił przytomność i osunął się na podłogę.\n\n“Cóż, a więc to nieudany produkt.”\n“Kandydat, który wybrał nieudany produkt, otrzymuje monety!”\n“Kandydata, który wybrał udany produkt, prosimy o oddanie monet.”
178. [Wydarzenie [1080501] — opcja 2 — opcja wyboru] 2개\n<size=75%><color=#a16a3b>동전 2개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#1].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: 2 coins.\n<size=75%><color=#a16a3b>Choice unlocked when carrying 2 or more coin(s)</color></size>
   PL: 2\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 2 monety</color></size>
179. [Wydarzenie [1080501] — opcja 2 — podpowiedź efektu] 내기 성공 시, 동전 적당량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#1].messageDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Win the bet to gain a moderate amount of coins\nLose the bet, and relinquish the coins you wagered
   PL: Wygrana: otrzymujesz sporo monet\nPrzegrana: tracisz postawione monety
180. [Wydarzenie [1080501] — opcja 2 — wariant 1 — rezultat wyboru] 동전 두 개를 걸자, 다른 후보자도 두 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘실패작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#1].result[#0]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet two coins, and the other candidate bets two coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the condemned grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being a success gains the coins...'\n'... while the candidate who bet on it being a failure must submit their coins!'
   PL: Postawiłem dwie monety, a drugi kandydat też postawił dwie.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
181. [Wydarzenie [1080501] — opcja 2 — wariant 2 — rezultat wyboru] 동전 두 개를 걸자, 다른 후보자도 두 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자, 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘성공작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#1].result[#1]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet two coins, and the other candidate bets two coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, and immediately begins screaming with pain.\nHe drops to the floor unconscious after wildly writhing and thrashing around for a minute.\n\n'Oh, what a shame. It was a failure.'\n'The candidate who bet on it being a failure gains the coins...'\n'... while the candidate who bet on it being a success must submit their coins!'
   PL: Postawiłem dwie monety, a drugi kandydat też postawił dwie.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wydał z siebie krzyk bólu.\nPo chwili stracił przytomność i osunął się na podłogę.\n\n“Cóż, a więc to nieudany produkt.”\n“Kandydat, który wybrał nieudany produkt, otrzymuje monety!”\n“Kandydata, który wybrał udany produkt, prosimy o oddanie monet.”
182. [Wydarzenie [1080501] — opcja 3 — opcja wyboru] 3개\n<size=75%><color=#a16a3b>동전 3개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#2].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: 3 coins.\n<size=75%><color=#a16a3b>Choice unlocked when carrying 3 or more coin(s)</color></size>
   PL: 3\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 3 monety</color></size>
183. [Wydarzenie [1080501] — opcja 3 — podpowiedź efektu] 내기 성공 시, 동전 대량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#2].messageDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Win the bet to gain a large bundle of coins\nLose the bet, and relinquish the coins you wagered
   PL: Wygrana: otrzymujesz mnóstwo monet\nPrzegrana: tracisz postawione monety
184. [Wydarzenie [1080501] — opcja 3 — wariant 1 — rezultat wyboru] 동전 세 개를 걸자, 다른 후보자도 세 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘그리고 도전을 두려워하지 않았으니, 추가로 동전 하나를 드리겠습니다!’\n‘실패작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#2].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet three coins, and the other candidate bets three coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the condemned grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being a success will gain the coins!'\n'Also, here a bonus coin for your boldness!'\n'The candidate who bet on it being a failure, please submit your coins!'
   PL: Postawiłem trzy monety, a drugi kandydat też postawił trzy.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“A że nie bał się wyzwania, dorzucamy mu jeszcze jedną monetę!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
185. [Wydarzenie [1080501] — opcja 3 — wariant 2 — rezultat wyboru] 동전 세 개를 걸자, 다른 후보자도 세 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘그리고 도전을 두려워하지 않았으니, 추가로 동전 하나를 드리겠습니다!’\n‘성공작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#2].result[#1]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet three coins, and the other candidate bets three coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, and immediately begins screaming with pain.\nHe drops to the floor unconscious after wildly writhing and thrashing around for a minute.\n\n'Oh, what a shame. It was a failure.'\n'The candidate who bet on it being a failure will gain the coins!'\n'Also, here a bonus coin for your boldness!'\n'The candidate who bet on it being a success, please submit your coins!'
   PL: Postawiłem trzy monety, a drugi kandydat też postawił trzy.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wydał z siebie krzyk bólu.\nPo chwili stracił przytomność i osunął się na podłogę.\n\n“Cóż, a więc to nieudany produkt.”\n“Kandydat, który wybrał nieudany produkt, otrzymuje monety!”\n“A że nie bał się wyzwania, dorzucamy mu jeszcze jedną monetę!”\n“Kandydata, który wybrał udany produkt, prosimy o oddanie monet.”
186. [Wydarzenie [1080501] — opcja 4 — opcja wyboru] 도박은 위험하다. 이대로 물러난다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#3].message
   limit: do 120 znaków
   EN: Gambling isn't worth the risk. Let's back out.
   PL: Hazard jest niebezpieczny. Wycofać się.
187. [Wydarzenie [1080501] — opcja 4 — wariant 1 — rezultat wyboru] ‘저런… 고작 이런 것에 겁을 먹어 도망치다니.’\n\n‘너무 심약해서 앞으로가 걱정인 후보자군요!’\n\n도박은 위험하다.\n죄수와 후보자를 남겨둔 채 방을 빠져 나왔다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080501].options[#3].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Oh no... Was this little gamble too scary for you?'\n\n'It might be a bit tough to navigate this game going forward, with such a wimpy heart!'\n\nGambling always carries a risk.\nWe leave the room, leaving the prisoner and the other candidate behind.
   PL: “Ojej… Uciekać ze strachu przed taką drobnostką.”\n\n“Co za lękliwy kandydat, aż strach pomyśleć, co z nim dalej będzie!”\n\nHazard jest niebezpieczny.\nZostawiliśmy więźnia i kandydata i wyszliśmy z pomieszczenia.

## Wydarzenie interaktywne [1080502]: 환_도박_코인_실패 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

188. [Wydarzenie [1080502] — nazwa] 환_도박_코인_실패
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].name
   limit: do 40 znaków
   EN: 환_도박_코인_실패
   PL: Pigułka_zakład_monety_porażka
189. [Wydarzenie [1080502] — opis] 다른 후보자가 성공작을 선택했다.\n\n동전은 몇 개를 걸어볼까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The other candidate bets on 'success'.\n\nHow many coins should we wager?
   PL: Drugi kandydat wybrał udany produkt.\n\nIle monet postawić?
190. [Wydarzenie [1080502] — opcja 1 — opcja wyboru] 1개\n<size=75%><color=#a16a3b>동전 1개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#0].message
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Wydarzenie [1080502] — opcja 1 — podpowiedź efektu] 내기 성공 시, 동전 소량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#0].messageDesc
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Wydarzenie [1080502] — opcja 1 — wariant 1 — rezultat wyboru] 동전 하나를 걸자, 다른 후보자도 하나의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘성공작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#0].result[#0]
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Wydarzenie [1080502] — opcja 1 — wariant 2 — rezultat wyboru] 동전 하나를 걸자, 다른 후보자도 하나의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘실패작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#0].result[#1]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet a coin, and the other candidate bets a coin as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the condemned grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being successful gains the coins...'\n'... while the candidate who bet on it being a failure must submit their coins!'
   PL: Postawiłem jedną monetę, a drugi kandydat też postawił jedną.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
194. [Wydarzenie [1080502] — opcja 2 — opcja wyboru] 2개\n<size=75%><color=#a16a3b>동전 2개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#1].message
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Wydarzenie [1080502] — opcja 2 — podpowiedź efektu] 내기 성공 시, 동전 적당량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#1].messageDesc
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Wydarzenie [1080502] — opcja 2 — wariant 1 — rezultat wyboru] 동전 두 개를 걸자, 다른 후보자도 두 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자, 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘성공작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#1].result[#0]
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Wydarzenie [1080502] — opcja 2 — wariant 2 — rezultat wyboru] 동전 두 개를 걸자, 다른 후보자도 두 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘실패작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#1].result[#1]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet two coins, and the other candidate bets two coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the condemned grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being successful gains the coins...'\n'... while the candidate who bet on it being a failure must submit their coins!'
   PL: Postawiłem dwie monety, a drugi kandydat też postawił dwie.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
198. [Wydarzenie [1080502] — opcja 3 — opcja wyboru] 3개\n<size=75%><color=#a16a3b>동전 3개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#2].message
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Wydarzenie [1080502] — opcja 3 — podpowiedź efektu] 내기 성공 시, 동전 대량 획득\n내기 실패 시, 내기에 건 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#2].messageDesc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Wydarzenie [1080502] — opcja 3 — wariant 1 — rezultat wyboru] 동전 세 개를 걸자, 다른 후보자도 세 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수가 괴로운 비명을 내질렀다.\n시간이 흐르자 죄수는 의식을 잃고 바닥에 쓰러졌다.\n\n‘이런 실패작이었다니.’\n‘실패작을 택한 후보자가 동전을 얻습니다!’\n‘그리고 도전을 두려워하지 않았으니, 추가로 동전 하나를 드리겠습니다!’\n‘성공작을 택한 후보자는 동전을 제출해 주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#2].result[#0]
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Wydarzenie [1080502] — opcja 3 — wariant 2 — rezultat wyboru] 동전 세 개를 걸자, 다른 후보자도 세 개의 동전을 걸었다.\n\n‘자, 그럼 결과를 공개합니다!’\n\n탁자의 환을 집어먹은 죄수는 평온해 보인다.\n시간이 흐를수록 죄수의 꽃엔 생기가 감돌고 있다.\n\n‘축하드립니다! 환은 성공작이었군요?’\n‘성공작을 택한 후보자가 동전을 얻습니다!’\n‘그리고 도전을 두려워하지 않았으니, 추가로 동전 하나를 드리겠습니다!’\n‘실패작을 택한 후보자는 동전을 제출해주세요.’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#2].result[#1]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We bet three coins, and the other candidate bets three coins as well.\n\n'Alrighty, let's check out what happens, then!'\n\nThe prisoner swallows the Bolus, but they look to be at peace.\nWe wait a little longer, and the flower growing from the condemned grows more vibrant.\n\n'How wonderful! The Bolus was a success, it seems!'\n'The candidate who bet on it being successful will gain the coins!'\n'Also, here a bonus coin for your boldness!'\n'The candidate who bet on it being a failure, please submit your coins!'
   PL: Postawiłem trzy monety, a drugi kandydat też postawił trzy.\n\n“A zatem ogłaszamy wynik!”\n\nWięzień, który połknął pigułkę ze stołu, wygląda na spokojnego.\nZ każdą chwilą jego kwiat nabiera życia.\n\n“Gratulacje! Pigułka okazała się udana!”\n“Kandydat, który wybrał udany produkt, otrzymuje monety!”\n“A że nie bał się wyzwania, dorzucamy mu jeszcze jedną monetę!”\n“Kandydata, który wybrał nieudany produkt, prosimy o oddanie monet.”
202. [Wydarzenie [1080502] — opcja 4 — opcja wyboru] 도박은 위험하다. 이대로 물러난다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#3].message
   (powtórzenie elementu 186 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Wydarzenie [1080502] — opcja 4 — wariant 1 — rezultat wyboru] ‘저런… 고작 이런 것에 겁을 먹어 도망치다니.’\n\n‘너무 심약해서 앞으로가 걱정인 후보자군요!’\n\n도박은 위험하다.\n죄수와 후보자를 남겨둔 채 방을 빠져 나왔다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1080502].options[#3].result[#0]
   (powtórzenie elementu 187 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10806]: 낭떠러지_도전 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

204. [Wydarzenie [10806] — nazwa] 낭떠러지_도전
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].name
   limit: do 40 znaków
   EN: 낭떠러지_도전
   PL: Urwisko_wyzwanie
205. [Wydarzenie [10806] — opis] <i>과거와 미래는 지혜롭고 어질어도 깨뜨릴 수 없고,\n인연과 운명은 가까운 이도 만날 수 없게 한다.</i>\n\n’지하까지 도달한 후보자 여러분 환영합니다!’\n\n‘이곳에선 동전을 모을 기회가 지상보다 더 많이 주어진다는 사실. 알고 계신가요?’\n\n‘예를 들면… 지금, 이 장소 아래에도 동전이 숨겨져 있죠.’ \n\n‘위험이 도사리는 아래로 내려가, 동전을 쟁취할 후보자는 과연 누구일까요!’\n\n언뜻 보기에도 위험해 보이는 폐허의 깊고 어두운 아래.\n\n동전이 필요한 건 맞지만, 자칫하면 큰 부상을 당하거나 죽을 수도 있을 것 같다.\n\n어떻게 하면 좋을까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>No wisdom nor virtue can change the past and the future,\nand human connections and fate make strangers of neighbors.</i>\n\n'Welcome, candidates! Congratulations on making it to the basement!'\n\n'Did you know that there are far more opportunities down here to collect those coins that you all want?'\n\n'In fact, there are so many opportunities that... there's one right under your feet, in that hole!'\n\n'Who will dare make the dark descent to claim the coins?!'\n\nThe hole leads into the pitch-black darkness of the building ruins. We don't need to go down there to know that it's probably a pretty risky trek.\n\nWe do need the coins, but... this might be too big a risk to take. What if we get injured or, even worse, killed?\n\nWhat should we do?
   PL: <i>Przeszłości i przyszłości nie przełamie ni mądry, ni prawy,\na los i przeznaczenie nie dają się spotkać nawet bliskim.</i>\n\n“Witamy kandydatów, którzy dotarli aż do podziemi!”\n\n“Czy wiedzieliście, że tutaj okazji do zbierania monet jest znacznie więcej niż na powierzchni?”\n\n“Na przykład… właśnie teraz monety są ukryte również pod tym miejscem.”\n\n“Który kandydat zejdzie w czyhające tam niebezpieczeństwo i zdobędzie monety?!”\n\nGłęboka, ciemna otchłań w ruinach już na pierwszy rzut oka wygląda groźnie.\n\nMonety są nam potrzebne, ale jeden fałszywy krok i można odnieść ciężkie rany albo zginąć.\n\nCo robić?
206. [Wydarzenie [10806] — opcja 1 — opcja wyboru] 도전한다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].options[#0].message
   limit: do 120 znaków
   EN: Jump in.
   PL: Podjąć wyzwanie.
207. [Wydarzenie [10806] — opcja 1 — podpowiedź efektu] 색욕, 탐식, 질투 유리 판정 진행. 판정 성공 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust, Gluttony, and Envy Advantage check. Pass to gain coin(s).
   PL: Test z ułatwieniem (Żądza, Obżarstwo, Zazdrość). Sukces: otrzymujesz monety
208. [Wydarzenie [10806] — opcja 2 — opcja wyboru] 도전하지 않는다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].options[#1].message
   limit: do 120 znaków
   EN: Don't jump in.
   PL: Nie podejmować wyzwania.
209. [Wydarzenie [10806] — opcja 2 — wariant 1 — rezultat wyboru] 동전도 중요하지만, 수감자의 목숨을 벌써부터 마구잡이로 쓰기엔 불확실한 요소가 너무 많다.\n이번에는 자리를 피하기로 했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].options[#1].result[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Collecting coins is important, but I don't want to potentially throw the Sinners' lives away for nothing this early in the game. There are just too many variables.\nWe decide to move on without delving into the hole.
   PL: Monety są ważne, ale żeby już teraz szafować życiem Grzeszników, jest tu za dużo niewiadomych.\nTym razem postanowiliśmy odpuścić.

## Wydarzenie interaktywne [10807]: 죄인_고문 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

210. [Wydarzenie [10807] — nazwa] 죄인_고문
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].name
   limit: do 40 znaków
   EN: 죄인_고문
   PL: Skazaniec_tortury
211. [Wydarzenie [10807] — opis] 방 안엔 죄인 한 명이 묶여있다.\n그 앞에는 채찍과 곤봉 같은 무기가 잔뜩 늘어져 있다.\n\n‘지금 여러분의 앞에 묶인 사람은 H사에서 매우 큰 죄를 지은 죄인.’\n‘이 죄인에게 벌을 주는 후보자에게는 동전을 드릴 예정입니다!’\n\n어떻게 할까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We enter the room to find a condemned of Hongyuan bound to a wall.\nIn front of him are several punitive weapons like whips and batons.\n\n'The man who sits before you is a prisoner of H Corp. He is a condemned who has committed a grave crime.'\n'Punish the condemned, candidates, and you'll be rewarded with coins!'\n\nWhat should we do?
   PL: W pomieszczeniu jest związany skazaniec.\nPrzed nim rozłożono mnóstwo narzędzi: bicze, pałki i tym podobne.\n\n“Osoba związana przed wami to skazaniec, który popełnił w H Corp. bardzo ciężką zbrodnię.”\n“Kandydat, który wymierzy mu karę, otrzyma monety!”\n\nCo robić?
212. [Wydarzenie [10807] — opcja 1 — opcja wyboru] 벌을 준다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#0].message
   limit: do 120 znaków
   EN: Punish the condemned.
   PL: Wymierzyć karę.
213. [Wydarzenie [10807] — opcja 1 — podpowiedź efektu] 탐식, 오만 유리 판정 진행. 판정 성공 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony and Pride Advantage check. Pass to gain coin(s).
   PL: Test z ułatwieniem (Obżarstwo, Pycha). Sukces: otrzymujesz monety
214. [Wydarzenie [10807] — opcja 2 — opcja wyboru] 벌을 줄 수 없다. 이 판을 엎어버린다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#1].message
   limit: do 120 znaków
   EN: We won't punish them. Refuse to play by their rules.
   PL: Nie mogę go ukarać. Wywrócić stolik.
215. [Wydarzenie [10807] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#1].messageDesc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Wydarzenie [10807] — opcja 2 — wariant 1 — rezultat wyboru] 죄수는 이미 어떤 실험으로 인해 큰 고통에 휘말린 듯 보인다.\n죄인이라고 하지만, 우리가 저자를 벌할 권리도, 이유도 없을 테고…\n수감자들과 상의한 뒤, 저 죄수를 고통에서 해방시켜 주기로 결정했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The prisoner already seems to be in a great deal of pain, a side effect of some experiment.\nSure, he's supposed to be one of the condemned, but... I don't think we have either the reason or the right to punish him...\nAfter a brief discussion with the Sinners, I decide to end his suffering instead.
   PL: Więzień najwyraźniej i tak cierpi katusze po jakimś eksperymencie.\nNiby to skazaniec, ale nie mamy ani prawa, ani powodu, żeby go karać…\nPo naradzie z Grzesznikami postanowiłem uwolnić go od cierpienia.

## Wydarzenie interaktywne [10808]: 항아리_보기_뽀개기 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

217. [Wydarzenie [10808] — nazwa] 항아리_보기_뽀개기
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].name
   limit: do 40 znaków
   EN: 항아리_보기_뽀개기
   PL: Dzban_zajrzeć_rozbić
218. [Wydarzenie [10808] — opis] 방 한가운데에 항아리들이 모여있다.\n설반이 미처 쓰지 못한 항아리일까?\n\n그중 뚜껑이 열려 있는 항아리 하나가 유독 눈에 띈다.\n그 안에서 무언가 소리가 들리는 것 같다.\n\n항아리 안에 누가 갇혀 있는 걸지도 모른다.\n하지만 쉽사리 건드릴 만한 느낌은 아니다.\n\n어떻게 할까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We enter a new room with a collection of jars at its center.\nI wonder if they're Xue Pan's jars he didn't get to use?\n\nI notice that one of the jars is cracked open.\nThere's a sound coming from within...\n\nMaybe someone's trapped in there, but...\n... I don't know if it's a good idea to fiddle with these things.\n\nWhat should we do?
   PL: Na środku pomieszczenia zgromadzono dzbany.\nCzyżby to te, których Xue Pan nie zdążył użyć?\n\nSzczególnie rzuca się w oczy jeden, z otwartą pokrywą.\nChyba coś z niego dobiega.\n\nMoże ktoś jest w nim uwięziony.\nAle to nie wygląda na coś, czego warto dotykać bez namysłu.\n\nCo robić?
219. [Wydarzenie [10808] — opcja 1 — opcja wyboru] 항아리를 들여다본다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#0].message
   limit: do 120 znaków
   EN: Peer into the jar.
   PL: Zajrzeć do dzbana.
220. [Wydarzenie [10808] — opcja 1 — podpowiedź efektu] 우울 유리 판정 진행. 판정 성공 시 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom Advantage check. Pass to gain an Artifact.
   PL: Test z ułatwieniem (Przygnębienie). Sukces: otrzymujesz artefakt
221. [Wydarzenie [10808] — opcja 2 — opcja wyboru] 항아리를 부순다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#1].message
   limit: do 120 znaków
   EN: Destroy the jar.
   PL: Rozbić dzban.
222. [Wydarzenie [10808] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#1].messageDesc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Wydarzenie [10808] — opcja 2 — wariant 1 — rezultat wyboru] 수상한 항아리 안을 들여다보는 것은 위험하다.\n우리뿐만 아니라… 근방에 있는 이들을 해칠지도 모른다.\n고민 끝에 항아리를 모두 부수기로 했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#1].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We'll be taking an undue risk by opening and peering into these suspicious jars.\nLeaving them here'll pose a danger not only to us but... also to everyone coming in contact with them.\n\nAfter some contemplation, we decide to break every jar in this room.
   PL: Zaglądanie do podejrzanego dzbana jest niebezpieczne.\nMoże zaszkodzić nie tylko nam… ale i wszystkim w pobliżu.\nPo namyśle postanowiliśmy rozbić wszystkie dzbany.

## Wydarzenie interaktywne [10809]: 타임어택_인형_전투 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

224. [Wydarzenie [10809] — nazwa] 타임어택_인형_전투
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].name
   limit: do 40 znaków
   EN: 타임어택_인형_전투
   PL: Time_attack_manekiny_walka
225. [Wydarzenie [10809] — opis] <i>원한은 서로 되갚으면 끝이 없어 무겁고,\n이별과 재회는 모두 정해진 운명이니,\n목숨의 길고 짧음은 전생의 업이다.</i>\n\n<i>노년의 부귀는 드문 요행이라,\n깨달은 자는 출가의 길에 오르고,\n미혹된 자는 부질없이 생을 허비하는구나.</i>\n\n<i>모이 다 쪼아 먹은 새들은 숲으로 날아갔으니,\n흰 눈 덮인 들판은 발자국 하나 없이 맑고 깨끗하리라.</i>\n\n‘동전을 잃어 아쉬운 후보자가 보이는군요?’\n‘관중 분들이 기회를 주고 싶다고 하십니다!’\n‘그렇다면… 동전을 얻을 수 있는 목인을 여러분에게 보내드려야겠군요?’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].desc
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>Resentment is an avenging cycle of infinite weight,\nevery meeting and reunion an immutable destiny;\nthus, karma of one’s previous life measures their worldly stay before the final flight.</i>\n\n<i>Wealth in the twilight of life is a fortune most rare;\nthose who understand this leave their home for temples,\nand those who are seduced by it fill their time with empty air.</i>\n\n<i>Birds, their bellies full with feed, flutter away to the forest;\nthe field of white snow remains pristine, nary a footstep marring its immaculacy.</i>\n\n'I see a candidate who just lost a bunch of coins!'\n'Someone among the audience wishes to grant an opportunity to rebound!'\n'Well, seems like... we'll have to send you some wooden dummies to recoup your lost coins!'
   PL: <i>Uraza odpłacana urazą nie ma końca i ciąży,\nrozstania i spotkania z góry przesądził los,\na długość życia to karma z poprzedniego wcielenia.</i>\n\n<i>Bogactwo na starość to rzadki łut szczęścia;\noświeceni porzucają dom dla klasztoru,\na zwiedzeni na próżno trwonią życie.</i>\n\n<i>Ptaki, wydziobawszy ziarno, odleciały do lasu,\na pole pod białym śniegiem lśni czyste, bez jednego śladu.</i>\n\n“Widzę kandydata, któremu żal utraconych monet?”\n“Widzowie chcą dać mu szansę!”\n“W takim razie… chyba musimy przysłać wam drewniane manekiny, za które można zdobyć monety?”
226. [Wydarzenie [10809] — opcja 1 — opcja wyboru] 전투에 도전한다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].options[#0].message
   limit: do 120 znaków
   EN: Challenge the battle.
   PL: Podjąć walkę.
227. [Wydarzenie [10809] — opcja 1 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].options[#0].messageDesc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Wydarzenie [10809] — opcja 1 — wariant 1 — rezultat wyboru] 손해를 메꾸기 위해, 여기서 도전하는 것이 옳다.\n모든 목인을 처치하기로 수감자들과 이야기를 마쳤다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].options[#0].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We need to recoup the coins we've lost. Let's challenge the wooden dummies.\nThe Sinners and I are in agreement.
   PL: Żeby odrobić straty, trzeba tu podjąć wyzwanie.\nUzgodniłem z Grzesznikami, że pokonamy wszystkie manekiny.
229. [Wydarzenie [10809] — opcja 2 — opcja wyboru] 전투에 도전하지 않는다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].options[#1].message
   limit: do 120 znaków
   EN: Don't challenge the battle.
   PL: Nie podejmować walki.
230. [Wydarzenie [10809] — opcja 2 — wariant 1 — rezultat wyboru] 여기서는 동전보다 쉬어가는 게 더 중요할 것 같다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10809].options[#1].result[#0]
   limit: do 120 znaków
   EN: At this moment, we need rest more than we do coins.
   PL: Tu chyba ważniejszy od monet jest odpoczynek.

## Wydarzenie interaktywne [10810]: 공포_견디기_내기 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

231. [Wydarzenie [10810] — nazwa] 공포_견디기_내기
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10810].name
   limit: do 40 znaków
   EN: 공포_견디기_내기
   PL: Strach_wytrzymać_zakład
232. [Wydarzenie [10810] — opis] <i>떨어진 꽃잎, 물결 따라 붉게 흐르고,\n말 못 할 시름, 수만 갈래 뿌리내리니,\n못다 한 원망, 봄바람을 탓하네.</i>\n\n위쪽으로 알 수 없는 장치가 설치된 두 개의 거대한 항아리가 보인다.\n항아리 가까이 다가가면, 스피커에서 사회자의 목소리가 쩌렁쩌렁 울려 퍼진다.\n\n‘이번에도 동전을 얻을 수 있는 기회입니다!’\n‘조건은 간단합니다. 항아리 안에 오래 있으면 그만이죠.’\n‘공포에 잘 견딜 수 있는 세가를 보낸다면… 쉽게 동전을 얻을 수 있을 겁니다!’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10810].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>Streams turn crimson with fallen petals,\nand unspeakable sorrow becomes a vast, innumerable system of roots;\nthus, the unresolved resentment blames naught but the springtime breeze.</i>\n\nThere are two large jars in the room, with two mysterious devices hanging from above them.\nThe host's voice booms from the speakers the moment we approach the jars.\n\n'Another chance to earn yourself some coin!'\n'The conditions are simple: remain as long as you can inside those jars.'\n'Try sending in a clan member who's not so easily rattled, and pick up your coins! Easy, right?'
   PL: <i>Opadłe płatki czerwienią płyną z nurtem,\nniewypowiedziany smutek zapuszcza tysiące korzeni,\na niespełniona uraza wini wiosenny wiatr.</i>\n\nNad dwoma ogromnymi dzbanami zamontowano jakieś nieznane urządzenia.\nGdy podchodzimy bliżej, z głośników rozlega się donośny głos prowadzącego.\n\n“Oto kolejna okazja, by zdobyć monety!”\n“Warunek jest prosty. Wystarczy długo wytrzymać w dzbanie.”\n“Jeśli wyślecie członka klanu, który dobrze znosi strach… monety same wpadną wam w ręce!”
233. [Wydarzenie [10810] — opcja 1 — opcja wyboru] 수감자를 선택한다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10810].options[#0].message
   limit: do 120 znaków
   EN: Select a Sinner.
   PL: Wybrać Grzesznika.

## Wydarzenie interaktywne [10811]: 붉은_출입증_사용 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

234. [Wydarzenie [10811] — nazwa] 붉은_출입증_사용
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].name
   limit: do 40 znaków
   EN: 붉은_출입증_사용
   PL: Czerwona_przepustka_użycie
235. [Wydarzenie [10811] — opis] <i>봄날의 꿈은 구름 따라 흩어지고,\n흩날린 꽃잎은 흐르는 물에 떠내려갔으니,\n모든 아들과 딸들에게 물음을 남기노라.\n부질없는 근심, 어찌 찾아 헤매는가?</i>\n\n방에 들어가자 다른 후보자의 모습이 보였다.\n그 순간, 방이 닫히면서 사회자의 목소리가 들려왔다.\n\n‘상대 후보자를 처치하여 승리한 후보자에게 좋은 기회가 주어지는 방으로 갈 기회를 드리겠습니다!’\n\n‘하지만… 그냥 싸우기만 해서는 바깥에서 싸우는 것과 크게 다르지 않겠죠?’\n\n덜컹하는 소리와 함께 수상한 연기가 바닥에서 새어나오기 시작했다.\n연기를 들이마신 수감자들의 표정이 굳어지며, 여기저기서 기침 소리가 터져 나왔다.\n…위험한 상황일지도.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>Springtime’s dream scatters like clouds in the wind,\nand falling petals float away on the stream;\nthus, to every son and daughter, we pose this question:\nwhy seek and wander for such vain suffering?</i>\n\nThere's another candidate in this room.\nThe moment we enter the threshold, the door shuts behind us, and the host's voice booms from the speakers once again.\n\n'Defeat the opposing candidate, and be granted the opportunity to find yourself a new path with <i>even better</i> opportunities!'\n\n'But... we don't want to make this fight too boring, do we? Let's add some variables.'\n\nWith a heavy thunking noise, suspicious plumes of smoke begin to seep from the ground. The Sinners who inhaled it begin to cough violently.\n... That can't be good.
   PL: <i>Wiosenny sen rozwiewa się z obłokami,\nrozsypane płatki odpływają z nurtem;\nwszystkim synom i córkom zostawiam pytanie:\npo cóż szukać daremnych trosk?</i>\n\nW pomieszczeniu był inny kandydat.\nW tej samej chwili pomieszczenie się zamknęło i rozległ się głos prowadzącego.\n\n“Kandydat, który pokona przeciwnika, dostanie szansę przejścia do pokoju z wyjątkową okazją!”\n\n“Ale… zwykła walka niewiele by się różniła od walki na zewnątrz, prawda?”\n\nRozległ się łoskot i z podłogi zaczął sączyć się podejrzany dym.\nGrzesznikom, którzy go wdychali, stężały twarze, tu i ówdzie rozległ się kaszel.\n…Robi się niebezpiecznie.
236. [Wydarzenie [10811] — opcja 1 — opcja wyboru] 전투에 도전한다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#0].message
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Wydarzenie [10811] — opcja 1 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득, 새로운 길이 맵에 추가됨
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#0].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain coin(s) and open a new path on the map.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz monety, a na mapie pojawia się nowa droga
238. [Wydarzenie [10811] — opcja 1 — wariant 1 — rezultat wyboru] 수감자들이 큰 피해를 받기 전에, 적들을 빠르게 해치우고 나가기로 했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#0].result[#0]
   limit: do 120 znaków
   EN: Let's quickly defeat the enemies before the Sinners take too much damage.
   PL: Postanowiliśmy szybko rozprawić się z wrogami i wyjść, zanim Grzesznicy odniosą poważne obrażenia.
239. [Wydarzenie [10811] — opcja 2 — opcja wyboru] 출입증으로 잠긴 문을 열고 나간다.\n<size=75%><color=#a16a3b>붉은 출입증 카드 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#1].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Use the Entry Card to unlock the door and leave.\n<size=75%><color=#a16a3b>Choice unlocked with the 'Red Entry Card'</color></size>
   PL: Otworzyć drzwi przepustką i wyjść.\n<size=75%><color=#a16a3b>Dostępne z czerwoną kartą przepustki</color></size>
240. [Wydarzenie [10811] — opcja 2 — podpowiedź efektu] 새로운 길이 맵에 추가됨
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#1].messageDesc
   limit: do 120 znaków
   EN: A new path opens up on the map
   PL: Na mapie pojawia się nowa droga
241. [Wydarzenie [10811] — opcja 2 — wariant 1 — rezultat wyboru] 이곳에서 다른 후보자와 싸우는 건 위험한 선택이다.\n\n다른 길은 없을까 고민하던 중, 잠금장치 하나가 눈에 들어왔다.\n저곳에 다른 후보자가 주었던 출입 카드를 쓸 수 있지 않을까?\n혹시나 싶은 마음에 카드를 가져대었다.\n\n승인이 완료되었습니다.\n\n삐빅 소리와 함께 잠긴 문이 열렸다.\n문이 열림과 동시에 수감자들과 함께 방에서 빠져나왔고…\n다른 후보자는 우리를 눈치채지 못했는지 모습이 보이지 않았다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10811].options[#1].result[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is not a good time to fight another candidate.\n\nAs we are wondering if there was any way out of this, we notice a locking mechanism with a card reader on it.\nHey, maybe we can use the entry card that the candidate we met earlier gave us.\nI tap the card against the reader, just in case it works.\n\n<i>Entry authorized.</i>\n\nThe door unlocks with a beep.\nWe slip out of the room as soon as the door opens...\n... and we leave before the other candidate notices.
   PL: Walka z innym kandydatem w tym miejscu to ryzykowny wybór.\n\nGdy zastanawiałem się, czy nie ma innego wyjścia, zauważyłem zamek.\nMoże da się tam użyć karty przepustki od tamtego kandydata?\nNa wszelki wypadek przyłożyłem kartę.\n\nAutoryzacja zakończona.\n\nRozległo się piknięcie i zamknięte drzwi się otworzyły.\nGdy tylko stanęły otworem, wymknęliśmy się z Grzesznikami z pomieszczenia…\nDrugi kandydat chyba nas nie zauważył, bo nigdzie go nie było widać.

## Wydarzenie interaktywne [10812]: 가문_기물_획득 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

242. [Wydarzenie [10812] — nazwa] 가문_기물_획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].name
   limit: do 40 znaków
   EN: 가문_기물_획득
   PL: Ród_artefakt_zdobycie
243. [Wydarzenie [10812] — opis] ‘어떤 방법으로 여기까지 도달하셨든… 축하드립니다!’\n‘이 숨겨진 방에 도달한 보상으로… 여러분은 가주 심사에 도움이 될 기물 하나를 여기서 가져갈 수 있습니다.’\n‘하지만… 가진 동전이 적다면 몇몇 기물은 고를 수 없으니 주의하세요!’\n‘각 가문에서 제공한 귀한 기물이니 신중히 선택하시길 바랍니다.’\n\n어떤 기물을 고를까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Well, whichever method you used to arrive in this room... congratulations are in order!'\n'As a reward for finding this secret room... feel free to take a helpful artifact! Just one, though.`\n`Also... some of these artifacts might be off-limits to those who don't have enough coins!'\n'Please choose carefully. They're precious artifacts from the great houses.'\n\nWhich one should we choose?
   PL: “Jakkolwiek tu dotarliście… gratulacje!”\n“W nagrodę za odnalezienie tego ukrytego pokoju… możecie zabrać stąd jeden artefakt, który pomoże wam w próbie na głowę rodu.”\n“Ale uwaga… jeśli macie mało monet, niektórych artefaktów nie da się wybrać!”\n“To cenne artefakty ofiarowane przez rody, wybierajcie więc rozważnie.”\n\nKtóry artefakt wybrać?
244. [Wydarzenie [10812] — opcja 1 — opcja wyboru] 사씨네 기물
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#0].message
   limit: do 120 znaków
   EN: Shi Family's Artifact
   PL: Artefakt Rodu Shi
245. [Wydarzenie [10812] — opcja 1 — wariant 1 — rezultat wyboru] 가장 왼쪽에 놓인 상자를 열었다.\n사씨 가문 사람들이 쓰던 도끼가 보인다.\n\n충전을 통해 강력한 파동을 일으키는 도끼… 였던 것 같다.\n수감자들이 유용하게 쓸 수 있겠지.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#0].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I open the leftmost box.\nIn it is an axe, the same one that the Shi family members use.\n\nIf I'm remembering correctly, this axe should be able to charge up to create powerful ripples...\nThis'll be useful for the Sinners.\n\nWe take the artifact and leave the room.
   PL: Otworzyłem skrzynię stojącą najbardziej na lewo.\nW środku jest topór, jakiego używali ludzie z Rodu Shi.\n\nTopór, który po naładowaniu wywołuje potężną falę… o ile dobrze pamiętam.\nGrzesznikom na pewno się przyda.\n\nZabraliśmy artefakt i wyszliśmy z pokoju.
246. [Wydarzenie [10812] — opcja 1 — wariant 2 — rezultat wyboru] 가장 왼쪽에 놓인 상자를 열었다.\n사씨 가문 사람들이 쓰던 도끼가 보인다.\n\n충전을 통해 강력한 파동을 일으키는 도끼… 였던 것 같다.\n수감자들이 유용하게 쓸 수 있겠지.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#0].result[#1]
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Wydarzenie [10812] — opcja 2 — opcja wyboru] 왕씨네 기물\n<size=75%><color=#a16a3b>동전 10개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#1].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Wang Family's Artifact\n<size=75%><color=#a16a3b>Choice unlocked when carrying 10 or more coin(s)</color></size>
   PL: Artefakt Rodu Wang\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 10 monet</color></size>
248. [Wydarzenie [10812] — opcja 2 — wariant 1 — rezultat wyboru] 왼쪽에서 두 번째로 놓인 상자를 열었다.\n왕씨 가문 사람들이 쓰던 부적이 보인다.\n\n부적들은 하나 같이 다양한 효능을 지녔었으니… 분명 도움이 될 테지.\n수감자들이 유용하게 쓸 수 있을 것 같다.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I open the second box from the left.\nIn it is a talisman, the same one that the Wang family members use.\n\nThese talismans each seemed to possess a special power... they should come in pretty handy.\nThis'll be useful for the Sinners.\n\nWe take the artifact and leave the room.
   PL: Otworzyłem drugą skrzynię od lewej.\nW środku są talizmany, jakich używali ludzie z Rodu Wang.\n\nKażdy z nich miał inne działanie… na pewno się przydadzą.\nGrzesznicy chyba zrobią z nich dobry użytek.\n\nZabraliśmy artefakt i wyszliśmy z pokoju.
249. [Wydarzenie [10812] — opcja 2 — wariant 2 — rezultat wyboru] 왼쪽에서 두 번째로 놓인 상자를 열었다.\n왕씨 가문 사람들이 쓰던 부적이 보인다.\n\n부적들은 하나 같이 다양한 효능을 지녔었으니… 분명 도움이 될 테지.\n수감자들이 유용하게 쓸 수 있을 것 같다.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#1].result[#1]
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Wydarzenie [10812] — opcja 3 — opcja wyboru] 설씨네 기물\n<size=75%><color=#a16a3b>동전 20개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#2].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Xue Family's Artifact\n<size=75%><color=#a16a3b>Choice unlocked when carrying 20 or more coin(s)</color></size>
   PL: Artefakt Rodu Xue\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 20 monet</color></size>
251. [Wydarzenie [10812] — opcja 3 — wariant 1 — rezultat wyboru] 오른쪽에서 두 번째로 놓인 상자를 열었다.\n설씨 가문 낭인들이 쓰던 검이 보인다.\n\n거대한 검이었지만… 분명 가벼운 듯 휘두르는 것을 보았다.\n수감자들이 유용하게 쓸 수 있겠지.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#2].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I open the second box from the right.\nIn it is a podao, the same one that the Xue family's vagabond warriors use.\n\nThis sword was huge, but... they swung it around like it weighed only as much as a feather.\nThis'll be useful for the Sinners.\n\nWe take the artifact and leave the room.
   PL: Otworzyłem drugą skrzynię od prawej.\nW środku jest miecz, jakiego używali wędrowni szermierze z Rodu Xue.\n\nOgromny, a przecież widziałem, jak wywijali nim, jakby nic nie ważył.\nGrzesznikom na pewno się przyda.\n\nZabraliśmy artefakt i wyszliśmy z pokoju.
252. [Wydarzenie [10812] — opcja 3 — wariant 2 — rezultat wyboru] 오른쪽에서 두 번째로 놓인 상자를 열었다.\n설씨 가문 낭인들이 쓰던 검이 보인다.\n\n거대한 검이었지만… 분명 가벼운 듯 휘두르는 것을 보았다.\n수감자들이 유용하게 쓸 수 있겠지.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#2].result[#1]
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Wydarzenie [10812] — opcja 4 — opcja wyboru] 가씨네 기물\n<size=75%><color=#a16a3b>동전 25개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#3].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Jia Family's Artifact\n<size=75%><color=#a16a3b>Choice unlocked when carrying 25 or more coin(s)</color></size>
   PL: Artefakt Rodu Jia\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 25 monet</color></size>
254. [Wydarzenie [10812] — opcja 4 — wariant 1 — rezultat wyboru] 가장 오른쪽에 놓인 상자를 열었다.\n가씨 가문에서 제작한 빛깔 좋은 환이 보인다.\n\nH사의 특이점 중 하나인 만큼, 분명 굉장한 효능이 있을 테지.\n수감자들이 유용하게 쓸 수 있을 것 같다.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#3].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I open the rightmost box.\nIn it is an auspiciously colored Bolus from the Jia family.\n\nIt should have some impressive qualities, given that it is one of H Corp.'s Singularities.\nThis'll be useful for the Sinners.\n\nWe take the artifact and leave the room.
   PL: Otworzyłem skrzynię stojącą najbardziej na prawo.\nW środku jest pigułka pięknej barwy, wyrób Rodu Jia.\n\nSkoro to jedna z Osobliwości H Corp., musi działać niezwykle.\nGrzesznicy chyba zrobią z niej dobry użytek.\n\nZabraliśmy artefakt i wyszliśmy z pokoju.
255. [Wydarzenie [10812] — opcja 4 — wariant 2 — rezultat wyboru] 가장 오른쪽에 놓인 상자를 열었다.\n가씨 가문에서 제작한 빛깔 좋은 환이 보인다.\n\nH사의 특이점 중 하나인 만큼, 분명 굉장한 효능이 있을 테지.\n수감자들이 유용하게 쓸 수 있을 것 같다.\n\n기물을 챙기고 방을 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10812].options[#3].result[#1]
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [10813]: 막바지_보너스 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

256. [Wydarzenie [10813] — nazwa] 막바지_보너스
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].name
   limit: do 40 znaków
   EN: 막바지_보너스
   PL: Na_finiszu_bonus
257. [Wydarzenie [10813] — opis] <i>기쁨과 웃음은 거짓이요.\n슬픔과 비애도 모두 거짓이라.\n탐욕도, 갈망도, 그리움도 그저 어리석음일 뿐.</i>\n\n좁은 복도에서 다른 후보자의 세가와 마주쳤다.\n\n‘여기서 싸우는 방법도 있지만, 양측 후보자의 동의가 있다면…’\n‘색다른 대결 방식을 저희가 준비해 드릴 수 있습니다.’\n‘어떻게 하실지 정해주시죠!’
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>Happiness and laughter are but illusions.\nSorrow and grief are but illusions also.\nAvarice, yearning, and longing are but manifestations of one's vacuity.</i>\n\nWe run into a different candidate's clan in a narrow hallway.\n\n'Feel free to duke it out, but... with the candidates' mutual agreement...'\n'I think we can turn this battle into a more interesting game.'\n'It's up to the both of you, though!'
   PL: <i>Radość i śmiech to fałsz.\nSmutek i żal to także fałsz.\nChciwość, pragnienie i tęsknota to tylko głupota.</i>\n\nW wąskim korytarzu natknęliśmy się na klan innego kandydata.\n\n“Możecie walczyć tutaj, ale jeśli obaj kandydaci się zgodzą…”\n“Możemy przygotować dla was nietypowy pojedynek.”\n“Zdecydujcie, co wybieracie!”
258. [Wydarzenie [10813] — opcja 1 — opcja wyboru] 싸운다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#0].message
   limit: do 120 znaków
   EN: Fight them.
   PL: Walczyć.
259. [Wydarzenie [10813] — opcja 1 — podpowiedź efektu] 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#0].messageDesc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Wydarzenie [10813] — opcja 1 — wariant 1 — rezultat wyboru] 굳이 도박할 필요 없이, 충분히 이길 수 있는 적이다.\n늘 해오던 대로 전투를 치르기로 했다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#0].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No need to gamble when we most likely have the upper hand anyway.\nWe decide to fight them as we always do.
   PL: Nie trzeba ryzykować zakładu, ten wróg jest do pokonania.\nPostanowiliśmy walczyć jak zawsze.
261. [Wydarzenie [10813] — opcja 2 — opcja wyboru] 내기한다.\n<size=75%><color=#a16a3b>동전 5개 이상 보유 시 선택 가능</color></size>
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#1].message
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Make a wager.\n<size=75%><color=#a16a3b>Choice unlocked when carrying 5 or more coin(s)</color></size>
   PL: Założyć się.\n<size=75%><color=#a16a3b>Dostępne, gdy masz co najmniej 5 monet</color></size>
262. [Wydarzenie [10813] — opcja 2 — podpowiedź efektu] 색욕, 탐식 유리 판정 진행. 판정 성공 시 동전 획득. 판정 실패 시 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust and Gluttony Advantage check. Pass to gain coin(s), fail to lose coin(s).
   PL: Test z ułatwieniem (Żądza, Obżarstwo). Sukces: otrzymujesz monety. Porażka: tracisz monety

## Wydarzenie interaktywne [1081302]: 막바지_보너스_내기_패배 (ActionEvents-a1c8p2)
- plik gry: `ActionEvents-a1c8p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

263. [Wydarzenie [1081302] — nazwa] 막바지_보너스_내기_패배
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].name
   limit: do 40 znaków
   EN: 막바지_보너스_내기_패배
   PL: Na_finiszu_bonus_zakład_przegrana
264. [Wydarzenie [1081302] — opis] 꼭 동전을 줄 이유가 있을까?\n어차피 다시 싸워서 이기면 동전을 되찾을 수 있다.\n아니, 그뿐만 아니라 상대 후보자의 동전까지 얻을 수 있겠지.\n\n하지만… 그래도 되는 걸까?
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I mean, do we <i>have</i> to hand over our coins?\nWhy don't we just beat them up and take our coins back?\nActually... hey, nothing's stopping us from beating them up and taking <i>their</i> coins, too!\n\nThe question is... should we?
   PL: Czy naprawdę musimy oddawać monety?\nI tak, jeśli znów stoczymy walkę i wygramy, odzyskamy je.\nCo więcej, zdobędziemy też monety przeciwnika.\n\nAle… czy tak można?
265. [Wydarzenie [1081302] — opcja 1 — opcja wyboru] 싸운다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].options[#0].message
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Wydarzenie [1081302] — opcja 1 — podpowiedź efektu] - 전투 발생. 승리 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].options[#0].messageDesc
   limit: do 120 znaków
   EN: - Begin a combat encounter. Win to gain coin(s).
   PL: - Rozpoczyna się walka. Po zwycięstwie otrzymujesz monety
267. [Wydarzenie [1081302] — opcja 1 — wariant 1 — rezultat wyboru] ‘훌륭한 판단의 표본이십니다, 관리자님!’\n‘어헝… 관리자 나리… 어찌 이리 악한 짓을 저지르는 것인 겐가…’\n\n수감자들이 저마다 반응을 보이며 상대 후보자를 향해 달려들었다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].options[#0].result[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Another day, another excellent display of a highly discerning judgement call, Executive Manager!'\n'Sob... Manager Esquire... wherefore dost thou commit such villainy...?'\n\nThe Sinners comment on my decision before rushing at the opposing candidate.
   PL: “Oto wzór trafnego osądu, Kierowniku!”\n“Uuu… Mości Kierowniku… czemuż dopuszczasz się takiej niegodziwości…”\n\nGrzesznicy zareagowali każdy po swojemu i rzucili się na przeciwnika.
268. [Wydarzenie [1081302] — opcja 2 — opcja wyboru] 물러난다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].options[#1].message
   limit: do 120 znaków
   EN: Back off.
   PL: Wycofać się.
269. [Wydarzenie [1081302] — opcja 2 — wariant 1 — rezultat wyboru] 승부를 겨뤘다면, 정정당당하게 결과를 받아들여야지.\n\n동전을 뒤로 하고 쓸쓸히 자리를 떠났다.
   źródło: ActionEvents-a1c8p2.json :: dataList[id=1081302].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They won the game fair and square. Let's accept our defeat with grace and move on.\n\nWe leave the coins and move on, albeit reluctantly.
   PL: Skoro się zmierzyliśmy, trzeba uczciwie przyjąć wynik.\n\nZostawiliśmy monety i ze smutkiem odeszliśmy.

## Wydarzenie interaktywne [130802]: Faelantern (ActionEvents-a1c9p1)
- plik gry: `ActionEvents-a1c9p1.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

270. [Wydarzenie [130802] — nazwa] 요정초롱
   źródło: ActionEvents-a1c9p1.json :: dataList[id=130802].name
   limit: do 40 znaków
   EN: Faelantern
   PL: Wróżkowa Latarnia
271. [Wydarzenie [130802] — opis] “자, 잠시만. 얘 왜 이래? 거울 던전에서 봤을 때랑, 좀 다르지 않아?”\n“…구태여 따지자면, 굴절철도… 그곳에서 보았을 때와 비슷하구료.”\n\n“...호엔하임이 해당 분야에 대한 흥미가 있음은 사실이지만…”\n\n“그 흥미를 결과로 실현할 정도로 뛰어난 천재는 아니예요”\n“그럼 이건 도대체...”\n\n“잠시만, 여기 누가 뭘 남겨둔 것 같은데?”\n“음. 노트를 찢어 끼워둔 것으로 보인다. 잘 보이도록 형광 도료까지 발라두었군.”\n\n우리가 오는 건 몰랐을 테니, 아마도 생존자에게 남긴 쪽지일 것이다.\n읽어서 나쁠 건 없겠지.\n\n- 특이 사항 기록 \n작성자 : LCD 부서, 현장추리팀 팀장 모제스.\n\n해당 개체는 습격이 진행 중일 때 갑작스럽게 격리실에서 탈출했다.\n아직 발견하지 못한 특이사항으로 보여, 기록을 남긴다.
   źródło: ActionEvents-a1c9p1.json :: dataList[id=130802].desc
   limit: do 1230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "H-hang on. What's going on with this thing? It doesn't feel like the same entity we ran into in the Mirror Dungeon!"\n"... If we are to delve deeper, it appears to mirror the one we encountered in the Refraction Railway."\n\n"... While Hohenheim does harbor some interest in this subject..."\n\n"He is not great enough a genius to turn that curiosity into reality."\n"Then why could this possibly be happening...?"\n\n"Hold on—someone left this here."\n"Hm. It seems to be a torn page of a note. It's covered in fluorescent paint so it would be easier to spot."\n\nWhoever left it couldn't have known we were coming. It's probably a note meant for possible survivors.\nNo reason not to read it.\n\n- Observation Record: Irregularities\nWritten by Moses, LCD On-site Investigative Reasoning Team Leader\n\nThis entity abruptly escaped its containment unit during the assault.\nReaders of this note should be warned that this entity shows some irregularities that have not been observed previously.
   PL: “Z-zaraz, chwila. Co jej się stało? Nie wygląda trochę inaczej niż w Lochach Lustra?”\n“…Jeśli już dociekać, zda się bliższa tej, którą widzieliśmy w Kolei Refrakcyjnej.”\n\n“…To prawda, że Hohenheim interesuje się tą dziedziną, ale…”\n\n“nie jest aż takim geniuszem, żeby przekuć to zainteresowanie w wyniki.”\n“To w takim razie co to jest…”\n\n“Chwila, ktoś tu chyba coś zostawił.”\n“Hm. Wyrwana z notesu kartka, wetknięta tutaj. Pokryta nawet farbą fluorescencyjną, żeby była dobrze widoczna.”\n\nAutor nie mógł wiedzieć, że tu przyjdziemy, więc pewnie to notatka dla ocalałych.\nPrzeczytanie jej nie zaszkodzi.\n\n- Zapis szczególnych obserwacji\nSporządził: Moses, szef Zespołu Dedukcji Terenowej, dział LCD.\n\nObiekt nagle uciekł z izolatki w trakcie ataku.\nWygląda na to, że to cecha szczególna, której dotąd nie odnotowano, więc zostawiam zapis.
272. [Wydarzenie [130802] — opcja 1 — opcja wyboru] 기록을 계속 읽는다
   źródło: ActionEvents-a1c9p1.json :: dataList[id=130802].options[#0].message
   limit: do 120 znaków
   EN: Keep reading the record
   PL: Czytać zapis dalej
273. [Wydarzenie [130802] — opcja 1 — wariant 1 — rezultat wyboru] 시설 내의 직원이 다수 사망하자, 요정초롱이 격리실을 탈출했다.\n\nLCE의 환상체 관리법에 따르면, 이러한 탈출은 본래 적성치가 낮은 직원이 LCE E.G.O::초롱에 대해 75% 이상의 감응도를 보였거나, 혹은 작업 결과가 ‘매우 좋음’ 이상으로 기록되었을 경우에만 발생한 사례로 확인되더군.\n\n죽음을 원인으로 탈출한 요정초롱은, 기존처럼 매혹된 대상을 개별적으로 포식하던 양상에서 벗어나, 한 번의 행동으로 복수의 대상을 포식하기 시작했다.\n아마도 자신의 예비 식량이 급격히 소모되고 있다고 인식했기 때문일 테지.\n\n에즈라가 미끼… LCB 관찰일지에 ‘푸른 요정’이라 명명된 개체를 두 차례 파괴한 이후, 요정초롱의 공격성이 높아졌다.\n해당 시점에서, 에즈라가 요정초롱의 매혹에 영향을 받지 않았다.\n\n관찰 결과, '푸른 요정'을 7초 이상 주시한 후, 머리부터 파괴한 자는 영향을 받지 않게 된다는 가설을 수립할 수 있었다.\n파괴한 자에 한정된다는 점에서 대다수의 연구원들에게 도움이 되지 못할 테지만, 혹시 모르니 기록에 남겨두지.\n\n추신 : 식별한 개체가 한명인 경우, 경계하듯 관찰하며 매혹을 시도하지 않았다. 다만, 사례가 적어 추가적인 확인은 필요할 테지.\n\n“도움 되는 정보가 상당히 많군.”\n“뭐. 어떻게 상대해야할지 대충 알겠네.”\n\n<…좋아. 이 기록을 참고해서, 다시 제압해보자.>
   źródło: ActionEvents-a1c9p1.json :: dataList[id=130802].options[#0].result[#0]
   limit: do 2250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When a high number of employees within the Research Facility were killed, the Faelantern breached containment.\n\nUnder the LCE's Abnormality control protocols, such an escape is known to occur only when an employee with inherently low aptitude exhibits an Attunement level exceeding 75% with LCE E.G.O::Faelantern, or when the outcome of the managerial work is determined to be above "Very Good."\n\nThe Faelantern, whose escape was triggered by deaths around it, has deviated from its expected behavior pattern of preying on charmed victims one by one, and instead has begun consuming multiple targets all at once.\nPresumably, the entity must have realized that its food reserves were being rapidly depleted.\n\nAfter Ezra destroyed the bai... amending: After Ezra destroyed the luring unit twice (designated as "Blue Fairy" in the LCB Observation Log), the Faelantern's aggressiveness significantly increased. At that point, Ezra was no longer affected by its charm.\n\nBased on these observations, I was able to establish a hypothesis that anyone who observes the "Blue Fairy" for at least 7 seconds and then immediately destroys its head becomes immune to its influence. As this effect applies only to the individual who destroys it, this information may not be of much use to most researchers; however, I shall leave a note of it to be consulted should the need arise.\n\nAddendum: When the Faelantern identified only a single individual, it did not attempt to charm them, and instead, appeared wary enough to simply watch them. Yet, due to the limited sample size, further confirmation will be necessary.\n\n"That's quite a bit of useful tips."\n"Well... Now I think I've got a rough idea of how to deal with it."\n\n<... All right. Let's refer to this record for the intel and try suppressing it again.>
   PL: Kiedy zginęła duża część personelu placówki, Wróżkowa Latarnia uciekła z izolatki.\n\nWedług zasad postępowania z Anomaliami LCE do takiej ucieczki dochodziło dotąd wyłącznie wtedy, gdy pracownik o niskich predyspozycjach wykazał ponad 75% dostrojenia do LCE E.G.O::Latarnia albo gdy wynik pracy odnotowano jako co najmniej ‘Bardzo dobry’.\n\nWróżkowa Latarnia, która uciekła z powodu śmierci, odeszła od dotychczasowego wzorca pożerania zauroczonych ofiar pojedynczo i zaczęła pożerać wiele celów jednym ruchem.\nZapewne dlatego, że dostrzegła, jak gwałtownie kurczą się jej zapasy pożywienia.\n\nGdy Ezra dwukrotnie zniszczyła przynętę… obiekt nazwany w dzienniku obserwacji LCB ‘Błękitną Wróżką’, agresja Wróżkowej Latarni wzrosła.\nOd tej chwili urok Wróżkowej Latarni przestał działać na Ezrę.\n\nNa podstawie obserwacji można było postawić hipotezę, że kto przez co najmniej 7 sekund wpatruje się w ‘Błękitną Wróżkę’, a potem zniszczy ją, zaczynając od głowy, staje się odporny na jej wpływ.\nPonieważ dotyczy to wyłącznie niszczącego, większości badaczy na nic się to nie zda, ale na wszelki wypadek zostawiam zapis.\n\nP.S. Gdy obiekt namierzył tylko jedną osobę, nie próbował jej oczarować, tylko obserwował ją czujnie. Przypadków było jednak niewiele, więc trzeba to jeszcze potwierdzić.\n\n“Całkiem sporo przydatnych informacji.”\n“No. Mniej więcej wiem już, jak się z tym zmierzyć.”\n\n<…Dobra. Korzystając z tego zapisu, spróbujmy ją znów stłumić.>

## Wydarzenie interaktywne [877401]: 아파하는 테디 선택지 선택 이벤트 (ActionEvents-a1c9p2)
- plik gry: `ActionEvents-a1c9p2.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

274. [Wydarzenie [877401] — nazwa] 아파하는 테디 선택지 선택 이벤트
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].name
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Wydarzenie [877401] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].subDesc
   limit: do 120 znaków
   EN: 사용 안하는 텍스트
   PL: Tekst nieużywany
276. [Wydarzenie [877401] — opis] 뾰족한 못이 잔뜩 박힌 곰 인형이 아련한 기색으로 우리를 바라본다.
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Wydarzenie [877401] — opcja 1 — opcja wyboru] 안아준다.
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].options[#0].message
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Wydarzenie [877401] — opcja 1 — podpowiedź efektu] 선택 시, 환상체 합 위력 감소. 색욕 판정 성공 시, 판정한 인격 체력 약간 감소하고 정신력 대폭 회복
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].options[#0].messageDesc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Wydarzenie [877401] — opcja 2 — opcja wyboru] 시선을 피한다.
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].options[#1].message
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Wydarzenie [877401] — opcja 2 — podpowiedź efektu] 선택 시, 모든 인격 정신력 감소
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].options[#1].messageDesc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Wydarzenie [877401] — opcja 2 — wariant 1 — rezultat wyboru] 못이 너무나 위협적이었던 탓일까.\n\n아무도 곰 인형에게 다가가려 하지 않았다.\n\n곰 인형이 상처 받은 듯 몸을 축 늘어뜨리자.\n\n대부분의 수감자들이 마음 아프다는 표정을 지었다.
   źródło: ActionEvents-a1c9p2.json :: dataList[id=877401].options[#1].result[#0]
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971068]: Punish the You branch Heishou. (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

282. [Wydarzenie [971068] — nazwa] 흑수-유에게 벌을 내린다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].name
   limit: do 50 znaków
   EN: Punish the You branch Heishou.
   PL: Ukarać Heishou z Gałęzi You.
283. [Wydarzenie [971068] — opis] "마침 잘 왔네. 조언을 해줬으면 좋겠어."\n\n시끌시끌한 공간에 들어섰나 싶더니, 서로 다른 흑수 둘이서 충혈된 눈으로 서로를 바라보고 있었다.\n\n자초지종을 들어보니, 시춘의 휘하에 있는 흑수 - 유 중 하나가 다른 흑수와 마찰을 빚은 것 같다.\n\n"...라고 해. 하아, 둘 다 내 휘하라 다행이지. 아니었으면 단순한 벌로 끝내지 못했을 거야."\n\n시춘의 말 대로, 그들 중 소란의 단초를 제공한 흑수 - 유에게 벌을 내리는 것으로 상황을 마무리 하기로 한 것 같다.\n\n"어떤 방법으로 하는게 좋겠어?"
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hey, you've come at just the right time. Listen, I need your advice."\n\nWe walked into a room with two Heishou glaring at each other, both of their buggy eyes bloodshot and clearly angry.\n\nThey explained to me that a Heishou of the You branch, in service of Xichun, happened to get into a kerfuffle with another Heishou.\n\n"... And that's about the gist of it. Good thing they're both from my branches. A simple punishment wouldn't have been enough otherwise."\n\nLike Xichun said, it seemed that they had decided to punish the Heishou of the You branch, who started the fight.\n\n"How should I go about this?"
   PL: “Dobrze, że jesteś. Przyda mi się rada.”\n\nLedwie weszliśmy do gwarnego pomieszczenia, zobaczyliśmy dwóch Heishou, którzy mierzyli się przekrwionymi oczami.\n\nZ relacji wynikało, że jeden z Heishou z Gałęzi You, podległej Xichun, wdał się w zatarg z innym Heishou.\n\n“…Tak to wyglądało. Ech, dobrze, że obaj są pod moją komendą. Inaczej nie skończyłoby się na zwykłej karze.”\n\nJak powiedziała Xichun, postanowiono zakończyć sprawę, karząc Heishou z Gałęzi You, który wywołał awanturę.\n\n“Jak najlepiej to zrobić?”
284. [Wydarzenie [971068] — opcja 1 — opcja wyboru] 흑수 - 유의 앞발, 혈염도를 압수한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].options[#0].message
   limit: do 120 znaków
   EN: Take the Heishou - You's talon—the Xueyan Blade.
   PL: Skonfiskować przednią łapę Heishou z Gałęzi You, Ostrze krwawego płomienia.
285. [Wydarzenie [971068] — opcja 1 — podpowiedź efektu] 분노 · 탐식 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Gluttony Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Oparzenie)
286. [Wydarzenie [971068] — opcja 2 — opcja wyboru] 죄를 뉘우치라는 의미에서 결박된 상태로 일주일 간 근신 처분을 내린다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].options[#1].message
   limit: do 120 znaków
   EN: Sentence the Heishou to a weeklong detention in binds.
   PL: Na znak skruchy skazać go na tydzień odosobnienia w więzach.
287. [Wydarzenie [971068] — opcja 2 — wariant 1 — rezultat wyboru] "...흠. 그래. 나도 그렇게 생각했었긴 했어."\n\n조언한 대로, 시춘은 그에게 근신 처분을 내렸다.\n\n"뜻을 따르겠습니다. 두 번 다시 이런 일은 없게... 하겠습니다."\n\n흑수-유는  기꺼이 자신의 양팔을 결박했다.\n\n...시춘은 만족스럽지 못한 것 같다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].options[#1].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Hm, yeah. That's what I was thinking of doing, too."\n\nXichun sentenced the Heishou to a detention.\n\n"Your will is my command. No same incident shall ever occur again, I promise.\n\nThe Heishou of the You branch gladly tied their own arms together.\n\n... Xichun doesn't seem to find this resolution satisfying.
   PL: “…Hm. No tak. Też o tym myślałam.”\n\nZgodnie z radą Xichun skazała go na odosobnienie.\n\n“Poddaję się twej woli. Coś takiego już nigdy… się nie powtórzy.”\n\nHeishou z Gałęzi You sam ochoczo skrępował sobie obie ręce.\n\n…Xichun nie wygląda na zadowoloną.

## Wydarzenie interaktywne [971069]: Suspicious Red Cloth (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

288. [Wydarzenie [971069] — nazwa] 수상한 붉은 천
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].name
   limit: do 40 znaków
   EN: Suspicious Red Cloth
   PL: Podejrzana czerwona tkanina
289. [Wydarzenie [971069] — opis] 수업이 모두 끝난 어느 오후.\n\n시춘이 수감자들을 자신의 집무실로 초대했다.\n\n어느 수감자가 바닥에 떨어진 붉은 천에 대해 묻자 가시춘이 고개를 갸웃 거렸다.\n\n"그건 내 물건이 아니야. 이상하다... 전 가모의 물건은 전부 치웠을 텐데..."\n\n붉은 천은 기분 나쁜 피(오혈)로 흠뻑 젖어 있었다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One after-school afternoon.\n\nXichun invited the Sinners to her office.\n\nOne of the Sinners notices a piece of red cloth on the ground, and inquires about it—but she only tilts her head curiously.\n\n"That's not mine. That's... weird. I thought I cleared out all of the former Jia Mu's stuff..."\n\nThe red cloth was soaked in what appeared to be ominous, tarnished blood.
   PL: Pewne popołudnie, gdy skończyły się już wszystkie lekcje.\n\nXichun zaprosiła Grzeszników do swojego gabinetu.\n\nGdy jeden z Grzeszników zapytał o czerwoną tkaninę leżącą na podłodze, Jia Xichun przekrzywiła głowę.\n\n“To nie moje. Dziwne… Przecież wyniosłam wszystkie rzeczy poprzedniej Jia Mu…”\n\nTkanina była przesiąknięta odrażającą krwią (skażoną krwią).
290. [Wydarzenie [971069] — opcja 1 — opcja wyboru] 필요 없다면 가져가겠다고 말한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].options[#0].message
   limit: do 120 znaków
   EN: Offer to take it with us if she has no need for it.
   PL: Powiedzieć, że skoro jej niepotrzebna, to ją weźmiemy.
291. [Wydarzenie [971069] — opcja 1 — podpowiedź efektu] 오만 · 탐식 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride & Gluttony Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Cięcie)
292. [Wydarzenie [971069] — opcja 2 — opcja wyboru] 우리는 필요 없다고 말한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].options[#1].message
   limit: do 120 znaków
   EN: Tell her that we don't need it.
   PL: Powiedzieć, że nam niepotrzebna.
293. [Wydarzenie [971069] — opcja 2 — wariant 1 — rezultat wyboru] "그래. 그럼 이건 치워버리자."\n\n기분 나쁜 물건이라 생각했는지 시춘은 하인을 불러 붉은 천을 태워버리라고 명했다.\n\n하인의 표정이 묘한 분위기로 바뀐 것 같았지만... 크게 신경 쓸 일은 아닌 것 같다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].options[#1].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Gotcha. Then let's get this thing out of here."\n\nJia Xichun summons a servant to take the red cloth and burn it away, disturbed by its presence.\n\nAt her request, the servant makes a strange face... but it's probably no big deal.
   PL: “Dobra. To się jej pozbądźmy.”\n\nNajwyraźniej uznawszy tkaninę za odrażającą, Xichun wezwała sługę i kazała ją spalić.\n\nWyraz twarzy sługi jakoś dziwnie się zmienił… ale to chyba nic ważnego.

## Wydarzenie interaktywne [971070]: Office Hours for Jia Xichun (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

294. [Wydarzenie [971070] — nazwa] 가시춘 학생의 수업 복습
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].name
   limit: do 40 znaków
   EN: Office Hours for Jia Xichun
   PL: Powtórka lekcji uczennicy Jia Xichun
295. [Wydarzenie [971070] — opis] 가주의 재목임을 증명하기 위해, 가시춘은 오늘도 열심히 수업을 들었다.\n\n수업이 모두 끝난 방과후.\n\n가시춘이 수업을 진행한 수감자들에게 찾아갔다.\n\n"오늘 가르쳐 줬던 거 말인데. 이해가 안 되는 부분이 있어서..."\n\n수감자들... 아니, 선생들은 기꺼이 가시춘의 질문에 귀를 기울였다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's another day of classes for Jia Xichun, who's trying her best to prove her right to be the Family Hierarch.\n\nAfter class...\n\n... Jia Xichun came to visit the Sinners who taught today's classes.\n\n"Guys, is it office hours? There were some things I didn't quite understand about today's class..."\n\nThe Sinners... or, rather, the teachers, turned to pay attention to Jia Xichun's questions.
   PL: Żeby udowodnić, że nadaje się na głowę rodu, Jia Xichun i dziś pilnie słuchała lekcji.\n\nPo zajęciach.\n\nJia Xichun przyszła do Grzeszników, którzy prowadzili lekcje.\n\n“Co do dzisiejszej lekcji. Jest coś, czego nie rozumiem…”\n\nGrzesznicy… nie, nauczyciele chętnie wysłuchali pytań Jia Xichun.
296. [Wydarzenie [971070] — opcja 1 — opcja wyboru] 지(智)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#0].message
   limit: do 120 znaków
   EN: Explain Zhi—Wisdom (智).
   PL: Wyjaśnić, czym jest Mądrość.
297. [Wydarzenie [971070] — opcja 1 — podpowiedź efektu] 선택 시, 지(智)와 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Zhi (智) related E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift związany z Mądrością
298. [Wydarzenie [971070] — opcja 1 — wariant 1 — rezultat wyboru] "재적일에 이동하는 방들이 어떤 규칙과 예외를 갖고 움직이는지 알기 위해선..."\n\n"보이는 것에 의존하지 않고 마음이 따라가는 대로 움직이다 보면..."\n\n"따라서 물리적인 고통보다, 정신적으로 충격을 줄 수 있다면..."\n\n지(智)를 담당하는 수감자 몇몇이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#0].result[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "In order to understand the patterns and exceptions by which the mobile rooms operate on Restructuring Days..."\n\n"By following the guidance of your heart instead of relying solely on sight..."\n\n"And that is precisely why psychological shock is a much more superior method than physical pain..."\n\nSome Sinners who specialized in "Zhi" step up to answer her questions.\n\nAfter a few exchanges, Xichun gives us a confident nod.\n\n"Thanks. I'll be back if there's anything else I didn't quite get."
   PL: “Żeby zrozumieć, według jakich reguł i wyjątków przemieszczają się pokoje w Dniu Przebudowy…”\n\n“Jeśli nie polegać na tym, co widać, tylko iść tam, dokąd prowadzi serce…”\n\n“Zatem jeśli zamiast fizycznego bólu zadać wstrząs psychiczny…”\n\nNa pytania Jia Xichun odpowiedziało kilku Grzeszników od Mądrości.\n\nPo kilku pytaniach i odpowiedziach Xichun pokiwała głową, jakby wszystko zrozumiała.\n\n“Dzięki. Jak czegoś nie zrozumiem, znowu zapytam.”
299. [Wydarzenie [971070] — opcja 2 — opcja wyboru] 용(勇)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#1].message
   limit: do 120 znaków
   EN: Explain Yong—Courage (勇).
   PL: Wyjaśnić, czym jest Odwaga.
300. [Wydarzenie [971070] — opcja 2 — podpowiedź efektu] 선택 시, 용(勇)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Yong (勇) related E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift związany z Odwagą
301. [Wydarzenie [971070] — opcja 2 — wariant 1 — rezultat wyboru] "우선 침착하는 거죠. 주변을 살펴보면 분명 단서가 있고, 그곳에서 주사위... 아, 아니."\n\n"여기선~ 기세가 중요한 거야. 패가 안 좋아도 뻔뻔하게 웃다 보면..."\n\n"그러니까! 눈깔에 힘을 주는 게 훨씬 중요..."\n\n용(勇)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#1].result[#0]
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "First step is to take a deep breath and look around. There has to be a clue somewhere around you, and a good dice roll can—Ah, I mean—"\n\n"It's all about confidence, mmkay? Keep up that radiant smile, even if you've got dealt a terrible hand..."\n\n"Right, lass! Remember, it's all in that glare..."\n\nSome Sinners who specialized in "Yong" stepped up to answer her questions.\n\nAfter a few exchanges, Xichun gives us a confident nod.\n\n"Thanks. I'll be back if there's anything else I didn't quite get."
   PL: “Przede wszystkim spokój. Jak się rozejrzeć, na pewno znajdzie się jakaś wskazówka, a wtedy kości… Ach, nie.”\n\n“Tu liczy się~ tupet. Nawet przy kiepskich kartach wystarczy bezczelnie się uśmiechać…”\n\n“No właśnie! Najważniejsze to porządnie wytrzeszczyć gały…”\n\nNa pytania Jia Xichun odpowiedzieli Grzesznicy od Odwagi.\n\nPo kilku pytaniach i odpowiedziach Xichun pokiwała głową, jakby wszystko zrozumiała.\n\n“Dzięki. Jak czegoś nie zrozumiem, znowu zapytam.”
302. [Wydarzenie [971070] — opcja 3 — opcja wyboru] 인(仁)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#2].message
   limit: do 120 znaków
   EN: Explain Ren—Humanity (仁).
   PL: Wyjaśnić, czym jest Człowieczeństwo.
303. [Wydarzenie [971070] — opcja 3 — podpowiedź efektu] 선택 시, 인(仁)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Ren (仁) related E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift związany z Człowieczeństwem
304. [Wydarzenie [971070] — opcja 3 — wariant 1 — rezultat wyboru] "거울 속의 비친 왼손잡이는 그대의 악수를 받을 줄 모른 왼손잡이라..."\n\n"해결사 악비는 말일세! 동료들과 서로 끈끈한 정을 나누기 위해..."\n\n"그러니까 어. 시. 로 봐야 어. 이. 할 수 있다는 얘기다."\n\n"...어린 아이의 시선으로 봐야 어린 아이를 이해할 수 있다고 하시네요."\n\n인(仁)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#2].result[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The left-handed self in the mirror is a left-handed self who knows not to receive your handshake..."\n\n"If I am to speak upon the subject of the honorable Fixer Yue Fei, verily, it could be said that he boasted a bond most loyal with his compatriots..."\n\n"So you've got to look through a K.L. to U.K."\n\n"... So you've got to look through a kid's lens to understand kids, she says."\n\nSome Sinners who specialized in "Ren" stepped up to answer her questions.\n\nAfter a few exchanges, Xichun gives us a confident nod.\n\n"Thanks. I'll be back if there's anything else I didn't quite get."
   PL: “Leworęczny w lustrze to leworęczny, co nie umie przyjąć mego uścisku dłoni…”\n\n“Fikser Yue Fei, powiadam! Aby zadzierzgnąć z towarzyszami serdeczną więź…”\n\n“Czyli trzeba patrzeć O.D., żeby Z.D.”\n\n“…Mówi, że trzeba patrzeć oczami dziecka, żeby zrozumieć dziecko.”\n\nNa pytania Jia Xichun odpowiedzieli Grzesznicy od Człowieczeństwa.\n\nPo kilku pytaniach i odpowiedziach Xichun pokiwała głową, jakby wszystko zrozumiała.\n\n“Dzięki. Jak czegoś nie zrozumiem, znowu zapytam.”

## Wydarzenie interaktywne [971071]: Office Hours for Jia Xichun (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

305. [Wydarzenie [971071] — nazwa] 가시춘 학생의 수업 복습
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].name
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Wydarzenie [971071] — opis] 가주의 재목임을 증명하기 위해, 가시춘은 오늘도 열심히 수업을 들었다.\n\n수업이 모두 끝난 방과후.\n\n가시춘이 수업을 진행한 수감자들에게 찾아갔다.\n\n"오늘 가르쳐 줬던 거 말인데. 이해가 안 되는 부분이 있어서..."\n\n수감자들... 아니, 선생들은 기꺼이 가시춘의 질문에 귀를 기울였다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Wydarzenie [971071] — opcja 1 — opcja wyboru] 지(智)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#0].message
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Wydarzenie [971071] — opcja 1 — podpowiedź efektu] 선택 시, 지(智)와 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#0].messageDesc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Wydarzenie [971071] — opcja 1 — wariant 1 — rezultat wyboru] "재적일에 이동하는 방들이 어떤 규칙과 예외를 갖고 움직이는지 알기 위해선..."\n\n"보이는 것에 의존하지 않고 마음이 따라가는 대로 움직이다 보면..."\n\n"따라서 물리적인 고통보다, 정신적으로 충격을 줄 수 있다면..."\n\n지(智)를 담당하는 수감자 몇몇이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#0].result[#0]
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Wydarzenie [971071] — opcja 2 — opcja wyboru] 용(勇)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#1].message
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Wydarzenie [971071] — opcja 2 — podpowiedź efektu] 선택 시, 용(勇)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#1].messageDesc
   (powtórzenie elementu 300 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Wydarzenie [971071] — opcja 2 — wariant 1 — rezultat wyboru] "우선 침착하는 거죠. 주변을 살펴보면 분명 단서가 있고, 그곳에서 주사위... 아, 아니."\n\n"여기선~ 기세가 중요한 거야. 패가 안 좋아도 뻔뻔하게 웃다 보면..."\n\n"그러니까! 눈깔에 힘을 주는 게 훨씬 중요..."\n\n용(勇)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#1].result[#0]
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Wydarzenie [971071] — opcja 3 — opcja wyboru] 인(仁)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#2].message
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Wydarzenie [971071] — opcja 3 — podpowiedź efektu] 선택 시, 인(仁)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#2].messageDesc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Wydarzenie [971071] — opcja 3 — wariant 1 — rezultat wyboru] "거울 속의 비친 왼손잡이는 그대의 악수를 받을 줄 모른 왼손잡이라..."\n\n"해결사 악비는 말일세! 동료들과 서로 끈끈한 정을 나누기 위해..."\n\n"그러니까 어. 시. 로 봐야 어. 이. 할 수 있다는 얘기다."\n\n"...어린 아이의 시선으로 봐야 어린 아이를 이해할 수 있다고 하시네요."\n\n인(仁)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971071].options[#2].result[#0]
   (powtórzenie elementu 304 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971072]: Office Hours for Jia Xichun (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

316. [Wydarzenie [971072] — nazwa] 가시춘 학생의 수업 복습
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].name
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Wydarzenie [971072] — opis] 가주의 재목임을 증명하기 위해, 가시춘은 오늘도 열심히 수업을 들었다.\n\n수업이 모두 끝난 방과후.\n\n가시춘이 수업을 진행한 수감자들에게 찾아갔다.\n\n"오늘 가르쳐 줬던 거 말인데. 이해가 안 되는 부분이 있어서..."\n\n수감자들... 아니, 선생들은 기꺼이 가시춘의 질문에 귀를 기울였다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Wydarzenie [971072] — opcja 1 — opcja wyboru] 지(智)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#0].message
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Wydarzenie [971072] — opcja 1 — podpowiedź efektu] 선택 시, 지(智)와 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#0].messageDesc
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Wydarzenie [971072] — opcja 1 — wariant 1 — rezultat wyboru] "재적일에 이동하는 방들이 어떤 규칙과 예외를 갖고 움직이는지 알기 위해선..."\n\n"보이는 것에 의존하지 않고 마음이 따라가는 대로 움직이다 보면..."\n\n"따라서 물리적인 고통보다, 정신적으로 충격을 줄 수 있다면..."\n\n지(智)를 담당하는 수감자 몇몇이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#0].result[#0]
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Wydarzenie [971072] — opcja 2 — opcja wyboru] 용(勇)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#1].message
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Wydarzenie [971072] — opcja 2 — podpowiedź efektu] 선택 시, 용(勇)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#1].messageDesc
   (powtórzenie elementu 300 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Wydarzenie [971072] — opcja 2 — wariant 1 — rezultat wyboru] "우선 침착하는 거죠. 주변을 살펴보면 분명 단서가 있고, 그곳에서 주사위... 아, 아니."\n\n"여기선~ 기세가 중요한 거야. 패가 안 좋아도 뻔뻔하게 웃다 보면..."\n\n"그러니까! 눈깔에 힘을 주는 게 훨씬 중요..."\n\n용(勇)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#1].result[#0]
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Wydarzenie [971072] — opcja 3 — opcja wyboru] 인(仁)에 대해서 설명한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#2].message
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Wydarzenie [971072] — opcja 3 — podpowiedź efektu] 선택 시, 인(仁)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#2].messageDesc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Wydarzenie [971072] — opcja 3 — wariant 1 — rezultat wyboru] "거울 속의 비친 왼손잡이는 그대의 악수를 받을 줄 모른 왼손잡이라..."\n\n"해결사 악비는 말일세! 동료들과 서로 끈끈한 정을 나누기 위해..."\n\n"그러니까 어. 시. 로 봐야 어. 이. 할 수 있다는 얘기다."\n\n"...어린 아이의 시선으로 봐야 어린 아이를 이해할 수 있다고 하시네요."\n\n인(仁)을 담당하는 수감자들이 나서서 가시춘의 질문에 대답했다.\n\n몇 번의 문답을 나누자, 시춘은 이해했다는 듯 고개를 끄덕였다.\n\n"고마워. 이해가 안 되는 부분이 생기면 또 물어 볼게.
   źródło: ActionEvents-cultivation.json :: dataList[id=971072].options[#2].result[#0]
   (powtórzenie elementu 304 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971073]: Someone fenced Heishou Pack - Wu Branch gear (ActionEvents-cultivation)
- plik gry: `ActionEvents-cultivation.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

327. [Wydarzenie [971073] — nazwa] 장물로 나온 흑수 - 오의 장비
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].name
   limit: do 60 znaków
   EN: Someone fenced Heishou Pack - Wu Branch gear
   PL: Sprzęt Heishou z Gałęzi Wu u pasera
328. [Wydarzenie [971073] — opis] 8구 뒷골목의 암시장엔 신기하고 위험한 물건들로 가득했다.\n\n머리가 좋아지는 대신 머리카락이 빠지는 환.\n\n온갖 산해진미를 맛 본 자의 충.\n\n개중에서 눈에 띄는 건...\n\n"...? 저게 저기에 왜 있죠?"\n\n"단테, 저거 딱 봐도 장물인 것 같은데... 잘만하면 우리가 쓱싹, 할 수 있지 않을까?"
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The black market of District 8 Backstreets were full of interesting yet dangerous items.\n\nBoluses that make you smarter at the cost of hair loss.\n\nAn Anamnaworm of someone who has tasted all kinds of wonderful cuisines.\n\nBut the one that stood out to us was...\n\n"...? What's that doing there?"\n\n"Dante, that thing's clearly been fenced. Maybe we can... "yoink" it, if ya know what I mean?"
   PL: Czarny rynek w Zaułkach Dystryktu 8 pełen był dziwnych i niebezpiecznych towarów.\n\nPigułka, po której się mądrzeje, ale łysieje.\n\nRobak kogoś, kto skosztował wszelkich wykwintnych przysmaków.\n\nA najbardziej w oczy rzucało się…\n\n“…? Co to tu robi?”\n\n“Dante, to na pierwszy rzut oka kradzione… Jakby się dobrze postarać, może dałoby się to po cichu zwinąć?”
329. [Wydarzenie [971073] — opcja 1 — opcja wyboru] 장비를 보고 내 것이라고 호통친다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#0].message
   limit: do 120 znaków
   EN: Admonish the merchant, claim that the gear was stolen from us
   PL: Na widok sprzętu krzyknąć, że to moje.
330. [Wydarzenie [971073] — opcja 1 — podpowiedź efektu] 나태 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)
331. [Wydarzenie [971073] — opcja 2 — opcja wyboru] 장비를 돈 주고 구매한다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#1].message
   limit: do 120 znaków
   EN: Pay for the gear.
   PL: Kupić sprzęt za pieniądze.
332. [Wydarzenie [971073] — opcja 2 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Tremor E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Drżenie)
333. [Wydarzenie [971073] — opcja 2 — wariant 1 — rezultat wyboru] 장물이라는걸 인정시키는 것 보단 조용히 돈을 주고 얻는게 나으리라.\n\n"훌륭한 안목이십니다, 손님."\n\n조금이라도 빨리 처리하고 싶었는지 상인은 장비를 헐값에 허겁지겁 팔았다.\n\n"이건... 확인한 정보에 따르면 '오'의 것과 흡사하군요."\n\n아무래도 우리는 흑수 - 오의 유실 장비를 얻은 것 같다.
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#1].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Better to pay for it without stirring unnecessary trouble about the item being fenced gear and whatnot.\n\n"You've got good eye, sirs and ladies."\n\nThe merchant sold the gear at a dirt-cheap price, clearly wishing to wash his hands of it as soon as possible.\n\n"These... according to confirmed information, bear a resemblance to the gear of the "Wu" branch.\n\nLooks like we just got ourselves some lost Heishou Pack - Wu Branch gear.
   PL: Lepiej po cichu zapłacić, niż udowadniać, że to kradzione.\n\n“Wyborne oko, szanowny kliencie.”\n\nHandlarz, najwyraźniej chcąc się tego jak najszybciej pozbyć, w pośpiechu sprzedał sprzęt za bezcen.\n\n“To… według sprawdzonych informacji przypomina wyposażenie ‘Wu’.”\n\nWygląda na to, że zdobyliśmy zaginiony sprzęt Heishou z Gałęzi Wu.

## Wydarzenie interaktywne [128801]: 128801 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

334. [Wydarzenie [128801] — tytuł] 마지막 기사의 등장
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128801].title
   limit: do 40 znaków
   EN: Enter The Last Knight
   PL: Wejście Ostatniego Rycerza
335. [Wydarzenie [128801] — opis] <i>어느 날 심어둔 보리 이삭이 싹트지 않았다.\n어느 날 호흡 사이에 생명의 냄새를 맡지 못했다.</i>\n\n<i>그렇기에 그는 물살을 거슬러 파도를 사냥한다.\n파도를 찾고, 파도를 꾸짖고, 끝내 부순다.</i>\n\n아미야의 심상을 거친 미약한 기억이 스쳐간 뒤.\n시본이라 불린 기사는 뭍으로 올라온 시테러에게 장창을 휘두른다.\n\n거부감이라도 느끼듯, 몸서리치면서도 기사는 멈추지 않는다.\n\n"너희는 앞길을 막고, 육지를 뒤덮는가."\n"그럴 수 없다."\n"이곳은… 육지다."\n\n기사는 시테러와도 같은 편이 아닌 듯 보인다.\n그렇다면 그와 대화할 수 있지 않을까?
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128801].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>One day, wheat grains he planted did not sprout.\nOne day, he stopped feeling the scent of life between his breaths.</i>\n\n<i>Thus, he rides against the currents, hunting after waves.\nHe seeks the waves, reproaches them, and eventually brings about their destruction.</i>\n\nFaint memories, having blinked through Amiya's fathoms, flash briefly before my eyes,\nand the Seaborn knight wields his great lance against surfaced Sea Terrors.\n\nHe shudders as though with repulsiveness, but he does not stop.\n\n"You obstruct progress and cover the lands."\n"That is impermissible."\n"This is... the land."\n\nThe knight and the Sea Terrors don't necessarily seem to be on the same side.\nPerhaps diplomacy may be a viable solution here?
   PL: <i>Pewnego dnia zasiane kłosy jęczmienia nie wzeszły.\nPewnego dnia między oddechami nie poczuł już zapachu życia.</i>\n\n<i>Dlatego pod prąd poluje na fale.\nSzuka fal, gani je, aż w końcu je kruszy.</i>\n\nGdy przemknęło nikłe wspomnienie, przesączone przez wyobrażenia Amiyi,\nrycerz zwany Seabornem wymachuje długą kopią na Sea Terrory, które wypełzły na brzeg.\n\nWzdryga się, jakby czuł odrazę, a jednak się nie zatrzymuje.\n\n“Tarasujecie drogę i zalewacie ląd.”\n“Nie pozwolę.”\n“To jest… ląd.”\n\nRycerz chyba nie stoi też po stronie Sea Terrorów.\nMoże więc da się z nim porozmawiać?
336. [Wydarzenie [128801] — opcja 1 — opcja wyboru] 광포한 포효를 뚫고, 기사에게 말을 건다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128801].options[#0].message
   limit: do 120 znaków
   EN: Overcome the bellowing roar and try to talk to the knight.
   PL: Przebić się przez wściekły ryk i przemówić do rycerza.
337. [Wydarzenie [128801] — opcja 2 — opcja wyboru] 기사 또한 적일 뿐이다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128801].options[#1].message
   limit: do 120 znaków
   EN: The knight is just an enemy, nothing more.
   PL: Rycerz to też tylko wróg.
338. [Wydarzenie [128801] — opcja 2 — wariant 1 — rezultat wyboru] <i>기사의 포효에 바다는 답하지 않았다.\n그러니 우리의 물음 또한, 기사는 답하지 않을 것이다.</i>
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128801].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>The sea replies to the knight's bellow with silence.\nOur response too, shall be met with the knight's silence.</i>
   PL: <i>Na ryk rycerza morze nie odpowiedziało.\nDlatego i na nasze pytanie rycerz nie odpowie.</i>

## Wydarzenie interaktywne [128802]: 128802 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

339. [Wydarzenie [128802] — tytuł] 마지막 기사의 등장
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128802].title
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Wydarzenie [128802] — opis] 기사를 맹렬히 공격하던 수감자들 움직임이 둔하다.\n\n우리와 기사는 무엇 하나 같은 것이 없음에도...\n희미한 빛 아래, 기사의 포효를 따라 차가운 고독이 퍼져 나간다.\n\n<i>그에게 보이는 우리는 파도일까, 바위일까.\n의문을 풀 새도 없이 바다가 우리의 옷깃을 적셨다.</i>
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128802].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: The Sinners' relentless assault upon the knight begins to slow.\n\nThough we don't have anything in common with the knight...\nCold, cold loneliness rides his bellow, insidious under the faint light.\n\n<i>Are we waves, or rocks in his eyes?\nThe sea wets our hems, giving us no time to answer the question.</i>
   PL: Grzesznicy, którzy przed chwilą zaciekle atakowali rycerza, ruszają się coraz ociężalej.\n\nChoć nic nas z rycerzem nie łączy…\nw nikłym świetle wraz z jego rykiem rozchodzi się lodowata samotność.\n\n<i>Czym jesteśmy w jego oczach, falą czy skałą?\nZanim zdążyliśmy rozwikłać tę zagadkę, morze zmoczyło nam kołnierze.</i>
341. [Wydarzenie [128802] — opcja 1 — opcja wyboru] 굳어버린 수감자의 곁을 지켜야 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128802].options[#0].message
   limit: do 120 znaków
   EN: Someone has to stand their ground next to the petrified Sinners.
   PL: Trzeba czuwać przy zesztywniałych Grzesznikach.
342. [Wydarzenie [128802] — opcja 2 — opcja wyboru] 기사에게 돌격해야 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128802].options[#1].message
   limit: do 120 znaków
   EN: We have to charge at the knight.
   PL: Trzeba zaszarżować na rycerza.
343. [Wydarzenie [128802] — opcja 2 — wariant 1 — rezultat wyboru] <i>몰아치는 광풍 속에 파도처럼 기사의 창이 밀려온다.\n고독은 나누어지지 않았다.</i>
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128802].options[#1].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>The knight's lance charge breaks through the gale like an unstoppable wave.\nLoneliness could not be shared.</i>
   PL: <i>W szalejącej wichurze niczym fala nadciąga kopia rycerza.\nSamotności nie udało się podzielić.</i>

## Wydarzenie interaktywne [128803]: 128803 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

344. [Wydarzenie [128803] — tytuł] 마지막 기사의 등장
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128803].title
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Wydarzenie [128803] — opis] 사납게 울부짖는 말에 기사가 올라탄다.\n창을 치켜든 기사는 파도를 가르며, 바다를 질주한다.\n\n"이대로는 안 돼."\n"잠깐이라도 좋으니까… 저 녀석을 막아줘."\n\n아이린이 기사를 향해 핸드캐논을 겨눈다.\n조준선도, 의지도 파도를 따라 일렁인다.\n\n<i>길지 않아도 괜찮다.\n파도를 꺾어라.\n창이 아니라 다리를 앗아라.</i>
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128803].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: The knight rides upon the violently whinnying steed.\nLance raised skyward, the knight races across the sea, splitting its waves.\n\n"We won't succeed at this rate..."\n"Stall him, please... even for a second."\n\nIrene directs her hand cannon toward the knight.\nHer aim and will undulates on the same frequency with the waves.\n\n<i>We need but a moment to recover.\nTopple the waves.\nGo for his legs, not his lance.</i>
   PL: Rycerz dosiada wściekle rżącego konia.\nZ uniesioną kopią pędzi przez morze, rozcinając fale.\n\n“Tak dalej nie można.”\n“Choćby na chwilę… zatrzymajcie go.”\n\nIrene mierzy z hand cannona w rycerza.\nMuszka i wola kołyszą się w rytm fal.\n\n<i>Nie musi to trwać długo.\nZłam fale.\nOdbierz mu nie kopię, lecz nogi.</i>
346. [Wydarzenie [128803] — opcja 1 — opcja wyboru] 기사의 질주를 막아야 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128803].options[#0].message
   limit: do 120 znaków
   EN: We have to stop the knight's charge.
   PL: Trzeba zatrzymać szarżę rycerza.
347. [Wydarzenie [128803] — opcja 2 — opcja wyboru] 상황을 조금 더 살펴야 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128803].options[#1].message
   limit: do 120 znaków
   EN: We have to observe the situation more carefully.
   PL: Trzeba jeszcze trochę przyjrzeć się sytuacji.
348. [Wydarzenie [128803] — opcja 2 — wariant 1 — rezultat wyboru] 높고 강한 울음소리가 울려퍼진다.\n기사의 말은 무언가를 경고하고 있다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=128803].options[#1].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A high-pitched and powerful cry resonates.\nThe knight's steed is sending out a warning for something.
   PL: Rozlega się wysokie, potężne rżenie.\nKoń rycerza przed czymś ostrzega.

## Wydarzenie interaktywne [129701]: Mayors, the Yearning Flotsam's first Choice Event (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

349. [Wydarzenie [129701] — nazwa] 선망하여 표류하는 메이어스 첫 번째 선택지
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].name
   limit: do 70 znaków
   EN: Mayors, the Yearning Flotsam's first Choice Event
   PL: Mayors, Tęskniący Rozbitek: pierwszy wybór
350. [Wydarzenie [129701] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Wydarzenie [129701] — opis] 메이어스가 겪었던 절망감.\n\n사람들의 악의에 대한 거부감.\n\n그 사이에서 발견한 빛에 대한 희망까지.\n\n수많은 감정과 기억이 아미야의 심상 위로 떠올랐다가 다시 가라앉는다.\n\n그리고 아미야가 떠올린 그 모든 생각은 여과 없이 내게도 스며든다.\n\n"…사람들이 저지른 죄는 사라지지 않을 거예요."\n\n"인류가 품은 악의 또한 끝없이 번져나가겠죠."\n\n"하지만 그것을 꺼뜨리기 위해 메이어스 씨가 몰고 오려는 파도는..."\n\n"인류를, 문명을… 그리고 여러분이 온 도시를 집어삼킬 겁니다."\n\n"저는… 그래선 안 된다고 생각해요."\n\n"단테 씨가, 림버스 컴퍼니의 여러분이 바라지 않는 한, 절대로."\n\nE.G.O를 건져 올렸을 때와는 다르다.\n\n눈앞에 빛이 아닌, 작은 어둠이 드리운다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Mayors's Despair.\n\nThe repulsiveness of people's ill-intent.\n\nAnd the faint hope from the light found within.\n\nAll kinds of emotions and memories rise to the surface of Amiya's fathoms, then sink again.\n\nThose same thoughts seep into me as well, unfiltered.\n\n"... The sins that people have committed won't just go away."\n\n"Humanity's ill-intent will propagate unimpeded, too."\n\n"But the tides that Miss Mayors is trying to summon to douse it..."\n\n"... will devour humanity, their civilization, and the City they came from."\n\n"So... I don't think that's the right way to go."\n\n"Not as long as Dante, and the people of Limbus Company, refuse."\n\nThis isn't like the time I retrieved the E.G.O.\n\nIn place of the light, a speck of darkness casts a shadow.
   PL: Rozpacz, której doznała Mayors.\n\nOdraza do ludzkiej złej woli.\n\nI nadzieja na światło, które dostrzegła pośród tego wszystkiego.\n\nMnóstwo uczuć i wspomnień wypływa na powierzchnię wyobrażeń Amiyi, by znów opaść na dno.\n\nA wszystkie myśli, które przywołała Amiya, bez żadnego filtra przenikają także do mnie.\n\n“…Grzechy, które popełnili ludzie, nie znikną.”\n\n“Zła wola, którą nosi w sobie ludzkość, też będzie się szerzyć bez końca.”\n\n“Ale fala, którą pani Mayors chce sprowadzić, by ją zgasić…”\n\n“pochłonie ludzkość, cywilizację… i Miasto, z którego przybyliście.”\n\n“Ja… uważam, że tak nie może być.”\n\n“Na pewno nie, dopóki nie zechce tego pan Dante i wszyscy z Limbus Company.”\n\nTo nie to samo, co wtedy, gdy wyłowiłem E.G.O.\n\nPrzed oczami zamiast światła zalega mały mrok.
352. [Wydarzenie [129701] — opcja 1 — opcja wyboru] 어둠 속으로 손을 뻗는다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].options[#0].message
   limit: do 120 znaków
   EN: Reach out into the darkness.
   PL: Sięgnąć ręką w mrok.
353. [Wydarzenie [129701] — opcja 1 — podpowiedź efektu] 신비로운 힘이 느껴진다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].options[#0].messageDesc
   limit: do 120 znaków
   EN: A strange power courses through me.
   PL: Wyczuwasz tajemniczą moc.
354. [Wydarzenie [129701] — opcja 1 — wariant 1 — rezultat wyboru] 신비로운 힘이 나를 경유지로 삼고 수감자들을 향해 뻗어나간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129701].options[#0].result[#0]
   limit: do 120 znaków
   EN: A strange power courses through me before radiating toward the Sinners.
   PL: Tajemnicza moc przechodzi przeze mnie jak przez przystanek i rozchodzi się ku Grzesznikom.

## Wydarzenie interaktywne [129702]: Mayors, the Yearning Flotsam's second Choice Event (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

355. [Wydarzenie [129702] — nazwa] 선망하여 표류하는 메이어스 두 번째 선택지
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].name
   limit: do 70 znaków
   EN: Mayors, the Yearning Flotsam's second Choice Event
   PL: Mayors, Tęskniący Rozbitek: drugi wybór
356. [Wydarzenie [129702] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Wydarzenie [129702] — opis] 심상 던전 내부, 메이어스의 과거로 보이던 풍경 몇 가지가 파도에 휩쓸려 사라진다.\n\n마치... 메이어스와 심상 던전이, 아니 바다가 하나로 융화되는 듯한 모습이다.\n\n"저희가 만난 대부분의 뒤틀림은 '생명체'의 형태를 하고 있었습니다만."\n\n"뒤틀림의 형태는 개인의 욕망에 따라 얼마든지 다른 형태를 가질 수 있습니다."\n\n"여기서 더 뒤틀림이 깊어진다면... 이 공간 자체를 침식할지도 모르겠군요."\n\n잠깐 숨을 돌리는 사이, 흔들리는 심상 중 한 곳에서 바퀴가 달린 특이한 기계 몇 개가 굴러떨어졌다.\n\n엿보았던 기억 속, 메이어스의 집에서 바닥을 돌아다니던 정체불명의 기계로 보였다.\n\n파도에 휩쓸리며 고장이라도 난 건지, 기계들은 계속해서 윙윙거리는 소리가 났고…\n\n기계 측면의 소켓에는 저마다 다른 기구가 꽂혀 있었다.\n\n"제법 값이 나가 보이는 머신임에도... 수가 꽤 많구료."\n\n"거 왜, 해결사 중에도 공방에서 신상 무기 나왔다고 하면 냅다 사는 사람들 있잖아."\n\n"기계 밑에 조력자... 라고 적혀있는데요."\n\n"재판관이 가져온 성도의 손이라는 것과... 구조가 비슷하군."\n\n"허억! 그럼 이 신비하고 멋진 기계가 앞으로의 싸움에 도움이 된다는 것인 겐가?!"\n\n수많은 시테러를 틀어막고 있는 로도스 아일랜드의 상황은 언뜻 보기에도 여유가 없어 보인다.\n\n하나 정도만 가져가고, 나머지 기계는 로도스 아일랜드가 사용하는 게 좋지 않을까.\n\n수감자들의 동의를 구하고, 기계 중 하나만 가져가기로 했다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].desc
   limit: do 2090 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Tides carry away the windows to Mayors's past, soon devouring them beyond vision.\n\nIt's almost as if Mayors and the Dungeon of the Fathoms—no, the ocean itself is fusing into one.\n\n"A majority of Distortions encountered by the Bus team have assumed a form generally recognized as an 'organic entity'."\n\n"However, there is nothing preventing a Distortion's form from breaking that boundary and taking a different shape, as it may vary by the individual's desires."\n\n"If her Distortion is allowed to exacerbate undeterred, it may eventually corrode this very space in which we stand."\n\nAs we were taking some time to catch our breaths, a few small machines tumbled to the ground, shot from one of the trembling fathoms.\n\nIt must be one of those mysterious machines in Mayors's home we saw when we peered into her memories.\n\nThe machines continued to whir loudly as though the waves broke them...\n\nWe saw that there were various apparatus attached to the sockets on their sides.\n\n"Expensive they appear, yet how... numerous they are."\n\n"Well, you know. Maybe she's similar to one of those Fixer fellas who are always hell-bent on picking up every new cutting-edge Workshop tech."\n\n"Huh, it says... "Little Handy" down here."\n\n"This has an oddly similar structure to the "Hand of the Saint" the Inquisitor brought."\n\n"Gasp! Then shalt this fantastically wanda-ful machine be of assistance in our battles?!"\n\nRhodes Island already seems to have their hands full holding the line against the tide of Sea Terrors.\n\nWe should probably take just one and leave the rest to help them out.\n\nAfter a quick discussion with the Sinners, we decided to take just one of the machines.
   PL: Wewnątrz lochu wyobrażeń fale porywają i zmywają kilka widoków, które wyglądały na przeszłość Mayors.\n\nZupełnie jakby… Mayors i loch wyobrażeń, nie, jakby morze stapiało się w jedno.\n\n“Większość Zniekształceń, na które się natknęliśmy, miała postać ‘żywych istot’.”\n\n“Jednak postać Zniekształcenia może być dowolnie różna, zależnie od pragnień danej osoby.”\n\n“Jeśli Zniekształcenie jeszcze się pogłębi… może zacząć pochłaniać samą tę przestrzeń.”\n\nGdy na chwilę łapaliśmy oddech, z jednego z rozedrganych wyobrażeń sturlało się kilka dziwnych maszyn na kółkach.\n\nWyglądały jak te tajemnicze urządzenia, które we wspomnieniach, w które zajrzeliśmy, jeździły po podłodze w domu Mayors.\n\nMoże zepsuły się, porwane przez fale, bo cały czas buczały…\n\na w gniazdach na ich bokach tkwiły różne przyrządy.\n\n“Choć to maszyny z pozoru niemało warte… jest ich zaiste sporo.”\n\n“No wiesz, wśród Fikserów też są tacy, co jak tylko Warsztat wypuści nową broń, od razu ją kupują.”\n\n“Pod spodem jest napisane… ‘Pomocnik’.”\n\n“Budową przypomina… tę ‘Dłoń Świętego’, którą przyniosła sędzia.”\n\n“Ach! Toż ta tajemnicza, wspaniała machina wesprze nas w przyszłych bojach?!”\n\nRhodes Island, które powstrzymuje całe chmary Sea Terrorów, nawet na pierwszy rzut oka nie ma żadnego zapasu sił.\n\nMoże lepiej wziąć tylko jedną, a resztę maszyn zostawić Rhodes Island?\n\nZa zgodą Grzeszników postanowiliśmy wziąć tylko jedną z maszyn.
358. [Wydarzenie [129702] — opcja 1 — opcja wyboru] 야외 생존 유닛이 장착된 조력자를 가져간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#0].message
   limit: do 120 znaków
   EN: Take one with the "Wilderness Survival Module"
   PL: Wziąć Pomocnika z modułem przetrwania w terenie.
359. [Wydarzenie [129702] — opcja 1 — podpowiedź efektu] 최대 체력 증가, 체력 회복량 증가 효과 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain max HP & HP Healing Boost
   PL: Otrzymujesz efekt: wyższe maks. HP i silniejsze leczenie HP
360. [Wydarzenie [129702] — opcja 1 — wariant 1 — rezultat wyboru] "야외 생존 유닛을 확인했습니다. 지금부터 생존 지령을 활성화합니다."\n\n어떤 원리인지는 정확히 이해하기 어렵지만, 확실히 수감자들에게 도움이 될 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#0].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Wilderness Survival Module detected. Activating survival command."\n\nI don't really understand how it works, but that sure sounds helpful.
   PL: “Wykryto moduł przetrwania w terenie. Aktywuję dyrektywę przetrwania.”\n\nNie bardzo rozumiem, jak to działa, ale na pewno pomoże Grzesznikom.
361. [Wydarzenie [129702] — opcja 2 — opcja wyboru] 가사 보조 모듈이 장착된 조력자를 가져간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#1].message
   limit: do 120 znaków
   EN: Take one with the "Housekeeping Assistant Module"
   PL: Wziąć Pomocnika z modułem pomocy domowej.
362. [Wydarzenie [129702] — opcja 2 — podpowiedź efektu] 성도의 손이 강화되는 효과 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#1].messageDesc
   limit: do 120 znaków
   EN: Enhances the effects of The Hand of the Saint
   PL: Otrzymujesz efekt wzmacniający Dłoń Świętego
363. [Wydarzenie [129702] — opcja 2 — wariant 1 — rezultat wyboru] "가사 보조 모듈을 확인했습니다. 지금부터 성도의 손을 순회 모드로 전환합니다."\n\n어떤 원리인지는 정확히 이해하기 어렵지만, 확실히 수감자들에게 도움이 될 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#1].result[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Housekeeping Assistant Module detected. Converting the Hand of the Saint to patrol mode."\n\nI don't really understand how it works, but that sure sounds helpful.
   PL: “Wykryto moduł pomocy domowej. Przełączam Dłoń Świętego w tryb patrolowy.”\n\nNie bardzo rozumiem, jak to działa, ale na pewno pomoże Grzesznikom.
364. [Wydarzenie [129702] — opcja 3 — opcja wyboru] 운동 증량 펌웨어가 장착된 조력자를 가져간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#2].message
   limit: do 120 znaków
   EN: Take one with the "Incremental Motion Firmware"
   PL: Wziąć Pomocnika z firmware’em zwiększającym ruchliwość.
365. [Wydarzenie [129702] — opcja 3 — podpowiedź efektu] 흐트러짐을 일정 수준 방어하는 효과 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain safeguarding effects against Stagger
   PL: Otrzymujesz efekt, który do pewnego stopnia chroni przed przełamaniem
366. [Wydarzenie [129702] — opcja 3 — wariant 1 — rezultat wyboru] "운동 증량 펌웨어를 확인했습니다. 지금부터 차단 지령을 활성화합니다."\n\n어떤 원리인지는 정확히 이해하기 어렵지만, 확실히 수감자들에게 도움이 될 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#2].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Incremental Motion Firmware detected. Activating blockade command."\n\nI don't really understand how it works, but that sure sounds helpful.
   PL: “Wykryto firmware zwiększający ruchliwość. Aktywuję dyrektywę blokowania.”\n\nNie bardzo rozumiem, jak to działa, ale na pewno pomoże Grzesznikom.
367. [Wydarzenie [129702] — opcja 4 — opcja wyboru] 얼룩 제거 세트가 장착된 조력자를 가져간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#3].message
   limit: do 120 znaków
   EN: Take one with the "Mini Decontamination Kit"
   PL: Wziąć Pomocnika z zestawem do usuwania plam.
368. [Wydarzenie [129702] — opcja 4 — podpowiedź efektu] 수감자가 받는 명흔의 영향을 무력화하는 효과 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#3].messageDesc
   limit: do 120 znaków
   EN: Gain an effect that counteracts the Nethersea Brand's influence on Sinners
   PL: Otrzymujesz efekt, który znosi wpływ Piętna Otchłani na Grzeszników
369. [Wydarzenie [129702] — opcja 4 — wariant 1 — rezultat wyboru] "얼룩 제거 세트를 확인했습니다. 지금부터 명흔의 독성을 중화시키겠습니다."\n\n어떤 원리인지는 정확히 이해하기 어렵지만, 확실히 수감자들에게 도움이 될 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#3].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Mini Decontamination Kit detected. Counteracting nethersea brand toxicity."\n\nI don't really understand how it works, but that sure sounds helpful.
   PL: “Wykryto zestaw do usuwania plam. Przystępuję do neutralizacji toksyczności Piętna Otchłani.”\n\nNie bardzo rozumiem, jak to działa, ale na pewno pomoże Grzesznikom.
370. [Wydarzenie [129702] — opcja 5 — opcja wyboru] 외장 강화 장치가 장착된 조력자를 가져간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#4].message
   limit: do 120 znaków
   EN: Take one with the "External Upgrade Module"
   PL: Wziąć Pomocnika z zewnętrznym modułem wzmacniającym.
371. [Wydarzenie [129702] — opcja 5 — podpowiedź efektu] 일시적으로 강해지는 효과 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#4].messageDesc
   limit: do 120 znaków
   EN: Gain temporary power boost
   PL: Otrzymujesz efekt chwilowego wzmocnienia
372. [Wydarzenie [129702] — opcja 5 — wariant 1 — rezultat wyboru] "외장 강화 장치를 확인했습니다. 지금부터 공격 지령을 활성화합니다."\n\n어떤 원리인지는 정확히 이해하기 어렵지만, 확실히 수감자들에게 도움이 될 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=129702].options[#4].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "External Upgrade Module detected. Activating attack command."\n\nI don't really understand how it works, but that sure sounds helpful.
   PL: “Wykryto zewnętrzny moduł wzmacniający. Aktywuję dyrektywę ataku.”\n\nNie bardzo rozumiem, jak to działa, ale na pewno pomoże Grzesznikom.

## Wydarzenie interaktywne [971074]: 971074 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

373. [Wydarzenie [971074] — tytuł] 이베리아인과 에기르인
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].title
   limit: do 40 znaków
   EN: Iberians and the Ægirian
   PL: Iberyjczycy i Ægirczycy
374. [Wydarzenie [971074] — opis] 떠들썩한 광장.\n\n주민들이 한데 모여, 한 사람을 둘러싸고 위협하고 있다.\n\n"사악한 주술사가 사라졌는데도 왜 재앙이 끝나질 않는 거지?"\n\n"바른대로 말해! 찬란했던 이베리아의 번영이 그렇게나 눈꼴 시렸어? 너희가 몰고 온 재난만 아니었어도 우리는…"\n\n"저… 저는 그냥… 연구 자료를 주려고…"\n\n"바다 괴물을 상대하는 법? 이따위 허무맹랑한 연구가 이제 와서 다 무슨 소용인지 모르겠군."\n\n이곳의 주민들은 에기르를 따라 재난이 왔다고 굳게 믿고 있다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There seems to be a commotion at the village square.\n\nVillagers are surrounding someone with a clear intent to threaten.\n\n"The evil sorcerer's gone, so why won't this calamity end? Explain!"\n\n"Be honest! You just couldn't stand to watch Iberia thrive, could you?! If it weren't for that calamity, we would've..."\n\n"L-look, please. I'm just here to... I'm just here to share some research notes—"\n\n"What, how to fight those sea monsters? Oh, now you're looking to help us? Newsflash, it's too damn late! These scraps of paper won't do anything to help us."\n\nThe locals firmly believe that the calamity was brought here by Ægirs.
   PL: Gwarny plac.\n\nMieszkańcy zebrali się tłumnie, otoczyli jedną osobę i jej grożą.\n\n“Zły czarownik zniknął, to czemu nieszczęścia się nie kończą?”\n\n“Gadaj prawdę! Tak was kłuł w oczy rozkwit wspaniałej Iberii? Gdyby nie katastrofa, którą na nas sprowadziliście, my byśmy…”\n\n“J-ja… ja tylko… chciałem dać wam wyniki badań…”\n\n“Jak walczyć z morskimi potworami? Nie wiem, na co nam teraz te brednie.”\n\nTutejsi mieszkańcy są głęboko przekonani, że katastrofa przyszła tu razem z Ægirczykami.
375. [Wydarzenie [971074] — opcja 1 — opcja wyboru] 눈앞에 상황을 외면한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#0].message
   limit: do 120 znaków
   EN: Turn away from the scene.
   PL: Odwrócić wzrok od tego, co się dzieje.
376. [Wydarzenie [971074] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#0].messageDesc
   limit: do 120 znaków
   EN: No particular effect
   PL: Brak dodatkowych efektów
377. [Wydarzenie [971074] — opcja 1 — wariant 1 — rezultat wyboru] 에기르라는 신분은 이미 죄명이 되었다.\n\n외지인인 우리가 함부로 참견하기에는 그 이면에 무슨 일이 있었는지도 알 수 없다.\n\n망설이는 사이, 일방적인 폭력이 에기르인을 덮쳤다.\n\n뒤늦게 달려갔지만, 이미 짓밟힌 그의 마음은... 바닥에 흩뿌려진 종이와 달리 다시 주울 수 없어 보였다.\n\n우리가 떠날 때까지, 공허한 눈빛의 에기르인은 홀로 그 자리에 남아 있었다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#0].result[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It has become a crime to exist as an Ægir.\n\nWe're outsiders—it's not our place to step in when we don't know enough about what happened.\n\nBut our hesitation was an answer in and of itself; the one-sided violence struck the Ægir.\n\nWe ran in to help, but the Ægir's heart was already trampled and discarded. It's not something that can be picked back up like the scattered research notes on the ground.\n\nThe lone Ægir's eyes gazed despondently at nothing until we eventually left.
   PL: Pochodzenie z Ægiru samo w sobie stało się już zbrodnią.\n\nJako obcy nie wiemy nawet, co kryje się za tą sprawą, by się wtrącać bez namysłu.\n\nKiedy się wahaliśmy, na Ægirczyka spadła jednostronna przemoc.\n\nPobiegliśmy z opóźnieniem, ale jego podeptanego serca… w przeciwieństwie do rozsypanych po ziemi kartek chyba nie dało się już pozbierać.\n\nAż do naszego odejścia Ægirczyk z pustym wzrokiem stał tam sam.
378. [Wydarzenie [971074] — opcja 2 — opcja wyboru] 우선 말리는 게 먼저다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#1].message
   limit: do 120 znaków
   EN: We have to put a stop to this.
   PL: Najpierw trzeba ich powstrzymać.
379. [Wydarzenie [971074] — opcja 2 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Po wyborze: w zależności od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)
380. [Wydarzenie [971074] — opcja 2 — wariant 1 — rezultat wyboru] 사람들의 시선이 우리를 향해 옮겨붙는다.\n\n"사악한 주술사가 고요함을 일으켰다."\n"그는 우리를 위해 주는 척했지만, 결국 이베리아의 눈부신 번영을 시기했을 뿐이야."\n"우리를 말리지 마, 외지인."\n"이들도 그 주술사와 똑같은 바다에서 이곳으로 왔다."\n\n반발하는 수감자들의 눈에 굶주린 채, 피폐해진 주민들이 보였다.\n\n비어 있는 천을 소중하게 껴안고 있는 한 주민이.\n어울리지 않는 지팡이와 모자를 손에 쥔 어린아이가.\n\n"…저 사람들은 소중한 것을 잃었어."\n\n"소중한 것을 잃은 사람들에게는 앞이 보이지 않아."\n\n"감정을 쏟아내지 않으면 버틸 수 없거든."\n\n이들은 슬픔을 해소하고 있었다.\n\n이베리아를 집어삼킨 그 거대한 재난에서… 그 어떤 감정도 의도도 읽을 수 없었기에.\n\n그저 같은 바다에서 온 이들을 향해 길 잃은 분노를 날카롭게 세우고 있다.\n\n"그러니… 누군가는 그들이 세운 날이 향할 방향을 바로 잡아야 할 거야."\n\n<아이린?>\n\n"물러서도록 해, 시민."\n\n"그자에게 설령 죄가 있다고 해도, 그것을 집행하는 건 재판소의 소관이어야 해."\n\n"죄가 없다면, 더더욱 너희의 행동은 용납할 수 없어."\n\n군중들은 아이린의 말에 고민에 잠긴 표정으로 에기르인에게서 멀어지다가…\n\n이내 흩어지듯 사라졌다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#1].result[#0]
   limit: do 1710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I can feel the mob turning toward us.\n\n"An evil sorcerer started the Profound Silence."\n"He pretended to work for us, but it turned out that he was driven by envy for Iberia's prosperity."\n"Don't try to stop us, outsiders."\n"They came from the sea, just like the sorcerer himself."\n\nAs they were protesting, the hungry, harrowed look of villagers came into the Sinners' eyes.\n\nA villager, cradling an empty bundle of cloth.\nA child, holding a staff and a hat that was far too large for him.\n\n"... They've all lost a lot."\n\n"And that void in your heart blinds you."\n\n"It makes it unbearable to keep your emotions in check."\n\nThis is how they deal with sorrow.\n\nThere were no emotions or intent to be found in the great calamity that devoured Iberia whole.\n\nSo they sharpen their sorrows into wayward wraths against those who came from the sea, just like the calamity itself.\n\n"Which means... someone needs to direct their anger against the rightful foes."\n\n<Irene?>\n\n"Step back, citizen."\n\n"Even if we were to determine that the Ægir has committed crimes, it falls under the Inquisition's jurisdiction to carry out the consequences."\n\n"If the Ægir is innocent... do understand that your actions cannot be permitted."\n\nIt seemed that Irene managed to provoke some thought in the mob as they slowly walked away from the Ægir...\n\nUntil they eventually scattered away.
   PL: Spojrzenia ludzi przenoszą się na nas.\n\n“Zły czarownik sprowadził Ciszę.”\n“Udawał, że nam pomaga, a tak naprawdę zazdrościł Iberii jej olśniewającego rozkwitu.”\n“Nie powstrzymuj nas, obcy.”\n“Ci tutaj przyszli z tego samego morza co tamten czarownik.”\n\nGrzesznicy chcieli się sprzeciwić, ale wtedy dostrzegli wygłodzonych, wyniszczonych mieszkańców.\n\nKogoś, kto czule tuli do siebie puste zawiniątko.\nDziecko ściskające w rękach laskę i kapelusz, zupełnie do niego niepasujące.\n\n“…Ci ludzie stracili coś cennego.”\n\n“Kto stracił coś cennego, ten nie widzi, co ma przed sobą.”\n\n“Bo nie wytrzyma, jeśli nie wyrzuci z siebie emocji.”\n\nOni rozładowywali smutek.\n\nBo w tej ogromnej katastrofie, która pochłonęła Iberię… nie dało się wyczytać żadnych uczuć ani zamiarów.\n\nWięc ostrzą zabłąkany gniew przeciw tym, którzy przyszli z tego samego morza.\n\n“Dlatego… ktoś musi skierować to ostrze we właściwą stronę.”\n\n<Irene?>\n\n“Odstąp, obywatelu.”\n\n“Nawet jeśli ten człowiek zawinił, wymierzanie kary należy do Inkwizycji.”\n\n“A jeśli jest niewinny, tym bardziej nie można tolerować tego, co robicie.”\n\nPo słowach Irene tłum w zadumie odsunął się od Ægirczyka…\n\na potem rozpierzchł się i zniknął.

## Wydarzenie interaktywne [97107401]: 97107401 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

381. [Wydarzenie [97107401] — tytuł] 이베리아인과 에기르인 2차
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].title
   limit: do 50 znaków
   EN: Iberians and the Ægirian - #2
   PL: Iberyjczycy i Ægirczycy, część 2
382. [Wydarzenie [97107401] — opis] "감사합니다."\n\n"…보시다시피 저는 에기르에서 왔습니다."\n\n"고요함 이후에… 육지 사람들을 돕기 위해 시본과 명흔에 대한 연구를 이어 나갔죠."\n\n"같이 연구하던 동료들은 지금 어디 갔는지 잘 모르겠지만…"\n\n"이제 와서 이게 무슨 소용인가 싶군요."\n\n"저들이 바라지 않는 것을 주어서 무엇하겠습니까."\n\n그는 이베리아의 상황을 마주하고, 의욕을 잃은 듯 보인다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Thank you."\n\n"... As you can see, I hail from Ægir."\n\n"Ever since the Profound Silence, I devoted myself to studying Seaborns and nethersea brand to help the land-dwellers."\n\n"I don't know where my colleagues have all gone, but..."\n\n"What's the point of this anymore?"\n\n"They don't want my help, so why should I give it to them?\n\nHe seems crestfallen by his experience at Iberia.
   PL: “Dziękuję.”\n\n“…Jak widać, pochodzę z Ægiru.”\n\n“Po Ciszy… prowadziłem badania nad Seabornami i Piętnem Otchłani, żeby pomóc ludziom z lądu.”\n\n“Nie wiem nawet, gdzie się podziali koledzy, z którymi pracowałem, ale…”\n\n“Teraz już sam nie wiem, po co to wszystko.”\n\n“Po co dawać im coś, czego nie chcą?”\n\nWygląda na to, że stracił zapał, gdy zobaczył, co się dzieje w Iberii.
383. [Wydarzenie [97107401] — opcja 1 — opcja wyboru] 저들이 바라지 않을 뿐, 누군가는 간절히 바랄지도 모른다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#0].message
   limit: do 120 znaków
   EN: They might not, but there has to be someone who needs your help.
   PL: Oni może tego nie chcą, ale ktoś inny może tego rozpaczliwie potrzebować.
384. [Wydarzenie [97107401] — opcja 1 — podpowiedź efektu] 우울 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gloom & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
385. [Wydarzenie [97107401] — opcja 2 — opcja wyboru] 에기르로 돌아가는 게 좋을 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#1].message
   limit: do 120 znaków
   EN: You should probably return to Ægir.
   PL: Może lepiej wrócić do Ægiru.
386. [Wydarzenie [97107401] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Wydarzenie [97107401] — opcja 2 — wariant 1 — rezultat wyboru] "저희 고향, 그러니까 에기르의 상황도 좋지 못한 상황이에요."\n\n"지금은 어떻게든 막아내고 있지만… 곧 한계에 몰릴 테죠."\n\n"육지 사람들과 힘을 합쳐야 할 텐데… 이래서야 요원한 일이네요."\n\n그는 쓸쓸한 눈빛으로 자신의 연구 자료를 물끄러미 바라보았다.\n\n"에기르로… 돌아갈 방법도 찾아봐야겠어요."\n\n"위태롭다고 해도, 고향의 편안한 집이 그립네요."\n\n연구 자료를 품에 넣은 에기르인은 터덜터덜 어딘가로 걸어갔다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#1].result[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The situation back home—I mean, Ægir's not great, either."\n\n"We've been able to hold them back for now, but... We're almost at our limit."\n\n"If we and the land-dwellers can help each other, maybe... Well, that doesn't seem much like a possibility anymore."\n\nHe looks down at his research notes with a look of despair.\n\n"Guess I'll try to find my way back to Ægir."\n\n"It's precarious, but... that place is still my home.\n\nThe Ægir slowly stumbles away after picking up the research notes.
   PL: “W naszych rodzinnych stronach, to znaczy w Ægirze, też nie dzieje się dobrze.”\n\n“Na razie jakoś się bronimy… ale wkrótce dojdziemy do granic możliwości.”\n\n“Powinniśmy połączyć siły z ludźmi z lądu… ale w takich warunkach to odległe marzenie.”\n\nPopatrzył smutno na swoje wyniki badań.\n\n“Muszę… poszukać sposobu, żeby wrócić do Ægiru.”\n\n“Choć tam niebezpiecznie, tęsknię za spokojnym domem w rodzinnych stronach.”\n\nSchowawszy wyniki badań za pazuchę, Ægirczyk powlókł się gdzieś przed siebie.

## Wydarzenie interaktywne [971075]: 971075 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

388. [Wydarzenie [971075] — tytuł] 이베리아의 과거 찬란한 영광
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].title
   limit: do 40 znaków
   EN: The Glorious Past of Iberia
   PL: Dawna świetność Iberii
389. [Wydarzenie [971075] — opis] 배의 잔해와 황금빛을 내는 보물이 가라앉아 있는 동굴.\n\n생소한 생김새의 조각상부터 번쩍이는 금화까지.\n\n값이 나갈 것 같은 물건들이 가득 쌓여있다.\n\n"여기 기록을 보면, 테라 전역을 항해하던 배… 라고 적혀있는데?"\n\n"이베리아 황금기 시절 건조된 정복선인 것 같네요."\n\n"이건… 사르곤에서 만든 황금잔이라고 적혀있어."\n\n"돛을 드높이는 함대. 따라올 자 없이 발전하던 기술력에… 왕의 욕심이 어우러진 결과였지."\n\n"지금에 와서는… 되찾기에도 벅찬 영광들이네."\n\n바깥에서는 가치 있는 물건일지 모르지만, 당장 도움 될 만한 것은 보이지 않는다.\n\n조금 더 살펴보는 게 좋을까?
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].desc
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We come across a cavern, full of sunken ship remnants and golden treasures that have washed up inside.\n\nThere are all kinds of unfamiliar sculptures and twinkling golden coins...\n\nThere's a whole pile of treasures here.\n\n"Hey, the records here say that this used to be a ship that sailed all across Terra."\n\n"It must be a ship built for conquest, built during the golden age of Iberia."\n\n"Look, it says here that this is a golden chalice made in Sargon."\n\n"Combine an armada of tall, proud sails, unparalleled technological innovation, and... a certain king's greed, and you get this."\n\n"It's... the kind of glory we can barely hope to retrieve, now."\n\nThese items would be extremely valuable outside, but none of them seem very helpful for the situation at hand.\n\nShould we continue to look, just in case?
   PL: Jaskinia, w której spoczywają szczątki statków i lśniące złotem skarby.\n\nOd posągów o obcych kształtach po błyszczące złote monety.\n\nPełno tu rzeczy, które wyglądają na cenne.\n\n“Tu jest zapisane, że to był statek, który żeglował po całej Terze…?”\n\n“To chyba okręt zdobywców zbudowany w złotym wieku Iberii.”\n\n“A to… złoty puchar z Sargonu, tak tu napisano.”\n\n“Flota pod wysoko wzniesionymi żaglami. Technika, która rozwijała się jak nigdzie indziej… i do tego chciwość króla. Oto rezultat.”\n\n“Dziś… tę chwałę ledwo da się odzyskać.”\n\nGdzie indziej te rzeczy byłyby może coś warte, ale nie widać niczego, co przydałoby się nam teraz.\n\nPoszukać jeszcze trochę?
390. [Wydarzenie [971075] — opcja 1 — opcja wyboru] 그만 살펴보고 다른 곳으로 이동한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#0].message
   limit: do 120 znaków
   EN: That's enough looking around. Let's move on.
   PL: Przestać szukać i iść gdzie indziej.
391. [Wydarzenie [971075] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#0].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Wydarzenie [971075] — opcja 1 — wariant 1 — rezultat wyboru] 이미 충분히 살펴본 것 같다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#0].result[#0]
   limit: do 120 znaków
   EN: We've looked enough.
   PL: Chyba już dość się naszukaliśmy.
393. [Wydarzenie [971075] — opcja 2 — opcja wyboru] 조금 더 살펴본다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#1].message
   limit: do 120 znaków
   EN: Keep looking.
   PL: Poszukać jeszcze trochę.
394. [Wydarzenie [971075] — opcja 2 — podpowiedź efektu] 탐식 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gluttony & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971076]: 971076 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

395. [Wydarzenie [971076] — tytuł] 등대지기, 고요함(대침묵)에 대한 이야기
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].title
   limit: do 80 znaków
   EN: A Story of Lighthouse Keepers and The Profound Silence
   PL: Opowieść o latarnikach i ciszy (Wielkim Milczeniu)
396. [Wydarzenie [971076] — opis] 해안가의 가파른 절벽 위.\n\n거센 풍랑 사이로 한 노인이 먼 바다를 바라보고 있다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Atop a steep, coastal cliff...\n\nAn old man is staring out to the far ocean, peering through the gale.
   PL: Na stromym nadmorskim urwisku.\n\nPośród gwałtownych fal jakiś starzec wpatruje się w dalekie morze.
397. [Wydarzenie [971076] — opcja 1 — opcja wyboru] 가까이 다가간다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#0].message
   limit: do 120 znaków
   EN: Approach.
   PL: Podejść bliżej.
398. [Wydarzenie [971076] — opcja 1 — podpowiedź efektu] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#0].messageDesc
   (powtórzenie elementu 379 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Wydarzenie [971076] — opcja 1 — wariant 1 — rezultat wyboru] 여기서 무엇을 하냐고 물으니, 노인은 뒤를 돌아보곤 쾌활하게 웃으며 입을 열었다.\n\n"나는… 한 때 이베리아의 눈으로 바다를 비추던 등대지기였지."\n\n"그래서 저 파도 너머에 있는 등대를 바라보고 있다네."
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#0].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We ask the old man what he's doing here, and he turns around with a good-natured laugh.\n\n"I was once a lighthouse keeper. I used to bring the Eye of Iberia's light to the dark sea."\n\n"So I'm looking out to the sea, watching the lighthouse beyond the cresting waves."
   PL: Kiedy zapytaliśmy, co tu robi, starzec się odwrócił, roześmiał pogodnie i przemówił.\n\n“Ja… byłem kiedyś latarnikiem, który oczami Iberii oświetlał morze.”\n\n“Więc patrzę na latarnię, która stoi za tymi falami.”
400. [Wydarzenie [971076] — opcja 2 — opcja wyboru] 다른 곳으로 떠난다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#1].message
   limit: do 120 znaków
   EN: Leave.
   PL: Odejść gdzie indziej.
401. [Wydarzenie [971076] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Wydarzenie [971076] — opcja 2 — wariant 1 — rezultat wyboru] 노인을 뒤로한 채 다른 곳으로 걸음을 옮겼다.\n\n잠시 돌아본 절벽 위에는 어느새 사라졌는지, 노인의 모습은 보이지 않았다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971076].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We walked away, leaving the old man there.\n\nWhen I turned around, the old man was nowhere to be seen on the cliff.
   PL: Zostawiliśmy starca i poszliśmy gdzie indziej.\n\nKiedy na chwilę się obejrzałem, na urwisku nie było już starca; nie wiem, kiedy zniknął.

## Wydarzenie interaktywne [97107601]: 97107601 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

403. [Wydarzenie [97107601] — tytuł] 등대지기, 고요함(대침묵)에 대한 이야기 2차
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].title
   limit: do 80 znaków
   EN: A Story of Lighthouse Keepers and The Profound Silence - #2
   PL: Opowieść o latarnikach i ciszy (Wielkim Milczeniu), część 2
404. [Wydarzenie [97107601] — opis] 노인이 가리키는 방향에 등대 같은 건 보이지 않는다.\n\n그저 높은 파도가 연신 절벽을 두드릴 뿐이다.\n\n"찬란하게 저 넓은 바다를 비추던 그 시절이 너무나 그립다네."\n\n"고요함이 지나간 뒤, 이베리아는… 너무나 적막하고 어둡지 뭔가."\n\n노인은 손에 쥔 열쇠를 만지작거리며 안타까운 눈으로 바다를 바라보았다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I look to where the old man points, but I don't see any lighthouses there.\n\nJust tall, cresting waves mercilessly pummeling the cliffs.\n\n"I miss those days dearly. Days of brilliance, when I would illuminate the vast ocean."\n\n"Once the Profound Silence came and went, Iberia became too... quiet, too dark."\n\nThe old man's fingers gently caress the keys in his hand, eyes full of longing.
   PL: Tam, gdzie wskazuje starzec, nie widać żadnej latarni.\n\nTylko wysokie fale raz po raz biją o urwisko.\n\n“Bardzo tęsknię za czasami, kiedy jasno oświetlałem to szerokie morze.”\n\n“Od kiedy przeszła Cisza, w Iberii jest… tak pusto i ciemno.”\n\nStarzec obracał w palcach klucz, który trzymał w dłoni, i z żalem patrzył na morze.
405. [Wydarzenie [97107601] — opcja 1 — opcja wyboru] 위험하니 내려가자고 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#0].message
   limit: do 120 znaków
   EN: Tell the old man to step away from the cliff; it's too dangerous.
   PL: Powiedzieć, że tu niebezpiecznie, i namówić go do zejścia.
406. [Wydarzenie [97107601] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#0].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [Wydarzenie [97107601] — opcja 1 — wariant 1 — rezultat wyboru] "허허허..."\n\n"너무 걱정 말게나. 등대는 이 절벽보다도 더 드높았거든."\n\n"등대지기에게 이런 절벽쯤은 아무것도 아니라네."\n\n"그래도… 그래… 날이 어두워졌으니, 슬슬 돌아가 봐야겠구만."\n\n"자네들도 좋은 여행 되시게."\n\n노인과 작별하고 절벽에서 내려왔을 때쯤, 뒤에서 파도치는 소리가 들렸다.\n\n더 이상, 절벽 위에는 노인의 모습이 보이지 않는다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#0].result[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ha ha ha..."\n\n"Don't you worry. The lighthouse was taller than even this very cliffside we're on."\n\n"This height is nothing to a keeper, friends."\n\n"Still... the day is getting late. I should be heading back soon."\n\n"I bid you safe journeys."\n\nAs we were descending the cliffs after bidding the old man farewell in return, I heard the splash of waves coming from behind us.\n\nThe old man was nowhere to be seen on the cliff.
   PL: “He, he, he…”\n\n“Nie martwcie się tak. Latarnia była jeszcze wyższa niż to urwisko.”\n\n“Dla latarnika takie urwisko to nic.”\n\n“Ale… no tak… ściemniło się, czas już wracać.”\n\n“Wam też życzę udanej podróży.”\n\nKiedy pożegnaliśmy się ze starcem i zeszliśmy z urwiska, za plecami usłyszałem szum fal.\n\nNa urwisku nie było już starca.
408. [Wydarzenie [97107601] — opcja 2 — opcja wyboru] 그 열쇠가 등대의 열쇠였는지 묻는다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#1].message
   limit: do 120 znaków
   EN: Ask if the key belonged to the lighthouse.
   PL: Zapytać, czy to klucz od latarni.
409. [Wydarzenie [97107601] — opcja 2 — podpowiedź efektu] 나태 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971077]: 971077 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

410. [Wydarzenie [971077] — tytuł] 심해 교단이 이베리아인들을 시테러화하기 위해, 굶주린 자들을 돕는 척하며 시테러 음식을 나누는 모습
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].title
   limit: do 170 znaków
   EN: Here, the Church of the Deep is giving out food made of Sea Terrors under the guise of relief to turn Iberians into Sea Terrors
   PL: Kościół Głębin rozdaje głodnym jedzenie z Sea Terrorów pod pozorem pomocy, by zmienić Iberyjczyków w Sea Terrory
411. [Wydarzenie [971077] — opis] 허름한 건물에 수많은 사람이 줄을 서서 무언가를 기다리고 있다.\n\n안을 살펴보면, 그곳에는 두건을 쓴 이들이 들어오는 사람들에게 무언가를 나눠주고 있다.\n\n"이게 다 바다의 은혜 덕분입니다."\n\n"아닙니다. 이곳에서라도 주린 배를 채우시고… 음?"\n\n"못 보던 분들이시군요. 보아하니 먼 곳에서 오신 듯한데 어서 들어오시지요."\n\n"새로 오신 분이니, 다들 양해 부탁드리겠습니다."\n\n두건 쓴 이들에게 이끌려 안으로 들어왔다.\n\n"드릴 것이 마땅치 않지만… 이거라도 드시면 주린 배가 조금은 채워질 겁니다."\n\n건조된 생선… 아미야와 아이린의 말로는 린수라 불리는 음식인 듯하다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is a long line of people waiting outside a run-down building.\n\nInside, people in hoods are distributing something to the visitors.\n\n"I thank the ocean's blessings."\n\n"No, no. We only wish to help you sate your hunger, even a little. ... Hm?"\n\n"We haven't seen you around here. Clearly, you've traveled far to get here—welcome, welcome."\n\n"Sorry, everyone—please understand, they're new here."\n\nPeople in hoods dragged us inside.\n\n"It's not much, but... this should hopefully be able to sate your hunger."\n\nDried fish, huh... Amiya and Irene called them "finbeasts".
   PL: Przed obskurnym budynkiem mnóstwo ludzi stoi w kolejce i na coś czeka.\n\nW środku zakapturzone postacie coś rozdają wchodzącym.\n\n“Wszystko to dzięki łasce morza.”\n\n“Ależ nie ma za co. Proszę chociaż tutaj zaspokoić głód… Hm?”\n\n“Nie znam państwa. Z wyglądu przybyli państwo z daleka; proszę, zapraszamy do środka.”\n\n“To nowi goście, więc proszę wszystkich o wyrozumiałość.”\n\nZakapturzeni wprowadzili nas do środka.\n\n“Nie mamy wiele do zaoferowania… ale to chociaż trochę zaspokoi głód.”\n\nSuszona ryba… Amiya i Irene mówią, że to podobno łuskowiec.
412. [Wydarzenie [971077] — opcja 1 — opcja wyboru] 옆사람들에게 양보한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#0].message
   limit: do 120 znaków
   EN: Let the other people have it first.
   PL: Oddać jedzenie innym.
413. [Wydarzenie [971077] — opcja 1 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#0].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Wydarzenie [971077] — opcja 1 — wariant 1 — rezultat wyboru] 굶주린 시선이 옆에서 느껴져, 조용히 음식을 옆자리에 앉은 사람에게 양보했다.\n\n곧 옆 사람은 며칠을 굶은 듯 허겁지겁 말린 음식을 뜯어먹기 시작했다.\n\n천천히 먹지 않으면 체할 텐데…\n\n이곳에 더 머물 이유가 없어 밖으로 나왔다.\n\n그 순간, 두건 쓴 자들의 시선이 이쪽을 향하는 듯한 기분이 들었지만…\n\n어수선한 틈을 타 자리에서 벗어날 수 있었다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#0].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There were people staring hungrily at our food, so we quietly handed it over.\n\nThey began to shovel in the food, as though they've missed more than a few meals.\n\nUnless they slow down, they're going to make themselves sick...\n\nWithout any reason to stay, we left the building.\n\nI felt a little prick on the back of my head, as though the hooded people were staring at us as we walked away, but...\n\nwe managed to quicken our pace and disappear.
   PL: Czując obok głodne spojrzenia, po cichu oddałem jedzenie sąsiadowi.\n\nTen od razu łapczywie zaczął rwać suszoną strawę, jakby nie jadł od kilku dni.\n\nJeśli nie zwolni, rozchoruje się…\n\nNie mieliśmy powodu dłużej tam zostawać, więc wyszliśmy.\n\nW tej chwili poczułem, że zakapturzone postacie kierują na nas wzrok…\n\nale w panującym zamieszaniu udało się nam wymknąć.
415. [Wydarzenie [971077] — opcja 2 — opcja wyboru] 슬쩍 챙겨두고 먹은 척 한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#1].message
   limit: do 120 znaków
   EN: Slip them into our bags and pretend we ate them.
   PL: Ukradkiem schować i udawać, że zjedliśmy.
416. [Wydarzenie [971077] — opcja 2 — podpowiedź efektu] 우울 · 오만 유리 판정 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom & Pride Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha): otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971078]: 971078 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

417. [Wydarzenie [971078] — tytuł] 시테러들과 한창 싸우는 중인 재판관
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].title
   limit: do 70 znaków
   EN: An Inquisitor Locked in a Fight Against Sea Terrors
   PL: Sędzia w samym środku walki z Sea Terrorami
418. [Wydarzenie [971078] — opis] 해풍이 불어오는 새하얀 건물 사이.\n\n산처럼 쌓인 바다 괴물들의 시체 위로 누군가 등불을 치켜들고 주변을 바라보고 있다.\n\n아이린과 비슷한 복장으로 미루어보아… 그 또한 재판관인 듯 보인다.\n\n"최전선에 왜 시민들이 남아있지?"
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Through the ocean wind blowing between white buildings,\n\nsomeone stands with a lamplight and looks around, the bloom illuminating the piles of sea monster corpses.\n\nGiven the clear similarities between his and Irene's outfit... he must be an Inquisitor, too.\n\n"What are the civilians doing out here, on the front lines?"
   PL: Między śnieżnobiałymi budynkami, przez które wieje morski wiatr.\n\nNa górze trupów morskich potworów ktoś stoi z uniesioną latarnią i rozgląda się wokół.\n\nSądząc po stroju podobnym do stroju Irene… to też sędzia.\n\n“Czemu na pierwszej linii zostali cywile?”
419. [Wydarzenie [971078] — opcja 1 — opcja wyboru] 재판관에게 인도 받아 피난 중이다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].options[#0].message
   limit: do 120 znaków
   EN: An Inquisitor is leading our evacuation.
   PL: Sędzia wyprowadza nas w bezpieczne miejsce.
420. [Wydarzenie [971078] — opcja 1 — podpowiedź efektu] 분노 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
421. [Wydarzenie [971078] — opcja 2 — opcja wyboru] 우리도 재판관을 도우러 왔다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].options[#1].message
   limit: do 120 znaków
   EN: We're here to help the Inquisitors.
   PL: Przyszliśmy pomóc sędziom.
422. [Wydarzenie [971078] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Wydarzenie [971078] — opcja 2 — wariant 1 — rezultat wyboru] "마음만 고맙게 받지."\n\n"시민의 역할은 무사히 돌아가 이베리아의 부흥을 돕는 일이다."\n\n"이곳, 최전선에서 바다의 침략을 막아내는 것은… 국가를 위해 모든 것을 바치기로 한 우리 재판관들로 충분하다네."\n\n재판관은 그 말을 끝으로 우리를 빠르게 피난시켰다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971078].options[#1].result[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I appreciate the sentiment."\n\n"But the role of a civilian is to survive and contribute to Iberia's revival."\n\n"You needn't sacrifice yourselves on the front lines to hold the line against the very sea... for that is the Inquisitors' role.\n\nWith that, the Inquisitor quickly saw us away from here.
   PL: “Dziękuję za dobre chęci.”\n\n“Zadaniem obywateli jest wrócić cało i pomóc w odrodzeniu Iberii.”\n\n“Tu, na pierwszej linii, odpieranie najazdu morza… to sprawa dla nas, sędziów, którzy przysięgli oddać ojczyźnie wszystko.”\n\nPo tych słowach sędzia szybko odprowadził nas w bezpieczne miejsce.

## Wydarzenie interaktywne [971079]: 971079 (ActionEvents-pilgrimage)
- plik gry: `ActionEvents-pilgrimage.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

424. [Wydarzenie [971079] — tytuł] 선망하여 표류하는 메이어스 전투 직전, 회복 및 부활 노드
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971079].title
   limit: do 120 znaków
   EN: The last node before the boss battle against Distorted Mayors. Heals and revives allies.
   PL: Tuż przed walką z Mayors, Tęskniącym Rozbitkiem: leczenie i wskrzeszenie
425. [Wydarzenie [971079] — opis] 도시가 형상화된 듯한 방주의 중앙.\n\n눈부신 빛이 일렁이는 저곳에... 아마도 메이어스가 있을 것이다.\n\n"…잠시 쉬었다 가자."\n\n"괜찮으신가요, 박사님?"\n\n"조금만 쉬면… 괜찮아질 것 같아…"\n\n"후후… 체력을 기르지 않으면, 아미야 씨에게 업혀 다니시게 될지도 모르겠어요."\n\n"돌아가면… 켈시 말대로 운동 좀 열심히 해야겠어."\n\n"훗. 만약의 경우, 관리자님은 제가 업어드리겠습니다."\n\n<필요 없어.>\n\n메이어스가 바란 이상향, 빛의 중심에 가까워졌기 때문일까.\n\n돌아다니는 시본들은 다친 우리를 한 번씩 물끄러미 바라볼 뿐, 달려들지 않고 우리를 지나쳤다.\n\n그 시선은… 마치 걱정하는 것처럼도 느껴져서, 수감자들은 대부분 미묘한 표정으로 그들에게서 눈을 돌렸다.\n\n"슬픔... 회한... 어쩌면, 자신이 고민했던 시간에 대한 부정일지도 모를 감정이 느껴져요."\n\n"메이어스 씨는 돌아올 수 있는 걸까요?"\n\n<돌아오게 만들어야지. 그걸 위해 여기에 들어온 거니까.>\n\n<조금만 더 쉬고 출발하자.>
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971079].desc
   limit: do 1420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the center of what appears to be an ark symbolizing the City,\n\nat the center of that brilliant, golden light... must be Mayors.\n\n"Let's take a quick break here."\n\n"Are you alright, Doctor?"\n\n"I just need to take a... quick breather..."\n\n"Fuhu... You should probably work on your cardio, or Miss Amiya might have to piggyback you around."\n\n"Yeah, well... once we get back, I'll start working out like Kal'tsit suggested."\n\n"Hmph. Executive Manager, if it ever comes to it, you may trust me with the piggybacking."\n\n<I'm good.>\n\nPerhaps being in close proximity to Mayors's vision of utopia and the center of the light did something...\n\nSeaborns near us only gave us a passing glance without attacking us.\n\nSomething about the way they looked at us felt like... they were concerned about us—the Sinners couldn't help but look away with a funny feeling.\n\n"I feel... sorrow, regret... Maybe these feelings are denials for all those times she spent agonizing over this."\n\n"Can we really bring back Miss Mayors?"\n\n<We'll help her return. That's what we're here to do, after all.>\n\n<Alright, let's rest up for a bit before moving on.>
   PL: Środek arki, która zdaje się wyobrażać Miasto.\n\nTam, gdzie faluje oślepiające światło… jest pewnie Mayors.\n\n“…Odpocznijmy chwilę.”\n\n“Wszystko w porządku, Doktorze?”\n\n“Chwila odpoczynku… i chyba będzie dobrze…”\n\n“Hi, hi… Bez treningu kondycji może się skończyć tym, że panna Amiya będzie Doktora nosić na plecach.”\n\n“Jak wrócimy… trzeba będzie wziąć się za ćwiczenia, tak jak mówi Kal’tsit.”\n\n“Hm. W razie czego to ja poniosę Kierownika na plecach.”\n\n<Nie trzeba.>\n\nMoże dlatego, że zbliżyliśmy się do krainy, o której marzyła Mayors, do środka światła…\n\nkrążące Seaborny tylko przyglądały się nam, rannym, i mijały nas, nie atakując.\n\nTe spojrzenia… wydawały się niemal zatroskane, więc większość Grzeszników z niewyraźną miną odwracała od nich wzrok.\n\n“Czuję smutek… żal… może nawet wyparcie się całego czasu, który spędziła na rozterkach.”\n\n“Czy pani Mayors zdoła wrócić?”\n\n<Musimy sprawić, żeby wróciła. Po to tu weszliśmy.>\n\n<Odpocznijmy jeszcze chwilę i ruszamy.>
426. [Wydarzenie [971079] — opcja 1 — opcja wyboru] 정비를 마치고 이동한다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971079].options[#0].message
   limit: do 120 znaków
   EN: Take a moment to collect ourselves, then move on.
   PL: Doprowadzić się do porządku i ruszyć dalej.
427. [Wydarzenie [971079] — opcja 1 — wariant 1 — rezultat wyboru] 충분한 휴식을 취하고, 굴절된 빛 너머로 걸음을 옮겼다.
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971079].options[#0].result[#0]
   limit: do 120 znaków
   EN: After taking enough rest, we continue on toward the refracted light.
   PL: Odpoczęliśmy, ile trzeba, i ruszyliśmy dalej, za załamane światło.

## Wydarzenie interaktywne [10814]: Daily Life (ActionEvents-tktRe)
- plik gry: `ActionEvents-tktRe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

428. [Wydarzenie [10814] — nazwa] 일상 생활
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].name
   limit: do 40 znaków
   EN: Daily Life
   PL: Życie codzienne
429. [Wydarzenie [10814] — opis] "엇, 저기..."\n\n시선을 돌려보니, 누군가가 균형을 잡지 못하고 휘청이다가, 이내 아래로 추락하는 것이 보인다.\n\n아주 높지도, 낮지도 않은 위치에서 마치 깃털이 떨어지듯... 혹은 물 속을 유영하듯 천천히.\n\n"위험하네!!!"\n\n그 때, 수감자 하나가 큰 소리를 치며 위험을 알렸다.\n\n그 자를 향해 모두가 달려나갔지만, 우리가 도착을 했을 때도, 숨을 고르고 위를 올려다 보고 있을 때도 아직 높은 곳에서 천천히 떨어지고 있는 중이었다.\n\n마치 그대로 그 자를 받아 들어도 떨어지는 종잇장을 잡는 것처럼 손쉽고 가벼울 것만 같다.\n\n"...질량 마저 무시되지는 않을 것이오. 이대로 받아낸다면..."\n\n"천천히 척추가 으스러지는 것을 느끼며 즉사하는 시민을 목도하게 될 수도 있겠지."\n\n"으엑..."\n\n아직 완전히 추락하기 까지는 여유가 있다. 무언가를 찾아다가 완충할 수 있다면...
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].desc
   limit: do 1330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, there...!"\n\nI turn around to see someone precariously stumbling by the railings... before falling.\n\nFalling... like a feather dropping from a height that is neither too high nor too low, like someone slowly sinking in water.\n\n"WATCH THYSELF!!!"\n\nOne of the Sinners shouts vigorously to alert us to the danger.\n\nWe all sprinted toward the area where the person was falling, but it seemed that they were still falling by the time we got there, and we even had time to catch our breath.\n\nSomething about the ponderousness of their fall made me wonder if it would be as easy and light as grabbing a gently falling piece of paper to grab them.\n\n"... Mass as a factor can hardly be ignored in this case. Despite the ponderous speed with which they fall, if we were to bring them to a sudden stop..."\n\n"We'll get to watch every millisecond of their spine slowly turning to crumbles, and the subsequent, decidedly final agony, stretched to minutes." \n\n"Eww..."\n\nWe still have some time before they hit the ground. We have to find something to break their fall...
   PL: “Ej, tam…”\n\nOdwracam wzrok i widzę, jak ktoś traci równowagę, chwieje się, a potem spada.\n\nZ wysokości ani dużej, ani małej, powoli, jak opadające piórko… albo jakby płynął pod wodą.\n\n“Strzeż się!!!”\n\nW tej chwili jeden z Grzeszników głośno ostrzegł przed niebezpieczeństwem.\n\nWszyscy rzucili się w tamtą stronę, ale kiedy dobiegliśmy, a nawet kiedy łapaliśmy oddech, patrząc w górę, on wciąż powoli spadał z wysoka.\n\nZdawało się, że złapanie go będzie łatwe i lekkie jak złapanie spadającej kartki papieru.\n\n“…Masy wszak nikt nie unieważni. Jeśli złapiemy go tak po prostu…”\n\n“Być może zobaczymy, jak obywatel ginie na miejscu, czując, jak powoli miażdży mu się kręgosłup.”\n\n“Fuj…”\n\nDo upadku zostało jeszcze trochę czasu. Gdyby znaleźć coś, co go zamortyzuje…
430. [Wydarzenie [10814] — opcja 1 — opcja wyboru] 완충이 될 만한 물건을 찾아 가지고 온다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#0].message
   limit: do 120 znaków
   EN: Find something to break their fall.
   PL: Znaleźć i przynieść coś, co zamortyzuje upadek.
431. [Wydarzenie [10814] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Sloth Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo): otrzymujesz E.G.O Gift (Drżenie)
432. [Wydarzenie [10814] — opcja 2 — opcja wyboru] 두 팔을 뻗어 떨어지는 주민을 받아낼 준비를 한다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#1].message
   limit: do 120 znaków
   EN: Reach out our arms to grab the falling civilian.
   PL: Wyciągnąć ręce i przygotować się na złapanie spadającego mieszkańca.
433. [Wydarzenie [10814] — opcja 2 — wariant 1 — rezultat wyboru] "뭘 그렇게까지 해. 이런 건 요령이라고."\n\n수감자들은 그럴 필요없다는 듯 서로 둥글게 모이더니, 낙하하는 자를 받아냈다.\n\n"가, 감사합니다..."\n\n그 자는 감사하다는 듯, 자신이 가진 것을 일부를 건네주었다.\n\n...그마저도 느렸지만, 수감자들은 이미 익숙해진 듯 누구 하나 볼멘소리 없이 기다려주었다가 그 자를 환송했다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#1].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No need to go that far. Come on, fellas. Let me show you how it's done."\n\nThe Sinners made a small circle under the falling person, and successfully broke their fall.\n\n"T-thank you so much..."\n\nThey thanked us, and handed us a small portion of what they were carrying.\n\n... Very slowly. But the Sinners had grown used to it at this point, so we all waited patiently before seeing them off.
   PL: “Po co tyle zachodu. Tu trzeba mieć wprawę.”\n\nGrzesznicy, jakby nie widzieli potrzeby szukania czegokolwiek, stanęli w kręgu i złapali spadającego.\n\n“D-dziękuję…”\n\nW podzięce oddał nam część tego, co miał przy sobie.\n\n…Nawet to robił powoli, ale Grzesznicy najwyraźniej już przywykli, bo nikt nie marudził; cierpliwie poczekali i odprowadzili go.
434. [Wydarzenie [10814] — opcja 2 — wariant 2 — rezultat wyboru] "뭘 그렇게까지 해. 이런 건 요령이라고."\n\n수감자들은 그럴 필요없다는 듯 서로 둥글게 모이더니, 낙하하는 자를 받아냈다.\n\n"가, 감사합니다..."\n\n그 자는 감사하다는 듯, 자신이 가진 것을 일부를 건네주었다.\n\n다만, 무릎을 접질린 누군가도 있었던 것 같다...
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#1].result[#1]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "No need to go that far. Come on, fellas. Let me show you how it's done."\n\nThe Sinners made a small circle under the falling person, and successfully broke their fall.\n\n"T-thank you so much..."\n\nThey thanked us, and handed us a small portion of what they were carrying.\n\nBut I'm pretty sure I saw one of the Sinners sprain their ankle...
   PL: “Po co tyle zachodu. Tu trzeba mieć wprawę.”\n\nGrzesznicy, jakby nie widzieli potrzeby szukania czegokolwiek, stanęli w kręgu i złapali spadającego.\n\n“D-dziękuję…”\n\nW podzięce oddał nam część tego, co miał przy sobie.\n\nTyle że ktoś chyba skręcił sobie kolano…

## Wydarzenie interaktywne [10815]: 10815 (ActionEvents-tktRe)
- plik gry: `ActionEvents-tktRe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

435. [Wydarzenie [10815] — opis] "멈춰! 여기는 외부인 출입 통제 구역이다."\n\nT사의 직원인 것 처럼 높은 모자를 쓴 사람이 우리를 멈춰세웠다.\n\n"T사의 의뢰를 받았거나 특별 허가를 받은 자만이 이 곳을 지나갈 수 있다."\n\n우리가 어떻게 해야할지 아리송한 표정을 짓고 있어서 인지, 그 자는 옆쪽을 가리키며 이어 말했다.\n\n"반응을 보아하니 지날 자격이 있으나 증명을 잊은 모양이군."\n\n"저 옆에서 잊었던 것을 발부 받을 수 있다. 가서 확인해보도록."
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Halt! This area is off-limits to outsiders!"\n\nA man wearing a tall top hat, presumably an employee of T Corp., stops us.\n\n"Only those contracted by T Corp., or those with special authorization slips, may pass through here."\n\nRealizing that we were just standing there dumbfounded and unsure as to what we must do, he points to the side and continues.\n\n"Hmm, looks like you do have the right to pass through here. Perhaps you've misplaced your pass."\n\n"You can request for a reissuance there, off to the side. Go try your luck there."
   PL: “Stać! To strefa zamknięta dla osób z zewnątrz.”\n\nZatrzymał nas ktoś w wysokim kapeluszu, jak pracownik T Corp.\n\n“Przejść tędy mogą wyłącznie ci, którzy przyjęli zlecenie od T Corp. albo otrzymali specjalne zezwolenie.”\n\nMoże dlatego, że mieliśmy niepewne miny, jakbyśmy nie wiedzieli, co robić, wskazał na bok i ciągnął dalej.\n\n“Sądząc po reakcji, macie prawo przejścia, tylko zapomnieliście dokumentu.”\n\n“Tam z boku można otrzymać to, czego zapomnieliście. Proszę iść i sprawdzić.”
436. [Wydarzenie [10815] — opcja 1 — opcja wyboru] 허가를 받는다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#0].message
   limit: do 120 znaków
   EN: Receive a pass.
   PL: Uzyskać zezwolenie.
437. [Wydarzenie [10815] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#0].messageDesc
   limit: do 120 znaków
   EN: Lust & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
438. [Wydarzenie [10815] — opcja 2 — opcja wyboru] 의뢰를 받는다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#1].message
   limit: do 120 znaków
   EN: Take a contract.
   PL: Przyjąć zlecenie.
439. [Wydarzenie [10815] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (uniwersalny)
440. [Wydarzenie [10815] — opcja 2 — wariant 1 — rezultat wyboru] "요새 T사에도 골치 아픈 사건들이 많아서요. 외부인에게도 의뢰를 부탁하고 있습니다."\n\n"마침 유로지비가 이 곳에서 난동을 부리겠다는 성명을 냈죠. 그들을 격퇴하면, 허가원 없이 배지를 드리겠습니다."그 말이 끝마쳐지자 마자, 인상적인 스카프를 두른 자들이 하나 둘 나타나기 시작했다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#1].result[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Well, we've had some trouble 'round these parts at T Corp. We'll welcome outside help if we can get it."\n\n"One of them being the Yurodiviye—they've put out a manifesto or what have you, that they're thinking of stirring trouble here. Take them out, and we can hand you a badge without having to go through the process of getting a separate pass permit." As if on cue, we found ourselves surrounded by a group of people in striking scarves.
   PL: “Ostatnio i w T Corp. jest mnóstwo kłopotliwych incydentów. Prosimy o pomoc nawet osoby z zewnątrz.”\n\n“Akurat Jurodiwi ogłosili, że zamierzają tu urządzić zadymę. Jeśli ich odeprzecie, dostaniecie odznakę bez wniosku o przepustkę.”Ledwie skończył mówić, zaczęli się pojawiać, jeden po drugim, ludzie w rzucających się w oczy szalikach.
441. [Wydarzenie [10815] — opcja 3 — opcja wyboru] 경고장을 보인다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#2].message
   limit: do 120 znaków
   EN: Present the Warning Notice.
   PL: Pokazać list ostrzegawczy.
442. [Wydarzenie [10815] — opcja 3 — podpowiedź efektu] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#2].messageDesc
   (powtórzenie elementu 439 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Wydarzenie [10815] — opcja 3 — wariant 1 — rezultat wyboru] "...의도를 모르겠군요."\n\n"경고장을 제시해서 당신들에게 어떤 이득이 있는 걸까요?"\n\n"어차피 전산 검색을 하면 당신들이 경고를 받았다는 사실을 알았겠지만... 아, 혹시 제 시간을 아껴주려는 의도였을까요?"\n\n"배려 깊은 판단은 감사드립니다. 그렇다면 서로 시간 낭비 없이, 깔끔하게 진행하시도록 하죠."\n\n그 말이 끝마쳐지자 마자, 사이렌이 울리면서 접수처의 셔터가 닫혔다.\n\n...이윽고 T사의 직원들이 우리를 에워 쌌다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#2].result[#0]
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Alright? But... why?"\n\n"What benefit could you possibly have to gain from presenting that warning slip?"\n\n"I mean, I was going to search your names in the system, which would have shown that you've all been warned; meaning, it was only a matter of time before I—hang on, were you all trying to save my time?"\n\n"Well, I do appreciate the gesture, chaps. Let's not waste any more time and wrap this up."\n\nThen, as if on cue, a shudder drops in front of the reception desk, and a siren begins to blare.\n\n... It wasn't long before we were surrounded by T Corp. employees.
   PL: “…Nie rozumiem, o co państwu chodzi.”\n\n“Jaki pożytek mają państwo z pokazania listu ostrzegawczego?”\n\n“Przecież i tak po sprawdzeniu w systemie dowiedziałbym się, że dostali państwo ostrzeżenie… Ach, czyżby chcieli państwo zaoszczędzić mi czasu?”\n\n“Dziękuję za tę troskliwość. W takim razie załatwmy to sprawnie, bez marnowania czasu.”\n\nLedwie skończył mówić, zawyła syrena i roleta przy recepcji opadła.\n\n…Wkrótce otoczyli nas pracownicy T Corp.

## Wydarzenie interaktywne [10816]: 10816 (ActionEvents-tktRe)
- plik gry: `ActionEvents-tktRe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

444. [Wydarzenie [10816] — opis] 어느 골목, 거칠게 그려진 듯한 포스터가 붙어있다.\n\n포스터에는 작은 안내 문구와 함께, 어느 장소로의 안내가 있다.\n\n'시간은 없고 불만만 있는 당신, 유로지비로.\n\n부조리함에 수긍하며 살텐가?\n\n부조리함을 부수기 위해 살텐가?\n\n간절하게 바라고 바라면, 가능하다.\n\n원한다면, 이 포스터를 떼어내 열차표로 삼아라.\n\nXXX 골목길에서 XX도 방향으로 일속 120km의 속도로 혼자 올 것.'
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We turn into a corner and come across a rather crudely drawn poster.\n\nWritten on the poster is a brief introduction next to a small note with directions.\n\n'Running low on time, but burning full of frustration? Then come join the Yurodiviye.\n\nAre you content with letting the inequity walk all over you?\n\nOr would you rather live for its destruction?\n\nDesire it, desire it hard!\n\nTake this poster, let it be your train ticket.\n\nAt the ■■■ alley, face the ■■ road and walk at a speed of 120km per day. Alone.'
   PL: W pewnym zaułku wisi plakat, jakby naszkicowany niedbałą ręką.\n\nObok krótkiego hasła podano wskazówki, jak dotrzeć w pewne miejsce.\n\n‘Nie masz czasu, a masz tylko pretensje? Wstąp do Jurodiwych.\n\nBędziesz żyć, godząc się z niesprawiedliwością?\n\nCzy będziesz żyć, by ją zburzyć?\n\nJeśli zapragniesz, gorąco zapragniesz, to możliwe.\n\nJeśli chcesz, zerwij ten plakat i niech będzie twoim biletem na pociąg.\n\nZ zaułka XXX w kierunku drogi XX, z prędkością 120 km na dobę, przybądź w pojedynkę.’
445. [Wydarzenie [10816] — opcja 1 — opcja wyboru] 포스터를 떼어내고 쓰여져 있는 곳으로 향한다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#0].message
   limit: do 120 znaków
   EN: Take the poster, and follow the directions on the note.
   PL: Zerwać plakat i ruszyć we wskazane miejsce.
446. [Wydarzenie [10816] — opcja 1 — podpowiedź efektu] 색욕 · 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust, Sloth, and Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)
447. [Wydarzenie [10816] — opcja 2 — opcja wyboru] 포스터를 무시한다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#1].message
   limit: do 120 znaków
   EN: Ignore the poster.
   PL: Zignorować plakat.
448. [Wydarzenie [10816] — opcja 2 — wariant 1 — rezultat wyboru] 유로지비가 어떤 의도로 단원들을 모집하는 지는 궁금하긴 하지만, 여기서 굳이 시간을 소모하는 것은 아까운 일이다.\n\n포스터에서 눈을 떼고 수감자들과 함께 자리를 떠났다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#1].result[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It does make one wonder: what could the Yurodiviye be recruiting for? But it seems to be a waste of time to follow this lead.\n\nI look away from the poster and hurry myself alongside the Sinners.
   PL: Ciekawe, w jakim celu Jurodiwi werbują członków, ale szkoda tracić tu czas.\n\nOderwałem wzrok od plakatu i odszedłem razem z Grzesznikami.
449. [Wydarzenie [10816] — opcja 3 — opcja wyboru] 낙수의 잔을 꺼내든다
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#2].message
   limit: do 120 znaków
   EN: Brandish the Chalice of Trickle-down.
   PL: Wyciągnąć Kielich Skapywania
450. [Wydarzenie [10816] — opcja 3 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#2].messageDesc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [Wydarzenie [10816] — opcja 3 — wariant 1 — rezultat wyboru] 먼 곳에서 누군가가 다가온다.\n\n"이봐, 그 잔은..."\n\n"그래. 언젠가 들어본 적이 있어. 단원의 차림을 하고 있지는 않지만, 부의 재분배를 위해 노력하고 있는 자가 있다는 걸."\n\n"고생이 많군, 동지... 이 기계가 도움이 될 거야."\n\n그는 무슨 오해를 한 것인지, 나의 어깨를 툭툭 두드린 뒤, 무언가를 쥐어주고 떠났다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#2].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someone approaches from a distance.\n\n"Wait, that chalice..."\n\n"Of course, I've heard the tales. Someone working hard for the redistribution of wealth, despite not wearing our color..."\n\n"Keep up the good work, comrade... this machine'll come in handy, take it."\n\nClearly, he must've been mistaken. He patted my shoulder lightly before leaving something in my hands.
   PL: Z daleka ktoś się zbliża.\n\n“Hej, ten kielich…”\n\n“Tak. Kiedyś o tym słyszałem. Że jest ktoś, kto nie nosi stroju naszych, ale stara się o redystrybucję bogactwa.”\n\n“Ciężko ci, towarzyszu… Ta maszynka ci się przyda.”\n\nNie wiem, co sobie ubzdurał, ale poklepał mnie po ramieniu, wcisnął mi coś do ręki i odszedł.

## Wydarzenie interaktywne [10817]: 10817 (ActionEvents-tktRe)
- plik gry: `ActionEvents-tktRe.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

452. [Wydarzenie [10817] — opis] 멀리서 부터 간절한 목소리가 들려온다.\n\n"너도 내 동료가 되어라. 이 부조리함을 함께 부수는 거야."\n\n또 다른 목소리도 말한다.\n\n"애처롭게 죽어가는 가여운 시간을 구하는 일이다. 성스러운 일이지."\n\n다른 목소리는 신이 난 듯 말한다.\n\n"괴도가 되는 거야. 괴도, 알지? 정의로운 도둑이 되는 거지. 아니, 강도인가?"\n\n...이 틈을 타 저들을 기만하는 것도 좋을 지 모르겠다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10817].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A desperate voice echoes from afar.\n\n"Join us. Let's tear down the inequities, together."\n\nAnother voice speaks.\n\n"We're saving time from their poor, miserable deaths. This is a holy deed."\n\nAnother voice speaks excitedly.\n\n"Join us, mate. Become one of the phantom thieves. Know them blokes, right? The gentleman thieves, the thieves who serve justice... Hm, or are we more like muggers of justice?"\n\n... Maybe we can use this as an opportunity to trick them.
   PL: Z oddali dobiega żarliwy głos.\n\n“Zostań i ty naszym towarzyszem. Razem zburzymy tę niesprawiedliwość.”\n\nOdzywa się inny głos.\n\n“To ratowanie biednego czasu, który żałośnie umiera. Święte dzieło.”\n\nJeszcze inny głos mówi z ożywieniem.\n\n“Zostaniesz złodziejem dżentelmenem. Złodziej dżentelmen, wiesz? Taki sprawiedliwy złodziej. Albo nie, raczej rabuś?”\n\n…Może warto skorzystać z okazji i ich oszukać.
453. [Wydarzenie [10817] — opcja 1 — opcja wyboru] 합류하는 척 한다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10817].options[#0].message
   limit: do 120 znaków
   EN: Pretend to join them.
   PL: Udać, że się dołączamy.
454. [Wydarzenie [10817] — opcja 1 — podpowiedź efektu] 색욕 · 나태 유리 판정 성공 시, 모든 아군의 체력 회복
   źródło: ActionEvents-tktRe.json :: dataList[id=10817].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust & Sloth Advantage check. Pass to heal all allies’ HP.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: wszyscy sojusznicy odzyskują HP
455. [Wydarzenie [10817] — opcja 2 — opcja wyboru] 거부한다.
   źródło: ActionEvents-tktRe.json :: dataList[id=10817].options[#1].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odmówić.
456. [Wydarzenie [10817] — opcja 2 — wariant 1 — rezultat wyboru] "거부...? 우리의 제안을 거부해?"\n\n"아니, 차라리 잘 됐어. 아직 우리의 존재는 드러나선 안 돼."\n\n"애초에 난 믿지 않았었다고!"\n\n"신중했어야지! 이미 우리의 대의를 저것들이 들어버렸잖아!"\n\n저마다 싸우는 것 같은 소리가 들리더니, 곧 의견이 정리 된 듯 그 자는 앞으로 다가왔다.\n\n"이 이야기는 잊어라. 아직 우리끼리도 합의되지 않은 내용을 제안해버렸군."
   źródło: ActionEvents-tktRe.json :: dataList[id=10817].options[#1].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You refuse...? You refused us...?"\n\n"No, this is better. It is not yet the time for the secrecy of our existence to be revealed."\n\n"I never had any faith in them to begin with!"\n\n"Couldn't you have been a tad more careful? They already heard everything! About our purpose!"\n\nThe voices seem to argue amongst one another for a moment before the figure finally approaches us.\n\n"Forget we ever had this conversation. It seems that our offer was made in haste, without a proper agreement made even amongst us."
   PL: “Odmowa…? Odrzucacie naszą propozycję?”\n\n“Nie, tak nawet lepiej. Nasze istnienie nie może jeszcze wyjść na jaw.”\n\n“Od początku im nie ufałem!”\n\n“Trzeba było uważać! Oni już usłyszeli o naszej sprawie!”\n\nRozległy się odgłosy kłótni, aż w końcu, gdy chyba ustalili wspólne zdanie, ktoś wystąpił naprzód.\n\n“Zapomnijcie o tej rozmowie. Zaproponowaliśmy coś, czego nie uzgodniliśmy jeszcze nawet między sobą.”

## Wydarzenie interaktywne [971121]: The Exemplar Fixer (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

457. [Wydarzenie [971121] — nazwa] 해결사의 본보기
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].name
   limit: do 40 znaków
   EN: The Exemplar Fixer
   PL: Wzorzec Fiksera
458. [Wydarzenie [971121] — opis] 좁은 길모퉁이 끝, 젊은 해결사 둘이 고개를 맞댄 채 함께 잡지를 펼쳐보고 있었다.\n자기 몸보다 두 배는 긴 코트를 두르고 이리저리 매무새를 만지는 그 모습은 퍽 우스꽝스러워 보인다.\n\n“어때, 좀 비슷해보여?”\n“퍽이나. 옷만 비슷하게 따라입는다고 그 사람처럼 되겠냐?”\n“씁... 그런가? 그래도 이러면 좀 마음가짐이라는게 달라질 테니까...”\n\n그 말을 들은 해결사가 실소를 터뜨리더니 곁을 지나가던 우리에게 말을 걸었다.\n\n“마침 잘됐네. 보아하니 당신들도 해결사 같은데 이 친구한테 한마디 만 해줘. 아까부터 코트 깃만 30분째 만지작거리고 있다니까.”
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].desc
   limit: do 1200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I saw two young Fixers huddled at the end of a stiflingly narrow street corner, poring over a magazine together.\nOne of them wore a long coat that seemed made for someone at least twice his height. It was a comical sight, him fussing with the hems in a desperate bid to make them look remotely fitting.\n\n"How do I look? Getting there?"\n"Getting to look like a parody of that Fixer, maybe. Trust me, dude. There's only so much clothes can do to make the man, even if it's the same kind of coat <i>he</i> wears."\n"Tsk... Really? Still, it should at least help me feel badass... And what's being a Fixer if not all about that mindset...?"\n\nThe other Fixer let out a sarcastic snort, then leaned toward us and whispered loudly.\n\n"Boy, am I glad to see some real Fixers out here. You <i>are</i> Fixers, right? At least you do look the part. Why don't you come talk some sense into him? Poor guy's been popping the collar in a hundred different ways for the last 30 minutes."
   PL: Na końcu wąskiego zaułka dwaj młodzi Fikserzy, pochyleni głowa przy głowie, kartkowali razem czasopismo.\nJeden z nich miał na sobie płaszcz dwa razy dłuższy od siebie i co chwilę coś w nim poprawiał, co wyglądało dość komicznie.\n\n“No i jak, trochę podobnie?”\n“Akurat. Myślisz, że jak się ubierzesz tak samo, to staniesz się taki jak on?”\n“Ech… Tak myślisz? Ale przynajmniej inaczej się wtedy do wszystkiego podchodzi…”\n\nSłysząc to, drugi Fikser parsknął śmiechem i zagadnął nas, gdy przechodziliśmy obok.\n\n“O, w samą porę. Wyglądacie na Fikserów, to powiedzcie mu coś. Od pół godziny tylko kołnierz poprawia.”
459. [Wydarzenie [971121] — opcja 1 — opcja wyboru] 어떤 점을 고쳐야 할 지 조언한다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#0].message
   limit: do 120 znaków
   EN: Give the young Fixer some genuine tips.
   PL: Doradzić, co powinien poprawić.
460. [Wydarzenie [971121] — opcja 1 — podpowiedź efektu] 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
461. [Wydarzenie [971121] — opcja 2 — opcja wyboru] 코트가 잘 어울린다고 억지로 칭찬한다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#1].message
   limit: do 120 znaków
   EN: "That coat looks great on you." (Lie)
   PL: Na siłę pochwalić, że płaszcz świetnie na nim leży.
462. [Wydarzenie [971121] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Wydarzenie [971121] — opcja 2 — wariant 1 — rezultat wyboru] “어... 멋진 코트네...”\n\n“잘 어울리네요... 맞춤 옷 같아요.”\n\n칭찬을 들은 젊은 해결사가 환하게 미소지었다.\n\n“그렇죠? 여기서 무기까지 어깨에... 이렇게 딱, 걸치면... 어때요?”\n\n...마치 어린 아이가 만화 캐릭터를 흉내내는 것 같다.\n\n기세라고 해야하나, 외모 뿐만 아니라 뿜어져 나오는 기운도 잡지와 비슷한 구석이 전혀 없다.\n\n자신만의 패션쇼가 끝날 기미를 보이지 않자, 결국 몇몇 수감자가 참지 못하고 진솔한 마음을 털어놓았다.\n\n“그러니까... 지금 코스프레를 하고 싶으신게 맞는겐가? 흐음... 신체적인 부분을 고증할 수는 없겠으나, 적어도 코트의 비율감은 맞추어야...”\n\n“그러고 일주일만 돌아다니면 너도 잡지에 실리겠네. 제목이 어떻게 달릴지는 상상하지 않는게 좋겠고.”\n\n“...너무해.”\n\n잔뜩 삐진 해결사가 코트를 바닥에 질질 끌며 자리를 떠났다.\n\n“큼... 뭐 때론 진솔한 이야기가 필요할 때도 있는 법이지. 시간 뺏어서 미안하네.”
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#1].result[#0]
   limit: do 1810 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Uh... Cool coat, my guy."\n\n"Could've, um, fooled me. It... fits you like a tailored suit."\n\nThe young Fixer beamed happily at the compliments.\n\n"Sure does, doesn't it? Now check this out. I'm gonna rest this weapon on my shoulder all nonchalant like this... and bam! How do I look?"\n\n... He looks like a small child desperately trying to look like a statuesque comic book character.\n\nAs we looked back and forth between his supposed attempt and the cover Fixer on the magazine, it slowly began to dawn on us that the difference between them was more than just sartorial; it was something on the metaphysical realm—it was a matter of "energy."\n\nBeing forced to sit through this one-man fashion show for a while slowly eroded away at the Sinners' patience until some of them finally decided to speak up.\n\n"If I might ask, young sir—thou must be engaged in an attempt at the art of 'cosplay,' indeed? Hmm... Forsooth, I concede that certain physiological disparities cannot be replicated; alas, I insist that thou seekest a coat that may better complement thy stature..."\n\n"Yeah, mate. Totally. Go 'round wearin' that shite for a week, and you'll get your own story in the magazines in no time. Don't ask me which section."\n\n"... You're all so mean."\n\nThe Fixer huffed and strode away from us, dragging that long coat behind him all the way.\n\n"*cough* I guess an honest conversation... could be an approach. Sorry about wasting your time."
   PL: “Eee… Fajny płaszcz…”\n\n“Pasuje… Jak szyty na miarę.”\n\nPochwalony młody Fikser rozpromienił się w uśmiechu.\n\n“No nie? A jak jeszcze położę broń na ramieniu… o, tak, dokładnie… To jak?”\n\n…Wygląda jak dziecko, które naśladuje postać z kreskówki.\n\nI nie chodzi tylko o wygląd, ale i o to, co bije od człowieka, o tę aurę: nie ma w nim nic z tamtego z czasopisma.\n\nSkoro jego prywatny pokaz mody nie zapowiadał się na koniec, kilku Grzeszników w końcu nie wytrzymało i wyznało szczerze, co myśli.\n\n“Rzeknij mi… azaliż to ma być cosplay? Hmm… Postury wiernie oddać się nie da, lecz proporcje płaszcza wypadałoby choć dopasować…”\n\n“Pochodź tak z tydzień, to i ciebie wydrukują w gazecie. Tylko lepiej sobie nie wyobrażaj, jaki dadzą tytuł.”\n\n“…Jesteście okropni.”\n\nObrażony Fikser odszedł, wlokąc płaszcz po ziemi.\n\n“Ekhm… No, czasem trzeba komuś powiedzieć szczerze, jak jest. Przepraszam, że zabraliśmy wam czas.”

## Wydarzenie interaktywne [971122]: Dawn Office (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

464. [Wydarzenie [971122] — nazwa] 새벽 사무소
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].name
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
465. [Wydarzenie [971122] — opis] 어디선가 흘러오는 쌉싸름한 향에 이끌려,\n‘새벽사무소’라는 간판 아래 섰다.\n\n문을 열고 들어가자, 한 노인이 소파에 앉아 서류를 읽고 있었고,\n안경을 쓴 해결사가 김이 피어오르는 찻잔을 노인 앞에 조심스럽게 내려놓았다.\n\n“흠... 의뢰인가?”\n“아니, 향을 따라왔나보군... 마침 넉넉하게 끓여둔 참이니, 한 잔씩 들고 가게.”\n“그정도로 많이 끓이지는 않았는데요...”\n\n안경을 쓴 해결사는 곤란한 듯 주전자 쪽을 힐끗 살펴봤다.\n\n“그럼 내 잔을 저쪽으로 양보하지. 그래도 손님 대접이 우선이니.”
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lured by a mysterious, pleasantly bitter scent, we stopped beneath a sign that read "Dawn Office."\n\nWhen we stepped inside, we saw an old man lounging on a couch, reading through papers, while a young man in glasses carefully set a steaming teacup in front of him.\n\n"Hmm... Are you here for a contract?"\n"Ah, I suppose you were drawn here by the smell. This tea has quite a pleasant aroma, doesn't it? We've brewed more than enough for everyone, so don't hesitate to take a cup or two."\n"Not enough for <i>everyone</i> here, Master..."\n\nThe Fixer in glasses gave the pot a concerned glance.\n\n"Then please, have mine. Guests come first, after all."
   PL: Zwabieni cierpkawym zapachem, który skądś napływał,\nstanęliśmy pod szyldem z napisem ‘Biuro Jutrzenka’.\n\nKiedy otworzyliśmy drzwi i weszliśmy do środka, na kanapie siedział staruszek i czytał dokumenty,\na Fikser w okularach ostrożnie stawiał przed nim parującą filiżankę.\n\n“Hm… Zlecenie?”\n“Nie, chyba przyszliście za zapachem… Akurat zaparzyliśmy sporo, weźcie sobie po filiżance.”\n“Aż tyle to nie zaparzyliśmy…”\n\nFikser w okularach z zakłopotaniem zerknął na czajnik.\n\n“To oddam im swoją. Ugoszczenie gości jest najważniejsze.”
466. [Wydarzenie [971122] — opcja 1 — opcja wyboru] 쌍화차를 대접받는다
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#0].message
   limit: do 120 znaków
   EN: Take the cup of Ssanghwa-cha.
   PL: Dać się poczęstować ziołową herbatą
467. [Wydarzenie [971122] — opcja 1 — podpowiedź efektu] 선택 시, 모든 아군 체력 · 정신력 회복
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to heal HP & SP for all allies
   PL: Po wyborze wszyscy sojusznicy odzyskują HP i Poczytalność.
468. [Wydarzenie [971122] — opcja 1 — wariant 1 — rezultat wyboru] 두 손으로 감싼 찻잔에서 온기가 전해진다.\n혀끝에 닿은 쓴맛에 얼굴을 살짝 찌푸렸지만, 한 모금 넘기고 나니 은은한 단맛이 입안에 맴돌았다.\n\n잔을 내려놓을 즈음에는, 잔뜩 힘이 들어가 있던 어깨도 조금 느슨해져 있었다.\n\n“바쁘게 사는 것도 좋지만, 차 한 잔 마시는 동안에는 긴장을 좀 내려놓고 푹 쉬시게.”\n“누구에게나 숨 돌릴 틈 정도는 있어야하지 않겠나?”\n\n노인은 우리가 잔을 비울 때까지, 이곳에 온 용건에 대해서는 한마디도 묻지 않았다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#0].result[#0]
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Comforting warmth spread through the hands that cradled the teacups.\nThe Sinners' faces briefly scrunched up at the initial bitterness, but a gentle sweetness lingered after each sip.\n\nBy the time we emptied our cups, our shoulders—which had tensed up without us realizing—had finally relaxed.\n\n"There's nothing wrong with keeping busy, but allow yourselves a brief respite with a nice cup of tea."\n"Everyone needs a moment to unwind, hm?"\n\nFollowing his own advice, the old man never once asked what had brought us there as we drank our tea.
   PL: Ciepło filiżanki objętej obiema dłońmi rozchodzi się po ciele.\nGorycz na koniuszku języka sprawiła, że lekko się skrzywiłem, ale po pierwszym łyku w ustach została delikatna słodycz.\n\nZanim odstawiłem filiżankę, mocno spięte ramiona zdążyły się trochę rozluźnić.\n\n“Dobrze jest żyć pracowicie, ale przy herbacie trzeba odłożyć napięcie i porządnie odpocząć.”\n“Każdy powinien mieć chwilę na złapanie oddechu, nie sądzicie?”\n\nDopóki nie dopiliśmy herbaty, staruszek ani słowem nie zapytał, z czym przyszliśmy.
469. [Wydarzenie [971122] — opcja 2 — opcja wyboru] 끓이는 법을 배워본다
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#1].message
   limit: do 120 znaków
   EN: Brew our own batch of ssanghwa-cha.
   PL: Nauczyć się parzenia
470. [Wydarzenie [971122] — opcja 2 — podpowiedź efektu] 분노 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#1].messageDesc
   limit: do 120 znaków
   EN: Wrath Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971123]: The Knight of Despair (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

471. [Wydarzenie [971123] — nazwa] 절망의 기사
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].name
   limit: do 40 znaków
   EN: The Knight of Despair
   PL: Rycerz Rozpaczy
472. [Wydarzenie [971123] — opis] 어두운 통로의 끝에 푸른 빛을 뿜어내는 검과 어느 기사가 홀로 자리를 지키고 있다.\n그에게 다가가자, 기사는 우리의 상처를 말없이 바라보더니 손을 내밀었다.\n\n“아직... 지킬 게 남아있었구나.”\n\n기사가 내민 손끝에는 한없이 깊은 슬픔이 잠겨있었고, 곁에 떠있는 검끝에는 끝없는 절망이 맺혀있었다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the end of a dark passage, a lone knight stands beside a sword glowing blue.\n\nAs we approach, the knight silently regards our wounds before extending a hand.\n\n"So... there is still something left to protect."\n\nA bottomless sorrow hangs about the offered hand, while the tip of the sword floating nearby seems steeped in endless despair.
   PL: Na końcu ciemnego korytarza samotnie trwa na posterunku rycerka z mieczem bijącym błękitnym blaskiem.\nGdy podeszliśmy, rycerka w milczeniu popatrzyła na nasze rany i wyciągnęła dłoń.\n\n“Więc… jeszcze zostało coś do obrony.”\n\nW wyciągniętej dłoni rycerki krył się bezdenny smutek, a na czubku miecza unoszącego się obok zawisła bezkresna rozpacz.
473. [Wydarzenie [971123] — opcja 1 — opcja wyboru] 가호를 받아들인다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#0].message
   limit: do 120 znaków
   EN: Accept the blessing.
   PL: Przyjąć błogosławieństwo.
474. [Wydarzenie [971123] — opcja 1 — podpowiedź efektu] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#0].messageDesc
   limit: do 120 znaków
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
475. [Wydarzenie [971123] — opcja 2 — opcja wyboru] 가호를 사양한다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#1].message
   limit: do 120 znaków
   EN: Decline the blessing.
   PL: Odmówić przyjęcia błogosławieństwa.
476. [Wydarzenie [971123] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Wydarzenie [971123] — opcja 2 — wariant 1 — rezultat wyboru] 아무 일도 일어나지 않았다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#1].result[#0]
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Wydarzenie [971123] — opcja 3 — opcja wyboru] 눈물로 벼려낸 검을 내민다.\n<size=75%><color=#a16a3b>E.G.O 기프트「눈물로 벼려낸 검」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#2].message
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Offer the Sword Sharpened with Tears.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Sword Sharpened with Tears"</color></size>
   PL: Podać Miecz Hartowany Łzami.\n<size=75%><color=#a16a3b>Dostępne, gdy masz E.G.O Gift “Miecz Hartowany Łzami”</color></size>
479. [Wydarzenie [971123] — opcja 3 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#2].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)
480. [Wydarzenie [971123] — opcja 3 — wariant 1 — rezultat wyboru] “이 검은...”\n\n기사는 우리가 내민 검 위에 조용히 손을 얹었다.\n기사의 눈에서 흘러내린 차갑고 검은 눈물 한 방울이 날 끝에 스며들었다.\n\n“지키지 못할 맹세로... 벼려낸 검...”\n“볼품없는 긍지뿐이지만... 받아가렴...”\n기사가 건넨 검을 받아 들자, 끝을 알 수 없는 절망이 검을 쥔 손을 타고 올라온다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#2].result[#0]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This sword..."\n\nThe Knight gently lays a hand upon the blade we offer. A droplet of cold, black tear falls from her eye and seeps into its edge.\n\n"A sword... forged and sharpened from vows that could never be kept..."\n"All I have left is this hollow pride... but please, take it..."\n\nWe accept the sword from the Knight. An unfathomable despair creeps up the arm that holds it.
   PL: “Ten miecz…”\n\nRycerka cicho położyła dłoń na podanym przez nas mieczu.\nJedna zimna, czarna łza spłynęła z jej oka i wsiąkła w ostrze.\n\n“Miecz… hartowany przysięgą, której nie zdołano dotrzymać…”\n“To tylko marna duma… ale weź go…”\nGdy przyjąłem miecz od rycerki, po dłoni, która go trzymała, popełzła rozpacz bez końca.

## Wydarzenie interaktywne [97112302]: The Knight of Despair (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

481. [Wydarzenie [97112302] — nazwa] 절망의 기사
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].name
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Wydarzenie [97112302] — opis] 어두운 통로의 끝에 푸른 빛을 뿜어내는 검과 어느 기사가 홀로 자리를 지키고 있다.\n그에게 다가가자, 기사는 우리의 상처를 말없이 바라보더니 손을 내밀었다.\n\n“아직... 지킬 게 남아있었구나.”\n\n기사가 내민 손끝에는 한없이 깊은 슬픔이 잠겨있었고, 곁에 떠있는 검끝에는 끝없는 절망이 맺혀있었다.
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].desc
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Wydarzenie [97112302] — opcja 1 — opcja wyboru] 가호를 받아들인다.
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#0].message
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Wydarzenie [97112302] — opcja 1 — podpowiedź efektu] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#0].messageDesc
   (powtórzenie elementu 474 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Wydarzenie [97112302] — opcja 2 — opcja wyboru] 가호를 사양한다.
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#1].message
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Wydarzenie [97112302] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Wydarzenie [97112302] — opcja 2 — wariant 1 — rezultat wyboru] 아무 일도 일어나지 않았다.
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#1].result[#0]
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971124]: Wedge Office (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

488. [Wydarzenie [971124] — nazwa] 쐐기 사무소
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].name
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
489. [Wydarzenie [971124] — opis] 고풍스러운 문 앞에 ‘쐐기 사무소’라고 적힌 간판이 걸려있었다.\n우리가 조심스럽게 문을 두드리자, 키 작은 해결사 둘이 문을 열어주었다.\n\n“의뢰 때문에 온 거야?”\n“손님에게 그게 무슨 말버릇이야.”\n“시비는. 그럼 뭐라고 하는데.”\n“의뢰하러 방문하신 거야?”\n“야! 그게 그거잖아.”\n“좀 더 공적인 표현이야. 이걸 모르네.”\n\n쌍둥이처럼 보이는 두 해결사가 티격태격하는 사이, 안쪽 방에서 검은 코트를 차려입은 남자가 우리를 맞이했다.\n\n“처음 보는 얼굴이로군. 보아하니, 의뢰로 찾아온 손님은 아닌 것 같고. 일감을 찾아 왔나?”
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A sign reading "Wedge Office" hangs over an elegant, old-fashioned door.\n\nWe knock cautiously, and two petite Fixers answered the door and received us.\n\n"You guys here to give us a contract?"\n"Is that any way to address a visitor? You should be more polite."\n"Oh, don't start. What do you want me to say?"\n"<i>May I ask</i> if you guys are here to </i>commission</i> a contract?"\n"... How's that supposed to be more 'polite'?"\n"It's called 'professional tone.' How ignorant can you be?"\n\nAs the two Fixers, seemingly twins, bicker with each other, a man in a neat black coat emerges from the back room to greet us.\n\n"I don't believe we've met. You don't look like clients with a request... Are you looking for work?"
   PL: Nad staroświeckimi drzwiami wisiał szyld z napisem ‘Biuro Klin’.\nGdy ostrożnie zapukaliśmy, otworzyło nam dwoje niskich Fikserów.\n\n“Przyszliście ze zleceniem?”\n“Co to za maniery wobec gości?”\n“Czepiasz się. To jak mam mówić?”\n“Czy przybyli państwo ze zleceniem?”\n“Ej! Przecież to jedno i to samo.”\n“To bardziej oficjalne sformułowanie. Nie wiesz tego?”\n\nGdy dwoje Fikserów, wyglądających na bliźnięta, przekomarzało się ze sobą, z pokoju w głębi wyszedł nam na spotkanie mężczyzna w eleganckim czarnym płaszczu.\n\n“Nie znam was. Na klientów ze zleceniem chyba nie wyglądacie. Szukacie roboty?”
490. [Wydarzenie [971124] — opcja 1 — opcja wyboru] 같이 일을 해보고 싶다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#0].message
   limit: do 120 znaków
   EN: Ask if we can work with them.
   PL: Chcemy z wami pracować.
491. [Wydarzenie [971124] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Keywordless E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (uniwersalny)
492. [Wydarzenie [971124] — opcja 1 — wariant 1 — rezultat wyboru] “함께 일해보고 싶다라.”\n\n잠시 우리를 살펴보던 그가 천천히 고개를 저었다.\n\n“겉으로 보기엔... 전투감각은 꽤 좋아보이지만... 판단력이 어떨지 알 수 없으니.”\n\n“아직 우리와 호흡을 맞추기는 어려워 보이는군.”\n\n“하지만, 우리 형제사무소라면 이야기가 다를지도 모르지.”\n\n그는 책상서랍 안에서 흰 크라바트 하나를 꺼내 주었다.\n\n“이걸 가지고 새벽 사무소를 찾아 가보게. 그쪽은 전투감각이 좋은 사람을 더 선호하거든.”\n\n그는 자리에서 일어나 두 해결사와 함께 우리를 배웅했다.\n\n“언젠가 또 만나길 바라지.”
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#0].result[#0]
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You want to work with us?"\n\nHe studies us for a moment, then slowly shakes his head.\n\n"You look capable in a fight, but I have no way of judging your battle analysis and decision-making skills just by looking at you."\n\n"I doubt you could work in step with us just yet."\n\n"Our sister Office might be a better fit, though."\n\nHe takes a white cravat from his desk drawer and hands it to us.\n\n"Take this to Dawn Office. They value fighting ability more than we do."\n\nHe rises and sees us out with the other two Fixers.\n\n"Perhaps we'll meet again someday."
   PL: “Chcecie z nami pracować…”\n\nPrzyglądał nam się przez chwilę, po czym powoli pokręcił głową.\n\n“Z wyglądu… wyczucie walki macie chyba niezłe… ale nie wiem, jak z waszym osądem.”\n\n“Wątpię, żebyście już teraz zgrali się z nami.”\n\n“Ale w naszym bratnim biurze może być inaczej.”\n\nWyjął z szuflady biurka białą krawatkę i nam ją podał.\n\n“Weźcie to i idźcie do Biura Jutrzenka. Oni bardziej cenią ludzi z dobrym wyczuciem walki.”\n\nWstał i razem z dwojgiem Fikserów odprowadził nas do drzwi.\n\n“Mam nadzieję, że jeszcze się kiedyś spotkamy.”
493. [Wydarzenie [971124] — opcja 2 — opcja wyboru] 형제사무소 신입이라고 한다
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#1].message
   limit: do 120 znaków
   EN: Claim to be new recruits from their sister Office.
   PL: Powiedzieć, że jesteśmy nowymi z bratniego biura
494. [Wydarzenie [971124] — opcja 2 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#1].messageDesc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Wydarzenie [971124] — opcja 2 — wariant 1 — rezultat wyboru] 그는 우리를 차례로 살펴보더니, 수상하다는 듯 물었다.\n\n“형제사무소라면, 어딜 말하는 건가?”\n\n우리가 머뭇거리자, 의혹의 시선이 더욱 깊어지려는 찰나...\n\n“새... 새벽 사무소일세!”\n\n“오... 그 친구가 신입을 들였다는 얘기는 못 들었는데.”\n\n“그... 그것은...”\n\n허를 찌르는 질문에 우리는 횡설수설하면서도 어떻게든 아는 내용을 쥐어짜 필사적으로 새벽사무소...인 척 했다.\n\n“...그래. 충분히 알아들었네.”\n\n자리에서 일어난 그는 옷걸이에 걸린 검정 모자 하나를 챙기더니 우리에게 건넸다.\n\n“자네들, 사무소에 대해 공부를 꽤나 열심히 했군.”\n\n“하지만 다음부터 누가 그런 질문을 하면 지금같은 정성스러운 대답이 오히려 어색할 수 있다는 걸 기억하게.”\n\n“웃음 참느라 혼났네.”\n\n“거짓말도 연습을 했어야지.”\n\n모자를 받은 우리가 문을 닫고 나가자마자 안쪽에서 웃음소리가 터져나왔다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#1].result[#0]
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: He looks us over one by one, then asks with a hint of suspicion.\n\n"Which sister Office would that be?"\n\nWe hesitate, and his expression grows more doubtful. Then...\n\n"'Tis D-Dawn Office!"\n\n"Oh? Salvador didn't mention taking on any new hires."\n\n"V-verily, that's—uh..."\n\nCaught off guard, we stumbled through our answers, desperately piecing together whatever we knew to pass ourselves off as Dawn Office rookies.\n\n"... I see. I believe I understand now."\n\nHe gets up, takes a black hat from the coat rack, and offers it to us.\n\n"You certainly did your homework on Fixer Offices."\n\n"But a word of advice: next time someone asks, don't go quite so far out of your way to explain yourself. It only makes you sound suspicious."\n\n"I'm telling you, I was trying not to burst out laughing."\n\n"Lies need practice too, you know."\n\nWe take the hat and step outside. As soon as the door closes, laughter erupts from within.
   PL: Przyjrzał się nam po kolei i zapytał podejrzliwie:\n\n“Bratnie biuro, czyli które?”\n\nZawahaliśmy się, a gdy w jego spojrzeniu podejrzliwość już miała się pogłębić…\n\n“Ju… Jutrzenka, ma się rozumieć!”\n\n“O… Nie słyszałem, żeby mój przyjaciel przyjął kogoś nowego.”\n\n“To… to bowiem…”\n\nZaskoczeni pytaniem, plątaliśmy się w zeznaniach, ale rozpaczliwie wyciskaliśmy z siebie wszystko, co wiedzieliśmy, udając Biuro… Jutrzenka.\n\n“…Dobrze. Wszystko jasne.”\n\nWstał, zdjął z wieszaka czarny kapelusz i nam go podał.\n\n“Nieźle się przyłożyliście do nauki o tym biurze.”\n\n“Ale zapamiętajcie: jeśli następnym razem ktoś was o to zapyta, taka staranna odpowiedź może się wydać podejrzana.”\n\n“Ledwo powstrzymałem się od śmiechu.”\n\n“Kłamać też trzeba poćwiczyć.”\n\nLedwie z kapeluszem w rękach zamknęliśmy za sobą drzwi, w środku wybuchł śmiech.

## Wydarzenie interaktywne [971125]: Wedge Office (ActionEvents-walpu10)
- plik gry: `ActionEvents-walpu10.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

496. [Wydarzenie [971125] — nazwa] 쐐기 사무소
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].name
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Wydarzenie [971125] — opis] 골목에 위치한 창구 앞. 키 차이가 꽤 나는 두 해결사가 접수처의 직원에게 무언가를 항의하고 있다.\n\n“당연히 깔끔하게 잘렸겠지. 상황 다 끝나고 수습해서 온 거니까.”\n\n“자네들이라면 보험 사기를 위해 비싼 현상보존포장까지 사용하겠나?”\n\n“약관에 따르면 지금이라도 돌아가서 몸통을 수습해오셔야...”\n\n“야. 그게 무슨 말도 안되는 소리야.”\n\n키 작은 해결사가 조곤조곤한 목소리로 보험사 직원을 매섭게 몰아붙이고 있다.\n\n“저도 일개 직원일 뿐이라서 계약사항대로 하는 수 밖에 없어요.”\n\n“그러면 계약대로 하면 되지 뭐가 문제야. 짜증나게 구네.”\n\n아마... 보험 수령과 관련해서 무언가 갈등이 생긴 것 같다.\n\n어떻게 할까?
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].desc
   limit: do 1000 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At a counter tucked into an alley, two Fixers of markedly different heights are arguing with a clerk.\n\n"It was a clean cut, you know. We retrieved the head after the whole situation was taken care of."\n\n"My dear fellow, do you truly think we'd pay for such expensive stasis-preservation packaging just to commit insurance fraud?"\n\n"According to the policy, you'll need to go back and recover the torso too before we can help—"\n\n"Oh, c'mon. You can't be serious."\n\nThe shorter Fixer keeps her voice low, but her words cut sharply into the insurance clerk.\n\n"I'm only an employee here. I have to follow the terms of your insurance policy."\n\n"Then follow them. What's the problem? You're really getting on my nerves."\n\n... It seems there's a dispute over an insurance claim.\n\nHow should we proceed?
   PL: Przed okienkiem w zaułku dwoje Fikserów o wyraźnie różnym wzroście składa reklamację u pracownicy recepcji.\n\n“Jasne, że cięcie było czyste. Przynieśliśmy, co zostało, kiedy wszystko się już skończyło.”\n\n“Czy wy użylibyście drogiego opakowania konserwującego tylko po to, żeby wyłudzić odszkodowanie?”\n\n“Zgodnie z warunkami ogólnymi muszą państwo jeszcze teraz wrócić i przynieść tułów…”\n\n“Ej. Co to za brednie?”\n\nNiska Fikserka cichym, spokojnym głosem bezlitośnie przypiera pracownicę ubezpieczalni do muru.\n\n“Ja tu jestem tylko pracownicą, muszę postępować zgodnie z umową.”\n\n“To postępuj zgodnie z umową, w czym problem? Ależ ty irytujesz.”\n\nChyba… poszło o wypłatę odszkodowania.\n\nCo robimy?
498. [Wydarzenie [971125] — opcja 1 — opcja wyboru] 보험사 직원의 편을 들어준다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#0].message
   limit: do 120 znaków
   EN: Side with the insurance clerk.
   PL: Stanąć po stronie pracownicy ubezpieczalni.
499. [Wydarzenie [971125] — opcja 1 — podpowiedź efektu] 선택 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#0].messageDesc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Wydarzenie [971125] — opcja 1 — wariant 1 — rezultat wyboru] “입증할 방법이 없다면 계약서대로 하는 수 밖에는...”\n\n“도시에서는 이런 일이 워낙 비일비재 하니까요.”\n\n“지금 우리를 사기꾼 취급하는 거야? 열받네.”\n\n왜소한 해결사가 창을 우리쪽으로 돌리려는 찰나...\n\n“고객님? 자꾸 이러시면 무력으로 퇴거를 요청드릴 수 밖에 없습니다.”\n\n상급자로 보이는 직원이 날카로운 지팡이를 들고 나왔다.\n\n“그만 돌아가지. ...적당한 의체를 알아봐야겠군.”\n\n“빌어먹을 보험사. 매번 이따위지.”\n\n“다음부턴 계약서를 꼼꼼히 읽어보시죠.”\n\n두 해결사는 들고 온 현상보존상자를 챙겨 자리를 떠났다.\n\n“덕분에 귀찮은 일은 면했네요. 그런데 혹시... 보험 있으신가요? 마침 이런 분쟁 상황에서 유용한 보험이 하나 있는데 잠깐 들어보고 가시죠. 상담만 받아도 사은품을 드린답니다. 자, 우선 이 상품은...”\n\n우리는 보험사 직원에게 한참을 붙잡혀 있다가 겨우 빠져나왔다.\n\n우리의 손에는 몇 시간의 손해를 대가로 받은 작은 사은품 하나가 쥐어져있었다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#0].result[#0]
   limit: do 1430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "If there's no way to prove it, you have to go by the terms of the contract..."\n\n"These kinds of things happen all the time in the City, you know."\n\n"Are you calling us scammers? You're really pissing me off."\n\nJust as the smaller Fixer starts to turn her spear toward us...\n\n"With all due respect, Miss, persist with this conduct, and we'll have no choice but to remove you by force."\n\nAn employee who looks like a supervisor steps forward, holding a sharp-tipped cane.\n\n"Let us return. ... We'll have to find a suitable prosthetic body instead."\n\n"Damn insurance companies. Always the same crap."\n\n"Next time, do read your policy carefully."\n\nThe two Fixers take their stasis-preservation case and leave.\n\n"That was minutes away from becoming really nasty. Say, do you have insurance yourselves? We have a policy that's perfect for disputes like this. Why not hear me out? You'll even get a free gift just for the consultation! Now, the first thing about this plan is..."\n\nIt takes us more time than we were willing to spare to escape the clerk's sales pitch.\n\nAll we have to show for the time we've lost is a small promotional gift.
   PL: “Jeśli nie da się tego udowodnić, trzeba postępować zgodnie z umową…”\n\n“W Mieście to przecież codzienność.”\n\n“Masz nas za oszustów? No, wkurzające.”\n\nGdy drobna Fikserka już miała obrócić włócznię w naszą stronę…\n\n“Szanowna klientko? Jeśli tak dalej pójdzie, będziemy zmuszeni wyprosić panią siłą.”\n\nPracownik wyglądający na przełożonego wyszedł z ostrą laską w ręku.\n\n“Wracajmy. …Trzeba będzie poszukać odpowiedniej protezy ciała.”\n\n“Przeklęta ubezpieczalnia. Zawsze to samo.”\n\n“Następnym razem proszę dokładnie czytać umowę.”\n\nDwoje Fikserów zabrało przyniesioną skrzynkę konserwującą i odeszło.\n\n“Dzięki wam ominęły mnie kłopoty. A tak przy okazji… czy mają państwo ubezpieczenie? Akurat mamy polisę bardzo przydatną w takich sporach, proszę chwilę posłuchać. Za samą konsultację jest prezent. A więc, ten produkt…”\n\nPracownica długo nas nie wypuszczała, aż w końcu jakoś się wyrwaliśmy.\n\nW rękach ściskaliśmy mały upominek, za który zapłaciliśmy kilkoma godzinami straconego czasu.
501. [Wydarzenie [971125] — opcja 2 — opcja wyboru] 해결사의 편을 들어준다
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#1].message
   limit: do 120 znaków
   EN: Side with the Fixers.
   PL: Stanąć po stronie Fikserów
502. [Wydarzenie [971125] — opcja 2 — podpowiedź efektu] 선택 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Pierce E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Przebicie)
503. [Wydarzenie [971125] — opcja 2 — wariant 1 — rezultat wyboru] “음... 여기 특약사항이 하나 있는데...”\n\n“특약...? 어디?”\n\n해결사들이 들고있던 보험 서류를 자세히 살펴보니,\n\n최초 1회에 한해, 사유불문 보험처리를 해주는 특약사항이 아주 작은 반투명 글씨로 붙어있다.\n\n“...내가 이런 거에 동의를 했던가?”\n\n“뭐든 서명하기 전에 꼼꼼히 살펴보라고 하지 않았나.”\n\n“...뭐 여튼, 오히려 잘됐네. 이러면 보장 되는 거 맞지?”\n\n“...이건 조항이 불리해서 하루 만에 갱신됐던 1세대 보험인데... 젠장. 기다리세요. 약관대로 처리해드리죠.”\n\n보험사 직원은 낭패라는 듯 서류를 구기곤 투덜대며 안으로 들어갔다.\n\n“고마워. 눈썰미가 좋네.”\n\n“지금 줄 수 있는게 딱히 없어서... 이거라도 줄게.”\n\n“비록 망가지긴 했지만, 비싼 소재니 괜찮은 공방에 팔기만 해도 꽤 짭짤할 걸세.”\n\n잠시 뒤, 보험사 직원의 안내에 따라 두 해결사는 현상보존상자를 챙겨 안으로 들어갔다.
   źródło: ActionEvents-walpu10.json :: dataList[id=971125].options[#1].result[#0]
   limit: do 1300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm... There's a special clause here..."\n\n"A special clause...? Where?"\n\nWe take a closer look at the insurance papers the Fixers are holding.\n\nIn tiny, almost transparent print, a rider states that the first claim is covered regardless of the cause.\n\n"... I don't remember agreeing to that..."\n\n"I did tell you to read things carefully before signing."\n\n"... Whatever. This works out for us. Anyway, so it's covered, right?"\n\n"... Dammit, that's the first-generation policy, isn't it? We revised it the day after release because the terms were so unfavorable... Fine, wait here. We'll process your claim as written."\n\nThe insurance clerk crumples the paperwork in frustration and retreats inside, grumbling.\n\n"Thanks. Sharp eyes you've got."\n\n"We don't really have anything else to give you right now... Here, take this."\n\n"It's damaged, but the material is expensive. A good Workshop should pay a decent sum for it."\n\nA little later, the two Fixers pick up their stasis-preservation case and head inside at the clerk's direction.
   PL: “Hm… Jest tu jedna klauzula dodatkowa…”\n\n“Klauzula dodatkowa…? Gdzie?”\n\nGdy dokładnie przejrzeliśmy dokumenty ubezpieczeniowe, które trzymali Fikserzy,\n\nokazało się, że malutkim, półprzezroczystym drukiem dodano klauzulę: pierwsza szkoda zostanie pokryta bez względu na przyczynę.\n\n“…Zgodziłam się na coś takiego?”\n\n“Czy nie mówiłem, żebyś czytała dokładnie wszystko, co podpisujesz?”\n\n“…No, w każdym razie tym lepiej. To chyba znaczy, że jesteśmy objęci ochroną, co?”\n\n“…To polisa pierwszej generacji, którą zmieniono już po jednym dniu, bo warunki były niekorzystne… Cholera. Proszę zaczekać. Rozpatrzymy to zgodnie z warunkami.”\n\nPracownica ubezpieczalni z miną pokonanej zmięła papiery i burcząc pod nosem, poszła do środka.\n\n“Dzięki. Masz bystre oko.”\n\n“Nie mamy teraz nic szczególnego do dania… Weźcie chociaż to.”\n\n“Wprawdzie jest uszkodzone, ale materiał jest drogi. Sprzedacie to w porządnym Warsztacie, to sporo zarobicie.”\n\nChwilę później, zgodnie ze wskazówkami pracownicy ubezpieczalni, dwoje Fikserów zabrało skrzynkę konserwującą i weszło do środka.

## Wydarzenie interaktywne [836602]: 836602 (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

504. [Wydarzenie [836602] — opis] 재생로의 기본적인 기능 이외에도 비활성화된 안전팀의 시스템 중 하나를 활성화할 수 있을 것 같다.\n\n어떤 시스템을 활성화할까?
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looks like we can restore one of the deactivated systems of the Safety Team, apart from the basic functionalities of the Regenerator.\n\nWhich one should we reactivate?
   PL: Oprócz podstawowych funkcji regeneratora chyba da się włączyć jeden z wyłączonych systemów Zespołu Bezpieczeństwa.\n\nKtóry system włączyć?
505. [Wydarzenie [836602] — opcja 1 — opcja wyboru] 재생로 Mk2
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#0].message
   limit: do 120 znaków
   EN: Regenerator Mk2
   PL: Regenerator Mk2
506. [Wydarzenie [836602] — opcja 1 — podpowiedź efektu] 선택 시 모든 아군 체력 회복.
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to heal HP for all allies.
   PL: Po wyborze wszyscy sojusznicy odzyskują HP.
507. [Wydarzenie [836602] — opcja 1 — wariant 1 — rezultat wyboru] 재생로 Mk2가 활성화되었다.\n\n수감자들의 신체가 빠르게 수복되는 것이 느껴진다.\n\n피로나 부상 또한 얼마 지나지 않아 말끔히 사라졌다.
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#0].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Regenerator Mk2 reactivated.\n\nI can feel the Sinners' bodies rapidly regenerating.\n\nIt didn't just regenerate our wounds; it healed their fatigue or minor injuries as well.
   PL: Regenerator Mk2 został włączony.\n\nCzuję, jak ciała Grzeszników szybko się regenerują.\n\nZmęczenie i rany wkrótce znikają bez śladu.
508. [Wydarzenie [836602] — opcja 2 — opcja wyboru] 정신 오염 중화 가스
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#1].message
   limit: do 120 znaków
   EN: Mental Corruption Neutralizing Gas
   PL: Gaz neutralizujący skażenie umysłu
509. [Wydarzenie [836602] — opcja 2 — podpowiedź efektu] 선택 시 모든 아군 정신력 회복.
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to heal SP for all allies.
   PL: Po wyborze wszyscy sojusznicy odzyskują Poczytalność.
510. [Wydarzenie [836602] — opcja 2 — wariant 1 — rezultat wyboru] 정신 오염 중화 가스가 활성화되었다.\n\n수감자들은 머리가 맑아진 것처럼 한결 편안한 표정을 짓는다.\n\n다음 전투에 문제가 없을 만큼 컨디션이 확실히 나아졌다.
   źródło: ActionEvents-walpu4.json :: dataList[id=836602].options[#1].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Mental Corruption Neutralizing Gas has been activated.\n\nThe Sinners all look noticeably more comfortable, as though their heads have been cleared.\n\nWe're now all ready to fight our next battle.
   PL: Gaz neutralizujący skażenie umysłu został włączony.\n\nGrzesznicy wyglądają na znacznie spokojniejszych, jakby rozjaśniło im się w głowach.\n\nSą w wyraźnie lepszej formie, na tyle, że kolejna walka nie będzie problemem.

## Wydarzenie interaktywne [971032]: Education & Machine Console (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

511. [Wydarzenie [971032] — nazwa] 교육 및 기계장치
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].name
   limit: do 40 znaków
   EN: Education & Machine Console
   PL: Szkolenie i maszyneria
512. [Wydarzenie [971032] — opis] 복도를 지나던 중, 스파크가 튀는 격리실을 발견했다.\n\n발전기가 고장 나 문이 닫히지 않지만, 안에 있는 환상체가 탈출한 것으로 보이진 않는다.\n\n방 안을 살피면 안쪽이 어두워 정확히 보이지 않는다.\n\n그저 천장의 거미줄과 이상하리만치 검은 바닥이 기이할 뿐.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We came across a containment unit as we were making our way across the hallway. Its door is letting off sparks of lightning.\n\nLooks like the generator's shorted; the door refuses to close. But it doesn't seem like whatever Abnormality in there's escaped.\n\nTry as we might to take a better look inside, the sheer darkness of the containment unit makes it hard to tell what's going on in there.\n\nThe webs haning from the ceiling and the suspiciously pitch-black floor were quite bizarre to behold, however.
   PL: Idąc korytarzem, natrafiliśmy na izolatkę, z której sypią się iskry.\n\nGenerator jest zepsuty i drzwi się nie domykają, ale Anomalia w środku chyba nie uciekła.\n\nWnętrze jest tak ciemne, że niczego nie da się dokładnie dojrzeć.\n\nDziwne są tylko pajęczyny pod sufitem i podejrzanie czarna podłoga.
513. [Wydarzenie [971032] — opcja 1 — opcja wyboru] 거미줄을 응시한다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#0].message
   limit: do 120 znaków
   EN: Stare at the webs.
   PL: Wpatrzyć się w pajęczyny.
514. [Wydarzenie [971032] — opcja 1 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#0].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Bleed E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Krwawienie)
515. [Wydarzenie [971032] — opcja 1 — wariant 1 — rezultat wyboru] 거미줄을 응시하니 사이사이 거미들이 보인다.\n\n거미줄만이 아니다.\n\n바닥을 가득 채운 어둠이 붉은 눈을 빛내며 바글거리는 것이 보인다.\n\n작은 거미들은 발전기를 확인하더니 거미줄을 감았다.\n\n그 중 몇마리가 달라붙듯 수감자들을 타고 기어오른다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#0].result[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looking through the webs reveals... small spiders crawling within.\n\nAnd that they were no mere spiderweb.\n\nThe darkness that devoured the floor lights up, red eyes glowing and teeming.\n\nThe little spiders notice the generator, and begin weaving their webs.\n\nSome of them stick to the Sinners, slowly crawling up their bodies.
   PL: Gdy wpatruję się w pajęczyny, dostrzegam między nimi pająki.\n\nI nie tylko w pajęczynach.\n\nCiemność zalegająca całą podłogę roi się i błyska czerwonymi oczami.\n\nMałe pajączki obejrzały generator i oplotły go pajęczyną.\n\nKilka z nich przywiera do Grzeszników i wspina się po nich.
516. [Wydarzenie [971032] — opcja 2 — opcja wyboru] 발전기를 확인한다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#1].message
   limit: do 120 znaków
   EN: Check the generator.
   PL: Sprawdzić generator.
517. [Wydarzenie [971032] — opcja 2 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)
518. [Wydarzenie [971032] — opcja 2 — wariant 1 — rezultat wyboru] 스파크가 튀는 발전기를 살피던 중, 고장난 부품을 어렵지 않게 발견했다.\n\n부품을 조심스럽게 빼내었다.\n\n그러자 모든 연결이 끊긴 듯, 스파크가 멎고 격리실 문이 순식간에 닫혔다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#1].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thankfully, it doesn't take much time before a malfunctioning part is identified.\n\nWe carefully removed the malfunctioning part...\n\n... and all of a sudden, the generator stops fizzling, and the door of the containment unit slams shut.
   PL: Oglądając iskrzący generator, bez większego trudu znaleźliśmy uszkodzoną część.\n\nOstrożnie ją wyjęliśmy.\n\nWszystkie połączenia jakby się urwały: iskrzenie ustało, a drzwi izolatki w mgnieniu oka się zatrzasnęły.
519. [Wydarzenie [971032] — opcja 3 — opcja wyboru] 거미줄을 응시하며, 발전기를 확인한다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#2].message
   limit: do 120 znaków
   EN: Check the generator, but don't take your eyes off the webs.
   PL: Sprawdzić generator, nie spuszczając oka z pajęczyn.
520. [Wydarzenie [971032] — opcja 3 — podpowiedź efektu] 질투 · 색욕 유리 판정 진행 시, 출혈 E.G.O GIFT · 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#2].messageDesc
   limit: do 120 znaków
   EN: Envy & Lust Advantage check. Pass to gain a Bleed & Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Żądza): otrzymujesz E.G.O Gift (Krwawienie) i E.G.O Gift (Ładunek)

## Wydarzenie interaktywne [971033]: Safety Team (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

521. [Wydarzenie [971033] — nazwa] 안전팀
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].name
   limit: do 40 znaków
   EN: Safety Team
   PL: Zespół Bezpieczeństwa
522. [Wydarzenie [971033] — opis] 에메랄드 빛으로 가득 채워진 방 안.\n\n누군가 흘렸는지 모를 엔케팔린이 책상 위에서 뚝뚝 떨어지고 있다.\n\n'관리자 님, 여기 엔케팔린이 있습니다.'\n\n'음, 담아가면 도움이 될 가능성이 현저히 높다.'\n\n'초.저.유.가.'\n\n'초록색 액체보다 저쪽 유리 안에 있는 가스가 마음에 드신다네요…'
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every corner of this room is filled with an emerald light.\n\nSomebody spilled a bunch of Enkephalin on the table, enough to start slowly dripping to the floor.\n\n'Executive Manager, we've found some Enkephalin here.'\n\n'Mm. It will likely be helpful to our endeavors should we collect them'\n\n'T.T.G.G.C.C?'\n\n'"Take that glass gas canister, capiche?" ... she says...'
   PL: Pomieszczenie zalane szmaragdowym światłem.\n\nZ biurka kapie Enkefalina, nie wiadomo przez kogo rozlana.\n\n“Kierowniku, tu jest Enkefalina.”\n\n“Hm, jeśli ją zabierzemy, to najpewniej się przyda.”\n\n“G.Z.T.S.”\n\n“Gaz z tamtego szkła… Podobno podoba jej się bardziej niż ta zielona ciecz…”
523. [Wydarzenie [971033] — opcja 1 — opcja wyboru] 흘러내린 엔케팔린을 챙긴다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#0].message
   limit: do 120 znaków
   EN: Scoop up some Enkephalin.
   PL: Zebrać rozlaną Enkefalinę.
524. [Wydarzenie [971033] — opcja 1 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#0].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Wydarzenie [971033] — opcja 1 — wariant 1 — rezultat wyboru] '정체를 알 수 없는 가스는 위험하다! 엔케팔린만 담아서 나가는 것이 낫겠군.'\n\n'흥, 아무것도 모르는 소리.'\n\n'저 불길함에서 오는 예술적인 일그러짐이 보이지 않나?'\n\n'야, 그딴 건 너밖에 모르거든…?'\n\n'그런데 음, 흘러내린 거면 오염되거나 그럴 수도 있지 않나?'\n\n'엔케팔린은 그렇게 쉽게 오염되는 종류의 물질이 아닙니다.'\n\n수감자들은 이내 파벌이 나뉘듯 두 갈래로 갈라져 논쟁을 벌이기 시작했다.\n\n얼마의 시간이 지나지 않아, 수감자들은 품에 엔케팔린이 든 상자를 안고 길을 재촉했다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#0].result[#0]
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'It is a terrible strategy to mess with gas you don't know the effects of! I say that we leave the gas and take only the Enkephalin.'\n\n'Hmph, you don't know what you're blathering about.'\n\n'Do you not see the twisted beauty emanating from the ominous gas container?'\n\n'Nah, lass. I don't. It's just you.'\n\n'So, um. Wouldn't that Enkephalin also be contaminated or something?'\n\n'Enkephalin is not a material that is so easily tainted.'\n\nThe Sinners soon split into two parties and begin arguing with one another.\n\nFew minutes later, we found ourselves quickly making our way through the hallway with a box of Enkephalin in our hands.
   PL: “Gaz nieznanego pochodzenia jest niebezpieczny! Lepiej zabrać samą Enkefalinę i wyjść.”\n\n“Hmf, gadanie kogoś, kto nie ma o niczym pojęcia.”\n\n“Nie widzicie artystycznego wykrzywienia, które bije z tej złowróżbności?”\n\n“Ej, takie rzeczy to widzisz tylko ty…?”\n\n“Ale, no… skoro się rozlała, to nie mogła się jakoś zanieczyścić?”\n\n“Enkefalina nie jest substancją, którą tak łatwo zanieczyścić.”\n\nGrzesznicy szybko podzielili się na dwa obozy i zaczęli się kłócić.\n\nNiedługo potem ruszyliśmy dalej, a Grzesznicy nieśli w objęciach skrzynkę z Enkefaliną.
526. [Wydarzenie [971033] — opcja 2 — opcja wyboru] 가스를 챙긴다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#1].message
   limit: do 120 znaków
   EN: Take the gas canister.
   PL: Zabrać gaz.
527. [Wydarzenie [971033] — opcja 2 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#1].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Wydarzenie [971033] — opcja 2 — wariant 1 — rezultat wyboru] '정체를 알 수 없는 가스는 위험하다! 엔케팔린만 담아서 나가는 것이 낫겠군.'\n\n'흥, 아무것도 모르는 소리.'\n\n'저 불길함에서 오는 예술적인 일그러짐이 보이지 않나?'\n\n'희뿌옇게 부유하는 것이 마음에 드오.'\n\n'오! 그런데 가스는 어떻게 들고 갈 생각인가!?'\n\n'여기 가스를 추출해서 통에 담는 버튼이 있는걸요~'\n\n수감자들은 이내 파벌이 나뉘듯 두 갈래로 갈라져 논쟁을 벌이기 시작했다.\n\n얼마의 시간이 지나지 않아, 수감자들은 품에 가스를 담은 통을 안고 길을 재촉했다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#1].result[#0]
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'It is a terrible strategy to mess with gas you don't know the effects of! I say that we leave the gas and take only the Enkephalin.'\n\n'Hmph, you don't know what you're blathering about.'\n\n'Do you not see the twisted beauty emanating from the ominous gas container?'\n\n'I am rather partial to the hazy levitation of the effluvium.'\n\n'Ooho, forsooth! Yet... how shalt thou carry the intangible gas!?'\n\n'Look, here's a button to extract the gas into a portable gas canister~'\n\nThe Sinners soon split into two parties and begin arguing with one another.\n\nFew minutes later, we found ourselves quickly making our way through the hallway with a gas canister in our hands.
   PL: “Gaz nieznanego pochodzenia jest niebezpieczny! Lepiej zabrać samą Enkefalinę i wyjść.”\n\n“Hmf, gadanie kogoś, kto nie ma o niczym pojęcia.”\n\n“Nie widzicie artystycznego wykrzywienia, które bije z tej złowróżbności?”\n\n“Podoba mi się, jak mleczną mgłą się unosi.”\n\n“Och! Lecz jakoż zamierzacie ów gaz unieść?!”\n\n“Tu jest przycisk, który wypompowuje gaz do butli~”\n\nGrzesznicy szybko podzielili się na dwa obozy i zaczęli się kłócić.\n\nNiedługo potem ruszyliśmy dalej, a Grzesznicy nieśli w objęciach butlę z gazem.
529. [Wydarzenie [971033] — opcja 3 — opcja wyboru] 둘 다 챙긴다
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#2].message
   limit: do 120 znaków
   EN: Take both
   PL: Zabrać jedno i drugie
530. [Wydarzenie [971033] — opcja 3 — podpowiedź efektu] 색욕 · 나태 유리 판정 진행 시, 결과에 따라 침잠 E.G.O GIFT 2종 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#2].messageDesc
   limit: do 130 znaków
   EN: Lust & Sloth Advantage check. Pass to gain 2 Sinking E.G.O Gifts (failing begins a combat Encounter)
   PL: Test z ułatwieniem (Żądza · Lenistwo): zależnie od wyniku 2 różne E.G.O Gift (Zatonięcie) (porażka: walka)

## Wydarzenie interaktywne [971034]: One Sin SP Healing E.G.O Gift Giveaway (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

531. [Wydarzenie [971034] — nazwa] 단악수선 정신력 회복용 E.G.O 기프트 보급
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].name
   limit: do 60 znaków
   EN: One Sin SP Healing E.G.O Gift Giveaway
   PL: E.G.O Gift na Poczytalność od Jednego Zła
532. [Wydarzenie [971034] — opis] 닫혀있는 문틈과 유리를 통해 빛이 새어 나온다.\n\n유리 너머 기괴한 해골이 보인다.\n\n해골은 십자가에 가시나무로 묶인 채 둥근 빛을 띠며 부유하고 있다.\n\n공허한 두개골 속의 눈구멍이 우리를 직시한다.\n\n'이 환상체의 이름은 '단 한번의 악과 수백 가지의 선행'입니다.'\n\n'물론 L사에 존재했던 개체와 동일하진 않겠지만요.'\n\n'캄캄한 두 구멍이 마치 우리를 꿰뚫어보는 듯 한없이 깊구료'
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A strand of light peeks through the glass and the ajar door.\n\nBeyond the glass is a bizarre skull...\n\nA floating skull bound by thorns to a cross, surrounded by a circular light.\n\nThe empty eye sockets of the skull gaze straight into us.\n\n'This Abnormality's denomination is 'One Sin and Hundreds of Good Deeds.'\n\n'Of course, it is not the same entity that once resided inside the L Corp.'\n\n'Fathomless depths lie within the hollows of its eyes; piercing us.'
   PL: Przez szparę w zamkniętych drzwiach i przez szybę sączy się światło.\n\nZa szybą widać dziwaczną czaszkę.\n\nPrzywiązana cierniami do krzyża, unosi się w powietrzu w okrągłej poświacie.\n\nOczodoły w pustej czaszce patrzą wprost na nas.\n\n“Ta Anomalia nazywa się ‘Jedno Zło i Setki Dobrych Uczynków’.”\n\n“Oczywiście to zapewne nie ten sam egzemplarz, który przebywał w L Corp.”\n\n“Te dwie czarne jamy bezdenne są, zaiste, jakby nas na wskroś przenikały.”
533. [Wydarzenie [971034] — opcja 1 — opcja wyboru] 단 한번의 악과 수백 가지의 선행에게 기도를 올린다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].options[#0].message
   limit: do 120 znaków
   EN: Pray before One Sin and Hundreds of Good Deeds.
   PL: Pomodlić się do Jednego Zła i Setek Dobrych Uczynków.
534. [Wydarzenie [971034] — opcja 1 — podpowiedź efektu] 나태 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sloth & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)
535. [Wydarzenie [971034] — opcja 2 — opcja wyboru] 단 한번의 악과 수백 가지의 선행에게 말을 건다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].options[#1].message
   limit: do 120 znaków
   EN: Talk to One Sin and Hundreds of Good Deeds.
   PL: Przemówić do Jednego Zła i Setek Dobrych Uczynków.
536. [Wydarzenie [971034] — opcja 2 — podpowiedź efektu] 나태 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].options[#1].messageDesc
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971035]: Heal HP, SP, or gain Cost (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

537. [Wydarzenie [971035] — nazwa] 체력 회복, 정신력 회복 혹은 코스트 지급
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].name
   limit: do 40 znaków
   EN: Heal HP, SP, or gain Cost
   PL: HP, Poczytalność lub przydział Cost
538. [Wydarzenie [971035] — opis] 싸늘해진 복도에서 고개를 들면, 하얀 나비들이 가득하다.\n\n날개가 달렸음에도 나비는 어디로도 날아가지 못한 채, 복도를 떠돌고 있다.\n\n유난히 오래 머무는 곳으로 걸음이 닿으면, 투명한 유리 너머 커다란 관이 보인다.\n\n그것은 한 명이 눕기엔 과해보이지만, 또 여럿이 눕기에는 턱없이 작았다.\n\n'관 하나가 쓸쓸히 놓여있소'\n\n'으으, 관이라니… 찝찝한 기분이 들어요. 만지면 안되겠죠?'\n\n'만지지 않는 편이 안전하겠지만… 안에 도움이 될만한 게 있을 수도 있겠죠.'
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We look up to see white butterflies above us.\n\nThough given wings, the butterflies wander the hallway, fluttering to nowhere.\n\nWe make our way to where it seems to rest a while, and we see a large coffin past the transparent glass window.\n\nIt was too grand for a one, yet too small for many.\n\n'A lonesome coffin lies.'\n\n'Eugh, a coffin...? I have a bad feeling about this. We probably shouldn't touch it, right?'\n\n'That'd be the safer choice, yeah... but what if there's something in there that could help us?
   PL: Gdy w wychłodzonym korytarzu unoszę głowę, widzę mnóstwo białych motyli.\n\nChoć mają skrzydła, nie potrafią nigdzie odlecieć i tylko krążą po korytarzu.\n\nGdy dochodzimy tam, gdzie zatrzymują się wyjątkowo długo, za przezroczystą szybą widać wielką trumnę.\n\nDla jednej osoby wydawała się zbyt okazała, a dla wielu stanowczo za mała.\n\n“Samotna trumna tu spoczywa.”\n\n“Uch, trumna… Mam złe przeczucia. Lepiej jej nie dotykać, prawda?”\n\n“Bezpieczniej byłoby nie dotykać… ale może w środku jest coś, co nam się przyda.”
539. [Wydarzenie [971035] — opcja 1 — opcja wyboru] 관을 열지 않고 지나가자고 말한다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].options[#0].message
   limit: do 120 znaków
   EN: Let's not mess with the coffin and leave.
   PL: Zaproponować, by ominąć trumnę, nie otwierając jej.
540. [Wydarzenie [971035] — opcja 1 — wariant 1 — rezultat wyboru] 문 너머에 있는 관을 향해 그저 엄숙히, 애도를 표하고 지나갔다.\n\n시리도록 차가운 바람을 타고 어디서 왔는지 모를 나비들이 춤을 추듯 다가온다.\n\n그것이 비통한 몸부림인지, 애도를 위한 날갯짓인지는 알 수 없다.\n\n그저 담담하게 무언가 왔던 곳으로 온전히 돌아갔음을 나비를 보며 떠올린다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].options[#0].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We solemnly paid our respects to the coffin past the door, then left.\n\nButterflies without a home dance, fluttering toward us on a shearing, cold wind.\n\nAre they writhing out of sorrow, or are they wingbeats of lamentation? We cannot know.\n\nA remembrance rises as I quietly observe the butterflies. That something has merely and fully returned to whence it came.
   PL: Po prostu oddaliśmy uroczyście cześć trumnie za drzwiami i poszliśmy dalej.\n\nNa przenikliwie lodowatym wietrze nadlatują w tanecznym locie motyle, nie wiadomo skąd.\n\nNie wiadomo, czy to rozpaczliwa szamotanina, czy żałobny trzepot skrzydeł.\n\nPatrząc na motyle, myślę tylko spokojnie, że coś w całości powróciło tam, skąd przyszło.
541. [Wydarzenie [971035] — opcja 2 — opcja wyboru] 관을 열어보자고 말한다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].options[#1].message
   limit: do 120 znaków
   EN: Let's see what's inside the coffin.
   PL: Zaproponować, by otworzyć trumnę.
542. [Wydarzenie [971035] — opcja 2 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].options[#1].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Wydarzenie [971035] — opcja 2 — wariant 1 — rezultat wyboru] 관 안에는 차갑게 죽은 나비 하나가 침묵 속에 가만히, 그저 가만히 머무른다.\n\n끝에 무언가 있을 것이라는 듯 부질없는 날개짓을 반복하던 새하얀 나비들은 어느새 자취를 감췄다.\n\n죽음의 끝에는 무엇이 있을까. 사실은 아무것도.
   źródło: ActionEvents-walpu4.json :: dataList[id=971035].options[#1].result[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cold cadaver of a butterfly rests silently inside the coffin.\n\nThe white butterflies, who so desperately fluttered their tiny wings in the faith that there must be something there at the end, are no more; gone, unnoticed by all.\n\nWhat lies past the periphery of death, one asks. Truth be told, there is nothing, nothing at all.
   PL: W trumnie, pośród ciszy, spoczywa nieruchomo, po prostu nieruchomo, jeden zimny, martwy motyl.\n\nŚnieżnobiałe motyle, które bez końca bezsensownie trzepotały skrzydłami, jakby na końcu coś miało na nie czekać, gdzieś przepadły.\n\nCo jest na końcu śmierci? Prawdę mówiąc, nic.

## Wydarzenie interaktywne [971036]: Miracle in District 20 Hard Event 1 (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

544. [Wydarzenie [971036] — nazwa] 20번구의 기적 하드 이벤트 1
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].name
   limit: do 50 znaków
   EN: Miracle in District 20 Hard Event 1
   PL: Cud w Dystrykcie 20: wydarzenie Hard 1
545. [Wydarzenie [971036] — opis] 붉고 푸른 조명이 가득한 공장.\n\n무언가를 찍어대는 소리와, 달그락거리는 공구 소리가 들리는 곳에는...\n\n조그마한 노움들이 바쁘게 움직이고 있다.\n\n'빨리 움직이라움!!'\n\n'레일에 올려라움!!'\n\n'포장해야 한다움!!'
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The factory is brightly lit with red and green light fixtures.\n\nAmidst the chaotic din of machines and clanking tools...\n\n... are tiny gnomes, scurrying about busily between the assembly lines.\n\n'Let's g-ome! Hurry up-ome!!'\n\n'Put 'em on the conveyor belt-ome!!'\n\n'Let's get packin'-ome!!'
   PL: Fabryka pełna czerwonych i niebieskich świateł.\n\nTam, skąd dobiega łomot pras i stukot narzędzi…\n\nuwijają się malutkie gnomy.\n\n“Ruszać się-um!!”\n\n“Na taśmę z tym-um!!”\n\n“Trzeba pakować-um!!”
546. [Wydarzenie [971036] — opcja 1 — opcja wyboru] 조금 더 다가간다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].options[#0].message
   limit: do 120 znaków
   EN: Approach.
   PL: Podejść bliżej.
547. [Wydarzenie [971036] — opcja 1 — podpowiedź efektu] 나태 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Gluttony Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (uniwersalny)
548. [Wydarzenie [971036] — opcja 1 — wariant 1 — rezultat wyboru] 그곳에는 신기한 선물들이 잔뜩 있다.\n\n찾아보면, 도움이 될 만한 것을 찾을 수 있을지도 모른다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].options[#0].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All kinds of fascinating gifts are piled up here.\n\nMaybe we can rummage through it to find something that might be of help to us.
   PL: Leży tu mnóstwo zadziwiających prezentów.\n\nJeśli poszukamy, może znajdzie się coś przydatnego.
549. [Wydarzenie [971036] — opcja 2 — opcja wyboru] 지나간다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].options[#1].message
   limit: do 120 znaków
   EN: Walk past it.
   PL: Przejść obok.

## Wydarzenie interaktywne [971037]: Miracle in District 20 Hard Event 2 (ActionEvents-walpu4)
- plik gry: `ActionEvents-walpu4.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

550. [Wydarzenie [971037] — nazwa] 20번구의 기적 하드 이벤트 2
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].name
   limit: do 50 znaków
   EN: Miracle in District 20 Hard Event 2
   PL: Cud w Dystrykcie 20: wydarzenie Hard 2
551. [Wydarzenie [971037] — opis] 방 한가운데에 낡고 삐걱거리는 침대가 우두커니 놓여있다.\n\n그 주위엔 랜턴과 촛대가 빼곡히 늘어져 있다.\n\n어떤 것은 싸늘하게 식어, 검게 그을린 재만을 남겼지만...\n\n또 어떤 것은 여전히 심지를 태워 가며 따스히 빛나고 있다.\n\n그러나, 축 늘어진 이불 옆, 발치 아래에 자리한 스산한 어둠은 걷힐 기미가 없다.\n\n바닥에서 미묘한 떨림이 느껴진다.\n\n축축한 시선과 무언가를 질질 끄는 소리가 들린다.\n\n저 침대 밑에는 무엇이 있을까.
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An old, creaky bed sits solemnly in the middle of the room.\n\nIt is surrounded by numerous lanterns and candlesticks.\n\nSome are burnt out, their remains ashen and cold, leaving only dark singes as testament of their old flames...\n\nBut the others were still lit, their warm flames diligently traveling down the wicks.\n\nYet, the chillingly dark shadows lurking at the bed's legs, next to the sheets half-sliding off the bed, are shrouded still.\n\nAn odd tremor vibrates the floor.\n\nAnd soon, I hear a sound of something dragging across the floor accompanied by a sensation of a cold, clammy gaze peering intently in my direction...\n\nWhat could possibly lie beneath that bed?
   PL: Na środku pokoju samotnie stoi stare, skrzypiące łóżko.\n\nDookoła gęsto ustawiono latarnie i świeczniki.\n\nNiektóre wystygły, zostawiając po sobie tylko czarny, osmalony popiół…\n\ninne wciąż ciepło świecą, trawiąc knot.\n\nAle złowroga ciemność, która zalega przy nogach łóżka, obok zwisającej kołdry, ani myśli się rozproszyć.\n\nPodłoga lekko drży.\n\nCzuję wilgotne spojrzenie i słyszę, jak coś się wlecze.\n\nCo może być pod tym łóżkiem?
552. [Wydarzenie [971037] — opcja 1 — opcja wyboru] 침대에 다가간다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].options[#0].message
   limit: do 120 znaków
   EN: Approach the bed.
   PL: Podejść do łóżka.
553. [Wydarzenie [971037] — opcja 1 — podpowiedź efektu] 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth & Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)
554. [Wydarzenie [971037] — opcja 2 — opcja wyboru] 침대에 다가가지 않는다.
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].options[#1].message
   limit: do 120 znaków
   EN: Do not approach the bed.
   PL: Nie podchodzić do łóżka.

## Wydarzenie interaktywne [971038]: 971038 (ActionEvents-walpu5)
- plik gry: `ActionEvents-walpu5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

555. [Wydarzenie [971038] — opis] 푸른 불빛이 가득한 곳, 일렁이는 검은 무언가가 우리에게 손을 내밀었다.\n\n그것의 손에는 불길한 기운이 넘실거리는 탄환이 있다.\n\n'이건 어떤 사람이라도 맞출 수 있는 마법의 탄환이다.'\n\n'하지만... 마지막 탄환을 사용할 때, 탄환은 네가 사랑하는 사람에게 향하고 말지.'\n\n'그럼에도 이 탄환으로 쏘고 싶은 사람이 있다면… 처리해주마.'
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Amidst this blue-aura filled place, a shadowy being approaches us and holds out his hand.\n\nIn the palm of the being is a bullet. It pulsates with a foreboding aura.\n\n'This is a magic bullet that will never miss, no matter what.'\n\n'But... it has one condition. The final bullet will always fly toward the one you love most.'\n\n'If you are still willing to fire this bullet, or have someone you would like to shoot... I can grant you that.'
   PL: W miejscu pełnym błękitnego światła coś czarnego i falującego wyciągnęło do nas rękę.\n\nNa dłoni trzyma kulę, z której bije złowieszcza aura.\n\n“To zaczarowana kula, która trafi każdego.”\n\n“Ale… gdy wystrzelisz ostatnią kulę, poleci ona w tego, kogo kochasz.”\n\n“Jeśli mimo to jest ktoś, kogo chcesz nią zastrzelić… zajmę się tym.”
556. [Wydarzenie [971038] — opcja 1 — opcja wyboru] 믿을 수 없다고 말한다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#0].message
   limit: do 120 znaków
   EN: Express doubt.
   PL: Powiedzieć, że nie da się w to uwierzyć.
557. [Wydarzenie [971038] — opcja 1 — podpowiedź efektu] 오만 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Pride & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)
558. [Wydarzenie [971038] — opcja 2 — opcja wyboru] 직접 쏘고 싶다고 말한다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#1].message
   limit: do 120 znaków
   EN: Express willingness to shoot the bullet myself.
   PL: Powiedzieć, że chcę strzelić sam.
559. [Wydarzenie [971038] — opcja 2 — podpowiedź efektu] 분노 · 오만 유리 판정 진행 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Pride Advantage check to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha). Sukces: otrzymujesz E.G.O Gift (Przebicie)

## Wydarzenie interaktywne [971039]: 971039 (ActionEvents-walpu5)
- plik gry: `ActionEvents-walpu5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

560. [Wydarzenie [971039] — opis] 멀지 않은 곳에서 총성이 들려온다.\n\n가까이 다가가면, 그곳에는 피로 뒤덮인 전투의 흔적이 남아있다.\n\n싸우던 이들은 이미 다른 곳으로 갔는지 잠잠하다.\n\n더 이상 돌아가지 않는 톱니가 피로 뒤덮인 바닥에 여럿 늘어져있다.\n\n그런 가운데 멀쩡한 의자가 하나 보인다.\n\n의자에는 톱니 하나가 계속해서 회전하고 있다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971039].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gunfire echoes from a close distance.\n\nWhen we sought out the sound, we only found ourselves the bloody remains of a battle.\n\nThe combatants must've already left the scene; it is quiet here.\n\nSeveral gears, now inert, litter the bloodied floor.\n\nAmidst them is an intact chair.\n\nThere's a gear on the chair that's still turning.
   PL: Niedaleko rozlegają się strzały.\n\nGdy podchodzimy bliżej, widzimy zbroczone krwią ślady walki.\n\nWalczący chyba przenieśli się już gdzie indziej, bo panuje cisza.\n\nNa zakrwawionej podłodze leży mnóstwo zębatek, które już się nie obracają.\n\nPośród nich stoi jedno nietknięte krzesło.\n\nNa krześle wciąż obraca się zębatka.
561. [Wydarzenie [971039] — opcja 1 — opcja wyboru] 의자에 앉아본다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971039].options[#0].message
   limit: do 120 znaków
   EN: Take a seat.
   PL: Usiąść na krześle.
562. [Wydarzenie [971039] — opcja 1 — podpowiedź efektu] 오만 · 질투 유리 판정 진행 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971039].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Pride & Envy Advantage check to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)
563. [Wydarzenie [971039] — opcja 2 — opcja wyboru] 지나간다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971039].options[#1].message
   (powtórzenie elementu 549 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971040]: 971040 (ActionEvents-walpu5)
- plik gry: `ActionEvents-walpu5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

564. [Wydarzenie [971040] — opis] 한적한 사무실처럼 보이는 곳으로 들어왔다.\n\n안에서는 몇몇 해결사들이 의뢰에 관한 이야기를 하는 것이 보인다.\n\n'그럼 이번 의뢰는 저격소총 두 정만 들고 가는 걸로 하지.'\n\n'예비용으로 돌격소총도 가져가는 게 낫지 않아?'\n\n'그럼 그것까지 챙기는 걸로.'\n\n그들은 대화가 끝나자마자 짐을 가득 챙기고 밖으로 나가버렸다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971040].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We found ourselves in what appeared to be a rather empty office building.\n\nThere were Fixers here, discussing the details of their upcoming contract.\n\n'Got it. We'll bring just two sniper rifles for this contract.'\n\n'I'd say we need an assault rifle just in case.'\n\n'Fine by me.'\n\nAs soon as the discussion was over, the Fixers picked up their packs and left the room.
   PL: Weszliśmy do miejsca, które wygląda na opustoszałe biuro.\n\nKilku Fikserów rozmawia w środku o zleceniu.\n\n“To na to zlecenie bierzemy tylko dwa karabiny snajperskie.”\n\n“Nie lepiej wziąć jeszcze karabin szturmowy na zapas?”\n\n“To bierzemy i jego.”\n\nGdy tylko skończyli rozmowę, zgarnęli cały ekwipunek i wyszli.
565. [Wydarzenie [971040] — opcja 1 — opcja wyboru] 테이블을 살펴본다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971040].options[#0].message
   limit: do 120 znaków
   EN: Observe the desk.
   PL: Przyjrzeć się stołowi.
566. [Wydarzenie [971040] — opcja 1 — podpowiedź efektu] 오만 · 질투 유리 판정 진행 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971040].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Pride & Envy Advantage check to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Przebicie)
567. [Wydarzenie [971040] — opcja 2 — opcja wyboru] 사람들을 따라 나간다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971040].options[#1].message
   limit: do 120 znaków
   EN: Follow them outside.
   PL: Wyjść za nimi.

## Wydarzenie interaktywne [971041]: 971041 (ActionEvents-walpu5)
- plik gry: `ActionEvents-walpu5.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

568. [Wydarzenie [971041] — opis] 총기가 조립되는 소리와 책장 넘어가는 소리로 가득한 공간.\n\n조금은 엄숙한 분위기에서 사람들이 무언가를 가르치고, 또 배우고 있다.\n\n수감자들도 교관처럼 보이는 사람에게 무언가를 배울 수 있을 것 같다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I can hear the sounds of gun assembly and flipping book pages.\n\nThis place seems to be an educational facility of sorts. Rather serious, too.\n\nMaybe the Sinners can learn something from one of the instructors.
   PL: Przestrzeń pełna odgłosów składanej broni i szelestu przewracanych kartek.\n\nW nieco podniosłej atmosferze jedni czegoś uczą, a inni się uczą.\n\nGrzesznicy też chyba mogliby się czegoś nauczyć od kogoś, kto wygląda na instruktora.
569. [Wydarzenie [971041] — opcja 1 — opcja wyboru] CQB를 익힌다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#0].message
   limit: do 120 znaków
   EN: Learn CQB.
   PL: Przejść szkolenie z CQB.
570. [Wydarzenie [971041] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 진행 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Lust Advantage check to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Oddech)
571. [Wydarzenie [971041] — opcja 2 — opcja wyboru] 지휘술을 익힌다.
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#1].message
   limit: do 120 znaków
   EN: Learn the art of war.
   PL: Nauczyć się sztuki dowodzenia.
572. [Wydarzenie [971041] — opcja 2 — podpowiedź efektu] 분노 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

## Wydarzenie interaktywne [971060]: The Knight of Despair Containment Unit (ActionEvents-walpu6)
- plik gry: `ActionEvents-walpu6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

573. [Wydarzenie [971060] — nazwa] 절망의 기사 격리실
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].name
   limit: do 60 znaków
   EN: The Knight of Despair Containment Unit
   PL: Izolatka Rycerza Rozpaczy
574. [Wydarzenie [971060] — opis] 믿음과 배신의 굴레를 반복하며 검은 눈물만이 감정의 전부가 된, 절망의 환상체.\n\n한 때 정의를 수호하는 기사를 자처했던 영웅은, 이제 어디에서도 찾을 수 없다.\n\n변하지 않으리라 생각되었던 많은 것들은 변했고, 사라질 리 없다 생각했던 긍지는 조막만하게 닳아 버렸다.\n\n끊임 없는 눈물이 흘러내리던 눈구멍은 이제 검게 비틀려버렸고, 검게 타버린 눈물 자국 만이 그 아래에 위치한 지 오래다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is an Abnormality of despair that has gone through a repeated cycle of faith and betrayal, leaving only the emotion that is expressed through black tears.\n\nThe hero, once a self-proclaimed knight and a protector of justice, is nowhere to be seen.\n\nSo many things that were once thought to be immutable changed, and her once-steadfast pride lay weathered and eroded.\n\nHer eye socket, the endless wellspring of tears, is now twisted black; only the dark, burnt teardrop remains beneath it.
   PL: Anomalia rozpaczy, której w nieustannym kręgu wiary i zdrady z wszystkich uczuć zostały tylko czarne łzy.\n\nBohaterki, która niegdyś mieniła się rycerzem strzegącym sprawiedliwości, nie ma już nigdzie.\n\nWiele rzeczy, które miały się nigdy nie zmienić, zmieniło się, a duma, która miała nigdy nie zniknąć, starła się na okruch.\n\nOczodół, z którego płynęły nieustanne łzy, poczerniał i się wykrzywił, a pod nim od dawna widnieje już tylko wypalony na czarno ślad łez.
575. [Wydarzenie [971060] — opcja 1 — opcja wyboru] 모든 것은 변하기 마련이다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#0].message
   limit: do 120 znaków
   EN: Change comes for everything, eventually.
   PL: Wszystko w końcu się zmienia.
576. [Wydarzenie [971060] — opcja 1 — podpowiedź efektu] 우울 · 오만 · 질투 유리 판정 진행 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom, Pride, & Envy Advantage check to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)
577. [Wydarzenie [971060] — opcja 2 — opcja wyboru] 나도 지키지 못한 것이 있다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#1].message
   limit: do 120 znaków
   EN: I've failed to protect others, too.
   PL: Ja też czegoś nie zdołałem ochronić.
578. [Wydarzenie [971060] — opcja 2 — podpowiedź efektu] 우울 · 오만 · 질투 유리 판정 진행 시, E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom, Pride, & Envy Advantage check to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift

## Wydarzenie interaktywne [971061]: The Queen of Hatred Containment Unit (ActionEvents-walpu6)
- plik gry: `ActionEvents-walpu6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

579. [Wydarzenie [971061] — nazwa] 증오의 여왕 격리실
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].name
   limit: do 50 znaków
   EN: The Queen of Hatred Containment Unit
   PL: Izolatka Królowej Nienawiści
580. [Wydarzenie [971061] — opis] 격리실의 문은 열어젖힌 채였다.\n\n그 안에는 우울에 휩싸인 채 바닥에 쓰러져 중얼거리고 있는 여자 아이가 있다.\n\n"세상에는 선과 악이 있어."\n\n"빛이 있으면 어둠이 있듯이, 어느 한 쪽만 있을 순 없는 거야."\n\n"나는 선하니까, 다른 것들은 악해."\n\n"선택받았어."\n\n"내가 필요 없다는 거야?"\n\n"평화는…싫…어?"\n\n불안, 강박, 집착, 피폐.\n\n그러한 키워드가 근처를 떠다니기라도 하는 듯, 온갖 어두운 기운이 그 주변을 맴돈다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Containment Unit's door was open.\n\nInside the unit was a girl, whispering, muttering to herself while curled up on the ground in gloom.\n\n"There's good, and there's evil in this world."\n\n"Where there's light, there's darkness. It can't entirely be one way or the other."\n\n"I'm good, so they're evil."\n\n"I am a chosen one."\n\n"Am I unnecessary?"\n\n"I hate... peace...?"\n\nAnxiety. Compulsion. Obsession. Exhaustion.\n\nDark energy radiates around her like a materialization of those very words.
   PL: Drzwi izolatki były otwarte na oścież.\n\nW środku na podłodze leży pogrążona w przygnębieniu dziewczynka i coś mamrocze.\n\n“Na świecie jest dobro i zło.”\n\n“Jak tam, gdzie jest światło, jest i ciemność, tak nie może istnieć tylko jedno z nich.”\n\n“Ja jestem dobra, więc reszta jest zła.”\n\n“Zostałam wybrana.”\n\n“Mówisz, że nie jestem potrzebna?”\n\n“Nie… chcesz… pokoju?”\n\nNiepokój, przymus, obsesja, wyniszczenie.\n\nJakby te słowa unosiły się wokół w powietrzu, krąży przy niej wszelka mroczna energia.
581. [Wydarzenie [971061] — opcja 1 — opcja wyboru] 세상은 선과 악으로만 구분되는 것이 아니다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#0].message
   limit: do 120 znaków
   EN: We don't live in a binary world defined only by good and evil.
   PL: Świat nie dzieli się tylko na dobro i zło.
582. [Wydarzenie [971061] — opcja 1 — podpowiedź efektu] 분노 · 오만 · 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath, Pride, & Envy Advantage check to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)
583. [Wydarzenie [971061] — opcja 2 — opcja wyboru] 네가 평화롭지 않게 만들면 되는 것 아닌가?
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#1].message
   limit: do 120 znaków
   EN: What if you were to bring an end to peace?
   PL: To czemu sama nie zburzysz pokoju?
584. [Wydarzenie [971061] — opcja 2 — podpowiedź efektu] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#1].messageDesc
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Wydarzenie [971061] — opcja 2 — wariant 1 — rezultat wyboru] "…그렇네."\n\n소녀는 무언가 깨달았다는 듯, 불안에 떨던 모습을 뚝하고 멈추더니…\n\n"평화롭지 않으면, 나는 또 다시 존재할 수 있어."\n\n공중으로 천천히 부유해, 어디서 생겼는지 모를 푸르른 창 여럿에 꿰여진다.\n\n이윽고 그 안에서는 새로이 부화하듯, 기괴한 뱀의 형태를 한 것이 나타나 격리실 바깥으로 빠르게 기어나갔다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#1].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Yeah."\n\nThe shuddering comes to a sudden stop. The girl seems to have reached a conclusion.\n\n"I can exist again, as long as there's no peace."\n\nShe levitates slowly into the air, before azure spears appear from somewhere and skewer her.\n\nAn unsettling, serpentine creature appears from within like it's breaking out of an egg before rapidly crawling out of the Containment Unit.
   PL: “…No tak.”\n\nDziewczynka, jakby coś zrozumiała, nagle przestała drżeć z niepokoju…\n\n“Jeśli nie będzie pokoju, znów będę mogła istnieć.”\n\nPowoli unosi się w powietrze i zostaje przebita kilkoma błękitnymi włóczniami, które pojawiły się nie wiadomo skąd.\n\nPo chwili, jakby wykluwając się na nowo, wyłoniło się z niej coś w kształcie groteskowego węża i szybko wypełzło z izolatki.

## Wydarzenie interaktywne [971062]: Lobotomy Corporation Central Command (ActionEvents-walpu6)
- plik gry: `ActionEvents-walpu6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

586. [Wydarzenie [971062] — nazwa] 로보토미 코퍼레이션 중앙본부
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].name
   limit: do 50 znaków
   EN: Lobotomy Corporation Central Command
   PL: Centrala Lobotomy Corporation
587. [Wydarzenie [971062] — opis] 중앙본부 사무직 책상 위에 보고서가 놓여 있다.\n\n<DAY ■■, ■■ ■■ 연구 용역 결과 보고서>\n\n몇 군데 검열되어 있었지만 내용은, 새로운 보호장 탄환에 대한 것인 것 같았다.\n\n'트라우마 방지장은 외부에서 오는 정신 피해를 ■■ ■■, 또는 ■■■ 방지함.'\n\n'보호장 탄환 ■■이 ■■할 시, 관리자 또는 ■■■에게 문의할 것.'\n\n무언가 잔뜩 지워진 보고서 옆에는 '트라우마 방지장 샘플 및 설명서'이라고 적힌 박스가 있다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's a report on a Central Command Team Clerk's desk.\n\n<DAY ■■, ■■ ■■ Research Service Postmortem Report>\n\nThe report was partially censored, but it seemed to be talking about a newly developed shield bullet of sorts.\n\n'The Trauma Shield can protect its user from psychological damages from external sources for a ■■■■■■■ ■■■■ or ■■■■■■■■■.'\n\n'If Shield bullet ■■■■■■ is needed, request the manager or a ■■■■■■■■ for assistance.'\n\nNext to the heavily redacted report is a box labeled 'Trauma Shield sample & manual'.
   PL: Na biurku urzędnika w centrali leży raport.\n\n<DAY ■■, Raport z wyników zlecenia badawczego ■■ ■■>\n\nKilka miejsc ocenzurowano, ale chyba chodziło o nowy pocisk osłonowy.\n\n“Osłona Antytraumatyczna chroni przed obrażeniami psychicznymi z zewnątrz ■■ ■■ lub ■■■.”\n\n“Gdy pocisk osłonowy ■■ ■■, należy zwrócić się do Kierownika lub ■■■.”\n\nObok mocno poczernionego raportu stoi pudło z napisem “Osłona Antytraumatyczna: próbka i instrukcja”.
588. [Wydarzenie [971062] — opcja 1 — opcja wyboru] 가져간다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].options[#0].message
   limit: do 120 znaków
   EN: Take it.
   PL: Zabrać.
589. [Wydarzenie [971062] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].options[#0].messageDesc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Wydarzenie [971062] — opcja 1 — wariant 1 — rezultat wyboru] “저번… 교육팀 이었나요? 거기서 제가 맞았던 앰플…하고 비슷한 것 같아요."\n\n"명칭은 그때와 다른 것 같구료. 대상을 보호하는 의도는 상통해 보이오만."\n\n수감자들의 말대로, 긍정적인 작용을 하는 물건이라면 어디든 반드시 쓸모가 있을 것이다.\n\n샘플을 챙겨갔다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].options[#0].result[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Remember last time at the um... Training Team? This looks kind of similar to the ampule... that hit me back there."\n\n"It seems not to share the name, however similar it may appear in its purpose to protect the target."\n\nIf it really has a positive effect on us, like the Sinners are saying, then it will definitely come in handy.\n\nWe took the sample.
   PL: “Wtedy… w Zespole Szkoleniowym, tak? To chyba coś podobnego do tej… ampułki, którą mi tam wstrzyknięto.”\n\n“Miano zda się inne niźli wtedy. Wszelako zamysł, by chronić, zaiste ten sam.”\n\nJak mówią Grzesznicy, przedmiot o dobroczynnym działaniu na pewno się gdzieś przyda.\n\nZabrałem próbkę.
591. [Wydarzenie [971062] — opcja 2 — opcja wyboru] 그냥 둔다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].options[#1].message
   limit: do 120 znaków
   EN: Leave it.
   PL: Zostawić.
592. [Wydarzenie [971062] — opcja 2 — wariant 1 — rezultat wyboru] 잘 알지도 못하는 물건을 괜히 건드렸다가는 예상할 수 없는 문제가 생길지도 모른다.\n\n그냥 두고 가기로 했다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971062].options[#1].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Let's not mess with something we don't quite understand. What if something unexpected happens?\n\nWe decided to leave it as-is.
   PL: Grzebanie przy czymś, czego dobrze nie znamy, może wywołać nieprzewidziane kłopoty.\n\nPostanowiliśmy to zostawić.

## Wydarzenie interaktywne [971063]: Lobotomy Corporation Storage (ActionEvents-walpu6)
- plik gry: `ActionEvents-walpu6.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

593. [Wydarzenie [971063] — nazwa] 로보토미 코퍼레이션 창고
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].name
   limit: do 40 znaków
   EN: Lobotomy Corporation Storage
   PL: Magazyn Lobotomy Corporation
594. [Wydarzenie [971063] — opis] 로보토미 코퍼레이션의 창고 안.\n\n부서진 기계의 잔해 속에 살점 같은 것이 뒤섞여 있다.\n\n"뭔가요.. 저건? 창고에 왜 저런 게 있죠?“\n\n"파우스트에 의하면, 로보토미 코퍼레이션의 세피라가 교체되며 폐기된 이전 기체의 잔해라고 하네요."\n\n"…시체라는 거예요?"\n\n"조금 다르군요. 기억만 초기화 될 뿐, 최초로 제조되는 시점과 항상 같은, 동일한 개체가 제조되는 듯 합니다."\n\n"마치 되돌려지는 것 같구료."\n\n"거, 우리랑 비슷하구만 그래."\n\n분위기가 약간 어색해졌다.\n\n관리자로서 격려해 줄 말은 없을까?
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We're in a storage room at Lobotomy Corporation.\n\nThere's a broken machine—filled with what look like chunks of flesh.\n\n"What... is that? Why's that just lying around in a storage room?"\n\n"Faust explains that it is the remains of a previous iteration of a Sephirah, disposed upon replacement."\n\n"... So it's a dead body?"\n\n"Not exactly. Only its memories are reset; with replacement, the identical version of the Sephirah upon its initial production is reproduced."\n\n"Almost a selfsame way in which we are rewound."\n\n"Yeah, kinda like us, huh?"\n\nThings got a bit awkward.\n\nWhat can I, as the manager, say to lift the mood?
   PL: Wnętrze magazynu Lobotomy Corporation.\n\nWśród szczątków rozbitych maszyn walają się jakby strzępy mięsa.\n\n“Co… to jest? Czemu coś takiego leży w magazynie?”\n\n“Według Faust to szczątki poprzednich egzemplarzy, wyrzuconych przy wymianie Sephirah w Lobotomy Corporation.”\n\n“…Czyli to zwłoki?”\n\n“Niezupełnie. Resetuje się tylko pamięć; najwyraźniej za każdym razem wytwarza się identyczny egzemplarz, taki sam jak w chwili pierwszej produkcji.”\n\n“Zupełnie jakby ich cofano, zaiste.”\n\n“No, całkiem jak my, co?”\n\nZrobiło się trochę niezręcznie.\n\nCzy jako Kierownik mogę powiedzieć coś na pokrzepienie?
595. [Wydarzenie [971063] — opcja 1 — opcja wyboru] 우리는 잘 할 거야. 늘 그랬듯이.
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#0].message
   limit: do 120 znaków
   EN: I know we'll do fine. Like we always do.
   PL: Damy radę. Jak zawsze.
596. [Wydarzenie [971063] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#0].messageDesc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Wydarzenie [971063] — opcja 1 — wariant 1 — rezultat wyboru] “긍정적이시네요~"\n\n"오~ 단테, 멋진 척 한 번 하는 거야?"\n\n걱정이 무색하게도, 분위기는 금방 가벼워졌다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#0].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "That's a very positive attitude~"\n\n"Ooh~ Dante, is that confidence I sense?"\n\nDespite my fears, that managed to lift the team's spirits in no time.
   PL: “Jaki pan optymistyczny~”\n\n“Ooo~ Dante, zgrywasz twardziela?”\n\nWbrew obawom atmosfera szybko się rozluźniła.
598. [Wydarzenie [971063] — opcja 2 — opcja wyboru] 실패할 수도 있지. 늘 그랬듯이.
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#1].message
   limit: do 120 znaków
   EN: We could fail. Like we always do.
   PL: Może nam się nie udać. Jak zawsze.
599. [Wydarzenie [971063] — opcja 2 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#1].messageDesc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Wydarzenie [971063] — opcja 2 — wariant 1 — rezultat wyboru] “이 와중에 그런 말을 해요…?"\n\n"바보 같으니. 어색한 분위기를 푸시기 위한 관리자 님의 고급 유머다!"\n\n"뭔…"\n\n걱정이 무색하게도, 분위기는 금방 가벼워졌다.
   źródło: ActionEvents-walpu6.json :: dataList[id=971063].options[#1].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "That's uh... certainly a thing to say at a moment like this."\n\n"You utter fool, can't you grasp that this is merely a demonstration of Executive Manager's high-brow sense of humor, a perfect remedy for this awkward silence?"\n\n"What...?"\n\nDespite my fears, that managed to lift the team's spirits in no time.
   PL: “Mówi pan coś takiego w takiej chwili…?”\n\n“Głupcze. To wyrafinowany humor Kierownika, mający rozładować niezręczną atmosferę!”\n\n“Że co…”\n\nWbrew obawom atmosfera szybko się rozluźniła.

## Wydarzenie interaktywne [971090]: Punishing Bird (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

601. [Wydarzenie [971090] — nazwa] 징벌 새
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].name
   limit: do 40 znaków
   EN: Punishing Bird
   PL: Karzący Ptak
602. [Wydarzenie [971090] — opis] 클리포트 폭주가 발생했다는 경보가 복도에 울려퍼진다.\n폭주한 격리실 안에 작고 귀여운 새가 보인다.\n벽면에는 '통찰 작업'이 효과적이라는 메모가 붙어있다.\n카운트가 10까지 떨어졌음에도 직원의 모습은 보이지 않는다.\n\n"저번에 방문했을 때 호드라는 분이 비슷한 걸 말씀해주신 것 같기도…"\n"음. 폭주 게이지라는 게 증가하면 시련이 온다고 경고했었다."\n"뭐? 그럼 이럴 때가 아니라, 빨리 들어가야하는 거잖아!"\n"우, 우리가 들어가도 되는 거 맞아?"\n\n이대로 방치해도 괜찮은 걸까?
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Qliphoth Overload siren blares loudly through the hallway.\nWe see a cute, small bird through the window of the overloaded containment unit.\nThere's a note taped to the wall next to this unit—"Insight Work is effective."\nThe Qliphoth Counter has already dropped to 10, but we don't see any Agents around.\n\n"I think, uh, Miss Hod or someone warned us about something like that in one of our past visits...?"\n"Mm. We were told that an increase in the Meltdown Gauge could trigger the arrival of Ordeals."\n"Wha? Then we'd better get crackin'! Hurry inside, you lot!"\n"Y-ya sure it's a good idea for <i>us</i> to go in there?"\n\nWould it be okay if we just left this here and moved on?
   PL: Na korytarzu rozbrzmiewa alarm: wystąpiło Przeciążenie Qliphoth.\nW przeciążonej izolatce widać małego, uroczego ptaszka.\nNa ścianie przyklejono karteczkę, że skuteczna jest “praca Wglądu”.\nLicznik spadł już do 10, a pracowników ani śladu.\n\n“Kiedy byliśmy tu ostatnio, pani Hod chyba mówiła coś podobnego…”\n“Hm. Ostrzegano, że gdy rośnie wskaźnik Przeciążenia, nadchodzi Próba.”\n“Co? To nie ma co stać, trzeba szybko wchodzić!”\n“A m-możemy w ogóle tam wejść?”\n\nCzy można to tak zostawić?
603. [Wydarzenie [971090] — opcja 1 — opcja wyboru] 잿빛 별자리의 가호를 가진 수감자에게 통찰 작업을 지시한다.\n<size=75%><color=#a16a3b>E.G.O 기프트「잿빛 별자리의 가호」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#0].message
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Order the Sinner with Ashen Constellation's Blessing to conduct "Insight Work" on the Abnormality.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Ashen Constellation's Blessing"</color></size>
   PL: Polecić pracę Wglądu Grzesznikowi z Łaską Popielatej Konstelacji.\n<size=75%><color=#a16a3b>Dostępne, gdy masz E.G.O Gift “Łaska Popielatej Konstelacji”</color></size>
604. [Wydarzenie [971090] — opcja 1 — podpowiedź efektu] 선택 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#0].messageDesc
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Wydarzenie [971090] — opcja 1 — wariant 1 — rezultat wyboru] 작은 새가 수감자를 마구 쪼아댔지만, 가호 덕분에 무사히 작업을 마쳤다.\n작은 새는 수감자가 마음에 들었는지, 횃대에 걸려있는 목걸이를 수감자에게 걸어주었다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#0].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The tiny bird pecked away at the Sinner like an angry ball of feathers, but the Sinner managed to complete the Work thanks to the Grace.\nSomething about that must've appealed to the tiny bird, as it picked up the necklace hanging from its perch and slung it around the Sinner's neck.
   PL: Ptaszek zajadle dziobał Grzesznika, ale dzięki Łasce praca zakończyła się bez szwanku.\nGrzesznik chyba przypadł ptaszkowi do gustu, bo zawiesił mu na szyi naszyjnik, który wisiał na grzędzie.
606. [Wydarzenie [971090] — opcja 2 — opcja wyboru] 통찰 작업을 수감자에게 지시한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#1].message
   limit: do 120 znaków
   EN: Order a Sinner to conduct "Insight Work."
   PL: Polecić Grzesznikowi pracę Wglądu.
607. [Wydarzenie [971090] — opcja 2 — podpowiedź efektu] 나태 · 분노 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sloth & Wrath Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Gniew). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
608. [Wydarzenie [971090] — opcja 3 — opcja wyboru] 복도를 떠난다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#2].message
   limit: do 120 znaków
   EN: Leave the hallway.
   PL: Opuścić korytarz.
609. [Wydarzenie [971090] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#2].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Wydarzenie [971090] — opcja 3 — wariant 1 — rezultat wyboru] <관리법 아는 사람 있어?>\n"……."\n<…도망치자.>\n\n관리법을 모르는 환상체를 우리가 작업하는 건 리스크가 크다.\n우리는 남은 카운트가 0이 되기 전에 복도에서 재빨리 벗어났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#2].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Do any of you know how to manage this thing?>\n"......."\n<... Let's skedaddle.>\n\nNothing good can come of rushing in to conduct Work on an Abnormality we have absolutely no idea how to manage.\nWe quickly made ourselves scarce from the hallway before the Qliphoth Counter dropped to 0.
   PL: <Ktoś wie, jak się tym zajmować?>\n“…”\n<…Uciekamy.>\n\nPraca z Anomalią, o której opiece nic nie wiemy, to zbyt duże ryzyko.\nCzym prędzej opuściliśmy korytarz, zanim licznik spadł do 0.

## Wydarzenie interaktywne [971091]: 1.76 MHz (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

611. [Wydarzenie [971091] — nazwa] 1.76 MHz
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].name
   limit: do 40 znaków
   EN: 1.76 MHz
   PL: 1.76 MHz
612. [Wydarzenie [971091] — opis] 클리포트 폭주가 발생했다는 경보가 복도에 울려 퍼진다.\n폭주한 격리실 안은 잿빛 노이즈로 가득 차 아무것도 보이지 않는다.\n벽면에는 '억압 작업'이 효과적이라는 메모가 붙어있다.\n카운트가 10까지 떨어졌음에도 직원의 모습은 보이지 않는다.\n\n"저번에 방문했을 때 호드라는 분이 비슷한 걸 말씀해 주신 것 같기도…"\n"음. 폭주 게이지라는 게 증가하면 시련이 온다고 경고했었다."\n"뭐? 그럼 이럴 때가 아니라, 빨리 들어가야 하는 거잖아!"\n"우, 우리가 들어가도 되는 거 맞아?"\n\n이대로 방치해도 괜찮은 걸까?
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Qliphoth Overload siren blares loudly through the hallway.\nWe look through the overloaded containment unit, but it's obscured with gray, grainy static noise of some sort.\nThere's a note taped to the wall next to this unit—"Repression Work is effective."\nThe Qliphoth Counter has already dropped to 10, but we don't see any Agents around.\n\n"I think, uh, Miss Hod or someone warned us about something like that in one of our past visits...?"\n"Mm. We were told that an increase in the Meltdown Gauge could trigger the arrival of Ordeals."\n"Wha? Then we'd better get crackin'! Hurry inside, you lot!"\n"Y-ya sure it's a good idea for <i>us</i> to go in there?"\n\nWould it be okay if we just left this as-is and moved on?
   PL: Na korytarzu rozbrzmiewa alarm: wystąpiło Przeciążenie Qliphoth.\nPrzeciążona izolatka jest pełna szarego szumu i nic w niej nie widać.\nNa ścianie przyklejono karteczkę, że skuteczna jest “praca Represji”.\nLicznik spadł już do 10, a pracowników ani śladu.\n\n“Kiedy byliśmy tu ostatnio, pani Hod chyba mówiła coś podobnego…”\n“Hm. Ostrzegano, że gdy rośnie wskaźnik Przeciążenia, nadchodzi Próba.”\n“Co? To nie ma co stać, trzeba szybko wchodzić!”\n“A m-możemy w ogóle tam wejść?”\n\nCzy można to tak zostawić?
613. [Wydarzenie [971091] — opcja 1 — opcja wyboru] 트라우마 방지장을 가진 수감자에게 억압 작업을 지시한다.\n<size=75%><color=#a16a3b>E.G.O 기프트「트라우마 방지장」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#0].message
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Order the Sinner with Trauma Shield to conduct "Insight Work" on the Abnormality.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Trauma Shield"</color></size>
   PL: Polecić pracę Represji Grzesznikowi z Osłoną Antytraumatyczną.\n<size=75%><color=#a16a3b>Dostępne, gdy masz E.G.O Gift “Osłona Antytraumatyczna”</color></size>
614. [Wydarzenie [971091] — opcja 1 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#0].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [Wydarzenie [971091] — opcja 1 — wariant 1 — rezultat wyboru] 잡음과 함께 도움을 바라는 목소리와 폭음이 수감자를 괴롭혔지만, 트라우마 방지장 덕분에 무사히 작업을 마쳤다.\n빠져나온 수감자의 가슴 한쪽에는 격리실 안쪽에서 들리는 것과 비슷한 잡음을 내는 무전기가 부착되어 있었다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#0].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The distressed voices calling for help and the sound of explosions fell upon the Sinner, but they managed to safely finish their assigned Work thanks to the Trauma Shield.\nWhen the Sinner emerged, a radio was attached to their chest, emitting noises similar to what could be heard inside the containment unit.
   PL: Szum, wołania o pomoc i huk wybuchów dręczyły Grzesznika, ale dzięki Osłonie Antytraumatycznej praca zakończyła się bez szwanku.\nNa piersi wychodzącego Grzesznika przypięte było radio, które trzeszczało podobnie jak to, co słychać z wnętrza izolatki.
616. [Wydarzenie [971091] — opcja 2 — opcja wyboru] 억압 작업을 수감자에게 지시한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#1].message
   limit: do 120 znaków
   EN: Order a Sinner to conduct "Repression Work."
   PL: Polecić Grzesznikowi pracę Represji.
617. [Wydarzenie [971091] — opcja 2 — podpowiedź efektu] 색욕 · 우울 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#1].messageDesc
   limit: do 120 znaków
   EN: Lust & Gloom Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)
618. [Wydarzenie [971091] — opcja 3 — opcja wyboru] 복도를 떠난다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#2].message
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Wydarzenie [971091] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#2].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Wydarzenie [971091] — opcja 3 — wariant 1 — rezultat wyboru] <관리법 아는 사람 있어?>\n"……."\n<…도망치자.>\n\n관리법을 모르는 환상체를 우리가 작업하는 건 리스크가 크다.\n우리는 남은 카운트가 0이 되기 전에 복도에서 재빨리 벗어났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#2].result[#0]
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [971092]: Choice Event for resting (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

621. [Wydarzenie [971092] — nazwa] 쉬러가는 선택지
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].name
   limit: do 40 znaków
   EN: Choice Event for resting
   PL: Wybór: odpoczynek
622. [Wydarzenie [971092] — opis] 휴게실에 E.G.O 장비를 입은 직원들이 도란도란 모여있다.\n그들은 모두 커피가 담긴 흰 머그컵을 손에 쥐고 있다.\n\n"응? 못보던 사람들인데, 어디 부서야?"
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the staff lounge, we come across employees in E.G.O Gears standing around, chatting amongst themselves.\nEach of them holds a white coffee mug in their hand.\n\n"Eh? Haven't seen you guys around. Which department are you from?"
   PL: W pokoju socjalnym gawędzą pracownicy w ekwipunku E.G.O.\nKażdy trzyma w ręku biały kubek z kawą.\n\n“Hę? Nie znam was. Z jakiego działu jesteście?”
623. [Wydarzenie [971092] — opcja 1 — opcja wyboru] 상층에서 내려왔다고 말하며, E.G.O 기프트를 보여준다.\n<size=75%><color=#a16a3b>「자색 정오의 시련」,「증오와 절망」\n테마팩 전용 E.G.O 기프트 5종 이상 있을 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#0].message
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <size=75%>, <color=#a16a3b>, </color>, </size>, \n
   EN: Tell them that we're from the Upper Layer, and present our E.G.O Gifts.\n<size=75%><color=#a16a3b>Choice unlocked by carrying 5+ Theme Pack-exclusive E.G.O Gifts from "The Noon of Violet" and "Hatred and Despair" Packs</color></size>
   PL: Powiedzieć, że zeszliśmy z Górnej Warstwy, i pokazać E.G.O Gift.\n<size=75%><color=#a16a3b>“Próba Fioletowego Południa”, “Nienawiść i rozpacz”\nDostępne, gdy masz co najmniej 5 E.G.O Gift z tych Theme Packów</color></size>
624. [Wydarzenie [971092] — opcja 1 — podpowiedź efektu] 선택 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#0].messageDesc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Wydarzenie [971092] — opcja 1 — wariant 1 — rezultat wyboru] 다양한 기프트를 본 직원들은 일제히 안쓰러운 눈빛으로 수감자를 바라보기 시작했다.\n\n"용케도 멀쩡하네."\n"상층은 어때? 거기 작업량이 그렇게 많다면서?"\n\n연신 위로의 말을 건네던 직원 중 한 명이 잠시 자리를 비우더니, 커피가 담긴 머그잔을 내밀었다.\n\n"정신 똑바로 차리고 오늘도 힘내보자."
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#0].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A look of pity passes over their eyes when they lay upon the variety of E.G.O Gifts we're carrying.\n\n"And yet, you're still in one piece."\n"How are things in the Upper Layer? Heard workload's pretty heavy up there."\n\nOne of the employees briefly leaves the circle of condolences before returning with a mug of coffee.\n\n"C'mon, chin up. Let's survive another day, huh?"
   PL: Na widok tylu różnych Giftów pracownicy jak jeden mąż spojrzeli na Grzeszników ze współczuciem.\n\n“Że też jeszcze jesteście w jednym kawałku.”\n“Jak tam na Górnej Warstwie? Podobno roboty jest tam od groma?”\n\nJeden z pracowników, którzy nas pocieszali, odszedł na chwilę i wrócił z kubkiem kawy.\n\n“Głowa do góry, przetrwajmy jakoś i dzisiaj.”
626. [Wydarzenie [971092] — opcja 2 — opcja wyboru] 징계팀에서 왔다고 말한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#1].message
   limit: do 120 znaków
   EN: Tell them that we're from the Disciplinary Team.
   PL: Powiedzieć, że jesteśmy z Zespołu Dyscyplinarnego.
627. [Wydarzenie [971092] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Wydarzenie [971092] — opcja 2 — wariant 1 — rezultat wyboru] "…아, 그래?"\n\n휴게실에 싸늘한 정적이 감돈다.\n몇 분 정도 어색한 침묵이 이어졌고, 결국 잔에 담긴 커피들은 모두 식어버렸다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Oh. So you are."\n\nAn uncomfortable, strained silence falls upon the employee lounge.\nWe stood around for a few miserable minutes until even their coffee became lukewarm.
   PL: “…Aha, tak?”\n\nW pokoju socjalnym zapada lodowata cisza.\nNiezręczne milczenie trwało kilka minut, aż kawa w kubkach całkiem wystygła.

## Wydarzenie interaktywne [971093]: Alriune Choice Event (#1) (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

629. [Wydarzenie [971093] — nazwa] 알리우네 선택지 (1차)
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].name
   limit: do 40 znaków
   EN: Alriune Choice Event (#1)
   PL: Alriune: wybór 1
630. [Wydarzenie [971093] — opis] 엘리베이터 문이 열리자 불이 꺼진 복도가 보인다.\n벽과 바닥에서 무수히 피어나고 있는 꽃의 청청한 향기가 코를 찌른다.\n\n그곳에는 꽃잎에 침식되어가는 직원들이 졸린 듯 눈을 감고 있다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The elevator door opens into a dark, unlit hallway.\nWe can smell the vivid and intense aroma of fresh, blossoming flowers that have grown over the walls and the floors of the hallway.\n\nLying lethargically atop the bed of flowers are employees, their eyes shut as though in drowsiness.
   PL: Drzwi windy się otwierają i widać ciemny korytarz.\nW nos uderza świeży zapach kwiatów, które gęsto wyrastają ze ścian i podłogi.\n\nLeżą tam pracownicy, z wolna pochłaniani przez płatki, z zamkniętymi oczami, jakby ich zmorzył sen.
631. [Wydarzenie [971093] — opcja 1 — opcja wyboru] 직원들을 구하러 간다
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#0].message
   limit: do 120 znaków
   EN: Try to save the employees.
   PL: Iść ratować pracowników.
632. [Wydarzenie [971093] — opcja 1 — podpowiedź efektu] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain a Sinking E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Zatonięcie)
633. [Wydarzenie [971093] — opcja 1 — wariant 1 — rezultat wyboru] 아직 늦지 않았다.\n엘리베이터 안으로 옮기면, 구할 수 있을지도 모른다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's not too late for them.\nMaybe we can save them by moving them into the elevator.
   PL: Jeszcze nie jest za późno.\nJeśli przeniesiemy ich do windy, może uda się ich uratować.
634. [Wydarzenie [971093] — opcja 2 — opcja wyboru] 직원들을 포기한다
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#1].message
   limit: do 120 znaków
   EN: Give up on them.
   PL: Zostawić pracowników.
635. [Wydarzenie [971093] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Wydarzenie [971093] — opcja 2 — wariant 1 — rezultat wyboru] 이미 늦었을지도 모른다.\n다른 복도로 가는 것이 좋을 것 같다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It might be too late for them.\nWe should find a different way around this hallway.
   PL: Może już za późno.\nLepiej pójść innym korytarzem.

## Wydarzenie interaktywne [971094]: Alriune Choice Event (#2) (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

637. [Wydarzenie [971094] — nazwa] 알리우네 선택지 (2차)
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].name
   limit: do 40 znaków
   EN: Alriune Choice Event (#2)
   PL: Alriune: wybór 2
638. [Wydarzenie [971094] — opis] 직원들을 엘리베이터로 모두 옮겼을 때쯤.\n복도 중앙에서 사람의 비명소리가 들려왔다.\n\n그곳에는 패닉에 빠져 몸을 웅크리고 있는 직원과...\n도자기 인형 같은 눈이 없는 괴물이 보였다.\n\n그때 괴물의 발밑에서 커다란 꽃 하나가 피어났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: By the time we had finished moving the employees to the elevator,\nwe heard a chilling scream echoing from the center of the hallway.\n\nThere, we saw panicked employees curled up into balls...\n... and an eyeless monster looming over them, its body shaped like a ceramic doll.\n\nIt was at that moment when a large flower bloomed by the monster's feet.
   PL: Kiedy przenieśliśmy już wszystkich pracowników do windy,\nze środka korytarza dobiegł ludzki krzyk.\n\nBył tam pracownik, który w panice skulił się na podłodze…\ni potwór bez oczu, przypominający porcelanową lalkę.\n\nWtedy u stóp potwora rozkwitł wielki kwiat.
639. [Wydarzenie [971094] — opcja 1 — opcja wyboru] 패닉에 빠진 직원들도 구한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#0].message
   limit: do 120 znaków
   EN: Save the panicked employees, too.
   PL: Uratować także spanikowanych pracowników.
640. [Wydarzenie [971094] — opcja 1 — podpowiedź efektu] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#0].messageDesc
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Wydarzenie [971094] — opcja 1 — wariant 1 — rezultat wyboru] 패닉에 빠진 사람들을 엘리베이터로 옮겼다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#0].result[#0]
   limit: do 120 znaków
   EN: Moved the panicked employees to the elevator.
   PL: Przenieśliśmy spanikowanych ludzi do windy.
642. [Wydarzenie [971094] — opcja 2 — opcja wyboru] 이번에는 포기한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#1].message
   limit: do 120 znaków
   EN: This time, give up on them.
   PL: Tym razem ich zostawić.
643. [Wydarzenie [971094] — opcja 2 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#1].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [Wydarzenie [971094] — opcja 2 — wariant 1 — rezultat wyboru] 직원들을 두고 돌아간다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971094].options[#1].result[#0]
   limit: do 120 znaków
   EN: We returned, leaving the employees behind.
   PL: Zostawiamy pracowników i zawracamy.

## Wydarzenie interaktywne [971095]: Alriune Choice Event (#3) (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

645. [Wydarzenie [971095] — nazwa] 알리우네 선택지 (3차)
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].name
   limit: do 40 znaków
   EN: Alriune Choice Event (#3)
   PL: Alriune: wybór 3
646. [Wydarzenie [971095] — opis] 어느새 눈이 없는 괴물의 발밑에는 커다란 꽃이 하나 더 피어나고 있었다.\n구할 수 있는 직원은 모두 구했다.\n이제 어떻게 할까.
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Another huge flower is blooming by the eyeless monster's feet.\nWe've saved everyone we could.\nWhat now?
   PL: U stóp bezokiego potwora rozkwita już kolejny wielki kwiat.\nUratowaliśmy wszystkich pracowników, których się dało.\nCo teraz?
647. [Wydarzenie [971095] — opcja 1 — opcja wyboru] 괴물을 제압한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#0].message
   limit: do 120 znaków
   EN: Suppress the monster.
   PL: Obezwładnić potwora.
648. [Wydarzenie [971095] — opcja 1 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#0].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Wydarzenie [971095] — opcja 1 — wariant 1 — rezultat wyboru] 제압을 시도하는 편이 좋지 않을까?\n수감자들과 함께 가까이 다가간 순간, 괴물의 발밑에 다시 한번 꽃이 피어났다.\n\n천장에서 청청한 잎이 자라나더니, 분홍색 꽃이 비처럼 아래로 내려왔다.\n휘몰아치던 꽃잎이 시야를 가린 순간, 수감자들이 일제히 머리를 부여잡고 고통을 호소했다.\n\n꽃잎이 잠잠해졌을 때, 이미 괴물은 온데간데없이 사라졌다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#0].result[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We should at least try to suppress it.\nWhen we approached the monster, another flower blossomed beneath the monster's feet.\n\nAt that moment, verdant, vivid leaves burst forth from the ceiling, then scattered over us in a downpour of pink flowers.\nWe stood blinded by the swirling storm of petals for a moment, until the Sinners all grabbed their heads and began yelling in pain.\n\nOnce the floral tempest subsided, the monster was nowhere to be seen.
   PL: Może jednak spróbować go obezwładnić?\nGdy tylko podeszliśmy z Grzesznikami bliżej, u stóp potwora znów rozkwitł kwiat.\n\nZ sufitu wyrosły świeże liście, a w dół jak deszcz posypały się różowe kwiaty.\nGdy wirujące płatki przesłoniły nam widok, wszyscy Grzesznicy naraz złapali się za głowy, jęcząc z bólu.\n\nKiedy płatki opadły, po potworze nie było już śladu.
650. [Wydarzenie [971095] — opcja 2 — opcja wyboru] 돌아간다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#1].message
   limit: do 120 znaków
   EN: Turn back.
   PL: Zawrócić.
651. [Wydarzenie [971095] — opcja 2 — podpowiedź efektu] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#1].messageDesc
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Wydarzenie [971095] — opcja 2 — wariant 1 — rezultat wyboru] 복도를 가득 채운 이질적인 향기가 불안함을 가중시킨다.\n쓰러진 직원들에게서 도움이 될 법한 물품을 챙긴 뒤, 도망쳤다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971095].options[#1].result[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is something anxiety-inducing about the unsettling aroma permeating the hallway.\nAfter grabbing whatever seemed useful from the unconscious employees, we fled.
   PL: Obcy zapach, który wypełnia korytarz, potęguje niepokój.\nZabraliśmy od nieprzytomnych pracowników to, co mogło się przydać, i uciekliśmy.

## Wydarzenie interaktywne [971096]: Queen Bee Gift Options (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

653. [Wydarzenie [971096] — nazwa] 여왕벌 기프트 선택지
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].name
   limit: do 40 znaków
   EN: Queen Bee Gift Options
   PL: Królowa Pszczół: wybór Gifta
654. [Wydarzenie [971096] — opis] 연구실의 직원은 우리를 향해 차분히 입을 열었다.\n\n"아, 마침 잘 오셨네요. 통찰 작업 외에도 다른 작업에 대한 개체의 반응을 살펴보고 싶다는 상부의 지시가 내려왔습니다."\n"어려운 일은 아닐 겁니다. 그냥 숨 참고 제가 드리는 고기를 격리실 안에 들어가서 벌들에게 주면 끝이죠."\n"바쁘지 않다면 부탁 좀 드리겠습니다."\n\n그의 시선을 따라 CCTV 화면을 바라보았다.\n격리실에는 거대한 벌통 같은 몸통을 가진 벌이 보인다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The employee at the laboratory began in a level voice.\n\n"Ah, you're right on time. The higher-ups ordered us to observe the subject's responses to types of Work other than Insight Work."\n"Don't worry, it won't be very complicated. Just hold your breath, take this piece of meat, and hand it over to the bees.\n"I'd really appreciate your help, if it isn't too much trouble."\n\nI followed his gaze to the surveillance monitor of the containment unit, its camera pointed toward a massive bee with a torso that looked more like a beehive.
   PL: Pracownik laboratorium zwrócił się do nas spokojnie.\n\n“Ach, w samą porę. Z góry przyszło polecenie, żeby sprawdzić reakcję obiektu także na inne prace niż Wgląd.”\n“To nic trudnego. Wystarczy wstrzymać oddech, wejść z mięsem, które dam, do izolatki i nakarmić pszczoły.”\n“Jeśli nie są państwo zajęci, bardzo proszę o pomoc.”\n\nPowiodłem za jego wzrokiem na ekran monitoringu.\nW izolatce widać pszczołę z ogromnym odwłokiem przypominającym ul.
655. [Wydarzenie [971096] — opcja 1 — opcja wyboru] 제안을 받아들인다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#0].message
   limit: do 120 znaków
   EN: Accept.
   PL: Przyjąć propozycję.
656. [Wydarzenie [971096] — opcja 1 — podpowiedź efektu] 분노 · 나태 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Sloth Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Oparzenie)
657. [Wydarzenie [971096] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#1].message
   limit: do 120 znaków
   EN: Refuse.
   PL: Odmówić.
658. [Wydarzenie [971096] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Wydarzenie [971096] — opcja 2 — wariant 1 — rezultat wyboru] "아쉽네요. 관리해 본 적은 없지만, 제가 직접 들어가는 수밖에."\n\n안으로 들어갔다 나온 직원은 목과 팔을 연신 긁어대고 있다.\n그런 그를 뒤로하고 자리를 떠났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#1].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, well. I haven't managed this Abnormality before, but looks like I've got to go in there myself."\n\nOnce the employee exited the containment unit, he began constantly scratching at his neck and arms.\nWe left him to his itchy troubles and left the scene.
   PL: “Szkoda. Nigdy się nią nie zajmowałem, ale nie ma wyjścia, muszę wejść sam.”\n\nPracownik wszedł do środka, a po wyjściu bez przerwy drapał się po szyi i rękach.\nZostawiliśmy go tak i odeszliśmy.

## Wydarzenie interaktywne [971097]: Singing Machine Gift Options (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

660. [Wydarzenie [971097] — nazwa] 노래하는 기계 기프트 선택지
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].name
   limit: do 40 znaków
   EN: Singing Machine Gift Options
   PL: Śpiewająca Maszyna: wybór Gifta
661. [Wydarzenie [971097] — opis] 격리실 안쪽에서 누군가 우는 소리가 들린다.\n그곳에는 직원들과 다른 옷을 입은 수상한 자가 있었다.\n그자는 나와 수감자의 존재를 눈치채더니, 돌연 환하게 웃는 표정으로 다가왔다.\n\n"제, 제 악기를 완벽한 음으로 조율해야하는데, 도와줄 사람이 없어."\n"너희… 음악 좋아해? 도와주면 내가 가진 악기 중에 하나를 줄게."\n"어, 어때?"
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's someone crying inside the containment unit.\nWe peered inside to find a suspicious figure, wearing an outfit that stood out from those of the employees.\nNoticing our presence, he suddenly approached us, beaming.\n\n"I-I have to tune my instrument to perfect accuracy, but I don't have anyone to help me."\n"Do you... like music? Help me, and I'll give you one of my instruments."\n"H-how about it? Deal?"
   PL: Z wnętrza izolatki dobiega czyjś płacz.\nJest tam podejrzany typ w innym stroju niż pracownicy.\nZauważywszy mnie i Grzeszników, nagle podszedł z promiennym uśmiechem.\n\n“M-muszę nastroić swój instrument idealnie, a nie mam nikogo do pomocy.”\n“Lubicie… muzykę? Jak mi pomożecie, dam wam jeden z moich instrumentów.”\n“C-co wy na to?”
662. [Wydarzenie [971097] — opcja 1 — opcja wyboru] 도와주고 기타를 가져가기로 한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#0].message
   limit: do 120 znaków
   EN: Agree to help, and ask for a guitar.
   PL: Pomóc i wziąć gitarę.
663. [Wydarzenie [971097] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#0].messageDesc
   limit: do 120 znaków
   EN: Wrath & Lust Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Krwawienie)
664. [Wydarzenie [971097] — opcja 2 — opcja wyboru] 도와주고 베이스를 가져가기로 한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#1].message
   limit: do 120 znaków
   EN: Agree to help, and ask for a bass guitar.
   PL: Pomóc i wziąć bas.
665. [Wydarzenie [971097] — opcja 2 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#1].messageDesc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Wydarzenie [971097] — opcja 3 — opcja wyboru] 도와주지 않는다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#2].message
   limit: do 120 znaków
   EN: Refuse to help.
   PL: Nie pomagać.
667. [Wydarzenie [971097] — opcja 3 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#2].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Wydarzenie [971097] — opcja 3 — wariant 1 — rezultat wyboru] "…안 돼. 다시 그 완벽하고 아름다운 노래를 듣지 않으면…"\n"내, 내 손으로 그걸 다시 연주해야해. 악기를 조율할 수 없으면 어떻게 하지?"\n\n수상한 자의 흉흉한 눈빛이 수감자들을 향한다.\n좋지 않은 예감에 격리실에서 도망쳤다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#2].result[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... No. I have to... I have to hear its flawless, wondrous song again. If I can't..."\n"I-I have to play that music again with my own hands. How can I do that if I can't tune the instruments myself?"\n\nHe flicks his gaze toward the Sinners, madness clear in his eyes.\nUnsettled, we quickly distanced ourselves from the containment unit.
   PL: “…Nie. Jeśli znów nie usłyszę tej doskonałej, pięknej pieśni…”\n“M-muszę zagrać ją znowu własnymi rękami. A co, jeśli nie zdołam nastroić instrumentu?”\n\nZłowrogie spojrzenie podejrzanego typu zwraca się ku Grzesznikom.\nZ niedobrym przeczuciem uciekliśmy z izolatki.

## Wydarzenie interaktywne [971098]: Singing Machine Gift Option 2 - Harmony Guitar (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

669. [Wydarzenie [971098] — nazwa] 노래하는 기계 기프트 2차 선택지 - 하모니 기타를 획득한 경우
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].name
   limit: do 70 znaków
   EN: Singing Machine Gift Option 2 - Harmony Guitar
   PL: Śpiewająca Maszyna, drugi wybór: z Gitarą Harmony
670. [Wydarzenie [971098] — opis] 조율이 끝났는지, 악기의 음색이 더 좋아졌다.\n받은 악기를 확인해보니, 앞으로 많은 도움이 될 것 같았다.\n남은 악기도 받을 수 있는 방법이 없을지 물어봤다.\n\n"아, 안 돼. 그러면 아름다운 노래를 들을 수 없어."\n"…노래를 내가 만족할만큼 더 들려줘. 그, 그러면 악기를 줄게."
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The instrument sounds much better, finally tuned correctly.\nUpon reviewing the instrument he gave us, it was clear that it would be of much help to us going forward.\nWe asked if there was any way we could get more instruments out of him.\n\n"N-no. I can't hear its beautiful music anymore."\n"... Keep playing the music, until I feel satisfied. T-then I'll hand you an extra instrument."
   PL: Strojenie chyba się skończyło, bo instrument brzmi teraz lepiej.\nGdy obejrzeliśmy otrzymany instrument, okazało się, że może się nam bardzo przydać.\nZapytaliśmy, czy dałoby się dostać także drugi.\n\n“N-nie da się. Wtedy nie usłyszę pięknej pieśni.”\n“…Daj mi posłuchać pieśni, aż będę zadowolony. W-wtedy dam wam instrument.”
671. [Wydarzenie [971098] — opcja 1 — opcja wyboru] 제안을 수락한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].options[#0].message
   limit: do 120 znaków
   EN: Accept the deal.
   PL: Przyjąć propozycję.
672. [Wydarzenie [971098] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].options[#0].messageDesc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Wydarzenie [971098] — opcja 2 — opcja wyboru] 만족하고 떠난다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].options[#1].message
   limit: do 120 znaków
   EN: Leave. We're satisfied.
   PL: Poprzestać na tym i odejść.
674. [Wydarzenie [971098] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Wydarzenie [971098] — opcja 2 — wariant 1 — rezultat wyboru] "당분간 좋은 노래를 연주할 수 있을 것 같아. 고마워."\n\n들려오는 음악 소리를 뒤로 한 채 격리실을 떠났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971098].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "With this, I should be able to play plenty of good music for a while. Thank you."\n\nWe left, the sound of music growing faint as we walked away from the containment chamber.
   PL: “Przez jakiś czas chyba będę mógł grać piękną muzykę. Dzięki.”\n\nZostawiwszy za sobą dźwięki muzyki, opuściliśmy izolatkę.

## Wydarzenie interaktywne [971099]: Singing Machine Gift Option 2 - Self-playing Bass (ActionEvents-walpu8)
- plik gry: `ActionEvents-walpu8.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

676. [Wydarzenie [971099] — nazwa] 노래하는 기계 기프트 2차 선택지 - 저절로 울리는 베이스를 획득한 경우
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].name
   limit: do 70 znaków
   EN: Singing Machine Gift Option 2 - Self-playing Bass
   PL: Śpiewająca Maszyna, drugi wybór: z Samograjem Basowym
677. [Wydarzenie [971099] — opis] 조율이 끝났는지, 악기의 음색이 더 좋아졌다.\n받은 악기를 확인해보니, 앞으로 많은 도움이 될 것 같았다.\n남은 악기도 받을 수 있는 방법이 없을지 물어봤다.\n\n"아, 안 돼. 그러면 아름다운 노래를 들을 수 없어."\n"…노래를 내가 만족할만큼 더 들려줘. 그, 그러면 악기를 줄게."
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The instrument sounds much better, finally tuned correctly.\nUpon reviewing the instrument he gave us, it was clear that it would be of much help to us going forward.\nWe asked if there was any way we could get more instruments out of them.\n\n"N-no. I can't hear its beautiful music anymore."\n"... Keep playing the music, until I feel satisfied. T-then I'll hand you an extra instrument."
   PL: Strojenie chyba się skończyło, bo instrument brzmi teraz lepiej.\nGdy obejrzeliśmy otrzymany instrument, okazało się, że może się nam bardzo przydać.\nZapytaliśmy, czy dałoby się dostać także drugi.\n\n“N-nie da się. Wtedy nie usłyszę pięknej pieśni.”\n“…Daj mi posłuchać pieśni, aż będę zadowolony. W-wtedy dam wam instrument.”
678. [Wydarzenie [971099] — opcja 1 — opcja wyboru] 제안을 수락한다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].options[#0].message
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Wydarzenie [971099] — opcja 1 — podpowiedź efektu] 분노 · 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].options[#0].messageDesc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Wydarzenie [971099] — opcja 2 — opcja wyboru] 만족하고 떠난다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].options[#1].message
   (powtórzenie elementu 673 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Wydarzenie [971099] — opcja 2 — podpowiedź efektu] 별도 효과 없음
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].options[#1].messageDesc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Wydarzenie [971099] — opcja 2 — wariant 1 — rezultat wyboru] "당분간 좋은 노래를 연주할 수 있을 것 같아. 고마워."\n\n들려오는 음악 소리를 뒤로 한 채 격리실을 떠났다.
   źródło: ActionEvents-walpu8.json :: dataList[id=971099].options[#1].result[#0]
   (powtórzenie elementu 675 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [101001]: Human Offering (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

683. [Wydarzenie [101001] — nazwa] 사람이라는 제물
   źródło: ActionEvents.json :: dataList[id=101001].name
   limit: do 40 znaków
   EN: Human Offering
   PL: Człowiek na ofiarę
684. [Wydarzenie [101001] — podopis] 저 멀리 토우들이 보인다.
   źródło: ActionEvents.json :: dataList[id=101001].subDesc
   limit: do 120 znaków
   EN: You see clay dolls in the distance.
   PL: W oddali widać gliniane lalki.
685. [Wydarzenie [101001] — opis] 토우들이 무언가를 찾고 있는 듯 시체를 뒤지고 있다.\n제물을 바치라는 외침이 끊이지 않는다.\n그들의 모습은 당장이라도 우리를 덮칠 것 만 같다.\n\n마침, 근처에 숨을 헐떡이며 죽어가는 사람이 보인다.\n이 사람을 제물로 바칠까?\n아니면…
   źródło: ActionEvents.json :: dataList[id=101001].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They’re rummaging through corpses, looking for something.\nRelentless demands for an offering ring in the ears.\nThey look like they might jump us at any second.\n\nYou see a dying person nearby, gasping for air.\nShould you offer this person up?\nOr…
   PL: Gliniane lalki przetrząsają zwłoki, jakby czegoś szukały.\nBez ustanku rozlega się wołanie o ofiarę.\nWyglądają, jakby w każdej chwili mogły się na nas rzucić.\n\nNieopodal leży konający człowiek, z trudem łapie oddech.\nZłożyć go w ofierze?\nA może…
686. [Wydarzenie [101001] — opcja 1 — opcja wyboru] 바친다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#0].message
   limit: do 120 znaków
   EN: Offer the person.
   PL: Złożyć w ofierze.
687. [Wydarzenie [101001] — opcja 1 — podpowiedź efektu] 모든 아군 정신력 감소. E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101001].options[#0].messageDesc
   limit: do 120 znaków
   EN: All allies lose SP. Gain an E.G.O Gift.
   PL: Poczytalność wszystkich sojuszników spada. Otrzymujesz E.G.O Gift
688. [Wydarzenie [101001] — opcja 1 — wariant 1 — rezultat wyboru] 만족한 토우들은 시체가 되어가는 사람을 들쳐 메고 어디론 가로 사라졌다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#0].result[#0]
   limit: do 120 znaków
   EN: Satisfied, the clay dolls carried the corpse-to-be off into the distance.
   PL: Zadowolone gliniane lalki zarzuciły sobie na plecy konającego i zniknęły gdzieś w oddali.
689. [Wydarzenie [101001] — opcja 2 — opcja wyboru] 바치지 않는다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#1].message
   limit: do 120 znaków
   EN: Don’t offer the person.
   PL: Nie składać ofiary.
690. [Wydarzenie [101001] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 더욱 강한 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101001].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter. Win to gain a stronger E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz silniejszy E.G.O Gift
691. [Wydarzenie [101001] — opcja 2 — wariant 1 — rezultat wyboru] 아무런 행동을 하지 않자, 분노한 토우들이 덮쳐 들었다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#1].result[#0]
   limit: do 120 znaków
   EN: Angered by your inaction, the clay dolls attacked you.
   PL: Gdy nic nie zrobiliśmy, rozgniewane gliniane lalki rzuciły się na nas.
692. [Wydarzenie [101001] — opcja 3 — opcja wyboru] 수감자를 바친다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#2].message
   limit: do 120 znaków
   EN: Offer a Sinner.
   PL: Złożyć w ofierze Grzesznika.
693. [Wydarzenie [101001] — opcja 3 — podpowiedź efektu] ......
   źródło: ActionEvents.json :: dataList[id=101001].options[#2].messageDesc
   limit: do 120 znaków
   EN: ……
   PL: …
694. [Wydarzenie [101001] — opcja 3 — wariant 1 — rezultat wyboru] '관리자, 미쳤어?'\n\n수감자들이 분노하며 따진다.
   źródło: ActionEvents.json :: dataList[id=101001].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Are your screws loose, Manager?”\n\nThe Sinners seem upset by your decision.
   PL: “Kierowniku, odbiło ci?”\n\nGrzesznicy z oburzeniem żądają wyjaśnień.

## Wydarzenie interaktywne [10100101]: Human Offering (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

695. [Wydarzenie [10100101] — nazwa] 사람이라는 제물
   źródło: ActionEvents.json :: dataList[id=10100101].name
   (powtórzenie elementu 683 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Wydarzenie [10100101] — podopis] 저 멀리 토우들이 보인다.
   źródło: ActionEvents.json :: dataList[id=10100101].subDesc
   (powtórzenie elementu 684 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Wydarzenie [10100101] — opis] 수감자는 바칠 수 없을 것 같다.\n\n역시 죽어가는 사람을 제물로 바칠까?\n아니면…
   źródło: ActionEvents.json :: dataList[id=10100101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looks like the Sinners are out of the question.\n\nShould you offer up this dying person?\nOr…
   PL: Grzeszników chyba nie da się złożyć w ofierze.\n\nZłożyć więc w ofierze konającego?\nA może…
698. [Wydarzenie [10100101] — opcja 1 — opcja wyboru] 바친다.
   źródło: ActionEvents.json :: dataList[id=10100101].options[#0].message
   (powtórzenie elementu 686 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Wydarzenie [10100101] — opcja 1 — podpowiedź efektu] 모든 아군 정신력 감소. E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10100101].options[#0].messageDesc
   (powtórzenie elementu 687 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Wydarzenie [10100101] — opcja 1 — wariant 1 — rezultat wyboru] 만족한 토우들은 시체가 되어가는 사람을 들쳐 메고 어디론 가로 사라졌다.
   źródło: ActionEvents.json :: dataList[id=10100101].options[#0].result[#0]
   (powtórzenie elementu 688 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Wydarzenie [10100101] — opcja 2 — opcja wyboru] 바치지 않는다.
   źródło: ActionEvents.json :: dataList[id=10100101].options[#1].message
   (powtórzenie elementu 689 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [Wydarzenie [10100101] — opcja 2 — podpowiedź efektu] 전투 발생. 승리 시 더욱 강한 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10100101].options[#1].messageDesc
   (powtórzenie elementu 690 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Wydarzenie [10100101] — opcja 2 — wariant 1 — rezultat wyboru] 아무런 행동을 하지 않자, 분노한 토우들이 덮쳐 들었다.
   źródło: ActionEvents.json :: dataList[id=10100101].options[#1].result[#0]
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [101002]: Eternal Rest (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

704. [Wydarzenie [101002] — nazwa] 영원한 해방
   źródło: ActionEvents.json :: dataList[id=101002].name
   limit: do 40 znaków
   EN: Eternal Rest
   PL: Wieczne wyzwolenie
705. [Wydarzenie [101002] — opis] 어디선가 기어 들어가는 소리가 들려온다.\n\n도와주세요...\n\n소리를 따라가 볼까? 아니면…
   źródło: ActionEvents.json :: dataList[id=101002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You hear a faint voice.\n\n“Please, help…”\n\nDo you follow the sound? Or…
   PL: Skądś dobiega słabnący głos.\n\nPomocy…\n\nPójść za głosem? A może…
706. [Wydarzenie [101002] — opcja 1 — opcja wyboru] 소리가 들리는 곳으로 가본다.
   źródło: ActionEvents.json :: dataList[id=101002].options[#0].message
   limit: do 120 znaków
   EN: Check out the source of the voice.
   PL: Pójść tam, skąd dobiega głos.
707. [Wydarzenie [101002] — opcja 1 — podpowiedź efektu] 오만 판정 진행. 판정 진행 후 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101002].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Pride check. Gain an E.G.O Gift.
   PL: Test (Pycha). Po teście otrzymujesz E.G.O Gift
708. [Wydarzenie [101002] — opcja 1 — wariant 1 — rezultat wyboru] 군인 한 명이 폭발한 잔해에 깔려서 신음 하고 있다.\n\n"제발 죽여주세요… 너무 아파요."\n\n이자를 그냥 두고 갈 수는 없을 것 같다.\n어떤 수감자가 그에게 안식을 전해줄 수 있을까?
   źródło: ActionEvents.json :: dataList[id=101002].options[#0].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A soldier was crushed under rubble, gasping in agony.\n\n“Please just kill me… It hurts too much.”\n\nYou can’t ignore this person.\nWho will be ordered to bring this soldier to peace?
   PL: Przygnieciony gruzem po wybuchu żołnierz jęczy z bólu.\n\n“Błagam, zabijcie mnie… Tak bardzo boli.”\n\nNie możemy go tak po prostu zostawić.\nKtóry z Grzeszników da mu ukojenie?
709. [Wydarzenie [101002] — opcja 2 — opcja wyboru] 소리를 무시한다.
   źródło: ActionEvents.json :: dataList[id=101002].options[#1].message
   limit: do 120 znaków
   EN: Ignore the voice.
   PL: Zignorować głos.
710. [Wydarzenie [101002] — opcja 2 — wariant 1 — rezultat wyboru] 어쩌면 잘못 들었을 수도 있다.\n바람 소리가 사람의 목소리와 비슷하게 들리는 건 꽤 흔한 일이다.\n\n우리는 발걸음을 재촉하기로 했다.
   źródło: ActionEvents.json :: dataList[id=101002].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It could just have been your senses playing tricks on you.\nIt’s not uncommon for howling wind to be mistaken for a human voice.\n\nYou decided to hurry along.
   PL: Może tylko się przesłyszeliśmy.\nWycie wiatru często brzmi jak ludzki głos.\n\nPostanowiliśmy przyspieszyć kroku.

## Wydarzenie interaktywne [101003]: An Encounter with the Unbearable (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

711. [Wydarzenie [101003] — nazwa] 참을 수 없는 존재와의 만남
   źródło: ActionEvents.json :: dataList[id=101003].name
   limit: do 50 znaków
   EN: An Encounter with the Unbearable
   PL: Spotkanie z czymś nie do zniesienia
712. [Wydarzenie [101003] — podopis] 바스락 소리가 귀를 긁는다.
   źródło: ActionEvents.json :: dataList[id=101003].subDesc
   limit: do 120 znaków
   EN: Crunching sounds jar on your nerves.
   PL: Chrobot drapie po uszach.
713. [Wydarzenie [101003] — opis] 좁은 골목을 지나가던 중 바퀴벌레들이 우르르 튀어나왔다.\n바삭바삭 거리는 소리와 모습이 헛구역질을 불러일으킨다.\n\n이것을 피해서 지나가야 할까? 아니면…
   źródło: ActionEvents.json :: dataList[id=101003].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While traversing a narrow passage, a swarm of cockroaches crawled into the way.\nThe rustling visage is almost revolting.\n\nDo you walk past them? Or…
   PL: Gdy przechodziliśmy wąskim zaułkiem, wysypało się na nas mrowie karaluchów.\nOd tego chrzęstu i widoku zbiera się na wymioty.\n\nPrześlizgnąć się obok nich? A może…
714. [Wydarzenie [101003] — opcja 1 — opcja wyboru] 너무나 징그럽지만 무슨 일이 일어날지 모르니 조심스럽게 지나간다.
   źródło: ActionEvents.json :: dataList[id=101003].options[#0].message
   limit: do 120 znaków
   EN: Carefully move past the gross swarm.
   PL: Choć to obrzydliwe, przejść ostrożnie, bo nie wiadomo, co się stanie.
715. [Wydarzenie [101003] — opcja 1 — podpowiedź efektu] 모든 아군 정신력 감소.
   źródło: ActionEvents.json :: dataList[id=101003].options[#0].messageDesc
   limit: do 120 znaków
   EN: All allies lose SP
   PL: Poczytalność wszystkich sojuszników spada.
716. [Wydarzenie [101003] — opcja 1 — wariant 1 — rezultat wyboru] '으으윽… 다리에 타고 올라왔어!'\n\n모두가 무사히 골목을 지나왔지만, 불쾌한 표정을 숨기지 못하고 있다.\n정신적으로 지친 듯 하다.
   źródło: ActionEvents.json :: dataList[id=101003].options[#0].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Ewwww… One got on my leg!”\n\nEveryone managed to get through the passage, but their disgust is clearly visible.\nThey seem fatigued by the experience.
   PL: “Fuuuj… wlazł mi na nogę!”\n\nWszyscy przeszli przez zaułek cali, ale nikt nie ukrywa obrzydzenia.\nWyglądają na wyczerpanych psychicznie.
717. [Wydarzenie [101003] — opcja 2 — opcja wyboru] 참을 수 없다. 수감자와 함께 바퀴벌레를 마구 밟는다.
   źródło: ActionEvents.json :: dataList[id=101003].options[#1].message
   limit: do 120 znaków
   EN: Enough is enough. Crush the cockroaches with the Sinners.
   PL: Dość tego. Rozdeptywać karaluchy razem z Grzesznikami.
718. [Wydarzenie [101003] — opcja 2 — podpowiedź efektu] 그레고르 정신력 크게 감소. 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101003].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gregor loses a lot of SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Poczytalność Gregora mocno spada. Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift
719. [Wydarzenie [101003] — opcja 2 — wariant 1 — rezultat wyboru] '쯧...'\n\n그레고르가 불편한 듯 고개를 돌렸다.\n그러자 분노한 벌레 군인들이 덤벼들었다.
   źródło: ActionEvents.json :: dataList[id=101003].options[#1].result[#0]
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Tsk…”\n\nGregor turned away from the carnage, discontent.\nSoon after, a crowd of angry bug-soldiers came charging for us.
   PL: “Tsk…”\n\nGregor z niesmakiem odwrócił głowę.\nWtedy rzucili się na nas rozwścieczeni żołnierze-robaki.

## Wydarzenie interaktywne [102001]: Suspiciously Sparkly Vending Machine (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

720. [Wydarzenie [102001] — nazwa] 수상하게 반짝거리는 자판기
   źródło: ActionEvents.json :: dataList[id=102001].name
   limit: do 50 znaków
   EN: Suspiciously Sparkly Vending Machine
   PL: Podejrzanie błyszczący automat
721. [Wydarzenie [102001] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=102001].subDesc
   limit: do 120 znaków
   EN: subDesc가 뭘까?
   PL: Czym jest subDesc?
722. [Wydarzenie [102001] — opis] 공장의 한 가운데, 큼지막한 버튼이 붙어 있는 자판기가 있다.\n\n알록달록하고 귀여운 모양의 버튼…\n마치 누르지 않으면 안될 것만 같은 기분이 든다.\n\n어떤 버튼을 눌러볼까?
   źródło: ActionEvents.json :: dataList[id=102001].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the middle of the factory, you find a vending machine with large buttons.\n\nThey’re colorful and fancy…\nYou feel a strong compulsion to press them.\n\nWhich one will you press?
   PL: Pośrodku fabryki stoi automat z wielkimi przyciskami.\n\nKolorowe, uroczo wyglądające przyciski…\nMam wrażenie, że po prostu muszę je wcisnąć.\n\nKtóry przycisk nacisnąć?
723. [Wydarzenie [102001] — opcja 1 — opcja wyboru] 주먹이 그려진 빨간 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#0].message
   limit: do 120 znaków
   EN: Press the red button with a fist icon.
   PL: Nacisnąć czerwony przycisk z pięścią.
724. [Wydarzenie [102001] — opcja 1 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102001].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift
   PL: Otrzymujesz E.G.O Gift
725. [Wydarzenie [102001] — opcja 1 — wariant 1 — rezultat wyboru] '축하! 축하!'\n\n달카당 거리며 배출구에 무언가가 떨어졌다.\n\n장난감 주먹인 것 같다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Congrats! Congrats!”\n\nSomething rumbled down the chute.\n\nIt appears to be a toy fist.
   PL: “Gratulacje! Gratulacje!”\n\nCoś z grzechotem spadło do podajnika.\n\nTo chyba zabawkowa pięść.
726. [Wydarzenie [102001] — opcja 2 — opcja wyboru] 발이 그려진 노랑 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#1].message
   limit: do 120 znaków
   EN: Press the yellow button with a foot icon.
   PL: Nacisnąć żółty przycisk ze stopą.
727. [Wydarzenie [102001] — opcja 2 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102001].options[#1].messageDesc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Wydarzenie [102001] — opcja 2 — wariant 1 — rezultat wyboru] '축하! 축하!'\n\n달카당 거리며 배출구에 무언가가 떨어졌다.\n\n장난감 발인 것 같다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Congrats! Congrats!”\n\nSomething rumbled down the chute.\n\nIt appears to be a toy foot.
   PL: “Gratulacje! Gratulacje!”\n\nCoś z grzechotem spadło do podajnika.\n\nTo chyba zabawkowa stopa.
729. [Wydarzenie [102001] — opcja 3 — opcja wyboru] 하트가 그려진 초록 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#2].message
   limit: do 120 znaków
   EN: Press the green button with a heart icon.
   PL: Nacisnąć zielony przycisk z serduszkiem.
730. [Wydarzenie [102001] — opcja 3 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102001].options[#2].messageDesc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Wydarzenie [102001] — opcja 3 — wariant 1 — rezultat wyboru] '축하! 축하!'\n\n달카당 거리며 배출구에 무언가가 떨어졌다.\n\n장난감 나사인 것 같다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Congrats! Congrats!”\n\nSomething rumbled down the chute.\n\nIt appears to be a toy screw.
   PL: “Gratulacje! Gratulacje!”\n\nCoś z grzechotem spadło do podajnika.\n\nTo chyba zabawkowa śruba.
732. [Wydarzenie [102001] — opcja 4 — opcja wyboru] 모든 버튼을 1번씩 다 누른다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#3].message
   limit: do 120 znaków
   EN: Press all the buttons at once.
   PL: Nacisnąć po kolei każdy przycisk.
733. [Wydarzenie [102001] — opcja 4 — podpowiedź efektu] E.G.O GIFT 3종 획득. 다만...
   źródło: ActionEvents.json :: dataList[id=102001].options[#3].messageDesc
   limit: do 120 znaków
   EN: Gain 3 E.G.O Gifts. But…
   PL: Otrzymujesz 3 różne E.G.O Gift. Ale…
734. [Wydarzenie [102001] — opcja 4 — wariant 1 — rezultat wyboru] '오류 발생! 오류 발생!'\n\n자판기가 갑자기 요란스레 떨어댔다.\n\n'이, 이거 왜 이러는건데?'\n\n'하아, 그러니까 욕심 부리지 말…'\n\n수감자의 말이 채 끝나기도 전에, 기계는 무수한 장난감 부품들을 뱉어내며 폭발해버렸다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#3].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Error! Error!”\n\nThe vending machine began to rattle.\n\n“H-Hey, what’s wrong with this thing?”\n\n“Sigh, you should’ve known better than to get gre—”\n\nBefore the Sinner could finish, the machine exploded, spewing a slew of toy parts into the air.
   PL: “Błąd! Błąd!”\n\nAutomat nagle zaczął się głośno trząść.\n\n“C-co mu się stało?”\n\n“Haa, przecież mówiłam, żeby nie być takim chci…”\n\nNim te słowa wybrzmiały do końca, maszyna wybuchła, wypluwając chmarę zabawkowych części.
735. [Wydarzenie [102001] — opcja 5 — opcja wyboru] 버튼을 누르지 않는다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#4].message
   limit: do 120 znaków
   EN: Don’t press anything.
   PL: Nie naciskać żadnego przycisku.
736. [Wydarzenie [102001] — opcja 5 — wariant 1 — rezultat wyboru] 이런 기이한 기운을 뿌리치는 것이 중요하다.\n정체 모를 것을 건드려 봤자, 좋을 일은 없을 것이다.\n\n아무런 행동도 취하지 않고 자판기 앞을 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=102001].options[#4].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You should resist odd impulses like this.\nMeddling with the unknown is surely a bad idea.\n\nYou left the vending machine without touching a thing.
   PL: Trzeba się oprzeć tej dziwnej aurze.\nMajstrowanie przy czymś nieznanym nie wyjdzie nam na dobre.\n\nOdszedłem od automatu, niczego nie dotykając.

## Wydarzenie interaktywne [102002]: Exhilarating Edutainment Featuring Excess Violence! (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

737. [Wydarzenie [102002] — nazwa] 맞으면서 배우는 재미난 게임!
   źródło: ActionEvents.json :: dataList[id=102002].name
   limit: do 70 znaków
   EN: Exhilarating Edutainment Featuring Excess Violence!
   PL: Wesoła gierka, w której uczysz się przez bęcki!
738. [Wydarzenie [102002] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=102002].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Wydarzenie [102002] — opis] 통로를 벗어나자, 그 앞에는 거대한 룰렛과 강화 인간의 무리가 있었다.\n\n'아. 신이. 난다. 재미. 난다.\n더 게임 오브 데. 쓰!'\n\n이해하기 어려운 운율을 가진 말을 연신 읊어대며 이리로 다가온다.\n룰렛으로 게임을 하자는 것 같다. 어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=102002].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Exiting the passage, you see a group of cyborgs gathered around a huge roulette.\n\n“Oh. Highly. Excited. Thoroughly. Amusing.”\n“Da GAME of DE—ATH!”\n\nThey approach you, chanting in strange beats.\nIt looks like they want you to play a game of roulette. What should you do?
   PL: Gdy wyszliśmy z korytarza, przed nami stała ogromna ruletka i gromada wzmocnionych ludzi.\n\n“Ach. Jak. Wesoło. Jak. Radośnie.\nThe Game of Dea. th!”\n\nBez ustanku recytując słowa w niepojętym rytmie, zbliżają się do nas.\nChyba chcą zagrać w ruletkę. Co robić?
740. [Wydarzenie [102002] — opcja 1 — opcja wyboru] 도전한다.
   źródło: ActionEvents.json :: dataList[id=102002].options[#0].message
   limit: do 120 znaków
   EN: Take on the challenge.
   PL: Podjąć wyzwanie.
741. [Wydarzenie [102002] — opcja 1 — podpowiedź efektu] 로쟈의 정신력 회복. 분노, 나태, 우울 판정 진행. 판정 성공 시 모든 아군의 정신력 회복, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102002].options[#0].messageDesc
   limit: do 140 znaków
   EN: Rodion gains SP. Run Wrath, Sloth, and Gloom checks. Pass to heal all allies’ SP and gain an E.G.O Gift.
   PL: Rodion odzyskuje Poczytalność. Test (Gniew · Lenistwo · Przygnębienie). Sukces: wszyscy odzyskują Poczytalność + E.G.O Gift
742. [Wydarzenie [102002] — opcja 1 — wariant 1 — rezultat wyboru] '게임은 내 전문이지!'\n\n로쟈가 의기양양하게 소리치며 앞으로 나섰다.\n묘한 기대와 흥분이 표정에 자리한 모습이다.
   źródło: ActionEvents.json :: dataList[id=102002].options[#0].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You know this is where I shine!”\n\nRodya proudly proclaimed as she stepped forward.\nYou can see a mixture of anticipation and excitement on her face.
   PL: “Gry to moja specjalność!”\n\nRodion triumfalnie wysunęła się naprzód.\nNa jej twarzy malowało się dziwne wyczekiwanie i podniecenie.
743. [Wydarzenie [102002] — opcja 2 — opcja wyboru] 게임은 무슨! 당장 해치운다.
   źródło: ActionEvents.json :: dataList[id=102002].options[#1].message
   limit: do 120 znaków
   EN: Forget games! Crush them in battle.
   PL: Jaka tam gra! Rozprawić się z nimi od razu.
744. [Wydarzenie [102002] — opcja 2 — podpowiedź efektu] 로쟈의 정신력 감소. 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102002].options[#1].messageDesc
   limit: do 120 znaków
   EN: Rodion loses SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Poczytalność Rodion spada. Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift
745. [Wydarzenie [102002] — opcja 2 — wariant 1 — rezultat wyboru] 게임 같은 것을 하고 있을 때가 아니다.\n저 정신 나간 강화 인간 무리를 해치우고 지나가자.\n\n'…쩝.'\n\n로쟈가 입맛을 다시는 소리가 들렸지만, 일일이 돌봐줄 상황은 아니다.
   źródło: ActionEvents.json :: dataList[id=102002].options[#1].result[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is not the time for gaming of all things.\nLet’s just deal with those crazed cyborgs and move on.\n\n“…Psh.”\n\nRodya smacked her lips in dissatisfaction, but you know you can’t always afford to give every Sinner what they want.
   PL: Nie czas na jakieś gry.\nRozprawmy się z tą bandą stukniętych wzmocnionych ludzi i idźmy dalej.\n\n“…Ech.”\n\nSłyszałem, jak Rodion z żalem cmoka, ale nie ma czasu, żeby każdego niańczyć.

## Wydarzenie interaktywne [102003]: Are You Happy? (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

746. [Wydarzenie [102003] — nazwa] 당신은 행복하십니까?
   źródło: ActionEvents.json :: dataList[id=102003].name
   limit: do 40 znaków
   EN: Are You Happy?
   PL: Czy jest pan szczęśliwy?
747. [Wydarzenie [102003] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=102003].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [Wydarzenie [102003] — opis] 분홍색으로 칠해진 문틀 앞에는, 두껍고 굳게 닫힌 유리문이 있었다.\n그 위에 달린 전광판이 갑작스레 번쩍거리며 질문을 던졌다.\n'당신은 행복하십니까?'\n무어라 답해야 할까.
   źródło: ActionEvents.json :: dataList[id=102003].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A thick glass door stood strongly in the pink frame.\nThe electronic display above suddenly flashed to life, offering a question.\n\n“Are you happy?”\n\nWhat will be your answer?
   PL: Za framugą pomalowaną na różowo były grube, szczelnie zamknięte szklane drzwi.\nWiszący nad nimi wyświetlacz nagle rozbłysnął i zadał pytanie.\n“Czy jest pan szczęśliwy?”\nCo odpowiedzieć?
749. [Wydarzenie [102003] — opcja 1 — opcja wyboru] 행복하다.
   źródło: ActionEvents.json :: dataList[id=102003].options[#0].message
   limit: do 120 znaków
   EN: I sure am.
   PL: Jestem szczęśliwy.
750. [Wydarzenie [102003] — opcja 1 — wariant 1 — rezultat wyboru] '훌륭하네요!'\n\n전광판이 초록색으로 번쩍거리더니, 문이 덜컥하고 열렸다.\n그대로 지나가면 될 것 같다.
   źródło: ActionEvents.json :: dataList[id=102003].options[#0].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “How wonderful!”\n\nThe display emitted a green flash, and the door opened for us.\nLooks like we can proceed.
   PL: “Wspaniale!”\n\nWyświetlacz rozbłysnął na zielono, a drzwi otworzyły się ze szczękiem.\nChyba można przejść.
751. [Wydarzenie [102003] — opcja 2 — opcja wyboru] 아니다.
   źródło: ActionEvents.json :: dataList[id=102003].options[#1].message
   limit: do 120 znaków
   EN: I’m not.
   PL: Nie jestem.

## Wydarzenie interaktywne [10200301]: Are You Happy? 2 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

752. [Wydarzenie [10200301] — nazwa] 당신은 행복하십니까?2
   źródło: ActionEvents.json :: dataList[id=10200301].name
   limit: do 40 znaków
   EN: Are You Happy? 2
   PL: Czy jest pan szczęśliwy? 2
753. [Wydarzenie [10200301] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10200301].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Wydarzenie [10200301] — opis] '당신을 행복한 곳으로 데려다 줄 분홍신이 있습니다.'\n\n전광판이 붉게 번쩍이며 말했다.\n\n'신어보시겠습니까?'
   źródło: ActionEvents.json :: dataList[id=10200301].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “There’s a pair of pink shoes that can bring you to happiness.”\n\nThe display glowed red.\n\n“Would you like to try them on?”
   PL: “Oto różowe trzewiki, które zaprowadzą pana do szczęścia.”\n\nWyświetlacz rozbłysnął na czerwono.\n\n“Zechce pan przymierzyć?”
755. [Wydarzenie [10200301] — opcja 1 — opcja wyboru] 신는다.
   źródło: ActionEvents.json :: dataList[id=10200301].options[#0].message
   limit: do 120 znaków
   EN: Try the shoes on.
   PL: Założyć trzewiki.
756. [Wydarzenie [10200301] — opcja 1 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10200301].options[#0].messageDesc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [Wydarzenie [10200301] — opcja 1 — wariant 1 — rezultat wyboru] 유리문이 열리자, 그 안에 분홍빛 구두가 놓여 있었다.\n\n구두를 신자, 다리부터 리본이 휘감아 올라오는 것을 느낄 수 있었다.\n온몸이 조여오지만, 그 감각이 나쁘지는 않다.\n\n어디로든 갈 수 있을 것만 같은… 그런 기분.
   źródło: ActionEvents.json :: dataList[id=10200301].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The glass door opened, revealing said pair of pink shoes.\n\nWhen you put them on, you could feel strands of ribbons wrap around your legs.\nThey’re tightening around your body, but it’s not an unpleasant feeling.\n\nYou feel as though you can now go… anywhere.
   PL: Gdy szklane drzwi się otworzyły, w środku leżały różowe trzewiki.\n\nKiedy je włożyłem, poczułem, jak od stóp w górę oplatają mnie wstążki.\nŚciskają całe ciało, ale to uczucie nie jest nieprzyjemne.\n\nJakbym mógł pójść… dokądkolwiek.
758. [Wydarzenie [10200301] — opcja 2 — opcja wyboru] 신지 않는다.
   źródło: ActionEvents.json :: dataList[id=10200301].options[#1].message
   limit: do 120 znaków
   EN: Don’t wear the shoes.
   PL: Nie zakładać.
759. [Wydarzenie [10200301] — opcja 2 — podpowiedź efektu] 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10200301].options[#1].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter.
   PL: Rozpoczyna się walka.
760. [Wydarzenie [10200301] — opcja 2 — wariant 1 — rezultat wyboru] '분홍신의 멋짐을 피하지 마세요!'\n\n불길한 기분이 들어 뒷걸음질을 치자, 문 안쪽의 불빛이 덜컹, 하고 꺼졌다.\n\n'그것은 당신을 원하는 곳으로 데려다 줄 겁니다!'\n\n전광판이 미친 듯이 반짝거리고,\n분홍 리본에 휘감긴 사람들이 문 뒤에서 흐느적거리며 걸어 나왔다.
   źródło: ActionEvents.json :: dataList[id=10200301].options[#1].result[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Don’t shy away from the majesty of the pink shoes!”\n\nThe light over the shoes shut off as you backed away.\n\n“They will take you wherever you want to go!”\n\nThe display began to flicker frantically,\nand a group of people wrapped in pink ribbons shambled through the door.
   PL: “Proszę nie uciekać przed urokiem różowych trzewików!”\n\nGdy z niedobrym przeczuciem się cofnąłem, światło za drzwiami zgasło z trzaskiem.\n\n“Zaprowadzą pana, dokąd pan zechce!”\n\nWyświetlacz zamigotał jak oszalały,\na zza drzwi chwiejnym krokiem wyszli ludzie oplecieni różowymi wstążkami.

## Wydarzenie interaktywne [10301]: An Old Room with a Clockwork Mechanism (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

761. [Wydarzenie [10301] — nazwa] 기계 태엽 장치가 놓인 허름한 방
   źródło: ActionEvents.json :: dataList[id=10301].name
   limit: do 60 znaków
   EN: An Old Room with a Clockwork Mechanism
   PL: Nędzna izba z mechanizmem zegarowym
762. [Wydarzenie [10301] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10301].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Wydarzenie [10301] — opis] 허름한 방 안에는 기계장치가 놓여 있었다.\n이리저리 크고 작은 태엽이 달려있는 장치의 정중앙에는, 크고 길다란 레버가 달려있었다.\n굉장히, 당겨보고 싶은, 생각이, 든다.\n\n어떻게 할까.
   źródło: ActionEvents.json :: dataList[id=10301].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There’s a machine in this dilapidated room.\nA long, bulky lever is at the center of the machine adorned with springs.\n\nThe urge… to pull it… is growing… stronger… and stronger.\n\nWhat will you do?
   PL: W nędznej izbie stało urządzenie.\nPośrodku maszynerii, obwieszonej sprężynami dużymi i małymi, sterczała wielka, długa dźwignia.\nStrasznie, mam, ochotę, ją, pociągnąć.\n\nCo robić?
764. [Wydarzenie [10301] — opcja 1 — opcja wyboru] 기계 장치를 조작한다.
   źródło: ActionEvents.json :: dataList[id=10301].options[#0].message
   limit: do 120 znaków
   EN: Use the machine.
   PL: Uruchomić urządzenie.
765. [Wydarzenie [10301] — opcja 1 — podpowiedź efektu] 50% 확률로 이로운 효과 또는 부정적 효과를 얻음
   źródło: ActionEvents.json :: dataList[id=10301].options[#0].messageDesc
   limit: do 120 znaków
   EN: 50% chance for a positive effect; 50% chance for a negative effect
   PL: 50% szansy na korzystny albo niekorzystny efekt
766. [Wydarzenie [10301] — opcja 2 — opcja wyboru] 방을 떠난다.
   źródło: ActionEvents.json :: dataList[id=10301].options[#1].message
   limit: do 120 znaków
   EN: Leave the room.
   PL: Opuścić izbę.
767. [Wydarzenie [10301] — opcja 2 — wariant 1 — rezultat wyboru] 나는 아이도 아닐 뿐더러, 충동을 참을 정도의 인내심도 갖고 있다.\n눈 앞의 유혹을 있는 그대로만 받아들이는 건 좋지 않다.\n\n'그래, 잘 생각했어.'\n\n수감자들과 함께 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10301].options[#1].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You’re not a child anymore. You can resist simple impulses like this.\nIt’s never a good idea to fall for temptation without a second thought.\n\n“Yeah, good thinking.”\n\nYou and the Sinners left the room.
   PL: Nie jestem dzieckiem, a do tego mam dość cierpliwości, by oprzeć się zachciance.\nNie warto bezmyślnie ulegać pokusie tylko dlatego, że jest pod ręką.\n\n“No, dobrze pomyślane.”\n\nWyszedłem z izby razem z Grzesznikami.

## Wydarzenie interaktywne [1030101]: An Old Room with a Clockwork Mechanism (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

768. [Wydarzenie [1030101] — nazwa] 기계 태엽 장치가 놓인 허름한 방
   źródło: ActionEvents.json :: dataList[id=1030101].name
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [Wydarzenie [1030101] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=1030101].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Wydarzenie [1030101] — opis] 생각을 행동으로 옮기는 것은 마시멜로 앞의 어린 아이처럼 충동적이고 달콤한 일이다.\n\n레버를 힘차게 아래로 당기자, 짜그락거리는 소리가 함께 딸려 들려온다.\n느릿하게, 또는 빠르게 태엽들이 움직이기 시작한다.\n어떤 것은 시계 방향, 또 어떤 것은 시계 반대 방향.\n\n점점 움직임이 사나워지는 것만 같은 장치를 쳐다보며, 가슴이 졸아 드는 듯한 감각을 느꼈다.
   źródło: ActionEvents.json :: dataList[id=1030101].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Putting a spontaneous thought into action is as impulsive and uninhibited as a child reaching for off-limits marshmallows.\n\nWhen you pull down the lever, a clack follows soon after.\nThe springs begin to turn, some slow, some quick.\nSome clockwise, others counter-clockwise.\n\nWatching the machine’s rumble grow wilder, you feel anxious.
   PL: Zamienić myśl w czyn to rzecz impulsywna i słodka - jak dla dziecka postawionego przed marshmallowem.\n\nGdy z całej siły ściągam dźwignię w dół, rozlega się chrzęst.\nSprężyny, jedne wolno, inne szybko, zaczynają się obracać.\nJedne zgodnie z ruchem wskazówek zegara, inne przeciwnie.\n\nPatrząc na urządzenie, które pracuje coraz gwałtowniej, czuję, jak ściska mi się serce.
771. [Wydarzenie [1030101] — opcja 1 — opcja wyboru] 레버를 당긴다.
   źródło: ActionEvents.json :: dataList[id=1030101].options[#0].message
   limit: do 120 znaków
   EN: Pull the lever.
   PL: Pociągnąć dźwignię.
772. [Wydarzenie [1030101] — opcja 1 — podpowiedź efektu] 50% 확률로 E.G.O GIFT 획득. 판정 실패 시 체력, 정신력 피해를 받음
   źródło: ActionEvents.json :: dataList[id=1030101].options[#0].messageDesc
   limit: do 120 znaków
   EN: 50% chance to gain an E.G.O Gift. Failure results in HP and SP damage.
   PL: 50% szansy na E.G.O Gift. Porażka: obrażenia HP i Poczytalności
773. [Wydarzenie [1030101] — opcja 1 — wariant 1 — rezultat wyboru] 마침내 장치는 멈췄다.\n\n'어… 이거!'\n\n바닥 한 가운데에서 끼리릭 거리는 소리와 함께 조그마한 나무 상자가 밑에서부터 올라왔다.\n조심스레 그 상자를 열어보니, 횃불 더미가 그 안에 들어있었다.\n\n많은 양은 아니지만, 어두운 곳에서 잠시 나마 위안을 줄 정도는 될 것 같다.\n챙겨서 방을 나서기로 했다.
   źródło: ActionEvents.json :: dataList[id=1030101].options[#0].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The machine stopped at last.\n\n“Huh… Would you look at that!”\n\nA small wooden chest rose from the floor.\nYou carefully open it to find a bundle of torches.\n\nIt’s not much, but they should give you momentary relief in the dark.\nYou take the torches out of the room.
   PL: W końcu urządzenie się zatrzymało.\n\n“O… patrzcie!”\n\nZe zgrzytem, pośrodku podłogi, wysunęła się mała drewniana skrzynka.\nOstrożnie ją otworzyłem: w środku leżała wiązka pochodni.\n\nNiewiele ich, ale w ciemności dadzą choć chwilę otuchy.\nPostanowiłem je zabrać i wyjść z izby.
774. [Wydarzenie [1030101] — opcja 1 — wariant 2 — rezultat wyboru] 마침내 장치는 멈췄다.\n\n'바, 방이?!'\n\n마치 움직임을 대신한다는 듯, 방 전체가 덜걱거리며 떨리기 시작했다.\n이윽고, 천장이 쪼개지듯 열리며 수만 개의 못이 바닥을 향해 떨어졌다.\n\n'밖으로 뛰어!'\n\n'아이씨, 내가 건들지 말랬지!'\n\n수감자들과 함께 다급히 뛰쳐나왔지만, 피해를 피하지는 못한 것 같다.
   źródło: ActionEvents.json :: dataList[id=1030101].options[#0].result[#1]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The machine stopped at last.\n\n“W-What’s happening?!”\n\nIn the machine’s stead, the room now began to tremble and crack.\nA moment later, the ceiling split open, giving way for thousands of nails diving downward.\n\n“Outside, now!”\n\n“Dammit, I told you it was a bad idea to mess with it!”\n\nYou and the Sinners quickly evacuated the room, but not without harm.
   PL: W końcu urządzenie się zatrzymało.\n\n“I-izba?!”\n\nJakby przejmując ruch maszyny, cała izba zaczęła dygotać i trzeszczeć.\nPo chwili sufit rozwarł się, jakby pękł, i na podłogę posypały się dziesiątki tysięcy gwoździ.\n\n“Uciekać!”\n\n“A niech to, przecież było mówione, żeby tego nie ruszać!”\n\nWybiegliśmy w pośpiechu razem z Grzesznikami, ale obrażeń nie udało się uniknąć.

## Wydarzenie interaktywne [10302]: Before a Sealed Door (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

775. [Wydarzenie [10302] — nazwa] 굳게 닫힌 문의 앞에서
   źródło: ActionEvents.json :: dataList[id=10302].name
   limit: do 40 znaków
   EN: Before a Sealed Door
   PL: Przed szczelnie zamkniętymi drzwiami
776. [Wydarzenie [10302] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10302].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Wydarzenie [10302] — opis] 방 안에는 철문이 있었다.\n한 눈에 보아도 부수거나 뚫기는 어려울, 엄청난 두께의 강철이다.\n\n'이렇게 까지 꽁꽁 싸맬 정도면, 뒤에는 어마어마한게 있겠는걸~'\n\n그 말대로, 문 뒤에는 커다란 보상이 숨어 있을지도 모른다.\n어떻게 해야할까?
   źródło: ActionEvents.json :: dataList[id=10302].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A steel door rests on one side of the room.\nIt looks too thick to be easily broken or breached with force.\n\n“There’s gotta be something totally valuable through here if it’s guarded this tight~!”\n\nThe Sinner might be right, treasure might be waiting behind the door.\nWhat should you do?
   PL: W pokoju były stalowe drzwi.\nJuż na pierwszy rzut oka widać, że stal jest tak gruba, że trudno ją rozbić czy przebić.\n\n“Skoro tak to zabezpieczyli, to w środku musi być coś niesamowitego~”\n\nZgodnie z tymi słowami za drzwiami może kryć się sowita nagroda.\nCo robić?
778. [Wydarzenie [10302] — opcja 1 — opcja wyboru] 힘으로 문을 열어본다.
   źródło: ActionEvents.json :: dataList[id=10302].options[#0].message
   limit: do 120 znaków
   EN: Open it with force.
   PL: Otworzyć drzwi siłą.
779. [Wydarzenie [10302] — opcja 1 — podpowiedź efektu] 분노 판정 진행. 판정 성공 시 새로운 길이 맵에 추가됨.
   źródło: ActionEvents.json :: dataList[id=10302].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath check. Pass to open a new path on the map.
   PL: Test (Gniew). Sukces: na mapie pojawia się nowa droga.
780. [Wydarzenie [10302] — opcja 2 — opcja wyboru] 주위를 살펴 다른 방법을 찾아본다.
   źródło: ActionEvents.json :: dataList[id=10302].options[#1].message
   limit: do 120 znaków
   EN: Look around for a solution.
   PL: Rozejrzeć się za innym sposobem.
781. [Wydarzenie [10302] — opcja 2 — podpowiedź efektu] 나태 판정 진행. 판정 성공 시 새로운 길이 맵에 추가됨.
   źródło: ActionEvents.json :: dataList[id=10302].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Sloth check. Pass to open a new path on the map.
   PL: Test (Lenistwo). Sukces: na mapie pojawia się nowa droga.
782. [Wydarzenie [10302] — opcja 3 — opcja wyboru] 방을 떠난다.
   źródło: ActionEvents.json :: dataList[id=10302].options[#2].message
   (powtórzenie elementu 766 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Wydarzenie [10302] — opcja 3 — wariant 1 — rezultat wyboru] 굳이 무리하는 것 보다는 원래 알고 있던 길로 가는 게 안전할 것이다.\n\n'아~ 저기에 분명히 뭐 있을텐데!!'\n\n수감자 몇몇이 툴툴대긴 했지만, 잘 독려해서 방을 빠져나왔다.
   źródło: ActionEvents.json :: dataList[id=10302].options[#2].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It should be safer to stick to the known path rather than take unnecessary risks.\n\n“Aww~ I swear that something’s gotta be in there!”\n\nThough some Sinners complained, you persuaded them into letting it go.
   PL: Lepiej pójść znaną drogą, niż niepotrzebnie się forsować.\n\n“Ech~ Tam na pewno coś jest!!”\n\nKilku Grzeszników marudziło, ale jakoś ich zachęciłem i wyszliśmy z pokoju.

## Wydarzenie interaktywne [10303]: The First Gate (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

784. [Wydarzenie [10303] — nazwa] 제 1의 관문
   źródło: ActionEvents.json :: dataList[id=10303].name
   limit: do 40 znaków
   EN: The First Gate
   PL: Brama 1
785. [Wydarzenie [10303] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10303].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [Wydarzenie [10303] — opis] 저 멀리, 거대한 관문이 보인다.\n날카로운 창살과 돌로 쌓아 올려진 벽은 기묘한 분위기를 자아낸다.\n\n저곳이 이 구역을 통과할 수 있는 유일한 길인 것 같지만,바로 지나가기에는 심문관의 수가 너무 많은 것 같다.\n방법이 없을까?
   źródło: ActionEvents.json :: dataList[id=10303].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a large gate in the distance.\nThere’s something eerie about the pointed fences and stone walls.\n\nIt looks to be the only way through this area, but it’s guarded by a large number of Inquisitors.\nIs there anything we can do about them?
   PL: W oddali widać ogromną bramę.\nOstre kraty i mur z kamienia tworzą osobliwą atmosferę.\n\nTo chyba jedyna droga przez ten obszar, ale Inkwizytorów jest zbyt wielu, by tak po prostu przejść.\nJest na to jakiś sposób?
787. [Wydarzenie [10303] — opcja 1 — opcja wyboru] 뒤로 돌아가 기습한다.
   źródło: ActionEvents.json :: dataList[id=10303].options[#0].message
   limit: do 120 znaków
   EN: Strike them from behind.
   PL: Obejść ich i zaatakować od tyłu.
788. [Wydarzenie [10303] — opcja 1 — podpowiedź efektu] 오만 판정 진행 후 전투 발생. 판정 성공 시 모든 아군이 강화를 얻고, 적의 웨이브가 1 감소.
   źródło: ActionEvents.json :: dataList[id=10303].options[#0].messageDesc
   limit: do 150 znaków
   EN: Run a Pride check, then begin a combat encounter. Pass to buff all allies and reduce the number of waves by 1.
   PL: Test (Pycha), potem walka. Sukces: wszyscy sojusznicy otrzymują wzmocnienie, a liczba fal wroga spada o 1.
789. [Wydarzenie [10303] — opcja 2 — opcja wyboru] 소란을 피워 주의를 돌린다.
   źródło: ActionEvents.json :: dataList[id=10303].options[#1].message
   limit: do 120 znaków
   EN: Distract them.
   PL: Narobić hałasu i odwrócić ich uwagę.
790. [Wydarzenie [10303] — opcja 2 — podpowiedź efektu] 색욕 판정 진행 후 전투 발생. 판정 성공 시 적의 웨이브가 2 감소.
   źródło: ActionEvents.json :: dataList[id=10303].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust check, then begin a combat encounter. Pass to reduce the number of waves by 2.
   PL: Test (Żądza), potem walka. Sukces: liczba fal wroga spada o 2.
791. [Wydarzenie [10303] — opcja 3 — opcja wyboru] 정면 돌파한다.
   źródło: ActionEvents.json :: dataList[id=10303].options[#2].message
   limit: do 120 znaków
   EN: Confront them directly.
   PL: Przebić się od frontu.
792. [Wydarzenie [10303] — opcja 3 — podpowiedź efektu] 아무 효과 없이 3웨이브 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10303].options[#2].messageDesc
   limit: do 120 znaków
   EN: Begin a combat encounter with all 3 waves.
   PL: Walka ze wszystkimi 3 falami, bez żadnych efektów.
793. [Wydarzenie [10303] — opcja 3 — wariant 1 — rezultat wyboru] 꼭 우회하는 것만이 묘수는 아니다.\n전략이랍시고 괜히 수감자를 보냈다가 더 불리한 상황을 맞이하게 될지도 모르는 일이니까.\n\n정면으로 돌파하자.
   źródło: ActionEvents.json :: dataList[id=10303].options[#2].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sometimes, the simplest solution is best.\nSeparating a Sinner from our group to attempt some silly trick might end up putting us at a disadvantage.\n\nLet’s face them head-on.
   PL: Obejście to nie zawsze najlepszy fortel.\nWysłanie Grzesznika w imię jakiejś strategii może nas postawić w jeszcze gorszym położeniu.\n\nPrzebijmy się od frontu.

## Wydarzenie interaktywne [10304]: A Room Full of Crates (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

794. [Wydarzenie [10304] — nazwa] 상자가 가득한 방
   źródło: ActionEvents.json :: dataList[id=10304].name
   limit: do 40 znaków
   EN: A Room Full of Crates
   PL: Pokój pełen skrzyń
795. [Wydarzenie [10304] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10304].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [Wydarzenie [10304] — opis] 방 안에는 낡고 부서진 상자들이 수십 개가 굴러다니고 있었다.\n\n'으윽, 거미줄…'\n\n그것들을 대강 치워내고 보니, 그 밑에는 커다란 상자가 세 개나 놓여있었다.\n\n'이것들, 다 잠겨 있는데.'\n\n'열쇠 구멍은 다 똑같은 것 같아요!'\n\n'…하지만 열쇠의 재질이 무르구료. 하나를 열면 다시 빼서 사용할 수는 없겠소.'\n\n결국 한 번의 기회만 있는 것 같다.\n어떤 걸 열어봐야 하지?
   źródło: ActionEvents.json :: dataList[id=10304].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dozens of old, broken crates littered the floor.\n\n“Eyuck, cobwebs…”\n\nClearing things away, you found three particularly large crates buried underneath.\n\n“These are all locked.”\n\n“Looks like the keyholes have the same shape!”\n\n“…Alas, the key is of a soft constitution. It won’t be feasible to use it again once it has been inserted into a lock.”\n\nSounds like you get only one try.\nWhich one should you open?
   PL: W pokoju poniewierały się dziesiątki starych, połamanych skrzyń.\n\n“Fuj, pajęczyny…”\n\nGdy z grubsza je uprzątnęliśmy, pod spodem ukazały się aż trzy wielkie skrzynie.\n\n“Wszystkie są zamknięte.”\n\n“Dziurki od klucza chyba są takie same!”\n\n“…Wszak klucz z miękkiego kruszcu. Raz otworzy, a drugi raz już nie posłuży.”\n\nWychodzi na to, że mamy tylko jedną szansę.\nKtórą otworzyć?
797. [Wydarzenie [10304] — opcja 1 — opcja wyboru] 첫번째 상자를 연다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#0].message
   limit: do 120 znaków
   EN: Open the first crate.
   PL: Otworzyć pierwszą skrzynię.
798. [Wydarzenie [10304] — opcja 1 — podpowiedź efektu] 수비를 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift that boosts defense.
   PL: Otrzymujesz E.G.O Gift wzmacniający obronę.
799. [Wydarzenie [10304] — opcja 1 — wariant 1 — rezultat wyboru] '이건…'\n\n상자 안에서는 낡은 투구가 나왔다.\n\n'오옷?! 이것은 기사를 상징하는 투구 아니오?!'\n\n수감자 하나가 격렬하게 반응을 하며 투구를 매만진다.\n나쁘지 않은 수확이었을지도 모르겠다.\n그 투구를 챙기고(정확히는 투구를 챙기고 정신이 나가있는 수감자를 챙기고)\n우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#0].result[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “This is…”\n\nThe crate contained a worn helm.\n\n“Oho?! ‘Tis the proper equipment of a knight, is it not?!”\n\nOne Sinner excitedly rubs the helm clean.\nNot a bad haul, all things considered.\nWe carried the helm (and our Sinner infatuated by it) and left the room.
   PL: “To…”\n\nW skrzyni był stary hełm.\n\n“Ooo?! Toż to hełm, godło rycerstwa!”\n\nJeden z Grzeszników rzuca się na hełm i czule go gładzi.\nTo chyba nie najgorszy łup.\nZabraliśmy hełm (a ściślej: hełm i oczarowanego nim Grzesznika)\ni opuściliśmy pokój.
800. [Wydarzenie [10304] — opcja 2 — opcja wyboru] 두번째 상자를 연다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#1].message
   limit: do 120 znaków
   EN: Open the second crate.
   PL: Otworzyć drugą skrzynię.
801. [Wydarzenie [10304] — opcja 2 — podpowiedź efektu] 50% 확률로 진동을 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#1].messageDesc
   limit: do 120 znaków
   EN: 50% chance to gain an E.G.O Gift that boosts Tremor attacks.
   PL: 50% szansy na E.G.O Gift wzmacniający Drżenie.
802. [Wydarzenie [10304] — opcja 2 — wariant 1 — rezultat wyboru] '이건…'\n\n상자 안에는 낡은 망치가 있었다.\n손잡이 부분에 갈라짐도 심한 것이, 본래의 용도로 사용할 수 있을지도 확실치가 않다.\n\n'이런걸 어디에 써먹으라는 거야!'\n\n수감자들은 저마다 다른 걸 골랐어야 했다며 탄식을 뱉어냈다.\n하지만, 뭐라고 표현하기는 어렵지만.\n망치에서 느껴지는 기운은 자신을 가지고 가라고 말하는 듯 하다.\n\n'뭐야, 그거 가져가려고?'\n\n수감자들은 쓰레기를 굳이 왜 챙기냐는 듯 말했지만,\n나는 망치를 챙기고 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#1].result[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “This is…”\n\nThe crate contained an old mallet.\nThe cracks on its handle raised further questions about its usability.\n\n“This thing looks positively useless!”\n\nThe Sinners expressed disappointment over this seemingly regrettable choice.\nBut, you feel as if the mallet is talking to you,\ncompelling you to take it.\n\n“What, you’re gonna take that with you?”\n\nThough the Sinners saw it as junk,\nit seemed good to bring the mallet along.
   PL: “To…”\n\nW skrzyni był stary młot.\nTrzonek tak popękany, że nie wiadomo, czy w ogóle się do czegoś nada.\n\n“A na co to komu?!”\n\nGrzesznicy jeden przez drugiego wzdychali, że trzeba było wybrać inną.\nTrudno to jednak opisać…\nOd młota bije coś, jakby mówił: weź mnie ze sobą.\n\n“Co, zamierzasz to zabrać?”\n\nGrzesznicy pytali, po co dźwigać śmieci,\nale zabrałem młot i opuściłem pokój.
803. [Wydarzenie [10304] — opcja 2 — wariant 2 — rezultat wyboru] '…없잖아?'\n\n상자 안에는 아무것도 없었다.\n그저 먼지 몇 톨이 오래간만에 만난 바깥 공기에 신나 굴러다니고 있을 뿐.\n\n'그러니까 내가 저거 고르라고 했잖아~'\n\n'아니, 저것도 비었을 것이다.'\n\n수감자들이 볼멘소리를 내는 것을 애써 무시하며, 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#1].result[#1]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “…Empty?”\n\nThere was nothing inside the crate.\nAll that greeted us were tiny specks of dust and dirt stirred up by exposure to the outside air.\n\n“I told you we shoulda gone with that one~”\n\n“No, in all likelihood it would have been empty too.”\n\nYou walked out of the room, trying to ignore the Sinners’ complaints.
   PL: “…Pusto?”\n\nW skrzyni nic nie było.\nTylko kilka pyłków, uradowanych spotkaniem ze świeżym powietrzem po tak długim czasie, turlało się po dnie.\n\n“Mówiłam, żeby wybrać tamtą~”\n\n“Nie. Tamta też byłaby pusta.”\n\nUdając, że nie słyszę narzekań Grzeszników, wyszedłem z pokoju.
804. [Wydarzenie [10304] — opcja 3 — opcja wyboru] 세번째 상자를 연다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#2].message
   limit: do 120 znaków
   EN: Open the third crate.
   PL: Otworzyć trzecią skrzynię.
805. [Wydarzenie [10304] — opcja 3 — podpowiedź efektu] 50% 확률로 출혈을 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#2].messageDesc
   limit: do 120 znaków
   EN: 50% chance to gain an E.G.O Gift that boosts Bleed attacks.
   PL: 50% szansy na E.G.O Gift wzmacniający Krwawienie.
806. [Wydarzenie [10304] — opcja 3 — wariant 1 — rezultat wyboru] '이건…'\n상자 안에는 낡은 못이 있었다.\n못 한 뭉치가 있는 것도 아니고, 조금 크기가 큰 못이 하나 놓여있을 뿐이었다. 녹도 잔뜩 슬어있다.\n'무슨 이딴…'\n수감자들은 질색하며 하나 밖에 없는 열쇠를 이렇게 소모했다는 데에 불만을 토로했다.\n'그렇다고 얻은 것을 버리기도 좀 아까우니까, 안 쓸 거면 나를 줘.'\n하지만 그 중에 관심을 보이는 수감자도 있었기에, 그에게 못을 넘겨주고 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#2].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “This is…”\n\nThe crate contained a browned nail.\nNot a bundle of nails; just a slightly large one, covered in rust and dust.\n\n“The heck…”\n\nThe Sinners looked devastated by the fact that the key was wasted on this.\n\n“Can’t just throw away loot. If you aren’t gonna use it, then hand it over.”\n\nOne Sinner was showing interest in the item, so you gave it to them and went on your way.
   PL: “To…”\nW skrzyni był stary gwóźdź.\nNie cała garść, tylko jeden, nieco większy gwóźdź. W dodatku cały zardzewiały.\n“Co za badziewie…”\nGrzesznicy, skrzywieni, narzekali, że zmarnowaliśmy jedyny klucz na coś takiego.\n“Ale szkoda wyrzucać, co się znalazło. Jak nie chcecie, to dajcie mnie.”\nKtoś jednak okazał zainteresowanie, więc oddałem gwóźdź chętnemu i opuściliśmy pokój.
807. [Wydarzenie [10304] — opcja 3 — wariant 2 — rezultat wyboru] '…없잖아?'\n상자 안에는 아무것도 없었다. 그저 먼지 몇 톨이 오래간만에 만난 바깥 공기에 신나 굴러다니고 있을 뿐.\n'그러니까 내가 저거 고르라고 했잖아~'\n'아니, 저것도 비었을 것이다.'\n수감자들이 볼멘소리를 내는 것을 애써 무시하며, 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10304].options[#2].result[#1]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “…Empty?”\n\nThere was nothing inside the crate.\nAll that greeted us were tiny specks of dust and dirt stirred up by exposure to the outside air.\n\n“I told you we shoulda gone with that one~”\n\n“No, in all likelihood it would have been empty too.”\n\nYou walked out of the room, trying to ignore the Sinners’ complaints.
   PL: “…Pusto?”\nW skrzyni nic nie było. Tylko kilka pyłków, uradowanych spotkaniem ze świeżym powietrzem po tak długim czasie, turlało się po dnie.\n“Mówiłam, żeby wybrać tamtą~”\n“Nie. Tamta też byłaby pusta.”\nUdając, że nie słyszę narzekań Grzeszników, wyszedłem z pokoju.

## Wydarzenie interaktywne [10305]: Who Judges the Judge (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

808. [Wydarzenie [10305] — nazwa] 심판하는 자를 심판하는 자
   źródło: ActionEvents.json :: dataList[id=10305].name
   limit: do 40 znaków
   EN: Who Judges the Judge
   PL: Ten, kto sądzi sędziów
809. [Wydarzenie [10305] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10305].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Wydarzenie [10305] — opis] N사 심문관들은 고문이 한창이었다.\n\n'끄아아악!'\n\n변조된 목소리가 좁은 방을 메운다. 의체를 몸에 달은 인간들을 고문하고 있다.\n\n'…….'\n\n싱클레어는 입을 열진 않았지만, 공포와 분노가 서려있는 듯한 눈동자로 그들을 노려보고 있었다.\n가끔씩 쌕쌕거리며 불규칙하게 올라오는 숨소리와 떨리는 몸이, 당장이라도 그들을 향해 뛰쳐나갈 것만 같다.\n\n싱클레어를 막아야 할까?\n아니면…
   źródło: ActionEvents.json :: dataList[id=10305].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The N Corp. Inquisitors were busy torturing someone.\n\n“GIAAAAH!”\n\nA filtered scream fills the cramped room.\nTheir victims are people with prosthetic bodies.\n\n“……”\n\nSinclair didn’t utter a word, but his eyes full of wrath and fear were fixed on the torturers.\nHe breathed heavily at irregular intervals, his body shaking; he looks like he might charge forth at any second.\n\nDo you stop him?\nOr…
   PL: Inkwizytorzy N Corp. byli w samym środku tortur.\n\n“Aaaaargh!”\n\nZniekształcony krzyk wypełnia ciasną salę. Torturują ludzi z protezami.\n\n“…”\n\nSinclair nie odezwał się ani słowem, ale wpatrywał się w nich oczami pełnymi strachu i gniewu.\nNierówny, świszczący oddech i drżące ciało zdradzały, że lada chwila może się na nich rzucić.\n\nPowstrzymać Sinclaira?\nCzy może…
811. [Wydarzenie [10305] — opcja 1 — opcja wyboru] 고문이 끝나길 기다린다.
   źródło: ActionEvents.json :: dataList[id=10305].options[#0].message
   limit: do 120 znaków
   EN: Wait for the torture to end.
   PL: Zaczekać, aż tortury się skończą.
812. [Wydarzenie [10305] — opcja 1 — podpowiedź efektu] 특정 인격의 정신력 감소
   źródło: ActionEvents.json :: dataList[id=10305].options[#0].messageDesc
   limit: do 120 znaków
   EN: Certain Identities lose SP
   PL: Poczytalność niektórych Tożsamości spada
813. [Wydarzenie [10305] — opcja 1 — wariant 1 — rezultat wyboru] 저 장면은 끔찍하지만, 우리가 정의의 기사는 아니다.\n한 번의 치기로 모든 수감자를 잃는건 현명한 관리자의 행동은 아닐 것이다.\n그렇다면…\n\n'…알겠습니다.'\n\n싱클레어는 어깨에 손을 얹는 나를 억울하다는 듯 바라보다가, 이내 고개를 푹 숙이며 대답했다.\n…잘한게 맞는걸까.\n우선은 고문이 끝나기를 기다려봐야겠다.
   źródło: ActionEvents.json :: dataList[id=10305].options[#0].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While the scene is horrible to behold, we are no valiant knights.\nA wise manager wouldn’t risk losing all their Sinners over some juvenile impulse.\nIn that case…\n\n“…Understood.”\n\nSinclair gave you a vexing glare as you placed a hand on his shoulder, but he soon hung his head low and assented.\n\n…Hopefully, this was the right call.\nYou decided to watch and wait until the torture was over.
   PL: To straszny widok, ale nie jesteśmy rycerzami sprawiedliwości.\nStracić wszystkich Grzeszników przez jeden młodzieńczy zryw - mądry Kierownik tak nie postępuje.\nA zatem…\n\n“…Rozumiem.”\n\nGdy położyłem mu dłoń na ramieniu, Sinclair spojrzał na mnie z żalem, ale zaraz zwiesił głowę i odpowiedział.\n…Czy dobrze zrobiłem?\nNa razie trzeba poczekać, aż tortury się skończą.
814. [Wydarzenie [10305] — opcja 2 — opcja wyboru] 고문을 막는다.
   źródło: ActionEvents.json :: dataList[id=10305].options[#1].message
   limit: do 120 znaków
   EN: Stop the torture.
   PL: Przerwać tortury.
815. [Wydarzenie [10305] — opcja 2 — podpowiedź efektu] 분노 판정 진행 후 전투 발생. 싱클레어를 판정에 사용 시 어느 표지 획득. 판정 성공 시 모든 적이 약화됨.
   źródło: ActionEvents.json :: dataList[id=10305].options[#1].messageDesc
   limit: do 160 znaków
   EN: Run a Wrath check, then begin a combat encounter. Use Sinclair for the check to gain ‘A Sign’. Pass to weaken all enemies.
   PL: Test (Gniew), potem walka. Sinclair w teście: otrzymujesz “Pewien Znak”. Sukces: wszyscy wrogowie słabną.
816. [Wydarzenie [10305] — opcja 2 — wariant 1 — rezultat wyboru] 우리는 정의의 기사가 아니다.\n하지만 그걸 떼어놓고 보더라도, 어차피 저들과 싸워야 다음으로 나아갈 수 있을 것이다.\n\n'…정말인가요?'\n\n싱클레어에게 차분히 작전을 설명하자, 그는 놀란 눈으로 나를 쳐다보았다.\n\n'당연히 막으실 줄 알았는데요…'\n\n불안한듯한 목소리로 말하지만, 싱클레어는 내심 기뻐보이는 모습이었다.\n\n'알겠습니다. 제가 해낼게요.'\n\n수감자들과 함께, 싱클레어는 심문관들이 있는 곳으로 빠르게 달려나갔다.
   źródło: ActionEvents.json :: dataList[id=10305].options[#1].result[#0]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We may not be valiant knights.\nYet, even casting morals aside, we will have to fight them to move on.\n\n“…Do you really mean it?”\n\nWhen you explain your plan to Sinclair, he looks back at you with surprise.\n\n“I thought you would stop me…”\n\nHe spoke anxiously, but he seemed nevertheless happy with the decision.\n\n“Got it. I’ll do it.”\n\nSinclair sprinted to where the Inquisitors were alongside the other Sinners.
   PL: Nie jesteśmy rycerzami sprawiedliwości.\nAle nawet zostawiwszy to na boku, i tak musimy z nimi walczyć, żeby iść dalej.\n\n“…Naprawdę?”\n\nGdy spokojnie wyjaśniłem Sinclairowi plan, spojrzał na mnie zdumiony.\n\n“Byłem pewien, że mnie pan powstrzyma…”\n\nMówił niespokojnym głosem, ale w głębi duszy wyglądał na zadowolonego.\n\n“Dobrze. Dam radę.”\n\nSinclair razem z Grzesznikami pobiegł szybko tam, gdzie byli Inkwizytorzy.

## Wydarzenie interaktywne [10306]: A Rotting Corpse’s Memento (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

817. [Wydarzenie [10306] — nazwa] 썩은 시체가 남긴 것은
   źródło: ActionEvents.json :: dataList[id=10306].name
   limit: do 40 znaków
   EN: A Rotting Corpse’s Memento
   PL: Co zostawił gnijący trup
818. [Wydarzenie [10306] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10306].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Wydarzenie [10306] — opis] '큭, 무슨 냄새가…'\n\n수감자들이 저마다 코를 쥐고 얼굴을 찡그렸다.\n그들의 고개가 돌아가는 쪽을 바라보니, 구석에 쓰러져있는 심문관이 보인다.\n\n'죽었군…'\n\n시체가 썩는 냄새가 나는 모양이다.\n다들 그것에 다가가는 걸 꺼리는 그 때, 내게 무언가 반짝이는 것이 보였다.\n\n꿈틀거리는 갈기 틈새에 무언가 있는 것 같은데…\n어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=10306].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Gehk, what’s this odor…”\n\nThe Sinners frowned at the olfactory assault.\nFollowing their eyes, you find an Inquisitor collapsed on the floor.\n\n“Definitely dead…”\n\nThe smell must be coming from the rotting corpse.\nWhile everyone was hesitant to approach, you see something sparkle.\n\nThere seems to be something amidst the writhing manes…\nWhat will you do?
   PL: “Kh, co tak cuchnie…”\n\nGrzesznicy zatykali nosy i krzywili się.\nSpojrzałem tam, gdzie odwracali głowy: w kącie leżał Inkwizytor.\n\n“Nie żyje…”\n\nTo chyba odór rozkładającego się trupa.\nGdy wszyscy wzdragali się przed podejściem, dostrzegłem coś błyszczącego.\n\nCoś chyba tkwi wśród wijącej się grzywy…\nCo robić?
820. [Wydarzenie [10306] — opcja 1 — opcja wyboru] 쓰러진 심문관을 조사한다.
   źródło: ActionEvents.json :: dataList[id=10306].options[#0].message
   limit: do 120 znaków
   EN: Examine the dead Inquisitor.
   PL: Przeszukać martwego Inkwizytora.
821. [Wydarzenie [10306] — opcja 1 — podpowiedź efektu] 탐식 판정 진행. 판정 성공 시 에고 기프트 획득. 판정 실패 시 체력, 정신력 감소.
   źródło: ActionEvents.json :: dataList[id=10306].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gluttony check. Pass to gain an E.G.O Gift. Fail to lose HP and SP.
   PL: Test (Obżarstwo). Sukces: otrzymujesz E.G.O Gift. Porażka: utrata HP i Poczytalności.
822. [Wydarzenie [10306] — opcja 2 — opcja wyboru] 건드리지 않고 방을 떠난다.
   źródło: ActionEvents.json :: dataList[id=10306].options[#1].message
   limit: do 120 znaków
   EN: Leave without touching it.
   PL: Odejść, niczego nie dotykając.
823. [Wydarzenie [10306] — opcja 2 — wariant 1 — rezultat wyboru] 별건 아닐 것이다.\n필요한 것이었다면, 도중에 돌아와서 얻어가도 될 것이다.\n\n불확실한 상태에서, 굳이 수감자들의 정신을 흔들어 놓고 싶지는 않다.
   źródło: ActionEvents.json :: dataList[id=10306].options[#1].result[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Surely it’s nothing.\nIf we really need it, we can always recover it later.\n\nYou’d rather not damage the psyches of your Sinners for something so uncertain.
   PL: To pewnie nic ważnego.\nJeśli okaże się potrzebne, można tu wrócić po drodze.\n\nNie chcę bez pewności wystawiać Grzeszników na wstrząs.

## Wydarzenie interaktywne [10307]: [Hel. P. Me. He. Lp.] (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

824. [Wydarzenie [10307] — nazwa] [살려. 주. 세요. 살. 려.]
   źródło: ActionEvents.json :: dataList[id=10307].name
   limit: do 40 znaków
   EN: [Hel. P. Me. He. Lp.]
   PL: [Ra. Tun. Ku. Ra. Tun.]
825. [Wydarzenie [10307] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10307].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Wydarzenie [10307] — opis] 닫힌 방 안에서 뚝뚝 끊어지는 기계 소리가 들려오고 있다.\n\n'살려달라는 것 같은데…'\n\n그 소리를 자세히 듣고 있자니, 뒤에서 누군가가 걸어오는 소리가 들린다.\n\n'철… 철이 부딪히는 소리예요…'\n\n싱클레어의 표정이 굳었다.\n아무래도 심문관이 오는 모양이다.\n어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=10307].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You hear snappy mechanical noises through the closed door.\n\n“Sounds like a cry for help…”\n\nAs you focus your attention, you begin to hear footsteps.\n\n“Steel… Those are clangs of steel…”\n\nSinclair froze.\nIt looks like an Inquisitor is coming for them.\nWhat will you do?
   PL: Z zamkniętego pokoju dobiega urywany, mechaniczny dźwięk.\n\n“Chyba wołają o pomoc…”\n\nGdy wsłuchiwaliśmy się w ten dźwięk, za plecami rozległy się czyjeś kroki.\n\n“Żelazo… To szczęk żelaza…”\n\nTwarz Sinclaira stężała.\nNajwyraźniej nadchodzą Inkwizytorzy.\nCo robić?
827. [Wydarzenie [10307] — opcja 1 — opcja wyboru] 의체 인간을 풀어준다.
   źródło: ActionEvents.json :: dataList[id=10307].options[#0].message
   limit: do 120 znaków
   EN: Free the prosthetic.
   PL: Uwolnić ludzi z protezami.
828. [Wydarzenie [10307] — opcja 1 — podpowiedź efektu] 싱클레어의 정신력 회복. 전투 발생. 승리 시 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10307].options[#0].messageDesc
   limit: do 120 znaków
   EN: Sinclair heals SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Sinclair odzyskuje Poczytalność. Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift.
829. [Wydarzenie [10307] — opcja 1 — wariant 1 — rezultat wyboru] '…역시, 믿고 있었어요.'\n\n싱클레어는 나의 대답을 들은 즉시 뛰어 들어갔다.\n예상대로 의체 인간들이 밧줄 따위로 묶여있었다.\n\n'빨리 도망가세요!'\n\n싱클레어가 밧줄을 끊자마자, 그들은 뒤도 돌아보지 않고 황급하게 방을 빠져나갔다.\n\n'큭… 이단이다!'\n\n조금 늦은 모양인지, 심문관들이 방 안으로 들어오며 외쳤다.\n전투를 피할 수는 없을 것 같다.
   źródło: ActionEvents.json :: dataList[id=10307].options[#0].result[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “…I knew I could count on you.”\n\nSinclair jumped in as soon as you told him what to do.\nAs you expected, a number of prosthetic people were bound by ropes.\n\n“Get out of here, quickly!”\n\nAs soon as he untied them, they hurriedly ran out of the room.\n\n“Tch… The heretics!”\n\nWe were a little late to leave; the Inquisitors shouted as they entered the room.\nIt seems conflict is unavoidable.
   PL: “…Wiedziałem, że mogę na pana liczyć.”\n\nUsłyszawszy moją odpowiedź, Sinclair natychmiast wbiegł do środka.\nZgodnie z przewidywaniami w pokoju leżeli skrępowani sznurami ludzie z protezami.\n\n“Uciekajcie, szybko!”\n\nLedwie Sinclair przeciął sznury, rzucili się do wyjścia, nawet się nie oglądając.\n\n“Kh… Herezja!”\n\nChyba trochę się spóźniliśmy: Inkwizytorzy wpadli do pokoju z okrzykiem.\nWalki nie da się uniknąć.
830. [Wydarzenie [10307] — opcja 1 — wariant 2 — rezultat wyboru] '…역시, 믿고 있었어요.'\n\n싱클레어는 나의 대답을 들은 즉시 뛰어 들어갔다.\n예상대로 의체 인간들이 밧줄 따위로 묶여있었다.\n\n'빨리 도망가세요!'\n\n싱클레어가 밧줄을 끊자마자, 그들은 뒤도 돌아보지 않고 황급하게 방을 빠져나갔다.\n\n'고맙다는 말도 없네, 개 같은 것들.'\n\n몇 수감자들은 괜히 욕지거리를 뱉었지만,\n싱클레어는 아무렇지 않다는 듯 만족스러운 얼굴이었다.\n\n어수선해진 분위기를 추스리고, 우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10307].options[#0].result[#1]
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “…I knew I could count on you.”\n\nSinclair jumped in as soon as you told him what to do.\nAs you expected, a number of prosthetic people were bound by ropes.\n\n“Get out of here, quickly!”\n\nAs soon as he untied them, they hurriedly ran out of the room.\n\n“Bastards, not even a simple thank you.”\n\nSome of the Sinners complained,\nbut Sinclair looked satisfied with the deed.\n\nCalming them down, we left the room.
   PL: “…Wiedziałem, że mogę na pana liczyć.”\n\nUsłyszawszy moją odpowiedź, Sinclair natychmiast wbiegł do środka.\nZgodnie z przewidywaniami w pokoju leżeli skrępowani sznurami ludzie z protezami.\n\n“Uciekajcie, szybko!”\n\nLedwie Sinclair przeciął sznury, rzucili się do wyjścia, nawet się nie oglądając.\n\n“Nawet nie podziękowali, psia ich mać.”\n\nKilku Grzeszników bez powodu sypało przekleństwami,\nale Sinclair, jakby nic się nie stało, miał zadowoloną minę.\n\nUspokoiwszy wzburzone towarzystwo, opuściliśmy pokój.
831. [Wydarzenie [10307] — opcja 2 — opcja wyboru] 의체 인간을 내버려두고 지나간다.
   źródło: ActionEvents.json :: dataList[id=10307].options[#1].message
   limit: do 120 znaków
   EN: Leave the prosthetic.
   PL: Zostawić ludzi z protezami i iść dalej.
832. [Wydarzenie [10307] — opcja 2 — podpowiedź efektu] 싱클레어의 정신력 감소.
   źródło: ActionEvents.json :: dataList[id=10307].options[#1].messageDesc
   limit: do 120 znaków
   EN: Sinclair loses SP.
   PL: Poczytalność Sinclaira spada.
833. [Wydarzenie [10307] — opcja 2 — wariant 1 — rezultat wyboru] '아, 아니… 어떻게…'\n\n대답을 들은 싱클레어는 충격에 빠진 모양이었다.\n하지만, 저들을 구하다가 수감자들을 잃으면 이후 전투에 치명적일 것이 자명하다.\n\n[사, 살. 살려. 살. 살…]\n\n이어지는 기계 비명 소리를 뒤로 하며, 우리는 황급히 떠났다.
   źródło: ActionEvents.json :: dataList[id=10307].options[#1].result[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “N—No… How could…”\n\nSinclair seems to be shocked by your answer.\nAs unfortunate as this is, losing manpower while trying to save those people would be a fatal detriment for the coming engagements.\n\n[H. He. Help. H. Hel…]\n\nWe left in a hurry, leaving behind their plaintive cries.
   PL: “C-co… Jak to…”\n\nSłysząc odpowiedź, Sinclair wyglądał na wstrząśniętego.\nAle jasne jest, że jeśli stracimy Grzeszników, ratując tamtych, w kolejnych walkach odbije się to na nas fatalnie.\n\n[Ra, ra. Ra. Tun. Ra…]\n\nZostawiając za sobą mechaniczne krzyki, odeszliśmy w pośpiechu.

## Wydarzenie interaktywne [10308]: Rite of Suppuration (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

834. [Wydarzenie [10308] — nazwa] 짓무름의 의식
   źródło: ActionEvents.json :: dataList[id=10308].name
   limit: do 40 znaków
   EN: Rite of Suppuration
   PL: Obrzęd ropienia
835. [Wydarzenie [10308] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10308].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Wydarzenie [10308] — opis] 길은 빨갛게 달궈져 있었다.\n\n'윽, 신발이 녹겠는데!'\n\n수감자들이 근처까지 조심스레 가보았지만, 너무나 뜨거웠는지 금방 다시 돌아왔다.\n길 앞 쪽에 박혀있는 팻말에는 문구가 적혀 있었다.\n\n'나약함과 짓무름으로 인간성을 증명하라.\n그을린 발자국으로 길을 만들어라.'\n\n그 말이 무얼 뜻하는지는, 그다지 오래 고민하지 않아도 알 수 있었다.\n…어떻게 해야하지?
   źródło: ActionEvents.json :: dataList[id=10308].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The passage was red-hot.\n\n“Yeesh, that’d melt my shoes.”\n\nThe Sinners carefully approached the road, only to retreat from the overwhelming heat.\nSomething was written on the sign in front of the passage:\n\nProve your humanity \nAnd through weakness and suppuration\nSear a path with mobilization\n\nIt took no time at all to figure out what that meant.\n…What will you do?
   PL: Droga była rozżarzona do czerwoności.\n\n“Ugh, przecież buty się roztopią!”\n\nGrzesznicy ostrożnie podeszli bliżej, ale żar był tak wielki, że szybko zawrócili.\nNa tabliczce wbitej przed drogą widniał napis:\n\n“Dowiedź swego człowieczeństwa słabością i ropieniem.\nWytycz drogę osmalonymi śladami stóp.”\n\nNie trzeba było długo się zastanawiać, co to znaczy.\n…Co robić?
837. [Wydarzenie [10308] — opcja 1 — opcja wyboru] N사의 인장을 보인다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#0].message
   limit: do 120 znaków
   EN: Present the N Corp. Seal.
   PL: Pokazać pieczęć N Corp.
838. [Wydarzenie [10308] — opcja 1 — podpowiedź efektu] E.G.O GIFT N사의 인장이 있는 경우에만 선택 가능.
   źródło: ActionEvents.json :: dataList[id=10308].options[#0].messageDesc
   limit: do 120 znaków
   EN: Only available if the E.G.O Gift [N Corp. Seal] is in possession.
   PL: Dostępne tylko, jeśli masz E.G.O Gift “Pieczęć N Corp.”.
839. [Wydarzenie [10308] — opcja 1 — wariant 1 — rezultat wyboru] '이미 증명한 경우에는 문제가 없지 않을까요?'\n\n수감자 하나가 그런 이야기를 꺼냈다.\n그러고 보니, 우리는 증명한 자의 물건을 갖고 있었다.\n\n'아… N사의 인장!'\n\n팻말에 인장을 대어보았더니, 순식간에 빨갛게 달궈졌던 길이 식어버렸다.\n무사히 건널 수 있었다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#0].result[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “We’ve proved ourselves already, haven’t we?”\n\nA Sinner suggested.\nIt reminded you that you bore proof.\n\n“Right… The seal!”\n\nTagging the seal on the sign caused the passage to cool in an instant.\nWe were able to tread without a problem.
   PL: “Skoro już raz dowiedliśmy, to chyba nie ma problemu?”\n\nPowiedział jeden z Grzeszników.\nNo właśnie, mieliśmy przy sobie przedmiot kogoś, kto już dowiódł.\n\n“Ach… Pieczęć N Corp.!”\n\nGdy przyłożyłem pieczęć do tabliczki, rozżarzona droga w mgnieniu oka ostygła.\nPrzeszliśmy bez przeszkód.
840. [Wydarzenie [10308] — opcja 2 — opcja wyboru] 달궈진 길을 건넌다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#1].message
   limit: do 120 znaków
   EN: Tread the heated path.
   PL: Przejść po rozżarzonej drodze.
841. [Wydarzenie [10308] — opcja 2 — podpowiedź efektu] 분노 판정 진행. 판정 성공 시 E.G.O GIFT 획득. 판정 실패 시 3웨이브 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10308].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath check. Pass to gain an E.G.O Gift. Failing begins a 3-wave combat encounter.
   PL: Test (Gniew). Sukces: otrzymujesz E.G.O Gift. Porażka: walka z 3 falami.
842. [Wydarzenie [10308] — opcja 3 — opcja wyboru] 다른 길을 찾아본다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#2].message
   limit: do 120 znaków
   EN: Look for another way.
   PL: Poszukać innej drogi.
843. [Wydarzenie [10308] — opcja 3 — podpowiedź efektu] 50% 확률로 3웨이브 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10308].options[#2].messageDesc
   limit: do 120 znaków
   EN: 50% chance for a 3-wave combat encounter.
   PL: 50% szansy na walkę z 3 falami.
844. [Wydarzenie [10308] — opcja 3 — wariant 1 — rezultat wyboru] 뜨겁게 달궈진 길을 고통스러워해가며 건너게 하는 건 위험한 일인 것 같다.\n물론, 지나갔다고 해서 이 길이 건너기 쉬워진다는 보장도 없고.\n심문관들을 잘 피해서 넘어가면, 다른 길로도 무리없이 지나갈 수 있을지도 모른다.\n\n아쉽게도, 지나다니는 심문관들의 눈에 띄어버렸다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#2].result[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems too dangerous to make any Sinner cross this searing passage.\n\nNot to mention that you don’t know if there’s anything to make the trip easier for the rest, even if someone managed to cross it.\nYou figure you might be able to take another route as long as you’re careful not to get spotted.\n\nUnfortunately, a group of patrolling Inquisitors noticed you.
   PL: Kazać komuś przejść w męczarniach po rozżarzonej drodze to chyba zbyt niebezpieczne.\nZresztą nawet jeśli ktoś przejdzie, nie ma gwarancji, że reszcie będzie łatwiej.\nJeśli zręcznie wyminiemy Inkwizytorów, może bez trudu przejdziemy inną drogą.\n\nNiestety, wpadliśmy w oko patrolującym Inkwizytorom.
845. [Wydarzenie [10308] — opcja 3 — wariant 2 — rezultat wyboru] 뜨겁게 달궈진 길을 고통스러워해가며 건너게 하는 건 위험한 일인 것 같다.\n물론, 지나갔다고 해서 이 길이 건너기 쉬워진다는 보장도 없고.\n심문관들을 잘 피해서 넘어가면, 다른 길로도 무리없이 지나갈 수 있을지도 모른다.\n\n다행히, 지나다니는 심문관들을 피해 무사히 통과할 수 있었다.
   źródło: ActionEvents.json :: dataList[id=10308].options[#2].result[#1]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems too dangerous to make any Sinner cross this searing passage.\n\nNot to mention that you don’t know if there’s anything to make the trip easier for the rest, even if someone managed to cross it.\nYou figure you might be able to take another route as long as you’re careful not to get spotted.\n\nFortunately, you managed to get through without being noticed.
   PL: Kazać komuś przejść w męczarniach po rozżarzonej drodze to chyba zbyt niebezpieczne.\nZresztą nawet jeśli ktoś przejdzie, nie ma gwarancji, że reszcie będzie łatwiej.\nJeśli zręcznie wyminiemy Inkwizytorów, może bez trudu przejdziemy inną drogą.\n\nNa szczęście udało się wyminąć patrole Inkwizytorów i bezpiecznie przejść.

## Wydarzenie interaktywne [10309]: A Vessel of Zeal (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

846. [Wydarzenie [10309] — nazwa] 광적인 믿음을 담은 것
   źródło: ActionEvents.json :: dataList[id=10309].name
   limit: do 40 znaków
   EN: A Vessel of Zeal
   PL: Naczynie fanatycznej wiary
847. [Wydarzenie [10309] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10309].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Wydarzenie [10309] — opis] 못과 망치가 장식된 단상이 보인다.\n\n'N사와 관련이 있겠군.'\n\n수감자가 그렇게 읊조렸다. 나 또한 그렇게 생각한다.\nN사와 관련한 정보를 더 얻는 것이 좋을까? 아니면…
   źródło: ActionEvents.json :: dataList[id=10309].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a pedestal adorned with the engravings of a nail and hammer.\n\n“Must have something to do with N Corp.”\n\nA Sinner mutters, and you agree.\nShould you try to get some info on N Corp? Or…
   PL: Widać podest ozdobiony gwoździem i młotem.\n\n“Ma to pewnie związek z N Corp.”\n\nMruknął jeden z Grzeszników. Też tak sądzę.\nZdobyć więcej informacji o N Corp.? Czy może…
849. [Wydarzenie [10309] — opcja 1 — opcja wyboru] 가까이 가서 책을 확인해본다.
   źródło: ActionEvents.json :: dataList[id=10309].options[#0].message
   limit: do 120 znaków
   EN: Examine the book on the pedestal.
   PL: Podejść i obejrzeć księgę.
850. [Wydarzenie [10309] — opcja 1 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10309].options[#0].messageDesc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Wydarzenie [10309] — opcja 1 — wariant 1 — rezultat wyboru] 교단 위에는 N사 심문관들이 들고 다니는 책이 있었다.\n직접 읽어볼 기회가 없었기에, 몇 장을 들춰보았지만…\n\n'으윽…'\n\n알 수 없는 내용에 머리만 더 아파질 뿐이었다.\n우선 챙겨놓고, 다음에 읽는 것을 기약해야겠다.
   źródło: ActionEvents.json :: dataList[id=10309].options[#0].result[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon the pedestal was a tome N Corp. Inquisitors were often seen carrying.\nYou take this chance to peek at a few pages of it…\n\n“Ugh…”\n\nThe indecipherable content only gave you a headache.\nYou decide to hold onto it for now and read it later.
   PL: Na podeście leżała księga, jaką noszą przy sobie Inkwizytorzy N Corp.\nNie miałem dotąd okazji jej przeczytać, więc przewertowałem kilka stron, ale…\n\n“Uuugh…”\n\nNiezrozumiała treść przyprawiła mnie tylko o jeszcze większy ból głowy.\nNa razie ją zabiorę, a przeczytam kiedy indziej.
852. [Wydarzenie [10309] — opcja 2 — opcja wyboru] 소리를 피해 방을 떠난다.
   źródło: ActionEvents.json :: dataList[id=10309].options[#1].message
   limit: do 120 znaków
   EN: Stay away from the noise and leave.
   PL: Odejść z dala od hałasu.
853. [Wydarzenie [10309] — opcja 2 — wariant 1 — rezultat wyboru] 이미 정보는 충분하다.\n굳이 수상쩍은 곳을 방문하지는 않는게 좋을 것 같다.
   źródło: ActionEvents.json :: dataList[id=10309].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We know enough already.\nIt’s not worth snooping around suspicious areas.
   PL: Wiemy już dość.\nLepiej nie zaglądać bez potrzeby w podejrzane miejsca.

## Wydarzenie interaktywne [10310]: Rite of Confrontation (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

854. [Wydarzenie [10310] — nazwa] 직면의 의식
   źródło: ActionEvents.json :: dataList[id=10310].name
   limit: do 40 znaków
   EN: Rite of Confrontation
   PL: Obrzęd konfrontacji
855. [Wydarzenie [10310] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10310].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
856. [Wydarzenie [10310] — opis] 굳게 닫힌 문 위에 이런 문구가 적혀있다.\n\n'두려움과 공포에 직면하여, 감정을 증명하라.'\n\n'눈물로 그릇을 모두 채워라.'\n\n주변을 둘러보니 불쾌한 모양의 의자와, 눈물을 채워야 하는 듯한 그릇이 함께 놓여져 있었다.\n어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=10310].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An inscription above the closed gate reads:\n\nProve your terror and fears\nFill this vessel with tears\n\nLooking around, you find the supposed vessel next to an unpleasant-looking chair.\nWhat will you do?
   PL: Nad szczelnie zamkniętymi drzwiami widnieje napis:\n\n“Stań twarzą w twarz z lękiem i trwogą, dowiedź swych uczuć.”\n\n“Napełnij misę łzami.”\n\nRozglądam się: obok stoi krzesło o nieprzyjemnym kształcie i misa, którą chyba trzeba napełnić łzami.\nCo robić?
857. [Wydarzenie [10310] — opcja 1 — opcja wyboru] 의식을 치룬다.
   źródło: ActionEvents.json :: dataList[id=10310].options[#0].message
   limit: do 120 znaków
   EN: Perform the rite.
   PL: Odprawić obrzęd.
858. [Wydarzenie [10310] — opcja 1 — podpowiedź efektu] 우울 판정 진행. 선택한 인격 정신력 감소. 판정 성공 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10310].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Gloom check. Selected Identity loses SP. Pass to gain an E.G.O Gift.
   PL: Test (Przygnębienie). Poczytalność wybranej Tożsamości spada. Sukces: otrzymujesz E.G.O Gift
859. [Wydarzenie [10310] — opcja 2 — opcja wyboru] 방을 떠난다.
   źródło: ActionEvents.json :: dataList[id=10310].options[#1].message
   (powtórzenie elementu 766 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [Wydarzenie [10310] — opcja 2 — wariant 1 — rezultat wyboru] 의식이 도대체 어떤 형태로 이루어지는지 갈피도 안잡히는 상태에서, 무리한 시도를 하는 건 위험하다.\n우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10310].options[#1].result[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It’s too dangerous to attempt a rite when you aren’t even sure of how it works.\nWe left the room.
   PL: Nie mamy pojęcia, jak ten obrzęd w ogóle przebiega, więc forsowanie go jest niebezpieczne.\nOpuściliśmy komnatę.

## Wydarzenie interaktywne [10311]: Exhibit of Human Parts (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

861. [Wydarzenie [10311] — nazwa] 사람의 파편이 들어있는 관
   źródło: ActionEvents.json :: dataList[id=10311].name
   limit: do 40 znaków
   EN: Exhibit of Human Parts
   PL: Gablota z ludzkimi szczątkami
862. [Wydarzenie [10311] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10311].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Wydarzenie [10311] — opis] 중앙 구역 한 켠에서 유리관을 발견했다.\n그 유리관의 안에는, 분명히 말라 붙었지만 아직도 생동감 있게 움직이고 있는 생명체의 일부분 들이 둥둥 떠다니고 있었다.\n\n'비극적인 전시로군…'\n\n관은 쉽게 열 수 있게 되어있었다. 원한다면, 하나 쯤 가져갈 수도 있을 것 같다.\n이번엔 어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=10311].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You find a row of glass containers in a corner of the main area.\nInside them are dried organs and pieces of life showing active movement.\n\n“A tragic display…”\n\nThe containers can be opened easily. You could take one of the pieces if you want to.\nWhat will you do?
   PL: W rogu strefy centralnej znalazłem szklane gabloty.\nW środku unosiły się części jakichś stworzeń, z pewnością zasuszone, a jednak wciąż żywo się poruszające.\n\n“Tragiczna ekspozycja…”\n\nGabloty łatwo otworzyć. Gdybym chciał, mógłbym chyba zabrać jedną rzecz.\nCo tym razem?
864. [Wydarzenie [10311] — opcja 1 — opcja wyboru] 빛나는 두개골을 챙긴다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#0].message
   limit: do 120 znaków
   EN: Take the glowing skull.
   PL: Zabrać świecącą czaszkę.
865. [Wydarzenie [10311] — opcja 1 — podpowiedź efektu] 체력이 낮을 때 회복 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift that provides healing at low health.
   PL: Otrzymujesz E.G.O Gift leczący przy niskim HP
866. [Wydarzenie [10311] — opcja 1 — wariant 1 — rezultat wyboru] 빛나는 두개골을 챙겼다.\n은은하게 빛이 나는 데다가, 왠지 모를 따스함까지 느껴져서 기분이 묘하다.\n\n다른 관은 열리지 않는다. 하나만 가져갈 수 있는 모양이다.\n우리는 두개골을 챙기고, 관 앞을 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You took the glowing skull.\nIt radiates gently, and you feel a strange warmth from it.\n\nThe other containers won’t open. It seems that you can take only one.\nYou took your leave with the item you chose.
   PL: Zabrałem świecącą czaszkę.\nŚwieci łagodnie, a do tego czuć od niej dziwne ciepło. Osobliwe uczucie.\n\nInne gabloty się nie otwierają. Najwyraźniej można zabrać tylko jedną rzecz.\nZabraliśmy czaszkę i odeszliśmy od gablot.
867. [Wydarzenie [10311] — opcja 2 — opcja wyboru] 피를 흘리는 손을 챙긴다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#1].message
   limit: do 120 znaków
   EN: Take the bleeding hand.
   PL: Zabrać krwawiącą dłoń.
868. [Wydarzenie [10311] — opcja 2 — podpowiedź efektu] 체력이 낮을 때 강화 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#1].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift that provides power-ups at low health.
   PL: Otrzymujesz E.G.O Gift wzmacniający przy niskim HP
869. [Wydarzenie [10311] — opcja 2 — wariant 1 — rezultat wyboru] 피를 흘리는 손가락이 눈에 띄었다.\n관을 열어 그걸 쥐니, 절단면에서 계속해서 피가 뚝뚝 떨어지고 있었다.\n고통스러운지 계속해서 움찔거리는 손가락을 챙겼다.\n\n다른 관은 열리지 않는다. 하나만 가져갈 수 있는 모양이다.\n우리는 손가락을 챙기고, 관 앞을 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#1].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The bloody fingers caught your attention.\nWhen you open the container to hold it, you notice that blood continues to drip from the section.\nYou pick it up by a perpetually flinching digit.\n\nThe other containers won’t open. It seems that you can take only one.\nYou took your leave with the item you chose.
   PL: Wzrok przyciągnęły krwawiące palce.\nGdy otworzyłem gablotę i je chwyciłem, krew wciąż kapała z miejsca odcięcia.\nZabrałem palce, które drgały bez przerwy, jakby z bólu.\n\nInne gabloty się nie otwierają. Najwyraźniej można zabrać tylko jedną rzecz.\nZabraliśmy palce i odeszliśmy od gablot.
870. [Wydarzenie [10311] — opcja 3 — opcja wyboru] 꿈틀거리는 혓바닥을 챙긴다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#2].message
   limit: do 120 znaków
   EN: Take the wriggling tongue.
   PL: Zabrać wijący się język.
871. [Wydarzenie [10311] — opcja 3 — podpowiedź efektu] 합 승리 시 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift that provides benefits after winning a Clash.
   PL: Otrzymujesz E.G.O Gift dający efekt po wygranym starciu
872. [Wydarzenie [10311] — opcja 3 — wariant 1 — rezultat wyboru] 꿈틀거리는 혓바닥이 시선을 계속 자극한다.\n관을 열어 그걸 잡아보니, 손바닥 안에서 자꾸 찰딱거리며 움직인다.\n\n자꾸 이 혓바닥이 조롱하는 듯한 기분이 들어, 다른 걸 고르려고 했지만…\n다른 관은 열리지 않는다. 하나만 가져갈 수 있는 모양이다.\n우리는 혓바닥을 챙기고, 관 앞을 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#2].result[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The slithering tongue attracts your eyes.\nWhen you open the container and grab it, it flaps in your palm.\n\nYou feel as though the tongue is mocking you, so you try to pick another one, but…\n\nThe other containers won’t open. It seems that you can take only one.\nYou have to take your leave with the item you chose.
   PL: Wijący się język wciąż przyciąga wzrok.\nGdy otworzyłem gablotę i go chwyciłem, zaczął plaskać i wiercić się w dłoni.\n\nMiałem wrażenie, że ten język ze mnie drwi, więc chciałem wybrać coś innego, ale…\nInne gabloty się nie otwierają. Najwyraźniej można zabrać tylko jedną rzecz.\nZabraliśmy język i odeszliśmy od gablot.
873. [Wydarzenie [10311] — opcja 4 — opcja wyboru] 아무 것도 가져가지 않는다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#3].message
   limit: do 120 znaków
   EN: Don’t take anything.
   PL: Niczego nie zabierać.
874. [Wydarzenie [10311] — opcja 4 — wariant 1 — rezultat wyboru] 아무것도 챙기지 않기로 했다.\n기분 나쁜 신체기관을 굳이 건드리지 않는게 좋을 것 같다.\n우리는 관 앞을 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=10311].options[#3].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You decide not to take anything.\n\nYou’d rather not bother with touching creepy organs.\nLike that, we left the place.
   PL: Postanowiłem niczego nie brać.\nLepiej nie ruszać bez potrzeby tych obrzydliwych narządów.\nOdeszliśmy od gablot.

## Wydarzenie interaktywne [10312]: Rite of Penance (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

875. [Wydarzenie [10312] — nazwa] 참회의 의식
   źródło: ActionEvents.json :: dataList[id=10312].name
   limit: do 40 znaków
   EN: Rite of Penance
   PL: Obrzęd skruchy
876. [Wydarzenie [10312] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10312].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Wydarzenie [10312] — opis] 거대한 문 위에 이런 문구가 적혀 있었다.\n\n'가시로 몸을 찔러 고통으로 스스로를 참회하라.'\n\n이번에는 몸을 찌르라는 걸까.\n어떻게 해야 할까.
   źródło: ActionEvents.json :: dataList[id=10312].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A passage is written above the large gate:\n\nOnly those who repent may find motion\nThorn yourself, atone through flagellation\n\nIt looks like it wants us to impale ourselves on spikes.\nWhat will you do?
   PL: Nad ogromnymi drzwiami widniał napis:\n\n“Przebij ciało kolcami i bólem odpokutuj swe winy.”\n\nTym razem mamy się przebić?\nCo robić?
878. [Wydarzenie [10312] — opcja 1 — opcja wyboru] 의식을 치룬다.
   źródło: ActionEvents.json :: dataList[id=10312].options[#0].message
   (powtórzenie elementu 857 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Wydarzenie [10312] — opcja 1 — podpowiedź efektu] 분노 판정 진행. 선택한 인격 체력 감소. 판정 성공 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10312].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Wrath check. Selected Identity loses HP. Pass to gain an E.G.O Gift.
   PL: Test (Gniew). HP wybranej Tożsamości spada. Sukces: otrzymujesz E.G.O Gift
880. [Wydarzenie [10312] — opcja 2 — opcja wyboru] 방을 떠난다
   źródło: ActionEvents.json :: dataList[id=10312].options[#1].message
   limit: do 120 znaków
   EN: Leave the room.
   PL: Opuścić komnatę
881. [Wydarzenie [10312] — opcja 2 — wariant 1 — rezultat wyboru] 역시, 무리한 시도를 하는 건 위험하다.\n굳이 가시 속으로 뛰어들라는 무의미한 명령을 내리고 싶지도 않다.\n\n우리는 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10312].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There’s simply too much risk involved.\nYou don’t see a point in giving the order to fling someone onto the spikes.\n\nWe left the room.
   PL: Jednak forsowanie tego jest niebezpieczne.\nNie chcę też wydawać bezsensownego rozkazu, by ktoś rzucał się na kolce.\n\nOpuściliśmy komnatę.

## Wydarzenie interaktywne [10314]: Rite of Conclusion (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

882. [Wydarzenie [10314] — nazwa] 최종 의식
   źródło: ActionEvents.json :: dataList[id=10314].name
   limit: do 40 znaków
   EN: Rite of Conclusion
   PL: Obrzęd ostateczny
883. [Wydarzenie [10314] — podopis] subDesc가 뭘까?
   źródło: ActionEvents.json :: dataList[id=10314].subDesc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Wydarzenie [10314] — opis] 기이한 외형을 한 N사의 심문관들이 문 앞을 지키고 있었다.\n공격하려 했지만, 그들에게는 일체의 전의가 없는 것 같았다.\n\n'이. 곳은. 특별… 한. 이들만 들어, 갈, 수 있는 곳이다.'\n\n'지나… 가려면. 자격, 을. 보여라.'\n\n자격을 보이라는 것이 무슨 뜻인지 좀 처럼 떠오르지 않는다.\n어떻게 하는 것이 좋을까?
   źródło: ActionEvents.json :: dataList[id=10314].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hideously transformed N Corp. Inquisitors stood guard at the gate.\nYou moved to attack, but they don’t appear to be hostile in any capacity.\n\n“Only. Exceptional… ones. Are allowed. In, this place.”\n\n“To… pass. You, will. Prove yourself. Worthy.”\n\nYou aren’t exactly sure what they mean by “proving yourself”.\nWhat should you do?
   PL: Drzwi strzegli Inkwizytorzy N Corp. o osobliwym wyglądzie.\nChcieliśmy zaatakować, ale nie przejawiali najmniejszej woli walki.\n\n“To. Miejsce. Tylko dla… wyjąt. Kowych. Tylko oni, mogą, wejść.”\n\n“By… przejść. Okażcie, że. Jesteście godni.”\n\nNijak nie przychodzi mi do głowy, co znaczy “okazać się godnym”.\nCo robić?
885. [Wydarzenie [10314] — opcja 1 — opcja wyboru] 의식에 통과한 증표를 보여준다.
   źródło: ActionEvents.json :: dataList[id=10314].options[#0].message
   limit: do 120 znaków
   EN: Present proof of passing the rites.
   PL: Pokazać dowody przejścia obrzędów.
886. [Wydarzenie [10314] — opcja 1 — podpowiedź efektu] E.G.O GIFT 순수함의 증표, 눈물의 증표, 속죄의 증표가 전부 있는 경우에만 선택 가능.
   źródło: ActionEvents.json :: dataList[id=10314].options[#0].messageDesc
   limit: do 160 znaków
   EN: Only available if the E.G.O Gift [N Corp. Seal] or all three Tokens of Innocence, Tears, and Atonement are in possession.
   PL: Dostępne tylko, jeśli masz wszystkie E.G.O Gift: “Dowód Niewinności”, “Dowód Łez” i “Dowód Pokuty”.
887. [Wydarzenie [10314] — opcja 1 — wariant 1 — rezultat wyboru] 그동안 얻었던 인장들이 떠올랐다.\n인장을 얻기 위해 했던 것들이 ‘시험’이라면, 인장은 그 ‘자격’을 의미할 것이 틀림 없다.\n\n'…지나가도, 좋다.'\n\n심문관은 기이한 울부짖음으로 말하며, 문을 열어주었다.\n\n'이것을, 가져. 가… 라.'\n\n무언가 쥐여주는 것을 받아들고, 우리는 문 안으로 건너갔다.
   źródło: ActionEvents.json :: dataList[id=10314].options[#0].result[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You remembered what you’ve been collecting.\nIf the things your group went through were tests, then what you received must be the proof of your “worth”.\n\n“…You may, pass.”\n\nThe Inquisitors opened the gate, wailing in bizarre voices.\n\n“Take, this. With… you.”\n\nReceiving the item, we walked through the door.
   PL: Przypomniałem sobie pieczęcie, które dotąd zdobyliśmy.\nSkoro to, co robiliśmy, by je zdobyć, było ‘próbą’, to pieczęcie muszą oznaczać ‘godność’.\n\n“…Możecie, przejść.”\n\nInkwizytor przemówił dziwacznym wyciem i otworzył drzwi.\n\n“Weźcie, to. Ze… sobą.”\n\nPrzyjąwszy to, co nam wcisnął, przeszliśmy przez drzwi.
888. [Wydarzenie [10314] — opcja 2 — opcja wyboru] 화술로 승부한다.
   źródło: ActionEvents.json :: dataList[id=10314].options[#1].message
   limit: do 120 znaków
   EN: Use words.
   PL: Rozstrzygnąć to słowami.
889. [Wydarzenie [10314] — opcja 2 — podpowiedź efektu] 색욕 판정 진행. 판정 성공 시 통과. 판정 실패 시 어려운 전투 발생
   źródło: ActionEvents.json :: dataList[id=10314].options[#1].messageDesc
   limit: do 120 znaków
   EN: Run a Lust check. Pass to proceed. Fail to begin a difficult combat encounter.
   PL: Test (Żądza). Sukces: przejście. Porażka: trudna walka
890. [Wydarzenie [10314] — opcja 3 — opcja wyboru] 무력으로 해결한다.
   źródło: ActionEvents.json :: dataList[id=10314].options[#2].message
   limit: do 120 znaków
   EN: Use violence.
   PL: Rozwiązać to siłą.
891. [Wydarzenie [10314] — opcja 3 — podpowiedź efektu] 어느 표지 획득. 어려운 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10314].options[#2].messageDesc
   limit: do 120 znaków
   EN: Gain ‘A Sign’. Begin a difficult combat encounter.
   PL: Otrzymujesz “Pewien Znak”. Rozpoczyna się trudna walka.
892. [Wydarzenie [10314] — opcja 3 — wariant 1 — rezultat wyboru] 가장 원만한 해결책은 역시 무력인가.\n\n'…이, 단.'\n\n부들거리는 아래턱 에서 흘러나오는 저 소리는 분명 적개심일테다.\n\n'저도 돕겠습니다… 관리자님.'\n\n싱클레어는 무기를 쥐고 조용한 의지를 눈동자에 담았다.
   źródło: ActionEvents.json :: dataList[id=10314].options[#2].result[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems violence will be our most straightforward solution.\n\n“…Here-tic.”\n\nThe voice spilling out of that shaking jaw must be one of pure hostility.\n\n“Allow me to help… Manager.”\n\nSinclair tightened the grip on his weapon, determination burning quietly in his eyes.
   PL: Najprostszym rozwiązaniem jest jednak siła.\n\n“…He, retycy.”\n\nDźwięk sączący się z drżącej żuchwy to bez wątpienia wrogość.\n\n“Ja też pomogę… Kierowniku.”\n\nSinclair chwycił broń, a w jego oczach zapłonęła cicha determinacja.

## Wydarzenie interaktywne [103001]: Inquisition (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

893. [Wydarzenie [103001] — nazwa] 이단 심문
   źródło: ActionEvents.json :: dataList[id=103001].name
   limit: do 40 znaków
   EN: Inquisition
   PL: Inkwizycja
894. [Wydarzenie [103001] — podopis] 사용 안하는 선택지
   źródło: ActionEvents.json :: dataList[id=103001].subDesc
   limit: do 120 znaków
   EN: 사용 안하는 선택지
   PL: Nieużywany wybór
895. [Wydarzenie [103001] — opis] N사 심문관과 마주쳤다.\n심문관이 공격을 하지 않고 돌연 의체를 혐오하냐고 묻는다.\n어떻게 해야할까?
   źródło: ActionEvents.json :: dataList[id=103001].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You met an N Corp. Inquisitor.\n\nInstead of attacking, they ask us if we loathe prosthetics.\nWhat should you say?
   PL: Natknęliśmy się na Inkwizytora N Corp.\nZamiast zaatakować, nagle pyta, czy brzydzimy się protezami.\nCo robić?
896. [Wydarzenie [103001] — opcja 1 — opcja wyboru] 심문관의 말에 동조한다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#0].message
   limit: do 120 znaków
   EN: Agree with the Inquisitor.
   PL: Przytaknąć Inkwizytorowi.
897. [Wydarzenie [103001] — opcja 1 — wariant 1 — rezultat wyboru] 심문관의 말에 동조했다.\n심문관이 웃으며 떠나갔다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You agreed with the Inquisitor.\nThey laughed and walked away.
   PL: Przytaknąłem Inkwizytorowi.\nInkwizytor odszedł z uśmiechem.
898. [Wydarzenie [103001] — opcja 2 — opcja wyboru] 심문관의 말에 부정한다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#1].message
   limit: do 120 znaków
   EN: Refuse the Inquisitor’s claim.
   PL: Zaprzeczyć słowom Inkwizytora.
899. [Wydarzenie [103001] — opcja 2 — wariant 1 — rezultat wyboru] 심문관의 말을 부정했다.\n싱클레어가 조용히 고개를 끄덕였다.\n심문관이 분노하며 부하들을 불러 모았다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#1].result[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You disagreed with the Inquisitor.\nSinclair quietly nodded to you.\nThe angered Inquisitor called their subordinates.
   PL: Zaprzeczyłem słowom Inkwizytora.\nSinclair cicho skinął głową.\nWściekły Inkwizytor zwołał podwładnych.
900. [Wydarzenie [103001] — opcja 3 — opcja wyboru] 침묵한다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#2].message
   limit: do 120 znaków
   EN: Keep quiet.
   PL: Milczeć.
901. [Wydarzenie [103001] — opcja 3 — wariant 1 — rezultat wyboru] 심문관을 바라보며 침묵했다.\n심문관이 이내 흥미를 잃은 듯 자리를 떠났다.
   źródło: ActionEvents.json :: dataList[id=103001].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gave the Inquisitor a silent glare.\nThey lost interest in you and walked away.
   PL: Patrzyłem na Inkwizytora w milczeniu.\nWkrótce, jakby stracił zainteresowanie, odszedł.

## Wydarzenie interaktywne [103002]: Fanaticism (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

902. [Wydarzenie [103002] — nazwa] 광신
   źródło: ActionEvents.json :: dataList[id=103002].name
   limit: do 40 znaków
   EN: Fanaticism
   PL: Fanatyzm
903. [Wydarzenie [103002] — podopis] 사용 안하는 선택지
   źródło: ActionEvents.json :: dataList[id=103002].subDesc
   (powtórzenie elementu 894 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
904. [Wydarzenie [103002] — opis] N사 심문관이 의체 인간들을 고문하고 있다.\n싱클레어가 분노와 공포로 떠는 것이 느껴진다.\n어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=103002].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: N Corp. Inquisitors are torturing prosthetic people.\nYou see Sinclair tremble with fear and anger.\nWhat will you do?
   PL: Inkwizytorzy N Corp. torturują ludzi z protezami.\nCzuję, jak Sinclair drży z gniewu i strachu.\nCo robić?
905. [Wydarzenie [103002] — opcja 1 — opcja wyboru] 고문이 끝나길 기다린다.
   źródło: ActionEvents.json :: dataList[id=103002].options[#0].message
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Wydarzenie [103002] — opcja 1 — wariant 1 — rezultat wyboru] 괴롭겠지만 저들을 막으면 불필요한 싸움이 생길 것 같다.\n고문이 끝나길 기다리자.
   źródło: ActionEvents.json :: dataList[id=103002].options[#0].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As painful as it is to watch, it might cause unnecessary conflict.\nWe should wait for them to finish.
   PL: To bolesne, ale jeśli ich powstrzymamy, wywiąże się niepotrzebna walka.\nZaczekajmy, aż tortury się skończą.
907. [Wydarzenie [103002] — opcja 2 — opcja wyboru] 고문을 막는다.
   źródło: ActionEvents.json :: dataList[id=103002].options[#1].message
   (powtórzenie elementu 814 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Wydarzenie [103002] — opcja 2 — wariant 1 — rezultat wyboru] 불필요한 싸움이 생기더라도 지켜볼 수 만은 없겠지.\n싱클레어가 결의를 다지며 무기를 쥐었다.
   źródło: ActionEvents.json :: dataList[id=103002].options[#1].result[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We can’t just sit back and watch, even if it means getting into a fight we could avoid.\nDetermined, Sinclair gripped his weapon.
   PL: Nawet jeśli wywiąże się niepotrzebna walka, nie możemy tylko patrzeć.\nSinclair z determinacją chwycił broń.

## Wydarzenie interaktywne [103006]: Test of Worthiness (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

909. [Wydarzenie [103006] — nazwa] 자격 시험
   źródło: ActionEvents.json :: dataList[id=103006].name
   limit: do 40 znaków
   EN: Test of Worthiness
   PL: Próba godności
910. [Wydarzenie [103006] — podopis] 사용 안하는 선택지
   źródło: ActionEvents.json :: dataList[id=103006].subDesc
   (powtórzenie elementu 894 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Wydarzenie [103006] — opis] 기이한 외형의 N사의 심문관들이 문 앞을 지키고 있다.\n\n'이 곳은….특별한 이들만…. 들어갈 수 있는 곳이다.'\n\n'지나가려면….. 자격…..을 보여라.'\n\n어떻게 해야 할까?
   źródło: ActionEvents.json :: dataList[id=103006].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Strangely shaped N Corp. Inquisitors guard the gate.\n\n“Only… those with worth… may enter.”\n\n“To pass… you will show… your worth.”\n\nWhat will you do?
   PL: Drzwi strzegą Inkwizytorzy N Corp. o osobliwym wyglądzie.\n\n“Tu… wejść mogą… tylko wyjątkowi.”\n\n“By przejść… okażcie… że jesteście godni.”\n\nCo robić?
912. [Wydarzenie [103006] — opcja 1 — opcja wyboru] 의식에 통과한 증표를 보여준다.
   źródło: ActionEvents.json :: dataList[id=103006].options[#0].message
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
913. [Wydarzenie [103006] — opcja 1 — wariant 1 — rezultat wyboru] 심문관에게 의식에 통과한 증표들을 보여주었다.\n심문관들이 조용히 문을 열었다.\n문을 건너는 우리에게 무언가를 건네주었다.
   źródło: ActionEvents.json :: dataList[id=103006].options[#0].result[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You showed the Inquisitors the tokens you got from those rituals.\n\nThey silently opened the door.\nAs you passed through, they gave you something.
   PL: Pokazałem Inkwizytorom dowody przejścia obrzędów.\nInkwizytorzy w milczeniu otworzyli drzwi.\nGdy przechodziliśmy, coś nam wręczyli.
914. [Wydarzenie [103006] — opcja 2 — opcja wyboru] 화술로 승부한다.
   źródło: ActionEvents.json :: dataList[id=103006].options[#1].message
   (powtórzenie elementu 888 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Wydarzenie [103006] — opcja 3 — opcja wyboru] 무력으로 해결한다.
   źródło: ActionEvents.json :: dataList[id=103006].options[#2].message
   (powtórzenie elementu 890 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
916. [Wydarzenie [103006] — opcja 3 — wariant 1 — rezultat wyboru] 해볼 수 있는 건 싸우는 것 뿐이다.\n무력으로 해결하자.
   źródło: ActionEvents.json :: dataList[id=103006].options[#2].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All we can do is fight.\nLet’s handle this with violence.
   PL: Pozostaje tylko walka.\nRozwiążmy to siłą.

## Wydarzenie interaktywne [800201]: 아즈텍원판 선택지1 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

917. [Wydarzenie [800201] — nazwa] 아즈텍원판 선택지1
   źródło: ActionEvents.json :: dataList[id=800201].name
   limit: do 40 znaków
   EN: 아즈텍원판 선택지1
   PL: Aztecki dysk: wybór 1
918. [Wydarzenie [800201] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=800201].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Wydarzenie [800201] — opis] 화를 가라 앉히는 방법은 많지만,\n이 환상체는 선물을 가장 좋아하는 것 같아.\n갓짜낸 혈액을 주면 화가 풀릴지도 몰라.
   źródło: ActionEvents.json :: dataList[id=800201].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are many ways to calm one down,\nbut this Abnormality seems to like gifts the most.\nA fresh batch of blood might be able to appease it.
   PL: Gniew można ugasić na wiele sposobów,\nale ta Anomalia chyba najbardziej lubi prezenty.\nMoże świeżo utoczona krew ją udobrucha.
920. [Wydarzenie [800201] — opcja 1 — opcja wyboru] 토우를 바친다.
   źródło: ActionEvents.json :: dataList[id=800201].options[#0].message
   limit: do 120 znaków
   EN: Offer a clay doll.
   PL: Złożyć w ofierze glinianą lalkę.
921. [Wydarzenie [800201] — opcja 1 — wariant 1 — rezultat wyboru] 살아있는 토우를 환상체에게 선물로 줬어.\n만족한 환상체가 잠시 나마 온순해졌어.
   źródło: ActionEvents.json :: dataList[id=800201].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gave a living clay doll as tribute.\nSatiated, the Abnormality calmed down for a moment.
   PL: Daliśmy Anomalii w darze żywą glinianą lalkę.\nZadowolona Anomalia choć na chwilę złagodniała.
922. [Wydarzenie [800201] — opcja 2 — opcja wyboru] 수감자를 바친다.
   źródło: ActionEvents.json :: dataList[id=800201].options[#1].message
   (powtórzenie elementu 692 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [800203]: 아즈텍원판 선택지3 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

923. [Wydarzenie [800203] — nazwa] 아즈텍원판 선택지3
   źródło: ActionEvents.json :: dataList[id=800203].name
   limit: do 40 znaków
   EN: 아즈텍원판 선택지3
   PL: Aztecki dysk: wybór 3
924. [Wydarzenie [800203] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=800203].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
925. [Wydarzenie [800203] — opis] 불꽃의 힘을 꺾으려면 차가운 물이 필요할 거야.\n우리는 물이 없으니까, 차가운 사람을 선물로 주자.
   źródło: ActionEvents.json :: dataList[id=800203].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To weaken the flame, you’ll need cool water.\nSince we aren’t carrying any buckets of water, we should offer up someone cool instead.
   PL: Żeby osłabić płomień, potrzeba zimnej wody.\nWody nie mamy, więc dajmy jej w darze kogoś zimnego.
926. [Wydarzenie [800203] — opcja 1 — opcja wyboru] 토우를 바친다.
   źródło: ActionEvents.json :: dataList[id=800203].options[#0].message
   (powtórzenie elementu 920 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Wydarzenie [800203] — opcja 1 — wariant 1 — rezultat wyboru] 살아있는 토우를 환상체에게 선물로 줬어.\n불꽃이 자그맣게 사그라들었어.
   źródło: ActionEvents.json :: dataList[id=800203].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You gave a living clay doll as tribute.\nThe flame shrunk to a flicker.
   PL: Daliśmy Anomalii w darze żywą glinianą lalkę.\nPłomień przygasł i zmalał.
928. [Wydarzenie [800203] — opcja 2 — opcja wyboru] 수감자를 바친다.
   źródło: ActionEvents.json :: dataList[id=800203].options[#1].message
   (powtórzenie elementu 692 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [800205]: 아즈텍원판 선택지5 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

929. [Wydarzenie [800205] — nazwa] 아즈텍원판 선택지5
   źródło: ActionEvents.json :: dataList[id=800205].name
   limit: do 40 znaków
   EN: 아즈텍원판 선택지5
   PL: Aztecki dysk: wybór 5
930. [Wydarzenie [800205] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=800205].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Wydarzenie [800205] — opis] 별들이 반짝이고 있어.\n별빛이 반짝이면 모두의 눈을 앗아가 버릴 거야.\n별들은 어떤 선물을 좋아할까?
   źródło: ActionEvents.json :: dataList[id=800205].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The stars are twinkling.\nWhen they shine, they’ll rob us all of our sight.\nWhat gift would the stars like?
   PL: Gwiazdy migoczą.\nGdy rozbłysną, odbiorą wszystkim wzrok.\nJaki dar spodobałby się gwiazdom?
932. [Wydarzenie [800205] — opcja 1 — opcja wyboru] 수감자를 바친다.
   źródło: ActionEvents.json :: dataList[id=800205].options[#0].message
   (powtórzenie elementu 692 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [801201]: 강화인간 선택지1 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

933. [Wydarzenie [801201] — nazwa] 강화인간 선택지1
   źródło: ActionEvents.json :: dataList[id=801201].name
   limit: do 40 znaków
   EN: 강화인간 선택지1
   PL: Wzmocniony człowiek: wybór 1
934. [Wydarzenie [801201] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=801201].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Wydarzenie [801201] — opis] 강화 인간이 다시 살아나는 이유가 뭘까?\n수감자들은 수군거렸어.\n\n'어쩌면 살아있지 않은 것은 아니겠소.\n그러니 죽지도 않는 것이겠지.'\n\n'아니, 그런 철학적인 이야기가 아니잖아요.'\n\n'으음~ 무너진 벽돌이 다시 쌓아지는 느낌인 것 같은데.'\n\n'…뒷 쪽에 있는 공장에서 무슨 소리가 들리는 것 같아요.'\n\n마지막 수감자의 말에 모두가 강화 인간의 너머를 바라 보았어.\n방금 까지 아무런 소리도 들리지 않았던 공장에서, 철이 부딪히는 소리가 나고 있었지.\n\n저 수상한 공장을 조사해볼까?
   źródło: ActionEvents.json :: dataList[id=801201].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: How do those cyborgs keep coming back?\nThe Sinners were discussing.\n\n“Perhaps those beings are not alive.\nThat way, they would not be able to die.”\n\n“No, we’re not getting philosophical here.”\n\n“Hmm~ To me, it looked like rebuilding a brick wall.”\n\n“…I think I’m hearing something from that factory in the back.”\n\nThe group turned their gaze to the factory behind the cyborgs.\nMetallic clanking could be heard from the place that was quiet until moments ago.\n\nMaybe you should take a look at that shady facility?
   PL: Dlaczego wzmocnieni ludzie wciąż wstają z martwych?\nGrzesznicy szeptali między sobą.\n\n“Być może nie są oni żywi.\nA skoro tak, nie mogą też umrzeć.”\n\n“Nie, przecież nie chodzi o rozważania filozoficzne.”\n\n“Hmm~ Mnie to wygląda, jakby rozwalony mur sam się z powrotem układał z cegieł.”\n\n“…Chyba coś słychać z fabryki z tyłu.”\n\nNa słowa ostatniego Grzesznika wszyscy spojrzeli ponad wzmocnionych ludzi.\nZ fabryki, z której przed chwilą nie dochodził żaden dźwięk, dobiegał szczęk żelaza.\n\nMoże zbadać tę podejrzaną fabrykę?
936. [Wydarzenie [801201] — opcja 1 — opcja wyboru] 공장을 조사한다.
   źródło: ActionEvents.json :: dataList[id=801201].options[#0].message
   limit: do 120 znaków
   EN: Investigate the factory.
   PL: Zbadać fabrykę.
937. [Wydarzenie [801201] — opcja 1 — wariant 1 — rezultat wyboru] 공장을 조사하기로 했어.\n하지만 강화 인간을 그냥 무시하고 지나가기에는 너무 위험한 것 같아.\n\n저 중에 가장 큰 강화 인간을 무력화 시키면 지나갈 틈을 만들 수 있지 않을까?
   źródło: ActionEvents.json :: dataList[id=801201].options[#0].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You decided to check out the factory.\nBut, you might want to do something about the cyborgs first, just to be safe.\n\nPerhaps you could earn enough time to get through by incapacitating the biggest one?
   PL: Postanowiliśmy zbadać fabrykę.\nAle przejść obok wzmocnionych ludzi, ot tak ich ignorując, to chyba zbyt niebezpieczne.\n\nMoże jeśli unieszkodliwimy największego z nich, zrobi się luka, przez którą się prześlizgniemy?
938. [Wydarzenie [801201] — opcja 2 — opcja wyboru] 위험한 곳을 갈 수 없다. 이대로 싸운다.
   źródło: ActionEvents.json :: dataList[id=801201].options[#1].message
   limit: do 120 znaków
   EN: We can’t walk into unknown danger like that. Keep fighting them.
   PL: Nie pójdziemy w niebezpieczne miejsce. Walczymy dalej.
939. [Wydarzenie [801201] — opcja 2 — wariant 1 — rezultat wyboru] '굳이 그런 데를 기어들어 가야겠어?'\n\n수감자 중 하나가 퉁명스럽게 말했어.\n그 말 대로야. 굳이 위험을 감수할 필요는 없지.\n\n계속 부활한다면, 부활할 수 없을 때까지 해치우면 그만일테니까.
   źródło: ActionEvents.json :: dataList[id=801201].options[#1].result[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Do we really have to crawl into a place like that?”\n\nOne Sinner spoke bluntly.\nThey make a good point. No need to take risks.\n\nIf they keep coming back, we’ll just keep on beating them until they don’t.
   PL: “Naprawdę musimy się pchać w takie miejsce?”\n\nburknął jeden z Grzeszników.\nMa rację. Nie ma potrzeby ryzykować.\n\nSkoro ciągle wstają z martwych, wystarczy ich bić, aż już nie wstaną.

## Wydarzenie interaktywne [801202]: 강화인간 선택지2 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

940. [Wydarzenie [801202] — nazwa] 강화인간 선택지2
   źródło: ActionEvents.json :: dataList[id=801202].name
   limit: do 40 znaków
   EN: 강화인간 선택지2
   PL: Wzmocniony człowiek: wybór 2
941. [Wydarzenie [801202] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=801202].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Wydarzenie [801202] — opis] 계획한 대로, 가장 거대한 강화 인간을 무력화 하자 틈이 생겼어.\n\n'여, 여기는…'\n\n'장난감 공장 같이 생겼군.'\n\n눈 앞에 있는 거대한 기계를 보며 수감자들은 다들 한 마디씩 꺼내고 있어.\n\n'아! 이것 좀 보게나!'\n\n수감자가 가리킨 곳에는 여러 버튼이 있는 조작 장치가 있었어.\n\n<당신은 당신이 서 있는 도시를 사랑합니까?>\n\n무얼 누르는 게 좋을까?
   źródło: ActionEvents.json :: dataList[id=801202].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Pinning down the largest cyborg as planned, you got to the factory in time.\n\n“Huh, this is…”\n\n“Looks like some kind of toy plant.”\n\nThe Sinners comment on the huge mechanism.\n\n“Ah! Come behold this curiosity!”\n\nThe Sinner pointed to a control panel with several buttons attached to it.\n\n<DO YOU LOVE THE CITY YOU LIVE IN?>\n\nWhat should you press?
   PL: Zgodnie z planem unieszkodliwiliśmy największego wzmocnionego człowieka i zrobiła się luka.\n\n“C-co to za miejsce…”\n\n“Wygląda na fabrykę zabawek.”\n\nPatrząc na olbrzymią maszynę, Grzesznicy rzucają po kilka słów.\n\n“Ach! Spójrzcie jeno na to!”\n\nGrzesznik wskazał pulpit sterowniczy z kilkoma przyciskami.\n\n<Czy kochasz Miasto, w którym stoisz?>\n\nCo nacisnąć?
943. [Wydarzenie [801202] — opcja 1 — opcja wyboru] 그렇다.
   źródło: ActionEvents.json :: dataList[id=801202].options[#0].message
   limit: do 120 znaków
   EN: Yes.
   PL: Tak.
944. [Wydarzenie [801202] — opcja 1 — podpowiedź efektu] 강화를 진행하는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801202].options[#0].messageDesc
   limit: do 120 znaków
   EN: Press the button to proceed.
   PL: Nacisnąć przycisk, który kontynuuje wzmocnienie.
945. [Wydarzenie [801202] — opcja 1 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.\n생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801202].options[#0].result[#1]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Abnormal input.\n\n“Huh? Now I can’t press any of these…”\n\nCommencing site burial in 3, 2…\n\n“Outta here!!”\n\nAfter a short notice, the factory exploded with a massive bang.\nYou managed to stop it from working, but the Sinners were caught up in the explosion as well.\n\nLooks like you should get out of here first, don’t you think?
   PL: Nietypowe dane wejściowe.\n\n“Co jest? Żaden przycisk nie daje się wcisnąć…”\n\nRozpoczynam zasypywanie obiektu. 3, 2…\n\n“Do tyłu, biegiem!!”\n\nMaszyny ledwie zdążyły zawyć alarmem, a obiekt wyleciał w powietrze z potężnym hukiem.\nTak jak chcieliśmy, urządzenie stanęło, ale wybuch mocno poturbował Grzeszników.\n\nNajpierw trzeba się chyba stąd wydostać, prawda?
946. [Wydarzenie [801202] — opcja 2 — opcja wyboru] 아니다.
   źródło: ActionEvents.json :: dataList[id=801202].options[#1].message
   limit: do 120 znaków
   EN: No.
   PL: Nie.
947. [Wydarzenie [801202] — opcja 2 — podpowiedź efektu] 강화를 멈추는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801202].options[#1].messageDesc
   limit: do 120 znaków
   EN: Press the button to stop.
   PL: Nacisnąć przycisk, który zatrzymuje wzmocnienie.
948. [Wydarzenie [801202] — opcja 2 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.\n생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801202].options[#1].result[#1]
   (powtórzenie elementu 945 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
949. [Wydarzenie [801202] — opcja 2 — wariant 3 — rezultat wyboru] 3회 입력을 확인하였습니다.\n비상 규칙 3호, 시설 가동이 중지됩니다.\n\n''멈춘 모양이군.'\n\n기계들은 기이잉 거리는 소리를 내더니, 이내 움직임을 멈췄어.\n앞으로는 더 이상, 강화 인간들이 되살아 나진 않겠지.\n다시 공장 밖으로 나가볼까?
   źródło: ActionEvents.json :: dataList[id=801202].options[#1].result[#2]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Detected three inputs.\nOperating Emergency Protocol #3: Facility Shutdown.\n\n“Looks like it’s stopped.”\n\nThe machines whirred for a short while before stopping.\nWith that, the cyborgs should no longer revive.\n\nLet’s step outside the factory, shall we?
   PL: Potwierdzono 3 wprowadzenia.\nProcedura awaryjna nr 3: wstrzymanie pracy obiektu.\n\n“Chyba stanęło.”\n\nMaszyny zazgrzytały przeciągle, po czym zamarły.\nOd teraz wzmocnieni ludzie nie będą już wstawać z martwych.\nWyjdziemy z powrotem z fabryki?

## Wydarzenie interaktywne [801203]: 강화인간 선택지2-그렇다 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

950. [Wydarzenie [801203] — nazwa] 강화인간 선택지2-그렇다
   źródło: ActionEvents.json :: dataList[id=801203].name
   limit: do 40 znaków
   EN: 강화인간 선택지2-그렇다
   PL: Wzmocniony człowiek: wybór 2 (tak)
951. [Wydarzenie [801203] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=801203].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Wydarzenie [801203] — opis] 강화를 진행합니다.\n\n당신은\n강해져야\n합니다.\n\n추가 입력을 진행해주십시오.\n\n<당신은 당신이 서 있는 도시를 사랑합니까?>\n\n무얼 누르는 게 좋을까?
   źródło: ActionEvents.json :: dataList[id=801203].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Continuing augmentation.\n\nYou\nmust\nbecome\nstrong.\n\nPlease proceed with the input.\n\n<DO YOU LOVE THE CITY YOU LIVE IN?>\n\nWhat should you press?
   PL: Kontynuuję wzmocnienie.\n\nMusisz\nnabrać\nsiły.\n\nProszę kontynuować wprowadzanie.\n\n<Czy kochasz Miasto, w którym stoisz?>\n\nCo nacisnąć?
953. [Wydarzenie [801203] — opcja 1 — opcja wyboru] 그렇다.
   źródło: ActionEvents.json :: dataList[id=801203].options[#0].message
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [Wydarzenie [801203] — opcja 1 — podpowiedź efektu] 강화를 진행하는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801203].options[#0].messageDesc
   (powtórzenie elementu 944 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Wydarzenie [801203] — opcja 1 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.\n생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801203].options[#0].result[#1]
   (powtórzenie elementu 945 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Wydarzenie [801203] — opcja 2 — opcja wyboru] 아니다.
   źródło: ActionEvents.json :: dataList[id=801203].options[#1].message
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Wydarzenie [801203] — opcja 2 — podpowiedź efektu] 강화를 멈추는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801203].options[#1].messageDesc
   (powtórzenie elementu 947 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Wydarzenie [801203] — opcja 2 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.\n생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801203].options[#1].result[#1]
   (powtórzenie elementu 945 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Wydarzenie [801203] — opcja 2 — wariant 3 — rezultat wyboru] 3회 입력을 확인하였습니다.\n비상 규칙 3호, 시설 가동이 중지됩니다.\n\n''멈춘 모양이군.'\n\n기계들은 기이잉 거리는 소리를 내더니, 이내 움직임을 멈췄어.\n앞으로는 더 이상, 강화 인간들이 되살아 나진 않겠지.\n다시 공장 밖으로 나가볼까?
   źródło: ActionEvents.json :: dataList[id=801203].options[#1].result[#2]
   (powtórzenie elementu 949 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [801204]: 강화인간 선택지2-아니다 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

960. [Wydarzenie [801204] — nazwa] 강화인간 선택지2-아니다
   źródło: ActionEvents.json :: dataList[id=801204].name
   limit: do 40 znaków
   EN: 강화인간 선택지2-아니다
   PL: Wzmocniony człowiek: wybór 2 (nie)
961. [Wydarzenie [801204] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=801204].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Wydarzenie [801204] — opis] 잘못된 입력입니다.\n\n당신은\n강해져야\n합니다.\n\n다시 입력을 진행해주십시오.\n\n주의! 해당 버튼이 3회 입력될 경우, 시설 가동이 중지됨을 고지합니다.\n\n<당신은 당신이 서 있는 도시를 사랑합니까?>\n\n무얼 누르는 게 좋을까?
   źródło: ActionEvents.json :: dataList[id=801204].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Incorrect input.\n\nYou\nmust\nbecome\nstrong.\n\nPlease input your answer again.\n\nWARNING: Pressing the button three times will cause the facility to shut down.\n\n<DO YOU LOVE THE CITY YOU LIVE IN?>\n\nWhat should you press?
   PL: Błędne dane wejściowe.\n\nMusisz\nnabrać\nsiły.\n\nProszę ponowić wprowadzanie.\n\nUwaga! Trzykrotne naciśnięcie tego przycisku spowoduje wstrzymanie pracy obiektu.\n\n<Czy kochasz Miasto, w którym stoisz?>\n\nCo nacisnąć?
963. [Wydarzenie [801204] — opcja 1 — opcja wyboru] 그렇다.
   źródło: ActionEvents.json :: dataList[id=801204].options[#0].message
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Wydarzenie [801204] — opcja 1 — podpowiedź efektu] 강화를 진행하는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801204].options[#0].messageDesc
   (powtórzenie elementu 944 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Wydarzenie [801204] — opcja 1 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.\n생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801204].options[#0].result[#1]
   (powtórzenie elementu 945 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
966. [Wydarzenie [801204] — opcja 2 — opcja wyboru] 아니다.
   źródło: ActionEvents.json :: dataList[id=801204].options[#1].message
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [Wydarzenie [801204] — opcja 2 — podpowiedź efektu] 강화를 멈추는 버튼을 누른다.
   źródło: ActionEvents.json :: dataList[id=801204].options[#1].messageDesc
   (powtórzenie elementu 947 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Wydarzenie [801204] — opcja 2 — wariant 2 — rezultat wyboru] 비정상적인 입력입니다.\n\n''뭐야? 버튼이 하나도 안 눌리는데…'\n\n시설 매몰을 시작합니다. 3, 2…\n\n'뒤로 뛰어!!'\n\n기계들이 경고음을 낸 것도 잠시, 시설은 커다란 폭음과 함께 터져버렸어.생각한 대로 장치를 멈추게는 했지만, 폭발에 수감자들의 꼴도 엉망이 되어 버렸어.\n\n우선은 여기를 벗어나는게 급선무인 것 같지?
   źródło: ActionEvents.json :: dataList[id=801204].options[#1].result[#1]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Abnormal input.\n\n“Huh? Now I can’t press any of these…”\n\nCommencing site burial in 3, 2…\n\n“Outta here!!”\n\nAfter a short notice, the factory exploded with a massive bang.\nYou managed to stop it from working, but the Sinners were caught up in the explosion as well.\n\nLooks like you should get out of here first, don’t you think?
   PL: Nietypowe dane wejściowe.\n\n“Co jest? Żaden przycisk nie daje się wcisnąć…”\n\nRozpoczynam zasypywanie obiektu. 3, 2…\n\n“Do tyłu, biegiem!!”\n\nMaszyny ledwie zdążyły zawyć alarmem, a obiekt wyleciał w powietrze z potężnym hukiem. Tak jak chcieliśmy, urządzenie stanęło, ale wybuch mocno poturbował Grzeszników.\n\nNajpierw trzeba się chyba stąd wydostać, prawda?
969. [Wydarzenie [801204] — opcja 2 — wariant 3 — rezultat wyboru] 3회 입력을 확인하였습니다.\n비상 규칙 3호, 시설 가동이 중지됩니다.\n\n'멈춘 모양이군.'\n\n기계들은 기이잉 거리는 소리를 내더니, 이내 움직임을 멈췄어.\n앞으로는 더 이상, 강화 인간들이 되살아 나진 않겠지.\n다시 공장 밖으로 나가볼까?
   źródło: ActionEvents.json :: dataList[id=801204].options[#1].result[#2]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Detected three inputs.\nOperating Emergency Protocol #3: Facility Shutdown.\n\n“Looks like it’s stopped.”\n\nThe machines whirred for a short while before stopping.\nWith that, the cyborgs should no longer revive.\n\nLet’s step outside the factory, shall we?
   PL: Potwierdzono 3 wprowadzenia.\nProcedura awaryjna nr 3: wstrzymanie pracy obiektu.\n\n“Chyba stanęło.”\n\nMaszyny zazgrzytały przeciągle, po czym zamarły.\nOd teraz wzmocnieni ludzie nie będą już wstawać z martwych.\nWyjdziemy z powrotem z fabryki?

## Wydarzenie interaktywne [801501]: 분홍신 선택지1 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

970. [Wydarzenie [801501] — nazwa] 분홍신 선택지1
   źródło: ActionEvents.json :: dataList[id=801501].name
   limit: do 40 znaków
   EN: 분홍신 선택지1
   PL: Różowe Trzewiki: wybór 1
971. [Wydarzenie [801501] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=801501].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
972. [Wydarzenie [801501] — opis] 흔들리는 리본 사이 사이에는 목소리가 지나다니고 있어.\n\n'네가 바라는 욕망은 뭐니?'\n\n'나를 신어.'\n\n'네가 원하는 곳으로 데려다 줄게.'\n\n어떻게 들어도 수상쩍은 이야기지만, 수감자들은 어째서 인지 쉽게 결정을 내리지 못하는 분위기야.\n\n그럼, 어떻게 해야할까?
   źródło: ActionEvents.json :: dataList[id=801501].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A voice travels between the fluttering ribbons.\n\n“What is your desire?”\n\n“Put me on.”\n\n“I’ll carry you wherever you wish to go.”\n\nThe suggestions are incredibly suspicious, but for some reason, the Sinners are struggling to decide what to do.\n\nWhat do you say?
   PL: Między powiewającymi wstążkami przemyka głos.\n\n“Czego pragniesz?”\n\n“Włóż mnie.”\n\n“Zaniosę cię, dokąd zechcesz.”\n\nJak tego nie słuchać, brzmi to podejrzanie, ale Grzesznicy z jakiegoś powodu nie potrafią się zdecydować.\n\nCo zatem zrobić?
973. [Wydarzenie [801501] — opcja 1 — opcja wyboru] 분홍신을 신는다,
   źródło: ActionEvents.json :: dataList[id=801501].options[#0].message
   limit: do 120 znaków
   EN: Put on the shoes.
   PL: Włożyć różowe trzewiki.
974. [Wydarzenie [801501] — opcja 1 — wariant 1 — rezultat wyboru] '아… 좋은데.'\n\n'감촉이 매끈매끈해.'\n\n수감자들은 저마다 황홀하다는 투로 말을 내뱉었어.\n그 리본들은 어느새 반짝이는 분홍색 구두로 변해버렸지.\n\n이제 모두가 바라는 곳으로 갈 수 있을 거야.\n\n아마도.
   źródło: ActionEvents.json :: dataList[id=801501].options[#0].result[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Yeah… This is good.”\n\n“It’s all smooth.”\n\nThe Sinners expressed their fascination.\nThose ribbons had turned into shiny pairs of pink shoes.\n\nNow, everyone will be able to go wherever they want.\n\nProbably.
   PL: “Ach… Jak dobrze.”\n\n“Takie gładziutkie.”\n\nGrzesznicy jeden po drugim wzdychali z zachwytem.\nWstążki w mgnieniu oka zmieniły się w lśniące różowe trzewiki.\n\nTeraz wszyscy będą mogli pójść, dokąd zapragną.\n\nPrawdopodobnie.
975. [Wydarzenie [801501] — opcja 2 — opcja wyboru] 거절한다.
   źródło: ActionEvents.json :: dataList[id=801501].options[#1].message
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [201001]: Vending Machine and Oceanic Waves (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

976. [Wydarzenie [201001] — nazwa] 파도소리가 들려오는 자판기
   źródło: ActionEvents.json :: dataList[id=201001].name
   limit: do 50 znaków
   EN: Vending Machine and Oceanic Waves
   PL: Automat z szumem fal
977. [Wydarzenie [201001] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=201001].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Wydarzenie [201001] — opis] 마침, 앞은 깔끔한 공터라 이곳에서 수감자들을 쉬어가게 해도 좋을 것 같다.\n\n자판기 앞에 서 보니 여러가지 버튼들이 늘어서 있다.\n음료의 모습도 보이기는 하지만, 하나 같이 정체를 알 수가 없는 그림들 뿐이다.\n어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=201001].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see an empty lot ahead where the Sinners can take a rest.\n\nThere, you find a vending machine with a number of buttons on it.\nYou see drinks as well, but you can’t recognize what they’re supposed to depict.\nWhat will you do?
   PL: Akurat przed nami jest pusty plac, można by tu dać Grzesznikom odpocząć.\n\nStaję przed automatem: rzędy najróżniejszych przycisków.\nWidać też napoje, ale z obrazków nie sposób odgadnąć, co to właściwie jest.\nCo zrobić?
979. [Wydarzenie [201001] — opcja 1 — opcja wyboru] 위험 감수를 할 필요는 없다. 그냥 수감자들을 쉬게 해야겠다.
   źródło: ActionEvents.json :: dataList[id=201001].options[#0].message
   limit: do 120 znaków
   EN: No need to take risks. Just rest here with the Sinners.
   PL: Nie ma co ryzykować. Po prostu dam Grzesznikom odpocząć.
980. [Wydarzenie [201001] — opcja 1 — wariant 1 — rezultat wyboru] 적당한 시간이 흘렀다.\n\n푹 쉰 덕분일까,\n다들 개운한 표정이다.
   źródło: ActionEvents.json :: dataList[id=201001].options[#0].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Some time passed.\n\nThanks to the respite, the group seems to have some energy back.
   PL: Minęło trochę czasu.\n\nMoże dzięki porządnemu odpoczynkowi\nwszyscy wyglądają na rześkich.
981. [Wydarzenie [201001] — opcja 2 — opcja wyboru] 다들 고생했으니, 성심껏 좋아할만한 걸 골라 뽑아가자.
   źródło: ActionEvents.json :: dataList[id=201001].options[#1].message
   limit: do 120 znaków
   EN: Get some drinks they might like, as a treat.
   PL: Wszyscy się namęczyli, więc starannie wybiorę coś, co im posmakuje.
982. [Wydarzenie [201001] — opcja 2 — wariant 1 — rezultat wyboru] 운이 좋게도,\n골라갔던 음료가 모두의 입에 맞은 모양이다.\n\n쉬고 일어난 수감자들의 모습에 활력이 넘치는 것 같다.\n아무래도 괴상한 음료를 뽑은 것 같다.\n표정을 잔뜩 구기면서 저마다 음료를 내뱉거나 하고 있다. \n쉬고 일어난 수감자들의 모습도 무언가 찌뿌둥해보인다. \n탈이라도 안나서 다행이야...
   źródło: ActionEvents.json :: dataList[id=201001].options[#1].result[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With just a single press,\nthe machine ejected one can after another.\n\nAll the cans are purple.\n\nYou can’t fathom the meaning of the ships and grapes doodled on them,\nbut they somehow feel familiar, and well… cheery.\n\nThey should be okay to drink.\n\nYou passed the cans out to the Sinners.
   PL: Na szczęście\nwybrane napoje chyba wszystkim przypadły do gustu.\n\nGrzesznicy wstają po odpoczynku pełni wigoru.\nWygląda na to, że trafiłem na jakieś dziwaczne napoje.\nWszyscy okropnie się krzywią, niektórzy wypluwają napój. \nGrzesznicy wstają po odpoczynku jacyś obolali i markotni. \nDobrze chociaż, że nikomu nic się nie stało…

## Wydarzenie interaktywne [201002]: Mirror Room (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

983. [Wydarzenie [201002] — nazwa] 거울의 방
   źródło: ActionEvents.json :: dataList[id=201002].name
   limit: do 40 znaków
   EN: Mirror Room
   PL: Pokój luster
984. [Wydarzenie [201002] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=201002].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [201003]: 강화앰플교환삽입소 (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

985. [Wydarzenie [201003] — nazwa] 강화앰플교환삽입소
   źródło: ActionEvents.json :: dataList[id=201003].name
   limit: do 40 znaków
   EN: 강화앰플교환삽입소
   PL: Punkt wymiany ampułek wzmacniających
986. [Wydarzenie [201003] — podopis] 사용 안하는 텍스트
   źródło: ActionEvents.json :: dataList[id=201003].subDesc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Wydarzenie interaktywne [910301]: The Chicken Strife (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

987. [Wydarzenie [910301] — nazwa] 치킨파
   źródło: ActionEvents.json :: dataList[id=910301].name
   limit: do 40 znaków
   EN: The Chicken Strife
   PL: Stronnictwo Chicken
988. [Wydarzenie [910301] — opis] 길을 막고 있는 자들이 눈에 띈다.\n책상에 마주 앉아 서로에게 고함을 치고 있다.\n"이 풍부한 육즙을 봐! 줄줄 흘러내리면서 강조되는 살코기 결... 이게 참 치킨이지!"\n"틀렸다. 기름기 한톨 찾아볼 수 없는 담백한 이 맛. 이게 진짜 치킨이지."\n둘은 동시에 이쪽을 바라보며 말한다.\n"거기 너! 둘 중 뭐가 더 맛있나!"
   źródło: ActionEvents.json :: dataList[id=910301].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Some folks are blocking the way.\nThey’re sitting on a deck, yelling at each other.\n“Look at this succulent piece! The rich juice running down the fibers of luscious meat… This is what chicken is about!”\n“Wrong. This piece has a clean taste, with not an ounce of grease tainting the tongue. This is the real deal.”\nThe two turn around at the same time to face you.\n“You there! Tell us which is better!”
   PL: Drogę tarasują jakieś postacie.\nSiedzą naprzeciw siebie przy stole i przekrzykują się nawzajem.\n“Patrz, jaki soczysty! Sok spływa strużkami i podkreśla włókna mięsa… To jest prawdziwy kurczak!”\n“Błąd. Ten delikatny smak bez grama tłuszczu. Oto prawdziwy kurczak.”\nObaj jednocześnie spoglądają w naszą stronę.\n“Ty tam! Co jest smaczniejsze?!”
989. [Wydarzenie [910301] — opcja 1 — opcja wyboru] 모두 같은 치킨이다.
   źródło: ActionEvents.json :: dataList[id=910301].options[#0].message
   limit: do 120 znaków
   EN: Chicken’s chicken, duh.
   PL: Kurczak to kurczak.
990. [Wydarzenie [910301] — opcja 1 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910301].options[#0].messageDesc
   limit: do 120 znaków
   EN: Gain an E.G.O Gift.
   PL: Otrzymujesz E.G.O Gift
991. [Wydarzenie [910301] — opcja 1 — wariant 1 — rezultat wyboru] "그건... 그렇지."\n"반박할 수 없는 정론이로군."\n그들은 삿대질 하던 손을 내리고 흥분을 가라앉혔다.\n"이상한걸로 싸우고 있었군, 그래."\n"그래... 진리는 치킨이 언제나 옳다는 것인데."\n그들은 뜨거운 악수를 나누더니, 가운데 놓인 치킨을 버켓 째로 우리에게 주었다.\n"현명한 자는 둘 다 먹을 자격이 있지. 받아주길 바란다."
   źródło: ActionEvents.json :: dataList[id=910301].options[#0].result[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “That’s… true.”\n“An irrefutable point.”\nThey lowered their hands and settled down.\n“What a strange thing we were fighting over.”\n“They’re right… The one truth is that the chicken is always right.”\nAfter a passionate handshake, the two gave you their bucket of chicken.\n“A wise gourmet such as yourself deserves both pieces. Please, take this, we insist.”
   PL: “To… prawda.”\n“Niepodważalna racja.”\nOpuścili wycelowane w siebie palce i ochłonęli.\n“Kłóciliśmy się o jakieś dziwactwa, co?”\n“No tak… Prawda jest taka, że kurczak zawsze ma rację.”\nUścisnęli sobie gorąco dłonie i oddali nam cały kubełek kurczaka, który stał między nimi.\n“Mądrej głowie należą się oba. Przyjmij go, proszę.”
992. [Wydarzenie [910301] — opcja 2 — opcja wyboru] 육즙의 향연, 다리살이다.
   źródło: ActionEvents.json :: dataList[id=910301].options[#1].message
   limit: do 120 znaków
   EN: Gotta be the drumsticks, all rich and juicy.
   PL: Uczta soczystości, czyli udko.
993. [Wydarzenie [910301] — opcja 2 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910301].options[#1].messageDesc
   (powtórzenie elementu 990 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Wydarzenie [910301] — opcja 2 — wariant 1 — rezultat wyboru] "거봐! 다리살이 맛있다잖아!"\n"맛을 알지 못하는 자로군."\n가슴살을 쥔 자는 어이가 없다는 듯 한숨을 푹 쉬었다.\n"어이! 상이다. 네게도 다리를 하나 가질 자격이 있어."\n다리살을 쥔 자는 흡족하다는 듯 치킨이 담긴 버켓에서 다리살을 하나 꺼내 주었다.\n"앞으로도 다리살을 잘 부탁한다고!"\n뭘 부탁한다는 지는 모르겠지만, 꺼내 준 다리살을 받아들고 나왔다.
   źródło: ActionEvents.json :: dataList[id=910301].options[#1].result[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You see! The drumsticks are better!”\n“You don’t know what good taste is.”\nThe person holding a chicken breast let out a baffled sigh.\n“Ey! Here’s your reward. You deserve a drumstick of your own.”\nSatisfied, the one with a drumstick handed you another from the bucket.\n“I’m counting on you to keep that leg up!”\nUnsure of what you’re being trusted with, you left the table with the drumstick.
   PL: “No widzisz! Udko jest smaczniejsze!”\n“Ktoś, kto nie zna się na smaku.”\nTen z piersią westchnął ciężko, jakby nie wierzył własnym uszom.\n“Hej! Nagroda. Tobie też należy się udko.”\nTen z udkiem, wyraźnie zadowolony, wyjął z kubełka udko i nam je podał.\n“Liczę na ciebie w sprawie udek, także na przyszłość!”\nNie wiem, w jakiej sprawie na nas liczy, ale wzięliśmy udko i odeszliśmy.
995. [Wydarzenie [910301] — opcja 3 — opcja wyboru] 담백한 그 맛, 가슴살이다.
   źródło: ActionEvents.json :: dataList[id=910301].options[#2].message
   limit: do 120 znaków
   EN: The breast, of course, unsullied and spotless.
   PL: Delikatny smak, czyli pierś.
996. [Wydarzenie [910301] — opcja 3 — podpowiedź efektu] E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910301].options[#2].messageDesc
   (powtórzenie elementu 990 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Wydarzenie [910301] — opcja 3 — wariant 1 — rezultat wyboru] "말도 안돼! 이 육즙의 향연을 포기한다고...?"\n"육즙이 아니라 지방이다. 건강하고 담백하며, 양도 많은데다 먹기도 편한 가슴살을 선택하는 것이 합리적인 선택이지."\n가슴살을 쥔 자는 흡족하다는 듯 그렇게 읊조렸다.\n"자, 자네에게 상일세. 이 가슴살을 받게나."\n치킨이 담긴 버켓에서 커다란 가슴살이 하나 꺼내어졌다.\n"득근하시게. 건강하시고."\n득근이 무슨 말인 지는 모르겠지만, 꺼내 준 가슴살을 받아들고 나왔다.
   źródło: ActionEvents.json :: dataList[id=910301].options[#2].result[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “There ain’t no way! You’d give up this banquet of juiciness…?”\n“It’s fat, not just juice. The breast is healthy, light, comes in hefty servings, and is easy to eat—it’s obviously the reasonable choice.”\nThe person holding a piece of chicken breast pleasantly remarked.\n“Here, a reward for you. Take this breast.”\nA sizable piece was brought out of the bucket.\n“Best of luck with your gains. I hope you stay healthy.”\nUnsure of what you’re supposed to gain, you left the table with the chicken breast.
   PL: “Niemożliwe! Rezygnujesz z tej uczty soczystości…?”\n“To nie sok, tylko tłuszcz. Zdrowa, delikatna, sycąca i łatwa do jedzenia pierś to racjonalny wybór.”\nTen z piersią wyrecytował to z wyraźnym zadowoleniem.\n“Proszę, nagroda dla ciebie. Weź tę pierś.”\nZ kubełka wyjęto dużą pierś.\n“Niech masa rośnie. I dużo zdrowia.”\nNie wiem, jaka masa ma rosnąć, ale wzięliśmy pierś i odeszliśmy.

## Wydarzenie interaktywne [910302]: Tango of Poultry Passion (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

998. [Wydarzenie [910302] — nazwa] 닭의 열정적인 탱고
   źródło: ActionEvents.json :: dataList[id=910302].name
   limit: do 40 znaków
   EN: Tango of Poultry Passion
   PL: Namiętne Tango Kurczęcia
999. [Wydarzenie [910302] — opis] 시끌벅적한 공간에 조명 하나가 그 곳을 강렬하게 비추고 있다.\n마치 닭들의 무도회... 가 열리고 있는 것 같다.\n"저건 탱고로군요."\n춤인지 씨름인지 모를 무언가를 쳐다보고 있자니, 하나의 닭에게서 양념이 새어나오는 것이 보였다.\n정작 본계는 모르는 듯 한데...
   źródło: ActionEvents.json :: dataList[id=910302].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A bright spotlight shines on a portion of the noisy area.\nIt seems as though the chickens are attending a… ball.\n“That’s the tango.”\nLooking at their movements which might be a dance or a tussle, you notice sauce leaking from one of them.\nIt doesn’t seem to be aware of this…
   PL: W gwarnym wnętrzu jeden reflektor ostro oświetla parkiet.\nWygląda to na… bal kurcząt.\n“To tango, jak widzę.”\nGdy przyglądam się czemuś, co nie wiadomo, czy jest tańcem, czy zapasami, zauważam, że z jednego kurczęcia wycieka sos.\nSamo zainteresowane kurczę chyba nic nie wie…
1000. [Wydarzenie [910302] — opcja 1 — opcja wyboru] 사실대로 이야기해준다.
   źródło: ActionEvents.json :: dataList[id=910302].options[#0].message
   limit: do 120 znaków
   EN: Alert it truthfully.
   PL: Powiedzieć mu prawdę.
1001. [Wydarzenie [910302] — opcja 1 — podpowiedź efektu] 색욕 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910302].options[#0].messageDesc
   limit: do 120 znaków
   EN: Run a Lust check. Pass to gain an E.G.O Gift.
   PL: Test (Żądza). Sukces: otrzymujesz E.G.O Gift
1002. [Wydarzenie [910302] — opcja 1 — wariant 1 — rezultat wyboru] "그대!!!!! 양념이 새어나오고 있소!!!!!!"\n"크게 말하지 마, 바보야..."\n지적받은 닭은 황급히 자신의 등(이라고 생각되는 곳)을 만지작 거렸다.\n서글프게도, 그것에게 촘촘하게 매어져야 할 실매듭이 헐거워진 상태였다.\n"끼에, 끼이에엡..."\n자신은 도저히 할 수 없다는 것일까. 양념을 뚝뚝 흘리며 다가온 그것은 손(혹은 날개)에 실과 바늘을 쥐고 있었다.\n꿰메어 달라는 뜻일까?
   źródło: ActionEvents.json :: dataList[id=910302].options[#0].result[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Heed me!!!!! Sauce is leaking from thy body!!!!!!”\n“Don’t shout it that loud, you dummy…”\nNotified of its leakage, the chicken quickly ran its wings over its back—or what appeared to be its back, rather.\nSadly, the knot had loosened on its stitching.\n“Kieegh, kiiierg…”\nDoes it mean it can’t do it on its own? Approaching with a trail of sauce dripping behind, it held some thread and a needle in its hands, er, wings.\nDoes it want you to stitch its back?
   PL: “Hej, ty tam!!!!! Wszak sos z ciebie cieknie!!!!!!”\n“Nie drzyj się tak, głupia…”\nKurczę, któremu zwrócono uwagę, w pośpiechu obmacało swoje plecy (a przynajmniej to, co uznaliśmy za plecy).\nNiestety szew, który powinien być ciasno zawiązany, się poluzował.\n“Kie, kiiieep…”\nCzyżby samo nie dawało rady? Podeszło, kapiąc sosem, z igłą i nicią w ręce (albo w skrzydle).\nCzy chce, żeby je zaszyć?
1003. [Wydarzenie [910302] — opcja 2 — opcja wyboru] 모른척 한다.
   źródło: ActionEvents.json :: dataList[id=910302].options[#1].message
   limit: do 120 znaków
   EN: You saw nothing.
   PL: Udawać, że nic nie widać.
1004. [Wydarzenie [910302] — opcja 2 — podpowiedź efektu] 선택 시, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910302].options[#1].messageDesc
   limit: do 120 znaków
   EN: Select to gain an E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift
1005. [Wydarzenie [910302] — opcja 2 — wariant 1 — rezultat wyboru] "말해줘야 하지 않겠는가?"\n"하지만 말이야~ 지금 꽤 행복해보이지 않아? 좀 더 지켜보는건 어때?"\n"양념이 다 빠지면 어떻게 하지."\n"그냥 양념이 덜 배어든 닭이 되는 거 아닐까요."\n이윽고, 양념이 더 이상 흘러나오지 않게 되었다.\n"끼엣!"\n몸이 가벼워진 걸 눈치챈 것일까? 그것은 갑작스레 고난이도 동작을 선보였다.\n"놀랍군."\n주변에서 춤을 추던 닭들 마저 넋을 놓고 그것을 바라보더니, 이내 기묘한 함성소리 같은 것을 내며 그것에게 다가갔다.\n그것들은 헹가래를 치면서 조명 밖으로 사라져갔다.\n남은 것은... 흐른 양념뿐.
   źródło: ActionEvents.json :: dataList[id=910302].options[#1].result[#0]
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Should we not inform them?”\n“Yeah, but~ They look pretty happy right now, don’t they? Couldn’t hurt to sit and watch just a bit longer, right?”\n“What will become of it when it loses all its sauce?”\n“Maybe it’ll just become an underseasoned chicken.”\nIn time, the leakage ceased.\n“Kiehg!”\nPerhaps it noticed that it’s become lighter? It suddenly performed a highly technical move.\n“Astonishing.”\nThe chickens around it stopped their dances and watched its performance, mesmerized. Soon enough, they approached the performer, letting out screams that sounded like cheers.\nThey walked out of the light, tossing the special one up and down as a celebration.\nAll that remained… was the spilled sauce.
   PL: “Czyż nie trzeba mu powiedzieć?”\n“Ale wiesz~ Nie wygląda teraz na całkiem szczęśliwe? Może popatrzymy jeszcze trochę?”\n“A co, jeśli wycieknie cały sos?”\n“Chyba po prostu będzie z niego słabiej doprawiony kurczak.”\nW końcu sos przestał wyciekać.\n“Kiet!”\nCzyżby poczuło, że zrobiło mu się lżej? Nagle zaprezentowało niezwykle trudną figurę.\n“Zdumiewające.”\nNawet kurczęta tańczące wokół zapatrzyły się w nie jak urzeczone, po czym z dziwacznym okrzykiem podeszły bliżej.\nPodrzucając je w górę, zniknęły poza kręgiem światła.\nZostał tylko… rozlany sos.
1006. [Wydarzenie [910302] — opcja 3 — opcja wyboru] 은근슬쩍 힌트를 준다.
   źródło: ActionEvents.json :: dataList[id=910302].options[#2].message
   limit: do 120 znaków
   EN: Give a few subtle hints.
   PL: Dyskretnie podsunąć wskazówkę.
1007. [Wydarzenie [910302] — opcja 3 — podpowiedź efektu] 50% 확률로 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=910302].options[#2].messageDesc
   limit: do 120 znaków
   EN: 50% chance to gain an E.G.O Gift.
   PL: 50% szansy na otrzymanie E.G.O Gift
1008. [Wydarzenie [910302] — opcja 3 — wariant 1 — rezultat wyboru] "으음~ 맛있는 향기가 나는데, 어~디~서 나는 것인지 모르겠네?!"\n"...좀 더 그럴 듯한 연기는 안되나 보네요."\n수감자의 외침 덕인지, 격렬하게 춤을 추던 닭들이 동시에 멈춰섰다.\n서로의 등을 살펴보던 닭들은, 곧이어 양념이 새어나오는 진원지를 찾았다.\n"끼에, 끼엡."\n"기에."\n그들은 당황하지 않고 실과 바늘로 그것의 등(이라고 생각되는 곳)을 봉합했다.\n그 모습은 능숙하며 빈틈이 없었다.\n봉합이 끝나자, 그들은 조명 밖으로 총총총 사라져 갔다.\n남은 것은 그들이 쓰던 실과 바늘 뿐이었다.
   źródło: ActionEvents.json :: dataList[id=910302].options[#2].result[#0]
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Mm-mmm~ Boy, I smell something tasty! I sure wonder where this smell’s coooming frooom~?!”\n“…I suppose it would be foolish of me to expect more believable acting.”\nThe Sinner’s voice caused the chickens to stop their passionate dance at once.\nExamining each other’s backs, they soon found the source of the leakage.\n“Kieh, kierg.”\n“Giiegh.”\nWithout panicking, they brought some thread and a needle to sew up its back—or what appears to be its back.\nThey were unsullied in their expertise.\nOnce the stitching was done, they scuttled into the dark.\nAll that remained was the thread and needle they used.
   PL: “Mmm~ Ale smakowicie pachnie, tylko skąąąd to?!”\n“…Na bardziej przekonujące aktorstwo chyba nie ma co liczyć.”\nMoże to dzięki okrzykowi Grzesznika rozpląsane kurczęta jednocześnie stanęły.\nObejrzały sobie nawzajem plecy i wkrótce znalazły źródło wycieku.\n“Kie, kiep.”\n“Kie.”\nBez paniki zaszyły igłą i nicią jego plecy (a przynajmniej to, co uznaliśmy za plecy).\nRobiły to wprawnie i bez zarzutu.\nGdy skończyły, drobnym kroczkiem zniknęły poza kręgiem światła.\nZostały tylko igła i nić, których używały.

## Wydarzenie interaktywne [10401]: Looking for a Drone (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1009. [Wydarzenie [10401] — nazwa] 드론을 찾다.
   źródło: ActionEvents.json :: dataList[id=10401].name
   limit: do 40 znaków
   EN: Looking for a Drone
   PL: Szukanie drona.
1010. [Wydarzenie [10401] — opis] K사의 드론이 부서진 채 땅을 구르고 있다.\n다음 별을 볼 수 있을 때 까지, 수감자들을 되살릴 수도 없으니…\n이걸 잘 뒤지면 쓸만한 앰플을 구할 수 있지 않을까.
   źródło: ActionEvents.json :: dataList[id=10401].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A broken K Corp. drone is tumbling on the floor.\nI can only revive Sinners where I can see the star, so in the meantime...\nWe might be able to find an ampule to use if we search through it.
   PL: Po ziemi turla się rozbity dron K Corp.\nDopóki nie zobaczę następnej gwiazdy, nie mogę wskrzeszać Grzeszników, więc…\nMoże, jeśli dobrze go przetrząśniemy, znajdziemy jakąś przydatną ampułkę.
1011. [Wydarzenie [10401] — opcja 1 — opcja wyboru] 드론을 뒤져본다.
   źródło: ActionEvents.json :: dataList[id=10401].options[#0].message
   limit: do 120 znaków
   EN: Rummage through the drone.
   PL: Przeszukać drona.
1012. [Wydarzenie [10401] — opcja 2 — opcja wyboru] 자리를 떠난다.
   źródło: ActionEvents.json :: dataList[id=10401].options[#1].message
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Wydarzenie [10401] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않는다.
   źródło: ActionEvents.json :: dataList[id=10401].options[#1].messageDesc
   limit: do 120 znaków
   EN: Nothing happened.
   PL: Nic się nie dzieje.
1014. [Wydarzenie [10401] — opcja 2 — wariant 1 — rezultat wyboru] "뭘 죽치고 앉아있어. 딱 봐도 아무것도 없잖아."\n…자세히 들여다보면 뭔가 찾을 수 있을지도 모르겠지만, 부서진 부품 조각들이 너무 날카로운 게 잘못하다가 필요 없는 부상을 일으킬 수도 있을 것 같다.\n우리는 조용히 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=10401].options[#1].result[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "What're you looking at? There's clearly nothing to grab."\n...A closer look could find something useful, but the sharp pieces and debris look like they might cause injury we could've avoided.\nWe quietly left the room.
   PL: “Co tak sterczysz? Od razu widać, że nic tam nie ma.”\n…Gdyby się dobrze przyjrzeć, może coś by się znalazło, ale odłamki części są tak ostre, że łatwo o niepotrzebne rany.\nPo cichu opuściliśmy pokój.

## Wydarzenie interaktywne [1040102]: Looking for a Drone (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1015. [Wydarzenie [1040102] — nazwa] 드론을 찾다.
   źródło: ActionEvents.json :: dataList[id=1040102].name
   (powtórzenie elementu 1009 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Wydarzenie [1040102] — opis] 다시 한번 찾아볼까?
   źródło: ActionEvents.json :: dataList[id=1040102].desc
   limit: do 120 znaków
   EN: Give the drone another try?
   PL: Poszukać jeszcze raz?
1017. [Wydarzenie [1040102] — opcja 1 — opcja wyboru] 드론을 뒤져본다.
   źródło: ActionEvents.json :: dataList[id=1040102].options[#0].message
   (powtórzenie elementu 1011 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Wydarzenie [1040102] — opcja 2 — opcja wyboru] 역시 자리를 떠난다.
   źródło: ActionEvents.json :: dataList[id=1040102].options[#1].message
   limit: do 120 znaków
   EN: Leave again.
   PL: Jednak odejść.
1019. [Wydarzenie [1040102] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않는다.
   źródło: ActionEvents.json :: dataList[id=1040102].options[#1].messageDesc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Wydarzenie [1040102] — opcja 2 — wariant 1 — rezultat wyboru] 굳이 한 번 더 피를 봐야 할 필요는 없겠지.\n우리는 작은 투덜거림과 함께 방을 떠났다.
   źródło: ActionEvents.json :: dataList[id=1040102].options[#1].result[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There wouldn't be a point in risking another injury.\nWe left the room, complaining about the misfortune.
   PL: Nie ma sensu znowu przelewać krwi.\nOpuściliśmy pokój przy cichym burczeniu.

## Wydarzenie interaktywne [10402]: An Ampule to Use (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1021. [Wydarzenie [10402] — nazwa] 앰플을 사용하다.
   źródło: ActionEvents.json :: dataList[id=10402].name
   limit: do 40 znaków
   EN: An Ampule to Use
   PL: Użycie ampułki.
1022. [Wydarzenie [10402] — opis] K사의 앰플이 빼곡하게 들어 차 있다.\n"오~ 잘 됐다! 단테, 저거 하나 쯤은 갖고 가도 좋지 않겠어?"\n"불가하다. 앰플 주입기가 이곳에만 있기 때문에, 이 방 외에서 사용할 수 없을 것이다."\n…어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=10402].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's filled with K Corp's ampules.\n"Ooh~ Good for us! Hey Dante, can't we take at least one of those?"\n"Negative. The ampule injector is only in this room, so it will not be possible to use them outside of this place."\n...What will we do?
   PL: Pomieszczenie jest szczelnie zapełnione ampułkami K Corp.\n“Ooo~ Ale fart! Dante, może weźmiemy chociaż jedną?”\n“Wykluczone. Wstrzykiwacz jest tylko tutaj, więc poza tym pokojem nie da się ich użyć.”\n…Co robić?
1023. [Wydarzenie [10402] — opcja 1 — opcja wyboru] 앰플을 사용한다.
   źródło: ActionEvents.json :: dataList[id=10402].options[#0].message
   limit: do 120 znaków
   EN: Use the ampule.
   PL: Użyć ampułki.
1024. [Wydarzenie [10402] — opcja 2 — opcja wyboru] 앰플을 사용하지 않는다.
   źródło: ActionEvents.json :: dataList[id=10402].options[#1].message
   limit: do 120 znaków
   EN: Don't use the ampule.
   PL: Nie używać ampułki.
1025. [Wydarzenie [10402] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않는다.
   źródło: ActionEvents.json :: dataList[id=10402].options[#1].messageDesc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Wydarzenie [10402] — opcja 2 — wariant 1 — rezultat wyboru] 투여 방법도 잘 모르는 약을 수감자들에게 실험하기에는 아무래도 꺼려지는 것 같다.\n우리는 그냥 방을 떠나기로 결정했다.
   źródło: ActionEvents.json :: dataList[id=10402].options[#1].result[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'm not sure if it's a good idea to test these things I don't even know well enough on the Sinners.\nWe just decided to leave the room.
   PL: Testować na Grzesznikach lek, o którego podawaniu nie mam pojęcia - jakoś mnie to odpycha.\nPostanowiliśmy po prostu opuścić pokój.

## Wydarzenie interaktywne [1040201]: An Ampule to Use (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1027. [Wydarzenie [1040201] — nazwa] 앰플을 사용하다.
   źródło: ActionEvents.json :: dataList[id=1040201].name
   (powtórzenie elementu 1021 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Wydarzenie [1040201] — opis] "앰플에 주의 사항이 적혀있소!"\n유리병 근처를 훑어 내려가니, 자그마하게 주의사항들이 적혀있었다.\n하지만, 너무 빼곡한 터라 정확히 읽기는 어려웠다.\n"손실 부위… 부족… 중지? 대체 뭐라고 적혀있는 거람."\n"관리자 나리! 이 장치, 개인용과 단체용으로 나누어져 있소!"\n확실히, 주입기의 버튼을 내가 선택해야만 하는 것 같다.\n어떻게 할까?
   źródło: ActionEvents.json :: dataList[id=1040201].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Lo, warnings are written on the ampules!"\nSkimming through the glass bottles, I could see tiny notices attached to them.\nHowever, the text was too dense to read properly.\n"Missing parts… insufficient… stop? I have no idea what this is saying."\n"Manager Esquire! It would appear that this device has two modes: single and group!"\nIt certainly looks like it's up to me to choose.\nWhat will we do?
   PL: “Na ampułkach wypisano przestrogi, zaiste!”\nGdy przebiegłem wzrokiem okolice fiolek, zobaczyłem drobno wypisane ostrzeżenia.\nAle były tak stłoczone, że trudno je było dokładnie odczytać.\n“Utracone części… niedobór… przerwać? Co tu, u licha, napisali?”\n“Mości Kierowniku! To urządzenie ma tryb pojedynczy i grupowy!”\nWygląda na to, że to ja muszę wybrać przycisk wstrzykiwacza.\nCo robić?
1029. [Wydarzenie [1040201] — opcja 1 — opcja wyboru] 모두를 위해 앰플을 사용한다.
   źródło: ActionEvents.json :: dataList[id=1040201].options[#0].message
   limit: do 120 znaków
   EN: Use the ampule for everyone.
   PL: Użyć ampułki dla wszystkich.
1030. [Wydarzenie [1040201] — opcja 1 — podpowiedź efektu] 체력이 소모된 아군 전부 회복.\n소모되지 않은 아군 체력과 정신력 감소
   źródło: ActionEvents.json :: dataList[id=1040201].options[#0].messageDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All allies that lost HP fully heal.\nAllies with full HP lose HP and SP.
   PL: Ranni sojusznicy w pełni odzyskują HP.\nPozostałym sojusznikom spada HP i Poczytalność
1031. [Wydarzenie [1040201] — opcja 1 — wariant 1 — rezultat wyboru] 수감자들 모두가 혜택을 받으면 좋지 않을까.\n단체용 버튼을 눌렀다.\n"…윽!"\n"이상한데… 갑자기 속이 안 좋아졌어."\n일부 수감자들이 고통을 호소한다.\n그런 수감자들의 공통점을 생각해보니… 모두가 부상을 당하지 않았던 수감자였다.\n"건강한 자에게 주입하면 안되는 것인가보오."\n…다음에는 주의하자.
   źródło: ActionEvents.json :: dataList[id=1040201].options[#0].result[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shouldn't hurt to let all the Sinners benefit from it.\nI pressed the 'group' button.\n"Ngh!"\n"This is weird... I'm feeling sick all of a sudden."\nA number of Sinners groaned in pain.\nThinking about what they had in common... I realized that they were all uninjured.\n"This must not be something you may administer to healthy individuals."\n...Better be careful next time.
   PL: Byłoby dobrze, gdyby skorzystali wszyscy Grzesznicy.\nNacisnąłem przycisk trybu grupowego.\n“…Ugh!”\n“Dziwne… nagle zrobiło mi się niedobrze.”\nCzęść Grzeszników skarży się na ból.\nGdy pomyślałem, co ich łączy… wszyscy byli to Grzesznicy, którzy nie odnieśli ran.\n“Zdrowym, jak widać, wstrzykiwać tego nie lza.”\n…Następnym razem trzeba uważać.
1032. [Wydarzenie [1040201] — opcja 2 — opcja wyboru] 제일 상태가 나쁜 아군에게 앰플을 사용한다.
   źródło: ActionEvents.json :: dataList[id=1040201].options[#1].message
   limit: do 120 znaków
   EN: Use the ampule on the Sinner in the worst state.
   PL: Użyć ampułki na sojuszniku w najgorszym stanie.
1033. [Wydarzenie [1040201] — opcja 2 — podpowiedź efektu] 체력이 가장 낮은 아군 1명의 체력 최대로 회복.
   źródło: ActionEvents.json :: dataList[id=1040201].options[#1].messageDesc
   limit: do 120 znaków
   EN: The ally with the least HP heals to full HP.
   PL: Sojusznik z najniższym HP w pełni odzyskuje HP.
1034. [Wydarzenie [1040201] — opcja 2 — wariant 1 — rezultat wyboru] {affectedTarget} 수감자가 제일 상태가 좋지 않아 보였기에, 주입기 옆에 세우고 개인용 버튼을 눌렀다.\n…상태가 상당히 호전된 것처럼 보인다!
   źródło: ActionEvents.json :: dataList[id=1040201].options[#1].result[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: {affectedTarget} looked like the Sinner in the sorriest state, so we stood them at the injector and pressed the 'single' button.\n...The Sinner seems to have gotten much better!
   PL: Najgorzej wygląda Grzesznik {affectedTarget}, więc ustawiam Grzesznika przy wstrzykiwaczu i naciskam przycisk trybu pojedynczego.\n…Stan wyraźnie się poprawia!

## Wydarzenie interaktywne [10403]: Poking at the Egg (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1035. [Wydarzenie [10403] — nazwa] 알 건드리기
   źródło: ActionEvents.json :: dataList[id=10403].name
   limit: do 40 znaków
   EN: Poking at the Egg
   PL: Trącanie jaja
1036. [Wydarzenie [10403] — opis] "이건… 알?"\n"주의하세요. 환상체일지도 모릅니다."\n생각해보니, K사의 지하 연구소에서는 구 L사 지부의 환상체의 알도 관리했다고 들었던 것 같다.\n"어, 어… 이거 꿈틀거리는데?"\n말마따나, 갑자기 알 하나가 움찔거리기 시작한다.\n어떻게 해야할까?
   źródło: ActionEvents.json :: dataList[id=10403].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Are these... eggs?"\n"Please be careful. It might be an Abnormality."\nCome to think of it, I was told that the underground lab K Corp. set up also managed eggs from the L Corp. branch.\n"Whoa, hey... Is this thing twitching?"\nAs the Sinner observed, an egg begins to move.\nWhat will we do?
   PL: “To… jaja?”\n“Proszę uważać. To może być Anomalia.”\nGdy się zastanowić, chyba słyszałem, że w podziemnym laboratorium K Corp. przechowywano też jaja Anomalii z dawnej filii L Corp.\n“E, ej… To się rusza?”\nJak na zawołanie jedno z jaj nagle zaczyna drgać.\nCo robić?
1037. [Wydarzenie [10403] — opcja 1 — opcja wyboru] 알을 건드려본다.
   źródło: ActionEvents.json :: dataList[id=10403].options[#0].message
   limit: do 120 znaków
   EN: Touch the eggs.
   PL: Dotknąć jaja.
1038. [Wydarzenie [10403] — opcja 2 — opcja wyboru] 알을 만지지 않는다
   źródło: ActionEvents.json :: dataList[id=10403].options[#1].message
   limit: do 120 znaków
   EN: Don't touch the eggs.
   PL: Nie dotykać jaj
1039. [Wydarzenie [10403] — opcja 2 — podpowiedź efektu] 아무 일도 일어나지 않는다.
   źródło: ActionEvents.json :: dataList[id=10403].options[#1].messageDesc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Wydarzenie [10403] — opcja 2 — wariant 1 — rezultat wyboru] "뭘 어째, 빨리 튀어!"그 말이 백 번 옳다. 우리는 황급히 그 방을 빠져나왔다.
   źródło: ActionEvents.json :: dataList[id=10403].options[#1].result[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "What else do we do? We gotta run!"\nIt couldn't be more true. We quickly escaped the room.
   PL: “Co tu kombinować, w nogi!”\nŚwięta racja. W pośpiechu wynieśliśmy się z pokoju.

## Wydarzenie interaktywne [10404]: PickingRowAndColumn (ActionEvents)
- plik gry: `ActionEvents.json` — opis sceny oraz opcje wyboru gracza wraz z ich rezultatami

1041. [Wydarzenie [10404] — nazwa] 줄과칸고르기
   źródło: ActionEvents.json :: dataList[id=10404].name
   limit: do 40 znaków
   EN: PickingRowAndColumn
   PL: Wybór rzędu i przegródki
1042. [Wydarzenie [10404] — opis] 공간이 일그러지며 선반이 나타났다.\n선반 안에 어떤 물체들이 보인다.
   źródło: ActionEvents.json :: dataList[id=10404].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The area twisted, and a cabinet appeared from it.\nYou see some items in its drawers.
   PL: Przestrzeń wykrzywiła się i pojawiła się szafka.\nW środku widać jakieś przedmioty.
1043. [Wydarzenie [10404] — opcja 1 — opcja wyboru] 좀 더 자세히 살펴본다.
   źródło: ActionEvents.json :: dataList[id=10404].options[#0].message
   limit: do 120 znaków
   EN: Take a closer look.
   PL: Przyjrzeć się dokładniej.
