# -*- coding: utf-8 -*-
# fala4 parts_61: Announcer 5908-6004 (tl_input_61; MatthiasKira_51 5908-5925,
# Meursault_57 5926-5957, Molar_17 5958-5986, Nellie_13 5987-6004; 5937 w pool).
# Kanon: Kierowniku; Grzesznik; przewinąć/przewinięcie zegara (parts_57); Wuthering
# Heights EN 1:1 (parts_15); Butlers/Master→Pan; Meursault #5 formalny, lakoniczny;
# Sisyphus głaz (5934); Molar: Mika (siucha-alkoholiczka) + Rain (asystentka), „- ” per EN;
# Nellie kameronowska kamelobsługa; MatthiasKira: duel gamerów (stagger/ult/filler/setup).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_61.json"
LO, HI = 5908, 6004

RAW = {
"5908": '''„- Z-z-co to—co to w ogóle...? Co to diabli miało—ach, nieważne...
„- Jakiś nowy hybrydowy gatunek...? Akcyjna komedia...?''',
"5909": "Ooh... Napięcie zaraz eksploduje! Czas, by bohater się pojawił i odpalił badassowy ruch z samopoświęceniem, bo to byłoby absolutnie szczytowe!",
"5910": '''„- Ooh! Okno staggera! Ok, spam pełnego bursta i ult, ruszajcie!
„- Zwolnij trochę, dzieciaku. To strategia z gry bijatyki.
„- Hę? Zaczekaj. To ma się grać jak w strategii czy coś?
„- No właśnie. Wykorzystajcie to okno, by powalić ich wszystkich do niskiego HP.''',
"5911": "Hę. Rozpakowali warstwę, co? Ci zdaje się słabną, im więcej warstw zdejmiecie.",
"5912": '''„- Powinni byli nukleować tę część wieki temu. Stary, nienawidzę fillerów...
„- Pamiętasz, dzieciaku? To nudne «odcinki wypełniacze» budują albo burzą dramatyczny punkt kulminacyjny każdej historii! Setup i payoff, rozumiesz?
„- Tato... Czyż odcinki wypełniacze nie są trochę old-school...?''',
"5913": '''„- Tato! Myślisz, że tamci faceci też mogą być Rodziną?
„- Eh...? Ja... chyba nie? Czemu pytasz, dzieciaku?
„- Bo nagle wyglądają hella naładowani... Jakby aktywowali swoje tatuaże tak jak my, albo coś. Dziwne...''',
"5914": '''„- Smęcą jak potwór z debuffami ułożonymi aż do nieba... Hej, dzieciaku. Pamiętasz, co tata zawsze każe ci robić, gdy razem robimy rajdy?
„- Hehe... Odpalić pełną rotację bursta, zanim okno buffa opadnie!!''',
"5915": '''„- Co oni tam z tyłu wyprawiają—próbują mnie zwabić, co? *huff* Jam jest <i>tamtym jedynym</i> Matthiasem! Naprawdę myśleliście, że wpadnę w ten marny sid?
„- Jak mówiłem, tato... To przecież nie ty sterujecie ich kontem...''',
"5916": "Nadchodzi...! Faza ulta na party wipe!",
"5917": '''„- Yo, dzieciaku! Chodź tu, zerknij na to!
„- Hę? Co to?
„- Tata przyniósł do domu—hup!—ekscytujący mały projekt-pracę domową, do zrobienia razem!
„- Czy to mikrofon...? Nie ma cholerniej mowy... Robię swój debiut idola pop?!
„- ... Co? Nie, to nie to w ogóle...''',
"5918": '''„- Bwahahaha! Mam ich! Co powiesz, dzieciaku? Czy tata gra na poziomie pro-gamera, czy co?
„- Hmm? Uh, ale to przecież nie ty sterujecie ich kontem, tato...''',
"5919": "To dokładnie jak w sezonie 2, odcinku 4 «Iron Host: The Animated Series»...! Ledwie zamierzacie odpuścić protagonistę, którego <i>myśleliście</i>, że umie tylko bić się w pojedynkach jeden na jednego, on w końcu przebudza swoją prawdziwą moc, i...",
"5920": "Ha! Bullseye! Jak to, dzieciaku?!",
"5921": '''„- Widzisz to, dzieciaku? <i>To</i> dopiero nazywam slasherem—prawdziwym thrillerem! Dajcie krwi! Dajcie gore! Dajcie akcji!
„- No tak, ale czy nie powinno być w historii więcej niż tylko hack-and-slash? Badassowy lore Fixerów, może... Eeek!!
„- ... Nie musimy już mieć więcej «lekcji mediowych», prawda?''',
"5922": '''„- Cholera... To dopiero ruch!
„- Uh, tato...? To nasi ludzie oberwali.
„- Jak to «nasi ludzie», dzieciaku? Nie ma tam ani jednego «naszego człowieka»! Po prostu badass, nic więcej... Cholera...''',
"5923": "Tak, czasem zostaje się ugotowanym, ale to tylko chwilowe. Wielka sprawa... bohaterowie obrywają na początku walki—by zablokować następną chwilę i trafić w arc comebacku! To jest, jakby, klasyk!",
"5924": '''„- Nadciąga! Arc kryzysu! «W końcu, odwiecznie wzywane zagrożenie zstępuje! Czy dadzą radę?!»
„- Nie ekscytuj się jeszcze, dzieciaku. Te seriale czasem skaczą prosto z arcu kryzysu do sad endingu, nigdy nie docierając do punktu kulminacyjnego.''',
"5925": "Hmm... Dziwne, gry, w które grałem, zawsze miały postaci healerów... Czyż ci faceci nie mają jednego? Jak do diabła sprawa się dzieje, najpierw spam heal, a potem reszta.",
"5926": "To było sprawne.",
"5927": "Poprawnie wychwyciliście podatny punkt.",
"5928": "Każda decyzja, jaką podjąłeś w tej bitwie, okazała się trafna. W związku z tym oczekuję z niecierpliwością następnego rozstrzygnięcia, Kierowniku.",
"5929": "Podstaw do rozstrzygnięcia jest niewiele, lecz jeśli mam wyrazić stanowisko subiektywne... Myślę, że warto dokończyć tę bitwę, Kierowniku.",
"5930": "Grzesznik został powalony. Może wymagać ochrony.",
"5931": "Grzesznik został zabity. To niepożądana strata.",
"5932": "Racjonalność tej pomocy jest... trudna do pojęcia.",
"5933": "Cierpienia, które musimy dźwigać, przybyło.",
"5934": "Głaz jedynie znów stoczył się w dół. Za wcześnie, by uznać, że zawiedliśmy. Czy wspinacie się ponownie, Kierowniku?",
"5935": "Dobrze zrobiliście, Kierowniku.",
"5936": '''Ja po prostu dam z siebie najlepsze w powierzonym mi obowiązku, jak zawsze.
Kierowniku... czy dajecie w tej chwili z siebie wszystko?''',
"5938": "Zostaje niewiele czasu. Jeśli trudno podjąć rozstrzygnięcie, możecie powierzyć je mnie.",
"5939": "Jeśli tamta metoda była wam przyjemna, nie powinno być problemu.",
"5940": "Nieefektywność nie znaczy, że jest to złe. Nazwanie czegoś «nieefektywnym» jest w sobie ćwiczeniem subiektywności.",
"5941": "Zgadzam się, że to bolesne i uciążliwe. Mimo to, w tej zaciekłej bitwie... Sprawia mi to przyjemność.",
"5942": "Wrogowie pochwiani.",
"5943": "Część wroga została zniszczona.",
"5944": "Tłumienie wroga przebiega gładko. Skoro rozbiliście część, wypada ułożyć następny plan na bazie oceny jej właściwości, Kierowniku.",
"5945": "Świat nigdy ani razu nie wymknął się nierozumności. Teraźniejszość nie będzie inna.",
"5946": "Chyba oszaleli.",
"5947": "Choć sytuacja leży poza naszym doświadczeniem i pamięcią, jeśli pogrążycie się w teraźniejszości, będziecie w stanie ją pojąć.",
"5948": '''2 drgania z podłogi po lewej. 31 spojrzeń omiata nasze podatne punkty.
Kierowniku, skoncentrowany szturm nadciąga.''',
"5949": "Grzesznik #5, Meursault. Rozpoczynam nagrywanie. Odrębny rozkaz nie został wydany, lecz zawsze chciałem spróbować, gdy nadejdzie moja kolej.",
"5950": "Wróg został zlikwidowany.",
"5951": "Grzesznik zlikwidował wielu wrogów.",
"5952": "Zadano obrażenia krytyczne.",
"5953": "... Wrogowie wciąż zachowują wolę walki.",
"5954": "Niestety, Kierowniku, kilku Grzeszników zostało rannych.",
"5955": "Oceniwszy to doświadczenie, uważam, że nasza ogólna strategia wymaga rewizji... Co myślicie, Kierowniku?",
"5956": "Teraz należałoby przewinąć zegar, Kierowniku.",
"5957": "Jeśli jesteście zbyt wyczerpani, by przewinąć zegar, rekomenduję przerwanie dowodzenia, wycofanie się i odpoczynek.",
"5958": '''„- Oho, więc tak się ogarnia coś takiego. Zanotuję to...
„- Co ty tam bazgrolicze, Mika? Odpuść to sobie, bo tu chodzi o nastawienie, dzieweczko~''',
"5959": '''„- Kaaah~ To właśnie lubię zobaczyć! Toast za to, ludzie!
„- Nieźle, trafiliście ich prosto w bolesne miejsce.''',
"5960": '''„- Początkowo niewiele obiecywali, ale...
„- Tak, naprawdę odwrócili losy tej bitwy.''',
"5961": '''„- Jeden z waszych sojuszników nie ma się najlepiej.
„- Trzymajcie na nich oko, na wszelki wypadek.
„- Odczekajcie chwilę, ludzie. Mam dokładnie to, czego potrzebujecie, gdzieś... tutaj...''',
"5962": "Mm... Chyba niektórych strat nie da się uniknąć.",
"5963": '''„- Hej, chyba to urządzenie wskazuje, że sprawy idą dobrze.
„- Nie potrzebuję tego maszynowego bajeru, by mi mówić! Jestecie w wielkim rytmie, ludzie!''',
"5964": '''„- Czy, uh... stało się coś złego?
„- Kłótnie w robocie zdarzają się cały czas, co? Cóż... Całkowicie rozumiem!''',
"5965": '''„- Ok! Ruszajmy, dobrze?
„- Ugh, tu ciasno jak diabli! Nie mogę po prostu dołączyć do nich w polu?
„- Może się trzymajmy kontraktu, Siostro...?''',
"5966": '''„- Spokojnie! Ci łobuziaki to nie problem, ok? Zetrzeć ich z podłogi~!
„- Czyż nie robicie tego zbyt lekkomyślnie...? Nie znaczy, że to nie wy jesteście w polu, ale jednak...''',
"5967": '''„- Woah, daj mi odłożyć kubek na sekundę. To mocna jazda!
„- Serio...? Ich życie wisi na włosach! Przestańcie zachowywać się, jakbyście przybyli oglądać mecz.''',
"5968": '''„- Czyż to naprawdę był najlepszy ruch, jaki przychodził wam do głowy...?
„- Nie zrobi się omletu bez rozbicia jajek, Rain. Myślcie o dużym obrazie.''',
"5969": '''„- Mm... To było dość nieefektywne, ale chyba nie zawsze można być w 100% sprawnym.
„- Czyż nie—
„- Siostro... proszę, zamknij za zamkiem.''',
"5970": '''„- No, wszystko poszło na łajno, co nie? To okej! Wciąż możecie się podrapać z powrotem!
„- Siostro, proszę... Co pomyślą nasi klienci, gdy to usłyszą?
„- O boże...''',
"5971": '''„- Ooh~ Wszyscy wyglądają pijani jak diabli! Popatrzcie na nich, chwiejących się z boku na bok...
„- ... Wątpię, by naprawdę byli *pijani*, ale... to dobra okazja.''',
"5972": '''„- Naprawdę zniszczyli tę część!
„- Kaah~ To trafiło w punkt~!''',
"5973": '''„- Chyba rozbicie tej części załatwiło sprawę. Teraz mogą oddychać swobodnie.
„- Yep. Nie trzeba się martwić o żadne niebezpieczeństwo z tej rozbitej części.''',
"5974": '''„- Ooh, podoba mi się ich energia~ Myślicie, że wpuszczą mnie na imprezę?
„- Siostro. Oni są naszymi wrogami.''',
"5975": '''„- Wszyscy wyglądają dość przyduszono... To wasza szansa.
„- Tak, jakby ktoś tam umarł!''',
"5976": '''„- Mika. Czy tylko mnie, czy oni chyba szykują się, by wypalić skomplikowany ruch?
„- Tak. Lepiej by przejrzeli informacje zebrane w trakcie walki i wywnioskowali, co wróg szykuje.''',
"5977": '''„- Oh, słyszę dzwonki alarmowe. Coś wielkiego nadchodzi.
„- Tak... Czuję, że coś się w nich zmieniło.
„- No nie? Jest strasznie cicho... Jakby miało zaraz padać, czy coś.''',
"5978": '''„- Uh... więc, by wyjaśnić ten kontrakt...
„- Mika, chyba nagrywarka już kręci.
„- Hę?! N-nie, ona wciąż jest pijana jak świnia—
„- Tu chodzi o nastawienie, ludzie! Ruszamy!''',
"5979": '''„- Po jednej rzeczy naraz, co? I nim się obejrzyicie, wszystko się skończy~
„- Czy nie byłoby miło, gdybyś chlapała tylko jedną butelkę naraz...''',
"5980": '''„- Hyah, to dopiero sprytna technologia, co?
„- Gdybyśmy mieli dostęp do takiej techniki... moglibyśmy brać o wiele więcej kontraktów dziennie.
„- I ona opustoszałaby dokładnie tyle samo więcej butelek wina...''',
"5981": '''„- To dopiero «śmiała decyzja», jakbym nigdy nie widział, panie i panowie!
„- Kim ty jesteś, komentatorem sportowym...?
„- Ok, ale to *była* dobra decyzja.''',
"5982": '''„- To było świetne! Ja sama jestem rozpędzona.
„- Jeszcze kilka potyczek takich jak ta, a to kwestia czasu, zanim złapią wygraną.''',
"5983": '''„- Whewie, chyba słyszałem, jak ziemia pękła, czy coś...
„- Czujnik wyjścia chwilowo się przeciążył... Czy będzie z nimi okej?''',
"5984": '''„- To było dość dewastujące uderzenie...
„- Zastanawiam się, czy w ogóle mają narzędzia, by odnowić tyle obrażeń.
„- No cóż, niczego nie naprawi odrobina śliny i odrobina zaparcia się przy—
„- Siostro, cii...''',
"5985": '''„- Au, to wyglądało...
„- Tak, to wyglądało dość śmiertelnie.''',
"5986": '''„- Wszyscy wyglądają mocno poturbowani... może rozważyć odwrót?
„- ... Wszystko poszło na łajno, co nie?
„- Siostro, proszę...''',
"5987": "Bardzo dobrze! Teraz wiemy, jakiej potrawy nasi wrogowie naprawdę nienawidzą.",
"5988": "Dobrze, porządnie ich wyczyściliśmy. Teraz czas, by ich wypolerować do blasku.",
"5989": "Jesteśmy po zwycięskiej stronie. Uh, nie miałem na myśli, że wolno wam chrupać biszkopty w środku walki!",
"5990": "Nie, jeszcze nie czas na sen. Właściwie jest, byśmy czuwali przytomni, dopóki Pan nie uda się na spoczynek, nieprawdaż?",
"5991": "Kontrakt jednego z Butlerów został rozwiązany. Wiele się napracowałeś. Pan nie dowie się o twojej ofierze... ale ja zapamiętam cię.",
"5992": "Och! Możemy dobrze wykorzystać ten efekt, nie sądzicie?",
"5993": "Wytrzymaliśmy wichurę Wuthering Heights, prawda? To z pewnością nas nie złamie.",
"5994": "No, więc. Ustawmy się w szyki! Upewnijcie się, że wasze przybory są dobrze wypolerowane, sprawdźcie zagniecenia w strojach... Gotowi? Wtedy niech zacznie się wielkie sprzątanie domu!",
"5995": "Skończmy to zadanie, zanim Pan tu przybędzie. Tyle jest do zrobienia! Musimy rozpalić kominek, przygotować jedzenie i zadbać, by dom był przychylny, nieprawdaż?",
"5996": "Jeden z Butlerów zachwiał się niemiłosiernie. Czy ktoś nie pójdzie i nie zafunduje im porządnego masażu barków, by ich rozbudzić?",
"5997": "To nie wydawało się zbyt skuteczne, prawda? Pamiętajcie, co mówiłem: Butlerzy muszą zawsze uważnie obserwować swoich wrogów.",
"5998": "Niebiosy, chyba sprzątaliśmy złe pomieszczenie. Zwróćcie uwagę jak trzeba, i spróbujmy jeszcze raz.",
"5999": "Wrogowie nieco pobudzili swoją pewność siebie... Nie okazujcie im słabości; patrzcie im prosto w oczy. Z gracją, lecz z przekonaniem.",
"6000": "To naprawdę pora na senne smaczki, nieprawdaż! Zafundujmy im najlepszy i ostatni sen, jaki kiedykolwiek zaznają. Musimy wypaść lepiej niż ostatnim razem.",
"6001": "Bardzo dobrze! To było czyste cięcie części. Wymieciemy resztę, dobrze?",
"6002": "Wróg ma rozbite części. Uporządkujmy resztę, tak? Będzie to czuć ulgą, obiecuję.",
"6003": "Hm? Wyglądają osobliwie ożywieni. Czyż zaparli sobie herbatkę, gdy nie patrzyliśmy?",
"6004": "Hm. Wszyscy są obsypani jakimś dziwnym pyłem... Wrzućmy ich wszystkich więc do kosza, hm?",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ann = [r for r in entries if r["fam"] == "Announcer"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ann:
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
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_61.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
