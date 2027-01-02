#!/usr/bin/env python3
"""Build every Czytanki series in one command (EN/KR from ``index/``, PL from the store).

Jedno polecenie zamiast ręcznego snapshotu (E-088)::

    python tools/build_czytanki.py                 # PL: wszystkie 6 serii
    python tools/build_czytanki.py --jezyki en kr pl
    python tools/build_czytanki.py --zip dist/LCB_Czytanki_PL_<data>_vN.zip

PL czyta wyłącznie to, co trafia do gry: ``tools/build_lang.py --unpack-to``
(magazyn ``tlumaczenie/`` + fallback EN wbudowany per wpis) rozpakowane do
``build/czytanki/`` (ignorowany, w pełni regenerowalny), uzupełnione o
``index/localize/en`` i ``kr`` dla tabel spoza paczki. Układ serii jest
zamrożony (O-04) — narzędzie tylko uruchamia istniejące buildery z jawnymi
argumentami (domyślne argumenty builderów piszą serie EN).
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "build" / "czytanki"
STATIC = ROOT / "index" / "static-data"
LOCALIZE = ROOT / "index" / "localize"
# seria → (builder, czy pierwszym argumentem jest static-data)
SERIES = {
    "fabula": ("build_reading.py", False),
    "plik_ID": ("build_profiles.py", True),
    "plik_EGO": ("build_ego.py", True),
    "plik_META": ("build_meta.py", False),
    "historie_ID": ("build_idstories.py", False),
    "deployment": ("build_deployments.py", False),
}
SERIES_BY_LANG = {
    "en": ("fabula", "plik_ID"),
    "kr": ("fabula", "plik_ID"),
    "pl": tuple(SERIES),
}
PREFIXES = ("EN_", "KR_", "JP_")


def logical(rel: Path) -> str:
    name = rel.name
    for p in PREFIXES:
        if name.startswith(p):
            name = name[len(p):]
            break
    return (rel.parent / name).as_posix()


def run(cmd: list[str]) -> None:
    print("$", " ".join(Path(c).name if c == sys.executable else c for c in cmd), flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)


def build_pl_snapshot(work: Path) -> Path:
    """``work/snapshot/{pl,en,kr}``: built Lang/Polski + EN fallback for tables outside it."""
    if work.exists():
        shutil.rmtree(work)
    unpacked = work / "lang"
    # --tylko-wielkie-litery: Czytanki trzymają pełne nazwy Tłumacza
    # (decyzja właściciela, D-25), ale w zapisie tytułowym (D-26);
    # skrócone formy długościowe z uwag obowiązują tylko w grze.
    run([sys.executable, "tools/build_lang.py", "--tylko-wielkie-litery", "--out", str(work / "paczka.zip"), "--unpack-to", str(unpacked)])
    langs = [p for p in unpacked.rglob("Polski") if p.is_dir() and p.parent.name == "Lang"]
    if len(langs) != 1:
        raise SystemExit(f"nie znaleziono jednoznacznie Lang/Polski w {unpacked}")
    snap = work / "snapshot"
    shutil.copytree(langs[0], snap / "pl", ignore=shutil.ignore_patterns("Font", "config.json"))
    for lang in ("en", "kr"):
        shutil.copytree(LOCALIZE / lang, snap / lang)
    have = {logical(p.relative_to(snap / "pl")) for p in (snap / "pl").rglob("*.json")}
    added = 0
    for src in sorted((LOCALIZE / "en").rglob("*.json")):
        rel = src.relative_to(LOCALIZE / "en")
        if logical(rel) not in have:
            dst = snap / "pl" / logical(rel)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            added += 1
    print(f"snapshot PL: {snap} (+{added} tabel EN spoza paczki)")
    return snap


def build_series(lang: str, series: list[str], snapshot: Path) -> list[Path]:
    outs = []
    for name in series:
        tool, needs_static = SERIES[name]
        out = ROOT / "czytanki" / f"{name}_{lang.upper()}"
        cmd = [sys.executable, f"tools/{tool}"]
        if needs_static:
            cmd.append(str(STATIC))
        cmd += [str(snapshot), "--lang", lang, "--out", str(out)]
        run(cmd)
        outs.append(out)
    return outs


def write_zip(target: Path, dirs: list[Path]) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(p for d in dirs for p in d.rglob("*") if p.is_file())
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in files:
            info = zipfile.ZipInfo(path.relative_to(ROOT / "czytanki").as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, path.read_bytes())
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"zip: {target} — {len(files)} plików, {target.stat().st_size} B, SHA-256 {digest}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--jezyki", nargs="+", choices=sorted(SERIES_BY_LANG), default=["pl"])
    parser.add_argument("--serie", nargs="+", choices=sorted(SERIES), help="tylko wybrane serie")
    parser.add_argument("--zip", type=Path, help="spakuj serie PL do archiwum (np. dist/LCB_Czytanki_PL_…_vN.zip)")
    parser.add_argument("--robocze", type=Path, default=WORK)
    args = parser.parse_args(argv)

    pl_dirs: list[Path] = []
    for lang in args.jezyki:
        series = [s for s in SERIES_BY_LANG[lang] if not args.serie or s in args.serie]
        snapshot = build_pl_snapshot(args.robocze) if lang == "pl" else LOCALIZE
        outs = build_series(lang, series, snapshot)
        if lang == "pl":
            pl_dirs = outs
    if args.zip:
        if not pl_dirs:
            parser.error("--zip wymaga budowy serii PL (--jezyki pl)")
        write_zip(args.zip, pl_dirs)
    if args.robocze.exists():
        shutil.rmtree(args.robocze)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
