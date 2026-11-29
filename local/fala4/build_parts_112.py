# -*- coding: utf-8 -*-
# fala4 parts_112: RPGSystem 138 seq (16871–17010) — Carmen (głos słońca #E1B643) „Meur”;
# Buffet=Pwie przymierze i pytanie o pustkę; Olbrzym-kucharz w restauracji: Noir'y/Rouge'y/
# Kaki/Néanty, Kapelan (Chaplain), Strażnik (Warden), Zegarogłowy, nadgodziny Olbrzymów.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_112.json"
LO, HI = 16871, 17010

RAW = {
"16871": "<color=#E1B643>Zgadza się, Meur.</color>",
"16872": "<color=#E1B643>... Nic z tego nie znaczy niczego w obliczu śmierci.</color>",
"16873": "<color=#E1B643>To samo czeka tamto dziecię.</color>",
"16874": "<color=#E1B643>Wspomnienia dzielone z wami, oczekiwania, które Rouge'y na nich położyły, i instynktowny, nienasycony głód...</color>",
"16875": "<color=#E1B643>Buffet dźwiga całą tę udrękę. Ono nie zatrzyma się tym razem.</color>",
"16876": "<color=#E1B643>I ono musi to wiedzieć—że żeby cokolwiek istniało... ono samo musi najpierw istnieć.</color>",
"16877": "<Ten głos znowu...>",
"16878": "<color=#E1B643>Wiecie, czemu tak okrutnie jest zostać wniesionym w ten świat, nie mając w tym żadnego słowa?</color>",
"16879": "<color=#E1B643>Bo rodzimy się, by bać się śmierci... nawet gdy wybraliśmy umrzeć.</color>",
"16880": "<Czułem to od pierwszego piętra. Ten głos... on zbliża się.>",
"16881": "Bliżej... z każdym piętrem, na które wstępujemy?",
"16882": "<color=#E1B643>Wina poświęcenia dziecięcia.</color>",
"16883": "<color=#E1B643>Powołanie leczenia ludzkości.</color>",
"16884": "<color=#E1B643>Odpowiedzialność niechcenia zawieść kolegów.</color>",
"16885": "... Mógłbym was teraz śledzić, ale jest za późno. Ten głód by nie zniknął.",
"16886": "Ani nadzieje i oczekiwania Rouge'ów by nie zblakły.",
"16887": "Jeśli ten głód ma być ukojony... muszę pożreć wszystko tutaj. Nawet miejsce, którego szukacie wyżej, muszę pożreć.",
"16888": "Czemu nie pozostaniecie tu ze mną jeszcze raz, obcy?",
"16889": "<... Nie możemy.>",
"16890": "<Co znaczy... będziemy musieli podjąć... kolejny wybór, którego będziemy żałować.>",
"16891": "... Przejdziemy na następne piętro, Buffet.",
"16892": "Więc wybieracie w końcu mnie nie śledzić, obcy...",
"16893": "... Ja was pamiętam. Tych, którzy nazwali mnie Pwie.",
"16894": "Lecz były czasy, gdy zapominaliście ten fakt.",
"16895": "Gdy nauczyliście się czegoś nowego.",
"16896": "Gdy byliście z Wriggleyem.",
"16897": "Gdy graliście gry.",
"16898": "Te krótkie momenty pozwalały wam zapomnieć bólu.",
"16899": "Tak. Pamiętałem.",
"16900": "Wasze słowa przywracają inną żywą pamięć. Tę, której nie wspomnieliście.",
"16901": "Gdy was śledziłem, czasem odwracaliście się, by na mnie spojrzeć. A gdy nasze oczy się spotkały...",
"16902": "Nie było bólu żadnego.",
"16903": "I on, który nigdy nie kłamał—Meursault.",
"16904": "Sprawiło mi to... wielką radość. Enjoyowałem naszą przygodę tak bardzo, że zapomniałem nawet swojego głodu.",
"16905": "Buffet przestało atakować.",
"16906": "Pwie. Nie mamy ochoty brać broni przeciwko tobie.",
"16907": "... Ale nie będzie nam dane innego wyjścia.",
"16908": "Wszyscy, którzy twierdzą, że są moimi wyznawcami, proszą mnie o rzeczy, lecz żaden nie zaoferował odpowiedzi.",
"16909": "Wy, natomiast... Możecie zdołać odpowiedzieć. Moje pytania były bez końca, ale wy nigdy nie zawiedliście mówiąc mi, co wiedzieliście, dokładnie tak, jak wiedzieliście.",
"16910": "Meursault... Czemu... jestem zawsze tak pusty? Jem i jem w tej restauracji i wypełniam siebie, a wciąż...",
"16911": "Nie pragnąłem niczego z tego. Nie chciałem niczego z tego.",
"16912": "To czemu muszę znosić... ten miażdżący głód?",
"16913": "Boś się takim narodził.",
"16914": "Rozumiem...",
"16915": "Ahh... Jak... ekscytująco...",
"16916": "Nie czuję...",
"16917": "... już tak głodu...",
"16918": "Eskalator prowadzący na górę nie działa. On pewnie nie zadziała, dopóki nie zajmiemy się tym, co na stole jadalnym.",
"16919": "Straszny hałas, który ścigał nas przez chwilę, w końcu zatrzymał się.",
"16920": "Jesteśmy na piątym piętrze znowu.",
"16921": "<Jesteśmy... w końcu tu.>",
"16922": "Hm... Niezupełnie ta reunia, którą miałem na myśli...",
"16923": "Zdaje się, nasze przybycie zostało... niezauważone. Uczta trwa nadal, bez ani pauzy, by oznaczyć naszą obecność.",
"16924": "Teraz, gdy zerwaliśmy się z losu i z wyznaczonego końca, Grzesznicy odzyskali swoje wspomnienia w tym miejscu. Gregor i Yi Sang spoglądają smutno na widok przed nami.",
"16925": "Na końcu zmartwionego spojrzenia Gregora i Yi Sanga była istota, którą niegdyś zowialiśmy Pwie—albo „Buffet”, jak ujawnili swoje imię. Istota, która pożarła cały dom towarowy w poprzedniej pętli.",
"16926": "<Wygląda, że Rouge'y wygrały, podczas gdy Kapelan miał nas uwięzionych.>",
"16927": "<Jeśli Kapelan rzeczywiście jest Głosem dla Noirów... Jego nieobecność musiała rzucić Noirów w chaos i ułatwić sprawę Rouge'om.>",
"16928": "Z zasadami Grand Magasin złamanymi, Pwie doszło na piąte piętro i zjadło wszystko w zasięgu oka, tak jak przedtem.",
"16929": "Lecz w przeciwieństwie do figury, którą widzieliśmy w tamtym wcześniejszym końcu...",
"16930": "Oni nie urobili się spuchnięci jak królowa termitów. Zamiast tego, ich obecność czuła się jeszcze bardziej imponująca, jakby doszli w pełni do siebie.",
"16931": "Obcy, a jednak... znajomi. Twarze z mojej pamięci...",
"16932": "Pwie powoli odwróciło się, by na nas spojrzeć.",
"16933": "... To nie jest moje imię.",
"16934": "Jestem Buffet, nowym Głosem Le Rouge...",
"16936": "Jakkolwiek... ty byłeś Pwie dla nas.",
"16937": "Pwie powoli odłożyło jedzenie w swoich dłoniach, jakby słowa Meursaulta poruszyły w nim zainteresowanie.",
"16938": "... Nie wygląda, jakby pamiętali nas, co nie?",
"16939": "<Wtedy, Pwie pamiętało, co stało się przed Liquidacją—gdy Noiry wzięli górną rękę. Co znaczy, że oni powinni nas wciąż pamiętać...>",
"16940": "W przeciwieństwie do nas, oni mogli musieli być świadkami każdej minuty, każdej sekundy, która minęła w tym interwale. Może te wspomnienia zostały odtedy oddane zapomnieniu... albo może uczucia niegdyś związane z nimi po prostu zblakły z koloru.",
"16941": "Pwie... nie, Buffet. Musimy przejść.",
"16942": "Nie możecie. To jest miejsce ucztowania.",
"16943": "Musicie pozostać... aż wszystko zostanie skonsumowane.",
"16944": "Nie możemy. Musimy opuścić to miejsce.",
"16945": "... Wtedy nie mam innego wyjścia, niż skonsumować was.",
"16946": "Nie musicie być głodnymi... już nigdy.",
"16947": "<... Co to jest?>",
"16948": "Asortyment dań jest złożony na stole, który jest przykryty białym obrusem.",
"16949": "To pełne menu. Bon appétit!",
"16950": "Powodem, dla którego te rzeczy nigdy nie zdołały minąć piątego piętra...",
"16951": "... było to, że nie chciały strzec swoich manier w Restauracji Grand Magasin Sisyphe.",
"16952": "Wiecie, że restauracje wymagają cywilizowanego jedzenia, tak? Używać właściwego przyboru, robić minki i tak dalej. Jeść, nie <i>konsumować</i> jak jakiś wygłodzony troglodyta.",
"16953": "Czego nie robić podczas jedzenia... Zobaczmy: nie wiedzieć, czym jest następne danie, nie chcieć czekać, wciskać następny gryz, zanim zdołaliście należycie posmakować ostatniego kęsu... Nie, to nie jest sposób jedzenia!",
"16954": "Musieliście tu, w Grand Magasin, spotkać ludzi ze wszelkiego sortu pragnieniami.",
"16955": "Noiry chcą zachować dom towarowy. A Rouge'owie, oczywiście, chcą go wykrwawić do wyczerpania. Są Kaki, niezainteresowani niczym, tylko konsumowaniem więcej ubrań. Następnie, dla dobroci miary, Néanty, które ukrywają się, by opalać się w świetle słonecznym.",
"16956": "Noiry powiedzieli wam o wartościach, które próbowali chronić.",
"16957": "A wy przynieśliście im piękne wieści—że Głos Rouge'a został uciszony na dobre.",
"16958": "Co do jednego z was będącego winnym tamtego potwornego mordu... zachowajmy to naszą małą tajemnicą, co?",
"16959": "Tak czy siak, to dało Rouge'om wielkie ostrzeżenie niebezpieczeństwa, więc oni wszyscy „spiskowali” przez długi czas. Plan był rodzic nowy Głos, uformowany ich własnymi rękami. Oni po prostu nie mogą znosić istnienia bez jednego, po wszystkim.",
"16960": "Noiry użyli was, by zmiażdżyć ten mały plan pod stopą.",
"16961": "Kołyska nadziei Rouge'a została porwana, a to, co tam pełzało, wróciło do snu znowu, zanim mogło nauczyć się wypowiedzieć porządne słowo.",
"16962": "Tak Noiry wniesli wieczność, którą tak pragnęli, do tego domu towarowego. Doskonała bezruch—z niczym, co nigdy się nie zmienia, niczym, co się nie rodzi.",
"16963": "Tak jak ta zupa. Powoli stygnąca i na wieki krzepnąca, aż stanie się stałą masą.",
"16965": "Kolejne danie zostało złożone przed nami.",
"16966": "No, na początek: zupa. Bez miażdżenia musiała się dusić dość długo, by wszystko wewnątrz rozpuściło się razem w coś cudownie gęstego i treściwego. Powierzchnia wygląda nienagannie i gładko, ale zamieszajcie łyżeczką trochę, a wszystko, co leżało na dnie, wróci wirując na wierzch.",
"16967": "To, co stało się w następstwie, było tym, że Grand Magasin zostało przywrócone do początku, a wy także, zmuszeni zacząć od nowa od pierwszego piętra. A jeśli mam ryzykować zgadywanie, co twój głupi Zegarogłowy musiał mieć na myśli...",
"16968": "... On prawdopodobnie myślał, że inny wybór przyniesie inny wynik.",
"16969": "Więc tym razem rzuciliście swe losy z Rouge'ami. Spełniliście ich życzenie. Pomogliście wnieść stworzenie, którego tak rozpaczliwie chcieli, do ich świata.",
"16970": "I zostawiliście to na tym? Oczywiście, że nie. Daliście tej rzeczy imię. Obuliście jej stopy i ubraliście jej plecy. Nawet odprowadziliście ją bezpiecznie na piąte piętro.",
"16971": "Dzięki wam... ona w końcu zasłużyła sobie na miejsce, by tu być—restaurację piątego piętra.",
"16972": "Och, ale na co kładliście nadzieję po raz drugi było niczym więcej niż Rouge'em na końcu. Encją chcącą skonsumować Grand Magasin do punktu wyczerpania.",
"16973": "Ono zjadło wszystko. Zostawiło dom towarowy obdarty do kości... tylko po to, by przekonać się, że jego głód nigdy nie będzie nasatolony.",
"16974": "No dobrze, wtedy...",
"16975": "Przystawka.",
"16976": "To nie jest, btw, po to, by wypełnić wasze żołądki. To okrasy jedzenia podany, by przypomnieć klientom dokładnie, jak głodni są.",
"16977": "Grand Magasin, niestety dla was, zdecydowało przeprowadzić kolejną Liquidację.",
"16978": "Tymczasem, bardzo, veeeery długi czas minął w systemie Grand Magasin...",
"16979": "Głos Le Noir ucichł w tym czasie, a Le Rouge odniósł zwycięstwo. Ich stworzenie... osiadło na piątym piętrze, podążając za instynktami tak jak przedtem.",
"16980": "Sztuczne czy nie, ono wciąż było bogiem wewnątrz tego systemu. Zdaje się, użyło swoich wspomnień z wami, by przejąć dom towarowy trochę sprytniej. Nawet oszczędziło sobie ten paskudny, spuchnięty końcowy kształt czy co to jest.",
"16981": "Haha! I tu jest zabawna część: następnym przyszliście wy i ugasiłeś jego życie znowu, tak jak zrobiliście to pierwszym razem! Co za długa, klejąca się ścieżka do przejścia. Zgadzacie się?",
"16982": "I w waszej nieskończonej mądrości, która prowadziła was do wbicia tego nieludzkiego protezu w swój kręgosłup, zdołaliście rozgryźć... dokładnie nic!",
"16983": "Wielkim pytaniem było: jeśli ani Le Noir, ani Le Rouge nie były odpowiedzią, to co dokładnie mieliście zmienić, i jak?",
"16984": "Będąc miłosiernym Olbrzymem, nie mogłem stać i patrzeć na waszą głupotę dłużej. Więc dałem wam podpowiedź.",
"16985": "Zabić... fellow Olbrzyma.",
"16986": "Hej, to jest way za surowe, nie myślicie? To nie tak, jakby ten świat... rzeczywiście istniał.",
"16987": "W przeciwieństwie do klientów, gdy awatar Olbrzyma umiera tutaj, wszystko, co robi, to kładzie małe naprężenie na nas w prawdziwym świecie.",
"16988": "No, kto by dobrowolnie składał karty przy robocie, która nawet nie gwarantuje pracownikom życia do wybijania kart, co...? To zresztą tylko żart z nutką czarnego humoru. Na wypadek, gdybyście, głuipy, wzięli go na serio.",
"16989": "Poza tym... Nie wiedziałem, że Kapelan pchnie się tak daleko. Wzorowy pracownik N Corp., ten. Naprawdę.",
"16990": "Tak czy siak, na końcu... w końcu zdołaliście pozbyć się Strażnika i odkuć Grand Magasin od jego zasad.",
"16991": "I to zostawia nas z...",
"16992": "Mały talerzyk został złożony na stole.",
"16993": "Czas na danie główne, oczywiście! Nie trzeba go przystrajać wszystkimi dodatkami.",
"16994": "To danie, które gotuje się najdłużej. Highlight pełnego menu.",
"16995": "Deser. Finał posiłku. Jego pełny punkt.",
"16996": "Oszczędzili mi wielką część nogostępu, dam im to.",
"16997": "Olbrzymowie... to wszyscy ludzie, którzy boją się świata.",
"16998": "Wy musicie być tacy sami.",
"16999": "Dokładnie tak. Przerażony do wariatki każdy pojedynczy dzień—nawet teraz. Słyszycie to? Widzicie moje biedne serce drżące?",
"17000": "Wiecie, że pamięć pełnego menu zawsze zdefiniowana jest przez kończące danie, tak?",
"17001": "Wy... jesteście Olbrzymem, który jest zobowiązany administrować ten dom towarowy wiernie.",
"17002": "Czemu pomagacie nam dosięgnąć najwyższego piętra?",
"17003": "Macie rację. Jestem Olbrzymem. Najciężej pracującym Olbrzymem, jakie to miejsce kiedykolwiek miało, owszem.",
"17004": "Praktycznie <i>mieszkałem</i> na tych piętrach, podczas gdy pozostała trójka siedziała w swoich pokojach kurczowo trzymając mikrofony. Nikt inny nie odrobił więcej nadgodzin niż ja. No, nadgodzin bezpłatnych... to znaczy.",
"17005": "Wy Olbrzymie musimy trzymać Grand Magasin razem... co czyni trudnym sprawianie sobie bezpośrednich krzywd. Wszyscy trzymamy na siebie oko.",
"17006": "Więc czego potrzebowałem... była zmienna ze świata zewnętrznego. Nie przeszkadza mi grać przyjaciela czy kucharza, jak okazja wymaga, dopóki nasze cele się zgrają. Jestem człowiek towarzyski.",
"17007": "Wy nie jesteście inni. Nie dostaliście się tutaj całkiem na własną rękę, co? I z pewnością nie drogą „normalną”.",
"17008": "Całkiem kilku innych wzięło w was interes, wiecie. Tamten w toalecie, na początek.",
"17009": "Meursault skończył posiłek.",
"17010": "Gdy położył przybory, droga na szóste piętro otworzyła się przez przestrzeń, która była blokująca naszą drogę.",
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
print(f"parts_112.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
