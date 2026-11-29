# -*- coding: utf-8 -*-
# fala4 parts_31: AbEvents seq 3014-3109 (braki: 0). a1c7p3: hemobary, narracja Rodziny, quiz Rycerz/Giermek (olbrzymy/wioska/hełm Mambrino), miś z gwoździami. a1c8p2: H Corp./Hongyuan — karty wstępu, talizmany kierunków, kandydat Jia Baoyu/Shi, kwiaty i wiersz (lotos/lilia pajęcza/zielе), zakłady o Bolus, dziura, karanie skazańca, słoiki Xue Pana.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_31.txt"
OUT = ROOT / "fala4" / "parts_31.json"

RAW = {
"3014": '''Nikogo w pobliżu nie było, kto mógłby nam przeszkodzić.

Po co płacić krwią Grzeszników, by uruchomić tę loszkę?

Nie możemy po prostu ją rozłupać i zabrać nagrodę w środku?

Rozkazuję Grzesznikom rozbić maszynę, a niektórzy chętnie się do tego pocynu.

Maszyna zaczyna się dziwacznie deformować — po czym przed nami zjawia się potężne Peccatulum.''',
"3015": '''Wątpię, by znalazło się tam coś dla nas użytecznego.

Postanowiliśmy zignorować loszkę i iść dalej.''',
"3016": '''"Pożerają tę suchą, pozbawioną smaku 'żywność'."

"Lecz ich głód nie jest tego typu, by nasyciły go takie substytuty."

"Nie mogąc znieść tego pustego uczucia, próbują jeść więcej tej żywności."

"Jakby próbowali samych siebie przekonać, że objadanie się tą rzeczą uwolni ich z tego głodu."''',
"3017": "Zjedz hemobar.",
"3018": "Przestajemy jeść.",
"3019": '''"Znów pożerają żywność."

"Jedli, i jedli, i jedli, póki nie zdołali już wepchnąć sobie niczego więcej do ust."

"Ale o, jak nieszczęśliwie... Oni wciąż byli <i>głodni</i>."

"Rodzina raz jeszcze bezmyślnie zastawia stół tą pozbawioną smaku żywnością."''',
"3020": "Zjedz dziesięć hemobarów.",
"3021": "OSTRZEŻENIE) Dalsze jedzenie skutkuje zdobyciem podarku E.G.O z wadą",
"3022": '''"Wydaje się, że oni, w swojej niekończącej się naiwności, wciąż wierzą, że po prostu nie zjedli dość żywności."

"Zobaczmy, jak długo potrwa ta... bezsensowna uczta."''',
"3023": "Jedz hemobary dalej.",
"3024": "Zdobądź podarunek E.G.O z wadami",
"3025": '''"Rodzina jadła, i jadła, i jadła w tym rozpaczliwym pragnieniu."

"Że ten bolesny głód może minąć."

"Następnie zjawiło się pewne oczekiwanie."

"Że być może, otóż być może, głód ten minie, gdy Rycerz i jego Giermek wrócą z przygody."

"Ale nie minie."

"Nigdy nie minie."

Gdy narracja milknie, czujemy nagły, bezdenny głód.

Każdy Grzesznik nagina się z głodu tak intensywnego, że stał się bólem.

Lecz droga się otwiera, bez czasu, by napełnić brzuchy.

Chyba nie zostaje nic innego, jak iść dalej.''',
"3026": '''"Gdy szlachetny Rycerz i jego Giermek trwali w swojej najcudowniejszej przygodzie..."

"Reszta ich Rodziny czekała, nieruchomo żując to, co im dano za wyżywienie."

"Choć nie wiadomo, czy to czekanie było warte zachodu."

Znikąd rozbrzmiewa sarkastyczna, bezcielesna narracja.

Przed Grzesznikami pojawia się owe 'pożywienie', którym Rodzina się żywiła.''',
"3027": "Zjedz hemobar. (Jest niesmaczny.)",
"3028": "Odpuszczamy.",
"3029": '''Przez chwilę czekaliśmy, odmawiając jedzenia owej rzeczy. Przestrzeń wokół nas zafalowała i pokręciła się, nim otworzyła drogę naprzód.

Nie ma czasu na odpoczynek. Ruszajmy dalej.''',
"3030": '''Kępa kolczastych zarośli o ostrych cierniach zagradza nam drogę.

"Rycerz i Giermek bawili się w przygody przez długi, długi czas."

"Razem przeżyli tyle przygód."

"Która z nich była najciekawsza?"

Narracja, znów.

Co należy odpowiedzieć?''',
"3031": "Zaprawdę, to była batalia z górującymi olbrzymami",
"3032": "Zyskaj zasoby E.G.O Gniewu i Dumy",
"3033": '''"Dawno, dawno temu Rycerz i Giermek toczyli wojny z olbrzymami."

"Ale to nie było zbyt ekscytujące, bo zawsze kończyło się zwycięstwem Rycerza."

"Ciekawe, jaka inna przygoda czeka."\x27''',
"3034": "To było wybawienie nękanej wioski od zła, zaiste",
"3035": "Zyskaj zasoby E.G.O Żądzy i Ochłoty",
"3036": '''"Rycerz i Giermek wybawili nękaną wioskę."

"Było to dla nich takie proste — w końcu to dwie potężne istoty ukrywające swe prawdziwe moce."

"Ciekawe, jaka inna przygoda czeka."\x27''',
"3037": "Ach, to była wyprawa po hełm Mambrino",
"3038": "Zyskaj zasoby E.G.O Smutku i Zazdrości",
"3039": '''"Po długiej, uciążliwej podróży Rycerz i Giermek przywłaszczyli sobie wielki hełm Mambrino."

"Nie mając pojęcia o prawdziwych mocach hełmu."

"Ciekawe, jaka inna przygoda czeka."\x27''',
"3040": "Przytul pluszowego misia.",
"3041": "Wybierz, by obniżyć Moc Starcia Anomalii. Przy udanym teście Żądzy wybrana Persona traci nieco PŻ, lecz w wielkim stopniu odzyskuje Poczytalność",
"3042": "Odwracamy wzrok.",
"3043": "Wszystkie Persony tracą Poczytalność",
"3044": '''Chyba te gwoździe wyglądały zbyt groźnie.

Nikt nie chciał podchodzić do pluszowego misia.

Miś opada ramionami, wyraźnie zraniony.

Większość Grzeszników ewidentnie żałowała tej decyzji.''',
"3045": "NIEUŻYWANY TEKST",
"3046": '''Zniszczona ściana zagradza nam drogę.
Widzimy na niej urządzenie z napisem "Odbierz swoje karty wstępu". Obok stoi jakieś pokrętło.

'Wygląda na to, że nie życzą sobie łatwego przejścia.'
'Jest ktoś obeznany z takimi mechanizmami? Ja w tym kierunku jakoś nie...\x27''',
"3047": "Obsługujemy urządzenie.",
"3048": '''Na niebieskim talizmanie przy ścianie zachodniej coś wypisano.

Wygląda na to, że wskazują, iż to pierwszy talizman do odklejenia.

Gdy odklejam talizman, ściany zaczynają się trząść.

Który teraz odkleić?''',
"3049": "Środek",
"3050": '''Ściany przestają się trząść, lecz coś wydaje się nie tak.

I jak na zamówienie z głośników rozbrzmiewa donośny głos prowadzącego.

'Zawodnicy, którzy nie rozwiązali zagadki, powinni zostać ukarani, nieprawdaż?'

Rozległ się stukot o drewno...
I kilka drzwi się otwiera, a z nich pędem wybiegają drewniane laleki.''',
"3051": "Wschód",
"3052": "Południe",
"3053": "Północ",
"3054": '''Odklejam czerwony talizman na północy.

Ściany trzęsą się teraz z większą siłą.

Który odkleić następny?''',
"3055": '''Odklejam żółty talizman na środku.

Ściany trzęsą się teraz z większą siłą.

Który odkleić następny?''',
"3056": '''Odklejam biały talizman na wschodzie.

Ściany trzęsą się, jakby miały runąć w każdej chwili.

Został już tylko jeden talizman do odklejenia.''',
"3057": '''Ściana runie, otwierając nową drogę naprzód.

Wśród gruzów dostrzegam rozsypane, migoczące monety.''',
"3058": '''Na popękanej ścianie przyklejonych jest mnóstwo talizmanów.

Przez ledwo widoczne szczeliny czuć dmuchający wiatr.

'Wygląda na to, że po drugiej stronie też jest jakaś przestrzeń.'

Może tu jest ukryte przejście?

Grzesznicy krótko przeszukują pomieszczenie i znajdują fragment ściany, na którym celowo rozmieszczono talizmany różnych barw.

'Ahh~ To chyba barwy przypisane stronom świata~'
'Wygląda na to, że trzeba je odklejać we właściwej kolejności.'

Spróbujemy odkleić talizmany?''',
"3059": "Spróbujmy odkleić talizman.",
"3060": ''''Achum. Wy to pewnie Jia Baoyu... i jego klan, co?'

'Ja, eee... odłączyłem się od mojej frakcji, gdy ściany nagle wyrwały się z ziemi.'

'Część wciąż ze mną jest, ale chyba nie zajdę daleko, jeśli tak zostanie...'

'Pomożecie mi znaleźć resztę mojej frakcji?'

'Hej, jeśli dziś mi pomożecie, to gdy zostanę głową rodziny, przysłonię was.'

'No dawaj, człowieku. Pomóż mi!\x27''',
"3061": '''Przekaż Kartę Wstępu.
<size=75%><color=#a16a3b>Wybór odblokowany z 'Wytartą Kartą Wstępu'</color></size>''',
"3062": "Zdobądź Artefakt",
"3063": '''Ten facet jest dość irytujący...

Ale nie mamy powodu, by z nim walczyć, skoro nie wiemy, ile bitew przed nami. Zresztą nie przejawia wrogości.

Zamiast wszczynać bójkę, przekazuję mu zużytą kartę wstępu.

'My też znaleźliśmy coś podobnego, ale... okazało się to dość bezużyteczne.'

'Mam nadzieję, że ta będzie lepsza. No cóż... Wymienię więc twoją kartę na moją. Wyrzuć ją albo zachowaj — jak chcesz.'

'Ach, jeszcze jedno... Zabrałem ten dziwny Bolus innemu kandydatowi. Wydawał mi się podejrzany, więc... niech zajmiecie się nim wy.'

'No, to wszystko. Hej, następnym razem nie okażę wam litości, więc uważajcie na siebie.\x27''',
"3064": "Wyeliminuj go i zabierz jego monety.",
"3065": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje monety.",
"3066": '''Właśnie gdy zamierzałem wytłumaczyć Grzesznikom, że niekoniecznie musimy walczyć...

...to znaczy, czy koniecznie musimy mu pomagać?

Zamiast tego sugeruję więc Grzesznikom, że pewnie lepiej po prostu go skatować i zabrać jego monety. Większość Grzeszników przytakuje.

'Co-co? Serio? Chcecie ze mną walczyć? Wiecie w ogóle, kim jestem? Jestem znakomitej rodziny Shi—'

Grzesznicy zaczynają go bić, nim rozmowa zdąży się jeszcze bardziej ciągnąć.''',
"3067": '''<i>Jedna wydaje jałowy jęk,
Druga daremnie trawi się w tęsknocie.
Jedna jest księżycem odbitym na wodzie,
Druga — obrazem kwiatu w lustrze.</i>

Nad ciałami więźniów rozkwitły kwiaty.
Nie widzę żadnego ruchu... wygląda na to, że wszyscy nie żyją.

'Te kwiaty posiadają... wzmacniające właściwości H Corp.'
'Najpewniej przyniosą przewagę w nadchodzących bitwach.'

Który kwiat zerwać?''',
"3068": "Lotos",
"3069": "Wybierz, by zdobyć Artefakt",
"3070": '''Zrywamy kwiat lotosu.
Zerwany kwiat zamienia się w mały Bolus,
a pozostałe kwiaty rozkwitają w lustrze.

Oby więźniowie zaznali spokoju...
Po oddaniu czci zmarłym ruszamy w dalszą drogę.''',
"3071": "Czerwona Lilia Pajęcza",
"3072": '''Zrywamy czerwoną lilię pajęczą.
Zerwany kwiat zamienia się w mały Bolus,
a pozostałe kwiaty rozkwitają w lustrze.

Oby więźniowie zaznali spokoju...
Po oddaniu czci zmarłym ruszamy w dalszą drogę.''',
"3073": "Bezimienne Ziele",
"3074": '''Zrywamy bezimienne ziele.
Zerwane ziele zamienia się w mały Bolus,
a pozostałe kwiaty rozkwitają w lustrze.

Oby więźniowie zaznali spokoju...
Po oddaniu czci zmarłym ruszamy w dalszą drogę.''',
"3075": '''Drugi kandydat stawia na 'porażkę'.

Ile monet stawiamy?''',
"3076": '''1 moneta.
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 1 monety lub więcej</color></size>''',
"3077": '''Wygraj zakład, by zdobyć kilka monet
Przegrany zakład: postawione monety przepadają''',
"3078": '''Stawiamy monetę, a drugi kandydat także stawia jedną monetę.

'Dobrze, zobaczmy zatem, co się stanie!'

Skazaniec połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący z więźnia staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobywa monety...'
'... a kandydat, który postawił na porażkę, musi oddać swoje monety!\x27''',
"3079": '''Stawiamy monetę, a drugi kandydat także stawia jedną monetę.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus i natychmiast zaczyna krzyczeć z bólu.
Po dzikich wybuchach i miotaniu się przez minutę traci przytomność i pada na podłogę.

'Ach, jaka szkoda. To była porażka.'
'Kandydat, który postawił na porażkę, zdobywa monety...'
'... a kandydat, który postawił na sukces, musi oddać swoje monety!\x27''',
"3080": '''2 monety.
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 2 monet lub więcej</color></size>''',
"3081": '''Wygraj zakład, by zdobyć kilkaście monet
Przegrany zakład: postawione monety przepadają''',
"3082": '''Stawiamy dwie monety, a drugi kandydat także stawia dwie monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący ze skazańca staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobywa monety...'
'... a kandydat, który postawił na porażkę, musi oddać swoje monety!\x27''',
"3083": '''Stawiamy dwie monety, a drugi kandydat także stawia dwie monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus i natychmiast zaczyna krzyczeć z bólu.
Po dzikich wybuchach i miotaniu się przez minutę traci przytomność i pada na podłogę.

'Ach, jaka szkoda. To była porażka.'
'Kandydat, który postawił na porażkę, zdobywa monety...'
'... a kandydat, który postawił na sukces, musi oddać swoje monety!\x27''',
"3084": '''3 monety.
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 3 monet lub więcej</color></size>''',
"3085": '''Wygraj zakład, by zdobyć całe stosy monet
Przegrany zakład: postawione monety przepadają''',
"3086": '''Stawiamy trzy monety, a drugi kandydat także stawia trzy monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Skazaniec połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący ze skazańca staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobędzie monety!'
'A oto dodatkowa moneta za waszą śmiałość!'
'Kandydat, który postawił na porażkę, proszę, oddaj swoje monety!\x27''',
"3087": '''Stawiamy trzy monety, a drugi kandydat także stawia trzy monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus i natychmiast zaczyna krzyczeć z bólu.
Po dzikich wybuchach i miotaniu się przez minutę traci przytomność i pada na podłogę.

'Ach, jaka szkoda. To była porażka.'
'Kandydat, który postawił na porażkę, zdobędzie monety!'
'A oto dodatkowa moneta za waszą śmiałość!'
'Kandydat, który postawił na sukces, proszę, oddaj swoje monety!\x27''',
"3088": "Hazard nie jest wart ryzyka. Rezygnujemy.",
"3089": ''''Och nie... Czy ten mały hazard był dla was zbyt straszny?'

'Będzie wam niezwykle trudno poruszać się po tej grze z taką tchórzliwą duszą!'

Hazard zawsze niesie ryzyko.
Opuszczamy pokój, pozostawiając więźnia i drugiego kandydata.''',
"3090": '''Drugi kandydat stawia na 'sukces'.

Ile monet stawiamy?''',
"3091": '''Stawiamy monetę, a drugi kandydat także stawia jedną monetę.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący ze skazańca staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobywa monety...'
'... a kandydat, który postawił na porażkę, musi oddać swoje monety!\x27''',
"3092": '''Stawiamy dwie monety, a drugi kandydat także stawia dwie monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Więzień połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący ze skazańca staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobywa monety...'
'... a kandydat, który postawił na porażkę, musi oddać swoje monety!\x27''',
"3093": '''Stawiamy trzy monety, a drugi kandydat także stawia trzy monety.

'Dobrze, zobaczmy zatem, co się stanie!'

Skazaniec połyka Bolus, lecz wygląda na spokojnego.
Gdy mija więcej czasu, kwiat rosnący ze skazańca staje się coraz żywszy.

'Cudownie! Wygląda na to, że Bolus okazał się sukcesem!'
'Kandydat, który postawił na sukces, zdobędzie monety!'
'A oto dodatkowa moneta za waszą śmiałość!'
'Kandydat, który postawił na porażkę, proszę, oddaj swoje monety!\x27''',
"3094": '''Wchodzimy do nowego pokoju i widzimy przywiązanego więźnia obok Bolusa na stole.
Tam stoi kandydat, jakby czekał na czyjeś przybycie.

'Ah, teraz mamy dość osób, by ta specjalna gra się rozpoczęła!'

'Proszę spojrzeć na Bolus leżący na stole! Przyjrzyjcie mu się dobrze!'

'To Bolus, który H Corp. wciąż ma w rozwoju; nie wszedł jeszcze do sprzedaży masowej.'

'Podobno po spożyciu przywraca witalność, ale... sprawdźmy, ile w tym prawdy, dobrze?'

'Czy uważacie, że to rzeczywiście udany nowy produkt, czy... porażka?'

'Czas postawić swoje monety! Zgadnijcie — sukces, czy porażka?'

'Kandydat, który odpowie dobrze, zdobywa wszystkie monety ze stawki!\x27''',
"3095": "To sukces.",
"3096": "To porażka.",
"3097": '''<i>Żadna mądrość ani cnota nie odmieni przeszłości ani przyszłości,
a więzi i los czynią z bliskich obcych.</i>

'Witajcie, kandydaci! Gratulacje, dotarliście do piwnicy!'

'Czy wiedzieliście, że tutaj na dole jest o wiele więcej okazji, by zebrać te monety, których wszyscy pragniecie?'

'Właściwie jest ich tak dużo, że... jedna czeka tuż pod waszymi stopami, w tej dziurze!'

'Kto odważy się zejść w ciemność, by zdobyć monety?!'

Dziura prowadzi w głąb czarnego jak smoła mroku ruin. Nie musimy tam schodzić, by wiedzieć, że to pewnie dość ryzykowna wyprawa.

Potrzebujemy monet, ale... to może być zbyt wielkie ryzyko. A gdybyśmy odnieśli obrażenia albo, co gorsza, zginęli?

Co robimy?''',
"3098": "Skaczemy w dół.",
"3099": "Test z Przewagą Żądzy, Ochłoty i Zazdrości. Sukces daje monety.",
"3100": "Nie skaczemy.",
"3101": '''Zbieranie monet jest ważne, lecz nie chcę tak wcześnie w grze ryzykować życiami Grzeszników na darmo. Zmiennych po prostu jest za dużo.
Postanawiamy iść dalej, nie schodząc do dziury.''',
"3102": '''Wchodzimy do pokoju i widzimy przykutego do ściany skazańca z Hongyuan.
Przed nim leży mnóstwo karzącej broni, jak bicz czy pałki.

'Człowiek siedzący przed wami to więzień H Corp. To skazaniec, który popełnił ciężką zbrodnię.'
'Ukarzcie skazańca, kandydaci, a nagrodzimy was monetami!'

Co robimy?''',
"3103": "Karamy skazańca.",
"3104": "Test z Przewagą Ochłoty i Dumy. Sukces daje monety.",
"3105": "Nie będziemy go karać. Odmawiamy gry według ich zasad.",
"3106": '''Więzień już teraz zdaje się tonąć w wielkim bólu — skutek uboczny jakiegoś eksperymentu.
Owszem, podobno jest jednym ze skazańców, ale... nie sądzę, byśmy mieli i powód, i prawo go karać...
Po krótkiej naradzie z Grzesznikami postanawiam położyć kres jego cierpieniu.''',
"3107": '''Wchodzimy do nowego pokoju ze zbiorem słoików w jego centrum.
Chyba to słoiki, których Xue Pan nie zdążył użyć?

Zauważam, że jeden ze słoików jest uchylony.
Słychać z niego jakiś dźwięk...

Może ktoś jest w nim uwięziony, lecz...
...nie wiem, czy dobrym pomysłem jest grzebać przy tych rzeczach.

Co robimy?''',
"3108": "Zaglądamy do słoika.",
"3109": "Test z Przewagą Smutku. Sukces daje Artefakt.",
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|\{\d+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_31.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
