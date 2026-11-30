# -*- coding: utf-8 -*-
# fala4 parts_95: RPGSystem 139 seq (14491-14630) — śmierć Alterationist (nożyczki=szkielet),
# narady pełzających Noirów (Agenda/protokół), dziecko przyjęte przez kramarkę (czerwona
# chusteczka), instalacje-artefakty na skórze, centrala łączności, Otrzymano Martwego Ptaka.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_95.json"
LO, HI = 14491, 14630

RAW = {
"14491": "W odróżnieniu od ostatniej próby... być może zdołam odroczyć naradę.",
"14492": "<No? To... kwestia twoja.>",
"14494": "... Wciąż pełno narady.",
"14495": "Przerwiesz naradę, a staniesz się dwoma.",
"14496": "... Nieźle to robisz.",
"14497": "Gdy usunęliśmy parę nożyczek, reszta ciała Alterationist rozsypała się jak sztuka odzieży zdjęta z wieszaka.",
"14498": "Droga jest teraz... zaryglowana. Cokolwiek Rouge zechcą teraz utkać w istnienie, nie da się tego cofnąć. Nieodwracalnie uczyniliście się wrogami Noirów.",
"14499": "Cięcie... nie jest jedynym celem nożyczek... Czasem... nożyczki to jedyna droga... rozplątania splątanego bałaganu nitek...",
"14500": "Zabierzcie moje nożyczki ze sobą... obcy... z opadającymi szwami ramion...",
"14501": "Zajrzeliście w puls... Pewnie... zrobicie... dobry użytek z tego...",
"14502": "Alterationist już się nie porusza.",
"14503": "<Weźmy jej parę nożyczek i wróćmy do kramarki Rouge.>",
"14505": "Urwaliśmy parę nożyczek—które, jak teraz widzę lepiej, mogły być nawet jej szkieletem—z tułowia Alterationist.",
"14506": "Tędy nie przejdziemy.",
"14507": "Czy potrzebujeście czegoś przerobić?",
"14508": "Mogę łatać, i mogę naprawiać. Czego byście chcieli?",
"14509": "Wyłoniliśmy się w okrągłym pokoju, którego ściany obite były wielobarwnymi szpulami nici i płatami uciętej tkaniny. W centrum stała postać, której ramiona poruszały się w górę i w dół, gdy zszywała coś w starannie uregulowanym rytmie.",
"14510": "Po prostu nie widzę w was tego samego gorącego pożądania. Mam jednak inne przedmioty dostępne do kupienia.",
"14511": "<Wygląda na to, że chodzenie prosto do rzeczy nie zadziała na nią... To nie to, co się stało ostatnim razem.>",
"14512": "Być może... moglibyśmy zaopatrzyć się w parę nożyczek przy następnej okazji, Kierowniku.",
"14513": "<Nie sądzę, byśmy mieli jakikolwiek inny wybór.>",
"14514": "No... to po co nam w ogóle była potrzebna para nożyczek?",
"14515": "Nożyczki, gdy doprowadzone do perfekcji, tworzą znakomite bronie. Czy do tej pory nie pojąłeś, że każda akcja, którą podejmuje Kierownik Wykonawczy, podparta jest doskonale rozsądnymi wyjaśnieniami?",
"14516": "Um... Halo?",
"14517": "Szw ramion opadające odrobinę za nisko... brzegi rękawów o piędź za krótkie. Przy tej będzie wiele pracy. No, więc co byście chcieli kazać sobie przerobić?",
"14518": "Chcielibyśmy zaopatrzyć się w parę nożyczek.",
"14519": "... Co? Nożyczki?",
"14520": "... Moje nożyczki nie są narzędziami do wieszania i sprzedawania z półek towarowych. Nie rozstaję się z moimi ostrzami dla byle kogo, rozumiecie.",
"14521": "Zarezerwowane są dla klientów, których oczy migoczą pożądaniem, by <i>ciach-ciach</i>. Jak Noiry, moi długoletni klienci—zawsze do mnie zaglądają, bym utkała im tkaninę.",
"14522": "Jesteście... dobrze zaznajomieni z Noirami?",
"14523": "Od jakiegoś czasu regularnie zaopatruję ich w tkaniny, więc można by rzec, że jesteśmy partnerami.",
"14524": "Noiry ostatnio całkiem zajęte—rozsiewają i wywęszczają opowieści, podejrzewając, że ci czerwoni knują niedobre rzeczy.",
"14525": "Niiiiie smuuuućcie siiiiię... Niiiiie smuuuućcie siiiiię...",
"14526": "Głos raz zaszedłszy... jak zachodzące słońce... nigdy nie wróci...",
"14527": "Kierowniku Wykonawczy, wygląda na to, że ich jedyną odpowiedzią będzie powtarzanie „jesteśmy na naradzie” ad nauseam.",
"14528": "... Tak, nie trzeba się z nimi rozmawiać.",
"14529": "Hm, wygląda na to, że blokują przejście.",
"14530": "Punkt obrad 1: Kto jest tkaniną wierzchnią, a kto podszewką?",
"14531": "Punkt obrad 2: Kto jest prawą ręką, a kto lewą ręką?",
"14532": "Mmm, mmm. Dobre punkty. Wpiszmy je oba do protokołu.",
"14533": "Podchodzenie do nich może być niebezpieczne... Powinniśmy wrócić tu później?",
"14534": "<... Rozmawianie z tymi rzeczami raczej nic nie da, ale...>",
"14535": "Przepraszamy, pozwolilibyście wejść do sklepu za wami?",
"14536": "Narada! Tyle narady!",
"14537": "Więc nie wejście. Nie ma miejsca na nic innego.",
"14538": "Jaki smak ma narada?",
"14539": "Słony, tak słony. Słony jak łzy. Zbyt słony, by ktokolwiek go przełknął.",
"14540": "Narada się nie skończy. Przełknij naradę, by skończyć debatę. Lecz nie da się przełknąć.",
"14541": "... No, to o czym jest ta narada?",
"14542": "Hę? Nie byli wcześniej dalej, po tamtej stronie korytarza?",
"14543": "<Jest droga na południe od sklepu Rouge. Może weźmiemy tę trasę na drugą stronę.>",
"14544": "<Tak. Kiedy tu dotarli?>",
"14545": "Wpełzły tu. Kraduchu-kraduchu.",
"14546": "Narada się skończyła.",
"14547": "Punkt obrad: Ciepły aromat. Aromat życia. Czyj jest?",
"14548": "Więc kraduchu-kraduchu. Zakradanie. Kraduchu-kraduchu. Zmniejszanie dystansu.",
"14549": "<Hej, Meursault... Myślę, że mogą być...>",
"14550": "<... po tamtym kawałku ciała, który niesiesz.>",
"14551": "To zdaje się być najbardziej prawdopodobne wyjaśnienie.",
"14552": "Cś... Będziemy musieli opłynąć dookoła tego monstra, by dotrzeć na drugą stronę, Kierowniku Wykonawczy.",
"14553": "Hę? To nie zajęło zbyt wiele czasu.",
"14554": "<Tak w ogóle, skoro mamy tu pokazać dziecko kramarce Rouge, idźmy do jej sklepu.>",
"14555": "Sprawne jak zawsze, Kierowniku Wykonawczy—hm?",
"14556": "... Co to za rzecz za tobą?",
"14557": "<To... prawdziwa postać nowego „Głosu”, o którym mówią Rouge. Chyba.>",
"14558": "<Jedna z Rouge poprosiła nas, byśmy się nimi zaopiekowali, więc... postanowiliśmy, że dzieciak pójdzie z nami przez jakiś czas.>",
"14559": "Rozumiem... To czemu oni stoją tak daleko od nas?",
"14560": "Dziecko zdaje się być niepokojone naszą obecnością.",
"14561": "Hmm... Nie zdaje się zagrażać nam w tym momencie...",
"14562": "... ale nie chcecie mieć bytów o podważalnych intencjach idących z tyłu, Kierowniku Wykonawczy—błagam cię, pozostań czujny. W przeciwieństwie do twojej zawsze-wiarygodnej i godnej zaufania Outis, zawsze grozi podstęp od takich nieznanych czynników.",
"14564": "Co się dziej— ...! Szukajcie osłony, Kierowniku Wykonawczy!",
"14565": "Aaaaah!? O-ona eksplodowała!",
"14566": "Uu...?",
"14567": "…?",
"14568": "Ah... Ahh... Przyprowadziliście je do mnie... Jestem prawdziwie błogosławiona...",
"14569": "Oh, Głosie najdroższy, niech twoja obecność będzie czczona... Przygotowałam skromny dar w oczekiwaniu na twoje obiecone nadejście...",
"14570": "Proszę... Proszę, weź to.",
"14571": "Uu...?",
"14572": "Kramarka wyjęła czerwoną chusteczkę—najwyraźniej własnego wyrobu—i starannie położyła ją na dłoniach dziecka.",
"14573": "Wycofała się z widoczną czcią, a widząc dziecko trzymające jej dzieło, zaczęła drżeć jak bomba gotowa do wybuchu.",
"14574": "Aaaaah... Oni je przyjęli! Oni przyjęli moje dzieło...!",
"14575": "Nic nie mogłoby sprawić, żebym była szczęśliwsza niż to... Oh, Boże mój... Nie mam już żadnych potrzeb... Weź mnie, jestem twoja...!",
"14576": "Nic ci nie jest? Czy nie dotknęła cię żadna z tej szmety—",
"14577": "<Nic— Nic mi nie jest.>",
"14578": "Nnh... Uu...",
"14579": "<... Tego się <i>nie</i> spodziewałem.>",
"14580": "... Czyli nie doświadczyłeś tego wcześniej.",
"14581": "Gdy podniosłem wzrok, dziecko już przebiekło na dystans, który zdawało się uznało za bezpieczny od nas... Coś w tym sprawiło, że serce zadrżało mi odrobinę.",
"14582": "<Zastanawiam się, czy rdzeń kręgowy Rouge znów będzie ważny?>",
"14583": "Tego nie da się rzec z pewnością. Jednakże zalecane jest, byśmy zabrali z sobą każdy przedmiot, który potencjalnie może się przydać.",
"14584": "<... No, weźmy to z sobą i ruszajmy od razu na górę.>",
"14585": "Zrozumiano.",
"14586": "... zapomnieli, jakie dzieło próbowali stworzyć, lub w ogóle faktu, że było to dzieło.",
"14587": "<... Stali się klientem.>",
"14588": "<To ostatnia z serii, chyba...>",
"14589": "Ah...! Na tej skórze coś jest napisane.",
"14590": "[... Dzieła tworzone z ludzkich ciał dla taniego efektu szoku dawno wyszły już z mody w obecnym duchu czasów.]",
"14591": "[Ale... ten dom towarowy zdaje się nie dostał tej wiadomości.]",
"14592": "[Zaczyna mi brakować materiału. Brakować inspiracji. Nikt tu naprawdę nie ceni mojej sztuki—oni wszyscy mają obsesję na punkcie ubrań i nic więcej. Wtedy...]",
"14593": "[... Lecz te sprzedają się dobrze. Le Rouge zdaje się trochę cenić te... żałosne wymówki dzieł, które świat zewnętrzny uważa za nic więcej niż masowo produkowany śmieć...]",
"14594": "[Jeśli są dla nich czegoś warte, mogę sprzedawać te, zarabiać pieniądze—gałki oczne. Wtedy kupię lepsze ubrania, wtedy ja—]",
"14595": "<Jest więcej instalacji jak ta, ale te nie miały przyczepionych żadnych tytułów.>",
"14596": "Być może byli zbyt zawstydzeni, by przyczepiać swe imię do tych dzieł, lecz bardziej prawdopodobne wyjaśnienie to po prostu...",
"14597": "Jest tu mnóstwo dziur. Możliwe, żeby coś w nie wpinać.",
"14598": "Te nie były połączone od dłuższego czasu. Gniazdka pełne kurzu.",
"14599": "Każda dziura ma taśmą przyklejoną metkę u góry. Na metkach kiedyś coś było napisane, lecz teraz są wyblakłe i nieczytelne.",
"14600": "Nie słychać niczego.",
"14601": "Brzmi jak gwar odległego tłumu.",
"14602": "Cicho. Pewnie pomylono z jakimś innym dźwiękiem.",
"14603": "To urządzenie wygląda jak wentylator. \\nW środku tak zakurzone... Musiał być zepsuty od jakiegoś czasu.",
"14604": "Cienka warstewka... kurzu wewnątrz długiej szczeliny.",
"14605": "Zwalone gruzy blokują drogę. Nie ma drogi ponad ani wokół nich.",
"14606": "Nie znam żadnych gier, które używają tych kości.",
"14607": "Przypadkowe oczka i litery rozrzucone na jego ścianach bez rymu ani racji.",
"14608": "Bezużyteczna, ciężka kość.",
"14609": "Dziwna kość.",
"14610": "Hm, ciekawe co to jest? Jakiś rodzaj urządzenia nadawczego?",
"14611": "<To centrala do łączności.>",
"14612": "Co to jest centrala do łączności?",
"14613": "... Czy mieliście kiedyś dostęp do jednego z tych urządzeń, Kierowniku Wykonawczy?",
"14614": "<Uh... Nie, po prostu czytałem o tym raz w broszurze.>",
"14615": "... Jak przystało na naszego Kierownika Wykonawczego! Wasza rosnąca namiętność do nauki jest najprawdę godna podziwu.",
"14616": "Outis zdaje się chwilę nad czymś rozważać.",
"14617": "Sposób, jakim te rurki obijają ścianę, przypomina mi masywne organy piszczałkowe.",
"14618": "Choć nie wiem, czy to do słuchania, czy przekaźnictwa, ale...",
"14619": "... wyobrażanie sobie, że ktoś może podsłuchiwać moje każde słowo, wydając mi rozkazy z miejsca, którego nie mogę widzieć... dziwna trwoga bulgocze z dna mojego żołądka.",
"14620": "Spojrzenie nie jest związane ograniczeniami widzenia, zdaje się.",
"14621": "Kilka ptaków leży pod długą, trąbkowatą rurą.",
"14622": "<color=#cf0000>Nie... nie pojmuje tego... nie wolno ci pojąć...</color>",
"14623": "Gdy podnoszę jednego z ptaków, głos się urywa.",
"14624": "Otrzymano Martwego Ptaka.",
"14625": "Coś migocze między smugami światła słonecznego.",
"14626": "Meursault wyciągnął migoczący przedmiot. To stary dyktafon.",
"14627": "... Czy to tylko ja, czy ten płaszcz się kurczy?",
"14628": "Te to skarpety, które stały się całkiem popularne wśród klientów na czwartym piętrze. Takie, które można założyć po prostu je nosząc.",
"14629": "S-Skarpety? To płaszcz!",
"14630": "Funkcjonalne skarpety. Wystarczy je wsunąć, bez trudu schylania się.",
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
print(f"parts_95.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
