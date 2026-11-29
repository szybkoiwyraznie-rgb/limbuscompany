# -*- coding: utf-8 -*-
# fala4 parts_85: RPGSystem 136 seq (13091-13230) — floor-1-b: projektantka fem
# (Luxury Hall, Złota Skóra, loopwheeling EN 1:1, pus/rop), Dubois dołącza,
# giełda gałek ocznych, spadek zwłok, notatnik przesiąknięty krwią —
# półczytelne cytaty z notatnika EN 1:1 (13191-13196), Pwie EN 1:1, <b> token.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_85.json"
LO, HI = 13091, 13230

RAW = {
"13091": "My... właściwie próbujemy znaleźć drogę na górę.",
"13092": "Wyższe piętra...",
"13093": "Ah, przeczuwałam... Wy też bardziej interesujecie się markami Luxury, prawda?",
"13094": "Ale zapewniam, standard jakości i classique'owy powab moich projektów nie odstają tak daleko od tych marek Luxury...",
"13095": "Ha! Widzicie? Ktoś to rozumie.",
"13096": "Tak, rzecz jasna, powab marek Luxury jest niezaprzeczalny. Był czas, gdy nawet ja oddawałam się zbieraniu gałek ocznych jak opętana, wszystko dla szansy ujrzenia Luxury Hall...",
"13097": "Nie, my tylko...",
"13098": "Znam Rouge, która pracowała tu, zanim pozwolono jej dołączyć do Luxury Hall. Nie chcę czarować, ale obrzydza mi to, jak zatwierdzili kogoś, kto tak ewidentnie ustępuje mi w krojeniu wzorów i projektowaniu. A pomyśleć, że ten „Luxury designer” uczył się rzemiosła pod <i>moją</i> opieką, będąc zielonym czeladnikiem—wierzyście?",
"13099": "Aż... słuchajcie, tu robi się naprawdę śmiesznie...",
"13100": "... używała własnych zębów, by znaczyć każdy, każdy swój przedmiot dokładnie 76 śladami zębów wzdłuż dekoltów i rębów. Cokolwiek widzieli klienci, ogólny odbiór twierdził, że rzuca to „dekonstrukcyjną sylwetkę”, i praktycznie opróżniło to ich półki.",
"13101": "Eh, nie przypisałabym <i>tego</i> ich umiejętności, skoro ostatecznie wychodzi na flukę... Moje projekty są dużo wyrafinowsze od ichnich, o nieporównywalnej elegancji nie wspominając.",
"13102": "Ja też zasługuję na uznanie jako dom Luxury. Własna labelka couture! Ale co właściwie muszę zrobić, żeby—",
"13103": "... Oh, mam olśniewającą inspirację.",
"13104": "Czy nie przynieślibyście mi igły od eksponujących się Mannequinów?",
"13105": "Znajdźcie mi pokaźną, a postaram się, by was to opłaciło.",
"13106": "Komplement był kierowany do Kierownika.",
"13107": "<Hę... Chyba jestem tu całkiem „na czasie”, jak się mówi?>",
"13108": "Gratulacje, chyba...",
"13109": "Wyglądacie na posiadaczy szanownego oka do mody, więc może mogę służyć ekspercką radą co do zakupów...",
"13110": "Duszą naszej marki jest wyzwolenie—duszące wyzwolenie, ścisłe mówiąc. Przeszliście przez sklep Noirów, tak? Te wszystkie stalowe szpilki wbite w tkaninę to hipokrytyczna pantomima powściągnięcia—filozofia Le Rouge różni się u samych korzeni.",
"13111": "Gdybym mogła zwrócić waszą uwagę... tutaj, widzicie gładki, naturalny ustep materiału? Nie zobaczycie tego z żadnej innej techniki produkcji niż zębowa—tak, jest to dosłowne—technika loopwheeling. Skóra rozlewa się w dół, dopełniając sylwetki jednocześnie bezwysiłkowej i wzniosłej.",
"13112": "Ah! I grzechem byłoby nie wspomnieć, że włącza to 0.3 uncji Złotej Skóry wmieszanej w materiał. Po prostu poczuć to w dłoniach—ah, ma taki cudowny blask, że praktycznie lśni po powierzchni, czyż nie? <i>Czyż nie?</i>",
"13113": "T-tak...",
"13115": "Witajcie, drodzy klienci—",
"13116": "Ten Mannequin wydawał się twardszy od innych... Myślicie, że to przez tę złotą igłę?",
"13117": "Oh, to? Wystarczy po prostu zbudować swój Poziom Prestiżu. Przy obecnym poziomie, oczywiście, powinniście raczej rozpocząć podróż zakupów na dole, w Hali Odzieży Codziennej...",
"13118": "... Ale skoro byliście strasznie pomocni w moich modowych przedsięwzięciach, zrobię dla was wyjątek i pozwolę na zakupy z mojej marki.",
"13119": "Zapamiętajcie moje słowa: następnym razem, gdy się spotkamy... być może ujrzycie mnie w Luxury Hall, pokazującą moje dzieło—czy raczej siebie samą—w wzniosłej witrynie. Ahh... Cóż za rozkosz...",
"13120": "Popatrzcie na mnie, trać czas na gadanie, kiedy termin następnej kolekcji szybko nadchodzi... Wybaczcie, skończę wypuklanie szwu barkowego...",
"13121": "W międzyczasie śmiało przeglądajcie moją kolekcję projektanta! Żaden przedmiot nie jest wyłączony z zakupu...",
"13122": "Tak jak ostatnio, kobieta zaczęła nabijać wzór w swoją skórę.",
"13123": "Jeśli dam temu ładny wzór... tak jak tu... z łatwością stworzę poczucie trójwymiarowości. Tylko poczekajcie, aż zobaczycie materiał, który puchnie równo na całej powierzchni.",
"13124": "Ohh, nie mogę się doczekać, aż poczuję każdą dziurkę we wzorze wypełnioną miękkim, soczystym ropem! Skutkiem będzie tak gładki dotyk... Jak wam się to podoba? To wkomponuje się między arcydzieła Luxury Hall na wyższych piętrach, prawda? <i>prawda?</i>",
"13125": "T-tak, pewnie...",
"13126": "To wszystko, co macie do powiedzenia? Macie oko do piękna—użyjcie go! Doceniajcie to, co widzicie!",
"13127": "... 21 nakłuć wzdłuż osi poziomej i 21 wzdłuż pionowej, przecinających się w równych odstępach. To da największą gęstość.",
"13128": "Rzecz jasna... Hybrydowa konstrukcja procesu pikowania i wypuklanego projektu, uformowana w romby.",
"13129": "Tak czy inaczej, pomogliśmy ci, jak obiecano. Chyba czas, byś dotrzymała swojej strony układu i powiedziała nam, jak dostać się na górę.",
"13130": "No, masz swoją igłę. To... możesz wyjaśnić, czemu to twój klucz do dołączenia do marek Luxury?",
"13131": "To coś, co uderzyło mnie nagle. Czy moja marka potrzebuje mocnego dziedzictwa, by wejść w świat haute couture? Nie. Technicznej doskonałości? Wątpliwie nie. Rzadkich, wysokogatunkowych materiałów? Wcale nie... Byłam tak opętana spełnianiem tych arbitralnych warunków, że uwięziłam samą siebie w tej podniosłej szklanej słoiku lobby.",
"13132": "Tak, arcydzieło rozpoznawcze... Brakowało mi <i>tamtego</i> arcydzieła rozpoznawczego—rozumiecie, o co mi chodzi?—tej jednostkowej idei, która przechwyciłaby oko każdego klienta na samo zerknięcie...",
"13133": "Czy przynieśliście mi igłę?",
"13134": "Stos zwłok, który spadł w środku piętra, zdaje się pękł i rozpryskał aż tutaj.",
"13135": "Dajcie temu czas, a Kaki wyczyszczą to do czysta i zrobią nam przejście.",
"13136": "Oh, hej! Chyba mamy dość punktów Prestiżu, by przejść na następne piętro.",
"13137": "Wygląda, że tak. Ciekawe, czy to znaczy, że jesteśmy teraz VIP-ami Sisyphe albo coś?",
"13138": "Oh, cześć znowu! Znalazłem schody ruchome, ale nie ruszają się.",
"13139": "Serio? To dziwne, czemu by nie...",
"13140": "Zaraz, ruszają się, skoro tu jesteście! Musieliście znaleźć sposób, by odblokować sobie drogę na wyższe piętro!",
"13141": "No, poszliśmy na małe zakupy... trochę brudnej roboty... jeszcze trochę brudnej roboty...",
"13142": "Mogę iść z wami? Obiecuję, że oddam wam przysługę, jak tylko znajdę sposób, by samemu zarobić trochę pieniędzy.",
"13143": "Nie widzę, gdzie szkoda... Wskakuj, nie?",
"13144": "W końcu mogę wejść na górę, dzięki wam! Nie zapomnę, co dla mnie zrobiliście.",
"13145": "Tam... Może po tamtej stronie da się więcej zebrać...? Szlag, zajęłam złe miejsce!",
"13146": "To miejsce jest moje. Odpierdolcie!",
"13147": "Whoa, ale cińska, co? No dobrze, dobrze~ ustępujemy~",
"13148": "Hej! Odegnij stopę. Czy nie stanęłaś przed chwilą na gałce ocznej?!",
"13149": "... Uh, czy to do mnie mówisz?",
"13150": "Czy źle widziałam...? Nieważne. To przestań się kręcić pod nosem! Wyprowadzasz mnie z równowagi!",
"13151": "... Hej, czy nie powinniście przeprosić, jeśli źle wam się wydawało? *wzdych* Właściwie, nieważne.",
"13152": "Zdają się być zajęci zbieraniem gałek ocznych.",
"13153": "Co właściwie sprzedają tutaj? Nie, właściwie, czemu cokolwiek jest tu w ogóle sprzedawane?",
"13154": "No wiesz, to dom towarowy~",
"13155": "Grand Magasin... Dom towarowy jest, z natury, miejscem, gdzie miriada małych kwadratów tłoczy się na sobie w pogoni za zyskiem.",
"13156": "Chyba będziemy musieli się rozejrzeć, jeśli chcemy czegokolwiek się dowiedzieć w więce",
"13157": "Powinno to być mniej więcej... teraz.",
"13158": "<... Yi Sang, mógłbyś podejść tu na chwilę?>",
"13159": "Hm? Czy jest coś, co wymaga mej uwagi?",
"13160": "Co? Co to było?",
"13161": "Co <i>to</i> w ogóle jest?!",
"13162": "Nie wiem, ale cokolwiek to jest, coś <i>ogromnego</i>...",
"13163": "... spadło z góry.",
"13164": "Dziękuję ci, Dante. Ledwie uniknąłem kąpieli w ich krwi.",
"13165": "To było blisko. Otrzymalibyśmy poważny cios... gdybyśmy przeszli o kilka kroków bliżej boku.",
"13166": "Fantastyczna intuicja, Kierowniku Wykonawczy! Po raz kolejny uratowałeś dzień i zapobiegłeś niepotrzebnej stracie personelu.",
"13167": "Zdaje się to być... ogromna masa ludzkich ciał splecionych ze sobą, choć szczątki są nazbyt okropnie posiekane, by rozeznać jakiekolwiek jednostkowe formy.",
"13169": "Spadł duży. Może być w sam raz do wyrabowania tym razem. Oby klienci były ciężkimi wydawcami gałek.",
"13171": "Szlag, nie mam pustych butelek! Hej, ty pożyczyłeś ode mnie trzy w ostatnim sezonie. Kiedy mi je oddasz?!",
"13173": "Odpierdol się! Nowy spadek tego sezonu jest cały... cały mój. Nikogo innego!",
"13174": "Stos, który spadł z nieba, okazuje się zwłokami, postrzępionymi ponad wszelkie poznanie. Cudowny złoty blask, jasny jak światło słoneczne, mruga przez szczeliny między ciałami.",
"13175": "Klienci domu towarowego, odmiany „Le Kaki”, desperacko żerują między zwłokami na gałki oczne i osady Złotej Skóry.",
"13176": "Najpierw Mannequiny należy odprowadzić do wyjścia, Kierowniku. Następna jest transakcja, w której ja jestem przedmiotem wymiany.",
"13177": "Chodź, Dante. Musimy iść po Meursaulta.",
"13178": "Myślałem, że to tylko stos odpadów... Wygląda na to, że jest w tym coś więcej?",
"13179": "... Tam. Pod tym stosem.",
"13180": "Meursault przeorał miejsce wskazane przez Pwie.",
"13181": "Znaleźliśmy kawałek Złotej Skóry między zwłokami.",
"13182": "Coś przesiąkniętego krwią i poplątanego w ścięgnach spada z obszaru, z którego oderwaliśmy Złotą Skórę.",
"13183": "<Meursault, możesz sprawdzić, co właśnie spadło?>",
"13184": "... Zdaje się to być notatnik, czy raczej jakiś blok do notowania.",
"13185": "Hej... może to pamiętnik? Czemu by nie zerknąć?",
"13186": "Nie wiem, czuję się trochę... dziwnie, wglądając w czyjś pamiętnik.",
"13187": "Krew powoli zaczyna przesiąkać notatnik i jego zawartość... Co robimy?",
"13188": "Jego złote światło całkiem zbladło. To, co zostało, to stos ciał powoli zapadający się w siebie.",
"13189": "Większość stron jest przesiąknięta krwią i trudno odczytać, co mówią.",
"13190": "Przeczytam na głos to, co czytelne.",
"13191": "\"Godda— —otherfu— —tch—like it's some great undertaking to —ing on the —unway...\"",
"13192": "\"Cockly little— —eenhorn, know your place if you've just climbed up he—\"",
"13193": "Meursault przewrócił kilka stron, które przesiąkły zbyt dużo krwi, by je odczytać.",
"13194": "\"Abhorre— —tle shit. I <b>knew</b> it. I knew a— —like them couldn't have made it thi— —ar on their own.",
"13195": "\"—thetic leech, working with Le— to— suck up all the— —of the— —artment store.\"",
"13196": "\"I'm goi— to embarrass the— —hit out of them in— —of everyone.\"",
"13197": "…….",
"13198": "<... Ten dom towarowy jest taki na wszystkich piętrach, choćbyś wspinał się jak najwyżej, co?>",
"13199": "Było tu coś napisane, ale teraz tego nie ma. Pamiętnik przesiąknął zbyt dużo krwi.",
"13200": "Ten Mannequin wydawał się twardszy od innych... Myślicie, że to przez tę złotą igłę?",
"13201": "Wygląda na dobrze ponad stopę długości. Przy takich rozmiarach... to bardziej jak głowica harpuna.",
"13202": "<To czuje się dużo jak tamta... rzecz Złota Żywica, którą widzieliśmy wcześniej.>",
"13203": "Hę. To może ten Mannequin został podkręcony też przez Złotą Gałąź?",
"13204": "<Nie mogę powiedzieć na pewno... ale chyba tak. Meursault, mógłbyś to na razie wziąć?>",
"13205": "W tym obszarze wciąż zostały niedokończone sprawy, Kierowniku.",
"13206": "Znajome niebieskie światło sączy się ze środka. Na razie przeszukanie okolicy powinno być priorytetem.",
"13207": "Powinniśmy najpierw wrócić do toalety i przegrupować się.",
"13208": "Nie osiągnęliśmy jeszcze rangi wymaganej, by przejść na następne piętro.",
"13209": "Schody ruchome wyglądają teraz na działające, Kierowniku.",
"13210": "Jednak pozostają jeszcze sprawy do domknięcia przed naszym odejściem.",
"13211": "<Cóż, wróciliśmy tu na wszelki wypadek, ale...>",
"13212": "Kierowniku Wykonawczy. Czy zdołacie ujrzeć obecne otoczenie Meursaulta? Zdowiadaję się, że obudziliście w sobie wysoce wygodną umiejętność, by wesprzeć bardziej niedołężnych członków naszego zespołu.",
"13213": "Czy zechcecie użyć tej umiejętności i powiedzieć nam, co widzicie?",
"13214": "No tak, Manager Pąku. Powiedz nam, co widzisz.",
"13215": "<Widzę dywanową podłogę i rzędy ubrań na ekspozycji. Meursault stoi absolutnie nieruchomo.>",
"13216": "<Nie jest przywiązany, a obok niego stoi ktoś, kto wygląda na sklepowego urzędnika.>",
"13217": "Cś. Nietak wiele czasu minęło od egzekucji, a on już pozwala się pochwycić. Niecharakterystyczny popis niekompetencji z jego strony—<i>i</i> to na wielu frontach.",
"13218": "Hę... Dywan i ubrania na ekspozycji... Cóż, to więcej, niż mieliśmy wcześniej, przynajmniej.",
"13219": "Na szczęście Meursault jest w tym samym miejscu, co ostatnio. Cóż, nie ma po co się zwlekać...",
"13220": "Co... to jest?",
"13221": "<T-tak...>",
"13222": "Lampa cieplna do permu dermalnego. Prawdopodobnie pozwala jej użytkownikom składać zmarszczki w kształty uznane za estetyczne albo doprawić ziarno ich skóry.",
"13223": "Aha... Ale czemu? Po co...?",
"13224": "Jak wyjaśnił Meursault, informacyjna broszurka schowana pod lampą cieplną przykuła moją uwagę.",
"13225": "W chwili, gdy ją podniosłem, Ishmael stanęła przede mną z wyciągniętą dłonią, jakby oczekiwała, że coś dostanie.",
"13226": "Będziesz to czytał, Dante?",
"13227": "<Uh... Tak...? Ale... Możesz przeczytać pierwsza, nie przeszkadza mi.>",
"13228": "Skapitulowałem—znaczy—wręczyłem broszurkę Ishmael.",
"13229": "Hmm, zobaczmy... W trakcie poddawania procedurze permu dermalnego forma klienta przybiera postać „klienta zabiegu” i staje się nieodróżnialna od innych... Aha! Dlatego wszyscy oni noszą te maski gazowe...",
"13230": "To największy spokój, jaki u niej widziałem, odkąd tu weszliśmy.",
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
print(f"parts_85.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
