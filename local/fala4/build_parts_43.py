# -*- coding: utf-8 -*-
# fala4 parts_43: AbEvents seq 4174-4269 (braki: brak). ActionEvents_Mirror3/Mirror4: odłamek z torami, złomowisko kości, szkielet respirator, król bandaże, dłoń dłoni, głębiny świetlówki, lokaj portret, posąg miraż, ślepa figura rejestr, dzwon, chata lawina/kompas, drogowskaz z trupów, Metropolaris pokoju, Czarna Księga Kurokumo Aeng-du.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_43.txt"
OUT = ROOT / "fala4" / "parts_43.json"

RAW = {
"4174": "Test z Przewagą Lenistwa i Zazdrości. Sukces daje podarunek E.G.O Tonienia.",
"4175": '''„A ty co sądzisz?”

Odłamek, zawieszony w powietrzu, zagaduje.

„Te rzeczy, które krążą po torach.”

„Skrępowane są niewidzialną siłą, prawda?”

Odłamek otoczony jest dwoma rodzajami torów. Jedne obracają się dziko, inne łagodnie.

„Ale nie skuwam ich tu dlatego, że chcę.”

„To one przywarły do mnie, widzisz.”

„A ty co sądzisz?”''',
"4176": "Skrępowane budzą naszą litość.",
"4177": "Test z Przewagą Ochłoty i Gniewu. Sukces podnosi poziomy Tożsamości na Przydziale",
"4178": "Skuwający budzi naszą litość.",
"4179": "Test z Przewagą Ochłoty i Zazdrości. Sukces daje podarunek E.G.O bez atrybutu.",
"4180": '''To miejsce wygląda jak gigantyczne złomowisko.

Wszelkiego rodzaju śmieci trafiają tu, by zostać spalone.

Różnica jest taka, że to złomowisko gromadzi wyłącznie kości.

Kości ludzi, kości zwierząt i kości czegoś, co nie jest ani człowiekiem, ani zwierzęciem

Wszelkie kości trafiają tu.

Z kup słychać słaby głos, lecz jest on zbyt mdły, by go rozróżnić''',
"4181": "Szukamy źródła głosu.",
"4182": "Test z Przewagą Smutku i Ochłoty. Sukces daje podarunek E.G.O Tonienia.",
"4183": '''Szuuu-chk.

Szuuu-chk.

Leży szkielet, wydający złowieszcze, natrudzone dźwięki.

W jego kręgosłupie widnieje cień kogoś.

Czy ten cień oddycha, warto się zastanowić.''',
"4184": "Podnosimy respirator i przykładamy go do jego ust.",
"4185": "Test z Przewagą Dumy i Smutku. Sukces daje podarunek E.G.O Poise.",
"4186": "Obserwujemy.",
"4187": '''Cień w czaszce był tylko uczuciem, które nie chciało odejść.

Uraza. Pokuta. Wszystko to na nic. Więc cichnie i znika.

Pozostaje tylko pusta czaszka.''',
"4188": '''Jest istota przywiązana do przepięknie zdobionego krzesła.

Wygląda, jakby strzelała w tę stronę surowym spojrzeniem.

Próbuje coś powiedzieć... lecz jej usta są skrępowane.

Król na tronie wije się i szarpie, próbując się zbliżyć... lecz skuwające go rzeczy wciągają go z powrotem.

Piękne lecz okrutne karmazynowe pasy tkaniny. Ciągną bezlitośnie. To...''',
"4189": "... Bandaże.",
"4190": "Test z Przewagą Dumy i Gniewu. Sukces daje podarunek E.G.O bez atrybutu.",
"4191": "... Łańcuchy.",
"4192": "Test z Przewagą Dumy i Zazdrości. Sukces podnosi poziomy Tożsamości na Przydziale.",
"4193": '''Słychać szorowanie ciężkich kamieni o siebie.

Co wyglądało jak dłonie, zbudowane jest z czarnych kamieni.

Na czubkach palców przymocowanych do dłoni są mniejsze dłonie i mniejsze palce.

Wyciąga ku nam dłoń dłoni.''',
"4194": "Uściskujemy dłoń.",
"4195": "Odsuwamy rękę.",
"4196": '''Głos przemawia.

„Tak. Głębiny morza to ciemne miejsce.”

„Lecz na końcu tej ciemnej ścieżki jest światło.”

„Bo są tam rzeczy, które świecą w ciemności.”

„Idźmy tam.”

„I będziemy świecić jaśniej niż cokolwiek w tym ciemnym miejscu.”

„Wszyscy zostaliśmy porzuceni, tak. Ale wszyscy mieliśmy marzenia. Pamiętasz?”

„No cóż, spełnijmy nasze marzenia. Zatonijmy razem w głębiny.”

Przybite do pleców istoty matowe świetlówki migoczą.''',
"4197": "Mówimy, że zatoniemy razem.",
"4198": "Test z Przewagą Lenistwa i Smutku. Sukces daje podarunek E.G.O Rupture.",
"4199": "Naprawiamy migoczące świetlówki istoty.",
"4200": "Test z Przewagą Lenistwa i Zazdrości. Sukces daje podarunek E.G.O Poise.",
"4201": "Wyrywamy świetlówki.",
"4202": '''„Nie. Jeszcze nie dotarliśmy do celu.”
„Wciąż mogą migotać dalej.”
„Musi świecić i świecić aż do ostatniego drgnienia.”
„Oddaj to.”''',
"4203": '''To korytarz wielkiego, drewnianego dworku. Jego deski są starożytne.

Z daleka dobiega skrzypienie desek. Ktoś idzie w tę stronę.

„Mój pan miał bardzo nieszczęśliwe życie.”

„Jestem lokajem tego domu.”

„Działy się tu smutne, smutne rzeczy. Wiele smutnych rzeczy.”

„Nadal noszę przy sobie portret mojego pana, bo nikt już go nie pamięta.”

„No i jak? Dobrze widać?”''',
"4204": "Odpowiadamy, że słabo widać.",
"4205": "Test z Przewagą Zazdrości i Dumy. Sukces daje podarunek E.G.O Tonienia.",
"4206": "Odpowiadamy, że dobrze widać.",
"4207": "Test z Przewagą Zazdrości i Lenistwa. Sukces podnosi poziomy Tożsamości na Przydziale.",
"4208": "Odpowiadamy, że jest za bardzo zakurzone, by rozpoznać.",
"4209": "Test z Przewagą Smutku i Lenistwa. Sukces daje podarunek E.G.O Poise.",
"4210": '''Tam stoi ogromny, skrzydlaty posąg z marmuru.

Jego ramiona i głowa jednak nie są z kamienia.

Zamiast tego migota tam przezroczyste, twarde światło.

Migocząca, mirażowa głowa dmie w trąbę. Jedno z ramion trzyma klingę.

Ku czemu powstał ten posąg?''',
"4211": "Modlimy się przed posągiem.",
"4212": "Test z Przewagą Ochłoty i Żądzy. Sukces daje podarunek E.G.O Cięcia.",
"4213": "Oddalamy się.",
"4214": "Test z Przewagą Ochłoty i Gniewu. Sukces daje podarunek E.G.O bez atrybutu.",
"4215": '''Ktoś ciężko i gniewnie dyszy.

Wielka, górująca figura drży i trzęsie się. Jego oddech jest natrudzony.

Trudno powiedzieć, czy z gniewu, czy ze smutku.

„Ty! Kto tam?!”

Figura odzywa się do ciebie.

„Popatrz na to. Co do diabła tu jest napisane?”

Figura, wciskając ci kawałek papieru, wygląda na ślepą. 

Papier mówi, że sekret dotyczący... czegoś... musi być strzeżony.

To zapis dotyczący pewnego pacjenta.

„Powiedz. Co jest napisane na papierze?”''',
"4216": "Test z Przewagą Smutku i Żądzy. Sukces daje podarunek E.G.O bez atrybutu.",
"4217": "Mówimy figurze, że to nic.",
"4218": "Test z Przewagą Smutku i Lenistwa. Sukces daje podarunek E.G.O Obuchowych.",
"4219": '''Dzwon bije.

Kilka razy skrzypi...

I bije znów.

Dzwon bije, by oznajmić czas. Odchyla się aż do końca, jakby zaraz miał się przewrócić... po czym odzyskuje równowagę.

Za każdym razem, gdy odzyskuje równowagę, rozbrzmiewa dźwięk zepsutego dzwonu.

Dzwon niestabilnie odchyla się znowu.''',
"4220": "Pomagamy dzwonowi odzyskać równowagę.",
"4221": "Test z Przewagą Zazdrości i Ochłoty. Sukces podnosi poziomy Tożsamości na Przydziale.",
"4222": "Odchylamy go jeszcze dalej.",
"4223": "Test z Przewagą Zazdrości i Lenistwa. Sukces daje podarunek E.G.O Drgania.",
"4224": "Co tu się wydarzyło?",
"4225": "Sprawdzamy.",
"4226": '''W chacie znajdujesz wrzący garnek.

Wielu musiało zginąć w zimnie, nie trafiwszy na tę chatę.''',
"4227": "Omijamy ją.",
"4228": '''Chata została całkowicie pogrzebana przez lawinę.

Chata, która była jedyną rozpoznawalną budowlą w tej wiosce, całkowicie znika z pola widzenia.''',
"4229": '''Leży tam kompas, który wciąż się kręci, niezdolny znaleźć kierunku.

Krzyki cichną, gdy tylko podnosisz kompas.''',
"4230": '''Krzyki zagubionych dalej niesie echo.

Można by sądzić, że znają drogę... ale w tym bezkresnym polu śniegu kierunku nie ustalisz.''',
"4231": "Może chwilę odpoczniemy?",
"4232": "Odpoczywamy chwilę.",
"4233": '''Po krótkim odpoczynku zauważasz, że mróz trochę zelżał.

Droga naprzód niepewna... ale i tak ruszamy dalej.''',
"4234": "Omijamy ją",
"4235": '''Droga przed nami to bezkresna zawieja.

Odpoczynku takiego jak przed chwilą długo nie będzie łatwo znaleźć.''',
"4236": '''Na zaśnieżonej górze stoi samotny drogowskaz.

Z bliska widać, że to wcale nie drogowskaz.

A jednak pełni funkcję drogowskazu.

Sztywne trupy wskazują różne strony swymi zmarzniętymi ramionami.

Co czeka na końcu ścieżek, które wskazują te palce?''',
"4237": "Na północ, gdzie wskazuje rozerwane ramię.",
"4238": '''Na końcu ścieżki jest popielna wioska, spalona doszczętnie.

Większość budynków to ruiny, jakby ta wioska była niegdyś epicentrum wielkiej eksplozji.

Zamieśnia niosą ze sobą zapach spalenizny.

Na tym popielnym gruzie, pogrzebanym pod popiołem i śniegiem, wyróżnia się chata.''',
"4239": "Na wschód, gdzie wskazuje ostrzegająca dłoń.",
"4240": '''Widnieje ciemna jaskinia.

Z jaskini rozchodzą się przerażające wrzaski. Kakofonia strasznych krzyków.''',
"4241": "Na zachód, gdzie wskazuje połamana dłoń.",
"4242": '''Za zamieśnią pojawia się grządka kwiatów. Wygląda raczej nie na miejscu.

Może to będzie miejsce odpoczynku.''',
"4243": "Postanowiliśmy zignorować drogowskaz z dłoni i przejść obok.",
"4244": "Co zrobimy?",
"4245": "Omijamy miasto.",
"4246": '''„Róbcie, co chcecie.”

„Czas nie leczy wszystkich ran. Zamienia je jedynie w blizny.”

„Pewnego dnia zatęsknisz za nami. Zatęsknisz za naszym światem, gdzie nikt nie może ranić ani być rannym przez nikogo.”''',
"4247": "Spacerujemy po mieście, gdzie nie ma nikogo i nie ma kogo spotkać.",
"4248": '''Miasto było nieskończenie rozległe, a nikt nawet nie ośmiela się oddychać, gdy idziemy.

A jego obywatele są na zawsze w pokoju.''',
"4249": "Pomimo wszystko próbujemy uścisnąć dłoń.",
"4250": '''„NIE NIE NIE NIE NIE NIE!”

„NIE MA TEGO, CO MOGŁOBY MNIE ZRANIĆ. NIE PATRZ NA MNIE. NIE PODAWAJ MI RĘKI. NIE RANI MNIE.”

Istota krzyczy, znikając. Zostawia po sobie coś.''',
"4251": "Cofamy się i chowamy rękę.",
"4252": '''W ogóle nie miało dłoni, by uścisnąć naszą.

Opuszczasz swoją zagubioną, zbłąkaną rękę.''',
"4253": '''Witamy. To miasto pokoju, Metropolaris.

W Metropolaris nikt nie może zostać rannym.

Istota nazwała to miastem... lecz nie ma tu nic.

Jedyną rozpoznawalną istotą jest ta, która wita cię, nawet w twoją stronę nie patrząc.''',
"4254": "Pytamy, czy są inni obywatele.",
"4255": '''„Są. Gdzieś.”

„Ale nie da się ich spotkać.”

„Obywatele tego miasta nigdy nie widzą się i nie dotykają. To nasza rewolucyjna polityka.”

„Jeśli nikt nie może dotknąć innego...”

Dodaje istota, z nutą dumy w głosie.

„... to nikt nie może nikogo zranić.”''',
"4256": "Prosimy o uścisk dłoni.",
"4257": '''„Co pan robi?”

„Wyciąganie rąk... dotyk to tabu.”

„Jeśli nasze dłonie się dotkną, ja będę ranna. Ty też zostaniesz ranny.”

„A pewnego dnia... wszyscy będą ranni.”''',
"4258": "Wybierz, by zdobyć podarunek E.G.O Poparzenia i podarunek E.G.O Rupture",
"4259": "Zdobądź podarunek E.G.O Krwawienia zależnie od następnego wyboru",
"4260": "Wybierz, by mieć 50% szansy na podarunek E.G.O bez atrybutu.",
"4261": '''„Dziękujemy, wielkie dzięki...”

Mieszkańcy, oswobodzeni od groźby Kurokumo Clan, po kolei kłaniają się i dziękują nam.

„Lecz... Nie wyglądacie na miejscowych.”

„Jeśli nie przeszkadza to naszemu pytaniu... kimże jesteście?”''',
"4262": "Czarna Księga — wybór #2",
"4263": "Mówimy, że po prostu przechodzimy obok.",
"4264": '''„Eee...?”

Mieszkańcy wyglądają na zdezorientowanych.

„Po prostu... „przechodzi pan obok” z taką gromadą ludzi za sobą?”

Może powinienem był się bardziej zastanowić, zanim odpowiem...

„Po co pan nam pomaga, skoro nie ma nic do czynienia z Kurokumo Clan...?”

Spojrzeli na siebie, wyraźnie zdezorientowani.

„N-niemniej dziękujemy.”

„U-udanych dalszych przechadzek!”

Po tych słowach pośpiesznie oddalili się z miejsca.''',
"4265": "Mówimy, że jesteśmy z Blade Lineage.",
"4266": '''„To teren Kurokumo Clan od tej pory.”

„Trudno wam zrozumieć, że za korzystanie z naszej drogi trzeba płacić myto? Co?”

Ludzie w szatach Kurokumo Clan zasłaniają drogę nieuzbrojonym mieszkańcom, strasząc ich.

„... Widocznie ta wymówka wystarczyła im, by dotlić i nasz teren.”

Aeng-du nie ukrywa swojej oburzenia. Zgrzyta zębami.

Co z nimi zrobimy?''',
"4267": "Czarna Księga — wybór",
"4268": "Ratujemy mieszkańców.",
"4269": "Przymykamy oko.",
}

lines = [l for l in SRC.read_text(encoding="utf-8").splitlines() if l.strip()]
expected = {}
en_by_seq = {}
for l in lines:
    seq, rest = l.split("||", 1)
    expected[seq.strip()] = rest
    en_by_seq[seq.strip()] = rest.rsplit("|", 1)[1]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|\{\w+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_43.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
