# -*- coding: utf-8 -*-
# Mapa EN->PL z przetłumaczonych parts (RPGSystem 12526+) do recyklingu identycznych EN
import json, sys
from pathlib import Path
FALA = Path(__file__).resolve().parent
scope = json.loads((FALA/'scope.json').read_text(encoding='utf-8'))
en_by = {str(r['seq']): r['en'] for r in scope if r['fam']=='RPGSystem'}
reuse = {}
for n in list(range(81,104)):
    p = FALA/f'parts_{n}.json'
    if p.exists():
        for s, pl in json.loads(p.read_text(encoding='utf-8')).items():
            en = en_by.get(s)
            if en is not None and en not in reuse:
                reuse[en] = pl
json.dump(reuse, open(FALA/'en2pl.json','w',encoding='utf-8'), ensure_ascii=False)
print(f'en2pl.json: {len(reuse)} mapowan EN->PL')
