# -*- coding: utf-8 -*-
# fala4 parts_33: AbEvents seq 3206-3302 (bez 3296). pilgrimage: Ægir/Iberia, Profound Silence, latarnik, finbeasts, Inkwizytor, arka Mayors (Kal'tsit, Doktor). tktRe: T Corp., Yurodiviye, Ostrzeżenie, Chalice of Trickle-down, plakat z cenzurą ■. walpu10: Dawn Office/Wedge Office, ssanghwa-cha, rycerz z mieczem, Sword Sharpened with Tears, Salvador.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_33.txt"
OUT = ROOT / "fala4" / "parts_33.json"

RAW = {
"3206": '''"Dziękuję."

"... Jak widzicie, pochodzę z Ægir."

"Od czasów Profound Silence poświęciłem się badaniom nad Seabornami i nethersea brand, by pomóc mieszkańcom lądu."

"Nie wiem, gdzie podziali moi współpracownicy, ale..."

"Cóż to już dziś za różnica?"

"Nie chcą mojej pomocy, to po co mi ją dawać?

Doświadczenie z Iberii zdaje się go przygnębić.''',
"3207": "Test z Przewagą Smutku i Zazdrości. Sukces daje podarunek E.G.O bez atrybutu.",
"3208": "Chyba lepiej wrócisz do Ægir.",
"3209": '''"Sytuacja w naszej ojczyźnie — to znaczy w Ægir — też nie wygląda najlepiej."

"Na razie jakoś ich powstrzymujemy, ale... wkrótce będziemy u kresu sił."

"Powinniśmy połączyć siły z mieszkańcami lądu... lecz przy tym stanie rzeczy to niczym marzenie."

Spojrzał smutnym wzrokiem na swoje notatki badawcze.

"Chyba będę musiał... poszukać drogi powrotnej do Ægir."

"Choć to kruche, wciąż tęsknię za bezpiecznym domem w ojczyźnie."

Ægirianin, tuląc notatki do piersi, odszedł gdzieś chwiejnym krokiem.''',
"3210": "Iberczycy i Ægirianin — #2",
"3211": '''Na placu wsi huczy gwar.

Mieszkańcy, zgromadzeni wokół jednej osoby, wymierzają w nią groźby.

"Zły czarnoksiężnik zniknął, to czemu nieszczęście nie ustaje? Wyjaśnij!"

"Mów prawdę! Nie mogłeś znieść blasku świetności Iberii, co?! Gdyby nie nieszczęście, które sprowadziliście, my..."

"Ja... ja tylko... chciałem przekazać notatki badawcze..."

"Co? Jak walczyć z morskimi potworami? A teraz chcecie nam pomagać? Wiadomość — jest za późno! Te skrawki papieru nic nam nie pomogą."

Miejscowi są głęboko przekonani, że nieszczęście sprowadzili tu Ægirzy.''',
"3212": "Odwracamy się od sceny.",
"3213": "Brak specjalnego efektu",
"3214": '''Istnienie jako Ægir stało się już zbrodnią.

Jesteśmy obcy — nie nasza sprawa wtrącać się, nie znając tego, co się tu wydarzyło.

Zanim się zdecydowaliśmy, jednostronna przemoc zaległa na Ægirianinie.

Pobiegliśmy na pomoc, lecz jego serce, już starte na miazgę... wygląda na to, że — w przeciwieństwie do rozsypanych na ziemi notatek — nie da się go już podnieść.

Aż do naszego odejścia samotny Ægirianin gapił się pustym wzrokiem w nic.''',
"3215": "Najpierw trzeba ich powstrzymać.",
"3216": "Podarunek E.G.O bez atrybutu zależnie od wyniku następnego wyboru",
"3217": '''Czuję, że tłum zwraca się ku nam.

"Zły czarnoksiężnik wywołał Profound Silence."
"Udawał, że pracuje dla nas, ale w istocie pałał zazdrością o wspaniałą świetność Iberii."
"Nie próbujcie nas powstrzymywać, obcy."
"Oni też przybyli stamtąd, z tego samego morza co ów czarnoksiężnik."

W oczach protestujących Grzeszników widziały się wygłodzone, wytarte twarze mieszkańców.

Mieszkaniec, czule tulący puste zawiniątko z tkaniny.
Małe dziecko, w dłoniach trzymające laskę i kapelusz o rozmiarach zbyt wielkich na jego głowę.

"... Ci ludzie stracili coś drogocennego."

"A ci, którzy stracili coś drogocennego, nie widzą przed sobą nic."

"Nie podołaliby, gdyby nie musieli wylewać emocji."

W ten sposób oczyszczali swój smutek.

W tej wielkiej katastrofie, która pochłonęła Iberię... nie dało się odczytać żadnych emocji ani zamiaru.

Więc ostrzą swoją zatratę w bezwładny gniew ku tym, którzy przyszli z tego samego morza.

"Dlatego... ktoś musi wyprostować kierunek, w który celują ich ostrza."

<Irene?>

"Odstąpcie, obywatele."

"Nawet gdybyśmy uznali, że ów Ægir ma na sumieniu zbrodnie, wykonanie kary należy do jurysdykcji Inkwizycji."

"A jeśli Ægir jest niewinny... to zwroćcie uwagę, że wasze postępowanie jest nie do zaakceptowania."

Zdawało się, że Irene zdołała zasiać w tłumie zadumę — powoli oddalali się od Ægirianina...

Aż w końcu rozpłynęli się jak mgła.''',
"3218": "Iberczycy i Ægirianin",
"3219": '''Napotykamy jaskinię, w której spoczywają wraki statków i złote skarby naniesione przez fale.

Rozmaite obce posągi i lśniące złote monety...

Pełno tu nagromadzonych kosztowności.

"Hej, zapiski mówią, że to statek żeglujący po całej Terra."

"Chyba okręt podboju zbudowany w złotym wieku Iberii."

"O, tu jest napisane, że to złoty puchar wykonany w Sargon."

"Flota ze strzelistymi żaglami, niezrównana technika... i chciwość króla — oto rezultat."

"Dziś to... chwała, którą ledwo zdołamy odzyskać."

Na zewnątrz byłyby bezcenne, lecz nic z tego nie wygląda na użyteczne w obecnej sytuacji.

Czy przyjrzeć się jeszcze raz, na wszelki wypadek?''',
"3220": "To wystarczy. Ruszamy dalej.",
"3221": "Wygląda na to, że przyglądaliśmy się już wystarczająco.",
"3222": "Przyglądamy się dłużej.",
"3223": "Test z Przewagą Ochłoty i Smutku. Sukces daje podarunek E.G.O bez atrybutu.",
"3224": '''W stronę, którą wskazuje starzec, nie widać żadnej latarni.

Jedynie wysokie fale co chwilę uderzają o klif.

"Bardzo tęsknię za tamtymi dniami, gdy jaśnieje oświetlałem ogromny ocean."

"Gdy Profound Silence przyszedł i minął, Iberia stała się zbyt... cicha, zbyt ciemna."

Starzec maca klucz w dłoni, patrząc na morze pełne tęsknoty.''',
"3225": "Rzec starcowi, by odszedł od klifu; to niebezpieczne.",
"3226": '''"He he he..."

"Nie martw się tak. Latarnia wznosiła się jeszcze wyżej niż ten klif."

"Dla latarnika taka wysokość to nic."

"No ale... tak, tak. Dzień się robi ciemny; chyba czas wracać."

"Cudownej podróży, przyjaciele."

Gdy po pożegnaniu ze starcem schodziliśmy z klifu, zza pleców dobiegł nas szum fal.

Na klifie nie było już śladu starca.''',
"3227": "Pytamy, czy ów klucz należał do latarni.",
"3228": "Test z Przewagą Lenistwa i Smutku. Sukces daje podarunek E.G.O bez atrybutu.",
"3229": "Opowieść o latarnikach i The Profound Silence — #2",
"3230": '''Na stromym, nadmorskim klifie...

Starzec wpatruje się w daleki ocean przez porywisty wiatr.''',
"3231": "Podchodzimy bliżej.",
"3232": '''Zapytaliśmy starca, co tu robi; obrócił się i otworzył usta z radosnym śmiechem.

"Kiedyś byłem latarnikiem. Niosłem światło Oka Iberii na ciemne morze."

"Więc teraz przypatruję się morzu i latarni poza hukiem fal."''',
"3233": "Oddalamy się.",
"3234": '''Odeszliśmy, zostawiając starca.

Gdy się obejrzałem, na klifie nie było już śladu starca.''',
"3235": "Opowieść o latarnikach i The Profound Silence",
"3236": '''Przed naprężonym budynkiem ustawia się długa kolej ludzi.

W środku ludzie w kapturach wręczają przybywającym coś z sobie znanych rzeczy.

"To wszystko dzięki łasce oceanu."

"Nie, nie. Chcemy tylko pomóc zapełnić wasze puste brzuchy... hm?"

"Nie widzieliśmy was tu wcześniej. Wyglądacie na przybyłych z daleka — proszę, wejdźcie."

"Jako nowym, prosimy wszystkich o wyrozumiałość."

Ludzie w kapturach wlekli nas do środka.

"Niewiele mamy, lecz... to powinno choć trochę zapełnić głód."

Suszona ryba... Z ust Amiyi i Ireny — chyba to, co nazywają "finbeasts".''',
"3237": "Ustępujemy miejsca innym.",
"3238": '''Z boków czuć głodne spojrzenia, więc cicho oddajemy jedzenie sąsiadującemu człowiekowi.

Nim chwilę minęła, zaczął rzucać w siebie suszone kawałki, jakby kilka dni nie jadł.

Bez zwolnienia tempa dostanie choroby żołądka...

Nie mamy powodu, by tu zostawać; wyszliśmy na zewnątrz.

W tej chwili poczułem na karku spojrzenie — jakby ludzie w kapturach wpatrywali się w nas, gdy odchodziliśmy...

ale udało nam się przyspieszyć kroku i zniknąć.''',
"3239": "Wsuwamy je do torby i udajemy, że zjedliśmy.",
"3240": "Test z Przewagą Smutku i Dumy — podarunek E.G.O bez atrybutu.",
"3241": '''Wiatr morski wieje między śnieżnobiałymi budynkami.

Ktoś trzyma rozświetloną lampę i rozgląda się wokół, rozświetlając góry ciał morskich potworów.

Sądząc po niemal identycznym ubiorze co Irene... on też pewnie jest Inkwizytorem.

"Czemu cywile zostali na pierwszej linii?"''',
"3242": "Inkwizytor prowadzi naszą ewakuację.",
"3243": "Test z Przewagą Gniewu i Smutku. Sukces daje podarunek E.G.O bez atrybutu.",
"3244": "Przybyliśmy, by pomóc Inkwizytorom.",
"3245": '''"Doceniam intencję."

"Rolą cywila jest powrót w dobrym zdrowiu i przyczynienie się do odrodzenia Iberii."

"Nie musicie poświęcać się na pierwszej linii, by powstrzymać samo morze... bo to rola nas, Inkwizytorów.

Powiedziawszy to, Inkwizytor błyskawicznie ewakuował nas stąd.''',
"3246": "Inkwizytor Zaciskający Walkę z Sea Terrors",
"3247": '''W centrum arki, która zdaje się uosabiać Miasto,

w tym miejscu, gdzie wiruje olśniewające światło... pewnie znajduje się Mayors.

"Zróbmy tu krótką przerwę."

"Wszystko w porządku, Doktorze?"

"Wystarczy, że odpocznę chwilę... i będzie dobrze..."

"Fufu... Jeśli nie zadbasz o kondycję, pani Amiya będzie musiała nosić Pana na plecach."

"Tak dobrze... kiedy wrócimy, będę ćwiczył, jak radziła Kal'tsit."

"Hmph. Wykonawczy Zarządco, gdyby do tego doszło, może Pan polegać na moich plecach."

<Nie trzeba.>

Może bliskość wizji utopii Mayors i centrum światła coś zmieniła...

Seaborni wokół nas jedynie rzucali nam spojrzenie, nie atakując, i przepływali obok.

W ich spojrzeniu... coś jakby troska; Grzesznicy w większości odwracali wzrok z dziwnym poczuciem.

"Czuję... smutek, żal... może to zaprzeczenia całego czasu, jaki spędziła na rozdrapywaniu tego."

"Czy w ogóle zdołamy sprowadzić panią Mayors z powrotem?"

<Sprawimy, że wróci. Przecież po to tu weszliśmy.>

<Odpocznijmy chwilę i ruszajmy.>''',
"3248": "Chwila na zebranie się w garść, potem ruszamy.",
"3249": "Po wystarczającym odpoczynku kontynuujemy marsz ku refraktowemu światłu.",
"3250": "Ostatni węzeł przed walką z bossem: Distorted Mayors. Leczy i ożywia sojuszników.",
"3251": '''"Ach, tam...!"

Odwracam wzrok i widzę kogoś chwiejnie kiwającego się przy poręczy... po czym spadającego w dół.

Spadającego... jak piórko opadające z wysokości ani zbyt wielkiej, ani zbyt małej; jak ktoś powoli tonący w wodzie.

"UWAGA!!!"

Jeden z Grzeszników donośnie krzyczy, uprzedzając nas o niebezpieczeństwie.

Wszyscy pognaliśmy w stronę miejsca, gdzie spadała ta osoba, lecz gdy dotarliśmy, wciąż powoli opadała z góry; nawet zdążyliśmy wyrównać oddech.

Coś w tej masywności jej upadku każe mi zastanowić się, czy złapać ją będzie tak łatwo i lekko, jak pochwycić powoli opadający arkusz papieru.

"... Masa jako czynnik nie do przecenienia w tym wypadku. Mimo ciężkiego tempa upadku, gdybyśmy zatrzymali ją nagle..."

"Możemy przypatrywać się każdej milisekundzie jej kręgosłupa powoli zamieniającego się w pył, i późniejszej, zdecydowanie ostatecznej agonii, rozciągniętej na minuty."

"Fy..."

Mamy jeszcze trochę czasu, nim uderzy o ziemię. Trzeba znaleźć coś, co złagodzi upadek...''',
"3252": "Znajdujemy coś, co złagodzi upadek.",
"3253": "Test z Przewagą Żądzy i Lenistwa — podarunek E.G.O Drgania.",
"3254": "Wyciągamy ramiona, by pochwycić spadającego mieszkańca.",
"3255": '''"Po co aż tyle. Ludzie, patrzcie, jak się to robi."

Grzesznicy, jakby to było zbędne, zbierają się w krąg i z powodzeniem łapią spadającego.

"D-dziękuję bardzo..."

Podziękowawszy, przekazuje nam część tego, co niósł.

...Bardzo powoli. Grzesznicy zdążyli się przyzwyczaić, więc wszyscy cierpliwie poczekali, po czym odprowadzili go.''',
"3256": '''"Po co aż tyle. Ludzie, patrzcie, jak się to robi."

Grzesznicy, jakby to było zbędne, zbierają się w krąg i z powodzeniem łapią spadającego.

"D-dziękuję bardzo..."

Podziękowawszy, przekazuje nam część tego, co niósł.

Lecz jestem niemal pewien, że widziałem, jak jednemu Grzesznikowi skręciła się kostka...''',
"3257": '''"Zatrzymać! Ten rejon jest niedostępny dla obcych!"

Człowiek w wysokim cylindrze — chyba pracownik T Corp. — zatrzymuje nas.

"Tylko ci, którzy mają kontrakt z T Corp. albo specjalne przepustki, mogą tędy przechodzić."

Widząc, że stoimy zdezorientowani, nie wiedząc, co począć, wskazuje w bok i kontynuuje.

"Hmm, wygląda na to, że macie prawo tędy przechodzić. Chyba zgubiliście przepustkę."

"Możecie złożyć wniosek o ponowne wydanie tam, obok. Spróbujcie tam swojego szczęścia."''',
"3258": "Otrzymujemy przepustkę.",
"3259": "Test z Przewagą Żądzy i Lenistwa. Sukces daje podarunek E.G.O bez atrybutu.",
"3260": "Przyjmujemy kontrakt.",
"3261": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O bez atrybutu.",
"3262": '''"Cóż, ostatnio w T Corp. nie brakuje kłopotliwych spraw. Chętnie przyjmiemy pomoc z zewnątrz."

"Między innymi od Yurodiviye — ogłosili manifest czy coś tam, że zamierzają tutaj urządzić zamieszanie. Wyeliminujcie ich, a wręczymy wam odznakę bez przechodzenia procedury osobnej przepustki." Jak na zawołanie, otoczyła nas grupa ludzi w jaskrawych szalach.''',
"3263": "Okazujemy Ostrzeżenie.",
"3264": '''"... Rozumiem? Ale... po co?"

"Jaki pożytek moglibyście mieć z prezentowania tego Ostrzeżenia?"

"Zresztą i tak miałem wyszukać wasze nazwiska w systemie, co pokazałoby, że jesteście ostrzeżeni; to znaczy, prędzej czy później i tak— zaraz, może chcialiście mi oszczędzić czasu?"

"Doceniam taką troskę, drodzy państwo. Nie marnujmy więc więcej czasu i załatwmy to elegancko."

Wtem, jak na zawołanie, przed punktem przyjęć opada żaluzja, a syrena zaczyna wyć.

...Nie minęło długo, a już zostaliśmy otoczeni przez pracowników T Corp.''',
"3265": '''Zawracamy za róg i natykamy się na dość topornie namalowany plakat.

Na plakacie krótka treść obok małej notki z drogowskazem.

'Czas ci siada na karku, a w środku tylko frustracja? Przyłącz się do Yurodiviye.

Zgadzasz się żyć, pozwoliwszy bezprawiu deptać cię po twarzy?

Czy wolisz żyć, by je zburzyć?

Pragnij, pragnij mocno!

Zabierz ten plakat; niech będzie twym biletem kolejowym.

Pod ■■■ zaułkiem, twarzą do ■■ drogi, idź w tempie 120 km na dzień. Sam.\x27''',
"3266": "Zrywamy plakat i kierujemy się we wskazane miejsce.",
"3267": "Test z Przewagą Żądzy, Lenistwa i Ochłoty — podarunek E.G.O Drgania.",
"3268": "Ignorujemy plakat.",
"3269": '''Ciekawi mnie, do czego Yurodiviye rekrutują, lecz trwonić tu czas wydaje się stratą.

Odrywam wzrok od plakatu i spieszymy dalej z Grzesznikami.''',
"3270": "Wymachujemy Chalice of Trickle-down",
"3271": '''Z daleka ktoś się zbliża.

"Zaraz, ten kielich..."

"No certo, słyszałem opowieści. Ktoś, kto pracuje ku redystrybucji bogactwa, choć nie nosi naszej barwy..."

"Trudna droga, towarzyszu... ta maszyna się przyda, weź."

Widocznie pomylił nas z kimś. Klepnął mnie w ramię i zostawił coś w moich dłoniach.''',
"3272": '''Z daleka dobiega rozpaczliwy głos.

"Przyłącz się do nas. Wspólnie rozbijemy to bezprawie."

Odzywa się inny głos.

"Ratujemy czas przed ich żałosną, nędzną śmiercią. To święty uczynek."

Inny głos mówi podekscytowany.

"Zostań fantomowym złodziejem. Fantomowym, rozumiesz? Sprawiedliwym złodziejem. Nie, raczej rozbójnikiem sprawiedliwości?"

...Może wykorzystamy tę sposobność, by ich przechytrzyć.''',
"3273": "Udajemy, że się przyłączamy.",
"3274": "Test z Przewagą Żądzy i Lenistwa. Sukces leczy PŻ wszystkich sojuszników.",
"3275": "Odmawiamy.",
"3276": '''"Odmowa...? Odrzuciliście naszą propozycję...?"

"Nie, wręcz lepiej. Jeszcze nie nadszedł czas, by nasza istota wyszła na jaw."

"Z początku i tak im nie wierzyłem!"

"Trzeba było być ostrożniejszym! Już usłyszeli nasz cel!"

Głosy zdają się chwilę kłócić między sobą, po czym postać w końcu podchodzi.

"Zapomnijcie o tej rozmowie. Widocznie złożyliśmy propozycję w pośpiechu, bez porozumienia nawet wśród nas."''',
"3277": '''Widziałem dwóch młodych Fixerów przytulonych do siebie na końcu dusznego zaułka, razem pochylonych nad magazynem.
Jeden z nich nosił długi płaszcz, szyty zdawało się na kogoś co najmniej dwukrotnie wyższego; urocza to scena — jak on gniotł te brzegi w desperackiej próbie, by wyglądały choć trochę pasująco.

"No co, wyglądać w miarę?"
"Wyglądać jak parodia tamtego Fixera, może. Ufaj mi, stary. Ubrania mogą niewiele; nawet w tym samym płaszczu, co <i>on</i>."
"Ck... Naprawdę? Mimo to, to chociaż podziała na nastawienie... Bo o co w Fixerach chodzi, jeśli nie o nastawienie...?"

Tamten Fixer zasmiały się sarkastycznie, po czym pochylił się ku nam i szepnął donośnie.

"Chłopaki, ale rad jestem widzieć prawdziwych Fixerów. Wy <i>jestecie</i> Fixerami, co? Przynajmniej wyglądacie jak trzeba. Pogadacie mu do rozumu? Biedak od 30 minut poprawia kołnierz na sto różnych sposobów."''',
"3278": "Doradzamy młodym Fixerom, co poprawić.",
"3279": "Test z Przewagą Lenistwa. Sukces daje podarunek E.G.O bez atrybutu.",
"3280": '"Ten płaszcz świetnie na tobie leży." (Kłamstwo)',
"3281": '''"Uh... Świetny płaszcz, stary."

"Mógłby mnie, no, oszukać. Leży... jak uszyta na miarę suknia."

Młody Fixer radośnie rozpromienił się od komplementów.

"No właśnie, co nie? Teraz patrzcie. Opoierzę broń na ramieniu tak beztrosko... i bum! Jak wygląda?"

... Wygląda jak małe dziecko desperacko usiłujące wyglądać jak postać z komiksu.

Gdy rozglądaliśmy się wle i wewi między jego usiłowaniem a Fixerem z okładki, powoli zaczęło do nas docierać, że różnica między nimi to nie tylko kwestia stroju; to poziom metafizyczny — kwestia "energii".

Wmuszeni przez chwilę przypatrywać się temu pokazowi mody jednego człowieka, Grzesznicy powoli tracili cierpliwość, aż niektórzy w końcu się odezwali.

"Gdybym miał pytać, młody panie— toż to usiłowanie sztuki 'cosplayu', zaiste? Hmm... Zaprawdę, przyznaję, pewnych różnic fizjologicznych nie da się odtworzyć; owszem, lecz radzę, abyś szukał płaszcza, co lepiej pasowałby do twej postury..."

"No pewnie, stary. Chodź tydzień w tym gowie, a zaraz zapiszą cię w magazynach. Tylko nie pytaj, w jakiej rubryce."

"... Jesteście wszyscy tacy marni."

Fixer fuknął i odszedł, ciągnąc za sobą długi płaszcz.

"*kaszlnięcie* Widzę, że szczera rozmowa... to też sposób. Przepraszam, że odebrałem wam czas."''',
"3282": '''Przyciągnięci tajemniczą, miło gorzką wonią, zatrzymujemy się pod szyldem "Dawn Office".

Gdy weszliśmy, starzec wylegiwał się na kanapie, czytając papiery, a młody Fixer w okularach ostrożnie stawiał przed nim parującą filiżankę herbaty.

"Hm... Przybyliście po kontrakt?"
"Ach, widzę, że przyciągnął was zapach. Ta herbata ma całkiem przyjemną won, nieprawdaż? Zaparzyliśmy na zapas, więc nie krępujcie się, weźcie filiżankę czy dwie."
"Niewystarczająco dla <i>wszystkich</i> tu obecnych, mistrzu..."

Fixer w okularach rzucił zmartwione spojrzenie na dzbanek.

"W takim razie oddam moją. Goście przecież najpierw."''',
"3283": "Przyjmujemy filiżankę ssanghwa-cha",
"3284": "Wybierz, by uleczyć PŻ i Poczytalność wszystkich sojuszników",
"3285": '''Ciepło rozchodzi się z dłoni otulających filiżankę.
Na gorycz na końcu języka twarz lekko się krzywi, lecz po jednym łyku w ustach zostaje delikatna słodycz.

Zanim odłożyliśmy filiżanki, ramiona — bez naszej wiedzy spięte — rozluźniły się nieco.

"Nic w tym złego, że żyje się goniąc; lecz w trakcie filiżanki herbaty pozwólcie sobie odpuścić napięcie i wypocząć."
"Każdy potrzebuje chwili na oddech, hm?"

Zgodnie z własną radą starzec ani razu nie dopytywał, co nas tu przywiodło, dopóki nie opróżniliśmy filiżanek.''',
"3286": "Uczymy się parować własne ssanghwa-cha",
"3287": "Test z Przewagą Gniewu. Sukces daje podarunek E.G.O Kłucia.",
"3288": '''Na końcu ciemnego przejścia rycerz samotnie strzeże miejsca obok miecza świecącego na niebiesko.

Gdy podchodzimy, rycerz milcząco ogląda nasze rany, po czym wyciąga rękę.

"Więc... wciąż jest coś, co warto chronić."

Bezdenny smutek osiada na wyciągniętej dłoni, a na czubku unoszącego się obok miecza — bezkresna rozpacz.''',
"3289": "Przyjmujemy błogosławieństwo.",
"3290": "Test z Przewagą Dumy. Sukces daje podarunek E.G.O bez atrybutu.",
"3291": "Odmawiamy błogosławieństwa.",
"3292": '''Ofiarujemy Sword Sharpened with Tears.
<size=75%><color=#a16a3b>Wybór odblokowany z podarkiem E.G.O "Sword Sharpened with Tears"</color></size>''',
"3293": "Wybierz, by zdobyć podarunek E.G.O Tonienia",
"3294": '''"Ten miecz..."

Rycerz kładzie rękę na ostrzu, które ofiarowujemy. Z jej oka spływa kropla zimnej, czarnej łzy i wsiąka w klingę.

"Miecz... skuty i naostrzony z przysiąg, których nie zdołano dotrzymać..."
"Zostaje mi tylko ta pusta duma... lecz weźcie ją..."

Przyjmujemy miecz od Rycerza. Bezkresna rozpacz pełznie po ramieniu, które go trzyma.''',
"3295": '''Nad eleganckimi, staroświeckimi drzwiami wisi szyld "Wedge Office".

Ostrożnie pukamy; drzwi otwierają dwie drobne Fixerki.

"Przybyliście, by dać nam kontrakt?"
"Czy to sposób, by zwracać się do gościa? Powinno być kulturalniej."
"No zaczynajcie. To co mam powiedzieć?"
"<i>Czy mogę zapytać</i>, czy przybywacie </i>zlecić</i> kontrakt?"
"... Co w tym miałoby być bardziej 'kulturalne'?"
"Nazywa się to 'tonem profesjonalnym'. Jak można być tak ślepym?"

Gdy dwie Fixerki, wyglądające jak bliźniaczki, sprzeczkają się między sobą, z tylnego pokoju wychodzi mężczyzna w schludnym czarnym płaszczu, by nas powitać.

"Nie sądzę, byśmy się znali. Nie wyglądacie na klientów z zleceniem... Szukacie pracy?"''',
"3297": "Pytamy, czy możemy z nimi pracować.",
"3298": "Wybierz, by zdobyć podarunek E.G.O Kłucia",
"3299": '''"Chcecie z nami pracować, raczej."

Przypatruje się nam przez chwilę, po czym powoli kręci głową.

"Na zewnątrz... zmysł bojowy całkiem przyzwoity... ale nie sposób ocenić, jak u was z panowaniem sytuacji."

"Wątpię, byście potrafili teraz działać z nami w jednym rytmie."

"Lecz w naszym siostrzanym Biurze sprawa mogłaby wyglądać inaczej."

Wyciąga z szuflady biurka biały krawat i wręcza nam go.

"Zabierzcie to do Dawn Office. Oni cenią zmysł bojowy bardziej niż my."

Wstaje i odprowadza nas razem z dwójką Fixerów.

"Może kiedyś jeszcze się spotkamy."''',
"3300": "Twierdzimy, że jesteśmy nowymi rekrutami z ich siostrzanego Biura",
"3301": '''Ogląda nas po kolei, po czym pyta z nutą podejrzeń.

"Które to siostrzane Biuro, mówicie?"

Gdy się wahamy, jego spojrzenie robi się coraz bardziej podejrzliwe. Wtem...

"T-to Dawn Office!"

"O? Salvador nie wspominał o przyjmowaniu nowych rekrutów."

"Za-zaiste, to— ee..."

Zaskoczeni pytaniem miotaliśmy się, desperacko składając to, co wiedzieliśmy, by uchodzić za nowicjuszy Dawn Office.

"... Rozumiem. Chyba pojąłem."

Wstaje, bierze z wieszaka czarny kapelusz i wręcza nam go.

"Najwyraźniej solidnie odrobiliście lekcję o Biurach Fixerów."

"Ale rada: następnym razem, gdy ktoś zapyta, nie rozpisujcie się aż tak. Tylko wzbudzacie podejrzenia."

"Mówię wam, ledwo powstrzymywałem śmiech."

"Kłamstwa też wymagają treningu, wiecie."

Wzięliśmy kapelusz i wyszli. Ledwie drzwi się zatrzaśnęły, w środku wybuchnął śmiech.''',
"3302": '''Przed okienkiem w zaułku dwie Fixerki o wyraźnie różnym wzroście kłócą się z pracownikiem punktu przyjęć.

"Przecież cięcie było czyste. Odebraliśmy głowę, gdy cała sytuacja się wyjaśniła."

"Drogi panie, czy naprawdę myślicie, że płacilibyśmy za tak drogie opakowanie stazy, by popełnić oszustwo ubezpieczeniowe?"

"Zgodnie z polisą musicie wrócić i odzyskać także tułów, nim zdołamy pomóc—"

"No dawaj. Przecież to nie żarty."

Niższa Fixerka trzyma głos nisko, lecz jej słowa ostro wgryzają się w urzędnika ubezpieczeniowego.

"Jestem tu tylko pracownikiem. Muszę trzymać się warunków waszej polisy."

"To trzymaj się ich. Jaki problem? Naprawdę mnie denerwujesz."

...Wygląda na to, że to spór o odszkodowanie ubezpieczeniowe.

Jak mamy postąpić?''',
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
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_33.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
