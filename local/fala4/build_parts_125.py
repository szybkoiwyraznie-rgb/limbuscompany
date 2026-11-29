# -*- coding: utf-8 -*-
# fala4 parts_125: RPGSystem 133 seq (18691–18830) — koniec B2 (kolejka klientów,
# gałka w szczelinie, błysk światła) + start B3: skórownicy (hideworkers), gigant
# z twarzami w pancerzu (język systemowy KAPITALIKAMI → PL KAPITALIKI), Ishmael/
# Wieloryb Porowatej Ręki, Prestiż, pilne zamówienie/dopłata, Ryōshū
# „profesjonalistką”, ERA OBFITOŚCI, WĄTPIĄC W INTELIGENCJĘ OBCYCH, Księga.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_125.json"
LO, HI = 18691, 18830

RAW = {
"18691": "... Nie zdołam zrobić dla was niczego, jeśli nie macie biletu z numerem.",
"18692": "Kolejkujący Klient",
"18693": "Nawet nie myślcie o wchodzeniu w kolejkę...",
"18694": "Jak długo tu jestem...? Zgubiłem rachubę...",
"18695": "Jestem teraz zajęty. Muszę skończyć to, zanim kolor zacznie się zmieniać.",
"18696": "Au...!",
"18697": "Tkaniny, które zwisają tutaj, są jaskrawe—odznaczają się pośród nudnej palety pozostałych ubrań w tym obszarze.",
"18698": "Ktoś włożył całkiem dużo pieczołowitości w zebranie tych tutaj.",
"18699": "Stoją w kolejce, czekając swojej kolejności.",
"18700": "Linia malutkich klientów czeka przed nami. Prawdopodobnie ukłują nas tymi igłami, jeśli spróbujemy się przycisnąć obok.",
"18701": "<Przejście prowadzące do składu farb. Na razie szczelnie zamknięte.>",
"18702": "Zdaje się być jakąś przędzalnią. Ustrojstwo wypluwia pasma nici w stałym, równym tempie.",
"18703": "Pasma nici rozlewają się naprzód, nawijając się wokół szpuli. Skąd mogłyby pochodzić?",
"18704": "<Oh, wow...>",
"18705": "Trzy przyciski pojawiają się na wyświetlaczu, który Outis wskazuje.",
"18706": "Hm. Te nici są O. of a K.",
"18707": "Nie uważacie, że idziecie trochę za szybko? Zwolnijcie z niciami tam!",
"18708": "Starannie złożone stosy farbowanej tkaniny są ułożone tutaj.",
"18709": "Dźwięk przypominający tętent pociągu dobiega zza drzwi.",
"18710": "Gdy przybliżam się, by zbadać, światło sączące się przez szczelinę robi się stale jaśniejsze.",
"18711": "<Aaargh!!>",
"18712": "...! Executive Manager!",
"18713": "Czy jesteście nietknięci?! Co widzieliście?",
"18714": "<Słyszałem coś jakby pociąg... i wtedy ten ogromny błysk światła przeszedł przez...>",
"18715": "Outis przegląda każdy cal szczeliny, wtedy wskazuje, jakby znalazła coś.",
"18716": "Coś jest wmontowana w środku. Meursault, czy zdołasz to wyjąć?",
"18717": "Zdołam.",
"18718": "Meursault wyjmuje gałkę oczną ze szczeliny.",
"18719": "Przerywane dźwięki klaksonów pociągu i mruknięć ludzi dobiegają przez szczelinę.",
"18720": "Kartka obok mówi, „Farba w testowaniu. Jeśli zamierzacie jej użyć, weźcie tylko trochę...”",
"18721": "Patrzenie na nią przynosi poczucie spokoju.",
"18722": "Wiadro pełne niebieskiej farby.",
"18723": "Próbowano otworzyć, lecz pieczęć nie chciała ustąpić.",
"18724": "Kiedykolwiek próbuję usiąść, osoba obok Palette przygwołtuje mnie złośliwym spojrzeniem.",
"18725": "Ryōshū celuje w nią własnym odwetowym spojrzeniem. Jej pochwa kołysze się za nią. Jakoś, ten ruch zdaje się być machnięciem ręki kogoś próbującego zatrzymać bójkę.",
"18726": "To nie „robak”. To „Wriggley”.",
"18727": "M-moje przeprosiny. Wy też troszczycie się o Wriggleya dość, by oszczędzić go bólu, nieprawdaż? Lecz Wriggley nie zapłacił żadnej ceny za taką czułość.",
"18728": "To... dlatego, że...",
"18729": "... Nie wiem, jak to wyjaśnić.",
"18730": "Wtedy może jesteśmy bardzo podobni w tamtym względzie. Język często zawodzi, gdzie serce już wybrało.",
"18731": "<Czuję się trochę skonfliktowany.>",
"18732": "Zdaje się, że ciernista droga leży przed nami.",
"18733": "Dlatego jesteście dziwni.",
"18734": "Nawet teraz, wzdychacie... Ale wciąż próbujecie zrobić dla mnie ubrania.",
"18735": "Tak jak złośliwość nie zawsze rodzi się z rozumu, życzliwość nie musi być ważona na kupieckiej wadze.",
"18736": "Rozważcie to, Pwie: wy też troszczycie się o ten robak—",
"18737": "*wzdych* Nic na to nie poradzę, przyjmuję.",
"18738": "Wzdychacie. Wzdych jest do ciężkich czasów.",
"18739": "Robienie ubrań musi być ciężkie, wtedy.",
"18740": "Może to po prostu, że szata młodego Pwie jest unikalnie trudna do zrobienia...",
"18741": "Czemu?",
"18742": "Czy to dlatego, że jestem... i szlachetny, i obrzydliwy w tym domu towarowym?",
"18743": "Hm... raczej jak „specjalny”.",
"18744": "Nie czcicie mnie, i nie uważacie mnie za odrażającego.",
"18745": "Nie prosicie mnie o gałki oczne. Zamiast tego, płacicie gałkami, by kupować mi rzeczy.",
"18746": "Czy mogę zapytać czemu, Kierowniku?",
"18747": "<... Prawdopodobnie. Niemniej... Nie chcę odwracać wzroku od tego, co czuję...>",
"18749": "<Prawda jest taka, że my...>",
"18750": "<Na powierzchni, wygląda, jakbyśmy robili te ubrania całkowicie dla dobra Pwie, lecz...>",
"18751": "Tak. Ściśle mówiąc, nasz cel nie wymierza w altruizm, lecz w wyprodukowanie innego wyniku niż poprzedni.",
"18752": "<Słusznie. Ale Pwie tego nie wie.>",
"18753": "Nawet gdybyśmy powiedzieli Pwie, ten byt nie pojąłby pełnego założenia.",
"18754": "<Wiem, ale... to wciąż czuje się obrzydko, jakbyśmy oszukiwali Pwie bez zamiaru.>",
"18755": "Byt, którego zwemy „Pwie”, zdoła istnieć jedynie tutaj, jak już jesteście świadomi. Nie zdoła istnieć poza Grand Magasin.",
"18756": "<Wiem... Ale co ze wszystkimi rozmowami i czasem, który spędziliśmy razem? Mamy teraz prawdziwą więź z nim.>",
"18757": "To dylemat, który nie ma odpowiedzi. Rozmywanie nad takimi uczuciami jedynie pogorszy wasz niepokój, Kierowniku.",
"18759": "Księga zaktualizowana!",
"18760": "Aha... No tak.",
"18761": "Nic na świecie nie przychodzi bez metki cenowej. Nawet tutaj, w granicach <i>tego</i> domu towarowego...",
"18762": "Kiedyś było więcej skórowników—więcej skór dla wszystkich. Teraz pozostali jedynie wyemerytowani. Interes jest tak ciasny, że zeskrobujemy mięso z resztek surowej skóry i sprzedajemy je na kawałki.",
"18764": "Przybycie eskalatorem. NIETYPOWE ZJAWISKO.",
"18765": "Jakie interesy? Wyczekuję tego. OZNAKOWANO WYJĄTEK UTYLIZACJI ODPADÓW.",
"18766": "Właściciel głosu był tak ogromny, że musieliśmy zadzierać szyje do ich granicy, jedynie by znaleźć jego twarz.",
"18767": "Jesteście anomalni. Przedmioty docierające na to piętro normalnie nie przybywają eskalatorem. JEDNOSTKI POZA ZAKRESEM.",
"18768": "Nie spójne ze zdrowym rozsądkiem. WYMAGANA IDENTYFIKACJA.",
"18769": "Oczekiwałem, że Ishmael wróci z czymś o tym, co liczyło się jako zdrowy rozsądek, a co nie, lecz zamilkła. Przyjmuję, że widziała za dużo do tego punktu, by czepiać się semantyki.",
"18770": "Byt nagle zgjął swoje ogromne ciało w dół, aż było oko w oko z Ishmael.",
"18772": "Proszę zachować spokój. BRAK WROGICH INTENCJI NA TEN MOMENT.",
"18773": "Jego masywny pancerz był usiany dziurami, każda z nich trzymająca coś jakby okrągłą twarz, która gapiła się prosto na nas.",
"18774": "Twarze obracały się niezależnie wewnątrz muszli, wypatrując w wszystkie strony. Widzisko poruszyło trwogę, której nie zdołałem nazwać ani strząsnąć.",
"18775": "... Przypomina mi to Wieloryba.",
"18776": "<... Skoro o tym mówisz, Wieloryb Porowatej Ręki miał część wyglądającą jak pancerz tej jednostki...>",
"18777": "... Hm. OBSEGUJĘ.",
"18778": "Zdaje się... mało powodów, by pozwolić trwodze zapuścić korzenie na razie.",
"18779": "Nosisz... zapach. Won klienta wysokiego Prestiżu...",
"18780": "Ja...?",
"18781": "WYMAGANA PRIORYTETOWA GOŚCINNOŚĆ.",
"18782": "<Może po prostu węszy gruby portfel...>",
"18783": "Szukacie konkretnej skóry? Przyjście aż na „dno” znaczy, że jestecie w pośpiechu, tak? PILNE ZAMÓWIENIE. WYMAGANA DOPŁATA.",
"18785": "Zrozumiano. Wymagacie ubioru szytego na miarę.",
"18786": "Przewidywany nosiciel... potwierdzony.",
"18787": "Może jedynie ulega swojej ciekawości.",
"18788": "Logiczne poznanie biorące priorytet nad pragnieniem. KLASYFIKACJA MANNEQUIN NIEPRAWDOPODOBNA.",
"18789": "Czym jest Wieloryb?",
"18790": "... Chcecie, żebym wyjaśniła Wieloryby? Jest 1-godzinny kurs błyskawiczny, albo 12-godzinny wykład błyskawiczny, jeśli czujecie się odważni...",
"18791": "To był żart. Wyłożę wam wszystko dokładnie innym razem. Innym razem...",
"18792": "Kiedy jest „innym razem”?",
"18793": "Czy nie ma tu, w domu towarowym, żadnych Wielorybów?",
"18794": "Zrozumiano. Rozumienie zweryfikowane. OBSERWACJA ZAMKNIĘTA.",
"18795": "Byt gnął się jeszcze niżej, sprowadzając swoją twarz do poziomu nie z żadnym z nas... lecz z Pwie.",
"18796": "Towarzyszący klienci są tymczasowymi jednostkami, od których oczekuje się powrotu na górę. DŁUGOTRWAŁY POBYT NIEPRAWDOPODOBNY. KLASYFIKACJA OBCYCH POTWIERDZONA.",
"18797": "Porozrzucane po całym domu towarowym. Każdy kącik.",
"18798": "Nie mówicie serio, że musimy sami szukać w każdym zakątku i szczelinie domu towarowego.",
"18799": "Jasne, że nie. Żaden klient nie zdoła przeszukać całego domu towarowego. On zawsze się zmienia i wraca.",
"18801": "Może... wy też pragniecie oglądać taką robotę własnymi oczami? Szata ze Złotej Skóry utkana z wielu arkuszy Złotej Skóry.",
"18802": "Dla dociekliwej duszy z pasją do sztuki krawieckiej, takie pragnienie byłoby jedynie naturalne...",
"18803": "Hm. Propozycja ma zasługi. Szaty ze Złotej Skóry były nieobecne przez wiele pór i mogą już nigdy nie być dostępne. ŻAL I OCZEKIWANIE KRZYŻUJĄ SIĘ.",
"18804": "Ponadto, ta, czyje oko jest tak wyrobione... powinna na pewno wiedzieć, które Złote Skóry trzeba zebrać... nieprawdaż?",
"18805": "Czyż nie jesteś profesjonalistką, która spędziła całe życie w tym rzemiośle, ze skórą zawsze pod twoimi dłońmi?",
"18806": "Lubię, jak zwiecie mnie „profesjonalistką”. NAPĘD AMBICJI STYMULOWANY.",
"18807": "Jestem ciekawy natury istnienia obcych. Odsyłanie zagubionych bytów na ich pierwotne pozycje: czyż to nie los obcych? UTWORZONO NOWE ZAPYTANIE.",
"18808": "Przeskanuję pozostałe Złote Skóry domu towarowego i ustalę okazy wymagane dla tego zlecenia.",
"18809": "To ulga. Na moment myślałem, że będziemy musieli wałęsać się po całym tym miejscu na zawsze...",
"18810": "Nawet my, którzy dźwigamy swoje istnienie, nie zdołamy rzec, dokąd jego kompas naprawdę wskazuje...",
"18811": "Wtedy... czy to ty zdołasz zrobić ten ubiór? Mamy budżet, lecz nie jesteśmy dokładnie zrobieni z gałek ocznych, więc... nie zdołamy zapłacić wiele.",
"18812": "Gałki oczne są przygodne. Materiał jest tym, co ważne.",
"18813": "Szata ze Złotej Skóry wymaga dużej ilości Złotej Skóry, lecz nie mamy żadnej pozostałej. STAN MAGAZYNU WYCZERPANY.",
"18814": "... Otrzymywaliśmy kiedyś wiele premium zleceń takich jak to. Tamte dni były ekscytujące. WYRAŻONO ROZCZAROWANIE.",
"18815": "Było ich kiedyś dużo?",
"18816": "Istynie. To było o tyle pór temu, że ledwie pamiętam... ale to piętro niegdyś trzymało niemało Złotej Skóry. ERA OBFITOŚCI.",
"18817": "Dokąd to wszystko podziało?",
"18818": "Hrrrngh...!",
"18819": "Na krzyk wysiłku jednostki, kilka twarzy wbudowanych w pancerz zniknęło naraz.",
"18820": "Widzę to... CEL NAMIERZONY.",
"18821": "Złote Skóry, które klienci muszą zebrać. Złote Skóry, które musimy wyrobić. Złote Skóry, które wymknęły się z naszych dłoni...",
"18822": "Każda z nich jest ulokowana. ŚLAD POTWIERDZONY.",
"18823": "Ukończenie wymaga, by Złote Skóry przecinały wcześniejsze drogi klientów. UKŁADANKA ZŁOŻONA.",
"18824": "Ich zadanie zdaje się ukończone, zniknięte twarze wsunęły się z powrotem do swoich pojedynczych gniazd na pancerzu.",
"18825": "Powiem wam lokalizacje Skór. Zdołacie zapamiętywać rzeczy, prawda? WĄTPIĄC W INTELIGENCJĘ OBCYCH.",
"18826": "Jasne, gałki oczne to osobna sprawa. ZAKTUALIZUJ KSIĘGĘ.",
"18827": "Wyliczcie lokalizacje. Zapamiętam je.",
"18829": "Byt wyrecytował kompletną listę Złotych Skór, które musielibyśmy uzyskać.",
"18830": "Więc... Złota Skóra musi pochodzić od kogoś, kogo już poznaliśmy lub minęliśmy po drodze?",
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
print(f"parts_125.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
