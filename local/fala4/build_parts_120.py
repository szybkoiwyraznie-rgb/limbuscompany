# -*- coding: utf-8 -*-
# fala4 parts_120: RPGSystem 134 seq (17991–18130) — B2: Le Noir Oficer, Pwie ubrania
# (Złota Farba), Yi Sang o łańcuchu komendy, Meursault skarga (kobieta w toalecie),
# Needlekin „cichutko-cicho/kolec-kolec”, Cichy Deathmatch (Ryoshu/Pwie/Wriggley),
# Fałszywy Głos, rewizja od rąbka do kołnierza, Palette z Farbiarni, układ: motka
# za drogę w dół (Złota Motka EN-dup), M.Q., „obcy” = strangers.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_120.json"
LO, HI = 17991, 18130

RAW = {
"17991": "Cześć. Jaki jest wasz ulubiony kolor?",
"17994": "Przynieśliście ze sobą pragnienie, obcy. Jak mówi Głos, bądźcie wierni swoim pragnieniom.",
"17995": "Kierownik Piętra jest... w Gnieździe Motki.",
"17996": "Czegoś potrzebujecie, obcy?",
"17997": "Oficer Le Noir",
"17998": "...! Więc to wy jesteście bluźnierczymi obcymi, którzy skradali się po tym miejscu?",
"17999": "Więcej interesów do załatwienia tutaj.",
"18000": "Nie macie czegoś, co moglibyście nam dać?",
"18001": "Ryoshu studiowała Pwie w ciszy, wtedy wyjąła papierosa z ust i zemłała go o ścianę.",
"18002": "Casualowo cisnęła zmiażdżony ogizek w Needlekin pracujące nieopodal.",
"18003": "Wysłuchanie protestu wypowiedzianego na głos uczyniło całe widzisko jeszcze dziwniejszym.",
"18004": "Słyszałam o tobie, Pwie.",
"18005": "Próbujesz kazać sobie uszyć ubrania.",
"18006": "Mhm.",
"18007": "Idea, że ubranie tej jednostki zabezpieczy przejście na piąte piętro jest... Muszę przyznać, dość podejrzana!",
"18008": "... Jakkolwiek, Gregor donosi, iż brak żywotnej alternatywy... Przyjmuję, że nie zdoła temu zaradzić.",
"18009": "<Meursault, najdalej zdołaliśmy zajść ostatnim razem... to B2, prawda? To samo piętro.>",
"18010": "<A ubrania Pwie muszą być zrobione na samym dnie poziomów podziemnych...>",
"18011": "<... Co znaczy, że musi być przynajmniej jedno więcej piętro pod nami.>",
"18012": "... Tak. Jest to prawdopodobne.",
"18014": "Ach! Bez dymku! Bez dymku!",
"18015": "<Wtedy myślę, że możemy najpierw rozejrzeć się po tym piętrze...>",
"18016": "<Uh...>",
"18017": "... Yo.",
"18018": "Te zasady przydzielania zdają się irracjonalne, Executive Manager. Zaczynam podejrzewać, że kobieta w toalecie popełniła błąd co do łańcucha komendy.",
"18019": "Ona trzyma tę jedną permanentnie przy twojej służbie, podczas gdy wyjątkowo kompetentnego żołnierza takiego jak ja trzyma bądź wiecznie na ławce, bądź sparowanego z Grzesznikami, których przyczynienia są... kwestionowalne...",
"18020": "A ta jednostka... wciąż pozostaje pod opieką, widzę.",
"18021": "... Dzieciak.",
"18022": "Oh? Wy obcy zeszliście z wyższych pięter, co?",
"18023": "... Można to tak rzec.",
"18024": "Kolejna minuta uwięziony obok tych idiotów trzymających szpilki i sam mogę skończyć jako idiota.",
"18025": "Nigdy nie miałem być tutaj trzymany. Muszę zdobyć Złotą Farbę i ruszyć na górę...",
"18026": "*wzdych* O co mi chodzi... Pozwólcie wyjaśnić sytuację. My Noirs jesteśmy na pełnej czujności teraz. Na pewno zauważyliście, jeśli jesteście z nad ziemi. Rzeczy robią się... coraz bardziej napięte, jakby coś miało zaraz wybuchnąć.",
"18027": "<Teraz już całkiem się z nami skumplował, co?>",
"18028": "Zdaje się, wywnioskował nasz status z przedmiotów, które kupiliśmy i zebrali do tej pory.",
"18029": "<Czyli w gruncie rzeczy wyglądamy, jakbyśmy mieli kasę do szastania, co?>",
"18030": "Trzeba być cichutko-cicho! Igły nie mogą przestać szyć. Król obudzi się-obudzi, dostaniemy burę...",
"18031": "Zamknąć się, rzekłem! Wielkie to pocieszenie martwić się robotą igłą, gdy nie wiadomo, co Rouges wyprawiają tam na zewnątrz!",
"18032": "Widzisz? Idiotom, którzy nic nie wiedzą o tym, co się dzieje poza tym piętrem, jazy aż się trzepią. To dość, by człowieka doprowadzić do szału.",
"18033": "Zanim dojdziemy do tamtego... czy są jeszcze jakieś piętra pod tym?",
"18034": "... Nawet gdyby były, nie byłyby miejscem dla ludzi takich jak my. Czemu pytasz?",
"18035": "Jeśli tamci szaleńcy prawdziwie przeniknęli to miejsce... mogą próbować uniknąć rewizji, udając się dalej pod ziemię. W takim wypadku, pierwszym priorytetem powinno być zablokowanie drogi w dół.",
"18036": "<W takie czasy jestem po prostu ulżony, że Outis nie jest naszym wrogiem.>",
"18037": "Ach tak.",
"18038": "... Wy naprawdę jesteście...",
"18039": "... strasznie bystrzy. Właśnie mnie dreszcze przeszły!",
"18040": "Ale nie martwcie się. Nie znajdziecie żadnej drogi dalej pod ziemię. Słyszałem, że droga została zablokowana dawno temu.",
"18042": "Zdobędę Złotą Farbę, ofiaruję ją naszemu wielkiemu szefowi i udowodnię lojalność Le Noir ponad wszelki spór. Gdy to gotowe, pewnie dostanę też prawo otworzyć własny Noir-sklep. Wzory dla własnej marki mam już w głowie!",
"18043": "Swoją drogą... tamta rzecz, którą nosicie przy sobie. Nie mówcie, że to Złoty Kokon?",
"18044": "... To...",
"18045": "Ooo... to jest fajne czucie.",
"18046": "*screeee*",
"18047": "... Przestań. Raniisz Wriggleya.",
"18048": "Dość. Dotknij jeszcze raz, a ja S.Y.N.—",
"18049": "Ale najpierw... muszę zlokalizować Fałszywy Głos.",
"18050": "... Dlatego cały korytarz jest pod blokadą?",
"18051": "Tak. Rozkaz zszedł z samego szczytu. Niektórzy ludzie przekradli się tutaj, by ukryć i chronić obrzydzenie mówiące Fałszywym Głosem.",
"18052": "Prosiłem o wykreślenie mnie z listy rewizji, lecz zdaje się, że i tak zostanę sprawdzony na równi ze wszystkimi, na wszelki wypadek. To już Le Noir—niezmornie dokładne, bez wyjątków. Istniejemy dla domu towarowego, a to dom towarowy pozwala nam istnieć, tak czy siak.",
"18053": "Hm... Więc zamierzają zrewidować każdą ostatnią osobę tutaj? To zajmie znaczną ilość czasu.",
"18054": "Tak. Dopóki nie złapiemy tamtych drani, żaden z nas nie ruszy się ani o krok stąd. Spójrzcie, przez co tamci szaleńcy przepuszczają porządnych ludzi takich jak my. Jakby samo niepoświęcanie każdej uncji siebie na zachowanie Grand Magasin nie było dosyć złe... Wstyd im, co?",
"18055": "... No właśnie. Naprawdę wstyd im.",
"18056": "Niemniej, przynajmniej miałem to szczęście poznać kilku kulturalnych klientów z nad ziemi, z którymi faktycznie zdołałem utrzymać konwersację. Wy ludzie i ja oboje siedzimy tu uwięzieni, więc... czemu nie skorzystać z szansy i nie pogadać o wyrafinowanych tematach? Zacznijmy od historii Le Noir—",
"18057": "Cii! Cichutko-cicho! Zrobicie hałas, będzie bura.",
"18058": "Zamknij się, ty czołgający się po piwnicach łajdak.",
"18059": "<Czy to nie ten, który szukał rzadkich farb...?>",
"18060": "„Naked”... z Le Noir, Kierowniku.",
"18061": "<Cała sytuacja mogłaby wybuchnąć, gdybyśmy pozwolili Naked zobaczyć Pwie.>",
"18062": "Pwie. Lubisz gry?",
"18063": "Gry...? Nigdy nie grałem w żadną. Co to jest?",
"18064": "To jest, gdy grupa ludzi ustala reguły i gra razem.",
"18065": "Czy... potrzebne są reguły, żeby tak?",
"18066": "Reguły to jak kości, które obkłaszasz mięsem wolności. Zabawniej tak.",
"18067": "Ja... chcę spróbować.",
"18068": "Dobrze. W takim razie „Cichy Deathmatch”.",
"18069": "<Jesteście pewni, że okej, by Pwie grało w tamtą grę?>",
"18070": "To dla A.A.A., oczywiste.",
"18071": "„To dla widowni w każdym wieku, oczywiste”, Kierowniku.",
"18072": "Jest tylko jedna reguła: mówisz, przegrywasz.",
"18073": "Przegrywający śpi bez kołysanki.",
"18074": "... Tylko ty i ja gramy?",
"18075": "... Obcy i Wriggley poczują się pominięci.",
"18076": "Hm... Wtedy Wriggley może dołączyć. To już trójka.",
"18077": "Tamci inni dranie woli umrzeć niż przestać mówić. Przeżyją lęk przed przegapieniem po swojemu.",
"18079": "*scree*",
"18080": "Trójka graczy... Mhm. To działa.",
"18081": "Dobrze. Wtedy... gra startuje teraz, Pwie.",
"18082": "Mmph...!",
"18083": "... S.H.I.T.",
"18084": "Zamieszanie przed nami. Coś musiało się wydarzyć, Executive Manager.",
"18085": "<... Dość pewne, że ostatnim razem tak nie było.>",
"18087": "Ja potrzebuję tamtej Złotej Farby... Przeklęstwo. Nie oczekiwałem, że utknę tutaj...",
"18088": "Z-zaraz! Dokąd myślisz, że mnie zabierasz, ty niższy—p-przestań!",
"18089": "Cichutko-cicho! Chcecie kłutki-kłucie?!",
"18090": "... C.-enzurowane. Wcale nieźle. Dobra robota, Pwie.",
"18091": "... Gah!",
"18092": "Tamten głos... tamta forma... To ty jesteś Fałszywym...!",
"18093": "Głośni-głośni zostali zwyciężeni!",
"18094": "No dobrze... Wy wszyscy, ustawić się w pojedynczą linię. Rewidujemy każdego z was z osobna od rąbka do kołnierza!",
"18095": "<Zmykajmy. Noirs będą roić się w tym korytarzu z minuty na minutę.>",
"18096": "Palette, którą poznaliśmy w Farbiarni..., nie należała do żadnej frakcji i nie okazała nam wrogości.",
"18097": "<Wydawała się tym sortem, co po prostu... płynęła z prądem.>",
"18098": "Czy ja... przegrałem?",
"18099": "Nie. To remis.",
"18100": "Wriggley i ja przerwaliśmy ciszę w prawie tym samym mgnieniu.",
"18101": "Potwierdziliśmy, że więcej poziomów podziemnych istnieje...",
"18102": "Lecz nie mamy drogi, by do nich dotrzeć, i nie wiemy, jak długo Noirs będą nas dalej ścigać...",
"18103": "<... Znam kogoś, kto może zechce nam pomóc.>",
"18104": "Czy można jej ufać...?",
"18105": "<Hm... Co do <i>ufania</i> nie wiem, ale prawdopodobnie nie jest po stronie Noirów.>",
"18106": "Kiedyś była droga, lecz zablokowała ją.",
"18107": "Czemu właściwie chcecie zstąpić głębiej? Skądkolwiek zeszliście, to musi być dużo lepsze miejsce do życia niż tu na dole...",
"18108": "Chcemy ubrać Pwie.",
"18109": "Pwie? Macie na myśli ten dzieciak?",
"18110": "Niech pojmę to dokładnie... Chodzi o to, że ubrania są dla dzieciaka, nie dla was?",
"18111": "Mhm. Potrzebuję ubrań. Ubrań zrobionych ze Złotej Skóry.",
"18112": "... Widziałam mnóstwo ludzi desperacko chcących się ubrać, lecz jest ledwie ktokolwiek, kto chce ubrać kogoś innego...",
"18113": "Zgaduję, że naprawdę jesteście obcy.",
"18114": "No dobrze, wtedy... Zróbmy układ.",
"18115": "Nie, siostro. Ci ludzie nie przyszli kraść moich łez.",
"18116": "Prawda jest taka, że ja też potrzebuję ubrań dla mojej siostry.",
"18117": "Dobre ubrania potrzebują dobrej nici... lecz nie chcę Złotej Motki. Złoto nie jest moim gustem.",
"18118": "Czego chcę, to... czegoś bardziej kolorowego. Motka, która zdoła dobrze chłonąć łzy.",
"18119": "A pod regułami tego piętra, jedynie Kierownik Piętra zdoła mieć motkę tak czystą. Kilka pasm rozdaje się Noirom od czasu do czasu. Jedynie Noirom.",
"18120": "... Denerwująca reguła.",
"18121": "Co w niej denerwującego? Tutaj na dole... to po prostu zdrowy rozsądek.",
"18122": "A jednak, jest ledwie zdrowym rozsądkiem dla nas „obcych”. Co znaczy, że jeśli zabierzemy—przepraszam—<i>przyniesiemy z powrotem</i> motkę od tamtego Kierownika Piętra...",
"18123": "Wtedy otworzysz drogę w dół w zamian, słusznie?",
"18124": "... Naprawdę zrobilibyście to dla mnie, obcy?",
"18125": "No, przyjmuję... Jeśli zdołacie przynieść mi motkę... wtedy tak. Obiecuję.",
"18126": "<Noirs będą blokować drogę. Będziemy musieli najpierw przebić się przez nich.>",
"18127": "M.Q.?",
"18128": "Moja siostra nie jest Mannequinem. Ona po prostu zawsze była nade mną nadopiekuńcza.",
"18129": "Zaraz, wy guys się pocicie? Starajcie się nie kapać na moją paletę. Sól czyni kolory mętne.",
"18130": "... Właśnie umknęliśmy z dość pilnej sytuacji. Na szczęście, zdaje się, Noirs nie stąpnęli tu jeszcze nogą.",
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
print(f"parts_120.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
