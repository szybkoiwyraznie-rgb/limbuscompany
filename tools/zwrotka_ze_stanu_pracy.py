#!/usr/bin/env python3
"""Nomenclature of the Translator's working state (``stan_pracy.zip``) → AI correction return.

Archiwum roboczego stanu Tłumacza (``/work/`` z ``glossary_pl.tsv``, kartami głosu
i surowymi przekładami ``work/tr/<plik>_<seria>.txt`` w formacie ``@N tekst``, gdzie
``N`` = numer elementu w pliku pakietu ``plik_dla_tlumacza_v2.zip``) zawiera teksty,
których Tłumacz jeszcze nie dostarczył jako zwrotki ``LC_PL*``. Narzędzie:

1. wpisuje teksty ``@N`` w kopie plików pakietu v2 (``sceny/`` i ``widoki/``) —
   dosłownie, bez żadnej zmiany treści (późniejsza seria tego samego pliku wygrywa);
2. importuje je ``tools/import_zwrotki.py --ai --allow-older-package`` do kopii
   magazynu w ``build/`` — importer nigdy nie nadpisuje wpisów Tłumacza, więc
   zmieniają się wyłącznie wpisy AI;
3. eksportuje różnice ``tools/export_zwrotka_ai.py --tryb ai --bazowy tlumaczenie``
   jako zwrotkę korekty AI (``zwrotki/ai/<ID>_<slug>/``).

Wynik ma ``"origin": "ai"`` (to nie jest dostawa Tłumacza): oficjalna zwrotka
``LC_PL*`` z tymi elementami zastąpi te wpisy automatycznie (``replaced_ai``).

Użycie::

    python tools/zwrotka_ze_stanu_pracy.py --stan google_drive/stan_pracy \\
        --pakiet build/pakiet_v2/src --id K03 --out zwrotki/ai/K03_nomenklatura_tlumacza

``--pakiet`` wskazuje rozpakowany ``plik_dla_tlumacza_v2.zip`` z podkatalogami
``s/`` (``sceny.zip``) i ``w/`` (``widoki.zip``); pakiet odtwarza bit w bit
``tools/build_package.py --version 2`` z commitu ``3d79dc27`` (E-008).
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import export_zwrotka_ai, import_zwrotki

ROOT = Path(__file__).resolve().parent.parent
LINE_RE = re.compile(r"^@(\d+) (.*)$")
SERIES_RE = re.compile(r"^(?P<name>.+)_(?P<series>[a-z]+\d*[a-z]?)$")


def item_pl_lines(lines: list[str]) -> list[int | None]:
    """Line index of ``   PL:`` for each numbered element (1-based list index → element N)."""
    out: list[int | None] = []
    current = None
    for i, line in enumerate(lines):
        if re.match(r"^\d+\. \[", line):
            if current is not None:
                out.append(current)
            current = -1
        elif current == -1 and line.startswith("   PL:"):
            current = i
    if current is not None:
        out.append(current)
    return [None if v == -1 else v for v in out]


def fill_package(stan: Path, pakiet: Path, out: Path) -> dict[str, int]:
    tr_dir = stan / "work" / "tr"
    by_file: dict[Path, list[Path]] = defaultdict(list)
    for f in sorted(tr_dir.glob("*.txt")):
        m = SERIES_RE.match(f.stem)
        if not m:
            raise SystemExit(f"nieznana nazwa pliku serii: {f.name}")
        for sub in ("s", "w"):
            src = pakiet / sub / f"{m['name']}.md"
            if src.is_file():
                by_file[src].append(f)
                break
        else:
            raise SystemExit(f"{f.name}: brak pliku {m['name']}.md w pakiecie")
    stats: dict[str, int] = {}
    for src, series in sorted(by_file.items()):
        lines = src.read_text(encoding="utf-8").split("\n")
        pl_lines = item_pl_lines(lines)
        texts: dict[int, str] = {}
        for f in sorted(series, key=lambda p: (p.stat().st_mtime, p.name)):
            for raw in f.read_text(encoding="utf-8").splitlines():
                m = LINE_RE.match(raw)
                if m:
                    texts[int(m[1])] = m[2]
        filled = 0
        for n, text in texts.items():
            if not 1 <= n <= len(pl_lines) or pl_lines[n - 1] is None:
                raise SystemExit(f"{src.name}: element @{n} nie istnieje albo nie ma linii PL")
            lines[pl_lines[n - 1]] = "   PL: " + text
            filled += 1
        dest = out / src.parent.name / src.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        stats[f"{src.parent.name}/{src.name}"] = filled
    return stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--stan", type=Path, required=True, help="rozpakowany stan_pracy.zip (z work/tr/)")
    parser.add_argument("--pakiet", type=Path, required=True, help="rozpakowany pakiet v2 (s/, w/)")
    parser.add_argument("--id", required=True)
    parser.add_argument("--tytul", default="nomenklatura Tłumacza ze stanu pracy")
    parser.add_argument("--opis", default=None)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--work", type=Path, default=ROOT / "build" / "stan_pracy")
    args = parser.parse_args(argv)

    if args.work.exists():
        shutil.rmtree(args.work)
    filled_dir = args.work / "pakiet"
    stats = fill_package(args.stan, args.pakiet, filled_dir)
    print(f"Wpisano {sum(stats.values())} tekstów Tłumacza do {len(stats)} plików pakietu v2.")
    store = args.work / "magazyn"
    shutil.copytree(ROOT / "tlumaczenie", store)
    report = import_zwrotki.import_returns(
        [filled_dir], tlumaczenie_dir=store, allow_older_package=True, origin=import_zwrotki.ORIGIN_AI
    )
    print(
        f"Import --ai do kopii magazynu: przetłumaczono {report.translated_items},"
        f" błędów {len(report.errors)}, ostrzeżeń {len(report.warnings)}."
    )
    if report.errors:
        return 1
    opis = args.opis or (
        "Nomenklatura Tłumacza ze stanu pracy (`stan_pracy.zip`, `work/tr/`): teksty przepisane"
        " dosłownie z surowych przekładów Tłumacza w miejsce wpisów AI (Tłumacz ma pierwszeństwo)."
        " To nie jest dostawa `LC_PL*` — wpisy mają `\"origin\": \"ai\"` i zostaną zastąpione oficjalną"
        " zwrotką Tłumacza. Nie poprawiać treści. Import wyłącznie przez `tools/import_zwrotki.py --ai`"
        " (rejestr `zwrotki/REJESTR.json`)."
    )
    return export_zwrotka_ai.main([
        "--tryb", "ai", "--id", args.id, "--tytul", args.tytul, "--opis", opis,
        "--tlumaczenie", str(store), "--bazowy", str(ROOT / "tlumaczenie"), "--out", str(args.out),
    ])


if __name__ == "__main__":
    raise SystemExit(main())
