# -*- coding: utf-8 -*-
# fala4 parts_127: RPGSystem 139 seq (18971–19110) — B3: finalna kontrola szycia,
# Złote Haute Couture (nadzorca-artisan CHCIWOŚĆ PRZEKRACZAJĄCA POZIOMY), zabójstwo
# Nadzorcy; Ishmael dołącza (Heathcliff „babysitting”), ostatnie piętro podziemne,
# Złoty Całun Pwie; garbarnia-horrory (ludzkie skóry, „Proszę, rozedrzyjcie mnie”),
# kadzie chemii, Pwie „Pachnie soczyście i bogato” (suszenie jedzenia), Wailer
# (śmiertelny krzyk kokonu), Wieloryb Porowatej Ręki/Syreny/Wielkie Jezioro.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_127.json"
LO, HI = 18971, 19110

RAW = {
"18971": "Rzekli nam, że szata ze Złotej Skóry zdoła być zaszyta tutaj...",
"18972": "... Ostry dreszczowy dźwięk, gdy tkanina wchodzi w gorącą maszynę do szycia. Uczucie zrywania folii z nowego zakupu jednym długim riiiiip. Satysfakcjonujące czyste pociągnięcie, gdy paragon drze się dokładnie wzdłuż linii punktowanej...",
"18973": "... Jaki sort gry teraz gramy?",
"18974": "... Widzę, że moje dzieci ukończyły szatę ze Złotej Skóry. POCIĄGAJĄCY POŁYSK.",
"18975": "Tak. Jaka jest wasza cena?",
"18976": "Ostateczna kontrola musi być wykonana tutaj. Proszę czekać. MOTYWACJA ROŚNIE.",
"18977": "On zdaje się ściskać szatę mocniej z każdym mijającym oddechem...",
"18978": "Oddajcie ją. Zapłacimy tyle gałek ocznych, ile zechcecie...",
"18979": "Wiecie, że gałki oczne nie są dość... by stać się właścicielem Złotej Skóry. FAKT ZREWIDOWANY.",
"18980": "Zbyt dobre dla obcych. To Złote Haute Couture, nasze najdoskonalsze arcydzieło. Nikt nie zdoła je mieć... ROZPOCZYNAM ATAK.",
"18981": "... Oh, dla miłości—",
"18982": "... Ah, więc tak to się czuje. Ziarno jest pięknie zachowane. Złote haute couture, po tak wielu porach... moje twarze pulsują. KONTROLA SZYCIA UKOŃCZONA.",
"18983": "Czy zdołamy mieć ją z powrotem, skoro skończyliście?",
"18984": "Moment... jedna ostateczna kontrola luźnych nici, plam lub zanieczyszczenia...",
"18985": "Naturalnie, żadna wada nie będzie istnieć. Nasz proces jest nienaganny... CHCIWOŚĆ PRZEKRACZAJĄCA BEZPIECZNE POZIOMY.",
"18986": "Nie ma potrzeby aktywować maszyny znowu.",
"18987": "Nie zdołamy wyjść, zanim przetwarzanie będzie ukończone.",
"18988": "Dopiero po zabiciu Nadzorcy mogliśmy w końcu wziąć ukończoną szatę ze Złotej Skóry z powrotem.",
"18989": "*scree*",
"18990": "Lecz ta niepewność była sednem. Potrzebowaliśmy szansy sprawić, że coś, cokolwiek, wyjdzie inaczej.",
"18991": "Istynie, klucz do piątego piętra polega na tym, że dziecko jest ubrane w odzież wykrojoną ze Złotej Skóry...",
"18992": "A skoro każdy tutaj zdaje się rozpaczliwie pragnąć posiadać Złotą Skórę, zrobienie ubioru nie będzie spacerem po parku.",
"18993": "Czy wciąż mamy dość gałek ocznych? Powinniśmy policzyć, zanim ktokolwiek zacznie żądać cen sięgających nieba...",
"18994": "Ishmael wyglądała gotowa zbalansować księgę do ostatniej gałki oka.",
"18995": "Zaraz. Zapłaciliśmy grubo w gałkach... za ten jeden przedmiot? *wzdych*",
"18996": "<To znaczy, była to najlepsza opcja, którą mieliśmy w tamtej chwili...>",
"18997": "Cena została już zapłacona. Pozostaje mało innego, jak tylko oddać zakup do dobrego użytku...",
"18998": "Kolejna osoba, której nie znam.",
"18999": "Co... Co to wszystko jest? Heathcliff ciągle bełkotał o opiekowaniu się dzieckiem, więc wzięłam to za jego zwykłe marudzenie, a okazuje się...",
"19000": "<... To długa historia. Meursault, czy zdołasz wyjaśnić jej, co się stało?>",
"19002": "Meursault przybliżył Ishmael sytuację.",
"19003": "To miejsce, tymczasem, było ostatnim podziemnym piętrem.",
"19004": "Ani Meursault, ani ja nie dotarliśmy wcześniej do tego miejsca.",
"19005": "Tu musimy wykroić Złoty Całun Pwie—ubiór zrobiony ze Złotej Skóry.",
"19006": "Co by się stało, gdyby Pwie weszło na piąte piętro w nim, było zagadką.",
"19007": "Zwłoki Rouge.",
"19008": "Szwy wszystkie pękły, zostawiając go pociętym bałaganem.",
"19009": "Kilka kawałków cienko rozszczepionej skóry zwisa na stelażu.",
"19010": "Zostały rozszczepione tak cienko, że druga strona jest widzialna.",
"19011": "Ona wciąż krwawi, mocząc grunt pod sobą.",
"19012": "Gruba, pełnoziarnista skóra. Wygląda dość ciężka.",
"19013": "Ten kawałek skóry jest wilgotny w dotyku.",
"19014": "Ten kawałek skóry został wysuszony i skurczony w pomięty bałagan.",
"19015": "Przekrój tego kawałka skóry wygląda, jakby był pocięty niewiarygodnie ostrym ostrzem.",
"19016": "Przekrój tego kawałka skóry—jeśli można go tak zwie—jasno komunikuje, że został podarty tępym nożem.",
"19017": "Są liczne... ropnie na tym kawałku skóry. Ona emituje obrzydliwy smród.",
"19018": "Ludzka skóra rozłożona do wyschnięcia.",
"19019": "Są poczarowane koraliki krwi z wyraźnymi znakami przebarwienia wewnątrz.",
"19020": "Są dziwne dziury przypominające skrzela na obszarze szczęki.",
"19021": "Te kawałki skóry wciąż zatrzymują swój czerwonawy odcień. Musiały być odarte niedawno.",
"19022": "Podniesienie małego rogu natychmiast uwalnia nagły wybuch odrażającego smrodu.",
"19023": "Są <i>zielone</i> łatki skóry wewnątrz. Muszą być zgniłe.",
"19024": "Podniesienie małego rogu natychmiast uwalnia nagły wybuch odrażającego smrodu.",
"19025": "Może to porzucona skóra, jak te stosy ubrań porzuconych w kątach pierwszego piętra...?",
"19026": "Strzępy skóry. Musiały być oszczędzane, by służyć jako dodatkowe łatki.",
"19027": "Ten wciąż ma paznokcie...",
"19028": "Kawałki skóry obojętnie porozrzucane wokoło.",
"19029": "Ciemnoczerwone łatki wyschniętej krwi złapały trochę pasm włosów.",
"19030": "Pełno w nim macerowanej skóry.",
"19031": "Kartka mówi: [UTYLIZACJA].",
"19032": "Musiało minąć trochę, odkąd to było używane. Części tego zardzewiały.",
"19033": "To bardziej taksydermia niż skóra.",
"19034": "Ten kawałek skóry praktycznie lśni. Wygląda na wyższej jakości niż te wysychające na zewnątrz.",
"19035": "Ma przyjemny wyraz, ta... łatka skóry twarzy.",
"19036": "Nie pachnie niczym. Musiała przejść jakiś sort procesu traktowania.",
"19037": "Każde pasmo włosów lśni żywotnością. Wygląda żywo.",
"19038": "Ten kawałek skóry jest wciąż dość wilgotny.",
"19039": "Skąd pochodzą wszystkie te kawałki skóry?",
"19040": "... To jest obrzydliwe.",
"19041": "Jakby <i>rozwinięto</i> ciało, na kształt planarnej figury wielościanu, tylko człowieka...",
"19042": "To widzisko najbardziej nieodpowiednie dla oczu dzieci.",
"19043": "Yi Sang ostrożnie ruszył w bok, blokując Pwie od gapienia się na kawałek skóry.",
"19044": "Biorąc pod uwagę, gdzie jesteśmy, jednakże... Nie sądzę, by zrobiło to wiele dobrego.",
"19045": "Ugh... Tamten zapach... On jest jeszcze gorszy niż won Wieloryba.",
"19046": "Jaka różnica?",
"19047": "Meursault cierpliwie odpowiadał na pytania Pwie, gdy przychodziły dalej.",
"19048": "Pachnie dobrze.",
"19049": "... Serio? <i>Ten</i> zapach?",
"19050": "Mhm. Pachnie soczyście i bogato.",
"19051": "Nie jest aż tak poza zwyczajem, by ono postrzegało to tak.",
"19052": "Suszenie jedzenia to proces, przez który unikalne smaki składnika mogą być żywiej przekazane.",
"19053": "Czy tobie też smacznie pachnie, Meursault?",
"19054": "Gdyby to było suszone mięso zamiast skóry... Wyobrażam sobie, że pachniałoby dobrze także dla mnie.",
"19055": "Powietrze wyskakuje ze stosu skóry z <i>szhh</i>.",
"19057": "Meursault ciągnie za kawałek skóry, powoli odrywając go w pół.",
"19058": "Skóra uśmiecha się ekstatycznie, gdy jej skóra jest powoli rozrywana.",
"19059": "<... Co się tam dzieje? Meursault, spójrzmy.>",
"19060": "Meursault podnosi stos skóry, a dźwięk uciekającego powietrza powoli zmienia się w sapanie dla naszych uszu.",
"19061": "Po trochę szukania, zdołaliśmy znaleźć kawałek skóry, który robił hałas.",
"19062": "Słowa „Wstrętny zdrajca” są tu wyryte, Kierowniku.",
"19063": "Meursault rozwinął kawałek skóry. Jego pełna forma teraz widzialna. te... „usta” otwierały się i zamykały, próbując przekazać coś.",
"19064": "<Czy ono... mówi coś? Co ono mówi?>",
"19065": "... „Proszę, rozedrzyjcie mnie.” Wielokrotnie.",
"19066": "<Zróbmy, jak prosi.>",
"19067": "Wygląda jak... instalacja ze zdjętą tkanką skórną.",
"19068": "Zdołam czuć najmniejszy ślad powietrza uciekającego z jego ust. Ono wciąż żyje.",
"19069": "Odarta skóra wyciągnięta w kształt pary skrzydeł.",
"19070": "Roztopiona tkanka skórna zlęgła się z podłogą.",
"19071": "Ten kawałek skóry musiał być dopiero co usunięty z przetwarzania. Jest wciąż dość ciepły w dotyku.",
"19072": "Trudno zobaczyć, co wewnątrz ciemnej beczki.",
"19073": "Prawie brzmi jakby jęczała w bólu.",
"19074": "To duża kadź... albo beczka zdolna do masowego przetwarzania dużej ilości skóry.",
"19075": "Została rozszczepiona na wiele, wiele cienkich warstw, czyniąc trudnym zgadnięcie jej pierwotnej formy.",
"19076": "Łatki włosów upłynniają się i topią ze skóry nasiąkniętej chemią.",
"19077": "Ostry smród kłuje w nos.",
"19078": "Chemiczny płyn chlupocze wewnątrz. Dotknięcie go będzie jasno miało... niekorzystne efekty dla skóry.",
"19079": "Płyn pachnie kwaśno.",
"19080": "Te łatki skóry są napięte na sztywno.",
"19081": "Czy przechodzą jakiś sort specjalnego procesu traktowania?",
"19082": "Kadź płynu, z różnymi pół-roztopionymi osadami wymieszanymi w krew.",
"19083": "Bąble leniwie wypływają w górę lepkiego płynu, nim pękają.",
"19084": "Zauważam białą warstwę tłuszczu pływającą pośród tłustego płynu.",
"19085": "... Czy coś roztopiło podłogę?",
"19086": "To pachnie obrzydliwie.",
"19087": "Nierozpoznawalne kawałki ciała pływają wokoło płynu.",
"19088": "To jasno koktajl wysoce toksycznych chemikaliów.",
"19089": "... Zauważono na mgnienie dużą, białą kleks z włosami rosnącymi z niej.",
"19090": "Jesteście klientem? Poczekajcie tutaj, pobiorę swoją księgę.",
"19091": "Zwęszam won klienta wysokiego Prestiżu. Zaskrzelone obce są zawsze witanie.",
"19092": "Lepka, czarna krew zbiera się w każdej z jego porów.",
"19093": "Są kawałki mięsa wystające z obojętnie załatanej skóry.",
"19094": "Czaszka rozbita jak arbuz. Są małe łatki włosów wciąż przymocowane do niej.",
"19095": "To był zaszczyt pracować nad tak cenną skórą po tak długim głodzie jej. Pielęgnujcie ją dobrze.",
"19096": "Dłoń jest zawinięta do środka, jakby wciąż ściskała coś.",
"19097": "<Musimy zniknąć. Myślę, że złapało śmiertelny krzyk kokonu... i teraz śledzi dźwięk prosto z powrotem do nas.>",
"19098": "Próbujecie uciec? Nie zdołacie strząsnąć Wailera, chyba że Głos da wam wiatr w plecy.",
"19099": "<Blisko. Nieważne, czy trafimy do toalety czy na wyższe piętro—musimy iść <i>teraz</i>. Meursault! Zrób swoje!>",
"19101": "Znaleziono trochę gałek ocznych zakopanych między kłokami mięsa.",
"19102": "Co za doskonale wykute Haute Couture ze złota... Nie zdołamy pozwolić obcym mieć go. WSZYSTKIE TWARZE OSIĄGNĘŁY MAKSYMALNY POZIOM CHCIWOŚCI.",
"19103": "To był najbardziej nieoczekiwany obrót spraw—wpaść pod napaść rzemieślnika.",
"19104": "Okej, więc gdy trzęsie swoim ciałem, uh... <i>ludzie</i> pełzną z jego dziury. Jego zachowanie jest zaskakująco podobne do Wieloryba Porowatej Ręki, tylko nie w jego zwykłym siedlisku Wielkiego Jeziora.",
"19105": "<Przynajmniej te malutkie Syreny były związane z Wielorybem...>",
"19106": "Czy dostosujecie swoją strategię?",
"19107": "<Spróbujmy strzec się, gdy przygotowuje się szarżować na nas.>",
"19108": "<I... tak, szybko dobijać jego sługusów, którzy pełzli z jego pleców.>",
"19109": "...Mocny olejny zapach wisi w powietrzu. Nie ma w nim nic apetycznego.",
"19110": "Mętny, dziwnie kolorowany olej trzaska i pluwa, jakby na krawędzi wykipienia.",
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
print(f"parts_127.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
