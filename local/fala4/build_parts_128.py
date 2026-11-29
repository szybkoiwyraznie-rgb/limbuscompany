# -*- coding: utf-8 -*-
# fala4 parts_128: RPGSystem 139 seq (19111–19250) — B3 Adamentny→Nieugięty Klient;
# route-a: toaleta-powrót (Meursault: „zwróceni”, Grand Magasin zresetowany,
# potwór z gwoździami = nie Wypaczenie ani Osobliwość, „człowiekiem?”); route-b:
# Źródło (kobieta w błękicie, szal); route-c: Dozorca (Warden), „Będzie bezpiecznie…
# jeśli zatonicie”; route-c2: 41 szyfrów symbolowych 19180–19220 KOPIA 1:1 (mowa
# Fałszywego Głosu) + Don Quixote archaizm, Hong Lu/Heathcliff/Ishmael/Rodya
# retrospekcje pętli, Faust wyrok; Wypaczenie/Osobliwość/pętle per kanon.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_128.json"
LO, HI = 19111, 19250

RAW = {
"19111": "Skóra nasiąknięta olejem wysycha.",
"19112": "Głosy zdołają być słyszane wśród przechodzących cieni.",
"19113": "Jak daleko zajdziecie przez jedną biedną skórę?",
"19114": "Pora zaraz się zmieni i i tak mamy się przenieść na górę... czy nie możemy przynieść jakiejkolwiek starej skóry?",
"19115": "Nieugięty Klient",
"19116": "Nie. Zdecydowanie nie.",
"19117": "Im bardziej rozbijasz skórę... tym bardziej ona formuje się do ciebie.",
"19118": "Kolor, zagięcia, nawet sposób, w jaki się porusza... wszystko zaczyna iść po mnie!",
"19119": "Tamte skóry... nie zostały rozbite do mnie.",
"19120": "Mglista sylwetka klienta wciąż raczy w tym samym miejscu.",
"19121": "<Miałem przeczucie, że to się stanie... i jak zwykle, znowu tu jesteśmy.>",
"19122": "<Tak... nie róbmy z tego nawyku. Ale jeśli zrobi się dość źle, powinniśmy przynajmniej pamiętać, że to opcja.>",
"19123": "<Zaraz, to każe mi się dziwić... Czemu reszta nas jest wleczona z powrotem do toalety, gdy umiera jedynie Meursault?>",
"19124": "Bo ja jestem podmiotem, do którego symbol jest związany. W związku z tym, gdy umieram, zdaje się, że i wy, i pozostali Grzesznicy, również wracacie do tej toalety, Kierowniku.",
"19125": "No i co, to czyni nas jakimiś tam duchami teraz?",
"19126": "... To byłaby niedokładna klasyfikacja. Jakkolwiek, jeśli to pomaga waszemu rozumieniu, nie ma praktycznego problemu z uznawaniem tego za takie.",
"19127": "Jeśli faktycznie tak działa ten mechanizm... wtedy może mieć wartość taktyczną, zależnie od okoliczności.",
"19128": "Wartość taktyczna...?",
"19129": "Istynie. Co zwraca uwagę, to to, że niezależnie od okoliczności, nasz kurs zdaje się pewien przywiedzenia nas do tej kloaki.",
"19130": "Dokładnie. Jeśli zostaniemy zaatakowani poza rozsądną ucieczką, albo nasza droga stanie się nieodzyskiwalnie stracona... to mogłoby służyć jako środek wycofania.",
"19131": "Naprawdę wolałbym, żebyśmy... nie zaczęli traktować tego jak drogi ucieczki.",
"19132": "Taki byt... nie wszedł ani raz w mój wzrok przed naszym przybyciem do toalety.",
"19133": "<Hę...?>",
"19134": "...Dante, czemu nie odpoczniesz trochę dłużej, jeśli skończył ci się prąd? Znaleźliśmy już Meura, więc...",
"19135": "Grzesznicy wciąż rzucali zmartwione spojrzenia na ręce mojego zegara. Gdy w końcu odeszli, poszedłem prosto do Meursaulta i zapytałem go, co się dzieje.",
"19136": "<Co do diabła się właśnie stało, Meursault? Czy ty—>",
"19137": "... Pamiętam, Kierowniku.",
"19138": "By odpowiedzieć na wasze pytanie, powód, dla którego pozostali Grzesznicy nie mają pamięci o tym, co nastąpiło, jest taki, że zostaliśmy „zwróceni”.",
"19139": "<„Zwróceni”...?>",
"19140": "To znaczy, że Grand Magasin został zresetowany do punktu przed podjęciem szczególnego wyboru.",
"19141": "<Po prostu pojawiło się znikąd i zabiło Meursaulta. Nawet zablokowało drogę wyjścia, więc nie mogliśmy uciec...>",
"19142": "Zdaje się, że to fenomen, którego większość nie jest zdolna postrzegać. Wy i ja, jednakże, zdajemy się być wyjątkami.",
"19143": "<Okej, dobrze, odkładając to... co spowodowało ten reset w pierwszej kolejności...?>",
"19144": "Ono prawdopodobnie chciało, byś podjął inny wybór.",
"19145": "... Bo wybór, który podjąłeś przedtem, nie był związany łańcuchami.",
"19146": "Powinienem chyba wziąć moment, by zebrać myśli, zanim wyjdziemy.",
"19147": "Czemu tamten byt się pojawił...",
"19148": "... i czemu zostaliśmy odesłani...?",
"19149": "<Czemu coś takiego w ogóle wałęsałoby się po domu towarowym...?>",
"19150": "... Przepraszam, o czym rozmawiamy?",
"19151": "<Wiesz, tamten byt, którego właśnie napotkaliśmy, był...>",
"19152": "... nie był ani Wypaczeniem, ani Osobliwością.",
"19153": "A jednak... nie zdołam rzec z jakąkolwiek pewnością, czy naprawdę powinienem zwie go...",
"19154": "No dalej. Nie możecie zainteresować nas wszystkich i wtedy po prostu urywać tak, Szefie kolego.",
"19155": "<... człowiekiem.>",
"19156": "<Mówię o tym potworze ze wszystkimi tymi gwoździami wbitymi w jego plecy.>",
"19157": "Nie... teraz...",
"19158": "Kiedy los... wpadł w wyrownanie...",
"19159": "Oczy są przybite do butów.",
"19160": "Dźwięk boleściwego płaczu nie jest już słyszany.",
"19161": "Podarte zbyt źle, by zaszyć z powrotem.",
"19162": "<Uff, wygląda, że Pwie zdoła wejść tutaj z resztą nas.>",
"19163": "<... Czy to tylko ja, czy ono zdaje się trochę mniej... nakręcone?>",
"19164": "Dziecięca ciekawość Pwie zdaje się być przytłumiona i zastąpiona łagodnym niepokojem, odkąd weszło do Źródła.",
"19165": "Hm... Musi być dlatego, że jest tutaj za tłoczno.",
"19170": "By znaleźć drogę, którą chcecie... Musicie pokonać Dozorcę.",
"19171": "Właśnie, gdy mieliśmy wyjść z powrotem na zewnątrz po umarciu po raz n-ty, głos nas zatrzymał.",
"19172": "... Jest... łatwiejsza droga. Czy chcecie... ją wziąć?",
"19173": "Będzie bezpiecznie... jeśli zatonicie...",
"19174": "Założcie to... i udźcie w ciemne miejsce...",
"19175": "Kobieta w błękicie owinęła szal wokół Meursaulta.",
"19176": "Ból... nie zmieni się... i będzie cichy...",
"19177": "Wszystko... będzie okej, teraz...",
"19178": "... Ach, popatrzcie! Czyż blask nie wygasł wnetrze od tego, który nas goni? Może to mgnienie, w którym zdołamy powalić wroga!",
"19179": "Słusznie... Choć zwykłe ruszenie dalej jest też opcją.",
"19180": "&+? !+@ *! &&@ !@$?%+ ?@@#",
"19181": "^^# $*+ % @?# +&?& $*^@",
"19182": "%! ##+% !!* %%!# &!$+$",
"19183": "$$%! @++ !#* +? %$$ ^^+&",
"19184": "?#@& #!! # *! %@ *$* @^@ @%^$# @%$ !##@ @!#?& #*?#",
"19185": "!+% %@@ *#&%? @% !%% ^+! @!& &#* %#+ +#* #^*& ?#+&@?",
"19186": "*@ ?&# #&+& $ *&*% ?& ?%# ?!@!",
"19187": "? &#& !?^ #$ @!^ ***$",
"19188": "$+? *%+%@ %? $+^!",
"19189": "#!$! $?* %*^% @#+ *#@!",
"19190": "@^&% ? +? $#% *%@?",
"19191": "!*# % !@ ???& $?$$",
"19192": "@&? ?! ?$+^ ^@^$ #!& ^@&",
"19193": "@$! ^?? ^&* ?*& $!%",
"19194": "@*$ #+$ $&%? &*% # *%$? +? && ^%!*$",
"19195": "*!& *?+ +?*?",
"19196": "?+ &$ ?%@& @#& ^!% +@ *! *%+ ^&& ?$%@+",
"19197": "?% ^## +! +??% ^ *^^ #+% ?@#+!",
"19198": "?#%& ?$ ^^$ %*& $^ &% $*#&? +! ^*+$ *+ !**^",
"19199": "#@+ %@!? &^ #%@ @# %! *$ +$ ^$ *$+?!",
"19200": "%%!% ### &&? *@& @! *%? #@! ?*! *#!",
"19201": "!!@ ^?$ #%& ^+@^ ?%&& !@@ &+$+ &!@ #!%& ?*$!+$",
"19202": "^+& $!@ ##^ $$# %?$*? &#!$ +$?",
"19203": "?$?! ?@?%",
"19204": "!&$ ?&@? #! +! ^& @&@* +^*! #@+%",
"19205": "?+!* ?%# $@ +% ^+ ?$!$@ *!",
"19206": "$?^$$ ?? ?@* + ^+ $%$@ +#",
"19207": "%% ?^ @^^?%% ?# ^$ ^^!",
"19208": "+*^* $ ^## $$# &% *!#@ !^%* $#+ %&+$",
"19209": "@+* %?% ? %! %@#",
"19210": "@%*^ &!?$+",
"19211": "^^%$ #%*?& ??%?",
"19212": "%@ &+?# @^$# ^% +#? +@&^ ??",
"19213": "*#@ + @+ ??$ @ +&# !^%^",
"19214": "#&^ ?*! #$% *@^ &# ?+@ *^+$%",
"19215": "+^ &$% @? ?* !% !#^ !!#& +&!*",
"19216": "$*#& !* @$#$ *? +$ %#^ ^% *#@&^%#",
"19217": "** &#@ &?&% *? *^*^* ?&+% *+ !#*% ?%@ @ %%$@",
"19218": "*??@ %* #&+ &&^ ?!& ^%$ %@@&",
"19219": "^ #?# $??& ?+* %*& *@+ %^ ^*&! #$ !@! ?$^",
"19220": "##&## ?@&^",
"19221": "Grzesznicy wszyscy patrzą na mnie dla wyroku.",
"19222": "Z oboma zakończeniami zwróconymi do mojej pamięci, rozmyślam nad tym, co może trzymać trzecie, i znajduję siebie bardziej ciekawym... niż przestraszonym.",
"19223": "Musiała być to wyczerpująca walka—znieść to wszystko bez nas. Teraz, stańmy razem przeciw kolejnej próbie.",
"19224": "Wziąłem moment, by krótko wyżalić się Yi Sangowi z rzeczy, które przeszliśmy.",
"19225": "Wyrok Faust był, ostatecznie... słuszny.",
"19226": "W przeciwieństwie do... mojego...",
"19227": "... Powinienem chyba zostawić ją sam na teraz.",
"19228": "Fie! Pomyśleć, że taka opowieść przygód niemal została zapomniana w całości...! Zaprawdę, nie mogłoby być większej grozy...",
"19229": "Jedynie rzec słowo, a wyruszymy znowu w stronę szczytu. Mam wiarę w was, Manager Esquire!",
"19230": "Don Quixote proklamuje pewnie z podwojoną determinacją.",
"19232": "... Co zostało odcięte, zostało znowu zszyte. Cóż, myślę, że doceniłem to bardziej, niż myślałbym.",
"19233": "Araya grzechocze potwierdzająco.",
"19234": "Widzę odrobinę mojego starego ja w Meursaulcie—zakopującego jego prawdziwe uczucia, ukrywającego je przed innymi... Lecz są różnice, myślę.",
"19235": "W jakim stanie musi być jego serce, by kontynuować ruch mimo marności tego wszystkiego?",
"19236": "Prowadziłem dyskusję o Meursaulcie z Hong Lu.",
"19237": "Wszystko gra, kolego? Nie sądzę, byś kiedykolwiek musiał się tak cofać, nawet wewnątrz tamtego piekielnego mięsnego pociągu.",
"19238": "Wciąż pamiętam, jak się wierciłeś i miotałeś po ziemi, wrzeszcząc jak bardzo boli, a teraz nawet nie drgasz. Zawsze wszystko albo nic, co?",
"19239": "Heathcliff stukał w moją zegarową głowę przez chwilę.",
"19240": "... Rozumiem, czemu nie mogłeś rzec nam o pętlach, ale hm...",
"19241": "... Okej, ale czy <i>musiałeś</i> odprawić mnie tak za każdym pojedynczym razem? Wiem, że zadaję dużo pytań, ale to było, jakbyś po prostu nie chciał się zajmować—",
"19242": "Zgromiła mnie Ishmael.",
"19243": "Odstawiając poczucie, że coś straciłem przez psoty pamięci... Hej, nie byłem taki zły tutaj, co?",
"19244": "Trochę bym chciała, żebym zrobiła tu więcej niż tylko jedno piętro, ale... hej, i tak byłam dość zwinna~ co?",
"19245": "Pochwaliłem Rodyę, która zdawała się dość zadowolona z siebie.",
"19246": "No... Ciekawe, jaka była jej sprawa? Ona faktycznie pomogła nam na końcu dnia, ale...",
"19247": "... Czuję się jeszcze bardziej zadziwiony niż wtedy, gdy spotkałem Demiana.",
"19248": "Sinclair wciąż zdaje się ciekawy damy ze Źródła.",
"19249": "Wyrabialiście znakomitą robotę do tej pory, mimo wymagających okoliczności.",
"19250": "Nie oczekiwałbym mniej od naszego Executive Managera.",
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
print(f"parts_128.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
