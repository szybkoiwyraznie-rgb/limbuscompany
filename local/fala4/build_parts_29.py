# -*- coding: utf-8 -*-
# fala4 parts_29: AbEvents seq 2817-2913 (bez 2868). Refraction2: Stonoga Szoku, Dżentelmen-Wróżek, drewniana lalka z talizmanami, Parowa Maszyna Transportowa, ogród kwiatów grzechu. Refraction3: Gossypium, spojrzenia grzechów vs Spirala Pogardy. Refraction4: portret/lokaj, owca z kablami, maska i smutek. Refraction5: wisiorek strzelca. Ycgd: bar z mieczami. exme: Kim w bambusowym kapeluszu — przeszłość 4-5 (Ch'unokkun). lcbcheckup: Ardor Blossom Moth/Faelantern, badania naukowców. mowe-re: W Corp. agent oczyszczania, Bloodbagi.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_29.txt"
OUT = ROOT / "fala4" / "parts_29.json"

RAW = {
"2817": '''[{0}] uderzył w pancerz Stonogi Szoku.

"Ohh...!"

W jego twardym pancerzu otworzyło się wielkie pęknięcie.

Czy naprawdę zdołano zatrzymać stonogę?

To chyba rzadka sposobność.''',
"2818": '''Dżentelmen-Wróżek odezwał się z radosnym śmiechem.

"Huhu... Nie spodziewałem się, że aż tyle wypije."

Doszło też krótkie czknięcie.

"Przyznaję, zaskoczyło mnie to odrobinę... Tylko odrobinę."

Wróżek wtedy przystawia trzymany w dłoni kubek do ust.

"Hej! Czy ta rzecz próbuje się trzeźwieć?"

"Musimy utrzymać łotra w oszołomstwie!"

...Zdaje się, że trzeba powstrzymać wróżka od picia z kubka.''',
"2819": '''[{0}] stanął przed górą brzucha dżentelmena.

"Ah, nie mogę się tym z tobą podzielić, choćbyś był uprzywilejowanym gościem."

Zamiast się upominać, [{0}] po prostu wpatruje się w wróżka.

"...Achum."

Zupełnie nieruchomo, bez poruszenia mięśni.

"...Stanie w ten sposób nie zmieni mojej odpowiedzi, wiesz?"

Po radosnym śmiechu wróżek wypija całą zawartość kubka prosto do brzucha.

"Choć mi na tobie zależy, nie mogę oddać ci wszystkiego, co mam, prawda? Haha."

Pokonany [{0}] wrócił.''',
"2820": '''[{0}] stanął przed górą brzucha dżentelmena.

"Ah, nie mogę się tym z tobą podzielić, choćbyś był uprzywilejowanym gościem."

Zamiast się upominać, [{0}] po prostu wpatruje się w wróżka.

"...Achum."

Zupełnie nieruchomo, bez poruszenia mięśni.

"...D-dobrze, dobrze! Mogę oddać ci... odrobinę."

[{0}] pokręcił głową.

"Chcesz... powiedzieć, bym oddał ci wszystko?"

Grzesznik skinął głową.

"Ty..."

"Fuu, haha. Dobrze, przegrałem. Weź to."

[{0}] dopiero teraz uśmiechnął się lekko, zabierając kubek.''',
"2821": '''Drewniana lalka zatrzymała się w miejscu, jakby nic się nie działo.

Głowa lekko pochylona, jakby przyglądała się swoim talizmanom...

Albo może przyglądała się talizmanom Grzeszników.

"……."

Jakby opętani, Grzesznicy zaczęli powoli podchodzić do zamarłej drewnianej lalki.

Jakby zapomnieli, że jeszcze przed chwilą walczyli.

I zaczęli odrywać talizmany owinięte na swoich ciałach.

Co właściwie się dzieje?''',
"2822": '''[{0}] zebrał oderwane talizmany i stanął przed drewnianą lalką.

"……."

Ta trochę zaskrzypiała, po czym wyciągnęła dłoń ku [{0}].

[{0}], myśląc, że chce odebrać talizmany, wyciągnął stos, lecz

"Ah!"

Drewniana dłoń zmieniła trajektorię i dotknęła ciała Grzesznika.

W tej chwili wszystkie talizmany na ciele [{0}] wykręciły się i rozpłynęły w lepką krew.

...To nie zapowiada nic dobrego, prawda?''',
"2823": '''[{0}] zebrał oderwane talizmany i stanął przed drewnianą lalką.

Zdaje się, że po prostu milcząco się przygląda.

Albo, może to tylko złudzenie, a poruszyło się sumienie Grzesznika.

Pragnienie, by zwrócić talizmany tam, gdzie były.

[{0}] wyciągnął ramię i podał stos talizmanów...

Jakby przyciągnięte magnesem, talizmany pofrunęły ku lalce.

"Aby nikt nie płakał..."

[{0}] mruknął te słowa i wrócił na swoje miejsce.''',
"2824": '''Ponowny atak na wróżka obnaży jego prawdziwą postać.

To nie jest wasze pierwsze starcie z tą istotą. Nie będzie tak trudno jak za pierwszym razem.

Grzesznicy zdają się zgadzać.

Wróżek po prostu siedzi niemal w zupełnym bezruchu, przerywanym jedynie okresowo drgającymi skrzydłami. Jakby wiedział, że nadejdziecie.''',
"2825": "Kto wsunie rękę w lampy próżniowe?",
"2826": '''Lampy próżniowe w centrum korpusu Parowej Maszyny Transportowej wciąż świecą.

Powoli, albo szybko. Liczby na tych lampach schodzą coraz niżej...

A połamany, skorodowany korpus zaczął odtwarzać się na nowo.

Czy Parowa Maszyna Transportowa wróciła do czasów, gdy została wyprodukowana?

Porzucając wszystko, co przeszła.

Im starsza maszyna, tym więcej części będzie musiała odtworzyć.

Może da się zatrzymać Parową Maszynę Transportową... gdyby ktoś wsunął rękę w jej lampy próżniowe?''',
"2827": '''[{0}] kroczył pewnym krokiem ku Parowej Maszynie Transportowej.

Zdawało się, że Parowa Maszyna Transportowa jest pogrążona w skupieniu. Maszyna stała zupełnie nieruchomo, nieważ jak blisko podszedł Grzesznik.

[{0}] bez zwłoki wyciągnął rękę ku lampom próżniowym.

"Stój, uważaj—!"

Może Parowa Maszyna Transportowa nas przechytrzyła. Może zdążyła odtworzyć się w samą porę.

Jakiekolwiek było prawda, maszyna chwyciła nadgarstek [{0}]...

i oblała go parzącą parą.

...Zajmie chwilę, nim [{0}] dojdzie do siebie.''',
"2828": "Światło zmywa osady przeszłości.",
"2829": '''[{0}] kroczył pewnym krokiem ku Parowej Maszynie Transportowej.

Zdawało się, że Parowa Maszyna Transportowa jest pogrążona w skupieniu. Maszyna stała zupełnie nieruchomo, nieważ jak blisko podszedł Grzesznik.

[{0}] bez zwłoki wyciągnął rękę ku lampom próżniowym.

"Ooh!!"

"Liczby..."

[{0}] rozwinął pomysłowość i wymienił jedną z elektrod podłączonych do lamp próżniowych.

Zdawało się, że to poskutkowało; liczby przestały spadać.

Parowa Maszyna Transportowa zaskrzypiała i ruszyła ponownie, jakby dopiero teraz pojęła, co się stało, lecz sprawca był już daleko.''',
"2830": "Jakim kolorem pragniesz zabarwić płatki?",
"2831": '''"Mm, wciąż zbyt blade."

"Nie potrzebujemy wyblakłych kwiatów takich jak twój."

"Jakie rozczarowanie~"

Po tym zamilkły.

Najwyraźniej bardzo im się nie spodobało.''',
"2832": '''"Ah, jak ładnie."

"I tak żywe!"

"Twój grzech miał tak piękny odcień {0}."

"Dzięki tobie ogród wzbogacił się o cenną ozdobę."

"Kolor {0}?! Posadzę cię zaraz obok siebie."

"No cóż... Zabawimy się dalej."

"Ten ogród stanie się przerażająco piękny, im więcej grzesznych kwiatów zakwitnie!"''',
"2833": "Kto wystąpi?",
"2834": '''Im dłużej ciągnęła się walka, tym więcej pnączy Gossypium przebijano w Grzeszników.

Pnącza wciąż wysysają z nich krew, a czerwona plama na białej części bawełny Gossypium rośnie.

Jak zdołać odłączyć te pnącza od Grzeszników?''',
"2835": '''Tych pnączy nie da się podarć ani odciąć.

Co można spróbować, choć będzie to bolesne... to, by ktoś inny wysunął się naprzód i wyrwał pnącza za innych.

Gdy Gossypium zajmuje się innymi Grzesznikami, [{0}] pędzi naprzód, by wyrwać pnącza.

...jakby Gossypium dokładnie wiedziało, co zamierzają uczynić. Pnącza czepiają się ramienia [{0}] i natychmiast wgryzają się pod skórę.

Lepiej było może nie robić niczego wcale.''',
"2836": "Krwiożercze pnącza przebijają Grzeszników. Co poczniesz?",
"2837": '''Tych pnączy nie da się podarć ani odciąć.

Co można spróbować, choć będzie to bolesne... to, by ktoś inny wysunął się naprzód i wyrwał pnącza za innych.

Gdy Gossypium zajmuje się innymi Grzesznikami, [{0}] pędzi naprzód i zręcznie wyrywa pnącza.

Oczywiście, skóra i mięśnie zostały podarte i krwawiły...

...ale przynajmniej ta krew nie trafi już do Gossypium.''',
"2838": "Kto przekaże to spojrzenie Spirale Pogardy?",
"2839": "Spojrzenie, które tnie wszystko, zdoła ciąć nawet Spiralę Pogardy.",
"2840": "[{0}] usiłował przekazać Spirali Pogardy spojrzenie, którego kiedyś doświadczył, lecz ona i to przyjęła z pogardą.",
"2841": "[{0}] przekazał Spirali Pogardy spojrzenie, którego kiedyś doświadczył całym ciałem.",
"2842": "Spojrzenie, które przebija wszystko, zdoła przebić nawet Spiralę Pogardy.",
"2843": "Spojrzenie, które miażdży wszystko, zdoła zmiażdżyć nawet Spiralę Pogardy.",
"2844": "Przenikliwe spojrzenie mierzy nas. Wrażenie, jakby to spojrzenie widziało nas na wylot.",
"2845": "Spojrzenie, które spala wszystko, zdoła spalić nawet Spiralę Pogardy.",
"2846": "Spojrzenie, które rani wszystko, zdoła zranić nawet Spiralę Pogardy.",
"2847": "Spojrzenie, które spogląda na wszystko, zdoła zmusić nawet Spiralę Pogardy, by spojrzała.",
"2848": "Spojrzenie, które pożera wszystko, zdoła pożreć nawet Spiralę Pogardy.",
"2849": "Spojrzenie, które chmurzy wszystko smutkiem, zdoła chmurzyć smutkiem nawet Spiralę Pogardy.",
"2850": "Spojrzenie przepełnione pogardą dla wszystkiego zdoła ogarnąć pogardą nawet Spiralę Pogardy.",
"2851": "Spojrzenie przepełnione zazdrością dla wszystkiego zdoła zazdrościć nawet Spirali Pogardy.",
"2852": "Kto odpowie?",
"2853": '''\'Jestem lokajem tej rezydencji.\'

\'Lecz nie poznaję waszych twarzy.\'

\'Nie mogę nie być czujny; może chcecie znów zalać tę rezydencję smutkiem.\'

\'Jeśli twierdzicie inaczej, pozwolę sobie zapytać. Który z tych portretów przedstawia mego pana?\x27''',
"2854": '''[{0}] pewnie wysuwa się naprzód i palcem wskazuje jeden z portretów.

Potwór zamarł na chwilę, po czym nagle ryka.

\'Nawet oblicza mego pana nie rozpoznajesz...\'

\'Zatem jesteście kolejnymi intruzami, którzy pragną znowu przynieść temu miejscu smutek.\'

\'Jak śmiesz udawać, że wiesz, czego nie wiesz. Ta zbrodnia nie zostanie tak łatwo wybaczona.\'

Wtem każdy portret w pomieszczeniu mierzy [{0}] płonącym spojrzeniem.

W każdym z nich kryje się... uraza.''',
"2855": '''[{0}] pewnie wysuwa się naprzód i palcem wskazuje jeden z portretów.

Potwór zamarł na chwilę, po czym odpowiada przytakująco.

\'Znasz mego pana.\'

\'Choć nadal jesteście intruzami, nie widzę w was przynosicieli smutku.\'

Potwór, wciąż trzymający portret, wydaje się nieco mniej wrogi.''',
"2856": "Kto spróbuje przytrzymać owcę?",
"2857": '''Na końcu każdego kabla porzuconego na podłodze jest wtyczka.

Może owca wie, co to oznacza.

Wyda rozdzierający płacz.

Im bliżej zbliżają się Grzesznicy, tym głośniejszy, bardziej rozpaczliwy staje się jej krzyk...

Wtem owca zaczyna szamotać się ze wszystkich sił.

Jej opór będzie tylko rósł.''',
"2858": '''Właśnie gdy [{0}] zamierzał podłączyć kabel do owcy,

ta kopie [{0}] mocno długimi nogami.

Po paru turlach po ziemi Grzesznik przez chwilę obojętnie wpatruje się w wpół wpiętą wtyczkę...

Nim piorun fioletowy, wyjący, trafia go wprost.''',
"2859": '''[{0}] podnosi kabel i podłącza go do owcy.

Gwałtowne kepki iskier zapełniają twoje pole widzenia przez krótką chwilę.

Owca wyje strasznie przez dłuższą chwilę, po czym cichnie, z zamkniętymi oczami.

[{0}] przypatruje się cichej owcy. Cichej jak we śnie.

[{0}] wraca do bitwy, ciało oparzone od piorunów.''',
"2860": "Czy da się stawić opór temu smutkowi?",
"2861": '''Ponowne założenie maski przywołuje żarliwe emocje, które powoli sączą się w serce.

Smutek przebił się przez zamęt gorącej bitwy; jego gęsty ciężar wbija się głęboko, głęboko w twoje emocje.''',
"2862": '''Ulewę smutku zmiotła Grzeszników w jeszcze głębszą przepaść.

Lecz bankiet wciąż trwa...

Grzesznicy tłumią smutek i ruszają naprzód.''',
"2863": '''Ucisk smutku w sercu powoli słabnie.

Bankiet wciąż się nie skończył.

Grzesznicy każdy po kolei biorą się w garść i znowu strząsają smutek.''',
"2864": "Kto poruszy temat wisiorka?",
"2865": '''\'Stop.\'

\'Ja już nawet nie pamiętam. Nie potrafię nawet sobie przypomnieć, czy w ogóle istnieli.\'

'Lecz wy... wy wciąż pamiętacie swoich bliskich.'

'Rozsadzę wam czaszki. Każdego z was, bez wyjątku.'

Na szyi strzelca wisi stary wisiorek.

Być może to on stanie się kluczem do rozwiązania tej bitwy.''',
"2866": '''{0} mówi strzelcowi, by otworzył wisiorek wiszący na jego szyi.

Zamiast posłuchać, strzelec chwyta wisiorek i chowa go w pięści, uśmiechając się i celując w nas lufą karabinu.

'…….'

Odrzut trząsie wisiorkiem.

Lecz strzelec wciąż naciska spust. Nic się nie zmieniło.''',
"2867": '''{0} mówi strzelcowi, by otworzył wisiorek wiszący na jego szyi.

Strzelec chwyta wisiorek i otwiera go, jakby pociągnęła go jakaś niewidzialna siła... po czym ryka, zaciskając mocno na broni.

'Nie...! Nie chcę ich pamiętać! Ja... nie chcę pamiętać tych, których kochałem!'

'Oh... proszę... przestań się uśmiechać. Mówiłem, przestań się uśmiechać!'

'Odejdź mi od uszu! Zamilcz!'

Strzelec naciska spust, jego głos nasycony udręką...

Lecz siła skryta w pociskach w międzyczasie mocno osłabła.''',
"2869": "Róża pragnie więcej krwi.",
"2870": '''"Król broni, co? Brzmi super, ale... chyba przesadziłeś z komplementami."

Tak... Prawie jakby twoje serce w tym nie uczestniczyło.

"No tak, czy naprawdę musiałeś też okrzykiwać go królem?"

Może {0} przesadził z komplementami.

Kilka osób patrzy na nas z zakłopotaniem.

"Cóż... dobrze. Rozumiem, co masz na myśli. Miecze są rzeczywiście najlepsze, hm?"

Ich wódz nalewa {0} drinka.

Musiał być nieoczekiwanie pyszny; {0} błyskawicznie opróżnił kielich.''',
"2871": '''"No właśnie tak jest!"

"Ha ha! Tak, nie mówimy, że inne bronie są słabe. Po prostu miecze mają w sobie coś naprawdę świetnego, prawda?"

"Ostrza rzeczywiście robią wrażenie. Prawda, chłopaki?"

Bar wypełnia się wiwatami i wrzaskami gości po decyzji {0}.

Właśnie gdy mieliśmy się pożegnać, po podzieleniu się namiętnymi przemyśleniami o tej gałęzi broni siecznej...

...kobieta, która wyglądała na ich liderkę, zostawiła coś na stole.

"Dziękuję, że ich wysłuchaliście. Weźcie to ze sobą, za wasz trud."''',
"2872": "Znacie się na rzeczy",
"2873": '''"Oh..."

"Świetnie i owszem, ale co to za ton, co?"

"Myślisz, że jesteśmy głupi? Myślisz, że jesteśmy głupi, cwaniaku? Chodź tu."

Dwaj zaczęli bić {0}.

Błyskawicznie wyrwaliśmy {0} z tego nagłego wybuchu przemocy i umknęliśmy.''',
"2874": '''"Oh..."

"Chyba jednak tak. Jedyną opcją jest wojna, co? Widzę, że masz teatralną żyłę."

"Jesteś zabawny. Masz trochę czasu?"

Dwaj wlekli {0} do baru i wypuścili go dopiero po kilku drinkach.

{0} wrócił z kielichem w dłoni.''',
"2875": "Chyba tak",
"2876": '''"...Odwiedzić <i>tego palanta</i>?"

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
"2877": '''"...Mówisz szczerze?"

{0} zrobił wszystko, co mógł, by sprzedać tę sztukę, lecz zdaje się, że jego gra była nie dość przekonująca...

"Zaraz, ci ludzie wyglądają podejrzanie..."
"Słyszałem, że łobuzy Blade Lineage tułają się poza S Corp., żyjąc z ręki do usta i żebrząc o marne kontrakty."
"Wtedy te nędzniki mogą im pomagać, co?"
"Nawet jeśli nie... i tak dostaniemy parę monet za trud."

Ch'unokkuny wyciągnęły ciemnoczerwone liny przewiązane w poprzek piersi, po czym powoli zbliżali się do nas...''',
"2878": '''"Więc tam poszedł, co... Dzięki za pomoc!"

Gdy grupa Ch'unokkunów pędem ruszyła w wskazanym przeze mnie kierunku, mężczyzna wyczołgał się ze snopów siana.
Widząc, że Ch'unokkuny odeszli, kilku przechodniów podeszło do niego i przekazało podziękowania.

"Ładna robota, ładna, przyjacielu!"
"Niechaj te wstrętne Ch'unokkuny nie zabiorą szlachetnego złodzieja, złodzieja ludu!"
"Wszyscy oni to nędznicy, mówię! Nędznicy! Tak najedzeni, podczas gdy my głodujemy... Założę się, że roniliby ryż, gdyby ich rozpryć!"

Odpowiedział na ich wdzięczność uprzejmym ukłonem, po czym podszedł do nas.

"Dziękuję wam... Nie spodziewałem się, że cudzoziemcy mnie osłonią."

"Kim jestem? Cóż, nie mam imienia do podania, ale zdaje się, że prosty lud zaczął nazywać podobnych mi 'Blade Lineage'."
"Kradnę jedynie worki ryżu, które ukradli skorumpowani urzędnicy... i zwracam je tam, gdzie ich miejsce. Tak jak niegdyś czynił Mentor, Kim w bambusowym kapeluszu."

"...Achum!"

Cichy, skwaszony kaszlnięcie Kima rozległo się nieśmiało.

"Czas już iść... Za długo się zatrzymałem i już mnie ścigają."

Pomimo pośpiechu poprosił nas, byśmy chwilę zaczekali, po czym pogrzebał w worku na plecach i wyjął kilka pakunków jedzenia.

"Weźcie je. To niewiele, ale powinno wlecić w brzuch tym w drodze. Wdzięczność i zemsta, w końcu, mają wspólną cechę — obie są długami do spłacenia, co?"

Po tych słowach rozpłynął się w cieniach.''',
"2879": "Przeszłość Kima w bambusowym kapeluszu 4",
"2880": '''{0} podniósł broń, wymierzając ją w mężczyznę w groźny sposób. Lecz właśnie wtedy...

"Bezużyteczny pies. Miałeś jedną robotę — przemycić to ze składowej! Czemu tak się kręcisz?!"

Kilkoro kolejnych mężczyzn, wszyscy z mieczami przy pasach, wyskoczyło z ciemnych zaułków, jakby czekali w ukryciu, patrząc.

"N-no, ja..."
"A co to za gnida?! Nie mogliście znieść rozkazów, co? Sprowadziliście ludzi, by osłaniali wam tyłki?!"

Stara kobieta i jej syn stali wryci w miejscu, strach i zmieszanie malowały się na twarzach. Widząc ich, Kim w bambusowym kapeluszu wtrącił się.

"Jestem tylko nieszkodliwym przechodniem..."
"Lecz wasze krzywe i złe usposobienie zatrzymały moje stopy — a teraz muszę jeszcze porozprawiać."

"Krzywe...? Łajdaku, jak śmiesz spoglądać z góry na naszą szlachetną sprawę?!"
"Jeśli człowiek opuściłby dom i nazwałby siebie Blade Lineage, musi opróżnić swój spichlerz do ostatniego ziarna ryżu dla mniej szczęśliwych!"
"Nasz Mentor weźmie to, co zebraliśmy, i sprawi, że zostanie sprawiedliwie podzielone między potrzebujących!"

"Oh? Aż tak?"
"Zlecenie od tego tak zwanego Mentora Blade Lineage, co?"

"Wątpicie w nas?!"

"Aeng-du, sądzę, że słyszę o tym pierwszy raz. Masz jakieś wspomnienie?"
"Żadne, Mentorze. To bezsensowne szczekanie psów nie porusza mojej pamięci — choć na ulicy mówi się o łobuzach i łotrach, którzy przywłaszczyli sobie imię Blade Lineage dla rozbojów."

"...Każdy, kto podniósł klingę, może nazywać siebie Blade Lineage, tak."
"Lecz widok ich używania mojego imienia jako pretekstu do tej żałosnej interesowności, to... trochę gryzie."
"A gdy pomyślę, że przywłaszczyli sobie imię, które nosili moi towarzysze, którzy szli przy mnie i dzielili mój cel, ci, których ściąłem... To... <i>to</i> doprowadza mnie do szału jeszcze bardziej."

Kim w bambusowym kapeluszu dobył miecza jednym płynnym ruchem i wymierzył w nich ostrze.''',
"2881": '''{0} podniósł broń, wymierzając ją w mężczyznę w groźny sposób.

Mężczyzna zdawał się skulić ze strachu. Niestety, stara kobieta, która kłóciła się z mężczyzną, przeraziła się równie mocno...

Chwilę później mężczyzna wyrwał worki i zniknął w ciemnych zaułkach.

"...Ck."

Zdawało mi się, że słyszę, jak Kim w bambusowym kapeluszu cicho cmoka.

Powiedzieliśmy kobiecie, że możemy odzyskać jej worki, lecz ona wypuściła jedynie ciężki, zmęczony wzdych. To jej syn, powiedziała, więc nie trzeba iść tak daleko.

Zapytaliśmy ją o pełny obraz sytuacji. Powiedziała nam, że jej syn był kiedyś jasnym młodzieńcem, utalentowanym zarówno w piśmie, jak i w szermierce. Lecz pewnego dnia wybiegł z domu w popłochu, mówiąc, że musi służyć szlachetnej sprawie — jakby opętanie zrobiło sobie z jego umysłu dom.

Od tamtej pory wracał do domu od czasu do czasu, by wywęsić rodzinny worek ziarna i to, niewiele mienia, jakie domowi pozostało.

"...Tacy właśnie są Blade Lineage."
"Gdy ludzie gromadzą się pod jednym sztandarem, by utworzyć Syndykat, łobuzy znajdą swoją drogę do środka. Mogą nazywać siebie Blade Lineage, lecz w prawdzie nie są niczym lepszego od bandytów i rozbójników."
"...Moja odraza do takich typów nie pozwalała mi trzymać ich blisko, lecz i ja nie byłem duszą sprawiedliwą. Nie do mnie ich powstrzymywać, ani nie miałem powodu."

Stara kobieta prosiła nas, byśmy zobaczyli, czy jej syn żyje pod czyjąś piętą, i przekonali go do powrotu do domu, gdybyśmy kiedyś mieli go spotkać.

Potem zaprosiła nas na ciepły posiłek, mówiąc, że choć ma niewiele do zaoferowania, nie poprosiłaby nas o taką przysługę bez napełnienia naszych brzuchów.

Kim w bambusowym kapeluszu mruknął, że nie powinniśmy od niego oczekiwać zajęcia się sprawą. Lecz być może to, co widział, siedziało mu źle, bo przez cały posiłek nosił skwaszoną minę.''',
"2882": "Przeszłość Kima w bambusowym kapeluszu 5",
"2883": '''W oka mgnieniu trzepot skrzydeł Ardor Blossom Moth pochłonął naukowców, nim {0} zdążył zareagować.

...Po czym, powoli, Anomalia obróciła się ku nam.''',
"2884": '''{0} dołączył do naukowców i zręcznie pomógł stłumić Ardor Blossom Moth.

"Dziękujemy. Prawda jest taka, że ten sprzęt E.G.O wciąż przechodzi kalibrację. Trudno się go używa do Tłumienia..."

"Wielu z nas skończyłoby ciężko rannych, gdybyście nie wkroczyli. Jesteśmy wdzięczni za pomoc, naprawdę."

Naukowcy przekazali nam sprzęt E.G.O, który wciąż był testowany, nazywając go "małym znakiem wdzięczności".

"Wierzcie mi, przyda się. Och, i będzie miło, jeśli przetestujecie sprzęt i dacie znać naszemu zespołowi badawczemu, jak sobie radzi na zewnątrz."''',
"2885": "Ardor Blossom Moth — Naruszenie Izolacji",
"2886": '''{0} próbował otrząsnąć naukowców, lecz czar był zbyt silny — nie chcieli dojść do siebie.

Może błądzenie korytarzami bez założenia odpowiedniego sprzętu E.G.O doprowadziło ich do tego nieszczęsnego losu...

W końcu nie mogliśmy zrobić nic innego, niż patrzeć, jak Faelantern rzeźbi naukowców, zbyt zaczarowanych, by pomyśleć o ucieczce.

...Przynajmniej osaczyliśmy Anomalię. Stłumienie jej będzie najmniejszym, co możemy uczynić ku ich pamięci.''',
"2887": '''{0} powinien być bardziej niż zdolny przywrócić zaczarowanym zmysły i bezpiecznie wyśledzić uciekinierkę, by ją stłumić.

"*westchnienie* To nie pierwszy raz, gdy ta istota narusza izolację — mamy wszystkie dane, a jednak tu jesteśmy."

"Wielu z nas skończyłoby ciężko rannych, gdybyście nie wkroczyli. Jesteśmy wdzięczni za pomoc, naprawdę."

Naukowcy przekazali nam sprzęt E.G.O, który wciąż był testowany, nazywając go "małym znakiem wdzięczności".

"Wierzcie mi, przyda się. Och, i będzie miło, jeśli przetestujecie sprzęt i dacie znać naszemu zespołowi badawczemu, jak sobie radzi na zewnątrz."''',
"2888": "Faelantern — Naruszenie Izolacji",
"2889": '''"Myślałem, że się otworzy..."

{0} usiłował przez całkiem długo, lecz drzwi nie dawały oznak ruchu.

W pewnym momencie pojąłem, że marnujemy zbyt wiele czasu, forsując drzwi, nawet nie wiedząc, co może czekać w środku.

...W końcu poklepałem {0} po plecach dla otuchy i zdecydowałem, że ruszamy dalej.''',
"2890": '''Nie było to łatwe, lecz w końcu {0} zdołał rozchylić drzwi.

A w środku rozsypane były zeschnięte ślady krwi i ślady rozpaczliwej walki.

"...To chyba identyfikator pracownika."

Przyjrzałem się małej plastikowej karcie, którą przyniósł Grzesznik.

Krew zaschła na karcie tak grubymi warstwami, że nie dało się odczytać ani twarzy, ani imienia.

...Chyba najlepiej będzie ją na razie zatrzymać.''',
"2891": "Rozwinięcie po wyborze",
"2892": "Kto wystąpi?",
"2893": '''"Hm, zbyt duże obciążenie dla ciała, co? Chyba to nie był dla ciebie dobry wybór."

Naukowiec marszczy brew, wyraźnie niezadowolony z wyników.

{0} też krzywi minę — lecz głównie z bólu.

"Cóż, może potrzeba ci czasu, by się do tego przyzwyczaić. Weź to ze sobą i spróbuj się oswoić."

"Przymierz go parę razy, a jeśli uznasz, że nie do zniesienia, przynieś mi go z powrotem."''',
"2894": '''"Oho, ciekawa reakcja. Znośna synchronizacja również."

Może naukowcowi spodobało się to, co zobaczył?

Po skrobaniu swoich obserwacji na rozmaitych kartkach naukowiec wypuścił {0}.

{0} zdjął sprzęt i podstawił go naukowcowi do zwrotu, lecz ten odmachał ręką.

"Ten sprzęt chyba pasuje do ciebie idealnie. Zabierz go ze sobą."''',
"2895": "To my jesteśmy 'próbkami'.",
"2896": '''Twarz {0} marszczy się w bruzdy wstrętu, ledwie wziął łyk eliksiru od naukowca.

Wygląda na to, że {0} czuje się bardzo źle — co gorsza, nie potrafi przestać zwracać na smak.

"Wyniki testu klinicznego chyba są porażką... Przykro mi."

"Weź przynajmniej to. To jeden z naszych najnowszych leków."''',
"2897": '''Twarz {0} rozświetla się zaskoczeniem, ledwie wziął łyk eliksiru od naukowca.

Eliksir zdaje się zdjąć z {0} ogromną część ciężaru — oczy aż lśnią.

"Test kliniczny zakończył się sukcesem. Dzięki za wolontariat."

"Proszę, weź to. To jeden z naszych najnowszych leków."''',
"2898": "Zjedz to.",
"2899": "Kto przyjmie?",
"2900": '''"Chyba spróbujcie udawać choć trochę zapału, co?"

"Cóż, przynajmniej doprowadzimy was do pełni sił. Nie krzywiącie się tak."

Kilkoro naukowców podeszło do Grzeszników i zaczęło ich przeglądać.

Gdy krótki czas minął, Grzesznicy wrócili do pełni formy.''',
"2901": '''"Lubię widzieć należny zapał. Tak... Podoba mi się wasza postawa. Weźcie to ze sobą."

"Przyda się w waszych badaniach."

Po wręczeniu nam sprzętu kilkoro naukowców podeszło do Grzeszników i zaczęło ich przeglądać.

Gdy krótki czas minął, Grzesznicy wrócili do pełni formy.''',
"2902": "Przyjmij i prowadź badania.",
"2903": "Komu zlecić poszukiwania?",
"2904": '''Spostrzegłszy coś, {0} wskazał miejsce na ścianie.

W szczelinie między niezliczonymi naskrobanymi literami, gdy ostrożnie wsuwam tam rękę...

Na czubku palców czuję leczone ampułki poplamione krwią.

Czy może toczyli się o nią spory?

Wokół ampułki pełno śladów rozpaczy i śmierci.

Użyliśmy ampułki i odeszliśmy, lecz miny Grzeszników nie wyglądają wcale najlepiej.''',
"2905": '''Spostrzegłszy coś, {0} wskazał miejsce na ścianie.

W szczelinie między niezliczonymi naskrobanymi literami, gdy ostrożnie wsuwam tam rękę...

Na czubku palców czuję kartę, którą ktoś chyba tam schował.

Przyda się może później.''',
"2906": "Rozglądaj się uważnie.",
"2907": '''{0} skaleczył rękę, usiłując odrwać sprzęt od trupich szlamów.

"...Może uda się go uruchomić, jeśli znajdziemy obwód 7B."

Jeden z Grzeszników rzuca propozycję. Robiąc to, można jednak jeszcze bardziej obciążyć poszkodowaną dłoń {0}.

Czy warto włożyć w to trud?''',
"2908": '''{0} zdołał idealnie odrwać sprzęt od krwi i szlamów.

"Ah..."

Lecz coś chyba się popsowało przy tym, bo rękawica nie działa.''',
"2909": "Użyteczny kawał sprzętu nosi agent oczyszczania W Corp., zamieniony w Bloodbaga.",
"2910": '''"Jeszcze tylko trochę..."

Właśnie gdy wydawało się, że to się kończy...

"...! Atak wroga, Wykonawczy Zarządco!"

Za długo się zwlekali, i Bloodbagi zawężają na nas krąg.''',
"2911": "{0} w końcu odnalazł uszkodzony obwód i zdołał go naprawić.",
"2912": '''Gdy między Bloodbagami powstała szpara, wysłano {0} na pomoc.

"Chyba za dużo na jedną osobę..."

Nawet po oczyszczeniu Bloodbagów, które cisnęły się na nas, bitwa agenta i {0} nie wykazywała oznak końca...

Na szczęście nasza niezwłoczna pomoc dla {0} pozwoliła ocalić agenta W Corp.

"Ja się wycofuję. Weźcie to — to niewiele, ale mam nadzieję, że pomoże."''',
"2913": '''{0} wysłano na pomoc, gdy tylko Bloodbagi odsłoniły szparę w swoim szyku.

...Na szczęście i u nas, i u agenta sprzątanie zakończyło się bez problemu.

"Dziękuję, że wkroczyliście! Jeszcze chwila i ja też zamieniłbym się w takiego potwo—"

Przerażony tym wyobrażeniem agent urywa w połowie i zmienia temat.

"Ja się wycofuję. Weźcie to — to niewiele, ale mam nadzieję, że pomoże."''',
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
print(f"parts_29.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
