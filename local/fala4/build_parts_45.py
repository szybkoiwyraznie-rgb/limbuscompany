# -*- coding: utf-8 -*-
# fala4 parts_45: AbEvents seq 4368-4463 (braki: brak). Mirror7: ruletka dziwaków (Recurring Faith and Promise), Eunbong claw machine, S Corp. egzaminator, baduk Kim, więzienie; Mirror8: Rouge moda, Meat Soda, Maison du Noir, One-leg/Four-legs, Palette/Putty, Alterationist; Refraction2/3: Znak ogrodu róż, spojrzenia.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_45.txt"
OUT = ROOT / "fala4" / "parts_45.json"

RAW = {
"4368": '''„Jeszcze jeden obrót? Podwójna nagroda tym razem.”
„Wyjdź. Jeśli. Nie. Chcesz.”''',
"4369": "Powracająca Wiara i Przyrzeczenie 2",
"4370": "Kręcimy ruletką dalej.",
"4371": "Wybierz, by zdobyć Cost",
"4372": '''„Mądry wie, kiedy skończyć.”
„Mądry. W ogóle. Nie. Gra.”

Ruletka przestaje przyciągać mój wzrok magnetycznym urokiem.

Wychodzimy z pokoju z workiem gotówki w dłoni.''',
"4373": "Mówimy „Chcemy tę ruletkę”.",
"4374": '''„Nie. Ma. Takich. Reguł.”
„To byłby dość interesujący wybór.”

Dziwaczne stwory przez chwilę brzęczały swymi puzzlami, po czym zniknęły wewnątrz ruletki.

Podnosimy ruletkę i ruszamy w dalszą drogę.''',
"4375": '''„Może jeszcze jedna ostatnia partia?”
„Pamiętaj. Zawsze. Z umiarem.”''',
"4376": "Powracająca Wiara i Przyrzeczenie 3",
"4377": '''Nie możemy oderwać wzroku od kręcącej się ruletki.

Ruletka zatrzymuje się tuż przed przeskoczeniem żółtego pola.

„Czyste zwycięstwo!”
„Ostatni. Okruch. Szczęścia. Nie. Wracaj. Tu.”

W chwili, gdy bierzemy ciężki worek gotówki, ruletka i dziwaczne stwory znikają.''',
"4378": '''Nie możemy oderwać wzroku od kręcącej się ruletki.

Ruletka zatrzymuje się tuż przed przeskoczeniem błękitnego pola.

„Szkoda, to pudło. Co oznacza brak nagrody.”
„Miałem. Przeczuwanie. Nie. Wracaj. Tu.”

Wyproszono nas stamtąd z pustymi rękami.''',
"4379": '''Natrafiamy na dwie dziwaczne istoty, stojące po dwóch stronach stołu ze starą ruletką.

„Zachęcamy zagrać? Ci, którym sprzyja fortuna, mogą liczyć na nagrodę.”
„Przegrana. Bez nagrody. Wyjdź. Niechcesz.”

Stara ruletka, na którą wskazują, wygrawerowana jest dziwnymi symbolami.

Nie potrafimy pojąć symboli, ale coś w nich przyciąga wzrok.

Co zrobimy?''',
"4380": "Powracająca Wiara i Przyrzeczenie",
"4381": "Kręcimy ruletką.",
"4382": "Wybierz, by zdobyć lub stracić Cost",
"4383": '''Nie możemy oderwać wzroku od kręcącej się ruletki.

Ruletka zatrzymuje się tuż przed przeskoczeniem żółtego pola.

„Och, wygrana!”
„Ty. Szczęściarz.”''',
"4384": '''Nie możemy oderwać wzroku od kręcącej się ruletki.

Ruletka zatrzymuje się tuż przed przeskoczeniem błękitnego pola.

„Ty. Pudło. Wynoś się.”
„Szkoda, to pudło. Co oznacza brak nagrody.”

Wyrzucono nas z komnaty z pustymi rękami.''',
"4385": '''„Mądre. Wybór.”
„A więc okazujesz się tchórzem.”

Uciekamy z komnaty.''',
"4386": '''„Eunbong's Bar & Fryers!”
„Wybierz 555-0102-0386-2664! To 555-0102-Zero-EUN-BONG!”

Ruszyliśmy za dziwaczną, wciągającą melodią reklamową i znaleźliśmy się przed jakby znajomą maszyną.

„Hej, to maszyna z chwytakiem. A w środku... Hę, to są...”
<... Czemu tu są maskotki Bongy?>
„Czy ten człowiek nie mówił, że ta, którą nam dał, jest bezcennym, jedynym w swoim rodzaju skarbem? Że nie ma nic podobnego?”
„... Takie przyrzeczenia mają bardzo małą wagę w Dungeonie Zwierciadlanym.”
„Mm. Może to jeszcze niezidentyfikowana osobliwość tego doświadczenia.”
„Stójcie, patrzcie na tamtą maskotkę—przez szwy przeświciło mi się złoto! W tych rzeczach na pewno są pieniądze!

W maszynie z chwytakiem widać maskotki Bongy o różnych wzorach.
Którą celować?''',
"4387": "Wspomnienie Dróbem",
"4388": "Pobieramy małą maskotkę Bongy.",
"4389": "Wybierz, by zdobyć Cost",
"4390": '''Mała maskotka Bongy powinna być łatwym łupem.

Ostrożnie prowadzę chwytak nad maskotkami i chwytam małą maskotkę z najwyższą pieczołowitością... i jakoś zdołała dotrzeć do zsypu, nie spadając po drodze. Głęboki, metaliczny <i>bęc</i> rozbrzmiewa z wyjścia.

„Brzmi ciężko. Ciekawe, czy coś drogocennego jest w środku?”
„No jasne! Nie widziałeś złotego odblasku? Daj to, Dante!”
„Co ty wyprawiasz—”
„Wetnę jej brzuch!”
„Mały Pan Bongy!!!!!!”

Jeden z Grzeszników rozcina brzuch maskotki Bongy, i monety zaczynają się wysypywać.
Dopóki liczyliśmy monety, melodia powoli cichła, i wkrótce zniknęła razem z maszyną.''',
"4391": "Pobieramy średniej wielkości maskotkę Bongy.",
"4392": "Wybierz, by zdobyć Cost (szansa na dodatkowy Cost)",
"4393": '''Dostrzegamy średniej wielkości maskotkę Bongy w dobrym miejscu do wybrania i postanawiamy spróbować szczęścia.

Ostrożnie prowadzę chwytak nad maskotkami i chwytam średnią maskotkę z najwyższą pieczołowitością... i jakoś zdołała dotrzeć do zsypu, nie spadając po drodze. Głęboki, metaliczny <i>bęc</i> rozbrzmiewa z wyjścia. <i>Podwójnie.</i>

„Oho... Obok wybranej Bongy tkwi Bongy mniejszych gabarytów; rzeczywiście, przysłowie „dwie pieczenie na jednym ogniu” byłoby tu najstosowniejsze. Nie dość, że oba ptaki dały nam strawę, jeszcze i bogactwo.”
<Coś tam brzęczy. Może monety?>
„Myślisz? Daj to, Dante!”
„Co ty wyprawiasz—”
„Wetnę ich brzuchy!”
„Mały Pan Bongy! I Najmniejszy Pan Bongy!!!!!”

Jeden z Grzeszników rozcina brzuchy obu maskotek Bongy, i monety zaczynają się wysypywać.
Dopóki liczyliśmy monety, melodia powoli cichła, i wkrótce zniknęła razem z maszyną.''',
"4394": '''Ostrożnie prowadzę chwytak nad maskotkami i chwytam średnią maskotkę z najwyższą pieczołowitością... lecz jakoś zaklinowała się w zsypie.
Na szczęście mała maskotka tuż obok wypadła ze zsypu z głuchym stuknięciem.

„Naderwana... Chyba zaklinowała się, zanim wypadła ze zsypu.”
„Hm? Ej, daj to, Dante!
„Co ty wyprawiasz—”
„Maskotka jest nabita monetami. Szczęście!”

Jeden z Grzeszników rozcina brzuch maskotki Bongy, i monety zaczynają się wysypywać.
Dopóki liczyliśmy monety, melodia powoli cichła, i wkrótce zniknęła razem z maszyną.''',
"4395": "Pobieramy ogromną maskotkę Bongy.",
"4396": '''Czy ten chuderlawy chwytak zdoła w ogóle unieść tę potężną maskotkę Bongy?

Nie miałem pewności, lecz ostrożnie prowadziłem chwytak i mimo wszystko spróbowałem pociągnąć.

Głęboki metaliczny łomot rozbrzmiewa z zsypu nagród, gdy lalka wpadła do środka.

„F-fie! Szwy Małego Pana Bongy całkowicie pękły!
„Nie zdołał znieść wstrząsu upadku.”
„Stójcie, popatrzcie! Coś wylewa się ze szwów~ Hej, to pieniądze!”

Zgarnęliśmy monety natłoczone wewnątrz lalki.
Dopóki zajmowaliśmy się monetami, melodia powoli cichła, i wkrótce zniknęła razem z maszyną.''',
"4397": '''Czy ten chuderlawy chwytak zdoła w ogóle unieść tę potężną maskotkę Bongy?

Nie miałem pewności, lecz ostrożnie prowadziłem chwytak i mimo wszystko spróbowałem pociągnąć.

Ze zsypu nagród dobiega brzęczący dźwięk, gdy lalka wpadła do środka.

„Nie schodzi... Chyba jest zaklinowana.”
„Szwy musiały pójść na stronę—monety się sypią.”
<Podnieśmy je chociaż.>

Dopóki liczyliśmy monety, melodia powoli cichła, i wkrótce zniknęła razem z maszyną.''',
"4398": '''„Uhm, wybaczcie...”

Gdy leniwie rozglądaliśmy się po ulicach S Corp., młody człowiek, po chwili krępującej się i wahania, podszedł do nas i poprosił o pomoc.

Młodzieniec wyjaśnił, że pragnąc podnieść własny stan, zdawał Egzamin Królewski—odpowiednik państwowej polityki zatrudnienia w S Corp.—i zdobył sobie wysoką ocenę.

I tam zaczęły się jego kłopoty; o ile wiedział, ludzie, którzy zdali egzamin z rozmachem jak on, mieli pokryte koszty podróży do domu i mieli mieć przydzielonego przewodnika. Lecz chyba coś poszło nie tak, bo gdy opuszczał teren egzaminu, nikt nie był tam, by go odprowadzić.

Zdezorientowany nieoczekiwanym obrotem spraw, błądził od terenu egzaminu w poszukiwaniu przewodnika, stracił orientację i znalazł się w tych zaułkach.

Pyta, czy moglibyśmy pomóc mu z drogą... Co zrobimy?''',
"4399": "„Przykro mi, my też tu po raz pierwszy.”",
"4400": '''„Ach, wy również nie znacie tych ulic?”

Młodzieniec odszedł, cmokając językiem z rozczarowania.

„... Hmm.”

Ledwie młodzieniec zniknął nam z oczu, Bamboo-hatted Kim, który przemykał z tyłu grupy, nagle westchnął głęboko.

„Maście coś do powiedzenia, Mentorze?”
„Uh, to... ja. To ja jestem tamtym młodzieńcem.”

... To nagłe wyznanie na chwilę zbiło Grzeszników z tropu.

„Byłem wtedy zarozumiałym głupcem, który z dumą wąchał własne gazy, nie wiedząc, jak absurdalnie wygląda.”
„Egzamin polegał na napisaniu rozprawy o pewnym człowieku, który dopuścił się zdrady wobec S Corp. Pełen jak zwykle głupiej pewności siebie, napisałem im długi paszkwil poniżający zdrajcę, by taka hańba już nigdy nie splamiła naszej historii...”
„... i dopiero po powrocie do domu pojąłem, kim on był. Któżby się spodziewał, że «zdrajca», którego okrutnie obnażyłem w egzaminie, to był mój własny przodek?”

„T-to dlatego nie staraliście się o urząd, nawet po zdaniu egzaminu, bo...”

„Jak miałem się odważyć, Aeng-du? Czemu myślisz, że żaden przewodnik nie ochoczył się prowadzić mojego głupiego dawnego ja?”
„Bo wszyscy w S Corp. poza mną już wiedzieli, co zrobiłem, kim jestem—łopatą, która sprzedała imię własnego przodka, by zdać egzamin.”

Kim szemrał spokojnie, jakby dzielił się lekko śmiesznym żartem, po czym szedł przed nami...

„Lecz nie musieli mnie sromić do złamania pędzla, bo sam zrobiłem to wcześniej.”

... szybko ukrywając drżącą dłoń pod drugą.''',
"4401": "„Zapytam grupę, czy może nam pomóc.”",
"4402": '''Zmierzając ulicami S Corp., natrafiamy na młodego człowieka tulącego klingę, z pustym wzrokiem błądzącym po niebie.

„... Ach.”

Najwyraźniej nas wychwycił—odwrócił głowę w naszą stronę, przymierzył nas wzrokiem, po czym opadł z powrotem tam, gdzie siedział.

„Przechodźcie obok. Nie zamierzam wam krzywdzić.”

Jego głos brzmi znajomo... lecz nie mogę przywołać, skąd go znam.

„Nie szukaj objawienia w przepływających chmurach, bo nie mają odpowiedzi.”

Kim wystrzelił nieoczekiwanie, gdy mieliśmy mijać mężczyznę tulącego klingę.
A, więc tamten człowiek musi być...

„... Czy mnie pan zna?”
„Czy trzeba cię znać, by dzielić się nieproszonymi radami? Ten nadgorliwy we mnie po prostu nie umie przejść obojętnie obok przegrywającej partii baduk.”

Mężczyzna rozszerzył oczy w krótkim zdziwieniu, po czym zaczął kontemplacyjnym głosem.

„Jest pan graczem wyższego <i>danu</i> niż ja—to widać; więc jeśli pozwolicie, prosiłbym o radę.”
„Wstyd mi moich dawnych posunięć, bo były niehonorowe i zasługuje je wyśmianie; toteż zacząłem się zastanawiać, czy nie byłbym bardziej użyteczny jako klinga do wynajęcia...”
„Aż pewnego dnia człowiek o nieskalanej uczciwości, sprawiedliwa dusza, odnalazł mnie i poprosił, bym służył za jego klingę. Lecz obawiam się, że my brud może splamić i jego dłonie.”
„Co pan powie? Czy pan doradzi, bym skusił się na tę okazję i zagrał tę figurę? Albo...”''',
"4403": "Oddajemy odpowiedź Bamboo-hatted Kim.",
"4404": "Wybierz, by zdobyć podarunek E.G.O Cięcia",
"4405": '''„Wstyd ci może być dawnych posunięć, no i co z tego?”

„Jaki masz wybór, jeśli nie dalej układać kamienie, skoro partia nie ma litości cofnąć posunięcia?”

„A jeśli prowadzenie tej partii sprawi, że stracę wszystkie moje terytoria?”

„To wycofaj się z gry.”
„Dałeś z siebie wszystko do końca, a jeśli i tak gorzko kończy, cóż poradzisz? Najmniej, co możesz, to grać, aż partia zostanie przerwana.”
„I tak grasz, płynąc z nurtem, prawda?”

„…….”
„Choć dopiero się poznaliśmy, zdaje się, że twój wzrok wnika aż w moje kości, nieznajomy.”
„Przyjmij to na znak podziękowania za twoje «mieszać».”

Żarówka jakby zaświeciła mu w głowie; światło błysnęło w oczach mężczyzny, czyli Bamboo-hatted Kim z przeszłości, i zerwał się na nogi i pędem ruszył, lecz nie wcześniej, nie wręczywszy nam czegoś.

„... Nie tak, byś i tak mógł cokolwiek zmienić w biegu tej przegranej partii.”
Chyba słyszałem, jak szemrał Kim.''',
"4406": "Oddajemy odpowiedź Grzesznikowi.",
"4407": "Test z Przewagą Lenistwa i Dumy — uzdrawia wybraną Tożsamość.",
"4408": "„Czyż nie przybyliście i wy odwiedzić go? Czyż nie jesteście tymi, którzy łączą się z nim w celu?”",
"4409": "Mówimy, że nie.",
"4410": '''„... Nie jesteście?”
„W takim razie mogę... uznać was za nic innego jak szpiegów, którzy przeciekli do więzienia Królewskiego Dworu?”

Pędem zbywamy ucieczką, gdy kobieta, nie dawszy nam nawet sekundy na wyjaśnienie, rzuca się na nas z dobytą bronią.''',
"4411": "Mówimy, że tak, i wyjaśniamy sytuację.",
"4412": "Test z Przewagą Żądzy i Dumy — podarunek E.G.O Cięcia.",
"4413": '''Zauważam zarys figury, wpatrującej się bezmyślnie w ciemność nieoświetlonego więzienia.

„Hah...”

Bamboo-hatted Kim wypuszcza westchnienie, lecz nim zdąży je w pełni wydychać...

„Kto tam?!”

Ostry krzyk przecina stęchłe powietrze. Ktoś tu chyba nas wychwycił.

Co zrobimy?''',
"4414": "Twierdzimy, że jesteśmy współwięziennymi strażnikami śledzącymi więźnia.",
"4415": '''„Chociaż trochę włożyć pracy w wasze kłamstwa, co?!”

Widać, że udawanie więziennych strażników tak jak my było kłamstwem zbyt łatwym do obalenia...

Pędem zbywamy ucieczką, gdy kobieta czerwona z gniewu goni nas z dobraną klingą.''',
"4416": "Dobieramy broń i stajemy w gotowości do walki.",
"4417": "Zdobądź podarunek E.G.O Cięcia zależnie od następnego wyboru",
"4418": '''„... Nie jesteście więziennymi strażnikami.”

Kobieta, która nas zawołała, stała chwilę, niedbalo próbując nas wymierzyć, choć staliśmy z dobytą bronią. Potem szła ku nam krokiem, którego nie można nazwać agresywnym.

Lecz zamiast z nami gadać, zawołała figurę siedzącą w więzieniu.

„Radzisz wyjaśnić? Kim oni są? I... co się wydarzyło?”

Jednostronna rozmowa trwała chwilę, gdy próbowała różnych kolejów pytań, by zagadać figurę w celi, lecz nie przyniosło to nic.

„... Hah. Jakby gadać ze zwłoką dawno umarłą.”

Wypuściła zirytowane westchnienie, po czym odwróciła się do nas.''',
"4419": '''„Psia jucha! Moda znów się zmieniła!”

Sprzedawca Rouge przegląda listę, szarpiąc ubrania z wieszaków i miotając je na podłogę jedno po drugim.

„Fluorescentowa kratka ledwie wyszła. Teraz grochówki? Hah!”

Wygląda, że te ubrania już im nic nie dadzą... Może odbierzemy je im z rąk?''',
"4420": "Pytamy, czy możemy wziąć ubrania, które wyszły z mody.",
"4421": "Test z Przewagą Żądzy i Ochłoty. Sukces daje podarunek E.G.O bez atrybutu (porażka rozpoczyna Spotkanie bojowe)",
"4422": '''Śmieszne. Skoro wiemy już, że wyszły z mody, ubrania, które przed chwilą wyglądały doskonale, nagle wydają się odrobinę kiczowate.

Raczej nie warto ich brać.''',
"4423": '''„Podejdźcie skosztować tego sezonu Meat Soda, słyszycie?”

Sous Chef zatrzymuje nas obok fontanny bulgoczącej sodą.

„Camemblack Łuszczak... świeża larwa, nawet rybacki fotel... *cmok* Wporównałem w to wszelkiej maści rzadkoryzkie składniki, słyszycie?”

„Pierwszy raz? To tylko 3 gałki oczne za kubek, słyszycie? To szalona wartość, słyszycie? Specjalna zniżka, słyszycie? Niepowtarzalna okazja, słyszycie?”

Istotnie taniej, niż można było oczekiwać... Spróbujemy?''',
"4424": "Prosimy o kubek sody.",
"4425": "Test z Przewagą Żądzy i Ochłoty. Sukces daje podarunek E.G.O bez atrybutu",
"4426": "Mimo to wygląda to trochę... na niestrawne.",
"4427": "Wszyscy sojusznicy tracą PŻ",
"4428": '''„Nie możecie tak po prostu odrzucić Meat Soda, którą tak ciężko przygotowałam, słyszycie?!”

Sous Chef chwyta parę grubych siekaczy w obie dłonie i zaczyna dziko wymachiwać.

„Wygląda na to, że trzeba będzie wlewać smaki w was, słyszycie? Będziecie moim kolejnym składnikiem, słyszycie?!”

Dajemy nogę, lecz nie było ucieczki od tego drobnego wiru ostrzy siekaczy bez skaleczeń.''',
"4429": '''„Zainteresowani nowościami tego sezonu?”

Gdy przeglądaliśmy Maison du Noir, podszedł do nas cały szereg sprzedawców owiniętych od stóp do głów w czarną tkaninę.

„Macie oko do jakości. Ten tu—równowaga osnowy i wątku jest wytworna.”

„Gęsty splot, a jednak ani śladu sztywności. Pięknie podkreśla miękkość tkaniny.”

„32 ściegów na cal. Moglibyście się toczyć po podłogach podziemi i nadal nie przetrzeć. Ta wytrzymałość utkana jest w duchu naszego sygnaturowego stylu.”

„Te prymitywne gluty ciała, które Le Rouge zszywają, nie mogą się nawet porównać z tym arcydziełem.”

„No i? Kupujecie?”''',
"4430": "Próbujemy się targować, apelując do estetyki Le Noir, mimo pustego portfela z gałek ocznych.",
"4431": "Test z Przewagą Lenistwa i Zazdrości. Sukces daje podarunek E.G.O Drgania",
"4432": "Mówimy, że nie mamy gałek ocznych.",
"4433": "Wszyscy sojusznicy tracą Poczytalność",
"4434": '''„Hm... nie macie gałek ocznych?”

Sprzedawca Le Noir zaledwie mruga okiem na monety, które mu podajemy.

„Co to, zabawa w dom? Jakaś dziecięca zabawka, którą uważacie za godną noszenia przy sobie?”

„Wyraźnie nie jesteście taką klientelą, jakiej Maison du Noir powinno usługiwać.”

„Zmarnowaliście już dość mojego czasu. Wyjście jest tam.”''',
"4435": "Wybór Boutique du Rouge wygląda jednak na bardziej stylowy...?",
"4436": "Test z Przewagą Żądzy i Ochłoty. Sukces daje podarunek E.G.O Drgania",
"4437": '''Wchodząc do sali butów Le Noir, zastajemy Jedną Nogę, która obdziera Cztery Nogi.

„Wulgarna, podła istota. Wulgarny stukot twoich odnóży o podłogę wzbudza we mnie mdłości. Najgorsze jest to, jak odrażająco blisko siebie stąpają.”

„Bądź litościwa... Jedna Nogo...”

„Cisza. Targanie tych bezużytecznych nóg już było dosyć. Teraz jeszcze zasysasz moje uszy bezużytecznymi słowami, obrzydliwa rzeczy.”

„……”

„Tym razem bez wymówek? Hah! Wolę wynająć te nędzne Le Rouge obok. Zły los, ale wciąż lepsi od twojego gatunku.”

„Choć mają razem tyle samo nóg ocierających się o podłogę, zrobią dwie tyle roboty niż ty!”

Cztery Nogi drżą z lęku pod nieustanną zniewagą...

„T-takie okrutne traktowanie, iście...”

„Kurczę blade, aż mnie pieje od samego słuchania tego...”

... To robi się ciężkie do oglądania...

Co zrobimy?”''',
"4438": "Stajemy w obronie Czterech Nóg.",
"4439": "Test z Przewagą Lenistwa i Zazdrości. Sukces daje podarunek E.G.O bez atrybutu",
"4440": "Ignorujemy sytuację i ruszamy dalej.",
"4441": '''Wciągnięcie się pewnie przytrzyma nas tu na dobrą chwilę.

Przeskakujemy obok, nie budząc uwagi ani jednej z nich.

Nawet gdy wychodzimy, karconienie Jednej Nogi nie daje znaków końca.''',
"4442": '''Fluorescentowe barwniki wszelkich barw spływają do kadzi wokół pokoju.

Pomiędzy nimi Palette miotłą podłogę swą puchatą czupryną, przeglądając nogi Putty pod każdym kątem.

„W stawach kolanowych zaległy ci osady barwnika. To musiało być naprawdę niewygodne, Siostro.”

„……”

„Nawet nie da się tego zeskrobać... Już wsiąkło w szczeliny i zastygło. Chyba trzeba będzie wymienić całość.”

„Hej, wy tam. Macie minutę?”

„Moglibyście przynieść siostrze nową nogę ze składowiska z tyłu? Chętnie bym poszła sama, ale jestem w połowie barwienia. Nie mogę zostawić tego bez opieki.”''',
"4443": "Oferujemy pójść po nią.",
"4444": "Test z Przewagą Zazdrości. Sukces daje podarunek E.G.O Charge (porażka rozpoczyna Spotkanie bojowe)",
"4445": "Mówimy, że my też jesteśmy zajęci.",
"4446": '''„... No tak. Chyba mało tu klientów z czasem w nadmiarze, by pomagać komuś innemu.”

„Putty, Siostro, pójdziemy ją wymienić razem, skończywszy tę partię.”

„……”

Zostawiamy obie za sobą, słabe skrzypienie stawów Putty dudni w korytarzu.''',
"4447": '''„Szwy na ramionach zwisają odrobinę za nisko... brzegi rękawów o piędź za krótkie. Mnogo roboty z tym. Więc, co chcielibyście przerab—Aha. Przychodzicie po <i>cięcie-cięcie.</i>”

Alterationist podnosi wzrok od tkaniny, którą tnie pośrodku pokoju.

„Chcecie pożyczyć nożyce, by coś odciąć?”

„Hm... W takim razie w zamian, czy mogłabym rozciąć i pogrzebać chwilę w jednej z waszych głów?”''',
"4448": "Zgadzamy się.",
"4449": "Test z Przewagą Zazdrości. Sukces daje podarunek E.G.O Charge.",
"4450": '''„Szkoda. W takim razie nie mogę ich oddać.”

Alterationist natychmiast wraca do swojej roboty. Raczej nie zamierza nam już odpowiadać.''',
"4451": '''„Czego pragniesz?”

Znak pyta Grzeszników.

„Róża rozkwitnie tylko, gdy jasno czegoś zapragniesz.”

„Im cięższe grzechy, tym głębsza barwa płatków.

„Widzisz? Pragnij, pragnij tego. Wiedząc, że to grzech. Dopiero wtedy rozkwitniesz tak barwiste róże.”

„Musisz rozkwitnąć róże. Chcesz przecież ujść z tego ogrodu, nieprawdaż?”

„My... pozwól, że ci pomogę.”

„Jedyne, czego pragniemy, to by nasz ogród rozkwitł pełen kwiatów.”

„No cóż, co zrobisz?”''',
"4452": "Odmawiamy.",
"4453": '''„Głupota.”

„Każdy ma pragnienia. Negować je to negować siebie.”

„Widzę, jak… żywe są twe nasiona. Nie dać im rozkwitnąć nie jest uczciwe.”

„Cóż... Szkoda.”

„Jeśli nie masz pragnień, to zostaniesz tu na wieki.”

„Aż pojmiesz, że bez akceptacji nie ruszysz dalej.”

„Bądź z nami. Ze mną.”''',
"4454": "Czujesz jedynie przenikliwe, intensywne spojrzenie, jakby coś pytało.",
"4455": "To ostre spojrzenie ścina wszystko.",
"4456": "To ostre spojrzenie ścina także siebie.",
"4457": "To ostre spojrzenie przebija wszystko",
"4458": "To przebijające spojrzenie przebija także siebie.",
"4459": "To ostre spojrzenie miażdży wszystko.",
"4460": "To miażdżące spojrzenie miażdży także siebie.",
"4461": "Intensywne spojrzenie niepostrzeżenie stało się spojrzeniem innych doznań.",
"4462": "Doznanie spojrzenia, które pali wszystko.",
"4463": "Doznanie spojrzenia, które rani wszystko.",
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|\{\w+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_45.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
