# -*- coding: utf-8 -*-
# fala4 parts_21: AbEvents seq 2039-2134 (walpu5 CQB, walpu6 rycerka/dziewczyna, walpu8 LC abnos: Ptak Karzący/1.76 MHz/Królowa Pszczół/Śpiewająca Maszyna, AbEvents: Wieczny Odpoczynek, ruletka wzmocnionych, zapieczętowane drzwi, las Inkwizytorów, młot Sinclair)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_21.txt"
OUT = ROOT / "fala4" / "parts_21.json"

RAW = {
"2039": '''Na stole leżą jakieś pozostałe rzeczy.''',
"2040": '''Na stole raczej nie ma nic użytecznego.

Grzesznik {0} pokazał nam kilka znalezionych przedmiotów, lecz wszystkie wyglądały zbyt skomplikowanie, by móc z nich skorzystać.''',
"2041": '''Grzesznik {0} znalazł na stole coś, co wyglądało na broń palną.

Skoro nawet jako zapasowa mu niepotrzebna, może lepiej posłuży w naszych rękach.''',
"2042": '''Kto spróbuje poznać podstawy CQB?''',
"2043": '''Materiał chyba okazał się trudniejszy, niż się spodziewano.

Grzesznik {0} już sobie uśnie pośrodku zajęć.''',
"2044": '''Grzesznik {0} uważnie słuchał zajęć.

Oczywiście większość już znaliśmy, lecz niektóre techniki były nam nieznane.

Może zaważanie {0} ujęło instruktorów.

Ktoś wyglądający na dowódcę szkolenia podeszł do {0} i wręczył mu pewien podręcznik.''',
"2045": '''Kto pozna sztukę wojny?''',
"2046": '''Zajęcia okazały się całkiem elementarne.

Lecz chyba wydały się {0} przygnebiające.

Ktoś wyglądający na dowódcę szkolenia podszedł do {0}, zauważając brak skupienia.

Instruktor wręczył {0} pewne urządzenie łączności, sugerując, że warto zacząć od podstaw.''',
"2047": '''Zajęcia okazały się całkiem elementarne.

{0} chyba był tego samego zdania, skoro na zajęciach ledwie się koncentrował.''',
"2048": '''Kto się odzyje?''',
"2049": '''Taka od niechcenia okazywana współczucie zepchnie mrocznego i tak głębiej w czarną, otchłanną wodę.

Rycerka, która nie zdobyła nawet okruszka nadziei, zatonie teraz w głębiach, zdjąwszy na siebie ciężkie jarzmo rozpaczy,

i jak inni zniknie z pamięci ludzi.''',
"2050": '''Zmiana jest nieunikniona; to po prostu część naturalnego biegu.

Tak samo ci, których prawda zmienia.

Ta, która chciała trwać po stronie dobra, gdy dostrzegła, że w świecie nie zostało już zło, sama zaczęła je uzupełniać.

A tu ta, która rozpaczła, widząc, jak to, co przysięgła chronić, zamienia się w proch.

Zmiana przyjdzie w końcu do wszystkiego.

By ją przyjąć, zbieraj spadające łzy i naostrz na nich miecz — bieg i tak nie da się zatrzymać.''',
"2051": '''Ileż ciężaru musiała nieść w tym jednym słowie — 'chronić'?

Rycerka zareagowała, wzruszona tym, co zostało przekazane.

Chyba ulitowała się nad Grzesznikiem, który wyznał, że niesie ten sam ból, co ona;

choć teraz już wyszła z użycia, jak obcięty szczyt ołówka, co za wiele kartek przetrwał...

... zsyła na niego błogosławieństwo, którego cienie promieniują.''',
"2052": '''Kto przekazać zdoła tę myśl?''',
"2053": '''"... Bzdury gadasz."

Niewiele pomogło.

Drgnięcia nagle ustają. Dziewczyna zdaje się dojść do wniosku.

"Tak ma być... Ja dobra może znowu istnieć, jeśli ja stanę się złem."

Powoli unosi się w powietrze, aż skądś wyrastają lazurowe włócznie i przebija ją na wylot.

Po chwili z jej wnętrza, jak z jajka wychodzącego, wynurza się niepokojące, wężowate stworzenie i szybko wpełza poza Jednostkę Izolacyjną.''',
"2054": '''"Czy to... prawda?"

Choć nie wydaje się, by całkiem zgodziła się z tym, co powiedział Grzesznik {0}, wygląda na to, że przynajmniej częściowo rozwiało to jej niepokój.

"Dzięki. Ja chyba... zbyt pesymistycznie na to patrzyłam."

Dziewczyna szeroko się uśmiecha, wręczając {0} coś.

"To znak naszej przyjaźni. Proszę, przyjmij go!"

"I nie zapomnij mi dać znać, gdy pojawi się zło, dobrze?"

... Ale nie wiem, jak długo utrzyma się to roześmiane usposobienie.''',
"2055": '''Mały ptaszek grzecznie krąży po Jednostce Izolacyjnej, podczas gdy {0} dogląda żerdzi.
{0} wyszedł, kończąc pracę bez szwanku, lecz nagle Licznik Klifot małego ptaszka zaczął spadać.

"... To ma tak działać, mimo że praca się udała?"
"To nie jest teraz istotne! Ptak wydostał się z jednostki!"
"Naprawdę słodki, ale... A, ałaj! Czemu mnie tak dziobie?"

Wydostawszy się ptaszek zaczął dziobać Grzeszników, jak mu się podobało.
My pośpiesznie wymknęliśmy się z korytarza, uciekając przed nim.''',
"2056": '''Mały ptaszek grzecznie krąży po Jednostce Izolacyjnej, podczas gdy {0} dogląda żerdzi.
Chyba spodobał mu się Grzesznik?
Ptaszek zdjął z żerdzi wiszący naszyjnik i założył Grzesznikowi na szyję.''',
"2057": '''Ptak Karzący''',
"2058": '''Licznik Klifot 1.76 MHz nagle zaczął spadać, gdy {0} wychodził z Jednostki Izolacyjnej — mimo że praca zakończyła się powodzeniem.

"C-czemu to spada?"
"Chwileczkę, z korytarza dobiega jakiś dziwny dźwięk..."

Kłębiasty szum zapełnił korytarz, zasłaniając nam widok.
Za nim nastąpiły narastające trzaski i głośne wybuchy; Grzesznicy zaczęli niepokojąco rozglądać się po boku.
Zabrałem Grzeszników i pośpiesznie wymknąłem się z korytarza, zanim zrobiłoby się gorzej.''',
"2059": '''{0} zakończył pracę wynikiem "Dobry".
Na piersi wychodzącego Grzesznika przyczepione było radio, trzaskające szumem podobnym do tego, który dobiegał z wnętrza Jednostki Izolacyjnej.''',
"2060": '''1.76 MHz''',
"2061": '''Kto wejdzie?''',
"2062": '''{0} nakarmił Królową Pszczół i wyszedł.
Wychodząc, Grzesznik łapał się za głowę, jęcząc na ból.

"Hm... Dobrze wstrzymałeś oddech, prawda? W każdym razie trzeba będzie pobrać próbkę."

Badacz zebrał zarodniki i pośpiesznie zniknął z pomieszczenia.''',
"2063": '''{0} nakarmił Królową Pszczół i wyszedł.
W dłoni wychodzącego Grzesznika leżało coś pachnące słodko.
Nie wiem, czy to podarunek wdzięczny za kawał mięsa, czy znak pozostawiony na przyszłą ofiarę...
Ale postanowiliśmy wziąć, na wypadek, gdyby się przydało.''',
"2064": '''Opcje Prezentu Królowej Pszczół''',
"2065": '''Kto spróbuje?''',
"2066": '''Grzesznik {0} wsunął rękę do podejrzanej maszyny.
Twarz Grzesznika wykrzywiła się w bólu, lecz po chwili pokazał gestem, że da radę.
Wtedy z maszyny na krótko popłynęła dziwaczna, piękna pieśń.

"A... T-to było za krótko. Więcej... Daj posłuchać więcej!"

Proszący o pomoc wcisnął ramię Grzesznika {0} jeszcze głębiej w maszynę.
Wręczył skręcającym się w bólu {0} gitarę i zaczął stroić własny instrument.''',
"2067": '''Grzesznik {0} wsunął rękę do podejrzanej maszyny.
Twarz Grzesznika wykrzywiła się w bólu, lecz po chwili pokazał gestem, że da radę.
Wtedy z maszyny na krótko popłynęła dziwaczna, piękna pieśń.

"N-najpierw skończyć strojenie... nim zapomnę melodię."

Proszący o pomoc zaczął stroić instrument tak, by zgadzał się z dźwiękiem maszyny.
Grzesznik {0} wyjął rękę i podniósł leżącą obok gitarę.''',
"2068": '''Opcje Prezentu Śpiewającej Maszyny''',
"2069": '''Grzesznik {0} wsunął rękę do podejrzanej maszyny.
Twarz Grzesznika wykrzywiła się w bólu, lecz po chwili pokazał gestem, że da radę.
Wtedy z maszyny na krótko popłynęła dziwaczna, piękna pieśń.

"A... T-to było za krótko. Więcej... Daj posłuchać więcej!"

Proszący o pomoc wcisnął ramię Grzesznika {0} jeszcze głębiej w maszynę.
Wręczył skręcającym się w bólu {0} bas i zaczął stroić własny instrument.''',
"2070": '''Grzesznik {0} wsunął rękę do podejrzanej maszyny.
Twarz Grzesznika wykrzywiła się w bólu, lecz po chwili pokazał gestem, że da radę.
Wtedy z maszyny na krótko popłynęła dziwaczna, piękna pieśń.

"N-najpierw skończyć strojenie... nim zapomnę."

Proszący o pomoc zaczął stroić instrument tak, by zgadzał się z dźwiękiem maszyny.
Grzesznik {0} wyjął rękę i podniósł leżący obok bas.''',
"2071": '''Gdy Grzesznik {0} wsunął ramię do maszyny, ta odpowiedziała piękną pieśnią.

"... N-nie, nie. Skoro zniknie instrument, muszę usłyszeć jeszcze bardziej doskonały rytm."
"No więc... Nic nie gra muzyki tak fascynującej, jak człowiek."

Wtedy rzucił nam instrument, jakby go wręczał, i wcisnął Grzesznika {0} w maszynę.
Zanim zdążyliśmy cokolwiek zrobić, urządzenie zaczęło przeżuwać i pożerać {0}...
Mokre rozdzieranie i odrażający chrzęst ciała i kości {0} rozbrzmiały w Jednostce Izolacyjnej jak muzyka.
Ujęty tym rytmem, podejrzany zaczął czyhać na innych Grzeszników.
Błyskawicznie uciekliśmy z Jednostki Izolacyjnej.''',
"2072": '''Gdy Grzesznik {0} wsunął ramię do maszyny, ta odpowiedziała piękną pieśnią.

Po długim, zadumowym słuchaniu Nieznajomy z zadowoleniem skinął głową i wręczył {0} pozostały instrument.''',
"2073": '''Opcja Prezentu Śpiewającej Maszyny 2 - w przypadku zdobycia Harmony Guitar''',
"2074": '''Opcja Prezentu Śpiewającej Maszyny 2 - w przypadku zdobycia Self-playing Bass''',
"2075": '''Kto pomoże temu żołnierzowi zaznać spokoju?''',
"2076": '''Żołnierz przygnieciony przez gruz jęcza w agonii.

'Proszę, po prostu mnie zabij… To zbyt boli.'

Nie można tego człowieka zignorować.''',
"2077": '''"Gyaagh…!"

Sztylet wszedł w niewłaściwe miejsce.
Krwawe jęki żołnierza i twarz pełna grozy ciągnęły się jak wieczność.

Po jakimś czasie cierpiący żołnierz zgasł.
W oczach mu zostały tylko żal i nienawiść.''',
"2078": '''"Dzięk…uję…"

Sztylet w mgnieniu oka przebił serce żołnierza.
Rytm życia, czuty przez ostrze, wnet zamarł, a żołnierz zasnął z ulgą na twarzy.''',
"2079": '''Wieczny Odpoczynek''',
"2080": '''Chyba kulka musi trafić do czerwonego pola o liczbie wyższej niż 4.
Kto ma kręcić ruletką?''',
"2081": '''"Lubić czerwony kolor! Lubić czerwony kolor! Lubić! Lubić!"

Wzmocnieni krzyczeli w dziwnym rytmie.

"Czerwona 4!!!"

Jak tylko wykrzyczeli liczbę, mocno zakręcili ruletką.
A potem wciśnili Grzesznikowi w dłoń kulkę ruletki.''',
"2082": '''"Bita! Bita, bita!"

Zaledwie kulka wpadła do innego pola, wzmocniony, który kręcił ruletką, trzasnął Grzesznika wielką ręką.

Próbowany Grzesznik osunął się na ziemię i gra nie mogła się dalej toczyć…''',
"2083": '''"Przegrana! Porażka!! Ugh-ack!"

"Ulepszony" krupier upadł, iskrząc i bucząc.
Nawet jego ostatnie konwulsje brzmiały rytmicznie.''',
"2084": '''Ekscytująca Edukacja z Nadmiarem Przemocy!''',
"2085": '''Teraz kulka musi trafić do żółtego pola o liczbie wyższej niż 6.
Kto ma kręcić ruletką?''',
"2086": '''"Nie ma~ czasu~ na b. Ó. L!"

Wzmocnieni chechocząc ponownie zakręcili ruletką.

"Lubić żółty kolor! Lubić żółty kolor! Żółty! Żółty! Żółty!"

"Żółta 6!!!"''',
"2087": '''"Nadciąga pięść~! Gotów? Pędem-mędem-ledem!"

Wzmocniony, który kręcił ruletką, wymachnął wielką ręką i trzasnął Grzesznika.

Próbowany Grzesznik osunął się na ziemię i gra nie mogła się dalej toczyć…''',
"2088": '''"Wszystko przegrane! Znowu lipa!! A-aaa-argh!"

"Ulepszony" krupier upadł, iskrząc i bucząc.''',
"2089": '''Teraz kulka musi trafić do niebieskiego pola o liczbie wyższej niż 8.
Kto ma kręcić ruletką?''',
"2090": '''"Zabawy nie można odmówić! Ani. Odrobinę!"

Wzmocnieni, śpiewając, kręcą ruletką.

"Lubić niebieski kolor! Lubić niebieski kolor! Niebieski! Niebieski! Niebieski!"

"Niebieska 8!!!"''',
"2091": '''"BACH!"

Wzmocniony, który kręcił ruletką, wymachnął wielką ręką i trzasnął Grzesznika.

"KONIEC GRY! Czas na nagrodę pocieszenia!"
Wzmocnieni cisnęli w nas coś, po czym gdzieś odeszli.''',
"2092": '''"Wszystko! Wszystko przepadło!! Diabli!"

"Ulepszony" krupier upadł, iskrząc i bucząc.

Wszyscy pozostali wzmocnieni rozpadli się razem z nim w tej samej chwili.
Czy wygraliśmy…?

W hałdzie cynowego złomu coś się lśniło.
Podnieśliśmy to ostrożnie.''',
"2093": '''Kto z nas rozleje najwięcej łez?''',
"2094": '''Nad zapieczętowanymi drzwiami widnieje napis.

'Udowodnij trwogę i lęk.
Napełnij czarę łzami.\'''',
"2095": '''[{0}] nie zdołał napełnić czary łzami.
Drzwi trzeba było otwierać wspólnymi siłami wszystkich.''',
"2096": '''[{0}] napełnił czarę swoimi łzami.
Czara pełna łez zeszła w głąb ziemi, a brama się otworzyła.''',
"2097": '''Kto przejdzie rozżarzonym przejściem?''',
"2098": '''Na końcu rozżarzonego przejścia widać drzwi.
Obok nich widnieje napis.

'Udowodnij niemoc i zgniliznę.
Wypal ścieżkę własnymi krokami.\'''',
"2099": '''[{0}] wszedł gołą stopą na rozżarzoną drogę.
Lecz nie znosząc żaru, zawrócił.
Niepodzielnie wszyscy musieliśmy przejść rozżarzone przejście.''',
"2100": '''[{0}] przeszedł gołymi stopami rozżarzoną drogę.
Gdy dotarł na drugi koniec, obok drzwi wynurzył się panel.

Gdy [{0}] go użył, przejście zaczęło stygnąć.
Reszta przeszła bez szwanku.''',
"2101": '''Kto najlepiej odprawi pokutę?''',
"2102": '''Nad wielką bramą widnieje napis.
'Jedynie pokutujący mogą przejść.
Ukłuj ciało cierniami; przez ból odkup grzechy.\'''',
"2103": '''[{0}] wszedł na urządzenie nabite kolcami.
Krzyk rozbrzmiał w hali.
Lecz nic nie zareagowało.

W końcu, po kilku próbach rytuału, ledwie udało się otworzyć drzwi.''',
"2104": '''[{0}] wszedł na urządzenie nabite kolcami.
Krzyk pełen agonii rozbrzmiał w hali.

Wnet drzwi otworzyły się z ciężkim chłopotem.
Chyba zdjęło się z serca {0} jakiś ciężar.''',
"2105": '''Który Grzesznik zdoła przekonać Inkwizytorów?''',
"2106": '''Najpierw spróbujmy rozmowy.''',
"2107": '''[{0}] zagadnął Inkwizytora.
Lecz nie zdążył wymienić paru słów, gdyż Grzesznika wyproszono.

Chyba dziś miecz przeważa nad piórem.''',
"2108": '''[{0}] podeszł do Inkwizytora i wygłosił pociągającą mowę.
Po chwili dyskusji Inkwizytorzy otworzyli nam drogę.''',
"2109": '''Kto otworzy te drzwi?''',
"2110": '''Stal jest gruba, lecz siła Grzeszników może i by dała radę.
Kto najlepiej się nadaje do tego zadania?''',
"2111": '''[{0}] pchnął drzwi z całej siły.

"...Nie wyjdzie."

Drzwi nie drgnęły ani na włos.

Jakże ciekawe, co skrywają za sobą...

Ale nie było wyjścia: trzeba było opuścić pokój.''',
"2112": '''[{0}] pchnął drzwi z całej siły.

"Chrrr…"

Drzwi lekko się poruszały, lecz siły wciąż brakowało.

"Dość, przestań…"

Chciałem powiedzieć Grzesznikowi, by przestał, lecz [{0}], jakby nie słysząc otoczenia, pchał drzwi z potworną koncentracją.

Czas płynął…

"Jest!"

Drzwi w końcu się otworzyły.
Za nimi skrywała się ukryta droga.''',
"2113": '''Przed Zapieczętowanymi Drzwiami''',
"2114": '''Skrupulatny Grzesznik świetnie się tu sprawdzi…''',
"2115": '''Na pewno istnieje droga inna niż naiwnie frontalne uderzenie.
Może dokładne rozejrzenie się coś da.''',
"2116": '''[{0}] rozejrzał się wokół drzwi.

Lecz choć czas mijał, nic nie znalazł.

"Cóż…"

Z żalem nie pozostało nic innego, jak opuścić pokój.''',
"2117": '''[{0}] rozejrzał się wokół drzwi.

"……."

Coś przy murze obok drzwi wyskrobywał i macał,
a potem [{0}] wydał dźwięk narastającej siły.

"Co to?!"

I drzwi się otworzyły.

Obok drzwi samotnie wystawała cegła.
[{0}] oświadczył, że odepchnął ją na właściwe miejsce i drzwi się otworzyły, po czym przeszedł w środek, jakby nic.

Za drzwiami skrywała się ukryta droga.''',
"2118": '''Kto najlepiej skrada się przez las, by zadać cios od tyłu?''',
"2119": '''Las jest dość gęsty, lecz nie pozbawiony szczelin.

Umiejętnie go używając, możemy umknąć oczom Inkwizytorów i uderzyć od tyłu.
Jeśli się uda, sama walka przyjmie korzystniejszy przebieg.''',
"2120": '''[{0}] powoli wszedł w las.
Niebawem przy bramie wybuchło zamieszanie.

"Co to?"

"Chyba heretyk; co on tu robi?"

"Chyba się potknął."

... Chyba zasadzka się nie udała.''',
"2121": '''[{0}] powoli wszedł w las.
Niebawem dwóch-trzech Inkwizytorów w mgnieniu oka powaliło się na ziemię.

"Heretycy! Heretycy!"

Choć nie pokonaliśmy wszystkich od razu, ich szyk już się załamał.
Gdy pokonamy nadchodzących, będzie można przejść.''',
"2122": '''Pierwsza Brama''',
"2123": '''A więc, kto ma przystąpić do wykonania tego planu?''',
"2124": '''Możemy rozproszyć ich uwagę, wywołując gdzieś indziej zamieszanie.
Problem w tym, jak je wywołać…

"Wysłuchajcie, wysłuchajcie — mam plan!"

Chyba można jej dać głos.

…Nie wiadomo, czy to naprawdę dobry pomysł, ale nie wygląda na zły.''',
"2125": '''{0} przystąpił do wykonania planu.

"…! Heretyk! Rzucać gwoździe!"

"Szli stamtąd; tam chmara heretyków."

… Tak i miało być.
Nie ma wyjścia. Trzeba przebić się wprost.''',
"2126": '''{0} przystąpił do wykonania planu.

"W-wait…"

"Hej, sprawdźmy, co tam."

Inkwizytorzy strzegący bramy ruszyli w stronę, gdzie był Grzesznik {0}.

"Dywersja wraca! Mówiłem przecież! Plan bez skazy, od pomysłu po wykonanie!"

Mistrzyni intrygi dumnie oznajmia.

Naprawdę nie spodziewałem się, że aż tak dobrze zadziała…
Gdy ogarniemy pozostałych Inkwizytorów, będzie można przejść.''',
"2127": '''Czy pozwolić, by Sinclair poradził sobie sam?
A może rozkazać innemu Grzesznikowi odbić atak?''',
"2128": '''"Heretycy! Heretycy nadejść!"

Gdy Grzesznicy się zbliżyli, Inkwizytor porzucił torturowanego człowieka i rzucił się na nas.

"Ty skurwysynu!"

Sinclair stanął przeciwko niemu na czele szyku.
Lecz ten wielki młot zdaje się przerastać broń Sinclaira.''',
"2129": '''Poprosiłem Grzesznika {0}, lecz…

Wygląda na to, że machnięcie olbrzymiego młota przerastało jego możliwości.

Wokół chwiejnego [{0}] zaczęli się gromadzić Inkwizytorzy.
Nastawienie jest niekorzystne, ale walkę trzeba kontynuować.''',
"2130": '''Lepiej będzie poprosić Grzesznika {0}.
Młot odbił się, a Inkwizytorzy, zaskoczeni kontratakiem, porozchodzili się poruszeni.

Jeśli teraz przejmiemy inicjatywę, walka pójdzie o wiele łatwiej.''',
"2131": '''Mimo wszystko postanowiłem zaufać jemu.

"Raaaah!!"

Sinclair przyłożył halabardę do trzonu młota i osunął pędzący młot w bok.

Młot odbił się, a Inkwizytorzy, zaskoczeni, porozchodzili się poruszeni.
Jeśli teraz przejmiemy inicjatywę, walka pójdzie o wiele łatwiej.''',
"2132": '''Kto Sądzi Sędziego''',
"2133": '''Któremu Grzesznikowi zlecić przyniesienie przedmiotu?''',
"2134": '''Grzesznik łatwo kuszący się od błyskotek i lichych ozdób pewnie przebi się przez ten makabryczny bałagan po przedmiot.
Z kolei Grzesznik obojętny na takie rzeczy przyjmie to polecenie niechętnie.''',
}

lines = [l for l in SRC.read_text(encoding="utf-8").splitlines() if l.strip()]
expected = {}
for l in lines:
    seq, rest = l.split("||", 1)
    expected[seq.strip()] = rest

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

for k, v in parts.items():
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_21.json OK: {len(parts)} wpisów (expected {len(expected)})")
