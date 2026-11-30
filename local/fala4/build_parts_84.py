# -*- coding: utf-8 -*-
# fala4 parts_84: RPGSystem 137 seq (12951-13090) — floor-1-b dalszy ciąg: Dubois
# (Sisyphe Penalty, „Scar D.” EN 1:1), Liquidation, głosy Le Noir vs Rouge,
# Złota Żywica, Psia Łapka (Houndstooth), Kary Sisyphe, projektantka marki fem
# (EN „she” w 13089), Gustave (speaker EN 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_84.json"
LO, HI = 12951, 13090

RAW = {
"12951": "No dobrze... Chyba jedyną naszą opcją jest wspinanie ku górze. Znaleźliśmy sposób, by żeglować przez Wielkie Jezioro—znajdziemy też sposób, by nawigować to miejsce.",
"12952": "Dzięki—niezależnie od tego, czy „dzięki” to tutaj najtrafniejszy dobór słów—„Likwidacji” jesteśmy w dużo lepszej sytuacji niż przy naszej pierwszej próbie.",
"12953": "Nasz Poziom Prestiżu był już przyzwoicie wysoki, a wszystkie przedmioty, które kupiliśmy za ciężko zarobione gałki oczne, wciąż były w naszej posiadaniu.",
"12954": "Tym razem możemy mieć realną szansę...",
"12955": "<Pospieszmy się naprzód. Kto wie? Może natkniemy się na schody ruchome albo coś.>",
"12956": "... Teraz przekażę im wszystkie istotne informacje.",
"12957": "Punkt pierwszy: To nie jest fizycznie zbudowany...",
"12958": "Zdołaliście więc pomóc im dojść do wyjścia. Dzięki wam do naszego sklepu ma teraz dostęp więcej klientów.",
"12959": "Uff... Mamy w tej chwili dużo na głowie. Trzeba zaprojektować na nowo i odmłodzić całą linię, skoro trend się zmienia.",
"12960": "Szkoda, że musimy rozstać się z tym materiałem, ale cóż...",
"12961": "<color=#916e46>Prosimy o uwagę. Sezon Psiej Łapki oficjalnie się zakończył. Z przyjemnością informujemy, że...</color>",
"12962": "Boże, chronię! Trend znów się zmienił, podczas gdy ja traciłem czas na gadanie z wami. Zwiewajcie, jeśli nic nie kupujecie!",
"12963": "Rozejrzyjcie się. Hala Odzieży Codziennej jest zestrojona pod wiecznie zmieniające się trendy. Przy szybkiej modzie nie trzeba ważyć opcji—po prostu bierzcie i ubierzcie się, zanim trend ucieknie!",
"12964": "Dla Zgubionych Klientów:\nProszę trzymać wzrok uniesiony w górę, by cieszyć się kolekcją Rouge. Proszę trzymać wzrok przyklejony do ziemi, by cieszyć się kolekcją Noir.",
"12965": "Na szczęście. Wysłano mnie tu po skazaniu na Karę Sisyphe, ale nikt nie chciał mi nic wyjaśnić! Wszyscy mówią zagadkami i bzdurami, gdy chodzi o to miejsce—mam na myśli także ludzi <i>na zewnątrz</i>. A ci tutaj? Oni jeszcze wpadają w gniew i narzekają, że ja nie mam zdrowego rozsądku!",
"12966": "<Tak, ale ten gość jest tak samo nowy w tym miejscu jak my. Wątpię, by miał cokolwiek rewelacyjnego do przekazania.>",
"12967": "Dante, mówiłam to już wcześniej, ale dziś zachowujesz się naprawdę dziwnie. Zupełnie jak Fau.",
"12968": "Mogę poczuć twoją głowę? Znowu się rozgrzewa?",
"12969": "<Nie, to... nic w tym stylu.>",
"12970": "Im więcej o tym myślę, tym mniej powodów, by trzymać Likwidację w sekrecie. Ale...",
"12971": "Hmm... Przymknę oko drugi raz. <i>Ale</i> to tylko dlatego, że chyba szykujesz tam sobie jakiś plan. Obiecujesz jednak, że później opowiesz nam wszystko, okej?",
"12972": "<Tak, obiecuję.>",
"12973": "A tak w ogóle... Jak się nazywasz, nowy?",
"12974": "Zresztą, nazywam się Dubois. Ludzie mówią też na mnie „Scar D.”.",
"12975": "Naprawdę mi przykro, Dubbsie, ale... trochę się teraz spieszę. Mamy miejsca do osiągnięcia, wiesz? Jeśli to nie jest coś super hiper ważnego, czy możemy to zrobić... może później? Przy następnym spotkaniu?",
"12976": "A zgadnijcie, jedna osoba nawet pytała, czy może użyć mnie jako materiału. To pewnie jakiś żargon, którym się tu posługują.",
"12977": "Ah, uh... R-rozumiem. Nie przeszkadza mi to, tak...",
"12978": "No to... kiedy tu przybyłeś?",
"12979": "Właśnie nad tym się zastanawiam. Nie ma tu zegarów, a oni mają ten dziwny sposób liczenia dni. Oh! A tak przy zegarach—ty masz jeden za głowę! Mógłbyś mi powiedzieć, która jest teraz godzina? Na pewno minęła wieczność od mojego ostatniego posiłku, ale jakoś nie czuję głodu...",
"12980": "Na widok Dubois przypomniałem sobie, że nigdy tak naprawdę nie zdarzyło nam się znów na niego trafić. To znaczy—aż do teraz, po ostatniej Likwidacji całego domu towarowego.",
"12981": "Być może rzeczywiście trafił na „inne” drugie piętro, jak wyjaśniła Faust, ale... sądząc po tym, co słyszeliśmy na trzecim piętrze o tym, co się dzieje z tymi, którzy skaczą na schody ruchome poza sezonem... Było całkiem możliwe, że po prostu zabił się tuż po tym, jak dołączył do nas.",
"12982": "Whoa, to uniformy? Musieliście należeć do całkiem poważnego Syndykatu. Co właściwie zrobiliście, że postanowili wtrącić was wszystkich tu jak pakunek?",
"12983": "Hm, jak by to ująć... Postawili nam zarzut „troszczenia się ooo troché za bardzo o pewnego naszego współpracownika”, jeśli wiecie, o co chodzi?",
"12984": "<... Dobra, gadki dość. Ruszajmy naprzód.>",
"12985": "Uhh... Naprawdę? Czy nie powinniśmy spróbować dowiedzieć się o tym miejscu jak najwięcej?",
"12987": "Oh! Wy też wyglądacie, jakbyście dopiero co tu dotarli! Prawda?",
"12988": "Oczy Dubois nerwowo śmigają.",
"12989": "<color=#916e46>Prosimy o uwagę. Sezon Pasków oficjalnie się zakończył. Z przyjemnością informujemy, że Psia Łapka jest nowym trendem.</color>",
"12990": "Coś tu <i>definitywnie</i> śmierdzi rybą, Dante... Ale przymknę na to oko, tym jednym razem.",
"12991": "Co?! Nie! Obdzierałem tyle skóry z ud, by zrobić te pasy... i to wszystko na nic?! Dopiero co naniósłem poziome linie aż do podbródka. Oni nie mogą zmieniać trendu <i>teraz</i>!",
"12992": "Muszę zapełnić ekspozycje nowości! Potrzebny plan, potrzebny plan... Może podrzebać to, co tam jest, w kratę? Nie mogę pozwolić, by to poszło na wyprzedaż!",
"12993": "<Meursault jest tuż tam.>",
"12994": "Hę? Skąd wiesz, Dante?",
"12995": "<Rozpoznałem tę część izby po obejrzeniu jej oczyma Meursaulta. Pośpieszcie się, czas na połączenie z Meursaultem.>",
"12996": "Lepiej nie zdradzać Grzesznikom, że jestem tu drugi raz, dopóki nie wiem, o co chodzi. Coś mi mówi, że jeszcze nie powinienem wszystkiego ujawniać...",
"12997": "Chodźcie, ruszajmy.",
"12998": "... Hę, jesteś dziś całkiem w swoim trybie kierownika... dziwnie. Eh, nie żebym mówił, że zwykle nie jesteś, ale... Jak by to ująć? No, wydajesz się bardziej... pewny siebie i zdecydowany niż zwykle.",
"12999": "<T-tak myślisz?>",
"13000": "Gustave",
"13001": "Ten tu pracownik nie kwapi się, by nas powitać.",
"13002": "<On chyba nie musi z nami gadać.>",
"13003": "No, to nie zawracajmy im głowy i ruszajmy dalej? Brzmi jak układ idealny.",
"13005": "Prawie czujemy jego czujne spojrzenie na własnej skórze. Jeśli nie zamierza nas powstrzymać od oglądania, czemu obserwuje nas jak jastrząb...?",
"13006": "<color=#7d7d7d>Usłuchajcie, bo znów obwieszczam tego dnia. Błogosławiona niech będzie sala naszego spoczynku w wiecznym zachowaniu.</color>",
"13007": "Gdybym miała obstawiać... powiedziałabym, że „świętokradcze fatałaszki” odnoszą się do wskazówek zegara Dantego...?",
"13008": "<color=#7d7d7d>Nie zniesiesz tych, którzy skrobać będą Złoto.\nOczyść naszą domenę z odstępstwa.</color>",
"13009": "Nie okażę im miłosierdzia... Odzyskam tę promienną żywicę własnymi rękami i podparte zostanie zanikające światło tego sanktuarium... Tak—twój głos do mnie dociera. Jako ręka woli, którą jest Le Noir, stawię tu mój opór i...!",
"13010": "<color=#7d7d7d>Wygnasz odstępców...\nZachowasz złoty odcień...\nJesteś uświęcony boskim obowiązkiem ocieniania profanującego światła, strażniku wiecznego spoczynku...</color>",
"13011": "<color=#7d7d7d>A nawet dziś, gdy ohydne i nikczemne bez ustanku wydzierają Złoto z jego ścian i zawłaszczają jego złociste światło, wy nic nie czynicie. Jak długo jeszcze darować będziecie własnym tchórzliwym duchom i blado znosić kres dni?</color>",
"13012": "Wysłucham twego rozkazu, Panie. Odstępcy, którzy ośmielą się plądrować Złotą Żywicę, zostaną—",
"13014": "Widzę wśród naszej klienteli... tych, którzy ochoczo rozgrzewają się w przybrudzonym blasku świętokradztwa.",
"13015": "Czemu on na nas patrzy...? Hej, my tylko robiliśmy zakupy i nie mieszaliśmy się niczemu!",
"13016": "Pracownik mówi do Kierownika.",
"13017": "Żebyż siły Le Rouge miały podburzać zamęt i profanować świętą domenę... Odpowiedz, czym jest ta bezczelna próba unieważnienia pradawnego rozejmu?",
"13018": "Posłuchaj mnie, Przyjacielu. Ja nawet nie wiem, co to za śmieszna sprawa z tym „Rouge”, okej? Jesteśmy nikim, nie należymy do żadnych sił czy tam czegoś, i nie chcemy żadnych kłopotów!",
"13019": "Ah, więc twierdzicie, że jesteście Kaki? Wy, którzy paradujecie przez nasz sklep, szermując tymi nieczciwymi fatałaszki na twarzy? Oczekujecie, że wam uwierzymy?",
"13020": "Nie rozpoznaję materiału... Z czego, myślicie, zrobione są te ubrania?",
"13021": "Klienci. To znaczy, że kupują i noszą ubrania, lecz mogą też sami stać się ubraniem.",
"13022": "Klienci? Oh... Teraz już widzę. Dlatego urzędniczka nazwała cię wcześniej „materiałem”.",
"13023": "Jasne... A jak duża jest „klientela” Sisyphe? Klienci uwięzieni w tym miejscu?",
"13024": "Około 300 milionów.",
"13025": "... Chyba źle usłyszałam.",
"13026": "Nie źle usłyszałaś. Nie istnieje data zwolnienia z Kary Sisyphe, a ci, którzy wejdą, pozostają na stałe. Jego populacja teoretycznie jest na nieskończonym trendzie wzrostowym.",
"13027": "Z-zaraz... Proszę, opuśćcie bronie...",
"13028": "Jak niewątpliwie zauważyliście... Ściany są podziurawione ohydnymi śladami ugryzień pozostawionymi przez tych świętokradczych czerwonych.",
"13029": "Ziarno Złotej Żywicy, istotnie... Ale ci dzicy Rouge pochłaniają łopatami samą istotę tej twardej fortecy w swoje gardła...!",
"13030": "No dobrze, to... czym właściwie jest „Złota Żywica”?",
"13031": "<Chodzi mu zapewne o te łatki złota wypełniające pęknięcia na ścianach.>",
"13032": "To więc od tego jest „Złota Żywica”, hm...",
"13033": "Był to czas dziewięć drzewnych Sezonów temu—gdy Epoka Ruiny zeszła na Grand Magasin Sisyphe w postaci kataklizmicznych pęknięć, rodzących się na jego ścianach.",
"13034": "I wtedy, ledwie chwilę przed klęską, jaka miała nas dosięgnąć, zjawiło się zbawienie w formie, która nie mogła być niczym innym, tylko boską—jaskrawa żywica ze złota, materializująca się w pęknięciach, które byłyby naszą zgubą, wyłatając je z powrotem do całości. Czy nie przystoi nam chwalić i czcić tej opatrzności? Niestety... Rouge'owie nie pojmują jednoznacznej logiki w tym uwielbieniu i wybierają raczej obdzieranie ścian... Absurdalne.",
"13035": "Choć kruchy rozejm między tymi dwiema frakcjami trwa... Nikt nie umie nie dostrzec prawdy, która wisi przed nimi jasno: ten pokój to nic ponad momentalny oddech, nic więcej.",
"13036": "Wtedy... tylko wtedy... mój umysł otworzy się na prawdziwy „Głos”, poza transmisją.",
"13037": "...? A to całe zamieszanie o głosy wcześniej to było co?",
"13038": "Wasze złociste ślady są... choć podobne, całkiem inne niż Złota Żywica, którą musimy zachować.",
"13039": "Uh...! Racja, istotnie... Ja <i>naprawdę</i> słyszę „Głos...” Chciałem powiedzieć, że mój umysł otworzy się <i>dalej</i>, bym mógł słyszać go częściej...",
"13040": "Tak czy owak... Jeśli wiesz, jak wejść na górę, chętnie zdradzisz nam ten sekret?",
"13041": "Ah, więc jesteście klientami, którzy pragną dotrzeć do Centrum Obsługi Klienta, rozumiem...",
"13042": "Wznosić się to zyskiwać prestiż, a być prestiżowym to wydawać i konsumować, dopóki twój wydatek nie przystoi statusowi, którego oni wymagają.",
"13043": "Choć jestem związany ze stanowiskiem, by trwać w tym zakładzie i usługiwając jego klientom...",
"13044": "... być może zdołacie wznosić się w moim zastępstwie i przekazać sprawozdanie o mojej wiecznej wierności Złotej Żywicy...",
"13045": "Zgrane. Czyli jeśli chcemy wejść na górę, trzeba będzie trochę wydać. Jeszcze jedno pytanie, jeśli można—jak dokładnie zarabia się tu pieniądze?",
"13046": "... Pieniądze?",
"13047": "Tutejszym slangiem na pieniądze zdają się być „gałki oczne”... Prawda?",
"13048": "Oh... Wy, obcy, posiadacie prawdziwie niepodobną do żadnej innej determinację.",
"13049": "No właśnie, czemu nie posłuchałeś, gdy tyle powiedzieliśmy? Można było uniknąć całego tego cyrku...",
"13050": "Wtedy objawię wam środek, jakim zdobyć można gałki oczne. Zabierzcie je Mannequinom. Oni szukają każdej okazji, by eksponować się bez końca; jeśli przyłożycie się pilnie, zbierzecie wszystkie potrzebne wam gałki.",
"13051": "I jeszcze jedno—bądźcie, proszę, wciąż czujni od tego miejsca, bo wejdziecie na terytorium Rouge'ów. Te wulgarskie, pogańskie szatany nie umieją nawet poprawnie zarzucić belki tkaniny, więc rozdzierają naszą Złotą Żywicę i przyszywają ją z powrotem w dowolny świętokradczy kształt, jaki im sprzyja...",
"13052": "<…….>",
"13053": "... Rouge'owie... Dobrze. Weźmiemy to pod uwagę.",
"13054": "Jeśli nie ma nic innego, dzielni obcy, mam zaszczyć oznajmić, że ten zakład jest już otwarty dla waszej oględziny.",
"13055": "Ishmael zrobiła grożący krok w stronę pracownika, który prędko się cofnął.",
"13056": "Oh! Rozumiem... Twój głos znów rozbrzmiewa we mnie! To prawdziwi obcy, niewinni naszych dróg—klienci pociągnięci tu wartością naszej marki i niczym więcej. Przyjmę ich na nowo.",
"13057": "Wybaczcie moją obrazę, drodzy klienci. Złote światło, które spoczywa nad wami, mocno przypomina błogosławioną Złotą Żywicę, którą musimy zachować.",
"13058": "Nietrafiliśmy za często ludzi, którzy wyczuliby obecność Złotej Gałęzi tak jak ty... Jak ty to robisz?",
"13059": "Każdy z nas czuje ten złoty puls... i pragnie go.",
"13060": "Nasza światłość przewodnia... Złoty blask, który tkaczy nas w formy, których pożądamy...",
"13061": "My też go pożądamy, tego blasku. Ale w przeciwieństwie do Rouge'ów, którzy poddali się podłym zapedom, my, Noirowie, jesteśmy wiecznie przysięgłymi strażami błogosławionego ziarna.",
"13062": "Chyba obejrzelismy już prawie wszystko, co mają tu do zaoferowania.",
"13063": "Cóż, ruszajmy do drugiego sklepu przed nami i sprawdźmy.",
"13064": "<Tak, kierujemy się do następnego sklepu.>",
"13065": "Oh... Jak żałosne. Nie mamy nic odpowiedniego dla Obcych o waszych... wrażliwościach. Wracajcie, gdy okrzepniecie w zrozumieniu mody—i podniesiecie rangę.",
"13066": "A jak to podnosimy?",
"13067": "Jest tylko jeden sposób, by podnieść swoją pozycję w domu towarowym, czyż nie?",
"13068": "... Wydawać pieniądze. I to dużo.",
"13069": "Dokładnie. No to do zobaczenia, Obcy o naprawdę... zapierających dech w piersiach strojach.",
"13070": "Proszę wrócić później.",
"13071": "Wygląda trochę jak garnitur... tylko wykrójony według dużo bardziej gustownego projektu.",
"13072": "Hę. To faktycznie dużo ładniejsze, niż się spodziewałam. Ale szyk!",
"13073": "... Rozejrzyjmy się jeszcze trochę.",
"13074": "Ooo, nie uważacie, że ten jest szyty dla Dantego?",
"13075": "<T-tak myślisz?>",
"13076": "Jasne, że tak! Ten strój wręcz błaga o ciebie. A mamy te gałki z wcześniejszego—czemu nie obdarować siebie?",
"13077": "Zaraz. To jedyny walor, jaki tu przyjmują. Powinniśmy ustawić priorytety, zanim będziemy hazować jak—",
"13078": "Ipii... 450 gałek ocznych? Ale zdzierstwo!",
"13079": "A może po prostu jesteśmy za biedni.",
"13080": "... Rozważyłem przez chwilę, czy wspomnieć, że w naszej dotychczasowej podróży wydaliśmy wielokrotność 450 gałek ocznych, ale od tego odstąpiłem.",
"13081": "<Tak, te szaty chyba nie są specjalnie zainteresowane byciem „modnymi”.>",
"13082": "Kiedy nazwisko projektanta niesie dość ciężaru, to ty nie gonisz trendów. Trendy gonią ciebie.",
"13083": "Przybij słynną metkę i absurdalną cenę do czegoś tak wykwintnego, a ludzie poustawiają w kolejki, zanim ruszysz palcem.",
"13084": "Nie trzeba się wykańczać.. by nadążać za każdą drobną modową gorączką.",
"13085": "Ah... Czy toż sam wypatruję prawdziwego konesera mody? Styl tak podobny do naszego... wyrafinowany... elegancki... a to panowanie nad kolorem—wyborny.",
"13086": "Ah, wybaczcie... Porwało mnie, prawda?",
"13087": "Prawda jest taka, że to ja jestem projektantką tej marki.",
"13088": "Och, mogłabym godzinami opowiadać o wszystkich tarapatach, które musiałam pokonać, by mieć ten malutki kącik domu towarowego dla siebie. Założenie marki projektanta w Sisyphe to nie łatwa sprawa, wiecie.",
"13089": "Cóż... przynajmniej zdaje się należeć do przyjaznego obozu.",
"13090": "Czy szukacie konkretnej sylwetki? Jeśli chcecie, wybiorę z mojej kolekcji linię, która wyartykułuje waszą figurę do doskonałości.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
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
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:12]} extra={extra[:12]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|\{\w+\}|\[\d+\]|%|「|」', s))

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
print(f"parts_84.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
