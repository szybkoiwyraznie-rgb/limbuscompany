# -*- coding: utf-8 -*-
# fala4 parts_118: RPGSystem 138 seq (17711–17850) — Sous Chef ucieka i wraca (trzy
# lizania ramienia Gregora), wymiana Rozmyślań Zdobyczy za Złoty Kokon, Jeanne #ebcaa2
# („Gratulacje, ma puce”), przejście po schodach na B2, Sala Jedzenia/Hala Jedzenia,
# Camemblack Scabbardfish EN 1:1, Zupa Chef (Soup Chef).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_118.json"
LO, HI = 17711, 17850

RAW = {
"17711": "Faust skinęła głową i kroknęła naprzód.",
"17712": "... Szukamy Złotego Kokonu.",
"17713": "Lecz... ja <i>neeeditam</i> robaczego ramienia, słyszycie...? Potrzebuję tamtego robaczo-robaczego smaku...",
"17714": "Dobrze, dość robactwa z ciebie. Naprawdę zaczynasz—",
"17715": "Heeeeugh! W-w lepiej nie bijcie mnie znowu, słyszycie?! Ja się spieprzam, słyszycie?!",
"17716": "Jak rzekłem, to nie my zaczęliśmy—hej?! Ona ucieka!",
"17717": "<... I zniknęła. Co teraz?>",
"17718": "Wciąż mamy więcej pytań do zadania. Pogoń byłaby optymalnym kursem działania.",
"17719": "Już się robi, słyszycie?",
"17720": "Jest tylko jedna wciąż oddychająca, słyszycie?",
"17721": "... Tylko jedna? Jak to się stało?",
"17722": "Bo używaliśmy larw do smakowania sody pora po porze, słyszycie?",
"17723": "Dostanie żywych larw stało się realnym trudnikiem w te dni, słyszycie?",
"17724": "Więc nie ma już więcej larw, by wmywały się na brzeg. Przyjmuję, tutaj ostatnie pozostałości poprzedniej ery w końcu znikają bez śladu...",
"17725": "... Może nadszedł czas zacząć używać czegoś innego jako składnika bazowego. Jakie zamienniki mamy?",
"17726": "Camemblack Scabbardfish... Złota Żywica... Rozmyślania Zdobyczy... i robaczo-robacze ramię, słyszycie?",
"17727": "... Moje ramię odpada, słyszycie? Przestać naciskać.",
"17728": "Tak czy siak, ta „larwa”, którą wspomnieliście—czy to Złoty Kokon?",
"17729": "Słusznie. To jedynie najbardziej smakowita część przymocowana do larwy.",
"17730": "<Więc naprawdę była jedzeniem...>",
"17731": "Rozmyślania Zdobyczy. Tak, tamten kawał mięsa będzie się nadawał. Nie używaliśmy go wiele z racji bycia trudnym do zdobycia, więc powinniście zdołać dostać świeży kawał w swoje ręce.",
"17732": "Gdzie możemy go pozyskać?",
"17733": "Więc przyniesiecie go tutaj? Bardzo dobrze. Dostarczycie nam składnik, a my oderwiemy Złoty Kokon od pozostałej larwy dla was.",
"17734": "Ona zwisa-dzwisa z sufitu, słyszycie? Dojrzewana na sucho w warstwach Złotej Skóry, słyszycie?!",
"17735": "Food testerzy w Sekcji Świeżego Mięsa mają pewnie jedno piekło z dojrzewania go, więc zdobycie go będzie pewnie trochę bardziej złożone niż zejście tam i zerwanie go z haka. No, zostawię wam zajmowanie się denerwującą częścią roboty.",
"17736": "Przyprowadziłam ich, bo potrzebują towaru specjalnego ze składu, słyszycie?",
"17737": "Mówiąc dokładniej, wymagamy Złotego Kokonu. Nie możemy oddać ramienia Gregora, lecz moglibyśmy zaoferować gałki oczne—",
"17738": "Nie potrzebuję gałek ocznych—mam już więcej niż wiem co z nimi począć.",
"17739": "Poza tym nie wiem, czy w ogóle mamy jakieś pozostałe w magazynie... Pora prawie się kończy, widzicie.",
"17740": "Sous Chef, idź sprawdź ile wyrzuconych na brzeg larw mamy w składzie.",
"17741": "Sous Chef. Mam pytanie.",
"17742": "Jak mamy wam dostarczyć to Rozmyślania-rzecz, skoro nawet nie powiedziecie nam, jak wygląda? No dalej, próbujemy poczynić „przyczynienie”—jesteście Sous Chef, nie? Zachowujcie się jak jedna.",
"17743": "Robaczo-robacze ramię byłoby perfekcyjnym... lecz Mięsna Soda ma więcej znaczenia dla dobra wszystkich, słyszycie? Odpowiem, bo jestem dobrą, odpowiedzialną Sous Chef, słyszycie?",
"17744": "Rozmyślania Zdobyczy zwisają najdalej po lewej, słyszycie? Zwisają-dzwisają, słyszycie? Coś mignie między żebrami, słyszycie?",
"17745": "<... Wtedy powinniśmy szukać kawałka mięsa z Złotą Skórą przymocowaną.>",
"17746": "Oh? Mogliście powiedzieć nam od początku, wiecie. Zaoszczędziłoby nam obojgu sporo kłopotu.",
"17747": "Zastanawiam się, czy nie nienawidzisz tamtego ramienia, słyszycie?",
"17748": "... Nienawidzę go. Tak, jakbyście nie uwierzyli. Nie mija dzień, bym nie chciał oderwać go czysto od mojego ciała.",
"17749": "To możecie po prostu przyczynić, słyszycie? Zastanawiam się czemu nie, słyszycie?",
"17750": "Czasami, Sous Chef... są rzeczy, które przyklejają się do ciebie, choćbyście ich nienawidzili ile wlezie, słyszycie?",
"17751": "Ja wciąż go chcę... Lecz jeśli tak jest, kochajcie go, słyszycie? Teraz muszę iść, słyszycie? Nie jesteście jedynymi zajęty, słyszycie?",
"17752": "C-co to jest, słyszycie?",
"17753": "<Oh, wow.>",
"17754": "Przeszedłeś między perswazją a zastraszaniem ze znaczącą płynnością, Gregorze. Faust musi przyznać, że Faust nauczyła się czegoś dziś.",
"17755": "Była wyjątkowo skuteczną metodą.",
"17756": "Eh... Od kiedy zaczęliście dawać mi komplementy takie jak tamte, fellas? ... Ahem. Tak czy siak... Ruszajmy.",
"17757": "Chcę wiedzieć jaką formę przyjmują Rozmyślania Zdobyczy i wedle jakich kryteriów mogą być zidentyfikowane.",
"17758": "Nie wiem, słyszycie?",
"17759": "Zamierzamy przyczynić do Mięsnej Sody. Wasze prowadzenie byłoby docenione.",
"17760": "Hej... Zupa Chef.",
"17761": "Nie wiem, słyszycie?! Nie wiem!",
"17762": "O Boże... *puff* No dobrze, „Sous Chef”.",
"17763": "Wysuszony klocek mięsa, bliższy suszonej wołowiny niż czegokolwiek innego. Opis upiera się, że jest wyjątkowo świeży...",
"17764": "Otrzymano „Rozmyślania Zdobyczy”.",
"17765": "<Uff. To nie trwało zbyt długo.>",
"17766": "Boltający-za-wiele runt jest dość irytujący, lecz wszyscy tamci inni dranie śliniący się nad mięsem są gorsi. Tch.",
"17767": "Mięso zawiera minute ilości Złotej Skóry. Rzeczywiste jest, że chcą go dla siebie.",
"17768": "Powinniśmy teraz wrócić do Boucher.",
"17769": "<Chodźmy.>",
"17770": "W jednym kawałku z powrotem, widzę. Myślałem, że znajdę przynajmniej cztery ramiona zwisające z haków do mięsa obok flambé-głowy.",
"17771": "Gdzie są Rozmyślania Zdobyczy?",
"17772": "*sniff* *sniff* Zapach, słyszycie? Zdołam powąchać, słyszycie? Dostaliście właściwą, słyszycie?",
"17773": "Złoście do składu, póki się nie zepsuje.",
"17774": "A my zobaczymy, że dostaną uczciwą nagrodę za to. Przyprowadźcie larwę tutaj—tę, która wciąż się wierci.",
"17775": "Zaraz wracam, słyszycie?!",
"17776": "Każdy mój krok czuje się niemożliwie lekki.",
"17777": "Nie jestem dość pewien, czy wstępuję, czy zstępuję, lecz czuję miękkie wrażenie poduszki opowijające czubki moich stóp.",
"17778": "Słaba bryza mija, a światło stopniowo przybliża się.",
"17779": "Na moment, czuje się, jakbyśmy wspinali. Wtedy zbocze powoli wyrównuje, a nasze kroki prowadzą nas do zstępu.",
"17780": "Wchodzę na pierwsze schody za Meursaultem.",
"17781": "On nie jest nawet taki stromy, lecz nie mogę strząsnąć wrażenia, że moje ciało przechyla się w dół.",
"17782": "Pospiesznie chwytam oba boki i zstępuję jeden staranny krok na raz.",
"17783": "<color=#ebcaa2>Gratulacje, ma puce.</color>",
"17784": "<color=#ebcaa2>Przybiłeś kolejny.</color>",
"17785": "Głos Jeanne wygasa, niosąc ślad goryczy. A wtedy...",
"17786": "... Drabina.",
"17787": "Albo wzgórze—albo but.",
"17788": "Jak powinno być zdefiniowane, Kierowniku?",
"17790": "<color=#ebcaa2>... Więc pozwolisz im wydać ostateczny wyrok, po wszystkim.</color>",
"17791": "<color=#ebcaa2>Wiesz, czasami myślę, że jesteś jeszcze większym tchórzem niż ja.</color>",
"17792": "Meursault nie dał Jeanne odpowiedzi. Jedyne spojrzał na mnie i czekał na odpowiedź.",
"17793": "Idziemy na B2.",
"17794": "Czym powinno być zdefiniowane?",
"17795": "Nie jestem pewien, czy nazwałbym to miejsce „Salą Jedzenia”...",
"17796": "Ona ruszyła pędem tamtą drogą. No dalej, pospieszmy za nią.",
"17797": "Whew... Naprawdę długo biegałaś. Spójrz, nie utrudniajmy rzeczy nam obojgu.",
"17798": "Twarz Gregora skręciła się, jakby skóra miała spaść z jego twarzy.",
"17799": "<To znaczy, jeśli wszystko czego chce to liznięcie czy dwa, wtedy...>",
"17800": "Łatwo ci mówić, Szefie kolego. To nie twoje ramię jest lizane, co?",
"17801": "Spróbuj wcielić się w moje buty. Załóż, że tamten mały fella zapytał cię, czy ona może przebiegać dłońmi przez twoje ogniste włosy 3 razy. Nie czułoby się to obrzydkie?",
"17802": "<Pamiętasz, co Bamboo-hatted Kim zrobił mi tamtego dnia? Wierz mi, wiem, jakie to jest, ale to nic, czego nie zdołasz znieść.>",
"17803": "Warunki są korzystne dla nas.",
"17804": "... Proszę, powiedz tak, słyszycie?",
"17805": "<Lizanie jest o wiele mniej niebezpieczne w porównaniu do, no, amputacji...>",
"17806": "To tylko ja przeciw światu, co...? Dobrze, róbcie co chcecie.",
"17807": "N-nie podchodźcie bliżej, słyszycie?!",
"17808": "Sous Chef wskazała na rzeźnię powyżej, wtedy uchwyciła ramienia Gregora.",
"17809": "Boucher jest w tej dużej rzeźni tam wyżej, słyszycie?",
"17810": "Ughhh... *jęk* przeklęstwo...!",
"17811": "<Rzeźnia... Co dokładnie Boucher robi, zresztą?>",
"17812": "Kierownik pragnie wiedzieć, jakiego sortu jednostką jest Boucher.",
"17813": "Boucher jest Kierownikiem Piętra, słyszycie? On prowadzi wszelki sort pracy po B1, słyszycie?",
"17814": "Wtedy co <i>ty</i> robisz? Hej, <i>HEJ!</i> przestań lizać! Rzekłaś trzy lizania tylko!",
"17815": "To było nigdzie nie dość, słyszycie...?",
"17816": "A ja jestem Sous Chef, słyszycie? Oczywiście, że to ja odpowiadam za smakowanie Sali Jedzenia sody, słyszycie?",
"17817": "T-to... był łaskoczaczem kubków smakowych, słyszycie? Chcę więcej... ale dobrze, chodźmy, słyszycie?",
"17818": "Powiedzcie nam, gdzie ulokowany jest Boucher, a przerwiemy naszą pogoń.",
"17819": "B-Boucher i tak nie odda towaru specjalnego, słyszycie? On jest rzadki i gourmet, słyszycie? On idzie do sody, słyszycie?!",
"17820": "Powinniście byli odciąć robaczo-robacze ramię dla nas, słyszycie? Wstawiłabym dobre słowo i pomogłabym wam je handlować, słyszycie?",
"17821": "No dalej~ Nigdy się nie dowiemy, dopóki nie pogadamy, prawda? Po prostu przedstaw nas Boucher i pozwól nam ogarnąć resztę.",
"17822": "O-okej, ale tylko jeśli wyrobicie mi przysługę, słyszycie?",
"17824": "Pozwól mi lizać to robaczo-robacze ramię, słyszycie? Tylko trzy razy, słyszycie?",
"17826": "Jestem zajęty. Ogarnijcie to sami.",
"17827": "Wchodzę na pierwsze schody za Meursaultem.",
"17828": "On go dotknął, wspiął się góra-dół i zapukał w niego, by posłuchać dźwięku, jaki zrobił.",
"17829": "Rozmyślania Zdobyczy zwisają najdalej po lewej, słyszycie? Zwisają-dzwisają, słyszycie?",
"17830": "To pożegnanie teraz, słyszycie?",
"17831": "Obszar Sali Jedzenia jest oznaczony symbolem spiralnym na podłodze, Kierowniku.",
"17832": "Słony smród dryfuje nieopodal. Droga przed nami jest zapakowana szczelnie tkaniną.",
"17833": "No, przez tutaj nie przejdziemy, to pewne. Rzecz nie weźmie nawet rysy.",
"17834": "Ona prawdopodobnie prowadzi do innego obszaru B1. Dostęp może stać się możliwy, gdy szczególny warunek zostanie spełniony... lecz informacja o prerekwizycie nie jest jeszcze dostępna.",
"17835": "Huh! Jak ogromny właściwie jest ten dom towarowy...?",
"17836": "<color=#ebcaa2>Tak rozległa jak wyobraźnia Olbrzyma. To jest ten sort miejsca.</color>",
"17837": "<Wyobraźnia Olbrzyma...>",
"17838": "Kilku klientów ma swoje głowy zanurzone w fontannie.",
"17839": "Wśród kawałków mięsa siedzi danie zrobione z gałek ocznych. Możemy zdołać zabrać je ze sobą.",
"17840": "<Nie oczekiwałem zobaczyć drzwi w miejscu takim jak to.>",
"17841": "Biorąc pod uwagę, dokąd stoi, otwarcie go ma wysokie prawdopodobieństwo połączenia nas z Halą Jedzenia...",
"17842": "... Choć dostępne poszlaki są niewystarczające, by być absolutnie pewnym.",
"17843": "<Uh...>",
"17844": "Uh... Nie będziemy tam wchodzić, co, Szefie kolego?",
"17845": "<... Weźmy korytarz. Może być bezpieczniej tak.>",
"17846": "Nic poza nieprzeniknialną ciemnością leży za drzwiami.",
"17847": "... Powinniśmy zignorować ryzyko i ruszyć w ciemność?",
"17848": "Farbowane tkaniny są ułożone wysoko.",
"17849": "... Zdaje się, będę tu czekać przez jakiś czas.",
"17850": "Psst... To w ogóle nie pomaga.",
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
print(f"parts_118.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
