# -*- coding: utf-8 -*-
# fala4 parts_71: BgmLyrics 47 seq (Credit 23 + Credit10 24 — ten sam tekst piosenki,
# Credit10 w <color=#293B95>). Linie wspólne = identyczne PL w obu plikach.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_71.json"
FILES = {"BgmLyrics/BgmLyrics_Credit.json", "BgmLyrics/BgmLyrics_Credit10.json"}

RAW = {
# Credit (11914-11936)
"11914": "Stare dni ganiających za cieniami",
"11915": "Z tym, co mi teraz czasu zostało",
"11916": "Muszę ruszać krokiem naprzód",
"11917": "Płonąc, aż we mnie nic nie zostanie",
"11918": "Muszę wyglądać niczym świeca",
"11919": "Bez chwili na oddech",
"11920": "Rzucono mnie w burzliwe dni",
"11921": "Mam nadzieję, że pójdę własną drogą",
"11922": "Oby mi się udało się uśmiechać",
"11923": "Pozostają tylko próżne wspomnienia",
"11924": "Pozwólcie mi, pozwólcie mi polecieć daleko, tak daleko",
"11925": "By dosięgnąć gwiazd jak ptak na nocnym niebie",
"11926": "Ta noc, ta noc na pewno znów mnie odwiedzi, lecz…",
"11927": "Wszystko dobrze, bo mogę żyć dalej",
"11928": "Wszystko dobrze",
"11929": "Jakby ogień przemknął po mnie",
"11930": "W dłoniach został mi tylko pył popiołu",
"11931": "Biegłem bez wytchnienia",
"11932": "Te minione czasy, które cisnęły mi gardło",
"11933": "Czy i tęsknić będę za nimi?",
"11934": "Bardzo, bardzo odległe od tej chwili",
"11935": "Kiedy spojrzę wstecz na te wspomnienia",
"11936": "Oby naprawdę dało się uśmiechać",
# Credit10 (11937-11960)
"11937": "<color=#293B95>Dni ganiających za cieniami</color>",
"11938": "<color=#293B95>Z tym, ile mi czasu zostało</color>",
"11939": "<color=#293B95>Teraz muszę iść naprzód</color>",
"11940": "<color=#293B95>Płonąc, aż we mnie nic nie zostanie</color>",
"11941": "<color=#293B95>Jak świeca, która sama siebie spala</color>",
"11942": "<color=#293B95>Bez chwili na oddech</color>",
"11943": "<color=#293B95>Rzucono mnie w burzliwe dni</color>",
"11944": "<color=#293B95>Mam nadzieję, że pójdę własną drogą</color>",
"11945": "<color=#293B95>Kiedy spojrzę wstecz na te wspomnienia</color>",
"11946": "<color=#293B95>Oby mi się udało się uśmiechać</color>",
"11947": "<color=#293B95>Pozostają tylko próżne wspomnienia</color>",
"11948": "<color=#293B95>Pozwólcie mi, pozwólcie mi polecieć daleko, tak daleko</color>",
"11949": "<color=#293B95>By dosięgnąć gwiazd jak ptak na nocnym niebie</color>",
"11950": "<color=#293B95>Ta noc, ta noc na pewno znów mnie odwiedzi, lecz…</color>",
"11951": "<color=#293B95>Wszystko dobrze, bo mogę żyć dalej</color>",
"11952": "<color=#293B95>Wszystko dobrze</color>",
"11953": "<color=#293B95>Jakby ogień przemknął po mnie</color>",
"11954": "<color=#293B95>W dłoniach został mi tylko popielny pył</color>",
"11955": "<color=#293B95>Biegłem bez wytchnienia</color>",
"11956": "<color=#293B95>Te czasy, które cisnęły mi gardło</color>",
"11957": "<color=#293B95>Czy i za nimi będę tęsknić?</color>",
"11958": "<color=#293B95>Bardzo, bardzo odległe od teraz</color>",
"11959": "<color=#293B95>Kiedy wspominam tamte chwile,</color>",
"11960": "<color=#293B95>Mam nadzieję, że potrafię się uśmiechać</color>",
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
print(f"parts_71.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
