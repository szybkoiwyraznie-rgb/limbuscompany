# -*- coding: utf-8 -*-
# fala4 parts_113: RPGSystem 135 seq (17011–17150) — Kromer żegna (Giant, „off with
# your head”), refleksje nad Pwie; floor-7-c2: dach Grand Magasin („ma puce” 1:1),
# pokój Matki Meursaulta (płaszcz, Konserwowe Doświadczenia, Naważ Doświadczeń);
# floor-b1-b: mięso (rib eye EN 1:1, Mięsna Soda, Szef Kuchni), bilet/kompas
# („clocking out”), Porterzy Rouge, Skóry z B3.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_113.json"
LO, HI = 17011, 17150

RAW = {
"17011": "Bravo! Czy mogę usłyszeć „komplementy dla kucharza”?",
"17012": "Miejmy nadzieję, że przy naszym następnym spotkaniu dojdziemy w końcu do etapu „obcinania wam głowy”!",
"17013": "Opusciliśmy stół, by wstąpić na szóste piętro, a Kromer żegnała nas machając tak entuzjastycznie jak zawsze.",
"17014": "*hums* No dobrze~ Jesteśmy! Czekaliście <i>taaak</i> cierpliwie.",
"17015": "To tyczy też mnie, btw. Nie macie pojęcia, jak długo trwało czekanie dla mnie. Byłem <i>tak</i> blisko utraty umysłu.",
"17016": "Nie miałem ust, by jeść, ale nawet gdybym mógł, jedzenie było ostatnią rzeczą na moim umyśle.",
"17017": "Meursault, jednakowoż, starannie podniósł swoją łyżeczkę.",
"17018": "Prawdziwa uczta złożona jest na wierzchu złamanego stołu jadalnego. Wygląda na wspinaczną.",
"17019": "Starannie ułożony asortyment dań na stole jadalnym, czekający na swojego pana.",
"17020": "Pwie.",
"17021": "Buffet... <i>Pwie</i> przestało iść naprzód z powodu wspomnień, które dzieliło z nami.",
"17022": "A jednak, zdecydowaliśmy iść dalej, mimo wspomnień dzielonych z Pwie.",
"17023": "Jeśli Meursault miał mówić prawdę, jeśli Meursault nie skłamał Pwie, gdy leżało umierając... zdumiewa mnie, czy Pwie wciąż nie czułoby żadnego żalu nad wyborem zatrzymania się.",
"17024": "... Może Pwie wybrało zatrzymać się nie z powodu wspomnień z nami, lecz...",
"17025": "... oczekiwania, że może zdoła doświadczyć tych wspomnień znowu.",
"17026": "Usiądź, ma puce.",
"17027": "Nie daliście sobie jeszcze szansy odpocząć stopom od wejścia tutaj, co?",
"17028": "Witajcie, ma puce... i obcy, którzy przyszli z Źródła.",
"17029": "Nie musicie już wspinać się tak ciężko—to <i>jest</i> ostatnie piętro Grand Magasin. Innymi słowy... „dach”.",
"17030": "Kącik mojego umysłu zawsze gościł trochę ciekawości dla tego, co Matka robiła w tamtym zimnym pokoju.",
"17031": "Ponieważ ona zawsze ostrzegała mnie, bym nie wchodził, nigdy nie uległem tej ciekawości.",
"17032": "Nigdy nie opuszczam podlewania i regularnie aplikuję Nawóz Doświadczeń. Lecz liście witają i opadają tak czy siak.",
"17033": "Puste Konserwowe Doświadczenia leżą porozrzucane.",
"17034": "Czuję małe poczucie ulgi w tym nieładzie. Nie ma niczego takiego w doświadczeniach zapieczętowanych w tych puszkach.",
"17035": "Nawet z kurtynami odsuniętymi, jedynie słabe promienie światła świecą przez.",
"17036": "Wciąż muszę zamknąć je znowu, zanim Matka wyjdzie.",
"17037": "Ona nie chce ani odłamka światła wpuszczonego do środka.",
"17038": "Płaszcz, który kupiłem Matce z mojej pierwszej wypłaty.",
"17039": "Był identyczny z tym, który zawsze nosiła. Mimo to, mój podarunek uszczęśliwił ją.",
"17040": "... Nie. To była jedynie moja subiektywna percepcja. Ona dała mi jedynie słaby uśmiech. Nigdy nie powiedziała, że uszczęśliwił ją.",
"17041": "Łańcuchy, które trzymały spojrzenie.",
"17042": "Nawet nie zamierzacie wahać się, by mnie uderzyć? To tylko mój awatar, ale... to mnie smuci.",
"17043": "... Przepraszam.",
"17044": "Lecz tamte drzwi... są teraz otwarte. Moje spojrzenie wciąż grawituje ku wąskiej szczelinie.",
"17045": "Co było w tym pokoju, co przynosiło jej komfort?",
"17046": "Czy coś się jej stało?",
"17047": "Moje myśli rosną coraz głośniejsze, lecz ciemny salon wokół mnie pozostaje idealnie nieruchomy. Ani szelestu przeciągu, by zakłócić tamtą ciszę.",
"17048": "Potrzebowałem pewności. Czegoś, co złożyłoby to niepokojenie do snu.",
"17049": "Światło wewnątrz jest boleśnie jasne. Mój brew zaciska się przeciw niemu, a mój widok rozmywa się.",
"17050": "Jedyne, co zdołam wyróżnić, to pusty, jasno oświetlony pokój i słabą sylwetkę Matki.",
"17051": "Małymi kroczkami, moje oczy adaptują się do światła. Nieokreślona sylwetka Matki wchodzi w fokus.\\n",
"17052": "Ona nie porusza się. Nie ma wstawania ani opadania rozmytej formy, którą jest.",
"17053": "Słabe napięcie czmycha na mój grzbiet. Zanim długo, staje się troską, potem strachem, i ostatecznie osiada w niepokojeniu.",
"17054": "Matka była... leżąca na podłodze.",
"17055": "Ona nie jadła z żadnego Konserwowego Doświadczenia, ani nie modliła się do niczego...",
"17056": "Przez cały ten czas, ona pozostawała idealnie nieruchoma w tym jasnym pokoju,",
"17058": "<i>AAAAAHHHHH!</i>",
"17059": "wpatrując się w drzwi przez cały ten czas.",
"17060": "Tego dnia, zauważyłem, że drzwi do pokoju Matki zostały pozostawione lekko uchylone.",
"17061": "Dosięgnęliście tak daleko, a teraz próbujecie uciekać?",
"17062": "To na próżno, ma puce. Wiecie o tym.",
"17063": "... Czy to twój pomysł na żart? Przesadzone żarty nigdy nie są takie smieszne, wiesz. Czemu nie przestaniesz szaleć i nie usiądziesz?",
"17064": "Zstępujący eskalator. Bez sensu brać ten—on po prostu zatrzyma się w losowym punkcie i nie przepuści nas.",
"17066": "*gulp* *gulp* *glhhrrrk*",
"17068": "Zasada 5 godzin, stary... To wciąż jedzenie... Kto znalazł, ten zatrzymał...",
"17069": "*glhhrrrk* *glhhrrrk*",
"17070": "Wysuszony klocek mięsa, bliższy suszonej wołowiny niż czegokolwiek innego.",
"17071": "Kawałek rib eye, marmurkowa kwitnąca jak kwiat... dosłownie.",
"17072": "To, co tam kwitnie, jest zgnilizna. Czy to w ogóle jadalne?",
"17073": "„Zdrowy rozsądek” z zewnątrz domu towarowego nie stosuje się tutaj. Tamten kawałek mięsa to jedynie kolejna sztuka odzieży tutaj, i rozważając, że Pwie jest produktem Grand Magasin... jest nieprawdopodobne, by sprawiła jakiekolwiek problemy.",
"17074": "Mam dosyć. Nie chcę jeść więcej.",
"17075": "*sigh* No dobrze, zgaduję, że macie rację. Nie ma reguły mówiącej, że Pwie powinno jeść te same rzeczy, co my, ale...",
"17076": "Przez moment, Gregor dał rozdarty spojrzenie w stronę zepsutego kawałka mięsa... wtedy odwrócił się.",
"17077": "Czy mogę to zjeść?",
"17078": "Nie ma mowy, dzieciaku.",
"17079": "Czemu? Czemu nie?",
"17080": "No, to znaczy... po prostu na to spójrzcie, jest zepsute. Dobędą się wam burzenia.",
"17081": "... Nie możemy jeść tego, co zepsute? Burzenia... złe?",
"17082": "Oh, uh... No, to...",
"17083": "... Możesz to zjeść.",
"17084": "Z pozwoleniem Meursaulta, Pwie odgryza wielki kęs z mięsa.",
"17085": "Z-zaraz! Przyjmuję, że to nie jest najbardziej normalne miejsce, Meursault, ale nie możesz po prostu mówić temu dzieciakowi, by zjadło zepsuty kawałek—",
"17086": "Jego sok zamarzł i zrobił się niebieski. To <i>jest</i> sok mięsny, prawda...?",
"17087": "Drzwi są zablokowane. Przyłożenie ucha do nich ujawnia plejadę hałasów zza nich—głosy, kroki, i więcej.",
"17088": "Co oni wszyscy robią tam w środku? Wszyscy skuleni w gromadę...",
"17089": "<Skuleni w gromadę...? Kto?>",
"17090": "Kierownik pyta, czy możecie przejrzeć przez zablokowane drzwi.",
"17091": "Zablokowane drzwi...? One jednak nie są zablokowane...",
"17092": "Prawdopodobne jest, że my i Pwie patrzymy na różne rzeczy.",
"17093": "Pwie lewitowało przed drzwiami przez chwilę, wtedy jego ciekawość zdaje się nasycona—lub po prostu wyblakła—odwróciło się i zaczęło rozglądać gdzie indziej.",
"17094": "Kilku mieszkańców ma swoje głowy zanurzone w fontannie.",
"17095": "Oni łuskają sodę z twarzami zanurzonymi, aż po brzeg utopienia. Niektórzy zatrzymali się już całkowicie.",
"17096": "Mięsna Soda jest gotowa. Wątpię, czy zdołałbym zmusić się, by spróbować, nawet gdybym był podmiotem Symbolicznego, który mógłby interagować z nią lepiej niż Meursault.",
"17097": "Nienagannie biały stół. Rozmaite kawałki mięsa i skór leżą ułożone na nim.",
"17098": "... Ja robię te ławy, a i tak nikt na nich nie siada.",
"17099": "Poza Szef Kuchni—nie, to, co ona robi, nawet się nie liczy jako gotowanie.",
"17100": "Wolałbym nieporównanie rozmieścić ten cały interes na kawałki. Tak, to o wiele słodsze dla moich uszu.",
"17101": "On mamrotuje do siebie, gdy opuszcza tasak na bryłę po bryle mięsa. ... Prawdopodobnie nie najlepszy czas, by z nim gadać.",
"17102": "Bilet złożony jest na wierzchu rysunku drabiny.",
"17103": "[Bilet sam nie może was zawieźć nigdzie.]",
"17104": "[To jedynie przyrzeczenie przywiezienia was gdzieś.]",
"17105": "[Tak więc ci, którzy znają swoje destynacje, przybijają drabinę na gwoźdź jako bilet.]",
"17106": "<Kogo podejrzewacie, że zostawił to tutaj?>",
"17107": "Może obcy zmagający z użyciem eskalatora... nie, to nie zdaje się bardzo prawdopodobne. To najprawdopodobniej nic więcej niż psota Olbrzyma.",
"17108": "<Mówisz, ludzie jak Jeanne... albo Kapelan... zostawili to tutaj?>",
"17109": "... Albo Matka. Albo jeden z poprzedników obecnych Olbrzymów, być może.",
"17110": "Kompas złożony jest na wierzchu rysunku drabiny.",
"17111": "<... Czy to tylko ja, czy to zabrzmiało dokładnie jak to, co powiedziałby Bamboo-hatted Kim?>",
"17112": "Każdy chce wracać do domu, ale wciąż muszą to trzymać w sobie i wychodzić z domu...",
"17113": "Gdy Meursault kontynuował odpowiadanie na strumień pytań Pwie o „dom”, Faust cicho podeszła do mnie z boku.",
"17114": "... Jest coś o „wracaniu do domu”. Choć notatka mogła być napisana z punktu widzenia Olbrzyma... może ona też impliciować, że istnieje, w rzeczywistości, droga wyjścia stąd.",
"17115": "<... Oby tak było. Tym razem, my się uda.>",
"17116": "[Jestem dość rad kompasom. On przestrzega absolutnej reguły kierunków kardynalnych—północ, wschód, południe, i zachód... Pięknie.]",
"17117": "[Można gościć pewne wątpliwości w swoich sercach, tak: czy te reguły są „właściwymi” regułami? Czy kompas działa według reguł? ... Zaiste, wszystkie ważne troski.]",
"17118": "[Ale punktem kompasu jest prowadzić was, gdy jesteście zgubieni. Łapacie o co chodzi.]",
"17119": "[Wszystko okej? Bardzo dobrze. Ja będę teraz wybijający kartę.]",
"17120": "Co to „wybijanie karty”?",
"17121": "To znaczy owinąć dzień roboty i wrócić do domu.",
"17122": "... Trzeba wychodzić z domu do roboty?",
"17123": "No... niektóre roboty mogą być zrobione z domu. Ale dla większości ludzi „robota” znaczy wychodzenie z domu.",
"17124": "Wtedy... myślę, że robota trochę ssie.",
"17125": "Drzwi otwierają się na pustą przestrzeń utopioną w ciemności.",
"17126": "Ostatnim razem, wejście w te drzwi zawiozło nas do Źródła.",
"17127": "... Tak ciemno. Nie wchodźcie tam.",
"17128": "100% zgoda.",
"17129": "Uh... Nie będziemy tam wchodzić, co, Szefie kolego?",
"17130": "Rozważając, co stało się, gdy próbowaliśmy tego wejścia przed Liquidacją... to byłoby zdrowym rozsądkiem nie próbować znowu.",
"17131": "Ale Grand Magasin tym razem zmieniło się w niektóre znaczące sposoby od naszej ostatniej wizyty.",
"17132": "Poza tym... nie miało wielkiego sensu robić wyroków na bazie „zdrowego rozsądku” tutaj.",
"17133": "Może... będzie to inne tym razem?",
"17134": "Starannie złożone sterty tkanin, najprawdopodobniej tkane z B2F, są tu w stosach.",
"17135": "Te będą pewnie leżeć tu na dole, dopóki... Porterzy zaniosą je na górę, gdy wystarczająco wiele pór minie.",
"17136": "Wydają się zajęte układaniem tkaniny.",
"17138": "Oh. Przynieśliście rzecz najcenniejszą istotnie.",
"17139": "Niech wasz zstęp będzie bez kłopotów, Obcy.",
"17141": "Powinno się było przyprowadzić drugą parę rąk...",
"17142": "Kto wy, u diabła, jesteście?",
"17143": "<Czy czekacie tu na coś?>",
"17144": "Jesteśmy ciekawi, na co wy tu czekacie.",
"17145": "Trzeba zdjąć Skóry z B3 i zawlec je z powrotem. Nie wiem czemu, ale dostawy nie przychodzą ostatnio—",
"17146": "...! Zaraz. Ssz... Słyszę Głos znowu!",
"17147": "Porter Rouge przepchnął się obok nas, przytknął się do ściany i rozszedł w rozkoszny uśmiech.",
"17148": "Oni są przytknięci do ściany z rozkosznym uśmiechem.",
"17149": "Wysuszony klocek mięsa. Oddaje zimny, rybi odor.",
"17150": "Dom przypominający zwyczajną prywatną rezydencję. Nikt nie odpowiada, gdy pukamy.",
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
print(f"parts_113.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
