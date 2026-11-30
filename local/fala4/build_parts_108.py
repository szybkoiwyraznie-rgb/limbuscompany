# -*- coding: utf-8 -*-
# fala4 parts_108: RPGSystem 140 seq (16311-16450) — Carmen=słońce EN 1:1, floor-4: trawa
# (Grass Maiden EN 1:1), Cztery Nogi prośba o śmierć (odciecie nóg), Jeanne historia: Złota
# Gałąź=wymiana matki Meursaulta, N Corp./Kara Sisyphe, śmierć ostateczna, Jedna Noga i legenda
# broni, Kaki złodzieje, Two-legs EN 1:1.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_108.json"
LO, HI = 16311, 16450

RAW = {
"16311": "Kierownik chciałby wiedzieć, czy jesteś jedynym ocalałym.",
"16312": "Oh tak, bo wybrałem swego kupca. I miałem wiele do omówienia ze słońcem, także.",
"16313": "Ona ma bardzo wysokie nadzieje w was, drodzy obcy.",
"16314": "„Ona”... jak w słońcu? Mówisz o pani Carmen?",
"16315": "Droga torebka, lecz jest pusta wewnątrz.",
"16316": "Wartość torby nie zdeterminuje wartości tego, co leży wewnątrz, zdaje się.",
"16317": "<Renée...>",
"16318": "... To, co szeptało słońce, było zupełnie zbieżne z tym, czego chciałem, Kierowniku.",
"16319": "<Wtedy... co czyni to tak irytującym?>",
"16320": "Meursault zamilkł, pogrążając się głębiej w myślach, jakby nie mógł już zmusić się do kontynuowania.",
"16321": "Prawie jakby coś go przerażło.",
"16322": "Udacie na 5F?",
"16323": "Tak. Musimy wspiąć się wyżej.",
"16324": "5F... to tam Rouge urządziły sobie dom. To tam pożerają dom towarowy... kawałek po kawałku.",
"16325": "Mam nadzieję, że zdołacie przejść przez nie... i znaleźć drogę na wyższe piętra.",
"16326": "Ah... dotarliście już aż tak daleko.",
"16327": "Zdaje się, że nie długo zanim zdołamy się trochę opalać.",
"16328": "<Carmen—znaczy, słońce... czego dokładnie ono chce?>",
"16329": "Pragniemy wiedzieć... czego chce słońce.",
"16330": "Co za dziwna rzecz do zapytania. Słońce... chce jedynie tego, czego <i>my</i> chcemy.",
"16331": "Nawet gdy światło z nami się nie zgadza, tak długo, jak nasze życzenie i emocja są szczere... przychodzi do tego, by chcieć tego, czego my chcemy.",
"16332": "<Jeśli tak jest, Meursault...>",
"16333": "Meursault mówił, że słońce było gadatliwe. Irytująco tak.",
"16334": "Zwykle, takie są sorty słów, których ludzie używają, gdy coś nie pasuje temu, co myślą...",
"16335": "Wkrótce wszyscy powrócimy do naszych domów—z wyjątkiem Karmazynowego Boga.",
"16336": "Wdzięczni jesteśmy wam ze wszystkiego, obcy.",
"16337": "<color=#515aee>Tu... Dobroć i odwaga będą świecić...</color>",
"16338": "Bardzo dobrze, młody Hong Lu! Bestowowałeś na mnie technikę relaksacji najcudowniejszą istotnie.",
"16339": "<... <i>Jaką</i> technikę relaksacji?>",
"16340": "Mimo wszystko cieszę się, że była to przynajmniej porządnie wyposażona toaleta.",
"16341": "Choć eterycznie tajemnicza dama nigdy nie przemówiła do reszty z nas przez cały ten czas.",
"16342": "Zaiste! 'Twas dość godne podziwu, jej milczenie! Ja, po swojej stronie, nigdy nie zdołałbym się powstrzymać...",
"16343": "Trzymać słowa, które pragną być wypowiedziane, uspokajać ciało, które pragnie wiercić się, to przywołać okropną świąd, by plagować jamy mego brzucha i końcówki mych palców u stóp!",
"16344": "Fuhu, mam właśnie lekarstwo na to. Kiedy musisz siedzieć nieruchomo, po prostu zamknij oczy i... pomyśl o czymś, co naprawdę lubisz. Poczujesz, jak twój oddech zwalnia, gdy twój umysł znajduje spokój.",
"16345": "Zamknąć oczy i... pomyśleć o czymś, co naprawdę lubię...",
"16346": "...! Dziewczyna Trawiasta! Przywołuję w umyśle najnowszy ostateczny ruch Dziewczyny Trawiastej...!",
"16347": "Ah, jak dostojna ona jest! Jak żarliwie piękna pirueta kopnięcia okrężnego...! Ooh... powinna fortuna pozwolić, zademonstruję przed wami odtworzenie jej magnificencji!",
"16348": "I tak uczynisz, gdy wrócimy do toalety. Fuhu...",
"16349": "Podoba ci się? Rocinante na pewno będzie szczęśliwy znaleźć tu tak wielu przyjaciół.",
"16350": "Niestety! Nie pielęgnuj strachu, najdroższy Rocinante... Bo nie jestem tak marnym stajennym, by porzucić wiernego rumaka takiego jak ty dla pierwszego nowego wierzchowca, który schwyta moje oko.",
"16351": "Nie, ani mnu... Nigdy bym nie...",
"16352": "Tak oto emancypująco się czuje... być... pozbawionym nóg...",
"16354": "Zaiste, muszę się dziwić: jak <i>dość</i> rozprzestrzenia się taka plotka, gdy podróż między każdym piętrem jest ograniczona dla większości mieszkańców Grand Magasin?",
"16355": "Małe ptaki nie są związane wysokością, zdaje się.",
"16356": "... Wtedy plotka była prawdziwa.",
"16357": "Nawet jeśli upadniemy, nigdy więcej nie obudzimy się na B1, jak zawsze...",
"16358": "Za każdym razem, gdy obudziłem się na nowo na B1, wytrwałem w nadziei, że to życie—to—to może być tym, w którym zostanę obdarzony honorem dołączenia do Jednych Nóg.",
"16359": "Lecz nie ma już „następnego razu”... prawda?",
"16360": "Jeśli nie ma następnego razu... Nigdy nie ośmielę się tracić moich nóg. Nie bez zdolności do przebudzenia i zaczerpnięcia od nowa od pierwszego piętra.",
"16361": "Pozostanę aresztowany przez te odnóża. Nędzny, bezwartościowy Cztery Nogi, skazany na czołganie przez Grand Magasin po wieczność.",
"16362": "Módl się, nie poniżaj siebie tak! Czy nogi twe liczą cztery, czy jedną, co to za twym zmartwieniem? 'Tis bez znaczenia—",
"16363": "Ty nigdy nie zrozumiesz... Ty nie jesteś tym uwięzionym na zawsze w Hali Obuwniczej.",
"16365": "Mam prośbę. Jeśli okażecie mi tę łaskę.",
"16366": "Jestem nędzny i bezwartościowy... I teraz... tylko jeden sposób pozostaje... w którym mogę przestać być Czterema Nogami.",
"16367": "Możesz mnie położyć, prawda? Jesteście wszyscy silni i prestiżowi dość, by podróżować między piętrami.",
"16368": "Kiedy to zrobisz... oetnij moje nogi... Te bezużyteczne... odrażające nogi...",
"16369": "... Twe życzenie to być wolnym od wszystkich czterech odnóży?",
"16370": "Tak. Wszystkie moje nogi.",
"16371": "Lecz—",
"16372": "Zamiast czekać na usłyszenie naszej odpowiedzi, Cztery Nogi rzuciło się na nas... z przybliżeniem zadowolonego uśmiechu na jego twarzy.",
"16373": "—a gdy stanieśmy godnymi, buty nas transfigurują.",
"16375": "<color=#ebcaa2>Nieważne ile stracili, nieważne jak daleko upadli, mieszkańcy Grand Magasin zawsze mogli zacząć od nowa od dna dna.</color>",
"16376": "Nie pamiętam, bym prosił o twoją pomoc.",
"16377": "<color=#ebcaa2>Ta... wakancja pozostawiona przez twoją matkę zmieniła Grand Magasin pod więcej niż jednym względem.</color>",
"16378": "<color=#ebcaa2>Po pierwsze, pęknięcia, które powstały na jego ścianach. Pogrążyły Grand Magasin i jego mieszkańców w chaosie i konfuzji.</color>",
"16379": "<color=#ebcaa2>Więc pozyskaliśmy tę „Złotą Gałąź” i zasadziliśmy ją na tym samym miejscu, gdzie ona kiedyś pracowała. Improwizacja, jeśli tak wolisz. Pozycja Olbrzyma dźwigającego ciężar Sisyphe wymaga bardzo szczególnego zestawu specyfikacji, a nie wiedzieliśmy, kiedy następny kandydat by się pojawił.</color>",
"16380": "Złota Gałąź...!",
"16381": "<Ona musi mówić o wydarzeniach, które wydarzyły się na zewnątrz Grand Magasin.>",
"16382": "I to sprawiło, że tak zwana „Złota Żywica” pojawiła się i zapełniła pęknięcia...",
"16383": "<color=#ebcaa2>Correct.</color>",
"16384": "<color=#ebcaa2>Niektórzy zowali tamto złoto naprawcze „skórą”, podczas gdy dla innych było „żywicą”. Nieważne jednak niezgodności co do jego właściwego miana, Głos zaczął przemawiać do wszystkich z jego złotego światła.</color>",
"16385": "<color=#ebcaa2>Odkąd tamten szept wypełnił to miejsce... Noiry uległy strachowi, podczas gdy Rouge zaczęły wywęszyć sposobność.</color>",
"16386": "<color=#ebcaa2>Równa sposobność dla wszystkich, nieważne jak niski czyj status, czy jak strasznie kto poniężył się.</color>",
"16387": "<color=#ebcaa2>Po drugie...</color>",
"16388": "<color=#ebcaa2>Śmierć stała się ostateczna. Ci, którzy umarli w Grand Magasin Sisyphe, nie zdołali już przyjść z powrotem do życia.</color>",
"16389": "<color=#ebcaa2>To stawia N Corp. w raczej nie do pozazdroszczenia pozycji, bo nieodwracalność śmierci znaczy, że ich zapas surowych składników do produkcji Konserwowych Doświadczeń nieuchronnie się skończy, chyba że uzupełnione „ręcznie”.</color>",
"16390": "<color=#ebcaa2>Co jest dokładnie tym, co czynią, przechodząc Karę Sisyphe z coraz większą częstotliwością.</color>",
"16391": "<color=#ebcaa2>Tymczasem, my trzy pozostałe Olbrzymy jesteśmy zmuszone napinać się tym mocniej, by trzymać to miejsce w powietrzu.</color>",
"16392": "<color=#ebcaa2>I może właśnie tam ty możesz wejść, ma puce. Masz dokładnie wymagany zestaw umiejętności, by wypełnić wakancję twojej matki, prawda?</color>",
"16393": "<color=#ebcaa2>Zawsze się dziwiłam, czemu nie zabrą cię powiedzieć im to od razu. Zawsze wiedziałeś, że masz to, co trzeba, by stać się Olbrzymem.</color>",
"16394": "... Nie było powodu, by mówić im to. Moja przydatność dla tej pozycji nie miała żadnego związku z tym, że zabiłem Matkę.",
"16395": "<color=#ebcaa2>... Już nie, jednakowoż.</color>",
"16396": "<color=#ebcaa2>I to wszystko dzięki tobie, Meursault.</color>",
"16397": "Obwiniasz mnie za śmierć mojej matki.",
"16398": "<color=#ebcaa2>Oczywiście, że tak. Komu innejmu miałabym obwinić, jeśli nie jej mordercy?</color>",
"16399": "<color=#ebcaa2>My Olbrzymi każdy odgrywamy niezastąpioną rolę jako filary, które podtrzymują Sisyphe. A twoja matka była jedną z nas.</color>",
"16400": "<color=#ebcaa2>Nie przypuszczam, by to zasługiwało na powtórkę, ma puce, lecz N Corp. była zdeterminowana dać ci Karę Sisyphe od razu. Ty <i>do</i> wiesz, do jakich długości poszłam, by to powstrzymać... prawda?</color>",
"16401": "Wiadomo. Pamiętam wszystko.",
"16402": "<color=#ebcaa2>Lecz czy podziękowałeś mi? Nie. Nie zdajesz się aż tak wdzięczny także teraz.</color>",
"16403": "<color=#ebcaa2>Cóż, w świetle tego, co stało się od tamtej pory, możesz chcieć rozważyć ponownie to stanowisko.</color>",
"16404": "<color=#ebcaa2>Chyba że zaczynasz znajdować życie w Grand Magasin coraz bardziej pociągające, istotnie.</color>",
"16405": "Z tym, Jeanne zamilkła raz jeszcze.",
"16407": "<Wyjdźmy... najpierw sami z Grand Magasin, <i>potem</i> pomyślmy o konsekwencjach.>",
"16408": "<Teraz, gdy wiemy na pewno, że Złota Gałąź nie jest wewnątrz Grand Magasin, możemy opuścić to miejsce, wyrwać ją i się dowiedzieć.>",
"16409": "A wy—bezczelni obcy. Ośmielacie się lekceważyć reguły tej domeny z taką bezkarnością?",
"16410": "<To jakoś staje się naszą winą...>",
"16411": "Nie mam butów do sprzedania obcym takim jak wy. Ani nie pamiętam, bym kiedykolwiek pozwolił waszej obecności w tej hali.",
"16412": "Odmówicie usunięcia się z terenu, i... Ja was wszystkich <i>osobiście</i> przemieszczę.",
"16413": "<Nie podoba mi się, dokąd to zmierza... Pokażmy jej Certyfikat Autentyczności, który dostaliśmy w dole, zanim sprawy wymkną się spod kontroli.>",
"16414": "Noiry na trzecim piętrze dały nam to.",
"16415": "... Certyfikat Autentyczności Le Noir...",
"16416": "Widzicie, mieliśmy tę politykę zamieniania każdej Rouge, którą napotkaliśmy, w wkładkę. Ich łakomstwo czyni je wyjątkowo twardymi—niewiele materiałów dostarcza butowi mocniejszego wypełnienia, widzicie.",
"16417": "Za każdym razem, gdy złapaliśmy jedną z nich, mówiły nam to samo.",
"16418": "Że nowy Głos wnet przyjdzie szeptać w ich uszy, i że jego pierwsza wypowiedź uczta wiek ruiny wiecznej.",
"16419": "Nigdy nie traktowaliśmy ich poważnie, oczywiście, lecz to, co opowiedzieliście, nadaje ich słowom trochę zasługi. W końcu straciły swój prowadzący Głos—osaczone zwierzęta schylią się do czegokolwiek, wiecie.",
"16420": "Obecna zagadka jest jednak... że nie wiemy, gdzie w Grand Magasin mogły knuć.",
"16421": "<Moment, zrobiłem tam tylko krótki przystanek, ale gdy odwiedziliśmy drugie piętro...>",
"16422": "<... mówili, że przechodzą... „remonty”. I były ciała pracowników Le Noir za nimi.>",
"16423": "Tak, istotnie masakra była w toku na drugim piętrze.",
"16424": "Tam znajduje się Luxury Hall. Więc urządły sobie gniazdo w tamtym miejscu, czyż nie? Wszystko w służbie ich absurdalnego planu rodzenia nowego Głosu...",
"16425": "Dwie Nogi. Czy rzeczelibyście, że jesteście sojusznikami Le Noir?",
"16426": "... Jako Jedna Noga, normalnie nie mam do czynienia z klientami waszego... dwunożnego stanu. Lecz to prawda, że żaden przeciętny Dwie Nogi nie nosi Certyfikatu Autentyczności jak wy...",
"16427": "<To... tak wyszło, chyba?>",
"16428": "Mówią „tak”~",
"16429": "Jesteście wszyscy zdolni przemieszczać się między piętrami bez przeszkód... obcy tacy jak wy nadaliby się na doskonałych posłańców dla nas Noirów.",
"16430": "... Bardzo dobrze, wtedy. Pozwolimy wam kupić buty z naszego sklepu.",
"16431": "Pod jednym wszakże warunkiem.",
"16432": "Gdy traficie na jakiekolwiek informacje, które mogą być asystencją dla Noirów, przychodzicie do nas od razu.",
"16433": "Módl się, jaki sort informacji uznałbyś za asystencję?",
"16434": "Dam wam kilka wskazówek, choć może to być lecz stara opowieść sprzed całkiem kilku sezonów. Kaki, którzy czynią sobie dom w Hali Mebli, ukradli kilka przedmiotów od nas Noirów.",
"16435": "Nie kłopotaliśmy się ich ściganiem, gdyż te przedmioty wyszły już wtedy z mody. Jednakowoż... wśród przedmiotów, które okradli, był artefakt, o którym się mówi, że jest najdroższą bronią—mówi się, że cała tkanina jest delikatna jak gaza przed jego mocą.",
"16436": "Ooh, legendarny artefakt, jakich słychać jedynie z opowieści o heroizmach...",
"16437": "Bardzo dobrze, zrobię wyjątek właśnie i tylko ten jeden raz.",
"16438": "Jeśli taka broń istotnie istnieje, jestem pewien, że będzie wielką asystencją dla nas w naszej wojnie przeciw Rouge. Tkanina użyta do stworzenia ubrań Rouge—zrobiona z bezbożnej amalgamacji Złotej Żywicy i wszelkiego rodzaju hedonistycznych pożądań—jest raczej trudna dla nas do rozdarcia.",
"16439": "<Okej, wtedy. Oddajmy ją... jeśli kiedykolwiek na nią trafimy.>",
"16440": "<Z tym zrobionym, czemu by nie rozejrzeć się za większą ilością rzeczy na tym piętrze?>",
"16441": "<Najpierw wyjaśnijmy, co stało się na trzecim piętrze.>",
"16442": "Meursault przywiódł Jedną Nogę do aktualności z wydarzeniami trzeciego piętra.",
"16443": "Ooho... Jak wspaniałą przygodę mieliście, Dostojny Kierowniku Esquire!",
"16444": "Rouge, osierocone przez swój Głos, hm?",
"16445": "Wątpiłem w tamtą plotkę początkowo, lecz... to może równie dobrze być potwierdzenie.",
"16446": "Nie dziwota, że skradały się między piętrami. Wyraźnie knują coś niestosownego... Wszystko wskakuje na swoje miejsca.",
"16447": "Knują?",
"16448": "<Ta hala jest szczególnie cicha....>",
"16449": "Zaiste, 'tis hala najbardziej przestronna, a jednak spokojna!",
"16450": "Tak, jak większość sklepów z meblami i dekoracjami domowymi.",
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
print(f"parts_108.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
