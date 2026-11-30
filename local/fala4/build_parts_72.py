# -*- coding: utf-8 -*-
# fala4 parts_72: BgmLyrics 42 seq (Credit4 21 — credits z kursywą <i><size=43> i hanzi
# 墓穴/香氣/滿開 EN 1:1 + Ahab 21 — pieśń Ahab/Ishmael morze: Bon Voyage/mermaid 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_72.json"
FILES = {"BgmLyrics/BgmLyrics_Credit4.json", "BgmLyrics/BgmLyrics_Ahab.json"}

RAW = {
# Credit4 (11961-11981)
"11961": "<i><size=43>Kwiatu nie widać, kwiat pachnie.</size></i>",
"11962": "Te czasy, które cisnęły mi gardło",
"11963": "Czy i za nimi będę tęsknić?",
"11964": "<i><size=43>Zapach rozkwita w pełni</size></i>",
"11965": "<i><size=43>W zapomnieniu rokopię kolejny grób墓穴 w tym miejscu</size></i>",
"11966": "<i><size=43>Grobu nie widać</size></i>",
"11967": "<i><size=43>Zapominając kwiat, wstępuję do niewidzialnego grobu</size></i>",
"11968": "Z tym, ile mi czasu zostało",
"11969": "<i><size=43>Zapach香氣 rozkwita w pełni滿開; rokopię tam grób dla siebie</size></i>",
"11970": "Teraz muszę iść naprzód",
"11971": "Jak świeca, która sama siebie spala",
"11972": "Mam nadzieję, że pójdę własną drogą",
"11973": "<i><size=43>Kładę się na pewno; kwiat znów pachnie</size></i>",
"11974": "Dni ganiających za cieniami",
"11975": "<i><size=43>Niewidziany kwiat, niewidzialny kwiat</size></i>",
"11976": "Jakby ogień przemknął po mnie",
"11977": "W dłoniach został mi tylko popielny pył",
"11978": "<i><size=43>Zapach香氣 rozkwita w pełni滿開; rokopię tam grób dla siebie</size></i>",
"11979": "<i><size=43>Grobu nie widać; siadam w niewidzialnym grobie</size></i>",
"11980": "<i><size=43>Kładę się</size></i>",
"11981": "Biegłem bez wytchnienia",
# Ahab (11893-11913)
"11893": "Bon Voyage",
"11894": "Kiedy pękła",
"11895": "Mój kompas pochłonęło morze",
"11896": "Przekląłem tę więź między tobą a mną",
"11897": '<style="den">Chciałem krwi',
"11898": '<style="den">Chciałem czerni i bieli',
"11899": '<style="den">Ostry podział',
"11900": '<style="den">Z góry naznaczonego zła',
"11901": "Trzymaj się mocno",
"11902": "Twoja syrena podnosi żagle",
"11903": "Mym kompasem jest ciekawość",
"11904": "Przebijam linę, która udusiła cię i mnie",
"11905": "Bądźmy wolni",
"11906": "Przypływ,",
"11907": "Odpływ.",
"11908": "W końcu",
"11909": "Pełną prędkości ku twemu sercu",
"11910": "Mam tego dosyć",
"11911": "Odzyskuję siebie",
"11912": "Na rufie",
"11913": "Zostawiając ból w tyle",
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
print(f"parts_72.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
