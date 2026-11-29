# -*- coding: utf-8 -*-
# fala4 parts_102: RPGSystem 135 seq (15471-15610) — Hala Mebli: lampa EN 1:1 (4 000 gałek),
# Happy Closet EN 1:1 (rozdawanie ubrań, serce), Meble (Furnishings) EN 1:1, colección DQ,
# „kewl~” EN 1:1, paznokieć stopy/język, wefiksacja (infixation), U-u-spokójcie się.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_102.json"
LO, HI = 15471, 15610

RAW = {
"15471": "Fuhu, prawda?",
"15472": "Ale... Nie wiem, które pytania są uciążliwe. I wciąż chcę pytać, bo jestem ciekawski.",
"15473": "Co mam robić?",
"15474": "Hmmm~ Pytania zwykle stają się uciążliwe, gdy nie chcemy wywoływać zamieszania, więc... Ah, jak wam się podnoszenie ręki przed zadaniem czegoś?",
"15475": "... Zanadto dużo roboty.",
"15476": "Przyznać się muszę, 'tis nie metoda zawsze odwzajemniona... Lecz z cichym wytrwaniem, dobrym duchem wnet ujrzy się twe wytrwałe ramię! Najcudowniejsza z metod, nie rzeczesz?",
"15477": "Radzę ci przeciw odpowiadaniu na pytania pytaniami, nieważne jak ciekawski byś był—gdyż czynienie tego w nadmiarze może siać nasiona kłopotów.",
"15478": "Choć ciekawość jest istotnie godną pochwały cechą, niestety, są czasy, gdy trzeba się powstrzymać.",
"15479": "Ale czemu...?",
"15480": "Don Quixote na moment popadła w tysiecybicowe spojrzenie.",
"15481": "Choć mówić mogę z niczego innego, jak tylko z mego doświadczenia, pytanie za pytaniem może przywołać pałkę młodego Heathcliffa, by trzepa—mmmpph!!",
"15482": "... Podczas gdy to <i>może</i> być powód...!",
"15483": "... zwykle dlatego, że niektóre pytania są, z natury, uciążliwe do odpowiedzenia. Możesz urazić cudze uczucia, zadając pytania takie jak te, i... nawet zrobić się odrobinę niezręcznie.",
"15484": "... To... dziwne.",
"15485": "Czy „rzeczy” nie wolno być „niezręczną”?",
"15486": "<i><b>H-AAAAARK!!</b></i> Czy ty jesteś panem tej hali?!",
"15488": "H-hark...?",
"15489": "Ciekawe, czy nie zdołają mówić?",
"15490": "Pwie rozpostarło ubrania, które niosło, przed lampą podłogową.",
"15491": "U-u-spokójcie się! Wszystko zostanie rozdane we właściwym czasie!",
"15492": "<Wróćmy do Happy Closet i... wybierzmy trochę ubrań.>",
"15493": "Erm...",
"15494": "Popatrzcie! Stroje wybrane najnajborniejszymi rękami młodego Pwie tu!",
"15495": "Przyznać się muszę... ta sztuka nie jest zupełnie zestrojona z moim własnym zmysłem estetycznym...",
"15496": "Ack!",
"15497": "... Jednakowoż, skoro wszyscy jesteście niewątpliwie prawdziwymi estetami, którym zdołało rozpoznać moją przygniatającą magnificencję wewnątrz Hali Mebli... Ufam, że za tym wyborem mody kryła się jakaś apokryficzna filozofia. Założę... to, więc tak...",
"15498": "Ubraliście ten zardzewiały stary lampa w strój?! No bez kitu, on jest z mody od zawsze, ziomki! Zróbcie też mnie, zróbcie też mnie! Przystrójcie mnie!",
"15499": "Ubierzcie mnie, a pozwolę wam kupić mnie po przystępnej cenie!",
"15500": "On ma to tak dobrze. Niemal żadne światło słoneczne nie dochodzi do nas tam z tyłu... Dajcie też i nam <i>coś</i>...",
"15501": "Jeśli nie zrobicie tego, to my...\\nJeśli nie zrobicie tego, to my...",
"15502": "Oni wszyscy...",
"15503": "... próbują coś nosić. Czemu...?",
"15504": "Skądże to pytasz? Ano, to po to, by przyśpieszyć bicie serca przez przywdziewanie stroju najbardziej prędkiego!",
"15505": "Oni mają nadzieję zostać przypiętymi.",
"15506": "Noszenie stroju jest zarazem natychmiast rozpoznawalną metodą samoekspresji <i>i</i> wefiksacji.",
"15507": "... Mm, całkiem interesującego werbalizmu użyłeś, by wyjaśnić, jak indywidualistyczna ekspresja prowadzi do elektryzującego ekscytowania, młody Meursault...",
"15508": "Nie chcesz mieć ubrań takich jak oni, Pwie?",
"15509": "Nie, to, czego chcę...",
"15510": "To, czego chcę, to...",
"15511": "Pwie urwało, pochłonięte myślami.",
"15513": "Ah, cóż. Prawdziwie, c-czego szukamy, to—",
"15514": "Mogę skrzypieć odrobinę—ostatni klient, który mnie oglądał, niestety był szorstki rękami. Lecz nie martwcie się. Moje funkcje nie są ani odrobinę naruszone. ",
"15515": "Chodźcie, poczujcie miękkość mego ciała. Czemu by nie spróbować mnie rozświetlić teraz, młodzi koledzy?",
"15516": "N-nie, nie martw się. Prawdziwie, to po prostu, żeś ty pierwszy złapał moje oko—",
"15517": "Złapałem twe oko, no?",
"15518": "No no no... Czyż to nie dodaje otuchy? To może znaczyć tylko, że jestem wyraźnie inny pod względem kompozycji w porównaniu do reszty pospolitej hołoty na ekspozycji tu!",
"15519": "Przypadkiem, że tak. Jest tu dość oślepiająco jasno, gdzie ty stoisz, istotnie.",
"15520": "Ktoś z tak bystrym okiem do estetycznych szczegółów na pewno będzie skory kupić mnie, hm?",
"15521": "Jestem twój za bardzo rozsądną cenę 4 000 gałek ocznych. Skandalicznie niedowyceniony jak na niedopasowaną przytulność, jaką moje oświetlenie daje, gdyż tak rzekłbym sam.",
"15522": "Nie jesteśmy tu, by cię kupić. Jesteśmy tu jedynie, by rozdzielić sztuki odzieży wzięte z Happy Closet mieszkańcom Hali Mebli.",
"15523": "T-to lampa, czy człowiek? Zaiste, kłopotliwa zagadka istotnie...",
"15524": "Ah. Mówicie o panu Hali Mebli.",
"15525": "Nie wiem nawet, czy niosą cokolwiek, co pasowałoby do mego stylu... No, zobaczmy, co mi przyniesiono.",
"15526": "Hmm... to na pewno zagadka. Czyż to nie zależy od tego, jak na to patrzymy?",
"15527": "Potrzebujecie jedynie uważać każdy byt tu za klienta, produkt, sprzedawcę i Mannequina zarazem.",
"15528": "<Dobrze... Zacznijmy od dania temu facetowi trochę ubrań.>",
"15529": "Hark, łaskawy Panie!",
"15530": "Aha. Klienci.",
"15531": "Czy kupicie... Czy kupicie mnie?",
"15532": "Choć moje zgięte plecy mogą dać wam na początku wrażenie złej postawy, to w fakt moja siła—subtelne połączenie wysokości i kąta zapewnia, że każdy klient w poszukiwaniu odpoczynku będzie najstosowniej oświetlony.",
"15533": "Gdy rozważaliśmy, co zrobić z Meblami, Pwie urwało kilka kawałków błahostek Happy Closet.",
"15534": "Wydawało mi się, że bardziej z ciekawości niż z łakomstwa—Pwie obserwowało Happy Closet starannie, próbując zobaczyć, czy zareagują w jakiś sposób.",
"15535": "Jeśli podzielisz... będziesz pusty.",
"15536": "Jesteś... okej z tym, by stać się pustym...?",
"15537": "Gdy się zbliżamy, ten, którego zowią „Happy Closet”, rozpina raz jeszcze swoje ciało.",
"15538": "<Naprawdę nie chcę tego robić znowu, ale... rozdzielmy najpierw przedmioty Happy Closet Meblom.>",
"15539": "<Nie powinni mieć z tym problemu, prawda? Meble dostają, czego chcą, a my możemy wyrwać serce Happy Closet... uczciwa zdobycz dla wszystkich.>",
"15540": "I tak jak widzieliśmy wcześniej, jest tam asortyment drobiazgów i części ludzkiej anatomii zwisających wewnątrz.",
"15541": "Hoh... Czyżby to był... twój sposób parley? Ah, widzę! Przechwalasz się swoją colección, przypadkiem?",
"15542": "Albo... może proszą nas, byśmy zabrali je z sobą.",
"15543": "Przeprowadziłem dokładne przeszukanie, lecz nie zdaje się być „czerwonego odłamka serca” wśród ich kolekcji.",
"15544": "Kramarka butów rzeczywiście mówiła, że oni są duszą dającą... Może już to podarowali?",
"15545": "<Możliwe, ale...>",
"15546": "<... Myślę, że będziemy musieli wyrwać im serce jak robili to Meble ostatnim razem.>",
"15547": "... Jest wiele oczu na nas, Kierowniku.",
"15548": "Natychmiastowe próbowanie usunięcia serca Happy Closet najprawdopodobniej sprowokuje Meble do atakowania nas.",
"15549": "Pwie zabiera jeszcze kilka przedmiotów z ich ciała, lecz oni wciąż się nie poruszają. Dopiero gdy odeszliśmy przyzwoitą odległość od nich, złożyli się z powrotem.",
"15550": "Czymże może być to miejsce...?",
"15551": "Wygląda na to, że sprzedają tu meble.",
"15552": "<Wciąż tak ciemno... i upiornie cicho.>",
"15553": "Przenoszenie się do ostatniej znanej lokalizacji Happy Closet.",
"15554": "<... Myślę, że będziemy musieli wyrwać im serce jak robili to Meble ostatnim razem.>",
"15555": "... Zamknięty. Nie lubicie otrzymywać rzeczy?",
"15556": "Czemu nie mówisz? Frustrujące.",
"15557": "Rozważcie, proszę, że ich imię brzmi „Happy Closet”! Przypadkiem akty dobroczynności są tym, co daje im szczęście!",
"15558": "Albo może to „szczęście” Happy Closet nie jest ich wcale. Może należy do innych Mebli.",
"15559": "Nadane imię to, w końcu... zwieńczenie życzeń tych, którzy je nadali.",
"15560": "Happy Closet, jak zowiali go inni, otwiera się na nas raz jeszcze.",
"15561": "Chcecie wziąć to...?",
"15562": "Więc... ciekawe, czego szukają inne Meble?",
"15563": "Hm... To będzie na nasz wybór. Dobry Closet, czy pozwoliłbyś nam zabrać od ciebie kilka naraz?",
"15564": "Happy Closet wciąż się nie porusza.",
"15565": "<... Nie jestem zupełnie pewien, czy to dobry pomysł, by dalej rozdzielać ubrania, patrząc na to, co stało się ostatnim razem...>",
"15566": "Jeśli wolelibyście postępować bardziej gwałtowną metodą—",
"15567": "<Nah. Nie wchodźmy w niepotrzebne bójki, gdy mamy z sobą Pwie.>",
"15568": "Czemu zawsze rozdajesz rzeczy...?",
"15569": "Czy ty nie masz... zachcianek?",
"15571": "Co was tak długo?! Moje kości marzną z braku deco!",
"15572": "Oczywiście, że mam. Potrzebuję tego, by sprzedawać z premią.",
"15573": "A gdy sprzedasz z premią... to co?",
"15574": "Cz—sprzedawanie z premią to dobra rzecz sama w sobie! Tak mówi każdy!",
"15575": "P-przeprosiny, dobry kolego, Czego ty potrzebujesz?",
"15576": "Chcę paznokieć stopy! Paznokieć stopy na moim kapeluszu! Będę tak elegancki z paznokciem stopy na kapeluszu!",
"15577": "Paznokieć stopy... Czyżby to był paznokieć stopy, którego ty szukasz, przypadkiem?",
"15578": "Niebiosy... Czy zgubiłeś swoje oczy na podeszwach stóp?! Spróbuj umieścić je tam, gdzie możesz je widzieć!",
"15579": "To wygląda tobie jak paznokieć stopy? To ewidentnie język!",
"15580": "Ah...! Czy ja nie miałem niemal tej samej wątpliwości co ty, Dostojny Kierowniku Esquire? Niechętnie mi to rzec, ale ty istotnie nie masz oka do estetyki mody!",
"15581": "Ale... to całkiem zgrabny język, przyznaję. Będzie całkiem dobrze pasował do mojego światła.",
"15582": "O jejku, mam nadzieję, że sprzedam się za wysoką cenę...",
"15583": "Czy ty... naprawdę <i>potrzebujesz</i> tego?",
"15585": "*ziewnięcie* Tak chce mi się spać...",
"15586": "Będę potrzebował czasu, by się przyzwyczaić do tej puchatej przytulności... Dam... uhm... wam zniżkę 200 gałek ocznych, gdy będę w pełni zaaklimatyzowany. Znak mojej wdzięczności.",
"15587": "Lepiej, żebyście mnie kupili, okej?",
"15588": "Nie wyglądasz ani odrobinę inaczej...",
"15589": "Zamknij swoją małą gębę, dzieciaku. I tak nie miałeś zamiaru mnie kupić...",
"15590": "Czemu ja muszę być obudzony...?",
"15591": "Witaj, jaki strój byś chciał?",
"15592": "Znaczy, to oczywiste, nie...? Coś pięknego, żeby ktoś wkrótce mnie kupił... Ah, wiem... Chcę ciepły i puchaty płaszcz, żebym mógł zdrzemnąć się prosto z powrotem, jak tylko mnie sprzedadzą...",
"15593": "Jasne, proszę bardzo—",
"15594": "... Co chcesz, żebym z tym zrobił? Narzuć to na mnie.",
"15595": "Myślisz, że mam się trudzić dźwiganiem siebie, by się ubrać? Masz pojęcie, jak bardzo chce mi się spać?",
"15596": "<... Jak zawsze, co?>",
"15597": "Oh, haha... Proszę bardzo. Jak to?",
"15598": "Tak miło... Tak miło. Możesz iść.",
"15600": "Podoba mi się, że przynosicie mi dobre rzeczy z własnej woli, moi ziomki.",
"15601": "Ech, jednak nie tak <i>kewl~</i>, co?",
"15602": "Dla mnie to odpada, moi ziomki. Chcę, by mój kupiec był całkiem <i>kewl~</i>.",
"15603": "Co znaczy być „kewl”...?",
"15604": "Być <i>kewl~</i> znaczy być <i>kewl~</i>, ani mniej, ani więcej.",
"15605": "To znaczy stać się chłodniejszym. Bardziej pędzącym, bardziej godnym podziwu.",
"15606": "Naprawdę? Wtedy wy, Meble, nie jesteście tak <i>kewl~</i>.",
"15607": "Nosząc coś, co okradłeś z innych...",
"15608": "Wiesz, jak to ująłeś... Przyjęte. Ale będę <i>kewl~</i> i po prostu wygładzę to na gładko.",
"15609": "Wy musicie być tymi całkiem <i>kewl</i>~ rodzajem klientów.",
"15610": "Dziękuję za wasze łaskawe słowa. Proszę—który byście chcieli?",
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
print(f"parts_102.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
