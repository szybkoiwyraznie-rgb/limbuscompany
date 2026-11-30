# -*- coding: utf-8 -*-
# fala4 parts_20: AbEvents seq 1941-2038 (cultivation, pilgrimage/Canto V Iberia, tktRe/T Corp., walpu10 Fixer/ssanghwa, walpu4 LC-ordeal, walpu5 chair/gun)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_20.txt"
OUT = ROOT / "fala4" / "parts_20.json"

RAW = {
"1941": '''Kto wyjdzie naprzód?''',
"1942": '''"Ty hultaje! Żeś miał uwierzyć w takie kłamstwo!"

"A, n-nie, naprawdę..."

Kupiec rozwścieczył się niczym ogień, prześwituwszy kłamstwa Grzesznika {0}.

Wycofaliśmy się, zanim sprawa potoczyłaby się gorzej.''',
"1943": '''"B-byłem pewien, że nie mają właściciela... nie, nic, panie."

Kupiec, którego Grzesznik {0} zgoła złapał za język, oddał sprzęt Heishou za darmo.

"Te... wedle zweryfikowanych informacji podobne są do sprzętu Gałęzi Wu."

Wygląda na to, że przywłaszczyliśmy sobie zagubione wyposażenie Watahy Heishou - Gałęzi Wu.''',
"1944": '''Wyposażenie Watahy Heishou - Gałęzi Wu z liczku''',
"1945": '''Kto przemówi do rycerza, przekrzykując jego okrzyk?''',
"1946": '''Grzesznik {0}, przebity włócznią, chyłkiem się cofa.

<i>Mgła zaślepiła mu oczy, a słowa nie docierają do jego uszu.
Jakby świeżo nakręcony zegar, Rycerz znów unosi włócznię.
Ona przebija wszystko, co stanie mu na drodze.</i>''',
"1947": '''"……."

<i>Nie jesteśmy morzem.
Nie jesteśmy jego falami.</i>

<i>Wielka włócznia rycerza faluje zwątpieniem.
Dla niego znaczenie mają tylko fale.</i>''',
"1948": '''Wchodzi Ostatni Rycerz''',
"1949": '''Kto utrzyma pozycję obok Zamarzniętych Grzeszników?''',
"1950": '''<i>Szarża rycerza przebija wichr jak niepowstrzymana fala.
Samotności nie można było podzielić.</i>''',
"1951": '''Ciepło Grzesznika {0} rozpala na nowo ogień determinacji pozostałych Grzeszników.

W tej chwili Irene unosi swoją latarnię, zalewając rycerza światłem.
Płomień Iberii wskazuje nam drogę.

<i>Nie jesteśmy sami — w przeciwieństwie do niego.
Więc nie musieliśmy znosić lodowatej samotności w pojedynkę.</i>''',
"1952": '''Zamarznięci Grzesznicy''',
"1953": '''Kto zdoła powstrzymać szarżę rycerza?''',
"1954": '''Grzesznik {0} rzuca się prosto pod nogi Rycerza i gorzko za to płaci.

<i>Dokądkolwiek się skręcisz, horyzont zamyka morze.
A tam, gdzie morze — Rycerz pędzi.
A pędząc, nie potrafi się zatrzymać.</i>''',
"1955": '''Szaleńcza szarża rycerza na moment zwalnia, gdy Grzesznik {0} rzuca się mu pod nogi.

Inkwizytorka natychmiast korzysta z tej krótkiej luki—
Oślepiający błysk wystrzeliwuje z jej ręcznego działka i rycerz spada z konia.''',
"1956": '''Ostatni Rycerz i Rocinante''',
"1957": '''Wysokie, potężne rżenie niesie się echem.
Koń rycerza przestrzega przed czymś.''',
"1958": '''Gęsty cień zbiera się pod samotnym Rycerzem.
Sporu spod wody dobiega szelest ciała ocierającego się o ciało.

"... Czy po to się zebrały, by pokonać rycerza?"
"Zebrały się zapewne, wierząc, że jest jednym z nich, aż przyszło uświadomienie..."
"... że rycerz jest zdrajcą wielkiej woli."

Rycerz odbija się od powierzchni, lecz morze gwałtownie wzbiera, by wciągnąć go z powrotem.
Fale sterczą wysoko, obgryzając rycerza, wlewając go z powrotem na taflę.

Lecz on znów skacze, wznoszące fale jako stopnie.
Nie należy do morza.

<i>Wysoki w obliczu wielkiej woli, z podniesioną głową w wiecznym oporze.
Nieustępliwy Rycerz przekracza wodne góry i szarżuje na nas.</i>''',
"1959": '''Grzesznik {0} rzuca się pod nogi rycerza i gorzko za to płaci.

<i>Rycerz jedzie pod prąd fal i dotyka lądu.
Ląd-dom. Kłosy, co nie wykiełkowały. Jego droga lśni—nie, jest niedościgle wysoka.</i>

<i>Na tej drodze została już tylko legenda minionych dni.
Nie zostanie związany, ilekroć fale na niego runą.</i>''',
"1960": '''Grzesznik {0} zatrzymuje szarżę rycerza.
A potem... fale zaczynają hukać.

Raz, dwa, trzy...
Lecz inaczej niż Noc w Zaułkach, fale nie przestają przybywać.

<i>Zawsze występował przeciw falom i tak wyznaczono mu na wieki.
Fale zawsze będą miotać morzem, aż do dnia zatonięcia rycerza.</i>''',
"1961": '''Kto zabierze głos?''',
"1962": '''Im może na tym nie zależeć, lecz zawsze znajdzie się ktoś, kto potrzebuje pomocy.''',
"1963": '''"Być może."

"Ale... groźba morza nie zniknie, bo odwrócicie od niej wzrok."

"Nie wolno jej lekceważyć, choćby na razie jej tu nie było."

"Ægir ściśle przytula do piersi notatki badawcze i odchodzi, postanowiony."''',
"1964": '''"... Możliwe. Może po prostu różnili się pragnienia."

"Muszę podchodzić ostrożniej. I... kierunek badań... chyba nieco inaczej. '

"Może szukać sposobu, by odbudować ziemię, którą wyniszczyła sól."

"Ach, jeśli wybieracie się w morze, przyjmiecie to?"

"To notatki badawcze zbierane latami o Sea Terrorach. Weźcie je; wam, może, znajdą większe zastosowanie niż mnie czy mieszkańcom lądu."

Po wręczeniu notatek Ægir odchodzi, z ulgą na twarzy.''',
"1965": '''Iberczycy i Ægirowie - #3''',
"1966": '''Kto wyjdzie naprzód?''',
"1967": '''Grzesznik {0} przetrząsał okolicę przez chwilę, ale nic to nie dało.

"Coś... chyba nic tu więcej nie znajdziemy."

"Najlepiej wyruszać, póki słonko nie zajdzie."

Postanowiliśmy ruszać dalej.''',
"1968": '''Grzesznik {0} wygrzebał ze znoszonej torby złoty kompas.

Napis na kompasie wskazuje, że to artefakt z czasów wielkich ekspedycji, w który tkwi dziwna moc.

"Jak ten artefakt mógł przetrwać tak nietknięty...?"

"To miejsce jest jedynie mostem, złożonym z rzeczy wyrwanych z nieświadomości zbiorowej, najbardziej pasujących do głębin."

"Może istnieć gdzieś naprawdę, ale jednocześnie może nie być rzeczywiste."

Irene wpatruje się w kompas, kusząc się...

... po czym odwraca głowę, jakby pogodziła się z tym, że artefakt nie jest prawdziwy.''',
"1969": '''Wspaniała Przeszłość Iberii''',
"1970": '''"... To ostatni dowód w tym świecie, że to światło naprawdę istniało tam, na morzu."

"Hehe... nie musicie aż tak zasłuchiwać się w gadanie starego człowieka."

"Po twarzach widzę, że ani wam to nie ciekawe, ani zbędne."

"Zmierzcha. Raczcie wracać, dokąd trzeba."

Gdy schodziliśmy ze skalnego urwiska po pożegnaniu ze starcem, od tyłu dobiegł huk rozbijających się fal.

Na urwisku starca już nie było.''',
"1971": '''"... To ostatni dowód w tym świecie, że to światło naprawdę istniało tam, na morzu."

"Stróż latarni zawsze nosił przy sobie trzy klucze — jednym otwierał drzwi, drugim wysyłał rozkazy, a trzecim rozświetlał morze."

"Teraz żadnego z tych zadań już nie spełnią."

"... Weźcie."

"Nie wiem, dokąd zmierzacie, ale może jeden z tych kluczy się przyda."

Chcieliśmy odmówić, lecz starzec uparcie wciskał mi klucz w dłoń.

"Pamiętajcie."

"Pamiętajcie, że tu kiedyś stała latarnia. Że morze nie zawsze było ciemne."

Gdy schodziliśmy ze skalnego urwiska po pożegnaniu ze starcem, od tyłu dobiegł huk rozbijających się fal.

Na urwisku starca już nie było.''',
"1972": '''Opowieść o Stróżach Latarni i Głębokiej Ciszy - #3''',
"1973": '''"Cieszę się, że posmakowaliście."

"Ale... ciekawi mnie, czy naprawdę dobrze wam smakowało."

Grzesznik {0} natychmiast odparł: smak był wprawdzie osobliwy, ale bardzo nam smakowało.

Wtedy gospodarz zdaje się zrzucać podejrzenia i odwraca głowę...

"... Widzę, że jednak nie posmakowaliście."

"Ukryliście jedzenie, zamiast je zjeść."

Wszystkie spojrzenia — także tych w kapturach — obracają się ku nam.

Zamarliśmy na moment w tej upiornej atmosferze...

... lecz gdy ludzie w kapturach ruszyli pędem w naszą stronę, prędko wycofaliśmy się z miejsca.''',
"1974": '''"Cieszę się, że posmakowaliście."

"Ale... ciekawi mnie, czy naprawdę dobrze wam smakowało."

Grzesznik {0} spokojnie odparł: smak był wprawdzie osobliwy, ale bardzo nam smakowało.

Wtedy gospodarz zdaje się zrzucać podejrzenia i odwraca głowę.

"Bardzo mnie cieszy, że smakowało."

"Zapraszamy znowu, wtedy poczęstujemy was więcej."

Nie było powodu, by dłużej tu trwać, więc wyszliśmy na zewnątrz.

W tej chwili poczułem na potylicy ukłucie, jakby ludzie w kapturach wpatrywali się w nas na odchodnym...

... lecz przyspieszyliśmy kroku i zniknęliśmy.''',
"1975": '''Kościół Głębin rozdaje tu jedzenie z Sea Terrorów pod przykrywką pomocy, by zamienić Iberczyków w Sea Terrory''',
"1976": '''"Nie kojarzę tej twarzy."

"Nie wiem, skąd wzięliście się w stroju Inkwizytora, ale... prędko stąd uciekajcie."

"Rolą cywila jest wrócić cało i przyczynić się do odbudowy Iberii."

"Na najświeższym froncie, gdzie blokuje się inwazję morza, w zupełności wystarczą my Inkwizytorzy, którzy oddalismy wszystko dla kraju."

Inkwizytor po tych słowach prędko przeprowadził nas w bezpieczne miejsce.''',
"1977": '''"Ach... to Inkwizytor prowadzi was na ewakuację."

"Wyglądacie na nowo przybyłych, Inkwizytorze. Nie zwalniajcie tempa."

"... A, prośba jedna."

"Zaniesiecie tę latarnię do Inkwizycji?"

"Przekażcie, że był Inkwizytor, który przeszedł przez mgły, przez trudności, i... ostatecznie oddał swój los za kraj."

Jasna i ciepła latarnia.

To zapewne ten płomień, o który Inkwizytorzy Iberii walczą z oceanem.

Bierzemy małą, lecz ciężką latarnię i ruszamy dalej.''',
"1978": '''Kto pójdzie szukać poduszki?''',
"1979": '''Grzesznik {0} wrócił, niosąc coś w dłoni.

Wygląda na miękką poduszkę.

Ale...

"Ej, no co ty? Ale ta jest mała!"

Ledwo starczyłaby na przykrycie czyjegoś tułowia.

"N-no, w sumie lepiej to niż nie mieć nic do przełamania upadku!"

Tak czy inaczej, nie było czasu szukać czegoś innego. Grzesznicy ustawili się w krąg, by przełamać upadek własnymi ciałami.

... I w końcu upadł.

Amortyzacja rozłożyła się na kilka ciał, a malutka poduszka przynajmniej obroniła plecy tego człowieka, ale...

... gdy wszystko się skończyło, większość Grzeszników szwankowała na boku ze złamanymi rękami lub pękniętymi kręgosłupami.''',
"1980": '''Grzesznik {0} wrócił, niosąc coś w dłoniach.

Wygląda na miękką poduszkę.

"Spróbujmy tak, by spadł na tę poduszkę, a nie chwytali go na własne ręce..."

Pozostali Grzesznicy szybko odsunęli z okolic przewidywanego miejsca upadku wszystko, co groźne.

I {0} rozłożył poduszkę szeroko, czyniąc miejsce upadku mieszkańca bezpiecznym.

... W końcu spadający człowiek miękko dosiadł na poduszkę. Brzmiało to przyjemnie.''',
"1981": '''Życie Codzienne''',
"1982": '''Kto pójdzie po przepustkę?''',
"1983": '''Postanowiliśmy załatwić przepustkę, lecz drzwi już się zamknięto.

"Czas jest cenniejszy niż Ahn. Następnym razem prosimy przybyć przed godziną zamknięcia."

Przed biurem recepcji witała nas tylko pospiesznie nakreślona i przybita kartka.''',
"1984": '''"Przepustki przyjmuje się tutaj."

Jak wskazał recepcjonista, Grzesznik {0} bez wahania wypełnił zgłoszenie wydania przepustki.

"Prosimy wypełnić tu, tu i jeszcze tu."

{0} wykonał zadanie jak gdyby nigdy nic.

"Dla takiego celu pobytu opłata podana jest tutaj."

"Ehh..."

{0} spojrzał ku nam z konsternacją.

"Ale, tym razem zwycięzca Loterii Czasu przekazał wygraną na opłacenie przepustek cywilów. Cóż za szczodra dusza."

"A teraz prosimy zapiąć tę odznakę. Po skończeniu sprawy prosimy ją osobiście zwrócić."

Udało nam się uzyskać przepustkę bez wydawania ani jednego Ahn.''',
"1985": '''Poborca T Corp.''',
"1986": '''Kto rozczyta wskazówki zbiórki?''',
"1987": '''Gdy my się kryliśmy, Grzesznik {0} rozczytał szyfr z plakatu i ruszył w wyznaczone miejsce.

Ale...

... nikt się nie zjawił.

Zamiast tego zza pleców dostrzegliśmy bandę ludzi w dziwnych szalikach.

"Wg zapisu, mieli przyjść w pojedynkę... wy, psy T Corp.?"

... Wygląda na to, że walka będzie nieunikniona.''',
"1988": '''Gdy my się kryliśmy, Grzesznik {0} rozczytał szyfr z plakatu i ruszył w wyznaczone miejsce.

Chwilę potem {0} krótko porozmawiał z kimś i wrócił do nas z czymś, co wygląda na mechanizm jakiejś maszyny.''',
"1990": '''Kto udawać będzie chętnego?''',
"1991": '''Grzesznik {0} skinął na mnie znak i ruszył naprzód.

Wtedy rozległy się głosy — inne niż te sprzed chwili.

"Zaraz, a czemu mamy im ufać?"

"Machnęlibyśmy ręką i szli dalej! Przecież niezweryfikowanych nie..."

"Przykro mi. Najwyraźniej zaproponowaliśmy, zanim sami doszliśmy do zgody. Zapomnijcie wszystko, co było."

Grzesznik {0} dołożył jeszcze parę słów obrony, jakby mu to na prawdę leżało...

"A jeśli nie zapomnicie, będziemy musieli zabrać wasz czas."

Ów człowiek najwyraźniej nie zamierzał zmieniać zdania; mknął obok nas bez zatrzymania.''',
"1992": '''Grzesznik {0} skinął na mnie znak i ruszył naprzód.

"Doskonały wybór! Usuniemy ci mózg i przyjmiemy cię do siebie."

"Czas nagli. Na razie ofiarujemy ci to..."

{0} zwyczajnie chwyta to, co mu podają, i — nie oglądając się za siebie — tup-tup wraca do nas.

"... A?"

"M-musisz posłuchać do końca! Bo ty..."

"Głupie stwory! Nie rozumiecie? Nas oszukali!"

Nie zważaliśmy na nic i ruszyliśmy tam, gdzie mieliśmy początkowo iść.''',
"1993": '''Kto mu to w końcu powie?''',
"1994": '''"Ej, no patrzcie, co tu jest."
"Punkt #3: Uniesiony kołnierz płaszcza wywiera zastraszające wrażenie na przeciwnika."

Fixer w nie na wymiar uszytym płaszczu tłumaczył, prześlizgując palcem po wywiadzie w magazynie.

"No więc posłuchałem... tak jak tu."

"No i jak? Czujecie grozę?"

... Gdzie tu zacząć. I kto mu to powie.''',
"1995": '''{0} długo przyglądał się fotografii, po czym zaczął.

"Najpierw unieś jeszcze kołnierz..."

"Tak?"

"Coś mi nie gra. Może podwiń rękawy..."

"Czy to dlatego? Patrz, broń trzyma w prawej dłoni."

"Ale ja jestem leworęczny."

"Hm! W takim razie to wspaniała okazja, by ćwiczyć umiejętność obsługi broni oburącz!"

Grzesznicy razem z Fixerem zasiedli na długą naradę, lecz od czego byśmy nie zaczęli, dyskusja wracała do punktu wyjścia.

"Hmm... rozmowa ciągle odjeżdża w las. Dziękuję za pomoc, ale spróbuję sam."

"I żeś jest uparty, kolego... A, przepraszam. Zająłem wasz cenny czas na próżno."

... Fixer w nie na wymiar uszytym płaszczu odchodził, nie odrywając oczu od magazynu.''',
"1996": '''"Yhh, a tu, u góry, piszą..."

{0} wskazał inny fragment wywiadu.

"Dwie zasady, które musi przestrzegać każdy wybitny Fixer:"

"Po pierwsze, nigdy nie naśladuj nikogo."

"Po drugie, w każdej sytuacji przestrzegaj zasady pierwszej."

"......."

"... No właśnie. Chodzi o to, być oryginalnym."

"To prawda... Chcę być <i>jak</i> on, nie nim samym..."

Fixer w nie na wymiar uszytym płaszczu poważnie rozważał te dwie zasady przez chwilę, po czym podwinął rękawy przesadnie długiego płaszcza.

"Dziękuję. Najwyraźniej cały czas gubiłem to, co najważniejsze."

Obaj Fixerzy odeszli, uśmiechając się jakby zdjęto im z ramion ciężar.

"O, a magazyn zostaw—"

Magazyn był wytarty, pełen podkreślonych i zakreślonych fraz, ale dla młodego Fixera wydawał się już zbędny.''',
"1997": '''Wzorowy Fixer''',
"1998": '''Kto spróbuje zaparzyć ssanghwa-cha?''',
"1999": '''Nikt z nas nie mógł wygodnie usiąść i pić herbaty, skoro wtargnęliśmy do czyjegoś biura bez zapowiedzi.
A i tak nie była to mała gromada...
Ostrożnie zasugerowaliśmy, że sami zaparzymy herbatę.

"Sami chcecie zaparzyć?"

Fixer w okularach spojrzał na czajnik, potem na nas i...

"Nie, że to trudne... ale... dobrowolnie. Spróbujcie."

... odsunął się w bok, wskazując czajnik.''',
"2000": '''Odkryliśmy oczy ledwie na kilka sekund — a te wystarczyły, by z czajnika podniósł się gryzący zapach palonego.

"Ach, ogień natychmiast zmniejszajcie!"

Choć pędem skręciliśmy gaz na mały płomień, biuro już wypełnił nieprzyjemny zapach spalenizny.

"Uff, mam już tego ssanghwa dosyć— Co? Czy coś się tu paliło?"

Wtedy do biura weszła Fixer z wielkim walizkiem na plecach i otworzyła okna, wywietrzając zapach.

"Hehehe. Nie rozdawajcie sobie więcej kłopotów. Usiądziecie, a poczęstujemy was jak gości."

Starzec gestem zapraszał nas do siadania, jakby bagatelizował cały bałagan.
Nie wiadomo tylko, czy naprawdę go bagatelizował...

Po chwili przed nami stanęła świeża filiżanka. Starzec zaparzył ją osobiście.''',
"2001": '''Wsypywaliśmy składniki w kolejności, którą podano nam.
Gdy woda się zagotowała, skręciliśmy płomień i pozwoliliśmy składnikom się gotować powoli.
W trakcie Fixer w okularach kilka razy otworzył usta, jakby chciał się wtrącić, ale w końcu po cichu przyglądał się naszemu postępowaniu.

Na koniec na dokończone ssanghwa-cha ostrożnie wyłożyliśmy jasnożółte żółtko.

"Ohoo... Wygląda całkiem jak trzeba."

Po tej krótkiej pochale starzec sąknął nasze ssanghwa-cha... i skinął głową, z ustami rozłożonymi w łagodnym uśmiechu.

"Jesteś pewien, że to pierwszy zaparzony w życiu? Hehe."

Zdaje się, że twarz Fixera w okularach nieco się utwardziła.

"... Podzielimy się z tobą resztką składników. Zapiszę proporcje, spróbuj zaparzyć sam w domu."

W starannie opakowanej torbie, obok w pełni przygotowanych składników, był też notatnik z precyzyjnymi wskazówkami każdej fazy parzenia, od proporcji i kontroli ognia, aż po sposób nalewania do filiżanki.''',
"2003": '''Który Grzesznik otrzyma błogosławieństwo rycerza?''',
"2004": '''Rycerz wyciąga dłoń. Pod zimnem jej dotyku nadciąga fala rozpaczy zbyt wielka, by ją udźwignąć.''',
"2005": '''"Gdyby tylko... nie zostawiono niczego..."
Kączący chłód pełznie po skórze {0}.
Niedługo potem staje się ciemnym smutkiem i pochłania jego serce.''',
"2006": '''Fala smutku powoli zalewa {0}.
Tam, gdzie dotknęła go dłoń rycerza, zalega głęboki chłód.
Czy pozostanie po tym duma, czy rozpacz — jeszcze nie wiadomo.''',
"2007": '''Kto uruchomi Regenerator?''',
"2008": '''Znów dotarliśmy do korytarzy Zespołu Szkoleniowego.

Zgodnie z instrukcją szkoleń roboczych, by przetrwać wstrząs Południa Violet, potrzebna będzie Tarcza Interwencji Fizycznej.

Zgromadzeni w korytarzu, wspominając słowa Hod, Sephirah Zespołu Szkoleniowego, po chwili odmętu — gdzieś znów wyleciały pociski.

Wokół trafionych Grzeszników migają czerwone pola siłowe.

'Zobaczmy... Zgodnie z rozkładem mamy trochę czasu do kolejnego Południa.'

Jeden z Grzeszników dostrzegł przybitą na ścianie korytarza instrukcję postępowania awaryjnego.

Zawierała opis aktywowania przez konsolę systemów Regeneratora połączonych z Zespołem Bezpieczeństwa.

'To brzmi na warte spróbowania.'

Jeśli się spieszyć, może zdążymy uruchomić Regenerator przed Południem.''',
"2009": '''Twarz {0} robi się ponura, gdy czyta instrukcję w kółko.

Chyba trafił na mur; przez chwilę mrużył oczy na kartkę...

... aż w końcu udało mu się ponownie uruchomić podstawowe funkcje Regeneratora.

Do następnej Próby nie zostało dużo czasu.

Nie było czasu dłużej potykać się z tą konsolą. Z Grzesznikami pośpieszyliśmy do holu.''',
"2010": '''Twarz {0} się rozjaśnia, gdy czyta instrukcję.

Wnet komunikat oznajmia, że układ rozpoznawczy Regeneratora został zmodyfikowany, przywracając większość funkcji Regeneratora.''',
"2011": '''Kto obejrzy Generator?''',
"2012": '''Przez pajęczyny przeświecają... małe pająki pełzające między nimi.

I to nie była zwykła pajęczyna.

Ciemność pożerająca podłogę lśni, pełna świecących czerwonych oczu.

[{0}] z trudem oderwał oczy od czerwonych spojrzeń i zaczął badać iskrzący się generator. Na szczęście nie trwało długo, nim znalazł uszkodzony element.

[{0}] szarpnął uszkodzony element, a jednostka izolacyjna rozbrzmiała ciężkim hukiem.

Kilka spłoszonych hałasem pająków rzuciło się na Grzeszników i zaczęło gryźć.''',
"2013": '''Przez pajęczyny przeświecają... małe pająki pełzające między nimi.

I to nie była zwykła pajęczyna.

Ciemność pożerająca podłogę lśni, pełna świecących czerwonych oczu.

[{0}] z trudem oderwał oczy od czerwonych spojrzeń i zaczął badać iskrzący się generator. Na szczęście nie trwało długo, nim znalazł uszkodzony element.

[{0}] ostrożnie wyjął uszkodzony element...

... i nagle generator przestaje iskrzyć, a drzwi jednostki izolacyjnej trzaskają się.

Pająki zaczynają pełzać po [{0}].''',
"2014": '''Kto szybko pakuje rzeczy?''',
"2015": ''''Gaza, którego skutków nie znamy, lepiej się nie ruszać! Mówię: zostawiamy gaz, bierzemy tylko Enkefalinę.'

'Fe, gadasz bzdury.'

Grzesznicy wnet podzielili się na dwa obozy i zaczęli się sprzeczać.

Gdy sprzeczka zaczęła się rozkręcać w dysputę, [{0}] po prostu zabrał i Enkefalinę, i butlę z gazem.

'Hm. Wyjazd zbyt się przeciągnął.'

Chyba zbyt długo grzebaliśmy w tym pokoju.

Na wyjściu z korytarza wita nas coś wielkiego, pędzącego w naszą stronę z tamtąd, skąd przyszliśmy.

Za późno, by uciekać.''',
"2016": ''''Gaza, którego skutków nie znamy, lepiej się nie ruszać! Mówię: zostawiamy gaz, bierzemy tylko Enkefalinę.'

'Fe, gadasz bzdury.'

Grzesznicy wnet podzielili się na dwa obozy i zaczęli się sprzeczać.

Gdy sprzeczka zaczęła się rozkręcać w dysputę, [{0}] po prostu zabrał i Enkefalinę, i butlę z gazem.

'... Powinienem był tak od razu, zamiast patrzeć, jak tracicie czas w kłótni.'

Chyba zbyt długo grzebaliśmy w tym pokoju.

Na wyjściu z korytarza wita nas coś wielkiego, pędzącego w naszą stronę z tamtąd, skąd przyszliśmy.

Pędem ruszyliśmy w przeciwnym kierunku.''',
"2017": '''Który szczery Grzesznik pomodli się?''',
"2018": '''[{0}] stanął przed Czaszką i modlił się.

Do kogo się modlił — nie słychać.

O co się modlił — nie słychać.

W tym miejscu, gdzie nic nie jest święte, nie da się nawet orzec, czy to w ogóle była modlitwa.

Z pustych oczodołów kaskadowo spływa wzrok pełny wyroku.

Od czasu do czasu trzaska szczękami, wydając groźny odgłos, a [{0}] nerwowo zerka na Czaszkę, lekko drżąc ze zmartwienia.

Gdy pobożny rytuał dobiegł końca, w miejscu wielkiej Czaszki, zalewanej tajemniczym światłem, stoi teraz żałośnie samotny strach na wróble.''',
"2019": '''[{0}] stanął przed Czaszką i modlił się.

Do kogo się modlił — nie słychać.

O co się modlił — nie słychać.

W tym miejscu, gdzie nic nie jest święte, nie da się nawet orzec, czy to w ogóle była modlitwa.

Z pustych oczodołów kaskadowo spływa wzrok pełny wyroku.

Od czasu do czasu trzaska szczękami, wydając groźny odgłos, lecz [{0}] zachowuje spokój, pewien, że Czaszka mu nie zaszkodzi.

Gdy pobożny rytuał dobiegł końca, w miejscu wielkiej Czaszki, zalewanej tajemniczym światłem, stoi teraz żałośnie samotny strach na wróble.''',
"2020": '''Który Grzesznik głośno wyrazi swoją wolę?''',
"2021": '''[{0}] stanął przed Czaszką i zaczął recytować.

Treści recytacji nie słychać, lecz jest spokojna i szczera, jakby wyznawał grzechy.

Promień światła spływa na [{0}], choć w suficie nie ma żadnego otworu.

Gdy światło dotyka [{0}], korona cierniowa — ta sama, którą nosi Czaszka — ląduje nad jego głową.

[{0}] przez chwilę wije się w bólu, gdy ciernie korony wbijają się w skalp; lecz ból jest ulotny.

Po chwili [{0}] zamyka oczy z rozjaśnioną twarzą, jakby doszedł do pewnego zrozumienia.''',
"2022": '''[{0}] stanął przed Czaszką i zaczął recytować.

Treści recytacji nie słychać, lecz jest spokojna i szczera, jakby wyznawał grzechy.

Promień światła spływa na [{0}], choć w suficie nie ma żadnego otworu.

Gdy światło dotyka [{0}], korona cierniowa — ta sama, którą nosi Czaszka — ląduje nad jego głową.

Gdy recytacja [{0}] dobiega końca, każdy Grzesznik zamyka oczy z ukojonym wyrazem twarzy.''',
"2023": '''Kto pójdzie po prezenty?''',
"2024": '''{0} podszedł do gnomów, które pilnie pakowały prezenty.

Gnomy chwilę gapiły się na {0} na pusto, po czym w podnieceniu wzbiły narzędzia wysoko w niebo.

'Człowiek-um!!'

'Mało nam ludzkiej masy-um! Cóż za timing-um!!'

'Zabieramy-um!'

Gnomy otoczyły {0} i prędko zaczęły pakować Grzesznika do pudełka na prezent.

Pędem ruszyliśmy z innymi Grzesznikami, by ocalić {0}, ale...

{0} już stał się prezentem.''',
"2025": '''{0} podszedł do gnomów, które pilnie pakowały prezenty.

Gnomy chwilę gapiły się na {0} na pusto, po czym w podnieceniu wzbiły narzędzia wysoko w niebo.

'Człowiek-um!!'

'Mało nam ludzkiej masy-um! Cóż za timing-um!!'

'Zabieramy-um!'

Gnomy otoczyły {0} i prędko zaczęły pakować Grzesznika do pudełka na prezent.

Pędem chwyciliśmy pudełko, do którego właśnie wpakowywano {0}, i uciekliśmy z całym pakunkiem.

{0} wygląda na mocno wstrząśniętego — co wydaje się rozsądną reakcją, skoro mało zabrakło, by stał się prezentem.''',
"2026": '''Kto podejdzie?''',
"2027": '''Z każdym krokiem {0} skrzypią drewniane deski podłogi.

Otoczone łóżkiem światła tańczą złowrogo, jakby przestrzegały, byśmy się nie zbliżali.

{0} ostrożnie pochyla się i spogląda pod łóżko.

Ciemność, do której zajrzeliśmy z ciekawości, jest głęboka i duszno cicha.

{0} przez dłuższą chwilę zastyga w pochylonej pozie, po czym powoli cofa się krokiem.

Coś skrobie podłogę. Jak na znak, natychmiast odwracamy się i pędem wyrwamy się z pokoju razem z Grzesznikami.

Pod łóżkiem mieszka potwór.''',
"2028": '''Z każdym krokiem {0} skrzypią drewniane deski podłogi.

Otoczone łóżkiem światła tańczą złowrogo, jakby przestrzegały, byśmy się nie zbliżali.

{0} ostrożnie pochyla się i spogląda pod łóżko.

Tam leżą zgasła latarnia i świecznik — oba powalone.

Czego się baliśmy, nie widać.

Pod łóżkiem nic nie mieszka.''',
"2029": '''Kto podejdzie?''',
"2030": '''Milczał przez chwilę, jakby ta sugestia była dlań spora obelga, po czym wymierzył lufę prosto w {0}.

I pociągnął za spust.

{0} błyskawicznie się zasłonił, lecz pocisk i tak go przebił.

'Mówiłem przecież.'

'To magiczny pocisk, który nie zna chybi, niezależnie od celu.''',
"2031": ''''Hm. Nieufny, co? Jak odświeżające.'
'Dobrze. W takim razie zmodyfikuję moją ofertę. Dodam jeden strzał bez dopłaty.''',
"2032": '''Kto z niego skorzysta?''',
"2033": ''''Znasz, co uczyni ostatni pocisk, a mimo to chcesz strzelić samemu.'

'Dobrze, być może następnym będziesz ty.'

'Jeśli naprawdę chcesz użyć tej broni... lepiej byłoby pozbyć się tych uciążliwych towarzyszy.'

Po tym natychmiast pociągnął za spust, przebijając pociskami wszystkich Grzeszników poza {0}.''',
"2034": ''''Znasz, co uczyni ostatni pocisk, a mimo to chcesz strzelić samemu.'

'Postawa godna uznania, lecz jeszcze za wczesna.'

'W zamian... pożyczę ci to.''',
"2035": '''Kto usiądzie?''',
"2036": '''{0} spostrzega przymocowaną do krzesła zębatkę, wciąż się obracającą.

Mimo podejrzeń {0} siada...

I zębatka natychmiast zaczyna mielić jego mózg.

Pozostali Grzesznicy pędem wyplenili {0} z krzesła, ale chyba było już za późno.''',
"2037": '''{0} spostrzega przymocowaną do krzesła zębatkę, wciąż się obracającą.

{0} sięga po zębatkę i wyciąga ją, a krześle nagle zaczyna drżeć.

Wnet krzesło rozpada się na kawałki, tracąc swój kształt.''',
"2038": '''Kto się przyjrzy?''',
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
print(f"parts_20.json OK: {len(parts)} wpisów (expected {len(expected)})")
