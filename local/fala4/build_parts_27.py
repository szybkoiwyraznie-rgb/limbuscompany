# -*- coding: utf-8 -*-
# fala4 parts_27: AbEvents seq 2620-2714. AbEvents_Mirror: koń jabłka/lasso, rozkazy śmierci/życia, kopiec życzeń, wróżka z parasolem, latarnia po rozmowie o pracę, strzelec bez głowy, kroplówki, lekarze, młot i kolba, czepialski poła, pusta dłoń, gliniane laleczki i tarcza, telepol, płomień ogniska. AbEvents_Mirror3: kaczka/królik, tory i rzeczy, kości szepczące, oddech, bandaże/łańcuchy, uściski i samotność, lampa fluorescencyjna, marzenie o łące, portret bez pana, modlitwa i posąg, dokument sali 409, dzwon. Mirror4: Aeng-du i Kurokumo Clan.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_27.txt"
OUT = ROOT / "fala4" / "parts_27.json"

RAW = {
"2620": '''Kiedy wskazuję całkiem losowy, niewłaściwy kierunek, istota podchodzi i wyrasta nade mną.
Zamiast głowy ma jedynie różę bez oczu, a jednak... czuję jej przenikliwe spojrzenie.

"Takiej opowieści pragniesz? Wtedy mam nadzieję, że masz w sobie dość, by ponosić odpowiedzialność za własne słowa."
"Jeśli w swojej wędrówce napotkasz jabłko, kazuję ci związać je tą lasso."

Istota rzuciła nam lasso i galopem odjechała na wielkim koniu z pnączy we wskazaną stronę.
Dopiero gdy wygasł odgłos galopujących kopyt, jabłko nieśmiało wyjrzało zza mojej nogi, dygocząc.

"C-czy nie da się pozbyć tej lasso? Proszę... boję się."

Jabłko błagało, lecz niektórzy Grzesznicy byli przeciwni.
Lasso może się przydać.
Odrzuciłem prośbę jabłka, owinąłem lasso na ramieniu i ruszyłem naprzód.''',
"2621": "Kto wyda rozkaz?",
"2622": '''Rozkazuję mu śmierć.

"...Rozkaz został pojęty. Jednakże-"

"W twoim głosie nie widzę żadnego celu. Mówisz, nie wiedząc, po co rozkaz ma zostać wydany."

"Zostaniesz ukarany za wydawanie rozkazów pozbawionych znaczenia."

Nim padło choć słowo, dłoń na jego ogonie rusza ku mnie.''',
"2623": '''Rozkazuję mu śmierć.

"...Rozkaz został pojęty. Wykryto w twoim głosie głęboki cel."

"Rozkaz zostanie wykonany."

Odpowiedziawszy krótko, zniknęło gdzieś bez śladu.

Niebawem z daleka dobiegł ogromny huk.

...Wtedy ciało zrobiło się lżejsze i napełniło siłą.''',
"2624": '''Rozkazuję mu życie.

"...Rozkaz został pojęty. Jednakże-"

"W twoim głosie nie widzę żadnego celu. Mówisz, nie wiedząc, po co rozkaz ma zostać wydany."

"Zostaniesz ukarany za wydawanie rozkazów pozbawionych znaczenia."

Zabrało zebrane dotąd świecące rzeczy.''',
"2625": '''Rozkazuję mu życie.

"...Rozkaz został pojęty. Wykryto w twoim głosie głęboki cel."

"Rozkaz zostanie wykonany."

Odpowiedziawszy krótko, zniknęło gdzieś bez śladu.

Niebawem rozległy się żywe kroki.

Gdy przebiegały nad głową, z góry spadła świecąca rzecz.

...Czyżby ich podziękowanie?''',
"2626": '''Nie wydałem mu żadnego rozkazu.

"Nikt nie może obyć się bez wydawania rozkazów."

Widząc, jak groźnie miaruje ogonem, pośpiesznie zamachaliśmy dłońmi i sypnęliśmy wymówkę.

"Na dodatek popełniłeś zbrodnię zaniedbania wydawania rozkazów nawet samemu sobie."

"Zbrodnia zaniedbania tego obowiązku zostanie należycie ukarana."

Improwizowana wymówka nie zdołała ostać się, a ogon zamachał w naszą stronę szerokim łukiem.''',
"2627": '''Nie wydałem mu żadnego rozkazu.

"Nikt nie może obyć się bez wydawania rozkazów."

Widząc, jak groźnie miaruje ogonem, pośpiesznie zamachaliśmy dłońmi i sypnęliśmy wymówkę.

"...Rozkaz został pojęty. Już wiem, co miałeś na myśli."

Czy coś, co powiedzieliśmy, poruszyło je?

"Rozkaz zostanie wykonany."

Zostawiło przed nami tajemniczy przedmiot, po czym odeszło.''',
"2628": "Kto położy kamień?",
"2629": '''By złożyć swoje życzenie na niezliczonych innych...

Dłoń musiała być lżejsza i bardziej roztropna.

Jeden kamień spada na ziemię, a wkrótce zaczynają się sypać kolejne.

Cena za zburzenie wieży nie będzie licha.''',
"2630": '''Czy złożono je z żarliwością?

Wtedy życzenie może się spełnić.''',
"2631": "Kto zburzy kamienny kopiec?",
"2632": '''Kamienie w oka mgnieniu zawaliły się, sypiąc się na dół.

Próbowałeś uchylić się od ich uderzenia, lecz nic z tego — przygniótł cię ich ciężar.

I to ty stałeś się tym, kto jest teraz uwięziony w kamiennym kopcu.''',
"2633": '''Wśród gruzów zawalonego kopca dostrzegasz coś zakopanego.

Nigdy być może nie dowiemy się, czemu musiało być pogrzebane tak skrycie.''',
"2634": '''\'O rety... Rozpieszczają je...\'

Wysoka wróżka pędzi ku nam w wesołych podskokach, wciąż trzymając parasol.

Odsłania ukryte ramię poplamione krwią. Pędzi w popłochu, a wydłużone ramię rozciąga się ku nam, próbując pochwycić nas za kark.''',
"2635": '''Odrzuciwszy propozycję, ruszyliśmy dalej w deszczu.

W pędzie zauważyłeś, że coś ściskasz w dłoni.

Być może to szczęście odmowy wejścia pod tamten parasol.''',
"2636": "Kto ją pocieszy?",
"2637": '''{0} przesłuchuje Anomalię, sugerując, że być może po prostu za mało zrobiła, by przygotować się do rozmowy o pracę.
Ja pośpiesznie próbowałem dodać, że liczy się przede wszystkim wola zdania...
... lecz Anomalia już opuszcza wzrok, skruszona brutalnie racjonalną radą {0}.

\'Teraz nie chcę słuchać rad.\'
\'Nie, właściwie to nie sądzę, by twoja rada miała mnie dziś czy później pocieszyć.\'

Latarnia uliczna gaśnie, a przestrzeń wypełnia cień.
Obecności Anomalii już nie czuć.''',
"2638": '''{0} pociesza Anomalię, zapewniając, że następnym razem jej się uda.
Ja pośpiesznie dodaję, że liczy się przede wszystkim wola zdania...
... a nawet jeśli znów się nie uda, zawsze znajdzie się inna droga.

\'Dzielisz tak miłe słowa z nieznajomą.\'
\'Tak. Spróbuję jeszcze raz i tym razem mi się uda.\'
\'A jeśli nie... gdy będę dalej żyć, to pewnie kiedyś natknę się na inną sposobność. Inną drogę.\'
\'Dziękuję.\'

Motyle miatają się wokół nas, ustawiają w sznur, po czym podążają za cieniem {0}.''',
"2639": '''\'Skoro milczysz...\'

\'To znaczy, że pamiętasz i będziesz pamiętać dalej.\'

\'Wyświadczę ci przysługę.\'

\'Tacy, których kochasz, zapamiętają cię jako kolejną ofiarę, która straciła głowę.\'

To wciąż pole bitwy;

Strzelec z wprawą nabija pociski.''',
"2640": '''\'Dobrze, niech święto trwa dalej.\'

Tajemnicze święto szaleło na polu bitwy, gdzie deszczują pociski.

Po chwili patrzenia wymknąłeś się stąd, zabierając leżące na ziemi zapasy medyczne.

Głosy strzałów trwały, aż opuściłeś to miejsce.''',
"2641": '''Linie kroplówki były zbyt poplątane, by dało się je rozplątać.

Rozgrzebując się w węzłach, czujesz kłucie w dłoni.

Spoglądasz w dół i widzisz, że jedna z igieł tkwi w grzbiecie dłoni.

Błyskawicznie ją wyciągasz, lecz z niewiadomych przyczyn kręci ci się w głowie.''',
"2642": '''Ciało zostało oswobodzone od linii kroplówki.

Gdy czerwona linia została wyciągnięta, ciało odzyskało wigor, jakby zdjęto z niego klątwę.

Może kroplówka nie dostarczała mu pokarmu, lecz wysysała go.''',
"2643": '''Nawet najbardziej zręczny lekarz nie sprawi, że każda operacja zakończy się sukcesem.

Tak więc porażka jest naturalna, nawet gdy lekarzy jest wielu.

Co tu począć?

Trzeba jak zawsze znieść ból i wracać kulawym krokiem.''',
"2644": '''\'Zostanie najnowszym pacjentem naszego szpitala.\'

\'To mały ogród i przystań.\'

\'Zaprzyjaźni się z pozostałymi pacjentami.\'

\'Nie będzie bolało; środków znieczulających mamy pod dostatkiem.\'

Nabawiliśmy się po drodze wielu ran, wielkich i małych.

Czy dotyczą ciała, czy umysłu — rany wymagają opatrzenia na czas.

Jeśli pozwolimy im wróść w bliznę, nie zejdą na pewno.''',
"2645": '''Niestety, krwi wylano więcej, niż się spodziewano.

Upadasz na podłogę, jakbyś to ty stał się młotem.

Nasycony ciężarem krwi, łeb podnosi się z podłogi i znów wycelowuje w sufit.''',
"2646": '''Kolba na plecach napełnia się czerwienią.

Nasycony ciężarem krwi, łeb podnosi się z podłogi i znów wycelowuje w sufit.''',
"2647": '''Myśleliśmy, że już go odrwaliśmy, lecz naprzód nie zdołaliśmy ruszyć.

Widząc, jak do samego końca czepia się poł okrycia, czujesz opadnięcie sił, związany przerażającą zawziętością.''',
"2648": '''Próba lekkiego zdjęcia jej to niczym strzepnięcie kurzu

Zniewaga dla chciwości, która nie chciała osłabnąć nawet po wciśnięciu w nią głowy.

Nie pozostało nic innego, jak patrzeć, jak sięga dłoń.''',
"2649": "Kto je przytuli?",
"2650": '''Zaniedbano podobno podstawową grzeczność: otarcie potu z dłoni, zanim wyciągnie się ją na uścisęk.

Twoja dłoń się wyślizgnęła, a opróżniony chwyt wygina się, jakby szukał kolejnej lewej dłoni.

Lecz już nie próbuje bezładnie łapać rzeczy; sama próba najwyraźniej nasyciła jego głód.''',
"2651": '''Przytulić to objąć drugiego.

Palce, które wyciągały się, by łapać rzeczy, po raz pierwszy splotły się z czyimiś przydatkami.

W cicho splecionych palcach tliło się ciepło krwi, która zaczynała krążyć.

I tak sztywna chciwość puściła.''',
"2652": '''{0} mija gliniane laleczki i staje przed istotą.

Grzesznik podnosi klocek i próbuje wpiąć go w szparę, lecz forma istoty zmieniła się zbyt bardzo. Nie ma już miejsca na klocek.
Klik. Klik.
Ledwo słyszalny odgłos robi się coraz wyraźniejszy.
To dźwięk zazębiających się, obracających się klocków.
{0} niepewnie podnosi wzrok na groźno narastający łoskot.
Tarcza ma już barwę ciemną i gęstą jak nocne niebo, iskrząc światłem.

{0} szybko usiłuje wycofać się z tej złowrogiej przemiany, przełykając ślinę ze strachu...
lecz wszystkie gliniane laleczki w tępych, hipnotycznych ruchach chwytają {0}, więżąc Grzesznika na miejscu.
Dopiero otrząsnąwszy się z nich wszystkich, {0} zdołał wreszcie umknąć w bezpieczne miejsce.''',
"2653": '''{0} mija gliniane laleczki i staje przed istotą.

Grzesznik podnosi klocek i próbuje wpiąć go w szparę, lecz forma istoty zmieniła się zbyt bardzo. Nie ma już miejsca na klocek.
Klik. Klik.
Ledwo słyszalny odgłos robi się coraz wyraźniejszy.
To dźwięk zazębiających się, obracających się klocków.
{0} niepewnie podnosi wzrok na groźno narastający łoskot.
Tarcza ma już barwę ciemną i gęstą jak nocne niebo, iskrząc światłem.

{0} szybko wycofuje się z tej złowrogiej przemiany, przełykając ślinę ze strachu.''',
"2654": "Kto ma wyrwać telepola?",
"2655": '''{0} wyrwał najmniejszy telepol.

Dobiega cichy, ostrzegawczy warkot; iskra śmiga w górę po telepolu.

{0} błyskawicznie upuścił telepol, lecz było za późno.

{0} wraca pustymi rękami, przysmażony gromem.''',
"2656": '''{0} wyrwał najmniejszy telepol.

Dobiega cichy, ostrzegawczy warkot, ale na tym koniec.

Może ten stopień wtargnięcia był do zniesienia.

Ulżeni opuszczamy miejsce, wciąż pełne piorunów.''',
"2657": "Kto zdejmie kocioł z ognia?",
"2658": '''{0} chwycił kocioł i zdjął go z ognia...

... lecz potknął się o wystający kamień, oblewając pozostałych Grzeszników gorącym gulaszem.

\'O-o nie, wszystko w porządku? Musiało być bardzo gorące.\'
\'Mimo wszystko dziękuję. Zachowajcie kocioł...\'

Płomień ogniska podziękował nam, choć trochę z przeprosinami.''',
"2659": '''{0} chwycił kocioł i zdjął go z ognia.

Dłoń lekko się poparzyła, ale nic poważnego.

\'Dziękuję. Zachowajcie kocioł.\'

Płomień ogniska podziękował nam.''',
"2660": "Kto odpowie na pytanie?",
"2661": "Odpowiedzi zabrakło pewności. Królik, którego brałeś za kaczkę, umknął.",
"2662": "To kaczka. Zmęczony, przygnębiony dziób kaczki widać tu doskonale.",
"2663": "Odpowiedzi zabrakło pewności. Kaczka, którą brałeś za królika, umknęła.",
"2664": "To królik. Długie uszy niewątpliwie świadczą, że to królik.",
"2665": '''\'Tak.\'

\'Tak trudno.\'

Rzeczy przywiązane do torów zaczynają przytakiwać.

\'Milczcie!\'

\'To wy same przywiązałyście się do mnie!\'

\'Nie, to ty mnie pociągnęłaś!\'

Rzeczy związane i rzecz związująca wszczynają sprzeczkę.

Nie ma nadziei na pojednanie.''',
"2666": '''\'Naprawdę?\'

\'Co począć? Będziemy obracać się razem po torze, który ciągnie się przez tysiące lat świetlnych.\'

\'Jeśli żal ci ich...\'

\'A jeśli ja też jedynie kreguję po czyimś torze...\'

\'To pewnie wszyscy jesteśmy żałosnymi rzeczami.\x27''',
"2667": '''\'Czekaj... zbyt wiele hałasu... tyle gwaru...\'

\'Wszyscy, milczcie, przestańcie przywiązywać się do mnie\'

Lecz tory wokół istoty rosły i rosły, aż jej głos zamilkł zupełnie.''',
"2668": '''\'Tak. Chciałam być lżejsza.\'

\'Lecz spójrz na to.\'

\'Przez te rzeczy, które same przywiązały się do mnie, wciąż rozdymam się dalej.\'

\'A więc... ulżysz mi trochę tego ciężaru?\x27''',
"2669": "Kto wystąpi?",
"2670": "Największych starań dokonałeś, by odnaleźć źródło tamtego dźwięku, lecz nic z tego. Wszystkie ciała i skóry zwietrzały w piaskach czasu, a pozostały jedynie nieodróżnialne kości. Lecz głos bezcielesny trwa wciąż.",
"2671": "Wśród stosu innych kości znajdujesz szkielet. To może być ten, który próbuje do ciebie dotrzeć. Nie wiadomo, czy to właściwy szkielet. Być może przypisałeś znaczenie czemuś, co jest jedynie kupą kości.",
"2672": "Zignoruj głos. Idź dalej.",
"2673": '''Oddalając się od głosu, {0} zauważa coś pod stopami.
Spojrzanie w dół odsłoniło, że otaczają nas liczne kopce kości.''',
"2674": '''Tylko pozbawiony znaczenia świst wiatru, prześlizgujący się między kośćmi.

Dźwięk pustki. Ten sam wiatr, który kiedyś przeplecie się między naszymi kośćmi, gdy tu spocniemy.''',
"2675": "Kto zbada inne kopce kości?",
"2676": '''{0} natrafia na kolejny odłamek kości, który zdaje się szeptać nam do uszu.
Wkrótce jednak zdajemy sobie sprawę, że szelest dobiega z każdego odłamku wokół nas.
Czy naprawdę do nas mówią, czy to tylko słuchowe złudzenie zrodzone ze złowrogiego lęku, który ogarnia to miejsce?

Popędzony tym nieprzyjemnym wrażeniem, {0} porzucił odłamek i śpiesznie oddalił się od kopców kości.''',
"2677": '''{0} natrafia na kolejny odłamek kości, który zdaje się szeptać nam do uszu.
Wkrótce jednak zdajemy sobie sprawę, że szelest dobiega z każdego odłamku wokół nas.
Czy naprawdę do nas mówią, czy to tylko słuchowe złudzenie zrodzone ze złowrogiego lęku, który ogarnia to miejsce?

Podnosimy jedną kość, lecz ona wleci za sobą spleciony sznur kości, przebijających, łamiących i oblepiających się nawzajem.
Splotiono je i potargało tak bardzo, że nie da się już rozpoznać, jakie kształty mogły mieć pierwotnie.''',
"2678": '''Dmuchanie powietrza w jego usta nie zdołało pomóc.

Niebawem rozległ się odgłos kaszlnięcia.

Może wyzwolenie jest już blisko.''',
"2679": '''Jeden oddech wystarczył w zupełności.

Po raz pierwszy w swoim istnieniu mogli wciągać i wydychać tyle powietrza, ile chcieli, bez bólu.

Każda żywa sekunda ich życia była bólem. Nikt nigdy tego nie zrozumie.''',
"2680": "Kto rozpozna tkaninę?",
"2681": '''Rany związane bandażami gniją powolutku; nic nie wskazuje na to, że się goją.

Służą jedynie schowaniu szkaradnych ran, nie ich leczeniu.''',
"2682": '''Bandaże, stworzone, by leczyć.

Lecz on wykrwawi się, ledwie bandaże zostaną rozwiązane.

By zachować swój kształt... musi pozostać związany.''',
"2683": '''Jednokrotnie się szarpnęło, po czym na zawsze zaprzestało ruchów.

Być może dlatego, że nazwałeś tkaninę łańcuchami. A może naprawdę były związane łańcuchami. Nigdy tego nikt się nie dowie.''',
"2684": '''Łańcuchy, stworzone, by więzić.

Będzie bez końca walczyć z łańcuchami, by zdobyć wolność.

By odzyskać swój autorytet. By wypowiedzieć słowa, które łańcuchy unieruchomiły.''',
"2685": '''Jego dłonie już uginają się od uścisków.

Twoja skromna oferta jednego uścisku nie znaczy dla tej istoty nic.''',
"2686": '''Uścisnąć dłoń... to podzielić się samotnością.

Dłoń nie była ani ciepła, ani miękka, lecz trzymałeś ją przez długi, długi czas.

Mając nadzieję, że ten drobny gest napełnił choć trochę jej dłonie, jej samotność.''',
"2687": '''Coś zostawiło na twojej dłoni ślady zadrapań.

Rany pozostawione przez samotność.

Zrodzone w ułamku chwili, lecz rana trwać będzie jeszcze długo.''',
"2688": '''Prawdziwym pragnieniem jego niezliczonych uścisków jest próżnota.

Więc nawet dłoń, która błaga o niekończący się strumień uścisków, musi nauczyć się czasem przepuszczać je obok siebie.

Bo wszyscy kiedyś wrócimy z niczym w dłoniach.''',
"2689": '''\'Nadal boisz się ciemności, prawda?\'

\'Wiem, że będzie ci brakowało powierzchni, na zawsze poza zasięgiem, gdy ta lampa fluorescencyjna zgaśnie\'

\'Wracaj więc, gdy będziesz gotowy.\x27''',
"2690": '''\'W takim razie proszę, rozświetlaj nam drogę.\'

\'Gdy światło lampy zgaśnie, gdy nie zostanie nic prócz zupełnej ciemności...\'

\'... wtedy będziemy wiedzieć, że jesteśmy we właściwym miejscu.\'

\'Istnieją światła, które widać tylko wtedy, gdy nie ma żadnego innego światła.\'

\'Tam zobaczysz barwę. Barwę wszystkiego, co kiedyś porzucono, zmieszaną w jedno.\x27''',
"2691": '''Światło fluorescencyjne wciąż mruga słabo.

\'To w porządku. Tam, dokąd zmierzamy...\'

\'Nie potrzebujemy żadnego światła.\x27''',
"2692": '''\'Pamiętam. Zawsze chciałam pędzić przez bujną łąkę w ciepłym słońcu.\'

\'Przepłynąć bezkresny ocean, który widziałam tylko na obrazkach.\'

\'To było moje marzenie.\'

\'Jedyne moje marzenie.\'

\'A teraz, gdy kiedyś wspomnisz sen, w którym pragnąłeś zabłysnąć, choćby słabym skrawkiem światła...\x27''',
"2693": '''\'To niemożliwe.\'

\'Nie patrzcie na upływające lata, proszę, skupcie się na obrazie.\'

\'Na twarzy mego pana, który musiał przechodzić przez tyle.\'

Musiałeś siedzieć tam i wpatrywać się w obraz przez dłuższą chwilę.''',
"2694": '''\'Rozumiem.\'

\'Jeśli mego pana nie ma już ani na obrazie, ani we wspomnieniach... co mam począć?\'

\'Co jeśli... pewnego dnia... zacznę wątpić, czy w ogóle miałem pana...\'

W korytarzu pozostał teraz jedynie obraz bez pana.''',
"2695": '''\'Jeśli naprawdę widzicie oblicze mego pana... to nie taką minę byście przybierali.\'

\'Te obojętne, pozbawione życia oczy to nie spojrzenie tego, kto ujrzał twarz mego pana.\'

W mgnieniu oka staliśmy się nieproszonymi gośćmi i zostaliśmy wypędzeni z rezydencji.''',
"2696": '''\'Czyż oblicze mego pana nie pełne jest godności? Oczy głębokie. Spojrzenie szlachetne.\'

\'Dziękuję. Zaczynam sobie przypominać. Oblicze mego pana, odbite w waszych własnych oczach.\x27''',
"2697": '''\'Och...\'

{0} ruszył prosto ku istocie, by otrząsnąć obraz z kurzu.

\'Zabraniam bezczelnie i bezdusznie kłaść ręce na portrecie mego pana!\'

Może zbyt rzecko podeszliśmy do sprawy.
Istota zaszczytała na nas, że jesteśmy \'nieuczciwymi, hałaśliwymi gośćmi\', i wyrzuciła nas z rezydencji.''',
"2698": '''\'Och...\'

{0} zaproponował, że przetrze obraz z kurzu.
Istota przestraszona cofnęła się...
... lecz Grzesznik mimo to sięgnął i delikatnie otrzepał portret, dopóki jego powierzchnia nie lśniła czystością.

\'Skoro portret jest już czysty, na pewno dobrze go widać.\'
\'Dziękuję. Mój pan... też się ucieszy.\x27''',
"2699": "To, że kłaniasz głowę i zamykasz oczy, nie znaczy jeszcze, że się modlisz.",
"2700": "Kłaniasz głowę i modlisz się. Słyszysz dźwięk trąb. Lecz nie podnosisz wzroku, jedynie wsłuchując się w dźwięk. Bo modlitwa właśnie taka powinna być.",
"2701": "Na posągu pojawia się wielkie pęknięcie. Zaczyna drżeć złowrogo. Nie pozostaje nic innego, niż przyjąć to, co nadejdzie.",
"2702": "Jego półprzezroczyste ramiona i głowa znikają. Z pustki sączy się ciemnoczerwona krew. Jej powolny, ołowiany upływ nie różni się od czyichś łez.",
"2703": "Kto podejmie wyzwanie?",
"2704": '''Próbujesz powiedzieć prawdę, lecz postać ci nie wierzy.

\'Nie kłam mi. Pacjent z sali 409 to...!\'

Postać nie zdoła powstrzymać emocji; zaczyna szamotać się, niszcząc wszystko wokół siebie.''',
"2705": '''Powiedz prawdę.

Odpowiadasz: dokument mówi, że tajemnicę pacjenta z sali 409 trzeba strzec.

\'Wiedziałem...!\'

\'Lecz ten pacjent...\'

\'AAAAAARGHHHHH!\x27''',
"2706": "Postać gniecie papier i tupnie gdzieś precz.",
"2707": '''\'Wiedziałem.\'

\'Skłamali mnie...\'

\'Te ścierwa skłamały mi!!!\x27''',
"2708": '''Mocno go przytrzymałeś. Może za mocno; nigdy więcej nie utraci równowagi.

I nigdy więcej nie będzie kołysał się tam i z powrotem.

Dzwon już nie bije.

Pozostały tylko koła zębate i zębatki.''',
"2709": '''Wyciągasz dłoń i przytrzymujesz go, nim zawróci.

Dzwon odbija ledwie słyszalnie.

Głuchy i słaby dźwięk.

Choć nie odbija się już z dawną siłą, wciąż kołysze się tam i z powrotem.''',
"2710": '''Zepchnąłeś dzwon za daleko. Przechyla się i pada na ziemię z ciężkim łoskotem.

Nie da się już postawić go na nogi.

Jego dawna rola, raz utracona, nigdy nie wróci.''',
"2711": '''Naciskasz go dalej, tak że dzwon niemal dotyka ziemi.

Lecz nie pada.

Zamiast tego odbija się mocniej niż kiedykolwiek i bije głośno. Głośniej niż jakikolwiek dzwon, jaki kiedykolwiek słyszałeś.''',
"2712": "Kto wyjdzie na przód?",
"2713": '''"Cholera..."

"Co się, u licha, stało?! Myślałem, że przegoniliśmy ich wszystkich!"

Po morderczej walce {0} i Aeng-du zdołali powalić lub przegonić ludzi Kurokumo Clan. Lecz...

"... Ach."

Być może Aeng-du nie wyzdrowiała jeszcze do końca. W wyniku starcia poniosła pewne obrażenia.

{0} również zdaje się dostał kilka ciosów, osłaniając ranną Aeng-du.

"Przepraszam..."

Aeng-du wymamrotała przez zaciśnięte zęby. W jej głosie brzmiała szczypta wstydu.''',
"2714": '''"Cholera..."

"Co się, u licha, stało?! Myślałem, że przegoniliśmy ich wszystkich!"

Po morderczej walce {0} i Aeng-du zdołali powalić lub przegonić ludzi Kurokumo Clan.

"... Dziękuję. Cieszę się, że mogliśmy im trochę pomóc."''',
"2715": "Czarna Księga Wybór - Uratuj mieszkańców.",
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
print(f"parts_27.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
