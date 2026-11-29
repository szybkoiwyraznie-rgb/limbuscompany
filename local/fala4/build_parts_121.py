# -*- coding: utf-8 -*-
# fala4 parts_121: RPGSystem 139 seq (18131–18270) — motka oddana, pragnienia skrzyżowane
# nici, Głos Przeznaczenia („Bądź szczery z sobą”), droga w dół pod nosami; kolej
# Needlekin (hasła przepuszczane), A.Y.B.D. → „czy jesteś ślepy, dureń”, Araya (pochwa),
# opiekunowie vs zakładnicy; Le Noir Kierownik Personelu (chevalier chwali się),
# Fałszywy Głos Rouge jako „nieczystość”; punkt kontroli tożsamości (Pwie: „Co to
# przynależność?”); Palette umiera (Złota Skóra z ciała), układ nożyczki Annette
# Alterationist ↔ Złota Żywica, ulubiony kolor siotry = błękit nieba; Putty,
# Gniezdo Motki puste, L'Incolore, „Im wyższe słońce, tym krótszy cień”.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_121.json"
LO, HI = 18131, 18270

RAW = {
"18131": "Co dokładnie się dzieje na zewnątrz? Klienci również nagle przestali odwiedzać...",
"18132": "Musicie przebijać te łzy na czas. Przytrzymanie ich zbyt długo może sprawić, że sprawy zrobią się złe.",
"18133": "Szukamy drogi na B3. Czy możecie dać nam jakąkolwiek informację, jak tam dotrzeć?",
"18134": "Pragnienie pociągnęło waszą nić tutaj.",
"18135": "Teraz... ogołoćcie własne pragnienia.",
"18136": "Nasze cele się zderzają, niestety. Chcemy... motki w twoim posiadaniu.",
"18137": "Ahh. Nasze pragnienia skrzyżowały nici. Jest tylko jedna droga, by dwa pragnienia leżały jako jedno.",
"18138": "Jedno pragnienie musi być połknięte, by inne mogło mieć miejsce.",
"18139": "Głos Przeznaczenia zawsze szepcze. „Bądź szczery z sobą. Ulegaj swoim pragnieniom.”",
"18140": "I tak, ogołoćmy nasze pragnienie najpierw. Wtedy pozwolicie nam usłyszeć o waszym.",
"18141": "... Przynajmniej bierzecie byka za rogi. Dobrze. Jakie są wasze żądania?",
"18142": "Więcej złotej nici... pełniejsze motki... dojrzałe złoto, tłuste od obietnicy.",
"18143": "Wszystko, co sączyłoby się i rozlewało z tamtego kokonu... gdy nasze palce się zacisnęły i wyżły go do susza...",
"18144": "Wiemy. Oh, wiemy, jakie piękno krwawiłoby z niego... Jak wspaniale karmiłoby narodziny wspaniałej tkaniny.",
"18145": "Głos Przeznaczenia uciął naszą starą powinność. Nie będziemy dłużej prząść dla innych pleców. Teraz nić ogrzeje naszą własną.",
"18146": "<Byli chciwi ostatnim razem też... lecz coś przekręciło pokrętło aż do końca. Czy to dlatego, że nie dostaliśmy Certyfikatu Autentyczności Noirów?>",
"18147": "... Zwiększona intensywność światła słonecznego może powodować ich zmienione zachowanie, Kierowniku.",
"18148": "Przynieśliście motkę.",
"18149": "Naprawdę to zrobiliście... Odmówiliście przyjęcia „zdrowego rozsądku” tylko dlatego, że wszyscy zwą go zdrowym rozsądkiem...",
"18150": "Szczerze, w połowie wątpiłam w was. Większość ludzi tutaj na piętrze podziemnym... nie zdoła oduczyć tego, czego ich nauczano zwą oczywistym.",
"18151": "Jeśli zrobię ubrania z tej nici... może moja siostra znajdzie swój głos i znów do mnie przemówi.",
"18152": "Teraz, czas dotrzymać waszej strony układu...",
"18153": "Spokojnie. Rzekłem, że to zrobię, i zrobię.",
"18154": "Droga w dół nie jest daleko. Była cały czas tuż pod waszymi nosami.",
"18155": "Teraz, no dalej... Zstępujcie.",
"18156": "Mam nadzieję, że zdołacie zrobić ubrania, których dzieciak chce.",
"18158": "... Tylkooo... kęs...",
"18159": "Tylkooo kęs, żuć między zębami... i znów, zdołam...",
"18160": "Needlekin gwarują poważnie.",
"18161": "Needlekin z przodu żąda przepuszczenia hasła! Czekać dalej.",
"18162": "Needlekin z przodu przodu żąda przepuszczenia hasła! Czekać dalej.",
"18163": "Na co czekacie?",
"18164": "Obcy z przodu pyta! Na co czekamy?",
"18165": "Obcy z przodu przodu pyta! Na co czekamy?",
"18166": "<…>",
"18167": "A.Y.B.D.?",
"18168": "Dlaczego paciorki...?",
"18169": "To znaczy „czy jesteś ślepy, dureń?”",
"18170": "Um, Ryōshū... Nie sądzę, że musisz uczyć Pwie tej, e, sztuki.",
"18171": "Pochwa dała słabe, przychylne kołysanie. Na moment, czułam, jakby Araya i ja wymieniali się spojrzeniem.",
"18172": "Nawet nie zdołacie odróżnić opiekunów od zakładników? Pozwólcie wyrwać te bezużyteczne gałki—myślę, że będzie wam dobrze bez nich.",
"18173": "Tamten byt przyniesie ruinę nie tylko nam, lecz całemu domowi towarowemu.",
"18174": "Nie zdołam pojąć, czemu ci, którzy nie są nawet z Rouge, maszerowaliby za głosem fałszywego boga.",
"18175": "Gdybyście podali nam ręce, mogliśmy wspólnie patrzeć, jak Grand Magasin rozkwita... Droga nieobrana. Naprawdę szkoda.",
"18176": "Tam oni są! Bezwstydne nędzniki eskortujące plód Fałszywego Głosu...!",
"18177": "... Ten knujący szczurek...!",
"18178": "Kierownik Personelu Le Noir",
"18179": "Więc to są sprawcy. Wasza służba jest odnotowana.",
"18180": "Wiedziałem to w mgnieniu, gdy ich zobaczyłem. Chwyciłbym ich za kołnierze i przeciągnął tu natychmiast, lecz tamten Fałszywy Głos, wierny dzikości Rouge, próbował rozedrzeć mnie bez litości!",
"18181": "A po wyczerpującej i heroicznej walce, odważnie trzymałem ich przypiętych tam, aż...",
"18182": "Dobra robota. Odtąd bierzemy to my.",
"18183": "Wy obcy jesteście głęboko ignoranccy. Niemniej, miłosierdzie jest wśród naszych cnót, więc zaoferujemy wam jedną ostatnią szansę.",
"18184": "Przekażcie Fałszywy Głos Rouge, a nazwiemy wasze postępowanie złym zakrętem i pozwolimy wam odejść bez szwanku.",
"18185": "... Chyba że Fałszywy Głos Rouge wziął was za zakładników? Nieczystość wykuta przez Le Rouge... byłaby więcej niż zdolna do takiego czynu.",
"18186": "Wycofajcie się. To piętro jest obecnie zastrzeżone.",
"18187": "Needlekin potrzebują nici! Needlekin potrzebują nici!",
"18188": "Trzeba czekańka-czekać, jeśli chcecie nici! Trzeba cichutko-cicho!",
"18189": "<Uh, kimże są ci ludzie...?>",
"18190": "Punkt kontroli tożsamości. Mamy informację, że są obcy, którzy dają schronienie bezbożnemu obrzydzeniu. Podajcie imię i przynależność.",
"18191": "Jestem Pwie! A moja przynal... Co to przynależność?",
"18192": "...! Brać ich!",
"18193": "... Trzymaj się blisko, Pwie.",
"18194": "Okej.",
"18195": "Zajęci-zajęci! Trzeba nakręcać nić dalej.",
"18196": "Needlekin nie zdołają odpoczywać! Nie zdołają odpoczywać w kolejce...",
"18197": "Zebrano Złotą Skórę z ciała Palette.",
"18198": "Zwłoki Kierownika Piętra B2F.",
"18199": "Zabierzmy Złotą Skórę od tej jednej.",
"18200": "Zebrano Złotą Skórę z Kierownika Piętra B2F.",
"18201": "No... Co was sprowadza z powrotem? Potrzebujecie innego koloru?",
"18202": "Potrzebujemy... Złotej Żywicy w twoim posiadaniu.",
"18203": "Nie da rady.",
"18204": "Potrzebujemy jej... tak czy siak.",
"18205": "... Zabierzecie ją siłą, prawda.",
"18206": "Ale... ufałam wam. Nawet otworzyłam wam drogę na dół.",
"18207": "... Żałuję złamania zaufania. Lecz wasza Złota Żywica jest esencjonalna dla naszej misji.",
"18208": "Obcy, którym nie zdoła ufać. Nigdy nie powinnałam wam otwierać drogi.",
"18209": "Walka jest nieunikniona w tym tempie, Executive Manager. Lecz jeśli to jest to, co wybieracie, nie zawaham się...",
"18210": "<... Czy faktycznie mamy cokolwiek, co moglibyśmy wymienić na nią?>",
"18211": "Jaki układ transakcji proponujecie, Kierowniku?",
"18212": "Znów w jednym kawałku. Przyszliście pożegnać się przed odejściem?",
"18213": "Oh, siostro. Mówiłam wam—to nie złodzieje. Oni nie przyszli wysysać mój materiał barw.",
"18214": "Siostro...",
"18215": "Wybacz... tak bardzo chciałam uszyć ci te ulubione ubrania...",
"18216": "Słyszę... płacz...",
"18217": "Zabierzcie im to... Muszę... zjeść to...",
"18218": "Będzie... takie, takie pyszne...",
"18219": "Kapryśne Needlekin",
"18220": "Cichutko-cicho! Nasz król się obudzi-obudzi!",
"18221": "Wielkogębe Needlekin",
"18222": "Nasz król zacznie kłutki-kłucia!",
"18223": "Chciwe Needlekin",
"18224": "Kłutki-kłucie jest pyszne-pysziutkie! A my wylizamy to cichutko-cicho!",
"18225": "Git-git! Wtedy dajmy królowi, czego chce!",
"18226": "Putty potyka się, wtedy prostuje jej kolana.",
"18227": "Siostro...!",
"18228": "Przestańcie. Czemu ją ranicie?",
"18229": "Jeśli czegoś chcecie, mówicie do mnie.",
"18230": "Czemu nas ranicie?",
"18231": "Putty podchodzi do nas grożąco.",
"18232": "Myślałam, że obcy ze Źródła... będą inni.",
"18233": ".......",
"18234": "Masz rację, siostro. Jeśli ci okrutni ludzie chcą nas ranić, wtedy możemy jedynie...",
"18235": "Myślałam, że wy... będziecie inni.",
"18236": "Nie potrzeba tego.",
"18237": "<Gdyby Palette chciała ubrania zrobione ze Złotej Tkaniny, poprosiłaby wcześniej o rękawicę Meursaulta lub Wriggleya.>",
"18238": "Odkąd opalanie się zajęło jej umysł, nigdy nie opuściła boku Złotej Żywicy, ale... ulubiony kolor siotry, to był... błękit nieba.",
"18239": "... Masz rację. Nie potrzebuję już Złotej Żywicy. Lecz tamte nożyczki... One są brakującym pociągnięciem.",
"18240": "Włożyliśmy stępione nożyczki w dłonie Palette i otrzymaliśmy Złotą Żywicę w zamian.",
"18241": "<Lecz wszystko, o co nas prosiła, to była motka...>",
"18242": "<Nożyczki. Zaoferujmy to, czego faktycznie potrzebuje, by zrobić ubrania.>",
"18243": "Jeśli dasz nam Złotą Żywicę, damy ci nożyczki, których zdołasz użyć, by zrobić ubrania, które chcesz.",
"18244": "Zaraz, siostro! Nożyczki? Jakie nożyczki?",
"18245": "Nożyczki Annette Alterationist... krawcowej, która uszyła wiele strojów dla Le Noir.",
"18246": "Annette Alterationist... Słyszałam Noirs klientów o niej mówić. Rzekną, że jej nożyczki zdołają obrócić każdą nić w najpiękniejszą tkaninę...",
"18247": "Ugh... Wciąż będę musiała odmówić... Nie zdołam zrobić Złotej Farby bez Złotej Żywicy.",
"18248": "Nie zrobisz żadnych ubrań dla swojej siostry bez nożyczek.",
"18249": "... (Przygwołtuje nas grożącym spojrzeniem.)",
"18250": "Czemu ją ranicie?",
"18251": "Z długim skrzypieniem, ramiona zaczynają opadać.",
"18252": "Każda z tamtych dłoni sięga w stronę, gdzie była Palette.",
"18253": "Poszarpane mięso prześwituje spod malutkiego strzępka tkaniny.",
"18254": "Zmiażdżone mięso prześwituje spod malutkiego strzępka tkaniny.",
"18255": "Wybuchło w bałagan barwy błękitu i mięsa. Trudno wyobrazić sobie, jak to mogło wyglądać przedtem.",
"18256": "Jaka różnica jest między łzami lanymi w bólu a łzami lanymi w smutku?",
"18257": "Co oddziela smutek od bólu?",
"18258": "Podniesienie tkaniny lekko odsłania mięso zmiażdżone na papkę, przylegające mokro do jej spodu.",
"18259": "Motki nici leżą porozrzucane wokoło.",
"18260": "Barwa podbarwiona czerwienią sączy się przez włosy zabarwione mnogością kolorów.",
"18261": "Wylewa się ciężkimi strumieniami, tak jak łzy, które przebiliśmy przedtem.",
"18262": "Jedynie cisza pozostaje w niegdyś zatłoczonym Gnieździe Motki.",
"18263": "Luźne nici strzępią się ze znoszonej motki, trzepocząc w powietrzu.",
"18264": "Ich ciało, skrzypiące w agonii, rozpadło się i runęło.",
"18265": "Nie ma niczego więcej do zebrania z tej jednej.",
"18266": "Już nabrano trochę tej farby.",
"18267": "Już zdrapano trochę tych trocin.",
"18268": "Kadź napełniona przejrzystym płynem. Myślę, że to L'Incolore, ale... wygląda, że minęło trochę czasu, odkąd ta partia była zrobiona.",
"18269": "Stara beczka. Jest coś napisanego na drugiej stronie...",
"18270": "[Im wyższe słońce, tym krótszy cień.]",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
reuse = json.loads((FALA / "en2pl.json").read_text(encoding="utf-8"))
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
if keys > set(expected.keys()):
    sys.exit(f"RAW zawiera seqy spoza zakresu: {sorted(keys - set(expected), key=int)[:12]}")

parts = {}
reused = 0
for k in sorted(expected, key=int):
    en = en_by_seq[k]
    if k in RAW:
        v = RAW[k]
    elif en in reuse:
        v = reuse[en]
        reused += 1
    else:
        sys.exit(f"BRAK tłumaczenia {k}: {en[:60]}")
    parts[k] = v.replace("\n", "\\n")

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
print(f"parts_121.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
