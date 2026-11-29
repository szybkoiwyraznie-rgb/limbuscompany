# -*- coding: utf-8 -*-
# fala4 parts_55: Announcer 5332-5427 (tl_input_55; Gebura_39 5332-5337, Gnome_23 5338-5366,
# Gregor_2 5367-5395, Heathcliff_14 5396-5424, Hod_18 5425-5427).
# Kanon: Tiphereth/Rabbits/Cathy EN 1:1; „Pani Angela"; Zegarogłowy (Clockhead); Rozpad
# (Meltdown), Tłumienie Qliphoth, Próba (Ordeal), Południe Violet; Gregor germanizmy 1:1
# (Sehr gut, dumm gelaufen, Verdammt, Tango down 1:1); Gnome sufiks „-um" (KR 움/우움);
# Manager→Kierownik (E-031); Gnome/Gregory wielogłos = „- " per linia (EN).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_55.json"
LO, HI = 5332, 5427

RAW = {
"5332": '''Gdy sytuacja będzie pod kontrolą, zapytajcie Tiphereth, czy to nagrano.
To powinno wystarczyć jako dowód nawet dla Pani Angeli, że do tej roboty nie potrzebujemy współpracy Rabbitów.''',
"5333": "... Nie ma potrzeby zatrzymywać się w tym miejscu. Możemy jeszcze walczyć.",
"5334": '''Zamknijcie się! Powiedziałam, że mogę jeszcze walczyć!
Cholera... czemu to przeklęte ciało nie rusza się tak, jak chcę... dlaczego!''',
"5335": "Ochłoń. Tak czy inaczej jesteś martwy — prędzej więc wbijcie temu draniowi w twarz choć jeden cios, choć jedną kulę.",
"5336": '''Żadnego tchórzowania. Anomalie mają tajemnicze moce, ale to samo dotyczy sprzętu E.G.O, wyciśniętego z nich.
Huśtajcie nimi bez żenady — aż usłyszycie zawodzenie i wrzaski tych potworów.''',
"5337": '''Umrzesz tutaj, a wasze rzeczy — ostatnie słowa, testamenty, dorobek, wszystko — polecą prosto na hałdę śmieci. Choćby butelki z noszkiem czy kocyki...
Więc jeśli nie chcecie umrzeć, zabijcie tego potwora! Wbijcie w niego nóż na mak!''',
"5338": '''„- Właśnie drgnął-um!
„- Wbijajcie dokładnie tam, gdzie boli-um!''',
"5339": '''„- Warsztatowa zręczność robi wrażenie-um!
„- Czy w wolnych chwilach tylko ćwiczycie robótki ręczne-um?''',
"5340": '''„- Jeszcze odrobinę siły-um!
„- No właśnie-um! Pomyślcie, jak ucieszą się przyjaciele, gdy otworzą podarunki-um!
„- Niech radość przetrwa dłużej niż ból-um!''',
"5341": '''„- Przestańcie filutrować-um!
„- Ogarnijcie się-um! Niech tylko dyrektor Dodoru to zobaczy-um!''',
"5342": '''„- Um!!! To chyba był sojusznik-um?
„- Um, um! Teraz już samo zwłoko-um!''',
"5343": '''„- Czy tylko mi się wydaje, czy wszyscy pracują prędzej-um?
„- Dobre materiały dodają zapędu-um!''',
"5344": '''„- Um? Co się z wami dzieje-um?
„- Skąd mam wiedzieć-um. Zapomnieliście masek gazowych przy sypkim proszku nasennym-um?''',
"5345": '''„- Um!!! Mnóstwo materiału-um!
„- Gdzie-um? Gdzie on jest-um!?
„- Tam-um! Narzędzia w łapy i w biega-um!''',
"5346": '''„- Uum! Można z tego zrobić łopy podarunków-um!
„- Um, um! Co za dzień radości i krzątaniny-um!''',
"5347": '''„- A-alarm-um! Alarm-um!
„- Surowiec zaraz się zepsuje-um! Nie zrobimy z niego podarunków-um!
„- Cisza-um! Przestańcie krzyczeć i prędzej pomagajcie-um!''',
"5348": '''„- Co to za fuszerek z pakowaniem podarunków-um!
„- Damy znać dyrektorowi Dodoru-um!''',
"5349": '''„- A...! Wzięliście nie to narzędzie-um!
„- Uum! Weźcie inne-um!''',
"5350": '''„- Alez-um? Co tu się wyprawia-um?
„- Zróbmy sobie przerwkę i wróćmy, gdy ucichnie-um!''',
"5351": '''„- Surowiec tam, ale jak zleżał-um!
„- Um! Obcinać, natychmiast-um!''',
"5352": '''„- Wygląda na skończone obcinanie-um!
„- No to prędko do następnych-um!''',
"5353": '''„- Um, um! Dobra robota-um!
„- To jest dopiero zgrabne cięcie-um!''',
"5354": '''„- Z awanturujących się surowców wychodzą najlepsze podarunki-um!
„- Ściśle to prawda-um!''',
"5355": '''„- Um! Proszek nasenny sypie się ładnie-um!
„- Rzadkie, lekkie ciałko prosto w zabawkową formę-um!''',
"5356": '''„- Coś tu osobliwie pachnie-um!
„- Przypomina, jak dyrektor fabryki wpada w szał-um...
„- Wtedy trzeba uciekać-um!!!''',
"5357": '''„- Um? Ktoś inny słyszał ten dziwny dźwięk-um?
„- Uum!? Patrzcie tam-um!
„- Zaraz stanie się coś złego-um!''',
"5358": '''„- Um!
„- Uum!
„- Uuuum!''',
"5359": '''„- Można już zaciągać-um!
„- Prędko, prędko, przenoście-um!''',
"5360": '''„- Jeden-um, dwa-um, trzy-um, uuuum!!
„- O gromy-um!''',
"5361": '''„- Um!?
„- Uuum!?
„- Uuuuuuum!!!''',
"5362": '''„- Gwu! Obcinanie materiału już aż tam-um?
„- Może dziś zwolnimy z fabryki wcześniej-um!''',
"5363": '''„- Um?
„- Um?
„- Um?''',
"5364": '''„- Co ty wyprawiasz-um! Bierzcie się prosto-um!
„- Niech surowiec was nie zje-um!''',
"5365": '''„- Czemu wszyscy tak opadnięci-um!?
„- Cóż, gnaty grindujemy już całkiem długo bez przerwy-um...''',
"5366": '''„- Ból pleców się wytrzymuje-um! Żadnego filutrowania-um!
„- Odpoczynek się robi po pracy-um!''',
"5367": "Sehr gut, to była rozsądna strategia. Naciskajmy dalej.",
"5368": "Trafiony cios był skuteczny. Dobrze, trzymajcie fokus.",
"5369": "Rzuty idą po naszej myśli. Skończmy to prędko.",
"5370": "Kłopot, nasza formacja się rozsypała. Wypadałoby przegrupować.",
"5371": "Ranny wypadł z szyku. Ugh... Samo patrzenie boli... Kierowniku Brachu!",
"5372": "Morale podskoczyło. Pora pokazać przeciwnikom, na nas stać?",
"5373": "Nasi kumple wyglądają na zakwaszone. Hej, czy utrzymywanie ich w kondycji to nie robota Kierownika?",
"5374": "Dam z siebie wszystko. ...Kto to powiedział, że nie będzie słuchał robaka?",
"5375": "Nie wiem, czy moje dopingowanie pomaga... ale spróbuję, co tam.",
"5376": "...Zły przeczucie. Decyzje podjęte w tym miejscu mogą mieć duże znaczenie.",
"5377": "Nie najlepszy wybór. No cóż... ochłońmy z głowami i spróbujmy jeszcze raz.",
"5378": "Ups... To nie było zbyt dobre. No, dumm gelaufen. Przetrwamy, o ile nie podłożymy broni.",
"5379": "...Wiesz, że przy tym tempie posmakujemy ziemi, prawda?",
"5380": "Zadali im porządnie. Zbierzmy ten rozpęd i przebijmy ich szeregi.",
"5381": "Świetnie, udało się jedna część. Nie dajcie mu ani cala na odbudowę.",
"5382": "Jedna z części pękła. Gładki to był cios.",
"5383": "Dostali dopalacze...? Wrogom chyba przybyło sił.",
"5384": "Morale się im podłamało. Teraz nasza szansa, by ich zbić w konfiturę.",
"5385": "Wygląda, że wrogowie szykują jakąś osobliwą taktykę. Zobaczmy, co wykombinują.",
"5386": "Oni jakoś dziwnie się kręcą? Jak tracimy fokus, to zaraz nas złapią.",
"5387": "Achm... Gregor melduje. Ahh... Ahhh... Można najpierw odchrząknąć?",
"5388": "Tango down— hopla, stare nawyki... Wróg zlikwidowany. Dobrze.",
"5389": "Teraz najlepsza pora na natarcie. Zwycięstwo na wyciągnięcie ręki. Medali mi, jednak, nie dawać.",
"5390": "Tylko trzymajcie ten rytm. Ta bitwa zapięta w worek.",
"5391": "Whew, to była porządna robota. Jak wrócimy, postawię im piwo.",
"5392": "Wygląda, że jeden z naszych dostał mocno w kość. Dajcie radę wytrzymać?",
"5393": "Verdammt... Hej, wszystko w porządku?",
"5394": "Wyglądają teraz mocno wyeksploatowani. Macie jakiś plan awaryjny?",
"5395": "Wyglądacie, jakby was przygwożdżono. Pewni, że jesteście w porządku?",
"5396": "O! To było z głową, co? Przypomina łby, których naszykałem w czasach Syndykatu.",
"5397": "Przemoc naprawdę jest najlepszym rozwiązaniem, nieprawdaż? Opatrzcie mu tyłek!",
"5398": "Prawda. Co mówiłem? Wygrywa ten, kto stanie ostatni. Słuchajcie. Nie myślcie o tym, ile to zaboli... myślcie o tym, co zróbcie, gdy ten łobuz padnie. To dodaje sił.",
"5399": "Piekielna głupota... Mówiłem, żebyście się odsunęli, co? Hej, ktoś! Przyciągnijcie uwagę wroga, aż ten podniesie się z kolan.",
"5400": "Powodzenia z nakręcaniem zegara przy tamtym... wygląda na to, że będzie bolało. Hej, może jest sposób, by umierać w sposób mniej bolesny dla Zegarogłowego?",
"5401": "O, rozpierają was kacowe pięści? Coś śmiesznego zobaczyliście?",
"5402": "Czemu te wszystkie miny? No uśmiech! Co, ktoś umarł czy co?",
"5403": "Ee... To znaczy. Ee, achm. Powodzenia, stary.",
"5404": "Idźcie tam i zróbcie wszystko, co możecie! Pewnie powalicie ich wszystkich jednym ciosem!",
"5405": "Jedna drobna wpadka i pójdziecie do spodu. Przemyślcie to porządnie, zanim ruszycie.",
"5406": "To było... Hm. Nie zmuszajcie mnie, bym nazywał to głupotą.",
"5407": "To ee... to nie było zbyt skuteczne, co? Znaczy, nie całkiem na marne, ale... no cóż. W końcu się przebijecie.",
"5408": "Hah, jaki burdel... Możecie próbować dalej, ale później, przy nakręcaniu zegara, tylko bardziej zaboli.",
"5409": "Patrzcie na nich, roztrzęsieni są! Tamten wygląda na szczególnie ogłuszonego... rozsmarujcie mu łeb!",
"5410": "Niiiice~ Połamaliście mu nogę. Teraz już nie ucieknie z tej bójki!",
"5411": "Rozbiliście część, która od dawna mi się wbijała w nerwy. To nasza szansa! Chłopaki, dziewczyny! Brać ich!",
"5412": "Czemu ten cały hałas u nich? Zły przeczucie mam...",
"5413": "Hej, oni wszyscy wyglądają, jakby ich piekło po wódce!",
"5414": "Ja mam nos do takich rzeczy, co? Wyraźnie coś szykują, ale nie mam pojęcia, co. Pomnę głowami, to wasza robota.",
"5415": "Hej! Popatrzcie na tego gnoja! Znowu coś kombinuje... Prędko, w ukrycie!",
"5416": "Co mam powiedzieć Cathy, gdy ją w końcu zobaczę...? A, nagrywanie już się zaczęło? Achm. Nie przywykłem do tej mikrofonowej roboty... ale próbujmy.",
"5417": "Jeden leży. Ubijać tak dalej, a w końcu tylko my pozostaniemy na nogach. To jest dopiero porządna bitwa, co?",
"5418": "Zrobiłeś to... całkiem sam? Naucz mnie też tego.",
"5419": "Piękne...? To był dopiero cios! Rozłożyliście ich na łopatki!",
"5420": "Heh, to kosztowało ich rękę i nogę... co teraz? Hej, to był piekielnie dobry cios, tak przy okazji!",
"5421": "Uwaga! Ah... to wyglądało na bolesne. Wszystko gra, stary?",
"5422": "Wypadałoby to obejrzeć, zanim znowu się rzucimy. Wiem, że mam zapędy, ale to wyglądało źle nawet w moich oczach. Chwila na oddech.",
"5423": "Haah... To nie pierwszy taki smutny widok. Zakrwawieni, kołyszący się na krawędzi śmierci... Lecz ucieczka wyglądałaby po troszkę tchórzliwie, co?",
"5424": "W tym tempie wszyscy polegniecie... No cóż, Zegarogłowy tu jest, by was przywracać, więc niech to was nie powstrzymuje! Naciskać, dobrze?",
"5425": "Kierowniku, wskaźnik Rozpadu Qliphoth rośnie. W tym tempie Próba pojawi się o każdej chwili!",
"5426": "Kierowniku, został już jeden pasek wskaźnika Rozpadu Qliphoth! Przygotujcie się na Południe Violet!",
"5427": "Tarcza Interwencji Fizycznej ochroniła pracowników. Ogromna ulga, że zdołaliśmy przywrócić Regenerator.",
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
print(f"parts_55.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
