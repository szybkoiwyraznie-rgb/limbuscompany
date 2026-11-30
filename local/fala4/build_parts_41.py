# -*- coding: utf-8 -*-
# fala4 parts_41: AbEvents seq 3982-4077 (braki: brak). ActionEvents_Mirror: stonoga dopiski, robot miasteczka/pamiątka, kamień-papier-nożyce, róża u źródła krwi, kropelki w słoju, robot sprzątający, obraz/starzec samotności, gwiazdy-kule, stonoga modlitewniki, koncertyna/wojna dymów, pracownik z enkefaliną, jabłko i jeździec róża, jaszczurka-rozkazy, kamienna mogiła, szmaragdowy las parasol, pokój z ręką/noktowizor, betonowy pokój.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_41.txt"
OUT = ROOT / "fala4" / "parts_41.json"

RAW = {
"3982": "Wygraj walkę, by zdobyć podarunek E.G.O Rupture i podarunek E.G.O Charge",
"3983": '''„Poddaj stonogę stymulacji i bólowi, by zwiększyć intensywność wyładowań.”

Ignorujesz ostrzegawczą tabliczkę i zaczynasz szaleńco młacić oba przyciski.

Maszyna zaczyna wystrzeliwać z siebie obudowy baterii.

Zbiornik wypełnia woda, a stonoga zaczyna się wijać.

Szklane okienko zbiornika pęka na moment—i wypływa z niego zelektryzowana woda razem ze stonogą.''',
"3984": "Prosimy o wyjaśnienie, czym jest „miasteczko”.",
"3985": '''<Nie udało się zinterpretować pytania.>

Robot przechylił głowę.

Niezdolny unieść i przechylić głowy w drugą stronę,
wyświetla na ekranie pytanie.

<Czy nie zwiedziałeś miasteczka, Szanowny Gościu?>

Wygląda, jakby chciał usłyszeć odpowiedź.''',
"3986": "Bierzemy pamiątkę i wychodzimy.",
"3987": "Mówimy szczerze prawdę.",
"3988": '''<W takim razie nie możesz otrzymać pamiątki!>

Terminal nagle otworzył się do góry,
a z niego wyskoczyło mechaniczne ramię, próbując coś ci wyrwać.

<Prosimy współpracować przy konfiskacie! Kłamstwo to złe zachowanie.>

Gdy kucałeś i wykręcałeś się z zasięgu ramienia,
przyśpieszało ono z każdą chwilą.

<Jeśli nie będzie współpracy,
możesz zostać ukarany zgodnie z Regulaminem #A62GBFE1!>

Spieszyłeś się z ucieczką,
uciekając przed nieustającym szałem robota.''',
"3989": "Mówimy, że zwiedziliśmy miasteczko.",
"3990": '''<Wygląda na to, że program zwiedzania zawierał błąd.>

Po wyświetleniu tych słów
robot chwilę stał nieruchomo.

Gdy dopiero zacząłeś zastanawiać się, czy nie jest zepsuty,
terminal zamigotał.

<Brak odpowiedzi po wielu próbach kontaktu z Administratorem.>

<Błąd systemu. Błąd systemu.>

<Ponowne uruchamianie…>

Potem nieprzerwanie wyświetlał tylko skomplikowane słowa
na niebieskim ekranie.''',
"3991": "Wychodzimy bez odpowiedzi.",
"3992": '''To ciemne miejsce może być fabryką.

Ostry, mechaniczny dźwięk przecina powietrze.
Oświetlające oczy utkwione są w tobie.

Robot powoli się zbliża.

Wygląda na niedokończonego, o czym świadczą nagie kable wysuwające się przy każdym ruchu.

Czy ta ciecz to płyn przeciw zamarzaniu, czy krew?

Gdy zastanawiałeś się nad tym, terminal na jego piersi zapłonął.

Wygląda na to, że można coś wpisać.''',
"3993": "Piszemy [Witaj].",
"3994": '''Robot z wysiłkiem unosi oba ramiona.

Terminal wyświetla swoje słowa:

<Witamy, Szanowny Gościu. Czy zwiedzanie miasteczka sprawiło ci przyjemność?
Chcemy wręczyć ci pamiątkę. :-)>

Na terminalu wyświetla się uśmiech,
lecz w gestach robota słychać błaganie o ratunek.''',
"3995": "Piszemy [Żegnaj].",
"3996": '''Światło terminala robi się czerwone, a syreny ostrzegawcze wyją.

Robot gwałtownie się trzęsie, jakby odczuwał ból.

<Żegnaj. Żegnaj, ŻegnajŻegnajŻegnajŻegnajŻegnajŻegnajŻegnajŻegnajŻegnajŻegnaj>

Jedno słowo wypełniło cały ekran, po czym robot wybuchł przed twoimi oczami, sypiąc drzazgi metalu i szmacistą masę.''',
"3997": "Piszemy [Głupek].",
"3998": "Wygraj walkę, by zdobyć podarunek E.G.O Poparzenia i podarunek E.G.O Charge",
"3999": '''Robot zaczyna trząść się nie do opanowania.

Nie ze strachu, nie—z gniewu.

Może wie, co znaczy słowo wypisane na terminalu?

<Wykryto wrogą istotę. Wykryto wrogą istotę.>

<Rozpoczynam procedurę eksmisji zgodnie z Regulaminem D63ICRQ1!>

Robot zaczyna dziko wymachiwać ramionami.''',
"4000": '''„Ten teren jest mój.”

„Tu gra się według moich zasad, albo wcale!”

Z tych słów bije, że konsekwencje mogą być przykre.

„Zagrajmy w kamień, papier i nożyce!”

„Ja pokażę nożyce. A ty?”''',
"4001": "Pokazujemy kamień.",
"4002": '''Poczułeś, że tu trzeba wygrać.

Przyjrzał się twojej zaciśniętej pięści i uśmiechnął się.

„Przegrałeś.”

Potem przemienił jedno z ramion
w wielkie nożyce, by odciąć twe ramię.''',
"4003": "Pokazujemy papier.",
"4004": '''Może być dobrym pomysłem niechcący przegrać i zagrać razem z nim.

Wpatrzył się w twoją otwartą dłoń i zrobił się nadąsany.

„Wygrałeś. Nożyce przydają się dopiero, gdy w pobliżu tkanina.”

Potem położył ci w dłoni małą laleczkę jako nagrodę.

„No i proszę, laleczka zrobiona z nożyc i tkaniny.”''',
"4005": "Pokazujemy nożyce.",
"4006": '''Uznałeś, że ani wygrana, ani przegrana nie skończy się dobrze.

Patrząc na wasze jednakowo ukształtowane dłonie,
zrobił się dość nadąsany.

„Remis. Myślałeś, że nie pokażę nożyc?”

„Nie bawię się z tymi, którzy mi nie ufają.”
Te słowa zdawały się dzwonić ci w uszach,
gdy zanim zdążyłeś się połapać, otoczenie całkiem się zmieniło.''',
"4007": '''Ten kwiat był kiedyś różą, która mogła być malutka i piękna.

Teraz jednak krew, którą mieści, szpetno cuchnie.

Pijąc i rozrastając się w giganta, wsysała krew przelewającą się ze źródła.

Bez końca.

Chciwie chłonie strumień krwi swoimi rozgałęzionymi korzeniami.''',
"4008": "Zatykamy źródło, by przestało pić krew.",
"4009": '''Źródło zostało zatkane, by nie mogło pić przelewającej się krwi.

Jednak dla róży to nieuczciwy ruch.

To nie róża sprawiła, że źródło przepełniło się krwią.

Po prostu zapuściła tu korzenie, bo lubiła krew.

Skoro źródło tego, co kochała, zniknęło, spróbuje wziąć naszą.''',
"4010": "Rozbijamy wylot źródła, by wypłynęło więcej krwi.",
"4011": '''Kiedy wylot źródła został rozbity, krew, która kiedyś musiała należeć do kogoś, popłynęła wodospadem i na różę.

Jakby ogarnięta radością, róża wymachiwała korzeniami i kładzie się w kałuży krwi.

Tak róża opadła nisko i zatonęła w krwi.

Pośrodku zakwitł mały kwiat.

Czy to miała być wdzięczność? Ostrożnie go podnieśliśmy.''',
"4012": "Karmimy ją krwią Grzeszników",
"4013": '''Co to za krew wypełniająca źródło? Od kogo—czy czego—pochodzi?

Zamiast karmić ją tą tajemniczą krwią, postanawiam dać jej krew Grzeszników.

Róża nasiąknięta krwią wyciąga płatki, a mimo to tęskni za naszą krwią.

Róża pije krew Grzeszników, a u podstawy jej łodygi zakwita mniejszy kwiat.

Może wręcza nam podarunek w zamian za krew. Ostrożnie podnoszę kwiat.''',
"4014": '''Coś skrzypiącego, zgrzytającego i trzęsącego się stoi przed nami.

W jego wnętrzu chlapa różowa ciecz.

Kołysze się za każdym razem, gdy zbiornik na ciecz się poruszy.

Albo to może ruch cieczy porusza wielkie szklane ciało.

Ciecz zdaje się składać z wielu rzeczy i wielu istot.

Każda kropelka ma własną twarz.

Jedna smutna kropelka jest odpychana przez pozostałe o złośliwych twarzach.

Szklany gigant drży i wypluwa różową kropelkę.

Kropelka płacze.''',
"4015": "Pocieszamy różową kropelkę.",
"4016": "Test z Przewagą Żądzy i Dumy. Sukces daje podarunek E.G.O bez atrybutu.",
"4017": "Wkładamy różową kropelkę z powrotem do jej różowego ciała.",
"4018": '''„Ścieram ze wszystkiego kurz.”

„Sprzątanie sprawia przyjemność.”

„Lubię być takim jak inni.”

„…….”

„Szczerze mówiąc, mam rozterki.”

„Model obok mnie chwalił się, że ma wiele części, których inni nie mają.”

„Czy to właśnie czyni kogoś wyjątkowym?”

„Czy jestem wyjątkowy taki, jaki jestem?”''',
"4019": "Jesteś wyjątkowy.",
"4020": '''„Nie. Nie jestem wyjątkowy.”

Nie licząc się z odpowiedzią, wydaje stanowczą odpowiedź.

„Będę żył zwyczajnie, tak jak teraz, tak jak mi przydzielono.”

Potem zniknął w ciemności, wirując zadziwiająco szybko.''',
"4021": "Nie jesteś wyjątkowy.",
"4022": '''„Czyżbym nie był wyjątkowy, nie wyjątkowy, nie wyjątkowy?”

Po opóźnionej odpowiedzi nagle zaczął obrywać ze swojego ciała wszystkie sprzątające gadżety i wbijać się w ściany.

Trzeł ciałem o inne przedmioty, sypiąc iskrami, jakby próbował coś do siebie przytwierdzić.

Zatrzymał się dopiero po dłuższej chwili.

„Chyba chciałem być wyjątkowy.”

Pusty głos zdawał się dopiero docierać do uszu, gdy on już zniknął.''',
"4023": "Zabieramy obraz.",
"4024": '''Gdy zdjęliśmy obraz ze ściany, ciężar pełzającego uczucia opadł nam na plecy.

Rozejrzenie się pokazało, że lepkiego dymu tryska teraz znacznie więcej niż wcześniej.

„To był mój jedyny dom...”

Jego wysiłek, by powstrzymać język, brzmiał niemal jak zawodzenie.

Gdy próbowaliśmy odłożyć obraz z powrotem...

„Nie! Nie rób tego... Zabierz go. Uznałem.”

Krzyknęło.

„Zabierz go i uciekaj, nim ja zabiorę twój dom. Szybko.”

...Posłuchaliśmy jego prośby i w pośpiechu opuściliśmy miejsce.''',
"4025": "Zostawiamy obraz w spokoju.",
"4026": '''Przyglądanie się temu obrazowi nie miało w sobie nic z czystej admiracji.

Wykraczało poza wpatrywanie i stawało się obsesją, w pewnym sensie przywiązaniem.

Postanowiliśmy nie zabierać obrazu.

„Czemu... czemu go zostawiasz...”

Głos mu się trząsł, lecz czuć w nim było nutę ulgi.

„Tak... To mój dom, do którego nie mogę wrócić. Samo patrzenie na niego boli... ale gdybym nie mógł nawet tego, spokój umysłu by odszedł.”

„Choć boli mnie, że zostawiasz obraz w spokoju... muszę ci podziękować. Weź to zamiast tego, przyda się w podróży.”

Wręczył nam coś świecącego i wrócił do wpatrywania się w obraz.''',
"4027": '''Sufit tego pokoju był przesadnie wysoki. Ale szerokość tak mała, że niezależnie od spojrzenia czuć było tylko ciasnotę.

Wewnątrz na krześle siedziało coś wyglądającego jak starzec. Wpatrywało się w obraz na ścianie, nie drgając ani o jotę.

Za nim smużył się ciemny, gęsty i lepki dym.

Może właśnie tak wyglądałoby samotstwo, gdyby go uwidocznić.

„Cóż młody przybywa do tego pokoju.”

Zagadnął nas, nie odrywając oczu od obrazu. Od kiedy nas zauważył?

„Chcesz posłuchać moich opowieści?”''',
"4028": "Mówimy, że chcemy posłuchać opowieści.",
"4029": "Zdobądź podarunek E.G.O bez atrybutu zależnie od następnego wyboru",
"4030": '''„Moje opowieści są tak długie, że młody jak ty posłuchawszy jednej może stać się starym jak ja.”

„Te długie, długie opowieści... Kończą się tylko jednym: chciałem wrócić do domu, ale nie zdołałem.”

Mówi to z długim westchnieniem, jakby chciał pożegnać się z tęsknotą.

„Zdejmij ten obraz ze ściany i weź go ze sobą. Tak będzie lepiej.”''',
"4031": "Wychodzimy bez słuchania.",
"4032": '''„…….”

Bez odpowiedzi próbowaliśmy wyjść z pokoju i zamknąć drzwi.

W tej samej chwili przez zwężającą się szczelinę widać było, jak wybujały i tryska dym samotności.

Szybko przymknąłem drzwi... lecz nie zdołałem powstrzymać obłoku dymu, który przemknął przez szczelinę.''',
"4033": '''W ciemności migoczą na błękitno gwiazdy.

Z bliska widać, że to wcale nie gwiazdy.

To człowiek wymachujący ramionami, trzymający w dłoniach błękitne kule.

„To gwiazdy.”

Ta osoba twierdzi, że trzyma gwiazdy.

Jakby prześwietliła mi umysł i wiedziała, co myślę.''',
"4034": "Mówimy, że to kule.",
"4035": "Zgadzamy się, że to gwiazdy.",
"4036": '''Stwór podobny do stonogi owinięty jest zbutwiałym kawałem tkaniny.

Tkanina cuchnie rozkładającymi się ciałami, jakby służyła za całun.

Po całym jego ciele zwisają dziwne książeczki.

Z bliska widać, że to modlitewniki.

W co wierzy i za co się modli?''',
"4037": "Pytamy, w co wierzy.",
"4038": '''Na pytanie, w co wierzy, opuszcza głowę.

Gdy tylko pomyślałem, czy wskazuje na ziemię, zaczął drżeć i potrząsać licznymi nogami.

„To... wygląda na rozgniewane.”

Nagle odbił się od ziemi i rzucił się na mnie.

Wiara po prostu działa jako pewne przekonanie.

Zakwestionowanie jej istoty... może nie było tym, co powinniśmy zrobić.''',
"4039": "Zrywamy jeden z modlitewników z jego ciała.",
"4040": "Test z Przewagą Gniewu i Ochłoty — podarunek E.G.O Tonienia.",
"4041": '''To muszą być węże, robaki, albo uosobienie zaprowadzonego pokoju.

Z bliska widać, że płot z drutu i niezliczone zwłoki zaplątane w niego mają się ruszać.

Te plecionki ciała splątane w bolesne uwięzi to zapewne szczątki tych, którzy zginęli w wojnie toczonej kiedyś.

Teraz porusza się jak istota żywa, krążąc tam, gdzie może toczyła się Wojna Dymów.

Koncertyna była linią, która dzieliła ciebie i mnie, i przegrodą.

Teraz ten zardzewiały, skąpany we krwi drut wiąże nas razem i ściska tak, że nasze ciała i oczy stykają się ze sobą.''',
"4042": "Podkradamy się i odcinamy kawałek drutu.",
"4043": "Test z Przewagą Gniewu i Dumy. Sukces daje podarunek E.G.O Krwawienia.",
"4044": "Nacinamy czubek palca, by kapnął na drut moja krew.",
"4045": '''Tang- Tang- Tang-

Dźwięk roztrzaskującego się plastiku towarzyszy chlupotaniu cieczy.

Wygląda na coś, czym był kiedyś pracownik jakiejś firmy.

Wskazują na to jego znoszona formalna odzież i identyfikator pracownika.

Identyfikator jest tak opluchany i zabrudzony, że trudno go rozpoznać.

Pracownik, mając na głowie pudełko pełne Enkefaliny, uderza nim w to, co wygląda jak drzwi pokoju izolacyjnego.

Wokół jego szyi założony jest gumowy o-ring. Czy po to, by Enkefalina się nie rozlała?''',
"4046": "Przecinamy o-ring.",
"4047": "Test z Przewagą Smutku i Zazdrości — podarunek E.G.O Charge.",
"4048": "Nie przecinamy o-ringa.",
"4049": '''Tang- Tang- Tang- Bicie głową w drzwi i chlupot nie ustają.

Nadal przyglądam się i nasłuchuję.

Uważniejsze słuchanie ujawnia, że dźwięki mają rytm. Może skrywa się w nim radość.''',
"4050": '''To ciemny las, pełen mgły i pnączy.

Jabłko, zbutwiałe, lecz wciąż żywe, przybiega do mnie w wielkim pośpiechu.

„Proszę, pomóż mi, muszę się schować.”

„Jestem tylko małym, biednym jabłkiem... Przeklętym i porzuconym.”

Zanim zdążyłem odpowiedzieć, jabłko schowało swoje małe ciało za moją nogą.

„…….”

Spośród mgły pnącego lasu dobiega stukot kopyt.

To gigantyczny koń utkany z pnączy.

Na nim siedzi istota z głową róży.

Koń pnączy staje przede mną i zionie ciężkimi oddechami, cuchnącymi zieloną trawą.

„Poluję na kogoś. Sprawa do pilnego załatwienia.”

„Szukam jabłka, które zamierza stać się księżniczką, nie znając swojego miejsca.”

„Musi przejść tędy. Wiesz, w którą stronę odeszło?”''',
"4051": "Mówimy prawdę.",
"4052": "Mówimy, że nie wiemy.",
"4053": "Wygraj walkę, by zdobyć 2 podarki E.G.O Rupture",
"4054": '''„Nie wiesz? Jasne. Jeżeli taki jest wyznaczony bieg tej opowieści, trzeba mu iść za nim.”

„A jednak... jak tłumaczysz tę rzecz ukrywającą się za twoją nogą?”

Istota pyta nas z wrogością w głosie. Musiała dostrzec drżące za moją nogą jabłko.

Po krótkiej naradzie z Grzesznikami postanowiłem spróbować skłamać istocie.

„... Mówisz, że to granat, a nie jabłko? Czy bierzesz mnie za bzdurnego głupca? ”

„Dosyć gadania. Ustąp drogi, albo zaznasz mojego gniewu!”

Istota rusza na nas szarżą, dziko wymachując lassem nad głową.''',
"4055": "Wskażamy zupełnie inny kierunek.",
"4056": "Test z Przewagą Dumy i Zazdrości. Sukces daje podarunek E.G.O Rupture.",
"4057": '''Gigantyczne stworzenie podobne do jaszczurki, o zimnej maszynowej skórze, stoi przed nami.

Jego długi ogon, ukształtowany jak ludzka dłoń, wygina się we wszystkie strony, po czym prostuje się i celuje we mnie palcem.

„Niebiański dowódca jest tym, komu służę.”

„Obowiązkiem sługi dowódcy jest wykonywać rozkazy.”

„Powiedz, co rozkazujesz.”''',
"4058": "Rozkazuję śmierć.",
"4059": "Rozkazuję życie.",
"4060": "Nie rozkazujemy niczego.",
"4061": "Test z Przewagą Smutku i Dumy. Sukces daje podarunek E.G.O Tonienia.",
"4062": '''Klekot-

Klekot-

Góra zrobiona z dziurawych kamieni. Okrywa ją gęsta biała mgła.

Słychać, jak kamienie rozbijają się o siebie.

Istota o długich kończynach i kamiennej skórze układa wieżę.

Czyżby kamienna wieża składana na spełnienie życzenia?

A może to mogiła, która grzebie kogoś żywcem?''',
"4063": "Kładziemy jeden kamień na wieżę.",
"4064": "Test z Przewagą Lenistwa i Smutku. Sukces daje podarunek E.G.O Poise.",
"4065": "Powalamy mogiłę.",
"4066": '''Wilgotny i śliski — to szmaragdowy las.

Zielony deszcz lał gęsto, wyglądając na dosyć lepkiego.

Tuż obok widzisz kogoś, kto trzyma wielką łodygę trawy na kształt parasola.

„Och, radziłbym nie łapać tego deszczu.”

„No już, wejdźcie pod ten parasol, wszyscy.”

„Jeśli zmokniecie w tym deszczu, możecie rozpuścić się od głów.”''',
"4067": "Wchodzimy pod parasol i czekamy, aż deszcz ucichnie.",
"4068": "Wygraj walkę, by zdobyć 2 podarki E.G.O Poise",
"4069": '''„No i jak, pod tym parasolem jest tak przytulnie, prawda?”

„Ten przeklęty deszcz za każdym razem odbiera mi całe jedzenie.”

„Dobrze, że waszych smaków przynajmniej uda się utrzymać.”

„Och, martwisz się, że deszcz coś rozpuszcza? Hahaha, skądże. Ten deszcz raczej was uleczy.”

„To czemu mówiłem, że rozpuszcza, pytasz?”

„No bo gdybyście zmoknęli w tym deszczu... musiałbym włożyć dodatkową robotę w to, by roztapiając wasze gładkie, śliskie skorupy, zdrapać je własnymi rękami.”

„Ale na szczęście... oszczędzicie mnie trudu.”

Skończył mówić, przyjmując szeroki uśmiech jak na najweselszą okazję.

Deszcz powoli cichł.''',
"4070": "Mokniemy w deszczu i opuszczamy miejsce.",
"4071": "Test z Przewagą Ochłoty i Smutku. Sukces daje podarunek E.G.O Poise.",
"4072": "Wyciągamy rękę, by dotknąć",
"4073": '''Dłoń Grzesznika, która sięgnęła—czy może została podana—topi się, nie topiąc.

Dłoń, którą miał, przepadła, lecz dłoń z innego wymiaru niezwłocznie ją zastąpiła.''',
"4074": "Wychodzimy z pokoju",
"4075": '''Choć po wyjściu nic więcej się nie wydarzyło, na szyi znalazłem coś.

Noktowizor.

To się przyda, gdybyśmy trafili na przepaście czarniejsze od smoły.''',
"4076": '''To pusty, betonowy pokój.

A jednak nie mogę pozbyć się zimnego przeczucia, że coś tu może być.

Pozostali Grzesznicy śmieją się z moich słów, nie zgadzając się.

W pokoju jest jeden włącznik.''',
"4077": "Naciskamy włącznik.",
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
print(f"parts_41.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
