# -*- coding: utf-8 -*-
# fala4 parts_97: RPGSystem 139 seq (14771-14910) — floor-3-c2 (ruiny: zwalone filary, martwe
# ptaki, stare taśmy z Głosem), list do Kierownika Piętra 3F, Certyfikaty Le Noir; floor-3:
# Meursault o matce i romantycznych, „zasłonięte” religie, kramarka ukarana gwoździami,
# 3F Floor Manager: Narrator Nieskończoności, klatka z taśmą Systemu PA.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_97.json"
LO, HI = 14771, 14910

RAW = {
"14771": "<Ah, oto ona. „Seria 2”.>",
"14772": "Bliskie spojrzenie na podłogę pod instalacją nie ujawniło niczego, Kierowniku.",
"14773": "Nngh... Przypuszczam, że wszystkie te „Mannequiny” to też po prostu ludzie.",
"14774": "Sinclair poddał „dzieło” wnikliwej analizie z wyraźnym dyskomfortem na twarzy... następnie, jakby coś rozpoznał, wyciągnął ku niemu palec.",
"14775": "Hę? Widzicie tamto? Wygląda jak pierścień.",
"14776": "Pierścień o pojedynczym zwoju... Musiał należeć do Studenta Ringu.",
"14777": "<Ah... jest jednak za wysoko, byśmy dosięgli.>",
"14778": "<Szukajmy dalej.>",
"14779": "Nożyczki Alterationist. Choć ostrza stępiły, zdaje się gotowa ściąć niemal cokolwiek.",
"14780": "Dekoracja pozbawiona swej skóry.",
"14781": "Kanapa jest cicha.",
"14782": "Martwe ptaki i taśmy walają się po ziemi.",
"14783": "Zwalony filar, choć nie zdaje się to być dzieło czasu. Ktoś umyślnie powalił go na ziemię.",
"14784": "Większość skóry została oderwana. Niektóre mają na sobie to, co zdaje się być śladami zębów.",
"14785": "Ubrania wewnątrz ekspozycji są wciąż dobrze zachowane.",
"14786": "Pełno tu gał—<i>rzeczy</i>, które kiedyś były gałkami ocznymi. Śmierdzi zjełczałe—nie da się użyć tych.",
"14787": "Zwalony filar. Ma tylko wysokość pasa... Powinno być całkiem łatwo go przeskoczyć.",
"14788": "<Meursault, czy nie możemy po prostu przeskoczyć tej rzeczy?>",
"14789": "... Uczynię próbę.",
"14790": "Meursault cofnął się kilka stóp od filaru, rozciągnął ramiona i nogi, następnie podjął próbę skoku z rozbiegu...",
"14791": "... ale natychmiast spadł płasko na ziemię, jakby coś postradało go w połowie lotu.",
"14792": "<... Przepraszam.>",
"14793": "Meursault otrzepał się i wstał, najwyraźniej nietknięty.",
"14794": "Zwalony filar wysokości pasa. Nawet Meursault nie zdołał go przeskoczyć.",
"14795": "Pod zwalonym podium leży Certyfikat Autentyczności Le Noir.",
"14796": "[Drogi Kierowniku Piętra 3F.]",
"14797": "[W niepokojących czasach jak te, w których nasz Głos zamilkł z przyczyn, których nie wolno nam ujawnić, my z Le Noir rozpaczliwie potrzebujemy twojej transmisji.]",
"14798": "[Błagamy cię, odwiedź Le Noir, nim nawet sama idea trendów nie stała się przestarzała.]",
"14799": "... Cóż, podium jest puste. Może Le Noir zdołało skutecznie zrekrutować ją?",
"14800": "Albo Rouge. Nie ma dowodów sugerujących, że opowiedziała się po którejkolwiek stronie. Nie przeoczaj możliwości, że została ukarana za odmowę wyboru strony.",
"14801": "Lecz sądzę, że musiałaby zdecydować, gdzie leży jej wierność. Nie ma czegoś takiego jak prawdziwa neutralność do końca.",
"14802": "Certyfikat Autentyczności Le Noir. Obok niego jest następny, potem następny. Musieli wysłać kilka.",
"14803": "Ktoś zniszczył ten wentylator w akcie celowego wandalizmu. Gruba warstwa kurzu w nim została usunięta.",
"14804": "Wentylator się obraca. Powietrze wokół nas czuje się odrobinę mniej zastałe.",
"14805": "Rury, które niegdyś przekazywały dźwięki, leżą splątane jak nitki.",
"14806": "Stara kość. Nikt zdaje się nie grał nią przez wiele, wiele sezonów.",
"14807": "Stos szczątków i resztek ze wszelkich rzeczy. Głównie ubrań Le Kaki, którzy po prostu płynęli jak boje z prądem trendów mody.",
"14808": "Przed zepsutą rurą jest stos taśm. Po przeszukaniu go przez chwilę, ten sam Głos, który niegdyś mówił w sklepach Le Noir, gra przez moment, rozciągając się i ciągnąc... aż zamiera.",
"14809": "Z rury dobiega niemal niepostrzegalne drganie. Po nachyleniu się blisko otworu drganie jaśnieje i zamienia się w głos.",
"14810": "[Dooo... Jako rozkaaaaz... rozkaaaaazy...]",
"14811": "[Paaamiętaaaajjjjj.... bóóóóóóól...]",
"14812": "Starożytny głos pozostaje uwięziony w cyklu, przybity na miejscu, niezdolny odejść.",
"14813": "Na pierwszy rzut oka wygląda na całość, lecz bliższe zbadanie ujawnia, że wszelkie części, które były łatane Złotą Żywicą, zostały rozdarte.",
"14814": "Odłamki kości i kleksy ciała widać między pęknięciami.",
"14815": "Odzież przykryta grubą warstwą kurzu, ani jednej złotej nitki nie widać.",
"14816": "Mannequiny należące do Le Noir. Czy to Mannequin Grand Magasin, czy mannequin świata zewnętrznego?\\nJuż to nie ma znaczenia.",
"14817": "Gdy i złoty odcień, i rouge-karmazyn zwietrzały, pozostaje niskiej jakości łatka skóry.",
"14818": "Szpule nici są wciąż dobrze pielęgnowane.",
"14819": "Stępiona para nożyczek. Pożądanie, by ciach-ciach, niemal zniknęło.",
"14820": "Słyszzzzze.... dźwięczeeeenie...!",
"14821": "Kierownik Piętra wstaje ze swego piedestału. Czas to skończyć.",
"14822": "!CIENIOWA BITWA!",
"14823": "<color=#515aee>Odwaga... hartowana rozwagą...</color>",
"14824": "Przykro mi. To tylko, że... Trudno wyobrazić cię sobie zaangażowanego romantycznie z... kimkolwiek.",
"14825": "Nasza relacja pociągała za sobą elementy, które nie różnią się od tego, co konwencjonalnie oczekuje się od „partnerów romantycznych”.",
"14826": "Chodziliśmy na randki i spędzaliśmy czas razem.",
"14827": "<color=#ebcaa2>Czas, byśmy powiedzieli sobie adieu.</color>",
"14828": "<color=#ebcaa2>Wiem, że umierasz ze zgryotu, by mnie zobaczyć, ma puce, lecz spróbuj na razie trochę się powstrzymać.</color>",
"14829": "... Odeszła?",
"14830": "<color=#ebcaa2>... A ja?</color>",
"14831": "... Cś. Znajoma psota.",
"14832": "<color=#ebcaa2>Sorry, nie mogłem się powstrzymać. Nieczęsto mam okazję tak wyluzować w pracy. Wychodzę teraz naprawdę—tchao!</color>",
"14833": "Co ty wyprawiasz, Meursault?!",
"14834": "Złość, którą okazujesz, jest nieproporcjonalna do wagi sprawy. Wyjaśnienie jest proste: nasza romantyczna bliskość zaczęła się podczas mojego pobytu w Sisyphe System. Moje stałe wygnanie z N Corp. doprowadziło do naturalnego rozpuszczenia naszej relacji.",
"14835": "... Moment, słyszycie to? Brzmi jak para nożyczek.",
"14836": "To stąd nie dobiega ten hałas, Kierowniku.",
"14837": "<Jest tu też Głos... Choć jest inny od tego, którego słyszeliśmy wcześniej.>",
"14838": "Wciąż nie zdajecie się rozumieć, że religie Miasta są... zasłonięte.",
"14839": "<Zasłonięte?>",
"14840": "... Oczy Outis zdawały się zatrzymywać na czymś, czego ja nie mogłem widzieć. Zignorowała moje pytanie, pogrążona w myślach.",
"14841": "Ona wciąż nie szepta swojego Głosu w moje uszy—nie mam wiary, by go usłyszeć. Czy to dlatego, że jestem przybita do ziemi? Bo nie zdołam już wypełniać mojego obowiązku zbierania Złotej Skóry?",
"14842": "<color=#cf0000>Pragnij i pożądaj. Pożądanie będzie twoją przemianą i wzniesieniem.</color>",
"14843": "Nie rozumiem, jak dokładnie działa ten „Głos”, ale ona jest tak rozpaczliwie pragnąca go usłyszeć, że sprawia mi to życzenie, by znów do niej przemówił.",
"14844": "Głos, którego pragnie usłyszeć, nigdy więcej do niej nie przemówi.",
"14845": "Meursault, który zwykle czyni zasadę, by nigdy nie wygłaszać własnego osądu, przemówił z nieoczekiwaną stanowczością.",
"14846": "Cóż, skąd taka pewność?",
"14847": "Wiem, komu ten głos należy.",
"14848": "<color=#cf0000>Szaty Sisyphe żerują na pożądaniu... żerują na pożądaniu...</color>",
"14849": "Na pożądaniu, i... Ahh, znowu się zatrzymała... Proszę, nie przerywaj... Przemów do mnie jeszcze raz, proszę...",
"14850": "Ty wiesz? I znów ktoś następny?",
"14852": "To głos mojej matki.",
"14853": "<color=#cf0000>Rozpalaj pożądania... Im bardziej jesteś ubrany... tym wyżej wznieść się zdoła twoje ja...</color>",
"14854": "Rozumiem... Te mizerne łaty Złotej Skóry nie zdołają najeść twoich pożądań... Na me miejsce niezliczone Rouge wyprawiły się, by skuć Grand Magasin, gdy ja mówię...",
"14855": "Ludzie naprawdę skupiają się wokół religii w tym miejscu... Myślałem, że to dość niszowy koncept w Mieście.",
"14856": "<color=#cf0000>Sisyphe... Siiiisssyyyypphheeeeee...</color>",
"14857": "Muszę wiedzieć czemu Głos nie opowiada mi już żadnych nowych opowieści... Czemu ona tylko powtarza i powtarza te same historie bez końca...",
"14858": "To nie może być tak, prawda? To <i>nie</i> jest tak, coś tu jest potwornie nie tak... Obdzierałam Złotą Skórę, rozrywałam i pożerałam Noirów znacznie gorliwiej niż ktokolwiek kiedykolwiek... aż przybili mnie na ziemi...",
"14859": "Drodzy obcy, mam prośbę... Dam wam każdą ostatnią gałkę oczną, którą mi została, a w zamian...",
"14860": "... nie poszedłbyście za mnie do pokoju Ogłoszeń Publicznych? Jest na tym piętrze. Żadne inne miejsce tu nie niosło jej Głosu z taką głośnością i czystością... Może tam znajdziecie wskazówkę, co stało się z Głosem.",
"14861": "<Racja... ludzie wewnątrz Sisyphe nie mają sposobności, by wiedzieć, że matka Meursaulta... już odeszła.>",
"14862": "<Czy możesz im powiedzieć, że „Głos”, którym czczą, już—>",
"14863": "Wątpię, by goła prawda zdołała przeskoczyć mury rzeczywistości, które zbudowała jej adamancyjna wiara, Kierowniku Wykonawczy.",
"14864": "Więc... Mogę zasugerować, byśmy na razie spełnili jej prośbę? Przypuszczam, że mamy wiele informacji i gałek ocznych do zdobycia z podjęcia tego zadania.",
"14865": "<Jasne, idźmy do pokoju Ogłoszeń Publicznych.>",
"14866": "Głos, on... on porzucił mnie znowu.",
"14867": "Czemu... Czemu...?!",
"14868": "Kramarka szarpie się z boku na bok, lecz gwoździe twardo wiążą ją do ziemi.",
"14869": "Więc... Kto ci to zrobił?",
"14870": "To jest moja kara, bo byłam na tyle głupia, by pozwolić memu sercu pielęgnować wątpliwość.",
"14871": "Gdy ogłuchłam na jej Głos, zaprzeczyłam jej—i zapłaciłam wysoką cenę, i słusznie.",
"14872": "Moje oczy szukały zbyt szeroko, a moje nogi wędrowały zbyt daleko w poszukiwaniu miejsca pobytu Głosu... W swojej bezdennej dobroci Rouge z wyższych pięter przymocowały mnie do tego sklepu na resztę wieczności.",
"14873": "Lecz ja... ja...",
"14874": "Widziałem krótkotrwały błysk światła odbity od czegoś zza ciemności jej pustych oczodołów.",
"14875": "Czy potrzebujeście czegoś załatać?",
"14876": "... Sklep Alterationist jest na pewno drogi.",
"14877": "Dzierżenie cen outsiderom zdaje się normą wszędzie ostatnio.",
"14878": "<Będziemy musieli ponownie podnieść nasz Poziom Prestiżu, jeśli chcemy wznosić się na następne piętro...>",
"14879": "Tamte potwory na dole korytarza wyglądają całkiem niebezpiecznie... Powinniśmy iść drugą drogą?",
"14880": "To nie potwory. To Two-piece.",
"14881": "Two-piece?",
"14882": "<Może to ich imię? Albo ich praca tu...?>",
"14883": "W takim razie może moglibyśmy zarobić od nich trochę gałek ocznych. Albo uzyskać wskazówki, gdzie są sklepy na tym piętrze, przynajmniej.",
"14884": "Ubeeerrz... Im bardziej jesteś uuuuubeeerany...",
"14885": "To niejasno przypomina słowa z nadawanego Głosu.",
"14886": "<Zauważyłem to też.>",
"14887": "<Pomyślmy wstecz o tym, co Głos powiedział w sklepie przybitej Rouge...>",
"14888": "Byt brzęczy powolnym, ciągnącym głosem.",
"14889": "<Whoa... Ten jest <i>ogromny</i>...>",
"14890": "Przed tym bytem jest panel, Kierowniku.",
"14891": "Kierownik Piętra 3F: Narrator Nieskończoności.",
"14892": "Jest... coś wewnątrz tej klatki dla ptaków w ich dłoni. Chyba to... taśma magnetofonowa?",
"14893": "Tamta taśma magnetofonowa może zdoła odpowiedzieć na pytania przybitej Rouge.",
"14894": "Im bardziej jesteś uuuuubeeerany...",
"14895": "<Brzmi, jakby chciał od nas czegoś.>",
"14896": "... Ono naśladuje.",
"14897": "... tym wyżej wznieść się zdoła twoje ja... twoje ja...",
"14898": "Pożądanie... Poooóóóóądanieeeeee... Wtedy...",
"14899": "Zostanie ono przywdziane... przywdziane...",
"14900": "Szaty Sisyphe... Szaaaatyyyyyy... Sisypheeee...",
"14901": "Żeruj na pożądaniu... na poóóóóządaniu...",
"14902": "Klatka dla ptaków, kołysząca się z jego dłoni, otwiera się z <i>klikiem</i>.",
"14903": "Otrzymano „Taśmę Magnetofonową Systemu PA”.",
"14904": "<Nie sądzę, by to była odpowiedź...>",
"14905": "Słyszzzę... dźwięczenie... Dźwięczenie...",
"14906": "Obcy...! Obccyyyyy...!!!",
"14907": "Bezczelność...! Bezczelnoooość...!",
"14908": "Stos tkaniny osunął się bezwładnie na ziemię.",
"14909": "Otwarta klatka dla ptaków wykatuje się spod stosu.",
"14910": "Otrzymano „Taśmę Magnetofonową Systemu PA”.",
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
print(f"parts_97.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
