#!/usr/bin/env python3
"""Fala 4 — audyt „limbo": przetłumaczone (pool/parts), ale nieobecne w tlumaczenie/.

Porównuje każdy seq scope mający wartość w pool+parts_* z liśćmi store
(store.files[logical][addr].pl). Raport per fam: applied / limbo / mismatch.
PersonVoice nie jest seq-keyed (pv_batch = file+slot) — raportowany osobno.

Użycie: python3 local/pipeline/fala4_limbo_audit.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.import_zwrotki import TranslationStore

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local" / "fala4"


def main() -> int:
    scope = json.loads((OUT / "scope.json").read_text(encoding="utf-8"))
    entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
    pool = json.loads((OUT / "pool.json").read_text(encoding="utf-8"))
    values = dict(pool)
    for f in sorted(OUT.glob("parts_*.json")):
        values.update(json.loads(f.read_text(encoding="utf-8")))

    store = TranslationStore.load(ROOT / "tlumaczenie")

    stats: dict[str, dict] = {}
    for rec in entries:
        fam = rec["fam"]
        if fam == "PersonVoice":
            continue  # file/slot-keyed, audytowany osobno
        seq = str(rec["seq"])
        pl = values.get(seq)
        if pl is None:
            continue
        st = stats.setdefault(fam, {"seqs": 0, "ok": 0, "limbo": 0, "partial": 0, "mismatch": 0, "limbo_list": []})
        st["seqs"] += 1
        addrs = rec["addrs"]
        found = 0
        diff = 0
        for lf, addr in addrs:
            entry = store.files.get(lf, {}).get(addr)
            if entry is None:
                continue
            found += 1
            if entry.get("pl") != pl:
                diff += 1
        if found == 0:
            st["limbo"] += 1
            st["limbo_list"].append(seq)
        elif found < len(addrs):
            st["partial"] += 1
            st["limbo_list"].append(seq)
        elif diff:
            st["mismatch"] += 1
        else:
            st["ok"] += 1

    print(f"{'fam':22s} {'val':>5s} {'ok':>5s} {'limbo':>6s} {'part':>5s} {'mis':>4s}")
    for fam, st in sorted(stats.items(), key=lambda x: -x[1]["limbo"]):
        print(f"{fam:22s} {st['seqs']:5d} {st['ok']:5d} {st['limbo']:6d} {st['partial']:5d} {st['mismatch']:4d}")
        if st["limbo_list"]:
            print(f"    limbo seqs: {st['limbo_list'][:12]}")

    # PersonVoice: liście .desc/.dlg/.text w store
    pv_desc = pv_dlg = 0
    for lf, bucket in store.files.items():
        if not lf.startswith("PersonalityVoiceDlg/"):
            continue
        for addr, entry in bucket.items():
            if addr.endswith(".desc"):
                pv_desc += 1
            elif addr.endswith((".dlg", ".text")):
                pv_dlg += 1
    print(f"PersonVoice w store: desc={pv_desc} (oczekiwane 4751), dlg/text={pv_dlg} (oczekiwane ~1789)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
