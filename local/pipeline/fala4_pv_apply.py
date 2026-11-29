#!/usr/bin/env python3
"""Fala 4 — apply odzywek ID (PersonVoice) z pv_batch1..7.json do tlumaczenie/.

Etykiety (.desc): mapa EN→PL (etykiety z batchy + rozszerzenia wariantów #/1/2/3),
aplikowana do WSZYSTKICH identity (etykiety to globalne stringi UI).
Kwestie (.dlg/.text): tylko identity pokryte pv_batch (76 wydanych ≤ 2023-11-16,
Canto V); slot z id=<slot>_<ident><A?>_<n>; identity po cutoffie zostają EN.

Użycie:
  python3 local/pipeline/fala4_pv_apply.py [--dry-run]
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.import_zwrotki import (
    TranslationStore, validate_tokens, has_unexpected_hangul,
)
from tools.lcb_text import Texts
from tools.localize import Snapshot, field_name
from tools.package_views import NON_TRANSLATABLE_FIELDS, compute_limit, encode_view_text, visible_len

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local" / "fala4"

NOISE = {"999999", "TabExplain", "TabExpalin"}

# Warianty etykiet nieobecne w pv_batch (autorskie, wg konwencji kanonu PV):
LABEL_EXT = {
    "Chatter #4": "Rozmowa #4",
    "Chatter #5": "Rozmowa #5",
    "Commencing Attack 1": "Rozpoczęcie ataku 1",
    "Commencing Attack 2": "Rozpoczęcie ataku 2",
    "Death #1": "Śmierć #1",
    "Death #2": "Śmierć #2",
    "Deployment 1": "Wysłanie 1",
    "Deployment 2": "Wysłanie 2",
    "Enemy Staggered": "Pochwianie wroga",
    "Enemy Staggered 1": "Pochwianie wroga 1",
    "Enemy Staggered 2": "Pochwianie wroga 2",
    "Entry": "Wejście na etap",
    "Extra Condition Fulfilled": "Spełnienie dodatkowych warunków",
    "On Kill 3": "Po zabójstwie 3",
    "Stage Entry 1": "Wejście na etap 1",
    "Stage Entry 2": "Wejście na etap 2",
    "Staggered 1": "Pochwianie 1",
    "Staggered 2": "Pochwianie 2",
    "Viewed in Battle 1": "Podgląd w bitwie 1",
    "Viewed in Battle 2": "Podgląd w bitwie 2",
    "Viewed in Battle 3": "Podgląd w bitwie 3",
}

ID_RE = re.compile(r"dataList\[id=(.+?)_(\d{5})([A-Z]?)_(\d+)\]$")


def toks(t: str) -> set[str]:
    return {x for x in re.findall(r"\[([^\]]+)\]", t) if x not in NOISE and not x.isdigit()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    scope = json.loads((OUT / "scope.json").read_text(encoding="utf-8"))
    entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
    pv = [r for r in entries if r["fam"] == "PersonVoice"]

    labels: dict[str, str] = {}
    identities: dict[str, dict[str, str]] = {}
    for n in range(1, 8):
        d = json.loads((OUT / f"pv_batch{n}.json").read_text(encoding="utf-8"))
        labels.update(d["labels"])
        identities.update({k.lower(): v for k, v in d["identities"].items()})
    labels.update(LABEL_EXT)

    snap = Snapshot.open(ROOT / "index" / "localize")
    store = TranslationStore.load(ROOT / "tlumaczenie")
    known_kw = set(Texts(snap, "kr").keywords) | set(Texts(snap, "en").keywords) | {"ATTRIBUTES"}

    errors = []
    skip_file: set[str] = set()
    skip_slot: collections.Counter = collections.Counter()
    token_report: collections.Counter = collections.Counter()
    applied = 0
    leaf_count = 0

    for rec in pv:
        seq = str(rec["seq"])
        kr, en = rec["kr"], rec["en"]
        # slot zapasowy z pierwszego adresu z id (dla adresów bez id, np. texts[#9].text)
        fallback_slot = None
        for _lf, a in rec["addrs"]:
            m = ID_RE.match(a.rsplit("].", 1)[0] + "]")
            if m:
                fallback_slot = f"smalltalk{m.group(4)}" if m.group(1) == "smalltalk" else m.group(1)
                break
        for lf, addr in rec["addrs"]:
            fld = field_name(addr)
            if fld in NON_TRANSLATABLE_FIELDS:
                errors.append(f"{seq} {lf} {addr}: pole nietłumaczalne")
                continue
            stem = PurePosixPath(lf).stem.lower()
            if fld == "desc":
                pl = labels.get(en)
                if pl is None:
                    errors.append(f"{seq} brak etykiety dla EN {en!r}")
                    continue
            else:
                pvfields = identities.get(stem)
                if pvfields is None and re.search(r"\d{5}[a-z]$", stem):
                    pvfields = identities.get(re.sub(r"[a-z]$", "", stem))
                if pvfields is None:
                    skip_file.add(lf)
                    continue
                m = ID_RE.match(addr.rsplit("].", 1)[0] + "]")
                slot = m.group(1) if m else fallback_slot
                if slot == "smalltalk" and m:
                    slot = f"smalltalk{m.group(4)}"
                pl = pvfields.get(slot) if slot else None
                if pl is None:
                    skip_slot[f"{lf}::{slot}"] += 1
                    continue
            pl_raw = pl.replace("\n", "\\n")
            lim = compute_limit(fld, encode_view_text(kr), encode_view_text(en))
            if visible_len(pl_raw) > lim:
                errors.append(f"{seq} {lf} {addr}: LEN {visible_len(pl_raw)} > {lim}")
                continue
            errs = validate_tokens(pl_raw, kr, en, known_kw, lf)
            if errs:
                errors.append(f"{seq} {lf} {addr}: {errs}")
                continue
            if has_unexpected_hangul(pl_raw, kr, en, lf):
                errors.append(f"{seq} {lf} {addr}: Hangul w PL")
                continue
            miss = toks(kr) - toks(pl)
            if miss:
                token_report[f"{seq} {sorted(miss)}"] += 1
            if not args.dry_run:
                store.set_leaf(lf, addr, pl, kr, en, "ai")
            applied += 1
            leaf_count += 1

    print(f"liści do importu: {leaf_count} | par: {len(pv)}")
    print(f"plików pominiętych (identity po Canto V): {len(skip_file)}")
    if skip_file:
        for f in sorted(skip_file)[:8]:
            print(f"  {f}")
    if skip_slot:
        print(f"slotów pominiętych (brak w pv_batch): {sum(skip_slot.values())} ({len(skip_slot)} kombinacji)")
        for k, n in list(skip_slot.most_common())[:10]:
            print(f"  {k}: {n}")
    if token_report:
        print(f"TOKEN MISS (do triage): {len(token_report)}")
        for k in list(token_report)[:20]:
            print(f"  {k}")
    if errors:
        print(f"BŁĘDY: {len(errors)} (pierwsze 10)")
        for e in errors[:10]:
            print(f"  {e}")
    if errors:
        return 1
    if args.dry_run:
        print("DRY-RUN OK — bez zapisu")
        return 0
    manifest = json.loads((ROOT / "tlumaczenie" / "MANIFEST.json").read_text(encoding="utf-8"))
    store.save_atomic(manifest)
    print("ZAPISANO tlumaczenie/ (atomic)")
    snap.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
