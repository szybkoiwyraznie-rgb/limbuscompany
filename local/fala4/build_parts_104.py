# -*- coding: utf-8 -*-
# fala4 parts_104: RPGSystem 140 seq (15751-15890) — wyrwanie serca Happy Closet (Dorothea
# EN 1:1), lampy (Blink ×32 = Mrug ×32), buty dla Pwie (Don Quixote), torebki (Le Noir Artisan,
# Le Rouge Malletier, Chevalier EN 1:1), Rocinante EN 1:1, Złote Włókno,Contained Shedding.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_104.json"
LO, HI = 15751, 15890

RAW = {
"15751": "Sądziliśmy, że zrobią wszystko, by zdobyć jeszcze jedną sztukę odzieży, bo wszyscy są tak samolubni.",
"15752": "<Weźmy czerwone serce... i wróćmy do Dorothei.>",
"15753": "Happy Closet pozostawało rozpięte, gdy Meursault wyciął serce z ich piersi.",
"15754": "... Oni...",
"15755": "Czy Happy Closet naprawdę było szczęśliwe?",
"15756": "... Oh witajcie, drodzy klienci...",
"15757": "Nie wyglądacie najlepiej.",
"15758": "Ledwie... uciekłem z życiem.",
"15759": "Ale dzięki temu... wszystko, co mieli... jest teraz moje.",
"15760": "Widzę, że... wzięliście serce, najdroższą część... To wszyscy tylko... udawałaście nieuków, co...?",
"15761": "Mimo wszystko, skoro byliście <i>jakoś</i> mi pomocni... Zrobię wyjątek i.. sprzedam je wam bez marży...",
"15762": "Nie liczcie na żadne zniżki, oczywiście... Jak śmieliście wziąć serce dla siebie...?",
"15763": "Czy mielibyście zamiar kupić mnie? Jestem dostępny za bardzo przystępną cenę.",
"15764": "Będę czekać.",
"15765": "A czemu by nie ruszyć w drogę i nie znaleźć Happy Closet?",
"15766": "Czy Cztery Nogi odrodzą się w formie, którą podziwiał? Czy Cztery Nogi... po odrodzeniu... wciąż będzie czcić Jedną Nogę?",
"15767": "Nieważne, kogobyśmy zapytali, nikt nie odpowie na to pytanie.",
"15768": "Spośród dwóch lamp, ta zapalona szepta coś. Jej abażur cicho kołysze się jak wahadło.",
"15769": "Mrug.",
"15770": "Mruuuuug.",
"15771": "Lampa zdaje się mrugać z wdzięcznością.",
"15772": "MrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrugMrug",
"15773": "... Nie wdzięczna, rozumiem.",
"15774": "To jak patrzeć w górę na zwisające nogi powieszonego skazańca.",
"15775": "Pwie zdaje się te nie lubić.",
"15776": "Pwie oparło rękę na kanapie.",
"15777": "<...! Meursault! Złap Pwie!>",
"15778": "C-co...?",
"15779": "Czy zrobiłem coś... źle?",
"15780": "Nie zrobiłeś. Ale... kładzenie rąk na przypadkowych obiektach tutaj może sprawiać... problemy.",
"15781": "Zaiste! Bo czyniąc to, można rozgniewać jego właściciela!",
"15782": "Ma właściciela...? Nie wiedziałem. Nikt go nie kupił, więc... sądziłem, że go nie ma.",
"15783": "'Tis... prawda. Jednak...",
"15784": "Pwie ostrzelało nas gradem pytań.",
"15785": "Ah, młody Pwie! Czy twe upodobanie ciąży ku butom po tej stronie?",
"15786": "Lubię je bardziej niż te po drugiej stronie.",
"15787": "Ale nie <i>podoba</i> mi się, mi się te...",
"15788": "'Tis sprawiedliwie pielęgnować takie wątpliwości, młody Pwie! Podróż za doskonałą parą butów jest istotnie najtrudniejsza!",
"15789": "Aha! Czy cieszysz się tą parą butów, przypadkiem? Popatrz na ostry kąt podnoska i ciągnącą się tu taśmę, zapobiegającą najbardziej nieszczęśliwym wypadkom, gdy jej sznurówki się rozwiążą!",
"15790": "... Nie wiem.",
"15791": "Bardzo dobrze! Wtedy pozwól, że przedstawię ci te—",
"15792": "Don Quixote kontynuowała prezentowanie rozmaitych butów dla Pwie, lecz żadne z nich zdawało się ich zanadto nie interesować.",
"15793": "Zaledwie sekundy po tym, jak położyłem ręce na czarnej kanapie, wyraźne szuranie Mebli zaczęło skradać się ku nam z cieni.",
"15794": "Meble wszelkiego rodzaju ożywają skrzypiąc zewsząd... i zaczynają skradać się w naszą stronę.",
"15795": "Z sufitu zwisa około tuzina nóg, wszystkie w obuwiu wszelkiego sortu. Chłodne, obce uczucie przeszywa mnie.",
"15796": "Ekspozycja rozmaitych butów.",
"15797": "Ta ekspozycja jest pusta. Labelka pod nią głosi [WYPRZEDANE].",
"15798": "Puste miejsca na ekspozycji zwracają moją uwagę.",
"15799": "Czarne buty ze złotymi akcentami.",
"15800": "Ekspozycja rozmaitych, barwnych butów.",
"15801": "Buty zwisają z sufitu.",
"15802": "To jak patrzeć w sufit z podłogi.",
"15803": "Wyszukane buty.",
"15804": "Jeśli ta para butów zawiera Złotą Skórę, nie jest to oczywiste. Cena jest z niższej półki.",
"15805": "Zdaje się być pochłonięty głęboką myślą. Zawołałem go, lecz nie zdołałem uzyskać odpowiedzi.",
"15806": "[Le Noir Artisan Collection - Hermetyczna kolekcja noir, która nie dopuszcza nawet zapachu, by uciec - Obecnie przyjmowane są rezerwacje]",
"15807": "[Kolekcja Le Rouge Malletier - Kolekcja skórzanych kufrów dla tych przygotowujących się na wybieg. - Brak na stanie / brak planów na uzupełnienie]",
"15808": "Jeden kąt szklanej ekspozycji jest rozbity. Ktoś dosięgnął tą drogą i wygarnął jedną z torebek na ekspozycji.",
"15809": "Czerwonawe bryły ciała i blada, biała warstwa tłuszczu wcielone w popielatoszarą mieszaninę otynkowane w ściany.",
"15810": "Spotkałem wzrok jednego z Noirów, które zostały wcielone w ścianę.",
"15811": "Właśnie gdy miało coś powiedzieć...",
"15812": "... mieszanina skapnęła mu na twarz, zakopując go.",
"15813": "Czerwonawe bryły ciała i blada, biała warstwa tłuszczu wcielone w popielatoszarą mieszaninę otynkowane w ściany.",
"15814": "Zajęty pracą, by warstwy mięsa były możliwie jak najcieńsze.",
"15815": "Jak długo masz zamiar każe mi czekać? Przestań gnuśnić i przynieś je mi, teraz!",
"15816": "Jeszcze nie otwarte. Przestań mnie poganiać i czekaj.",
"15817": "... Don Quixote nie zdoła nosić tych butów, ale byłby z tego fajny prezent dla niej.",
"15818": "Co to jest?",
"15819": "... Trochę gorzkie.",
"15820": "Hm... Wtedy pozwól mi na lechce lekkie muśnięcie językiem...",
"15821": "... Oho! 'Tis całkiem pachnące!",
"15822": "*odechcenie*",
"15823": "... Don Quixote kontynuowała odechcenie i odruchy wymiotne przez jakiś czas.",
"15824": "Ah~ To jest doniczka! Dom dla roślin.",
"15825": "Czy mogę to zjeść?",
"15826": "Jeśli mówisz o doniczce, to... nie, one są generalnie niejadalne.",
"15827": "Jeśli ty mówisz o roślinie, to istotnie! One są generalnie jadalne!",
"15828": "Czy smakują dobrze?",
"15829": "Hmm... To zależałoby od rośliny.",
"15830": "Słysząc to, Pwie oderwało listek od rośliny...",
"15831": "... i połknęło go.",
"15832": "J-jak smakuje, młody Pwie?",
"15833": "Jest coś, co wygrzewa się w słońcu.",
"15834": "Meursault podniósł Świecące Buty.",
"15835": "Jest plama światła słonecznego padająca na ścianę. Pod nią są niektóre przedmioty z inwentarza Happy Closet.",
"15836": "Naprawdę jest ciemno pod świecznikiem, co?",
"15837": "Zabierzmy te ze sobą, Dostojny Kierowniku Esquire?",
"15838": "<Jasne, zróbmy to.>",
"15839": "<i>Tuk tuk tuk. Szur szur szur.</i> Rytmiczne stukanie poprzedzone zamiataciami zamiatającymi podłogę.",
"15840": "Dźwięk ucichł teraz, jakby dobiegał z daleka.",
"15841": "Całkiem zdrowo wyglądająca doniczka z rośliną.",
"15842": "Liście kołyszą się miękko na wiatr. Skąd właściwie wieje ten wiatr?",
"15843": "Czy jest gdzieś na tym piętrze sklep z torebkami?",
"15844": "Ta ławka wygląda tak, że bolałaby w plecy zbyt długiego siedzenia na niej.",
"15845": "Złośliwe skrzypienie ustało.",
"15846": "Skrzypiące skrzypienie ustało.",
"15847": "... Zatopiło się prosto w siebie.",
"15848": "Zwłoki Rouge. Krew zebrała się w bucie, który im spadł.",
"15849": "Zwłoki Rouge. Wszystkie te buty niczym nie pomogły im uciec.",
"15850": "Czy Łukowa Lampa Podłogowa była gotowa na taki koniec?",
"15851": "Nigdy więcej nie oświetli ani nie powiesi niczego.",
"15852": "Czerwona kałuża powoli rozlewa się z jego zakrwawionego, złamanego ciała. Nawet światło słoneczne nie jest jasne dość, by obsuszyć całą tę krew.",
"15853": "Sądzono, że śmierć ich rozdzieli, lecz jedynie splotła ich bliżej.",
"15854": "Wątpię, by ktokolwiek miał teraz kupić ten stos krwawego bałaganu.",
"15855": "Rama jest zupełnie roztrzaskana. Nie stanowi już bardzo dobrego łóżka.",
"15856": "Ciekawe, czy ten jest jak powykręcane Mannequiny na pierwszym piętrze...? Aby pokazać klientom, jak ta torba może być noszona pod każdym kątem...?",
"15857": "Filary tu są nietknięte, w przeciwieństwie do tych po drugiej stronie.",
"15858": "Ten sam wzór co torebka wyekspozycjonowana w korytarzu.",
"15859": "... Rusnęło się.",
"15860": "[Chevalier : A objet zawierający pełną historię Hali Torebek Le Noir, która przewodziła sztuce projektowania torebek od początków Grand Magasin Sisyphe.]",
"15861": "<... Hej, ten wygląda artystycznie.>",
"15862": "Ooooh! Choć blednie przed najdroższym Rocinante, 'tis doskonały rumak istotnie!",
"15863": "<... Chyba koń właśnie na ciebie poskrzydzał?>",
"15864": "P-prithee, przyjmij moje przeprosiny, młody rumaku... drewniany. Wybacz mi mój... komentarz najbardziej głupi.",
"15865": "Nie odpowiada.",
"15866": "Pwie zdaje się być zupełnie nie zainteresowane tymi.",
"15867": "Czysta i porządnie zorganizowana ekspozycja torebek.",
"15868": "Zawiera rozmaite narzędzia do konserwacji torebek. Zdaje się zbytecznym brać te.",
"15869": "Coś spadło za filar.",
"15870": "[... Projektant... nie dołącza... zdaje się.]",
"15871": "[Brak przeszkadzających elementów. Będzie... z... innymi...]",
"15872": "Wytarte w kilku miejscach.",
"15873": "[Zawierane Zrzucanie: Zrzuciwszy, w końcu zawierasz.]",
"15874": "Coś spadło pod ekspozycją. Kilka luźnych nitek leży na podłodze.",
"15875": "Srebrnonite pasma i smołoczarne... a między nimi, pojedyncze Złote Włókno dryfuje w powietrzu.",
"15876": "Jest lekkie przypylenie kurzu na torebce na ekspozycji.",
"15877": "Zwalony filar. Wygląda na to, że tak jest od dłuższego czasu.",
"15878": "Ta ławka wygląda tak, że bolałaby w plecy zbyt długiego leżenia na niej.",
"15879": "Użyliśmy nożyczek, by ściąć Złotą Skórę ze ściany.",
"15880": "Boleśnie płacz można słyszeć sporadycznie.",
"15881": "Ściana wciąż schnie.",
"15882": "W końcu nie ma dzieci, które opłakiwałyby jego zgonoś, ani arcydzieł, którymi świat pamiętałoby go.",
"15883": "Ciasto z... ciała w wiadrze.",
"15884": "To będzie dobrze wyglądać na Pwie.",
"15885": "Malutkie torby. Te nie pomieszczą zanadto.",
"15886": "Zwisające kurtyny ciała najechały na gabloty ekspozycyjne.",
"15887": "W świecie, gdzie tak trudno stać nawet z dwiema nogami, stanąć wyprostowanym na jednej nodze jest trudnym zadaniem, nieważne jak wielka czyja szlachetność.",
"15888": "Ledwie zdołano złapać je, gdy uciekało po wszystkich miejscach, po tym jak gońono je przez chwilę.",
"15889": "Ledwie zdołano złapać tę ślepo szalejącą rzecz.",
"15890": "Ledwie zdołano złapać tę rzecz za wąsy. Zawsze zostawiała długi smugę, gdy biegła...",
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
print(f"parts_104.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
