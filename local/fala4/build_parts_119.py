# -*- coding: utf-8 -*-
# fala4 parts_119: RPGSystem 136 seq (17851–17990) — Noir-urzędnik (Hala Odzieży
# Codziennej), domy-mimy (Fragment Mapy), klienci-sprzedawcy kierunków (spiralne
# skorupy = ślimaki), debata o nostalgii (Meursault odmawia sody), Złoty Kokon płacze,
# kawa Matki (Jeanne), start B2: Kolorowa Motka, Executive Manager, Queueing Needlekin.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_119.json"
LO, HI = 17851, 17990

RAW = {
"17851": "Noir-urzędnik wznawia układanie tkaniny.",
"17852": "... Hm? Czy potrzebujecie czegoś?",
"17853": "Chcemy zapytać o naturę tych tkanin.",
"17854": "To są belki tkaniny wniesione z B2. Hala Odzieży Codziennej złożyła zamówienie.",
"17855": "No i proszę. Czemu po prostu nie zapytać tego urzędnika? Skoro przyszły z B2, oni powinni znać drogę tam, nie?",
"17856": "Wiedza jak wrócić z danego miejsca nie jest tym samym co wiedza jak tam dotrzeć. Prawdopodobieństwo, że ta jednostka zna oba, jest jednak wysokie.",
"17857": "Z jakiegoś powodu, mogę czuć ich spojrzenie przybite do mojej głowy. Powinienem pewnie pokazać im przedmiot, który otrzymaliśmy na 3. piętrze, na wszelki wypadek.",
"17858": "To jest... Ah. Jesteście na erracie dla tych na trzecim piętrze, widzę. Jeśli chcecie zstąpić na niższe piętra, po prostu weźcie eskalator prowadzący w dół. Ci, którzy znają swoje wyznaczone destynacje, nie mają powodu gubić drogi.",
"17859": "<... To brzmi dużo jak to, co nam powiedziano o Korytarzach.>",
"17860": "... Kimże wy właściwie jesteście?",
"17861": "Co jakiś czas, niecna sylwetka przechodzi za oknem.",
"17862": "Dom przypominający zwyczajną prywatną rezydencję. Nikt nie odpowiada, gdy pukamy.",
"17863": "Coś zdaje się czaić za oknem.",
"17864": "Zapukano w drzwi.\\nPośpieszne kroki uciekają na dźwięk, a wtedy obecność znika.",
"17866": "Na moment, miałem wrażenie, że coś podgląda przez szczelinę w drzwiach.",
"17867": "W mgnieniu, gdy Meursault uchwycił klamkę, nieznana siła cisnęła go do tyłu.",
"17868": "<…?>",
"17869": "Whoa... co to jest, rutyna mima czy coś?",
"17870": "Meursault wyraźnie uchwycił klamkę i poruszył się, jakby wyrywając drzwi otworem. Lecz drzwi same pozostawały dokładnie tam, gdzie były.",
"17871": "Dotykowe wrażenie obracania klamki i pchnięcia drzwi otworem było tam.",
"17872": "Uh... Może twoja głowa nigdy nie domknęła się do końca po tym, jak Alterationista otworzył ją wyżej... Szefie kolego, może nakręcisz dla niego zegar?",
"17873": "Wiesz, ten fella ma podstępny zmysł do slapsticku.",
"17874": "Hm? No, spójrz na to.",
"17875": "... Zdaje się, że Gregor właśnie doświadczył dokładnie tego samego.",
"17876": "Metal dzwoni o metal ciężkim brzękiem.",
"17877": "<Co on robi...?>",
"17878": "... Rozciągam dwóch Grzeszników, zanim ich sprzeczka może się pogorszyć.",
"17879": "Co to właściwie było? Mimo dziwacznego fenomenu, chwytam klamkę raz jeszcze i próbuję pchnąć drzwi otworem—lecz odmawiają ruszenia się.",
"17880": "Meursault pozyskał Fragment Mapy.",
"17881": "Eskalator, którego początek i koniec równie leżą poza percepcją.",
"17882": "Nazywajcie mnie Sous Chef, słyszycie?",
"17883": "Nie będzie już tak głodnym.",
"17884": "W końcu, uwolnieni od ich bólów głodu.",
"17885": "Choć jedynie mała część jego została obcięta, teraz nie czuje się różny od jakiegokolwiek innego kawałka mięsa tutaj.",
"17886": "Tak czy siak, oni wyraźnie są w wyższych tierach niż my...",
"17887": "<... Czemu nie zapytać ich o kokon?>",
"17888": "Sure. Zdołam rzec, że są miejscowymi nawet na pierwszy rzut oka. Zobaczmy, co wiedzą.",
"17889": "Hej, fellas! Tak, wy dwa—te w łatach. Oboje!",
"17890": "T-tak jest?",
"17891": "Gdy dwaj klienci podeszli, Meursault pokazał im obrazek kokonu z przepisu.",
"17892": "10 gałek ocznych, a powiemy wam od razu!",
"17893": "10? Powinniście byli poprosić o 30! 10 ledwie kupuje jeden kubek sody!",
"17894": "Zamknij się! Co jeśli poprosimy o tyle i oni odmówią?",
"17895": "<Zapłaćmy im po prostu, czego chcą, i weźmy kierunki.>",
"17897": "Ahem. Wyjdźcie na tamten korytarz i podążajcie za spiralnymi skorupami.",
"17898": "Spiralne skorupy?",
"17899": "F-za kolejne 10 gałek ocznych, zdołamy wyjaśnić—",
"17900": "One są prawdopodobnie... skorupami ślimaków.",
"17901": "Tamten obszar był niegdyś ich siedliskiem, najprawdopodobniej.",
"17902": "Czy widzieliście kiedyś kokon przypominający ten?",
"17903": "Zdaje się, pozyskaliśmy wszelkie potrzebne informacje. Mamy tu jakiekolwiek dalsze interesy?",
"17904": "Gdy tylko Faust skończyła mówić, oczy klientów rzucały się wokoło, wymieniając spojrzenia. Wtedy scurried w dal, nasze gałki oczne kosztownie gniazdujące w ich dłoniach.",
"17905": "Przejdziemy teraz do Sali Jedzenia.",
"17906": "J-ja nie sądzę...",
"17907": "Wygląda pysznie... może to jakieś nowe menu, które przyjęło się na Sali Jedzenia?",
"17908": "Hm... Nie wygląda... bardzo... jadalnie dla mnie...",
"17909": "Gregor spojrzał na stan kłoków mięsa porozrzucanych wokół nas i pozwolił zdaniu ucichnąć.",
"17910": "... Choć ludzie tutaj mogliby rzec inaczej.",
"17911": "<Może powinniśmy spróbować Sali Jedzenia?>",
"17912": "Która droga prowadzi do Sali Jedzenia?",
"17914": "Jedna rzecz, zanim przekazę towar. Wy nie potrzebujecie larwy, prawda? Potrzebujecie jedynie Złotego Kokonu?",
"17915": "Dzięki za układ wygrana-wygrana, słyszycie?",
"17916": "A tu mała coś na koszt domu, słyszycie?",
"17917": "Hm? Na koszt domu?",
"17918": "Możecie mieć jeden kubek sody, słyszycie? Ona z końca tej pory, więc nie jest tak musująca... lecz smak jest cały tam, słyszycie?",
"17919": "Innymi słowy... ekwiwalent płaskiego napoju gazowanego.",
"17920": "Dziękuję.",
"17921": "Czy nie ma żadnych pozostałych zadań na tym piętrze?",
"17922": "<Rzekli, że kokon zdoła być uprzedzony w motkę na B2, więc... tak, skończyliśmy tutaj.>",
"17923": "Widziałem przejście dalej w dół korytarza, które powinno zawieźć was fellas na dół.",
"17924": "Przejdziemy teraz do dolnego końca korytarza.",
"17925": "Zaraz—czy mogę przynajmniej wziąć mały łyk sody, zanim zejdziecie? Jestem spragniony po całym tym chodzeniu...",
"17926": "Dziwne. Nie powinieneś zdołać czuć pragnienia jako „prawdziwego” wrażenia w Symbolicznym, Herr Gregor.",
"17927": "Nie, ja—no dawaj, po prostu tak się czuję, okej?",
"17928": "Tak czy siak, spróbujmy darmowego napoju, zanim pójdziemy.",
"17929": "Faust również jest ciekawa smaku sody.",
"17930": "<Nie mogę jej i tak pić, więc wy troje możecie ją wypić .>",
"17931": "... Odmicrozłożę, Kierowniku.",
"17932": "Eh...? Ale czemu? Myślałem, że jemy... jak to było, „uczucie” jej tutaj...",
"17933": "Co znaczy, moglibyście posmakować posiłek, który pamiętacie najlepiej, jeśli zechcecie. Czy to nie warte spróbowania?",
"17934": "Właśnie dlatego nie mogę go skonsumować.",
"17935": "Wybornie.",
"17936": "Jego smak mógłby przybliżać wartość jedzenia zachowanego w mojej pamięci z niemal doskonałą dokładnością,",
"17937": "lecz nie byłby tym samym.",
"17938": "Nie wiem, nie pewny, czy smak musi zatrzymać prawdziwą „wartość”.",
"17939": "„Wartość” czegoś zmienia się zależnie od tego, jak się z nią czujesz w danej chwili, prawda?",
"17940": "Dla niektórych folksów... to dość. Więcej niż dość, rzecznym.",
"17941": "Rozumiem twój punkt w pełni. Jakkolwiek...",
"17942": "Nie wierzę, że jestem obecnie zdolny do tego.",
"17943": "Hej, nie pijcie, jeśli nie chcecie—nie próbuję naciskać sprawy tutaj. Po prostu dzielę się moimi myślami, to wszystko.",
"17944": "... Nie zdoła temu zaradzić.",
"17945": "Przez okno widzieliśmy usta Boucher rozszczelniające się w szczerzący się uśmiech, gdy zaczął rąbać składniki, które Sous Chef mu przyniosła.",
"17946": "Co mnie zaskoczyło, jednakże, było to, że Meursault nie odbił się ze swoim zwykłym upartym usposobieniem w tej wymianie. Przynajmniej nie tak bardzo, jak normalnie by.",
"17947": "Może zdanie Gregora dotarło do niego po wszystkim?",
"17948": "Może Gregor ma rację. To nie sam smak się liczy.",
"17949": "To, co zowiemy „nostalgią”, jest prawdopodobnie czymś zrekonstruowanym wokół wspomnień, które znaleźliśmy przyjemnymi.",
"17950": "Wspomnienia blakną z czasem. Jeśli nie—jeśli bolesne wspomnienia trwają z jasnością w każdym czasie... Może „nostalgia” nigdy nie będzie.",
"17951": "Weźcie, goście. Złoty Kokon, o który prosiliście.",
"17952": "<... Czy on... <i>płacze?</i>>",
"17953": "Ugh... Nie najbardziej przyjemny dźwięk na świecie, co?",
"17954": "Czemu miałby nie? Danie dopiero co się narodziło. Wejść w świat to być pochłoniętym przez trwogę, a trwoga to taka samotna rzecz—co, naturalnie, towarzyszy jej płacz.",
"17955": "... Tak czy siak, muszę zacząć przygotowania do serwisu. Wolałbym, żebyście odeszli, jeśli nie macie dalszych interesów tutaj.",
"17956": "<Tak czy siak, myślę, że możemy spojrzeć na ich wyglądy, by przewidzieć jaki sort trajektorii ich rzuty będą miały.>",
"17957": "<Spróbujmy zaangażować ich wzorce do pamięci i przezwyciężyć to zagrożenie.>",
"17958": "<Tak jak te rzeczy na pierwszym piętrze, co...>",
"17959": "Zderzenie z tym wrogiem natychmiast wciągnęło nas w Cieniowe.",
"17960": "<Czy to lepiej niż Mannequiny czy pierwsze piętro... czy gorzej? Nie wiem.>",
"17961": "Huh. Po całej tamtej piosence i tańcu o robaczo-robaczym tym, robaczo-robaczym tam...",
"17962": "... Jako byt Symbolicznego, byłoby dla niej trudnym, siłą zewnętrzną, interfejsować się z Grzesznikami; jedynym wyjątkiem będąc Meursault.",
"17963": "Oczywiście, to ograniczenie działa w obie strony.",
"17964": "<Więc... my <i>zdołamy</i> odciąć ramię Gregora, technicznie?>",
"17965": "Słusznie. I dopóki ja jestem podmiotem, zdołam być medium, przez które zostanie przekazane w dłonie Sous Chef.",
"17966": "<... Hm. Nie, mam złe przeczucie o odcięciu ramienia Gregora tutaj.>",
"17967": "<Wracajmy do Sali Jedzenia.>",
"17968": "No, czemu nie powieszcie mi, co to jest?",
"17969": "Kawa... Kawa od marki, którą lubisz, Matko.",
"17970": "Nie. Mówisz mi jedynie, co konwencja arbitralnie nałożyła na to... Pamięć.",
"17971": "Nie wpadnij w pułapkę znajomości, Meursault. Zdefiniuj to od nowa przez swoje doświadczenia.",
"17972": "On faluje, kiedykolwiek go dotykam. On trzyma światło, lecz pozostaje czarny...",
"17973": "On jest gorzki... gorący... i czyni wszystko przede mną mokrym...",
"17975": "Weźcie kubek sody, słyszycie?",
"17976": "Zabiliśmy Kierownika Piętra B2F i wzięli Kolorową Motkę z ich rąk.",
"17977": "... Nie Sinclair? Musimy być na B2, wtedy. Co tu robimy, Executive Manager...?",
"17978": "<Potrzebujemy więcej składników.>",
"17979": "Queueing Needlekin",
"17980": "Ugh... ta kolej się nie skraca. Nie poruszyła się ani cala.",
"17981": "Needlekin potrzebują nici.",
"17982": "Trzeba być cichutko-cicho. Oni rzekli, „Zamknijcie się i po prostu czekajcie, głupie Needlekin!”",
"17983": "Wącham cygarny dym... Żadnego dymku-dymu tutaj, okej?!",
"17984": "Nie zdołamy iść dalej... te czarne ubrania stoją tam i nie przepuszczą nikogo.",
"17985": "Ten obszar jest pod tymczasową kontrolą. Zachowajcie ciszę i czekajcie cierpliwie.",
"17986": "Wszyscy na tym piętrze są obserwowani. Nie próbujcie niczego głupiego.",
"17987": "Powinniśmy najpierw zająć się Noirami blokującymi naszą drogę, Kierowniku.",
"17988": "Nie zdołamy jeszcze przejść, Kierowniku.",
"17989": "Rekomenduję, byśmy zajęli się najpierw inną sprawą, Kierowniku. Zdaje się, że coś o większym priorytecie pozostało.",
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
print(f"parts_119.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
