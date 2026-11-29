# -*- coding: utf-8 -*-
# fala4 parts_58: Announcer 5620-5715 (tl_input_58; JackPierre_11 5620-5632, Jeanne_56
# 5633-5664, Jun_27 5665-5693, Kira_46 5694-5715).
# Kanon: „ma puce"/„marée basse"/«Nie ma czasu» FR/KR 1:1; Grand Magasin Sisyphe;
# Jeanne = Olbrzymka domu towarowego; Syndykat (Syndicate); Patriarcha na Wschodzie;
# Kira slang gamer: bruh/noob/buffy/HP 1:1, typy obrażeń Kłucia/Cięcia/Obuchowych;
# wielogłos = „- " per linia (EN).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_58.json"
LO, HI = 5620, 5715

RAW = {
"5620": '''„- Składniki wyglądają dziś wyjątkowo żywiołowo.
„- Chyba coś zrobili z mięsem.''',
"5621": '''„- Wyglądają na zmęczone.
„- Właśnie teraz trzeba je ubić, by mięso nie zrobiło się twarde~''',
"5622": '''„- Co? Chyba szykują coś zagadkowego...
„- Chowajmy się.''',
"5623": '''„- Składniki kręcą się w oporach.
„- Im bardziej miotają się, tym mięso bardziej zmięknie. Super!''',
"5624": '''„- Pierre tu~
„- To Jack.
„- Co byśmy dziś ugotowali?''',
"5625": '''„- Składniki przygotowane. Tylko trochę chaotycznie.
„- No~? Cięcie aż do kości to kiepski sposób przyrządzania mięsa na placki.''',
"5626": '''„- Ile sztuk pociętych naraz... J-, Jack! Ty też poucz się czegoś takiego!
„- Mhm. Może.''',
"5627": '''„- Czyż to nie za wiele?
„- No! Łagodniej~ Ostrożnie z kośćmi, bo podamy placki z odłamkami kości!''',
"5628": '''„- Te kawałki mięsa, któreście odłupali? Lepiej je obrobić, zanim je odesłacie.
„- I tak wątpię, by na kościach zostało dużo mięsa...''',
"5629": '''„- Au, au... To musiało boleć.
„- Trzeba było najpierw przywiązać składniki.''',
"5630": '''„- Wy... Naprawdę dacie radę przywieźć składniki?
„- Trzeba będzie przejrzeć kontrakt z dostawcą, Pierre.''',
"5631": '''„- Chwieją się. Umierają.
„- Jeśli już dobije ich koniec, możemy użyć ich jako składników. Co ty na to, Jack?''',
"5632": '''„- Uważajcie, bo staniecie się mielonką, co?
„- Nie przejmuj się, Pierre. To tylko znaczy, że dostaniemy mięso wstępnie ubite.''',
"5633": "Sprawne. Tak jak ty.",
"5634": "Nudny i przewidywalny atak. Jak coś przybite do opakowania w fabryce.",
"5635": "Powiedzmy, że gdy nazbiera się dostatecznie wiele przypadków i w końcu wydostaniecie się na zewnątrz... A, a może byśmy się pobrali? Wtedy nie trzeba by było usuwać cuchnących słów o byłych kochankach — bośmy wciąż byłymi czyms... i świeżo po ślubie.",
"5636": "Czyż nie byłoby prościej zacząć od nowa? To lepsze niż wysilać się w wygranej nie do wygrania.",
"5637": "Kiedy mnie męczy zawrót głowy... włączam muzykę. Zamykam oczy i słucham spokojnie — i po chwili robi się lżej.",
"5638": '''Nie rob takiej miny, ma puce. Gdyby ktoś zobaczył, pomyślałby, że ktoś właśnie umarł.
To przecież... tylko drobne zamieszanie w Cienistym, nieprawdaż?''',
"5639": "Chwyciłaś pomocną dłoń bez wahania. Co teraz będzie, ciekawe? Zdrada? Może nic się nie stanie.",
"5640": "Gdy spędza się dostatecznie długo w lesie nieznajomych, znienacka łapie nagły zawrót głowy.",
"5641": "Och. Czyżbyś postanowiła spędzić ze mną resztę życia? Jaka romantyczna.",
"5642": "Gratulacje, ma puce. Choć ta drobna wygrana nie zmieni, jak to się skończy.",
"5643": "Mimo że przyglądam się temu dzień po dniu... wciąż się nie oswaja. Nic nigdy się nie oswaja.",
"5644": "Choć cykl <i>marée basse</i> i <i>marée haute</i> mojego życia nad oceanem jest niezmienny, zawsze podobały mi się drobne zmiany, które pojawiały się w powtarzalnym widoku. Nigdy nie zmieniają tego, jak kończy się dzień, lecz wyciągają ze pamięci pewne stare zmysły... które lubię.",
"5645": '''Pewnie zdążyliście na mnie spojrzeć, lecz nikt nigdy nie może na mnie spojrzeć — a mimo to co jakiś czas czujecie, żeście spojrzeli. Wiedziecie, jak ludzie nazywają ten przypadkowy i nieodwracalny zmysł?
Nazywają mnie „Nie ma czasu”.''',
"5646": "Czyżby to było... odrobinę zabawne?",
"5647": "Fuhu, chyba rozwinęłaś poczucie humoru, gdy nie patrzyłam? Zapamiętam ten mały popis, ma puce.",
"5648": "Czy to potrzebuje powodu? Po prostu... tak się stoczyło. Nie skutek jakichś szczególnych przyczyn — naprawdę czystego przypadku.",
"5649": "Klienci wkrótce popłyną. Pękający z własnych pragnień, przybijający je... i sprzedający oraz kupujący, co się da.",
"5650": "Z jednego uczyniono dwóch — lecz czy byli oni od początku jednym?",
"5651": "Może na początku byli <i>jednym</i>. Lecz gdy ktoś dostanie rolę, a potem wystąpi na scenę i przyjmie spojrzenia widowni... nic, nikt nie może pozostać „jednym”.",
"5652": "Słońce jest dziś osobliwie przytulne. Dla ciebie chyba zbyt gorące?",
"5653": "Nawet klientom, których każdy aspekt bytu był tak długo ciasno przybity, nie wszystko w Grand Magasin jest znajome. Od czasu do czasu czują tę samą nieznajomość.",
"5654": '''Porzuć te bezużyteczne pytania, które zaczynają się od „dlaczego”.
Jedynie rozczarujesz samego siebie, oczekując, że wszystko ma swoje miodne uzasadnienie.''',
"5655": "Popatrzcie, jak się krzątają; robią się niespokojne. Ostrzeżenie... zagrożenie...? A może zwykła frustracja?",
"5656": "Czy naprawdę trzeba się przedstawiać? Nazywam się Jeanne. To imię Głosu, który łaskawie wybrałam, by się z wami podzielić... i Olbrzymki Grand Magasin.",
"5657": "Znowu ktoś na samo dno, jak się zdaje.",
"5658": "Już teraz prezentują tak gwałtowny chód! Ta wasza nowa koleżanka z pracy będzie wspaniałym klientem Grand Magasin Sisyphe.",
"5659": "Patrząc, jak się rozpada... Wygląda, że przycisk Wyprzedaży Zapasów będzie nam potrzebny prędko.",
"5660": "I tak... zasługują na pochwały za robienie tego, czego chcą. Grand Magasin Sisyphe zaprojektowałam osobiście — byśmy wszyscy mogli być szczerzy wobec swoich najskrytszych pragnień.",
"5661": "Nie smućcie się. To wszystko... to nic ponad bezkierunkowy, zbędny dryf.",
"5662": "A teraz już wiecie, prawda? Miotać się znaczy tylko pogłębiać smutek.",
"5663": "Za kilka dni zatęsknisz za mną, ma puce.",
"5664": "Pozwólcie jeszcze kilku takim gwoździom was przybić, a być może stracicie wszelkie znaczenie, jakie mieliście.",
"5665": "Zbytnio wyprzedza w technice? Skąd ten jest? Mnie też się podoba...",
"5666": "Miękki, jak galaretowaty konnyaku. Tnie się przy samym przyłożeniu.",
"5667": "Tak zwykle kończą się bunty... Tamci albo my — dużo strat po obu stronach. A jednak na końcu zawsze pozostawaliśmy my.",
"5668": "Walczycie bez skupienia, stąd ten widok. Kazałbym chłopcom osłonić tego jednego.",
"5669": "Hm... Nie da się żałować każdej śmierci po kolei. Nie zapomnijcie tylko wznieść później toastu za ich imiona.",
"5670": '''Och, tak. Gdy tylko przebrniemy przez to gówno, będzie wieczór picia! Ha, popatrzcie na te miny — aż świecą.
... Choć, nie, ja nie stawiam.''',
"5671": "Hm... Denerwujecie mnie, tym razem...! Zbierzcie się, no!",
"5672": "Ty, idź tam. Ty, na przednie... A, chyba nie muszę nikogo rozkazywać...? No, cóż... Wracajcie cało, chłopcy.",
"5673": "Dodawanie otuchy w walce nie znaczy nic. Nie przeżyjesz starcia, jeśli nie wychodzisz gotów stracić własnej krwi. Pamiętajcie tylko, by trzymać fokus.",
"5674": "Czujność zachować. Zgodnie z rozkazem od góry, to będzie wasza ostatnia szansa.",
"5675": "To naprawdę denerwuje... Jak wy byłoście szkoleni?",
"5676": "Czemu ty... ha... zamierzasz ścinać pień mieczem...? Używa się właściwego narzędzia do roboty, łby.",
"5677": "Wygląda beznadziejnie... Ale hej, skoro jesteś w Syndykacie, nie wybierasz, kiedy odpuścić.",
"5678": "Dziurawoni na wszelkie strony. Można ich prędko powalić i przejść dalej.",
"5679": "Ha! Popatrzcie na ten odcięty widok. Czym teraz zamierzacie bić, łobuzie?",
"5680": "Wasze chłopaki jednak wiedzą, co robią. Wiedzą, że tego wroga nie pokona się na oślep; obcięcie mu rąk i nóg znacznie ułatwi robotę.",
"5681": "Tamci... przepływ się odwrócił. Chyba ich szef puścił im iskrę.",
"5682": "Wszyscy mają miny jak obgryzione robactwo. Skoro morale tak nisko, to i walczyć im się nie chce...",
"5683": "Słyszę, jak mielicie głowami aż tutaj... Nie próbujcie rozwiązać tego myśleniem, słyszycie? Czujcie to zamiast tego.",
"5684": "Co to... co to w ogóle jest? Mrozi do kości — na pewno nie coś codziennego...!",
"5685": "Yaaawn... Naprawdę trzeba było przychodzić do mnie z tym, gdy wokoło leżądziesiątki nieczynnych podwładnych? ... C, no dobrze. Idę nauczyć ich czegoś o regułach Zaułków.",
"5686": "Po jednym, po dwóch... Ładny nurt. Cóż, ja to... <i>ziew</i>. Może pójdę na drzemkę.",
"5687": "Cholernie... To... hm, przypomina mi naszego Patriarchę, który odszedł na Wschód.",
"5688": "O? Hej, niezłe. Whew... Masz trochę talentu. Napijesz się ze mną później?",
"5689": "Ah, ładne... Tak, ten zna się na rzeczy. Nieźle, nieźle.",
"5690": "Dammit... Jak miałem to przewidzieć? Wycofanie!",
"5691": "Wygląda, że mają swoich ciężkich zawodników... Na razie zbieramy oddech. Haah... Trzeba będzie to porządnie przemyśleć...",
"5692": "... Chłopcy nie wyglądają najlepiej... Hah, wszystko albo nic. Cóż począć.",
"5693": "Co za burdel... Hej, na waszym miejscu wycofałbym ich, by żyć i walczyć innego dnia.",
"5694": "Wjedźcie tam z lewej, i— No i mamy! Teraz to dopiero grasz!",
"5695": "Okej, to przedtem było całkiem mocne~",
"5696": '''Nierówna bójka bywa całkiem wesoła, gdy się w niej siedzi... a z pozycji widza to jakoś mocno przeciętne.
Rzućcie jakieś kanciaste kwestie albo nakarmcie aurę — wyobraźcie sobie, że jesteście ekipą głównego bohatera, rozumiecie?''',
"5697": "Wiesz, czasem, gdy dujesz się z falami Fixerów, masz wrażenie, że nie przegrasz, choć jesteś w mniejszości...? Teraz jest właśnie taki vibe. Powiem tylko: to wygląda na wykonalniejsze niż te cyferki z tej puszki.",
"5698": "Hah... Wiedziałem, że oberwiecie, gdy zaczęliście się popisywać z przodu. Porządnie się położyć i chwilę odpocząć.",
"5699": "... Yo, oni nie umarli. Po prostu padli i zasnęli. Ktoś ich przesunie w bok, czy co? Blokują mi kamerę, ludzie!",
"5700": "Bruh, oni się z wami bawią. Wysoko uważają was za przeciętnych.",
"5701": "Porada od pro — po prostu to strawcie, rozumiecie? ... Ale zanim dojdziemy do podstaw tankowania, musimy najpierw poprawić te wasze garby.",
"5702": "... Powiem tylko: wszystko by się ułożyło, gdybyście słuchali mojego „backseatingu”. Po co w ogóle mnie wzywaliście, skoro i tak nie zamierzacie słuchać...? ... Hę? Nie oczekujcie, że badacze będą się ruszać jak Fixerzy? Uh... no... to... no, fakt, macie rację.",
"5703": "To było tak szczytowe... Dobrze, zrobiłam wszystko, o co prosiliście, ok? Kto przeciw, żebym wzięła te komiksy i magazyny o Fixerach? Nie? Są moje!",
"5704": "No bo czemu nie? Skoro chcecie mi pokazać ich bójkę, to czemu nie obejrzeć, prawda? W samotni i tak nie ma się czym podekscytować.",
"5705": "Te dni... to jedyna rzecz, jaka mi została w życiu, więc chyba zaczęłam się na to czekać. Prawie jak oglądanie filmów o Fixerach, wiesz? ...Szczerze mówiąc, to chyba nawet wciąga?",
"5706": "Proszę, mówcie, że nie zamierzacie zmarnować całego finału jakimś absurdalnym nagłym zwrotem. Nawet szczytowe komiksy są obrzucane, gdy tak się kończą... Jeśli przegrawcie tu, ten wkurzający osobnik w okularach w 100% was opieka.",
"5707": "Stary. O gromy. Stary. Słuchaj. Co ty, do diabła, <i>robisz</i>?",
"5708": "Bruh... Nie Obuchowych, <i>Cięcia</i>! Halo? Wcześniej mówiłam Cięcia, a daliście Kłucia! Myślałam, że niektórzy z was to geniusze? To nie jest takie trudne, nie?!",
"5709": "Wy nigdy komiksów nie czytałyście? To właśnie ten moment, gdy <i>nie</i> wolno się poddawać — teraz pora na super emocjonalne przebudzenie! Wyobraźcie sobie te wszystkie osoby, które będą płakać „to było szczytowe...”!",
"5710": "Bruh, tu, prosto przed wami! Nie, nie tamten — tamten obok ma dosłownie 1 HP! Dobijcie go czy coś!",
"5711": "Jejejejejeja! To jest to, dokładnie to, co powinniście zrobić na początku! Prawie oszalałam z góry, oglądając, jak wy się krztusicie.",
"5712": '''Była taka gra, w którą grałam z tatą, i było w niej coś takiego jak rozbijanie części wrogów... co zwykle była moja robota.
Tata bardziej lubił spamować bajerskie umiejętności niż drążć mechanikę gry.''',
"5713": '''Wszystkie ich buffy to „na siebie”, co? To jakiś samolubny gameplay, stary... Hej, wy też nie macie czegoś takiego?
O, nie macie? No, trudno, chyba.''',
"5714": "Tak, kiedyś uważałam takie debuffy za tanią tchórzostwo. Ale uh... ten zespół LCD, no? No, ten z Kolorem. Nawet gdy rzucali w nas wszystkim, co mieli, tanio czy nie, wciąż wyglądało to trochę... bajersko.",
"5715": "Yo, czy tylko mnie wygląda on podejrzanie? Chyba ładują się, by strzelić jakimś chłamowatym schematem.",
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
print(f"parts_58.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
