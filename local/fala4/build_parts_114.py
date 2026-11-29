# -*- coding: utf-8 -*-
# fala4 parts_114: RPGSystem 138 seq (17151–17290) — B1 domy/mięso (zsyp, „Herr Gregor”,
# vendinginformator), Mięsna Soda definicja, Rouge'owie vs Noiry, Rozmyślania Zdobyczy,
# Liquidacja ukrywana przed Grzesznikami (Frau Faust, Herr Gregor), Hala Skór, Sous Chef
# (tic „słyszycie?”), Złoty Kokon w magazynie mięsa Boucher.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_114.json"
LO, HI = 17151, 17290

RAW = {
"17151": "Coś poza oknami spotkało moje spojrzenie.",
"17152": "Ono gestykulowało nam, byśmy byli cisi, wtedy zniknęło.",
"17153": "Dom zdaje się niezamieszkany. Mięso, skóry i podobne materiały leżą w stosach wewnątrz zamiast mebli.",
"17154": "Wszedłem przez otwarte drzwi.",
"17155": "Drzwi są otwarte. Powinniśmy wejść?",
"17156": "Wewnątrz są gałki oczne, ułożone wysoko. Klient, który zdaje się być właścicielem, leży martwy niedaleko, jego brzuch spęczniały jak góra.",
"17157": "Spęczniały brzuch pękł, spryskując podłogę swoimi trzewiami.",
"17158": "Pukałem w drzwi, lecz nie ma odpowiedzi. Ani żadnych znaków życia, owszem.",
"17159": "Nie ma nic poza dreszczową ciszą.",
"17160": "<Myślę, że jesteśmy unikani...>",
"17161": "Gdy podeszliśmy do drzwi, ktoś—czy coś—za nimi chichnął.",
"17162": "<Meursault!>",
"17163": "<Czy z tobą wszystko okej?!>",
"17164": "Poniósłem naskórne rozcięcia, lecz nie są one dość poważne, by mi przeszkadzać.",
"17165": "Gdy Meursault wstaje i prędko strzepuje się, mogłem słyszeć kogoś—czy coś—chichoczącego z niego.",
"17167": "<Ta się nie otworzy, zdaje się.>",
"17168": "Co się stało?",
"17169": "Odmówiono nam wstępu.",
"17170": "Nie możemy... wejść?",
"17171": "Nie. Zdaje się, że Meursault nie spelnia warunków wymaganych do wejścia.",
"17172": "Tak jak ja.",
"17173": "Pwie uśmiechnęło się lekko, wtedy stanęło krok bliżej Meursaulta.",
"17174": "Wygląda, jakby gruba kurtyna zaciemniająca została zaciągnięta za wąskim oknem.",
"17175": "... Co jakiś czas, coś robi mokry <i>chlip</i>, jakby coś było wyciskane.",
"17176": "Pochyliłem się w stronę kurtyny znowu, by posłuchać więcej.",
"17177": "Mokry plask rozległ się z wewnątrz. Chwilę później, kurtyna dała mały szarpnięcie z ostrym chlapnięciem.",
"17178": "... Coś zdaje się prysnęło i rozpryskało po całej.",
"17179": "Żadne inne dźwięki nie nadążają.",
"17180": "... Choć co jakiś czas, myślę, że słyszę krople spadające spod kurtyny.",
"17181": "Przeglądanie przez lekko otwarte drzwi ujawnia rzędy mięsnych kłoków, gęsto ułożonych po całej drewnianej podłodze.",
"17182": "... Trudno powiedzieć skąd lub co było tym mięsem.",
"17183": "Przez okno, wielka, nieidentyfikowalna rzecz karmi tym, co wygląda jak skóra, dziurą w ścianie.",
"17184": "Ja też chcę zobaczyć.",
"17185": "Pwie staje na palcach, próbując zobaczyć, co za oknem.",
"17186": "Tamta apertura jest tego rodzaju szeroko stosowaną do utylizacji odpadów w zabudowach wielolokalowych. Określana jest także jako „zsyp”.",
"17187": "Ale... czy to nie jest po prostu dom wolnostojący?",
"17188": "To jest zdrowy rozsądek ustanowiony wewnątrz Miasta, Herr Gregor. Trudno zastosować tę samą miarę do sposobu rzeczy w Symbolicznym.",
"17189": "Hm... mówisz, że zsyp nie jest tu konceptem zdrowego rozsądku wtedy...?",
"17190": "... Po raz kolejny rozciągam dwóch Grzeszników, zanim ich sprzeczka może się pogorszyć.",
"17191": "Tylko jedna dziwaczna przygoda na próbę, zdaje się.",
"17192": "Automat vendingowy i informator w jednym. Automat vendinginformator. Możemy coś z niego kupić.",
"17193": "Coś jest przyklejone do jego krawędzi.",
"17194": "Czerwonawe kawałki mięsa, skóry i tym podobne są wystawione. Wyglądają świeżej niż kawałki zwisające na zewnątrz.",
"17195": "Coś leży na podłodze przed eskalatorem.",
"17196": "Meursault pozyskał 10 gałek ocznych.",
"17197": "Eskalator, którego początek i koniec równie leżą poza percepcją... Eskalator, który nawet się nie porusza w żadnym kierunku... Czym zdefiniowałbym ten eskalator?",
"17198": "Coś jest widoczne pośród trupów obgryzionych do czysta.",
"17199": "Nie będzie już pragnął.",
"17200": "W Grand Magasin, gdzie ani głód, ani pragnienie nie istnieją... czym jest to, na czym im zależy? Czym jest ich głód różny od tego Le Rouge?",
"17201": "Żadnej odpowiedzi.",
"17202": "Trudno powiedzieć, czy słony zapach w powietrzu przychodzi z morza czy z krwi.",
"17203": "Światło całkowicie opuściło ich oczy.",
"17204": "Nawet nie drga. Najprawdopodobniej martwi.",
"17205": "... Szkoda. Awansuję ją na Sous Chef, a ona sobie wychodzi.",
"17206": "Teraz Soda z Sali Jedzenia nie będzie miała potrzebnego kopa przez chwilę.",
"17207": "No, cokolwiek nas tam zaniosło, mamy prostą drogę przed sobą. Weźmy ją.",
"17208": "... Myślisz, że oni mogą być Noirami?",
"17209": "Nie! Spójrz na ten portfel—one muszą być Rouge'ami!",
"17210": "Tak czy siak, oni wyraźnie są w wyższych tierach niż my...",
"17211": "O-oni nas widzieli. Powinniśmy uciekać?",
"17212": "Nie. Oni są oczywiście nabici w kasę. Może byliby skory dać nam kilka gałek ocznych...",
"17213": "Czemu oni boją się nas?",
"17214": "Prawdopodobnie bo nie wyglądamy na nic podobnego do nich. Powietrze tu na dole jest inne niż na wyższych piętrach... bardziej jak Zaułki, gdybym miał porównać...",
"17215": "<Normalnie, zatrzymalibyśmy te dwa i wyciśnęlibyśmy, cokolwiek informacji zdołalibyśmy...>",
"17216": "Lecz tym razem, już znamy, gdzie jest kokon. Co znaczy...",
"17217": "<... Zostawmy je w spokoju i zbierzmy Rozmyślania Zdobyczy.>",
"17218": "Oni ignorują nas... Dobrze... Trzymajcie oczy w dół. Nie dajcie im powodu, by spojrzeć z powrotem...",
"17219": "T-tyle tylko, pospieszcie się i spadajcie...",
"17220": "By oszczędzić sobie kolejnej salwy identycznych pytań, obniżyłem swój głos do szeptu...",
"17221": "... I poprowadził wszystkich prosto obok mieszkańców mamroczących w naszym śladzie.",
"17223": "Co oni wszyscy tak wrzucają do swoich ust?",
"17224": "To jest Mięsna Soda.",
"17225": "„Mięsna Soda”?",
"17226": "... Najtańsze dostępne pożywienie, konsumowane wyłącznie, by tłumić głód. Ona odtwarza... smaki zatrzymane w pamięci konsumenta.",
"17227": "Meursault jakoś wyglądał o ułamek bardziej zmęczony niż zwykle, gdy znaki zapytania trwały w mnożeniu się.",
"17228": "<Może zdołamy znaleźć tu na dole coś, co Pwie rzeczywiście może zjeść?>",
"17229": "<Co tam w toalecie?>",
"17230": "Zawsze tak samo, rzecznym. Don Quixote rozkoszuje wszystkich swoimi wielkimi przygodami... opowiadając też wszystkim o Pwie tu...",
"17231": "W porównaniu do gdyśmy ich po raz pierwszy napotkali, Pwie stało się...",
"17232": "<Stało się?>",
"17233": "... Bliżej was.",
"17234": "Nie potrafiłem powiedzieć, czy Faust miała na myśli fizyczną odległość między nami, czy naszą, tak by rzec, koleżeńskość...",
"17235": "<Tak. Chyba tak mamy.>",
"17236": "No dobrze, wtedy... Więc ta linia ma śledzić Hala Skór gdzieś na piętrach podziemnych, co?",
"17237": "<Prawda. Musimy mieć ubrania uszyte dla Pwie...>",
"17238": "<Czemu tak na mnie patrzysz?>",
"17239": "Zdajesz się postępować z przekonaniem.",
"17240": "Jesteś <i>pewien</i>, że ten bieg działań—i żadne inne—jest koniecznym, by misja posuwała się według planu.",
"17241": "Nie wiedziałem, jak długo dłużej mogę kontynuować ukrywanie prawdy przed Grzesznikami...",
"17242": "Lecz nawet tak, mój wyrok pozostał niezmieniony: lepiej było nie mówić im o Liquidacji na razie.",
"17243": "Niektórzy Grzesznicy zdają się pochwycili to na swoje sposoby, ale... rzecznym, że żaden z nich nie zdołałby przypomnieć to z taką samą straszną jasnością jak Meursault i ja.",
"17244": "Poza gryzącym niepokojeniem w moich trzewiach, było też tamte kryptyczne ostrzeżenie, które dama w toalecie nam dała—dopóki w pełni nie rozumiem, co miała na myśli, nie mogę dzielić się tym z resztą drużyny.",
"17245": "<Potrzebujemy Meursaulta, by „zdefiniował” eskalator znowu, by zejść na B2. Lecz wątpię, że to wszystko, co jest do tego.>",
"17246": "... Nie, Kierowniku. Będziemy też wymagać kokonu... który posuwał się ku centrum i emitował światło.",
"17247": "Jedyną korzyścią biegania w pętli... było to, że mogłem złapać swoje bearingi daleko szybciej, niż zdołałbym inaczej.",
"17248": "... Co to kokon?",
"17249": "Tak, co to „kokon” ma znaczyć, Szefie kolego?",
"17250": "<Teraz dostaję to samo pytanie w stereo...>",
"17251": "... T-to straszliwie precyzyjne, nie? Hm. Nie sądzę, by nawet Frau Faust kiedykolwiek rzuciła nam lokalizację aż do punktu kompasu tak.",
"17252": "Te dwie metody są kategorycznie niepodobne, więc porównywanie tego do procesu Faust jest nieracjonalne. Dokładniejszą charakterystyką byłoby...",
"17253": "To jest mechanizm wymagany, by kontynuować nasz zstęp pod ziemię.",
"17254": "Prawda... I to jest coś, czego nauczyliście się wyżej, na jednym z wyższych pięter?",
"17255": "<No... mniej więcej.>",
"17256": "... Rozumiem. Ale co robak ma wspólnego z ruszeniem eskalatora?",
"17257": "... Nie jestem jedynym zastanawiającym się nad tym, co? Co?",
"17258": "Znam, gdzie jest ulokowany.",
"17259": "Biorąc względną lokalizację eskalatora, przed którym stoimy, za nasz punkt odniesienia, powinien być składowany w magazynie sklepu rzeźnickiego na południowy wschód.",
"17260": "<H-on po prostu zrobił bardzo porządną robotę pytania w okół. To wszystko.>",
"17261": "Poczułem się szczęśliwym przez minutkę; myślałem, że odpocznę po przejściu piątego piętra z marszu... Tyle z tego, co? No, dobrze.",
"17262": "Wszyscy robili aferę, gdy wyskoczyliśmy prosto z powrotem do toalety tak szybko po wyjściu. Coś o nierównej wadze pracy, loterii pięter i tak dalej...",
"17263": "A tymczasem, Yi Sang wyglądał wręcz ponuro, bo czuł, że nie zrobił dość. Hah.",
"17264": "... Czemu właśnie powtórzyłem to? Tak, Sous Chef jest jak asystent szefa kuchni. Zasadniczo drugi-najwyższy kucharz w kuchni.",
"17265": "Huh. Ta rutyna pytanie-i-odpowiedź zaraża. Prawie zapytałem o coś, co już wiedziałem.",
"17266": "Szukamy Złotego Kokonu, towaru specjalnego trzymanego w magazynie mięsa Boucher.",
"17267": "Lecz składniki w magazynie mięsa Boucher nie są na sprzedaż, słyszycie?",
"17268": "Każdy ostatni kęs z nich musi pójść do sody, słyszycie?",
"17269": "Tch. My sami potrzebujemy go dość pilnie... Czy jest jakiś sposób, byśmy się dogadali?",
"17270": "Hm... Może jeśli przyniesiecie właściwy zamiennik, możecie się wymienić, słyszycie?",
"17271": "Zobaczmy, czy zdołacie być właściwym zamiennikiem, słyszycie?",
"17273": "Hm... Na pewno nie ty, słyszycie? Głowy z kałamarniczego atramentu przychodzą cały czas; one za grosz, słyszycie?",
"17274": "Ta wygląda zbyt twarda, by ją gotować, słyszycie?",
"17275": "A ta jest... rzadka, lecz nasz wywar nie potrzebuje więcej rozciągniętego czasu, słyszycie?",
"17276": "Sous Chef okrążyła nas, powąchała powietrze, wtedy zdaje się krótko zatrzymała przed Gregorem... przed udaniem się w stronę Pwie.",
"17277": "... Co?",
"17278": "*sniff* *sniff*",
"17279": "*sniff* *sniff*",
"17280": "Hrrrnnn...",
"17281": "... To łaskocze.",
"17282": "Ktokolwiek to zrobił, zrobił to z chciwością zbyt wielką dla kogokolwiek, słyszycie? To jest...",
"17283": "<Czy ona chce... użyć Pwie jako składnika?>",
"17284": "Yikes, to jest...",
"17285": "Nie możecie <i>nigdy</i> przyczynić tego składnika, słyszycie? Gdyby coś takiego zostało wrzucone do naszej sody... konsekwencje byłyby <i>WIELKIM</i> nie-nie, słyszycie?",
"17286": "Nie możecie stać się składnikiem, słyszycie? Nie powinno was nawet tu na dole być, słyszycie?!",
"17287": "To jest katastrofa, słyszycie?! Stać się coś naprawdę złego, słyszycie?! Mówię, co wyście narobili, słyszycie?!",
"17288": "<Wygląda, że zaraz na nas rzuci się...> ",
"17289": "Hej, ochłoń...",
"17290": "Czym wyście ludzie rzekomo być, słyszycie?",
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
print(f"parts_114.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
