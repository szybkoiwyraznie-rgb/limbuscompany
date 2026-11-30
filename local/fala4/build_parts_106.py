# -*- coding: utf-8 -*-
# fala4 parts_106: RPGSystem 139 seq (16031-16170) — projektant torebek „Papa” (68./69. próba,
# Golden Eye/Tooth/Hair EN 1:1, Golden Thread→Złota Nitka, full-length mirror→lustro na całą
# postać), dylemat Pwie (sen, pożegnanie), Néant za ścianą (światło, obrzydzenie), Jeanne:
# pamięć vs doświadczenie, prokreacja=gwałt/mord.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_106.json"
LO, HI = 16031, 16170

RAW = {
"16031": "Ten pospolity szlif metalu podgryza delikatne umysły moich niedokończonych dzieci—im piękniejszy byt, tym czułość jego większa. A one są niczym, jeśli nie czułe.",
"16032": "Dzieci, mówisz...? Gdzież są te dzieci?",
"16033": "Obudzą się wkrótce. Moje arcydzieła, zrodzone jedynie ze złotych materiałów tego domu towarowego.",
"16034": "To jest moja 68. próba. Na pewno się uda. 68 to doskonała liczba.",
"16035": "Nie obchodzi... mnie to.",
"16036": "To, co chcę wiedzieć, to... jak dostać się do schodów ruchowych.",
"16037": "Ta tkanina była zszyta ścieg za ściegiem mojej własnej ręki. Jest twarda i sprężysta.",
"16038": "Mmhmm! Moja skóra jest twarda. Nigdy się nie rwie.",
"16040": "... Pa... pa?",
"16041": "Eeeek! Ci brzydki palą moje oczy! Zakryj moje oczy, Papo...",
"16042": "Czy jesteśmy... teraz najlepszymi sztukami...?",
"16043": "Dzieci, o których myślał... to były te torby?",
"16044": "Kimiż mogą być ci „brzydki”?",
"16045": "Myślę, że chodzi o nas.",
"16046": "<Jeszcze jedna wariacja nieproszonej porady modowej, którą dostajemy od wejścia do tego domu towarowego...>",
"16047": "Chodźcie, przyznam wam specjalny honor ujrzenia moich dzieci.",
"16048": "Przynieśliśmy te—",
"16049": "Ahh, tak! Wreszcie!",
"16050": "<... Nawet nie dał nam skończyć, zanim je porwał.>",
"16051": "Złote Oko, Złoty Ząb... i Złote Włosy.",
"16052": "Teraz, moje arcydzieła... Możecie otworzyć swoje 68. oczy.",
"16053": "A ta krzywa była modelowana po dekolcie modelki z szóstego piętra—modelki, która przyciągnęła oczy tak wielu.",
"16054": "Wart jestem więcej niż wczoraj, prawda, Papo?",
"16055": "Oczywiście. Twoja wartość rośnie z każdym mijającym dniem.",
"16056": "To jest powód... dlaczego ani razu nie widziałem nikogo noszącego Złotą Tkaninę.",
"16057": "... Więc materiały składające moje dzieci... nie były i tym razem najdoskonalsze.",
"16058": "Wszystko to jest bez punktu... jeśli nie jesteś najlepszą...",
"16059": "Brzydki! Cokolwiek nie jest zrobione ze Złotej Nitki, jest brzydkie!",
"16060": "... Zawiedliśmy znowu, Papo?",
"16061": "Najlepsze... Kiedy?",
"16062": "Nie jesteś... „najlepszą”.",
"16063": "Widziałem tkaninę, która świeci jaśniej niż ta.",
"16064": "Nie. To jest... niemożliwe. Jaśniejszej niż <i>ta</i>?",
"16065": "Tak, zwój Złotej Tkaniny utkany, by mnie rozdarł. To ta sama tkanina owinięta wokół pięści tego dużego.",
"16066": "... Posiadacie tkaninę zrobioną ze złota?",
"16068": "Przez to, co czułem jak minuty, projektant gapił się głucho na Złotą Tkaninę owiniętą wokół rękawicy Meursaulta, niedowierzanie namalowane na jego twarzy.",
"16069": "Jak mogłem zawieść spostrzeżenie tego? Tamto światło w waszej torbie, to jest... Tkanina utkana z wyjątkowo czystej Złotej Nitki... Magnificencja...",
"16070": "Lecz... Słyszałem, że Złota Nitka może być utkana jedynie z legendarnych materiałów, dziś przekazywanych już tylko jako opowieści i legendy... Że, nawet gdybyście je jakoś zdobyli, zajęłoby niezliczone sezony czekania na B2, by prawdziwie ją dokończyć...",
"16071": "A oko tego dziecka jest zrobione z odłamka wziętego z lustra na całą postać—tego samego, drogiego klientowi, który nosił najdroższy strój w całym Grand Magasin. Jest nasycone tęsknotą tego klienta.",
"16072": "Papo, czemu tamte rzeczy nie pożądają nas, gdy na nas patrzą?",
"16073": "Cisz, dziecko. Ci klienci nie są godni posiadania ciebie. Samo pozwolenie na patrzenie jest bardziej, niż oni na to zasługują.",
"16074": "... Słyszałeś moje dziecko? A ta rzecz, z którą podróżujecie, jest po prostu odrażająca. Upewnij się, że nigdy więcej nie zetknie się z moimi dziećmi.",
"16075": "Ja... nie chcę... umierać... Pa... pa...",
"16076": "Najlepsze... kiedy? Naj... lepsze...",
"16077": "Don Quixote wzniosła swoją włócznię i ruszyła szarżą na projektanta, lecz...",
"16078": "Jest coś ważniejszego niż przetrwanie, dzieci. I tym jest... pozostawanie piękną.",
"16079": "Ghh...!",
"16080": "... jej atak nie przyniósł niczego. Tylko Meursault był zdolny wyrządzać fizyczne szkody w Symbolicznym.",
"16081": "Poczekać tylko jeszcze odrobinę. Znajdę coś jeszcze bardziej drogocennego niż Złota Tkanina... A z tym, moje ręce zrodzą największe arcydzieło, jakie Grand Magasin kiedykolwiek znało...!",
"16082": "Jak... jak można być tak nikczemnym...?",
"16083": "... Wszystkie te drogocenne materiały, które poszły w ich tworzenie, i wciąż nie były dla ciebie dość dobre. Jak właściwie... zamierzasz zrobić cokolwiek doskonalszego niż Złota Tkanina?",
"16084": "69. próba na pewno, na pewno...",
"16085": "<... Powinniśmy iść.>",
"16086": "... Czemu je porzucił?",
"16087": "Podobno nie świeciły tak jasno, jak chciał. Nie sądzę, by wiedział, że nic na świecie nie może świecić tak jasno, jak jego oczekiwania.",
"16088": "... Nie możesz mnie porzucić.",
"16089": "Bo nie mogę pozwolić sobie na zatrzymanie się... jeśli mam osiągnąć to, czego chcę.",
"16090": "Kierownik... nie porzuci cię.",
"16091": "A ty?",
"16092": "Nie wiem nic o twych pragnieniach, Młody Pwie... Lecz módl się, usiłuj z całego serca, a twój sen owocu przyniesie!",
"16093": "Młody Pwie... my również niechętnie partylibyśmy się z tobą—niestety, nie możemy zadrzeć na piątym piętrze po wieczność.",
"16094": "Czemu...? Czy dlatego, że tęsknisz za „Panem Czerwonym Spojrzeniem”... i... osobą, którą zwiesz „Młoda Charon”?",
"16095": "Hmm... to nie jest całkiem błędne, zaistnie...",
"16096": "... Nie możesz po prostu zostać ze mną?",
"16097": "Mamy dużo rzeczy do zrobienia poza tym domem towarowym. Więc... nie sądzę, byśmy mogli zostać z tobą na zawsze, Pwie.",
"16098": "Wtedy...",
"16099": "Gdybyście nie mieli tych „rzeczy do zrobienia”... zostalibyśmy razem?",
"16100": "Wątpię, by taki dzień kiedykolwiek nastał...",
"16101": "Lecz gdyby nastał, wtedy ty możesz nas akompaniować i pozostawać przy naszym boku zamiast tego!",
"16102": "Nie zdołałem rzec z pewnością, czy odpowiedź Don Quixote była dla nich dość dobra, lecz Pwie nie zadawało więcej pytań i cicho zajęło swoje miejsce za Meursaultem.",
"16103": "... Nie wiem, czy to mój „sen”. Nie wiem nawet, co to „sen”.",
"16104": "Sen, Młody Pwie, jest ryczącym ogniem, który napędza ducha przygody! Zaiste, choć można śnić koszmary potrójnego przestrachu, które tarzać mogą twe stopy...",
"16105": "Jednakże, jeśli ty zniesiesz każdą próbę i ruszysz zawsze naprzód... wtedy ty zdołasz na pewno osiągnąć to, czego pożądasz!",
"16106": "Jakie są wasze sny...?",
"16107": "Achhem! 'Tis stać się Fikserem najbardziej dzielnym i...! Uh, choć obecnie, przypuszczam, naszym snem jest osiągnięcie najwyższego piętra tego domu towarowego. Jednakowoż, to się spełni jedynie po tym, jak zawieziemy ciebie na piąte piętro, Młody Pwie...",
"16108": "Nie pojmuje.",
"16109": "Nie ma „po tym”, gdy zabierzesz mnie tam.",
"16110": "Musisz zostać ze mną na piątym piętrze.",
"16111": "<... Wygląda, że małe Pwie nie chce się żegnać.>",
"16112": "... Być może odpowiedź na to leży w najgłębszym podziemiu, pod samym Gniazdem, gdzie nitki są przędzone. Tak, gdzie, jak mówią, najdroższe skóry Rouge są oprawiane i przetwarzane.",
"16113": "To musi być prawda... Rouge, której użyłem jako rączki mego pierworodnego, zawała tę plotkę swym ostatnim dechom.",
"16114": "Poza tym, po nici przystępuje skóra. Taką jest droga mody.",
"16115": "Nieważne ile sezonów zajmie to... Ja <i>zstąpię</i>. Dostanę w swoje ręce najdoskonalszą skórę tam... i stworzę najlepsze dzieci, jakie kiedykolwiek miałem!",
"16116": "... Wątpię, by cokolwiek, co rzecznym, dosięgło cię teraz.",
"16117": "Lecz być może... twoje „najdoskonalsze” dziecko... była bardzo pierwsza torba, jaką kiedykolwiek zrobiłeś.",
"16118": "... Bez sensu. Idźcie, idźcie wziąć schody ruchowe... Nie zawracam sobie głowy odprowadzaniem was.",
"16119": "Ghk... brzydko. Brzy... dko...",
"16120": "Projektant torebek powoli zaczął dusić torby, które zwał swoimi dziećmi.",
"16121": "Co to za podła zdraja?! Brać życie tym, którzy zowią cię ojcem...!",
"16122": "Nie, one nie są dziećmi moimi...! Moje dzieci są jedynie najlepsze, a te nie są niczym bliskim temu!",
"16123": "Co... co to za szaleństwo być może...?",
"16124": "Powinieneś był narodzić się z każdej części zrobionej z migoczącego, złotego materiału...",
"16125": "Ten nie jest moim naśladowcą.",
"16126": "Ona służy czemuś innemu...",
"16127": "Więc ty też znalazłaś Głos.",
"16128": "Jest tak bardzo ciepło... prawda?",
"16129": "Aah... Czuję, że mogę pozostać tak na zawsze.",
"16130": "Chcę wcisnąć moje całe ciało w tę szczelinę i zostać tam, słuchając Głosu i wygrzewając się w cieple, aż nadejdzie tamten dzień...",
"16131": "... Zdaje się, że nasze słowa wcale nie do nich dosięgają.",
"16132": "Trze sobą o ścianę, nieświadoma martwego ciała złuszczającego się z jej twarzy i uszu od tarcia.",
"16133": "Czy odkryłeś, co ona—aaah!",
"16134": "Co ty wyprawiasz?! Zabierz swoją twarz od ściany!",
"16135": "Nie przeszkadzaj... nie ciągnij mnie od tego pokojowego odpoczynku...",
"16136": "Pomyśleć, że potworne Néant chowało się w naszym zakładzie...",
"16137": "My... jesteśmy wszędzie. Czekamy jedynie na dzień, w którym światło słoneczne zatopi Grand Magasin...",
"16138": "A gdy tamten dzień nadejdzie, zrzucimy tę dławiącą skórę ubrań i usiądziemy na gruzach ruiny Grand Magasin, wygrzewając się w świetle słonecznym, które przyjmie nas w swoje ciepłe objęcia.",
"16139": "... Ty. Kiedy przeszłaś na ich stronę?",
"16140": "Jedna strona... chce nadal chronić Złoto,",
"16141": "... To trudne pytanie.",
"16142": "Nie wierzę, że wymagane jest wybieranie między nimi.",
"16143": "Lecz przypuśćmy, że pewnego dnia będziesz zmuszona?",
"16144": "... Odpowiedziałbym, że nie wiem.",
"16145": "Czemu nie wiesz?",
"16146": "... Powiem ci... jeśli dojdę do odpowiedzi.",
"16147": "a druga strona... chce nadal odrywać i jeść Złoto.",
"16148": "Nienawidzą się nawzajem, a tego, czego chcą, jest kompletnie przeciwne. Czemu tak?",
"16149": "To jest... konflikt między pożądaniem pamiętania a pożądaniem doświadczania.",
"16150": "Pożądanie pamiętania to impuls zachowywania czegoś wartościowego takim, jakim jest, i zatrzymywania tego tak długo, jak to możliwe.",
"16151": "Pożądanie doświadczania to impuls przewidywania tej wartości, następnie konsumowania jej i przechodzenia doświadczenia dla siebie.",
"16152": "Dom towarowy jest ekosystemem, w którym te dwa impulsy rozbiegły się i zostały pognane do skrajności.",
"16153": "Pamięć, i doświadczenie...",
"16154": "Które ty wybrałaś?",
"16155": "Néanty... pojawiły się wkrótce po tym, jak pęknięcia powstały w domu towarowym. Skrywają się i wtapiają między nas podstępnie.",
"16156": "Mogą zdawać się zachowywać jak my na powierzchni, lecz ich prawdziwy cel leży gdzie indziej.",
"16157": "Oh, cóż. Będziemy musieli zatrudnić nowego urzędnika. Przypuszczam, że nie powinienem przydzielać następnemu tapetowania...",
"16158": "Schody ruchowe na piąte piętro są za Halą Torebek Le Noir, gdzie pracuje jej projektant.",
"16159": "Słyszałem, że tamten projektant stracił umysł wieki temu i wpadł w obsesję tworzenia największej torby w istnieniu.",
"16160": "Choć nie mam wielkich nadziei, będąc nim tylko zwykłym Noirem i tak dalej...",
"16161": "Te schody ruchowe są zepsute. Może jest coś, co moglibyśmy zrobić na czwartym piętrze, by je ruszyć znowu.",
"16162": "Zostały tu jeszcze zadania.",
"16163": "Podniesienie odsłoniętej części ściany ujawnia otwarty wentylator. Jest wąski, ale prawdopodobnie zdołalibyśmy przeczołgać się przez niego.",
"16164": "Lecz otwór rozciąga się w nieprzeniknialną ciemność.",
"16165": "<color=#ebcaa2>Pamiętasz to miejsce? Mieliśmy je zbudowane dawno temu. Nie można mieć domu towarowego bez odwiedzającego czy dwóch, który zgubiłby się w jego labiryntach, w końcu...</color>",
"16166": "<color=#ebcaa2>Boimy się i obrzydzamy zarówno prokreację, jak i śmierć, ponieważ... na końcu dnia, rodzenie czegoś nie różni się od zabijania tego.</color>",
"16167": "<color=#ebcaa2>Rzekłbym, że zapraszanie kogoś do tego świata—zmuszanie go do narodzin—jest czystą przemocą, aktem tak gwastowo nieodpowiedzialnym jak morderstwo.</color>",
"16168": "<color=#ebcaa2>Więc oto jest. Wciąganie kogoś w świat nieświadomego, i usuwanie go z niego—ani jedno nie ma grama szacunku dla ich woli.</color>",
"16169": "<color=#ebcaa2>One są w gruncie rzeczy tą samą rzeczą.</color>",
"16170": "<color=#ebcaa2>Ludzie wiedzą to instynktownie. Lecz to właśnie powoduje ból dysonansu. Bo to ściera się z naszą naturą, która jest okablowana na twardo, by czynić cokolwiek dla zachowania naszego gatunku.</color>",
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
print(f"parts_106.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
