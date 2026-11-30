# -*- coding: utf-8 -*-
# fala4 parts_92: RPGSystem 136 seq (14071-14210) — floor-2: Złoty Gwóźdź (Golden Nail),
# Głos Boga #7d7d7d (archaiczny polski), Kapelan/Przybytek, Umar EN 1:1, Jeanne 1:1,
# czarna lista klientów, głos #E1B643 (Złota Gałąź) o gwoźdźowanej Kołysce, Źródło,
# 14122 z łamem literal.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_92.json"
LO, HI = 14071, 14210

RAW = {
"14071": "... Wolałbym w ogóle nie wracać, tak szczerze.",
"14072": "Ej... Czy tamte Wypaczenia to wypaczenia?",
"14073": "<Uh... Kinds. Nikt ich <i>nie rozpoznaje</i> jako Wypaczenia, a to miejsce ma dla nich inną nazwę, ale... to są Wypaczenia.>",
"14074": "Mój stary szef mawiał „chwytajcie narzędzia, chłopaki! Idziemy <i>remontować</i> całkiem pokaźną gromadę ryjów!” ile razy ruszaliśmy na inne syndykaty.",
"14075": "Niezupełnie, nie; to bardzo szczególna przeróbka, niepodobna do żadnej wcześniejszej—więcej niż tylko wymiana kilku niemodnych ekspozycji. Tym razem projektem jest budowa Kołyski... w oczekiwaniu na nadejście kogoś bardzo ważnego.",
"14076": "<color=#515aee>Dla tego piętra...</color>",
"14077": "<color=#515aee>Intuicja... wzmocniona rozumem...</color>",
"14078": "<Uh... Co się dzieje?>",
"14079": "N-posłuchaj, ja i chłopcy w toalecie po prostu, erm, założyliśmy się, to wszystko. Sprawdzaliśmy, czy da się Policzyć własny łokieć... *kaszlnie*",
"14080": "<Tak, wydawanie pieniędzy—to znaczy, „gałek ocznych”—które tu zarobiliśmy podniosło nasz poziom wydatków i pozwoliło wznieść się na wyższe piętro.>",
"14081": "<... Tak czy siak, a gdzie Dubois?>",
"14082": "Dubois? Co to takiego?",
"14083": "<Oh, Dubois to facet, którego poznaliśmy na pierwszym piętrze. Miał z nami pracować...>",
"14084": "<Hę, gdzie on podział?>",
"14085": "Pytanie brzmi, gdzie najpierw zaczniemy grzebać?",
"14086": "<Najpierw niech się rozejrzymy i zobaczymy, co jest na tym piętrze.>",
"14087": "Najpewniej dotarł na... inne „drugie piętro” niż nasze.",
"14088": "<Ale wsiadł na eskalator razem z nami. Mówisz, że ten sam eskalator może prowadzić zarazem w dwa różne miejsca?>",
"14089": "Całkowita powierzchnia i populacja Grand Magasin Sisyphe są obie wielokrotnie większe, niż mogłaby sugerować jego aparycja.",
"14090": "Jeśli zbłądził gdzieś po drodze, całkiem możliwe jest dotarcie do innego celu, mimo wspólnego punktu wyjścia.",
"14091": "Meursault skinął lekko głową, potwierdzając wyjaśnienie Faust.",
"14092": "I skąd ty to wiesz, lasko...?",
"14093": "Faust wie wszystko. Dlatego.",
"14094": "... Tak czy siak, jeśli w tym wszystkim chodzi, to pewnie wpadniemy na niego po chwilii grzebania.",
"14095": "Ściana z ciała i kości blokuje drogę. Na podłodze za ścianą leżą rozciągnięte zwłoki martwych Noirów.",
"14096": "... Rozumiem. To zaszczyt służyć poważanym klientom takim jak wy.",
"14097": "<Przyszliśmy tylko po Złotą Gałąź, którą podobno można zdobyć, docierawszy na szczytowe piętro Grand Magasin...>",
"14098": "<... i wydostać się stąd razem z Meursaultem.>",
"14099": "<A z tej okazji, że akurat teraz współpraca z Noirami zdaje się dawać najlepsze szanse osiągnięcia tego celu.>",
"14100": "<... Faust? Meursault?>",
"14102": "<Chciałbym też zapytać o wasze zdanie.>",
"14103": "<Myślisz, że dokonuję tu właściwego wyboru? My—>",
"14104": "Jeśli to jest coś, o czym decydujesz.",
"14105": "Masz to przy sobie, ten... Złoty Gwóźdź?",
"14106": "Nie istnieją wybory właściwe lub niewłaściwe.",
"14107": "Ważne jest—",
"14108": "... To nic. Poddam się twemu osądowi, Kierowniku.",
"14109": "Meursault ruszył naprzód, nie dogrywając ani słowa.",
"14110": "Jeanne będzie zasmucona.",
"14111": "...? Co ty właśnie...?",
"14112": "... Zdaje się, że sytuacja wewnątrz jest trudna.",
"14113": "Modlę się, byście się pospieszyli.",
"14114": "Tak. Wyjaśnienie obecnych okoliczności byłoby najbardziej pożądane—",
"14115": "Dzięki waszym staraniom mamy teraz wgląd w wiedzę, że Bóg Rouge prawdziwie opuścił ich. Nic już nie wstrzymuje naszego szturmu.",
"14116": "Stąd marszaliśmy tu, by raz na zawsze uciąć łakome paszcze Rouge, które chciwie obgryzają Złotą Żywicę.",
"14117": "Jak pisze ten list, zaoferujemy wam wszystkie przedmioty w tym Luxury Hall, nie biorąc ani jednej pary gałek ocznych.",
"14118": "... Wystarczy wziąć Złoty Gwóźdź i rozedrzeć obrzydliwego fałszywego boga, którego bluźnierce Rouge rodzą w ten świat.",
"14119": "Bierzemy ten układ, Zegarze?",
"14120": "<Jeśli mam być szczery, wcale nie zdaje się to dla mnie aż tak ważne, czy pracujemy dla właściwej strony—Rouge czy Noirów.>",
"14121": "<color=#7d7d7d>W wiecznym świetle bawić będzie Noir.</color>",
"14122": "<color=#7d7d7d>Prawdziwa trwałość Grand Magasin... wkrótce będzie wśród nas...\nSame kości i cegły Grand Magasin skruszeją i zliquesiują w nieobecności Złotej Żywicy...</color>",
"14123": "Co do diabła...?",
"14124": "Rzeź postąpiła dalej niż podczas naszej ostatniej wizyty.",
"14125": "Umar",
"14126": "Stać! Remont wnętrz trwa nadal—",
"14127": "... Zaczekaj, ten list...",
"14128": "<Okej, jesteśmy z Gwoździem. Co dalej?>",
"14130": "Aaargh!!",
"14131": "Głos... zbudowali...",
"14132": "Głos apostazji... utkany z samych sznurów i pożądania... Nieprowadzony żadnym bożym przesłaniem...",
"14133": "Groza to, co wyczekuje... od środka...",
"14134": "<Znalezienie sposobu na tę barierę to jedno, ale najpierw trzeba będzie ją uśmierzyć.>",
"14135": "Wszystko, co musimy... czynić... to wejść do Przybytku...",
"14136": "... Ale... Czemu... nie możemy...?",
"14137": "Tamten Przybytek...",
"14138": "... Jest barierą przeciw złu i sitkiem dla dobrych.",
"14139": "Choć jestem lecz pokorną sługą, którą trudni klienci mogą pokonać, żadne zło nie przeniknie go, nim Śpiąca się narodzi.",
"14140": "No więc <i>było</i> jeszcze coś, na czym stawiała poza sobą samą... Ona praktycznie strzeże sejfu.",
"14141": "Ah... choć nieprzebity jest przybytek, muszę nadal utrzymać jasną ścieżkę dla Śpiącej, by ją przebudzenie.",
"14142": "Oh... Proszę nie zbliżać się tak nieostrożnie. Wyciszyć kroki tutaj, jeśli o to proszą.",
"14143": "... Ona szykuje atak, Kierowniku.",
"14144": "Jest 90% szans na całkowitą zagładę, jeśli niewłaściwie odpowiemy na jej ataki.",
"14145": "Zapisałem wasze oblicza w pamięci. Nigdy nie będzie wam wolno wejść do tej hali jako jej klienci, nawet po ukończeniu projektu remontu.",
"14146": "Razem z Noirami w tej duszącej czarnej tkaninie...",
"14147": "... jesteście odtąd na czarnej liście.",
"14148": "<... Wygląda na to, że jesteśmy poza punktem bez powrotu.>",
"14149": "Śpiąca nie może jeszcze się przebudzić.",
"14150": "Nie martwcie się. Śpią zdrowym snem w swojej kołysce, nasłuchując czułych rytmów kołysanek, owinięte w najmiększe warstwy...",
"14151": "Rozplątam ciało wszelkiego życia i tkam je na nowo, by powróciło jako koce, by otulić Śpiącą w jej kołysce.",
"14152": "Wy też tego nie słyszycie? Somnolentny, rytmiczny wdech... i wydech, otulone ciepłem tego gniazda?",
"14153": "Ej, to ta sama, co stała nam na drodze wcześniej, co?",
"14154": "<Będę szczery, już wcześniej, gdy było spokojnie, była dość odstraszająca...>",
"14155": "Ah, pamiętam was. Ostatnim razem byliście tu na zakupy, prawda?",
"14156": "Widzę, że wyrośliście na dostatecznie wyrafinowanych, by wejść od ostatniej wizyty, ale... Wleczecie brud i wszelaką szlam do środka bez wytarcia butów?",
"14157": "Zdaje się, że wciąż brakuje wam manier, by wpuścić was do środka.",
"14158": "<Kapelan...? Ah, Głos, którego słyszeliśmy na pierwszym piętrze...!>",
"14159": "<color=#7d7d7d>Tak oto ogłaszam: boską karę dla opornych, którzy upierali się przy głuchocie wobec Głosu Boga, dla tych, których ostateczny opór będzie ich zgubą.</color>",
"14160": "<color=#7d7d7d>Ubierz moją zemstę w twój młot sprawiedliwości, moje wierne dziecko. Wyegzekwuj mój wyrok i zmiel sługi fałszywego Karmazynowego Boga.</color>",
"14161": "Odpowiadam na twoje wezwanie, Panie.",
"14162": "<color=#7d7d7d>Zmieścij zemstę ruiny na nieubranych, na tych, co nie bali się wpatrzonego spojrzenia. Wtedy tylko pokój będzie z tymi, którzy działają.</color>",
"14163": "<Kto to mówi...?>",
"14164": "To jest Głos Kapelana.",
"14165": "Olbrzym Le Noir podjął decyzję.",
"14166": "Zdaje się, że jest jakaś dziwna błona, która odstrasza każdego próbującego wejść. Zobaczmy, czy rycerz z przodu wie coś więcej.",
"14167": "<color=#E1B643>Gwoźdźowana kołyska, jajo rzucone nieprzygotowane w świat.</color>",
"14168": "<color=#E1B643>Gdy jego bijące serce zbliżać się będzie do końca... Świat może odnaleźć wieczność.</color>",
"14169": "Zaraz, ten głos przed chwilą—",
"14170": "Szlag, ten przeklęty głos... Pamiętam ten głos...!",
"14171": "<... Staje się coraz wyraźniejszy.>",
"14172": "<color=#E1B643>Jeśli rozstrzygnęliście, co uczynić z dzieckiem, które śpi... To idźcie, dokąd niosą was kroki.</color>",
"14173": "Nie ma sensu pozwalać mu wisać w waszych oczach.",
"14174": "Podjąć decyzję, Kierowniku.",
"14175": "Co robić?",
"14176": "Wznieciono Złoty Gwóźdź przeciw kołysce.",
"14177": "<Wygląda na to, że budowa w końcu się skończyła.>",
"14178": "Wracajmy najpierw na górę.",
"14179": "<... Obcy ze Źródła, co.>",
"14180": "<My... możemy przedzierać się przez niektóre reguły i zmysł wspólny rządzący tym miejscem. I nie należymy ani do Rouge, ani do Noirów.>",
"14181": "... Rozumiem.",
"14182": "Jeśli wolność podróżowania między piętrami jest równoważna z wyobcowaniem i brakiem przynależności...",
"14183": "Istnieje możliwość, że my również możemy być zwolnieni z bariery blokującej Noirów.",
"14184": "Meursault podszedł do bariery...",
"14186": "... i został wessany do środka, jakby sama ściana była niczym złudzenie.",
"14187": "<Zrozumiano. Idziemy.>",
"14188": "N-whoa!",
"14189": "Le Noir trzeciego piętra przemówił tak: wkrótce w otchłaniach niżej wykuty będzie fałszywy bożek. Godzina nadeszła tedy, by odsunąć zasłonę.",
"14190": "I Bóg rzeczywiście odpowiedział: „Przyjmijcie „Złoty Gwóźdź”, który stanie w miejsce młota. Uczyńcie tak, a wieczność będzie wam darowana.”",
"14191": "... I stąd oto stoję teraz przed wami.",
"14192": "Posłuchaj, ty wielka lasko. My po prostu robimy, co sobie wybraliśmy—",
"14193": "Powiedziałem: milczeć.",
"14194": "Waszym Złotym Gwoździem macie przebić kołyskę tej grozy, która wkrótce się narodzi, i rozedrzeć ją na strzępy.",
"14195": "Zatrzymam Rouge zmierzające w to miejsce. Spieszcie się, i doprowadźcie wasz wyznaczony los do spełnienia.",
"14196": "<Ale... nie wyglądało na to, by była jakakolwiek droga przez tę zasłonę.>",
"14197": "<Lepiej zapytać, czy jest sposób, by się tam dostać.>",
"14198": "Pytanie.",
"14200": "Wiem doskonale, kim jesteście.",
"14201": "Bądźcie milczący...",
"14202": "... Cierpieć. To spojrzenie...",
"14203": "Ty...",
"14204": "Bariera Przybytku nie da się rozedrzeć ani przeniknąć. Jak mamy postąpić dalej?",
"14205": "Ty, co...",
"14206": "Jaka więź łączy cię z tym głosem...?",
"14207": "... Nie. Być może i to jest jedynie kolejna próba nałożona na mnie. Nie będę wątpić.",
"14208": "Ty jesteś jedynie obcym ze Źródła, którego Bóg przygotował na tę godzinę.",
"14209": "Musicie być dzierżycielami „Złotego Gwoździa”, który Pan przepowiedział.",
"14210": "Głos, co odmierza godziny, nie znajduje żadnego oparcia w moich uszach.",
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
print(f"parts_92.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
