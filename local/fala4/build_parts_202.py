# -*- coding: utf-8 -*-
# fala4 parts_202: EGOvoice 6956-7050. HongLu_6 korozja/Youngji; Ishmael_8 (Ahab/Lake/groza); Meursault_5 (Slot 2/yiwei/lune).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_202.json"
LO, HI = 6956, 7050

RAW = {
"6956": "Przyjmę na siebie ciężar twojego smutku...",
"6957": "I zwiążę go tymi wytartymi przysięgami...",
"6958": "Niech osiądzie w najgłębszych otchłaniach serca...",
"6959": "Stęp w stęp, cłup… cłup…",
"6960": "Nic nie mówi… że muszę się tam znajdować… Heheh.",
"6961": "Mewy... Nie przestają krzyczeć i wrzeszczeć...!",
"6962": "Brud gniazduje we mnie... by mógł się odradzać jako coś użytecznego.",
"6963": "Płacz ze mną... Płaćmy, aż nasze ciała pękną.",
"6964": '''Hahah! Mam cię~! Tak dzieje się, gdy
nie znasz swojego miejsca i uciekasz, zbiegu.''',
"6965": '''Niebiosa przemówiły: to splamione, plugawe ciało nie ma nieba, ku któremu mogłoby wzlecieć…
O, wszystkie złośliwe rzeczy tego świata, trwajcie tu ze mną na wieczność!''',
"6966": "Jeden oddech zwala błękitne niebo;",
"6967": "Zlany w jedno pogłos rozdzwoni dzwony zmierzchu!",
"6968": '''Nie! Nie, nie! Trzymaj się ode mnie z daleka!
Nie wyciągaj do mnie ręki!!''',
"6969": '''Przysięgi, których nie dotrzymano... i wytarta duma...
Niech wszystkie skwierkną i zbledną.''',
"6970": "Ten drań… na pewno jeszcze żyje.",
"6971": "Taka będzie moja własna droga…",
"6972": "Zanim rozkosz połknie mnie w całości…",
"6973": "Choć nie zdołam cię poprowadzić… mogę zaoferować ciepły uścisk.",
"6974": "Chodź… Tędy!",
"6975": '''Wszyscy na pokład, pełną naprzód, ku migającym światłom.
Fale... zmiotą wszystko, co stanie nam na drodze.''',
"6976": "Bardzo dobrze. Siedź spokojnie i bądź potulny. Mięso z bliznami nie jest... smaczne.",
"6977": "Na rozkaz mojego pana... oczyszczę cię z tego miejsca.",
"6978": '''Potwór? Co ty... Musisz mieć omamy czy coś.
Haah. ... Nikt tego nie widział, co?''',
"6979": '''Niezgłębiona Nieskończoność. Gdyby twoja wiara. Była umocniona.
Nie powinieneś był nosić w sercu tych głupich wątpliwości!''',
"6980": "Nie odwracaj wzroku, bo fale… porwą cię poza twój żywioł!",
"6981": "Hihii! Owinę to… i się nim upiję.",
"6982": "Widzisz? Moje wijące się zmagania — niech świat spłonie w kokonie płomieni razem ze mną…",
"6983": "Chyba tutaj… A, może tamtędy?",
"6984": "Do morza, do morza. Wszyscy na pokład, opuszczamy statek i zniżamy. W migoczące głębiny toniemy.",
"6985": '''T-ty podejrzewałeś mnie, prawda...?
Drań z takimi plugawymi myślami w głowie musi...!''',
"6986": "To sprzątanie nie ma końca... Ty! Przestań zaśmiecać cały dwór!",
"6987": "Ciekawość bywa groźna, wiesz... zbyt jej dużo, i ciemność pożre cię w całości!",
"6988": "Bez wątpliwości. Wyryj wiarę. Módl się w ciemności... Módl się z obsesją.",
"6989": "Wznieś się z długiej ciemności, rusz z torturowym koszmarem do twojego morza!",
"6990": "To będzie wyboista podróż. Wszyscy, trzymajcie się czegokolwiek!",
"6991": "Wyznaczaj własną drogę. Twój szlak. To moje życzenie.",
"6992": "Mnóstwo zacieśnia swój uchwyt…",
"6993": '''Choć spojrzenie mnóstwa zawsze zacieśnia swój uchwyt...
Ja chętnie—!''',
"6994": "Usuwanie celu zgodnie z procedurą.",
"6995": "Będę się za ciebie modlić, byś na pewno pękł.",
"6996": "…Stop. Nie uciekniesz.",
"6997": "Ten kaftan bezpieczeństwa... nie wystarcza w najmniejszym stopniu, by powstrzymać moją przemoc.",
"6998": "Ten prąd to wszystko, co mi zostało... Nie dam rady...!",
"6999": '''Rozkwitaj z krwi, o piękny kwiecie.
Chętnie uczynię cię swoim!''',
"7000": '''Zdjęto limit ciśnienia tłoka sprężania pary.
Obliczenie obserwowanego wektora czasu ukończone...
Przekształć Zgromadzoną Przeszłość; utrzymaj wartość momentu... Start.''',
"7001": "Skąpane w tęsknym blasku księżyca, rżnę twoje gardło i zabieram ostatni oddech!",
"7002": "Skąpane w tęsknym blasku księżyca, rżnę twoje gardło!",
"7003": "Zabieram ostatni oddech!",
"7004": '''Pojedynczy strzał.
Wycelowany w odbicie ciemnej nocy na lśniącej muszce,
kula... spotka spojrzenie innego.''',
"7005": '''Pojedynczy strzał.
Wycelowany w odbicie ciemnej nocy na lśniącej muszce,
kula...''',
"7006": "...spotka spojrzenie innego.",
"7007": "Przeszkody zostaną stłumione.",
"7008": "Ty bardziej niż ktokolwiek… nie masz mi przebaczyć.",
"7009": "Przebiję cię osobiście.",
"7010": "Głowa... zamienia się... w metal... mózg... gładki... Koniec, Początek. KONIEC, POCZĄTEK!",
"7011": '''Jeszcze, jeszcze! To nie ugasi tego parzącego pragnienia...
Przerwij tamy...! Wbij w nie korzenie!!!''',
"7012": '''Kompresuj. Kompresuj. Ignoruj cofanie pary... nie da się ignorować.
Przeszłość skorodowana. Pamięć skorodowana.
Użytkownik dotknięty cofaniem czasu, nngh...
Zrozumienie... niemożliwe...''',
"7013": "Śmierć!",
"7014": "En joue, wyceluj lufę w ludzką głowę.",
"7015": "Wyceluj kulę w plamę słońca...",
"7016": ".... i oddaj czysty strzał przez oślepiający blask.",
"7017": "Ta odyseja miała swój cel…",
"7018": "Jeśli tym celem jest zwycięstwo…",
"7019": "Karma znajdzie do ciebie drogę i osiadnie ci na głowie.",
"7020": "Nie potrzebuję... żadnej bezsensownej uwagi!",
"7021": "Upcham twoją daremną furię w tym worze na podarki... i ciskam ci ją prosto w twarz.",
"7022": "Jak nędznie... Czyż mam zająć się tym osobiście?",
"7023": "Nie odwracaj oczu ani na chwilę, byś nie utknął w wiecznym błądzeniu.",
"7024": "Naprawdę masz rację; to magiczna kula, która nigdy nie chybi.",
"7025": '''Moja kula niezmiennie leci w tym samym kierunku, jej trajektoria przeznaczona.
Nie ma przypadków.''',
"7026": '''Nie ma powrotu, skoro tak daleko zaszłam, wystrzeliwując tę kulę.
Nawet jeśli ta droga, którą idę, to nieuchronna ścieżka do piekieł.''',
"7027": '''Nie szukaj mojej łaski, bo jedynie spustoszenie czeka
tych, którzy stają mi na drodze.''',
"7028": '''Trwaj niezachwianie. Zamilcz wszystko, co stanie przed tobą.
Podążaj za horyzontem lądu.''',
"7029": '''Rozpaczające serce spłonęło na czarno, by już nie zblednąć.
Jedynie ścinający chłód wypełnia wnętrze.''',
"7030": '''Choć szukałam rozpaczy, trajektoria kuli...
...jest przesądzona!''',
"7031": "... No więc nie zaufałeś. Mówiłam, że wydam nożyczki!",
"7032": "Jeszcze tylko odrobinę…",
"7033": "Zamilknij… Tak, jakby cierpienia nigdy nie było…",
"7034": "Nie—odchodź od mnie tym razem...",
"7035": "Nawet płaczące, marudzące dzieci... dostały podarki...!",
"7036": "Ośmielasz się... podważać mój autorytet?!",
"7037": "Nie ma go tam... ani za żadnymi z tych drzwi... Mój szlak tkwi w cieniu... mój szlak jest...!",
"7038": "Wystrzelono kulę — magiczną kulę, która nigdy nie chybi.",
"7039": "Przyjmij ten los, bo lot tej kuli zawsze trafi celnie.",
"7040": '''Odkąd ta kula jest w moim posiadaniu,
ogarnia mnie skrajne poczucie wszechmocy.''',
"7041": "Ani sprawiedliwości, ani zła. Jedynie palec, który naciska spust.",
"7042": '''Trwaj niezmienna. Podążaj za horyzontem morza;
przepleć kulę przez wszystkie.''',
"7043": "Na końcu drogi zostanę sama w tym piekle.",
"7044": '''Choć może zabraknie mi woli, by iść naprzód...
...rozpędu kuli nie da się zatrzymać.''',
"7045": "Nożyczki biją kamień. Tichihi! To znaczy, że przegrywasz!",
"7046": "Nie mogłam odwrócić niczego…",
"7047": "Jeśli żarliwe płomienie mogą roztopić serce…",
"7048": "No cóż, nie mogę drżeć z zimna na wieki.",
"7049": "To dość lepkie... Nie unikniesz tego!",
"7050": "Zostaniesz stracony... tak jak zapisano.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ego = [r for r in entries if r["fam"] == "EGOvoice"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ego:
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
print(f"parts_202.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
