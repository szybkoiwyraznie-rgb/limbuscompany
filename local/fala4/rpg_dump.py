# -*- coding: utf-8 -*-
# Zrzut EN (+opcjonalnie KR) dla zakresu seq — format jak rpg_work_f.txt
import json, argparse
from pathlib import Path
FALA = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--lo', type=int, required=True)
ap.add_argument('--hi', type=int, required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--kr', action='store_true')
a = ap.parse_args()
scope = json.loads((FALA/'scope.json').read_text(encoding='utf-8'))
pool = json.loads((FALA/'pool.json').read_text(encoding='utf-8'))
rows = [r for r in scope if r['fam']=='RPGSystem' and a.lo<=r['seq']<=a.hi and str(r['seq']) not in pool]
with open(FALA/a.out, 'w', encoding='utf-8') as f:
    for r in sorted(rows, key=lambda r: r['seq']):
        f.write(f"{r['seq']} | {r['addrs'][0][0]}\n{r['en']}\n")
        if a.kr: f.write(f"KR: {r['kr']}\n")
        f.write('####\n')
print(f"{a.out}: {len(rows)} seq ({a.lo}-{a.hi}, minus pool)")
