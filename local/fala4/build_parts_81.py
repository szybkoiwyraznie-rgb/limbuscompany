# -*- coding: utf-8 -*-
# fala4 parts_81: RPGSystem 204 seq (12526-12734) — choice'y + common a1c10p1/p2/p3.
# Kanon: Kierownik Wykonawczy (Outis do Dantego), Dante masc (a1c10p3 canon
# „podjąłem decyzję"), Kierownik/Kierowniku, Palce, Fikserzy, Fuhu, Noir/Rouge
# EN 1:1, akronimy Ryōshū (G.G./C.H./M.Y.H./T.L., S.C.) EN 1:1, Mannequiny,
# Matka, ■ kopiowane 1:1 z EN.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_81.json"
LO, HI = 12526, 12734

RAW = {
"12526": "Czy możesz nam jeszcze raz powiedzieć, gdzie jesteśmy?",
"12527": "Jaka jest twoja relacja z Demianem?",
"12528": "Co ty właściwie jesteś za istota?",
"12529": "Pogadamy sobie później.",
"12530": "Zerknąć.",
"12531": "Nie.",
"12532": "Dobrze, pomóżmy Mannekinom dotrzeć do wyjścia.",
"12533": "Potrzebujemy trochę czasu do namysłu.",
"12536": "Rozpruć Kołyskę.",
"12537": "Pomyśleć nad tym jeszcze chwilę.",
"12538": "Przeciąć.",
"12539": "Przejść obok.",
"12540": "Wziąć.",
"12541": "Nie brać.",
"12542": "Tym większym stanie się twoje ja.",
"12543": "Tym większym stanie się nasze my.",
"12544": "Tym wyższą stanie się jego cena.",
"12545": "Zostanie przywdziane.",
"12546": "Zostanie wyprzedane.",
"12547": "Zostanie ukończone.",
"12548": "Pożreć żądzę.",
"12549": "Pożreć radość.",
"12550": "Pożreć miłość.",
"12551": "Zostawić.",
"12552": "Zamurować ją w ścianie.",
"12553": "Pozbyć się jej.",
"12554": "Wejść.",
"12555": "Nie wchodzić.",
"12556": "Spojrzeć przez szczelinę.",
"12557": "Spojrzeć na Matkę.",
"12558": "Bliżej.",
"12559": "Patrzeć.",
"12560": "Wejść.",
"12561": "Nie wchodzić.",
"12562": "Iść.",
"12563": "Nie iść.",
"12564": "Damy ci rękę Gregora.",
"12565": "Damy ci kości na rosół.",
"12566": "Damy ci masę gałek ocznych.",
"12567": "But",
"12568": "Wzgórze",
"12569": "Drabina",
"12570": "Wyjść.",
"12571": "Nie wychodzić.",
"12573": "Prząść",
"12574": "Barwić",
"12575": "Klikac na oślep",
"12576": "Nie mamy nic do dania.",
"12577": "Damy ci nożyczki.",
"12578": "Damy ci masę gałek ocznych.",
"12579": "Możesz powtórzyć?",
"12580": "Iść łatwą ścieżką.",
"12581": "Próbować dalej.",
"12582": "Dante. Doskonale zdaję sobie sprawę, jak ciężkie okoliczności na nas cisną... Czyż nie należałoby pośpieszyć się z odnalezieniem Meursaulta?",
"12583": "Z mojej strony dalsze wyjaśnienia są zbędne.",
"12584": "Jest jeszcze coś, co chcesz sprawdzić? Załatmijmy to zwinie i ruszajmy. Musimy jak najszybciej odnaleźć Meursaulta.",
"12585": "*puff* Trudno o porządny odpoczynek, gdy wiem, że jeden z nas może właśnie przeżywać najgorszą rzecz, jaka tam jest. Ruszajmy, jeśli wy bracia już się wyśpieliście.",
"12586": "Myślisz, że z Meursaultem wszystko w porządku? Rzucony sam na sam w takie dziwne miejsce... Każdy by się pogubił i przerażał.",
"12587": "<Chyba... nie sądzę, by czuł się zagubiony i przestraszony... Ale tak, najlepiej pośpieszyć się z jego odnalezieniem.>",
"12588": "Fuhu... No to ruszamy!",
"12589": "Sinclair wciąż ciężko dyszy, najwyraźniej gniew jeszcze go nie opuścił.",
"12590": "Um... Kierowniku... Nie powinniśmy raczej pośpieszyć się z szukaniem Meursaulta?",
"12591": "Czyż nastała pora, byśmy wznowili naszą przygodę? Zaprawdę, zawsze stoję w pełnej gotowości!",
"12592": "Cholera jasna...",
"12593": "Heathcliff nerwowo chodzi tam i z powrotem.",
"12594": "A, znowu się przemieszczamy?",
"12595": "Jeśli Kierownik Wykonawczy wciąż czuje zmęczenie, proszę odpocząć dłużej. Wystarczy rozkaz, a ja, Outis, wydzielę oddział poszukiwawczy i...",
"12596": "<Wszystko w porządku. Powinienem iść z wami.>",
"12597": "Jak przystało na Kierownika Wykonawczego. Jest wzorem dla każdej jednostki pod twoim dowództwem...",
"12598": "Outis zalewa mnie pochwałami. Nie wiedziałem, że publiczne toalety mają też prysznice.",
"12599": "W polu widzenia pojawia się płonąca głowa zegara. Ani ubiór, ani wskazówki zegara nie różnią się od zwykłego stanu.",
"12600": "*puk* *puk*",
"12601": "Jest ktoś? Nie ma nikogo~?",
"12602": "<Drzwi są zamknięte... Czy nie ma nikogo w środku?>",
"12603": "Clock. M.Y.H.",
"12604": "Zegar, podaj głowę, mówi... Ipii!",
"12605": "Pochwa Ryōshū przeraźliwie dzwoni, wymachując w stronę Sinclaira.",
"12606": "Zdaje się, że Araya wpadła w tę osobliwą przestrzeń razem z nami.",
"12607": "<Powinniśmy chyba najpierw sprawdzić gdzie indziej.>",
"12608": "Hm... Ani drgnie.",
"12609": "Heathcliff zjawił się z otwartymi ustami na widok Outis, która nie czuła ani grama wahania, używając go jak armatniego mięsa. Cofnął się, kręcąc głową, jakby ta wymiana spostrzeżeń go zmęczyła.",
"12610": "Nie słyszałeś, co powiedziałem? Drzwi ani drgną.",
"12611": "*ziew*",
"12612": "<Heathcliff... Myślę, że ona mówi do ciebie.>",
"12613": "... Drzwi nie drgną, no. I co mam z tym zrobić?",
"12614": "Jak absurdalne pytanie. Pojawia się przeszkoda—ty i twój kij kończycie ją bez żadnej myśli o ryzyku czy dostępnej taktyce. Czyż nie taka ma być twoja codzienna doktryna działania?",
"12615": "Teren poza tymi drzwiami nie został jeszcze skontrolowany, Kierowniku Wykonawczy. Proszę wycofać się na dystans obronny. Heathcliff wybije drzwi i rozpozna przód.",
"12616": "Cholera jasna, świetnie ci wychodzi rozkazywanie mi rozbijania drzwi! Jedno spojrzenie i widać, że wydali na to miejsce fortunę... Co, jeśli po roztrzaskaniu ich na kawałki każą nam pokryć rachunek?",
"12617": "Hm. Słuszna uwaga. Jak to ten pan ujął, Kierowniku Wykonawczy. Rozpoznanie za tymi drzwiami należy odłożyć...",
"12618": "... Zamierzasz pukać do tych kabin cały dzień, Dante?",
"12619": "<Nigdy nie wiadomo...>",
"12620": "Tylko w toalecie to wypada robić. Toaletowa etykieta to ważna cnota!",
"12621": "I bardzo dobrze, jak mniemam... Ale czyż nie powinniśmy ruszyć i rozejrzeć się na zewnątrz?",
"12622": "<Właśnie tak planujemy.>",
"12624": "Co cię tak poruszyło, Manager Pąku?",
"12625": "<Dobiegło mi stąd coś, co brzmiało jak spłukiwanie toalety...>",
"12626": "... Nadal próbujesz mnie wystraszyć, mimo wszystkiego, co przeszliśmy? Już mnie nie nabrać... Ani myśleć...",
"12627": "<Ale naprawdę to usłyszałem...>",
"12628": "Dość, Zeglogłowie! Jak myślisz, co da gawędzenie wewnątrz tych kabin?",
"12629": "Kierownik Wykonawczy prowadzi metodyczne przeszukanie terenu! Nawet te armatury mogą kryć poszlaki rozstrzygające dla operacji!",
"12630": "*puff* Ten mistrz detektywów obmacał całą toaletę w chwili wejścia. Nie ma tu już nic do oglądania, C.H.",
"12631": "To mi przypomina, jak bawiliśmy się w detektywy w T Corp.~ Fajnie było wtedy, co nie, Rodya?",
"12632": "Tak... było. Tak czy inaczej, co powiecie na to, żebyśmy najpierw stąd wyziali?",
"12633": "Tak. Nie możemy tu tracić więcej czasu.",
"12634": "Kabina z zamkniętymi drzwiami.",
"12635": "Faust gapi się w pustą przestrzeń, jej brew lekko zmarszczona. Może analizuje nasze obecne okoliczności. Nie wypada jej przerywać.",
"12636": "Ruszajmy na zewnątrz. Kręcenie się tu niczego nie rozwiąże.",
"12637": "Hę. Dobrze, że wciąż mam trochę fajek.",
"12638": "<Czy tu wolno palić?>",
"12639": "Cch... Nie wiem. To zapalę jedną, gdy wyjdziemy.",
"12640": "Czyż ta toaleta nie jest dość ciasna jak na „luksusowy” dom towarowy? Może to tylko tymczasowy obiekt, dopóki nie zbudują porządnej.",
"12641": "Sinclair wpatruje się uważnie w tajemniczą kobietę przypominającą Demiana.",
"12642": "Zaprawdę, nigdy przedtem nie oglądałem latryny takiej świetności! Jeśli sama latryna szczyci się taką dostojnością, jakie cuda muszą czekać za nią... Managerie-Szlachcicu! Ruszajmy żwawo!",
"12643": "Ruszajcie, wy draniu, bo wyjdę pierwszy.",
"12644": "Powinniśmy ustanowić to miejsce bazą wypadową i najpierw rozpoznać okolicę, Kierowniku Wykonawczy.",
"12645": "Cześć, Dante. To kiedy wychodzimy? W środku czysto i przyjemnie, co prawda, ale... jest tu coś upiornego.",
"12646": "Zdaje się, najmądrzej jest wyruszyć na zewnątrz, jak sugeruje pani Ishmael.",
"12647": "Udamy się już? Mam nadzieję, że nie zobaczymy znów zrzuconego na nas stosu zwłok. <i>Nie</i> chcę umierać zmiażdżony pod górą gnijącego mięsa... To byłby sen trwający trzy noce z rzędu.",
"12648": "G.G., C.H.",
"12649": "Gotta Go, Chore Hour? A może... Get Going, Clockhead...?",
"12650": "Podpytam Sinclaira później.",
"12651": "... G.G., C.H.",
"12652": "... Chyba zgadnę, co miała na myśli, nawet bez interpretacji jej T.L., S.C.",
"12653": "Chyba „Gotta Go, Chore Hour.”, albo jeszcze raczej... „Get Going, Clockhead.”",
"12654": "... To toaleta.",
"12656": "<Jasne...>",
"12657": "<Zaraz... Ona potrafi interpretować moje tykanie?!>",
"12658": "... (Nie mówi więcej, ale jej uśmiech wciąż trwa.>",
"12659": "... Trzymaj się gwiazdy, a kiedyś...",
"12660": "... Gwiazda...",
"12661": "Sinclair zdaje się zamykać w sobie, pogrążony w głębokich myślach.",
"12662": "(Nie odpowiada. Zdaje się, że każda próba rozwikłania jej tożsamości okaże się daremna.)",
"12663": "... (Patrzy na mnie bez słowa. Pogodny uśmiech na jej twarzy sugeruje, że jest nam przychylna.)",
"12664": "Zostały tu jeszcze jakieś zadania, Kierowniku.",
"12665": "Droga naprzód jest całkowicie zablokowana. Nie wypada, by dało się nią przejść na razie.",
"12666": "Skóra zaszyta czymś leży przyklejona do podłogi jak niewyprana szmata. Jej wargi, oczy i zęby zatraciły swoje rysy, zlewając się w jedną śliską masę.",
"12667": "To miejsce jest ciche do stopnia złowrogiego. „Izba odpoczynku”... Naprawdę komnata, w której można odpoczywać bez przeszkód.",
"12668": "Faust gapi się w pustą przestrzeń.",
"12669": "Jestem gotowa, kiedy ty.",
"12670": "Jeśli tak ma to wyglądać... No, przyda mi się pet.",
"12671": "Obracam głowę i widzę Ryōshū z papierosem już ściśniętym w zębach, z którego koniuszka unosi się smużka dymu.",
"12672": "Hong Lu zdaje się słuchać opowieści Don Quixote z autentycznym zachwytem.",
"12673": "Sinclair zasypuje błękitną damę lawiną rozmaitych pytań.",
"12674": "Nie sądzę, by rozmowa szła szczególnie dobrze.",
"12675": "Don Quixote z zapadem opowiada czyny i cuda Fikserów, starając się podtrzymać nastrój wszystkich.",
"12676": "... Zdaje się, że tylko Hong Lu słucha uważnie.",
"12677": "Heathcliff nieustannie krąży po tym samym miejscu, niespokojny.",
"12678": "Dość frustrujące jest to, że uwięziony w tym miejscu nie mogę służyć pomocą. Gdyby mnie potrzebowano, Kierowniku Wykonawczy, ja, Outis, jestem gotowa służyć na twój rozkaz.",
"12679": "Odpocznę tu chwilę. Dajcie znać, kiedy czas wychodzić~",
"12680": "Ryōshū ma zamknięte oczy. Syk i skwierczenie z końcówki papierosa mówi jednak, że nie śpi.",
"12681": "Jestem gotów, Kierowniku.",
"12682": "Zwłoki Noira. Krew wnika w czarny garnitur, ciemniejąc go do krwistoczerwieni.",
"12683": "Zwłoki Rouge'a. Ich żyły przestały się wijać, wysychając i szarzejąc.",
"12684": "<To tylko zwłoki.>",
"12685": "<... Już nie oddycha.>",
"12686": "<Brak reakcji.>",
"12687": "Zwłoki Noira. Jedyne, co pozostało jako dowód ich istnienia, to ten porzucony kapelusz, oznaczający ich rangę.",
"12688": "Zwłoki Noira. Tkanina, z której utkano ich ubiory, jest tak gruba, że nie wnika w nią nawet krew.",
"12689": "Przez wąską szczelinę między płytkami sączy się znajome złote światło.",
"12690": "Ledwie słychać przytłumione mruczenie rozmów między ludźmi.",
"12691": "Zerkałem przez szczelinę, lecz blask światła jest za silny, by cokolwiek dostrzec.",
"12692": "Może w poprzednim życiu naprawdę byłem drzewem.",
"12693": "Kiedy zetknąłem się ze schematem i strukturą umysłu w formie drzewnej...",
"12694": "... poczułem do niego pociąg i uznałem go za odwzorowanie duszy.",
"12695": "Ale czy dusza naprawdę przybiera kształt drzewa?",
"12696": "Może drzewo to tylko jeden ze sposobów jej przedstawienia. Umysł może być zbyt niestabilny, by w ogóle posiadać ■■■■■ ■■■■■■■■■.",
"12697": "A jednak ludzkie formy, które widziałem, jak ■■■■■ przybierają w całym Mieście, znów i znów zbiegają się ku strukturze drzewa.",
"12698": "Sam plan ■ ■■■■.'■ ■■■■■■■ Systemu już na to wskazuje, czyż nie?",
"12699": "Kiedyś dziecko zstąpiło z ■■■■ i spadło jak woda.",
"12700": "Woda, która nadaje umysłowi postać materialną. ■■■■■■.",
"12701": "Eksperymenty przeprowadzone ■■■■■ ■■■■■■ dały mi pewność:",
"12702": "Drzewo rodzi dziesięć owoców.",
"12703": "Drzewo dzieli się na trzy domeny.",
"12704": "A porządek, w jakim drzewo ■■ ■■■pięło, niesie znaczenie.",
"12705": "Nawet jeśli umysł nie przybierze formy drzewa,",
"12706": "ta metoda jest warta podjęcia, jeśli umysł da się ■■■■■ w model drzewny i zinterpretować przez niego.",
"12707": "Czy język nie jest tym samym?",
"12708": "■■ biorą zwykłe ■■■■■ ■■■■■■■■■■, pozbawione znaczenia, i zamykają je w formie języka — i przez to ■■ się komunikują.",
"12709": "Ten niewidzialny, niestabilny umysł definiuję jako drzewo.",
"12710": "■■■■■■ przyciąga podobne do podobnych, przybierając formę, która budzi najmniejszą niechęć.",
"12711": "Ale tym, czego potrzebujemy, nie jest to, co zostało wciągnięte, lecz to, co rozkwita.",
"12712": "Wiadro musi stać się nasieniem. Musi stać się wolą, która wyrywa się na zewnątrz.",
"12713": "■■■■■■■■ ciało człowieka i jego struktura zbudowane są według projektu wpisanego w same nasze geny.",
"12714": "W ten sam sposób w ludzi trzeba wszczepić plan niosący schemat drzewa.",
"12715": "... Ale jak?",
"12716": "Może ■■■■■■ powinno było przybrać formę światła, nie wody.",
"12717": "Bo patrzenie na coś oznacza, że światło weszło we mnie.",
"12718": "Bo patrzenie na coś znaczy nieść jego nasienie ponad wszelką moc oporu.",
"12719": "Terapia ani rozmowa nie uleczy duszy.",
"12720": "Zmierzona tym schematem psychoterapia to nie więcej niż ■■■■■■■■■ ■■■■■■■.",
"12721": "Ale skoro znam kształt ludzkiego umysłu, czy nie mógłbym go zdiagnozować i uleczyć?",
"12722": "Jeśli tak, może uda się uleczyć nie tylko ■ ■■■■., gdzie przyszłem na świat, ale też straszliwe cierpienie, które ogarnęło samo Miasto.",
"12723": "Może uda się uleczyć mieszkańców Miasta dotkniętych chorobą, która nie pozwala im wiedzieć, kim są ■■ ■■■■■ ■■■■■■■ ku śmierci.",
"12724": "Kształt tego drzewa to tylko wynik zestawienia moich ■■■■■■■■ odkryć; nie narzuciłem tej formy.",
"12725": "Tak jak ciało człowieka ma ■■■■■■■■■■ diagram, drzewo to jest diagramem ludzkiego umysłu.",
"12726": "By leczyć dotkniętych chorobą, trzeba najpierw zrozumieć ciało.",
"12727": "A nikt dotąd nie ukończył wizualizacji ludzkiej duszy—ani świadomości—nie wspominając już o wymyśleniu sposobu na usystematyzowanie jej struktury.",
"12728": "<color=#ebcaa2>W Grand Magasin Sisyphe klienci, którzy wydają więcej, zyskują status godny ich mecenatu. Zachęcamy do dalszych zakupów i wspinania się ku naszym najwyższym poziomom.</color>",
"12729": "<color=#ebcaa2>Zapraszamy do udowodnienia swojej wartości przez konsumpcję do woli. Dziękujemy za wybór Grand Magasin Sisyphe i udanych zakupów.</color>",
"12730": "<Hę. Chyba awansowaliśmy.>",
"12731": "<Nie mam pojęcia, co się zmieniło... ani jakie nowe przywileje z tym idą.>",
"12732": "<color=#ebcaa2>Prosimy o uwagę.</color>",
"12733": "<color=#ebcaa2>Z przyjemnością informujemy, że wasz Poziom Prestiżu awansował na kolejny szczebel.</color>",
"12734": "<Wydaje się, że coś się zmieniło... Spróbujmy pojechać schodami ruchomymi.>",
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
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|\{\w+\}|\[\d+\]|%|「|」', s))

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
print(f"parts_81.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
