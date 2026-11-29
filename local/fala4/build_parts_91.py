# -*- coding: utf-8 -*-
# fala4 parts_91: RPGSystem 137 seq (13931-14070) — floor-2-b: Heathcliff vs dziecko (efekt),
# notatka Noir + Złota Skóra Dyrektorki, trzecie piętro (spotkanie z dzieckiem), Faust o
# instynkcie, Pwie noworodkiem (14015!), śmierć Dyrektorki, Luxury Hall: Poziomy Prestiżu,
# kupon na włosy, floor-2-c1: gwóźdź/młot (wybór drogi), głos o słońcu.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_91.json"
LO, HI = 13931, 14070

RAW = {
"13931": "Po namowie Heathcliffa pospieszyliśmy z Kołyski również my...",
"13932": "Na zewnątrz podglądaliśmy ukradkiem spod kurtyn, jak dziecko rozgląda się rozpaczliwie wokół.",
"13933": "Widzicie? Tak obsługuje się dzieciaki.",
"13934": "... Nadal istnieje pewien dystans między nami a dzieckiem.",
"13935": "Nie wygląda, by czuło się bezpiecznie, trzymając się z nami...",
"13936": "... choć jest dość jasne, że nie chce zostać same.",
"13937": "<... No to chodzimy tak sobie po prostu, chyba?>",
"13939": "... po czym pospiesznie człapało ku nam, zostawiając Kołyskę za sobą.",
"13940": "Leży martwo nieruchomo, lecz nosi spokojny uśmiech—tego rodzaju uśmiech widziany tylko na twarzach tych, którzy wiedzą, że pomyślnie wypełnili swój obowiązek po sam koniec.",
"13941": "Przy podstawie filaru ukryty jest kawał płótna i notatka Noir.",
"13942": "<Hej, na tym kawałku płótna coś jest zapisane.>",
"13943": "Jest napisane „Zachłanne Rouge w końcu oszalały. Cenne Złote Skóry, które zachowują Grand Magasin—one—”",
"13944": "Kto to pisał, nie zdołał dokończyć. Wygląda na to, że musiał ukryć to w pośpiechu...",
"13945": "Zerkałem szybko na rzeź sprawianą po drugiej stronie ściany, po czym wróciłem wzrokiem do kawałka papieru.",
"13946": "<... Weźmy to ze sobą, na wypadek, gdyby stało się istotne.>",
"13947": "<Nie wiem, co się stanie, gdy tam dotrzemy, ale... Spróbujmy znaleźć drogę na piąte piętro.>",
"13948": "No, dawajcie. ... Ach, tak. Lepiej pouczcie dzieciaka manier, póki możecie, Zegarze! Bo później już takiej szansy nie będzie, co? Zapamiętajcie to!",
"13949": "<O czym ty w ogóle...?>",
"13950": "Udaliśmy się na trzecie piętro, podczas gdy Heathcliff zdał dalej wykładać nam ważność wczesnej edukacji.",
"13951": "<Bez względu na to, czego chcą Rouge, naszym celem jest dostać się na szczytowe piętro tego budynku.>",
"13952": "Innymi słowy, nie dotarliście jeszcze na piąte piętro i wyżej.",
"13953": "<... Nie, nie dotarłem.>",
"13954": "Wtedy wasz kolejny tok działania powinien być taki: odwiedzić czwarte piętro i szukać przejścia od tamtąd, Dante.",
"13955": "<Hm, tak... Ale powinienem jeszcze zahaczyć o trzecie piętro, zanim to zrobimy.>",
"13956": "Trzecie piętro? Czyż tam już nie byliście?",
"13957": "... Tym razem już postanowiliśmy pomóc Rouge. Cóż, skoro tak, warto wejść w to na całego i zyskać ich przychylność.",
"13958": "<Jeden z pracowników na tym piętrze bardzo chciał spotkać to... dziecko. Pomyślałem, że może być miło, by się poznali.>",
"13959": "Udajemy na trzecie piętro.",
"13960": "Hę... To ta wielka laska, co strzegła wejścia.",
"13961": "Zwłoki.",
"13962": "Proszę... Musicie... ta... ukochana osoba...",
"13963": "Eh? Znowu to piętro? Hej, nafrachtowaliście dużo gałek?",
"13964": "Zarobiliśmy dostatecznie.",
"13965": "Ooh... Niezłe zdobycze, CH!",
"13966": "<... Ona całkiem na ciebie przemówiła, co?>",
"13967": "Większość zwłok zdaje się być Noirów, Kierowniku. Bitwa najpewniej przechyla się na korzyść Rouge.",
"13968": "Mm. Strażniczka przy bramie zdaje się odeszła. Najpewniej „remont wnętrz” został ukończony.",
"13969": "<Rzeczy wyglądają trochę inaczej niż ostatnio...>",
"13970": "To was... Ta Śpiąca... poleciła mi przetrwać... do waszego nadejścia...",
"13971": "Ej, ja nie wiem co do tego... Musimy nazbierać więcej gałek, znaleźć drogę na szczyt, trzymać twoją zegarową łepkę całą i wydostać się z tego dołka—nie mamy jak opiekować się dzieckiem, stary.",
"13972": "Czemu postanowiłeś tu przybyć, Dante?",
"13973": "<... By dokonać innego wyboru.>",
"13974": "... Czy istnieje coś, czego nie pojmuje— ... Czy dysponujesz fragmentem wiedzy, do którego nie pozwolono mi dostępu?",
"13975": "<Tak... Prawdopodobnie.>",
"13976": "Czy odpowiedź spoczywa... na terminie drogi, którą ten wybór wybruje?",
"13977": "<Nie... wiem.>",
"13978": "... To jest dość podobne do tego, jak operuje Faust, wasze zachowanie.",
"13979": "Mimo niewiedzy, czy to jest właściwa droga, ty...",
"13980": "Przyjęto. Faust nie ma dalszych pytań.",
"13981": "Jako Dyrektorka Marki... powierzono mi odpowiedzialność... za ochronę szlachetnej Śpiącej. Jako Dyrektorka Marki... trzymałam tę halę...",
"13982": "Potrzebujemy waszej pomocy, obcy.",
"13983": "Wkrótce ich głos będzie rezonował między ścianami Grand Magasin... Zostańcie przy nich... póki nie zdołają pokierować nami wszystkimi, całym swym ciałem, jak mamy pragnąć...",
"13984": "Zaraz, kurde, chwileczkę. Spychasz na nas tego bachora, co? I mamy zagrać piastunkę dla noworodka?",
"13985": "Byt za wami musi być źródłem Głosu.",
"13986": "Tak. To jest Kołyska... ogród naszego nieustannego pielęgnowania. W tym miejscu Śpiąca porusza się ku narodzeniu, by rozkwitać swoje kwiaty w całym Grand Magasin... w zamian za ofiarę, jaką jest wszystko, czym jesteśmy.",
"13987": "Tak... Ta, która będzie pielęgnować Rouge przy braku naszego Głosu.",
"13988": "<Zdá się, że jeszcze nie została przebudzona.>",
"13989": "Nuciłam najcudowniejszą kołysankę całego Grand Magasin. Budując Kołyskę dla szlachetnej—moje magnum opus—tkając ją nitka po nitce, z mojego przekonania jako broni przeciw temu nienasyconemu głodowi...",
"13990": "No to jesteś jakby... Co, piastunką tej rzeczy, podejrzewam. I tak czy siak zaraz się obudzi, co? Po co nas tu wezwała?",
"13991": "Moją rolą było być ciepłym kocykiem dla Śpiącej. Skoro mój obowiązek dobiegł końca... wkrótce spotkam swój koniec.",
"13992": "... Co?",
"13993": "Będą słabe po przebudzeniu. Gdy Śpiąca się przebudzi, najdelikatniejszy wietrzyk Grand Magasin będzie dla ich skóry dotkliwy jak tnące wichry, podczas gdy Noiry, pędzone niewiedzą i strachem, będą dążyć do pogrzebania szlachetnej w pęknięciach.",
"13994": "... Jesteś niezłym bólem w tyłku, odkąd tylko nauczyłeś się mówić...",
"13995": "Niektóre rzeczy po prostu są. Dorosłe sprawy, których dzieciaki nie pojmują.... Tak, dorosłe sprawy.",
"13996": "Wkrótce urosnę.",
"13997": "Może urosnę jeszcze większa.",
"13998": "Więc... chcę wiedzieć więcej, zanim urosnę.",
"13999": "Kiedy uczę się nowych rzeczy... to zimno odchodzi. Mogę całkiem zapomnieć o tym pustym czymś...",
"14000": "Dlatego... chcę wiedzieć. Chcę wiedzieć, czemu ona może się uśmiechać, nawet umierając...",
"14001": "... U korzeni może leżeć instynkt.",
"14002": "Rouge posiadają instynkt, przez który znalezienie nowego głosu i podążanie za nim wypełnia wewnętrzny niedobór.",
"14003": "Co to jest... „instynkt”?",
"14004": "Czy to ona była... ta, co mi śpiewała?",
"14005": "To zdolność bądź zachowanie, które nie wymagają instruktażu.",
"14006": "Skłonność, która kieruje podmiotem własnym impulsem od momentu rozpoczęcia świadomości. W pewnym sensie: czyjaś natura.",
"14007": "To co jest... mój instynkt?",
"14008": "To jest... również dla nas nieznane.",
"14009": "Wielu dochodzi końca życia... nie osiągnąwszy rozstrzygającego pojęcia o własnej istotnej naturze...",
"14010": "No... Tyle nam powiedziała.",
"14011": "Twarz... ona się uśmiecha. Czemu...?",
"14012": "Nie wiem... Może była po prostu w siódmym niebie, nawet z jedną nogą w grobie.",
"14013": "... Ale czemu?",
"14014": "Ona... pragnęła twych narodzin i wyczekiwała ich z wytęsknieniem.",
"14015": "Wobec czego, widok ciebie najpewniej zrodził tamten szczęśliwy uśmiech, Pwie.",
"14016": "Nie rozumiem. Nie znałem jej. Ona też mnie... naprawdę nie znała...",
"14017": "A i tak była szczęśliwa?",
"14018": "Słaby, usatysfakcjonowany uśmieszek wisi z jej warg.",
"14019": "Umrzeć w służbie innych, kogoś innego... Jakie rodzaje emocji, doświadczeń i wspomnień zdołają ukształtować człowieka w kogoś, kto tak chętnie podejmuje taką decyzję?",
"14020": "<Kolejni Noiry nadciągają w tę stronę...>",
"14021": "Musimy przynieść Złotą Skórę Dyrektorki Marki.",
"14022": "<Tak. Wejdźmy do środka.>",
"14023": "To filar, przy którego podstawie ukryto kawał płótna i notatkę Noir.",
"14024": "Zwłoki Rouge. Ostrzowe ramiona zostały wszelkie połamane, pozostawiając ciało rozciągnięte na podłodze.",
"14025": "Zwłoki Rouge. Całe ciało zmiażdżono ciężkim młotem, okaleczone poza rozpoznanie.",
"14026": "... Nie widzę, co tu takiego „luxury”. No, jest trochę błyszcząco, ale to nie jest <i>tam</i> eleganckie.",
"14027": "Rozumiem, rozumiem! Tylko rzuciłam pomysł, nic więcej. Nie trzeba nam kolejnej wpadek jak tamten incydent z kuponem na włosy.",
"14028": "Ale ja właśnie miałam mu powiedzieć, że to naprawdę dobry pomysł...",
"14029": "Cóż, trudno. Witryny zresztą zdają się być zrobione z całkiem wytrzymałego materiału.\nPostanowiliśmy iść dalej.",
"14030": "Te przedmioty zdają się mieć bardziej oczywisty złoty blask niż przedmioty na innych piętrach. Nawet te nieświecące są skrupulatnie zdobione, najwyraźniej wykonane z wielką starannością.",
"14031": "... Przedmioty tutaj zdają się kosztować znacząco więcej gałek ocznych niż te dostępne na innych piętrach.",
"14032": "Nieść dostateczną liczbę gałek ocznych to nie wszystko. Poziom Prestiżu potencjalnego klienta jest również ściśle sprawdzany, nim wolno mu nabyć te przedmioty.",
"14033": "Hej, Zegarze.",
"14035": "... Nie. Ja, hm. Mam złe przeczucie co do tego.",
"14036": "<Co? Złe przeczucie co do czego?>",
"14037": "No... skoro już tu jesteśmy, to myślę—czemu by po prostu nie wziąć tych i nie sprzedać ich na innych piętrach? No przecież nie ma nikogo, kto by patrzył...",
"14039": "Widoczna między warstwami tkaniny Złota Skóra, gęsto przeszyta ściegiem krytym.",
"14040": "Witryna. Przykryta... czymś, co wygląda na kotarę z ciała.",
"14041": "Cienkie promienie złotego światła świecą z pęknięć obsydianowego filaru.",
"14042": "Noiry wepchnęły ubrania Le Rouge w szczeliny, gdzie Rouge wycięły Złote Skóry.",
"14043": "Filar jest całkowicie pochłonięty pod karmazynowym ciałem. Jego pierwotny kształt trudno rozróżnić.",
"14044": "[Sélection du Noir - Atelier du Premier Arbre: Kolekcja sześciu artykułów, nominowanych osobiście ręką Dyrektorki Marki]",
"14045": "Hej, hej... ty... twa głowa wszystko gra?!",
"14046": "Wszystko gra.",
"14047": "<Mamy sporo rzeczy, które mogą się przydać, ale... chyba wciąż za wcześnie, by nawet próbować z nim walczyć.>",
"14048": "... Wyjawiłeś wszystko. Teraz nie ma ucieczki od słońca.",
"14049": "I dlatego... ten los musi zostać cofnięty głębiej w przeszłość... W sposób, który nawet tobie umknie.",
"14050": "Oddam ci to... gdy naprawdę przełamiesz los.",
"14051": "Wybierz, jak będziesz powtarzać swoje doświadczenie... wobec tego kruszejącego gmachu...",
"14052": "Gwóźdź...",
"14053": "By wbić go w pęknięcia... i spiąć kawały razem...",
"14054": "By umocować... te, co się chwieją...",
"14055": "Więc to jest... droga niesienia wsparcia... temu, co upada...",
"14056": "Młot...",
"14057": "By własnymi rękami kruszyć... to, co wiek przywiódł do ruiny...",
"14058": "A na jego miejscu, coś nowego...",
"14059": "Nie opierać się upadkowi... lecz przyśpieszać go...",
"14060": "Nowy głos... na ruinach...",
"14061": "Pozwól... że wyślę cię tam ponownie...",
"14062": "Noiry zostawiły stosy ubrań u podstawy tego filaru.",
"14063": "Choć musiały być niegdyś artykułami luxury, straciły wartość po sezonach zaniedbania.",
"14064": "... Nie wiem, czy jesteś zaciekawiony, czy po prostu chcesz mnie zabić, ale nieważne. Rób, co chcesz.",
"14065": "To „życie” tutaj to tylko bezsensowna symulacja, która i tak opadnie, gdy Grand Magasin się rozsypie.",
"14066": "Obcy tego dokonali. Wszystko jest tak, jak mówiła.",
"14067": "Swoją drogą... Hm, zdaje się, że wasze Poziomy Prestiżu są zbyt niskie, by wpuścić was do Luxury Hall, drodzy klienci. Prosimy zrozumieć: Luxury Hall to najbardziej ekskluzywny lokal na każdym piętrze. Naturalnie, jego klientela musi być rygorystycznie weryfikowana i kuratorowana. To znaczy, nie byle przeciętniak ma prawo wtrącać się na jego teren.",
"14068": "Czort wziął Poziom Prestiżu? To nie wpuścicie nas do środka?",
"14069": "Nie. Obawiam się, że Luxury Hall... to nie ten rodzaj lokalu, który musiałby nachalnie wciskać swój towar klienteli.",
"14070": "Niedługo remonty zostaną ukończone, wynosząc Luxury Hall ponad nawet jego złote dni od wielkiego otwarcia. Prosimy wrócić po podniesieniu poziomów, jeśli chcielibyście być świadkami wspaniałego widowiska, które nadejdzie.",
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
print(f"parts_91.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
