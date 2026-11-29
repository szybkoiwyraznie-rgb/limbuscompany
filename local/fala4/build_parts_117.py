# -*- coding: utf-8 -*-
# fala4 parts_117: RPGSystem 139 seq (17571–17710) — ramię Gregora za Złotą Skórę
# (czerwona linia → restart), Sous Chef atakuje (ramię Meursaulta), Cieniowe;
# floor-b1: Sekcja Świeżego Mięsa, Rodya/Ezra, Frau Faust opowieści, eskalatory,
# negocjacja o ramienie („robaczy-robaczy”).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_117.json"
LO, HI = 17571, 17710

RAW = {
"17571": "Kto teraz będzie trzymał oko na sodę...?",
"17572": "To... to jest bardzo kusząca oferta, słyszycie?",
"17573": "Chcę odciąć ją natychmiast, słyszycie? Przekażę Złotą Skórę od razu, też, słyszycie?",
"17574": "<... Zgryzła nam rękę za ten układ.>",
"17575": "<Gregor... Nienawidzę prosić o to... więc powiem po prostu „proszę”.>",
"17576": "Wszystko okej. Jeśli jedno lame robacze ramię zdoła nam dać Złotą Skórę, wtedy mówię, że to robimy.",
"17577": "Ono i tak odrasta... Po prostu odetnijcie je, zanim zmienię zdanie.",
"17578": "Tak ekscytująco, słyszycie? Z tym, ja—",
"17579": "Ciekawe, co to jest, słyszycie?",
"17580": "Uh... Świetnie. Dobrze dla ciebie, co?",
"17581": "Żegnajcie, słyszycie? Wy obcy jesteście wszyscy frajerzy, słyszycie?",
"17582": "Ona zdaje się wyjątkowo zadowolona. Prawdopodobnie przyjęliśmy niekorzystną wymianę.",
"17583": "<... To znaczy, jeśli obie strony odchodzą szczęśliwe...>",
"17584": "Kręg wzięty od pracownika Rouge.",
"17585": "To rzadki składnik... Lecz nie rzadki dość, by wymienić za Złotą Skórę...",
"17586": "...? *sniff* *sniff*",
"17587": "Ten złoty blask w każdym stawie... I on pęka od pragnienia—marynowany do kości, wsssssystkie drogi aż do szpików, słyszycie?!",
"17588": "... To wy zaoferowaliście układ pierwszy, słyszycie? Obcy chcieli tego układu pierwsi, słyszycie?",
"17589": "Żadnych zwrotów, żadnych rekompensat, absolutnie żadnego wycofania się, słyszycie?!",
"17590": "Tak, słyszymy. Nie mamy zamiaru wycofywać oferty. Proszę przedstawić Złotą Skórę do wymiany.",
"17591": "Sous Chef radośnie podskoczyła do składu i wróciła z Złotą Skórą.",
"17592": "Z tym... Mięsna Soda odzyska swoje bąbelki, słyszycie? Emocja nasączona tak głęboko zdoła trwać 10 pór... nie, 20...!",
"17593": "Gałki oczne to drobiazgi, słyszycie?",
"17594": "Złota Skóra to prawdziwe mięso sprawy, słyszycie?",
"17595": "Wtedy... negocjacja nie powiodła się.",
"17596": "<Jesteśmy z powrotem w toalecie...?>",
"17597": "<M-Meursault, co... Co właśnie się stało?>",
"17598": "Natychmiast po tym, jak ramię Gregora zostało odcięte, mój widok zrobił się czarny. Wtedy zostaliśmy zwróceni do toalety.",
"17599": "<... Prawda. Więc ramię Gregora jest oficjalnie czerwona linia. Nie dotykamy go.>",
"17600": "No, nie mogę rzec, że to nieuzasadniona reakcja. Macie jakieś plany, Szefie kolego?",
"17601": "<Możemy musieć walczyć, jeśli nic innego nie zadziała... Lecz zaoferujmy najpierw układ.>",
"17602": "Co zaoferujecie, Kierowniku?",
"17603": "Macie tyle dużo... a wciąż po prostu zabijecie mnie za to...? Zło... skąpe... obce... słyszycie...?",
"17604": "I... ja właśnie... zostałam awansowana... słyszycie...?",
"17605": "A kim ty do diabła jesteś, słyszycie?",
"17606": "Ah, znajoma twarz, twarz do powitania, słyszycie?",
"17607": "Boucher prawie skończył kłaść przystrój na Rozmyślania Zdobyczy, słyszycie?",
"17608": "Jeśli zapach was przyciągnął z powrotem, tyle szkody; słyszycie? Obcy nie dostaną ani jednego kęsa, słyszycie?",
"17609": "... Potrzebujemy Złotej Skóry w twoim składzie.",
"17610": "Interesy obcych tutaj są skończone, więc nie wiem, o co chodzi, słyszycie?! Złota Skóra jest w składzie na sodę przyszłej pory, słyszycie?!",
"17611": "Sous Chef musi posmakować Rozmyślań Zdobyczy, słyszycie?! Boucher rzekł, że Mięsna Soda nawet się nie porównuje, słyszycie?!",
"17612": "Na to Sous Chef groźnie uniiosła nóż kuchenny tak wysoko, jak jej ramiona zdołały.",
"17613": "Au! To boli, słyszycie?",
"17614": "Przestańcie, słyszycie?! Złe outsidersy, słyszycie?!",
"17615": "Właśnie zostałam awansowana na Sous Chef, słyszycie? Więc muszę być odpowiedzialna za sodę Sali Jedzenia, słyszycie?",
"17616": "Matko... Prawie zostałem ścięty jak te klocki mięsa na hakach.",
"17617": "<... Meursault <i>istotnie</i> został obrócony w klocek mięsa na haku.>",
"17618": "<Możemy spojrzeć na ich wyglądy, by przewidzieć jaki sort trajektorii ich rzuty będą miały.>",
"17619": "Zderzenie z tym wrogiem natychmiast wciągnęło nas w Cieniowe.",
"17620": "<Tak, dlatego zdecydowałem zrezygnować z walki z nimi i wrócić prosto do Źródła, ale...>",
"17621": "<Mm... Idziemy.>",
"17622": "Po całej tej gadce o tym, jak niebezpieczne jest Pwie...",
"17623": "... ona skończyła obcinając ramię Meursaulta.",
"17624": "Jej umiejętności rzeźnickie dorównują jej tytułowi Sous Chef.",
"17625": "<No... Musimy tylko wywierać na nią presję, aż się przestraszy, i ona sama zrezygnuje.>",
"17626": "<Wracajmy do Sali Jedzenia.>",
"17627": "Jest kleks smarzu sączący się ze ściany. Nearer inspekcja ujawnia zgniłą larwę wciśniętą do połowy w ścianę, zwisającą bezwładnie na miejscu.",
"17628": "Może ktoś zgubił ją tutaj, próbując przejść przez ścianę.",
"17629": "Pusta przestrzeń utopiona w ciemności. Nie ma powodu tam wchodzić.",
"17630": "Zgniłe mięso.",
"17631": "<color=#515aee>Doświadczony... i dociekliwy...</color>",
"17632": "Oooof... O, matko. Minęło dużo czasu odkąd zdołałam naprawdę odpocząć kościami. Zgaduję, że teraz moja kolej, co?",
"17633": "Chłopcy, brzmi, jakbyście mieli ręce pełne roboty.",
"17634": "W końcu przyjąłem do wiadomości widok piwnicy wokół nas—czuło się całkiem inaczej niż piętra powyżej.",
"17635": "<No... czym to miejsce ma być? Zobaczmy, co znak mówi...>",
"17636": "„Sekcja Świeżego Mięsa”.",
"17637": "<Czy oni mówią serio...?>",
"17638": "Byliśmy otoczeni nieidentyfikowalnymi klockami ciała, które były bezceremonialnie upakowane w ekspozycje bez żadnej postrzegalnej intencji czy wysiłku, by uczynić jakiekolwiek z nich apetycznym.",
"17639": "Sekcja Świeżego Mięsa, co. To miejsce zabiłoby apetyt nawet Rodyi czy Ezry, a to wiele mówiło.",
"17640": "<Mamy znaleźć ten... kokon... tutaj w środku?>",
"17641": "Oh, po to tu jesteśmy? Zobaczmy...",
"17642": "No... To po prostu świetnie. Równie dobrze można szukać igły w stogu siana.",
"17643": "No, nie mogło przyjść w lepszym momencie. Właśnie kończyły mi się cygara, a to całe siedzenie sztywniało mi w stawach. Zresztą trudno o dymka tutaj. Wszyscy robili aferę o to, że pale w tak ciasnym miejscu.",
"17644": "... Czy postawili mnie w tej drużynie, bo ja sam jestem uważany za robaka?",
"17645": "<N-niewątpię.>",
"17646": "Racjonalność za wyborem Grzeszników nie zdoła być obecnie wywnioskowana, lecz tamte konkretne wyjaśnienie jest nieprawdopodobne, Herr Gregor.",
"17647": "To był żart. Żart. Czy facet nie może raz na jakiś czas rzucić małym czepialstwem?",
"17648": "<Przynajmniej spróbuj brzmieć jakbyś żartował następnym razem...>",
"17649": "Gdy dyskutowaliśmy nasz następny ruch, usłyszałem szept nieopodal—dwie osoby rozmawiały, obie klientami, najprawdopodobniej.",
"17650": "Poza tym, ludzie, którzy poszli przed nami, wciąż wracali ze wszelkiego sortu historiami. Nie dało się połapać połowy tego, co mówili.",
"17651": "<Jakie sorty historii?>",
"17652": "No... Właśnie miałem słowo z Frau Faust. Rzekła, że drugie piętro było przestrzenią namalowaną dookoła ciałem i kością...",
"17654": "Wtedy Don Quixote opowiadała mi o tym, jak wy fellas dostaliście wyskoczyć przez... stado chodzących Mebli, czy coś takiego...",
"17655": "<Tamta jest... również prawdziwa.>",
"17656": "Co jeszcze, co jeszcze... Oh, prawda. Para wielkich metalowych szczypiec rozłupała czerep Meursaulta, słyszałem. Cokolwiek prawdy w tym?",
"17657": "Jeśli przez „wielkie metalowe szczypce” odnosisz się do encji dzierżącej parę przewymiarowanych nożyc, wtedy tak.",
"17658": "<... Co za...>",
"17659": "<Więc... jeden z tych eskalatorów prowadzi w dół do B2F... Podobno...?>",
"17660": "Z tak wieloma eskalatorami, zajmie nam to cały dzień, by znaleźć go, nawet gdybyśmy się podzielili.",
"17661": "Nie możemy szukać oddzielnie. Jako że jestem podmiotem tej Symbolicznej krainy, Grzesznicy związani ze mną nie mogą oddalić się poza pewną odległość ode mnie.",
"17662": "<Prawda. Nie możemy się podzielić...>",
"17663": "Mimo to... z dostatecznym szczęściem... wyszukiwanie może skończyć się prędzej niż oczekiwano.",
"17664": "<Dobrze. Znajdźmy wszyscy drogę w dół.>",
"17665": "Wstępujący eskalator bez końca w zasięgu wzroku. Nie da się powiedzieć, gdzie może prowadzić.",
"17666": "Zstępujący eskalator, którego głębokość niemożliwa do zmierzenia. Może jego daleki koniec jest zapieczętowany.",
"17667": "Droga jest zablokowana. Jaki cel mógłby eskalator taki możliwie służyć?",
"17668": "Kolejny dzień obfitości dziś. Lepiej skulić się wokół fontanny, zanim ktoś ukradnie moje miejsce.",
"17669": "Zostaliśmy poinformowani, że zdołano go pozyskać na Piętrze B1. Posiadacie jakiekolwiek pertinentne informacje?",
"17670": "Złoty Kokon...? Nie wiem, co to jest, słyszycie?",
"17671": "Odnosi się do złotego przedmiotu lub encji otaczającej poczwarkę.",
"17672": "Nie wiem, co „poczwarka” jest, słyszycie?",
"17673": "Ah... Zgaduję, że musimy zacząć wyjaśniać od tamtąd.",
"17674": "<Tak... Język tego miejsca nie jest dokładnie bazowany na zdrowym rozsądku, który znamy.>",
"17675": "Lecz widziałam ten złoty błysk, słyszycie? Ciekawe, czy mówicie o tym towarze specjalnym w składni Boucher, słyszycie?",
"17676": "Mm, to prawdopodobnie on.",
"17677": "Dobrze. Miło, gdy rzeczy idą tak prędko.",
"17678": "Każdy ostatni kęs z nich musi pójść do sody, słyszycie?",
"17679": "<My?!>",
"17680": "Ta wygląda zbyt twarda, by ją gotować, słyszycie?",
"17681": "Myśleć, że zostałabym porównana do Mannequina... Nie będę mieć tego sortu czepialstwa, słyszycie?!",
"17682": "<Czy powinienem być ulżony...?>",
"17683": "Sous Chef okrążyła nas, powąchała powietrze, wtedy zatrzymała się przed Gregorem.",
"17684": "Ona zaczęła podskakiwać góra-dół, niezdolna powstrzymać swojej ekscytacji.",
"17685": "Tak głęboko, tak pełnowartościowo...! Szalony smak, słyszycie? Chcę go, słyszycie? Jest tak robaczy-robaczy, słyszycie?!",
"17686": "C-co chcesz? I co to o „robaczy-robaczy?!”",
"17687": "Boucher podpisze bez pisnięcia za tamtą pełzną rękę, słyszycie? Coś za coś, słyszycie?",
"17688": "Huh...! Czy ona rzeczywiście ślini się do mojej ręki? Piekielnie mnie to zaskakuje, to pierwsze.",
"17689": "<Myślę, że chcą użyć ramienia Gregora... jako składnika.>",
"17690": "<Lecz... Uh, czy to w ogóle opcja?>",
"17691": "Odcięcie ramienia Gregora? Czy to w ogóle możliwe tutaj...?\\n",
"17692": "<Sous Chef...?>",
"17693": "Dzięki Meursaultowi, reszta nas zdoła teraz fizycznie interagować z obiektami wewnątrz Grand Magasin Sisyphe. Zdołamy teraz podnosić rzeczy i przenosić je, ale...",
"17694": "Do tej pory, wciąż zdaje się, że Meursault jest jedynym podatnym na zranienie i śmierć tutaj... przynajmniej od tych zadanych przez klientów tego miejsca. Nie byłam pewna, czy to prawo rozciąga się na resztę Grzeszników.",
"17695": "Ważniejsze...",
"17696": "To przeklęte ramię zawsze odrasta tak czy siak, ale...",
"17697": "<Nie... nie sądzę, byśmy powinni czynić cokolwiek twojemu ramieniu. Mam złe przeczucie o tym—nie wiemy, czy odrośnie bez innych ryzyk w grze.>",
"17698": "Nie potrafiłem dokładnie rzec czemu,",
"17699": "Lecz miałem to uczucie, że wynik odcięcia ramienia Gregora wewnątrz Symbolicznego nie będzie tak prosty jak nowe robacze ramię odrastające z pnia.",
"17700": "Tak, to miejsce ma być jakimś sortem mentalnego... hm, dziwnego miejsca, w którym nie powinniśmy się bawić, prawda? Zgaduję, że to zabija układ, wtedy.",
"17701": "Jeśli jest inny przedmiot, który byście byli skory przyjąć w zamian—",
"17702": "Nic innego teraz nie zdoła, słyszycie? Nie po tamtym pysznym podmuchie waszego robaczo-robaczego aromatu, słyszycie?!",
"17703": "Drugi-najwyższy stopień w kuchni, powszechnie określany jako zastępca lub asystent szefa kuchni.",
"17704": "<Ona nie słucha rozumu wcale...>",
"17705": "Dobrze! Po prostu będę musiała zapewnić, że przyczynicie, czy chcecie, czy nie, słyszycie?!",
"17706": "Oddajcie robacze ramię, słyszycie?!",
"17707": "O, świetnie... Prosto do rozbijania ona idzie.",
"17708": "Dokładnie, słyszycie? Nikt nie przewyższa mnie poza Boucher, słyszycie?",
"17709": "<Całkiem większa szykanka niż oczekiwałem... mimo wyglądów.>",
"17710": "<Wtedy może ona wie, gdzie jest Złoty Kokon?>",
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
print(f"parts_117.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
