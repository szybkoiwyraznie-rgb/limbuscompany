# -*- coding: utf-8 -*-
# fala4 parts_87: RPGSystem 138 seq (13371-13510) — floor-1-c1 koniec (stos zwłok),
# floor-1-c2: pętla po Kapelanie, Źródło (Fount), Zlikwidowane (Liquidated), zapiski
# Pwie na słupie (Le Rouge Contemporary Hall), gałki jako waluta (siostra Kromer),
# floor-1: rozmowa w toalecie (czworo Grzeszników/piętro, W.C./W.Z. kalambur),
# Yi Sang o osłabieniu, Suicide Vending Machine EN 1:1, sklep: Meursault „w magazynie”,
# Rodya/Ishmael układ z pracownikiem — Mannequiny do wyjścia.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_87.json"
LO, HI = 13371, 13510

RAW = {
"13371": "<Stos zwłok zaraz tu spadnie. Co sekunda się liczy...>",
"13372": "Co? Co wy—",
"13373": "Spadła duża. Tym razem może być sporo do wybrania. Oby klienci hojnie wydawali gałki oczne.",
"13374": "Ja tam nie wracam.",
"13375": "Po naszej walce z Kapelanem wróciliśmy... do Źródła,",
"13376": "przeżywszy czas tak rozległy, że samo jego pojęcie stało się dla mnie obce...",
"13377": "<Czekaj... Nie mów, że wysłano nas <i>znowu!</i>>",
"13378": "Nie, Kierowniku.",
"13379": "Wygląda na to, że... upłynęła niemała ilość czasu.",
"13380": "<A... co to jest to coś...?>",
"13381": "Moment... czy ono przypadkiem nie zbliża się...?",
"13382": "Ludzie, których biorę za wspomnianych w ogłoszeniu „klientów”, rozpaczliwie grzebią wśród zwłok, chwytając cokolwiek uda im się znaleźć.",
"13383": "Jeśli usiądę na tym przedmiocie, stanie się krzesłem.",
"13384": "Nie wiedząc dlaczego, pojmuję, że nie chcę tego robić.",
"13385": "Pusty stragan. Toczą się w nim jedynie puste butelki i roje kurzu.",
"13386": "Na słupie ogłoszeniowym coś naszkrobano.",
"13387": "[Dante... Meursault... gdy ujrzycie tę wiadomość, czekam w Le Rouge Contemporary Hall. Jest tuż tu, wyżej.]",
"13388": "[Tego sezonu też nie przyszliście. Gdzie... Gdzie podziali... wszyscy...?]",
"13389": "Naskroby ciągną się po sam dół słupa.",
"13390": "... Pwie najwyraźniej zostawił nam wiadomości.",
"13391": "<Te zapiski wyglądają... tak staro... Te u samej góry, od Pwie, są tak przetarte, że ledwo odczytuję słowa.>",
"13392": "<Wszystko zostało Zlikwidowane. A Pwie szukał nas dalej i po końcu... aż do...>",
"13393": "W kącie coś jest zapisane.",
"13394": "[Nie mogę dłużej zostawać na dole. Muszę wznosić się. Muszę żreć. Muszę konsumować.]",
"13395": "Słup ogłoszeniowy domu towarowego przeszkrobany wiadomościami Pwie. Ileż sezonów minęło od ostatniej z nich...?",
"13396": "Na drodze stoją zwalone gruzowiska. Kto teraz usunie je za nas, skoro zniknęli nawet Kaki?",
"13397": "Tu i ówdzie widać kawałki czarnego płótna. Muszą być zrobione z członków Le Noir.",
"13398": "Przybito o nie bezładnie pół-naderwaną łatę ze skóry.",
"13399": "[Pomyśleć, że Głos zaszczycił osobiście moją skromną Contemporary Hall...]",
"13400": "[Choć nie zdołaliśmy znaleźć grupy obcych, których szuka Głos...]",
"13401": "[... moja labelka w końcu zostanie przyjęta do Luxury Hall...]",
"13402": "Pwie musiał zgromadzić tu Rouge, zanim ruszył do Luxury Hall.",
"13403": "... Choć nie wiem, ile sezonów od tego minęło. Mogło być kilkadziesiąt, albo i więcej.",
"13404": "Według tego dziennika pozostawionego przez Rouge, Pwie musiał zgromadzić tu Rouge, zanim ruszył do Luxury Hall.",
"13405": "Warstwa kurzu osiadła na figurze. Nie ma na niej żadnych ubrań.",
"13407": "Piwnica... pogrążyła się w bezładzie. Wielki cykl trwa nadal, lecz przerodził się teraz w żywe piekło, w którym każdy trawi drugiego.",
"13408": "Obcy. Musicie wspinać się dalej, jeśli chcecie spełnić wolę Głosu. Niższe piętra nic dla was nie znaczą.",
"13409": "Pusty stojak ekspozycyjny.",
"13410": "Ta lampa cieplna nie działa.",
"13411": "Ishmael nazwała ją lampą salonową. Wątpię, by zrobiła cokolwiek ponad nagrzanie mi głowy.",
"13412": "... Nigdy wcześniej nie siadałem na tym krześle.",
"13413": "To czy w ogóle jest to „krzesło” z mojego punktu widzenia?",
"13414": "Takie pytania pojawiają się, odkąd wkroczyliśmy do tego domu towarowego.",
"13415": "Nie czas siadać. Musimy jak najszybciej znaleźć drogę stąd.",
"13416": "... Tu jest gałka oczna. Ktoś ją zgubił?",
"13417": "<... Czy ludzie normalnie gubią takie rzeczy jak drobne?>",
"13418": "Tamta kobieta, co podawała się za siostrę Kromer, powiedziała, że te gałki oczne pełnią tu funkcję waluty.",
"13419": "Czyli to <i>jest</i> drobne, co...?",
"13420": "Zanim ktokolwiek zdążył zaprotestować, Rodya wsunęła gałkę do kieszeni.",
"13421": "Zebraliśmy gałkę oczną upuszczoną przez klienta.",
"13422": "Ubrania wiszą tu, niechciane i nietknięte. Być może dlatego, że mało w nich Złotej Skóry.",
"13423": "<color=#E1B643>Mimo wiary, że zawsze można wybierać, nie zdołałeś dokonać prawdziwego wyboru. Więc... uciekaj. Uciekaj od tego losu, od tego systemu.</color>",
"13424": "... Zrozumiałem.",
"13425": "Otrzymano 10 gałek ocznych.",
"13426": "Ktoś zgromadził je tutaj.",
"13427": "Upchano je w tak zapadłej niszy. Prawie jakby ktoś chciał je ukryć...",
"13428": "Wiesz, moda to jeden wielki cykl. Może ktoś schował je tu, aż wrócą do łask?",
"13429": "<Czy to może rzeczy na sprzedaż?>",
"13430": "Bardzo mało przesłanek wspiera tę możliwość. Nie mają prawidłowych metek i nie były konserwowane, Kierowniku.",
"13431": "Hup...! Ała. Nic z tego. Jak zwykle...",
"13432": "C-co ty robisz?",
"13433": "Próbuję wziąć jedną, jasne. Wybacz, Meur, ale możesz podać tę w najlepszym stanie? Jest tam też masa innych rzeczy zmieszanych z ubraniami.",
"13434": "W powietrzu stoi obca won. To musi być dział perfum.",
"13435": "Nie pachnie niczym. Won musiała niemal całkiem wyparować z upływem czasu.",
"13436": "Niemodne ubrania, może? Wrzucono je byle jak w kąt.",
"13437": "Półka z czymś na ekspozycji.",
"13438": "Szyld głosi „OSZAŁAMIAJĄCA WYPRZEDAŻ”.",
"13439": "Jest napisane [Origami CollectioN ° 92, 1 of 5].",
"13440": "<Ludzie, co się stało?>",
"13441": "Licząc Meursaulta, którego obecnie nie ma w toalecie, liczba ta wynosi cztery.",
"13442": "Oh, masz rację. Hmm... Czy jest sposób, by zmienić, komu wolno wychodzić, tak się zastanawiam?",
"13443": "Obawiam się, że nie, młody Hong Lu. Sam żywiłem niemal tożsame podejrzenie i chciałem wyjść w chwilę po powrocie młodej Ishmael i Rodyi... Niestety, drzwi nie pozwoliły mi przejść.",
"13444": "Czterech Grzeszników na piętro. Tyle powiedziała.",
"13445": "I, śmiem zgadywać... skład nie może być zmieniony po jego ostatecznym ustaleniu. Czy dobrze rozumiem?",
"13446": "Lekko przytakiwała na domysł Outis, po czym dodała kolejną uwagę.",
"13447": "... można... zmienić... gdy piętra... się zmienią...",
"13448": "... Trudno, chyba. Wyjdźmy na razie we troje.",
"13449": "Mm. Zachowajcie czujność, drodzy towarzysze.",
"13450": "Nie możemy wyjść z toalety. Heathcliff i Don Quixote wypróbowali niemal wszystko, ale... nic nie poskutkowało.",
"13451": "<Czas znaleźć Meursaulta.>",
"13452": "To... poważny problem. Może to znaczyć, że tylko nam wolno wychodzić.",
"13453": "Na pewno jest sposób, by to obejść.",
"13454": "Czterech Grzeszników... na każde piętro...",
"13455": "... czas... poza tym... nie ochroni...",
"13456": "Argh! Nie możesz dokończyć przeklętego zdania?! Co to w ogóle ma znaczyć?!",
"13457": "Znaczenie, jakie ona zdaje się nieść, jest takie, że jednocześnie wyjść może tylko czworo. Być może jakakolwiek większa liczba niosłaby pewne ryzyko.",
"13458": "<Okej... To jednak wciąż troje, nie? Licząc mnie?>",
"13459": "... Tak.",
"13460": "*puff* Zabicie paru W.C. nie będzie problemem, nawet jeśli staliśmy się W.Z.",
"13461": "Zabicie pary wędrownych klientów to żaden problem, nawet jeśli staliśmy się wiecznie zbłąkani, mówi ona...",
"13462": "<Wiesz co, idźmy po prostu znaleźć Meursaulta, jak powiedziała Rodya.>",
"13463": "<A czemu, widzisz coś tam z przodu?>",
"13464": "To pozostaje temat do omówienia...",
"13465": "Yi Sang pojął dalej, zaciskając i rozluźniając dłoń, podczas gdy przyglądał się nam.",
"13466": "Opanowało mnie to osobliwe wrażenie... które nie mogło być moją samotną ideacją. To temat, który chciałem wam przedstawić.",
"13467": "No... Tak, ciężko to zignorować. Wszyscy osłabliśmy, jak wtedy, gdy po raz pierwszy zawarliśmy kontrakt z Dante.",
"13469": "... To najpewniej nie jest zjawisko trwałe. Pogorszenie waszej sprawności fizycznej bierze się zapewne z osobliwej cechy Grand Magasin Sisyphe.",
"13470": "Problem z samą przestrzenią tego miejsca?",
"13471": "Wejście do Sisyphe okrężną drogą, jak np. przez Suicide Vending Machine, nie zmienia faktu, że weszliśmy w inny stan istnienia jako „klienci” domu towarowego. Ergo, nasze ciała, jakie postrzegamy je w sensie fenomenalnym, musiały zostać zrekonstruowane według reguł tego miejsca, które obejmuje Cień i Symboliczny—",
"13472": "Jakie wy macie niezłe szczęście, co?",
"13473": "W każdym razie, to przecież... <i>ludzkie ciała</i>, które spadły właśnie z góry...? I co ci ludzie w ogóle grzebią...?",
"13474": "<Szybko znajdźmy Meursaulta i wymyślmy, jak stąd wyjść...>",
"13475": "I... przytakuję radzie młodej Rodyi. Ruszajmy niezwłocznie, zaiste...",
"13476": "<Yi Sang prawie ucierpiał przed chwilą. I chyba Sinclair potrzebuje chwili, by dojść do siebie.>",
"13477": "<Zróbmy, jak powiedziała Outis. Zbierzmy się w toalecie, odetchnijmy, a potem ruszamy.>",
"13478": "Dziękuję, Kierowniku...",
"13479": "I... chyba nie mamy żadnych pustych butelek ani... zapasowych dłoni... Przepraszam... ha... ha...",
"13480": "*wzdycha* Nie znoszę tych darmozjadów, których nie stać nawet na te zabiegi. Wynoście się. Zmykajcie. Zajmijcie się sobą.",
"13481": "Ish... Ish też nie zniknie, prawda?",
"13482": "<N-no, teraz zaczynasz mnie straszyć. Nie ściągajmy na siebie nieszczęść...>",
"13483": "No dobrze~ Koniec żartów, ludzie, wychodźcie... T-to już nie jest śmieszne!",
"13484": "<Uh, moment jeszcze...>",
"13485": "<... Dobra, nie wiem, jaki jest ich problem, ale nie sądzę, żeby było się czym przerażać.>",
"13486": "<Meursault! Więc to jest to miejsce, które widziałem... Co ty tu robisz?>",
"13487": "Jest... obecnie w magazynie.",
"13488": "Co to w ogóle ma—",
"13489": "*wzdycha* Tak samo niechętny do tłumaczenia się, jak poza tym miejscem.",
"13490": "... Weszedłem do Grand Magasin, szedłem naprzód i dotarłem do tego sklepu.",
"13491": "Materiał...? Oh, okej. Chyba chcesz, czyli... pożyczyć mundur Meursaulta, tak...?",
"13492": "Czy któryś z was obcych ma więcej zdrowego rozsądku niż ta jedna? Ta jedna nie pojęła ani słowa z tego, co mówię!",
"13493": "To ty—",
"13494": "Wiesz, Ishy... ci ludzie nie oddają Meura tak po prostu. Będziemy musieli się z nimi dogadać.",
"13495": "Jasne, ale układ wymaga komunikacji w obie strony, wiesz...",
"13496": "Rozumiem, co masz na myśli, Ishy. Ishy?",
"13497": "Tylko mówię, że dalsze pytania to chyba nie najlepszy sposób, by ruszyć dalej.",
"13498": "Dobra. To powiedzcie wprost, czego chcecie w zamian za ten, hmm, „materiał”?",
"13499": "<i>Nareszcie</i> kręcimy się do przodu. Dobra, czego chcesz?",
"13500": "Szkoda tak obiecującego materiału... Co robić, co robić...",
"13501": "... Dobra, więc. Odpracujecie wartość materiału, a ja uznam, że jesteśmy kwita. Uznajcie to za pracę na pół etatu. A i tak jesteśmy zawaleni: zmieniamy ekspozycje i arkusze zamówień, by nadążyć za najnowszym trendem.",
"13502": "D-dobra... Co za zlecenie?",
"13503": "Nieopodal jest obszar pełny Mannequinów.",
"13504": "... Mannequinów?",
"13505": "Nie powstrzymawszy się, Ishmael wtrąciła raz jeszcze, lecz szybko zrezygnowała, gdy Rodion pospiesznie posłała jej rozpaczliwe spojrzenie.",
"13506": "Problem w tym, że tamte Mannequiny noszą ubrania pozostające daleko, daleko w tyle za obecnym trendem mody.",
"13507": "A jeśli klienci przychodzący tu na zakupy zobaczą te beznadziejnie przestarzałe Mannequiny i odmówią wejścia do naszego sklepu?",
"13508": "P-prawda... To byłby prawdziwy problem dla sklepu, co nie...? Tak... zupełnie...",
"13509": "Rodya przytakiwała z zapałem, być może odrobinę zbyt starając się wyglądać współczująco wobec losu pracownika.",
"13510": "Tak. A to znaczy, że chcę, byście pomogli Mannequinom dotrzeć do wyjścia.",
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
print(f"parts_87.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
