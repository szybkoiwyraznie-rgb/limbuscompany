# -*- coding: utf-8 -*-
# fala4 parts_78: BgmLyrics 68 seq (MaouHeath — pieśń Canto VI Heathcliff/Catherine:
# plamy fioletu = fiołki Catherine, Delete→Usuń zgodnie z pool 12201, „With your hand/
# Do what must be done”; 12195/12201 w poolu — pominięte; 1 os. męski Heathcliff →
# Catherine fem „uśmiechy/mogłaś”).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_78.json"
FILES = {"BgmLyrics/BgmLyrics_MaouHeath.json"}

RAW = {
"12169": '<style="den_CP6_2">Jak bardzo pragnąłem innej',
"12170": '<style="den_CP6_2">Położę temu koniec',
"12171": "Czy popatrzysz, jak umieram?",
"12172": '<style="den_CP6_2">Oh',
"12173": '<style="den_CP6_2">W kółko i w kółko się kręcimy',
"12174": '<style="den_CP6_2">Kurczowo trzymając się bólu',
"12175": '<style="den_CP6_2">Pędzeni swoimi ego',
"12176": '<style="den_CP6_2">Uczucia niewypowiedziane',
"12177": '<style="den_CP6_2">Kręcąc własnymi wersjami przeszłości',
"12178": '<style="den_CP6_2">Tymi, których nigdy nie mógłbyś poznać',
"12179": '<style="den_CP6_2">Bo wiem',
"12180": '<style="den_CP6_2">Lepszą, szczęśliwszą, jaśniejszą przyszłość',
"12181": '<style="den_CP6_2">To ja muszę być powodem, czemu',
"12182": '<style="den_CP6_2">Porzuciłaś swoje uśmiechy',
"12183": '<style="den_CP6_2">A nadzieję w twoich oczach skradziono',
"12184": '<style="den_CP6_2">Musisz mówić mi te wszystkie kłamstwa',
"12185": '<style="den_CP6_2">Życząc ci lepszego życia beze mnie u twego boku',
"12186": '<style="den_CP6_2">Przesłanie już zostało wypowiedziane przez plamy fioletu',
"12187": '<style="den_CP6_2">Jak bardzo musieliśmy się rozejść',
"12188": '<style="den_CP6_2">Witaj',
"12189": "Dobrej nocy",
"12190": '<style="den_CP6_2">Oto jestem, stoję przy bramie',
"12191": '<style="den_CP6_2">Żegnaj',
"12192": "Witaj",
"12193": '<style="den_CP6_2">Dobrej nocy',
"12194": "Jestem tu",
"12196": '<style="den_CP6_2">Oto my, to nasza ostatnia szansa',
"12197": '<style="den_CP6_2">Twoją ręką',
"12198": '<style="den_CP6_2">Zrób, co trzeba zrobić',
"12199": '<style="den_CP6_2">Usuń',
"12200": '<style="den_CP6_2">Drogi stare czasy',
"12202": '<style="den_CP6_2">Podjąłem decyzję',
"12203": '<style="den_CP6_2">Skąd miałbym wiedzieć?',
"12204": '<style="den_CP6_2">To ja mogę być powodem, czemu',
"12205": '<style="den_CP6_2">Mogłaś być łagodna',
"12206": '<style="den_CP6_2">A serca, które tak kurczowo trzymaliśmy, nie pozostaną połamane',
"12207": '<style="den_CP6_2">Miłość musi być powodem, czemu',
"12208": '<style="den_CP6_2">Wciąż wierzę w to kłamstwo',
"12209": '<style="den_CP6_2">Jak wiele musiałaś wycierpieć przez mój gniew',
"12210": '<style="den_CP6_2">Że życie twe będzie lepsze beze mnie u twego boku',
"12211": '<style="den_CP6_2">Wulgarny niezręczny spokój',
"12212": "Jak bardzo musiałaś nie dostrzec swojego cudu",
"12213": "Naprzód, szczere maniery",
"12214": "Na ziemi przeznaczenia",
"12215": "Oh",
"12216": "W kółko i w kółko się kręcimy",
"12217": "Kurczowo trzymając się bólu",
"12218": "Pędzeni swoimi ego",
"12219": "Uczucia niewypowiedziane",
"12220": "Kręcąc własnymi wersjami przeszłości",
"12221": "Tymi, których nigdy nie mógłbyś poznać",
"12222": "Bo wiem",
"12223": "To ja muszę być powodem, czemu",
"12224": "Porzuciłaś swoje uśmiechy",
"12225": "A nadzieję w twoich oczach skradziono",
"12226": "Musisz mówić mi te wszystkie kłamstwa",
"12227": "Życząc ci lepszego życia beze mnie u twego boku",
"12228": "Przesłanie już zostało wypowiedziane przez plamy fioletu",
"12229": "Jak bardzo musieliśmy się rozejść",
"12230": "To nasza ostatnia szansa",
"12231": "Twoją ręką",
"12232": "Zrób, co trzeba zrobić",
"12233": "Skąd miałbym wiedzieć?",
"12234": "To ja mogę być powodem, czemu",
"12235": "Mogłaś być łagodna",
"12236": "A serca, które tak kurczowo trzymaliśmy, nie pozostaną połamane",
"12237": "Miłość musi być powodem, czemu",
"12238": "Wciąż wierzę w to kłamstwo",
"12239": "Że życie twe będzie lepsze beze mnie u twego boku",
"12240": '<style="den_CP6_2">Oto my, na ziemi przeznaczenia',
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
bg = [r for r in entries if r["fam"] == "BgmLyrics"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in bg:
    s = str(r["seq"])
    if str(r["seq"]) not in pool and r["addrs"][0][0] in FILES:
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
    return sorted(re.findall(r'<style="[^"]*"|<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%?>|</size>|<i>|</i>|\{\w+\}|\[\d+\]|%|「|」', s))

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
print(f"parts_78.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
