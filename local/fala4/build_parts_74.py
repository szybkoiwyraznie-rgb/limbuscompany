# -*- coding: utf-8 -*-
# fala4 parts_74: BgmLyrics 33 seq (Saikai = 再会, piosenka o trosce/ponownym spotkaniu:
# „S is not for sayonara” 1:1, kawara-nadeshiko 1:1, nitki czerwone, karmienie krwią;
# pierwsza os. fem — oboje możliwych narratorów (Ishmael/Ahab) to kobiety).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_74.json"
FILES = {"BgmLyrics/BgmLyrics_Saikai.json"}

RAW = {
"12304": "Gdy byłam młoda i zagubiona",
"12305": "Kiedy jesteś przy mnie",
"12306": "Chowaj w sercu, dopóki trwamy",
"12307": "Bo S nie jest od sayonara",
"12308": "Niech wspomnienia odtworzą się od nowa",
"12309": "Wiedziałam, że muszę stanąć na wysokości zadania",
"12310": "Zasługujesz na świat i więcej",
"12311": "Prawda jest taka, że ty raczej",
"12312": "Spędzałabyś nasz ograniczony czas razem",
"12313": "Samo osłanianie to nie wszystko",
"12314": "Zaopatrywanie nie napełni pustego kielicha pragnącego miłości",
"12315": "Pojawiłaś się, a moje drzwi się otworzyły",
"12316": "Niejednokrotnie wątpiłam w siebie–",
"12317": "Co ja wiem o miłości?",
"12318": "Jak mam odtworzyć to, czego nigdy nie miałam?",
"12319": "Jedno wiem: muszę pozwolić ci rozkwitać",
"12320": "Jeśli brakuje ci pokarmu",
"12321": "Podleję cię każdą kroplą krwi, jaką mam",
"12322": "Ale teraz wiem, że",
"12323": "Poświęcenie to łatwa droga",
"12324": "Moja nieobecność nigdy nie zmieni faktu",
"12325": "Chciałam dla ciebie samego najlepszego, wierz mi",
"12326": "Jak nici, płatki się rozwijają",
"12327": "Naszych czerwonych nici nigdy nie da się przeciąć",
"12328": "A S nie jest od sayonara",
"12329": "Czy w końcu mi wybaczysz?",
"12330": "Czerwony kawara-nadeshiko",
"12331": "Pokazałaś, że wciąż potrafię troszczyć się o kogoś innego",
"12332": "Że wciąż noszę w sobie tę samą niewinność",
"12333": "Bo teraz wiem, że",
"12334": "Ból nie definiuje przeszłości",
"12335": "Jesteśmy zbudowani, by pokonywać nieskończone przeciwności",
"12336": "Wiesz, to wcale nie jest takie złe",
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
print(f"parts_74.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
