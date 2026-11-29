# -*- coding: utf-8 -*-
# fala4 parts_32: AbEvents seq 3110-3205 (braki: 0). a1c8p2: słoiki, wiersze Hongyuan, komnata tajemnic (artefakty rodów Shi/Wang/Xue/Jia), pojedynki. a1c9p1: zapiski o Faelantern (Hohenheim, Moses/LCD, Ezra, Blue Fairy). cultivation: Xichun, Heishou (You/Wu), Xueyan Blade, Jia Mu, lekcje Zhi(智)/Yong(勇)/Ren(仁), czarny rynek D8. pilgrimage (Arknights): Amiya, Mayors, Irene, Rhodes Island, Sea Terrors, Hand of the Saint, moduły Little Handy.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_32.txt"
OUT = ROOT / "fala4" / "parts_32.json"

RAW = {
"3110": "Rozbijamy słoik.",
"3111": '''Otwieranie i przeglądanie tych podejrzanych słoików to niepotrzebne ryzyko.
Pozostawienie ich tutaj zagrozi nie tylko nam, lecz... także każdemu, kto się z nimi zetknie.

Po chwili namysłu postanawiamy rozbić wszystkie słoiki w tym pokoju.''',
"3112": '''<i>Ura jest cyklem odwetowym o nieskończonym ciężarze,
każde spotkanie i ponowne zjednanie niezmiennym losem;
toteż karma poprzedniego życia mierzy pobyt w świecie przed ostatnim lotem.</i>

<i>Bogactwo u schyłku życia to fortuna najrzadsza;
którzy to pojęli, opuszczają dom dla świątyń,
a którzy się jej skusili, czas swój trawią na próżno.</i>

<i>Ptaszki najedzone ziarnem fruną z powrotem do lasu;
pole białego śniegu pozostaje czyste, ani śladu stopy nie zmaże jego nieskazitelności.</i>

'Widzę kandydata, który przed chwilą stracił kupę monet!'
'Ktoś z publiczności chce dać wam szansę na odwrot!'
'No cóż... Wygląda na to, że trzeba wysłać wam drewniane laleczki, by odzyskać stracone monety!\x27''',
"3113": "Podejmujemy walkę.",
"3114": '''Musimy odzyskać stracone monety. Podejmijmy walkę z drewnianymi laleczkami.
Grzesznicy i ja jesteśmy zgodni.''',
"3115": "Nie podejmujemy walki.",
"3116": "W tym momencie odpoczynek jest nam ważniejszy niż monety.",
"3117": '''<i>Strumienie czerwienią się od opadłych płatków,
a niewypowiedziany smutek staje się ogromnym, niezliczonym systemem korzeni;
toteż nierozwiązana uraza winą obarcza jedynie wiosenny wietrzyk.</i>

W pokoju stoją dwa wielkie słoiki, a nad nimi wiszą dwie tajemnicze przyrządy.
Ledwie zbliżamy się do słoików, z głośników rozbrzmiewa donośny głos prowadzącego.

'Kolejna okazja, by zdobyć monety!'
'Warunki są proste: pozostajcie w słoikach tak długo, jak zdołacie.'
'Jeśli wyślecie członka rodu, którego trudno speszyć, monety same wpadną wam w ręce! Łatwe, prawda?\x27''',
"3118": "Wybieramy Grzesznika.",
"3119": '''<i>Wiosenny sen rozprasza się jak chmury na wietrze,
a opadłe płatki odpływają na strumieniu;
toteż każdemu synowi i córce zadajemy pytanie:
czemu szukać i błądzić za tak daremnym cierpieniem?</i>

W tym pokoju stoi inny kandydat.
W momencie, gdy przekraczamy próg, drzwi zatraskują się za nami, a z głośników znów rozbrzmiewa donośny głos prowadzącego.

'Pokonajcie przeciwnego kandydata, a czekać będzie na was szansa odnalezienia nowej drogi z <i>jeszcze lepszymi</i> okazjami!'

'Lecz... nie chcemy, by ta walka była nudnawa, prawda? Dodajmy zmiennych.'

Z ciężkim stukotem z podłoża zaczyna sączyć się podejrzany dym. Grzesznicy, którzy go natchnęli, zaczynają głośno kaszleć.
...To nie może skończyć się dobrze.''',
"3120": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje monety i otwiera nową drogę na mapie.",
"3121": "Pokonajmy wrogów szybko, nim Grzesznicy poniosą zbyt ciężkie straty.",
"3122": '''Użyj Karty Wstępu, by otworzyć drzwi i wyjść.
<size=75%><color=#a16a3b>Wybór odblokowany z 'Czerwoną Kartą Wstępu'</color></size>''',
"3123": "Nowa droga otwiera się na mapie",
"3124": '''To nie jest dobry moment na walkę z innym kandydatem.

Gdy głowimy się, czy istnieje jakieś wyjście, dostrzegamy zamek z czytnikiem kart.
Hej, może możemy użyć karty wstępu, którą dał nam kandydat spotkany wcześniej.
Na wszelki wypadek przykładam kartę do czytnika.

<i>Wejście zatwierdzone.</i>

Drzwi otwierają się z piknięciem.
Gdy tylko drzwi się otwierają, wymykamy się z pokoju razem z Grzesznikami...
... i oddalamy, nim drugi kandydat nas spostrzeże.''',
"3125": ''''Cóż, jakimkolwiek sposobem dotarliście do tego pokoju... należą się gratulacje!'
'Jako nagroda za odnalezienie tej tajnej komnaty... proszę zabrać pomocny artefakt! Tylko jeden, jasne.`
`Co więcej... niektóre artefakty mogą być niedostępne dla tych, którzy nie mają dość monet!'
'Proszę wybierać rozważnie. To bezcenne artefakty wielkich rodów.'

Który wybieramy?''',
"3126": "Artefakt rodziny Shi",
"3127": '''Otwieram skrzynię skrajnie po lewej.
W środku topór — ten sam, którym posługują się ludzie rodziny Shi.

O ile pamiętam, ten topór zdołuje się naładować i wywołać potężne fale...
Przyda się Grzesznikom.

Bierzemy artefakt i opuszczamy pokój.''',
"3128": '''Artefakt rodziny Wang
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 10 lub więcej monet</color></size>''',
"3129": '''Otwieram drugą skrzynię od lewej.
W środku talizman — ten sam, którym posługują się ludzie rodziny Wang.

Każdy z tych talizmanów zdaje się mieć specjalną moc... będą z pewnością poręczne.
Przyda się Grzesznikom.

Bierzemy artefakt i opuszczamy pokój.''',
"3130": '''Artefakt rodziny Xue
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 20 lub więcej monet</color></size>''',
"3131": '''Otwieram drugą skrzynię od prawej.
W środku podao — ta sama broń, którą posługują się włóczęgowskie wojowniki rodziny Xue.

Olkbrzymi miecz, lecz... wymachiwali nim, jakby ważył tyle co piórko.
Przyda się Grzesznikom.

Bierzemy artefakt i opuszczamy pokój.''',
"3132": '''Artefakt rodziny Jia
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 25 lub więcej monet</color></size>''',
"3133": '''Otwieram skrzynię skrajnie po prawej.
W środku Bolus pięknej barwy od rodziny Jia.

Skoro to jedna z Singularities H Corp., powinien mieć imponujące właściwości.
Przyda się Grzesznikom.

Bierzemy artefakt i opuszczamy pokój.''',
"3134": '''Czy my <i>musimy</i> oddawać nasze monety?
Dlaczego by po prostu ich nie skatować i nie zabrać naszych monet z powrotem?
A właściwie... hej, nic nie stoi na przeszkodzie, by skatować ich i zabrać także <i>ich</i> monety!

Pytanie brzmi... czy powinniśmy?''',
"3135": "- Rozpoczyna Spotkanie bojowe. Zwycięstwo daje monety.",
"3136": ''''Kolejny dzień, kolejna znakomita demonstracja wybornie rozeznanej decyzji, Wykonawczy Zarządco!'
'Szeleste... Managerze Esquire... gdzież dopuszczasz się takiej nikczemności...?'

Grzesznicy komentują moją decyzję, po czym ruszają na przeciwnego kandydata.''',
"3137": "Wycofujemy się.",
"3138": '''Wygrali tę grę uczciwie i zgodnie z zasadami. Przyjmijmy porażkę z godnością i ruszajmy dalej.

Zostawiamy monety i oddalamy się, choć niezbyt chętnie.''',
"3139": '''<i>Radość i śmiech to jedynie złudy.
Smutek i żałoba to także jedynie złudy.
Chciwość, tęsknota i żądza to tylko przejawy pustki.</i>

W wąskim korytarzu natykamy się na klan innego kandydata.

'Śmiało, możecie się zmierzyć, lecz... za zgodą obu kandydatów...'
'Myślę, że potrafimy obrócić tę bitwę w ciekawszą grę.'
'Decyzja należy jednak do was obojga!\x27''',
"3140": "Walczymy.",
"3141": '''Nie trzeba hazardzić, skoro i tak najpewniej mamy przewagę.
Postanawiamy walczyć, jak zawsze.''',
"3142": '''Stawiamy zakład.
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 5 lub więcej monet</color></size>''',
"3143": "Test z Przewagą Żądzy i Ochłoty. Sukces daje monety, porażka je zabiera.",
"3144": '''"C-czaruj. Co się dzieje z tą rzeczą? Nie czuję, by to była ta sama istota, którą spotkaliśmy w Mirror Dungeon!"
"... Gdy się głębiej przyjrzeć, zdaje się lustrzanym odbiciem tej z Refraction Railway."

"... Prawdą jest, że Hohenheim żywi pewne zainteresowanie tą dziedziną..."

"Nie jest tak wielkim geniuszem, by tę ciekawość przełożyć na rzeczywistość."
"To jak to w takim razie możliwe...?"

"Zaraz— ktoś to tu zostawił."
"Hm. Wygląda na wyrwaną stronę zapisków. Pokryto ją fluorescentową farbą, by łatwiej było ją spostrzec."

Ktokolwiek ją zostawił, nie mógł wiedzieć, że nadejdziemy. To chyba zapiska dla ewentualnych ocalałych.
Nie ma powodu, by jej nie czytać.

- Zapis Obserwacji: Nieprawidłowości
Autor: Moses, lider Zespołu Śledczego LCD w terenie

Ta istota nagle wymknęła się z jednostki izolacji w trakcie napastu.
Czytelników tej zapiski należy ostrzec: istota wykazuje nieprawidłowości wcześniej nieobserwowane.''',
"3145": "Czytamy zapis dalej",
"3146": '''Gdy w Obiekcie Badawczym zginęła znaczna liczba pracowników, Faelantern naruszył izolację.

Według protokołów kontroli Anomalii LCE takie ucieczki zdarzają się — jak wiadomo — tylko wtedy, gdy pracownik o z natury niskim uzdolnieniu wykazuje Dostrojenie przekraczające 75% z LCE E.G.O::Faelantern, albo gdy wynik pracy zarządczej oceniono powyżej "Bardzo Dobry".

Faelantern, którego ucieczkę wywołały śmierci wokół niego, odbiegł od spodziewanego wzorca polowania na zaczarowane ofiary pojedynczo — zaczął pożerać wiele celów naraz.
Przypuszczalnie istota pojęła, że jej zapasy pożywienia gwałtownie się wyczerpują.

Po tym, jak Ezra zniszczył wab... sprostowanie: po tym, jak Ezra dwukrotnie zniszczył jednostkę wabiącą (oznaczoną w Dzienniku Obserwacji LCB jako "Blue Fairy"), agresywność Faelantern znacząco wzrosła. W tamtym momencie Ezra nie podlegał już jej czarowi.

Na podstawie tych obserwacji zdołałem ustanowić hipotezę: każdy, kto przygląda się "Blue Fairy" przez co najmniej 7 sekund, a następnie natychmiast niszczy jej głowę, staje się odporny na jej wpływ. Ponieważ efekt dotyczy wyłącznie niszczącego, informacja ta może niewielu badaczom się przydać; niemniej zapisuję ją, by móc sięgnąć, gdy zajdzie potrzeba.

Aneks: Gdy Faelantern wykrył tylko jedną osobę, nie próbował jej czarować — wydawał się na tyle czujny, by jedynie się jej przyglądać. Ze względu na małą próbę konieczne będą dalsze potwierdzenia.

"To całkiem pokaźny zbiór przydatnych wskazówek."
"Cóż... Chyba mam już przybliżone pojęcie, jak się z nim rozprawić."

<...Dobrze. Opierając się na tym zapisie, spróbujmy stłumić go ponownie.>''',
"3147": '''"Hej, trafiliście idealnie w porę. Słuchajcie, potrzebuję waszej rady."

Weszliśmy do pokoju, gdzie dwa Heishou gniotły się wzrokiem — wyłupiaste oczy obu były przekrwione i ewidentnie złe.

Wyjaśniono mi, że Heishou odgałęzienia You, w służbie Xichun, wdało się w utarczkę z innym Heishou.

"... I to niemal cała historia. Dobrze, że oboje pochodzą z moich odgałęzień. Inaczej prosta kara by nie wystarczyła."

Jak mówiła Xichun, postanowiono ukarać Heishou odgałęzienia You, które zaczęło bijatykę.

"Jak mam się do tego zabrać?"''',
"3148": "Odbierz Heishou - You jego szpon — Xueyan Blade.",
"3149": "Test z Przewagą Gniewu i Ochłoty. Sukces daje podarunek E.G.O Poparzenia.",
"3150": "Skazać Heishou na tygodniowy areszt w pętach.",
"3151": '''"... Hm, tak. O tym samym myślałem."

Xichun skazała Heishou na areszt.

"Wasza wola jest moim rozkazem. Taki incydent już się nie powtórzy, obiecuję.

Heishou odgałęzienia You chętnie związało sobie ramiona.

... Xichun chyba nie jest zadowolona z tego rozstrzygnięcia.''',
"3152": '''Jedne popołudnie po lekcjach.

Xichun zaprosiła Grzeszników do swojego gabinetu.

Gdy jeden z Grzeszników dopytuje o leżący na podłodze kawał czerwonej tkaniny, Jia Xichun tylko ciekawsko kręci głową.

"To nie moje. Dziwne... Myślałem, że pozbyłam się wszystkich rzeczy dawnej Jia Mu..."

Czerwona tkanina była przesiąknięta złowrogą, splamioną krwią.''',
"3153": "Oferujemy zabrać ją, jeśli nie ma jej potrzeby.",
"3154": "Test z Przewagą Dumy i Ochłoty. Sukces daje podarunek E.G.O Cięcia.",
"3155": "Mówimy jej, że jej nie potrzebujemy.",
"3156": '''"Jasne. W takim razie pozbądźmy się tej rzeczy."

Jia Xichun, zaniepokojona obecnością płótna, wzywa służącego, by zabrał czerwoną tkaninę i spalił ją.

Na jej żądanie służący czyni dziwną minę... ale to chyba nie jest nic wielkiego.''',
"3157": '''To kolejny dzień lekcji Jia Xichun, która z całych sił stara się udowodnić swoje prawo do bycia głową rodziny.

Po lekcjach...

... Jia Xichun odwiedziła Grzeszników, którzy poprowadzili dzisiejsze zajęcia.

"Podrozajcie, czy to godziny konsultacji? Były rzeczy z dzisiejszej lekcji, których nie do końca zrozumiałam..."

Grzesznicy... a raczej nauczyciele, odwracają uwagę ku pytaniom Jia Xichun.''',
"3158": "Godziny Konsultacji Jia Xichun",
"3159": "Wyjaśniamy Zhi — Mądrość (智).",
"3160": "Wybierz, by zdobyć podarunek E.G.O związany z Zhi (智)",
"3161": '''"By pojąć, wedle jakich reguł i wyjątków poruszają się mobilne pokoje w Restructuring Days..."

"Nie opierając się na widoku, lecz podążając sercem, aż ruch się wypowie..."

"Toteż zamiast bólu cielesnego lepiej zadać wstrząs psychiczny..."

Kilku Grzeszników specjalizujących się w "Zhi" wysuwa się naprzód, by odpowiedzieć na pytania Jia Xichun.

Po kilku wymianach zdań Xichun przytakuje z pewnością siebie.

"Dziękuję. Gdy znów coś mi umknie, jeszcze zapytam.''',
"3162": "Wyjaśniamy Yong — Odwagę (勇).",
"3163": "Wybierz, by zdobyć podarunek E.G.O związany z Yong (勇)",
"3164": '''"Najpierw oddech i wytchnienie. Rozejrzyj się, pewno jest gdzieś wskazówka, po której dobre rzuty kością— Ach, to znaczy—"

"Tutaj~ liczy się rozmach. Nawet z paskudną ręką na stole uśmiechaj się bezczelnie, a..."

"No właśnie! Ważniejsze jest to, co siedzi w spojrzeniu..."

Grzesznicy specjalizujący się w "Yong" wysuwają się naprzód, by odpowiedzieć na pytania Jia Xichun.

Po kilku wymianach zdań Xichun przytakuje z pewnością siebie.

"Dziękuję. Gdy znów coś mi umknie, jeszcze zapytam.''',
"3165": "Wyjaśniamy Ren — Humanitarność (仁).",
"3166": "Wybierz, by zdobyć podarunek E.G.O związany z Ren (仁)",
"3167": '''"Leworęczne odbicie w lustrze to leworęczne odbicie, które nie umie przyjąć twego uścisku dłoni..."

"Jeśli mam mówić o zacnym Fixerze Yue Fei, zaiste, říci zdołam, że łączyła go z towarzyszami więź najwierniejsza..."

"Czyli trzeba patrzeć przez D.S., by R.D."

"... To znaczy, trzeba patrzeć oczami dziecka, by rozumieć dziecko, mówi."

Grzesznicy specjalizujący się w "Ren" wysuwają się naprzód, by odpowiedzieć na pytania Jia Xichun.

Po kilku wymianach zdań Xichun przytakuje z pewnością siebie.

"Dziękuję. Gdy znów coś mi umknie, jeszcze zapytam.''',
"3168": '''Czarny rynek Backstreets Dystryktu 8 pękał od ciekawych, lecz niebezpiecznych przedmiotów.

Bolusy dodające rozumu kosztem włosów.

Anamnaworm kogoś, kto kosztował wszelakich wykwintnych kuchni.

Lecz naszą uwagę przykuło...

"...? Co to tam robi?"

"Dante, to wygląda na paserstwo. Może zdołalibyśmy je... "zwinąć", jeśli wiecie, co mam na myśli?"''',
"3169": "Zganić kupca — oświadczyć, że sprzęt ukradziono nam",
"3170": "Test z Przewagą Lenistwa i Ochłoty. Sukces daje podarunek E.G.O Drgania.",
"3171": "Płacimy za sprzęt.",
"3172": "Wybierz, by zdobyć podarunek E.G.O Drgania",
"3173": '''Lepiej zapłacić po cichu, niż udowadniać, że to sprzęt z paserstwa.

"Wybór pański, goście."

Kupiec, zdając się chcieć jak najszybciej pozbyć problemu, sprzedał sprzęt za bezcen.

"Te... według potwierdzonych informacji przypominają sprzęt odgałęzienia \"Wu\"."

Wygląda na to, że zabraliśmy zgubiony sprzęt Heishou Pack - Wu Branch.''',
"3174": '''<i>Pewnego dnia zasiane przez niego ziarna pszenicy nie wykiełkowały.
Pewnego dnia przestał czuć między oddechami woń życia.</i>

<i>Toteż płynie pod prąd, polując na fale.
Szuka fal, karci je i ostatecznie doprowadza do ich zguby.</i>

Po tym, jak przez głębie Amiyi przesmyknęły się słabe wspomnienia,
rycerz Seaborn wymierza wielką włócznię w wynurzone Sea Terrors.

Drga, jakby czuł wstręt, lecz nie przestaje.

"Zagradzacie drogę i przykrywacie lądy."
"Nie wolno tak."
"To jest... ląd."

Rycerz i Sea Terrors nie zdają się być po tej samej stronie.
Może da się z nim porozmawiać?''',
"3175": "Przebijając się przez szał ryku, zwracamy się do rycerza.",
"3176": "Rycerz to też tylko wróg.",
"3177": '''<i>Morze odpowiada rycerzowi milczeniem.
I naszą odpowiedź przyjmie rycerz w milczeniu.</i>''',
"3178": '''Natarcie Grzeszników na rycerza słabnie.

Choć nie łączy nas z rycerzem nic wspólnego...
pod bladym światłem z jego rykiem rozlewa się lodowata samotność.

<i>Czym jesteśmy w jego oczach — falą czy skałą?
Morze moczy nasze połki, nie dając czasu na odpowiedź.</i>''',
"3179": "Ktoś musi stanąć przy skamieniałych Grzesznikach.",
"3180": "Trzeba szarżować na rycerza.",
"3181": '''Rycerz dosiada dziko rżącego konia.
Włócznia wzniesiona, rycerz dzieli fale i pędzi przez morze.

"Tak nie będziemy w stanie..."
"Zatrzymajcie go, proszę... choć na sekundę."

Irene wymierza działko ręczne w rycerza.
I cel, i wola falują w rytm fal.

<i>Potrzebujemy tylko chwili.
Powalajcie fale.
Celujcie w nogi, nie we włócznię.</i>''',
"3182": "Trzeba powstrzymać szarżę rycerza.",
"3183": "Trzeba się przyjrzeć sytuacji nieco dłużej.",
"3184": '''Rozpacz, której doświadczyła Mayors.

Obrzydzenie wobec złej woli ludzi.

I nadzieja na światło odnalezione między nimi.

Niezliczone emocje i wspomnienia wynurzają się na powierzchnię głębi Amiyi, po czym znikają pod nią.

A te wszystkie myśli, które przywołała Amiya, sączą się też do mnie bez filtrów.

"... Grzechy, które ludzie popełnili, nie znikną."

"Zła wola, którą nosi ludzkość, też będzie się rozprzestrzeniać bez końca."

"Lecz fale, które pani Mayors chce przywołać, by je zgasić..."

"... połkną ludzkość, cywilizację... i miasto, z którego pochodzicie."

"Uważam... że tak nie może być."

"Chyba że Dante i ludzie z Limbus Company tak sobie życzą."

To nie to samo, co wtedy, gdy wydobywałem E.G.O.

Zamiast światła przed nami zapada drobny cień mroku.''',
"3185": "Mayors, the Yearning Flotsam — pierwsze Zdarzenie Wyboru",
"3186": "Wyciągamy rękę w mrok.",
"3187": "Czuję przepływ dziwnej mocy.",
"3188": "Dziwna moc przepływa przeze mnie, po czym rozlewa się ku Grzesznikom.",
"3189": '''Fale porwały okna na przeszłość Mayors, rychło pożerając je z pola widzenia.

Wygląda to niemal tak, jakby Mayors i dungeon głębin — nie, ocean sam w sobie — zlewały się w jedno.

"Większość Zniekształconych, które spotkała drużyna autobusu, przybrała formę ogólnie pojętej 'istoty żywej'."

"Lecz nie ma nic, co powstrzymałoby formę Zniekształconego przed przełamaniem tej granicy — kształt może być dowolny, według pragnień jednostki."

"Jeśli jej Zniekształcenie będzie się dalej pogłębiać... może w końcu skorodować tę samą przestrzeń, w której stoimy."

Gdy łapaliśmy oddech, z drżącej głębi potoczyło się na ziemię kilka małych maszyn.

Chyba te tajemnicze maszyny z domu Mayors, które widzieliśmy, prześwitując jej wspomnienia.

Maszyny wciąż głośno buczały, jakby fale je połamały...

Na gniazdach po bokach maszyn widziały się rozmaite przyrządy.

"Choć wyglądają drogo... to w jakiej obfitości."

"No wiecie. Może jest jak ci Fixerzy, co to oszaleli na punkcie kupowania każdego nowego sprzętu prosto z Workshop."

"He, tu jest napisane... "Little Handy"."

"Struktura dziwnie podobna do "Hand of the Saint", którą przyniósł Inkwizytor."

"O rety! Czyż ta cudowna, tajemnicza maszyna zdoła wesprzeć nas w bitwach?!"

Rhodes Island, tamująca hordy Sea Terrors, na pierwszy rzut oka nie ma ani chwili wytchnienia.

Lepiej zabrać tylko jedną, a resztę pozostawić im.

Po krótkiej naradzie z Grzesznikami postanowiliśmy zabrać zaledwie jedną maszynę.''',
"3190": "Mayors, the Yearning Flotsam — drugie Zdarzenie Wyboru",
"3191": "Bierzemy tę z \"Wilderness Survival Module\"",
"3192": "Zdobądź wzrost Maks. PŻ i przyspieszony odzysk PŻ",
"3193": '''"Wykryto Wilderness Survival Module. Aktywuję rozkaz przetrwania."

Nie rozumiem dokładnie zasady działania, ale brzmi to zdecydowanie pomocnie.''',
"3194": "Bierzemy tę z \"Housekeeping Assistant Module\"",
"3195": "Wzmacnia efekty Hand of the Saint",
"3196": '''"Wykryto Housekeeping Assistant Module. Przełączam Hand of the Saint w tryb patrolowania."

Nie rozumiem dokładnie zasady działania, ale brzmi to zdecydowanie pomocnie.''',
"3197": "Bierzemy tę z \"Incremental Motion Firmware\"",
"3198": "Zdobądź efekt osłony przed Oszołomieniem",
"3199": '''"Wykryto Incremental Motion Firmware. Aktywuję rozkaz blokady."

Nie rozumiem dokładnie zasady działania, ale brzmi to zdecydowanie pomocnie.''',
"3200": "Bierzemy tę z \"Mini Decontamination Kit\"",
"3201": "Zdobądź efekt niweczący wpływ Nethersea Brand na Grzeszników",
"3202": '''"Wykryto Mini Decontamination Kit. Neutralizuję toksyczność Nethersea Brand."

Nie rozumiem dokładnie zasady działania, ale brzmi to zdecydowanie pomocnie.''',
"3203": "Bierzemy tę z \"External Upgrade Module\"",
"3204": "Zdobądź chwilowy wzrost mocy",
"3205": '''"Wykryto External Upgrade Module. Aktywuję rozkaz ataku."

Nie rozumiem dokładnie zasady działania, ale brzmi to zdecydowanie pomocnie.''',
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
print(f"parts_32.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
