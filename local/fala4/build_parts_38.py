# -*- coding: utf-8 -*-
# fala4 parts_38: AbEvents seq 3691-3788 (braki: 3708/3711). ActionEvents: automat z napojami (fale morskie), Pokój Luster, cyborgi/fabryka zabawek "DO YOU LOVE THE CITY YOU LIVE IN?", różowe pantofle (wstążki), Dongrang (żółtawy cielak, Yi Sang), Spór o Kurczaka (drumstick/breast), tango kurczaków z sosem. ActionEvents_Mirror: automat E.G.O (Hell's Chicken), ampułki na stole operacyjnym, iskry/ogień, śruba-naspirala, mgła, dawca krwi, trumna w lesie.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_38.txt"
OUT = ROOT / "fala4" / "parts_38.json"

RAW = {
"3691": "Automat i Morskie Fale",
"3692": "Nie ma potrzeby ryzykować. Po prostu pozwól Grzesznikom tu odpocząć.",
"3693": '''Przepłynęła odpowiednia chwila.

Chyba dzięki odpoczynkowi wszyscy wyglądają na odprężonych.''',
"3694": "Wybierz napoje, które mogą im się spodobać, jako przysmaka.",
"3695": '''Przy jednym przyciśnięciu,
maszyna wystrzeliwała jedną puszkę po drugiej.

Wszystkie puszki są fioletowe.

Nie można pojąć znaczenia naszkicowanych na nich statków i winogron,
lecz jakimś cudem wydają się znajome i... wesołe.

Powinno być w porządku, by je wypić.

Rozdano puszki Grzesznikom.''',
"3696": "Pokój Luster",
"3697": '''Jest wiele sposobów, by kogoś uspokoić,
ale ta Anomalia zdaje się najbardziej lubić podarunki.
Świeża porcja krwi być może zdoła ją uciszyć.''',
"3698": "Poświęcamy glinianą laleczkę.",
"3699": '''Żywa gliniana laleczka została wręczona Anomalii jako podarunek.
Zadowolona, Anomalia na chwilę ucichnęła.''',
"3700": '''By osłabić płomień, potrzeba zimnej wody.
Nie mamy przy sobie wiader, więc wręczmy w podarku kogoś zimnego.''',
"3701": '''Żywa gliniana laleczka została wręczona Anomalii jako podarunek.
Płomień skurczył się do drobnego migocania.''',
"3702": '''Czemu ci cyborgi wciąż odradzają się?
Grzesznicy szepczeli.

"Możliwość, że te istoty wcale nie żyją.
Wtedy nie mogłyby też umierać."

"Nie, nie robiemy tu z tego filozofii."

"Hmm~ Według mnie, to jak odbudowywanie muru z cegieł."

"... Chyba słyszę coś z tej fabryki z tyłu."

Grupa skierowała wzrok ku fabryce za cyborgami.
Z miejsca, które do tej pory było ciche, dobiegał brzęk metalu.

Zbadamy tę podejrzaną fabrykę?''',
"3703": "Badamy fabrykę.",
"3704": '''Zdecydowano sprawdzić fabrykę.
Lecz, dla bezpieczeństwa, najpierw trzeba coś zrobić z cyborgami.

Chyba zdołamy zyskać czas, by przejść, unieszkodliwiając największego?''',
"3705": "Nie wolno wchodzić w nieznane niebezpieczeństwa. Walczymy z nimi dalej.",
"3706": '''"Czy naprawdę trzeba wciskać się w takie miejsce?"

Jeden z Grzeszników powiedział prosto.
Ma rację. Nie ma potrzeby ryzykować.

Jeśli będą się odradzać, po prostu będziemy ich pobijać, aż przestaną.''',
"3707": '''Zgodnie z planem, unieszkodliwiwszy największego cyborga, zdążyliśmy do fabryki.

"Hę, to..."

"Wygląda na jakąś fabrykę zabawek."

Grzesznicy komentują ogromny mechanizm.

"Ah! Spójrzcie na tę osobliwość!"

Grzesznik wskazał panel sterowania z kilkoma przyciskami.

<CZY KOCHASZ MIASTO, W KTÓRYM ŻYJESZ?>

Co przycisnąć?''',
"3709": "Przyciskamy przycisk kontynuowania wzmocnień.",
"3710": '''Nieprawidłowe wejście.

"Hę? Teraz nie mogę przycisnąć żadnego…"

Rozpoczynamy zatapianie obiektu. 3, 2…

"Uciekamy!!"

Po krótkim ostrzeżeniu fabryka eksplodowała z ogromnym hukiem.
Zdołano zatrzymać urządzenie, lecz Grzeszników też pochłonęła eksplozja.

Wygląda na to, że najpierw trzeba stąd wydostać się, prawda?''',
"3712": "Przyciskamy przycisk zatrzymania.",
"3713": '''Wykryto trzy wprowadzenia.
Protokół Awaryjny nr 3: Wyłączenie Obiektu.

"Wygląda na to, że się zatrzymał."

Maszyny przez chwilę wyły, po czym zamarły.
Od teraz cyborgi już się nie odradzą.

Wyjdźmy znowu z fabryki?''',
"3714": '''Kontynuowanie wzmocnień.

Ty
musisz
stać się
silny.

Proszę kontynuować wprowadzanie.

<CZY KOCHASZ MIASTO, W KTÓRYM ŻYJESZ?>

Co przycisnąć?''',
"3715": '''Nieprawidłowe wejście.

Ty
musisz
stać się
silny.

Proszę wprowadzić odpowiedź ponownie.

UWAGA: Przyciśnięcie przycisku trzykrotnie spowoduje wyłączenie obiektu.

<CZY KOCHASZ MIASTO, W KTÓRYM ŻYJESZ?>

Co przycisnąć?''',
"3716": '''Nieprawidłowe wejście.

"Hę? Teraz nie mogę przycisnąć żadnego…"

Rozpoczynamy zatapianie obiektu. 3, 2…

"Uciekamy!!"

Po krótkim ostrzeżeniu fabryka eksplodowała z ogromnym hukiem.
Zdołano zatrzymać urządzenie, lecz Grzeszników też pochłonęła eksplozja.

Wygląda na to, że najpierw trzeba stąd wydostać się, prawda?''',
"3717": '''Wykryto trzy wprowadzenia.
Protokół Awaryjny nr 3: Wyłączenie Obiektu.

"Wygląda na to, że się zatrzymał."

Maszyny przez chwilę wyły, po czym zamarły.
Od teraz cyborgi już się nie odradzą.

Wyjdźmy znowu z fabryki?''',
"3718": '''Pośród trzepoczących wstążek przemyka głos.

"Czego pragniesz?"

"Załóż mnie."

"Zaniosę cię, dokąkolwiek zechcesz."

Sugestie są niesamowicie podejrzane, lecz z jakiegoś powodu Grzesznicy trudzą się z decyzją.

Co odpowiemy?''',
"3719": "Zakładamy różowe pantofle,",
"3720": '''"Ah... Nieźle."

"Dotyk jest gładziutki."

Grzesznicy wypowiadali słowa zachwytu.
Te wstążki przemieniły się w błyszczące pary różowych pantofli.

Teraz każdy zdoła pójść, dokąd zechce.

Chyba.''',
"3721": '''Dongrang nie czuje już litości dla obiekty testów.

Nawet gdyby jego technika nie została uznana...
Nawet gdyby myślał o żółtawym cielaku w rodzinnej wsi...
Nie jest już smutny.

"Przeszłość jest zupełnie bezużyteczna. Spalę ją całą."

"A Yi Sangu, chciałbym, byś i ty zniknął."

Dongrang zaczyna natarcie na Yi Sanga.''',
"3722": '''"Postanowiłem... wymazać całą przeszłość."

"Innymi słowy, gdy tylko Yi Sang zniknie, nie będę już mieć z wami żadnych spraw."

Dongrang pociemniał twarzą, wydając się dość niezadowolony.

"Lecz... dlaczego ciągle przeszkadzacie?"

Dongrang zdaje się szykować potężne uderzenie. Może tę lukę zdołamy dobrze wykorzystać.''',
"3723": '''"Naprawdę nie powinienem marnować czasu w taki sposób."

Dongrang nagle jakby doszedł do wniosku, stając sztywno w miejscu.
A następnie spojrzał na sufit, jakby patrzył w gwiazdy na niebie.

"W tej właśnie chwili... tracę na tym przez każdą sekundę, w której nie kwili."

"Okazje i czas, by zmienić świat... się rozsypują."

Dongrang spojrzał wyszulonymi od krwi oczami.

"Yi Sangu... Tylko ty, wystarczy, że tylko ty znikniesz, by to się skończyło!"''',
"3724": '''Dostrzegamy tych, którzy zagradzają drogę.
Siedzą przy stole, wrzeszcząc na siebie.
"Spójrz na ten soczysty kawałek! Gęsty sok ściekający po włóknach wybornego mięsa... To jest to, czym jest kurczak!"
"Nie. Ten kawałek ma czysty smak, bez ani grama tłuszczu brudzącego język. To jest ten prawdziwy."
Obie osoby odwracają się naraz ku tobie.
"Ty tam! Powiedz nam, który jest lepszy!"''',
"3725": "Spór o Kurczaka",
"3726": "Kurczak to kurczak.",
"3727": "Zdobądź podarunek E.G.O",
"3728": '''"To jest... prawda."
"Niezaprzeczalny argument."
Opuscili wskazujące dłonie i uspokoili się.
"Głupio było o to walczyć, co."
"Prawda... Jedną prawdą jest to, że kurczak zawsze ma rację."
Po gorącym uścisku dłoni oboje wręczyli wam kubeł kurczaka.
"Mądry smakosz taki jak ty zasługuje na oba kawałki. Prosimy, weź to, nalegamy."''',
"3729": "To muszą być udko-udka, soczyste i gęste.",
"3730": '''"No proszę! Udko jest lepsze!"
"Nie znasz się na dobrym smaku."
Trzymający pierś kurczaka westchnął z niedowierzaniem.
"Ey! Oto nagroda. Zasługujesz na własne udko."
Zadowolony, ten z udkiem wręczył ci inne z kubełka.
"Liczę na ciebie, że utrzymasz tę nogę w górze!"
Nie wiedząc, co to za zlecenie, opuściłeś stół z udkiem.''',
"3731": "To pierś, rzecz jasna — nieskalana i krystaliczna.",
"3732": '''"Nie ma mowy! Zrezygnujesz z tej uczty soczystości...?"
"To nie sok, to tłuszcz. Pierś jest zdrowa, lekka, przychodzi w obfitych porcjach i łatwo się ją je — to oczywisty, rozsądny wybór."
Trzymający kawałek piersi kurczaka przyjemnie skwitował.
"Proszę, nagroda dla ciebie. Weź tę pierś."
Z kubełka wyjęto niemały kawałek.
"Powodzenia z przyrostami. Trzymam kciuki za zdrowie."
Nie wiedząc, co masz przyrastać, opuściłeś stół z piersią kurczaka.''',
"3733": '''Jaśniejący reflektor oświetla część gwarliwego rejonu.
Wygląda na to, że kurczaki uczestniczą w... balu.
"To tango."
Wpatrując się w ich ruchy — czy to taniec, czy zapas — dostrzegasz, jak z jednego z nich wycieka sos.
Sam chyba się o tym nie dowiaduje...''',
"3734": "Powiedzmy mu prawdę.",
"3735": "Test Żądzy. Sukces daje podarunek E.G.O",
"3736": '''"Baczcie!!!!! Z twego ciała wycieka sos!!!!!!"
"Nie krzycz tak głośno, głupku..."
Powiadomiony o wycieku kurczak prędko przemaszerował skrzydłami po swoim grzbiecie — raczej po tym, co uchodzi za jego grzbiet.
Niestety, węzeł na jego szwach poluzował się.
"Kieegh, kiiierg…"
Czy chodzi o to, że sam nie zdoła? Zbliżając się ze smugą kapającego sosu, trzymał w dłoniach — raczej skrzydłach — nić i igłę.
Chce, byśmy zaszyły jego grzbiet?''',
"3737": "Nie widzieliśmy nic.",
"3738": "Wybierz, by zdobyć podarunek E.G.O",
"3739": '''"Nie powiedzieć mu?"
"Yeah, lecz~ Wygląda całkiem szczęśliwie teraz, nie? Co tam szkodzi posiedzieć i popatrzeć jeszcze chwilę, co?"
"Co będzie, gdy straci cały sos?"
"Może stanie po prostu słabo doprawionym kurczakiem."
Z czasem wyciek ustał.
"Kiehg!"
Chyba zauważył, że stał się lżejszy? Nagle zaprezentował skomplikowany ruch techniczny.
"Zdumiewające."
Kurczaki wokół przerwały swoje tańce i zapatrzyły się na jego występ. Wkrótce podszedł do wykonawcy, wydając głosy przypominające wiwaty.
Wyszły z reflektora, podrzucając tego wybitnego w górę i w dół w celebracji.
To, co zostało... to tylko rozlany sos.''',
"3740": "Zauważalnie dajemy wskazówki.",
"3741": "50% szans na podarunek E.G.O",
"3742": '''"Mm-mmm~ Ale czuję coś pysznego! Ciekawe, skąd ten zapach się ta~czy?!"
"... Widocznie głupotą byłoby oczekiwać bardziej wiarygodnej gry aktorskiej."
Głos Grzesznika sprawił, że kurczaki natychmiast przerwały swój żarliwy taniec.
Obmacykując sobie nawzajem grzbiety, wkrótce znalazły epicentrum wycieku.
"Kieh, kierg."
"Giiegh."
Bez paniki przyniosły nić i igłę, by zaszyć jego grzbiet — raczej to, co uchodzi za grzbiet.
Ich biegłość była nieskalana.
Gdy szycie się skończyło, zniknęły w mroku.
To, co zostało, to tylko nić i igła, których użyły.''',
"3743": '''Stoimy na wejściu do Dungeonu Głębin.

W pustej przestrzeni znajdujemy samotny automat.

Skąd on ma prąd...?

A poza tym, czemu to dziwne poczucie déjà vu...?

Stojąc przed automatem, widzimy rzędy przycisków.''',
"3744": "Hell's Chicken Dungeon Renewal - Starting Point Choice",
"3745": "Przyciskamy jeden z przycisków w górnym rzędzie.",
"3746": "Zdobądź podarunek E.G.O Poparzenia",
"3747": '''Z automatem, z trzaskiem, wypada podarunek E.G.O.

Na wszelki wypadek przyciskamy też inne przyciski, lecz maszyna już nie odpowiada.

Wciąż zanurzeni w ostatkach déjà vu, ruszamy dalej.''',
"3748": "Przyciskamy jeden z przycisków w środkowym rzędzie.",
"3749": "Zdobądź podarunek E.G.O Rupture",
"3750": "Przyciskamy jeden z przycisków w dolnym rzędzie.",
"3751": "Zdobądź podarunek E.G.O bez atrybutu",
"3752": '''W pustej przestrzeni,
znajdujesz samotny automat.

Skąd on ma prąd…?

A poza tym, skąd ten odgłos rozbijających się fal?

Niemniej, to puste pole wygląda na dobre miejsce,
by twoim Grzesznikom dać odpocząć.

Stojąc przed automatem, widzisz rzędy przycisków.''',
"3753": "Przyciskamy jeden.",
"3754": '''Przy jednym przyciśnięciu,
maszyna wystrzeliwała jedną puszkę po drugiej.

Wszystkie puszki są fioletowe.

Nie można pojąć znaczenia naszkicowanych na nich statków i winogron,
lecz jakimś cudem wydają się znajome i... wesołe.

Powinno być w porządku, by je wypić.

Rozdano puszki Grzesznikom.''',
"3755": '''Naprzód dostrzegasz jakiś promień światła.

Przyglądając się bliżej, widzisz liczne wysokie lustra.
Wszystkie zwrócone ku sobie.

Badając je,
czujesz potrzebę stanąć przed lustrami.

Pokój, od ściany do ściany pełen odbić, jest cichy i chłodny.''',
"3756": "Stajemy przed jednym.",
"3757": '''Zdaje się, że straciłeś przytomność.

Gdy doszedłeś do siebie,
znalazłeś się w onirycznym krajobrazie nieskończonych jaźni.

Tam, napotkałeś tych umieszczonych między nieograniczonymi możliwościami poza lustrami.''',
"3758": '''Maszyna zdawała się być dobrze utrzymywana.
Ani jednej drobinki brudu na jej powierzchni.

[Proszę wybrać ampułkę i położyć się na stole.]

Tak brzmiały instrukcje na wyświetlaczu obok.

Za tym wyświetlaczem widzisz ampułki zawierające
płyny rozmaitych barw, jak czerwony, zielony i biały.

Ostrożnie kładziesz się na zimnym stole operacyjnym.''',
"3759": "Wybieramy ampułkę.",
"3760": '''[Potwierdzono wybór ampułki.]

Mrożące, mechaniczne ramię nagle zaczęło się poruszać,
wyjmując twój wybór i wkładając go do innej maszyny.

[Ból jest chwilowy.]

Ramię wymachiwało dziko,
wbijając wielką igłę w Grzesznika.

[Wykryto hałas powyżej 90 dB.
Ekspozycja powyżej 30 minut
może trwale uszkodzić błony bębenkowe.]

Wyświetlacz ostrzegał płasko,
lecz to oczywiście nie pomogło złagodzić krzyku.''',
"3761": '''Pomarańczowe okręgi unoszą się w powietrzu przed twoimi oczami.
Światła firlają i tańczą w powietrzu, tworząc zawieruchę.

Coś w niej płonie na śmierć.
Czy ja też spłonę, jeśli dotkną mnie płomienie?''',
"3762": "Wyciągamy rękę.",
"3763": "Wybierz, by zdobyć podarunek E.G.O Poparzenia",
"3764": '''Urzeczeni zawieruchą, wyciągasz palec,
czekając, aż jedno ze światła opadnie.

Migocząca kula delikatnie osiada na twoim palcu.
Wtem ogień go ogarnia.

Inna poświata przystaje do twojego ciała, potem cztery, potem osiem.
Rozmnażają się, aż zostaniesz całkowicie osłonięty światłem.''',
"3765": "Odwracamy się.",
"3766": '''Opierając się pokusie wyciągnięcia ręki,
decydujesz, że lepiej trzymać się od tak wątpliwej ciepłoty z daleka.

Czujesz zimną falę wspinającą się po kręgosłupie w mgnieniu oka, lecz to może być właściwy wybór.

Nawet dzieci wiedzą, że nie wolno bawić się ogniem.''',
"3767": "Wchodzimy w zawieruchę.",
"3768": "Wygraj walkę, by zdobyć 2 podarki E.G.O Poparzenia",
"3769": '''Coś przyciąga cię do zawieruchy.

Bezliczne kwiaty w kształcie motyla firlają, tworząc pole gwiazd.

Ognisty żar atakuje cię z zawieruchy, gdy pochylasz się, by zerwać kwiat.''',
"3770": '''Krew leje się z góry; poza tym leży kraina złota.
Spirala naprzód donośnie skrzypi.

Dobierając głębiej i głębiej, musiała tu dotrzeć.
Choć nie ma oczu, skrzypiąc, zwraca się ku tobie.''',
"3771": "Nie zrywamy wzroku.",
"3772": '''Nie odrywając wzroku, patrzysz na jego dziwne ruchy jakby w poszukiwaniu czegokolwiek.
Czujesz, jak spiralne kolce wdzierają się do twojej głowy.

Z wykopanego mózgu tryskają gejzery nienawiści i pogardy.
Jakby te uczucia od zawsze siedziały w tobie.''',
"3773": "Odwiedzamy wzrok.",
"3774": "Chwytamy spiralę.",
"3775": "Wygraj walkę, by zdobyć podarunek E.G.O bez atrybutu i podarunek E.G.O Krwawienia",
"3776": '''Grzesznik pochwycił skrzypiącą spiralę.
Nieprzyjemny, metaliczny zgiełk wiruje, a jego wzrok pełen pogardy promieniuje we wszystkich kierunkach.
Spirala uderza ku sercu Grzesznika.''',
"3777": '''Krzyk rozbrzmiewa na popielatym bezdrożu.
Z dal podnosi się falująca ściana mgły.

Jej kształt przypomina człowieka.
Chyba że to duch albo upiór przybierający formę.

Jej usta, rozwarte jakby w krzyku rozpaczy, są kompletnie ciemne.''',
"3778": "Wchodzimy w mgłę.",
"3779": "Test z Przewagą Gniewu i Żądzy. Sukces daje podarunek E.G.O Poparzenia.",
"3780": "Patrzymy mgle w oko.",
"3781": '''Daje krew tym, którzy jej potrzebują.
Jedyną krwią, jaką ma do dania, jest jego własna.

Nawet ci, którzy nie potrzebują transfuzji,
są przecinani nożycami, zmuszani do przyjęcia.

Toteż jego drogę zapełniają wyłącznie biorcy potrzebujący krwi.''',
"3782": "Przyjmujemy krew.",
"3783": '''Odrwał wiszącą paczkę krwi i wręczył ją nam.

Zobaczywszy, że przyjmujemy,
prędko zawiesił w jej miejsce pustą.

Paczka z niewiarygodnym tempem napełnia się krwią.

Spełniwszy swoją powinność, bezczelnie minął nas.''',
"3784": "Oddajemy krew.",
"3785": '''Nagle zlitowaliśmy się nad tym, że on
nieustannie dzieli się własną krwią.

Postanowiliśmy podzielić się z nim i naszą.

GIGIGIH.
Gdy wyraziliśmy chęć oddania krwi,
zawył, jakby wyrażając niezadowolenie.

Potem uniósł nożyczki,
obcinając ramię temu, kto zgłosił się ochotniczo.

GIGIGIH.
Następnie wyciągnął jedną z wielu rurek połączonych z jego ciałem,
wkładając ją w cięcie.

Ramię szybko odrosło.
Wylana krew pozostała po prostu na podłodze.''',
"3786": '''Jęk wypełnia las.
Nie sposób nie pytać, dlaczego tak żałośnie płacze.

W samym środku lasu spoczywa trumna.
Opleciona wieloma sznurami i linami,
jakby w desperackiej próbie, by to, co w środku, nie uciekło.

Lecz trumna wciąż huśta się i skrzypi.''',
"3787": "Otwieramy trumnę.",
"3788": "Test z Przewagą Gniewu i Ochłoty. Sukces daje podarunek E.G.O Krwawienia.",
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
print(f"parts_38.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
