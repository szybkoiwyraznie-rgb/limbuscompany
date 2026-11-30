# -*- coding: utf-8 -*-
# fala4 parts_109: RPGSystem 138 seq (16451-16590) — lampa 4 000→3 900 gałek, Happy Closet
# (właściciel Hali Mebli), serce na trzy równe części, Kino Konserwowe (Canned Film EN 1:1,
# „A Lone Fixer Departs into the Sunset”), Jeanne: strach przed wszystkim (prolog).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_109.json"
LO, HI = 16451, 16590

RAW = {
"16451": "<No, on <i>jest</i> lampą...>",
"16453": "<Skandalicznie przeceniony, masz na myśli!>",
"16454": "A-ah, 'tis jasne teraz, że doszło do nieporozumienia jakiego sortu 'twixt nas! Nie mieliśmy zamiaru kupować ciebie—ani żadnego światła, owszem—nasze oczy nie przygasły jeszcze tak żałośnie, by wymagać jednego.",
"16455": "... Więc tylko przeglądaliście wystawy, i tak.",
"16456": "Może innym razem~",
"16457": "Przekleństwa... Pokrzyżowano mnie znowu...",
"16458": "Było zupełnie zbyteczne z waszej strony przypominać mi o moim wyglądzie... Choć przez traf chybotliwej fortuny zostałem zmuszony poruszać się znowu, podgoniony ciepłem tego świetlistego słońca zaglądającego przez pęknięcia Grand Magasin, mój długi sen zostawił moją skórę zużytą i zwisającą...",
"16459": "... Ah, mam to. Gdybym pozyskał niewiarygodnie prędki strój, by skomplementować mój wygląd... Hmm... Tak, zrobię sprzedaż w mgnieniu oka.",
"16460": "To jest to. Drodzy klienci, składam wam teraz ofertę raz na całe życie. Przynieście mi najbardziej modny i najstosowniejszy strój dla mnie od właściciela Hali Mebli, a w zamian...",
"16461": "... Dam wam najbardziej hojne 2,5% zniżki i udostępnię się za jeszcze bardziej rozsądną cenę 3 900 gałek ocznych. Stawiam, że nie zostałście jeszcze obdarzeni układem tak dobrym w całych waszych życiach—nie tylko jestem ubrany w stylowy strój, ale jestem wasz za cenę, która jest praktycznie okazją!",
"16462": "<To zrobiło dokładnie <i>nic</i>, by przekonać mnie do kupienia tego gościa. A 3 900 gałek ocznych to wciąż skandaliczna cena wywoławcza... tylko nie w ten sposób, jak on myśli.>",
"16463": "Oh, ale to daje nam wymówkę, by odwiedzić właściciela tej Hali.",
"16464": "<Aha!>",
"16465": "Ustalone wzorce sugerują, że inicjowanie rozmowy z kimś na stanowisku kierowniczym każdej hali najprawdopodobniej doprowadzi do odkrycia środków dostępu na następną piętro, Kierowniku.",
"16466": "... Zadowolony!",
"16467": "Bardzo dobrze, będziemy tam i z powrotem niebawem!",
"16468": "Ah, insooth...! Wtedy przypadkiem mogę ponaglić tego gołęmię-lampę o wnętrz i zewnętrza tej hali najbardziej zagadkowej!",
"16469": "Przepraszamy~ Jesteśmy tu, bo Pan Lampa tam powiedział, że pokażecie nam jakieś stroje dla niego?",
"16470": "(Nie ma odpowiedzi. Dla braku lepszego słowa, figura „rozpina” swoje ciało, eksponując asortyment drobiazgów... w tym to, co zdaje się być częściami ludzkiej anatomii.)",
"16471": "(Wciąż nie ma odpowiedzi. Figura stoi w milczeniu, cicho zwisając kolekcję rozmaitych nierozpoznawalnych—a niektórych, niestety, rozpoznawalnych—drobiazgów ze swojego ciała.)",
"16472": "Czy moglibyście potwierdzić, czy to jest to, co próbujecie zakomunikować, właścicielu Hali Mebli?",
"16473": "(Właściciel nie porusza się nawet.)",
"16474": "<... Okej, wtedy. Wybierzemy coś, co będzie dobrze wyglądać na Lampie i odejdziemy?>",
"16475": "(Bierzemy przedmiot z ich ciała, lecz oni wciąż się nie poruszają. Dopiero gdy odeszliśmy przyzwoitą odległość od nich, składają się z powrotem.)",
"16476": "AH! I w mojej nieskończonej mądrości, którą można wywnioskować z najbardziej dostojnego kształtu mojego abażuru i jego złożonej deco, już wydedukowałem naturę waszego pytania, zanim jeszcze opuściło wasze wargi.",
"16477": "Zowiemy właściciela... „Happy Closet”.",
"16478": "Tak. Oni są istotnie duszą dającą—tak skoryzy rozstać się z praktycznie czymkolwiek wewnątrz ich ciała! A czemu „Happy”, pytacie? No... Oni ani razu nie narzekali na to, więc muszę wyobrażać sobie, że są całkiem szczęśliwi. Prawdopodobnie.",
"16479": "A czemu... myślicie, że są tacy?",
"16480": "Skąd mam wiedzieć? Siedzimy tu zbierając kurz od wieków... To po prostu to, co znaczy być sztuką Mebla.",
"16481": "Wtedy... gdziedże wybraliście stać się Meblami?",
"16482": "... Bo wszyscy wybraliśmy zadrzeć...",
"16483": "Dawno pogodziliśmy się z faktem, że nigdy nie zdołamy osiągnąć najwyższego piętra... Ani dostać wstępu do Luxury Hall, by tam robić zakupy...",
"16484": "Wtedy czy nie jest mądrzej czekać w bezruchu na tym piętrze i przesypiać dni, aż jakiś zamożny duch wybierze nas kupić...?",
"16485": "Popatrzcie! 'Tis artefakt naszego wyboru—",
"16486": "<Wtedy czemu on się obudził, nagle?>",
"16487": "Co sprawiło, że obudziłeś się ze snu nagle?",
"16488": "No, to... Nie wiem, kiedy to się zaczęło, lecz ciepły promień słońca świecił na mnie swoim światłem.",
"16489": "Wstrząśnięty na jaw przez to światło, odepchnąłem się od ziemi, i... Happy Closet otworzyło się na nas.",
"16490": "Wiecie, jaka to egzkrucjująca tortura, być obudzonym? To agonía bez wytchnienia.",
"16491": "Oh, jak bym chciał, by ktoś mnie kupił... Chcę tylko spać... w dostatku...",
"16492": "Co prowadzi mnie do mego następnego punktu: czy moja oferta stała się jakkolwiek bardziej pociągająca? Widzicie, nawet z warstwą stroju, który mi przynieśliście, jestem wciąż dostępny za niską, niską cenę 4 000 gałek ocznych! To skandaliczna cena za to, co wnoszę na stół, drodzy klienci!",
"16493": "NIE! Kupcie mnie, kupcie <i>mnie</i>!",
"16494": "Gah!",
"16495": "<Nie podoba mi się, dokąd to zmierza...>",
"16496": "C-czy to tylko ja, czy ta hala stała się zanadto... lodowata...?",
"16497": "<A właściciel tej hali nie zdoła nawet wyjaśnić nam żadnego z tych, mówiąc już o przemówieniu...>",
"16498": "<Będziemy musieli zrobić, co proszą te Meble, jeśli chcemy mieć choćby kule śniegu w piekle szansy rozgryzienia spraw.>",
"16499": "Lecz możecie zapomnieć o mojej najbardziej hojnej ofercie zniżki. Szczerze mówiąc, wasz wybór stroju był dla mnie niczym innym jak rozczarowaniem...",
"16500": "Oh, w takim razie, w zamian za cofnięcie waszej oferty zniżki...",
"16501": "... nie przeszkadzałoby wam odpowiedzieć na kilka prostych pytań dla nas?",
"16502": "... Czemuż nie, oczywiście. Magnificencja mojego serca jest każdy bit tak ciepła jak moja kość-z-biała żarówka. Przemówcie.",
"16503": "No, o właścicielu—",
"16504": "(Happy Closet, jak zowiali go inni, otwiera się na nas raz jeszcze.)",
"16505": "(Happy Closet wciąż się nie porusza.)",
"16506": "<Ja... chyba nie przeszkadza im...?>",
"16507": "Zanadto wolno!\\nZanadto wolno!",
"16508": "<Okej, wtedy... chyba bierzemy wszystko z tej strony?>",
"16509": "<... Czy to łóżko jest poważne?>",
"16512": "<... Whoa. To na pewno wywrócenie.>",
"16513": "<Wow, uprzejmy Wypaczony—znaczy, Mebel po raz pierwszy.>",
"16514": "<Mm...?>",
"16515": "<Dobrze, że to było łatwe, przynajmniej.>",
"16516": "<Cz— Czemu to zabiło Meursaulta?>",
"16517": "Prawda? Może <i>naprawdę</i> nie podobał im się strój, który wybraliśmy dla nich?",
"16518": "... Nie zdawało się atakować z świadomej decyzji bycia wrogą; raczej wystrzeliwało instynktownie.",
"16519": "„Wystrzeliwało instynktownie”, mówisz?!",
"16520": "Hmm hmm~ Jak wam spróbować rozmawiać z nimi, podczas gdy jesteśmy oświetleni światłem słonecznym?",
"16521": "<„Światłem słonecznym”?>",
"16522": "Gdy usłyszałem, że to światło słoneczne ich obudziło, pomyślałem „hm, może zdołają rozmawiać tylko z ludźmi, którzy też są oświetleni?”",
"16523": "<Oh, może... My <i>na pewno</i> próbowaliśmy rozmawiać z nimi z cieni, gdy na nas zaatakowali.>",
"16524": "<Brzmi jak plan. Spróbujmy tego następnym razem.>",
"16525": "Fie... Poniężyć się takim tchórzliwym wrogom, którzy atakują z osłony cieni...",
"16526": "<Tak, trochę ciężko jest być zaskakiwanym przez wrogów przebranych za meble.>",
"16527": "<... Odsuwam to. My <i>byliśmy</i> zaskoczeni przez meble.>",
"16528": "Dziękuję twej hojności, łaskawy Closet! Byłeś niezastąpiony w ubieraniu innych Mebli w stroje najbardziej modne.",
"16530": "<... Oni mogli wszyscy po prostu ruszyć się sami.>",
"16531": "<Jakby Happy Closet było jego od początku, co...>",
"16532": "Drat to... Właśnie, jak obawiałem. Porwali wszystko oprócz skóry twarzy... To po prostu się nie zrobi. To żałośnie trudna sztuka do skoordynowania w zestaw stroju...",
"16533": "Zaraz, jest <i>jedna rzecz</i> pozostała...!",
"16534": "Serce...! Serce zostaje...!",
"16535": "Tak, to najbezcennejsza sztuka ze wszystkich. Gdybym nosić serce...!",
"16536": "Oh, będę wart 10 000 gałek ocznych... albo nawet więcej!",
"16537": "Wreszcie będę miał właściciela...!",
"16538": "W-well, więc kto dostaje rościć serce?",
"16539": "Patrzcie, rośnie pleśń na moim ciele... Muszę sprzedać, zanim rozprzestrzeni się po całym mnie...",
"16540": "Ci łajdacy byli podobni do stada bandytów zstępujących na biedną ofiarę... 'Tis nie tak, choć Happy Closet być duszą dającą.",
"16541": "Wtedy... podzielmy to równo między nas.",
"16542": "O Happy Closet, mam jedynie jedną pokorną prośbę do ciebie... Czy mógłbyś, od przypadku do przypadku... rozstać się ze swoim sercem dla nas...?",
"16543": "Tamto serce twoje na pewno wzniesie nas do pożądanego stanu posiadania...",
"16544": "Capital! To tak. No wtedy, nie zważajcie na mnie, jeśli o to chodzi.",
"16545": "Precyzję, proszę! Okej?",
"16546": "Lepiej, żebyś ściął ją na trzy równe, identyczne części...",
"16547": "Ooh, serce!\\nOoh, serce!",
"16548": "Moje!\\nMoje!",
"16549": "Czy to jest słuszne, czy niesłuszne, jest bez znaczenia.",
"16550": "Co—!",
"16551": "Koncepty słusznego i niesłusznego są zależne od perspektywy obserwatora, i są dlatego płytkie i zmętniałe.",
"16552": "Przepraszam.",
"16553": "(Happy Closet otwiera się bez słowa.)",
"16554": "<Czemu oni się otwierają znowu?>",
"16555": "Może to ich sposób na powiedzenie, że... jest okej, byśmy wzięli więcej?",
"16556": "Przypadkiem... Jednakowoż, muszę cię zapytać: gdziedże ty tak dobroczynnie czyniłbyś swoje posiadłości dostępne dla nas gratis?",
"16557": "Nie wiemy, czy te być ich zatarowane skarby, pokrewne drogocennej colección limitowanych wydań...",
"16558": "Na pierwszy rzut oka, pokój przypomina zwyczajne kino. Jest ciemnym i cichym miejscem, izolowanym od nawet najmniejszego hałasu zza jego ścian.",
"16559": "Jemy z tego samego Konserwowego Doświadczenia—widok zachodzącego słońca. Lecz... czy naprawdę możemy rzec, że słońce schodzące ponad twoim horyzontem jest tym samym, co moje?",
"16560": "Boję się. Boję się... <i>wszystkiego</i>.",
"16561": "Boję się nieba o tej porze dnia. Boję się powietrza, tego wrażenia na mojej skórze... Boję się własnego liminalnego istnienia wewnątrz tego wszystkiego.",
"16562": "Czemu jestem tak przerażony?",
"16563": "Te wrażenia, te myśli... one są poza moją kontrolą. One kiełkują, kwitną i wybuchają ze mnie jak tramwaj poza kontrolą...",
"16564": "... Czemu musiałem narodzić się jako to stworzenie—człowiek?",
"16565": "Nigdy nie odpowiesz na to, wiem. Miasto też nie. Wy oboje będziecie trzymać swoje milczenia aż do końca dni.",
"16566": "Jak w każdym innym kinie, są miejsca. Na każdym z nich siedzą ludzie, w rzędach za rzędami bezczynności, ich oczy jednolicie przybite do dużego ekranu na końcu sali kinowej.",
"16567": "Tylko dźwięki konsumowania ślizgające się w dół przełyków przerywają ciszę.",
"16568": "Następujące słowa są rzucone na ekran: „Konserwowy Film - Tytuł: Samotny Fikser Odpływa w Zachód Słońca”.",
"16569": "Obraz jest statyczny.",
"16570": "Jego stasis kontrastuje z widownią, która konsumuje—jedni słomkami, inni łyżeczkami—z puszek, które można jeść jedynie wewnątrz tego kina.",
"16571": "A jednak, każdy członek widowni widzi coś innego poruszającego się w cieniach. Inne chwile. Inne życia. Inne doświadczenia.",
"16572": "Skupiam się na dwóch osobach w widowni. Podpierają się o siebie jak każda kochająca para, tak blisko, że ich ramiona się dotykają.",
"16573": "... Ciekawe, czy oboje czujemy to samo.",
"16574": "Boję się. Nawet teraz, gdy jesteśmy przyciśnięci tak blisko.",
"16575": "<... Czy ty... też się boisz, Meursault?>",
"16576": "Boję się, Kierowniku.",
"16577": "<Czy był jakiś konkretny powód, czy...>",
"16578": "Zaczęło się, gdy zbliżaliśmy się do roku odkąd moja matka...",
"16579": "... zaczęła po raz pierwszy jej łzawe zawodzenie.",
"16580": "Meursault majstruje przy ogniwie łańcucha wiążącego jego pas. <i>Brzęk.</i>",
"16581": "Wtedy cisza zstąpiła wokół nas.",
"16582": "Gdy oglądałem rzeź i rabunek w grozie, świat przede mną odjechał i zmienił się—jakby niewidzialna ręka wycięła scenę.",
"16583": "Czy to są wspomnienia Meursaulta...? Lecz nie widzę go nigdzie w nich.",
"16584": "<Zaraz, to nie są... To nie są wspomnienia Meursaulta...>",
"16586": "<Więc to jest... Jeanne...>",
"16587": "Boją się? Czego się oni boją?",
"16588": "<i>Wszystkiego</i>.",
"16589": "Czy rolą tych „Olbrzymów” jest... obserwować Grand Magasin z zewnątrz?",
"16590": "Meble, i wszyscy, których dotąd napotkaliśmy, czy nie byli oni wszyscy kiedyś—",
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
print(f"parts_109.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
