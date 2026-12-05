#!/usr/bin/env python3
"""Rebuild ``tlumaczenie/`` from the registered returns (``zwrotki/REJESTR.json``).

Magazyn przekładów jest **pochodną** zarejestrowanych zwrotek (`D-13`): każdy wpis
— Tłumacza i AI — musi dać się odtworzyć, importując po kolei pozycje rejestru
kanonicznym importerem (``tools/import_zwrotki.py``, wszystkie bramki: adresy,
tekst źródłowy, tokeny, Hangul, priorytet Tłumacza, atomowy zapis, MANIFEST).

* ``--check`` (domyślnie) — odtwarza magazyn w katalogu roboczym (``build/``,
  ignorowany) i porównuje bajt w bajt z ``tlumaczenie/``; kod 1 przy różnicy.
  Wykrywa każdy zapis z pominięciem procedury (ręczna edycja, skrypt spoza
  ``tools/``, zwrotka niezarejestrowana).
* ``--write`` — odtwarza i podmienia ``tlumaczenie/`` (po dodaniu zwrotki do rejestru).

Pozycja rejestru::

    {"id": "LC_PL4", "pochodzenie": "tlumacz" | "ai", "sciezki": ["zwrotki/..."],
     "starszy_pakiet": false, "opis": "..."}

``sciezki`` przyjmują wzorce glob względem korzenia repozytorium (rozwijane i
sortowane); ``starszy_pakiet`` = ``--allow-older-package``.
"""
from __future__ import annotations

import argparse
import contextlib
import filecmp
import io
import json
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import import_zwrotki

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "zwrotki" / "REJESTR.json"
WORK = ROOT / "build" / "magazyn"
ORIGINS = {"tlumacz": import_zwrotki.ORIGIN_TRANSLATOR, "ai": import_zwrotki.ORIGIN_AI}
REGISTRY_FORMAT = "lcb-rejestr-zwrotek-v1"


class RegistryError(ValueError):
    pass


def load_registry(path: Path, root: Path) -> list[dict]:
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("format") != REGISTRY_FORMAT:
        raise RegistryError(f"{path}: nieznany format rejestru {doc.get('format')!r}")
    seen: set[str] = set()
    out: list[dict] = []
    for pos, entry in enumerate(doc.get("zwrotki", []), 1):
        zid = entry.get("id")
        if not zid or zid in seen:
            raise RegistryError(f"pozycja {pos}: brak lub powtórzony identyfikator {zid!r}")
        seen.add(zid)
        origin = entry.get("pochodzenie")
        if origin not in ORIGINS:
            raise RegistryError(f"{zid}: pochodzenie musi być 'tlumacz' albo 'ai'")
        paths: list[Path] = []
        for pattern in entry.get("sciezki", []):
            if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
                raise RegistryError(f"{zid}: ścieżka spoza repozytorium {pattern!r}")
            matched = sorted(root.glob(pattern))
            if not matched:
                raise RegistryError(f"{zid}: wzorzec {pattern!r} nie pasuje do żadnego pliku")
            paths.extend(matched)
        if not paths:
            raise RegistryError(f"{zid}: brak ścieżek")
        out.append({
            "id": zid,
            "origin": ORIGINS[origin],
            "label": origin,
            "paths": paths,
            "older": bool(entry.get("starszy_pakiet", False)),
        })
    if not out:
        raise RegistryError(f"{path}: rejestr jest pusty")
    return out


def rebuild(
    registry_path: Path = REGISTRY,
    out_dir: Path = WORK,
    root: Path = ROOT,
    localize: Path | None = None,
    story_index: Path | None = None,
    index_manifest: Path | None = None,
    verbose: bool = True,
) -> list[tuple[str, import_zwrotki.ImportReport]]:
    entries = load_registry(registry_path, root)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    results = []
    for entry in entries:
        kwargs = {
            "inputs": entry["paths"],
            "tlumaczenie_dir": out_dir,
            "allow_older_package": entry["older"],
            "origin": entry["origin"],
        }
        if localize is not None:
            kwargs["localize_path"] = localize
        if story_index is not None:
            kwargs["story_index_path"] = story_index
        if index_manifest is not None:
            kwargs["index_manifest_path"] = index_manifest
        report = import_zwrotki.import_returns(**kwargs)
        if report.errors:
            msg = "\n".join(f"  - {e}" for e in report.errors[:25])
            raise RegistryError(f"{entry['id']}: import odrzucony ({len(report.errors)} błędów)\n{msg}")
        results.append((entry["id"], report))
        if verbose:
            print(
                f"{entry['id']:<10} {entry['label']:<7} plików {report.files_read:>3}  "
                f"adresów {report.addresses_updated:>6}  ostrzeżeń {len(report.warnings)}"
            )
    return results


def compare_dirs(expected: Path, actual: Path) -> list[str]:
    """Relative paths that differ (missing, extra or different bytes)."""
    def files(base: Path) -> set[str]:
        return {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()} if base.is_dir() else set()

    exp, act = files(expected), files(actual)
    diffs = [f"brak w tlumaczenie/: {p}" for p in sorted(exp - act)]
    diffs += [f"nadmiarowy w tlumaczenie/: {p}" for p in sorted(act - exp)]
    for rel in sorted(exp & act):
        if not filecmp.cmp(expected / rel, actual / rel, shallow=False):
            diffs.append(f"różna treść: {rel}")
    return diffs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="porównaj odtworzony magazyn z tlumaczenie/ (domyślnie)")
    mode.add_argument("--write", action="store_true", help="podmień tlumaczenie/ na odtworzony magazyn")
    parser.add_argument("--rejestr", type=Path, default=REGISTRY)
    parser.add_argument("--tlumaczenie", type=Path, default=ROOT / "tlumaczenie")
    parser.add_argument("--robocze", type=Path, default=WORK, help="katalog roboczy (domyślnie build/magazyn)")
    parser.add_argument("-q", "--quiet", action="store_true")
    args = parser.parse_args(argv)

    try:
        stream = io.StringIO() if args.quiet else None
        with contextlib.redirect_stdout(stream) if stream else contextlib.nullcontext():
            rebuild(args.rejestr, args.robocze, verbose=True)
    except (RegistryError, FileNotFoundError, ValueError) as exc:
        print(f"BŁĄD: {exc}", file=sys.stderr)
        return 2

    if args.write:
        target = args.tlumaczenie
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(args.robocze, target)
        shutil.rmtree(args.robocze)
        print(f"Zapisano magazyn odtworzony z rejestru do {target}.")
        return 0

    diffs = compare_dirs(args.robocze, args.tlumaczenie)
    shutil.rmtree(args.robocze)
    if diffs:
        print(f"MAGAZYN NIEZGODNY Z REJESTREM: {len(diffs)} różnic (wpisy spoza procedury?)", file=sys.stderr)
        for line in diffs[:25]:
            print(f"  - {line}", file=sys.stderr)
        print("Napraw: zarejestruj zwrotkę w zwrotki/REJESTR.json i uruchom tools/rebuild_store.py --write.", file=sys.stderr)
        return 1
    print("Magazyn zgodny z rejestrem zwrotek (bajt w bajt).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
