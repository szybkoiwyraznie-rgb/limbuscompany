# -*- coding: utf-8 -*-
# fala4 parts_34: AbEvents seq 3303-3398 (braki: 0). walpu10: spór ubezpieczeniowy Fixerek (polisa, staza). walpu4: Zespół Bezpieczeństwa (Regenerator Mk2, Mental Corruption Neutralizing Gas, pajęczyny, Enkephalin, One Sin and Hundreds of Good Deeds, trumna/nimfy, Cud w Dystrykcie 20/gnomy, łóżko). walpu5: Magic Bullet, fotel z kołem, CQB/sztuka wojny. walpu6: Rycerz Rozpaczy, Królowa Nienawiści, Trauma Shield, magazyn LC/Sephirah. walpu8: Przeciążenie Klifot/Hod, Ashen Constellation's Blessing.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_34.txt"
OUT = ROOT / "fala4" / "parts_34.json"

RAW = {
"3303": "Stajemy po stronie pracownika ubezpieczenia.",
"3304": '''"Jeśli nie ma sposobu, by to udowodnić, pozostaje trzymać się warunków umowy..."

"W Mieście takie rzeczy zdarzają się na porządku dziennym, wie pan."

"Nazywacie nas oszustkami? Naprawdę Was to oburza."

Wtem, gdy mniejsza Fixerka zaczyna obracać swoją włócznię ku nam...

"Z całym uszanowaniem, Pani — jeśli będzie Pani trwała w takim postępowaniu, nie pozostanie nam nic innego, jak przepędzić was siłą."

Pracownik wyglądający na przełożonego wysuwa się naprzód, trzymając ostro zakończoną laskę.

"Wracajmy. ... Trzeba będzie znaleźć odpowiednie sztuczne ciało."

"Przeklęte ubezpieczyciele. Zawsze tak samo."

"Następnym razem przeczytajcie polisę dokładnie."

Dwie Fixerki biorą swoją skrzynię stazy i odchodzą.

"To była od komplikacji o włos. Słuchajcie, czy macie ubezpieczenie? Mamy polisę idealną na takie spory. Może wysłuchacie mnie? Za samą konsultację dostaniecie darmowy podarunek! No, pierwsze, co oferuje ten plan, to..."

Wydarcie się z objaśnień sprzedażowych pracownika zajęło nam więcej czasu, niż zamierzaliśmy poświęcić.

W zamian za stracone godziny ściskamy w dłoni jeden mały gadżet promocyjny.''',
"3305": "Stajemy po stronie Fixerek",
"3306": '''"Hm... Jest tu jedna klauzula szczególna..."

"Klauzula...? Gdzie?"

Przyglądamy się bliżej dokumentom ubezpieczeniowym, które trzymają Fixerki.

Drobniutkim, niemal przezroczystym drukiem przymocowana jest klauzula, że pierwsze roszczenie jest pokrywane niezależnie od przyczyny.

"... Czy ja się na to zgodziłam?"

"Mówiłem, żebyś czytała dokładnie przed podpisaniem."

"... Cóż, właściwie to dobrze się składa. Czyli jest pokryte, tak?"

"... Cholera, to polisa pierwszej generacji, prawda? Zmieniliśmy ją dzień po premierze, bo warunki były tak niekorzystne... Dobra, zaczekajcie. Rozliczymy roszczenie zgodnie z zapisem."

Pracownik ubezpieczeniowy, zniechęcony, gniecie dokumenty i bąblując wchodzi do środka.

"Dziękuję. Dobre oko."

"Niewiele teraz mamy w zamian do dania... Weźcie to."

"Jest uszkodzone, ale materiał jest drogi. Dobry Workshop zapłaci za nie przyzwoitą sumę."

Chwilę później, na pokazanie pracownika, dwie Fixerki biorą swoją skrzynię stazy i wchodzą do środka.''',
"3307": '''Wygląda na to, że oprócz podstawowych funkcji Regeneratora możemy przywrócić jeden z dezaktywowanych systemów Zespołu Bezpieczeństwa.

Który system reaktywujemy?''',
"3308": "Regenerator Mk2",
"3309": "Wybierz, by uleczyć PŻ wszystkich sojuszników.",
"3310": '''Regenerator Mk2 został reaktywowany.

Czuję, jak ciała Grzeszników szybko się odbudowują.

Zmęczenie i drobne rany również wkrótce całkowicie zniknęły.''',
"3311": "Mental Corruption Neutralizing Gas",
"3312": "Wybierz, by uleczyć Poczytalność wszystkich sojuszników.",
"3313": '''Mental Corruption Neutralizing Gas został aktywowany.

Grzesznicy wszyscy wyglądają na zauważalnie swobodniejszych, jakby im się oczyściły głowy.

Jesteśmy teraz wszyscy gotowi stoczyć następną bitwę.''',
"3314": '''Napotykaliśmy jednostkę izolacyjną, gdy przemierzaliśmy korytarz. Jej drzwi sypią iskry piorunów.

Chyba generator się zepsuł; drzwi odmawiają zamknięcia. Ale nie wygląda na to, by jakaś Anomalia w środku uciekła.

Jak byśmy nie próbowali przyjrzeć się wnętrzu, wszechogarniająca ciemność jednostki izolacyjnej utrudnia rozpoznanie, co się w niej dzieje.

Pajęczyny zwisające z sufitu i podejrzanie czarny jak smoła podłóg były jednak dość dziwne dla oka.''',
"3315": "Education & Machine Console",
"3316": "Wpatrujemy się w pajęczyny.",
"3317": "Wybierz, by zdobyć podarunek E.G.O Krwawienia",
"3318": '''Przeglądając pajęczyny, dostrzegamy... małe pająki pełzające między nimi.

I że nie są to zwykłe pajęczyny.

Ciemność pochłonęła podłogę — rozświetla się, czerwone oczy świecą i biolą.

Małe pająki spostrzegają generator i zaczynają tkać swoje sieci.

Kilka z nich przykleja się do Grzeszników, powoli pełząc po ich ciałach.''',
"3319": "Sprawdzamy generator.",
"3320": "Wybierz, by zdobyć podarunek E.G.O Charge",
"3321": '''Na szczęście nie mija wiele czasu, nim zostaje zidentyfikowana zepsuta część.

Ostrożnie wyjmujemy zepsutą część...

... i nagle generator przestaje sypać iskry, a drzwi jednostki izolacyjnej zatraskują się w mgnieniu oka.''',
"3322": "Sprawdzamy generator, nie zrywając wzroku z pajęczyn.",
"3323": "Test z Przewagą Zazdrości i Żądzy. Sukces daje podarki E.G.O Krwawienia i Charge.",
"3324": '''Każdy zakątek tego pokoju wypełnia szmaragdowe światło.

Ktoś rozlał na stole Enkephalin — na tyle, że powoli kapie na podłogę.

'Wykonawczy Zarządco, znaleźliśmy tu Enkephalin.'

'Hm. Zdobycie ich z pewnością okaże się pomocne dla naszych dążeń.'

'T.T.G.G.C.C?'

'"Cóż, weź tę szklaną gazówkę, kapisce?" ... mówi...\x27''',
"3325": "Zespół Bezpieczeństwa",
"3326": "Zbieramy wylaną Enkephalin.",
"3327": ''''Gaz o nieznanym działaniu to straszna strategia! Uważam, że zostawmy gaz i zabierzmy tylko Enkephalin.'

'Hmph, bredzisz o czymś, o czym nie masz pojęcia.'

'Nie widzisz skrzywionego piękna, które wytryska z niepokojącego pojemnika z gazem?'

'Nie, siostro. Nie widzę. To tylko ty.'

'To, um... Nie będzie wówczas Enkephalin także zanieczyszczona czy coś?'

'Enkephalin nie jest materiałem, który tak łatwo daje się splamić.'

Grzesznicy wkrótce dzielą się jakby na dwie frakcje i zaczynają się spierać.

Kilka minut później znaleźliśmy się, pędząc przez korytarz z pudełkiem Enkephalin w rękach.''',
"3328": "Bierzemy butlę z gazem.",
"3329": ''''Gaz o nieznanym działaniu to straszna strategia! Uważam, że zostawmy gaz i zabierzmy tylko Enkephalin.'

'Hmph, bredzisz o czymś, o czym nie masz pojęcia.'

'Nie widzisz skrzywionego piękna, które wytryska z niepokojącego pojemnika z gazem?'

'Zamiłowanie budzi we mnie mętna lewitacja oparów.'

'Ooo, zaiste! Lecz... jak zamierzacie dźwigać nieuchwytny gaz!?'

'Patrzcie, tu jest przycisk do ekstrakcji gazu do przenośnej butli z gazem~'

Grzesznicy wkrótce dzielą się jakby na dwie frakcje i zaczynają się spierać.

Kilka minut później znaleźliśmy się, pędząc przez korytarz z butlą z gazem w rękach.''',
"3330": "Bierzemy oba",
"3331": "Test z Przewagą Żądzy i Lenistwa — 2 podarki E.G.O Tonienia (porażka rozpoczyna Spotkanie bojowe)",
"3332": ''''Promień światła prześwituje przez szkło i uchylone drzwi.

Za szkłem dostrzegamy dziwaczną czaszkę...

Lecącą czaszkę związaną cierniami do krzyża, otoczoną okrągłym światłem.

Puste oczodoły czaszki gapią się prosto w nas.

'Ta Anomalia nosi miano "Jeden Grzech i Setki Dobrych Uczynków".

'Oczywiście, nie jest to ta sama istota, która niegdyś rezydowała w L Corp.'

'Bezdenna głębia kryje się w oczodołach jego oczu; przeszywa nas.\x27''',
"3333": "Rozdanie podarków E.G.O przywracających Poczytalność od Jeden Grzech i Setki Dobrych Uczynków",
"3334": 'Modlimy się przed "Jeden Grzech i Setki Dobrych Uczynków".',
"3335": "Test z Przewagą Lenistwa i Smutku. Sukces daje podarunek E.G.O bez atrybutu.",
"3336": 'Zagadujemy do "Jeden Grzech i Setki Dobrych Uczynków".',
"3337": '''Gdy podnosimy wzrok w oschłym korytarzu, pełno jest białych motyli.

Choć dały się uchylić skrzydłom, motyle nie potrafią odlecieć w żadne miejsce, błąkając się w korytarzu.

Gdy nasze kroki docierają do miejsca, gdzie zdają się zatrzymywać dłużej, przez przezroczyste szkło dostrzegamy wielką trumnę.

Wydaje się zbyt wielka dla jednej osoby, lecz znowu nieprawdopodobnie mała dla wielu.

'Samotna trumna leży'

'Eee, trumna...? Mam złe przeczucie. Chyba nie powinnyśmy jej dotykać, co?'

'Byłoby bezpieczniej jej nie dotykać... ale może w środku jest coś, co mogłoby nam pomóc?''',
"3338": "Odzysk PŻ, Poczytalności albo podarunek Cost",
"3339": "Mówimy, by nie ruszać trumny i iść dalej.",
"3340": '''Uroczyście złożyliśmy hołd trumnie za drzwiami, po czym odeszliśmy.

Motyle bez domu tańczą, fruwając ku nam na ośrnym, zimnym wietrze.

Nie da się wiedzieć, czy to ich bezwstydne cierpienie, czy machnięcia skrzydeł w hołdzie.

Cicho przypatrując się motylom, wspominam: że coś wróciło w całości dokąd przyszło.''',
"3341": "Mówimy, by zajrzeć do trumny.",
"3342": '''Wewnątrz trumny zimny trup motyla spoczywa milcząco, cicho, po prostu cicho.

Białe motyle, które tak desperacko miotały drobnymi skrzydłami w wierze, że na końcu musi być coś, zniknęły; gone, niezauważone przez nikogo.

Co leży za peryferiami śmierci, pyta ktoś. Prawda jest taka: nic, nic w ogóle.''',
"3343": '''Fabryka jasno oświetlona czerwonymi i zielonymi lampami.

Wśród chaotycznego zgiełku maszyn i brzęczących narzędzi...

... małe gnomy czmykają zajętym ruchem między liniami montażowymi.

'Ruchy szybciej-um!!'

'Na taśmę-um!!'

'Pakować-um!!\x27''',
"3344": "Cud w Dystrykcie 20 — Trudne Zdarzenie 1",
"3345": "Podchodzimy bliżej.",
"3346": "Test z Przewagą Lenistwa i Ochłoty — podarunek E.G.O bez atrybutu.",
"3347": '''Pełno tu wszelakich fascynujących podarunków.

Może przejrzawszy je, zdołamy znaleźć coś, co okaże się pomocne.''',
"3348": "Mijamy ją.",
"3349": '''Stare, skrzypiące łóżko spoczywa dostojnie w samym środku pokoju.

Wokół gęsto ustawione są lampiony i świeczniki.

Niektóre wypalone na sucho, ich pozostałości popielate i zimne, zostawiając tylko ciemne przypalenia jako testament starych płomieni...

Lecz inne wciąż płoną, ich ciepłe płomienie gorliwie podążają w dół knotów.

Lecz złowrogie, ciemne cienie czające się przy nogach łóżka, tuż obok zsuwającej się pościeli, wciąż nie ustępują.

Dziwne drganie wstrząsa podłogą.

I wkrótce słyszę odgłos czegoś ciągniętego po podłodze, wraz z poczuciem zimnego, chłodnego spojrzenia wpatrującego się w moją stronę...

Co mogłoby leżeć pod tym łóżkiem?''',
"3350": "Cud w Dystrykcie 20 — Trudne Zdarzenie 2",
"3351": "Podchodzimy do łóżka.",
"3352": "Test z Przewagą Lenistwa i Ochłoty — podarunek E.G.O Drgania.",
"3353": "Nie podchodzimy do łóżka.",
"3354": '''Wśród tego miejsca wypełnionego błękitną aurą, mroczny byt zbliża się do nas i wyciąga rękę.

Na dłoni bytu jest nabój. Pulsuje przeczuciem złowrogiej aury.

'To magiczny nabój, który nigdy nie chybi — bez względu na wszystko.'

'Lecz... ma jeden warunek. Ostatni nabój zawsze poleci ku temu, kogo kochasz najbardziej.'

'Jeśli wciąż chcecie wystrzelić ten nabój, albo macie kogoś, w kogo chcielibyście strzelać... mogę wam to przyznać.''',
"3355": "Wyrażamy wątpliwość.",
"3356": "Test z Przewagą Dumy i Zazdrości — podarunek E.G.O bez atrybutu.",
"3357": "Oświadczamy, że sami chcemy wystrzelić nabój.",
"3358": "Test z Przewagą Gniewu i Dumy — podarunek E.G.O Kłucia.",
"3359": '''Z bliska dobiega odgłos strzału.

Gdy poszukamy źródła dźwięku, zastajemy tylko krwawe pozostałości bitwy.

Walczący musieli już opuścić miejsce; tu jest cicho.

Kilka kół zębatych, teraz martwych, leży porozrzucanych na zakrwawionej podłodze.

Wśród nich dostrzegamy jeden nietknięty fotel.

Na fotelu obraca się wciąż jedno koło zębate.''',
"3360": "Siadamy na fotelu.",
"3361": "Test z Przewagą Dumy i Zazdrości — podarunek E.G.O Poise.",
"3362": '''Znaleźliśmy się w miejscu, które zdaje się być dość pustym budynkiem biurowym.

Wewnątrz widać Fixerów, dyskutujących o szczegółach nadchodzącego kontraktu.

'Zrozumiano. Weźmiemy na ten kontrakt tylko dwie snajperki.'

'Uważam, że na wszelki wypadek warto zabrać karabin szturmowy.'

'No to bierzemy i to.'

Gdy tylko dyskusja się skończyła, Fixerzy chwycili swoje paki i opuścili pokój.''',
"3363": "Przyglądamy się biurku.",
"3364": "Test z Przewagą Dumy i Zazdrości — podarunek E.G.O Kłucia.",
"3365": "Podążamy za nimi na zewnątrz.",
"3366": '''Słyszę odgłosy składania broni i przewracania stron książek.

To miejsce zdaje się być jakimś obiekt edukacyjnym. Dość poważnym, dodajmy.

Może Grzesznicy mogą czegoś się nauczyć od jednego z instruktorów.''',
"3367": "Uczymy się CQB.",
"3368": "Test z Przewagą Gniewu i Żądzy — podarunek E.G.O Poise.",
"3369": "Uczymy się sztuki wojny.",
"3370": "Test z Przewagą Gniewu i Zazdrości — podarunek E.G.O bez atrybutu.",
"3371": '''To Anomalia rozpaczy, która przeszła przez powtarzający się cykl wiary i zdrady, zostawiając tylko emocję wyrażaną czarnymi łzami.

Bohaterka, niegdyś ogłaszająca się rycerzem i obrończynią sprawiedliwości, jest dziś nie do znalezienia.

Tyle rzeczy, które kiedyś wydawały się niezmiennymi, się zmieniło, a jej niegdyś niezłomna duma leży wyblakła i zerodowana.

Oczodoł, nieustanne źródło łez, jest teraz skrzywiony na czarno; tylko ciemny, wypalony ślad łzy spoczywa pod nim od dawna.''',
"3372": "Rycerz Rozpaczy — Jednostka Izolacyjna",
"3373": "Wszystko, prędzej czy później, zmienia się.",
"3374": "Test z Przewagą Smutku, Dumy i Zazdrości — podarunek E.G.O Tonienia.",
"3375": "Ja też czegoś nie zdołałem ochronić.",
"3376": "Test z Przewagą Smutku, Dumy i Zazdrości — podarunek E.G.O.",
"3377": '''Drzwi jednostki izolacyjnej były szeroko otwarte.

Wewnątrz jednostki była dziewczyna, szepcząca, mamrocząca do siebie, zwinięta na ziemi w smutku.

"Na świecie jest dobro i zło."

"Gdzie jest światło, jest i ciemność. Nie może być tylko jedno albo drugie."

"Ja jestem dobra, więc one są złe."

"Jestem wybrana."

"Czy jestem niepotrzebna?"

"Nienawidzę... pokoju...?"

Niepokój. Przymus. Obsesja. Wyczerpanie.

Ciemna energia promieniuje wokół niej, jakby materializacja tych właśnie słów.''',
"3378": "Królowa Nienawiści — Jednostka Izolacyjna",
"3379": "Nie żyjemy w świecie podzielonym tylko na dobro i zło.",
"3380": "Test z Przewagą Gniewu, Dumy i Zazdrości — podarunek E.G.O Charge.",
"3381": "A co, jeśli położyłabyś kres pokojowi?",
"3382": '''"... No, tak."

Drganie nagle się zatrzymuje. Dziewczyna zdaje się dojść do wniosku.

"Jeśli nie będzie pokoju, mogę istnieć znów."

Powoli unosi się w powietrze, po czym azurowe włócznie pojawiają się znikąd i przebijają ją na wskroś.

Wkrótce z wnętrza, jakby wykluwając się z jajka, wyłania się niepokojąca, wężowa istota, która błyskawicznie wpełza na zewnątrz Jednostki Izolacyjnej.''',
"3383": '''Na biurku pracownika Central Command Team leży raport.

<Raport Posprzedażowy Usługi Badawczej DAY ■■, ■■ ■■>

Raport był częściowo ocenzurowany, ale zdawał się mówić o nowo opracowanej tarczy nabojowej.

'Trauma Shield może chronić użytkownika przed psychologicznymi szkodami z zewnętrznych źródeł przez ■■ ■■, lub ■■■.'

'Jeśli potrzebna jest tarcza nabojowa ■■, zwróć się do zarządcy albo ■■■ o pomoc.'

Obok mocno zredagowanego raportu stoi pudełko oznaczone 'Trauma Shield sample & manual'.''',
"3384": "Lobotomy Corporation Central Command",
"3385": "Bierzemy.",
"3386": "Wybierz, by zdobyć podarunek E.G.O bez atrybutu",
"3387": '''"Pamiętasz ostatnio w tym... Zespole Szkoleniowym? To wygląda trochę podobnie do ampułki... która wtedy w mnie trafiła."

"Zdaje się, że nazwa jest inna, choć cel — ochrona celu — zdaje się wspólny."

Jak mówią Grzesznicy, jeśli to naprawdę działa pozytywnie, to na pewno okaże się przydatne.

Zabraliśmy próbkę.''',
"3388": "Zostawiamy.",
"3389": '''Lepiej nie mieszać się z czymś, czego dość nie rozumiemy. Co jeśli stanie się coś nieoczekiwanego?

Postanowiliśmy zostawić to w spokoju.''',
"3390": '''Jesteśmy w pomieszczeniu magazynowym Lobotomy Corporation.

Wśród wraków zepsutej maszyny pomieszane są kawałki wyglądające jak mięso.

"Co... to jest? Dlaczego to leży w magazynie?"

"Faust wyjaśnia, że to pozostałość poprzedniej iteracji Sephirah, zutylizowana przy wymianie."

"... Czyli zwłoki?"

"Niezupłanie. Resetowane są tylko wspomnienia; przy wymianie odtwarzana jest identyczna wersja Sephirah z momentu jej początkowej produkcji."

"Zdaje się niemal tak samo, jak my jesteśmy cofani."

"E, trochę jak my, co?"

Zrobiło się odrobinę niezręcznie.

Co mogę powiedzieć jako zarządca, by poprawić humor?''',
"3391": "Lobotomy Corporation Storage",
"3392": "Będzie dobrze. Jak zawsze.",
"3393": '''"Bardzo pozytywne nastawienie~"

"Ooo~ Dante, czy to czuję coś na kształt pewności siebie?"

Wbrew moim obawom, to zdołało błyskawicznie podnieść ducha zespołu.''',
"3394": "Może się nie udać. Jak zawsze.",
"3395": '''"Toż to... pewnie trzeba to powiedzieć w takim momencie...?"

"Głupcze, czy nie pojmujesz, że to ledwie demonstracja wybornego, wykwintnego humoru Wykonawczego Zarządcy — doskonałego lekarstwa na ten skrępowany milczący ciężar?"

"Co...?"

Wbrew moim obawom, to zdołało błyskawicznie podnieść ducha zespołu.''',
"3396": '''Syrena Przeciążenia Klifot rozbrzmiewa głośno w korytarzu.
Przez okno przeciążonej jednostki izolacyjnej widzimy małego, słodkiego ptaszka.
Obok jednostki na ścianie jest przyklejona notatka — "Insight Work is effective."
Licznik Klifot spadł już do 10, lecz nie widzimy żadnych Agentów.

"Chyba, ehh, pani Hod albo ktoś ostrzegał nas o czymś takim przy jednej z naszych poprzednich wizyt...?"
"Mm. Powiedziano nam, że wzrost Wskaźnika Rozpadu może wywołać nadejście Prób."
"Co? To nie czas na gadanie, trzeba prędko wejść!"
"T-ta, pewne, że to dobry pomysł, by to <i>my</i> tam weszli?"

Czy naprawdę byłoby w porządku zostawić to tu i iść dalej?''',
"3397": '''Nakazujemy Grzesznikowi z Ashen Constellation's Blessing przeprowadzenie "Insight Work" nad Anomalią.
<size=75%><color=#a16a3b>Wybór odblokowany z podarkiem E.G.O "Ashen Constellation's Blessing"</color></size>''',
"3398": '''Mały ptak gniótł Grzesznika jak gniewna kula piór, lecz Grzesznik zdołał ukończyć Pracę dzięki Łasce.
Coś w tym najwyraźniej przypadło małemu ptakowi do gustu, bo podniósł wiszącą na jego żerdzi naszyjnik i założył go Grzesznikowi na szyję.''',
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
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_34.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
