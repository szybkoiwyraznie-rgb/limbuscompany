# -*- coding: utf-8 -*-
# fala4 parts_82: RPGSystem 95 seq (12735-12833) — common a1c10p2 (odsłonięte wersje
# notatek o drzewie/Sephirocie/Cogito; „Seed of Light Draft"→Nasienie Światła,
# Cogito EN 1:1, Suicide Vending Machine EN 1:1) + floor-1-b (toaleta, kobieta
# podobna do Demiana, klienci vs szaber; przewinięcie czasu).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_82.json"
LO, HI = 12735, 12833

RAW = {
"12735": "W polu widzenia pojawia się płonąca głowa zegara. Niczym nie różni się od zwykłej, ale... czemu wydaje się osobliwie obca?",
"12736": "W porządku, chciałeś tego, Clock.",
"12737": "Heathcliff zamachnął się kijem z całych sił, lecz został odrzucony do tyłu, jakby coś go odepchnęło.",
"12738": "Hmm. Zdaje się, że nie da się tego przebić środkami fizycznymi, Kierowniku Wykonawczy.",
"12740": "<Heathcliff... Myślę, że ona mówi do ciebie.>",
"12741": "<... Wszystko w porządku. Próba nic nie kosztuje. Rozbij to.>",
"12742": "Drzwi toalety są zamknięte. Skoro nie da się ich nawet wyważyć, nie ma powodu się nimi zaprzątać.",
"12743": "Tędy nie przejść.",
"12744": "Stoją przy wejściu i nie chcą drgnąć, z dala od wszystkich innych. Chyba po prostu zdenerwowani z powodu tłoku w toalecie.",
"12746": "Wychodzimy... już teraz?",
"12747": "Stosy tkanin leżą powalone pod wszelkimi kątami. Dokąd miały być zaniesione?",
"12748": "Brak reakcji.",
"12749": "Zgniła larwa. Tego nie da się raczej użyć jako składnika potrawy.",
"12750": "Może drzewo to tylko jeden ze sposobów jej przedstawienia. Umysł może być zbyt niestabilny, by w ogóle posiadać ustaloną strukturę.",
"12751": "A jednak ludzkie formy, które widziałem, jak Skrzydła kształtują w całym Mieście, znów i znów zbiegają się ku strukturze drzewa.",
"12752": "Sam plan N Corp.'s Sisyphe System już na to wskazuje, czyż nie?",
"12753": "Kiedyś dziecko zstąpiło z gwiazdy i spadło jak woda.",
"12754": "Woda, która nadaje umysłowi postać materialną. Cogito.",
"12755": "Eksperymenty przeprowadzone z użyciem Cogito dały mi pewność:",
"12756": "A porządek, w jakim drzewo się wznosi, niesie znaczenie.",
"12757": "ta metoda jest warta podjęcia, jeśli umysł da się ustabilizować w model drzewny i zinterpretować przez niego.",
"12758": "Bierzemy zwykłe drgania dźwiękowe, pozbawione znaczenia, i zamykamy je w formie języka — i przez to się komunikujemy.\n",
"12759": "Cogito przyciąga podobne do podobnych, przybierając formę, która budzi najmniejszą niechęć.",
"12760": "Materialne ciało człowieka i jego struktura zbudowane są według projektu wpisanego w same nasze geny.",
"12761": "Może Cogito powinno było przybrać formę światła, nie wody.",
"12762": "Gdybyś miał się ponownie narodzić, w kogo albo w co chciałbyś się wcielić?",
"12763": "Zostawiam to tu—„Projekt: Szkic Nasienia Światła”. Jedyna droga.",
"12764": "Powinieneś być zdolny to znieść.",
"12765": "Dlatego... powierzam ci to.",
"12766": "Dla mojej ukochanej młodszej,\n- Carmen.",
"12767": "Chyba... wciąż chciałabym być kimś o pięknym głosie.",
"12768": "Żeby wszyscy przywiązywali większą uwagę do tego, co mówię.",
"12769": "Człowieczeństwo wzięło początek z wody, a woda krąży w ludzkim ciele. Może właśnie dlatego...",
"12770": "Gwiazda, o którą prosiłem, została już nieodwracalnie utwierdzona w formie wody.",
"12771": "Tak długo, jak będę kontynuować myślenie, Cogito zmaterializuje to, czego pragnę.",
"12772": "To znaczy: jeśli zdołam przeżyć... jeśli Cogito, które stworzę, zdoła działać tak, jak działają gwiazdy...",
"12773": "To wciąż jest droga. Droga, by uleczyć wszystkich.",
"12774": "Ta praca jest tego warta. Może dlatego nigdy nie prosiłeś mnie o wyjaśnienia.",
"12775": "Prawda, Ayin...?",
"12776": "Zmierzona tym schematem psychoterapia to nie więcej niż prymitywny zastępczy opatrunek.",
"12777": "Jeśli tak, może uda się uleczyć nie tylko N Corp., gdzie przyszedłem na świat, ale też straszliwe cierpienie, które ogarnęło samo Miasto.",
"12778": "Może uda się uleczyć mieszkańców Miasta dotkniętych chorobą, która nie pozwala im wiedzieć, kim są, w ich drodze ku śmierci.",
"12779": "Kształt tego drzewa to tylko wynik zestawienia moich eklektycznych odkryć; nie narzuciłem tej formy.",
"12780": "Tak jak ciało człowieka ma anatomiczny diagram, drzewo to jest diagramem ludzkiego umysłu.",
"12781": "Bez względu na sposób zaistnienia, w momencie, gdy coś zyskuje materialną egzystencję, bez wyjątku przypisywana jest mu struktura.",
"12782": "Uznałem, że można to uważać za los człowieka.",
"12783": "To nie jest los w sensie narracyjnym. Nie ma w nim nic metafizycznego ani wielkiego—nic bardziej skomplikowanego niż sekwencja genetyczna.",
"12784": "Komórki ryby mogą różnicować się we wszystkie rodzaje form, lecz ostatecznie ryba nie może opuścić wody. Gdy ryba porzuci swoje wodne istnienie, nie jest już klasyfikowana jako „ryba”.",
"12785": "Taka struktura obserwowana jest także u ludzi. Równoważny los.",
"12786": "A na skutek jakiegoś zbiegu okoliczności struktura ta przybrała kształt drzewa.",
"12787": "Drzewo to nosi nazwę Sephirot.",
"12788": "Jak śmiecie... kwestionować karę wyznaczoną wam, wy, którzy zgrzeszyliście?",
"12789": "Czyż moglibyśmy na chwilę spocząć z kroków?",
"12790": "Najlepiej znaleźć Meura i stąd wywiać, prędko-prędko.",
"12791": "Cieszę się, że po raz pierwszy mamy konsensus. Naszym najwyższym priorytetem w tym momencie jest odnalezienie Meursaulta; wszelkie doniesienia dotyczące tego zjawiska odłożymy na później, dopóki ten główny cel nie zostanie osiągnięty.",
"12792": "A jeśli wpadniemy w bójki? Mamy na to jakiś plan?",
"12793": "<Bez obaw. Tak czy inaczej, nie sądzę, by bez Meursaulta dobrze nas widzieli.>",
"12794": "<Chcesz pogadać o tym, jak wszyscy osłabli do stanu, w jakim byliśmy od razu po zawarciu ze mną kontraktu, tak?>",
"12795": "Widzę, że i tobie nie uszło to uwagi, Kierowniku.",
"12796": "<Z pewnością nie ma się czym martwić. To zjawisko zapewne nie jest trwałe. Prawda, Faust?>",
"12797": "... Zgadza się.",
"12798": "W rzeczy samej, wejście do Sisyphe środkami pośrednimi, jak Suicide Vending Machine, nie zmienia faktu, że weszliśmy w inny stan istnienia jako „klienci” domu towarowego. Ergo, nasze ciała tak, jak postrzegamy je w sensie fenomenalnym, musiały zostać zrekonstruowane według reguł tego miejsca, co angażuje Zacienione i Symboliczne—",
"12799": "Z-zaraz!",
"12800": "Czyli mówisz, że to to miejsce zawiniło, że osłabliśmy, a jak stąd wyjdziemy, to wrócimy do normy, dobrze mówię?",
"12801": "Hmm~ To zamiast czekać na więcej wyjaśnień albo burzyć głowy nad sposobami na wzmocnienie się...",
"12802": "... Kim ty jesteś?",
"12803": "<No... to odpowiada na pytanie. Nie śnię na jawie.>",
"12804": "Ja—i my wszyscy, tym bardziej—już to przeżyliśmy.",
"12805": "Wam zawsze strasznie sprzyja los, co nie?",
"12806": "Spójrzcie na tę krwawą masakrę! Musiało paść z szóstego piętra, mniej więcej. Ten stos sprawi, że to miejsce przez jakiś czas zasłynie jako pierwsza klasa strefa zrzutu.",
"12807": "... Czy to na pewno do nas pan mówi?",
"12808": "Czemu tak długo? Czekałam na was z niecierpliwością całymi dobkami!",
"12809": "Dla nas? Do cholery, czemu w ogóle...?",
"12810": "Tak czy inaczej, czy to nie są... <i>ludzkie ciała</i>, które właśnie spadły z góry...? I czym tam ci ludzie w ogóle szaberzą...?",
"12811": "Ludzkie, mówi! Oh, ależ pan kapryśny, prawda? To byli <i>klienci</i>.",
"12812": "A ściągacze usłyszeli <i>łupnięcie</i>, więc zgromadzili się, żeby spróbować wygrabiać, co się da. Życie tu jest dość brutalne, wie pan.",
"12813": "Zaskoczenie, zaskoczenie...",
"12814": "Zniknęła.",
"12815": "Powinniśmy... ruszać dalej na razie? Prosto przed siebie?",
"12816": "Kierowniku Wykonawczy. Rekomenduję powrót do toalety, by przegrupować i zreorganizować siły.",
"12817": "Przychylam się... do rady młodej Rodyi. Ruszajmy z całą śpiesznością, zaprawdę...",
"12818": "<Nikt nie odniósł obrażeń, tak? Chyba będziemy mieć czas na reorganizację później.>",
"12819": "<Idziemy dalej, jak Rodya sugerowała.>",
"12820": "Ryōshū podeszła do mnie, gdy przygotowywaliśmy się do marszu.",
"12821": "Tamta kobieta też wie.",
"12823": "<Dzięki, to dla mnie wystarczająca otucha.>",
"12825": "<Więc ty też pamiętasz, co? Wszystko, co tu się wydarzyło—to nie był sen ani złudzenie. Zostaliśmy—>",
"12826": "—przewinięci? Tak. Ale to, co się stało, nie zniekształciło ani nie skręciło przepływu czasu. To bliższe było... <i>wyrzuceniu</i> czasu.",
"12827": "Cś. Czuję się jak śmierć.",
"12828": "<No, dobrze słyszeć, że przynajmniej nie jestem jedynym Grzesznikiem, który to wszystko pamięta.>",
"12829": "*puff* To mam coś, co cię rozczaruje, C.H.: Ja nie pamiętam niczego.",
"12830": "<Nie pamiętasz...?>",
"12831": "Zauważyłam tylko przekroje wspomnień, które zostały odcięte. *puff* To co innego niż <i>posiadanie</i> wspomnień, jak ty.",
"12832": "Mogę ci jednak powiedzieć jedno—twoje zdziwienie nie jest tylko w twojej głowie. <i>Coś</i> się stało, i przeżyliśmy to wszyscy. To pewnik.",
"12833": "Co? W końcu postanowiliście odprowadzić mnie do toalety?",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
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
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:12]} extra={extra[:12]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|\{\w+\}|\[\d+\]|%|「|」', s))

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
print(f"parts_82.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
