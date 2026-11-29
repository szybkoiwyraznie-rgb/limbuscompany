# -*- coding: utf-8 -*-
# fala4 parts_73: BgmLyrics 41 seq (Rendezvous — piosenka napięcia/pożądania:
# „Again and again" refren 1:1 struktura; schadzka/perfumy/ślady paznokci; męski 1 os.).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_73.json"
FILES = {"BgmLyrics/BgmLyrics_Rendezvous.json"}

RAW = {
"12263": "Skoro zamierzasz powiedzieć",
"12264": "Znów i znów zamykałem oczy",
"12265": "Mdło rażące światło",
"12266": "Znów i znów się wspinałem",
"12267": "Znów i znów spadałem",
"12268": "Znów i znów ignorowałem",
"12269": "Głosy w środku",
"12270": "Schody się ześlizgują i gasną",
"12271": "Z windy uśmiechasz się i kiwasz",
"12272": "Że byliśmy owocem niezamierzonego, niezamierzonego losu",
"12273": "Że życie miało być zmarnowane, zmarnowane na dobre",
"12274": "To czemu ja zawsze",
"12275": "Dostrzegam sylwetkę, tę sylwetkę, którą prezentujesz?",
"12276": "Skoro masz trwać na powierzchni",
"12277": "Twierdząc, że dryf to jedyna, jedyna droga",
"12278": "To czemu my zawsze",
"12279": "Kończymy z powrotem w tym miejscu?",
"12280": "Spontaniczna schadzka",
"12281": "Wdycham perfumy na twej szyi",
"12282": "Zostawiając ślady paznokci na mym plecach",
"12283": "Jeszcze raz",
"12284": "To czemu tak desperacko",
"12285": "Znów i znów wzdychałem",
"12286": "Znów i znów się uczyłem",
"12287": "Że zakrwawione kostki przynosiły mi ukojenie",
"12288": "Nawet z całym tym urazem i gniewem",
"12289": "Wciąż o niebo lepiej niż nie czuć niczego",
"12290": "W tej gorącej, gorącej debacie?",
"12291": "Znów i znów bywałem raniony",
"12292": "Znów i znów podirytowany",
"12293": "Znów i znów wyciągając rękę",
"12294": "Ku omamiającemu światłu",
"12295": "Znów i znów myślałem",
"12296": "Znów i znów odkrywałem",
"12297": "Znów i znów czułem się bardziej sobą",
"12298": "Skoro masz utrzymywać się na wodzie",
"12299": "Twierdząc, że dryf to jedyna, jedyna droga",
"12300": "To czemu tak desperacko walczysz o kontrolę?",
"12301": "Łańcuchy kryte szykownymi ubraniami",
"12302": "Znów i znów wzdychałem",
"12303": "Znów i znów milczałem",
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
print(f"parts_73.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
