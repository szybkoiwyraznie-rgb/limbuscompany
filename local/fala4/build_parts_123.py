# -*- coding: utf-8 -*-
# fala4 parts_123: RPGSystem 136 seq (18411–18550) — powrót na B2 (floor-b2.json):
# Kromer przenika przez ścianę, „węszenie”, Arayashiki drga (nowy kolor #515aee „jak
# zawsze…”), skróty Ryōshū EN 1:1 (I.O.T., D.D., D.E., N.O.W., C.H., S.H.N.C., S.N.,
# M.B., W.W.A., A.B., S.L.O.P.), „Zegarze” (Clock), Kapelan, godzina wyrzutu,
# Jeanne #ebcaa2 (głośnik się psuje, „Jak zawsze dżentelmen”), Meursault↔Jeanne
# batalia o „granie boga”, Gniazdo Motki, Złota Motka, Prestiżowy Tier, farwa
# głębinowa = L'Incolore (kolejka nieobowiązuje), kolory malowane by być widzianymi,
# „bulgot-bąble” w łzy, S.L.O.P. = „Seems Like Oil Pigment” (gloss EN 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_123.json"
LO, HI = 18411, 18550

RAW = {
"18411": "<Nie sądzę, by doszła nawet do części „z drogi” jeszcze... ale dzięki.>",
"18412": "Jeśli to rzeczywiście możliwe... może służyć jako jedna żywotna metoda.",
"18413": "Będę to miał na uwadze.",
"18414": "Znalazłem się rozważając to samo pytanie na trzecim piętrze, Executive Manager...",
"18415": "Jakkolwiek nie zdołam powstrzymać dziwowania się, jakie kryteria tego miejsca do wyboru tych dwuosobowych oddziałów mogą być.",
"18416": "I ze wszystkich osób, zostałem sparowany z tamtą kobietą...",
"18417": "*puff* I.O.T.",
"18418": "<Hm... Może po prostu wybiera losowo.>",
"18419": "Mimo jej braków komunikacyjnych, jej zdolności bojowe są ponad zarzut. Będę ją tolerował, Executive Manager.",
"18420": "<No więc... jakie zgadywania, co znaczy I.O.T.?>",
"18421": "... Rozszyfrowywanie zakodowanych komunikacji wymaga całkiem dużo czasu.",
"18422": "<Brak zgadywań, przyjąłem. A ty, Meursault?>",
"18423": "Tak, Kierowniku?",
"18424": "<Zgadywania...? Wiesz co, może zanadto naciskam...>",
"18425": "Nasza kolej, Kierowniku.",
"18426": "Pochwa trzęsie się furioznie. Araya musi się zaczynać irytować.",
"18427": "„Przestać grzebać jak przeciętna ferajna i rzec mi, gdzie jesteśmy, Zegarze.”",
"18428": "To powinno trochę złagodzić problemy komunikacyjne, Executive Manager.",
"18429": "<Tak czy siak... To jest B2. Powinniśmy chyba upewnić się, że faktycznie przyszliśmy we właściwe miejsce, choć...>",
"18430": "Hahaha, co za ferajna martwicieli. Luz! Jesteście dokładnie tam, gdzie chcecie być.",
"18431": "<Tak, wiedziałem. Te skróty są niemożliwe do—>",
"18432": "Arayashiki zadrgało.",
"18434": "Zdołaliście rozszyfrować oszołamiające skróty tamtej kobiety przez cały ten czas?",
"18436": "Moje pojęcie rozciąga się jedynie na skróty, których Ryōshū używała poprzednio i które były interpretowane przez Sinclaira lub innymi drogami. Nowe skróty pozostają nierozszyfrowane.",
"18437": "Przestać grzebać jak M.B. i rzec mi W.W.A., Zegarze.",
"18438": "A.B. jest tutaj.",
"18439": "<Właśnie... Myślałem, że weźmiemy czas i rozejrzymy się najpierw.>",
"18440": "Ugh. To głupie tik-takanie... Możecie to robić tam—nie tak blisko mnie? Rzeczy bez mięsa sprawiają mi dyskomfort, szykowne ubrania czy nie.",
"18441": "Zdaje się, usłyszałem bezczelną uwagę skierowaną do Executive Managera, której normalnie nie przepuściłbym, lecz pozwólcie najpierw o coś zapytać.",
"18442": "... Bezczelnie burczycie już chwilę. Co knujecie?",
"18443": "Naprawdę? Haha! Naprawdę nie wiecie, co na was idzie? To węszenie, nie słyszycie go? Jest takie głośne!",
"18444": "Moje słowa... Biedne małe stworeczki. Nie macie pojęcia, prawda?",
"18445": "Lepiej zacznijcie uciekać, jeśli naprawdę jesteście tacy nieświadomi... Nie że to pomoże, ale co innego możecie zrobić?",
"18446": "„Irytujące b—”",
"18447": "<W porządku, Meursault. Myślę, że mam dość dobre przeczucie, co miała na myśli.>",
"18448": "To piętro to tam, gdzie jest Gniazdo Motki, folks. To, które zaopatruje nici jedynie najbardziej znakomitym markom Le Noir.",
"18449": "... Jak się tu dostałaś?",
"18450": "Ja? Oh, myślałam, że już wam rzekłam: zdołam iść wszędzie, dopóki to nie Źródło.",
"18451": "Kapelan nigdy nie przestaje o tym bełkotać, pewnie... ale jaki mam wybór? To strasznie uciążliwa rzecz, musieć zejść aż tutaj pieszo!",
"18452": "Tak czy siak, jak długo wy ludzie planujecie zwlekać?",
"18453": "Jaki powód, byśmy nie D.D.?",
"18454": "To było „Jaki powód, byśmy nie zwlekali?”, Kierowniku.",
"18455": "<... Czy ona właśnie weszła w tamtą ścianę?>",
"18456": "Uderzyliśmy w D.E. Moja pochwa nie zdoła przez to przeciąć, a miecz odmawia bycia wyciągniętym.",
"18457": "... Powinniśmy zwiadować obszar i zlokalizować to „Gniazdo Motki”, Executive Manager.",
"18458": "<Czy wiesz, gdzie jest, Meursault?>",
"18459": "Mapa jest dość znoszona, ale zdołamy dotrzeć do naszej destynacji, jeśli pójdziemy drogą w prawo.",
"18460": "<Dobrze. Ruszajmy w drogę.>",
"18461": "<color=#515aee>Przebiegła jak zawsze... niezachwiana jak zawsze... i... troskliwa jak zawsze.</color>",
"18462": "Znów?... Nie minęło aż tyle, odkąd zeszliście w dół...",
"18463": "Um... Czy przypadkiem nie natknęliście się na tamtą kobietę Kromer znowu?",
"18464": "Nagle pojawiła się z cienkiego powietrza, wyśmiała nas, i wtedy weszła w ścianę, zanim zdołaliśmy odpowiedzieć.",
"18465": "<... Nie zdawała się planować nas zaatakować, przynajmniej nie w tej chwili... Tak jak wtedy, gdy spotkaliśmy ją pierwszy raz.>",
"18466": "<Ale tak, nie zdawała się zainteresowana udzieleniem jakiejkolwiek pomocy też...>",
"18467": "N.O.W.",
"18468": "... Nigdy nie na czatach... Tak. To w końcu Kromer. Nie zdołamy opuścić czujności.",
"18469": "<Wracajmy na zewnątrz i szukajmy innej drogi.>",
"18470": "Jakaś wściekła rzecz pogoniła nas i zabiła. Nie było aż tak ekscytujące.",
"18471": "<... Nie pewne co do części wściekłej, ale tak, to się stało.>",
"18472": "Tamta rzecz <i>była</i> wściekła, C.H.",
"18473": "Nie zdołam rzec, czemu jestem o tym tak pewny, lecz nie było pomyłki co do emocji rozlewającej się z niej.",
"18474": "<Tak czy siak, to wyjaśnia, co robi tamten „węszący” dźwięk, o którym mówiła Kromer. To prawdopodobnie...>",
"18475": "Tak, Executive Manager. Jest wysokie prawdopodobieństwo, że miała na myśli tamten kokon.",
"18476": "Outis i Ryōshū gwoździowały wzrokiem Złoty Kokon wiercący na ramieniu Meursaulta.",
"18477": "Jeśli wciąż błąka się nieopodal... będziemy potrzebowali przeciwdziałania.",
"18478": "On blokuje drogę niezbędną dla naszego natarcia. Nie zdołamy go przechytrzyć samym sprintem.",
"18479": "Znów pomarli, co?",
"18480": "Widzicie? Ostrzegałam—to węszenie jest dużo, dużo za głośne.",
"18481": "<... Tak, może czas poważnie rozważyć S.H.N.C.>",
"18482": "Pochwa kołysze się z boku na bok, jakby potrząsała głową w mocnym „nie”.",
"18483": "*chuckle* Wrócę, gdy czas dojrzeje. W międzyczasie, pilnujcie, żeby nie umrzeć w spektakularnie komiczny sposób, gdy mnie nawet tam nie ma, by oglądać sztukę, hm?",
"18484": "Ten potwór... Czy wciąż krąży po tym obszarze?",
"18485": "Nie. Odfrunęła gdzieś indziej. Jeśli wróci, będzie musiała wziąć długą, długą drogę objazdową.",
"18486": "Widzicie, skoro jest tak daleko, będzie musiała przyłożyć ucho do ziemi i czołgać się, jeśli chce wytropić to węszenie.",
"18487": "Hehe, skoro to załatwione, jesteście wolni zwlekać jak chcieliście!",
"18488": "<... Nie tak, jakbyśmy zwlekali, bo tak chcieliśmy.>",
"18489": "Hm? Oh... Czy już prawie czas na następny wyrzut? Jak gorliwie.",
"18490": "Co to ma znaczyć...?",
"18491": "Nie wiecie, kiedy jest godzina wyrzutu? Wy obcy nie macie najmniejszego pojęcia o czymkolwiek.",
"18492": "*puff* Byłyśmy cierpliwe dość, Zegarze. Czas na S.H.N.C.",
"18493": "*puff* Ona przeszła przez ścianę znowu.",
"18494": "<color=#ebcaa2>Chyba głośnik znów się psuje... eh, to mu się czasem zdarza. Czy mogę oddzwonić później, ma puce?</color>",
"18496": "<color=#ebcaa2>*chuckle* Jak zawsze dżentelmen.</color>",
"18497": "<... My też powinniśmy się zbierać.>",
"18498": "... Zdecydowanie wolałbym konwersować z głosem Jeanne bez ciała niż natknąć się na tamtą kobietę znowu.",
"18499": "<color=#ebcaa2>Ojej, ojej. Tak tęskniłeś za moim głosem?</color>",
"18500": "Zdajesz się lubić pojawianie się bez ani jednej poszlaki. Czy po prostu lubisz grać boga, czy rozpieszczałaś się tak długo, że stało się to tym, kim jesteś?",
"18501": "Czemu ta „wizyta-niespodzianka”? Czy nie obserwujesz już każdego naszego ruchu z miejsca, gdziekolwiek się wylegujesz?",
"18502": "<color=#ebcaa2>Oh, ledwie. Byłam tak zajęta, że przeoczyłam większość tego, co rzekliście przed chwilą.</color>",
"18503": "<color=#ebcaa2>No więc... Z kim prowadziliście taką urzekającą konwersację?</color>",
"18505": "<color=#ebcaa2>.......</color>",
"18506": "<color=#ebcaa2>Kto? Przepraszam, cięło cię.</color>",
"18507": "*whistle*",
"18508": "S.N., tak to się zwie, to miejsce? Dotrzymuje nazwy.",
"18509": "<Chyba nie będzie trzeba wypytywać, kim jest Kierownik Piętra.>",
"18510": "Jeśli ci Noirs mówili prawdę, ta jedna powinna być zdolna wyprodukować Złotą Motkę.",
"18511": "<Przecież nie potrzebujemy wyższego Prestiżowego Tieru, by prosić o tak małą przysługę, prawda...?>",
"18512": "Na ile wiem, Kierowniku, jest to wymagane.",
"18513": "<Ahh...>",
"18514": "Jakkolwiek, biorąc pod uwagę mój obecny tier, nasza prośba prawdopodobnie zostanie przyjęta.",
"18515": "... Wasz raport spowodował niepotrzebny alarm. Podajcie najpierw stosowny wniosek następnym razem.",
"18516": "Nić jest przędzona. Gdy rozlewa się w dół, każde pasmo przybiera kolor farby owiniętej koral wokół jej paznokcia.",
"18517": "Żaden powód, by iść tą drogą jeszcze.",
"18518": "Wy to...",
"18519": "Ugh, nie widzicie, że jestem zajęta? Kupcie bilet kolejki od kogoś przed wami, albo zapłaćcie premię, by odkupić Złotą Farbę z powrotem. Po prostu przestańcie mi doskwierać.",
"18520": "Rzekłam, przestańcie mi doskwierać!",
"18521": "Klient ciężko pracuje.",
"18522": "Znów, obcy?",
"18523": "Jeśli gałki oczne by wystarczyły—",
"18524": "Zostawcie sobie gałki. Czego ode was potrzebuję... to pójść przebić niektóre bulgot-bąble w łzy. ",
"18525": "Ryćcie każdy kolor dwa razy. To powinno wystarczyć.",
"18526": "Muszę rzec, jestem zaskoczona. Naked dostał swoją Złotą Farbę—oczekiwałam, że pojawicie się z biletem przemoczonym w jego krwi.",
"18527": "Doszliśmy do porozumienia z tamtym mężczyzną. Jest skory wymienić swoją Złotą Farbę na farwę zwaną L'Incolore.",
"18528": "L'Incolore...? Masz na myśli głębinową farwę?",
"18529": "Skąd on w ogóle ją wziął? Ledwie którykolwiek klient pamięta ją jeszcze.",
"18530": "Jak długo musimy czekać, by otrzymać tamtą farwę?",
"18531": "Nie musicie czekać. Głębinowa farba nie ma kolejki. Nawet nie pamiętam, ile pór minęło, odkąd ktokolwiek ją kupił.",
"18532": "<Chyba mamy szczęście przy tej jednej.>",
"18533": "Czy wciąż pamiętasz, jak ją zrobić?",
"18534": "Jasne. Ale... nie oddam jej za darmo. Zrobienie tej rzeczy to ogromny kłopot, widzicie.",
"18535": "Znów? Hej, trzeba przyznać wam to—przebiliście te łzy lepiej, niż oczekiwałam.",
"18536": "... *wzdych* Widzę, co tu się dzieje. Executive Manager, jaki kolor przybiera ta farba dla ciebie?",
"18537": "<Ona... też wygląda dla mnie po prostu jak wiadro przejrzystego płynu.>",
"18538": "Nie patrzcie na mnie tak. To był żart. Żart, przysięgam. Naprawdę myśleliście, że istnieje coś takiego jak kolor, który zdoła zobaczyć jedynie czystego serca?",
"18539": "<... Co?>",
"18540": "Nawet gdyby był prawdziwy, świat nie byłby ani trochę inny.",
"18541": "Kolory są malowane, by być widzianymi, wiecie? Przez innych ludzi. A czystość serca? Niewinność? Nie trwa długo, nim te takie rzeczy robią się <i>pych</i>, gdy ci sami ludzie przychodzą na świat.",
"18542": "I kończymy z jeszcze jednym światem, w którym nikt nie zdoła zobaczyć jego koloru. Jest to bezsensowne z definicji.",
"18543": "Tak właśnie jest.",
"18544": "To tylko bezbarwne <i>coś</i>. Nie zdołacie nią naprawdę niczego barwić.",
"18545": "Ale zaznaczam, nie po prostu nabierałam wiadra czegokolwiek i uznałam dzień za zakończony. Wyprodukowanie jej to jedno piekło procesu.",
"18546": "Putty, przynieś mi partię, którą zrobiliśmy wcześniej.",
"18547": "S.L.O.P.",
"18548": "Co masz na myśli, „slop?!” Czy masz jakiekolwiek pojęcie, ile pracy weszło w tamtą farbę?!",
"18549": "Mówię, że nie jest na bazie wody.",
"18550": "„Seems Like Oil Pigment.” Sądząc po lepkości i wadze.",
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
print(f"parts_123.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
