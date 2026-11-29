# -*- coding: utf-8 -*-
# fala4 parts_26: AbEvents seq 2524-2619. Refraction6 dokończenie + walpu4 (Osłona/odzyski 30) + AbEvents_Mirror: zdarzenia lustrzanych lochów (spirala/mgła, trumna z linami, papierowa umowa, lalka z gwoździami, pierścień, lisek, talizmany, pijak/becka, tablica pisarza, róże, małż/larwy, kwiaty, pasażer pociągu, figurki, czaszki, maszyna próżniowa, stonoga, kropla, gwiazdy/kule, modlitewnica, drut/ciała, Enkefalina, jabłko/koń z pnączy).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_26.txt"
OUT = ROOT / "fala4" / "parts_26.json"

RAW = {
"2524": "<color=#ebcaa2>Wszyscy sojusznicy w pełni odzyskują PŻ i Poczytalność</color>",
"2525": "Na czas tego Spotkania <color=#ebcaa2>wszyscy sojusznicy</color> zyskują {0}",
"2526": "Zyskaj {0} zasobu E.G.O dla wszystkich atrybutów",
"2527": "Osłona przed Interwencją Fizyczną aktywowana",
"2528": "Wszyscy sojusznicy <color=#00ff9c>odzyskują 30 PŻ</color>",
"2529": "Wszyscy sojusznicy <color=#80c9ff>odzyskują 30 Poczytalności</color>",
"2530": "Wszyscy sojusznicy <color=#00ff9c>odzyskują 3 PŻ co turę</color>",
"2531": "Wszyscy sojusznicy <color=#80c9ff>odzyskują 3 Poczytalności co turę</color>",
"2532": "Kto ma iść na czele?",
"2533": '''Choć odwróciłeś wzrok, ono wciąż cię przyciąga.
Niczym opiłki żelaza magnesem,
wszystkie oczy ciągnie ku niemu.

Spirala nie wybaczyła.
Pogarda dla twej zwłoki, by okazać odwagę niezwracania się ku niej, wzięła górę.

Czujesz, jak wdzierająca się spirala powoli rozpycha się w środku.''',
"2534": '''Wirowata spirala zwalnia,
jakby okazując wybaczenie.

Czczenie istoty nic nieznaczącej
począte jest lekką pogardą wobec siebie.

Tymczasem spirala zniknęła powoli z widoku.''',
"2535": '''Ostrożnie kroczymy w gęstą mgłę.
Dookoła rozbrzmiewają przeraźliwe wycia.

Nie sposób już rozróżnić, gdzie przód, a gdzie tył.
Jedyne, co możemy robić, to iść dalej.
Po chwili przerażające stało się samo robienie kroku.

Mgła gęstnieje.
Czujesz, że już nie zdołasz się z niej wydostać.''',
"2536": '''Ostrożnie kroczymy w gęstą mgłę.
Dookoła rozbrzmiewają przeraźliwe wycia.

Nie sposób już rozróżnić, gdzie przód, a gdzie tył.
Jedyne, co możemy robić, to iść dalej.

W pewnym momencie mgła się rozproszyła,
a naprzeciw czekała trybuna z bezkresnego popiołu.

Wtedy pojęliśmy, że to nie była mgła.''',
"2537": '''Wpatrywałeś się w tamte rzeczy podobne do oczu.
Odpowiedziało spojrzeniem, śpiewając bezkresną rozpacz.

Ledwo pomyślałeś, że figura zdaje się większa niż przed chwilą,
pochłonęła nas mgła.''',
"2538": '''Wpatrywałeś się w tamte rzeczy podobne do oczu.
Twój przenikliwy wzrok zderzył się z pieśnią
bezkresnej rozpaczy i zawodzących oczodołów.

Wtedy pojąłeś, że nie mgła stała ci przed twarzą.
To, co brałeś za jego oczy i usta,
okazało się figlem cieni.

A kiedy zrozumiałeś, że jego wycie to jedynie świst wiatru,
wszystko zniknęło.''',
"2539": "Kto ma to zrobić?",
"2540": '''Z każdą rozwiązaną liną jęk staje się głośniejszy.

W trumnie nie ma jednego.
Kilka postaci tuli się do siebie, wszystkie płaczą.

Trumna pęka, a one wypadają na zewnątrz.''',
"2541": '''Z każdą rozwiązaną liną jęk staje się głośniejszy.

Czujesz współczucie dla uwięzionej istoty.

Rozwiązując liny, zaczynasz szlochać
w rytm ich zawodzenia.

Jeden rozwiązany węzeł niesie smutek.
Jeden rozwiązany węzeł niesie tęsknotę.

Gdy ostatni został rozwiązany,
okazało się, że w środku nie ma nikogo.

Zakłopotany obejrzałeś wnętrze
i znalazłeś pojedynczego, rubinowego żuka.''',
"2542": "Wracajmy. Kto ma iść na czele?",
"2543": '''Odrzuciłeś chłodne uczucie i ruszyłeś dalej.

Lecz to wrażenie trwa,
mimo długiej drogi.

W pewnym momencie zatrzymałeś się i obejrzałeś
— tam była dłoń.

Połączona z nienaturalnie wychudzonym, czerwonym ramieniem.

Uchwyciło ono swojej oniemiałej ofiary.
Do jęku trumny dołączył znajomy ton.''',
"2544": '''Czerwone ramiona wyginają się w powietrzu,
jakby błagały, by ich nie zostawiać.

Ale po drugim spojrzeniu
to raczej dziękują, że pozostawiono je w spokoju.

Choć jęk nie ustał,
szloch zdaje się nieco ucichnąć.''',
"2545": '''Grzesznik {0} podnosi leżący na ziemi nóż i przecina nim własną dłoń.

Ciało pęka cienką linią, a ciemna krew skrapia się na trumnę.

Szkarłatny płyn sączy się wzdłuż związanej liny...

Trumna zaczyna się trząść. Coś drapie jej ściany.

Słychać, jakby coś stąpało po ziemi; węzeł tańczy na wietrze.

Z trumny wyłania się wyschłe ramię i chwyta Grzesznika {0}.

Jednak rozwiązany węzeł i wyschłe ramię wnet znikają jak fatamorgana.''',
"2546": '''Grzesznik {0} podnosi leżący na ziemi nóż i przecina nim własną dłoń.

Ciało pęka cienką linią, a ciemna krew skrapia się na trumnę.

Szkarłatny płyn sączy się wzdłuż związanej liny...

Łoskot trumny powoli cichnie, a jęk gaśnie.''',
"2547": "Kto da naszą odpowiedź?",
"2548": '''„Na pewno dobrze odczytałeś zapis?”

„Ciałem takim jak twoje nie zdołasz spełnić umowy spisanej tutaj!”

Papier oblał podłogę kawą,
sypiąc obelgi.

Nim zdążyliśmy cokolwiek wykręcić,
zostaliśmy wyrzuceni.''',
"2549": '''„Rozpoznałeś to?”

Papier załomotał w niedowierzaniu.

„Cóż, skoro nalegasz, wiedząc, co cię czeka…”

Zrobił krok w tył, maczając się w kawie.
Wtedy żołnierz z papieru
nagle rzucił się na ciebie.

„Nie powinno się lekceważyć wytrzymałości papieru.”

Nim zdążyłeś odpedzać na ten osobliwy głos,
żołnierz uderzył.''',
"2550": '''„Tak odrzucasz ludzi?”

Zirytowany papier skrupił się.

„Istnieją podstawy przyzwoitej rozmowy.
Nie mam ochoty gadać z kimś,
kto nie szanuje tych podstaw.”

Nim zdążyliśmy cokolwiek wykręcić,
zostaliśmy wyrzuceni.''',
"2551": '''„Dziękuję. Ułatwiłeś robotę.”

Papierowi żołnierze obok
zaczynają walczyć między sobą.

Po chwili ciała pokonanych żołnierzy się rwą,
wybuchając żurawiami z papieru.

Jeden z żurawi pełzna twoim kierunku.

„Zaopiekuj się dobrze tym arkuszem.”

Zadowolona kartka nasącza się kawą.''',
"2552": "Kto ma to zrobić?",
"2553": '''Gwoździe wbite w jego pierś siedziały głęboko.

Nic nie drgnęło mimo kilku szarpnięć.
Wszystko mocno tkwi w bawełnianym wnętrzu.

Maskotka patrzy na to z góry,
jakby nic się nie działo.

Może nie zdoła czuć bólu.''',
"2554": '''Wyciągnąłeś gwoździe z maskotki.

Z otworów wylewa się krwawa ropa.

Gdy obfite sączenie ustało,
we wnętrzu została ciemna pustka.

To pusta otchłań.''',
"2555": '''Próbowałeś podnieść pierścień z jego dłoni.
Nadgarstek nagle zakręcił się w kółko.

Sięgasz ponownie po pierścień,
lecz nadgarstek znów wiruje, odmawiając ci.

Jakby dawał do zrozumienia, że nie jesteś godzien.''',
"2556": '''Podniosłeś pierścień z jego dłoni.
Pozostaje nieruchome, nie przerywając recytacji.

Ta figura się nie poruszy,
nieważ co się wokół dzieje.

Choć trwa wiecznie w bezruchu,
a ton jego mantry pozostaje niezmienny…

Pojąłeś jedno.

Jego recytacja przesiąknięta jest klątwą.''',
"2557": '''Kiedy wyciągasz dłoń, by go pogłaskać,
warczy głośniej.

Gdy palec dotyka jego szorstkiego futra,
podskakuje, skomląc gwałtownie.

Próbujesz podejść, choć mierzy cię dzikim spojrzeniem,
ale ucieka bez oglądania się.

Co jeszcze powinienieś był zrobić?''',
"2558": '''Jego warczenie cichnie.

Głaskasz go ponownie,
a on z zadowoleniem przymyka oczy.

Głaskasz go ponownie,
a on, ukołysany, siada powoli na ziemi.

Głaskasz go ponownie,
a on kurczy się, stając się figurką.''',
"2559": '''Nic się nie stało.
Lalka po prostu stoi, skrzypiąc cicho.

Talizmany w dłoni zmieniły się w lepką krew,
ściekając między palce.''',
"2560": '''Kiedy oderwałeś jeden,
świeca w pokoju nagle zajaśniała.

Gdy oderwałeś kolejny,
płomień płonie jeszcze jaśniej.

Drewniana lalka zaczyna
delikatnie się trząść.

Czy słusznie się to robi?

Czy o to jej pragnienie?''',
"2561": "Kto wyjdzie pierwszy?",
"2562": '''"Aha, dobrze! Proszę, oto kieliszek."

Czujesz, jak twardy, palący płyn szaleje w ciele.

"Hej... Wszystko okej?"

Nagle nudzi, a widok powoli obraca się w prawo.

"Szkoda... Naprawdę znakomity trunek... ale twoje ciało najwyraźniej się nie zgadza. Przestań pić."

Usiłując przytrzymać oczy i głowę, które zaczynają wirować coraz szybciej, spiesznie opuściliście to miejsce.

Droga na zewnątrz obfitowała chyba w potknięcia i uderzenia w ściany, lecz i to zatarło się w pamięci.''',
"2563": '''"Aha, dobrze! Proszę, oto kieliszek."

Czujesz, jak twardy, palący płyn szaleje w ciele.

"Mmm, podoba mi się, jak pijesz!"

Ciało unosi się przyjemnie, a somehow czujesz się lepiej.

"Czujesz działanie? To jest właśnie nalewka lecznicza! No dalej, jeszcze jedna!"

Po kilku kolejnych kieliszkach opuściliście to miejsce wesołym krokiem.''',
"2564": '''"Oho! No to proszę, oto kieliszek."

Grzesznik {0} zaciąga się mocnym trunkiem.
Nie wiadomo, czy {0} naprawdę lubi pić, czy po prostu chce sprawić przyjemność istocie.

"Psia krew, wygląda na to, że bimber w końcu znalazł godnego rywala!"
"Wiesz, co jest lepsze niż wypicie całej butelki na raz?"

Zza gęstej pary leci w naszą stronę ogromna beczka alkoholu.
Nagłość tego agresywnego rzutu kompletnie nas zaskoczyła; beczka rozbija się o ziemię.

"Chodzi o to, by pić prosto z be— O, nie! Wiesz, ile była warta?!"
"Ech! Zabierz przynajmniej drzazgi beczki. Mają w sobie wyborny, pierwszorzędny aromat."''',
"2565": '''"Oho! No to proszę, oto kieliszek."

Grzesznik {0} zaciąga się mocnym trunkiem.
Nie wiadomo, czy {0} naprawdę lubi pić, czy po prostu chce sprawić przyjemność istocie.

"Psia krew, wygląda na to, że bimber w końcu znalazł godnego rywala!"
"Wiesz, co jest lepsze niż wypicie całej butelki na raz?"

Zza gęstej pary leci w naszą stronę ogromna beczka alkoholu.
Ledwo zdołaliśmy złapać beczkę. Radosny głos huczy w naszym kierunku.

"Picie prosto z beczki!"''',
"2566": "Kto ma to przeczytać?",
"2567": '''To tablica z nieznanymi znakami.

Wydaje ci się, że zdołasz ją pojąć.
Wystarczy jeszcze odrobina wysiłku.

Jeszcze odrobina… Tylko odrobina…

Gdy otrząsasz się, istota zniknęła.
Zostałeś sam z tablicą w dłoniach.''',
"2568": '''To tablica z nieznanymi znakami.

Choć nie zdołasz pojąć jej w całości,
kilka słów rzuca się w oczy.

Sąd…
Odwet…
Kara…

Widzisz też takie zestawienia słów,
których pojęcie mogłoby mieć zgubne skutki.

Kiedy podnosisz wzrok, pisarz kiwa krótko
i wzlatuje w niebo.''',
"2569": '''Zrywasz z niego różę.

Niedbałe oderwanie
rozgniotło kwiat o osobliwej fakturze.

Tablica nie wykazuje zmian.''',
"2570": '''Przed twoimi oczami rozkwita obfity gąszcz róż,
a jednak nie widzisz ani jednej, którą zdołałbyś zerwać.

Przeciągasz dłonią przez splątane kwiaty,
lecz dłoń nie czuje żadnego dotyku.

Tak wygląda odmowa bez słów?
Po chwili wewnętrznego rozdarcia postanawiasz iść dalej.''',
"2571": '''Zrywasz z niego różę.

Po bliższym oglądzie zauważasz,
że ma fakturę przypominającą trzewia.

Po co organ w kształcie kwiatu?''',
"2572": '''Podchodzisz ze słoikiem w dłoni.

Lecz wahanie bierze górę i w końcu się odwracasz.

Nie zdołasz przemóc się,
by wyciągnąć dłoń i zamknąć tę nieczystość.

A nawet masz wrażenie, że to rzecz, której trzymać nie wolno.''',
"2573": '''Zamykasz odrobinę szlamu w słoiku.

To nie jest zwykła maź nieczystości.

W środku pływają liczne larwy.

Te malutkie istotki pożerają się nawzajem;
może to potomstwo małża?''',
"2574": "Kogo wysłać?",
"2575": '''Kroczysz ku gigantycznemu kwiatowi.

Małe kwiaty wokół krzątają się i miętuszą.

Zdają się wpatrywać ze wszystkich stron.
Czujesz, że możesz się zgubić.

Gdy podnosisz wzrok,
gigantyczny kwiat wciąż do ciebie mruga.''',
"2576": '''Nie zdołałeś podejść do kwiatu, cokolwiek byś nie próbował.

Jedyne, co pozostawało, to spoglądać na niego z daleka.

Nagły zawrót tęsknoty skłonił cię do pomachania.

W mgnieniu oka wszystkie kwiaty spłynęły czerwienią,
jednocześnie odwracając się ku tobie.

Po chwili wpatrywania się w nas
ich czerwone płatki runęły na nas.

Jakby kara za wyciągniętą do połowy serca dłoń.''',
"2577": '''Gdy kroczysz ku gigantycznemu kwiatowi,
małe kwiaty rozchylają się, torując drogę.

Zamykają płatki, gdy przechodzisz,
jakby kłaniały się z szacunkiem.

Kiedy dotarłeś na koniec,
gigantyczny kwiat skłonił się nisko, by ofiarować podarunek.''',
"2578": '''Gdy jeszcze się rozmyślałeś,
ono powoli zaczęło się zbliżać.

Kiedy w panice wskazałeś losowy kierunek,
ono zawróciło, by iść za wskazaniem.

Chwilę później
usłyszałeś gniecenie blach i coś, co rwa się jeszcze.''',
"2579": '''Gdy tylko wskazano mu drogę,
rusza w tamtym kierunku.

Zauważasz, że coś upuściło, ruszając pędem.

Niebieska zapalniczka z logo Skrzydła.

Słyszałeś opowieści o tym Skrzydle
zaopatrującym pracowników w takie przybory.

Wygląda na to, że to był pracownik firmy transportowej, nie pasażer.''',
"2580": '''Grzesznik {0} robi kilka kroków, a pasażer naśladuje go.

Po chwili {0} przez przypadek zawraca nas tam, skąd wyszliśmy.

Pasażer stoi chwilę zmieszany, niezgrabnie machając ramionami, po czym rusza przodem, przywołując nas, by szli za nim.

Zaprowadził nas do wyjścia.''',
"2581": '''Grzesznik {0} robi kilka kroków, a pasażer naśladuje go.

Gdy zbliżamy się do czegoś, co wygląda na wyjście, pasażer kłania się, jakby dziękował.

Coś upadło; zostawił po sobie latarkę wyglądającą na patrolową.

Wygląda na to, że wcale się nie zgubił. Może to był pracownik firmy transportowej patrolujący okolicę.

Może to nie my go poprowadziliśmy — może on szedł za nami tylko po to, by upewnić się, że znajdziemy właściwe wyjście.''',
"2582": '''Błyskawicznie usunąłeś się z jego drogi.

Lecz nie było to łatwe —
umknąć jego obsesyjnym ramionom.

Kilka z nich zdołało nas złapać i podrapać.

Choć zdołaliśmy uciec, straciliśmy sporo.''',
"2583": '''Błyskawicznie usunąłeś się z jego drogi.

Wśród naporu obsesyjnie wdzierających się rąk jest jedna szczególnie mała.

Sięgasz i pociągasz ją. Figura zamiera.

W twych dłoniach nieprzewidziana, symetryczna figurka.''',
"2584": "Kto podniesie czaszkę?",
"2585": '''Podniesiono śmiejącą się czaszkę.

Dziwnym trafem mina czaszki nagle zmieniła się w kamienną, ledwie ją uniesiono.

Ciekaw, co jest nie tak, Grzesznik przybliżył głowę do czaszki, i...

"?!"

Czaszka rozwarła paszczą i ukąsiła Grzesznika {0}, po czym zniknęła.''',
"2586": '''Podniesiono śmiejącą się czaszkę.

Uradowana z niewiadomych przyczyn, wciąż szczęka zębami i wygłupia na dłoniach.

Nagle czujesz, jak ciało robi się lżejsze.

Rozglądając się, zauważasz, że wszyscy zdają się przeżywać to samo.

Gdy znów spojrzałeś na dłonie, czaszka zniknęła, nim zdążyłeś to zauważyć.''',
"2587": '''Podniesiono gniewną czaszkę.

Dziwnym trafem mina czaszki nagle zmieniła się w kamienną, ledwie ją uniesiono.

Ciekaw, co jest nie tak, Grzesznik przybliżył głowę do czaszki, i...

"?!"

Czaszka rozwarła paszczą i ukąsiła Grzesznika {0}, po czym zniknęła.''',
"2588": '''Podniesiono gniewną czaszkę.

Zirytowana z niewiadomych przyczyn, szczęka zębami, jakby próbowała kąsać coś w powietrzu.

Nagle dłonie robią się lżejsze.

"To może..."

Czaszka rozpłynęła się w powietrzu, a na dłoniach pozostała świecąca rzecz.''',
"2589": '''Podniesiono czaszkę o niepojętej minie.

Dziwnym trafem mina czaszki nagle zmieniła się w kamienną, ledwie ją uniesiono.

Ciekaw, co jest nie tak, Grzesznik przybliżył głowę do czaszki, i...

"?!"

Czaszka rozwarła paszczą i ukąsiła Grzesznika {0}, po czym zniknęła.''',
"2590": '''Podniesiono czaszkę o niepojętej minie.

Jakby opętana, tarzała się i szczękała zębami bez ładu i składu.

Gdy zacząłeś już nie wiedzieć, co z nią począć, dłonie zrobiły się lżejsze, więc spojrzałeś w dół...

I zobaczyłeś, że zamieniła się w drobną trybinkę.''',
"2591": '''Podnosi leżący obok przedmiot,
by przenieść go z prawej na lewą.

W trakcie przenoszenia
nagle zamiera.

Lampy próżniowe w jego korpusie błyskają.

Po migotaniu przypadkowych cyfr i liter
wszystko gaśnie.

Bez zasilania przedmiot wymyka się z jego rąk i spada.
…Kilku z nas stało w strefie uderzenia.''',
"2592": '''Podnosi leżący obok przedmiot,
by przenieść go z lewej na prawą.

Liczba na jego korpusie rośnie o 1.

Gdy zaczynałeś się zastanawiać, czy to wszystko,
maszyna wymienia jedną z lamp próżniowych na nową.

Podaje ci starą,
a ty naturalnie ją przyjmujesz.''',
"2593": '''„Podawaj stonodze bodźce i ból,
by zwiększyć intensywność wyładowań.”

Tak brzmi napis nad przyciskami.

Gdy nacisnąłeś przycisk w kształcie kropli, zbiornik napełnił się wodą.

Stonoga wykręca ciało, jakby tańczyła jakiś taniec.

Ujrzałeś, jak ogon stonogi drapie powierzchnię zbiornika.
Szkło pękło i rozpadło się w drobny pył.

Elektryczna woda oblała nas wszystkich.''',
"2594": '''„Podawaj stonodze bodźce i ból,
by zwiększyć intensywność wyładowań.”

Tak brzmi napis nad przyciskami.

Gdy nacisnąłeś przycisk w kształcie kropli, zbiornik napełnił się wodą.

Stonoga wykręca ciało, jakby tańczyła jakiś taniec.

Nie wyglądało to na taniec z radości.''',
"2595": "Kto go pocieszy?",
"2596": '''"Jak mam pocieszyć kroplę..."

Choć rozkaz brzmi osobliwie, Grzesznik dokłada wszelkich starań, by podnieść ją na duchu.

A jednak... nie pomogło to kropli zrzucić ponurego nastroju.

"Dziękuję mimo wszystko, to za twój trud."

Takie słowa zdają się dobiegać.

Kropla wręczyła nam połowę siebie i zniknęła w mgnieniu oka.

Skoro Grzesznicy mówią, że czują się odczęstowani lekkością, jej połowa musiała być podarkiem.''',
"2597": '''"Jak mam pocieszyć kroplę..."

Choć rozkaz brzmi osobliwie, Grzesznik dokłada wszelkich starań, by podnieść ją na duchu.

Dzięki temu kropla zdaje się otrząsnąć.

"Dzięki tobie mogłam stać się wolna."

Takie słowa zdają się dobiegać.

Po chwili kropla znika z pola widzenia, a na jej miejscu zostaje rzecz przypominająca wielkie szklane naczynie.''',
"2598": "Kto ją zwróci?",
"2599": '''Słusznie jest zwrócić rzecz na jej miejsce.

Kropla zostaje podniesiona i wepchnięta do gigantycznego szklanego naczynia.

A my patrzyliśmy.

Patrzyliśmy, jak twarz kropli wypełniają groza, pogarda, gniew i wstręt, gdy zsuwa się w dół naczynia.

"...Ahh!"

Póki rozproszeni byliśmy jej miną, kropla odbiła się i wymknęła z pola widzenia.

...Może nie powinieniśmy byli tego robić.''',
"2600": '''Słusznie jest zwrócić rzecz na jej miejsce.

Kropla zostaje podniesiona i wepchnięta do gigantycznego szklanego naczynia.

A my patrzyliśmy.

Patrzyliśmy, jak twarz kropli wypełniają groza, pogarda, gniew i wstręt, gdy zsuwa się w dół naczynia.

"Nie powinienieś był tego robić."

"W twoich oczach mogliśmy wyglądać jak jedno. Lecz dla mnie to miejsce jest piekłem."

Takie słowa zdawały się do nas docierać.

Razem ze szklanym naczyniem słyszeliśmy, jak coś w naszych sercach pęka.''',
"2601": "Kto odpowie?",
"2602": '''Rzekliśmy istocie, że rzeczy w jej dłoniach to zwyczajne niebieskie kule.

"Brzmi dość pewnie. A wiesz w ogóle, czym jest gwiazda?"

"Punkty światła unoszące się w ciemności. Tak nazywamy gwiazdy."

Delikatnie wykręca kulami w swoich dłoniach.

"Gwiazdy mieszczą się w umyśle. Więc te niebieskie kule są gwiazdami."

Gdy ten prostoduszny sposób mówienia zaczynał zadzierać się w sercu, zniknęła, zapewniając, że "uda się ku niebieskiej gwieździe".

Czujemy, jakbyśmy pojęli coś ważnego.''',
"2603": '''Rzekliśmy istocie, że rzeczy w jej dłoniach to zwyczajne niebieskie kule.

"Rzeczywiście. Tak je widzisz."

Istota pozostała spokojna, jakby wiedziała, że tak powiesz.

"Jeśli chcesz tak na nie patrzeć, to czemu nie."

Zniknęła, delikatnie wykręcając kulami.

Czujemy, jakbyśmy pojęli coś ważnego.''',
"2604": '''Skoro w nich mieszka tyle odcieni światła, to na pewno gwiazdy.

"No tak, ale..."

Ton nagle robi się melancholijny.

"Wiem. Że nie mogę już tam wrócić."

"Że po prostu macham ramionami i promienię niebieskim blaskiem, by sama stać się gwiazdą."

Z świstem rozpłynęła się w powietrzu.

Głowy jakoś zrobiły się lżejsze.''',
"2605": '''Skoro w nich mieszka tyle odcieni światła, to na pewno gwiazdy.

"Chcę kiedyś wrócić ku niebieskiej gwieździe."

Czy tam pochodzi? Czy ja też zdołam tam trafić?

"Ty też tak myślisz? Że chcesz tam wrócić."

Kiwasz głową. Nie masz pojęcia, gdzie to może być i na pewno stamtąd nie pochodzisz, lecz czujesz przymus powrotu.

"To wtedy dam ci to."

Wręczyła niebieską gwiazdę, którą trzymała, i zniknęła.''',
"2606": "Kto to oderwie?",
"2607": '''Była pogrążona w modlitwie.

Przemagając fetor rozkładu, zdołasz zdjąć z jej ciała modlitewnik.

"Gieeeek?!"

Czy nas zauważyła? Ledwie zeszyt został zerwany, wyrywa się nieprzyjemny wrzask.

Gotujesz się na atak, lecz ona wyraźnie cię nie liczy.

Szczęką drapie po ziemi, coś wypisując.

...Zdaje się, treść modlitewnika.''',
"2608": '''Była pogrążona w modlitwie.

Przemagając fetor rozkładu, zdołasz zdjąć z jej ciała modlitewnik.

Jest tak zanurzona w modlitwie, że w ogóle nie zauważa, jak podchodzisz i zabierasz zeszyt.

Może jej wiara jest tak głęboka, że modlitewniki nie znaczą już nic.

Cokolwiek wyznaje i czemu śuby oddaje — to już głęboko zakorzenione w jej umyśle i sercu.''',
"2609": '''Gdy zamierała na chwilę, ostrożnie się zbliżyliśmy.

Jeśli oderwiemy jej kawałek, te przywiązane rzeczy mogą zaznać chwilowego spokoju.

"...!"

Znaliśmy strukturę drutu zbyt słabo. Dłoń skręca się i w mgnieniu oka wciąga ją w druty.

"W-Wyciągnijcie mnie, szybko!"

Ramię wyciągnięto dzięki pomocy kilku osób, lecz było postrzępione.''',
"2610": '''Gdy zamierała na chwilę, ostrożnie się zbliżyliśmy.

Jeśli oderwiemy jej kawałek, te przywiązane rzeczy mogą zaznać chwilowego spokoju.

"...!"

Zaskakująco łatwo udało się odłączyć kawał drutu.

Lecz bryły ciała nie wykazują żadnej zmiany.

Jakby dawały do zrozumienia, że to daleko niewystarczy, by wybawić je od tamtej doby cierpienia.''',
"2611": "Kto odda krew?",
"2612": '''Czy z litości? Czy z jakiejś odmiany współczucia?

Czy może sądziłeś, że dzieląc ból, zmniejszysz ich ciężar?

Krople krwi spadają z czubka dłoni i powoli przesąkają w ciało.

"...Urk!"

Wszystkie trupy i ciała związane drutem wyrywają jednocześnie krzyk.

Rzecz szaleje w zgodnym rytmie.

Nie brałem udziału w wojnie, nie byłem tam, by to widzieć — nie zdołam się z nimi zmieszać ani ich pojąć.

To była jedynie pora pychy.

Nie zostało nic innego, jak uciec z tego miejsca, zostawiając szalejącą rzecz za sobą.''',
"2613": '''Czy z litości? Czy z jakiejś odmiany współczucia?

Czy może sądziłeś, że dzieląc ból, zmniejszysz ich ciężar?

Krople krwi spadają z czubka dłoni i powoli przesąkają w ciało.

Wtedy rzecz w końcu reaguje, podchodząc, jakby spoglądała na ciebie z góry.

Może wzięła mnie za tych, którzy zginęli w gęstej mgle.

Gdy otworzyła paszczę z litościwą miną, w środku świeciła jakaś rzecz.

Może drobny znak pociechy. Zabrałeś ją.''',
"2614": '''Może pierścień był twardszy, niż się zdawał, a może brakło ci wprawy?

Ostrze wciąż odbijało się od śliskiego O-pierścienia...

"Brgrrgh..."

Zanurzone śliczności odepchnęło cię i uciekło.

Woli tak zostać?

Zostawiła po sobie tylko niewielki identyfikator pracownika.''',
"2615": '''O-pierścień pęka zaskakująco łatwo. Może nadweręcił go czas.

"Kff, kurgh..."

Gdy Enkefalina wylewa się z pudełka, przez szklane okienko na pudełku dostrzegamy osobę wzdętą i przesiąkniętą tą substancją.

Świadomość, że to już nie człowiek, każe litości wyciągnąć dłoń.

"Odłóż to."

Przemówiła.

"To był mój jedyny wybór. Żeby przetrwać..."

"Zostaliśmy tu pogrzebani bez nadziei ocalenia. Porzuceni."

"Ja... my wbiliśmy głowy w Enkefalinę, by znieść ten czas."

Po wyjaśnieniu dochodzi resentyment.

"Czemu ratujecie nas dopiero teraz? Nie pragnę niczego bardziej, niż zanurzyć głowę w tej zielonej wodzie, już tu i teraz!"

Twarz pełna gniewu — runęła gdzieś z pustym pudełkiem na głowie.

Zostawiła po sobie tylko niewielki identyfikator pracownika i winę za czyn, którego czynić nie powinna.''',
"2616": "Kto przemówi?",
"2617": '''Gdy właśnie miałeś powiedzieć prawdę, poczułeś drgnięcie przy nodze.

"...Ukrywałeś to."

Próbujesz zaprzeczyć, lecz ono już wpadło w gniew.

"Precz stąd!"

Bezlitośnie chłosta cię cierniową lasso...

A gdy zdołałeś umknąć temu naporowi, okazało się, że lasso złapało zgniłe jabłko.

"To naturalny bieg. Przyjmij go."

Złapawszy jabłko, pędem runęła w przeciwnym kierunku.''',
"2618": '''"Ah..."

Odsunąłeś nogę w bok i wskazałeś niżej, ku zakłopotaniu drżącego jabłka.

"Ha, mam cię."

"Nie! Nie chcę tego!"

"Opowieści muszą płynąć swym naturalnym biegiem. To prąd, którego będziemy się trzymać, przyjmij go."

Podniosła malutkie jabłko i położyła je na grzbiecie konia.

"Tego już nie będzie trzeba. Nie najbardziej godny podarunek, lecz dam ci go w nagrodę za to, że mi dałeś znać."''',
"2619": '''Kiedy wskazuję całkiem losowy, niewłaściwy kierunek, istota podchodzi i wyrasta nade mną.
Zamiast głowy ma jedynie różę bez oczu, a jednak... czuję jej przenikliwe spojrzenie.

"Takiej opowieści pragniesz? Wtedy mam nadzieję, że masz w sobie dość, by ponosić odpowiedzialność za własne słowa."
"Jeśli w swojej wędrówce napotkasz jabłko, kazuję ci związać je tą lasso."

Te ostatnie słowa musiały przestraszyć jabłko — drgnęło.
Istota dostrzegła, jak lekko drży u dołu moja spódnica spodnich warstw, i wybuchła furią, wywijając lasso.

"PRECZ!"

Jabłko próbuje uciekać, lecz szybko łapie je cierniowa lasso.
Przywiąazwszy jabłko do nogi konia z pnączy, istota galopuje w las.
Rozpaczliwe wołania jabłka o pomoc powoli zanikają w oddali.''',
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
print(f"parts_26.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
