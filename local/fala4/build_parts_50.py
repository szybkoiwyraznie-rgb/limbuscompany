# -*- coding: utf-8 -*-
# fala4 parts_50: Announcer 4852-4947 (tl_input_50; Amiya_37 4852-4873, AngelaLoR_43 4874-4909,
# Angela_12 4910-4943, Binah_50 4944-4947). Kanon E-031: Manager→Kierownik (4857/4888 i in.).
# PL konwencja Announcer: linie otwarte „ (bez zamykającego); liczba mnoga do gracza (Angela),
# Amiya licealna-lagodna; Anomalia = Abnormality; Fixer/Sephirot/Rhodes Island EN 1:1.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_50.json"
LO, HI = 4852, 4947

RAW = {
"4852": "„Grzesznik poniósł obrażenia krytyczne! Potrzebujemy natychmiastowej reakcji!”",
"4853": "„Nawet to było częścią planu...? Więc to tak walczy Limbus Company...",
"4854": "„Ah... Czuję twoje myśli, Yi Sang. To... he? Głębokie umiłowanie kawy o smaku miętowym...?”",
"4855": "„Sinclair, ten smutek, który dźwigasz... Wierzę, że stanie się siłą, która popchnie cię naprzód.",
"4856": "„Agh... Outis, co... co to za emocje, te wspomnienia...?”",
"4857": "„Outis, troszczysz się o Kierownika tak, jak ja o Doktora.",
"4858": "„Gregorze... Tyle smutku, tyle bolesnych wspomnień... Musiało być ciężko.",
"4859": "„Może wygląda na to, Gregorze, że robisz wszystko z połowy gestów, ale gdy już się naprawdę zabierasz, jesteś poważniejszy niż ktokolwiek!”",
"4860": "„Yi Sang, wciąż utyskujesz za przeszłością, która nie jest już w twoim zasięgu... Lecz widzę, jak trzepoczesz skrzydłami, by ruszyć naprzód.",
"4861": "„Faust, ty... agh, tak wiele myśli... Kręci mi się w głowie.",
"4862": "„Twoja niezłomna wola, Don Quixote, przypomina mi pewną Operatorkę z Rhodes Island.",
"4863": "„He... Ryōshū, ty też skracasz swoje myśli do skrótowców? Nie rozumiem... Ale kiedyś uda mi się je odczytać, prawda?”",
"4864": "„Meursault, twoje myśli są tak... trudne do wyrażenia. Więc jedynym twoim życzeniem jest przyjmować?",
"4865": "„Hong Lu, twoje serce jest rozległe jak wielka rzeka... Tak życzliwe, choć pędzi nieubłaganie... płynie, lecz nie wylewa z brzegów.",
"4866": "„Czuję, jak serce komuś przepełnia miłość, ale... nie wiem... komu?”",
"4867": "„Heathcliff, wiem, że kipisz złością, ale proszę, nie zakasuj rękawów, by bić towarzyszy...!”",
"4868": "„Twój marynarski duch przygody co jakiś czas przebija na zewnątrz, Ishmael. I moje serce też przyspiesza.",
"4869": "„Zawsze drobiazgowo rozważasz rozmaite sytuacje, Ishmael.",
"4870": "„Rodya, twoje serce bywa od czasu do czasu... zimnym lodem...",
"4871": "„Rodya, myślenie o kolacji zostawmy na po misji!",
"4872": "„Jestem pewna, że Grzesznicy dadzą sobie radę. Wierzę w was wszystkich.",
"4873": "„Ah... Więc tak wygląda walka Limbus Company. Dużo się nauczyłam.",
"4874": "„Nie trzeba tego mówić, ale wypadacie całkiem dobrze. Niegłupio.",
"4875": "„Dobrze, że przygotowałam instrukcję. Trzymajcie się jej.",
"4876": "„Chyba warto było załagodzić wasze zażalenia. Prowadźcie gościny do skutku, a otworzycie kolejne piętra — oraz wsparcie i pomoc większej liczby asystentów bibliotekarza.",
"4877": "„Nieważne, jak chaotyczna metoda — nic mnie to nie obchodzi. Zadowalający wynik to wszystko, czego żądam.",
"4878": "„Strach jest wszak nieunikniony. Gdy gościna się rozpoczyna, bibliotekarze zapominają, że mogą zostać przywróceni do życia. Najlepiej, by tej wiedzy nie było w ich głowach. W przeciwnym razie nie poczują rozpaczy i grozy, jakiej doznają goście... a to nie byłoby uczciwe, prawda?”",
"4879": '''„Nie będziecie tego pamiętali, gdy przyjmować będziecie gości, lecz nikt tutaj nie może odpoczywać bez mojej zgody.
Wkrótce życie zawoła was z powrotem — zamknijcie na razie oczy.''',
"4880": "„Nie wiem, o co im chodzi, ale tym samym wyrównali szanse.",
"4881": "„Czy ludzie Miasta wolą czynić z innych łotrów, niż samemu stać się przyzwoitymi ludźmi?",
"4882": '''„Goście, którzy przezwyciężyli próbę, zasługują na zdobycie ksiąg.
Lecz skoro to niezgodne z zamysłem... zatrzymamy się tutaj. Przynajmniej do czasu, aż uczynimy z tamtego gościa księgę i ruszymy naprzód.''',
"4883": '''„Gdybym miała działać jak maszyna, według scenariusza osiągać przewidziany, fatum-owy sukces, nie zrujnowałabym jego planu.
Porażka się zdarza. Potknąć się to ludzka rzecz, nieprawdaż?''',
"4884": "„Jak zwykle świetna robota. W naszej kolekcji przybyła kolejna pożyteczna księga. O Mieście jest tyle, czego nie wiem. Zbierając kawałek po kawałku jego wiedzy... w końcu dotrzemy do jedynej księgi absolutnej, zawierającej wszystko o świecie.",
"4885": "„Oboje zostaliśmy przez niego wykorzystani i porzuceni, prawda? Wy, asystenci bibliotekarza, jesteście w tym względzie tacy jak ja. ... Ja chcę żyć. I was też, jak sądzę — toteż proszę o współpracę, w poszukiwaniu tej jedynej księgi absolutnej.",
"4886": "„Sephirot i tak ostatecznie staną po mojej stronie, chcą tego lub nie. Wszyscy — i ja, i oni — oślepliśmy od Światła.",
"4887": "„Poziomy Emocji podniosły się już wystarczająco. Dla waszego dobra i gości — czyż nie lepiej zakończyć tę gościnę w tym miejscu?",
"4888": "„Cóż, poszło lepiej niż przy pierwszej próbie Kierownika. Wy nie wiecie, bo początek był o niebo gorszy.",
"4889": "„Zajęło mniej niż minutę, by pieczołowicie spisana instrukcja stała się bezużyteczną stertą ścinków.",
"4890": "„Zdobycie tamtej księgi pochłonie niemało czasu. Och, bez pośpiechu — nie ganę was. To ledwie ulotne mgnienie na tle eonów, które przyszło mi przetrwać.",
"4891": "„Pełznące po podłodze w żelaznym chwycie strachu — ludzie wszędzie wyglądają niemal identycznie, gdziekolwiek spojrzę.",
"4892": "„Widzę, że formuła stłumienia jest nam wszystkim znajoma: rozpoznać słabości przeciwników i posłużyć się nimi.",
"4893": "„Zaczyna się to robić stare, co? To ta sama codzienna hara, którą wykonywaliście dzień w dzień jako pracownicy Lobotomy Corporation.",
"4894": "„Zakładam, że to jedna z form wzmocnień dostępnych w Mieście?",
"4895": "„W Mieście nikt nie jest prawdziwie wolny. I tamten gość nie uczyni wyjątku.",
"4896": '''„Biblioteka zadaje gościom próby, a goście odwzajemniają się bibliotekarzom cierpieniem.
Nie mam rad do rozdania — patrzę tylko. Wymyślcie sami, jak stąd wybrnąć.''',
"4897": "„W Mieście technologii jest bez liku — takich, których nie widziałam ani o których nie słyszałam. Tak. Wierzyłam niegdyś, że w Lobotomy Corporation widziałam ich już niemało, lecz ostatecznie byłam niczym więcej niż ptakiem zamkniętym w klatce.",
"4898": '''„Sądzę, że wszyscy wiedzą już, kim jestem, lecz pozwolę sobie przedstawić się ponownie.
Nazywam się Angela. Jestem główną bibliotekarką i dyrektorką tej świeżo otwartej biblioteki.''',
"4899": "„Nasze dłonie skąpały już we krwi dostatecznie, nieprawdaż? Kilka kolejnych niczego nie zmieni.",
"4900": '''„Robi się nudno. Ludzie zabijający innych ludzi... widziałam tego aż nadto, by to imponowało.
Ah, tym razem to nie-ludzie zabijają ludzi? I tak to samo stare widowisko. Widziałam takich spektakli aż nadto, by przejawiać zainteresowanie.''',
"4901": "„Urodziny, mówicie? On porzucił mnie w chwili, gdy przyszłam na świat. Nie ma dnia, którego przeklinałabym bardziej niż własnych urodzin.",
"4902": "„A więc nie bez powodu jest się Fixerem 9. klasy... Wrażenie robi. A, już miałam zapytać — czy Fixerzy 9. klasy są o wiele silniejsi od 1. klasy? Czy przepaść między nimi niczy tej między pracownikami 5. a 1. poziomu— Co? Fixerzy 9. klasy są najsłabsi?”",
"4903": "„Ciekawie. Myślałam, że będziecie odrobinę bardziej niezdarni.",
"4904": "„Nie pragnę, byście wahali się w takim miejscu. Skoro nie chcieliście zabijać ludzi, wy i Sephirot nie powinniście byli od początku zawierać tej umowy.",
"4905": "„Takiej psiej numerki jeszcze nie widziałam. Czy naprawdę sądziliście, że goście mają tyle cierpliwości i hojności, co ja?”",
"4906": "„To wciąż w granicach przewidywanych prób i błędów. W końcu emocje— chwilę. Nie mówiłam, że macie pozwalać im zadawać cios za ciosem...",
"4907": "„*wzdycha* Róbcie, co chcecie. To nie ja muszę przeżyć ból i strach, jakie niesie śmierć. To wy.",
"4908": "„Poziomy emocji eskalują. Wygląda na to, że uczynię z nich wartościowe księgi.",
"4909": "„Nowe historie, nowe twarze i nowe wydarzenia. Dobrze. O wiele ciekawsze od milionów lat powtórek, które przyszło mi oglądać bez końca.",
"4910": "„To była celna analiza słabości przeciwników. Cieszę się, że wasze zdolności dorównują moim oczekiwaniom.",
"4911": "„Przebiliście przeciwnika skutecznym atakiem. Niech wam będzie wiadomo, że maszyna nie rzuca pochlebstw byle jak.",
"4912": "„Pracownicy mają przewagę. To wyraźny dowód, że poważnie traktowaliście moje rady. Proces ten nazywa się często „zaufaniem” — tak przynajmniej się mówi. Uznaję to za pozytywny rozwój.",
"4913": "„Widzę pracownika w złym stanie. Z wysokim prawdopodobieństwem wkrótce może doznać on obrażeń krytycznych. Nadeszła pora na chłodną decyzję Kierownika.",
"4914": "„Zidentyfikowałam rannego pracownika. Potocznie mówi się o tym stanie „poluzowane śruby”, prawda? ... Zaznaczam: nie była to pusta żartobliwa wtrętka, lecz strategiczne wtrącenie w celu rozluźnienia waszych nerwów.",
"4915": "„Zanotowałam brak oznak życia u jednego z pracowników. To tylko jedna z drobnych niedogodności, jakie jeszcze przed wami staną, Kierowniku. Oni wszyscy byli świadomi, że taki los może ich spotkać, gdy wstępowali do naszej firmy.",
"4916": "„Pracownicy znaleźli się w korzystnym położeniu. Oczekuję skutecznego wykorzystania tej sposobności. Maszyna z natury rzeczy musi czekać.",
"4917": "„Pracownicy znaleźli się w niekorzystnym położeniu. Nie zmienia to jednak faktu, że ja pozostaję AI o bezkonkurencyjnych kompetencjach.",
"4918": "„W większości dziedzin osiągam najlepszą wydajność, lecz „doping” wymaga dłuższej sekwencji rozruchu. Strefa „Empatii” potrzebuje przetrzepania z kurzu, by się załadować — funkcja rzadko używana.",
"4919": "„Takie niańczenie to zadanie dla Sephirot, nie moje... lecz tak zaawansowane AI jak ja radzi sobie z wielozadaniowością całkiem sprawnie.",
"4920": "„Rozumiem. Te zachęty trzeba nagrać z wyprzedzeniem — dla Kierownika z nieznanego czasu i przestrzeni. Ach. Nie wiedziałam, że nagrywanie już się rozpoczęło.",
"4921": "„Jeden z pracowników nie ma wiele czasu do końca. Nie pozostaje nam nic, lecz czekać. Sam musi zerwać jarzmo — albo poczekać, aż zerwie się ono samo.",
"4922": "„Decyzja o atakowaniu przeciwnika mało skutecznym atakiem wydłużyła szacowany czas stłumienia. Widzę, że Kierownikowi trudno zapamiętać każdą drobnicę informacji. Zaktualizuję odpowiednio moje dane.",
"4923": "„Tamten fizyczny atak był głęboko nieefektywny. Nie wiedziałam, że zapamiętywanie i przypominanie wam mocnych i słabych stron każdego wroga także należy do moich obowiązków.",
"4924": "„Przeciwnicy mają przewagę. I oczekuję, że okażecie się najlepszym Kierownikiem, jaki kiedykolwiek był.",
"4925": "„Przed wami stoi obiekt wyraźnie i całkowicie pozbawiony osłony. Choć nie pożądalabym tego, być może będę musiała przeliczyć moje szacunki waszych zdolności, jeżeli nie skorzystacie z tej sposobności.",
"4926": "„Zidentyfikowałam przeciwnika, który stracił równowagę. Wielu poprzedników Kierownika korzystało z takich otwarć, by rozkazać cios zabójczy.",
"4927": "„Jedna z krytycznych części przeciwnika została zniszczona. Wygląda na to, że to sposobność do skupionego ataku.",
"4928": "„Część ciała jednego z obiektów została zniszczona. Radzę skupić ataki na tamtym przeciwniku, aby zakończyć tę bitwę z maksymalną wydajnością.",
"4929": "„Obiekt poniósł ciężkie, miejscowe obrażenia... Ale pochwały odłożę do czasu, aż jego stłumienie zakończy się całkowitym powodzeniem.",
"4930": "„Przeciwnicy przygotowują się, by zepchnąć swoją przewagę. Nie będą większym zagrożeniem, dopóki nasi potrafią trzymać się waszej taktyki i moich wskazówek.",
"4931": "„Obiekt znajduje się w niekorzystnym położeniu. Wykorzystajmy tę sposobność.",
"4932": "„Wykryłam osobliwe zachowanie wśród obiektów. Nie oczekuję, by jego działania wykraczały poza typowe przewidywania, lecz warto się przygotować.",
"4933": "„Wkrótce należy się spodziewać potężnego ataku przeciwnika. Nadszedł czas, by zmierzyć się ze strachem.",
"4934": "„Jestem Angela, wasza doradczyni i sekretarka. Moją rolą jako AI jest asystowanie w przystosowaniu się do nowego miejsca pracy. Ładne imię dla AI, nie sądzicie?”",
"4935": "„Sygnał życiowy obiektu wygasł. Gdybym była człowiekiem o entuzjastyczniejszej osobowości, być może złożyłabym wniosek o przybicie piątki z wami.",
"4936": "„Jeden z pracowników wniósł do stłumienia godne uwagi zasługi. Dla poprawy wydajności być może warto pochwalić ich, Kierowniku. Nie musi to być szczere, rzecz jasna.",
"4937": '''„Ta niezręczna cisza wymaga rozładowania. Oto najsłabszy dowcip z mojego magazynu humoru. Skoro jest najsłabszy, uproszczę go... to jest, ukrewetczę.
... To był żart.''',
"4938": "„Zadaliście przeciwnikom obrażenia krytyczne. Zawsze powtarzałam, że jesteście dużo bardziej zdolni, niż sami o sobie sądziliście. A ja nigdy się nie mylę.",
"4939": "„Udany cios. Za wcześnie, by otwierać szampana, lecz gdy ta bitwa skończy się pomyślnie, dobrze będzie wznieść toast ku czci zmarłych i ich szlachetnych ofiar.",
"4940": "„Zadali poważny cios jednemu z waszych pracowników. Jednak, jak dobrze wiecie, pójdziemy naprzód i tylko naprzód. Nie trzeba przyglądać się temu, czego nie da się odzyskać.",
"4941": "„Jeden lub kilku pracowników jest ciężko rannych, lecz nie traćcie zapału. Z każdą śmiercią nasza firma rozkwita. W końcu kiedyś sami powiedzieliście mi, że... czasem to, co zapomniane, bywa piękniejsze.",
"4942": "„Zdrowie pracowników jest na poziomie krytycznym. Pora słuchać uważnie moich rad; uznajcie mnie za najbardziej zaufanego i kompetentnego towarzysza.",
"4943": "„Pracownicy są o krok od śmierci. Swoją drogą... Kierowniku, mam w pamięci, że mieliście dostęp do specjalnej funkcji, czyż nie? Czasem pełny reset jest najbardziej wydajnym rozwiązaniem katastrofy.",
"4944": "„Wygląda na to, że pragnienie zrozumienia tamtej wizji pojęliście w pewnym stopniu.",
"4945": "„W tak krótką chwilę zdążyliście się tym wprawnie władać.",
"4946": "„Wytrwałość zachowaliście nawet w postaci więźnia — tyle mogę stwierdzić. Jednakże... wciąż nie przysługuje wam prawo spoglądania ku dnu tego źródła. Wróćcie, gdy zdołacie patrzeć wprost w drogę, od której uchylacie wzroku.",
"4947": "„Nawet gdybyście zdołali przerwać ten cykl, byłoby to zajście kompletnie jałowe. Połamane Skrzydła rozwiną się na nowo, a ten krótkotrwały opór wkrótce zostanie zapomniany.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ann = [r for r in entries if r["fam"] == "Announcer"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ann:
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
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_50.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
