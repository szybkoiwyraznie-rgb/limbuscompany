# -*- coding: utf-8 -*-
# fala4 parts_115: RPGSystem 138 seq (17291–17430) — Sous Chef negocjuje („you hear?”),
# Boucher EN 1:1, Shore EN 1:1 (Targ Rybny, larwy wracające do morza), larwa ocalała,
# Meursault „I do not lie”, geneza Wriggleya („Wriggley”. Ładne.), Złoty Kokon powstaje.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_115.json"
LO, HI = 17291, 17430

RAW = {
"17291": "Hm. Gadająca lalka... Czy ty jesteś jeszcze jednym z tych Mannequinów?",
"17292": "Nie jestem lalką, słyszycie?! Jestem Sous Chef, słyszycie?",
"17293": "„Sous Chef”?",
"17294": "„Sous Chef”?",
"17295": "Jestem zaskoczona, że obcy zna to imię, słyszycie?",
"17296": "Rozmyślania Zdobyczy są ulubionym składnikiem Boucher... ze wszystkich składników—",
"17297": "Wiemy. I mamy je w posiadaniu.",
"17298": "*slurp*",
"17299": "Samo słyszenie imienia ślini mi usta, słyszycie?",
"17300": "Wszyscy, za mną, słyszycie?!",
"17301": "*huff* *huff* Minęły wieki... odkąd musiałem biec, słyszycie?",
"17302": "Grzecznie poczekaliśmy, aż Sous Chef skończy zapasy z odzyskaniem oddechu pod kontrolę.",
"17303": "P-pauza... Pauza, słyszycie?! To boli, słyszycie?!",
"17304": "Spójrz... to ty zaatakowałaś nas pierwsza. Wiesz o tym.",
"17305": "Ale wciąż... ten składnik nie może mieć pozwolenia zmieszać się z czymkolwiek, słyszycie...?",
"17306": "Możecie przestać wbijać ten punkt. Nigdy nie mieliśmy ani cienia zamiaru robienia z dzieciaka jedzenia...",
"17307": "... Wracając do przerwanej negocjacji: w zamian za Złoty Kokon, możemy przyczynić Rozmyślania Zdobyczy.",
"17308": "Ja... Ja prowadziłam porządną ewidencję, słyszycie...? Coś po prostu jest dziwne, słyszycie?",
"17309": "Dziwnie dość, by spłoszyć bąbelki z sody, słyszycie...? Nie ma żadnych wyjść z magazynu, chyba że zdołacie przejść przez ściany, słyszycie?",
"17310": "Lecz... ona zdołała wydostać się... Czy to znaczy, że zdoła przejść przez ściany...?",
"17311": "Nie mam pojęcia, słyszycie...?",
"17312": "*whimper* Jeśli Boucher kiedykolwiek się dowie... zostanę zdegradowana z Sous Chef na Sous Chef, słyszycie? Wtedy znów będę tarzać się na wodnistej sodzie odsysanej z górnej warstwy, słyszycie...?",
"17313": "Gdzie możemy znaleźć larwę?",
"17314": "Jest tylko jedno miejsce, do którego uciekłaby zbiegła larwa, słyszycie?",
"17315": "Shore.",
"17316": "Lecz musicie się spieszyć, słyszycie? Tamta larwa poszła tam umrzeć, słuchając fal, słyszycie?",
"17317": "Mówisz, że jest tu na dole <i>plaża</i>?",
"17318": "Coś się stało? Czemu ta długa mina?",
"17319": "<Oh, wtedy to musi być skąd piasek cieknący z otwarcia po prawej...>",
"17320": "Przejście przez targ rybny zawiedzie was do Shore, słyszycie?",
"17321": "Idźcie teraz przyprowadzić larwę z powrotem, słyszycie? Martwa larwa jest bezużyteczna, słyszycie? Musi zostać przy życiu, słyszycie?",
"17322": "Przyprowadźcie larwę żywą, a Boucher ugotuje ją do perfekcji, słyszycie? Skwiercz skwiercz, bulgotaj bulgotaj...",
"17323": "W pełni rozwinięta katastrofa... słyszycie?",
"17324": "Jedyna i ostateczna ocalała larwa w magazynie—uciekła, słyszycie...?",
"17325": " <To... nie tak szło rzecz ostatnim razem...>",
"17326": "<... Te rzeczy potrafią uciekać?>",
"17327": "Jedyna oczywista różnica od przedtem... była ta, że dosięgnęliśmy B1 dużo prędzej.",
"17328": "No, nie <i>jedyna</i> różnica ściśle rzecz biorąc, zgaduję...",
"17329": "<Co teraz...?>",
"17330": "... Może powinnaś była trzymać bliższe oko na swoim inwentarzu. Czy ty tu nie pracujesz?",
"17331": "Boucher! Boucher!",
"17332": "Ah... Pamiętam tamten kawałek mięsa. Jego smak był niczym krótszym od ekstatycznego.",
"17333": "No, mówcie wtedy, obcy. Czego chcecie w zamian?",
"17334": "Żądamy dania ugotowanego z Złotego Kokonu—larwy, która osiadła na brzegu.",
"17335": "Hah. Mówicie, jakbyście już wiedzieli, że żywa larwa wierci się w moim magazynie.",
"17336": "Czy flambé-głowa tam jest waszą Szef Kuchnią?",
"17337": "... Możecie tak rzec.",
"17338": "Nie wyglądacie na sort, co blefuje o składnikach. Bardzo dobrze—uczta to będzie.",
"17339": "Przekazano „Rozmyślania Zdobyczy” Boucher.",
"17340": "No, to dopiero nazywam „najczystszym wybornym”.",
"17341": "To powinno dać mi coś, czym karmić wszystkich do punktu pękania—i może nawet poza tym—przez pory na przyjście.",
"17342": "Boucher",
"17343": "... Przyprowadziliście obcych. O co chodzi, Head Chef?",
"17344": "Spójrz na ten mięsny sok, słyszycie...? Wygląda tak pysznie, tak słodko, słyszycie? Jeść to jest jak sen na talerzu, słyszycie?",
"17345": "Sous Chef. Przyprowadź larwę z magazynu i daj ją im.",
"17346": "Już się robi, Boucher, słyszycie?",
"17347": "I żadnego potajemnego próbkowania składników jak ostatnim razem.",
"17348": "To była jedynie kontrola jakości, by sprawdzić jak świeże są, słyszycie?!",
"17349": "Ty, czekaj-czekaj tu, słyszycie?",
"17350": "To Sous Chef; nie Head Chef, słyszycie? Zostałam awansowana ostatnim razem, słyszycie?",
"17351": "*sigh*... Tak. Zostałaś awansowana z Sous Chef na Head Chef.",
"17352": "Lecz Sous Chef brzmi szykowniej, słyszycie? Co znaczy, że zostałam awansowana na Sous Chef, słyszycie?",
"17353": "... Czemu tu przybyłaś, Sous Chef?",
"17354": "Ci obcy... oni rzekli, że przyczynią... <i>to</i>... do naszej sody, słyszycie?",
"17355": "... Przestań dusić zdanie i podawaj je już. Jaki to składnik?",
"17356": "Rozmyślania Zdobyczy! Składnik, o którym Boucher zawsze mówi... słyszycie?",
"17357": "... Rozmyślania Zdobyczy?",
"17358": "<Oni... hm.... łowią, z wyglądu. Technicznie.>",
"17359": "Śmierdzi dziwnie.",
"17360": "Dźwięk przypływu niesie ze sobą zapach zgnilizny.",
"17361": "Prawie przekonujące, nie? Zamknijcie oczy, a moglibyście niemal wyobrazić siebie w nadmorskim kurorcie... aż do momentu, gdy zapach wali was w nos.",
"17362": "Wy wszyscy wyglądacie trochę szczęśliwsi. Czemu?",
"17363": "No... bo wakacje i wycieczki to pierwsze rzeczy, co przychodzą na myśl, gdy chodzi o plaże, zgaduję?",
"17364": "<Woda na tej plaży jest... hm, czarna, jednak.>",
"17365": "Substancja nie potwierdza fizycznych charakterystyk wody również.",
"17366": "Czym są te rzeczy pływające tam na zewnątrz?",
"17368": "Larwy próbujące zatopić siebie z powrotem do morza.",
"17369": "Jak możecie wiedzieć, wszystko wyrasta z morza. Dla larw, raz mając swą wypełnioną dawkę życia na lądzie, zaczynają tęsknić za powrotem do miejsca, z którego przyszły.",
"17370": "A to są niecierpliwi, próbujący przyśpieszyć swój powrót...",
"17371": "No, z trochę szczęścia, możecie wciąż znaleźć taką z oddechem trzymającym się nitki.",
"17372": "Nie ma jednak sposobu, by powiedzieć, czy larwa jest wmywana na brzeg czy niesiona z powrotem w dal....",
"17373": "... bo one pochodzą od czegoś, co jest nawet starszym niż Grand Magasin.",
"17374": "No, tamta—it jeszcze się wierci.",
"17375": "<Czy to jest... Shore?>",
"17376": "No. Znaleźliście osiadłą na plaży.",
"17377": "Nie myślałem, że jakakolwiek wciąż ma oddech do stracenia. Biedactwo.",
"17378": "Trzymajcie czujność. Shore czka wygłodzonymi mieszkańcami, którzy rozdarliby siebie wzajemnie za tamten złow.",
"17379": "No wtedy... który śmierdzący ryb weźmie dziś haczyk...?",
"17380": "Podeszliśmy do larwy, na którą wskazało Pwie. Ona łapała jeden cienki, rozpaczliwy oddech za drugim.",
"17381": "Zlokalizowaliśmy ją rozważnie prędzej niż oczekiwano.",
"17382": "Sous Chef nie przesadzała. Kilka minut później i ta dołączyłaby do reszty kołyszącej się tam na wodzie. To znaczy, wygląda ledwie żywa...",
"17383": "<Tak... Wygląda, że jedzie na oparach.>",
"17384": "Jej zakres poruszania się zmalał wyraźnie od ostatniego razu, gdy ją widzieliśmy.",
"17385": "Myślę, że ona cierpi.",
"17386": "Jak ja ostatnim razem.",
"17387": "<... Pwie naprawdę wie, jak obciążać winą, nie mając tego na myśli...> ",
"17388": "Nie chcę oglądać rzeczy cierpiących.",
"17389": "Wtedy... weźmiemy ją od ciebie...",
"17390": "Chwila później i stałaby się jednym z morzem, słyszycie? Byliście prędsi niż myślałam, słyszycie?",
"17391": "Teraz Boucher ugotuje ją do perfekcji jak rzekłam, słyszycie?",
"17392": "Uh, co za zator, słyszycie?",
"17393": "Uh, Pwie... Nie puścisz jej?",
"17394": "Co stanie się z nią, jeśli puszczę?",
"17395": "Zdaje się, larwa przejdzie formę kulinarnego przetwarzania.",
"17396": "Nie wiem, co „przetwarzanie” znaczy. Po prostu nie chcę, by cierpiała.",
"17397": "No to niezręcznie... Czuję się jak odbieranie lalki dziecku, tyle że żywej...",
"17398": "Pwie uścisnęło larwę w swoich dwóch malutkich dłoniach, przyciskając ją ochronnie do swojej piersi.",
"17399": "Meursault opuścił się na jedno kolano, aż on i Pwie spoglądali bezpośrednio w oczy jedno drugiego.",
"17400": "Nie kłamię.",
"17401": "Więc powiem ci to:",
"17402": "Nic złego nie stanie się jej.",
"17403": "... Skrzywdziłeś mnie przedtem. Nie skrzywdzisz jej też?",
"17405": "Dopiero po zapewnieniu Meursaulta, Pwie poluzowało uścisk i starannie złożyło larwę w dłonie Meursaulta.",
"17406": "Wybraliście się po nią na żer czy coś? Co was tak długo?",
"17407": "Był mały rozlew, ale Sous Chef zajęła się nim skrzypiąco-czysto, słyszycie?",
"17408": "Przyprowadź ją tu. Przygotuję ją.",
"17409": "... Ta rzecz musi być całkiem składnikiem, z tego jak ludzie oszaleli za nią na Targu Rybnym... Dzięki, że pozwoliliście nam ją mieć, kolego.",
"17410": "Wielu błędnie rozumie, że kokony są ulubionym składnikiem nas kucharzy, lecz prawdziwy praktyk naszego powołania nie polega na kokonach. Kokony mogą naśladować każdy wyobrażalny smak... lecz to wszystko. Jedynie oszukują język, by wierzył, że smak jest prawdziwy.",
"17411": "Znużyło mnie jedzenie kłamstwa. Oto co uczynię: wezmę najlepszy, najprawdziwszy składnik i zrobię z niego najlepsze, najprawdziwsze danie.",
"17412": "No dobrze, wtedy... Do dzieła.",
"17413": "Karmazynowy parawan spadł na miejsce, zostawiając jedynie sylwetkę Boucher falującą za piecowo-jasną kurtyną płomienia.",
"17414": "Ogień zaryczał wyżej. W nim, sylwetka szarpnęła i skręciła z taką przemocą, że cały parawan zadrżał.",
"17415": "... Hej, mistrzunio. Gapienie się tylko sprawi, że bardziej się martwisz. Czemu nie odejdziemy i nie rzucimy oka na fontannę na minutę?",
"17416": "Wszystko okej. Chcę dalej oglądać. Poza tym...",
"17417": "Jeśli on jej nie krzywdzi, wtedy ja <i>wiem</i>, że nie jest w bólu. Nie ważne jak to wygląda.",
"17418": "Kuchnia jest podana. Weźcie ją.",
"17419": "Koniec interesów tutaj, tak? No to spadajcie. Mam robotę.",
"17420": "Nie pozwolę obcym choć jednego kęsa Rozmyślań Zdobyczy, słyszycie? *slurp*",
"17421": "Co za płaczliwa szkoda. Nie że ja chciałem kęs na początku...",
"17422": "Wrigglewrigglewrigglewrigglewrigglewriggle... Tak porusza się.",
"17423": "„Wriggly” powinno być odpowiednią kompresją. Powtarzanie „wriggle” sześć razy z rzędu jest nieefektywne.",
"17424": "„Wriggley”. Ładne.",
"17425": "... I tak właśnie, zyskaliśmy nowego towarzysza imieniem Wriggley.",
"17426": "Był, trzeba przyznać, bezmówionym owadem skorym wrzeszczeć niezrozumiale co jakiś czas, ale...",
"17427": "Pwie ma swoje serce na właściwym miejscu, opiekując się tak małą rzeczą jak robak, nawet... Tak, dzieciak wyrośnie na coś specjalnego.",
"17428": "Gregor wyglądał od haczyków zadowolony z tego wniosku... z powodów znanych jedynie jemu.",
"17429": "... Ona jest mniejsza teraz. Jej kształt się zmienił.",
"17430": "W miejscu larwy, świeżo uformowany kokon wiercił się i pulsował.",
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
print(f"parts_115.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
