# -*- coding: utf-8 -*-
# fala4 parts_126: RPGSystem 135 seq (18831–18970) — B3: Garbarz (Tanner, F) i
# Opiekun (Nurturer, M), przymiarka Pwie („Zmierzcie też Wriggleya”), szycie
# = lizanie (*slurp* *smack*), klapki (rybi pysk), wyżęcie Złotego Kokonu (8 skrętów),
# Pwie odmawia („Nie chcę tego!”) → rozdarcie wewnętrzne → pożera Wriggleya w szale
# głodu (Don Quixote apetyt), Rouges oślepieni światłem, Ishmael/Yi Sang komentarze.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_126.json"
LO, HI = 18831, 18970

RAW = {
"18831": "Tak, to jest kluczowa część. Szata szyta na miarę musi być zrobiona ze Skór dotkniętych przez klientów lub oznaczonych ich przejściem.",
"18832": "Niektóre z wymienionych... zdają się nieprawdopodobne, by oddać swoją Złotą Skórę bez walki.",
"18833": "Tamten problem jest do przezwyciężenia przez obcych. Złota Skóra to cenny zasób uzyskiwany przez podbój w tym domu towarowym. PRZEWIDYWANA UCIĄŻLIWA PODRÓŻ.",
"18834": "Przynieście każdą Złotą Skórę, którą nazwałem, a moje dzieci zrobią szatę. PODZIAŁ OBCIĄŻENIA PRACY.",
"18835": "Tak czy siak, dzięki... To dużo pomocy bez proszenia o cokolwiek. Wszyscy wyżej byli obsesjonowani gałkami ocznymi, wiecie...",
"18836": "Przetwarzanie ukończone.",
"18838": "To jest garbarnia. Ona przetwarza różne zabiegi na skórze, by powstrzymać ją od gnicia.",
"18840": "... Kiedy, po położeniu mojej dłoni na skórzanej poręczy eskalatora... prędkość poręczy dokładnie dorównuje mojej własnej...",
"18841": "Klienci wyższych tierów wrócili z każdą wymaganą Złotą Skórą. ZDUMIWENIE I KOMPLEMENTY.",
"18842": "Garbarz wykonuje przymiarki. Znajdziecie ją w pokoju tam. ŻYCZLIWIE WSKAZANO.",
"18843": "Nie poniosłem żadnej części w zbieraniu... Szlachetnie przekażę tamtą pochwałę u stóp tych, którzy nieśli ciężar.",
"18844": "Teraz możecie zrobić strój ze Złotej Skóry, prawda?",
"18845": "Krawieckie dzieła ze Złotej Skóry nie zdołają być produkowane na trzask palca. ZDROWY ROZSĄDEK KLIENTA W NIEDOBORZE.",
"18846": "Chodzi wam o to, że zbieranie materiałów nie było jedynym zleceniem?",
"18847": "Czy klienci nigdy nie zamawiali szytego na miarę ubrania? NIEROZUMIENIE ROŚNIE.",
"18848": "... Nie, nie zamawialiśmy. Macie pojęcie, ile kosztuje garnitur szyty na miarę w Gnieździe?",
"18849": "... Klienci zdają się mniej zamożni niż początkowo wyglądali. STATUS OBNIŻONY.",
"18850": "... On zdaje się robić się bardziej szczery z każdym wymienionym słowem...",
"18851": "Wszystkie skóry przechodzą przez etapy przetwarzania. Obserwacja procesu. Pierwszym krokiem jest zdobycie ich rozmiaru. PRAKTYCZNE POMIARY PRIORYTETYZOWANE.",
"18852": "No i proszę. Zrobione.",
"18853": "Całkiem tłum zgromadził się na dzisiejszą przymiarkę.",
"18854": "Choć czyniliśmy nic poza podążaniem z tyłu... ścisk ciał zdawał się kradnąć z nas oddech.",
"18855": "Nie musimy tego robić dla każdego pojedynczego etapu procesu, prawda?",
"18856": "Szablon jest kompletny. Jedno przejście pod igłą, z trochę szycia i cięcia, i szata będzie ukończona.",
"18857": "Udźcie do Izby Cięcia i odpalcie maszynę. I strzec się klientów, którzy są po skórę. Mogą się stać... trochę gwałtowni.",
"18858": "Gdy wszystkie kawałki są pocięte, zabierzcie je na zewnątrz i kazujcie Opiekunowi je zaszyć.",
"18859": "Budujemy szatę wokół samego ciała, korygując każdą wadę i pozwalając każdej sile zająć scenę. Gotowe do noszenia to jedynie kompromis cięty na tuziny.",
"18860": "Teraz, jaki typ klap odpowiada waszej preferencji? Wcięte? Szczytowe? Półszczytowe? A może rybi pysk?",
"18861": "Co to są te—",
"18862": "<Nie, nie! Czas wstrzymania! To zajmie cały dzień w tym tempie. Pomińmy wykład i przejdźmy do wyrobu.>",
"18863": "Użyj swojego osądu. Zostawimy to tobie.",
"18864": "...! Mój osąd...! To znaczy... szyty na miarę...!",
"18865": "Bardzo dobrze. Położę każdy talent, który posiadam, pod igłę i nie zostawię żadnego detalu pożądającym.",
"18866": "Teraz, pomiary. Tą drogą, proszę.",
"18867": "Serią oślepiających ewolucji, Garbarz wysłał miarę kręcącą się wokół Pwie i zaczęła brać pomiary.",
"18868": "Zmierzcie też Wriggleya.",
"18869": "... Rozumiem teraz. Zdaje się, drogi kliencie, że wszystko, co wam pozostało...",
"18870": "... to wyrosnąć w szatę... i dalej.",
"18871": "Będziecie mieć ręce pełne od teraz.",
"18872": "Kiedykolwiek skóra tak cenna wchodzi w przetwarzanie... bezczelne strzępy gromadzą się, mając nadzieję zrobić szybki majątek z niej.",
"18873": "Wykrawki ze skór, które nigdy nie były prawidłowo wyprawiane...",
"18874": "Powstrzymajcie je od kładzenia choćby palca na robocie, proszę.",
"18875": "<Meursault! Mamy towarzystwo zamykające się z każdego kierunku!>",
"18876": "Przyjęto, Kierowniku.",
"18878": "Przyjemność mieć was, obcy.",
"18879": "Przybyliście zamówić szatę szytą na miarę ze Złotej Skóry, prawda?",
"18880": "Czy mogę zapytać, kto będzie ją nosił?",
"18881": "To dziecko.",
"18882": "<To musi być maszyna do cięcia.>",
"18883": "Aktywuję urządzenie teraz, Kierowniku.",
"18884": "...! Coś nadchodzi.",
"18886": "Złoto... Złoto... Złota Skóra... Chcą... Skórę...",
"18887": "Zdają się pożądać Złotej Skóry, którą przetwarzamy...",
"18888": "<Trzymajmy je z dala, póki maszyna nie skończy przetwarzania.>",
"18889": "Złoty Kokon.",
"18890": "Złoty Kokon musi być wyżęty dla swojego ekstraktu, który będzie użyty do pomalowania szaty. Osiem dobrych skrętów powinno wycisnąć prawie wszystko wewnątrz.",
"18891": "Wtedy co stanie się z Wrig—nie, z kokonem?",
"18892": "Jego praca jako kokon będzie ukończona, i jedynie łuska pozostanie. Niemniej, pusta muszla powinna czuć się przyjemnie w dotyku, he he... Miękka i wiotka...",
"18893": "Musi być inna droga. Zamienny materiał, może, albo inny proces...",
"18894": "Cokolwiek, dopóki Kokon zdoła być włączony w ubiór... Stanie się jednym z nim też powinno działać. Znaczy, nosiciel może po prostu... połknąć go.",
"18895": "... Czy Wriggley umrze?",
"18896": "Przez moje nowe ubrania?",
"18898": "Wtedy... Nie chcę tego już.",
"18899": "O nie... Mamy tylko ostatni krok do przejścia, jednakże. Nikt nie poczuje się dobrze, jeśli teraz przestaniecie.",
"18900": "... Nie chcę tego!",
"18901": "No... prawie skończone. Jeden finalny materiał i będzie ukończone.",
"18902": "Czy macie jakiekolwiek pojęcie, ile okrążeń zrobiliśmy wokół tego domu towarowego dla materiałów? Nie byłem obecny na każdym biegu, pewnie, ale mimo wszystko...",
"18903": "Aw... Mój nastrój pogorszył się teraz... Ale wy już macie... materiał, którego potrzebujecie...",
"18904": "Oh, mamy? No, to czemu nie zacząłeś od tego—",
"18905": "Nikt nie zdoła zmusić ciebie, jeśli naprawdę nie chcesz ubrań... Ale potrzebujesz szaty, by wejść na piąte piętro, nieprawdaż?",
"18906": "No dobrze, wtedy. Wracajmy na górę, Pwie.",
"18907": "... Nie, nie zdołam zostać na dole. Ja... Urodziłem się, bo... Powinienem... Ja...",
"18908": "Nie zdołam już tego odkładać.",
"18909": "Pwie...?",
"18910": "Jesteś okej z niechodzeniem na górę?",
"18911": "To... to też nie zdoła się wydarzyć...",
"18912": "Jeśli nie pójdę na górę... Zawiodę wszystkich. Nie zdołam sprawić, by mój głos był słyszany... Nie zdołam ruszyć naprzód...",
"18913": "Cel, dla którego urodziłem się... rzecz, którą mam być... czego wszyscy oczekują ode mnie... wszyscy, którzy zostali wygaszeni przeze mnie...",
"18914": "... Musicie być głęboko zmartwieni. To rozwidlenie drogi jest o wiele za okrutne, by jakiekolwiek dziecko je wybierało.",
"18915": "<... Wracajmy na B1. Przeszukiwanie Shore'a może być robotą igły-w-stogu-siana, ale zdołamy znaleźć inną żywą larwę, która wciąż ma swój kokon.>",
"18916": "Prawdopodobieństwo jest niskie.",
"18917": "Ale Pwie tak bardzo o nie dba. Nie wiem, proszenie dziecka, by je zabiło, to po prostu...",
"18918": "Może być rzadka, ale musi być jeszcze jedna gdzieś. Zdołamy szukać dalej.",
"18919": "Trzeba napełnić. Pusto. Zaczęło się pusto... Za mało. Nie ma nic. Trzeba napełnić.",
"18920": "Pwie, co mówisz? Nie ma w tym sensu. Czy źle się czujesz, albo...",
"18921": "Pwie cisnęło się naprzód i porwało kokon lewitujący nad ramieniem Meursaulta.",
"18922": "Ono kołysało Wriggleya w obu dłoniach i gapiło się na Opiekuna, jakby miał zaraz przyjść dla kokonu.",
"18923": "<i>*screeeeeee*</i>",
"18924": "... Ghhh!!",
"18925": "<... Za późno.>",
"18926": "Pwie zawinęło się w siebie, drżąc gwałtownie przy podłodze.",
"18927": "Głos, który z nich uciekł, brzmiał równie przerażony i zauroczony, jakby zostali opętani przez coś.",
"18928": "Tamta reakcja, tamto drżenie ślizgające się nagim pragnieniem... To dużo jak... tamten surowy, niefiltrowany apetyt, który czułem przez Don Quixote.",
"18929": "<Pwie, zaraz. Najpierw oddaj Wriggleya Meursaultowi...!>",
"18930": "Głodny.... Jestem taki głodny...",
"18932": "... Pwie, gdybyś tego zapragnął... Moglibyśmy przeszukać to miejsce dla innego kokonu identycznego w formie z Wriggleyem. Lecz...",
"18933": "Nie byłby to Wriggley... lecz jedynie inny kokon.",
"18934": "Pwie gapiło się nieprzytomnie na mokre kawałki Wriggleya zwisające między jego palcami, jakby właśnie wróciło do zmysłów.",
"18935": "Jakby oglądając się na to, co zrobiło, i znajdując żal czekający tam.",
"18936": "Klient zjadł kokon! Teraz możemy skończyć robienie szaty ze Złotej Skóry.",
"18937": "Ja... Myślałem, że to ja jestem tym, kto nie skrzywdzi Wriggleya.",
"18938": "Nigdy nie chciałem...",
"18939": "... ale wszystko zrobiło się czerwone. Byłem taki głodny... i taki samotny...",
"18940": "... Nigdy już nie zobaczę Wriggleya, prawda?",
"18941": "Ogarnięci głodem i chciwością, których nigdy przedtem nie czuli,",
"18942": "Pwie rozdarło kokon, który pielęgnowało, połykając go w szalonych kęsach, zanim ktokolwiek zdołał zainterweniować.",
"18943": "Wszystko, co mogliśmy... to stać tam i patrzeć.",
"18944": "Hej... Widzieliśmy to przedtem, prawda? To ten sam głód po...",
"18945": "... Mogły być znaki ostrzegawcze.",
"18946": "Rouges konsumują dom towarowy do punktu wyczerpania.",
"18947": "<A Pwie... wciąż mówiło, że jest głodne.>",
"18948": "<Czy walczyło z tym przez cały ten czas...?>",
"18949": "Pwie... Wszystko okej?",
"18950": "No... Wszystko gra. Szata ze Złotej Skóry jest zaszyta~ Hi hi. Gdy Kierownik Piętra da jej ostateczną kontrolę, w końcu będzie ukończona.",
"18951": "Wyszło dobrze... Kolejna rzecz na moją listę przyjemnych wspomnień.",
"18952": "Gra? Ja też chcę zagrać.",
"18953": "Wyliczam myśli, które robią, że umysł mruczy, tylko przez wyobrażenie ich...",
"18954": "To wilgotne, śliskie uczucie, kiedykolwiek dotykam Wriggleya.",
"18955": "Patrze w przód i wiedzieć, że jest ktoś, kogo mogę śledzić.",
"18956": "To, co czuję, gdy ten, czyje łańcuchy brzęczą, ogląda się, by sprawdzić, czy wciąż śledzę.",
"18957": "<... Naprawdę to robiłeś?>",
"18958": "Patrze na wszystkich, jak wzdychają i narzekają... i mimo to zbierają materiały, bo ubrania są dla mnie.",
"18959": "Mmm... tak. Wszystkie myśli, od których robi się miło, wasze.",
"18960": "Myślenie o nich robi, że czuję się dobrze. Zaszyję Złotą Skórę w wasze ubrania, póki to trwa.",
"18961": "*slurp* *smack*",
"18962": "... <i>To</i> przechodzi tu za szycie?",
"18963": "Pani Ishmael, każda osoba... ba, każdy pracownik tego domu towarowego musi mieć własną technikę szycia...",
"18964": "*lick* *smack* *slurp*",
"18965": "Więcej nadchodzi. Chcą moich ubrań.",
"18966": "Ale czy to nie... Rouges?",
"18967": "Rouges oślepieni światłem słonecznym.",
"18968": "Co tak ich zauroczyło, że napadliby nawet na byt, którego zamierzają wywyższać?",
"18969": "Ich ślepota powstrzymuje ich od rozeznania, co należy zrobić.",
"18970": "<Znowu wszystko twoje, Meursault.>",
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
print(f"parts_126.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
