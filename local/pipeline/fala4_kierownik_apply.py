#!/usr/bin/env python3
"""Fala 4 — E-031: Dante = „Kierownik" (kanon Tłumacza, Prolog) — korekta AI-wpisów.

Zamienia „Zarządc-" na deklinację „Kierownik-" we wszystkich wpisach AI odnoszących
się do Dantego (Manager). Zachowuje: „Zarządczyni La Manchalandu" (tytuł Tożsamości,
nie-Dante), przymiotniki proceduralne LC-lore („procedur(ach) zarządczych"), wpis
Sisyphe (prawa zarządcy Systemu — Jeanne), stewards Gregora („zarządcy domu").

Użycie: python3 local/pipeline/fala4_kierownik_apply.py [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.import_zwrotki import TranslationStore, sha256_text
from tools.localize import Snapshot, list_row_steps

ROOT = Path(__file__).resolve().parents[2]


def walk(node, path=""):
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, f"{path}.{k}" if path else str(k))
    elif isinstance(node, list):
        for step, item in list_row_steps(node):
            yield from walk(item, path + step)


PROTECT = [
    "Zarządczyni La Manchalandu",
    "zarządczyni La Manchalandu",
    "procedur zarządczych",
    "procedurach zarządczych",
]

# (logical, substring-addr) — wpisy pomijane w całości (nie-Dante)
KEEP_KEYS = [
    ("AbnormalityGuides-a1c10p3.json", "id=1524"),      # prawa zarządcy Systemu Sisyphe (Jeanne)
    ("EGOVoiceDig/Voice_EGO_Gregor_12.json", "id=battle_erosion_21206_1"),  # stewards domu
]

PHRASES = [
    ("drogi Zarządco Esquire", "drogi Kierowniku Esquire"),
    ("Drogi Zarządco Esquire", "Drogi Kierowniku Esquire"),
    ("Zarządco Esquire", "Kierowniku Esquire"),
    ("Managerze Esquire", "Kierowniku Esquire"),
    ("Dostojny Zarządco", "Dostojny Kierowniku"),
    ("Dostojni Zarządco", "Dostojni Kierowniku"),
    ("panu zarządcy", "panu Kierownikowi"),
    ("Panu Zarządcy", "Panu Kierownikowi"),
    ("przystoi zarządcy", "przystoi Kierownikowi"),
    ("rozkazem zarządcy wykonawczego", "rozkazem Kierownika Wykonawczego"),
    ("Rozkazem zarządcy wykonawczego", "Rozkazem Kierownika Wykonawczego"),
    ("Zarządcu Wykonawczy", "Wykonawczy Kierowniku"),
    ("doświadczeniu zarządczym", "doświadczeniu kierowniczym"),
    ("wynik pracy zarządczej", "wynik pracy Kierownika"),
    ("Praca Zarządcza", "Praca Kierownicza"),
    ("Pracę Zarządczą", "Pracę Kierowniczą"),
    ("do zarządcy", "do Kierownika"),
    ("czasu zarządcy", "czasu Kierownika"),
    ("obciążenia zarządcy", "obciążenia Kierownika"),
    ("wybór zarządcy", "wybór Kierownika"),
]

GENERIC = [
    # str.replace — bezpieczne: polskie ó ≠ o, brak kolizji podsłabańców; \b nie działa
    # przy „Zarządca" tuż po dosłownym „\n" (poprzedzające „n" = znak słowa).
    ("Zarządczynio", "Kierowniku"), ("zarządczynio", "kierowniku"),
    ("Zarządców", "Kierowników"), ("zarządców", "kierowników"),
    ("Zarządcę", "Kierownika"), ("zarządcę", "kierownika"),
    ("Zarządcą", "Kierownikiem"), ("zarządcą", "kierownikiem"),
    ("Zarządco", "Kierowniku"), ("zarządco", "kierowniku"),
    ("Zarządca", "Kierownik"), ("zarządca", "kierownik"),
    ("Zarządcu", "Kierowniku"), ("zarządcu", "kierowniku"),
    ("Zarządcy", "Kierownika"), ("zarządcy", "kierownika"),  # domyślnie dopełniacz
]


def transform(pl: str) -> str:
    stash: dict[str, str] = {}
    for i, p in enumerate(PROTECT):
        key = f"\x00P{i}\x00"
        if p in pl:
            pl = pl.replace(p, key)
            stash[key] = p
    for a, b in PHRASES:
        pl = pl.replace(a, b)
    for a, b in GENERIC:
        pl = pl.replace(a, b)
    for key, p in stash.items():
        pl = pl.replace(key, p)
    return pl


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    snap = Snapshot.open(ROOT / "index" / "localize")
    root = snap._root
    raw: dict[str, dict[str, dict[str, str]]] = {"en": {}, "kr": {}}
    for lang in ("en", "kr"):
        for logical, name in snap.files[lang].items():
            data = json.loads((root / name).read_text(encoding="utf-8-sig"))
            raw[lang][logical] = dict(walk(data))

    store = TranslationStore.load(ROOT / "tlumaczenie")
    changed = []
    kept = []
    skipped_hash = []
    for logical, bucket in sorted(store.files.items()):
        for addr, e in sorted(bucket.items()):
            if e.get("origin") != "ai" or not re.search(r"[Zz]arządc", e.get("pl", "")):
                continue
            if any(logical == lf and sub in addr for lf, sub in KEEP_KEYS):
                kept.append(f"{logical} :: {addr[:60]}")
                continue
            en = raw["en"].get(logical, {}).get(addr, "")
            kr = raw["kr"].get(logical, {}).get(addr, "")
            if not en or sha256_text(en) != e.get("en_sha256") or sha256_text(kr) != e.get("kr_sha256"):
                skipped_hash.append(f"{logical} :: {addr[:70]}")
                continue
            new_pl = transform(e["pl"])
            if new_pl == e["pl"]:
                kept.append(f"(bez zmian) {logical} :: {addr[:60]}")
                continue
            changed.append((logical, addr, e["pl"], new_pl, kr, en))
            if not args.dry_run:
                store.set_leaf(logical, addr, new_pl, kr, en, "ai")

    print(f"zmienionych: {len(changed)} | pominięto (keep): {len(kept)} | hash-mismatch: {len(skipped_hash)}")
    for k in kept:
        print(f"  KEEP {k}")
    for k in skipped_hash:
        print(f"  HASH {k}")
    leftovers = []
    for logical, bucket in sorted(store.files.items()):
        for addr, e in sorted(bucket.items()):
            if e.get("origin") != "ai":
                continue
            pl = e.get("pl", "")
            if not re.search(r"[Zz]arządc", pl):
                continue
            if any(logical == lf and sub in addr for lf, sub in KEEP_KEYS):
                continue
            res = pl
            for i, p in enumerate(PROTECT):
                res = res.replace(p, f"\x00P{i}\x00")
            if re.search(r"[Zz]arządc", res):
                i = re.search(r"[Zz]arządc", res).start()
                leftovers.append(f"{logical} :: {addr[:55]} :: …{res[max(0,i-45):i+55]}…")
    if leftovers:
        print(f"RESZTKI Zarządc- w store: {len(leftovers)}")
        for l in leftovers[:15]:
            print(f"  {l}")
    if args.dry_run:
        print("DRY-RUN — bez zapisu")
        return 0
    if changed:
        manifest = json.loads((ROOT / "tlumaczenie" / "MANIFEST.json").read_text(encoding="utf-8"))
        store.save_atomic(manifest)
        print("ZAPISANO tlumaczenie/ (atomic)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
