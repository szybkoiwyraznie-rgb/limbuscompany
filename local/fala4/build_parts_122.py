# -*- coding: utf-8 -*-
# fala4 parts_122: RPGSystem 140 seq (18271–18410) — Południowy Błękit (notatka Palette),
# bilet z numerem i filozofia kolejki (Yi Sang), Kromer przeniknęła w ścianę, maszyna
# przędzalna: ekstrakcja/przędzenie/barwienie, nici ze skóry Meursaulta (S.I.T.,
# S.E.N.I.T. „rozdziel każdy nerw w nici”, O. of a K.), Needlekin Robotnik, Araya
# radzi przestać zachowywać się jak dziecko; drzwi-tętent pociągu (Pwie wchodzi
# w szczelinę), próbka farby błękitu nieba, Trociny, farby z etykietami (CZYSTOŚĆ,
# PREMIUM, NIE TA), T.A.R.T. („palący i rapsodyczny smak”), Pwie o farbie „chlupot-chlup”,
# kanapa w szał kolorów, nici-pojedynek (P.T. → Sinclair: „wybijanie ich z drogi”).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_122.json"
LO, HI = 18271, 18410

RAW = {
"18271": "[Kiedy cień skurczył się poza widzialność, światło słoneczne jest niebieskie.]",
"18272": "[Trochę prześwietlone, ale to jest kolor, którym pomaluję to miejsce. W końcu to ulubiony kolor mojej siotry... Południowy Błękit.]",
"18273": "Pokrywka wciąż zamknięta. Czy Palette zapomniała o tej partii, czy...?",
"18274": "Jest tam porzucony bilet z numerem.",
"18275": "Bilet z numerem. Rzecz, którą dranie biorą, by zabezpieczyć miejsce w kolejce.",
"18276": "... No i czemu czekają w kolejce? Nie mogą po prostu wejść?",
"18277": "Nie zdołają, ponieważ każdy w kolejce pragnie wejść jako pierwszy.\\nW związku z tym wspólnie umawiają się stworzyć regułę zwaną „kto pierwszy, ten lepszy”, i obdarzyć wynikającą kolejkę legitymizacją.",
"18278": "Mm... Nie wiem. Czy muszą? Tylko dlatego, bo wszyscy tak mówią?",
"18279": "Tak. Ponieważ każdy w kolejce dzieli tę samą wiarę, że wszystkie godziwe cele wymagają od ich tropicieli czekania, i ponieważ mają wiarę, że czekanie jest uczciwe dla wszystkich, stosują się do niej.",
"18280": "Uczciwie...",
"18281": "... Sprawiedliwość jest iluzją. Choć może zdawać się, że wszyscy czekają w tej samej kolejce pod tymi samymi regułami, to po prostu nie tak obraca się świat.",
"18282": "Putty kroknęła naprzód, blokując naszą drogę.",
"18283": "Rzeczy sączące się z mięsa...",
"18284": "Wylizujcie je wszystkie... nie zostawiajcie żadnego z tyłuuu...",
"18285": "To zaboli, lecz nie zdoła temu zaradzić. Czego wy pragniecie i czego my pragniemy nigdy się nie spotkają...",
"18286": "Róbmy wszystko, co zdołamy, by zatopić wzajemne pragnienia do końca.",
"18287": "Duże kadzie farby blokują drogę. Meursault próbuje je odsunąć, lecz nie ruszają się.",
"18288": "Szpule czystej białej nici są nawinięte tutaj.",
"18289": "Zdaje się być jakąś przędzalnią. Ustrojstwo wypluwia pasma nici w stałym, równym tempie.",
"18290": "Pasma nici rozlewają się naprzód, nawijając się wokół szpuli. Wciąż żadnej poszlaki, skąd pochodzą.",
"18291": "To jest ściana, w którą Kromer „weszła”. To nie złudzenie ani nic—ona faktycznie przeniknęła w pełną ścianę.",
"18292": "Bzdury warte nic na podłodze. Czy ta kobieta upuściła to?",
"18293": "<No, sądząc po tym, jak z nami interakcjonuje.. prawdopodobnie zostawiła to tutaj celowo.>",
"18294": "<Meursault, weź to na razie. Może się przydać.>",
"18295": "Jak sobie życzysz.",
"18296": "Maszyna wygląda na skomplikowaną w obsłudze.",
"18297": "<Meursault, czy wiesz, jak to obsłużyć?>",
"18298": "Nie jestem obeznany z procedurami pracy niższych pięter Sisyphe.",
"18299": "Tymczasem, Outis zaczęła manipulować skomplikowanym wyświetlaczem maszyny.",
"18300": "Hm... Nie pojmuję jeszcze zasady działania, lecz mam ogólne ujęcie struktury.",
"18301": "Interfejs przedstawia trzy funkcje: ekstrakcję, przędzenie i barwienie. Twoje rozkazy, Executive Manager?",
"18302": "Trzy przyciski pojawiają się na wyświetlaczu, który Outis wskazuje.",
"18303": "Są trzy przyciski na ekranie.",
"18304": "To maszyna, która wyciągnęła nić z Meursaulta. Nie zdaje się być żadnego powodu, by próbować znowu.",
"18305": "Z niepokojącym warkotem, maszyna zassała łatkę skóry Meursaulta na swoją powierzchnię.",
"18306": "Hm. Te nici są O. of a K.",
"18307": "... Czy... zamierzacie wcisnąć znowu, Executive Manager?",
"18308": "Chcesz to S.I.T.?",
"18309": "Ona pyta, czy waszym celem jest sprawić, by skóra „rozpadła się w nici”, Kierowniku.",
"18310": "<N-nie, nie o to mi chodzi... Ale czy Sinclair już kiedyś interpretował tamto?>",
"18311": "On interpretował „S.E.N.I.T.” kiedyś w busie. To znaczy „rozdziel każdy nerw w nici.”",
"18312": "<Naprawdę nie pamiętam, jaki był kontekst, gdy to rzekła.>",
"18313": "Szpula nici plumpnęła z tego ustrojstwa.",
"18314": "Zdaje się to być nić zrobiona z... skóry Meursaulta.",
"18315": "Nie powinno być żadnego powodu, by wciśnąć ten przycisk znowu.",
"18316": "Nicie dzwonią lekko, gdy maszyna napina je mocno.",
"18317": "Zaczynają się mnożyć...",
"18318": "Needlekin Robotnik",
"18319": "... Uh, nie powiedziano nam nic o zwiększonym wolumenie produkcji.",
"18320": "Needlekin Robotnik 2",
"18321": "Powoli-powołu! Delikatnie-delikatnie! Zepsujecie to!",
"18322": "... Klienci pracujący nieopodal gwoździują nas spojrzeniami.",
"18323": "... Oskarżające spojrzenia wokół mnie są zbyt ostre, by ryzykować wciśnięcie znowu.",
"18324": "Ostrzeżenie stanowi, że żadna farba nie jest dostępna.",
"18325": "Z wszelkim szacunkiem, Executive Manager... czy mogę zapytać, czym dokładnie jest to, co zamierzacie osiągnąć?",
"18326": "<... To znaczy... Czasami człowiek po prostu chce powciskać przyciski, prawda?>",
"18327": "Gdy próbuję wbić przycisk raz jeszcze, coś puka mnie w łokieć.",
"18328": "Obróciłem się i znalazłem pochwę Ryōshū, Arayę.",
"18329": "Na moment, mógłbym przysiąc, że usłyszałem, jak mówi, „Naprawdę powinieneś przestać zachowywać się jak dziecko...”",
"18330": "Tak, powinienem przestać. To robi się absurdalne.",
"18331": "Farbowane tkaniny zwisają tutaj.",
"18332": "Pospieszne kroki przybiegają z gdzieś, gdy badam tkaninę.",
"18333": "<Słyszałem coś w rodzaju tętentu pociągu ostatnim razem, dochodzącego stąd...>",
"18334": "<... Ja też chcę wiedzieć.>",
"18335": "... Zdaje się, to dziecko zdoła wchodzić w miejsca, których my nie, tak jak pozostali klienci domu towarowego.",
"18336": "<Będziemy musieli przykładać szczególną uwagę do naszych pleców i upewnić się, że nas śledzi.>",
"18337": "Dźwięk przypominający tętent pociągu dobiega zza drzwi. Przybliżam się, by zbadać, ale w odróżnieniu od poprzednio, nie zdołam zobaczyć żadnego światła.",
"18338": "<Zdołam usłyszeć dźwięk, ale...>",
"18339": "Zaciekawione, Pwie podeszło do mnie, gdy sprawdzałem drzwi...",
"18340": "<Hę? Zaraz!>",
"18341": "... i zniknęło w szczelinie.",
"18342": "... Ono wróci wkrótce, Kierowniku.",
"18343": "Meursault miał rację. Pwie wróciło w mniej niż minutę.",
"18344": "Nicie biegną w środku. I wtedy przystanęły, i znów pobiegły. Czemu one to robią?",
"18345": "Przerywane dźwięki klaksonów pociągu i mruknięć ludzi dobiegają przez szczelinę.",
"18346": "To farba błękitu nieba o wyjątkowo czystym odcieniu.",
"18347": "Kartka obok mówi, „Farba w testowaniu. Jeśli zamierzacie jej użyć, weźcie tylko trochę...”",
"18348": "... Nieźle. Ma pewną wartość estetyczną.",
"18349": "Żadna zapłata gałkami ocznymi zdaje się nie być wymagana. Powinno być okej zarekwirować małą próbkę.",
"18350": "<Napełnijmy tylko jeden pojemnik, Meursault.>",
"18351": "Otrzymano próbkę farby błękitu nieba.",
"18352": "Nic poza smolistą ciemnością. Meursault sięga w stronę maleńkiego mgnienia światła tak słabego, że jest prawie niemożliwym do zauważenia.",
"18353": "Meursault pozyskał Trociny.",
"18354": "Zielona farba.",
"18355": "Jak ostatnim razem, patrzenie na nią przynosi poczucie spokoju.",
"18356": "Farba o żółtym odcieniu. Na pierwszy rzut oka, niemal zdaje się złota.",
"18357": "Obcy. To nie Złota Farba, więc przestańcie krążyć wokół niej.",
"18358": "Niebieska farba. Ryōshū odwraca głowę, wyglądając niezadowolona. Może lazurowy odcień przypomniał jej błękitną poświatę Korytarza Pinky Nursefather.",
"18359": "Araya, z drugiej strony, dudni radośnie, gdy podchodzimy do niebieskiej farby. Może niebieski to jej ulubiony kolor.",
"18360": "Pojemnik napełniony czerwoną farbą. „DO DOSTARCZENIA NA B3” jest napisane wzdłuż jego boku.",
"18361": "Lubię ten kolor.",
"18362": "Oho?",
"18363": "T.A.R.T.?",
"18364": "<... Tarta? Co ma deser do tego?>",
"18365": "„Palący i rapsodyczny smak”, Kierowniku.",
"18366": "Nie wiem. Widok tego koloru po prostu sprawia, że czuję spokój.",
"18367": "Jest napełniona farbą błękitu nieba o wyjątkowo czystym odcieniu.",
"18368": "Niebieska farba. Ryōshū odwraca głowę, wyglądając niezadowolona. Może lazurowy odcień przypomniał jej błękitną poświatę Korytarza Pinky Nursefather.\\nAraya, z drugiej strony, dudni radośnie, gdy podchodzimy do niebieskiej farby. Może niebieski to jej ulubiony kolor.",
"18369": "Wiadro pełne fioletowej farby. Etykieta na boku mówi „CZYSTOŚĆ - ODPOWIEDNIA”.",
"18370": "Wiadro pełne niebieskawo-fioletowej farby. Etykieta na boku mówi „CZYSTOŚĆ - JESZCZE NIE SPRAWDZONA”.",
"18371": "Wiadro, powoli napełniające się czerwonawo-fioletową farbą. Etykieta na boku mówi „PREMIUM”.",
"18372": "Mówi „DO WYRZUCENIA”. Na drugie spojrzenie, faktycznie wygląda trochę mętnie.",
"18373": "Ohh, może to jest Złota Far—ah. Jest etykieta z napisem „NIE TA” przyklejona na boku wiadra. Chyba to nie to...",
"18374": "Ciągle muszą je mylić.",
"18375": "Etykieta mówi: „UTYLIZACJA”.",
"18376": "Wiadro zielonej farby.",
"18377": "To wiadro jest szczelnie zamknięte.",
"18378": "<Hej, tu jest wiadro przejrzystego płynu. Może to L'Incolore?>",
"18379": "... Nie możemy rzec pewnie, Kierowniku. To może być inny płyn, równie przejrzysty.",
"18380": "Przejrzysta farba...?",
"18381": "Nie, nie. To nie jest przejrzyste.",
"18382": "Oho, nie jest? Wtedy na co wygląda dla ciebie?",
"18383": "Ona jest... cicha... smutna... i chlupot-chlup.",
"18384": "To nie najbardziej odpowiedni zbiór przymiotników do opisu koloru, prawda?",
"18385": "Dyletant. Sztuka nie jest jedynie prostą obserwacją i odtworzeniem widzialnych kolorów.",
"18386": "<Tak czy siak, Pwie akurat nie robi sztuki teraz, prawda?>",
"18387": "Pwie gapiło się w wiadro przez chwilę, wtedy odwróciło się.",
"18388": "Moje nogi bolą. Chcę usiąść.",
"18389": "Hm. Może powinniśmy kupić kanapę do waszego wyłącznego użytku z Hali Mebli na 4F, Executive Manager.",
"18390": "Kanapa, która podąża za wami, pozwalając wam siadać kiedykolwiek i gdziekolwiek potrzebne, by wasze nogi się nie męczyły...",
"18391": "<... W porządku. Myślę, że jestem okej na nogach.>",
"18392": "Pwie wskazuje na kanapę obryzganą wszelkimi sortami kolorów.",
"18393": "Jeśli chcecie usiąść, wystarczy usiąść.",
"18394": "Ryōshū podniosła Pwie i posadziła je na kanapie.",
"18395": "Putty cicho gapiła się tam i z powrotem między kanapą a Ryōshū, wtedy skierowała uwagę na farby bez słowa.",
"18396": "<Czyli można tu było siadać...? Wtedy pozwólcie mi też zrobić przerwę...>",
"18397": "Gdy ruszam, by usiąść, Putty unosi jedną ze swoich nóg ostrych jak szydło.",
"18398": "<... Tak, nieważne. Po prostu stanę.>",
"18399": "Ta kanapa jest miła i mięciutka, lecz nie jest dokładnie krzepka. Dzieciak jest okej, ale prawdopodobnie zapadnie się od razu, gdy jedno z was na nią siądzie.",
"18400": "Kanapa pomalowana w szał kolorów.",
"18401": "<Nicie owinęły Meursaulta w mgnieniu... i był martwy.>",
"18402": "Wyprzedzenie go byłoby trudne... zwłaszcza z tamtą lepką farbą przeszkadzającą naszemu ruchowi...",
"18403": "Hm... Może być skuteczniejsze raczej przeszkodzić jego ruchowi.",
"18404": "<Pomyślmy o tym, jak stąd wyjdziemy.>",
"18405": "<Samo bicie we wszystko, co widzieliśmy, nie dowoziło nas nigdzie.>",
"18406": "<Musimy najpierw zniszczyć nici.>",
"18407": "Jest o wiele za dużo nici lecących w nas... Zdaje się, unikanie to nasz jedyny ratunek, Executive Manager.",
"18408": "*puff* P.T.—",
"18409": "<Sinclair.>",
"18410": "Ona rzekła... „Co powiecie na wybijanie ich z drogi?”",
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
print(f"parts_122.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
