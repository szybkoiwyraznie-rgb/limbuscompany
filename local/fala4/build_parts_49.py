# -*- coding: utf-8 -*-
# fala4 parts_49: AbEvents 4756-4776 + Announcer_Aengdu_26 4790-4818 + Announcer_Amiya_37 4819-4851 (razem 96; braki: brak). night-clean-up Blade Lineage noc i Sweepers; tkt T Corp. (Pracownik Poboru/Poborca Czasu, Ahn, dungeon „Czas Zabijania Czasu", koperty+wskazówki); twth Dom Pajęczyn/LCE/Ringu galeria; Aeng-du Salsu; Amiya (Rhodes Island, Doktor, Elite Operators).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_49.txt"
OUT = ROOT / "fala4" / "parts_49.json"

RAW = {
"4756": "Mówimy „Nie, nigdy go nie widzieliśmy”.",
"4757": "Patrzyliśmy na nich pustymi, niewinnymi oczami, aż postanowili wypuścić nas bez kłopotów.",
"4758": '''Zastajemy ciemne wnętrze.

Ludzie w ciemnych ubiorach stoją w grupie. Wszyscy noszą słomkowe kapelusze.

Zdaje się, że ta grupa oczekuje wrogów; zajętym tempem przygotowują coś.

„Przechwyciliśmy wiedzę, że ktoś dzisiejszej nocy pójdzie za naszym panem.”

„Zespół rezerwowy, zostańcie tu i czekajcie na następny rozkaz.”

„Zespół operacyjny, udajcie się do punktów infiltracji wroga i przygotujcie ich przybycie.”

„Wszyscy znacie swoje misje. Trzymajcie się ich.”''',
"4759": "Czekamy na rozkazy.",
"4760": "Podążamy za zespołem operacyjnym.",
"4761": '''To ta godzina nocy, w której niemożliwe staje się zgadnięcie czasu.

Wysiedliśmy z autobusu na rekonesans, gdy czuję nagły, złowieszczy wstrząs.

Odwracam wzrok ku źródłu wstrząsu, tylko by zobaczyć masową falę Sweeperów pędzącą ku nam, migając czerwonymi światłami.

Zmiotą wszystko na czysto, gdzie przejdą.

Im dłużej się wahamy, tym bliżej są.''',
"4762": "Znajdujemy pobliskie schronienie",
"4763": "Biegniemy do autobusu",
"4764": "Szansa 50%, że rozpocznie się Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O bez atrybutu",
"4765": '''Jedynie sprintem z powrotem do Mephistophelesa zdołaliśmy wejść wszyscy do środka.

Nieustępliwa fala Sweeperów mija nas chwilę po zamknięciu za nami drzwi.''',
"4766": '''Sprintem wracamy do Mephistophelesa, lecz zdaje się, że byliśmy sekundę za późno.

Nie mamy nawet czasu się odwrócić, nim plaga nas przytłoczyła.''',
"4767": '''Znajdujemy się na przypadkowej ulicy T Corp. Pracownik Poboru zbiera podatki od obywatela.

„Będziecie płacić w czasie, czy w gotówce?”

„Jak już powiedzieliśmy, nasz Podatek Czasu już w całości zapłacony! Poza tym trzysta milionów Ahn? To absurd...!”

„Zapisy stwierdzają, że nabraliście dodatkowych zobowiązań Podatku Czasu z tytułu podatku od darowizny.”

„Nie wierzę. Czy to przez to, że rozdałem swój czas dzieciom z Zaułków?”

„Podarowałem im tylko trzysta godzin, więc jak to nagle turli się w trzysta milionów Ahn podatku?! To nie ma żadnego sensu!”

„Obliczenia podatkowe T Corp. są zawsze wyjątkowo dokładne.”

Poborca Czasu kroczy ku obywatelowi, by go zneutralizować.''',
"4768": '''Wkraczamy do Dungeonu Głębin. Przypomina ulicę T Corp.

Pośród tłumów zapracowanych przechodniów spostrzegamy świecącą maszynę sprzedającą nieopodal.

Z ulicami całkowicie pozbawionymi barwy...

... świat maszyny zdaje się rezonować o wiele żywiej z naszym sercem.

Rozglądając się, inni przechodnie zdają się niczego niezwykłego nie zauważać.

Na automacie widnieją rzędy przycisków.

Co robimy?''',
"4769": "Punkt Startowy Odnowienia Dungeonu „Czas Zabijania Czasu”",
"4770": "Zdobądź podarunek E.G.O Drgania",
"4771": '''Podnosimy podarunek E.G.O, który z głuchym stuknięciem wypadł z automatu.

Jesteśmy <i>tak</i> blisko odsłonięcia prawdy Czasu Zabijania Czasu.

Dokładnie nie wiemy, jak ta sprawa się zakończy...

... ale postanawiamy ruszać naprzód, mając ten blask za przewodnika.''',
"4772": "Odnowienie Dungeonu „Czas Zabijania Czasu” — Synteza",
"4773": "Spróbujemy włożyć Srebrną Kopertę Zegara i Grawerowane Wskazówki Zegara.",
"4774": "Spróbujemy włożyć Srebrną Kopertę Zegara i Zardzewiałe Wskazówki Zegara.",
"4775": "Spróbujemy włożyć Zblakłą Kopertę Zegara i Grawerowane Wskazówki Zegara.",
"4776": "Spróbujemy włożyć Zblakłą Kopertę Zegara i Zardzewiałe Wskazówki Zegara.",
"4777": '''Badacze LCE busy w ruchu, każdy z rozmaitymi rzeczami odzyskanymi z Domu Pajęczyn w dłoniach.

Rozpoznawszy coś z tej góry, stanęliśmy osłupiali nad przedmiotem—aż w końcu jeden z badaczy postanowił do nas zagadać.

„Oh, to próbki wzięte z Korytarza, który wyglądał jak galeria Ringu. Skończyliśmy z analizą składników, więc śmiało je weźcie, jeżeli potrzebujecie.”

Co robimy?''',
"4778": "LCE Odzyskuje Dzieła Ringu",
"4779": "Bierzemy coś uczynionego z kości i muskulatury.",
"4780": "Bierzemy coś uczynionego z mięsa i skóry zwierzęcej.",
"4781": "Któżby w ogóle pomyślał o braniu tych kup mięsa i futra?",
"4782": '''Łagodna, uspokajająca muzyka grająca z nieznanego źródła łaskocze nasze uszy.

Podążywszy za dźwiękiem, natrafiliśmy na przestrzeń zawierającą wiele dzieł sztuki.

Zaczęliśmy ostrożnie się rozglądać, uświadamiając sobie, że pewnie wkroczyliśmy do jednej z galerii Ringu... i natrafiliśmy na podest dla dzieła—z tym że nie było na nim żadnej sztuki.

Był na tyle mały, by unieść go jedną ręką, więc nie byłoby zbyt wielkiego kłopotu zabrać go ze sobą.

Bierzemy?''',
"4783": "Bierzemy go.",
"4784": "Test z Przewagą Żądzy. Sukces daje podarunek E.G.O Krwawienia.",
"4785": '''Zdaje się, że nie ma dla niego żadnego natychmiastowego użytku. Nie ma potrzeby zwalniać się tym dociskaczem do papieru.

Postanowiliśmy zostawić podest za sobą.''',
"4786": '''Eksplorujemy halę wypełnioną bezkończeniami ciągnącymi się gablotami. Sufit jest tak wysoki, że nie możemy nawet zobaczyć, gdzie się kończy.

Najpierw próbowałem liczyć, ile pudełek z zabawkami minęliśmy, ale rychło zgubiłem rachubę...

„Co to jest?”

... i natrafiliśmy na model stawowej dłoni, stojącej dumnie w samotnej chwale.

Palce są zgięte w pięść, jakby chciały coś uchwycić między nimi—pięściak.

Może zdołamy znaleźć dla tego użytek, jeżeli zdołamy uwolnić go z pięści?''',
"4787": "Test z Przewagą Zazdrości. Sukces daje podarunek E.G.O Obuchowych.",
"4788": "Zostawiamy go.",
"4789": '''Niepewni, do czego moglibyśmy użyć tego, wszakże...

Coś w tym, jak samotnie siedział poza pudełkami z zabawkami, też wydało mi się dość podejrzane. Postanowiliśmy zostawić go tam.''',
"4790": '''„Rzeczywiście... Taka forma ataku była najbardziej odpowiednia wobec tamtego przeciwnika. Dobrze zadane.''',
"4791": '''„Wyborny kąt cięcia.''',
"4792": '''„Ciężar krwi przelanej przez towarzyszy nie może być bagatelizowany. Pozostali Salsu są świadomi tej wagi; toteż i to przeciwnictwo należycie pokonamy.''',
"4793": '''„Jeszcze nie czas na sen, noc bowiem wciąż daleko...''',
"4794": '''„Nie przystoi Salsu tyle rozpaczać nad utratą towarzysza, lecz... w moim wnętrzu wciąż mieszka ludzkie serce. Jest to dość... bolesne.''',
"4795": '''„Widzę, że morale waszych sił kwitnie. Jakby delektowanie się chrupką bryzą pod jasnym księżycem wśród wspólników.''',
"4796": '''„Czy zmęczenie was trapi? Mm... wasze oblicza zdają się dość bladawe.''',
"4797": '''„Życzę pomyślnych nowin waszej walce.''',
"4798": '''„Odwrót to już nie opcja. Jedyna droga naprzód będzie utkana z dobycia waszych mieczy. Niech łotrzykowaci poczują, jak wasza zimna stal rozłupuje ich aż do kości!''',
"4799": '''„Oto nadszedł moment wymogu; jedno starcie może być rozstrzygaczem waszego losu. Bądźcie ostrożni, acz odważni; tak nauczał nas Mentor.''',
"4800": '''„Cóż, niektórzy mówią, że w dyskursie strategii nigdy nie ma jednej odpowiedzi. ... Achm. Jednakże wierzę, że istnieje skala poprawności.''',
"4801": '''„Co— Ty... Musiało wam się tam puść, jak przypuszczam?''',
"4802": '''„Być może należałoby przemyśleć swe położenie i wybrać ochronę samych siebie... albo, być może, uciec z obietnicą powrotu w późniejszym czasie...''',
"4803": '''„Opadające kwiaty rozsypują się w powietrzu. Mówi się, że kwiat jest najpiękniejszy w chwili rozproszonego zniżania.''',
"4804": '''„Czyste cięcie. Z ledwością powiedzieć, że dawniej byli jedną częścią.''',
"4805": '''„Odcięliście kłopotliwą część; stąd walka będzie dość łatwiejsza do prowadzenia.''',
"4806": '''„Łotrzykowacy wyglądają dość wesoło. ... Może podzielili butelkę wina cheongju?''',
"4807": '''„Strach musiał ich chwycić; złamaliście ich wole.''',
"4808": '''„Jaką dziwaczną strategię stosują... Obserwowałem takie ekscentryki wśród Blade Lineage w partiach baduk.''',
"4809": '''„... Przybierają kształt nieuchronnej egzekucji. Przygotujcie stosowną kontrmiarę, albo... haah.''',
"4810": '''„Jaka to... osobliwa misja. Po co nagrywać mój— Mm. Sądzę, że nie przysługuje mi swoboda wyboru, zważywszy na okoliczności.\nMianujcie mnie Aeng-du. Jestem Salsu z Blade Lineage.''',
"4811": '''„Rozbijacie łotrzyków. Przy tym tempie wszyscy zostaną pocięci na kawałki. Piękny popis szermierki.''',
"4812": '''„Chroniono, co należało chronić, zabito, co należało zabić. To uczyniliście. Obawiam się, że ta uwaga może brzmieć dziwnie, lecz... to bardzo brzmiało jak demon klingi.''',
"4813": '''„Cięcie tak celne, że przecięłoby nawet światło księżyca... wybornie. Nauczyłem się dziś od was czegoś.''',
"4814": '''„Wielu Salsu mogłoby zrobić lekcję z tej walki. Dobrze zrobione.''',
"4815": '''„Nieprzewidziana szkoda...! Wycofajcie klingę z pośpiechem!''',
"4816": '''„Normalnie, to właśnie tutaj odwrót może być mądrą opcją, lecz zdaje się, że nie przysługuje wam taki luksus.\nHm... Chrońcie swych towarzyszy i walczcie dalej.''',
"4817": '''„Być może krótki odwrót pomoże. Mentor zawsze poświęcał chwilę, by opatrzyć rany naszych towarzyszy, nim ruszał naprzód.''',
"4818": '''„Znajdować się w gorszej pozycji w walce to po prostu codzienność życia Salsu; toteż ta sytuacja jest daleka od niezniesienia. Uspokójcie serca i czytajcie swych wrogów, a znajdziecie tę walkę daleko za sobą.''',
"4819": '''„To była skuteczna strategia, Dante!''',
"4820": '''„To był skuteczny atak!''',
"4821": '''„Wasze wyborne dowodzenie przypomina mi to Doktora!''',
"4822": '''„Mamy przewagę! Teraz czas ją wykorzystać!''',
"4823": '''„Wykorzystajmy tę sposobność do zwycięstwa, wszyscy.''',
"4824": '''„Weźcie się w garść, wszyscy!''',
"4825": '''„Grzesznik runął... Co robimy?!''',
"4826": '''„Grzesznik nie zdołał się wycofać. Och, no tak! Dante może przywrócić ich do życia, prawda? Uf...''',
"4827": '''„Zdaje się, że coś się zmieniło ze stanem Grzeszników...''',
"4828": '''„Zarządco, proszę sprawdzić statusy Grzeszników!''',
"4829": '''„Wrogowie nadchodzą! Przygotujcie się do walki, wszyscy!''',
"4830": '''„Cieszę się, że mogę być razem z Limbus Company.''',
"4831": '''„Nieważne, jak trudna misja, jestem pewna, że wszyscy dadzącie radę, dopóki Dante jest z wami.''',
"4832": '''„Musi być skuteczniejsze sposoby, by to zrobić...''',
"4833": '''„Choć mogło to nie być najbardziej odpowiedni kąt ataku, jestem pewna, że podjęliście najlepszą możliwą decyzję w tamtej chwili.''',
"4834": '''„Oni mają przewagę! Przypatrzmy się sytuacji raz jeszcze.''',
"4835": '''„Oni pewnie mają swoje powody. Lecz my nie możemy się zatrzymać.''',
"4836": '''„Część złamana! Ruszajmy dalej.''',
"4837": '''„Skupmy się wszyscy na złamanej części.''',
"4838": '''„Dostrzegam zmiany w zachowaniu wroga.''',
"4839": '''„Chyba nie mają najlepiej!''',
"4840": '''„Dante... Czuję, że coś jest zdecydowanie nie tak.''',
"4841": '''„Wrogowie nadchodzą! Wszyscy, gotowość!''',
"4842": '''„Chyba jesteś Zarządcą Dante. To ja, Amiya z Rhodes Island—będę odpowiedzialna za odprawę. Do dzieła.''',
"4843": '''„Jeżeli ta walka jest konieczna...''',
"4844": '''„Wielu wrogów zniszczono.''',
"4845": '''„Więc to unikatowa strategia walki Limbus Company... Właśnie się nauczyłam.''',
"4846": '''„Ciekawe... co zrobiłby Doktor w takiej sytuacji?''',
"4847": '''„Zarządco, dowodzenie...!''',
"4848": '''„To był skuteczny cios we wroga.''',
"4849": '''„To powinno zdołać zniszczyć ich wkrótce!''',
"4850": '''„Wasze zdatności są takie jak Elite Operators!''',
"4851": '''„Wróg został ciężko zrany.''',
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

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
print(f"parts_49.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
