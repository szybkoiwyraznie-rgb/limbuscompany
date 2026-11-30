# -*- coding: utf-8 -*-
# fala4 parts_107: RPGSystem 138 seq (16171-16310) — Jeanne: narodziny=mord, tabu; zjeżdżalnia
# (Pwie radość), MISSING PERSON (Plaza Sisyphe, Hall ■■■), Courthouse Sisyphe (Dubois?),
# L2 kręg, zew. meble-bossy (Owie!/It hurts! ×2), floor-4-c2: Le Néant EN 1:1 (czarna kanapa).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_107.json"
LO, HI = 16171, 16310

RAW = {
"16171": "<color=#ebcaa2>Dlatego właśnie idee narodzin i śmierci są jednocześnie tak przerażające i kuszące. To po prostu tak jesteśmy zrobieni—być człowiekiem, to być kuszonym, by bawić się tym, co tabu.</color>",
"16172": "<color=#ebcaa2>Rouge wydalają się bez końca. Rodzą.</color>",
"16173": "<color=#ebcaa2>Noiry nie chcą mieć z tym nic wspólnego. Nie chcą niczego rodzić, ani nie pragną doświadczać śmierci.</color>",
"16174": "<color=#ebcaa2>I... Ta-da! Oto czym jest dla mnie Grand Magasin:</color>",
"16175": "<color=#ebcaa2>Miejsce, gdzie pożądanie puchnie i pęka bez powściągliwości, wystawione na pokaz. Wszystko tu jest na sprzedaż.</color>",
"16176": "<color=#ebcaa2>Niekoniecznie jak mały szczeniak, który zabraliście ze sobą.</color>",
"16177": "<color=#ebcaa2>Byt zrodzony z samego Grand Magasin... Ciekawe, czy ta rzecz wyrośnie na Olbrzyma jak my, jak zamierzały Rouge? Być może zajmie miejsce, gdzie kiedyś siadała twoja matka?</color>",
"16178": "<color=#ebcaa2>... No, przynajmniej Głowa jeszcze nie przyszła wyważyć tego miejsca drzwi... Co znaczy, że postanowiła nie mieć uwagi z istnieniem tego dzieciaka.</color>",
"16179": "<color=#ebcaa2>Czemu myślisz, że tak jest? Czy dlatego, że ta rzecz i tak nie może istnieć poza Sisyphe?</color>",
"16180": "<color=#ebcaa2>Powiedz, czy kiedykolwiek o tym myślałeś?</color>",
"16181": "<color=#ebcaa2>Śmierć, mam na myśli, i awersję do niej. To doskonale naturalna odpowiedź, prawda?</color>",
"16182": "<color=#ebcaa2>Dlatego jest liczne wymogi do spełnienia, zanim można kupić Konserwowe Doświadczenia zawierające okrucieństwo i przemoc.</color>",
"16183": "<color=#ebcaa2>A teraz, coś do przemyślenia—czy zastanawiałeś się kiedyś, czemu seksualność, jak śmierć, wywołuje podobną awersję i cenzurę?</color>",
"16184": "<color=#ebcaa2>Możliwych odpowiedzi jest wiele, jestem pewna... Lecz oto moja.</color>",
"16185": "Ah, zjeżdżalnia~! Miejsce dla dzieci, może?",
"16186": "Teraz, młody Pwie... wspinaj się od tej strony, i—ah, koniecznie wyciągnij obie nogi przed siebie! I pozwól, by opadająca droga nieci...",
"16187": "... jak ja zademonstrowałem!!",
"16188": "Wspinać się... od tej strony, i...",
"16189": "... To było fajne.",
"16190": "Patrzeć, jak się bawisz, też sprawia mi radość~",
"16191": "Co to jest zjeżdżalnia?",
"16192": "To urządzenie na placu zabaw. Wspinasz się po drabinkach z jednej strony, i <i>zjeeeeżdżasz</i> w dół opadania z drugiej strony.",
"16193": "Chciałbyś spróbować, Pwie?",
"16194": "Nie lubię zjeżdżać w dół...",
"16195": "To fajniejsze, niż możesz myśleć~",
"16196": "Istotnie, Pwie! Ani razu nie spotkałem dziecka, które nie lubiło zjeżdżalni. Prithee, daj mu zjeżdżalnię!",
"16197": "<Nie mamy zanadto czasu, koledzy... Może wrócimy do tego później?>",
"16198": "Prithee, Dostojny Kierowniku Esquire! To zajmie jedynie moment!",
"16199": "<... Dobrze. To w końcu tylko zjeżdżalnia.>",
"16200": "... Mogę zjechać znowu?",
"16201": "<... Czemu nie.>",
"16202": "Kierownik udzielił swojej autoryzacji. Możesz zjechać znowu.",
"16203": "Woo.",
"16204": "Pwie wesoło podskoczyło po schodach na szczyt zjeżdżalni znowu.",
"16205": "Chcę zjechać znowu. Chcę zjechać znowu.",
"16206": "... Kierowniku.",
"16207": "<... Powinniśmy chyba ruszać.>",
"16208": "'Tis nie po to, by ci zaprzeczać, Dostojny Kierowniku Esquire... Lecz czyż nie widziałeś, jak wielką radość to zajęcie przynosi dziecku? Jeszcze raz, i ruszymy pośpiesznie.",
"16210": "... Pwie biegnie na szczyt zjeżdżalni znowu, nawet nas nie pytając.",
"16211": "<... Uh... Koledzy, <i>naprawdę</i> musimy...>",
"16212": "Możesz zjeżdżać jeszcze później.",
"16213": "Później...? Kiedy?",
"16215": "W końcu pozwoliliśmy Pwie bawić się tyle, ile chciało.",
"16216": "... Czy naprawdę jest tak fajne?",
"16217": "Czy ty też... chciał zjechać na zjeżdżalni, Dante?",
"16218": "Czy myślisz o zjeżdżaniu na zjeżdżalni właśnie teraz, Kierowniku?",
"16219": "Nie jest zanadto fajne.",
"16220": "Znaleziono kawałek papieru wewnątrz szuflady.",
"16221": "[OSOBA ZAGINIONA]",
"16222": "[Opis: Blizna poparzeniowa na twarzy, szalik, skórzana torba...]",
"16223": "[Ostatnio Widziana: Plaza Sisyphe, 1F, Hala ■■■]",
"16224": "<... Blizna poparzeniowa?>",
"16225": "Kogoś, kogo znasz?",
"16226": "<... Może. Gdzie jest jednak Plaza Sisyphe?>",
"16227": "Meursault nic nie powiedział. Gapił się na papier przez moment, zdawał się pogrążony w myślach, następnie pokręcił głową, jakby chciał rzec, że nie wie.",
"16228": "Większość dokumentów to zawiadomienia szukające konkretnych klientów. Tamten, który widzieliśmy wcześniej, był ostatnim szukającym „osoby”.",
"16229": "... Naprawdę mam nadzieję, że to nieprawda.",
"16230": "Czy kość z pokoju Ogłoszeń Publicznych sturlała się aż tutaj?",
"16231": "Klocki złożone jak dom.",
"16232": "Próbowano pchnąć, lecz nie kruszy się. Zostało solidnie umocowane.",
"16233": "Z życzeniem powrotu do domu zagnieżdżonym głęboko w jej sercu, została złożona do spoczynku pod pochówkiem płatków kwiatów obok wszystkich, którzy się zgubili.",
"16234": "Zauważono najkrótszy błysk uśmiechu, zanim mieszanina ze ściany stoczyła się i zakopała twarz za sobą.",
"16235": "Mmhm, mmhm. Spójrzcie na mnie, tak gęstego i krzepkiego.",
"16236": "Moja cena nigdy nie przestanie iść w górę.",
"16237": "To wam przeszkadza? Odstąpcie wzrokiem, albo zetrzeć mnie waszym spojrzeniem.",
"16238": "Czarna sofa.",
"16239": "To zjeżdżalnia. Czy fajniejsza jest jazda w dół... czy wspinanie się z powrotem po niej?",
"16240": "Torebka... -podobne rzeczy siedzą nieruchomo w cichym, zapartym tchu.",
"16241": "Wyraźnie, o wiele więcej troski włożono w robienie tych niż innych na ekspozycji.",
"16242": "Nie bądźcie nieśmiali! Świadkujcie perfekcję, jaką są moje przebudzone dzieci.",
"16243": "Jak śmiecie, plugawe pospólczeństwa, kłaść swoje ręce na mnie!",
"16244": "Nigdy nie powinienem był rozważać was jako sojuszników.",
"16245": "Proszę, nie róbcie tego. Cóż ja kiedykolwiek wam zrobiłem?",
"16246": "Ja tylko chcę wrócić do domu...",
"16247": "... Wszyscy popełniamy błędy. Uznaję to za jeden...",
"16248": "Czy próbujecie mnie zniszczyć? Proszę, przestańcie.",
"16249": "Oh nie! Mój kręg L2!",
"16250": "Arrgh! Łamiecie wszystkie moje stawy!",
"16251": "Stary. Będę <i>kewl~</i> tym razem, więc nie róbcie tego znowu.",
"16252": "Bądźcie <i>kewl</i>, moi ziomki... Nikt nie kupi mnie, jeśli zrobicie rozdzieranie w moich kurtynach.",
"16253": "Ach! Traficie właśnie moje wrażliwe miejsce!",
"16254": "Ow! Nie bijcie mnie, jeśli i tak mnie nie kupicie!",
"16255": "*ziewnięcie* Aww... boli... Lecz ugh... To próbowanie powstrzymania was to taka udręka...",
"16256": "Czy próbujecie uśpić mnie znowu?",
"16257": "Auć!\\nAuć!",
"16258": "Boli!\\nBoli!",
"16259": "Ah, proszę, przestańcie...",
"16260": "POWIEDZIAŁEM PRZESTAŃCIE, TY KURWY ZAKLEPANE!",
"16261": "Nieestetyczne, brzydkie głupce... Co ty wyprawiasz?!",
"16262": "Muszę... zrobić moje 70. arcydzieło... Lecz... wszystko, co zrobiłem, to... porażki...",
"16263": "Zajęte zapełnianiem pęknięć na ścianie, nie obracają się nawet, by na nas spojrzeć.",
"16264": "Zaraz, stój! C-czy jest coś, czego od mnie chcecie? Po prostu powiedzcie mi, czego chcecie...!",
"16265": "Lecz... Dopiero co zetknąłem się twarzą w twarz z Głosem...",
"16266": "<Musimy stąpać jedynie po płatkach kwiatów. Dziwnie wystarczająco, kwiat zdaje się nie kwitnąć spod nich.>",
"16267": "To adresuje jedną sprawę istotnie, niestety... po drodze było wiele innych kłopotów...",
"16268": "Drogi są kręte i mylące istotnie, lecz jeszcze większym kłopotem jest tchórzostwo Osobliwości...! Ulatywać tak przy każdej sposobności!",
"16269": "Hmm~ Arena była dość skomplikowana, tak, lecz nie była aż tak ekspansywna, prawda? Patrząc na rozmiar Osobliwości, jest tylko tyle miejsc, dokąd mogła pójść...",
"16270": "<Nie, była dość ekspansywna... Ah, cóż. Spróbujmy tego jeszcze raz.>",
"16271": "Fie... Poniężyć się takim tchórzliwym wrogom, którzy atakują z osłony cieni...",
"16272": "<Zaskoczeni przez meble, huh...>",
"16273": "Będziemy musieli być ostrożni, by nie przyciągać zanadto uwagi szuflad.",
"16274": "<Meursault, musisz rozmawiać z meblami, podczas gdy ty i meble jesteście oboje w świetle.>",
"16276": "Całkiem zdrowo wyglądająca doniczka z rośliną. Niektóre z jej liści zostały oderwane.",
"16277": ".....",
"16278": "Te stare, postrzępione pary butów nie zabiorą nas nikąd.",
"16279": "Są papiery na stole. Jeden z nich zwraca moją uwagę.",
"16280": "Nie wiem, co z tego zrobić.",
"16281": "Zapiszę to w pamięci i powrócę do tego później. Obecnie, przedzieranie się na górę jest naszym priorytetem.",
"16282": "[Ostatnio Widziana: Courthouse Sisyphe, Hala ■, Wielka Auditorium]",
"16283": "<... To musi opisywać Dubois, prawda?>",
"16284": "... Courthouse Sisyphe jest starożytną formą Sisyphe System.",
"16285": "W przeciwieństwie do rzeczy z dawnych lat, Dubois przybrał formę ogólnie przyjmowaną jako ludzką. Jeśli osoba, którą opisuje ten papier, naprawdę jest Dubois, ja... nie zdołuję pojąć, jak to możliwe.",
"16286": "<To mogła być po prostu zbiegłość okoliczności, ale...>",
"16287": "<... Meursault, czy doświadczenia mogą pozostawać, nawet gdy pamięci o nich wyblakły?>",
"16288": "... Wierzę, że tak, Kierowniku.",
"16289": "Nie sądzę, by patrzenie na to znowu nagle zapaliło iskrę inspiracji w mojej głowie.",
"16290": "Zjeżdżalnia. Jest tak stara i zardzewiała, że mogłaby się skruszyć, gdybyśmy próbowali na niej jeździć.",
"16291": "Chaotyczny zbiór pozostałości. Ubrania z metką Le Noir... meble...",
"16292": "Nie zdołam nawet rzec, czy to jest zrobione ze skóry, czy tkaniny.",
"16293": "Stos złamanych mebli. Cały ten czas, i nikt nie kupił ani jednego z nich.",
"16294": "Zajęty badaniem szczeliny.",
"16295": "Czarna sofa... Le Néant zastyga znowu pod cieniami, wyczekując.",
"16296": "Czarna sofa—albo to, na co wyglądała na początku, przynajmniej—przemawia do nas.",
"16297": "Hm... Słońce jest istotnie ciepłym i łaskawym bytem... lecz nie prowadzi, ani nie obiecuje nam jutra.",
"16298": "Słońce nie różni się od żadnego innego zjawiska naturalnego. Słońce jest tyle samo słońcem, ile deszcz jest deszczem.",
"16299": "Głos Le Néant, z drugiej strony... obiecał mi jutro.",
"16300": "<... Le Néant.>",
"16301": "Jeśli jesteście zmęczeni, czujcie się wolni odpocząć stopy przez chwilę. Choć nie mogę obiecać, że będzie zanadto wygodnie.",
"16302": "<Nie, dziękuję.>",
"16303": "Nie, dziękuję.",
"16304": "Wtedy na razie. Oczekuję waszej dekonstrukcji tego domu towarowego.",
"16305": "Kanapa?",
"16306": "... A tu ja byłem, zaskoczony widokiem klientów w Hali Mebli znowu... Widzę, że jesteście obcymi.",
"16307": "Co stało się z innymi meblami?",
"16308": "Wszystkie spotkał przewidywalny koniec. Zajęte wyłącznie tym, by czynić siebie droższymi, nie rozważyły, kto, w swoim zdrowym umyśle, kupiłby je.",
"16309": "Odmówiły obniżenia swoich standardów nawet po tym, jak Rouge obdarły je z wszystkiego, co choćby zdalnie wartościowe, i... no, wyniki leżą jawnie przed wami.",
"16310": "<... Więc ty jesteś ostatnim ocalałym?>",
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
print(f"parts_107.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
