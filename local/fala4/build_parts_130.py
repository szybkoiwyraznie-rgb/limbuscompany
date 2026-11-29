# -*- coding: utf-8 -*-
# fala4 parts_130: RPGSystem 15 seq (19391–19405) FINAŁ SERII — hill coda: Gwiazda
# „puść na moment, umieram z ciekawości”; czerwony głos (głos Le Rouge: taśmy,
# czytał manual słowo w słowo; role/długie pragnienia = surowy materiał na
# Konserwowe Doświadczenia); Głos archaiczny: kara/nie ośmiel się; Jeanne: osady
# pięter + sterty gałek ocznych w wzgórzu; Gwiazda: półmetek/linia startu/Kto wie.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_130.json"
LO, HI = 19391, 19405

RAW = {
"19391": "<color=#ffe066>Zabawne małe ćwiczenie myślowe, nieprawdaż? Spróbuj puścić na moment. Umieram z ciekawości, co się stanie.</color>",
"19392": "<color=#cf0000>Patrz prosto przed siebie, Meursault.</color>",
"19393": "<color=#cf0000>Broda do góry. Stopy płasko przy ziemi.</color>",
"19394": "<color=#cf0000>Nie pozwól im zobaczyć twego cierpienia i przybić im do głów, że to cierpienie.</color>",
"19395": "<color=#7d7d7d>Ta... jest to kara udzielona tobie, Grzeszniku.</color>",
"19396": "<color=#7d7d7d>Nie ośmiel się pragnąć, by się skończyła.</color>",
"19397": "<color=#ebcaa2>Osady każdego piętra, które przeszedłeś, zmieszane są tutaj razem.</color>",
"19398": "<color=#ebcaa2>Popatrz bliżej. Znajdziesz całe sterty gałek ocznych zatopionych w nim.</color>",
"19399": "<color=#ebcaa2>Niektórzy spędzili całe swoje życie na zbieraniu ich.</color>",
"19400": "<color=#cf0000>Gdzieś tam muszą też być taśmy mojego głosu.</color>",
"19401": "<color=#cf0000>Każdego dnia, szedłem do pracy i czytałem im tamten podręcznik, słowo w słowo, od górnej krawędzi arkusza do dolnej.</color>",
"19402": "<color=#cf0000>To była moja rola. Czy zgadzałem się ze słowami—nieistotne. Tęsknoty mieszkańców Grand Magasin, ich ból, ich rozkosz... wszystko to było surowym materiałem na Konserwowe Doświadczenia.</color>",
"19403": "<color=#ffe066>Mam ci powiedzieć, jak daleko jeszcze do szczytu?</color>",
"19404": "<color=#ffe066>Chcesz wiedzieć, co nie? To cię zjada żywcem, prawda?</color>",
"19405": "<color=#ffe066>Możliwe, że jesteś poza półmetkiem. Albo... Hej, może jesteś kilka kroków od szczytu? A jeśli nie... Pff! Może ledwo przekroczyłeś linię startu? Kto wie?</color>",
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
print(f"parts_130.json OK: {len(parts)} wpisów ({len(RAW)} nowych + {reused} reuse); token+break+LEN parity EN↔PL ✓")
