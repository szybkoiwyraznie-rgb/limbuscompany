# -*- coding: utf-8 -*-
# fala4 parts_96: RPGSystem 137 seq (14631-14770) — ekspozycje floor-3-b: Origami CollectioN° 92
# (etykiety EN 1:1 z zachowaną spacją „CollectioN °”), Prêt-à-porter, Złota Przędza 0,00015%,
# sztaboret, straitjacket/formalny garnitur, Differential of Falling (Siegel/Stockmann/Cynthia),
# Les Oiseaux, Jeanne o kradzieży, walka z Rouge (szarża, wcięcia w ścianach).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_96.json"
LO, HI = 14631, 14770

RAW = {
"14631": "Hm, fascynujące. Czemu by tego nie zabrać ze sobą, Kierowniku Wykonawczy? To już nie należy do nikogo.",
"14632": "<Jasne.>",
"14633": "[Origami CollectioN° 92, 3 z 5. Czyjś upadek sublimowany w superpozycjonowany czas.]",
"14634": "[Origami CollectioN ° 92, 4 z 5.]",
"14635": "[Origami CollectioN ° 92, 2 z 5.]",
"14636": "<Chyba widzieliśmy „1 of 5” tej serii na pierwszym piętrze.>",
"14637": "Oh, no tak...! Pamiętam, jak uczyłem się o tym, że niektóre odbitki i rzeźby tworzy się z myślą o wielu identycznych kopiach, dając jedynie inny numer każdej „iteracji”, by je rozróżnić.",
"14638": "A choć każdy egzemplarz jest dość nieodróżnialny od innych, ich wartość może się różnić zależnie od nadanego im numeru.",
"14639": "Wtedy... ta na pierwszym piętrze musi być pierwszą kopią.",
"14640": "Większość niepoznaczającej hołoty przeszłaby obok bez drugiej myśli... Jak nienaganny masz percepcję! Mniej też nie oczekiwałem od naszego Kierownika Wykonawczego!",
"14641": "Napis: [Off-Season / Prêt-à-porter].\\nWciąż na wyprzedaży.",
"14642": "Hę, te ubrania są droższe od innych.",
"14643": "To dlatego, że ekspozycja, na którą patrzysz, to artykuły Prêt-à-porter tego sezonu.",
"14644": "Prêt-à-por...ter?",
"14645": "Prêt-à-porter. Oznacza artykuły z produkcji masowej, gotowe do noszenia; zwłaszcza te wyższej jakości i prestiżu.",
"14646": "<Te już nie wyglądają tak drogo...>",
"14647": "Ta kanapa jest niepokojąco błyszcząca. Nie trzeba próbować walić się na nią.",
"14648": "... Nie chce mi się już zanurzać w szczelinach. Postanowiono przejść obok.",
"14649": "<color=#ebcaa2>... Wciąż pszczółka robocza, co?</color>",
"14650": "<color=#ebcaa2>Pff... Naprawdę musisz tak się natrudzić o drobne? Nie jesteś bogaty dość, by zignorować garść gałek ocznych?</color>",
"14651": "<... Mogę zawsze pozwolić sobie na bycie bogatszym, prawda?>",
"14652": "Kierownik odpowiada, że może zawsze pozwolić sobie na bycie bogatszym.",
"14653": "Zabrano kilka gałek ocznych osadzonych głęboko w środku.",
"14654": "Hę, spójrzcie na metki. Te ubrania są tańsze od innych.",
"14655": "Paski tkaniny owinięte wokół figury wydają cichy dźwięk napinania.",
"14656": "... Czy ono właśnie się uśmiechnęło? Pewnie tylko się widzi rzeczy...",
"14657": "Może wyglądać jak kaftan bezpieczeństwa, ale nim nie jest.\\nTo formalny garnitur.",
"14658": "Czy oni w ogóle mogą z tego widzieć?",
"14659": "Zaraz, wyraz twarzy się zmienił... Bezimenny terror czołga się wzdłuż mojego kręgosłupa.",
"14660": "Teraz wygląda po prostu ciasno.",
"14661": "Ten strój zowie się [La Première Superposition].\\nChyba całkiem popularny wśród Noirów.",
"14662": "Coś oddycha zza tkaniny. Nieprzyjemnie.",
"14663": "Noiry przy kasie noszą coś podobnego do tego stroju.",
"14664": "[La Troisieme Superposition. \\nFascynujące zespolenie peleryny, surduta i kurtki w integrację typu all-in-one. Najwyższy prestiż w kolekcji tego Sezonu.\\nProsimy udać się do recepcji po wycenę i rezerwacje.]",
"14665": "Może stać nas teraz na to...?",
"14666": "[Prêt-à-porter. Zawiera 150% Złotej Przędzy w porównaniu do ubiegłego Sezonu!]",
"14667": "Przy bliższym obejrzeniu zauważam, że zawiera jedynie 0,00015% tak zwanej „Złotej Przędzy”. Nie zdaje się bynajmniej na tyle znaczące, by warto było umieszczać to w reklamie.",
"14668": "Czy to nie znaczy, że produkty ubiegłego sezonu miały jedynie 0,0001% Złotej Przędzy...?",
"14669": "... Stawiam, że chipsy z Wieloryba od U Corp. mają w sobie więcej Wieloryba niż to ma Złotej Przędzy.",
"14670": "Ekspozycja pełna okularów. Nie mam jednak pewności, jak miałbym je nosić.",
"14671": "... To <i>są</i> okulary, prawda...? Labelka nad ekspozycją wprost głosi „okulary”...",
"14672": "Na ekspozycji pary okularów i przeciwsłonecznych. Niektóre z tych będą dobrze wyglądać na Gregorze.",
"14673": "Dziwnie normalnie wyglądające pary okularów i przeciwsłonecznych, które wyglądają tu nietutejszo. Zaskakująco przyziemne, niemal.",
"14674": "Połączenie taboretu i szuflady... Sztaboret. Wygląda jednak, że zawodzi jako jedno i drugie.",
"14675": "Połączenie taboretu i szuflady... Sztaboret. Znalazłem garść gałek ocznych w jego szufladzie, którą ktoś zapomniał.",
"14676": "Połączenie taboretu i szuflady... Sztaboret. Znalazłem garść gałek ocznych w jego szufladzie, którą ktoś zapomniał... <i>nie.</i> Choć zegar może mieć nadzieję.",
"14677": "Ekspozycyjna wieszarka [Prêt-à-porter].",
"14678": "Gdy zbyt wiele splata się razem, jedynym wyborem jest je ściąć.",
"14679": "Outis powiedziała mi kiedyś, że to centrala do łączności.",
"14680": "Napis: [Origami CollectioN° 92, 2 z 5. Czyjś upadek sublimowany w superpozycjonowany czas.]",
"14682": "Na co patrzysz! Spierdalaj, ty chuju!",
"14683": "<... Rozumiem. Ta kanapa pochodzi z Hali Mebli.",
"14684": "<Przynajmniej ten pokój jest dobrze oświetlony.>",
"14685": "Już nie migocze ani nie tańczy.",
"14686": "Odpadlina ciała rozpostarta na ziemi. Wygląda jak pęknięty balon.",
"14687": "Jedno stało się dwoma. Ten, który stał się dwoma, nie porusza się już.",
"14688": "Kolejny sklep, kolejna nudna, bezsmakowa suknia zrobiona z ciała.",
"14689": "[Differential of Falling Seria 2: „Siegel”\\nTa instalacja została zainspirowana upadkiem Mannequina przez Grand Magasin. Obrazowanie przywołuje upadającą ciągłość czasu.]",
"14690": "Patrzenie na to raczej nie pogłębi mojego rozumienia tego. ... Nie jakby była jakakolwiek potrzeba.",
"14691": "[Differential of Falling Seria 3: „Stockmann”\\nTa instalacja została zainspirowana upadkiem Mannequina przez Grand Magasin. Obrazowanie przywołuje upadającą ciągłość czasu.\\nWyrzeźbiona w mniejszym rozmiarze w stosunku do instalacji Serii 1.]",
"14692": "Na ekspozycji naszyjnik, który zdaje się być z metalu.",
"14693": "Kasa fiskalna. Nie zdaje się, by cokolwiek zostało w środku.",
"14694": "Nieprzyozdobiony tors mannequina.",
"14695": "T-shirt barwiony w unikatowy wzór. Nie natknąłem się na ani jednego Rouge, który by to nosił.",
"14696": "[Le Président 67' Signature Collection.\\nUcieleśnienie unikatowego wyboru materiału Le Rouge i minionych dziedzictw, to wyjatkowe zespolenie ustaliło sobie unikatową, a jednak pasującą tożsamość w epoce zmian. - Prosimy zasięgnąć przedstawiciela klienta po więcej informacji o jego cenie.]",
"14697": "Z-zaraz, czy to nie jest zwykłe proste złodziejstwo?",
"14698": "Dokładniejsze oznaczenie tej strategii brzmiałoby „taktyka rekwizycji polowej”.",
"14699": "<color=#ebcaa2>Nie wiem, ta strategia chyba wpada pod oznaczenie, które tu zwiemy „kradzieżą”.</color>",
"14700": "... *kaszlnięcie*",
"14701": "<Moment, nie wolno nam brać gałek ocznych z kas fiskalnych? A co z tymi wszystkimi Mannequinami, których zabijamy—znaczy się, „pomagaliśmy im wyjść”?>",
"14702": "<color=#ebcaa2>Fuhu, masz na myśli „zniszczenie mienia”?</color>",
"14703": "<I tak to nie ma znaczenia wewnątrz tego domu towarowego, Sinclair. Weź te gałki oczne, Meursault.>",
"14704": "<color=#ebcaa2>Hah. Zupełnie nie jesteś zabawny.</color>",
"14705": "<color=#ebcaa2>Postanowiłeś po prostu mnie ignorować, bo nie pojmujesz, jak działają żarty, co?</color>",
"14706": "Zabrano gałki oczne.",
"14707": "Nie potrzebujemy ich <i>tak</i> pilnie.",
"14708": "Nie ma już nic.",
"14709": "To kasa fiskalna. Włożenie ręki do szuflady, by zobaczyć, czy coś zostało... daje kilka gałek ocznych, które kołowały w jej kącie.",
"14710": "Niezłe zdobycie, Kierowniku Wykonawczy. Weź—to powinno nam wyjść na dobre znaleźć i trzymać tyle z tych, ile zdołamy.",
"14711": "<Hm... Jasne.>",
"14712": "Podpis pod nią głosi: [Traktowane i powlekane świeżo roztopioną tkanką tłuszczową żywego obiektu. Dotknij i poczuj szkliste, emaliowe wykończenie.]",
"14713": "Otrzymano kilka gałek ocznych, które wpadły w szczeliny kanapy.",
"14714": "Metka cenowa głosi „Sarcopenic Weight”",
"14715": "Labelka zowie to [Odzieżą Sezonową]. Nie jakby „sezony” cokolwiek znaczyły.",
"14716": "Kierownik Piętra nie mówi już więcej.",
"14717": "Niiiiiie smuuuuć...! Siiiiiie...!!!",
"14718": "Noworodny głóóóóóós bęeeeeedzie...",
"14719": "Zwłoki Noira. Nawet tkanina, z której byli tak dumni, nie zdołała ocalić ich od tego losu.",
"14720": "Nadal wygląda jak bryła ciasta.",
"14721": "[Kolekcja Sygnaturowa 68'. Zdecydowane odrzucenie filozofii rewitalistycznej, która legła u kolekcji 67', i zwieńczenie jakości dekonstrukcyjnej, która jest kwintesencją Rouge.]",
"14722": "Już nie wygląda tak pluszowo.",
"14723": "[Differential of Falling Seria 1: „Cynthia”\\nTa instalacja przedstawia upadek Cynthii, pierwszego Mannequina, który upadł w Grand Magasin. Jedyna wielkoskalowa instalacja w serii, wyróżnia się spośród reszty serii tym, że jest jedynym dziełem przedstawiającym dokładny moment, w którym jej upadek się zaczął, w bolesnej pieczołowitości.]",
"14724": "<Hę, teraz gdy na to patrzę... to miejsce ma „instalacje”, które niekoniecznie są produktami.>",
"14725": "<Myślisz, że Ring... ma tu jakąś obecność?>",
"14726": "Nie wszystkie przedsięwzięcia artystyczne związane są z działalnością Ringu.",
"14727": "Mimo to przypominają mi rzeczy, które widzieliśmy kiedyś w galerii Nursefathera Ringu.",
"14729": "<Może jest notatka wyjaśniająca, co to wszystko znaczy. Zakładając, że notatka przetrwała...>",
"14730": "Istotnie zdaje się, że w tej okolicy są inne serie „Differential of Falling”...",
"14731": "<No, natrudzili się, by zwać ją „Seria 1”, więc rozsądnie jest założyć, że istnieje „Seria 2”. Trzymajmy na nią oko, na wypadek gdyby miały coś, co mogłoby się przydać.>",
"14732": "Labelka głosi [Artykuły Poza Sezonem].",
"14733": "Sztuki odzieży przyozdobione tym, co zdaje się być kośćmi.",
"14734": "[„Les Oiseaux” Kolekcja Eksperymentalna.]\\nPodpis pod nią głosi, że zainspirował ją ptak. Pokryta od góry do dołu grubą powłoką piór—skąd w ogóle wzięli pióra?",
"14735": "Ciężka kurtyna spowija te drzwi. Nie zdaje się dać wejść.",
"14736": "Gargantuiczne ramię odseparowane od kogoś. Albo czegoś.",
"14737": "Kapelusz z rondem, który można by odważyć się nazwać „przeciętnym”.",
"14738": "Roznorodność barwnych nitek obija tę ścianę.",
"14739": "Brzeg jest bardzo ostry. Prawie jak brzeg kosy, a nie ostrze nożyczek.",
"14740": "Zardzewiała para nożyczek. Nie były używane od dłuższego czasu.",
"14741": "Druga strona ukryta za grubą warstwą tkaniny. Coś tam migocze.",
"14742": "Druga strona ukryta za grubą warstwą tkaniny. Odkryto tkaninę, lecz tym razem nie ma nic za nią.",
"14743": "Narada wciąż trwa!",
"14744": "Narada musi trwać, powiedzieli!",
"14745": "Ooh... Głosie...! Ratuj mnie... Czy muszę teraz cierpieć śmierć, gdy wreszcie przybyłeś, by obdarzyć mnie łaską?!",
"14746": "Druga strona ukryta za grubą warstwą tkaniny.",
"14748": "Zrobione. Możesz zabrać ze sobą tę Złotą Tkaninę i jej blask.",
"14749": "Z łatwością urwałem kręgosłup Rouge, która przestała się ruszać.",
"14750": "<Cholera, myśleliśmy, że to zmyliśmy.>",
"14751": "Tamten wróg stwarza trudności na wielu frontach... Jego szybkość to jedno, ale ma zaczepną zdolność gwałtownego skrętu w ostatniej chwili, by śledzić próbę uniku Meursaulta.",
"14752": "Zalecam użycie przeszkód otoczenia lub zastosowanie bardziej nieprzewidywalnych manewrów uniku.",
"14753": "<... Oczywiście. Spróbujmy tego jeszcze raz.>",
"14754": "<Nie mogę dobrze pochwycić, kiedy wybuchnie...>",
"14755": "Będziemy musieli odsunąć się zaraz, gdy zacznie drżeć.",
"14756": "Spróbuj być bardziej czujny następnym razem.",
"14758": "Jest całkiem szybki jak na swoje rozmiary.",
"14759": "Jak powinien Meursault uchylić jego szarży...? Może jest sposób na idealnie wycelowany blok, lecz nie sądzę, by to było łatwe.",
"14760": "Choć zdaje się, że nie ma miejsca, by należycie uchylić jego szarży, na obu końcach pokoju były małe wcięcia—może mógłbyś tam się schować?",
"14761": "<Oh, racja. Nie sądzę, by zdołał sięgać aż tam.>",
"14762": "Co do reszty strategii bitwy... Bardziej rozmyślne podejście okaże się skuteczne, Kierowniku Wykonawczy. Bierz swój czas na odpieranie natarcia Mobiles i powoli ścieraj głównego wroga.",
"14763": "... Cś. Wiem, że to twoja „tura”, ale to i tak musi być potwornie wykańczające.",
"14764": "Gdy wrócimy, na pewno przydzielę obowiązki sprzątania tym, wylegującym się w toalecie.",
"14765": "Więc... wytrzymaj jeszcze odrobinę dłużej.",
"14766": "Wytrzymam.",
"14767": "... Tamta rzecz rozedrała go na pół w momencie, gdy zaszły w kontakt.",
"14768": "Może trzeba będzie poczekać, aż ich „narada” zostanie odroczona, Kierowniku Wykonawczy.",
"14769": "Szczerze mówiąc, te punkty obrad nie zdawały się aż tak ważne...",
"14770": "<Tak czy inaczej, trzymajmy się od tego z daleka, aż znajdziemy sposób na obejście.>",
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
print(f"parts_96.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
