#!/usr/bin/env python3
"""Build readable E.G.O profiles ("plik E.G.O") for each Sinner.

Joins the game's numeric tables (``StaticData``: ``skill/ego-skill-*`` with
``skillType`` ``EGO_AWAKEN``/``EGO_EROSION``, ``passive/passive-ego``) with
``Localize`` texts (card names and subtitles from ``Egos``, skill texts from
``Skills_Ego``, passives from ``Passive_Ego``, E.G.O voice lines from
``EGOVoiceDig``) into one Markdown file per Sinner, in the layout of the
Identity profile files (``tools/build_profiles.py``):

* ``Zakres i zasady odczytu`` (what the numbers mean, what is not shown);
* a catalog table of the Sinner's E.G.O cards, tagged with the kind of card
  (``Podstawowe`` / ``Wyłączny`` / ``Inscenizacyjne`` — the last one is the
  story-only gear ``Egos-a1c9p3`` that ``build_ego`` used to fold into the
  base card as a bare „Wariant”);
* per card: the risk class (``egoType`` — ``ZAYIN``/``TETH``/``HE``/``WAW``/
  ``ALEPH``) and the card's source (``abName`` — the abnormality it was cut
  from, shown as the card's tag; the starting cards carry the Sinner's name
  there and get no tag) on the line under the title, next to the in-game
  assignment, the subtitle, the Awakening skill with power per Uptie and its
  coin texts, the Erosion skill when the card has one, the swapped skill of a
  card that trades its Awakening for another one (``additionalList``), the
  passives bound to the card (``awakeningPassiveList``, with their awakening
  requirement and the ``flavor`` line when the game ships one), and the card's
  voice lines.

Output: ``czytanki/plik_EGO_<LANG>/`` (Markdown, versioned in Git like the
source texts in ``index/``).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_profiles import (coin_text, event_names, event_titles, merged_levels, number, season_label,
                                  season_titles, signed)
from tools.lcb_text import Texts, one_line, to_markdown
from tools.md_table_align import align_markdown_tables
from tools.localize import Snapshot
from tools.static_data import StaticData


ROOT = Path(__file__).resolve().parent.parent
GAME = "Limbus Company"
# battle_<kind>_<card>_<n>: the card is always the first 5–6 digits, the tail is the
# variant of the line (``battle_awaken_20101_1``, ``battle_overdrive_20701_1-1``).
VOICE_ID = re.compile(r"^battle_([a-z]+?)_(\d{5,6})(?:[-_].*)?$")
VOICE_ORDER = {"awaken": 0, "upgrade": 1, "overdrive": 2, "erosion": 3, "special": 4}
VOICE_LABELS = {
    "awaken": "Aktywacja E.G.O",
    "erosion": "Erozja E.G.O",
    "upgrade": "Wyzwolenie E.G.O",
    "overdrive": "E.G.O w szale",
    "special": "Aktywacja E.G.O",
}
REQUIRE_LABELS = {
    "CheckAwakenLevel2": "przebudzenie E.G.O na poziomie 2",
    "CheckAwakenLevel3": "przebudzenie E.G.O na poziomie 3",
    "CheckAwakenLevel4": "przebudzenie E.G.O na poziomie 4",
    "CheckAwakenLevelBetween_2_4": "przebudzenie E.G.O na poziomie 2–4",
    "CheckErosionLevel1": "erozja E.G.O na poziomie 1",
}


def require_text(code: str) -> str:
    return REQUIRE_LABELS.get(code, code)


class Library:
    def __init__(self, static: StaticData, texts: Texts) -> None:
        self.static, self.texts = static, texts
        self.cards = {row["id"]: row for row in texts.by_id("Egos").values() if "id" in row}
        self.skill_texts = texts.by_id("Skills_Ego")
        self.passive_texts = texts.by_id("Passive_Ego")
        ego_ids = {str(k) for k in self.skill_texts}
        self.skills = {row["id"]: row for row in static.rows("skill") if str(row.get("id")) in ego_ids}
        # przydział sezonowy karty (E-121): tabela StaticData ``ego`` (pola season, additionalAttachment)
        self.ego_rows = {row["id"]: row for row in static.rows("ego") if "id" in row}
        # story-only twins (Egos-a1c9p3) of the Awakening skills, see staged_skills()
        self.staged: dict[int, int] = self.staged_skills()
        self.season_titles = season_titles(texts)
        self.events = event_names("ego")
        self.event_labels = event_titles(texts, lang=texts.lang)
        self.characters = texts.by_id("Characters")
        # źródło karty — tag przy typie karty (E-131): pole ``abName`` skillów E.G.O
        # (w grze nazwa anomalii, z której karta powstała: „Spalona Dziewczynka”).
        # Karty podstawowe mają tu nazwę Grzesznika — to nie jest tag (patrz card()).
        self.card_abnormality: dict[int, str] = {}
        for key in sorted((k for k in self.skill_texts if str(k).isdigit()), key=int):
            card = int(key) // 100
            if card in self.card_abnormality:
                continue
            for level in self.skill_texts[key].get("levelList") or []:
                source = one_line(to_markdown(level.get("abName")))
                if source:
                    self.card_abnormality[card] = source
                    break
        self.sins = {k: one_line(to_markdown(v.get("name"))) for k, v in texts.by_id("AttributeText").items()}
        self.ui = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("BattleUIText").items()}
        # E.G.O voice lines: EGOVoiceDig/Voice_EGO_<Name>_<char>.json, one row per card
        # and situation, keyed by ``battle_<kind>_<card>_<n>`` (E-127). The number after
        # the card is the variant of the line, not the card (an earlier parse took it for
        # the card id and lost every line but the „…_1” ones).
        self.voices: dict[int, list[tuple[int, str, dict]]] = {}
        self.voice_extra: dict[int, list[dict]] = {}
        for logical in texts.names():
            match = re.match(r"(?:[A-Z]{2}_)?EGOVoiceDig/Voice_EGO_(\w+)_(\d+)\.json$", logical)
            if not match:
                continue
            character = int(match[2])
            for row in texts.table(logical):
                parsed = VOICE_ID.match(str(row.get("id", "")))
                if not parsed:
                    if character > 12:  # 999: enemy/anomaly lines without a card id
                        self.voice_extra.setdefault(character, []).append(row)
                    continue
                kind, card = parsed[1], int(parsed[2])
                if character > 12:
                    # 998 = table shared with cutscenes: the lines of the story-only cards
                    # live there, and the owning Sinner is the one encoded in the card id.
                    owner = int(str(card)[1:3]) if len(str(card)) in (5, 6) else 0
                    if not 1 <= owner <= 12:
                        continue
                else:
                    owner = character
                self.voices.setdefault(owner, []).append((self.display_card(card), kind, row))
        for group in self.voices.values():
            group.sort(key=lambda item: (item[0], VOICE_ORDER.get(item[1], 9), str(item[2].get("id", ""))))

    def kw(self, text: object) -> str:
        return to_markdown(text, self.texts.keywords)

    def sin(self, key: object) -> str:
        return self.sins.get(str(key), str(key).title() if key else "—")

    def attack(self, key: object) -> str:
        return self.ui.get(str(key), "") or str(key).title()

    def card_ids(self, character: int) -> list[int]:
        """E.G.O card ids of one Sinner; ``20101`` → digits ``20|01|01`` → Sinner 1, ``21201`` → Sinner 12.

        Only the 5-digit cards of ``Egos`` (the gear a player owns) are catalogued; the
        6-digit story-only cards of ``Egos-a1c9p3`` („이상 연출 전용 EGO 장비”) are not a
        second card of the Sinner — their staged skill is shown under the base card (E-126).
        """
        ids = []
        for card_id in self.cards:
            digits = str(card_id)
            if len(digits) == 5 and digits.startswith("2") and int(digits[1:3]) == character:
                ids.append(card_id)
        return sorted(ids)

    def staged_skills(self) -> dict[int, int]:
        """``{skill id: story-only card id}`` — the staged version of an Awakening skill.

        The five story-only cards of ``Egos-a1c9p3`` (``201011``…) point their
        ``awakeningSkillId`` at the ``…12`` skill of the base card (``201011`` → ``2010112``);
        the skill exists in battle data, but the game only plays it in cutscenes.
        """
        out: dict[int, int] = {}
        for card_id in self.cards:
            if len(str(card_id)) != 6:
                continue
            skill_id = (self.ego_rows.get(card_id, {}) or {}).get("awakeningSkillId")
            if skill_id:
                out[int(skill_id)] = card_id
        return out

    def swapped_skills(self, card_id: int) -> dict[int, str]:
        """``{skill id: reason}`` of a skill the card swaps in for another one.

        ``additionalList`` is how the game stores the alternative Awakening skill of
        cards 21209/20211/20608 (e.g. Faust: „구멍” → „부셰”), so a ``…12`` skill listed
        there is a second *combat* skill, not a data variant. ``customEgoSkillExchanger``
        exists on a few more cards without an ``additionalList`` and adds nothing.
        """
        out: dict[int, str] = {}
        for level in (self.ego_rows.get(card_id, {}) or {}).get("additionalList") or []:
            for entry in level.get("additionalList") or []:
                skill_id = entry.get("awakeningSkillId")
                if skill_id:
                    out[int(skill_id)] = "wymiana"
                other = entry.get("corrosionSkillId")
                if other and int(other) != (self.ego_rows[card_id] or {}).get("corrosionSkillId"):
                    out[int(other)] = "wymiana"
        return out

    def section_label(self, card_id: int, skill_id: int, swapped: dict[int, str] | None = None) -> str:
        """Heading of one skill section; suffixes are ``11`` Awakening, ``21`` Erosion, ``12`` another Awakening.

        The ``…12`` skill is read together with the card, not the suffix alone: a card that
        swaps its Awakening through ``additionalList`` gains a second combat skill
        („Wymiana umiejętności”), while the remaining ``…12`` skills belong to the story-only
        cards of ``Egos-a1c9p3`` and are a staged version („Wariant inscenizacyjny”).
        """
        suffix = str(skill_id)[-2:]
        if suffix == "21":
            return "Erozja"
        if suffix == "12":
            return "Wymiana umiejętności" if (swapped or {}).get(skill_id) else "Wariant inscenizacyjny"
        return "Przebudzenie"

    def ego_section(self, skill_id: int, label: str, out: list[str]) -> None:
        data = self.skills.get(skill_id, {})
        texts = self.skill_texts.get(str(skill_id), {})
        levels = texts.get("levelList", []) or []
        name = one_line(to_markdown(levels[0].get("name"))) if levels else str(skill_id)
        out += [f"#### {label}: {name}", ""]
        staged = self.staged.get(skill_id)
        if staged:
            staged_name = one_line(to_markdown(self.cards[staged].get("name")))
            out += [f"*Wersja inscenizacyjna z karty „{staged_name}” — sprzęt wyłącznie do scen, "
                    f"ta sama Pasywka.*", ""]
        rows = merged_levels(data.get("skillData", []) or [])
        if rows:
            out += ["| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |",
                    "|---:|---|---|---:|---:|---:|---:|---:|"]
            previous = None
            for level, state in rows:
                cells = (self.sin(state.get("attributeType")), self.attack(state.get("atkType")),
                         number(state.get("defaultValue", "—")), coin_text(state.get("coinList", [])),
                         str(len(state.get("coinList", []) or [])), signed(state.get("skillLevelCorrection")),
                         str(state.get("targetNum", "—")))
                if cells != previous:
                    out.append(f"| {level} | " + " | ".join(cells) + " |")
                previous = cells
            out.append("")
        for level in levels:
            lines = []
            desc = self.kw(level.get("desc"))
            if desc:
                lines.append(desc.replace("\n", "  \n"))
            for i, coin in enumerate(level.get("coinlist", []) or [], 1):
                for cd in coin.get("coindescs", []) or []:
                    text = self.kw(cd.get("desc"))
                    if text:
                        lines.append(f"Moneta {i}: {text}".replace("\n", "  \n"))
            if lines:
                prefix = f"*Od ulepszenia {level.get('level')}:* " if len(levels) > 1 else ""
                out += [prefix + "  \n".join(lines), ""]

    def passive_list(self, card_id: int) -> list[dict]:
        """Passive rows of a card, in the order of ``awakeningPassiveList``.

        ``Passive_Ego`` keys passives by their 7-digit id (``2010111``), never by the
        5-digit card id — the card links to them through ``awakeningPassiveList`` (E-126).
        """
        row = self.ego_rows.get(card_id, {}) or {}
        out: list[dict] = []
        for passive_id in row.get("awakeningPassiveList") or []:
            passive = self.passive_texts.get(str(passive_id))
            if passive and (passive.get("desc") or "").strip():
                out.append(passive)
        if out:
            return out
        # Story-only cards carry the id of their skill in awakeningPassiveList as well,
        # so the fallback keeps the passive of the story skill visible.
        for passive_id in (row.get("awakeningPassiveList") or []):
            passive = self.passive_texts.get(str(passive_id))
            if passive:
                return [passive]
        return []

    def card(self, card_id: int, out: list[str]) -> None:
        card = self.cards[card_id]
        name = one_line(to_markdown(card.get("name"))) or str(card_id)
        subtitle = one_line(to_markdown(card.get("desc")))
        row = self.ego_rows.get(card_id) or {}
        assignment = (season_label(row, self.season_titles, self.events, self.event_labels)
                      if card_id in self.ego_rows else "—")
        # typ karty = klasa zagrożenia E.G.O (E-130): wartość ``egoType`` z tabeli
        # ``StaticData`` ``ego``, dokładnie zapisana w grze (ZAYIN/TETH/HE/WAW/ALEPH)
        kind = row.get("egoType") or "—"
        # tag = źródło karty (E-131), tuż przy typie; karty podstawowe mają
        # w ``abName`` nazwę Grzesznika — to nie jest tag, więc pomijamy
        sinner = one_line(to_markdown(self.characters.get(str(self.character), {}).get("name")))
        source = self.card_abnormality.get(card_id, "")
        source = "" if not source or source == sinner else source
        line = f"{kind} · {source} · {assignment}" if source else f"{kind} · {assignment}"
        out += [f"### {name}", line, ""]
        if subtitle:
            out += [f"*{subtitle}*", ""]
        self.voice_block(card_id, out)
        # A skill belongs to a card when its id is the card id times 100 plus a suffix
        # (``20101`` → ``2010111``); prefix matching would also pull the skills of the
        # story-only card ``201011`` into the playable ``20101``.
        skill_ids = sorted(sid for sid in self.skills if sid // 100 == card_id)
        swapped = self.swapped_skills(card_id)
        for sid in skill_ids:
            self.ego_section(sid, self.section_label(card_id, sid, swapped), out)
            if sid in swapped:
                requires = [require_text(code) for code in self.skills.get(sid, {}).get("requireIDList", []) or []]
                if requires:
                    out += [f"*Wymagania: {'; '.join(requires)}*", ""]
        first = skill_ids[0] if skill_ids else None
        requires = [require_text(code) for code in self.skills.get(first, {}).get("requireIDList", []) or []] if first else []
        passives = self.passive_list(card_id)
        for index, passive in enumerate(passives):
            title = one_line(to_markdown(passive.get("name"))) or str(passive.get("id"))
            # Some cards bind two rows with the same name: the base passive and its extended
            # (Uptie/level) version — the second one carries the ``summary`` line.
            if len(passives) > 1 and (passive.get("summary") or "").strip():
                title += " (wersja rozszerzona)"
            out += [f"#### Pasywka: {title}", ""]
            if requires:
                out += [f"*Wymagania: {'; '.join(requires)}*", ""]
            summary = one_line(self.kw(passive.get("summary") or ""))
            if summary and len(passives) > 1:
                out += [f"*Skrót: {summary}*", ""]
            out += [self.kw(passive.get("desc")).replace("\n", "  \n"), ""]
            flavor = self.kw(passive.get("flavor") or "")
            if flavor:
                out += [f"*{flavor.replace(chr(10), ' ')}*", ""]

    def display_card(self, card_id: int) -> int:
        """Card a voice line shows under: a story-only card (``201011``) belongs to its base card."""
        if len(str(card_id)) == 6:
            base = card_id // 10
            if len(str(base)) == 5:
                return base
        return card_id

    def voice_block(self, card_id: int, out: list[str]) -> None:
        """Battle lines of the card, right under its name (E-127).

        The game ships a line per card *and* situation (``battle_awaken_<card>_1``,
        ``battle_erosion_<card>_1``, older cards also ``battle_upgrade_``/``overdrive_``),
        so the lines belong to the card and not to the end of the file.
        """
        lines = [(kind, row) for card, kind, row in self.voices.get(self.character, []) if card == card_id]
        if not lines:
            return
        seen: set[tuple[str, str]] = set()
        out += ["*Kwestie bojowe tej karty:*", ""]
        for kind, row in lines:
            dlg = to_markdown(row.get("dlg")).replace("\n", " ")
            if not dlg or (kind, dlg) in seen:
                continue  # the game repeats one line under two ids („…_1”, „…_1-1”)
            seen.add((kind, dlg))
            label = VOICE_LABELS.get(kind) or one_line(to_markdown(row.get("desc"))) or "E.G.O"
            out.append(f"- **{label}:** {dlg}")
        out.append("")

    def extra_voice_section(self, character: int, out: list[str]) -> None:
        """Lines of the enemy/anomaly table (999) that carry no card id — kept, not dropped."""
        lines = self.voice_extra.get(character, [])
        if not lines:
            return
        out += ["## Kwestie E.G.O bez przypisania do karty", ""]
        for line in sorted(lines, key=lambda row: str(row.get("id", ""))):
            dlg = to_markdown(line.get("dlg")).replace("\n", " ")
            if dlg:
                out.append(f"- **{one_line(to_markdown(line.get('desc'))) or '—'}:** {dlg}")
        out.append("")

    def sinner_file(self, character: int, lang: str) -> tuple[str, str]:
        self.character = character
        name = one_line(to_markdown(self.characters.get(str(character), {}).get("name"))) or f"Grzesznik {character}"
        ids = self.card_ids(character)
        out = [f"# {GAME} — {name}: E.G.O", "",
               "*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*", "",
               "## Zakres i zasady odczytu", "",
               f"- Teksty w wersji `{lang}`"
               + ("; wpisy bez przekładu pozostają w oryginale (angielskim)" if lang == "pl" else "")
               + "; liczby z `StaticData` (wartości bazowe, bez bonusów Klas Mirroringu).",
               "- **Przebudzenie** = zwykłe użycie karty E.G.O, **Erozja** = forma po przekroczeniu progu SP "
               "(jeżeli karta ją ma).",
               "- **Przeciążenie E.G.O** (Przeciążenie Stabilne/Niestabilne) nie ma własnych statystyk: "
               "gra uruchamia wtedy umiejętność Erozji za 1,5× zasobów — liczby bierz z sekcji **Erozja**.",
               "- **Wariant inscenizacyjny** = wersja umiejętności z kart wyłącznie do scen "
               "(„… 연출 전용 EGO 장비”, tabela `Egos-a1c9p3`), **Wymiana umiejętności** = druga umiejętność "
               "bojowa karty, którą gra podmienia za Przebudzenie (pole `additionalList` w danych).",
               "- **Ulepszenie** = Uptie E.G.O (1/3/4); tabela pokazuje tylko wiersze, w których coś się zmienia.",
               "- **Wiersz pod tytułem** = typ karty (klasa zagrożenia E.G.O: `ZAYIN`, `TETH`, `HE`, "
               "`WAW`, `ALEPH`, zapis grą), jej tag — źródło (nazwa anomalii z `abName`; karty "
               "podstawowe bez tagu) i przydział w grze, po angielsku jak w grze: `Standard`, "
               "`Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N`.",
               "- **Kwestie bojowe** pod nazwą karty = linie E.G.O tej karty z tabel "
               "`EGOVoiceDig`, wypowiadane przez Grzesznika w walce: **Aktywacja** przy zwykłym "
               "użyciu, **Erozja** po przekroczeniu progu SP, **Wyzwolenie** na wyższych Uptie, "
               "**E.G.O w szale** przy Przeciążeniu Niestabilnym. Karta bez linii nie ma tego bloku.",
               "- **Odporności/progi** karty nie są tu pokazywane — karta E.G.O dzieli statystyki z Identity.",
               "- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.", ""]
        if ids:
            out += ["## Katalog E.G.O", "",
                    "| Karta | Podtytuł |", "|---|---|"]
            for card_id in ids:
                card = self.cards[card_id]
                title = one_line(to_markdown(card.get("name"))) or str(card_id)
                subtitle = one_line(to_markdown(card.get("desc"))) or "—"
                out.append(f"| {title} | {subtitle} |")
            out += ["", "## Karty", ""]
            for card_id in ids:
                self.card(card_id, out)
        self.extra_voice_section(character, out)
        text = "\n".join(out).rstrip() + "\n"
        # Gra dopisuje adnotacje po tokenach („[Motyl](Żyjącego)”); łamiemy
        # sąsiedztwo „](”, by markdown nie czytał tego jako linku.
        return name, text.replace("](", "] (")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("static_data", type=Path, nargs="?", default=ROOT / "index" / "static-data",
                        help="static-data tables (default: index/static-data)")
    parser.add_argument("snapshot", type=Path, nargs="?", default=ROOT / "index" / "localize",
                        help="Localize: index/localize (default), a collector ZIP or a directory with <lang>/")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--out", type=Path, help="default: czytanki/plik_EGO_<LANG>")
    parser.add_argument("--only", action="append", type=int, help="character id(s), e.g. 1 = Yi Sang")
    args = parser.parse_args(argv)
    static = StaticData(args.static_data)
    args.out = args.out or ROOT / "czytanki" / f"plik_EGO_{args.lang.upper()}"
    args.out.mkdir(parents=True, exist_ok=True)
    with Snapshot.open(args.snapshot) as snapshot:
        library = Library(static, Texts(snapshot, args.lang))
        # Every Sinner gets a file, also one whose E.G.O table carries no voice lines.
        characters = sorted({int(str(card_id)[1:3]) for card_id in library.cards}
                            | {character for character in library.voices if 1 <= character <= 12})
        written = 0
        for character in characters:
            if args.only and character not in args.only:
                continue
            name, text = library.sinner_file(character, args.lang)
            ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
            file_name = f"ego_{character:02d}_{re.sub(r'[^A-Za-z0-9]+', '_', ascii_name).strip('_')}_{args.lang.upper()}.md"
            (args.out / file_name).write_text(align_markdown_tables(text), encoding="utf-8")
            written += 1
    print(f"zapisano {written} plików do {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
