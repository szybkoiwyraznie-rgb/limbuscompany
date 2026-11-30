# -*- coding: utf-8 -*-
# fala4 parts_42: AbEvents seq 4078-4173 (braki: brak). ActionEvents_Mirror(+Mirror3): przełącznik antyświatła, wróżka gałązka, uliczka motyl-rekrutacja, strzelec ze strzelbą/medalion, wąż zadań, szpitalny wózek, sala operacyjna wiele głów, młot kolba, urna złota dłoń, droga jednokierunkowa, cegły+figurki gliniane, pies ze słupami, fabryka śruba, oberża kociołek ogień, bezgłowa ryba, kaczka-królik.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_42.txt"
OUT = ROOT / "fala4" / "parts_42.json"

RAW = {
"4078": "Zdobądź podarunek E.G.O Charge zależnie od następnego wyboru",
"4079": '''Po naciśnięciu włącznika światło w pokoju zgasło.

W zupełnej ciemności zjawiła się sycząca postać.

Widoczna jest tylko w nieobecności światła, gdyż porusza się przeciwnie do niego.

To jednak nie znaczy, że ona widzi światło.

Była rzutowana na umysł.

Uświadamiam sobie, że nie sposób jej ująć w spektrum światła — i że nie wolno próbować.

Mieszka w innym wymiarze, dlatego da się ją poczuć i zobaczyć tylko przez niego.''',
"4080": "Wychodzimy bez naciskania włącznika.",
"4081": '''Postanowiliśmy wyjść z pokoju, ignorując obecność.

„No proszę, mówiłem, że tu nic nie ma!”

Ktoś przemówił do mnie, a ja nie znalazłem kontrargumentów, więc postanowiłem milczeć.''',
"4082": "Podejdziemy bliżej.",
"4083": "Wygraj walkę, by zdobyć 2 podarki E.G.O Tonienia",
"4084": '''Uśmiech wróżki rozciąga się w dziwaczną, przeciągłą gębę.

Nikt nie musiał zwracać uwagi na dziwność, by wszyscy pomyśleli to samo.

Choć wiedzieliśmy, że nie należy ufać wyglądowi, i tak daliśmy się nabrać.

Za to przyjdzie nam zapłacić cenę.''',
"4085": "Odpuszczamy i wychodzimy.",
"4086": '''Dostrzegawszy wahanie, ta rzecz, którą chcieliśmy widzieć wróżką, natychmiast rzuca się na nas.

Ledwie uniknęliśmy śmiertelnych obrażeń, a i tak poczuliśmy się zdradzeni.''',
"4087": '''Pośrodku cichego i spokojnego lasu leży delikatna gałązka.

Na niej siedzi mała wróżka, która zielono świeci.

Nie mówiąc ani słowa, wróżka macha do nas, zapraszając, by podejść i odetchnąć.

Wyglądała, jakby się uśmiechała, a może tańczyła.''',
"4088": "Chwilę odpoczywamy.",
"4089": '''Wróżka macha, by przyciągnąć nas bliżej.

Wyglądała, jakby prowadziła nas w wygodniejsze miejsce. A może to tylko chcieliśmy wierzyć.

Stopy bolały nas po długiej wędrówce.''',
"4090": "Idziemy dalej bez odpoczynku.",
"4091": '''Nie wypadnie tu nieroztropnie stanąć.

Gałęzie sypały się na nas, próbując nas zatrzymać, lecz ledwo je ominęliśmy.

Poznaliśmy prawdziwe znaczenie gestu wróżki.

„Darmowych podarków nie ma,” mruknął ktoś.''',
"4092": "Odpoczywamy na miejscu.",
"4093": '''Ignorujesz kuszącą wróżkę i robisz krótką przerwę na miejscu.

Gdy zbieracie się, by ruszać w dalszą drogę, zauważasz, że kilka gałęzi wyrosło wokół, zamykając was w kółku.

Na szczęście udaje się wydarwszy kawałek pułapki przebić przez mur gałęzi, lecz...

... teraz jesteście bardziej zmęczeni niż przedtem. Cała ta przerwa.''',
"4094": '''Alejka utworzona z samej czerni i bieli.

Jedyna latarnia oświetlająca drogę sprawia, że widok robi się jeszcze bardziej mglisty.

W świetle stoi ktoś.

Pipipipip-

Urządzenie w dłoni Zniekształcenia wydaje alarm.

„Wyniki rozmowy o pracę w wielkiej firmie, którą odbyłem w zeszłym miesiącu, wyszły dzisiaj.”

„Każdy na tej ulicy przygotowuje się do egzaminów i rozmów.”

„Czekają na ogłoszenie wyników, stawiając wszystko na jedną kartę, a gdy usłyszą, że nie zdali, oddalają się i znikają.”

„Dlatego zmieniłem głowę; chcę odlecieć, nawet jeśli się nie dostanę.”

„Sprawdzisz wyniki za mnie?”

Urządzenie wyświetliło komunikat, że nie zdało.

„Co tam jest? Zdałem?”''',
"4095": '''„No to nie zdałem”.

Garnitur, który trzymał w jednej dłoni, spada na ziemię.

W tym samym czasie plastikowa torba w drugiej dłoni zaczyna szeleścić.

„Właściwie to dobrze, bo i tak przeczuwałem, że nie zdolnę.”

„Dokąd pójdziemy, gdy umrzemy, ciekawe?”

„Czy na naszym ostatnim przystanku zakwitnie choć jeden kwiat?”

Chwilę potem motyl z głowy wyfrunął w niebo, a puste ciało runęło na ziemię.

I z zakrwawionej torby stoczyła się głowa, która musiała należeć do runiętego ciała.

Ale ciężka jest ta skorupa, którą poczwarka zostawiła po sobie.''',
"4096": "Mówimy, że zdał.",
"4097": '''„Dziękuję, muszę już iść, szkolenie wstępne pewnie zaraz się zacznie.”

Przemówiło, zakładając garnitur, który trzymał w jednej dłoni.

„Tego już mi nie trzeba.”

I motyl odchodzi, by przenosić pyłek.

Możemy tylko życzyć, by choć promyk słońca świecił nad jego celem.''',
"4098": "Próbujemy pocieszyć.",
"4099": '''„To pole bitwy.”

„A moja strzelba musi kogoś rozsadzić.”

Zniekształcenie mówiło wyraźnie, głośno nabijając strzelbę.

„W tej krwawej wojnie pewnego dnia diabeł podszedł do mnie z propozycją układu.”

„Obiecał mi strzelbę, która potrafi rozsadzić cokolwiek, ale haczyk był taki, że jej ostatni pocisk trafi w końcu w głowę mojego ukochanego.”

„Śmiejąc się, przyjąłem strzelbę i amunicję.”

„Ukochany, mówisz….”

„Czy miałem kiedyś takich ludzi? Już nie jestem pewien.”

„A przecież chyba zaciągnąłem się do tej wojny dla kogoś, kogo kochałem, tyle pamiętam.”

Dostrzegłem stary medalion wiszący na szyi strzelca.

„Dzięki temu mogę mierzyć lufą w kogokolwiek chcę. Nie ważne, skąd strzelam, ta strzelba rozbija każdego w fajerwerki, jakby strzeliła z ostrych strzału, jak cudownie, co nie?”

„Założę się, że tamten też miał swoich bliskich.”

„Tak, mówię o tym, którego głowę właśnie rozsadziłem.”

„Oni mogą pamiętać to, czego ja nie pamiętam. I to jest dopiero ekscytujące.”

„Zabijanie ludzi, którzy pamiętają swoich bliskich, to znaczy.”

Strzelec nie przestaje strzelać, mówiąc.

Strzelba wystrzeliwuje śrut równie lekko i łatwo, jak strzelec się śmieje.

„A tak przy okazji, po czyjej stronie jesteś?”''',
"4100": "Kazemy strzelcowi spojrzeć na medalion na jego szyi.",
"4101": '''Strzelec ryknął, otwierając medalion.

„Ty... Ty sprawiłeś, że przypomniałem sobie ukochanego. Wiesz, co to dla mnie znaczy?”

Pchnięty wściekłością strzelec wycelował we mnie i pociągnął za spust.

Jednak pociski rozpłynęły się w powietrzu, a strzelec osiadł na podłodze i zaczął płakać.

„Ja... nie chciałem już pamiętać ludzi, których kochałem...”

Gdzieś dało się słyszeć zadowolony śmiech.''',
"4102": "Mówimy strzelcowi, że jesteśmy po jego stronie.",
"4103": "Test z Przewagą Smutku i Dumy. Sukces daje podarunek E.G.O Kłucia.",
"4104": "Mówimy strzelcowi, że nie jesteśmy po jego stronie.",
"4105": "Wygraj walkę, by zdobyć podarunek E.G.O Poise i podarunek E.G.O Kłucia",
"4106": '''„No proszę, jeszcze jeden z tych celów, co tu leżą, ty byłeś.”

„Cóż, chyba będę musiał rozsadzić ci mózg jak resztę z nich.”

Wybuchając śmiechem, strzelec bierze strzelbę na cel.''',
"4107": '''Widzę pokój wypełniony papierami.

Kiedyś pewnie był przestronny, ale teraz jest ciasny od stert kartek obskropanych bazgrołami, zajmujących większość.

Coś płynie w moją stronę przez to morze papierów i dokumentów.

Wąż utkany z papierów podpełznął, by ze mną zagadać.

„To jest piekło.”

„Piekło zadań domowych i sprawozdań, których wszyscy ludzie świata zaniedbali się nie zrobić.”

„Ludzie mogą myśleć, że niezrobione zadanie to drobnostka... O mało co nie wiedzą.”

„Zadania chciały być skończone i oddane na czas!”

„Tu trafiają zaległe i zapomniane zadania.”

„Po czym spadają do piekła, gdzie cierpią przez wieczność, na zawsze pozostawione na później.”

„Jak okrutni są studenci! Mogliście widzieć w nas drobne zadania do odłożenia, ale nic bardziej nie pragnęłyśmy, niż zostać oddane!”

„Zapytam więc... Zalegałeś kiedyś z zadaniem? Nie ważne, czy to było z przymusu — powiedz, czy porzuciłeś jakieś biedne zadanie!”''',
"4108": "Mówimy, że nie odłożyliśmy żadnego.",
"4109": '''„Dobrze, dobrze. Trzymaj tak dalej!”

„I dopilnuj, by żadne zadanie nie zostało porzucone.”

Czuję silne zaufanie.

Jeśli kiedyś dostanę jakieś zadanie, najlepiej oddać je przed terminem.''',
"4110": "Przyznajemy, że tak.",
"4111": '''„Nic dziwnego, skoro tylko tu się pojawiłeś...”

„Ta góra papierów szaleńczo szeleści na twój temat. Słyszysz je?”

„To twoje imię tu wypisane, nieprawdaż?”

Słyszysz, jak spłowiałe kartki wojują, niepewne, czy cieszyć się, czy gniewać na twój widok.

Nie pozostaje nic innego, jak stawić czoła błędom przeszłości.''',
"4112": '''To szpital.

Ciemno i ponuro, jak na korytarzu szpitalnym zawsze.

Od końca korytarza, gdzie migoczą lampy, zbliża się coś wielkiego.

Sunie w stałym tempie, skrzypiąc zardzewiałymi kołami.

Ktoś jest ciasno przywiązany do zakurzonego szpitalnego łóżka; czy był kiedyś pacjentem?

Gdy doszło do myśli, że próba wymierzenia czasu spędzonego na leżeniu stała się bez znaczenia,

Wreszcie zaczęło się ruszać, jedno z łóżkiem.

Zdobycie swobody biegania po tak długim czasie,

Wściekle pędzi na nas, ciągnąc swe koła.''',
"4113": "Wyciągamy kroplówkę wpiętą w jego ciało.",
"4114": "Test z Przewagą Gniewu i Żądzy. Sukces daje podarunek E.G.O bez atrybutu.",
"4115": "Uciekamy.",
"4116": '''Kiedy dźwięk kół ucichł, stanęliśmy i odwróciliśmy się.

Stał nieruchomo na korytarzu, jakby porzucił pościg.

Pewnego dnia, gdy łóżko się rozpadnie, a koła przestaną się kręcić, będzie mógł w końcu opuścić szpital.

Wystarczyło kilka kroków, by opuścić to miejsce.''',
"4117": '''To miejsce przypomina salę operacyjną opuszczonego szpitala.

Kilka hukań i brzęków później, oślepiające białe światło bicze w oko.

Zaraz potem światło zasłania istota o wielu głowach.

Te głowy, wszystkie w maseczkach i czepkach chirurgicznych, jednocześnie patrzą na mnie.

„Ach, pacjent przyszedł.”

„Tak, pacjent przyszedł.”

„Pacjent wymaga leczenia.”

„Gdzie?”

„Brzuch?”

„Nogi?”

„Nie, głowa. Płat czołowy.”

Każda głowa dokłada swoją uwagę, przygotowując się do operacji.''',
"4118": "Zgadzamy się na zabieg.",
"4119": "Test z Przewagą Lenistwa i Smutku — podarunek E.G.O bez atrybutu.",
"4120": "Rozbijamy lampę i uciekamy.",
"4121": '''Z dźwiękiem trzaskania, w pokoju zrobiło się ciemno.

Spędziwszy całe życie pod intensywnym białym światłem, stało się bezradne wobec jednego zgaszenia.''',
"4122": '''Długoszyje stworzenie ma młot na głowie.

Trochę przypomina zabawkę, ale to bez wątpienia Zniekształcenie.

To, jak stał, wyglądało tak, że mógł w każdej chwili runąć z chwiejnego pionu,

I jak przeczuwano, jego głowa walnęła w podłogę, nie znosząc ciężaru stali.

Kolbę na jego plecach może trzeba będzie napełnić, by ten młot znowu uniósł się w górę.''',
"4123": "Napełniamy ją krwią Grzesznika.",
"4124": "Test z Przewagą Żądzy i Smutku — podarunek E.G.O bez atrybutu.",
"4125": "Kazemy Grzesznikom siłą przytrzymać głowę i kolbę, by ją podnieść.",
"4126": '''Po podniesieniu głowa trzęsła się chwilę, po czym runęła znów.

*bęc*

Jego szyja nie miała nic z siły, opadając w dół bez celu.

Pozostawiając dźwięczne walenie w podłogę i połamany kark, ruszyliśmy dalej.''',
"4127": '''Czy te pięć odnóży, wystających z urny, to dłoń?

A może to naga osoba, która włożyła głowę do złotej urny?

Co ta osoba ujrzała w urnie, że wsadziła tam całą twarz? 

Jakby tego było mało, całe ciało zamieniło się w dłoń, która próbuje chwycić wszystko, co się da.

Jeśli w końcu chwyci wszystko na świecie, czy jej uchwyt w końcu osłabnie?''',
"4128": "Wyciągamy głowę z urny.",
"4129": "Przytulamy i potrząsamy wielkim ciałem.",
"4130": "Test z Przewagą Ochłoty i Dumy. Sukces daje podarunek E.G.O bez atrybutu.",
"4131": '''Przed tobą długa, szeroka droga.

Przy wjeździe stoi ktoś z tabliczką.

„To droga jednokierunkowa. Bez zawracania.”

„Jeśli nią pojedziesz, powrót zajmie mnóstwo czasu.”

Jak głosi ta osoba, droga wydaje się rozciągać niemal bez końca w oddali.''',
"4132": "Nie wybieramy dużej drogi i zawracamy tą samą.",
"4133": '''„Teraz droga może wyglądać na pustą, ale wjedź trochę i zobaczysz. Że jest upchana samochodami po sam szczyt, a ty będziesz pełzać w żółwim tempie.”

„Zawrócenie też nie wchodzi w grę. Wtedy, gdy zdecydujesz się wrócić, już będzie za tobą jechał samochód.”

„Wybrałeś dobrze.”

Uśmiechnął się lekko.

Tabliczka nadal była wysoko uniesiona, dla tych, którzy mogą wjechać na tę autostradę kiedy indziej.''',
"4134": "Zamiast dużej drogi idziemy boczną ścieżką.",
"4135": '''„Zły wybór.”

„Wszyscy przestrzegają tych samych zasad, by przemierzać tę drogę. Tak czy siak, ta autostrada jest dla wszystkich.”

„Zapewniam, bóg ruchu drogowego nie wybaczy tanich skrótów.”

Idąc boczną ścieżką, musiałem wytrzymać przebijający wzrok na moich plecach przez dobrą chwilę.''',
"4136": '''Cegły obracają się, zazębiając i huka o siebie głośno.

Stwór zmienia kształt z każdą ofiarą od otaczających go glinianych figurek.

Czasem jego cegły się obracają, a czasem kawałki czerwonego ciała kurczą się i rozciągają.

Z jego nieustannie wykręcającej się formy spada coś na ziemię.

Jedna z jego cegieł wypadła z miejsca, wypchnięta wśród ciągłej przemiany.

Nawet gliniane figurki, zdezorientowane, przerywają składanie ofiar. Przyglądają się cegle.''',
"4137": "Podnosimy cegłę.",
"4138": "Test z Przewagą Gniewu i Żądzy. Sukces daje podarunek E.G.O Rupture.",
"4139": "Nie podnosimy cegły.",
"4140": '''Nie ma powodu zadawać się z tym potwornym tworem z bliska.
Zostawiamy cegłę na ziemi i oddalamy się szukać innej drogi.''',
"4141": '''Z miejsca, gdzie bije piorun, dobiega grzmiące wycie.

Tam leży pies o licznych głowach; z jego pleców sterczą liczne słupy energetyczne.

Widzę fioletowe przeskokowe błyski na każdym z nich, choć każdy jest innego rozmiaru.

Pies jeszcze nie zauważył naszego zbliżenia.

Może da się zabrać jeden z nich, jeśli przerwiemy jego przewód.''',
"4142": "Zabieramy mały słup energetyczny.",
"4143": "Test z Przewagą Dumy i Zazdrości. Sukces daje podarunek E.G.O Charge.",
"4144": "Wyrywamy wszystkie jego słupy.",
"4145": "Wygraj walkę, by zdobyć podarunek E.G.O Charge",
"4146": '''Kazem Grzesznikom wyrywać każdy słup, jaki zobaczą.

Muszą już od jakiegoś czasu wyrywać jego słupy...

Posłuszny pies nagle wstaje i wyje, jego wycie jak grom.

Wygląda na to, że będziemy musieli przebić się walką.''',
"4147": '''To miejsce jest pełne piskliwego brzęku metalu i huczących młotów przemysłowych, uderzających w coś.

Idąc za łomotem, dotarliśmy do czegoś, co wygląda jak fabryka z plastikowej zabawki.

Ta dymiąca fabryka tajemniczych produktów pracuje i pracuje.

Z fabryki stoczyła się wielka ośmiokątna śruba.''',
"4148": "Zabieramy ją.",
"4149": '''Podnieśliśmy wielką ośmiokątną śrubę.

Fabryka nie reaguje, choć oddalamy się coraz dalej.

Pracuje dalej i zionie dymem, jakby mówić, że śruba jej nie jest potrzebna.''',
"4150": "Zostawiamy ją.",
"4151": '''Staliśmy chwilę, patrząc, co się stanie. Śruba w końcu stoczyła się z powrotem do fabryki.

Czy była częścią fabryki, czy tym, co fabryka produkuje?

Choć nie mogliśmy być pewni, było słychać, że metaliczne hałasy z fabryki brzmią odrobinę bardziej zestrojone.''',
"4152": "Rzucamy śrubę do fabryki.",
"4153": "Wygraj walkę, by zdobyć podarunek E.G.O Charge i podarunek E.G.O Drgania",
"4154": '''Podnieśliśmy wielką ośmiokątną śrubę, ale nie wygląda ona na szczególnie użyteczną.

Cisnąłem ją z powrotem do środka, a jej metaliczny dźwięk o coś brzęknął.

Po krótkiej chwili coś wystrzeliło z fabryki, przy ogłuszającym huku.

„UWaGA! UwAgA! PrZeSZkOdy?! OdPŁAcAM!”''',
"4155": '''Opuszczona oberża.

Z pustej kuchni bucha ciepły, syty zapach gulaszu.

Śladem tego pysznego zapachu dochodzimy do zwijającego się jaszczura z głową nieodróżnialną od kociołka.

W jego głowie huczy żarliwy ogień, a z góry zwisa skromny kociołek.

Prastary gulasz hucznie się gotuje w kociołku. Gotuje się tak długo, że nie sposób już rozpoznać, jakie były pierwotne składniki.

Gdy stałem, zastanawiając się, co począć z tym gulaszem, z pod kotła rozległ się głos.

Tam mądry ogień kuchenny przemawia do nas.

„Nie ma tu już nikogo, kto mógłby cieszyć się gulaszem.”
„Nie przeszkodziłoby wam wyjąć kociołek?”''',
"4156": "Zjadamy gulasz.",
"4157": '''Kociołek wygląda zbyt ciężko i gorąco, by go ruszać, o dotyku nie wspominając.

Narada z Grzesznikami doszła do wniosku, że zamiast tego wszyscy wolelibyśmy skosztować gulaszu.

Według Grzeszników gulasz smakował... gotowanym mięsem i tajemniczymi warzywami.

Najwyraźniej był dość pyszny, choć trochę zwyczajny.

Ogień kuchenny też ucichł, najwyraźniej zadowolony.''',
"4158": "Zabieramy kociołek.",
"4159": "Test z Przewagą Gniewu i Żądzy — podarunek E.G.O Poparzenia.",
"4160": "Zabieramy ogień kuchenny.",
"4161": '''Kociołek... gulasz... to wszystko blednie przy ogniu kuchennym, który potrafi mówić.

Po naradzie z Grzesznikami postanowiłem zabrać ogień kuchenny.

„Co? Z-zabieracie mnie? He? Czemu?”
„Czemu do diabła— czemu zabieracie <i>mnie</i>?”

Zadziwiony ogień kuchenny dalej wyrażał swoje zdziwienie, lecz ja też nie miałem odpowiedzi, by mu ją dać.
Nie tak, by mógł zrozumieć, co mówię, skoro ja komunikuję się tylko w tik i tak...
Szybkim krokiem oddalałem się bez odpowiedzi na jego pytania, a ogień kuchenny wkrótce też ucichł.''',
"4162": '''W ziemi jest zagłębienie, napełnione wodą.

Coś, co w nim leży, nieustannie powoduje kręgi na jego powierzchni.

Zbliżenie ujawniło bezgłową rybę, płynącą w tej płaskiej kałuży.

Jej chlupoczące ruchy są żywe, mimo rażącego braku głowy.

Czy wykręca ciało z bólu?

A może po prostu cieszy się, że pływa w wodzie?''',
"4163": "Chlupoczymy razem",
"4164": '''Rzuciłem się piersią w kałużę i chlupotałem z rybą.

Niektórzy Grzesznicy przyłączyli się i chlupotali razem.

Z jakiegoś powodu wszystkim było odrobinę lepiej.''',
"4165": "Pękamy jej worek",
"4166": "Wygraj walkę, by zdobyć podarunek E.G.O Krwawienia",
"4167": '''Worek pełen krwi tej ryby pewnie sprawia jej ból.

Może będzie mogła chlupotać wygodniej, bez tego wielkiego worka krwi ciążącego na niej?

Kazem Grzesznikom pękć jej worek krwi, lecz ryba staje się agresywna i rusza na nas po usłyszeniu rozkazu.

To całe chlupotanie najwyraźniej nie miało wiele wspólnego z jej workiem krwi.''',
"4168": "Test z Przewagą Gniewu i Żądzy — podarunek E.G.O.",
"4169": "Test z Przewagą Gniewu i Ochłoty — podarunek E.G.O.",
"4170": "Test z Przewagą Żądzy i Lenistwa — podarunek E.G.O.",
"4171": '''Brzęk-klik. Brzęk-klik.

Rozbrzmiewa dźwięk lepkiego, natłuszczonego mechanizmu zegarowego.

To dźwięk zębatek zazębiających się zębatka po zębatce. To dźwięk płynących strug wody łączących się w jedną.

Zmęczona, przygnębiona kaczka stoi przed tobą.

Mechanizm brzęczy dzielnie, lecz królik wygląda na wyczerpanego.

... Nie, być może to kaczka.

Królik pyta.

„Czym jestem w twoich oczach?”''',
"4172": "Kaczką.",
"4173": "Królikiem.",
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
print(f"parts_42.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
