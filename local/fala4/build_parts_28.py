# -*- coding: utf-8 -*-
# fala4 parts_28: AbEvents seq 2716-2816 (bez 2770/2775/2780/2795/2811). Mirror4: Blade Lineage (Czarna Księga, Zardzewiały Jelec, Połamane/Złamane Ostrze, Czerwona Kita, Wytarty Kapelusz, Stara Szata Dopo), fabryka czasu (80h dni), młodzieniec i Pobieracz czasu, Yurodivy. Mirror6: Bloodfiends i strzykawka, Karniwal La Manchaland (karuzela), Anomalia z oddechem, róża z cierniem. Mirror7: Kim w bambusowym kapeluszu — przeszłość 1-3. Mirror8: dom towarowy — Le Noir/Le Rouge, gałki oczne, Sous Chef, Jednonoga/Czteronóg, Paleta i Kit, Igiełki, Krawcowa. Refraction2: Wędrowny Lis, Stonoga Szoku.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_28.txt"
OUT = ROOT / "fala4" / "parts_28.json"

RAW = {
"2716": "Kto wyjdzie naprzód i przemówi?",
"2717": '''"... Ale psota z was, drodzy~"

Może {0} zabrzmiał niezgrabnie, gdy wykręcił się, że pochodzi z Blade Lineage. Łuk brewy cywila drgnął przez ułamek sekundy, po czym wybuchnął śmiechem.

"Czemu mieliby kręcić się tu, na tej ulicy?"

"Dokładnie, dokładnie. Poza tym po co mieliby pomagać nam, którzy przymykaliśmy na nich oko, gdy—"

"No już! Ciii, pilnuj języka!"

"Ach!"

Po tej wymianie, której kontekstu nikt z nas nie pojął, nagle otrząsnęli się, jakby spostrzegli, że wciąż stoimy tuż obok.

"N-no... Mimo wszystko dziękujemy za pomoc!"

"Ale nawet w żartach takich rzeczy nie mówcie! Nigdy nie wiadomo, co może się stać..."

Po tych słowach mieszkańcy pośpiesznie oddalili się.

Nic z tego nie wyszło, poza gorszym nastrojem, co nie...''',
"2718": '''"Z-zasta— to znaczy—"

Mieszkańcy w oka mgnieniu uklękli przed nami i kładli czoła ze stosowną czcią. Głosy drżą im, gdy błagają.

"Przepraszamy, bardzo przepraszamy!"

"Zlitujcie się... Nie zabijajcie nas...!"

{0} w zamieszaniu próbuje przekonać ich, że nie mamy powodu ani zamiaru ich skrzywdzić; lecz nie chcą słuchać.

"Z-zabierzcie to, przynajmniej..."

Podnieśli dłonie z najgłębszą uszanowaniem. W dłoniach trzymali coś, co wyglądało jak księga.

Przyjrziawszy się jej bliżej, pojęliśmy, że wręczyli nam zapełnioną księgę rachunkową w czarnych okładkach.

"Przebaczcie nam! To wszystko, co mamy przy sobie..."

Choć próbowaliśmy postawić ich na nogi, strach zapuścił już korzenie w ziemi. Nie śmią nawet podnieść głów.

...Nie pozostawało nam nic innego, niż zostawić ich, jak byli.''',
"2719": "Czarna Księga Wybór - Powiedz, że jesteście z Blade Lineage.",
"2720": "Kto podzieli się swoim zdaniem?",
"2721": '''"Słusznie, słusznie!"

Ten najgłośniejszy rechocze, unosząc kielich pełen alkoholu.

"Ale..."

Nagle przestaje się śmiać. Potem, z przerażającą miną, mierzy wzrokiem {0}.

"Jakże to, samemu będąc wyznawcą sztuki wojennej, możesz oszukiwać samego siebie i odmawiać wyznania swoich prawdziwych przekonań? Czy cię nie hańbi?"

"Daj spokój, stary! Znów chcesz przestraszyć przechodniów?"

Dwaj kompanowie do picia wleką {0} do swojej stolika z rozbawioną miną.

"Pewnie urok potężnego, pojedynczego ciosu Kłucia był zbyt kuszący, by go odrzucić! Rozumiem, rozumiem!"

"To czucie, gdy tępy przedmiot rozbija czaszkę... nie sposób się nim nasycić, co?"

Dwaj dopingują {0} i nalewają mu pełne kielichy.''',
"2722": '''"Słusznie, słusznie!"

Ten najgłośniejszy rechocze, unosząc kielich pełen alkoholu.

"Nie twierdzę, że inne metody są gorsze! Twierdzę jedynie, że miecz, broń z ostrzem, stworzony jest po to, by ciąć!"

Pozostali dwaj skinęli głowami w niechętnej zgodzie.

"N-no, jeśli mówimy wyłącznie o ostrzu i samym ostrzu, to raczej..."

"Chyba że odcięcie głowy niewiele różni się od rozbicia czaszki."

"Ha! Uratowałeś mi dzień, przyjacielu. Trzymaj, to dla ciebie!"

Ten, kto głosił wyższość Cięcia, poklepuje cię po plecach i wsuwa ci coś w dłonie.''',
"2723": "Zardzewiały Jelec - Posługiwać się mieczem to Ciąć nim",
"2724": "Kto dobywa miecza?",
"2725": '''{0} dobył miecza.

"...!"

Po chwili łapania oddechu {0} wycią—

—Nieważne. Nie zdołał dobyć ostrza, a zamiast tego upuścił je na podłogę.

...Chyba trzymali miecz odwrotnie, rozcinając przy tym własną dłoń.

Rzecz zniknęła, podczas gdy zajęci byliśmy tamowaniem krwi z dłoni {0}.''',
"2726": '''{0} dobył miecza.

"...!"

Po chwili łapania oddechu {0} wyciągnął ostrze i w oka mgnieniu pociął rzecz przed nami.

Ta rzecz chichotała, znikając, jakby ta sytuacja jakoś ją rozbawiała...

A po niej zostały jedynie odłamki ostrza.''',
"2727": "Połamane Ostrze Wybór - Wyciągnięcie miecza",
"2728": '''{0} dobył miecza.

"......."

{0} ostrożnie i z gracją wycią—

—Nieważne. Nie zdołał dobyć ostrza, a zamiast tego upuścił je na podłogę.

...Chyba trzymali miecz odwrotnie, rozcinając przy tym własną dłoń.

Rzecz zniknęła, podczas gdy zajęci byliśmy tamowaniem krwi z dłoni {0}.''',
"2729": '''{0} dobył miecza.

"......."

{0} z gracją dobył miecza, cisnął pochwą gdzie indziej, po czym delikatnie opuścił ostrze w dół, czubkiem ku ziemi.

Ta rzecz chichotała, znikając, jakby ta sytuacja jakoś ją rozbawiała...

A po niej zostało jedynie złamane ostrze.''',
"2730": "Złamane Ostrze Wybór - Opuszczenie miecza w dół",
"2731": "Kto im odpowie?",
"2732": '''"Prawdziwe słowa."

Obaj kiwają głowami.

"Lecz nie przypuszczam, byś był mądry i zdatny na tyle, by wypowiadać taką mądrość z serca."

Obaj z niezręcznym uśmiechem odwrócili się i odeszli w swą stronę.

Pozostawiony sam, {0} opuścił lekko głowę ze zgaszoną miną.''',
"2733": '''"Ha!"

Mężczyzna z mieczem przy boku chichocze.

"Odpowiadasz mądrością na głupie pytanie. Takie rozważania mają niewielkie znaczenie w Mieście, to prawda."

Śmieje się nieco głośniej, tym razem z zapałem, po czym odrywa z broni czerwoną kitę i wręcza ją.

"Podobała mi się twoja odpowiedź. Gdybyś miał się nieprzyjemnie zderzyć z ludźmi Blade Lineage, pokaż im tę kitę."

"Przyda ci się, ręczę."

Po tych słowach pomachali dłońmi i oddalili się w inną stronę.''',
"2734": "Czerwona Kita Wybór - Drobna zdobycz",
"2735": "Kto przemówi?",
"2736": '''Niebieskie litery powoli znikają, a na ich miejscu pojawia się nowe słowo.

'Gniew.'

Słowo wisi chwilę, po czym bucha ogniem i gaśnie.

...Może nie spodobała się nasza odpowiedź?''',
"2737": '''Niebieskie litery powoli znikają, a na ich miejscu pojawia się nowe słowo.

'Radość.'

Słowo wisi chwilę, po czym przybiera jakąś postać i spada na podłogę.

Zamieniło się w stary i wyświechtany bambusowy kapelusz.''',
"2738": "Wytarty Kapelusz Wybór - Ważne jest coś innego",
"2739": '''Niebieskie litery powoli znikają, a na ich miejscu pojawia się nowe słowo.

'Smutek.'

Słowo wisi chwilę, po czym bucha ogniem i gaśnie.

...Może nie spodobała się nasza odpowiedź?''',
"2740": '''Niebieskie litery powoli znikają, a na ich miejscu pojawia się nowe słowo.

'Rozkosz.'

Słowo wisi chwilę, po czym przybiera jakąś postać i spada na podłogę.

Zamieniło się w starą, wyświechtaną szatę dopo.''',
"2741": "Stara Szata Dopo - Słuszne jest słuszne",
"2742": "Kto pomoże?",
"2743": '''{0} ze zdziwieniem zauważył, że nikt, łącznie z samym pracownikiem, nie spostrzegł, iż ten przespał dwie pełne godziny.

"Ck, ck. To rzuca cień na wizerunek naszej fabryki."

"Zwalniam cię. Wynoś się."

Coś było nie tak, lecz było już za późno.

Pracownik bardzo powoli osunął się na kolana, łzy napierały mu do oczu, lecz właściciel fabryki nawet nie mrugnął, zanim odwrócił się i opuścił pomieszczenie.

Pozostaliśmy sami z powolnym, rozdzierającym zawodzeniem pracownika.''',
"2744": '''Rozejrzawszy się i pomyślawszy chwilę, {0} spostrzegł, że maszyna w fabryce pracuje na wysokich obrotach.

{0} mówi, że dwie godziny snu mogły rzucać nadmierny ciężar na pozostałych pracowników...

i nawet negatywnie odbić się na liniach produkcyjnych fabryki.

"Masz wprawne oko do problemów."

"Słyszeliście? Koniec z wymówkami — wracajcie do pracy."

Właściciel fabryki mierzy wzrokiem pracownika, który powoli schodzi ze schodów, po czym wręcza nam coś.

"Chciałem dać to mojemu pracownikowi w nagrodę za dobre wyniki, ale chyba nie dam. Proszę, weźcie."''',
"2745": "Rozejrzyj się ogólnie po całej fabryce.",
"2746": '''{0} podkreślił, że pracownik żyje krótszymi dniami niż właściciel.

"I czemu miałbym to brać na siebie?"

"Dziewięć minut, dwie godziny — nie ma różnicy. Nadal postanowiłeś spać w środku dnia pracy. Zwalniam cię."

Coś było nie tak — lecz było już za późno.

Pracownik bardzo powoli osunął się na kolana, łzy napierały mu do oczu, lecz właściciel fabryki nawet nie mrugnął, zanim odwrócił się i opuścił pomieszczenie.

Pozostaliśmy sami z powolnym, rozdzierającym zawodzeniem pracownika.''',
"2747": '''{0} przechadzał chwilę między nimi dwojgiem, po czym pojął, że długość ich dni jest zupełnie różna.

W oczach właściciela fabryki, który żyje ośmdziesięciogodzinnymi dniami, mogło wyglądać tak, jakby pracownik przespał dwie pełne godziny.

Lecz dla pracownika, który żyje tylko sześciogodzinnymi dniami, musiała to być zaledwie dziewięciominutowa drzemka. {0} przekazuje tę informację.

"Hm. Ile godzin dziennie pracujesz?"

"P...i...ę...ć... g...o...d...z...i...n..."

"Hm, tak. Brzmi wiarygodnie. Tym razem przejdzie mi to płazem, lecz uważaj, by nie popełnić tego błędu ponownie."

Po tych słowach właściciel mija pracownika.

Pracownik bardzo powoli skłonił się przed nami z wdzięczności, po czym zostawił coś w naszych dłoniach.''',
"2748": "Przyjrzyj się bliżej właścicielowi fabryki i pracownikowi.",
"2749": '''{0} twierdzi, że w ich rachubie jest coś nie tak.

Pozostali Grzesznicy dodają, że powinniśmy chyba zweryfikować tę kwotę. Ktoś zauważa, że akurat w pobliżu znajduje się biuro poboru.

Szeptana gromada rośnie wokół zamieszania.

"Wygląda na to, że nie nosisz przy sobie zegarka."

"Co więcej, zakładasz spokój naszych poczciwych obywateli. Będę musiał pobrać od ciebie podatek."''',
"2750": '''{0} twierdzi, że w ich rachubie jest coś nie tak.

Pozostali Grzesznicy dodają, że powinniśmy chyba zweryfikować tę kwotę. Ktoś zauważa, że akurat w pobliżu znajduje się biuro poboru.

Szeptana gromada rośnie wokół zamieszania, a Pobieracz czasu w końcu ustępuje.

"Wygląda na to, że nie nosisz przy sobie zegarka."

"Na twoim miejscu nie szukałbym kłopotów."

Wyraźnie zirytowany przeszkodą Pobieracz czasu pomrukuje coś pod nosem i odchodzi; lecz najpierw przykleja coś do ubrania Grzesznika.''',
"2751": "Kto wyruszy?",
"2752": '''Nie zdołałeś dogonić młodzieńca.

No cóż.''',
"2753": '''Ledwo dogoniwszy młodzieńca, {0} pyta, co go tak spieszy.

Młodzieniec wciąż zerka na zegarek, wyraźnie niecierpliwiąc się nawet dokończeniem pytania {0}. Co rusz przechadza się z miejsca na miejsce.

"Musisz pracować szybko, żeby zdobyć więcej czasu!"

"Ten właściciel fabryki? Pewno ma o dziesięć godzin życia więcej niż ja!"

{0} nachyla się i pyta młodzieńca: "na co zamierzasz zużyć cały ten czas?"

"Im więcej czasu, tym więcej godzin mogę pracować! A, spóźniam się! Biegnę, pa!"

Młodzieniec pośpiesznie wpada do budynku.

Nigdy się nie dowiedzieliśmy, na co naprawdę chciał wydać cały ten czas.

Wygląda na to, że w pośpiechu coś upuścił...

Lecz jest już za daleko, by mu to oddać.''',
"2754": '''Pytasz starca: "Jak możesz się tak uśmiechać, skoro jasne jest, że masz tak mało czasu?"

Starzec łagodnie się uśmiecha, po czym zaczyna coś pisać na kartce.

Nie mamy czasu na te bzdury.

Spieszysz swoją drogą, zostawiając starca za sobą.''',
"2755": '''Pytasz starca: "Jak możesz się tak uśmiechać, skoro jasne jest, że masz tak mało czasu?"

Starzec łagodnie się uśmiecha, po czym zaczyna coś pisać na kartce.

'Życie to nie kwestia tego, ile mamy czasu.'

'Prawdziwie istotne jest to, jak zużywamy dany nam czas.'

'Jakże mogłbym przybrać inną minę niż uśmiech, skoro w tej chwili przydana mi jest chwila wytchnienia w tak spieszącym się świecie?'

Starzec powoli zawraca i odchodzi.

Wygląda na to, że coś zostawił.

Podnosisz wzrok, by mu to oddać... lecz starca już nie ma.''',
"2756": "Kto to zaniesie?",
"2757": '''To było bardzo niezręczne hasło. Wszyscy nagle mierzą cię podejrzliwym wzrokiem.

Zbędnymi wymówkami o pilnych zajęciach błyskawicznie wymykasz się z kryjówki.''',
"2758": '''Jednoczcie się!

Yurodivy wyciąga kilka butelek alkoholu ukradzionych bogaczom i napełnia nimi stos ułożonych kielichów, wciąż wykrzykując hasło.''',
"2759": '''Zrobiliście wszystko, co mogliście, lecz nic z tego nie dało znaczącego skutku.

Nie mogą się ruszać, a nie da się ich fizycznie dotknąć.''',
"2760": '''Zrobiliście wszystko, co mogliście, lecz nic z tego nie dało znaczącego skutku.

Nie mogą się ruszać, a nie da się ich fizycznie dotknąć.

Natomiast spod stopy ofiary wyjmujesz podejrzanie wyglądający paragon.

To może być poszlaka.''',
"2761": "Kto zdoła uśmierzyć to zamieszanie?",
"2762": '''Z łatwością możemy zostać wciągnięci w tego rodzaju bijatykę, zanim się spostrzegliśmy.

Odejście to opcja, lecz... pośpieszna ucieczka ryzykuje przyciągnięcie uwagi pozostałych Bloodfiends, którzy nie zdążyli dotknąć strzykawki.

Wchodzić w wielką bitwę jest zwykle nierozsądne... może jest Grzesznik, który jakoś wyciągnie nas z tej sytuacji?''',
"2763": '''Nie możemy im dać naszej krwi... ani nie widzimy powodu, by to robić.
Hmm, może możemy—

"Co ty jesteś?! Zejdź z drogi!"

Gdy staliśmy, wpatrując się i roztaczając rozważania, Bloodfiends, którzy pchnęli prosto na {0}, pchają {0} na ziemię.

...Musimy stąd zniknąć, nim sprawy wymkną się spod kontroli. Jeszcze bardziej, niż wymknęły się już.''',
"2764": '''{0} wysuwa się naprzód i podchodzi do jednego z Bloodfiends na obrzeżach wielkiej gromady, dotykając jego ramienia.

"...!"

Bloodfiends natychmiast zawracają i pędzą na {0}, lecz gdy {0} krzyka coś donośnie, wszyscy zastygają w miejscu.

"Uaa, uaaaaagh!!!"

Padło jeszcze kilka słów, lecz nie zdołaliśmy złapać żadnego — utonęły w morzu krzyków.

Niedługo potem przerażeni Bloodfiends pędem uciekli z miejsca zdarzenia. Została jedynie stwardniała, przypominająca kroplę krwi rzecz. Być może płyn ze strzykawki zastygł.''',
"2765": "Karniwal La Manchaland",
"2766": "Kto zademonstruje swą odwagę?",
"2767": '''Przyglądając się bliżej, karuzela zdaje się kręcić znacznie szybciej, niż te rzeczy zwykle się kręcą.

"...Coś zdaje się być w środku."

Kieruję wzrok tam, gdzie wskazuje palec Grzesznika, i dostrzegam dziwne światło sączące się z wnętrza.''',
"2768": '''"A-czy wszystko w porządku?!"

...Karuzela kręciła się zbyt szybko.

{0}, oceńawszy chwilę szaleńczo wirującej karuzeli, rzuca się na nią... lecz zostaje niezwłocznie strącony na ziemię, trafiony plastycznym koniem.

Biegnę pędem, by zobaczyć, jak czuje się {0}. Gdy podnoszę wzrok, karuzela już zniknęła, jak iluzoryczny sen.''',
"2769": '''Jakimś cudem {0} zdołał czepić się konia na karuzeli. Skądś rozbrzmiewa wesoły, podniecony głos — może z ukrytego głośnika.

"Zgratulacje! Odbierz nagrodę godną tak wspaniałego i udanego pokazu odwagi!"

Po tym karuzela zwalnia, aż w końcu zatrzymuje się całkowicie.

{0} z truchtem schodzi z karuzeli i pokazuje nam, co było wewnątrz karuzeli.''',
"2771": "Kto zatrzyma zarys?",
"2772": '''Podeszliśmy do Anomalii. Jej zdesperowane próby oddechu tonęły pod donośnym, wydechowo-wdechowym hałasem nieznanego gazu.

Gdy Grzesznicy wciągnęli gaz, zaczęli mrużyć między sobą, że jakoś oczyszcza im głowy.

"Fajnie, posiedźmy tu chwilę i zbierzmy korzyści z tej Anomalii, zanim—"

Z Anomalii wyskoczył czarny zarys, kształtem człowieczy.
Jakby komunikował: "nie odbierajcie mi oddechu".''',
"2773": '''{0} szybko wysunął się naprzód, lecz nie zdołał trafić niemal bezpostaciowego zarysu. {0} poniósł przy tym liczne rany.

Czarna rzecz została wsysana z powrotem w łono Anomalii. Postanowiliśmy oddalić się stąd jak najszybciej, nim zaatakują ponownie.

...Lecz nadal zdaje się nam, że oddech tej Anomalii wciąż jest przy nas.''',
"2774": '''{0} błyskawicznie strąca zarys, nim zdążył nam realnie zaszkodzić, lecz ten pożyteczny gaz już nie był dalej wytwarzany.

Czarna rzecz została wsysana z powrotem w łono Anomalii. Postanowiliśmy oddalić się stąd jak najszybciej, nim zaatakują ponownie.

...Lecz nadal zdaje się nam, że oddech tej Anomalii wciąż jest przy nas.''',
"2776": "Kto złamie jej cierń?",
"2777": "Z bliska ciernie wydają się jeszcze brzydsze i ostrzejsze.",
"2778": '''{0} podkradł się do róży i jednym machnięciem broni...

...uderzył w cierń i nie zdołał go odciąć. Był twardszy, niż którykolwiek z nas przypuszczał.

Róża, spostrzegwszy zamieszanie, natychmiast opasała Grzesznika ciernistą łodygą.

...Co dalej poczyniono Grzesznikowi, nie zamierzam opowiadać.''',
"2779": '''{0} podkradł się do róży i jednym machnięciem broni...

...czysto odciął cierń od łodygi. Z pozostawionego otworu chlusta jaskrawoczerwona krew.

Wbrew naszym obawom zdaje się mało zajekerowany faktem, że właśnie odcięliśmy mu jeden z cierni.

Ulżeni zabieramy złowieszczą cierń i opuszczamy miejsce zdarzenia.''',
"2781": '''"Czemu? Więc nie wiecie?"

Młodzieniec odszedł, cmoknąwszy językiem z rozczarowania.

"...Hmmh."

Ledwie młodzieniec znikł nam z oczu, Kim w bambusowym kapeluszu, który wykradł się na tyły gromady, nagle wypuścił głęboki wzdych.

"Czy masz coś do powiedzenia, Mentorze?"
"Ech, to... ja. To ja jestem tym młodzieńcem."

...Nagle wyznanie na chwilę zamotało Grzeszników.

"Wówczas byłem zarozumiałym głupcem, który z duma węszył we własne bzdury, nie wiedząc, jak śmiesznie wygląda."
"Egzamin polegał na napisaniu wypracowania o pewnym kimś, który zdradził S Corp. Pełen — jak zawsze — głupiej pewności siebie, spisałem im długi papier upokarzający zdrajcę, by taka hańba nigdy więcej nie splamiła naszej historii..."
"...i dopiero po powrocie do domu pojąłem, kim on był. Któżby się spodziewał, że 'zdrajca', którego tak zajadle obszarpnąłem na egzaminie, to własny przodek?"

"T-to dlatego nie poszedłeś do urzędu, mimo zdanego egzaminu...?"

"Jakże bym się ośmielił, Aeng-du. Czemu myślisz, że żaden przewodnik nie zgłosił się, by prowadzić mojego głupiego przeszłego ja?"
"Bo każdy w S Corp. oprócz mnie wiedział już, co uczyniłem, kim jestem — łajdakiem, który sprzedał imię własnego przodka, by zdać egzamin."

Kim mruknął spokojnie, jakby dzielił się lekko zabawnym żartem, po czym odszedł przed nas...

"Lecz nie musieli mnie zawstydzać do złamania pędzla, bo sam uczyniłem to już wcześniej."

...gwałtownie chowając drżącą dłoń pod drugą.''',
"2782": '''{0} otworzył usta, by zacząć, zamarł, po czym odwrócił się ku Kimowi w bambusowym kapeluszu i Aeng-du.

"Ja... ja nie znam zbytnio okolicy. Może Mentor będzie wiedział lepiej...?"

"...No dalej."
Kim wydał słyszalnie skwaszony wzdych, po czym podszedł do młodzieńca, by wskazać mu drogę.

"...I zdejmij ten królewski wieniec świętowania. Nie chcesz, by ludzie wiedzieli, że zdałeś egzamin."
"Hm? A czemuż to...?"
"Jest na to dobry powód. Zrób, jak mówię, a któregoś dnia podziękujesz mi."

Młodzieniec spojrzał na niego zdziwiony, po czym najwyraźniej uznał, że należna wdzięczność za pomoc Kima jest ważniejsza. Wręczył nam coś, co wyglądało jak małe naczynie ceramiczne.

"Ach, czyż to kroplownica do kaligrafii pędzlem?"
"Choć może wam się nie przydać praktycznie, bo widzę, że mało kto z was obcował ze sztuką rozcierania tuszu na kamieniu, ofiaruję ten dar w nadziei, że ta kroplownica zrodzi mały nurt w rzekach waszego życia."
"...Ha!"

...Choć moment mógłby być wzruszający, gdyby nie przesadzone <i>prych</i> Kima, młodzieniec spiesznie ruszył swoją drogą, nie zważając na nagłą nieuprzejmość.

Aeng-du później pytała Kima, co pchnęło go do tego nagłego wybuchu, lecz on nie udzielił jej odpowiedzi, wybierając milczenie za ściśniętymi ustami.''',
"2783": "Przeszłość Kima w bambusowym kapeluszu 1",
"2784": '''Właśnie gdy {0} miał zacząć odpowiedź...

"Nie pamiętam, bym o coś ciebie pytał."

Głos młodzieńca — Kima w bambusowym kapeluszu z przeszłości — zyskał teraz lodowaty brzeg, być może z irytacji milczeniem Kima.

"...Dobrze. Skoro wolisz milczeć, to jedź dalej."

Młodzieniec odrzucił dłonią w gestie poganiający, po czym osunął się z powrotem na ziemię. Nie widząc powodu, by zwlekać, ruszyliśmy dalej bez słowa.''',
"2785": '''{0} powiedział Kimowi z przeszłości, że nawet gdyby nie skorzystał z okazji teraz, sposobność i tak powinna znów się zjawić.

"A ty co myślisz, co powinienem uczynić?"
"To przecież ciebie chciałem wysłuchać."

Lecz odpowiedź {0} musiała nie zadowolić młodzieńca — to znaczy, Kima z przeszłości — bo skierował pytanie ponownie ku Kimowi z teraźniejszości, który nie krył skwaszenia.

"Więc jeśli odpowiem sam na własne pytanie z przeszłości, czy liczy się to jako moja 'druga sposobność'?"
"Cm, to i tak więcej, niż mnie dane."

...Odpowiedzi Kima to nic innego jak sucha sarkastyczna riposta.

Lecz młodzieniec parsknął lekkim chichotem, jakby uznał tę nieodpowiedź za zadowalającą, po czym osunął się z powrotem na ziemię.

"Cóż, pytałem o radę, lecz chyba wybór ostatecznie spada na mnie."
"Trzymaj. Wiem, że za cudzy czas się płaci, odpowiedź albo nie."

Pogrzebał chwilę w kieszeniach i wręczył nam spory kluch tteoku owinięty wielkim liściem.

"To pakunek pysznego tteoku za twój trud. Weźcie w drogę."''',
"2786": "Przeszłość Kima w bambusowym kapeluszu 2",
"2787": '''"...? Nie sądzę, bym was rozpoznawał. Kim wy w ogóle jesteście?"

Nim {0} zdążył wejść w szczegóły, uwięziony nagle zabrał głos.

Choć mógł pragnąć milczeć, zdaje się, że historia, którą znać miał jedynie on, opowiedziana z ust obcych, poruszyła jego wargi.

"Nie znacie ich?"
"Wtedy mogę... uznać ich za nic innego jak szpiegi, które przemknęły do więzienia Sądu Królewskiego?"

Daliśmy nogi, gdy kobieta, nie dawszy nam nawet sekundy na tłumaczenie się, ruszyła na nas z dobyta bronią.''',
"2788": '''"...Odwiedzić <i>tego palanta</i>?"

Na to {0} i Kim wysunęli się naprzód, by wyjaśnić, co doprowadziło do incydentu w rezydencji Prawego Radcy Stanu.
...Z... wyjątkowo sieczącym akcentem, gdy opisywali własne poczynania Kima, to znaczy.

"Więc <i>to</i> się wydarzyło...?!"
"E— Ech, chwileczkę. Skąd ten człowiek wie, co się stało—"
"Nie ma czasu na pustą paplaninę. Musisz opuścić S Corp. natychmiast, i..."

Nim historia Kima dobiegła końca, pytania więźnia w końcu przetoczyły się ponad granicę i groziły wylaniem; jednak kobieta, która właśnie poznała prawdę o zajściu, nie chciała w ogóle dyskutować i skupiała się wyłącznie na zdjęciu dyb zaciśniętych wokół gardła więźnia.

"Nie możesz tu zostać; wciąż wiele jest do zrobienia."
"Ach, co do moich spiskowców — chyba najlepiej, by i wy zniknęli z pola widzenia, biorąc pod uwagę waszą chwiejną pozycję w S Corp."
"Boczne wejście, którym weszłam, powinno być wciąż otwarte i niestrzeżone. Wynoście się, szybko!"

Pracowała dłońmi dalej, zręcznie rozpinając dyby, nawet gdy wyznaczała nam drogę tak szczegółowo i barwnie, że moglibyśmy odnaleźć wyjście z więzienia bez mapy.

"......."
W międzyczasie Kim w bambusowym kapeluszu pomańczył w kąt pomieszczenia i podniósł kawał połamanego drewna, wsuwając go do kieszeni.''',
"2789": "Przeszłość Kima w bambusowym kapeluszu 3",
"2790": '''"Powinieneś dorabiać na pół etatu i zarabiać gałki oczne, a nie stać i żebrzeć."

Macki na twarzy sprzedawcy zerwały się do góry i zaczęły miotać.

"Zajęty jestem aż po brzegi, a tu jeszcze ci żebracy mnie doprowadzają! Możecie się wyno—"

"...Hm, faktycznie... Materiału na nowy sezon i tak brakuje..."

"Wy nadajecie się idealnie."''',
"2791": '''"Serio zamierzacie nosić te ubrania z ubiegłego sezonu?"

Sprzedawca mierzy nas wzrokiem od góry do dołu.

"Bierzcie. Sądząc po tym, co nosicie, owinielibyście się w brudny papier pakowy, byle móc nazwać to ubraniem."

Zebrałem ubrania, które sprzedawca Le Rouge rzucił bezceremonialnie.''',
"2792": "Le Rouge Sala Odzieży Codziennej, 1. piętro",
"2793": '''"Ehehe~ No jasne! Pij, słyszysz?"

{0}, z mocno zaciśniętymi oczami, wziął łyk sody...

"...!"

{0} nie zdołał przełknąć sody i wypluł ją z powrotem.

Gdy tylko trafiła na podłogę, okoliczni klienci Strefy Gastronomicznej rzucili się i zaczęli zlizywać rozlaną plamę.

"Cóż za marnotrawstwo, słyszysz?! Mógłbym sprzedać każdemu z nich kubek i mieć 30 gałek ocznych, słyszysz?"

"Wynoście się ze Strefy Gastronomicznej natychmiast, słyszysz? Zniknijcie, słyszysz?!"

Przebiliśmy się przez rosnący tłum i pośpiesznie stąd umkneliśmy.''',
"2794": '''"Ehehe~ No jasne! Pij, słyszysz?"

{0}, z mocno zaciśniętymi oczami, wziął łyk sody...

"...Hę. To jest zaskakująco..."

Zaskakująco dobre, jak się zdaje.

Zaproponowaliśmy kilka monet jako zapłatę, lecz Sous Chef tylko mierzyła nas zmieszana.

"Co... to niby jest, słyszysz? Pytam, czy wypiłeś moją sodę nie mając nawet gałek ocznych, żeby za nią zapłacić, słyszysz?!"

"To musisz się przynajmniej w czymś <i>przyczynić</i>, słyszysz?"

"*puff* *puff* ...O! Ta robaczkowa robacza łapka! Daj jej się polizać, słyszysz?"

Nie pozostawało nam nic innego, niż pozwolić Sous Chef polizać ramię Gregora. Zdawało się to poprawić jej humor, bo dostaliśmy jeszcze jeden kubek.''',
"2796": '''"Hm... żadnych gałek ocznych?"

"Takich monet nie przyjmujemy w naszym domu mody..."

Sprzedawca Noir mierzy nas niezadowoloną miną. {0} wysuwa się naprzód i zaczyna namiętną pochwałę estetyki Le Noir.

Chwali praktyczność Noirów, dewocję wobec zachowania Złotej Żywicy oraz elegancję, którą Noiry strzegą, nie poświęcając tamtych zasad. Lecz akurat gdy próbowali spiąć to wszystko z monetami, które przynieśliśmy...

"Cz-zaczekaj. Doskonale rozumiemy, że doceniasz filozofię i estetykę Le Noir."

"Lecz, niestety..."

"To jedna sprawa. Zapłata to druga."

"Musimy pobrać to, co należy. Inaczej wartość samej szaty by się zmarniała."

Sprzedawcy Noir uprzejmie odmawiają oferty i odprowadzają nas z powrotem do wejścia.''',
"2797": '''"Hm... żadnych gałek ocznych?"

"Takich monet nie przyjmujemy w naszym domu mody..."

Sprzedawca Noir mierzy nas niezadowoloną miną. {0} wysuwa się naprzód i zaczyna namiętną pochwałę estetyki Le Noir.

Chwalił praktyczność Noirów, dewocję wobec zachowania Złotej Żywicy oraz elegancję, którą Noiry strzegą, nie poświęcając tamtych zasad — po czym jakoś przemycił spięcie tego wszystkiego z monetami, które przynieśliśmy, w tym wąskim przecięciu, jakie istniało.

...To była, szczerze mówiąc, niezwykła mowa.

"...Pomyśleć, że klient spoza Le Noir może tak dobrze rozumieć naszą filozofię i estetykę..."

"Ile sezonów minęło od takiego klienta...? Właściwie to chyba pierwszy odkąd otwarto Maison."

"Dobrze. To nie gałki oczne... ale przyjmiemy te monety."

Kupiliśmy ubranie w Maison du Noir.''',
"2798": "Le Noir, 3. piętro",
"2799": '''{0} ruszył z entuzjastyczną pochwałą estetyki Butiku du Rouge, lecz... nic z tego nie trafiło.

"Nawet rigid od selvedge odróżnić nie potraficie?"

"Pomieszaliście splot skośny z płóciennym... Hah. Uszy gniją mi od samego słuchania waszego bezsensownego bełkotu."

"Myślałem, że macie oko do mody. A wyszło, że to tylko bezczelni klienci bez oka dla piękna."

"Powinienem był wiedzieć po tym, jak jesteście ubrani. Więc jesteście z tych odrażających palantów Rouge, co?"

"*westchnienie* Odejdźcie, póki jeszcze prosimy grzecznie."

Sprzedawcy Noir schwytali nas za kołnierze i wyrzucili.''',
"2800": '''{0} zaczął rzucać celne porównania do Butiku du Rouge, po cichu przyplatając ubrania Le Noir.

Twarze sprzedawców były ukryte za czarnym płótnem, lecz dało się w łatwy sposób wyczuć, że ich miny kostniały.

"...Mówicie tak tylko dlatego, że nigdy nie nosiliście naszych ubrań."

"Skóra tam... tkanina tu... Skąd wiecie? Skąd, skoro nie przymierzacie nawet naszych ubrań?"

"Ośmielacie się... porównywać nas do śmiecia, które Rouges zwą "modą?""

{0} nie zważał na gniewne riposty Noirów i kontynuował, stając się coraz bardziej dosadnym z każdym słowem.

"...Dobrze. Skoro tak tego chcesz."

"Nędzna rzecz w pracy w modzie to taka, że nawet gdy wiesz, że jesteś wabiony, to wciąż przyjmiesz stratę, byle udowodnić klientowi, że się myli... *jęk*"

"Włóżcie... <i>potem</i> mówcie."

Dymiący z gniewu sprzedawcy Noir wpychają nam ubranie w dłonie.''',
"2801": '''"Dokładnie tego oczekuję od niecywilizowanych stworzeń o nadmiarze nóg."

"Czy to wasza przyrodzona natura, by pchać palce u nóg, gdzie wam nie po drodze? Jaka wulgarność."

"Nie mam ochoty trwonić na was więcej słów. Zawróćcie te bez wdzięku stopy i precz. A ty, nędzny łajdaku—chodź za mną do składziku."

...Zostawiliśmy za sobą Czteronoga. Czarne płótno zakrywające jego twarz powoli robiło się wilgotne od łez.''',
"2802": '''"*westchnienie* To nie dosyć, że czułem codzienną porcję irytacji od palców u nóg po głowę, to jeszcze banda nieznaczących Dwunogów musi się wczołgać. Czy stworzenia urodzone z taką liczbą nóg są po prostu niezdolne pojąć, jak prostackie i nędzne są?"

Jednonoga przez pokaźną chwilę obrzucała nas gniewnymi słowami. Najwyraźniej zadowolona po wyżyciu się, w końcu odskoczyła skokiem.

"Dziękuję... Pomyśleć, że stanęlibyście w obronie kogoś takiego nędznego jak ja..."

"To nie much, ale... proszę, weźcie to—skromny znak wdzięczności za to, co zrobiliście dla kogoś tak nisko po was..."''',
"2803": "Jednonoga, Czteronóg",
"2804": "Który Grzesznik pójdzie?",
"2805": '''Upłynęło całkiem sporo, lecz {0} wciąż nie wraca.

"Tam z tyłu jest dość ciemno... Może zapuścili się w ten korytarz pełen Igiełek?"

Pędem zbiegamy korytarzem i znajdujemy {0}, wynoszonego gdzieś w górę przez gromadę Igiełek.

...Musimy odzyskać {0}. I to szybko.''',
"2806": '''"Już wróciliście? Dzięki. Jesteście o wiele mili niż większość klientów."

"......."

"Chętnie dam wam też trochę barwnika, lecz... mamy teraz zaległości, więc nic nie ma w zapasie. Weźcie zamiast tego to."

"I nie, nie zbywam wam śmiecia, gdybyście tak pomyśleli. Jako część kolana już się nie nada, lecz barwnik, który wsiąkł w środek, jest wystarczająco rzadki. Niektórych z tych barw nie da się już nawet wytworzyć."

Otrzymaliśmy kawałek chrząstki.''',
"2807": "Paleta i Kit",
"2808": "Czyją głowę jej pokazać?",
"2809": '''"Ach... wygląda na to, że to coś, co tam złożyłaś na przechowanie. Wybacz. Nie chciałam otwierać twojej sekretnej szuflady."

"Chyba nie dam rady jej zamknąć... weź to—uznaj to za przeprosiny."

{0} się nie porusza, głowa wciąż otwarta.''',
"2810": '''"Więc... tak wygląda to w środku."

Zamruknęła Krawcowa, wpatrując się w otwartą głowę {0}.

"Dzięki, to umiliło mi trochę wolną chwilę. Widziałam dosyć. Zszyję cię z powrotem.

"Trzymaj. Nie wiem, co zamierzasz odciąć, ale możesz zabrać to na swoje <i>ciach-ciach</i>."''',
"2812": '''Wokół Wędrownego Lisa ustawione były stare parasole.

Stare, znoszone, dziurawe parasole.

Wygląda na to, że stały tam od czasów, których żadne Skrzydło nie pamięta, próbując chronić lisa, lecz zdecydowanie nie wyglądają na dobrze wywiązujące się z tego zadania.

"……."

Wtem jeden z Grzeszników powoli ruszył ku niemu.

Lis spostrzegł zbliżającego się Grzesznika, lecz nie warknął, ani też nie rozluźnił się z ochotą.

Stał nieruchomo, strzegąc swojego niezmiennego miejsca.''',
"2813": '''[{0}] szedł ku lisowi, po czym zatrzymał się pod zniszczonym parasolem.

Mimo że to parasol, przez jego płótno przesiąkały liczne krople deszczu.

Chłodne wiatry i wilgotne powietrze ocierały się o Grzesznika pod parasolem.

"...Haah."

[{0}] przygniótł się z wielkim wzduchem.

Z daleka może trudno to dostrzec,

lecz musiała to być kumulacja ponurości i przygnębienia, jaką czuła osoba pod parasolem.''',
"2814": '''[{0}] szedł ku lisowi, po czym zatrzymał się pod zniszczonym parasolem.

Mimo że to parasol, przez jego płótno przesiąkały liczne krople deszczu.

Chłodne wiatry i wilgotne powietrze ocierały się o Grzesznika pod parasolem.

"……."

Lecz [{0}] uniół głowę ku niebu, kreśląc głęboki uśmiech.

Jakby Grzesznik wiedział, że ten deszcz też kiedyś usta.''',
"2815": '''Ciało Stonogi Szoku zaczyna zwijać się w jedno miejsce.
"Wydaje się, że elektryczność się gromadzi."
Jak wskazał Grzesznik, z centrum jej zwiniętego ciała sypią się iskry.
Może dobrze byłoby to przerwać.''',
"2816": '''[{0}] uderzył w pancerz Stonogi Szoku.

A jednak...

Czy nagromadzona moc wybuchała na zewnątrz?

Ze środka Stonogi trysnęły potężne kepki iskier wraz z gromowym łoskotem.

Naturalnie [{0}] został odrzucony przez falę uderzeniową.

Na szczęście rzecz tylko odepchnęła Grzesznika i nie wyrządziła wielkiej szkody...

Lecz Stonoga zdaje się całkiem wściekła.

Dobrze byłoby się przygotować, co?''',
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
print(f"parts_28.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
