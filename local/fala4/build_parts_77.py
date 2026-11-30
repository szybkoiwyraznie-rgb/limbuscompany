# -*- coding: utf-8 -*-
# fala4 parts_77: BgmLyrics 54 seq (TianTian — piosenka Hongyuan/wnuczka i babcia:
# dialogi w „...”, Mou man tai 1:1, wokalki Lalulula/Lululu 1:1, gąsienice/motyle;
# 12363 w poolu — pominięte; 1 os. fem = wnuczka).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_77.json"
FILES = {"BgmLyrics/BgmLyrics_TianTian.json"}

RAW = {
"12337": "Dziś",
"12338": "„Hej babciu, co słychać?”",
"12339": "„Miej się, pa pa”",
"12340": "Kiedyś myślałam, że to się nie opłaca",
"12341": "Że trzeba to tylko przetrzymać",
"12342": "Patrz, jak stawiam kroki",
"12343": "(Lalulula lalulula hun)",
"12344": "Moja podróż może być krótka i słodka",
"12345": "(Lululu krótka i słodka)",
"12346": "Jutro,",
"12347": "Łagodność prowadzi mnie",
"12348": "(Bez omijania, bez omijania)",
"12349": "Nie zapominajmy",
"12350": "Zaproszono nas na przyjęcie trwające całe życie",
"12351": "(Lululu przyjęcie na całe życie)",
"12352": "Nie wypada zasiadać zbyt długo",
"12353": "(Złe maniery, złe maniery)",
"12354": "Podniecona każdy dzień",
"12355": "Kiedy przyszliśmy na świat",
"12356": "Nasze natury były dobre",
"12357": "Choć nasze natury były podobne",
"12358": "Nasze nawyki uczyniły nas różnymi",
"12359": "Wszystko dobrze",
"12360": "Mou man tai",
"12361": "Nastała pora",
"12362": "Takie już życie",
"12364": "„Hej babciu! Kilka dni temu wydarzyło się coś naprawdę ciekawego! Opowiem ci wszystko”",
"12365": "Nie potrzebuję wieczności",
"12366": "„Pa, babciu! Ale pewnie już nigdy się nie zobaczymy. Ha ha, no nie?”",
"12367": "Jutro",
"12368": "Dobre wibracje są nieograniczone",
"12369": "Pochmurny dzień",
"12370": "Nie będę udawać, że mnie to nie obchodzi",
"12371": "(nieograniczone)",
"12372": "Przyjmij ciężar, jaki niesie każdy moment",
"12373": "Świeże powietrze krystaliczne, woda tak czysta",
"12374": "Gąsienice śnią; motyle się boją",
"12375": "(wieczność)",
"12376": "I co z tego, że możemy ścigać się z kołami śmierci?",
"12377": "Jeśli wciąż biegniemy, nie zdążymy podziwiać krajobrazów",
"12378": "Słoneczny dzień",
"12379": "Mam nadzieję, że przez mój celownik",
"12380": "znajdziesz inną odpowiedź",
"12381": "Studnia w moim sercu przelewa się miłością",
"12382": "Bez względu na to, który dzień",
"12383": "Kiedyś będę martwa",
"12384": "Nie zazdrość mi wiecznego spoczynku",
"12385": "(Lululu wiecznego spoczynku)",
"12386": "Z uśmiechem na twarzy",
"12387": "(Spokojnie, spokojnie)",
"12388": "Choć nasze natury były podobne",
"12389": "Dobre wibracje są nieograniczone",
"12390": "Lala lalu lula",
"12391": "Tututu…",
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
print(f"parts_77.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
