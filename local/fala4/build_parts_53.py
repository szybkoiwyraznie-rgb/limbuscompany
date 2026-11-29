# -*- coding: utf-8 -*-
# fala4 parts_53: Announcer 5140-5235 (tl_input_53; DetectiveTrio_35 5140-5171,
# DonQuixote_21 5172-5200, Emporium_55 5201-5232, EpiSode_7 5233-5235).
# Kanon: akronimy Ryōshū EN 1:1 (F.F./S.U./P.F./M.E.H./T.A.B./W.A.H./W.A.T.C.H.),
# ekspansje akronimów transkreowane na polskie słowa o tych samych inicjałach;
# Manager Esquire → Dostojny Kierowniku Esquire (E-031); Grand Magasin Sisyphe/Le Noir/
# Le Rouge/Mannequin/Python EN 1:1; Złota Skóra/Złota Żywica; „I nie było już nikogo”.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_53.json"
LO, HI = 5140, 5235

RAW = {
"5140": '''„- Ah~ To ja bym się totally domyśliła, ta zagadka to moja półka... A wy już ją rozwiązaliście!
„- Łatwo było przeoczyć, jeśli się nie przyglądać. Jak mądrze~''',
"5141": '''„- Oczywista słabość. Płaski charakter.
„- Au, to istotnie aż too elementarne, nie? Robi się nudną sprawę.''',
"5142": '''„- A jak oceniacie ich szanse, Ryōshū?
„- F.F. Nie najgorzej.
„- Miały kłopoty, ale jestem pewna, że dotrą do końca!''',
"5143": '''„- Sądząc po sytuacji, rozwiązanie wygląda na niemożliwe... ale my przecież przez cały czas przepychamy się przez niemożliwe, nie?
„- Wierzę więc, że wygramy, mimo wiary, że nie wygramy.
„- Oboje macie takie chłodne podejście~''',
"5144": '''„- Dziwne... Ten atak nie wyglądał, by mógł tyle zadać.
„- Może to atak czegoś niewidzialnego.
„- Ludzie, nie teraz! Mamy problem.''',
"5145": '''„- Kolejny z tzn.
„- Neeee... W tym tempie nie starczy nam ludzi do rozwiązania sprawy...
„- Hmm~ Chyba pozostali dadzą radę? Na razie jest czysto. Przynajmniej na razie~''',
"5146": '''„- Och, jak wszyscy się zaszkaili! Nowe olśnienie, może?
„- No wiesz, większy trop dodaje pędu w kroku~''',
"5147": '''„- Sprawa niewykryta.
„- Haa... Czy coś zrobiliśmy nie tak?
„- Czy nie o to chodziło Ryōshū? Mówiła przecież wcześniej, głaszcząc wąsy — „Oczywiste rozwiązania to M.E.H.”.
„- „Miernota, Esencjalnie Hackowska”... dobrze zrozumiałam?''',
"5148": '''„- Co za T.A.B.
„- Uch... nie, to nie było odwrócenie. Czułam, że skończy się źle.
„- Hę? O, chyba nie o „odwrócenie” jej chodziło.
„- Chciałam powiedzieć „Co za Trzepanie i Bukanie”.''',
"5149": '''„- Łooo! Teraz to dopiero <i>sprawa zamknięta</i>!
„- Przewidywalna bitwa. P.F. Nie, gorzej niż pulpówki.
„- Fuhu, wszyscy dziś świetnie się spisali~''',
"5150": '''„- No to pomyślmy. To znaczy...
„- Ach! Chyba nadciągają jacyś wrogowie, może?
„- S.U. Nadciągają.''',
"5151": '''„- Trudne sprawy chodźcie nam zgłaszać, od razu pomóżmy~ 
„- Każda zagadka ma przecież swój trop do rozwiązania!''',
"5152": '''„- ... Zapaliłam papierosa.
„- Hę? Co?
„- To zwrotny moment. Jeden wybór rozstrzygnie, jak ta historia się skończy. Puf... idealna pora, by spalić dobre cygaro.''',
"5153": '''„- Zebrałaście tyle tropów, a wyciągnęliście taki „wniosek”? Miernota.
„- To może pokaż, jak byś to rozgryzła, co? Ryōshū.
„- F, nie. Ja nie robię spoilerów.''',
"5154": '''„- Zaraz, co...? To nie to?
„- To jak wciskanie pięciokątnego klucza w trójkątną dziurkę od klucza~
„- Hm. Każdy klucz stanie się kluczem uniwersalnym, o ile stoi za nim dostateczna siła.''',
"5155": '''„- Czy pozostaje nam jeszcze jakakolwiek nadzieja?
„- Sprawa była złamana od fundamentów. Przewróćcie całość do góry nogami i układajcie od nowa.
„- No właśnie. Może szukanie innej drogi to tutaj właściwa odpowiedź.''',
"5156": '''„- Ach! Czy ktoś poświęcił im trochę czasu?
„- Nie widzisz? Ktoś im przywalił tak, że padły, i już~''',
"5157": '''„- Damy i gentlemanowie, dowody mówią same za siebie... A zatem tam leży odpowiedź! Rozwalcie tę część na oścież!
„- Ooo~ Czytałam ten sam cytat z książki, którą pożyczam ostatnio! Jak wspaniała rekonstrukcja!''',
"5158": '''„- Próżne, zgniłe naśladownictwa „sztuki” spoczywają zwykle na chwiejnym gruncie.
„- Aha, czyli rozbicie jednej części w końcu zawali całość. O to mówisz, prawda?
„- Puf. Zgadza się.''',
"5159": '''„- Nagle robi się ciężko...
„- Może odpalili tajne urządzenie.''',
"5160": '''„- Zwolnili całkiem, zgodnie z przewidywaniami.
„- F, czas na rzeź.
„- Możemy trzymać się detektywistycznego żargonu i nazwać to „zamknięciem sprawy”, Ryōshū...? No dalej, wyglądasz jak trzeba, z fajną fajką i resztą.''',
"5161": '''„- ... No cześć! To ja znam. Zwykle w takich historiach, jeśli bohater nie zrobi wszystkiego idealnie... umiera każdy!
„- He. Przereklamowane.
„- To gdzieś musi się kryć trop, nie?''',
"5162": '''„- To... wygląda niebezpiecznie!
„- Zero zapowiedzi. Zbyt nagle.
„- Hmm~ Czyż nie byłoby miło, gdyby każdy problem miał zapowiedź jak w powieściach detektywistycznych?''',
"5163": '''„- Nie jesteśmy tu tylko, by rozwiązywać zagadki!
„- Jesteśmy tu, by oglądać tę bitwę i~
„- W.A.T.C.H.
„- Nie! Szczera analizujemy tę sprawę! No dalej, Ryōshū, umówiłyśmy się dziś na koniec ze skrótowcami~''',
"5164": '''„- Ładnie, porządnie załatwiłyście tego wroga!
„- Jestemy teraz o krok bliżej prawdy, nieprawdaż?''',
"5165": '''„- ... I nie było już nikogo.
„- Ale przecież ktoś jeszcze jest?
„- Heh... właśnie dlatego, że to „<i>i już</i> nikogo nie było”.
„- No~ przy takim tempie dojdziemy do punktu, w którym nie będzie już nikogo, prędko!''',
"5166": '''„- No siur~ To właśnie krucz this całej sprawy!
„- W tym tempie rozwiązamy sprawę w oka mgnieniu~ Nie odbiją tych dowodów.''',
"5167": '''„- Czujność zachować. Ta sprawa nie skończyła się.
„- Alerobimy przecież całkiem niezłe postępy, co nie?
„- No, nic złego w odrobinie ekscytacji~''',
"5168": '''„- AAAAA?! W-wszystko w porządku?
„- Ta rana wygląda zbyt poważnie...
„- Oby dowody się nie połamały.''',
"5169": '''„- O, to wygląda dużo gorzej, niż przewidywałyśmy... Może nasze podejście było złe?
„- Nie. To nie my jesteśmy w błędzie. To sytuacja myli się o nas.
„- ... O czym ty w ogóle? Wyraźnie coś poplątałyśmy! Stąd ta wielka rana!''',
"5170": '''„- Co?! Jak to w ogóle się stało?
„- Wow, wygląda, że przez to jedno mgnienie oka każdemu stało się naprawdę coś złego.
„- Kot syty mnóstwem czasu to zrobił. Może.''',
"5171": '''„- W.A.H.
„- Wątłe, Anemiczne, Horrendalne, jasne, jasne... Ale może najpierw wgryziemy się w sedno sprawy? Zobaczmy, co dokładnie to spowodowało.
„- No właśnie dlatego, że są W.A.H. Co jeszcze?
„- Ach...''',
"5172": '''„Twoje dalekowidzące — metaforycznie rzecz biorąc — oczy są istotnie... ach, zakręciły mi się łzy w samych moich oczach!
W jednej z moich ksiąg fixerskich wyczucji znalazłem idealny cytat na taką sytuację. No... zobaczmy...''',
"5173": "„Perfekcyjnie WANDA-FULNY wybór, Dostojny Kierowniku Esquire! Zaiste, twoje oczy widzą prawdziwie!",
"5174": "„Wasze... konie nie upadną, rodacy moi. Choć krwi było wiele, choć oddech się urywał, przewaga zawsze pozostawała w naszym zasięgu.",
"5175": '''„Nie lękajcie się czasem przyklęknąć! Odrobina mej śliny na ranę, a zabliźni się ślicznie, zaiste!
... Mm. Chyba przesadziłem...''',
"5176": '''„... Ja zapamiętam ciebie; jak i Dostojny Kierownik Esquire.
Twój bój był dzielny. Wypatruję twego powrotu z utęsknieniem.''',
"5177": "„... Mm! Dostrzegę wśród was potężną aurę! Jak wam podobały się HISTORIE MĘSTWA TOP 5 do dodania odwagi, wybrane przez waszego wąsatego... to znaczy, przez moją skromną osobę?!",
"5178": '''Choć nie obdarzono mnie darem wymowy tak jak Kapłana, ja... użyję wszelkich starań, by wynieść z waszego serca ciężar.
... Czemu jeszcze bardziej marszczycie w gniewie swoje czoła?''',
"5179": "„Hej, drodzy rodacy! Ustawcie się do bezpośredniego wyzwania! Zwyciężymy tę próbę i ruszymy w pościg za nieskończoną przygodą!",
"5180": "„Nie ustąpimy nigdy, jakiekolwiek niebezpieczeństwo! Ich natarcie blednie wobec naszego płonącego zapału!",
"5181": "„Na tym ostatnim szarżowaniu wisi los bitwy! Choć w tej chwili w kącie, epicka opowieść dzisiejszego zwycięstwa spisana będzie naszą ręką!",
"5182": "„Ho? Na naszych wrogach taki cios zdaje się nie robi wrażenia... Ach, dajecie im szansę na uczciwy pojedynek! Zaiste, prowadźcie się dalej!",
"5183": "„Achm... Achm. Istotnie, głębia twojej mądrości jest... całkiem... niewysłowiona...",
"5184": '''Co byś uczyniła w takiej sytuacji, Ojcze?
... Haha. Chyba nigdy nie był w takiej sytuacji. Hej! To nie koniec, rodacy moi!''',
"5185": "„Wiatry zwycięstwa wieją w nasze żagle! Powalcie tego zachwianego wroga, a ich morale pęknie! SZARŻA!",
"5186": '''Ah, odłamaście część! To przypomina mi przygodę moją sprzed lat, gdy—
Mm.''',
"5187": "„Znaczną część naszego wroga utęskniono z jego ciała! Tylko jeden koniec ich czeka; nu, galopujmy ku ich zagładzie!",
"5188": '''Karmili ich woreczkami krwi, czy co...? N-nie.
Nasi wrogowie stoją tam, pełni zapału! Bądźcie czujni, proszę!''',
"5189": '''„Wasze uderzenie było dla nich jak prysznic zimnej wody dla mnie samej!
Ugh... od samego wspomnienia lekko mi się zwróciło.''',
"5190": '''„Pamiętacie przyciąganie Golibrody z jego obfitością zaskoczeń?!
Przypatrujcie się bacznie, szeroko otwarte oczy, a niech taka nieuczciwość was nie omami!''',
"5191": '''Tak jak Dulcinea z rozmachem szykowała finał swojej Parady...
Lecz ja już wiedziałam, że nadchodzi, więc niewiele mnie to ruszyło. ...A zatem! Nie zadręmy się taką chytrzością! Przygotujcie się należycie, proszę!''',
"5192": "„Hmhm! Szczernie pragnęłam sama uczestniczyć w takim nagrywaniu! Gotowa jestem podjąć takie obowiązki!",
"5193": "„Morale naszych wrogów spadło wprost do błota! Nikt nie zawróci nas z drogi!",
"5194": "„UUUUAAA! Jeden jedyny cios, a podziw ten wywrócił mi żuchwę!!!",
"5195": "„C-co to był za cios?! To było poganianie w proporcjach najprawdziwie monumentalnych...!",
"5196": "„Aha, dokumentuję ten najwspanialszy cios, albowiem tak monumentalne uderzenie musi zostać później opowiedziane wśród naszych!",
"5197": '''F-fi...
Agh... Ojciec zmógłby owego głupca zgładzić w mgnieniu oka...''',
"5198": '''„Ich natarcie było raczej bezlitosne... Lecz niech wasze serce nie ustaje, a przeżyjemy kolejny dzień!
Zaiste, jakżeciek wiedzieć wynik bitwy bez ani jednej próby?!''',
"5199": "„Ty arogancki— Achm! Ich plugawa chytrość jest jedynie ulotną męką! W końcu to my zwyciężymy i połamiemy ich włócznie!",
"5200": '''„Nigdy jeszcze nie wybraliśmy się na przygodę bez niebezpieczeństwa! Lecz na końcu każdej opowieści to my zawsze dzierżyliśmy zwycięstwo!
Zaiste, to opowieść o naszej własnej historii!''',
"5201": "„Każdy towar Grand Magasin Sisyphe prezentowany jest w tym sezonie w formie i na miejscu najlepiej mu odpowiadających.",
"5202": "„Dla wygody naszych klientów ekspozycja Mannequinów i trasy przejść są na nowo uregulowane w każdym sklepie.",
"5203": "„Teraźniejszość szyta według przeszłości. Przyszłość utrzymana w kształcie dziś. Grand Magasin Sisyphe kwitnie w tym sezonie, jak zawsze, dzięki wartościowemu i cennemu konsumpcji naszych klientów.",
"5204": "„Miło nam poinformować, że wyprzedany asortyment ponownie jest dostępny w sprzedaży.",
"5205": "„Aby zachować bezpieczne i wyrafinowane doświadczenie zakupowe, prosimy zdeponować wszystkie złote akcesoria w skrytce lub zabezpieczonej szafie na wartościowe rzeczy. Ruchomość utracona może zostać przeniesiona do nowej własności.",
"5206": "„Chcemy przekazać ogłoszenie z Centrali Zaginionych Dzieci na 4. piętrze. Klientów poszukujących zaginionych dzieci zachęcamy do powrotu do domów.",
"5207": "„Strefa Gastronomiczna organizuje wyprzedaż limitowaną przed końcem sezonu. Klientów tęskniących za nostalgicznym smakiem zapraszamy na poziom -1.",
"5208": "„Na terenie domu towarowego palenie dozwolone jest wszędzie poza miejscami, gdzie jest ono zakazane. Polityka ta ma na celu prewencję pożarów. Liczymy na współpracę klientów.",
"5209": '''„Dziękujemy za kolejny sezon wielkodusznego patronatu.
*westchnienie* ... A wy, ludzie, miejmy nadzieję, że kiedyś zdołacie się znowu wspiąć.''',
"5210": "„Życzymy udanych zakupów w kolejnym sezonie.",
"5211": "„Kolekcja Le Noir w tym sezonie zbudowana jest wokół stonowanych barw i precyzyjnej krawieckiej roboty. Klientów pragnących kroju ściskającego serce zapraszamy do Contemporary Hall Le Noir na 1. piętrze.",
"5212": "„Sezonowa, limitowana kolekcja pasków Le Rouge wydobywa w ostrości smukłe linie skóry i kości. Klientom zainteresowanym krojem tak wyrazistym, jak przecinające się krzywe, polecamy Contemporary Hall Le Rouge na 1. piętrze.",
"5213": "„Uwaga, prosimy. Sezon Python wkrótce dobiegnie końca. W następnym sezonie dołożymy wszelkich starań, by zaoferować jeszcze wspanialsze doświadczenie. Dziękujemy.",
"5214": "„Przygotowany zapas tego produktu został w całości wyczerpany.",
"5215": "„Wykryto nieprzewidziane uszkodzenia na wybranych Mannequinach i ekspozycyjnych ensemble'ach. Działanie sklepów na 3. piętrze zostanie czasowo zawieszone, aż przywrócone zostaną ich wyglądy.",
"5216": "„To piętro notuje duży ruch klientów, więc kontakty z Mannequinami zdarzają się często. Dla płynnego przepływu prosimy o niewstrzymywanie się w korytarzach.",
"5217": "„Dla podniesienia elegancji naszych ekspozycji wybrane Mannequiny otrzymują sezonowe stylizacje. W trakcie ich ubierania ich ruch pozostaje ograniczony. Dziękujemy za cierpliwość.",
"5218": "„Zwroty i wymiany mogą nie zostać przyjęte, jeśli towar nie znajduje się w oryginalnym stanie z przymocowaną Złotą Skórą.",
"5219": "„Uwaga, prosimy. Udając się do sklepu w celu zwrotu towaru, prosimy zabrać ze sobą Złotą Żywicę lub Złotą Skórę o zawartości i czystości równych oryginalnemu towarowi.",
"5220": "„Nowy sezon kończy oczekiwanie każdego klienta. Drabiny można odtąd używać do wznoszenia się i zniżania. Aby uniknąć przypadkowych upadków, prosimy uważać, by nie mylić drabin z eskalatorami, pochyłościami i innymi konstrukcjami.",
"5221": "„Meble, które przeżyły swoją użyteczność, prosimy zwracać do Halli Meblowej na 4. piętrze. Aby nie zabłądzić w drodze zwrotu, prosimy iść za przelewającym się światłem słonecznym.",
"5222": "„Uwaga, prosimy. Na 3. piętrze trwają korekty układu związane z wejściem nowej marki. Niektóre urządzenia mogą już nie znajdować się tam, gdzie wskazuje obecny katalog. Prosimy o czujność wobec otoczenia.",
"5223": "„Do korytarzy mocno przelewa się obecnie światło słoneczne. Klientom bez parasoli radzimy pozostać w sklepach. Przypominamy także, że fizyczny kontakt między klientami a Mannequinami jest wzajemnie dozwolony.",
"5224": "„Najserdeczniejsze powitanie kierujemy do cenionych gości Grand Magasin Sisyphe odwiedzających nas dziś. Grand Magasin Sisyphe zawsze z pełnym zaangażowaniem ceni każde doświadczenie, jakie nasi klienci nabywają w naszych murach.",
"5225": "„Klientów pragnących odzyskać materiał odzieżowy z podłogi zapraszamy do Strefy Gastronomicznej na poziomie -1.",
"5226": "„Trwają obecnie przeglądy Poziomu Prestiżu klientów, których historia zakupów spełniła wymagany próg.",
"5227": "„Ze względu na częste kontakty między klientami a Mannequinami na wybranych witrynach sklepowych wkrótce zamontowane zostaną zasłony. Prosimy o uwzględnienie tego przy zakupach i oglądaniu ekspozycji.",
"5228": "„Dla jeszcze przyjemniejszych zakupów regulujemy liczbę Mannequinów w wybranych sklepach. Odzyskane Mannequiny zostaną przeznaczone na materiał odzieżowy lub odstawione osobno na podziemnym parkingu.",
"5229": "„Klientom, którzy pozostali w tyle za aktualnymi trendami, ogranicza się wstęp do niektórych sklepów oraz przemieszczanie między piętrami.",
"5230": "„Prosimy przyjąć informację, że Grand Magasin Sisyphe oferuje usługę poprawek, która czyni z klientów towary. Jeśli budżet na gałki oczne jest ograniczony albo pozostaliście w tyle za najnowszymi trendami mody, zapraszamy do przerobienia na produkty.",
"5231": "„Duża liczba klientów powoduje obecnie zator na eskalatorach.",
"5232": "„Usługa może ulec opóźnieniu. Klientów zabiegających o szybszy przejazd prosimy o polubowne porozumienie z Mannequinami.",
"5233": '''„- Zwycięstwo taktyki.
„- O, niezły manewr. Kim ty w ogóle jesteś — Kierownikiem czy Dowódcą?''',
"5234": '''„- Ocena skuteczności ataku... Pozytywna!
„- Psyche, prosto w cel!''',
"5235": '''„- Znów przejęliśmy inicjatywę.
„- Widocznie presja naprawdę dobrze motywuje.''',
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
print(f"parts_53.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
