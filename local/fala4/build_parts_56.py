# -*- coding: utf-8 -*-
# fala4 parts_56: Announcer 5428-5523 (tl_input_56; Hod_18 5428-5456, Hohenheim_90001
# 5457-5480, Hokma_59 5481-5512, Honglu_31 5513-5523).
# Kanon: Zespół Szkoleniowy (Training), Zespół Informacji (Information), Zespół Rabbitów;
# Tiffany 1:1 (Hod myli Tiphereth); Peccatulum Invidiae EN 1:1; Hohenheim profesor „-itże";
# Hokma archaiczno-uprzejmy; Honglu „panie Dante" (단테 님); Manager→Kierownik (E-031).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_56.json"
LO, HI = 5428, 5523

RAW = {
"5428": "Doskonale — zrobiliście dokładnie tak, jak radziłam na sesji doradczej! I wiedziałam... że mój program doradczy to był świetny pomysł.",
"5429": "Może powtórzylibyście ten sam atak na tamtej jednostce? Mogłabyśmy nagrać go na wideo — dla pozostałych pracowników będzie to całkiem pozytywny przykład!",
"5430": "Popatrzcie, Kierowniku! Wszyscy pokonali przeciwności i stali się zdolnymi pracownikami! Czy ja... pomogłam tym razem?",
"5431": "Jeden z pracowników wygląda na mocno wytrąconego. Oby ktoś wkrótce pomógł mu dojść do siebie...",
"5432": "Widziałam, Kierowniku. Widziałam rozpaczliwą twarz umierającego pracownika... Czyżby moje szkolenie było zbyt ubogie...?",
"5433": "Wygląda na to... że pracownicy mają przewagę. Może uda się wykorzystać ją, by stłumić jednostkę...",
"5434": "Coś nie tak z tym pracownikiem... No właśnie, widzicie. Bez moich sesji doradczych nic nie działa, jak należy.",
"5435": "Jeżeli tylko przejdziecie przez tę próbę, będziecie mogli rozwinąć swoje zdatności. Może po drodze pojawią się ofiary... ale ja, jako wasza Sephira, dołożę wszelkich starań, byście przeżyli.",
"5436": "Czy jest coś, o czym chcielibyście porozmawiać? Wiecie przecież, że zawsze chętnie was wysłucham na sesji doradczej.",
"5437": "Wiem, że zrobiło się gorzej, ale... zrobiłam, co mogłam... Czemu nie potraficie docenić, jak się staram — jak jestem życzliwa? Gdyby nie moja pomoc, wszyscy już dawno zglibyście niczym robaki!",
"5438": "Przecież ten pracownik przeszedł już sesję doradczą... Czemu zaatakował jednostkę w taki sposób...?",
"5439": "To nie była najlepsza kontrmiara, lecz o niebo lepsza niż nic. Następnym razem postarajcie się bardziej.",
"5440": "Proszę, nie mówcie, że to wszystko moja wina, Kierowniku... Nie wolno tak postępować. Przecież jestem dobrą Sephirą, nieprawdaż?",
"5441": "Stłumiona jednostka się zachwiała. Dociśnijmy jeszcze, wszyscy!",
"5442": "Nasi pracownicy odłamkowali część jednostki! Mówiłam, że wcześniejsze szkolenie się przyda, nieprawdaż?",
"5443": "Część jednostki została zniszczona. Wykorzystajmy tę sposobność, by prędko ją stłumić — wtedy mniej pracowników ucierpi, Kierowniku!",
"5444": "To odbiega od danych z Zespołu Informacji, lecz... nie panikujcie, Kierowniku! Wszystko będzie dobrze, o ile zachowamy zimną krew.",
"5445": "Stłumiona jednostka jest w kiepskim stanie! Uf, obawiałam się, że trzeba będzie prosić Geburę o wezwanie Zespołu Rabbitów.",
"5446": "Proszę o skupienie, wszyscy. Jednostka, którą dziś stłumimy, wymaga nieco innej kontrmiary niż poprzednie.",
"5447": "Kierowniku! Proszę, prędko rozpoznajcie cechy wrogiej jednostki! Inaczej rannych pracowników przybędzie!",
"5448": "Witam, wszystkich! Proszę uśmiechnąć się jasno do kamery~ Jako Sephira Zespołu Szkoleniowego dołączę dziś do was, by nagrać wideo szkoleniowe ze stłumienia wrogich jednostek!",
"5449": "Pracownicy zdołali stłumić jednostkę. To z pewnością zapobiegnie wielu szkodom w przyszłości!",
"5450": "Oho, powinniśmy pokazać ten atak pozostałym Zespołom! Na pewno nauczą się z niego mnóstwa.",
"5451": "Zadaliście stłumionej jednostce porządny cios! Perfekcyjne uderzenie, jak na pracownika Zespołu Szkoleniowego.",
"5452": "Dociśnijmy jeszcze odrobinę! Do stłumienia tej jednostki naprawdę już niewiele brakuje!",
"5453": "Ty! Ogarnij się! Gdy się zabijesz, to oskarżysz mnie, prawda?! Czy... czy próbujesz zrobić ze mnie złą Sephirę?",
"5454": "Słuchajcie mnie! Jestem jedyną z Sephirot, któremu zależy choć trochę na waszym bezpieczeństwie... Czemu więc nie robicie, jak nauczyłam...?",
"5455": "W-widzisz, Tiffany? Widzisz, jak się wszystko psuje, gdy mnie nie słuchasz...? Och... To... nic takiego. Przepraszam. Wciąż słyszę jakiś osobliwy hałas...",
"5456": "To niemożliwe... Prawie wszyscy pracownicy są powaleni... A tyle się starałam... Czyżby moja pomoc naprawdę była bezwartościowa...?",
"5457": "Celem tej oceny jest zmierzenie waszej zdolności bojowej na wypadek, gdyby Kierownik został oddzielony od grupy. Proszę podejść do prób z całą powagą.",
"5458": "Wygląda na to, że Grzesznicy nie poradzą sobie z Peccatula Invidiae bez należytego dowodzenia. ... Kierowniku?",
"5459": "Tym razem warunkiem jest dopilnowanie, by żaden z Grzeszników nie odniósł ciężkich obrażeń.",
"5460": "Hm. Wygląda, że to była dość prosta próba... Przejdźmy do następnego testu.",
"5461": "Pozwoliłeś, by Grzesznicy dostali, Kierowniku. Czyż nie oswajacie się już z ich stratami?",
"5462": "Nie spełniono warunków testu. Cóż... proszę próbować dalej.",
"5463": "Tym razem należy stłumić jednostki jak najprędzej.",
"5464": "W tym stłumieniu wszystko poszło zgodnie z przewidywaniami. Cóż, nie sądzę, by trzeba było cokolwiek korygować w tej zmiennej.",
"5465": "Zajmuje to dłużej, niż przewidywałem. Mam nadzieję, że zdołacie zakończyć starcie w tej fazie rozkazów.",
"5466": "Nie ekscytujcie się zbytnio. W tych wynikach nie było nic wyjątkowego. Przejdźmy do następnego testu.",
"5467": "O włos, ale... zaliczone to zaliczone.",
"5468": "Tym razem warunek może być dla was nieco bardziej karkołomny. Pozbądźcie się jednostek, nim same się unicestwią.",
"5469": "Pokaźna wprawa. Może często zetknęliście się z takimi formami Peccatula w przeszłości?",
"5470": "Hm. Jak na wymagające warunki — całkiem niezły rezultat. Bardzo dobrze. Przejdźmy do następnego testu.",
"5471": "Wygląda, że najpierw powinniście dbać o to, by Grzesznicy nie ginęli, a dopiero potem zdążyć z Peccatula... Cóż, proszę się nie poddawać.",
"5472": "Tym razem zaobserwujemy wasze zdatności uniku. Proszę pokonać je bez przyjęcia choćby jednego trafienia — z wyjątkiem ataków całkowicie nieuniknionych.",
"5473": "Zatem troska Kierownika o Grzeszników nie były tylko pustymi słowami... Całkiem nieźle — zgadza się to z wstępnymi raportami, jakie miałem pod ręką.",
"5474": "Hm, błąd po stronie Grzesznika? Miejmy nadzieję, że to nie niedomaganie samego systemu rozkazów.",
"5475": "Dziesięć błędów z rzędu zdaje się sugerować, że <i>była</i> to porażka dowódcy, ale... hm, proszę kontynuować.",
"5476": "Skoro to nasz ostatni test dnia, pozwolę sobie utrudnić. Sprawcie, by każdy Grzesznik pokonał własne Peccatulum Invidiae.",
"5477": "Słyszałem liczne opowieści o waszym geniuszu, nim w ogóle staliście się zasobem firmy. Wygląda, że wszystkie były prawdziwe. Gratulacje.",
"5478": "... Hm. Wygląda na to, że siła skuwająca artefaktu została odzwierciedlona także na Peccatulum. To całkiem interesujące.",
"5479": "Skoro stawiam warunki, to należy je spełni— ech, nieważne. Proszę przynajmniej dokończyć pozostałe testy, jak każę.",
"5480": "Cóż... biorąc pod uwagę trudność testu, taki wynik da się pojąć. Ale porażka pozostaje porażką.",
"5481": "Rozsądna, racjonalna decyzja.",
"5482": "To działanie zgodne z zapisami.",
"5483": "Podążacie za formułą sukcesu. Gdyby tylko można było podążać za tą samą formułą w nieskończoność.",
"5484": "... Mówicie, że mimo wszystko posuniecie się naprzód?",
"5485": "Wygląda, że stan pracownika jest chwiejny.",
"5486": "Tyle, ilu zmarło, tyle nowych na nowo się zapełni. To zaledwie kolejne zaznaczenie w nieprzerwanym cyklu — nie ma potrzeby tak nad tym cierpieć.",
"5487": "Wyglądają, jakby skakały z radości. Być może ci, którzy niegdyś otrzymali moje listy z propozycją pracy, mieli takie same miny.",
"5488": "Tamten pracownik błąka się bez celu, szukając utraconych zmysłów.",
"5489": '''Nie ma potrzeby czepiać się przegranych spraw. No, spróbujmy jeszcze raz. Następnym razem. Ze mną.
Nie wiem, czy sobie państwo przypominacie, lecz zawsze byłem po waszej stronie.''',
"5490": "Rozkoszujcie się owocami swoich wyborów i poświęceń. Po tyle czasu zlanego stratą... czy jesteście zadowoleni z tego, co osiągnęliście?",
"5491": "Najlepiej nie przepuszczać czasu bez powodu. To miejsce wkrótce wypełni wrzawa i męka, lecz nie ma potrzeby zwlekać z przyjęciem nieuchronnego.",
"5492": "Nie pragnę, byście cierpieli na widok śmierci pracowników. Uspokójcie ducha i zacznijmy zarządzanie. W tym miejscu jest tylko powtarzanie — nikt tu nigdy nie zostanie utracony.",
"5493": '''Być może nawet przy nieskończenie rozciągniętym nurcie czasu w końcu dotrzemy do ostatniej strony.
Czy zapiszecie ostatni wpis?''',
"5494": "... Nadmiar rozwagi staje się nożem, który dźga swego włodarza.",
"5495": "Czy zamierzacie działać wbrew zapisom?",
"5496": "Czemu by nie zatrzymać się po prostu tutaj? Pewnie nie ma żadnej prawdziwej potrzeby, byśmy się zmieniali.",
"5497": "A więc i te rzeczy można przyhamować. Doprowadzić do bezruchu.",
"5498": "Coś wylało się przez pęknięcie, któreście uczynili.",
"5499": "Niszczący prąd zmiany w końcu ich dogonił. Być może to bardziej w waszym guście — skoro tak pragniecie zmiany.",
"5500": "Czy rozkoszują się wolnością poza murami jednostki izolacyjnej? Szaleją jeszcze gwałtowniej niż zwykle.",
"5501": "Tłumienie działa zgodnie z przeznaczeniem. Odnotuję to w zapisach i ocenie okresowej.",
"5502": "Państwa energia rozwagi zdoła przeanalizować tę sytuację i wyciągnąć wniosek. Proszę działać. Ja odnotuję rezultat.",
"5503": "Zgodnie z zapisami, tamto działanie niechybnie pociągnie za sobą śmierć. Proszę uważać.",
"5504": '''Spodziewałem się pana przybycia. Wiedziałem, że wkrótce przyjdzie pan, choć czekałem tutaj — gdzie wszystko osunęło się w bezruch.
Może pan nazywać mnie Hokma. Odpowiadam za zapisywanie i kontrolowanie wszystkiego, co się dzieje.''',
"5505": "Pan, jak zwykle, zdatny. Odnotuję ten rezultat.",
"5506": "Zaskakujące. Odnotuję szczegóły tego pracownika w zapisach — na wypadek, gdyby zechciał pan wybrać go ponownie.",
"5507": "Taki wyborny poziom wprawy jest mi znajomy. To niezatarty ślad w mojej pamięci.",
"5508": "Być może taki wynik był przesądzony; w końcu to pan powierzył dokładnie to zadanie, a wykonał je pracownik wybrany osobiście. Lecz przesądzenie sukcesu nie oznacza, że dobra robota ma zostać bez uznania. Świetnie wykonane.",
"5509": "Przyznaję, że umyka mi to panu zamiar. Ile jeszcze poświęceń? Co pan próbuje tu osiągnąć?",
"5510": "Nie widzi pan, kiedy nadszedł czas, by się zatrzymać? Wydaje mi się, że właśnie teraz. Proszę się zatrzymać i pozostać tu, ze mną. Na wieczność.",
"5511": "Sytuacja stała się raczej niekorzystna. To w porządku. Następnym razem spróbujemy innej kontrmiary.",
"5512": "Proszę wypróbować wszystko, co tylko pan chciał sprawdzić. A potem wystarczy zacząć od nowa.",
"5513": "Panie Dante, za każdym razem przychodzą panu do głowy takie pomysłowe koncepty.",
"5514": "Aha! Więc to taki atak sprawdza się tutaj, co?",
"5515": '''Szczęście zdaje się wkradać nawet w tak drobne chwile.
Fuhu... na przykład teraz, kiedy dzięki trudom wszystkich praca skończy się dziś wcześniej.''',
"5516": '''Panie Dante, nawet w tak zawiłych momentach wciąż rozmawia pan o tym, co będzie dalej...
Ach, to nie jest mi przykre. Wręcz przeciwnie — ta jedna ciepła słowia... sprawia mi ogromną radość.''',
"5517": '''Heeej~! Za-uważy-łem-że-przestaliście-się-ruszać~! Wszystko-w-porządku~!?
Um. Panie Dante, chyba stracił pan przytomność.''',
"5518": '''... Smutek. Uczucie, które powinienem był poczuć, stając twarzą w twarz z czyjąś śmiercią — i które mimo wszystko starałem się zagłuszyć.
Ha ha, kłopot. Teraz wasze śmierci docierają do mnie tak... przejmująco.''',
"5519": '''Obdarzyli nas taką mocą... Czyżby po prostu taka była ich hojność?
Ha ha, nieważne, czy z pomyłki. Kafelka rzuconego nie da się cofnąć~''',
"5520": "Ła~ Wszyscy lśnicie jakąś ciekawą mocą~!",
"5521": '''Wiem, że nie walczę aktywnie na polu, lecz... tylko pan zdoła nas prowadzić, panie Dante.
Tym razem z pewnością znów poprowadzi pan nas dobrze, po drogach, o które prosimy, prawda?''',
"5522": '''Radość. Nigdy nie było lekko, zwykle wychodziło nam nieszczelnie... lecz każda podróż w waszym towarzystwie rozpędzała moje serce.
Dlatego nie chcę zatrzymywać się w tym miejscu, panie Dante.''',
"5523": "Może pan myśleć o tym powoli. Choć sytuacja wygląda nagląco... odpowiedź przyjdzie, gdy rozczytamy ją spokojnie.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ann = [r for r in entries if r["fam"] == "Announcer"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ann:
    s = str(r["seq"])
    if LO <= int(s) <= HI and s not in pool:
        expected[s] = r["en"]
        en_by_seq[s] = r["en"]
        kr_by_seq[s] = r["kr"]
        addrs_by_seq[s] = r["addrs"]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_56.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
