# -*- coding: utf-8 -*-
# fala4 parts_111: RPGSystem 137 seq (16731–16870) — Buffet ogłasza ucztę (#cf0000),
# Głos Boga młotu (#7d7d7d), Alterationist pokoleń, historia domu towarowego [Złota
# Gałąź/Epoki/Upadek Olbrzyma], aforyzmy [Błąkający się/Zakotwiczeni/Przypięci],
# powrót do restauracji (Wriggley = encja rodzicielska Złotego Kokonu).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_111.json"
LO, HI = 16731, 16870

RAW = {
"16731": "Twarz Gregora sztywna przez moment, jakby złe wspomnienie wynurzyło się...",
"16732": "Wtedy potrząsnął głową i wrócił do swojego zwykłego spokoju.",
"16733": "No fajnie... Siedzimy głęboko w tym interesie opieki zastępczej, co?",
"16734": "Jeśli nikt nie zostanie, by chronić śpiące dziecię... ono na pewno ucierpi.",
"16735": "No, Pwie doprowadziło nas aż na piąte piętro. Nie wypadałoby teraz przymknąć na to oka.",
"16736": "Wkrótce, wici z ustami na swoich końcach nagle wybuchły z kokonu, szybko pożerając jedzenie ustawione na stole.",
"16737": "Zdają się... zaspokajać głód.",
"16738": "<... Noiry wkrótce na nas spadną.>",
"16739": "Wkrótce, miękki rytm śpiącego oddechu wypełnił powietrze, a karmazynowe fałdy zaczęły dziko wiązać się wokół Pwie.",
"16740": "... Potężne trzęsienie zbliża się zza naszych pleców... i to zawodzenie też.",
"16741": "To trzęsienie...",
"16742": "Kierowniku. Zdaje się, że „istota dawno minionych czasów...” będzie tu wkrótce.",
"16744": "W przybliżeniu 3 sekundy.",
"16746": "Gwoooooorgh!!!!",
"16747": "Musimy najpierw zająć się istotą dawno minionych czasów w pogoni, Kierowniku.",
"16748": "<color=#7d7d7d>Nieodziani, którzy ośmielają się stać bez strachu przed spojrzeniem... zasiały klęskę zrodzoną z chciwości.\\nPosłuchajcie mnie, moje dzieci! Moją boską władzą banuję przeszkodę czasu na wasze wstawanie! Teraz zlejcie na Adwersarza to, co mu się należy.</color>",
"16749": "Zaraz. To ogłoszenie przed chwilą... Czy tylko mnie dzwonią dzwonki alarmowe?",
"16750": "... Mądrze będzie natychmiast przygotować się do bitwy.",
"16752": "Tam! Widzę obcych!",
"16753": "<Meursault. Nie przestawaj—dalej naprzód.>",
"16754": "... Zrozumiałem, Kierowniku.",
"16755": "<... Będziemy musieli chronić kokon.>",
"16756": "Potworność, którą osłaniacie... przypadnie jej pewnego dnia pożreć ten dom towarowy aż do samych kości.",
"16757": "Przepowiedziano to już... 'tis przyszłość tak utwierdzona jak fatum.",
"16758": "Czy nie wiecie, że sama istota tego stworzenia leży w fałszu? Dajcie mi drogę, a wina nie będzie złożona u waszych stóp.",
"16759": "... Mojym okom, Pwie jest jedynie dziecięciem pełnym pytań, uwięzionym między naturą a wolą.",
"16760": "I... czy nie uczyniliśmy przyrzeczenia? Przyrzeczenia spotkać ich znowu w czasie ich przebudzenia.",
"16761": "No, uczyniliśmy. Dlatego nie wyrzuca się przyrzeczeń lekko...",
"16762": "W swojej głupocie, zostałeś zaoczarowany przez to profaniczne stworzenie.",
"16763": "<Jeśli ona mówi prawdę, wtedy Grand Magasin Sisyphe będzie wyczerpane... i skończymy na tym samym końcu znowu.>",
"16764": "<Co znaczy... wszystko, co zrobiliśmy, będzie zrobione na darmo.>",
"16765": "<... Nawet tak, i... nie potrafię wyjaśnić czemu, ale ja... chcę chronić Pwie.>",
"16766": "<Bo teraz... moje trzewia, moje serce—wciąż każą mi to robić.>",
"16767": "Niosąca młot rzuciła się na nas z pełną prędkością, jej płonące halo parzące nasze oczy.",
"16768": "I w tej samej chwili, pytanie wzniosło się do moich przysłowiowych ust.",
"16769": "<Meursault?>",
"16770": "<Czy ja... czy my będziemy żałować tego wyboru?>",
"16771": "Tak. Jest wysokie prawdopodobieństwo, że będziemy.",
"16772": "Jednakże... ważna rzecz jest—",
"16773": "Grzmotne uderzenie utopiło resztę odpowiedzi Meursaulta.",
"16774": "... Obcy. Wy Źródła, których kroki nie skrępowane piętrami... Wy, których kroki wciąż wskazują w górę.",
"16775": "Słowo o was doszło do mnie dawno przed waszymi stopami.",
"16776": "Słyszałem, że wyście rąbali Alterationista obecnego pokolenia, któremu powierzyłem tkanie mojej tkaniny.",
"16777": "Alterationista poprzedniego pokolenia, czyje ręce stworzyły ten pancerz, wyruszył dawno temu na przedsięwzięcie wybiegu... A więc muszę znosić tkanie tkanin, które wyrastają z krain poniżej.",
"16778": "No to w takim razie... Słyszałem wersję zgrubną z powrotem w toalecie, ale w zasadzie odgrywaliśmy opiekuna dla tego P—hm, dzieciaka Pwie aż tu. Zgrubnie tak, nie?",
"16779": "<Zgrubnie tak.>",
"16780": "Prowadzić zgubione dziecię jego drogą... było uczynkiem łaskawym. Domy towarowe to, po wszystkim, miejsca najodpowiedniejsze do połykania czyjejś orientacji...",
"16781": "Ten korytarz jest jednak cholernie długi... Wygląda na to, że przed nami jeszcze wędrówka.",
"16782": "<color=#cf0000>Słuchajcie mnie, wszyscy, którzy mieszkacie wewnątrz Grand Magasin.</color>",
"16783": "<color=#cf0000>Nareszcie, Buffet jest podany. Niech nikt spośród was nigdy więcej nie drapie pustego talerza...</color>",
"16784": "<color=#cf0000>... a my—ja—będę pożerać ten dom towarowy od fundamentu po wierzchołek.</color>",
"16785": "<color=#cf0000>Nie czekajcie dłużej. Nie płaczcie dłużej. Pożądajcie... nie dłużej.</color>",
"16786": "<color=#cf0000>Rwijcie i żujcie. Nie zostawiajcie ani okrasy przed waszymi oczami.</color>",
"16787": "<color=#cf0000>Chodźcie, dołączcie do mnie na piątym piętrze. Drzwi będą otwarte dla wszystkich. Pożyjmy każdego przysmaku, który trzymali poza naszym zasięgiem.</color>",
"16788": "<color=#cf0000>Niech uczta się zacznie!</color>",
"16789": "<color=#cf0000>Le Noir, Le Kaki, Le Rouge. Marności Hali Piękności, marmurowe deco Luxury Hall, trąby Public Address Room i limelighty Hali Mebli. Boucher z Sali Jedzenia i kropelki ropę z Farbiarni. Rzeczy osiadłe na brzegu Shore'u, porzucone skóry, i Złota Skóra upchana w każdą szczelinę ściany...</color>",
"16790": "<color=#cf0000>Niech wszystko to będzie złożone na moim stole. Pożyjmy i wypijmy razem.</color>",
"16791": "... Nie czujecie już potrzeby, by iść naprzód?",
"16793": "Wszystko może być wypełnione tutaj. Możemy jeść, gdy jesteśmy głodni, i pić, gdy nasze gardła płoną pragnieniem.",
"16794": "A z czasem... wypełnimy się do punktu, w którym nie zostanie miejsce na życzenie, by iść naprzód.",
"16795": "Przeszukaliśmy każdy zasięg rozległego blatu, lecz nie znaleźliśmy drogi na szóste piętro.",
"16796": "Nie mając dokąd pójść, usiedliśmy z boku i oglądaliśmy, jak Buffet ucztuje.",
"16797": "*crunch*",
"16798": "Pierwszą rzeczą, którą Buffet połknął, była pojedyncza kromka chleba z czekającego talerza.",
"16799": "Potem przyszedł stek śliski od spływającego soku...",
"16800": "Wtedy ogromne ciasto, dekorowane nienaganną troską, zniknęło w ustach Buffet, nie zostawiając ani okruchu.",
"16801": "Po tym... stało się niemożliwe powiedzieć, co Buffet żuł, mówiąc już o tym, co Buffet zdecydował być jedzeniem.",
"16802": "Talerze. Łyżki i noże. Obrus... wszystko, bez rozróżnienia, znika w żarłocznym ustach Buffet.",
"16803": "Dłonie Buffet zamykają się na następną rzecz, zanim skończą połykać cokolwiek było w ich ustach przed chwilą...",
"16804": "... jakby nawet krótka pauza wymagana, by cieszyć się smakiem i gustom, była luksusem, na który ich głód nie mógł sobie pozwolić.",
"16805": "Jest duża plaza, tak rozległa, że jej krawędzie ledwo dają się pojąć. Na środku plazy stoi wysoki budynek, a u jego podstawy ludzie chodzą w zajętych krokach.",
"16806": "Słaby promień światła migocze przez mrok dusznie wąskiego tunelu. Mounds puszek siedzą wzdłuż ścian, konstrykując już ciasną halę.\\nLudzie czołgają się przez przejście bardziej podobne do jaskiniowej przestrzeni czołgania.",
"16807": "Ludzie krzyczą i wrzeszczą na siebie. Trudno rozróżnić, o co wykrzykują, ale... widok przypomina proces.",
"16808": "Trup Rouge'a. Jego niegdyś spęczniały strój zwisał, przygnieciony krwią go nasączającą.",
"16809": "Światło kaskaduje do środka przez wysokie okno.",
"16810": "Ławice ryb pływają łagodnie przez wodę za szklanym oknem.\\nDuży tłum przechodzi między szklanymi ścianami, eksplorując życie wodne.",
"16811": "[Gwóźdź i Młot]",
"16812": "[Gwóźdź, Młotowany]",
"16813": "[Festiwal]",
"16814": "[Zapomnienie i Głód]",
"16815": "[Dym i Wojna]",
"16816": "[Paradoksalna Obfitość]",
"16817": "[Epoka Barbarzyństwa]",
"16818": "[Opróżniony Umysł do Uważania]",
"16819": "[Drzewo, Wąż i Owoc]",
"16820": "[Olbrzymowie]",
"16821": "[Wieża]",
"16822": "[Szubienica]",
"16823": "[Czarny i Czerwony, Czerwony i Czarny]",
"16824": "[Epoka Oświecenia]",
"16825": "[Upadek Olbrzyma]",
"16826": "[Wielkie Pęknięcie]",
"16827": "[Epoka Odcięcia]",
"16828": "[Złota Gałąź]",
"16829": "<... To zdaje się być historia tego domu towarowego.>",
"16830": "Nie widać niczego.",
"16831": "Po przytwierdzeniu tego w moim spojrzeniu na chwilę, wzory zaczynają tańczyć i falować.",
"16832": "<... To jest...?>",
"16833": "Rzeczy, które nie powinny być widoczne, zaczynają się odsłaniać.",
"16834": "Rozmazany kształt da się widzieć.",
"16835": "[Ci, Którzy Upadają]",
"16836": "[To, co niegdyś wzniosło się wysoko, skazane jest na zatonięcie.]",
"16837": "[Najgłębszy basen ekstrawaganckiego domu towarowego. Odrażające, śmierdzące osady.]",
"16838": "[Choć nić kłębka była śledzona do wyjścia, jedynie odcięta końcówka sznurka czekała na końcu.]",
"16839": "[Niezdolne wstać, niezdolne się wycofać, bez końca owijające nici.]",
"16840": "[Jedna dłoń kołysze spęczniały brzuch; druga, głodujący umysł.]",
"16841": "[Smak raz osiągnięty, lecz już nigdy nie do znalezienia.]",
"16842": "[To, co ulotne i przemijające, są rzeczami kruchymi.]",
"16843": "[W zblakłym kącie, czekając na moment powrotu.]",
"16844": "[Władza podąża za ściśnięciem równą miarą.]",
"16845": "[Im bardziej spojrzenie pląta, tym bardziej oni podążają wzdłuż.]",
"16846": "[Każdy potrzebuje wiary.]",
"16847": "[Poczucie grozy bywa zarezerwowane dla tych, którzy są martwi, a żywi.]",
"16848": "[Nikt nie szydzić będzie z tych, którzy runęli.]",
"16849": "[Przynajmniej, decyzja o upadku była ich.]",
"16850": "[Choć jedna dłoń może kołysać głodujący brzuch, umysł rozkwita.]",
"16851": "[Głód nie jest wypełniany; to jest to, co się wyszukuje, by wypełnić.]",
"16852": "[Przybijanie siebie gwózdem z każdym krokiem.]",
"16853": "[Na końcu pielgrzymki, pozostaje jedynie ten, kto był przybity gwoździami tłumu.]",
"16854": "[Po co się wspina?]",
"16855": "[Wiedząc, że czeka jedynie wyznaczony zstęp.]",
"16856": "Diakon, który niegdyś przekazywał słowa Boga, porzucił odpowiedzialność.",
"16857": "[Błąkający się. Pozwalają, by niesły ich prądy nurtu.]",
"16858": "[Zakotwiczeni. Przypięli się czarną tkaniną.]",
"16859": "[Przypięci. Przypięli to, co wewnątrz, na zewnątrz, tym samym przypinając swoje zewnętrzne wyglądy.]",
"16860": "... Pwie jest samo.",
"16861": "Musimy wrócić do restauracji tak szybko, jak stopy zaniosą nas, Kierowniku.",
"16862": "<To przyszło za nami. To... przyszło za Pwie, mówiąc precyzyjnie.>",
"16863": "To musi być encja rodzicielska Złotego Kokonu—Wriggley, wg naszej nominacji.",
"16864": "<Pamiętam... Przyszło za nami, śledząc swoje „pofukiwanie”.>",
"16865": "<Na razie skupmy się tylko na tym, jak możemy je pokonać.>",
"16866": "<Pwie na nas czeka.>",
"16867": "Mm... Jego forma zniknęła bez śladu w ciemności, jego obecność w przeszłości i teraźniejszości nigdzie nie do znalezienia...",
"16868": "Tak, a potem wypukło się znowu prosto w istnienie. A na dodatek było trudno trafić w jedyną osiągalną część jego ciała—tę ogonopodobną rzecz.",
"16869": "Ciemność nie jest tak znaczącym odstraszaczem. Pozostańcie spokojni, a wymanewrujemy ją.",
"16870": "<... Dobrze. Weźmy to na chłodną głowę.>",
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
print(f"parts_111.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
