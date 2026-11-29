# -*- coding: utf-8 -*-
# fala4 parts_51: Announcer 4948-5043 (tl_input_51; Binah_50 4948-4975, CallistoAlbina_53
# 4976-5007, Charon_3 5008-5036, Charon_90002 5037-5043). Kanon: Tłumienie Qliphoth;
# Charon/Kkomi/Fascia/Maestro EN 1:1; Anomalia = Abnormality; E.G.O EN 1:1; <i>that</i>→<i>to</i>;
# wielosobowe linie CallistoAlbina = EN format „- ” per linia.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_51.json"
LO, HI = 4948, 5043

RAW = {
"4948": "„Ich granica się rozpadła. Z takiej ruiny powrotu nie będzie łatwo.",
"4949": "„Życie, które skończyło się za wcześnie... stanie się jednym z licznych grobowców tego miejsca.",
"4950": "„Widzę, że otrzymaliście podarunek. Strzeżcie się jednak. Niech nie splami i nie wyblaknie waszych własnych barw.",
"4951": "„Nie zapominaj. Wciąż, każdy z nas, spoczywa na dnie rozpaczy.",
"4952": "„Ach, cisza — najlepsza z towarzyszek. Nikogo nie ma... Tak. Po ostatnim oddechu zostaje już tylko taka cisza.",
"4953": "„Udowodniliście się. Będę przypatrywać się wam moimi oczyma.",
"4954": "„To ziemia niczyja. Miejsce milczenia. Większość pracowników, którzy tu przybywają i się zatrzymują, traci zmysły i przyjmuje zapomnienie. Minęło naprawdę dużo czasu, odkąd rozmawiałam z kimś jak należy.",
"4955": "„Przez bezsensowne pustki lat strzegę ich trumien, ofiarując konsekracje tym, którym nawet zaświaty nie są dane. To jedna z nielicznych rzeczy, które tu czynię.",
"4956": "„Muszę patrzeć na to wszystko aż do końca. Nie wolno mi odwrócić głowy od tego, choćby było ponad siły, ani zamknąć oczu.",
"4957": "„Posługiwać się E.G.O to jedynie naśladować to, co pożyczone. Jak widać... *chichot*",
"4958": "„Nie dziwi, że nie znacie tego E.G.O. Nigdy przecież nie mieliście go we własnych dłoniach.",
"4959": "„Chcę jak najszybciej zobaczyć, jak pojmiesz to bolesne jarzmo i popadniesz w rozpacz. Pragnę widzieć, jak klękasz i rezygnujesz przed mocą losu. Zatem rozpaczaj powoli i poddawaj się swemu fatum. Odpieraj, dopóki się da... aż w końcu pęknięcie cię złamie.",
"4960": "„Nawet w takim stanie, z czasem, naprawi się z powrotem. Taka to natura Anomalii.",
"4961": "„Dobrze. Gdy coś przecinać przychodzi, trzeba ciąć mocnym pociągnięciem.",
"4962": "„*chichot* Została ci jeszcze butelka wina ku uczcie ku czci?",
"4963": "„Wyszła z jednostki izolacyjnej. Może po prostu było jej w niej za ciasno?",
"4964": "„Na szczęście reagują na Tłumienie Qliphoth. Będziemy mogli je uśpić.",
"4965": '''„Nauczyliście się już zapewne, że w każdym człowieku śpi inny świat, odmienny tak bardzo, jak ludzie różnią się między sobą.
Jaka rzeka teraz popłynie, jaki świat się objawi? *chichot* Obserwowanie tego zapowiada się ciekawie.''',
"4966": "„Jakie to uczucie — stanąć przed potężną, kipiącą falą bez jej pomocy? Odeprzyj ją teraz samodzielnie, na własnych nogach, o własnej sile.",
"4967": '''„Nie pytajcie o moje imię. „Binah” nie jest imieniem osoby. To smutne miano miejsca, gdzie spoczywa wiele grobów.
Jestem tylko tym, kto czerpie wodę. Czego chciecie, żebym dziś nabrała, skoro tu przybyliście?''',
"4968": "„Nie trwaj zbyt długo, pochłonięta żarłem zgładzenia wrogów. Nie trać celu z oczu: Anomalie są po to, by je wykorzystywać.",
"4969": "„Za każdym razem, gdy widzę taką szalejącą zdziczałość, nie mogę powstrzymać podziwu dla potencjału E.G.O.",
"4970": "„Doskonale.",
"4971": "„Im słabszy umysł i ja, tym bardziej pragnie schronić się w łusze cudzego ja... A jednak była to niezejle zabawna parada.",
"4972": "„Wina twojej niedojrzałości.",
"4973": "„Choć to widowisko boli przy frontalnym spojrzeniu, i tak nic cię to nie obchodziło, nieprawdaż? Skasowanie pamięci i ucieczka tak, jakby nic się nie stało — to twój odwieczny Talent.",
"4974": "„Wciąż zamknięty w tej ciasnej izbie, obsesyjnie przywiązany do nieosiągalnego ideału? To się nie zmieniło.",
"4975": "„Wierzgaj i walcz, na ile siły pozwolą. Znajdywanie sprzecznej nadziei w tej mizerii to przecież twój Talent, nieprawdaż?",
"4976": "„Zastosowanie środka zmiękczającego na surowiec — inspirujące i skuteczne zarazem. Każdego dnia uczę się czegoś nowego.",
"4977": "„Podejście z podręcznika. Wzdłuż prostownika grzbietu, tam gdzie trzyma się kręgów piersiowych. Tu wymagana jest precyzja chirurgiczna.",
"4978": '''„- To dzieło jest zbyt konwencjonalne. Nie sposób liczyć na zanurzenie widowni w nim.
„- Albina, prawdziwie dopracowana krytyka wywodzi się z szczerego odbioru sztuki.
„- To głupota z mojej strony, Maestro. Obejrzę jeszcze raz, nie pomijając niczego.''',
"4979": "„Od wymuszonej asymetrii po odwrócenie osi centralnej... Nie twierdzę, że łatwo omamić mnie tak zwanym „odwróceniem losu” tkwiącym w opowieściach o nieudacznikach. Katharsis, jaki ta wersja ofiarowuje widowni, jest jednak... więcej niż dostateczny.",
"4980": '''„- Abstrakcja? Próbujecie wystawić dramat kryzysu na tym nurcie bitwy?
„- W ogóle bez odwagi — zaledwie surowa próba dramaturgii. Zobaczymy, jakim finiszem zdołacie odratować to dzieło.''',
"4981": "„Hah. Zapewne nie uciekacie się do banału, jakoby śmierć dodawała dziełu pośmiertną premię?",
"4982": "„Wydaje się, że muszę zrezygnować z obiektywnej krytyki w waszym przypadku. To szyderstwo — obelga dla sztuki pod sztafażem „troski” o materiał.",
"4983": '''„- Chyba kawałek ciała wpadł wam w oko. Szczypie nielitościwie, co?
„- Nieprzyjemne odczucie, niewątpliwie. Trzeba jednak zaakceptować, że sztuka nie zawsze jest bezbłędnie zdyscyplinowanym procesem — bywa, że farba i krew pryskają wszędzie. Niektórzy lubią określać ten dylemat niepotrzebnym żargonem, jak „impasto”, jeśli się nie mylę... Może słyszeliście już.''',
"4984": '''„- Do przyjęcia do oceny dzieło potrzebuje jeszcze czasu. Albo przeliczcie od nowa swoje poczucie talentu.
„- Szczerze: dziś się zawiedliśmy. Ja i Fascia. Oby następnym razem nadaliście się na przyjaciół.''',
"4985": '''„- Eccellente. Na dziś krytyka wystarczy.
„- Następnym razem twórzmy sztukę wspólnie. Fascia nieco zadęsa, że nie dane nam było patrzeć dalej.
„- Szczęśliwej drogi.
„- Szczęśliwej drogi.''',
"4986": '''„- Oglądać będziemy głębię waszego zmysłu estetycznego.
„- Pokażesz mi? Swoją własną, zewnętrzną odmianę sztuki.''',
"4987": '''„- Prawdziwy mistrz fachu wie, kiedy zrewidować narzędzia. Czy ostrze jest należycie ostre? Czy rdza nie stępiła dźwięku klingi? Oglądajcie narzędzia okiem wymagającym.
„- Bo drogocenny surowiec nie powinien przepadać od lichego obchodzenia się.''',
"4988": '''„- Termin nadsyłania prac tuż-tuż. Skierujcie uwagę na ostatni akcent przed odsłonięciem dzieła. Rozwaga, delikatność.
„- Punktowiści — podobno najdłużej głowią, gdzie i jak położyć ostatnią kropkę.''',
"4989": "„Mogę zasugerować odmiennego rozpuszczalnika? Spróbujcie szlifować ciało odpowiedniejszą techniką.",
"4990": "„...? Czemu szukacie kręgów ogonowych, skoro w czystym ludzkim ciele są one jedynie szczątkowe? O, Fascia pyta o to samo.",
"4991": '''„- Spróbujcie odzyskać obiektywizm przez dystans i defamiliaryzację, dobrze?
„- Niektóre odsłony sztuki giną, gdy zakopie się w szczegółach. Odsuńcie się na chwilę i spójrzcie znowu.''',
"4992": '''„- Jak widzi to twoje oczy, Albino? Obraz skręconego ciała, rozkwitającego bukietem ścięgien.
„- Samopodobieństwo w aleatoryzmie. Doskonale uchwycone, Maestro.''',
"4993": "„Oryginalność na granicy rzeźni i anatomii, z trudem utrzymywana w równowadze. Widok zdumiewający, istotnie.",
"4994": "„Dobrze. Zacznijcie od żniwa surowca, który się nie nadaje. Z czasem dostaniecie i wspanialsze.",
"4995": '''„- Oczekuję, że dostrzegliście subtelną przemianę medium. Oby wasz zmysł estetyczny był doszlifowany dostatecznie, by wychwycić drobne odmiany.
„- Czy mogę wyjaśnić, co dokładnie się zmieniło, Maestro? Przyjaciele powinni sobie pomagać.''',
"4996": '''„- Rozumiecie już, Albino, po co wkraczają relaksanty?
„- Ah. Rozluźnione mięśnie zmniejszają opór skalpela, co pozwala artyście gładsze wyrażenie faktury.''',
"4997": '''„- To dla mnie zupełna nowość, Maestro. Czy to aplikacja techniki fauistów?
„- Hm... Klasyczna struktura, choć owinięta w krzykliwą, przesadnie belletrystyczną okładzinę. Skoncentrujmy się raczej na badaniu jej kostnego szkielecie.''',
"4998": '''„- Intensywny bodziec bywa czasem oświecającą muzą.
„- Wtedy i nadchodzący ból da się sublimować we właściwą sztukę.''',
"4999": '''„- Witamy, witamy — Maestro Callisto, do usług. Z przyjemnością skrytykuję dziś estetykę waszego performansu.
„- Cześć. Jestem Albina, a to Fascia. Poznajmy się, by po sesji krytyki móc się zaprzyjaźnić.''',
"5000": '''„- Widzę, że kompozycja strukturalna została obrana.
„- Czas zacząć wypełniać szczegóły.''',
"5001": '''„- Incredibile! Małżeństwo materii, alegoryczny rozwód indywiduum! Ach... dzieło naprawdę monumentalne!
„- Na aukcji VIP wywołałoby dziesiątki licytacji. Słyszycie, jak przyspiesza tętno Fascii? Ona też się wzrusza.''',
"5002": "„Che bello. Łopatka tak czysto oddzielona, z chrząstką trwającą przy niej bez utraty sprężystości... Iskra natchnienia.",
"5003": '''„- No właśnie <i>to</i> jest przenikliwa obserwacja — uchwyciliście sedno tematu. Szlifujcie kąt krzywych stawów i prostujcie skręcone organy, a być może jeszcze zagracie do moich upodobań.
„- Wreszcie widzę artystyczny zamysł waszego dzieła. Choć zajęło to dłużej, niż trzeba.''',
"5004": "„Ach, droga. Zaniedbaliście podstawy struktury i równowagi na rzecz obsesyjnego akcentowania widowiskowości. Gdzie konsekwencja struktury? Gdzie równowaga?",
"5005": '''„- To wrażenie... *westchnienie* Niby moje ciało migdałowate drży. To, co było przed chwilą, nie miało już nic wspólnego z różnicą upodobań — to po prostu kompletny brak estetycznej piśmienności.
„- To nie mogło być zamierzone. Ręce musiały wam się ślizgnąć, co...?''',
"5006": "„Czyżby po podłodze toczył się bulbus oculi? Chyba zbyt niestosowne byłoby teraz mówić „trzymajcie oczy otwarte”.",
"5007": '''„- To ostatnie pociągnięcie kompletnie rozregulowało proporcje.
„- Weszliśmy w etap, w którym coraz trudniej odróżnić materiał od artysty.''',
"5008": "„Mówiono, że zacząć to od poznania, co poszło nie tak.",
"5009": "„Pasażer przywalił im z kopyta.",
"5010": "„Juhu. Ta strona — strona zwycięzców.",
"5011": "„Charon przecież mówiła: pasy zapinać.",
"5012": "„Pasażer zamilkł zupełnie. Potem trzeba będzie mu ponatykać tik-taka.",
"5013": "„Pasażerom przydarzyło się coś przyjemnego?",
"5014": "„...Torby na chorobę macie pod siedzeniami. Nie urzywać na Mephiego.",
"5015": "„Charon źle znosi czekanie. Daję wam 100 sekund.",
"5016": "„Spóźnicie się — odjadę z Mephim.",
"5017": "„...Zagrożenie życia? Ta fraza była na lekcji.",
"5018": "„W ogóle wiecie, co źle zrobiłyście? ...Tego nauczyłam się z serialu.",
"5019": "„To nic nie dało. Głuptasku.",
"5020": "„Źli właśnie wygrywają. Charon może po prostu odpłynie.",
"5021": "„Wrogowie kołyszą się bujają. Sposobność, co nie?",
"5022": "„Klanczyk. Kawałek się rozpadł. Można pchać dalej.",
"5023": "„Pasażerowie właśnie to rozbiły. Nikt nie każe płacić za szkody, więc można dalej.",
"5024": "„Tamci łotrzykowie wyglądają, jakby miały dobry humor. Charonowi przykro.",
"5025": "„Spójrzcie na nich. Zaraz im wyjdzie żarcie.",
"5026": "„Zagadka. Nie wiadomo, co wyskoczy.",
"5027": "„Ziemia się trzęsie. Charon też kołysze się buja.",
"5028": "„Charon się pojawia. Wszyscy się radują.",
"5029": "„Mephi była głodniutka. Ładna robota, co?",
"5030": "„„Dwa szczury na jednym kamieniu”, nie? Charon pogłaska was w nagrodę.",
"5031": "„Wielki sukces. Charon podekscytowana. Zezwolenie na zaśpiew?",
"5032": "„Uła! Charon też zdziwiona.",
"5033": "„Charon wirowato się kręci.",
"5034": "„Au, wygląda na boli.",
"5035": "„Pasażerom boli. Nie płakać.",
"5036": "„Czemu stali się przysmakami Mephiego? Charonowi smutno.",
"5037": "„Hmm... Przy takim stanie liczebnym to za mało, sądzę. Dante.",
"5038": "„Przybyły dwie kolejne? No cóż. Niech się powiodą starania, Dante.",
"5039": "„Najlepiej ściągnąć wszystkich, jakich macie, Dante. Choć jeszcze nigdy nie dowodziliście siłą większą niż ta... haah.",
"5040": "„Czyż to nie ulga, że Charon nie goni Grzeszników, którzy się wycofali?",
"5041": "„Hę. Cóż, dobrze, że nie zrobiła z was wtedy, na miejscu, sterty ciała i kości.",
"5042": "„O. No... przytrzymajcie się czegoś, żeby nie odlecieć.",
"5043": "„Co za burdel... No, jak wrażenia by pokonanym przez... Kkomi?",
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
print(f"parts_51.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
