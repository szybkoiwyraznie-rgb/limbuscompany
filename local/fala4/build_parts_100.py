# -*- coding: utf-8 -*-
# fala4 parts_100: RPGSystem 137 seq (15191-15330) — warianty floor-3: D.R.A.B. Ryōshū
# („Daremne. Rutynowe. Amatorskie. Beznadziejne.”), narada końcowa (jeden/dwa), quest
# Gwóźdź/Złota Tkanina/Motka/Kokon (B1/B2, Flannel EN 1:1), rdzeń kręgowy=gwóźdź,
# floor-4-b: Don Quixote archaiczna („W-kimże?”, Fikser, Dostojny Kierownik Esquire).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_100.json"
LO, HI = 15191, 15330

RAW = {
"15191": "<color=#ebcaa2>... Czyż ty nie jesteś pszczółką roboczą?</color>",
"15192": "Głos wyrwał mnie do rzeczywistości i zdaję sobie sprawę, że chciwie grzebałem łapami wewnątrz szuflady kasy.",
"15193": "<color=#ebcaa2>Skoro aż tak brakuje ci gałek ocznych... Czemu by nie pójść pomóc Mannequinom zejść ze sceny?</color>",
"15194": "Drepcząc przed subtelną pogardą w jej głosie, trzaskam kasą fiskalną i szybko opuszczam scenę.",
"15195": "Czy ja po prostu na ślepo grzebię w tych w nadziei znalezienia trafu...?",
"15197": "Opis zowie to „formalnym garniturem”, lecz wygląda bardziej jak kaftan bezpieczeństwa.",
"15198": "Coś obserwuje z ciemnych wydrążeń jego oczodołów...",
"15199": "Czy jest w modzie zakrywanie twarzy tak...?",
"15200": "Ten strój zowie się [La Première Superposition].\\nW przeciwieństwie do innych sztuk odzieży tu, ta ma tylko jeden zwisający kawałek na rękawie. Jest też tańsza. Musi być bardziej „przystępną” wersją kolekcji Sygnaturowej na ekspozycji.",
"15201": "Coś oddycha zza tkaniny...",
"15202": "... Wygląda na to, że strój jest droższy i rzadszy niż wygląda.",
"15203": "Na ekspozycji dziwnie normalnie wyglądające pary okularów i przeciwsłonecznych, które wyglądają wyraźnie nietutejszo. Niektóre z tych wyglądają jak okulary Gregora.",
"15204": "Patrzenie na to zbyt długo jest jakoś wyczerpujące.",
"15206": "Centrala do łączności, jak opisała Outis.",
"15207": "Wygląda podobnie do ciałonośnych ubrań z pierwszego piętra. Prawdopodobnie też z tego samego materiału... Lecz coś w tych wzorach czuje się bardziej dopracowane, tak by rzec.",
"15208": "... Mimo że widziałem sporo rzeczy przypominających tę instalację, sztuka gore pozostaje równie niezrozumiała.",
"15209": "Nie pojmuję czemu ktokolwiek wystawiałby coś takiego na pokaz i zwał to sztuką.",
"15210": "Choć nie mogę rzec, co ta kobieta, ze swoją fiksacją na tak dziwacznych estetykach, mogła o tym pomyśleć...",
"15211": "<Hmm... masz rację. Gdyby Ryōshū była tu, ona...>",
"15212": "Ryōshū... Chyba nazwałaby to D.R.A.B.",
"15213": "<Drab? Oh... D.R.A.B. Akronim, huh?>",
"15214": "Jup. „Daremne. Rutynowe. Amatorskie. Beznadziejne.” ... Właśnie tak widziałaby to wszystko.",
"15215": "To więcej niż zwykła interpretacja... Można by rzec, że tworzysz prawdziwe psychiczne połączenie z nią.",
"15216": "Uderzyło mnie, że postępy Sinclaira stawały się coraz bardziej przerażające z każdym dniem.",
"15217": "T-shirt barwiony w unikatowy wzór. Sądząc po metce cenowej, zdaje się tańszy niż większość innej odzieży.",
"15218": "<color=#ebcaa2>Wciąż nie rozgryzłeś żartów, co?</color>",
"15219": "... „Zrekwizytowano polowo” kilka gałek ocznych.",
"15220": "Nie ma kryminalnych oznaczeń ani ram prawnych karania za takie zachowanie w Grand Magasin, Kierowniku.",
"15221": "<color=#ebcaa2>*pff* Zupełnie nie jesteś zabawny. Czemu im powiedziałeś?</color>",
"15222": "<color=#ebcaa2>Weź. I tak nie należy do nikogo.</color>",
"15223": "<color=#ebcaa2>A ty...</color>",
"15224": "<Uh... Jesteś pewna?>",
"15225": "Odzież z uderzającym użyciem pomarszczonej skóry jako jej materiału. Metka cenowa po prostu głosi „Sarcopenic Weight”.",
"15226": "Labelka zowie to [Odzieżą Sezonową], lecz niejasne jest, na jaki sezon mogłyby być...",
"15227": "Ciach-ciach nożyczek zamilkło.",
"15228": "Bryły ciasta sklejone razem w większą bryłę. Nie pewno, czy to obiekt do podziwiania sam w sobie, czy stojak dla takiego.",
"15229": "Pluszowa kanapa, by odprężyć zmęczone stopy i, możliwie, podziwiać tamtą instalację.",
"15230": "Przypomina mi rzeczy, które widzieliśmy kiedyś w galerii Nursefathera Ringu.",
"15236": "Narada trwa.",
"15231": "<Po prostu... po prostu nie pojmuje, co jest w tych rzeczach takiego <i>artystycznego</i>.>",
"15232": "Ah. Leży tam jednak coś. Czy to też część... dzieła?",
"15233": "<Nie sądzę. Zabierzesz mi to, Meursault?>",
"15234": "Jest w zasięgu. To zdają się być gałki oczne. Przytrzymam to przez jakiś czas.",
"15237": "Jak powiedziała Alterationist, nożyczki były dobrze naostrzone.",
"15238": "<i>Ciach ciach</i>, splątane nitki rozpadają się z małym oporem...",
"15239": "Oh?",
"15240": "Oto ty. Myślałem, że jesteś we mnie od zawsze.",
"15241": "Oto ty. Myślałem, że jesteś poza mną od zawsze.",
"15242": "Co znaczy, że możecie teraz odroczyć naradę, prawda?",
"15243": "Punkt obrad pusty. Punkt obrad wreszcie skończony.",
"15244": "Pamiętam teraz. Byliśmy dwoma. Zawsze byliśmy dwoma.",
"15245": "Ważny punkt obrad. Bardzo ważny.",
"15246": "Czy jesteśmy jednym, czy jesteśmy dwoma?",
"15247": "Uchwała odrzucona. Głosowanie było jeden do jednego. Potrzebna większość głosów do przejścia.",
"15248": "Pozwól, że wejdę prosto do rzeczy... Jakbyśmy narysowali ten wniosek za ciebie właśnie teraz?",
"15249": "Widownia zdecyduje?",
"15250": "Nie takiego precedensu! Jak?",
"15251": "... Tak jak to.",
"15252": "Sinclair zatrzymał się, rzucając spojrzenie za siebie na Meursaulta i mnie.",
"15253": "Outis odparła dodającą otuchy skinieniem.",
"15254": "<Myślisz, że to zadziała...?>",
"15255": "Uczynię próbę uniku, jak rozkazujesz.",
"15256": "<... Tak... to moja komenda jest tą częścią, przy której nie jestem aż tak pewny. Ale dobrze, spróbujmy jeszcze raz.>",
"15257": "<Whoa. Ta rzecz wybuchła dużo wcześniej, niż bym przypuszczał.>",
"15258": "... To nie był zbyt przyjemny dźwięk.",
"15259": "Nic ci nie jest, Kierowniku Wykonawczym?",
"15260": "<Jestem trochę zszokowany hałasem, ale... poza tym nietknięty.>",
"15261": "<Meursault, z drugiej strony... eksplodowała mu głowa.>",
"15262": "Czułem, jakby coś powoli wypełniało i naduwało moją głowę.",
"15263": "Słysząc Meursaulta opisującego tę okropną śmierć ze spokojem, Sinclair podrapał się z tyłu głowy i niezręcznie wtrącił.",
"15264": "Ah... Cieszę się, że nie musiałem przez to przechodzić. Dzięki za powiedzenie, by zatkac uszy, pani Outis.",
"15265": "<To dobrze. Wtedy... Odpocznijmy chwilę i wyruszmy znowu.>",
"15266": "Hę? Co się dzieje? Kto mnie bije?",
"15267": "Ooh... Głosie, ratuj mnie... Czy oślepienie i przybicie gwoździami nie dość? Czy muszę teraz zginąć z rąk napastnika, który odmawia mi nawet grzeczności powiedzenia, za co umieram?",
"15268": "Pozostaje niemy, otulony pod kokonem z licznych dłoni.",
"15269": "Ah... Wróciliście. Czekaliśmy na was.",
"15270": "<No... nasze cele zdają się i tak pokrywać. Potrzebujemy tych Luksusowych ubrań z drugiego piętra, by zostać przyjętymi na piąte piętro.>",
"15271": "Nasze cele się pokrywają.",
"15272": "*wzdycha* Wielce zobowiązani.",
"15273": "Nie jesteśmy całkiem nieznani z Złotą Tkaniną—używaliśmy jej nawet do niektórych naszych dzieł, choć musieliśmy zlecać to Alterationist.",
"15274": "Podchwytliwa będzie jednak Złota Motka... Nie mam pojęcia, skąd jest pozyskiwana.",
"15275": "Według recepty na notatce... możemy zdołać uzyskać ją z jakiegoś rodzaju kokonu.",
"15276": "To znaczy, że będziecie potrzebowali Złotego Kokonu, by uzyskać Złotą Motkę. Flannel, skąd ludzie zwykle pozyskują kokony?",
"15277": "Kokon można znaleźć na B1... Hm. Piętra podziemne?",
"15278": "B1F...! Rozumiem, ta podróż zawiezie was na piętra podziemne. Wtedy przypuszczam, że przyjdzie wam mieć do czynienia również z Kierownikiem Piętra B2... co odpowiada na pytanie, jak Złota Motka ma być przędzona.",
"15279": "Uh... Czy jest tam niebezpiecznie?",
"15280": "Czy przekazaliście nasze posłanie Noirom na czwartym piętrze?",
"15281": "Nie niebezpieczne per se, lecz... z pewnością <i>unikatowe</i> w swej atmosferze.",
"15282": "Byliśmy tam w dole kilka razy wcześniej, tak. Lecz jedynie, by wcześnie rościć sobie prawo do surowych włókien... Tamto miejsce jest, hm, widzicie, dość <i>pierwotne</i>.",
"15283": "Tak czy inaczej, sugeruję eksplorację B2, gdy zdobędziecie kokon. Kierownik Piętra B2 jest długoletnim współpracownikiem Noirów, więc jestem pewien, że wszystko pójdzie gładko, dopóty, gdy zabierzecie ze sobą Certyfikat Autentyczności.",
"15284": "Co do „Gwoździa”... Długi kawałek kości powinien wystarczyć, lecz... który? Będziemy musieli pomyśleć.",
"15285": "Uważam, że najwyższy czas użyć tej odrażającej Rouge na drugim końcu tego piętra. Zawsze sądziłem, że jej rdzeń kręgowy okaże się użyteczny jako długi gwóźdź.",
"15286": "Ani jedno, ani drugie nie jest w naszym posiadaniu, ani nie widzieliśmy wcześniej niczego podobnego.",
"15287": "To będzie bardzo okrężna podróż, ze wszystkimi kawałkami rozrzuconymi po piętrach.",
"15288": "I oczywiście, na pewno wynagrodzimy was hojnie gałkami ocznymi.",
"15289": "<Możecie też zapytać ich, gdy skończymy wykonywać ich zadania, czy pozwolą nam mieć trochę ubrań z drugiego piętra, byśmy mogli dostać się na piąte?>",
"15290": "Kierownik Wykonawczy chciałby was dwoje zapytać, czy ta współpraca zapewni nam dostęp na piąte piętro.",
"15291": "Przekazaliśmy.",
"15292": "Nie mogę tego zagwarantować, niestety, ale... Obiecuję, że będziecie mieć wieczną wdzięczność Le Noir.",
"15293": "To nie leży w mojej kompetencji przyznawanie wam czegokolwiek takiego, lecz mogę napisać wam kolejny Certyfikat Autentyczności za tę współpracę, przynajmniej.",
"15294": "Na pewno pociągnę wszystkie nici, które mam, i wstawię jak najlepsze słowo u innych Noirów.",
"15295": "<... Dla mnie wystarczające. Ruszajmy.>",
"15296": "Bardzo wdzięczni... Czy mieli coś do powiedzenia o tym?",
"15297": "Noiry na czwartym piętrze chciały, byśmy dostarczyli wam to.",
"15298": "Wraz z notatką przekazaliśmy to, czego dowiedzieliśmy się z czwartego piętra, podczas gdy dwoje Noirów słuchało niespokojnie.",
"15299": "Le Rouge, porzucone przez swój Głos, knuje wewnątrz Luxury Hall, by dać życie nowemu Głosowi...?",
"15300": "... Rozumiem... I narzędzie zrobione z „Gwoździa” i Złotej Tkaniny jest potrzebne, jeśli mamy mieć jakąkolwiek nadzieję powstrzymania ich nikczemnego planu przed jego spełnieniem.",
"15301": "Jeśli naprawdę jest tak, jak mówi szlachetna z wyższego piętra, wtedy nasza droga naprzód jest jasna. ... Możemy rościć Luxury Hall dla Le Noir, rozrywając tamten ich nowy „Głos”, zanim się narodzi.",
"15302": "... Nienawidzę prosić znowu, lecz potrzebujemy waszej pomocy po raz kolejny, obcy.",
"15303": "<A teraz...potrzebujemy już tylko „Gwoździa”, by to dokończyć.>",
"15304": "Według pracowników Noirów, rdzeń kręgowy... kramarki Rouge... nadałby się na przyzwoity długi gwóźdź.",
"15305": "<Hm... No, sprawdźmy więc, jak tam jest.>",
"15306": "<... Chyba jej Wypaczenie pogarsza się...>",
"15307": "<Słyszę coś od środka. Mruknięcie...>",
"15308": "<color=#ebcaa2>Świadkcie zwieńczenia waszych wyborów. Wydarzenia po wydarzeniach bez rymu ani racji w niejasno zdefiniowanej serii dodatków, aż pewnego dnia to się <i>zdarza</i>.</color>",
"15309": "<color=#ebcaa2>Ta od jakiegoś czasu wciska się w niedopasowany strój.</color>",
"15310": "<color=#ebcaa2>Albo może dopiero teraz dowiedziała się o swoich dokładnych wymiarach? Znajomość to rzecz potężna... Potrafi zaaklimatyzować cię do nawet najniewygodniejszego stroju.</color>",
"15311": "<color=#ebcaa2>Pamiętasz, ma puce? Ten niedopasowany zielony strój, który nosiłam na naszej randce. Pamiętasz, jak długo narzekałam?</color>",
"15312": "Powinno się chyba zawieźć tę motkę do sklepu Alterationist jak najszybciej.",
"15313": "Powinno się chyba odwiedzić kramarkę Rouge.",
"15314": "Urwałem kręgosłup Rouge, która przestała się ruszać.",
"15315": "Ugh... nie wiedziałem, że usuwanie kręgosłupa jest takie trudne.",
"15316": "... No, więc o tym mówili przez „gwóźdź”? Kręgosłup usunięty ze zwłok?",
"15317": "Ono jest <i>zdefiniowane</i> jako gwóźdź.",
"15318": "Otokiliśmy Złotą Tkaninę wokół gwoździa, który wzięliśmy od Rouge.",
"15319": "Ah... Wreszcie, zaszczycić się słodkim wyzwoleniem z więzienia, jakim była toaleta...",
"15320": "„Podniesiono” dziecko, mówisz...?",
"15321": "Zaszła wzajemna zgoda natury niewyrażonej słowami.",
"15322": "<Rouge poprosiły, byśmy zawieźli je na piąte piętro...>",
"15323": "Ooh, zle<i>cenie</i>, mówisz? To więc kontrakt! Dobrze was spotkać, jestem Don Quixote! Jest moim snem stać się najlepszym z Fikserów, jaki istnieje! A kimże ty być możesz?!",
"15325": "W-kimże...?",
"15326": "Uuh... eeh...",
"15328": "Eh, Dostojny Kierowniku Esquire? Zechciałbyś uczynić zaszczyt przedstawienia...? Bardzo bym chciał zwać to dziecko imieniem, choć może ono nie wyrzeknie własnego...",
"15330": "<H-he, nigdy nie pytaliśmy o ich imię...>",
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
print(f"parts_100.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
