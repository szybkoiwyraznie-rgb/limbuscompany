#!/usr/bin/env python3
"""Build one public release: language patch + Czytanki + coverage + notes (D-17).

Used by ``.github/workflows/release.yml`` (every merge to ``main`` and a manual
run publish a GitHub Release) and runnable locally. Reads only versioned
repository inputs, like ``build_lang.py`` and ``build_czytanki.py``.

Output directory (``--out``):

* ``LCB_PL_Polski_<build Steam>_<version>.zip`` — ``LimbusCompany_Data/Lang/``
  (Translator + temporary AI, EN fallback), identical to ``build_lang.py``;
* ``LCB_Czytanki_PL_<version>.zip`` — the 6 PL series of ``build_czytanki.py``;
* ``PL_COVERAGE.json`` — coverage numbers of this release;
* ``RELEASE_NOTES.md`` — release description from
  ``docs/release/NOTATKI_WYDANIA.md`` (Polish; stresses: ongoing translation, the
  Translator supported by AI, translation from Korean);
* ``SHA256SUMS.txt``.

``--sprawdz-czytanki`` fails when the rebuilt ``czytanki/`` differ from Git
(the committed Markdown must be what the release ships). ``--poprzedni <rev>``
lists commits since the previous release under "Co nowego".
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import string
import subprocess
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

ROOT = Path(__file__).resolve().parent.parent
NOTES_TEMPLATE = ROOT / "docs" / "release" / "NOTATKI_WYDANIA.md"
REGISTER = ROOT / "zwrotki" / "REJESTR.json"
MAX_CHANGES = 40


def pct(part: int, whole: int) -> str:
    return f"{100.0 * part / whole:.2f}".replace(".", ",") if whole else "0,00"


def number(value: int) -> str:
    return f"{value:,}".replace(",", "\u00a0")


def translator_packages(register: Path = REGISTER) -> list[str]:
    data = json.loads(register.read_text(encoding="utf-8"))
    return [row["id"] for row in data.get("zwrotki", []) if row.get("pochodzenie") == "tlumacz"]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def changes_since(previous: str | None, limit: int = MAX_CHANGES) -> list[str]:
    """Commit subjects since ``previous`` (no merges), newest first."""
    if not previous:
        return []
    subjects = [s for s in git("log", "--no-merges", "--format=%s", f"{previous}..HEAD").splitlines() if s.strip()]
    return subjects[:limit] + ([f"… i {len(subjects) - limit} wcześniejszych zmian"] if len(subjects) > limit else [])


def coverage(summary, packages: list[str], version: str, commit: str, czytanki_files: int) -> dict:
    return {
        "format": "lcb-release-coverage-v1",
        "wersja": version,
        "commit": commit,
        "steam_buildid": summary.steam_buildid,
        "liscie": {
            "do_przekladu": summary.total_translatable,
            "po_polsku": summary.translated_leaves,
            "tlumacz": summary.human_leaves,
            "ai": summary.ai_leaves,
            "po_angielsku": summary.fallback_leaves,
            "procent_po_polsku": round(100.0 * summary.translated_leaves / summary.total_translatable, 4)
            if summary.total_translatable else 0.0,
        },
        "fabula": {"do_przekladu": summary.story_translatable, "tlumacz": summary.story_human_leaves},
        "zwrotki_tlumacza": packages,
        "pliki_json_paczki": summary.files_written,
        "czytanki_pliki": czytanki_files,
    }


def render_notes(cov: dict, patch_name: str, czytanki_name: str, changes: list[str],
                 template: Path = NOTES_TEMPLATE) -> str:
    leaves, story = cov["liscie"], cov["fabula"]
    total = leaves["do_przekladu"]
    packages = cov["zwrotki_tlumacza"]
    if changes:
        changes_md = "\n".join(f"- {c}" for c in changes)
    else:
        changes_md = "- Pierwsze wydanie w GitHub Releases — stan opisany powyżej."
    values = {
        "version": cov["wersja"],
        "commit": cov["commit"],
        "steam_build": cov["steam_buildid"],
        "pct_total": pct(leaves["po_polsku"], total),
        "translated": number(leaves["po_polsku"]),
        "total": number(total),
        "pct_human": pct(leaves["tlumacz"], total),
        "human": number(leaves["tlumacz"]),
        "pct_ai": pct(leaves["ai"], total),
        "ai": number(leaves["ai"]),
        "pct_fallback": pct(leaves["po_angielsku"], total),
        "fallback": number(leaves["po_angielsku"]),
        "pct_story": pct(story["tlumacz"], story["do_przekladu"]),
        "story_human": number(story["tlumacz"]),
        "story_total": number(story["do_przekladu"]),
        "translator_packages": (f"`{packages[0]}`–`{packages[-1]}` ({len(packages)})" if len(packages) > 1
                                else ", ".join(f"`{p}`" for p in packages) or "—"),
        "patch_name": patch_name,
        "czytanki_name": czytanki_name,
        "changes": changes_md,
    }
    return string.Template(template.read_text(encoding="utf-8")).substitute(values)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", required=True, help="np. <numer przebiegu>-<sha8> w CI")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--poprzedni", help="rewizja poprzedniego wydania (lista zmian)")
    parser.add_argument("--commit", help="commit źródłowy (domyślnie HEAD)")
    parser.add_argument("--sprawdz-czytanki", action="store_true",
                        help="przerwij, gdy przebudowane czytanki/ różnią się od Gita")
    args = parser.parse_args(argv)

    from tools.build_lang import build_lang_pack

    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)
    commit = args.commit or git("rev-parse", "HEAD").strip()

    staging = out / "LCB_PL_Polski.zip"
    summary = build_lang_pack(out_zip=staging)
    if summary.build_warnings:
        raise SystemExit("ostrzeżenia budowy paczki: " + "; ".join(summary.build_warnings))
    patch = out / f"LCB_PL_Polski_{summary.steam_buildid}_{args.version}.zip"
    staging.replace(patch)
    summary.out_zip = patch

    czytanki = out / f"LCB_Czytanki_PL_{args.version}.zip"
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_czytanki.py"), "--jezyki", "pl",
                    "--zip", str(czytanki)], cwd=ROOT, check=True)
    if args.sprawdz_czytanki:
        dirty = git("status", "--porcelain", "--", "czytanki").strip()
        if dirty:
            raise SystemExit("czytanki/ w Gicie są nieaktualne wobec danych — przebuduj je "
                             "(tools/build_czytanki.py) i zatwierdź:\n" + dirty)
    import zipfile
    with zipfile.ZipFile(czytanki) as zf:
        czytanki_files = len(zf.namelist())

    cov = coverage(summary, translator_packages(), args.version, commit, czytanki_files)
    (out / "PL_COVERAGE.json").write_text(json.dumps(cov, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    notes = render_notes(cov, patch.name, czytanki.name, changes_since(args.poprzedni))
    (out / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")
    assets = [patch, czytanki, out / "PL_COVERAGE.json"]
    (out / "SHA256SUMS.txt").write_text("".join(f"{sha256(p)}  {p.name}\n" for p in assets), encoding="utf-8")
    leaves = cov["liscie"]
    print(f"wydanie {args.version}: {patch.name} ({patch.stat().st_size} B), {czytanki.name} "
          f"({czytanki_files} plików); po polsku {leaves['po_polsku']}/{leaves['do_przekladu']} "
          f"(Tłumacz {leaves['tlumacz']}, AI {leaves['ai']}); fabuła Tłumacza "
          f"{cov['fabula']['tlumacz']}/{cov['fabula']['do_przekladu']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
