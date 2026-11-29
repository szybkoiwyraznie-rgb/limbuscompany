# -*- coding: utf-8 -*-
# fala4 parts_93: RPGSystem 136 seq (14211-14350) — Le Noir Hammer EN 1:1, śmierć dziecka
# (kołysanka urywana), Gesellschaft/Faustów, floor-3-b: Jeanne po raz kolejny (ma puce-świat),
# kramarka przybita gwoździami, matka Meursaulta na taśmie, „Ubeeerrz” (#cf0000), Two-piece EN 1:1.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_93.json"
LO, HI = 14211, 14350

RAW = {
"14211": "Pan powierzył mi służbę jedynie jako nosiciela Jego słowa. Jaką mam przyczynę, by skłaniać ucha ku jakemukolwiek głosowi poza Jego?",
"14212": "My... my jesteśmy...",
"14213": "Świadkujcie w milczeniu,",
"14214": "bo mówię teraz wolą Pana.",
"14215": "Le Noir Hammer",
"14216": "... Biorąc pod uwagę wasz niski Poziom Prestiżu, daruję błąd zrodzony z niewiedzy... Ale tylko ten jeden raz.",
"14217": "Ściana z ciała i kości blokuje drogę. Rouge, które strzegły tego miejsca, ani zwłok Noirów—śladu po obu nie widać.",
"14219": "Śpij najtwardzej... i zaśpiewaj nam...",
"14220": "Nadciąga... Wygląda...",
"14221": "... Nie, to nie gniew. Zgadza się znacznie bliżej... z płaczem.",
"14222": "Rośnij... wysokie i mocne...",
"14223": "... i zaśpiewaj nam... swój Głos...",
"14224": "<Chyba w ogóle nie pojmuje, co śpiewa...>",
"14225": "... Dobra, nie mogę tego dłużej słuchać.",
"14226": "Dziecko, które stawiało pierwsze kroki w świecie żywych, leży teraz na ziemi, umierając.",
"14227": "Zrobiliśmy, co mieliśmy zrobić, ale kompletnie mi to nie leży. Nie ma przecież po co marudzić między sobą.",
"14228": "... Zaczekaj. Chwila.",
"14229": "Czemu nie powiedziano mi o tym? Czemu Administrator Faustów— Co...",
"14230": "<Faust? Czy to chodzi o Gesellschaft?>",
"14231": "... Rozumiem, Grand Magasin będzie teraz wieczne. Ale... to znaczy...",
"14232": "Znając nic prócz pieśni, którą nuci.",
"14233": "Śpij... mocno...",
"14234": "Moje... dziecko...",
"14235": "Jak niteczka strzępowa, co pękła z tkaniny, pieśń urwała się nagle.",
"14236": "Stwór zwija się w kłąb jak płód. Nigdy więcej się nie poruszył.",
"14237": "<No... I co teraz...?>",
"14238": "Le Noir obejmie teraz pełną kontrolę nad Grand Magasin. A gdy to się stanie...",
"14239": "... Nie możemy po prostu zebrać, co nam się należy, a resztą zająć się później? Nie ma co rozdzierać szat nad rzeczami, na które nie mamy wpływu.",
"14240": "Wygląda na to, że obecnie nie zdołamy wyjść, Kierowniku.",
"14241": "Rouge, która strzegła wejścia do Luxury Hall, leży pokonana.",
"14242": "<Idźmy dalej do środka...>",
"14244": "Nie wyglądają na zbytnio skorych do rozmowy.",
"14245": "Trzymają straż na przydzielonym posterunku. Nie zdają się mieć zamiaru odstąpić.",
"14246": "Trzymali posterunek po sam koniec.",
"14247": "Zwłoki Rouge. Macki przymocowane do ich twarzy zaczynają czołgać się na zewnątrz, po czym po chwili opadają nieruchomo.",
"14248": "... Nie dojrzał jeszcze, lecz z jego mocą trzeba się liczyć.",
"14249": "No przecież to podobno ich wódz, co? Jasne, że to twardy skurczybyk.",
"14250": "*wzdycha* Odwrótu nie ma... Chyba będziemy musieli dać temu przeklętemu porządne w kość.",
"14251": "Być może... była jeszcze inna opcja.",
"14252": "<Wszystko zaczęło się od tego, że niechcący wykapaliśmy Noirom Rouge...>",
"14253": "<Ale dokonaliśmy najlepszego wyboru, jakiego mogliśmy, przy tym, co mieliśmy.>",
"14254": "... Nieważne. Wszystko, co musimy zrobić, to jakoś położyć tego łajdaka. Potem zbieramy, co nam się należy... i zmykamy z tego guana domu towarowego. To wszystko, co?",
"14255": "No to próbujemy jeszcze raz.",
"14256": "Hej, hej... ty... twoja głowa... wszystko gra?!",
"14257": "Ponieważ już umarłem, moja głowa wróciła do stanu sprzed.",
"14258": "<Dajmy sobie spokój z wejściem tam. Nie sądzę, by to był przeciwnik, którego da się pokonać... jeszcze nie, przynajmniej.>",
"14259": "Cś. Trudno więc.",
"14260": "Dante, zalecaną opcją jest najpierw obserwować, jak rozwija się sytuacja, przed inicjacją walki.",
"14261": "<Myślałem, że to nasze otwarcie... Widocznie nie.>",
"14262": "Ah... Wygląda na to, że na tym piętrze to ty i ja, Outis.",
"14263": "Trochę dziwne, co nie? Chodzić w innej grupie na każdym piętrze.",
"14264": "... Moment, słyszycie to? Brzmi jak para nożyczek.",
"14265": "Może być warto to sprawdzić.",
"14266": "<... Hej, Meursault. Masz jeszcze tę parę nożyczek, którą dostaliśmy w sklepie Alterationist ostatnim razem?>",
"14267": "Tak. Jakkolwiek, jej ostrza lekko się wyszczerbiły w procesie przecinania ostatniego Two-piece. Będziemy potrzebowali nowej pary nożyczek do tego zadania.",
"14268": "<Chyba były mocno twarde...>",
"14269": "<Musimy przeciąć Two-piece, jeśli chcemy iść dalej, więc... wygląda na to, że zaopatrzymy się w nową parę nożyczek.>",
"14270": "To stąd nie dobiega ten hałas, Kierowniku.",
"14271": "<color=#cf0000>Pożądanie. Wtedy zostanie ono przywdziane.</color>",
"14272": "Według pani Jeanne zdaje się, że każda frakcja ma... przewodni „Głos”, który w istocie jest „Olbrzymem”. Ten głos najpewniej też należy do jednego z nich.",
"14273": "Klasyczna taktyka manipulacji. Wzmacnia solidarność wewnątrz frakcji, wpisując jej populacji zakorzenioną mentalność swoi-obcy.",
"14274": "To nie tędy droga do kramarki, Kierowniku.",
"14275": "Nie tędy, Kierowniku.",
"14276": "Mimo wszystko cieszę się, że na tym piętrze przypadło mi z tobą być. Ostatnio łatwiej nam się współpracuje, więc...",
"14277": "Co? Nie, nie jestem „łatwa” z nikim, a tym bardziej z wami Grzesznikami. Absurd.",
"14278": "Nooo jasne...",
"14279": "Kto to powiedział?",
"14280": "<color=#ebcaa2>Pfft... Wciąż ta znakomita pamięć, co?</color>",
"14281": "Głos dobiegł z doskonałą czystością, lecz niósł nutę smutku.",
"14282": "A... zetknąłem się już czule z imieniem mówiącej.",
"14283": "<color=#ebcaa2>Ah, zaczynamy od nowa. Czas się przedstawić.</color>",
"14284": "<color=#ebcaa2>Nazywam się... Jeanne. To imię Głosu, które tak łaskawie obierałam, by podzielić się nim z wami również tym razem.</color>",
"14285": "Hej. Muszę ci o coś zapytać.",
"14286": "Outis przybrała pytajnicze spojrzenie ku Meursaultowi, który wyglądał całkowicie niewzruszenie wobec wszystkiego, co, zdawałoby się, powinno być równie obce jak świat dla noworodka.",
"14287": "Nie, nie byłem tu wcześniej. Powiedział mi o tym miejscu ktoś na stanowisku kierowniczym w Grand Magasin Sisyphe.",
"14288": "Byłeś tu— Co?",
"14289": "Zwięzła odpowiedź Meursaulta padła niemal równocześnie z początkiem pytania Outis, lecz odpowiadała na wszystko, co miała zapytać.",
"14290": "Skręcona szybkością, z jaką Meursault odpowiadał, potykała się słowami przez chwilę, zanim oczyściła gardło i kontynuowała kolejne pytanie.",
"14291": "Jaka była natura twojej relacji z tamtą osobą?",
"14292": "... Romans. Kiedyś.",
"14293": "<color=#ebcaa2>Taki, który bywa... dość parny.</color>",
"14295": "Głos... właśnie zaaaaszeeedł...",
"14296": "Lecz nie smuuućcie się...",
"14297": "<Hmm... Nie wiem, jakiego układu możemy tej zaoferować.>",
"14298": "Próby komunikacji z tym bytem mogą okazać się płonne.",
"14299": "Ubeeerrz... Im bardziej jesteś Ubeeerany...",
"14300": "<Nie sądzę, byśmy mieli z nimi jakieś interesy...>",
"14301": "Ja... słyszałam cię. Odpowiedziałeś mi.",
"14302": "Gdzie jesteś? Skąd mówisz?",
"14303": "Kramarka obróciła się powoli, jej puste oczodoły przeczesując każdego z nas...",
"14304": "... aż zatrzymały się na Meursaulcie.",
"14305": "Tam śpią, tulone w twoim łonie.",
"14306": "... W łonie Meursaulta?!",
"14307": "Tak. Tak oto przemówili—Głos, który niegdyś paśli nas, upadł jak zachodzące słońce... Żałować nie wypada, bo nowy Głos wzbije się, by poprowadzić stado.",
"14308": "Nowy Głos smaku twardym snem w Kołysce wszelkich nitek, jej pasma rozplecione i zabrane od wszystkich... Dla nich świat zewnętrzny jest zarazem osobliwością... i grozą...",
"14309": "Gdy przebudzą się ze snu, my—oh, widzę to... Będziemy odziani w Złotą Skórę, wziętą z każdego pęknięcia Grand Magasin...",
"14310": "Niestety, musimy sumiennie przygotować się na ich przebudzenie.",
"14311": "... A na czym miałoby polegać to sumienne przygotowanie?",
"14312": "Na tym piętrze jest sklep Alterationist. Mówi się, że jej nożyczki są ostre dość, by ściąć każdą tkaninę wewnątrz Grand Magasin... a jej ręce zręczne dość, by utkać każdą nić w tkaninę.",
"14313": "Kramarka rzuca się wokół i wyciąga ku nam ręce, niezdolna do ruchu z powodu gwoździ przybitych na miejscu.",
"14314": "Wtedy... owe bystre, precyzyjne nożyczki pewnego dnia zetną czule Kołyskę,",
"14315": "a tkanina utkana jej zręcznymi rękami ochroni Noirów, których ręce mają zbezczescić Kołyskę...",
"14316": "Los Alterationist jest być korzeniem naszej zmory.",
"14317": "Przecięcie linii zaopatrzenia wroga u źródła, zanim wojna się zacznie? To jest... taktycznie słuszne. Rewelacyjne nawet.",
"14318": "Um... Ale ona nawet nie jest częścią Le Noir. O ile wiem, przynajmniej.",
"14319": "Masz rację. Ona jest jedynie pokorną, uczciwą Alterationist, która jedynie ściąta nici, by tkać je w tkaninę.",
"14320": "Lecz to się zmieniło.",
"14321": "Skoro na horyzoncie wzniosł się nowy Głos... wszystko, co stoi mu na drodze, musi być... skoszone.",
"14322": "... I jak zamierzasz dokonać tego „koszenia”? Jesteś przybita do ziemi.",
"14323": "Zebrałam wiele gałek ocznych w czasie mego pobytu tutaj.",
"14324": "Ten Głos nie ciągnie jak rozciągnięta taśma... nie jąka się... nie powtarza w nieskończoność tych samych słów w kółko...",
"14325": "Ściń Alterationist, a... to wszystko będzie twoje.",
"14326": "Wasza decyzja, Kierowniku Wykonawczy?",
"14327": "<... Nie skreślajmy tego jako opcji. Będziemy mieli czas zdecydować po wysłuchaniu Noirów po drugiej stronie.>",
"14328": "<color=#cf0000>Rozpalaj pożądania... Im bardziej jesteś ubrany... tym wyżej...</color>",
"14329": "Głos matki Meursaulta, zapisany na płaskiej powierzchni taśmy magnetofonowej, powtarza i powtarza swoje przesłanie zza ściany tego sklepu.",
"14330": "Lecz równie dobrze może już nie istnieć w świecie kramarki—nie obraca się ku niemu, jak niegdyś, i nigdy już nie obróci.",
"14331": "Nie, oni mówią do mnie... oni <i>mówią</i> do mnie...!",
"14332": "Ale... przecież nikt z nas nic nie powiedział, co? Co z nią nie tak?",
"14333": "Skąd... skąd przybyliście? Głos, by nami poprowadzić... Głos, by nas pokierować... ohh, mówi do mnie tak wyraźnie. To jest Głos, którego szukałam całe życie...",
"14334": "Wszystkie tamte dni milczenia... Już widzę. Były w oczekiwaniu na ten piękny dzień.",
"14335": "Dziękuję... Dziękuję, że przyprowadziliście ich do tego skromnego miejsca...",
"14336": "Nie słyszymy żadnego „głosu”, chyba że masz na myśli tę ścieżkę dźwiękową graną w pętli przez twój sklep.",
"14337": "Oczywiście, że jesteście dla niego głusi. Głos mówi jedynie do tych, którzy usłyszeli jego wezwanie...",
"14339": "Ah... Widzę twoją wolę i wypełniam ją całym sercem. Dziś, po raz kolejny, będę ze sobą szczera... i ulegnę moim pożądaniom.",
"14340": "Będę stawać przeciw wszystkiemu, co usiłuje nas powstrzymać, by jednego dnia twój Głos mógł dojść też do mnie...",
"14341": "... Czy słyszę nowych klientów? Pierwsze, co lubię powiadać nowym na naszym piętrze, jest takie: ubrania wystawione tutaj mają o wiele hojniejszą proporcję Złotej Skóry niż sklepy pod nami, które dodają jej śladowe ilości tylko po to, by technicznie móc twierdzić, że sprzedają tkaninę z domieszką Złotej Skóry. Prosimy, nie krępujcie się dotknąć kreacji—jestem pewna, że wasze znawcze ręce zauważą różnicę w jakości.",
"14342": "Patrzcie, jej oczy...!",
"14343": "Choć kramarka stała twarzą do nas, widziałem jedynie puste oczodoły tam, gdzie powinny być jej oczy.",
"14344": "Ona też została... przybita do ziemi.",
"14345": "<color=#cf0000>... Rozpalaj pożądania... Im bardziej jesteś ubrany... tym wyżej wznieść się zdoła twoje ja...</color>",
"14346": "Rozumiem... Te mizerne łaty z—",
"14347": "Zaraz, ten Głos...!",
"14348": "Gdy Meursault przesypał istne wzgórze gałek ocznych do naszego worka, kramarka, która cicho kiwała w zirladowanie, obróciła się ku nam.",
"14349": "Ah... oczywiście. Cokolwiek powiecie.",
"14350": "Wtedy prawdziwa postać Głosu musi na nas tam czekać.",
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
print(f"parts_93.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
