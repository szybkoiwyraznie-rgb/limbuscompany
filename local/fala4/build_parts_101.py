# -*- coding: utf-8 -*-
# fala4 parts_101: RPGSystem 135 seq (15331-15470) — floor-4-b: nadanie imienia Pwie (bułgotanie
# EN 1:1), Don Quixote archaiczna (Hast thou/Wherefore/Fie), Hong Lu o nudzie (archaiczny),
# Jeanne o Złotej Gałęzi i byłej miłości (domknięcie), Hala Obuwnicza: Jedna Noga/Cztery Nogi
# (canon c45), tirada i cios Pwie („Mam dwie nogi. Ale stoję na jednej nodze”), but dla Pwie.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_101.json"
LO, HI = 15331, 15470

RAW = {
"15331": "Hoh?! Podróżowaliście tak długo z tym dzieckiem i nie przyszło ci zapytać o jego imię?! Módl się, <i>co</i>ż właściwie nazywaliście to dziecko dotąd?!",
"15332": "To odrobinę nieczułe, Dante. To ktoś, kto będzie szedł z nami w tej podróży—najmniejsze, co moglibyśmy zrobić, to spróbować poznać ich imię, choćby tylko na krótką chwilę.",
"15333": "<Dyrektorka Marki... nie powiedziała nam imię dzieciaka...>",
"15334": "<U-uhm, jak mam nazywać to dziecko? Powinniśmy nadać mu imię?>",
"15335": "Hmm... A czemu by ich nie zapytać? Nawet dzieci, które wciąż uczą się mówić, czasem wiedzą, jak wymówić własne imiona.",
"15336": "... To rozsądne przypuszczenie.",
"15337": "Fuhu, witajże~",
"15338": "Chcielibyśmy, byś powiedział nam swoje imię.",
"15339": "Buu...",
"15340": "Pwuh...",
"15341": "Pwuh-Pwuhie...",
"15342": "Pwie...",
"15343": "Aha! Jakie urocze masz imię~",
"15344": "Chyba jego imię to Pwie, Dante.",
"15345": "Oooh, jakie kapryśne imię nosisz, młody Pwie!",
"15346": "<Uhm... Jesteś pewien, że to jego pełne imię?>",
"15347": "Taka wąskość pojęć! Poszerz horyzonty twego umysłu, Dostojny Kierowniku Esquire, wszak wszystkie imiona są szlachetne i godne swych oddechów!",
"15348": "<No, no... Dzięki za lekcję.>",
"15349": "Achhem! Witam cię otwartymi ramionami w naszej przygodniczej kompanii, młody Pwie!",
"15350": "Muszę cię ostrzec, zanim ruszymy: podróż przed nami będzie pełna niebezpieczeństw! Lecz niech cię to nie martwi—bo nieważne jak wielka trudność, ja, Don Q—",
"15351": "Gdzież się dzieje, że stoisz w takiej odległości, młody Pwie?",
"15353": "<Chyba się boi...>",
"15354": "Bać? Skądże?",
"15355": "<... Myślę, że po prostu ogólnie nie ufa nam.>",
"15356": "Ale... ze wszystkiego, co zdołałem zobaczyć podczas naszej krótkiej podróży z drugiego na czwarte piętro, myślę, że ludzie, których Pwie bało się najbardziej... to Meursault i ja.",
"15357": "*wzdycha* ... Co za litość! Prawdziwie, szaleństwo nudy nie oszczędza nawet młodego Hong Lu w swym bezlitosnym łupiestwie, bo zaczął on rozmawiać z samym światem zewnętrznym wobec toalety...",
"15358": "Ja również, w poszukiwaniu ekscytacji, próbowałem podejmować się konkursu wpatrywania z bezsłowną panią... Lecz ze wszystkich 10 rund nie zdołałem schwytać ani jednego zwycięstwa... Nuda to istotnie potężny przeciwnik, bo zmętnia umysł, by uczynić kolegów z samego powietrza... Hm hm...",
"15359": "Ah, nie witałem powietrza, Don Quixote! Mamy z nami nowego przyjaciela, widzisz?",
"15360": "Czy byłbyś tak łaskaw przedstawić nas, Dante?",
"15361": "A-ah, całkiem prawdziwie. Zdaje się, że mały brzdąc jest u naszych pięt... Kimże oni mogą być?",
"15362": "To ktoś, kogo podnieśliśmy na drugim piętrze. Naszym obecnym celem jest zawieźć ich na piąte piętro.",
"15363": "Ooooh... To jakbyśmy przeszli przez portal do innego świata.",
"15364": "Masz jakieś przemyślenia do podzielenia, młody Pwie? Śpiesz się tu, tu! Ooooh... Hoooh...! Jakie inne wspaniałe osobliwości czekają w tym domu towarowym, ciekawe?",
"15365": "Pochylisz się bliżej, a możesz skończyć, zjadając but, Don Quixote.",
"15366": "Chm, to jedynie bliskie oględziny, nic więcej...",
"15367": "Czy mówiłaś mu prawdę?",
"15368": "Głos...",
"15369": "<color=#ebcaa2>Oh tak, jestem Głosem. Doskonałym i kompletnym, w przeciwieństwie do ciebie.</color>",
"15370": "<color=#ebcaa2>Rouge zdają się mieć wielkie nadzieje w tobie, ale... Nie wiem.</color>",
"15371": "<color=#ebcaa2>Obawiam się, że jesteś zanadto malutki, by utrzymać ten kruszejący dom towarowy. Nawet Złota Gałąź ledwie utrzymuje go na stojąco.</color>",
"15372": "<color=#ebcaa2>Wychowaj go dobrze, ma puce.</color>",
"15373": "<color=#ebcaa2>Choć wątpię, by tamta mała rzecz mogła zmienić, jak to się skończy.</color>",
"15374": "... No, według pani Jeanne... Złota Gałąź jest ostatnią rzeczą trzymającą Grand Magasin razem.",
"15375": "Wtedy... co stałoby się z tym miejscem, gdybyśmy ją usunęli?",
"15376": "Hm... Prawdziwie, „żywica” zalepiająca szczeliny by zniknęła... po czym zawalenie domu towarowego z pewnością by nastąpiło...",
"15377": "Hoh... Czyż wtedy uwolnienie uwięzionych mieszkańców N Corp. nie byłoby na wyciągnięcie?! Byłby to najfortiwniejszy ze skutków!",
"15378": "... Nie wiem. Ale... chcę, żeby to była prawda.",
"15379": "<color=#ebcaa2>Zaskakująco, ta mała rzecz mówi prawdę.</color>",
"15380": "<color=#ebcaa2>Odkąd się narodziło, wielki cykl, który niegdyś zniknął z Grand Magasin... powrócił.</color>",
"15381": "<color=#ebcaa2>Przypuszczam, że B1 znów wypełni się muszlami. Muszlami mieszczącymi miękkie, elastyczne istoty.</color>",
"15382": "Ooh... czy to głos kochanki młodego Meursaulta, Pani Jeanne?",
"15383": "<color=#ebcaa2>Fuhu, to ja. Byłej kochanki, dla ścisłości. Hej, ma puce... Nie zawsze muszę być twoją byłą-czymś, gdybyś kiedykolwiek zmienił zdanie.</color>",
"15384": "<color=#ebcaa2>W końcu nie mieliśmy jeszcze prawdziwego <i>domknięcia</i>, hm?</color>",
"15385": "Ah... To wszystko... zanika...",
"15386": "Gdy się obudzę... zobaczę znowu... błękitne niebo...",
"15388": "Co za hańba z ciebie, Cztery Nogi. Powierzono ci jedynie jeden obowiązek—jeden—czystość sklepu. Tymczasem widzę spektakularną porażkę w tym prostym zadaniu.",
"15390": "Istotnie zawiodłem, czcigodna Jedna Noga. Nie zdołałem wykonać tego prostego obowiązku przez powód mojej głupoty i lenistwa.",
"15391": "Jest powód, dla którego zmuszono cię ciągnąć te nieestetyczne nogi z sobą, Cztery Nogi. Przypominaj sobie o tym z każdym krokiem, jaki uczynisz.",
"15392": "... Rozumiem, Jedna Noga. Moje najgłębsze przeprosiny.",
"15393": "Wybaczcie ten wstydny pokaz, drogi kliencie. Choć niski rodem, teraz ja zajmę się tobą. ... Oczywiście, o ile tolerować moją pospolitą obecność.",
"15394": "Z— Jesteście z dołu...? Wtedy czy moglibyście być tymi klientami, o których wszyscy szepczą...? Klientami niepowiązanymi z piętrami...?",
"15395": "Mm. Możemy podróżować między piętrami bez ograniczeń.",
"15396": "Rozumiem. Plotki były prawdą. Jedynie plotkom wolno podróżować między każdym piętrem tego domu towarowego, więc nigdy nie wiemy, czy są prawdziwe, czy fałszywe.",
"15397": "Wtedy... czy moglibyście potwierdzić dla mnie prawdziwość innej plotki?",
"15398": "Hm, jakiej plotki?",
"15399": "Kiedyś klienci Grand Magasin, którzy upadli, mogli znów wstać na niższych piętrach. Nieważne ile razy upadli, mogli zacząć od nowa od samego początku.",
"15400": "Lecz od dnia, gdy pęknięcia powstały na ścianach... słyszę, że upadli klienci już nie wstają—nie tylko tu, lecz też na niższych piętrach.",
"15401": "Czy jest tam jakiekolwiek... ziarno prawdy?",
"15402": "To prawda. Odrodzenie nie jest już tu możliwe.",
"15403": "... Nieprawda.",
"15404": "Czy... czy wszystko w porządku? Tamta jednonoga zdawała się tyranizować cię dość srogo.",
"15405": "W sztuce krawieckiej but jest sztuką odzieży wykutą, by stykać się z ziemią i oszczędzać ciało od nieczystości brudu. Im mniej stóp styka się z ziemią, tym szlachetniejszy byt—i tym bardziej wzniosły cel samotnego buta.",
"15406": "Jak wskazują nasze imiona, nisko urodzone Cztery Nogi jak ja chodzą po ziemi z zanadto wieloma odnóżami...",
"15407": "Uniwersalna aspiracja pracowników Hali Obuwniczej to wznosić się do wyższego stanu bytu—„Jedna Noga”, której sama egzystencja równoważy się dumnie na jednej nodze.",
"15408": "N-no... Jeśli tak mówisz... To co trzeba uczynić, by stać się... „Jedną Nogą”?",
"15409": "Kuj buty z nienasyconą pobożnością. Sprzedawaj je z wiernością. Dyscyplinuj ciało, by coraz mniej stóp mogło stąpać po ziemi. Wytrwałość i upór będą naszym zbawieniem—",
"15410": "Musicie być całkiem nowi na tym piętrze, skoro wciąż zadajecie pytania takie jak te.",
"15411": "Tak, jesteśmy. Przyszliśmy z pięter niższych.",
"15412": "<Pwie...?>",
"15413": "Ty <i>możesz</i> znów wstać. Nikt nie chce... po prostu leżeć na zimnej podłodze na samym końcu.",
"15414": "Możesz się znów obudzić... po tym, jak upadniesz.",
"15415": "Prawie zabrzmiało to jak zawzięta upartość dziecka, ale...",
"15416": "... w głosie Pwie była bezimenna pewność siebie, jakby był pewien, że to się spełni.",
"15417": "Ah... Wtedy... czy obudzę się znów na B1, jak zawsze...?",
"15419": "Zawsze podziwiałem Jedne Nogi... i ich majestatyczną postawę, gdy opierali się o ziemię samą siłą jednej nogi, całość ich istnienia skupiona na jednym punkcie. Ale to zawsze było poza moim zasięgiem, nieważne jak ciężko się natrudziłem.",
"15420": "Wtedy... Chcę zacząć od początku znowu.",
"15421": "Twój głos czuje się... przerażający i upiorny, w przeciwieństwie do Głosu, który do mnie mówi. Ale... musisz być kimś silnym i prestiżowym...",
"15422": "... Więc zrób, żebym upadł, dobrze? Żebym mógł zacząć od nowa, od początku...",
"15423": "Czemu oni was czczą, tylko dlatego, że macie mniej nóg?",
"15424": "To nie było zbyt miłe do powiedzenia.",
"15425": "Może powinieneś przeprosić Pwie.",
"15426": "Usta Hong Lu wyprostowały się w cienką linię, wesoły uśmiech, który tak często zdobił jego wargi, zniknął bez śladu. Tirada Jednej Nogi zdawała się naprawdę urazić go.",
"15427": "Jestem... plugawy... i odrażający...?",
"15428": "... Tak, jesteś. Ledwie powstrzymałem się od wymiotowania w momencie, gdy cię zobaczyłem, ty obrzydliwy mały robal.",
"15429": "Nie wiem.",
"15430": "Ta pani z dołu, ona... była szczęśliwa, że mnie widzi. Chwaliła mnie.",
"15431": "A ty... uważasz, że jestem obrzydliwy. Nienawidzisz mnie od momentu, gdy się spotkaliśmy.",
"15432": "Ale... ja wciąż jestem ja. Tym samym ja co w dole. Czemu jestem dla ciebie inny?",
"15433": "Ponieważ tylko Jedna Noga taka jak ja może osiągnąć majestatyczną postawę, gdzie opieram się o ziemię samą siłą jednej nogi.",
"15434": "Naprawdę jesteś irytującą małą rzeczą, prawda? Pytanie za pytaniem o rzeczy, które są <i>tak</i> oczywiste...",
"15435": "Ale dobrze, obsyłam cię prawdą. Jedynym powodem, dla którego ktokolwiek miałby się cieszyć na twój widok, jest to, że są Rouge—zgniłym i chciwym rodzajem.",
"15436": "A wiesz co? Czemu ja w ogóle poddaję się temu bezużytecznemu belkotowi? Zamknę tę zuchwałą gębę na dobre.",
"15437": "Daliśmy ci szansę powiedzieć miłe rzeczy, ale... nie sądzę, byś miał ją pobrać w tym punkcie.",
"15438": "Pwie uniosło nogę od ziemi i wpatrzyło się w Jedną Nogę.",
"15439": "Mam dwie nogi. Ale stoję na jednej nodze.",
"15440": "To... to nie jest majestatyczne. Niedoskonałe.",
"15441": "Stanie na jednej nodze jest... niewygodne.",
"15442": "Ona nie wie, co powiedzieć—najwyraźniej trafiłeś w miejsce wrażliwe, Pwie.",
"15443": "Liczba naszych nóg jest symbolem boskiej opatrzności w Hali Obuwniczej i prawem naturalnym, którego przestrzegaliśmy od niepamiętnych czasów.",
"15444": "Nie waży się mieszać z naszą tradycją, ty plugawy, odrażający płodzie Rouge. To samo dotyczy i was, obcy.",
"15445": "... Głupia, niegłowi śmierć... Doskonale jak na Cztery Nogi.",
"15446": "Ono nigdy nie pojęło porządku naturalnego rządzącego Halą Obuwniczą. Cyklu, w którym jedynym celem niskiego istnienia Czterech Nóg jest wznoszenie nas, Jednych Nóg, do czci.",
"15447": "Hm? Widzieliście jakieś buty, które przypadły wam do gustu?",
"15448": "But...",
"15449": "Hoh...!",
"15450": "Fuj... Dopiero teraz zauważyłem! Młody Pwie, jak to jest, że nie nosisz buta?!",
"15451": "Chodzić po ziemi gołymi stopami nie może być przyjemne doświadczenie, młody Pwie... Czy to nie szorstkie dla twej skóry...? I zimne...?",
"15452": "<Powinniśmy mu jakiś zdobyć...?>",
"15453": "Kupimy ci parę butów, jeśli jest coś, co ci się podoba.",
"15454": "... Nie podobają mi się żadne z tych. I jestem głodny.",
"15455": "Ale... Buty są fajne. Chcę jeden...",
"15456": "<Hmm, może powinniśmy spróbować zawieźć ich do sklepu nie-Noirów...>",
"15457": "<Idźmy w dół. Chyba Rouge miały sklep tam w dole.",
"15458": "Pwie rozważało sugestię Hong Lu przez chwilę, przechylając głowę na bok... następnie uniosło rękę.",
"15459": "Nie minęło długo, nim uniosło obie swoje ręce...",
"15460": "... i, pomyślawszy o trzecim—i być może czwartym, i piątym też—pytaniu, zaczęło niecierpliwie migotać rękami w powietrzu.",
"15461": "Mm, niezbyt sprawnie. Potrzeba więcej rąk, może.",
"15462": "Musisz unieść jedną rękę, raz. Każde pytanie uzupełniające można zadać, podnosząc następnie ramię po udzieleniu odpowiedzi na pierwsze zapytanie.",
"15464": "Dobry pomysł. Chyba.",
"15465": "Jeszcze jedno: jeśli masz do mnie pytanie, nie jest konieczne unoszenie ręki. Gdy twoje pytanie okaże się uciążliwym sortem, powiadomię cię bezpośrednio.",
"15466": "Pwie skinęło głową... następnie, uwaga uchwycona przez kolejną osobliwość, zatotowało ku szafce ekspozycyjnej, którą obserwował Don Quixote.",
"15467": "Młody Pwie, choć nasz wróg była w błędzie, bo ona wypluła tak jadowitą i niesprawiedliwą naganę przeciw tobie...",
"15468": "Gdy ludzie mówią, że rzeczy są niezręczne, mają na myśli, że są niewygodne. Choć naturalnie chcemy, by rzeczy były swobodne i wygodne, niektórzy chcą osiągnąć ten spokój bez rozmawiania spraw do końca.",
"15469": "Tamci ludzie mają zwyczaj próbować osiągnąć to, wymuszając nieporozumienia lub zwalczając źródło niezręczności, by fizycznie je usunąć.",
"15470": "Oh... Nie lubię tego.",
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
print(f"parts_101.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
