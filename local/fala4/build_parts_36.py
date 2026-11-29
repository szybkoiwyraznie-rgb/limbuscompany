# -*- coding: utf-8 -*-
# fala4 parts_36: AbEvents seq 3496-3593 (braki: 3511/3519). ActionEvents (generyczna): różowe pantofle "Are You Happy?", Inkwizytorzy N Corp. (protezy, tortury, Sinclair), Test Wartości, mechanizm zegarowy/dźwignia, stalowe drzwi, skrzynie (hełm/młot/gwóźdź), poległy Inkwizytor, uwolnienie protezowanego, rozżarzona droga + Pieczęć N Corp.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_36.txt"
OUT = ROOT / "fala4" / "parts_36.json"

RAW = {
"3496": "Rodion traci Poczytalność. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O.",
"3497": '''To nie jest czas na gry.
Po prostu rozprawimy się z tymi oszalałymi cyborgami i ruszymy dalej.

"…Cm."

Rodya mlaskała niezadowolona, lecz wiesz, że nie zawsze można spełnić każde życzenie każdego Grzesznika.''',
"3498": ''''Jest para różowych pantofli, która może zabrać cię do szczęścia.'

Ekran zaświecił się na czerwono.

'Chcecie je przymierzyć?\x27''',
"3499": "Czy Jesteś Szczęśliwy? 2",
"3500": "Przymierzamy pantofle.",
"3501": '''Szklane drzwi otworzyły się, odsłaniając wspomnianą parę różowych pantofli.

Gdy je założysz, czujesz, jak pasma wstążek owijają się wokół twoich nóg.
Ściskają twoje ciało, lecz to nie jest przykre uczucie.

Czujesz, jakbyś teraz mógł iść... dokąkolwiek.''',
"3502": "Nie przymierzamy pantofli.",
"3503": "Rozpoczyna Spotkanie bojowe.",
"3504": '''"Nie uciekaj przed majestatem różowych pantofli!"

Światło nad pantoflami zgasło, gdy się cofnąłeś.

"Zabiorą was tam, dokąd zechcecie!"

Ekran zaczyna szaleńco migać,
a grupa ludzi owiniętych różowymi wstążkami wlecze się przez drzwi.''',
"3505": '''Grube szklane drzwi mocno stały w różowej ramie.
Elektroniczny ekran nad nimi nagle ożył, rzucając pytanie.

'Czy jesteś szczęśliwy?'

Co odpowiedzieć?''',
"3506": "Czy Jesteś Szczęśliwy?",
"3507": "Jestem szczęśliwy.",
"3508": '''"Świetnie!"

Ekran zabłysnął zielonym, a drzwi otworzyły się z hukiem.
Wygląda na to, że możemy iść dalej.''',
"3509": "Nie jestem.",
"3510": '''Spotykamy Inkwizytora N Corp.

Zamiast atakować, pyta, czy gardzimy protezami.
Co odpowiemy?''',
"3512": "Przytakujemy Inkwizytorowi.",
"3513": '''Przytakiwaliśmy Inkwizytorowi.
Roześmiał się i odszedł.''',
"3514": "Zaprzeczamy słowom Inkwizytora.",
"3515": '''Zaprzeczyliśmy Inkwizytorowi.
Sinclair cicho przytakiwał.
Rozwścieczony Inkwizytor przywołał swoich podwładnych.''',
"3516": "Milczymy.",
"3517": '''Spojrzieliśmy na Inkwizytora milcząc.
Szybko stracił do nas zainteresowanie i odszedł.''',
"3518": '''Inkwizytorzy N Corp. katują ludzi z protezami.
Widzisz Sinclaira drżącego ze strachu i gniewu.
Co zrobimy?''',
"3520": '''Bolesne to patrzeć, lecz mogłoby to wywołać niepotrzebny konflikt.
Poczekajmy, aż skończą.''',
"3521": '''Nie możemy po prostu patrzeć, choćby miało skończyć się walką, której można było uniknąć.
Zdecydowany Sinclair zacisnął broń.''',
"3522": '''Dziwacznej postaci Inkwizytorzy N Corp. strzegą bramy.

'Tylko... ci z wartością... mogą wejść.'

'By przejść... pokażecie... swoją wartość.'

Co robimy?''',
"3523": "Test Wartości",
"3524": '''Pokazaliśmy Inkwizytorom znaki zdobyte w rytuałach.

Po cichu otworzyli drzwi.
Przechodząc, wręczyli nam coś.''',
"3525": '''Jedyne, co możemy, to walczyć.
Rozwiążemy to siłą.''',
"3526": '''Urzeczywistnić spontaniczną myśl to jak dla dziecka przyciągnięcie zakazanych pianek — impulsywne i bez zahamowań.

Gdy pociągasz dźwignię w dół, zaraz dobiega stuknięcie.
Sprężyny zaczynają się obracać; jedne wolno, inne szybko.
Jedne zgodnie z ruchem wskazówek, inne przeciwnie.

Wpatrując się w coraz dzikiejszy ryk maszyny, czujesz niepokój.''',
"3527": "Pociągamy dźwignię.",
"3528": "50% szans na podarunek E.G.O. Porażka oznacza obrażenia PŻ i Poczytalności.",
"3529": '''Maszyna w końcu zatrzymała się.

"Hę... Spójrzcie tylko!"

Z podłogi, skrzypiąc, podniosła się mała drewniana skrzynia.
Ostrożnie ją otwierasz — w środku stos pochodni.

Nie wiele, ale powinny dać na chwilę pociechę w ciemności.
Zabierasz pochodnie i wychodzisz z pokoju.''',
"3530": '''Maszyna w końcu zatrzymała się.

"Co- co się dzieje?!"

Jakby w zastępstwie jej ruchu, cały pokój zaczyna trząść się i trzeszczeć.
Chwilę później sufit rozszczepia się, a tysiące gwoździ spada w dół.

"Na zewnątrz, szybko!"

"Cholera, mówiłem, żeby się w to nie bawić!"

Grzesznicy i ja prędko ewakuowaliśmy pokój, lecz nie bez szkód.''',
"3531": '''W tym opuszczonym pokoju stoi maszyna.
W samym środku urządzenia obleczonego sprężynami wielkimi i małymi umieszczona jest wielka, długa dźwignia.

Pokusa... pociągnięcia... za nią... rośnie... coraz silniejsza.

Co robimy.''',
"3532": "Stary Pokój z Mechanizmem Zegarowym",
"3533": "Obsługujemy maszynę.",
"3534": "50% szans na pozytywny efekt; 50% szans na negatywny efekt",
"3535": "Opuszczamy pokój.",
"3536": '''Nie jesteś już dzieckiem. Potrafisz oprzeć się takim impulsom.
Uleganie pokusie bez zastanowienia to nigdy dobry pomysł.

"Tak, dobrze pomyślane."

Grzesznicy i ja opuściliśmy pokój.''',
"3537": '''Po jednej stronie pokoju stoi stalowe drzwi.
Wygląda zbyt grubo, by łatwo je przebić siłą.

"Skoro tak szczelnie strzeżona, to za nią pewnie coś bezcennego~!"

Grzesznik może mieć rację — za drzwiami może czekać skarb.
Co robimy?''',
"3538": "Otwieramy ją siłą.",
"3539": "Test Gniewu. Sukces otwiera nową drogę na mapie.",
"3540": "Rozejrzyjmy się za innym rozwiązaniem.",
"3541": "Test Lenistwa. Sukces otwiera nową drogę na mapie.",
"3542": '''Bezpieczniej trzymać się znanej drogi, niż narażać się niepotrzebnie.

"Aww~ Przecież na pewno tam coś jest!!"

Choć kilku Grzeszników pomarudziło, namówiliśmy ich do rezygnacji.''',
"3543": '''W dali dostrzegamy wielką bramę.
Ostra kolczasta krata i kamienne mury wzbudzają dziwaczny nastrój.

Wygląda na jedyną drogę przez ten rejon, lecz strzeże jej mnóstwo Inkwizytorów.
Czy jest coś, co możemy z nimi zrobić?''',
"3544": "Uderzamy od tyłu.",
"3545": "Test Dumy, po nim Spotkanie bojowe. Sukces wzmacnia wszystkich sojuszników i zmniejsza liczbę fal o 1.",
"3546": "Zwracamy ich uwagę.",
"3547": "Test Żądzy, po nim Spotkanie bojowe. Sukces zmniejsza liczbę fal o 2.",
"3548": "Przebijamy się na wprost.",
"3549": "Rozpoczyna Spotkanie bojowe ze wszystkimi 3 falami.",
"3550": '''Czasem najprostsze rozwiązanie jest najlepsze.
Odsyłanie Grzesznika na jakieś głupie sztuczki może skończyć się dla nas gorszą pozycją.

Rozbijamy ich na wprost.''',
"3551": '''Dziesiątki starych, połamanych skrzynek zaśmiecały podłogę.

"Eyuck, pajęczyny…"

Oczyszczywszy okolicę, znalazłeś pod nimi trzy szczególnie duże skrzynie.

"Te wszystkie są zablokowane."

"Wygląda na to, że dziurki od klucza mają ten sam kształt!"

"... Niestety, klucz jest z miękkiego materiału. Nie da się użyć go ponownie po włożeniu do zamka."

Wygląda na to, że masz tylko jedną próbę.
Którą otworzyć?''',
"3552": "Pokój Pełen Skrzyń",
"3553": "Otwieramy pierwszą skrzynię.",
"3554": "Zdobądź podarunek E.G.O wzmacniający obronę.",
"3555": '''"To…"

W skrzyni był stary hełm.

"Oho?! To przecież właściwe wyposażenie rycerza, prawda?!"

Jeden Grzesznik z wzruszeniem wyciera hełm.
Niezły łup, wszystko rozważając.
Zabraliśmy hełm (i Grzesznika zakochanego w nim) i opuściliśmy pokój.''',
"3556": "Otwieramy drugą skrzynię.",
"3557": "50% szans na podarunek E.G.O wzmacniający ataki Drgania.",
"3558": '''"To…"

W skrzyni był stary młot.
Pęknięcia na trzonku dodatkowo podważają jego użyteczność.

"Do czego to niby użyć!"

Grzesznicy westychali, że powinni byli wybrać coś innego.
Lecz, trudno to wyrazić słowami.
Młot zdaje się mówić: weź mnie.

"Co, weźmiesz to ze sobą?"

Choć Grzesznicy widzieli w tym śmieci,
wydawało się dobrze zabrać młot ze sobą.''',
"3559": '''"… Pusta?"

W skrzyni nie było nic.
Tylko kilka drobin kurzu i brudu radośnie toczących się po zetknięciu ze świeżym powietrzem.

"To mówiłem, że trzeba było wybrać tamten~"

"Nie, i tamten byłby najwyżej pusty."

Wyszliśmy z pokoju, usiłując ignorować marudzenia Grzeszników.''',
"3560": "Otwieramy trzecią skrzynię.",
"3561": "50% szans na podarunek E.G.O wzmacniający ataki Krwawienie.",
"3562": '''"To…"

W skrzyni był zardzewiały gwóźdź.
To nie wiązka gwoździ; leży tylko jeden, nieco większy, pokryty rdzą i kurzem.

"Co za…"

Grzesznicy z przerażeniem stwierdzili, że klucz zmarnowany na to.

"Lecz szkoda wyrzucać łup. Jeśli nie zamierzasz tego użyć, oddaj mi."

Lecz jeden z Grzeszników okazał zainteresowanie, więc przekazałeś mu gwóźdź i ruszyłeś dalej.''',
"3563": '''"… Pusta?"

W skrzyni nie było nic.
Tylko kilka drobin kurzu i brudu radośnie toczących się po zetknięciu ze świeżym powietrzem.

"To mówiłem, że trzeba było wybrać tamten~"

"Nie, i tamten byłby najwyżej pusty."

Wyszliśmy z pokoju, usiłując ignorować marudzenia Grzeszników.''',
"3564": '''Inkwizytorzy N Corp. byli zajęci katowaniem kogoś.

"KRAAAAC!"

Przefiltrowany krzyk wypełnia ciasny pokój.
Ich ofiary to ludzie z protezami.

"……."

Sinclair nie wydł słowa, lecz jego oczy pełne gniewu i strachu utkwione były w katownikach.
Oddychał ciężko w nierównych odstępach, ciało mu się trzęsło; wygląda, jakby mógł rzucić się na nich w każdej sekundzie.

Zatrzymać go?
A może…''',
"3565": "Czekamy, aż tortury się skończą.",
"3566": "Określone Persony tracą Poczytalność",
"3567": '''Choć scena jest przerażająca, nie jesteśmy dzielnymi rycerzami.
Rozsądny zarządca nie narażałby wszystkich Grzeszników przez jakiś młodzieńczy impuls.
W takim razie…

"… Rozumiem."

Sinclair spojrzał krzywdząco na kładącego mu rękę na ramieniu, lecz wkrótce skłonił głowę i przytaknął.

… Chyba postąpiłem dobrze.
Na razie trzeba poczekać, aż tortury się skończą.''',
"3568": "Przerywamy tortury.",
"3569": "Test Gniewu, po nim Spotkanie bojowe. Użycie Sinclaira w teście daje 'Znak'. Sukces osłabia wszystkich wrogów.",
"3570": '''Może nie jesteśmy dzielnymi rycerzami.
Lecz nawet odłożywszy moralność na bok, by iść dalej, i tak trzeba będzie z nimi walczyć.

"… Naprawdę?"

Gdy tłumaczysz Sinclairowi plan, patrzy na ciebie ze zdumieniem.

"Myślałem, że mnie zatrzymasz…"

Mówi niepewnie, lecz z miejsca zdaje się zadowolony z decyzji.

"Rozumiem. Dam radę."

Sinclair, razem z innymi Grzesznikami, rzuca się biegiem ku miejscu, gdzie są Inkwizytorzy.''',
"3571": '''"Gehk, co to za odór…"

Grzesznicy kręcą miny od nalotu zapachowego.
Patrząc w stronę ich spojrzeń, znajdujesz poległego Inkwizytora.

"Na pewno martwy…"

Zapach musiał dochodzić z gnijącego zwłok.
Podczas gdy wszyscy wahają się zbliżyć, dostrzegasz coś błyszczącego.

Coś zdaje się być pośród wijących się grzyw…
Co robimy?''',
"3572": "Badamy poległego Inkwizytora.",
"3573": "Test Ochłoty. Sukces daje podarunek E.G.O. Porażka odbiera PŻ i Poczytalność.",
"3574": "Odchodzimy bez dotykania.",
"3575": '''Na pewno to nic.
Gdybyśmy naprawdę potrzebowali, zawsze można wrócić i zabrać.

Nie chcesz naruszać psychik swoich Grzeszników dla czegoś tak niepewnego.''',
"3576": '''Za zamkniętymi drzwiami dobiegają urywane odgłosy maszyn.

"Brzmi jak prośba o pomoc…"

Gdy skupiasz uwagę, zaczynasz słyszeć kroki.

"Stal… To brzęk stali…"

Sinclair zamarł.
Wygląda na to, że nadchodzi Inkwizytor.
Co robimy?''',
"3577": "[Po. Mó. Ż. Mi. Po. Mó. Ż.]",
"3578": "Uwalniamy człowieka z protezami.",
"3579": "Sinclair odzyskuje Poczytalność. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O.",
"3580": '''"… I tak, wierzyłem w ciebie."

Sinclair skoczył do środka, nim skończyłeś mówić.
Jak się spodziewałeś, spora liczba ludzi z protezami była związana linami.

"Szybko, uciekajcie!"

Skoro tylko przeciął liny, rzucili się do ucieczki, niczego się nie oglądając.

"Ck… Heretycy!"

Odrobinę spóźnieni, Inkwizytorzy weszli do pokoju krzycząc.
Wygląda na to, że konflikt jest nieunikniony.''',
"3581": '''"… I tak, wierzyłem w ciebie."

Sinclair skoczył do środka, nim skończyłeś mówić.
Jak się spodziewałeś, spora liczba ludzi z protezami była związana linami.

"Szybko, uciekajcie!"

Skoro tylko przeciął liny, rzucili się do ucieczki, niczego się nie oglądając.

"Bastardy, nawet zwykłego dziękuję."

Kilku Grzeszników pomarudziło,
lecz Sinclair wyglądał na zadowolonego z czynu.

Uspokoiwszy nastroje, opuściliśmy pokój.''',
"3582": "Zostawiamy człowieka z protezami.",
"3583": "Sinclair traci Poczytalność.",
"3584": '''"N—Nie… Jak mogłeś…"

Sinclair wydaje się wstrząśnięty twoją odpowiedzią.
Choć to nieszczęśliwe, utrata sił przy próbie ratowania tych ludzi byłaby śmiertelna dla nadchodzących potyczek.

[R. Ra. Ratun. R. Ra…]

Opuściliśmy w pośpiechu, zostawiając za sobą ich żałosne krzyki.''',
"3585": '''Droga była rozżarzona na czerwono.

"Uch, to roztopi mi buty!"

Grzesznicy ostrożnie podeszli do drogi, by tylko cofnąć się przed przytłaczającym żarem.
Na znaku przed przejściem coś było napisane:

Dowiecz człowieczeństwa
Przez słabość i wrzody
Wypalaj ścieżkę mobilizacją

Nie trzeba było długo zastanawiać się nad znaczeniem.
… Co robimy?''',
"3586": "Pokazujemy Pieczęć N Corp.",
"3587": "Wybór dostępny tylko przy posiadaniu podarku E.G.O [Pieczęć N Corp.]",
"3588": '''"Już przecież dowiedliśmy, nieprawdaż?"

Jeden Grzesznik rzucił takie słowa.
Przypomniało ci to, że nosisz dowód.

"O… Pieczęć!"

Przyłożenie pieczęci do znaku sprawiło, że rozżarzona droga w mgnieniu oka wystygła.
Przeszliśmy bez przeszkód.''',
"3589": "Wchodzimy na rozżarzoną drogę.",
"3590": "Test Gniewu. Sukces daje podarunek E.G.O. Porażka rozpoczyna Spotkanie bojowe z 3 falami.",
"3591": "Szukamy innej drogi.",
"3592": "50% szans na Spotkanie bojowe z 3 falami.",
"3593": '''Zmuszanie Grzeszników do przejścia przez rozżarzoną drogę zdaje się zbyt ryzykowne.

Nawet gdyby ktoś przeszedł, nie wiadomo, czy istnieje coś ułatwiającego przejście reszcie.
Uważasz, że można by iść inną drogą, byle nie zostać zauważonym.

Niestety, grupa patrolujących Inkwizytorów cię zauważyła.''',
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
print(f"parts_36.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
