# -*- coding: utf-8 -*-
# fala4 parts_94: RPGSystem 138 seq (14351-14490) — floor-3-b koniec pętli: „stagnacja”,
# Jeanne o Liquidacji (T Corp., Lobotomy Corporation, restart pamięci), 4 Olbrzymy,
# Noiry wrogowie (Dyrektorka Marki),Alterationist przygotowana na ścięcie, snip-snip.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_94.json"
LO, HI = 14351, 14490

RAW = {
"14351": "<Był tam... kokon, o który dbały Rouge.>",
"14352": "Rozdarliśmy go gwoździem i zabiliśmy istotę, która z niego wypełzła.",
"14353": "<Tak. Wtedy... Noiry przejęły Grand Magasin... uruchamiając proces Liquidacji. Co znaczy...>",
"14354": "Koniec Grand Magasin, którego doświadczyliśmy, był ostateczną „stagnacją”.",
"14355": "Wszelkie życie w domu towarowym zostało skonsolidowane w jeden cel: stać się filarami dla przedłużenia jego istnienia...",
"14356": "W Grand Magasin płynęła wieczność, pozbawiona jakiejkolwiek zmiany—nawet zakupów.",
"14357": "A gdy wieczność nadchodziła i mijała, wszystko stawało się zintegrowane, płynnie asymilowane ze ścianami Grand Magasin.",
"14358": "W końcu nie przetrwało nawet najmniejsze poruszenie. Wszystko stopiło się ze wszystkim i wszystkimi... także z nami.",
"14359": "Gdybym tylko nie rozdarł i nie wyrwał tamtej istoty z kokonu...",
"14360": "Głos was przywołuje... Przywołują tam obcych do Luxury Hall. Obiecana godzina przebudzenia jest blisko...",
"14361": "<Zejdźmy na dół, Meursault.>",
"14362": "Zamiaracie sprzymierzać się z Rouge, by wspiąć się po Grand Magasin.",
"14363": "<Tak. Trochę trudno wyjaśnić czemu, ale... mam poczucie, że to właśnie muszę zrobić tym razem.>",
"14364": "Taka niewytłumaczalna intuicja to niezastąpiona cecha dowódcy. Ci bez niej... nie przeżyli Wojny długo, nieważne, jak wyborne były ich pozostałe zdolności.",
"14365": "Wygląda na to, że to nasz przystanek. Dobra robota, wszyscy.",
"14366": "... Z mojego doświadczenia, rozpoznanie ręki losu niekoniecznie znaczy, że można się wyzwolić z jej uchwytu, Kierowniku Wykonawczy.",
"14367": "<Outis...>",
"14368": "Ah. Przepraszam, przekroczyłam granicę. Zbyt wiele razy widziałam i słyszałam opowieści podobnej treści, więc... obecna sytuacja musiała wprawić mnie w zadumę.",
"14369": "Cś. O wiele wolałabym służyć ci u twego boku w każdym momencie, Kierowniku Wykonawczy... Przykre, że nie zdołam.",
"14370": "Nawet nie słyszymy waszego „Głosu”. Czy powiedzieli coś o tym, czego od nas chcą?",
"14371": "No, to trochę dziwne. Nie powinni raczej przywoływać reszty Rouge, a nie nas?",
"14372": "Jesteśmy związani regułami Grand Magasin. Jedynie w wyjątkowe okazje wolno nam swobodnie przechodzić między jego piętrami. Jedynie prawdziwi obcy, których obecność Źródło wita, mają wolność wznoszenia i zstępowania.",
"14373": "Niesiecie w sobie odłamek naszej drogiej istoty. Gdy złożycie ostateczny kawałek, oni się przebudzą.",
"14374": "Ahh... Po to poświęciłam swoje oczy... i dałam się przybić do ziemi... Wszystko w służbie tego dnia...",
"14375": "Obdarzona wiecznością przybitego istnienia, by przekazywać wolę Głosu Obiecanym Obcym... Ah, jaki radosny dzień... Jaki radosny dzień...",
"14376": "Przypuśćmy, że mamy zrobić, co ten „Głos” każe. Gdzie mielibyśmy znaleźć ten „Luxury Hall”?",
"14377": "<Wiem, gdzie on jest. Minieliśmy wcześniej wejście na drugim piętrze.>",
"14378": "Ten irytujący ciach-ciach w końcu ucichł... Rozumiem, że zrobiliście, co prosiłam?",
"14379": "Tak, zrobiliśmy. I mam nadzieję, że wy dotrzymacie swojej strony układu.",
"14380": "Oczywiście, oczywiście. Proszę... weźcie gałki oczne, które zebrałam.",
"14381": "Oddajcie tamten artefakt... a przywitamy was jako klientów, nie wrogów.",
"14382": "<Oni... są o wiele bardziej wrodzy niż za pierwszym razem.>",
"14383": "... Prawdopodobnie Olbrzym, który poprowadza Le Noir, coś knowa za kulisami.",
"14384": "<Ah, no tak. Jeanne pamięta wydarzenia sprzed pętli... znaczy Olbrzym Noirów musi być tak samo odporny na Liquidację jak ona.>",
"14385": "C-c-co robimy? Nie wiem dokładnie, czego szukają, ale... myślę, że chcą czegoś od ciebie, Meursault...",
"14386": "Oddanie artefaktu Meursaulta na pewno zyska nam łaski Noirów.",
"14387": "Wtedy dadzą nam Certyfikat Autentyczności, a my zaniesiemy go Jednej Nodze na— moment, nie. To po prostu zamknie nas w tej samej trasie co poprzednio.",
"14388": "<Powiedz im, że odmawiamy.>",
"14389": "My... nie oddamy wam niczego.",
"14390": "Wtedy jesteście naszym wrogiem.",
"14391": "Naprawdę jest tak, jak powiedziała Dyrektorka Marki.",
"14392": "Obcy, nie zdajecie się rozumieć prawdziwej natury Rouge, więc pozwólcie, że wytłumaczę wam, jakiej właśnie grozy byście uwalniali.",
"14393": "Jedyną rzeczą, jaka powstrzymuje Grand Magasin przed zawaleniem, są łaty Złotej Żywicy, które wyrosły na jego pęknięciach.",
"14394": "A tamci czerwoni... skrobali tę świętą żywicę ze ścian tylko po to, by nosić ją jako ubrania i koić swój marny głód.",
"14395": "Ich zagłada dawno się należy! Macie pojęcie, jak długo czekaliśmy, aż ich własna chciwość wróci i ich ugryzie?",
"14396": "Jeśli nadal nie oddacie go, to... nie różnicie się od nich. Co znaczy, że będziemy musieli zabrać go od was siłą.",
"14397": "Napędzane szaleństwem, te porzucone przez Głos zaczęły knuć plan najbardziej nikczerny...",
"14398": "... i podadzą sobie ręce z obcymi, którzy właśnie dotarli do Grand Magasin.",
"14399": "Żadne ręce się nie podały. Wyjaśnijmy od razu: nie jesteśmy powiązani ani z Le Rouge, ani z Le Noir—znacznie wolimy trzymać się z dala niż wplątywać się w wojnę, w którą nie mamy wkładu.",
"14400": "Głos przepowiedział wasze nadejście, obcy. Że przyjdziecie tu, po otrzymaniu prośby o likwidację Alterationist.",
"14401": "Gdybyście jej skrzywdzili, odtąd uznamy was za wrogów Le Noir. Nie możemy obejść się bez tkaniny, którą tknie, w czasach kryzysu jak ten obecny.",
"14402": "Ważności Alterationist nie da się przecenić. Nawet Dyrektorka Marki musiała używać jej tkaniny, by pokonywać niezliczone próby.",
"14403": "Dyrektorka Marki opowiedziała nam też wiele o waszych planach. Posiadacie artefakt, który jest integralną częścią podstępnego spisku Rouge, czyż nie?",
"14404": "Damy wam szansę udowodnić waszą prawdziwą wierność teraz, tutaj.",
"14405": "<Nie mogę robić tych samych wyborów ponownie i oczekiwać, że rzeczy będą inne...>",
"14406": "<... Najpierw trzeba poznać wszystko, co się da, o „Liquidacji”.>",
"14407": "<Meursault, możesz przywołać Jeanne i zobaczyć, czy nas obserwuje?>",
"14408": "... Jeanne. Chciałbym dowiedzieć się więcej o warunkach uruchomienia wydarzenia Liquidacji.",
"14409": "<color=#ebcaa2>Oh, a wy dwóch się nie martwcie—upewniłam się, że tylko ty i twój... Kierownik z tym niezwykłym uczesaniem możecie słyszeć mój głos, skoro próbujecie trzymać to między sobą. Czyż nie jestem tak rozważna?</color>",
"14410": "<... Doceniam to.>",
"14411": "Kierownik wyraża swoją wdzięczność.",
"14412": "<color=#ebcaa2>Fuhu. Mam jednak radę dla grzecznego zegara takiego jak ty...</color>",
"14413": "<color=#ebcaa2>Widzę, że próbujesz robić inne wybory niż w ostatniej próbie, lecz oszczędzę ci czasu i trudu: nie będzie to miało znaczenia.</color>",
"14414": "<color=#ebcaa2>W co wierzy ci, jak będzie wyglądał koniec Grand Magasin, ma puce?</color>",
"14415": "... Nie wiem. Podążam jedynie za osądem Kierownika.",
"14416": "<color=#ebcaa2>Lecz to <i>twój</i> osąd mnie ciekawi.</color>",
"14417": "<color=#ebcaa2>Dobrze. W takim razie pozwól, że uwolnię ten osąd uwięziony za twymi zębami, skoro uparcie milczysz na jego temat.</color>",
"14418": "<color=#ebcaa2>„To Grand Magasin ma z góry wyznaczony koniec.”</color>",
"14419": "<color=#ebcaa2>Fuhu, ma puce... To pierwszy raz, gdy postanowiłeś mnie tu przywołać.</color>",
"14420": "<color=#ebcaa2>„Możemy dalej szukać, dalej próbować, dalej walczyć—lecz nie zmieni to, jak to się skończy. Co czyni wszystko, co robimy... wszystko, nad czym łamiemy sobie głowy... po prostu próżnym.”</color>",
"14421": "<color=#ebcaa2>Hej, a czemu byś zamiast tego... nie urządził sobie szaleństw zakupowych? Wyróżnij się na tle świata. Daj spokój, jesteś przecież w domu towarowym!</color>",
"14422": "<color=#ebcaa2>Odpowiedź jest w sumie całkiem prosta. Gdy Grand Magasin przestanie produkować Konserwowe Doświadczenia spełniające jego normy jakości, gdy jego produkcja zredukuje się do bezużytecznych osadów, których nikt by nie kupił... wtedy następuje Liquidacja.</color>",
"14423": "... Czy proces Liquidacji pociąga za sobą przewijanie czasu?",
"14424": "<color=#ebcaa2>Nie. Pętle czasowe to więcej kłopotu niż warto—trzeba jakoś załatwić porozumienie z T Corp., jakoś zapewnić stabilne i masowe dostawy energii... To szczególnie niepraktyczne teraz, gdy nie możemy polegać na Lobotomy Corporation w tej ostatniej kwestii, w związku z jej upadkiem i tak dalej.</color>",
"14425": "<color=#ebcaa2>W zamian Grand Magasin Sisyphe zdecydował się po prostu... wyczyścić wspomnienia każdego klienta uwięzionego w środku. To względnie prosty proces, nie wspominając, że o wiele, wiele tańszy. Całkowity restart systemu, jeśli tak wolisz.</color>",
"14426": "<To tylko wyczyszczenie pamięci...? Dlatego więc nie straciliśmy naszych zakupów ani Poziomu Prestiżu.>",
"14427": "<color=#ebcaa2>Niestety, nie możemy zrobić pełnego resetu, który przywróciłby Grand Magasin do jego samego początku...</color>",
"14428": "<color=#ebcaa2>Trzeba obsadzić miejsca wszystkich czterech Olbrzymów, by przeprowadzić ten proces.</color>",
"14429": "<color=#ebcaa2>Przy obecnej wakancji wśród Olbrzymów... udawało nam się resetować tylko do pewnego punktu w czasie, co znaczy, że tempo produkcji Konserwowych Doświadczeń od dłuższego czasu nie dorównywało naszej potencjalnej wydajności.</color>",
"14430": "<... Podziękuj jej za radę. Lecz będziemy dalej rozważać wszystkie nasze opcje.>",
"14431": "Osąd Kierownika pozostaje ten sam, Jeanne.",
"14432": "<color=#ebcaa2>Widziałam tak wielu klientów wchodzących do tego miejsca, zdeterminowanych i gotowych walczyć z jego prądami... tylko po to, by szybko osiadli w systemie Grand Magasin jak ugodliwe baranki.</color>",
"14433": "<color=#ebcaa2>Cóż, podczas gdy wy zajmiecie się tą głupią sprawą, usiądę grzecznie w tym kącie i będę cichym świadkiem waszych przygód. Nawiąsem mówiąc, jestem nim od dawien dawna.</color>",
"14434": "<color=#ebcaa2>... Powinnam pójść zaparzyć sobie parzącą gorącą kawę. Będę się nią rozkoszować, póki ładnie nie ostygnie, a gdy przyjdzie czas na ostatni łyk...</color>",
"14435": "<color=#ebcaa2>Wiesz, o czym mówię, prawda, ma puce?</color>",
"14436": "Wszystko w porządku, Kierowniku Wykonawczy? Chwilę już bąble sobie pod nosem.",
"14437": "<Ah. Po prostu zabłądziłem w myślach, nic więcej.>",
"14438": "<Dobrze, to, znaczy... zróbmy, co prosiła ta Rouge. Następny przystanek: sklep Alterationist.>",
"14439": "Heh. Wyborny wybór, Kierowniku Wykonawczy.",
"14440": "Patrzę, jak Outis i Sinclair kłócą się o przypadkowe drobiazgi, przygotowując się do drogi do sklepu Alterationist.",
"14441": "Żadne z nich nie wie...",
"14442": "... że „koniec” osiągnęliśmy już raz i obudziliśmy się na pierwszym piętrze, jakby nic się nie stało.",
"14443": "<Myślisz, że będziemy w stanie... osiągnąć inny wynik tym razem?>",
"14444": "<... A może po prostu wybieram, by nie wierzyć Jeanne. Powiedziała, że koniec się nie zmieni nieważne, co robimy, ale... jeszcze tego nie spróbowaliśmy, prawda?>",
"14445": "Tak. Nierzadko nasza podróż dotąd była pełna nierozsądnych absurdów takich jak te.",
"14446": "Uznałem więc, że nierozsądnie jest ze strony takiej jak moja oczekiwać, że rozwiązanie zostanie nam podane na srebrnej tacy.",
"14447": "To... Co <i>możemy</i> zrobić?",
"14448": "Po prostu iść dalej i dalej, pewnie.",
"14449": "<Spróbujmy robić rzeczy inaczej tym razem.>",
"14450": "<Wiem, że możemy skończyć z tym, że Jeanne miała rację, i może nic nie zmieni się od ostatniej próby. Ale tym zajmiemy się, gdy do tego dojdzie.>",
"14451": "<... C-czy jestem zbyt nieodpowiedzialny?>",
"14452": "... Jeśli taki jest twój osąd tej sytuacji, Kierowniku, wtedy zrobię, jak rozkazano.",
"14453": "Tak, będziemy w stanie osiągnąć inny wynik. Jednak, jak powiedziała Jeanne...",
"14454": "... będzie to niemające znaczenia dla powstrzymania procesu Liquidacji.",
"14455": "<... Powiem szczerze, czuję się trochę zagubiony. Nie mam żadnych tropów... a tem bardziej żadnej nadziei, by jakiś znaleźć.>",
"14456": "... Ale...",
"14457": "Widzę, że nie dałeś temu zwolnić swojego tempa, Kierowniku.",
"14458": "Meursault ogląda mnie tak, jakby mnie poddawał wnikliwej analizie.",
"14459": "Czy to miało być pytanie? Czy tylko jego sposób wyrażenia wątpliwości?",
"14460": "<Cóż, to nie pierwszy raz, gdy wpadaliśmy w beznadziejną sytuację.>",
"14461": "<Jestem pewien, że nie będzie to ostatni, również.>",
"14462": "T-to znaczy, naprawdę zabijemy panią Alterationist?",
"14463": "Dwaj Grzesznicy nie zdają się dochodzić do porozumienia. Ale tym, co naprawdę ważne tym razem, jest...",
"14464": "Ona w ogóle nie była wobec nas wroga, nie jak ci dwaj... Poza tym nie mamy żadnego powodu, by robić, czego chciała ta Rouge.",
"14465": "A nie mamy też żadnego powodu, by tego <i>nie</i> zrobić. Pamiętaj: obiecała nam całkiem znaczną ilość gałek ocznych w zamian za zgładzenie Alterationist.",
"14466": "Tak, ale... czy <i>naprawdę</i> potrzebujemy aż tyle gałek ocznych?",
"14467": "Sinclair nie zdaje się tak rozpaczliwie pragnąć gałek ocznych—zapewne dlatego, że nasz Poziom Prestiżu przeszedł z ostatniej próby.",
"14468": "Zresztą nie mylił się. Jedynym powodem, dla którego nie biegliśmy prosto na czwarte piętro, było to, że wciąż próbowaliśmy rozgryźć, jak dostać się na piąte.",
"14469": "W wojennym skarbcu nie da się mieć za dużo pieniędzy, zwłaszcza gdy wyprawia się przez nieznane terytorium jak to. Nieznajomość równa się nieprzewidywalności, a pieniądz to jeden ze sposobów łagodzenia niewiadomych zmiennych.",
"14470": "I nie zapominaj, to miejsce nie jest prawdziwe. Ona nie umrze tylko dlatego, że zabiliśmy ją w tej wirtualnej przestrzeni, gdzie istnieją tylko nasze umysły.",
"14471": "Ale... Ale pani Outis, nie wiemy, co się dzieje z ciałem Grzesznika, gdy jego... <i>umysł</i> zostanie tu zabity.",
"14472": "Kierownik Wykonawczy już zdecydował, co robić.",
"14474": "... A... część z nich schowała się w środku przez cały czas...",
"14476": "... Prawda, sądzę, że to tylko kwestia czasu, zanim Grand Magasin upadnie, teraz.",
"14477": "Oni i tak nie byli poczytalni od początku, ale teraz z dnia na dzień stają się coraz bardziej obłąkani.",
"14478": "Myślisz, że to prawda, mimo wszystko? Co jeśli oni...",
"14479": "Witajcie z powrotem, obcy z opadającymi szwami na ramionach.",
"14480": "Widzę w waszych oczach pragnienie, by <i>ciach-ciach!</i>",
"14481": "Podoba mi się ta mina.",
"14482": "... Ale nie jesteście tu, by coś łatać, prawda?",
"14483": "To, znaczy—",
"14484": "Ręka, która przychodzi pieścić nić, i ręka, która przychodzi ją przeciąć, wydają przy mojej klamce różne dźwięki.",
"14485": "Tym razem przybywacie po to, by... zobaczyć mnie ściąętą.",
"14486": "... Szybko to zauważyłaś... Tak, to prawda... Nie będziemy temu przeczyć.",
"14487": "... Więc obcy wybrali stanąć po stronie Rouge. Zdaje się, znaleźli sobie więcej niż jedno zbawienie.",
"14488": "Nie martwcie się, obcy. Mało różnicy między tym, co robicie, a pracą krawiecką. Gdy wybierze się część tkaniny do łatania stroju, pozostawiana połowa trafia na stos ścinków.",
"14489": "Lecz bądźmy sprawiedliwi. Jeśli chcielibyście mnie ściąć... lepiej, byście przybyli przygotowani, by samemu zostać ściętym.",
"14490": "Jesteśmy przygotowani.",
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
print(f"parts_94.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
