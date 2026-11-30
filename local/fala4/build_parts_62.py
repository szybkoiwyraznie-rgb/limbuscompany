# -*- coding: utf-8 -*-
# fala4 parts_62: Announcer 6005-6100 (tl_input_62; Nellie_13 6005-6015, Netzach_24
# 6016-6044, Overseer_60 6045-6076, PinkyChibi_41 6077-6100).
# Kanon: Sephirah/Zespół Bezpieczeństwa (zarzadca_audit); Pani Angela; Mannequin EN 1:1;
# Dom Pajęczyn (House of Spiders); Ryōshū EN 1:1; Nelly Główny Butler Wuthering Heights;
# Netzach depresyjno-sarkastyczny; Overseer garbarz — członki CAPS EN 1:1 (PROCEDURE DEEMED
# SOUND itd.); Pinky = córka Ryōshū — dziwne akronimy (SRY, TTYL, SANGRIA, shū-czerze).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_62.json"
LO, HI = 6005, 6100

RAW = {
"6005": "Wrogowie próbują coś osobliwego po tamtej stronie... Ale widzieliśmy już wszystko, prawda? Będziemy gotowi.",
"6006": "Przygotujcie się otworzyć swoje wymiarowe aktówki, wszyscy. Nasi wrogowie szykują coś niepokojącego.",
"6007": "Jak wszyscy wiecie, jestem Nelly, Głównym Butlerem Wuthering Heights. Każdy, rozciągnijcie porządnie kończyny... ruszamy?",
"6008": "Dobrze. Zafundowaliście im przyjemny wieczny sen? Dobra robota. Wszyscy śpią jak baranki.",
"6009": "Co za nienaganny Butler z ciebie. Skuteczny multitasking i przygotowanie nadchodzącej pory herbaty? Perfekcja.",
"6010": "Wszyscy chwieją się jak głodni goście gotowi na kolację. Może nakarmimy ich daniem?",
"6011": "Niektórzy wrogowie są mocno poszkodowani. No, wszyscy! Podwińcie rękawy i przygotujcie pościel, by mogli na niej odpocząć!",
"6012": "Jest tam ciężko ranny Butler. Wytrzymaj jeszcze chwilę, a zwolnię cię z przygotowań do kolacji!",
"6013": "Jak słabo! I nazywacie siebie Butlerami? Chyba będę musiał pokazać wam po bitwie kilka kolejnych demonstracji.",
"6014": "Pamiętajcie! Butlerzy nigdy nie mogą okazywać słabości ani zmęczenia! Brody do góry, plecy prosto, i krok pewny!",
"6015": "Wszyscy jesteśmy dziś trochę zmęczeni, prawda? Pamiętajcie, że później musimy przygotować posiłek popołudniowy. Oszczędzajcie siły, ok?",
"6016": "Jeśli będą tak robić dalej, może dziś tłumienie skończy się wcześniej.",
"6017": "... No, dobre trafienie. Niewiele to znaczy.",
"6018": "Żeby obniżyć liczbę ofiar... Może po prostu nie wysyłajcie tam tylu pracowników na starcie.",
"6019": "I tak pęka kolejny kruchy chwyt życia.",
"6020": "Nie przejmujcie się poczuciem winy. I tak nigdy byście ich nie uratowali.",
"6021": "Raz mamy przewagę. Czyli mogliście tak robić cały czas, a po prostu... nie robiliście? Co, dlatego, że nie waszą robotą było robić to dobrze?",
"6022": "Coś jest nie tak z pracownikami. Wszyscy dziś wyglądają trochę... odjechani. Sprawdzicie ich za mnie?",
"6023": "Umm... Właściwie nie wiem, co tu powiedzieć. «Damy radę», «Tak trzymać» i tym podobne to i tak nie te zachęty, których oczekujecie ode mnie.",
"6024": "Nigdy nie chciałem być na tym stanowisku. Ani razu.",
"6025": "Koniec jest tak, tak blisko. Niech będzie wspaniałym końcem, Kierowniku. Tu zawsze jest strasznie.",
"6026": "Czemu do diabła— Właściwie, nieważne. Róbcie, co chcecie.",
"6027": "To było po prostu... wprost okropne, co... Jeśli chcecie coś powiedzieć, pożyczę wam ucho, chyba.",
"6028": "Poddajcie się. Po co przedłużać walkę bez nadziei?",
"6029": "Chyba okazja, by stłumić wroga. I tak później znowu ucieknie.",
"6030": "Człowieku, czemu ziemia się tak trzęsie? Nawet nie mogę przyjrzeć się częściom Anomalii...",
"6031": "Oh. Słyszałem, że coś tam rozbiliście na drobiny czy coś, Kierowniku. Brawo.",
"6032": "Coś się dzieje z tamtą wrogą Anomalią. To uciążliwe, ale chyba warto coś z tym zrobić.",
"6033": "Ta wroga Anomalia ma się tam dość źle. To nie wielka sprawa, ale chyba zrobi się odrobinę lepiej.",
"6034": "Ta wroga Anomalia chyba coś robi... Nie wiem. Myślę, że będzie miło, gdy ten wróg wyczyści wszystko, by nie zostało nic, gdy znów otworzę oczy.",
"6035": "Nadchodzi niebezpieczny atak... nieważne. Po prostu pozwólcie mu się zdarzyć. To, co robicie najlepiej, nieprawdaż?",
"6036": "Uh, już znacie moje imię, prawda? ... Netzach. Sephirah bardzo niebezpiecznego Zespołu Bezpieczeństwa.",
"6037": "Nikt nie jest tu bezpieczny. Ta Anomalia nie jest wyjątkiem.",
"6038": "Oh hej, pracownik pokazuje trochę obietnice. Zainstalujcie mu automat z piwem albo coś, czemu nie?",
"6039": "Nngh... przepraszam, zrobiło mi się słabo i przegapiłem, co się stało. No, zaryzykuję strzał i powiem, że pewnie znów zrobiliście coś wielkiego.",
"6040": "Będę szczery, to tamto nie było nic aż tak «wielkiego». Oh, liczyliście na prysznic komplementów? Czemu nie zawołacie Pani Angeli albo Malkuth dla tego i zostawicie mnie w spokoju?",
"6041": "To znajomy widok... Nie znaczy, że kiedykolwiek oswoję to przytłaczające uczucie bezsilności.",
"6042": "Chyba to miejsce nigdy naprawdę nie będzie bezpieczne. Zajmijcie się ocalałymi pracownikami. I tak wszystko znowu runie później...",
"6043": "Pewnie już wiecie, jak bezwartożne jest pojęcie «bezpieczeństwa» w miejscu takim jak to.",
"6044": "Ewakuacja albo śmierć, o to im chodzi. Nikt i tak nie zapamięta, nawet gdyby padli z bronią w ręce... Jesteście pewni, że chcecie dalej walczyć?",
"6045": "To znakomity przykład właściwego garbowania chromowego. Skóra powinna być pięknie podatna na barwienie. PROCEDURE DEEMED SOUND.",
"6046": "Co za czyste obłuszczenie. RZEMIOSŁO GODNE POCHWALY.",
"6047": "Wszystko przebiega zgodnie z procedurą. PROCEDURAL VALIDITY CONFIRMED.",
"6048": "Niektórzy klienci zamawiają specjalne dzieła: przedmioty ze skóry stwardniałej przez przeciwności, z każdą boleścią zapisaną w niej. Hmm... obecne okoliczności powinny gładko spełnić ich potrzeby. DESIRED PATINA ACHIEVED.",
"6049": "Hmm... Nie jesteśmy już pod kontrolą, prawda? REINCARCERATION UNDER REVIEW.",
"6050": "Następny więźniu, proszę być gotowym~ PERSONNEL REPLENISHMENT.",
"6051": "Oh... czy mogę spytać, co zdołaliście pozyskać? Wy więźniowie nabyliście całkiem powab wyrafinowania. ADDITIONAL SERVICE WELCOMED.",
"6052": "Och nie! Znaleźć olejowo garbowaną skórę w takim stanie suchości. Chyba prosiłem, byście przywiązywali bliższą uwagę do szczotkowania. DUTIES NEGLECTED.",
"6053": "Regulaminy... naruszone. Procedury... zignorowane. Rezultat... to poniżej nawet skóry klejonej... Wy więźniowie, proszę się zebrać. FURTHER TANNING... SCHEDULED.",
"6054": "Wady...? Zero, oczywiście. Mój proces był bez skazy. PERFECTION CONFIRMED.",
"6055": "Dobra skóra wymaga właściwej procedury i uważnego nadzoru. Uszyjcie z niej strój, a być może dotrzecie do pięter wyżej, a nawet zajmiejcie miejsce na runway. PASSABLE LOOK.",
"6056": "Klienci zostawiają swoje skóry, gdy przechodzą do domknięcia. Mannequiny robią to samo, oczywiście. RETRIEVING THE DECEASED'S EFFECTS.",
"6057": "Zostało nam jedynie końcowe polerowanie. Na pewno nie zechcecie zepsuć roboty na tym etapie? AMBITION DRIVE STIMULATED.",
"6058": "Co za zawstydzająca decyzja. SECONDHAND EMBARRASSMENT.",
"6059": "Czy mogę spytać, czy w ogóle raczyliście zajrzeć do regulaminów cięcia? INDOLENCE DETECTED.",
"6060": "Szkoda uszkodzenia powierzchni, ale... nieważne. Ja też robię znakomitą suede. EPIDERMAL SHAVING.",
"6061": "Hrrrngh...! Widzicie to także? Ta surowa skóra... wkrótce zawita w moje ramiona! ANTICIPATION RISING.",
"6062": "Ta świeżo struziona strzępina to dokładnie to, co potrzeba do lekkiego płaszcza. DESIRE EXPRESSED.",
"6063": "Ah, proszę, niech oderwane strzępy mięsa trafią do strefy wstępnej obróbki. I proszę dopilnować, by nosiły moje stempelkowe logo. SURPLUS INVENTORY SECURED.",
"6064": "Wyczuwam zapach dość kosztownych chemikaliów. Czy mogę spytać, co zostało użyte? ASSESSING RIVAL PRODUCTS.",
"6065": "Proszę zacząć od usunięcia partii, gdzie zagnieździły się larwy. AGGRESSIVE TRIMMING REQUIRED.",
"6066": "OBSERVATION ONGOING... Hmm. To zdaje się być wyjątkiem od zwykłej procedury. EXCEPTION PROCESSING REQUESTED.",
"6067": "Ngh... Czuję to... Arkusze skóry miotają się w agonii, kwilą, zaciśnięte w rozciągaczu... RUPTURE INDICATORS DETECTED.",
"6068": "Czas rozpocząć pracę, jeśli wolno~ PRISONERS ASSIGNED. Pod moim nadzorem garbowanie, które wykonamy, będzie <i>eleganckie</i> jak zawsze. COMMENCING OPERATIONS.",
"6069": "Czas żniw. Proszę wyczyścić podłogę z każdej gałki ocznej i strzępu surowej skóry. OWNERSHIP REASSIGNED.",
"6070": "Co za nienaganna technika usuwania kończyn, na tyle okazów jeszcze! Muszę złożyć wam najwyższe komplementy. MERITORIOUS WORK RECOGNIZED.",
"6071": "Ah... AMAZEMENT AND COMPLIMENTS.",
"6072": "Bardzo dobrze. Dokładnie tak. Odrobina więcej uwagi, proszę. Proste cięcie od karku, potem delikatnie uwolnić... i surowa skóra powinna pozostać nienaruszona. FIELD DRESSING UNDERWAY.",
"6073": "Zachowanie nieprzystające do zdrowego rozsądku. QUESTIONING SUBJECT'S INTELLIGENCE.",
"6074": "Czy wytnęliście te dziury na oczy na twarzy nie po to, by widzieć, lecz by zrekompensować niedobór skóry ziarnistej? NEW DOUBT FORMED.",
"6075": "Obawiam się, że skóra wykazuje pokaźne zużycie. RAW STOCK DETERIORATION.",
"6076": "Wyglądacie dość poszarpanie. Chyba wkrótce będzie wystarczająco materiałów na przedmiot patchworkowy. DRAFTING NEW PATTERN.",
"6077": "... Postawa bez skazy, jak zawsze.",
"6078": "... Mamusia dobrze radziła sobie ze wszystkimi rodzajami broni. Najlepiej jednak z mieczem.",
"6079": '''Były takie dni. Dni, gdy mamusia wracała do domu przede mną.
Zawsze czułam trzepotanie w brzuchu... kiedy dobiegało echo jej kroków zza drzwi.''',
"6080": "To skończy się wkrótce. ... Chyba sztuka skracania była najlepszym, na co mamusia mogła wpaść, skoro nie znała końca tej podróży. Chciała przeciąć wszystko krótko... swoje życie w Domu Pajęczyn, czekanie, które miało mnie czekać... Chyba chciała ucinać to wszystko.",
"6081": "Spleciony i poplątany może być, lecz nie jest jeszcze ucięty. Nić wciąż jest w waszych rękach, byście nią poszli.",
"6082": "Się poddajecie? Nie poddawajcie się. Ludzie mówią, że rzeczy, których puszczono zbyt łatwo... w końcu obracają się w żal.",
"6083": "Wtedy mówi się przyjaciołom «SRY».",
"6084": "Nie ma próżniejszych wyrażeń niż przeprosiny, gdy chodzi o ludzi, których chce się chronić. To znaczy, że zawiedziono ich już.",
"6085": "Choć łańcuch może być niewidzialny i nieuchwytny, dopóki pozostaje połączony między wami... czas, który spędziliście ze sobą, nie zginie.",
"6086": '''Nawet niechciane prezenty mogą być pomocne.
Jak te sztuczne oczy, które mi narzucono... czerwone, dokładnie jak mamusi.''',
"6087": '''Nadzieje, które nie mogły się spełnić, nadzieje rzucone ku ziemi bez śladu — w końcu, zawsze były moje...
Więc także pomoc od wroga wypada nazywać pomocą.''',
"6088": "Dość uporczywa rzecz przyczepiła się do was. Wiecie, jak... ją odrzec, mniemam?",
"6089": "Nic wielkiego! Tylko się nie poddawajcie i spróbujcie znowu!",
"6090": '''Myślicie, że ta drobna porażka zakończyła waszą drogę?
Nie. Wasz nurt, nić, która przetyka was wszystkich... będzie o wiele bardziej wytrzymała, niż kiedykolwiek mogliście o niej marzyć.''',
"6091": '''Chodźcie dalej z mamusią do różnych miejsc, twórzcie mnóstwo i mnóstwo nowych wspomnień.
Kiedyś... zabierze mnie w najwspanialsze miejsce ze wszystkich.''',
"6092": '''Czego naprawdę się bałam, gdy mamusia wychodziła do pracy z tym mieczem, to... możliwości, że może już nie wrócić.
Jak jest z wami? Czy wrócicie bezpiecznie, czy... czy też wszyscy jesteście kłamcami, jak mamusia?''',
"6093": '''Shūczerze mówiąc, miło mi cię poznać!
Mamusia nie lubiła «Pa, TTYL», więc wymyśliłam ten. Kapujesz? «Jest Ryōshū — Ryo<i>shū-czerze</i> mówiąc, miło mi cię poznać!»''',
"6094": '''Jesteście pewni, że tego chcecie? Czy znowu o czymś zapomnieliście?
... Chyba że chcecie zostać tu na zawsze, w takim razie skończcie robotę porządnie. Bez miejsca na choćby najmniejszy żal.''',
"6095": "Aw, no dalej! Robicie to źle!",
"6096": "*sigh* Źle. Robicie to źle.",
"6097": "Rozumiem. Tego nie uczą w szkole.",
"6098": "Nigdy nie poprawiła swoich dziwnych skrótów, prawda? Zrobiło się jeszcze gorzej.",
"6099": "Hej, mamusine dziwne akronimy mogą się tu przydać. SANGRIA, prawda? Zostaliście wszyscy po połowie. Jak akronimy.",
"6100": '''Półserdeczna litość to, co rodzi takie niepotrzebne cierpienie.
Jeśli zamierzaliście ich zabić, powinniście decydować się na dekapitację.''',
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
print(f"parts_62.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
