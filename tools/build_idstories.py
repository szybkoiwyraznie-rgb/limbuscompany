#!/usr/bin/env python3
"""Build readable Identity Stories ("Historie Grzeszników" / ID Stories).

One Markdown file per Sinner joining every Identity story scene from
``StoryData/`` (stems ``P<1..12><NN>[<letter>]``, order from
``wiedza/indeks_fabuly.json`` -> ``identity``) with localized story titles
(``StoryTheaterPersonality``). Dialogue is rendered with the same engine as
the Canto Czytanki (``tools/build_reading.py``): ``**Speaker:** line``, scene
place headings, narration as plain paragraphs.

Output: ``czytanki/historie_ID_<LANG>/`` (``00_spis_<LANG>.md`` + one file per
Sinner). Stories without a translation keep their English original in ``pl``
(the ``Lang/Polski`` snapshot falls back per entry; the spis reports counts).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_reading import GAME, LANG_NAMES, render_scene, slug
from tools.lcb_text import Texts, one_line, to_markdown
from tools.localize import Snapshot

ROOT = Path(__file__).resolve().parent.parent
SINNERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("snapshot", type=Path, nargs="?", default=ROOT / "index" / "localize",
                        help="Localize: index/localize (default) or a directory with <lang>/")
    parser.add_argument("--index", type=Path, default=ROOT / "wiedza" / "indeks_fabuly.json")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--out", type=Path, help="default: czytanki/historie_ID_<LANG>")
    args = parser.parse_args(argv)
    index = json.loads(args.index.read_text(encoding="utf-8"))
    args.out = args.out or ROOT / "czytanki" / f"historie_ID_{args.lang.upper()}"
    args.out.mkdir(parents=True, exist_ok=True)

    by_character: dict[int, list[dict]] = {c: [] for c in SINNERS}
    for row in index["identity"]:
        character = row.get("postac")
        if character in by_character and row.get("pliki"):
            by_character[character].append(row)
    for rows in by_character.values():
        rows.sort(key=lambda r: r["identity"])

    toc = [f"# {GAME} — Czytanki: Historie Grzeszników (ID Stories)", "",
           f"Wersja językowa: {args.lang}. Kolejność i przypisanie scen: `indeks_fabuly.json` (sekcja `identity`).",
           "Format dialogów jak w Czytance fabuły (Cantos).", "",
           "| # | Grzesznik | Historie | Kwestie | EN bez przekładu | Plik |",
           "|---:|---|---:|---:|---:|---|"]
    with Snapshot.open(args.snapshot) as snapshot:
        texts = Texts(snapshot, args.lang)
        en_texts = Texts(snapshot, "en") if args.lang == "pl" and "en" in snapshot.languages else None
        naming = Texts(snapshot, "en") if args.lang != "en" and "en" in snapshot.languages else texts
        story_titles = texts.by_id("StoryTheaterPersonality")
        en_story_titles = en_texts.by_id("StoryTheaterPersonality") if en_texts else {}
        char_names = {str(c): one_line(to_markdown(row.get("name")))
                      for c, row in texts.by_id("Characters").items()}
        en_char_names = {str(c): one_line(to_markdown(row.get("name")))
                         for c, row in (en_texts or texts).by_id("Characters").items()}
        built = 0
        for number, character in enumerate(SINNERS, start=1):
            rows = by_character[character]
            if not rows:
                continue
            name = char_names.get(str(character)) or en_char_names.get(str(character)) or f"Grzesznik {character}"
            en_name = en_char_names.get(str(character)) or name
            out = [f"# {GAME} — {name}: Historie Tożsamości (ID Stories)", ""]
            note = (f"> **Uwaga dla czytelnika:** teksty w wersji {LANG_NAMES.get(args.lang, args.lang)}; "
                    "sceny Historii Tożsamości z `StoryData/` (Teatr Opowieści), kolejność wg numeru Identity.")
            if en_texts is not None:
                note += " Historie bez przekładu pozostają w oryginale (angielskim)."
            out += [note, ""]
            catalog = ["## Spis historii", "",
                       "| Identity | Tytuł historii | Wersja |", "|---|---|---|"]
            stats = {"kwestie": 0, "sceny": 0, "en": 0}
            for row in rows:
                pid = row["identity"]
                ident_title = one_line(to_markdown(texts.by_id("Personalities").get(str(pid), {}).get("title"))) or str(pid)
                for stem in row["pliki"]:
                    lines = texts.story(stem)
                    if lines is None:
                        continue
                    title_row = story_titles.get(stem) or {}
                    story_title = one_line(to_markdown(title_row.get("content"))) or stem
                    ident_title_shown = ident_title if ident_title.lower() not in story_title.lower() else None
                    heading = f"## {story_title}" + (f" — {ident_title_shown}" if ident_title_shown else "")
                    fallback = False
                    if en_texts is not None:
                        en_lines = en_texts.story(stem)
                        fallback = en_lines is not None and lines == en_lines
                    if fallback:
                        stats["en"] += 1
                        catalog.append(f"| {pid} | {story_title} | EN (fallback) |")
                    else:
                        catalog.append(f"| {pid} | {story_title} | {args.lang.upper()} |")
                    if out and out[-1] != "":
                        out.append("")
                    out += [heading, ""]
                    place_state: dict = {}
                    stats["kwestie"] += render_scene(lines, texts, out, place_state)
                    stats["sceny"] += 1
            out += ["", "---", "", *catalog, ""]
            file_name = f"{number:02d}_{slug(en_name)}_{args.lang.upper()}.md"
            (args.out / file_name).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
            built += 1
            toc.append(f"| {number} | {name} | {stats['sceny']} | {stats['kwestie']} | {stats['en']} | "
                       f"[{file_name}]({file_name}) |")
    (args.out / f"00_spis_{args.lang.upper()}.md").write_text("\n".join(toc) + "\n", encoding="utf-8")
    print(f"zapisano {built} plików Grzeszników do {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
