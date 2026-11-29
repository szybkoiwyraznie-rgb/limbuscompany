# -*- coding: utf-8 -*-
# fala4 parts_129: RPGSystem 138 seq (19251–19390) — B3 finał route-c2: Konserwowe
# Doświadczenie w Cinéma Sisyphe (para: J = czerwony płaszcz/zegarowa głowa w ogniu
# — „ja” w lustrze — i Gwiazda/niewiasta), nicość/obcość, prawdziwy zachód słońca;
# Gwiazda: szal→słoneczne miejsce; walka z Dozorcą (świeca); floor-3 głosy
# (#cf0000 czerwony: Pożądaj/Desideruj; #7d7d7d Głos archaiczny: przykazania);
# hill: Głaz/Sisyphe (Ayin=„narzędzia”/Ubrania; Carmen: wierzyłam; Gwiazda: Pff,
# modelki; Jeanne: herbata/głaz; Głos: los grzesznika), Meur EN 1:1.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_129.json"
LO, HI = 19251, 19390

RAW = {
"19251": "Przesadzona chwała Outis nie sprawia, że czuję się tak niekomfortowo, jak kiedyś, na początku naszej podróży.",
"19252": "Ech, jestem cały obolały... Nie mam już ani grama sił.",
"19253": "Odpoczniemy sobie, jak stąd wyjdziemy. Sam przeszedłeś przez piekło i z powrotem, co nie? Zasłużyłeś na ten odpoczynek, Szefie kolego.",
"19254": "Pożaliłem się z Gregorem na korporację.",
"19255": "Teraz możemy wstępować.",
"19256": "Meursault jest równie niewzruszony jak zawsze.",
"19257": "... Nie sądzę, byśmy kiedykolwiek mieli się dowiedzieć, co jest za tymi drzwiami Źródła.",
"19258": "Czerwony płaszcz. Zegarowa głowa w ogniu.",
"19259": "To „ja” w lustrze.",
"19260": "Ich styl nie przypomina stylu Le Rouge, ani stylu Le Noir.",
"19261": "... Czemu ten Mannequin nas gonił?",
"19262": "Dzieci w parku jadły Konserwowe Doświadczenia puszczania kaczuszek. Oglądaliśmy je w milczeniu.",
"19263": "Z tobą... Nie musiałem się starać wyjaśniać. Nie musiałem torturować siebie, próbując wymyślić usprawiedliwienia dla całej tej...",
"19264": "obrzydliwości i bezduszności.",
"19265": "... Ta więź to jest to, co naturalnie doprowadziło do uformowania naszej relacji.",
"19266": "Regularne randki. Akceptowanie, pragnienie siebie nawzajem.",
"19267": "Popatrz na naszą publiczność i zapytaj siebie: wśród tych, którzy słyszą tę rozmowę...",
"19268": "... ilu naprawdę rozumie nas?",
"19269": "Nikt. Ani jeden.",
"19270": "To ludzie, którzy zostali wrzuceni w świat, zanim deszcz gwoździ przypiął ich do tego, czym się stali. Nigdy nie zrozumieją naszego świata.",
"19271": "Dla innych malowaliśmy obraz romantycznej pary na uroczej, lecz typowej randce.",
"19272": "Lecz mimo pozorów wszystko, co czułem, to obcość. Bałem się nieznajomości, która mnie otaczała; byłem chory od strachu i mdłości.",
"19273": "W tamtej chwili... Czułem ten sam strach kwitnący w twoich oczach. A ty musiałaś czuć to samo w moich.",
"19274": "Wymieniałem słowa z wieloma, wieloma ludźmi w moim życiu. Lecz nie sądzę, bym przed tamtym momentem naprawdę z kimś rozmawiał.",
"19275": "Nie zdołam nie spoglądać ukośnie na to, co widzą ludzie, a oni z kolei nie zdołają widzieć, na co patrzę. Nie ma znaczenia, komu wyjaśnię tę mdłość—żaden z nich nie rozumie.",
"19276": "... Ja również nie znalazłam jeszcze stosownego słowa, by zdefiniować tę „nicość”, którą opisujesz. Wciąż go nie znalazłam.",
"19277": "Dlatego nasze rozmowy były krótkie. Nie było potrzeby rozwodzić się.",
"19278": "I podobało mi się to.",
"19279": "Konserwowe Doświadczenie dobiega końca, blaknąc z nieruchomego ekranu.",
"19280": "Ludzie, którzy skonsumowali to samo Konserwowe Doświadczenie, wstają z miejsc.",
"19281": "Niektórzy ożywieni rozmawiają o tym, co widzieli, inni zostają na miejscach, osłupieni i poruszeni. Są i tacy, którzy marudzą i zrzędzą na film, ewidentnie niegodny ich standardów.",
"19282": "Czy naprawdę dzieliliśmy to samo Konserwowe Doświadczenie? Czy przeszli oni przez to samo doświadczenie, co my?",
"19283": "Ogniwa za ogniwem za ogniwem pytań w końcu dobiegają końca. Wiem, nie rozglądając się, że tylko Jeanne i ja pozostaliśmy w teatrze.",
"19285": "To był piękny zachód słońca. Jaskrawoczerwony żar wypełnił mój wzrok swoim olśniewającym światłem.",
"19286": "Czułem morską bryzę i słone powietrze łaskoczące moją twarz. Ciepłe ziarna piasku przesuwające się pod moimi stopami.",
"19287": "Lecz... to wszystko było fałszywe. Po prostu siedzieliśmy bezsłownie w tej ciemnej sali.",
"19288": "A jednak, ludzie zdają się i tak lubić całą tę fałszywkę.",
"19289": "Pewnie nazywając to, co nie jest wiatrem, „wiatrem”, i tamten fałszywy zachód słońca „zachodem słońca”—bez cienia wahania.",
"19290": "... Pomyśleć, że jesteśmy jedynymi dwiema osobami w całym kinie, które boją się tego wszystkiego...",
"19291": "Absurdalne, nieprawdaż?",
"19292": "... Może.",
"19293": "Kino.",
"19294": "„Cinéma Sisyphe”. Miłe miejsce. Ciemne, przytulne, a jednak wyrafinowane—tak jak ty.",
"19295": "No to, chcesz podzielić się swoimi myślami?",
"19296": "Gdy film się rozpoczyna, niezliczone tłumy wypełniające kino natychmiast stają się wobec mnie obojętne.",
"19297": "Urzekające momenty na ekranie chwytają ich spojrzenia, jak... łańcuchy.",
"19298": "... Jest cicho. A zatem odprężająco.",
"19299": "Kino było tego dnia zamknięte.",
"19300": "Nic nie mogło zaprzeczyć naszemu istnieniu.",
"19301": "Z planami wykolejonymi przez tę nieoczekiwaną zmienną, trafiliśmy na małe, sztuczne źródełko nieco z boku od śródmieścia.",
"19302": "Przytłoczeni żarem popołudniowego słońca, usiedliśmy na ławce twarzą do stawu...",
"19303": "... i, po jakimś czasie...",
"19304": "... bezsłownie oglądaliśmy wieczorne słońce tonące w horyzoncie.",
"19305": "Jego blednący żar był teraz czerwonym tleniem, łagodnym dla naszych oczu...",
"19306": "Gdy odpoczywaliśmy, nasz pot wysychał, a oddech się wyrównywał.",
"19307": "A w ciszy zrodzonej z tamtej chwili...",
"19308": "Ten <i>prawdziwy</i> zachód słońca, na który się natknęliśmy... nie ten, który skonsumowaliśmy z puszki...",
"19309": "... sposób, w jaki te umierające płomienie tleniały, gdy czule tonęły poza horyzontem, był tak...",
"19310": "... piękny, tak zapierający dech ponad słowami, że...",
"19311": "... pragnąłem uchwycić jego płomień i płonąć równie jasno.",
"19312": "Tam. Wtedy...",
"19313": "... wystarczy jedynie iść naprzód tą drogą.",
"19314": "Założcie to... i udźcie w słoneczne miejsce...",
"19315": "Niespokojne serce... jest okej...",
"19316": "Jeśli zatonicie dalej... Nie zdołacie wyjść na górę...",
"19317": "",
"19318": "Nie tego samego kalibru... nie zdoła dosięgnąć...",
"19319": "Haha...! Nie macie pojęcia, jak długo czekałem na tę chwilę, obcy!",
"19320": "Przyciągnijcie atak do świecy, a... No, powiem tak: pokochacie to, co nastąpi potem!",
"19321": "<color=#cf0000>Pożądaj. A według miary twojego pożądania, konsumuj wszystko.</color>",
"19322": "<color=#cf0000>Oblecz się w wszystko. Pożeraj bez powściągnięcia.</color>",
"19323": "<color=#cf0000>Desideruj. A według miary twojej desideracji, wyczerpuj wszystko.</color>",
"19324": "<color=#7d7d7d>Choć możesz nasycić siebie, nie będziesz. Choć możesz hołdować, będziesz się wstrzymywał.</color>",
"19325": "<color=#7d7d7d>Powstrzymywał będziesz się od nadmiaru. Przestrzegał będziesz przykazań porządku.</color>",
"19326": "<color=#7d7d7d>Nie będziesz się sprzeciwiał regułom. Każda chwila twego cierpienia jest wyryta i pamiętana przez samo Sisyphe.</color>",
"19327": "<color=#e1b643>W końcu go osiągnąłeś. Szczyt wzgórza.</color>",
"19328": "<color=#e1b643>Możesz już puścić.</color>",
"19329": "<color=#e1b643>Głaz stoczy się z powrotem. Lecz... to nie jest to, co się liczy, prawda?</color>",
"19330": "<color=#e1b643>Teraz chodź zobaczyć to dziecko. Chodź zobaczyć Grand Magasin... Chodź zobaczyć <i>mnie</i>.</color>",
"19331": "<color=#e1b643>Głaz stoczy się z powrotem, lecz to jest w porządku.</color>",
"19332": "<color=#cf0000>Rozpoczynanie po raz pierwszy i powracanie do punktu startu to całkiem różne rzeczy, Meursault.</color>",
"19333": "<color=#cf0000>Pierwsze razy są zawsze takie same—nie masz nic do stracenia, bo nie zdajesz sobie sprawy, co jest w grze. Lecz drugi raz od nowa, a potem następny... Wiesz, jak wysoko musisz znów pchnąć głaz.</color>",
"19334": "<color=#ffe066>Pff... Ups, nie śmiałam się z ciebie!</color>",
"19335": "<color=#ffe066>Albo może spodziewałeś się, że zaoferuję ci jakiś banał?</color>",
"19336": "<color=#ffe066>Faktycznie, oto co myślę. Czasem porażka to po prostu porażka. Nie każda klęska niesie ze sobą lekcję.</color>",
"19338": "<color=#7d7d7d>Czy gniewa cię to? Po to jest więzienie.</color>",
"19339": "<color=#7d7d7d>Pchnąć wciąż, wiedząc, że stoczy się z powrotem... Wierzyć, że tym razem dosięgniesz końca, tylko by tę pewność rozbito na kawałki. To jest twa kara.</color>",
"19340": "<color=#7d7d7d>Ta jest droga pokuty. Droga cierpienia... ułożona, by ukarać cię, Grzeszniku.</color>",
"19341": "<color=#e1b643>Chodź teraz mnie zobaczyć.</color>",
"19342": "<color=#ebcaa2>Chodź teraz mnie zobaczyć.</color>",
"19343": "<color=#7d7d7d>Chodź teraz mnie zobaczyć.</color>",
"19344": "<color=#ffe066>Chodź teraz mnie zobaczyć.</color>",
"19345": "<color=#cf0000>Chodź teraz mnie zobaczyć.</color>",
"19346": "Powinno ci być wolno być tym, kim jesteś.\nNiezwiązanym przez nikogo ani nic.",
"19347": "Jest rzeka, która płynie na samym dnie świata.",
"19348": "Jako istoty urodzone jako ludzie, nie zdołamy nie ulegać wpływowi snu ludzkości, który rzeka współdzieli.\nNie będę temu zaprzeczać. To tylko część bycia człowiekiem.",
"19349": "Lecz „kultura”—nabyta i nienaturalna, rzeczy określane przez innych... nie powinna definiować kształtu.",
"19350": "Chcę, byś był w pełni sobą, choćby przez moment. Szczerze mówiąc, chcę, by sama ludzkość zdołała tego doświadczyć.",
"19351": "Chcę dać tę sposobność, udzielić siły, by to osiągnąć.",
"19352": "Po latach za latach trudu i rozmyślań, mój młodszy osiągnął pewne oświecenie—a jego filozofia uformowała się z czasem tak, że odbiega od mojej.",
"19353": "Ayin ma wartości, w które kiedyś wierzyłam i które starałam się przekazać światu, a teraz stara się dać ludziom... „narzędzia”. Ubrania.",
"19354": "Lecz moja odpowiedź pozostaje ta sama.",
"19355": "„Ty” musi mieć wolno pozostać w pełni sobą.\nNie skrępowane przez nic.",
"19356": "<color=#ebcaa2>Dziękuję, że tak chętnie dołączyłeś do tej podróży.</color>",
"19357": "<color=#ffe066>Modelki. Stąpające po wybiegu.</color>",
"19358": "<color=#ffe066>Idą do końca, obracają się... i idą z powrotem. Dokładnie tam, gdzie zaczęły. Znów obrót, i znowu ruszają.</color>",
"19359": "<color=#ffe066>Hah! Brzmi znajomo? Wygląda raczej jak to, co ty robisz, nieprawdaż?</color>",
"19360": "<color=#ebcaa2>Jak trzymają się twoje ramiona, tak przy okazji? Chętnie zaparzyłabym ci herbatę... lecz może jednak nie. Przecież musiałbyś puścić tamten głaz, by trzymać filiżankę.</color>",
"19361": "<color=#ebcaa2>No... Przypuszczam, że chcesz zapytać: „Gdzie jesteśmy?”. To trudne miejsce do nazwania. Należy do <i>konceptu</i> szóstego piętra, lecz to też miejsce, gdzie wszystkie piętra, które przeszedłeś, płyną wstecz, mieszając się i mieląc w osad.</color>",
"19362": "<color=#ebcaa2>Niesprzedany towar, zapasy spoza sezonu, przeniesienia, zwroty, i rzeczy pomijane, aż nawet sklep zapomniał, że tam są. Te rozróżnienia nic tu nie znaczą, bo wszystko, co przeszedłeś do tej pory, zostało zmiażdżone i wymieszane w tej samej stercze pod twoimi stopami.</color>",
"19363": "<color=#ebcaa2>Warstwa dociśnięta na warstwę... dopóki wszystkie nie stały się tym twardym, śliskim wzgórzem.</color>",
"19364": "<color=#ebcaa2>Staraj się nie myśleć za wiele, cokolwiek akurat nadepniesz.</color>",
"19365": "<color=#cf0000>Twoje zadanie jest proste, Meursault. Pchnij głaz aż na sam szczyt.</color>",
"19366": "<color=#cf0000>Nie ma w tym sztuczki. Po prostu przyłóż trochę siły, trzymaj kurs, i pchnaj dalej.</color>",
"19367": "<color=#cf0000>Niektóre odcinki mogą być zbyt śliskie. Inne zbyt strome.</color>",
"19368": "<color=#cf0000>Ale <i>ty</i> zdołasz to zrobić, Meursault. Pamiętasz całe to szkolenie, które ci zafundowałem?</color>",
"19369": "<color=#ffe066>No, proszę, popatrz tylko na to.</color>",
"19370": "<color=#ebcaa2>Zatrzymanie się jest w porządku.</color>",
"19371": "<color=#ffe066>Och, nie możesz teraz przestać!</color>",
"19372": "<color=#7d7d7d>Nieść ciężar w pełni i nie robić nic poza wstępowaniem. To jest los grzesznika.</color>",
"19373": "<color=#cf0000>Szczyt nie jest tym, co się liczy, Meursault. Ważne jest to...</color>",
"19375": "<color=#e1b643>Ludzie lubią osądzać podróż po tym, dokąd cię zawiedzie.</color>",
"19376": "<color=#e1b643>Z drugiej strony... jemy, tylko by znów zgłodnieć.</color>",
"19377": "<color=#e1b643>Myjemy się, i znów stajemy się brudni.</color>",
"19378": "<color=#e1b643>Śpimy tylko, by znów być zmęczonymi. Każdy z nas wie, że to jest prawda. A jednak...</color>",
"19379": "<color=#e1b643>Wciąż przygotowujemy kolację, grzejemy wodę do kąpieli i gasimy światło, rzekając „śpij dobrze” i „dobranoc”.</color>",
"19380": "<color=#e1b643>Czemu zmuszasz się, by wspiąć się na to wzgórze, Meur?</color>",
"19381": "<color=#e1b643>Mogłeś owinąć się w te łańcuchy i znaleźć swój własny spokój.</color>",
"19382": "<color=#ebcaa2>Modelki nie zatrzymują się, gdy pokaz wybiegu się rozpocznie.</color>",
"19383": "<color=#ebcaa2>Zastanawiam się, czy to jest to, co czyni ich krok pięknym.</color>",
"19384": "<color=#ebcaa2>Czy może odwrotnie? Czy idą dalej, bo muszą wyglądać pięknie?</color>",
"19385": "<color=#cf0000>Stać się modelką było marzeniem każdego, kto żył w Grand Magasin Sisyphe.</color>",
"19386": "<color=#cf0000>To marzenie spełniane tylko przez noszenie drogich ubrań i bycie obiektem niezliczonych spojrzeń. Dlatego wszyscy byli tak rozpaczliwie pragnący wspiąć się choćby jedno piętro wyżej.</color>",
"19387": "<color=#ebcaa2>A jednak, po wspinaniu i wspinaniu...</color>",
"19388": "<color=#ebcaa2>Nie zostaje nic do zrobienia, jak tylko iść wciąż wybiegiem. Co za rzecz do pogratulowania, hm?</color>",
"19389": "<color=#ffe066>Powiedz, czy kiedykolwiek zastanawiałeś się...</color>",
"19390": "<color=#ffe066>... czy pchasz głaz, czy to głaz ciągnie <i>ciebie</i> pod górę?</color>",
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
print(f"parts_129.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
