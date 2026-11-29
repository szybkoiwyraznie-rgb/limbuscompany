# -*- coding: utf-8 -*-
# fala4 parts_75: BgmLyrics 54 seq (DongLang 32 — pieśń Dongranga Canto IV: kamelie,
# „niech umrą małe sny”, matowa miłość do geniuszu + Pv 22 — piosenka końca Prologu,
# PL REUSE 1:1 z local/pipeline/fala4_names_apply.py SONG (już zaaplikowane do store)).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_75.json"
FILES = {"BgmLyrics/BgmLyrics_DongLang.json", "BgmLyrics/BgmLyrics_Pv.json"}

RAW = {
# DongLang (12137-12168)
"12137": "Lataj, połamane skrzydła",
"12138": "Że nadal pamiętam nadzieję",
"12139": "Mmm",
"12140": "Robisz to, co kochasz",
"12141": "Czy to nie dość? Czy to nie dość?",
"12142": "Geniusz, doskonała robota",
"12143": "Czy to nie dość? Czy to nie dość?",
"12144": "Znów i znów",
"12145": "Ty zamknąłeś mnie, zamknąłem mnie sam",
"12146": "Przybieliśmy mnie do ziemi",
"12147": "Ziemia dała mi ciepło",
"12148": "Wiem, że wciąż jesteś ze mną",
"12149": "Umrzyj, proszę, małe sny",
"12150": "Zabij we mnie kamelie",
"12151": "Czy łatwiej nie byłoby się poddać?",
"12152": "Czemu te dłonie gonią sny poza moim zasięgiem?",
"12153": "Czy moje pragnienie normalności",
"12154": "Lataj, doskonałe skrzydła",
"12155": "(Żegnaj, żegnaj, żegnaj",
"12156": "Gdzie się kryłeś?",
"12157": "(Żegnaj, żegnaj, żegnaj)",
"12158": "Zaprowadź mnie do umysłu, który nas ruszył",
"12159": "Potrzebuję ledwie potrącenia, by ruszyć",
"12160": "Pokaż im, kim mogę być",
"12161": "Po raz ostatni, jeśli zechcesz",
"12162": "TO WSZYSTKO",
"12163": "Do miejsca, gdzie wolność",
"12164": "Bliżej naszych",
"12165": "Zalane łzami oczy",
"12166": "Kiedyś łagodna dusza",
"12167": "Patrzyłem, jak gniłeś",
"12168": "Zwierciadło mówi",
# Pv (12241-12262) — REUSE z fala4_names_apply.py SONG (apply live, nie zmieniać)
"12241": "... Cmh.",
"12242": "Połknęliśmy czas\\nCofajmy",
"12243": "Zawodźcie\\nJeśli chciałeś, żebym żył",
"12244": "Jeśli chciałeś, żebym wybaczył",
"12245": "Jeśli chciałeś, byśmy udawali\\nludzi cywilizowanego społeczeństwa",
"12246": "W każdej pętli, w której umieramy\\n(w każdej pętli, w której umieramy)",
"12247": "Sprawiedliwość w moim wnętrzu,\\nhonor, który mnie broni,\\nusprawiedliwia mój grzech",
"12248": "Zawodźcie\\nCzemu śmierć przerywa mą torturę?",
"12249": "Czemu nikt nie może poczuć mojego bólu?",
"12250": "Czemu korona chwały\\nspada na najokrutniejszych?",
"12251": "W tym piekle\\n(w piekle)",
"12252": "Już odjeżdżamy, wrrum-wrrum.",
"12253": "Które sami zbudowaliśmy",
"12254": "W tym piekle wskrzeszając się nawzajem",
"12255": "Kierunek — piekło.",
"12256": "Szedłem drogą",
"12257": "Drogą prowadzącą w przeszłość",
"12258": "Z wyciągniętej gałęzi ukradłem coś",
"12259": "Przyjaciela żałujących\\n— zakazany owoc",
"12260": "Odgryzam skórkę\\nŻując jego czuły miąższ",
"12261": "Połknąłem kryjącą w środku letnią ropę",
"12262": "I stałeś się tym „mną”, którym tak gardziłeś.",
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
print(f"parts_75.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
