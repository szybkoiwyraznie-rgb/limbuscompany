# -*- coding: utf-8 -*-
# fala4 parts_30: AbEvents seq 2914-3012 (bez 2975/2978/2991). mowe/mowe-re: pociąg W Corp., biokable, protezy. night-clean-up: Heishou/Mao Bolus, boombox, Middle, talizmany Q Corp., Noc w Backstreets, Sweeperzy. tkt: Yurodivy uczta. twth: galeria The Ring (Korporyści/Fauwiści, kastr). a1c5p3: serce wieloryba (Ahab/Ishmael, tętnica, syreny, Twinhook Pirates). a1c6p3: Catherine/Heathcliff, Złota Gałąź. a1c7p3: La Manchaland (bilety, Fantasy Blood-shooting, Konfesjonał, Parada, loszka).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_30.txt"
OUT = ROOT / "fala4" / "parts_30.json"

RAW = {
"2914": '''Agent oczyszczania W Corp. toczy walkę z grupą Bloodbagów.''',
"2915": '''"Nie jest pan przypadkiem pracownikiem W Corp...?"

"Nie wiem, brzmi to, jakby pan zbyt usilnie mnie do tego przekonywał."

"Zastanowię się nad tym."

Choć tak powiedział, łatwo pojąć, że sercem pasażer skłania się już ku biletowi klasy ekonomicznej.''',
"2916": '''"No, dobrze. I ja słyszałem dość złe rzeczy o miejscach pierwszej klasy, ale... pan rzeczywiście potrafi przekonać."

"A zresztą, zarobiłem na tej podróży niemało. Kupię sobie bilet pierwszej klasy."

Chyba dał się uwieść żarliwej rekomendacji {0}; pasażer postanowił kupić bilet pierwszej klasy.

"Dziękuję za radę, obcy przyjacielu."

Pasażer wyjmuje z kieszeni papierowy kupon i wręcza go {0}.

"Dostałem go od czasopisma, które prenumeruję. To dla was."''',
"2917": '''U stóp agentów oczyszczania widać kilka pozornie użytecznych sprzętów.

Jeśli kryją w sobie technologię W Corp... mogą się przydać w przyszłych bitwach.

{0} ostrożnie czołga się w stronę, gdzie leżą te sprzęty.

Szelest.

Ubranie {0} zahaczyło o coś... dźwięk napinającej się tkaniny głośno rozniósł się po cichym wagonie.

Już wkrótce jeden z Bloodbagów spostrzega {0} i zaczyna wymachiwać bronią.''',
"2918": '''U stóp agentów oczyszczania widać kilka pozornie użytecznych sprzętów.

Jeśli kryją w sobie technologię W Corp... mogą się przydać w przyszłych bitwach.

{0} ostrożnie czołga się w stronę, gdzie leżą te sprzęty.

Wydaje się, że Bloodbagi jeszcze nie spostrzegły {0}.''',
"2919": '''Biokable uplecione z ciała pasażera wyciągają się ku {0}.

Pulsująca masa i ohydne wrażenie przewyższają {0}; natychmiast zaczyna odcinać kable.

Nieskończone żyły, odłamki kości i flaki szamotają się jak wrząca woda.

Kolejny gruby kabel chwyta {0}...

...lecz zdołaliśmy przedrzeć się do następnego wagonu.

Na piersi {0} coś przysiadło.''',
"2920": '''Biokable uplecione z ciała pasażera wyciągają się ku {0}.

{0} przezwycięża wstręt i ohydne wrażenie, nieruchomo wytrzymując całą próbę.

Po chwili głos oznajmia, że uwierzytelnienie biometryczne zostało ukończone. Kabel wraca na swoje miejsce.

U stóp {0} coś leży.''',
"2921": "Kto przyjrzy się temu?",
"2922": '''Nie ma sposobu, by tu pomóc.

Pozostaje mieć nadzieję, że proces odtworzenia potoczy się gładko, gdy pociąg przybędzie.''',
"2923": '''Nie ma wiele, czym moglibyśmy pomóc.

Gdy rozglądaliśmy się po protezowym ciele, {0} wskazał jeden z mechanicznych elementów.

Choć jego pan nie może się już poruszać, mechaniczne części wciąż działają.

Na moment zastanawiam się, czy zepsute protezy też wrócą do normy, gdy pociąg dotrze do celu.

Biorąc pod uwagę, że i ubrania pasażerów się odtwarzają, zapewne to samo dotyczy protez.

To chyba nic złego, by na chwilę pożyczyć jedną z części, co?

Poprosiłem {0}, by rozebrał protezę.''',
"2924": '''Opierając się na tym, co wie o odłamie Mao, {0} usiłuje przekonać Heishou.

Lecz {0} musiał rzucić coś błędnego lub podejrzanego, bo ledwie dokończyli słuchanie {0}, wyrzucono nas z powrotem.''',
"2925": '''Opierając się na tym, co wie o odłamie Mao, {0} usiłuje przekonać Heishou.

Na szczęście wydawało się to wystarczyć — Heishou oddalili się od miejsca, wręczywszy nam Mao Bolus.''',
"2926": "Rozwinięcie po wyborze Heishou",
"2927": '''Ledwie {0} podniósł boombox, rozbrzmiała z niego głośna elektroniczna muzyka, niesąca się echem po zaułkach.

Zaalarmowani nagłą muzyką, łobuzi Middle natychmiast ruszają na nas pędem.''',
"2928": '''{0} przemknął niezauważenie i zabrał boombox.

Zaniesiony do bocznej uliczki boombox zaczął grać donośną elektroniczną muzykę.

Zaalarmowani nagłym wybuchem muzyki, pobliscy członkowie Middle ruszyli w stronę tej uliczki, porzucając posterunki.

<Tamto przejście powinno być teraz wolne. Ruszajmy, póki nie wrócą.>

Wyłączyliśmy muzykę i przemknęliśmy niezauważenie z powrotem na pierwotną drogę — teraz już wolną.

Droga przed nami wolna, przeszliśmy bez przeszkód.''',
"2929": "Dziwnie znajomy boombox",
"2930": "Kto ruszy w pościg?",
"2931": '''{0} ruszył pędem w pościg za intruzem.

Intruz na moment zatrzymał się, by ostry zakręt ominąć—

{0} nie przegapił tej sposobności i wymachnął bronią, lecz z powodu absurdalnej prędkości intruza nie zdążył nawet musnąć jego ubrania.

Wtem obok miejsca zdarzenia wychodzi mieszkaniec budynku, patrzy na grunt, na którym intruz stanął, i wrzeszczy.

"Jak wam się podoba, że zrobiliście to z drogi przed moim domem!"

"Żądam odszkodowania! A jeśli nie zamierzacie płacić, to przynajmniej wezwijcie biuro ubezpieczeń!"

Zanim zrobiło się jeszcze głośniej, postanowiliśmy przerwać pościg i naprawić zniszczoną nawierzchnię.''',
"2932": '''{0} ruszył pędem w pościg za intruzem.

Intruz na moment zatrzymał się, by ostry zakręt ominąć—

{0} nie przegapił tej sposobności i wymachnął bronią, lecz zdążył jedynie pociąć nieco tkaniny z jego ubrania.

Może przy okazji coś jednak upuścili.

Na ziemi leżał kawał żółtego materiału.''',
"2933": "Co robimy?",
"2934": '''{0} zdaje się zupełnie nie rozpoznawać osoby ze zdjęcia.

{0} wymyśla na poczekaniu jakąś historyjkę, lecz zausznicy Middle nie wyglądają na przekonanych.

"Nie wydaje mi się, bro, że to ten typ."

"Zgadza się, dzieciaku. No cóż. Idźcie swoją drogą."

"A zanim pójdziecie, weźcie to."

{0} otrzymał tymczasowy tatuaż-naklejkę.

To nie prawdziwy tatuaż, lecz wygląda dość podobnie do tatuaży Middle.''',
"2935": '''{0} zdaje się zupełnie nie rozpoznawać osoby ze zdjęcia.

Jednak dzięki wymyślonej na poczekaniu historyjce {0} zdołał zwieść zauszników Middle.

"Wygląda na to, bro, że to jednak ten."

"To on! Ruszamy na wschód!"

"Bardzo pomogliście. Proszę, weźcie to."

"Nie jesteście naszą rodziną, lecz te łańcuchy to dowód, że pomogliście Middle."

Wręczono nam pęk ciężkich łańcuchów.''',
"2936": '''Ktoś podchodzi, podczas gdy {0} czeka w gotowości.

"Ty jesteś... Chyba nie byłeś dziś przydzielony do żadnego zadania, zającu."

"Skoro już tu jesteś, posprzątaj okolicę z tego, co mogłoby nam przeszkadzać."

Zebraliśmy kilka połamanych odłamków i oddaliliśmy się.''',
"2937": '''Ktoś podchodzi, podczas gdy {0} czeka w gotowości.

"To talizman od Q Corp. Strzeż go i użyj przeciw wrogom, gdyby dotarli tak głęboko."

Talizman był grawerowany rozmaitymi glifami, których nie potrafiliśmy rozszyfrować.

Niesie w sobie pewnie jakąś moc — na pewno się przyda.''',
"2938": '''"... Kim ty jesteś? Nie kojarzę tej twarzy."

Jeden z nich spojrzał na {0} ze zdziwieniem.

"Wygląda na to, że ktoś wkradł się w nasze szeregi, przebrany za zająca."

"Intruzów należy usunąć."

Znienacka otacza nas ciemna i żółta obecność, dusząc nas.''',
"2939": '''{0} postanowił iść za drużyną operacyjną. Ktoś w bambusowym kapeluszu podchodzi do {0} i przekazuje misję.

"Przyklejaj te talizmany w wyznaczonych im miejscach."

"A rozsypane przeszkody zgromadź w jednym miejscu."

{0} wykonał zadanie, lecz zostało mu kilka zapasowych talizmanów i odłamków.

"A te... zatrzymaj je. Na wszelki wypadek."

Postanowiliśmy zabrać wszystko, co zostało.''',
"2940": "Kto doprowadzi nas do schronienia?",
"2941": '''{0} wybiera potencjalne schronienie i przywołuje pozostałych Grzeszników.

Łup, łup.

Drzwi drgnęły, lecz coś ciężkiego i twardego zdaje się ich blokować — nie chce się otworzyć.

Chyba ktoś zamknął je na klucz, gdy tylko zaczęła się Noc w Backstreets.

Odwracamy się, lecz nasze wyjście również zablokowała fala Sweeperów.

Wygląda na to, że nie zostaje nam nic innego, jak z nimi walczyć.''',
"2942": '''{0} wybiera potencjalne schronienie i przywołuje pozostałych Grzeszników.

Wszyscy wpadliśmy do środka i zatrzaśnięliśmy drzwi — lecz gdy się obejrzymy, miejsce jest już zajęte. Wygląda jednak na dość obszerne, by pomieścić nas wszystkich.

To jakaś dziwaczna mieszanka baru i restauracji — nieco niezręczna jak na bar, mało solidna jak na restaurację. Ludzie mimo to jedli tu swoje posiłki.

"B-błagamy o wybaczenie za wtargnięcie!"

Jeden z Grzeszników krzyczy, i to zdawało się wystarczające dla gości. Szybko opanowali początkowe zmieszanie i przytaknęli.

Za drzwiami wciąż słychać, jak coś się przemyka, lecz... przynajmniej to schronienie wygląda na bezpieczne.''',
"2943": '''ZJEDNOCZCIE SIĘ!

Yurodivy wyciąga kilka butelek alkoholu skradzionych bogaczom i nalewa go na stertę pucharów, nie przestając wykrzykiwać hasła.

Alkohol przelewa się z najwyższego pucharu, spływając i napełniając puchary niższe.''',
"2944": "Kto podejdzie i weźmie?",
"2945": '''{0} sięga w górę sterty i chwyta coś zbudowanego z kości i mięśni.

<Ah... O-ostrożnie!>

{0} błyskawicznie odrywa rękę i cofa się na bezpieczną odległość.

...O mało nie — kawałki ułożone wyżej na moment zagroziły zawaleniem i zasypaniem Grzeszników.

Trudno uznać za warte ryzyka obrażeń, by zabrać coś, czego przydatności wcale nie znamy.''',
"2946": '''{0} sięga w górę sterty i wyciąga coś zbudowanego z kości i mięśni.

<To jest...>

Z wyglądu porozbijane dzieło sztuki — zapewne praca Korporystów.

Może postawienie dzieła na cokole przywróci mu dawną wartość.''',
"2947": "LCE odzyskuje dzieło The Ring — praca Korporystów",
"2948": '''{0} sięga w górę sterty i chwyta coś zbudowanego ze skóry i kłów.

<Ah... O-ostrożnie!>

{0} błyskawicznie odrywa rękę i cofa się na bezpieczną odległość.

...O mało nie — kawałki ułożone wyżej na moment zagroziły zawaleniem i zasypaniem Grzeszników.

Trudno uznać za warte ryzyka obrażeń, by zabrać coś, czego przydatności wcale nie znamy.''',
"2949": '''{0} sięga w górę sterty i wyciąga coś zbudowanego ze skóry i kłów.

<To jest...>

Z wyglądu porozbijane dzieło sztuki — zapewne praca Fauwistów.

Może postawienie dzieła na cokole przywróci mu dawną wartość.''',
"2950": "LCE odzyskuje dzieło The Ring — praca Fauwistów",
"2951": '''"Ta galeria nie jest jeszcze otwarta. Co tu robicie?!"

Dzwonliwy krzyk rozcina spokojną muzykę, zalewając salę echem.

...Wygląda na to, że nie zostaje nam nic innego, jak walczyć.''',
"2952": '''{0} zabiera cokół.

Galeria pozostaje pogodna; jej ciszę przerywa jedynie kojąca, spokojna muzyka.''',
"2953": "Galeria szkoły Fauwistów The Ring",
"2954": '''{0} wyciąga rękę, by zabrać kastr.

Ale gdy {0} próbuje rozprostować palce jeden po drugim, gabloty zaczynają trząść się i dzwonić.

"Co...?! Uwaga...!"

Zanim ostrzeżenie innego Grzesznika zdążyło się urwać, gabloty runęły i przygniotły {0}.

...Widocznie kastr był spięty z pułapką: gabloty zawalają się, jeśli palców nie rozprostuje się we właściwej kolejności.

Kastr spoczywa teraz pod gruzem, pogrzebany zbyt głęboko, by dało się go odzyskać.''',
"2955": '''{0} wyciąga rękę, by zabrać kastr.

Po mozolnym rozprostowywaniu palców jeden po drugim {0} w końcu zdołał wyciągnąć kastr ozdobiony symbolem Middle.''',
"2956": "Cichy korytarz Middle",
"2957": '''"Hej tam! Co wy robicie w naszej galerii?!"

Dzwonliwy krzyk rozcina spokojną muzykę, zalewając salę echem.

...Wygląda na to, że nie zostaje nam nic innego, jak walczyć.''',
"2958": '''Nie minęło wiele, odkąd statek ruszył...

"Uwaga!"

...Zaczęliśmy słyszeć, jak coś trzęsie pod kadłubem.

"Co to takiego...?"

"Zaprawdę, pod naszą burtą może drapać się jakiś wróg!

"... No, wróży to nic dobrego. Lepiej sprawdzić."

Co robimy?''',
"2959": "Sprawdzenie łodzi",
"2960": "Sprawdzamy dno statku.",
"2961": "Poczytalność Ishmaela +10. Pojawia się następny punkt wyboru.",
"2962": "Nie wiemy, co się stanie, jeśli zaczniemy. Zostajemy na miejscach.",
"2963": "Poczytalność Ishmaela -10. 50% szansy na Spotkanie bojowe. Po zwycięstwie zdobądź podarunek E.G.O",
"2964": '''"Mamy to zignorować? Co to w ogóle jest..."

Zirytowany Grzesznik zaczynał coś wykrzyczeć... lecz w połowie słowa się zatrzymał. Chyba uznał to za stracony wysiłek.

"...Drapanie coraz się nasila."

Uczciwie mówiąc, to nie jest zwykły statek... więc może on po prostu od czasu do czasu wydaje takie dźwięki.

"...Wygląda na to, że zamilkło."

"Czasem bezczynność rzeczywiście bywa rozwiązaniem."

Po chwili dźwięki drapania ucichły, jakby nigdy nie istniały.

...Chyba to nie statek był ich źródłem. Mieliśmy szczęście.''',
"2965": '''"Mamy to zignorować? Co to w ogóle jest..."

Zirytowany Grzesznik zaczynał coś wykrzyczeć... lecz w połowie słowa się zatrzymał. Chyba uznał to za stracony wysiłek.

"...Drapanie coraz się nasila."

Uczciwie mówiąc, to nie jest zwykły statek... więc może on po prostu od czasu do czasu wydaje takie dźwięki.

A jeśli... nie...

"Zaraz, to mi przypomina. Te statki pirackie..."

"Chyba po to były te gwoździe wbite w dno."

Drapanie wciąż się nasila, aż przesuwa się w stronę burty. Wkrótce jego źródło wychodzi na jaw.

...Syreny.

"Zaraza, jednak trzeba było sprawdzić."

Nie miałem na to żadnej odpowiedzi.

Trzeba było walczyć.''',
"2966": "To na pewno tętnica, o której mówiła Ahab. Gdy to przecniemy... droga do centrum serca stanie otworem.",
"2967": "Tętnica",
"2968": "Przecinamy tętnicę.",
"2969": "Pojawia się następny punkt wyboru",
"2970": '''"To... drewniana skrzynia?"

Grzesznicy wypatrzyli chaotycznie porzuconą stertę skrzyń.

"Po wyglądzie można wywnioskować, że służyć miały za skrzynie zaopatrzeniowe."

Na niektórych widnieje logo Twinhook Pirates, na innych logo Before Team.

Wieloryb musiał połknąć i te skrzynie.

"Rozsądnie będzie zabrać kilka jako nasze zapasy!"

Właśnie. Nie wiemy, co się wydarzy, gdy dotrzemy do serca.

Zabrać kilka, na wszelki wypadek?''',
"2971": "Skrzynie z zaopatrzeniem",
"2972": "Przeszukujemy skrzynie z zaopatrzeniem.",
"2973": "Pojawia się następny punkt wyboru.",
"2974": "Odpuszczamy.",
"2976": '''Mieszanie w podejrzanych rzeczach typu ten nigdy nie kończyło się dobrze.

Opuściliśmy pokój, zostawiając wszystko jak było.''',
"2977": '''"Poniosłam porażkę."

"<...!>"

Czy to złudzenie? Czy... to znowu Ishmael?

Za plecami Kapitan pojawia się sylwetka Ishmaela, jakby owinięta w tę bladą błonę.

"Nie zdołałam niczego rozwiązać. Poniosłam porażkę we wszystkim."

"Jedyne, co potrafiłam, to przetrwać. Żałośnie, jak nędznica. Zwisając na trumnie mojej drogiej przyjaciółki."

Kapitan wybuchuje szaloną wesołością. "No właśnie, Ishmael! Nie uratowałaś nikogo! Ani załogi! Ani przyjaciółki! Nikogo!"

"I znów się poddasz. Bo się boisz! Przemyślisz, że się nie da, zanim jeszcze spróbujesz!"

Grzesznicy zaczynają się niepokoić.

"Ten przeklęty dran...!"

"Nie słuchaj jej, Ishmael! O-ona nie wie, co mówi!"

"<......>"

Zarządca trwa w milczeniu.
Po czym cicho wypowiada jedno zdanie.
''',
"2979": "To nie Ishmael.",
"2980": '''"Słyszysz? Słyszysz mnie?!"

Nagle pojęliśmy, że obcy głos rozbrzmiewa wprost w mej głowie.

"<To... czy ten dźwięk niesie się wprost przez Złotą Gałąź...?>"

"... Ty też to słyszysz, Zegarogłowy?"

Obejrzałem się ku Heathcliffowi. Wyglądał wyczerpany długą walką, ciałem i duchem.

Złota Gałąź, która kiedyś przebiła jego pierś, została usunięta, gdy mój zegar się rozkręcił...

...lecz jej wpływ z jakiegoś powodu zdaje się trwać.

"Catherine...?"

Mruczy Heathcliff.''',
"2981": "Wsłuchujemy się uważniej.",
"2982": '''Mą głowę znów wypełnia głos.

"Nigdy nie powinnam była przyzywać tamtej Catherine..."

"Myślałam... myślałam, że Heathcliff już nigdy nie będzie musiał cierpieć, jeśli każda Catherine przestanie istnieć..."

"...A przecież powinnam była wiedzieć, że Heathcliff pomyślał dokładnie tak samo...!"

Czuję jej rozdzierające serce smutek.

"...Ah... Nigdy nie powinnam była uciekać. Powinnam była z nią porozmawiać, zamiast zniknąć."

Heathcliff miał rację. Każde niedopowiedziane słowo, każda nieprowadzona rozmowa tylko rozdzierały ich serca coraz dalej od siebie... aż ich słowa zaczęły biec równolegle, już by się nie zeszły.

"Gdybym tylko mogła się cofnąć..."

"Czy naprawdę nie ma drogi ucieczki z tej pułapki, którą zastawiła nam ona...?"''',
"2983": "Heathcliff krzyczy.",
"2984": '''Minęliśmy wjazd i wkroczyliśmy do La Manchaland.

Którą Strefę odwiedzimy najpierw, by wydostać się z tego wesołego miasteczka-labiryntu?''',
"2985": "Próbujemy sił w Fantasy Blood-shooting.",
"2986": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O",
"2987": '''Może droga wyjścia otworzy się, jeśli pokonamy jak najwięcej Bloodfiends.

Zgodnie z sugestią kilku Grzeszników postanowiliśmy znowu spróbować sił w Fantasy Blood-shooting.

<i>Przygodnikom, którzy dotrą do końca atrakcji, wręczymy Znak Zwycięstwa!</i>

Z przed lat nagranego głosu dopinguje nas Bloodfiend.

Skończyliśmy to już raz; pewnie damy radę i tym razem.''',
"2988": "Kierujemy się do Konfesjonału.",
"2989": "Wykonaj test Dumy. Zaliczenie daje podarunek E.G.O.",
"2990": "Oglądamy Paradę",
"2992": '''Bez zwłoki ruszyliśmy w stronę Strefy Parady.

Po chwili marszu wzdłuż Parady, zjawił się znikąd Bloodfiend i zagadał.

"Może pamiątkowe zdjęcie na tle Parady?"
"Odrobina krwi, a ten moment zostanie z wami na wieki wieków!"

Co robimy?''',
"2993": "Płacimy krwią i robimy pamiątkowe zdjęcie.",
"2994": "Niektórzy Grzesznicy tracą PŻ. Zdobądź podarunek E.G.O",
"2995": '''Kilku Grzeszników zgodziło się zapłacić krwią za kilka zdjęć.

Gdy stojamy razem do zdjęcia grupowego, nie sposób nie czuć bólu po pustce, którą zostawił Don Kichot.

Gdy odebraliśmy fotografię, która pojawiła się po błysku flesza, Parada odpłynęła daleko, a zniekształcona przestrzeń wróciła do normy.

Fotografia w moich dłoniach znikła; w dłoni została jedynie maska Bloodfienda.''',
"2996": "Wydostajemy się stąd.",
"2997": '''Nie ma czasu do trwonienia na zdjęcia.

Postanowiliśmy maszerować dalej, mijając Paradę.''',
"2998": '''W tej zniekształconej przestrzeni podeszliśmy do wyblakłego szyldu.

<i>Witamy w La Manchaland.</i>

Pod tym napisem wypisano dwa rodzaje biletów i ich ceny.

Wygląda na to, że by wejść do środka, trzeba tu kupić bilet...

Który kupujemy?''',
"2999": "Kupujemy Przepustkę Całodniową",
"3000": "Wszyscy sojusznicy tracą PŻ. Zdobądź podarunek E.G.O.",
"3001": '''Każdy Grzesznik zapłacił za własną Przepustkę Całodniową krwią.

Jedni mruknęli niezadowoleni, lecz na szczęście wszyscy zgodzili się na Przepustki Całodniowe.

Z tym biletem powinniśmy móc doświadczyć każdej atrakcji w tym miejscu.''',
"3002": "Kupujemy Przepustkę Standardową",
"3003": "Wszyscy sojusznicy zdobywają podarki E.G.O dające Krwawienie",
"3004": '''Może być niemądre tracić tyle krwi już przy wejściu.

Po naradzie z Grzesznikami kupiliśmy Przepustkę Standardową, która nie wymaga płacenia krwią.

Na bilecie widnieje zastrzeżenie: 'odwiedzający muszą zapłacić określoną ilość krwi przed skorzystaniem z atrakcji'.

Możemy uzyskać więcej wartej naszej krwi, o ile będziemy rozważnie wybierać, na którą atrakcję pójdziemy.''',
"3005": '''Odrobina krwi nie dała nam nic.

Czy tekst reklamowy kłamie?

A może po prostu mieliśmy pecha.

Co robimy?''',
"3006": "Odpuszczamy.",
"3007": '''Widzimy drzwi do gigantycznej komory izolacji.

By wydostać się z tego labiryntu, musimy przejść właśnie tam.

Po drodze do komory widnieje nieznana maszyna.

Chyba maszyna losująca nagrody, której La Manchaland używało w okresie imprez.

<i>Odrobina krwi za coś naprawdę użytecznego!</i>

Reklama wypisana jest ozdobną typografią.

Może znajdziemy tam 'coś naprawdę użytecznego'?''',
"3008": "Płacimy krwią, by spróbować losowania.",
"3009": "Losowy Grzesznik traci PŻ. Losowa szansa na podarunek E.G.O",
"3010": '''Gdy Grzesznik zapłacił krwią, loszka zaczęła głośno szumieć.

<i>Dostajecie... nic!</i>

Ze smutnym dzwonekiem maszyna powoli stanęła i zamilkła.

Szansa na wyciągnięcie tego, czego chcemy, jest chyba dość niska.''',
"3011": '''Gdy Grzesznik zapłacił krwią, loszka zaczęła głośno szumieć.

<i>WYGRANA! WYGRANA!</i>

Odzywa się głośna, radosna melodia, a z maszyny wyje sześcienny kryształ z krwi.

Może się kiedyś przyda.''',
"3012": "Niszczymy loszkę nagród.",
}

lines = [l for l in SRC.read_text(encoding="utf-8").splitlines() if l.strip()]
expected = {}
en_by_seq = {}
for l in lines:
    seq, rest = l.split("||", 1)
    expected[seq.strip()] = rest
    en_by_seq[seq.strip()] = rest.rsplit("|", 1)[1]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|\{\d+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_30.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
