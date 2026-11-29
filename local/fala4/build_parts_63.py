# -*- coding: utf-8 -*-
# fala4 parts_63: Announcer 6101-6196 (tl_input_63; PinkyChibi_41 6101-6115, Pwei_58
# 6116-6147, Ricardo_29 6148-6179, RienSora_54 6180-6196).
# Kanon: Środek (the Middle, parts_31); Kciuk (Thumb); Index EN 1:1; Księga Zemsty;
# Wielka Siostra (Great Sister); Źródło (Fount, parts_41); Wriggleya; Dom Pajęczyn;
# Ryōshū/Fingers/Prescript/YOLO/IYKYK/main event EN 1:1; Le Rouge→Rouges/Le Rouge EN 1:1;
# Pinky dziwne akronimy (SRY); Pwei dziecko-dusza (miękkie, wielokropki); Ricardo bombastyczny
# z paragrafami (Tytuł 72, Sekcja 3...); RienSora: Sora jąka („- ” per EN), Rien opanowany.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_63.json"
LO, HI = 6101, 6196

RAW = {
"6101": "Pocięto to na strzępy. Dokładnie jak wspomnienia mamusi.",
"6102": '''Myślałam, że jestem dla niej tylko jedną z tych zapominialnych wspomnień, wyciętą tak łatwo, jak wy wycięliście tę część.
... Gdybym wiedziała, że ostrze najpierw odcina jej najdroższe wspomnienia, może ja... Może nie czułabym tyle urazy.''',
"6103": '''Ktoś się gniewa? Wtedy trzeba się schować tak jak to! Nie wydychać nawet!
Huppp...''',
"6104": "Pajęczyna ich złapała.",
"6105": '''Splątanie, które ma być rozplecione, wymaga odnalezienia początku i końca.
Jeśli takie przedsięwzięcie was przerasta, po prostu tnij przez węzeł, aż nic z niego nie zostanie.''',
"6106": "*gasp* Widzicie? To wygląda sooce niebezpiecznie... Ah! Mogę znaleźć wam dobre miejsce do ukrycia, jeśli chcecie?",
"6107": '''Tykający zegar... warczący bus... i cała hała fajnych, fajnych przyjaciół!
Hihi, to dobrze. Mamusia nie będzie sama, nawet gdy mnie już tu nie będzie.''',
"6108": "Długa jest ścieżka Ashury rozłożona przed wami. Jej kres kryje się daleko za horyzontem, za mgłą widzenia...",
"6109": "Gdyby miałam wam podarować kwiat... Chyba dam wam czerwoną lilię pająka. Z płatkami tak karmazynowymi, że wyglądają jak ukradzione z piekła.",
"6110": "Whoaaaa... To dokładnie jak wujkowie i ciotki to kiedyś robili!",
"6111": '''Kiedy byłam młodsza, nie pojmowałam, czemu mamusia nie pozwalała mi nawet z nimi rozmawiać... z tymi «wujkami».
Tamci tutorzy musieli być... najlepszymi z najlepszych, nawet wśród Fingers. Uczyli jej umiejętności imponujących tak samo jak — albo jeszcze bardziej imponujących niż — wasze techniki.''',
"6112": "Hę?! Ale wyglądaliście tak pewnie... Czy to była jakaś szarża YOLO?",
"6113": "A-hem. IYKYK. Przymknę na to oko!",
"6114": "... Wiem, że nie opuściliście Domu Pajęczyn po to, by umrzeć w miejscu takim jak to.",
"6115": '''Naprawdę to wszystko, co macie?
Jeśli te uchylone uczucia w waszych odciętych i obciętych wspomnieniach są prawdziwe, to nie wolno wam dać się zabić w miejscu takim jak to.''',
"6116": "Ta, co śpiewała mi kiedyś... mówiła, że ubrania z dobrej skóry wydają przyjemny dźwięk, gdy się w nich rusza... Chyba miała rację.",
"6117": "To wydawało przyjemny dźwięk, jak przecięcie czysto przez mięso...",
"6118": '''Oni krwawią wokoło... a wy z wygodną miną tniecie ich na mniejsze kawałki...
... Oh, to jest to, co znaczy «remont»?''',
"6119": "Whoa. Naprawdę się tego nie spodziewałam... Wow... Wy obcy jesteście naprawdę silni.",
"6120": '''Czemu się nie ruszacie? Mm... Nogi was bolą?
... Dobrze. Nie lubię czekać, ale... Poczekam na was.''',
"6121": "Ah, przestali się ruszać. Mm... Ale też już nie cierpią. Na pewno spotkamy się z powrotem w Źródle wkrótce.",
"6122": "... Skoro mieliście przekąski, czemu nie podzieliliście się ze mną?",
"6123": '''Wszyscy jesteście w złym humorze... Jesteście głodni? Hmm, nie mam czym się podzielić...
... Teraz i ja jestem głodna.''',
"6124": "... Nie martwcie się. Wstaniecie ponownie.",
"6125": "Koniec. Można się wspinać dalej. ... Zostaniecie ze mną także tam na górze, prawda?",
"6126": "... Ah, teraz mam gadać w mikrofon? ... Ale czemu? ... Kibicować im? Dobrze. Hura, da się...!",
"6127": "Zawsze jestem tak... głodna... Ale wszystko to znika, gdy was oglądam. Czemu tak się dzieje?",
"6128": '''Chyba... Wszystko skończy się wkrótce. A gdy się skończy... Martwię się, że zostanę sama...
Chcę, by wszyscy zostali ze mną po końcu.''',
"6129": "To wydało niepokojący dźwięk, jak wywieranie zbyt wielkiego nacisku na skórę... Nie lubię tego.",
"6130": "... Nie wiem, czy mnie widzicie, ale trzymam ręce do góry. Chcę zadać jeszcze jedno pytanie... Czemu to zrobiliście?",
"6131": "... Po jednym, powoli, padają i przestają się ruszać. Gdy tak stanie się z każdym... Zostanę zupełnie sama?",
"6132": "Wszyscy się chwieją... Czy im... boli?",
"6133": "Ah, coś odpadło. Czy to zostało... «ugotowane»? Jak Wriggley?",
"6134": "To nie jest... jedzenie? Czemu nikt tego nie je? Jeśli nikt tego nie chce... To ja to zjem.",
"6135": '''Wyglądają pełni energii, jakby właśnie zjedli całą stertę czegoś. Dziwne, nie widziałam, by cokolwiek włożyli do ust...
... Czy istnieje inny sposób spożywania niż jedzenie?''',
"6136": "Wyglądają głodni... Słabiutko-choro, chwiejnie-wibrująco... Teraz i ja jestem głodna.",
"6137": "Ah, to znam. To «gra», prawda? W której sterta ludzi ustala reguły i bawi się razem. Chcę grać, chcę grać.",
"6138": "... Pluszczą i rosną jak wysokie fale... Coś zaraz wybuchnie. ... Chyba powinniście się odsunąć?",
"6139": "*tap* *tap* Co to jest? ... Mmkay. Ja muszę być Głosem, prawda? Nazywam się... Pwie. Chyba jestem Pwie. Słyszycie mój głos?",
"6140": "Nie mogą się ruszać, gdy są martwi...? Ale czemu...? Nie, nie. Wstaną ponownie... Nie chcę, by tak się skończyło.",
"6141": "Wszystko padło... jak zmywanie naczynia i przechodzenie do następnego. ... To wasz sposób robienia rzeczy, co?",
"6142": "Idźcie dalej naprzód, dokładnie tak. Ja muszę się wspinać dalej.",
"6143": "Wszyscy oni... zgasli jak zachodzące słońce, prawda? Ale... musiało się to stać. Gdyby nie zgasli... to wy zamiast nich.",
"6144": "To wygląda... boleśnie. Ból to nic dobrego.",
"6145": "Nie chcę, byście się skrzywdzili. Wy obcy nie podążacie za moim Głosem, lecz... <i>słuchacie</i> mnie. Więc proszę, nie róbcie sobie krzywdy.",
"6146": "Obcy, wasze ubrania robią się coraz bardziej czerwone... Jak ubrania Rouge'ów. ... Czy stajecie się moimi naśladowcami?",
"6147": "Czy... wzdychacie? Ale przecież wzdycha się, gdy— Ohh... Jesteście wszyscy zmęczeni...",
"6148": "Tamten atak? Absolutna rozkoszność.",
"6149": "Piekielnie tak! To już jest to!",
"6150": "... Nie wytrzymam tego dłużej. Zaraz zanudzę się na śmierć—dokończcie ich prędko.",
"6151": "Środek nigdy nie zapomina... No dalej, mieszkacie w Mieście, prawda? Powinniście byli uważniej przyglądać się temu, gdzie mieszkacie. Chyba że myśleliście, że blefujemy... Czyżby?",
"6152": "Cholera, już nieprzytomny, co. Ta uraza wędruje do Księgi Zemsty... Pomszczę cię wkrótce.",
"6153": "Nie zadziera się ze Środkiem! Zapiszcie ich wszystkich, wygrawerujcie w pamięciach i wykonajcie.",
"6154": "Haah... wy to dopiero jesteście coś, wiecie? Co was tak zmotywowało? Obietnica grilla z wielora po wszystkim?",
"6155": "Co... co to dziwactwo na tobie? Zedrzyj to. Mówiłem wam, byście przestali podnosić dziwne gówno z ziemi, nie mówiłem?",
"6156": "Oh, jak rozkoszne, jak miękkie... Stary, to szczytowy dzień fryzury dla mnie. Nic nigdy nie idzie źle, gdy budzę się po rozkosznej stronie łóżka.",
"6157": "Po prostu nie pojmuję, jak ktoś może sam wpisać się do Księgi Zemsty. Środek nie ma wtykanego kciuka jak... no właśnie, Kciuk. I nie jesteśmy zawiło-tajemniczy jak Index... No to jak to możliwe?",
"6158": "Mógłbym załatwić ten problem za was, ale... Nie mogę złamać prośby Wielkiej Siostry, bym się nie mieszał. Ale... jeśli mielibyście paść w tej bitwie... Zmuszę ich do zapłaty. Mam słowo.",
"6159": "Bezwaga, bez uroku... Co za szczeciniasty cios.",
"6160": "Młody... samo bicie to nie wszystko w walce. Masz nogi, pamiętasz? Nie zapominaj o kopaniu.",
"6161": "Środek pamięta, zawsze. Zapamiętam każdą drobną paskudną rzecz, którą zrobili mojej rodzinie dziś tu... i dopilnuję, by za to zapłacili!",
"6162": "Powalenie na ziemię nie było karą, gdybyście czuli się szczęśliwymi.",
"6163": "Yeahhh! Obijcie im mordy na kark!",
"6164": "Teraz widzicie, co się dzieje z tymi, co irytują Środek. Całkowita likwidacja.",
"6165": "Tytuł 72, Sekcja 3, Rząd D, Linia 4. Grożenie członkowi Środka środkami pochodzącymi z użycia niezarejestrowanych procedur wzmacniających. Kara: bito do śmierci.",
"6166": "Co, myśleliście, że polityka zemsty Środka to tylko groźba? Zrobimy cokolwiek, jeśli znaczy to, że możemy dokonać zemsty.",
"6167": "Co to diabli było? Nigdy czegoś takiego nie widziałem... Miasto to naprawdę pełno dziwnego gówna.",
"6168": "Napotwornie umieją rozgrzać main event, co... Cz. Chłopcy, podskoczcie temu łobuzowi najpierw!",
"6169": "Zdecydowanie wolę być sam w wirze, ale... Ja, Ricardo, przyjmuję teraz tę rolę na prośbę Wielkiej Siostry!",
"6170": "Ich grzech jest zbyt poważny, by zapłacić go jednym życiem... No to ruszamy, wykonujemy wszystkich w środku! Włączając tamtych, kurczowo tuliących się w kącie!",
"6171": '''Dammit… to przypomina mi tego skurwysyna. Jakiś czas temu ten wściekły pies wparował do naszej południowej filii znikąd i zaczął rzezać naszych seniorów w lewo i w prawo.
Środek wszystkich czterech kierunków świata wciąż pamięta tamten dzień — a my dokonamy naszej zemsty... nieważne co...''',
"6172": "Ha ha! O, tak. To jest piekielnie odlotowe!",
"6173": "Ohh tak! Bardzo sprytne dopasowanie granic kary do klauzul Tytułu 13, Sekcji 2. Heh.",
"6174": "Cudowna robota tam! Teraz domknijcie to porządnie, a wręczę wam naklejkę kotka edycji limitowanej na wasze Księgi Zemsty!",
"6175": "Haha! To było porządnie dobre! Znaleźliście sobie chłopcy zabawnego przeciwnika.",
"6176": "Mam nadzieję, że wszyscy wciąż stojecie po tym. Musimy pokazać im, co znaczy zadzierać ze Środkiem!",
"6177": "Wszystko okej tam? Wyglądacie, jakby ktoś zdupał wam na śniadanie.",
"6178": "Patrzcie, jak nie macie, to nie macie. Przestańcie upierać się i wycofajcie, by ja albo inni seniori mogli wstąpić i to ogarnąć.",
"6179": "Powinienem zabrać was, chłopcy, do moich seniorów na wschodzie. Chętnie zobaczę znowu ich unikalne techniki i poddam was ocenom.",
"6180": "Whoa... Mnie też naprawdę podoba się t-ta interpretacja!",
"6181": "Na pewno zrozumialiście w chwili, gdy ciężar tej broni wcisnął się w wasze dłonie przy wymachu — że trzymaliście zwycięski los.",
"6182": '''„- Los umie być łagodny w ten sposób, od czasu do czasu.
„- C-co to znaczy? Czyż P-Prescripty nie są zawsze takie łagodne?
„- ... Sora. Nie wszystkim błogosławi przychylność boga. Jeśli ktoś jest kochany, ktoś inny musi być nienawidzony.''',
"6183": '''„- Muszą natknąć się na wskazówkę, by rozwiązać ten dość zawilo-poskręcony Prescript.
„- N-nie m-martwcie się zbytnio. Los i tak jest już w-wykuty w kamień.''',
"6184": "Jesteście wszyscy takimi u-uprzejmymi ludźmi... Więc pomożecie swoim p-przyjaciołom w niebezpieczeństwie, prawda?",
"6185": "To także jest wasz los. Wygląda na to, że Miasto miało niewiele potrzeby was.",
"6186": "N-nie panikujcie! To także musi być W-wola Prescriptu.",
"6187": "N-nie wykonaliście Prescriptu. Czemu... Czemu zawiedliście go tak...?",
"6188": "Tak, zawsze najlepiej oszczędzać zakończenia na później.",
"6189": '''„- *beep* P-Prokura wykonana.
„- *beep* Prokura wykonana.''',
"6190": '''„- Kartka Papieru. Towarzyszyć. Obserwować. Trzynaście... Chyba to są ci.
„- Jestem pewna, że już wam to przekazano, ale nie zwracajcie na nas uwagi. Musimy jedynie wykonać i prokurować Prescripty, jakie zostały nam wszystkim podane.''',
"6191": '''„- P-Panie Rien, c-czy mogę dalej wychodzić na te wyprawy z panem od czasu do czasu... n-nawet gdy moja starsza siostra Yoshihide wróci?
„- Teraz zdaje się być zbyt wczesna pora, by rozważać takie pytania. Ale... Nie widzę, czemu nie.
„- J-jestem szczęśliwa to słysząc, hehe.''',
"6192": '''„- Z-zostaje wam niewiele czasu, by dokończyć swój... Prescript. O-o nie, co robimy? Prescript nie może zostać n-niewykonany...
„- Hm. Chyba powinniście się spieszyć, nim los opuści waszą stronę.''',
"6193": "C-czy jesteście pewni, że to p-poprawna interpretacja? Może powinniście przeczytać j-jeszcze raz...",
"6194": "Tamta metoda... Zdaje się nieprzystająca do ciebie.",
"6195": "Starajcie się nie urażać światu zbytnio. Możecie krzyczeć w udręce, lecz twarde, niezmienne ściany Miasta zwrócą jedynie echa.",
"6196": "Nie wypada wątpić w Prescript. Mm. Więc następnym razem, nie wahajcie się, i... pamiętajcie, by kłuć <i>głęboko</i>.",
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
print(f"parts_63.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
