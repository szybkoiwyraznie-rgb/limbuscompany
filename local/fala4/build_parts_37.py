# -*- coding: utf-8 -*-
# fala4 parts_37: AbEvents seq 3594-3690 (braki: 3665). ActionEvents (generyczna): N Corp. (Naczynie Gorliwości, Naczynie Łez, kolce/Pokuta, Test Wartości 2, Znaki: Innocence/Tears/Atonement), eksponaty ludzkich części (czaszka/ręka/język), dron K Corp. + ampułki (single/group), jaja Anomalii, Picking a Row and Column, gwiazda/spadająca gwiazda, wiersz Kwitnącego Drzewa (fuzja słów 1:1 + hanzi), byk/gonitwa, pęknięte okno, automat napojów.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_37.txt"
OUT = ROOT / "fala4" / "parts_37.json"

RAW = {
"3594": '''Zmuszanie Grzeszników do przejścia przez rozżarzoną drogę zdaje się zbyt ryzykowne.

Nawet gdyby ktoś przeszedł, nie wiadomo, czy istnieje coś ułatwiającego przejście reszcie.
Uważasz, że można by iść inną drogą, byle nie zostać zauważonym.

Na szczęście zdołaliśmy przejść, niezauważeni.''',
"3595": '''Widzisz podest zdobiony grawerunkiem gwoździa i młota.

"Chyba ma to coś wspólnego z N Corp."

Grzesznik bełkota, a ty się zgadzasz.
Czy spróbujemy zdobyć więcej informacji o N Corp? A może…''',
"3596": "Naczynie Gorliwości",
"3597": "Przyjrzyjmy się księdze na podestach.",
"3598": '''Na podestach była księga, którą Inkwizytorzy N Corp. często nosili przy sobie.
Nie było jeszcze okazji, by przeczytać ją samodzielnie, więc przejrzeliśmy kilka stron…

"Ugh…"

Niezrozumiała treść sprawiała tylko ból głowy.
Zabieramy ją na razie i odraczamy czytanie na później.''',
"3599": "Omijamy hałas i wychodzimy z pokoju.",
"3600": '''Informacji mamy już dość.
Lepiej nie zwiedzać podejrzanych miejsc bez potrzeby.''',
"3601": '''Nad mocno zamkniętą bramą widnieje taki napis:

Dowiecz przerażenia i strachów
Napełnij to naczynie łzami

Rozejrzawszy się, znajdujesz podobno naczynie obok brzydko wyglądającego krzesła.
Co robimy?''',
"3602": "Odprawiamy obrzęd.",
"3603": "Test Smutku. Wybrana Persona traci Poczytalność. Sukces daje podarunek E.G.O",
"3604": '''Zbyt ryzykowne jest podejmowanie próby obrzędu, gdy nie ma nawet pojęcia, jak przebiega.
Opuszczamy pokój.''',
"3605": '''W rogu głównego rejonu odkryliśmy rząd szklanych pojemników.
Wewnątrz nich unosiły się wysuszone organy i kawałki życia, wciąż ożywienie się poruszające.

"Żałosna ekspozycja…"

Pojemniki łatwo można otworzyć. Jeśli chcesz, zdołasz zabrać jeden z kawałków.
Co tym razem zrobimy?''',
"3606": "Ekspozycja Ludzkich Części",
"3607": "Zabieramy świecącą czaszkę.",
"3608": "Zdobądź podarunek E.G.O dający odzysk przy niskim zdrowiu.",
"3609": '''Zabrano świecącą czaszkę.
Miękko promienieje, a czujesz z niej jakieś dziwne ciepło.

Inne pojemniki się nie otwierają. Wygląda na to, że można zabrać tylko jeden.
Opuściliśmy pojemniki z wybranym przedmiotem.''',
"3610": "Zabieramy krwawiącą rękę.",
"3611": "Zdobądź podarunek E.G.O dający wzmocnienia przy niskim zdrowiu.",
"3612": '''Krwawiący palce przyciągnęły twoją uwagę.
Gdy otwierasz pojemnik, by je chwycić, z przekroju wciąż kapie krew.
Podnosisz ją za wiecznie drgający palec.

Inne pojemniki się nie otwierają. Wygląda na to, że można zabrać tylko jeden.
Opuściliśmy pojemniki z wybranym przedmiotem.''',
"3613": "Zabieramy wijący się język.",
"3614": "Zdobądź podarunek E.G.O dający korzyści po wygraniu Pojedynku.",
"3615": '''Wijący się język nieustannie kusi wzrok.
Gdy otwierasz pojemnik i chwytasz go, chlupocze w twojej dłoni.

Czujesz, jakby język cię wyśmiewał, więc próbujesz wybrać inny, lecz…

Inne pojemniki się nie otwierają. Wygląda na to, że można zabrać tylko jeden.
Trzeba opuścić pojemniki z wybranym przedmiotem.''',
"3616": "Nie zabieramy niczego.",
"3617": '''Zdecydowaliśmy, że nic nie zabierzemy.

Lepiej nie dotykać obrzydliwych organów bez potrzeby.
Opuściliśmy pojemniki.''',
"3618": '''Nad wielką bramą widniał napis:

Tylko ci, którzy się skrzą, mogą znaleźć ruch
Kłuj się cierniami, doznaj skruchy przez biczowanie

Wygląda na to, że chce od nas wpatyczania się w kolce.
Co robimy.''',
"3619": "Test Gniewu. Wybrana Persona traci PŻ. Sukces daje podarunek E.G.O",
"3620": "Opuszczamy pokój",
"3621": '''Po prostu zbyt wiele ryzyka.
Nie chce się wydawać rozkazu rzucania kogokolwiek na kolce bez powodu.

Opuszczamy pokój.''',
"3622": '''Ohydnie zmutowani Inkwizytorzy N Corp. strzegli bramy.
Mieliśmy atakować, lecz nie sprawiali wrażenia wrogich w żadnej mierze.

"Tylko. Wyjątkowi… ludzie. Są dopuszczeni. Do, tego, miejsca."

"By… przejść. Ty, musisz. Dowiedść. Wartości."

Nie wiadomo dokładnie, co oznaczają słowa "dowiedzeniu wartości".
Co byłoby najlepiej zrobić?''',
"3623": "Pokazujemy dowód zaliczenia obrzędów.",
"3624": "Wybór dostępny tylko przy posiadaniu podarku E.G.O [Pieczęć N Corp.] albo wszystkich trzech Znaków Innocence, Tears i Atonement.",
"3625": '''Przypomnieliśmy sobie, co dotąd zbieraliśmy.
Jeśli to, przez co przeszła nasza grupa, były "testami", to to, co otrzymaliśmy, musi być dowodem naszej "wartości".

"… Możecie, przejść."

Inkwizytorzy otworzyli bramę, zawodząc dziwacznymi głosami.

"Weź, to. Ze… sobą."

Przyjęwszy wręczany przedmiot, przeszliśmy przez drzwi.''',
"3626": "Rozstrzygamy słowami.",
"3627": "Test Żądzy. Sukces pozwala przejść. Porażka rozpoczyna trudne Spotkanie bojowe",
"3628": "Rozstrzygamy siłą.",
"3629": "Zdobądź 'Znak'. Rozpoczyna trudne Spotkanie bojowe.",
"3630": '''Wygląda na to, że przemoc będzie naszym najbardziej oczywistym rozwiązaniem.

"… He-etyk."

Głos sączący się z drżącego żuchwa musi być czystą wrogością.

"Zezwól, bym pomógł... Zarządco."

Sinclair zaciągnął chwyt na broni, determinacja cicho płonąca w jego oczach.''',
"3631": "Spróbujemy z dronem jeszcze raz?",
"3632": "Znowu odchodzimy.",
"3633": '''Nie ma potrzeby ryzykować kolejnej kontuzji.
Opuszczamy pokój z małym pomrukiem.''',
"3634": '''Zepsuty dron K Corp. toczy się po podłodze.
Dopóki nie ujrzę kolejnej gwiazdy, nie mogę wskrzesić Grzeszników, więc...
Gdyby to dobrze przeszukać, zdołalibyśmy znaleźć użyteczną ampułkę.''',
"3635": "Przeszukujemy dron.",
"3636": "Nic się nie dzieje.",
"3637": '''"Czego tu szukasz? Widać gołym okiem, że nic tu nie ma."
... Dokładniejsze obejrzenie może coś znaleźć, lecz ostre kawałki i szczątki wyglądają na zdolne wywołać kontuzję, której można było uniknąć.
Cicho opuściliśmy pokój.''',
"3638": '''"Ostrzeżenia są wypisane na ampułkach!"
Przeglądając szklane butelki, dostrzegłem przymocowane do nich drobniutkie notatki.
Jednak tekst był zbyt gęsty, by odczytać go poprawnie.
"Brakujące części... niewystarczająco... stop? Nie pojmuję, co tu jest napisane."
"Managerze Esquire! Wygląda na to, że to urządzenie ma dwa tryby: pojedynczy i grupowy!"
Z pewnością wygląda na to, że wybór należy do mnie.
Co robimy?''',
"3639": "Używamy ampułki na wszystkich.",
"3640": '''Wszyscy sojusznicy, którzy stracili PŻ, całkowicie się leczą.
Sojusznicy z pełnym PŻ tracą PŻ i Poczytalność.''',
"3641": '''Szkodzić nie będzie, jeśli wszyscy Grzesznicy odniosą korzyść.
Nacisnąłem przycisk "grupowy".
"Ngh!"
"Dziwnie... nagle czuję się źle."
Kilku Grzeszników jęczało z bólu.
Gdy pomyślałem, co mieli wspólnego... zdałem sobie sprawę, że wszyscy byli bez kontuzji.
"To pewnie nie jest coś, co wolno podawać zdrowym osobom."
... Następnym razem bądźmy ostrożni.''',
"3642": "Używamy ampułki na Grzeszniku w najgorszym stanie.",
"3643": "Sojusznik z najmniejszym PŻ leczy się do pełnego PŻ.",
"3644": '''{affectedTarget} wyglądał na Grzesznika w najbardziej żałosnym stanie, więc postawiliśmy go przy wstrzykiwaczu i nacisnęliśmy przycisk "pojedynczy".
... Grzesznik wydaje się czuć się znacznie lepiej!''',
"3645": '''Jest zapełniony ampułkami K Corp.
"Eee~ Nieźle! Hej Dante, nie można by zabrać chociaż jednej z nich?"
"Negatywnie. Wstrzykiwacz ampułek jest tylko w tym pokoju, więc użycie ich poza tym miejscem nie będzie możliwe."
... Co robimy?''',
"3646": "Ampułka do Użycia",
"3647": "Używamy ampułki.",
"3648": "Nie używamy ampułki.",
"3649": '''Nie jestem pewien, czy dobrze jest testować na Grzesznikach te rzeczy, których sam nie znam zbyt dobrze.
Po prostu postanowiliśmy opuścić pokój.''',
"3650": '''"To są... jaja?"
"Proszę być ostrożnym. To może być Anomalia."
Zastanowiwszy się, chyba słyszałem, że podziemne laboratorium K Corp. zarządzało też jajami z filii L Corp.
"He, stawcie... Czy to coś drga?"
Zgodnie z tym, co powiedział Grzesznik, jajko zaczyna się ruszać.
Co robimy?''',
"3651": "Dotykamy jaj.",
"3652": "Nie dotykamy jaj",
"3653": '''"A co innego? Bierzemy nogi za pas!"
Nikt by nie powiedział lepiej. Prędko uciekliśmy z pokoju.''',
"3654": '''W ukrytej skrytce ukazało się wiele przedmiotów.
Jeśli je zabierzemy, mogą pomóc w nadchodzących potyczkach.
Co powinniśmy zabrać?''',
"3655": "Picking a Row and Column",
"3656": "Wybieramy szufladę w drugim rzędzie, piątej kolumnie.",
"3657": '''Wyjęto przedmiot ze szuflady w drugim rzędzie, piątej kolumnie.
To tajemnicza zielona masa.
Gdy się jej przyjrzeć, zdaje się przypominać maskę.
Wkrótce przestrzeń zaczęła się rozmazywać, a szafa zniknęła.''',
"3658": "Wybieramy szufladę w piątym rzędzie, ósmej kolumnie.",
"3659": '''Wyjęto przedmiot ze szuflady w piątym rzędzie, ósmej kolumnie.
To tajemnicza niebieska masa.
Gdy się jej przyjrzeć, zdaje się przypominać nóż.
Wkrótce przestrzeń zaczęła się rozmazywać, a szafa zniknęła.''',
"3660": "Wybieramy szufladę w szóstym rzędzie, pierwszej kolumnie.",
"3661": '''Wyjęto przedmiot ze szuflady w szóstym rzędzie, pierwszej kolumnie.
To tajemnicza żółta masa.
Gdy się jej przyjrzeć, zdaje się przypominać kwiat.
Wkrótce przestrzeń zaczęła się rozmazywać, a szafa zniknęła.''',
"3662": '''Przestrzeń poskręcała się, a z niej ukazała się szafa.
Widzisz w jej szufladach jakieś przedmioty.''',
"3663": "Przyglądamy się bliżej.",
"3664": '''"Czy to tam... gwiazdy?"
Patrząc w górę, dostrzegliśmy przez pęknięcie scenę wyglądającą jak nocne niebo.
"O, spadająca gwiazda!!"
Słyszałem, że spełnianie życzenia, gdy spada gwiazda, może je spełnić.
Może i my spróbujemy?''',
"3666": "Spełniamy życzenie.",
"3667": "50% szans na podarunek E.G.O",
"3668": '''"Romantycznie."
Wszyscy cicho spełnili życzenie z zamkniętymi oczami.
Czyżby to wywołało odpowiedź?
Gdy oczy się otworzyły, na ziemi leżał błyszczący odłamek.
"Hm, ciekawe, kto o to poprosił?"
Grzesznicy komentowali, ale to chyba nie było związane z życzeniami.
Zabraliśmy odłamek i opuściliśmy to miejsce.''',
"3669": '''"Romantycznie."
Wszyscy cicho spełnili życzenie z zamkniętymi oczami.
... Jednak nic się nie stało.
"Kto to był! Ktoś na pewno otworzył oczy w trakcie!"
Agując jednego wściekłego Grzesznika, opuściliśmy pokój.''',
"3670": '''Gdyby ta przesądna bajka była naprawdę prawdziwa, dawno odzyskałbym swoją prawdziwą głowę.
Opuściliśmy pokój, wierząc, że ten wybór jest lepszy niż trwonienie czasu.''',
"3671": '''<i>DrzewoKwitnącestoi naśrodkuRówniny.
ŻadneInneDrzewoKwitnącieniejestwPobliżu(近處).
DrzewoKwitnącestało
ZKwiatamirozwitłymi wGorliwości(熱心)
PodobniejakmyśliODrzewachKwitnących wSwoichMyślach wGorliwości.</i>

Co robimy?''',
"3672": "PodchodzenieDoKwiatu",
"3673": "Podchodzimy do kwiatu.",
"3674": '''<i>DrzewoKwitnąceniemożedojechaćdoDrzewaKwitnącegowSwoichMyślach.</i>

Silna fala odrzuciła wszystkich, nie pozwalając nam się zbliżyć.''',
"3675": '''<i>DrzewoKwitnąceniemożedojechaćdoDrzewaKwitnącegowSwoichMyślach.
Rozszalałemsię.
Jakbyrobiłotodla(爲)jednegoDrzewaKwitnącego,odwzorowałemtakąDziwacznaNaśladowczość.</i>

W chwili, gdy mieliśmy odchodzić, drzewo rozsypało się i zniknęło.
Zabrano gałąź pozostawioną na jego miejscu.''',
"3676": '''Pędzimy dalej w ślepą uliczkę.
"W- W ten sposób w końcu dostaniemy wypłatą!"
"Ten byk będzie tylko przyspieszał, im dłużej pogoni…"
Nie sposób ukryć niepokoju.
Co robimy?''',
"3677": '''Nie ma innego wyjścia.
Raczej przestaniemy biec i zaoszczędzimy choć trochę energii na nieuchronną walkę...
"Kgh!"
Anomalia taranowała Grzeszników.
"Ty uparty byku..."
Nie mamy wyboru. Trzeba go znowu zamienić w jajo.''',
"3678": '''I tak pędzimy dalej.
"Lepiej, by nie było innych okoliczności."
Jeden Grzesznik nagle wypowiedział trudne do zrozumienia zdanie.
"E?!"
Wtem ściana przed nami zmieniła się w szeroką przestrzeń.
Co teraz robimy?''',
"3679": '''Dalej pędziliśmy przez przejście.
Choć zupełnie nie wiedzieliśmy, dokąd może prowadzić...
"Co?"
Jak długo biegliśmy?
Skończyliśmy na arenie idealnej do walki z Anomalią.
"Ty uparty byku..."
Nie mamy wyboru. Trzeba go znowu zamienić w jajo.''',
"3680": '''Tu się kończy ucieczka.
Ta straszna rzecz na nas rzuci się, i wiemy, że tak zrobi, co czyni to podwójnie strasznym.
Lecz mimo to, jakimś cudem miałem uczucie, że będzie dobrze.
"Ah..."
Anomalia przepłynęła przez nas i zniknęła w nieznanym.
Po jej śladzie znaleźliśmy niebieski płyn.''',
"3681": '''Przestrzeń się skręca.
Jednocześnie zza pleców dobiega znajomy krzyk.
Jakimś cudem przypomina krzyk Anomalii, którą wcześniej zamieniliśmy w jajo.
"Biec!!"
Trzynastu Grzeszników na ślepo rzuciło się w dół ścieżki.
"Do tamtego!"
"T-To wygląda na ślepą uliczkę..."
Grzesznicy zdają się bać... Mimo wszystko wejdziemy tam?''',
"3682": "Biegniemy",
"3683": "Biegniemy.",
"3684": "Nie biegniemy",
"3685": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O",
"3686": '''Wpadek w ślepą uliczkę może skończyć się tylko jednym.
"Kgh!"
Anomalia taranowała Grzeszników.
"Ty uparty byku..."
Nie mamy wyboru. Trzeba go znowu zamienić w jajo.''',
"3687": '''W oknie migają tajemnicze postacie.
Czy zrobimy coś?''',
"3688": "Próbujemy rozmawiać.",
"3689": '''Chciałbym, by ciszę skarczono.
Zdjęłobytochociażhałas,gdybyśrozerwałaciałoniebieskie.
Nagle okno pękło, a jego odłamki posypały się na Grzeszników.
Wszyscy Grzesznicy zostali ranni.
"... Fizycznie bolało."
Opuściliśmy pokój, część odłamków wciąż wpięta w nasze ciała.''',
"3690": '''W akurat naprzód jest czyste pustkowie, gdzie Grzesznicy mogliby odpocząć.

Tam, przy automacie, widzisz szereg rozmaitych przycisków.
Widzisz też napoje, lecz wszystkie to tylko obrazki, których nie da się rozpoznać.
Co robimy?''',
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
print(f"parts_37.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
