# -*- coding: utf-8 -*-
# fala4 parts_88: RPGSystem 137 seq (13511-13650) — floor-1: Symboliczny/Cień explicite,
# Le Kaki porwania, Meursault „w magazynie", wyjaśnienia: Wieża Sisyphe/kadź, N Corp.,
# Konserwowe Doświadczenia (canon z notatek Dantego), podróbki Gustave'a (Bernard/Laura),
# pun „rzeczowo"/„rzecz oczywistą", W.C., Zaułki, Gniazdo, kaucja.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_88.json"
LO, HI = 13511, 13650

RAW = {
"13511": "O ile wiem, wejście do Sisyphe wykracza poza zwykłe środki.",
"13512": "Jeśli nie przywieziono was tu przez Karę Sisyphe, to musieliście przyjąć inną, nieznaną drogę.",
"13513": "<... Zgadza się. Hermann i jej zausznicy pomogli nam.>",
"13515": "Zapomnij o tym. Co ty w ogóle robiłeś tu przez cały ten czas, Meursault?",
"13516": "I czym jest to miejsce?",
"13517": "Jednak gdy stoi się za mną w kolejce, pozwala to na ograniczony stopień interakcji z otoczeniem, choć nie wystarczy to, by stawać do walki z tymi bytami.",
"13518": "<Hę. I czemu tak jest...?>",
"13519": "Ponieważ to miejsce należy do Symbolicznego, Kierowniku.",
"13520": "W Cieniu będzie to możliwe.",
"13521": "Symboliczny, Cień... Co to takiego?",
"13522": "To nazwy światów składowych tego domu towarowego.",
"13523": "Uh... To nie jest zbyt satysfakcjonująca odpowiedź, co.",
"13524": "Bardziej wyczerpujące wyjaśnienie wymagałoby znacznej inwestycji czasu.",
"13525": "<... Tak czy inaczej, potrzebujemy Meursaulta przy sobie, jeśli mamy cokolwiek realnie zdziałać, prawda?>",
"13526": "Okej, więc... pomożemy im dojść do wyjścia.",
"13527": "Dokładnie tak, Kierowniku.",
"13528": "<W takim razie ty masz prowadzić, Meursault.>",
"13529": "<Powiem ci, którędy iść.>",
"13530": "Zostanie to zrobione.",
"13531": "Potrzebują mego towarzystwa, by wykonać pracę, którą im przydzielono. Czy mogę na krótko odejść?",
"13532": "Jasne, pewnie.",
"13533": "<... Moment, mamy już Meursaulta. A gdybyśmy po prostu się rozpierzchli i nigdy nie wrócili?>",
"13534": "Ucieczka nie uchroni mnie przed umieszczeniem w magazynie, Kierowniku.",
"13535": "Okej... czyli mówisz, że ucieczka z tobą narobiłaby nam kłopotów, co?",
"13536": "Dobry wybór. Trzeba pomóc trzem Mannequinom dojść do wyjścia.",
"13537": "Może to miejsce ma własne Prawa—tak jak Wielkie Jezioro.",
"13538": "*wzdycha* Zróbmy, jak mówi Meursault. Nie wiem czemu ani jak, ale zdaje się doskonale znać ten dom towarowy.",
"13539": "<No dobrze. Brzmi jak plan.>",
"13540": "<Wracamy, więc zostań w magazynie—to znaczy, czekaj na nas tu, Meursault.>",
"13541": "... Muszę towarzyszyć wam, Kierowniku.",
"13542": "<Po co?>",
"13543": "Ach~ Myślisz, że nie damy rady, co?",
"13544": "Pytanie, Kierowniku. Jest prawdopodobne, że po drodze do tego pokoju natknąłeś się na byty, które oni nazywają „Mannequinami”. Próbowałeś nawiązać z nimi kontakt fizyczny?",
"13545": "<Uh... nie jestem pewien, co dokładnie liczy się jako „Mannequin”, ale jeszcze żadnego nie próbowałem dotknąć. Niektóre zresztą najwyraźniej w ogóle mnie nie postrzegały...>",
"13546": "Zgadza się. Kontakt byłby niemożliwy. Jestem najpewniej jedyną osobą zdolną do bezpośredniego interweniowania wobec bytów istniejących wewnątrz.",
"13547": "„Pomóż im dojść do wyjścia”? Okej, teraz też jestem zdezorientowana. Co właściwie mamy robić?",
"13548": "Powinieneś pojąć, że w tym miejscu słowo „zdrowy rozsądek” może zostać przyjęte odmiennie niż w jego konwencjonalnym użyciu.",
"13549": "No? Pomagacie tym Mannequinom dojść do wyjścia, czy nie?",
"13550": "Chwileczkę~ Haha... Tylko rzucimy okiem na wasz sklep... Te ubrania są z-z innego świata!",
"13551": "Oh, dobrze! Kupicie to, a dorzucę tamtą kreację gratis. Prowadzimy wyprzedaż końcówki sezonu.",
"13552": "To co z tego? Jeśli chcemy uratować Meura, zabijamy te rzeczy, które ta osoba nazywa Mannequinami—dobrze rozumiem?",
"13553": "Zgadza się.",
"13554": "Nie napatrzyliście się już dość? Nie uważacie, że po tyle oglądania powinna przyjść pora na coś kupić?",
"13555": "Prośba jest prosta.",
"13556": "Mamy wyeliminować byty, które oni nazywają „Mannequinami”.",
"13557": "Chcesz powiedzieć zabić je?",
"13558": "Zadajesz więcej pytań niż zwykle.",
"13559": "A czego oczekujesz? Nie pojmuję połowy tego, co ktokolwiek tu mówi.",
"13561": "Ty <i>widzisz</i> co?",
"13562": "Pojąłem, że rzeczy tutaj mogą wydawać się niezgłębione z waszej perspektywy.",
"13563": "Czemu w ogóle cię pochwycili?",
"13564": "Uznali, że należę do Le Kaki.",
"13565": "<Le Kaki? Co to takiego?>",
"13566": "Pytania i wątpliwości wszędzie—zrozumiałe, bo Meursault nie okazywał zamiaru wyjaśniania czegokolwiek z własnej inicjatywy, a nawet słowa, które braliśmy za znajome, oznaczały dla bytów tego miejsca zupełnie co innego.",
"13567": "Klientów domu towarowego można podzielić na cztery główne grupy, Kierowniku.",
"13568": "Grupy głównego nurtu to Le Noir i Le Rouge. Ci, którzy nie należą do żadnej, znani są jako Le Kaki. Wreszcie, są tacy, którzy nigdy nie ujawniają się sami, ani nie są wzywani przez innych.",
"13569": "Ci... „Kaki”... często zostają tak porywani?",
"13570": "Niedokładne byłoby nazwanie tego, co mnie spotkało, „porwaniem”. Istnienie Kaki wyznacza nurt prądu; dlatego bywa się używanym jako narzędzia lub jako materiał do produkcji ubrań.",
"13571": "Większość Kaki dąży do zakupienia i założenia ubrań, których pragnie. Ja nie nosiłem takiego celu, co uczyniło możliwym użycie mnie jako materiału.",
"13572": "Z każdą odpowiedzią rodzącą więcej pytań nie pozostało mi nic, tylko wtrącić się i poruszyć ten jeden fundamentalny temat, który ktoś musiał w końcu poruszyć.",
"13573": "<Skoro tak, to już po wszystkim, Meursault, czy zdołasz nam powiedzieć...>",
"13574": "<Dokładnie gdzie jesteśmy?>",
"13575": "12 ciał należących do ciebie i pozostałych Grzeszników znajdują się najpewniej wewnątrz grupowej Suicide Vending Machine, z której skorzystaliście.",
"13576": "Czyli... nasze umysły zostały przeniesione tutaj...",
"13577": "I to jest wirtualna przestrzeń zamieszkana przez umysły skazanych na Karę Sisyphe?",
"13578": "Sisyphe...",
"13579": "<Tak, wiem, że jesteśmy w Grand Magasin Sisyphe i tak, to dom towarowy. Ale o co pytam, to...>",
"13580": "<Gdzie w N Corp. stoi ten budynek? I co wszyscy ci ludzie tu w ogóle robią?>",
"13581": "Co możemy zrobić, by stąd wyjść?",
"13582": "Salwa pytań nie ustawała, lecz Meursault trwał ze wzrokiem skupionym na mnie, nie poruszając choćby brwią.",
"13583": "Pytań jest niemało, więc udzielę odpowiedzi pojedynczo.",
"13584": "Punkt pierwszy: To nie jest budynek skonstruowany fizycznie, Kierowniku.",
"13585": "<Nie skonstruowany fizycznie...?>",
"13586": "Moje ciało leży obecnie nieprzytomne w kadzi w Wieży Sisyphe, gdzieś w N Corp.",
"13587": "Jasne. Więc dlatego zrobili z tamtego niepokojącego przeżycia przejście prowadzące tutaj...",
"13588": "Przechodzę dalej, Kierowniku.",
"13589": "Punkt drugi: Każda osoba wchodząca do Grand Magasin Sisyphe otrzymuje miano „klienta”, który będzie czynił jedno z dwojga—produkuje ubrania, albo je konsumuje.",
"13590": "No to chyba wszystko, co wcześniej widzieliśmy, też się liczy jako ubrania, co?",
"13591": "Ale przecież myślałam, że to miejsce ma być fabryką Konserwowych Doświadczeń. Więzienie cudzych umysłów w wirtualnej przestrzeni, by produkowały ubrania zamiast puszek—czyli po co w ogóle to wszystko?",
"13592": "To... nie jest pytanie łatwe do odpowiedzi.",
"13593": "... a jednak, przeżywszy dość ciężarów w naszej podróży, wiedzieliśmy aż nadto, że łatwiej to powiedzieć, niż wykonać.",
"13594": "Pytanie, jak i czemu istnieją ludzie, nie przyjmuje żadnej próby odkrycia ostatecznej odpowiedzi, a ponadto pytanie takie jest jałowe.",
"13595": "Pytania, czemu klienci Grand Magasin Sisyphe dążą do zakupienia i założenia ubrań, oraz czemu i przez jaki proces dom towarowy w ogóle zaistniał... są równie niezgłębne.",
"13596": "Sorry, czemu nagle robi się tak egzystencjalnie? Tylko pytałam, co ubrania i puszki mają ze sobą wspólnego...",
"13597": "Jest to trafne zestawienie o tyle, o ile oba pozostają bez odpowiedzi, a jednak przyjmowane przez ludzkie postrzeganie.",
"13598": "Co ty w ogóle—",
"13599": "No dobra, dość. Nie chcę dalej kręcić się w kółko nad bezsensownym belkotem. Jeszcze troszkę i oszaleję jak pozostali dziwolągi tutaj.",
"13600": "Więc podsumujmy: to miejsce wygląda realnie, ale to wirtualna przestrzeń, gdzie istnieją tylko nasze umysły—jak mózgi w kadzi. Nasze ciała urządzają sobie najmilszą piżamę party w tej Suicide Vending Machine. Miejscowi to sami dziwaki. Koniec. Wszystko wyjaśnione.",
"13601": "Tym bardziej nasz plan jest prosty: uratować Meura—zrobione—znaleźć go całego—jest—podjarać Złotą Gałąź z dachu i wyrwać się stąd. Wszyscy za?",
"13603": "Punkt trzeci:",
"13604": "<Nie, proszę...>",
"13605": "Nie istnieje metoda, przy której jednostka, która weszła do Sisyphe...",
"13606": "... mogłaby obecnie wyjść i powrócić do świata zewnętrznego.",
"13607": "Meursault wyłożył każde ciężkie słowo tego katastrofalnego wyroku bez cienia wahania.",
"13608": "<... Naprawdę nie da się nawet spróbować? Żadnych Tylnych Drzwi gdzieś tam...? Może pokonać strażnika i wyjść...?>",
"13609": "Choć przybiera cechy budynku, to przestrzeń symboliczna, Kierowniku.",
"13610": "Nie ma wejścia ani wyjścia w konwencjonalnym rozumieniu.",
"13611": "Stosownie, nawet gdybyśmy przeszli przez jakiś pozorny korytarz prowadzący do „wyjścia”, byłby to tylko „reprezentatywny” gest—nieskutkujący naszym faktycznym odejściem.",
"13612": "Wiesz, jest tylko gorzej, gdy tak rzeczowo wygłaszasz taką okropną konkluzję...",
"13613": "Nie mówiłem rzeczowo. Mówiłem rzecz oczywistą.",
"13614": "Ale skoro nikt kto wchodzi nigdy nie wychodzi, jak ktokolwiek mógł się dowiedzieć i powiedzieć ci—*wzdycha* nieważne. Rodya ma rację. Kręcimy się w kółko.",
"13615": "Tak czy siak, wszystko sprowadza się do tego, że musimy odzyskać Złotą Gałąź, prawda? Chociaż nie ma „prawdziwego” wyjścia, które moglibyśmy znaleźć.",
"13616": "Zastanawiałam się przez chwilę, czy rozsądnie będzie wskazać, że statek był wyposażony w śledzik koordynatów, który powiedziałby nam, gdzie jesteśmy, ale postanowiłam ugryźć mój przysłowiowy język. Rzeczowe prawdy nie zawsze pomagają.",
"13617": "Wirtualne czy nie, jako Kierownik zespołu mogłem powiedzieć tylko jedno.",
"13618": "<To ruszajmy dalej. Powinny być schody albo coś innego, co zawiedzie nas na następne piętro.>",
"13619": "<To znaczy, że... nie ma dla nas żadnego wyjścia w ogóle?>",
"13620": "Dante, czy nie możesz nie ściągać na nas nieszczęść...?",
"13621": "Ty i pozostali weszliście tu środkami, których nie sposób nazwać konwencjonalnymi, Kierowniku. W waszym przypadku wyjście może istnieć.",
"13622": "Jednak ta możliwość nie gwarantuje, że i mnie można będzie usunąć z tego miejsca.",
"13623": "To miejsce jest zarezerwowane dla kryminalistów skazanych na Karę Sisyphe. Mieszkańcy, którzy nie złamali praw N Corp., nie mogą tu przybyć zwykłymi środkami.",
"13624": "To skąd wiesz o tym tyle?",
"13625": "... Nabyłem tę wiedzę, pracując dla N Corp.",
"13626": "Trudno było wyobrazić sobie Meursaulta w bezczynnej rozmowie z innymi ludźmi, z kubkiem w dłoniach.",
"13627": "No i całe szczęście. Dostano mnie tu po skazaniu na Karę Sisyphe, ale nikt nie chciał mi nic wyjaśnić! Wszyscy mówią zagadkami i bzdurami, gdy chodzi o to miejsce—i mam na myśli także ludzi <i>na zewnątrz</i>. Ci tutaj? To oni jeszcze złoszczą i narzekają, że nie mam zmysłu wspólnego!",
"13628": "Whoa. Jak się domyśliłeś?",
"13629": "... No, to oczywiste. Czemu inaczej dawano by ci Karę Sisyphe?",
"13630": "Wow. Brzmisz dokładnie jak ten prokurator z mojego procesu!",
"13631": "Wszyscy w sądzie tak mnie skrytykowali, gdy tylko zaczął się proces. Mówili coś o tym, jak sieję zamęt i niepokój wśród mieszkańców N Corp., rozpowszechniając takie produkty...",
"13632": "Co dokładnie produkowałeś?",
"13633": "Podróbki Konserwowego Doświadczenia. Ach, to ja zaprojektowałem etykietę, tak w ogóle—od małego jestem w sobie artystą. Laura odpowiadała za zawartość. Prosta sprawa. Potrzebujesz tylko trochę mąki, pyłu kredowego i szczypty mleka w proszku. Ostrożnie trzeba z proporcjami składników.",
"13634": "Podróbki Konserwowego Doświadczenia...? To istnieje?",
"13635": "Co? Czemu by nie? No wiesz, trzeba tylko, żeby <i>wyglądało</i> tak samo. Wierz mi, w Zaułkach mnóstwo ludzi żyje z produkcji podróbek Konserwowych Doświadczeń. Ludzie nie mogą się nacieszyć niczym z napisem „doświadczenie”, tak czy siak.",
"13636": "Tak czy siak, to mój pierwszy raz z Karą Sisyphe. Może wypuszczą mnie wcześniej, jeśli wpłacę kaucję. Bernard powiedział, że spróbuje uzbierać kasę ze sprzedaży podróbek puszek.",
"13637": "No dobrze... A co się stało z twoją twarzą...? Skrzywdzili cię czy coś?",
"13638": "I wiesz co, jeden nawet zapytał, czy może użyć mnie jako materiału. To chyba jakiś żargon, którego tu używają.",
"13639": "Oh, to z pożaru, który wybuchł w sierocińcu, w którym wyrosłem. Nie załatwiłem na czas porządnej pomocy, bo byłem ulicznym szkrabem i tak dalej, i... no wiesz. Bernard ma gorzej—została mu wieczna kulawizna. Laura gorzej niż gorzej: dym zedł jej płuca, więc nie może biegać zbyt długo. Możesz się pożegnać z pracą w Gnieździe z takimi bliznami, co nie?",
"13640": "Ale hej, przynajmniej to całkiem szykowne więzienie. A nie widziałem ani nie słyszałem o więzieniu, gdzie pozwalają ci się kręcić, nie zamykając w celi.",
"13641": "Ten facet...",
"13642": "Nie ma pojęcia, co się dzieje. Tak jak my chwilę wcześniej...",
"13643": "Nie wiem, ja... trochę mi go szkoda...",
"13644": "I, eee... on jest też trochę nerwiczny, przeskakuje z tematu na temat.",
"13645": "Swoją drogą... Jeśli to więzienie, to gdzie są strażnicy...? Czy więzienia nie powinny mieć naczelnika albo czegoś?",
"13646": "Kto wie...",
"13647": "Oh, i... Nie wiesz przypadkiem, jak się dostać na górę? Może gdzieś tam, na wyższych piętrach, jest budka telefoniczna albo coś. Muszę zadzwonić do znajomych.",
"13648": "My też szukamy drogi na górę.",
"13649": "Oh, rozumiem... Okej. Dam znać, jeśli uda mi się jakąś znaleźć.",
"13650": "<Jupi, to reakcja kogoś, kto właśnie przybył ze świata zewnętrznego.>",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
rp = [r for r in scope if r["fam"] == "RPGSystem"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in rp:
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
    sys.exit(f"MISMATCH: missing={missing[:12]} extra={extra[:12]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|<b>|</b>|\{\w+\}|\[\d+\]|%|「|」', s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if v.count("■") != en_by_seq[k].count("■"):
        sys.exit(f"censor count mismatch {k}: EN={en_by_seq[k].count('■')} PL={v.count('■')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_88.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
