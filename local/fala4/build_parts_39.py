# -*- coding: utf-8 -*-
# fala4 parts_39: AbEvents seq 3789-3885 (braki: 3791). ActionEvents_Mirror: zapisywany pergamin (papier z robotą), żółty zachód/motyli, miś z gwoździami (opatrunki/uścisk), księga ze skóry/trzy oczy/świece, posąg Buddy Mūrti (dzwon/brązowy pierścień/moneta), lis z parasolami, lalka skóry (miny), drewniana lalka z talizmanami, rozżarzony byk/woda, alkohol w parze (wróżka-nalewka), dżinn z fairy wine, pisarz/szmaragdowa tablica, rozdarty krzew róż/gaj.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_39.txt"
OUT = ROOT / "fala4" / "parts_39.json"

RAW = {
"3789": "Zostawiamy to w spokoju.",
"3790": '''"Kim jesteś, i co cię sprowadza tu?"

Kartka papieru szeleści, zwracając się do ciebie.

"Cóż, idealnie trafiłeś w porę;
mam pilne zajęcie do załatwienia.
Nie weźmiesz tego na siebie?"

Podstawił inną kartkę, pokrytą szpetnymi literami.
Niestety, to linie i kropki, których kompletnie nie da się pojąć.

"No, jak? Weźmiesz się do tego?"''',
"3792": "Trząsamy głową.",
"3793": '''"Patrz na te motyle! Czyż nie są po prostu śliczne?"

"I popatrz jeszcze na ten zachód słońca!
Naprawdę daje ochotę na spacer."

"Czemu nie zatrzymasz się na moment
i nie odetchniesz tu odrobinę?"

Coś żółtawego ciepło mruga do ciebie.''',
"3794": "Robimy przerwę.",
"3795": '''"Czy nie było męcząco dojść aż tutaj?"

"Naprawdę, zerknij na te motyle.
Samo patrzenie na nie ogrzewa serce."

Zgodnie z sugestią głosu patrzyłeś na migoczące motyle.
Czujesz, jak serce ciepło się rozlewa.

"Wygląda na to, że niektóre zechcą pójść z wami!"

Rój motyli zaczął podążać za tobą,
nawet gdy opuściłeś ten malowniczy zakątek.''',
"3796": "Ignorujemy to i odchodzimy.",
"3797": '''"No właśnie, musi być bardzo zajęty!"

Wykonało ten sam gest, co przy pierwszym powitaniu.
Może od początku machało na pożegnanie.

"Kiedyś indziej, przyjmuję!"''',
"3798": '''Miś pluszowy cierpi, z gwoździami wbitymi w jego ciało.

Krwawe plamy zdobiące go
są wymownym znakiem całego czasu spędzonego w bólu.

Dziury, które powinny być jego oczami, są puste.
Wewnątrz pozostały tylko suche czerwone ślady.

Mimo to stoi z ramionami szeroko rozpostartymi,
starając się spełniać swoją powinność dawania uścisków.''',
"3799": "Wyjmujemy gwoździe.",
"3800": "Test z Przewagą Żądzy i Smutku. Sukces daje podarunek E.G.O Krwawienia.",
"3801": "Opatrzamy jego rany.",
"3802": '''Przyklejasz plastry
do dziur w jego piersi.

Krew wycieka i nasiąka w nich.
Rana wciąż wygląda na bolesną.

Dajesz mu kilka dodatkowych opatrunków,
dopilnowawszy, że wytrzymają dobry kawał czasu.''',
"3803": "Obejmujemy Grzeszników.",
"3804": "Wygraj walkę, by zdobyć 2 podarki E.G.O Krwawienia",
"3805": '''Uścisk tego pluszowego misia byłby bardzo trudny, jak na wszystkie gwoździe sterczące z jego ciała.

Zamiast tego postanawiam przytulać Grzeszników po kolei, żeby zobaczyć, jak zareaguje.

Większość Grzeszników odpycha mnie, zmieszana tą nagłą niezręcznością...

... lecz miś niecierpliwie tupie nogami, najwyraźniej zazdrosny.

Chyba tak naprawdę chciał tylko czułości?

Miś rzuca się w naszą stronę, jakby prosił, byśmy przytulili i jego.''',
"3806": '''Świece cicho dogaszają.
Skrzypienie pióra to jedyne, co wypełnia przestrzeń.

Trzecie oko po kolei surowo wpatruje się
w wielki tom oprawiony w skórę.

Nie wiadomo, na co patrzy i przepisuje,
czy też czy podpowiadają mu własne myśli;
ręce i tak piszą niestrudzenie.

Tęskniąc za zniszczeniem i zagładą,
pisze i pisze i pisze.

Czujesz, że zapisywane ustępy mogą być przepowiednią jakiegoś miejsca i czasu.''',
"3807": "Gasimy świece.",
"3808": '''Po kolei uśmierzałeś świece.

Przestrzeń robiła się coraz ciemniejsza,
lecz jego ręce nie zamierzały przestać.

Jedyne światło, jakie zostało,
to pióro w jego dłoni.

Nawet ono zostało uśmierzone naszym oddechem.

Wtem, całe miejsce pogrążyło się w mroku.

Jedyne, co zostało,
to pióro w jego dłoni.''',
"3809": "Podglądamy księgę.",
"3810": "!@)(!@&)&*%(%@!@#*(#)*(%&!@#$\\n\\n@$*@)$ ?\\n@#$!!@#* !\\n@*()!%&$(^!!!!@&(@)",
"3811": "Zbieramy świece razem.",
"3812": '''Zgromadziłeś porozrzucane świece w jednym miejscu.
Płomienie nagle strzelają w górę, gdy podmuch wiatru przeleci obok zgromadzonych świec.
@#$!!@#*!
Ledwie słup płomienia dotyka księgi, wszystkie trzy oczy wywracają się ku Grzesznikom.''',
"3813": '''W czerwonym pokoju co jakiś czas rozbrzmiewa dzwon.
To ciężki, przytłumiony odgłos.

Posąg recytuje coś.
Nie jesteś w stanie rozpoznać słów.

Lecz czujesz, że cokolwiek to jest,
nie jest to rzecz radosna.

Na palcu posągu jest mosiężny pierścień.''',
"3814": "Nasłuchujemy bliżej",
"3815": '''Zamykasz oczy i skupiasz się na dźwięku.
Co on mówi?

Ta rzecz wygłasza myśli.

Opróżnia siebie, wypowiadając myśli na głos.
Wypycha wszystko z siebie, by nic nie zostało.

To jest sposób posągu na zapomnienie o sobie.

Czujesz, jak i ty znikasz.''',
"3816": '''Zamykasz oczy i skupiasz się na dźwięku.
Zdołasz skupić uwagę bliżej na tym, co mówi.

Ta rzecz recytuje swoje myśli w formie mantry.

Opróżnia się, wypowiadając myśli na głos.

W takim razie ty przyswajasz jego nauki.

Napełnij siebie kazaniem, które wydrął z siebie.

Podczas gdy on zapomniał o sobie, ty zyskujesz jaśniejsze poczucie jaźni.''',
"3817": "Podnosimy mosiężny pierścień",
"3818": "Test z Przewagą Żądzy i Ochłoty. Sukces daje podarunek E.G.O bez atrybutu.",
"3819": "Kładziemy monetę.",
"3820": "Wygraj walkę, by zdobyć podarunek E.G.O bez atrybutu i podarunek E.G.O Tonienia",
"3821": '''Kładziesz monetę przed majestatycznym posągiem Buddy Mūrti.
Gdy nieustanne recytowanie zamiera, w komnacie rozbrzmiewa tylko puste echo dzwonu.
Chyba dotyk świeckości wobec opróżniającej się formy coś wywołał.
Ci, których pochłonął Budda Mūrti, zaczynają nawalać w pustkę pozostawioną przez recytację.''',
"3822": '''Zaułek śmietniska.
Jego atmosfera jest duszna i nieprzyjemna dzięki wilgoci po deszczu.

W kącie leży sterta starych i podartych parasoli.

Parasole drgnęły.
Przyglądając się bliżej, pod nimi jest duży lis.

Parasole wsadziły zardzewiały drut w jego grzbiet.''',
"3823": "Wyciągamy parasole.",
"3824": '''Parasole wpięte w jego grzbiet zdają się sprawiać mu ból.

Gdy wyryasz je siłą, kawałki jego ciała odrywają się razem z nimi.

Lis pisnął ostry i spojrzał na nas.

Potem strzelił ci parasolem, który trzymał w pysku.

Jakby ganił twoją postawę gonienia rozwiązania bez namysłu.''',
"3825": "Głaszczymy lisa.",
"3826": "Test z Przewagą Żądzy, Lenistwa i Dumy. Sukces daje podarunek E.G.O bez atrybutu.",
"3827": "Zabieramy zgromadzone parasole.",
"3828": "Wygraj walkę, by zdobyć podarunek E.G.O bez atrybutu i podarunek E.G.O Rupture",
"3829": '''Zmiennym pobytem dzień się zacienił; na stosie leżą parasole, które nie zdołają już powstrzymać ani kropli deszczu.

Nie wiadomo, czemu lis odtąd kulał się pod parasolami, ale być może gdy je wszystkie posprzątamy, zdecyduje się ruszyć gdzie indziej.

Lis delikatnie trzyma w pysku stary i zużyty parasol i zaszczekała na nas, jakby nie chciał, byśmy go zabierali.

Po długim rozmyślaniu przyniosliśmy lisowi do pyska zużyty parasol, mając nadzieję, że go chwyci.''',
"3830": '''Coś przywdziane w ludzką skórę tańczy w miejscu, skrzypiąc i trzeszcząc.
Wkrótce mnie dostrzega.
Klęcząc jak pająk, podchodzi i mówi do mnie.

"Wczoraj zrobiłem taką minę."

Fiu-pip. Tak-tata.
"Jaką minę, myślisz, zrobię jutro?"

Fiu. Trrt-tap.
"Jaką minę powinniśmy zrobić?"''',
"3831": "Myślę, że uśmiechniemy się.",
"3832": '''"Uśmiech? Uśmiech? Uśmiech!"

Dziwaczny śmiech wystrzeliwuje, niemal nierozróżnialny od szumu.

"Uśmiechnę się! Uśmiechnę się!"

Krrrt, fiu. Trrt-tap.

Dźwięki sztywnej skóry forsownie rozciąganej, miny gwałtownie się zmieniające.

Dopiero gdy te wszystkie dźwięki przejechały falą, pojąłem, że zabrano moją skórę.''',
"3833": "Nie rób żadnej miny.",
"3834": '''"Żadnej miny?"

"Jak się to robi?"

"Jak? Jak?"

Krrrt, fiu. Trrt-tap.

Mglisty wrzawę zamieszanych dźwięków i szybkich obrotów wzbudzały zawrót głowy...

"……."

Wtem, na miejscu, gdzie stał, pozostała tylko maska ze skóry.''',
"3835": "Płać i płacz, aż utoniesz.",
"3836": '''"Ueeeeeeeh!"

Przeszywające krzyki, jakby bezlicznych istot naraz, wydostały się z siłą rozdzierającą uszy.

"Waah! Waah!"

Gdy oniryczny płacz w końcu ucichł,

już zniknęło, zostawiając tylko wyniszczone umysły.''',
"3837": "Kontynuujemy.",
"3838": "Wybierz, by zdobyć podarunek E.G.O Poise",
"3839": '''Poddając się czemuś,
zacząłeś zdzierać wszystkie talizmany z pokoju.

Gdy to robiłeś, świece zapalały się jedna po drugiej…

Aż pokój wypełnił się
bladym blaskiem.

Drewniana lalka w środku
wyglądała jakby uwolniona od więżącej siły.

Podeszła do ciebie,
podając przedmiot.''',
"3840": "Przerywamy.",
"3841": '''Nic się nie stało.
Lalka po prostu stoi tam, wydając drobne odgłosy.

Talizmany w dłoni zamieniły się w lepką krew,
przeciekającą między palce.''',
"3842": '''Słychać ciche trzaskanie świec.
W tej ciasnej i dusznej izbie stoi drewniana lalka.

Czy talizmany wypełniające pokój są talizmanami życzeń?

Czy ta drewniana lalka o coś wisi?''',
"3843": "Zdzieramy talizmany z lalki.",
"3844": "Wybierz, by zdobyć podarunek E.G.O Rupture",
"3845": '''Gdy je zerwano, lalka klękła.

Czy to błaganie, by jej nie zabierać,
czy gest wdzięczności?

Na razie nie wiadomo.''',
"3846": "Zdzieramy talizmany ze ścian.",
"3847": "Test z Przewagą Lenistwa i Gniewu. Potem, może zdobądź podarunek E.G.O Poise zależnie od następnego wyboru",
"3848": "Zdzieramy wszystkie talizmany.",
"3849": "Wygraj walkę, by zdobyć podarunek E.G.O Rupture i podarunek E.G.O Poise",
"3850": '''Zaczęliśmy zdzierać każdy talizman w pokoju.

Drewniana lalka chodzi wkoło i wewło, niespokojna i zaniepokojona.

Ignorujemy ją i kontynuujemy zdzieranie talizmanów.

Gdy talizmanów zostało już niewiele, drewniana lalka stanęła przed Grzesznikami, jakby mówić im, że dosyć.''',
"3851": '''Jęk bólu rozbrzmiewa w żarze.
Trudno rozróżnić, czy to głos bestii, czy człowieka.

Syczenie palenia
oraz zapach palonego ciała wsiąkają w przestrzeń.

"Proszę! Potrzebuję wody!
Czy ktoś poda mi choćby łyk wody?"''',
"3852": "Dajemy wodę.",
"3853": '''Wlewasz wodę do pyska,
a ona natychmiast wybucha parą.

Jego rozpalone ciało nie przyjmie ani kropli.

Czy to z bólu wywołanego poparzeniem,
czy z frustracji niezgaszonego pragnienia — nie wiadomo,
byk wpada w szał, taranując ściany po kolei.

A potem rzuca się także na nas, bijąc rozpalonym tułowiem.''',
"3854": "Nie dajemy wody.",
"3855": '''Niezdolny do podniesienia własnego ciała,
byk wyje wielkim lamentem.

To żałosny zawodzenie, który roni łzę w twoim oku.

Głęboki, żałobny krzyk dzwonił w powietrzu przez długi czas.''',
"3856": "Pijemy wodę.",
"3857": "Wygraj walkę, by zdobyć podarunek E.G.O bez atrybutu i podarunek E.G.O Poparzenia",
"3858": '''Chyba trochę bez sensu jest wlewać wodę tam do środka.
Zamiast tego pozwalasz pić Grzesznikom, którzy męczyli się w palącym żarze potu.
Byk wyje w rozpaczy...
... Lecz przynajmniej Grzesznikom udało się upić po łyku wody.
Zanim dokończysz myśl, byk rusza szarżą w twoją stronę.''',
"3859": '''Powietrze gęstnieje od pary.

To nie jest po prostu woda gotowana; para ma brunatną barwę.

Poza kurtyną pary słyszysz głos.

"Mhm! Prawdziwy smak jest tylko wtedy, gdy pije się prosto z butelki!"

"Te z zachodu ostatnio dobrze smakują."

"Hej, ty! Lubisz hulankę z trunkami?"''',
"3860": "Lubimy.",
"3861": "Nie lubimy.",
"3862": '''"Pfeh! Nie lubisz jej, bo nie próbowałeś dobrych~ Na!"

Napotyka się ze stanowczą odmową.

"Serio...? Nie wypijesz tego drogocennego trunku?"

Wciąż odmowa.

"Ck... Nastrój mi się psikrusił."

Odłożył butelkę alkoholu i zawrócił w kurtynę pary.''',
"3863": "Nie wyobrażam sobie życia bez alkoholu.",
"3864": "Test z Przewagą Lenistwa i Ochłoty — podarunek E.G.O.",
"3865": "Dzielimy się z każdym",
"3866": '''Szklanka jest dość duża jak na jedną osobę.

Postanawiasz się podzielić ze wszystkimi,
i powoli sączysz swoją porcję.

Nieprzyjemna faktura drapała ci gardło,
lecz smakował zaskakująco dobrze.''',
"3867": "Jedna osoba wypija wszystko.",
"3868": '''Kazałeś najbardziej spragnionemu wypić wszystko.

Podobno smakuje dość dobrze,
lecz nieustannie zwraca.

W jego gardle czuje się jakieś dziwne, dręczące uczucie.
Narzekał też, że kawałki ciała wróżki są gorzkie.

Pragnienie zostało ugaszone,
lecz wygląda na to, że tylko zostało zamienione na inny problem.''',
"3869": '''Jaskinia pełna zapachów, dobrych i złych.

"Dawno nie miałem gości! Trzeba by was poczęstować."

"Nikt tu nic nie zje — już wszystko pochłonąłem."

"Prosto jak widzicie, ta szklanka wróżkowego wina to wszystko, co mam."

"Może i ty wypijesz?"

Gruba, oślizgła dłoń składa propozycję.''',
"3870": '''Szklanka śmierdzi okropnie.
Cuchnie jak zapleśniały but
prysnięty jakimś kwiatowym odświeżaczem powietrza.

Członki wróżek pływają w płynie.

"Czerp do woli!"''',
"3871": "Trząsamy głową.",
"3872": '''Odrzucasz być może serdeczną propozycję.

"Naprawdę? Nie musisz się wstydzić."

Zielona bryła połknęła zawartość jednym łykiem,
nie zawracając sobie głowy pytaniem cię ponownie.

"No, gość nie może odejść z pustymi rękami.
Dlaczego nie weźmiesz przynajmniej tej szklanki?"

Zerkając do niej,
wciąż widzisz zieloną substancję w środku.

Nie sposób w ogóle zgadnąć, co wypił.''',
"3873": "Odsuwamy dłoń.",
"3874": "Wygraj walkę, by zdobyć 2 podarki E.G.O Drgania",
"3875": '''Szklanka w jego grubych dłoniach brzęknie o podłogę,
rozsypując członki wróżek i zieloną ciecz wszędzie.
'Z was to goście! Oto ludzie!'
Usta na brzuchu bryły rozdziawiają się i chlustają kwaśną cieczą w naszą stronę.''',
"3876": '''Zapisuje dobro i zło.
Jego praca to zapisywać osądy tego, kto jest ponad nim.

Nie ocenia tego, co zapisuje.
Wydawać osądy nie jest rolą pisarza.

Pisarz cicho wręczył szmaragdową tablicę.''',
"3877": "Czytamy tablicę.",
"3878": "Test z Przewagą Ochłoty i Dumy — podarunek E.G.O bez atrybutu.",
"3879": "Wydłubujemy litery z tablicy.",
"3880": '''Ostrożnym narzędziem wydrapałeś litery.
Ono po prostu stoi nieruchomo.

Wydaje się uznawać twój osąd za ważny.

W pewnym momencie tablica zaczęła pękać,
aż w końcu rozkruszyła się w pył.''',
"3881": '''Co głosi ta tabliczka?
Wisi na drzewie, pragnąc dać poznać swoją treść.

Jej desperackie zwoływanie jest niemal żałosne.''',
"3882": "Zrywamy różę",
"3883": "Test z Przewagą Ochłoty i Zazdrości. Sukces daje podarunek E.G.O Rupture.",
"3884": "Rozplątywujemy cierniste gałązki.",
"3885": '''Za każdym razem, gdy próbujesz rozplątać winorośli,
blade kawałki ciała odpadają.

Kolczaste gałązki, które myślałeś, że były źródłem obejmującego bólu,
ironicznie trzymały ciało razem.

Ciało wykręca się, gdy jego ciało rozpada się.
Kwiatowe rozkwity rozścielone na ziemi zastępują jego krzyk.''',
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
print(f"parts_39.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
