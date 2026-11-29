# -*- coding: utf-8 -*-
# fala4 parts_90: RPGSystem 136 seq (13791-13930) — floor-2-b: głos #515aee (Dante tylko słyszy),
# remont Luxury Hall = budowa Kołyski (Cradle canon), Rouge uczta na Noirach, Kołyska-kokon,
# karmienie ciałem, nożyczki Alterationist, Konserwowe Widowisko (ma puce, 78 razy), narodziny
# dziecka, Dying Noir EN 1:1, Dyrektorka Marki, Heathcliff vs dzieciak (babble EN 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_90.json"
LO, HI = 13791, 13930

RAW = {
"13791": "<color=#515aee>Osaczony przez... spojrzenie mnóstwa...</color>",
"13792": "<color=#515aee>By twój los... nie zginął...</color>",
"13793": "<…!?>",
"13794": "... Czy coś zaistniało?",
"13795": "<Muszę być jedynym, kto słyszy ten głos.>",
"13796": "<color=#515aee>Zbyt wiele zdradzić... ryzyko... dekonspiracji...</color>",
"13797": "<color=#515aee>Wtedy... nie można być... wolnym od... słońca...</color>",
"13798": "<... No, po prostu miałem takie mniemanie, że raczej nie wpuścią nas do środka.>",
"13799": "No? Uczciwie, stary. Chyba nawet z daleka nie wyglądali na powitalnych.",
"13800": "... Co tu się dzieje?",
"13801": "Uczta się Noirami. Choć to niewiele zahamuje nasz głód...",
"13802": "Prosimy wrócić, gdy prace budowlane zostaną ukończone. Już wkrótce zobaczycie to miejsce odrodzone w stanie o wiele wspanialszego piękna!",
"13803": "(Nuci miłą melodię, zdaje się zadowolona z siebie.)",
"13804": "... Byłoby roztropnie odwiedzić Luxury Hall ponownie, gdy ich „projekt <i>remontu</i>” zostanie ukończony.",
"13805": "... Hę. Skąd wiedziałeś, że nie wpuścią nas do środka, Zegarze?",
"13806": "<Oh, to...>",
"13808": "Remont wnętrz Luxury Hall trwa, jak widzicie.",
"13809": "Prosimy uważać na stopnie.",
"13810": "Ah, przepraszam za hałas. Ten remont to niemały projekt budowlany.",
"13811": "... „Remont”, co?",
"13812": "Mój stary szef mawiał „chwytajcie narzędzia, chłopaki! Idziemy <i>remontować</i> całkiem pokaźną gromadę ryjów!” ile razy ruszaliśmy na inne syndykaty.",
"13813": "O to ci chodzi, lasko?",
"13814": "Niezupełnie, nie; to bardzo szczególna przeróbka, niepodobna do żadnej wcześniejszej—więcej niż tylko wymiana kilku niemodnych ekspozycji. Tym razem projektem jest budowa Kołyski... w oczekiwaniu na nadejście kogoś bardzo ważnego.",
"13815": "Teraz rozumiem. To wtedy Rouge zaatakowały Noirów, przejmując kontrolę nad Luxury Hall.",
"13816": "No to... co oni tam jedzą? Jakaś uczta kanibalistyczna?",
"13817": "Podnieście najpierw Poziom Prestiżu i pukajcie ponownie. Wtedy, być może, rozważymy wasze kwalifikacje.",
"13818": "Ha! To bułka z masłem, lasko! No patrz, to żaden problem dosięgnąć mojego łok—",
"13819": "—oooaagh! Matko, gdzie ja jestem!?",
"13820": "Wygląda na to, że odkryłeś środek przemieszczania się między piętrami, Dante.",
"13821": "*kaszlnie* No to co robimy?",
"13822": "<Cóż... nie wiem. Skoro nie możemy wejść na drugie piętro wprost...>",
"13823": "<... z powrotem do toalety, wy dwoje... chyba?>",
"13824": "Ej, skąd to wiesz, skoro nie próbowaliście? Nie poddawajcie się tak z góry.",
"13825": "Heathcliff, to, co powiedział Dante, to mniej rozpacz, a raczej—",
"13826": "No, nieważne. Przynajmniej zobaczmy, co tu się dzieje.",
"13827": "Ściana z ciała i kości blokuje drogę. Na podłodze za ścianą leżą rozciągnięte zwłoki martwych Noirów.",
"13828": "Nie możemy jeszcze pójść w tym kierunku, Kierowniku.",
"13829": "Aaah... W końcu...",
"13830": "Proszę... resztę... w wasze ręce...",
"13831": "Dying Noir",
"13832": "... Powinniśmy byli... być lepiej przygotowani do naszego szturmu...",
"13833": "Gdyby tylko... gdyby tylko mogliśmy... szybciej rozgłosić wieści... Nie było czasu... na zebranie się...",
"13834": "Szlag... Niech to szlag...! Nie możemy pozwolić, by Rouge wzięły halę... One—one...",
"13835": "<... Wejdźmy do Kołyski.>",
"13836": "Ten kawał ciała... Ma podobny posmak do tej rzeczy-kokonu-jaja, co nie?",
"13837": "Patrzcie, to jest gęba, co? Chyba trzeba będzie nakarmić tym to jajo.",
"13838": "Hipoteza niesie zasługę. Faust popiera ten tok działania.",
"13839": "Kierowniku, kawał ciała emituje rytm pokrewny tętnu, odkąd pierwsi weszliśmy na to piętro.",
"13840": "<Czy nie robił się silniejszy, im bliżej Kołyski?>",
"13841": "Tak. Zdaje się to być stopniowo narastające zjawisko rezonansu jakiegoś rodzaju.",
"13842": "No szybciej, czemu tak ostrożnie?",
"13843": "<color=#ebcaa2>To ten. Był tak niskobudżetowy, że nie stać ich było na choćby jednego zawodowego aktora na scenie, a amatorzy, których wynajęto, przynieśli przewidywalnie jedne z najbardziej niezręcznych występów, jakie widziałam. Było to, wedle wszelkich relacji, okropne Konserwowe Widowisko.</color>",
"13844": "<color=#ebcaa2>Ale... dziwnie, poczułam się pocieszona, gdy doświadczałam tamtego widowiska.</color>",
"13845": "<color=#ebcaa2>Nikt nie rozumiał, czemu bym coś takiego czyniła... tylko ty, ma puce.</color>",
"13846": "<color=#ebcaa2>Ty mnie <i>rozumiesz</i>.</color>",
"13847": "Wykonano czyste cięcie za pomocą nożyczek z Alterationist.",
"13848": "<color=#ebcaa2>Naprawdę chcesz zobaczyć, dokąd to zmierza, co? Chyba to jeden ze sposobów na zabicie czasu. Nieważne; którąkolwiek opcję ostatecznie obierzesz, będziemy mieli stały dopływ Ciasta Doświadczeń.</color>",
"13849": "<... Chyba nie zbytnio się cieszy, że wybieramy inaczej.>",
"13850": "... „Chyba nie zbytnio się cieszy, że wybieramy inaczej”, oznajmił Kierownik.",
"13851": "<color=#ebcaa2>Cóż... sama sobie to zadaję.</color>",
"13852": "<color=#ebcaa2>Nie wiem, czy pamiętasz—właściwie o czym ja—oczywiście, że pamiętasz—ale często powtarzałam Konserwowe Widowisko w kółko. Raz obejrzałam to samo Konserwowe Widowisko ponad 78 razy.</color>",
"13853": "<color=#ebcaa2>Te same ruchy, identyczne kwestie, przewidywalne miny wchodzące w momentach, z którymi zrosłam się już czule... i ten sam finał, oglądany przeze mnie tuzin razy, po którym szła kurtyna tak znajoma, że czuła się jak dom. Wszystko to kołysało moje serce. Tak bardzo, że, gdy aktor nieuchronnie po raz nth zapominał swojej kwestii, miałam wrażenie, że muszę pędzić na scenę i odczytać ją za niego.</color>",
"13854": "... Wiem, o którym widowisku mówisz. Przepełnionym rażącymi niespójnościami w każdym aspekcie; jego motyw przewodni i intencja autorska były równie niezgłębne jak jego nonsensowna fabuła.",
"13855": "Z miejsca, gdzie zniknął Głos,",
"13856": "z rozciętej Kołyski... wylazło coś... w formie dziecka.",
"13857": "Hej, mała—",
"13859": "Oh, diablik. Hej, macie coś ostrego?! Trzeba pomóc, mała traci siły!",
"13861": "Być może zdołamy użyć pary nożyczek zdobytych w sklepie Alterationist.",
"13862": "<Oh, racja. Spróbujmy go przeciąć.>",
"13863": "Prawie wyglądało, jakby... oddychał.",
"13864": "Meursault wsunął kawał ciała do kokonu. Ten nagle szarpnął się żywy, kiwając się, jakby czekał na jego otrzymanie.",
"13865": "Wygląda na to, że błona... zrobiła się cieńsza.",
"13866": "<Coś szamocze się tam dziko... Czy próbuje się wykluć?>",
"13867": "Mm... choć przebiła już niewielki fragment błony, wyłonienie się zdaje się w tej chwili wysoce nieprawdopodobne.",
"13868": "Zaraz, nie pomagajcie jej—niech natura działa. Słyszałem, że dzieciaki muszą same sobie radzić—",
"13869": "Ledwo Heathcliff zasugerował, by zostawić ją samej sobie, ruch wewnątrz kokonu zaczął powoli cichnąć.",
"13870": "<No to... ee... tak zrobimy?>",
"13871": "Przyjęto, Kierowniku.",
"13872": "Ugh, miejmy nadzieję, że to nie obudzi tam czegoś przeraźliwego...",
"13873": "Kołyska drży. Przezroczyste naczynia krwionośne, rozchodzące się jak korzenie wąsów rośliny, drżą nieregularnym kołysaniem.",
"13874": "Ee?",
"13875": "To ostatni losowy kawał ciała, jaki podniesiesz z ziemi! Daj!",
"13876": "Ueh... Uu...",
"13877": "<Um, chyba próbują... zjeść?>",
"13878": "O-hej, przestań! Puść, mała! To obrzydliwe, słyszałaś? Obrzydliwe!",
"13879": "Dzieciaku... nie pojmuję ani słowa z tego, co gadasz.",
"13880": "Euh... Uu...",
"13881": "Choć dziecko w gruncie rzeczy nie mówiło, ich gesty i prośba wypowiedziana milcząco dały mi mgliste pojęcie, czego pragną.",
"13882": "Uu-ah.",
"13883": "Dziecko podniosło kawał Kołyski, który wcześniej odcięliśmy, uniosło go do wysokości oczu...",
"13884": "Co... co oni robią? Próbują zrobić z tego broń?",
"13885": "Być może przyciąga ich jedynie obserwacja, iskrą ciekawości.",
"13887": "... i otworzyli usta. Były niepokojąco szerokie.",
"13888": "Dziecko rzuciło na nas spojrzenie przypominające ostróżne skanowanie. Po czym ostrożnie się podniosło, człapało do Dyrektorki Marki i położyło dłoń na jej ciele.",
"13889": "Ah... Śpiąca się przebudziła.",
"13890": "…!?",
"13891": "My Rouge daliśmy z siebie wszystko... w oczekiwaniu na twój nadejście. I ofiarujemy tobie... to, co jest... i to, co będzie...",
"13892": "Zabierzcie ich do Restauracji na piątym piętrze, obcy.",
"13893": "By przemówić prawdziwym Głosem... dojrzeć... noworodek musi dotrzeć... na tamto piętro...",
"13894": "Prosimy... dla... nas wszystkich...",
"13895": "Wygląda na to, że wypuściła swój ostatni oddech.",
"13896": "Dyrektorka Marki przemówiła, otwierając oczy ze snu podobnego do śmierci. Dziecko odskoczyło od niej, tak jak wcześniej od nas.",
"13897": "Zdáło się, że nie tylko my byliśmy tym, czego dziecko się bało; kurczyło się przed każdym i przed wszystkim.",
"13898": "Wielu wyczekiwało... twego nadejścia...",
"13899": "Uuu...?",
"13900": "Ubłagać dzieciaka? Oto coś, czego wy, gatunku, zdaje się, nie pojmujecie: jeśli chcecie, by uparte dzieciaki jak on poszły za wami, ubłaganie nic nie da.",
"13901": "Czy możesz mówić... z własnych doświadczeń z lat młodości?",
"13902": "<Ryzykując, założę, że „upartym dzieciakiem” byłeś ty sam.>",
"13903": "Zamknijcie się, oboje. Chodzi o to, że trzeba dać im lekcję, że nie da się narzekaniem przedrzeć przez świat i wiecznie mieć wszystko po swojemu. Mówię: udajmy, że zostawiamy dzieciaka, a on zrozumie, że ma iść z nami.",
"13904": "Bez Ryōshū nikt z obecnych nie miał większego doświadczenia w wychowaniu dzieci. Więc...",
"13905": "... nie pozostawało nam nic innego, jak zatrzymać wątpliwości i potencjalne kłótnie za zębami i pozwolić Heathcliffowi spróbować przekonać to dziecko, by szło z nami.",
"13906": "Oczy Heathcliffa zrobiły się szerokie z bezradnego zdumienia. Prychał gniewnie, miotając spojrzenia między nami a dzieckiem.",
"13907": "No dobrze, niech będzie. Nieważne. No to co robimy? Znajdziemy cukierki, by zwabić dzieciaka, by szedł z nami?",
"13908": "<Obiecaliśmy zaopiekować się dzieckiem, więc... nie wiem nic o zwabianiu cukierkami, ale będziemy musieli zrobić <i>coś</i>, by je ubłagać, by poszło za nami z własnej woli.>",
"13909": "Nuhhh!!! Nnhhh!!!",
"13910": "No to słuchaj, dzieciak. Zaraz wychodzimy. Zostań albo idź z nami—rób, co chcesz, mnie to wali. Naprawdę wychodzimy!",
"13911": "Aah.. eh...?",
"13912": "Heathcliff szarpnął obcięty kawał błony prosto z ręki dziecka.",
"13913": "Co— *wzdycha*",
"13914": "Uunnnhh!!!",
"13915": "<Chyba rozgniewałeś dzieciaka. I jakoś przy okazji nastraszyłeś.>",
"13916": "<Wątpię, by pójdzie za nami tak...>",
"13917": "Być może przyczynę alarmu można wyśledzić bezpośrednio w kradzieży „podwieczorku” dziecka przez Heathcliffa.",
"13918": "A co miałem robić, patrzeć, jak dzieciak gjada wielki kęs z tego kawała surowego ciała? No, mówcie, że mam rację?",
"13919": "Nnnnnuh...!",
"13920": "Wooow. Serio, stary? To nie tak, jakbym <i>chciał</i> cię wziąć ze sobą.",
"13921": "<... Heathcliff, czemu kłócisz się z dzieciakiem, co to nawet nie mówi...?>",
"13922": "Takie zachowanie jest znakiem niedojrzałości manifestowanej w dorosłości.",
"13923": "Heathcliff ostro zawrócił i wywalił się z Kołyski, ku widocznemu zdziwieniu dziecka. Dziecko zwróciło się ku nam—choć nie widziałem jego oczu, to był bez cienia wątpliwości wyraz zdezorientowanego osłupienia.",
"13924": "Na zewnątrz Kołyski było ciemno, prócz kilku promieni słońca, co się przez nią przedzierały. Z miejsca, gdzie staliśmy, wyglądało naprawdę, jakby Heathcliff porzucił nas na dobre.",
"13925": "Na co wy, gatunek, czekacie? W nogi!",
"13926": "Uu...",
"13927": "Unnnhhh...!",
"13928": "Hej! Wychodzimy, dzieciaku! Nie igram sobie! Płacz i rób awanturę, ile chcesz, nie wrócę!",
"13929": "Dziecko przez chwilę bełkotało przestraszone, jakby bało się pełznącego mroku...",
"13930": "Uu... Nnuhhh...!",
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
print(f"parts_90.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
