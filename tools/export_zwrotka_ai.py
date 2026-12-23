#!/usr/bin/env python3
"""Export AI work in the official ``widoki`` Markdown format (one AI procedure).

Jedyny generator plików roboczych i zwrotek AI (`D-13`). Wynik jest w tym samym
formacie co pakiet dla Tłumacza (``tools/build_package.py``) i wraca do magazynu
wyłącznie przez ``tools/import_zwrotki.py --ai``, z wszystkimi bramkami.

Tryby:

* ``--tryb puste`` — plik roboczy: przetłumaczalne liście bez żadnego przekładu
  w ``tlumaczenie/`` (puste ``PL:``) w zadanym zakresie ``--pliki``; agent wpisuje
  ``PL:``, a gotowy plik zapisuje jako zwrotkę ``zwrotki/ai/<ID>_<slug>/``;
* ``--tylko-adresy PLIK`` — zawęź eksport do adresów wymienionych w pliku
  (linie ``ścieżka logiczna :: adres``, ``#`` = komentarz); przydatne, gdy
  chcemy objąć pojedyncze liście z plików, których większość renderuje się
  ze słownika Tłumacza;

* ``--dopusc-storydata`` — wyjątek od D-11 (fabuła = wyłącznie Tłumacz): pozwala
  objąć eksportem pliki ``StoryData/`` na wyraźne polecenie właściciela
  (np. resztki ``dataList[id=-1]``, E-145); domyślnie wyłączone;

* ``--tryb ai`` — bieżące wpisy ``"origin": "ai"`` z wypełnionym ``PL:``; służy do
  korekt (wyeksportuj → popraw ``PL:`` → zapisz jako nową zwrotkę korekty) i do
  rekonstrukcji (``R01``); ``--bazowy KATALOG`` ogranicza eksport do wpisów, których
  nie ma w magazynie bazowym albo mają w nim inny ``pl``.

Wpisy Tłumacza nigdy nie trafiają do eksportu. Adresy o identycznym KR, EN i PL
w jednym pliku są łączone w jeden element (``źródło: plik :: adres ; adres``).
Pliki wynikowe są dzielone według rodzin plików i rozmiaru (``--max-bajty``).
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.localize import Snapshot, field_name, iter_strings, load_json
from tools.package_views import NON_TRANSLATABLE_FIELDS, compute_limit, encode_view_text

ROOT = Path(__file__).resolve().parent.parent
ID_RE = re.compile(r"^[A-Z]\d{2,3}$")


def family_of(logical_file: str) -> str:
    """Group key for output files: top folder, else name prefix before ``_``/``-``/digits."""
    if "/" in logical_file:
        return logical_file.split("/", 1)[0]
    stem = logical_file[:-5] if logical_file.endswith(".json") else logical_file
    return re.split(r"[_\-]|\d", stem, maxsplit=1)[0] or stem


def load_store(tl_dir: Path) -> dict[str, dict[str, dict]]:
    out: dict[str, dict[str, dict]] = {}
    pliki = tl_dir / "pliki"
    if pliki.is_dir():
        for child in sorted(pliki.rglob("*.json")):
            logical = child.relative_to(pliki).as_posix()
            out[logical] = json.loads(child.read_text(encoding="utf-8")).get("entries", {})
    return out


def is_translatable(addr: str) -> bool:
    return field_name(addr) not in NON_TRANSLATABLE_FIELDS


def matches(logical: str, patterns: list[str]) -> bool:
    return not patterns or any(fnmatch.fnmatchcase(logical, p) for p in patterns)


def collect_items(
    snapshot: Snapshot,
    store: dict[str, dict[str, dict]],
    mode: str,
    patterns: list[str],
    base: dict[str, dict[str, dict]] | None = None,
    allow_story: bool = False,
    only: dict[str, set[str]] | None = None,
) -> tuple[dict[str, list[dict]], dict[str, int]]:
    """Return ``{family: [item, ...]}`` and counters."""
    stats = defaultdict(int)
    families: dict[str, list[dict]] = defaultdict(list)
    files = sorted(set(snapshot.files.get("kr", {})) | set(snapshot.files.get("en", {})))
    if mode == "ai":
        files = sorted(set(files) | set(store))
    for logical in files:
        if not matches(logical, patterns):
            continue
        if logical.startswith("StoryData/") and not allow_story:
            # fabuła (sceny) jest wyłącznie domeną Tłumacza i pakietu scen
            continue
        kr = dict(iter_strings(load_json(snapshot.read("kr", logical)))) if logical in snapshot.files.get("kr", {}) else {}
        en = dict(iter_strings(load_json(snapshot.read("en", logical)))) if logical in snapshot.files.get("en", {}) else {}
        entries = store.get(logical, {})
        groups: dict[tuple[str, str, str], list[str]] = {}
        if mode == "ai":
            addrs = [a for a, e in entries.items() if e.get("origin") == "ai"]
            if base is not None:
                base_entries = base.get(logical, {})
                kept = []
                for a in addrs:
                    prev = base_entries.get(a)
                    if prev is not None and prev.get("pl") == entries[a].get("pl"):
                        stats["zgodne_z_bazowym"] += 1
                        continue
                    kept.append(a)
                addrs = kept
        else:
            addrs = [a for a in list(dict.fromkeys(list(kr) + list(en))) if a not in entries]
        if only is not None:
            addrs = [a for a in addrs if a in only.get(logical, ())]
        for addr in addrs:
            if mode == "puste" and not is_translatable(addr):
                continue
            kr_raw, en_raw = kr.get(addr), en.get(addr)
            if kr_raw is None and en_raw is None:
                stats["adres_nieistniejacy"] += 1
                continue
            src_enc, ref_enc = encode_view_text(kr_raw or ""), encode_view_text(en_raw or "")
            if not src_enc and not ref_enc:
                stats["puste_zrodlo"] += 1
                continue
            if mode == "ai":
                pl_enc = encode_view_text(entries[addr].get("pl", ""))
                if not pl_enc:
                    stats["puste_pl_ai"] += 1
                    continue
            else:
                pl_enc = ""
            groups.setdefault((src_enc, ref_enc, pl_enc), []).append(addr)
        for (src_enc, ref_enc, pl_enc), addr_list in groups.items():
            families[family_of(logical)].append({
                "file": logical,
                "addrs": addr_list,
                "field": field_name(addr_list[0]),
                "src": src_enc,
                "ref": ref_enc,
                "pl": pl_enc,
            })
            stats["elementy"] += 1
            stats["adresy"] += len(addr_list)
    return families, stats


def render_item(seq: int, item: dict, with_limit: bool) -> str:
    head = item["src"] if item["src"] else item["ref"]
    lines = [f"{seq}. [AI · {item['field']}] {head}"]
    lines.append(f"   źródło: {item['file']} :: {' ; '.join(item['addrs'])}")
    if with_limit:
        lines.append(f"   limit: do {compute_limit(item['field'], item['src'], item['ref'])} znaków")
    lines.append(f"   EN: {item['ref'] or '(brak wersji angielskiej)'}")
    lines.append(f"   PL: {item['pl']}".rstrip() if not item["pl"] else f"   PL: {item['pl']}")
    return "\n".join(lines) + "\n"


def write_zwrotka(
    out_dir: Path,
    zid: str,
    title: str,
    families: dict[str, list[dict]],
    with_limit: bool,
    max_bytes: int,
    header_note: str,
) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    part_no = 0
    for family in sorted(families):
        items = sorted(families[family], key=lambda it: (it["file"], it["addrs"][0]))
        chunks: list[list[str]] = [[]]
        size = 0
        for item in items:
            block = render_item(0, item, with_limit)
            if chunks[-1] and size + len(block.encode("utf-8")) > max_bytes:
                chunks.append([])
                size = 0
            chunks[-1].append(item)
            size += len(block.encode("utf-8"))
        for idx, chunk in enumerate(chunks, 1):
            part_no += 1
            suffix = f"_{chr(ord('a') + idx - 1)}" if len(chunks) > 1 else ""
            safe = re.sub(r"[^A-Za-z0-9]+", "_", family).strip("_") or "inne"
            path = out_dir / f"{part_no:03d}_{safe}{suffix}.md"
            body = [
                f"# Zwrotka AI {zid} — {title}",
                "",
                header_note,
                "",
                f"Rodzina plików: `{family}` · elementów: {len(chunk)}",
                "",
            ]
            for seq, item in enumerate(chunk, 1):
                body.append(render_item(seq, item, with_limit))
            path.write_text("\n".join(body), encoding="utf-8", newline="\n")
            written.append(path)
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tryb", choices=("puste", "ai"), required=True)
    parser.add_argument("--id", required=True, help="identyfikator zwrotki, np. A00, B01, K01")
    parser.add_argument("--tytul", required=True, help="krótki opis zakresu")
    parser.add_argument("--pliki", action="append", default=[], help="wzorzec ścieżki logicznej (fnmatch), można powtarzać")
    parser.add_argument("--out", type=Path, required=True, help="katalog wynikowy")
    parser.add_argument("--localize", type=Path, default=ROOT / "index" / "localize")
    parser.add_argument("--tlumaczenie", type=Path, default=ROOT / "tlumaczenie")
    parser.add_argument("--bazowy", type=Path, help="(tryb ai) magazyn odniesienia — eksportuj tylko różnice")
    parser.add_argument("--max-bajty", type=int, default=1_500_000)
    parser.add_argument("--opis", help="akapit nagłówka zwrotki (np. opis korekty); domyślnie opis trybu")
    parser.add_argument(
        "--tylko-adresy",
        type=Path,
        help="TSV: linie 'ścieżka logiczna :: adres' zawężające eksport (można łączyć z --dopusc-storydata)",
    )
    parser.add_argument(
        "--dopusc-storydata",
        action="store_true",
        help="wyjątek od D-11: obejmij też pliki StoryData/ (tylko na polecenie właściciela)",
    )
    args = parser.parse_args(argv)
    if not ID_RE.match(args.id):
        parser.error("--id musi mieć postać litera + 2–3 cyfry (np. A00, K01)")
    if args.out.exists() and any(args.out.iterdir()):
        parser.error(f"katalog {args.out} nie jest pusty — nie nadpisuję")

    only: dict[str, set[str]] | None = None
    if args.tylko_adresy:
        only = defaultdict(set)
        for raw in args.tylko_adresy.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            logical, _, addr = line.partition("::")
            if not addr.strip():
                parser.error(f"zła linia w {args.tylko_adresy}: {line!r}")
            only[logical.strip()].add(addr.strip())
        if not only:
            parser.error(f"{args.tylko_adresy}: brak adresów")
    store = load_store(args.tlumaczenie)
    with Snapshot.open(args.localize) as snapshot:
        base = load_store(args.bazowy) if args.bazowy else None
        families, stats = collect_items(
            snapshot, store, args.tryb, args.pliki, base, args.dopusc_storydata, only
        )
    if not stats.get("elementy"):
        print("Brak elementów w zadanym zakresie — nic nie zapisano.")
        return 1
    note = (
        "Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie);"
        " nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr"
        " `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`."
        if args.tryb == "puste"
        else "Zwrotka AI z wypełnionymi `PL:` (eksport `--tryb ai`). Import wyłącznie przez"
        " `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`)."
    )
    if args.opis:
        note = args.opis.strip()
    written = write_zwrotka(args.out, args.id, args.tytul, families, args.tryb == "puste", args.max_bajty, note)
    print(
        f"Zapisano {len(written)} plików do {args.out}: elementów {stats['elementy']}, adresów {stats['adresy']}"
        + "".join(f", {k} {v}" for k, v in sorted(stats.items()) if k not in {"elementy", "adresy"})
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
