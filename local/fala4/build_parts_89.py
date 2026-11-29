# -*- coding: utf-8 -*-
# fala4 parts_89: RPGSystem 137 seq (13651-13790) — floor-1 dalszy ciągu: Le Noir kramy,
# frakcje (Noir/Rouge/Kaki), materiał=klienci, łaty Złotej Żywicy, epoka Ruiny (reuse),
# Wypaczenia, eskalator, plan/300 mln, Mannequiny odwrócone, gustave'owski epilog +
# start floor-2-b (pętla, głos #515aee). 33 seqy = identyczne EN z floor-1-b → reuse en2pl.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_89.json"
LO, HI = 13651, 13790

RAW = {
"13651": "A wy...? Coście zrobili, by dostać Karę?",
"13652": "Jest taki produkt, który ugotowaliśmy razem z przyjaciółmi.",
"13653": "... Przypuszczam, że ten „produkt” był nielegalny do produkcji w N Corp.",
"13654": "Będę wypatrywać schodów albo wind prowadzących na górę!",
"13655": "<... Dość gorączkowo tu, co...>",
"13656": "<color=#515aee>Pozwól... że chwilę położę na tobie dłonie.</color>",
"13657": "<color=#515aee>Każda podróż... wymaga dotyku... zanim się zacznie.</color>",
"13658": "<Czy to... normalne?>",
"13659": "Kramy Le Noir nie nakłaniają się do inicjowania relacji dostawca-klient.",
"13661": "<Okej... A co to ma wspólnego z nami?>",
"13662": "Najpewniej wynika to z wytycznych przewodnich frakcji Le Noir.",
"13663": "Poinformowano mnie, że uważają wieczne zachowanie tego domu towarowego za swoją wyznaczoną misję.",
"13666": "<Ja? Co? Czemu?!>",
"13667": "<Zresztą, prawie wszystko na ekspozycji w tym domu towarowym to ubrania. Ciekawe, jak wygląda ich linia produkcyjna.>",
"13669": "Grand Magasin Sisyphe oferuje rozmaite sposobności do zaopatrzenia się w rozmaitość materiałów i dodatków, Kierowniku.",
"13670": "No... Na zewnątrz, chyba biorą te materiały od zwierząt hodowlanych albo roślin...",
"13671": "Albo tkają z włókna syntetycznego.",
"13672": "Choć etykieta każdego materiału różni się od tych na zewnątrz,",
"13673": "podstawowe zasady produkcji pozostają te same: zarzyna się źródło i używa surowca do produkcji.",
"13674": "Ten „surowiec” to...?",
"13675": "To klienci. To znaczy, że kupują i noszą ubrania, ale mogą też sami stać się ubraniem.",
"13677": "<Czy to ma cokolwiek wspólnego ze Złotymi Gałęziami?>",
"13678": "... Myślę, że mówi o tych... łatach.",
"13679": "Rodya wskazała na jedną ze ścian rzadko pokrytych łatami wyblakłej żywicy.",
"13684": "<Toż to dość osobliwe rzeczy sprzedają tutaj... Czy wszystkie sklepy mają tak dziwny asortyment?>",
"13686": "<Nie martw się, Ishmael. I tak nie stać nas na nic.>",
"13687": "Nie stać?",
"13688": "<W odróżnieniu od Hali Odzieży Codziennej, wszystko tu ma ten sam rodzaj wyglądu.>",
"13689": "Te kreacje nie poddają się mijającym trendom.",
"13690": "Kolekcje sprzedawane przez Contemporary labelki Le Noir i Le Rouge zachowują każdą zamierzoną spójność wizualną, zgodnie z doktryną estetyczną właściwej frakcji.",
"13691": "<Ale jeśli będą ciągle robić te same ubrania... moda ich nie opuści? Trendy zmieniają się tu co 5 minut.>",
"13692": "To—",
"13700": "Nie mogłem nie zauważyć, że przez całą tyradę głodnie lizała usta.",
"13702": "<Czyli nie będzie niczego gratis, co.>",
"13704": "Zabrała od nas potężną igłę, podniosła do wysokości oka... i zaczęła gwałtownie nakłuwać własną skórę.",
"13705": "Coś mnie nagle natknęło. Czy mojej marce silne dziedzictwo jest potrzebne, by wejść do świata haute couture? Nie. Techniczna perfekcja? Wyraźnie nie. Rzadkie, najwyższej klasy materiały? Skądże...",
"13706": "Ale tak obsesyjnie dążyłam do spełnienia tych arbitralnych warunków, że uwięziłam się w tej nobliwej szklanej banii lobby.",
"13708": "Na razie droga naprzód jest zablokowana.",
"13709": "Co za... osobliwy zestaw produktów.",
"13712": "<To miejsce... wygląda na jakiś sklep...>",
"13717": "<No, przynajmniej wróciliśmy...>",
"13718": "<Nie wygląda na rannego ani w bezpośrednim niebezpieczeństwie... Zacznijmy od znalezienia pokoju wykładanego dywanem z ubraniami na ekspozycji.>",
"13719": "Jeśli cokolwiek jest widoczne, proponuję użycie tych szczegółów do zlokalizowania miejsca, gdzie jest przetrzymywany.",
"13720": "Oh, no tak. Przecież możesz tak robić, co nie, Kierowniku Pąku? Jeśli dostrzeżesz coś od jego strony, to zawęzi nam poszukiwania i ułatwi sprawę.",
"13721": "<Hmm... nie wiem, czy zadziała stąd, ale spróbuję.>",
"13722": "<Chyba widzę... uh, podłogę z dywanem? Tak, to dywan... a dalej z przodu są pasma tkaniny... Ubrania, chyba. Wygląda na to, że mają je na ekspozycji. Meursault stoi absolutnie nieruchomo.>",
"13723": "<Nie wygląda, jakby był przywiązany... Hę? Obok stoi ktoś...>",
"13726": "<Wygląda jak zwykła barierka z taśmą. Powinienem móc po prostu przez nią przejść... Ale gdy tylko próbuję, czuję, że to niemożliwe.>",
"13727": "To dlatego, że znajdujemy się obecnie w Symbolicznym.",
"13728": "Fizycznie przedmiot składa się zaledwie z dwóch metalowych słupków połączonych chowaną taśmą. Jednak nadano mu symboliczną funkcję zabraniania przejścia.",
"13729": "Ta funkcja jest absolutna, o ile chodzi o jej znaczenie symboliczne. W tym królestwie nie da się jej przekroczyć, Kierowniku.",
"13730": "<A to co?>",
"13731": "Wygląda jak lampa salonowa. Widziałam kilka.",
"13732": "Pamiętam, jak siedziałam godzinami pod taką, próbując wyprostować włosy. To... nie działało, oczywiście.",
"13733": "Strasznie kusi, by usiąść i odprężyć nogi. Ale... priorytetem jest ratunek Meursaulta. Każda chwila się liczy.",
"13734": "Wśród zwykłych ubrań wiszą groteskowe kreacje, niepodobne do niczego ze świata zewnętrznego.",
"13735": "I to coś, i to, co widzieliśmy wcześniej... przypomina to, co nazywamy Wypaczeniami. Co myślisz, Dante?",
"13736": "<Rzeczywiście... myślę, że to naprawdę Wypaczenia.>",
"13739": "Zwłoki Rouge. Krew leje się z otworów na twarzy, gdy głowa wisi bezwładnie ku przodowi.",
"13740": "Metka głosi: „Krycie, które nigdy nie blaknie! Poczuj orzeźwiającą chłonkę świeżo ściągniętej skóry! Natychmiast wyprzedane!”",
"13741": "... Zdaje się, że oglądanie samego produktu jest zbyteczne.",
"13742": "<... Co to w ogóle jest?>",
"13743": "Myślę, że... się rusza. Jakby drgało... I są na nim te przeraźliwe supełki poplątane wszędzie...",
"13744": "Nie przyglądajmy się zbyt uważnie.",
"13745": "Nieidentyfikowalny eksponat. ... Nie przyglądajmy się zbyt uważnie.",
"13746": "Ugh... jego oczy śledzą nas przy każdym ruchu.",
"13747": "Tamte obejrzały nas od stóp do głów, po czym odwróciły głowy.",
"13748": "Ich wyrazy twarzy sugerowały, że widok nas przerosł ich próg tego, co wzrokowo znośne.",
"13749": "<Wow. To trochę boli...>",
"13751": "Kreacja uformowana w kształt ptaka. Jak ktokolwiek ma to w ogóle założyć?",
"13752": "Kapelusz na ekspozycji pod tabliczką głoszącą „TERAZ W MODZIE”.",
"13753": "Przestań się wpatrywać, mówię!",
"13754": "Mannequiny stoją na ekspozycji. Te nie mają najbardziej zachęcających spojrzeń do zawodów w patrzeniu.",
"13755": "Coś jak plan domu towarowego jest przyklejony na automacie z napojami. Zniszczenia zatarły większość napisów.",
"13757": "Masz rację... Według schematu dom towarowy powinien być o wiele większy i bardziej skomplikowany, niż to, co widzieliśmy.",
"13758": "Mapa jest najpewniej bezbłędna. Ten dom towarowy zajmuje rozległą domenę przestrzenną; lokalizacje dostępne naszym postrzeganiu stanowią najpewniej tylko ułamek całości.",
"13759": "I to miejsce ma pomieścić... 300 milionów ludzi, co?",
"13760": "Kto w ogóle umieszcza takie rzeczy w planie domu?",
"13761": "Hej, nigdy nie wiadomo...",
"13762": "Odwrócony Mannequin wystaje z podłogi. Czy ma modelować spodnie? Skarpetki?",
"13763": "<Czemu wystawiają go w takiej... skręconej pozie?>",
"13764": "By pokazać górną i dolną część ciała, włącznie z głową i stopami, jednocześnie w polu widzenia klienta.",
"13765": "... Ale czemu? Niech stoi prosto, ludzie i tak spojrzą w górę i w dół, by go obejrzeć.",
"13767": "Po co się wysilać, Ishy? Tak cała kreacja mieści się zgrabnie w polu widzenia~",
"13768": "... To miałeś właśnie powiedzieć, co, Meur?",
"13770": "Ishmael powoli przytakiwała, jakby w końcu przyjęła, że to miejsce operuje własnym, specyficznym zmysłem wspólnym.",
"13771": "Ooh, jeszcze jedna gałka!",
"13772": "Whoa, byłeś jednym rozmazaniem. Masz żwawe ręce, co.",
"13773": "<Jest szybkie, ale chyba nie potrafi zmienić kierunku w pół drogi.>",
"13774": "<Można wykorzystać tę własność, by uniknąć zderzenia.>",
"13777": "Widzę tam coś migoczącego, ale to chyba nie jest właściwy czas, by się tym zajmować.",
"13778": "Hm? Jak to, tak prędko z powrotem?",
"13779": "Nie, chyba coś tu poszło nie tak~ Co, Meur?",
"13780": "<... „Wzgórze” to był chyba zły wybór. Wracamy na B1 i spróbujemy eskalator jeszcze raz.>",
"13781": "<Diabli... Jedna igła robi aż taką różnicę?!>",
"13782": "Igła wbita w niego emanowała słabym złotym blaskiem. Najpewniej to właśnie ten element go wzmacnia.",
"13783": "Hmm... Wtedy naszym jedynym wyborem jest kupno ubrań, które mogą pomóc... albo więcej ostrożności w walce z nim.",
"13784": "Zgoda.",
"13785": "Dasz radę, Meur~",
"13786": "<... Nie spodziewałem się, że skoczy aż do głowy.>",
"13787": "Trzymałem szczegóły pętli przy sobie, nie dzieląc nimi z Grzesznikami, bo robienie tego, nim sam zrozumiałem, jak działa, mogłoby ich tylko pogrążyć w dalszej niepewności.",
"13788": "Ale skoro zaszedłem tak daleko, może, gdybym dał im znać o... samej pętli, zdołaliby wnieść dalszy wgląd.",
"13789": "Ledwo pomyślałem o tym, kiedy odległy głos, przebijający się przez niezgłębione rozstępy, wdarł mi do głowy.",
"13790": "<color=#515aee>Nie wolno ci...</color>",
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
print(f"parts_89.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
