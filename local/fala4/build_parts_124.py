# -*- coding: utf-8 -*-
# fala4 parts_124: RPGSystem 138 seq (18551–18690) — L'Incolore u Nakeda (serce
# zmechaciałe = pilled), Outis sprzedaje („Naprawdę coś ty”), Naked: piąte piętro
# marzeniem, plotka o farbie czystego serca; Gniazdo Motki: trzy twarze Kierownika
# Piętra B2F przyjmują kokon, nici przędzone pod przeszkodą, potwór z otchłani;
# pojedynki-skurcze (M.U.G. = „Śmiertelnie Pilny Prezent”), ryk-pod-zwiadowcę
# („bulgot-bąble” continuity), T.M. = „Zegarze, ruszaj” vs „czas zmanipulowany”,
# kokon pożarty a wraca (związany z Meursaultem), pokój Kierownika Piętra,
# sprzedawca igieł „cichutko-cicho”.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_124.json"
LO, HI = 18551, 18690

RAW = {
"18551": "... D-dobrze...",
"18552": "... Ona nawet nie zostawia żadnych plam.",
"18553": "Jasne, że nie. Ona <i>jest</i> przejrzysta.",
"18554": "Przytakując, Ryōshū podniosła wiadro farby, które Palette postawiła przed nią, i kroknęła prosto w stronę drzwi.",
"18555": "Dokąd myślisz, że idziesz?",
"18556": "W.T.T.A. Mamy to, po co przyszłyśmy. Żaden powód, by kręcić się wokoło.",
"18557": "„Dziwna rzecz do zapytania,” Kierowniku.",
"18558": "<... Czy jesteśmy pewni, że to farba, którą Naked chciał?>",
"18559": "Zapytaj go sam, Zegarze.",
"18560": "Choć wolę tę jedną. Czystsza. Elegantsza niż G.D.",
"18561": "Pochwa Arayi kołysała się z boku na bok, wyraźnie się nie zgadzając. Niemniej, Ryōshū miała rację w jednej rzeczy—nie dowiemy się, dopóki nie zapytamy samego Nakeda. ",
"18562": "<... No dobrze. Zanieśmy ją Nakedowi i zobaczmy, jak to się skończy.>",
"18563": "Proszę. Weźcie to.",
"18564": "Stara farba, o którą prosiliście.",
"18565": "... Czy to jakiś żart?",
"18566": "Co? Prosiście o L'Incolore. Patrzycie na nią.",
"18567": "Ale przecież—",
"18568": "Nie zdołacie jej zobaczyć, co? Może wasze wspomnienia nazbierały za dużo plam, albo może wasze serca zmechaciały ponad poznanie.",
"18569": "Oto żądana L'Incolore.",
"18570": "<... Naprawdę coś ty, Outis.>",
"18571": "Heh. Przesadzasz, Executive Manager.",
"18572": "Wierzyłem, że żaden kolor w tym domu towarowym nie zdoła rywalizować ze splendorem złota...",
"18573": "Jestem w zachwycie. Do zmysłów apeluje na wszelki możliwy sposób...",
"18574": "Jak obiecano, ustepuję wam następną partię Złotej Farby.",
"18575": "... Więc to... jest L'Incolore...?",
"18576": "Nie widzicie tego czystego i eleganckiego odcienia? Co innego to mogłoby być?",
"18577": "Obserwujcie jej falującą lepkość, jej krystaliczną przejrzystość, która odsłania każdy detal wewnątrz... To jest opiewana L'Incolore, farba wartości przewyższającej nawet Złotą Farbę.",
"18578": "Uh... ale...",
"18579": "Ignoranckie pospólstwo B2 zdaje się niezdolne jej postrzegać, lecz osoba o waszym rozeznaniu musi uznać jej wartość na pierwszy rzut oka. Ty, czyje serce jest niezmechaciałe! Ty, czyj strój jest ponad zarzut!",
"18580": "Boli mnie ustąpienie jej—ale jesteście nadzwyczajnie szczęśliwi. Gdyby Złota Farba nie była esencjonalna dla sprawy Le Noir, wzięlibyśmy ten skarb prosto z powrotem na wyższe piętra!",
"18581": "To jest... To jest poza tym światem. Pomyśleć, że taki piękny odcień zdoła istnieć...!",
"18582": "…!!!!!",
"18583": "... Brzmi, jakoby żądała od nas obrony tej pozycji, podczas gdy ona przędzie nić.",
"18584": "Rekomenduję natychmiastowe umocnienie wejścia korytarza prowadzącego do tej pozycji, Executive Manager.",
"18585": "<?!! Co to za hałas...?>",
"18586": "*puff* Ona jest wyciskana dla nici. Nie ten sort krzyku, który apeluje do moich gustów.",
"18587": "... Kierowniku, słyszę coś pędzącego w naszą stronę z korytarza.",
"18588": "Starodawna rzecz przychodzi.",
"18589": "Ostrzeżenie, jeśli zechcecie.",
"18590": "Nić przędzona pod przeszkodą nigdy nie wyda koloru piękna.",
"18591": "Rzecz pożądana przez wielu zaprosi wiele przeszkód.",
"18592": "Coś gwałtownie przełamuje się przez korytarz w stronę, gdzie byliśmy.",
"18593": "Czy tamten czarny byt usłyszał krzyki i wrócił dla kokonu?",
"18594": "Z tym... każde ostatnie pasmo zostało wyciągnięte.",
"18595": "Czy macie szpulę na to?",
"18596": "Jeszcze nie.",
"18597": "Wtedy zróbcie z tego klębek przędzy i zabierzcie ze sobą.",
"18598": "Z tym... pozyskaliśmy Złotą Motkę wymienioną w przepisie.",
"18599": "<Dobra robota, wszyscy. Wracajmy na trzecie piętro.>",
"18600": "Teraz... wracajcie.",
"18601": "Zdaje się, nie mamy tu dalszych interesów.",
"18602": "<!!!>",
"18603": "Hm... Rozumiem.",
"18604": "*puff* Jak nic, oczywiste. Niewidzialne.",
"18605": "<Kto by w ogóle nosił ubrania barwione czymś takim?>",
"18606": "Ten gość, widocznie.",
"18607": "Ryōshū wzruszyła ramionami, cisnęła papierosa na ziemię i zgniotła go pod obcasem.",
"18608": "Wierzę, że zwie się L'Incolore. Przynieście mi tamtą farwę, a oddam za nią Złotą Farbę.",
"18609": "Jest prawdopodobnie rzadsza niż Złota Farba—i o wiele bardziej uderzająca też.",
"18610": "... Czy Palette jest świadoma jego istnienia?",
"18611": "Cóż, nie wiedziałbym—nigdy jej nie pytałem. Może faktycznie ma ją w swojej linii produkcji, kto wie.",
"18612": "Poza tym, nawet gdyby miała tak cenną farwę, musiałbym czekać wieki, zanim wziąłbym ją w ręce, skoro nie zdołałem obozować przed otwarciem. A po tym, jak dużo czekałem, by dostać Złotą Farbę... Nie sądzę, bym miał w sobie siłę na kolejne czekanie.",
"18613": "Hm? Moja kolej nadeszła, zdaje się! Muszę iść odebrać moją farwę.",
"18614": "Lecz nie zdołam tego zrobić.",
"18615": "Zaraz, pozwól nam—",
"18616": "Spokojnie. Nie mam problemu zrobienia wymiany <i>jeśli</i> naprawdę przyniesiecie mi trochę L'Incolore. Nie zdołam iść na górę przez resztę tej pory tak czy siak.",
"18617": "Planuję porozsiadać się nieopodal. Odwiedźcie mnie, gdy uzyskacie L'Incolore. Tak czy siak, idę—mam Złotą Farbę do odebrania.",
"18618": "Hm... Może więcej gałek ocznych zdoła—",
"18619": "Nie zawracajcie sobie głowy. Nie zdołacie mnie tym przekonać.",
"18620": "Cały powód, dla którego spędzałem pora po porze na piętrach podziemnych, patrząc jak niezliczone trendy mijają mnie... był taki, by zrobić strój wspaniały dość, by zaniósł mnie wyżej—na piąte piętro. Ten jedyny cel sprawiał, że schodzenie tutaj było warte wszystko.",
"18621": "Bez Złotej Farby, tamten sen nie znaczy nic.",
"18622": "Gdybyście mieli farwę równej wartości... być może dałbym się przekonać.",
"18623": "Czy taka farba w ogóle istnieje?",
"18624": "To jedynie plotka, ale... mówią, że jest farba wybornego odcienia, widzialna jedynie dla czystych sercem. Wspanialsza niż nawet Złota Farba.",
"18625": "<Na co wygląda dla kogoś, kto nie jest czysty...?>",
"18626": "<Będziemy musieli wrócić do Palette, jeśli chcemy jakiejkolwiek odpowiedzi o tej „L'Incolore”.>",
"18627": "Czy to wy jesteście tym zwanym Naked?",
"18628": "... Klienci, szukający mnie? Czego chcecie?",
"18629": "Ten szloch. Tak żywy.",
"18630": "Czarny... Nie tutaj...! Daleko... wciąż daleko...!",
"18631": "Ha. Ha. Hahaha. Znowu, uczta...!",
"18632": "<Co to za rzecz?!>",
"18633": "Wycofanie z tej pozycji narazi produkcję motki na ryzyko, Executive Manager.",
"18634": "Przygotuj się do walki, C.H.",
"18635": "Chcecie czy nie, jest nad nami.",
"18636": "<Nie sądzę, by już się poruszało.>",
"18637": "<Co w całym świecie to było...?>",
"18639": "Grrraaagh...!",
"18640": "Przynieśliście Złotą Farbę.",
"18641": "Promienisty kolor nasiąknięty światłem słonecznym... piękno godne tej nici, nieprawdaż?",
"18642": "Zauważam, że pożądam jej szczerze, teraz, gdy widzę ją własnymi oczami.",
"18643": "Trzy twarze Kierownika Piętra B2F wpatrywały się nieruchomo w kieszeń Meursaulta. Niebawem opuściły głowy i cicho przyjęły kokon.",
"18644": "Poszarpane mięso prześwituje spod malutkiego strzępka tkaniny.",
"18645": "Wybuchło w bałagan żółtej farby i mięsa. Trudno wyobrazić sobie, jak to mogło wyglądać przedtem.",
"18646": "Wybuchło w bałagan czerwonej farby i mięsa. Trudno wyobrazić sobie, jak to mogło wyglądać przedtem.",
"18647": "Co robicie? Jaka bezczelność.",
"18648": "To... to niemożliwe...! Byliście od zawsze szpiegami Rouge, polującymi na moje osobiste wzory...? Przeklęci obcy!",
"18649": "Oblegli nas dość szybko.",
"18650": "Mają M.U.G., te rzeczy.",
"18651": "<Okej... i to znaczy...?>",
"18652": "Nie zdołam interpretować akronimów, które nie były używane wcześniej, Kierowniku.",
"18653": "Uh, rzekła... „Mają Śmiertelnie Pilny Prezent, te rzeczy...”",
"18654": "Pochwa grzechocze złośliwie, gdy Sinclair interpretuje akronim Ryōshū.",
"18655": "Lecz po złapaniu kilku ciosów pochwą w brzuch, Sinclair zdążył już odsunąć się o całkiem kawał od Ryōshū.",
"18656": "<Były takie małe... Nawet nie zdołam śledzić, skąd przychodziły.>",
"18657": "<Chyba powinniśmy przykładać więcej uwagi do ziemi.>",
"18658": "<„Łzy”, rzekła... „Przebijcie niektóre bulgot-bąble”, rzekła...>",
"18659": "Podczas gdy doświadczenia w tym domu towarowym przywiodły mnie do oczekiwania nieprzewidywalności na każdym kroku, natura tamtych... łez wciąż zaskoczyła mnie znienacka.",
"18660": "*puff* jednak zrobiło z tego niezłe widowisko. Ryjąca niepowstrzymanie pod oblewaniem wiadrami technikoloru... Ma jakąś kiczowatą powabność.",
"18661": "Spróbujmy umrzeć przynajmniej raz na każdy kolor. To powinno nam wyjść na dobre.",
"18662": "<Nie widzę, co dobrego to zrobi...>",
"18663": "Teraz, gdy straciły swój element zaskoczenia, jednakże, jedyną rzeczą, na którą musimy uważać, są te kałuże farby, które zostawiają za sobą. To powinno być bardziej niż do opanowania, Executive Manager.",
"18664": "<Tak, te kałuże trwały dość długo, co?>",
"18665": "<... Dobrze. Spróbujmy tego znowu.>",
"18666": "<...! Z-zaraz! Złoty Kokon...?>",
"18667": "<Czas...?>",
"18668": "Tak, Outis zachowuje się trochę dziwnie, jakby nie rozumiała, co się właśnie stało.",
"18669": "Nie mówiąc o tym, że kokon też został przywrócony... Co może znaczyć jedynie...",
"18670": "<Wyjdźmy na zewnątrz i sprawdźmy, co się dzieje.>",
"18671": "Hm? Kokon wciąż lewituje nad ramieniem Meursaulta, Executive Manager.",
"18672": "<Uff... Co za ulga. Myślałem, że został pożarty razem z nim.>",
"18673": "Pożarty? Co ty—",
"18674": "Został pożarty. Lecz kokon wciąż pozostaje nad moim ramieniem.",
"18675": "<Więc kokon też wrócił... Czy to dlatego, że jest teraz jakoś związany z Meursaultem?>",
"18676": "*puff* T.M.",
"18677": "Tamten skrót był używany, by przekazać „Zegarze, ruszaj”, Kierowniku.",
"18678": "<O-okej, dokąd chcesz, żebym się ruszył?>",
"18679": "Cś. Miałam na myśli „czas zmanipulowany”.",
"18680": "Agh... Więc to jest to, co te Needlekin robią.",
"18681": "<Będziemy musieli kontynuować zwalczanie Needlekin też.>",
"18682": "<No... pospieszmy się z powrotem, zanim tamten potwór pożre Kokon.>",
"18683": "Musimy przygotować się na najgorszy scenariusz—jest możliwe, że Potwór już wziął kokon w swoje ręce.",
"18684": "To jest pokój Kierownika Piętra. Nie będzie mu łatwo się do niego wdarć.",
"18685": "<Hm... To prawda. Byli też inni klienci czekający w kolejce.>",
"18686": "<Niemniej, żaden powód, by siedzieć i ryzykować najgorsze. Wracajmy do tamtego korytarza.>",
"18688": "Cichutko-cicho... Wy... potrzebujecie igieł? Będziecie cichutko-cicho, jeśli zdołacie kupić igły?",
"18689": "Mam trochę rzeczy, które są mi zbyteczne. Pozwólcie je ode mnie kupić, jako szczególną przysługę.",
"18690": "Jestem zajęta, więc wybierajcie szybko. I nie wpadajcie na żadne śmieszne pomysły.",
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
print(f"parts_124.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
