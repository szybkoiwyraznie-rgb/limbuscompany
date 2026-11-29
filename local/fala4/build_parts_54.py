# -*- coding: utf-8 -*-
# fala4 parts_54: Announcer 5236-5331 (tl_input_54; EpiSode_7 5236-5261, FullStop_25
# 5262-5293, Gebura_39 5294-5331). Kanon: Effie/Saude/Tamaki/Gebura/Hod/Chesed EN 1:1;
# Zespół Dyscypliny (Disciplinary), Zespół Opieki (Welfare); Manager→Kierownik (E-031);
# Workshop/Singularity/Anomalia; wielogłos = „- " per linia (Gebura bez prefiksów).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_54.json"
LO, HI = 5236, 5331

RAW = {
"5236": '''„- Ktoś u Was wygląda na rannego.
„- Spróbujmy odciąć uwagę wrogów i skierować ją gdzie indziej.''',
"5237": '''„- Zbyt wiele strat wśród naszych. Nic dobrego...
„- Nie umierajcie sobie tylko dlatego, że można wrócić do życia, dobrze?''',
"5238": '''„- Oho, rozkręciliście się nieźle. Czuję to nawet przez mikrofon.
„- Tak. Ten atak będzie skuteczny, o ile trafi.''',
"5239": '''„- Zrobili naszym sojusznikom... <i>coś</i>.
„- Hm... Kierowniku, lepiej zróbcie coś, by to rozładować.''',
"5240": '''„- Okej, są w strefie operacyjnej.
„- Transmisja przyjęta.''',
"5241": '''„- Najlepsza operacja to ta bez urazów, dobrze?
„- Ach, dla nich może to być i tak przesądzone.''',
"5242": '''„- Ta ofensywa będzie naszą największą i zarazem ostatnią szansą.
„- Skupienie. Widziało się zbyt wielu, którzy ginęli, bo zbyt prędko się rozluźnili.''',
"5243": '''„- Wygląda to... na taktycznie niekorzystne.
„- Cóż... nie zawsze trafia się wszystko, prawda? W przeciwieństwie do nas, którzy trafiają zawsze.''',
"5244": '''„- Ocena skuteczności ataku... Negatywna.
„- Hm... trzeba będzie dla tego kontrahenta opracować inną metodę.''',
"5245": '''„- Może po prostu marnujecie na nich czas...
„- Wymagana będzie im nowa ocena zagrożenia.''',
"5246": '''„- Patrzcie, jakiś zachwiany wróg~
„- Zajmijmy się nim. Metody humanitarne... nie będą potrzebne.''',
"5247": '''„- Ła, kompletnie rozbite!
„- Część odpadła w całości. Ładne trafienie.''',
"5248": '''„- Raport powykonawczy. Zaobserwowano ubytek jednej części.
„- I to, dodam, jakże gruntowny.''',
"5249": '''„- Czekaj, coś im sił przybywa...
„- Wygląda, że coś podniosło ich morale. Trzeba rozpoznać ich zdolności, nim ruszycie do ataku.''',
"5250": '''„- Coś im nie wyszło.
„- Wygląda, że nasz podstęp zadziałał. Teraz tylko rozdzielić i pokonać?''',
"5251": '''„- Czekaj... Coś łapie się na radarze.
„- Tak, atmosfera osobliwa... Jednostki na miejscu, obserwujcie bacznie rozwój sytuacji.''',
"5252": '''„- Zagrożenie w drodze! Powtarzam, zagrożenie w drodze!
„- Pamiętasz, Saude? To jak wtedy, gdy snajper miał celownik osadzony tuż na moim czole.''',
"5253": '''„- Przyjęte. Tu Saude.
„- I Effie.
„- To my poprowadzimy dowodzenie misji.''',
"5254": '''„- Cel unieszkodliwiony.
„- Zgłosimy ten występ do działu kadr.''',
"5255": '''„- Potwierdzono liczne straty wroga.
„- To było totalne zmiażdżenie~''',
"5256": '''„- Trafienie krytyczne!
„- Ta bitwa prawie nasza, co?
„- Tak, słychać ją było aż u nas.''',
"5257": '''„- Uff~ Ziemia dygota nawet u mnie.
„- Tak, wdzarcie bez zarzutu.''',
"5258": '''„- Łe, ktoś bombardowanie urządził?
„- Nasze poniosły miażdżący cios! W ukrycie, natychmiast!''',
"5259": '''„- Tamten atak wyrządził u nas niemałe szkody...
„- Radziłbym się wycofać i na razie przegrupować.''',
"5260": '''„- Wasze straty są zbyt wielkie. Powinniście rozważyć opatrzenie rannych.
„- Oni... nie walczą aż na śmierć, prawda?''',
"5261": '''„- Ah, proszę o potwierdzenie. Za dużo rannych w waszej drużynie...
„- Tak. W tym tempie nie utrzymają pełnej zdolności operacyjnej.''',
"5262": '''„- O, dobra decyzja.
„- Ważniejsza od strzelania na oślep jest uważna obserwacja wrogów.''',
"5263": '''„- Ogień na cel. Bardzo dobrze.
„- Aha. Trzymajcie tempo.''',
"5264": '''„- Lubię dobre odwrócenie losu.
„- Odwrócenie losu, mój... zawsze ledwo uchodzimy z misji z życiem.
„- W końcu zawsze wygrywaliśmy. Tym się liczy.''',
"5265": '''„- W takim tempie wszyscy pomrą.
„- Ciasniejsza formacja może pomóc przetrwać kolejne fale.''',
"5266": '''„- Szeregi się przerzedzają...
„- Cóż, takim właśnie jest Miasto. Nie na czatach, albo padniesz pierwszy w kolejce do rzeźni.''',
"5267": '''„- Wyglądają dobrze.
„- W tym tempie mogliby nawet powalczyć o zlecenia wyższej trudności.''',
"5268": '''„- Psycha mi puszcz... Na co oni czekają?
„- Może upadek morale. Chyba warto dać im chwilę na oddech.''',
"5269": '''„- Hm. Na twoim miejscu cofnąłbym ich nieco do tyłu.
„- Hej, jest tu napisane, że mamy ich dopingować, a nie doradzać taktycznie.''',
"5270": '''„- Misja rozpoczęta.
„- Rozgryźcie schematy i nie gubcie skupienia, dobrze?
„- A gdy się zacznie... nie przestawajcie naciskać spustu, aż się skończy.''',
"5271": '''„- Pamiętasz ten jeden raz? Mieliśmy wtedy jedną kulę na dwóch.
„- I trzech pozostałych wrogów. Tamaki skończył ich jednym strzałem.
„- Może zdziałają coś podobnego.''',
"5272": '''„- Właściwa kula na właściwy cel.
„- No... pewnie rada, która dotyczy więcej niż samych kul. Pewnie.''',
"5273": '''„- Czysty przepał na amunicji...
„- Ile ich tam leją w coś, przez co i tak nie przebije?''',
"5274": '''„- Wciąż walczą? Powinni po prostu porzucić broń i—
„- Co ty za brednie?!
„- Nie porzuca się tak po prostu broni.''',
"5275": '''„- Macie otwarcie. Czysty strzał...
„- Wystarczy jeden strzał.
„- ... Ludzie, to nie nasze zlecenie.''',
"5276": '''„- Części celu odłamkowane.
„- Dobrze. Jedna dziura załatana.''',
"5277": '''„- Jest! Teraz ogień!
„- Prawidłowo. Bez ekscytacji, powoli—
„- Powoli, mój... Nie mogą po prostu zmasować ognia na rozbitej części?''',
"5278": '''„- Wyglądają rozpaleni... Może coś wzięli.
„- Tak, nie. To nie jest dobry moment na atak.''',
"5279": '''„- Przybliż tutaj.
„- Hm... Nie wyglądają najlepiej. Czas nacisnąć atak.''',
"5280": '''„- Z jakiego to Warsztatu? Nigdy czegoś takiego nie—
„- Może wcale nie z Warsztatu. A gdyby broń oparta na Singularities?''',
"5281": '''„- Coś się tam dzieje...
„- Tamten. Szykuje coś, na pewno.''',
"5282": '''„- Proste zlecenie w tym miesiącu. Siedzimy, oglądamy nagranie i komentarzujemy.
„- Ładnie~ Wygląda na oszczędność na amunicji.
„- Doceniam sposobności do niegwałtownej pracy.''',
"5283": '''„- Eliminacja celu potwierdzona.
„- Pozytywny znak. Nie tracicie jednak skupienia.''',
"5284": '''„- Ła, rzadki widok~ Nieźle!
„- Warto będzie to potem przeanalizować.
„- Mhm. Zapamiętam.''',
"5285": '''„- Takich ludzi trzeba by zwerbować...
„- Nie stać nas finansowo na więcej osób.''',
"5286": '''„- To było imponujące.
„- Tyle obrażeń od jednej osoby. Coś niezwykłego.''',
"5287": '''„- Nie widzę, co innego mogliby zrobić z tymi wrogami.
„- Ja też nie widzę drogi na zniwelowanie tej różnicy. Wygląda, że mają pecha po uszy.''',
"5288": '''„- Z czystej ciekawości: co zrobisz, jeśli taki atak poszarpa mnie niemal na śmierć?
„- Zostawię cię. Nic nie poradzę.
„- ... No tak, tej odpowiedzi można się było spodziewać. I tak.''',
"5289": "Ludzie Kościoła zaraz was zaleją... Ogarnijcie się i sprawdźcie broń!",
"5290": "Nie ma końca tym osobnikom z trybikami wpasowanymi w głowy... Pilnujcie licznika amunicji, dobrze?",
"5291": "Chyba to ostatni... Ale coś mi mówi, że jest groźny. Walczcie na czujność.",
"5292": '''„- Wycofanie i przegrupowanie może mieć sens.
„- Z tyłu wrogów brak. Jeśli się wycofywać, to teraz.
„- Myślę, że jeszcze im się to uda. Póki mają coś w rękawie...''',
"5293": '''„- Hm... Wyglądają na wyczerpanych.
„- I tak to się kończy.
„- Nie mówiąc o karach umownych za zerwanie zlecenia.''',
"5294": "Dlatego właśnie prosiłam, by przygotowali sprzęt każdego typu obrażeń. Efektywność to używanie właściwego narzędzia do właściwej roboty.",
"5295": "Dobrze, że przywiozłam E.G.O z innych działów. Efektywność to używanie właściwego narzędzia do właściwej roboty.",
"5296": "Taka jest przecież oczywista ocena... Chyba nie oczekujesz komplementu za odrabianie minimum, tak?",
"5297": '''... Hod miała rację — postawa defensywna przynosi zdecydowanie mniejsze straty niż natarcie z otwartą przyłbicą.
Lecz... czy nie jest to zbyt łaskawe wobec tych Anomalii?''',
"5298": "No właśnie! Rzucajcie się, jakby was nie obchodziło, że za trafienie zapłacicie ręką! Skoro rąk zabraknie, kopcie nogami. Płaczliwe użalanie i tak skończy się śmiercią. Wyróbcie sobie kręgosłup... i zabierzcie tego drania ze sobą.",
"5299": '''Widzę, że ten potwór szaleje mocniej niż zwykle. Lecz... dlaczego tak się stało — przyczyna nie jest ważna.
Sytuacja zaistniała, toteż musimy ją rozwiązać.''',
"5300": '''Jeśli nie macie już sił walczyć, nie zawracajcie drogi — odstąpcie.
Jeśli dalej tak postójcie... pocisk egzekucyjny poleci w waszą stronę.''',
"5301": "Kolejny pracownik nie żyje. Nie trzeba jednak płakać ani żałować. Odważnej śmierci nie wymagają łez.",
"5302": "Widać, że szkolenie psychologiczne przynosi efekty... Jak widzicie, nienawiść jest motorem, którym pracownicy zabijają te Anomalie. Podoba mi się ten blask w ich oczach — gotowi je zmielić i wypić ich krew.",
"5303": '''... Dokładnie. Nosicie w sobie gniew, którego nie da się uśpić.
Wygląda, że nie będę dziś musiała męczyć się mową.''',
"5304": "Dać się zwariować. Chyba w moim dziale jeszcze zostali tchórze? Ulegać tym potwornym draniom... to brak siły ducha. Wystarczy krzyk bojowy, by to naprawić.",
"5305": "Wszyscy wasi pracownicy nie żyją. Wypalcie to sobie w pamięci, Kierowniku. Jeśli dostaniecie kolejną szansę... wtedy żadnej litości.",
"5306": '''Jakiekolwiek siłyście włożyli w dźganie i miażdżenie, one prędzej czy później się zregenerują. Tak jak moje komponenty, rozłamane i pofragmentowane w bitwie... by je wkrótce wymienić i naprawić.
... Jakoż to doskonałe piekło, wyłącznie dla mnie.''',
"5307": "Nadeszła pora dla Zespołu Dyscypliny, najlepszej formacji bojowej spośród Sephirot. Tym potworom, które powinniśmy zwyczajnie nazywać „Anomaliami”... pokażmy, jak się to robi.",
"5308": '''Anomalia uciekła. Te potwory nigdy nie umierają, lecz przynajmniej wydają się odczuwać ból.
Lepiej, byście nie byli tchórzami. Nie potrzebujemy pracowników, którzy odmawiają zabijania i umierają w mgnieniu poślizgnięcia.''',
"5309": "Jest dobry powód, dla którego mój dział ma znacznie mniej pracowników niż każdy inny. Cóż. Chcę, byście pamiętali, że to zarazem znak, iż zebrali się tu tylko najlepsi.",
"5310": '''Nie ma już czasu. Niech cię nie powstrzymują ofiary, które widzisz.
... W chwili, gdy te potwory wydostaną się na zewnątrz, kto zginie, a kto nie, przestanie mieć znaczenie. Zróbcie, co trzeba, Kierowniku.''',
"5311": "... Transfer z Zespołu Opieki, czy co? Tylko to tłumaczy tak absurdalną decyzję.",
"5312": "Ostrzegam... Porzućcie jakikolwiek zamiar łaskawości wobec nich.",
"5313": "Hm... Dziwne — po co ci tu jeszcze być? Zespół Dyscypliny nie potrzebuje nikogo, kto nie potrafi rozróżnić, którą broń jest najskuteczniejsza na który cel.",
"5314": '''W Zespole Dyscypliny nie ma miejsca dla słabeuszy ulękających się w takiej sytuacji.
Zatem dawajcie z siebie wszystko, Kierowniku. Moje ciało może się złamać, moi pracownicy mogą zginąć... Ale przynajmniej niech te śmierci coś znaczą.''',
"5315": '''Anomalie można ranić, ale nigdy zniszczyć.
Uczyńmy ich nieśmiertelne życie tak bolesnym, jak się da.''',
"5316": "Część złamana. Wreszcie coś oglądalnego... Nie dajcie jej niczego! Stłumienie, teraz!",
"5317": "Część złamana. Nie śmiecie przerywać zamachu, słyszysz? To dopiero początek.",
"5318": '''Nie wiem, co jeszcze zdołacie w tym stanie, ale... nie śmiecie przestać się miotać.
Dawajcie — dajcie mi powód, by zadać wam więcej bólu.''',
"5319": "Nawet te, które powinny spać, otworzyły oczy.",
"5320": "Te nieumierające rzeczy odważyły się przestraszyć? ... Obrzydlistwo.",
"5321": "Ja jestem stworzona do stłumienia siłą, nie do rozgrzebywania skomplikowanych spraw... To twoja decyzja, Kierowniku.",
"5322": "Stłumienie siłą? To zostaw mnie. Ale takie skomplikowane metody zarządzania... Kierowniku, to ty musisz to pojąć i osądzić.",
"5323": "Przeczuwam... Jeśli możecie, uniknijcie teraz. Ten atak, wprost przyjęty, zabije.",
"5324": "... Dawniej to byłby drobiazg, lecz teraz nie mam siły, by osłonić was przed tym. Unikajcie, jeśli się da. Nieudana reakcja oznacza śmierć.",
"5325": '''Skoro zdołaliście dotrzeć aż tutaj, chyba nie będziecie kompletnym balastem drżącym na widok krwi.
Gebura z Zespołu Dyscypliny. Powinniśmy się dogadać... o ile nie należycie do tych ulęknionych uciążliwości.''',
"5326": "Dobrze! Zgładźcie ich wszystkich. Tylko nie kończcie zbyt prędko. Każcie im cierpieć, aż znów staną się niczym nie więcej niż jajkami.",
"5327": '''Poszło wam odrobinę zbyt miękko... ale stłumienie było sukcesem.
Cóż. To wcale nie było wielkie, co?''',
"5328": "... Czasem wspominam. Ja też byłam... taka. Dobre nachwyt miecza, jedno cięcie — i wszyscy...",
"5329": "... Wiem, co próbujecie powiedzieć, ale bohaterem nie jestem ja... Nigdy nie byłam i nigdy nie będę.",
"5330": "Patrzcie. Do stłumienia Anomalii my sami wystarczą w zupełności.",
"5331": "Chesed powinien to oglądać. Kładziemy Anomalie w klatki i wyciskamy z nich energię — taki poziom wprawy bojowej powinien być standardem. Cóż z tego, że sam Zespół Opieki...?",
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
print(f"parts_54.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
