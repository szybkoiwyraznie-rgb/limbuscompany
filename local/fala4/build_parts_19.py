# -*- coding: utf-8 -*-
# fala4 parts_19: AbEvents seq 1843-1940 (Canto VI kontra Heathcliff / Cathy, Canto VII konfesjonal, Canto VIII Lasso/jar, Canto IX fairies/moth/Heishou You)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_19.txt"
OUT = ROOT / "fala4" / "parts_19.json"

RAW = {
"1843": '''Atak Heathcliffa…''',
"1844": '''Heathcliff z innego świata wpatruje się w Heathcliffa.

Każde naczynko krwi w jego zaczerwienionych oczach zdaje się tętnić płonącą nienawiścią.

"Twoja dziecinna przygoda... kończy się tutaj."

"Rzuć się ze skalnego urwiska cierpienia. Niech rozpacz dręczy cię, aż twe ciało uderzy o ziemię, zimne."

"To najmniejsza ekspjacja, jaką możesz zapłacić Cathy jako jej zabójca."

"Ten wyrodek, nawet teraz...?!"

Heathcliff rusza pędem, niezdolny już się powstrzymać.''',
"1845": '''Heathcliff rusza naprzód, wrzeszcząc, pochłonięty gniewem... być może jednak gniew stanął mu w drodze do chłodnej oceny.

"Haah..."

Heathcliff z innego świata czytał jego ruchy jak otwartą księgę; śmiertelny kontratak spadł na Heathcliffa.

"Pogódź się z losem, Heathcliffie. Przyjmij w objęcia śmierci."

Heathcliff z innego świata przemawia do naszego Heathcliffa, który wstrząśnięty osuwa się na kolana.

"Tak... może masz rację. Może jestem tylko marnym łajdakiem, jak powiedziałeś..."

"Ale... najpierw to ja cię zabiję...!"

... Heathcliff jeszcze się nie poddał.

Pozostali Grzesznicy też stają do walki. To wciąż nie koniec.

"... No dobrze. To dobrze, Heathcliffie. Prawda?"

"Żywij się do mnie urazą, nienawidź mnie. Nie ustępuj. Bo to będzie początek twej wędrówki, by zabić każdego Heathcliffa... wędrówki, która kończy się twoją zagładą!"

"Razem... wszyscy spadniemy aż na samo dno tej otchłani!"

Znów ryka z rozpaczy. Bitwa szaleje dalej.''',
"1846": '''"Gaah...!"

Heathcliff pędzi szturmem naprzód, wrzeszcząc z gniewu, i trafia Heathcliffa z innego świata prosto w czoło.

"Tak... może masz rację. Może jestem tylko marnym łajdakiem, jak powiedziałeś..."

"Ale... najpierw to ja cię zabiję...!"

Ów Heathcliff wydaje krótki chichot.

"Dobrze! Bardzo dobrze, Heathcliffie! Podoba mi się to."

"Powalaj mnie w kółko, aż nie zostanie ze mnie kałuża krwi! Będę tylko jednym z wielu, wielu Heathcliffów, których zabijesz po drodze ku własnej zagładzie!"

"Razem! Wszyscy spadniemy aż na samo dno tej otchłani!"

Powoli się podnosi, jakby pędzony aurą szaleństwa. Przy każdym wypowiedzianym słowie z jego ust wydobywa się krwista piana.

To wciąż nie koniec... Grzesznicy też doskonale o tym wiedzieli. Stanęli gotowi, by walczyć dalej.''',
"1848": '''Z kim mam iść?''',
"1849": '''Heathcliff, Pogrążony w Żałobie, drży i chwiejnie się kołysze.
Co to za ciecz sącząca się z jego ust? Krew... czy łzy pełne smutku?
... To może być nasza szansa, by przekazać Heathcliffowi coś ważnego.''',
"1850": '''Podeszedłem do Heathcliffa, mając [{0}] u swego boku.

"<Heathcliffie.>"

Ostrożnie próbuję z nim rozmawiać, lecz on cofa się, jakby obawiał się czegoś przerażającego.

... Może mój głos do niego nie dociera.

Proszę Grzesznika {0}, by przekazał Heathcliffowi moje słowa.

"<Nie mogę współczuć wszystkiemu, co przeszedłeś. Nie mam takiego doświadczenia...>"

"<... Ale wiem jedno: te działania nic nie zdejmią z twej agonii.>"

"...!!!!"

Nagle wyrywa się z niego żałobny lament.

Może moje słowa nie zostały zrozumiane, a może po prostu sypnęłem solą na jego rany.

Ten boleczny krzyk zdaje się przeszywać nasze serca. Moje i Grzeszników...''',
"1851": '''Podeszedłem do Heathcliffa, mając [{0}] u swego boku.

"<Heathcliffie.>"

Ostrożnie próbuję z nim rozmawiać, lecz on cofa się, jakby obawiał się czegoś przerażającego.

... Może mój głos do niego nie dociera.

Proszę Grzesznika {0}, by przekazał Heathcliffowi moje słowa.

"<Nie mogę współczuć wszystkiemu, co przeszedłeś. Nie mam takiego doświadczenia...>"

"<... Ale wiem jedno: te działania nic nie zdejmią z twej agonii.>"

Może owe słowa na coś u niego wpłynęły.

Heathcliff, Pogrążony w Żałobie, wił się i cichutko warczał, jakby coś wewnątrz go boleło.

Nie wiem, czy to mu pomogło, czy tylko sypnęliśmy solą na jego rany, ale...

... podnosi się na nogi. Na pewno to jeszcze nie koniec.''',
"1852": '''Teraz muszę przyjąć w siebie smutek Heathcliffa. Kto pójdzie ze mną?''',
"1853": '''Heathcliff, Pogrążony w Żałobie, znów osuwa się na ziemię.

Śpierczo dyszy i dziko potrząsa głową. Trudno na to patrzeć.

Ciecz wciąż się rozlewa, zbierając na ziemi w małą kałużę.''',
"1854": '''Podeszedłem do Heathcliffa, mając [{0}] u swego boku.

"<Nie pozwól, by ta nienawiść cię pochłonęła, Heathcliffie.>"

Nie... coś podobnego mówiłem też wtedy, gdy Sinclair niemal się roztopił.

Muszę znaleźć słowa, które naprawdę dotrą do serca Heathcliffa...

"...!"

Może zbyt długo się wahałem.

A może poczuł się zagrożony przez Grzesznika tuż obok mnie, stojącego z dobytą bronią.

Heathcliff, Pogrążony w Żałobie, nagle się podskoczył i przybrał napiętą, agresywną postawę.

Może słowa już nic tu nie poradzą...''',
"1855": '''Znów podeszedłem do Heathcliffa, mając [{0}] u swego boku.

"<Nie pozwól, by ta nienawiść cię pochłonęła, Heathcliffie.>"

Ach, nie. To nie to...

Muszę znaleźć słowa, które naprawdę dotrą do jego serca.

"<Wszystko się zmieniło. Ty, ludzie wokół ciebie... to już nie ta przeszłość.>"

"<Wciąż możesz się zmienić i jesteś w stanie to zrobić. A obok są i tacy, którzy ci w tym pomogą.>"

"<Odkręcę zegar tyle razy, ile potrzebujesz.>"

"<Aż w końcu zobaczysz ścieżkę, którą naprawdę masz kroczyć...>"

... Czyżby nas usłyszał?

Pozostaje mi tylko mieć nadzieję, że ten cichy pomruk to dobry znak...''',
"1856": '''Kto zagada do Nelly?''',
"1857": '''Przed nami stoi kobieta. Ciało i umysł ma wycieńczone, przytłoczone; tonie w zapomnieniu czasu.''',
"1858": '''Grzesznik {0} podszedł do Nelly.

W oczach Nelly płonęło dziwne pragnienie.

Może to była zazdrość, a może oczekiwanie na coś...

"Ona..."

"Dała mi zwierciadło najpiękniejsze, najbardziej kuszące. Olśniewało jak lśniący manicure."

Nelly zadrżała, porwana przez niezrozumiałe uczucie, i szepnęła chłodnym, obojętnym głosem.

"Tam zobaczyłam. Ten... ten rodzaj życia, który został mi wyznaczony."

Może smutek w jej głosie rozproszył {0}.

Łańcuchy, które wyrwały się z walizki Nelly, oplatają całe ciało {0}.

Grzesznik {0} został przybity do balustrady, z odsłoniętymi newralgicznymi punktami.

... Nie pozostaje nam nic innego, jak kontynuować tę walkę.''',
"1859": '''Grzesznik {0} podszedł do Nelly.

W oczach Nelly płonęło dziwne pragnienie.

Może to była zazdrość, a może oczekiwanie na coś...

"Ona..."

"Dała mi zwierciadło najpiękniejsze, najbardziej kuszące. Olśniewało jak lśniący manicure."

Nelly zadrżała, porwana przez niezrozumiałe uczucie, i szepnęła chłodnym, obojętnym głosem.

"Tam zobaczyłam. Ten... ten rodzaj życia, który został mi wyznaczony."

Może smutek w jej głosie rozproszył {0}.

Łańcuchy, które wyrwały się z walizki Nelly, oplatają całe ciało {0}.

"Nie chcę już dłużej być przywiązana do ciebie... ani do Panienki. Stało się."

Grzesznik {0} został przybity do balustrady, z odsłoniętymi newralgicznymi punktami.

... Nie pozostaje nam nic innego, jak kontynuować tę walkę.''',
"1860": '''Grzesznik {0} podszedł do Nelly.

W oczach Nelly płonęło dziwne pragnienie.

Może to była zazdrość, a może oczekiwanie na coś...

"Ona..."

"Dała mi zwierciadło najpiękniejsze, najbardziej kuszące. Olśniewało jak lśniący manicure."

Nelly zadrżała, porwana przez niezrozumiałe uczucie, i szepnęła chłodnym, obojętnym głosem.

"Tam zobaczyłam. Ten... ten rodzaj życia, który został mi wyznaczony."

Grzesznik {0} odskoczył w tył, przestraszywszy się nagłego metalicznego dźwięku, lecz widocznie było już za późno.

Łańcuchy, które wyrwały się z walizki Nelly, oplatają ramię {0}.

Choć ruchy Grzesznika {0} są ograniczone... może da się to przewrotnie wykorzystać przeciwko Nelly.''',
"1861": '''Grzesznik {0} podszedł do Nelly.

W oczach Nelly płonęło dziwne pragnienie.

Może to była zazdrość, a może oczekiwanie na coś...

"Ona..."

"Dała mi zwierciadło najpiękniejsze, najbardziej kuszące. Olśniewało jak lśniący manicure."

Nelly zadrżała, porwana przez niezrozumiałe uczucie, i szepnęła chłodnym, obojętnym głosem.

"Tam zobaczyłam. Ten... ten rodzaj życia, który został mi wyznaczony."

Grzesznik {0} odskoczył w tył, przestraszywszy się nagłego metalicznego dźwięku, lecz widocznie było już za późno.

Łańcuchy, które wyrwały się z walizki Nelly, oplatają ramię {0}.

"Nie chcę już dłużej być przywiązana do ciebie... ani do Panienki. Stało się."

Choć ruchy Grzesznika {0} są ograniczone... może da się to przewrotnie wykorzystać przeciwko Nelly.''',
"1863": '''Krzycz. Krzycz, że możemy ją usłyszeć.''',
"1864": '''"Co się... dzieje...?"

Słaby, rozpaczliwy głos niesie echem. Straszliwie drży.

"Nie o to prosiłam... nie o to..."

Ostrożnie zadaję głosowi pytanie.

"<Czyżby to przez to wszystko...>"

"Nigdy nie chciałam Heathcliffa, który istnieje tylko dla Catherine i wyłącznie dla niej..."

... Wydaje mi się, że nie słyszy naszych głosów.

"Chciałam tylko... żeby każdy Heathcliff był szczęśliwy..."

"Chciałam tylko... zabić każde moje istnienie..."

"Proszę... niech ktoś mi pomoże."

"Czy ktoś mnie w ogóle słyszy?!"''',
"1865": '''"<Chyba naprawdę nas nie słyszy...>"

Heathcliff i ja krzyczeliśmy, jak tylko mogliśmy, lecz żadne słowo do niej nie dotarło.

Panuje całkowita cisza, przerywana jedynie cichym płaczem Catherine.

"... Nie szkodzi. I tak nie spodziewałem się, że będzie tak łatwo."

"Ale ten głos... to przecież ona. Jestem pewien."

"Będę krzyczał w kółko, aż mnie usłyszy. Będę krzyczał, że już nigdy nie ucieknę."

Heathcliff zaciska zęby, pełen determinacji. Pozostali Grzesznicy ustawiają się obok niego jak w linii, jakby zaczerpnęli otuchy z jego postanowienia.

Tak. Jeszcze możemy to zrobić.''',
"1866": '''"To..."

Skądś zaczyna bije ciepłe światło Złotej Gałęzi.

"Heathcliffie?! To ty? To ty tam jesteś?"

"T-tak, Cathy! Wróciłem! Ja..."

Smutek. Radość. Gniew. Obsesja... Czuję burzę uczuć szalejących w Heathcliffie.

"Ach... A jednak cisza... Nie słyszę jego głosu..."

Te same uczucia słychać w głosie Catherine.

"Diabli wzięli..."

Ciepło powoli gaśnie, pochłaniane przez chłód.

Głosu Catherine już nie słyszę.

"Ćś. Wiedziałem, że nie będzie tak łatwo."

Lecz Heathcliff nie pozwala, by rozczarowanie go powstrzymało. Z determinacją maszeruje naprzód.

... Pozostali Grzesznicy podążają za nim, gotowi do walki.''',
"1867": '''Którego Grzesznika wysłać?''',
"1868": '''"Cathy, ja...!"

Zanim Heathcliff zdążył coś powiedzieć, piskliwy krzyk przecina nam głowy.

"Catherine!!! Nie zawracaj mi teraz głowy!!!"

"Obiecałyśmy, nieprawdaż? Obiecałyśmy zabić nas wszystkie, żeby Heathcliff mógł znaleźć szczęście!!!"

W tym ostrym głosie brzmi dziwne ciepło, jakby to był ktoś inny.

"Nie, ja..."

Może dwie Catherine walczą o panowanie.

Jedna z jej kolosalnych dłoni dygotuje i chwieje się.

... To może być nasza szansa, by obezwładnić tę dłoń.''',
"1869": '''[{0}] natychmiast pojął, o co mi chodzi, i pędem rzucił się w stronę dłoni.

"PRECZ!!!"

Może ktoś, kogo uznała za nieważnego, rzucał się w oczy tym bardziej.

Grzesznik {0} ledwo zdążył uknąć się przed wymachującą dłonią.''',
"1870": '''"Doskonale wiem, do czego zmierzasz...!"

Heathcliff ma na twarzy najpoważniejszy wyraz, jaki u niego widziałem, gdy pędzi w stronę ogromnej dłoni.

"Heathcliffie?! Jak mogłeś...!"

Rozpoznała Heathcliffa natychmiast, mimo całego tego chaosu.

"Cholera!"

Heathcliff ledwo zdążył uknąć się przed wymachującą dłonią.

"<Heathcliffie...>"

"Nie stój z tak przygnębioną gębą, Zegarowa Łepko. Bądź śmiały."

"Ja już się nie poddam. Już nigdy się nie poddam."''',
"1871": '''[{0}] natychmiast pojął, o co mi chodzi, i pędem rzucił się w stronę dłoni.

"N-nie może być...!"

Dobrze. Zaskoczyliśmy ją... i obezwładniliśmy dłoń.

Instynktownie wiedziałem...

... że jesteśmy tak, tak blisko.''',
"1872": '''"Doskonale wiem, co masz na myśli...!"

Heathcliff ma na twarzy najpoważniejszy wyraz, jaki u niego widziałem, gdy pędzi w stronę ogromnej dłoni.

"Ach, Heathcliffie...!"

"Oddaj mi moją Cathy... Tyle jej jeszcze muszę powiedzieć...!"

Nagłe natarcie Heathcliffa całkowicie zaskoczyło dłoń i z powodzeniem ją obezwładniło.

Instynktownie wiedziałem...

... że jesteśmy tak, tak blisko.''',
"1873": '''Wyrwij się z trumny.''',
"1874": '''Niech to diabli, to...

... trumna Cathy.

Tak zimno... i tak ciemno w środku.

... Tu spędziłaś całe życie, zamknięta...

Tylko... dla mojego szczęścia...

Ty, która tak, tak nienawidziłaś ciemności...''',
"1875": '''Gdybym... gdybym tylko odczekał, aż usłyszę twoje słowa do końca.

Gdybym tylko... nie uciekał. Gdybym tylko sam podszedł, by z tobą porozmawiać.

Co za beznadziejny, głupi chałas.

ALE...!

“…!”

"Więc wydostałeś się z trumny, Heathcliffie?"

"Bezsens. Wszystko to bezsens...! Powinieneś zostać tam, dusząc się w największym żalu swego życia!"

“Zamknij się.”

Już nie ucieknę. Nie tutaj, na końcu wszystkich rzeczy.

Wiem, że jest za późno. Ale... skorzystam z tej szansy, zanim ona także przepadnie na zawsze.

Nawet jeśli ta szansa nie doprowadzi mnie do mojego szczęścia.

Nawet jeśli ta droga nie zakończy się twoim szczęściem.

Bo na pewno wiem jedno: dopóki nasze słowa pozostaną niewypowiedziane...

... nikt nigdy nie będzie szczęśliwy.

“…Rozumiem.”

"Masz rację. Pragnąć twego szczęścia, nawet nie próbując z tobą rozmawiać, ze strachu... Nigdy... nigdy nie powinienem był tego robić. Pomyliłem się."

Wydało mi się...

Że usłyszałem głos Cathy.''',
"1876": '''Możemy może wrócić do konfesjonału; wcześniej niewiele tam zrobiliśmy.

Kilku Grzeszników doradziło powrót do konfesjonału i tak też zrobiliśmy.

<i>Prosimy podejść, kto pragnie wyznać swoje grzechy i odbyć konsultację.</i>

Głos niesie się spośród wnętrza konfesjonału.

Może, jeśli wyznamy nasze grzechy, przed nami otworzy się nowa droga.

Który Grzesznik potrafi odsłonić swoje szczere serce?''',
"1877": '''Grzesznik {0} wyszedł naprzód, by wyznać grzechy, lecz wyraz jego twarzy stawał się coraz bardziej skrępowany.

Pewnie nieprzyjemnie jest opowiadać o sobie prawdę całkiem obcej osobie.

Kiedy opowieść Grzesznika się kończy, postać za przegrodą sypie słowa pocieszenia i rady.

<i>Być może pomoże ci karanie grzechów tym biczem.</i>

Cierniowy bicz łagodnie wysuwa się spod przegrody konfesjonału.

Może to wyznanie było kluczem: przestrzeń wokół nas faluje i przed nami otwiera się nowa droga.''',
"1878": '''Postać za przegrodą konfesjonału wyraża żal nad spowiedzią {0}.

<i>Twój grzech wymaga głębokiej refleksji.</i>

<i>Karaj swój grzech tym biczem; to przyniesie ulgę.</i>

Cierniowy bicz wysuwa się spod przegrody konfesjonału.

Gdy podnosimy bicz, przestrzeń wokół nas faluje, a nowa droga się otwiera.''',
"1879": '''Który Grzesznik torować będzie drogę przez ciernie?''',
"1880": '''"Jak żałować; nie czekały ich już żadne przygody."

"Nadeszła pora, by Rycerz i Giermek wrócili do domu."

"Do domu, gdzie ich Rod znosił tyle i czekał na ich powrót."

"Jeśli chcecie dowiedzieć się, co działo się dalej, przebijcie się przez ciernie."''',
"1881": '''Grzesznik {0} wszedł w ciernie, próbując utorować drogę reszcie z nas.

Ile by nie starał się przebić, krzaki były po prostu zbyt gęste, by przejść bez przelanej krwi.

Gdy przebiliśmy się przez ciernie, każdy Grzesznik miał ciało nabite kolcami.''',
"1882": '''Grzesznik {0} wszedł w ciernie i utorował nam przejście.

Dzięki niemu pozostali Grzesznicy przeszli przez ciernie, ponosząc zaledwie drobne zadrapania.''',
"1883": '''Kto wysunie się naprzód?''',
"1884": '''Lasso celuje prosto w nas...

Lasso, napędzane ruchami łowcy, pędzi prosto na nas.''',
"1885": '''Kolczaste lasso trafiło Grzesznika {0} z całej siły.

Widok wijącego się w bólu Grzesznika zdaje się rozpędzać Łowcę Róż.''',
"1886": '''Łowca Róż mistrzowsko kręci Kolczastym Lasso nad własną głową.''',
"1887": '''Grzesznik {0}, z odruchem szybkim jak błyskawica, odbija kolczaste lasso w bok.

Odbite lasso pędzi w przeciwnym kierunku.

Łowca Róż na moment przystaje, zaskoczony obrotem spraw.''',
"1888": '''Miś z pluszu spogląda na nas smutnym spojrzeniem. Kilka ostrych gwoździ przebija jego ciało.''',
"1889": '''Co robimy?''',
"1890": '''Grzesznik {0} przytulił pluszowego misia.

Szczególnie tępy gwóźdź wbija się w skórę {0}...

... ale wesoło podskakujący miś zdaje się ukajać uczucia Grzesznika.''',
"1891": '''Grzesznik {0} przytulił pluszowego misia.

Mimo że jego gwoździe wbijają się w skórę {0}...

... wesoło podskakujący miś zdaje się ukajać uczucia Grzesznika.''',
"1892": '''Który Grzesznik pokręci tarczą?''',
"1893": '''Grzesznik {0} przez dłuższą chwilę pokręca tarczą, lecz nic się nie dzieje.

Decydujemy się zawrócić; zdaje się, że to dla nas ślepa uliczka.''',
"1894": '''Grzesznik {0} chwilę pokręca tarczą, po czym, w huku kamienia o kamień, urządzenie się uruchamia.

'Autoryzacja zakończona. Drukowanie karty wstępu...'

Karta wstępu wysuwa się z urządzenia.
Skoro ją mamy... da się stąd trafić gdzieś indziej. Chyba.''',
"1895": '''Kto zdoła zejść i wrócić cało?''',
"1896": '''Żeby być drugim, nie wolno nam zmarnować ani jednej monety.
Wygląda to niebezpiecznie, ale... trzeba zaryzykować.''',
"1897": '''Grzesznik {0} wyprzedza inne rody i zaczyna szybko schodzić w dół.

'O, zmagacze wystartowali!'
'Sprawdźmy, któremu z nich uda się zdobyć monety!'

Z ciemności dobiegają gwarne odgłosy.
Potem coś dużego się wali; słychać już tylko krzyki zawodników.

Czy... coś tam poszło nie tak?
Zaledwie poczynam się martwić, z dziury wychodzi samotny kandydat.
{0} nie wrócił...
Musimy znaleźć jego szczątki i przekręcić zegar...
... Pospiesznie schodzimy więc w dół, by odnaleźć ciało {0}.''',
"1898": '''Grzesznik {0} wyprzedza inne rody i zaczyna szybko schodzić w dół.

'O, zmagacze wystartowali!'
'Sprawdźmy, któremu z nich uda się zdobyć monety!'

Z ciemności dobiegają gwarne odgłosy.
Potem coś dużego się wali; słychać już tylko krzyki zawodników.

Czy... coś tam poszło nie tak?
Zaledwie poczynam się martwić, {0} wychodzi z dziury samotnie.
Pozostali kandydaci nie dali rady.
Bierzemy monety, które {0} zdołał podnieść w dziurze, i ruszamy dalej.''',
"1899": '''Któremu Grzesznikowi powierzyć wymierzenie kary?''',
"1900": '''Musimy zgromadzić tyle monet, ile się da, bez względu na cenę.
Przykro mi z powodu więźnia, ale...
... proszę Grzeszników, by i tak go ukarali.''',
"1901": '''Grzesznik {0} macha bronią, lecz wprost nie potrafi włożyć w nią siły.
{0} odkłada broń, nie chcąc dalej karać skazańca. W nagrodę dostajemy drobny garść monet.

Przyjęliśmy ją, ale...
{0} wcale nie wygląda na zadowolonego.

'Nawet gdy ów człowiek zawinił, to... tym nie jest sprawiedliwość.'
'... Też tak. Czuję się paskudnie.''',
"1902": '''Grzesznik {0} zamachuje się bronią z całej siły.
Niektórzy Grzesznicy zatykają uszy, by nie słyszeć jęków więźnia.

'Cudownie!'
'To dopiero nazywam karą! Proszę o dodatkową monetę!'

Podnosimy monetę, ale...
{0} wcale nie wygląda na zadowolonego.

'Nawet gdy ów człowiek zawinił, to... tym nie jest sprawiedliwość.'
'... Też tak. Czuję się paskudnie.''',
"1903": ''''Oho, ale tu się nie kończy!'
'Ten więzień popełnił baaardzo poważne zbrodnie! Zasłużył na więcej kary, na dużo więcej!'
'Gotowi?\'''',
"1904": '''Grzesznik {0} macha bronią, lecz wprost nie potrafi włożyć w nią siły.
{0} odkłada broń, nie chcąc dalej karać skazańca. W nagrodę dostajemy drobny garść monet.

Podnosimy monetę, ale...
{0} wcale nie wygląda na zadowolonego.

'Przestań... przestań, błagam. Nie chcę dłużej przebywać w tym pokoju ani chwili.'
'Ta żołdra, co patrzą na nas z góry... jakbym się z nimi zetknął na drodze, zmłócę ich na śmierć.'

Więzień osuwa się na ziemię. Już się nie rusza.
... Ruszajmy w inną izbę.''',
"1905": '''Grzesznik {0} zamachuje się bronią z całej siły.
Niektórzy Grzesznicy zatykają uszy, by nie słyszeć jęków więźnia.

'Cudownie!'
'To dopiero nazywam karą! Proszę o dodatkową monetę!'

Podnosimy monetę, ale...
{0} wcale nie wygląda na zadowolonego.

'Przestań... przestań, błagam. Nie chcę dłużej przebywać w tym pokoju ani chwili.'
'Ta żołdra, co patrzą na nas z góry... jakbym się z nimi zetknął na drodze, zmłócę ich na śmierć.'

Skazaniec osuwa się na ziemię. Już się nie rusza.
... Ruszajmy w inną izbę.''',
"1906": '''Kto zajrzy do naczynia?''',
"1907": '''Ostrożnie podchodzimy, by przyjrzeć się wnętrzu naczynia...
Przez otwór sączy się silna, złowroga energia.
Im bliżej podchodzimy, tym głośniejszy staje się dziwaczny trzask wpełzający z głębi naczynia.''',
"1908": '''{0} zagląda do naczynia.

'!?#*$!'
'…*!&@^?!'
'@%#&…'

{0} zaczyna paprocić niezrozumiałe dźwięki.
Chyba dobrze, że w naczyniu nie ma nikogo uwięzionego, ale...
... cokolwiek to jest, patrzenie na to zbyt długo jest wyraźnie niebezpieczne.

Z niemałym trudem zdołamy powstrzymać {0} przed wpełzaniem do naczynia.
W dłoni {0} jakimś cudem znalazł się stary, podarty zwój.
Może przyda się w nadchodzących bitwach, więc postanawiam go zabrać.''',
"1909": '''{0} zagląda do naczynia.

'…!'
'…….'
'…?'

{0} zaczyna paprocić niezrozumiałe dźwięki.
Chyba dobrze, że w naczyniu nie ma nikogo uwięzionego, ale...
... cokolwiek to jest, patrzenie na to zbyt długo jest wyraźnie niebezpieczne.

Z pewnym wysiłkiem zdołamy oderwać {0} od naczynia.
W dłoni {0} jakimś cudem znalazł się stary, podarty zwój.
Może przyda się w nadchodzących bitwach, więc postanawiam go zabrać.''',
"1910": '''Kto najlepiej znosi trwogę?''',
"1911": '''{0} i członkowie rodów innych kandydatów wpełzają do naczyń.
Urządzenie się uruchamia, a z niego do naczyń sypią się wszelakie pełzające robactwo.
{0} wywala się z naczynia, nie znosząc wrażenia pełzających owadów.

'Cieszę się, że nasza droga widownia dobrze się bawiła.'
'No cóż... szkoda, lecz monety trafią tylko do odważnych, którzy wytrwali w naczyniu!'

Monety spadają przy głośniku, lecz podnosi je inny kandydat.''',
"1912": '''{0} i członkowie rodów innych kandydatów wpełzają do naczyń.
Urządzenie się uruchamia, a z niego do naczyń sypią się wszelakie pełzające robactwo.
{0} mimo grozy zdołał wytrwać w środku...
... lecz pozostali wyskakują z naczyń z krzykiem.

'Cieszę się, że nasza droga widownia dobrze się bawiła.'
'No cóż... szkoda, lecz monety trafią tylko do odważnych, którzy wytrwali w naczyniu!'

Monety spadają przy głośniku.
Niebawem i {0} wydostaje się z naczynia z miną, której nie sposób opisać w kategoriach pozytywnych.''',
"1913": '''Który z nas jest najlepszym dyskutantem?''',
"1914": ''''Ach, obaj kandydaci życzą sobie 'zakładu'? No to <i>zakład</i>!'

'Bardzo dobrze! Połóżcie pięć monet przed sobą, a potem...'

'... wystawcie jednego z rodu, by wyłożył, czemu to jego 'kandydat' najbardziej zasługuje na godność Hierarchy Rodu!'

'Obalajcie argumenty przeciwnika, a umacniajcie własne — a nasza droga widownia rozstrzygnie, kto wygra.'

'No to działać! Wystawcie najbardziej elokwentnych i przekonujących przedstawicieli!\'''',
"1915": '''Przedstawiciel przeciwnego rodu miażdży argumenty {0} z łatwością...

Tryumfując, podchodzi zabrać monety, które rozłożyliśmy na ziemi, podczas gdy {0} wciąż stoi, przygnębiony.

... Co robimy?''',
"1916": '''{0} miażdży argumenty przeciwnika z łatwością.

Przedstawiciel przeciwnego kandydata osuwa się na kolana, wyraźnie skruszony porażką.

'Gratulacje dla zwycięzcy!'

{0} zbiera wszystkie monety z ziemi.''',
"1917": '''Który Grzesznik sam złapie się na przynętę?''',
"1918": '''Atakując tę wróżkę ponownie, zmusimy ją do pokazania swej prawdziwej postaci.

To nie pierwsze spotkanie z tą istotą. Nie będzie tak trudno, jak za pierwszym razem.

Grzesznicy zdają się zgadzać.

Wróżka siedziała niemal nieruchomo, jedynie od czasu do czasu drgały jej skrzydła. Jakby wiedziała, że nadejdziecie.''',
"1919": '''[{0}] rzucił się w stronę wróżki.

Lekko odbiwszy się w górę, Grzesznik wymachnął bronią ku wróżce.

Ale…

"Że co... ona unika...?!"

No jasne, że nie miało być tak łatwo. Zakładać, że przynęta stoi w miejscu, to myślenie zbyt wygodne.

Wróżka też lekko wzbiła się w powietrze i wpatruje się w Grzesznika, który śmiał ją zaatakować.

"W-wycofaj się! Znowu się rusza!"

[{0}] próbował uciec, lecz jej właściwe ciało już oplatało mu nogi.

I... co dalej?''',
"1920": '''Turkusowa wróżka znów pojawiła się na końcu gałęzi.
Teraz już wszyscy wiedzieli, że to nic innego jak przynęta.''',
"1921": '''[{0}] rzucił się w stronę wróżki.

Lekko odbiwszy się w górę, Grzesznik wymachnął bronią ku wróżce.

"!!!"

Wróżka jakby krzyczała, lecz z jej ust nie dobiegał żaden dźwięk.

Może wcale nie krzyczała. Może to tylko kołysały się gałęzie.

"Oczy się wyłaniają..."

"Uciekaj stamtąd! No, zaczyna się od nowa."

Z mroku jedno za drugim otwierają się liczne oczy, lśniące.

Drgają, jakby miały na nas wyskoczyć lada moment.

I... co dalej?''',
"1922": '''Który Grzesznik sięgnie po tamten cień?''',
"1923": '''W środku płonącego motyla zalega ciemny cień.

Jego kształt był niewyraźny i zmienny, a jednak... jakoś wiadomo, że ów cień jest samym rdzeniem motyla.

Gdyby dało się go oddzielić od płomieni, może żar by na chwilę osłabł.''',
"1924": '''[{0}] sięga ku płomieniom, znosząc piekący żar.

Lecz ból skóry, która od żaru pęcherzy i parzy, przerasta jego wytrzymałość. [{0}] cofnął rękę, zanim dosięgnął cienia.

Cena za zmarnowaną sposobność okazała się dotkliwa.

Motyl zaczął wibrować skrzydłami coraz szybciej i z niespodziewaną mocą; płomienie w odpowiedzi biły coraz wyżej.

Nie trzeba mówić, że wnet świat ognia spadł na Grzeszników.''',
"1925": '''W połyskujących językach szkarłatnego płomienia zalega ciemny cień.''',
"1926": '''[{0}] sięga ku płomieniom, znosząc piekący żar.

Koniuszki palców zaczynają się pęcherzyć, lecz może żar pasji [{0}] płonął goręcej od samych płomieni.

Zanim motyl zdążył cokolwiek zrobić, [{0}] wyrwał ciemną rzecz z ognia i cisnął ją od płomieni.

Ogień i żar na motylu i Grzesznikach natychmiast przygasły.

Jakby płomienie nigdy nie płonęły.''',
"1927": '''Turkusowa wróżka znów pojawiła się na końcu gałęzi.''',
"1928": '''Kto wyczuje, skąd następnym razem się wynurzy?''',
"1929": '''Sądząc po tym, jak potoczyła się ta walka, lada chwila wynurzy się z jednej ze szczelin wymiarów.

Gdybyśmy wyczuli, gdzie wyjdzie następny raz, może zdołalibyśmy zadać mu śmiertelny cios, zanim w pełni wydostanie się ze szczeliny.''',
"1930": '''Wnet istota zaczęła wynurzać się ze szczeliny wymiarów.

… Niestety, ze szczeliny naprzeciwko tej, którą wybrał [{0}].

[{0}] błyskawicznie się odwrócił, dobywając broń... lecz istota była szybsza.

Nie trzeba mówić, że potężny atak wnet dosięgnął Grzesznika.''',
"1931": '''Znów ukryła się w innym wymiarze?''',
"1932": '''Wnet istota zaczęła wynurzać się ze szczeliny wymiarów wybranej przez [{0}].

"!"

Choć wyczuła obecność Grzesznika, zanim się wynurzyła,

nie zdążyła zareagować, [{0}] już posłał w nią swą broń.

Istota pośpiesznie zamknęła szczelinę wymiarów, uciekając w swoje bezpieczne schronienie. Szczelina zdaje się przez to niestabilna.

Sposobność.''',
"1933": '''Czyją radę przekazać?''',
"1934": '''"... Co? Bzdura."

Xichun, najwyraźniej niezadowolona z rady {0}, skazuje Heishou na... areszt.

"Twoja wola jest moim rozkazem. Przyrzekam, że to się więcej nie powtórzy."

Heishou Gałęzi You z zadowoleniem sam wiąże sobie ręce.

... Xichun zdaje się niezadowolona z tego rozstrzygnięcia.''',
"1935": '''"Czyli mam odebrać Heishou jego pazury, bo sam nie umiał z nimi gospodarować, co?"

Zgodnie z radą {0} Xichun zabiera Heishou sztylet.

"Twoja wola jest moim rozkazem, panie..."

Heishou Gałęzi You oddaje sztylet, jakby rozstawał się z ważną częścią samego siebie.

"Oddam ci go, gdy porządnie zastanowisz się nad tym, co złego uczyniłeś."

Xichun wygląda na zadowoloną.''',
"1936": '''Ukarz Heishou Gałęzi You.''',
"1937": '''Kto zabierze głos?''',
"1938": '''"Coż takiego...? Tę brudną chustę...? No, w sumie mogę dać, skoro chcesz, ale..."

Xichun bez oporów oddaje {0} owe płótno.

"A...?"

Lecz dziwnym trafem płótno rozpuszcza się w nicość w chwili, gdy {0} je chwyta.

O co chodziło?''',
"1939": '''"Coż takiego...? Tę brudną chustę...? No, w sumie mogę dać, skoro chcesz, ale..."

Xichun bez oporów oddaje {0} owe płótno.

"No, jeśli potrzeba ci czegoś innego niż ta posępna czerwona chusta, to śmiało mów."

... Niektórzy Grzesznicy natychmiast ożywili się, jakby zamierzali zasypać ją lawiną próśb, więc musiałem ich ostudzić. ... Ledwo mi się to udało.

Czerwone płótno było już związane wokół nadgarstka {0}.''',
"1940": '''Podejrzana Czerwona Chusta''',
}

# ---- build ----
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

# sanity
for k, v in parts.items():
    assert "\\u0 economic" == "\\u0 economic"  # noop
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_19.json OK: {len(parts)} wpisów (expected {len(expected)})")
