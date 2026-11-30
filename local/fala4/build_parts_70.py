# -*- coding: utf-8 -*-
# fala4 parts_70: BgmLyrics 36 seq (BgmLyrics_10948 7, Credit9 4, Credit7 6,
# Cromer1 10, DistHeath 9). Teksty piosenek — styl EN 1:1; tagi <style="..."> kopiowane
# z EN (DEN_CP9_1/den_CP6_1); tokeny: style/color/size(+bez %)/i/%.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_70.json"
LO, HI = 11886, 12101  # nie filtering po seq range; poniżej filtr per plik
FILES = {"BgmLyrics/BgmLyrics_10948.json", "BgmLyrics/BgmLyrics_Credit9.json",
         "BgmLyrics/BgmLyrics_Credit7.json", "BgmLyrics/BgmLyrics_Cromer1.json",
         "BgmLyrics/BgmLyrics_DistHeath.json"}

RAW = {
"11886": '<style="DEN_CP9_1">Araya na nikogo nie czeka.',
"11887": '<style="DEN_CP9_1">Gdy czegoś nie da się już wspomnieć, jego czas można uznać za stracony.',
"11888": '<style="DEN_CP9_1">Kiedy wrócisz? Czy wrócisz jutro? Czy w ogóle kiedyś powrócisz?',
"11889": '<style="DEN_CP9_1">Ufałem ci. Dniem i nocą czekałem, kurczowo trzymając się obietnicy.',
"11890": '<style="DEN_CP9_1">Choćbym zadał im tysiąc ciosów, uraza tamtego dnia wciąż wraca echem...',
"11891": '<style="DEN_CP9_1">... Jeszcze nie. Nie chcę... jeszcze wracać.',
"11892": '<style="DEN_CP9_1">Jest tu tak ciemno i... cicho...',
"11989": "Lalala, lalalala, lalalalala, la la",
"11990": "I.A., since I can L.O.",
"11991": "Kiedy wspominam tamte chwile,",
"11992": "Oby mi się udało się uśmiechać",
"11982": "Nawet w najciemniejszą noc gwiazda lśniła jaśniejąco!",
"11983": "Spójrzcie, daleko stąd! Wyruszajmy śmiało—ku tamtej dalekiej gwieździe!",
"11984": "Jeśli sen się nie skończył, to...!",
"11986": "Czy wyruszymy do kolejnego Canto tej epopei?!",
"11987": "W dłoniach został mi tylko popielny pył",
"11988": "Bardzo, bardzo odległe od teraz",
"11993": "Ooh",
"11994": "Gdybyśmy mogli prowadzić przyszłość bez bólu",
"11995": "Gdyby świat mógł być wyrozumiały",
"11996": "To znów ta pora roku",
"11997": "Noc tak wesoła, tak przez nas kochana",
"11998": "Tyle, tyle żalów każde mi płakać",
"11999": "Mało kto, mało kto widzi i obchodzi",
"12000": "Mój zbawco",
"12001": "Czemu zwykły ogień ma taką moc?",
"12002": "Gdybyśmy mogli być wiecznie naiwni i czyści",
"12073": '<style="den_CP6_1">Ja... istota niższa od dzikiej bestii... czy mam dalej udawać człowieka?',
"12074": '<style="den_CP6_1">Zabiliśmy Catherine... nie zasługujemy na życie.',
"12075": '<style="den_CP6_1">Wciąż... słyszę głos w mej głowie...',
"12076": '<style="den_CP6_1">Mego wulgarnego, niskiego pochodzenia nie da się zmienić.',
"12077": '<style="den_CP6_1">Nie umiałem się zmienić. Jestem tylko postrzępionym workiem pełnym śmieci.',
"12078": '<style="den_CP6_1">Nie muszę mówić jak ludzie. Ja tylko wyją.',
"12079": '<style="den_CP6_1">Cathy, wróciłem... Proszę...',
"12080": '<style="den_CP6_1">Ty i ja... wtłoczeni w worek... musimy roztrzaskać się na tysiąc kawałków.',
"12081": '<style="den_CP6_1">Porwę to wszystko za sobą... aż po kres piekła.',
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
print(f"parts_70.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
