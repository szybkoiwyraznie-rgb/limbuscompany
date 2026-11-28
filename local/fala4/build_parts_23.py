# -*- coding: utf-8 -*-
# fala4 parts_23: AbEvents seq 2231-2328 (Kromer Canto III, pioruny/stongowa, Lis Włóczykij, drewniany ludzik, Fairy Gentleman, Dongrang, ropucha, kukła, rzeźba, kura; ResultLog a1c5p3/a1c6p2 z tokenami %.../%)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_23.txt"
OUT = ROOT / "fala4" / "parts_23.json"

RAW = {
"2231": '''Podjęto próbę kontrataku na potwora.

Jednak, jak zwykle, atak minął się z celem, rozdrażniając wroga jeszcze bardziej.''',
"2232": '''Coś w jego otoczeniu się zmieniło!
Czy gniew sięga już zenitu?''',
"2233": '''Grzesznik wymierzył potężny atak oszalałemu wrogowi.
Wygląda na to, że nieoczekiwany ruch wprawił go w konsternację.

To może być nasza szansa.
Albo jeszcze większe zagrożenie…''',
"2234": '''Kto przyjmie ostry przyrząd Kromer na wprost?''',
"2235": '''Kromer udaje, że jest spokojna i zebrana.
Lecz gwóźdź w jej dłoni lśni jak sztylet, czekając, by rozedrzeć fasadę spokoju.''',
"2236": '''Kromer na moment się zachwiała, lecz zwinę uniknęła kontrataku.
Cofa się, jakby tego się spodziewała, i wpatruje się w nasze szeregi wzrokiem łowcy szukającego zdobyczy.

Ktoś musi paść ofiarą tej nienawiści i żądzy.''',
"2237": '''W spojrzeniu Kromer czuć coś złowieszczego.
Jej oczy płoną nienawiścią i żądzą!''',
"2238": '''Kromer dostała nieoczekiwanym kontratakiem.
Jej nienawistne oczy na moment utraciły ostrość.

Ostre narzędzie w jej dłoniach nie zdążyło nikogo przebić.
Upadło na ziemię w kojącym milczeniu.''',
"2239": '''Kto zdoła wykorzystać tę sposobność?''',
"2240": '''Kromer ciężko dyszy. Może to skutek uboczny przemiany.

Jej postawa jest chwiejna, a wzrok błądzi gdzie indziej.

Skoro jej skupienie jest zakłócone, być może zdołamy zadać krytyczny cios.''',
"2241": '''Grzesznik {0} krążył wokół ciała Kromer, by zbić ją z tropu.

"…A."

Lecz z jakiegoś nieznanego powodu Grzesznik {0} nagle zastygł na miejscu.

Czy to poruszenie z bliskiego widoku wijącego się ciała, czy strach wzbudzony oczami Kromer?

Dziecko wróciło, nie zdążywszy nawet dobyć broni. Wygląda na psychicznie wyczerpane.

Nie da się wiele poradzić. Trzeba walczyć z nią po dawnemu.''',
"2242": '''Kromer się męczy. Wkrótce odsłoni słabość.''',
"2243": '''Grzesznik {0} krążył wokół ciała Kromer, by zbić ją z tropu.

Wnet wyraźnie pokazała słaby punkt.
Grzesznik {0} nie przegapił tej szansy i wbił niszczący cios.

Wydawał się całkiem skuteczny. Głęboka, niezatarta rana została na ciele Kromer.
Czy to koniec?''',
"2244": '''Kto zdoła zatkać gardło?''',
"2245": '''Jego brzuch napełniła czerwona ciecz.
Wygląda, że może ją trysnąć w każdej chwili.
Wokół odciętej szyi widać bulgoczący rozbryzg krwi.''',
"2246": '''Grzesznik {0} pędem podbiegł i przeciął mu szyję.
Lecz skracanie już ciętego gardła nie osłabiło tej krwawej fali.

"Błąd."

Jeden z Grzeszników jęknął, lecz co się stało, to się nie odstanie.
Sposobność była tylko jedna — i przepadła.''',
"2247": '''Brzuch tej bezgłej rzeczy zdaje się rozdęty do granic.''',
"2248": '''Grzesznik {0} pędem podbiegł i spojrzał w górę, na szyję.
Grzesznik nie miał czym zatkać ciętego gardła.
Po krótkiej rozmyślności {0} użył broni, by rozpołowić brzuch.
Ciecz bezsilnie chlustnęła na ziemię, tracąc całą spiętrzoną siłę.''',
"2249": '''Kto upoluje te uciążliwe pioruny?''',
"2250": '''Purpurowe błyski skaczą między słupami.
Jeśli ich nie pojmiemy, stanie się coś złego.''',
"2251": '''Grzesznik {0} wbił broń w ziemię.
Grzesznik próbował nakierować szalejące iskry w głąb ziemi.
"…Za nisko. Tu nie trafią."
I rzeczywiście, gruby piorun prosto, bez wahania, popłynął w stronę słupów.
"Ej, to nie wygląda… zbyt różowo?"
Niestety, król zaułka opanował teraz czerwone błyskawice.''',
"2252": '''Grzmoty się zbiegają, a purpurowe iskry szaleją.
Gdzie mają zmierzać?''',
"2253": '''Grzesznik {0} wbił broń w ziemię.
"Osczepiałeś?"
Ktoś krzyknął, lecz szybko okazało się, że obawy były bezpodstawne.
Gruby piorun przyciągnęła broń Grzesznika i wsiąkł w głąb ziemi.
"…A wtedy zostanie przewodzony."
I rzeczywiście, odrzucone iskry wskoczyły w słup obok broni.
Ironia losu: król zaułka dostał porażenia prądem.''',
"2254": '''Kto zdoła to powstrzymać?''',
"2255": '''Ciało Stonogi Wstrząsu zaczyna zwijać się w jednym miejscu.
"Chyba gromadzi się elektryczność."
Jak zauważył Grzesznik, z centrum zwiniętego ciała tryskają iskry.
Chyba lepiej powstrzymać to zanim się zwinie.''',
"2256": '''Grzesznik {0} zadał cios w pancerz Stonogi Wstrząsu.
A jednak...
Czy zgromadzona moc się uwolniła?
Ze stonogi, z centrum jej zwiniętego ciała, wytrysnęły lawinowe rozbryzgi iskier wraz z grzmotem.
Naturalnie, [{0}] porwał odrzut.
Na szczęście wypad jedynie w bok, bez większych obrażeń...
Lecz Stonoga wygląda na mocno rozzłoszczoną.
Chyba lepiej się przygotować, co?''',
"2257": '''Stonoga wije się, jakby zamierzała się zwinąć.''',
"2258": '''Grzesznik {0} zadał cios w pancerz Stonogi Wstrząsu.
"Ooo…!"
W pozornie twardej płycie pojawiła się wielka rysa.
Czy naprawdę zdołał zatrzymać stonogę?
To chyba rzadka sposobność.''',
"2259": '''Kto podeszł do lisa?''',
"2260": '''Wokół Lisa Włóczykija ustawione były stare parasole.
Stare, zużyte, podziurawione parasole.
Wyglądają, jakby stały tam od wieków, próbując chronić lisa, lecz najwyraźniej robią to marnie.
"……."
Wtedy jeden z Grzeszników powoli ruszył w jego stronę.
Lisa dostrzegł zbliżającego się Grzesznika, ale nie zagrzekł ani nie rozluźnił się radośnie.
Po prostu trwał, pilnując swego niezmiennego miejsca.''',
"2261": '''Grzesznik {0} ruszył ku lisowi i zatrzymał się pod zużytym parasolem.
Mimo nazwy, przez parasol bezustannie przesączały się krople deszczu.
Lodowaty wiatr i wilgotne powietrze obdzierały Grzesznika spod parasola.
"…Haah."
Grzesznik {0} osiadł z wielkim westchneniem.
Z daleka może tego nie widać,
ale to musiała być kumulacja przygnębienia i tlącej wilgoci, którą czuł ten spod parasola.''',
"2262": '''Czy te poszarpane parasole naprawdę zdołają ochronić tego lisa?''',
"2263": '''Grzesznik {0} ruszył ku lisowi i zatrzymał się pod zużytym parasolem.
Mimo nazwy, przez parasol bezustannie przesączały się krople deszczu.
Lodowaty wiatr i wilgotne powietrze obdzierały Grzesznika spod parasola.
"……."
Lecz Grzesznik {0} uniósł głowę ku niebu, z głębokim uśmiechem.
Jakby wiedział, że ten deszcz kiedyś minie.''',
"2264": '''Kto zbierze te talizmany i odda je?''',
"2265": '''Drewniany ludzik stanął w miejscu, jakby nic się nie działo.
Głowa lekko pochylona, jakby przyglądał się własnym talizmanom...
A może przyglądał się talizmanom Grzeszników.
"……."
Grzesznicy, jakby opętani, powoli ruszyli ku drewnianemu ludzikowi.
Jakby zapomnieli, że przed chwilą walczyli.
I zaczęli odczepiać talizmany oplecione na ich ciałach.
Co właściwie się dzieje?''',
"2266": '''Grzesznik {0} zebrał odpięte talizmany i stanął przed drewnianym ludzikiem.
"……."
Skrzypnął nieco, po czym wyciągnął rękę ku Grzesznikowi {0}.
Grzesznik, myśląc, że chce odzyskać talizmany, podał wiązkę,
"A!"
Lecz drewniana dłoń zmieniła tor i dotknęła ciała Grzesznika.
W tej chwili wszystkie talizmany na ciele Grzesznika {0} wykręciły się i rozpłynęły w lepką krew.
…To nie zapowiada nic dobrego, prawda?''',
"2267": '''Przeklęty drewniany ludzik przestał się ruszać.
Co się dzieje?''',
"2268": '''Grzesznik {0} zebrał odpięte talizmany i stanął przed drewnianym ludzikiem.
Zdaje się po cichu na niego patrzeć.
A może to tylko sumienie Grzesznika tak mu się wydawało.
Pragnienie, by oddać talizmany tam, gdzie ich miejsce.
Grzesznik {0} wyciągnął rękę z wiązką talizmanów...
Jakby przyciągnięte magnesem, talizmany poleciały ku ludzikowi.
"By nikt już nie płakał…"
Wymamrotał tę frazę, po czym Grzesznik {0} wrócił na swoje miejsce.''',
"2269": '''Kto zabierze kieliszek dżentelmenowi?''',
"2270": '''Fairy Gentleman przemówił z wesołym śmiechem.
"Huhu... Nie myślałem, że wypije się tyle."
Słychać też krótkie czknięcie.
"Przyznaję, lekko mnie to zaskoczyło... Lekko."
Fairy Gentleman przystawia trzymany w dłoni kieliszek do ust.
"Ej! Ona próbuje się trzeźwić?"
"Musimy trzymać tego łobuzniaka w otumanieniu!"
…Chyba trzeba powstrzymać Fairy Gentlemana przed piciem z kieliszka.''',
"2271": '''Grzesznik {0} stanął przed górującym brzuchem Fairy Gentlemana.
"Ah, tego ci nawet tobie, uprzywilejowany gościu, nie mogę się podzielić."
Zamiast żądać, [{0}] po prostu wpatruje się w Wróżkę.
"...Ahem."
Całkowita bezruch, ani mięśniem nie poruszy.
"...Takie stanie nic nie zmieni w mojej odpowiedzi, wiecie?"
Po głośnym śmiechu Fairy Gentleman wlał zawartość kieliszka prosto do brzucha.
"Choćbym cię jak brata lubił, nie mogę oddać ci wszystkiego, co moje, prawda? Haha."
Pobity, [{0}] wrócił.''',
"2272": '''Powietrze wypełnia odurzający zapach; prawie można się nim upić.''',
"2273": '''Grzesznik {0} stanął przed górującym brzuchem Fairy Gentlemana.
"Ah, tego ci nawet tobie, uprzywilejowany gościu, nie mogę się podzielić."
Zamiast żądać, [{0}] po prostu wpatruje się w Wróżkę.
"...Ahem."
Całkowita bezruch, ani mięśniem nie poruszy.
"...A-alright! Mogę oddać... trochę."
Grzesznik {0} potrząsnął głową.
"Myślisz, że oddam ci wszystko?"
Grzesznik {0} skinął głową.
"Ty..."
"Fu, haha. Dobrze. Poddaję się. Weź."
Grzesznik {0} dopiero teraz uśmiechnął się lekko, odbierając kieliszek.''',
"2274": '''Powstrzymać Dongranga?''',
"2275": '''Grzesznik {0} próbował powstrzymać Dongranga, lecz cóż…

"Haha, co za próżne starania."

Chyba atak był mocniejszy, niż się spodziewał. To Grzesznika odrzuciło.

"Haah… Jesteście uciążliwi."
"Znacznie wolałbym, gdybyście stali się nasionami… dla mojego osiągnięcia."

Pod kpiącym uśmiechem kryła się zimna furia.''',
"2276": '''Grzesznik {0} zdołał zablokować atak Dongranga.

"Haah… Jesteście uciążliwi."

Dongrang warknął, gdy jego broń się odbiła.
Pod gorzkim chichotem kryła się zimna furia.''',
"2277": '''Postaw mu przeszkodę.''',
"2278": '''Znowu powstrzymać Dongranga?''',
"2279": '''[{0}] wbił broń głęboko w Dongranga, gdy jego uwaga błądziła gdzie indziej.

"Taka niekompetencja."

Lecz ta luka w jego obronie była tylko pułapką.
Grzesznika odrzucił jego atak.

"Ha, rozumiem, co czujecie…"

"Nie zostawiacie mi wyboru. Pozbędę się was wszystkich razem z Yi Sangiem i jego ideałem."''',
"2280": '''[{0}] wbił broń głęboko w Dongranga, gdy jego uwaga błądziła gdzie indziej.

"Kgh…"

Wygląda na to, że atak się powiódł.
Przygotowane przez Dongranga uderzenie w końcu obróciło się w dym.

"Rozumiem, co czujecie…"

"To po prostu pozbędę się was wszystkich razem z Yi Sangiem i jego ideałem."''',
"2282": '''"……."

Yi Sang wysunął się naprzód.

"Muszę nalegać... że to mnie przypadnie zakończyć Dongranga."

"...Bo takie byłoby najwłaściwsze."''',
"2283": '''Yi Sang zdołał powstrzymać Dongranga.

"Yi Sang..."

"Proszę cię, zakończ to teraz... Dongrang."

"Haha... Jakżebym mógł?"

"W końcu ktoś... musi... rozlać łzy, prawda...?"

Dongrang sam wbił głębiej broń tkwiącą w nim.

"…!"

"Zakończmy to tak... Yi Sang..."''',
"2284": '''Kto uderzył w łodygę?''',
"2285": '''Ogromna roślina, którą wyhodowała Wróżka, była tak gruba, jak wysoka.

To miało swoje zalety.

Jak zasłonięcie się kolumną budynku, jeden Grzesznik zdołał umknąć wzrokowi Wróżki.

Grzesznik ostrożnie uderzył w łodygę.''',
"2286": '''Uderzając w łodygę, [{0}] wspinał się po roślinie, ręka nad nogą, ręka nad nogą.

Grzesznik wspiął się tak wysoko, że pozostali i Wróżka wyglądali jak ziarnka ryżu.

Roślina wydawała się niezmierzona, lecz miała swój kres.

Wreszcie [{0}] wszedł na wielki liść na szczycie.

Chyba nie przeliczył ilości wody, która na nim stała…

Ledwie [{0}] stanął na liściu, pośliznął się i runął prosto na ziemię.

…Jeśli szczęściem jest to, że Grzesznik nie zginął, to szczęściem.''',
"2287": '''Niebo zdaje się znów zasłonięte. Czemu wciąż rzuca ten cień?''',
"2288": '''Uderzając w łodygę, [{0}] wspinał się po roślinie, ręka nad nogą, ręka nad nogą.

Grzesznik wspiął się tak wysoko, że pozostali i Wróżka wyglądali jak ziarnka ryżu.

Roślina wydawała się niezmierzona, lecz miała swój kres.

Wreszcie [{0}] wszedł na wielki liść na szczycie.

Potem ostrożnie podszedł do krawędzi...

I zrobił dziurę w liściu, przez co cała stojąca nad Wróżką woda wylała się jej na głowę.

Wróżka, wyraźnie zaskoczona, huczy ze wzruszeniem.''',

"2290": '''Kto zdoła powstrzymać ten płacz?''',
"2291": '''Ropucha nabierała głębokiego oddechu, dmuchając brzuch.
W jej wielkich, okrągłych oczach lśniły po jednej niebieskiej łezce.
Gdy tylko rozdzieli pysk, jaskinię wypełni powiew przygnębienia.
Lepiej odebrać jej oddech.''',
"2292": '''Grzesznik {0} podszedł do ropuchy.

"Kwa!"

Chyba Grzesznik był zbyt ostrożny.

Gdy {0} dotarł do ropuchy, jej pysk już się rozdzierał, wydobywając niewyobrażalnie melancholijny dźwięk.

"Kuuoo… Kuuhik… Kuuoo…"

Grzesznik {0} stracił przytomność, uwięziony w smutku.
Teraz tylko płacze, tak jak ropucha.''',
"2293": '''Ropucha zdaje się nabierać potężnego oddechu.''',
"2294": '''"Trochę martwię się, że to może być okrutne…"

Grzesznik {0} mocno uderzył w nadmuchany worek głosowy.

"Pfahk!"

W jaskini rozbrzmiał gnuśny dźwięk.

"Kuuoong…"

Spłaszczona ropucha jedynie pośkakiwała. Chyba obraziła się, że nie mogła zawyć, jak jej się podobało.

"Jak melancholijnie."

Choć pewnie niesmak został… sposobność to i tak sposobność.''',
"2295": '''Kto zdoła pokrzyżować jej próby naładowania?''',
"2296": '''Mechaniczna kukła rozciągnęła przewody po ziemi.
Potem, jak korzenie, wsunęła je pod ziemię.
Chyba próbuje czerpać elektryczność z podłogi?

Na ekranie na piersi wyświetliło się:

<Współpracujcie!>

"…Zaraz, to chyba znaczy, że podczas ładowania nie może nic zrobić?"

Grzesznicy wyglądają całkiem niechętni, by spełnić jej prośbę.''',
"2297": '''Grzesznik {0} ruszył prędko.
Mechaniczna kukła nie wykazywała żadnego ruchu — doskonała sposobność.
Ależ przecież…

"Cz-chwileczkę!"

Zanim inni zdążyli go uprzedzić, broń Grzesznika {0} trafiła w przewody, które kukła wpiła w podłogę.
Nie trzeba dodawać, że dotykanie wysokiego napięcia czymkolwiek przewodzącym ma swoje konsekwencje.
Grzesznik {0} zastygł, skuty prądem.
Na szczęście wstrząs nie okazał się śmiertelny, lecz maszyna zaczęła się ruszać… teraz wyciągając przewody z ziemi.
Taki los.
Nie zawsze wszystko idzie po naszej myśli, co?''',
"2298": '''Mechaniczne ramię sięga ku ziemi. Co knuje?''',
"2299": '''Grzesznik {0} ruszył prędko.
Mechaniczna kukła nie wykazywała żadnego ruchu — doskonała sposobność.
Wnet czysty dźwięk rozbrzmiał w przestrzeni.
Grzesznik zadał potężny atak, który roztrzaskał kondensator kukły.

<Współpracujc… Csdk… wsp…@#@%!%^#$>

Ekran wypełniły przypadkowe znaki, po czym wkrótce zgasł.
Doskonałe uderzenie, prawda?''',
"2300": '''Kto zdoła pokruszyć tę kłamliwą rzeźbę?''',
"2301": '''Sam sam widok tego daje poczucie spokoju.
Rzeźba zdaje się przygarniać cierpienie i udrękę wszystkich.
Nie ma w niej nic od siebie — tylko wszyscy.
Nie dziwi więc, że człowiek traci wolę walki.
Lecz nikt nie zdoła w pełni wziąć na siebie cudzej męki.
Zanim wszyscy ulegniemy jej fałszowi miłosierdzia, ktoś musi pokruszyć rzeźbę.''',
"2302": '''Grzesznik {0} tasował się ku rzeźbie, kroki ciężkie jak kamień.
Nikt nie mógł powstrzymać Grzesznika; wszyscy schylali głowy, kłaniając się jej.

Grzesznik {0} mamrotał po drodze jakąś mantrę.
Gdy się przysłuchać, była to spowiedź. Grzesznik wyliczał wszystkie negatywne przeszłości i myśli ze swojego umysłu.
Grzesznik {0} czuł, jak serce robi się lżejsze, a wybaczenie bliższe — lecz nic takiego nie nastąpi.
Fałszywy bodhisattwa po prostu zyskiwał czas na odzyskanie sił, mało dbając o spowiedź.
A teraz…

Czas minął.''',
"2303": '''Rzeźba wygląda równie spokojnie jak zawsze. O czym może myśleć?''',
"2304": '''Grzesznik {0} potrząsnął głową.
Rozejrzawszy się, Grzesznik dostrzegł, że wszyscy inni kłaniają się rzeźbie. Niektórzy mamrotali też dziwne mantry.
Grzesznik {0} pojął, że owy spokój to owoc prania mózgu.
Nie trzeba opisywać, co czuliby wyznawcy po odkryciu tej prawdy.
Potężny atak roztrzaskał rzeźbę, a wszyscy ochłonęli.''',
"2305": '''Czyje dłonie nadają się do tego zadania?''',
"2306": '''Kura z akcesoriami do szycia błaga wypukłymi oczami.
Ktoś musi to zrobić. Tych oczu nie da się zignorować.''',
"2307": '''Grzesznik {0} ruszył z dumą.
"No to proszę…"
Wziąwszy nitkę i igłę, Grzesznik usiadł za kurą.
Lecz mimo początkowej pewności szwy robiły się coraz krzywe.
"Kieerh!"
Zanim Grzesznik {0} zdążył skończyć, kura odepchnęła Grzesznika.
"…Czemu od razu sama tego nie zrobiłaś?"
Wydarła przybory i sama się zaszyła, po czym zniknęła gdzieś w kącie.
Grzesznik {0} został w konsternacji.''',
"2308": '''Grzesznik {0} niepewnie ruszył naprzód.
"Mmh…"
Wziąwszy nitkę i igłę, Grzesznik usiadł za kurą.
Nieporadnymi, lecz ostrożnymi rękami zaczął zaszywać szew klasyczną metodą.
"Kieph."
Na szczęście chyba nie czuła bólu igły.
Gdy szycie dobiegło końca, wskoczyła Grzesznikowi {0} na kolana, jakby dziękowała.
"Kieeh!"
Grzesznik {0} był konsternowany, lecz zadowolony.''',
"2309": '''Tango Kurzej Namiętności''',
"2310": '''Wszystkie Persony zyskują %{1} {0}/% i %{3} {2}/%.''',
"2311": '''{0} <color=#fe4b48>traci {1} Poczytalności</color>''',
"2312": '''{0} zyskuje %{2} {1}/% na czas spotkania.''',
"2313": '''{0} zyskuje %{2} {1}/% i %{4} {3}/% na czas spotkania.''',
"2314": '''Obniża PŻ {0} z <color=#ebcaa2>najwyższym PŻ do 1</color>''',
"2315": '''{0} <color=#fe4b48>traci {1} Poczytalności</color>''',
"2316": '''{0} %traci {2} {1}/%''',
"2317": '''{0} <color=#e30000>traci {1} PŻ</color>''',
"2318": '''1 {0} <color=#e30000>traci {1} PŻ</color>''',
"2319": '''{0} zyskuje %{2} {1}/%''',
"2320": '''{0} zyskuje %{2} [{1}]/% i %{4} [{3}]/%''',
"2321": '''{0} <color=#80c9ff>odzyskuje pełną Poczytalność</color>''',
"2322": '''Wszyscy sojusznicy zyskują %{1} [{0}]/%''',
"2323": '''Wszyscy sojusznicy <color=#80c9ff>odzyskują {0} Poczytalności</color>''',
"2324": '''{0} zyskuje %{2} [{1}]/%''',
"2325": '''<color=#ebcaa2>[{0}]</color> zyskuje %{2} {1}/% i %{4} {3}/% na pozostałą część Spotkania''',
"2326": '''<color=#ebcaa2>Wszyscy sojusznicy zyskują %{1} {0}/% na pozostałą część Spotkania</color>''',
"2327": '''<color=#ebcaa2>[{0}]</color> zyskuje %{2} {1}/% i %{4} {3}/% na pozostałą część Spotkania''',
"2328": '''<color=#ebcaa2>Wszyscy sojusznicy zyskują %{1} {0}/% na pozostałą część Spotkania</color>''',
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
print(f"parts_23.json OK: {len(parts)} wpisów (expected {len(expected)})")
