# -*- coding: utf-8 -*-
# fala4 parts_44: AbEvents seq 4270-4367 bez 4315/4351. Mirror4: karczma debata o mieczu, tancerka we mgle, podróżnicy S Corp., błękitne litery, fabryka zegarków, pobór podatków T Corp., ulice T Corp., Yurodiviye, Time Ripper; Mirror6: maszyna z monetą, karnawał, karuzela, dysząca anomalnia, krwawy kwiat; Mirror7: przeklęty miecz, urządzenie przedpłaty czasu T Corp., nagranie Lobotomy Corporation.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_44.txt"
OUT = ROOT / "fala4" / "parts_44.json"

RAW = {
"4270": '''„Kolejny dzień, kolejny napad w Mieście.”

Jeden z Grzeszników wzdycha z westchnieniem.

„……”

Aeng-du stoi z błagalnym spojrzeniem, byśmy coś zrobili, ale w końcu nie wychodzi naprzód.

Jeśli mamy przetrwać nadchodzące zmagania i zmierzyć się z Bamboo-hatted Kim, który czeka na końcu tej ścieżki...

... lepiej unikać walk ponad potrzebę.

Z niezłym posmakiem w ustach omijamy zajście.''',
"4271": '''„To chyba karczma...”

Bar czy oberża tętni życiem, goście wesoło szturchają się słowami. Wszyscy zdają się w świetnym humorze.

Trójka wśród gapiów przekomarza się wyjątkowo ostrygiście, wskazując sobie palcami.

„Nie, NIE! Nie rozumiem, czego tu w ogóle się spierać! Klinga to oręż stworzony do cięcia, i «słusznie» posługiwać się nią, ciąć nią.”

„Nie znasz się! Dźgnąć jeden punkt z całej siły, a przeciwnik padnie na pewno!”

„... Oboje się mylicie. Z niedbałych cięć i pchnięć przeciwnik co najwyżej się wkurzy. I tak podniesie się na nogi!”

„Złać mu czaszkę tępym końcem — jelec albo pochwa — i powalić na dobre! Odbierać mu przytomność, by się nie podniósł!”

Trójka zdawała się toczyć poważny wywód, więc stanęliśmy posłuchać sporu...

Nagle odwrócili się w naszą stronę i zawołali nas.

„Wy tam! Z daleka widać, że umiecie obchodzić się z orężem!”

„Odpowiedzcie. Co jest najskuteczniejszym cięciem mieczem!”

„Naturalnie cięcie najsprawniej posługuje się klingą?”

Co na to odpowiedzieć?''',
"4272": "Zardzewiały Jelec — wybór",
"4273": "Zgadza się. Cięcie to właściwa droga dla klingi.",
"4274": "Test z Przewagą Żądzy i Dumy. Sukces daje podarunek E.G.O Cięcia.",
"4275": "Nieprawda. Cięcie, Kłucie i Obuchowe — każde ma swoje zastosowanie.",
"4276": '''„Hm.”

Trójka nagle robi się dobitnie skrępowana.

„To właściwa odpowiedź, nieprawdaż?”

„To z pewnością podręcznikowa odpowiedź.”

„Nie tak, byśmy nie znali właściwej odpowiedzi...”

Odsączają po kolei połyk z powściągliwością w kubkach.

„A co, myślisz, że siadamy tu i gadamy o orężu jak generałowie szykujący się do wojny?”

„To po prostu wesoły temat do kłótni przy trunkach. Cóż za sposób na zabicie nastroju tak nudną odpowiedzią...”

„Bah, dość. Droga wolna, skoro tak!”

Odwrócili się do nas plecami i wrócili do picia, najwyraźniej tracąc zainteresowanie...''',
"4277": '''„Coś tu dziwnego... ta mgła...”

Nie wiadomo od kiedy, ale gęsta warstwa mgły opadła wokół nas.

„Słyszałem opowieść o takiej nocnej przechadzce. W niej nieuważny wędrowiec bezmyślnie błądzi w gęstniejącą mgłę i staje przed czymś spoza tego świata—”

„AAARGH! Przestań, przestań!”

Kiedy Grzesznicy zaczęli głośno przekomarzać się ze sobą, dostrzegłem, że w pełzającym rzedzie coś mglanego stoi nam na drodze.

„Czy ono... tańczy?”

Tajemnicze coś, ubrane na biało, tanecznie wirowało przed nami z wielką klingą w dłoni.

Gdy spotkało moim wzrokiem... znaczy, gdy mi się tak zdawało...

... W mej dłoni niepostrzeżenie wylądowała klinga w starej pochwce.

Co mam z nią zrobić?''',
"4278": "Połamana i Złamana Klinga — wybór",
"4279": "Przyjmę postawę, jak do dobycia miecza.",
"4280": "Wyjmę klingę z pochwy i opuszczę ją przy boku.",
"4281": "Test z Przewagą Dumy i Gniewu. Sukces daje podarunek E.G.O Poise.",
"4282": "Zostawmy klingę, uciekajmy.",
"4283": '''To nie jest Zniekształcenie, z którym mamy się uporać, a firma nie nakazała z nim walczyć.

Z nieznanym zawsze lepiej unikać walki, jeśli nie jest konieczna.

Rzuciłem klingę na ziemię i oddaliłem się z Grzesznikami w inne miejsce.

... Chichot płaczliwy zdawał się iść za mną przez całą drogę.''',
"4284": '''Wzdłuż kamiennej płoty dobiegają głosy dwóch wędrowców. Oboje noszą przy boku klingi.

„Żal mi tu ludzi...”

„Cóż, decyzja Skrzydła jest dla jego piór ostateczna. Mało mogą zrobić.”

Ubiór jednego z nich wyraźnie odstaje — może to nie stąd.

„Jednak to, że pozwolili Kurokumo Clan wejść tak głęboko, to już przesada.”

„Skrzydło zajęte jest innym: furkotaniem skrzydeł. Reszta staje się nieistotna.”

Brzmi jak rozmowa o obecnym S Corp.

„Kolejni obcy. Jak wygodnie.”

Para zatrzymuje się i odwraca do nas twarze.

„Kurokumo Clan... nie. Nie nosicie ich szat. Nie wyglądacie też na chłopów łaknących zysku w chaosie Zaułków...”

„No cóż. Co wy, obcy, sądzicie o obecnym klimacie?”

Co na to odpowiedzieć?''',
"4285": "Czerwony Kit — wybór",
"4286": "To Miasto. Tak właśnie kończą się drobne rybki wciągnięte w wielkie konflikty.",
"4287": "Test z Przewagą Smutku i Dumy. Sukces daje podarunek E.G.O Cięcia.",
"4288": "Nie mam zdania w tej sprawie. Szkoda jednak, że tak jest.",
"4289": '''„Szkoda, mówisz...”

Mężczyzna z klingą krzyżuje ramiona i głęboko wzdycha.

„No dobrze, można i tak patrzeć. Myśli powinny pozostać wolne, to pewne.”

„Jednak jeśli nie masz zdania, miej świadomość, że litość może być w sobie grzechem.”

Para odchodzi. Oboje mają ponurą minę.''',
"4290": '''Migoczące błękitne litery unoszą się przed tobą.

Układ tych podobnych słów tak się plącze, że trudno pojąć, co chcą powiedzieć.

Powiedzieć, że to, co słuszne, jest słuszne, a to, co złe, jest złe, nie jest słuszne,

lecz nie znaczy to, że powiedzieć, iż to, co złe, jest słuszne, a to, co słuszne, jest złe, jest złe.

Powiedzieć, że to, co złe, jest słuszne, a to, co słuszne, jest złe, nie jest złe,

a powiedzieć, że to, co słuszne, jest słuszne, a to, co złe, jest złe, znaczy w istocie, że to złe jest słuszne.

... Czy chce mojej oceny tych słów?

O czym ono w ogóle mówi?''',
"4291": "Słomkowy Kapelusz i Poza — wybór",
"4292": "Co jest «słuszne», a co «złe»... czy naprawdę aż tak ważne, by to rozstrzygać? Mówimy, że ważna jest rzecz inna.",
"4293": "Test z Przewagą Żądzy i Dumy. Sukces daje podarunek E.G.O Poise.",
"4294": "Mimo to trzeba mówić, że to, co słuszne, jest słuszne.",
"4295": '''Kolejny ruchliwy, ruchliwy zakład zegarkowy.

„!@#$!#$#!$@#$!$#@$.”

Mężczyzna w błyszczących sznurowych butach i schludnym garniturze, widać właściciel fabryki, wrzeszczy na pracowników w poplamionych, zaolejonych kombinezonach.

Coś przyciąga jego wzrok, przez co mruży oczy na jednego z pracowników i krzyczy z gniewu.

Pracownik, zajęty już swoją robotą, gubi się i próbuje coś powiedzieć, lecz jest tak spowolniony, że i na otwarcie ust potrzebuje mu wieków.

Właściciel, umierający z frustracji, wyciąga magnetofon, by odtworzyć własny głos, lecz porozumiewać się nie udaje.

„Sprawdziłem właśnie kamerę. Spałeś przez dwie pełne godziny! Masz coś na swoją obronę?”

„F… … … a… … …”

„… … b… … … r… … …”

„No mów szybciej, człowieku!”

Może gdzieś obok jest coś, co rozplącze tę sytuację?''',
"4296": "Robotnik Fabryki",
"4297": "Rozglądamy się po fabryce.",
"4298": "Test z Przewagą Ochłoty i Dumy. Sukces daje podarunek E.G.O Drgania.",
"4299": "Przyglądamy się bacznie właścicielowi fabryki i pracownikowi.",
"4300": "Test z Przewagą Smutku i Lenistwa. Sukces daje podarunek E.G.O Drgania.",
"4301": '''Losowa ulica T Corp. Pracownik Poboru ściąga podatek od kogoś.

„Czyżby płatność w czasie, czy w gotówce?”

„No właśnie powiadamiamy, że podatek czasowy zapłaciliśmy już w pełni! I jeszcze trzysta milionów Ahn...”

„Zapisy mówią, że urósł wam zobowiązanie z dodatkowego podatku czasowego z tytułu podatku od darowizny.”

„No proszę. To dlatego, że oddałem swój czas dzieciom z Zaułków?”

„Oddałem im tylko trzysta godzin, więc jak to się ma przekształcić w trzysta milionów Ahn podatku?! To nie ma sensu!”

„Obliczenia podatkowe T Corp. są zawsze wyjątkowo dokładne.”

Poborca Czasu kuwa do obywatela, by go unieszkodliwić.''',
"4302": "Pobór Podatków T Corp.",
"4303": "Zagadujemy.",
"4304": "Omijamy.",
"4305": '''Wygląda na to, że będzie się musiał jakoś bronić w Biurze Poboru.

Nie tak, by twoja interwencja cokolwiek zmieniła.

... Nagle zdajesz sobie sprawę, że to właśnie takie myśli uczyniły z T Corp. to miejsce. Odwracasz się gwałtownie i próbujesz interweniować...

... Lecz Poborca Czasu zdążył już wydrzeć czas obywatelowi, spowalniając go do pełzania.''',
"4306": '''Ludzie każdego stanu, z różną liczbą godzin do dyspozycji w ciągu dnia, mówią i poruszają się w różnym tempie.

Dźwięk tej dziwnej nierówności napełnia ulicę niespójnością.

W tym chaosie dwoje ludzi przykuwa twoją uwagę.

Bogato wyglądający młodzieniec, mimo oczywistego dostatku czasu, szybko rusza w stronę ulic...

... a biednie wyglądający starzec, mimo oczywistego niedostatku czasu, powoli wchodzi do zaułka z pogodną miną.

Kogo śledzić?''',
"4307": "Ulice T Corp.",
"4308": "Śledzimy młodzieńca.",
"4309": "Test z Przewagą Dumy i Ochłoty. Sukces daje podarunek E.G.O Drgania.",
"4310": "Śledzimy starca.",
"4311": "Test z Przewagą Lenistwa i Żądzy. Sukces daje podarunek E.G.O Drgania.",
"4312": "Nie śledzimy nikogo.",
"4313": '''Oni po prostu zajmują się swoimi sprawami, spędzając swój czas po swojemu.

Czemu ich ścigać? My też wydamy nasz czas po swojemu.

Rozmyślając o nierówności czasu, szliście dalej ulicą.''',
"4314": '''Tajna kryjówka Yurodiviye. Yurodivy z zapałem recytuje teksty, które przekazał im Święty.

„Staliśmy się niczym więcej niż trybikami w maszynie, która istnieje wyłącznie dla przemysłowców, burżuazji i Skrzydeł.”

„Cóż innego, jakie inne ludzkie więzi pozostały między Obywatelami poza wąskim własnym interesem i bezdusznymi więzami tworzonymi przez kapitał?

„Wobec tego odrzucimy zimny, pozbawiony uczuć metal, który nazywamy monetą; zamiast tego wymieniać się będziemy ciepłem, którego wzajemnie potrzebujemy!”

„Dla mających prawa Gniazd są tarczami chroniącymi ich przywileje; dla nieposiadających są natomiast łańcuchami, które nas kują!”

„Więc wzniecimy się przeciw prawom Gniazda! Pokażemy im gniew nieposiadających!”

„Yurodiviye nie ma do stracenia nic prócz naszych łańcuchów; a do zdobycia — świat, w którym nikt nie zna głodu!”

Yurodivy nagle wskazuje w naszą stronę.

Wygląda na to, że będziemy musieli coś odpowiedzieć.''',
"4316": "Y-Yurodiviye Miasta, zjednoczcie się!",
"4317": "Test z Przewagą Gniewu, Zazdrości i Ochłoty. Sukces daje podarunek E.G.O Drgania.",
"4318": "Ładna myśl, ale nie ma szans, by zadziałała.",
"4319": '''Ledwie Grzesznik kończy, w pokoju natychmiast robi się zimno i cicho.

Yurodivy wyglądający na przywódcę wskazuje na drzwi i daje znak, byście wyszli.

Opuszczacie miejsce, zanim coś się stanie.''',
"4320": '''Widzisz ofiarę Time Rippera.

Nie sposób jej nawet dotknąć przez zjawisko superpozycji przemieszczenia czasoprzestrzennego.

Czy da się jakoś pomóc?''',
"4321": "Scena Zabójstwa Czasu",
"4322": "Próbujemy pomóc.",
"4323": "Test z Przewagą Lenistwa, Ochłoty i Dumy. Sukces daje podarunek E.G.O bez atrybutu.",
"4324": "Ignorujemy i ruszamy dalej.",
"4325": '''Trzeba ruszyć w pogoń za Time Ripperem.

Nie ma czasu do stracenia.''',
"4326": '''Naprzeciw stoi dziwaczna maszyna. Przed nią leży moneta.

Na maszynie błyszczy świecącym blaskiem szczelina na monety — jakby wręcz kusiła, by wrzucić w nią monetę.

Kiedy podchodzimy do maszyny, znikąd rozbrzmiewa odseparowany, mechaniczny głos.

„Sprawdź swoje szczęście!”

Czy to dźwięk maszyny, czy przestrzeń sama szepcze do mnie?

Jakby wleczony czymś, podnoszę monetę i podchodzę do szczeliny, lecz ledwie łapię się za rozum i tonę w rozważaniach.''',
"4327": "Dziwaczna Maszyna",
"4328": "Bierzemy tylko monetę.",
"4329": '''Po bliższym oglądzie moneta wygląda na taką, którą można użyć w podziemiach.

... Może lepiej zgarnąć mały, pewny zysk, niż patrzeć, jak ten walor ginie w podejrzanej maszynie bez żadnej gwarancji, co się stanie.

Kładziemy monetę do kieszeni i oddalamy się od maszyny.''',
"4330": "Wrzucamy monetę do szczeliny.",
"4331": '''Szczelina wciąga monetę do środka z brzękiem.

„#%^*@%@!!#@$%”

Maszyna wydaje jakiś dziwny, niedający się nazwać i niepokojący dźwięk, po czym wypluwa coś z... wydechowatego otworu.

Zanim zdążymy pojąć, co się stało, maszyna odlatuje w siną dal.''',
"4332": '''Szczelina wciąga monetę do środka z brzękiem.

„……”

Potem cisza.

„No i proszę! Zjadła monetę!”

Jeden z Grzeszników występuje naprzód, by pobić maszynę, lecz ona odlatuje w siną dal, zanim cokolwiek zobaczymy.''',
"4333": '''„W tym bez końca... w tym wiecznie... błogosławionym karnawale...”

Parada przynosi tryumfy i uśmiechy widzom. Jest krzykliwa i przepyszna, gdziekolwiek i jakkolwiek na nią patrzeć.

Jak w piosence... czuje się, jakby karnawal naprawdę był wiecznie błogosławiony i trwał wiecznie.

„Ach.”

Ktoś krótko zawodzi, i rdzawa strzykawka brzęknięciem spada na ziemię.

„K-krew! Krew!”
„T-tylko kroplę...!”

Parada natychmiast się rozpada, gdy wszyscy szaleńczo rzucają się ku strzykawce.
Wygląda, jakby nie zauważali, kto lub co jest wokół nich; gotowi są jak najprędzej rozedrzeć wszystko, co stanie im na drodze.

Powinniśmy ich powstrzymać?''',
"4334": "Próbujemy ich powstrzymać.",
"4335": "Test z Przewagą Żądzy i Lenistwa. Sukces daje podarunek E.G.O Krwawienia.",
"4336": "Ignorujemy ich.",
"4337": '''Czy to... karuzela?

W tej ciemnej przestrzeni stoi budowla lśniąca tak jasno, że aż razi.

„……”

„Ojej, coś nie tak?”

„Hm? N-nie, nic się nie dzieje.”

Karuzela zdaje się zajmować umysły niektórych Grzeszników.

Przyjrzymy się?''',
"4338": "Przyglądamy się karuzeli.",
"4339": "Wygląda niebezpiecznie. Ruszamy dalej.",
"4340": '''Coś dyszy ciężko. W tym miejscu leży coś o dziwacznym kształcie.

Wygląda na Zniekształcenie. Rzecz z trudem oddycha—każdy jej oddech jest natrudzony i nieregularny.

Czy ona... płacze?''',
"4341": "Nasłuchujemy oddechu.",
"4342": "Test z Przewagą Dumy i Zazdrości. Sukces daje podarunek E.G.O Poise.",
"4343": '''Słuchanie tego cierpiącego oddechu rozdziera serce.

To czyste wrażenie było tak przytłaczające, że mnie nudziło. Grzesznicy też sobie nie radzili; albo chwytali się za głowy, albo powoli zalewali zimnym potem.

„P-zatkajcie uszy. Chyba to... ten dźwięk doprowadza mnie do szaleństwa.”

Każę reszcie Grzeszników zrobić to samo i powoli zaczynamy czuć się lepiej.

... Zniekształcenie jeszcze chwilę wydawało ten dźwięk, po czym całkowicie ucichło.''',
"4344": '''Płatki nasączone krwią są tak szkarłatne, że aż można pomylić je z krwawieniem.

Ich łodygi, gdzieś z boku siorbiące krew do karmienia płatków, są poskręcane, ciemne i czerwone.

Złośliwe i ostre kolce gęsto kłują z ich skóry.

Lecz ciekawość bierze górę—może oderwanie kolca sprawi, że zakrwawi?''',
"4345": "Odrywamy kolce.",
"4346": "Test z Przewagą Żądzy i Zazdrości. Sukces daje podarunek E.G.O Krwawienia.",
"4347": "Nie robimy tego.",
"4348": '''Wszyscy wiedzą, co zabiło kota.

Tym razem niechcemy go z bez powodu prowokować.''',
"4349": "Test z Przewagą Żądzy i Lenistwa. Sukces daje podarunek Cost.",
"4350": '''Długie okapy dachówki z pływającą dachówką rzucają nieprzeniknąły mrok. Pod nim stoi figura, zanurzona w cieniu, oparta o ścianę.

Przez chwilę milcząco nas przypatruje, po czym nisko, przytłumionym głosem, zadaje pytanie.

„Czy jesteście... gotowi oddać swe ciało, jeśli to znaczy rozciąć kości przeciwnika.”
„Jeśli wasza determinacja stoi, weźcie tę klingę.”

Choć na pierwszy rzut oka, klinga w wyciągniętej dłoni figury bije czymś niepokojącym.''',
"4352": "Bierzemy klingę.",
"4353": "Wybierz, by zdobyć podarunek E.G.O Przeklęte",
"4354": '''„Oddaj ciało, by sięgnąć ich kości. Bądź gotów poświęcić śliwę, by ocalić brzoskwinię.” (肉斬骨斷, 李代桃僵)
„Gotowość na cięcie pozwala ciąć jeszcze głębiej.”

W chwili przyjęcia klingi poczuliśmy, czym jest ta „gotowość na cięcie”.''',
"4355": "Nie bierzemy klingi.",
"4356": '''„Kto nie zamierza ciąć, nie ma po co bladej ani determinacji.”

Na to figura wraca klingę do pasa i cicho odchodzi.''',
"4357": '''Za starym billboardem, który miał lepsze dni, stoi automat z napół wyblakłym logo T Corp.

Maszyna jest wysoka, dziesiątki cienkich wskazówek zegarowych tikają i obracają się w dół jej walcowatego korpusu; pod nimi wypisane hasło reklamowe.

„Przestań pożyczać czas!”
„Przedpłać zbędny czas, a kup czas bez zwłoki, gdy będzie pilnie potrzebny!”

Obok maszyny jest mała szczelina, do której użytkownicy wkładają dłonie.
Pod szczeliną—ostrzeżenia wypisane pismem ledwo czytelnym.

<Co tu w ogóle jest napisane?>
„Po użyciu tego urządzenia, pod warunkiem że użytkownik uiści opłatę w postaci pewnej sumy zasobu czasowego, na użytkownika zostanie nałożone tymczasowe niedostatki czasu <i>otwierający nawias</i> dla celów tej umowy wspomniany „tymczasowy niedostatek czasu” będzie oparty na Zmiennej Skali Czasu T Corp.; jednakże suma równa dniowi lub większa będzie mierzona według Standardowej Skali Czasu A Corp. <i>zamykający nawias</i>; otrzymana przedpłata czasu zostanie automatycznie zdeponowana i nagromadzona w pomocniczym urządzeniu akumulacyjnym wewnątrz maszyny i będzie przygotowana do wypłaty użytkownikowi w okolicznościach, w których złoży wniosek o wypłatę, dokonując szeregu procedur, lub gdy spełnione zostaną warunki zwrotu opisane w dołączonej instrukcji, przez zsumowanie całkowitej dziennej liczby godzin użytkownika i ekstrapolowanych dopłat stawki przyspieszenia obliczonych według odrębnej formuły; dokładny okres, kolejność i ograniczenia w odzwierciedlaniu tych zmian w saldzie konta użytkownika określają warunki świadczenia usług urządzenia, jak opisano—”

„D-dobrze, dobrze. Całości tego wielomównego pisma nie trzeba recytować w całości.”

„Stójcie, czy to nie ta rzecz, którą poborcy noszą na ramionach?”''',
"4358": "Urządzenie Przedpłaty Czasu T Corp.",
"4359": "Używamy urządzenia.",
"4360": '''Cóż, skorzystajmy, póki mamy czas do przepalenia.

„Wygląda na to, że to urządzenie działa na mechanizmie podobnym do tych w rękawicach Poborców T Corp., Zarządco Wykonawczy.”

„Czy jesteś pewien, że zapłata przeszła? Czuję się tak samo.”

<…….>

Prowadząc spowolnionych w mowie Grzeszników, ponaglam krok.''',
"4361": "Nie używamy urządzenia.",
"4362": '''Nie mamy akurat czasu do przepalenia.

Postanawiamy opuścić urządzenie bez użycia.''',
"4363": '''Stary magnetofon z wyblakłą etykietą.

<i><Lobotomy Corporation Oddział ■■ Zapisy Rozmów z Ocalonymi></i>

Przycisk „Odtwórz” jest wygładzony i starty od używania—jakby ktoś przycisnął go setki razy.''',
"4364": "Nagrania Audio Tego Dnia",
"4365": "Odtwarzamy nagranie.",
"4366": '''„Badaczu ■■■■■■■■■. Możemy zacząć rozmowę?”

„Bezsensowne pytanie, skoro obaj wiemy, że to wy wybieracie moment rozpoczęcia.”

„Haha... No cóż. Przejdźmy do rzeczy.”

„Co do ■■■■■ ■■■■■■, incydentu ■■■■ ■■■■ w ■■■... jak wyglądała sytuacja?”

„Cały obiekt zaczął się trząść i sypać. Potem nadały się komunikaty: Rozpoczęcie pogrzebania obiektu za 100 sekund.”

„100 sekund... tak, brzmi dość krótko, ale mając na uwadze technologię wdrożoną w ■ Corp. i dostępność jednostek transportowych, powinno to wystarczyć na ewakuację.”

„Jak zapewne wiesz, Oddział ■■■ był jednym z większych obiektów, goszczącym liczne Zniekształcenia wyższych Poziomów Ryzyka. Weźmy choćby ■■■ ■■■ czy ■■.”

„I naturalnie, niektóre z tych istot potrafiły przejąć kontrolę nad obiektem.”

„Większość wyjść padła, łącznie z windami. Mieliśmy tylko jedną kapsułę uciekową, która zdążała.”

„Uznano mnie za osobę o najwyższej wartości zasobów ludzkich wśród obecnych—jedynego pracownika, dla którego powinny być zarezerwowane jakiekolwiek dostępne środki ucieczki.”

„Inni, całkiem racjonalnie, zgodzili się, że to ja powinienem ewakuować się jako pierwszy.”

„To wszystko.”

„... Brzmi pan zdumiewająco spokojnie. Jakby opowiadał pan o czymś, co w ogóle pana nie spotkało.”

„Zbędne dodatki nie zmienią sedna omawianego tematu, czyż nie?”

„Nic nie byłoby bardziej nieefektywne niż dodawanie do słów daremnych uczuć.”

„Czy nie żal mu ich? Choćby ślad skruchy?”

„Żadnego.”

„Warunkiem wstępnym uczucia skruchy jest istnienie tych, którzy mogliby ją przyjąć.”

„Ten warunek nie dotyczy mnie. Ergo, nie mam potrzeby ulegać takim sentymentom.”

W nagraniu badacz dalej odpowiadał na pytania z płaskim dystansem.

Nagranie urwało się w ostrym, szarpiącym szumie, zostawiając po sobie pustą ciszę.''',
"4367": '''Czasem najlepszą opcją jest się wycofać.

Postanawiamy ruszać dalej bez odtwarzania nagrania.''',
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
print(f"parts_44.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
