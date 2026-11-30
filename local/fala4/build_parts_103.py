# -*- coding: utf-8 -*-
# fala4 parts_103: RPGSystem 136 seq (15611-15750) — Meble chwytają wszystko (Pwie „Zgadnijcie
# co... Yoink!”), kanapa wściekła (roszczeniowość), Red Mist badge (b EN 1:1), colección DQ,
# sprawiedliwy podział (Kotara), śmierć Happy Closet (odznaka Fiksera + czerwona chusteczka).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_103.json"
LO, HI = 15611, 15750

RAW = {
"15611": "Zgadnijcie co? Ja też jestem całkiem <i>kewl~</i> Meblem. Yoink! Nawet nie trzeba było myśleć.",
"15612": "<Nawet się nie zawahał, co...>",
"15613": "A skoro tak, to teraz wy, ziomki, bądźcie też całkiem <i>kewl~</i> i kupcie mnie?",
"15614": "Dam wam zniżkę 300 gałek ocznych, jeśli podejdziecie do tego <i>kewl~</i>, jak to, moi ziomki?",
"15615": "Pytam cię, w najbardziej <i>kewl~</i> sposób—jaka cena będzie twe z tą najbardziej hojną zniżką?",
"15616": "To czyni mnie totemicznie rozsądnymi 3 600 gałek ocznych. Far out, co? Ups, czy może zaniżam samą siebie?",
"15617": "Cisza zstąpiła wokół nas, gdy wszyscy walczyli z pogodzeniem się z tą absurdalną ceną wywoławczą.",
"15619": "Naprawdę? To wszystko, co zostało wewnątrz Closetu?",
"15620": "S-sprawdźcie, czy mnie to obchodzi! Założę się, że ktoś o wiele, wiele bogatszy od was wkrótce wykupi mnie bez wahania!",
"15621": "Ale ty wciąż jesteś dość zwyczajny.",
"15622": "Czemu po prostu nie oddasz tego właścicielowi? Nie jakby to coś zmieniło.",
"15623": "... Nie ma mowy! Nie wolno zabierać z powrotem podarunków!",
"15624": "Hmm... Trochę rozczarowujące, koledzy.",
"15625": "Czemu nie przyszliście najpierw do mnie, przed ktokolwiek innym?",
"15626": "Nie unikaliśmy ciebie, jeśli o to pytasz. Po prostu zdarzyło się, że odwiedziliśmy wszystkich tu w kolejności, w jakiej złapali nasze oko...",
"15627": "*pff* Czy sugerujesz, że nie jestem tak przyciągającym oko jak inni?",
"15628": "Hmph! Wiem, że jestem dość malutki w tej Hali, ale nie trzeba być tak niegrzecznym.",
"15629": "Zapomnij, zabieram to.",
"15630": "I nie liczcie na pożegnalne <i>ALBO</i> zniżkę podziękowania ode mnie!",
"15631": "Szkoda w takim razie. Nie będzie nas stać na ciebie bez zniżki.",
"15633": "Dziękuję... Dziękuję bardzo, najmocniej, za przyniesienie mi takiego drogocennego przedmiotu.",
"15634": "Cś. To głupia kurwa polityka, prawda?",
"15635": "... Czemu ta kanapa jest taka wściekła?",
"15636": "Nie jakby robiła nam łaskę. To my dajemy, prawda?",
"15637": "Bo ta kanapa sądzi, że ma roszczenie do naszej hojności.",
"15638": "Ci, którzy czują się uprawnieni... mają zwyczaj zapominać, że powinni być raczej wdzięczni.",
"15639": "Mam nadzieję, że to nie jest narzucanie się, ale... Oh, każda sztuka odzieży, którą mi przynieśliście, jest po prostu piękna... Wybiorę tę.",
"15640": "A tę...",
"15641": "Aaaaale i tę.",
"15642": "Jedna sztuka na klienta.",
"15643": "... Ah, naprawdę?",
"15644": "Oh... Przykro mi, musiałem się pędzić naprzód. Słońce jest ostatnio tak ciepłe, czuję, że unoszę się w powietrzu.",
"15645": "Ale czy nie uważacie, że to dość bezduszne, by ciskać mi <i>jeden</i> nędzny kawałek worka i oczekiwać, że przelecę nad tęczę?",
"15646": "To nasza polityka.",
"15648": "Mnie tę!\\nTę!",
"15649": "Niestety, nie mamy przy sobie tak wielkiej sumy—",
"15650": "Co za próżniak!\\nCo za próżniak!",
"15651": "Jak okrutne z twej strony...!",
"15652": "Nie bierz tego zbyt osobiście, Don Quixote. <i>Jesteśmy</i> odrobinę bez zapasów gałek ocznych w tym momencie.",
"15653": "... Czy jesteśmy próżniakami?",
"15654": "Fiiiiiie... Palone jest moje serce by być poddanym takiej kpinie... Młody Pwie, przyrzekam ci—choć możemy być ocznie pozbawieni praw, ty nie będziesz rósł w dzieciństwie zubożałym...!",
"15655": "<Naprawdę szarpie za struny serca, co...>",
"15657": "Wow!\\nWow!",
"15658": "Dziękies!\\nDziękies!",
"15659": "<Dobrze, że to jeszcze jest łatwe, przynajmniej.>",
"15660": "Kupisz mnie?\\nKup mnie!",
"15661": "9 900 gałek ocznych! Okazja!\\nOkazja!",
"15662": "Twoja oferta to najbardziej zgwastowana cena, jaką dotąd napotkaliśmy!",
"15663": "Jup, jup!\\nJup, jup!",
"15664": "Bo jestem super!\\nJestem super!",
"15665": "Hej, stary. Ten płaszcz wygląda dość ciężko. Czemu nie spróbujesz powiesić go na mnie?",
"15666": "(Brak odpowiedzi. Nie warto było, zdaje się.)",
"15667": "To was obchodzi, moi ziomki? Wreszcie moja tura do opalania, a ty zasłaniasz światło.",
"15668": "Jak wam podoba się ta jaskrawo czerwona poduszka, którą mam? Postawcie mnie w każdym pokoju, a wypełnię go właśnie takim rodzajem żywotności, jakiej potrzebuje każdy klasowy dom!",
"15669": "Moje ciało jest całkiem puchate. Poczujcie się wolni, by usiąść przed wyjściem. Hmm... Musiście być dość kuszeni, by usiąść na mnie właśnie teraz.",
"15670": "Czy wy w ogóle wiecie, co znaczy słowo <i>Vanitas</i>? Spadajcie, nieuczeni głupcy nie mają interesów kupowania mnie.",
"15671": "Pewnego dnia dostanę <i>kewl~</i> klienta, który jest na tak na <i>kewl~</i> układ.",
"15672": "Będę warty teraz co najmniej 5 000 Gałek Ocznych! Ale dla ciebie jestem dostępny za... ekskluzywną cenę <i>9 000</i> Gałek Ocznych. Hmph!",
"15673": "Oh, przepraszam...",
"15674": "Czy naprawdę macie kłopoty ze zrozumieniem, co znaczy „Spierdalaj, ty chuju”?",
"15675": "<Niektórzy z nich nie zdają się chcieć z nami rozmawiać... jeśli są w ogóle zdolni do mowy.>",
"15676": "<Racja... Wtedy światło musi wpływać na Meble w jakiś sposób. Zejdźmy do Hali Mebli i spróbujmy znowu.>",
"15677": "Tak bardzo jak chciałbym dać im ubrania, niewiele możemy zrobić, jeśli ich pierwszą reakcją, gdy próbujemy z nimi rozmawiać, jest atakowanie nas... Ciekawe, jakie inne opcje mamy?",
"15678": "Hmmmmmmmmm... Dość kłopotliwa zagadka istotnie... Aha! Przypadkiem, wystarczy jedynie inicjować z nimi rozmowę tyle razy, ile potrzeba, by oddali nam przysługę?!",
"15679": "<Ale Meursault będzie musiał przechodzić przez makabryczną śmierć za każdym razem, gdy rozmawiamy z niewłaściwym Meblem...>",
"15680": "Na moją wiarę...",
"15681": "Hmm... Ah, racja. Myślę, że Meble w jaśniejszych częściach hali były skorysze pożyczać nam swoje ucho, choć były odrobinę wyschnięte.",
"15682": "Ciekawe, czy światło pobrało ich w dobry nastrój~?",
"15683": "<W jaśniejszych częściach?>",
"15684": "Aha! Istotnie, ja też słyszałem pryśnięcie głosów, gdy szedłem pod słońcem, które były kompletnie nieobecne, gdy byliśmy w cieniach...",
"15685": "Każdy Mebel, z którym komunikacja była możliwa, był wystawiony na światło.",
"15686": "... Potrzebujemy odłamka serca. Proszę was, byście oddali swój nam.",
"15687": "W-czym jest sens tego? A-a... wy byliście wszyscy mobilni, przez cały czas?!",
"15688": "<Ale byliśmy hojniejsi w tym niż ostatnim razem... Czy to nie dość?!>",
"15689": "*ziewnięcie* Próbowałem się przespać... ale słońce trzymało mnie obudzonego.",
"15690": "Będę potrzebował więcej niż jednej sztuki odzieży, jeśli chcę, by ktoś kupił mnie, zanim słońce zrobi się jeszcze cieplejsze.",
"15691": "Założę się, że ten Closet chowa wewnątrz jeszcze bardziej <i>kewl~</i> cuda.",
"15692": "Założę się, że mają jakieś luksusowe rzeczy ukryte wewnątrz, których wy, niekulturowi świnie, nie zdołalibyście nawet rozpoznać.",
"15693": "Mam nadzieję, że to nie jest narzucanie się, ale czy przeszkadzałoby wam dać mi wszystko, co macie?",
"15694": "Chcę wszystko!\\nWszystko!",
"15695": "Z-zaraz, co—?!",
"15696": "Ruch, ruch! Mój pierwszy wybór! Mój pierwszy wybór!!",
"15697": "Przepraszam.",
"15698": "A zatem—",
"15699": "... Nie sprawiedliwie.",
"15700": "Nie było sprawiedliwie. Kotara nie dostała tylu sztuk.",
"15701": "C-cóż zdaje się być problemem, młody Pwie? ",
"15702": "Nie, nie... Dzieciak ma rację. Nigdy nie dostałem tyle co wy, reszta. To nie jest zbyt far out, moi ziomki. Każdy ma dostać tę samą ilość.",
"15703": "*ziewnięcie* Widocznie nie jest tak sprawiedliwie, gdy ktoś ma więcej niż inni.",
"15704": "Oh? Witaj, Panie Lampie. Kiedy ty...?",
"15705": "Możecie zejść mi z drogi, jeśli nie macie dalszych interesów z Closetem.",
"15706": "Co za bezczelna sabotaż... Szukacie wyrywania mi moich potencjalnych klientów, co? Nie przyjmę tego na siedząco!",
"15707": "<... Co za stado sępów.>",
"15708": "S-stój! Czy nie widzicie, że Closet nie ma już nic do dania?! Przestańcie ten rabunek w tej chwili! Przestańcie!",
"15709": "Meble cofnęły się odrobinę przy pilnej interwencji Don Quixote,",
"15710": "lecz kontynuowały krążenie wokół upadłego Happy Closet, chciwie wypatrując sposobności, by chwycić więcej ozdób, które mogą być albo nie być tam.",
"15711": "Wszystko z posiadłości Closetu zostało już rozdzielone sprawiedliwie między was.",
"15712": "Happy Closet otwiera się bez słowa.",
"15713": "Hm... Lubicie pytania bez łatwych odpowiedzi, czy nie? Ten, którego „śledzimy” obecnie, to Dostojny Kierownik Esquire, jednak...",
"15714": "Nie śledzisz mnie, ale wciąż chcesz zawieźć mnie na wyższe piętra.",
"15715": "Czego chcesz?",
"15716": "Dążymy do urzeczywistnienia sprawiedliwości! Jeśli są uciśnione i zatroskane dusze, szukamy asystować im bez najmniejszego zmartwienia o to, jak ich troski przyszły do bycia!",
"15717": "Obcy... Mówicie dużo skomplikowanych rzeczy.",
"15718": "Po tym wszystkim, wciąż nie śledzisz mnie.",
"15719": "Oh, dość tego waszego ściskania pereł.",
"15720": "<Nie żebym spodziewał się, że będą jakkolwiek inni, ale nie wahają się otworzyć, nawet przy prośbie takiej jak ta...>",
"15721": "Hm... Choć konieczność tego nie zostawia nam innych opcji... trzeba rzec, że to zostawia niezręczną zgniłość w jednym kącie mej piersi.",
"15722": "Stracić swoje serce to stracić swoje życie... A życie jest większej wagi niż nawet drogocenna ograniczona colección taka jak ta...",
"15723": "Gdybyś był w tej samej sytuacji, czy ochotnie oddałbyś swoją kolekcję odznaczeń, by pomóc ludziom w potrzebie?",
"15724": "Mmm... Jeśli by to było w służbie pomagania zatrwożonym, wtedy oddałbym chętnie całą moją colección—!",
"15725": "—eeeeeeeehhhhhhhhh, jednak, być może zlitujesz się i oszczędzisz pamiątkowe odznaczenie edycji limitowanej <b>Red Mist</b>? Pozostawiono by mnie z niczym innym jak smutkiem, gdybym był pozbawiony nawet tego...",
"15726": "Co to jest odznaczenie?",
"15727": "To są pamiętki niosące pamiątkowe emblematy wielkich Fikserów; noszę je, by mogły na wieczność żyć w moim sercu.",
"15728": "Fikserzy...? Czy to Głos, którego śledzisz?",
"15729": "... Gdy odbijamy się od nagłego zwrotu wydarzeń, Meble odpychają nas na bok i spadają na nieruchome Happy Closet jak stado ptaków padlinożernych.",
"15730": "Ich ciało pozostaje rozpięte, nawet gdy zostają powaleni na ziemię.",
"15731": "*ziewnięcie*... Szkoda, Rocking Chair sprzedał się za 2 100 gałek ocznych. To byłbym ja, gdyby nie nosili tej nowomodnej chusty. Teraz zdołają spać na zawsze—musi być tak, tak bardzo miło...",
"15732": "Śnij dalej, ty chciwa rzeczy. Wzięłaś najwięcej ubrań z Happy Closet, wiesz?",
"15733": "Mam nadzieję, że jest tam gdzieś goleń we wzór krówy... To byłoby całkiem <i>kewl~</i>, wiesz?",
"15734": "Ty szmato, ta dolna warga, którą właśnie wzięłaś, to praktycznie komplet z philtrum, które wybrałem!",
"15735": "Zostawcie brwi!\\nZostawcie brwi!",
"15736": "(Nie ma ruchu. Zostają tylko pozostałości po plądruze.)",
"15737": "(Między pozostałościami złamanych mebli widać czerwony, skrzepnięty kleks.)",
"15738": "Hmm...? Co to...?",
"15739": "<To... serce.>",
"15740": "... Ten nie chciał niczego zabierać.",
"15741": "Więc czemu to spotkało ich?",
"15742": "... Ich chciwość była ich zgubą.",
"15743": "... naprawdę oddali wszystko, prawda?",
"15744": "Zgaszone spojrzenie Don Quixote zatrzymało się na tym, co zostało z Happy Closet. Odepnęła odznaczenie Fiksera schowane w jej kurtce i położyła delikatnie na podłodze, obok pozostałości Closetu.",
"15745": "Widząc to, Pwie również poświęciło chwilę na krótkie rozważenie tego, co zostało z Closetu...",
"15746": "... i po dojściu do decyzji, starannie położyło czerwoną chusteczkę z trzeciego piętra na szczycie pozostałości.",
"15747": "... Ruszajmy.",
"15748": "Czy ty... wskazałeś rozbieżność, by skłonić ich do walki z sobą?",
"15749": "Tak. Myślałem...",
"15750": "... że jeśli wskażę, zaczną rzucać się sobie do gardeł.",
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
print(f"parts_103.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
