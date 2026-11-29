# -*- coding: utf-8 -*-
# fala4 parts_65: Announcer 6293-6388 (tl_input_65; Samjo_15 6293-6303, Sancho_20
# 6304-6332, SatgatAengdu_49 6333-6364, Sinclair_4 6365-6388).
# Kanon: Samjo korpo (Dongrang/S Corp./PTO/Relic EN 1:1); Sancho suchy i formalny, „Ojcze”
# (Father), Rodzina/Dulcinea/Nicolina/Bari EN 1:1, olbrzymy (giants); SatgatAengdu duet
# baduk: Woo-du=Mistrz (Mentor, archaiczny) + Aengdu; Baduk/Salsu/Lady Moses/Lady Ezra/
# Najwyższe Ostrze Ojczyzny (Apex Blade of the Homeland); TV EN 1:1; rym 6351 transkreacja
# z <i>piu</i>/<i>łeb</i>; Sinclair niepewny, wielokropki, Kierowniku; wielogłos „- ” per EN.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_65.json"
LO, HI = 6293, 6388

RAW = {
"6293": "Wrogowie próbują osobliwej taktyki. Osobiście nie znoszę takich dwulicowych metod. Walka musi być uczciwa i rzetelna, nieprawdaż?",
"6294": "Wróg szykuje się, by rzucić nam curveball. Czemu nie przygotować pracowników, by zmienili to w home-run?",
"6295": "Cała przyjemność. Samjo z Centrum Badawczego Departamentu Rozwoju Zasobów Żywnościowych. Zostałem oddelegowany, by pomóc w misji ekscyzyjnej K Corp. Mam nadzieję, że moja audiowizualna asysta okaże się pomocna.",
"6296": "Wróg zneutralizowany. Żal, że Dyrektor Dongrang tego nie zobaczył... Zawsze naśmiewał się ze mnie, że nie mam talentu do walki.",
"6297": "Jeden z pracowników wykazał się znakomitą performansją. Chociaż 85% tego występu można przypisać mojej asyście. To nie chwalenie się; to statystyczny wniosek oparty na faktach.",
"6298": "Wróg ciężko ranny. Jasne, że obecność kompetentnej osoby przy mikrofonie pomaga performansowi waszego zespołu. Oh, nie trzeba mi dziękować.",
"6299": "Dobrze. Tym samym tempem. Trofeum Departamentu Roku jest prawie nasze; wyżsi będą przyglądać się mnie.",
"6300": "Kilku pracowników jest rannych. Czemu nie rozdac im po trochę suplementów odżywczych po tej bitwie?",
"6301": "Pracownik jest... pod sporym stresem. Oto prędka metoda podniesienia morale: powiedzcie im, że nagrodzicie ich darmowym PTO, skoro tylko skończy się ta walka. Działa za każdym razem.",
"6302": "Pytanie. Widzę, że wasi pracownicy są w stanie krytycznym. Czy zamierzacie wstrzyknąć im ampulek regeneracyjnych?",
"6303": "Czas przyjrzeć się bliżej własnym pracownikom. Wszyscy wyglądają odrobinę ogłuszeni, prawda?",
"6304": "Celnie wymierzone uderzenie w ich słabość. Widzę, że prędko oswoiliście się z technikami Fixerów.",
"6305": "Skuteczne uderzenie. Może warto spróbować tego kąta ataku ponownie.",
"6306": "Nie będę się martwić, bo musieliście już być pewni swego zwycięstwa.",
"6307": "Powinniście przestać opuszczać gardę... Ale wiem, że macie w sobie więcej. Spróbujmy jeszcze raz.",
"6308": "... Umieszczę was poza ludzkim wzrokiem, więc regenerujcie się prędko i wracajcie na pole bitwy. Nie zamierzacie kończyć tej przygody tutaj, prawda?",
"6309": "... Skąd to wygrzebaliście? Nie wierzę, że faktycznie znaleźliście coś użytecznego. Wykorzystajmy to teraz.",
"6310": "Co to teraz...? Czy wykręciliście się na zakupie fałszywego Relicu? Znowu?",
"6311": "To nie wasza odwaga wadzi mi. Jednak chciałbym się usunąć, jeśli planujecie szarżować na nich z czoła bez żadnego planu... znowu.",
"6312": "Bez względu na to, jaka próba... może nas dotknąć... nie ustaniemy nigdy...! Nie, poddaję się. Odmawiam tego, ta linijka jest zbyt śmiesznie dziecinna.",
"6313": '''Nie mamy wiele czasu, by ukończyć ten kontrakt. Chyba nie zdążymy na deadline, jeśli pokręcimy się tu dłużej, niż trzeba.
... Ostrzegałem przecież, że powinniśmy wziąć inny kontrakt.''',
"6314": "... Proszę nie próbować więcej takich niezdarnych ataków. Macie reputację do utrzymania... przynajmniej dopóki ja patrzę.",
"6315": "Ojcze, ta broń jest nieskuteczna przeciw temu wrogowi... haah...",
"6316": "Co to za niemądre taktyki bitwy...? Nie, czemu właściwie pytam? Próbujecie odtworzyć jedną z tych śmiesznych opowieści z książek, prawda? Skracacie mi życie o stulecia, Ojcze.",
"6317": "Nie zamierzacie zostawić ich tak, prawda? Dokończcie ich na dobre.",
"6318": "Porządnie cięte. Wasze umiejętności ostrzem są teraz prawie tak zdatne jak Nicolini.",
"6319": "Powinniśmy być w stanie unicestwić je w trzy sekundy, gdybyśmy uwolnili naszą prawdziwą siłę, lecz mierzenie się z nimi z czoła po kolei dziwnie... sprawia też przyjemność.",
"6320": "Może zbyt łobuzersko ich drażniliście... Wyglądają poważni.",
"6321": '''... Zdaje się, że wasz śmieszny sposób mówienia ma swoje zalety, Ojcze.
Wróg wygląda wściekły do utraty zmysłów.''',
"6322": "To przypomina naszą bitwę z olbrzymami. Skupcie się, chyba że chcecie, by znów was cisnęli i wysłali w powietrze. Tym razem nie będę tam, by was łapać.",
"6323": "To nie zwykły wróg... Nie opuszczajcie gardy tym razem i przyglądajcie się uważnie ich schematom.",
"6324": "Żądacie ode mnie więcej po tym, co zrobiłem dla narracji La Manchaland? Jakie śmieszne— Haah... Zrobię to. To nie była odmowa.",
"6325": "Jedna przygnębiająca bitwa dobiega końca.",
"6326": "... Zdaje się, że ta nasza przygoda spotka tym razem całkiem porządne zakończenie. ... Ahem, hm. Nic to.",
"6327": "No, to odrobinę bliżej waszej prawdziwej siły. Czy nie moglibyśmy tak robić codziennie?",
"6328": '''Chyba znów będzie odurczał uszy tawernianych gości swoimi opowieściami o bohaterstwie...
Mm. To mogła być kolejna opowieść godna podzielenia się z Bari.''',
"6329": "Czyż nie ostrzegałem was w kółko, byście nie opuszczali gardy...?",
"6330": "Ja... mogę zaakceptować wasze fantazje o staniu się Fixerem, który musi mierzyć się z takimi próbami i trudami oraz je przezwyciężać. Ale czy możecie, proszę, przestać celowo stawiać nas w takich próbach?",
"6331": "Co, spodziewacie się, że będę wam «kibicować z boku» albo coś? ... Nngh... ugh... H-ura, m-możecie to zrobić.",
"6332": "Gdyby nasza Rodzina widziała nas tak robiących, wszyscy byłiby bardzo, bardzo zmartwieni. Chyba Dulcinea uznałaby to po prostu za śmieszne.",
"6333": "No i masz! Zdrowe i porządne otwarcie—dobrze rozmieszczone kamienie istotnie!",
"6334": "Proste, wierne uderzenie. Istotnie, ani grama nadmiarowego kroku w tym ataku.",
"6335": '''„- Aeng-du, dziwię się, czemu nagle ucichłaś.
„- Nie ma rady godnej dodania, Mistrzu. Oni już trzymają dogodne pozycje. Moglibyśmy wymienić się rymami poezji, skoro nuda tak ci doskwiera.
„- ... Nie zamyślaj się. Także będę cichy.''',
"6336": '''„- Przechylona deska teraz pochyla się ku równowadze, choćby odrobinę. To właściwa pora, by napierać na atak.
„- Hmm. Mimo to jeden źle postawiony kamień mógłby wrzucić resztę w martwą formację. Usiądźmy z tyłu i popatrzmy, jak postąpią, dobrze?''',
"6337": "... Wiem, że macie gust do bitew, które przyśpieszają krew dreszczykiem... Hmm, mimo to nie wypada poświęcać kamienia tak łatwo, jeśli chcecie wygrać deskę.",
"6338": '''„- ......
„- Patrzenie na poległych nie przywróci naszych towarzyszy.
„- ... Aeng-du, twoje słowa zostawiają we mnie takie bolesne rany.
„- Tak, nie jestem nieświadoma tego. A jednak... musicie cierpieć i dźwigać je nadal—niech te słowa bolą was bardziej, Mistrzu.''',
"6339": "Takie są potknięcia umysłu zwanego przez żal.",
"6340": "Nacisk na waszą ekipę jest wyczuwalny... Będę szukać dróg ucieczki—proszę, strzeżcie się w międzyczasie.",
"6341": '''„- ... Naprawdę powinienem słuchać własnych rad, ale oto jedna. Jak w grze Baduk—nie rozpaczajcie nad jednym złym ruchem; zamiast tego studiujcie deskę i wyznaczcie z niej najlepszą drogę naprzód. Czyż nie tak, Aeng-du?
„- ... Tak, Mistrzu.''',
"6342": '''„- Wiedziałem, że zwycięst—Mistrzu? Nie można jeszcze schodzić z horyzontu. Dokąd pan śpieszy?
„- Ta deska nie potrzebuje liczenia kamieni. Cofnę się do komnaty i będę obserwować, jak świat się obraca.
„- ... Czyżby wyjście obejrzeć więcej TV, nieprawdaż?''',
"6343": '''„- Wasze bitwy nigdy nie zawiodły w przynoszeniu dobrych nowin. Będę patrzeć z wielkim upragnieniem.
„- No cóż... Czemu nie pokażecie mi miary waszej siły?''',
"6344": '''„- Mówią, że «współpasażerowie jednej łodzi pomagają sobie». To znaczy, pomoże Aeng-du. Nie ja.
„- Mistrz też pomoże. Pani Moses może przymykać oko na waszą próżność, ale jeśli pan trwa, nie pozostanie mi wybór, jak tylko donieść o pańskim postępowaniu naszym dwóm pozostałym seniorom.''',
"6345": '''„- Wasze kamienie wiszą na włosku. W czasach takich jak ten, powinniście rozważać swój gambit z roztropn—
„- Aeng-du, nadgorliwa roztropność zsiadła się w truciznę. To nie pora na przedłużone deliberacje, lecz prędka decyzja.''',
"6346": "Chwila. Czyżbym mógł zajrzeć do «Podręcznika dla Nowych Pracowników» na chwilę? Nie przeczuwałem sytuacji całkiem takiej jak ta...",
"6347": "Ha! Szermierce najbardziej katastrofalna, krnąbrna i kataklizmiczna! Cóż, chyba są czasy, gdy trzeba oderwać się od ortodoksyjnej formy.",
"6348": '''„- Droga przetrwania waszych kamieni została zapieczętowana. Chyba najlepiej poddać tę rundę gry i powrócić innego dnia.
„- Istnieje <i>droga</i> wyjścia... Ale to słaba forma, by wykrzykiwać gambity na cudzych grach.
„- Proszę powstrzymać się od komentowania, jeśli pan nie ma zamiaru pomagać, Mistrzu.''',
"6349": "Jak liście przed jesiennym wichrem. Choćby dzielnie się wspierały, liście nie mogą wiecznie wzbraniać się przed zmianą pory roku. Ich upadek to właściwy bieg natury.",
"6350": "Rozbiliście jego kończynę. Szturm tak żwawy jak u Pani Ezra.",
"6351": '''„- Przewaga, lecz ledwo trwała—proszę zachować czujność. Mistrzu, czy pan ma mądrość do przekazania?
„- Mądrość do przekazania? Hm. Oto sztuka: Szańc siadł w karcie, leci duch w tarcie; serce w czarcim pędzie, <i>piu</i>—i <i>łeb</i> precz z tej karcie.
„- ... Znów zaczęło się.''',
"6352": "Najlepiej zachować tu ostrożność. Nagła zmiana w postawie wroga rzadko przychodzi bez powodu—Pani Moses często tak mówiła.",
"6353": '''„- Wrogowie... Zdaje się, że przebiliście warstwę ich morale.
„- Chyba upili się nad deską? Ich kamienie teraz popadły w chaos.''',
"6354": '''„- Oho!
„- Mistrzu?!
„- Runda gry, która zapisze się w historii! Nie przeczuwałem, że pokażą na desce tak błyskotliwy gambit.''',
"6355": "Kamienie wrogów są rozstawione, by zagarnąć wasze punkty siłą! To pora, by utrzymać pozycje i przyjąć ich z czoła, zamiast cofać się.",
"6356": '''„- Aeng-du... Co to wszystko?
„- To jest robota, jak widać gołym okiem. Wystarczająco dni spędzono na jedzeniu, próżnowaniu i bawieniu się TV. Nastała pora przypomnieć panu o «robocie»—
„- Czyż nie wyjaśniałem, że tylko wgryzłem się w kształcenie się na temat politycznego klimatu wokół S Corp.— *sigh* Nie zamyślaj się. Dobrze, co to za «robota»?
„- Najpierw pozwolę sobie posadzić pana na krzesle, nie na podłodze. Jak zamierza pan sięgnąć do mikrofonu stamtąd dołem?''',
"6357": '''„- Ich życie dobiegło końca. Tym samym kupiliście sobie chwilę odetchnięcia.
„- Tak, to z pewnością nie była runda dla mniejszych rąk~ Popatrzmy, czy zostały na desce tylko wielcy mistrzowie.''',
"6358": '''„- Aha. *nom* Rozmieszczenie ich kamieni jest śmiałe. Porywające widowisko istotnie.
„- Mistrzu... Skąd pan wziął te przekąski?
„- Mm? *nom* Te?
„- Okruchy są ryzykiem dla tego kosztownego sprzętu.''',
"6359": '''„- Był niegdyś czas, gdy Mistrz posiadał tę samą zdecydowność, by ściąć to, co trzeba ściąć.
„- Ta przeszłość nie ma odniesienia do teraźniejszości. Poza tym, moja przeszłość nie ma się czym chwalić—nie byłem nawet Najwyższym Ostrzem Ojczyzny.''',
"6360": '''„- Hmm~ Chyba z nowym ostrzem takim jak twoje, nawet ja—
„- Najlepsze ostrze na rynku dla pana, choćbym musiał czołgać się za zaliczką <i>i</i> zaciągnąć na nie pożyczkę. Coś jeszcze, Mistrzu?
„- ... Nigdy nie jestem pewien, czy żartujesz, Aeng-du. Mój miecz jest dobry...''',
"6361": '''„- Nie, uważaj—!
„- Uspokój się, Mistrzu. Oni mają swoje drogi powrotu zza wielkiego brzegu, poza tym... Oni nie są naszymi poległymi towarzyszami.
„- .......''',
"6362": '''„- ... Dlatego właśnie znienawidziłem pracę, Aeng-du. Nasza «robota» z natury niesie ryzyko, a pracować to narażać się na to bardzo niebezpieczeństwo.
„- Zbieracz, który omija góry w strachu przed tygrysami, jest skazany na głód. Mistrzu... Pan to wie.''',
"6363": "Ostrza rozbite, strzały wyczerpane... Nie uważacie, że pora rozważyć następny gambit?",
"6364": '''„- Dość trudno tu służyć radą. My nigdy nie wstrzymaliśmy naszych ostrzy, nawet w kącie—bo tak powinien postępować Salsu.
„- Lecz wy nie jesteście Salsusem, oczywiście—cofnięcie się nie byłoby plamą na waszym honorze. Na pewno macie swoje zasady, by żyć.''',
"6365": "Niesamowite, Kierowniku…! Zdumiewające, jak przychodzą wam takie rozwiązania!",
"6366": "Ten atak zdaje się działał dobrze.",
"6367": "Myślę, że może nam się uda wygrać!",
"6368": '''Oh… To chyba nie jest dobry czas na atak.
Powinniśmy spróbować uciec ich uwadze… Myślę.''',
"6369": "O nie…! K-Kierowniku…",
"6370": "Oh… Nasi sojusznicy wszyscy zdają się podchwyceni. Czemu tego nie wykorzystać, Kierowniku?",
"6371": "Mgh… Wszyscy wyglądają naburmuszeni. Chyba lepiej teraz nie zagadywać…",
"6372": "Mam nadzieję, że jakoś będę pomocny…",
"6373": "Jeśli się da… Myślę, że najlepiej byłoby uniknąć rannych.",
"6374": "…To musi być nasza ostatnia szansa. Mam przeczucie… że nie wypada przegapić tego, co dalej.",
"6375": "Uh… Kierowniku…? Jesteście… pewni, że to dobrze?",
"6376": "Oh, że to… To chyba tylko ich zdenerwowało…",
"6377": "Mamy sposób, by wydostać się z tej sytuacji…?",
"6378": "Patrząc na nich, zdają się trochę zmęczeni…!",
"6379": "Ta część została strącona!",
"6380": "To było czyste cięcie… Nie będzie już próbować niczego z tym kombinować.",
"6381": "Otaczają ich dziwne aury!",
"6382": "Wyglądają… nieco niespokojni… Jeśli uderzymy teraz, może nie będą w stanie odpowiedzieć.",
"6383": "N—nigdy czegoś takiego nie widziałem!",
"6384": "Powietrze wydaje się ciężkie… Chyba wkrótce na nas ruszą.",
"6385": "Ah… To Sinclair prowadzący komentarz audio. Mam nadzieję, że to nie uciążliwość…",
"6386": "Uf… Zaczynam widzieć koniec tego.",
"6387": "Zgarnęli wszystkich tych wrogów jednym zamachem…!",
"6388": "To było… niesamowite!",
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
print(f"parts_65.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
