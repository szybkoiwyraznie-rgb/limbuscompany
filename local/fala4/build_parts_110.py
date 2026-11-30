# -*- coding: utf-8 -*-
# fala4 parts_110: RPGSystem 138 seq (16591–16730) — Olbrzymowie ci, którzy się boją;
# papier „Złota Tkanina i Gwóźdź”; misja Jednej Nogi do Noirów (Dwie Nogi, luksusowa
# etykieta, dress code); Flesh Lamp 16654 EN 1:1; doniczki (Xichun/Yihongyuan, Nicolina);
# floor-5-b: kurtyna, cnota (Kromer!), Głos Boga #7d7d7d (młot, Sisyphe), restauracja,
# Wriggley zjedzony przez Pwie, kokon/poczwarka.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_110.json"
LO, HI = 16591, 16730

RAW = {
"16591": "... „zwykli ludzie Miasta?” — to może była jej intencja. Ale pozwoliła słowom swoim ucichnąć, reszta myśli jej niewypowiedziana.",
"16592": "Słusznie. To jedna z odpowiedzialności przydzielonych Olbrzymom.",
"16593": "Wtedy, mówię—czy można by słusznie przyjąć, że rola Olbrzyma dana jest tym, którzy rozkoszują się cierpieniem innych?",
"16594": "Nie. Jest odwrotnie.",
"16595": "Odwrotnie?",
"16596": "Olbrzymowie to wszyscy...",
"16597": "... ci, którzy się boją.",
"16598": "Co?! Dostojny Kierowniku Esquire, gdziedże wróciłeś na to piętro? Przypadkiem nie być tu niedokończonej sprawy?",
"16599": "Hm, sądząc po zdezorientowanym tikaniu Dante... myślę, że oni po prostu skręcili gdzieś nie tam.",
"16600": "<... „Buty” były zapewne złym wyborem, wtedy. Wróćmy na B1 i spróbujmy eskalatora znowu.>",
"16602": "Wśród ciszy zauważyliśmy, że Happy Closet... zatrzymało się całkowicie. Tylko pozostałości plądrowania zostały.",
"16603": "Hong Lu nachylił się i podniósł mały kawałek papieru z tego, co zostało z tyłu.",
"16604": "Śmieć, o to chodzi! Nie mam mu użytku.",
"16605": "Hojnie rozstanę się z tym kawałkiem śmiecia, gdybyście chcieli go wziąć.",
"16606": "Ogłuszona, Don Quixote gapiła się pusto na pozostałości Closetu.",
"16607": "Jest coś napisane na papierze, Kierowniku. Może zawierać informację, która warta jest przeczytania.",
"16608": "<O-oh, no tak. Przeczytajmy, co mówi...>",
"16609": "Wszyscy zostaną obudzeni przez Złotą Tkaninę i Gwóźdź; tak też one uśpią wszystkich.",
"16610": "<Złota Tkanina i Gwóźdź, co...>",
"16611": "<Czyżby to była legendarna broń, którą wspomniała Jedna Noga...?>",
"16612": "To zdecydowanie możliwe.",
"16613": "<No, przyrzekliśmy ją informować, gdybyśmy natrafili na coś ważnego.>",
"16614": "Tak, taka ruina czeka tych, których hojność niepowściągnięta.",
"16615": "<... Tak.>",
"16616": "Oh witajcie, drodzy klienci.",
"16617": "Czy coś przykuwa wasze oko? Nie? Rozglądajcie się tak czy siak—coś może!",
"16618": "Um... zrezygnowałeś już ze sprzedawania siebie?",
"16619": "Z tak wieloma rzeczami odzianymi nade mnie, obawiam się, że mogłem stać się odrobinę nieprzystępnym cenowo.",
"16620": "Więc pomyślałem, że być może dobrze zrobię, sprzedając niektóre z tych bezużytecznych drobiazgów.",
"16621": "Ponieważ byliście <i>trochę</i> mi pomocni, zrobię wyjątek i sprzedam wam je bez narzutu.",
"16622": "Nie oczekujcie żadnych zniżek, oczywiście.",
"16623": "Napotkaliśmy ten przepis w Hali Mebli.",
"16624": "Całkowita ekskluzywność tamtego piętra czyni to tak, że nawet ja, Jedna Noga, nie mogę wchodzić swobodnie. Choć moje jedyne obuwie być piękności nieporównanej, reszta mojego stroju musi być na jego surowe standardy również.",
"16625": "T-to co my musimy zrobić?",
"16626": "Założyć coś bardziej... wyjątkowego, oczywiście. Może coś istotnie premium od luksusowej etykiety, przynajmniej.",
"16627": "<Luksusowa etykieta? Brzmi jak coś z Luxury Hall na drugim piętrze...>",
"16628": "Tamta Hala nie była w żadnym stanie otwarcia dla interesu.",
"16629": "Jedyne zadanie, jakie mam dla was w tej chwili, niscy plebejusze, to zanieść tę notatkę Noirom na niższe piętro.",
"16630": "Nie mówiąc, że to błaha misja, nie. Jesteście specjalnymi klientami niosącymi specjalny list od ilustrowanej i wyniosłej Jednej Nogi—wynik będzie równie wybitny, jestem pewien.",
"16631": "Jeśli to być tak wyniosłe, wtedy jak to, że drugie piętro—którego wyniosłość być, istotnie, poniżej czwartego piętra—trzymać większy prestiż niż czwartego piętra, gdzie ty rezydować?",
"16632": "Jedna Noga gapiła się na nas, bezradna. Widziałem wszelkie myśli i odpowiedzi i troski pędzące przez jej umysł za tymi oczami. Wtedy, po chwili, która czuła się jak wieczność...",
"16633": "<i>Po prostu tak jest, okej?!</i>",
"16634": "To jest... Huh. Nie do wiary, że coś tak cennego było w posiadaniu tych żałosnych Mebli.",
"16635": "Moja decyzja sprzymierzenia się z wami Dwiema Nogami wygląda coraz lepiej i lepiej.",
"16636": "Być może utrzymywanie pewnego stopnia łączności z pokornymi i deptanymi <i>jest</i> cnotą, żałosna jakkolwiek wasza chłopość by była.",
"16637": "<... Czy ona właśnie nazwała nas pokornymi i deptanymi?>",
"16638": "Zanieście to Noirom na niższe piętro.",
"16639": "<Zaraz, zanim pójdziemy... Możesz zapytać ją, czy wie, jak możemy dostać się na piąte piętro?>",
"16640": "Przepraszamy, jak dostajemy się na piąte piętro?",
"16641": "Piąte piętro...?",
"16642": "Jedynie ci wyniosłej szlachty mogą wejść na to piętro, Dwie Nogi. Najpierw musicie sprostać ich dress code'owi.",
"16643": "Rozglądajcie się do woli. Możecie znaleźć coś do waszego gusta.",
"16644": "Dziwnie tak, choć nigdy nie odzyskają odwagi, by wstać, wyglądają teraz na bardziej w pokoju...",
"16645": "To coś wywołało.\\nZaledwie sekundy po tym, jak położyłem ręce na czarnej kanapie, wyraźne szuranie Mebli zaczęło skradać się w naszą stronę z cieni.",
"16646": "Chyba nie powinienem był tego dotykać...\\nSłyszę Meble skradające się na jaw i taszczące w naszą stronę skądinąd.",
"16647": "Zcieram grubą warstwę kurzu, która osiadła na czarnej kanapie.\\nMebl wszystkie maści skrzypią do życia dokoła nas... i zaczynają skradać się w naszym kierunku.",
"16648": "Chyba ludzie jednak tu kupują...? Puste miejsca w ekspozycji rzucają mi się w oczy.",
"16649": "W odróżnieniu od posępnych czarnych butów, które widzieliśmy dotąd, te są bardziej ostentacyjne.",
"16650": "To nie jest najbardziej stosowne określenie dla butów, ale... Jest „baldachim” butów zwisający z sufitu.",
"16651": "Te buty wyglądają dość elaboratowo. Ale... one są przynajmniej w krainie tego, co można skategoryzować jako „normalne”.",
"16652": "Jeśli ta para butów zawiera Złotą Skórę, nie jest to oczywiste. Cena też wygląda porównawczo nisko.",
"16653": "Właśnie stało się jasne, jak zdołali osiągnąć taki błyszczący <i>czerwony</i> finish...",
"16654": "Flesh Lamp",
"16655": "To stojak na buty, przy którym Don Quixote niebezpiecznie blisko była nosiem go dźgać. Jego design jest dość podobny do Rocinante'a.",
"16656": "To nie wyglądają jak sztuczne rośliny... Może ktoś regularnie je podlewał?",
"16657": "To nieprawdopodobne, Kierowniku.",
"16658": "Mieszkańcy czwartego piętra woleliby dekorować się tym drobiazgiem niż trzymać go ukrytym.",
"16659": "<Wtedy... zabierzmy to ze sobą.>",
"16660": "Meursault podniósł 10 gałek ocznych.",
"16661": "Gleba jest sucha. To prawdopodobne, że ta roślina jest typem, który kwitnie na małej do żadnej wody— Mm.",
"16662": "Meursault podniósł coś.",
"16663": "<... Czemu ktokolwiek wsadziłby <i>to</i> do doniczki?>",
"16664": "Hoh? Czy ty nigdy nie składowałeś niczego wielkiej wagi wewnątrz doniczki, Dostojny Kierowniku Esquire?",
"16665": "<No...? A wy jak?>",
"16666": "Ja tak. Kiedy byliśmy młodzi, Xichun znajdowała ładne kamienie i płatki i obdarowywała mnie nimi. Trzymałem te ukryte w doniczkach na Yihongyuan.",
"16667": "Haha... Choć to nie być opowieść moja, wiem, że Nicolina zawsze chowała swój klucz w jednej z doniczek dekorujących frontowe bramy naszego zamku.",
"16668": "Częstokroć ganiłem ją za taką nieostrożność, że łotr mógł przyjść i porywać klucze dla własnego złego użytku... Niestety, klucz pozostał sekretny i bezpieczny aż do dnia, gdy rozebraliśmy zamek.",
"16669": "<Myślisz, że dlatego to tu ukryli...? Na przechowanie?>",
"16670": "Potknął się i upadł.",
"16671": "... Zrobiło się trochę ciemno.",
"16672": "Smutek poza rozumieniem sączy się spomiędzy czarnych nitek.",
"16673": "Prądy ciemnych, czarnych fal tka wokół naszych kostek, próbując zabrać nas w dal.",
"16674": "Uff... dotarliśmy tu, ale... hm. Nie potrafię powiedzieć, czy w ogóle zdołamy przejść przez wejście.",
"16675": "Wejście zdaje się zablokowane czymś zdecydowanie niezwykłym... Wiele wątpię, że siła brutalna nam posłuży.",
"16676": "tylko po to, by opuścić ją znów, potrząsając głową.",
"16677": "Pwie cicho przyłożyło dłoń do wejścia na piąte piętro,",
"16678": "... Nie możemy wejść do środka. I ty, i ja.",
"16679": "Nie mamy jeszcze... dosyć cnoty...",
"16680": "<„Cnota”...?>",
"16681": "Bingo. Ten mały chrupek po prostu waaay za mało ma cnoty... Wciąż ani trochę niewyrafinowany na takie snobistyczne miejsce jak to.",
"16682": "Kromer...!",
"16683": "Ich malutka dłoń wyciąga się w stronę kurtyny...",
"16684": "Kurtyna faluje łagodnie. Droga jest teraz otwarta.",
"16685": "<Myślę, że możemy teraz wejść do środka.>",
"16686": "Wtedy Pwie przepchnęło się obok innych i podeszło do kurtyny.",
"16688": "Tak rzekł Głos: zaiste, tu leży wróg nad wrogów, pole zasiewu chciwości i przesady, głodu i pragnienia. Jedynie pustka będzie istnieć na samym krańcu jego odrodzenia.",
"16689": "Z wielkim młotem w swoich dłoniach, olbrzymia postać powoli tupie ku nam—ku kokonowi Pwie.",
"16690": "Ucięło nam... Zepchnięci do rogu w jedyną chwilę, gdy dzieciak nie zdoła nawet biec...",
"16691": "Sądząc po Głosie teraz rozbrzmiewającym... on może czekał swojej godziny, aż młode Pwie padło w sen.",
"16692": "<color=#7d7d7d>Obcy Źródła powitali ciało i krew do pieśni. Tak też uczynili siebie świadkami wyczerpania.</color>",
"16693": "<color=#7d7d7d>Moje wierne dziecię, mój czempionie. Zmieć młotem swoim nascencję i podać ją śmierci, albowiem dobrze jest, by wszystkie narodziny kończyły się śmiercią. Dopiero wtedy stanieś wieczny pod imieniem Sisyphe.</color>",
"16694": "<Wspięliśmy się tak daleko... Miejmy nadzieję, nie zdołają gonić nas dalej.>",
"16695": "Zdaje się... wyłoniliśmy się na wierzchu stołu jadalnego. Mam nadzieję, nasze przybycie nie wtargnęło nadmiernie w ich posiłek...",
"16696": "No, nie jesteśmy dokładnie w pozycji, by strzec naszych manier stołowych. Przynajmniej teraz możemy w końcu złapać oddech...",
"16697": "<color=#7d7d7d>O dzieci, które nie znają szlachetności, mówię wam: każdy upadek stopy waszej przewierci gwóźdź; wznosisz się jakkolwiek, lecz los wasz będzie zatrzymywać się na każdym piętrze.</color>",
"16698": "No tak. Ja i moja gruba gęba...",
"16699": "Czemu twoja gęba jest gruba?",
"16700": "*huff* Powiem tylko tyle... czasami trzeba trzymać gębę na zamknięciu.",
"16701": "Położyłem ręce na kurtynie, a ona zaczęła falować, jakbym właśnie dotknął powierzchni wody.",
"16702": "... Czy to koniec?",
"16703": "Uff... Walka cały dzień naprawdę wyciąga. Czy mam rzec, że to mój umysł jest częścią jadącą na oparach? To przecież symulowany świat, w końcu...",
"16704": "<... Nie sądzę, by jakiekolwiek kolejne Le Noiry zdołały dotąd zajść.>",
"16705": "<Czy z Pwie wszystko okej...?>",
"16706": "Nieuszkodzone. I... zapewne obudzi się wkrótce.",
"16707": "Śnij słodko, Pwie.",
"16708": "Ja... wciąż ziewam.",
"16709": "Tak jak ty wcześniej... Tak jak ty teraz.",
"16710": "... Uczynimy tak.",
"16711": "Odłóż troski i śpij.",
"16712": "Chce mi się spać... Moje oczy czują się tak ciężkie...",
"16713": "... jakbym... zaraz miał zasnąć znowu...",
"16714": "Bitwa była żmudna istotnie. Nie ma krzywdy w skradzeniu krótkiego wytchnienia.",
"16715": "Może... nie będzie zanadto krótkie ostatecznie...",
"16716": "Bądź co bądź, jest dobrze.",
"16717": "<Tak... Powinniśmy też wziąć chwilę, by złapać oddech.>",
"16718": "Mam nadzieję, że ty wciąż tu będziesz...",
"16719": "... gdy się obudzę.",
"16720": "Warstwowe karmazynowe fałdy puchły i opadały jak jakiś ogromny organ oddychający we śnie...",
"16721": "Uff... Ubrania jednak czynią dzieciaka, co? No, to czy możemy teraz wejść do restauracji?",
"16722": "Hm... Twój głos jest miękki, a twoje ramiona zwisają nisko... Czy twój umysł jeszcze trwa przy Wriggleyu?",
"16723": "Wriggley? Oh... ten mały skrzeczek, który lewituje nad ramieniem Meursaulta i robi „scree” za każdym razem?",
"16724": "Co dokładnie stało się tam na dole...?",
"16725": "<Pwie... zjadło Wriggleya. A tak się o niego troszczyło...>",
"16726": "Z-zjadło go? Hm... To ma być normalne w dziwnej wspólnej sense tego miejsca? Czyż dzieciak nie kochał tej rzeczy na zabój?",
"16727": "Wtedy, podobnie jak kokon, który napotkaliśmy wcześniej... czerwona membrana zamknęła się nad dziecięciem.",
"16728": "Ono stało się kokonem...",
"16729": "Niektóre stworzenia... muszą zrzucić dawną postać przez metamorfozę, zanim dojrzeją. Motyle mojej ojczyzny zachowywały się tak.",
"16730": "Jak poczwarka, co...",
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
print(f"parts_110.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
