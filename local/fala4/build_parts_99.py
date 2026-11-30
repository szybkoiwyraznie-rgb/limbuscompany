# -*- coding: utf-8 -*-
# fala4 parts_99: RPGSystem 138 seq (15051-15190) — floor-3 warianty rozmów: Noiry po recall
# (Certyfikat, VIP), Jeanne o Olbrzymach (filary, strach), taśma 10/200/500 lat, Rouge
# „desiderate”, kokon dziecka (#E1B643 „To słońce”), legendarne ostrze, CCC/sentrala,
# skarpety dla Outis, Origami 4 of 5, Prêt-à-porter powtórki.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_99.json"
LO, HI = 15051, 15190

RAW = {
"15051": "<color=#ebcaa2>Tak, czułam, że to powiesz. Nie martw się, to tylko kwestia czasu, nim sama rozgryzę sprawę.</color>",
"15052": "Uff... Dobra robota. Już chorowałem na widok naszej marki rozchlapanej wszędzie jak uliczny mundur.",
"15053": "A jeśli traficie w swojej podróży na więcej pożytecznych informacji, wrócilibyście do nas i podzieliliby się nimi?",
"15054": "Jesteście jedynymi, którzy mogą swobodnie przechodzić między piętrami—jesteście więc jedynymi, którzy mogą wykonać to zadanie.",
"15055": "<Zdaje się dość proste... Tak czy inaczej, i tak próbujemy wejść na górę.>",
"15056": "Tak, Kierowniku Wykonawczy. Jak rozkazujesz.",
"15057": "O-okej.",
"15058": "Dziękujemy. Masz naszą wdzięczność.",
"15059": "Polegamy całkowicie na informacjach, które nam przekażecie—jak mówiliśmy, nie mamy swobody podróżowania między piętrami.",
"15060": "<Chyba zdobyliśmy teraz przychylność Noirów...?>",
"15061": "Tak. Nie jestem pewien, czy to dobra rzecz, jednakowoż.",
"15062": "Jesteśmy dość niechętni udzielaniu zniżek, lecz... jesteście teraz naszymi VIP-ami, a VIP-owie dostają oferty.",
"15063": "Więc, obcy... czy planujecie kontynuować wspinanie się na wyższe piętra?",
"15064": "Jup, o to chodzi.",
"15065": "Weźcie to ze sobą.",
"15066": "Co to jest?",
"15067": "Certyfikat Autentyczności, dowód waszego wielkiego wkładu w sprawę Noirów. Uważajcie to za wynagrodzenie za doniesienie o Rouge i pomoc w wycofaniu.",
"15068": "Pokażcie go każdemu innemu Noirowi, a okażą wam tę samą gościnę, jaką oni—hojną.",
"15069": "<Ooh...>",
"15070": "Przekazalibyście Noirom z wyższego piętra, czego dowiedzieliście się o Rouge, która już nie słyszy swojego Głosu?",
"15071": "To otworzyło nam sklep, ale... nie jestem pewien, czy podoba mi się, jak tu dotarliśmy.",
"15072": "<color=#ebcaa2>Chociaż jestem pewna, że drogi Meursault nie miałby żadnych oporów, by powiedzieć im prawdę taką, jaka jest. Prawda?</color>",
"15073": "<color=#ebcaa2>Nie da się ukryć słonia w pokoju. Konsekwencje zniknięcia Olbrzyma są wystarczająco jasne: pęknięcia powstały w ścianach Grand Magasin, a odeszli już nie powracają.</color>",
"15074": "Jest coś, o co od dłuższego czasu chciałem zapytać... Czemu zowiecie się „Olbrzymami”?",
"15075": "<color=#ebcaa2>Czemu <i>wy</i> sądzicie, że zwiemy się „Olbrzymami”?</color>",
"15076": "Ponieważ jesteście filarami czegoś większego niż wy sami.",
"15077": "<color=#ebcaa2>Bystro. Tak, jedynym, co zapewnia dalsze istnienie Grand Magasin Sisyphe... jesteśmy my. Bez nas dźwigających ciężar całego tego przedsięwzięcia, jego dni są policzone.</color>",
"15078": "I jest wielu „Olbrzymów”, naturalnie.",
"15079": "<color=#ebcaa2>Naturalnie. Myślisz, że jest ktoś na świecie, kto zdołałby to wszystko pociągnąć sam? Gdyby był...</color>",
"15080": "No i co, Grand Magasin nie jest dla was niczym więcej niż widowiskiem? Każda dziwaczność, każdy absurd to tylko rozrywka dla Olbrzymów oglądanych z zewnątrz, jakby to was nie dotyczyło?",
"15081": "<color=#ebcaa2>Naturalnie. To, co jej ujawniliście, to prawda, która nigdy nie powinna była wyjść na jaw.</color>",
"15082": "<color=#ebcaa2>Skądinąd. W naszych oczach każdy z tych widoków jest...</color>",
"15083": "<color=#ebcaa2>... odrażający i przerażający. Tak, zawsze bałam się tego wszystkiego.</color>",
"15084": "<Bałaś się?>",
"15085": "<color=#ebcaa2>Ah. Muszę iść—coś, przy czym muszę być obecna.</color>",
"15086": "Znowu zamilkła.",
"15087": "<Nie sądzę, byśmy mogli pójść na czwarte piętro już teraz... Mamy gdzieś indziej eksplorować?>",
"15088": "A jakbyśmy sprawdzili znowu korytarz w prawo, Kierowniku?",
"15089": "Żadna narada, teżże długa, nie mogłaby możliwie wciąż się toczyć po takim czasie.",
"15090": "<To prawda... Zobaczmy, czy coś się zmieniło.>",
"15091": "<color=#ebcaa2>Taśma magnetofonowa zawiera prawdę, którą Rouge próbowano trzymać pogrzebaną przez wiele lat.</color>",
"15092": "<color=#ebcaa2>Ujawnia, że jedynie zwodzili samych siebie w przekonaniu, że unikatowy Głos osobiście szeptał każdemu i każdej z nich do ucha...</color>",
"15093": "<color=#ebcaa2>... i że Głos, którego żarliwie naśladowały przez tyle lat... był jedynie starożytnym nagraniem granym w kółko.</color>",
"15094": "<color=#ebcaa2>Nie wiem na pewno, skoro sama nigdy tu nie mieszkałam, ale...</color>",
"15095": "<color=#ebcaa2>... taśma magnetofonowa musiała zostać nagrana około... 10 lat temu w czasie Sisyphe. Czy 200? Może nawet 500 lat temu—nie ma to znaczenia. Znaczenie ma to, że <i>czuje się</i> jak stosownie starożytne nagranie dla tych wewnątrz.</color>",
"15096": "<color=#ebcaa2>Gra w kółko od dawna, pętla za pętlą... Nie dziwota, że taśma rozciągnęła się do swych granic.</color>",
"15097": "<color=#ebcaa2>Niektóre z najwyższych Rouge w Luxury Hall musiały mieć swoje podejrzenia, jestem pewna...</color>",
"15098": "<color=#ebcaa2>Ale nie mogą przecież powiedzieć wprost, że Głos, którego ich frakcja żarliwie naśladuje, nigdy więcej nie powie nic nowego—że ich Olbrzym porzucił ich, mówiąc w praktyce—gdy Noiry czekają w zapartym tchu, by zdobyć przewagę.</color>",
"15099": "Obcy, gdybym mógł zapytać...",
"15100": "Mielicie kontakt z Rouge przybitą do ziemi i pozbawioną oczu?",
"15101": "... Co to waszego zmartwienia?",
"15102": "Są wśród nas tacy, którzy... rozpaczają, że Głos porzucił ich uszy. Wzięli się za potępianie rur pokoju Ogłoszeń Publicznych za milczenie, dłubiąc w nich bez skutku. To całkiem bluźniercza sprawa.",
"15103": "Głos jest lecz jedną z manifestacji wiary; nasze obowiązki pozostają te same. Potrzebujemy jedynie niezłomnie obdzierać Złotą Skórę, którą Grand Magasin tak szczodrze nas obdarzył, byśmy mogli tkać ją sami i przywdziewać jako szaty.",
"15104": "Ci, którzy desiderują odpowiedzi Głosu, nie pojmują tego konceptu. Głos nie istnieje, by dawać nam wiarę, lecz by odróżniać bezwiernych od wątpiących.",
"15105": "Choć nie obdarzono nas teraz nowymi opowieściami, nasz „Głos” wnet odpowie na nasze prośby. W nowej, bezprecedensowej formie...",
"15106": "<Nowa forma...>",
"15107": "Przepraszamy za zakłócenie doświadczenia zakupowego. Prosimy, bawcie się dobrze wydając.",
"15109": "... Transmisja ustała.",
"15110": "Zdołacie dotrzeć do pokoju Ogłoszeń Publicznych korytarzem w dole... Proszę, potrzebuję Głosu...",
"15112": "<color=#ebcaa2>Brzmi, jakbym przechodziła.</color>",
"15113": "Tak jak Meursault odpowiedział...",
"15114": "... to, co przypuszczałem, że jest „Głosem”, o którym wspominali ludzie Grand Magasin, zaczęło przechodzić z doskonałą czystością. Choć gdybym miał zgadywać nastrój mówiącej, rzecznym, że niosła... cichą nutę niezadowolenia.",
"15115": "<color=#ebcaa2>Teraz zdaje się być tak dobry czas jak każdy inny, by się przedstawić.</color>",
"15116": "<color=#ebcaa2>Nazywam się... Jeanne. To imię Głosu, które tak łaskawie obierałam, by podzielić się nim z wami.</color>",
"15117": "Współpracy rodzaj.",
"15118": "Choć nie określiła, do kogo, miałem dość dobre przypuszczenie, że tamto „hej” było skierowane do Meursaulta.",
"15119": "Pytaj.",
"15120": "Byłeś tu wcześniej?",
"15121": "To było to samo pytanie, które Ishmael zadała wcześniej. Rozsądne zresztą, bo trudno było nie dziwić się, jak Meursault ma tak wiele szczegółowej wiedzy o tym dziwnym miejscu, jakby był mu ono w pełni znane.",
"15122": "Nie. Nie byłem tu wcześniej.",
"15123": "To wyjaśnij, jak to się dzieje, że wiesz o tym miejscu tak wiele.",
"15124": "Outis zmrużyła oczy. To zwykle wskazuje, że jest albo podejrzliwa wobec kogoś, albo już zaangażowała swój „tryb przesłuchania”.",
"15125": "... Powiedziano mi o nim.",
"15126": "Wtedy twój źródłosłów był co najmniej na stanowisku kierowniczym wewnątrz Grand Magasin, stawiałbym. Gdyby był tylko kolejnym dożywotnim jak reszta więźniów tu, wątpię, by mieli środki, by dosięgnąć ciebie.",
"15127": "<color=#E1B643>Zostaw ją na razie. Dopiero teraz strupy zarosły nad raną w sercu tego dziecka. Będzie potrzebować czasu.</color>",
"15128": "Ten głos... Kim jest? Nie brzmi jak pani Jeanne.",
"15129": "Meursault odwrócił wzrok, jego wyraz twarzy skamieniał.",
"15130": "Hej... Czy to kolejny głos, który rozpoznajesz?",
"15131": "... To słońce.",
"15132": "Nie byłem pewien, czy to rzadki pogląd zirytowania na twarzy Meursaulta, czy też złapała jakąś wskazówkę w słowie „słońce”, ale...",
"15133": "... Outis wycofała się od kokonu, nie pytając dalej.",
"15134": "Nie sądzę, byśmy mogli się z nią jeszcze rozmawiać.",
"15135": "Drży ze strachu i alarmu. Nie sądzę, by była w jakimkolwiek stanie, by przyjąć taśmę magnetofonową...",
"15136": "Może to ma coś wspólnego z rozmową o „jednym z nich”, którą słyszeliśmy w pokoju Ogłoszeń Publicznych.",
"15137": "<Więc to legendarne ostrze zdolne przeszywać każdą tkaninę, nieważne jej splot...>",
"15138": "Tamten złoty blask... Naprawdę wam się udało...",
"15139": "Zwykłe „dziękuję” nie zdołałoby możliwie wyrazić naszej wdzięczności, więc pominiemy formalności i przejdziemy prosto do rzeczy.",
"15140": "My Noiry <i>nigdy</i> nie zapomnimy ogromnego wkładu, jaki wnieśliście w służbie naszej sprawy. Miejcie spokój, wasze imiona zostaną na wieczność wyryte na naszej liście VIP, drodzy klienci.",
"15141": "Nawet ja nigdy nie postawiłem stopy w Luxury Hall. Mógłm na to patrzeć z daleka, gdy zatrzymaliśmy się na tamtym piętrze, lecz nigdy nie pozwolili nam zobaczyć, co wewnątrz.",
"15142": "Ktokolwiek chce wstępu, będzie potrzebował spełnić jakieś srogie kwalifikacje...",
"15143": "... Co, przykro mi to rzec, jest zadaniem, które jedynie klienci tacy jak wy, niepowiązani regułami każdego Piętra, mogą wypełnić.",
"15144": "Ci osieroconeni przez Głos wierzą, że mogą utkać sobie nowego, czyż nie...? Absurdalne. Niegłowi i zarozumiali do gorzkiego końca.",
"15145": "Przygotujcie się i udajcie do Luxury Hall.",
"15146": "Cokolwiek planują... Zmiażdżcie całkowicie ich opór, by nigdy więcej nie mogli nawet śnić o próbie czegoś takiego.",
"15147": "Tylko wtedy nadejdzie wieczność do Grand Magasin... Trzymanego razem przez Złotą Żywicę...",
"15148": "<Zróbmy to.>",
"15149": "<... Powinniśmy spróbować porozmawiać z tymi rzeczami?>",
"15150": "Daj spokój, ruszajmy. Ci próżniacy ciągną w dół nasz wizerunek marki w tej chwili.",
"15151": "Wróćcie, gdy skończycie ogłaszać wycofania, a obiecuję, damy wam zniżkę raz na całe życie.",
"15152": "To wysoce ekskluzywne ceny VIP... Więc nie chodźcie mówić żadnemu innemu bachorowi o tym.",
"15153": "Nie zdołam poruszyć go choćby o cal... Musi być cięższy niż wygląda.",
"15154": "Co za dziwnie wyglądająca kość. Co ona robi w pokoju Ogłoszeń Publicznych...?",
"15155": "<Czy ktokolwiek wie, co to jest...? Musi mieć coś wspólnego z transmisją, skoro jesteśmy w pokoju Ogłoszeń Publicznych.>",
"15156": "To zdaje się być forma ręcznej centrali do łączności, Kierowniku Wykonawczym.",
"15158": "Urządzenie używane do zarządzania i łączenia obwodów telefonów.",
"15159": "Nigdy nie widziałem niczego podobnego... Więc telefony musiały kiedyś przechodzić przez te, by się połączyć?",
"15160": "Te wyszły w większości z użycia ostatnio. Ja sam nie widziałem takiego od dawna, de facto. Miałem podobne urządzenie kiedyś w... CCC, czyli Centrum Dowodzenia i Kontroli.",
"15161": "Przewodowy dostęp przez ręczną sentralę pozwala na o wiele stabilniejsze połączenie, dopóki przewody są nietknięte, co znaczy, że utrzymuje zdolność operacyjną nawet w niekorzystnych warunkach łączności spowodowanych urządzeniami takimi jak zagłuszarki sygnałów.",
"15162": "Precyzyjnie. Co wyjaśnia jej długowieczność w kontekście wojskowym.",
"15163": "Choć radzenie sobie z szeroką siecią przewodów zawsze było bólem głowy dla moich ludzi...",
"15165": "Hmm... jeśli taki jest układ, to tak. Mogę się z nimi rozstać.",
"15166": "Weźcie je.",
"15167": "Wyglądając dość zadowolona z siebie, Outis wskazała na skarpety... a Meursault zebrał je.",
"15168": "<Teraz gdy o tym wspomniałeś...>",
"15169": "Polubiłeś te skarpety?",
"15170": "...? To są skarpety, które stały się całkiem popularne wśród klientów na czwartym piętrze. Takie, które można założyć po prostu je nosząc.",
"15172": "Oh? Intrygujące. W takim razie mógłbyś doliczyć te skarpety jako dodatkowe wynagrodzenie?",
"15173": "<O-Outis...?>",
"15174": "Nawet dla klienta VIP, to są...",
"15175": "Mogę być przekonana, by przekazać wszelkie informacje, których się dowiem o tych otulonych skórą skurwi... Bezpłatnie, oczywiście.",
"15176": "Napis: [Origami CollectioN° 92, 4 of 5.]\\nWłaściwie nie wygląda bardzo różnie od pierwszej.",
"15177": "<Tamte po drugiej stronie przynajmniej robiły małe zmiany między iteracjami, ale te są... Szczerze, wszystko w tej „kolekcji” wygląda dla mnie tak samo.>",
"15178": "To być może jest właśnie to, na co patrzymy, de facto. Może naprawdę nie ma żadnej różnicy między iteracjami.",
"15179": "Spojrzenie, które przeszywa obiekt prosto w dół do jego esencji, niestrocone przez jego powierzchniową metkę... Żaden zwyczajny człowiek nie mógłby zauważyć tak subtelnej szczegóły. Mniej też nie oczekiwałem od naszego Kierownika Wykonawczego!",
"15180": "<... Te jednakowoż prawdopodobnie wyglądają tak samo dla większości ludzi...>",
"15181": "Napis: [Off-Season / Prêt-à-porter]",
"15182": "Napis: [Off-Season / Prêt-à-porter].\\nKilka metek cenowych zostało naklejonych na wierzch. Pewnie na wyprzedaży.",
"15183": "<Hę, spójrzcie na metki. Czemu te ubrania są droższe od innych?>",
"15185": "<Prêt-à-porter?>",
"15186": "Oznacza artykuły z produkcji masowej, gotowe do noszenia; zwłaszcza te wyższej jakości i prestiżu.",
"15187": "<Prestiż, ale gotowe do noszenia, huh...>",
"15188": "Przyglądam się bliżej z wyjaśnieniem Meursaulta w głowie... Ale nie jestem zupełnie pewien, co ma być tu tak prestiżowe i jakościowe...",
"15189": "Ta kanapa jest niepokojąco błyszcząca. Próbowałem walić się na nią jak na zwyczajną kanapę, ale jest tak naprężona, że nie czuję nawet, jakbym siedział...",
"15190": "Otrzymano kilka gałek ocznych, które były ukryte między szczelinami kanapy.",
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
print(f"parts_99.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
