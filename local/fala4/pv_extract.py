# -*- coding: utf-8 -*-
# pv_extract: skan PersonVoice z scope.json -> pv_src/<stem>_all.txt (id.ext #seq EN ||KR: KR).
# Użycie: python3 pv_extract.py <stem> [<stem> ...]   (np. Voice_Yisang_Seven6_10102)
#         python3 pv_extract.py --range 10102 10117   (po numerze identyty)
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUTDIR = ROOT / "pv_src"

stems = sys.argv[1:]
if stems and stems[0] == "--range":
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    scope = json.load(SCOPE.open(encoding="utf-8"))
    stems = sorted({m.group(0) for e in scope if e.get("fam") == "PersonVoice"
                    for a in e["addrs"]
                    if (m := re.match(r"PersonalityVoiceDlg/(Voice_[A-Za-z]+_\w+_(\d+))\.json$", a[0]))
                    and lo <= int(m.group(2)) <= hi})

scope = json.load(SCOPE.open(encoding="utf-8"))
OUTDIR.mkdir(exist_ok=True)
for stem in stems:
    fname = f"PersonalityVoiceDlg/{stem}.json"
    seen = {}
    for e in scope:
        if e.get("fam") != "PersonVoice":
            continue
        for f, a in e["addrs"]:
            if f != fname:
                continue
            m = re.match(r"dataList\[id=([a-zA-Z_0-9]+)\]\.(dlg|desc)$", a)
            if not m:
                seen.setdefault(("??" + a, ""), (e["seq"], e["en"], e["kr"]))
                continue
            k = (m.group(1), m.group(2))
            if k not in seen:
                seen[k] = (e["seq"], e["en"], e["kr"])
    lines = []
    for (fid, ext), (seq, en, kr) in sorted(seen.items()):
        lines.append(f"{fid}.{ext} #{seq} {en.replace(chr(10),' ')} ||KR: {kr.replace(chr(10),' ')}")
    (OUTDIR / f"{stem}_all.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    n_dlg = sum(1 for (fid, ext) in seen if ext == "dlg")
    print(stem, len(lines), "wierszy (", n_dlg, "linii .dlg )")
