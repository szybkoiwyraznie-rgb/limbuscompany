#!/usr/bin/env python3
"""Fala 4 — E-031: Dante = „Kierownik" (kanon Tłumacza, Prolog) — audyt AI-wpisów z „Zarządc-".

Drukuje plik | addr | EN | PL (pełne) dla każdego wpisu AI zawierającego /Zarządc/i,
z EN/KR ze snapshotu index/localize (spadki nie z scope — pokrywa też stare fale).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.import_zwrotki import TranslationStore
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


def main() -> int:
    snap = Snapshot.open(ROOT / "index" / "localize")
    root = snap._root
    texts: dict[str, dict[str, dict[str, str]]] = {"en": {}, "kr": {}}
    for lang in ("en", "kr"):
        for logical, name in snap.files[lang].items():
            data = json.loads((root / name).read_text(encoding="utf-8-sig"))
            texts[lang][logical] = dict(walk(data))

    store = TranslationStore.load(ROOT / "tlumaczenie")
    lines = []
    n = 0
    for logical, bucket in sorted(store.files.items()):
        for addr, e in sorted(bucket.items()):
            if e.get("origin") != "ai" or not re.search(r"[Zz]arządc", e.get("pl", "")):
                continue
            n += 1
            en = texts["en"].get(logical, {}).get(addr, "<BRAK EN>")
            kr = texts["kr"].get(logical, {}).get(addr, "<BRAK KR>")
            pl = e["pl"].replace("\\n", " ⏎ ")
            en = en.replace("\\n", " ⏎ ")
            lines.append(f"### {n}. {logical}\n  addr: {addr}\n  EN: {en}\n  KR: {kr}\n  PL: {pl}\n")
    out = ROOT / "local" / "fala4" / "zarzadca_audit.txt"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wpisów: {n} → {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
