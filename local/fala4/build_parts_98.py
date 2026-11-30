# -*- coding: utf-8 -*-
# fala4 parts_98: RPGSystem 138 seq (14911-15049) — kramarka w rozpaczy (kokon czerwonych dłoni),
# narady ciąg dalszy (tortura?), głowa Meursaulta otwarta przez Alterationist („szuflady”),
# Enthralled Noir EN 1:1, „wycofanie” produktów marki, drogość/rynkowość, Jeanne: śmierć
# w symulacji jest ostateczna, B1 dla świeżego startu.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_98.json"
LO, HI = 14911, 15049

RAW = {
"14911": "To nie tędy droga do kramarki, Kierowniku.",
"14912": "Bądźcie ciiiiiiiiszy... Bądźcie ciiiiiiiiszy...",
"14913": "Połóżcie wasze głupie pożądania... do spoczynku...",
"14914": "Słysząc nasze kroki, kramarka obraca się twarzą do nas, nieco się jąkając przy tym.",
"14915": "W-wróciliście... Co tam znaleźliście, w pokoju Ogłoszeń Publicznych? Czy znaleźliście odpowiedź na moje pytania?",
"14916": "Znaleźliśmy <i>coś</i>, chyba, ale...",
"14917": "Oczywiście... Wiedziałam, że musiał być powód! Głos nie wycofałby swego spojrzenia z pobożnej Rouge jak ja... Nie po tym, jak poświęciłam całe moje życie i więcej na obdzieranie Złotej Skóry z Grand Magasin...",
"14918": "Oh... to jest...",
"14919": "<i>Ubeeerz... Pożądanie... Im bardziej jesteś ubeeeerany... tym wiiiiięcej ty jeeeesteś uuuuuubeeeerany...</i>",
"14920": "Kramarka powoli kurczy się w sobie, aż zwija się w pozycję płodową.",
"14922": "Czy wszystko jest... w porządku?",
"14923": "Przyprowadziliście mi jej Głos.",
"14924": "Cały ten czas, to było tylko zdanie wypowiedziane eony temu...? Grane w pętli... w pętli... w pętli...",
"14925": "... Nie, NIE!",
"14926": "Nie, to nie może być prawda. Głos czuwa nade mną. To tylko próba mojej wiary, to wszystko, czym to jest...!",
"14927": "Cś. Co za głąb.",
"14928": "Oddałam swoje oczy za to? Dałam się przybić do podłogi za to?! Żeby skazać mnie na wieczność czekania, na odpowiedź, która nigdy nie nadejdzie...",
"14929": "Nie, nie... Muszę znów intonować jej mantrę, jej Głos...",
"14930": "Nagle pasma czerwonych dłoni wyrastają z niej, ogarniając ją warstwami warstw błony rącznej.",
"14931": "C-c-co...?!",
"14932": "Ramiona puchną od tego, splocie się w złożoną sieć dłoni obejmujących dłonie.",
"14933": "Otaczając ją jak kokon, izolując ją od opowieści z zewnątrz.",
"14934": "Byty, które niektórzy zowią „bogami”... Mają zwyczaj porzucać tych, którzy trzymają się ich najrozpaczliwiej.",
"14935": "<... W końcu prawda była dla niej za bardzo, by ją przyjąć.>",
"14936": "Narada. Czy wciąż trwa?",
"14937": "Kiedy?",
"14938": "Kiedy...?",
"14939": "Kiedy to było znowu?",
"14940": "Kiedy był początek, kiedy jest zakończenie?",
"14941": "... Czy ty też zaczynasz widzieć zalety tortur, Kierowniku?",
"14942": "Teraz łapiesz.",
"14943": "Narada? Wciąż trwa! Nie skończona.",
"14944": "Czy możesz rozważać tę samą opcję, którą ja?",
"14945": "Możesz być.",
"14946": "Hm. Dobrze. Widzę, że czynisz całkiem postępy.",
"14947": "<Cz-co... Co? O czym wy dwóch rozmawiacie?>",
"14948": "Udajmy do sklepu Alterationist, Kierowniku Wykonawczy.",
"14949": "Prawe ramię oddało głos sprzeciwu...",
"14950": "... a tkanina wierzchnia nie zdołała przekonać podszewki.",
"14951": "... Często przechwytywałem i rozszyfrowywałem zakodowane wiadomości podczas Wojny, ale...",
"14952": "... nieważne jak złożone były ich szyfry, mogliśmy polegać na wpisanym zamiarze „ukrycia” czegoś, by rozpocząć proces dekodowania.",
"14953": "<Ale dla tych dwóch... ten dziwny, zakodowany sposób mówienia to po prostu to, jak naturalnie się komunikują.>",
"14954": "Być może torturowanie ich dałoby dalsze sposobności, by zidentyfikować wzorce, wedle których możemy—",
"14955": "Z-zaraz, Outis. Pozwól, że spróbuję znowu.",
"14956": "W takim razie... kiedy ta „narada” się skończy?",
"14957": "Witaj z powrotem, obcy z opadającymi szwami ramion.",
"14958": "Ty tam. Ta twoja głowa... jak fascynująca.",
"14959": "Powoli obraca się ku Meursaultowi.",
"14960": "Mogę rozdarć i podkopywać się w twojej głowie przez chwilę? Pozwól mi to zrobić, a mógłbym dać ci lepszy układ za moją parę nożyczek.",
"14961": "<i>Rozdarcie jego głowy?!</i>",
"14962": "Nie martw się, jestem najlepszą Alterationist w całym Grand Magasin. Pęknięte szwy? Rozdarta podszewka? Oddaj mi to, a zaszewuję i załatam z powrotem do bezbłędnej perfekcji.",
"14963": "Gdy skończę oglądać, mógłbym zaszewować twoją głowę z powrotem, nie zostawiając choćby poluzowanej nitki. Jak ci to?",
"14964": "Odrzuciłbym tamto twierdzenie bez mrugnięcia okiem, gdybyśmy byli na zewnątrz, lecz wewnątrz Sisyphe, gdzie wydarzenia i komunikaty są zależne nie od ich materialności, lecz ich znaczenia symbolicznego...",
"14965": "To raczej nie będzie problem, Kierowniku.",
"14966": "Zdaje się, że chce jedynie zajrzeć w moją głowę.",
"14967": "Mogę to naprawić w mgnieniu oka, obcy. Potrzebuję jedynie przestawić szewstwo twojej kurtki na lekko poluzowany układ...",
"14968": "<No dobra, czemu nie.>",
"14969": "Um... Właściwie, chciałem zapytać, czy moglibyśmy kupić od ciebie parę nożyczek? Widzę niektóre, które wyglądają całkiem dobrze naostrzone...",
"14970": "Widzę w twoich oczach pożądanie, by <i>ciach-ciach!</i> Podoba mi się ta mina.",
"14971": "Mam nożyczki, tak. Lecz widzę w twoich oczach, że nożyczki na ekspozycji nie tym zajmują cię." ,
"14972": "Zgodnie. Para nożyczek, której potrzebujemy, jest znacznych rozmiarów.",
"14973": "Para nożyczek, którą dzierżę, nie jest narzędziem, którego jestem skory się rozstać lekko, chyba że miałbyś zaoferować mi wielkie wiele gałek ocznych.",
"14974": "Czy nie pojąłeś z naszej ostatniej wizyty, że nie jesteśmy dokładnie przepełnieni gałkami ocznymi? Jeśli i tak robisz tę samą propozycję, to...",
"14975": "... Ah, rozumiem. Zapraszasz nas do negocjacji.",
"14976": "Zgodnie. Dla przykładu... „rozrywka” może być ceną.",
"14977": "Aha... Tak więc tak wyglądasz w środku.",
"14978": "Fascynujące użycie tego elementu. Tak szczegółowe i sztywne! Prawie jak kołnierzyki dobrze wyprasowanej koszuli.",
"14979": "Oh, co tu jest...? Starannie złożyłeś i schowałeś coś głębokiego i upartego w tym ciemnym kącie...\\nTak ciekawa jestem, by zajrzeć, że wbrew kodeksowi Alterationist byłoby grzebać w twoich szufladach bez zgody. Trzymam to porządnie zamknięte.",
"14980": "Dzięki za podgląd. Teraz siedź spokojnie; zaszewuję cię zaraz z powrotem...",
"14981": "<Wszystko w porządku?>",
"14982": "Poza lekkim dyskomfortem od zadyszki, jest ze mną w porządku.",
"14983": "Ah, czujesz się trochę oszołomiony? Nie martw się, powinno przejść po chwili.",
"14984": "Dziękuję. Wnętrze twojej głowy było... jak to ująć? Ekscytujące w sposób, w jaki nie doświadczałem od dawna.",
"14985": "To więcej niż nadrabia koszt gałek ocznych moich Nożyczek. Weź je ze sobą w podróż, teraz.",
"14986": "N-no, to. Masz na myśli toaletę, prawda?",
"14987": "Nasz dostęp do Źródła zdaje się być zaskoczeniem również dla tych.",
"14988": "<Co znaczy, że nieświadomie naruszyliśmy jedno z „zmysłów wspólnych” wewnątrz Grand Magasin...>",
"14989": "Czemu mamy być zaskoczeni? Nie możemy po prostu wskoczyć na schody ruchowe kiedy chcemy, ani nie możemy wejść do Źródła.",
"14990": "Pamiętasz, co stało się w zeszłym sezonie? Jeden z pracowników zrobił się zbyt niecierpliwy i postanowił kupić nową torbę piętro wyżej... zanim choć jeden sezon minął. Wybuchł jak balon w momencie, gdy wstąpił na schody ruchowe.",
"14991": "O... Dobrze...",
"14992": "Jest w was wyraźnie coś specjalnego, drodzy klienci. Czy zatrzymaliście się też w sklepie Rouge obok naszego?",
"14993": "Tak, zatrzymaliśmy się. W drodze tutaj.",
"14994": "Czy zauważyliście coś... <i>osobliwego</i> przy kramarce tam?",
"14995": "Powiedzcie nam, co tam się stało, a pozwolimy wam kupować z naszej marki po bardzo rozsądnych cenach, normalnie zarezerwowanych wyłącznie dla klientów VIP.",
"14996": "Jak przeszliście przez Two-piece? To na nic gałki oczne, które zapłaciliśmy za trochę spokoju...",
"14997": "... Zniżka, w zamian za informacje... Niezachęcająca ofera nie jest.",
"14998": "Outis spojrzała w moją stronę z pytaniem o pozwolenie na przemówienie. Skinąłem lekko.",
"14999": "Po naszym przybyciu zastaliśmy kramarkę przy ścianie sklepu Rouge, tonącą w rozpaczy, ogłuchłą na wybrzmiewający Głos jej wiary.",
"15000": "Wahahaha! Taka jej kara.",
"15001": "Głos, który ponaglał Rouge, by obdzierały Złotą Żywicę—niech się czci jego obecność—ze ścian, stawał się coraz niestabilniejszy, co? Nie dziwota, że byli ostatnio tak rozweseleni w gniewie.",
"15002": "Dobrze, no... Co stało się potem?",
"15003": "Hmmmm... Coż takiego...? Moja pamięć zdaje się mnie nagle zawodzić. *kaszlnięcie* Ciekawe, co mogłoby ją odświeżyć...",
"15004": "Pamiętam. Kramarka—",
"15005": "—<i>*KASZLNIĘCIE*</i> Kramarka poprosiła, byśmy udali do pokoju Ogłoszeń Publicznych, gdzie Głos brzmiał bliżej. Lecz być może jeszcze bardziej „rozsądna” korekta ceny byłaby dokładnie tym, czego potrzebuję, by podziałać na moją pamięć.",
"15006": "Ciekawe, gdzie ta... opowieść mogłaby pójść dalej...?",
"15007": "Kto was posłał? Skąd pochodzicie?",
"15008": "Mm. Rozumiem.",
"15009": "Naprawdę? Naprawdę zostawicie nas na zawieszeniu?",
"15010": "Dobrze, <i>dobrze</i>! Damy wam jeszcze stromszą zniżkę. Pospieszcie się, co stało się potem?",
"15011": "Po krótkim szukaniu natrafiliśmy na... <i>TAŚMĘ MAGNETOFONOWĄ</i>. A gdy odtworzyliśmy taśmę... <i>oh, nie uwierzycie...</i>",
"15012": "No...? Dalej!",
"15013": "... To było nagranie Głosu, którego Rouge szukały od zawsze.",
"15014": "... Nagranie? Wahahaha! Jaki żałosny, antyklimaksowy koniec! Idealny dla tych nic nie wartych!",
"15015": "Więc Głos, którym czczyły tak żarliwie, okazał się niczym więcej jak obdartą <i>taśmą magnetofonową</i> kręcącą się w jakimś nędznym kącie. Naprawdę, żałosny koniec dla tych heretyków.",
"15016": "Uh... Nikt nas nie posłał. Po prostu niejako zabłądziliśmy tu z pierwszego piętra, jeśli to ma znaczenie...",
"15017": "Jesteście z pierwszego piętra? Bez sensu. Jak długo tam byliście?",
"15018": "Pozostawaliśmy na pierwszym piętrze aż do końca zeszłego sezonu.",
"15019": "... Potrzebowaliście tylko jednego sezonu, by wspiąć się z pierwszego piętra na trzecie? Jak?",
"15020": "Uh... Po prostu używaliśmy schodów ruchowych... Ruszaliśmy się też przez toaletę, jeśli to się liczy...",
"15021": "... T-ta toaleta...? Czy mogli mieć na myśli Źródło...?",
"15022": "Jesteście pewni, że mówicie o Źródle? Tym z toaletami i umywalką i—",
"15023": "Enthralled Noir",
"15024": "Ooh... Jak ciepło...",
"15025": "Chcę po prostu usiąść tu... i wygrzać się w tym świetle...",
"15026": "Co z nimi nie tak...?",
"15027": "Był skok Noirów okazujących dziwne zachowania ostatnio, intonujących sobie dziwne mantry...",
"15028": "Zmienione dusze, mówię. Nie ma innego wyjaśnienia czemu ktokolwiek by odmówił świętego Głosu i dał się kusić innemu.",
"15029": "Nie rozumiem czemu to problem, jednakowoż. Co jest nie tak z robieniem wielu sprzedaży?",
"15030": "Co jest nie tak z robieniem— Oh, to śmierć marki!",
"15031": "Ubrania, które może nosić każdy bachor, nie krzyczą akurat „Luksusowy artykuł”, prawda? Musimy zostawić jak najmniej dowodów na to, że nasza marka jest pospolicie popularna, jeśli chcemy mieć choć najmniejszą szansę bycia uznanymi za Haute-couture.",
"15032": "Dlatego też chcielibyśmy ogłosić „wycofanie” naszych produktów. Jedynie odłożyliśmy je z braku odpowiedniego materiału i personelu, ale teraz jest ten czas.",
"15033": "Te bełkotliwe szalenie nie zasługują na miano Noirów, a tem bardziej na noszenie naszej marki! Zróbcie to za nas, obcy, a sprawimy, że się to opłaci. Jesteśmy gotowi dać wam coś prawdziwie <i>nadzwyczajnego</i>—bez opłat, oczywiście.",
"15034": "Przyznać się muszę, że to... kusząca ofera.",
"15035": "... Moment. Chcielibyście usunąć ich za nas, obcy?",
"15036": "... „Usunąć”, mówicie? Chcecie, byśmy zlikwidowali ich?",
"15037": "Powiedzmy, że ogłaszamy... Hm. Tak, „wycofanie” naszych produktów.",
"15038": "Zastanawialiśmy się od dłuższego czasu—czym dokładnie jest to, czego nam brakuje, że wciąż nie wolno nam dołączyć do Luxury Hall?",
"15039": "Lecz teraz wiemy: by dołączyć do rzędów prawdziwych marek Luksusu, nasze produkty muszą być skrajnie ekskluzywne. Czego nam brakuje to... rzadkość.",
"15040": "Rzadkość?",
"15041": "Potrzebujecie więcej niż tylko wozu pełnego gałek ocznych, by kupić Luksusową odzież. Jest proces do tych rzeczy—warunki i postanowienia, prestiż, jak bardzo chcieliśmy kupić od nas...",
"15042": "Lecz nie byliśmy w tym sprytni. Byliśmy głupi, pozwalając naszemu produktowi rozprzestrzeniać się szeroko i daleko... A teraz, zanadto wielu klientów nosi naszą odzież w Sisyphe.",
"15043": "Patrzcie, tamten go nosi! I jeszcze jeden, tam! Zarozumiali, marni idioci, którzy myślą, że stali się kimś tylko dlatego, że przyozdobili się naszą metką. Nasza cała baza klientów jest pełna uprawnionych pospólczeń, niegodnych nosić choćby jednej sztuki marek Luksusu... To ich wina, że kojarzeni jesteśmy z tanim śmieciem!",
"15044": "<color=#ebcaa2>Dla ludzi tego domu towarowego umieranie oznaczało niegdyś odesłanie do B1 dla świeżego startu. Śmierć była jedynie kolejnym początkiem.</color>",
"15045": "<color=#ebcaa2>Ale teraz... śmierć jest ostateczna. Umierają? Znikają. Śmierć stała się, w prostych słowach, końcem.</color>",
"15046": "Co dzieje się z ich fizycznymi ciałami w N Corp., gdy zostaną zabici w tej symulacji?",
"15047": "<color=#ebcaa2>Co sądzisz? Oczekujesz, że ich ciała będą nietknięte, gdy umysł został unicestwiony?</color>",
"15048": "<color=#ebcaa2>Wy i wasi przyjaciele zdajecie się być wyjątkiem od tej reguły, jednakowoż. Musi to mieć związek z kimś... albo czymś spoza Grand Magasin. Początkowo zakładałam, że to byt, z którym byłam już zaznajomiona, lecz nie zdaje się to być ten przypadek. Będę musiała pogrzebać trochę głębiej, by mieć pewność.</color>",
"15049": "<color=#ebcaa2>Jakiś pomysł, co to mogłoby być, Meursault?</color>",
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
print(f"parts_98.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
