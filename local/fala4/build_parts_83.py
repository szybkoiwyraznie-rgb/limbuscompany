# -*- coding: utf-8 -*-
# fala4 parts_83: RPGSystem 111 seq (12835-12950) — floor-1-b: klienci Le Kaki,
# spotkanie Meursaulta, Liquidation/reset, grupy Le Rouge/Le Noir/Le Kaki EN 1:1,
# Mannequiny=Wypaczenia, Suicide Vending Machine EN 1:1, Golden Hide→Złota Skóra,
# Cradle→Kołyska.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_83.json"
LO, HI = 12835, 12950

RAW = {
"12835": "Mają jeszcze jakieś puste butelki? Wystarczy też zapasowa dłoń.",
"12836": "Ja... chyba nie mamy pustych butelek ani... zapasowych dłoni... Przepraszam... ha... ha...",
"12837": "Cholera. Nie mam dość gałek ocznych na nową kolekcję tego sezonu...",
"12838": "Klient nerwowo obgryza paznokcie.",
"12840": "Na szczęście umówiłam się na perm dermalny, zanim trend umarł! Gdy tylko wrysują lok w każdy fałd mojej skóry, nikt nie będzie w stanie oderwać ode mnie wzroku!",
"12841": "Obcy—przestańcie mnie oglądać. Jestem w połowie zabiegu przeobrażenia. Nawet gdybyście próbowali, nie poznalibyście, kim jestem.",
"12842": "*wzdych* Dlatego nienawidzę schodzić tutaj. Cóż, trudno—parter to jedyne miejsce, które świadczy tę usługę...",
"12843": "Przestań na mnie gapić się!",
"12844": "Tego trendu dobrze by było, żeby wkrótce umarł. Nie zostało mi ani fragmentu gołej skóry na kolejną kropkę.",
"12845": "Stos ciał tak postrzępionych, że nie do rozpoznania, spadłych z jednego z wyższych pięter.",
"12846": "Rozproszona grupa Le Kaki ożywiono przesiewa wnętrzności, wsadzając do kieszeni resztki Złotej Skóry i gałki oczne, na jakie wpadną.",
"12847": "…Hm?",
"12848": "Zaraz. Gdzie podziali wszyscy?",
"12849": "Może zostali w tyle? To znaczy, ścieżka tu jest w miarę pokręcona, więc...",
"12850": "... Możliwe. Pozwól, że sprawdzę.",
"12851": "<Nie trudź się, Ishmael.>",
"12852": "<Wszyscy znowu są w toalecie—sprawdziłem. Nie zawróciliby tylko po to, by się gapić w takiej sytuacji, więc przypuszczam, że jest tu jakaś reguła albo zjawisko osobliwe dla tego miejsca, które zaciągnęło ich wszystkich z powrotem do środka.>",
"12853": "Aha... Cóż, skoro tak, to na pewno dogonimy ich, gdy wrócimy do toalety.",
"12854": "<Tak. Naszym pierwszym priorytetem jest ponowne połączenie z Meursaultem.>",
"12855": "<Udało ci się ich znaleźć?>",
"12856": "Zniknęli... I nie mam na myśli, że zgubiliśmy jedną czy dwie osoby—wszyscy oprócz nas rozpłynęli się w powietrzu.",
"12857": "N-no proszę~ Koniec żartów, wszyscy, wyjdźcie... T-to już nie jest śmieszne!",
"12858": "<... Nie jestem pewien, o co chodzi po ich stronie, ale nie wydaje mi się, by było się czym panikować.>",
"12859": "Oh! Racja! Dante widzi, gdzie jest każdy. No dobrze, gdzie są inni?",
"12860": "<... Są w toalecie. Zdaje się, że próbują wszystkiego, żeby wyjść, ale... bez większego sukcesu.>",
"12861": "Nie zawróciliby tylko po to, by się gapić w takiej sytuacji. Może jest tu jakaś reguła albo zjawisko osobliwe dla tego miejsca, które zaciągnęło ich wszystkich z powrotem do toalety?",
"12862": "<Najpierw idziemy znaleźć Meursaulta. Sprawa toalety może... chyba jeszcze chwilę poczekać.>",
"12863": "<Jesteś, Meursault! Wiedziałem, że tu będziesz.>",
"12864": "<Racja... „reset”...>",
"12865": "<No dobrze, skoro mamy drugą szansę... Myślisz, że gdybyśmy tym razem dokonali innych wyborów, moglibyśmy zdobyć Złotą Gałąź i uciec z Grand Magasin?>",
"12866": "W obecnym momencie nie sposób tego wiedzieć.",
"12867": "Jednakże pewne rzeczy przetrwały Likwidację.",
"12868": "<Czego na przykład?>",
"12869": "Każdy przedmiot, który kupiliśmy w sklepach na każdym piętrze.",
"12870": "<Też gałki oczne? Dobrze. Przynajmniej to mamy.>",
"12871": "I... także to, Kierowniku.",
"12872": "Ze swoim zwykłym stoickim taktem Meursault wydobył kawałek oderwanego ciała. Owijał go złoty blask.",
"12873": "<Trochę wygląda jak...>",
"12875": "<... kawałek tej <i>rzeczy</i>, którą Rouge'owie utworzyli w Luksusowej Hali. To musiało stąd pochodzić.>",
"12876": "Prawdopodobnie to pozostałość tego, co wyłoniło się, gdy przebraliśmy przez to, co oni zwali „Kołyską”.",
"12877": "<... Um, słabo, ale chyba bije. Jak serce...>",
"12878": "Hej, hej! O czym tam wy dwoje plotkujecie?",
"12879": "<N-nie, nie plotkowaliśmy. Po prostu... przeżywaliśmy bardzo normalne spotkanie po latach, wiesz?>",
"12880": "<Prawda, Meursault? Oj, nawet nie wiesz, jak cieszę się, że znów cię widzę!>",
"12881": "... Zgadza się.",
"12882": "Lepiej by było na razie zataić to przed Grzesznikami, przynajmniej dopóki nie rozwieję tego martwiącego przeczucia. Na szczęście Meursault zdaje się wychwycić moją niechęć do dzielenia się tym.",
"12884": "Kim wy ludzie jesteście?",
"12885": "Co ty, Meur! Mógłbyś chociaż udawać zaskoczenie na nasz widok. Przyszliśmy cię ratować!",
"12886": "Odstąpcie. Ja znalazłam ten materiał pierwsza. Kto znalazł, ten ma. Teraz należy do naszego sklepu.",
"12887": "„Materiał”...? Um... Słuchaj, ten gość to nasz... uh, „współpracownik”. Możemy go dostać z powrotem, proszę?",
"12888": "„Współpracownik”... Hm. Już słyszałam to słowo. To nazwa jakiejś marki?",
"12890": "Sądząc po tym, co dotąd widzieliśmy w tym miejscu... Nie wiem, czy zdrowy rozsądek jest tu w ogóle wiarygodny.",
"12891": "Kiedy powiedziałaś, że należy do waszego sklepu... czy to znaczy, że zamierzacie go zatrudnić do pracy?",
"12892": "Nie. Personelu do tego sklepu mamy więcej niż dość. Brakuje nam materiału.",
"12893": "Materiał...? Oh, okej. Czyli pewnie chcecie, uh... pożyczyć sobie uniform Meursaulta, tak...?",
"12894": "Z wami, obcymi, nie da się porozumiewać. Skończyły mi się pomysły...",
"12895": "Pracownica rzuciła na nas wzrok pełen zniecierpliwienia.",
"12896": "Powiedziałam, że mamy niedobór materiału. <i>Materiału</i>. Co jest w tym tak trudnego do zrozumienia?",
"12897": "Słyszałeś ogłoszenie sprzed chwili? Trend znowu się zmienił. Kilka sezonów później znowu jakaś rzecz stanie się nowym trendem. Dlatego my—i ten sklep—zawsze potrzebować będziemy więcej materiału!",
"12898": "Rozumiem to, <i>rozumiem</i>, ale co to do diabła ma wspólnego z—",
"12899": "Przekazałem po cichu wiadomość w sposób, który słyszał tylko Meursault.",
"12900": "<Meursault, czy ty...>",
"12901": "<... pamiętasz wszystko?>",
"12902": "Tak. Pamiętam każde zdarzenie po moim wejściu do Grand Magasin Sisyphe, włącznie ze zdarzeniami na drugim piętrze.",
"12903": "<Choć chyba pozostali Grzesznicy nie.>",
"12904": "Słyszałem, że Grand Magasin okresowo przeprowadza <i>reset</i> swojego towaru, wewnętrznie zwany „Likwidacją”.",
"12905": "<Na razie... ruszmy tam, gdzie są Mannequiny.>",
"12906": "No dobrze, więc... pomóżmy im dojść do wyjścia.",
"12907": "Dobry wybór. Wystarczy pomóc trzem Mannequinom dojść do wyjścia.",
"12908": "Nie można czekać cały dzień. Pospieszcie się z decyzją.",
"12909": "No i? Przemysłowaliście to sobie?",
"12910": "Dostarczenie urzędniczce tego, czego potrzebuje, to chyba najlepsza opcja, jeśli potrzebujesz mojej służby, Kierowniku.",
"12911": "Skoro już jestecie przy robocie... pośpieszcie się, dobrze? Sezon może się skończyć w każdej chwili...",
"12912": "<Meursault, załatmijmy to.>",
"12913": "... Dante, czy przeoczyłam jakąś broszurkę albo coś?",
"12914": "<... Może?>",
"12915": "Przejmę inicjatywę.",
"12916": "Ludzie, mamy już Meursaulta. Czemu by po prostu nie zniknąć i nie wracać nigdy?",
"12917": "<Nie sądzę, byśmy rozwiązali ten problem zwykłą ucieczką, Rodya.>",
"12918": "Uh... czemu nie? Dobrze mi biega.",
"12919": "Ucieczka nie powstrzymałaby mego umieszczenia w magazynie.",
"12920": "Hm...? Ale jesteś teraz poza „magazynem”, nie?",
"12921": "Może to miejsce ma swoje Prawa—podobnie jak Wielkie Jezioro.",
"12922": "*wzdych* Zróbmy, jak mówi Meursault. Nie wiem dlaczego ani jak, ale zdaje się być doskonale obeznany z domem towarowym.",
"12923": "<Nie ma sensu odgrywać całej tej opery od nowa.>",
"12924": "Świadczyć będziemy usługi o wartości równoważnej tkaninie, którą miałem oferować. W zamian za świadczone usługi uwolnicie mnie.",
"12925": "Usługi, hm?",
"12926": "Zadanie odprowadzenia niemodnych Mannequinów do wyjścia powinno dostarczyć wartości wystarczającej.",
"12927": "Ponadto proszę o czasowe zwolnienie z waszej pieczy, by towarzyszyć tym osobom. Te rękawice, które posiadam, okażą się skuteczne w odprowadzaniu Mannequinów do wyjścia.",
"12928": "To jest... to jest uczciwe. Zresztą naprawdę trzeba nam to załatwić.",
"12929": "Dobrze, przyjmuję ten układ. Trzy powinny wystarczyć.",
"12930": "... Czort to jest Mannequin? I co w ogóle znaczy „pomóc im dojść do wyjścia”...?",
"12931": "<Mannequiny to tak zwane tu Wypaczenia, a „pomóc im dojść do wyjścia” znaczy „pokonać je”... Chyba.>",
"12932": "No to... nie odniosłeś żadnych obrażeń, prawda, Meur?",
"12933": "Od mojego wejścia do Sisyphe nie było żadnych gwałtownych utarczek. Nie odniosłem żadnych obrażeń.",
"12934": "Czemu w ogóle cię pochwycili?",
"12935": "Klientów domu towarowego można sklasyfikować w cztery główne grupy.",
"12936": "Pierwsza grupa zwie się Le Rouge i woli skórę jako materiał oraz krzykliwą czerwień. Potem jest Le Noir, której członkowie wolą używać w swej pracy wyrafinowanej czerni i tkanin. Trzecia grupa to mniej grupa, a bardziej wyznanie—Le Kaki. To ci, którzy nie należą do żadnej konkretnej przynależności i zamiast tego gonią zmieniające się trendy.",
"12937": "Ta pracownica brała mnie za Kaki, co wyjaśnia, czemu wzięła mnie pod swoją pieczę jako materiał do użytku. Wśród Le Kaki są tacy, którzy nie dzielą celu, jaki dzieli ogromna większość klientów—czyli kupowania i przyodziewania się w szaty i stroje. Ja należałem do tej kategorii.",
"12938": "Zaraz, a co z czwartą?",
"12939": "To ci, którzy nigdy się nie ujawniają, ani których nikt nie wzywa.",
"12940": "Wciąż nie ogarniam całości... Czyli tu trzeba mieć modowy cel? Typu... kupowanie ubrań, przymierzanie ich i tak dalej?",
"12941": "Ci ludzie tu... zdawali się nie interesować niczym prócz ubrań.",
"12942": "To mniej cel, a bardziej raison d'être.",
"12943": "<Dobra... Myślę, że na razie tego wystarczy.>",
"12944": "<Czemu nie wyjaśnisz więcej o samym Grand Magasin Sisyphe? Rodya i Ishmael doceniłyby szybkie streszczenie, myślę.>",
"12945": "Po prawdziwej burzy eleganckiego słownego mułu, która przetoczyła się nad tymi dwiema, postanowiłem powtórzyć i podkreślić część bardziej istotnych informacji z wykładu Meursaulta.",
"12946": "<Czas na streszczenie. Grand Magasin Sisyphe nie jest miejscem fizycznym. To rzeczywistość wirtualna, a my jesteśmy tu tylko umysłami. Ciało Meursaulta umieszczono w kadzi przy Wieży Sisyphe, a nasze fizyczne ciała śpią w środku Suicide Vending Machine, z której skorzystaliśmy.>",
"12947": "Brzmi, jakby nasz plan był dość prosty: uratować Meura—zrobiliśmy—znaleźć go w całości—jest—gwizdnąć Złotą Gałąź z dachu i stąd się wywiać. Dobrze mówię?",
"12948": "... Tak jest.",
"12949": "Brzmisz, jakbyś... był tu kiedyś, Meur. Byłeś?",
"12950": "Nie, wcześniej tu nie byłem. Jednak usłyszałem pewne historie od znajomego, gdy pracowałem dla N Corp, co wyjaśnia moją dogłębną wiedzę o Grand Magasin Sisyphe.",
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
print(f"parts_83.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
