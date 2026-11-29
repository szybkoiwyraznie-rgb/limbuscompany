# -*- coding: utf-8 -*-
# fala4 parts_105: RPGSystem 134 seq (15891-16030) — kramarka butów o domu (Sisyphe Penalty,
# sędzia), Heartshard Slippers (Ozorki? nie — Kapcie Odłamka Serca), Centrum Zagubionych Dzieci,
# abno-fioletowe płatki; Renée/Néant za tapetą (światło), sklep torebek Rouges, Briand.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_105.json"
LO, HI = 15891, 16030

RAW = {
"15891": "Plama niegdyś soczystych włosów leży rozsypana na ziemi, uschła, bo straciła całą swą żywotność.",
"15892": "Zetrła swe zęby do maleńkich odłamków.",
"15893": "Jego gałka oczna pękła i została wyciśnięta z czaszki.",
"15894": "Otwarte pęknięcia nie zapełnią się znowu.",
"15895": "Nie sprzedają tu worków na ciała.",
"15896": "Pwie schowało się za nami, ewidentnie czując odrobinę niepokoju z powodu przesadnie saccharynowego przyjęcia.",
"15897": "Dom?",
"15898": "Tak, dom. Miejsce, z którego wszyscy przyszliśmy. Każdy z nas miał swój—i jestem pewien, że i ty masz swoje. Miejsce do powrotu, gdzie ludzie czekają, aż wrócisz.",
"15899": "Hm! <i>Bus!</i> jest naszym miejscem do powrotu... Istotnie, <i>bus!</i> tak wspaniały i prędko sunący, młody Mephi... I wewnątrz tego pięknego <i>busa</i>, Pan Czerwone Spojrzenie, Fikser Kolorowy najbardziej znakomity... i młoda Charon czekają na nasz powrót.",
"15900": "... Hoh... Jak osobliwie! 'Tis tak niejasno, jakbym opowiadał o wydarzeniach z tysiąclecia temu...",
"15901": "Oh, to interesujące. Sądziłem, że mieszkańcy Grand Magasin nigdy nie rozmawiają o swych życiach przed przybyciem tu.",
"15902": "To prawda, musimy zapomnieć wiele, wiele rzeczy, by stać się klientami tego domu towarowego. Pamiętam ledwie cokolwiek z życia, które miałem przed przybyciem tu.",
"15903": "Jedyną pamięcią, jaką mi zostało o świecie zewnętrznym... jest twarz kogoś płaczącego. Gdy młotek sędziego uderzył w podest i skazał mnie na Karę Sisyphe, spojrzeliśmy sobie w oczy—i zobaczyłem łzy spływające po ich policzkach.",
"15904": "Ah, zaiste... Ostateczność i ciężar za młotkiem, gdy uderzył w podest... mogły przynieść łzy do oczu. Pamiętam uczucie, jakby mój wzrok został ściemniony od samego szoku.",
"15905": "Dokąd szukasz przebyć podróż?",
"15906": "Próbujemy dostać się na piąte piętro.",
"15907": "Pwie im ich imię, łaskawa kramarko! Fortuny i złe, i dobre przywiodły je obecnie pod naszą opiekę... Skryty młody dzieciak, rzecznym.",
"15908": "Ah, doskonale... Wiem, jak dostać się na piąte piętro. Mogę podzielić się tą tajemnicą z wami... jeśli pomożecie mi znaleźć mój dom.",
"15909": "<...! Ona wie, jak możemy dostać się na piąte piętro?!>",
"15910": "Nie powiedziała nam niczego z wielkiego znaczenia, gdy pomagaliśmy Noirom... Była tylko przedstawicielką handlową w sklepie z butami i tym była dla nas.",
"15911": "Jeśli różne wybory, które dotąd zrobiliśmy, odblokują nam piąte piętro... może zdołamy obalić Jeanne i doprowadzić nas do innego końca.",
"15912": "Ah, tak. Proszę, opiekujcie się nimi dobrze. Oh, i gdybyście chcieli obejrzeć buty w naszym sklepie... lepiej pospieszcie się.",
"15913": "Prawdopodobnie zamkniemy sklep niedługo.",
"15914": "Czemu tak?",
"15915": "Bo Noiry prawdopodobnie nas eksmitują.",
"15916": "Le Rouge jest w upadku... nasz Głos staje się coraz słabszy i rozciągnięty. Wyższe Rouge już to przewidziały dawno temu.",
"15917": "Zgubione... i porzucone... znów.",
"15918": "Lecz nie przeszkadza mi to, bo wiem, jak wrócić do domu.",
"15919": "<Powiedz jej, że pomożemy.>",
"15920": "... Pomóżmy.",
"15921": "Jej... Szczęśliwe, tak szczęśliwe...",
"15922": "Słyszeliście kiedyś opowieść o Kapciach Odłamka Serca? Żywej, pulsującej parze butów wzbogaconej o tęczowo-czerwony odłamek serca.",
"15923": "A ja wam powiem, jak dostać się na piąte piętro.",
"15924": "Mówią, że klaśnięcie jej piętami trzykrotnie poprowadzi was do domu...",
"15925": "Próbowałem taką zrobić i mam wszystkie materiały, ale... Nie zdołałem dostać w swoje ręce odłamka serca.",
"15926": "Skąd możemy wziąć odłamek serca...?",
"15927": "... Nie wiem. Była ta obdana klejnotami osoba, która kiedyś zarządzała tym piętrem, i ona miała piękne serce...",
"15928": "... Ale zniknęła jakiś czas temu i nie była widziana od dłuższego czasu.",
"15929": "Naprawdę była duszą dającą... Pamiętam, jak nigdy nie wahano się dzielić swymi skarbami z wszystkimi.",
"15930": "<Dusza dająca...>",
"15931": "... Znajdziecie je w Hali Mebli.",
"15932": "Oh, naprawdę...? Wtedy proszę, idźcie znaleźć dla mnie odłamek serca.",
"15934": "Whoaaaaa... Wy ludzie...",
"15935": "Macie przy sobie kogoś takiego, takiego... specjalnego.",
"15936": "Jestem tak szczęśliwy i wdzięczny... że mam szansę spotkać kogoś takiego...",
"15937": "Moment... ta lampa—on ma zanadto więcej ozdób niż my!",
"15938": "... Dajcie mi przynajmniej swoje paznokcie stóp. Nie chcę być w tyle.",
"15939": "I oddajcie tamten sznur do pociągania, też.",
"15940": "N-no, trzymajcie swoje konii, wszyscy. Ten sznur do pociągania nie pochodzi z—",
"15941": "Lecz nie zdoła skończyć swego zdania, gdyż Meble zaczynają układać się jeden na drugim.",
"15942": "Rabusz w końcu zamiera i wszelkie ruchy ustają. Pozostaje jedynie stos złamanych Mebli.",
"15943": "... Ooh... Migoczące serce. Ono wciąż bije, i tak.",
"15944": "Z tym... zdołam wykonać kapcie, które zabiorą mnie do domu.",
"15945": "A ty powiedziesz nam też, jak dotrzeć na piąte piętro, prawda?",
"15946": "Mhm... Ja wracam do domu, a wy idziecie na piąte piętro.",
"15947": "Podążajcie za mną.",
"15948": "*stuk* *stuk* *stuk*",
"15949": "Tu, tu.",
"15950": "... Ty też to słyszysz, prawda?",
"15951": "H-słyszę co...?",
"15952": "Szept, który prowadzi nas do domu. Czy nie słyszysz go? Bicie serca z butów—przyspiesza.",
"15953": "Teraz, ten kawałek... to tu, gdzie klaśnę piętami razem. Trzy razy.",
"15954": "Gdy pięty butów uderzyły o siebie...",
"15955": "Otwór pojawił się w ścianie, prowadzący dokąś dalej.",
"15956": "Jesteś pewna... że to istotnie twe domowe drogi?",
"15957": "Mhm. To... jest Centrum Zagubionych Dzieci.",
"15958": "Miejsce spotkania... dla dzieci... zgubionych w drodze do domu...",
"15959": "Będę czekać.",
"15960": "Potrzebuję serca duszy dającej, by wrócić do domu...",
"15961": "Czy możecie daj mi znać, gdy je znajdziecie?",
"15962": "Serce jest prawdopodobnie w Hali Mebli na tym samym piętrze, Kierowniku.",
"15963": "... Pachnie kwiatami...",
"15964": "Gdybyśmy mogli wszyscy zniknąć bez śladu...",
"15965": "Gdybyśmy mogli wszyscy wrócić do ziemi...",
"15966": "Wtedy dostanę znowu zobaczyć ich twarz... Tę, która płakała za mnie.",
"15967": "Fiołkowe płatki zawiozą nas wszystkich do domu...",
"15968": "<Jest tu <i>Osobliwość</i>...?>",
"15969": "Coś przypominającego parę butów zostało starannie położone na szczycie pozostałości Osobliwości.",
"15970": "Proszę bardzo, klucz... na piąte piętro...",
"15971": "... Przyszłaś tu wiedząc, że umrzesz?",
"15972": "Ah... Jaki słodki zapach.",
"15973": "Ja... wrócę do grobu... z zagubionymi... dziećmi...",
"15974": "Ona... nie powiedziała nam jeszcze, jak dotrzeć na piąte piętro, Kierowniku.",
"15975": "... Zabrano ją tamtędy. Głębiej.",
"15976": "Wtedy wystarczy wyruszyć dalej, by jej przyjść z pomocą!",
"15977": "... To może być niebezpieczne także dla ciebie.",
"15978": "Zaiste, mówię, bo żadna przygoda nie jest bez narażenia!",
"15979": "<Droga do schodów ruchowych jest zablokowana.>",
"15980": "Byłoby rozsądnie najpierw zbadać pobliskie sklepy.",
"15982": "Witamy! Wejdźcie śmiało. Wybaczcie bałagan; dopiero co otworzyliśmy—więc przemalowujemy wnętrze.",
"15983": "Jak widzicie, tapeta nie przylega gładko, gdy zanadto wielu Noirów wciąż się porusza pod nią. Wykończenie też jest dalekie od idealnego projektu wnętrz.",
"15984": "Nasza marka jest, cóż, zupełnie nowa. Mimo tego niedawno zakończyliśmy udaną współpracę z Briand, modelką z szóstego piętra.",
"15985": "Jeśli zdołam zapewnić, by ten zakład otworzył się bez problemów, może stać się najlepszą Halą Torebek, jaką Rouge kiedykolwiek wzniosły!",
"15986": "Ahh... Tapetowanie ścian... jaki uroczy trud...",
"15987": "Um... 'twould zdaje się, że droga ku schodom ruchowym została zablokowana...",
"15988": "A czemu by to miało mieć znaczenie? Jedyne, co się liczy, to jak doskonale gładka tapeta będzie wyglądać, gdy zawisnie na ścianach.",
"15989": "Naprawdę jest pochłonięta swoją pracą.",
"15990": "<Spróbujmy porozmawiać ze sprzedawcą obok tej...>",
"15992": "... Ten zdaje się być moim naśladowcą.",
"15993": "A jakże! W momencie, gdy ujrzałem cię, wszystkie naczynia krwionośne w moim ciele zaczęły pulsować dla nikogo innego, tylko dla ciebie. Twoja obecność napełnia mnie rozkoszą...",
"15994": "Każda Rouge, która zowie się wierną, będzie cię czcić, wielbić cię i ofiarowywać wszystko, co ma do dyspozycji, jedynie dla ciebie.",
"15996": "Czcigodni obcy, prosimy o opiekę nad naszym najdroższym z najwyższą pobożnością.",
"15997": "Tego się podejmiemy. Nawet obuliśmy Młode Pwie w parę butów.",
"15998": "... Mam inną prośbę. Renée często mruka do siebie, patrząc w ścianę. Trochę samonakierowanej dyskursu jest bezszkodowe, oczywiście; każdy projektant torebek jest przeznaczony do rozważania wielkiej dylematu projektu w szpiku swych kości.",
"15999": "Lecz Renée, widzicie...",
"16000": "Ona lubi przyciskać swoją twarz do ściany i mrukać bez końca... Po prostu nieustannie. Chciałbym przestać być niechętnym audytorium jej stroszących włosy ekscesów.",
"16001": "Na początku sądziłem, że gryza kilka razy ścianę, niezdolna powstrzymać swego głodu... ale nie. Po prostu trze swoją twarz o ścianę. Nigdy nie ustaje.",
"16002": "Bylibyście tak łaskawi zbadć, co ona widzi w ścianie... i do kogo mówi?",
"16003": "Gdy to zostanie załatwione... sądzę, że zdołam oczyścić drogę prowadzącą do schodów ruchowych.",
"16004": "... Witajcie.",
"16005": "<Jest głos... dobiegający z wnętrza ściany...>",
"16006": "Podążałem za światłem słonecznym wiernie od pierwszej chwili, gdy sięgnęło ono tego miejsca.",
"16007": "Dlatego Rouge i Noiry są oboma głupcami dla obsesji na punkcie Złotej Skóry bez troski o przyszłość. Zawalenie domu towarowego było zapieczętowane... gdy pęknięcia pierwszy raz powstały na ścianach.",
"16008": "Jeśli zamierzacie mnie wykopnąć ze sklepu... przynajmniej pozwólcie mi pogrzebać się w tej zasłonecznionej ścianie. Pozwólcie mi pozostać w świetle na zawsze...",
"16009": "... Co mówicie, obcy? Czy powinnam okażać tej rzeczy miłosierdzie?",
"16010": "Pożyczę moje uszy twemu osądowi.",
"16011": "Pogrzebię cię wewnątrz ściany. Będzie to... twój ostatni kawałek pracy wnętrzarskiej.",
"16012": "Dziękuję. Będę czekać tutaj, wygrzewając się w słońcu, aż wszystko nieuchronnie uschnie...",
"16013": "To „nie”, Renée.",
"16014": "Nie mogę pozwolić, by nikczemny Néant żyło.",
"16015": "... Rób co chcesz. Światło słoneczne... nigdy nie gardzi tymi, którzy go nie naśladują, i tak.",
"16016": "Chce jedynie czekać... i obejmować.",
"16017": "Cicho. Jakby nic się nie stało.",
"16018": "Proszę zawołać mnie, gdybyście potrzebowali pomocy w znalezieniu czegokolwiek. Dopiero co otworzyliśmy, więc nasza kolekcja torebek jest nowa.",
"16019": "Nie wahajcie się ich przymierzać i zobaczyć, jak na was wyglądają.",
"16021": "Oh, cóż. Będziemy musieli zatrudnić nowego urzędnika. Przypuszczam, że nie powinienem przydzielać następnemu tapetowania...",
"16023": "... Już nie długo, moje dzieci.",
"16024": "... Co za męczące małe obrzydzenie.",
"16025": "Cóż, to może okazać się wygodne. Przynieście mi złote materiały od błądzących mannequinów, jeśli chcecie poznać drogę tam.",
"16026": "Zdobądźcie mi dość tego, o co proszę, a mogę wam powiedzieć.",
"16027": "<... Zróbmy, co mówi.>",
"16028": "Wkrótce narodzicie się jako najdroższe i najmocniej ukochane byty w tym domu towarowym...",
"16029": "... Witajcie. Czy przypadkiem nie wiecie, jak dostać się do schodów ruchowych tego piętra?",
"16030": "... Czy wiem, czy nie nie wiem, niewiele by wam to dało. Wstępowanie na schody ruchowe robi jedynie hałas.",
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
print(f"parts_105.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
