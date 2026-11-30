# -*- coding: utf-8 -*-
# fala4 parts_64: Announcer 6197-6292 (tl_input_64; RienSora_54 6197-6212, Rodion_5
# 6213-6241, Ryoshu_42 6242-6274, Samjo_15 6275-6292).
# Kanon: Ryōshū akronimy kropkowe EN 1:1 (P.R.O./S.Y.N.C./C.H./R.M./S.A.N.G.R.I.A./B.B./
# Décadence/F.U.B.A.R./O.T.B./W.T.H./S.D./H.C./S.C./M.T.L./P.B./Nursefathers/Arayashiki/
# Valencina/Callisto/Matthias/Dihui Star/Rien/Clock); rozszerzenia inline = transkreacja
# o tych samych inicjałach (U.I.T.G.A.A.N.=„Uciekajcie! Idioci, Tchórze, Głupcy—Anemiczni
# Awanturnicy, Natychmiast!", T.O.M.A.R.A.N.A.I.=„Ten Ohydny Moment? A Rzecz Aż Nadto
# Akceptowalna, Ironicznie.", U.M.A.I.=„Umyte? Mięso? A, Idealne.", T.R.A.N.C.H.E.S.=„Tnę
# Równo, A Noże: Cóż—Hogi, Eksmisja Świni."); „sztuka skracania" (art of shortening, spójne
# z Pinky 6080); RienSora: Sora jąka, Prescript/Proselytes EN 1:1, 【】 1:1, spork/fp-fpork;
# Rodion krótka i żywa (Dante/Rodya/Vergil EN 1:1); Samjo formalny korpo (Dongrang/S Corp.
# EN 1:1, „nom" 1:1); wieeelogłos = „- ” per EN.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_64.json"
LO, HI = 6197, 6292

RAW = {
"6197": "Zastosowanie takich metod dla tamtej Preskripty to... ciekawy wybór.",
"6198": '''„- S-simply genialne... N-nie sądziłam, że rozwiążecie Preskryptę 【Uczyn ślepych ślepymi】 w ten sposób...!
„- Skoro ich ramiona zostały usunięte, ich los został zapieczętowany dla wykonania waszej następnej Preskripty.''',
"6199": "... Musi być coś, co macie wypełnić, skoro obarczono was tak surowymi próbami.",
"6200": "*chuckle* Jakie przyjemne miny. Czemu nie zwolnić i pocieszyć się tym widokiem?",
"6201": '''„- Rada odemnie—świat nie jest podzielony tylko na widelce i łyżki... Złączenie ich też może być odpowiedzią.
„- Jak fp-fpork?
„- Poprawnie. Jak spork.''',
"6202": "*beep* 【Oddech płynie odwrotnie, starannie złóż ranę, by nie rozkwitała, i otwórz bramy dźwiękiem starszym niż kość.】",
"6203": "*beep* 【Oddech tamtej strony. Złożona rana. Odległy dźwięk. Otwarte bramy.】 U-uważajcie.",
"6204": '''„- Wsparcie dla Proselytów... Ah, b-byłoby tak miło mieć Pana Riena przy sobie przy takiej Preskrypcie...!
„- *beep* ... Daj mi znać, gdy będziecie gotowi. Zdaje się, że mam wam towarzyszyć.
„- P-pan otrzymał tę samą Preskryptę co ja, P-Panie R-Rien...?! Ah... Po raz kolejny W-wola Prescriptu zbiegła się z moją. Hehe.''',
"6205": "T-to smutne, ale wasza ś-śmierć była nieunikniona.",
"6206": '''„- Whoa... To było t-tak cool!
„- Chyba wkrótce otrzymają tkaninę, by wydłużyć swoje płaszcze.''',
"6207": "Nie pozwólcie, by to strużyło wasz umysł. Człowiek potrzebuje cierpienia innych, by się rozwijać.",
"6208": '''„- Wy po prostu wykonywaliście Preskryptę daną przez Wolę Miasta. Nie trzeba być tak przesadnie wyniosłym, by odczuwać takie zawiłe emocje jak wstyd czy wyrzuty moralne, prawda?
„- R-rozumiem, jak przykro wam musi być z ich powodu, ale P-Prescript <i>musi</i> zostać wykonany, niezależnie od wszystkiego.''',
"6209": "Moje... Wyciągnęliście przegrywający los.",
"6210": '''„- Czy wiecie, co zostaje z tych, którzy zawiedli w ochronie tego, co musieli chronić?
„- N-nie wiem...
„- ... Nic. Stają się pustą łupiną, wydrążoną na wskroś.''',
"6211": "*beep* J-jestem p-przepraszam... Chcę pomóc, ale Wola P-Prescriptu mówi, że n-nie powinna.",
"6212": '''„- Hm. Chyba najlepiej zacząć przygotowania do powrotu do domu.
„- T-tam wciąż zdaje się zostawać trochę n-nadziei, choć wygląda to p-późno cienko.''',
"6213": "Oh~ Zmyślne, Dante! Naprawdę dobre!",
"6214": "Perfekcyjne trafienie! Dobre się to oglądało~",
"6215": "Mmm~ Możemy to ogarnąć i wrócić do busa w mig, co?",
"6216": "Eegh... Mogliście spróbować uniknąć tego jakby, tak!",
"6217": "No proszę... Dante... Chyba macie robotę do zrobienia, co...?",
"6218": "Ohh... Jestem pełna energii! Dante! Ruszajmy i połóżmy ich!",
"6219": "Mm... Moi kumple nie mają się najlepiej...",
"6220": "Aight~ Zrobimy to prędko i pójdziemy się najeść, ok~?",
"6221": "Kto pierwszy skończy, dostaje coś pysznego! Oczywiście~ rachunek pokrywa firma!",
"6222": "Mam złe przeczucie... Haah, to może być mój ostatni oddech dla tego życia...",
"6223": "Mmh... Chyba nawet ja bym tego nie zrobiła... Zmęczony, Dante?",
"6224": "Jesteście pewni, że tak się to robi...? Nie wyglądało to, by w ogóle bolało?",
"6225": "Huuh, możemy przegrać, jeśli się nie położymy... Dante, masz jakieś dobre pomysły?",
"6226": "Tam! Tamten się przewraca!",
"6227": "Yeah! Rozbita część!",
"6228": "Fuhu, popatrzcie na to, całe poszarpane! To mu dokuczyło, co?",
"6229": "Ngh... Robią się wszyscy rozpędzeni, chyba jedli mięso...?",
"6230": "Popatrzcie na nich, wszyscy wywiani i pomieszani. Żołądek przewrócony?",
"6231": "Hej, tamten... coś szykuje, prawda?",
"6232": "P-Podchodzi wielki... Dante! Musisz powiedzieć pozostałym!",
"6233": "Ah, ah. Gadam do tego? Cześć~ Jestem Rodya~",
"6234": "Nice! Jeden mniej!",
"6235": "To wszystko jednym wymachem~! Całkiem cool, co?",
"6236": "Wow~ To był jeden diabelski atak. Godny uczczenia, nie uważacie~?",
"6237": "Byliście niesamowici przed chwilą~ Założę się, że nawet ten nadęty Vergil będzie musiał was docenić.",
"6238": "O Boże! Nie bolało...?",
"6239": "Tamten kolega wygląda, jakby miał jedną nogę w grobie... Będzie okej?",
"6240": "Wszyscy oni będą mielonym mięsem na końcu... Nie ma lepszego sposobu?",
"6241": "Yikes... Wszystko okej? Tracicie dużo krwi.",
"6242": "Oh? P.R.O. W takim razie przypuszczam, że P.E.R.",
"6243": "Oto jak się poprawnie W.A.W. przeciwko temu wrogowi.",
"6244": "... Nieinspirujące. Ale nawet nudna, monotonna bitwa taka jak ta może być doprawiona właściwym rodzajem sztuki. Hmph. Gdzie doniosłe brawa?",
"6245": "... Nieinspirujące. Ale nawet nudna, monotonna bitwa taka jak ta może być doprawiona właściwym rodzajem sztuki. Heh. Gdzie doniosłe brawa?",
"6246": "Arayashiki, miecz zasługujący na moje \"ILY\"—od niego zaczyna się nić wskazówki, która doprowadzi mnie do tego, co straciłam. Nie zagadujcie mnie tym paskudnym errandem dzieciaka. Zmusicie mnie do niepotrzebnego wyciągnięcia miecza, a rozerwiem was także I.L.Y. na strzępy.",
"6247": "Na nogi, zanim dokończę tego cyga, albo przyjmę, że umarliście i zrobicie S.Y.N.C. dla czystego końca.",
"6248": "C.I.D.E.... a następnie Clock przejdzie przez piekło, by zmusić was do rinse and R.",
"6249": "D.L.I. Nursefathers nie byli inni. Dawali mi swoją czułość tylko, gdy mi się im chciało.",
"6250": "Spirale. Okowy. Luźne końce, które miałam zawiązać w Domu Pajęczyn. To nie ma się nijak do tamtego... Ale nadal zostawia nieprzyjemny posmak.",
"6251": "Ja także zawiodłam, by spełnić choć jedno z moich długo noszonych pragnień. Nie zabiłam Nursefathers własnymi rękami, nie ochroniła tamtego czegoś, co wiem, że było cenne. Cóż, T.O.M.A.R.A.N.A.I. Ten Ohydny Moment? A Rzecz Aż Nadto Akceptowalna, Ironicznie.",
"6252": "Mówią U.M.A.I.... Umyte? Mięso? A, Idealne. Cóż, mięso zawsze jest niepodważalnie idealnym wyborem pokarmu, ale mam dość. Żadnych straganów w pobliżu sprzedających ten J.F. «cukier smoczej brody»? Hm, jest. No to zdecydowane—dziś menu na kolację L.C.B.T. to arbuzy i cukier smoczej brody.",
"6253": "U.I.T.G.A.A.N. Heh. Uciekajcie! Idioci, Tchórze, Głupcy—Anemiczni Awanturnicy, Natychmiast! Hmm? Co to za mina? Czy naprawdę myśleliście, że da się mnie oswoić jak tamtych, których kolej nadeszła przede mną — jak G., R., S., Y., albo I., H., D.Q., H.?",
"6254": "Nie tylko H.C. i S.C. gapią się na mnie... reszta z was też zaczęła. Będziecie tak ukradkiem zerkać na mój miecz, to zrobimy S.Y.N.C., każdy z was.",
"6255": "*puff* Wciąż tak pewny siebie, Clock? Ta narastająca suspensja wybuchnie jak petarda, zanim zdążycie doliczyć do trzech. Jeden... Dwa...",
"6256": "Skąd zaczerpnęliście tę avant-garde brednię? Hah. Ciekawe.",
"6257": "W.T.H.? I czemu te miotające się ramiona? Próbujecie stoczyć bójkę pięściami z duchem czy coś?",
"6258": "Jakieś plany zapasowe? Cóż, nie ma to znaczenia, nawet jeśli nie. Skoro i tak prawie F.U.B.A.R., błysk nagłej inspiracji może tu dostarczyć odrobinę wartości estetycznej.",
"6259": "... Zamrozić się na miejscu. Śmiejcie się poruszyć palcem, dopóki ktoś was znów nie otaguje.",
"6260": "Przecięliście to burzące oko porządnie i czysto. S.A.N.G.R.I.A. rzeczywiście.",
"6261": "Gałka oczna Valenciny, ukochany miecz Callisto, ramię Matthiasa, język Dihui Star, twarz Riena. Upewniłam się, że przecinać każdy pojedynczy burzący oko element, gdy opuszczałam to miejsce—by nie musieć się z nimi mierzyć przy powrocie.",
"6262": "Tsk, przeczuwałam. W.A.—ale róbcie co chcecie, to S.D.",
"6263": "Szarżowanie na naszą ekipę B.B. w takim stanie... Co to, jakiś marny eksponat ruchu artystycznego Décadence?",
"6264": "Rozwiązywaliście kiedyś zagadkę? Prosto jak drut, jeśli utrzymujecie S.T.E.P., jak muzyka albo taniec. Przetrzymujcie tym C.H. jakby od tego zależało wasze życie, a rozwiązanie samo się pokaże.",
"6265": "Hah. Zamiarzają wystawić swój ruch firmowy—nie ma powodu odmawiać widowiska. Przypasujcie swoją wskazówkę minutową, C.H., i nie zdejmujcie «ocz» z ich występu choćby na minutę.",
"6266": "Powierzanie mi R.M.... Na pewno jesteście przygotowani na to, co wyjdzie z moich ust? Bardzo dobrze. Pokażę wam prawdziwą, oryginalną sztukę skracania.",
"6267": "Cóż? Ludzie zwykle wyglądają znacznie lepiej «skrócony», nie sądzicie?",
"6268": "*whistle* To dopiero wystawa sztuki stworzona dla oczu.",
"6269": "Oho? W końcu wznieśliście się ponad poziom M.T.L. S.C., co?",
"6270": "T.R.A.N.C.H.E.S. Tnę Równo, A Noże: Cóż—Hogi, Eksmisja Świni.",
"6271": "Przestańcie mówić nudne rzeczy typu «Co teraz robimy?». C.H.I.C.K.—Teraz jest czas P.B.",
"6272": "Obwinianie sytuacji, której nie zmienicie, to najbezcelowsza rzecz na świecie. Jeśli chcecie się sprzeczać o słuszności, zróbcie to, gdy wrócimy O.T.B.—battle royale.",
"6273": "Pokrajani jak te kiełbaski w kształcie ośmiornicy, jakie kiedyś robiłam.",
"6274": "Haha... Kompletny i totalny chaos—a Shuraba. Czy bycie zaganianym do kąta za każdym razem zainspirowało tę sympatię dla brudnej i mrocznej estetyki artystycznej, hm?",
"6275": "Dość skuteczny atak. Widzę, że moje rozkazy zostały perfekcyjnie wykonane.",
"6276": "Imponujące uderzenie. Chyba tak czułoby się home-run, gdybym był baseballistą wielkiego Miasta.",
"6277": "Pracownicy są w korzystnych warunkach. Oh, Dyrektor Dongrang właśnie powiedział nam, że zabierze nas wszystkich na elegancką kolację firmową, jeśli wygramy tę bitwę. Będzie prime wołowina importowana prosto z S Corp.",
"6278": "Uwaga. Niektórzy pracownicy wyglądają dość rozczochrani. Oh, przy okazji, jestem całkiem gotów zaoferować 30% zniżki na naszą kolekcję ampulek regeneracyjnych.",
"6279": "Raczej nieprzyzwoite. Pracownik jest całkowicie martwy. Zgodnie z polityką naszej firmy będziemy holdować dwugodzinną minutę ciszy dla zmarłego.",
"6280": "Jesteście teraz wszyscy pod wpływem pozytywnego efektu. Cóż, nie z mojej sprawy, ale... proszę i tak korzystać.",
"6281": "Jesteście teraz wszyscy pod wpływem negatywnego efektu. Trzymajcie gardę, albo przygotujcie się na wymordowanie.",
"6282": "Jak doskonale wiecie, nie jestem zbyt zdatny do zapewniania wsparcia emocjonalnego. Prędkie rozwiązanie zawsze jest preferowane nad słodkimi, ale pustymi słowami współczucia, prawda?",
"6283": "Kupiłem po drodze trochę placków otuchy na rozkaz Dyrektora Dongranga, ale przypuszczam, że nie jesteście w żadnym stanie, by je konsumować. Proszę cieszyć się nimi zastępczo przeze mnie. (nom)",
"6284": "Tak, jeden z waszych sojuszników (dźwięki żucia) prawie umarł. (więcej dźwięków żucia). Mm... Placek o smaku pieprz chili sałata curry ma zdecydowanie najlepszy profil smakowy.",
"6285": "Pozwólcie się odparować. Wasz atak był całkowicie nieskuteczny. Najwyraźniej tak się dzieje, gdy odwrócę wzrok choćby na sekundę...",
"6286": "Tamten atak nie odpowiadał typowi ataku, na który wróg jest słaby. Gdybym musiał dokonać porównania, porównałbym waszą strategię do skoku na głowę do niewyobrażalnie głębokiego basenu.",
"6287": "Wróg ma przewagę... ale nie ma potrzeby martwić się. Pokażę wam, jak udało mi się zdobyć nam nagrodę Departamentu Miesiąca.",
"6288": "Jest tam niepewnie chwiejący się wróg. Możecie łatwo powalić ich szybkim stuknięciem w czoło.",
"6289": "Rozbiliście część. Powiedziałbym, że wróg jest teraz jak smażony kurczak bez udka. Trudno o coś gorszego, prawda?",
"6290": "Jeden z waszych wrogów ma rozbite części. Skierujcie tam ataki.",
"6291": "Coś wzmacnia wroga. Ale pamiętajcie: w każdej grozie czeka okazja do znalezienia. To cytat, którym przeszedłem przez przeglądy dokumentów 43 różnych spółek.",
"6292": "Wróg jest w niekorzystnej sytuacji. To doskonała pora, by zadać im cios w plecy.",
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
print(f"parts_64.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
