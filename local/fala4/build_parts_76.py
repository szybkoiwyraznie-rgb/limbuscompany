# -*- coding: utf-8 -*-
# fala4 parts_76: BgmLyrics 54 seq (DonQuixote — karuzela/dziecięcy entuzjazm DQ fem:
# fanka/bohater; 12121 „Hero” w poolu — pominięte; ¿...? 1:1; Uno/Bon Voyage 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_76.json"
FILES = {"BgmLyrics/BgmLyrics_DonQuixote.json"}

RAW = {
"12082": "Kołysamy się na koniu",
"12083": "Na zawsze mój bohater",
"12084": "Jestem twoją największą fanką",
"12085": "Karuzela",
"12086": "W kółko biegnę",
"12087": "Cudownie zostawić rzeczywistość w tyle",
"12088": '<style="den">Spadam z końskiego grzbietu',
"12089": '<style="den">Z moimi kalekimi nogami',
"12090": '<style="den">I wtedy zaczyna padać',
"12091": "Wzgórza są zielone",
"12092": '<style="den">Pokazując mi, że to wszystko fałszywe',
"12093": '<style="den">Krople deszczu zmywają fasadę',
"12094": '<style="den">Wzgórza są malowane',
"12095": '<style="den">Ptaszki są robotyczne',
"12096": '<style="den">Róże są z gliny',
"12097": '<style="den">Podniecenie, które czuję',
"12098": '<style="den">Zwróć je na półkę',
"12099": '<style="den">Bo teraz rozumiem',
"12100": '<style="den">Bohaterowie nie mogą być prawdziwi',
"12101": "A ptaszki śpiewają",
"12102": '<style="den">Nie byłam tym, kim jestem',
"12103": '<style="den">Nie wiem, kim jestem',
"12104": '<style="den">¿Kim jestem?',
"12105": "No to jedziemy, następne okrążenie",
"12106": "Nagrody do odbioru",
"12107": "Proszę, sen dla ciebie",
"12108": "Proszę, sen dla mnie",
"12109": "A róże są różowe",
"12110": "Złote bilety w mojej torbie niewymienione",
"12111": "Czyż nie kochasz dreszczyku pogoni?",
"12112": "Pozwól mi po prostu być twoją fanką",
"12113": "Chcę być twoją fanką",
"12114": "Wciąż jestem twoją największą fanką",
"12115": '<style="den">Czemu niektórym dano rolę łotra',
"12116": '<style="den">W chwili, gdy wypuszczono ich w ten system?',
"12117": "Wstań",
"12118": "Galopuj dalej",
"12119": "Niczego nie zdziałam, tak żałując siebie",
"12120": "Doświadczenie, którego nigdy nie miałam",
"12122": "Na plastikowym koniu",
"12123": "Walcząc, jakby było prawdziwe",
"12124": "Kartonowym mieczem",
"12125": "Wiem",
"12126": "Ze skutkiem lub bez, jestem tym, kim jestem",
"12127": "Jestem swoją największą fanką",
"12128": "Jestem swoim wrogiem i swoim przyjacielem",
"12129": "Jestem tak szczęśliwa",
"12130": "Dowiodę, że moja wersja sprawiedliwości",
"12131": "Jest sprawiedliwsza niż twoja",
"12132": "Uno",
"12133": "Pozostając na tej scenie, jestem jedyną",
"12134": "Szczęśliwa, że mogę być częścią twej historii",
"12135": "Za tobą kroczyć będę",
"12136": "Świat, który mi pokazujesz, poszerza mój horyzont",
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
print(f"parts_76.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
