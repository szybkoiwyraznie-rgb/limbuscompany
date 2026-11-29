# -*- coding: utf-8 -*-
# fala4 parts_40: AbEvents seq 3886-3981 (braki: brak). ActionEvents_Mirror: różany znak, małż na błotnistej równinie, pole kwiatów, pasażer między wymiarami, posąg umysłu, urażone drzewo, ropucha żywicy, rewolwerowicz, raj w oku, błękit, pająk ślubny, 3 czaszki, maszyna z próżniówkami, elektryczna owca, stonoga w zbiorniku.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_40.txt"
OUT = ROOT / "fala4" / "parts_40.json"

RAW = {
"3886": "Powalamy znak.",
"3887": "Wygraj walkę, by zdobyć podarunek E.G.O Rupture i podarunek E.G.O Krwawienia",
"3888": '''Nie wiadomo, co tak rozpaczliwie próbuje przekazać.
Mało prawdopodobne, by wskazywał cokolwiek wartościowego.
Rozkazujesz jednemu z Grzeszników powalić znak, na wypadek gdyby później wprowadzał nas w błąd.
... Pnącza nagle zaczynają się zbierać, podnosząc znak z powrotem. Róże zaczynają kwitnąć we wszystkie strony.''',
"3889": '''Jałowy brzeg błotny cuchnie solą i zgnilizną.
Niewiele tam zostało jadeitowej barwy wody morskiej,
a zdaje się ona niczego w sobie nie mieścić.

Przed tobą kroczy gigantyczny małż.
Z każdym jego krokiem rozpyla śmierdzącą zieloną zawiesinę.

Czy małż jest źródłem skażenia,
czy raczej pracuje nad jego uwięzieniem?''',
"3890": "Pobieramy zieloną substancję.",
"3891": "Test z Przewagą Ochłoty i Smutku. Sukces daje podarunek E.G.O Kłucia.",
"3892": "Podchodzimy.",
"3893": '''Brodzisz przez zazieleniałą zawiesinę.

Z każdym krokiem śmierdzące błoto
przynosi okropny ból stóp.

Nie możesz już ruszyć się naprzód.

Poza trudnością brodzenia,
obawiasz się, że nogi mogą rozpaść się w miazgę, jeśli pójdziesz dalej.

Zanim się zdecydowałeś,
małż odszedł w oddal.''',
"3894": "Rzucamy w niego zieloną substancją.",
"3895": "Wygraj walkę, by zdobyć podarunek E.G.O Kłucia i podarunek E.G.O Drgania",
"3896": '''Zbierasz zieloną substancję do szklanej butelki...
... i ciskasz ją w paszczę gigantycznego małża.
Może zaskoczyłeś go, ciskając mu do pyska butelkę pełną nieczystości.
Małż wypluwa butelkę i zaczyna się przebić przez zawiesinę w twoją stronę.''',
"3897": '''Przed tobą pole białych, a jednak mrocznych kwiatów.
Niebo jest czerwone, powietrze wietrzne i posępne.

Pośrodku pola kołysze się jeden gigantyczny kwiat.

Wygląda jak ktoś machający z oddali.''',
"3898": "Test z Przewagą Ochłoty i Żądzy — podarunek E.G.O Krwawienia.",
"3899": "Machamy w odpowiedzi.",
"3900": '''Machasz, wprzątnięty nutą nostalgii.

W mgnieniu oka wszystkie kwiaty poczerwieniały,
jednocześnie odwracając się w twoją stronę.

Po chwili wpatrywania się w nas
ich czerwone płatki runęły na nas.

To przypominało karę za przybity, niedbały gest.''',
"3901": "Całkowicie to ignorujemy.",
"3902": '''Odwracasz wzrok i kontynuujesz drogę.
Gigantyczny kwiat zaczyna szaleńco się trząść, może próbując przykuć twoją uwagę.
Wygląda trochę nienaturalnie, trochę niepokojąco.
Zbierasz gapowato się przyglądających Grzeszników i uciekacie z pola kwiatów.''',
"3903": '''Widzisz biednego pasażera, uwięzionego między wymiarami.
Większość nigdy nie odkryje, że ta osoba w ogóle zniknęła.

Cóż, firma transportowa wiedzieć by mogła,
lecz po prostu udawać będzie, że pasażer nigdy nie istniał.

Zagubiony i porzucony, wyrzucony jak śmieć,
nie ma już miejsca w Mieście.''',
"3904": "Wskażamy mu palcem kierunek.",
"3905": "Test z Przewagą Smutku i Lenistwa. Sukces daje podarunek E.G.O bez atrybutu.",
"3906": "Stojemy nieruchomo.",
"3907": "Wygraj walkę, by zdobyć podarunek E.G.O bez atrybutu i podarunek E.G.O Charge",
"3908": '''Bezmyślnie wpatrywał się w naszą stronę.

Potem, jakby coś pojął, ruszył powłócząc nogami w naszą stronę.

Gdy się zbliżył, zdołałeś rozpoznać,
że ta istota to pracownik firmy, nie pasażer.

Zdradził go identyfikator wiszący na piersi.

Ten uwięziony pracownik zbliżał się do nas,
gotów odtworzyć rutynowe ruchy.''',
"3909": "Odprowadzamy go osobiście.",
"3910": "Test z Przewagą Smutku i Żądzy. Sukces daje podarunek E.G.O Charge.",
"3911": '''Czasem umysł błądzi.

Dokąd takowy umysł trafia?

Gdyby miał fizyczne przeznaczenie,
musiałoby ono wyglądać tak.

Pusty, przypominający człowieka posąg
to miejsce, gdzie taki umysł postanowiłby osiąść.

Teraz wyciąga ramiona, próbując chwycić cokolwiek.''',
"3912": "Wyciągamy rękę, by chwycić jego dłoń.",
"3913": '''Próbowałeś uścisnąć jego dłoń,
lecz nie można było jej dotknąć.

To było złudzenie—coś, co istnieć nie powinno—widzialne.

Cofnął ramię,
jakby i ono to pojęło…

Potem połamało się samo,
zamieniając w niewielki posąg.''',
"3914": "Odmawiamy.",
"3915": "Test z Przewagą Smutku, Ochłoty i Dumy. Sukces daje podarunek E.G.O Drgania.",
"3916": "Dolewamy jeszcze trochę wody.",
"3917": '''Po kolejnym podejściu i rozejrzeniu się,
drzewo wydało się pełniejsze życia, niż sądziłeś najpierw.

Groźna aura także gdzieś po drodze zniknęła.

Czyżbyś rzeczywiście ugasił jego odwieczne pragnienie?
Gałązka zaszumiała i podniosła się do ciebie.

Wręczyła ci garść podarków
na znak wdzięczności.''',
"3918": '''Próbujesz lać więcej wody,
lecz nadal wyparowuje ona w mgnieniu oka.

Może wchłania teraz mniej?
Przyglądając się jeszcze raz, nie dostrzegasz zmian.''',
"3919": '''Na jałowej równinie stoi drzewo pełne urazy.

Miejsce przesyca aurą obrazy.
Coś w niebie wydaje się niezgodne ze sobą.

Dostrzegasz gałązkę rosnącą z drzewa jak ramię.

Choć drzewo się nie rusza, wygląda, jakby czegoś chciało.''',
"3920": "Spryskujemy wodą.",
"3921": "Wybierz, by mieć szansę zdobyć podarunek E.G.O Rupture",
"3922": '''Spryskałeś wodę wokół drzewa.

Rozgrzała się i wyparowała,
jakby trafiła na rozżarzoną patelnię.

Nie dostrzegasz w drzewie żadnej zmiany.

Może gałązka stała się żywsza?
Tak czy siak, trudno to rozpoznać.''',
"3923": "Łamiemy gałązkę.",
"3924": '''Łamiesz gałązkę przypominającą ramię, która od dawna nie dawała ci spokoju.

Do uszu dobija się kakofonia przeraźliwych krzyków.

Zauważasz, że krzyki płyną z gałązki.

Choć cię to przeraża, silnie czujesz,
że jeśli ją wyrzucisz, spotkaą cię straszne konsekwencje.''',
"3925": '''"Kruhuu, kruhuu, kruhuu."
W jaskini płacze gigantyczna ropucha.

Jaskinię plamią łatwy ciemnoniebieskiej żywicy.

Ta żywica jest jak smutek.
Sok smutku, nieco inny niż łzy czy żal.

Ropucha nosi tę żywicę przy sobie.''',
"3926": "Naśladujemy płacz.",
"3927": '''"Kruh-huh, kruhuu."
Ropucha odzywa się innym dźwiękiem, jakby odpowiadała.

Brzmi to jak potwierdzająca odpowiedź.

Wysuwa długi, błękitny język,
porywając kogoś z naszej grupy.

Po chwili ta osoba wraca z jego pyska.

Wydaje się przesiąknięta…
wilgocią, czy smutkiem.''',
"3928": '''"Kruhik, kruhuu."
Płacz ropuchy jest tępy i ciężki.

Nie wygląda, by zrozumiała to, co usłyszała.

Po kilku takich próbach
odskoczyła ze swojego miejsca.

Na miejscu zostaje jedynie lepka błękitna żywica.''',
"3929": "Siadamy i czekamy.",
"3930": '''Minęło niemało czasu, choć trudno powiedzieć ile.

Kiedy czekałeś, aż ropucha przestanie płakać,
wpatrywała się w nas, powoli otwierając i zamykając powieki.

Z krótkim, śliskim dźwiękiem
długi, błękitny język
wysunął się w naszą stronę.

Na języku leżała
gałka oczna należąca do ropuchy.

Gdy ją podnieśliśmy,
ropucha mrugnęła do nas drugim okiem
i ruszyła w swoją drogę.

Czy tak dziękuje za poświęconą uwagę?''',
"3931": "Zatykamy uszy.",
"3932": '''"Czy... wszystko w porządku, Wykonawczy Zarządco...?!"

<… No, jasne?>

"No pewnie dlatego, że zamiast głowy ma zegar!"

Zatykanie uszu najwyraźniej nie pomaga wcale przeciwko płaczowi ropuchy; Grzesznicy zaczynają się wijać z bólu.

Aż w końcu ktoś nagle uznaje, że ma dosyć tej ropuchy i dziko wymachuje bronią w stronę istoty.''',
"3933": '''Na placu stoi ktoś.

Patrzy w tę stronę, wymachując ramieniem.

Dziura w jego głowie może być okiem,
albo śladem po kuli.

Jeśli tak, musiała być dziełem
rewolweru w jego dłoni.

Ta osoba celuje w ciebie z broni.''',
"3934": "Podchodzimy.",
"3935": '''Wycelowana broń cię nie przeraża.

Nawet gdyby pociągnęli za spust…

Nieważne, ile razy kurk uderzy.

Wiesz, że kula trafi tę osobę w głowę.

W mgnieniu oka
broń wymierzona w jego własną skroń,
wkrótce oddaje strzał.

Osoby nie ma,
na podłodze zostaje tylko popielaty płaszcz.''',
"3936": "Kucajemy i osłaniamy głowy.",
"3937": '''Nadchodzące szczęście przelatuje obok, jeśli je omijasz.

Nieszczęście, które próbowałeś uniknąć, wraca, by cię ugryźć.

Chociaż broń była wymierzona w jego głowę,
kula poleciała w twoją stronę.''',
"3938": '''Skupisko gałek ocznych patrzy w tę stronę.
Ta w środku wygląda jak konar drzewa, lecz jest człowiekiem.

Raj czasem drąży w głąb;
innym razem gniazduje w sercu.

Gdy już zapuści korzenie, ten raj
można ujrzeć jedynie oczami kogoś innego.''',
"3939": "Zamykamy oczy.",
"3940": '''Nawet z zamkniętymi oczami raj pozostaje.

Dopóki raj jest wszczepiony,
nie ma sposobu, by odwrócić wzrok
od tego, czego widzieć nie chcesz.

To znaczy: widzieć możesz tylko
to, co on ci każe ujrzeć.

Choć oczy były zamknięte,
wzrok pozostawał otwarty.

Zamknięcie ich będzie na zawsze niemożliwe.''',
"3941": "Odpowiadamy spojrzeniem.",
"3942": '''Wpatrujesz się w nie, nie mrugając.

Jego oczy nawet nie drgną.

Tym oczom jest obojętne, czy żywiciel dyga z bólu.

Nie ty jesteś tym, na co patrzą te oczy.

To musi być raj gdzieś za mną.''',
"3943": '''Ach, jak to błękitne.

Ta czysta barwa błękitu
nie wpuszcza nic bliżej.

Kiedy próbujesz podejść bliżej, ciało zostaje odpychane.
A jednak jest tak, tak błękitne.

Pragniesz posiadać tę barwę.

Ta nieodparta pokusa
niemal cię rozrywa.''',
"3944": "Naprzód.",
"3945": "Wybierz, by zdobyć podarunek E.G.O Obuchowych",
"3946": '''Błękit.

To błękit.

Jesteśmy błękitem.

Ja też jestem błękitem.

GŁĘBOKIEJEDNAKBLADESMUTNEJEDNAKWESOŁEMROŹNEJEDNAK
CIEPŁEOSTREJEDNAKMIĘKKIECHŁODNEJEDNAKDUSZNE''',
"3947": "W tył.",
"3948": '''Ach, jesteśmy tylko zanieczyszczeniem.

By naprawdę być błękitem,
tego, kto prawdziwy błękit ma,
trzeba pozostawić samego w jego błękicie.

Odbiło nas.

Dziwna, unosząca na duchu aura
otuliła nas.''',
"3949": "Ruszamy w dalszą drogę.",
"3950": '''Bierzesz się w garść i odwracasz wzrok.

Nie wolno dać się złapać na jego pokusę.

Będziesz trzymać od niego wzrok z dala,
i zapomnisz, że w ogóle takie coś widziałeś.''',
"3951": '''To pajęcze gniazdo utkane z ciernistych pnączy,
wypełnione kwiatami, być może kiedyś służącymi do świętowania.

Pąki wyglądają, jakby wypełniała je czyjaś krew.
Panna młoda i pan młody człapią między nimi.

Kiedy biegają wkoło,
krew sączy się z ich dłoni i stóp.

Wygląda na to, że zmieniają stron
zanim dolna z nich straci zbyt wiele krwi.''',
"3952": "Zrywamy kwiat.",
"3953": '''Kiedy zerwałeś kwiat skąpany we krwi, rozradował się.

Te gratulacyjne kwiaty
mogą teraz działać jak klątwa,
nie pozwalając im opuścić gniazda.

Tych kwiatów para nie zasadziła i nie wychowała.

Płatki żywiły się
czyjąś naiwnością.''',
"3954": "Wyrywamy pnącza.",
"3955": '''Kiedy wyrwałeś pnącze, rozdarło się krzykiem.

Choć im to sprawia ból, to wciąż ich dom.

Kto go zniszczy, zapracuje na nienawiść.

Może nie być mądrze tak lekkomyślnie zbliżać się do ich cierpienia.''',
"3956": '''Próbowałeś zerwać pnącza,
lecz okazały się twardsze, niż wyglądały.

Po paru szarpnięciach
na dłoniach zostają tylko podrapania.

Cicho przypatrywali się temu zajściu.

Wyglądali zarówno na rozgniewanych,
jak i jakoś przestraszonych.''',
"3957": '''To ciemna jaskinia.

Dźwięki twardych przedmiotów uderzających o siebie głośno rozbrzmiewają w nieregularnych odstępach.

Hałas płynie z trzech wielkich czaszek. Podchodzą do nas, grzechocząc i klekocząc.

Nie mają ciał. Więc toczą się. I nieustannie wydają dźwięki, mimo że się toczą.

Przyglądając się trzem czaszkom, które potoczyły się do naszych stóp, dostrzegamy, że mają różne miny.

Czy mamy wybrać jedną z nich?''',
"3958": "Wybieramy czaszkę, która się śmieje.",
"3959": "Wybieramy gniewną czaszkę.",
"3960": "Test z Przewagą Gniewu i Zazdrości. Sukces daje podarunek E.G.O Rupture.",
"3961": "Wybieramy oszalałą czaszkę.",
"3962": "Test z Przewagą Żądzy i Smutku. Sukces daje podarunek E.G.O Kłucia.",
"3963": '''Przenosi ciężkie przedmioty, nie odzywając się.

Kiedy pracuje,
liczba na elektronicznym wyświetlaczu zdaje się aktualizować.

Maszyny istnieją dla celu.
Czujesz, że powinieneś wydać mu rozkaz.''',
"3964": "Rozkazujemy mu przenosić bagaże.",
"3965": "Test z Przewagą Zazdrości, Ochłoty i Lenistwa. Sukces daje podarunek E.G.O Drgania.",
"3966": "Rozkazujemy mu nic nie robić.",
"3967": '''Maszyna bez celu jest skazana na utratę
sensu swojego istnienia, nawet gdy sprawna.

Maszyna, której celem jest nic nie robić,
zrobi wszystko, by osiągnąć swój nakaz.

Z głośnym wrzeniem
korpus maszyny zaczyna się nagrzewać, wydmuchując gorącą parę.

Gdy zaczęła świecić niebezpieczną barwą,
wybiegliśmy szybko z pokoju.''',
"3968": "Rozkazujemy mu przenosić bagaże szybciej.",
"3969": '''Maszyna zaczyna przenosić bagaże coraz szybciej.
Liczby na wyświetlaczach próżniowych zaczynają gwałtownie rosnąć, a razem z nimi para wydobywająca się z korpusu.
Nie mija dużo czasu, nim maszyna przeniesie wszystkie bagaże.
Skoro nie zostało już nic do przenoszenia, maszyna powoli odwraca się w naszą stronę.
Jeden z Grzeszników krzyczy „Poczekaj, nie jesteśmy bagażem!", lecz to nic nie daje.''',
"3970": '''To ciemna panorama miasta,
lecz budynki są dobrze oświetlone.

Wygląda na to, że napędzają się one
gigantycznym bzyczącym obłokiem pośrodku.

Obłok ma głowę i dwie pary nóg.
Wygląda jak owca.

„Elektryczna owca" zdaje się odczuwać ból.
Czy ktoś ją pozbawia jej mocy?''',
"3971": "Przecinamy kable.",
"3972": "Wybierz, by zdobyć podarunek E.G.O Cięcia",
"3973": '''Budynki w mgnieniu oka pogrążyły się w ciemności.

Elektryczna owca ruszyła pędem w oddal, wypuszczając grzmiący krzyk.

W miasteczku bez świateł
powietrze wypełniają płacze pozbawionych światła.

Tam, gdzie kiedyś była elektryczna owca, leży malutki przedmiot.''',
"3974": "Podłączamy do elektrycznej owcy jeszcze jeden kabel.",
"3975": '''Elektryczna owca beczy i wrzeszczy.

Kiedy jego rozpaczliwy skrzek wstrząsa powietrzem,
w oczy uderzają błyski światła.

Budynki świecą jaśniej niż kiedykolwiek.

Wkrótce światło z jego obłoku przygasło.

Czyżby mu się coś śniło?

Kiedy zamilkła, owca zdawała się mieć zamknięte oczy.''',
"3976": '''"Ta stonoga potrafi wyładowywać wysokie napięcie."

Tak głosi tabliczka przymocowana do zbiornika.

Czy to akwarium, czy laboratorium?

Segmenty stonogi iskrzą za każdym razem, gdy się ruszają,
co sugeruje wadliwe połączenia.

Przy zbiorniku są dwa przyciski.

Jeden ma kształt błyskawicy, a drugi wygląda jak kropla wody.''',
"3977": "Naciskamy przycisk w kształcie błyskawicy.",
"3978": '''"Poddaj stonogę stymulacji i bólowi,
by zwiększyć intensywność wyładowań."

Tak głosi napis nad przyciskami.

Wygląda na to, że do tego służy ten.

Kiedy go nacisnąłeś, przez chwilę odezwał się mechaniczny dźwięk.

Przedmiot przypominający obudowę baterii
wypadł przez zsyp poniżej.

Stonoga się nie rusza.''',
"3979": "Naciskamy przycisk w kształcie kropli.",
"3980": "Test z Przewagą Zazdrości i Gniewu. Sukces daje podarunek E.G.O Charge.",
"3981": "Szybko wciskamy oba przyciski.",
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
print(f"parts_40.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
