# -*- coding: utf-8 -*-
# fala4 parts_116: RPGSystem 140 seq (17431–17570) — imię Wriggley; Jeanne #ebcaa2
# (młot/nail, matka); Faust↔Dante („pull Faust's weight”); B2 eskalatory (wybór Pwie);
# zbiornik wodny (mielenie stworzeń, „Śmierć to koniec?”), zakopany statek (plaża
# U Corp.), Sous Chef skatowana → Złota Skóra Sous Chef.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_116.json"
LO, HI = 17431, 17570

RAW = {
"17431": "Teraz potrzebuje imienia.",
"17432": "Wy... chcecie dać robakowi imię?",
"17433": "Wydają się rozwinąć znaczącą emocjonalną więź z nim.",
"17434": "Mhm. Mówicie na mnie „Pwie”. Ta też potrzebuje imienia.",
"17435": "... No, twój robak, twój wybór. Co powiecie na wybranie tego, co czujecie właściwym?",
"17436": "... „Wriggle”.",
"17437": "<Naszym następnym przystankiem jest hala eskalatorów.>",
"17438": "Cieszę się, że ocaliliście ją na czas, słyszycie?",
"17439": "… Dante.",
"17440": "<... To nieprawda.>",
"17441": "<Faust już ponad miarę odrobiła wagę Faust.>",
"17442": "... Rozumiem. Tak, na pewno... Faust... uczyniłaby tak.",
"17443": "<color=#ebcaa2>No ten eskalator w końcu został przybity na gwoźdź całkowicie.</color>",
"17444": "<color=#ebcaa2>Teraz będzie na wieki trwał jako drabina prowadząca w dół.</color>",
"17445": "<color=#ebcaa2>Biedactwo. Zrzucone za krawędź, by iść w dół i nigdy w górę... wszystko dla waszego dobra, a nigdy nawet nie dowie się czemu.</color>",
"17446": "<color=#ebcaa2>Aż do... jak zawsze... końca Grand Magasin.</color>",
"17447": "Wyraz twarzy Meursaulta nie zmienił się. Mimo to...",
"17448": "... Wolałbym, żebyś powstrzymała się od mówienia takich rzeczy.",
"17449": "<color=#ebcaa2>Czemu? Czy uderzyłam zbyt blisko twojej matki?</color>",
"17450": "Przyjmuję, że nie zamierzasz wyjaśniać pełnej podstawy swoich decyzji...",
"17451": "<color=#ebcaa2>Zapamiętaj tylko—cały powód, dla którego twoja matka była tutaj, i... powód, dla którego ja wciąż tu jestem... to przybijać dalej.</color>",
"17452": "Zostawiając głos Jeanne echem za nami, Meursault i ja kontynuowaliśmy zstęp ku B2.",
"17453": "Niemniej, wasza pozorna przenowidencja i nieoczekiwana znajomość tego miejsca nie uszły niezauważone.",
"17454": "Do tej pory, ogólnie trzymałem konkretny łańcuch wnioskowania za moimi konkluzjami nieujawniony...",
"17455": "... i jestem świadom, że stało się to źródłem frustracji dla wielu Grzeszników—łącznie z tobą.",
"17456": "... Wierzę, że teraz rozumiem małą część tej frustracji.",
"17457": "<Może nadejdzie dzień, gdy będziemy oboje rozmawiać ze sobą ze wszystkimi kartami na stole.>",
"17458": "Może.",
"17459": "I... minęło już trochę czasu odkąd użyteczność operacyjna Faust została zredukowana do tak marginalnego stopnia.",
"17460": "Wtedy... ten.",
"17461": "<Dobrze. Ten będzie. W dół idziemy.>",
"17462": "Zgniłe mięso. Pwie zjadło je bez problemu, ale my pewnie nie powinniśmy.",
"17463": "Znaleziono kilka martwych larw schowanych w jakimś kącie ciemnej uliczki.",
"17464": "... W przeciwieństwie do naszej ostatniej próby, Néanty zaczynają się odsłaniać.",
"17465": "W górę, w dół, w górę, w dół... Jest ich tak wiele.",
"17466": "Stary... Sprawdzanie każdego ostatniego zajęłoby nam cały dzień, nawet z Pwie pomagającym.",
"17467": "<Wszystko okej. Już nauczyliśmy się triku na zejście na tamtym piętrze.>",
"17468": "To sąfortunate wieści. Oszczędzeni jesteśmy konieczności niechętnego uczestniczenia w nieefektywnym i metodologicznie niesprawnym grupowym polowaniu na skarby przez każdy i każdy eskalator w tej komnacie.",
"17469": "<... Więc o tym myślałeś wcześniej.>",
"17470": "Posiadamy Złotą... korekta, posiadamy Wriggleya... I znamy definicję wymaganą, by ustanowić destynację. Zstęp nie powinien przedstawić dalszych trudności.",
"17471": "<... W takim razie...>",
"17472": "<Może możemy pozwolić Pwie wybrać whichever eskalator przykuje jego oko.>",
"17473": "... Eskalator jest jedynie medium, Kierowniku. Konkretna wybrana sztuka nie wpłynie na wynik.",
"17474": "<Wiem. Po prostu pomyślałem, że mieć wybór może sprawić całość bardziej zabawną dla Pwie.>",
"17475": "Pwie. Wybierz eskalator, który lubisz najbardziej.",
"17476": "Ten, który lubię najbardziej? Jak Wriggleya...?",
"17477": "Słusznie. Wybierz ten, na który przyłapujesz się patrzącego najdłużej.",
"17478": "<... Spędziliśmy jednak dość dużo czasu tu na dole...>",
"17479": "Co to za daleki spojrzenie, Szefie kolego?",
"17480": "... Witajcie z powrotem, słyszycie?!",
"17481": "Co ją tak zajmuje? Ona po prostu musi zabrać larwę z magazynu i wrócić, nie?",
"17482": "Czy macie dalsze interesy tu na dole?",
"17483": "Wyglądają na zajętych. Lepiej nie podchodzić zbyt blisko.",
"17484": "Obcy, zastanawiam się, czy macie przy sobie gałki oczne, słyszycie?",
"17485": "Boucher tu jest, słyszycie? *slurp*",
"17486": "Sous Chef mówi nam, wycierając ślinę ze swoich ust.",
"17487": "Przejście przez targ rybny zawiedzie was do Shore, słyszycie? Idźcie teraz przyprowadzić larwę z powrotem, słyszycie?",
"17488": "Nie ma potrzeby iść teraz do Sali Jedzenia, Kierowniku. Powinniśmy najpierw zrewidować mięso zwisające z sufitu.",
"17489": "Znak oznaczony „Zakaz Wstępu” blokuje drogę prowadzącą w dół.",
"17490": "Zdołam słyszeć słaby dźwięk fal z tamtej strony.",
"17491": "Droga przed nami jest gęsta od rybiego odoru i gęsto zablokowana tkaniną.",
"17492": "Na razie, zdaje się, nie ma powodu forsować przejścia.",
"17493": "Rewidujemy kawałek mięsa zwisający z sufitu.",
"17494": "Skrawek Złotej Skóry jest wciśnięty między żebra. Gdy odezranym wolno, drży o tak mało w mojej dłoni.",
"17495": "Otrzymano „Rozmyślania Zdobyczy”.",
"17496": "<... Idźcie do Sali Jedzenia. Najlepiej oszczędzać tyle czasu, ile zdołamy.>",
"17497": "Wstępujący eskalator bez końca w zasięgu wzroku. Nie da się powiedzieć, gdzie może... Głowa mi zaczyna wirować. Powinienem po prostu przestać o tym myśleć.",
"17498": "Zstępujący eskalator, którego głębokość niemożliwa do zmierzenia. Może jego daleki koniec jest zapieczętowany.",
"17499": "Eskalator, który prowadzi do zablokowanej ściany.",
"17500": "Schody, drabina, wzgórze, but... Próbuję powtarzać, co rzekł Meursault, lecz dla mnie pozostaje on nieaktywnym eskalatorem prowadzącym donikąd.",
"17501": "Choć jedynie mała część jego została obcięta, obrócił się w śmierdzący kawał zepsutego mięsa.",
"17502": "Znak blokuje drogę dalej do środka.",
"17503": "... Co...? To jest... larwa... Jak wyście...",
"17504": "Ona... wciąż oddycha. Jest przy życiu.",
"17505": "Oddajcie ją... Wymienię was na gałki oczne. Cokolwiek...",
"17506": "Czy ta rzecz... jest tu na dole warta swojej wagi w złocie?",
"17507": "... Nie rozważamy rezygnacji z larwy.",
"17508": "Tamta ciężka szara zupa... Mogłem jej posmakować znowu... Ścisnąć soki prosto z żywej...",
"17509": "Siekaj, tnij, smaż... małe miąższe, pękające sokami między moimi zębami... aah... Ślinię się.",
"17510": "Nie pozwólcie im ją zabrać. Oni ją zabiją.",
"17511": "Nie planowałem oddawać jej bez walki. Hm? Zaraz. Martwisz się o larwę samą?",
"17512": "Ona wierci się słabo. Umrze wkrótce.",
"17513": "Jej oczy i macki wiercą się gwałtownie jak przy drgawkach.",
"17514": "Więc stąd przychodził rybi zapach.",
"17515": "Oko rzuca się wokoło.",
"17516": "Oczy Pwie rzucają się wokoło.",
"17517": "... Psst, musimy za to zapłacić? Pwie właśnie pokeło ją, i wiecie, z regułą „dotykasz, kupujesz” i całym tym...",
"17518": "Według ogłoszenia usłyszanego przy naszym wejściu do Grand Magasin, prawdopodobne jest, że ten stopień kontaktu jest dozwolony.",
"17519": "<Hej, zaraz minute... Czy to kolejna larwa? Wygląda trochę jak tamta larwa ze składu Boucher.>",
"17520": "Ona została zmieniona, by oszukać oglądającego. Łatki skóry i ciała były zaszyte razem, by upodobnić zewnętrzny wygląd larwy.",
"17521": "Naprawdę? Kto by kłamał o takim sortu rzeczy?",
"17522": "Pwie pokeło stworzenie wiercące wewnątrz zbiornika wodnego. Zdaje się, przyciągnęło ich zainteresowanie.",
"17523": "Gheee...",
"17524": "Poke, poke, poke... Czy właśnie pokeły ją w oko?",
"17525": "<i>GHEEEEEEEHHHHH!</i>",
"17526": "<... Meursault, zdołasz powstrzymać Pwie od tego?>",
"17527": "Meursault podniósł Pwie i złożył je przyzwoitą odległość od zbiornika wodnego.",
"17528": "<Hm, stworzenie wewnątrz zbiornika wodnego... Ciekawe, czy to jedzenie?>",
"17529": ".. Tak. Zdaje się być jednym ze składników gotowania sprzedawanych na Sali Jedzenia.",
"17530": "Jest coś na dnie zbiornika wodnego, powoli miażdżone wagą tego, co złożone na wierzchu niego.\\nNie mija długo, nim więcej jest wlewane ponad nim, miażdżąc to, co niegdyś na wierzchu zbiornika.",
"17531": "Oni wiercą się przerywanie, stukając o ściany zbiornika... lecz hałas ostatecznie zamiera.",
"17532": "... Wygląda, że cierpi.",
"17533": "... Śmierć to koniec? Lecz... Nawet gdy umrą, mogą zacząć znowu.",
"17534": "To rozróżnienie jest bez znaczenia. Nowe istnienie nie jest kontynuacją poprzedniego.",
"17535": "Pwie odwróciło się ku innemu istnieniu istniejącemu wewnątrz zbiornika wodnego i obserwowało je zamyślone, oglądając jak jest powoli miażdżone na śmierć wagą innych.",
"17536": "Pwie wskazało na dno zbiornika wodnego.",
"17537": "Coś pomarszczonego i wysuszonego powoli robi się spłaszczone pod wagą naciskającą na niego.",
"17538": "Uff... tak, to kinda ciężkie na oglądanie. Chcesz, żebym go wyciągnął?",
"17539": "Lecz... wtedy te na wierzchu skrzywdzą się...",
"17540": "Racjonalny punkt... Wtedy powinniśmy wyciągnąć wszystkich? Nie pewny, czy to takie dobre wyjście, jednak...",
"17541": "... Jest za późno.",
"17542": "Tak jak rzekła Faust, było już za późno. Rzecz będąca spłaszczana dała jedno ostatnie ohydne zawodzenie, nim została miażdżona całkowicie.",
"17543": "...Jeśli umrzesz, już nie boli. Lecz... ja wciąż tego nie lubię.",
"17544": "Bo śmierć to koniec.",
"17545": "Zdaje się, cokolwiek spada tutaj, jest podnoszone i złożone do wewnątrz zbiornika wodnego.",
"17546": "Ona została porzucona od chwilę.",
"17547": "Ciekawe, czy ryć w środku ujawni statek?",
"17548": "Statek jest zakopany tak głęboko. Będziemy potrzebować jakiejś maszynerii, by go wyciągnąć.",
"17549": "Próbowałem ryć w bok, lecz ciało statku wciąż daleko od widoczności.",
"17550": "To, co wygląda jak czarne nitki, owija moje kostki. Jakoś tak, nie nasączam się wodą.",
"17551": "Zanadto poszarpane, by blokować słońce czy deszcz.",
"17552": "Wspominające plażę U Corp. poza granicą, za którą nie mieliśmy pozwolenia.",
"17553": "Meursault próbował pchnąć ją otworem na darmo. Wygląda, jakby była zaprojektowana nigdy nie zostać otwartą.",
"17554": "Stoję pod cieniem.",
"17555": "Czując morską bryzę.",
"17556": "Po raz pierwszy odkąd weszliśmy do domu towarowego, czuję, że robię przerwę.",
"17557": "To nic nie wygląda jak prawdziwa plaża,",
"17558": "lecz czuło się jak jedna, przynajmniej na najkrótszy moment.",
"17559": "Co właśnie mogłoby możliwe żyć w tym środku?",
"17560": "Złowrogie znaki ostrzegawcze zostały przybite do ściany.",
"17561": "Nigdy tego nie oddam, słyszycie?!!",
"17562": "Ack! Nie bijcie mnie, słyszycie?",
"17563": "To boli, słyszycie?! Zostawcie mnie, słyszycie?!",
"17564": "Czemu nie przestaniecie mnie bić, słyszycie...?",
"17565": "Musicie to robić z powodu, słyszycie...? Czemu nie powiecie niczego, słyszycie...?!",
"17566": "Sous Chef leży bezruchoma na ziemi.",
"17567": "<... Nie czuję się z tym dobrze.>",
"17569": "Teraz zbiorę Złotą Skórę, Kierowniku.",
"17570": "Otrzymano Złotą Skórę Sous Chef.",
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
print(f"parts_116.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
