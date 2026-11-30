# -*- coding: utf-8 -*-
# fala4 parts_79: BgmLyrics 70 seq (Cromer2 — pieśń Kromer Canto III: kokon/jajo/
# narodziny, święta matka, plamione fioletem? nie — fiolet to MaouHeath; tu: studnia,
# kamień, żądza, grzech; <size=20> na tych samych słowach, wokale Ayiah/Ayiou/Le rheaiah/
# Katre o lamenta 1:1; 1 os. fem Kromer).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_79.json"
FILES = {"BgmLyrics/BgmLyrics_Cromer2.json"}

RAW = {
"12003": '<style="den">Może to było wtedy</style>',
"12004": '<style="den"><size=20>Studnia</size></style>',
"12005": '<style="den"><size=20>Kamień</size></style>',
"12006": '<style="den">Mnożąca się <size=20>żądza</size></style>',
"12007": '<style="den">Owoc</style>',
"12008": '<style="den"><size=20>Grzech</size></style>',
"12009": '<style="den">Święta matka</style>',
"12010": '<style="den">Jestem zakażona, <size=20>jestem zakażona</size></style>',
"12011": '<style="den">Najechałeś i <size=20>stworzyłeś mnie na nowo</size></style>',
"12012": '<style="den">Przekroczywszy moje <size=20>ciało</size></style>',
"12013": '<style="den">Znalazłszy <size=20>słoneczne</size> miejsce</style>',
"12014": '<style="den">Wybrałam trwać w upadku</style>',
"12015": '<style="den">Zwinięta w <size=20>kulkę</size></style>',
"12016": '<style="den">Prząc <size=20>jedwab</size></style>',
"12017": '<style="den">Od mojej <size=20>głowy</size> do <size=20>stóp</size></style>',
"12018": '<style="den">W ciepłym <size=20>kokonie</size>, śniłam, <size=20>by być</size> taką jak <size=20>ty</size></style>',
"12019": '<style="den">Choć wiem, że cofnąć się nie da</style>',
"12020": '<style="den">Co mi jeszcze pozostało do stracenia?</style>',
"12021": '<style="den"><size=20>Rozpad</size></style>',
"12022": '<style="den"><size=20>Niebo</size></style>',
"12023": '<style="den"><size=20>Ziemia</size></style>',
"12024": '<style="den">Wpadłam w <size=20>szczelinę</size></style>',
"12025": '<style="den"><size=20>Światła</size></style>',
"12026": '<style="den"><size=20>Narodziny</size></style>',
"12027": '<style="den"><size=20>Jajo</size></style>',
"12028": '<style="den">Świeżo rozerwana <size=20>błona</size></style>',
"12029": '<style="den"><size=20>Komórka</size></style>',
"12030": '<style="den"><size=20>Zgnilizna</size></style>',
"12031": '<style="den">Twarz powracająca do <size=20>popiołu</size></style>',
"12032": '<style="den"><size=20>Sztuka</size></style>',
"12033": '<style="den"><size=20>Rana</size></style>',
"12034": '<style="den">Świadome <size=20>płótno</size></style>',
"12035": '<style="den">Rozbijając rozbijając rozbijając skorupę</style>',
"12036": '<style="den"><size=20>Gwiazda</size></style>',
"12037": '<style="den">Wybij się, oh, rozbij ją teraz</style>',
"12038": '<style="den">Pokaż jak, pokaż jak</style>',
"12039": '<style="den">Posłuchaj, moje połamane dziecko</style>',
"12040": '<style="den">Opłakujmy</style>',
"12041": '<style="den">Opłakujmy</style>',
"12042": '<style="den"><size=20>Życie</size>, <size=20>śmierć</size>, <size=20>dobre</size>, <size=20>złe</size></style>',
"12043": '<style="den">Nieskończoną <size=20>klątwę</size>, którą rzucamy</style>',
"12044": '<style="den"><size=20>Kontroluj</size>, kontroluj, <size=20>kontroluj</size>, wypuść</style>',
"12045": '<style="den">Kontroluj, <size=20>zdradź</size>, kontroluj, <size=20>puść</size></style>',
"12046": '<style="den"><size=20>Ukryj, Odsłoń, Nierzeczywiste, Ponadrealne</size></style>',
"12047": '<style="den"><size=20>Głos</size></style>',
"12048": '<style="den"><size=20>Przyzwij, Przywołaj, Rozkoduj, Przeładuj</size></style>',
"12049": '<style="den"><size=20>Opłakujmy</size></style>',
"12050": '<style="den"><size=20>Przeszłość</size>, której dano żyć tylko w niedokończonej <size=20>świętej ziemi</size></style>',
"12051": '<style="den">Niebiańska</style>',
"12052": '<style="den">Ayiah</style>',
"12053": '<style="den">Jesteśmy astralne</style>',
"12054": '<style="den">Ayiou</style>',
"12055": '<style="den">Odrodziłam się</style>',
"12056": '<style="den">Le rheaiah</style>',
"12057": '<style="den">Skręcona <size=20>myśl</size></style>',
"12058": '<style="den">Totalne wyzwolenie</style>',
"12059": '<style="den">Katre o lamenta</style>',
"12060": '<style="den">Moja delikatna skóra</style>',
"12061": '<style="den">Pieśń vagitusu</style>',
"12062": '<style="den">Zasadnicza</style>',
"12063": '<style="den">Wzięłam oddech</style>',
"12064": '<style="den">Ostateczna</style>',
"12065": '<style="den">I krzyknęłam</style>',
"12066": '<style="den">Wieczna</style>',
"12067": '<style="den">Z moich nowych płuc</style>',
"12068": '<style="den"><size=20>Dotyk</size></style>',
"12069": '<style="den">Nieuniknione wyzwolenie duszy</style>',
"12070": '<style="den"><size=20>Pocałunek</size></style>',
"12071": '<style="den">Zniekształcony <size=20>sen</size></style>',
"12072": '<style="den"><size=20>Fale</size></style>',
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
print(f"parts_79.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
