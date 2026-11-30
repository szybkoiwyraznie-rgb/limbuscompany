# -*- coding: utf-8 -*-
# fala4 parts_200: EGOvoice 6769-6861 (minus pool: 6794, 6823, 6824, 6826, 6849, 6850, 6852).
# Numeracja 200+ = EGOvoice (tl_input_50..69 to Announcer — osobna praca). Źródło: scope.json (kr/en real \n).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_200.json"
LO, HI = 6769, 6861

RAW = {
"6769": "No dalej, Stubbles... Otrząśnij się!",
"6770": "Pozostań na chwilę zamarznięty, Greg!",
"6771": "Faust... stworzy okazję.",
"6772": "Sinclair... pozostawiam resztę tobie...!",
"6773": "Odroczyć to chcę, tę mgnienie okazji...!",
"6774": '''Oto nasza szansa, by giermkiem służyć Fixerowi Koloru!
Ruszajmy, Rocinante!!''',
"6775": '''Związałem wroga, Zarządco. Ten manewr,
choć na krótko, obniży ich skuteczność bojową.''',
"6776": "Płynąca rzeka zmyje nawet ognie piekieł.",
"6777": '''Tutaj temu położę kres, Wykonawczy Zarządco.
Strzał z bliska!''',
"6778": "Aktywacja E.G.O",
"6779": "Galopuj, Rocinante! Sprawiedliwość zwycięży!",
"6780": "Naprzód, Rocinante! Raz za razem, dopóki sen nie znajdzie się w naszym zasięgu!",
"6781": "Weź i to na dokładkę!",
"6782": "Ho! Porazę ich wszystkich prądem!!!",
"6783": "Pozdrowienia!!!!!! Zaklinam cię, byś spróbował tej zupy!!!!",
"6784": '''Teraz, wypowiedzmy życzenia!
Życzę, by ten kamień uderzył cię celnie i chętnie!''',
"6785": "Jaki kolor dostrzegają twe oczy w tej elektrycznej iskrze?!",
"6786": '''Nasiąknięty krwią wszystkich... tak...!
Kwitnij w euforii, kwitnij! O, kwitnij!''',
"6787": "Heheh! Pełen jesteś życzeń... Które z nich pragniesz widzieć spełnione?!",
"6788": "Słuchaj mnie, ty, co jesteś błękitniejszy niż sprawiedliwość i bardziej szkarłatny niż miłość…",
"6789": "W imię tych zakopanych w przeznaczeniu…",
"6790": "Składam tę przysięgę światłu.",
"6791": "Dostrzeż plugawe istoty, które stają przed nami…",
"6792": '''Niech twoja siła złączy się z moją,
byśmy mogli ofiarować wszystkim potęgę miłości…''',
"6793": "Przegrałeś! A zasady to zasady... Więc natychmiast oddaj swe ramię!",
"6795": "…Zgnieć ich.",
"6796": "Ewerrgh… S—Skosztuj odrobinę…",
"6797": "Musisz życzyć... z całego serca... Inaczej... nieszczęście... spadnie na ciebie...",
"6798": "Proszę, przestań... przestań mi zabierać rzeczy...",
"6799": '''Nie znacie naszego pragnienia! Wezmę waszą krew, jeśli muszę...
i... i rozkwitnie... jej szkarłat coraz głębszy!''',
"6800": "Huuh... nadzieje, pożądania, wszystkie te udręki zostaną złamane...! A ja wyzwolę cię spod ich jarzma!",
"6801": "Do plugawych istot, które stają na mojej drodze…",
"6802": '''Nngh... istoty, które nie są ani dobre, ani złe,
istoty, które zasługują na usunięcie...''',
"6803": "Ukażę im wielką potęgę miłości…",
"6804": "Hah. Nic z tego nie ma znaczenia.",
"6805": "Ktoś musi wcielić się w rolę łotrzyka. I to jesteś ty.",
"6806": "Jestem wybrana… Nie jestem jak wy… Jestem inna!!!",
"6807": '''Przyjaciel! Przyjaciel przyszedł!
Patrz, ja... ja pokażę nożyczki, a ty co wybierasz?''',
"6808": "Są wątpliwości, które nie chcą ustąpić. Ale… nie wolno nikomu zadawać pytań.",
"6809": "Możesz już przestać galopować.",
"6810": "Jaką przygodę moglibyście przeżyć, z tak kruchymi duszami?",
"6811": "Bez względu na to, jak niemożliwe by to nie było...",
"6812": "Aż dotrę do tego snu...",
"6813": "Będę pędzić naprzód, aż—",
"6814": "Ejże... Będę galopować naprzód, niezlomny, nieustępliwy do samego końca!!",
"6815": "Ale... Yoshihide...",
"6816": "...Gdybyś naprawdę chciał wygrać, powinien był dobyć tego miecza!",
"6817": "Powiedzę wprost, państwo. Naprawdę imponujecie, że zepchnęliście mnie aż tutaj.",
"6818": '''Czujcie się wyróżnieni, że stojicie przede mną, albowiem wy...
...jako pierwsi ujrzycie potęgę tego Bolusa.''',
"6819": "Z utęsknieniem czekałem",
"6820": "Z rozpaczą pokładałem nadzieję",
"6821": "Ponad wszelką miarę winiłem",
"6822": '''Iż i ten moment...
ma zostać odcięty.''',
"6825": "Radość",
"6827": "Moje imię... to Quixote!",
"6828": '''Ja, Don Quixote, oświadczam na mocy mojego honoru:
ta włócznia zakończy ten pusty, niedojrzały sen!''',
"6829": '''A ja, Sancho, oświadczam na mocy mojego honoru:
ta włócznia zakończy ten gnijący, próżniaczy sen!''',
"6830": "Nazywam się Sancho!",
"6831": "Całkowita i doszczętna...",
"6832": "Eksterminacja!",
"6833": "Aktywacja Umiejętności",
"6834": "Nie, musisz cierpieć bardziej!",
"6835": "Nawet nie zasługujemy na to, by oddychać tym powietrzem.",
"6836": "Przyjmij tę nędzną śmierć.",
"6837": "Gdzie jesteś...? Przyjdź w moje objęcia, Catherine!",
"6838": "Heathcliff!",
"6839": "Gdzie... gdzie jest... Słyszę twój głos. O, proszę...",
"6840": "Obyś obudziła się w męce, moja droga Catherine.",
"6841": '''Proszę, Catherine. Pokaż się przede mną i rozedrzyj mnie na pół.
Pozwól mi patrzeć ci w oczy, gdy dogorywam.''',
"6842": "Jaka obrzydliwość.",
"6843": "Żaden odpoczynek nie będzie na nas czekał.",
"6844": "Chwila ruiny jest bliska.",
"6845": "Niech wszyscy wiją się w najgłębszej przepaści cierpienia!",
"6846": '''Jestem Kapitanem tego Jeziora... tego Miasta...
Uchwycę serce tej bestii i utnę zło u samych korzeni!''',
"6847": '''Gdy tracisz swój szlak z oczu,
gdy już nie wiesz, którą drogą iść...''',
"6848": "Przewodnik wskaże ci drogę,",
"6851": "Osłoń mnie!",
"6853": "A teraz mnie broń!",
"6854": "Początek Fazy",
"6855": "No teraz — rzeźb się w moim zastępstwie!",
"6856": "Wreszcie nadszedł czas, drodzy marynarze!",
"6857": "Tak... Rozbij moje serce i przebij mi czaszkę, Ishmael!",
"6858": "Kto raz Ahabem... ten Ahabem na wieki...!",
"6859": "Faust zna wszystkie rezultaty.",
"6860": "Ta bitwa zakończy się zwycięstwem.",
"6861": "Przebij… aż do najgłębszych otchłani serca…",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ego = [r for r in entries if r["fam"] == "EGOvoice"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ego:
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
print(f"parts_200.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
