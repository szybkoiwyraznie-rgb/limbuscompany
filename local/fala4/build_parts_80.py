# -*- coding: utf-8 -*-
# fala4 parts_80: StoryTheater-lore 11 seq (12392 a1c8p3 + DanteNoteDetail_10
# 12394-12403). Notesznik Dantego — proza, bullety „- ” per EN, Dante niepłciowy
# (unikać rodzajowych 1 os.). Kanon: Fingers EN 1:1, Kciuk, Środek, Ring EN 1:1,
# Index EN 1:1, Stowarzyszenia, Skrzydła (Wing), Nest EN 1:1, Singularity EN 1:1,
# Peccatulum Invidiae EN 1:1, Virescent Pyrojade EN 1:1, Sweeperzy, Noc w Zaułkach,
# The Head EN 1:1, Tabu, Watahi Heishou, Dwanaście Ziemskich Gałęzi, R Corp.,
# Księga Zemsty, Mephistopheles, Wielkie Jezioro, J Corp., Dystrykt 8, Hongyuan.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_80.json"
LO, HI = 12392, 12403

RAW = {
"12392": "<color=#3256a1><i>Pod miłosierdziem wszyscy staną się równi</i></color>",
"12393": "- Zgodnie z tym, co powiedział Samjo, pracownik, którego poznaliśmy w Eunbong's, Skrzydło może też rozwijać technologie spożywcze z użyciem Singularity.",
"12394": '''- Kolej z fioletowego światła. Oznaczona była jako „Linia 5”.
- Podobnie jak w naszej ostatniej kolei, łańcuchy bitew ciągnęły się przez kolejne stacje, a zmierzyliśmy się nawet z kolejnymi Peccatulum Invidiae. Niektóre zdawały się odzwierciedlać także relatywnie nowe możliwości... Zastanawiam się, jak one działają?
- Ta kolej zaczynała się od dwóch odcinków, spotykała się w połowie i zlewała w jeden. Dość irytujące: karty Tożsamości, których już wcześniej użyto w drugim odcinku, zostały zablokowane.
- Między odcinkami czekało to osobliwe... coś, co umacniało Grzeszników. Trzeba było starannie wybierać, który z nich wybrać, bo zdawało się, że wpływa nie tylko na Grzeszników, ale i na naszych wrogów.''',
"12395": '''- Podobno Stowarzyszenia w różnych stronach świata—Zachodzie, Wschodzie, Południu i Północy—mają każde inne mundury. Zdawało się też, że Fixerzy Stowarzyszeń pracujący w tym samym regionie, co ich główna siedziba, uchodzą za silniejszych lub wyżej postawionych niż Fixerzy Stowarzyszeń z innych regionów. A czasami transfery między regionami stanowiły także formę awansu.
- Na drugim końcu spektrum leżą największe Syndykaty, czyli Fingers. W przeciwieństwie do Stowarzyszeń ich ubiory nie różniły się jednak zbytnio w zależności od regionu. Czasem zakładają inne stroje, ale bardziej wynika to z tego, że nie mają ścisłego kodu mundurowego.''',
"12396": '''- Gdy ogłaszają pojedynki, wschodni Oddział Stowarzyszenia Cinq robi to nie przez rzucenie rękawicy, lecz przez ogłoszenie swej przynależności i imienia.
- Największą różnicą muszą być kodeks ubioru i uzbrojenie. W przeciwieństwie do dość ikonicznych peleryn i dużych kapeluszy noszonych przez zachodnich Fixerów, wschodni oddział Stowarzyszenia Cinq nosi zgrabny strój, który lepiej zlewa się z ogólnymi ubiorami regionu wschodniego. Także... w przeciwieństwie do pozostałych poznanych Fixerów Cinq czy Tożsamości, Grzesznik z Tożsamością wschodniego Stowarzyszenia Cinq używał głównie walki wręcz jako podstawowego środka walki.
- Noszą na nadgarstku tę bransoletkę... czy raczej sztywną opaskę zwaną „Virescent Pyrojade”. Zdaje się, że można jej topić wszystko, czego dotknie użytkownik, przykładając wysokie ciepło.
- Podobno zielony płomień Virescent Pyrojade ma moc palenia <i>tylko</i> tego obiektu, który użytkownik sobie zażyczy. ... Szczerze? To brzmi jak technologia klasy Singularity.''',
"12397": '''- To muszą być te pięć szczególnie znaczących Syndykatów Zaułków.
- Podobno są tak potężne i wpływowe, że nawet Skrzydła czy Stowarzyszenia niełatwo mogą z nimi podjąć bójkę. Rodya i Heathcliff powiedzieli mi, że ludzie w Zaułkach muszą nauczyć się ich zasad i ich przestrzegać, jeśli chcą przetrwać.
- Dziwnym trafem Ryōshū zdaje się dużo o nich wiedzieć. Przy pierwszym wejściu do autobusu uprzedzono mnie o „tłach” Ryōshū... może to się z tym wiąże.''',
"12398": '''- The Ring, jeden z pięciu Fingers, ceni sztukę i wiedzę.
- Pojawiają się wciąż w rozmowach o Korytarzu.
- Do tej pory nie dane mi było poznać nikogo z Ring, ale napotkaliśmy ludzi, którzy kiedyś do niego należeli. Naprawdę zdawali się lubić sztukę.
- A gdy mówię „sztuka”, mam na myśli tę skrajnie makabryczną odmianę. Sądząc po Tożsamościach i tym, co opowiedziała Ryōshū, ich sztuka często składa się z rzeźb zszytych z odciętych części ciał... obrazów malowanych krwią... rzeczy w tym stylu.
- Wydaje się, że wewnętrznie dzielą się na różne „szkoły”. Wyłapałem wśród nich nazwy takie jak „pointilliści” czy „fauwiści”—może dzielą się według linii filozofii artystycznej.''',
"12399": '''- Hongyuan Bioengineering Group. Ich Nest położony jest w Dystrykcie 8.
- Wszystko jest upchane w jednej wielkiej... Właściwie słowo „wielki” nie oddaje usługi ogromowi megastruktury, która stanowi całość Dystryktu H Corp. Dystrykt 8 jako całość zwany jest „Hongyuan”.
- Ich Singularity to wytwarzanie „Bolusa”, rodzaju lekarstwa. Powiedziano mi, że te rzeczy można używać nie tylko do leczenia ran, ale i do procedur modyfikacji ciała. Ale coś w sposobie, w jaki te leki zmieniają twoje ciało, budzi we mnie dreszcz.
- Ci, którzy przyjęli te Bolusy lub użyli ich w procedurach, zyskiwali części ciała konkretnych stworzeń—albo mieli własne części ciała wymieniane na nie.
- W Dystrykcie 8, zależnie od wartości twojego majątku netto, wielkość przydzielonej ci izby może rosnąć albo maleć, a same budynki przestawiają się, by to odzwierciedlić. Czyli tu miarą jest „przestrzeń”, co? Mierzenie majątku czasem w T Corp. było i tak dziwne samo w sobie.''',
"12400": '''- To coś na kształt prywatnych armii różnych sił Hongyuan.
- Jedyne watahę, jaką do tej pory poznaliśmy, stanowiła wataha Mao, lecz istnieją inne Watahi Heishou o cechach różnych zwierząt.
- Jia Xichun powiedziała mi, że władają mocami dwunastu zwierząt z listy zwanej „Dwunastoma Ziemskimi Gałęziami”, co najpewniej niesie jakiś rytualny sens.
- Zastanawiam się, czy ich przywiązanie da się handlować? Rozmowy z Tożsamościami zdradziły, że często zmieniają panów—lub, jak mówią Heishou, swoich „władców”.
- Skoro R Corp. też ma „Watahi” o motywach zwierzęcych, mogę dostrzec między nimi a Heishou podobieństwa.''',
"12401": '''- Jako jeden z pięciu Fingers stawiają lojalność na pierwszym miejscu.
- Pierwszy raz zetknęliśmy się z nimi podczas podróży po Wielkim Jeziorze U Corp. Zwracają do siebie per „Starszy Brat”, „Starsza Siostra”, „Młodszy Brat” i tak dalej, i tak dalej, i naprawdę czuć było tę rodzinną więź.
- Noszą przy sobie te księgi zwane „Księgą Zemsty”, w których zapisują swoje urazy i gonią każdego, kto miał pecha trafić do zapisków... A tak przy okazji—jak długo jeszcze ten facet będzie nas gonił? Zaczynam się obawiać, że pewnego dnia wpadnie prosto do Mephistophelesa.
- Wspominając wydarzenia w J Corp., myślę, że Rodya też ucierpiała przy spotkaniu ze Środkiem. Czy ich „uraza” względem Rodyi została rozwiązana? To wciąż dość drażliwy temat, więc na razie nie umiem tego przed nią wyciągnąć. Z każdym dniem zbiera mi się coraz więcej pytań do Rodyi.''',
"12402": '''- To... ludzie, chyba? W każdym razie pojawiają się podczas Nocy w Zaułkach.
- W autobusie widziałem ich tylko jako niewyraźny tłum przemykający obok, ale... gdy stanęliśmy z nimi twarzą w twarz poza autobusem, okazali się prawdziwie nieubłagani i liczni.
- Wymiatając ulice, roztapiają wszystko, co wymaga oczyszczenia—zwłoki w Zaułkach, nieuprawnione konstrukcje, rzeczy w tym stylu. Uważam to za trochę konieczne, ale... odkrycie, że roztapiają też zwykłych, pechowych ludzi, którzy wpadli im w łapy podczas Nocy w Zaułkach, pozbawiło mnie słów.
- Potrafią nawet roztapiać i zjadać własnych, i leczyć się z tego, co niosło nam niemało kłopotów. Naprawdę, naprawdę mam nadzieję, że nie będziemy musieli z nimi ponownie walczyć.''',
"12403": '''- O każdej 3:13 nad ranem Sweeperzy wychodzą na osiemdziesiąt minut, by wymatać Zaułki Miasta.
- Startując od granic każdego Nestu, wychodzą jednocześnie z ziemi, maszerują przez Zaułki i wymatają wszystko po drodze. Ich marsz składa się z trzech fal, między którymi jest około dziesięć minut oddechu. Nie chcę sobie wyobrażać, co by było, gdybyśmy i tego nie mieli.
- Z początkiem Nocy w Zaułkach zakazanych jest wiele rzeczy. Nie wolno nagrywać wideo ani audio, ani włamywać się czy niszczyć cudzego mieszkania...
- To mi przypomina—Faust powiedziała, że The Head włada Sweeperami. Nie mogę nawet zacząć wyobrażać sobie, jak oni w ogóle ze sobą współpracują. Może to ma coś wspólnego z Tabu? Kto wie. Ja na pewno nie.''',
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
st = [r for r in entries if r["fam"] == "StoryTheater-lore"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in st:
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
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|\{\w+\}|\[\d+\]|%|「|」', s))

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
print(f"parts_80.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
