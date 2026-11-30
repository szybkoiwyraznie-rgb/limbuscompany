# -*- coding: utf-8 -*-
# fala4 parts_22: AbEvents seq 2135-2230 (rytuy Inkwizytorów, dron/jajo/gablota/postacie w oknie, korzenie/jabłko Yuri/Złota Gałąź, wstążki, wilk)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_22.txt"
OUT = ROOT / "fala4" / "parts_22.json"

RAW = {
"2135": '''Grzesznik {0} starannie przetrząsał grzywy, lecz najwyraźniej niczego nie znalazł.

"Hrk… Geh…"

Im dłużej przeszukiwano trupa, tym bardziej {0} wywracało mu na żołądek.
…Dalsze grzebanie nie miało już sensu.

Powiedzieliśmy Grzesznikowi {0}, że robił, co w jego mocy, i opuściliśmy pokój.
Straciliśmy, a nic nie zyskaliśmy.''',
"2136": '''Grzesznik {0} znalazł w grzywach pogiętą pieczęć N Corp.

Warte to nie było tego, by grzebać w trupie, ale pewnie gdzieś się przyda.

Zabrawszy pieczęć, opuściliśmy pokój, ukojając Grzeszników, co na ten widok ze wstrętem wywracali się.''',
"2137": '''Pamiątka Gnijącego Trupa''',
"2138": '''Kogo wysłać, by kroczył tą drogą?''',
"2139": '''"...Nie wychodzi. Inkwizytorzy zbyt licznie strzegą innej drogi."

Grzesznik rozejrzał się po okolicy; wygląda na to, że ta droga jest najmniej ryzykowna.
Ktoś z płonącą wolą być może zniesie ten ból.''',
"2140": '''Grzesznik {0} pędził gołymi stopami po rozżarzonej drodze.
Pozostali krzywiły się od odrażającego fetoru palącego się ciała.

{0} dotarł niemal do połowy tej bolesnej drogi…

Lecz nie móc już znieść, wrócił pędem.
Chyba nie pójdziemy tą drogą.
Musimy wrócić drugą, gdzie czekają tłumy Inkwizytorów.''',
"2141": '''Don Quixote oznajmia:

'Nie będę kroczyć na bosaka!\'''',
"2142": '''Grzesznik {0} pędził gołymi stopami po rozżarzonej drodze.
Pozostali krzywiły się od odrażającego fetoru palącego się ciała.

Jęcząc w agonii, {0} dotarł na drugi koniec…

Przed nim wynurzył się ołtarz z czerwoną pieczęcią i dźwignią.
Gdy {0} pociągnął dźwignię, droga szybko stygnęła.
Reszta z nas zdołała przejść drogę bezpiecznie.''',
"2143": '''Rytuał Zgnilizny''',
"2144": '''Którego Grzesznika posadzić?''',
"2145": '''Chyba na tym krześle rozpoczyna się rytuał.
Nie wiadomo, jaki to rytuał… ale to jedyny sposób, by otworzyć bramę.''',
"2146": '''Grzesznik {0} usiadł na krześle.
…Potworny krzyk wypełnił pokój.
Nieustanny strumień łez spływał po twarzy {0}.

Lecz nie wystarczyło, by napełnić czarę.
Wygląda na to, że Grzesznik tak się wstrząsnął, że nawet łzy ledwie wykręcały się z niego.
Opuściliśmy pokój, pomagając {0}, zalanemu żalem, wstać.''',
"2147": '''Grzesznik {0} usiadł na krześle.
…Potworny krzyk wypełnił pokój.
Nieustanny strumień łez spływał po twarzy {0}.

Wnet czara pełna była łez.
Gdy odstawiliśmy ją na ołtarz przy drzwiach, ołtarz zjechał w dół i droga stanęła otworem.

"Uch, chhh… Hic."

Oczy {0} wciąż drżały.
Najlepiej nie pytać, co zobaczył.

"…Za drzwiami jest pieczęć."

Zabrawszy niebieską pieczęć, opuściliśmy pokój.''',
"2148": '''Rytuał Konfrontacji''',
"2149": '''Kogo wysłać na kolce?''',
"2150": '''Ktoś musi stanąć na kolcach i przebić własne kończyny.''',
"2151": '''Grzesznik {0} wszedł na urządzenie nabite kolcami.
Gdy Grzesznik spojrzał na mnie z drżącymi oczami, cicho skinąłem głową.

…Potworny krzyk rozbrzmiał w hali.

Lecz nic nie zareagowało.
Chyba cierpienie Grzesznika było zbyt krótkie?
Kazaliśmy {0} próbować rytuału kilkakrotnie, lecz drzwi wciąż się nie otworzyły.''',
"2152": '''Grzesznik {0} wszedł na urządzenie nabite kolcami.
Gdy Grzesznik spojrzał na mnie z drżącymi oczami, cicho skinąłem głową.

…Potworny krzyk rozbrzmiał w hali.

Wnet drzwi otworzyły się z ciężkim brzękiem.
W środku czekała pomarańczowa pieczęć.
Zabraliśmy pieczęć, a przebitego kolcami {0} wnieśliśmy z hali.''',
"2153": '''Rytuał Pokuty''',
"2154": '''Kto z nas wszystkich najlepiej przemawia?''',
"2155": '''Nie widać innej drogi; pozostaje nam tylko rozmowa.''',
"2156": '''Grzesznik {0} podszedł do Inkwizytora.

"……."

Lecz Inkwizytor milczy.

"…Odrzucam."

Od czasu do czasu padały tylko słowa odmowy.
W końcu {0} musiał zrezygnować z rozmowy i wrócić do nas.
…Chyba trzeba będzie rozprawiać pięściami.''',
"2157": '''Grzesznik {0} podszedł do Inkwizytora.

"…Ty, wymowny. Twoje słowa… były przekonujące."

Po chwili rozmowy Inkwizytor, zadowolony, otworzył nam bramę.''',
"2158": '''Rytuał Końcowy''',
"2159": '''Kto wykona to zadanie najsprawniej?''',
"2160": '''Grzesznik z zacięciem do poszukiwań powinien się przydać.''',
"2161": '''Rozbite odłamki były ostrzejsze, niż się spodziewano.
"…!"
W dłoniach Grzesznika {0} zostały rany, gdy przeszukiwał wraki.
"Chyba niczego tu nie ma."
Jeszcze kilka minut szukania nie przyniosło niczego użytecznego.
"……."
W plecy czuję urażone spojrzenia Grzeszników.''',
"2162": '''W dłoniach Grzesznika {0} zostały rany, gdy przeszukiwał wraki.
Na szczęście znaleźliśmy w nich małą ampułkę.
"Tyle zamieszania…"
Pozostali Grzesznicy westchnęli nad ostatecznie bezużytecznym łupem.
…Opuściliśmy pokój, obiecując, że następnym razem odkręcę im zegar.''',
"2163": '''Poszukiwanie Drona''',
"2164": '''Kto wykona to zadanie najskuteczniej?
Subtelniejsza ręka łatwiej sobie poradzi.''',
"2165": '''Mając na uwadze nasze doświadczenia z prezentami od Anomalii,
może uda nam się tu zdobyć coś, co pomoże nam przetrząsać te lochy.''',
"2166": '''"Uwa!"
Gdy Grzesznik {0} dotknął jaja, zaczęło ono świecić.
Lecz jajo wnet rozkruszyło się w pył.
"Ugh..."
Na dłoni Grzesznika {0} została tajemnicza rana.
A sam Grzesznik wyglądał też na zmęczonego.
…Opuściliśmy pokój, pocieszając Grzesznika {0}.''',
"2167": '''"Uwa!"
Gdy Grzesznik {0} dotknął jaja, zaczęło ono świecić.
Po czym jajo w mgnieniu oka stwardniało i zamieniło się w kamień o kształcie klejnotu.
"To chyba warto zabrać."
Grzesznik {0} wyglądał trochę na zmęczonego, lecz ciało, o ile mogliśmy dostrzec, nie nosiło śladów urazu.
Opuściliśmy miejsce z tym czymś, przypominającym klejnot.''',
"2168": '''Szturchanie Jaja''',
"2169": '''Kto się przyjrzy?''',
"2170": '''Gdy przyjrzeć się bliżej, wydaje się, że w środku kryje się coś jeszcze.
Grzesznik z przenikliwym okiem może zdobyć coś lepszego.''',
"2171": '''Grzesznik {0} przyjrzał się gablocie.
Chyba zbyt długo się zastanawiał; przestrzeń zlała się w mętność, a gablota zniknęła.''',
"2172": '''Grzesznik {0} przyjrzał się gablocie.
Grzesznik odkrył ukrytą szufladę. W szufladzie znalazło się wiele użytecznych przedmiotów.
Chwilę później przestrzeń zlała się w mętność, a gablota zniknęła.''',
"2173": '''PickingRowAndColumn''',
"2174": '''Kto zagada do postaci?''',
"2175": '''Wszyscy Grzesznicy zwrócili się ku oknu.''',
"2176": '''…………..
Grzesznik {0} próbował zagadać, lecz brak było reakcji.
Wnet postaci wykręciły się i zniknęły.
"No co, może chcieli, żebyśmy zaśpiewali?"
Opuściliśmy pokój, słysząc poniewierki Grzeszników.''',
"2177": '''<i>Płakaćmusiałem.
O ▽ ! Boli.
Rozważamtakąmyśl:
Jakmuszępłakać.

Gdy Grzesznik {0} zagadał do postaci w oknie, wykręciły się i zniknęły.
Po chwili z okna odpadł odłamek.
Zabraliśmy go i opuściliśmy pokój.</i>''',
"2178": '''Spróbuj Zagadać''',
"2179": '''Należy przekopać wyschłą ziemię.
Który Grzesznik był na to gotów?''',
"2180": '''Serce porwane na tysiące strzępów musi być schowane przed wszystkimi oczami, więc wcisnęło się w ziemię i splątało.

Lecz ktoś musi wyciągnąć te cierniste korzenie,
bo nie ma rany, która mogłaby zostać niewykopana.

Grzesznicy spojrzeli na siebie nawzajem.
Być oplecionym kłującym, ostrym bólem nie chciałby nawet we śnie.''',
"2181": '''Grzesznik {0} nie zdołał niczego wykopać.
To nie było łatwe zadanie — tak ciasno splątane, że głowy ani ogona nie dostrzeżesz.

Ściskając się, wytrwała sieć włókien wciąż się rozrastała,
a Grzesznicy będą cierpieć dalej.''',
"2182": '''Pnącza rosnące po ziemi są uciążliwe.
Może jest szansa, by się ich pozbyć?''',
"2183": '''Grzesznik {0} szedł drżącym krokiem.
Gołymi rękami wykopał korzenie.

W jego dłoniach były zwątpienia innych.
Grzesznik pojął…

Że choć rana się zagoi, nieufność może zapaść głęboko w jego serce.''',
"2184": '''W ziemi odkryto drobną szczelinę.
Kto ją załata?''',
"2185": '''Ziemia zaczęła nieznacznie drgać.
Grzesznicy milczeli, lecz ze spojrzeń odczytywali wspólną jedną myśl:
"Czy jeden z nas nie powinien wyjść naprzód i znosić ból, by reszta została oszczędzona cierpienia?"''',
"2186": '''Korzenie szepczą, przebijając każdego Grzesznika:
"Wszyscy powinniśmy czuć ból."
"Jak twój smutek rzuca mgłę na mnie, tak ból powinien być równy."
Tysiące korzeni, jedna całość, przebijające ciało każdego.''',
"2187": '''Korzeń przebija pierś Grzesznika {0} i wznosi się ku niebu.
Grzesznik łapczywie chłonie powietrze, lecz to już nie twoja sprawa.''',
"2188": '''W końcu jeden z Grzeszników sięgnął po owoc.
Który z nich sięgnął ugryzienia?''',
"2189": '''Jakby dla pokazania, że życie nie wynagradza za trudy, choć znosił tyle bólu, z trupa nie rozkwitał ani jeden kwiat.
Zamiast tego Grzesznicy znajdują na nim owoce.

Ktoś wyraźnie przełknął ślinę.
Rodzi się pragnienie, by poznać smak owocu dojrzałego na składnikach odżywczych Grzesznika.''',
"2190": '''Coś zaczęło obgryzać Grzesznika od środka.
Najwyżej jakiś robak łasy na słodycz, lecz to było coś poniższego; to była emocja, niecne uczucie.

Grzesznik rozejrzał się.
Odtąd zazdrościł wszystkiemu i przestał kochać samego siebie.''',
"2191": '''Grzesznik {0} ugryzł owoc.
Język zanurzył się w czystym rozkoszeniu.

A jednak to raczej klątwa, bo żaden inny smak już nigdy go nie poruszy.''',
"2192": '''Jabłko jest odsłonięte na atak.
Który Grzesznik strąci jabłko w chwili jego rozkoszy?''',
"2193": '''Grzesznicy wpatrywali się w jego twarz.
Przyglądali się zwietrzałym wspomnieniom w niej…

Aż po dziury po szkodnikach.

Jabłko nie dochodzi do zenitu, gdy dojrzeje do błyszczącej czerwieni.
Gdy jabłko brązowieje, pęka, marszczy się i przyciąga liche istoty…
Wtedy jabłko spotyka swoją złotą rozkosz.

Grzesznicy wiedzieli, że nadszedł czas, by strącić jabłko na ziemię.''',
"2194": '''Grzesznik {0} nie zdołał strącić jabłka.
Z pewnością chwiejne serce Grzesznika sprawiło, że się zachwiał.

Umysł to tak płytkie rzeczy.
W każdym umyśle znajdziesz poczucie niższości, co lubi umniejszać samego siebie.''',
"2195": '''Owoc znów zrodził się na nowo.
Może to szansa, by zniszczyć go raz na zawsze?''',
"2196": '''Grzesznik {0} strącił jabłko na ziemię.
Upadek brzmiał tępo.

Owoc pozbawiony był życiodajnej krwi od dawna; została tylko próżność.
Ten atak dał Grzesznikom choć na chwilę oddech.''',
"2197": '''Anomalia wygląda na zdenerwowaną.
Chyba czegoś pragnie — co jej dać?''',
"2198": '''Kto ukoi Anomalię?''',
"2199": '''Chyba jeden z Grzeszników będzie musiał wypełnić rolę glinianej lalki.''',
"2200": '''Chyba nie spodobała mu się krew Grzesznika {0}.
Anomalia wygląda na jeszcze bardziej oszalałą niż wcześniej.''',
"2201": '''Wygląda na to, że krew Grzesznika {0} była wystarczająco świeża.
Nasycona, Anomalia na chwilę się uspokoiła.''',
"2202": '''Gorąco Anomalii męczy wszystkich.
By ukojić jej gniew, trzeba złożyć ofiarę.''',
"2203": '''Czyje serce jest wśród nich najzimniejsze?''',
"2204": '''Chyba Grzesznik {0} był cieplejszy, niż myśleliśmy.
Anomalia zieje teraz jeszcze gwałtowniejszym płomieniem.''',
"2205": '''Grzesznik {0} zdołał ostudzić żar Anomalii.
Płomień skurczył się do drobnego drgania.''',
"2206": '''Gwiazdy migoczą.
Gdy zaiskrzą, odbiorą nam wszystkim wzrok.
Jaki podarunek lubią gwiazdy?''',
"2207": '''Czujesz niebezpieczny blask.''',
"2208": '''Czyj głos mógłby uśpić gwiazdy?''',
"2209": '''Kołysanka Grzesznika {0} ostatecznie obudziła gwiazdy.
Chyba zamierzają nas ukarać.

Niewyobrażalnie jasny błysk spali nam wszystkim oczy.
Może przed naszą opaloną oczodołami rozpostre się kosmos.''',
"2210": '''Kołysanka Grzesznika {0} wprawiła gwiazdy w głęboki sen.
Ich światło na jakiś czas zostawi nas w spokoju.''',
"2211": '''Nie można po prostu wysłać Yuri tam samej.
Który Grzesznik zdoła ją ochronić?''',
"2212": '''Ciało jabłka pękło, a szalejący owoc wciąż rósł.
Naprawdę Złota Gałąź tam jest?

"Idę sprawdzić!"
Yuri oznajmiła pozostałym.

Grzesznik z ręką owada wygląda na podnieconego.
Może chce iść z nią razem?''',
"2213": '''Pęknięta skorupa owocu nagle zadrżała, jakby miała w każdej chwili skoczyć.

Grzesznik {0} był zajęty zbyt bardzo, by dostrzec to na czas.
Zdołał uciec, ale wyszedł ranny.

Yuri zauważyła jeszcze później. Miąższ owocu zdążył już rozpuścić się z nią, tworząc nowe ciało.

Nieszczęście, ale nic nie poradzimy. Ranny jest już jeden z naszych.''',
"2214": '''Może Złota Gałąź skrywa się w jabłku?''',
"2215": '''Pęknięta skorupa owocu nagle zadrżała, jakby miała w każdej chwili skoczyć.

Grzesznik {0} zdołał uciec, ale chyba Yuri już nie.
Miąższ owocu rozpuścił się, tworząc nowe ciało.

Nie czuj się zbyt winny. Jedno stracone życie to lepiej niż dwa.''',
"2216": '''Pokonaliśmy wroga, a on znów wstaje. Co się dzieje?''',
"2217": '''Celowaj w największego!''',
"2218": '''Pasy różowych wstążek dryfują w naszą stronę.''',
"2219": '''Kto rozplącze węzeł?''',
"2220": '''Węzeł zawiązany pragnieniami musi zostać rozpleciony.''',
"2221": '''Różowe wstążki ostatecznie opłatały wszystkich.
Nie można znaleźć siły, by stawiać opór, ani nawet myśleć.

Wygląda na to…

Że już na zawsze nie uda się stąd uciec.''',
"2222": '''"Ochłoń! Cokolwiek mówi, to same kłamstwa!"

Ktoś krzyknął.

Dzięki temu ostrzeżeniu dostrzegliśmy, że wstążki były ozdobione błyskotkami chciwości.
Trzeba rozpleść węzeł utkany z pragnień.''',
"2223": '''"Aargh…"

"Moja głowa wali."

"Mmh… Dopiero zaczynało być dobrze."

Wstążki wiążące zespół rozpadły się i rozpłynęły.

"Wolność! Wolność!"

Obce głosy docierają do uszu, ale na razie trzeba pomóc Grzesznikom ochłonąć.''',
"2224": '''Kto zdoła powstrzymać pędzącą bestię?''',
"2225": '''Gdy przybrał pozycję, rzucił się na nas.
Zbliża się szybciej, niż można było przypuszczać.''',
"2226": '''Natarcie wilka i kolejne jego uderzenie nic nie zatrzymało.
Czy w ogóle można zatrzymać coś, co prędze niż oko?

Atak zostawił poważną ranę.''',
"2227": '''Wilk się niży!
Przygotowuje się do skoku?''',
"2228": '''Zwinna bestia została zatrzymana.
Teraz wpatruje się w nas w czujnej postawie.

Choć długo tak nie zostanie.
Może to przypomni jej ból, który odciśnął te blizny…''',
"2229": '''Kto powstrzyma gniew tego potwora?''',
"2230": '''Amok trwa dalej.
Może dojdzie do punktu krytycznego szybciej, niż można przypuszczać.''',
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
print(f"parts_22.json OK: {len(parts)} wpisów (expected {len(expected)})")
