# -*- coding: utf-8 -*-
# fala4 parts_86: RPGSystem 137 seq (13231-13370) — floor-1-b ciąg dalszy:
# bariera-symbol, „Symboliczny” i „Cień” (Le Rouge filozofia), Mannequiny,
# zwłoki Rouge/Dubois, Złota Gałąź/Złota Skóra/Złota Żywica, wybieg,
# Sezon Pasków wspomniany, Kaki, chłonka (Lymph), reklamy „…”,
# floor-1-c1: Kromer (EN 1:1), „Cue Kromer” → „Wchodzi Kromer”.
# E-038b: dymki bez cudzysłowów — to RPGSystem (nie dymki), „…” wolne.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_86.json"
LO, HI = 13231, 13370

RAW = {
"13231": "Według Meursaulta ten przedmiot przybrał symboliczną funkcję zabraniania przejścia. Nie możemy więc przez niego przejść.",
"13232": "... To było... mm.",
"13233": "A to za sprawą osobliwości tamtej sytuacji, w której ja i Olbrzym przyglądaliśmy się temu samemu symbolowi.",
"13234": "A o czym to wy dwoje tak wesoło paplacie?",
"13235": "<Ach, roztrząsaliśmy sposoby na ominięcie tego wynalazku. Okazuje się, że nie ma takowych—idziemy po prostu okrężną drogą.>",
"13236": "Zaraz, to...",
"13237": "<To <i>nie</i> jest bariera. To dwie sztangi połączone liną, a to znaczy, że mogę to przeskoczyć. Można to bezpiecznie przeskoczyć. I tak nie podlegamy tym regułom...>",
"13238": "<RAAAAAAAH!>",
"13239": "C-co? Dante, wszystko gra?",
"13240": "Potknąłeś się, próbując przeskoczyć tę linową barierę?",
"13241": "<P-pomyślałem, że przeskoczę, jeśli zdefiniuję to jako coś innego...>",
"13242": "... Samozłuda na poziomie powierzchownym nie jest w stanie prawdziwie przedefiniować elementu symbolicznego, Kierowniku.",
"13243": "Symbole to rzeczy przybite na gwoździe w najgłębszych warstwach świadomości. Przedefiniowanie symbolu wymaga znacznej inwestycji czasu... albo urodzenia z „predyspozycją”, by to czynić.",
"13244": "<Ech... Okej, to a co ty? Nie zrobisz tego, co wtedy, w pokoju ze schodami ruchomymi?>",
"13245": "Półka ekspozycyjna pełna nieidentyfikowalnych przedmiotów.",
"13246": "Lampa cieplna do permu dermalnego.",
"13247": "Zwykłe krzesło. Moglibyśmy tu na chwilę zaprąć oddechu, ale nie ma powodu.",
"13248": "Kości cienkie jak igły sterczą jak cierń z fałdów obwisłego ciała.",
"13249": "Wśród zwykłych ubrań wiszą groteskowe kreacje.",
"13250": "Część tych koszul i spodni rozpoznaję z pięter piwnicznych.",
"13251": "Czyli to jest... „Mannequin”?",
"13253": "Podobnie jak wcześniej, gdy z taką pewnością, bez dowodu, oznajmiono, że ci ludzie nie dostrzegą nas bez Meursaulta... Cóż. Porozmawiamy o tym później.",
"13255": "Niemożliwe... Trend znowu się zmienił?",
"13256": "Co teraz jest w modzie? Nie było ogłoszenia?",
"13257": "A ważniej: jak w ogóle możecie chodzić w tak odpychających ciuchach? Wstyd was nie bierze? To na pewno nie obecny trend!",
"13258": "Paski jeszcze powrócą! Moda zawsze wraca!",
"13259": "<Tak. Chyba. Ach, i jeszcze—tu walczyć zdoła najwyraźniej tylko Meursault, więc możesz schować buławę.>",
"13260": "Tylko Meur? Jak to?",
"13261": "Światy tworzące Grand Magasin Sisyphe to „Symboliczny” i „Cień”.",
"13262": "Tylko mnie wolno bezpośrednio oddziaływać na przedmioty i byty wewnątrz Symbolicznego. Choć w mojej bliskiej obecności da się wywierać nieco rozszerzoną kontrolę, nie wystarczy to, by stawać do walki z tymi wrogami.",
"13263": "Chcesz no powiedzieć... że nie weźmiemy udziału w żadnej walce, która tu się toczy?",
"13264": "W Cieniu jest to możliwe.",
"13265": "O~kej! To nic mi nie mówi, więc dzięki za nic...? Chyba przekonamy się w miarę marszu.",
"13266": "*wzdycha* Zgoda. Siedzenie tu i kwestionowanie każdego bezsensownego drobiazgu, jaki tu znajdziemy, nic nie da.",
"13267": "... Dziwne. Meursault to po prostu Meursault, ale to nie w stylu Dante, by był tak opanowany i zebrany w takiej sytuacji...",
"13268": "Chrhh... Nosicie takie wstrętne łachy... a to <i>mnie</i> mianujecie zdemodowaną...?",
"13269": "Następnym razem... uda mi się. To ja... dostanę się... na wybieg...",
"13270": "Zwłoki Rouge. Krew zebrała się pod skórą, przez co jej twarz wygląda na czerwoną i spuchniętą.",
"13271": "Te zwłoki niewiele różnią się od innych, które widzieliśmy. Wokół nich leżą porozrzucane śliskie od krwi gałki oczne—gdzieś zdobyte.",
"13272": "Wśród fiolkek i pojemników rozmaitych kosmetyków odznacza się mały gwóźdź.",
"13273": "Meursault zabrał mały gwóźdź.",
"13274": "„Krycie, które nigdy nie blaknie! Poczuj orzeźwiającą chłonkę świeżo ściągniętej skóry! Natychmiast wyprzedane!”",
"13275": "... Nadal wydaje się, że oglądanie samego produktu jest zbyteczne.",
"13276": "Nie zawracaj mi głowy, skoro i tak nic mi nie pożyczysz...",
"13277": "Chyba rozumiem, co ta instalacja próbowała przedstawić.",
"13278": "Torebka albo para rękawiczek... Zrobione z klientów.",
"13279": "Instalacja przeciętnego rzemiosła. Nie widać, by wiedziała, czy chce być torebką, czy parą rękawiczek.",
"13280": "Obwisłe fałdy kreacji lekko drżą. Nie za apetyczny widok.",
"13281": "Mannequiny stoją na ekspozycji.",
"13282": "<... Meursault, zdołasz sprawić, by te rzeczy odwróciły wzrok?>",
"13283": "Tak, Kierowniku.",
"13284": "Meursault uderzył Mannequina w twarz, obracając mu głowę ku ścianie. Procedurę powtórzył jeszcze kilka razy na pozostałych.",
"13285": "I nagle wybijamy sobie parę na przypadkowych Mannequinach bo...?",
"13286": "<Nie przejmuj się tym.>",
"13287": "Te zwłoki niewiele różnią się od innych, które widzieliśmy. Wokół nich leżą porozrzucane gałki oczne śliskie od krwi—najwyraźniej wzięte z ciał, które padły.",
"13288": "Otwarte czasopismo mieści artykuł o permach dermalnych, specjalnej procedurze najwyraźniej oferowanej wyłącznie na pierwszym piętrze.",
"13289": "Dubois leży martwa.",
"13290": "Twój rozkaz został wykonany, Kierowniku.",
"13291": "... Powiem szczerze. Zabijanie kogoś, kto był wobec nas wyłącznie życzliwy, nie spoczywa mi na sercu.",
"13292": "... Potrzebujemy pieniędzy, skoro zamierzamy na górę.",
"13293": "To był jeden ze sposobów, by je zdobyć... Chyba że planujemy się tu zadomowić i sprzedawać ubrania—albo przebierać w zwłokach cały dzień jak ci ludzie na zewnątrz.",
"13294": "Cóż, nie chcę wyrzucać Dante tej decyzji. Chyba mieli coś na myśli, gdy kazali Meursaultowi to zrobić.",
"13295": "<…….>",
"13296": "Kreacja uformowana w kształt ptaka. Możliwe też, że to klient odłożony do magazynu.",
"13297": "Tabliczka głosi „TERAZ W MODZIE”, a nie zdarzyło mi się natknąć na ani jednego klienta w tym kapeluszu.",
"13298": "Pod reflektorami wiszą czarne kreacje.",
"13299": "Mannequiny stoją na ekspozycji. Z głowami obróconymi ku ścianie nie mogą już na nas patrzeć.",
"13300": "Plan domu towarowego. Zniszczenia zatarły wiele, ale ten dom towarowy na pewno wznosi się wyżej niż czwarte piętro.",
"13301": "... Hej, co jest nie tak z tym planem? Trochę dziwnie wygląda...",
"13302": "<Skoro przestrzeń, którą zamieszkujemy, to bardziej konstrukt umysłowy niż fizyczny, nie dziwiłoby mnie, gdyby jej rozmiar był wielokrotnie większy, niż wskazuje wygląd.>",
"13303": "Ma to sens—to miejsce ma w końcu pomieścić... 300 milionów ludzi.",
"13304": "Oh, czy mówi, na którym piętrze jest Złota Gałąź?",
"13305": "Kto w ogóle umieszcza takie rzeczy w pla—Hm. W tym miejscu to chyba nie aż tak nieprawdopodobne. Niech zobaczę bliżej.",
"13306": "Ech. Nie widzę jej.",
"13307": "Plan domu towarowego. Piętra sięgają wyżej niż 4F... i właśnie tam musimy się dostać.",
"13308": "Eleganckim pismem: „Najodważniejsza kolekcja awangardowa sezonu od Le Rouge! Jeśli jej przesłanie cię nie poruszy, nie jesteś gotów na jej wspaniałość!”",
"13309": "Na ekspozycji spoczywa nieidentyfikowalny przedmiot: czerwone płótno i ciało splątane bez rozróżnienia.",
"13310": "Odwrócony Mannequin pcha stopy ku sufitowi.",
"13311": "Odwrócony Mannequin, który eksponuje tułów, dolną część, głowę i stopy naraz. Cała kreacja faktycznie mieści się w polu widzenia.",
"13312": "Ściana załatana Złotą Skórą.",
"13313": "Obecność słaba, ale coś w niej jakby Złota Gałąź.",
"13314": "<color=#E1B643>.......</color>",
"13315": "Miękki i ciepły dzwonek śmiechu muska koniuszki palców złożonych na ścianie.",
"13316": "Blade światło, przypominające Złotą Gałąź, migocze pod powierzchnią.",
"13317": "<... Liczyłem, że zaboli... ale nie spodziewałem się, że połknie cię w całości.>",
"13318": "<Wszystko okej, Meursault?>",
"13319": "Nie ma problemu.",
"13320": "*wzdycha* Cóż, lekcja na przyszłość. Gdy drży, przyjmij to za ostrzeżenie, że rozpędza się do szarży.",
"13321": "To coś naprawdę <i>pędzi</i>, co? Aż z drugiego końca pokoju... Jak się przed tym w ogóle uchylić...?",
"13322": "<Trzeba po prostu... się ogarnąć, chyba?>",
"13323": "Co to wszystko?",
"13324": "... Myślę, że dość, Meur. Ruszajmy dalej.",
"13325": "Odłóżmy, eee... to z powrotem na kupę.",
"13326": "<... Zróbmy tak.>",
"13327": "Ubrania, które wypadły z mody z biegiem sezonów trendów.",
"13328": "Upchano je w tak zapadłej niszy. Aż się wydaje, że ktoś próbował u— C-co ty robisz?",
"13329": "Przebieranie w kupie w poszukiwaniu zawartości.",
"13330": "<... Czy jest tam coś godnego uwagi poza gałkami ocznymi?>",
"13331": "Kilka strzępów skóry z czymś zapisanym.",
"13332": "Co mówią?",
"13333": "... „Epoka trendu fluorescencyjnych kratek wkrótce nadciągnie, wiem to.”",
"13334": "„Gdy nadejdzie ta chwila, wezmę te ubrania i wzniosę się na wybieg, i—”",
"13335": "Coś ukryto w szczelinie ściany.",
"13336": "Meursault podniósł Niemodne Ubranie Rouge.",
"13337": "Wszystkie wonie zaczynają się zlewać.",
"13338": "W powietrzu nad działem perfum stoi znajoma won.",
"13339": "W tej woni jest coś dziwnego i osobliwego. ... Coraz bardziej zapisuje się jak smród.",
"13340": "W powietrzu wisi won słodko-gorzka.",
"13341": "Towar tu jest inny niż ten na ekspozycjach po drodze.",
"13342": "Kreacje preferowane przez Kaki leżą tu w stosach. Ktoś je najwyraźniej tu schował.",
"13343": "Ubrania nagromadzono bezładnie w kącie.",
"13344": "Półki upchane ubraniami utkanymi ze skóry i ciała.",
"13345": "Szyld głosi „OSZAŁAMIAJĄCA WYPRZEDAŻ”. Nic z tego nie wygląda, by warto było wydać na to gałki oczne.",
"13346": "Jest napisane [Origami CollectioN ° 92, 1 of 5].",
"13347": "Eksponat w kształcie klubka splecionych ze sobą kończyn.",
"13348": "Cała kreacja mieści się zgrabnie w polu widzenia.",
"13349": "Mannequiny ma się wyprowadzać na wyjście, nie mnie!",
"13350": "Przestańcie! Boli!",
"13351": "Ała...! To był wypadek, prawda?",
"13352": "Czy zrobiłem coś złego? Błagam, przepraszam. Nie krzywdźcie mnie!",
"13353": "...! Czy to klienci, czy bluźniercy?!",
"13354": "Przybyliście zabić mnie i zdrapać Złotą Żywicę z mego ciała?!",
"13355": "Cóż jest nie tak? Czyż moja labelka wam nie przypada do gustu?",
"13356": "Barwienie ubrań krwią? Dość zdemodowana moda, by ją pielęgnować, nieprawdaż? Jaka tandeta.",
"13357": "<... Diabli, dosięgło nas, gdy byliśmy roztargnieni.>",
"13358": "Niemniej był dość powolny. I nawet nie taki silny.",
"13359": "Spróbujmy. Meursault nie będzie miał trudności z walką z nim, o ile nie straci czujności.",
"13361": "<Już <i>znam</i> jego schematy...>",
"13362": "<... Przepraszam. Moje rozkazy przyszły za późno. Wszystko okej, Meursault?>",
"13363": "To coś naprawdę <i>pędzi</i>, co? Aż z drugiego końca... Jak się przed tym w ogóle uchylić...?",
"13364": "<Gdy usłyszysz dźwięk, po prostu przesuń się w lewo lub w prawo, prostopadle do źródła.>",
"13365": "<Nie powinno być trudno ich uchylić. Można też po prostu zabić to, zanim zdąży ruszyć.>",
"13366": "Po raz trzeci patrzę, jak tamta kobieta zbliża się do nas tak samo, jak ostatnim razem.",
"13367": "Och, ale ślicznie!",
"13368": "Co, w końcu łaskawa zechce mnie odprowadzić do toalety?",
"13369": "<... Wchodzi Kromer.>",
"13370": "Szukasz czegoś, Dante? Możemy już zacząć szukać Meursaulta. Nie trzeba—",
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
print(f"parts_86.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
