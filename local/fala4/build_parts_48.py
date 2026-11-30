# -*- coding: utf-8 -*-
# fala4 parts_48: AbEvents seq 4660-4755 (braki: brak). lcbcheckup pogląd; mowe-re W Corp pociąg: Bloodbagi, broń Twardej Krwi, Wymiarowa Rękawica, pigułki, Sztylet Wymiarowy Typu E; mowe WARP bilet pierwszej klasy, Fixer 4 ramiona, Agenci Porządkowi, biokable, Bloodfiend kryształy; night-clean-up-re Heishou-Xianren Bolus Mao, Zający, Boombox zauszników Middle; night-clean-up intruz nocą, Księga Zemsty.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_48.txt"
OUT = ROOT / "fala4" / "parts_48.json"

RAW = {
"4660": "Rozglądamy się trochę dłużej.",
"4661": "Test z Przewagą Gniewu i Smutku. Sukces daje podarunek E.G.O bez atrybutu.",
"4662": '''Pośrodku walki z niegasnącą hordą Bloodbagów...

<Hm...?>

... natrafiliśmy na złowieszczą rzecz leżącą na ziemi.

Choć nieco przypominała broń Bloodbagów, dość było w niej różnic, by odróżnić ją od nich.

„Wygląda na potężną broń, co?”

„Wygląda na dość niebezpieczną broń.”

„Prawdziwie, to rzecz najbardziej zagadkowa!”

Widać, że Grzesznicy ciężko dochodzą do konsensusu.

... Wygląda na to, że ode mnie zależy, czy podnosimy tę rzecz, czy nie.''',
"4663": "Broń Twardej Krwi znaleziona podczas odpoczynku",
"4664": "Podnosimy broń.",
"4665": '''Pewnie przyda się w którąkolwiek formę się przemieni.

Po krótkim odpoczynku Grzesznicy znowu ruszyli ku celowi.

... Ale nikt z nas nie spostrzegł, jak Grzesznik, który dzierżył broń, jakby nie mógł oderwać oczu od plam krwi.''',
"4666": "Nie podnosimy broni.",
"4667": '''Nie chciałem nosić przy sobie tajemniczego artefaktu takiego jak ten.

Grzesznicy ruszyli ku następnemu celowi, mimo ich lekkiego rozczarowania.''',
"4668": '''Agenci W Corp., którzy przemienili się w Bloodbagi, okazały się przeciwnikami wyższej trudności niż pozostałe Bloodbagi na pokładzie pociągu.

Gdy ich pokonano, znaleźliśmy dziwacznie wyglądające wyposażenie po bitwie.

Widziałem wcześniej tożsamość W Corp. z taką rękawicą.

„To wyposażenie obłożyło się szlamem mięsnym; trudno będzie używać go w takim stanie.”

Wygląda na to, że trzeba będzie włożyć niemało trudu, by przywrócić go do porządku...''',
"4669": "Odziramy mięso.",
"4670": "Test z Przewagą Gniewu i Smutku. Sukces daje podarunek E.G.O Krwawienia.",
"4671": "Zostawiamy to.",
"4672": '''Nie mamy luksusu marnowania czasu na coś takiego.

Zostawiwszy rękawicę za sobą, ruszyliśmy naprzód.''',
"4673": '''Wygląda na to, że naprawa jest prawie skończona.

Lecz może narażanie Grzesznika na kontuzję nie jest warte wysiłku.''',
"4674": "Na ciele Agenta Porządkowego W Corp., przemienionego w Bloodbaga, znajduje się użyteczna sztuka wyposażenia",
"4675": "Naprawiamy rękawicę.",
"4676": "Test z Przewagą Żądzy i Zazdrości. Sukces daje podarunek E.G.O Charge.",
"4677": "Porzucamy naprawę.",
"4678": '''Nie mamy luksusu marnowania czasu na coś takiego.

Zostawiwszy za sobą rękawicę obłożoną szlamem mięsnym, ruszyliśmy naprzód.''',
"4679": '''Ta sekcja zdaje się być dość zatłoczona pasażerami.

Pośród nich spostrzegamy zaskakująco spokojnego i opanowanego pasażera.

„Podejdźcie bliżej, czy nie...?”

W jego wyciągniętych dłoniach była butelka pełna podejrzanie wyglądających pigułek.

Pasażer tłumaczy, że jego obecna poczytalność zawdzięczana jest posiadanej przez niego pigułce.

„Może zechcielibyście wypróbować sami?”''',
"4680": "Kupiecki pasażer",
"4681": "Kupujemy pigułki",
"4682": "Wydatkuj Cost, by uzdrowić PŻ i Poczytalność wszystkich sojuszników",
"4683": '''Zapłaciłem cenę i rozdzieliłem pigułkę między Grzeszników.

„Ooo... to całkiem niezłe.”

Efekty były całkiem widoczne; pigułki zdają się uzdrowić wszystkich, i ciało, i ducha.

„Prosimy, odwiedźcie nas ponownie...”

Pasażerowie pożegnali się z nami, więc po odwdzięczeniu się ruszyliśmy dalej.''',
"4684": "Tylko się przyglądamy, po czym odchodzimy",
"4685": '''Nie ma potrzeby płacić z własnej kieszeni za coś tak podejrzanego.

Ruszyliśmy dalej.''',
"4686": '''„Patrzcie! Samotny wojownik walczy z hordą Bloodbagów!”

Grzesznicy przypatrywali się komuś w mundurze W Corp.

Wydawał się całkiem zdolny, lecz sama liczba Bloodbagów miała go zaraz przytłoczyć.

<Musimy pomóc—>

Lecz przerwano mi przez inną hordę Bloodbagów, która wylała się do tego wagonu, otaczając nas.

„Szlag... gotowi do walki!”

„A-a ale co z tamtym wojownikiem?!”

„Cóż—”''',
"4687": "Pożyczamy mu Sztylet Wymiarowy Typu E",
"4688": '''„Chociażby to pomoże...!”

Rzuciliśmy sztylet w stronę agenta W Corp...

... i trafił Bloodbaga prosto w tył głowy, tuż gdy miał zagłębić w niego zęby. Szybko wyciągnął sztylet i zaczął nim się bronić.

Gdy skończyliśmy porządki, podziękował nam i oddał sztylet.

„Dziękuję za interwencję! Jeszcze sekunda i ja też przemieniłbym się w jednego z tych potwo—”

Przerażony agent uciął sobie słowa i odwrócił się od mrocznej myśli.

„Wycofuję się. Weźcie to—nie wiele, ale mam nadzieję, że pomoże.”''',
"4689": "Wysyłamy Grzesznika, by pomógł agentowi W Corp.",
"4690": "Nie wysyłamy nikogo.",
"4691": "Wszyscy sojusznicy tracą Poczytalność",
"4692": '''Mając własną porcję Bloodbagów do załatwienia, postanowiliśmy najpierw ratować samych siebie.

Szybko agent W Corp. został pochłonięty przez bezlitosną plagę Bloodbagów.

Słyszeliśmy jego rozdzierające krzyki przez tę trąbę, błagające kogokolwiek o ratunek, lecz... było za późno, byśmy mogli cokolwiek zrobić.''',
"4693": "Bilet pierwszej klasy...? To jak... moje dwa miesiące pensji. Jesteście pewni, że wart jest tyle pieniędzy?",
"4694": "POWINNO SIĘ kupić bilet pierwszej klasy.",
"4695": "Test z Przewagą Zazdrości i Lenistwa. Sukces daje podarunek E.G.O bez atrybutu.",
"4696": "Ehh, nie bardzo.",
"4697": '''„Tak, to tylko dziesięć sekund, prawda? To raczej marnotrawstwo pieniędzy.”

Zakończyliśmy rozmowę uprzejmym pożegnaniem.

Subtelny wyraz winy maluje się na twarzach Grzeszników.''',
"4698": '''Kasa biletowa na peronie pociągu WARP.

Przed nią długa kolejka ludzi, starających się o bilety.

Gdy staliśmy w kolejce, pasażer podszedł do nas. Ubrany jak pracownik Skrzydła...

„Wybaczcie, czy mogę o coś zapytać, ludzie?”

„Prawdziwie! Pytajcie śmiało!”

„Skoro i tak zajmie to tylko dziesięć sekund... jaka jest prawdziwa różnica między miejscami pierwszej klasy a klasą ekonomiczną?”

„Zarobiłem dużo na tej podróży służbowej, ale... bilet pierwszej klasy to chyba marnotrawstwo pieniędzy, co?”

Grzesznicy wszyscy odwracają się ku mnie, gdy pasażer czeka na naszą odpowiedź.''',
"4699": "Radzę kupić bilet pierwszej klasy.",
"4700": "Zdobądź podarunek E.G.O bez atrybutu zależnie od następnego wyboru",
"4701": '''Cóż, skoro już rozmawialiśmy... sądzę, że mała rada nie zaszkodzi.

Choć nie mogliśmy wyjaśnić szczegółów, doradziliśmy, że dopóki stać ich na to, powinni kupić bilet pierwszej klasy.

„Co? Bilet pierwszej klasy?”

Oczy pasażera rozszerzają się zaskoczone.''',
"4702": "Klasa ekonomiczna też nie jest zła.",
"4703": '''Nigdy wcześniej nie widzieliśmy tej osoby. Nie ma powodu, by udzielać jej rad na drażliwy temat, jak Osobliwość Skrzydła.

Zakończyliśmy rozmowę uprzejmym pożegnaniem.

Subtelny wyraz winy maluje się na twarzach Grzeszników.''',
"4704": "Zapytać o coś jeszcze?",
"4705": '''„Po pierwsze, jest wytrzymały. Zamówiłem go w jednym z droższych warsztatów, wiecie. Poza tym pomyślcie, jak często krzywdzicie ramiona i dłonie w robocie Fixera.”

„Wiercie mi, utrzymanie protez jest dużo tańsze niż regeneracja własnego ciała.”

„O, jeszcze jedno. Nie musicie krępo trzymać telefon policzkiem, gdy piszecie i rozmawiacie jednocześnie. Możecie otworzyć puszkę lodów dwoma rękami, gdy inne przeglądają dokumenty...”

„Człowieku, kiedy pracowałem w zachodnich regionach, miałem tak, tak dużo pracy, że nawet pomyślałem o instalacji więcej zestawów ramion poza tymi czterema!”

„…….”

Sam nie mam uszu, lecz zdaję się rozumieć, co znaczy „zagadać komuś uszy”.

Teraz wiemy na pewno, jak fajnie mieć cztery ramiona.

I prawdopodobnie nigdy nie zapomnimy, ile można zdziałać, otwierając puszkę.

„Ojej, wygląda na to, że mój pociąg tu jest. Czas mnie.”

„No, moi ciekawscy przyjaciele, mówią, że w tym świecie nie ma przypadkowych spotkań. Weźcie to, czemu nie?”''',
"4706": '''„Tak, z północy. Rozpoznaliście po ubiorze? Chyba północne ubiory wyróżniają się, jak ciężko się ubieramy.”

„Fiu, naprawdę cieszę się widokami na południu. Mogę faktycznie ogarnąć horyzont, wiecie? Na północy mamy tyle cholernie wysokich budynków, że w zasadzie nie widzimy nigdy porządnej linii horyzontu. W śródmieściach jest jeszcze gorzej. Jakbym przechodził przez dżunglę budynków.”

„Hm, wasze bronie są dość proste, co? Trzeba je pomalować, powiesić wiszące dodateczki, wyróżnić, łapacie? Będą was lekceważyć, jeśli nie pokażecie od razu, jak imponujący jesteście.”

„O, a jeszcze jedno. Niech wam opowiem o trójkolorowej puszkowanej lodziarence sprzedawanej w mej rodzinnej okolicy. Człowieku, to prawdziwy przysmak. Gdybyście tylko—”

„…….”

Sam nie mam uszu, lecz zdaję się rozumieć, co znaczy „zagadać komuś uszy”.

Nauczyliśmy się o północnych regionach więcej, niż chcieliśmy.

Chyba zgubiliśmy go gdzieś wokół tyrady o rozmaitych puskach P Corp.

„Ojej, wygląda na to, że mój pociąg tu jest. Czas mnie.”

„No, moi ciekawscy przyjaciele, mówią, że w tym świecie nie ma przypadkowych spotkań. Weźcie to, czemu nie?”''',
"4707": '''Gdy czekaliśmy na peronie, natrafiliśmy na Fixera wyposażonego w rozmaite części protetyczne.

Zadbane stroje i cztery mechaniczne ramiona.

To było więcej niż dość, by wzbudzić zainteresowanie kilku Grzeszników. Wszyscy przypatrują się im uważnie.

Chyba Fixer poczuł ich wzrok.

Odwracają się i patrzą w naszą stronę.

„Spostrzegłem, że przypatrujecie mi się już chwilę. Co tam?”''',
"4708": "„Czy pochodzi pan z północy?”",
"4709": '''„Tak, z północy. Rozpoznaliście po ubiorze? Chyba północne ubiory wyróżniają się, jak ciężko się ubieramy.”

„Fiu, naprawdę cieszę się widokami na południu. Mogę faktycznie ogarnąć horyzont, wiecie? Na północy mamy tyle cholernie wysokich budynków, że w zasadzie nie widzimy nigdy porządnej linii horyzontu. W śródmieściach jest jeszcze gorzej. Jakbym przechodził przez dżunglę budynków.”

„Hm, wasze bronie są dość proste, co? Trzeba je pomalować, powiesić wiszące dodateczki, wyróżnić, łapacie? Będą was lekceważyć, jeśli nie pokażecie od razu, jak imponujący jesteście.”

„O, a jeszcze jedno. Niech wam opowiem o trójkolorowej puszkowanej lodziarence sprzedawanej w mej rodzinnej okolicy. Człowieku, to prawdziwy przysmak. Gdybyście tylko—”

„…….”

Sam nie mam uszu, lecz zdaję się rozumieć, co znaczy „zagadać komuś uszy”.

Nauczyliśmy się o północnych regionach więcej, niż chcieliśmy.

Chyba zgubiliśmy go gdzieś wokół tyrady o rozmaitych puskach P Corp.''',
"4710": "„Jakie są zalety posiadania czterech ramion?”",
"4711": '''„Po pierwsze, jest wytrzymały. Zamówiłem go w jednym z droższych warsztatów, wiecie. Poza tym pomyślcie, jak często krzywdzicie ramiona i dłonie w robocie Fixera.”

„Wiercie mi, utrzymanie protez jest dużo tańsze niż regeneracja własnego ciała.”

„O, jeszcze jedno. Nie musicie krępo trzymać telefon policzkiem, gdy piszecie i rozmawiacie jednocześnie. Możecie otworzyć puszkę lodów dwoma rękami, gdy inne przeglądają dokumenty...”

„Człowieku, kiedy pracowałem w zachodnich regionach, miałem tak, tak dużo pracy, że nawet pomyślałem o instalacji więcej zestawów ramion poza tymi czterema!”

„…….”

Sam nie mam uszu, lecz zdaję się rozumieć, co znaczy „zagadać komuś uszy”.

Teraz wiemy na pewno, jak fajnie mieć cztery ramiona.

I prawdopodobnie nigdy nie zapomnimy, ile można zdziałać, otwierając puszkę.''',
"4712": "„Nic. Udanej podróży.”",
"4713": '''„Hm? D-dobrze. Udanej podróży i wam.”

Szybko pożegnaliśmy się i przeszliśmy do innej kolejki..''',
"4714": '''Grzesznik w straży przedniej rozgląda się na lewo, na prawo, po czym na mnie.

Agenci Porządkowi depczą po dwóch różnych przedmiotach na podłodze.

Każdy pojedynczy Bloodbag w tym wagonie spostrzeże nas, jak tylko weźmiemy choć jeden z nich.

Chciwość i próba wzięcia obu zbyt nas zwolnią.

Wybierzmy, który z nich zdaje się bardziej użyteczny dla nas.''',
"4715": "Wyglądająca na potężną broń",
"4716": "Ledwie podnieśliśmy broń, sprintem uciekliśmy do następnego wagonu.",
"4717": "Wyglądające na użyteczne wyposażenie",
"4718": "Ledwie podnieśliśmy wyposażenie, sprintem uciekliśmy do następnego wagonu.",
"4719": '''Za drzwiami działowymi widzę kilku agentów Porządkowych W Corp., przemienionych w Bloodbagi.

Nieustannie błądzą po wagonie, jakby patrolowali teren.

Znaki brutalnej walki obsypują podłogę. Rozmaite wyposażenia agentów pokryte krwią i trzewiami...

Jeszcze nas nie spostrzegli.

Prawdopodobnie zdołalibyśmy się przekraść obok...

... lecz może jest coś, czego możemy użyć, wśród wyposażenia obsypanego na podłodze.''',
"4720": "Przekradamy się obok.",
"4721": '''Zdołaliśmy niepostrzeżenie wydostać się obok Bloodbagów.

Podbieranie tego wyposażenia byłoby miłe, lecz nie ma potrzeby brać niepotrzebnego ryzyka w tej chwili.''',
"4722": "Szukamy czegokolwiek użytecznego na podłodze.",
"4723": "Test z Przewagą Zazdrości i Ochłoty. Sukces daje podarunek E.G.O Charge.",
"4724": "Próbujemy ataku wyprzedzającego.",
"4725": "Rozpoczyna się Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O Charge",
"4726": '''Przekradanie się obok agentów nie będzie łatwe.

Nie możemy też po prostu poświęcić czasu na szukanie użytecznego wyposażenia na podłodze. Bloodbagi są na czujność.

Może lepszym pomysłem jest próba ataku wyprzedzającego, nim nas spostrzegą.

Ostrożnie podkradliśmy się, a Grzesznicy postanowili zaskoczyć agentów Porządkowych.''',
"4727": '''Bicia serc. Napięcia tkanki mięśniowej. Szczotkowania skóry.

To były dźwięki, które wypełniały gigantyczny wagon, do którego wkroczyliśmy.

Niebieskie zarysy pociągu WARP migają przerywanie między potężną maszyną z krwi i ciała.

To swego rodzaju centrum danych, stworzone, by coś przechowywać. Lecz części, które tworzą maszynę, są uczynione z organicznego materiału ludzi.

Głos oznajmia, że autoryzacja biometryczna jest potrzebna, byśmy mogli przejść do następnego wagonu.

Trzeba będzie podejść do środka pokoju, gdzie jest wiącą się, przeplecioną masą ciała.''',
"4728": "Przechodzimy autoryzację.",
"4729": "Test z Przewagą Smutku i Dumy. Sukces daje podarunek E.G.O Charge.",
"4730": "Odmawiamy autoryzacji.",
"4731": '''Biokable utkane z ciała pasażera wyciągają się ku Grzesznikom.

Okrągła masa i wstrętny dotyk są za dużo dla Grzeszników; natychmiast ruszają, by uciąć kable.

Niezliczone żyły krwi, odłamki kości i trzewia dłubą jak wrząca woda.

Inny gruby kabel wyciąga się ku Grzesznikom...

... lecz zdołaliśmy wydostać się do następnego wagonu.

Nad sercem jednego z Grzeszników, który się wydostał, jest coś.''',
"4732": '''Protetyczne ciało blokuje przejście między dwoma wagonami.

Podechodzimy ostrożnie, na wszelki wypadek, gdyby to był Bloodbag.

... To Bloodbag, jedynie uśpiony i unieruchomiony.

Bliższe przypatrzenie przez mechaniczne stawy ukazuje, że wszelkie mięso, które tam kiedyś było, całkowicie wyschło.

Spuchnięte żyły przebiły się przez stalowy pancerz, stając się czerwonymi kryształami, wyrosłymi po całym protetycznym ciele.

Choć ich wyraz twarzy jest niepostrzegalny, nie trudno domyślić się, że odczuwalny ból musiał towarzyszyć temu procesowi. Ostatnie chwile Fixera zostawiły je w skrzywionej formie, która nie mogła powstać z niczego innego jak niepojętego bólu.''',
"4733": "Sprawdzamy, czy da się jakoś pomóc.",
"4734": "Test z Przewagą Dumy, Zazdrości i Smutku. Sukces daje podarunek E.G.O Charge.",
"4735": "Badamy, czy to ma związek z Bloodfiendem.",
"4736": '''Nie ma wątpliwości, że tego Fixera zaatakował Bloodfiend.

Grzesznicy wzmagają czujność na widok wyschłych trzewi widocznych przez skrystalizowaną krew i protetyczną skorupę.

Po krótkiej naradzie z Grzesznikami postanowiłem odłamać próbkę skrystalizowanej krwi.

Może się przydać.''',
"4737": '''Skorzywszy swych obowiązków, Heishou rozdają Bolusy Mao, które otrzymali od Heishou-Xianrena.

„A wy, kim jesteście? Nie widziałem was tu wcześniej...”

„Chyba nowo przyjęci Zające?”

„... Przedstawcie się.”''',
"4738": '''Pokazujemy im Zajęczy Krok i mówimy, że jesteśmy nowi.
<size=75%><color=#a16a3b>Wybór odblokowany z 'Zajęczym Krokiem'</color></size>''',
"4739": "Gdy zobaczyli Zajęczy Krok, Heishou odmaszerowali, zostawiając Grzesznikowi Bolus Mao.",
"4740": "Mówimy, że jesteśmy Zającym, wracającym z misji gdzie indziej.",
"4741": "Test z Przewagą Ochłoty i Dumy — podarunek E.G.O Rupture.",
"4742": "Mówimy, że po prostu przechodzimy obok.",
"4743": "Mijamy Heishou z niedbalstwem i wychodzimy bez szwanku.",
"4744": '''Widzimy grupę zauszników Middle blokującą drogę przed nami, wszystkich w tym samym stroju jak ci, których widzieliśmy nad Wielkim Jeziorem.

Proste przejście przez nich ryzykowałoby walkę.

Rozglądając się, znajdujemy samotny Boombox jakiejś odległości od nich.

Czy to źródło wrzaskliwej muzyki grającej w tle, ilekroć ci zausznicy się zjawiają?

Może przeniesienie go gdzie indziej wabiłoby zauszników od drogi jego muzyką.''',
"4745": "Bierzemy Boombox.",
"4746": "Test z Przewagą Ochłoty. Sukces daje podarunek E.G.O Obuchowych.",
"4747": "Szukamy innej trasy.",
"4748": '''Nie ma powodu, by ryzykować walkę, idąc tą drogą.

Cicho zmieniamy kurs i ruszamy inną ścieżką.''',
"4749": '''Noc pogłębia się.

Jadeitowe światło prześwituje przez okno pod dławiącym bezksiężycowym nocnym niebem.

Gdy rozmawiałem z Grzesznikiem, coś nagle zatarło światło.

Stojąc na czujność, ktoś wbiegł do pokoju i wymachnął ostrzowym narzędziem.

Na szczęście Grzesznik, dobywszy broni, zablokował atak intruza.

Chyba uznali, że misja poniosła fiasko.

Przeciwnik patrzył na nas w ciszy przez chwilę, po czym zaczął umykać w ciemności.''',
"4750": "Gonimy uciekającego intruza.",
"4751": "Test z Przewagą Ochłoty i Dumy — podarunek E.G.O Rupture.",
"4752": "Patrzymy tylko, jak intruz ucieka.",
"4753": '''Spostrzegamy zauszników Middle stojących w oddali, dyskutujących o czymś.

Prawdopodobnie szukają celu, który zapisano w ich Księdze Zemsty.

Gdy się zbliżamy, zatrzymują nas na miejscu i pokazują nam zdjęcie.

„Widzieliście kiedyś takiego gościa?”''',
"4754": "Mówimy „Chyba go widzieliśmy”.",
"4755": "Test z Przewagą Ochłoty, Dumy i Żądzy — podarunek E.G.O Obuchowych.",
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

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
print(f"parts_48.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
