#!/usr/bin/env python3
"""Build readable Identity profiles ("plik ID") for each Sinner.

Joins the game's numeric tables (``StaticData``: Identity stats, skills,
passives) with ``Localize`` texts (names, skill and passive descriptions,
keyword names, the Sinner's file from ``IntroduceCharacter``, Identity voice
lines) into one Markdown file per Sinner, in the layout of the SRW profile
files:

* ``Zakres i zasady odczytu`` (what the numbers mean, what is not shown);
* a catalog table of the Sinner's Identities;
* per Identity: a parameter table (rarity, season, HP, speed per Uptie,
  defense level, resistances, Stagger thresholds, keywords), skills with power
  per Uptie and their texts, passives with requirements, voice lines.

Output: ``czytanki/plik_ID_<LANG>/`` (Markdown, versioned in Git like the
source texts in ``index/``).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys
import unicodedata

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.lcb_text import Texts, one_line, to_markdown
from tools.localize import Snapshot
from tools.md_table_align import align_markdown_tables
from tools.static_data import StaticData


ROOT = Path(__file__).resolve().parent.parent
GAME = "Limbus Company"
RANK = {1: "0", 2: "00", 3: "000"}
# (threshold, ResistText id, EN fallback) — labels come from the game's ResistText in the reading language
RESIST = [(2.0, "resist_weak", "Fatal"), (1.5, "resist_vulnerable", "Weak"), (1.0, "resist_normal", "Normal"),
          (0.5, "resist_endure", "Endured"), (0.25, "resist_resist", "Ineff."), (0.0, "resist_immune", "Immune")]
DEFENSE = {"GUARD": "obrona: blok", "EVADE": "obrona: unik", "COUNTER": "obrona: kontra"}
ATTACK_UI = {"SLASH": "slash", "PENETRATE": "penetrate", "HIT": "hit"}
ATTACK_FALLBACK = {"SLASH": "Slash", "PENETRATE": "Pierce", "HIT": "Blunt"}


def number(value: object) -> str:
    if isinstance(value, float):
        return f"{value:g}".replace(".", ",")
    return str(value)


def signed(value: object) -> str:
    if not isinstance(value, (int, float)):
        return "—"
    return ("+" if value >= 0 else "−") + number(abs(value))


def season(value: object) -> str:
    """Season number; ids above 1000 are events (e.g. 9104 = the Intervallo II event)."""
    if isinstance(value, int) and value >= 1000:
        return f"wydarzenie {value}"
    return "—" if value is None else str(value)


ROMAN = ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))


def roman(value: int) -> str:
    out = ""
    for amount, digits in ROMAN:
        while value >= amount:
            out, value = out + digits, value - amount
    return out


def season_titles(texts: Texts) -> dict[str, str]:
    """``SeasonTitle`` ids → names, always from the English table (the game shows them in English)."""
    source = Texts(texts.snapshot, "en") if "en" in texts.snapshot.files else texts
    return {k: one_line(to_markdown(v.get("content"))) for k, v in source.by_id("SeasonTitle", exact=False).items()}


EVENTS_FILE = ROOT / "wiedza" / "wydarzenia_event.json"


# Words kept lowercase inside a title (Polish and English function words), like on the
# game's Limbus Pass banners: ``Murder on the WARP Express``, ``Poświęcić Ciało, by …``.
TITLE_MINOR = {
    "a", "aby", "and", "an", "as", "at", "by", "but", "dla", "do", "for", "from", "i",
    "in", "into", "ku", "na", "nad", "o", "od", "of", "on", "onto", "or", "oraz", "per",
    "po", "pod", "przez", "przy", "the", "to", "u", "via", "w", "we", "with", "z", "za", "ze",
}


# token → (interpunkcja na początku, słowo, interpunkcja na końcu); ``„Nocne”`` → ``„`` + ``Nocne`` + ``”``
TOKEN = re.compile(r"^(\W*)(.*?)(\W*)$", re.S)


def split_token(token: str) -> tuple[str, str, str]:
    """Rozdziela token na interpunkcję wiodącą, słowo i interpunkcję końcową.

    Cudzysłowy, nawiasy i wielokropki zostają nietknięte i na swoim miejscu —
    bez tego zmiana wielkości litery gubiła znak i dublowała ostatnią literę
    (``„Nocne`` → ``Nocnee``; E-134, E-135).
    """
    match = TOKEN.match(token)
    return match.groups() if match else ("", token, "")


def title_case(text: str) -> str:
    """Zapis tytułowy nazwy: każde słowo z wielkiej litery, spójniki i przyimki małą (E-129).

    Only the first letter of a word changes; the rest stays as written, so caps inside
    a name survive (``LCB``, ``WARP``) and dotted abbreviations are untouched (``S.E.A.``).
    Otaczająca interpunkcja (``„…”, (…), "…"``) zostaje bez zmian (E-135).
    """
    def word(token: str) -> str:
        lead, core, tail = split_token(token)
        if not core:
            return token
        parts = re.split(r"([-–—/])", core)  # ``Check-Up``, ``Miracle/District``
        parts = [part if part in "-–—/" else (part[:1].upper() + part[1:] if part else part) for part in parts]
        return lead + "".join(parts) + tail

    tokens = text.split(" ")
    out = []
    for index, token in enumerate(tokens):
        bare = re.sub(r"[^\w]+", "", token).lower()
        lead, core, tail = split_token(token)
        if index and bare in TITLE_MINOR and core:
            # keep the punctuation, lower only the first letter of the word
            out.append(lead + core[:1].lower() + core[1:] + tail)
        else:
            out.append(word(token))
    return " ".join(out)


def event_titles(texts: Texts, path: Path = EVENTS_FILE, lang: str | None = None) -> dict[str, str]:
    """Event name (as in ``wiedza/wydarzenia_event.json``) → its title in the reading language.

    The event names in the repository table are the English chapter titles of
    ``StageChapterText`` (E-122) — the same events have the Translator's own titles in
    the Polish package (``S.E.A`` → ``M.O.R.Z.E.``, ``Timekilling Time`` → ``Czas
    zabijania czasu``). The English table gives the chapter id, the reading language
    gives the title, so the event bracket follows the Translator (E-128). A title
    missing from the reading language stays English, like the rest of the fallback.
    ``BokGak`` (a rerun) shares the chapter of the original, so both editions read
    the same — like the chapter list of the game. An event without a chapter (a login
    event) may carry ``nazwa_pl`` in the table, used for the Polish build.
    """
    catalog = event_catalog(path)
    if not catalog:
        return {}
    lang = lang or texts.lang
    source = Texts(texts.snapshot, "en") if "en" in texts.snapshot.files else texts
    fold = lambda value: re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKD", value or "").lower())
    chapters = {fold(one_line(to_markdown(row.get("chaptertitle")))): str(row.get("id"))
                for row in source.by_id("StageChapterText").values() if row.get("chaptertitle")}
    local = {str(row.get("id")): one_line(to_markdown(row.get("chaptertitle")))
             for row in texts.by_id("StageChapterText").values() if row.get("chaptertitle")}
    labels = {}
    for name, entry in catalog.items():
        chapter = chapters.get(fold(re.sub(r"\s*BokGak$", "", name)))
        if chapter and local.get(chapter):
            labels[name] = title_case(local[chapter])
        elif entry.get("nazwa_pl") and lang == "pl":
            labels[name] = title_case(entry["nazwa_pl"])
    return labels


def event_catalog(path: Path = EVENTS_FILE) -> dict[str, dict]:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8")).get("wydarzenia") or {}


def event_names(kind: str, path: Path = EVENTS_FILE) -> dict[int, str]:
    """Event of each ``[Event]`` Identity (``kind="identity"``) or E.G.O (``"ego"``), E-122.

    The game data only flag such units (``additionalAttachment: EVENT``); the event itself comes
    from the official notices, recorded in ``wiedza/wydarzenia_event.json``.
    """
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {int(k): v for k, v in (data.get(kind) or {}).items()}


def season_label(row: dict, titles: dict[str, str], events: dict[int, str] | None = None,
                 event_labels: dict[str, str] | None = None) -> str:
    """In-game assignment of an Identity/E.G.O (E-121), e.g. ``Season 3: Bon Voyage [Event]``.

    ``season`` 0 = Standard (also when the field is missing: the client reads it as 0),
    1–899 = Season N (``additionalAttachment: EVENT`` → ``[<event name>]`` from ``events``,
    ``[Event]`` when the event is not known — E-122; the name is replaced by the chapter
    title of the reading language — E-128), 8000 = collaboration,
    9101–9199 = Walpurgisnacht N (Roman numeral). Names come from ``SeasonTitle``; titles written
    in capitals are shown in title case, as on the game's Limbus Pass banners.
    """
    value = row.get("season") or 0
    if not isinstance(value, int):
        return str(value)
    if value == 0:
        return "Standard"
    if 9100 < value < 9200:
        return f"Walpurgisnacht - {roman(value - 9100)}"
    if value == 8000:
        name = titles.get("season_8000_collaboration", "Collaboration - Limited")
        return name.title() if name.isupper() else name
    name = titles.get(f"season_title_{value}", "")
    if name.isupper():
        name = name.title()
    label = f"Season {value}: {name}" if name else f"Season {value}"
    if row.get("additionalAttachment") != "EVENT":
        return label
    name = (events or {}).get(row.get("id"), "Event")
    return f"{label} [{(event_labels or {}).get(name) or name}]"


def resist_name(value: float, names: dict[str, str] | None = None) -> str:
    return next(((names or {}).get(key) or name for threshold, key, name in RESIST if value >= threshold), "?")


def resist_label(value: object, names: dict[str, str] | None = None) -> str:
    if not isinstance(value, (int, float)):
        return "—"
    return f"×{number(float(value))} ({resist_name(value, names)})"


def merged_levels(entries: list[dict], key: str = "gaksungLevel") -> list[tuple[int, dict]]:
    """Cumulative per-level data: later entries override only the fields they list."""
    state: dict = {}
    out = []
    for entry in sorted(entries, key=lambda e: e.get(key, 0)):
        state = {**state, **{k: v for k, v in entry.items() if k != key}}
        out.append((entry.get(key, 0), dict(state)))
    return out


def coin_text(coins: list[dict]) -> str:
    if not coins:
        return "—"
    parts = []
    for coin in coins:
        op, scale = coin.get("operatorType", "ADD"), coin.get("scale")
        parts.append({"ADD": signed(scale), "SUB": signed(-scale) if isinstance(scale, (int, float)) else "—"}
                     .get(op, f"{op} {number(scale)}"))
    return parts[0] if len(set(parts)) == 1 else " / ".join(parts)


class Library:
    def __init__(self, static: StaticData, texts: Texts) -> None:
        self.static, self.texts = static, texts
        self.personalities = {row["id"]: row for row in static.rows("personality") if "id" in row}
        self.skills = {row["id"]: row for row in static.rows("skill") if "id" in row}
        self.passive_sets = {row.get("personalityID"): row for row in static.rows("personality-passive")}
        self.passive_rules = {row["id"]: row for row in static.rows("passive") if "id" in row}
        self.names = texts.by_id("Personalities")
        self.skill_texts = texts.by_id("Skills")
        self.passive_texts = texts.by_id("Passives")
        self.characters = texts.by_id("Characters")
        self.intro = {one_line(to_markdown(r.get("name"))): r for r in texts.table("IntroduceCharacter.json")}
        self.sins = {k: one_line(to_markdown(v.get("name"))) for k, v in texts.by_id("AttributeText").items()}
        self.ui = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("BattleUIText").items()}
        self.resists = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("ResistText").items()}
        self.season_titles = season_titles(texts)
        self.events = event_names("identity")
        self.event_labels = event_titles(texts, lang=texts.lang)
        # przynależność: kod ``associationList`` → nazwa z ``UnitKeyword_<KOD>`` (E-101)
        self.associations = {k: one_line(to_markdown(v.get("content"))) for k, v in texts.by_id("UnitKeyword").items()}
        self.voices: dict[int, list[dict]] = {}
        for logical in texts.names():
            path = PurePosixPath(logical)
            if path.parts[0] == "PersonalityVoiceDlg":
                match = re.search(r"_(\d{5})$", path.stem)
                if match:
                    self.voices.setdefault(int(match[1]), []).extend(texts.table(logical))

    def kw(self, text: object) -> str:
        return to_markdown(text, self.texts.keywords)

    def season(self, row: dict) -> str:
        return season_label(row, self.season_titles, self.events, self.event_labels)

    def sin(self, key: object) -> str:
        return self.sins.get(str(key), str(key).title() if key else "—")

    def attack(self, key: object) -> str:
        return self.ui.get(ATTACK_UI.get(str(key), ""), "") or ATTACK_FALLBACK.get(str(key), str(key).title())

    def association(self, code: object) -> str:
        """Kod przynależności → nazwa z ``UnitKeyword``; bez wpisu: ``X_CORP`` → „X Corp.” (forma Tłumacza)."""
        name = self.associations.get(f"UnitKeyword_{code}")
        if name:
            return name
        match = re.fullmatch(r"([A-Z])_CORP", str(code))
        if match:
            return f"{match[1]} Corp."
        return str(code).replace("_", " ").title()

    def tags(self, row: dict) -> str:
        """Tagi Tożsamości jak w grze: ``unitKeywordList`` + ``associationList`` (E-117).

        Nazwy z ``UnitKeyword_<KOD>``; kody bez nazwy w plikach gry (``SMALL``,
        ``SALSOO``…) są techniczne i gra ich nie pokazuje — pomijane.
        Przynależność bez wpisu: ``X_CORP`` → „X Corp.”."""
        names: list[str] = []
        for code in row.get("unitKeywordList", []) or []:
            name = self.associations.get(f"UnitKeyword_{code}")
            if name and name not in names:
                names.append(name)
        for code in row.get("associationList", []) or []:
            name = self.associations.get(f"UnitKeyword_{code}") or (
                self.association(code) if re.fullmatch(r"[A-Z]_CORP", str(code)) else "")
            if name and name not in names:
                names.append(name)
        return ", ".join(names) or "—"

    def identity_name(self, pid: int) -> tuple[str, str]:
        row = self.names.get(str(pid), {})
        return one_line(to_markdown(row.get("title"))) or str(pid), one_line(to_markdown(row.get("name")))

    def requirement(self, passive_id: int) -> str:
        rule = self.passive_rules.get(passive_id, {})
        parts = []
        for field, label in (("attributeStockCondition", "posiadane"), ("attributeResonanceCondition", "rezonans")):
            for cond in rule.get(field, []) or []:
                parts.append(f"{label} {cond.get('value')}× {self.sin(cond.get('type'))}")
        return ", ".join(parts)

    def skill_section(self, skill_id: int, label: str, out: list[str]) -> None:
        data = self.skills.get(skill_id, {})
        texts = self.skill_texts.get(str(skill_id), {})
        levels = texts.get("levelList", []) or []
        name = one_line(to_markdown(levels[-1].get("name"))) if levels else str(skill_id)
        out += [f"#### {label}: {name}", ""]
        rows = merged_levels(data.get("skillData", []) or [])
        if rows:
            out += ["| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |",
                    "|---:|---|---|---:|---:|---:|---:|---:|"]
            previous = None
            for level, state in rows:
                kind = DEFENSE.get(state.get("defType")) if state.get("defType") != "ATTACK" else None
                cells = (self.sin(state.get("attributeType")), kind or self.attack(state.get("atkType")),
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

    def profile(self, pid: int, out: list[str]) -> None:
        row = self.personalities[pid]
        title, name = self.identity_name(pid)
        # wiersz pod tytułem: przydział w grze + tagi Tożsamości (E-131)
        season = self.season(row)
        tags = self.tags(row)
        out += [f"### {RANK.get(row.get('rank'), '?')} {title} — {name}",
                season if tags == "—" else f"{season} · {tags}", ""]
        # Pole `desc` w Personalities to tylko licznik („Druga Tożsamość Ryōshū”);
        # pomijane na prośbę Właściciela (E-115).
        hp = row.get("hp", {}) or {}
        speeds = " / ".join(f"{a}–{b}" for a, b in zip(row.get("minSpeedList", []), row.get("maxSpeedList", [])))
        resist = ", ".join(f"{self.attack(r.get('type'))} {resist_label(r.get('value'), self.resists)}"
                           for r in (row.get("resistInfo", {}) or {}).get("atkResistList", []))
        stagger = " / ".join(f"{v}%" for v in (row.get("breakSection", {}) or {}).get("sectionList", []))
        params = [
            ("Rzadkość", RANK.get(row.get("rank"), str(row.get("rank")))),
            ("Sezon", self.season(row)),
            ("HP", f"{number(hp.get('defaultStat', '—'))} (+{number(hp.get('incrementByLevel', '—'))} za poziom)"),
            ("Szybkość (ulepszenia 1–4)", speeds or "—"),
            ("Poziom obrony", f"poziom {signed(row.get('defCorrection'))}"),
            ("Odporności", resist or "—"),
            ("Progi Przełamania (HP)", stagger or "—"),
            ("Grzech wyróżniony", self.sin(row.get("uniqueAttribute"))),
            ("Słowa kluczowe", ", ".join(self.texts.keywords.get(k, k) for k in row.get("skillKeywordList", []))
             or "—"),
            ("Data aktualizacji", str(row.get("updatedDate", "—"))),
        ]
        out += ["| Parametr | Wartość bazowa |", "|---|---|"] + [f"| {k} | {v} |" for k, v in params] + [""]
        for i, attr in enumerate(row.get("attributeList", []) or [], 1):
            self.skill_section(attr.get("skillId"), f"Umiejętność {i} (×{attr.get('number')})", out)
        for skill_id in row.get("defenseSkillIDList", []) or []:
            self.skill_section(skill_id, "Obrona", out)
        passives = self.passive_sets.get(pid, {})
        for field, label in (("battlePassiveList", "Pasywka bojowa"), ("supporterPassiveList", "Pasywka wsparcia")):
            for entry in passives.get(field, []) or []:
                for passive_id in entry.get("passiveIDList", []) or []:
                    text = self.passive_texts.get(str(passive_id), {})
                    req = self.requirement(passive_id)
                    head = f"#### {label}: {one_line(to_markdown(text.get('name'))) or passive_id}"
                    meta = [f"od ulepszenia {entry.get('level')}"] + ([req] if req else [])
                    out += [head, "", f"*{'; '.join(meta)}*", "", self.kw(text.get("desc")).replace("\n", "  \n"), ""]
        voices = self.voices.get(pid, [])
        if voices:
            out += ["#### Kwestie", ""]
            for line in voices:
                dlg = to_markdown(line.get("dlg")).replace("\n", " ")
                if dlg:
                    out += [f"- **{one_line(to_markdown(line.get('desc')))}:** {dlg}"]
            out.append("")

    def sinner_file(self, character: int, lang: str) -> tuple[str, str]:
        name = one_line(to_markdown(self.characters.get(str(character), {}).get("name"))) or f"Postać {character}"
        ids = sorted(pid for pid, row in self.personalities.items() if row.get("characterId") == character)
        out = [f"# {GAME} — {name}: Identity", "",
               "*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*", "",
               "## Zakres i zasady odczytu", "",
               f"- Teksty w wersji `{lang}`"
               + ("; wpisy bez przekładu pozostają w oryginale (angielskim)" if lang == "pl" else "")
               + "; liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).",
               "- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których "
               "coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.",
               "- **Poziom ataku/obrony** to korekta względem poziomu postaci.",
               "- **Wiersz pod tytułem** = przydział w grze, po angielsku jak w grze: `Standard`, "
               "`Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N` "
               "— a po „·” tagi Tożsamości (E-131).",
               "- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); "
               "warunki niektórych umiejętności i pasywek odwołują się do nich. Stoją w wierszu pod tytułem, "
               "po przydziale — w tabelach (parametry profilu, katalog) ich nie ma.",
               f"- **Odporności**: mnożnik obrażeń danego typu (×2 = {resist_name(2.0, self.resists)}, "
               f"×0,5 = {resist_name(0.5, self.resists)}).",
               "- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.", ""]
        intro = self.intro.get(name, {})
        if intro.get("description"):
            out += ["## Akta więźnia", "", "\n".join("> " + l if l.strip() else ">"
                                                     for l in to_markdown(intro["description"]).splitlines()), ""]
        # kolumna „Tagi” usunięta z katalogu: tagi stoją w wierszu pod tytułem
        # profilu, po przydziale (E-131)
        out += ["## Katalog Identity", "", "| Rzadkość | Identity | Sezon | Grzech wyróżniony | Słowa kluczowe |",
                "|---:|---|---|---|---|"]
        for pid in ids:
            row = self.personalities[pid]
            title, _ = self.identity_name(pid)
            out.append(f"| {RANK.get(row.get('rank'), '?')} | {title} | {self.season(row)} | "
                       f"{self.sin(row.get('uniqueAttribute'))} | "
                       f"{', '.join(self.texts.keywords.get(k, k) for k in row.get('skillKeywordList', [])) or '—'} |")
        out += ["", "## Profile", ""]
        for pid in ids:
            self.profile(pid, out)
        return name, "\n".join(out).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("static_data", type=Path, nargs="?", default=ROOT / "index" / "static-data",
                        help="static-data tables (default: index/static-data)")
    parser.add_argument("snapshot", type=Path, nargs="?", default=ROOT / "index" / "localize",
                        help="Localize: index/localize (default), a collector ZIP or a directory with <lang>/")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--out", type=Path, help="default: czytanki/plik_ID_<LANG>")
    parser.add_argument("--only", action="append", type=int, help="character id(s), e.g. 1 = Yi Sang")
    args = parser.parse_args(argv)
    static = StaticData(args.static_data)
    args.out = args.out or ROOT / "czytanki" / f"plik_ID_{args.lang.upper()}"
    args.out.mkdir(parents=True, exist_ok=True)
    with Snapshot.open(args.snapshot) as snapshot:
        library = Library(static, Texts(snapshot, args.lang))
        english = (Library(static, Texts(snapshot, "en")) if args.lang != "en" and "en" in snapshot.languages
                   else library)
        characters = sorted({row.get("characterId") for row in library.personalities.values()
                             if isinstance(row.get("characterId"), int)})
        written = 0
        for character in characters:
            if args.only and character not in args.only:
                continue
            name, text = library.sinner_file(character, args.lang)
            en_name = one_line(to_markdown(english.characters.get(str(character), {}).get("name"))) or name
            ascii_name = unicodedata.normalize("NFKD", en_name).encode("ascii", "ignore").decode()
            file_name = f"identity_{character:02d}_{re.sub(r'[^A-Za-z0-9]+', '_', ascii_name).strip('_')}_{args.lang.upper()}.md"
            (args.out / file_name).write_text(align_markdown_tables(text), encoding="utf-8")
            written += 1
    print(f"zapisano {written} plików do {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
